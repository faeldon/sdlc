The check's last grep needs "sent its record or the off-list checks" in SKILL.md. The new bullet reads "the builder is sent its record or the off-list checks", so it matches.

VERDICT: PASS

The round fixes the red gate. `plugins/factory/skills/build/SKILL.md` is now 31,696 bytes. That is under the 31,700 budget the gate attempt 1 failed on at 31,716.

The shortened `fix` bullet keeps its meaning. It still contains the phrase the last grep of `checks.md`'s "The docs name the off-list tell and no tr shape" section looks for ("sent its record or the off-list checks"), and my grep of the new text matches it. The round touched only this one line.

## Notes
- Done well: the builder cut one line and kept the phrase `checks.md` depends on, so no other file changed.
- The headroom is 4 bytes, so the next change to this skill will hit the budget again. That is how this failure arose, and the cap is meant to bind.
- I ran `wc -c` on the file and read the `checks.md` grep. I did not re-run the budget test, the gate or any `checks.md` section. The builder's report says `tests/test_skills.py` passed (709 tests) after the edit.
