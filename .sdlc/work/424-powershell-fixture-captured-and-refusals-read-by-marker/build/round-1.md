The PowerShell fixture is now built from the real Windows capture. A call Claude Code refuses before it runs is now read as refused, so a citation of it gets "the harness refused every run of it before it started" instead of "its last run has no exit". The last run of the touched tests passed (488), and ruff is clean on the four changed Python files. I didn't run `./check.sh`; the gate does that next. Nothing is committed.

I wrote a short `plan.md` even though this is Tier 1, because the change touches the reader, its fixture and three test files.

**The fixture** (`tests/fixtures/stream-powershell-calls.jsonl`) is rebuilt from the capture's lines:
- It holds a green call, a red call that is just `Exit code 1`, an exit 75 with stderr, and a background call with the real long trailer and Windows path. Each result keeps its `tool_use_result` and `tool_result_meta` as captured.
- It also holds the refused call's `permission_denied` event and result as captured, with a `tool_use` line I wrote in for it.
- Ids and session ids are replaced with neutral ones, and `<home>` is kept.
- Three things are not in the capture and are written by me in its shape:
  - the init lines listing both shells and the second init and result turn (the capture has neither);
  - the sub-agent call and the `Bash` call, kept so the existing "left out" and ordering checks still apply.
- I replaced the exit-75 call's captured stderr with `command-run`'s real room line. That way `unrun_reply()` actually reads it as a refusal for room; the captured text wasn't that line, so it would never have matched.

**The reader** (`plugins/factory/scripts/evidence.py`):
- `session_calls()` now collects the ids the stream marks as not run: a `permission_denied` event, or `non_execution_kind` in a result's `tool_result_meta`. Such a call gets no exit and a `why` of `Claude Code never ran it: ` (a new constant, `NOT_EXECUTED`) followed by its own first line, so its words stay visible.
- `_refused()` accepts that prefix as well as the two auto-mode phrases. Records written before this change read the same.
- A hook's refusal carries `non_execution_kind` too (marked `refused_by: "hook"`), which the first version of the fix wrongly turned into a harness refusal. Four existing hook tests caught it. Hook-marked entries are now skipped, and a call `_hook_refused()` already knows is never re-marked, so a hook's refusal reads as it did before this change.
- The docstrings and the module's *Refused runs* paragraph say all this. `tests/test_modules.py` lists the two new names.

**Tests added or changed:**
- `test_session_calls_read_powershell_as_bash` asserts the real shapes, including the refused call being refused with its own words.
- `test_a_powershell_run_is_judged_as_a_bash_run` now expects the refused call cited to fail as refused.
- `test_a_call_the_stream_marks_as_never_run_is_refused`, run with each marker alone and with both, checks that the same error with no marker reads as before.
- `test_a_hook_s_marked_refusal_reads_as_before` checks the hook carve-out.
- `test_a_marked_refusal_is_cited_as_refused_through_the_record` writes the marked call to a record, reads it back, and checks it is still refused and that an earlier green run decides.
- `test_unrun_reply_reads_a_captured_powershell_stream` checks `unrun_reply()` gives "1 of 5 commands refused for room": the refused call is left out of the started calls.
- Seven of these tests failed for the reason the intent describes before the fix (`unrun_reply` said "1 of 6"; the citation failed as "its last run has no exit"). The `portable` mark is kept where the old tests had it.

The machine's slots were often full, so several commands returned exit 75 without running and I ran them again. Nothing was added to `notes.md`.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_unrun.py tests/test_modules.py tests/test_nothing_local.py tests/test_metrics.py
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_unrun.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py tests/test_unrun.py tests/test_modules.py
```
