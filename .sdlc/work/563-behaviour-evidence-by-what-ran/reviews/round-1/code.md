VERDICT: PASS

I found no Critical or Required problems. I didn't run any tests. I read the diff and the gate record, and the gate is `GATE: PASS`. I read the gate record's tail, not its attempts.

I did not check the one-off replay over history's vouched behaviour records, which the plan puts in the builder's report. The tests I read cover only the committed 560 and 561 fixtures.

Requirements:
- **Record-only judge.** `_judged()` in `evidence.py` returns early for `role in RUNS_THE_CHANGE`, after the unrecorded, missing and unvouched checks, which still stop the reply. The `## Evidence` section check and `cited_commands()` come after that branch, so no behaviour reply is parsed for citations. A reply with list-item citations or no `## Evidence` at all passes whenever the latest run has a call with an exit.
- **Latest run.** The branch counts `## Run ` headers the same way `read_evidence_record()` does, so `run` and `latest` agree.
- **Refused calls.** A refused call has no exit, so a record holding only refusals or an empty latest run gives the one `RAN_NOTHING` problem.
- **Mend wording.** `MEND_MARKERS` maps `RAN_NOTHING` to the existing `no-evidence` cause. `evidence_mend()` sends the new `behaviour-evidence` part for any reply under `reviews/`, and the part says what the script now checks.
- **Builder and resolver.** Their path is unchanged. I checked it by reading the code; I didn't run their tests.
- **Prompts and docs.** `reviewer-behaviour.md` now asks for prose evidence with no `$ ` syntax. The README, the build skill and the `evidence.py` docstring match the new judgement.

## Notes
- NIT: `plugins/factory/scripts/evidence.py:1306`: `_wrong()` keeps its `role` parameter, though its `RUNS_THE_CHANGE` branch is gone and nothing in the function reads the parameter now. The plan keeps it on purpose (per `notes.md`), so I only mention it. {refactor S low}
- Done well: `RAN_NOTHING` lives beside the other refusal words, and the mend's cause is read back from the same table as the rest.
- Ran no tests or commands. The gate record shows it ran green.
