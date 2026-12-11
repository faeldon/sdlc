---
id: 339
slug: tests-pruned-1-14
kind: plan
created: 2026-12-11
updated: 2026-12-12
---

# 339 — The slow and drifted tests are pruned again · plan

> Written by the builder after reading the code: the six slow tests measured alone and profiled,
> the drifted files read against the code they load. Read by the reviewers beside the spec.

## Files to change

- `tests/test_train.py`: the five slow train tests driven over fewer changes (`_three(..., n=)`),
  each docstring keeping its citation and saying why fewer are enough (R1, R2).
- `tests/test_retro.py`: the architecture test reads `_architecture()` alone over
  `ARCH_LOOKBACK + 1` changes, with a docstring (R1, R2).
- `tests/test_findings.py`, `tests/test_factory_seed.py`, `tests/test_factory_depth.py`,
  `tests/test_board_browser.py`, `tests/factory_helpers.py`, `tests/test_archive.py`,
  `tests/test_records_ledger.py`, `tests/test_base_ci.py`, `tests/test_work_folder.py`: each read
  against the code it loads; a stale test rewritten, merged or deleted; the module docstring
  brought up to date where it drifted (R3).
- `tests/test_factory.py`: **not touched**, by the person's direction (decisions.md R1: left to
  338, which moves its hold tests to `tests/test_holding.py`), followed over spec R3 by their
  answer to D1.
- `.sdlc/work/339-tests-pruned-1-14/notes.md` (new): the before and after times, `## Over the
  line`, `## Pruned` with one `### tests/<file>` per file (R1, R4, R5).
- `.sdlc/work/339-tests-pruned-1-14/checks.md` (new): R1–R8's acceptance checks.

Reused rather than rebuilt: `_three(tmp_path, check, n)` (already takes `n`), `drive_train()`,
`_file_an_idea()`, `sdlc.retro._architecture()` and `_kind()` (as
`test_no_base_branch_means_no_architecture` already calls them).

## Work order

1. **Measure.** The six alone, `-n 0 --durations=0`, and a cProfile of one train test: the time
   is the code's own (`_sdlc()` subprocesses ~0.7 s each, ~1,300 git calls), ~7 s per change
   landed, so the cut is fewer changes.
2. **The architecture test**: `_architecture()` alone, `ARCH_LOOKBACK + 1` changes. Its own run
   proves it.
3. **The train tests**, one at a time, each run by name after its edit: the memo-per-step test
   over one change; cancel over two; unchanged checks over one; the register move over two (a
   move before each close); the step memos over two (red tip, `aa` green, `bb` ejected). The
   step memos still drive two whole trains (11–12 s alone), so it goes under `notes.md`'s
   `## Over the line` and out of R1's check.
4a. **No test deleted or merged.** The reading found no test of something gone; the merge
   candidates each save under a second and cost a test name, so they are kept, with why.
4. **The drifted files**, one file a slice: read, edit, run that file by name.
5. **notes.md and checks.md**, each check run from the checkout root.

## Tests

- R1: `checks.md` *The six run under the line* (serial, JUnit report, 10 s each); a test over it
  is under `notes.md`'s `## Over the line` and out of the id list.
- R2: each of the six, run by name, with its assertions kept; `checks.md` *What the six prove*.
- R3: `checks.md` *The ten are touched* (nine: `test_factory.py` left to 338, D1).
- R4: `checks.md` *Each file is accounted for*.
- R5: `checks.md` *Every removed test is covered*.
- R6: `checks.md` *No portable mark is lost*.
- R7: `checks.md` *Cited tests still exist*.
- R8: `checks.md` *Tests only*.
- R9: the gate, `./check.sh`, run by the script.

## Rollback

Tests and the change's folder only: `git revert` undoes all of it. Nothing is written outside
the repo.
