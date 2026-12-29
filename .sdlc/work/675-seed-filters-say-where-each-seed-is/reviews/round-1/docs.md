VERDICT: PASS

The docs match the diff. I found nothing false and nothing a reader needs that is missing.

- **Board docs:** The Seeds button and drawer text in `docs/REFERENCE.md` (lines ~1773 and ~1911) now describes the three filters, `Not started`, `In progress` and `All`. It also covers the `unranked` tag, `waits on` and `held by` on a row, and the `nothing in progress` empty state. The old `Not taken`, `Ready to build` and `Needs a decision` filter names are gone from the board text.
- **JSON counts:** `next_up.not_started` and `next_up.in_progress` are documented. They exist in `scripts/sdlc.py` at about lines 13119 and 17881.
- **Printed text:** The documented `Not started: 3 · In progress: 2` line and the `<id> <title> — waits on <ids>` format both match the `print` calls in the diff. `skills/status/SKILL.md` repeats them.
- **Remaining mentions:** The other mentions of `Needs a decision` and `Ready to build` (REFERENCE.md ~1285 and ~1574, `skills/status/SKILL.md`, `skills/idea/groom.md`) refer to `status`'s ranking groups. Those groups were not changed.
- **Stale lines:** The prompt named none.
- **`startable`:** It is still in the JSON output but no longer in the docs. That is fine, since the board no longer uses it.

## Notes
- NIT: docs/REFERENCE.md:~1540: the edited paragraph now has a very long line (`and a \`Priority:\` on a nit, whose \`Cost:\` and \`Value:\` rank it), and an \`Origin: host\` line…`). Re-wrap it like the rest of the file. {docs S low}
- NIT: docs/REFERENCE.md:~1570: the new "Status's first line under `■ Next up`…" paragraph sits between the candidate list and "An entry with no `Priority:` line…". It reads as part of the ranking rules, so it would sit better after that paragraph or just before the list. {docs S low}
- Done well: each count is described once, in the board text. The status text points to it with "the same count as the board's Seeds button" instead of repeating it. The `waits on` format is documented in both REFERENCE.md and the status skill, and both match the code.
- I read `intent.md`, the diff, and the diff's changes to REFERENCE.md and `skills/status/SKILL.md`. I grepped the README, `docs/` and the skills for the old filter names. I did not read `docs/CONTRIBUTING.md` or `AGENTS.md` in full, because nothing in the diff touches what they cover.
