The build is done and uncommitted. A repo can now set the time limit for its acceptance checks, and a check that runs out is recorded as timed out rather than failed.

## Slices built

1. **The limit, in core (R1–R7).**
   - `[checks] timeout` takes 1 to 1800 seconds, defaults to 300, and is read from the base branch's committed config.
   - A `Timeout: <seconds>` line in a check's section overrides it for that check.
   - `checks`, `accept` and `preflight` give `timeout` and `timeout_set`; `accept` also gives `timed_out` for each check and for the run.
2. **The record (R8–R10, R14).**
   - The attempt keeps `Verdict: FAIL` and gains a `Timed out: <name> (<n>s)` line, which both readers read.
   - The outer limit on `sdlc.py accept` grows with its checks' limits.
3. **The landing (R11–R13, R15, R16).**
   - The train says the checks ran out of time and puts `factory.py accept <NNN>` first in the way on.
   - Autopilot holds the change and never reruns the check.
   - A changed limit counts as a changed check, and the landing question shows a check's own limit.
4. **The words (R17–R19).** This covers the reference, the template and the builder's copy of it, the ship, land and build skills, the factory README and `.sdlc/setup.json`.

## What I broke, and what went red

Each failed on its assertion, except where the R11 line says otherwise. All the code is restored.

- **R1:** dropped the 1800 ceiling; `test_the_check_limit_is_whole_seconds_within_a_range`. I wrote this key before its test, so this broken run is its proof.
- **R2:** read the config at `HEAD`; `test_the_default_limit_is_the_base_branchs`, both cases.
- **R3:** changed the fallback to 60; `test_the_limit_is_300_with_no_setting`, the no-base and unparsed cases.
- **R4:** ignored the check's own line; `test_a_raised_limit_lets_a_slower_check_finish` and `test_a_check_sets_its_own_limit_in_either_direction`.
- **R5:** accepted a bad line; six cases of `test_checks_problem`.
- **R6:** made `timeout_set` always true; `test_a_check_sets_its_own_limit_in_either_direction`.
- **R7:** counted any non-zero exit as a timeout; three cases of `test_a_timeout_is_told_from_a_failure`.
- **R8:** wrote the header line on a mixed run; `test_a_check_out_of_time_is_recorded_as_timed_out`, for `accept` and `precheck`.
- **R9:** made core's reader skip the line; `test_both_gate_readers_read_the_command_and_tail_alike`.
- **R10:** always wrote the line; `test_a_record_with_no_timeout_reads_as_it_did`. That test also passed on the old code.
- **R11:** dropped the timeout wording; `test_a_stacked_check_out_of_time_pauses_the_train`, both ways on. `test_a_timeout_beside_another_fault_isnt_only_a_rerun` failed in the same run, but on a missing key.
- **R12:** dropped the rerun from the way on; `test_a_stacked_check_out_of_time_pauses_the_train`, both ways on.
- **R13:** let autopilot rerun a recorded timeout; `test_autopilot_holds_a_check_out_of_time_and_never_reruns_it`.
- **R14:** kept the outer limit at an hour; `test_an_accept_is_given_the_time_its_checks_may_take`.
- **R15:** left the limit out of the comparison; `test_a_changed_limit_is_a_changed_check`, three cases.
- **R16:** showed no limit; `test_the_landing_shows_a_limit_a_check_sets`.
- **R17, R18:** proved by the two sections of `checks.md`. R18's `READS_CONFIG` part is in `tests/test_skills.py`.
- **R19:** proved by `drift`, which reports nothing.

## Tests

The six test files the spec names gave 1128 passed and 1 skipped. The skills, defaults, machine, feature-map, prompts and nothing-local files gave 1219 passed.

`test_failing_acceptance_checks_as_stacked_eject_only_that_change` is unedited, as R11 asks. I did edit these existing tests:

- The acceptance tests that stubbed `CHECK_TIMEOUT` now set the base's key.
- The no-checks `accept` test and the accept-record test expect the new `timed_out` field.
- `LANDING_NAMES` in `tests/test_modules.py` gained `limit_said`.
- Two `sdlc.py` stand-ins take the new `timeout` argument, and the one in `tests/test_machine.py` also answers `checks`.

## Changed in `plan.md`

- It names `own_limit()` and `limit_said()`.
- It says autopilot also holds a change when `precheck`'s record on the same build already shows a timeout.
- It lists the stand-ins.

There is no `notes.md`.

A `Timeout:` line above the first `## ` check is ignored without a warning, because the spec only covers lines inside a check's section.

- PERSON: in a scratch repo with `[checks] timeout = 400` committed on the base, run a check of `sleep 310` and see it pass, the maintainer
- PERSON: run the paid skills' cases for `ship` if ship's preflight puts them in scope, the maintainer

## Evidence

```
$ uv run --group dev pytest -q tests/test_acceptance.py tests/test_config_resolution.py tests/test_modules.py tests/test_land.py tests/test_train.py tests/test_autopilot.py -n 6 --dist worksteal
$ uv run --group dev pytest -q tests/test_skills.py tests/test_defaults.py tests/test_machine.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_prompts.py -n 6 --dist worksteal
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 529
$ uv run --quiet --script scripts/sdlc.py drift
$ ! git grep -n "within 300 seconds" -- docs README.md plugins skills templates guide
$ ! git grep -n "CHECK_TIMEOUT" -- scripts plugins tests docs
```
