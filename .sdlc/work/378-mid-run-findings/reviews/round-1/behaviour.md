VERDICT: PASS

- PREEXISTING: tests/test_machine.py:2414: `test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]` and `[host2-told2]` fail when `BASH_DEFAULT_TIMEOUT_MS` or `BASH_MAX_TIMEOUT_MS` is set in the shell running the tests, as in an agent session. The test doesn't clear them first.

## Notes

**End-to-end path.** The spec's Verification gives only the person's paid live runs as the full path, so I ran the closest one. A script drove the real `factory.py` and `sdlc.py status` against a scratch Tier 2 host repo at `stage: build`, with a hand-written builder report and a stand-in evidence record.

- **`tell --to direction`:** it appended `R1 (person, direction)`. It refused while `SDLC_FACTORY_AGENT_SESSION` was set, and refused `--to D9`.
- **Findings:** `decisions` filed a continued-line finding and a backticked one as `D2` and `D3`, and a second run added nothing (seen on the first script's run). `verdicts` listed both while naming `decide` for the blocking line. `status` showed `decide D1, read finding D2, read finding D3`.
- **Clearing a finding:** `tell --to D2` ticked that line with the words.
- **Amendment:** the `add a requirement:` answer made `verdicts` name `amend`. `amend` added `- **R3.** … (added by D1)` after `R2`'s sub-bullet, and a rerun was refused. `verdicts` then named `direct` for `R1`, with `D3` still listed and stopping nothing.
- **Records ledger:** it holds the two person's-write rows, each with `from` and `sha256`.

**checks.md, read and not run.**

- *Docs name directions, findings and the amendment:* I expect exit 0. The diffs of the factory README, `docs/REFERENCE.md` and `AGENTS.md` carry each phrase it looks for, some across line breaks, which its `tr -s` folds.
- *REFERENCE drops the redundant version clause:* I expect exit 0. The "which no finding covers" clause is gone from the diff, and the line now reads "a `claude` older than 2.1.346, or one a session's …".

**Gate.** `build/round-1.gate.md` records PASS with `Scope: round`. I didn't rerun it or the whole suite. I ran only the named tests below.

**Not run.** The person's three live checks are paid runs: a direction given during a review round, a live `- FINDING:` report, and a live amendment. Autopilot's two holds and the mid-session guard chain rest on the named tests, not on a live run.

**Already recorded.** `notes.md` says a builder could remove a direction written mid-session, restore the session's starting text, and not be stopped. It is filed there as a follow-up outside R3, and I didn't reproduce it.

## Evidence

$ bash /private/tmp/bh378/e2e2.sh

$ uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py -k "tell or finding or amend or amends or direction_told or told or persons_write or agent_session or shell_note"

$ uv run --group dev pytest -q -n 1 "tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait"
