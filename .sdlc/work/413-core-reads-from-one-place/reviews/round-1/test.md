VERDICT: PASS

I read the diff and the gate record, and didn't run any tests. Two shell calls were refused because the machine's slots stayed short for about 300 seconds, so I used `Read` for the rest. The gate record, `build/round-1.gate.md`, shows `GATE: PASS`, `Exit: 0`, from `./check.sh`. I didn't read its test count, and the tail of its output I saw had none.

## Notes
- **Context base (Outcome 1).** `test_context_takes_its_base_from_the_main_checkout` writes an uncommitted `[git] base = "other"` into the worktree's config and asserts the report's `base == "main"`. Without the fix, `cmd_context` would read the worktree's config and report `other`, so the test fails without the change.
- **One reader (Outcome 2).** `test_closing_and_the_board_read_the_common_dir_through_sdlc` checks four things:
  - Neither `closing.py` nor `board.py` contains `--git-common-dir`.
  - `_lock_path` and `board._common_dir` agree with `sdlc.git_common_dir()` from a worktree and from the root.
  - Only one git call is made across those four reads, which exercises the memo.
  - Outside git, `_lock_path` still gives `.sdlc/lock` and `_common_dir` gives `None`.
- **Global ignore and attributes (Outcome 3).** `test_a_global_ignore_never_reaches_a_test` plants a fake XDG ignore and attributes file. It asserts `x.hidden` still shows in `git status` and `y.txt` has no attribute under the fixture's config. It then swaps the config out and asserts both stand-ins do bite. Reverting the `conftest.py` change would fail the first assertions, and the second pair shows the stand-ins can fail.
- **Nothing loosened.** No existing assertion was changed, and the two tests that need to run on Windows are marked `portable`.
- **`checks.md`.** There is none. Nothing needs it, because each requirement has a suite test that can fail.
- **Command run.** None. I ran no tests myself; the gate's record is the evidence.
