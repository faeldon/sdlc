---
id: 602
slug: warn-before-actions-budget-runs-out
kind: plan
created: 2026-12-26
updated: 2026-12-26
---

# 602 — Warn before the remote gate's Actions budget runs out · plan

> Written by the builder after reading `tests/remote_gate.py`, `factory.py`'s `_held_run()`,
> `_gate_step()` and `_remote_check()`, `run_records.py`'s `CLAUDE_SEEN` path, `sdlc.py`'s
> `machine_use()` and status's `■ Machine` section, and the spike's functions.

## Files to change

- `tests/remote_gate.py`: the forecast (`forecast()`, `figures()`, `WARN_SHAPE`), the readers
  (`budget_of()`, `usage_of()`), the billing read and its cache (`read_billing()`, `billing()`,
  `BILLING_FILE`), the billed-minutes log (`billed_minutes()`, `log_billed()`, `billed_rows()`,
  `BILLED_FILE`), `budget_warning()` called first in `run()`, `budget()` and `main()`'s
  `budget [--fresh]`; its docstring. Reuses `mirror_of()`, `now()`, `GH_HOST`, the git common
  dir read `Gate.times_file()` makes, and the `keep_times()` rule that measuring never changes a
  gate.
- `tests/test_remote_gate.py`: the stub `gh` learns the two billing paths (`budgets`, `usage`);
  the `world` fixture holds a fresh failure cache, so every gate test before 602 makes no billing
  call and prints what it did; the tests R1–R10 name.
- `plugins/factory/scripts/factory.py`: `REMOTE_WARN_RE`, `remote_warning()`,
  `_keep_remote_warning()`; `_held_run()` reads and keeps it for a remote's row and returns
  `warning`; `_gate_step()` puts `remote_warning` in its JSON; `_remote_check()` says it on stderr.
  R17: `_spike_names()` and its seven readers.
- `scripts/run_records.py`: `REMOTE_WARNING`, `WARNING_CUT`, `read_remote_warning()`.
- `scripts/sdlc.py`: `machine_use()`'s `remote_warning`; status prints the `■ Machine` section when
  it is set, with its `⚠` line and age.
- `tests/test_factory_gate.py`: R11–R13's tests.
- `tests/test_gate_queue.py`: R14's status test; `read_remote_warning()`'s shapes.
- `tests/test_factory_spike.py`: R17's test.
- `tests/test_modules.py`: the README section's names gain `REMOTE_WARNING`.
- Docs: `docs/REFERENCE.md` beside `SDLC-REMOTE-CHECK:`, `plugins/factory/README.md`'s remote
  paragraph and *What sdlc reads and writes of the factory's*, `docs/CONTRIBUTING.md`'s *The round
  gate off this machine* (R15).
- `.sdlc/work/602-…/checks.md` (new): `## The budget warning is documented`.

## Work order

1. **The forecast (R1–R3).** `figures()` and `forecast()`, pure, with `WARN_SHAPE`; tested on
   their own.
2. **The billed minutes (R4).** `billed_minutes()` and `Gate.log_billed()`, called in `poll()` on a
   completed verdict before it acts on it.
3. **The billing read (R5–R8).** `budget_of()`/`usage_of()` from the real reply's shape (captured
   read-only on this clone, names replaced, figures made up); `read_billing()` and the cached
   `billing()`; `budget_warning()` wrapping it all.
4. **`run` and `budget` (R7, R9, R10).** `run()` prints the warning first; `main()` gains
   `budget [--fresh]`.
5. **The factory carries it (R11–R13).**
6. **`status` shows it (R14).**
7. **The spike's names (R17).** R16 holds at the base; nothing to edit.
8. **Docs and `checks.md` (R15).**

Settled while building:

- R1 lists "a burn rate of 0" as no warning and "already spent" as a warning; the two meet when
  the budget is spent and nothing burns (a day after a spent budget stops every run, the report's
  newest complete day is 0). Spent wins, so the warning stays while gates fall back, its raise at
  least $1 (D: default, raised in the report).
- R8's "one malformed entry each": an entry the readers would count, or can't place (not an
  object, no readable product), makes the read fail, so no warning; an entry of another product is
  skipped whatever its shape (D: default).
- The real replies were captured read-only on this clone (two `gh api` GETs), their shape alone
  kept in the fixtures, every name replaced and every figure made up; the capture was deleted.
  Their `date` is a timestamp, not a date, and a day may hold several items: the reader groups by
  the date's first ten characters.
- The `world` fixture in `tests/test_remote_gate.py` writes a fresh failure cache, so the tests
  before 602 make no billing call (one asserts `run --failed` with no ids calls no `gh`).

## Tests

- R1 `test_forecast_warns_only_within_the_days_before_the_reset`; R2 `test_forecast_figures`; R3
  `test_the_warning_is_fixed_words_and_figures` (all `tests/test_remote_gate.py`).
- R4 `test_a_finished_run_logs_its_billed_minutes`, `test_logging_minutes_never_changes_a_gate`.
- R5 `test_a_fresh_billing_cache_makes_no_call`; R6 `test_the_billing_read_never_writes`; R7
  `test_a_failed_billing_read_changes_nothing`; R8 `test_billing_readers_take_each_shape`.
- R9 `test_run_prints_the_warning_first_on_every_exit`; R10
  `test_budget_prints_the_figures_and_fresh_rereads`.
- R11 `test_a_remote_warning_is_kept_and_cleared`; R12 `test_a_remote_warning_never_changes_a_gate`;
  R13 `test_gate_and_check_say_the_remote_warning` (`tests/test_factory_gate.py`).
- R14 `test_status_shows_the_remote_warning_with_its_age`, `test_read_remote_warning_refuses_bad_shapes`
  (`tests/test_gate_queue.py`).
- R15 `checks.md`'s `## The budget warning is documented`.
- R16 the existing `test_a_spike_row_why_is_fixed_words_and_the_exit`.
- R17 `test_a_spike_names_its_branch_and_worktree_from_its_id` (`tests/test_factory_spike.py`).

## Rollback

`git revert` undoes the code. It leaves three files in the git common dir of each clone that ran a
gate: `remote-gate-billing.json` and `remote-gate-billed.jsonl` (the helper's), and
`sdlc-factory-remote-warning.json` (the factory's note). Nothing reads them after a revert; remove
them with `rm "$(git rev-parse --git-common-dir)"/remote-gate-billing.json
"$(git rev-parse --git-common-dir)"/remote-gate-billed.jsonl
"$(git rev-parse --git-common-dir)"/sdlc-factory-remote-warning.json`. No budget is ever changed,
so nothing on GitHub needs undoing.
