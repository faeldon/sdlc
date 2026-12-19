VERDICT: PASS

The change does what the intent's Outcome says. The new tests pass. The intent has no separate spec or named end-to-end command, so I ran the park and autopilot tests that exercise the path.

## Notes
- **Autopilot snapshot:** `build_step` now stops after an `agent` result whose output has `parked`. A parked `build`, `fix` or `rework` step therefore runs no `snapshot`, and a step that ran is still snapshotted. This answers the intent's open question: `agent`'s JSON already says it parked. `test_a_parked_build_step_takes_no_snapshot` covers both cases for all three steps.
- **Sibling reviewer:** `drop_agent_park(folder, task, role, rnd)` now takes the session's step and role. A review park carries a `ROLE:` line, so a sibling reviewer's session leaves it. A re-park counts on from the record it replaces: `ATTEMPTS` goes from 1 to 2 and `SINCE` is kept. The parked reviewer's own session then removes the park. `test_a_sibling_reviewer_leaves_the_park_and_it_counts_on` covers this.
- **Gate:** `build/round-1.gate.md` and `build/land-1.gate.md` are both present. I read the round-1 record, which shows `GATE: PASS`, and I did not rerun the gate.
- **`checks.md`:** none exists for this change, so there is nothing to read or run.
- **Not run:** I did not run the whole suite, only the park and autopilot tests above.

## Evidence
```
$ uv run --group dev pytest -q -n 1 tests/test_factory_park.py tests/test_autopilot.py -k "sibling_reviewer or parked_build_step or park"
```
