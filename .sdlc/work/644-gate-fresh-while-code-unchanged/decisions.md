# Decisions

- [x] D1 (builder round 1, default): Should a red gate attempt also key on the builder's report, and on the tree as the gate left it? Going ahead with yes. → settled by the approver: The Outcome's "a fix after a red gate is always gated again" settles it. Code-only keying would loop on `fix` whenever a fix edits no code. The code reviewer confirmed the red-attempt tests (`test_a_red_gate_is_gated_again_after_a_fix_that_edits_no_code` and `test_a_gate_that_edits_the_tree_is_a_fix_not_a_rerun`), and the behaviour reviewer ran the gate tests green.
  - OPTION: yes — a fix that edits no code is gated again, and a gate that writes into the tree sends a fix; the intent's "adds nothing" gains this one rule
  - OPTION: code only for both verdicts — as the intent's Approach says; a no-code fix loops on `fix` without end, and a gate that writes into the tree is rerun instead of fixed
  - WHY: the Outcome says a fix after a red gate is always gated again, and keying on code alone breaks that whenever a fix edits no code
  - REASON: spec
- [x] D2 (code round 1, default): (the builder's) A red attempt also keys on the report and on the tree as the gate left it. I agree with going ahead. The intent's Approach says code only, but without the report a fix that edits no code would loop on `fix` with the fail count never rising. Keeping the record's shape also avoids breaking the hand-gate parity test. → settled by the approver: This is the code reviewer's agreement with D1 and rests on the same Outcome bullet. The record keeps its shape, so the hand-gate parity test passes, and no contract changes beyond what the `Build:` digest is computed from, which the intent's Contracts already names.
  - OPTION: yes, a red attempt also keys on the report and the post-run tree — no `fix` loop, and the gate record keeps its shape; the intent's "adds nothing" gains one rule
  - OPTION: code only for both verdicts — as the Approach says, but a no-code fix loops on `fix` and a gate that writes into the tree is rerun instead of fixed
  - WHY: the Outcome's "a fix after a red gate is always gated again" cannot hold with code-only keying.
  - REASON: spec
