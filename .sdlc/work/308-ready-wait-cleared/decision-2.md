DECISION: ESCALATE

**Why**
The rounds ran out with one Important change still kept: after a refused landing commit, an edited `checks.md` that was never run still shows as passed, so `land --by auto` can commit it, against R12. The round 5 gate is green and the code, test, docs and security reviews passed, but D4 is also open and is a policy call about autopilot's risk budget.

**Open items**
- CHANGE (behaviour, kept by the arbiter in round 5): `plugins/factory/scripts/landing.py:558`: `land_parts()` reads the old `PASS` with `settled=True`, which skips comparing it with `checks.md` and the build.
- Nits only, none blocking:
  - **Code:** one long line in the build skill.
  - **Security:** `passed` needs a comment saying it covers the whole change, not each check.
  - **Test:** three test gaps.
  - **Docs:** three small doc gaps.

**Decisions to confirm**
- ESCALATED: D4: This is auto-landing and cost policy. `change_risk()` sums the landing's signals, so since D3 a change with passed checks adds no `checks` weight and autopilot's risk limit admits more of them. Your D3 answer does not mention autopilot.

**Other reasons**
- ESCALATED: look: `plugins/factory/scripts/landing.py: land_parts()` — an acceptance command that never ran can be shown as passed and committed as `Sdlc-Landed: by=auto`. It takes an edit to `checks.md` after a refused commit; the behaviour reviewer reproduced it, and the security reviewer rates it Medium and not exploitable from outside.

## Reconsider the approach
Change how a pass is matched to the build after a refused commit, rather than adding another condition to `land_parts()`; the spec and the rest of the plan can stand.

The same few lines came back in each of the last three rounds, all following from D3:
- **Round 3:** an `auto` landing could not be rerun, because `accept_build()` switches to `HEAD` once ship stamps `shipped`, so the `PASS` stopped matching.
- **Round 4:** the fix for that ignored the record's verdict, so a later `FAIL` still showed as passed.
- **Round 5:** the fix for that checks the verdict but not what it ran on.

The next step I'd take is one directed build:
- Have `accept_build()` keep giving the uncommitted digest while `_commit_failed()` holds.
- Remove the `_shipped_uncommitted()` / `settled=True` branch from `land_parts()`.
- Add a test that edits `checks.md` after the refused commit, runs no `accept`, and expects `auto` to be refused.
- Keep the test showing that an unedited rerun still commits.

Nobody has tried this fix. It needs confirming that ship changes nothing in the digest, or the unedited rerun will break again. I see no reason to change the model.

**For the person at ship**
- Look first at `land_parts()`, `_accept_state()` and `accept_build()`, then `cmd_precheck()`.
- These are already approved and need no further look unless built differently:
  - **`Sdlc-Lead`'s five `wait_*` fields:** spec, *Contracts touched*; what `wait_asked` counts is your D2.
  - **New reads:** core reads `runs/ready-waits.jsonl` and the train log, and `verdicts` reads `checks.md` and the accept record (*Contracts touched*).
  - **Checks run during the build on the read-only list alone:** *Contracts touched* and your D1.
  - **A batch with passed checks may approve itself:** your D3.
  - **The reworded build and land questions:** R9 and R11 of the spec.
- `conflicts.md` records a move onto main that conflicted in `AGENTS.md`, `docs/REFERENCE.md`, the factory README and the build skill, so read those hunks.
- The round 5 behaviour reviewer did not run close's wait split or the retrospective's shares by hand and relied on their named tests.

**Release impact**
- IMPACT: minor — a host can newly see why a ready change waited, by cause, and a factory build now clears read-only acceptance checks before the landing asks.

**Undone items**
- UNDONE: pre-existing: [context] docs/REFERENCE.md:1581: it calls every counted attempt in `build/land-accept.md` "a stop for the person". The train loop also records an attempt there when it runs `accept` itself on a stacked change (`RUN_STEPS` in `landing.py`), and that stops nobody. This change only leaves `precheck`'s attempts out of the count. → bug: high: scripts/factory_records.py, docs/REFERENCE.md: The retrospective's accept stops count the train's own as-stacked accept runs, which stop nobody
- UNDONE: behaviour: plugins/factory/scripts/landing.py:558: a change that is shipped but not committed still shows its checks as `passed` after `checks.md` is edited and not run. After a passed `precheck` and a refused commit, I changed the check to `false`. `land-check` showed `passed: true`, no signals and `clear: true`. `land 001 --by auto` then committed with `Sdlc-Landed: by=auto`, and the train's next step was `close`, so the new command never ran. R12 says a record is stale when `checks.md` changed since it, and its checks then show unpassed. Fix: while the commit has failed, still require `checks.md` and the build to match what the `PASS` ran on (for example, `accept_build()` keeps giving the uncommitted digest while `_commit_failed()`; I haven't tried this). Add a test that edits `checks.md` after the refused commit, runs no `accept`, and expects the checks unpassed and `auto` refused. → seed: An edited checks.md shows as passed after a refused landing commit
