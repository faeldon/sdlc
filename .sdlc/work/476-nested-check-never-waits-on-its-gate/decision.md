DECISION: ESCALATE

**Why:** The fix is correct and tested. Under `strict`, `take_plan()` now lets a ticket ahead that is waiting on cores claim nothing, in both `factory.py` and the pinned `factory_records.py` copy. All three round-1 reviewers returned PASS, and the gate is PASS. The 2026-12-19 incident is rebuilt through the real `machine_slots()`. The check is admitted at once, and the gate starts after the command's hold ends. The decision is ESCALATE only because two open defaults are tagged scope, and I may not settle or confirm those.

**Open items:**
- No CHANGE items are open. The two NITs (wrap the new README sentence, from the code and docs reviewers) are cosmetic.

**Decisions to confirm:**
- SETTLED: D1: The intent's Outcome says "as a ticket ahead that couldn't start claims nothing". The code reviewer confirmed that skipping only the turn would leave the check 3 slots and keep the deadlock, and the rebuilt incident test passes only with the claims-nothing rule.
- ESCALATED: D2: The builder tagged it as scope. It widens the skip from the Outcome's literal "fit gate" to any ticket waiting on `cpu`, an agent command included, and only the person decides a scope widening. The builder and the code reviewer both favour the wider rule, since an agent command waiting on cores can't start before the check either.
  - OPTION: any ticket waiting on `cpu` — one rule; an agent command that can't start doesn't hold back the check its session waits on (the default)
  - OPTION: fit gates only — the Outcome's literal wording; a nested check could still wait behind an agent command that waits on cores
  - WHY: what can't start shouldn't hold back the check its session is waiting on, whatever kind of step it is
- SETTLED: D4: It restates D1 as the code reviewer's agreement, and the spec's Outcome and the rebuilt incident test settle it as for D1.
- ESCALATED: D5: It restates D2 as the code reviewer's agreement and carries the same scope tag, so the person's answer to D2 settles it.
  - OPTION: any ticket waiting on `cpu` — one rule (the default)
  - OPTION: fit gates only — the Outcome's literal wording
  - WHY: what can't start shouldn't hold back the check its session is waiting on

**Other reasons to escalate:** None. D3 is already ticked, and nothing else is open.

**Shown at the landing:**
- SHOWN: The second half of the Approach (`_cpu_busy()` and `_waiting_cores()`) needed no code. `machine_slots()` already skips the cores check for a step with `held > 0` (since 366), and `test_a_nested_check_never_waits_on_cores` pins it. The intent's open question (how a check finds its own session's hold) therefore needs no answer.
- SHOWN: The tests are in `tests/test_machine.py`, not `tests/test_gate_queue.py` as the intent listed, because the `take_plan()` tests live there.

**For the person at ship:** Look first at `take_plan()`'s `strict` branch in `plugins/factory/scripts/factory.py` and its pinned copy in `scripts/factory_records.py`, then the new README sentence near line 397. No published interface changes, and the change adds no setting.

- PERSON: Nothing beyond the gate.

- IMPACT: patch — a nested check no longer deadlocks with a gate waiting on cores, and nothing else changes for anyone.

**Undone items:** `notes.md` doesn't exist, so there are none.
