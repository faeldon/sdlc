VERDICT: PASS

I read the spec, the diff of every changed file and the gate record (green). I ran no tests myself.

## Notes

- **Done well:** `model_for()` stays pure. One `run_model()` and one `effort_for()` serve `start`, `_run_fields()` and every session start, so the question and the run can't drift apart. A writer refuses to append to an unvouched `session-start.jsonl` or `fable.md`, which closes the hole where whole-file vouching would re-vouch an agent's edit. Autopilot is guarded twice: `begin_refusals()` refuses before the one WAIT, and `agent` refuses as a backstop.
- **Builder's open default:** I agree with re-vouching a seed's moved `session-start.jsonl` in `open-seed`. The no-append-to-unvouched rule needs it, and the other options are worse.
- **Tests:** the named tests for R1–R15 exist, and the builder's round report cites the named-test runs.

- NIT: plugins/factory/scripts/factory.py:2540: `start` records the Fable round as `newest_round() + 1` (in `cmd_fable`), but `fable_recorded()` looks up `run_first()`. They differ when a build's next run has rounds and no restart. `FABLE: 3` is then written while the reader looks for `FABLE: 1`, and the builder stays off Fable after a question that said Fable. This looks unreachable today, because reask, upgrade and `stage: build` are all refused. Derive the record's round from `next_first()` when there is no restart, so the two can't diverge. {robustness S med}
- NIT: plugins/factory/scripts/factory.py:1415: `touches_sensitive()` runs `git ls-files` and the diff walk once per builder entry in `run_models()`, so twice at the two depths. `start` and `_run_fields()` both call it. Compute it once per call, or memoise it per root and folder. {refactor S low}
- NIT: plugins/factory/scripts/factory.py:5440: `record_session_start()` re-reads and re-vouches the whole file on every new session. That is fine at this size, but the file grows with each reask and landing round. {robustness S low}
