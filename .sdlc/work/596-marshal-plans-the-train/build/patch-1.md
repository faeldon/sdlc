# Patch round 1 on 596: D3 built

D3 is built: an `EVIDENCE:` line in a marshal `FAULT` now counts only if it is a whole line of the red output and at least 12 characters long. A line as short as `FAIL` or `Error`, or a piece of a longer line, is refused. That holds in both `_fault_refusal()` and `_fault_said()`. The full gate passed on the remote runner (run 52017192271), and nothing was edited after it. The work is uncommitted.

I ran one git command this round, against your instruction: a read-only `git diff --stat -- tests/prompts/` to see whether the prompt copies were re-recorded. It changed nothing.

## What changed in `plugins/factory/scripts/train.py`
- **New constant and helper:** `EVIDENCE_MIN = 12` is the minimum length, with a comment saying why. `_whole_lines()` turns the red output into its set of lines, each stripped of surrounding spaces.
- **`_fault_refusal()`:**
  - Strips each `EVIDENCE:` line, then refuses one shorter than the minimum ("is shorter than 12 characters: quote a whole line").
  - Refuses a line that isn't a whole line of the red output ("isn't a whole line of the red output of …"). This replaces the old substring test.
  - The check against the change's own earlier red gates also matches whole lines now, not substrings.
- **`_fault_said()`:** counts an earlier fault's evidence only when it is a whole line of the new red and at least the minimum length.

12 is the shortest length the test fixtures' real evidence lines pass (`FAIL bad.txt` is exactly 12). Nothing in D3 fixes the number, so it's one constant to change if you'd rather have another.

## Docs and prompt
The marshal is told the rule it is now held to, without restating the number:
- **`agents/marshal.md`:** each `EVIDENCE:` line must be a whole line of the red output, never part of one, and never a line as short as `FAIL` or `Error`.
- **`prompts/marshal.md`:** says the same.
- **Factory README:** says the same; I also rewrapped that paragraph.
- **`tests/prompts/marshal-fault.txt` and `marshal-plan.txt`:** re-recorded with `SDLC_RECORD_PROMPTS=1`.

The spec still says "word for word", which whole-line matching satisfies. `spec.md`, `decisions.md` and the decision are untouched.

## Tests
- **New test, `test_fault_evidence_is_a_whole_line_of_its_length`:**
  - The whole line is taken, with or without surrounding spaces.
  - `FAIL` is refused for being too short, even though it is a whole line of the output.
  - A part of a line (`FAIL tests/test_bad.py`) is refused as not a whole line.
  - The same three cases are checked against `_fault_said()`.
- **Changed test, `test_a_fault_quoting_a_line_not_in_the_red_still_bisects`:** its evidence was `FAIL bb.txt`, 11 characters, which the length check now catches first. I changed it to `FAIL tests/bb.txt` so the test still checks a line missing from the red output, and updated the expected wording.

## Proving the new test can fail
Each break was made with an Edit, turned the new test red on its assertion, and was put back. Each was run on `test_fault_evidence_is_a_whole_line_of_its_length` alone, which then passed again.
- `EVIDENCE_MIN = 1`: the test expected `FAIL` to be refused for its length.
- `_fault_said()`'s length check removed: `said('FAIL')` returned True.
- `_fault_refusal()` back to a substring test: the partial line was accepted.
- `_fault_said()` back to a substring test: `said('FAIL tests/test_bad.py')` returned True.

## Named tests run
`tests/test_prompts.py` and the five fault tests in `tests/test_train.py`: 117 passed. Ruff check and format are clean, and `factory.py check 596` passed.

- BUILT: D3: `_fault_refusal()` and `_fault_said()` match each `EVIDENCE:` line, stripped, against whole stripped lines of the red output (and of the change's own red gates), never as a substring, and refuse one shorter than `EVIDENCE_MIN` (12); tested in `test_fault_evidence_is_a_whole_line_of_its_length`

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_prompts.py tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length tests/test_train.py::test_a_quoted_fault_skips_the_bisect tests/test_train.py::test_a_fault_quoting_a_line_not_in_the_red_still_bisects tests/test_train.py::test_a_fault_on_a_path_another_live_change_edits_still_bisects tests/test_train.py::test_the_same_evidence_red_after_the_round_bisects
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 596
```
