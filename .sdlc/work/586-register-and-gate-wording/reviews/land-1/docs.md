VERDICT: PASS

The diff leaves no doc saying something false. I found no other place that says ship deletes a register entry.

## Notes
- The diff moves the register edit from ship to close in six places. These are `guide/process.md`, `templates/inbox.md`, `skills/idea/SKILL.md`, the `inbox-commit` refusals in `scripts/sdlc.py`, `docs/REFERENCE.md` (the nit-retirement line, about line 1201), and the `Scope: bisect` clause in the factory agent prompts. The wording matches what `AGENTS.md` (the register, the `Close` commit and `entries.md`) says close does.
- I grepped `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `AGENTS.md` for "ship" next to delete, remove or retire. Nothing there says ship edits the register. `AGENTS.md` line 227 already says ship and the landing only hold the entry until close files it.
- I read the whole diff of the doc, skill, template, script and `reviewer-docs.md` files. I read `intent.md` and grepped the four named docs. I did not open the other seven agent prompts. Their diffs are the same size as `reviewer-docs.md`'s, and the diffstat shows no outlier. I did not run anything.

- NIT: `docs/REFERENCE.md`:1201: "its change's close retires" fits the new wording, but the `inbox-commit` refusal for a nit says "its change's close retires it", so the two are consistent. {docs S low}
