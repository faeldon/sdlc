DECISION: READY

**Why:** Both rounds ended in `VERDICT: PASS` from the code and docs reviewers. The `claude agents --json` listing is read once per sweep and only `sessionId` and `status` are kept. `stalled` is unchanged, `disagree` is shown and never a vote, and the round-1 docs finding is fixed in `docs/CONTRIBUTING.md`. The remaining nits are cosmetic: the README line wrap and the `"none"` string. D3 and D4 are agent findings that ask nothing of the build.

**Open items:**
- None. The round-2 nits (`plugins/factory/README.md:1956` is too long, and `change_session` returns `"none"` or a dict) are minor and stay uncarried.

**Decisions to confirm:**
- CONFIRM: D1: The build departs from the intent's constraint that any other row shape is unreadable. A row with a string `sessionId` but no `status` reads as status `null`, because real background sessions carry `state`. The id is still checked strictly, a row with no `sessionId` still makes the whole output unreadable, and a status-less row never sets `disagree`. The landing's question can show this and the person's yes is enough. It only affects whether a `busy` session is noticed, and `stalled` is unchanged.
- SETTLED: D2: The intent's Outcome words it per change ("`session` is null with a `why`", `disagree` a line on a change). `cmd_sweep()` and `live_sessions()` do exactly that, so no other option is left to choose.

**What the person should see at the landing:**
- SHOWN: D3 and D4 (findings) — real background sessions in claude 2.1.352 carry `state`, not `status`. They therefore never count as `busy` for `disagree`. The factory's own `claude -p` sessions do carry `status`.

**For the person at ship:**
- Read `live_sessions()`, `change_session()`, `disagreement()` and `cmd_sweep()` in `plugins/factory/scripts/factory.py` first.
- The sweep JSON gains `session` and `disagree`. The intent's Outcome names both, so no published interface is left unapproved.
- `conftest.py` now stands in `live_sessions()`. A test marked `real_sessions` runs the real reader.

- IMPACT: minor — the supervisor can newly see each change's live agent session and a `disagree` line. Nothing anyone holding the previous release does has to change.

- UNDONE: AGENTS.md and the factory README say `agent` is the one place `factory.py` runs a `claude`
  session, but `seed-spec` (`cmd_seed_spec()`) runs `claude -p` too. That predates this change,
  so the sentence is left as it was on that point. → nit: AGENTS.md, plugins/factory/README.md: reword "the one place `factory.py` runs a `claude` session" to include `seed-spec` {docs S low}
- UNDONE: The build skill sits at its 31,500-byte budget (`FACTORY_BUDGETS`): this change trimmed the
  sweep paragraph to fit, and the next addition there needs a trim or a raised budget. → dropped: the budget test fails the gate on the next addition, so a later change that adds to the skill finds out itself.
