VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1464: the edited `wait` line runs well past the 100-column wrap the rest of the file keeps, so re-wrap it. {docs S low}
- Done well: the docs match the diff in each place I checked.
  - REFERENCE.md has a new *The machine's share* section covering `SDLC_CPUS`, the pressure thresholds, the shared `SLOT_WAIT` clock, the `memory` park and the `no memory came free in …` exit.
  - The hand-gate paragraph gives the new refusal text and the 30-minute clock.
  - The factory README carries the same facts and points to REFERENCE.md.
  - AGENTS.md and CONTRIBUTING.md name `SDLC_CPUS` and the `real_memory` marker.
- Checked against the code, not the docs alone: `agent_env()` sets the variable, the memory park resource is `memory` held by `other processes`, and the hand-gate wording matches `cmd_gate()`.
- Docs read: AGENTS.md, CONTRIBUTING.md, REFERENCE.md, the factory README and `check.sh`. I did not read README.md in full. The diff leaves it unchanged, and it holds no gate or cores claim that the change would make false. I ran no commands beyond `git diff` and `git status`.
