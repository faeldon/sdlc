# Build report: 843, round 1

All three parts are built and the full gate passed: remote run 53236762101, and both plugins validate. Everything is left uncommitted and HEAD hasn't moved.

## Slices built

1. **One yes, one landing (R1–R9).**
   - A person's begin now marks the question's record `train_began` with the train's `began`.
   - The mark is written after every refusal and right before `_bring_up_behind()`, and only when at least one change is moving. If every change is then left out, the mark is taken back.
   - `mark_shown()` rereads the record and refuses if it is gone, won't read, or has a different `asked`. The begin then refuses too, with its pull lines, and writes no state.
   - `used_refusal()` is read first in both `asked_refusal()` and `way_refusal()`. It names every change given, and the train when the mark is text.
   - `shown_used()` reads any value other than absent or `null` as used.
   - The test driver's `asked_about()` writes a fresh record when the old one is used.
2. **Autopilot's summary lists the notes (R10–R13).** `write_summary()` reads each landed change's commit through `closes()` and `train.commit_notes()`. The unchecked notes go first, then the plain ones. With no `Close`, the line says `its commit unknown; its approver's notes unread`. The base lookup moved out of the loop.
3. **A first landing's words for a round's file (R14–R18).** `_ship_args()` now splits its strays through `_strays_said()`:
   - Paths in `owners["before"]` get `BEFORE_SAID` plus `FIRST_BEFORE_WAY` (stage it, or move it out).
   - Every other stray keeps today's words, listed first.
   - The plain line is `FIRST_BEFORE_PLAIN`, followed by `OTHERS_UNSNAPPED` when there are other strays, and stays `UNSNAPPED` when there are none.
   - The put-back's words (`unmade_said()`, `BEFORE_WAY`) are unchanged.

## Tests added and what each break showed

Every break below was made with a small edit, run by test name, and failed on an assertion. Each was then put back and rerun green.

- **R1:** I removed the used check in `asked_refusal()`. All 3 cases of `test_a_persons_answer_begins_one_train` failed (landed, put back, left out).
- **R2:** I removed the used check in `way_refusal()`. `test_way_direct_refuses_an_answer_already_used` at first still passed, because `asked_refusal()` runs next and refuses in the same words. I added the case only `way_refusal()` decides: a used record plus a change the question never asked about. With that case, it fails.
- **R3:** The same break as R1 failed `test_a_used_record_covers_no_change`, which got 835's "didn't ask" words instead.
- **R4:**
  - An early mark put right after `asked_refusal()` failed 6 cases of `test_a_begin_refused_before_its_train_leaves_the_answer` (not ready, impact, pr-check, direct unoffered, cases unseen, checks unshown).
  - Moving that mark to the top of the begin failed the `under way` case.
  - Disabling the undo failed the `bring-up` case.
- **R5:**
  - Skipping the `asked` comparison and swallowing the write error failed the `rewritten` and `write fails` cases of `test_a_begin_that_cant_mark_its_answer_refuses`.
  - Ignoring the mark's why in the begin failed the `gone` case.
- **R6:** Disabling the undo also failed the `undo fails` case.
- **R7:** Letting `--by auto` mark too failed `test_a_used_answer_holds_no_train_up`, on the record's bytes. That test runs a real `train --run` loop and a marshal's add.
- **R8:**
  - Reading a falsy mark as unused failed 4 cases of `test_any_mark_reads_as_used` (`""`, `False`, `0`, `[]`).
  - Having `read_shown()` reject a marked record failed `test_a_marked_record_still_says_what_changed`.
  - Carrying the mark into a new question failed `test_asking_again_writes_an_unused_record`.
- **R9, R13, R18:** These are proved by `checks.md`. `sdlc.py accept 843` passed all three. Each grep fails against the base branch's copy of its file.
- **R10:** Putting the plain notes before the unchecked ones failed `test_the_summary_lists_each_landed_change_s_notes`.
- **R11:** Dropping `NOTES_UNREAD` failed `test_the_summary_says_when_a_change_s_notes_are_unread`.
- **R12:** Writing the summary without `_placeholders()` failed the notes test on the raw temp path.
- **R14:**
  - Using 828's `BEFORE_WAY` at a first landing failed 7 tests, including both snapshot cases of `test_a_first_landing_names_a_file_a_patch_round_changed` and the changed case of `test_a_file_there_before_a_round_opened_is_none_of_its`.
  - Keeping `UNSNAPPED` as the plain line failed the plain-line assertions.
