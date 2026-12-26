VERDICT: PASS

I found no CHANGE lines. The docs match the diff. I ran no commands and did not run the gate. I judged everything by reading the diff against the docs.

## Notes
- NIT: docs/REFERENCE.md:1906-1910: the `Machine:` sentence is now very long. It nests the agents' room, the small-commands clause, a pointer and the "ending with…" clause in one run. Splitting it after "every slot but the gate turn" would read better. {docs S low}
- NIT: docs/REFERENCE.md:1933 and plugins/factory/README.md:524-539: both paragraphs picked up an unwrapped long line where they were edited. {docs S low}
- Done well:
  - The change is said once, in plugins/factory/README.md *One machine budget*, which also gives the rule for when a small command may take the wide room.
  - MACHINE.md explains why in plain words: a check inside an agent waits on its own slots.
  - REFERENCE.md, FEATURES.md and the `status` and board examples point back to that section instead of repeating it.
  - The new `status` text is consistent across REFERENCE.md and MACHINE.md. It reads `agents <n> of <n>`, with `, small commands <n> of <n>` where the wide room is open.
  - The `machine_pool.py` and `sdlc.py` docstrings agree with the prose docs, down to the `round_check` and `round_remote` condition.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md (greps and the diffed sections), plus the diffs of FEATURES.md, MACHINE.md, the factory README, `sdlc.py`, `machine_pool.py` and `run_records.py`, and the change's intent.
- Not settled: I did not check the worked numbers (6 of 18 agents, 17 of 18 wide, 13-slot gate weight) against `run_records.slot_range` and `step_weight`. They are consistent with the intent's own figures. A test reading `slot_range("agent", 18)` and `slot_range("agent", 18, wide=True)` would settle it.
