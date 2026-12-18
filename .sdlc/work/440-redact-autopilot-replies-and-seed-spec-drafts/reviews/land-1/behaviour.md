VERDICT: PASS

The change redacts both new filings as the intent says, and the six new test cases pass.

I ran only the new tests, per the rules, and not the whole suite. I read the diff.
- `cmd_autopilot_agent()` and `cmd_seed_spec()` now pass the reply through `_host_redacted(_placeholders(reply, main), main)`.
- The tests cover the planner's `wave` reply, the intent-writer's reply and the seed's `runs/spec-draft.md`. Each runs with and without `[evidence] redact` set.
- The with-pattern cases check that the match is written `<redacted>`.
- The no-pattern cases check the reply is filed as `_placeholders()` alone leaves it.
- The `_host_redacted()` docstring and the factory README's line on `[evidence] redact` now name the new callers.

## Notes
- The spec names no end-to-end command beyond these two functions. The closest path the tests exercise is `cmd_seed_spec()` writing the draft (`open-seed` then moves it into the change) and `cmd_autopilot_agent()` filing the wave and intent replies. Those are the cases I ran.
- This is a Tier 1 change with no `checks.md`, so there are no acceptance checks to read.
- For the gate, I relied on the existing gate records in `build/` (`round-1.gate.md` and `land-1.gate.md`). I did not rerun it.

## Evidence

```
$ uv run --group dev pytest tests/test_autopilot.py::test_autopilots_replies_are_filed_redacted tests/test_factory_seed.py::test_a_seed_spec_draft_is_filed_redacted -q -p no:xdist
```
