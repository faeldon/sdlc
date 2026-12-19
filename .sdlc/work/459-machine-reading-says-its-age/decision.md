DECISION: READY

**Why:** Every reviewer passed in round 1, no CHANGE finding is open, and the gate record is green. The build follows both directions. `dur()` is untouched (R1), and the intent's Approach no longer has the "Nits taken in" line (R2). The strip shows the reading's age and a stale state, and `status` prints the age. The tests cover the 300 s and 301 s boundaries and a 2 h reading. The Outcome and Problem text still describe the `dur()` work, which the behaviour reviewer noted as not a behaviour failure.

**Open items:** None.

**Decisions to confirm:**
- SETTLED: D1: The Approach and Open questions say about 5 minutes, and `MACHINE_STALE_SECONDS = 300` is a named, commented constant in `board.html`. A test probes it at 300 s and 301 s. The bound is a display choice only, and a board that can't import the factory's constants makes the alternative worse.
- CONFIRM: D2: The build shows the age once, on the `mem` label, and a stale `cpu` label drops its figure. This deviates from the Approach's "both labels", but it follows the Outcome's example `mem ok · 3m ago`, and both labels come from one reading. The code and behaviour reviewers both read it as reasonable. It only changes how a label is worded, so the person's yes at the landing is enough.
- CONFIRM: D3: This is the code reviewer's record of the same deviation as D2, with `REASON: scope`. The build assumes the age is said once and a stale `cpu` shows no figure. The deviation is declared and the Outcome's example supports it, so the person's yes at the landing is enough.

**For the person at ship:**
- Look first at `machineLine(m, now)` and `MACHINE_STALE_SECONDS` in `scripts/board.html`, then at the `■ Machine` age in `scripts/sdlc.py`.
- No published interface is touched. `factory_records.read_reading()` is unchanged.

- IMPACT: patch — the board's Machine strip and `status` now say how old the reading is, and a stale one no longer passes for live. Nothing anyone must do differently.

**Undone items:** `notes.md` doesn't exist, so there are no unticked `- [ ]` items. Two reviewer nits remain: `status` has no `stale` word, and a docs sentence in `docs/REFERENCE.md` is ambiguous. Both are minor and unrecorded, and neither would stop a later run.
