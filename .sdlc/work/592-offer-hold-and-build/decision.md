DECISION: ESCALATE

**Why:** The build matches the intent's Approach, and all three reviewers passed it with the gate green. D2 is a default the builder tagged `scope`, and I'm not allowed to settle or confirm those, so the person has to decide it. Nothing else blocks the landing.

**Open items**
- Code reviewer: a cosmetic nit, an over-long line at `plugins/factory/skills/build/SKILL.md:260`.
- Docs reviewer: two cosmetic wrap nits, at `build/SKILL.md:~262` and `plugins/factory/README.md:~71-78`.
- None of the nits is a CHANGE, and there is no `notes.md`.

**Decisions to confirm**
- CONFIRM: D1: The build leaves the intent's open question as the existing `dialog_answers()` rule decides it. For a change that rule sends `no` to typed, not `change the reviewers or rounds`, and the seed cases match the intent. It is one ordering rule for every held question, and a dismissed dialog already gives `no`. Nothing is lost, since the typed answer is still taken. The behaviour reviewer and the code reviewer both judged it minor, so the person's yes at the landing is enough.
- ESCALATED: D2: The builder tagged this default `scope`: it adds a `⚠ ` line to the short form that words the hold's effect and the script's recommendation. The line is user-visible wording beyond what the intent's Approach named, so only the person can accept it. The options are below.
  - OPTION: add the line — the person sees the reason in the short form they actually read
  - OPTION: reason only in `details` — smaller diff, but the `(Recommended)` label has no reason beside it unless the person opens the details
  - WHY: the intent says the recommendation is the script's, and this line is where the person sees it.

**Every other reason you escalate for**
- None. D2 is the only escalation.

**What the person should see at the landing**
- SHOWN: Which answer drops to typed differs from the intent's open question: for a change it is `no`, not `change the reviewers or rounds`. The seed cases match the intent. — this is D1, and the person's yes confirms it.
- SHOWN: `SKILL.md` is now 31,481 bytes against its 31,500 budget, after the builder tightened the hold paragraph. — the next edit to that file will hit the limit.

**A check only the person runs**
- PERSON: Run `/sdlc-factory:build` on a seed that overlaps an open change, and check that the dialog offers both the hold and `yes`, with the right one marked `(Recommended)`. The person runs this, since the tests only call `held_question()` and `start` directly and don't render the real dialog.

**For the person at ship**
- Look first at `plugins/factory/scripts/holding.py`: `held_question()`, `held_lines()` and `_recommended()`.
- No published interface needs prior approval. `hold.recommended` is a new field, and the intent's *Adds or removes* names it, so the person approved it at intent.
- The hold's answer and run are unchanged, and an overlap still holds nothing unless the hold is picked.

- IMPACT: minor — the hold becomes a one-click dialog answer for overlapping changes and `start`'s `hold` gains a `recommended` field. Nothing a holder of the previous release does has to change.

There are no unticked `- [ ]` items in `notes.md`, because the file doesn't exist, so no UNDONE lines are needed.
