# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2591ac0e-f72f-4905-939e-18045c250cf2
Task: land-review

### Call 1

Command:
    cd .sdlc/work/502-tests-that-can-fail && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat build/round-*.gate.md | tail -20; git diff f10b44e83694105ceedae537e61b1ebbca00a932...HEAD --stat
Exit: 0
Output:
     tests/test_config_resolution.py                    |    2 +-
     tests/test_evidence_record.py                      |   13 +-
     tests/test_factory_depth.py                        |   21 +-
     tests/test_factory_docs.py                         |   35 +-
     tests/test_factory_edits.py                        |    9 +-
     tests/test_factory_gate.py                         |   26 +-
     tests/test_factory_seed.py                         |   24 +-
     tests/test_gate_queue.py                           |  100 +-
     tests/test_git_template.py                         |   24 +-
     tests/test_hand_gate.py                            |   53 +-
     tests/test_land.py                                 |   34 +-
     tests/test_machine.py                              |   24 +-
     tests/test_nits.py                                 |  124 +-
     tests/test_output_checks.py                        |   36 +-
     tests/test_patch_round.py                          |   28 +-
     tests/test_prompts.py                              |   54 +-
     tests/test_retro.py                                |   54 +-
     tests/test_round_gate.py                           |   83 +-
     tests/train_driver.py                              |    9 +-
     63 files changed, 6209 insertions(+), 229 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/502-tests-that-can-fail && sed -n 80,300p .sdlc/work/502-tests-that-can-fail/spec.md; cat .sdlc/work/502-tests-that-can-fail/checks.md; head -30 .sdlc/work/502-tests-that-can-fail/build/round-1.gate.md
Exit: 0
Output:
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 444.0
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update

### Call 3

Command:
    uv run --group dev pytest tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register tests/test_round_gate.py tests/test_prompts.py tests/test_retro.py -k "check or record or memo or register" -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 56%]
    .......................................................                  [100%]
    127 passed in 21.15s

### Call 4

Command:
    grep -n "Drifted tests" -A14 .sdlc/work/502-tests-that-can-fail/notes.md | head -30; grep -n "^Tests before\|^Tests after" .sdlc/work/502-tests-that-can-fail/notes.md; grep -c '^| `test_' .sdlc/work/502-tests-that-can-fail/notes.md
Exit: 0
Output:
    50:## Drifted tests
    51-
    52-Each file read against the code it loads now, three read-only agents first, each lead read again
    53-in the code before it was acted on.
    54-
    55-- `tests/test_factory_docs.py`: rewritten. `test_a_doc_naming_a_changed_path_calls_it_in` passed
    56-  with clause (b) of `docs_review()` deleted: its root `AGENTS.md` sits above every path, so (c)
    57-  called the reviewer in first; it now names the path from a reviewed `site/a.md`, by path, by
    58-  file name, and a doc naming neither. Two rows of `test_ship_and_the_factory_join_by_the_same_rule`
    59-  had the same fault: one is now the file-name row on `site/a.md`, the other a row that doesn't
    60-  join. Deleted `test_the_full_depth_counts_docs_in_every_round`:
    61-  `tests/test_factory_loop.py::test_max_runs_is_shown_before_the_cost_is_approved` fails when the
    62-  docs reviewer's `+ 1` in `max_runs()` goes.
    63-- `tests/test_factory_edits.py`: rewritten. `test_a_reviewer_is_not_watched` now shows the
    64-  reviewer's session ran and edited the ledger; `test_a_persons_write_row_vouches_no_record`
    41:Tests before: 7527 tests (7458 passed, 69 skipped) in 539.45s, one run of `factory.py check 502`
    43:Tests after: 7536 tests (7467 passed, 69 skipped) in 453.42s, the same command on the same
    0

### Call 5

Command:
    cd .sdlc/work/502-tests-that-can-fail && notes=notes.md && for t in test_a_call_kept_whole_names_why test_this_machine_reads_without_an_error test_check_sh_takes_the_share test_a_hook_written_into_a_new_repo_runs test_a_board_that_wont_reload_says_so_on_the_page test_the_column_rule_is_sdlcs_alone test_the_hand_gate_admits_by_fixed_weight_alone test_gate_refuses_and_writes_nothing test_the_board_counts_holds_by_admission test_a_round_attempt_records_its_tree_and_changed_paths test_both_take_holds_write_a_pid_token test_ship_args_and_the_fix_share_one_untracked_list; do grep -q "| \`$t\`" "$notes" || echo "no row: $t"; done; for f in tests/test_factory_docs.py tests/test_factory_edits.py tests/test_indicators.py tests/test_output_checks.py tests/test_patch_round.py tests/train_driver.py tests/test_config_resolution.py tests/test_factory_depth.py tests/test_factory_seed.py tests/test_suite_shape.py; do grep -Eq "^- \`$f\`: (merged|rewritten|moved|deleted|kept)\." "$notes" || echo "no disp $f"; done; grep -Eq '^Tests before: [0-9]+ tests .* in [0-9.]+s' notes.md && echo ok1; grep -Eq '^Tests after: [0-9]+ tests .* in [0-9.]+s' notes.md && echo ok2; cd ../../..; grep -q '^### A test that can fail$' docs/CONTRIBUTING.md && echo h; for s in 'It asserts on its own stand-in.' 'Its expected value comes from the code under test.' "Its assertion can't fail." 'It reads source text where the claim is behaviour.' "Its fake's output is exactly what it asserts" 'Its name claims X, but nothing in it would notice X breaking.'; do tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF "$s" || echo "miss $s"; done
Exit: 0
Output:
    ok1
    ok2
    h

