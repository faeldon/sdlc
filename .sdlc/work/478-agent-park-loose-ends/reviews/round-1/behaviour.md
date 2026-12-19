VERDICT: PASS

The change does what the intent's Outcome says. I found no failure. I read the diff and ran the two new tests, which pass. No spec exists (Tier 1), so the intent's Approach and Outcome are the reference.

- **No snapshot after a parked step:** `build_step()` in `autopilot.py` now stops after an `agent` result whose output says `parked`, so no `snapshot` follows. This answers the intent's open question: `agent`'s JSON already says it parked.
- **A sibling reviewer leaves the park:** `cmd_agent` now passes the reviewer's role into `_agent_busy`. A reviewer's park records it on a `ROLE:` line. `drop_agent_park(folder, task, role, rnd)` returns early when a review session of the same round finds a park owned by a different role. Otherwise it removes the park as before.
- **A re-park counts on:** a sibling's session no longer deletes the park record, so `park_fields` keeps adding one to `ATTEMPTS`. The new park test shows 1 and then 2, with the original `SINCE` kept.

## Notes

- There is no `checks.md` in the change folder, so there are no acceptance checks to read.
- The gate's record is `build/round-1.gate.md`. It is green: `./check.sh --round`, `Scope: round`, exit 0. I did not rerun the gate.
- My first read-only command got exit 75 because the machine's slots were short. The commands after it ran.

## Evidence

```
$ uv run --group dev pytest tests/test_autopilot.py::test_a_parked_build_step_takes_no_snapshot tests/test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on -q -n 1
```
