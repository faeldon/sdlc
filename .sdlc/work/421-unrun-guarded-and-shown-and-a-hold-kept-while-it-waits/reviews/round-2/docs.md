VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:70: the inserted sentence leaves this line running well past the paragraph's wrap width, so rewrap it {docs S low}

**Done well**
- The docs change kept from round 1 was made. `AGENTS.md:133-136` now limits the `RELEASED:` write to a hold that doesn't start for a reason other than still waiting on its changes, and names `only_waiting()`, which matches `cmd_start()`.
- `plugins/factory/README.md:840-847` matches the reworked split between `UNRUN_FORGED` and `UNRUN_CHANGED`. A note the ledger never vouched for is removed, and one it did vouch for is restored from the copy `runs/edited.md` names, or else the change is shipped by hand.
- `AGENTS.md:430` and `plugins/factory/README.md:848` both list `runs/unrun` among the watched files, matching `WATCHED` and `RECORD_GLOBS`.

**Read**
- `git status`, `git diff` for the reworked docs, `factory.py`, `factory_records.py` and `test_modules.py`, and the change's `decisions.md`.
- `plugins/factory/README.md` around lines 56-76, 396-412 and 822-858, and `docs/REFERENCE.md` around lines 1052-1068.
- I grepped `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README for `runs/unrun`, `only_waiting`, `RELEASED` and `held.md`. No other line is made false.
