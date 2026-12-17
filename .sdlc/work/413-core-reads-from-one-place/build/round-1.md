I've rerun the two piped test commands without the pipe and both passed, with the same counts as before. All three fixes are built, each with a test that failed for the expected reason before the fix and passes after it. Nothing is committed. I didn't run the full suite or `./check.sh`; the round's gate will, and it matters here because the fixture change affects every test.

**Slices built**

1. **`context` takes its default base from the main checkout.** `cmd_context()` in `scripts/sdlc.py` now reads it from `load_config(main_root(root))`, as the other commands already do. New test `test_context_takes_its_base_from_the_main_checkout` (in `tests/test_sdlc.py`) runs `context` from a change's worktree whose own config says `base = "other"`, a branch that exists. The report must say `main`; before the fix it said `other`.
2. **Only `sdlc.git_common_dir()` asks git for the common dir.** `closing.py`'s `_lock_path()` and `board.py`'s `_common_dir()` now call it instead of asking git themselves. The lock file's path is unchanged: `sdlc.lock` in the common dir inside git, `.sdlc/lock` outside it. New test `test_closing_and_the_board_read_the_common_dir_through_sdlc` (in `tests/test_git_reads.py`, marked portable) checks:
   - neither file asks git for the common dir itself (this failed before the fix);
   - both give the same paths as before, from a worktree and from the main checkout;
   - all those lookups together start only one git process;
   - outside git, the lock falls back to `.sdlc/lock` and the board gets no common dir.
3. **Tests no longer see the person's global ignore and attributes files.** The `git_identity` fixture in `tests/conftest.py` now writes empty `ignore` and `attributes` files and points `core.excludesFile` and `core.attributesFile` at them. New test `test_a_global_ignore_never_reaches_a_test` (in `tests/test_suite_shape.py`, marked portable) uses a fake global ignore listing `*.hidden` and a fake attributes file marking `*.txt`:
   - with the fixture's config, `x.hidden` still shows in `git status` and `y.txt` has no attribute;
   - with that config taken away, both fake files work again, so the test really checks something;
   - before the fixture change, `git status` didn't show `x.hidden`.

**Test runs**
- The two context-base tests: 2 passed.
- `test_suite_shape.py`: 5 passed.
- `test_git_reads.py`, `test_modules.py`, `test_windows.py`, `test_board.py` and `test_suite_shape.py` together: 889 passed, 68 skipped.
- `ruff check` and `ruff format --check` on the 7 changed files: clean.

**`plan.md`:** I wrote it before the code, since the change touches four files. One change since then: the fixture's test went into `tests/test_suite_shape.py`, next to the fixture's existing tests, instead of `test_git_reads.py`, and it now covers the attributes file too.

**`notes.md`:** nothing left.

No decisions raised.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest tests/test_sdlc.py::test_context_takes_its_base_from_the_main_checkout tests/test_sdlc.py::test_status_context_and_nits_read_a_trunk_that_isnt_main -q
$ uv run --group dev pytest tests/test_suite_shape.py -q
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_git_reads.py tests/test_modules.py tests/test_windows.py tests/test_board.py tests/test_suite_shape.py
$ uv run --group dev ruff check scripts/sdlc.py scripts/closing.py scripts/board.py tests/conftest.py tests/test_sdlc.py tests/test_git_reads.py tests/test_suite_shape.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/closing.py scripts/board.py tests/conftest.py tests/test_sdlc.py tests/test_git_reads.py tests/test_suite_shape.py
```
