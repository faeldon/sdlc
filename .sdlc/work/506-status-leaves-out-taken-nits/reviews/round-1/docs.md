VERDICT: PASS

No doc says anything false after this diff. The change only makes `next_up()`'s `nits` rule skip nits an open change or draft already takes. The doc text I checked that bears on it holds:

- `docs/REFERENCE.md:941` says only that a nits line's command stays `/sdlc:intent pay down the [<theme>] nits`. The diff leaves that command as it was.
- `docs/REFERENCE.md` documents `taken_by` and the `Nits taken in:` / held `Retire` claims, and that stays accurate.
- `README.md`, `AGENTS.md` and `docs/CONTRIBUTING.md` say nothing about how the nits lines are counted.

I added no doc CHANGE. The rule is a bug fix that brings the `nits` lines in line with the theme groups and the `startable` count, which already left taken nits out.

## Notes
- NIT: docs/REFERENCE.md:941: the Next up paragraph could add a half-sentence saying a nits line counts only the cost-S nits no open change or draft takes. {docs S low}
- Done well: the `# 506` comment in `next_up()` names the reason, and the test covers both a theme with all its nits taken and one with half taken. It also checks the `status --json` items.
- Read: AGENTS.md, README.md (by grep), `docs/CONTRIBUTING.md` (by grep), `docs/REFERENCE.md` (the Next up and nits section), `intent.md`, and the diff. I ran no commands beyond reads.
