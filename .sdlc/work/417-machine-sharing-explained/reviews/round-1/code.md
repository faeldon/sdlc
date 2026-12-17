VERDICT: PASS

## Notes
- NIT: plugins/factory/MACHINE.md:96: "shown as an hour" for `SLOT_WAIT` repeats a number the README already states. `factory.py` sets `SLOT_WAIT = 2 * GATE_TIMEOUT`, while `sdlc.py` has `SLOT_WAIT = GATE_TIMEOUT`. A reader may wonder which one the page means. Say "see the README" and drop the figure. {docs S low}
- Done well:
  - The page puts the plain-words model first and points to the contract doc after each part.
  - It restates almost none of the contract's numbers.
  - The worked case for free slots with nothing starting matches the incident in the intent.
  - Both contract docs link to it.
- I checked these names and strings against the code: `waiting for memory`, `waiting for cores`, `place N in line for`, `stayed short for …s, so the command didn't run`, `CAUSE_WORDS` and its four words, `SLOT_WAIT`, `COMMAND_WAIT`, the board's `slots in use` strip, and `status`'s `■ Machine:` line.
- I did not check every function name the page cites. The `checks.md` check covers that, and I didn't run it. The gate record is green.
- I read `build/round-1.gate.md` only as far as its green verdict, and ran no tests. A first grep was refused with exit 75: the machine's slots stayed short for 301s, which is the factory's own wait message. A retry worked.
- The change adds no code, so no test could fail for a requirement. The link and name requirements are covered by `checks.md`.
- The intent also allows a doc list or test that enumerates the factory's docs to name `MACHINE.md`. I didn't find one, and I didn't verify that no such list exists.
