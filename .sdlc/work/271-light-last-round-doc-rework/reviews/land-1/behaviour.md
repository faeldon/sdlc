VERDICT: PASS

The change's tests pass. The repo gate's record for this round ends green. Its first attempt failed on one unused `capsys` fixture in `test_a_light_run_with_its_docs_round_stays_within_max_runs`, and attempt 2, on the fixed build, passed. A light run whose last round keeps only docs gets the extra docs round, and the tests that pin this passed.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- The spec names no end-to-end command beyond a paid factory run. I ran the closest path its own tests exercise: `tests/test_factory_depth.py` and `tests/test_prompts.py`, 161 passed. They cover the `verdicts` flow with a docs-only kept change, the build question's wording, and the rework prompt.
- I did not run the gate; I read its record, `build/round-1.gate.md`.
- I did not run the other test files the earlier review named (`tests/test_factory_loop.py`, `tests/test_factory_docs.py`, `tests/test_skills.py`, `tests/test_modules.py`). Attempt 2 in the gate record covers the full suite.

## Evidence
$ cat .sdlc/work/271-light-last-round-doc-rework/build/round-1.gate.md
$ uv run --group dev pytest tests/test_factory_depth.py tests/test_prompts.py -q -n auto
