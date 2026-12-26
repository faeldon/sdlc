VERDICT: PASS

No CHANGE lines. The docs the diff touches now say what the code does.

## Notes
- NIT: docs/REFERENCE.md:1737: it says `landing stopped at <step>` and doesn't mention the `begin: <why>` form added at line 1584. The line already points to the Needs-you wording, so this is optional. {docs S low}
- NIT: docs/REFERENCE.md:1581-1587: the edit left a short ragged line ("moved. An open finding is never among them: it asks nothing, so a change"). This is only a reflow. {docs S low}
- Done well:
  - The Needs-you wording is added once in REFERENCE.md and echoed briefly in the factory README.
  - The `ejections.jsonl` row description now covers begin's refusal cause.
  - The `needs_of()` docstring covers the new begin stop.
- I read `intent.md`, the diffs of REFERENCE.md, the factory README, `train.py` and `sdlc.py`, and a grep of the four named docs for related lines. I didn't open README.md or CONTRIBUTING.md in full. The grep showed no stale lines in them.
