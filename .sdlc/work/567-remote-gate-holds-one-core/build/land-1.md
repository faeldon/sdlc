Both files are merged and have no conflict markers left. The remote-gate, round-gate and factory-gate tests pass.

## What I kept

**`plugins/factory/scripts/factory.py`**
- **567's side:** I took the whole gate block. It runs through `_held_run()`, with `round_remote` first on one agent slot, the exit-75 fallback to `round_check` on a gate's share, and the summed attempt.
- **Base's side:** I dropped its inline slot and run block, because `_held_run()` is that same block moved into a function. The base's `step="build" if build else "gate"` and `record=folder` were already carried over. The change was a change to how the check runs, so nothing of the base's intent was lost.
- **One change inside `_held_run()`:** it now counts untracked paths with the base's `_untracked_count(root) or 0`, in place of the inlined `landing.untracked_outside(...)` call. It computes the same value, and it keeps the base's helper in use.

**`docs/REFERENCE.md`**
- **Gate paragraph:** it has 567's `round_remote` text plus the base's sentence on `From: check`, where a green `factory.py check` stands for the round's gate. The landing-reuse wording follows 567's version, which adds "(or passed on `round_remote`)".
- **Metrics paragraph:** it has 567's `round_check`-or-`round_remote` wording plus the base's `from_check` sentence.

## Noticed and left alone
The mirror-minutes message after a park and the old-`check.sh` caveat are already in 567's landing notes.

## Evidence

```
$ uv run --group dev pytest -q tests/test_remote_gate.py tests/test_round_gate.py tests/test_factory_gate.py -n 2
```
