I built the change. The full gate passed on its second run, and nothing in the code changed after it. The first run was red on one test, described below.

## Slices built

1. **pr-check's `direct` part (R1).** `closing._direct_offer()`'s reading is now `direct_reading()`, which needs no `_Close`. Close's `--check` and run, and `cmd_pr_check()`, all read through it. pr-check reports `direct` only where close would go the pull-request way (the base's committed `land`). Otherwise the part is null, which matches close `--check`, which has no `direct` on a base that lands here. `_base_line()` now also returns the remote's tip, so pr-check makes no second `ls-remote`.
2. **The question (R2–R5).** `_pr_reading()` returns pr-check's `direct` as a third value. `land_question()` and `land_short()` take the offer only when it is offered, the base lands through pull requests and the batch isn't clear. They add `DIRECT_SAID`, `DIRECT_JOINS` (for a change the marshal may add) and `DIRECT_SHORT`, and the answer `yes, land directly`. `dialog_answers()` is unchanged, so `leave one out` becomes typed. `write_shown()` records `direct: true`.
3. **Begin (R6, R7).** There is a new `train --way direct` flag. `train.way_refusal()` refuses before the pull and before any state is written; the offer is checked again after begin's pull. A direct train writes `"way": "direct"` into its state.
4. **The close (R8–R13).**
   - `landing._direct_close()` reads `close --check`, stops rather than proposing (R9), sets the mark `direct: {commits}`, then runs `close <NNN> --way direct --approved <direct.approves>`.
   - `_direct_closed()` records the change landed through `closed_on_base()` (which now also accepts `way=direct` for a marked change) and `finished()` (which takes `k` from the mark and drops it). Otherwise it reads `--check` again: with no record it clears the mark and records the stop, with `git pull --ff-only` as the way on.
   - `_direct_resume()` handles a rerun on a marked change, before `_pr_first()` and `_close_guards()`.
   - `train --stop` leaves a marked change and lists it under `left_direct`; `train --eject` refuses one.
