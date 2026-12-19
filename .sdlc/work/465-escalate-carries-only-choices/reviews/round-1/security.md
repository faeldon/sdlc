VERDICT: PASS

## Notes

**Trust boundaries I looked at, with STRIDE applied to each:**

1. **The approver's model output goes into `decision.md`, which is then parsed.** That covers `- SHOWN:`, `- RISK:`, `- PERSON:` and `## Reconsider the approach`, read by `shown_items()`, `look_risk()`, `person_steps()` and `escalation_reasons()`.
   - **Tampering and elevation.** A SHOWN line is never a reason and never a ledger line. It also adds the `shown` signal, so `clear` (`landing.py:1707`, no signals at all) is false and a `--by auto` batch can't pass itself.
   - An approver can't use SHOWN to dodge escalation: an ESCALATE whose only content is SHOWN lines hits `NO_REASON`, and a look without a readable risk is a `no-reason` mend.
   - A `- PERSON:` line fires the `person` signal, which autopilot holds.
2. **SHOWN text goes into the landing commit message.** I checked whether it could forge an `Sdlc-*` trailer. `metrics.parse_trailers` matches `^Sdlc-…` on every stripped line. Each `Shown at landing:` and `Carried forward:` line starts with `- `, and lines come from `splitlines()` with deeper lines joined by spaces, so no injected line can start with `Sdlc-`. Model text can't forge `Sdlc-Landed: by=person`.
3. **The person's answers in `decisions.md` flow into held register entries in `entries.md`.**
   - `look_filings()` takes only lines with `decided_by == "person"`, and `cmd_answer --by autopilot` always goes through `autopilot_answer()`, which now refuses a look (`AUTOPILOT_LOOKS`) and the reconsider line (`AUTOPILOT_RECONSIDERS`). So no robot answer can file an entry or order a `fix:` patch round.
   - Entries are held in the change's `entries.md` and filed by close through the register's own path, never written to the register on the branch, as the constraint asks.
   - Every body line opens with fixed text (`Filed when …`, `See …`, `Severity:`, `Paths:`), so a title or look text can't inject a heading or a `Word:` line into the register. A bad bug severity becomes a seed, never a refusal or a loss.
4. **Autopilot.** This tightens it: before, it answered every look `seen` and landed it. Now `hold_causes()` holds any open current look, and it can't answer the reconsider line either. SHOWN notes landed by autopilot carry `Sdlc-Landed: by=autopilot` and count toward the change's risk. Nothing that escalated for a risk before stops escalating.
5. **Ledger writes.** `cmd_decisions()` writes `- RISK:` lines from the approver's text under a look line. They're indented, and only `ledger_risk()` matches them, so they can't become a ledger line of their own.

**Low and Info findings:**
- Low: a person's `- SHOWN:` and `fix: <words>` text reaches a patch builder and a public commit message. Both come from the person or from `decision.md`, which is already committed with the change, so this exposes nothing new. The approver's prompt already treats a secret as something that escalates.
- Info: `RISK_RE`, `SHOWN_RE` and `LOOK_BUG_RE` each have a lazy `(.+?)\s*$` or overlapping `[^:]+?\s*:` pattern that can backtrack quadratically. The inputs are short single lines that the approver or the person wrote, so it isn't exploitable.
- NIT: plugins/factory/scripts/landing.py:2283: `_dispose()` decides whether a look is already held by searching for its `look_mark()` anywhere in the `entries.md` text. A look's own text (the approver's) that quotes another look's mark would make a later rerun skip that filing. The trailing colon keeps `D1` from matching `D10`, and a first run writes everything in one go. Matching the mark only at the start of a body line would close this gap {robustness S low}

**What it does well:** every new answer path keeps the person's answer apart from autopilot's. Each parser has a pinned copy in core (`factory_records.py`). Mends are worded so a fix takes one try. Old ledgers still read and are never re-answered.

**What I checked and ran:** I read `intent.md`, `spec.md` (R1 to R17), the gate record `build/round-1.gate.md` (`GATE: PASS`, round scope), and the diffs of `factory.py`, `run_state.py`, `landing.py`, `autopilot.py`, `factory_records.py`, `retro.py`, `sdlc.py`, `board.py`, `approver.md`, `mend.md`, and the decide and land `SKILL.md` files.
- I grepped `parse_trailers` and the `clear` computation, and looked at the path from `cmd_answer` to `autopilot_answer()`.
- One `sed` read of the spec exited 75 because the machine's slots were short, so I read the file with `Read` instead. Every other command ran.
- I ran no tests; the gate's record already shows them green.
