I found one High finding, so this round needs changes. The gate record (`./check.sh`, exit 0) was enough; I didn't run anything myself.

VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/autopilot.py:819: Moving a held change to `stage: test` lets it land without anyone being asked. Autopilot can hold a change for reasons that `land-check` doesn't treat as signals: a host's own `[autopilot] guards` path (like `src/**`), the plugin's own code (`own_paths()`; in this repo `factory.py`, `autopilot.py` and `sdlc.py` aren't in `[review] sensitive`), or a `- CONTRACT:`/`- RELAX:` line in a reply. Before this change such a change stayed at `stage: build`, so `land-check` never listed it. Now it does. `land_signals()` (`landing.py:665`) has no signal for any of those causes, and `land.auto` defaults to true (`factory.py:221`), which this repo doesn't override. So a held READY change with nothing else flagged reads `clear`, and the next `/sdlc-factory:land` approves its own WAIT and commits it as `Sdlc-Landed: by=auto`. That would be code autopilot opened, specced and built unseen, held because a person must see it, landed without one ever being asked. The control the intent says stays ("a held change is still never landed by autopilot") is kept in name but bypassed in effect. Fix: make `land_signals()` raise a signal (e.g. kind `held`, "autopilot held it: <why>") for a change autopilot held, so `clear` is false and the WAIT asks. Read it from a marker the hold writes into the change folder, such as its `held:` line in `runs/autopilot.md` or a dedicated file, and copy it into `factory_records.py` if core needs it. Add a test that the handed-back change in `test_a_held_ready_change_is_handed_back_at_stage_test` comes out of `land_check` with that signal and `clear` false. Doing only the hand-back, as now, turns every hold the landing can't see into a landing nobody approves.

## Notes

**Trust boundary.** The change is model-written code, built unattended from seeds autopilot opened itself. Its hold (`hold_causes()`) is the control that sends it to a person. This diff moves the change across that line, from never offered for landing to offered for landing, without carrying the hold's reason across. That is the finding above (STRIDE: elevation of privilege, an unattended build reaching the base branch).

**What I checked and found sound:**
- **Autopilot itself still never lands a held change.**
  - `landing_due()` (`autopilot.py:1240`) picks only changes at `place == "ready"`, and `land_batch()` passes only those ids to `train --begin`. A held change at `stage: test` therefore never enters autopilot's own train.
  - `hand_back()` doesn't change `place`.
- **`hand_back()`:**
  - It runs only the fixed `AUTOPILOT_STEPS["finish"]` argv (`stage <num> test`) through `run_step`, with no shell.
  - `num` comes from the change's name in autopilot's own state in the git common dir, not from outside input.
  - It acts only on `place == "held"`, a last reading of `done`, and a frontmatter `stage` of `build`, read as text.
- **The extra stage call in `finish()`:** its result is ignored on purpose. A refusal is retried at the run's end and noted in `runs/autopilot.md`, which records nothing beyond what the run already writes. No secrets, and no new dependencies.
- **Held ESCALATEs (D1):** handing these back too adds no exposure, because `land-check` already flags an ESCALATE as a signal (`escalated`), so its landing asks. D1 is fine as a default.
- **Tests:** the new ones cover the move, the not-done case and the end-of-run retry. None covers what `land-check` concludes about the handed-back change; the fix above adds that.
