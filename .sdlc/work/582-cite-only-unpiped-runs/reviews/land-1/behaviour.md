VERDICT: PASS

No `checks.md` exists for this change, and the spec names no end-to-end command. The closest path is the change's own test, `tests/test_evidence_record.py`. The new paragraph matches the Approach in both `builder.md` and `resolver.md`.

## Notes
- `checks.md`: absent, so there was nothing to read.
- The Approach's `./check.sh` step is the gate's job. `build/land-1.gate.md` records it as PASS (exit 0, `./check.sh --remote`). I did not rerun it.
- I did not check the outcome about fewer `part-run` mends. It can only be measured over later builds.

## Evidence
I ran `git diff 09b2505...HEAD`. The change replaces the "adds nothing / hides the exit" sentence in the `## Evidence` paragraph of both agent prompts. The new text reads: "Pipe what you like while you work, but cite a command only if its last run was unpiped and not before a `;` … Before citing one whose last run was piped, run it again unpiped and cite that run."

It keeps the record fact (exit plus the last 20 lines) and the negated-citation sentence. It drops the `pipefail` mention, as the intent recommends. The two prompts match each other.

`CITES_GREEN` and the test docstring in `tests/test_evidence_record.py` are updated to the same words.

I ran `uv run --group dev pytest -q tests/test_evidence_record.py`, piped through `tail`. It printed "118 passed". My `echo` of the exit status printed nothing, so the exit itself wasn't read. The pass count and the gate's recorded PASS show it green.
