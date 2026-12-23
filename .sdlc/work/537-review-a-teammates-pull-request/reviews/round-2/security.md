VERDICT: PASS

## Notes

**The kept change is done.** `_moved()` (`scripts/pull_review.py:539`) now refuses the post in both cases I raised:
- **Base branch changed:** it says to read the pull request again and review that.
- **Auto-merge turned on since the reading:** it says to read it again and ask again.

I called `_moved()` directly with each case, and it refused both. It returned nothing for an unchanged pull request, and nothing where auto-merge had been turned off since, which adds no risk. `test_a_pull_request_that_moved_is_refused` has the `retargeted` and `auto-merge` cases. The skill, `docs/REFERENCE.md` and the module docstring describe the new refusals.

**The nit handed to the builder is done.** `_inert()` compares names with `.casefold()`. On this machine's disk, `AGENTſ.md` opened as `AGENTS.md` before the call and no longer does after it. Names holding a zero-width joiner, a zero-width non-joiner or a byte order mark don't open as `AGENTS.md` here, so they need no renaming.

**The rest of the rework, for security**
- **Stale doc lines:** `_gather()` removes `text` from each entry, so a doc line from the pull request no longer reaches the skill's JSON or the docs reviewer's prompt. Only paths, line numbers and fixed words remain. `agents/docs.md` says such a line is named by its doc and number alone.
- **Line ranges:** `_placed()` keeps only lines the diff holds, so a very large range costs nothing. The comment's text, range included, is still covered by the key and shown in the preview.
- **Draft refusals:** the longer messages quote only the session's own draft.
- **Tracker check:** `REVIEW_NEEDS` now includes `login` and `upstream_unavailable`, so a tracker without them is refused before anything is read.
- **Remote matching:** `git@notgithub.com:o/r.git` and `git@github.com:o/r2.git` are tested as refused.
- I found no new secret, dependency, permission or outward call in the rework I read.

**What I checked and ran**
- I read `scripts/pull_review.py` and the skill in full, the diffs of `agents/`, `docs/` and `scripts/trackers/github.py`, `_context_of()`, `decisions.md`, and the builder's round 2 report. I searched `tests/test_pull_review.py` for the cases above and did not read it in full.
- The round 2 gate record says PASS, exit 0, `Scope: round`. The part I read shows no test count.
- `uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_pull_review.py`: 128 passed.
- An inline Python check of `_moved()` and `_inert()`, using temporary folders, gave the results above.
