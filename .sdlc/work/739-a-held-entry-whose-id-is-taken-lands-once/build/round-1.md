# Build report: 739, round 1

The change is built and uncommitted. A held entry whose id another entry has taken is now filed once, under the day's next free id, whichever way the change lands: local, pull request or direct. The id it was given is recorded before the first GitHub write, so a rerun after a stop keeps it. A green `factory.py check 739` covered the full gate, but my last two edits came after it: a paragraph in `docs/REFERENCE.md`, then `notes.md`. The doc edit voids that pass, so the gate runs again on this round; the doc and skill tests passed after it (920).

## Slices built

1. **One rename for every way of landing (R1, R2, R3, R5, R6, R8).** The rename moved out of `land_change._pr_register()` into `closing._branch_register_plan()`, which all four callers use; `_pr_register()` now just calls it. Before planning, it applies the change's recorded ids (`register_github.given()`). For each remaining clash it tries three things in order:
   - **Recorded id now taken:** if the clash is on an id this close recorded, it refuses, naming the held id, the recorded id and the issue that holds it.
   - **Text match (issues only):** an open entry holding the held text under another id is the one an earlier run filed on another clone, so its id is taken.
   - **Otherwise:** the day's next free id.

   With no clash it plans once and asks for no id. When given a fixed renaming (as `_register_beside()` passes), it gives no new ids, so the working copy gets the same id as the `Close` commit, or is left as it was.
2. **The record (R4, R7).** `register_github.give()` and `given()` keep `given:<change>:<old>` → `{state: done, to: <new>}` in `sdlc-register-sends.json`. Only two places write it, each right before the register's first write: `_close_commit()` on issues and `_step_register()`. `ids_used()` counts each recorded `to`.
3. **The report (R9, R10).**
   - `_composed()` folds the backend's same-moment rename (`plan["renamed"]`) into close's own, so the report always names the final id.
   - `_say_renumbered()` adds `renumbered_note` wherever the ids are only shown: `_close_refusals()`, `_landing_refusals()` and `_pr_commit()`.
   - The writing step clears the note. So does a direct landing's finish with the file register, where the pushed `Close` was the write.
4. **The `Close` message (R11).** A local close writes `Filed <old> as <new>` after its writes. `_pr_commit()` writes it only when the commit holds the register, i.e. the file register.
5. **One list of direct steps (R12).** `_direct_steps(c)` is used by both `_finish_direct()` and `_check_direct()`.
6. **Docs (R13).**
   - `skills/close/SKILL.md` Step 2 (before the question) and Step 4.
   - `skills/close/pull-request.md` Step 4: the waiting paragraph now gives the note, and the finished paragraph is new.
   - `docs/REFERENCE.md`: the *Its limits* bullet, the register paragraph, and the send-record paragraph.
   - `checks.md` section `## Close names a held entry filed under another id`: five `grep -qzE` lines with whitespace as a class, per your direction. Each matches wording this change adds, and I ran each one against the base branch's copy of its file: all five fail there.

## Tests changed beyond the new ones

- **One older test replaced.** R2 reverses 134's refusal, so `test_close_refuses_a_held_id_the_base_holds_otherwise_before_merging` became R2's test and R11's file-register case. R14 doesn't list it among the tests kept unchanged.
- **One stand-in widened.** A 243 test's `racing` stand-in for `_branch_register_plan` takes the new `given` keyword.
- **`_a_close()` refactored.** It now uses `_ready()` and takes `taken`, `said`, `held` and `direct`. `test_close_files_on_issues_once` itself is unchanged.
- **One test added beyond the spec's list.** `test_a_rerun_keeps_the_given_id_once_the_old_one_is_freed` covers R5's first sentence. With the record removed, R3's `pr` case stayed green because the text match found the posted entry anyway, so nothing proved the record was used.

## Proof each test can fail

Each break was a small Edit, the test run by name, then put back with Edit; no break is left in the tree.

