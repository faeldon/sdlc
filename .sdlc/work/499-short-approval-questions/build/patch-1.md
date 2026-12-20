I made no change to the factory's code for D1: the short build and seed questions already never mention the agents' permission mode, which is what your confirmed answer asks for. What I added is a test that keeps it that way.

**What I built:** `test_a_widening_mode_stays_in_the_details` in `tests/test_short_questions.py`. It runs with `mode` set to `bypassPermissions` and to `dontAsk`, on a Tier 2 build and on a Tier 2 seed. In each case the short question doesn't name the mode, and the details still say `agents in <mode>`.

**It can fail:** I made `run_eye()` add an `Agents in <mode>.` warning line. Both cases went red on `assert mode not in got["question"]`. I removed the line again and the test went green.

**Test runs:** `tests/test_short_questions.py` passes, 91 tests. ruff format and ruff check are clean on the two files I touched. I ran no git command and didn't change `decision.md`, `spec.md` or `decisions.md`.

- BUILT: D1: the short build and seed questions never warn of a widening `mode` (`bypassPermissions`, `dontAsk`), which stays in the details only, as spec R3 says; pinned by `test_a_widening_mode_stays_in_the_details`.

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_short_questions.py
$ uv run --group dev ruff format --check tests/test_short_questions.py plugins/factory/scripts/factory.py && uv run --group dev ruff check tests/test_short_questions.py plugins/factory/scripts/factory.py
```
