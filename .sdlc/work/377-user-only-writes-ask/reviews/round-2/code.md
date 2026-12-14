VERDICT: PASS

## Notes

**Kept changes from last round, all made:**
- **Typed skills not recognised:** `active_skill()` now strips the leading `<command-message>…</command-message>` block, only at the start of the entry, before the command match. `metrics.py` is unchanged. The tests use the recorded three-tag shape in both directions. An `sdlc` skill passes its own step. `sdlc-factory:land`, another plugin's command, `/compact` and another `sdlc` skill all end the span. A tag quoted inside a reply doesn't count.
- **A path reply ending the skill:** `TEXT_COMMAND_RE` now requires `<plugin>:<skill>`. The test with `/tmp is where drafts live` covers it.
- **R5 and R6 tests, real shape:** added, as above.
- **Harness cases that couldn't fail:** the quoted command now starts the entry's text, in the tag, text and typed forms. A harness `/other:thing` after `/sdlc:intent` doesn't end the span. From reading `active_skill()`, removing `metrics._harness(entry)` would now fail these cases. I didn't repeat the builder's stubbed run.

I found no new Critical or Required finding in the reworked paths.

**Done well:** the fix is one anchored substitution in `guard.py`, so it stays separate from the reader that metrics counts with. The `typed()` helper records the real shape beside the reason it differs from `cmd()`.

**Commands run:** `uv run --group dev pytest -q tests/test_guard.py` passed (58 tests). I read `build/round-2.gate.md`, which records a PASS with `Scope: round`, and didn't run the gate.
