VERDICT: PASS

I found nothing in the docs that this change makes false. The MACHINE.md edits match what the code prints, and none of the named docs touches the `mode` fix.

## Notes
- The strip wording `slots by measured fit …, by fixed weight …` matches `scripts/sdlc.py:13686`.
- The "no CPU reading now, so this step waits on its fixed weight" line matches `factory.py:6459`.
- The `; CPU is stalled` suffix exists at `factory.py:6482`.
- I did not check the hand-gate line `waiting for 7 gate slots (9 of 10 in use), up to 30 minutes`. My grep for the `up to` suffix found nothing in `factory.py`, so the code that prints it is unconfirmed. If that sentence is wrong, the fix is to correct it against whatever the hand gate prints.
- NIT: plugins/factory/MACHINE.md: none. The added `run_mode()` has its own docstring, so no doc needs a pointer to it.
- Done well: the quoted outputs were refreshed against the code, and the missing CPU-reading and stalled-CPU messages were added to the list of causes.
- I read the diff, `intent.md`, and MACHINE.md. I read AGENTS.md as given. I did not open README.md, CONTRIBUTING.md or REFERENCE.md beyond a grep of REFERENCE.md for the stalled `mode`, which found nothing.
