VERDICT: PASS

## Notes
`checks.md` doesn't exist for this Tier 1 change, so there are no acceptance checks to read.

## Evidence
- **Gate record:** I read `build/round-1.gate.md`. It shows PASS, with `Scope: round`, exit 0, and a `Build:` digest recorded. I did not rerun the gate.
- **Spec path:** The change has no spec. It is Tier 1, so I used the intent's Approach and Outcome. I checked the code against them.
- **`build_hash()`:** It now hashes `_landing_hashes()`, which covers the paths the change can land, and no longer hashes the change folder, the snapshot or the report. A report is added to the hash only for a red attempt. That means a fix to a red gate is always gated again, even when it edits no code. This fits the Outcome's "a fix after a red gate is always gated again".
- **`_gate_state()`:** It compares the last attempt's `Build:` with `build_hash(root, report)`, where `report` is passed only when the last verdict was not PASS. A passed gate therefore stays current after the report is rewritten.
- **Tests:** I ran `tests/test_factory_gate.py` with 2 workers, and all 246 tests passed. The new tests cover:
  - a passed gate staying current while only the change folder moves;
  - a code edit with no new snapshot making the gate due again, parametrized over edits;
  - a red gate being gated again after a fix that edits no code;
  - a gate that edits the tree counting as a fix, not a rerun.
  
  These match the Outcome's test requirement: a rewritten report leaves the gate current, and an unsnapshotted code edit makes it due.
