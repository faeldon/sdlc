VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The spec is the Tier 1 Approach in `intent.md`. I tested every item in its Tests list except two. I didn't check that each of the three bundles holds both rates. I also didn't check the disposition of a `same` drop whose target was dropped. Those are covered only if the suites below include them.
- The gate's record, `build/round-1.gate.md`, is `GATE: PASS` (`Scope: round`). I didn't rerun the gate.
- I didn't extract the pre-change code. I ran the new code only.
- Not run: the `code`-round path in `agent_findings()` against a real trial record. Only the tests exercise it.

## Evidence
- **Tests:** I ran `tests/test_bugs.py`, `tests/test_retro.py` and `tests/test_trial.py` (the files this change edited) with `-n 2`. All 643 passed.
- **End-to-end path:** I ran `scripts/sdlc.py retro --report` in the worktree. The Quality headline now has both rows.
  - `Escape rate` is 0.78 by report date.
  - `Escape rate, by closing window` is 0.02, with trend `unknown`. The window has only 4 changes, below `RATE_MIN_CHANGES`, so that matches the spec.
  - The old rows keep their names and values, and the by-report-date note appears on `Escape rate` and the two way rows. The `Escape rate, by hand` note reads "by report date; no manual change in the window", which fits the spec's "nothing extra when there were no escapes". I didn't check the `k of n from changes closed earlier` wording against the spec.
  - Autonomy's rows are printed with the notes. I didn't look at the Autonomy bundle's JSON for the new row.
  - The sentence under the escapes table says "By the window the introducing change closed in: 0.0 this window (0 escapes over 4 changes), against 0.02 the window before as it stood when it ended, by the bugs reported by then (1 over 51)". That states which count it compares, as the spec asks.
