---
id: 448
slug: run-a-hosts-deploys-after-each-landing
kind: plan
created: 2026-12-18
updated: 2026-12-18
---

# 448 — Run a host's deploys after each landing, and stop a build for a person's deploy its slow gate needs · plan

> Written by the builder after reading `scripts/closing.py`, `scripts/sdlc.py` (config, status,
> commands), `scripts/board.py` and `board.html`, `plugins/factory/scripts/landing.py`
> (`land_signals()`, `land_question()`, `land_shown()`, `_run_steps()`, `_run_end()`),
> `autopilot.py` (`preview_question()`, `land_batch()`, `apply_landing()`, `end_reason()`) and
> `factory.py` (`PERSON_RE`, `person_steps()`, `raised_decisions()`, `cmd_decisions()`,
> `autopilot_answer()`, `cmd_answer()`).

## Files to change

- `scripts/sdlc.py`: `CONFIG_KEYS["commands"]["land_deploy"]`; `DEPLOY_RECORD`, `deploy_record()`,
  `_write_deploy_record()`, `deploy_line()` (one wording for close's refusal and `status`);
  `cmd_deployed()` and its `@command("deployed")`, in `HELP_ORDER` after `close`, never in
  `READ_ONLY`; `status`'s `deploys` (JSON) and its Needs you lines.
- `scripts/closing.py`: `DEPLOY_TIMEOUT`, `deploy_outcome()` (the pure `SDLC-OWED:` read),
  `_deploy_plan()`; the `pending` write in `_step_remove_folder()` when this run made the `Close`
  commit; `_step_deploy()` after the push or nudge, before the cleanup; the refusal in
  `_close_refusals()` and again in `_step_merge()` under the lock; `--check`'s skipped list.
- `scripts/board.py` + `scripts/board.html`: `deploys` in `/state.json`; a deploy card under Needs
  you, built with `h()`, kept out of `column()`/`needs_of()`, and in the repaint key.
- `plugins/factory/scripts/landing.py`: the `deploy` signal kind (in `SIGNAL_KINDS`), from
  `factory._base_command(root, base, "land_deploy")`; `land_question()`'s clause; `land_shown()`'s
  line; `_run_steps()`'s stop after a `--close` whose `deploy.state` is owed or failed (beside
  `push_failed`); `_run_end()`'s `deploys`; its docstring.
- `plugins/factory/scripts/autopilot.py`: `preview_question()`'s clause (from the base branch's
  `land_deploy`); `land_batch()`'s `deploy_stop`; `apply_landing()` and the loop treat it as
  `cancel`; `end_reason()` names it.
- `plugins/factory/scripts/factory.py`: `BEFORE_BUILD_RE`, `BEFORE_BUILD_TEXT`, `AUTOPILOT_PERSON`;
  `person_steps()` drops the marker and leaves out a step the person decided `done`/`not needed`;
  `raised_decisions()` adds a blocking raise per marked step; `autopilot_answer()` refuses it.
- Skills and docs: `skills/close/SKILL.md`, `plugins/factory/skills/land/SKILL.md`,
  `plugins/factory/skills/build/SKILL.md`, `plugins/factory/skills/autopilot/SKILL.md` (its quoted
  preview question), `plugins/factory/agents/builder.md`, `plugins/factory/README.md`,
  `docs/REFERENCE.md`, `docs/FEATURES.md`, `AGENTS.md` (*Closing*, *The factory*).
- Tests: `tests/test_deploy.py` (new), `tests/test_config_resolution.py`, `tests/test_skills.py`,
  `tests/test_status.py`, `tests/test_board.py`, `tests/test_land.py`, `tests/test_train.py`,
  `tests/test_autopilot.py`, `tests/test_factory_loop.py`.
- `.sdlc/work/448-…/checks.md` (new): R19's and R20's doc checks.

