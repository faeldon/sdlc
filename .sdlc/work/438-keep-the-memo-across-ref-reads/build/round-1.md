The change is built and left uncommitted: in a retrospective over a three-change window with one release tag, git calls fall from 182 to 145. No kept read now runs twice, and none of its git reads is treated as a write. The named tests pass and lint is clean. I didn't run the full suite; the gate does that.

**Slices built**
1. **The classifier, `_git_class()` in `factory.py`.** Leading `-c <key>=<value>` pairs are skipped, so the verb after them decides the class. A `-c` with no `=` or no verb after it stays a write. `for-each-ref` is added to `_GIT_KEPT`. Two new helpers:
   - `_tag_lists()` keeps a `tag` only when it carries a listing flag (`--list`, `-l`, `--contains`, `--merged`, `--no-merged`, `--points-at`) and nothing else but `--sort=`, `--format=`, a value for one of those flags, or a pattern. Every other `tag` stays a write, including `-d`, `-f`, `-a`, a bare tag name, a bare `tag`, and `--contains` followed by a flag.
   - `_grep_names_a_revision()` keeps a `grep` only when it uses known no-value flags (or `-e <pattern>`) and names a revision after the pattern. Any other `grep` (`--cached`, `--untracked`, `--no-index`, a flag that takes a value, no revision) is a `pass`.
2. **Core's copy in `scripts/sdlc.py`.** The same constants and functions; every new argv shape is added to `test_core_s_git_class_is_the_factory_s`.
3. **`_lookback(home, trunk, sized=None)` in `retro.py`.** It takes each change's rows from the window's own reading (`retro()` passes `f["rows"]`) and reads `_change_rows()` only for changes the window didn't size. I also updated the comment in `report_figures()` that said tag reads empty the memo.
4. **The nit (2026-12-18-7).** In `tell` and `instruct`, the `words_path.unlink()` after the row is written is now wrapped in `suppress(OSError)`.

**Tests added**
- **`test_a_retrospective_repeats_no_kept_read`** (`tests/test_retro.py`): no kept read runs twice in a retrospective and no read in it is classed as a write. Before the fix it failed with 36 repeats, caused by 10 reads classed as writes: six `tag --contains/--merged`, two `-c … log`, one `for-each-ref` and one `grep <rev>`.
- **`test_git_class_of_each_ref_read`** (`tests/test_factory_eval.py`, 39 cases): pins the class of each new argv shape, including the ones that must stay a write or a pass.
- **`test_lookback_reads_only_the_changes_the_window_did_not_size`**: failed with a `TypeError` before the change.
- **`test_tell_keeps_its_row_when_the_words_file_cannot_be_removed`** and **`test_instruct_keeps_its_line_when_the_words_file_cannot_be_removed`**: both failed with `PermissionError` before the fix.

**Where I departed from the intent**
- The counting test is in `tests/test_retro.py`, not `tests/test_git_reads.py` as the Approach says, because the window fixture it needs (`_memo_window()`, `_git_runs()`) lives there.
- With the classifier fixed, the memo would already serve `_lookback()`'s repeated `diff --numstat` reads. So the counting test alone can't show the `_lookback()` change, and it has its own test.

**Test runs**
- `-k git_class` in `tests/test_factory_eval.py`: 107 passed.
- The seven named tests: 7 passed.
- `test_git_reads`, `test_supervisor`, `test_factory_edits`, `test_modules` and `test_windows`: 491 passed.
- Before the final runs, a filtered run of `tests/test_retro.py` (memo, lookback, architecture, tests, subtraction, release): 393 passed.

**`plan.md`** is written, with an "As built" section: the 145-call figure, `_GREP_TREES` dropped as redundant, and the `--contains -d` case. Nothing was left for `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff check scripts/sdlc.py scripts/retro.py plugins/factory/scripts/factory.py tests/test_factory_eval.py tests/test_retro.py tests/test_supervisor.py tests/test_factory_edits.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/retro.py plugins/factory/scripts/factory.py tests/test_factory_eval.py tests/test_retro.py tests/test_supervisor.py tests/test_factory_edits.py
$ uv run --group dev pytest -q tests/test_factory_eval.py -k git_class
$ uv run --group dev pytest -q tests/test_retro.py::test_a_retrospective_repeats_no_kept_read tests/test_retro.py::test_lookback_reads_only_the_changes_the_window_did_not_size tests/test_retro.py::test_the_memo_changes_no_figure tests/test_retro.py::test_git_reads_grow_by_at_most_the_bound_per_change tests/test_retro.py::test_a_read_outside_retro_is_never_kept tests/test_factory_edits.py::test_tell_keeps_its_row_when_the_words_file_cannot_be_removed tests/test_supervisor.py::test_instruct_keeps_its_line_when_the_words_file_cannot_be_removed
$ uv run --group dev pytest -q -n 4 tests/test_git_reads.py tests/test_supervisor.py tests/test_factory_edits.py tests/test_modules.py tests/test_windows.py
```
