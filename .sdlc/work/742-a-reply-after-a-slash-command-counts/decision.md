DECISION: READY

**Why:** Every Outcome bullet has a test that compares a session with the command against the same session without it. All three round-1 reviewers returned PASS, and the gate record is green. The change touches only the metrics reader, its tests and one paragraph of REFERENCE.md. No trailer gains, loses or changes a field. I read the reviews and the builder's report, and I ran nothing myself.

**Open items**
- None. The two nits the reviewers raised are minor and don't block landing.

**Decisions to confirm**
- None. The change folder has no `decisions.md`, so no blocking decisions or defaults are open.

**What the person should see at the landing**
- SHOWN: Changes closed from now on can record slightly more stops than earlier ones for the same behaviour. A `Close` commit already made keeps its figures. This matters for anyone comparing the retrospective's medians across the cutover.
- SHOWN: Reviewer nits, none blocking. The code reviewer finds the `keep` and `other` variable names unclear at `scripts/metrics.py:1481`. The docs reviewer notes that REFERENCE.md doesn't say the waits before and after a command add up to the wait with no command.

**For the person at ship**
- Look first at `summarize()` and `read_events()` in `scripts/metrics.py`, in particular the new `started` flag and `COMMAND_OUTPUT_RE`. Then look at the new tests in `tests/test_metrics.py`.
- The contracts touched are the event list and the trailer format. The intent's *Contracts* section approves extending them, and `started?` is only an internal event field.

- IMPACT: patch — the figures a change records for its stops, waits and `command=` become more accurate. Nothing anyone receives changes in shape.

`notes.md` doesn't exist for this change, so there are no `- UNDONE:` items to dispose of. No irreversible paths were named in the prompt, so I give no `- RECOVER:` lines.
