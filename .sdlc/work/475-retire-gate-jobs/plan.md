---
id: 475
slug: retire-gate-jobs
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 475 — The factory stops reading `gate_jobs`, so the next release can be cut · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `plugins/factory/scripts/factory.py`: `DEFAULTS["gate_jobs"]`, `DEPRECATED_KEYS`, `_gate_jobs()`,
  `_gate_jobs_warning()` and `_load_config()`'s checkout-differs check go; `_machine(root)` loses
  its parameter and calls `machine_of(slots)`; new `REMOVED_KEYS` and `_removed_warnings()`, which
  reuses `_base_factory()`, `_base()`, `_git_call()` and `key_line()`; the `unknown key` list skips
  `REMOVED_KEYS`; `_gate_step()` calls `parking.drop_gate_park()`; the docstrings of
  `machine_of()`, `step_weight()`, `gate_turns()` and the slot-name comment say the turn count is
  fixed at one.
- `plugins/factory/scripts/parking.py`: new `drop_gate_park()`, the twin of `drop_agent_park()`;
  the docstring says the next attempt that isn't busy removes a gate's park.
- `scripts/sdlc.py`: `_machine_at()` reads no `gate_jobs`; `GATE_JOBS_DEFAULT` and its mention in
  the `SLOT_NAME` comment go; `FACTORY_KEYS`' comment names `REMOVED_KEYS`. Entry unchanged.
- `scripts/factory_records.py`: untouched (spec, Design).
- `.sdlc/deprecations.toml`: the `gate-jobs` shim goes.
- `tests/test_machine.py`: `test_gate_jobs_is_deprecated_but_still_read` →
  `test_a_set_gate_jobs_changes_no_budget`; `test_gate_jobs_warning_names_the_file_and_line` →
  `test_a_removed_gate_jobs_is_named_once`; `test_factory_keys_match_the_factorys` rewritten
  against `REMOVED_KEYS`; `test_gate_jobs_has_a_deprecation_entry` goes.
- `tests/test_hand_gate.py`: R2's expectations in
  `test_the_hand_gate_reads_the_machine_as_the_factory_does`; `jobs = 1` only in
  `test_a_hand_gate_waits_for_a_factory_gates_slot`; no `GATE_JOBS_DEFAULT` in
  `test_the_slot_copies_are_the_factorys`; the config-only `gate_jobs` lines drop.
- `tests/test_factory_gate.py`: `jobs = 1` only in
  `test_two_gates_with_a_limit_of_one_run_one_after_the_other`; the 155 R3 test's line drops.
- `tests/test_factory_agent.py`: `test_gate_jobs_is_read_from_the_base_branch_and_checked` goes.
- `tests/test_factory_loop.py`: no top-level `gate_jobs` in the defaults.
- `tests/test_factory_ui.py`: `factory.machine_of(1)["gate_jobs"]` for the default.
- `tests/test_modules.py`: `drop_gate_park` in `PARKING_NAMES`.
- `tests/test_factory_park.py`: new `test_a_gate_that_isnt_busy_leaves_an_agent_park` (R7).
- `.sdlc/work/475-retire-gate-jobs/checks.md` (new): R5 and R6's acceptance checks.
- Docs: `docs/REFERENCE.md` (*The machine's share*, *A factory key on its way out*, the hand gate
  paragraph), `plugins/factory/README.md` (*One machine budget*, the sample `factory.toml`, the
  base-branch key list), `plugins/factory/MACHINE.md` (the admission path), `AGENTS.md` (the map's
  hand-gate line and `DEPRECATED_KEYS`).

## Work order

1. **The factory's reading (R1, R3, R4).** Tests first in `tests/test_machine.py` (the budget, the
   one warning, the key pin), red; then the factory.py edits and the tests that set the key
   through config (`test_factory_agent`, `test_factory_loop`, `test_factory_ui`,
   `test_factory_gate`'s two). Stop point: the factory's tests green, the hand gate unchanged.
2. **The hand gate (R2).** Rewrite the expectations in `test_hand_gate.py`, red; then
   `_machine_at()` and `GATE_JOBS_DEFAULT`. Stop point: both readings equal.
3. **The shim (R5).** Delete the deprecations entry and the shim test; write `checks.md`'s
   section; run it.
4. **The docs (R6).** Edit the five files; write and run `checks.md`'s second section.
5. **The nit (R7).** Test first, red; then `drop_gate_park()` and the call in `_gate_step()`,
   `PARKING_NAMES`.

## Tests

- R1: `tests/test_machine.py::test_a_set_gate_jobs_changes_no_budget` (base `3`, `0`, `"two"`, a
  checkout's `8`; `start` has no top-level `gate_jobs`).
- R2: `tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does`.
- R3: `tests/test_machine.py::test_a_removed_gate_jobs_is_named_once` (base only, checkout only,
  both, line 2 under a comment, unset).
- R4: `tests/test_machine.py::test_factory_keys_match_the_factorys`, and the three setup-lifecycle
  tests unedited.
- R5: `checks.md`, *The gate-jobs shim is gone*. Built differently from the spec's wording:
  `release --check` reads the main checkout's `deprecations.toml`, never the worktree's, so before
  landing it always names the shim. The check takes the same verdict through `sdlc.py`'s own
  `deprecations()` and `shims_due()` over this checkout's file, for any version past 1.15.0
  (`[default]` decision in the round's report).
- R6: `checks.md`, *No doc reads gate_jobs as live*, over the four files that named the key
  (`docs/REFERENCE.md`, `plugins/factory/README.md`, `plugins/factory/MACHINE.md`, `AGENTS.md`).

As built, `_removed_warnings()` reads the base branch's text with `git show` only when its parsed
file sets a removed key, so `config` costs no git call more than before
(`tests/test_train.py::test_a_green_train_of_three_gates_once`'s bound).
- R7: `tests/test_factory_park.py::test_a_gate_that_isnt_busy_leaves_an_agent_park`, beside
  `test_a_run_that_isnt_busy_ends_the_park`, which still holds for a gate's park.

## Rollback

`git revert` undoes all of it: nothing is written outside the repo, and the slot lock files keep
their names. A host that set `gate_jobs` to more than 1 and ran on this version had fewer gates at
once meanwhile; a revert restores its reading with no data to repair.
