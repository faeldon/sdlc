VERDICT: PASS

No doc is made false by the diff, and `docs/REFERENCE.md` already carries the one thing a reader needs from it.

## Notes
- NIT: docs/REFERENCE.md:1169: the retro sentence sits at the end of the `/sdlc:setup tune` paragraph. It would be easier to find if it said "`/sdlc:retro`" outright. {docs S low}
- Done well: the REFERENCE addition is short and says the retrospective never proposes a value itself, which matches `skills/retro/SKILL.md` (tune's own question decides). It adds no new command or key, so AGENTS.md, README.md and CONTRIBUTING.md stay true.
- Unsure: the intent says `/sdlc-factory:tune` ends its report by naming `/sdlc:setup tune`, but this diff changes no `plugins/factory` file. That is a build-scope matter for the other reviewers, not a doc falsehood. If the factory skill lands in another change, any doc line on it belongs there.
- Read: intent.md, the full diff, `AGENTS.md`, `docs/REFERENCE.md` (the tune section), and grep results on `README.md` and `docs/CONTRIBUTING.md`. I ran nothing that writes.
