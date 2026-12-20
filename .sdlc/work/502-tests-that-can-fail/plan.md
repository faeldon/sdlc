---
id: 502
slug: tests-that-can-fail
kind: plan
created: 2026-12-20
updated: 2026-12-20
---

# 502 — Every test in the suite can fail: the tautological and drifted tests looked at again · plan

> Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
> this — the value is that Claude read the codebase first. Copy the approved plan
> from ~/.claude/plans/ and trim it to the sections below.

## Files to change

- `scripts/sdlc.py`: `_open_change_names(home)` (new helper beside `unreleased()`), read from
  `change_dirs()` and each `intent.md`'s `stage:`, parsed as `load_change()` parses it
  (`frontmatter.load`), not by `frontmatter_list()` as the spec's Design has it: a frontmatter
  YAML can't parse but whose text says `stage: shipped` is open to `analyze()` and would be
  closed to a text read, and R16's equality test holds the two to one rule (a `[default]`
  decision in the round's report). `unreleased()` calls it in place of `analyze()` when given no
  `open_ids` (R16). Nothing else.
- `scripts/board.html`: `statusLine(st)` (new) in the `// ---- cards` section, giving
  `{text, stale}`; `poll()` calls `say(line.text, line.stale)` with it (R5). What the page shows is
  unchanged. R9's strings are already built in the cards section (`machineLine()`, `gateQueue()`),
  so nothing moves for R9.
- `tests/test_evidence_record.py`: R1, literal parts.
- `tests/test_factory_gate.py`: R2 (darwin-only, sure reading), R10 (`ls-tree` of the recorded
  tree against `git ls-files --cached --others --exclude-standard` taken before the gate).
- `tests/test_hand_gate.py`: R3 (delete `test_check_sh_takes_the_share`), R7 (drop the
  `cpu_reading` stand-in, docstring), R8 (stamp check and each refusal's text).
- `tests/test_git_template.py`: R4 (skipif, plain assert, a marker-reading test).
- `tests/test_board.py`: R5 (run `statusLine()` under node), R6 (delete the self-compare and the
  `_cards(repo)` it needed).
- `tests/test_gate_queue.py`: R9, the board halves rendered through `test_board._run_cards()`. The
  machine doc test's board half becomes a sibling test marked `needs_node`, so its `status` and
  factory halves still run where node isn't; `test_the_board_counts_holds_by_admission` renders
  the meter's title from the `machine_use()` it read, and carries `needs_node`.
- `tests/test_machine.py`: R11, call both `_take_hold()`s.
- `tests/test_land.py`: R12, call `_ship_args()` on a real repo fixture.
- `tests/test_round_gate.py`: R13, the stand-in `claude` logs, both stand-ins fail on
  `STUB_FAIL`; the four assertions; `test_check_refuses_an_unknown_argument`'s docstring.
- `tests/test_prompts.py`: R14, `_check_recorded()` and its test; the module docstring.
- `tests/test_nits.py`: R15, behavioural, same name.
- `tests/test_nits.py`, beside R15: R16's equality test.
- `tests/test_retro.py`: R17, renamed, behavioural, with its control.
- The ten drifted files (R18), read first by three read-only Explore agents, each lead read again
  before it is acted on: eight rewritten, two kept, none moved, so `tests/round_gate.py` is
  unchanged (notes.md, *Drifted tests*).
- `docs/CONTRIBUTING.md`: `### A test that can fail` (R19).
- `.sdlc/work/502-tests-that-can-fail/notes.md` (new): `## Can it fail`, `## Drifted tests`,
  `Tests before:` / `Tests after:` (R18, R20).
- `.sdlc/work/502-tests-that-can-fail/checks.md` (new): R18's, R19's and R20's sections.

`check.sh` is not edited (`[review] sensitive`, the spec's *Ask first*).

## Work order

Each slice is one requirement's test, red first where it is new behaviour or a rewrite whose
mutation shows the old test blind, then the code if any, then the mutation of its protected line
(the row of R20's table), put back by Edit.

1. Tests before: one full run through `factory.py check 502` before any edit (done: the count
   and time go into `notes.md`).
2. R15 then R16: R15's behavioural test, red on the code as it stands; `_open_change_names()`
   and R16's equality test; R15 green.
3. R17: the memo recorder test and its control.
4. R13 then R3: the stand-ins log every step; the four assertions; delete
   `test_check_sh_takes_the_share`. The mutations run on scratch copies of `check.sh` only,
   through a script outside the repo that points `test_round_gate.ROOT` at each.
5. R14: `_check_recorded()` and its test; the docstring.
6. R5: `statusLine()` in the cards section, the poll calls it, the node test. R9: the board
   halves rendered. R6: the deletion.
7. R1, R2, R4, R7, R8, R10, R11, R12: one test each.
8. R18: the agents' leads read against the code, each file's disposition acted on, `notes.md`'s
   `## Drifted tests`.
9. R19: the CONTRIBUTING section.
10. R20: the table, `checks.md`, tests after (a second full run).

## Tests

- R1: `test_a_call_kept_whole_names_why`. R2: `test_this_machine_reads_without_an_error`.
  R3: covered by R13's tests. R4: `test_a_hook_written_into_a_new_repo_runs` and
  `test_the_hook_test_skips_on_windows_and_asserts_plainly`. R5:
  `test_a_board_that_wont_reload_says_so_on_the_page`. R6: covered by
  `test_status_places_each_change_under_its_board_column`. R7:
  `test_the_hand_gate_admits_by_fixed_weight_alone`. R8: `test_gate_refuses_and_writes_nothing`.
  R9: `test_the_board_counts_holds_by_admission`, `test_the_machine_doc_quotes_what_the_code_prints`
  and its board sibling. R10: `test_a_round_attempt_records_its_tree_and_changed_paths`. R11:
  `test_both_take_holds_write_a_pid_token`. R12:
  `test_ship_args_and_the_fix_share_one_untracked_list`.
- R13: `test_check_runs_every_step_in_order`, `test_check_gives_pytest_the_share`,
  `test_check_round_reaches_pytest_alone`, `test_check_stops_at_a_red_step`.
- R14: `test_a_recorded_copy_fails_the_run_that_wrote_it`.
- R15: `test_release_publish_and_measuring_never_read_the_register`.
- R16: `test_release_reads_the_open_changes_as_analyze_does`.
- R17: `test_retro_commit_never_holds_the_memo_across_its_writes`.
- R18, R19, R20: `checks.md` sections (acceptance checks: only a revert of the notes or the doc
  could fail them).

## Rollback

`git revert` undoes all of it: the change writes nothing outside the repo, publishes nothing and
migrates no data. The audit file it cites stays ignored and untouched.
