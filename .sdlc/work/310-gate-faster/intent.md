---
id: 310
slug: gate-faster
tier: 2
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T13:57Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-11-22-48, 2026-11-20-50]
depends_on: [298, 299, 302, 303, 304, 305, 306, 307, 308]
serves: [O3]
origin: self
---

# 310 — The gate gets faster: the train reads git once per question, and the slow and drifted tests are pruned

## Problem

Every factory change pays the gate (`./check.sh`), often twice a round, and on 2026-12-07 a gate
round took 7 to 9 minutes while up to seven builds queued for one slot. M24 in the direction doc
asks for a round under 160 seconds. Two causes are named on the register:

- The train's reading runs about 1,500 git calls for a driven train of three (723 `rev-parse`, 418
  `show`), which is most of each train test's time and of a real landing's bookkeeping; much of it
  re-reads what can't change within one reading (2026-11-20-50).
- The slowest tests are the `test_train` ones at about 30 seconds each, over 100 times the median
  (`test_an_ejection_is_recorded_and_amended_in`, `test_train_run_stops_at_a_kept_change_and_resumes`,
  `test_train_run_ejects_a_gate_fault_and_lands_the_rest`,
  `test_failing_acceptance_checks_as_stacked_eject_only_that_change`,
  `test_a_train_run_killed_at_its_gate_resumes`), and test files have drifted from the code they
  load: `test_records_ledger.py`, `test_windows.py`, `test_retro_hosts.py`, `test_metrics.py`,
  `test_setup_lifecycle.py`, `test_update.py`, `test_archive.py`, `test_readiness.py`,
  `test_upstream.py` and `test_retro.py` (2026-11-22-48).

## Outcome

- One train reading (`factory.py train`, and each step of `train --run` that reads it) asks git
  for each fact once, keeping what can't change within the reading (commits by id, a tree's file
  at a commit, a branch's tip read once), with nothing kept across readings; its JSON is the same
  as today's, and a test counts the git calls of a fixed train and fails if they rise past a set
  bound.
- Each of the slow `test_train` tests is rewritten, merged or moved so the suite's slowest tests
  fall well under their present 28 to 35 seconds, keeping what each pins; nothing a test pins today
  stops being pinned.
- Each drifted test file is read against the code it loads: a test that no longer pins what it
  names is corrected, merged into one that does, or removed with the reason, and none is removed
  that still pins a rule.
- The gate's own time (the serial suite and a typical gate round) is measured before and after
  and written in the change's notes, so the next retrospective can read M24's figure.
- **Moves O3:** every later change waits less on the gate.
