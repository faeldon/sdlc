VERDICT: PASS

I read the diff and the tests, and the round gate's record. I ran nothing myself. `intent.md` is the only spec; this Tier 1 change has no `spec.md`. The outcome bullets map to code and tests as follows.

- **Close and `close --check`:** `closing._through_pr()` calls `sdlc._land_unread()` and refuses before any write. `test_an_unparsable_base_config_refuses_the_close` checks both modes. It asserts that nothing was merged, pushed or recorded.
- **Drop:** `cmd_drop` refuses, and a drop made before the break is refused at its close. `test_an_unparsable_base_config_refuses_a_drop` covers both.
- **Release:** `cmd_release` refuses. This is tested for `--check` and the real run.
- **`retro-commit`, `setup-commit`, register move:** each refuses through `_base_land_refusal()`. `test_record_pull_request.py` covers retro and setup, and `test_register_move.py` covers the move.
- **Publish's tag rule:** `cmd_publish` refuses, with a test.
- **A base with no config:** it still reads as the defaults, and `test_a_base_with_no_config_still_lands_locally` pins that.
- **The factory's copy:** `landing.through_pr()` and `pr_refusals()` have the same fix and a parametrized test case. `test_an_unparsable_config_is_a_commands_signal` was updated to match.

Three checks on the close logic held up.
- **A change already proposed:** it returns before the new check, so it still finishes through its pull request, as the constraints require.
- **A merge already made:** the `landed` guard reads the config as it was at the branch's base.
- **A dropped change that is not apart:** it now reaches the unreadable-config check, and the check is covered by the drop test.

The gate record (`build/round-1.gate.md`) is PASS.

## Notes
- NIT: scripts/sdlc.py:830: `_base_land()` still returns `local` for an unparsable config, and only the callers' `_base_land_refusal()` calls stop it. A new caller could forget the call. The docstring says so, so this is a known trade-off. {robustness S low}
- NIT: plugins/factory/scripts/landing.py:1327: `_base_land` repeats the wording of `sdlc._land_unread()`. This is intended, since the factory never imports `sdlc.py`. Check that a test pins the two messages together. {tests S low}
- Done well: the refusal names the base branch and says how to fix it, the tests build the break from a real committed commit, and the checkout's file is hidden with `assume-unchanged` so only the commit is broken.