- **R1:** the rename's early return made unconditional. `test_a_local_close_files_a_taken_id_under_the_next` went red: close refused, exit 1.
- **R2:** `_register_beside()` given `{}`. `test_a_local_close_on_the_file_register_renames_a_taken_id` went red on `register_left`.
- **R3:** both the record read and the text match emptied. `test_a_renamed_entry_is_filed_once_after_any_stop` went red in local, pr and direct.
- **R4:** a `give()` added to `_close_refusals()`. `test_only_the_writing_step_records_a_given_id` went red: a key was recorded by `--check`.
- **R5, text match:** text match emptied. `test_another_clone_finishes_a_renamed_entry_once` went red: a third id was given.
- **R5, recorded id:** `give()` removed from `_step_register()`. `test_a_rerun_keeps_the_given_id_once_the_old_one_is_freed` went red: `renumbered` was None.
- **R6:** the refusal branch made to return the bare plan. `test_a_given_id_taken_since_is_refused` went red on the refusal's text.
- **R7:** the `given:` count in `ids_used()` turned off. `test_an_id_a_close_gave_is_never_given_again` went red: it got `-1`, expected `-6`.
- **R8:** the no-clash early return dropped. `test_pr_register_plans_once_with_no_clash` went red on the plan count.
- **R9:** `_composed()` returned close's renames alone. `test_close_reports_a_same_moment_rename` went red in all six cases. I changed `["renumbered"]` to `.get()` so they fail on the assertion, not a KeyError.
- **R10:** the note never set. `test_a_check_shows_a_new_id_as_one_that_can_change` went red in all three ways; it too now uses `.get()`.
- **R11:** the `if files` condition dropped in `_pr_commit()`, then the local `Filed` loop emptied. `test_a_close_commit_names_a_new_id_only_when_it_is_final` went red for pr and direct, then for local in both test files.
- **R12:** `_check_direct()` back on its own list. `test_a_direct_check_lists_the_steps_its_finish_runs[issues]` went red.
- **R13:** proved by `checks.md`; it passes on this tree and each line fails on the base files.
- **R14:** the existing tests and the gate.

## Named runs

The five touched test files (`test_register_github`, `test_register_lands`, `test_pull_request`, `test_direct_landing`, `test_modules`): 967 passed, 1 skipped. `test_feature_map`, `test_skills`, `test_nothing_local` and `test_defaults`: 920 passed. `ruff check` and `ruff format --check` are clean.

## plan.md and notes.md

- **`plan.md`:** written in place of the unfilled scaffold, with `## Files to change` and the work order.
- **`notes.md`:** two unticked lines. `land_record.py` keeps its own copy of the rename pass, which could call `closing._renamed()`. And the "old id freed" test covers the PR finish only: a local close stopped one write at a time can't get past the archive's write, so R4's test is what proves the local close records the id.

## Decisions

- DECISION: [default: spec] Record an id the text match took as given too, so later reruns and `next-entry` hold it? Going ahead with recording it.
  - OPTION: record it — a later rerun on this clone keeps the id even if the entry's text changes; one more record
  - OPTION: record only ids this run picked — matches "given" literally; a rerun leans on the text match again
  - WHY: the spec defines `fresh` as "the part this run gave that no record held", and the taken id is one no record held
- DECISION: [default: spec] What R6's refusal tells the person to do. Going ahead with "give the held entry a new id from `next-entry`, ship again, then close again".
  - OPTION: new id, ship, close — the record is keyed by the old id, so it stops applying and nothing else is needed
  - OPTION: retire the other entry — works only when the other entry is the person's own to retire
  - WHY: the spec names the refusal but not the way on, and a new held id is the step that always works

- UNTESTABLE: none

## Evidence

- **R1 and R3, before the change:** `uv run --group dev pytest -q tests/test_register_github.py -k "test_a_local_close_files_a_taken_id_under_the_next or test_a_renamed_entry_is_filed_once_after_any_stop"`. R1 failed (close refused: `give the held entry a new id`). R3 failed for local (refused), and for pr and direct at stop 5 (two ids, `2026-12-02-3` beside `-2`).
- **R4–R7, R9–R11 on issues, first run:** 6 failed, 8 passed. R4 and R5 failed on a fault in the tests' stop loop. R9's 4 cases failed because the test patched this file's copy of `sdlc` while the close runs `test_pull_request`'s. After those test fixes all passed; R9 also needed an older `createdAt` on the injected comment.
- **Touched files:** `uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_register_lands.py tests/test_pull_request.py tests/test_direct_landing.py tests/test_modules.py`: 967 passed, 1 skipped in 455s.
- **Broken runs:** each break above, run by name, failed on its assertion, and each test passed again once the code was put back.
- **Full gate:** `factory.py check 739` printed `✔ Validation passed` at the end. Its second run said "this code already passed an earlier check… nothing ran".
- **Lint:** `ruff check scripts tests`: all checks passed. `ruff format --check scripts tests`: 245 files already formatted.
- **After the last doc edits:** `pytest -q tests/test_feature_map.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py`: 920 passed.
- **`checks.md`:** its `sh` block passes on this tree, and each of its five lines fails against `git show HEAD:` copies of the three files.
- **Untouched state:** `git log --oneline -1` is still `75dc1e74`, and `git status --short .sdlc/work/inbox.md` shows nothing.
- **Docs search:** `git grep -n "register-sends\|REGISTER_SENDS\|renumbered\|_check_direct\|_finish_direct\|ids_used" -- docs README.md AGENTS.md plugins/factory/README.md guide`. It found REFERENCE.md's send-record paragraph, which now names the `given:` record, and CONTRIBUTING.md's module table, which needs nothing. An earlier `git grep` for `renumbered`, `however the change lands`, `next free id` and `next free one` found the *Its limits* bullet, now changed. `skills/retro/pull-request.md`'s `renumbered` is the record landing's and isn't touched.
