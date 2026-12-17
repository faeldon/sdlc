VERDICT: PASS

## Notes

- **End-to-end path.** The Approach names no command, so I ran the closest path the change's own tests exercise:
  - `session_calls()` over the rebuilt fixture and over marked one-call streams.
  - The marked call cited through a written evidence record.
  - `unrun_reply()` over the fixture.
- **Round 2's rework.** All 12 cases passed, including the new `Bash` cases:
  - A `Bash` call is refused under each marker alone and under both, and the same error with no marker is still a run with no exit.
  - Cited alone, the marked `Bash` call fails as `CITED_REFUSED`, and an earlier green run of the same command decides. This matches D1 as confirmed.
- **Not rerun.** The rework touched only tests, so I didn't repeat round 1's comparison of the real capture against `HEAD`'s reader.
- **checks.md.** The change has none, so there is no acceptance check to predict.
- **Suite.** I didn't run it. `build/round-2.gate.md` records `./check.sh` green for this round.

## Evidence

```
$ uv run --quiet --group dev pytest -v -p no:cacheprovider tests/test_evidence_record.py::test_session_calls_read_powershell_as_bash tests/test_evidence_record.py::test_a_powershell_run_is_judged_as_a_bash_run tests/test_evidence_record.py::test_a_call_the_stream_marks_as_never_run_is_refused tests/test_evidence_record.py::test_a_hook_s_marked_refusal_reads_as_before tests/test_evidence_record.py::test_a_marked_refusal_is_cited_as_refused_through_the_record tests/test_unrun.py::test_unrun_reply_reads_a_captured_powershell_stream
```
