VERDICT: PASS

- FINDING: The Outcome says `runs/costs.jsonl` is "parsed in one place", but `factory.cost_rows()` still parses it separately. The builder already recorded this as D2, which was seen at landing. It isn't raised again.

## Notes
- There is no `checks.md` for this change, so I had no acceptance checks to read.
- The spec names no command a person would run. The closest path is the change's own tests, which drive the real commands. I ran the ones that cover its outcomes.
- I didn't run the whole suite. The gate record `build/land-2.gate.md` shows `GATE: PASS`, from `./check.sh --remote`, exit 0.

## Evidence
I read `intent.md` and `decisions.md`, and I listed the diff from `efd51f5` to HEAD. The change touches `patch_round.py`, `landing.py`, `factory.py`, `run_records.py`, `register_github.py`, `trackers/github.py`, the factory README and tests.

I ran only the tests that cover the stated outcomes:

```
pytest -n 2 tests/test_land.py tests/test_register_github.py tests/test_board.py -k "ended_unfinished or no_snapshot or no_done_round or no_base_branch or stopped_notes or cost"
```

All 13 passed. They include these new tests:
- A file added after a round ended unfinished is refused.
- A stopped round with no snapshot wrote nothing.
- A stopped round's snapshot doesn't make it a done round.
- A stop with no base branch is recorded without a snapshot.
- The cost tests.
- `test_stopped_notes_are_posted_over_older_ones`.

They match the spec's outcomes.
