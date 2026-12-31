Nothing else in the docs mentions `readiness` items, so I'm finishing my review and writing the verdict now.

VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1358: the uninstall sentence ("the passage's lines among them") now wraps awkwardly, and a very long line follows the reflow. Rewrap it. {docs S low}
- NIT: docs/REFERENCE.md:1121: the "guide has it" sentence runs long and is hard to follow. Splitting it into two sentences would help. {docs S low}

Done well:
- The new REFERENCE *guide passage* paragraph matches the code. I checked the target-file order, the `/sdlc:intent` detection, the `passage` readiness item, the `docs.guide_passage = false` decline, and the setup nudge and `complete` rule.
- The `guide_passage = true` config key is listed in the REFERENCE config block, and the setup-nudge sentences are updated to match.
- The uninstall text matches `cmd_uninstall`, which now also lists lines of the passage.
- The README bullet, the FEATURES entry and the `skills/setup/drafts.md` and uninstall `SKILL.md` edits all agree with each other.
- The `AGENTS.md` section is the passage as it renders for this repo.

What I read: `intent.md`, the full diff, `AGENTS.md`, `README.md`, `docs/REFERENCE.md` and `docs/CONTRIBUTING.md`. I grepped `docs/CONTRIBUTING.md` for readiness and landing-question mentions and found nothing the diff made false. I did not run any commands.

Unsure: I didn't read `spec.md` or `plan.md`. If the spec asks for something in CONTRIBUTING.md, such as a `Layout` row, this review missed it.
