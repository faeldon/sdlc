---
id: 339
slug: tests-pruned-1-14
kind: spec
created: 2026-12-11
updated: 2026-12-11
---

# 339 — The slow and drifted tests are pruned again · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions, each checked in the code at this checkout:

- The intent's times come from `retro.test_times`, which runs the whole suite under `-n auto`. So they are wall-clock times under load, not each test's own cost (`.sdlc/config.toml`, line 78; `retro._times()`).
- `retro` calls a test slow at `SLOW_OVER` (10) times the median and at least `SLOW_LEAST` (1 s), among the `TOP` (10) slowest. It lists at most `TOP` drifted files (`scripts/retro.py` 69–72; `scripts/indicators.py` 59). So the ten drifted files are a capped list, and pruning them may bring others into view.
- A test file stops reading as drifted only when a change touches it. Its last change then gives it the code that change touched that it loads, and this change touches no code (`indicators.drifted_tests()`). A file that is read and confirmed but not edited stays drifted.
- Five of the six slow tests drive a real train through `drive_train()` or `train --run`. Each landing step's `ship` and `close` is a `uv run --script` subprocess (`needs_uv`, `tests/train_driver.py`). That is where their time goes.
- `test_the_architecture_block_stays_small_however_large_the_repo` builds 200 files and 40 closed changes. It then calls the whole `retro()`, every section, when the only thing it asserts is `architecture` (`tests/test_retro.py` 2224).
- The paths of several drifted files are named in code and docs: `scripts/sdlc.py`, `scripts/factory_records.py`, `plugins/factory/scripts/factory.py`, `scripts/ci_reading.py`, `scripts/trackers/github.py`, `pyproject.toml`, `tests/conftest.py`, `.sdlc/SDLC.md` and `.sdlc/REVIEW.md`. `.sdlc/REVIEW.md` also cites two tests in `tests/test_findings.py` by name.

The requirements:

R1. Each of the six slow tests, or the test that replaces it, takes at most 10 s when run alone and serially (`-n 0`) on the build machine. The check is the `checks.md` section *The six run under the line*. It runs the six node ids in one serial pytest with `--junitxml`, then reads the report with `uv run --group dev python -c`. It exits non-zero if a case is missing, skipped, failed, or over 10 s. A test that can't get under the line is named in `notes.md` under `## Over the line`, with the measured time and the reason. It is left out of the check's id list, so the exception can be seen in the diff.

R2. Each of the six still proves what its docstring cites. Its docstring keeps the citation, and the test keeps these assertions:
- `test_the_step_memos_change_no_step` (326 R5): a train driven to `done` both with `git_memo` stood out and as shipped. It ejects a change, prints at least six comparable steps, and both runs' readings are equal.
- `test_train_run_cancels_between_steps` (147 R7): `--cancel` with no loop refuses. A cancel during a review lets that step finish, removes the cancel file, and leaves the train under way with no `Close`. A rerun lands every change.
- `test_unchanged_checks_run_as_stacked_without_a_stop` (185 R2): every `accept` reading is cleared `as approved`. Each landed `land-accept.md` holds two `Build:` lines with different commits.
- `test_a_register_only_move_lands_with_no_new_gate` (270 R2, R3): under `[land] moves = 1`, two register moves are counted apart from `moves`. There is one gate at the tip and one PASS attempt. No change is stacked or reviewed twice.
- `test_each_landing_step_opens_one_memo_for_its_call` (326 R3): all five step tags are seen, each with its memo the right way round, and no memo outlives its step.
- The architecture test: more closed changes than `retro.ARCH_LOOKBACK`, `lookback.changes == ARCH_LOOKBACK`, and the block under 8,000 characters of JSON.

The check is each test itself, plus the `checks.md` section *What the six prove*. It greps `tests/` for each cited id (`326 R5`, `147 R7`, `185 R2`, `270 R2`, `326 R3`) and for `ARCH_LOOKBACK` in the architecture test.

R3. Each of the ten drifted files is touched by this change: `tests/test_findings.py`, `test_factory_seed.py`, `test_factory_depth.py`, `test_board_browser.py`, `factory_helpers.py`, `test_archive.py`, `test_records_ledger.py`, `test_factory.py`, `test_base_ci.py` and `test_work_folder.py`. That makes this change each file's last change, so the next `retro` no longer lists it. The check is the `checks.md` section *The ten are touched*: `git diff --name-only` from the merge base with `main` lists all ten.

R4. `notes.md` has a `## Pruned` section with one `### tests/<file>` heading for each of the ten files. Under each heading:
- the code the file loads, read against;
- one line for each test rewritten, merged or deleted, giving its old name, what happened to it, and the reason;
- one line covering the tests kept. Kept tests need no row each, since the ten files hold 379 tests.

