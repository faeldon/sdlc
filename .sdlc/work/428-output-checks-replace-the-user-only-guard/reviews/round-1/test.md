VERDICT: PASS

The tests cover every requirement, and each one I read can fail without the change. I checked that each test named in the plan exists. I did not run any test, and I did not run any check from `checks.md`. The gate record is the suite's result.

- **R1, R2, R9:** `tests/test_output_checks.py` has a full-intent test and a parametrised one for each missing field. It also has scaffold-line, prose-bracket, spec, plan, factory-exemption, spec-writer and `GAP_STEPS` tests. The required words are asserted.
- **R3, R4, R7:** the same file covers `sync` (with and without a tracker), `ship` (a no-write check) and `vet`, including a dropped or scaffold change.
- **R5:** `tests/test_archive.py` covers refusal before the merge, a held entry with a gap, a resumed close that still finishes, and a dropped change that closes.
- **R6:** `tests/test_output_checks.py` covers a `[bug]` without `Severity:`, a `[nit]` without `Raised by:`, an entry with no description, an older broken entry that doesn't block a good one, and a good bug that files.
- **R8:** `test_the_intents_autopilot_and_the_seed_path_write_have_no_gap` covers the autopilot and seed-path intents. `tests/test_evals.py` and `tests/test_adoption.py` run as they stand.
- **R12, R13:** `tests/test_metrics.py` covers step events inside a skill, with no skill, after another slash command, for a mention and for a factory role. It also covers `by_hand` stages and the trailer round trip, including the absent line.
- **R14:** `tests/test_retro.py` covers the escape-rate split, the per-stage `process` counts and an all-unrecorded window.
- **R15:** `tests/test_readiness.py` has the `ask` block test, and `test_uninstall_removes_the_ask_rule_setup_wrote` is in `tests/test_setup_lifecycle.py`.
- **R10, R11:** these rest on the two `checks.md` sections, plus `tests/test_feature_map.py` and the gate's drift check.

## Notes

The gate record is `build/round-1.gate.md`: `GATE: PASS`, attempt 1, `./check.sh`, exit 0, 447.1s, tree unchanged. I didn't read a test count from it.

`checks.md` has two sections.
- **No guard left** is a revert-only check. It tests that the three files are gone and that `git grep` finds no `guard.py` or `user-only guard` outside the change and retro folders. I expect it to pass, and I read it as having no side effect on the tree.
- **Consent and output checks documented** squeezes whitespace before each grep, so a rewrap won't break it, and it checks short fixed phrases. I expect it to pass.

- NIT: tests/test_output_checks.py: the R12 and R13 tests live in `tests/test_metrics.py`, while the plan names a different file for some of them. Update `plan.md`'s Tests section to match. {docs S low}
