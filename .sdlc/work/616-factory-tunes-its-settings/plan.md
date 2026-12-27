---
id: 616
slug: factory-tunes-its-settings
kind: plan
created: 2026-12-26
updated: 2026-12-27
---

# 616 — The factory tunes its own settings from what its runs show · plan

> The builder's plan, kept short: the files the build touched and the order it took them in.

## Files to change

- `scripts/run_records.py`: `spend_rows()` rows gain `effort` (R8).
- `plugins/factory/scripts/tuning.py` (new): the key list, the window, the figures, `few`, notes (R2–R13, R19).
- `plugins/factory/scripts/factory.py`: loads `tuning.py`; `tune` and `tune --commit` (R1, R13, R14).
- `plugins/factory/skills/tune/SKILL.md` (new) and `pr.md` (new): the skill (R15–R17).
- `scripts/retro.py`: `SKILL_RUNS` classes the new skill.
- `tests/test_factory_tune.py` (new), `tests/test_retro.py`, `tests/test_skills.py`, `tests/test_modules.py`.
- `docs/FEATURES.md`, `docs/PROCESS.md`, `AGENTS.md`, `plugins/factory/README.md`, `plugins/factory/MACHINE.md` (R18, R20).
- `.sdlc/work/616-factory-tunes-its-settings/checks.md` (new): R17 and R20's checks.

## Work order

1. `spend_rows()`'s `effort`, test first.
2. `tuning.py` and `factory.py tune`, each figure's test first.
3. `tune --commit`, with a stand-in `_sdlc`.
4. The skill and its side file, then the skill tests' lists.
5. The module tests, the maps and the docs.

## Tests

R1–R14 and R16 in `tests/test_factory_tune.py`; R8's field in `tests/test_retro.py`; R15 in
`tests/test_skills.py`; R18 in `tests/test_feature_map.py`; R19 in `tests/test_modules.py`; R17
and R20 in `checks.md`; R21 is `./check.sh`.

## Rollback

`git revert <sha>` undoes it all. An edit `/sdlc-factory:tune` already committed to
`.sdlc/factory.toml` stays; revert that commit on its own.
