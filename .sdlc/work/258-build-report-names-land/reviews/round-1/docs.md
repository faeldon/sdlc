VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:60: the diagram quotes the supervisor's report as `"ready to ship"`. The diff changes Step 4's wording to `ready to land`. Edit the quote to `"ready to land"`.
- CHANGE: [context] plugins/factory/README.md:72: it says the supervisor "says it's ready to ship", and that "ready" lists the changes "in the order to ship them". Both now describe wording the diff replaced. Edit the first to "ready to land" and the second to "the order to land them". This paragraph also ends "The supervisor never ships: you land them.", which is fine to keep.

## Notes
- NIT: plugins/factory/README.md:39: this paragraph still leads with `/sdlc:ship` as the way a factory change goes forward, with land as the "Or". The new build skill puts land first. Consider reordering. {docs S low}
- NIT: plugins/factory/README.md:752: "the changes ready to ship and their order (`ready`)" is a description of the `ready` command, not a quote of the report. It is optional to change. {docs S low}
- NIT: plugins/factory/skills/build/SKILL.md:67: the edited line is now longer than the roughly 100-column wrap of its neighbours. {docs S low}
- Done well: the three SKILL.md edits agree with each other, and the test pins the order of the land and ship names in the overview and Step 4.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md. I did not read the full text of the first three, only grepped REFERENCE.md and CONTRIBUTING.md for ship and land mentions and found nothing that conflicts. I also read `intent.md`, the diff, and plugins/factory/README.md, which the prompt didn't list. I ran no commands beyond git and grep.
