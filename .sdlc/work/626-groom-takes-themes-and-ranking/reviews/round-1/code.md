VERDICT: PASS

- NIT: skills/idea/SKILL.md (the "no theme or priority" yes line): the `…that changes nothing, as "Groom register"? (yes / edit a row / no)` text is a long single line. Wrapping it would help readers, but the text may need to stay literal for `GROOM_QUESTIONS`. {style S low}

## Notes

- I walked R1–R12 against the diff.
  - R1: `_groom_refusals()` reuses `retro.RERANK_KEYS` through a local `kept()`. A bug whose only changes are those lines passes. Its words, its tag and any other key line still refuse. Nits and entries being built are refused first, in the spec's order.
  - R2–R4: `cmd_groom()` adds `theme` and `priority` to each row. `themeless` filters on kind, theme, `taken_by` and `is_building`. `themes` counts nits too. `_groom_unranked()` reads the `decide` group from the one `next_up()` status uses, so the groom and status agree. It writes nothing.
  - R5–R6, R8–R9: `groom.md` and `SKILL.md` carry the theme column, the *Needs a decision* table with its empty priority cell, and the three-answer no-edit questions. `--themes` and the `status` rule are gone, and an unknown `--` argument is refused naming `--retire` and `--groom`.
  - R10: `THEMELESS_NUDGE`, its status line and `next_up()`'s `themeless` key are removed.
  - R7 and R12: the diff covers them in tests (see below). I didn't read `inbox-commit`'s `Set` handling.
- The `checks.md` sections are grep checks on prose. They suit rules that only a revert could break, as the spec says. I read them and didn't run them.
- Done well: reading the unranked split from `next_up()` instead of adding a second rule, and removing the `status` rule together with its only command.
- I read the gate record (round 1, `Scope: round`, PASS on attempts 1 and 2) and ran `pytest tests/test_groom.py -n 2`: 20 passed. I did not run the gate.
