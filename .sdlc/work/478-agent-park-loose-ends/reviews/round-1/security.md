VERDICT: PASS

I found no Critical or High security problem in this change. Nothing new can be exploited.

## Notes

**Trust boundaries the diff touches:**
- **`runs/parked.md`:** it is written by the factory and read back from the change folder. An agent with edit rights could also write to that folder.
- **The `--role` argument:** it now goes into the park file.
- **`agent`'s JSON output:** autopilot now reads it to decide whether to skip the snapshot.

**STRIDE, by boundary:**
- **Tampering or injection through `ROLE:`.** The role comes from the `--role` argument, which only accepts names from a fixed list (`REVIEWERS`, `builder`, `approver`, `arbiter`, `resolver`). `ROLE_RE` (`^ROLE: ([a-z-]+)\s*$`) is strict as well. So no newline or extra key line can get into `parked.md` through the role.
- **A forged park blocking its own removal.** `drop_agent_park()` reads the file without checking that it is vouched, as it did before this change. A hand-written `ROLE:` line could only stop the removal of a park that isn't vouched. `verdicts` doesn't read unvouched parks (`_read_agent_park()` reads only vouched ones), and `verdicts --record` still removes a stale park. So there is nothing to gain from forging one. The `read_park()` check that `PARKED: agent` comes first is still in place, so a gate's park is never removed.
- **Denial of service (a park that never goes away).** The narrower removal rule only keeps a park in place while another reviewer of the same round starts. The parked reviewer's own session removes it, and so does the stale-park sweep, so the constraint that a park never outlives the pressure still holds.
- **Autopilot's parse of `agent` output.** `run_step()` sets `out` to a dict or `None`, so `(out or {}).get("parked")` can't raise. The new `break` only skips a `snapshot` write and runs no new command. `AUTOPILOT_STEPS` and the pinned commands are unchanged.
- **Secrets and dependencies.** No secrets, logs, new dependencies or destructive operations are added. The only removal is still the existing `unlink(missing_ok=True)` of an agent's park, and only under conditions narrower than before.

**Medium, Low and Info:**
- Info (correctness, not security): when reviewer B parks over reviewer A's park in the same round, the `ROLE:` becomes B. Reviewer A's session then leaves the park in place, and it stays until B's session starts or it goes stale. The behaviour is safe, and the round's correctness reviewer should judge whether it is what was intended.
- NIT: plugins/factory/scripts/parking.py:328: `drop_agent_park()` reads `ROLE:` by scanning the lines itself, outside `read_park()`. If `read_park()` returned `role`, the park would be parsed in one place only {refactor S low}

**What I checked and ran:**
- I read `intent.md` and the full code diff (`git diff plugins/`) of `autopilot.py`, `factory.py` and `parking.py`.
- I read `ROLE_RE`, `park_fields()`, `read_park()`, `run_step()` and `build_step()`, and the `--role` choices on the `agent` command.
- The gate record `build/round-1.gate.md` says PASS: `./check.sh --round`, round scope, exit 0. As instructed, I didn't run the gate myself.
- There is no `decisions.md` in the change folder, so no decision was open or settled.
