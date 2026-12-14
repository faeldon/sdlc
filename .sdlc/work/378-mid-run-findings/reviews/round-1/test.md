VERDICT: CHANGES

- CHANGE: tests/test_factory_loop.py: `test_an_open_finding_stops_nothing` passes with the finding code disabled (I replaced `raised_findings` with `lambda folder: []` and it passed), so it can't prove R7; assert after `decisions` that the ledger holds an open `finding` D1, or that `verdicts`' `findings` lists D1, at both the `review` and the `approve` readings.
- CHANGE: tests/test_machine.py: R4 has no test for the marker on a held command; `cmd_command_run()` adds it back with `**session_marker()` after `child_env()` strips it, per-command holds are the default, and no test fails if that is removed (an agent's Bash call could then run `tell`). Add a `_command_run` case with `AGENT_SESSION_ENV` set that writes the variable to a file and asserts it is `1`.

## Notes

- NIT: scripts/factory_records.py:1014: no test covers `autonomy_counts` skipping a finding; without the skip it is counted as a look, so add a finding line to the ledger in tests/test_retro.py's mark test {tests S med}
- NIT: tests/test_factory_decisions.py: `test_tell_ticks_an_open_finding_and_refuses_any_other_line` says the tick is under a person's-write row but never asserts it; check that `person_chain()` is true from the text before to the text after `tell --to D2` {tests S med}
- NIT: tests/test_factory_edits.py: no test fails if `person_chain()` drops its `change == folder.name` filter, which R3 names ("for this change") {tests S low}
- NIT: tests/test_autopilot.py: nothing covers `build_step` holding a reading whose `next` is `amend` with `AUTOPILOT_AMENDS` {tests S low}

**Covered well**
- R1–R3, R6, R8, R9, R11, R12, R14 and R19 have tests that exercise the behaviour.
- R3's cases cover an agent edit both before and after a `tell`.
- R9's `needs_of` test uses hand-built records. The reader that fills them is asserted separately in `test_board.py`.
- R5, R10, R13, R15 and R16 also have tests. R16's README table half rests on the existing step-table test.

**Checks in `checks.md`** (read, not run)
- *Docs name directions, findings and the amendment* (R17): I expect it to pass on this build and fail on a revert. It joins lines and squeezes spaces before each grep, and leaves the tree unchanged.
- *REFERENCE drops the redundant version clause* (R18): I expect the same. The diff shows the clause removed and the expected wording in place.

**The run**
- The gate record (`build/round-1.gate.md`) reads `Verdict: PASS`, `Exit: 0`, `Scope: round`, `Tree: unchanged`. Its last 80 lines show only plugin validation, so it gives no test count.
- `uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py::test_an_open_finding_stops_nothing tests/test_factory_agent.py::test_an_agent_session_is_marked_and_tell_refuses_inside_one`: 2 passed.
- I also ran `test_an_open_finding_stops_nothing` alone through `pytest.main` from `python -c`, with `raised_findings` stubbed out in memory: 1 passed. No file was edited.
