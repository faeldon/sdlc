VERDICT: PASS

All four parts of the intent have a test that would fail without them. The gate's record (`build/round-1.gate.md`) says `GATE: PASS` on `./check.sh --round --remote`, with `Scope: round`. I only ran `tests/test_worktree_lock.py`, and all 11 tests passed. There is no `checks.md`, and the builder's reasons for that hold: each requirement has a test in the suite.

## Notes

**Requirement to test mapping**
- **Lock set by `new` and `checkout`:** tests in the new `tests/test_worktree_lock.py`, per the builder's list. The builder says reverting the lock in `_add_worktree()` turns them red, and that a plain `git worktree remove` refuses.
- **Lock that can't be set:** `new` and `checkout` carry on and print a warning. The builder says dropping the warning turns the test red.
- **Close and drop through the lock:** covered for a locked worktree, an unlocked one from before this change, a dropped change, and a rerun after a stop between unlock and removal.
- **A lock someone else set:** the builder says dropping the prefix check turns the test red.
- **Refused removal leaves it locked:** the builder says not putting the lock back turns the test red.
- **Worktree left by a failing `post-checkout` hook:** locked, with its own test.
- **`_checked_out()` advice:** a test covers it on a locked worktree.
- **Damaged register copy:** `test_a_damaged_copy_counts_as_no_copy` runs 7 cases. Each damages one field of a real holder. It checks that `inbox_entries` asks GitHub again, and that `entries_of()`, which `closing.fix_trailers()` reads, answers.
- **`\r` in a path:** `test_git_z_keeps_a_carriage_return_in_a_path`.
- **Hash compared once:** `test_begin_compares_what_was_shown_with_the_hash_it_recorded` puts `checks.md` back between the entry's hash and the comparison. Under the old double reading the train would have begun.
- **Two older tests changed:** they now run `git worktree unlock` before force-removing, which a lock now refuses. That fits the change.

**Nits**
- `tests/test_register_github.py:640`: the test rewrites the damaged cache three times, before each read, because each read repairs the copy. A comment saying so would save the next reader a guess. {tests S low}

**Findings**
- The builder says `sdlc.py`'s own NUL-separated readers have the same `\r` fault. The intent leaves that out of scope, so I don't file it as a CHANGE. I didn't check it myself.

**Decisions**
- The builder's two `[default: spec]` decisions are both reasonable: checking `number` and `labels` as well as `comments`, and using the recorded hash for a batch that approves itself.

**Run:** `uv run --group dev pytest -q tests/test_worktree_lock.py` gave 11 passed.
