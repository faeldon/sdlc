VERDICT: PASS

## Notes
- No docs go false. `AGENTS.md` and `docs/REFERENCE.md` only say that `evidence_problems()` judges the record, not the reply's `exit:` lines, and that is still true. No `Stale lines` were named.
- The change adds the rule where a reader needs it. `plugins/factory/README.md` explains the `! ` citation, and the builder and resolver agent prompts tell each agent to cite a check of absence in that form. I did not add anything to `AGENTS.md`, because its pointer to `evidence_problems()` already covers it.
- NIT: `plugins/factory/README.md`:~304: "run bare or negated" could say which run the record matches, bare or negated, but only if a reader would otherwise be unsure. {docs S low}
- Done well: the same rule appears in the README and in both agent prompts, with one example, `! git grep -n "<old name>" -- docs`, so the docs agree with each other.
- Read: `AGENTS.md`, `intent.md`, the diff of the README, `builder.md` and `resolver.md`, and a grep of the docs for the `exit:` wording. I did not read `factory.py` or the tests line by line, because the docs review didn't need them.
