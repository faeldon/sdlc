# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fce3a96a-de7c-438c-9a36-93957814c1bd
Task: review

### Call 1

Command:
    cd .sdlc/work/656-checks-run-once-per-code && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 566.1s, ended 2026-12-28T05:11:50Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    b19b9cd0 Close 653-chromium-on-the-browser-shard
    5f59c54c Only the shard that runs the browser tests installs Chromium
    82a93312 Close 652-checks-written-to-run-unattended
    9b39691c Acceptance checks are written so the factory can run them itself
    860ab3b7 Close 654-session-starts-written-whole
     docs/REFERENCE.md                  |   6 +-
     plugins/factory/README.md          |  13 ++--
     plugins/factory/agents/builder.md  |  14 +++--
     plugins/factory/scripts/factory.py | 109 +++++++++++++++++++++++++---------
     tests/test_factory_gate.py         | 118 +++++++++++++++++++++++++++++++++----
     tests/test_factory_seed.py         |  26 ++++++++
     tests/test_machine.py              |   5 +-
     7 files changed, 240 insertions(+), 51 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/656-checks-run-once-per-code && git diff HEAD~0 --stat | tail -3; git status --short | head; git diff plugins/factory/scripts/factory.py
Exit: 0
Output:
         starts = folder / run_records.SESSION_STARTS
    -    trusted = starts.read_text(encoding="utf-8") if vouched(main, folder, starts) else None
    +    carried = False
    +    if vouched(main, folder, starts):
    +        with suppress(OSError):
    +            trusted = starts.read_text(encoding="utf-8")
    +            _vouch(main, change, change / run_records.SESSION_STARTS, trusted)
    +            carried = True
         for rel in SEED_MOVES:
    +        if rel == run_records.SESSION_STARTS and not carried:
    +            continue
             if (folder / rel).is_file():
                 (change / rel).parent.mkdir(parents=True, exist_ok=True)
                 shutil.move(folder / rel, change / rel)
    -    if trusted is not None:
    -        with suppress(OSError):
    -            _vouch(main, change, change / run_records.SESSION_STARTS, trusted)
         # The design notes go to the worktree's ignored `.sdlc/reports/`, where the change's later
         # spec runs read them, never into its folder, which is committed (486 R10). A rerun finds
         # them moved. The ones filed with the group's entries are in them, and go once they are there

### Call 3

Command:
    git diff tests/test_factory_gate.py tests/test_factory_seed.py | grep '^+def test\|^-def test\|^+    def'; uv run --group dev pytest -q -n 2 tests/test_factory_gate.py tests/test_factory_seed.py -k "check or seed or carr or already or stale" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    +def test_a_check_on_code_whose_round_gate_passed_runs_nothing(tmp_path, capfd) -> None:
    +def test_a_check_on_code_a_green_check_passed_runs_nothing(tmp_path, capfd) -> None:
    +def test_a_check_runs_again_on_what_never_passed(tmp_path, capfd, since) -> None:
    +def test_a_check_row_without_its_code_is_read_as_before(tmp_path, capfd) -> None:
    +def test_open_seed_carries_no_session_rows_it_couldnt_vouch(tmp_path, capsys, monkeypatch) -> None:
    +    def refused(main, owner, path, text):
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 34%]
    ........................................................................ [ 68%]
    ...................................................................      [100%]
    211 passed in 100.33s (0:01:40)

