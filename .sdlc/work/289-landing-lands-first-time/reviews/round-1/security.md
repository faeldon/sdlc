VERDICT: PASS

## Notes

**Trust boundaries the change touches.** I ran each through STRIDE.

1. **`runs/land-resolution`, a file in the change's folder that decides the bytes the script writes into a worktree.**
   - **Tampering:** an agent can't change the record undetected. `_replay()` reads it from the pre-train commit with `git show` and replays it only while `vouched_text()` matches a line in the records ledger, which lives in the git common dir. A builder who edits it in a later round makes it unvouched, so nothing is replayed.
   - **Path injection:** none. The paths come from the record, but `set(results) != set(kept)` limits them to exactly the paths `git ls-files -u -z` reported at the conflict. So `../` or a path the record made up can't reach `write_bytes`.
   - **Content:** the blob id is fixed in the vouched record. A changed stage-2 or stage-3 id stops the replay, and modify/delete is refused (`"-" in parts[:3]`).
2. **Replaying a resolution before anyone has reviewed it.** A replay can only follow a gate ejection, and the gate runs before any reviewer. That's safe because R7 still writes `runs/land-resolved`. `resolution_signals()` therefore raises the signal, the run's full set of reviewers is asked (`wanted` in `land_verdict()`), and `clear` stays false until the review passes. Ejection by a review or a refusal unlinks the record before `_amend_record()`, so a resolution a reviewer stopped on is never replayed. `--stop` keeps it, as the spec says.
3. **The `replayed` third line of `runs/land-resolved`.** This line isn't vouched, but it only changes the wording of the review prompt. It doesn't change which reviewers run, the verdict, or the signal, so forging it only misleads the reviewer about how the resolution was made. Low.
4. **The `behind` signal.** The bound is read from the base branch (`_land()`), so a change can't raise its own. The git calls pass arguments as a list, with no shell. The signal can only add a reason to stop for the person; it never removes one.
5. **Several `--fix`.** Each fix is still refused unless the train was begun `--by person`, the change is in the batch, there's only one fix for that change, and the id is a ticked `(person, fix)` line in that change's `decisions.md`. Only the ids go on the command line, never the person's words. A refusal writes nothing to the state.
6. **Writes before a WAIT.** None added. The new state (`conflict`, `replayed`) is in `TRAIN_STATE` in the git common dir. Blobs from `hash-object -w` stay unreferenced until a record names them, like ship's deep-diff rounds.

**Medium / Low:**
- `_replay()` writes through the worktree path with `Path.write_bytes`, which follows a symlink. `_conflict_stages()` also drops the mode column of `ls-files -u`. So a conflicted path that is a symlink would be written to wherever it points, outside the repo. Reaching this needs a change that adds a symlink at a path that conflicts, and the bytes written are what the earlier resolver session left there. The resolver could already write arbitrary content, so this is a Low risk, not an exploit. The fix: skip the replay when either stage's mode is `120000` or the worktree path `is_symlink()`.
- NIT: plugins/factory/scripts/landing.py:3417: `_conflict_stages()` discards the mode field, so `_replay()` can't refuse a symlink (mode 120000), and `write_bytes` follows a symlink at the conflicted path out of the worktree; keep the mode and don't replay a path that is a symlink {robustness S med}

**Done well:** the ledger line is written before the record, and a failed vouch leaves nothing on disk. Blobs are read and written as bytes. The replay is all or nothing, with no partial replays. The ejection cause decides whether the record survives, which closes the "rerere replays a rejected resolution" hole the spec's rejected alternatives describe.

**Checked:** I read `intent.md`, `spec.md` and the diffs of `factory.py`, `landing.py` and the land skill. I also read `land_verdict()`, `resolution_signals()`, `_put_back()` and `_land_task()`'s handling of the marker. The gate record `build/round-1.gate.md` failed on attempt 1 (3 tests) and passed on attempt 2. I ran nothing else.
