ACCEPT: PASS

## Attempt 1

Held: the docs describe landing through a pull request: `set -e has() { tr -s '[:space:]' ' ' < "$1" | grep -qF -- "$2" || { echo "$1 lacks: $2"; exit 1; }; } has docs/REFERENCE.md '### Landing through a pull request: `[git] land`' has docs/REFERENCE.md 'sdlc.py pr-check' has docs/REFERENCE.md '**Its limits:**' has docs/REFERENCE.md '--unrecorded' has docs/REFERENCE.md '`--approved <key>`' has docs/REFERENCE.md 'Through a pull request the `Close` commit is made when the change is proposed' has docs/REFERENCE.md 'A shipped change with a pull request recorded says what it waits on instead' has docs/CONTRIBUTING.md '`propose(change)`' has docs/CONTRIBUTING.md '`proposal(ref)`' has AGENTS.md '`_push_change()`, the one forced push' has AGENTS.md '`PROPOSALS`' has AGENTS.md '(through a pull request, from the close that finds it merged)' has AGENTS.md '**Landing through a pull request' has docs/FEATURES.md '**`proposed change`**' has docs/FEATURES.md '**`Sdlc-LandedVia`**' has skills/close/SKILL.md '`pull-request.md`' has skills/drop/SKILL.md '`pull_request`' has scripts/closing.py '`_push_change()` is the one forced push'` isn't read-only: `(` outside single quotes
Build: 739d1d5372f4a2eb
By: precheck

- held: the docs describe landing through a pull request: `set -e has() { tr -s '[:space:]' ' ' < "$1" | grep -qF -- "$2" || { echo "$1 lacks: $2"; exit 1; }; } has docs/REFERENCE.md '### Landing through a pull request: `[git] land`' has docs/REFERENCE.md 'sdlc.py pr-check' has docs/REFERENCE.md '**Its limits:**' has docs/REFERENCE.md '--unrecorded' has docs/REFERENCE.md '`--approved <key>`' has docs/REFERENCE.md 'Through a pull request the `Close` commit is made when the change is proposed' has docs/REFERENCE.md 'A shipped change with a pull request recorded says what it waits on instead' has docs/CONTRIBUTING.md '`propose(change)`' has docs/CONTRIBUTING.md '`proposal(ref)`' has AGENTS.md '`_push_change()`, the one forced push' has AGENTS.md '`PROPOSALS`' has AGENTS.md '(through a pull request, from the close that finds it merged)' has AGENTS.md '**Landing through a pull request' has docs/FEATURES.md '**`proposed change`**' has docs/FEATURES.md '**`Sdlc-LandedVia`**' has skills/close/SKILL.md '`pull-request.md`' has skills/drop/SKILL.md '`pull_request`' has scripts/closing.py '`_push_change()` is the one forced push'` isn't read-only: `(` outside single quotes

## Attempt 2

Verdict: PASS
Build: 739d1d5372f4a2eb

- the docs describe landing through a pull request: exit 0, passed
    (no output)
- the drawer's two links stand apart: exit 0, passed
    (no output)
- a local close's tests are unedited: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 31e545359a5a6a9f

- the docs describe landing through a pull request: exit 0, passed
    (no output)
- the drawer's two links stand apart: exit 0, passed
    (no output)
- a local close's tests are unedited: exit 0, passed
    (no output)

## Attempt 4

Verdict: PASS
Build: 5b487bdf24625cfc
By: train

- the docs describe landing through a pull request: exit 0, passed
    (no output)
- the drawer's two links stand apart: exit 0, passed
    (no output)
- a local close's tests are unedited: exit 0, passed
    (no output)
