---
id: 510
slug: landing-preview-says-what-changed
kind: plan
created: 2026-12-21
updated: 2026-12-21
---

# 510 — The landing's question leads with what changed since the last one shown · plan

> Written after reading `landing.py`'s `land_shown()` and `cmd_land_check()`, `factory.py`'s
> `_preview_cut()`, `_write_atomic()`, `_slot_dir()`, `main_checkout()`, `change_root()`,
> `find_change()` and `autopilot_running()`, the land skill's Steps 0–2, and the preview tests in
> `tests/test_skills.py`.

## Files to change

- `plugins/factory/scripts/landing.py`: `LAND_SHOWN`, `LAND_SHOWN_TEXT`; `land_blocks()` split out
  of `land_shown()` (which joins them, its text unchanged); `block_items()`, `read_shown()`,
  `shown_changes()`, `write_shown()`, `_shown_display()`; `cmd_land_check()` gains `asking`, the
  refusal (R7), `changed` and `preview`, and its docstring says what it writes (R10).
- `plugins/factory/scripts/factory.py`: `cli_land_check` gains `--asking`, passed through.
- `plugins/factory/skills/land/SKILL.md`: Step 0 names `changed` and `preview` among
  `land-check`'s keys; Step 2 opens with the `land-check <NNN…> --asking` run and asks from it, the
  preview clause naming `land-check --asking`'s `preview` (R9).
- `tests/test_land.py`: the tests R1–R8 name.
- `tests/test_skills.py`: `PREVIEW_NAMES["sdlc-factory:land"]` (R9).
- `tests/test_land.py::test_an_unset_probe_runs_nothing_and_land_check_reads_as_before`: its pin
  of `land-check`'s keys gains `changed` and `preview`; `tests/test_autopilot.py::
  test_every_signal_has_a_kind` stubs `land_blocks()`, which `cmd_land_check()` now calls, in
  place of `land_shown()` (found by the full run).
- `AGENTS.md`: the WAIT invariant names `land-check`'s `preview` (R10).
- `plugins/factory/README.md`: *Short questions, the full terms one answer away* names the record,
  the text file and the preview opening with what changed (R10).
- `.sdlc/work/510-landing-preview-says-what-changed/checks.md` (new): `## The docs name the landing's
  shown record` (R10).

Reused, not re-derived: `factory._preview_cut()` for the cut, `factory._write_atomic()` for both
writes, `factory._slot_dir()` for the git common dir, `factory.main_checkout()` for the relative
path, `factory.change_root()` + `factory.find_change()` for pruning, `factory._utc_now()` for the
time, `factory.autopilot_running()` and `AGENT_SESSION_ENV` for the refusal.

## Work order

1. **Reading the difference, read-only.** `land_blocks()`, `block_items()`, `read_shown()`,
   `shown_changes()`; `cmd_land_check()` gives `changed` and `preview` (cut naming no file). Tests:
   R5 (same terms with a record), R1 (nothing written without `--asking`), the R8 corrupt-record
   half. Each test writes a record by hand, so this slice stands without the writer.
2. **Writing it as the question is asked.** `--asking` (CLI and `cmd_land_check`), `write_shown()`
   with pruning, the preview naming the text file, the `OSError` warning. Tests: R2, R3, R4's two,
   R6, R8's write half.
3. **The refusal.** `--asking` refused in an agent's session and under autopilot. Test: R7.
4. **The skill and the docs.** Step 2's run and preview clause, `PREVIEW_NAMES`, AGENTS.md, the
   README, `checks.md`. Tests: `test_skills.py`'s preview, dialog and rule tests; the check (R10).

## Tests

- R1 `test_land_check_without_asking_writes_nothing`: a plain run creates neither file, and leaves
  hand-written ones byte for byte.
- R2 `test_asking_records_only_a_question_asked`: `--asking` on a clear batch and an empty batch
  writes nothing; on a batch with a signal writes both.
- R3 `test_the_shown_record_keeps_each_change_until_it_is_gone`: a change left out keeps its entry;
  one whose worktree is gone loses it.
- R4 `test_land_check_names_a_line_gained_between_two_questions`,
  `test_land_check_names_a_line_gone_and_one_changed` (the `−` side, round 1),
  `test_two_copies_of_an_item_count_as_two` (multiples, round 1),
  `test_changed_names_who_joined_and_who_left`, `test_an_item_carries_its_parts_head` and
  `test_every_single_line_land_blocks_writes_is_an_item_of_its_own` (the single-line labels kept in
  step with `land_blocks()`, round 1).
- R5 `test_the_terms_are_the_same_with_a_record`.
- R6 `test_the_preview_leads_with_what_changed_and_names_its_file`.
- R7 `test_asking_is_refused_to_an_agent_and_to_autopilot`.
- R8 `test_a_broken_shown_record_is_a_warning_never_a_refusal`: a corrupt record (a bad top
  level, an entry with no `lines`, an entry that isn't a mapping: round 1), and a write that
  raises `PermissionError` (standing in for a read-only common dir: chmod on `.git` would also
  break the git reads the run makes first).
- R9 `test_every_wait_names_its_preview`, `test_every_wait_asks_in_a_dialog` and the rule tests
  in `tests/test_skills.py`.
- R10 the `checks.md` section.

## Rollback

`git revert` undoes all of it. It doesn't remove the two files a landing wrote in the git common
dir, `sdlc-factory-land-shown.json` and `sdlc-factory-land-shown.md`, which nothing reads once
reverted: `rm "$(git rev-parse --git-common-dir)"/sdlc-factory-land-shown.*`.

## Departures from the spec's design

- **An item's head after a single line.** The spec's head is the last `  <Head>:` line. But
  `  Skills' cases (…): <scope>` is a single line with `  - failed: …` items under it and no head
  line, and a single line after a list (`  Host's probe: …` after `Person's steps`) has the same
  indent as an item's continuation. So `block_items()` knows the single lines `land_shown()`
  writes by their labels (`Impact`, `Skills' cases`, `Host's probe`, `Deploy after its close`,
  `Cleanup after its close`): each is its own item with no head, ends the item before it, and its
  label is the head of the `  - ` items under it (`+ Skills' cases: failed: …`). Raised as a
  `[default: spec]` decision.
- **No record yet.** R8 counts a record that is "missing" as none with a warning. A record file
  that doesn't exist yet (every first landing) is none with no warning; a record missing its
  keys is the wrong shape, and warns. Raised as a `[default: spec]` decision.
- **Pruning.** `find_change()` reads the checkout's own branch, so from the main checkout an entry
  is kept while `find_change(change_root(root, change), change)` finds its folder.
