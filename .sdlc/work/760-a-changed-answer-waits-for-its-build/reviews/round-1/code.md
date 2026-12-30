VERDICT: PASS

I found no Critical or Required problems. I did not run any tests myself. I relied on the gate record `build/round-1.gate.md` (PASS, `./check.sh --round --remote`) and the builder's own account of its red-then-green runs.

**Correctness**
- The four rules in the intent's Approach are implemented in both copies. In `unbuilt_answers()` and `run_records.unbuilt()`, a changed default is cleared only by a vouched directed or answered record, by a done patch round that was sent it and says `BUILT`, or by a `BUILT` line in a round at or after a vouched restart record that names it.
- The two copies agree on the guard. The factory uses `changed_default()`. Core uses `kind == "default" and why == "changed"`. Core reaches that after the overturned and look branches have already `continue`d, and the factory's `changed_default()` excludes overturned lines the same way, so they split cases identically.
- Kept defaults, blocking answers, looks answered `fix:` and overturned calls still go through the old branch.
- A restart record without `ANSWER:` lines, or one the ledger doesn't vouch for, clears nothing. This matches the spec's constraint that an unprovable answer reads as not built.
- `cmd_restart()` vouches for the record before writing it, so the record can't be an unvouched edit.
- Tests cover each case and are parity-pinned across both copies. The builder reports that each broken-on-purpose step turned its test red. I did not rerun those.

**Contract:** `sdlc` and the factory still don't import each other, and the copy is pinned by the parity test. The README text matches the new behaviour.

## Notes
- NIT: plugins/factory/scripts/factory.py:9843: the `cmd_restart()` docstring rewraps awkwardly, with a stub line "only the change's" after the addition. Rewrap the paragraph. {style S low}
- NIT: plugins/factory/scripts/factory.py:4796: `unbuilt_answers()` now carries `changed_default()`'s test twice, once in the `why` computation and once in the guard. This is harmless but easy to drift apart. It could branch on `why == "changed" and d["kind"] == "default"` as core does. {refactor S low}
- Done well: the `changed_default()` and `restart_answers()` helpers are small and pure. The restart record stays backward-compatible. The parity test runs every new case with and without a ledger.
- Tests and commands: I read the gate record and the diff. I ran no tests.
