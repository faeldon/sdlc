DECISION: READY

**Why**
All three jobs have moved, R1–R14 each have a test or a verification command, and round 2 is `VERDICT: PASS` from all four reviewers with a green gate. The one change kept from round 1 (the R13 check passing with no diff) was fixed and rechecked. Behaviour matched the base in the round 1 comparisons, and no code, test or doc changed after that.

**Open items**
- No CHANGE is unresolved.
- Three low-value nits are recorded as `minor` in `findings.md`:
  - code: `.sdlc/function-heat.py`'s `FILES` doesn't list the three new modules.
  - test: a docstring clause at `tests/test_windows.py:354` is wrong.
  - docs: `docs/CONTRIBUTING.md:257` names `base_ci()` without its file.

**Decisions to confirm**
None. The change has no `decisions.md`, and no default is open.

**For the person at ship**
- **What to look at first:** `scripts/sdlc.py`'s call sites and loaders, then `scripts/upstream.py`'s `host_specifics()` and `UPSTREAM_COMMON`. The code reviewer found these two to be the only moved definitions that differ (R4).
- **`main` has moved past the branch's base:** the behaviour reviewer found its newer edits in gate-slot and lock code, not in the moved blocks. Nobody has run this change on top of the newer `main`, so the landing's gate is the first to do so.
- **The two checks in `checks.md`:** both diff from `git merge-base HEAD main`. If they are run while this change is stacked behind others in a train, those changes' edits count too, and R14 or R13 could fail for that reason alone.
- **Intent and spec differ on one point:** the intent says AGENTS.md and `REFERENCE.md` point to each docstring. The spec leaves `docs/REFERENCE.md` unchanged (R14), and the build follows the spec. The docs reviewer's search found nothing there that the move makes false.
- **Published interfaces:** none changes. Commands, JSON, refusals, caches and records stay as they were.
- **One nit worth knowing:** until `function-heat.py` lists the new modules, their functions are missing from the retrospective's function hotspots.

- IMPACT: patch — the released scripts are reorganised, and someone holding the previous release does the same things with the same results.

- UNDONE: The spec's Verification pipelines could be written for BSD `sed` too. → dropped: it concerns only this change's one-off verification commands, which were run in a form that works on macOS (recorded in `notes.md`), and no later change reruns them.
