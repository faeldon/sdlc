VERDICT: PASS

## Notes
- `## The module is reviewed in depth and named`: I expect it to pass. `.sdlc/config.toml:87` lists `plugins/factory/scripts/round_edits.py`. `docs/CONTRIBUTING.md:598` has a Layout row naming it in backticks.
- `## Retired readers`: I expect it to pass.
  - `_patch_strays`, `_patch_wrote`, `patch_snapshot` and `PATCH_STRAYS` are defined nowhere in the scripts (my grep found none).
  - `landing.py` defines none of `round_owners`, `unmade_edits` and `put_back_owners` (0).
  - `round_edits.py` defines all three (3).
- Not run: the whole suite and `factory.py accept`. I ran neither, as instructed. The suite's result is in the gate record, `build/round-1.gate.md`, which says `GATE: PASS` for attempt 1.
- Decisions D1 and D2 in `decisions.md` are the builder's own defaults, and nothing in them blocks. D2 applies R6's rule to stopped and set-aside rounds too, which goes a little past the spec's wording but errs towards refusing. I raise nothing against either.

## Evidence
The spec names no command a person runs. The change is internal to the landing, the train and the patch round, so the closest end-to-end path is its own tests, which drive `land`, `cmd_patch` and the train.

I ran two batches of named tests and both passed:
- **Module shape (R1, R2, R13):** `tests/test_modules.py` and `tests/test_train_patch.py`, selected with `-k` on `round_edits`, `one_module`, `shared`, `aside` and `docstring`. 26 passed in 4.7s. This covers the module's binding and its no-constant and docstring-rules tests, the commit-nothing parametrization, the "one module says which round made each edit" guard, and the train's shared-path reading.
- **Landing and patch behaviour (R3 to R12):** `tests/test_land.py`, `tests/test_land_base.py`, `tests/test_train_patch.py` and `tests/test_patch_round.py`, selected with `-k` on `once`, `put_back`, `780`, `789`, `stop_tree`, `there_before`, `aside`, `shared` and a few similar words. 25 passed in 102s. This covers the put-back and first-landing readings, the one-reading-per-landing count, stopped and set-aside rounds, and `cmd_patch` on a put-back.

I did not run the old code from `git archive`, because the tests already pin the before-and-after cases the spec lists.
