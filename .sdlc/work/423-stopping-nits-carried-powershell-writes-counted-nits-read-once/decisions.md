# Decisions

- [x] D1 (builder round 1, default): An approver who finds a stop-predicting nit missing from `notes.md` escalates it as a look. Going ahead with that unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: escalate as a look — fits the existing READY rule ("minor and written down in `notes.md`"); costs one person's look at the landing
  - OPTION: READY anyway, naming it under *For the person at ship* — no escalation; the nit can still be lost, which is the gap this change closes
  - WHY: the approver can't write `notes.md`, and its `- UNDONE:` lines cover only items already there, so escalating is the only way it can make sure the nit is carried
