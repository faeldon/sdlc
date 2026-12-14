VERDICT: PASS

The end-to-end path does what the spec and your direction say. Replaying the landed diffs through this change's selector picks fewer tests, and the corpus regenerates exactly as committed.

| Landed change | Picked before (from `notes.md`) | Picked now (my replay) |
| --- | --- | --- |
| 352 | 40 | 26 |
| 370 | 63 | 56 |
| 371 | every test | 66 |
| 372 | every test | 67 |

I did not rerun the old selector, so the "before" column is the builder's.

## Notes

- **`checks.md`, "The selector states its narrowed rules":** I expect it to pass. I read it and did not run it. The docstring in `.sdlc/round-tests.py` holds all four phrases: "module docstring", "another tracked path shares", "across modules" and "cached in-process".
- **Corpus:** the script's output matches `.sdlc/round-corpus.json`, with 0 cases dropped.
- **352:** 26 picks is about a third of the suite, where the spec's Verification hoped for about a fifth. That is not a requirement, and `notes.md` records it.
- **The person's direction:** none of the 172 non-Python paths under `tests/` sends a round to the whole suite; each picks 16 to 66 files. 371's three real gate failures (`test_factory_depth.py`, `test_factory_seed.py`, `test_windows.py`) are all in its pick.
- **This change's own round:** the selector picks `tests/`, because `.sdlc/round-tests.py` is in `WIDEN`. This matches the long round gate in `build/round-1.gate.md`, which is green at attempt 2 and which I read rather than reran.
- **Top-level shared names:** `README.md` at the root still matches by bare name and picks 53. R4's wording covers any shared file name, and the docstring says "below the top level". The difference can only widen a pick, so I did not raise it as a change.
- **Named tests:** `tests/test_round_tests.py` and `tests/test_windows.py` gave 362 passed.
- **Not measured:** whether future factory round gates are much shorter than landing gates. The spec leaves that to real rounds.

## Evidence

$ uv run --quiet --script .sdlc/round-corpus.py > <tmp>/tmp.VHEB7IsYD4/corpus.json && diff <tmp>/tmp.VHEB7IsYD4/corpus.json .sdlc/round-corpus.json

$ bash <tmp>/tmp.VHEB7IsYD4/replay.sh

$ uv run --quiet --script <tmp>/tmp.VHEB7IsYD4/probe.py

$ uv run --group dev pytest -q -n 1 tests/test_round_tests.py tests/test_windows.py -p no:randomly --durations=8
