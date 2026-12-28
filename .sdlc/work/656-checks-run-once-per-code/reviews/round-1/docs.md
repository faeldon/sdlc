VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:498-501: the parenthetical about pre-656 rows is long and sits mid-sentence. A short sub-clause or a separate sentence would read better. {docs S low}
- NIT: docs/REFERENCE.md:824: "no code edited since (an edit in the change's own folder doesn't count)" is accurate. It doesn't mention that a `check` which finds the code already passed runs nothing, exits 0 and writes no row, though the README does. The REFERENCE sentence says the first two, so this is a nit and not a CHANGE. {docs S low}

What is done well: the diff updates all three places that name the voiding rule (`builder.md`, the factory README and `docs/REFERENCE.md`), as the intent asked. A grep for the old wording ("nothing edited since", "Any edit after", "any path that differs") found no stale copies in the docs. The README keeps a note on how pre-656 rows still behave.

Read: `AGENTS.md` (loaded as project context), the diff of `docs/REFERENCE.md`, `plugins/factory/README.md` and `plugins/factory/agents/builder.md`, and `intent.md`. I did not open `README.md` or `docs/CONTRIBUTING.md`. No command in them is touched by this diff, and a grep for the old wording found nothing there. I ran only `git` and `grep`, read-only.
