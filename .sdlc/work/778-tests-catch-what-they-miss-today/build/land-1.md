Both conflicts were in import lines, and I kept both changes' names in each file.

**`tests/land_helpers.py`**
- 777's side added `from train_driver import ask_first`.
- 778's side added `_git` to the `factory_helpers` import.
- The merged file has `from factory_helpers import ROOT, _folder, _git, _load, _recorded, said_calls` and `from train_driver import ask_first`.

**`tests/train_helpers.py`**
- 777's side added `ask_first` to the `train_driver` import.
- 778's side added `_git` to the `factory_helpers` import.
- The merged file has `from factory_helpers import ROOT, _folder, _git, _load, _recorded` and `from train_driver import ask_first, asked, drive_train, verdict, verified`.

I didn't read either spec or diff with `git show`. The conflicts were import lines only, and the checks below show each added name is defined and used.

I left `ask_first`'s definition in `train_driver.py` and `_git`'s in `factory_helpers.py` as they were. I noticed nothing else to report.

## Evidence

- `grep -n -E '^(<<<<<<<|=======|>>>>>>>)'` on both files found exactly one conflict block in each, and I removed both.
- Another `grep` found `def ask_first` at `train_driver.py:28` and `def _git` at `factory_helpers.py:61`. Both names are used in both helper files (`_git` 18 and 19 matches, `ask_first` 3 and 3).
- `ruff check` on the two files reported "All checks passed!".
- A Python import of `land_helpers` and `train_helpers` from `tests/` printed `ok`.
- I ran no test suite. The import check is the only run, so the full gate at the train's tip still has to cover the merged behaviour.
