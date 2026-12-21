VERDICT: PASS

The round-3 rework fixed both docs changes kept from last round.

- **`plugins/factory/skills/land/SKILL.md:191-193`:** The Step 2 paragraph is rewrapped. No line in it now runs past 100 columns. The lines still over 100 are the quoted blocks and other lines this change didn't touch.
- **`AGENTS.md`, "Writes before a WAIT":** The diff adds a pointer after the factory-state sentences, covering `land-check --asking`, `LAND_SHOWN` and `write_shown()`. It says the write is refused in an agent's session and under autopilot.
- **`AGENTS.md:349`:** `land-check` now reads "read-only but under `--asking`", with a pointer to *Updates*.
- **`AGENTS.md:564`:** The `preview` rename is in place.

## Notes
- NIT: plugins/factory/skills/land/SKILL.md:~193: my round-2 nit on this line is resolved, so I'm not raising it again. {docs S low}
- Done well: the AGENTS.md pointer states the write's scope, what refuses it, and where it is recorded, without repeating the code.
- Read: `AGENTS.md` diff, `plugins/factory/skills/land/SKILL.md` lines 185-202, and a column-width check of the land `SKILL.md`. I didn't re-read README.md, docs/CONTRIBUTING.md or docs/REFERENCE.md, because the rework didn't touch them. I ran no gate.
