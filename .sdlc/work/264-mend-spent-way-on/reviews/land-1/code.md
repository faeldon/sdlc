VERDICT: PASS

The change is a coherent whole after the landing rebase. I found no Critical or Required problems.

- **Correctness:** The build loop (`run_state.loop_state`) and the landing (`land_verdict`) apply R1–R4 and R8 the same way. A role with a mend left gets `mend`, a role with only its reask left gets `reask`, and once both are used the way is `hand`, or `stop` at landing, with a `/sdlc:ship NNN` line. Any other cause keeps `rerun`.
- **`agent --task reask` and `--task land-reask`:** Both are refused without `--role`, while autopilot runs, out of turn (the prompt builder checks the reading), and a second time for the same role and round.
- **Session and record handling:** The session is never added to `runs/<agent>.sessions`. The step is recorded as a `mend` and put back if the session fails. The `<role> <round> reask` line is written after a successful reply.
- **Landing rebase:** The merged conflict areas in `run_state.py` and `factory.py` keep the `edit_problems` stop and the edited-file stop, and the reask line is still recorded before that stop.
- **Train and records:** `RUN_STOPS` gains `reask`, so a train stops there and never ejects for it. `STOPPED_RE` is updated in both `factory.py` and `factory_records.py`, and `sdlc.py` handles the new ways in `FACTORY_STOP_NEEDS`, `mend_running` and `needs_of`.

## Notes
- NIT: docs/REFERENCE.md:703: the added line runs past the file's usual wrapped width, and so does line 722. Rewrap both. {style S low}
- NIT: plugins/factory/scripts/factory.py:7334: `agent` computes `rnd` via `mend_round(state, role)` for every task that isn't `review`, including `land-reask`, where the `land-<n>` label overrides it. The ternary is harder to read than it needs to be. {refactor S low}
- Done well: the reask is one shared rule with a `left`/`spent` split, and each reader skips the other kind's line (`mended()` and `reasked()`).
- The landing's resolution note says the new `stop` row in the factory README no longer says that a `stop` caused by an agent editing `decisions.md` or `spec.md` is the person's to fix. I didn't judge it; the docs reviewer reads it.
- Ran: `pytest tests/test_land.py tests/test_factory_agent.py -k "reask or mend"`, 34 passed. I read the round-2 gate record and it shows a green validate. There is no landing gate record (`land-1.gate.md`) in `build/`, so I did not confirm the gate on the rebased tree.
