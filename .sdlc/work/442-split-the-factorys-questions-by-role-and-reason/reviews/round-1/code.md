VERDICT: PASS

I read the diff, the spec and the gate record. I ran no tests myself, because the gate record (`build/round-1.gate.md`) is green and covers the suite. I found nothing that needs rework.

## Notes
- Each spec requirement I walked through (R1–R13) has code and a named test:
  - **R1–R4:** `RAISED_RE` takes anything but `]` after the colon, so no reason shape can lose the question. `normal_reason()` is pure and `raised_decisions()` returns the reason as its seventh field.
  - **R3:** `decisions` files the `- REASON:` line last under its ledger line, so a reasonless raise files the same bytes as before.
  - **R7–R9:** `autonomy_counts()` always sets `mark` before the `asked()` call, so no stale value leaks between lines.
  - **R8–R9:** The `asked()` call fires only for the marks that `retro.py`'s `asked` sum counts: answered, kept, changed, seen and checked. So `questions` equals `blocking + default + look`. Lines filed before this change fall under `unknown`.
  - **R5:** `ledger_reasons()` is core's own reader. It resets on any unindented line, so a `- REASON:` line is never attached to the wrong ledger line.
  - **R13:** The type checks are in both copies of `read_instructions()`.
  - **R10:** `_asked_by()` is left out when `questions` is 0 and when a report has no `by_role` key.
- The prompt and doc updates cover every file R12 names.
- The `run_state.py` change is the one other caller of `raised_decisions()`, updated for the new tuple width.
- NIT: scripts/factory_records.py:1233: `asked()` recompiles its `(\S+) round (\d+)` pattern on every call. Hoist it to a module constant next to `LEDGER_RE` {style S low}

I didn't re-read the new tests in detail, so I haven't confirmed that the reason-shape tests are built from replies real agents wrote.
