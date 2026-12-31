# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8ada7b15-0df6-4fd9-9e9b-99f3a561cc15
Task: review

### Call 1

Command:
    grep -n "CANCEL_ENDED\|def cancel_after_probe\|cancelled by autopilot" plugins/factory/scripts/autopilot.py | head -40; ls .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/ .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/build
Exit: 0
Output:
    2255:                said = CANCEL_ENDED.format(id=state["id"], reason=reason)
    .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/:
    build
    checks.md
    intent.md
    reviews
    runs

    .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.finished
    round-1.gate.md
    round-1.md
    round-1.panel.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 2

Command:
    sed -n 60,75p plugins/factory/scripts/autopilot.py; sed -n 2180,2330p plugins/factory/scripts/autopilot.py; cat .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/checks.md; cat .sdlc/work/786-autopilot-cancel-and-resume-say-what-happened/build/round-2.gate.md | head -20
Exit: 0
Stages: 0 0
Output:
    grep -qzE 'recommend[[:space:]]+an[[:space:]]+allow[[:space:]]+rule[[:space:]]+of[[:space:]]+their[[:space:]]+own[[:space:]]+naming[[:space:]]+`resume.command`[[:space:]]+exactly' plugins/factory/skills/autopilot/SKILL.md
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 379991a680fc9812752284e090950fbeeb2cc623
    Changed: dd89aa8160ae5b6a14669e219bade82808e1a8e8ccb112f37178acf64bceab0c
    Build: c541613079181ed7
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 208.6s, ended 2026-12-31T04:21:48Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 3

Command:
    grep -n "CANCELLED_REASON\|def end_reason" plugins/factory/scripts/autopilot.py; grep -n "CANCEL_DONE\|CANCEL_ENDED\|def test.*cancel" tests/test_autopilot.py | head -30
Exit: 0
Stages: 0 0
Output:
    68:CANCELLED_REASON = "cancelled by autopilot --cancel"
    2169:def end_reason(state: dict) -> str:
    2175:        return CANCELLED_REASON
    2252:            if reason == CANCELLED_REASON:
    2379:            said = RESUME_ENDED.format(id=state["id"], reason=CANCELLED_REASON)
    2039:def test_cancel_stops_between_steps_and_a_rerun_resumes(tmp_path, capsys, monkeypatch) -> None:
    4045:def test_a_train_in_flight_is_cancelled_once_when_the_code_changes(
    4722:def test_a_budget_or_cancel_reached_mid_train_stops_it_once(
    4763:def test_a_cancelled_train_with_a_proposal_is_left_under_way(tmp_path, monkeypatch) -> None:
    4905:def test_cancel_ends_a_crashed_run_and_begin_then_works(tmp_path, capsys, monkeypatch) -> None:
    5156:def test_a_cancel_waiting_when_a_loop_starts_ends_the_run(tmp_path, capsys, monkeypatch) -> None:
    5175:def test_begin_clears_a_cancel_left_from_before(tmp_path, capsys, monkeypatch) -> None:
    5240:def test_a_cancel_beside_a_momentary_holder_ends_the_run(
    5259:def test_a_cancel_beside_a_running_loop_is_left_for_it(
    5280:def test_a_cancel_finding_the_run_ended_meanwhile_says_so(
    5305:def test_resume_and_run_end_a_run_whose_cancel_waits(tmp_path, capsys, monkeypatch, no_env) -> None:
    5422:def test_a_cancel_a_loop_read_meanwhile_says_the_run_is_cancelled(
    5441:    assert out["said"] == ap.CANCEL_DONE.format(id=state["id"]), out

### Call 4

Command:
    sed -n 2165,2180p plugins/factory/scripts/autopilot.py; SDLC_CPUS=2 uv run --group dev pytest -q -p no:cacheprovider tests/test_autopilot.py -k "cancel" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
                    continue
                wait(list(running.values()), timeout=slice_s, return_when=FIRST_COMPLETED)


    def end_reason(state: dict) -> str:
        if moved := state.get("code_changed"):
            return f"{CODE_CHANGED}: {', '.join(moved[:5])}"
        if why := state.get("deploy_stop"):
            return f"{DEPLOY_STOPPED}: {why}"
        if state.get("cancel"):
            return CANCELLED_REASON
        if state.get("stops"):
            return "; ".join(state["stops"])
        if there := state.get("train_there"):
            return train_there_said(there)
        return state.get("planned_out") or "nothing left to take"
    ..............                                                           [100%]
    14 passed, 221 deselected in 2.52s

