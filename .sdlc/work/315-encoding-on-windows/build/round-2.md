I've fixed the one kept change: the Windows helper check now follows fixtures the way pytest runs them.

- KEPT code [correctness] tests/test_windows.py:339:
  - **What changed in the check:** `_helper_findings()` now starts from each portable test's parameters as well as the names its body uses. When a fixture is reached, its own parameters are followed too. Every `autouse=True` fixture in the file and in `conftest.py` is included once the file has a portable test. Two small helpers do this, `_params()` and `_fixture_of()`.
  - **The planted test:** `test_an_unencoded_helper_of_a_portable_test_is_caught` now includes a fixture `plugin` that the test requests but never mentions in its body. That fixture requests another fixture, `base`. It also has an autouse fixture in conftest and a fixture nothing requests.
    - It failed before the walk change: the expected `base:19`, `plugin:16` and `conftest.py:env:5` findings were missing. It passes now.
    - A second assertion shows nothing is reported for a file with no portable test.
  - **What the wider walk found:** only the three writes the reviewer named, at `tests/test_setup_lifecycle.py:69`, `:70` and `:73` in the `plugin` fixture. Each now passes `newline="\n"`. Neither autouse fixture in `conftest.py` reads or writes text.

Runs: the two edited files (`tests/test_windows.py` and `tests/test_setup_lifecycle.py`) give 277 passed, and ruff check and ruff format are clean on both. I didn't run the full suite this round; the script's gate runs it.

I also added a line to `plan.md` saying how fixtures are reached. Nothing new went into `notes.md`, and no decisions were raised.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_windows.py tests/test_setup_lifecycle.py
$ uv run --group dev ruff format tests/test_windows.py tests/test_setup_lifecycle.py && uv run --group dev ruff check tests/test_windows.py tests/test_setup_lifecycle.py
