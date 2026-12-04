VERDICT: CHANGES

- CHANGE: tests/test_factory_loop.py: R3's `ui`/`ux` rule has no test. Nothing makes a narrowed round's list hold `ui` and `ux` when the run's `[ui]` joins and the delta matches `[ui] paths`, or leave them out when it doesn't. Dropping that branch from `answer_round()` would leave the suite green. Add one answered round in a run with `[ui]` set, with one delta on a `[ui] paths` file (`missing` holds `ui` and `ux`) and one off it (neither).
- CHANGE: tests/test_factory_loop.py: R4's "round N-1 … is before the run's `first`, or isn't `complete`" is covered only through `_unsettled`, which is an uncomplete round N-1. Nothing tests a round N-1 before `first` (for example, a restart's earlier round). Add a case, or fold it into the parametrized test.

## Notes
- NIT: tests/test_factory_agent.py:1228: R2's "record not vouched" append case is untested. `test_a_decided_append_to_other_work_records_nothing` covers a stale hash and a round with no record, but not a record whose ledger line is missing before the append. {tests S med}
- NIT: tests/test_factory_loop.py:1922: `test_a_restart_round_reviews_in_full` passes because the restart round never gets a record, so it never reaches the narrowing rule. It doesn't show a restart round with a forged or stale record staying full. {tests S low}
- Well covered:
  - R1, R2 and R12, with record, id and hash assertions, and a tampered record read as forged.
  - R3, R5, R7 and R8, with the narrowed and full shapes.
  - R4's stale report, unvouched record, missing snapshot, unsettled and kept-changes cases, the sensitive hit, the size bound and the empty list. Each asserts `why` and `security`.
  - R9, run for both full and light depth, and R10's two prompts plus the `security` refusal.
- No `checks.md` exists for this change, so there is no check to judge.
- I didn't run any test. The gate record (`build/round-1.gate.md`) shows `GATE: PASS`, exit 0, `./check.sh`.
