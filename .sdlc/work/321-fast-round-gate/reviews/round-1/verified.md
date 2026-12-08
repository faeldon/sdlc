- KEPT: code: C1: .sdlc/round-tests.py:201: chained attributes such as `sdlc.factory_records.pipeline_counts` are dropped, so `callers({"pipeline_counts"})` returns only itself and misses `_pipeline`; count each attribute in a chain rooted at a seen name, and test it
- KEPT: code: C2: .sdlc/round-tests.py:263: the caller walk ends at the `cli_*` adapters because dispatch goes through `@command`, so a `cmd_ship` change picks neither `test_ship_rounds.py` nor `test_ship_marker.py`, which run `ship` through `main()`; select by the command's name too, and test it
- KEPT: test: C3: tests/test_round_tests.py: `FAKE_EXIT=5` stops the script at the selector, so pytest's exit 5 is never tried; fail only the pytest call and assert exit 5 with no validate run
- KEPT: test: C4: tests/test_round_tests.py: the `LIMIT` half of the changed-function test can't fail, since the earlier comment edit still marks `helper` as changed; isolate the `LIMIT` edit
- KEPT: test: C5: tests/test_round_tests.py: no case needs a second pass of the caller loop or an attribute edge across two scripts; add one
- KEPT: test: C6: tests/test_round_tests.py: `main()` is tested only on its `tests/` fallbacks; assert the sorted lines for a valid fork and changed list, and for `SDLC_CHANGED=""`
- KEPT: test: C7: tests/test_round_tests.py: `round-check.sh` is never run with an empty `SDLC_CHANGED` and a fork; assert the selector, pytest and both validates run, with no ruff and no `check.sh`
- KEPT: test: C8: tests/test_round_tests.py: the `uv_run` marker of R11e is untested; add a test file whose only marker is `uv_run`
- KEPT: test: C9: tests/test_round_tests.py: neither widening path is tested (a changed script that won't parse, and `select` raising so `main()` prints `tests/`)
- KEPT: behaviour: C10: .sdlc/round-tests.py:201: the same chained-attribute miss as C1; an `_inherit_lock` change picks neither `test_cleanup.py` nor `test_push.py`, which call `sdlc.closing.cmd_close`
- KEPT: docs: C11: docs/REFERENCE.md:273: the `SDLC_CPUS` list leaves out a build round's `round_check`, which gets it, and says nothing else does
- KEPT: docs: C12: docs/REFERENCE.md:1968: the `gate_fail` text says each build is gated by `[commands] check`; a build round runs `round_check` when it is set
- KEPT: docs: C13: plugins/factory/agents/builder.md:60 and :185: this change makes "the script's gate runs the whole suite" and "the base branch's `[commands] check`" false for a round with `round_check` set, so it isn't a pre-existing problem
- KEPT: docs: C14: plugins/factory/agents/reviewer-code.md:35 and the same paragraph in the arbiter and the other reviewers: a green round record may now be the narrower check (`Scope: round`); this change causes it, so it isn't a pre-existing problem

## Notes

- **What I ran:** I loaded `.sdlc/round-tests.py` read-only, with no bytecode written, and ran `callers()` and the test-matching rule against this checkout. I did not run the gate or any test.
- **C1 and C10:** both are confirmed. They are one defect, so one fix covers both.
  - `callers({"pipeline_counts"})` returned only `pipeline_counts`.
  - An `_inherit_lock` change reached `cmd_close` and `cli_close` but selected neither `test_cleanup.py` nor `test_push.py`.
  - I did not reproduce the 18 failures the behaviour check reported.
- **C2:** a `cmd_ship` change selected neither of the two named test files. The code does follow R11b's wording. I kept it because the intent asks for the tests that exercise what changed. Selecting by quoted command name may widen a lot for common names, so the builder should measure the pick counts and update D2's figures if they move.
- **C14:** `reviewer-behaviour.md:28` also says "The gate's record is the whole suite's result for this round". The same rework should fix that line.
