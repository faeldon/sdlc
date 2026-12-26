DECISION: READY

**Why:** All four round-1 reviews are `VERDICT: PASS`. The gate record is green (`./check.sh --round --remote`, exit 0). Each of R1–R11 has a test or a `checks.md` section that would fail without it. Nothing is open above a nit, and nothing suggests the spec was wrong. I read the reviews and files only, and ran no tests.

**Open items:**
- Code reviewer, nit: `seed_preview()`'s docstring has a short line mid-sentence that could be reflowed.
- Code reviewer, nit: `cmd_seed_start()` has a split `said = … if … else …` conditional that a plain `if`/`else` would read better.
- Docs reviewer, nit: `--without-spike` is explained in two places in `plugins/factory/README.md` (lines 63 and 203). Each is where a reader would look.

**Decisions to confirm:**
- CONFIRM: D1: The build assumed `--without-spike` stays out of the build skill's `argument-hint`, because the skill is at its byte budget. It is named in `seed.md`, the README and REFERENCE.md. This is a scope call on a skill's visible interface, so I won't settle it. The cost is only that the flag is less visible, and the person's yes at the landing is enough.

**What the person should see at the landing:**
- SHOWN: The factory script now reads two fixed shapes in the filed notes, the `(needs a spike: …)` bullet and the `## From a spike, <day>` heading. Until now it read none. — This reverses the old "script never reads the notes" contract (486 R12). The spec's *Contracts touched* names the reversal, and both comments and `NOTES_CODE` record it.
- SHOWN: The spike offer writes nothing: no seed folder and no `entry.md`. This differs from the intent's "keep the folder" suggestion, which the spec rejected. — The folder would make `spike --begin` refuse the seed.

**For the person at ship:** Look first at `spike_marks()`, `cmd_seed()` and `cmd_seed_start()` in `plugins/factory/scripts/factory.py`. Then read `plugins/factory/skills/build/seed.md` S1 and the idea skill's `grill.md`. The notes-reading contract change was approved in the spec's *Contracts touched*. The build follows it. It adds no WAIT and no new `Bash` rule.

- IMPACT: minor — someone holding the previous release can now mark a decision as needing a spike. The factory build also offers the spike, with `--without-spike` as the way past it.

- UNDONE: The build skill's `argument-hint` doesn't name `--without-spike`: the skill sits at its byte budget, so naming it there needs a cut elsewhere in `plugins/factory/skills/build/SKILL.md`. → nit: plugins/factory/skills/build/SKILL.md: name `--without-spike` in the build skill's argument-hint, with a cut elsewhere to stay in budget {docs S low}
