VERDICT: PASS

I found no Critical or Required problems. The spec has no `spec.md` (Tier 1), so I checked the change against the Outcome bullets in `intent.md`.

## Notes
- Retry: `_run_retried()` runs a step that met git's lock again, up to `LOCK_TRIES` (4) with `LOCK_WAIT` (2 s) before each retry. It runs the same argv each time, never forces, and never removes the lock file. The tries and wait are constants, as the builder's default D1 says.
- Refusal after the retries: the loop stops and names the lock. Its way on is `RERUN`, never an eject.
- Real refusals: they are not retried. `_met_lock()` skips a gate's or check's stderr, so a host command's output can't trigger a retry.
- Retried step: the landing refusal in `_land_refused()` skips `_train_fail()` when the lock was the cause, so the train never ejects the change for it. The `land` rerun resumes, as the new test shows.
- Tests: they cover each case in the intent. A step that fails once then succeeds lands. A step that fails every time stops after `LOCK_TRIES` with the lock named. A real refusal gets one try. A lock-held `land` is recorded without an eject and the rerun commits.
- Gate: `build/round-1.gate.md` records PASS, so I did not run the suite or any named test.
- NIT: plugins/factory/scripts/landing.py:130: `_land_refused()` treats any `why` containing the text `index.lock` as a lock refusal and replaces `plain` with `LOCK_PLAIN`, so a refusal that merely quotes that text loses its own `plain` and its eject. Matching only git's "Another git process" phrase, or `index.lock` together with "File exists", would be tighter. {robustness S low}
- NIT: plugins/factory/README.md:108: the added sentence leaves an over-long line before `rerun /sdlc-factory:land`. Reflow it. {docs S low}

Done well: the retry is one small helper in front of the existing `_run_group()`, and the loop's own stop reporting is untouched. The new tests stub only `_run_group` and the wait, so they run the real loop.