The check is the `checks.md` section *Each file is accounted for*. It greps for all ten headings.

R5. A test deleted or merged away from the ten files names its cover: the `tests/<file>.py::<test>` id that still proves what it did, or `nothing needs to: <why>`. The check is the `checks.md` section *Every removed test is covered*. It lists the `def test_` lines the diff removes from the ten files and from `test_train.py` and `test_retro.py`. Each name must appear on a `## Pruned` line in `notes.md`, and every cover id there must collect (`pytest --collect-only -q <ids>` exits 0).

R6. No `portable` mark is lost. The number of tests collected under `-m portable` is no lower than at the base, minus the removed portable tests whose cover R5 names and which itself collects under `-m portable`. The check is the `checks.md` section *No portable mark is lost*. It compares `pytest -m portable --collect-only -q` counts at the base (`git stash` is out, so it uses a read of `git grep -c 'mark.portable'` at the merge base) and at the head, with the notes' `(portable)` rows taken off.

R7. No file is renamed or deleted under `tests/`. Every test name that `AGENTS.md`, `.sdlc/REVIEW.md`, `.sdlc/SDLC.md`, `docs/*.md`, `README.md`, `plugins/factory/README.md` or a file under `scripts/` or `plugins/` cites, and that is defined in a file this change touches, is still defined. The check is the `checks.md` section *Cited tests still exist*. It tests `-f` on each of the twelve paths, and greps each cited name taken from the touched files at the merge base as a `def` in `tests/`.

R8. Nothing outside `tests/` and the change's own folder changes: no file under `scripts/`, `plugins/`, `.sdlc/round-tests.py`, `check.sh`, `round-check.sh`, `pyproject.toml` or `docs/`. The check is the `checks.md` section *Tests only*: `git diff --name-only` from the merge base, filtered to `tests/` and `.sdlc/work/`, leaves nothing.

R9. `./check.sh` is green. That includes `tests/test_suite_shape.py`, so a fixture argument a rewrite stops using is dropped, and `tests/test_modules.py`, `tests/test_windows.py` and `tests/test_nothing_local.py`, unchanged in what they pin. The check is the gate itself.

## Design

**Measure first.** Before editing, the builder runs each of the six alone (`-n 0 --durations=0`) and records the times in `notes.md` as the before figures. Then the builder profiles each one (`--durations`, or `python -X importtime` / `cProfile` around the test body) to find where its seconds go. The two measures differ: the intent's 25–38 s are under load, and the alone times are what R1's check can rerun steadily.

**The train tests (five).** Cuts that keep R2's assertions, in this order of preference:
1. Fewer changes, where the claim doesn't need three. `_three(..., n=2)` already exists. For example, the cancel test needs only a step in flight and a rerun. The step-memo test needs a bisect and an ejection, which two changes still give when the tip is red and the first is green. The register-move test needs two moves, one before each close.
2. A ready host built once and copied. A function-scoped copy of a template built by `_repo()` and `_ready()` would stand in for rebuilding it in every test. This applies only where the copy is a plain directory copy, with no worktree whose `.git` file points at the template. Otherwise the copy is made with `git worktree repair`, or this way is dropped.
3. Splitting a test that checks two claims in one long drive into two shorter drives. The step-memo test runs a train twice, off and on. It could compare a train that stacks, gates, bisects and ejects in one run against a recorded reading list, only if that keeps 326 R5's claim that the memo changes no step. If it doesn't, both runs stay and the cut comes from 1.

A shared fix goes in `tests/train_driver.py` or `tests/factory_helpers.py` (touched anyway for R3), never in `tests/conftest.py` unless every file needs it.

**The architecture test.** It answers its own open question by measuring. It would call `sdlc.retro._architecture(root, cfg, None, [], sdlc.retro._kind(cfg))` directly in place of `_retro(root)`. It would build the 40 changes with fewer files each (`ARCH_LOOKBACK + 10` changes, each of 5 files, with no 200-file seed commit if the size bound still holds). If the profile shows that `_architecture()` itself takes the time on a 40-change history, that is the code's cost, which this change may not touch (intent's Constraints). The test goes under `## Over the line` with the profile's figure, and a `- [ ]` line in `notes.md` becomes a seed at ship.

