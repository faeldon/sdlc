I've traced the new `--cancel`, resume and budget-stop paths. I found no Critical or High issue: one Medium on the crash-resume path, and one older problem this change makes worse. Writing up the review now.

VERDICT: PASS

- DECISION: [default: policy] (supersedes D1) A resumed train runs `land-check` again on its batch before `train --run`. If `land-check` would now hold any change in the batch, the loop sends `train --stop`, so the changes go back, and holds each one with `land-check`'s reason. Otherwise it keeps `land-check`'s signal kinds in `kinds`, so those landings count towards change risk.
  - OPTION: run `land-check` again on resume — the holds (cases, a person's step, the probe, `commands`, `unbuilt`) and change risk are both current after a crash, using code `land_batch()` already has; it adds one more `land-check` (and probe) run, only on the crash path
  - OPTION: keep the kinds at `train --begin` (D1's second option) — change risk is exact, but holds are still read as they stood before the crash, however long the gap
  - OPTION: kept signals only (D1's default) — no new code, but resumed landings add no change risk and any hold that arose during the gap is missed
  - WHY: `resume_train()` lands unattended, as `Sdlc-Landed: by=autopilot`, with no fresh `land-check`. That is the step that keeps a change only the person may land (a person's step, skills' cases, a probe flag, a change that sets what a close runs, an answer the build doesn't follow yet) out of an autopilot train. A crash can leave hours between `--begin`'s check and the landing, and an answer the person gives in that gap is exactly the `unbuilt` case.

- PREEXISTING: plugins/factory/scripts/autopilot.py:2043: `_run_loop()` pops `state["ended"]`, and `cmd_autopilot`'s `--run` refuses only a held lock or no state. So `--run` restarts a run the person ended with `--cancel`, with no new `--begin` or WAIT, and `--run` is in the skill's `allowed-tools`. 729 makes this worse: `--cancel` now ends a crashed run and leaves its train for `/sdlc-factory:land`, but a later `--run` would take that train as the run's own (`train_there()` → `resume_train()`) and land it as autopilot. Fix: `--run` refuses a state whose `ended.reason` is a cancel (or any `ended`), naming `--begin`.

## Notes

**Trust boundaries.** The diff touches four:
- **The run's state, the train's state and the cancel file.** All are same-user files in the git common dir or reports. The README already says `--by autopilot` guards against accident, not against another process.
- **`git show <commit>:<path>` in `landed_usd()`.** It is called with a list of arguments, no shell. The spec starts with a commit sha, so it can't be read as an option, and the path is built from `work_rel()` and a state name. It reads and writes nothing.
- **The board's kept `usd`.** It is type-checked (`isinstance(..., int | float)`) before it is summed, and the page renders with `textContent`.
- **`--cancel`, which runs with no prompt.** It now ends a run, which is more than writing the cancel file.

**STRIDE.** Spoofing and repudiation are unchanged: landings still record `by=autopilot`. Tampering is limited to same-user state. No new information goes out: the preview and `--cancel` add only change names and who began the train. Denial of service gets better: the budget and cancel now stop a train in flight, and another person's train no longer holds the batch forever. Elevation is the resume path above.

**Medium, `resume_train()` (autopilot.py:1640)** skips `land_batch()`'s `land-check`. It is reached only after a crash, on a train autopilot began, so the holds were right when it began. A hold that arises in the gap (the person answering a decision, a probe that would now flag) goes unread, and the landing counts no change risk. The fix is in the decision above. This is not a CHANGE: it needs a crash, plus a change made by the person in the gap, and no agent edits a change at `stage: test` meanwhile.

**Low, D2 (`--cancel` runs `hand_back()`'s `stage NNN test`).** I agree with the default. A stage move starts, stops and lands nothing. It runs under the run lock, so no loop can race it, and only for changes whose own verdicts read `done`. The contract line "starts, stops or lands nothing" still holds.

**Low, the gap between `--begin` and `--run`.** If `--cancel` lands after `--begin` has written its state but before `--run` takes the lock, it now ends the run. That is what a cancel means, so I count it as correct, but the summary will show a run that never ran.

**Done well:**
- A budget's stop is kept apart from the person's cancel (`train_stopped` against `state["cancel"]`). `told` sends `train --cancel` only once.
- A cancelled train that already holds a proposal is left under way, never `train --stop`, so nothing GitHub holds is withdrawn.
- Once a budget is spent, the loop stops reading the proposed train.
- `change_usd()` takes the higher of the read and kept figures, so a removed folder never lowers the total.
- An older state without `usd` still loads.

**What I checked:**
- I read `intent.md`, `decisions.md`, `notes.md`, `build/round-1.md`, `build/round-1.gate.md` (PASS, `./check.sh --round --remote`, Scope: round, exit 0) and the full diff.
- `land_batch()`'s holds against `resume_train()`.
- `hand_back()`, `autopilot_lock()`, the `--cancel`, `--run` and `--summary` branches of `cmd_autopilot`, and `_run_loop()`'s reset of `ended`.
- `factory.closes()` (the commit is the Close's first parent), and `train.py`'s guards on `train --run`.
- The skill's `allowed-tools` for `--cancel` and `--run`.

I ran no tests and no gate.
