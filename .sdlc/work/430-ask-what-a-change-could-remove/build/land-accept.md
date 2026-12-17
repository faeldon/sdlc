ACCEPT: PASS

## Attempt 1

Held: The intent template asks what could go: `grep -q '^## Adds or removes$' templates/intent.md && tr -s '[:space:]' ' ' < templates/intent.md | grep -qF 'removing or changing something underneath'` isn't read-only: `<` outside single quotes
Build: 113126de6fd78d3f
By: precheck

- held: The intent template asks what could go: `grep -q '^## Adds or removes$' templates/intent.md && tr -s '[:space:]' ' ' < templates/intent.md | grep -qF 'removing or changing something underneath'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: 113126de6fd78d3f

- The intent template asks what could go: exit 0, passed
    (no output)
- Nothing reads the new section: exit 0, passed
    (no output)
- Every intent drafter fills it: exit 0, passed
    (no output)
- The spec weighs the subtraction: exit 0, passed
    (no output)
- The guide states it once: exit 0, passed
    (no output)
- The retrospective asks what to remove: exit 0, passed
    (no output)
- The reference names it: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 371266db2fd2ef0c
By: train

- The intent template asks what could go: exit 0, passed
    (no output)
- Nothing reads the new section: exit 0, passed
    (no output)
- Every intent drafter fills it: exit 0, passed
    (no output)
- The spec weighs the subtraction: exit 0, passed
    (no output)
- The guide states it once: exit 0, passed
    (no output)
- The retrospective asks what to remove: exit 0, passed
    (no output)
- The reference names it: exit 0, passed
    (no output)
