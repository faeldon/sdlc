DECISION: ESCALATE

**Why:** Every reviewer passed round 1, and the gate was green. D3 is a default the build doesn't follow yet: no builder report after the security round says `- BUILT:` for it. It covers a policy question about unattended landings after a crash, so the person has to decide it before this lands.

**Open items**
- security: `resume_train()` skips `land-check`, so a hold that arose during the gap is missed and the resumed landings add no change risk. This is D3. The reviewer rated it Medium and did not make it a CHANGE.
- security (pre-existing, made worse by 729): `--run` restarts a run the person ended with `--cancel`, so it could land that run's train as autopilot. It is in `notes.md`.

**Decisions to confirm**
- SETTLED: D2: The intent's Approach names `end_run()`, and the security reviewer checked the path. `hand_back()`'s `stage NNN test` is a stage move that starts, stops and lands nothing. It runs under the run lock, and only for changes whose own verdicts read `done`.
- ESCALATED: D3: This is a policy default the build doesn't follow yet. `resume_train()` lands unattended as `Sdlc-Landed: by=autopilot` with no fresh `land-check`. The person must choose between re-running `land-check` on resume, keeping the kinds at `train --begin`, and keeping only the kept signals. A patch round then builds that answer.
  - OPTION: Run `land-check` again on resume (the default). Holds and change risk are both current after a crash, using code `land_batch()` already has. It costs one more `land-check` and probe run, only on the crash path.
  - OPTION: Keep the kinds at `train --begin`. Change risk is exact, but holds are still read as they stood before the crash.
  - OPTION: Keep only the kept signals. This needs no new code, but resumed landings add no change risk and any hold from the gap is missed.
  - WHY: Only a fresh `land-check` keeps a change the person alone may land out of an autopilot train, and a crash can leave hours between `--begin` and the landing.
- D1 is superseded by D3. D4 is a finding, so it is shown and not a decision.

**Every other reason you escalate for**
- ESCALATED: look: plugins/factory/scripts/autopilot.py: `resume_train()` — the unfollowed D3 is the only thing holding this change back, and its answer needs a patch round.
  - RISK: medium: a resumed train could land a change the person alone may land, or one with a hold that arose after `--begin`.

**What the person should see at the landing**
- SHOWN: D4 (ux finding) — the `--cancel` output names a left-over train and the two ways on (`/sdlc-factory:land` and `train --stop`) only in `train.ways_on`. That field doesn't reach `summary.md`, and the skill doesn't tell the model to relay it.
- SHOWN: Round 1's gate was `./check.sh --round --remote`: PASS, round scope, exit 0.

**For the person at ship:** Start with `plugins/factory/scripts/autopilot.py`: `resume_train()`, `--cancel`/`end_run()`/`hand_back()`, and the budget stop (`train_stopped`, `change_usd()`, `landed_usd()`). No published interface is touched that the person hasn't approved.

- IMPACT: patch — autopilot now keeps to its budget and ends cleanly. Nothing anyone holding the previous release must do changes, and no config key changes.

- UNDONE: A train resumed after a crash (`resume_train()`) carries each change's signal kinds only as the state kept them, which is none until a change lands: `land_batch()` reads them from `land-check` inside its worker and they reach the state only with the landing. So a resumed train's landings add no change risk. Keeping the kinds in the state at `train --begin` would close it; it needs the worker to hand them back before `train --run`. → dropped: D3 settles this. Whichever way the person decides, the patch round builds it; if they pick re-running `land-check`, this note is done.
- UNDONE: `factory.run_cost()` and `run_records.cost()` still each parse `runs/costs.jsonl`; `factory.costs_of()` now takes the bytes, so the board's copy could read a commit's file the same way if it ever needs to. → nit: plugins/factory/scripts/factory.py, scripts/run_records.py: have `run_records.cost()` share the parsing of `costs.jsonl` with `factory.costs_of()` {cleanup S low}
- UNDONE: pre-existing: plugins/factory/scripts/autopilot.py:2043: `_run_loop()` pops `state["ended"]`, and `cmd_autopilot`'s `--run` refuses only a held lock or no state. So `--run` restarts a run the person ended with `--cancel`, with no new `--begin` or WAIT, and `--run` is in the skill's `allowed-tools`. 729 makes this worse: `--cancel` now ends a crashed run and leaves its train for `/sdlc-factory:land`, but a later `--run` would take that train as the run's own (`train_there()` → `resume_train()`) and land it as autopilot. Fix: `--run` refuses a state whose `ended.reason` is a cancel (or any `ended`), naming `--begin`. → seed: autopilot `--run` refuses a run the person ended with `--cancel`, naming `--begin` (no bug severity word was checked against the Bugs section, so it is carried as a seed)
