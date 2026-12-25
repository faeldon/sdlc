# Evidence: reviews/land-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5f074a7e-a7ca-4c46-ad6a-f5d1c958512a
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/576-shards-split-by-time/.sdlc/work/576-shards-split-by-time && ls; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md; ls build; cat build/round-*.gate.md | tail -30; cat decisions.md 2>/dev/null | tail -30
Exit: 0
Output:
        ✔ Validation passed
    # Decisions

    - [x] D1 (builder round 1, default): Read the times from the full log (`gh run view --log`), with each shard printing one tagged line per file? Going ahead with that unless told otherwise. → settled by the approver: The intent's first open
      - OPTION: full log plus tagged lines — one extra `gh` call after the verdict, no workflow change; the log is larger than `--log-failed`'s
      - OPTION: one compact line per shard — the same full-log read, since gh can't filter, with one long line that's harder to read
      - WHY: gh offers no narrower read without changing `gate.yml`, and one line per file is the simplest to parse and check
      - REASON: spec
    - [x] D2 (builder round 1, default): Keep only each file's newest time, rather than a rolling median? Going ahead with newest unless told otherwise. → settled by the approver: The code keeps each file's newest time through `keep_times()`'s
      - OPTION: newest per file — the simplest; one noisy run moves a file's weight
      - OPTION: median of the last few runs — steadier; adds history to the state file and code to roll it
      - WHY: noise in one file shifts only its own placement, and every round refreshes the times
      - REASON: spec
    - [x] D3 (builder round 1, default): The scratch commit carries the times at `tests/remote_gate_times.json`. Going ahead unless told otherwise. → settled by the approver: The times file is at `tests/remote_gate_times.json`, in the scratch c
      - OPTION: `tests/remote_gate_times.json` — beside the helper that reads it; JSON, so neither ruff nor the suite reads it
      - OPTION: a dot file at the root — further from any test's view; a new name at the top of the tree
      - WHY: it keeps the file next to the code that owns it
      - REASON: spec

    - [x] R1 (person, patch): test_a_full_run_s_shards_hold_the_whole_suite compares split() with no times against shard_command(), which reads the times the scratch commit carries at TIMES_PATH; on the remote runner that file exists and the te

### Call 2

Command:
    git diff --stat e70f484ae02fb6d3319f115ff786c833311c3302...HEAD
Exit: 0
Output:
     .../runs/machine-use.jsonl                         | 131 ++++
     .../runs/machine-waits.jsonl                       |   9 +
     .../work/576-shards-split-by-time/runs/mend-causes |   2 +
     .sdlc/work/576-shards-split-by-time/runs/mended    |   2 +
     .sdlc/work/576-shards-split-by-time/runs/owed.md   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/resolver.sessions                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-security.sessions                |   2 +
     .../runs/reviewer-test.sessions                    |   2 +
     .../runs/session-start.jsonl                       |  10 +
     .sdlc/work/576-shards-split-by-time/runs/step.md   |   6 +
     docs/CONTRIBUTING.md                               |  14 +-
     tests/remote_gate.py                               | 166 ++++-
     tests/test_host_cases.py                           |   5 +-
     tests/test_machine.py                              |  18 +-
     tests/test_remote_gate.py                          | 187 ++++-
     71 files changed, 3888 insertions(+), 24 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/576-shards-split-by-time && git diff e70f484ae02fb6d3319f115ff786c833311c3302...HEAD -- tests/remote_gate.py docs/CONTRIBUTING.md; tail -5 .sdlc/work/576-shards-split-by-time/build/land-2.gate.md | head -3; head -12 .sdlc/work/576-shards-split-by-time/build/land-2.gate.md
