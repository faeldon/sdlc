---
id: 452
slug: train-questions-name-the-host-commands-a-batch-sets
kind: plan
created: 2026-12-18
updated: 2026-12-18
---

# 452 — A landing's question names the host commands its changes set · plan

> Written by the builder after reading `landing.py`, `autopilot.py`, `factory.py`'s base-config
> readers, `closing.py`'s deploy step and the tests named below. Read by the reviewers beside the
> spec.

## Files to change

- `plugins/factory/scripts/landing.py`: `CLOSE_KEYS` and `close_keys_set()` (new), the
  `commands` signal in `land_signals()` (with a `named` out-parameter, as `kinds` is),
  `SIGNAL_KINDS` gains `commands` after `deploy`; `base_cleanup()` (new); `cmd_land_check()` gives
  an entry `commands` and `cleanup`; `land_shown()` and `land_question()` name both.
  Reuses `factory._base()`, `factory._git()`, `factory.SDLC_CONFIG` (as `_base_command()` reads the
  base's config), `_deploy_for()` (which fills `{id}`, its docstring widened to a base command).
- `plugins/factory/scripts/autopilot.py`: `land_batch()` holds a `commands` change, after the
  probe's hold; `preview_question()` gains `cleanup`, `preview()` passes `base_cleanup(main)`.
- `tests/test_land.py`: R1 (with R6's entry, shown lines and clause), R2 (parametrized, one repo per
  case), R3, R7, R8.
- `tests/test_autopilot.py`: R4 (extend `test_every_signal_has_a_kind`), R9, R10.
- `tests/test_modules.py`: R5, `CLOSE_KEYS` against `sdlc.py`'s `CONFIG_KEYS`.
- `tests/test_deploy.py`: R14, parametrized over the entry removed and marked failed.
- `plugins/factory/skills/land/SKILL.md`, `plugins/factory/skills/autopilot/SKILL.md`,
  `plugins/factory/README.md`, `docs/REFERENCE.md`: R12, R13.
- `.sdlc/work/452-…/checks.md` (new): `docs-name-what-a-close-runs` (R12) and
  `needs-you-names-open-deploys` (R13).

`scripts/closing.py` and `scripts/sdlc.py` are read, not changed.

## Work order

1. **The `commands` signal, shown and asked** (R1–R7). `close_keys_set()` and `CLOSE_KEYS`; the
   signal in `land_signals()` after `deploy`, its kind in `SIGNAL_KINDS`; `land-check`'s
   `commands` entry key, `land_shown()`'s lines, `land_question()`'s clause. Since the signal is
   in `land_signals()`, `land --by auto` refuses it with no new code (R7). Tests: R1, R2, R3, R4,
   R5, R7, and R11's existing tests unchanged.
2. **The base's cleanup named** (R8, R9). `base_cleanup()`; `land-check`'s `cleanup` entry key
   and question argument; `land_shown()`'s line; `land_question()`'s clause; autopilot's
   `preview_question()` and `preview()`. Tests: R8, R9, R11's existing tests unchanged.
3. **Autopilot holds a change that sets a close key** (R10). One `elif` in `land_batch()`. Test:
   R10.
4. **Close's rerun with no pending deploy** (R14). A test only: the behaviour exists
   (`_step_deploy()`); the test pins it.
5. **Docs and checks** (R12, R13). The skill, README and REFERENCE.md edits, and `checks.md`
   with its two sections, run by hand once written.

6. **Round 2: `release.remote` is a close key** (D2, decided by the person: the assumed default,
   confirmed). `CLOSE_KEYS` gains `("release", "remote")`, last, after `git.push`: close's push
   goes to `release.remote`, read from the main checkout as close starts (`_push_plan()`), the
   same way as `git.push`. The README, the land skill and REFERENCE.md list it beside `git.push`.
   The spec's text still says six keys; `spec.md` is not the builder's to edit, so D2 is the
   record of the seventh. Tests: R5's pin grows to seven, `release.remote` last;
   `tests/test_land.py::test_a_change_that_moves_the_push_remote_carries_a_signal`; `checks.md`
   section `docs-name-the-push-remote-as-a-close-key`.

## Tests

- R1, R6: `tests/test_land.py::test_a_change_that_sets_a_close_key_carries_a_signal`.
- R2: `tests/test_land.py::test_a_key_only_the_base_changed_is_never_the_changes` (three cases).
- R3: `tests/test_land.py::test_an_unparsable_config_is_a_commands_signal`.
- R4: `tests/test_autopilot.py::test_every_signal_has_a_kind`, extended.
- R5: `tests/test_modules.py::test_close_keys_are_config_keys` (seven keys since D2,
  `release.remote` last).
- D2: `tests/test_land.py::test_a_change_that_moves_the_push_remote_carries_a_signal`, and
  `checks.md`'s `docs-name-the-push-remote-as-a-close-key`.
- R7: `tests/test_land.py::test_land_by_auto_refuses_a_change_that_sets_a_close_key`.
- R8: `tests/test_land.py::test_the_bases_cleanup_is_named_only_when_close_runs_it`.
- R9: `tests/test_autopilot.py::test_the_preview_question_names_the_cleanup`.
- R10: `tests/test_autopilot.py::test_land_batch_holds_a_change_that_sets_a_close_key`.
- R11: the four existing tests the spec names, unchanged.
- R12, R13: `checks.md`'s two sections.
- R14: `tests/test_deploy.py::test_a_rerun_with_no_pending_deploy_reports_it_and_runs_nothing`.

## Rollback

`git revert` undoes all of it: the change writes no data, publishes nothing and changes no file a
host holds. Close's behaviour is untouched, so nothing already landed depends on it.
