VERDICT: PASS

- NIT: docs/REFERENCE.md:1927: `simplicity.subtraction` is documented here, but the "{{simplicity}}" insights and report text a few lines later may list its sub-keys. I couldn't confirm that, because the grep found only line 2045. {docs S low}
- NIT: plugins/factory/agents/spec-writer.md:22: it lists the intent's sections as "Problem, Outcome, Affected, Constraints and Open questions" and leaves out the new *Adds or removes*. The agent file is in the diff, and its brief may already mention the section elsewhere. {docs S low}

## Notes
- The docs this change touches were updated. REFERENCE.md covers the new intent section (in *Templates*) and the new `simplicity.subtraction` figures. `guide/process.md` gains the "What a change could remove instead" section. FEATURES.md has a matching entry. The retro and intent skills and the factory build skill's intent-draft list agree with the template.
- AGENTS.md, README.md and CONTRIBUTING.md don't name anything this change alters. I grepped them for `simplicity`, the intent section lists and `retro --` flags and found nothing stale.
- I read `intent.md`, the full diff of the docs, guide, skills and templates, and AGENTS.md. I grepped README.md, CONTRIBUTING.md and REFERENCE.md. I ran only greps and git commands. I didn't read the gate record or the code diffs in `retro.py` and `indicators.py`, so I haven't checked the figures' definitions in REFERENCE.md against the code.
