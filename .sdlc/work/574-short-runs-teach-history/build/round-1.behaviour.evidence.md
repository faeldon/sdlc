# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 46c001ae-86fd-4735-aa8a-3bb23320f693
Task: review

### Call 1

Command:
    cd .sdlc/work/574-short-runs-teach-history && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md; cat build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 53db8ccf15e5d6860ca889f847cc31bba52057f5
    Changed: af150b94b6d2768b904d0d7b59f81e607813b2c7b838d554a5c991f5894f278a
    Build: e59f8a815baf32ea
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 682.4
     docs/REFERENCE.md                       |   3 +-
     plugins/factory/README.md               |   4 +-
     plugins/factory/scripts/factory.py      |  20 ++++++-
     plugins/factory/scripts/landing.py      |   8 ++-
     plugins/factory/scripts/machine_pool.py |  33 ++++++----
     tests/test_machine.py                   | 103 +++++++++++++++++++++++++++++++-
     6 files changed, 151 insertions(+), 20 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/574-short-runs-teach-history && git diff $(git merge-base HEAD main) -- plugins/factory/scripts | head -250; grep -n "^def test" tests/test_machine.py | tail -12
Exit: 0
Output:
                 yield taken[0], waited
    +            ended = True
             finally:
    -            _use_end(record, measured, used, where, size)
    +            _use_end(record, measured, used, where, size, ended and _ran(done))
                 if hold_token is not None:
                     records = factory.run_records
                     _drop_pair(where / records.HOLD_NAME.format(hold_token),
    4810:def test_both_take_holds_write_a_pid_token(tmp_path) -> None:
    4845:def test_the_reading_reads_no_processes_without_pressure(tmp_path, monkeypatch) -> None:
    4854:def test_the_reading_keeps_the_split_under_pressure(tmp_path, monkeypatch) -> None:
    4868:def test_a_failed_process_list_changes_nothing_else(tmp_path, monkeypatch) -> None:
    4880:def test_process_list_runs_nothing_on_windows_or_under_the_switch(monkeypatch) -> None:
    4896:def test_process_list_reads_ps(monkeypatch) -> None:
    4947:def test_command_kind_sorts_a_suite_from_a_small_command(command, kind) -> None:
    4962:def test_measured_cores_counts_by_size() -> None:
    4987:def test_replaying_the_days_history_by_size() -> None:
    5001:def test_a_sized_block_adds_its_size_to_the_history(tmp_path, monkeypatch) -> None:
    5017:def test_the_history_trims_by_size(tmp_path, monkeypatch) -> None:
    5031:def test_a_small_command_starts_beside_a_running_suite(tmp_path, monkeypatch, command, runs):

### Call 3

Command:
    git diff $(git merge-base HEAD main) --stat -- tests | tail -2; git diff $(git merge-base HEAD main) -- tests | grep '^+def test'; grep -n '"timed_out"\|"exit":\|"held"\|"skipped"' scripts/sdlc.py | head -20
Exit: 0
Output:
    2219:            if m.group(1) == "skipped":
    3905:            report.setdefault("skipped", []).extend(marked["failed"] + sent["failed"])
    4374:        report = {"change": path.name, "checks": [], "passed": False, "timed_out": False,
    4420:                "exit": code,
    4422:                "timed_out": timed_out,
    4432:        r["passed"] or r["timed_out"] for r in results
    4434:    report = {"change": path.name, "checks": results, "passed": passed, "timed_out": slow,
    5971:    out = {"change": folder.name, "attempt": attempt, "verdict": verdict, "exit": exit_text}
    6025:        "exit": last["exit"] if last else None,
    6330:    out: dict = {"ran": m.group(1) == "ran", "skipped": None, "run": None,
    6333:        return {**out, "skipped": m.group(2).strip() or "no reason given"}
    6403:        "skipped": scope.get("skipped"), "passed": passed, "failed": failed,
    6805:        return say({"skipped": "a host's [cases] runs a change's scope only"})
    6807:        return say({"skipped": f"the host's scope failed: {report['unread']}"})
    6809:        return say({"skipped": "no case covers the skills this diff touches"})
    6816:        return say({"skipped": f"no merge base with {trunk!r}"})
    6818:        return say({"skipped": NO_CHECKOUT.format(key="run")})
    6834:            record["skipped"] = _no_tree(host["commit"])
    6848:        record["skipped"] = "the host's run refused {out}: it was reused"
    6850:        record["skipped"] = (f"the host's run printed no Skill evals note (exit {code}): "

### Call 4

Command:
    sed -n 4385,4440p scripts/sdlc.py; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_machine.py -k "short or ran or marked" 2>&1 | tail -5
Exit: 0
Output:
                    "left": left,
                    "output": "\n".join(output.splitlines()[-CHECK_OUTPUT_LINES:]),
                }
            )
        passed = not found["problems"] and all(r["passed"] for r in results)
        slow = not passed and not found["problems"] and all(
            r["passed"] or r["timed_out"] for r in results
        )  # fmt: skip
        report = {"change": path.name, "checks": results, "passed": passed, "timed_out": slow,
                  "base": sha}  # fmt: skip
        print(json.dumps({**report, "problems": found["problems"], "warnings": found["warnings"]},
                         indent=2, ensure_ascii=False))  # fmt: skip
        return 0 if passed else 1


    bringing up nodes...
    bringing up nodes...

    ...................                                                      [100%]
    19 passed in 0.95s

