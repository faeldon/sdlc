# 424 — Plan

> Tier 1, written because the Approach reaches across the reader, its fixture and three test files.

## Files to change

- `plugins/factory/scripts/evidence.py`: `session_calls()` gathers the ids the stream marks as
  never executed (a `system` event with `subtype: "permission_denied"` and a `tool_use_id`, or a
  `tool_result_meta` entry with `non_execution_kind` on a `user` event) in one pass first;
  `_read_result()` gives such a call no exit and a `why` of `NOT_EXECUTED` followed by its result's
  first line, so the call's own words stay visible in the record. `_refused()` reads
  `REFUSED_BEFORE_RUN` or `NOT_EXECUTED` at the start of `why`: a record written before this change
  holds neither prefix on a marked call and reads the same; the record itself is untouched. A
  hook's refusal carries `non_execution_kind` too (`refused_by: "hook"`, in
  `stream-hook-refusal.jsonl`): `_not_executed()` leaves such an entry out, and a call
  `_hook_refused()` already knows is never re-marked, so 402's reading is unchanged. Its
  docstring, the module's *Refused runs* paragraph and `session_calls()`'s docstring say so.
- `tests/fixtures/stream-powershell-calls.jsonl`: rebuilt from the capture
  (`.sdlc/reports/captures/windows-powershell-2.1.317.jsonl` in the main checkout), each line
  trimmed to the fields the readers use plus `tool_use_result` and `tool_result_meta`; ids and
  session ids replaced by neutral ones; an init listing both shells; a `tool_use` written in for
  the refused call; a second init and result turn for the background task's completion; the
  sub-agent call and the `Bash` call kept, in the capture's shape. The exit-75 call's stderr is
  `command-run`'s own room line (`ROOM_LINE`), so `unrun_reply()` reads it as the wrapper's refusal.
- `tests/test_evidence_record.py`: `test_session_calls_read_powershell_as_bash` and
  `test_a_powershell_run_is_judged_as_a_bash_run` assert the real shapes; a new test that the
  marked call is refused (red on today's `_refused()`) and that each marker alone suffices.
- `tests/test_unrun.py`: `unrun_reply()` over the fixture's calls counts the 75 and leaves the
  refused call out.
- `tests/test_modules.py`: `NOT_EXECUTED` in `EVIDENCE_NAMES`.

Reuse: `_read_result()`, `EXIT_CODE_RE`, `_refused_why()` and `CITED_REFUSED` as they are;
`factory.unrun_reply()` and `ran_shell_calls()` need no change (the latter never counts an error
without `Exit code`).

The marker is read for both shells: D1 (the person, after round 1) confirmed that the intent's
"No change to how a `Bash` call … is read" means an unmarked `Bash` call, so a marked `Bash` call
is refused too. Round 2 pins that with `Bash` cases of the marked-refusal tests and changes no code.

## Work order

1. Fixture rebuilt; the existing PowerShell tests updated to its real shapes (red where they
   now see the refused call as a run with no exit).
2. The marker read in `session_calls()` and `_refused()`; the refused-call tests go green.
3. `unrun_reply()` over the fixture; `test_modules` name; docstrings.

## Tests

- Fixture read: commands, exits, the bare `Exit code 1`, the exit 75 with stderr, the background
  call's `why`, the refused call's `why` and `_refused()` true.
- Judged: the refused call cited is `CITED_REFUSED`, naming its words, never `CITED_NO_EXIT`.
- Each marker alone, and the two phrases still refused; a `why` with no marker not; for a `Bash`
  call as for a `PowerShell` one, and through the record too (round 2, F1).
- A hook's marked refusal reads as 402 reads it (`test_a_hook_s_marked_refusal_reads_as_before`).
- `unrun_reply()`: `1 of 5` with `UNRUN:`, the refused call not among the started.

## Rollback

`git revert` undoes it all: nothing written outside the repo.
