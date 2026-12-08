VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/landing.py:585: an `inconclusive` host run (`run` exits 1 with no failed case) looks like a pass at the landing. `_run_host_cases()` records `inconclusive: true` in the run's `scope.json` and output, but the note `factory.py cases` writes doesn't say so. `_cases_part()`, `_cases_shown()` and `_cases_signals()` read only `failed`, `environment` and `skipped`, so a note like `Skill evals: ran, 1 of 2` shows no failure, and the question has no "approved as shown" clause. Read `inconclusive` from the run's `scope.json`, as `_case_failures()` reads that file. Show it under the change's cases with the run folder, add it to the `cases` signals, and include it in `land_question()`'s "failed or skipped … approved as shown" test. Add a test in `tests/test_land.py` that fails without it.
- CHANGE: [correctness] plugins/factory/skills/land/SKILL.md:102: Step 1 runs cases before the question only for a change whose `cases` has a `scope`. An unread host scope has `scope: []` plus `unread`, so the skill skips it and asks the person to approve cases whose result they haven't seen. `_land_readiness()` then demands the `cases` step after the yes. Change the condition to "has a `scope` or an `unread`" here and in the matching bullet at line 175 ("with skills' cases in scope"). Name `unread` in the `cases` fields listed around line 69.

## Notes

- NIT: docs/REFERENCE.md:108: `{out}` is called "a fresh, empty folder", but `run-cases` writes `scope.json` into it before `run` starts (R11). A host runner that treats a non-empty folder as reused would always exit 2 and be skipped, so say it holds sdlc's `scope.json` and nothing else {docs S med}
- NIT: scripts/sdlc.py:4474: a very large integer `cap_usd` (such as `10**400`) makes `math.isfinite()` raise `OverflowError`, so `preflight` would print a traceback instead of reporting the scope as unread (R8) {robustness S low}
- NIT: scripts/sdlc.py:4696: `cases_note_lists(last)` has already matched `CASES_RE` by this point, so the second match's `if said else last` branch can never run {style S low}
- NIT: skills/ship/cases.md:11: "capped at the part's `cap_usd`" doesn't fit two host cases: an `unread` part has no `cap_usd`, and a host's cap is shown but never enforced {docs S low}

**Done well:**
- The host path fails closed. A bad `scope` is `unread`, never an empty scope, and a `run` with no note is never a pass.
- `[cases]` is read from the base branch only, with tests for a change that adds it and one that rewrites it.
- The R13 exit table is tested row by row.

**What I ran:**
- I read the gate record: attempt 2 passed. Its tail doesn't show that attempt's test count; attempt 1 had 5125 passed, 30 skipped and 1 failed, and the builder has since fixed that failure.
- I ran no tests. I ran one foreground Python snippet to check how `cases_note_lists()` reads a note and what `math.isfinite()` does with a huge integer.
- My first try at that snippet hung on a stray `cat` and was moved to the background. I killed that `cat` process, and no file in the tree was edited.
