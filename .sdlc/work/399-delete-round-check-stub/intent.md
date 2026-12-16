---
id: 399
slug: delete-round-check-stub
tier: 1
impact: none
stage: shipped
created: 2026-12-16
opened: 2026-12-16T07:07Z
updated: 2026-12-16
shipped: 2026-12-16
idea: 2026-12-16-8
depends_on:
serves: none
origin: self
---

# 399 — Delete the round-check.sh stand-in

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

398-delete-round-selector removed this repo's round-test selector and the `round_check` line from
`.sdlc/config.toml`, but had to keep `round-check.sh`: a round's gate takes its command from the
base branch's config and runs it in the change's worktree, so while the base still named
`./round-check.sh`, 398's own rounds ran that file, and deleting it would have turned each of them
red (exit 127). It left the file as a seven-line stand-in that `exec`s `./check.sh`, and carried
its deletion forward as this seed.

Since 398 landed (`8c86b3b1`) the base branch names no `round_check`, so a round's gate is
`./check.sh` and nothing runs `round-check.sh`. It is now dead code at the repo root whose own
header says to delete it once no base branch names it.

## Outcome

- `round-check.sh` is gone from the repo.
- `git grep -n "round-check"` finds it named only where the text is sample data or history: the
  command string in `tests/test_holding.py` and `tests/test_modules.py`, the quoted evidence in
  `tests/fixtures/evidence-327-behaviour*.md`, and the register's older entry; none of those runs
  it.
- `./check.sh` passes, and this change's own round gate, now `./check.sh` at full scope, is green.

## Affected

- **Area:** this repo's own gate scripts at the repo root. Nothing a host installs.
- **Files & components:** deleted: `round-check.sh`. Nothing else.
- **Downstream:** none. The base branch's `.sdlc/config.toml` names no `round_check`, so no gate
  runs it. 386-cheap-tests, on hold, mentions `./round-check.sh` in its intent's prose only and
  edits no such file.
- **Contracts:** none. The plugin's `commands.round_check` key, and everything a host sees of it,
  is untouched.

## Constraints

- The plugin's feature stays word for word: `commands.round_check` in `scripts/sdlc.py`,
  `plugins/factory/scripts/`, `docs/`, `AGENTS.md`, the factory's README, agents and skills, and
  every test or fixture that uses `./round-check.sh` as a sample string.
- `check.sh`, `.sdlc/config.toml`, `.github/workflows/`, `.sdlc/factory.toml` and the register are
  not edited.
- `.sdlc/DIRECTION.md` and `.sdlc/retros/` are not edited.

## Open questions

None.

## Approach

Delete `round-check.sh` from the worktree; the landing stages the deletion. Confirm with `git grep -n "round-check"` that only the sample strings, fixtures and
register prose named in the Outcome remain, and run `./check.sh`.
