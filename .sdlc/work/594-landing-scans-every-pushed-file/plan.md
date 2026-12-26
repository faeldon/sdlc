# 594 — The landing's leak scan reads every file it would push

> The build's plan for a Tier 1 change whose Approach touches more than a couple of files.

## Files to change

- `plugins/factory/scripts/factory.py`: `_leak_output()` takes the folder hits and the
  pushed-file hits apart and words each way on (`defuse` for the folders only); `_gate_step()`
  calls `train.leak_scan()`.
- `plugins/factory/scripts/train.py`: `pushed_leaks(root)` lists the tracked files checkout
  `root` changes against its merge base with the base branch (`factory._base()`,
  `factory._git_z()`, `--no-renames --diff-filter=d`), outside every change folder under
  `work_rel()`, and reads each for `factory._main_terms()` (UTF-8, a file that isn't text
  skipped). It holds the read itself rather than a `term_lines()` in `factory.py`: only
  `train.py` calls it (`tests/test_modules.py`'s line between script and module).
  `leak_scan()` returns the folder hits (`leak_lines()`'s old body) and those; `leak_lines()`
  stays their sum, which `_train_gate()` reads to refuse a reuse.
- `tests/test_modules.py`: `leak_scan` in `TRAIN_NAMES`.
- `tests/test_train_lifecycle.py`: the state-reader row moves from `train.leak_lines` to
  `train.leak_scan`, which now reads the train's state.
- `tests/test_factory_gate.py`: `_in_a_train()` stands in for `leak_scan`.
- `tests/test_train.py`: the new test, beside 484's leak tests.
- Docs: `plugins/factory/README.md`, `docs/REFERENCE.md` and the land skill's text on the scan.

## Work order

1. One slice: a train landing through a `land_remote` stand-in that passes, the scratch terms
   file in the main checkout and a term in a doc the change edits: red, `Exit: leak`, naming
   `<path>:<line>` and not the text, ejected; the same change without the term lands. Then the
   scan, the output's wording, and the docs.

## Tests

- `tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate` (parametrized
  `term` / `clean`): the Outcome's test; the red names `docs/guide.md:2`, says the change's code
  or docs and offers no `defuse` for it.
- `tests/test_train.py::test_a_pushed_file_list_git_cannot_give_is_a_hit` (round 1's
  security nit): with terms set, a pushed-file list git can't give is `UNLISTED`, a hit, so the
  scan never fails open.
- The existing 484 leak tests (`test_a_leak_in_the_folder_is_a_red_landing_gate`,
  `test_a_leak_under_the_tip_ejects_the_change_that_holds_it`) and the train lifecycle's
  `train.leak_lines` row keep the folder scan as it was.

## Departure from the Approach

Outside the change folders the scan reads the main checkout's terms alone, not `DEFUSE`'s
shapes (a `[default]` decision in the report): the remote runner already runs the generic
shapes in this repo's own scan, and `tests/test_nothing_local.py`, which plants them on purpose,
would redden every landing that edits it.

## Rollback

`git revert` undoes it all: nothing is written outside the repo, and the scan only reads.
