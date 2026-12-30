VERDICT: PASS

The factory README and the autopilot `SKILL.md` match the diff. The board's dollar sum is described in a docstring only, and the REFERENCE board band doesn't say how the figure is summed, so it stays true. I found no stale line in the four named docs.

- NIT: plugins/factory/README.md:1919: docs: the added clause ("and while a train runs it wakes at least every `PARK_SLICE` seconds to read them") leaves the line far longer than the paragraph's wrap. Rewrap it. {docs S low}
- NIT: plugins/factory/README.md:1919: docs: `PARK_SLICE` is named without a pointer to where it is set. A reader of the README can't tell its value. {docs S low}

## Notes
- The README says what a landed change's cost now includes, what a budget stop or cancel does to a train, what `--cancel` does after a crash, and that `--preview` warns while a train is under way. The README and `SKILL.md` agree on each of these.
- I read the diff of `README.md`, `SKILL.md`, `factory.py` and `board.py`, and `intent.md`. I did not read the `autopilot.py` hunks, so I did not check the README's claims about its behaviour (`PARK_SLICE`, `train --cancel` sent once, the preview warning) against the code.
- I grepped `docs/REFERENCE.md` and the board band at lines 2055–2062 against the diff. `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` have no autopilot text this diff touches. I ran no commands.
