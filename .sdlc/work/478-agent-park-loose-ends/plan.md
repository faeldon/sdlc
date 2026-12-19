---
id: 478
slug: agent-park-loose-ends
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 478 — An agent park survives its siblings, and a parked step writes no snapshot · plan

> The builder's plan for a Tier 1 change whose Approach reaches past a couple of files: what
> changes, in what order, what proves each outcome, and what a revert wouldn't undo.

## Files to change

- `plugins/factory/scripts/autopilot.py`: `build_step()`'s run of a step's commands stops after
  an `agent` call whose output says `parked` (`_agent_busy()` already prints it, so the intent's
  open question answers itself: the JSON says so), so no `snapshot` follows it.
- `plugins/factory/scripts/parking.py`: `_agent_busy()` takes the session's task and role and, for
  a `review`, writes the role on a `ROLE:` line after `ROUND:` (`park_text()` writes it only when
  the fields carry one); `drop_agent_park()` takes the starting session's task, role and round
  and leaves an agent park naming another reviewer of the same round when the session is a
  `review`. `read_park()` is unchanged (it ignores the line), so core's pinned copy in
  `scripts/factory_records.py` and the board need nothing; `drop_agent_park()` reads `ROLE:` with
  `factory.ROLE_RE`, the `mend` record's regex, which already matches the line. Docstring updated.
- `plugins/factory/scripts/factory.py`: `agent` passes its task and role to `_agent_busy()` and
  its task, role and round to `drop_agent_park()`.
- `tests/test_factory_park.py`: the sibling-reviewer and re-park tests.
- `tests/test_autopilot.py`: the parked-build-step test.

Reused: `park_fields()` already counts a re-park of the same step and round (`attempts + 1`);
the reset came only from a sibling's removal, so fixing the removal fixes the count.

## Work order

1. Autopilot: test `build_step()` with a stand-in `run_step` whose `agent` prints `parked`, red
   (a `snapshot` runs), then stop after a parked `agent`.
2. The park's role: test two reviewers of one round, one parked by outside pressure and the
   other starting its session, red (the park is gone), then `ROLE:` on a review park and the
   narrower `drop_agent_park()`. The same test re-parks the first reviewer and asserts
   `ATTEMPTS: 2`; the parked reviewer's own session then removes it.

## Tests

- Outcome 1 (no snapshot after a park): `test_autopilot.py::test_a_parked_build_step_takes_no_snapshot`.
- Outcomes 2 and 3 (a sibling leaves the park; a re-park counts on; its own session removes it):
  `test_factory_park.py::test_a_sibling_reviewer_leaves_the_park_and_it_counts_on`.
- The existing park tests (`test_agent_removes_its_own_park_as_a_session_starts`,
  `test_agent_never_removes_a_gate_park`, the readers' pins in `tests/test_modules.py`) keep the
  rest as it was.

## Rollback

`git revert` undoes it all. A `runs/parked.md` written with a `ROLE:` line meanwhile reads the same
to the reverted code, which ignores the line.
