# 564 build, round 1: a red train tip is bisected by the tests that failed there

All of R1–R15 is built and left uncommitted on the branch. I reran every command the Evidence section cites, each on its own and unpiped, and all are green. The full gate (`factory.py check 564`) ran once and found 2 failures among 9,328 tests. Both were old tests that pin exact lists, and both now pass. I didn't rerun the full gate after that fix, so it isn't cited below; the script's own gate will run it. The machine was heavily loaded, so many commands waited for a slot before they ran.

## Slices built

1. **The reader and `./check.sh --failed`** (R11–R13).
   - New file `tests/failed_gate.py`, standard library only. It names test ids only when the red attempt's output tail has pytest's `N failed`, no error, and exactly N distinct `FAILED` ids.
   - `check.sh --failed` runs pytest alone with `--failed` when the reader names ids, and every step otherwise. It prints one line saying which and why.
   - `conftest.py --failed` keeps only the named ids. Exit 5 counts as a pass only when ids were named. `--failed` together with `--round` or `--rest` is a usage error.
   - A record that names no ids leaves every test in, so the whole suite runs and exit 5 still counts as a failure. The spec doesn't say what should happen here.
2. **The new key and the record's shape** (R1, R5, R6).
   - `CONFIG_KEYS["commands"]["bisect_check"]` is new.
   - `SCOPE_RE` now reads `bisect`.
   - `BISECT_ENV` sits beside `ROUND_ENV`, and `child_env()` strips it from every other child.
   - `read_gate_file()` reads a `Bisects:` line into `bisects`, and `_read_gates()` copies it.
3. **Running a bisect gate** (R2–R4).
   - `train.py` has `_tip_red()` and `bisect_for()`, and `_train_gate()` names `bisect` in its step.
   - `_gate_step()` asks `bisect_for()` after `land_rest_for()`, and never after a leak.
   - The attempt is recorded with `Scope: bisect` and `Bisects: <change>/build/land-<n>.gate.md attempt <k>`.
4. **Reading its verdicts** (R7–R9).
   - `train.covers()` is the one rule for which gate passes count. It's used by `_named_gate()`'s tip check, `train_record()`, and the landing's `_land_gate_state()` and `gate_kind()`.
   - `_named_gate()` ignores a bisect verdict at the tip, and any bisect verdict not bound to the tip's current red.
   - An ejection caused by a bisect says `by bisect_check` in its reason.
   - `_land_gate_state()`'s fallback to the change's own record also skips bisect attempts.
5. **Retro** (R10): `_gated()` leaves bisect attempts out of both medians.
6. **Config, docs and checks** (R14, R15).
   - `.sdlc/config.toml` sets `bisect_check = "./check.sh --failed"`, with its comment.
   - Docs updated:
     - REFERENCE.md: the toml block, the commands paragraph, and retro's `seconds` passage.
     - The factory README.
     - The land skill's `gate` bullet.
     - SDLC.md and CONTRIBUTING.md.
     - `train.py`'s docstring.
   - Two `checks.md` checks; both pass through `sdlc.py accept 564`.

## Proving each test can fail

For each requirement I broke the code it tests with an Edit, ran that test by name, then restored the code with an Edit and reran it green:

- **R1:** dropped the key from `CONFIG_KEYS`. `test_bisect_check_is_a_commands_key` went red.
- **R2:** made `bisect_for()` read the change's own `HEAD` config. `test_bisect_check_is_read_from_the_base_branch_alone` went red ("no step names a bisect").
- **R3:** made `_gate_step()` drop the environment. `test_a_red_tip_is_bisected_by_bisect_check` went red (the command saw `unset`).
- **R4:** removed the "not at the tip" check. `test_bisect_for_names_the_tip_red_only_when_every_condition_holds` went red ("never at the tip").
- **R5:** stopped `child_env()` stripping the variables. `test_no_other_command_sees_the_red_gate` went red.
- **R6:** removed `bisect` from `SCOPE_RE`. `test_a_bisect_attempt_reads_as_bisect` went red (the attempt read as `full`).
- **R7(b):** removed the bisect filter in `_named_gate()`. `test_a_bisect_pass_bound_to_an_old_red_is_bisected_again` went red: it ejected the tip instead of gating prefix 1.
- **R7(a):** stayed green with only the filter removed, because the tip check's `covers()` also refuses a bisect pass. With both removed, `test_a_bisect_pass_at_the_new_tip_never_settles_it` went red on its assertion.
- **R8:** removed `by bisect_check` from the reason. `test_a_bisect_red_next_to_a_green_ejects_the_change_at_fault` went red.
- **R9:** three breaks, three reds:
  - `train_record()` back to plain PASS: `test_a_bisect_pass_is_no_tip_gate_line`.
  - `_land_gate_state()`'s train cover back to plain PASS: `test_a_bisect_pass_never_covers_a_change_at_its_gate`.
  - `gate_kind()` back to plain PASS: `test_a_bisect_pass_gives_no_gate_kind` (it reported `full`).
