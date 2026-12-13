VERDICT: CHANGES

- CHANGE: [context] AGENTS.md:295-299: the rewritten `[cases] scope` sentence says scope and `[land] probe` are "the host commands a command granted with no prompt runs". That is false. The factory's skills also grant `factory.py gate *` and `precheck *` (build) and `train *` (land) with no prompt, and these run the host's check, acceptance checks and build. The old sentence was limited to a `READ_ONLY` command, and the rewrite dropped that limit. Edit it to read: "…the change's checkout given to it as `{checkout}`: with the factory's `[land] probe`, which `land-check` runs the same way (365), the only host commands a read-only reading (`preflight`, `land-check`) runs, each with no prompt (`_base_tree()`, 325; …)".

## Notes

- NIT: plugins/factory/README.md:209: the parenthetical listing what counts as a risk signal doesn't name the `[land] probe` refusing or not reading. Lines 159-168 do say it, so add it here too. {docs S med}
- NIT: plugins/factory/README.md:968: autopilot's "What it holds" list doesn't include a change the host's probe flagged, which is now held (line 168 says so). Add it beside the skills' cases clause. {docs S med}
- NIT: docs/REFERENCE.md:282: the lists of host commands here and at line 314 ("the factory's other host commands") don't name the landing probe. The probe does get the same environment and no `SDLC_CPUS`. {docs S low}
- PREEXISTING: [context] plugins/factory/README.md:209: the same risk-signal list already leaves out `behind` and a person's step, both of which are signals (the README says so at its `[land] behind` and person's-step passages).

**Done well**
- REFERENCE.md and the factory README describe the probe's contract as `run_probe()` and `probe_answer()` implement it: run from the base tree, `{checkout}` and `{base}` quoted, 60 s, last line read only on exit 0, and never a pass when unread.
- The `[land]` config block, the land skill's signal list and fullest question form, the `landing.py` docstring and the AGENTS.md factory paragraph were all updated together.

**What I read**
- The change's `intent.md`, `spec.md` and the start of `plan.md`.
- The diff of the docs, the land skill, `landing.py`, `factory.py` and `autopilot.py`. I didn't review the test diffs.
- Searched and read the relevant parts of `AGENTS.md`, `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` and the factory README. I only searched `README.md`, and found nothing there that the diff makes false.
- `grep` over the factory skills' `allowed-tools`, and over `READ_ONLY` in `scripts/sdlc.py`.
- I didn't run the gate or any tests.
