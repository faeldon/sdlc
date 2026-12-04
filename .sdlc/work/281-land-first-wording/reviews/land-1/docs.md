VERDICT: PASS

## Notes
- The diff makes `/sdlc-factory:land` the named landing and `/sdlc:ship` the by-hand fallback. This is in the root README's factory bullet, the factory README's approvals paragraph and flow diagram, build's description, decide's `ship` next step, status, and `cmd_ready`'s docstring and command help. The new wording is consistent across all of them and matches what the diff says land does.
- A grep of `README.md`, `AGENTS.md`, `docs/`, `plugins/` and `skills/` finds no "ready to ship" or "order to ship them" left. `AGENTS.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` were not changed by the diff and say nothing the diff made false.
- Done well: the new test `test_no_factory_hand_off_says_ready_to_ship` pins the wording on every touched surface, so the docs can't drift back unnoticed.
- I read `AGENTS.md`, `README.md`, the factory README's changed hunks, and every other changed file in the diff. I ran only `git diff` and `grep`. I did not open `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` in full. The grep covered them.
