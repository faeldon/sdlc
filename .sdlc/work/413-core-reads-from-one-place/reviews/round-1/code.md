VERDICT: PASS

I read all three changes in the diff against the intent. I found nothing that needs rework, and the notes have no nits.

## Notes
- **Context base (`scripts/sdlc.py:12265`).** `cmd_context()` now reads `[git] base` from `load_config(main_root(root))`, as 367's other commands do. `test_context_takes_its_base_from_the_main_checkout` runs `cmd_context` from a worktree whose uncommitted config names `other`. It would fail without the fix, because the report's `base` would be `other`.
- **One reader of the common dir.**
  - `closing._lock_path()` and `board._common_dir()` now call `sdlc.git_common_dir()`.
  - The lock path still falls back to `.sdlc/lock` outside git.
  - The new test asserts neither file contains `--git-common-dir`. It also asserts the same paths from a worktree and from the main checkout, the unchanged fallback, and exactly one git call across four lookups.
- **Global git files in tests.**
  - The fixture in `tests/conftest.py` now sets `core.excludesFile` and `core.attributesFile` to empty files.
  - `test_a_global_ignore_never_reaches_a_test` plants a global ignore and attributes file under `XDG_CONFIG_HOME`.
  - It shows neither reaches the test, and that both bite once the fixture's config is swapped out. That second check is what keeps the test from passing for no reason.
- **Gate.** `build/round-1.gate.md` records `GATE: PASS` from `./check.sh`, exit 0. I did not run any tests myself.
- **Contract.** No test assertion is loosened, and no new path or invariant is touched. `closing.py` and `board.py` keep calling shared code as `sdlc.<name>`.
