---
id: 681
slug: early-stages-start-from-the-remote-base
kind: plan
created: 2026-12-30
updated: 2026-12-30
---

# 681 — Opening a change and ship's base start from the remote's base · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/closing.py`: `pull_base()` (new entry), `_fetch_base()` lifted from `_read_base()`,
  `_ff_base()` lifted from `_move_base()`, `_ask_remote()` gains `timeout`, `PULL_BASE_TIMEOUT`,
  `RUNNING_CODE`.
- `scripts/sdlc.py`: `PULL_LINE_RE`, `pull_line()`; `cmd_new`, `cmd_base`, `cmd_resolve` (start)
  call the pull; `cmd_base()`'s docstring.
- `plugins/factory/scripts/factory.py`: `fresh_branch()` returns the pull, `cmd_fresh` and
  `cmd_open_seed` report it, `PULL_LINE_RE` copy.
- `plugins/factory/scripts/train.py`: begin reads the tip after the bring-up, lists the pulls.
- `tests/test_base_pull.py` (new); `tests/test_resolve.py`, `tests/test_modules.py`,
  `tests/test_autopilot.py`, `tests/test_factory_gate.py`, `tests/test_factory_seed.py`,
  `tests/test_train.py`; `tests/conftest.py` (network refused); stand-ins for `fresh_branch()` in
  `tests/test_land.py`, `tests/test_train.py`, `tests/test_train_lifecycle.py`;
  `tests/test_skills.py` (two budgets).
- Docs: `AGENTS.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, `skills/ship/SKILL.md`,
  `skills/intent/SKILL.md`, `plugins/factory/skills/build/SKILL.md`, `build/seed.md`,
  `plugins/factory/skills/land/SKILL.md`.

## Work order

1. Core: the pull in `closing.py`, its three callers in `sdlc.py`, `tests/test_base_pull.py`.
2. Factory: `fresh`, `open-seed`, train begin, with their tests.
3. Module pins (R11, R16, R19), autopilot's (R12), conftest's (R18).
4. Docs and `checks.md` (R20).

## Tests

R1–R14 and R18: `tests/test_base_pull.py`. R3: `tests/test_resolve.py`. R11, R16, R19:
`tests/test_modules.py`. R12's autopilot pin: `tests/test_autopilot.py`. R15:
`tests/test_factory_gate.py`, `tests/test_factory_seed.py`, `tests/test_base_pull.py`. R17:
`tests/test_train.py`. R20: `checks.md`.

## Rollback

`git revert` of the change's commit covers all of it. It does not move back a local base branch a
pull already fast-forwarded: those commits were the remote's, and stay.
