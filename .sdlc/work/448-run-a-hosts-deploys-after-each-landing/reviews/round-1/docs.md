VERDICT: PASS

I found nothing false and nothing a reader needs that is missing. I did not run any commands; the review is a read of the diff against the docs.

- PREEXISTING: [context] docs/REFERENCE.md:978: *Needs you* is described without the deploy entries. I'm unsure it counts as stale, since REFERENCE.md:172 already covers them. Check whether the *Needs you* paragraph is meant to list every kind of entry.

## Notes
- NIT: docs/REFERENCE.md:126-130: the new `commands.land_deploy` mention breaks the list's line wrap, leaving a short line. {docs S low}
- Done well:
  - REFERENCE.md says what the key does, in one section: exit meanings, the `SDLC-OWED:` last-line rule, the record file and the `deployed` command.
  - The factory README, `AGENTS.md`, `FEATURES.md` and `skills/close/SKILL.md` each carry their own part, and the shared rules point back to REFERENCE.md.
  - The `[before build]` PERSON marker is documented in the README.
- Docs read: `AGENTS.md`, `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `plugins/factory/README.md` and `skills/close/SKILL.md`.
  - I did not read `README.md` in full; I only searched it for config keys and found none.
  - `CONTRIBUTING.md`'s *When a change lands* table needs no change, because the key is covered by the "a config key" row.
