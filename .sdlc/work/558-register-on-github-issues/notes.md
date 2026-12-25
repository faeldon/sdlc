# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

## Round 1, second session

A first builder session wrote the plan, the code and the tests and stopped before its report. This
session read the tree it left, proved each requirement's test fails when its code is broken,
fixed what the gate would have refused (ruff, two pinned lists in `tests/test_modules.py`,
`tests/test_windows.py`'s script list, the setup record, AGENTS.md's 400-line map cap), and
corrected docs that overclaimed (the board shows no age; `next` is the change number's command).

AGENTS.md's Architecture section was exactly at its 400-line cap (507 R1) before this change. To
fit R22's six section updates, the touched blocks were re-wrapped and three details moved behind
the pointers that already lead to them: the deploy record's states (`DEPLOY_LIFECYCLE`, and
REFERENCE.md's `land_deploy`), which steps write the ship marker (REFERENCE.md, the ship marker's
paragraph), and how `run_records.py` is found (*The factory*). Each is still said there.

## Round 1, third session

The second session also stopped before its report. A third read the tree, broke each
requirement's code again and saw its test go red, put it back, and ran the full check; the code
is as the second left it.

## The train's git bound

`tests/test_train.py`'s `TRAIN_GIT_BOUND` was 515, and the base branch's train made exactly 515
git calls (measured on a `git archive` copy of the base commit). This change's reading of the base
branch's `[register] backend` first made it 545, then 563 once `_BASE_CONFIGS` was reset per
in-process call as a fresh process starts it (`tests/in_process.py`'s `RESET`). Cut back to 532:

- `base_config()` reads the base's config once a process, keyed by the branch's name, in one
  `git show` (it was a `rev-parse` of the blob on every `register_of()`, then `_config_at()`'s
  two calls). A command whose own step moves the base branch (close's merge) keeps the register
  it began with, which is R1's rule, a change can't switch its own; the board, which outlives
  commands, empties the reading at each `state()`.
- The factory's `register_on_issues()` asks git with the argv its other base-config readers give
  (`show <base>:.sdlc/config.toml`), so a step's git memo answers it.

What is left is one `show` per sdlc command that reads the register (+9 in the train) and the
factory's check in steps with no other config reader (+4, with their `rev-parse`). The bound is set
to 532, the count exactly (a decision in the round's report).

## The board's copy-only reading

The board set `register_github.copy_only = True` on the module and never put it back, so in the
remote gate a close test that ran after a board test in the same worker refused to read GitHub.
`copy_only()` is now a context manager, counted under a lock for the board's threads, held by a
decorator on `board.state()` for that reading alone; `test_the_board_reads_the_register_cache`
checks that a reader after it asks GitHub again.

## Left open

- [x] R8's `_Run.once()` skips a `done` write and looks for a `sending` one on GitHub, but neither → seed: 2026-12-26-2
  is what the rerun tests rest on: the fresh read in `plan()` already shows a landed holder or
  comment (so it is `skipped`), and the tracker's label, link and close calls compare first. With
  either skip broken, `test_a_stopped_filing_reruns_once` and `test_a_stopped_retirement_reruns_once`
  stay green; with the record's `resumed` read broken, both fail. A test whose listing lags a write
  (GitHub's search index does) would prove the two skips; or they could go, if the fresh read is
  judged enough.
- [x] Bug retirements on issues carry no `Sdlc-Retired:` trailer (no commit), so retro counts none → seed: 2026-12-26-3
  until 2026-12-24-20 reads issue history: the spec left this open for the person.
