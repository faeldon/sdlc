VERDICT: CHANGES

- CHANGE: skills/status/SKILL.md:77: `/sdlc:status` can now print `held by seed <lead>'s draft` where a command goes, but the skill still says to recommend the command as printed and to give the exact command to run, so a held seed ranked first is offered as something to run. Say that a held line is not a command and name what to recommend instead (the lead's line, which takes the whole draft). In the same paragraph, replace "under a theme holding two or more ideas the command that takes them all" with the new rule: two or more entries, at least one an idea or bug, leaving out what a draft or an open change holds.

## Notes

**Read**
- Both screenshots, at 1280x800 and 390x844.
- `intent.md`, `decisions.md`, `build/round-1.md` and `build/round-1.gate.md`. The gate passed (`./check.sh`, exit 0); the lines I read give no test count.
- `scripts/sdlc.py`: `seed_command()`, `next_up()`, `_next_themes()` and the status printing.
- `scripts/factory_records.py` `seed_drafts()`, `scripts/board.py` `register()` and the seed views in `scripts/board.html`.
- `factory.py`'s `cmd_seed()` and `_other_folders()`.
- The related parts of `docs/REFERENCE.md` and the status and intent skills.

**States I couldn't see**
- The screenshots show the board with a seed draft card, but not the open register drawer or any terminal output from `status`. I judged the held line, a lead's group command and the theme group from the code.
- I found no visible change to the board's layout in this change.

**Smaller findings**
1. `held by seed <lead>'s draft` says why the seed can't start, but not what to do. The way forward is on the lead's line, which may be past the ten lines shown. If the lead has since left the register, only `seed <lead> --discard` clears it, and nothing on the line says so.
2. A held seed can still be the board's "Next, as status ranks it", where the words appear in code style as though they were a command (`scripts/board.html:673`).
3. A draft lead's line shows one title beside a command with several ids, and nothing says the command resumes an existing draft.
4. If a member of a draft has since been retired or taken by another change, the lead's line still names the whole group, and `seed` would refuse it. The lead alone would also be refused, so this is no worse than before.
5. `(the theme as one change)` can leave out waiting seeds, drafted seeds and nits already taken. A taken nit's row doesn't say why it was left out.

**Done well**
- The theme command leaves out what drafts and open changes already hold and puts an idea or bug first, so the group it offers is one the person can start.
- Naming the draft's whole group on the lead's line avoids a refusal the person would otherwise hit.
