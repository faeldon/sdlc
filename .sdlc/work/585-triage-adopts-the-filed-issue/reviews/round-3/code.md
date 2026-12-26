VERDICT: PASS

I checked both changes kept from round 2 against the diff.

**Security change (a filer closing their own issue):** it is done in two places.
- `_closes_report` now reports `filed_unread` when the change takes a seed (`idea:` or `fixes:`) and its own issue isn't open in the register. `filed_by_someone()` returns None for that case instead of False. `land_signals` already turns `filed_unread` into the `issue` signal, so a closed issue still sends the landing to a person.
- `record_filed_issue()` runs right after `record_closes()` in `cmd_start` and in the agent path, and it covers autopilot, which never runs `start`. It writes the change's own number to the ledger while the issue can still be read. After that, `intent_closes()` fires the `issue` signal whatever happens to the issue. `open-seed` already did this through `record_own_issue()`.
- The remaining gap is a change that never reaches `start` or an agent run. It still gets `filed_unread` at landing, so it is covered.
- I didn't run a test. I relied on the round-3 gate (PASS, remote run) and the three new tests the builder reported as red-then-green.

**Docs change:** the *Issues people file* paragraph in `docs/REFERENCE.md` now says the entry decides, the body's `<!-- sdlc:filed -->` mark only adds to it, and `preflight` reports `filed_unread` with its reason. The ledger paragraph in the factory README says the same.

I'm dropping my round-2 nit about `recorded_issues()` calling `holder_of()` once per entry. `holder_of()` reads the cached copy, so it costs only parsing, and the existing `held_in()` already did the same per entry.

## Notes
- Done well: the signal errs towards a person. An unreadable or closed issue becomes `filed_unread`, never "not filed".
- Done well: each new test was broken and shown red for the right reason.
- NIT: scripts/sdlc.py:13936: `_closes_report` tests `rec.get("ideas") or rec.get("idea") or rec.get("fixes")`, while `record_filed_issue` reads `idea` and `fixes` through `run_records.frontmatter`. They agree today, but two readers of the same "takes a seed" condition could drift. {refactor S low}
- I ran no tests. I read the gate record (`build/round-3.gate.md`, PASS) and the diff.
