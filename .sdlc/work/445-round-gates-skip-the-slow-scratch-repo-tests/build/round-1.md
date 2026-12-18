The unpiped rerun gives the same result: 6,140 of 6,949 tests collected, 809 deselected.

The round-only gate is built and uncommitted, and `HEAD` is unchanged. A build round in this repo can now gate on `./check.sh --round`. With no trigger path changed, that round leaves out 809 of 6,949 tests: the scratch-repo `tmp_path` tests of `test_train.py`, `test_land.py` and `test_retro.py`. My one full run before the last fix had one red: `test_check_sh_takes_the_share` (`tests/test_hand_gate.py`) pins `check.sh`'s pytest line exactly. I updated the pin and reran that test by name, and it passes. The suite has not been rerun whole since; this round's gate will do that.

This round's own gate won't exercise `--round`, because the factory reads `round_check` from the base branch, which doesn't set it yet. I checked the round mode separately with two xdist workers on `test_retro.py`: 111 passed, with its `tmp_path` tests left out.

**Slices**
1. **Selection.**
   - `tests/round_gate.py` holds the one trigger list (`TRIGGERS`), plus `UNTRIGGERED`: everything those three files load that doesn't bring their tests back, each with a reason.
   - `tests/conftest.py` adds a pytest `--round` option. Under it, a file's `tmp_path` tests are dropped unless `SDLC_CHANGED` names one of that file's triggers. With no `SDLC_CHANGED`, or without `--round`, nothing is dropped.
   - `check.sh --round` runs the same steps and adds `--round` to its one pytest line. Any other argument is refused before a step runs, so `./check.sh` run plainly is unchanged.
   - `.sdlc/config.toml` sets `round_check = "./check.sh --round"`. This settles the open question: a flag, not a second script.
   - I didn't use the Approach's `-p` plugin. `-p` imports before `tests/` is on the path, and setting `PYTHONPATH=tests` instead would reach every child process a test starts.
2. **Trigger list pinned.** `tests/test_round_gate.py` checks that every listed path exists. It also scans the three files, and the helpers that are their triggers, for local imports, `.py` paths they name and `sdlc.`/`factory.` modules they reach. Each find must be a trigger or listed in `UNTRIGGERED`.
3. **Nit 2026-12-18-13.** `tests/test_prompt_paths.py` now treats `seen` and `sent` as prompts only inside a function that fills them with the prompt after `-p`, or takes them from a helper that does (`_prompts()`, `_session()`). The `seen` in `test_machine.py` and `test_push.py` hold other things and aren't flagged.
4. **Docs and checks.** `docs/CONTRIBUTING.md` (*The gate*) now explains the round mode. `checks.md` has two acceptance checks: the config key, and the flag on `check.sh`'s single pytest line.

**Tests added and what they prove**
- `test_left_out_*`: triggers, unset, empty, and whole-path matching only.
- `test_deselect_drops_only_the_tmp_path_tests_of_a_left_out_file`.
- `test_a_round_collects_a_files_tests_only_when_its_trigger_changed`: a real `pytest --co` in a subprocess. It shows both outcome cases, and that `SDLC_CHANGED` without `--round` changes nothing.
- `test_check_refuses_an_unknown_argument`.
- `test_every_trigger_path_exists`.
- `test_every_load_of_a_left_out_file_is_named`, plus `test_the_load_scan_can_fail`, which shows the scan can catch each kind of load.
- `test_the_guard_finds_an_exposed_assertion`, widened to cover `seen` and `sent`.

**Red before green:** `test_round_gate.py` failed first because `round_gate` didn't exist. The widened guard sample failed first because `seen` and `sent` weren't read yet.

**Plan changes:** the conftest option replaced `-p`, and the `test_hand_gate.py` pin update was added. Nothing left in `notes.md`.

- DECISION: [default: spec] List the script modules the left-out files reach beyond the intent's triggers as `UNTRIGGERED`, not as triggers? These are `closing.py`, `factory_records.py`, `metrics.py`, `evidence.py`, `holding.py`, `parking.py`, `retro.py` (for `test_land.py`) and `test_nothing_local.py`, along with `sdlc.py`, `factory.py` and the shared test helpers. Going ahead with listing them unless told otherwise.
  - OPTION: list them as untriggered — the trigger list stays the intent's, and a round skips as often as measured; a change to, say, `closing.py` that breaks only a train test is caught at the landing
  - OPTION: make some triggers (e.g. `closing.py`) — a round catches more itself; rounds touching those files skip less, eating into the 160 s saved
  - WHY: the intent fixes the trigger list, and its own check ("loads the list doesn't name") would fail on today's tree unless these are listed somewhere

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --group dev pytest -q tests/test_round_gate.py --durations=5
$ SDLC_CHANGED=README.md uv run --quiet --group dev pytest --co -q --round -p no:cacheprovider
$ SDLC_CHANGED=README.md uv run --quiet --group dev pytest -q -n 2 --dist worksteal --round tests/test_retro.py
$ uv run --quiet --group dev pytest -q tests/test_hand_gate.py::test_check_sh_takes_the_share tests/test_round_gate.py tests/test_prompt_paths.py
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
```
