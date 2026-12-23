Round 1 review: the diff is read and the new and existing print tests pass (7 of 7), so I'm writing the verdict now.

VERDICT: PASS

## Notes

No Critical or Required findings.

**Correctness, against the intent's Outcome**
- **Untracked edits:** `_worktree_print()` now hashes each `??` entry's bytes. `_status_entries()` lists with `--untracked-files=all`, so files in the change's folder appear one by one, not as a collapsed directory.
- **`runs/` rewrites:** `runs/` is filtered from the one `kept` list that both loops use, so a rewrite there leaves the print as it was.
- **Retry test:** `test_a_refusal_fixed_in_the_uncommitted_folder_is_retried` refuses a real `commit`, sees `eject`, fixes `intent.md`, then sees `commit` and lands it.
- **Unreadable file:** the print is None, which the reading already treats as nothing to compare (400 R11).

**Contract and cost**
- The print is still a pure read, and nothing in the policy doc's invariants moves.
- It reads each untracked file whole into memory. Ignored files aren't listed, so I see no practical cost.

**Docs:** I saw nothing in the code that needs a new claim. `skills/land/resume.md` already describes the retry after a fix.

**Done well:** the tests cover the negative cases too: a `runs/` rewrite, an edit to a link's target, a dangling link and a vanished file.

**What I ran**
- `git status`, `git diff --stat` and `git diff`, plus greps and reads of `train.py`, `landing.py` and `factory.py`.
- `uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k 'refused_in_the_uncommitted or fixed_in_the_uncommitted or worktree_print or refusal_records_its_worktree_print or nothing_changed_stays_an_eject or refusal_with_no_print'`, with `PYTHONDONTWRITEBYTECODE=1`: 7 passed.
- The gate record (`Scope: round`) reads PASS. I did not run the gate or the whole suite.
