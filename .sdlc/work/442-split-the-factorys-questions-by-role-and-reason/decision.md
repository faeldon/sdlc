DECISION: READY

**Why:** All 13 requirements (R1–R13) have named tests, and the one `checks.md` section covers R12. Round 1 is all `VERDICT: PASS`, and the gate record says `GATE: PASS`. The code reviewer found nothing needing rework. The test, docs and behaviour reviewers left only three small nits. The build matches the spec: a reasonless raise files the same bytes as before, and no stop, hold or signal reads the new `- REASON:` line.

**Open items:** None. No CHANGE is unresolved. I found no `notes.md` and no `decisions.md` in the change folder, so no decision or default is open.

**Decisions to confirm:** None.

**For the person at ship:**
- Start with `plugins/factory/scripts/factory.py`: `RAISED_RE`, `normal_reason()` and the `cmd_decisions()` filing of the reason line. The reasonless-bytes test pins that part.
- Next, look at `scripts/factory_records.py`: `ledger_reasons()`, `autonomy_counts()` and the `read_instructions()` type check. Then check the `retro.py` `_autonomy()` and `_asked_by()` changes.
- The reviewers didn't run the `checks.md` section. The code and docs reviewers also didn't read the tests or `spec.md` in full. The test reviewer noted that the reason-shape tests use hand-written shapes, not replies real agents wrote.
- The builder never saw the R7–R10 tests fail first, because the shell couldn't get a machine slot. They passed afterwards, and each one depends on the new keys.
- I found no published interface that needed the person's approval, and I'm not escalating on that ground.
  - The `RECORD_NAMES` pin and the optional `- DECISION: [kind: reason]` syntax are both named in the approved spec's *Contracts touched* and *Design*.
  - The ledger line and `LEDGER_RE` are unchanged.

**Nits the reviewers raised** (all optional, none blocking):
- `scripts/factory_records.py:1233`: `asked()` recompiles its regex on every call.
- `tests/test_factory_decisions.py:398`: no test puts a reason on a multi-line question.
- `docs/REFERENCE.md:1800`: the new `questions` sentence is long and wraps awkwardly.

- IMPACT: minor — an agent can now give a reason in `- DECISION: [kind: reason]`, which is optional and decides nothing. The retro and its report also gain new `by_role`, `by_round` and `by_reason` splits. Existing ledgers and replies read as before.

**Undone items:** `notes.md` doesn't exist, so there are no unticked items.
