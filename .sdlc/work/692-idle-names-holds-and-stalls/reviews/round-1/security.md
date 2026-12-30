VERDICT: PASS

## Notes

This change opens no new trust boundary. It adds two derived numbers, `idle_hold` and `idle_stall`, to close's `Sdlc-Lead` trailer. Both are read from three files the factory already writes on the change's own branch: `runs/held.md`, `runs/costs.jsonl` and `runs/machine-use.jsonl`. Nothing in the diff runs a command, builds a path or a shell string, touches templates or `eval`, reads or prints a secret, adds a dependency, or deletes or publishes anything.

**Threat model (STRIDE) for the one input, the branch's run records:**
- **Tampering:** a change's own branch could hold a hand-edited `held.md` or `costs.jsonl` and push its own idle split around. Those files already feed `idle_decide`, `idle_gate` and `idle_slot` the same way. The split only describes lead time: no gate, verdict or landing decision reads it. This is Info, not a finding.
- **Information disclosure:** `HELD_RE`'s match, the name of the change that was waited on, is only used to see that a hold exists. It never reaches the trailer. As the intent's constraint requires, the trailer carries numbers and names only.
- **Denial of service:**
  - Every parser fails soft. `_run_time()` catches `TypeError` and `ValueError`. `machine_use()` skips malformed rows and never raises, so `r["since"]`, `r["until"]` and `r["step"]` are always present. `hold_spans()` returns None or an empty list rather than raising.
  - `closing._idle_split()`'s call site (`closing.py:557–564`) catches any exception, writes the line without the split, and adds `idle_split=failed` to `Sdlc-Coverage`. A malformed record therefore can't fail a close.
  - `_without()` costs gaps × spans, and both are bounded by one change's run records, so it can't be made slow.
- **Spoofing, repudiation, elevation of privilege:** these don't apply. The change adds no identity, permission or write path.

**Checked:**
- The full diff of `scripts/metrics.py`, `scripts/run_records.py`, `scripts/closing.py`, `scripts/retro.py`, `docs/REFERENCE.md` and `plugins/factory/README.md`.
- The regexes `SINCE_RE`, `RELEASED_RE` and `HELD_RE`, and the `_run_time()` and `machine_use()` helpers.
- The exception handling around close's measure step.
- `metrics.py` and `run_records.py` are still pure: the diff adds no subprocess and no import of `sdlc.py`.

**Gate:** `build/round-1.gate.md` records a PASS from `./check.sh --round --remote` (Scope: round, exit 0). I ran no tests and not the gate.

**Done well:** each new cause is left out when its record can't be read, rather than written as 0, so a missing record can't pass for a measurement. The late causes only take time the earlier ones leave, so every existing field keeps its value on the same records.
