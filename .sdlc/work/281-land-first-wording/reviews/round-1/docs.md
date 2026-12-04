VERDICT: PASS

## Notes
- NIT: README.md:171: the reflowed bullet leaves a short line, "does. Nothing an agent / does is committed. See", before the link. Re-wrapping would tidy it. {docs S low}
- Done well: the diff changes every place that handed a factory change to ship. The factory README's prose and diagram, the `ready` docstring and help text, the build, land and decide skills, the status skill and the root README now name `/sdlc-factory:land` first and `/sdlc:ship` only for a change land refuses. A new test pins this.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md and plugins/factory/README.md.
- Checked: a grep of those docs for "ready to ship" and "order to ship" found no leftovers.
- Not needed: AGENTS.md, REFERENCE.md and CONTRIBUTING.md make no claim the diff changes, and nothing it adds needs a new line in them.
