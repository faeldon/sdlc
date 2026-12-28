I fixed the one kept finding, a stale sentence in `docs/REFERENCE.md` about the board's Gate queue row, and nothing else changed this round.

- KEPT docs C1 (`docs/REFERENCE.md:2033`): the row description now reads "its place, change number, kind and step, which wait it is and how long it has waited, its weight, level (with why it is urgent), dependents and folder on hover." I kept the example `1. 003 gate · memory pressure · waited 2m` as it was, as the arbiter's note allows; `MACHINE.md` uses the same example.
- The same paragraph also described a waiting card's hover with the cause's words alone. I added a clause saying the hover shows which wait it is in the cause's place when the ticket records one.

No code changed, so there was no new test to prove.

## Evidence

- `git grep -n 'kind, cause and wait' -- docs/ plugins/ tests/`: no matches left. The card's hover example (`place 2 · agent · 3m`) appears only in `docs/REFERENCE.md`, so no test pins it.
- The tests that pin docs, `uv run --group dev pytest -q -p no:randomly tests/test_factory_docs.py tests/test_defaults.py tests/test_feature_map.py tests/test_surface.py tests/test_modules.py`: 436 passed.
- `uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "doc or reference" tests/test_gate_queue.py -k "machine_doc or doc"`: 2 passed, 957 deselected (the second `-k` overrides the first, so only the `machine_doc or doc` filter applied).
- The `checks.md` block, run by hand under `sh -e`: CHECK-OK.
- I didn't run the full suite this round; the edit is prose only and the round's gate runs it.
