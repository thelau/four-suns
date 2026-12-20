#!/usr/bin/env bash
# Stop hook: runs the fast gate before Claude may finish. Exit 2 = a check failed, Claude must fix it and try again;
# anything else lets Claude stop. After 3 failures in a row it gives up so an impossible check cannot hold a session forever.
CHECK="${FS_CHECK_SCRIPT:-$CLAUDE_PROJECT_DIR/scripts/check.sh}"
COUNT_FILE="${TMPDIR:-/tmp}/fs_stop_failures"
out=$(bash "$CHECK" 2>&1 >/dev/null); rc=$?
if [ "$rc" -eq 0 ]; then rm -f "$COUNT_FILE"; echo "checks passed"; exit 0; fi
n=$(( $(cat "$COUNT_FILE" 2>/dev/null || echo 0) + 1 )); echo "$n" > "$COUNT_FILE"
if [ "$n" -ge 3 ]; then rm -f "$COUNT_FILE"; echo "scripts/check.sh still failing after 3 tries; stopping anyway. Say so in the report:" >&2; echo "$out" | head -8 >&2; exit 0; fi
echo "scripts/check.sh failed (try $n of 3). Fix this before finishing:" >&2
echo "$out" | head -12 >&2
exit 2
