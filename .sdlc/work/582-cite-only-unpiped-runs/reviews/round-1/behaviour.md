VERDICT: PASS

The change does what the intent's Approach says. I found no CHANGE, DECISION or PREEXISTING item.

## Notes
- There is no `checks.md` for this change, so I had nothing to read or run there.
- There is no spec. This is Tier 1, so I used the intent's Approach as the spec.
- The intent names no command a person would run, so I ran the check its own tests exercise.
- The open question about mentioning `set -o pipefail` is answered as recommended: the new paragraph leaves it out.
- The gate record `build/round-1.gate.md` says PASS: `./check.sh --round --remote`, scope round, exit 0. I did not run the gate again.

## Evidence
I compared the diff against the base branch. The `## Evidence` paragraph in `builder.md` and `resolver.md` now says:
- the record keeps each command's exit and the last 20 lines of its output;
- "Pipe what you like while you work, but cite a command only if its last run was unpiped and not before a `;`";
- "Before citing one whose last run was piped, run it again unpiped and cite that run";
- the negated-citation sentence stays.

The two agent files carry identical wording. `CITES_GREEN` and the test docstring in `tests/test_evidence_record.py` match the new paragraph. The `EVIDENCE_TAIL` assertion is still there. `evidence.py` is untouched, as the Approach asks.

I ran `uv run --group dev pytest -q tests/test_evidence_record.py`. It passed (118 passed, 17s), and that includes `test_the_evidence_prompts_ask_for_citations`.

I can't check from here whether the wording cuts `part-run` mends. That shows only in later builds' `runs/mend-causes`.
