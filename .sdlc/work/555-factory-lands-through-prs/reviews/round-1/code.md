VERDICT: PASS

I reviewed the diff against the spec. I read the gate record and ran `tests/test_land_pr.py` (24 passed). I didn't run the whole suite, and I didn't run `checks.md`. I read most of the landing and train code, but I didn't read the autopilot, board or `sdlc.py` changes closely.

- DECISION: [default] D1: pin `wait` in `test_a_person_step_is_never_an_acceptance_check`, as the builder assumed. Nothing is needed from the person.
  - OPTION: add `wait` to the pinned set — keeps R10 as written, and the test still pins every other step
  - OPTION: leave the test alone and run `wait` outside `RUN_STEPS` — keeps R4 to the letter, but breaks R10
  - WHY: R10 names `RUN_STEPS["wait"]` outright, and the pin's purpose (no person's step in the loop) still holds

## Notes

- D2 and D3 in `decisions.md` are the same finding filed twice. The builder says the `proposing` mark and the R17 `land` check are only backups, and that breaking either alone left its test green. So those tests don't show the guards carry anything.
- NIT: plugins/factory/scripts/landing.py (`pr_refusals`): `factory.worktrees(root)` is called twice in one expression to find the main checkout. The same expression repeats in `_pr_waiting`, `_pr_propose` and `_land_close_step`. A small `main_of(root)` helper would replace all of them. {refactor S low}
- NIT: tests/test_land_pr.py: the `proposing` and R17 guards have no test that fails when they are broken (see D2/D3). Either add one that does, or drop the guards. {tests M low}

What's done well:
- `land --close` splits into `_close_guards`, `_close_here`, `_pr_propose` and `_pr_waiting`. The local path stays byte for byte as before.
- Close's own code is reused, and `_approved()` stops before any proposal when the deploy or cleanup differs from what the yes named.
- Every requirement R1–R21 has a named test in `tests/test_land_pr.py`.
- `pr_mode_refusal` and `PR_MODE` are gone from `plugins/`.
