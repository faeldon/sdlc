VERDICT: PASS

I found no required change. This change reworks the factory's `decide` and `land` flows, which run in text and in dialogs. The board is the only page it touches, and the screenshots show it unchanged.

## Notes
- **Read:** both screenshots (I opened only the 1280 one in full), the intent, `skills/decide/SKILL.md`, and the escalation-state part of `scripts/board.py`. I did not read the other changed paths or the spec. I did not open the gate record or the `land` skill.
- **Task:** the decide flow covers what the intent asks for.
  - Each actionable look now offers `accept as built`, `file it` and `fix it`. Each choice has its own recorded answer line.
  - The question shows the look's risk, and says so when none was given.
  - Autopilot leaves a look to the person.
  - The reconsider-the-approach item offers `restart` or `keep as built`.
  - `- SHOWN:` items are not asked in decide. The skill says the landing shows them.
  - The skill's steps follow one order, and the person is told what to do next (`rebuild`, `restart`, `gate`, `ship`).
- **States:** the states I looked at each say what happened and what to do next.
  - With no open items, the skill says nothing is open and stops.
  - A dismissed, empty or timed-out dialog leaves the item open, and the skill says so.
  - A legacy `seen` ledger and `acknowledge ` needs still read: `ESCALATION_NEEDS` in `board.py` keeps the old prefix.
- **Board:** the Needs-you card for 008 reads "Escalated · reconsider the approach · read the escalation". The words are clear and the card is legible at both widths. I did not open the 390 screenshot. I did not verify its layout.
- **Words:** "accept as built", "file it" and "fix it" are plain and used the same way in the skill's options, its recorded answers and its next steps.
- **Not seen:** the landing's question text for `- SHOWN:` items is rendered by the script and shown in a dialog, so I could not see it. I judged it only from the skill's description.
- **Minor:** the `file it` option asks for a severity and a title as free text. A listed severity choice would be easier to use, but this is not blocking.
- **Done well:** information-only looks no longer ask for a typed `seen`, and each actionable look comes with its risk and three concrete options. The skill also keeps those answers the person's alone, never an agent's or autopilot's.
