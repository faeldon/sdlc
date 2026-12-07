VERDICT: PASS

- DECISION: [default] Should a landing reply with no `VERDICT:` line also be mended? Assuming no for 301: `landing.land_verdict()` still stops on it, as `notes.md` records.
  - OPTION: leave the landing for a later change — stays within the build loop that the intent's Approach names (`run_state.py`, `--task mend`); a landing reviewer that ends after one sentence still needs a person
  - OPTION: add it here — the same failure is handled in both places; it touches `landing.py`, a sensitive path, plus `land-mend`, `land-reask` and the test that pins today's stop
  - WHY: the intent's Outcome is worded generally, but its Problem and Approach describe only the build loop

## Notes

All four Outcome bullets have code, and the new behaviour has tests:
- **Ladder:** a reviewer reply with no verdict and an approver reply with no decision both go `mend`, then `reask`, then `hand`.
- **Mend wording and cause:** each says what the script found and is recorded as `verdict-lines` or `decision-lines`.
- **Unchanged cases:** `unanswered()` is false for a missing file, so that role still reads as `missing`. `preamble()` and `decision_preamble()` keep their meaning.
- **Behaviour check:** resuming it on a no-verdict reply keeps its earlier calls, because the evidence record is appended to.

- NIT: plugins/factory/scripts/factory.py:5480: `WAYS_WHY["mend"]`, which the board's drawer shows, says the reply "lacked its ## Evidence, or held answers that disagree", which is wrong for a reply with no verdict or decision line; add "or no answer line the script reads" (the two board fixtures' `stopped.md` carry the same sentence) {docs S med}
- NIT: plugins/factory/scripts/run_state.py:213: the comment over `mendable` still names only "verdict lines that disagree in the last round" {docs S low}
- NIT: plugins/factory/scripts/factory.py:6408: `late` holds "no `DECISION:` line at all", which also covers a reply that never decided; a name like `none_read` says that {style S low}

**Done well:** `unanswered()` and `verdict_unread()` sit beside `preamble()` without widening it. The shared `_ladder` test checks the whole sequence for both roles, including resumed versus fresh sessions and the recorded cause.

**Ran:**
- The two new ladder tests in `tests/test_factory_agent.py`: 2 passed.
- `tests/test_prompts.py` with `test_a_stop_names_its_way`: 97 passed.
- I did not run the gate. `build/round-1.gate.md` records PASS (`./check.sh`, exit 0); the part of its output I read shows no test count.
