- KEPT: test: C1: tests/test_retro.py:3416: no fixture id meets two verdicts, so R5's "first verdict that holds" order is untested; add ids that are both built and dropped, and built but struck Dropped or gone from the doc
- KEPT: test: C2: tests/test_retro.py:3403: the branch for an open change at `stage: dropped` with `proposed:` has no test, since `_open_change` always writes `stage: build`
- KEPT: test: C3: tests/test_retro.py:3484: no follow-through test has `I` lines without the `## Proposed intents` heading, so R8's second condition could be removed and the tests would still pass
- KEPT: test: C4: tests/test_retro.py:3525: R9's `intents <d> of <n>` wording is never asserted, only `intents unread`
- KEPT: test: C5: tests/test_skills.py:2793: R12's test asserts the stop's condition but not "name it and stop", so deleting the stop passes
- KEPT: docs: C6: docs/REFERENCE.md:1885: "until `/sdlc:intent I1` opens it … or it is struck" says opening ends the carry, but `retro-commit` refuses a dropped `I` line until it is struck; say the line stays open until a retrospective strikes it, and align the wording in `templates/direction.md`

## Notes

- I read the spec, the plan, the diff of `scripts/retro.py`, the tests, the docs, the template and both skills, and the step 0 text of `skills/intent/SKILL.md`.
- I ran `uv run --group dev pytest -q tests/test_retro.py -k "proposed or matching_title or counts_intents or older_retrospective"`: 9 passed, 310 deselected.
- I grepped the tests for `intents ` and `I<n>` fixtures. No test asserts the `intents <d> of <n>` wording, and every follow-through fixture with `I` lines also has the heading.
- I settled C1, C2, C3 and C5 by reading the code and fixtures. I did not mutate any code to confirm that the tests still pass.
- C6: the template's "until a change opens it" wording follows the spec's R10 ("carried until it's opened or struck"). The fix should clarify what opening does without changing which forms the template asks for.
