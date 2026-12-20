---
id: 488
slug: deploy-reports-facts-only
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 488 — The landing's deploy reports facts only: deploying, or stopped with its exit and last lines · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/closing.py`: `deploy_outcome()` and `DEPLOY_OWED_RE` go; `_stopped(code, stdout,
  stderr)` (pure) replaces them, reusing `_tail()`. `_run_deploy()` becomes `Popen` +
  `sdlc._own_group()` + `sdlc._communicate_whole()` (the pair `sdlc._host_scope()` and
  `sdlc.cmd_gate()` already use). New `_hold_deploy(c)` / `_let_deploy_go(c)` on a
  `_Close.deploy_fd`, using `sdlc._try_lock()` and the module's own `_unlock()`.
  `_step_remove_folder()` takes the lock, then writes `deploying` (or `stopped` with "its lock
  couldn't be taken"). `_step_deploy()` is rewritten to the spec's five steps. `cmd_close()` wraps
  `_run_close_steps()` in a `try/finally` that lets the lock go. `_open_deploys()` passes
  `running` to `deploy_line()`.
- `scripts/sdlc.py`: `DEPLOY_LOCK`, `deploy_running()` (on `_ticket_alive()`, as
  `train_run_held()`), `older_deploy()` (the shim, applied in `deploy_record()`), `deploy_line()`
  rewritten, `deploy_steps()` removed, `deploys_of()` reshaped (`since`, `running`, no `steps` or
  `deploy_command`), `cmd_deployed()` refusing a held lock, `print_status()` splitting running
  deploys under Landing from the rest under Needs you with their tails; the `land_deploy` comment
  in `DEFAULTS` loses its marker sentence; the `DEPLOY_RECORD` comment.
- `scripts/board.html`: `DEPLOY_WORDS`, `OWED_HINT` and the `.owed-hint`/`.deploy-steps` CSS go;
  `deployCard()`, `deployMeta()`, `deployView()` rewritten on the new fields; `render()` puts
  running deploys in Landing (`inColumn("landing")` and the column's cards) and the rest in the
  attention band.
- `scripts/board.py`: the `deploys` docstring line only.
- `plugins/factory/scripts/landing.py`: `_deploy_stop()` stops on any `deploy.state` but `done`
  (a `ran: false` report has none), its reason and way on in the new words; module docstring.
- `plugins/factory/scripts/autopilot.py`: `deploy_stop()`, `preview_question()`'s clause,
  `DEPLOY_STOPPED`'s comment, the comment in `land_batch()`.
- `.sdlc/deprecations.toml`: one `[[shim]]`, `older-deploy-record`.
- Docs: `docs/REFERENCE.md` (the deploy section, and the Needs you/board lines that name owed
  deploys), `skills/close/SKILL.md`, `plugins/factory/skills/land/SKILL.md`,
  `plugins/factory/skills/autopilot/SKILL.md`, `plugins/factory/README.md`, `docs/FEATURES.md`,
  `AGENTS.md` (Closing paragraph and the factory paragraph's `_deploy_stop()` clause).
- Tests: `tests/test_deploy.py` (rewritten around the two states), `tests/test_status.py`,
  `tests/test_board.py`, `tests/test_train.py` (deploy stops, and the handoff test's `pending` →
  `deploying`), `tests/test_autopilot.py`.
- `.sdlc/work/488-deploy-reports-facts-only/checks.md` (new): R16 and R17.

## Work order

1. **The outcome and the run** (R2, R3, R4's cannot-start). `_stopped()` replaces
   `deploy_outcome()`; `_run_deploy()` starts the deploy in its own group and kills the group on
   timeout. Tests: `test_the_marker_is_only_a_line`, `test_the_tail_is_kept_and_bounded`,
   `test_a_hung_deploy_and_what_it_started_are_ended`,
   `test_the_deploy_starts_in_a_group_of_its_own`.
2. **Two states and the lock in close** (R1, R4, R5, R6). `DEPLOY_LOCK`, `deploy_running()`,
   `_hold_deploy()`, `_let_deploy_go()`, the `finally`, `_step_remove_folder()`'s `deploying`,
   `_step_deploy()`'s steps. Tests: `test_the_record_holds_only_deploying_or_stopped`,
   `test_a_refused_push_never_runs_the_deploy`,
   `test_a_deploy_that_cannot_start_is_stopped_with_why`, `test_the_lock_is_held_for_the_deploys_life`,
   the three rerun tests.
3. **Reading** (R7, R8, R11, R12, R15). `older_deploy()`, `deploy_line()`, `deploys_of()`,
   `cmd_deployed()`, `_open_deploys()`. Tests: `test_deploys_of_tries_the_lock_and_never_makes_one`,
   `test_each_deploy_line_says_only_what_happened`, `test_close_refuses_while_another_deploy_is_open`
   (running, crashed, stopped), `test_the_merge_checks_again_under_the_lock`,
   `test_deployed_refuses_a_running_deploy`, `test_a_deploy_record_from_before_reads_as_deploying_or_stopped`.
4. **Status** (R9). Tests in `tests/test_status.py`.
5. **Board** (R10). Tests in `tests/test_board.py`.
6. **Factory** (R13, R14). Tests in `tests/test_train.py` and `tests/test_autopilot.py`.
7. **Docs, shim and checks** (R16, R17). `checks.md`, `.sdlc/deprecations.toml`, every doc.

## Tests

- R1: `test_the_record_holds_only_deploying_or_stopped` (real scripts, five shapes; `seen-<id>` while
  it runs, the record after).
- R2: `test_the_marker_is_only_a_line`, `test_the_tail_is_kept_and_bounded`.
- R3: `test_a_hung_deploy_and_what_it_started_are_ended` (POSIX), `test_the_deploy_starts_in_a_group_of_its_own` (portable).
- R4: `test_a_refused_push_never_runs_the_deploy`, `test_a_deploy_that_cannot_start_is_stopped_with_why`.
- R5: `test_the_lock_is_held_for_the_deploys_life`.
- R6: `test_a_rerun_never_runs_a_started_deploy`, `test_a_rerun_beside_a_running_deploy_runs_nothing`,
  `test_a_rerun_after_a_stop_before_the_deploy_runs_it_once`.
- R7: `test_deploys_of_tries_the_lock_and_never_makes_one`.
- R8: `test_each_deploy_line_says_only_what_happened`.
- R9: `tests/test_status.py::test_a_running_deploy_is_landing_not_needs_you`,
  `test_a_stopped_deploy_shows_its_last_lines`.
- R10: `tests/test_board.py::test_a_running_deploy_card_is_in_landing`,
  `test_a_stopped_deploy_drawer_shows_its_lines_and_the_way_on`, `test_the_deploy_drawer_is_built_by_h`.
- R11: `test_close_refuses_while_another_deploy_is_open` (parametrized running, crashed, stopped),
  `test_the_merge_checks_again_under_the_lock`.
- R12: `test_deployed_refuses_a_running_deploy`, `test_deployed_removes_the_entry_and_refuses_none`.
- R13: `tests/test_train.py::test_train_run_stops_after_a_close_whose_deploy_stopped`,
  `test_a_refused_push_and_a_stopped_deploy_are_both_named`, `test_a_done_deploy_never_stops_the_train`.
- R14: `tests/test_autopilot.py::test_the_preview_question_names_the_deploy`,
  `test_land_batch_reads_a_deploy_stop`, `test_the_skill_quotes_the_preview_question`.
- R15: `test_a_deploy_record_from_before_reads_as_deploying_or_stopped`.
- R16, R17: `checks.md` sections **The marker's reader is gone** and **The docs say two states**.

## Departures from the spec's design

- `_step_deploy()` takes the lock and reads the entry *before* it acts on a refused push or an
  unreadable base config (the spec's step 1), and writes the stopped entry only while the entry
  is `deploying` with no `started`. The spec's order would let a rerun with its push refused
  again rewrite an entry another close is running, or bring back an entry `deployed` removed.
  A first run is unchanged: it holds the lock from the `Close` commit, so its refused push is
  still written as stopped with why. The unwritable record (`deploy_record_failed`) stays first,
  needing no lock.
- A stopped entry written for a crashed close keeps its `started`, so `deploy_line()`, the board
  and the train say `(<why>)` for it, never `(never ran: <why>)`: it may well have run (raised
  as a default decision).
- Patch 1 (D4): `_step_deploy()` reads the entry again under `_main_lock()` where it writes
  `started`, and runs nothing (`ran: false`, "another close started its deploy") when a close
  already started it. The lock is unlocked before its file is removed, so two reruns can each
  take a lock (one on the old file, one on a new one); the re-read keeps them from both deploying.
  Test: `test_a_deploy_another_close_started_in_the_gap_is_never_run`.
- `deploys_of()` reads an entry again when it finds its lock free, so a poll between a deploy's
  outcome write and its lock's release never shows a finished deploy as a crashed close.
- `deploys_of()` also passes a stopped entry's `started` when it has one (beyond R7's list), so
  the board's drawer tells a crashed close's stop from one that never ran, as `deploy_line()` does.
- The shared wording lives in one function per script: `sdlc.deploy_ended()` (the line's
  parentheses), its copy in the page (`deployEnded()`), and `landing.deploy_said()`, which
  autopilot's `deploy_stop()` calls through `factory.landing`, so the train and autopilot say a
  stop the same way.
- The factory's land question (`landing.py`, quoted in `skills/land/SKILL.md`) said "stopping at
  the first owed or failed"; R17's check forbids those words beside `deploy` in the land skill, so
  it now says "stopping at the first deploy that stops", as autopilot's does (R14). Its yes
  approves the same thing; `tests/test_land.py`'s two pins of it moved with it.
- `older_deploy()` reads an older `owed` entry with `why` (a refused push, which never ran) as
  stopped with no tail, and derives `line` from a kept tail when the entry has none.

## Rollback

`git revert` undoes the code. Not undone: entries a new close wrote in `sdlc-deploy.json` as
`deploying` or `stopped`, which the older code would read as unknown states (its `deploy_line()`
falls through to `pending`'s sentence, and its close would refuse the next change until
`sdlc.py deployed <NNN>`). Clear each with `sdlc.py deployed <NNN>` before or after the revert.
A leftover `sdlc-deploy.<NNN-slug>.lock` in the git common dir is harmless and can be deleted.
