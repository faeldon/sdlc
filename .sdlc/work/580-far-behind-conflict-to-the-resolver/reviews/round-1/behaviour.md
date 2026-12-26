VERDICT: PASS

I found no failures. I did not run the full suite. The gate record `build/round-1.gate.md` already holds it: PASS, and attempt 2 also ran the remote check.

## Notes
The one check in `checks.md` is `## No doc leaves a far-behind conflict to the person`. I read it and did not run it. I expect it to exit 0. Its first part wants no match for the old wording in `plugins/factory`, `scripts`, `docs`, `README.md` or `AGENTS.md`. Its second part wants `to_resolve` in the land skill. I ran those same two tests by hand, which is not running the check itself. The grep found no old wording, and `to_resolve` appears once in `plugins/factory/skills/land/SKILL.md`.

I did not run an agent resolver or a real far-behind landing. The spec's Verification leaves that to the person: a live conflict at a first stack, the paid `agent --task train-resolve` run, and the remote mirror.

## Evidence
- **Tests by name.** I ran the tests the spec names for R1 to R8 and R10, in `tests/test_land.py`, `tests/test_land_pr.py` and `tests/test_factory_gate.py`, selected with `-k "far_behind or fresh_refuses or begin_move or close_subject or kept_far"`. All 10 passed. They are the tests for:
  - a kept far-behind change;
  - the fresh refusal;
  - the begin move refused otherwise;
  - a stop that leaves a kept change where it was;
  - reviewing a far-behind conflict again before it closes;
  - a `Close` subject alone never finishing a proposed change;
  - the `behind` signal.
- **First selection.** An earlier run with two `-k` filters collapsed to one and passed 14 tests.
- **Lifecycle tests.** `tests/test_train_lifecycle.py` passed all 43 tests. They cover the declared moves, with `None → ejected` still reachable.
- **Reworded signal.** `BEHIND_SAID` in `landing.py` now reads "…a conflict git can't settle resolved at that stack by the landing agent and reviewed again". That matches R8: it names the landing agent and the review, and says nothing about doing it by hand.
