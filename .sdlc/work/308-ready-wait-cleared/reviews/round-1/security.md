I've finished reading the diff and the decisions ledger. The review is below.

VERDICT: PASS

## Notes

**Trust boundaries looked at.** The main new boundary is `precheck`: agent-written commands from `checks.md` now run under the build's yes, before the person has seen them. Close also gains a new input, the train log in the git common dir.

- **Tampering / elevation of privilege (`precheck`, `landing.py:1319`).** No check runs unless every command passes `read_only_command()`. That is autopilot's bar (`hold_causes()`), and the build question now names it in so many words. Any other command runs nothing and records a held attempt. `factory.py accept` stays never pre-approved, and the skill grants no rule for it. The step accepts only `stage: build` with a decision in, a `checks.md`, and an accept record that is vouched (`_unvouched_refusal`). It checks that record again after the run, in `_accept_attempt()`. The read-only check and the run read the same `checks.md` once the builder session has ended, so there is no live TOCTOU window. Whether this bar is enough, or whether the approver's judgement should be added as the train requires, is already raised as D1 (an open default). I'm not raising it again.
- **Information disclosure.** `read_only_command()` passes `cat .env` inside the checkout, as its docstring says. If a builder wrote such a check, the last `GATE_TAIL` lines of its output would go into `build/land-accept.md`, which is committed when the change lands. Before this change the same output was written only by `accept` behind the person's yes. Now it is written before the yes, but only into the uncommitted worktree. The landing still shows every check: it reads "passed" only as a label. D3 keeps the "acceptance checks to run" risk signal, so a batch with checks never approves itself, and the record reaches history only after the person's yes on a question that shows the command. I'd call this Medium, not High. It is the same exposure the landing already had, and it argues for D1's stricter option if the person wants it.
- **Spoofing / tampering (inputs to close's split).** `ready_waits()` and `train_spans()` skip any row that is malformed or out of order. `_ready_split()` runs inside `_lead_line()`'s `try/except`, so a corrupt train log costs only the lead figure and never the close. The trailers carry only numbers. The train log is appended under the git common dir, which any process running as that user can already write. Nothing reads it as a verdict, so a forged row can only skew a metric.
- **Denial of service.** `_log_train()` drops any write error rather than refusing. `write_train(None)` catches an unreadable state file, so a train's stop can't fail on it.
- **Autopilot.** `land_batch()` skips `accept` only when `_accept_state()` reads a current vouched `PASS` on the build and `checks.md` as they stand. A stale or held record still runs `accept`, and the train runs the checks again on the stacked tip.

**What I checked:**
- Read `intent.md`, `spec.md` (R7–R12 and the open questions), `decisions.md`, and the diffs of `landing.py`, `factory.py`, `run_state.py`, `autopilot.py`, `closing.py`, `factory_records.py` and the build skill.
- Read `read_only_command()`, `checks_clearance()` and autopilot's `hold_causes()` to compare the bars.
- Read the gate record: `round-1.gate.md` is a PASS of `./check.sh`. I ran no tests.

**Done well:**
- `precheck` reuses `_accept_attempt()` and `_write_accept()` instead of a second writer, so vouching before the write applies to both.
- A held attempt's `Held:` line is never read as a verdict.
- `accept_build()` gives the same digest at `build` and at `test`, so a check that passed during the build can't be carried onto a different build.
