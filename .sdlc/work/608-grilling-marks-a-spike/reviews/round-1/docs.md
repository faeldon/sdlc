VERDICT: PASS

The docs still tell the truth after this diff, and the diff's own doc edits cover what it adds.

- **Docs that now describe the new behaviour:**
  - `docs/REFERENCE.md` covers the `(needs a spike: …)` mark and the stop in grilling.
  - It also covers the `seed` offer and the `--without-spike` / `go on` path.
  - It says the build question names each spike's findings.
  - `plugins/factory/README.md` has the offer in the build section and the spike-skill paragraph.
- **Skill docs:** `skills/idea/SKILL.md`, `skills/idea/grill.md` and `plugins/factory/skills/build/seed.md` carry the matching instructions.
- **Docstring changes:** the comments on `SEED_NOTES` and `FILED_NOTES` now say the script reads two fixed shapes in the notes. That was the only claim the diff made false, and they were updated.
- **AGENTS.md and CONTRIBUTING.md:** neither makes a claim the diff breaks. The "writes before a WAIT" list is unaffected, because the offer writes nothing.

## Notes
- NIT: plugins/factory/README.md:63: this build-section paragraph and the spike-section addition (README.md:203) both say `--without-spike` builds without the spike. It's said twice, but each spot is where a reader would look. {docs S low}
- Done well: every doc change is a pointer to a single owner, and the notes' two-shape exception is recorded in both docstrings. The edits to `grill.md` and `SKILL.md` use the same tag wording as the REFERENCE.md edit.
- Read: AGENTS.md, README.md, CONTRIBUTING.md and REFERENCE.md (only the touched sections), the diff, and `intent.md`. I ran only `git` and `grep` and did not run the gate.
