VERDICT: PASS

No doc now says something false, and I found nothing a reader needs that no doc says.

The remaining `tr -s '[:space:]'` hits are only in tests and fixtures. They are the refused shape and its refusal text, which is what the tests need.

## Notes
- NIT: plugins/factory/README.md:~1003: the `fix` table row is dense. It now covers the red gate and the off-list checks in one cell. {docs S low}
- Done well: the advice is rewritten consistently in `templates/checks.md`, `builder.md`, `sdlc.py`'s `PHRASE_GREP_WARNING` and REFERENCE.md. The factory README documents the new files (`round-N.off-list.md`, `runs/checks-told`), the `fix` step and the `"$SDLC_BASE"` exception. The build SKILL's `fix` bullet is updated.
- I read the diff and `intent.md`. I read the docs the prompt named: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I read the factory README sections and the other changed docs through the diff. I ran only greps.
- I did not run `grep -qzE` on BSD and GNU grep, which the intent says the shapes were tried on. That belongs to the tests and the builder.
