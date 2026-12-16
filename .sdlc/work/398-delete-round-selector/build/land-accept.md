ACCEPT: PASS

## Attempt 1

Held: round-check.sh stays, executable, and only hands off to check.sh: `test -x round-check.sh && test "$(git ls-files -s round-check.sh | cut -c1-6)" = 100755 && grep -qx 'exec ./check.sh' round-check.sh && grep -q 'stand-in' round-check.sh && ! grep -q 'SDLC_CHANGED\|round-tests\|ruff\|pytest' round-check.sh` isn't read-only: `$` outside single quotes
Build: aa485ec8477ae98b
By: precheck

- held: round-check.sh stays, executable, and only hands off to check.sh: `test -x round-check.sh && test "$(git ls-files -s round-check.sh | cut -c1-6)" = 100755 && grep -qx 'exec ./check.sh' round-check.sh && grep -q 'stand-in' round-check.sh && ! grep -q 'SDLC_CHANGED\|round-tests\|ruff\|pytest' round-check.sh` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: aa485ec8477ae98b

- The selector, its corpus and their tests are gone: exit 0, passed
    (no output)
- round-check.sh stays, executable, and only hands off to check.sh: exit 0, passed
    (no output)
- The config names no round check and lists the gate alone as sensitive: exit 0, passed
    (no output)
- The Windows script list names neither deleted script: exit 0, passed
    (no output)
- The process doc says a build round's gate is check.sh: exit 0, passed
    (no output)
