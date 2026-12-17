VERDICT: PASS

I couldn't run the end-to-end path. The machine's slots stayed short for about 300 seconds, so my one test command was refused twice with exit 75 and never ran. The verdict rests on the gate record and my reading of the diff.

The gate record `build/round-1.gate.md` is `GATE: PASS`. It ran `./check.sh` with exit 0 on this build. It covers the whole suite, including the three new tests, `ruff` and `claude plugin validate`.

The diff matches the intent's Approach:
- `cmd_context()` now defaults its base from `load_config(main_root(root))`, as the other commands do.
- `closing.py`'s `_lock_path()` and `board.py`'s `_common_dir()` call `sdlc.git_common_dir(home)`. The `.sdlc/lock` fallback outside git is kept, and the lock path is unchanged.
- I didn't read the `tests/conftest.py` fixture change itself. The builder's report says it writes empty ignore and attributes files and points `core.excludesFile` and `core.attributesFile` at them. A new test in `tests/test_suite_shape.py` covers that.

## Notes
- This is a Tier 1 change, so there is no `spec.md` and no `checks.md`. The Approach names no end-to-end command, so the closest path is the three new tests, which the gate ran.
- I couldn't run the three new tests myself; the gate record is the only evidence for them.

## Evidence
```
$ git status --short
$ git diff -- scripts
$ uv run --group dev pytest tests/test_sdlc.py::test_context_takes_its_base_from_the_main_checkout tests/test_suite_shape.py::test_a_global_ignore_never_reaches_a_test tests/test_git_reads.py::test_closing_and_the_board_read_the_common_dir_through_sdlc -q
```
