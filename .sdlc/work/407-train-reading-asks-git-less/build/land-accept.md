ACCEPT: PASS

## Attempt 1

Held: Reading profile: `f=.sdlc/work/407-train-reading-asks-git-less/notes.md && grep -qx '## Reading profile (before)' "$f" && test "$(awk '/^## /{on = ($0 == "## Reading profile (before)")} on && /^\| [0-9]+ \|/' "$f" | wc -l | tr -d ' ')" -eq 12` isn't read-only: `$` outside single quotes
Build: 568ed6323f3a5f12
By: precheck

- held: Reading profile: `f=.sdlc/work/407-train-reading-asks-git-less/notes.md && grep -qx '## Reading profile (before)' "$f" && test "$(awk '/^## /{on = ($0 == "## Reading profile (before)")} on && /^\| [0-9]+ \|/' "$f" | wc -l | tr -d ' ')" -eq 12` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 568ed6323f3a5f12

- Reading profile: exit 0, passed
    (no output)
- Cuts named: exit 0, passed
    (no output)
- Train tests unchanged: exit 0, passed
    (no output)
- Nothing kept: exit 0, passed
    (no output)
- Test durations: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 9b8eb869b39dce2d
By: train

- Reading profile: exit 0, passed
    (no output)
- Cuts named: exit 0, passed
    (no output)
- Train tests unchanged: exit 0, passed
    (no output)
- Nothing kept: exit 0, passed
    (no output)
- Test durations: exit 0, passed
    (no output)
