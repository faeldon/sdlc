VERDICT: PASS

The new wording matches `evidence.py`. The edits are in the working tree, uncommitted, so I compared them against `HEAD` rather than the base branch.

## Notes
- The change has no `checks.md`, so there are no acceptance checks to read.
- **Spec fit:** the Approach asks for one added fact in `builder.md` and `resolver.md`, with no code change. The diff touches only those two prompts and `CITES_GREEN` in `tests/test_evidence_record.py`. No rule, check or code changed.
- **Wording against the code:**
  - "last 20 lines" matches `EVIDENCE_TAIL = 20`.
  - "`set -o pipefail` is on earlier in the same call" matches `_pipefail()`. It reads a `set … pipefail` part ahead of the piped stage, honours `+o pipefail` as turning it off, and ignores a `set` that is itself piped.
  - "before a `;` it can't be read" keeps the original claim.
- **Both prompts carry the same paragraph**, which the pinned test requires.
- **Gate:** `build/round-1.gate.md` records PASS for the full `./check.sh` (attempt 1) and for the round check `./check.sh --round --remote` (attempt 2). I did not rerun either.

## Evidence
- I ran `SDLC_CPUS=1 uv run --group dev pytest tests/test_evidence_record.py -q -n 0`. It exited 0 with 118 passed. That file includes `test_the_evidence_prompts_ask_for_citations`, which checks both prompts against the new `CITES_GREEN`.
- `git diff HEAD -- plugins tests` showed the paragraph rewritten identically in `builder.md` and `resolver.md`.
- I read `_pipefail()` at `evidence.py:843` and `EVIDENCE_TAIL` at `evidence.py:184` to check the sentence against them.
- The spec names no end-to-end command, since the change is prompt text. The closest path is the pinned prompt test above.
