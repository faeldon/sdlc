- KEPT: code: C1: .sdlc/round-tests.py `_arguments()`: a passed value that is a larger expression, or that resolves to one, keeps the caller's local names unresolved in the helper's scope, so `lists()` drops a test that lists a changed folder. Resolve every name a passed expression reads, recursively and guarded by `seen`, only adding values, and add the loop-over-a-local and local-inside-an-expression cases to `WIDE_LISTERS`.

## Notes

- **What I confirmed:** I probed `lists()` against `skills/ship/SKILL.md`. It returned False for all four shapes C1 names (loop over a local, local chain, local inside an expression, alias inside an expression). It returned True for the inline loop and the bare local.
- **Why it happens:** `expand()` in `_arguments()` only resolves a value that is a bare `Name`. Anything else is returned as it is, then read in the callee's scope, where the caller's locals don't exist.
- **Why it's kept:** it drops a test the diff can affect, against R3 and the intent's constraint. It isn't in `settled`, because it's the part the round-2 fix left uncovered. The reviewer found no test in this repo with this shape today. I didn't check that separately, so the risk is to tests written later.
- **Gate:** I didn't run it. `build/round-3.gate.md` records PASS with `Scope: round`.
- **Temporary file:** the probe was a script at `/tmp/probe348.py`, outside the repo, which I removed afterwards. My first run of it failed because it picked an older Python, so I reran it with `uv run --no-project --python '>=3.11'`.
