VERDICT: PASS

No doc says something false after this diff. The change only rewords the builder and resolver briefs and one refusal message in `factory.py`. A grep of `AGENTS.md`, `README.md`, `docs/` and `plugins/factory/README.md` for the old refusal text ("run it on its own", "exit doesn't tell") found nothing.

## Notes
- The rule that a `;` chain doesn't count as evidence, while an `&&` chain that exited 0 does, now sits in the two agent briefs and the refusal text. It was already said in the `evidence_problems()` code, and no context doc needs a pointer to it.
- Done well: the same sentence went into both briefs, and the refusal text now gives the fix.
- Docs read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`. I also read `intent.md` and the diff.
- Commands run: `git status`, `git diff` and two greps.
- I did not open `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` in full. The grep over them found no mention of the refusal text, which is what the check needed.
