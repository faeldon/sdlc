Writing up the review now: the six named tests I ran pass, and a few requirement clauses have no test that would catch their loss.

VERDICT: CHANGES

- CHANGE: tests/test_land.py: R3's "a list that can't be vouched is never written" has no test; make `factory._vouch` raise `OSError` during `land-fix --ask`, then assert it still exits 0, `build/land-1.untracked` doesn't exist, and `--commit` refuses an untracked file outside the folder as a stray
- CHANGE: tests/test_train.py: R12's "a failed read refuses" has no test; have `factory.landing._status_entries` return None during `resolve --continue` on a finished resolution, then assert the "git status failed in the change's worktree" refusal and that nothing was staged or continued (with `entries = _status_entries(root) or []` the stray check would pass on an empty listing, and I found no test that would catch it)
- CHANGE: tests/test_train.py: R8's "outside a train its words are unchanged" has no test; leave conflict markers in a `resolve --continue` with no train and assert the plain line holds `sdlc.py resolve <n> --continue` and `--abort`, and not `eject` (making the train wording unconditional fails nothing I found)

## Notes

- NIT: tests/test_train.py:1131: the `mode` case sets `120000` only on ours (`ids[2]`), so a check narrowed to that side would still pass; add a theirs-side case {tests S low}

**Coverage by requirement**
- **R1, R2:** covered. Both wrapped shapes are tested through `read_recover`, `land-check` and the commit message. The indented wrapped line exercises the unwrap in the look-ahead.
- **R3:** the tampered list and the `RECORD_GLOBS` entry are covered; the failed vouch is the first change above.
- **R4, R5:** covered. The existing `test_a_failed_record_files_the_reply_and_is_named` makes `_vouch` raise and checks the note is still written and read as a stop.
- **R6, R7, R9, R10, R11, R13:** covered. R9's and R13's tests are marked `portable`.
- **R8:** the train wording is covered; the wording outside a train is the third change above.
- **R12:** the single status read is covered; the failed read is the second change above.
- **R14:** the gate is green. The two edits to existing tests for R11's new entry shape are needed, and they don't weaken what those tests assert.

There is no `checks.md` in the change folder, so there were no checks to judge.

**The run**
- `build/round-1.gate.md` records `GATE: PASS` for `./check.sh`, exit 0. The lines it keeps don't include the pytest count. The builder's report gives 515 passed, 1 skipped for the six test files the spec names.
- I ran these four tests by name in the foreground with `uv run --group dev pytest -q -p no:cacheprovider`, and got 6 passed (the symlink test has three cases):
  - `test_a_failed_record_files_the_reply_and_is_named`
  - `test_resolve_continue_reads_status_once`
  - `test_a_replay_never_writes_through_a_symlink`
  - `test_a_fix_reads_an_untracked_list_it_didnt_write_as_none`
