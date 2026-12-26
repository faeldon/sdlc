---
id: 589
slug: register-moves-to-issues
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 589 — Move a repo's register to GitHub issues in one approved step · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`:
  - `cmd_register_move()` and its `register` command (`--to github`, `--check`, `--approved`).
  - `_move_plan()`: `register_github.move_plan()` with the local notes it leaves behind.
  - `_move_terms()`, `_move_repo()`, `_move_file()` and `_move_commit()`: the key's terms, the
    repo the preview names, the filing and the two-path commit.
  - `_move_record()`: the pull-request path's hooks on `closing._RecordPr`.
  - `_backend_edit()`: R10's one-line config edit.
  - `_move_preview()` and the question.
  - The local commit, which reuses `_setup_commit()`'s two git steps.
  - `leftover_register()`: its words only (R13).
  - `seed_notes()`: the local fallback (R14).
  - `RECORD_STEPS` and `RECORD_BRANCH_RE` gain `register`.
  - Status prints the move in flight through `record_said()`, as `register_move` (the
    `register_said` key was already taken).
  - It reuses `register_github.fresh()`, `view()`, `_chunks()`, `plan()` and `write()`,
    `register_file.read()`, `_base_land()`, `base_config()`, `trunk_refusal()`, `_preview_cut()`,
    `closing._main_lock()`, `closing._RecordPr` and `closing._record_pr()`.
- `scripts/register_github.py`:
  - `plan["keep_ids"]` makes `_renames()` refuse rather than rename (R8).
  - `move_plan()`: the edit set against GitHub, read fresh, and the read-back check (kept here
    rather than in `sdlc.py`, which never reads GitHub's comments itself:
    `tests/test_modules.py`).
  - `moving()`: the `move:<id>` send key, read by the move to tell its own filing from a clash.
  - Docstring.
- `scripts/closing.py`:
  - `_RecordPr` gains `terms`, folded into the key (`_approved()`), and four hooks a register
    move sets: `prepare`, run once the tip is known; `before`, run after the yes and before the
    commit is made or made again; `shown`, the question's own words; and `remade`, the paths the
    commit made again holds (the config edited, the register gone).
  - `_remake_record()` takes `remade` where set, and its tail moves into `_remade_on_tip()`.
  - `_record_text()` and `_record_uncounted()` get the register's wording.
- `scripts/run_records.py`: `REGISTER_RECORD_LIFECYCLE`, in `RECORD_LIFECYCLES`.
- `skills/setup/SKILL.md`:
  - Step 0 routes `register` to `register.md`, in one paragraph with `tune`'s (the skill stays
    within 150 lines).
  - Step 4's question for a move is worded in `register.md`.
  - `argument-hint`, the description and the new `Bash(...)` rule.
- `skills/setup/register.md` (new): the check, the run after the yes, the report.
- `tests/test_register_move.py` (new): R1–R14's tests.
- `tests/test_register_github.py`: `test_a_leftover_file_is_named` asserts the way on (R13).
- `tests/test_record_lifecycle.py`: the register table goes the way setup's does, and
  `cmd_register_move` joins `PASSES_ON`; `_remade_on_tip` takes `_remake_record`'s reader key.
- `tests/test_modules.py`, `tests/test_skills.py`, `tests/test_retro.py`: the new names in the
  lists they pin (closing's and register_github's entries, the register's namers, git-passed
  helpers, `_record_pr`'s callers, setup's side files).
- `.sdlc/work/589-register-moves-to-issues/checks.md` (new): R15's and R16's checks.
- `docs/REFERENCE.md`: *The register on GitHub issues*.
- `docs/PROCESS.md`:
  - the register move's lifecycle diagram;
  - setup's `calls:` list.
- `AGENTS.md`:
  - *Only the named steps push*;
  - *The register*;
  - `RECORDS` mentions, wherever a list of record kinds is restated.
- `docs/FEATURES.md`: setup's `register` argument. `scripts/closing.py`'s `_push_change()`
  docstring: a register move's branch.

## Work order

1. **R10: the config edit.** `_backend_edit()` on text: replace, add to the table, or append it,
   checked by `tomllib`. Pure, `portable`.
2. **R1–R4: the check, local mode.**
   - Refusals (R3), the fresh read and the edit set: `file`, `filed`, `update`, `already`.
   - The read-back check through `view()`, the key, the question and the preview (R2).
   - Nothing filed yet.
3. **R5, R6, R7, R11, R14, R13: the local move.**
   - After the key: `register_github.plan(landing=True)` then `write()` with `keep_ids`.
   - The two-path commit under one lock hold.
   - The words of `leftover_register()`, and `seed_notes()`'s fallback.
4. **R8, R9: a stopped move and no rename.**
   - The `move:<id>` record, so an update the move made isn't a clash.
   - `_renames()`' refusal under `keep_ids`.
5. **R12: through a pull request.**
   - The record kind, its table, branch name and the hooks in `_record_pr()`.
   - The register branch of `_remake_record()`.
   - Retirement of what the base dropped.
   - Status's line.
6. **R15, R16: the skill, the docs, `checks.md`**, then the lists the docs restate.

## Tests

All in `tests/test_register_move.py` unless named; GitHub is `conftest.py`'s fake `gh`, the remote
`test_pull_request.py`'s bare repo.

- R1: `test_the_check_lists_every_entry_and_writes_nothing`
- R2: `test_the_preview_says_where_entries_go_and_who_reads_them`
- R3: `test_a_refused_move_writes_nothing`, one parameter per refusal
- R4: `test_a_key_from_another_register_is_refused`
- R5: `test_a_move_files_every_entry_and_commits_once`
- R6: `test_entries_after_a_move_read_as_the_file_did`
- R7: `test_a_claimed_entry_stays_claimed_after_a_move` and `test_next_entry_never_reuses_a_moved_id`
- R8: `test_a_move_never_renames_an_entry`
- R9:
  - `test_a_stopped_move_finishes_on_a_rerun_filing_nothing_twice`
  - `test_a_rerun_from_another_clone_files_nothing_twice`
- R10: `test_the_config_edit_keeps_every_other_byte` (`portable`)
- R11: `test_a_move_with_no_entries_only_sets_the_key`
- R12:
  - `test_a_move_is_proposed_on_its_own_branch`
  - `test_a_merged_move_finishes_with_no_commit`
  - `test_a_proposed_move_follows_the_register_on_its_base`
  - `tests/test_record_lifecycle.py`'s check of the new table
- R13: `test_no_leftover_is_named_after_a_move`, and `test_a_leftover_file_is_named` changed
- R14: `test_local_notes_stay_and_are_read_after_a_move`
- R15, R16: `checks.md`'s *Setup asks the move's question* and *The docs name the move*

## Rollback

`git revert` takes out the command, and nothing has run it in this repo, whose register stays a
file. A host that ran a move keeps what `git revert` of the plugin can't undo:

- **The issues it filed.** Close them on GitHub by hand.
- **Its commit on the base branch.** Undo it with `git revert <the move's sha>` in that host,
  which brings `inbox.md` back and sets `backend` to `"file"` again.
- **`REGISTER_SENDS`' `move:<id>` keys.** They are state in the git common dir, read by nothing
  once the command is gone.
