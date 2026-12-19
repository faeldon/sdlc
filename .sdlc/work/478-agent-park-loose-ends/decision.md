DECISION: READY

**Why:** All three outcomes in `intent.md` are built and tested. A parked `agent` step stops before its `snapshot`, a sibling reviewer's session leaves another reviewer's park, and a re-park counts on. Every round-1 reviewer (code, test, behaviour, security and docs) returned PASS, with no open CHANGE finding. The gate record `build/round-1.gate.md` is green. I read the files only and ran no tests.

**Open items:** None.

**Decisions to confirm:** None. The change folder has no `decisions.md`, so there are no blocking or default lines.

**What the person should see at the landing**
- SHOWN: A park file holds one `ROLE:` line. If a second reviewer parks while the first's park stands, the role is overwritten. The first reviewer's later session then removes the park early, and the count restarts later. Reviewers called this harmless, since it only understates how long the change has waited. The code reviewer and the security reviewer both raised it.
- SHOWN: `drop_agent_park()` scans for `ROLE:` itself instead of using `read_park()`. The plan keeps core's pinned copy of `read_park()` untouched on purpose, so this is a deliberate trade-off.
- SHOWN: The test reviewer would like a comment in `tests/test_factory_park.py` saying why the sibling's park is simulated with `factory.parking._agent_busy` rather than a second real `agent` call.
- SHOWN: The docs reviewer noted that `plugins/factory/README.md` describes the agent park but not the reviewer's role. The module docstring in `parking.py` covers the role.

**For the person at ship:** Look first at `build_step()` in `plugins/factory/scripts/autopilot.py`, the `break` after a parked `agent`. Then look at `drop_agent_park()` and `_agent_busy()` in `plugins/factory/scripts/parking.py`. Nothing touches 475's `_gate_step()`, and a gate's park is still never removed by `agent`. The change touches no published interface, no secret and no destructive operation. The `[contract]` check came out clean.

- IMPACT: patch — an agent park is now kept across sibling reviewers and counts its attempts correctly, and autopilot no longer writes a snapshot for a round that was never built. Nobody has anything new to do.

**Undone items:** `notes.md` does not exist in this change folder, so there are no unticked `- [ ]` items to dispose of.
