---
id: 502
slug: tests-that-can-fail
kind: spec
created: 2026-12-20
updated: 2026-12-20
---

# 502 — Every test in the suite can fail: the tautological and drifted tests looked at again · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Each test is named by its function, not its line. The intent's line numbers have already drifted:
`test_a_call_kept_whole_names_why` is now at `tests/test_evidence_record.py:2260`,
`test_this_machine_reads_without_an_error` at `tests/test_factory_gate.py:1423`,
`test_check_sh_takes_the_share` at `tests/test_hand_gate.py:1292` and
`test_both_take_holds_write_a_pid_token` at `tests/test_machine.py:4394`. The audit's file
(`.sdlc/reports/test-audit/2026-12-20-tautologies.md`, ignored) is cited here and never copied.

The twelve tautological tests. Each is rewritten so it fails when the behaviour its name claims
breaks, or deleted where a named test already fails then:

1. **R1.** `test_a_call_kept_whole_names_why` (`tests/test_evidence_record.py`) asserts the parts
   `_split()` gives for each split call, `a && b || c` included, against literal expected parts
   written in the test. It no longer compares them with `command_parts()`, which is `_split()`'s
   first item. The test fails if `_split()` cuts `a && b || c` at a different place.
2. **R2.** `test_this_machine_reads_without_an_error` (`tests/test_factory_gate.py`) asserts
   `memory_pressure()` is True or False, never None, on `darwin`, where the reading is sure on any
   machine that runs the gate, and is skipped with its reason everywhere else. It still carries
   `real_memory`. It fails if the macOS reading's command or its parsing breaks. That a failed
   reading gives None stays `test_a_failed_reading_is_none`'s.
3. **R3.** `test_check_sh_takes_the_share` (`tests/test_hand_gate.py`) is deleted. Its claims are
   R13's tests: the pytest step runs with `-n "$SDLC_CPUS"`, else `auto`, and `--dist worksteal`,
   and gets `--round` only from `./check.sh --round`. R13's tests check these on the steps a real
   run of `check.sh` logs.
4. **R4.** `test_a_hook_written_into_a_new_repo_runs` (`tests/test_git_template.py`) carries
   `pytest.mark.skipif(sys.platform == "win32", ...)` and asserts with no `if`. The module stays
   `portable`, and on Windows that one test is reported skipped, not passed. A test in the same
   file reads the test's markers and fails if the skip is gone or an assertion sits under a
   platform branch again.
5. **R5.** The board's status line is built by one function in `scripts/board.html`'s
   `// ---- cards` section, named for what it does (for example `statusLine(st)`), which gives its
   text and whether it is stale. The poll calls it in place of the inline expression.
   `test_a_board_that_wont_reload_says_so_on_the_page` (`tests/test_board.py`) runs it under node
   through `_run_cards()` and asserts the exact text in three states: a `reload_error`
   (`stale · <error>`, stale), two changes needing you (`live · 2 need you`) and none (`live`). It
   carries `needs_node` like the file's other node tests. It fails if the stale text, or the
   condition that picks it, changes.
6. **R6.** The last assertion of `test_the_column_rule_is_sdlcs_alone` (`tests/test_board.py`),
   which compares `sdlc.column()` with itself, is deleted. The rule stays pinned by
   `test_status_places_each_change_under_its_board_column`.
7. **R7.** `test_the_hand_gate_admits_by_fixed_weight_alone` (`tests/test_hand_gate.py`) loses its
   stand-in for `factory.machine_pool.cpu_reading`, which core never calls. Its docstring says
   which assertion pins what. The refusal at three slots out of four, with a history that measures
   the gate light, pins that core never admits by the history. The source check pins that core
   reads neither the history nor `getloadavg`.
8. **R8.** Each case of `test_gate_refuses_and_writes_nothing` (`tests/test_hand_gate.py`) gives the
   base branch a check that writes a stamp file, and asserts the stamp is absent and the case's own
   refusal text is printed, as `test_check_refuses_and_runs_nothing` does. It fails if any of the
   seven refusals runs the check, or exits 1 for some other reason.
