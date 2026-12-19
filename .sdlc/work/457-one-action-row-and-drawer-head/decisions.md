# Decisions

- [x] D1 (builder round 1, default): Use these hover sentences for the six states the spec didn't word? Going ahead with them unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: as built: "The landing stopped at a step, and waits for you to fix what it names." / "The approver escalated it to you, and it waits on your answer." / "The approver escalated it, and you have answered all it asked." / "A step its supervisor owes has sat idle with nothing running on it." / "Its review is written or its gate is green, so it is yours to ship." / "It waits on you for what the row names." — one fixed sentence each, as R5 requires; the person hasn't read them
  - OPTION: shorter labels — less to read; less on why
  - WHY: R5 fixes only two of the eight texts
- [x] D2 (builder round 1, default): Drop the leading number from the drawer's title ("Reopen drafts", not "060 — Reopen drafts"), as the card does? Going ahead with dropping it. → settled by the approver: R13 lists the number and the title as separate parts, and the head's pills line already carries the number (`drawerHead()`, `test_the_drawer_head_follows_the_card`). Dropping the number from the title therefore follows the spec and matches the card.
  - OPTION: drop it — the number is already in the line above; the dialog's accessible name loses the number
  - OPTION: keep it — the dialog's name includes the number; the number shows twice
  - WHY: R13 lists the number and the title as separate parts
