VERDICT: PASS

## Notes
I read every section of `checks.md` against the code as it stands and ran none of them. Each should pass:
- **grill.md is read only once the grilling is taken (R1):** I expect a pass. Step 1 of `SKILL.md` has "Only after a yes, read `grill.md`" and the `${CLAUDE_PLUGIN_ROOT}/skills/idea/grill.md` pointer.
- **The grilling is offered on named signs and never forced (R2):** I expect a pass. Step 1 holds the session condition, the three signs, the literal offer, the "any other answer" rule and the never-offer list. I matched the wording as the section expects it, ignoring line breaks.
- **A round settles what it can, with a recommendation each (R3):** I expect a pass. `grill.md` holds the plain-text round, the numbering rule, the bare `yes`, the number-with-answer, and the three stop cases.
- **Facts are looked up by Explore, never asked (R4):** I expect a pass. `grill.md` holds the fact-not-decision rule, one agent per fact in one message, `subagent_type: "Explore"`, the path citation, and the failure-becomes-a-decision rule.
- **A grilling's notes keep whose word each line is (R7):** I expect a pass. Step 3 has the *A grilling* row, the "under the discussion's line" sentence, the three headings, and `Recommended, not decided:`.
- **A split is recommended with why, its After lines only where one waits (R8):** I expect a pass. All six phrases are in Step 3.
- **The description says what the skill now does (R12):** I expect a pass. All five phrases are in the frontmatter description.
- **The maps and the reference say what idea now does (R13):** I expect a pass.
  - `docs/FEATURES.md` says "offered a grilling" and "`File <id>, <id>` commit".
  - `docs/PROCESS.md` says "Explore agents look facts up".
  - The `README.md` row says "offered a grilling".
  - `docs/REFERENCE.md` has the "each fact an Explore agent found is marked as looked up, with its path, and each decision still open is marked open" sentence.
- **The grilling's method is credited, its text the plugin's (R14):** I expect a pass. `NOTICE` has both credit sentences, and `grill.md` has no "pocock".

I also grepped `grill.md` for the R6 words (`Write`, `AskUserQuestion`, `work.edits`, `--from`, `inbox-commit`). It has none.

## Evidence
- **End-to-end path:** the spec's path is a skill conversation, which I can't run with no person present. The closest path its tests exercise is the `idea` tests in `tests/test_skills.py`, the notes and split-filing tests in `tests/test_bugs.py`, and the `idea-grill` stop case in `tests/test_evals.py`. I ran the `idea`, notes and after-line tests from those three files with `-n 2`: 57 passed in 1.9s. This was only the tests the findings rest on, not the suite. The suite's result is in `build/round-1.gate.md`: `./check.sh`, Attempt 1, PASS, exit 0.
- **Skill and side file:** I read the skill and its side file as built.
  - `skills/idea/SKILL.md` grants `Agent(Explore)` and the same `Bash(...)` rules as before, with no `Edit` and no plain `Agent`.
  - Step 3 drafts a split with `next-entry --count <n>`, and Step 4 asks the two several-ideas questions.
  - Step 5 writes the entries into one edit file and passes `--notes` once per entry.
  - `grill.md` has no frontmatter, no WAIT and no commit.
- **Not run:** the `evals/idea-grill` case, because it is a paid model run that the spec leaves to the person.
