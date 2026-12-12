VERDICT: CHANGES

- CHANGE: tests/test_archive.py: close starts the idle split at `max(first, opened)` (`scripts/closing.py`, `_lead_line()`), and no test would fail without it. Every idle fixture opens at 09:00, before the first run at 10:00. Add a case to `test_close_splits_a_factory_changes_idle` opened at `2026-10-01T10:25Z` with the `IDLE_ASKED` dialog (10:22 to 10:25), asserting `idle=10`, `idle_asked=0`, `idle_decide=5`, `idle_gate=2`, `idle_slot=1` and `idle_rest=2`. Without the clamp, the dialog from before `opened` is counted as idle (R1, R4).
- PREEXISTING: tests/test_adoption.py:423: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config, so with `commit.gpgsign=true` close's commit can't find `gpg` on the test's narrowed PATH and the test fails.

## Notes

- NIT: tests/test_metrics.py:2139: `test_every_lead_cause_field_is_documented` searches all of REFERENCE.md, but R11 names its *Metrics* section; cut the text to that section first {tests S low}
- NIT: tests/test_retro.py:3022: the `_lead_text(plain) == _lead_text(before)` assert compares an empty `idle_causes` with a missing one, which render alike; assert the expected sentence text instead {tests S low}

**Requirement coverage.** Each of R1–R7 and R9–R11 has a test that depends on the new code. The one gap is the clamp above.

| Requirement | What the tests cover |
|---|---|
| R1 | Overlapping causes, capped untimed seconds, zero idle, and the sum against `lead_time()`'s `idle`. |
| R2 | Field order, cumulative rounding, and the line without `idle`. |
| R3 | First row, zero-length gap, row without times, later rounds, landing and hand gates, and task names checked against `factory.py`. |
| R4–R6 | Real records on a scratch branch with exact values, the by-hand, no-events, transcripts and git cases, and a raising reader called twice. |
| R7 | `gate` is capped before `slot`, and the `HAND_GATE` fixture's `Seconds:` line shows up as `wait_gate`. |
| R8 | This is an "unchanged" requirement. Its test passes on the old code by design and would fail if a cause field entered `LEAD_PARTS`. |
| R9–R10 | Older and newer ready splits mixed, partial idle lines, empty results, and `(of 1)` on `gate`. |

**checks.md.** The change has none, and no requirement needs one.

**Gate record** (`build/round-1.gate.md`, `GATE: PASS`, `Scope: round`):
- Attempt 1 failed with `1 failed, 5004 passed, 61 skipped in 1288.25s (0:21:28)`. That was the gpg failure filed above.
- Attempt 2 has `Verdict: PASS` and `Exit: 0`. Its kept output tail has no pytest count.

**What I ran:** `uv run --group dev pytest -q tests/test_metrics.py tests/test_modules.py tests/test_retro.py tests/test_archive.py -k "idle or ready_split or ready_causes or lead_trailer or answer_tasks or round_gates or decide_waits or every_lead_cause or lead_shares or ready_wait"` gave `19 passed, 846 deselected in 34.38s`. The clamp finding comes from reading the code and fixtures, since I didn't edit the code to try it.
