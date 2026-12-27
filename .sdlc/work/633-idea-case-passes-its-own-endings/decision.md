DECISION: READY

**Why:** The grader now matches both forms of Step 4's filing question and still fails the grill offer. The prompt settles the two open decisions. A new offline test ties the grader to `skills/idea/SKILL.md`'s own wording. Round 1 was PASS from both reviewers, with only low-value nits. The gate was green (`./check.sh --round --remote`, exit 0). The case's own pass is the landing's paid run, which this build didn't do and the intent defers.

**Open items:**
- None. Both reviewers returned PASS. Their two nits are already in `findings.md` as `minor`: F1 is the grill-offer regex that breaks if the offer gains a backtick, and F2 is a docs mention of the new test.

**Decisions to confirm:**
- None. There is no `decisions.md`, so there are no open blocking decisions or defaults.

**What the person should see at the landing:**
- SHOWN: The `idea` case's pass is not proven offline. The landing's paid run of the case is the first check that the reworded prompt reaches a filing question and not the grill offer. — The build only pinned the grader against the skill's wording.

**For the person at ship:** Look first at `evals/idea/graders/asks-the-question.md`, where the pattern now ends `(,| and commit)`. Then read the new prompt sentence in `evals/idea/prompt.md` and `tests/test_evals.py::test_the_idea_case_passes_both_filing_questions`. The change touches no published interface. It is a case grader, a case prompt and a test, and no skill or script changed.

- IMPACT: none — The change only touches this repo's own `evals/` case and its offline test, and nothing a release holder receives.

**Undone items:** `notes.md` doesn't exist and nothing is left in it, so there are no `- UNDONE:` lines.
