DECISION: ESCALATE

**Why:** The one round passed on every reviewer with a green gate, and R1–R15 each have a test or a check. The open default D1 doesn't match the build: it assumes the skill's sentence about holds was corrected, but `instruct/SKILL.md` still says `/sdlc-factory:build <NNN>`'s "question offers it". `factory.py` offers a hold only when the change already waits on another, so your yes to a CONFIRM would record a correction that never happened.

**Open items** (no reviewer returned CHANGE; these are the minor ones left):
- F1 (code): a re-rank onto a taken rank isn't told to say so (the look below).
- F2 (test): the R13 test accepts any of the three classes, not only `outside`.
- F3 (test): R10's pattern would miss an inline command wrapped across lines.
- F4 (docs): a sentence in `docs/REFERENCE.md` is hard to parse.
- F5 (docs): `docs/FEATURES.md:83` leaves renaming out of what `--set` does.
- UX: when the skill stops for a hold or direction step, it doesn't offer the two replies it waits for.
- UX: when no step carries the effect, the skill doesn't say to tell the person the change isn't held.

**Decisions to confirm**
- ESCALATED: D1: the default assumes the skill's sentence was corrected, but the build still carries the spec's Design wording. You choose between a prose fix, which departs from that wording, and keeping it, which can send you to a build question with no hold in it, where `yes` starts the build you wanted held.

**Other reasons to escalate**
- ESCALATED: look: `plugins/factory/skills/instruct/SKILL.md`: *For a new line*, "When another open line holds that rank, say which" — the spec's Step 1 asks for this whenever a rank is given, but a re-rank (`--rank S<n> <n>`) isn't told to, and `plan.md` doesn't explain the gap. It is a one-line prose fix that could go back with D1.
  - RISK: low: two lines can end up with the same rank without the question saying so.

**What you should see at the landing**
- SHOWN: neither screenshot shows the instructions panel, because the fixture has no open lines — the new title was judged from the source and the board tests, so the board step is its first visual check.
- SHOWN: a new line's preview carries no `S<n>` — the spec chose this, and the number is reported only after the write.

**For the person at ship**
- Look first at `plugins/factory/skills/instruct/SKILL.md`, especially *An effect that belongs to another step* and Step 2's question and preview.
- The new skill's WAIT, and its `instruct *` allow rule, were approved in the spec's *Contracts touched*.
- `words.md` now points to the skill and no longer repeats the recording rules.
- `factory.py` changes in comments only.

- IMPACT: minor — adds the `/sdlc-factory:instruct` command and retitles the board's panel to *Your instructions*; the ledger's format is unchanged.

- UNDONE: `factory.py instruct --set` can replace a line's how-to-check words or its name but never clear one: an empty file is skipped. The instruct skill says so and offers a close and a new line. A `--clear check|name` would do it, if anyone wants it. → nit: plugins/factory/scripts/factory.py, plugins/factory/skills/instruct/SKILL.md: `instruct --set` can't clear a line's check words or name {robustness S low}
