VERDICT: PASS

I found nothing Critical or Required. The 274 diff covers R1–R9. Both conflict resolutions (`PROSE` in `tests/test_prompts.py`, and the appended tests in `tests/test_factory_decisions.py`) kept both sides.

## Notes
- **Correctness:** `read_ledger()` sets `version` only for a person's own decision. Look, autopilot, settled, superseded and open lines all get None, and `answer` keeps the full text. `cmd_ask()` compares the words before the version, so a kept default with a version still counts as kept. `version_mismatches()` picks the highest round numerically, so `round-10` beats `round-2` despite the file sort. It ignores `- VERSION:` lines inside code fences. It also compares only reports up to the current round.
- **Reviewer choice (R7):** `code` is told when it reviews the round, otherwise the first expected reviewer in `REVIEWERS` order. It reads the `answered` state's reviewers, so it matches what a narrowed round actually runs.
- **Builder prompts (R5):** the versions part is appended on the builder role only, and the landing tasks are excluded. The `LAND_TASKS` early return runs before the append, which `_task` handles correctly.
- **Contract:** `factory_records.py` is untouched, `LEDGER_RE` is unchanged, and no agent's tools changed. The `decide` and `build` skills keep their one WAIT.
- **Tests:** I ran `tests/test_factory_decisions.py` and `tests/test_prompts.py` (211 passed). The prompt snapshot files for the new parts are in `tests/prompts/`.
- **Not run:** I did not re-run the full gate and did not read the landing's gate record (`build/land-1.gate.md` does not exist; `round-1.gate.md` does). I did not run the paid `run-cases` or the factory run, which the spec leaves to the person.

Done well: `answer_version()` is the one place the ` @ <version>` form is parsed, and the version stays plain text that the plugin carries and compares but never guesses or normalises.
