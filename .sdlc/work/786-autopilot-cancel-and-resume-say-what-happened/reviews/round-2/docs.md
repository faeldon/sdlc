Fix is in. README nits remain.

VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:~2037: "A busy file no process holds stops nothing." now sits after the new Windows sentences, apart from the busy-lock sentence it belongs with. Move it back right after "...and a later tick carries on." Rewrap the line too: it now runs far past the file's wrap width.
- CHANGE: [context] plugins/factory/README.md:~2182-2185: the new cancel text ("with its summary; one that finds the lock taken writes the file, ... cancel names any train it left, with `/sdlc-factory:land` and `train --stop` as the ways on; `--begin` then works. `--begin` keeps a digest...") runs onto very long lines that break the file's wrapping. Rewrap it. The README should also say that when the loop reads the cancel within `CANCEL_WAIT`, `--cancel` reports the run as cancelled (`CANCEL_DONE`), not "nothing cancelled". Round 1 asked for the rewrap and the rework didn't do it, and it is still wanted.

## Notes
- NIT: plugins/factory/README.md:~2037: the misplaced "A busy file..." sentence {docs S low}
- NIT: plugins/factory/README.md:~2182: the over-long cancel lines {docs S low}
- Done well: the code fix for round 1's kept change (`CANCEL_DONE` when the ended reason is `CANCELLED_REASON`) is correct, and `cancel_after_probe()` has a clear docstring. The README's 786 behaviour description is otherwise accurate.
- Read: the README diff, `autopilot.py` around `cancel_after_probe()`, and the constants. I did not read the tests or SKILL.md in detail.
