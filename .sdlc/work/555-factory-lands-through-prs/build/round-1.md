I built 555: where the base branch's `[git] land` is `"pr"`, the factory now proposes each change through its own pull request and finishes it once GitHub merges it. The full gate passed on GitHub on the tree as it stands, with nothing edited since. An earlier session had built the code and its tests; this round added the docs and `checks.md`, fixed what my doc edits broke, and broke each requirement's code once to show its test fails. Everything is uncommitted.

## Slices
1. **The refusal retired** (R1, R2): `pr_mode_refusal()` and `PR_MODE` are gone. `land-check`, `train --begin` and autopilot's `--preview` and `--begin` now run `sdlc.py pr-check` first and refuse while a prerequisite isn't `met`.
2. **The question** (R3, R4): it says the batch is proposed, not landed. With `land = "local"` both texts are word for word as before.
3. **The new member state** (R18, R19): a change in a train can be `proposed`. `status` and the board show it as `waiting on #<n>`, from the train's state alone.
4. **Proposing and finishing** (R5–R9, R12, R17, R21): `land --close` reads `close --check` first, then proposes through `sdlc.py close`. The wait is recorded in the train's state, never in the change's worktree, and the same close finishes the change after the merge.
5. **Waiting, stopping, resuming** (R10, R11, R14–R16): the loop's `wait` step reads the pull request every 60 seconds for up to an hour, then stops with exit 0. The train never pushes a stale proposal again. `--stop` leaves a proposed change as it is, and `--eject` refuses one.
6. **A merge onto a moved base** (R13): the next change is restacked and gated again before it is proposed, and the move counts against `[land] moves`.
7. **Autopilot** (R20): a `wait` stop isn't treated as a stop. The run keeps building, re-reads the train at most once a minute and begins no second train.
8. **Docs** (R22):
   - REFERENCE.md gains *A factory landing*, and its *Its limits* bullet is replaced.
   - The factory README's land entry and *Autopilot* section describe proposing.
   - AGENTS.md's two sentences are rewritten within its line caps.
   - `docs/PROCESS.md`'s `MEMBER_LIFECYCLE` diagram gains `proposed`.
   - The land skill's new `pr.md` and its `resume.md`, the autopilot skill and the three module docstrings say the same.

## Fixed this round
- **Land skill over its byte budget:** my edits put `SKILL.md` past 33,000 bytes. The pull-request material moved to a new side file, `pr.md`, and `SKILL.md` keeps one line pointing to it. It is 32,968 bytes now.
- **AGENTS.md at its caps:** *Architecture* is at exactly 400 lines and the factory block at its 30-line limit. So the new sentences replace what they retire, which meant dropping a `(`TRAIN_LIFECYCLE`)` aside and one "and".
- **`tests/test_deploy_lifecycle.py`:** its list of functions that read a deploy now names `autopilot.train_ran` (in place of `land_batch`) and `landing._approved`.
- **`tests/test_train_lifecycle.py`:** two long lines are wrapped.

