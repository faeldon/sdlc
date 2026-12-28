VERDICT: PASS

## Notes

There is no `checks.md` in this change's folder, so there were no acceptance checks to read.

The spec is the Tier 1 Approach. It names no command a person would run, so I ran the closest path, the change's own gate tests for the end-to-end behaviour. `build/round-1.gate.md` records a green round check, `Scope: round`, with `Build: 2a39214c2b991b3a`. I did not rerun the gate.

## Evidence

I read the diff from `dc70435…` to `HEAD`. In `factory.py`, `build_hash()` now hashes `_landing_hashes()`, the same paths the snapshot uses. `_gate_state()`, `_gate_step()` and `take_check()` all key on that hash.

A red attempt's hash also takes in the round report. That means a fix that edits no code is gated again, and a gate that edits the tree sends the builder to fix it. The Outcome did not list this case, but it fits the Constraints. The README and docstrings describe it.

I ran `pytest tests/test_factory_gate.py` on the tests for this change. They cover:

- A passed gate stays current after the report and a file in the change's folder are rewritten.
- An edited, added or removed landable file with no new snapshot makes the gate due again.
- A red gate is gated again after a fix that edits no code.
- A gate that edits the tree reads as a fix, not a rerun.
- `take_check` is taken once, and a later code edit is gated.

All 9 selected tests passed.

The tests don't directly pin the Outcome's wording that a change to a file in the change's own folder leaves the gate current. The `notes.md` case in the first test does cover it, and that test passed, so the folder is excluded from the hash.
