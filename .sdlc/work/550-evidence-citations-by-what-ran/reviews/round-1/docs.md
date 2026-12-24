I've checked the diff against the four docs and found nothing false so far; I'm writing up the verdict now.

VERDICT: PASS

## Notes

No doc I was given now says something false because of this diff, and no stale line was named.

- **REFERENCE.md, *Retrospectives*:** the text now says `copied` comes only from earlier changes and describes the new `inside` shape. Both match `evidence.py`'s docstring and the removal of `CITED_COPIED` from `MEND_MARKERS`.
- **`plugins/factory/README.md`, "Shown, not said":** the `cd` home, scratch directory and copied-reply rules are gone, and the new matching sentence agrees with the docstring. This file wasn't on my list; I read it because it sits above changed paths.
- **README.md, AGENTS.md, CONTRIBUTING.md:** none states any of the removed citation rules. AGENTS.md names `evidence.py` only as a module loaded by path.
- **Removed names:** `git grep` outside `.sdlc/work/` finds `_home_walk` only in a dated retrospective report, which is history and stays. Its other hits are unrelated test names containing `record_runs`.

**Done well:** the README no longer lists the rules and points to the docstring for them, so there are fewer places to keep in step. REFERENCE.md also tells a reader why a `copied` count can still appear.

**Read:**
- `intent.md`, `spec.md`.
- The diff of `docs/REFERENCE.md`, the factory README, the agent prompts, `mend.md`, the build skill and `factory.py`.
- `evidence.py`'s docstring.
- The matching passages of the four named docs, found by searching for evidence and citation terms rather than reading each file through.

**Commands:** `git status`, `git diff`, `git grep`, `grep` and `sed -n`. I ran no tests and no gate. I didn't read `plan.md` beyond its appearance in truncated output, or the `evidence.py` code diff, since the docstring was enough to check what the docs claim.
