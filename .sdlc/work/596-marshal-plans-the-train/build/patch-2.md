# Patch round 2 on 596: D3 already in the code, no edits this round

D3 was already built in patch round 1 and is still in the tree. Round 1 stopped only because the behaviour reviewer's reply couldn't be read ("the behaviour reply still won't read after its mend"). Its four reviews (behaviour, code, security, test) had all said `VERDICT: PASS`. So I changed nothing this round: I re-ran the D3 tests and the full gate on the tree as it stands, and both passed. I ran no git command.

## What the code does for D3 (`plugins/factory/scripts/train.py`)
- **`EVIDENCE_MIN = 12`** is the shortest an `EVIDENCE:` line may be once stripped. `_whole_lines()` turns a red output into its set of stripped lines.
- **`_fault_refusal()`:**
  - Strips each `EVIDENCE:` line, then refuses one shorter than the minimum ("is shorter than 12 characters: quote a whole line").
  - Refuses a line that isn't a whole line of the red output ("isn't a whole line of the red output of …"), never matching a substring.
  - The check against the change's own earlier red gates also matches whole lines.
- **`_fault_said()`:** counts an earlier fault's evidence only when it is a whole line of the new red and at least the minimum length.
- **The marshal's agent file, its prompt and the factory README** tell it that each `EVIDENCE:` line must be a whole line of the red output, never part of one, and never a line as short as `FAIL`. The recorded prompt copies match the new wording.

## Tests
- **`test_fault_evidence_is_a_whole_line_of_its_length`** checks both `_fault_refusal()` and `_fault_said()`:
  - the whole line is taken, with or without surrounding spaces;
  - `FAIL` is refused for its length, even though it is a whole line of the output;
  - a part of a line, `FAIL tests/test_bad.py`, is refused.
- **`test_a_fault_quoting_a_line_not_in_the_red_still_bisects`** now quotes `FAIL tests/bb.txt`, so the length check doesn't catch it before the whole-line check.
- **Proof that the test can fail** was done in round 1, and that code is unchanged:
  - `EVIDENCE_MIN` set to 1;
  - the length check removed from `_fault_said()`;
  - each function put back to a substring test.

  Each break turned the test red on its assertion, and each was restored.

## Runs this round
- `tests/test_prompts.py` and the five fault tests: 117 passed.
- Ruff check and format are clean.
- `factory.py check 596` passed on the remote gate (run 52020563153).

- BUILT: D3: `_fault_refusal()` and `_fault_said()` match each `EVIDENCE:` line, stripped, against whole stripped lines of the red output (and of the change's own red gates), never as a substring, and refuse one shorter than `EVIDENCE_MIN` (12); tested in `test_fault_evidence_is_a_whole_line_of_its_length`

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_prompts.py tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length tests/test_train.py::test_a_quoted_fault_skips_the_bisect tests/test_train.py::test_a_fault_quoting_a_line_not_in_the_red_still_bisects tests/test_train.py::test_a_fault_on_a_path_another_live_change_edits_still_bisects tests/test_train.py::test_the_same_evidence_red_after_the_round_bisects
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 596
```