- **R10:** counted bisect attempts in `check`'s median. `test_gated_leaves_bisect_attempts_out_of_checks_median` went red (median 152.5, not 300).
- **R11:**
  - Made the reader accept any non-empty id list: the `fewer` and `more` cases of `test_a_record_it_cannot_name_runs_the_whole_check` went red.
  - Made `check.sh` drop `--failed` from pytest: `test_check_failed_runs_pytest_alone_on_a_nameable_record` went red.
- **R12:**
  - Made the filter keep every test: `test_failed_collects_only_the_ids_the_record_names` went red.
  - Removed the exit-5 pass: `test_failed_with_none_of_its_ids_here_passes` went red (5, not 0).
  - Removed the usage error: `test_failed_with_round_or_rest_is_a_usage_error` went red (0, not 4).
- **R13:** removed the `--failed` case from `check.sh`. The `check.sh --failed` stand-in tests went red with exit 2.
- **R14, R15:** proved by the `checks.md` checks *bisect_check is set* and *docs name bisect_check*.

## Test runs (rerun unpiped)

| Run | Result |
|---|---|
| `tests/test_failed_gate.py` | 19 passed |
| End-to-end bisect train plus the landing's `-k bisect` tests | 3 passed |
| The two tests the full gate found | 41 passed |
| Structure and gate files (`test_modules`, `test_skills`, `test_defaults`, `test_factory_gate`, `test_round_gate`, `test_failed_gate`, `test_config_resolution`) | 1,169 passed |
| `ruff check .` | clean |
| `ruff format --check .` | 471 files already formatted |
| `sdlc.py accept 564` | both checks pass |
| `./check.sh --failed` on a fixture red record | printed "running pytest alone", ran 1 test, passed |

The full gate's two failures were both tests that pin exact lists:
- The accept test pins `read_gate_file()`'s keys, so it now expects `bisects: None`.
- The lifecycle test wants every reader of the train's state listed, so `_tip_red` and `bisect_for` are now in its `SCHEDULES`.

## Other files the build touched, and plan.md

- `tests/test_modules.py`: `bisect_for` and `covers` added to `TRAIN_NAMES`, as `land_rest_for` is.
- `.sdlc/setup.json`: re-recorded with `sdlc.py record`, because the new key showed up as setup drift.
- The land skill's new bullet replaces the old "at most ⌈log₂ n⌉ more gates" sentence at about the same length, so the skill stays under its 33,000-byte budget (32,954).
- R1's test sits in `test_config_resolution.py` beside the other command-key tests, not in `test_sdlc.py` as the spec says.
- plan.md now lists all of these, the final test names, and what a record that names no ids does.

## Left in notes.md

- [ ] The reviewer and arbiter prompts say "a landing round always runs `check`". That still holds for what covers a change. But a change under a bisected tip now has `Scope: bisect` attempts in its own gate record, and a landing reviewer could mistake one for the landing's gate. The spec doesn't name the prompts, so I left them.
- [ ] Running `gate --land` by hand on a change whose round gate could be reused in full runs `check`, never `bisect_check`. The train never names such a gate itself.

## Docs that restate the lists

The diff adds a commands key, a gate scope, a `check.sh` mode and a pair of environment variables. Every doc that restates one of those lists now names the new item. The reviewer prompts' `Scope: round` lines are about build rounds, so I left them alone.

No decisions raised.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_failed_gate.py
$ uv run --group dev pytest -q -p no:xdist tests/test_train.py::test_a_red_tip_is_bisected_by_bisect_check tests/test_land.py -k bisect
$ uv run --group dev pytest -q -n 1 tests/test_land.py::test_factory_accept_records_sdlc_accepts_verdict tests/test_train_lifecycle.py
$ uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_skills.py tests/test_defaults.py tests/test_factory_gate.py tests/test_round_gate.py tests/test_failed_gate.py tests/test_config_resolution.py
$ uv run --quiet --script scripts/sdlc.py record
$ uv run --quiet --script scripts/sdlc.py accept 564
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ SDLC_RED_GATE=/tmp/564-red/land-1.gate.md SDLC_RED_ATTEMPT=1 ./check.sh --failed
$ git grep -n -l -E "bisect_check|--failed" -- docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/SKILL.md .sdlc/SDLC.md docs/CONTRIBUTING.md plugins/factory/scripts/train.py .sdlc/config.toml
```
