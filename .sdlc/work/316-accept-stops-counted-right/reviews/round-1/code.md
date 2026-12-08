VERDICT: PASS

## Notes

Both outcomes have code and a test, and I found nothing Critical or Required.

- **Accept stops:** a person's run writes no `By:` line. The train loop's runs write `By: train` and autopilot's write `By: autopilot`, and `landing_accepts()` counts neither, nor `precheck`'s. A train started by autopilot carries both markers and records `By: train`, which is also left out. Records written before this change have no `By:` line on loop runs, so history keeps its overcount. That fits the intent's rule that the reader never guesses.
- **Refused-commit rerun:** `_land_readiness()` now asks for `accept` on a shipped change that was never committed. `cmd_land()` refuses before `ship` or the commit runs. The train's `commit` reading gets the same `before`, so its loop stops for the person.
- **Other landings:** at `stage: test` the impact refusal, `accept` and `cases` behave as before. A change that is already committed gets no new `before`.

Nits:

- NIT: plugins/factory/scripts/factory.py:8539: `accept` on a shipped change whose commit was refused records the landing step `recheck`, because `_before_commit()` only reads `stage: test`. The rerun now sends the person down this path, so the board shows "acceptance" after the gate for a change not yet committed. Record `checks` when `_commit_failed()` is true as well. {robustness S low}
- NIT: docs/REFERENCE.md:1672: the edited paragraph leaves one line far longer than its neighbours; rewrap it. {style S low}

Done well: one `ACCEPT_FIRST` string now serves both refusal paths. The new `By:` lines reuse `precheck`'s mechanism and are pinned between `factory.py` and `factory_records.py`. The rerun test checks that nothing was committed, then that the rerun commits once `accept` passes.

What I ran: `git status`, `git diff` and four named tests, all passing:

- `test_only_a_persons_accept_is_a_stop`
- `test_a_persons_rerun_after_a_refused_commit_asks_for_accept`
- `test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed`
- `test_the_ready_wait_records_names_stay_pinned`

The gate's record is PASS on attempt 2. Attempt 1 failed one test (`test_each_command_sits_beside_its_handler`, 5191 others passed). The tail of attempt 2 shows no test count. I did not run the gate.
