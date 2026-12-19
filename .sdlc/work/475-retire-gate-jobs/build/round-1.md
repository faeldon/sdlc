# 475 retire-gate-jobs: build round 1

The factory and the hand gate no longer read `gate_jobs`, and the `gate-jobs` shim is gone from `.sdlc/deprecations.toml`. The full gate passes: 7307 passed, 69 skipped, ruff and `claude plugin validate --strict` clean. Both acceptance checks pass. The work is uncommitted on the change's branch.

One part of the spec's R5 check can't pass before landing: `release --check` reads the main checkout's `deprecations.toml`, so from a worktree it still names the shim. The decision below covers what I did instead.

## Slices built
1. **The factory's reading (R1, R3, R4).** In `factory.py`, `DEFAULTS["gate_jobs"]`, `DEPRECATED_KEYS`, `_gate_jobs()`, `_gate_jobs_warning()` and the check that a checkout's value differs from the base branch's are all removed. `_machine(root)` now calls `machine_of(slots)`, so a gate always has one turn.
   - New `REMOVED_KEYS` and `_removed_warnings()` give one warning: `gate_jobs is no longer read (<file>, line N: …): [machine] slots sets the machine's budget, …; remove the line`.
   - The warning names the base branch's file first, or this checkout's file when only it sets the key.
   - A removed key is left out of the `unknown key` warnings.
   - The base branch's text is read with `git show` only when the file sets the key. My first version ran it on every config load, which broke `test_a_green_train_of_three_gates_once`'s git-call bound (268 > 255).
2. **The hand gate (R2).** `_machine_at()` always gives `gate_jobs: 1`, and `GATE_JOBS_DEFAULT` is gone. `FACTORY_KEYS`' entry is unchanged; only its comment changed.
3. **The shim (R5).** The `deprecations.toml` entry is removed, along with `test_gate_jobs_has_a_deprecation_entry`. `checks.md` has the section *The gate-jobs shim is gone*.
4. **The docs (R6).** `docs/REFERENCE.md` (three places), `plugins/factory/README.md` (the budget bullets, the sample `factory.toml`, the list of base-branch keys), `plugins/factory/MACHINE.md` and the `AGENTS.md` map. `checks.md` has the section *No doc reads gate_jobs as live*. It covers the four files that named the key; the spec says "five files" but names only four.
5. **The nit (R7).** New `parking.drop_gate_park()`, the twin of `drop_agent_park()`. `_gate_step()` now calls it, so an attempt that isn't busy leaves a `PARKED: agent` record alone. It is listed in `PARKING_NAMES`, and the `parking.py` docstring is updated.

## Tests added and what they prove
| Test | Proves | Red before the fix? |
|---|---|---|
| `test_machine.py::test_a_set_gate_jobs_changes_no_budget` (4 cases) | R1 | yes: the top-level `gate_jobs` was still in config |
| `test_machine.py::test_a_removed_gate_jobs_is_named_once` | R3: base only, both, checkout only, line 2 under a comment, unset | yes |
| `test_machine.py::test_factory_keys_match_the_factorys`, rewritten | R4: `FACTORY_KEYS` holds exactly the keys in `REMOVED_KEYS`, with the same `now` | yes: `REMOVED_KEYS` didn't exist |
| `test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does`, new expectations | R2: every case gives one turn; `gate_jobs = 2` with `slots = 20` gives `(20, 1, 15)` | yes: the hand gate still read 3 |
| `test_factory_park.py::test_a_gate_that_isnt_busy_leaves_an_agent_park` | R7 | yes: the gate deleted the agent's park |

Tests that set the key through config were cut to `jobs = 1` or lost the line, as the spec's Design lists. `test_gate_jobs_is_read_from_the_base_branch_and_checked` is removed. The setup-lifecycle tests R4 names pass unedited.

## Named runs
- The touched test files plus `test_modules`, `test_feature_map` and the train-bound test: 1337 passed.
- `ruff check` and `ruff format --check`: clean.
- `sdlc.py accept 475`: both checks pass. With the base branch's `deprecations.toml` instead of this checkout's, the R5 check's script exits 1, so it does catch the shim.
- The full gate through `factory.py check 475`: 7307 passed, 69 skipped.

An early run of the factory test files used `-n 4` when my share is `SDLC_CPUS=1`. Every run after that used one worker.

## plan.md
Written before the code. It now also records how the R5 check departs from the spec and that `_removed_warnings()` runs `git show` only when the key is set.

## notes.md
- [ ] After bug 2026-12-19-31 lands, take the always-1 `gate_jobs` parameter out of the slot functions, their `factory_records.py` copies and the pure tests.

- DECISION: [default: spec] Should the R5 check take the shim verdict from `sdlc.py`'s own `deprecations()` and `shims_due()` over this checkout's file, instead of searching `release --check`'s output? Going ahead with that unless told otherwise.
  - OPTION: run `deprecations()` and `shims_due()` over this checkout's file — it passes before landing and fails if the shim comes back; but it doesn't run `release --check` itself
  - OPTION: search `release --check`'s output as the spec says — it's the literal command, but it reads the main checkout's registry, so it fails at every landing until after the commit
  - WHY: an acceptance check has to pass from the change's checkout before the commit

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_machine.py tests/test_hand_gate.py tests/test_factory_park.py tests/test_setup_lifecycle.py tests/test_factory_agent.py tests/test_factory_gate.py tests/test_factory_loop.py tests/test_factory_ui.py tests/test_modules.py tests/test_feature_map.py tests/test_train.py::test_a_green_train_of_three_gates_once
$ uv run --group dev ruff check scripts plugins/factory/scripts tests
$ uv run --group dev ruff format --check scripts plugins/factory/scripts tests
$ uv run --quiet --script scripts/sdlc.py accept 475
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 475
```
