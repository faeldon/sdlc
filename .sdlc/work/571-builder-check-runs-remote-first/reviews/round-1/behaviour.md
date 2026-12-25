VERDICT: PASS

No `checks.md` exists for this change, so I had no acceptance checks to read.

## Notes
- The spec names no end-to-end path beyond `factory.py check`. The closest one is the change's own tests, which drive `cmd_check()` against fake `round_remote` and `check` commands. I ran those.
- The one open decision, whether a fallback after exit 75 runs `check` or `round_check`, is marked `[default: spec]`. The code runs the full `check`, which matches the Outcome ("runs here as today"). I raised nothing on it.
- I didn't run the whole suite. The gate record `build/round-1.gate.md` shows PASS with `Scope: round`, exit 0 and an unchanged tree.

## Evidence
I ran `uv run --group dev pytest tests/test_factory_gate.py -q -n 1 -k check`. It passed, 52 tests, including the new ones:
- a remote run is taken as `Scope: round` and holds one agent slot;
- exit 75 falls back to the local `check`;
- a remote that decides (exit 3, or a 75 that edited the tree) returns its own exit;
- a changed tree or a changed `round_remote` voids the pass.

I also read the diff of `factory.py` against the spec:
- `_remote_check()` runs `round_remote` through `_held_run()` with `kind: "agent"` and one slot's share. It is told the round's `ROUND_ENV`.
- A clean 75 with the tree unchanged returns None, and `check` then runs locally as before.
- Any other exit, or a 75 that changed the tree, decides and writes a FAIL row.
- `_check_stale()` keys on `round_remote` for a `round` row and on `check` for any other. `take_check()` writes `Scope: round` and a `Changed:` line.
- With no `round_remote` set, the path is unchanged, apart from the new `scope: full` key on the row.

The landing's gate is untouched. I read only the factory changes (the `factory.py` diff) and ran no host `check`.
