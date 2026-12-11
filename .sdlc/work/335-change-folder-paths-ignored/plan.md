---
id: 335
slug: change-folder-paths-ignored
kind: plan
created: 2026-12-11
updated: 2026-12-11
---

# 335 — A host ignore rule can't silently drop part of a change's folder · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/factory_records.py`: `RECORD_PROBES`, a tuple of posix paths relative to a change
  folder, built from `DECISION_FILE`, `LEDGER_FILE`, `VERIFIED`, `BUILDER_SESSIONS`, `COSTS`,
  `STEP`, `HAND_GATE`, plus `build/round-1.md` (from `HAND_GATE.parent`) and
  `reviews/round-1/verified.md`. Not a name `factory.py` has, so the shared-name pin ignores it.
- `scripts/sdlc.py`:
  - `PROBE_PATHS`, just after `factory_records = _load_factory_records()` (every name it needs,
    `FINDINGS`, `ENTRIES`, `CHECKS`, is defined above it): `TIER_ARTIFACTS[2]`, `notes.md`,
    `FINDINGS`, `ENTRIES`, `CHECKS`, `*factory_records.RECORD_PROBES`. Its top-level names and
    first directory parts are derived from it, so `sdlc.py` spells no `runs`/`build`/`reviews`
    literal (`test_no_factory_record_is_named_outside_its_reader`).
  - `folder_ignores(home, folder=None, errors=None)` beside `work_ignored()`: one
    `git check-ignore -v -z --stdin`, `encoding="utf-8"`, `env=git_env()`; negations dropped;
    `None` on an exit other than 0/1 (git's stderr appended to `errors` when given) or no git.
  - `ignores_message(hits, every=False)` beside `ignored_message()`: one clause per rule.
  - Callers: `cmd_new()` (after `work_ignored()`), `cmd_config` (`work.ignores` + warning),
    `analyze()` (`ignored` problem), `cmd_readiness()` (`work` missing), `next_up()` (setup),
    `cmd_ship()` (after the unclaimed-untracked refusal, before `stamp_shipped`).
- `skills/intent/SKILL.md`: stop on a non-empty `work.ignores` (R15).
- `scripts/sdlc.py` `READS_CONFIG["sdlc:intent"]` gains `work.ignores` (R15).
- `skills/status/SKILL.md`, `skills/setup/drafts.md`: name the new message where the old one is.
- `docs/REFERENCE.md`, *`.sdlc/work/` and worktrees*: the ignored-folder sentence covers a part.
- Tests: `tests/test_folder_ignores.py` (new: R1–R11, R13, R14, one repo fixture for all),
  `tests/test_land.py` (R12), `tests/test_skills.py` (R15's `READS_CONFIG` entry).
- Existing tests that change: `tests/test_adoption.py` and `tests/test_config_resolution.py`
  compare `config`'s whole `work` dict, which gains `ignores: []` (R5);
  `tests/test_sdlc.py::test_close_removes_a_worktree_holding_only_ignored_files` ignored a bare
  `build/`, the very rule `new` now refuses, so it ignores the anchored `/build/` instead.
- Ship outside git (a folder `rev-parse --show-toplevel` finds no checkout for, as several ship
  tests use) asks nothing: there is no commit to lose a file from. R11's refusal is for a git
  checkout that can't answer.
- `plugins/factory/scripts/landing.py`: untouched (R12 comes through ship).

## Work order

1. **The reader.** `RECORD_PROBES`, `PROBE_PATHS`, `folder_ignores()`; tests R1, R2, R3, R14 red
   then green.
2. **`new`.** `ignores_message()` and the refusal; test R4.
3. **The reports.** `config`'s `work.ignores`, `analyze()`'s problem, `readiness`, `next_up()`;
   tests R5–R8, R13.
4. **Ship.** The refusal over the folder's own files and the probes; tests R9–R11.
5. **The landing.** Test R12 alone (no code: ship's refusal reaches `_land_refused()`).
6. **Skill and docs.** Intent skill, `READS_CONFIG`, status/setup wording, REFERENCE.md; R15 via
   `tests/test_skills.py`.

## Tests

All in `tests/test_folder_ignores.py` but R12 (`tests/test_land.py`) and R15.

- R1, R14: `test_folder_ignores_names_the_rule` (portable).
- R2: `test_folder_ignores_skips_negated_and_tracked`.
- R3: `test_probe_paths_cover_every_part_of_a_folder`.
- R4: `test_new_refuses_while_part_of_the_folder_is_ignored`, `test_an_ignored_folder_is_named_alone`.
- R5: `test_config_lists_ignored_parts_of_the_folder`.
- R6: `test_check_flags_an_ignored_part_of_the_folder`.
- R7: `test_an_ignored_part_of_the_folder_is_not_ready`.
- R8: `test_next_up_sends_an_ignored_part_to_setup`.
- R9: `test_ship_refuses_a_folder_with_an_ignored_file`,
  `test_ship_refuses_a_rule_on_a_record_not_yet_written` (the probes),
  `test_ship_refuses_an_ignored_plugin_file_no_probe_names` (the files on disk).
- R10: `test_ship_ignores_a_hidden_ignored_file`.
- R11: `test_ship_refuses_when_git_cant_read_ignores`.
- R12: `test_land_refuses_a_folder_with_an_ignored_record`.
- R13: `test_a_clean_repo_sees_nothing_new`, and the existing suites unchanged.
- R15: `test_skills_read_host_specifics_from_config` with the new `READS_CONFIG` entry.

## Rollback

`git revert <sha>` undoes it all: the change writes nothing outside the repo and no data. A host
that edited its `.gitignore` because of the new refusal keeps that edit, which is its own.
