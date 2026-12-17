VERDICT: PASS

The change does what the intent's Outcome says.

- `cmd_context()` now takes its default base from `load_config(main_root(root))`. A worktree config that names `other` as the base no longer steers it: the report's base stays `main`.
- `closing._lock_path()` and `board._common_dir()` now call `sdlc.git_common_dir()`.
  - The lock path is unchanged, including the `.sdlc/lock` fallback outside git.
  - The test asserts a single git call, which shows the memo is used.
- The fixture in `tests/conftest.py` points `core.excludesFile` and `core.attributesFile` at empty files. A new test shows a fake global ignore and attributes file bite once that config is removed, and not while it is in place.

I read the diff and found no failures and no loosened assertions.

## Notes
- There is no `checks.md` for this change, so I had no acceptance checks to read.
- The gate record `build/round-1.gate.md` shows `./check.sh` passing with exit 0, so I did not run the gate again. I ran only the three new tests. All three passed.
- My first Bash call was refused because the machine's slots stayed short for 301 seconds. A retry ran fine.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_context_takes_its_base_from_the_main_checkout tests/test_git_reads.py::test_closing_and_the_board_read_the_common_dir_through_sdlc tests/test_suite_shape.py::test_a_global_ignore_never_reaches_a_test
```