**The drifted files.** For each file, the builder reads the code `drifted_tests()` says it loads (`retro --json`'s `tests.drifted[].code`) against the file's tests, and gives each test one of four outcomes:
- **kept**: still right, through the path the code takes;
- **rewritten**: tests something that still exists, but through a helper, flag or record shape that moved;
- **merged**: two tests that build the same fixture to check one claim each become one;
- **deleted**: tests what no longer exists, with its cover or its `nothing needs to`.

A file where every test is kept still needs one real edit for R3. That edit brings its module docstring up to date with the code it covers and the change that confirmed it, never a whitespace change. `test_board_browser.py` is marked `browser` and skips without Chromium. Its reading is done on a machine with Chromium, or `notes.md` says it wasn't and why (Verification).

**Order with other work.** 336 touches only `tests/test_round_tests.py`, which this change doesn't list (its intent, *Files & components*). The hold-module seed (2026-12-11-10) is not opened, and plans to split `test_train.py` and `test_land.py`. The overlap is `test_train.py`, not `test_factory.py`. So this change doesn't wait, keeps `test_factory.py` in scope, and leaves `depends_on: []`. Whichever lands second rebases over the other's edits to `test_train.py`.

## Contracts touched

- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`). New test data uses neutral slugs (`aa`, `bb`, `cc`, `reopen-drafts`), and the notes cite changes by requirement id inside this repo's own tests, as the tests already do.
- **The scripts run on Windows** (`tests/test_windows.py`, `portable`). R6 keeps every portable mark or its portable cover. A rewritten portable test keeps `encoding="utf-8"` on each text-mode `subprocess.run` and `newline="\n"` on each `write_text`.
- **The suite's shape** (`tests/test_suite_shape.py`). A rewrite drops any built-in fixture argument it stops using (R9).
- **Modules loaded by path; copies pinned** (`tests/test_modules.py`, `test_hand_gate.py`, `test_records_ledger.py`). `test_records_ledger.py` is one of the ten. A test that pins a copy of `factory.py`'s parsing in `factory_records.py` is kept or rewritten to pin the same copy, never deleted for a weaker one (intent's Constraints).
- **Doc claims stay true** (REVIEW.md, *A doc's claim the change made false*). R7 keeps every file path and cited test name, so no doc and no script changes (R8). That includes `test_the_trailer_never_counts_an_agent_finding` and `test_finding_by_names_every_factory_reviewer`, which `.sdlc/REVIEW.md` names.
- **Script dependencies** (`pyproject.toml`'s `dev` group). Nothing is added, and no timing plugin (`pytest-timeout`) comes in: R1's check reads pytest's own JUnit report.

No invariant needs to change.

## Alternatives rejected

- **A time limit in the suite itself** (a `pytest-timeout` mark, or a conftest hook that fails a slow test). Either adds a dependency or ties a test's pass to the machine's load during every gate. That is a flaky red tip in a train, which costs more than the slow test. The line is held by an acceptance check, run alone, at landing.
- **Holding the line at 30 s under `-n auto`, as 310 did.** All six already sit near or under it. That line measures how loaded the machine was, so the change could pass by doing nothing.
- **Marking the six `slow` and leaving them out of `check.sh`.** That takes them off the tip gate, where the train's contracts are checked, and the intent wants the gate cheaper, not narrower.
- **Letting a confirmed file stay untouched and drifted.** The intent's outcome wants `retro` to read the files as no longer drifted, and only a change touching a file does that. A docstring brought up to date is a real edit, where a whitespace touch would be gaming the reading.
- **Speeding up `retro._architecture()` if it is the cost.** That is code, which the intent's Constraints keep out without the spec's say-so. It goes to a seed instead.
- **Waiting for the hold-module seed's split of `test_train.py`.** It isn't opened, and its split moves these tests without making them faster.

## Verification

- `./check.sh`: green, with pytest's `skipped` count no higher than at the base, apart from `browser` tests on a machine without Chromium.
- `uv run --group dev pytest -q -n 0 --durations=0 <the six ids>`: each at most 10 s, matching R1's check. `notes.md` shows the before and after figures side by side.
- The person runs `retro.test_times`'s command from `.sdlc/config.toml` (the whole suite under `-n auto`, several minutes) on the base and on the branch. They record the total seconds and the six tests' times under load in `notes.md`. Healthy: the total is lower, and none of the six is in the `slow` list. This is a host-machine timing, so it belongs to the person, not to an unattended check.
- After landing, the next `/sdlc:retro`'s `tests` block: none of the ten files in `drifted` (others may appear, since the list is capped at `TOP`), and fewer `slow` entries. This can only be read after the `Close` commit.
- `test_board_browser.py`, read on a machine with Chromium installed (`uv run --group dev playwright install chromium`, then `pytest -q tests/test_board_browser.py`): every test passes and none skips. Otherwise `notes.md` says it was read without running.
- Each `checks.md` section passes from the checkout root (`factory.py accept` or `/sdlc:ship`), leaving the working tree clean.

