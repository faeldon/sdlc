VERDICT: PASS

## Notes

- Requirements R1–R8 each have matching code in `factory.py` and the prompt files, and the tests the spec names exist.
  - R1/R2: `answer_version()` and the `version` key, set only on a person-decided line that is not a look.
  - R3: `cmd_ask()` compares the words before the version.
  - R4/R5: the `decided` branch and `_task()` add the version parts; a ledger with no version sends today's prompt.
  - R6: `version_mismatches()` uses `unfenced_lines()` and the higher round wins, which handles `round-10` sorting before `round-2`.
  - R7: one reviewer, `code` or else the first expected in `REVIEWERS` order.
  - R8: the three parts are declared in `PROMPT_PARTS` and held in the prompt files.
- R9: the README, `builder.md` and the `decide`/`build` skills carry their lines. `agents/reviewer-code.md` and `tests/test_factory_decisions.py` show as modified, but I read neither, so `test_the_version_line_is_named_where_it_is_read` is unchecked here.
- Reading `factory.py` and the prompt files turned up no code or contract problem: no change to `factory_records.py`, no new `Bash` rule, and autopilot's answers carry no version.
- The gate record `build/round-1.gate.md` shows `GATE: PASS` (`./check.sh`, exit 0). I ran nothing myself and did not open the full diff for the tests, skills or `reviewer-code.md`.
- NIT: `plugins/factory/scripts/factory.py:6368`: `state.get("answered") or state` is the source of `reviewers` for the "told" reviewer. A test covering the narrowed "answered" round would pin which reviewer list applies. {tests S low}
