VERDICT: PASS

I found no requirement without a test that would fail if the code were missing, and none of the tests I read is unable to fail.

## Notes

**Requirement to test map** (all in the working tree):
- R1 → `test_forecast_warns_only_within_the_days_before_the_reset`. It has 8 cases covering each None case and each warn case, including already spent.
- R2 → `test_forecast_figures`. It pins the spec's worked example (12 left, 12 a day, runs out 2026-01-28, raise 42). It also checks that a higher report rate takes over.
- R3 → `test_the_warning_is_fixed_words_and_figures`. It matches every warning over a grid of times, minutes and net amounts against `WARN_SHAPE`, and asserts neither owner nor mirror appears. It also asserts both warning kinds occur.
- R4 → `test_a_finished_run_logs_its_billed_minutes` and `test_logging_minutes_never_changes_a_gate`. The first runs exits 0, 1 and 75, rounds spans up, skips a job with no start time and drops rows past 40 days. The second makes the minutes call and the write raise.
- R5 → `test_a_fresh_billing_cache_makes_no_call`. It covers a fresh figures cache, a fresh failure cache, a stale one, a new month and another owner, and checks the exact argv and that the cache is rewritten.
- R6 → `test_the_billing_read_never_writes`. It checks every billing call from `run` and from `budget --fresh` against the write flags.
- R7 → `test_a_failed_billing_read_changes_nothing`. It has 8 cases (403, 404, 410, not JSON, missing fields, timeout, no stopping budget, forecast raises). Each compares output and exit with a run that has no billing, and asserts the billing was actually read.
- R8 → `test_billing_readers_take_each_shape`. It has 16 parametrized cases, including a malformed entry for each shape. The fixtures follow the shape of a real reply.
- R9 → `test_run_prints_the_warning_first_on_every_exit`.
- R10 → `test_budget_prints_the_figures_and_fresh_rereads`. It covers the cache, `--fresh`, exit 75 with no figures, no owner in the output, and the usage message.
- R11 → `test_a_remote_warning_is_kept_and_cleared`. It covers control characters, the 300-character cut, clearing, a timeout leaving the file alone, and an `OSError` being dropped.
- R12 → `test_a_remote_warning_never_changes_a_gate`, for exits 0, 1 and 75.
- R13 → `test_gate_and_check_say_the_remote_warning`.
- R14 → `test_status_shows_the_remote_warning_with_its_age` and `test_read_remote_warning_refuses_bad_shapes` in `tests/test_gate_queue.py`.
- R15 → the `checks.md` section `## The budget warning is documented`.
- R16 → I did not run `test_a_spike_row_why_is_fixed_words_and_the_exit`, which is already in the base.
- R17 → `test_a_spike_names_its_branch_and_worktree_from_its_id`. The state names a real other branch and worktree. The test asserts the state, the brief and the preview use the spike's own names, and that `--end` deletes neither of the others.

**Gate:** `build/round-1.gate.md` records PASS. Attempt 1 was `./check.sh --round --remote` locally, and attempt 2 ran the same command through `round_remote`. I did not rerun it.

**Tests I ran, by name, in the foreground:**
- `tests/test_remote_gate.py`, `tests/test_factory_gate.py` and `tests/test_factory_spike.py`, selected with `-k`: 57 passed.
- `tests/test_gate_queue.py -k remote_warning`: 12 passed.

**The check:** I ran the `checks.md` shell block and it exited 0. It only greps the docs, so it fails only if the prose is removed. That is the right kind of check for R15, and it matches each phrase against whitespace-squeezed text, so a rewrap won't break it.

No reader of agent-written text is added or narrowed. The `SDLC-REMOTE-WARN:` line comes from a host's command. Its test input is an `echo`/`printf` that includes control characters, which is acceptable for a signal line.
