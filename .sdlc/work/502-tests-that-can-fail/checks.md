# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Every drifted file has a disposition

R18: the notes' `## Drifted tests` says what was done with each of the ten files; only removing a
line of the notes could fail it.

```sh
notes=.sdlc/work/502-tests-that-can-fail/notes.md && for f in tests/test_factory_docs.py tests/test_factory_edits.py tests/test_indicators.py tests/test_output_checks.py tests/test_patch_round.py tests/train_driver.py tests/test_config_resolution.py tests/test_factory_depth.py tests/test_factory_seed.py tests/test_suite_shape.py; do grep -Eq "^- \`$f\`: (merged|rewritten|moved|deleted|kept)\." "$notes" || { echo "no disposition: $f"; exit 1; }; done
```

## The way to look again is written down

R19: `docs/CONTRIBUTING.md` holds the method under `## The gate`, with a lead for each of the six
shapes; only a revert of the section could fail it.

```sh
grep -q '^### A test that can fail$' docs/CONTRIBUTING.md && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'It asserts on its own stand-in.' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'Its expected value comes from the code under test.' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF "Its assertion can't fail." && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'It reads source text where the claim is behaviour.' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF "Its fake's output is exactly what it asserts" && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'Its name claims X, but nothing in it would notice X breaking.'
```

## Each rewrite was tried against a mutation

R20: the notes' `## Can it fail` names each of R1 to R12's twelve tests, and the suite's count and
time before and after; only removing them from the notes could fail it.

```sh
notes=.sdlc/work/502-tests-that-can-fail/notes.md && for t in test_a_call_kept_whole_names_why test_this_machine_reads_without_an_error test_check_sh_takes_the_share test_a_hook_written_into_a_new_repo_runs test_a_board_that_wont_reload_says_so_on_the_page test_the_column_rule_is_sdlcs_alone test_the_hand_gate_admits_by_fixed_weight_alone test_gate_refuses_and_writes_nothing test_the_board_counts_holds_by_admission test_a_round_attempt_records_its_tree_and_changed_paths test_both_take_holds_write_a_pid_token test_ship_args_and_the_fix_share_one_untracked_list; do grep -q "| \`$t\`" "$notes" || { echo "no row: $t"; exit 1; }; done && grep -Eq '^Tests before: [0-9]+ tests .* in [0-9.]+s' "$notes" && grep -Eq '^Tests after: [0-9]+ tests .* in [0-9.]+s' "$notes"
```