Exit: 0
Output:
                         self.say(f"{CHECK_LINE} {took}")
    +                self.keep_times()
                     if code == RED:
                         self.report_red(why)
                     else:
        remote-gate-time 2.099 tests/test_work_folder.py
        ##[error]Process completed with exit code 1.
        The remote gate's failures:
    GATE: FAIL

    ## Attempt 1

    Verdict: FAIL
    Command: ./check.sh --remote
    Remote: land_remote
    Build: 460124bc7f2e9a92
    Exit: 1
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 532.5
    Waited: 0.0

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/576-shards-split-by-time/.sdlc/work/576-shards-split-by-time/build && ls; grep -n "^Verdict\|^## Attempt" land-*.gate.md; grep -n "FAILED\|failed" land-2.gate.md | head
Exit: 0
Output:
    patch-1.snapshot
    patch-2.amended
    patch-2.ask.md
    patch-2.done.md
    patch-2.evidence.md
    patch-2.fixes
    patch-2.gate.md
    patch-2.md
    patch-2.snapshot
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    land-1.gate.md:3:## Attempt 1
    land-1.gate.md:5:Verdict: PASS
    land-2.gate.md:3:## Attempt 1
    land-2.gate.md:5:Verdict: FAIL
    64:    1 failed, 2730 passed, 2 skipped in 458.29s (0:07:38)
    95:    FAILED tests/test_remote_gate.py::test_a_full_run_s_shards_hold_the_whole_suite - AssertionError: assert [['tests/test...ark.py', ...]] == [['tests/test...nce.py', ...]]

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/576-shards-split-by-time && git status --short | head; grep -n "whole_suite" -A22 tests/test_remote_gate.py | head -40; SDLC_CPUS=1 uv run --group dev pytest tests/test_remote_gate.py -q -p no:cacheprovider 2>&1 | tail -8
Exit: 0
Output:
    1125-    told = {"CHANGED": "", "CHANGED_SET": "false", "SDLC_CHANGED": "x"}
    1126-    runs = [remote_gate.shard_command(i, 4, ROOT, told) for i in (1, 2, 3, 4)]
    1127-    assert sorted(p for files, _ in runs for p in files) == every
    1128-    assert all("SDLC_CHANGED" not in env and remote_gate.IDS_ENV not in env for _, env in runs)
    1129-    assert round_gate.left_out(None) == [], "--round with SDLC_CHANGED unset leaves out nothing"
    1130-    # 576: split by the times the scratch commit carries, as `shard_command` is, on a runner.
    1131-    times = remote_gate.read_times(ROOT / remote_gate.TIMES_PATH)
    1132-    split = remote_gate.split(remote_gate.suite_files(ROOT), 4, set(), times)
    1133-    assert split == [f for f, _ in runs]
    1134-    assert remote_gate.pytest_args([]) == remote_gate.PYTEST and "--round" in remote_gate.PYTEST
    1135-
    1136-
    1137-def test_a_failed_run_s_shards_run_the_named_ids_alone(tmp_path, monkeypatch) -> None:
    1138-    """572 R12: on a checkout whose `HEAD` message holds `Failed:` lines, each shard runs its
    1139-    files told `--failed` in `--round`'s place, with `SDLC_FAILED_IDS` the ids, one a line, and
    1140-    `SDLC_CHANGED` unset."""
    1141-    repo = tmp_path / "repo"
    1142-    (repo / "tests").mkdir(parents=True)
    ..................................................................       [100%]
    66 passed in 35.79s

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/576-shards-split-by-time/tests && python3 -I -c "
    import sys;sys.path.insert(0,'.')
    import remote_gate as r
    f=[('a.py',1000),('b.py',900),('c.py',100),('d.py',100),('e.py',50)]
    print(r.split(f,2,set()))
    print(r.split(f,2,set(),{'c.py':50,'d.py':40}))
    print(r.split(f,2,set(),{}))
    print(r.log_times('shard\tpytest\t2026-01-01T00:00:00.0Z remote-gate-time 2.099 tests/test_x.py\n'))
    "
Exit: 0
Output:
    [['a.py', 'd.py'], ['b.py', 'c.py', 'e.py']]
    [['a.py', 'd.py'], ['b.py', 'c.py', 'e.py']]
    [['a.py', 'd.py'], ['b.py', 'c.py', 'e.py']]
    {'tests/test_x.py': 2.099}

