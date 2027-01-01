VERDICT: PASS

I found no Critical or High issue. The change makes the landing safer: a change whose patch-round records git can't read now stops the batch before the yes at a first landing, where before it only stopped later inside `land`.

## Notes

**Trust boundaries the change touches:**
- The patch round's records and the state of the worktree (which files git tracks, and the trees each round recorded). Both reach `round_owners()`.
- The file paths that `unmade_said()` now puts into a refusal's or a signal's words, which the person reads on the landing's question or the board.
- The contract "no batch approves itself over an edit no review read".

**STRIDE, briefly:**
- **Tampering or elevation of privilege.** The one real risk was the new `before` key being counted as a round's own work, which would let a first landing commit a file no review passed. It isn't counted. `before` is read only in `unmade_said()`, at `landing.py:3932`. `_ship_args()`, at `landing.py:3779`, builds the round's own paths from `owned` and `after` alone, and so do `unmade_edits()` (`round_edits.py:248`) and `_patch_item()` (`landing.py:4055`). `round_owners()` also leaves out of `before` any path that is already in `made` or `after`. So which files each landing takes in is unchanged, as the spec requires.
- **Repudiation, or a missing signal.** The new `elif` in `land_signals()` fires only when `round_owners()` returns None and "no snapshot" isn't already naming the same cause. When that guard holds the new signal back, the `UNREVIEWED_UNKNOWN` signal is already showing, so the batch is never clear either way. The `unreviewed` kind already existed, so autopilot and the approver handle it as they did before.
- **Stale reading.** `_land_step` now reuses the owners reading from `_land_readiness` instead of reading it again. Between the two, only `forged_records()` and the refusals for unrun accept checks and cases run, and none of them writes, so the reading can't go stale. At `stage: test`, passing `round_owners()` to `unmade_refusal()` changes nothing, because `unmade_edits()` returns `[]` for a change that wasn't put back. A None reading is still refused in `_land_step` with `ROUNDS_UNREAD`, as before.
- **Injection.** The path names are joined into plain text only: no shell, no template, no `eval`. The board builds every node with `textContent`.
- **Destructive advice.** The new wording in `BEFORE_WAY` replaces "remove each" for the case where removing the file would throw away a round's reviewed edit. The refusal itself still stands; only its words change.

**Secrets and dependencies:** the change adds neither.

**What I checked:** I read the intent and the whole diff of `landing.py`, `round_edits.py`, the README and `patch-round.md`. I traced every reader of `round_owners()` and of the new `before` key, and the `_land_step` path from the readiness reading to `ship`. The gate record, `build/round-1.gate.md`, shows `Scope: round`, a PASS and exit 0. I ran no tests.

- NIT: plugins/factory/scripts/landing.py:2024: if `round_owners()` returns None, a first landing reads it again here when `owners` is None, though git's answers are usually cached for the call {robustness S low}
