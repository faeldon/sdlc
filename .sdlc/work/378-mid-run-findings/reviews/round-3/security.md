VERDICT: PASS

## Notes

- **The kept change was made.** At `plugins/factory/README.md:209–210`, the list of risk signals that stop a batch passing itself now reads "an open or assumed decision, a finding no person has read, a default the approver settled, …". That matches the signal `land_signals()` adds at `plugins/factory/scripts/landing.py:1147` (`a finding no person has read: D<n>`). A batch whose only signal is an unread finding now asks for a reason the README gives.
- **Security of the rework.** The rework touched only `plugins/factory/README.md`, a doc. It adds no new input crossing a trust boundary, no command and no permission. The new README text describes how `tell` works: the person's-write row written to the records ledger before `decisions.md` changes, and the refusal inside an agent's session through `SDLC_FACTORY_AGENT_SESSION`. These lines describe the existing guard accurately and don't loosen it. The README also adds lines on the `amend` row and the three answers that change a change. Both say these run only on the person's blocking answer, which is how they work.
- **Gate.** `build/round-3.gate.md` is `GATE: PASS` (Scope: round, exit 0). I didn't run the gate.
- **What I checked.** I read `git diff HEAD -- plugins/factory/README.md`, the `land_signals()` wording in `landing.py` and the round-3 gate record. The settled points I left alone.
- NIT: plugins/factory/README.md:210: the edited line runs past the paragraph's wrap width. Rewrap it to match the lines around it. {style S low}
