# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## the docs describe landing through a pull request

Each doc says its own part of it (R31), and nothing but an edit to that doc takes it out.

```sh
set -e
has() { tr -s '[:space:]' ' ' < "$1" | grep -qF -- "$2" || { echo "$1 lacks: $2"; exit 1; }; }
has docs/REFERENCE.md '### Landing through a pull request: `[git] land`'
has docs/REFERENCE.md 'sdlc.py pr-check'
has docs/REFERENCE.md '**Its limits:**'
has docs/REFERENCE.md '--unrecorded'
has docs/REFERENCE.md '`--approved <key>`'
has docs/REFERENCE.md 'Through a pull request the `Close` commit is made when the change is proposed'
has docs/REFERENCE.md 'A shipped change with a pull request recorded says what it waits on instead'
has docs/CONTRIBUTING.md '`propose(change)`'
has docs/CONTRIBUTING.md '`proposal(ref)`'
has AGENTS.md '`_push_change()`, the one forced push'
has AGENTS.md '`PROPOSALS`'
has AGENTS.md '(through a pull request, from the close that finds it merged)'
has AGENTS.md '**Landing through a pull request'
has docs/FEATURES.md '**`proposed change`**'
has docs/FEATURES.md '**`Sdlc-LandedVia`**'
has skills/close/SKILL.md '`pull-request.md`'
has skills/drop/SKILL.md '`pull_request`'
has scripts/closing.py '`_push_change()` is the one forced push'
```

## the drawer's two links stand apart

The issue's and the pull request's buttons are added with nothing between them, so the space is this
rule's alone, and only an edit to it takes that out.

```sh
grep -qE '^#d-links \{ display: flex; flex-wrap: wrap; gap: [0-9]+px [0-9]+px; \}$' scripts/board.html
```

## a local close's tests are unedited

R2 asks that these five files pass as they were, which the suite shows; that this change left them
alone is only its own diff's to say.

```sh
git diff --quiet "$SDLC_BASE" -- tests/test_push.py tests/test_adoption.py tests/test_archive.py tests/test_deploy.py tests/test_cleanup.py
```
