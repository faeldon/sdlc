VERDICT: PASS

The change does what it set out to do on 327's real record. Read from commit `c8015fc5` in a scratch repo, the base commit's code (`9bb51f90`) refuses all 6 of the behaviour reviewer's citations, and this change's code refuses none.

## Notes

- **End-to-end path:** the spec names no single command a person runs, so I ran its outcome directly. A scratch script rebuilt 327's worktree, vouched the committed record, and called `evidence_problems()` with each version of `factory.py`.
- **Fixtures:** both 327 fixtures are identical to the files committed in `c8015fc5`.
- **Copied reply, `Replaced:` line and `copied` mend cause:** I checked these only through the change's named tests, which stand in for the agent session. No paid agent session was run. The named tests gave 23 passed.
- **The narrower `cd` rule:** R1 as written would let any move inside the checkout be ignored. The build instead does so only for a call that exited non-zero, which is the answer to D1 in `decisions.md`. D3, on PowerShell, is also settled there as the assumed default, to be confirmed at landing.
- **`checks.md`, R11 (docs name a copied reply and a move inside the checkout):** read, not run. I expect it to exit 0 and leave the tree unchanged. All three files contain "copied reply". The factory README and the evidence module's docstring also contain "inside the checkout".
- **Gate:** `build/land-1.gate.md` records a PASS for `./check.sh` on build `4b5d5af1`. I did not rerun it.

## Evidence

$ uv run --quiet --with python-frontmatter --with pyyaml python3 /tmp/b337.zFUc0A/e2e.py /tmp/b337.zFUc0A/base/plugins/factory/scripts/factory.py <path-to-clone> /tmp/b337.zFUc0A
$ uv run --quiet --with python-frontmatter --with pyyaml python3 /tmp/b337.zFUc0A/e2e.py <path-to-clone>/plugins/factory/scripts/factory.py <path-to-clone> /tmp/b337.zFUc0A
$ git show c8015fc5:.sdlc/work/327-round-selector-runs-script/build/round-1.behaviour.evidence.md | diff - tests/fixtures/evidence-327-behaviour.evidence.md
$ git show c8015fc5:.sdlc/work/327-round-selector-runs-script/reviews/round-1/behaviour.md | diff - tests/fixtures/evidence-327-behaviour.md
$ uv run --quiet --group dev pytest -q tests/test_evidence_record.py::test_327_s_behaviour_check_reads_as_run tests/test_evidence_record.py::test_a_failed_call_s_move_inside_the_checkout_moves_nothing tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves tests/test_evidence_record.py::test_a_copied_reply_is_named_copied tests/test_evidence_record.py::test_a_reply_is_copied_only_when_its_session_ran_none_of_it tests/test_evidence_record.py::test_a_copied_reply_keeps_every_problem tests/test_evidence_record.py::test_a_replaced_line_changes_no_call_read tests/test_factory_agent.py::test_a_mending_session_records_what_it_replaced tests/test_factory_agent.py::test_each_mend_cause_comes_from_its_own_stop tests/test_land.py::test_a_landing_mend_records_its_cause_beside_its_line
$ grep -n "copied reply" plugins/factory/README.md docs/REFERENCE.md plugins/factory/scripts/evidence.py
