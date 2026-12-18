VERDICT: PASS

All three changes kept from round 1 were made.

- **R11 push test:** `test_release_pushes_the_base_branch_then_each_tag` (`tests/test_release_units.py:511`) runs against a bare remote with two units, in two cases.
  - **With `[git] push = ["release"]`:** it asserts that the remote's `main` equals the local `main`. It also asserts that the remote holds all four unit tags. Without the push loop in `cmd_release`, the remote would keep its old `main` and miss the two new tags, so the test fails.
  - **Without `release` in `git.push`:** it asserts that the remote's `main` and tag list are unchanged.
- **R17 `portable` marks:** nearly every new test now carries `portable`. The four that don't (`test_release_makes_every_unit_in_one_commit`, `test_a_failed_unit_step_leaves_main_as_it_was`, `test_publish_pushes_each_unit`, and the one at line 454) each say in their docstring that they run a host `sh` command (`echo >>` or `exit 1`).
- **`docs/REFERENCE.md`:** the `[[release.unit]]` sample now follows `due_after_days` and ends the `[release]` block, just before `[retro]`.

## Notes
- NIT: tests/test_release_units.py:222: the `BAD` table's `"version_files beside units"` case is special-cased twice inside the test body, which is hard to follow {tests S low}
- NIT: tests/test_release_units.py:249: the `"a tag with a placeholder of its own"` case asserts only the prefix `release.unit writer: tag`, which a wrong refusal reason could also satisfy {tests S low}
- Gate: `build/round-2.gate.md` is PASS (`./check.sh`, exit 0, 437.7s, tree unchanged).
- The only test run was `SDLC_CPUS=2 uv run --group dev pytest tests/test_release_units.py -q -n 2`: 30 passed in 6.31s.
- `checks.md` was not run and not reviewed in this round.
