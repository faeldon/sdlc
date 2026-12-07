# Decisions

- [x] D1 (code round 1, default): Should a landing reply with no `VERDICT:` line also be mended? Assuming no for 301: `landing.land_verdict()` still stops on it, as `notes.md` records. → decided: add it here
  - OPTION: leave the landing for a later change — stays within the build loop that the intent's Approach names (`run_state.py`, `--task mend`); a landing reviewer that ends after one sentence still needs a person
  - OPTION: add it here — the same failure is handled in both places; it touches `landing.py`, a sensitive path, plus `land-mend`, `land-reask` and the test that pins today's stop
  - WHY: the intent's Outcome is worded generally, but its Problem and Approach describe only the build loop
