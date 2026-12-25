VERDICT: PASS

## Notes
- The spec names no command a person would run. I ran the closest path, which is the judge's own tests. `tests/test_evidence_record.py` and `tests/test_factory_agent.py` gave 293 passed. They cover the list-item reply, the reply with no `## Evidence`, and the record with only refused calls or none. They also cover the builder's unchanged stop and the replay of behaviour replies in history. I didn't read the test bodies. I only ran them.
- `_judged()` branches on `RUNS_THE_CHANGE` after the existing checks for a missing, unvouched or unrecorded record, which still stop the reply. It never calls `cited_commands()` for the behaviour role, so no citation shape can stop it. It passes when the latest `## Run` holds a call with an exit. Otherwise it returns one problem, `RAN_NOTHING`, "its session ran no command".
- `RAN_NOTHING` is mapped to the `no-evidence` mend cause in `MEND_MARKERS`. `evidence_mend` sends a reply under `reviews/` to a new `behaviour-evidence` part of `prompts/mend.md`, which asks for no citation.
- The builder and resolver path is untouched.
- The gate record `round-1.gate.md` has a FAIL attempt 1 and a PASS attempt 2 at `Scope: round`. I didn't rerun it.
- The README's evidence paragraph and `reviewer-behaviour.md` are updated. A grep of `docs/REFERENCE.md` found no behaviour-citation wording to correct.
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.

## Evidence
I ran the two test files together with `SDLC_CPUS=2` and `-n 2`, and 293 tests passed. Beyond that I read the diff and the gate record. The gate record is `.sdlc/work/563-behaviour-evidence-by-what-ran/build/round-1.gate.md`.

$ SDLC_CPUS=2 timeout 600 uv run --group dev pytest -q -n 2 tests/test_evidence_record.py tests/test_factory_agent.py
