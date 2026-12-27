VERDICT: PASS

## Notes

This round makes the fix I asked for in round 1, as decision D3 approved, and it doesn't break anything round 1 passed.

### Check of what was asked
- **The round 1 Medium (evidence matched as a substring) is fixed.** `train.py` `_fault_refusal()` now strips each `EVIDENCE:` line and refuses it if it is shorter than `EVIDENCE_MIN` (12) characters. It also refuses a line that isn't a whole stripped line of the red tail. The check against the change's own red gates (`own`) also compares whole lines now. `_fault_said()` uses the same rule. A line as short as `FAIL` or `Error`, or a piece of a longer line, can no longer put a red on a change or skip the bisect.
- **An empty line can't match.** `_whole_lines()` can put an empty string in the set, but an evidence line of 12 or more characters can never equal it.
- **The ruling still can't open a patch round under autopilot.** This round changes only what counts as evidence. The loop still checks a ruling before acting on it, and a refused `FAULT` still falls back to the bisect.

### Medium: boilerplate lines still pass (a narrower form of the same weakness)
`train.py:2342-2352`, in `_fault_refusal()`.
- **What still passes.** A whole line that a test runner prints on every red still meets both rules: it is long enough and it is a whole line. Examples are pytest's fixed-width `=== short test summary info ===` and `=== FAILURES ===` banners, or a runner's `Error: Process completed with exit code 1.`
- **When it gets through.** Such a line passes the second test (`line in own`) whenever the named change has any earlier red attempt in its own vouched gate records. A `FAULT` that quotes only boilerplate can then still skip the bisect.
- **Why it isn't a CHANGE.**
  - The attack is much narrower than before: whoever forges the ruling needs a boilerplate line that is also in that change's own earlier reds.
  - The result is the same as in round 1: the wrong change gets the blame, and nothing lands unchecked, because the tip is gated again before any close.
  - D3 asked for exactly whole lines plus a minimum length, and that is what was built.
- **Possible fix, for later.** Require at least one `EVIDENCE:` line that either names a path only that change edits (`_names_path(line, only)`), or isn't found in the red tails of the other live changes. That would make "in its own reds" mean something specific to the change rather than shared boilerplate. This is the person's call; it could be filed as a seed.

### Low (carried over, untouched by this round)
- `_red_tail()` still reads the red record without `vouched()`, as round 1 noted. The round didn't touch it, so I'm not raising it again.

### Done well
- The length check comes before the whole-line check, so the refusal names the actual reason.
- The changed test (`FAIL tests/bb.txt`) still checks the "not in the red" path instead of tripping on the new length rule.
- The builder broke each of the four new checks on purpose, one at a time, and saw the new test fail each time.
- The agent file, the prompt and the README tell the marshal the rule it is now held to. The prompt copy (`marshal-fault.txt`) was re-recorded.

### What I checked and ran
- Read the builder's report (`build/patch-1.md`), the decision, my round 1 review, and `build/patch-1.gate.md`: PASS, scope round, run remotely.
- Read the diff against `4307e5c` for the six paths the round changed, plus `_red_tail()`, `_own_reds()` and `_names_path()`.
- Ran `tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length` alone: 1 passed.
- Did not run the gate.
- I raise no decisions, so `decisions.md` needs nothing from me.
