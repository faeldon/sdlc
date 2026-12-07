DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`, and the kept R9/R10 change is done. `test_every_host_command_gets_child_env` now counts each `child_env()` call's arguments. The gate record is green. The reviewers found no open Critical or High finding, and no disagreement with the builder. What remains is minor and written down in `notes.md`. I read the reviews and notes, not the diff or `plan.md`.

**Open items**
- NIT (code, test): `tests/test_windows.py:336` checks only `parking.py`, so `run_state.py` and `autopilot.py` are still missing from `SCRIPTS`. `notes.md` records it.
- NIT (docs): `docs/REFERENCE.md:228` says "Every host command" shares `SDLC_CPUS`, but setup, UI serve and shots don't. It isn't in `notes.md`.

**Decisions to confirm:** none. There is no `decisions.md` ledger, so no blocking decision or open default exists.

**For the person at ship**
- Look first at `plugins/factory/scripts/parking.py` and the `child_env()` call sites in `factory.py`, at lines 4759, 4763, 5927, 8576, 8937 and 8991.
- No published interface needs a separate look beyond what the spec approved.

- IMPACT: none — an internal refactor that moves the park code into a module and tests the child environment. Nothing a release holder receives changed.

**Undone items**
- UNDONE: Core's prose still names `factory.py` as the home of the park's code: `factory_records.py`'s `read_park()` and `capped_park()` docstrings ("a copy of `factory.py`'s"), and the comment above `sdlc.py`'s `_park_deadline_at()`. The pins compare against `parking.py`'s code now. The spec forbids editing `factory_records.py`'s copies, so the wording is left for a change of its own. → seed: Point core's park-copy docstrings and comment at parking.py
- UNDONE: `tests/test_windows.py`'s `SCRIPTS` lists `parking.py`, `evidence.py`, `factory.py` and `landing.py`, but not `run_state.py` or `autopilot.py`, so the Windows rules don't cover those two. Adding them is outside R13. → seed: Cover run_state.py and autopilot.py in the Windows script tests
- UNDONE: pre-existing: [context] AGENTS.md:317: it says `gate` and `check` (through `_run_check()`) are the only places the factory runs a host's command, apart from `open-seed`'s setup. `shots` also runs the host's `[ui] serve` and `[ui] shoot` (`_serve()`, `shots()`). This was true before this diff. The diff's new `plugins/factory/README.md` paragraph lists both correctly. → seed: Correct AGENTS.md's list of where the factory runs host commands
