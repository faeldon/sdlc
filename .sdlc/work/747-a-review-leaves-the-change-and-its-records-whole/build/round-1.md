Round 1 of change 747 is built and left uncommitted, and the repo's full gate passed on it. The second `check 747` run said the code had already passed (2026-12-30T17:53:19Z), so nothing ran again. Both `checks.md` checks pass under `accept 747`.

# Build report: 747, round 1

## Slices built

1. **R16, the light panel reads one config.** `panel_reading()` takes the floor reviewers from `cfg["light"]["reviewers"]` and the skippable ones from `skippable_reviewers(cfg, tier)`. It no longer loads the base branch's config a second time. `REFUSED_UNFLOORED` and its branch are gone; nothing could reach that case.
2. **R10–R11, one lock for `decisions.md`.** `DECISIONS_LOCK` (`sdlc-factory-decisions.lock`, in the git common dir) is held by `tell`, `decisions` and `answer` from their read of the ledger to their write.
   - Each waits up to 30 seconds (`DECISIONS_LOCK_WAIT`).
   - If it can't get the lock it refuses and writes nothing. `tell` keeps the words in `runs/tell.md`.
   - All three now write through one function, `_write_decisions()`. The body of `cmd_decisions` moved into `_file_decisions()`, which sits above it so the command's adapter stays beside its handler.
3. **R12–R15, a finished round keeps its findings.**
   - `verdicts --record` writes a vouched `build/round-<n>.finished` file for a round that is complete. It holds one line, `FINISHED: <reviewers>`.
   - `finished_marked()` accepts the file only when the records ledger vouches for it and it names at least one reviewer, all of whom reviewed.
   - Each round now carries `finished = complete or marked`. The findings readers (`carry`, `agent_findings`, `write_findings`, `earlier_nits`) use it. `complete` and `answer_round` are unchanged, so a mark never narrows a review.
4. **R1–R7, a reviewer's shell can't change the worktree unnoticed.**
   - `SHELL_ROLES` lists six roles: arbiter, code, behaviour, docs, security, test. For a session of one of these, `cmd_agent` reads the worktree (tree, index, stash) before and after it runs.
   - If files or index entries outside the change folder moved, it writes a vouched `runs/moved.<session>.md` and stops. The record says what moved, the session's role, task and time span, the other sessions running then (`RUNNING:`), the git commands it ran, and the `UNDO:` lines that put the files back (or `HAND:` lines where an index entry needs restoring by hand).
   - The script never puts anything back itself. A run already under way carries on, and the moved record is a stop until the person removes it.
   - `MOVED_RECORD` is named so because an existing constant is already called `MOVED`.
5. **R8–R9, how to run the code from before the change.** A new `## before` part in `prompts/common.md` is added to the end of every shell role's prompt. It shows how to extract the code from before the change with `git archive` into a temp folder (POSIX and PowerShell forms). It also says never to copy the worktree, since the copy's `.git` file points back at this worktree's index.
   - The starting commit comes from `_fork()`. For a landing task it uses `_land_fork()`, which `_land_diff()` now uses as well.
   - The 22 recorded prompt copies in `tests/prompts/` were re-recorded; the only change is this added part.
6. **R17, the docs.** The factory README has two new rows in its records table (`runs/moved.<session>.md`, `build/round-<N>.finished`), a sentence naming the decisions lock, and its `findings.md` row now says "every finished round". `checks.md` has two sections pinning these.

## Tests added and each requirement's broken run

Each test was seen red before its code existed. Each break below was made with Edit, failed on its assertion, was put back with Edit, and passed again.

