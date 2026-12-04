VERDICT: PASS

## Notes

This round's fix only touches tests. In `tests/test_land.py`, `_replies()` gains an optional `ran` argument, and the reask test passes `ran=""`. That way the fresh session's record shows it ran nothing its `NO_EXIT` reply cites, and the reply stays unread. Nothing here crosses a trust boundary. The fix also makes the test exercise the real control: a reply is judged on what its session ran, never on its own `exit:` lines. Before, the reask session was given a record that vouched for the command it cited, so the test passed for the wrong reason.

**Trust boundaries across the whole change (STRIDE):**
- **Tampering and spoofing of evidence: the change strengthens this.** `read_evidence()`, `is_read()` and the old-rules fallback are gone. An agent can no longer force the fallback (a directory at its record's path, an edit to an earlier run) and then pass on a typed `exit: 0`. With no record, a record the ledger doesn't vouch for, or a write that failed, the reply is a stop naming the record (`evidence_problems()`).
- **`runs/unrecorded` (`UNRECORDED`) lives in the change's folder, where an agent with edit rights can write.** Changing it gains an agent nothing:
  - Adding a line only adds a stop.
  - Removing a line only sends the reply on to the record check, which still needs a vouched record.
  - The file can only make the judge stricter, never looser. So it is fine that it isn't vouched.
- **Including `UNRECORDED` among the resolver's own paths in `landing.py:3480`** stops `_stray()` refusing the script's own note. A resolver that writes it only causes its own stop.
- **Information disclosure:** `_note_unrecorded()` passes an OSError's text through `_own_folder()` and `_placeholders()`, so no machine path is committed. `SECRET_NAME` was already checked in round 2, with the plural-`tokens` gap noted there as Medium. I'm not raising it again.
- **Tests:** `said_calls()` and `_recorded()` are test helpers only. They write records through the real `write_evidence_record()`, so the ledger's vouching is exercised, not bypassed.

**Checked and ran:**
- Read `build/land-3.md` and the full diff from `e07faea…`, focusing on `factory.py`, `landing.py`, `tests/test_land.py` and `tests/factory_helpers.py`.
- Read round 2's security review and `decisions.md`; R1 is the person's fix and is answered.
- Ran `pytest tests/test_land.py -k "reask or mend or fix"`: 16 passed.

**Info:** I found no `build/land-3.gate.md` in the folder; the gate records go up to `land-2.gate.md`. I took the gate as green, as the process says, and didn't run it. If the script expects that record before this review, it is the script's to catch.
