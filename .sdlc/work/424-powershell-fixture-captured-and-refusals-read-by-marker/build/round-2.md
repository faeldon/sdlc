Round 2 needed no change to the reader. You confirmed D1 as built, so a call the stream marks as never run counts as refused for both shells, and round 2 only adds tests for the `Bash` case (the code reviewer's F1). The 511 touched tests pass and ruff is clean. I didn't run `./check.sh`; the gate does that next. Nothing is committed.

**What decision-1 asked:**
- **D1** was confirmed as built. `plugins/factory/scripts/evidence.py` is unchanged from round 1: `session_calls()` and `_refused()` read the marker whichever shell made the call. A refusal by a hook still reads as it did before this change.
- **D2** you marked seen, so the fixture stays as it was.
- **F1:** until now, nothing tested how a marked `Bash` call reads. I gave the helper that builds the marked one-call streams in `tests/test_evidence_record.py` a choice of shell, defaulting to `PowerShell`. Two tests now also run their cases on `Bash`:
  - `test_a_call_the_stream_marks_as_never_run_is_refused` checks each marker alone and both together. The same error with no marker is still a run with no exit, as before this change.
  - `test_a_marked_refusal_is_cited_as_refused_through_the_record` checks that, cited alone, the call fails as refused rather than as "no exit", and that an earlier green run of the same command decides.
- **Seen failing first:** I temporarily restricted the marker to `PowerShell` in the reader. The `Bash` cases then failed as expected, citing "its last run has no exit (pwsh exited with code 1)". Some `PowerShell` cases failed too, but only because my temporary edit kept state between tests; that says nothing about the reader. I removed the edit, and nothing of it is left in the diff.

**`plan.md`:** it now records D1's meaning: the constraint covers a `Bash` call with no marker, so a marked `Bash` call is refused. It also says round 2 adds the `Bash` tests and changes no code. `notes.md` has nothing new.

One ruff run got exit 75 because the machine had no free slots; the rerun passed.

- BUILT: D1: a call the stream marks as never run is refused for `Bash` as for `PowerShell`; this round adds tests pinning the `Bash` case
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_unrun.py tests/test_modules.py tests/test_nothing_local.py tests/test_metrics.py
$ uv run --group dev ruff check plugins/factory/scripts/evidence.py tests/test_evidence_record.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py tests/test_evidence_record.py
```
