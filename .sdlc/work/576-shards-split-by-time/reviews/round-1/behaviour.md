VERDICT: PASS

## Notes
- `checks.md`: none exists for this change, so there was nothing to read or predict.
- The spec's one open question, full log or a compact line, is settled in the code. Each shard prints a tagged `remote-gate-time` line, and `log_times()` reads those lines from `gh run view --log`. The kept times are each file's newest, not a rolling figure.
- I did not run a real remote gate. It needs the mirror and a GitHub Actions run. `check.sh --round --remote` did go green for the builder (gate record, attempts 1 and 2), but I haven't confirmed from the record that those runs used the new code.
- I did not check from the diff that `gate.yml` and `HEAD` stay untouched. The diff touches only `tests/remote_gate.py`, `tests/test_remote_gate.py` and `docs/CONTRIBUTING.md`.

## Evidence
- I read `intent.md` and `build/round-1.gate.md`. The gate record shows PASS for `./check.sh --round --remote`, scope round, on both attempts.
- I read the full diff of `tests/remote_gate.py`. It matches the Approach:
  - `split()` takes an optional `{file: seconds}` map. A measured file weighs its seconds. An unmeasured file weighs its size times the measured files' seconds per byte. With no map or no measured file it weighs size, as before.
  - `shard()` runs pytest with a junit file and prints one tagged line per file it ran. It skips files the round left out.
  - `carry_times()` adds the kept times file to the temp index only, with `update-index --cacheinfo`, at `tests/remote_gate_times.json`.
  - `keep_times()` merges the run's times into the file in the git common dir through a temp file and `os.replace`.
  - Both swallow every error except `Interrupted`, so measuring cannot change a gate's exit.
- I ran `uv run --group dev pytest tests/test_remote_gate.py -q -n 2`: 49 passed.
- I ran pytest with `--junitxml` and `-o junit_family=xunit1` on a scratch test. Each `<testcase>` carried `file=` and `time=`, so `junit_times()` has the attributes it reads. The `file` value is relative to pytest's rootdir. In the repo that is `tests/...`, which matches what `split()` expects.