## Each test broken once, then restored
- **R2:** prerequisites never counted as unmet; `test_an_unmet_prerequisite_refuses_before_the_question` went red in both cases.
- **R3:** the verb forced to `Land`; `test_the_question_says_each_change_is_proposed` went red.
- **R4:** pull-request mode forced on; `test_a_local_train_runs_close_alone` went red on the extra `--check` call.
- **R5:** a red gate read as green; `test_nothing_is_proposed_before_the_gate` went red. It failed on the driver's step limit, not on the proposal check, because the landing round's own gate still refused. Skipping only the train's gate step left the test green.
- **R6:** the reading's `wait` step skipped; `test_a_train_proposes_one_change_at_a_time` went red (`close 002-bb` came up instead of `wait 001-aa`). Dropping `--approved` left it green, because close doesn't demand it for a first proposal.
- **R7:** deploy and cleanup no longer compared with the yes; `test_another_deploy_than_the_yes_stops_before_the_proposal` went red.
- **R8:** `pr-check` skipped before proposing; `test_a_remote_base_that_moved_stops_the_proposal` went red.
- **R9:** a `wait` record written while waiting; `test_a_proposed_change_is_never_written_to` went red on `git status`. Rewriting the identical `close` record left it green, since nothing changed.
- **R10:** the pause halved; `test_the_loop_waits_then_stops_at_wait` went red.
- **R11:** a stale proposal not treated as waiting; `test_a_stale_proposal_is_never_pushed_again` went red.
- **R12:** `landed` not recorded; `test_a_merged_change_is_finished_with_its_own_landed_line` went red.
- **R13:** the expected-tip check dropped; `test_a_merge_onto_a_moved_base_gates_the_next_again` went red.
- **R14:** `closed` not recognised; `test_a_closed_pull_request_stops_the_train` went red.
- **R15:** nothing reported as left proposed; `test_stop_leaves_a_proposed_change_proposed` went red.
- **R16:** the merged `Close` commit never found; `test_a_killed_train_proposes_once` went red in 2 of its 3 cases. Removing the train's own `proposing` mark or its "already proposed" branch left it green.
- **R17:** `land` read from the change's own tree *and* close's `land` report ignored; `test_a_repo_that_switches_to_pull_requests_mid_train` went red. Either break alone left it green.
- **R18:** `member_state()` no longer gave `proposed`; three tests in `tests/test_train_lifecycle.py` went red.
- **R19:** the pull request's number dropped from `status`'s line, then the board card left unmarked; each broke `test_status_and_the_board_show_a_change_waiting_on_its_pull_request`.
- **R20:** a `wait` stop treated as a real stop; `test_autopilot_builds_on_while_a_proposal_waits` went red on `train --stop`.
- **R21:** holds reported at proposal time *and* `released_by`'s waits check removed; `test_a_proposal_releases_no_hold` went red. Either break alone left it green.
- **R1, R22:** proved by the two `checks.md` checks, which pass under `sdlc.py accept`.

## Tests run
- `tests/test_land_pr.py` with `tests/test_train_lifecycle.py`: 67 passed.
- `tests/test_feature_map.py`: 15 passed.
- `tests/test_skills.py`: 640 passed.
- `tests/test_deploy_lifecycle.py`: 15 passed.
- `sdlc.py accept`: both checks passed.
- ruff check and the format check: clean.
- The full check (on GitHub): green, including `test_land`, `test_train` and `test_autopilot`, with `claude plugin validate --strict` passing.

## Plan
`plan.md` now also lists `pr.md`, `docs/PROCESS.md`, `tests/test_deploy_lifecycle.py`, `tests/test_modules.py` and `train_driver.py`, the pinned `RUN_STEPS` set, and why AGENTS.md is worded to fit its caps. Nothing is left in `notes.md`.

- DECISION: [default: spec] Let `test_a_person_step_is_never_an_acceptance_check` pin `wait` among `RUN_STEPS`? R4 says `tests/test_land.py` passes unchanged, but R10 requires `RUN_STEPS["wait"]`, which that test's fixed set rejects. Going ahead with `wait` added to the set unless told otherwise.
  - OPTION: add `wait` to the pinned set — keeps R10 as written and the test still pins every other step; one existing test changes against R4's "unchanged"
  - OPTION: leave the test as it is and run the `wait` step outside `RUN_STEPS` — R4 kept to the letter; breaks R10 and the rule that the loop runs only `RUN_STEPS`
  - WHY: R10 names `RUN_STEPS["wait"]` outright, and the pin's purpose (no person's step in the loop) still holds
- FINDING: R16's train-side guards (the `proposing` mark and the "already proposed" branch) and R17's check of close's `land` report are only backups. In the tested cases, close's own record and the train reading the base's config each change keep the train correct without them. That is why breaking either guard alone left its test green, so those tests don't show the guards carry anything.
- PERSON: run the spec's Verification walkthrough in a scratch GitHub repo: two factory changes with `land = "pr"`, once with auto-merge on and once with it off, the maintainer

## Evidence

```
$ uv run --group dev pytest tests/test_land_pr.py tests/test_train_lifecycle.py -q -n 1
$ uv run --group dev pytest -q tests/test_feature_map.py -p no:randomly
$ uv run --group dev pytest -q tests/test_skills.py -p no:randomly
$ uv run --group dev pytest -q -p no:randomly tests/test_deploy_lifecycle.py
$ uv run --quiet --script scripts/sdlc.py accept 555
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 555
```
