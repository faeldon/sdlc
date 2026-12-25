DECISION: READY

**Why:** Every requirement in the intent's Approach has a test that would fail without it, by the test reviewer's account. All five reviewers passed round 1, and the gate record is green (attempt 2, exit 0). The change stays inside `tests/remote_gate.py`, its tests and `docs/CONTRIBUTING.md`. `gate.yml` and the exit codes are untouched, and measuring can't change an exit.

**Open items:** None. The nits below are non-blocking.
- code: `carry_times` ignores the exit codes of `hash-object` and `update-index`. The fallback is the size split, which the intent allows.
- security: `read_times()` accepts `Infinity`, which could make `split()`'s weights NaN. Only a hand-edited local file can cause it.
- test: the "slow" case mocks `log_times`, so the real `gh` timeout path in `keep_times` isn't exercised.
- docs: the new sentence in `docs/CONTRIBUTING.md` (~175) is long.

**Decisions to confirm:**
- SETTLED: D1: The intent's first open question is answered in the code. `log_times()` reads the full log (`gh run view --log`) for tagged `remote-gate-time` lines, and the code and behaviour reviewers both found it fits the Outcome and raised no decision.
- SETTLED: D2: The code keeps each file's newest time through `keep_times()`'s merge, which fits the intent's Outcome ("keeps those times"). The code reviewer raised no decision, and a noisy time only shifts that one file's placement until the next run refreshes it.
- SETTLED: D3: The times file is at `tests/remote_gate_times.json`, in the scratch commit's index only. The behaviour reviewer confirmed the diff matches the Approach. The security reviewer confirmed it only feeds `split()`'s weights. `test_the_scratch_commit_carries_the_times` pins it, and the file is never in the working tree.

**What the person should see at the landing:**
- SHOWN: Round 1 produced no tests or checks for the real `gh` timeout path or the `carry_times` failure branches — they fall back to the size split, which the intent allows.
- SHOWN: `read_times()` accepts `Infinity` from a hand-edited file (security nit). It is Low risk and not in `notes.md`.

**A check only the person runs:**
- PERSON: Run one real remote gate (`./check.sh --round --remote`) twice. The first run records the times. On the second, check that the shards finish closer together. The reviewers ran no live mirror run.

**For the person at ship:** Look first at `tests/remote_gate.py`: `split()`, `shard()`, `carry_times()` and `keep_times()`. It is a `[review] sensitive` path. It touches no published interface, destructive operation or secret.

- IMPACT: none — this repo's own test helper only; nothing a plugin user receives changes.

- UNDONE: The kept times file never drops a file that was deleted or renamed: its old entry stays, carried in every scratch commit and never read by `split()`, which weighs only the files the tree has. Harmless at today's size; prune to the tree's test files in `keep_times()` if it ever grows noticeably. → nit: tests/remote_gate.py: prune deleted files from the kept times in keep_times() {robustness S low}
