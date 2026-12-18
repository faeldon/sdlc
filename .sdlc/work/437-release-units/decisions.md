# Decisions

- [x] D1 (builder round 1, default): A shim naming a unit that doesn't exist holds every unit, like a shim with no `unit`. Going ahead with that unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: hold every unit — no unit is the one concerned, so nothing releases past a typo; one bad line stops every unit
  - OPTION: hold no unit, report only — the others keep releasing; the shim is due against nothing and can be forgotten
  - WHY: R12 says a shim with no unit blocks every unit, and a misnamed unit is the same case
- [x] D2 (builder round 1, default): The implicit unit still lists its tags by glob alone; only a named unit's tags need its anchored pattern. Going ahead with that unless told otherwise. → settled by the approver: R2 says a repo without units sees no change, and `test_no_units_is_todays_release` and the unedited `tests/test_release.py` pin it. Keeping the glob for the implicit unit is what R2 requires.
  - OPTION: glob for the implicit unit — R2 stays exact, so a host's `v1.0.0-rc1` still counts as a release in retro
  - OPTION: anchored pattern for every unit — R13 taken literally; a repo without units would stop counting such tags
  - WHY: R2 says a repo without units sees no change
- [x] D3 (builder round 1, default): `release` with units and no `--unit` lists the units it passes over, and why, under `held` in its output; it refuses only when no unit is left. Going ahead with that unless told otherwise. → settled by the approver: R5 says a bad impact blocks only its own units and another unit still releases. R8 releases every unit with a bump. Listing the skipped units under `held`, and refusing only when none is left, follows from both.
  - OPTION: list them under `held` — one unit's bad impact never stops the others (R5), and the person still sees each unit left out
  - OPTION: refuse while any unit has a problem — nothing is skipped silently; one unit's typo blocks every release
  - WHY: R5 says another unit still releases
- [ ] D4 (builder round 1, finding): the approved `spec.md` opens with the spec-writer's own chat line ("I drafted the spec for the release-units change. Below are…") above its frontmatter-less title. It also ends with "Open questions — left for you" that are still in the file. I built to R8 as written: with no unit named, every unit with something to release goes out, not only the due ones. The intent's open question on that still stands unstruck.
- [ ] D5 (code round 1, finding): The approved `spec.md` carries the spec-writer's own chat line above its title and unanswered "left for you" questions below. This is D4. Strip them before the landing so the approved spec reads clean.
