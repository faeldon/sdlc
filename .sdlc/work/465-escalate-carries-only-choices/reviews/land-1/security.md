VERDICT: PASS

## Notes

**What the landing round changed.** The rebase onto `b70b1896` had conflicts only in `docs/REFERENCE.md` (`runs/land-resolution`, `build/land-1.md`), and those are prose. The code is the same as round 1, where security passed. So I reviewed the whole diff again, looking mainly at whether it still works correctly with the changes main gained since round 1: 457 (one action row and drawer), 463 (owed deploy steps) and 464 (the Machine strip).

**Trust boundaries, with STRIDE applied to each:**

1. **Approver output in `decision.md` (`- SHOWN:`, `- RISK:`, `- PERSON:`, `## Reconsider the approach`).**
   - **Tampering and elevation:** a SHOWN line is never a reason or a ledger line, and it raises the `shown` signal (`landing.py` `land_signals()`). A batch holding one therefore can't pass itself under `--by auto`.
   - An ESCALATE made only of SHOWN lines is `NO_REASON`. A look with no readable risk is a worded `no-risk` problem under the `no-reason` mend (`run_state.unreasoned()`), so SHOWN can't be used to slip past escalation.
2. **SHOWN text and the look filings go into the landing commit message.** Each line is written as `- <text>`, and the text is joined from `splitlines()`. So no injected line can start with `Sdlc-` and forge an `Sdlc-Landed: by=person` trailer.
3. **The person's `file as …` answers become entries held in `entries.md`.**
   - `look_filings()` takes only lines with `decided_by == "person"`.
   - Titles are single lines placed after a fixed `## [id] [kind] ` prefix. Every body line opens with fixed text (`Filed when …`, `Found by …`, `See …`, `Severity:`, `Paths:`), so nothing can inject a heading or a `Word:` line.
   - Filing goes through close's commit, never a register edit on the branch.
4. **Autopilot.**
   - `autopilot_answer()` refuses a look (`AUTOPILOT_LOOKS`) and the reconsider line (`AUTOPILOT_RECONSIDERS`, through `is_reconsider()`), checked before the blocking-option path. Without that order it would have answered the reconsider line's first option, `restart`.
   - `hold_causes()` holds any open look. This is stricter than before, when it answered every look `seen` and landed.
   - If a reviewer's `- DECISION:` text were filed as an approver line by mistake, it could only make autopilot refuse more, never less.
5. **Core and the board.**
   - `needs_of()` now emits `decide D<n>` and `restart it: /sdlc-factory:build NNN`. The `NNN` comes from the record's own id, and the board still builds nodes with `textContent`.
   - Main's new `yours()` (from 457) reads `ESCALATION_NEEDS`, which doesn't list `restart it: `. A card whose person chose a restart still has a need, so `answered()` is false and the card falls to the `other` state, showing `needs_of()`'s own words. It never shows "Escalated, answered · land it", so the person isn't steered to land a change they asked to restart.
   - `loop_state()` leaves the reconsider line out of `pending`, but `hold_causes()` still holds it.

**Low and Info:**
- Low (carried from round 1, nothing new): the person's `fix: <words>` and the approver's SHOWN text reach a patch builder and a public commit message. Both are already committed with the change, and a secret is still something the approver escalates.
- Info: `RISK_RE`, `SHOWN_RE` and `LOOK_BUG_RE` have lazy groups that can backtrack. They only read short single lines written by the approver or the person, so this isn't exploitable.
- NIT: scripts/board.py:702: `ESCALATION_NEEDS` (from 457, brought in by the rebase) still lists `"acknowledge "`, which `needs_of()` no longer emits since this change. Drop it, and decide whether `"restart it: "` belongs there or in the `other` state on purpose {refactor S low}

**What it does well:** the person's answers stay separate from autopilot's on every new path. Each new parser has a pinned copy in `factory_records.py`. Old ledgers still read.

**What I checked and ran:**
- Read: `intent.md`, `spec.md` (R1–R17), `decisions.md`, `build/land-1.md`, `runs/land-resolution`, my round-1 review, and `build/land-accept.md` (attempt 3 PASS by the train).
- Diffs: `landing.py`, `autopilot.py`, `run_state.py`, `board.py` and `sdlc.py`, all against `b70b1896...HEAD`.
- In `factory.py`: `autopilot_answer()`, `is_reconsider()`, `restart_answered()`, `LOOK_CHOICES`, `ledger_risk()` and the new regexes. In `board.py`: `yours()`.
- Grepped for any leftover `acknowledge` or `LOOK_SEEN` reader.
- There is no `build/land-1.gate.md` in the folder; the last gate record I found is `build/round-1.gate.md` (`GATE: PASS`, round scope). I ran no gate or tests.