- **R1:** I made the check ignore the stash, and `test_a_reviewer_that_stashes_stops_the_run` failed. I made it ignore the index, and `test_a_reviewer_that_stages_from_a_copy_stops_the_run` failed.
- **R2:** I emptied the list of running sessions, and `test_the_moved_record_names_who_ran_and_its_undo_puts_it_back` failed on its `RUNNING:` assertion. I wrote the undo without `--source`, and the same test failed because the files stayed moved after the undo.
- **R3:** I left the moved record out of `edit_problems`, and `test_a_moved_record_is_a_stop_until_the_person_clears_it` failed: verdicts said `review`, not `stop`.
- **R4:** I dropped the change-folder filter, and separately read the index as raw bytes. Each time `test_what_the_script_and_a_reading_git_do_never_trip_the_check` failed with exit 1.
- **R5:** I made the check restore the files itself, and `test_the_check_puts_nothing_back_itself` failed.
- **R6:** I made `complete` need a mark, and `test_a_run_in_flight_needs_no_new_record` failed.
- **R7:** I dropped `docs` from `SHELL_ROLES`, and `test_shell_roles_are_every_agent_with_a_shell_that_may_not_edit` failed on the list.
- **R8:** I skipped landing tasks in `_fork()`, and `test_every_shell_role_s_prompt_says_how_to_run_the_old_code` failed on the `747-land-review-behaviour` case.
- **R9:** I had the prompt's way copy the worktree instead, and `test_a_git_command_in_the_old_code_s_folder_leaves_the_worktree_alone` failed on its `.git` assertion.
- **R10:** With the shared write function but no lock, all three cases of `test_tell_decisions_and_answer_at_once_keep_every_line` (tell+decisions, decisions+tell, answer+decisions) failed with lost lines.
- **R11:** I swallowed the refusal, and `test_a_held_decisions_lock_refuses_and_keeps_the_words` failed: `tell` exited 0.
- **R12:** I made `finished()` return `complete`, and `test_a_round_that_finished_keeps_its_findings_when_a_reviewer_joins` lost its findings. I removed the `record_finished` call, and the same test failed on its mark assertion.
- **R13:** I made `answer_round` treat a marked round as settled, and `test_a_finished_mark_never_narrows_a_review` failed: it named the sensitive delta.
- **R14:** The same `finished()` break failed the "docs joins", "full depth" and "restart" cases of the R12 test.
- **R15:** I skipped the vouch, and the "by hand" case of `test_an_unvouched_or_hollow_mark_finishes_nothing` failed. I skipped the check that every named reviewer reviewed, and the "hollow" case failed.
- **R16:** Proved by the `checks.md` check "No unreachable floor case". There is also `test_the_panel_reading_loads_no_second_config`, which went red against a `base_config` set to raise.
- **R17:** Proved by the `checks.md` check "The README names the new records".

## Tests updated

The mend prompts of shell roles now end with the `before` part. Eight exact-match assertions were updated to expect it:

- `test_unrun.py::test_an_unrun_line_without_a_refusal_is_no_verdict`
- `test_factory_agent.py::test_a_bare_changes_is_mended_then_reasked_then_handed`
- three in `test_land.py`: the no-verdict, bare-changes and unrun landing mends
- `test_machine.py::test_an_unrun_mend_holds_its_session_whole`

The first full gate failed four guard tests, all now fixed:

- `test_registry`: the `decisions` adapter wasn't beside its handler. Fixed by moving `_file_decisions` and `_write_decisions` above `cmd_decisions`.
- `test_train_lifecycle`: the list of functions that read the train state now names `_land_fork` in place of `_land_diff`.
- `test_git_reads`: the lock's poll loop now calls `_git_forget()` after its sleep.
- `test_windows`: a portable helper's writes in `test_factory_edits.py` now pass `newline="\n"`.

## Notes

- **Undo commands differ slightly from the spec's wording.** They are `git update-index --add --cacheinfo …` and `git rm --cached -q -f -- …`. The extra `--add` and `-f` make each undo line run without git refusing it.
- **R6's test compares before and after.** It checks the readings before and after `verdicts --record` rather than against old code.
- **Tests not committed first.** The spec asks for the failing tests to be committed before the code; a builder may not commit, so they are left uncommitted with the rest.
- **The fixture's second edit changes the file's size.** Without that, the edit reads as none to git within the same second.
- **`plan.md`** is still the unfilled template; I didn't write a plan, which a factory build doesn't require.
- **No `notes.md`** was written.

- PERSON: run a real round with reviewers in parallel and confirm no `runs/moved.*.md` appears for read-only reviewers (the spec's Verification), the maintainer

No `- DECISION:`, `- UNTESTABLE:` or `- SKIP REVIEW:` lines. The diff changes `factory.py`'s agent and records code, so the behaviour review is needed.

## Evidence

- `uv run --group dev pytest -q tests/test_land.py::test_a_landing_bare_changes_is_mended_never_arbitrated tests/test_land.py::test_a_landing_unrun_pass_is_mended_not_counted tests/test_land.py::test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped tests/test_machine.py::test_an_unrun_mend_holds_its_session_whole`: 4 passed.
- The four guard tests plus `tests/test_factory_decisions.py`: 383 passed.
- Before that, the edits, decisions, loop, depth and prompts files: 740 passed. `test_factory_edits.py` was run 3 times, 28 passed each time.
- `ruff check tests plugins`: clean. `ruff format --check`: 296 files already formatted.
- First `factory.py check 747`: red on the four guard tests named above.
- Second `factory.py check 747`: green, ending "✔ Validation passed". A third run reported that the code had already passed, so nothing ran.
- `sdlc.py accept 747`: `"problems": []`.
- Docs search: `git grep` for the lock names, `runs/edited.md`, `EDITS_ROLES`, `common.md`, "git common dir" and stash mentions across `README.md`, `docs/` and the factory README. Only the factory README restates these lists, and it was brought in line.
