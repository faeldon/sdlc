DECISION: READY

**Why:** `_worktree_print()` now hashes the contents of each untracked file and leaves the change's `runs/` out, as the intent's Approach describes. A test refuses a change, fixes `intent.md` in its uncommitted folder, sees `commit` named again and lands it. All five round 2 reviews are `VERDICT: PASS`, the one kept change (a test for the directory branch) was made, and the round gate is green.

**Open items:** none. No CHANGE is unresolved. The two minor nits (`read_bytes()` loading a file whole, from security; the test's `_and_never_runs` name, from test) are already marked `minor` in `findings.md`.

**Decisions to confirm:** none. The change has no `decisions.md`.

**Undone items:** none. The change has no `notes.md`, so there are no `- UNDONE:` lines.

- SHOWN: an edit inside a nested repo in the change's worktree does not change the print — git lists the repo as one directory and only its path is hashed, as the Approach says, so a refusal fixed only in there would still read `eject`
- SHOWN: a print stored by a train already under way, from before this fix, compares unequal once when the worktree has untracked files — that step is retried once and runs its own checks again

**For the person at ship:**
- Look first at `_worktree_print()` in `plugins/factory/scripts/train.py`, a `[review] sensitive` path. Check the `runs/` filter and that an unreadable file returns None.
- Then look at the two main tests in `tests/test_train.py`, `test_a_refusal_fixed_in_the_uncommitted_folder_is_retried` and `test_the_worktree_print_reads_untracked_files_and_never_runs`.
- The change touches no published interface.
- The gate record is for `./check.sh --round` (scope `round`), and no reviewer ran the whole suite.

- IMPACT: patch — a train now retries a refused change after a fix in an untracked file, where it used to eject it; nobody has to do anything differently
