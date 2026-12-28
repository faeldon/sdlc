# Notes

> What the build of 647 left for later.

## Left for later

- [x] 619's red full check (its builder's call 73, 2026-12-27, output sent to /dev/null) was the → seed: 2026-12-28-19
  gate mirror's run 52042763539: `tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses`
  ended `held`, not `landed`, with `runs/session-start.jsonl isn't a record the script wrote`. The
  next run, nothing changed in between, passed. It is none of 647's three tests, and its cause
  wasn't looked for here: a seed of its own, a bug.
