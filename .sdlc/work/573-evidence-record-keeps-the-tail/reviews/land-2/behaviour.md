VERDICT: PASS

The change is prompt text only, so there is no end-to-end command to run. The closest path is the test that pins the paragraph in both prompts, and it passes.

## Notes
- There is no `checks.md` for this change, so no acceptance checks to read.
- **Spec fit:** the diff touches only `builder.md`, `resolver.md` and `CITES_GREEN` in `tests/test_evidence_record.py`, which matches the intent's Approach. No code or rule changed. The `.sdlc/work` files in the diff are the change's own records.
- **Wording against the code:**
  - "last 20 lines" matches `EVIDENCE_TAIL = 20` (`evidence.py:184`).
  - The `set -o pipefail` and "before a `;`" claims are the ones I read against `_pipefail()` in round 1. Round 2 only rebased the change, and the prompt diff is unchanged.
- **Gate:** `build/land-2.gate.md` records PASS. I did not rerun it.

## Evidence
- I ran `SDLC_CPUS=1 uv run --group dev pytest tests/test_evidence_record.py -q -n 0 -k prompts_ask`. It exited 0 with 1 passed. That test, `test_the_evidence_prompts_ask_for_citations`, checks that both prompts carry the new paragraph.
- I read `git diff 1c5648993faa8c0ca4ec1725dcb5b3cccc99ca20...HEAD -- plugins tests`. The paragraph is rewritten identically in both agent prompts, and the test pins it.
- I checked `EVIDENCE_TAIL` with grep. It is 20.
