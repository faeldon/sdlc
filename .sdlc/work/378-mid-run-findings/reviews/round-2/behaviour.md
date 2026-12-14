VERDICT: PASS

- PREEXISTING: tests/test_machine.py:2425: `test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]` and `[host2-told2]` fail when `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set in the shell running the tests, as in an agent session. The test doesn't clear them first. Both pass with the two variables unset.

## Notes

**Kept changes from round 1.** The rework made all of them.
- **`land_signals()`:** the `open` signal now leaves findings out, and an unread one has its own `finding` signal and wording.
- **`escalation_lines()`:** it now skips findings.
- **Finding test:** `test_an_open_finding_stops_nothing` now asserts that `findings` lists D1 at both the `review` and `approve` readings.
- **R4 test:** `test_a_held_command_keeps_the_agent_session_marker` now covers the marker on a held command.
- **`docs/REFERENCE.md`:** the board's Needs you list now includes open findings.

**End-to-end path.** The spec's Verification gives only the person's paid live runs as the full path. I ran the closest one: a script driving the real `factory.py` and `sdlc.py status` against a scratch Tier 2 host repo at `stage: build`, with a hand-written builder report and a stand-in evidence record.
- **Directions:** `tell --to direction` appended `R1 (person, direction)`. It refused with `SDLC_FACTORY_AGENT_SESSION` set, and `--to D9` was refused.
- **Findings:** `decisions` filed a continued-line finding and a backticked one as D2 and D3. `status` showed `decide D1, read finding D2, read finding D3`, and `tell --to D2` ticked D2.
- **Amendment:** the `add a requirement:` answer made `verdicts` name `amend`. `amend` added `R3 … (added by D1)` after R2's sub-bullet, and a second `amend` was refused. `verdicts` then named `direct`, with D3 still listed and stopping nothing.
- **Landing:** the new landing wording and the escalation lines rest on the named tests, not on this script.

**`checks.md`, read and not run.**
- *Docs name directions, findings and the amendment:* I expect exit 0. The phrases it looks for are still in the README, `docs/REFERENCE.md` and `AGENTS.md`.
- *REFERENCE drops the redundant version clause:* I expect exit 0. The old clause is gone and the replacement text is there.

**Gate.** `build/round-2.gate.md` records PASS with `Scope: round`. I didn't rerun it or the whole suite.

**For the docs reviewer, not a behaviour failure.** The factory README, around line 209, lists what counts as a risk signal at the landing. From the lines my search returned, it doesn't appear to name the new unread-finding signal.

**Not run.** The person's three live checks are paid runs: a direction given during a review round, a live `- FINDING:` report and a live amendment.

## Evidence

$ bash /private/tmp/bh378/e2e2.sh

$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -n 1 tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait tests/test_machine.py::test_a_held_command_keeps_the_agent_session_marker tests/test_factory_decisions.py::test_the_landing_reads_an_unread_finding_as_no_decision tests/test_factory_decisions.py::test_an_escalation_never_lists_a_finding_as_its_reason tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line tests/test_factory_loop.py::test_an_open_finding_stops_nothing tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_retro.py::test_autonomy_counts_read_each_ledger_answer_by_its_mark

$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py -k "tell or finding or amend or direction_told or told or persons_write or agent_session or shell_note"

$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py tests/test_machine.py tests/test_retro.py -k "tell or finding or amend or direction_told or told or persons_write or agent_session or agent_session_marker or shell_note or every_signal or autonomy_counts"
