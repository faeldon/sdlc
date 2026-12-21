VERDICT: CHANGES

- CHANGE: [context] plugins/factory/skills/land/SKILL.md:191-193: This is a round-1 nit that is still true, so I'm raising it again, and I made it a CHANGE because the rework joined more text onto the same line. The Step 2 paragraph still has one line over 100 columns. It reads "stop. Ask its `question` literally, as printed; never word your own. It is the short form: one line saying what the yes does, a `⚠ ` line for each fact on". Rewrap it at about 100 columns.

## Notes
- NIT: plugins/factory/skills/land/SKILL.md:~193: the same line as the CHANGE above, in nit form. {docs S low}
- Done well:
  - The AGENTS.md pointer for `land-check --asking` now sits after the factory-state sentences. It names `write_shown()` and says the write is refused in an agent's session and under autopilot.
  - AGENTS.md:349 now says "read-only but under `--asking`".
  - The `preview` rename is consistent across AGENTS.md and the land SKILL.md.
  - plugins/factory/README.md:43-46 covers the same `--asking` write.
- Tests: the two test CHANGEs from last round are not mine to judge in this docs review. I did check that `read_shown` validates each entry's `asked` and `lines`, and `test_land_check_names_a_line_gone_and_one_changed` exists at tests/test_land.py:7730.
- Read: AGENTS.md (the diff and the lines around it), plugins/factory/skills/land/SKILL.md (the diff), plugins/factory/README.md (the `land-check` lines), and `read_shown` in landing.py. I ran no commands beyond reads and greps. I did not open README.md, docs/CONTRIBUTING.md or docs/REFERENCE.md in full, because none of them names `land-check`.
