DECISION: READY

**Why:** All three reviewers passed round 1. The Outcome's four bullets are built and tested. A passed gate stays current when only the report changes, and a code edit with no new snapshot makes it due again. A green `check` is still taken as the gate, and a fix after a red gate is always gated again. The one departure from the Approach is the red-attempt keying in D1 and D2. The intent's Outcome requires it, and the builder and the code reviewer both explain why.

**Open items:**
- None. The two NITs (the `build_hash` name, the README paragraph wrap) are low-value style notes, and `notes.md` doesn't exist.

**Decisions to confirm:**
- SETTLED: D1: The Outcome's "a fix after a red gate is always gated again" settles it. Code-only keying would loop on `fix` whenever a fix edits no code. The code reviewer confirmed the red-attempt tests (`test_a_red_gate_is_gated_again_after_a_fix_that_edits_no_code` and `test_a_gate_that_edits_the_tree_is_a_fix_not_a_rerun`), and the behaviour reviewer ran the gate tests green.
- SETTLED: D2: This is the code reviewer's agreement with D1 and rests on the same Outcome bullet. The record keeps its shape, so the hand-gate parity test passes, and no contract changes beyond what the `Build:` digest is computed from, which the intent's Contracts already names.

**What the person should see at the landing:**
- SHOWN: A red attempt's `Build:` also hashes the report and the post-run tree, so the intent's "adds nothing" gains one rule — it departs from the Approach's "code only", for the reason in D1 and D2.
- SHOWN: A gate record hashed the old way reads stale once, so any change in flight is gated once more — the intent names this under Downstream.

**For the person at ship:**
- Look first at `plugins/factory/scripts/factory.py`: `build_hash()`, `_gate_state()`, `take_check()` and `cmd_gate()`. Then see `run_state.py` and the README's gate paragraph.
- The change touches no published interface. The records ledger contract is the one the intent's Contracts names, and only the `Build:` digest's inputs change.

- IMPACT: patch — the factory skips a round gate on code it has already passed, and nothing anyone holding the previous release must do changes.
