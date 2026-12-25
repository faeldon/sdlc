VERDICT: PASS

Every requirement R1–R16 has a test or a `checks.md` section, and the tests I ran pass. I judged R15 and R16 (the two `checks.md` sections) by reading them, and I did not run them.

## Notes

- **Gate:** `build/round-1.gate.md` is green. It records Attempt 1 with Scope round, Exit 0 and Tree unchanged.
- **Tests I ran:** I ran `pytest -n 2 tests/test_factory_gate.py -k remote` plus the named tests for R11 to R14 and R1. All 17 passed.
  - R11: `test_train.py::test_a_remote_round_pass_is_reusable`
  - R12: `test_round_gate.py::test_check_remote_hands_75_back`
  - R13: `test_remote_gate.py::test_the_budget_fits_the_gate_timeout`
  - R14: `test_remote_gate.py::test_every_gh_call_names_github_com`
  - R1: `test_config_resolution.py::test_round_remote_is_a_commands_key`
- **Coverage by requirement:**
  - R2 to R10 are covered by the `test_factory_gate.py` remote tests. I read R2, R3, R4 and R5 in full.
  - The R2 test fails if any hold is of kind `gate` or `SDLC_CPUS` is a gate's share.
  - The R3 test is parametrised on 0, 1 and 3, and asserts `round_check`'s marker is absent.
  - The R4 test reads the live holds and `SDLC_CPUS`.
  - The R5 test checks one attempt and the summed `Seconds:` and `Waited:`.
- **`checks.md`, R15:** greps `.sdlc/config.toml` for the two command lines and the comment. I expect it to pass, and it can fail on a revert.
- **`checks.md`, R16:** squeezes whitespace before grepping short tokens, so a rewrap won't break it. I expect it to pass.
- **Run:** the command above gave 17 passed in 66.5s.
