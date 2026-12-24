# Decisions

- [x] D1 (builder round 1, blocking): Wait for 535-checkout-from-remote before building R13–R18? Recommend waiting: the spec says this change can't be built before 535 lands, and 535 is still being built, uncommitted, in its own worktree. → decided: wait for 535
  - OPTION: wait for 535 — name it on `depends_on:`, bring the new base into this branch once it closes, then resume me for slices 5 and 6; the finished part waits too, and may conflict with 532, 533 and 535, which edit nearby code
  - OPTION: drop R13–R18 from this change and give them their own — people see their own pull requests' state sooner; teammates' pull requests wait for a later change, and R9, R12 and R22 need rewording because they mention the listing
  - WHY: `sdlc.py checkout`, `status`'s `■ On the remote` section and the rule for what the base has already closed all belong to 535, so building them here would make a second copy to throw away
  - REASON: scope
- [x] D2 (builder round 1, finding): 536 was resumed before 535 landed. `main` has gained only 531 and a register entry since this branch began, and has none of 535's `remote_changes()`, `_ended_on_base()` or `cmd_checkout()`. 535's work is still uncommitted in its own worktree. Resuming me again before it closes will end the same way. → decided: seen at landing
- [x] R1 (person, direction): 535 has landed and is on this branch now: build R13–R18 and R22's checks.md section on it, as D1's answer said.
