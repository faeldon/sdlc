The patch round needed no edits. The code already does what you confirmed in D2, since rounds 1 and 2 built that default. Outside the change folders, `train.pushed_leaks()` looks only for the terms in the main checkout's `.sdlc/terms.local` (read through `factory._main_terms()`), not for the `DEFUSE` shapes. Its docstring says "Only the terms" and gives the reason.

- **Tests:** I reran the leak tests in `tests/test_train.py`, and all 7 passed. That covers both cases of the pushed-file term test, the case where git can't list the pushed files, and the 484 tests for leaks in change folders.
- **`plan.md`:** its "Departure from the Approach" section already records this choice, so I left it alone.

I ran no git command, raised no new decision, and added nothing to `notes.md`.

- BUILT: D2: outside the change folders, the landing scan looks only for the main checkout's `.sdlc/terms.local` terms, not the `DEFUSE` shapes (`train.pushed_leaks()`); a hit fails the landing gate with nothing run, named as `<path>:<line>`.
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_train.py -k "test_a_pushed_file_list or test_a_term_in_a_pushed_file or leak"
```
