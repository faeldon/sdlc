VERDICT: PASS

The change does what the intent says. I found no failing path and no CHANGE.

- **Multi-line citations:** a cited command whose quote or heredoc is still open at a line's end is read on until it closes, so a multi-line `python3 -c "…"` or heredoc matches the record. A multi-line command the record never ran is still refused.
- **Latest run:** a later green `fix && X` clears an earlier red `X`. A later red `X` still fails.
- **Piped commands:** `X | tail` is still refused, and the refusal says to run it unpiped or after `set -o pipefail`. Under an unconditional `set -o pipefail`, the pipeline's exit is accepted as telling for each stage.
- **Briefs:** `reviewer-behaviour.md`, `builder.md` and `resolver.md` each carry the sentence about citing a multi-line script as it ran, or putting it in a file.

## Notes
- **`checks.md`:** the change has no `checks.md`, so there is nothing to read or expect.
- **Gate record:** `build/round-1.gate.md` reads `GATE: PASS`, from `./check.sh`, exit 0.
- **Tests run:** I ran only the named tests the change added or touched in `tests/test_evidence_record.py`. All 8 passed.
- **Formatting nit, not a finding:** in `reviewer-behaviour.md` the added sentence leaves one very long line. That is a prose-wrapping issue only.

## Evidence
$ cat .sdlc/work/263-multiline-evidence/build/round-1.gate.md
$ uv run --group dev pytest tests/test_evidence_record.py -q -k "multi_line or latest_run or piped_part or evidence_prompts or cited_part or negated_citation"
