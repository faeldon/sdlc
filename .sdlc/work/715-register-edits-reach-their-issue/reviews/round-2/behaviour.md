VERDICT: PASS

Last round's kept change is made. `docs/REFERENCE.md` now reads "…rewritten too, except on an issue someone filed or one a change has taken, whose words are theirs." That is the wording the change asked for, and it matches what `_Run.retitle()` does. Nothing else is kept or open.

## Notes
- There is no `checks.md` in the change folder, so there is no acceptance check to read.
- The spec names no end-to-end command, so I ran the closest path, the change's own register tests. I ran no gate or full suite.

## Evidence
- I read `docs/REFERENCE.md` lines 1500–1516 and found the reworded sentence there.
- The round-2 gate record `build/round-2.gate.md` says `GATE: PASS`. It ran `./check.sh --round --remote` with `Scope: round`.
- I ran `uv run --group dev pytest tests/test_register_github.py -q -n 2` with `SDLC_CPUS=2`. All 95 tests passed in 30s.
