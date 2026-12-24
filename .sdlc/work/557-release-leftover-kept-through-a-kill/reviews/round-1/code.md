VERDICT: PASS

- PREEXISTING: scripts/closing.py:4333: `_release_question()` says "in place of `<sha>`, which an earlier release left there" only when there is no release record. A proposal stopped after its record and before its push, then asked again on another plan, replaces the leftover without the question naming it. The builder's `notes.md` records this too. I read it in the code and did not run it.

## Notes

No Critical or Required findings.

**Correctness, against the intent's outcomes** (Tier 1, so there is no spec or plan):
- **Leftover replaced after a stop:** the record, with `pushed` naming the leftover, is now written before the ref moves. A stop before the record leaves the ref on the leftover. A stop after it leaves a record that `_release_foreign()` accepts.
- **Rerun finishes the work:** `made` is read from the record, and `update-ref` runs on every pass through `_propose_release()`, so a ref left behind is moved before the push. A kill before the record makes the commit again. The earlier object was never recorded, pushed or referenced, so this does not produce a second pull request.
- **Another's commit still refused:** `_release_foreign()` is unchanged, and the new test covers all four stop points.
- **Other readers of the ref:** `PROPOSED_REF` for the release is read only by `_release_foreign()` with no record. Finishing, waiting and `_leave_proposal()` with a record go by the record, so the new order does not affect them.

**Done well:**
- The fix moves the existing ref write to one place and adds no state to `RELEASE_LIFECYCLE`.
- A ref git refuses to move is now refused with a clear way on.
- The tests kill the run on both sides of each write and check the outcome on the bare remote.

**What I ran:** only read-only commands (`git status`, `git diff`, `grep`, `sed`). I ran no tests and relied on the round gate record: attempt 2 passed with `Scope: round`. Its output tail doesn't show a test count. The first shell call exited 75 because the machine's slots stayed short, and the retry ran.
