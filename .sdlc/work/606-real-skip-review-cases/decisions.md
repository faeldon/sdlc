# Decisions

- [x] D1 (builder round 1, finding): The remote gate fails `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses` with "held: runs/session-start.jsonl isn't a record the script wrote", while the same test passes locally. So the remote runner may turn any change's round red whatever its diff. → decided: seen at landing