Reused rather than re-derived: `_cleanup_plan()`'s `{id}` and `!` handling, `_config_at()` and the
`at` close already works out for the cleanup, `sdlc._sh()`/`host_env()`, `_main_lock()` (reentrant),
`_checked_now()`, `names_change()`, the ledger machinery (`by_text` dedupe, `pending` → `decide`,
`read_ledger()`'s `decided_by`).

## Work order

1. **Config (R1).** The key, the close skill naming it. Tested by `config` and the skills test.
2. **Close runs the deploy (R2–R5, R7, R8).** `deploy_outcome()`, `_deploy_plan()`, the record,
   the `pending` write, `_step_deploy()`. Tested end to end in scratch repos.
3. **Push refused, refusal, `deployed` (R6, R9, R10).** Still in core; same test file.
4. **Status and board (R11).**
5. **The landing (R12, R13).** `land-check`'s signal and question; the train's stop.
6. **Autopilot (R14).**
7. **Before-build steps (R15–R18).** Marker read, filed as a blocking line, refused by autopilot,
   left out of `person_steps()` once the person decided it.
8. **Docs (R19, R20).** Each doc, the feature map entry, `checks.md`.

## Tests

- R1: `test_config_resolution.py::test_land_deploy_is_a_known_key_unset_by_default`,
  `test_skills.py::test_skills_read_host_specifics_from_config[sdlc:close]`,
  `test_deploy.py::test_unset_runs_nothing_and_reports_no_deploy`.
- R2, R8: `test_deploy.py::test_runs_once_from_main_after_the_push_and_before_the_cleanup` (cwd,
  argument, order, `pending` read while running, no entry after).
- R3: `test_deploy.py::test_a_change_cannot_turn_on_its_own_deploy`.
- R4: `test_deploy.py::test_the_owed_line_is_read_in_every_shape` (portable, pure),
  `test_an_owed_deploy_lands_and_keeps_its_command`.
- R5: `test_deploy.py::test_a_failed_deploy_never_runs_twice` (rerun via the exit-3 path), the
  timeout test.
- R6: `test_deploy.py::test_a_refused_push_never_runs_the_deploy`.
- R7: `test_deploy.py::test_a_dropped_change_runs_no_deploy_and_is_never_refused`.
- R9: `test_deploy.py::test_close_refuses_while_another_deploy_is_open` (`--check` too, base
  unmoved) and the under-lock recheck.
- R10: `test_deploy.py::test_deployed_removes_the_entry_and_refuses_none`.
- R11: `test_status.py` (`deploys` and Needs you), `test_board.py` (state and the card).
- R12: `test_land.py` (signal, question, shown; unchanged when unset).
- R13: `test_train.py` (stubbed loop: owed, failed, owed with a refused push).
- R14: `test_autopilot.py` (preview clause; a deploy stop ends the run, no train after).
- R15, R16, R18: `test_factory_loop.py` (marker shapes; filed once; `decide`; three answers).
- R17: `test_autopilot.py` (`answer --by autopilot` refuses, writes nothing).
- R19, R20: `checks.md` sections; `test_feature_map.py`'s existing checks.

## As built

Where the build departed from the plan above, or named what it left open:

- `closing.py`'s regex is `DEPLOY_OWED_RE`: `factory_records.py` already defines an `OWED_RE`,
  and `tests/test_modules.py` refuses the name in core. `_open_deploys()` holds R9's refusal for
  both `_close_refusals()` and `_step_merge()`.
- R9's refusal applies to a change not yet merged: a rerun of a close already past its merge
  finishes rather than being stranded half-closed (raised as a default decision).
- `sdlc.py` gained `deploys_of()`, the one reading `status` and the board share; the `deployed`
  adapter sits right after `cmd_deployed()` (`tests/test_registry.py`), and `HELP_ORDER` lists it
  after `close`.
- A rerun that reaches `_step_deploy()` with no `pending` entry reports the plan with `ran:
  false` and why, and runs nothing.
- `factory.py` gained `person_step()` (one line's step and marker), `person_lines()` (each step
  once, with its round and marker) and `before_build_raises()`, which `raised_decisions()`
  appends. Each raise's `WHY:` names its step, so two steps with the same two options never read
  as one raise (`reraise_of()`, `by_alts`).
- `landing.py` gained `base_deploy()` and `_deploy_for()`; the train's stop is `_deploy_stop()`,
  which also words the refused push alone as before. `autopilot.py` gained `deploy_stop()` and
  `DEPLOY_STOPPED`.
- Two existing tests changed with the code: the board's render-key pin now includes `deploys`,
  and autopilot's "every kind reached" test stands in a base deploy.
- `.sdlc/setup.json` is rewritten by `sdlc.py record`, since the new config key is drift
  `tests/test_defaults.py` reports.

## Rollback

`git revert` undoes the code. It does not undo `sdlc-deploy.json` in a host's git common dir: a
reverted plugin stops reading it, and `rm "$(git rev-parse --git-common-dir)/sdlc-deploy.json"`
removes it. Nor does it undo any deploy a host's command already ran, which is the host's to undo.
