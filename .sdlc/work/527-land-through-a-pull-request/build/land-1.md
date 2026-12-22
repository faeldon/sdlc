I resolved both conflicted files, but **one test now fails and the gate will stop on it**. The merged `plugins/factory/skills/land/SKILL.md` is 33,088 bytes, over its 33,000-byte limit (`test_the_factory_build_and_land_skills_stay_under_their_budgets`).

**Why it fails:** the file started at 32,806 bytes. This change added 110 (the `land = "pr"` refusal and `git.land`) and `main` added 172 (the acceptance check timeouts), so each side fits alone but not together. It merged without a conflict and isn't one of my two files, so I left it. Someone needs to trim at least 88 bytes of wording, or move some of it into a side file.

**`scripts/sdlc.py`** (the output of `config`)
- **From this change:** `git.land` is printed only when it isn't `local`.
- **From `main`:** the new `checks` key, and its comment naming `_limited()` and `_cases_report()`. That comment replaces this change's older one about `_cases_report()` alone.

**`skills/status/SKILL.md`**
- **`Landing` paragraph:** I kept this change's text about a change with a pull request (what it waits on, its step and URL). I also kept `main`'s text about a patch round's wait line.
- **Pick 2:** I kept `main`'s version (a stopped or waiting deploy first; never a line that says to wait for a patch round) and added this change's pull request rule.
- **Reworded rule:** this change said to keep a change that is only `waiting on review` as a "runner-up". `main` replaced runners-up with numbered steps, so it now says that step goes after every other pick's step, still as `/sdlc:close NNN`. Please check that this is the priority you meant.
- **Pick 3:** I took `main`'s version, since this change had not edited it.

Nothing from either side was dropped. I did not run the full suite or any `checks.md` section. The skill, pull request, proposal lifecycle, acceptance and board tests pass apart from the budget test, as do the `config` and `status` tests in `tests/test_sdlc.py`.

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_skills.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_acceptance.py tests/test_board.py --deselect tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
$ ! uv run --group dev pytest -q tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_sdlc.py -k "config or status"
$ uv run --group dev ruff check scripts/sdlc.py && uv run --group dev ruff format --check scripts/sdlc.py && ! grep -nE '^(<<<<<<<|=======|>>>>>>>)' scripts/sdlc.py skills/status/SKILL.md
$ for r in d8d121b7~1 d8d121b7 HEAD; do echo $r; git show $r:plugins/factory/skills/land/SKILL.md | wc -c; git show $r:tests/test_skills.py | grep -A3 "^FACTORY_BUDGETS"; done; wc -c plugins/factory/skills/land/SKILL.md; git log --format='%h %s' d8d121b7~1 -0; git merge-base d8d121b7~1 HEAD; git log --format='%h %s' d8d121b7~1..HEAD -- plugins/factory/skills/land/SKILL.md
```
