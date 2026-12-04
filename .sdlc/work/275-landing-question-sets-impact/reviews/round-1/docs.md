VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1736: This describes the `Sdlc-Landed` trailer and its fields, and it now omits that the line carries `impact=<yours> proposed=<theirs>` when the person changed the impact at the landing (the diff adds `impact=` and `proposed=` before any `unreviewed=`). Add after "…`unreviewed=unknown`… never in a trailer." a sentence along these lines: "A change whose impact the person changed at the landing says so on the same line, `Sdlc-Landed: by=person impact=<part> proposed=<part|unset>`, before any `unreviewed=`; a landing without them shipped the approver's impact." `scripts/metrics.py`'s docstring already says this, but REFERENCE.md is the host-facing contract for the trailer.

## Notes
- NIT: plugins/factory/README.md:98-99: the edit left a line break in the middle of the sentence ("or the one you give, and" on its own short line), and the wrapped text is uneven. Reflow it. {docs S low}
- Done well: the factory README, the land `SKILL.md` and its description, the question text and the `metrics.py` docstring all agree on `yes, with a change`, `--impact NNN=<part>` and the `by=person` restriction. No stale `yes, with a fix` text is left in the docs I read.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md (the `impact` and `Sdlc-Landed` passages), `intent.md`, the diff, and a grep for `with a fix` across the docs. I did not read `spec.md` or `plan.md`, and I did not run `--help` on `train` to check the flag text.