- **R15:** Removing `unreviewed=` from `land_message()` failed the `stage` case of `test_following_the_first_landing_s_words_keeps_the_round_s_edit`. The `move` case tests behaviour that was already there; only the R14 words break reaches it.
- **R16:** Listing the stray after the round's file failed both cases of `test_a_first_landing_words_a_round_s_file_and_a_stray_apart`.
- **R17:** The listed existing tests pass unedited (10 passed).

## Changes to existing tests beyond the spec

The spec says only one existing test's expected words change, and that holds. Two other existing tests began twice on one answer, so I changed their setup, not what they expect:
- `test_only_a_direct_train_records_its_way` now asks again with `land-check --asking` before its second begin.
- `_kept_to_resolve()` in `tests/test_land_base.py` now calls `asked_about()` before a person's begin.

## Decisions

- DECISION: [default: spec] `shown_used()` and `mark_shown()` live in `train.py`, not `landing.py` as the spec's Design says. Going ahead with `train.py` unless told otherwise.
  - OPTION: `train.py` — `test_the_line_between_landing_and_its_modules_holds` (500 R6) requires a landing.py function that only train.py calls to live there, and the gate passes; the record's reads and writes are then split across two modules
  - OPTION: keep them in `landing.py` — one owner for the record, as the spec wanted; this needs a reason for landing.py to call them itself, or an exception to 500 R6
  - WHY: the spec's own *Modules loaded by path* line defers to `tests/test_modules.py`. `LAND_SHOWN`'s comment now names `train.mark_shown()` as the second writer.

- FINDING: The spec's Verification says only `test_a_file_there_before_a_round_opened_is_none_of_its` needed an edit. Two more existing tests began twice on one answer and needed a question asked again between begins, as described above.

## Other notes

- `plan.md` is still the unfilled scaffold it started as. I wrote no plan.
- Nothing is left in `notes.md`.
- No `- UNTESTABLE:` or `- PERSON:` lines: every requirement has a test or a check.
- No `- SKIP REVIEW:` lines, because the diff touches `landing.py`, `train.py` and `autopilot.py`, which are all sensitive paths.
- I updated `cmd_train()`'s and `write_summary()`'s docstrings to match.

## Evidence

- **Slice 1's new tests:** `uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "answer or used or mark" …` gave 30 failed before the code and 109 passed after. After the move to `train.py`, the 8 named tests (29 cases) passed.
- **Slice 2:** `pytest tests/test_autopilot.py -k "notes_are_unread or landed_change_s_notes"` gave 2 failed on their assertions before the code. `-k summary` then gave 5 passed.
- **Slice 3:** `pytest tests/test_land.py -k first_landing tests/test_land_base.py -k "first_landing or there_before_a_round_opened_is_none"` gave 7 failed on the missing `FIRST_BEFORE_WAY` before the code and 11 passed after. The 6 R17 test ids by name gave 10 passed.
- **Acceptance checks:** `SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 843` gave `"passed": true` with no problems. A grep of each pattern against `git show HEAD:<file>` failed for all 7 patterns.
- **First full gate:** `factory.py check 843` was red on 3 tests:
  - the module line, asking for `shown_used` and `mark_shown` to move;
  - `test_a_kept_far_behind_change_stops_where_it_was`, refused on the used answer;
  - an unused `monkeypatch` fixture in the new autopilot test.
- **After the fixes:** `test_modules.py` and the kept test gave 257 passed, and the fixture check passed. The second `factory.py check 843` exited 0: remote gate run 53236762101 passed, and `✔ Validation passed` for both plugins. `ruff check` and `ruff format --check` are clean.
- **Doc sweep:** `git grep` for `land-shown`, `LAND_SHOWN`, `asked_refusal`, `way_refusal`, `835`, `summary.md`, `what landed,`, `remove each, or stage it with git add` and `as it is with no patch round`, over `README.md`, `docs/`, `plugins/factory/README.md`, the skills and the touched modules' docstrings. Each restatement of the begin's refusals, the summary's contents and the first landing's words is now in line.
