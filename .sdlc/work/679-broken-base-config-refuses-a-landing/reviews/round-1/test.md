VERDICT: PASS

Every requirement in the intent has a test that fails without the change. I read the tests and the gate record, and did not run any tests myself.

## Notes
- **Close:** `test_an_unparsable_base_config_refuses_the_close` breaks a base set to `land = "pr"`. It runs both `--check` and a real close. It asserts a refusal naming `main` and the parse error. It also asserts `main`'s tip, the worktree, the remote refs and the PR record are all unchanged, and that no PR was opened. This fails against the old `else "local"` fallback.
- **Drop:** `test_an_unparsable_base_config_refuses_a_drop` covers `cmd_drop`. It also covers a drop made before the break, which is refused at its close.
- **Release and publish:** `test_an_unparsable_base_config_refuses_the_release` and `test_publish_refuses_on_an_unparsable_base_config` cover these. Both use `--check` and a real run, and assert no refs moved.
- **Record commands:** `test_an_unparsable_base_config_is_refused` covers `retro-commit` and `setup-commit` through the `@both` parametrization. `test_an_unparsable_base_config_refuses_the_move` covers the register move.
- **Factory copy:** `tests/test_land_pr.py` has a new `_unparsable` case. `tests/test_land.py` was updated so `land-check` refuses a broken base tip instead of reporting a signal.
- **Missing config:** `test_a_base_with_no_config_still_lands_locally` pins that a base with no config still closes as `local`.
- **Gate:** `build/round-1.gate.md` says `Verdict: PASS`, `Scope: round`, exit 0, and a tree unchanged by the run.
- **Checks:** there is no `checks.md`, so none to judge.
- **Tests I ran:** none. The gate record covers the suite.

- NIT: tests/test_pull_request.py:150: `_break_base` is defined in one test file and imported as `pr._break_base` by three others. A shared helper module would be tidier. {tests S low}
