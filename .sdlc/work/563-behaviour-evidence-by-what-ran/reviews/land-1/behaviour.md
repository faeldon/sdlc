VERDICT: PASS

Behaviour reviews are now judged by their evidence record alone, so a reply whose `## Evidence` is written as list items no longer stops a change. The 625 tests I ran passed, including the replays of the 560 and 561 behaviour replies.

- **Judge:** `_judged()` in `evidence.py` takes a behaviour role (`RUNS_THE_CHANGE`) on the record alone. It passes when the latest run holds a call that gave an exit, whatever the exit. Otherwise it raises one problem, `RAN_NOTHING` ("its session ran no command"). The reply's `## Evidence` lines are never parsed.
- **Builder and resolver:** their path is unchanged. Their citations are still parsed and matched, and a red or exit-less run is still a problem.
- **Mend:** `evidence_mend()` sends a behaviour reply to a new `behaviour-evidence` prompt part, which asks for no citation. `RAN_NOTHING` is mapped to the `no-evidence` marker. The test runs covered the mend prompt files (`tests/prompts/mend-behaviour.txt` and the land mend and reask files).
- **Reviewer prompt:** `reviewer-behaviour.md` now asks for prose saying what was run and what it showed, with no citation syntax.
- **Replays:** the 560 and 561 round-1 replies, with their records, are in `tests/fixtures/`. `tests/test_evidence_record.py` replays them and finds no evidence problem. I did not replay the other vouched behaviour replies in history myself.

## Notes
- `checks.md` does not exist in this change folder, so there were no acceptance checks to read.
- The spec names no end-to-end command beyond the judge. I ran the closest path the change's own tests exercise: the evidence-record, factory-agent and land tests.
- I did not run the gate. Its record for this change is `build/round-1.gate.md`.

## Evidence
I ran the three test files that exercise the judge, the mend prompts and the landing path. All 625 tests passed in about 2m43s, with `SDLC_CPUS=2` and two workers. They include the replays of the 560 and 561 behaviour replies against their recorded sessions and the builder and resolver evidence tests.

$ SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_factory_agent.py tests/test_land.py

I also read the change's diff and its `intent.md` with `git diff 1f166fb4cc145ae9c628e3e24aaa2f879444143c...HEAD`. Those reads ran no change code.
