VERDICT: PASS

## Notes

**Last round's kept change.** It was made. `plugins/factory/README.md:209-210` now lists "a finding no person has read," after "an open or assumed decision,". The wording matches the signal `land_signals()` adds at `plugins/factory/scripts/landing.py:1147`. Line 210 is now longer than the lines around it, which is only cosmetic.

**What the rework could change.** The two rounds' `build/round-N.files` records differ only in `plugins/factory/README.md`. I therefore didn't run the end-to-end path again. Round 2's scratch-repo run of `tell`, findings and `amend` was on code that hasn't changed since. I ran the factory docs tests and the landing test for an unread finding, and all 37 passed.

**`checks.md`, read and not run.**
- *Docs name directions, findings and the amendment:* I expect exit 0. The README, `docs/REFERENCE.md` and `AGENTS.md` still carry the directions, findings, amendment and autopilot-hold text it looks for. The rework only added words to one README line.
- *REFERENCE drops the redundant version clause:* I expect exit 0. `docs/REFERENCE.md` didn't change in this rework, and its line 314 reads as the replacement text, with no match for the old clause.

**Gate.** `build/round-3.gate.md` records PASS with `Scope: round`. I didn't rerun it or the whole suite.

**Already filed.** The `tests/test_machine.py` environment-variable failure I returned as PREEXISTING in round 2 is in code this rework didn't touch. I didn't rerun it or raise it again.

**Not run.** The spec's three live checks are the person's paid runs: a direction given during a review round, a live `- FINDING:` report and a live amendment.

## Evidence

$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && uv run --group dev pytest -q -n 1 tests/test_factory_docs.py tests/test_factory_decisions.py::test_the_landing_reads_an_unread_finding_as_no_decision

$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && diff .sdlc/work/378-mid-run-findings/build/round-2.files .sdlc/work/378-mid-run-findings/build/round-3.files

$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && grep -n 'a finding no person has read' plugins/factory/README.md plugins/factory/scripts/landing.py
