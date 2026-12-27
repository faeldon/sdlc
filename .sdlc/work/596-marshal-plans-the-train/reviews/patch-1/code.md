VERDICT: PASS

## Notes
- The prompt-copy checks are fine. `agents/marshal.md` and `prompts/marshal.md` now state the whole-line rule. `tests/prompts/marshal-fault.txt` carries the new wording (it has "whole line" once). Those files are untracked, so the diff against the base commit shows them as deleted. I read them in the worktree instead.
- `_fault_refusal()` and `_fault_said()` both use the same `_whole_lines()` set and the same `EVIDENCE_MIN`. The earlier substring test is gone from both. The check against the change's own red gates also matches whole lines.
- `test_fault_evidence_is_a_whole_line_of_its_length` covers the whole line, the line with surrounding spaces, a too-short line and a part of a line. It runs each case through both functions. The builder's report says each of four deliberate breaks turned it red.
- The evidence lines in the real-reply fixtures already pass the 12-character minimum, and the builder changed one fixture line (`FAIL bb.txt`, 11 characters) to `FAIL tests/bb.txt` so its test still checks a line missing from the output.
- NIT: plugins/factory/scripts/train.py:2551: another `_own_reds()` use outside D3's two functions. I didn't check whether it needs the same whole-line rule; it isn't an `EVIDENCE:` check, so it probably doesn't. {robustness S low}
- I ran no tests or commands. I relied on the builder's report of 117 passed, ruff clean and the remote gate green. I did not re-run the gate.
