Both kept changes are done. The earlier nits still hold.

VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:39: this paragraph still leads with `/sdlc:ship` as the way a factory change goes forward, with land as the "Or". The new build skill puts land first. Consider reordering. {docs S low}
- NIT: plugins/factory/README.md:752: "the changes ready to ship and their order (`ready`)" describes the `ready` command, not a quote of the report. It is optional to change. {docs S low}
- NIT: plugins/factory/skills/build/SKILL.md:67: the edited line is now longer than the roughly 100-column wrap of its neighbours. {docs S low}

Done well: the rework fixed exactly the two quoted lines, and it kept "The supervisor never ships: you land them."

Read: the diff of plugins/factory/README.md and its `ship` mentions. I did not re-read the four named docs in full, since this round's rework touched only the README.
