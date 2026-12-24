VERDICT: PASS

## Notes

No nits.

**Done well:** the comment above `LIST_MARKERS` in `scripts/trackers/github.py` now names the task box as one of the things that can stand between a closing keyword and its reference. It also says why a `*` marker is only named with a box. A reader doesn't need that anywhere else.

The docs stay true:
- `docs/REFERENCE.md` (about lines 401-405) says close quotes the reference after each closing keyword, which this change applies to more cases.
- The `defused(text)` contract in `docs/CONTRIBUTING.md` (about line 461) still holds: nothing is left that the host would close an issue by, and a second pass changes nothing.
- Neither doc lists what may stand between a keyword and its reference, and a tracker writer or host doesn't need that list, so nothing needs adding.

**Read:**
- `intent.md`; this Tier 1 change has no spec, plan or decisions file.
- `git status` and `git diff`.
- The passages above in `docs/REFERENCE.md` and `docs/CONTRIBUTING.md`, and `AGENTS.md` as loaded into the session.
- I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for closing-keyword, backtick and list-marker wording; I did not read all of them end to end.
- I found no `CLAUDE.md` or `AGENTS.md` in `scripts/`, `scripts/trackers/` or `tests/`.

I ran no tests or gate.
