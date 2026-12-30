VERDICT: PASS

## Notes
- **No unreachable floor case** (checks.md): I expect it to pass. `REFUSED_UNFLOORED` appears 0 times in `factory.py`, so `grep -c … | grep -qx 0` exits 0.
- **The README names the new records** (checks.md): I expect it to pass. The README holds `runs/moved.<session>.md`, `build/round-<N>.finished` and `sdlc-factory-decisions.lock` once each. Both "no lock" phrases appear 0 times in `factory.py`. I counted these with `grep` and did not run the check blocks themselves.
- I did not rerun the gate. Its record, `build/round-1.gate.md`, is `GATE: PASS` (Scope: round, `./check.sh --round --remote`).
- The worktree has uncommitted changes (36 files modified) on top of base. I treated those as the change under review.
- Nothing was left unrun.

## Evidence
I ran only the named tests that bear on the spec's requirements, with `SDLC_CPUS=2`.

- **Moved-file check and concurrent writers.** I ran `tests/test_factory_edits.py` and `tests/test_factory_decisions.py::test_a_held_decisions_lock_refuses_and_keeps_the_words`. The edits file covers a reviewer that stashes stopping the run, the moved record naming who ran and its undo, the stop until the person clears it, and a git command in the old code's folder leaving the worktree alone. Together with the finished-mark tests below, 33 tests passed.
- **A round that had finished keeps its findings.** I ran `tests/test_factory_loop.py::test_a_round_that_finished_keeps_its_findings_when_a_reviewer_joins` and `test_a_finished_mark_never_narrows_a_review`. Both passed.
- **Panel and prompts.** I ran all of `tests/test_factory_depth.py`, `tests/test_prompts.py` and `tests/test_factory_decisions.py`. 451 tests passed.

I did not run the whole suite.

The spec's last verification step, watching a real factory run with parallel reviewers, belongs to the person.
