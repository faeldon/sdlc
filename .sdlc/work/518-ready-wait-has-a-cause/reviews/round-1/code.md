VERDICT: PASS

I found no Critical or Required issues. I read the diff against R1–R10 and the gate record. I did not run any tests myself.

- **R1–R3 (`ready_split`, `READY_LATE`, the trailer):**
  - The late causes are claimed after the timed ones and after `gate` and `slot` are capped, using the same `taken` list. Older causes therefore keep their seconds, and `rest` stays the remainder.
  - A late key missing from `timed` is left out of the split. A key given with no spans comes out as 0.
- **R4 (`cmd_stage`):**
  - The handback row is written only after the refusals (unknown change, unknown stage, unplaced frontmatter lines) and only for `test`.
  - It uses UTF-8 and `newline="\n"`, and the printed JSON is unchanged.
- **R5 (`handbacks()`):** it lives in `run_records.py` and takes text in, datetimes out. It skips rows with another `mark` or no readable `at`. `ready_waits()` already skips rows without `since` and `until`, so mark rows add no cause there.
- **R6–R7 (`_late_spans`):**
  - `handed` runs from the later of `ready` and the latest mark at or before `end`. With no such mark it is absent, not 0.
  - `depends` matches ids with `names_change()` and skips an id with no `Close` commit or one closed before `ready`. It caps each span at `end`.
  - `_close_times()` is read only when `depends_on:` is non-empty.
- **R8 (measuring never refuses):**
  - The try block wraps only the late spans. If it raises, both late causes are dropped, the error goes to `errors` as `lead: <type>: <message>`, and no coverage word is added.
  - The `errors := []` walrus in `measure_change` is still bound before `errors` is read at line 748.
- **R9–R10 (retro and docs):** `READY_NAMES` gains both names, and `READY_SPLIT` is untouched, so each late cause's share is taken over the lines that carry its field. The `metrics.py` docstring, REFERENCE.md and the factory README all name the new fields and the handback row.

The gate record `round-1.gate.md` is green with `Scope: round`.

## Notes
- NIT: scripts/closing.py:543: the `# fmt: skip` on the hand-wrapped call lines and the walrus-in-argument at line 745 are awkward to read. A plain `errors: list[str] = []` kept above the call, as before, would be clearer. {style S low}
- Done well: the late causes cannot change an older field's value by construction, and the unreadable-record path is isolated in its own `try`, so a failure there drops only those two causes.
- Ran: nothing. I read the diff and the gate record only.
