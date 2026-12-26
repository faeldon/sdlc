VERDICT: PASS

The round fixes the red landing gate. `land-5.gate.md` attempt 1 had one failure, `test_a_term_in_a_pushed_file_is_a_red_landing_gate[term]`. It expected `(exit leak)` as the eject reason. Under the 581 patch rounds the train instead opened patch rounds with a no-op builder and ejected on that.

- **Updated test:** it drives the train until a patch round opens on the change, then asserts nothing was ejected. The record assertions are unchanged: `Exit: leak`, `docs/guide.md:2` named, the "code or docs" wording, no `defuse` offered, and the term quoted nowhere. A stand-in builder then removes the term, and the test asserts the change lands with nothing ejected.
- **Can it fail:** the builder's report says flipping the `if not base` check in `pushed_leaks()` made the `[term]` case fail. I did not repeat that. The `[clean]` case still covers the landing path.
- **Skill size:** the `land` `SKILL.md` is 32,999 bytes against a 33,000-byte limit. Shortening one sentence kept its meaning and fixes the size budget test.

## Notes

I ran the two test selections the gate failure rests on, each in the foreground. `tests/test_skills.py -k budgets` gave 2 passed. `tests/test_train.py -k test_a_term_in_a_pushed_file` gave 2 passed. I did not run the whole suite.

- NIT: plugins/factory/skills/land/SKILL.md: the file sits 1 byte under its budget, so the next addition breaks the budget test again {docs S low}
