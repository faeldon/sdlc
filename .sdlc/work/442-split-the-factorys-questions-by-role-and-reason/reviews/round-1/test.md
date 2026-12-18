VERDICT: PASS

Every requirement R1–R13 has a named test or check. I found no gap, and the targeted tests pass.

## Notes
- **R1/R2:** `test_a_raised_decision_reads_its_reason_in_every_shape` has 12 parametrised shapes. They cover no reason, `: spec`, `:spec`, ` :  Spec `, `: spec gap`, an empty `: `, and each before `(supersedes D1)`. It asserts the filed kind, the text and the reason. If the reason line were dropped, it would fail.
- **R3:** `test_a_reasonless_raise_files_the_ledger_it_did` compares the whole `decisions.md` against a fixed text.
- **R4–R8:** The named tests exist in `tests/test_factory_decisions.py` and `tests/test_retro.py`.
- **R9/R10:** `test_retro_autonomy_splits_the_questions` and `test_autonomy_text_names_questions_by_role_and_reason` exist.
- **R11:** `RECORD_NAMES` gains `QUESTION_REASONS` and `QUESTION_REASON_RE`.
- **R13:** The wrong-type rows are in both `test_a_row_of_the_wrong_types_is_a_problem` and `INSTRUCTION_TEXTS`, so the pin covers both copies. Each wrong type is checked to leave exactly one row and the problem `line 2: not a line or close row`.
- **Reader of agent text:** `RAISED_RE` only widens, and a line with no colon inside the brackets matches as before. The reasonless-bytes test pins that. No new refusal is added.
- **Gate:** `build/round-1.gate.md` says `GATE: PASS`, with `./check.sh` at exit 0.
- **checks.md:** The one section, *Reasons are taught and described*, has the right form. It joins and squeezes whitespace before `grep -F`, so a rewrap can't break it, and it writes nothing, so the tree stays unchanged. I didn't run it, as the process doc forbids. I expect it to exit 0, given the diff touches all 8 agent prompts, the README, `factory.py`'s docstring and REFERENCE.md.
- **Test run:** `SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_factory_decisions.py tests/test_retro.py tests/test_supervisor.py tests/test_modules.py -k "reason or autonomy or wrong_types or instruction_readers or shared_name or record_readers"` gave 64 passed.
- **Real replies:** The reason shapes are hand-written, not copied from past agent replies. Nothing in the change calls for more, because the reason is optional and a malformed one is still read, never refused.
- NIT: tests/test_factory_decisions.py:398: no case puts a reason on a multi-line question (a reason plus continuation lines) {tests S low}
