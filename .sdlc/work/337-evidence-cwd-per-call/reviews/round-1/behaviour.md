VERDICT: PASS

The change does what the spec asks, with R1 narrowed as D1 decided.

- **327's real record:** on the base code (`HEAD`; the change is uncommitted) all 6 citations in its behaviour reply are refused as never run. With the change, none are.
- **Fixtures:** both have the same blob ids as the files committed in `c8015fc5`.
- **New tests:** the 22 test cases I ran by name pass. They cover R1–R4 and R6–R10, including the copied-reply wording, the `Replaced:` header line and the `copied` mend cause.
- **Docs (R11):** the grep finds "copied reply" in all three files.

## Notes

- **`checks.md`:** the change has none, so there are no acceptance checks to judge.
- **R5:** `tests/test_evidence_record.py` has 199 lines added and none removed, so no existing test there was edited. The suite result is the round gate record, `build/round-1.gate.md`, which passed with `Scope: round`. I did not rerun the suite.
- **R1 differs from the spec text:** only a failed call's move inside the checkout is now ignored. A successful one still counts as leaving, as D1 decided. `spec.md` still states the broader rule.
- **D2:** the open default is already in `decisions.md`, so I haven't raised it again.
- **Stop counts, for the person:** the spec expected a table of three groups summing to 41. `plan.md` has four groups summing to 50 and does not reconcile the two figures. It says the `cd` fix explains 4 of the 50. The spec says this note is not a requirement.
- **Not run:** a real mend or reask through `factory.py agent`, which is a paid model session. The test with a stand-in for the model covers that path.
- **Probe:** my script built scratch git repos in the system temp folder to judge the fixtures. I removed the folder holding the script and the base export. The two small repos it made with `mkdtemp` are still there.

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py::test_327_s_behaviour_check_reads_as_run tests/test_evidence_record.py::test_a_failed_call_s_move_inside_the_checkout_moves_nothing tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves tests/test_evidence_record.py::test_a_copied_reply_is_named_copied tests/test_evidence_record.py::test_a_reply_is_copied_only_when_its_session_ran_none_of_it tests/test_evidence_record.py::test_a_copied_reply_keeps_every_problem tests/test_evidence_record.py::test_a_replaced_line_changes_no_call_read tests/test_factory_agent.py::test_a_mending_session_records_what_it_replaced tests/test_factory_agent.py::test_each_mend_cause_comes_from_its_own_stop
$ grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py
$ uv run --group dev python -B <tmp>/tmp.fmkcn2yBxT/probe.py <tmp>/tmp.fmkcn2yBxT/base tests/fixtures
$ uv run --group dev python -B <tmp>/tmp.fmkcn2yBxT/probe.py "$PWD" tests/fixtures
$ git hash-object tests/fixtures/evidence-327-behaviour.evidence.md tests/fixtures/evidence-327-behaviour.md
$ git rev-parse c8015fc5:.sdlc/work/327-round-selector-runs-script/build/round-1.behaviour.evidence.md c8015fc5:.sdlc/work/327-round-selector-runs-script/reviews/round-1/behaviour.md
$ git diff --numstat HEAD -- tests/test_evidence_record.py
