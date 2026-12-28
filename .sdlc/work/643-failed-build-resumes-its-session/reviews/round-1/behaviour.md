VERDICT: PASS

I found no end-to-end failure and have no CHANGE, DECISION or FINDING to raise.

## Notes
- `checks.md` doesn't exist for this change, so there were no acceptance checks to read.
- I ran only the narrowed tests, not the suite.
- I did not run a real `claude` build. Both runs use the tests' `_claude()` stand-in.
- Two edge cases I didn't run:
  - A restart in the same round: `report_again` is checked before the restart branch in `_task_prompt`, so a failed build in the restart round would be resumed rather than started fresh.
  - A resume that fails: `mark_failed_build` rewrites the vouched ledger file whole, so a failure there raises `OSError` and is reported rather than ignored. That is the stricter behaviour.

## Evidence
The gate record `build/round-1.gate.md` is `GATE: PASS`: `./check.sh --round --remote`, exit 0. I did not run the gate again.

I read the diff against the base branch: `factory.py`, the README, `prompts/build.md`, and two test files. The path the spec describes is `agent <NNN> --task build`, run after a failed build session.

- **Decision:** `cmd_agent()` computes `again = task == "build" and report_again(...)`. That needs the last id in `runs/builder.sessions`, no `build/round-N.md`, and a vouched `FAILED_BUILDS` line `<session> <round>` with no `<round> resumed` line.
- **Resume:** `resumed` becomes true, so the session carries `--resume <id>` on the model and effort it started on. The prompt is the new `build/report-again` part. `<session> <round> resumed` is recorded before the run, so a second failure leaves no resume owed.
- **First failure:** it is recorded only for a build that wasn't stopped by the person and wasn't itself a resume, so the person's `stop` is unchanged. Nothing is filed from a failed session. Only a clean resumed reply is filed.
- **Tests:**
  - `test_a_failed_build_resumes_its_session_once_for_the_report` passes. It covers a failed build, then `--resume <failed id>` with the "ended before its report was filed" text, then a second failure, then a fresh `--session-id` that differs from the failed one.
  - `test_a_failed_build_s_resume_files_its_clean_reply` passes. It confirms the same session is resumed and its reply is filed.
  - The prompt case `build-report-again` also passes. Together these are 8 tests, matched by `-k`, with 2 workers.
- **Docs:** the README's failed-session account and its `runs/failed-builds` file entry are updated.
