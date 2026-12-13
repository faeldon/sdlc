VERDICT: PASS

## Notes

**Scope of this round.** In round 1 I passed the change with no CHANGE lines, so this round I reviewed only the files the rework touched.
- **Tests (`test_archive.py`, `test_board.py`, `test_gate_queue.py`, `test_machine.py`, `test_retro.py`):** each new test does its work in the fixture's own temp repo and git common dir. None reaches a network or writes outside those.
- **`test_reading_the_machine_opens_no_slot_lock`:** it replaces `os.open` through `monkeypatch` and restores it in a `finally`, so nothing leaks into other tests. It also checks the read-only claim I accepted in round 1: reading the machine opens no slot lock.
- **`factory.py` and `landing.py`:** the only change is the wording of the expired-wait refusal, from "nothing was recorded" to "no attempt was recorded". No control changed.
- **`docs/REFERENCE.md`:** "six fields" and "five fields" now read "fields". `runs/machine-waits.jsonl` and "the waits for the machine" are in the `pipeline` paragraph and the *Speed* sentence. The text names no secret and no path beyond the change's own records.

**Trust boundaries.** The rework adds none. My round-1 STRIDE pass still holds:
- The board builds every node as text.
- `cause` and `kind` are checked against their allowed lists.
- Each recording write suppresses `OSError`.
- `machine_use()` opens each hold's lock read-only.

**Still true from round 1.** `_seconds_of()` at `scripts/factory_records.py:1997` still checks only `isinstance` and `< 0`. A `NaN` passes, because comparing `NaN < 0` is false. Exploiting it takes a hand edit of the change's own records, and close catches the error as `Sdlc-Coverage: ...=failed`.
- NIT: scripts/factory_records.py:1997: `_seconds_of()` lets `NaN`/`Infinity` through (`json.loads` accepts both), and `machine_spans()` then raises (checked: `ValueError: cannot convert NaN to integer ratio`). Add `math.isfinite(value)` to the guard so a hand-edited row reads as 0, as the "Never raises" docstring promises {robustness S low}

**What I checked:**
- Read the round-2 gate record (`GATE: PASS`, `Scope: round`, exit 0), the builder's report, and my round-1 review.
- Read the diff of the reworked paths: the new no-slot-lock test, and the hunks in `factory.py` and `landing.py`.
- Grepped `REFERENCE.md` for the three doc fixes.
- Read `_seconds_of()` as it stands.

I ran no tests and did not run the gate.
