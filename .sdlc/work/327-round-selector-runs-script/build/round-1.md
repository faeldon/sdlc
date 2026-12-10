I've rebuilt rule (e) of the round-test selector. A test file now counts as running a script only if its code actually starts one, not because the text `--script` appears somewhere in it. The selector's tests pass and nothing is committed.

The main result, though, is that this barely shortens a round on the shared scripts. Most of what a script change selects comes from the rule that follows changed functions through their callers, not from rule (e). The goal set by change 321 (a round gate under 60 s) is still out of reach for these changes.

**No `plan.md`.** The prompt said Tier 2, but the intent is `tier: 1` and the change touches two files. The intent's Approach served as the spec.

**What changed:**
- **`.sdlc/round-tests.py`:** `starts_script()` replaces the old text match (`RUNS_WHOLE`). A test file counts when it imports `uv_run` in any form, or when a `subprocess` call in it (`run`, `Popen`, `check_output`, `check_call`, `call`) has a command line naming `--script` or a script's path. A file that won't parse counts.
- **Helper modules** (`tests/*.py` that aren't test files) are read one step: a helper function that starts a script marks every test that calls it.
- **The docstring** bullet for rule (e) now describes the new rule.

**Tests:** I replaced the old fixture's text-only `test_whole.py` with one that really calls `subprocess.run`, and added `test_only_a_test_starting_a_script_follows_every_script`.
- **Picked on a script change:** `import uv_run`; `from uv_run import …`; `Popen(args=(…"--script"…))`; `[sys.executable, str(SCRIPT)]` with `SCRIPT = ROOT / "scripts" / "app.py"`; an f-string path; a call through a `tests/` helper; a path imported from a helper; a file that won't parse.
- **Not picked:** `--script` only in a docstring, comment or asserted string; a git-only subprocess call; a script path assigned only in another function; a git call through a method of a loaded script; a call to a helper function that starts no script.
- **Seen failing first:** against the old text rule it failed on the cases it misses, then again on the docstring case, using a copy of the test (runners' assert removed) run against the base's selector.

**Counts on this repo** (73 test files, measured with a temporary one-line docstring edit to `factory.py`, put back afterwards):

| | before | after |
|---|---|---|
| Files rule (e) picks | 20 | 15 |
| Module-docstring edit to `factory.py`, all rules | 22 | 20 |
| Function-docstring edit, all rules | 54 | 51 |

- **Dropped:** 10 files that only mention `--script`.
- **Added:** 5 that start a script with `sys.executable` and were never picked by the old rule: `test_factory_agent`, `test_function_heat`, `test_gate_queue`, `test_land` and `test_retro`.

**`notes.md`** has the counts, what was built beyond the Approach, and one open item: skipping a docstring- or comment-only script change altogether. The Approach had already listed that as out of scope.

**Named test runs:** `test_round_tests.py` 30 passed. With `test_windows`, `test_nothing_local` and `test_suite_shape` added, 278 passed. Ruff check and format pass on both files. I didn't do a full-suite run; the gate runs the whole suite anyway, since a change to `.sdlc/round-tests.py` widens to everything.

- DECISION: [default] A name in a test's command line is read through the value assigned to it, not only literal strings as the Approach says. Going ahead with this unless told otherwise.
  - OPTION: read names through their values — catches the common `[sys.executable, str(FACTORY_PY), …]` shape, including names imported from `factory_helpers`; looks in the function first, then the module, then the helpers' module-level values, and passes only through path conversions (`str()`, `Path()`, `.as_posix()`), which avoided two false matches
  - OPTION: literal strings only, as the Approach says — simpler, but drops tests that really start `factory.py`, such as `test_factory_gate` and `test_factory_seed`
  - WHY: the selector's rule is that any doubt widens, and leaving out tests that start a script would narrow the gate below what it should cover
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_round_tests.py tests/test_windows.py tests/test_nothing_local.py tests/test_suite_shape.py
$ uv run --quiet --group dev ruff check .sdlc/round-tests.py tests/test_round_tests.py && uv run --quiet --group dev ruff format --check .sdlc/round-tests.py tests/test_round_tests.py
$ python3 /tmp/sdlc327/measure.py
