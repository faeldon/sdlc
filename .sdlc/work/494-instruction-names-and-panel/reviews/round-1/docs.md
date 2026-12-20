VERDICT: PASS

The docs match the diff. I found nothing that is now false and nothing a reader needs that is missing.

- `plugins/factory/prompts/orienting.md`, the doc that carries the update format, now matches R1–R4:
  - It has no checkboxes and drops the `(counted)` marks.
  - It describes the three parts, in the names and order the person set.
  - It tells the supervisor to choose what goes in each part to fit what is being reported.
  - Where things stand has only In progress and Blocked, each a bold top-level bullet with nested items and no blank line between the groups. Its text and its example agree on this.
  - Next for you is numbered, with 2.1-style sub-steps.
  - The one line saying when the counts were read replaces the per-item marks.
  - The example is labelled "One possible rendering, not a template".
- `plugins/factory/README.md` and `docs/REFERENCE.md` now describe the new name through `.sdlc/reports/instruction-name.md`. This covers the ledger's `name` field, `instruct --set` with the name file, and the `name` key in `status --json`. They also describe the *Focus priorities* panel above the Machine strip.
- `plugins/factory/skills/build/SKILL.md` covers drafting the name and saying it back.
- README's "three parts" summary still holds, and no remaining doc points at the old checkbox or `(counted)` format.
- `AGENTS.md` and `docs/CONTRIBUTING.md` name nothing the diff changed. `AGENTS.md`'s mention of *Your instructions* is still true.

## Notes
- NIT: `plugins/factory/README.md`:~898: the orienting summary still says "your ranked instructions" for the first part. It could use the part's new name, "focus priorities". {docs S low}
- NIT: `docs/REFERENCE.md`:~2494: the ledger-row sentence for `instruct --set` is hard-wrapped short after "winning per field. `instruct". It is cosmetic only. {docs S low}
- Done well: the orienting prompt says that the example is one possible rendering. REFERENCE and the factory README both explain that a line with no name falls back to its words.
- I read the diffs of `orienting.md`, the factory README, `docs/REFERENCE.md` and the build `SKILL.md`. I grepped `AGENTS.md`, `README.md`, `docs/` and `plugins/factory` for stale mentions: `(counted)`, checkbox, the update's part names, and the old band wording. Three commands exited 75 before they ran, so I ran them again once. I did not check that the code under `scripts/` implements the name field. That belongs to other reviewers.
