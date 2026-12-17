VERDICT: PASS

- FINDING: The intent says the new reviewer clause is "pinned where the briefs' shared wording is pinned", but the builder pinned it only in `checks.md` and added nothing to the suite. After this landing, no suite test fails if the clause is dropped from either brief. The builder's report discloses this.

## Notes

- **`tell` tests.** This session has `SDLC_FACTORY_AGENT_SESSION=1`, the condition the nit describes. With it set, all of `tests/test_factory_edits.py`, the three `tell` tests in `test_factory_decisions.py`, the one in `test_factory_loop.py` and the refusal test `test_an_agent_session_is_marked_and_tell_refuses_inside_one` passed (22 tests).
- **Stop straight after `land`.** The new test and 422's test both pass. I didn't mutate `_train_stop()`, as this check is read-only. From reading the code and the test, deleting the `_landing_commit()` half would fail the new test, because it asserts `pre` is unset. The unpinned `pre` half is already recorded as D1, with its finding D2 answered "seen".
- **Reviewer briefs.** Both carry the clause: real replies, several shapes of each, and a refusal that says how to fix the reply in one mend.
- **`checks.md`, "The code and test reviewers ask for real-reply tests of an agent-text reader".** Not run. I expect exit 0: with whitespace squeezed, each brief contains all three fixed strings (`reader of agent-written text`, `built from real replies, several shapes of each`, `how to fix the reply in one mend`). The check only reads files, so it leaves the tree unchanged.
- **Whole suite.** Not run by me. `build/round-1.gate.md` records `./check.sh` passing on this build.

## Evidence

```
$ test "$SDLC_FACTORY_AGENT_SESSION" = 1 && uv run --group dev pytest -q -p no:randomly tests/test_factory_edits.py tests/test_factory_decisions.py::test_tell_appends_a_direction_and_removes_the_words_file tests/test_factory_decisions.py::test_tell_refuses_outside_build tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line tests/test_factory_loop.py::test_a_direction_told_during_a_review_reads_as_direct_not_stop tests/test_factory_agent.py::test_an_agent_session_is_marked_and_tell_refuses_inside_one
$ uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_stop_straight_after_land_offers_no_undo tests/test_land.py::test_a_stop_offers_no_undo_that_would_drop_a_landed_commit
```
