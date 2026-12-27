VERDICT: PASS

D3 does what the spec says. An `EVIDENCE:` line counts only as a whole, stripped line of the red output that is at least 12 characters long, in both `_fault_refusal()` and `_fault_said()`. I found nothing that needs changing.

## Notes
- **Reading `checks.md`:** I read the three checks and ran none of them.
  - **`marshal-goal`:** I expect it to pass. All six required sentences are still in `agents/marshal.md`. I confirmed that with a read-only grep that mirrors the check's phrase search.
  - **`marshal-docs`:** I expect it to pass. The round only rewrapped the README paragraph. The check's strings (the `marshal` agents-table row, the models and landing wording, the `agent --task marshal` phrase, the `runs/marshal-<k>` names) sit outside the edited lines. The land `SKILL.md` and `resume.md` were not touched in this round.
  - **`round-diffs-cite-d1`:** I expect it to pass. `_round_diffs()`'s docstring is outside the hunks this round changed.
- **Diff noise:** `git diff <base>` also lists deleted `.sdlc/work/596-…` files and other whole-file changes. Those are the change folder and earlier-round work in the tree, not part of this round. I reviewed only the six paths named.
- **Gate:** `build/patch-1.gate.md` is `GATE: PASS` (`./check.sh --round --remote`, exit 0). I did not run the gate again.

## Evidence
I read `build/patch-1.md`, the `train.py` and README diffs, and `checks.md`.

The new rule is in the code:
- `EVIDENCE_MIN = 12` and `_whole_lines()` are new.
- `_fault_refusal()` refuses a stripped line under 12 characters. It also refuses a line that isn't a whole line of the red output, and it matches earlier own-red evidence by whole lines too.
- `_fault_said()` applies the same length floor and whole-line match.

The marshal's agent file, the prompt and the README all state the rule to the model, without the number.

I ran `pytest -q -p no:xdist tests/test_train.py -k "fault or evidence"`. It passed with 11 passed and 418 deselected, exit 0. That covers `test_fault_evidence_is_a_whole_line_of_its_length` and the other fault tests, including the changed `test_a_fault_quoting_a_line_not_in_the_red_still_bisects`.

I ran only named tests, not the whole suite. The grep over `agents/marshal.md` printed no "missing" line. A grep for "whole line" found the new wording in both `agents/marshal.md` and `prompts/marshal.md`.
