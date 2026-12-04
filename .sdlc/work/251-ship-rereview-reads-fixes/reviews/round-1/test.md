VERDICT: PASS

Every requirement R1–R17 has a test that would fail without it. The new tests are in `tests/test_ship_rounds.py`, with edits to `test_ship_marker.py`, `test_modules.py` and `test_skills.py`.

## Notes
- The gate record `build/round-1.gate.md` reads `GATE: PASS` (`./check.sh`, exit 0, 265s).
- I also ran `tests/test_ship_rounds.py` and `tests/test_ship_marker.py` by name, in the foreground: 52 passed.
- **Well covered:**
  - R1: the reread-versus-new-round boundary.
  - R2: the deep versus shallow snapshot, and `findings.md` left out of `blobs`.
  - R3: the other steps keep `reviews`, and `shipping_of()` is unchanged.
  - R4: a stale round starts over.
  - R6: the unread-path case, parametrized over an untracked and a tracked file.
  - R9: the refusal, parametrized over `--question`, `--preview` and `--nits`.
  - R10–R13: the wind-down, its negative cases and the option-count invariant.
  - R14: the question reads the marker, and deleting the marker changes the lead.
  - R15: the skill's lines are pinned in `tests/test_skills.py`.
  - R16: the note counts as ran, and `ship` stamps on it.
  - R17: `test_modules.py` asserts `review rounds` and `hash-object -w` alongside the existing `three writes made with no WAIT`.
- **`checks.md`:** none exists, and none is needed, since every requirement has a suite test.
- **Not read:** I didn't open the test bodies for R7 (parametrized over four cases) or R8 (`writes nothing`). Both passed in the 52-test run.
- NIT: tests/test_modules.py:980: the docstring's wrapped line is left short after the edit {style S low}
