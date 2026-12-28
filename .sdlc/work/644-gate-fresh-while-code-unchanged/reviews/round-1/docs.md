VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:472-480: the new gate paragraph is long, and its last lines wrap short before "a narrower check told the round's". Re-wrapping the paragraph would read better. {docs S low}
- Done well: the README states both halves of the new rule. A passed gate stays current when only the report changes, and a red attempt's `Build:` also takes in the report, so a fix is always gated again. The `direct` row in the step table now says "when it edits a landable path", which matches the code.
- Not a stale line: `docs/REFERENCE.md:1961` describes `sdlc.py gate`'s `Build:` hash, not the factory's, so this diff doesn't change it.
- Not a stale line: `plugins/factory/README.md` lines 1002, 1013 and 1072 say "gated again" about a fix or a retry, and both are still true.
- Read: `AGENTS.md`, `docs/REFERENCE.md` (the gate sections), `plugins/factory/README.md` (the gate and step-table sections), `intent.md`, and the diff of `factory.py`, `run_state.py` and the README. I didn't read `README.md` or `docs/CONTRIBUTING.md` in full. I only grepped them for gate and `Build:` wording and found nothing affected.
