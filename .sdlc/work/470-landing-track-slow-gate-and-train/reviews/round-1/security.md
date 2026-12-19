VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** This change has one new input: `landing.train_gating()` takes each lower change's checkout path from the train state's `worktree` field and joins `work_rel()` and the change name onto it. The train state lives in the git common dir. The factory writes it itself: `train --begin` copies in `r["worktree"]` (landing.py:3397), and a later stack updates it (landing.py:3572). Neither the state nor these paths come from a host, a model or the network. The rest of the change adds one value to a fixed tuple (`LAND_STEPS`, in both copies) and one new label and position on the board.

STRIDE, briefly:
- **Spoofing and elevation.** To forge `worktree` or a change name, someone must be able to write to `.git/`. A same-user process like that can already do far more, so it gains nothing here.
- **Tampering.** The only new write is `runs/land-step.md` (plus a `land-times.jsonl` row), into each stacked lower change's folder. `_train_waits()` already writes these same records into the same checkouts the same way (landing.py:3660–3679).
  - The record is not a verdict and is not vouched. The train never reads it, and `_worktree_print()` leaves `runs/` out of a refusal's print. So nothing new can sway a verdict or the gate's tree hash.
  - The gating checkout's own record is still written before its tree is hashed, as before.
- **Repudiation.** No record that is vouched changes, and nothing is added to `RUN_STEPS`.
- **Information disclosure.** `_record_land()` is called without `problems`, so no paths from this machine reach a committed record.
- **Denial of service.** The loop is bounded by the train's live order and adds no git calls (the plan notes this was kept under `STEP_GIT_BOUND`).

**What I checked:**
- **Input.** No shell, SQL, template or `eval`. The path is joined from fields the factory wrote itself, and the board shows the new label through `textContent`, as before.
- **Authorization.** No path is protected here, and the writes go only to change folders the train already holds in its state.
- **Secrets.** None in the code, the tests or the change's artifacts.
- **Dependencies.** None added.
- **Agent and model features.** No model output is read.
- **Destructive operations.** Nothing is deleted or overwritten beyond the board's step record, which `_record_land()` already rewrites on every step.

**Low (Info):** `_record_land()` writes `runs/land-step.md` through a plain `write_text`, which follows a symlink. A change whose branch committed `runs/land-step.md` as a symlink could send that write elsewhere, and `train_gating()` now does this for every lower change too, not just the gating one. The same is true of every caller before this change, and it needs a committed symlink plus a train that stacks it, so it is not worth fixing here.

**Done well:**
- The helper reuses `train_live()`, `_stacked()` and `_record_land()` rather than parsing anything again.
- It skips stop and eject records, and changes that aren't stacked or whose checkout is gone, as `_train_waits()` does.
- The pinned copy in `factory_records.py` was updated in step.

**Ran:**
- `git status`, `git diff` for every source file.
- Read `_record_land()`, `_train_waits()`, `train_live()`, `_stacked()` and `train_names()`, and where the train state gets `worktree`.
- `grep` for every reader of `LAND_TIMES`.
- Read the gate record `build/round-1.gate.md`: PASS, `Scope: round`, exit 0. I did not run the gate myself.
