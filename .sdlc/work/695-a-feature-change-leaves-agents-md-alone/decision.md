DECISION: READY

**Why**: All five round-1 reviews (code, test, docs, behaviour, security) are `VERDICT: PASS`. The gate record is green (`./check.sh --round --remote`, exit 0). `AGENTS.md` is 421 lines, down from 478. `notes.md` lists the 22 changes, and 6 of them would still edit the new file, within the limit of 7. Security parsed the 13 changed scripts before and after with docstrings removed, and their syntax trees match. No code runs differently, and every rule is still in `AGENTS.md`. Each list it dropped now sits where its pointer leads, behind a test.

**Open items**
- None. The four findings are nits: F1 is recorded, and F2, F3 and F4 are marked minor. No Critical or High finding is open, and no reviewer and builder disagree.

**Decisions to confirm**
- There is no `decisions.md` for this change, so there is no blocking decision and no open default.

**What the person should see at the landing**
- SHOWN: F1 (`tests/test_modules.py`) — `WRITES_BEFORE_A_WAIT` and `WRITES_WITH_NO_WAIT` are hand lists. A new write that carries the tag but isn't added to them passes silently, and a new write with no tag at all fails nothing. The old `AGENTS.md` list failed the gate on a new write. This is a nit, recorded for the register. The builder says each of today's writers is checked, and the build's own "prove it can fail" step bears that out.
- SHOWN: `AGENTS.md` had drifted before this change. Its skills-that-write list left out `autopilot`, and pointing at the test's own list fixes that.
- SHOWN: The `AGENTS.md` is the repo's `[docs] policy` file, so the invariants that `/sdlc:spec` and the reviews read are still there as rules. Only the second copies of lists and counts were cut.

**For the person at ship**
- Look first at the `AGENTS.md` diff, then the new tag tests in `tests/test_modules.py` (`test_each_write_before_a_wait_says_so`, `test_each_write_with_no_wait_says_so`) and the *Layout* rows added to `docs/CONTRIBUTING.md`.
- No published interface is touched.

- IMPACT: none — docs, docstrings, comments and tests only. Nobody holding the previous release receives anything different.

**Undone items**
- `notes.md` has no unticked `- [ ]` items, so there are no `- UNDONE:` lines.
