VERDICT: PASS

Every requirement has a test or a `checks.md` section that fails without it. The gate record is green and I did not run anything.

- **R1:** `test_pr_checks_and_pr_rest_are_config_keys` covers the defaults and the resolved output. A parametrized test rejects `"check"`, `["check", ""]`, `["check", 3]` and `[[]]`. A third test covers the warning where `land` isn't `pr`. The re-recorded `setup.json` is covered by the existing drift gate.
- **R2:** `test_pr_gated_is_read_from_the_base_branch_alone` and `test_a_change_naming_its_own_pr_checks_is_gated_in_full` cover a change's own worktree, a direct train and a local base.
- **R3:** `test_a_pr_landing_naming_no_checks_runs_check_at_its_tip` runs only `check` and writes no `Scope:`.
- **R4:** the leak-scan-and-`pr_rest` test asserts that only `rest` ran. The leak-hit test asserts a red attempt with nothing run. The bisect test asserts `pr_rest` runs more than once, and the no-`pr_rest` test asserts the leak scan alone decides.
- **R5:** a pure test covers `covers()`, and an integration test covers a base that stops naming the checks.
- **R6:** the archive tests cover the parse. The `close --check` tests are in `tests/test_pull_request.py`. The builder's report says each break was checked.
- **R7:** `test_a_merge_past_a_named_check_is_never_finished` is parametrized over the check states and asserts the change isn't finished, `/sdlc:close 001` is named and a `passed` merge does finish.
- **R8:** the red-check test asserts the move to `live` with `reproposes`, a vouched `Scope: pr` FAIL, and that nothing is pushed and the proposals file is unchanged. The next reading names the change at fault. A separate test treats an unvouched record as forged.
- **R9:** `test_a_patched_red_is_proposed_again_by_close_itself` asserts a new push, the same pull request number, `reproposes` cleared and a reading on the new head.
- **R10:** the autopilot stop test, the halted-round test, and the `--eject` and `--stop` assertions cover it.
- **R11:** covered in `tests/test_land.py`, `tests/test_metrics.py` and `tests/test_retro.py`.
- **R12:** archive tests cover the parse. `pr-check` is tested through the fake `gh`, and `land-check`'s refusal is tested.
- **R13:** wording is asserted in both modes.
- **R14:** the exact-ref test runs against a real bare remote.
- **R15:** covered by the `checks.md` section.

## Notes

- NIT: `.sdlc/work/708-pr-landing-remote-check-is-the-gate/build/round-1.md`: R8 says the FAIL attempt names each failing check's conclusion and link. The builder wrote `lint: failing, <pr url>/checks`, and its own decision line flags that as a default. The test asserts only `"lint: failing, "`, so a missing link wouldn't be caught. Assert the URL, or have the arbiter confirm the spec's wording. {tests S med}
- NIT: `tests/test_land_pr.py`: the builder's notes say R7's `unknown` word on a merged pull request is tested only in the pure test. Adding `unknown` to the integration parametrization would close that gap. {tests S low}
- `checks.md` *docs name the pull-request gate*: I expect it to pass.
  - I did not run it.
  - The tokens `rest-pr`, `["check"]` and `gate=pr` are absent from the base's docs and present now, so the section can fail.
  - `rest-pr` appears in the REFERENCE.md config line.
  - The multi-word `grep -z` patterns use `[[:space:]]+`, so a rewrap won't break them.
- The gate record `build/round-1.gate.md` is `./check.sh --round --remote`, `Scope: round`, PASS, exit 0.
- I ran no tests myself.
