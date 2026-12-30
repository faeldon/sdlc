DECISION: READY

**Why:** The change is a pure move of the pull request and direct landing code into `scripts/land_change.py`. The builder's proof script found 0 faults across 100 moved names, and every round-1 reviewer returned `VERDICT: PASS`. Each guard the builder planted a fault in turned red, and the full gate passed. The builder also showed the new code finishing a landing the old code had started. Two minor findings are recorded as minor in `findings.md`. The one open item is a pre-existing gap in a test regex, which is no reason to hold the change.

**Open items:**
- None open. All five reviewers passed. The unticked `notes.md` items are dispositioned below.

**Decisions to confirm:**
- There is no `decisions.md` in the folder, so no blocking decision or default is open.

- SHOWN: `closing.py` went from 4,769 to 2,878 lines, and `[review] sensitive` now names `land_change.py`. It is worth seeing that the sensitive-path review will run on the new file.
- SHOWN: `REMADE` stays in `closing.py` and `_step_register()` moved. The 100 names moved, not the seed's 99, and the intent says the calls decide.
- SHOWN: the pre-change-to-post-change landing was checked only by a temporary scratch test (since deleted) that ran the base commit's scripts. It is recorded in the builder's evidence, not kept in the suite.

**For the person at ship:** Look first at `scripts/land_change.py`'s header and docstring, `cmd_close()`'s single call into `sdlc.land_change._close_pr()`, and `sdlc.py`'s `_load_land_change()`. Both git pushes (`_push_direct()` and `_propose()`) now sit in the new file, reaching the shared push code as `sdlc.closing.<name>`. The contracts section of the intent covers this and the person approved it there. No other published interface changed.

- IMPACT: none — a pure code move; commands, reports and state files are unchanged for a host.

- UNDONE: The push guard's `GIT_PUSH` (`tests/test_skills.py`) reads a push only where git's first argument is a bare name: `sdlc._git(c.main, "push", …)` slips past it, since `\w+,` stops at the dot. Every push today is written `_git(home, …)`, so nothing escapes now, but a push written the other way in any core file would pass the gate. Found while planting a push in `land_change.py` for this change; left alone because the change is a pure move. → dropped: the same gap is the pre-existing item below, which carries the fix.
- UNDONE: pre-existing: tests/test_skills.py:896: `GIT_PUSH` only catches a push whose first argument to `_git` is a bare name (`\w+,`). A push written as `sdlc._git(c.main, "push", …)` or `_git(self.root, "push", …)` would get past the "only the named steps push" guard without a word. No current push is written that way, so nothing gets through today. The fix is to widen the first argument to `[\w.]+,` (or match any argument up to a top-level comma) and add a planted case written with an attribute argument. The builder found and noted this in `notes.md`. It is not this change's code. → nit: tests/test_skills.py: widen GIT_PUSH to catch a push whose first `_git` argument is an attribute, with a planted case {tests S low}
