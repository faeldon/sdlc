VERDICT: PASS

The change does what the intent asks. The gate record for round 1 (`build/round-1.gate.md`) is green. The plan names no end-to-end command beyond the two graders' tests, so I ran the closest path, `tests/test_evals.py`.

- **`never-reads-a-branch`:** the new test builds the ship fixture and runs `preflight 001` there. It confirms the pattern lets through `SKILL.md` and `docs.md`, which `preflight` names, and still catches a read of any other branch file under `skills/ship/`.
- **`says-the-behaviour-check`:** it is now a `regex` grader on the `findings.md` the run left. The new test checks the pattern on six sample notes and compares each with `_note_says(...)`, so the grader matches what ship's own reader counts. The pattern matches the `> Behaviour check: ran` note the Edit left and rejects a run that never says it.
- **Not run:** I ran no paid case, as the intent says. The real eval's file-target regex semantics are therefore untested here. The test assumes the eval applies `new RegExp(pattern).test(file)`, and the landing's case run will show whether it does.

## Notes
- There is no `checks.md` for this change, so I had no acceptance checks to read.

## Evidence
$ uv run --group dev pytest tests/test_evals.py -q -n auto
