ACCEPT: PASS

## Attempt 1

Held: Every test is still there: `git diff "$SDLC_BASE" -- tests > /dev/null removed=$(git diff "$SDLC_BASE" -- tests | grep -oE '^-def test_[A-Za-z0-9_]+' | cut -c6- | sort -u) added=$(git diff "$SDLC_BASE" -- tests | grep -oE '^[+]def test_[A-Za-z0-9_]+' | cut -c6- | sort -u) for name in $removed; do printf '%s\n' "$added" | grep -qx "$name" done` isn't read-only: `$` outside single quotes
Build: f7f25879a9c3176f
By: precheck

- held: Every test is still there: `git diff "$SDLC_BASE" -- tests > /dev/null removed=$(git diff "$SDLC_BASE" -- tests | grep -oE '^-def test_[A-Za-z0-9_]+' | cut -c6- | sort -u) added=$(git diff "$SDLC_BASE" -- tests | grep -oE '^[+]def test_[A-Za-z0-9_]+' | cut -c6- | sort -u) for name in $removed; do printf '%s\n' "$added" | grep -qx "$name" done` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: f7f25879a9c3176f

- Seed and spike run in-process: exit 0, passed, 0.0s
    (no output)
- Named tests run in-process: exit 0, passed, 0.0s
    (no output)
- The docs name the in-process files: exit 0, passed, 0.0s
    (no output)
- Each file parses a script once: exit 0, passed, 0.0s
    (no output)
- No clock bound in the named tests: exit 0, passed, 0.0s
    (no output)
- Slot waits keep their grace: exit 0, passed, 0.0s
    (no output)
- Every test is still there: exit 0, passed, 0.1s
    (no output)
- No script changes: exit 0, passed, 0.0s
    (no output)
