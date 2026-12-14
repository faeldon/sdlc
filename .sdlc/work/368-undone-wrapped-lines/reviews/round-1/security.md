VERDICT: PASS

## Notes

**Trust boundaries.** `decision.md` is the approver agent's output, so it is untrusted text. This change only alters how that text is split into items. `read_proposals()` now joins an `- UNDONE:` line with the lines indented under it before matching `factory.UNDONE_RE`. `read_recover()` uses the same new helper, `item_lines()`, to walk the lines under an item. What the result reaches has not changed:
- the disposition (`seed`, `dropped` or `bug`) shown in the landing's question;
- the entries close files into the register;
- a bug's paths and title.

No new sink is added: no shell, eval, SQL or template, and no file path built from this text. The same text could already reach all of these as a single line. The text is still checked against the same `UNDONE_RE` and `BUG_PROPOSAL_RE`, so a wrapped line can't carry a disposition that a one-line item couldn't. Nothing about who approves changed: the landing's question still shows the proposal before the yes.

**STRIDE, briefly:**
- **Tampering / spoofing.** Could a continuation line pull in a later item and rewrite its disposition? No. `item_lines()` stops at any line starting `- UNDONE:` or `- RECOVER:`, including one in backticks read through `factory.unwrapped()`. It also stops at any line indented no deeper than the item. So one item can't absorb the next, and a wrapped `- UNDONE:` can no longer slip into a `- RECOVER:` item's way back. That was a gap before: the old stop check matched `UNDONE_RE` on the raw line, which an `- UNDONE:` item wrapped before its `→` failed, so the line was taken into the way back.
- **Repudiation.** The landing's undone dispositions were already the approver's words, and they still are. Now they are read correctly instead of falling back to a seed. That reduces the "approved one thing, filed another" mismatch the intent describes, which is a gain for the integrity of what the person approves.
- **Denial of service.** The walk is linear. `i` only moves forward, and both loops always advance. No regex backtracking risk was added: `ITEM_START` and `UNDONE_START` are anchored literals.
- **Information disclosure / elevation of privilege.** None. Nothing new is logged, no new permissions, and no dependencies.

**Destructive operations.** None added. Filing and retiring entries still happens only inside close's commit, after the yes.

**What I checked:**
- the diff of `plugins/factory/scripts/landing.py` and `plugins/factory/agents/approver.md`;
- the intent and `checks.md`. The one acceptance check is a read-only `grep` and runs nothing untrusted.

The gate record `build/round-1.gate.md` is green (Scope: round, exit 0). I ran nothing beyond reading.

**Done well.** The two readers share one helper for the walk instead of two copies. The stop rule now reads lines through `factory.unwrapped()`, which closes the backticked-line gap in `read_recover()`.
