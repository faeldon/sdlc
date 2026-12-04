VERDICT: PASS

## Notes

**Trust boundaries in this change.** Three things are new: the factory's reply files, which the model writes and the script reads to decide the next step; the person's yes, which approves the new paid fresh session (the reask); and `runs/mended`, which is now read for two kinds of line. There's no new network input and no shell, SQL, template or path injection. The new prompt text comes from fixed parts of `reask.md` plus the problem lines the script itself writes, the same way a mend's prompt does. There are no secrets and no new dependencies.

**STRIDE, briefly.**
- **Elevation and tampering:** a reask can't be taken out of turn.
  - `_reask_prompt` checks that `verdicts` names `way: reask` and lists the role. `_land_task`'s `land-reask` checks the same against `land_verdict`.
  - `cmd_agent` refuses a second reask in a round, using `reasked()`.
  - All of these refusals happen before `shots()` runs the host's `[ui]` commands and before `_claude()`, so a refused reask runs nothing and costs nothing.
- **Autopilot:** `cmd_agent` refuses both `reask` and `land-reask` under `autopilot_running()`.
  - `test_only_build_and_land_name_a_reask` checks that `autopilot.py` never names a reask.
  - `RUN_STEPS` has no reask, and `RUN_STOPS` adds `reask`, so `train --run` stops at a reask and never runs one.
- **Repudiation:** a reask is recorded as `<role> <round> reask` (or `<role> land-<n> reask` at landing). The older readers skip these lines: `mended()` needs a bare number after the role, and `land_mended()` needs the second field to be exactly `land-<n>`. So the mend's own count of one per round is unchanged, which I checked by reading both parsers.
- **Spoofing:** a reask session is never added to `runs/<agent>.sessions`. So a later `fix` or `rework` resumes the session that did the work, not the fresh one.

**Medium: the "person's yes" for a build reask is enforced only by the skill's text.**
- **Where:** `plugins/factory/skills/build/SKILL.md`. Its `allowed-tools` already grants `factory.py agent *`, so `--task reask` runs with no prompt from the harness. `start` writes nothing to record that the yes covered a reask.
- **What could happen:** a build session that misreads its instructions could start one paid fresh session per role per round mid-run, without the question that names it.
- **Why it isn't High:** the script caps it at one per role per round and refuses it under autopilot. Nothing is exposed, nothing is destroyed, and nothing gets past review. The only cost is one bounded extra paid session.
- **Possible fix, for later:** have the build WAIT's yes write a one-line approval of the round and roles, for example through `factory.py start --approved`. `agent --task reask` would then refuse when that line is missing.
- The land skill handles this correctly: `land-reask` has no allow rule, so it runs behind the harness's prompt.

**Low: a failed reask can be retried.** A reask whose session fails files no `runs/mended` line, so it can run again. The mend works the same way, and the cost is the only exposure.

**Done well:**
- The script, not the prompt, holds the bound and the autopilot refusal.
- `hand` is its own way, not a reused `ship`, so nothing points the person to a commit that doesn't exist.
- `STOPPED_RE` was changed in both copies (`factory.py` and `scripts/factory_records.py`).

**What I checked:** the diffs of `factory.py`, `landing.py`, `run_state.py`, `sdlc.py`, `factory_records.py`, the build and land skills and `AGENTS.md`; the frontmatter of both skills; the order of refusals in `cmd_agent`; the parsers of `mended()`, `reasked()`, `land_mended()` and `land_reasked()`; `RUN_STEPS` and `RUN_STOPS`. The gate record `build/round-1.gate.md` reads `GATE: PASS`.
