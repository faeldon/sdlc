The one missing change, the drop test, is added and passing. The other two were already in this worktree from patch round 1, and I left them as they were. No code changed this round, I ran no git commands, and the work is uncommitted.

## Kept changes

- **land-1, code (`_read_proposal()`):** already made. Close recognises the change's pull request by its recorded link or, with no link, as the one open from the branch.
- **land-1, docs:** already made. The bullet on a teammate's commits is under *Its limits* in `docs/REFERENCE.md`.
- **patch-1, test:** added `test_a_drop_made_here_before_it_merged_isn_t_recorded` in `tests/test_checkout.py`.
  - **Steps:** the change is dropped on the second machine while the pull request is open. The first machine then refreshes it, it merges, and the second machine closes.
  - **Checks:** close exits 1 with "landed and isn't a drop". No `Drop` commit exists, and the refs, record, worktree, pull request and issue are unchanged.

**Broken run (R11):** I replaced the link match with `answer["state"] == "open"`, the reviewer's own example. Only the new test went red, because close exited 0. I put the code back and confirmed the file is identical to before.

## Tests

- **This worktree:** 76 passed, 2 skipped in `tests/test_checkout.py`. The two skipped are the folding tests, which need 533.
- **Scratch copy of `main` with this change's code applied:** all 78 passed, including the folding tests.
- Lint and formatting pass. I didn't run the full suite, since only a test and a line of `plan.md` changed.

At the landing, check that the two folding tests run rather than skip. Once this change sits on 533, their `skipif` does nothing and can be removed.

D3 stays as decided, "accepted as built". The new test covers a checkout that recorded a link. One made while GitHub was unreadable has no link, so D3's accepted risk still applies there.

No answer in the ledger needed new code this round, so there is no `BUILT` line, and I have no new decisions to raise.

## Evidence

```
$ uv run --group dev pytest -q tests/test_checkout.py
$ cd /tmp/stack535 && uv run --group dev pytest -q tests/test_checkout.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
```
