VERDICT: PASS

No doc this change makes false, and no gap a reader needs filled.

## Notes
- The new `→ decided: approved @ <version>` form, the `- VERSION: D<n>: <version>` report line and the reviewer's CHANGE are documented in `plugins/factory/README.md` (the Decisions section) and in the `decide` and `build` skills. The four docs you gave me don't describe the decided line's format, so none of them has a claim this change falsified.
- The mentions of `decisions.md` in REFERENCE.md (lines 960, 1465 and 1477) are about open lines, the metrics source, and autopilot's decided-by counts. The new ` @ <version>` suffix leaves all three true.
- NIT: plugins/factory/README.md:392: the new sentence is long, and it covers recording, the builder prompt and the reviewer in one run. {docs S low}
- Done well: the README states the contract in one place, as one token in the host's own naming, and the skills point to the README's wording instead of repeating it.
- Read: AGENTS.md, REFERENCE.md (grep only), CONTRIBUTING.md (grep only), README.md (grep only), `intent.md`, and the diffs of the factory README, skills and prompts. I did not read the `factory.py` diff, since it isn't a doc.
