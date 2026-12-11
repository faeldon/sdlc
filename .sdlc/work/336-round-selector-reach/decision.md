DECISION: ESCALATE

**Why:** The code is built, both rounds' gates are green at round scope, and every round 2 reviewer passed it. Two open defaults are yours to decide: a real round on `evidence.py` picks far more than the bounded figure (D3), and the miss rate the intent asked to have measured is still unmeasured (D5).

**Open items**
- No CHANGE is unresolved. The four round 1 test gaps (code and test reviewers) were closed in round 2.
- The remaining findings are minor nits in `findings.md`: two docstring wordings in `.sdlc/round-tests.py` (code and docs), and no test for the `argv_strings()` fallback on a file that won't parse (test).

**Decisions to confirm**
- SETTLED: D2: D1's caps (21, 13, 24, 8, 61, 38) are the counts in `notes.md`'s "R4 on the bounded reach" row, and `test_the_selection_on_this_repo_is_bounded` leaves out only its own file, which names all six definitions as test data, and says so in its docstring.
- ESCALATED: D3: you set `evidence_problems`' cap of 21 on a count that a real round doesn't produce, since the behaviour reviewer measured 32 files (the test file itself included) because `evidence.py` has no `main()`. The code follows R4 and the Design, but R5 also says `select_names()` picks as `select()` does, so only you can accept the smaller saving or ask for a spec change.
- SETTLED: D4: the caps are your D1 answer, and the spec's Boundaries say to ask before loosening an R5 bound, so keeping them exact is what is already approved.
- ESCALATED: D5: the intent asks for the selector's misses to be "measured, not assumed", but all three corpus cases fail in `ALWAYS` files, so R6 passes however narrow the selector is. Only you can decide to land the narrower reach with that outcome unmet.

**For the person at ship**
- Start with D3 and D5. For D5, the landing's full `check` still catches a miss, at the price of an ejection and a fix.
- In `.sdlc/round-tests.py`, a sensitive path, read `_bounded()`, `argv_strings()`, `select_names()` and `_entry_known()`.
- The build departs from the spec text in places that are explained: rule (e) reads the bounded reach and R5's caps changed (your D1), and `callers()` was removed (`plan.md`).
- The caps for `cmd_ready`, `render_issue`, `folder_ignores` and `_resolve_trunk` equal today's counts, so a later change that adds a test file could turn the R5 test red at its landing.
- No published interface is touched. `round-check.sh`, `scripts/`, the factory and `.sdlc/config.toml` are unchanged by the reviewers' account.

- IMPACT: none — only this repo's own round-gate selector and its tests change, and no host runs them.

**Undone items**
- UNDONE: The R5 and R6 tests each run `select_names()` on the whole checkout (about 3–12 s a call, ten calls); a per-root cache of the parsed graph and test reads would cut that, but it must not go stale on the scratch repos that change between calls. → seed: Cache the round selector's parsed graph for the tests that run it on the whole checkout
- UNDONE: Rule (e) keeps every process-starting test on any change to a module loaded by path (`evidence.py`, `landing.py`, `closing.py`, …), since none defines `main()`: the factory's own rounds touch those most. The name graph does reach them from `factory.py`'s `main()`. → seed: Apply the round selector's entry-point rule to modules loaded by path
- UNDONE: No round gate record in the window holds a `Verdict: FAIL`, though rounds did go red; if a fixed round's record keeps only its last attempt, R6's corpus can grow only from land gates. → seed: Keep failed round gate attempts so the selector's misses can be measured
