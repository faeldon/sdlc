All three files are resolved. `tests/test_retro.py` passes (379 tests), and `sdlc.py drift` reports nothing.

**`scripts/retro.py`**
- The conflict was a lone `@_memoised` decorator on `retro()` from the HEAD side. The other side inserted 430's "what a change could remove" block just before `def retro`.
- I kept 430's whole block, then put `@_memoised` back directly above `def retro`. Nothing was dropped from either side.

**`tests/test_retro.py`**
- HEAD had the 428 by-hand stage tests and the memoisation and git-count tests. 430 had the subtraction and simplicity tests.
- Both sides only added tests, so I kept both, HEAD's first.

**`.sdlc/setup.json`**
- Only the `docs.process.guide` hash conflicted.
- `guide/process.md` auto-merged to contain both 428's edit and 430's new "What a change could remove instead" section, so neither side's hash was right.
- I recomputed it with the same algorithm as `unit_hash()`, which gives `sha256:1fe5f16790eb0ebb`. The template hashes for `intent.md` and `spec.md` merged cleanly, and `drift` confirms the file now matches the shipped guide.

I couldn't keep neither spec short of anything.

**Noticed and left alone:** 431 touches `guide/process.md` and `setup.json` as well. It will probably need the same hash recompute when it stacks on top.

## Evidence

```
$ ! grep -n '^<<<<<<<\|^=======\|^>>>>>>>' scripts/retro.py tests/test_retro.py .sdlc/setup.json
$ uv run --quiet --script scripts/sdlc.py drift
$ uv run --group dev pytest -q -n 2 tests/test_retro.py
```

I ran the conflict-marker grep without the leading `!`, in the same command as a `sed` and a `python3` snippet. No markers matched. The cited `!` form was not run as written.
