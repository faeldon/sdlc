VERDICT: PASS

The rework fixed the kept change with words alone. It didn't make a round refuse or ask first when it opens with such a file. The kept change offered "the words, or the opening", and the builder's open DECISION covers that choice. The new test covers the failure scenario. It removes the file only after round 2 has opened, and the landing refuses again, in the same words and still naming round 1. Without the wording change, the shown way out would still lead into the loop.

## Notes
- **Kept change made.** `BEFORE_WAY` now says to remove the file "before the next patch round opens". `patch-round.md`, the README and the `unmade_said()` docstring say the same.
- **Tests that pin it.**
  - `test_a_file_there_before_a_round_removed_inside_the_next_is_refused_again` pins the loop.
  - `test_following_the_words_for_a_file_there_before_a_round_lands_it` checks the new wording.
- **Gate.** `build/round-2.gate.md` shows Exit 0, `Scope: round`. I didn't run the gate.
- **Tests I ran.** `pytest tests/test_land_base.py -k "there_before_a_round or following_the_words or removed_inside_the_next"` in the foreground: 4 passed.
- **`checks.md`.** The change has none, and none was needed.
- **Reply reader.** The change adds no reader of an agent's freely written reply.
- NIT: plugins/factory/skills/build/patch-round.md:38: the edited sentence now runs past the line width, so rewrap it {style S low}
