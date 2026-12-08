VERDICT: PASS

## Notes

The change does what the spec says on the rebased build (`8f120367`). I ran the judge, `evidence_problems()`, on replies and records in a scratch repo with a worktree.

- **313's real round-3 behaviour reply and record** (taken from `c97a9847`) now read with no problem. This is the intent's first case.
- **The 2026-12-08-19 shape** (a green run, then a refusal, then another refusal in a later run) reads with no problem.
- **A red run followed by refusals** gives the builder `its last run exited 1` and the behaviour check no problem.
- **A command refused every time** is still a problem. It names the refusal, says to run it again in a response of its own, and its mend cause is `refused`.
- **A green run followed by a timeout** is still `its last run has no exit`.
- **A command never run**, or run only after a move elsewhere with no reset line, is still `the session never ran it`.
- **Records are not rewritten:** the replay asserts that each synthetic record's bytes are the same after judging.

**Tests:** the four test files the spec's Verification names passed (636 tests).

**Whole suite:** I didn't run `./check.sh` or `pytest -m portable` again. The result is the gate record `build/land-2.gate.md`, which passed on this build.

**checks.md:** the change folder has none, so there is no check to predict. It has no `decisions.md` either.

**Left to a person:** the spec's two observations on a later live factory run. I couldn't produce a real auto mode refusal here, so the refusal wording was replayed in a synthetic stream.

## Evidence

$ uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py -n 4
$ uv run --group dev python /tmp/beh322l2/replay.py
