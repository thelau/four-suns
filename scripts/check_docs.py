#!/usr/bin/env python3
"""Docs are never adrift (rule of 19 Nov 2026): check that README.md and CLAUDE.md still match the repo.
Every repo path named in backticks (folders, files, scripts) must exist; every top-level folder of the repo that
holds deliverables must be named in README.md. Exit 1 with a list on any drift. Run by `npm run check` (site/)."""
import re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {'.git', '.claude', 'node_modules', 'LICENSES', 'prompts', 'bible', 'maps', 'work', 'reviews'}  # named only if relevant
problems = []

def paths_in(md):
    out = []
    for m in re.finditer(r'`([^`\n]+)`', md):
        s = m.group(1).strip()
        if ' ' in s or s.startswith(('http', '-', '$', '<')) or '<' in s or '*' in s or '{' in s: continue
        if re.match(r'^(npm|python3?|git|cd|node|claude|brew|mkdir|mv)\b', s): continue
        if '/' in s or re.search(r'\.(md|json|py|mjs|txt|epub|pdf|html|jpg|png)$', s):
            out.append(s.rstrip('/'))
    return out

TOP = {d.name for d in ROOT.iterdir()}
def ignored(path):   # git-ignored build output or local-only data (renders/full, ebook/) may be absent from a fresh clone
    return any(subprocess.run(['git', 'check-ignore', '-q', p], cwd=ROOT).returncode == 0 for p in (path, path.rstrip('/') + '/'))
# build output that is git-ignored (for example ebook/) is documented but absent from a fresh clone
IGNORED = {l.strip().rstrip('/') for l in (ROOT / '.gitignore').read_text().splitlines() if l.strip().endswith('/') and '/' not in l.strip().rstrip('/') and not l.startswith(('#', '!'))}
for doc in ('README.md', 'CLAUDE.md'):
    text = (ROOT / doc).read_text()
    for m in re.finditer(r'`([^`\n]+)`', text):          # a folder named alone, with a trailing slash, must exist
        s = m.group(1).strip()
        if re.fullmatch(r'[A-Za-z0-9_.-]+/', s) and s.rstrip('/') not in TOP and s.rstrip('/') not in IGNORED and not s.startswith('.'):
            problems.append(f'{doc}: folder `{s}` does not exist')
    for p in sorted(set(paths_in(text))):
        base = p.split('#')[0]
        if base.split('/')[0] in TOP and base.split('/')[0] not in IGNORED and '/' in base and not any(c in base for c in '<>*') and not (ROOT / base).exists() and not ignored(base):
            problems.append(f'{doc}: `{p}` does not exist')

readme = (ROOT / 'README.md').read_text()
for d in sorted(ROOT.iterdir()):
    if d.is_dir() and not d.name.startswith('.') and d.name not in SKIP_DIRS and d.name not in readme:
        problems.append(f'README.md does not mention the folder {d.name}/')

if problems:
    print('docs drift:'); [print('  ' + p) for p in problems]; sys.exit(1)
print('docs: README.md and CLAUDE.md match the repo')
