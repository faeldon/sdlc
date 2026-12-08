VERDICT: PASS

## Notes

**End to end.** On the rebased code, I ran the real `factory.py agent 001 --task spec` and the real board server in a new scratch repo. A stand-in `claude` read `/state.json` while its session was still running.

| Moment | Card under Designing |
|---|---|
| First draft running | `spec` step, current, with elapsed time; next step says to wait |
| Draft in | `spec draft`, waiting on the person; next step says to answer in the `/sdlc-factory:spec 001` session |
| `--revise R1` running | `spec` step, current again; the sessions file still holds one id |
| Revised draft in | waiting again |
| `--recheck` running | still reads `spec draft`, waiting (D1, already decided) |
| After `write-spec` and `stage design` | no spec track; next step is `plan mode, then build it` |

This matches the intent's Outcome and Approach.

**Tests.** The named board tests passed (206 passed, 54 skipped). They cover the spec step's states, the upgraded run's paused track, the board fixture and the next-step precedence pairs. My first attempt named a test that doesn't exist, so nothing ran; I reran it with the right name.

**checks.md.** The change folder has none, so there is no acceptance check to predict.

**Gate.** `build/round-2.gate.md` records a PASS for the build before this rebase. I did not run the suite.

**Scratch script.** I reused the end-to-end script, stand-in `claude` and board reader that the round 2 behaviour check left in its temporary directory, after reading all three.

**Not blocking.** D1's default says the recheck gap is stated in `_spec_progress()`'s docstring, but the docstring doesn't mention it.

## Evidence

$ sh <tmp>/tmp.yYlnBJctHv/e2e.sh <path-to-clone>/.claude/worktrees/319-designing-card-spec-step
$ uv run --group dev pytest tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_an_upgraded_runs_spec_keeps_its_paused_track tests/test_board.py::test_a_run_without_a_record_has_no_track tests/test_board.py::test_an_upgrade_pauses_the_step_track tests/test_board.py::test_the_board_fixture_shows_every_card_state tests/test_board.py::test_a_card_in_two_states_names_the_higher_ones_step -q -p no:cacheprovider
