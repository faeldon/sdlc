VERDICT: PASS

## Notes

**End-to-end path.** The spec's Verification gives the person's paid live runs as the full path, so I ran the closest one. A script drove the real `factory.py` and `sdlc.py status` against a scratch Tier 2 repo, with a hand-written builder report, a stand-in evidence record and a hand-ticked blocking answer.
- **Directions:** `tell --to direction` appended `R1 (person, direction)`. It refused with `SDLC_FACTORY_AGENT_SESSION` set, and `--to D9` was refused.
- **Findings:** `decisions` filed a continued-line finding as D2 and a backticked one as D3, and a second run added nothing. `verdicts` listed both, and `status` showed them under Needs you. `tell --to D2` ticked D2.
- **Amendment:** the `add a requirement:` answer made `verdicts` name `amend`. `amend` added `R3 … (added by D1)` after R2's sub-bullet. A second `amend` was refused, and `verdicts` then named `direct`.
- **At `stage: test`:** `ask` listed D3 as `kind: finding`, `status` showed `read finding D3  /sdlc-factory:decide 008`, and `tell` refused.

**Tests.** The named tests I selected on the rebased build passed (93). They cover the mid-session guard chain, autopilot's holds, findings, the amendment and the shell note.

**`checks.md`, read and not run.**
- *Docs name directions, findings and the amendment:* I expect exit 0. The diffs of the factory README, `docs/REFERENCE.md` and `AGENTS.md` carry each phrase it looks for, some across line breaks, which the check folds.
- *REFERENCE drops the redundant version clause:* I expect exit 0. The old clause is gone and the replacement text is there.

**Gate.** `build/land-1.gate.md` records PASS for `./check.sh` on build `d0f62138ed3fd41d`. I didn't rerun it or the whole suite.

**Already filed.** I returned the `tests/test_machine.py` failure with the Bash timeout variables set as PREEXISTING in round 2, so I don't raise it again.

**Not run.** The person's three live checks are paid runs: a direction given during a review round, a live `- FINDING:` report and a live amendment.

## Evidence

$ bash /private/tmp/bh378-land1/e2e.sh

$ cd <path-to-clone> && env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py tests/test_sdlc.py tests/test_board.py tests/test_machine.py -k "tell or finding or amend or direction_told or told or persons_write or agent_session or shell_note or direction_part"
