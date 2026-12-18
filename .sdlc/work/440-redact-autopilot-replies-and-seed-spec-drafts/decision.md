DECISION: READY

**Why:** Both filings, `cmd_autopilot_agent()` and `cmd_seed_spec()`, now go through `_host_redacted(_placeholders(reply, main), main)`. This is what the intent's Approach asked for. All three round-1 reviewers returned PASS with no Critical or Required findings. The new tests fail without the fix and cover both the pattern-set and no-pattern cases, and the gate passed. The docstring and README were updated.

**Open items:** None. The two reviewer nits are minor and optional:
- The code reviewer notes that `HOST_PATTERN` is defined twice, in `tests/test_autopilot.py` and `tests/test_factory_seed.py`.
- The docs reviewer is unsure the README's line on `defuse` is still accurate.

**Decisions to confirm:** None. This change has no `decisions.md`, so there are no open defaults or blocking decisions.

**For the person at ship:**
- Look first at the two one-line changes in `plugins/factory/scripts/factory.py`, then at the `_host_redacted()` docstring and the README's `[evidence] redact` paragraph.
- The diff also removes six lines from `.sdlc/work/inbox.md`. This should be the register entry for idea 2026-12-17-10 being retired. Check that it is only that entry.
- The change touches no published interface.

- IMPACT: patch — a host's `[evidence] redact` patterns now also apply to autopilot's wave and intent replies and to a seed's spec draft, so nobody has anything new to do.

There are no unticked `- [ ]` items in `notes.md`, because the change has no `notes.md`, so there are no UNDONE lines to give.
