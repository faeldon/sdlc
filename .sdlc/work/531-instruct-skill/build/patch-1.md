Both answers are now in the skill, each with a test, and the four test modules this patch touches pass (657). I ran no git command and left `spec.md`, `decisions.md` and `decision.md` alone.

- BUILT: D1: the hold bullet in the instruct skill's *An effect that belongs to another step* now says the build question offers a hold only when the change already waits on another (its `depends_on:`, or an overlap) and no builder has started on it. Otherwise the skill records the line and says that it stops nothing.
- BUILT: D2: for a re-rank, the skill now says which open line already holds the new rank, as it does for a new line. That other line isn't moved.

**Also changed**
- **Factory README:** *Your instructions about the queue* said without qualification that a needed hold is recorded first, so I added the same condition there.
- **`plan.md`:** it records both answers, and notes that D1 departs from the spec's Design, whose sentence stays as approved.

**Tests, each seen red against the old wording before the fix**
- **D1:** I extended `test_instruct_names_the_step_that_acts`. It failed on the old "whose question offers it" sentence.
- **D2:** I added `test_instruct_says_which_line_holds_a_rank`. It failed because the paragraph on changing a line didn't mention a rank already held.

I didn't run the full suite or rerun the acceptance check. There are no new decisions, and nothing was added to `notes.md`.

## Evidence

```
$ uv run --group dev pytest -q tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py
$ uv run --group dev ruff check tests/test_skills.py && uv run --group dev ruff format --check tests/test_skills.py
$ ! grep -rn "whose question offers it" plugins/factory docs AGENTS.md README.md
```
