VERDICT: PASS

I read the diff and the gate record. I ran no tests myself. The gate record is green (`./check.sh --round --remote`, exit 0).

Each requirement in `intent.md` is met. There is no `spec.md`, since this is Tier 1.
- **Evidence paragraph:** `builder.md` and `resolver.md` carry identical new text. They keep the fact about the record (each command's exit and the last 20 lines). They add "pipe what you like while you work" and "cite a command only if its last run was unpiped and not before a `;`". They tell the agent to rerun a piped command unpiped and cite that run. The negated-citation sentence is unchanged.
- **Pipes stay free while it works:** the new wording says so.
- **No `pipefail` mention:** this follows the intent's recommended answer to its open question.
- **Test:** `CITES_GREEN` and its docstring now match the new paragraph. `test_the_evidence_prompts_ask_for_citations` checks it against both prompts, with whitespace normalised. The `EVIDENCE_TAIL` assertion is kept.
- **Out of scope, untouched:** the refusal words in `evidence.py`, the mend prompt and the behaviour reviewer's prose evidence.

The change adds no mechanism. The prescription is justified in the intent's "Adds or removes" section.

## Notes
- **Done well:** the instruction sits where the citations are written, and the intent gives the reason the earlier fact-only wording failed (579's builder).
- **Open question, not a nit:** whether this cuts `part-run` mends can only be known from `runs/mend-causes` over later builds. The intent already says so and names `pipefail` as the fallback.
- **Ran:** `git diff`, `git status`, and the gate record.
