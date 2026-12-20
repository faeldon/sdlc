DECISION: READY

**Why:** All five reviewers passed round 1, and the round gate is green. Every intent requirement has code and a test the builder showed failing. `orienting.md` follows R1–R4: no checkboxes, `---` between the parts, and In progress and Blocked as bold top-level bullets with nested items. Three `checks.md` sections prove the prose edits. The ledger name is optional, additive and append-only. Old rows read as before.

**Open items:** none. The reviewers raised only nits and suggestions. The code reviewer left the middle of the diff unread, and the pinned copy tests in the gate cover that part.

**Decisions to confirm:**
- CONFIRM: D1: The build puts the *Focus priorities* panel above the Machine strip, under the autopilot band. The intent says "above the queue strip", which could mean either strip. The person's look at the board in both themes shows whether the order reads right, so their yes at the landing is enough.
- CONFIRM: D2: The build keeps the name optional, so `instruct` never refuses a line for lacking one, and an unnamed line shows its words. The intent's open question leans optional but the person hasn't answered it. A person can weigh it from the landing's question, and the build adds no refusal.
- SETTLED: D3: The intent's Outcome says the panel shows "the open instructions". `instructionsBand()` and the `status` JSON already list every open line, so the panel lists standing lines after the ranked ones and removes nothing.

**What the person should see at the landing:**
- SHOWN: No screenshot covers the new panel. The ui and ux reviewers judged it from the code and the screenshot fixture has no instructions, so it stays hidden there. The board test runs the panel code under node, and the reviewers confirm the CSS uses only tokens that have dark values. — the person's own look is the first real view in either theme.
- SHOWN: `instruct --hook` still prints each line's words, not its name. — a known gap, filed below.

**A check only the person runs:**
- PERSON: Open the board with at least one open instruction, in the light and the dark theme, and confirm the *Focus priorities* panel reads as set apart from the Machine strip (the maintainer).

**For the person at ship:**
- Look first at `plugins/factory/prompts/orienting.md`, *The update*, against your R1–R4. Then look at `scripts/board.html`, `instructionsBand()` and the `.focus-panel` CSS.
- The `name` key in `status --json` is additive, and the intent names it under Affected.
- The ledger is outside git's undo and append-only. After a revert, an older reader skips a `set` row holding only a name as a problem row and still reads the line.

- IMPACT: minor — an instruction can now carry a short name, the board has a *Focus priorities* panel, and `status --json` gains a `name` key. Nothing anyone holds breaks.

- UNDONE: `instruct --hook` (after a context summary) still prints each open line's words, not its name. The intent didn't name the hook, so it was left as it is; leading its lines with the name would match `status`. → nit: plugins/factory/scripts/factory.py: Lead `instruct --hook`'s open lines with the instruction's name {instructions S low}
