VERDICT: PASS

Each requirement from R1 to R9 has a named test that would fail without it. R10 to R12 are covered by sections in `checks.md`. I didn't run the checks. I read each section's `sh` block and judged it.

- **R1–R3:** `tests/test_factory_decisions.py` holds `test_tell_records_a_clarified_direction_with_the_persons_words`, `test_tell_answers_a_finding_with_a_clarified_text` and the parametrized `test_tell_refuses_a_clarified_write_it_cannot_record`.
- **R4:** `test_a_clarified_tell_mid_session_is_the_persons_write` is in `tests/test_factory_edits.py`.
- **R5:** `test_a_clarified_sub_line_is_read_by_no_ledger_reader` is in `tests/test_modules.py`.
- **R6:** `tests/test_supervisor.py` has `test_instruct_records_a_clarified_line_with_the_persons_words`. It also adds refusal cases to `test_instruct_refuses_and_writes_nothing`: no from-file, an empty one, the same words, a from-file without `--clarified`, and an agent session. The `--set`, `--list`, `--close` and `--hook` combinations are covered too.
- **R7:** the `clarified_from` cases (text, null, absent, and the invalid `3` and `["said"]`) are in the pinned reader test in `tests/test_modules.py`. The `status` and `board` assertions are in `tests/test_status.py` and `tests/test_board.py`.
- **R8:** `test_status_shows_a_clarified_instructions_own_words` is in `tests/test_status.py`.
- **R9:** the golden prompts are regenerated, and `test_the_direction_part_names_a_clarified_line` is in `tests/test_factory_docs.py`.

The gate record `build/round-1.gate.md` shows `GATE: PASS`, with `Scope: round` and `Exit: 0`. I ran the clarified, instruction and `instruct_refuses` tests by name: 38 passed in 6.83s.

## Notes
- **R10 check:** it greps short fixed phrases after squeezing whitespace, so a rewrap can't break it. It should pass now and fail if the skill prose is reverted.
- **R11 check:** same approach, scoped to *Words about the queue* in the skill and *Recording instructions* in `orienting.md`. I expect it to pass.
- **R12 check:** it scopes each doc section with `awk`, and its last clause also requires the old "with no words or words over more than one line" wording to be gone. I expect it to pass. It leaves the tree unchanged.
- **Reader-of-agent-text rule:** this change doesn't add or narrow a reader of agent-written text. The sub-line is written by `tell`, which is refused in agent sessions. So the real-replies requirement doesn't apply.
- I tried a second read-only `git diff | grep` to confirm the R5 coverage. It exited 75 because the machine's slots stayed short, and a retry ran fine. Nothing my verdict rests on was left unrun.
- Tests run: `uv run --group dev pytest -q -n 2 -k "clarified or instruct_refuses or instruction_readers or open_instructions or persons_open_instructions" tests` (38 passed).
