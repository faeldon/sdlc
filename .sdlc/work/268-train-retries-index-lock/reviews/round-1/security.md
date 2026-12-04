VERDICT: PASS

## Notes

I found nothing Critical, High or Medium. Below are the trust boundaries I checked, and what I found at each.

**Where untrusted text gets in.** The change matches `GIT_LOCK_RE` against several kinds of text:
- a step's refusals, its `problem` and its stderr (`said`);
- inside `_land_refused()`, the `why` text, which can hold `sdlc.py ship`'s output and git commit's output, and so a host's pre-commit hook output.

All of that is text a host or a model can shape. A match changes only two things:
- **Inside the loop (`_run_retried()`):** the same argv is run again, at most `LOCK_TRIES` (4) times in all, with `LOCK_WAIT` (2 s) between tries. The argv comes from `RUN_STEPS`, so the retry can't add, change or force anything. That covers the change's Constraints.
- **In `_land_refused()`:** the stop record, and the train is not told to eject (`_train_fail()` is skipped).

Both are fail-safe: a forged lock message turns an ejection into a stop for the person, and never turns a stop into a step that goes ahead. The regex is a fixed pattern with no nested quantifiers, so it can't be made slow. Text from a gate or an `accept` step is not used as lock evidence, which keeps a host's command output from causing retries there. That is a good choice.

- **Spoofing and tampering:** no new input reaches a shell, a path or an `eval`. The retried argv is the step's own, and `subprocess.Popen` gets a list, never a shell.
- **Repudiation:** the stop is still recorded (`_record_land(... "stop" ...)`), with git's raw words under `LOCK_PLAIN`.
- **Information disclosure:** the new stderr line prints only the step's argv. That is the factory's own command (change name, task, role), never a secret.
- **Denial of service, Low:** a change whose own pre-commit hook prints `index.lock` stops the train every time it lands, instead of being ejected. The person sees the lock named and can run `train --stop` or `--eject`, so it can be recovered from, and only the change's own author can do it. Separately, an `agent` step whose stderr mentions `index.lock` is run up to 3 more times, so the cost is bounded by `LOCK_TRIES`. Both are acceptable as they stand.
- **Elevation of privilege:** none. No new command, permission or env var is passed on.

**Destructive operations:** no `.lock` file is removed and nothing is forced. Rerunning `land` resumes through the existing `_commit_failed()` path, and rerunning `land --close` resumes by close's own design. A `push` is never forced, so a retried close can't overwrite a remote.

**Secrets and dependencies:** no secret is added, and the only new dependency is `time` from the standard library.

**D1 (constants rather than a `[land]` key):** this has no security cost. Constants also mean a host can't set a very large retry count, so I agree with the default.

**What I read and ran:**
- Read: `intent.md`, `decisions.md`, `git diff` (`landing.py`, the factory README, `tests/test_land.py`, `tests/test_train.py`), `_run_group()`, `RUN_STEPS`, `_train_fail()`, and `land`'s refusal paths.
- Gate: `build/round-1.gate.md` is green (`./check.sh`, exit 0). I didn't rerun it or any test.
