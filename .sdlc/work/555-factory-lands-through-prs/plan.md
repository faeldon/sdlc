---
id: 555
slug: factory-lands-through-prs
kind: plan
created: 2026-12-24
updated: 2026-12-25
---

# 555 — The factory lands through pull requests · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/landing.py`: `PR_MODE` and `pr_mode_refusal()` go (R1). New
  `land_mode()` (the base branch's committed `[git] land`, the retired refusal's own reading) and
  `pr_refusals()` (`sdlc.py pr-check`, through `factory._sdlc()`, every prerequisite not `met` as
  a refusal, R2), called by `land-check`. `land_question()` and `land_short()` take `pr` (R3,
  R4: the local text byte for byte as today). `_land_close_step()` splits by mode: the local path
  as today; in this mode `_pr_close()` (R5–R9, R12, R14, R17, R21) and `_pr_waiting()` for a
  change the train names `proposed` (R9, R10, R11), which writes nothing in the change's worktree.
- `plugins/factory/scripts/train.py`: `_train_begin()` refuses by `pr_refusals()` and records the
  deploy and cleanup the question named (`close_plans`, R6, R7). `_train_reading()` names `wait`
  for a proposed member before anything else, and records `landed` for a proposed member close
  finished while the train couldn't hear it (R16). `TRAIN_STEPS` and `RUN_STEPS` gain `wait`;
  `_run_steps()` waits on it (`MERGE_EVERY`, `MERGE_WAIT`, one read under autopilot, cancel
  between reads, exit 0, nothing recorded in the change's worktree, R10). `_train_eject()`
  refuses a proposed change; `_train_stop()` leaves it as it is, `left_proposed` (R15).
  `_run_end()` lists `proposed`, and a `wait` stop exits 0.
- `plugins/factory/scripts/autopilot.py`: the two refusals go to `pr_refusals()` (R1, R2);
  `preview_question()` takes `pr` (R20); `PLACES` gains `proposed`; `land_batch()` reads a `wait`
  stop as no stop; `starts()` reruns the waiting train at most once in `MERGE_EVERY` and begins no
  other; `summary()` and `write_summary()` name each proposed change and its pull request (R20).
- `scripts/run_records.py`: `MEMBER_LIFECYCLE` gains `proposed` and its three moves;
  `member_state()` gives it; `train_members()` carries a proposed member's `number` (R18, R19).
- `scripts/sdlc.py`: `train_of()` passes `number`, `_train_lines()` says `waiting on #<n>` (R19).
- `scripts/board.py`: a card the train names proposed waits `on #<n>` (R19), from the train
  state the board already reads through `sdlc._train_text()`, nothing from GitHub.
- `tests/test_land_pr.py` (new): the spec's named tests, on a bare remote and the fake `gh`.
- `tests/test_train_lifecycle.py`: `proposed`'s fixture, its cells in every member reader and
  its three declared moves (R18).
- `tests/test_land.py`: the assertion on `pr_mode_refusal()` goes (R1), and
  `test_a_person_step_is_never_an_acceptance_check`'s pinned `RUN_STEPS` set gains `wait`, which
  R10 adds (a default raised against R4's "unchanged").
- `tests/test_deploy_lifecycle.py`: `PASSES_ON` names the deploy readers the change moved or
  added, `autopilot.train_ran()` (out of `land_batch()`) and `landing._approved()`.
- `tests/test_modules.py`, `tests/train_driver.py`: the git-override pins follow the guards into
  `_close_guards()`, and the driver takes a `wait` step.
- `docs/PROCESS.md`: `MEMBER_LIFECYCLE`'s diagram and text gain `proposed`
  (`test_every_table_is_drawn_in_the_process_doc`).
- `.sdlc/work/555-factory-lands-through-prs/checks.md` (new): R1's and R22's checks.
- Docs (R22): `docs/REFERENCE.md` (*Landing through a pull request*, *Its limits*),
  `plugins/factory/README.md` (`/sdlc-factory:land`, *Autopilot*, the two constants),
  `AGENTS.md` (*Landing through a pull request*, *The factory*), `plugins/factory/skills/land/
  SKILL.md` and `resume.md`, `plugins/factory/skills/autopilot/SKILL.md`; and the docstrings of
  `landing.py`, `train.py` and `autopilot.py`. The land skill's `SKILL.md` sits at its byte budget
  (`test_the_factory_build_and_land_skills_stay_under_their_budgets`), so what only a repo landing
  through pull requests needs (the refusals, the question's wording, the `close` and `wait` steps,
  the loop's `proposed`) is a new side file, `plugins/factory/skills/land/pr.md`, that `SKILL.md`
  names in one line. AGENTS.md's *Architecture* is at its 400-line cap, so both sentences replace
  what they retire within it.

Reused, never re-derived: `sdlc.py close` and `close --check` (proposing, waiting, finishing:
`closing._close_pr()`), `sdlc.py pr-check`, `base_deploy()` and `base_cleanup()`,
`_deploy_for()`, `_train_moved()` and `register_only()` (a base that moved), `released_by()`,
`_deploy_stop()`, `factory._sdlc()`.

## Work order

1. **The refusal retired, pr-check in its place** (R1, R2). `land_mode()`, `pr_refusals()`; the
   six callers; the test_land assertion. Test: an unmet prerequisite refuses before the question.
2. **The question** (R3, R4). `pr` through `land_question()` and `land_short()`; `land-check`
   passes it. Tests: the question says each change is proposed; the local text is today's.
3. **The member state** (R18, R19). The table, `member_state()`, `train_members()`, `train_of()`,
   `_train_lines()`, the board card. Lifecycle cells and moves; the status and board test.
4. **Proposing and finishing, step by step** (R5–R9, R12, R17, R21). `train --begin` records the
   close plans; `land --close` in this mode: pr-check, today's guards and amend, `close --check`,
   `close` with `--approved` only as R6 allows, `proposed` recorded in the train state alone;
   a proposed change read with `close --check` alone, finished by `close` once merged, `landed`
   recorded. The reading names `wait`. Tests: one at a time; another deploy stops; a moved
   remote base stops; a proposed change is never written to; a merged change keeps its landed
   line; the local train runs close alone; a proposal releases no hold; nothing proposed before
   the gate; the mid-train switch.
5. **Waiting, stopping, resuming** (R10, R11, R14, R15, R16). The loop's `wait`; a stale
   proposal never pushed again; a closed pull request stops; `--stop` and `--eject`; a killed
   train proposes once.
6. **A merge onto a moved base** (R13). The expected tip only when the merged commits sit right
   on it; else the next change goes through `_train_moved()`.
7. **Autopilot** (R20).
8. **The docs** (R22), the lists they restate, and `checks.md`.

## Tests

- R1: `checks.md`, *The pull-request refusal is retired*.
- R2: `test_an_unmet_prerequisite_refuses_before_the_question`.
- R3: `test_the_question_says_each_change_is_proposed`.
- R4: `test_a_local_train_runs_close_alone`, and the existing suites unchanged.
- R5: `test_nothing_is_proposed_before_the_gate`.
- R6: `test_a_train_proposes_one_change_at_a_time`.
- R7: `test_another_deploy_than_the_yes_stops_before_the_proposal`.
- R8: `test_a_remote_base_that_moved_stops_the_proposal`.
- R9: `test_a_proposed_change_is_never_written_to`.
- R10: `test_the_loop_waits_then_stops_at_wait`.
- R11: `test_a_stale_proposal_is_never_pushed_again`.
- R12: `test_a_merged_change_is_finished_with_its_own_landed_line`, for each of the three values.
- R13: `test_a_merge_onto_a_moved_base_gates_the_next_again`.
- R14: `test_a_closed_pull_request_stops_the_train`.
- R15: `test_stop_leaves_a_proposed_change_proposed`.
- R16: `test_a_killed_train_proposes_once`.
- R17: `test_a_repo_that_switches_to_pull_requests_mid_train`.
- R18: `tests/test_train_lifecycle.py`, `proposed` in the table, every reader and the moves.
- R19: `test_status_and_the_board_show_a_change_waiting_on_its_pull_request`.
- R20: `test_autopilot_builds_on_while_a_proposal_waits`.
- R21: `test_a_proposal_releases_no_hold`.
- R22: `checks.md`, *The docs say the factory proposes through pull requests*;
  `tests/test_skills.py`; `test_agents_md_architecture_stays_a_map`.

## Rollback

`git revert` of the change's commit undoes the code and the docs. It doesn't undo what a train
did on GitHub while this code ran: a pull request it proposed stays open on GitHub, with its
branch on the remote and close's record (`sdlc-proposals.json`) in the git common dir. Each is
close's own and finishes with `/sdlc:close <NNN>`, which the reverted plugin still does. A train
state holding a `proposed` member is read by the reverted code as `live`: run `train --stop`
first (this version leaves the proposed change as it is), or after the revert finish the change
with `/sdlc:close <NNN>` and remove the train's state with `train --stop`.
