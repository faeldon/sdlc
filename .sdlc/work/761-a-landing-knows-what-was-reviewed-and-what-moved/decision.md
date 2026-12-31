DECISION: READY

**Why:** All three bugs are fixed, and the round-1 gate is green. The code, test, behaviour, docs and security reviewers all gave `VERDICT: PASS`. They found no Critical or High finding, and each fix has a test that fails without it. The review signal, the split-file fence and the gate limit all fail towards a signal, a refusal or a stop. Nothing in the reviews suggests the intent was wrong.

**Open items:**
- None. The seven findings are all nits or recorded notes: F1, F3 and F6 on the `SPLIT_LINES_MIN` threshold, F2 and F7 on README line wrapping, F5 on a missing test, and F4 on filtered checkouts. F4 is the only one filed as `recorded`.

**Decisions to confirm:**
- None. No `decisions.md` ledger lines are open.

**What the person should see at the landing:**
- SHOWN: `landing.py:1249` `_hashes_at()` hashes cleaned blobs, but snapshots hash the bytes on disk. On a host with eol or LFS filters, no reviewed patch round would clear a path, so batches would stop for the person every time. It fails safe, and it is recorded as finding F4.
- SHOWN: `split_sides()` counts a split only when at least 3 lines with real content moved. Common lines such as `return None` could meet that bar for a file a commit touched but moved nothing to. Any such edit is still staged as carried and read by the landing's reviewers. A split of 1 or 2 meaningful lines still stops the landing for the person.
- SHOWN: The last case of `test_a_put_back_changes_unreviewed_patch_is_a_signal` now expects a signal, on purpose, as the intent says.

**For the person at ship:** Look first at `landing.py`'s `_review_reach()`, then at `split_sides()` in `factory.py` and its use in `train.py`'s `resolve --continue`. After that, look at the order of the two checks in `patch_round.py`'s `patch_verdicts()` and `_train_verdicts()`. The change touches no published interface beyond what the intent names. The approved intent's *Contracts* section names the script holding a resolution to its files, the records ledger and the rule that a risky batch never approves itself, and all three are preserved.

- IMPACT: patch — a landing now signals more of what no reviewer read, accepts a correct resolution in a split file, and stops a patch round at its third failed gate. Nothing a holder of the previous release has to change.

- UNDONE: A landing's own `resolve` task (outside a train) still tells the resolver nothing about a split file: only `train-resolve` and `train.py`'s `--continue` fence read `split_sides()`, as only they read `deleted_sides()`. → seed: A landing's own resolve task tells the resolver about a split file and deleted file
- UNDONE: On a change a train put back, `patch_unreviewed()` still reads only the paths its unamended patch rounds changed: a hand edit to another path after the landing commit is no signal there, as before this change. → seed: A put-back change signals a hand edit to any path after its landing commit
