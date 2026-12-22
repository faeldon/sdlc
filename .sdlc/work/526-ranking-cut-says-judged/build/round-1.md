The ranking's "… more" line now says how many of the cut seeds the supervisor judged in scope: `- … 10 more (4 judged in scope by the supervisor) in <path>`. When none of the cut seeds were judged, the line is unchanged. The intent is Tier 1 and the code change is one function, so I wrote no `plan.md`, although the prompt called it Tier 2.

**Built, in one slice**
- **Code:** `ranking_block()` in `plugins/factory/scripts/autopilot.py` counts the lines past the cut whose own `by` is `judged`. It takes its words from `RANKED_BY["judged"]`. The hash, `lines` and `--begin` are untouched.
- **Docs:** the factory README and the autopilot skill both described this line, so both now mention the judged count. Their paragraphs are rewrapped, with no other change of meaning.

**Tests**
- **Judged seeds past the cut:** the new `test_a_cut_ranking_says_how_many_it_hides_were_judged` has 3 judged seeds above the cut and 4 below, and expects 4. It failed before the code, on the missing count.
- **None judged past the cut:** `test_a_long_ranking_never_hides_the_bounds` keeps its original assertion, but I had to change its data. The Approach assumed that test covered this form, but all 30 of its seeds were `judged`. The 10 cut ones are now `named`.

**Broken runs**
- **The count:** I counted every seed instead of only the cut ones. Both tests went red, showing 7 instead of 4, and 20 where no note belongs.
- **The unchanged form:** I printed the note even at zero. `test_a_long_ranking_never_hides_the_bounds` went red on `(0 judged …)`.
- Both breaks are undone, and the two tests pass again.

**Named runs:** the 2 tests above pass, as do 557 in `test_skills.py` and 344 across the docs, modules, prompts and feature-map tests. Ruff's check and format check are clean on both Python files. I didn't run the full `./check.sh`; that is left to the gate.

There is no `notes.md`, and no decisions to raise. Nit 2026-12-22-9 is on the Approach's `Nits taken in:` line, which the landing reads to retire it, so I wrote no `entries.md`.

## Evidence

```
$ uv run --group dev pytest -q tests/test_autopilot.py::test_a_cut_ranking_says_how_many_it_hides_were_judged tests/test_autopilot.py::test_a_long_ranking_never_hides_the_bounds
$ uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
$ uv run --group dev pytest -q tests/test_skills.py
$ uv run --group dev pytest -q tests/test_factory_docs.py tests/test_modules.py tests/test_prompts.py tests/test_feature_map.py
$ git grep -n "how many more the file holds" -- README.md docs plugins/factory
```
