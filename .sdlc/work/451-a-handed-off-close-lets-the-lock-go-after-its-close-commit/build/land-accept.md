ACCEPT: PASS

## Attempt 1

Held: The docs say the hold ends at the child's Close commit: `f=scripts/closing.py flat() { tr -s '[:space:]' ' '; } fn() { awk -v s="def $1(" 'index($0, s) == 1 {on = 1; print; next} on && /^(def |@|class )/ {exit} on {print}' "$f" | flat; } tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'inherits it through `LOCK_HELD_ENV` until the child' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`LOCK_RELEASE_ENV`' && awk 'NR == 1, /^"""$/' "$f" | grep -q 'LOCK_RELEASE_ENV' && awk '/^# How deep each thread/, /^_LOCK_DEPTH = /' "$f" | grep -q 'LOCK_RELEASE_ENV' && fn _inherit_lock | grep -qF 'LOCK_RELEASE_ENV' && fn _handoff | grep -qF 'LOCK_RELEASE_ENV' && fn cmd_close | grep -qF 'LOCK_RELEASE_ENV' && fn _run_close_steps | grep -qF 'LOCK_RELEASE_ENV' && ! fn _inherit_lock | grep -qF 'waits on this process, for the life of the process' && ! fn _inherit_lock | sed 's/with none, as an older parent passes it, it stands for the life of the process//' | grep -qF 'for the life of the process'` isn't read-only: `(` outside single quotes
Build: 117b28726232babb
By: precheck

- held: The docs say the hold ends at the child's Close commit: `f=scripts/closing.py flat() { tr -s '[:space:]' ' '; } fn() { awk -v s="def $1(" 'index($0, s) == 1 {on = 1; print; next} on && /^(def |@|class )/ {exit} on {print}' "$f" | flat; } tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'inherits it through `LOCK_HELD_ENV` until the child' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF '`LOCK_RELEASE_ENV`' && awk 'NR == 1, /^"""$/' "$f" | grep -q 'LOCK_RELEASE_ENV' && awk '/^# How deep each thread/, /^_LOCK_DEPTH = /' "$f" | grep -q 'LOCK_RELEASE_ENV' && fn _inherit_lock | grep -qF 'LOCK_RELEASE_ENV' && fn _handoff | grep -qF 'LOCK_RELEASE_ENV' && fn cmd_close | grep -qF 'LOCK_RELEASE_ENV' && fn _run_close_steps | grep -qF 'LOCK_RELEASE_ENV' && ! fn _inherit_lock | grep -qF 'waits on this process, for the life of the process' && ! fn _inherit_lock | sed 's/with none, as an older parent passes it, it stands for the life of the process//' | grep -qF 'for the life of the process'` isn't read-only: `(` outside single quotes

## Attempt 2

Verdict: PASS
Build: 117b28726232babb

- The docs say the hold ends at the child's Close commit: exit 0, passed
    (no output)
