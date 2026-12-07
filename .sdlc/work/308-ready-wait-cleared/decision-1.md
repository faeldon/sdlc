DECISION: ESCALATE

**Why**
The build is in good shape: round 2 passed all five reviews, `./check.sh` is green, all eleven kept changes were made, and I found no open Critical or High finding. It escalates only because D1, D2 and D3 are choices about running agent-written commands, auto-landing and the meaning of a new trailer field, which are yours to make.

**Open items**
- No CHANGE is unresolved.
- Minor nits remain: three test gaps (test reviewer), one long line in the build skill (code reviewer) and three small doc gaps (docs reviewer).
- The security reviewer rates one exposure Medium: a read-only check such as `cat .env` would have its output written to `build/land-accept.md` before your yes. Weigh it with D1.

**Decisions to confirm**
- ESCALATED: D1: This is policy, cost and secret exposure. It lets a supervised build run agent-written commands before you have seen them, on the read-only list alone. The spec's *Contracts touched* says it needs your decision, and the stricter option costs one more paid session per change.
- ESCALATED: D2: This sets what `wait_asked` means in the `Sdlc-Lead` trailer, a published contract that can be extended but not redefined once a `Close` commit carries it. The build follows R3 and counts every question naming the change, and the spec-writer left that choice to you.
- ESCALATED: D3: This is auto-landing policy. The build keeps the "acceptance checks to run" signal, so a batch with checks never approves itself, even when they have passed. Dropping it would let agent-written checks land without your yes.

**For the person at ship**
- Look first at `cmd_precheck()` in `plugins/factory/scripts/landing.py`. It runs nothing unless every command passes `read_only_command()`, and round 2 tests cover an off-list second check and an unreadable `checks.md`.
- Published interfaces the spec's *Contracts touched* names:
  - `Sdlc-Lead` gains five `wait_*` fields. What `wait_asked` counts is still D2.
  - Core now reads `runs/ready-waits.jsonl` and the train log.
  - `verdicts` now reads `checks.md` and the accept record.
- The build skill's and land skill's questions are reworded as R9 and R11 describe.
- `train_spans()` now ends a train whose end row was lost at the next train's start. This narrows R3's "open until the close" for that one case.
- No reviewer ran a real `close` with transcripts or a full retrospective report. The split and the cause shares rest on their named tests.

**Release impact**
- IMPACT: minor — a host can newly see why a ready change waited, by cause, and a factory build now clears read-only acceptance checks before the landing asks.

**Undone items**
- UNDONE: pre-existing: [context] docs/REFERENCE.md:1581: it calls every counted attempt in `build/land-accept.md` "a stop for the person". The train loop also records an attempt there when it runs `accept` itself on a stacked change (`RUN_STEPS` in `landing.py`), and that stops nobody. This change only leaves `precheck`'s attempts out of the count. → bug: high: scripts/factory_records.py, docs/REFERENCE.md: The retrospective's accept stops count the train's own as-stacked accept runs, which stop nobody
