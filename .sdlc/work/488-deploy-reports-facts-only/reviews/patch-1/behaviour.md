VERDICT: PASS

I reviewed patch round 1: the D4 re-read in `_step_deploy()`, the new test, and the shim's `remove_in` change to `2.1.0`.

- The D4 re-read behaves as the spec says. It reads the entry again under `_main_lock()` before it writes `started`. When the entry is already `deploying` with `started` set, close runs nothing, leaves the record as the other close wrote it, and reports `ran: false` with why `another close started its deploy`. The new test passes, and so do the 76 tests across `test_deploy.py` and `test_deprecations.py`.
- FINDING: The builder's own note holds up. `remove_in = "2.1.0"` means `/sdlc:release` will refuse any release at or past 2.1.0 until `older_deploy()` and its shim entry are removed. If this ships as `impact: major` (3.0.0), that release is also the one an upgrading host takes, and it would no longer read older deploy records. The person should weigh this before release.

## Notes
- `checks.md` check "The marker's reader is gone": I expect it to pass.
  - The patch adds none of the removed marker names to `scripts`, `plugins/factory/scripts`, `skills` or `plugins/factory/skills`.
  - The shim entry keeps its `where` and `test` lines, and only `remove_in` changed.
- `checks.md` check "The docs say two states": I expect it to pass. The patch touches no docs, and `closing.py` adds no `SDLC-OWED` text.
- I did not run the gate. I did not read its record for this round, `build/patch-1.gate.md`. I ran only the two test files above.

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_deploy.py tests/test_deprecations.py
```
