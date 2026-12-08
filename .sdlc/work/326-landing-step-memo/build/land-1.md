I resolved the one conflict, a docstring in `_run_check()`, with no markers left. Lint, format and the tests I ran pass. I didn't run the full suite.

## `plugins/factory/scripts/factory.py`

The conflict wasn't with 325, whose diff doesn't touch this file. The other side is 323 (`482ce153`), already on main, which reworded the same docstring.

- **Kept from 323 (HEAD):** its corrected wording. `_run_check()` is "the one function that runs a host's check and build", and the host's other commands are `_run_setup()` and `shots()`'s `[ui] serve` and `[ui] shoot`.
- **Kept from 326:** the sentence saying an open memo is emptied first, because the host's command or a git hook may move a ref. I also kept the `_git_forget()` call before the subprocess runs (its R4).
- **Dropped:** only 326's older copy of the line "the one place this script runs a host's command". That is the claim 323 was built to remove.
- **Combined:** 323's text with 326's memo sentence added before "Raises what `subprocess.run` raises", re-wrapped to fit.

Both specs' requirements for this code still hold, and 325 is unaffected.

I noticed nothing else that needed changing.

## Evidence

$ ! grep -nE '^(<<<<<<<|=======$|>>>>>>>)' plugins/factory/scripts/factory.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py
$ uv run --group dev pytest -q -n auto tests/test_train.py -k "memo or git or step" tests/test_modules.py tests/test_windows.py
$ uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_windows.py
$ git show 482ce153 -- plugins/factory/scripts/factory.py tests
$ git show e124290dd77d46570f9184f81900e919c33e9669 --stat && git show fcd99ebc01b42403115a43900c00b13241de285b --stat
