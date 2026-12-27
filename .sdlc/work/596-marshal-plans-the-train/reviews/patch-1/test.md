VERDICT: PASS

D3's rule is that an `EVIDENCE:` line must be a whole line of the red output and at least 12 characters long. It is implemented in both `_fault_refusal()` and `_fault_said()`, and each part has a test that fails without it.

The diff against the base commit lists `agents/marshal.md`, `prompts/marshal.md` and `tests/prompts/marshal-fault.txt` as deleted. That is because the worktree holds them as untracked files, so I read them in place. All three carry the whole-line wording.

- **Whole-line match:** `test_fault_evidence_is_a_whole_line_of_its_length` covers the whole line (padded or not), `FAIL` refused as too short, and `FAIL tests/test_bad.py` refused as a part of a longer line. It runs each case through both `_fault_refusal()` and `_fault_said()`.
- **Can it fail:** the builder's report shows four breaks, each turning the new test red:
  - `EVIDENCE_MIN` set to 1.
  - The length check removed from `_fault_said()`.
  - `_fault_refusal()` back to a substring test.
  - `_fault_said()` back to a substring test.

  I did not rerun them.
- **Changed test:** the evidence in `test_a_fault_quoting_a_line_not_in_the_red_still_bisects` went from `FAIL bb.txt` (11 characters) to `FAIL tests/bb.txt`, so it still checks a line missing from the red output. Its expected wording is updated to match.
- **Agent text:** `agents/marshal.md`, `prompts/marshal.md`, the factory README and `tests/prompts/marshal-fault.txt` all say the same rule. `tests/test_prompts.py` ran in the builder's named run.
- **Gate:** `build/patch-1.gate.md` shows `GATE: PASS` (`./check.sh --round --remote`, attempt 1).

## Notes
- NIT: plugins/factory/scripts/train.py:2328: the own-red check (`line in own`) now matches whole lines, but no test isolates it. `test_fault_evidence_is_a_whole_line_of_its_length` mocks `_own_reds` to an empty list, and the existing README.md test only covers the refusal case. {tests S low}
- Checks in `checks.md`: none concern the evidence rule.
- Tests I ran: none. I relied on the gate record and the builder's reported run of 117 passed.
