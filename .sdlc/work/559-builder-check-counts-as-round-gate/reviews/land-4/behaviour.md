VERDICT: PASS

No CHANGE, DECISION or PREEXISTING findings.

## Notes

- **`checks.md`, "The docs say a check can stand for the round's gate": I expect it to exit 0.** `From: check` appears in `builder.md`, `README.md` and `REFERENCE.md`. Those were raw-line counts, and the check itself collapses line breaks first, so it only needs at least as many matches. Neither `README.md` nor `factory.py` matches `records nothing|recording nothing`. I did not run the check, as instructed.
- **Spec R-numbers:** I read the diff against the intent only. I did not open `spec.md`, so I did not check the individual R-numbers one by one.
- **Gate:** `build/land-4.gate.md` is green. Attempt 2 ran `./check.sh` and exited 0, so I did not run the gate again.
- **Not run:** I did not run `factory.py check` live against a real change, because it would be a full-suite run.

## Evidence

I read the whole diff from `b643a9c` to `HEAD`:

- **Round-1 build:** `take_check()`, `newest_check()` and `_check_stale()` in `factory.py`; the new ledger row that `cmd_check` appends; and `snapshot` calling `take_check`.
- **Gate refactor:** `_add_attempt()` is now the single writer of a gate attempt. `gate` and `take_check()` both use it, and the attempt is vouched before the file is written.
- **Records and retro:** `run_records.py` and `retro.py` read the new `From: check` line as `source`. Retro counts these attempts separately as `from_check`, so they are not double-counted in the gate time figures.
- **What `take_check()` refuses:** it takes a check only if all of these hold:
  - the check passed;
  - the base branch's `[commands] check` is still the command the check ran;
  - no round gate was recorded after it;
  - the round is the newest and has no review yet;
  - `worktree_tree` is unchanged, apart from the change's own `build/`, `runs/` and `decisions.md`;
  - the untracked count is the same.
- **Exits:** a failed check, a timeout or a tree that moved during the run is recorded as FAIL. The check's exit code still reaches the caller.
- **Tests:** I ran `SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k check`. All 42 tests passed.
