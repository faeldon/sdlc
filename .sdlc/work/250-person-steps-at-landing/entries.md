# 250-person-steps-at-landing — entries

## [2026-12-04-35] [nit] `test_person_steps_read_the_run_s_builder_reports` covers the restart cutoff but not the upgrade round (`read_upgrade()`), which R2 also names.

Raised by the test review of 250-person-steps-at-landing, round 1: tests/test_factory_loop.py: `test_person_steps_read_the_run_s_builder_reports` covers the restart cutoff but not the upgrade round (`read_upgrade()`), which R2 also names. Add a case with `round-N.upgraded.md`

Theme: tests
Paths: tests/test_factory_loop.py
Cost: S
Value: med
Raised by: 250-person-steps-at-landing (correctness)
