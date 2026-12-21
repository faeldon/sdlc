VERDICT: PASS

## Notes
- NIT: scripts/metrics.py (the `ready_wait` split paragraph): it says "Close writes all of them or none", but `wait_handed` is left out when there is no handback row. That is the same exception `docs/REFERENCE.md` states. Rewording to "all of them but `wait_handed` when it has no handback row, or none" would match it. {docs S low}
- Done well:
  - `docs/REFERENCE.md` covers the new `wait_depends` and `wait_handed` fields, their claim order (they take only what the gate and its slot leave), the unsplit rule for older `Close` commits, and the retrospective's per-field counts.
  - The factory README names the new handback row in `runs/ready-waits.jsonl`. It also lists that row among what `sdlc` reads of the factory's files (`run_records.handbacks()`).
  - The `factory.py stage` help text now says it notes the handback time.
- Docs read: AGENTS.md, README.md, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README sections the diff touched. I grepped AGENTS.md, README.md, CONTRIBUTING.md and the other `docs/*.md` for `ready_wait`, the `wait_*` fields and `ready_split`/`READY_CAUSES`. None says anything the diff made false.
- I read the diff of `closing.py`, `metrics.py`, `retro.py` and `factory.py` against the doc claims. It matches: `depends` is 0 with no `depends_on:`, nothing for an id with no `Close` commit, and `handed` is left out with no handback mark.
- I ran no commands. Nothing was unsettled.
