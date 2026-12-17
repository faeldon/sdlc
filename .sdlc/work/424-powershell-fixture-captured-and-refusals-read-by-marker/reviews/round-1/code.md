VERDICT: PASS

- DECISION: [default] The intent's Outcome reads any call the stream marks as not executed as refused, but its Constraints say "No change to how a `Bash` call … is read". As built, a `Bash` call with a `permission_denied` event or a non-hook `non_execution_kind` changes too: it used to be a run with no exit, and is now no run, so an earlier green run of the same command decides. I'm assuming that is intended and that the constraint means unmarked `Bash` calls.
  - OPTION: both tools, as built — one rule for one stream marker, matching the Outcome's "a call the stream marks"; a permission-denied `Bash` call after a green run no longer stops a citation
  - OPTION: `PowerShell` only — keeps the constraint literally; the same harness refusal would be judged differently by shell
  - WHY: the Outcome and the Approach are tool-agnostic, and a call that never executed is no run whichever tool asked for it

## Notes

- NIT: tests/test_evidence_record.py:1545: every marked-refusal unit stream (`_marked`) is a `PowerShell` call, so nothing pins how a marked, non-hook `Bash` call reads, the one case where the change touches `Bash`; one parametrised `Bash` case would pin it {tests S low}

**Done well**
- The fixture follows the real capture. I compared the green, bare `Exit code 1`, background and refused lines with the capture file: shapes, `tool_use_result` and `tool_result_meta` match. The exit 75's stderr is deliberately replaced with `command-run`'s room line, as the plan says.
- Each marker is tested on its own and together, with an unmarked control. The hook exclusion is tested with both the hook's words and plain words, and one test goes through the written record so the persisted `why` is covered.
- A record written before the change has no `NOT_EXECUTED` prefix, so it reads as it did, and no record is rewritten.

**Ran**
- Read `build/round-1.gate.md`: `./check.sh` passed, exit 0.
- `uv run --group dev pytest -q tests/test_evidence_record.py -k 'powershell or marked or marks or hook' tests/test_unrun.py::test_unrun_reply_reads_a_captured_powershell_stream`: 12 passed.
