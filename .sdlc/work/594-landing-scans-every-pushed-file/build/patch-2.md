Both failures on the stacked landing gate were in this change, and both are fixed. The full check passes again, run without a pipe this time. I ran no git command.

- FIXED: tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
- FIXED: tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term]

## What failed and why

- **Land skill size limit:** as stacked, `sdlc-factory:land`'s `SKILL.md` was 33,019 bytes, over its 33,000-byte limit. A change below this one added text, and this change's sentence about the leak scan took it over. I shortened that sentence. It still says the landing gate fails with nothing run (`Exit: leak`) when a change folder it covers, or a file it pushes, holds a line the leak scan refuses. It names each line by file and line number and points to `factory.py defuse NNN` for lines in a folder. The skill is now 32,999 bytes.
- **The pushed-file test:** the test expected the train to put the change out at once (`(exit leak)`). Since 581 landed below, a train approved by a person or run as an auto batch instead fixes a failing change in place with patch rounds. That is the fix this change itself gives for a term in code or docs: the builder takes it out in a patch round. The test's stand-in builder changed nothing, so after two empty rounds the train put the change out for that reason instead, and the assertion no longer held. The scan itself worked as built.

## How I changed the test

The scan code is untouched; only the `[term]` case of `test_a_term_in_a_pushed_file_is_a_red_landing_gate` changed:
- **The red gate:** it now drives the train until a patch round opens on the change, with nothing put out first. The landing gate record is still checked as before: `Exit: leak`, `docs/guide.md:2` named, "the change's code or docs" stated, no `defuse` offered, and the term quoted nowhere.
- **The fix:** it then drives the train on with a stand-in builder that takes the term out, and asserts the change lands with nothing put out.
- **Docstring:** updated to say the train fixes the change in place.

**Proof it can fail:** I flipped `if not base` to `if base` in `pushed_leaks()`. The `[term]` case then failed: the train finished without opening a patch round. I put the line back, and all 7 leak tests in `test_train.py` passed.

## Evidence

```
$ uv run --group dev pytest -q tests/test_skills.py -k budgets
$ uv run --group dev pytest -q tests/test_train.py -k "test_a_pushed_file_list or test_a_term_in_a_pushed_file or leak"
$ uv run --group dev ruff check tests/test_train.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 594
```
