The one kept change is done. It was a docs edit, so no code or tests changed this round.

- **KEPT docs C1:** `docs/REFERENCE.md`'s board paragraph now says the Seeds button counts each ready idea, bug and open nit "that no change holds, whether open or shipped and not yet closed". A search of the docs, the guide, both READMEs and the two scripts finds no other copy of the old wording.

I reran the board test that proves the count, along with the feature-map and nothing-local tests, and all 24 pass. I didn't run the full suite. `plan.md` and `notes.md` are unchanged, and I'm raising no new decisions.

## Evidence

```
$ ! git grep -n "that no open change builds" -- docs README.md guide plugins/factory/README.md scripts/board.py scripts/sdlc.py
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed
```
