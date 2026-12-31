VERDICT: PASS

The docs still tell the truth after this round's rework. `landing.py` and `tests/test_land_base.py` changed, and the README, the skills' text and the docstrings already describe the behaviour as "an edit outside the folder that none of its done rounds made". Building the made set from the round's whole diff doesn't contradict that. A round's own deletion or move now counts as made, which matches the wording.

I found no stale doc, so there are no CHANGE lines.

## Notes
- NIT: plugins/factory/README.md:~114 (the line starting "with close's two ways on, nothing put back. A close that would ask about another deploy or cleanup than your yes"): the new `fixes_unknown` sentence leaves this line far past the usual wrap width, because it was added without rewrapping. {docs S low}
- Done well:
  - The README paragraph says what is named, where (`land-check` and the landing's question, `land`, the train's first step and `land --patched`), and the fix: remove the edit, or put it in through a patch round.
  - `patch-round.md`, `SKILL.md` and `pr.md` say the same thing without repeating each other.
  - The `resolve.md` prompt and its fixtures are gone, and nothing outside this change's own work folder and one "doesn't exist" test still points at them.
- Read: `AGENTS.md`, the diff of `plugins/factory/README.md`, `plugins/factory/skills/**` and `plugins/factory/scripts/patch_round.py`, and a grep for leftover `resolve.md` references. I did not re-read the rework's code or tests, since they are not docs.
