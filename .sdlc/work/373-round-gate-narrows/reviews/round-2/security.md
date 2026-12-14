VERDICT: PASS

## Notes

I found no Critical, High or Medium issues, and none of the changes kept from round 1 were security findings. So there is nothing of mine to raise again. Settled: none.

**Trust boundaries and STRIDE.** The rework touches `.sdlc/round-tests.py` and `tests/test_round_tests.py`. Neither adds a new input source:
- The selector still reads only the checkout's own file texts and the round's changed paths, given in `SDLC_CHANGED` and `SDLC_FORK`.
- Both come from `factory.py gate`, which is controlled by the builder or the person already.
- **Tampering and elevation of privilege:** the only process it starts is still `_git()` at `.sdlc/round-tests.py:146`. That call passes git an argument list, with `encoding="utf-8"` and `errors="replace"` and no shell. There is no `eval`, `exec`, pickle or file write, and no use of the environment beyond what `round-check.sh` already passes in.
- **Repudiation and gate integrity:** the new rules trace a helper's parameter back through its callers (R7) and read string constants and shared file names (R4). They can only widen the round's pick. A pick that misses something still can't land anything, because the landing runs the full `./check.sh`. So the gate control is not weakened. The person's R1 direction stays in `kind()` as round 1 left it.
- **Denial of service:** the new tracing code can't loop forever on a crafted test file. Each step has a stop:
  - `lookup`, `expand`, `gather` and `resolve` (lines 809–852) carry a `seen` set.
  - Caller hops are capped at `CALLER_DEPTH = 2`.
  - `_strings`, `_folders` and `_exact` guard their recursion on `seen`.
  - The `lru_cache` sizes are fixed, and the caches live only for the one process.
- **Information disclosure:** the rework writes no artifact. `.sdlc/round-corpus.json` is unchanged since round 1, which found only change numbers, definition names and test paths in it.

**Dependencies.** None were added.

**What I checked and ran.**
- I read the round-1 security review, `build/round-2.gate.md` (PASS, `Scope: round`, exit 0) and `round-check.sh`.
- I grepped the reworked diff of `.sdlc/round-tests.py` for subprocess calls, `eval`/`exec`, pickle, file writes, environment use and recursion guards.
- I read `_git()` and checked the `seen` guards on the caller-tracing functions.
- I checked `tests/test_windows.py`'s one-line addition, which puts `.sdlc/round-corpus.py` under the Windows rules.
- I ran no tests and did not run the gate.

**Done well.** Every new recursive walk, whether through callers, assignments or path joins, carries an explicit `seen` set. That keeps a self-referencing assignment in a test file from hanging the round gate.
