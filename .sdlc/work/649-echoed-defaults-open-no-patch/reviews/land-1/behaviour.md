VERDICT: PASS

The end-to-end path does what the intent says. The change adds a reading rule to `unbuilt_answers()`: a reviewer's kept default that names a builder default the build follows is built with it. I found no failures.

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- The intent names no command path beyond the reading itself. I ran the closest one, the change's own tests, and they cover `unbuilt_answers()` and its copy `run_records.unbuilt()`.
- I read the code against the Outcome's four conditions, and each holds:
  - A reviewer default that names a `D<m>` builder default the build follows (kept, confirmed or settled) is skipped, so `ask --answered` says `ship`.
  - A default that names no builder line still reads `kept`.
  - A default that names a builder line the person answered with an alternative, or left open, still reads unbuilt. `echoes_followed_builder()` requires each named line to be a `default` that is settled or decided kept or confirmed.
  - A line raised by another reviewer doesn't count, because the source must start with `builder`.
- A superseded builder line is followed to the line that replaced it, with a loop guard.
- `run_records._echoes_followed_builder` mirrors `factory.py`'s `echoes_followed_builder()`. The mirror is pinned by `tests/test_modules.py`, which passed.
- The decide skill's `rebuild` paragraph now matches the code.
- The builder's D1 and D2 in `decisions.md` are already settled by the approver.

## Evidence
I read the intent and the diff from `7188b0c...HEAD`, which touches `factory.py`, `run_records.py`, the decide skill, the README and the tests.

The gate record `build/round-1.gate.md` is PASS, with `Scope: round` and exit 0. I didn't rerun the gate.

I ran only the two named test files, with 2 workers: `tests/test_factory_decisions.py` and `tests/test_modules.py`. Result: 415 passed in 44.6s. Those files include the new tests for the 594 and 588 ledger lines read as built, and for the cases that stay unbuilt (the named line answered otherwise, open, raised by another reviewer, or no line named).
