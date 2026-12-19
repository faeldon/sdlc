VERDICT: PASS

I found no Critical or Required problems. I read the diff for `landing.py`, `factory.py`, `run_state.py`, `autopilot.py`, `factory_records.py`, `sdlc.py`, `board.py` and `retro.py`, the approver prompt, and the round-1 gate record. I didn't run any tests myself. The gate record is green with `Scope: round`.

## Notes
- Requirements walked against the code:
  - R1–R4: `shown_items()`, the `shown` signal and the `land_*` printers, and `unreasoned()` rejecting an ESCALATE of SHOWN lines alone.
  - R5, R6: `look_risk()` and `ledger_risk()`, plus `ask`'s `risk` and `choices`.
  - R7: `look_filings()` and `_dispose()`, with a rerun finding each filing again by `look_mark()`.
  - R8: `unbuilt_answers()` and core's `unbuilt()` copy.
  - R9: the reconsider line filed as a blocking line, `restart_answered()`, `patch_offer()`, and `needs_of()`'s `restart it:`.
  - R10–R13: `person_steps()`, `needs_of()`'s `decide D<n>`, autopilot's refusals and hold, and `LOOK_ASKED` in retro.
  - Each has code and a named test in the diff.
- I did not check R14–R17 (the pinned copies, the prompts and docs) beyond reading the diff, and I did not run the `checks.md` sections, as instructed.
- Done well:
  - The change adds no ledger kind, and old `seen` lines still read, via `look_mark()` and `approver_line()`.
  - Autopilot's refusals are explicit (`AUTOPILOT_LOOKS`, `AUTOPILOT_RECONSIDERS`, and a hold before `finish()` answers anything).
  - A bad bug filing falls back to a seed that says why, so nothing is refused or lost.
  - The risk refusal names the exact line to write, so a mend fixes it in one try.
- NIT: `plugins/factory/scripts/landing.py:2281`: `held_looks()` rebuilds its regex with `re.escape(...).replace(":", "")`. A plain prefix match plus a `(\d+):` capture would be easier to read and wouldn't depend on how `re.escape` treats colons. {refactor S low}
- NIT: `tests/test_factory_decisions.py` (shown and risk shape tests): no real approver reply carries `- SHOWN:` or `- RISK:` yet, so the shapes are builder-invented. After the first factory run that uses them, copy a real `decision.md` into the fixtures. {tests S med}