9. **R9.** The board halves of `test_the_machine_doc_quotes_what_the_code_prints` and
   `test_the_board_counts_holds_by_admission` (`tests/test_gate_queue.py`) render the strings the
   doc quotes through `_run_cards()` and compare the text the board builds. The function that
   builds them moves into the cards section if it isn't there now, as in R5. They fail if the board
   assembles a string other than the one the doc quotes.
10. **R10.** `test_a_round_attempt_records_its_tree_and_changed_paths`
    (`tests/test_factory_gate.py`) no longer takes its expected `Worktree:` from `worktree_tree()`.
    It asserts that `git ls-tree -r --name-only <tree>` of the recorded tree lists the checkout's
    files, `new.txt` included. It fails if the recorded tree leaves out the checkout's untracked
    work.
11. **R11.** `test_both_take_holds_write_a_pid_token` (`tests/test_machine.py`) calls core's
    `_take_hold()` and the factory's, and asserts the written token's first `-` field is
    `str(os.getpid())` for each. It no longer greps a token line. It fails if either writes another
    token.
12. **R12.** `test_ship_args_and_the_fix_share_one_untracked_list` (`tests/test_land.py`) calls
    `_ship_args()` on a fixture with an untracked file outside the change's folder, and asserts the
    argv carries what `_untracked_outside()` returns. It no longer greps `_ship_args`'s source. It
    fails if the two lists part.

The gate, the goldens and the two rules:

13. **R13.** `tests/test_round_gate.py` runs a copy of `check.sh` with stand-ins for `uv` and
    `claude` that both log their arguments. It asserts four things:
    - A plain run logs exactly five steps, in order: `ruff check .`, `ruff format --check .`,
      pytest with `-n auto --dist worksteal` and no `--round`, `claude plugin validate --strict .`
      and `claude plugin validate --strict plugins/factory`. It exits 0.
    - `SDLC_CPUS=3` gives pytest `-n 3`.
    - `--round` adds `--round` to the pytest step alone.
    - For each step a named stand-in fails (it exits 3), `check.sh` exits non-zero and logs no
      later step.

    The tests fail if `set -euo pipefail` or either validate line is deleted, or a step's exit is
    lost. `test_check_refuses_an_unknown_argument`'s docstring names both `--round` and `--rest`.
14. **R14.** With `SDLC_RECORD_PROMPTS` set, the golden check in `tests/test_prompts.py` writes the
    copy and then fails the test (`pytest.fail`), saying the copy was recorded and must be reviewed
    in the diff. The check lives in a helper that a test calls on a `tmp_path` copy, and that test
    asserts the file is written and the failure raised. The module docstring says the copies are
    snapshots, re-recorded and reviewed in a diff, no longer the script "as it was before the move".
15. **R15.** `test_release_publish_and_measuring_never_read_the_register` (`tests/test_nits.py`),
    keeping the name AGENTS.md cites, runs the code instead of grepping it. It uses a fixture whose
    register holds entries and whose history has something to release. It stands in
    `inbox_entries`, `nit_entries` and `bug_entries` with functions that raise, plus a read guard
    that raises on the register's path. Under them it runs `cmd_unreleased`, `cmd_release` with
    `check_only`, `cmd_publish` with `check_only`, and `closing.measure_change`, and asserts none
    raises. As a control, it asserts that `analyze()` raises under the same stand-ins. The skills'
    text check stays. On the code as it stands now, this test fails.
