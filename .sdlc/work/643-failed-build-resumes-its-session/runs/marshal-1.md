The current order holds, so I'm keeping it: 643 first, then 644.

- **Overlap:** the two changes overlap each other, in `plugins/factory/README.md` and `plugins/factory/scripts/factory.py`, so "overlapped first" doesn't separate them.
- **Dependencies:** neither depends on the other.
- **Sensitive paths:** neither touches one.
- **Size:** they're close (643 is +139 -7, 644 is +113 -22).
- **Risk:** 644 changes when a round gate counts as fresh (`run_state.py`, `tests/test_factory_gate.py`, `tests/test_records_ledger.py`). That's the more delicate of the two, which argues for keeping it last.

I only read 643's folder: this worktree holds just `intent.md`, `decision.md` and `findings.md` for 643, and has no folder for 644.

No change has become ready since the train began, so I'm adding nothing.

RULING: CONTINUE
WHY: 643 and 644 overlap only each other and neither depends on the other. They're close in size, and 644 changes how gate freshness is judged, so it goes last, which is where the current order already puts it.
