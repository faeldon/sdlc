VERDICT: PASS

The tests cover each outcome in the intent. This is a Tier 1 change, so the intent's Outcome and Approach stand in for a spec.

Coverage of the outcomes:
- **Gate, `Fallback:` and busy-park records:** the new tests in `test_factory_gate.py` and `test_factory_park.py` cover a pass and a fail. They check that the token, the listed pattern and a 100-line key are absent, and that the record is still vouched for.
- **Acceptance-check record:** `test_land_checks.py` covers a fail and a pass.
- **Hand-gate record:** `test_hand_gate.py` covers a fail and a pass. A change's own `factory.toml` is ignored, and the base branch's `[evidence] redact` patterns are used.
- **Key longer than the cut:** `test_a_key_whose_start_was_cut_is_hidden_to_its_end`.
- **The two corrected shapes:** `test_a_comparison_hides_the_value_after_it` and `test_a_test_id_keeps_its_name`.
- **Cleaning twice:** `test_cleaning_twice_is_cleaning_once`.
- **Older records:** `test_an_older_record_is_refused_then_cleaned_then_accepted` covers the refuse, clean, accept sequence.
- **Person's own files:** `test_a_persons_file_is_not_searched_for_credentials`.
- **Bisect on a hidden name:** `test_a_test_id_its_record_hides_part_of_names_none` in `test_failed_gate.py`, plus `test_the_bisect_s_mark_is_the_records`.
- **A new writer can't skip the cleaner:** `test_every_writer_of_command_output_cleans_it`.

Each test can fail: the builder's report records a deliberate break for each one, seen red and then restored. I didn't rerun those breaks.

## Notes
- The gate record `build/round-1.gate.md` shows `GATE: PASS`, `Scope: round`, exit 0.
- I ran `tests/test_record_redaction.py tests/test_failed_gate.py tests/test_hand_gate.py` in the foreground and got 133 passed.
- The change has no `checks.md`, so there are no acceptance checks to judge.
- The builder's DECISION about leaving `runs/parked.md` out of the older-record scan is `[default: spec]`. The intent names only the gate, acceptance-check and hand-gate records for older text. The change leaves the park out, and I agree. A park is removed by the next gate attempt that isn't busy, and new ones are already cleaned.
- NIT: tests/test_record_redaction.py:169: `test_every_writer_of_command_output_cleans_it` parses source text, so a renamed cut helper could drop out of its search without it failing. Assert that the search finds at least the known writers. {tests S med}
