VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:716: "READY or ESCALATE" is stated for the hold, but the end-of-run retry in `hand_back()` only moves a change whose `verdicts` read `done`. A reader could take the retry to cover an ESCALATE the hold failed to move. The sentence could say the retry covers the `done` ones. {docs S low}
- Done well: the README states the new behaviour once, in the "What it holds" paragraph where a reader looks for it, and it says the run still never lands the change. AGENTS.md, REFERENCE.md and CONTRIBUTING.md make no claim the diff falsifies. The change adds no command, key or path that needs a new line in them.
- I read AGENTS.md, plugins/factory/README.md, the autopilot.py and README diffs, intent.md, and grep matches in REFERENCE.md. I did not read README.md or CONTRIBUTING.md in full. I did not run the gate.
- I did not check that `commands("finish", ...)` exists. That is the code reviewer's job.
