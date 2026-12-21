VERDICT: PASS

I found nothing in the docs that this diff makes false.

- **`AGENTS.md`:** the factory and autopilot paragraphs now point at the factory README and the module docstrings. The README has both places they name, `## Mechanism` and `### What sdlc reads and writes of the factory's`. I confirmed the new README text covers the rules moved out. That text is the module list, the cross-module rules, and the list of what `sdlc` reads and writes of the factory's.
- **`docs/CONTRIBUTING.md`:** the six new module rows (`autopilot.py`, `run_state.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py`) match the module list the README now carries.
- **`docs/REFERENCE.md`:** the ready-wait and idle-split lists now name their fields. They agree with `READY_CAUSES` and `IDLE_CAUSES` in `scripts/metrics.py`. The text already says `wait_gate`, `wait_pool` and `wait_memory` came later, and the same holds for the idle fields.
- **`plugins/factory/README.md`:** the added record names are only additions, and I found no line in them that conflicts with the diff.

## Notes
- NIT: plugins/factory/README.md:1665: the new section keeps bare change-number tags such as `(309, 374)` and `(435)`. They were copied over from `AGENTS.md`, so they are only change numbers, not a doc issue. {docs S low}
- Done well: the cut is real, and each rule that left `AGENTS.md` now has a home that is named. The two REFERENCE lists now name the constants they follow.
- Read: the intent, the diffs of `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`, and the `READY_CAUSES`/`IDLE_CAUSES` definitions in `scripts/metrics.py`.
- Unsure: I did not read the test changes. Whether they pin the moved phrases is for the gate and the reviewers to judge, not me.