5. **Skill and docs (R16, R17).** Updated `pr.md`, `SKILL.md`, `resume.md`, AGENTS.md (the push bullet, the pull-request landing paragraph, autopilot), the factory README, REFERENCE.md (*A direct train* and pr-check's part), and one sentence in PROCESS.md's member section. `checks.md` has both sections. Both pass the read-only list and exit 0 under `sh -e`.

## Tests

The new file is `tests/test_land_direct_train.py`, with 30 tests, all passing. R2's expected text is today's `land-check` output, recorded before any landing code changed.

**Proved it can fail**, one break per requirement, each test going red on its assertion and then put back with Edit:
- **R1:** with pr-check's land check dropped, the `local` case of `test_pr_check_and_close_check_read_direct_alike` went red. Dropping only the remote tip changed nothing, because every case has the local base equal to the remote's.
- **R2:** with a clear batch offered the answer, the `clear` case of `test_the_question_is_today_s_unless_direct_is_offered` went red.
- **R3:** without the direct answer in the answers, `test_a_qualifying_account_is_offered_the_direct_answer` went red.
- **R4:** without `DIRECT_JOINS`, `test_the_direct_terms_name_the_push_and_no_pull_request` went red.
- **R5:** with `direct` never written, `test_the_shown_record_says_whether_direct_was_offered` went red.
- **R6:** with `way_refusal()` passing everything and the check after the pull removed, all six cases of `test_way_direct_refuses_at_begin` went red.
- **R7:** with `state["way"]` never set, `test_only_a_direct_train_records_its_way` went red.
- **R8:** with the direct dispatch never taken, `test_a_direct_train_lands_each_change_with_no_pull_request` went red.
- **R9:** falling back to `_pr_propose()` turned the `role lowered` case of `test_a_direct_train_stops_rather_than_proposing` red. The deploy and fold cases passed even before this change, because today's proposal path stops on both too.
- **R10:** without the `joined` check, `test_a_change_the_marshal_adds_to_a_direct_train_is_proposed` went red.
- **R11:** with `_direct_resume()` always clearing, `test_a_direct_close_stopped_after_its_push_is_finished_on_rerun` went red (pr-check refused a base that was behind).
- **R12:** with the mark kept after a refusal, `test_a_lost_race_stops_the_direct_train_cleanly` went red.
- **R13:** with stop and eject not reading the mark, `test_stop_and_eject_leave_a_change_handed_to_close` went red. With the reading's new step 0 not reading the mark, `test_a_direct_close_the_train_never_heard_finish_is_recorded_landed` went red.
- **R14:** this change adds no code for it. Core already reads `way=direct`, and R8's test asserts `closed_changes()` and `landedvia`. There was no break to make.
- **R15:** the gate runs the five named files unchanged.
- **R16, R17:** these are `checks.md` checks. Each went red with its prose removed (SKILL.md's `--way` sentence, the README's "on the plain `yes`") and green once it was put back.

**Named runs:**
- `tests/test_land_pr.py`, `test_direct_landing.py`, `test_train_lifecycle.py`, `test_modules.py`, `test_short_questions.py`: 419 passed.
- `test_feature_map.py`, `test_skills.py`, `test_factory_docs.py`, `test_train_lifecycle.py`: 831 passed.
- `pytest --static`: 8 passed.

**Notes:**
- The first `check` was red on `tests/test_land.py::test_an_unset_probe_runs_nothing_and_land_check_reads_as_before`, which pins `land-check`'s keys exactly. `land-check` now carries `direct` only when pr-check gives one, and the rerun was green.
- `test_agents_md_fits_100_columns` made me rewrap the tail of AGENTS.md's *Only the named steps push* bullet, so that part of the diff is noisy.
- `plan.md` is still the unfilled scaffold; I wrote no plan.
- Nothing left in `notes.md`.

- DECISION: [default] When a change handed to a direct close has lost its worktree, the train reading finishes it if its `Close` is on the base, and records it landed. That is a live → landed move by `train`, which `MEMBER_LIFECYCLE` doesn't declare, the same as today's finish of a proposed change in the same step. Going ahead with it.
  - OPTION: finish it in the reading — the train goes on after a kill between close's finish and the train's write; the table still understates this move, as it already does for a proposed change
  - OPTION: stop with "worktree is gone" — the table stays exact; the person must run `train --stop` to free the train
  - WHY: REVIEW.md's rule against a state no step clears, and the spec's "every way out clears the mark"
- DECISION: [default] pr-check's `direct` is null where the base branch lands here, even with `[git] direct` set. Going ahead with null.
  - OPTION: null — matches close `--check`, which reports no `direct` on a local landing, so R1's `local` case agrees
  - OPTION: `direct_reading()`'s not-offered part — says why, but disagrees with close `--check`
  - WHY: R1 requires the two readings to agree in the `land = "local"` case
- DECISION: [default] `land-check` carries `direct` only when pr-check gives one. Going ahead.
  - OPTION: only when given — `test_land.py`'s pinned keys stay as they are, which R15 requires
  - OPTION: always, null on a repo with none — one fixed shape, but it changes an assertion R15 forbids changing
  - WHY: R15
- DECISION: [default] `train --stop` lists a change handed to a direct close under its own key, `left_direct`, not inside `left_proposed`. Going ahead.
  - OPTION: `left_direct` — autopilot's reading of `left_proposed` (which words "#<number>") is untouched
  - OPTION: inside `left_proposed` with no number — one list, but its words would read "#None"
  - WHY: R13 asks only that the change be listed with `/sdlc:close <NNN>` as the way on
- FINDING: R9's fold case can't come from close for a change that was never proposed: `_sort_fixups()` sets no fold without a pull request number, and gives a `foreign` refusal instead. The test stands in for `--check`'s reading to show the guard holds, but no real run reaches it.
- PERSON: run a direct train against a real host whose base branch has `[git] land = "pr"` and `[git] direct` set, with two ready changes, from an account at or above the floor. Check the dialog shows `yes, land directly` with `leave one out` typed; that on it the remote's base gains both `Close` commits in order, each with `Sdlc-LandedVia: way=direct`, and no pull request is opened; and that an account below the floor sees today's question. This pushes to a real base branch. The maintainer.
- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest tests/test_land_direct_train.py -q`: red first at each slice on the missing name or behaviour, then 30 passed. Each broken run went red on the assertions listed above, then passed once restored.
- `uv run --group dev pytest tests/test_land_pr.py tests/test_direct_landing.py tests/test_train_lifecycle.py tests/test_modules.py tests/test_short_questions.py -q`: 419 passed.
- `uv run --group dev pytest tests/test_feature_map.py tests/test_skills.py tests/test_factory_docs.py tests/test_train_lifecycle.py -q`: 831 passed.
- `uv run --group dev pytest --static -q`: 8 passed.
- `uv run --group dev ruff check scripts plugins tests` and `ruff format --check`: clean.
- The two `checks.md` blocks under `sh -ec`: exit 0 each. Under `landing.read_only_command()`: None for each.
- `git grep` over README.md, docs/, the factory README and skills, and AGENTS.md for `--impact <NNN>`, `left_proposed`, `close_plans`, `asked, batch`, pr-check's parts and the question's answers found two places to bring in line: `resume.md` (now names `left_direct`) and PROCESS.md's member paragraph. `land it directly` turned up only PROCESS.md's proposal paragraph, which still holds.
- `factory.py check 686`, first run: red on `tests/test_land.py::test_an_unset_probe_runs_nothing_and_land_check_reads_as_before`. Second run, after the fix: green, with "✔ Validation passed". A third call said the code had already passed and ran nothing.