16. **R16.** `unreleased()`, given no `open_ids`, takes the open changes from the change folders
    alone (`change_dirs()` and each `intent.md`'s `stage:`), never through `analyze()`. A folder
    whose stage is shipped or dropped is not open, and one whose stage can't be read is. A test on
    a fixture with an open, a shipped, a dropped and an unreadable folder asserts that the new list
    equals the one `analyze()["open"]` gives. R15's test then passes. `status` keeps passing its own
    `open_ids`.
17. **R17.** `test_retro_commit_never_opens_the_memo` (`tests/test_retro.py`) becomes
    `test_retro_commit_never_holds_the_memo_across_its_writes`, which states 429 R12 as narrowed
    (see Contracts touched). It runs `cmd_retro_commit` on a fixture and records whether
    `sdlc._GIT_MEMO` is None at each `git add` and `git commit` the command runs. It asserts both
    are None, and that the memo was open while the report was built. As a control, it runs the same
    fixture inside an outer `sdlc.git_memo()` and asserts the recorder sees the memo held at the
    commit. It fails if the memo is ever left open across retro-commit's writes.

The drifted files, the method and the record:

18. **R18.** Each of the ten drifted files (`tests/test_factory_docs.py`,
    `tests/test_factory_edits.py`, `tests/test_indicators.py`, `tests/test_output_checks.py`,
    `tests/test_patch_round.py`, `tests/train_driver.py`, `tests/test_config_resolution.py`,
    `tests/test_factory_depth.py`, `tests/test_factory_seed.py`, `tests/test_suite_shape.py`) is
    read against the code it loads at build time. Each is then merged, rewritten, moved, deleted or
    kept. The change's `notes.md` holds a `## Drifted tests` section with one line for each file:
    the disposition, why, and for each test removed, the test that still fails when its rule
    breaks. A `checks.md` section, `Every drifted file has a disposition`, fails unless all ten
    paths appear there, each with one of those five words. `round_gate.TRIGGERS` and
    `UNTRIGGERED` name no path that no longer exists, which `test_every_trigger_path_exists`
    already checks.
19. **R19.** `docs/CONTRIBUTING.md` gains `### A test that can fail` under `## The gate`, after
    `### A scratch folder for the suite`. It says:
    - What a tautological test is.
    - The six shapes.
    - The check: name the line it protects, imagine it broken, ask whether the test would still
      pass.
    - To run the cheap syntactic flags first, then read only the hits.
    - To follow a source-text test's callees.
    - That a mutation check settles a doubt.
    - That the pinned-copy tests are not tautological.

    A `checks.md` section, `The way to look again is written down`, fails unless the heading and a
    lead for each of the six shapes are there.
20. **R20.** `notes.md` holds a `## Can it fail` table with one row for each of R1 to R12's tests.
    Each row gives the line of code the test protects, the mutation tried (that line deleted or
    inverted), and what the test did: failed after its rewrite, or the covering test named for a
    deletion. `notes.md` also holds the suite's `Tests before:` and `Tests after:` lines, each a
    count and a wall time. A `checks.md` section, `Each rewrite was tried against a mutation`, fails
    unless all twelve test names and both lines are there.

## Design

Nearly all of this is test work. It touches two pieces of production code, plus R5's and R9's move
of the board's strings into the section the tests can run.

**Release's open changes (R15, R16).** `unreleased()` calls `analyze(home)` only to get the names
of the open changes (`scripts/sdlc.py`, the `open_ids is None` branch). `analyze()` also reads the
register, through `inbox_entries()`, `nit_entries()` and `bug_entries()`, for problems that
release never shows. A new helper, `_open_change_names(home)`, walks `change_dirs(home)` and reads
each `intent.md`'s `stage:` with `frontmatter_list()`, as text, matching `analyze()`'s rule: open
unless shipped or dropped, so an unreadable stage counts as open. It returns the folder names,
which equal `analyze()`'s `f"{id}-{slug}"`. `unreleased()` calls the helper in place of
`analyze()`, and its docstring says it reads the change folders, never the register. `status`
already passes `open_ids` and is unchanged. R16's equality test holds the helper to `analyze()`'s
rule, so the two can't part without a test failing. R15's test is written first and fails on the
code as it stands. That makes it the bug fix's failing test.

**Retro-commit's memo (R17).** The code is unchanged. `cmd_retro_commit` calls `retro_report()`,
which `@_memoised` wraps in `sdlc.git_memo()`. That memo is opened on entry and emptied and set to
None on return (`git_memo()`'s `finally`), before the report's `write_text`, the `git add`, the
`git commit` and the `rev-parse` that follows. So retro-commit never holds the memo while it
writes. The test changes from "the text `git_memo` is absent" to "the memo is None at every write".
It finds the writes by wrapping `subprocess.run` and reading `sdlc._GIT_MEMO` whenever the argv
holds `add` or `commit`. The outer-memo run is the control: it shows the recorder would catch a memo
held at the commit.

**The gate's steps (R13).** `_scratch_run()` and `STUB_UV` in `tests/test_round_gate.py` already
copy `check.sh`, put stand-ins on `PATH` and log `uv`'s steps. The stand-in `claude` now logs to
the same file, and both stand-ins exit 3 when their argv matches the pattern in `STUB_FAIL`. The
existing `SDLC_SCRATCH` and `--rest` tests keep their shape. The test needs a real subprocess,
because the thing under test is a bash script and its `set -e`. It is a few short bash runs with no
real tool, so it adds well under a second.

**The board (R5, R9).** `_run_cards()` runs only the page's `// ---- cards` section under node.
The status line now sits inline in the poll, so it moves into that section as a function, and the
poll calls the function. What the page shows is unchanged. R9's strings are handled the same way
where they sit outside the section. The deploy drawer's sentence and its pin in
`test_the_deploy_drawer_is_built_by_h` are left as they are, for 501-stalled-says-how-long.

**The golden (R14).** The record branch of `test_every_prompt_matches_its_recorded_copy` moves into
a helper, `_check_recorded(told, path, record)`, that writes and then calls `pytest.fail`. The
golden test calls it with `record` read from `SDLC_RECORD_PROMPTS`. Its own test calls it on a
`tmp_path` file, so no test writes into `tests/prompts/`.

**The drifted ten (R18).** These are read at build time. Change 500 (which moves `landing.py`'s
train and patch code into modules) may land first and move what `tests/test_patch_round.py`,
`tests/train_driver.py` and `tests/test_land.py` load, so the builder reads the code as it stands
then. `tests/train_driver.py` is a helper that `round_gate.TRIGGERS` names as a shared trigger. If
it is moved or merged, `tests/round_gate.py` follows in the same commit, and
`test_every_trigger_path_exists` and `test_every_load_of_a_left_out_file_is_named` say if it
didn't. A file whose tests still test what they say is kept, and its line in `notes.md` says so.

**The record (R20).** For each of R1 to R12, the builder deletes or inverts the protected line,
runs the one test, puts the line back, and writes the row. The count and time come from one
`uv run --group dev pytest -q -n auto --dist worksteal` run before the first edit and one after the
last, on the same machine.

**Boundaries.**
- *Always:* write R15's failing test before R16's fix. Name the covering test for every test
  removed. Run each mutation and put the code back.
- *Ask first:* any edit to `check.sh` (a `[review] sensitive` path). Any change to the register
  rule's AGENTS.md line. Any rewrite of the ~38 board page-text tests beyond R5 and R9.
- *Never:* copy the audit file into the repo. Delete a test whose rule nothing else pins. Make a
  test slower than its rewrite needs. Change what the board shows, the deploy drawer's sentence
  included.

## Contracts touched

- **Release, publish and measuring never read the register** (AGENTS.md, *The register*). The rule
  is kept, and the code is brought inside it (R16). Its pin becomes behavioural under the same test
  name, so AGENTS.md's line and its citation stay true unedited.
- **429 R12, "retro-commit writes, so nothing it reads is kept."** This rule is **narrowed**, which
  is a change to an earlier change's requirement and is said here loudly. It is not in AGENTS.md;
  it lives in the test's docstring and in 429's spec in history. As narrowed: the memo is never
  open across retro-commit's writes (the report file, `git add`, `git commit`, and whatever is read
  after them). That is what R12 protects, since a memo held across a commit could serve a stale
  `HEAD`. Keeping it literal would mean taking `retro_report()` off the memo during retro-commit,
  and so losing 429 R11's single read of each record for the report. The person confirms the
  narrowing (see the questions).
- **The scripts run on Windows** (`tests/test_windows.py`). New file writes pass `newline="\n"`,
  and new text-mode `subprocess.run` calls name `encoding="utf-8"`. R4 makes the Windows job report
  a skip instead of a silent pass. R13's and R5's tests are not `portable`, as the bash and node
  tests already aren't.
- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`). Fixtures use neutral
  examples. No path outside the repo is written, and the audit file is cited, never copied.
- **The round gate's map** (`tests/round_gate.py`). Every trigger path must exist, and every load
  of a left-out file must be named. R18 keeps both.
- **Mechanism vs. judgment.** Whether a test can fail is a judgment. It goes into
  `docs/CONTRIBUTING.md` as a method (R19), not into `retro.py` as a count.
- **`[review] sensitive`.** `check.sh` is tested and never edited. `scripts/sdlc.py` and
  `scripts/board.html` are not on the list.

## Alternatives rejected

- **Narrowing the register rule to "release never writes the register".** The fix is one small
  helper, and release gets nothing from the register. A narrowed rule would still let a malformed
  register change what release reads, and AGENTS.md's line would need editing.
- **Taking `retro_report()` off the memo during retro-commit**, to keep 429 R12 literal. It costs
  R11's speed for the report, to guard against something the code already prevents: the memo
  closes before any write.
- **Splitting the two code rules into their own change.** The release fix is a dozen lines and the
  retro one needs no code. Each rewritten test and its rule pass or fail together, so splitting
  would land a red test or a test that still claims too much.
- **Deleting the twelve, not rewriting them.** Removing alone would drop the guard on rules that
  only these tests watch: the stale status line, the refusals that run nothing, the pid token. A
  test is deleted only where a named test covers its rule (R3, R6).
- **Adding "can it fail?" to the retrospective's pruning pass.** Whether a test can fail is a
  reading of the code, which the script can't count. The method is written down (R19), and putting
  it into the retrospective can come back as a seed of its own.
- **Rewriting the ~38 board page-text tests.** They are weak, not tautological, since they fail
  when a pinned line is reworded. The job is large, and the intent leaves it out. Only the board
  tests among the twelve (R5, R9) are touched.
- **Writing the method into `guide/process.md`**, the guide every host reads. The intent names
  `docs/CONTRIBUTING.md`. A guide edit reaches every host and needs `sdlc.py record`, and the guide
  already asks "how could it ever fail" in one line. Moving the method there can come later.
- **The audit's two "minor, harmless" tests** (`test_hand_gate.py`'s always-true hex check and
  `test_factory_gate.py`'s check of conftest's own lambda). Neither guards gate code. Leaving them
  costs nothing and keeps scope to the twelve.
- **Asserting a non-None memory reading on Linux too (R2).** Containers and CI runners often have
  no pressure file, so the test would fail there for reasons that aren't the code's.

## Verification

- `uv run --group dev pytest tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register -q`
  is red before R16 and green after it.
- `uv run --group dev pytest tests/test_round_gate.py tests/test_prompts.py tests/test_retro.py -k "check or record or memo" -q`
  passes.
- `uv run --group dev pytest tests/test_board.py tests/test_gate_queue.py -q` passes, and
  `pytest -rs` shows the node tests running wherever `node` is on `PATH`.
- `uv run --group dev pytest -q -m portable` passes, and
  `test_a_hook_written_into_a_new_repo_runs` shows as skipped only on Windows (in CI's Windows job).
- The mutation checks in `notes.md`'s `## Can it fail` table: each rewritten test failed with its
  protected line deleted or inverted, and passed with it restored. One check is spot-checked by
  hand on a scratch copy: removing `set -euo pipefail` from `check.sh` turns R13's red-step test
  red.
- `./check.sh` is green. Its pytest summary has no errors, and its `skipped` count is the board's
  expected pairs and the browser tests, plus R2's skip off macOS. The `Tests before:` and
  `Tests after:` lines in `notes.md` give the count and wall time each way.
- The landing reruns the change's `checks.md` (R18, R19, R20) through `accept`, and each section
  exits 0.
- Nothing here needs a person's paid run.

