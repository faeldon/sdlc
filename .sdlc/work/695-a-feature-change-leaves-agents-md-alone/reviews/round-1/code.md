VERDICT: PASS

I checked the cuts to `AGENTS.md` against the places its pointers lead. The gate record is green (`build/round-1.gate.md`, exit 0), and I didn't run the gate.

- The file is 421 lines, down from 478, and no rule was dropped.
- Each cut sentence I checked is now where its pointer leads:
  - The landing-through-a-PR steps are in `land_change.py`'s docstring.
  - The retro register-history sentence is in `retro.py`.
  - The `_claude()` run rules are in `factory.py`.
  - The push callers are in `test_only_the_named_steps_push`'s docstring.
  - The train-patches-in-place paragraph is in the factory README, lines 288 and 355.
  - The setup-nudge rule is in `setup_nudge()`'s docstring.
- All 11 writes before a WAIT and 8 writes with no WAIT carry the searchable words. `test_each_write_before_a_wait_says_so` and `test_each_write_with_no_wait_says_so` hold them. Both also check that `AGENTS.md` still gives the words.
- The tests that read `AGENTS.md` now read the place the fact is kept. They still hold the same facts.
- `notes.md` lists the 22 changes, and six of them would still have to edit the new file. The intent allowed seven.

## Notes
- **Done well:** each retired `AGENTS.md` list became a docstring tag plus a test over a named list. A new module is caught by the Layout-row test, and a new agent by the test on `REFERENCE.md`.
- **NIT:** `tests/test_modules.py` (the evidence, parking, holding and machine_pool "docs point to" tests): `if path.name == "README.md":` inside a loop over two paths is awkward. Moving the name check out of the loop would read better. {refactor S low}
- **Ran:** read-only inspection of the diff, `notes.md`, the gate record, and greps. I ran no tests.
