VERDICT: CHANGES

The three narrowings work on the paths I ran, but a comment-only script edit now skips a test that the edit breaks.

- CHANGE: .sdlc/round-tests.py:772: a comment-only edit in `plugins/factory/scripts/parking.py` (`# MEND_CAUSES is not read here`, inside `park_text`) no longer selects `tests/test_factory_agent.py`. The old selector picked it, and `test_mend_causes_decide_nothing` fails on that edit. That test reads every factory script through `FACTORY_PY.parent.glob("*.py")`. `reads_doc()` only sees a read whose path names the script, and `lists()` is applied only to text paths. This breaks the intent's "A narrower gate may only drop a test the diff cannot affect". For a changed script, also select the tests whose code lists a checkout folder holding it and reads the files, and add a test for that.

## Notes

**End-to-end path, as built:**
- **`docs/REFERENCE.md` edit:** 19 files, with none of `test_train.py`, `test_land.py`, `test_archive.py`, `test_factory_loop.py` or `test_autopilot.py`.
- **A code change to `retro.py`'s `_spec_band`** (scratch clone): 8 files, with neither `test_train.py` nor `test_land.py`.
- **A docstring-only edit to `cmd_verdicts`** (scratch clone): 23 files, or 22 without `test_round_tests.py`.
- **`tests/test_round_tests.py`:** 63 passed.

**R12's cap:** the spec says at most 20, and the build pins `PROSE_CAP = 22`, not counting `test_round_tests.py`. The builder raised this as D1 in `decisions.md`, still unticked, so I don't raise it again. The fix above may raise the count further.

**Other scans:** other tests may also scan scripts by glob. I didn't check them for every script.

**Checks:** the change folder has no `checks.md`, so there are no acceptance checks to assess.

**Suite:** the round gate record, `build/round-1.gate.md`, is PASS with `Scope: round`. I did not run the whole suite.

**Scratch work:** everything edited is in one temporary directory outside the repo: a clone holding the worktree's changes as a local commit, a copy of the old selector, and the edit scripts. The `git diff` commands below show each edit. I edited nothing in the worktree.

## Evidence

$ cd <path-to-clone> && SDLC_CHANGED=docs/REFERENCE.md SDLC_FORK=$(git merge-base main HEAD) uv run --quiet --script .sdlc/round-tests.py

$ cd <path-to-clone> && uv run --group dev pytest tests/test_round_tests.py -q

$ diff <path-to-clone>/.sdlc/round-tests.py <tmp>/tmp.KValRoD9et/c/.sdlc/round-tests.py

$ S=<tmp>/tmp.KValRoD9et; git -C $S/c hash-object .sdlc/old-round-tests.py && git -C $S/c rev-parse HEAD~1:.sdlc/round-tests.py

$ S=<tmp>/tmp.KValRoD9et; git -C $S/c checkout -q -- scripts plugins && uv run --quiet python -I $S/edits.py parking $S/c && git -C $S/c diff -- scripts plugins

$ cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=plugins/factory/scripts/parking.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py

$ cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=plugins/factory/scripts/parking.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/old-round-tests.py

$ cd <tmp>/tmp.KValRoD9et/c && uv run --group dev pytest tests/test_factory_agent.py -q -k "MEND_CAUSES or mend_cause"

$ S=<tmp>/tmp.KValRoD9et; git -C $S/c checkout -q -- scripts plugins && uv run --quiet python -I $S/edits.py verdicts $S/c && git -C $S/c diff -- scripts plugins

$ cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py

$ S=<tmp>/tmp.KValRoD9et; git -C $S/c checkout -q -- scripts plugins && uv run --quiet python -I $S/edits.py retro $S/c && git -C $S/c diff -- scripts plugins

$ cd <tmp>/tmp.KValRoD9et/c && SDLC_CHANGED=scripts/retro.py SDLC_FORK=HEAD uv run --quiet --script .sdlc/round-tests.py
