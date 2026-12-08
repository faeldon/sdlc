# Decisions

- [x] D1 (code round 1, default): A `--recheck` (the skill sending a draft back once, before showing it) leaves no record while it runs, so the card will read `waiting on you: spec draft` during it. Assuming this is accepted and stated in `_spec_progress()`'s docstring. → decided: the assumed default, confirmed when landing
  - OPTION: accept and document it — nothing new is written; the card is wrong for the length of one automatic recheck
  - OPTION: have `factory.py agent` touch `spec-writer.sessions` when it resumes — recheck and revise both read running; it adds a write the intent ruled out and reaches `factory.py`
  - WHY: the intent says the step is read from what the run already writes
