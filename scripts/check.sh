#!/usr/bin/env bash
# The fast gate (about a minute): run by the Stop hook before Claude may finish, and by CI. Slow checks stay elsewhere:
# the site build and links (site: npm run check), parity (scripts/check_content_parity.py), the live test (site/scripts/qa-prod.mjs).
# Exit 0 = all good; exit 1 = something is wrong, with the reasons on stderr.
set -uo pipefail
cd "$(dirname "$0")/.."
fail=0
bad() { echo "CHECK FAILED: $1" >&2; fail=1; }

# 1. README, CLAUDE.md and the repo agree
python3 scripts/check_docs.py >/dev/null 2>/tmp/fs_check_docs.err || { bad "docs drift"; python3 scripts/check_docs.py >&2; }

# 2. every JSON file parses
python3 - <<'PY' || bad "invalid JSON"
import glob, json, sys
bad = []
for pat in ("content/**/*.json", "canon/**/*.json", "mcp/*.json", "site/src/**/*.json", "atlas/**/*.json"):
    for f in glob.glob(pat, recursive=True):
        try:
            with open(f, encoding="utf8") as h:
                if h.read(60).startswith("version https://git-lfs"): continue   # an LFS pointer, not fetched
            json.load(open(f, encoding="utf8"))
        except Exception as e: bad.append(f"{f}: {str(e)[:70]}")
for b in bad[:10]: print(b, file=sys.stderr)
sys.exit(1 if bad else 0)
PY

# 3. every script at least parses
for f in mcp/*.mjs site/scripts/*.mjs; do node --check "$f" 2>/tmp/fs_node.err || { bad "syntax error in $f"; cat /tmp/fs_node.err >&2; }; done
python3 - <<'PY' || bad "Python syntax error"
import ast, glob, sys
bad = []
for f in glob.glob("scripts/*.py") + glob.glob("scripts/*/*.py") + glob.glob("work/*.py"):
    try: ast.parse(open(f, encoding="utf8").read(), filename=f)   # parses only: writes nothing
    except SyntaxError as e: bad.append(f"{f}: line {e.lineno}: {e.msg}")
for b in bad[:8]: print(b, file=sys.stderr)
sys.exit(1 if bad else 0)
PY
bash -n site/scripts/deploy-prod.sh || bad "syntax error in deploy-prod.sh"

# 4. no secret in anything changed or about to be committed (the repo is public)
python3 - <<'PY' || bad "possible secret in a changed file"
import re, subprocess, sys
def git(*a): return subprocess.run(["git", *a], capture_output=True, text=True).stdout.split("\0")
files = {f for f in git("diff", "-z", "--name-only", "HEAD") + git("ls-files", "-z", "--others", "--exclude-standard") if f}
rx = re.compile(r"AKIA[0-9A-Z]{16}|sk-[A-Za-z0-9_-]{24,}|sk-ant-[A-Za-z0-9_-]{10,}|ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|xox[baprs]-[A-Za-z0-9-]{10,}|-----BEGIN [A-Z ]*PRIVATE KEY-----")
hits = []
for f in sorted(files):
    try:
        raw = open(f, "rb").read(2_000_000)
        if b"\0" in raw: continue
        m = rx.search(raw.decode("utf8", "ignore"))
        if m: hits.append(f"{f}: {m.group(0)[:6]}... (possible secret)")
    except OSError: pass
for h in hits[:8]: print(h, file=sys.stderr)
sys.exit(1 if hits else 0)
PY

# 5. the 4K masters are the only copy: warn loudly if the folder has shrunk (skipped where it does not exist, e.g. CI)
if [ -d renders/full ]; then
  n=$(ls renders/full | wc -l | tr -d ' ')
  [ "$n" -ge 1400 ] || bad "renders/full has only $n files (it held 1,414): something deleted masters. Stop and tell Laurent."
fi
exit $fail
