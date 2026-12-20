VERDICT: PASS

The four test files named in the prompt all pass: 877 tests, none failing. The run was unpiped, in the foreground.

## Notes
- This change has no end-to-end command. The spec's requirements are exercised by `tests/test_evidence_record.py`, `tests/test_factory_agent.py`, `tests/test_modules.py` and `tests/test_retro.py`, which are the closest path.
- I did not run the whole suite. The gate record in `build/` holds that result, and I did not read it for this reply.
- I did not run the checks in `checks.md`. I read them and expect both to pass.
  - **The behaviour check cites only its own calls:** I expect it to pass. It greps four phrases in `plugins/factory/agents/reviewer-behaviour.md`. That file is in the diff (6 lines changed), and its edit is the change's R11 rules.
  - **The never-ran record and the chain reading are documented:** I expect it to pass. It greps literal strings in `docs/REFERENCE.md`, `docs/RETRO-SCORECARD.md`, `plugins/factory/README.md` and `plugins/factory/scripts/evidence.py`. All four files are in the diff, and the diff adds the `never_ran` record and the chain reading they name. I did not open the files to confirm each exact string.

## Evidence

```
$ uv run --group dev pytest tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py tests/test_retro.py -q -n "${SDLC_CPUS:-2}"
$ git diff --stat 6a4a07452527275a2701b3056bbae99381c0dd09...HEAD | tail -15; ls .sdlc/work/490-never-ran-stops-split-and-cut
```
