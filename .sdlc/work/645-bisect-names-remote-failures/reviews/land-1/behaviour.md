VERDICT: PASS

## Notes
- There is no `checks.md` for this change, so there are no acceptance checks to read.
- The spec names no command a person would run. I ran the closest path, which is `tests/test_failed_gate.py`. It calls `named()` on records shaped like 599's land-1. `main()`, which prints the reason and exits, has its own existing test.
- I didn't run the gate or the whole suite. The gate record `build/round-1.gate.md` (`./check.sh --round --remote`, Scope: round) is green.
- I didn't run `./check.sh --failed --remote` against a real remote run, so the runner step is untested here.
  - It works by reading `named()`'s result in `remote_gate.py` (`failed_gate.named` is called at line 888).
  - The ids are then sent through `SDLC_FAILED_IDS`, as for a local record.

## Evidence
I read the whole diff against the rebase base `bea70d33`.

- **Reading the remote block.**
  - `named()` looks for `REMOTE_FAILURES` in the tail and passes it to `_remote()`.
  - `_remote()` takes the last such block, up to the `Remote gate red (` line or the tail's end.
  - It refuses a block that contains `... and N more`, `ERROR`/`ERROR:`, a ruff finding or `Would reformat:`. It also refuses a block with no `FAILED` line.
  - Otherwise it returns the ids de-duplicated in order, with a reason naming the remote block. That matches each point in the Outcome and Approach.
  - A tail with no block takes the old local path unchanged.
- **Shared constants.** `remote_gate.summary()` and `report_red()` now use `failed_gate.REMOTE_FAILURES` and `REMOTE_RED`. The printed text is the same as before, and a test pins that the header matches.
- **Tests.** I ran `pytest tests/test_failed_gate.py` and all 27 passed. They cover:
  - a 599-shaped tail with 20 ids plus one duplicate, which names the 20 in order despite the shard's `1 failed` summary;
  - the cut, `ERROR`, `ERROR:`, ruff and `Would reformat` variants, each naming none with the matching reason;
  - an empty block, which names none.
- **Docs.** The `check.sh` comment, the `CONTRIBUTING.md` paragraph and the module docstring are updated to say the same thing.
