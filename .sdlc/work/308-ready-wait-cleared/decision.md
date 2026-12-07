DECISION: READY

**Why**
All five round 6 reviews pass and the round 6 gate (`./check.sh`) is green. The one change kept from round 5 is fixed the way decision-2 directed: an edit to `checks.md` or the build after a refused commit now leaves the checks unpassed, and `land --by auto` refuses. D1–D6 are all ticked, and what remains is minor or pre-existing and written down.

**Open items**
- No CHANGE is unresolved.
- Minor nits, recorded as `minor` in `findings.md`:
  - one long line in the build skill (code)
  - three test gaps (test)
  - three small doc gaps (docs)

**Decisions to confirm**
None open.

**For the person at ship**
- **The round 6 fix:** look first at `accept_build()` and `_commit_failed()` in `plugins/factory/scripts/factory.py`, then `land_parts()` in `landing.py`. The behaviour reviewer ran the refused-commit cases in scratch repos and they behaved as intended.
- **One gap left, older than this change:** `land --by person` on a change whose commit was refused would still commit with unpassed checks. It was found by reading the code and not run; it is the third undone item below.
- **Secret exposure you accepted with D1:** a read-only command such as `cat .env` would have its output written to `build/land-accept.md` during the build. The security reviewer rated this Medium in round 2, and decision-1 put it to you.
- **Published interfaces you already approved:**
  - the five `wait_*` fields on `Sdlc-Lead` (spec, *Contracts touched*; D2 for what `asked` counts)
  - core reading `runs/ready-waits.jsonl` and the train log, and `verdicts` reading `checks.md` and the accept record (*Contracts touched*)
  - checks run during the build on the read-only list alone (*Contracts touched*; D1)
  - a batch with passed checks may approve itself, and autopilot's risk sum no longer counts them (D3, D4)
  - the reworded build and land questions (R9, R11)
- **Merged hunks:** `conflicts.md` records a move onto main that conflicted in `AGENTS.md`, `docs/REFERENCE.md`, the factory README and the build skill. I found no conflict markers left.
- **Not exercised:** no reviewer ran a real factory build, train or close with agents.

**Release impact**
- IMPACT: minor — a host can newly see why a ready change waited, by cause, and a factory build now clears read-only acceptance checks before the landing asks.

**Undone items**
- UNDONE: pre-existing: [context] docs/REFERENCE.md:1581: it calls every counted attempt in `build/land-accept.md` "a stop for the person". The train loop also records an attempt there when it runs `accept` itself on a stacked change (`RUN_STEPS` in `landing.py`), and that stops nobody. This change only leaves `precheck`'s attempts out of the count. → bug: high: scripts/factory_records.py, docs/REFERENCE.md: The retrospective's accept stops count the train's own as-stacked accept runs, which stop nobody
- UNDONE: behaviour: plugins/factory/scripts/landing.py:558: a change that is shipped but not committed still shows its checks as `passed` after `checks.md` is edited and not run. After a passed `precheck` and a refused commit, I changed the check to `false`. `land-check` showed `passed: true`, no signals and `clear: true`. `land 001 --by auto` then committed with `Sdlc-Landed: by=auto`, and the train's next step was `close`, so the new command never ran. R12 says a record is stale when `checks.md` changed since it, and its checks then show unpassed. Fix: while the commit has failed, still require `checks.md` and the build to match what the `PASS` ran on (for example, `accept_build()` keeps giving the uncommitted digest while `_commit_failed()`; I haven't tried this). Add a test that edits `checks.md` after the refused commit, runs no `accept`, and expects the checks unpassed and `auto` refused. → dropped: fixed in round 6, where `accept_build()` keeps the uncommitted digest after a refused commit and `test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed` covers it
- UNDONE: pre-existing: plugins/factory/scripts/landing.py:1630: `_land_readiness()` asks for `accept` only at `stage: test`. So `land --by person` on a change shipped with its commit refused would commit even with its checks unpassed. This change leaves that condition as it was, and `auto` is refused by the signal. I found this by reading the code and did not run the `--by person` case. → seed: A person's landing rerun after a refused commit doesn't require unpassed checks to run
