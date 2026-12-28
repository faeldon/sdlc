VERDICT: PASS

I reviewed the diff and the builder's report. I did not run any tests. I relied on the gate record (`build/round-1.gate.md`: PASS, `Scope: round`, exit 0).

The four Outcome bullets are covered by code and by tests that fail without it:
- **A passed gate stays current while only the change folder moves.** `build_hash(root)` hashes the landable paths from `_landing_hashes()`, so the report and `notes.md` no longer count. `test_a_passed_gate_stays_current_while_only_the_change_folder_moves` covers it.
- **A landable edit gates again.** The hash is taken fresh at each `verdicts`, so an edit made after the last snapshot still counts. The edited, added and removed cases of `test_a_code_edit_after_a_passed_gate_gates_again_unsnapshotted` cover it.
- **A green `check` is still taken as the gate.** `take_check()` records `build_hash(root)` on the same terms as before, and `test_a_green_check_is_taken_as_the_rounds_gate` asserts it. A check is still voided by a later edit, as `test_a_check_is_taken_once` shows.
- **A fix after a red gate is always gated again.** A red attempt's `Build:` also takes in the report, and `_gate_state()` compares it the same way. The hash is taken after the run, so a tree the gate itself edited reads as a fix, not a rerun. `test_a_red_gate_is_gated_again_after_a_fix_that_edits_no_code` and `test_a_gate_that_edits_the_tree_is_a_fix_not_a_rerun` cover both.

**Callers and docs.** The only other callers of `build_hash` are the tests, and the builder updated them. Nothing in the landing, the bisect or a patch round's gate calls it, so their freshness rules are unchanged. The factory README is updated to match.

- DECISION: [default: spec] (the builder's) A red attempt also keys on the report and on the tree as the gate left it. I agree with going ahead. The intent's Approach says code only, but without the report a fix that edits no code would loop on `fix` with the fail count never rising. Keeping the record's shape also avoids breaking the hand-gate parity test.
  - OPTION: yes, a red attempt also keys on the report and the post-run tree — no `fix` loop, and the gate record keeps its shape; the intent's "adds nothing" gains one rule
  - OPTION: code only for both verdicts — as the Approach says, but a no-code fix loops on `fix` and a gate that writes into the tree is rerun instead of fixed
  - WHY: the Outcome's "a fix after a red gate is always gated again" cannot hold with code-only keying.

## Notes
- NIT: plugins/factory/scripts/factory.py:5597: `build_hash` now takes `root` and an optional `report`, where it used to take `folder` and `n`. A name like `code_hash` would fit better, but the cost and value are low. {style S low}
- Done well: the red-attempt case is found and handled. The builder also tried a `Report:` record line first, saw the hand-gate parity test fail, and switched to folding the report into `Build:`. The tests show how each one fails.
- I ran no tests myself.
