VERDICT: PASS

- PREEXISTING: [context] plugins/factory/README.md:821 only points to the rules (`set -o pipefail` among them), so it stays true. The pipefail allowance is dropped from the two prompts' wording but is still real in `evidence.py`. That is intended by the intent, so there's nothing to fix.

## Notes
- NIT: plugins/factory/agents/builder.md:335: "not before a `;`" is slightly terse. A reader could take it to mean "not before a semicolon in the written citation". Ask for the wording "and not followed by `;` in the same call". {docs S low}
- Done well: the change replaces the two prompt sentences with an instruction placed where citations are written. `builder.md` and `resolver.md` carry the same text. It keeps the fact about the record and the negated-citation rule.
- Read: AGENTS.md; README.md and docs/CONTRIBUTING.md only through greps; docs/REFERENCE.md (the Evidence section, around line 1895); plugins/factory/README.md (grep); the diff; `intent.md`; `evidence.py` (grep for `pipefail`).
- Searched README.md, `docs/*.md`, AGENTS.md and the factory README for "adds nothing", "piped", "unpiped", "part-run" and "| tail". Nothing else describes the old sentence.
