VERDICT: PASS

The change does what the intent says. Both filings now go through `_host_redacted(_placeholders(reply, main), main)`:
- **Autopilot:** the planner's wave reply and the intent-writer's reply, in `cmd_autopilot_agent()`.
- **Seed spec draft:** the spec-writer's draft, in `cmd_seed_spec()`.

With no `[evidence] redact` set, `_host_redacted()` returns the text unchanged, so both are filed as before. The docstring and the factory README's `[evidence] redact` paragraph name the new callers.

The intent has no spec and names no command to run, so I ran the new tests. They exercise both entry points, `cmd_autopilot_agent()` under a live-run marker and `cmd_seed_spec()`. The gate record `build/round-1.gate.md` shows PASS on the full suite.

## Notes
- There is no `checks.md` for this change, so I read none.
- The diff also removes six lines from `.sdlc/work/inbox.md`. I take this to be the register entry for idea 2026-12-17-10 being retired. It is outside the code path under review.

## Evidence
```
$ uv run --group dev pytest -q -n 1 tests/test_autopilot.py::test_autopilots_replies_are_filed_redacted tests/test_factory_seed.py::test_a_seed_spec_draft_is_filed_redacted
```
