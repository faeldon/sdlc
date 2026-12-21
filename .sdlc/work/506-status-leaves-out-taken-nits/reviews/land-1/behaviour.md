VERDICT: PASS

The new test passes, and `status --json` in this worktree shows no `nits` items.

The change is a one-line filter in `next_up()`: the `nits` rule now drops nits whose id is in `taken_ids`. The new test in `tests/test_next_up.py` covers three cases:
- A theme whose only cost-S nit is taken gets no line.
- A theme with one of two nits taken counts 1.
- A theme nothing takes is unchanged.

It checks `next_up()`'s items and `status --json`'s `next_up.items`, and both match.

I did not run the test against the old code to confirm it fails there. The gate record is `build/round-1.gate.md` (the round's `./check.sh --round`). It reads PASS, and I did not rerun it.

## Notes
- **checks.md:** none exists for this Tier 1 change, so there is nothing to read or predict.
- **End-to-end path:** the spec names no path beyond `status`. I ran `status --json` here. The empty list is expected, because this worktree has no open cost-S nits.

## Evidence
```
$ uv run --group dev pytest tests/test_next_up.py -q -k "nits_lines_leave_out" -p no:cacheprovider
$ uv run --quiet --script scripts/sdlc.py status --json | python3 -c "import json,sys; print([i['title'] for i in json.load(sys.stdin)['next_up']['items'] if i['rule']=='nits'])"
```
