VERDICT: PASS

The fix kept from last round is in place, and the docs match it.

- **Fix:** `panel_reading()` now refuses every skip with `REFUSED_UNFLOORED` when the run's own light panel lacks a reviewer of the base branch's floor. The case I confirmed last round, a change's `[light] reviewers = ["behaviour"]` plus a `behaviour` skip, now keeps no skip. The test at `tests/test_factory_depth.py:1042` covers it.
- **README:** `plugins/factory/README.md` states the same rule: no skip stands while the change's own `factory.toml` leaves out a reviewer of the base branch's `[light] reviewers`.
- **Docs now true:** The README's new `build/round-<N>.panel.md` entry, its `runs/step.md` `SKIPPED:` line and its design-decision bullet read true against the diff. The same goes for the `docs/REFERENCE.md` board row and `by_panel`.
- **Stale lines:** none.

## Notes
- NIT: docs/REFERENCE.md:2290: the parenthesis opened at `window.by_way` now holds `by_approval` and `by_panel` and nests a second list. It reads heavily but is correct. {docs S low}
- NIT: plugins/factory/README.md:~796: the added sentence about skips is one very long run-on, and the line that follows it is overlong. {docs S low}
- Done well: the README's design-decision bullet says what the skip costs and names the measure that would justify reversing it. The panel record is documented with its vouching condition.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md (the changed hunks), the diff of `plugins/factory/README.md`, and `panel_reading()` and `_apply_panel()` in `factory.py`. I did not run the gate or the tests. I only grepped the test file to confirm the new case is there.
