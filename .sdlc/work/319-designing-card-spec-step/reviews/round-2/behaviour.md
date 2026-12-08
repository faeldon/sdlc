VERDICT: PASS

## Notes

**End to end.** I ran the real `factory.py agent 001 --task spec` and the real board server in a scratch repo. A stand-in `claude` read `/state.json` while its session was still running.

| Moment | Card under Designing |
|---|---|
| First draft running | `spec` step, current, with elapsed time; next step says to wait |
| Draft in | `spec draft`, waiting on the person; next step says to answer in the `/sdlc-factory:spec 001` session |
| `--revise R1` running | `spec` step, current again; the sessions file still held only one id |
| Revised draft in | waiting again |
| `--recheck` running | still reads `spec draft`, waiting (the open default D1) |
| After `write-spec` and `stage design` | no spec track; next step is `plan mode, then build it` |

**Changes kept from round 1.** All are made:
- **Revision read as waiting (code and behaviour):** a revision now reads as running.
- **Upgraded run's track:** the upgraded-run test passes both while the spec-writer runs and with its draft in, and 112's pause test still passes.
- **Next step on a `spec` card:** it no longer says `/sdlc:spec`.

**Board fixture.** The fixture test passes: it finds both a running and a waiting spec card under Designing.

**checks.md.** The change folder has none, so there is no acceptance check to predict.

**Gate.** The round 2 gate record, `build/round-2.gate.md`, is a PASS. I ran only the named tests below, not the suite.

**Scratch script.** The end-to-end script and its stand-in `claude` are in my scratch directory from earlier in this round. I read them again before this rerun.

**Not blocking:**
- D1 assumes the recheck gap is stated in `_spec_progress()`'s docstring. The docstring doesn't mention it, and says the step is current while a spec-writer session runs.
- This comes from reading `spec_running()`, not from a run: a revision session that fails leaves `decisions.md` newer than the draft. The card would then read running until `AGENT_TIMEOUT` passes. Its next step does say to rerun `/sdlc-factory:spec` if the session ended.

## Evidence

$ sh <tmp>/tmp.yYlnBJctHv/e2e.sh <path-to-clone>/.claude/worktrees/319-designing-card-spec-step
$ uv run --group dev pytest tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_an_upgraded_runs_spec_keeps_its_paused_track tests/test_board.py::test_a_run_without_a_record_has_no_track tests/test_board.py::test_an_upgrade_pauses_the_step_track tests/test_board.py::test_the_board_fixture_shows_every_card_state -q -p no:cacheprovider
$ git status --short
$ ls .sdlc/work/319-designing-card-spec-step
