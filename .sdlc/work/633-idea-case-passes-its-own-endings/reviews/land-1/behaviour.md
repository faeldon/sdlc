VERDICT: PASS

The change widens the `idea` case's question grader to accept both of Step 4's filing questions. It also settles the two open decisions in the case's prompt. The case's own paid run is the landing's, so I didn't do it.

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The spec names no end-to-end command beyond `factory.py cases`, which is a paid run. I ran the closest path the change's own tests exercise.
- I didn't run the case itself.

## Evidence
- **Gate:** `build/round-1.gate.md` records `GATE: PASS` for attempt 1 (round scope, exit 0). I didn't run the gate again.
- **Tests:** I ran `pytest tests/test_evals.py -k idea` with `SDLC_CPUS=1`. All 7 tests passed, including the new `test_the_idea_case_passes_both_filing_questions`.
- **Grader and skill:**
  - The new grader pattern is `…as \d{4}-\d{2}-\d{2}-\d+(,| and commit)`.
  - `skills/idea/SKILL.md` has the two Step 4 questions at lines 203 and 207. Line 203 reads "…as <id> and commit it…" and line 207 reads "…as <id>, commit it…". The pattern matches both.
  - The grill offer, "Grill it before filing?", doesn't match the pattern. So the case still fails a run that stops at the grill offer.
- **Prompt:** the edited prompt now says a draft carries any number of tags, given when it's saved, and that the list filters by one tag at a time. That settles the two decisions that led the skill to offer the grill. The theme and priority are kept.
- **Scope:** the diff touches only the grader, the prompt, the test and the change's own folder. `skills/idea/` is untouched.
