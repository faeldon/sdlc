VERDICT: PASS

No doc says something false after this diff, and none needs a new line.

- The diff drops the `gate_jobs` parameter from the slot functions (`step_weight()`, `gate_turns()`, `slot_range()`, `slot_pick()`, `take_plan()`, `_use_text()`, `machine_of()`). The `machine` dict loses its fixed `gate_jobs` key. It also adds ANSI-C quoting and `_lines()` handling to `evidence.py`.
- `AGENTS.md:347` still says `gate_jobs` is no longer read, which holds.
- The `AGENTS.md` mentions of `step_weight()` and `take_plan()` name no signature.
- `docs/REFERENCE.md` lines 356, 701 and 1282, and `plugins/factory/README.md:348`, only say the key is unread, which also holds.
- No doc describes how `evidence.py` splits `$'…'` words or breaks lines, so nothing there is stale.

## Notes
- NIT: docs/REFERENCE.md:356: it could drop the `gate_jobs` history now that no code carries the parameter {docs S low}
- Done well: the change touches code and tests only. It leaves no doc claim stale, and `AGENTS.md`'s map still points at the right functions.
- Read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `plugins/factory/README.md` (by grep), `intent.md`, and the diffs of `evidence.py` and `factory.py`. I ran no commands beyond reads and greps.
