VERDICT: PASS

The change still does what the spec asks, with R1 narrowed as D1 decided, and the rework made all five changes kept from round 1.

- **Echoed exit:** a call whose non-zero exit is only the echoed one no longer counts as failed, so its move carries. The new test case expects "never ran", and the docstring says why.
- **PowerShell paths:** a path with a backslash, or a `:` outside the checkout's own prefix, is no longer read as inside. All six new shapes are in the "move away" test.
- **Part and `cd`-home runs:** the two cases are in the R8 test.
- **Call with no exit:** the background-call case is in the "failed call" test.
- **R11 check:** `checks.md` now exists with one section.
- **End to end:** 327's real behaviour record and reply still read as run. The 23 named test cases pass, including the older `cd`-home test and the R6 and mend-cause tests.

## Notes

- **`checks.md`, "R11: the docs name a copied reply and a move inside the checkout":** I expect it to exit 0 and leave the tree unchanged. I did not run it. My own search found "copied reply" in the factory README, `docs/REFERENCE.md` and `evidence.py`, and "inside the checkout" in the README and `evidence.py`. The check only reads files.
- **Suite:** the round gate record, `build/round-2.gate.md`, passed with `Scope: round`. I did not rerun the suite.
- **Existing tests:** `tests/test_evidence_record.py` has 220 lines added and none removed against `HEAD`.
- **Open defaults:** D2 and D3 are already in `decisions.md`, so I have not raised them again.
- **Not run:** a real mend or reask through `factory.py agent`, which is a paid model session. The test with a stand-in for the model covers that path.

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py::test_327_s_behaviour_check_reads_as_run tests/test_evidence_record.py::test_a_failed_call_s_move_inside_the_checkout_moves_nothing tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves tests/test_evidence_record.py::test_a_copied_reply_is_named_copied tests/test_evidence_record.py::test_a_reply_is_copied_only_when_its_session_ran_none_of_it tests/test_evidence_record.py::test_a_copied_reply_keeps_every_problem tests/test_evidence_record.py::test_a_replaced_line_changes_no_call_read tests/test_evidence_record.py::test_a_cd_home_after_a_trip_elsewhere tests/test_factory_agent.py::test_a_mending_session_records_what_it_replaced tests/test_factory_agent.py::test_each_mend_cause_comes_from_its_own_stop
$ git grep -n -e "copied reply" -e "inside the checkout" -- plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py
$ git diff --numstat HEAD -- tests/test_evidence_record.py
