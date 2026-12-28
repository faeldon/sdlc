`./check.sh` now runs the static tests right after ruff, before any pytest run or remote gate, so a broken skill budget or an AGENTS.md shape fault fails in about 2 s instead of after the whole suite or a remote landing gate. The full check passed. The remote couldn't run because the gate mirror's Actions budget is spent until 2027-01-01, so the check ran here.

## Slices built

1. **The set and `--static`.** New file `tests/static_gate.py` holds the one list of the eight tests named in the intent, plus three helpers: which file each id is in, which ids weren't collected, and which tests take a fixture. In `tests/conftest.py`, `pytest --static`:
   - collects only the set's three test files, which cut the step from about 4.5 s to about 2.5 s;
   - keeps exactly the set's tests and drops the rest;
   - refuses with a usage error when an id in the set isn't collected or a test in the set takes a fixture;
   - refuses beside `--round`, `--rest` or `--failed`.
2. **`check.sh`.** The static step runs after ruff and the format check, in every form but `--rest` and `--failed` with named ids. Those two exit earlier, so they run what they ran before. Under `--remote`, ruff doesn't run here, as before, and a red static step starts no remote. Instead it exits 75 with the same line a remote that couldn't run prints: "The remote gate couldn't run: the static tests are red here, so the remote wasn't started. The gate to run here: <./check.sh, ./check.sh --round or ./check.sh --failed>." The header comment says this.

## Tests added and what they prove

- `tests/test_static_gate.py`:
  - `--static` collects exactly the set;
  - the set passes, by pytest's own reported time, in under 5 s;
  - `--static` beside `--round`, `--rest` or `--failed` is a usage error;
  - the fixture check names a planted `tmp_path` test and a planted scratch-repo test;
  - the missing-id check names an id nothing collected.
- `tests/test_round_gate.py`:
  - `STEPS` now has the static step between the format check and the suite;
  - the remote tests expect the static step before the helper;
  - a red-step case was added for the static step;
  - new `test_check_remote_hands_a_red_static_step_back`: for the round, full and failed remote forms, a red static step exits 75, never starts the helper, and prints the line naming the right local gate. When the static step passes, the helper starts.

## Proof each test can fail

Each break was made with Edit and run by name. Every one failed on its assertion, and every one was put back and rerun green.

- **Step removed:** with the local static line replaced by `true`, `test_check_runs_every_step_in_order` and `test_check_stops_at_a_red_step[static]` went red.
- **Step reordered under `--remote`:** with the static step's red never handed back (`if false`), all 15 remote tests in `test_round_gate.py` went red, including the 75 hand-back case (`assert 0 == 75`).
- **`--static` keeps exactly the set:** with `keep()` returning every item, `test_static_collects_exactly_the_set` went red.
- **Fixture check on a planted `tmp_path` test:** with `offenders()` returning nothing, `test_offenders_names_a_test_that_takes_a_fixture` went red.
- **Every id exists:** with `missing()` returning nothing, `test_missing_names_an_id_nothing_collected` went red.
- **Refused beside the other options:** with the refusal disabled, `test_static_with_another_selection_is_a_usage_error` went red for each of the three options (`assert 0 == 4`).

No test proves that `conftest.py` actually calls the two refusal checks; only the checks themselves are tested. The collect test would also go red if those refusals started firing on the real set.

- `notes.md`: nothing left. No `plan.md` was written.

## Decisions

- DECISION: [default: spec] A red static step under `--remote` exits 75 with the remote's own "couldn't run" wording, naming the local gate to run. Going ahead with that unless told otherwise.
  - OPTION: exit 75 with the remote's line — no factory change; no `Remote:` line for a run that never started; costs about 2 s more and one `Fallback:` line that wasn't an outage
  - OPTION: a new exit code the factory reads — no fallback is recorded; touches the factory's gate code for one repo's need
  - WHY: I checked whether retro or the board would miscount these fallbacks. No code in `scripts/` reads `Fallback:` lines; only `factory.py` writes them. The factory's overhead measurement (`remote_overhead()`) ignores a 75, so this skews no figure.
- DECISION: [default: scope] Leave `test_a_full_run_s_shards_hold_the_whole_suite` out of the set, as the intent recommends, since it has only failed on the runner (576). Going ahead unless told otherwise.
  - OPTION: leave it out — the set stays limited to what can fail here
  - OPTION: add it — one more test in the set, which passes here anyway
  - WHY: a local static step can't catch a failure that only happens on the runner

- UNTESTABLE: none

## Evidence

- Before conftest learned `--static`, `uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_static_gate.py` gave 2 failed, 5 passed: the collect and budget tests. The usage-error tests only became meaningful after the change, and the break above shows they can fail.
- `pytest -q -p no:cacheprovider --static` gave 8 passed in 1.57 s, after limiting collection to the three files (2.32–3.59 s before that).
- `pytest -q -n 4 tests/test_round_gate.py tests/test_static_gate.py tests/test_feature_map.py`: 92 passed.
- `ruff check .` was clean, and `ruff format --check tests` reported 215 files already formatted.
- `factory.py check 646` reached `claude plugin validate`, which said "Validation passed". It's the last step, and `check.sh` stops at the first red step.
- Doc search: `git grep -n "five steps\|all five"` found no stale mention of the step count. `.github/workflows/check.yml` runs the full pytest, which includes the static tests, so it needs no change.
- Docs brought in line: `docs/CONTRIBUTING.md` (its list of gate commands, "all six steps", and a new paragraph on the static step), AGENTS.md's Commands block, and `check.sh`'s header.
