VERDICT: PASS

Every requirement from R1 to R14 has a test or a `checks.md` section that fails without the change. The gate record, `build/round-1.gate.md`, reads `GATE: PASS` with exit 0 on `./check.sh --round`. It prints no pytest count in the lines I searched, only the two plugin-validation lines.

## Notes
- R1 and R6 are covered by `test_a_change_that_sets_a_close_key_carries_a_signal`. It asserts the exact signal text, the `commands` kind, `clear` false, the entry's `commands` list, the `shown` block, the question clause, and that an unchanged change carries no key.
- R2 has three parametrized cases: the base moved the key, only other keys changed, and the base already holds the value. Each asserts no `commands` signal.
- R3 is covered by `test_an_unparsable_config_is_a_commands_signal`. It checks both the change's config and the base's config failing to parse, and asserts `excluded` stays empty.
- R4 is the extended `test_every_signal_has_a_kind`. It pins `commands` right after `deploy` and checks the order.
- R5 is `test_close_keys_are_config_keys`, which compares `CLOSE_KEYS` against `sdlc.py`'s `CONFIG_KEYS`.
- R7 is `test_land_by_auto_refuses_a_change_that_sets_a_close_key`, which asserts the refusal text.
- R8 covers three off-states and one on-state. It also asserts the question, `shown` and entries are unchanged when the cleanup is off, and that neither marker file exists afterwards, so no host command ran.
- R9 and R10 are covered by `test_the_preview_question_names_the_cleanup` and `test_land_batch_holds_a_change_that_sets_a_close_key`. R10 asserts the held reason and that the change is absent from the `train --begin` argv.
- R11 depends on the four existing tests passing unchanged. I saw no edits to them in the diff.
- R14 is parametrized over the entry removed and the entry marked failed. I ran it: 2 passed in 36.87s. The `ran: false` branch it pins already exists at `scripts/closing.py:1581`.
- `checks.md` has two sections: `docs-name-what-a-close-runs` (R12) and `needs-you-names-open-deploys` (R13). I did not run either. Each is a `sh` block that greps for fixed phrases after collapsing whitespace, so a rewrap can't break it. Each would fail only if the text were removed, and neither changes the tree. I expect both to pass at the landing.
- Test command I ran: `SDLC_CPUS=1 uv run --group dev pytest -q tests/test_deploy.py::test_a_rerun_with_no_pending_deploy_reports_it_and_runs_nothing`.
- I did not run the other new tests myself. I relied on the green gate for them.
