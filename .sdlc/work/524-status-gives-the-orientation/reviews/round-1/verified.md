- KEPT: code: C1: skills/status/SKILL.md:238: a freshly built factory change under Ready gets no landing step. Step 3 lets an in-flight change give a step only under pick 3, and Step 1 says the same except under Needs you or Stalled. `factory.md` puts the Ready landing under pick 2, so a change touched within 24 hours gets neither "land now" nor "wait" (R11, R15, the spec's Verification). Exempt that landing step in both places and have `checks.md` *The order of picks* require the wording.
- KEPT: test: C2: .sdlc/work/524-status-gives-the-orientation/checks.md: *The docs* greps AGENTS.md for the phrase `■ Factory: enabled` line by line, so a rewrap would fail the check, and stop `accept`, with the text still there. Squeeze the file with `tr -s '[:space:]' ' '` first, as the section does for REFERENCE.md.

## Notes

- **What I ran:** only reads (`git status`, `git diff`, `grep`, `sed`, `cat`). I ran no tests, `checks.md` commands or gate. The gate record `build/round-1.gate.md` shows PASS with `Scope: round`.
- **C1:** `QUIET_HOURS = 24` in `scripts/sdlc.py` confirms that "in flight" covers any change touched in the last day. Nothing in `factory.md` overrides Step 3's in-flight rule; it says Step 3 keeps the order of picks.
- **C1, a related case for the builder:** the same sentence also suppresses pick 2's `→ /sdlc:close NNN` line for a change shipped moments ago. Wording that exempts only "a landing the side file names" would leave that case, and a host without the factory, as it is. Exempting every pick 2 landing step would cover both.
- **C2 was marked `untouched`:** I did not drop it for that. `checks.md` is this change's own new file, so the problem is not pre-existing code.
- **C2's weight:** the phrase is on one line today (AGENTS.md line 374), so the check is not failing now. I kept it because a rebase or a train that rewraps that paragraph could stop the landing, and the fix is one line.
