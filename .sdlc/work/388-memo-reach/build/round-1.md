I built the change and left it uncommitted. The full gate passed: 6309 passed and 62 skipped, plus ruff and the plugin's validator. That gate run was done with my session's `BASH_*_TIMEOUT_MS` variables unset; the finding below explains why. The train's git count only fell modestly, from 527 to 508.

## Slices built

1. **The thread rule (R7).** On any thread but the main one, `git_memo()` now opens nothing. `_git_call()` there neither serves a read from the memo nor stores one, though a write still empties it.
2. **One decorator for every command (R1, R3, R8).** `memo_call` runs each call under `git_memo`, looked up as the call starts, so tests that stand it out with `nullcontext` still work.
   - All 36 of `factory.py`'s `cmd_*` carry it.
   - `_memo_commands(mod)` wraps the loaded modules' `cmd_*` as each is bound (landing, run_state, parking, holding, autopilot, and evidence).
   - The five explicit memo blocks are gone (`cmd_gate`'s `land`-only memo and landing's four), with their docstrings updated.
3. **The base branch's `factory.toml` read once per commit (R5, R6).** `_base_tip()` returns the branch and the commit id from the same `rev-parse --verify`; `_base()` returns the branch as before. `_base_factory()` keeps the file's text in `_BASE_FILES`, keyed on the common dir, commit id and path, and parses it fresh on every call. `_BASE_FILES` is added to `in_process.RESET`.
4. **Bounds and figures (R9, R10).**

| Count | Before | After | Bound |
| --- | --- | --- | --- |
| Train of two (`TRAIN_GIT_BOUND`) | 527 | 508 | 588 → 559 |
| Steps of a train of three (`STEP_GIT_BOUND`) | 146 | 142 | 175 → 156 |

Both figures and how they were taken are in `notes.md`, under `## Measurements`; `checks.md` holds the `## Measurements recorded` check.

## Tests added, each seen red first
- **R1:** `test_every_command_function_opens_the_memo` lists every `cmd_*` at runtime (48 or more).
- **R2:** `test_a_command_called_directly_asks_each_read_once`. Before the change it found `rev-parse --verify -q main` and `show main:.sdlc/config.toml` asked twice.
- **R3:** `test_a_command_memo_nests_and_ends_with_its_call`.
- **R4:** `test_a_write_inside_a_command_memo_is_seen`, plus `test_a_build_rounds_gate_reads_a_tip_moved_in_its_slot_wait` in `test_train.py`. The gate test was red with `cmd_gate` undecorated.
- **R5:** `test_the_base_factory_is_read_once_a_commit`. Before the change it started 3 `show` calls where it should start 1.
- **R6:** `test_every_module_cache_is_reset_or_named` now seeds `_BASE_FILES`. It went red with the `RESET` entry removed.
- **R7:** `test_a_worker_thread_never_opens_or_reads_the_memo`.
- **R8:** `test_each_landing_step_opens_one_memo_for_its_call` now expects `gate` under a memo. It went red with `cmd_gate` undecorated.

## Departures from the spec and plan (all in `plan.md`)
- **R2's test** passes the command `change_root(root, "001")`, the checkout `main()` would pass. Called with the main checkout itself, `cmd_verdicts` refuses.
- **R4's gate half** lives in `test_train.py`, next to the landing gate's slot-wait test, because the build-round fixture is there. The spec placed all of R4 in `test_git_reads.py`.
- **`test_holding.py`:** the test's stand-in for `hold --wait`'s pause now empties the memo afterwards, as the real `_pause()` does. With `cmd_hold` now under a memo, the old stand-in read a stale tip. The test now passes whether a memo is open or not.
- **`test_round_tests.py`:** two selection caps go up by one, `evidence_problems` 21 → 22 and `_resolve_trunk` 39 → 40, with a docstring line saying why. R2's test calls `cmd_verdicts`, which reaches both, so the selector now picks `test_git_reads.py` for them. Earlier changes raised these caps the same way.

`notes.md` has nothing left open beyond the measurements.

- FINDING: `tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait` fails in a session that sets `BASH_MAX_TIMEOUT_MS`: it got `1200000` where it expected `900000`. My session sets it to 900000. With `BASH_MAX_TIMEOUT_MS` and `BASH_DEFAULT_TIMEOUT_MS` unset, all three cases pass, and none of their code is touched here. A gate run from a session with that variable set would go red regardless of the change, so the test should clear both variables itself.
- PERSON: the suite-wide re-profile in the spec's Verification (10 cores, `-n auto`, `--dist load`), compared against 231,968 git processes in total, 14,498 `rev-parse --verify` from `_base()` and 8,898 `show …:.sdlc/factory.toml` from `_base_factory()`; its figures go in `notes.md`'s `## Measurements`. To be run by the maintainer.
- UNTESTABLE: none

No decisions raised.

## Evidence

$ uv run --group dev pytest -q tests/test_git_reads.py
$ uv run --group dev pytest -q tests/test_train.py -k "memo or git or slot_wait"
$ uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named
$ uv run --group dev pytest -q tests/test_prompts.py
$ uv run --group dev pytest -q tests/test_holding.py tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded
$ env -u BASH_MAX_TIMEOUT_MS -u BASH_DEFAULT_TIMEOUT_MS uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 388
$ env -u BASH_MAX_TIMEOUT_MS -u BASH_DEFAULT_TIMEOUT_MS uv run --group dev pytest -q "tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait"
$ cd <path-to-clone>/.claude/worktrees/388-memo-reach && grep -q '^## Measurements$' .sdlc/work/388-memo-reach/notes.md && grep -q 'TRAIN_GIT_BOUND' .sdlc/work/388-memo-reach/notes.md && grep -q 'STEP_GIT_BOUND' .sdlc/work/388-memo-reach/notes.md
