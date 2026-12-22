VERDICT: PASS

## Notes

**Kept changes, both made**
- **The in-flight rule (code):** Step 1 and Step 3 of `skills/status/SKILL.md` now exempt any pick 2 landing. `factory.md` says a Ready change gets its step "though it was touched a moment ago". *The order of picks* in `checks.md` requires all three wordings.
- **The fragile grep (test):** *The docs* now squeezes `AGENTS.md` before searching for `■ Factory: enabled`.

The reworked sentence in `docs/REFERENCE.md` agrees with the skill's exemption. The rework is prose and checks only, so it needs no new suite test.

**Checks.** I ran none of them. These expectations come from reading them against the current text.

| Section | Expected now | Without the change |
|---|---|---|
| *The report's layout* | passes | fails |
| *The order of picks* | passes | fails |
| *A patch round is a wait* | passes | fails |
| *The side file* | passes | fails |
| *Still one call* | passes | passes too: it guards R16's "adds nothing", and fails if a rule or call is added |
| *One layout* | passes | fails |
| *The docs* | passes | fails |

All seven only read, so they leave the tree unchanged.

**Nits, both from round 1 and still true**
- NIT: tests/test_status.py:453: no case has a name in the train's `order` with no entry in `changes`; `train_of()` drops it from the section and its count, though R5 says each change is listed, and nothing pins that choice {tests S low}
- NIT: tests/test_stalled.py:318: no real-folder case has an `owed.md` that exists but won't read, or a run with no `step.md` (step `build`); only the pure rule covers the fallback {tests S low}

**Run.** `build/round-2.gate.md` reads `GATE: PASS`, with `Command: ./check.sh --round`, `Scope: round` and `Exit: 0`. I found no test count in it, so I can't quote one. I ran no tests myself, since no finding rests on one.
