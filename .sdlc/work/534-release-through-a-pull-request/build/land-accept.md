ACCEPT: PASS

## Attempt 1

Held: The docs say release lands this way: `set -e flat() { tr -s '[:space:]' ' '; } part() { awk -v h="$2" 'index($0, h) == 1 {on = 1; next} on && /^##* / {exit} on' "$1" | flat; } if flat < docs/REFERENCE.md | grep -qF 'A release still pushes the base branch'; then exit 1; fi part docs/REFERENCE.md '## Releases' | grep -qF 'sdlc-release' part docs/REFERENCE.md '### Landing through a pull request' | grep -qF 'A release goes the same way' rule=$(flat < AGENTS.md | sed 's/.*\*\*Only the named steps push\*\*//; s/Ship never pushes\..*//') for name in _push _push_change _push_tags _propose_release _drop_release_branch; do printf '%s' "$rule" | grep -qF "\`$name()\`" done grep -qE '^\| `RELEASE_LIFECYCLE` \|' docs/CONTRIBUTING.md` isn't read-only: `(` outside single quotes
Build: 2da6203db8662b70
By: precheck

- held: The docs say release lands this way: `set -e flat() { tr -s '[:space:]' ' '; } part() { awk -v h="$2" 'index($0, h) == 1 {on = 1; next} on && /^##* / {exit} on' "$1" | flat; } if flat < docs/REFERENCE.md | grep -qF 'A release still pushes the base branch'; then exit 1; fi part docs/REFERENCE.md '## Releases' | grep -qF 'sdlc-release' part docs/REFERENCE.md '### Landing through a pull request' | grep -qF 'A release goes the same way' rule=$(flat < AGENTS.md | sed 's/.*\*\*Only the named steps push\*\*//; s/Ship never pushes\..*//') for name in _push _push_change _push_tags _propose_release _drop_release_branch; do printf '%s' "$rule" | grep -qF "\`$name()\`" done grep -qE '^\| `RELEASE_LIFECYCLE` \|' docs/CONTRIBUTING.md` isn't read-only: `(` outside single quotes

## Attempt 2

Verdict: PASS
Build: 2da6203db8662b70

- The docs say release lands this way: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: f42d4078748a9dec
By: train

- The docs say release lands this way: exit 0, passed
    (no output)

## Attempt 4

Verdict: PASS
Build: 512a3f6e284a619e

- The docs say release lands this way: exit 0, passed
    (no output)

## Attempt 5

Verdict: PASS
Build: 197cfd625a101da3
By: train

- The docs say release lands this way: exit 0, passed
    (no output)
