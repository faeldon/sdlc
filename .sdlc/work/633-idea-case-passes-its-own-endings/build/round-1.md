The `idea` case's question grader now passes both forms of the skill's filing question, and the case's prompt no longer leaves anything for the skill to grill on. The change is built and uncommitted. The tests ran offline only; whether the case actually passes is the landing's paid run, which this build didn't do.

## Slices
1. **The grader** (`evals/idea/graders/asks-the-question.md`): the pattern ends `(,| and commit)` instead of ` and commit`. So it passes the question with design notes (`…as <id>, commit it as "File <id>" and keep its notes…`) as well as the plain one, and still fails the grill offer.
2. **The prompt** (`evals/idea/prompt.md`): it now settles the two open decisions in the person's voice: "A draft carries any number of tags, given when it's saved, and the list filters by one tag at a time." The theme, the priority and the rest of the wording are unchanged.
3. **The test** (`tests/test_evals.py::test_the_idea_case_passes_both_filing_questions`): it reads Step 4's two quoted `Append this idea to …` lines from `skills/idea/SKILL.md`, fills `<id>` with `2026-12-27-22`, and requires the grader to match both. It also requires the grader not to match the grill offer (`Grill it before filing? …`). If either question is reworded, the gate fails instead of a paid run.

## Proving the test can fail (Approach, line by line)
- **Widen the pattern:** before the grader changed, the new test went red on its assertion, on the notes form of the question. It went green after the change.
- **The grill offer still fails:** I made the grader also accept `|Grill it before filing`, and the test went red on `assert not re.search(...)` at test_evals.py:215. I put the pattern back with Edit and it went green.
- **The prompt rewording:** no offline test can show whether the skill still offers a grill. That is judged by the landing's paid run of the case (the intent's constraint), so it has no broken run here.

## Tests run
- The new test plus the existing stop-case, judgment, never-grader and tool-insistence tests in `tests/test_evals.py`: 23 passed.
- ruff check and ruff format --check are clean on `tests/test_evals.py`.

## Lists your docs restate
The diff adds to or changes no count, list or enumeration. Neither `asks-the-question` nor the prompt's wording is restated in README.md or docs/ (searched with `git grep`).

No `plan.md`, and nothing left in `notes.md`.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff changes no script or skill, only one case's grader pattern and prompt, plus an offline test that pins the pattern against the skill's own wording.

## Evidence

```
$ uv run --group dev pytest tests/test_evals.py -q -k "idea_case or stop_case or judgment or never_graders or insists"
$ uv run --group dev ruff check tests/test_evals.py
$ uv run --group dev ruff format --check tests/test_evals.py
```
