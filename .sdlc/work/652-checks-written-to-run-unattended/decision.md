DECISION: READY

**Why:** All eleven requirements are built. Every round-1 reviewer (code, test, behaviour, docs) returned PASS, and the round gate is green. Nothing Critical or High is open. The open findings are four low nits, already marked `minor` in `findings.md`. The one open ledger line, D1, is a default that the spec answers.

**Open items**
- None. Code NIT `factory.py:5649`, code NIT `run_state.py:548`, test NIT `test_defaults.py:318` and docs NIT `README.md:~1003` are all minor and dispositioned.

**Decisions to confirm**
- SETTLED: D1: The spec answers it. Neither new record, `build/round-<N>.off-list.md` or `runs/checks-told`, is a verdict. An unvouched copy reads as none, which is today's behaviour. The code reviewer confirmed this, and `run_state._off_list()` reads the record only when the ledger vouches for it.

**What the person should see at the landing**
- SHOWN: `fix` now runs before the gate when the round has off-list checks. The builder is told once per run, and a restarted run is told again — it changes the loop's order, so it is worth seeing.
- SHOWN: `NAMES_BASE_RE` was broadened to accept `${SDLC_BASE}` and unquoted `$SDLC_BASE` — it errs to the safer side, and the code review noted it.

**A check only the person runs**
- PERSON: Run one real factory build with an off-list check, and confirm `fix` comes before the gate and `precheck` records `PASS`. The spec's Verification section reserves this paid run, and no reviewer ran it. The person runs it.

**For the person at ship**
- Start with `plugins/factory/scripts/factory.py` (`record_off_list`, `record_told`, `cmd_agent`) and `run_state.py` (`_off_list`, `loop_state`). Then read `templates/checks.md` and `builder.md`, whose shapes now pass the read-only list.
- No published interface was touched beyond what the spec's contracts name. `landing.py` is unchanged, and `READ_ONLY_PROGRAMS` is unchanged.

- IMPACT: patch — Check-writing advice and the factory's handling of off-list checks improve. Nothing a holder of the previous release must do changes, and no config key was renamed or dropped.

**Undone items**
- `notes.md` doesn't exist, so there are no unticked items.

**How to recover**
- RECOVER: templates/checks.md: fix forward: a revert restores the old advice, but a host's already-written `checks.md` files keep their own shapes. A follow-up would change the template again. A host's copy in `.sdlc/templates/` is its own and isn't touched.
