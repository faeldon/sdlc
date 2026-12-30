VERDICT: PASS

I found no Critical or Required findings. I read the diff against the intent, since there is no `spec.md` (this is Tier 1). I did not run any tests.

- **Gate:** `build/round-1.gate.md` is `GATE: PASS` (round check, `Scope: round`).
- **Cost:** `run_usd()` now takes the higher of a change's folder figure and the one kept in its state entry, so a landed change stays counted. The landed figure comes from the change's own commit. `closes()` returns the `Close` commit's parent as `commit`, which is the commit that holds the landing agents' runs, so this matches the intent.
- **State written before 729:** an entry with no `usd` counts 0 when its folder is gone, as the Constraints require.
- **Board:** `board.py` applies the same rule, using `max(folder, kept)`.
- **Stopping a train:** the loop now wakes every `PARK_SLICE` while a train runs and sends one `train --cancel` for a cancel, a code change or a spent budget. The `told` flag keeps it to one.
- **Budget stop:** it sets `train_stopped` and leaves `state["cancel"]` alone, so builds in flight still reach `stage: test`. `apply_landing` holds each change the train put back, naming the budget.
- **Proposed changes:** a cancel with a change already proposed leaves the train under way and never runs `train --stop`.
- **No new trains after a spent budget:** `starts()` gates both the proposed-wait read and the new-batch path on `not stops`.
- **A train already there:**
  - The run's own train, with no loop moving it, is resumed. Its due acceptance checks run first, then `train --run`.
  - Another train, or one moving, begins nothing and leaves the changes `ready`.
  - A moving train is waited out like a park.
  - One standing still ends the run through `end_reason`, naming the train.
  - A `ready` change whose `Close` is already on the base branch is placed `landed`.
- **Crashed run:** `--cancel` takes the lock, ends the run through `end_stopped()` and `end_run()`, and names any train it left with the two ways on. With no unfinished run it still refuses.
- **Decisions:** D1 and D2 are the builder's open defaults. I agree with both. The `hand_back()` stage move on a crashed run's `--cancel` is a stage move only, so it does not break the contract that `--cancel` starts, stops and lands nothing itself.

## Notes
- NIT: plugins/factory/scripts/autopilot.py:2007: `landed_meanwhile` runs a `git log --first-parent` through `closes()` on every pass while any change is `ready`. Check the base's head hash first, or cache it per pass. {robustness S low}
- Done well: `_land_train` is factored out, so the fresh and resumed paths share one acceptance-then-run sequence. `train_there()` states its own-train rule once.
- I did not run the new tests; the gate record covers the round's tests.
