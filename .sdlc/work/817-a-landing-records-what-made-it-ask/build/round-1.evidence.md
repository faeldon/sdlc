# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a3fff4e8-43a0-4b51-ad38-5f899f5b80ab
Task: build

### Call 1

Command:
    git status --short && git log --oneline -1 && uv run --group dev pytest -q tests/test_retro.py::test_a_hosts_retrospective_never_mentions_the_cases 2>&1 | grep -E "assert|Error|^E " | head -20
Exit: 0
Stages: 1 0 0
Output:
     M tests/test_land_base.py
     M tests/test_land_checks.py
     M tests/test_land_direct_train.py
     M tests/test_land_pr.py
     M tests/test_land_question.py
     M tests/test_metrics.py
     M tests/test_retro.py
     M tests/test_train.py
     M tests/test_train_gate.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/
    85bb37a6 Close 814-one-reading-of-who-made-each-edit
            assert not sdlc._own_repo(root)
            assert sdlc.retro.cmd_retro(root, metrics=True) == 0
            assert sdlc.retro.cmd_retro(root, report=True) == 0
    >       assert all(p[:2] == ("tests", "times") for p in named), named
    E       AssertionError: [('pipeline', 'landing', 'signals', 'raised', 'cases')]
    E       assert False
    E        +  where False = all(<generator object test_a_hosts_retrospective_never_mentions_the_cases.<locals>.<genexpr> at 0x10915fe00>)
    tests/test_retro.py:5529: AssertionError

### Call 2

Command:
    sed -n 5490,5535p tests/test_retro.py; grep -n "cases" scripts/retro.py | grep -in "own_repo\|pop\|del \|host" | head -20
Exit: 0
Stages: 0 0 0
Output:
        named = [p for p in keys(json.loads(out)) if "cases" in Path(str(p[-1])).name.lower()]
        assert all(p[:2] == ("tests", "times") for p in named), named
        for text in (out, report):
            for said in ("skills' cases", "Skill evals", "run-cases"):
                assert said.lower() not in text.lower(), said


    # ---------------------------------------------------------------- what a change cost (174)
    1:226:# Side files a host's session never reads: ship's branch for the skills' cases, which
    3:228:# host whose base branch sets `[cases]` (`sdlc.has_cases()`, 313 R18).
    4:229:OWN_REPO_BRANCHES = {"ship": ("cases.md",)}
    5:237:    skills' cases (`sdlc.has_cases()`), the branches only a suite calls for (`OWN_REPO_BRANCHES`)
    26:459:    named = times.pop("cases", None)
    46:4159:def _records_conn(home: Path, cfg: dict, cases: list[dict] | None, conn=None, hosts=()):
    48:4173:        change_records.build(conn, changes, records_of, cases, list(hosts), sdlc.run_records)
    52:4263:            _records_conn(home, cfg, cases, conn, _records_hosts(home))
    63:4335:    cases and the slowest of them. It runs no host command."""
    72:5631:# The skills' cases' commands, like ship's branch for them (`OWN_REPO_BRANCHES`): a surface lists
    74:5633:OWN_REPO_COMMANDS = ("cases", "run-cases")
    76:5680:        if cases or c not in OWN_REPO_COMMANDS

### Call 3

Command:
    grep -n -i "cases" .sdlc/work/817-*/spec.md .sdlc/work/817-*/intent.md; grep -n "def _signals\b\|def _signals(" -A30 scripts/retro.py | head -50; grep -n "_own_repo\|has_cases" scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    2444-    line's that recorded them, and `untimed`, those from before they were kept, in no figure;
    2445-    `step`, the landing's `checks` steps' seconds; and `slowest`, the `indicators.TOP` checks by
    2446-    their median, each by `change` and `name`, with its `n`."""
    2447-    by_check: dict[tuple[str, str], list[float]] = {}
    2448-    untimed = 0
    2449-    for c in window:
    2450-        for check in c["counts"]["check_times"] if c["counts"] is not None else []:
    2451-            if check["seconds"] is None:
    2452-                untimed += 1
    2453-            else:
    228:# host whose base branch sets `[cases]` (`sdlc.has_cases()`, 313 R18).
    237:    skills' cases (`sdlc.has_cases()`), the branches only a suite calls for (`OWN_REPO_BRANCHES`)
    240:    own = sdlc.has_cases(home)
    4038:    if not sdlc._own_repo(home):
    4195:    if not sdlc._own_repo(home):
    5532:        process, autonomy, ways, cost, workarounds, shown if sdlc._own_repo(home) else None,
    5569:    f = report_figures(home, cfg, today, surface=sdlc._own_repo(home))
    5632:# them only in a repo with a suite, `sdlc.has_cases()`.
    5664:    return sdlc._own_repo(home) or sdlc.factory_enabled(home)[0]
    5672:    cases = sdlc.has_cases(home)

### Call 4

Command:
    grep -n "_signals(landings)\|def _pipeline\|_pipeline(" scripts/retro.py; grep -n "def has_cases" -A4 scripts/sdlc.py
Exit: 0
Output:
    2470:def _pipeline_memo(home: Path):
    2472:    many readers ask (nit 2026-12-26-12): `report_figures()` hands one to `_pipeline()` and to
    2485:def _pipeline(home: Path, changes: list[dict], previous: list[dict] | None, counts=None) -> dict:
    2603:            "signals": _signals(landings),
    4471:def _pipeline_speed_text(pipeline: dict | None, window: dict) -> str:
    4702:def _pipeline_quality_text(pipeline: dict | None) -> str:
    5512:    pipeline = _pipeline(home, changes, previous, counts)
    9009:    (`_pipeline()`'s, with no window before), `metrics_summary()` and `lead_view()`, never worked
    9181:    pipe = _pipeline(home, changes, None)
    7251:def has_cases(home: Path) -> bool:
    7252-    """Whether the repo has skills' cases to run: this plugin's own `evals/`, or a host's
    7253-    `[cases]` on its base branch. The one predicate retro's surface asks (313 R18)."""
    7254-    if _own_repo(home) and (home / CASES_DIR).is_dir():
    7255-        return True

### Call 5

Command:
    sed -n 2598,2606p scripts/retro.py; grep -n "def _signals_text" -A25 scripts/retro.py | head -30
Exit: 0
Stages: 0 0
Output:
    4561-    raised = [(k, n) for k, n in signals["raised"].items() if n]
    4562-    steps = ", ".join(f"{'+'.join(s['kinds'])} {s['cleared']}" for s in signals["clearing"])
    4563-    said = (
    4564-        f"raised {', '.join(f'{k} {n}' for k, n in raised)}; removed in turn, clearing "
    4565-        f"{steps or 'nothing'}"
    4566-        if raised
    4567-        else "no signal recorded"
    4568-    )
    4569-    return [
    4570-        f"- Landing signals: {said}; none {signals['none']}; unrecorded {signals['unrecorded']}; "
    4571-        f"of {signals['n']}."
    4572-    ]
    4573-
    4574-
    4575-def _accepts_text(accepts: dict | None) -> list[str]:
    4576-    """The `Acceptance checks:` line (619): their seconds, the untimed ones from before, the
    4577-    landing's `checks` step beside them, and the slowest by name; none for a report from
    4578-    before."""
    4579-    if not accepts:
    4580-        return []

### Call 6

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("scripts/retro.py"); t=p.read_text()
    t=t.replace('''            "signals": _signals(landings),''','''            "signals": _signals(landings, sdlc.has_cases(home)),''',1)
    t=t.replace('''def _signals(landings: list[dict]) -> dict:
        """What made the window's factory landings ask (817 R9), from each `Sdlc-Landed` line's
        `signals=` (`metrics.landed_signals()`), over the same landings `_gated()` counts: `raised`,
        each of `metrics.LANDED_SIGNALS` by how many changes recorded it; `clearing`, the running count''','''def _signals(landings: list[dict], cases: bool = True) -> dict:
        """What made the window's factory landings ask (817 R9), from each `Sdlc-Landed` line's
        `signals=` (`metrics.landed_signals()`), over the same landings `_gated()` counts: `raised`,
        each of `metrics.LANDED_SIGNALS` by how many changes recorded it, `cases` only where the repo
        has skills' cases (`cases`, `sdlc.has_cases()`, 170 R11); `clearing`, the running count''',1)
    t=t.replace('''        "raised": {k: sum(k in kinds for kinds in recorded) for k in sdlc.metrics.LANDED_SIGNALS},''','''        "raised": {
                k: sum(k in kinds for kinds in recorded)
                for k in sdlc.metrics.LANDED_SIGNALS
                if cases or k != "cases"
            },''',1)
    p.write_text(t,newline="\n")
    EOF
    git diff --stat scripts/retro.py; uv run --group dev pytest -q tests/test_retro.py::test_a_hosts_retrospective_never_mentions_the_cases 2>&1 | tail -1; uv run --group dev pytest -q tests/test_retro.py -k "signal or clearing" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
     scripts/retro.py | 83 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++
     1 file changed, 83 insertions(+)
    1 passed in 3.56s
    7 passed, 490 deselected in 4.13s

### Call 7

Command:
    uv run --group dev ruff format . | tail -1 && uv run --group dev ruff check . | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 817 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 13.591 tests/test_patch_round.py
    remote-gate-time 38.545 tests/test_pr_reading.py
    remote-gate-time 5.806 tests/test_prompt_paths.py
    remote-gate-time 1.258 tests/test_prompts.py
    remote-gate-time 76.341 tests/test_pull_request.py
    remote-gate-time 0.719 tests/test_records_ledger.py
    remote-gate-time 2.953 tests/test_register_edits.py
    remote-gate-time 48.333 tests/test_release_pull_request.py
    remote-gate-time 6.286 tests/test_resolve.py
    remote-gate-time 11.297 tests/test_retro_hosts.py
    remote-gate-time 0.094 tests/test_run_records.py
    remote-gate-time 3.702 tests/test_suite_shape.py
    remote-gate-time 13.718 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named - AssertionError: assert {'tests/test_....py': [], ...} == {'tests/test_....py': [], ...}
    FAILED tests/test_retro.py::test_the_pipeline_counts_what_made_each_landing_ask - AssertionError: assert ['sensitive',...'impact', ...] == ['sensitive',...'impact', ...]
    FAILED tests/test_gate_queue.py::test_memory_pressure_holds_the_head_of_the_queue - AssertionError: a ticket behind took the head's slot
    FAILED tests/test_autopilot.py::test_land_message_says_by_autopilot - AssertionError: assert 'Sdlc-Landed:...gnals=unknown' == 'Sdlc-Landed: by=autopilot'
    Remote gate red (red at gate (2): pytest, gate (4): pytest, gate (3): pytest): run 53156573668

### Call 8

Command:
    uv run --group dev pytest -q tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named tests/test_retro.py::test_the_pipeline_counts_what_made_each_landing_ask tests/test_gate_queue.py::test_memory_pressure_holds_the_head_of_the_queue tests/test_autopilot.py::test_land_message_says_by_autopilot 2>&1 | grep -E "^E |passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'tests/test_....py': [], ...} == {'tests/test_....py': [], ...}
    E
    E         Omitting 11 identical items, use -vv to show
    E         Differing items:
    E         {'tests/test_land.py': ['tests/train_helpers.py']} != {'tests/test_land.py': []}
    E         Use -v to get more diff
    E       AssertionError: assert ['sensitive',...'impact', ...] == ['sensitive',...'impact', ...]
    E
    E         At index 19 diff: 'probe' != 'cases'
    E         Right contains one more item: 'unread'
    E         Use -v to get more diff
    E       AssertionError: assert 'Sdlc-Landed:...gnals=unknown' == 'Sdlc-Landed: by=autopilot'
    E
    E         - Sdlc-Landed: by=autopilot
    E         + Sdlc-Landed: by=autopilot signals=unknown
    E         ?                          ++++++++++++++++
    3 failed, 1 passed in 7.94s

### Call 9

Command:
    grep -n "def test_every_load_of_a_left_out_file_is_named" -B30 tests/test_round_gate.py | grep -n "test_land.py\|LOADS\|= {" | head; grep -n "test_land.py" tests/test_round_gate.py; grep -n "def test_the_pipeline_counts_what_made_each_landing_ask" -A40 tests/test_retro.py | grep -n "LANDED_SIGNALS\|raised\|_repo\|cases" ; grep -n "def test_land_message_says_by_autopilot" -A12 tests/test_autopilot.py
Exit: 0
Output:
    5:6779-    root = _repo(tmp_path)
    18:6792-    raised = {k: v for k, v in signals["raised"].items() if v}
    19:6793-    assert raised == {"finding": 1, "checks": 2}, signals["raised"]
    20:6794-    assert list(signals["raised"]) == list(sdlc.metrics.LANDED_SIGNALS)
    25:6799-    speed = _part(_report(root), "Speed")
    26:6800-    line = ("- Landing signals: raised finding 1, checks 2; removed in turn, clearing checks 1, "
    41:6815-    nothing raised, which needn't be the commonest: `checks` is raised most, `shown` clears
    206:def test_land_message_says_by_autopilot(tmp_path) -> None:
    207-    """R3: a change landed under autopilot carries `Sdlc-Landed: by=autopilot` on its commit."""
    208-    root = _change(tmp_path)
    209-    folder = root / ".sdlc" / "work" / NAME
    210-    text = factory.landing.land_message(root, folder, "autopilot", False)
    211-    assert text.rstrip().splitlines()[-1] == "Sdlc-Landed: by=autopilot"
    212-    assert sdlc.metrics.parse_trailers(text)["landed"]["by"] == "autopilot"
    213-
    214-
    215-def test_autopilot_records_are_never_the_persons() -> None:
    216-    """R23: what autopilot writes in a change's folder is never a person's record: a ledger line it
    217-    answered is no kept, changed or answered call in the records' counts, and `findings.md` gains
    218-    no `By:` value for it."""

### Call 10

Command:
    sed -n 40,60p tests/test_round_gate.py; sed -n 85,100p tests/test_round_gate.py; sed -n 580,620p tests/test_round_gate.py
Exit: 0
Output:
            if path != "tests/test_retro.py":
                assert "plugins/factory/scripts/train.py" in round_gate.TRIGGERS[path], path


    def test_every_load_of_a_left_out_file_is_named() -> None:
        """Outcome 3: whatever repo code a left-out file's tests import or load is either one of its
        triggers or named in `UNTRIGGERED` with its reason, so a new dependency is a choice made here,
        never a change that slips past a round."""
        unnamed = {
            path: sorted(
                p
                for p in loads(ROOT / path, triggers)
                if p not in triggers and p not in round_gate.UNTRIGGERED
            )
            for path, triggers in round_gate.TRIGGERS.items()
        }
        assert unnamed == {path: [] for path in round_gate.TRIGGERS}
        assert "scripts/retro.py" in loads(ROOT / "tests/test_retro.py")
        assert "plugins/factory/scripts/landing.py" in loads(ROOT / "tests/test_train.py")
        assert "tests/train_driver.py" in loads(ROOT / "tests/test_land.py")

### Call 11

Command:
    f=$(git grep -l "^TRIGGERS" -- tests scripts plugins | head -1); echo $f; grep -n "train_helpers\|\"tests/test_land.py\"" $f
Exit: 0
Output:
    tests/round_gate.py
    38:        "tests/train_helpers.py",
    43:        f"tests/{name}.py": (f"tests/{name}.py", "tests/train_helpers.py", *_LANDING)

### Call 12

Command:
    sed -n 25,70p tests/round_gate.py
Exit: 0
Output:
            )
        },
        **{
            f"tests/{name}.py": (f"tests/{name}.py", "tests/land_helpers.py", *_LANDING)
            for name in ("test_land", "test_land_question", "test_land_checks", "test_land_base")
        },
        "tests/test_retro.py": (
            "tests/test_retro.py",
            "scripts/retro.py",
            "scripts/register_file.py",
            "scripts/register_github.py",
            "tests/issue_history.py",
        ),  # fmt: skip
    }
    # What those files import or load that brings none of their tests back, and why. Each is shared
    # with test files that always run, which catch most of a change to it there, and the landing's
    # full gate catches the rest. `test_round_gate.py` fails on a load named in neither list.
    UNTRIGGERED: dict[str, str] = {
        "scripts/sdlc.py": "loaded by nearly every test file",
        "plugins/factory/scripts/factory.py": "loaded by every factory test file",

### Call 13

Command:
    grep -n "Check:" .sdlc/work/817-*/spec.md; grep -n "_closes\|_three\|^from\|^import" tests/test_land.py | head -30
Exit: 0
Stages: 0 0
Output:
    99:    Check: a new suite test in `tests/test_land_question.py` builds ready changes that between them raise `behind` (below and past the bound), `probe`, `finding`, `checks` and `open` with `assumed`. It compares each change's `signals`, `
    107:    Check: `test_the_step_memos_change_no_step` and `test_a_green_train_of_three_gates_once` fail if the dropped reads come back past the new bounds.
    114:    Check: `checks.md`, *The field is documented*, a search of those files alone: each names `signals=`, and none says `gate=` is anything but the last field. It names no base ref, and no `checks.md` section names `$SDLC_BASE`.
    13:from __future__ import annotations
    15:import ast
    16:import json
    17:import os
    18:import subprocess
    19:import sys
    20:from pathlib import Path
    22:import in_process
    23:import pytest
    24:from factory_helpers import (
    31:from in_process import REAL_PROCESS_TESTS, InProcessRefused
    32:from land_helpers import (
    65:from train_driver import drive_train
    66:from train_helpers import _closes, _three
    76:    if not request.node.get_closest_marker("real_processes"):
    559:    root, trees = _three(tmp_path)
    589:              for n, sha in _closes(root).items()}  # fmt: skip

### Call 14

Command:
    sed -n 6775,6800p tests/test_retro.py
Exit: 0
Output:
            ("001-several", "by=person signals=finding,checks gate=full"),
            ("002-one", "by=autopilot signals=checks gate=full"),
            ("003-clear", "by=auto signals=none gate=reused"),
            ("004-before", "by=person gate=full"),
            ("005-unread", "by=person signals=unknown gate=full"),
        ]
        for name, landed in window:
            files = {"decision.md": READY, "runs/land-step.md": _land_step()}
            _factory(root, name, files, own=(f"Sdlc-Landed: {landed}",))
        _close(root, "006-by-hand")
        signals = _pipeline(root)["landing"]["signals"]
        raised = {k: v for k, v in signals["raised"].items() if v}
        assert raised == {"finding": 1, "checks": 2}, signals["raised"]
        assert list(signals["raised"]) == list(sdlc.metrics.LANDED_SIGNALS)
        assert (signals["none"], signals["unrecorded"], signals["n"]) == (1, 2, 5), signals
        assert signals["clearing"] == [
            {"kinds": ["checks"], "cleared": 1}, {"kinds": ["finding"], "cleared": 2},
        ], signals["clearing"]  # fmt: skip
        speed = _part(_report(root), "Speed")
        line = ("- Landing signals: raised finding 1, checks 2; removed in turn, clearing checks 1, "

### Call 15

Command:
    uv run --group dev pytest -q tests/test_round_gate.py tests/test_retro.py::test_the_pipeline_counts_what_made_each_landing_ask tests/test_retro.py::test_a_hosts_retrospective_never_mentions_the_cases tests/test_gate_queue.py::test_memory_pressure_holds_the_head_of_the_queue tests/test_autopilot.py::test_land_message_says_by_autopilot 2>&1 | tail -2; git grep -n "Sdlc-Landed: by=autopilot\"\|by=autopilot\"$" -- tests | head
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_round_gate.py::test_left_out_is_every_file_none_of_whose_triggers_changed
    1 failed, 73 passed in 17.40s
    tests/test_autopilot.py:3153:    assert "Sdlc-Landed: by=autopilot" in bodies, bodies
    tests/test_retro.py:4912:             own=("Sdlc-Landed: by=autopilot",))  # fmt: skip
    tests/test_retro.py:4943:             "runs/autopilot.md": notes}, own=("Sdlc-Landed: by=autopilot",))  # fmt: skip

### Call 16

Command:
    uv run --group dev pytest -q tests/test_round_gate.py::test_left_out_is_every_file_none_of_whose_triggers_changed 2>&1 | grep -E "^E |test_round_gate.py:[0-9]+" | head; sed -n 60,80p tests/test_round_gate.py
Exit: 0
Output:
        for shared in (
            "plugins/factory/scripts/landing.py",
            "plugins/factory/scripts/train.py",
            "tests/in_process.py",
            "tests/train_driver.py",
        ):
            assert round_gate.left_out(shared) == ["tests/test_retro.py"], shared
        for path in every:
            assert round_gate.left_out(path) == [p for p in every if p != path], path
        assert round_gate.left_out("scripts/closing.py") == [
            p for p in every if p != "tests/test_close_lock.py"
        ]
        assert round_gate.left_out("tests/train_helpers.py") == sorted([*lands, "tests/test_retro.py"])
        assert round_gate.left_out("tests/land_helpers.py") == sorted([*trains, "tests/test_retro.py"])


    def test_left_out_matches_whole_paths_only() -> None:
        """A path that only holds a trigger's name is no trigger: `SDLC_CHANGED` is one path a line."""
        every = sorted(round_gate.TRIGGERS)
        assert round_gate.left_out("other/scripts/retro.py\nscripts/retro.py.bak") == every

### Call 17

Command:
    uv run --group dev pytest -q tests/test_round_gate.py 2>&1 | tail -1; uv run --group dev ruff format . | tail -1; uv run --group dev ruff check . | tail -1
Exit: 0
Stages: 0 0
Output:
    70 passed in 10.07s
    1 file reformatted, 562 files left unchanged
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_round_gate.py. Call Read before editing.]

### Call 18

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 817 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 19

Command:
    ls .sdlc/work/817-*/build/ 2>/dev/null; ls .sdlc/work/817-*/; git status --short | head -40
Exit: 0
Stages: 0 0
Output:
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/train.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/round_gate.py
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_land_base.py
     M tests/test_land_checks.py
     M tests/test_land_direct_train.py
     M tests/test_land_pr.py
     M tests/test_land_question.py
     M tests/test_metrics.py
     M tests/test_retro.py
     M tests/test_round_gate.py
     M tests/test_train.py
     M tests/test_train_gate.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/

### Call 20

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 817 2>&1 | tail -3; echo "exit=$?"; cat .sdlc/work/817-*/plan.md | head -30
Exit: 0
Stages: 0 0
Output:
    > Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
    > this — the value is that Claude read the codebase first. Copy the approved plan
    > from ~/.claude/plans/ and trim it to the sections below.

    ## Files to change

    <Path + one line on what happens to it. New files marked `(new)`. List tests and docs as their own
    lines — they are separate edits from the code, and the ones that get forgotten.>

    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.

### Call 21

Command:
    sed -n 100,108p .sdlc/work/817-*/spec.md; git diff tests/test_train_gate.py tests/test_train.py | grep -n "BOUND\|Measured\|plus" 
Exit: 0
Stages: 0 0
Output:
        - R8's pin, which fails on any reorder of `SIGNAL_KINDS`.
    15. **R15.** The git-call bounds are set to what the suite measures once the change is in:
        - `TRAIN_GIT_BOUND` (`tests/test_train.py`) exactly, as its last entries were;
        - `READING_GIT_BOUND` and `STEP_GIT_BOUND` (`tests/test_train_gate.py`) to the measured figure plus their comments' margins, wherever the figure falls.

        Each comment gains a line naming the figure.
        Check: `test_the_step_memos_change_no_step` and `test_a_green_train_of_three_gates_once` fail if the dropped reads come back past the new bounds.
    16. **R16.** The docs say what the field is and what the retrospective counts, in these places:
    151:-TRAIN_GIT_BOUND = 494
    154:+TRAIN_GIT_BOUND = 485
    219:-# that plus 5%.
    220:-READING_GIT_BOUND = 255
    221:+# that plus 5%. 254 with 817's cuts to the landing's reads, the bound that plus 5%.
    222:+READING_GIT_BOUND = 267
    228: # cuts to the readings. Measured again at 156 on 2026-12-20 (487), on the base after 484 landed,
    229: # whose calls had grown to meet the old bound exactly: the bound is that plus 10%, so the next
    231:-STEP_GIT_BOUND = 171
    232:+# change that adds a git call to a landing step has room. Measured at 170 with 817's cuts to the
    233:+# landing's reads, the bound that plus 10%.
    234:+STEP_GIT_BOUND = 187

### Call 22

Command:
    grep -n "if count < bound" plugins/factory/scripts/landing.py; grep -n "if not parts or (probe" plugins/factory/scripts/landing.py; grep -n "def test_a_green_train_of_three_gates_once" -A3 tests/test_train_gate.py | head; grep -n "READING_GIT_BOUND\|STEP_GIT_BOUND" tests/test_train_gate.py
Exit: 0
Output:
    2486:    if count < bound:
    2527:    if not parts or (probe and cfg["land"].get("probe")):
    97:def test_a_green_train_of_three_gates_once(tmp_path, capsys, monkeypatch) -> None:
    98-    """R5: a train of three with no red gate, no fix and no move runs the base branch's check
    99-    once, at the tip, in change 3's worktree, before any reviewer reads any change.
    100-
    105:    `READING_GIT_BOUND`, under half what they started before the memo. 326 R6: the git calls
    107:    `STEP_GIT_BOUND`. One drive serves all four (416)."""
    132:    assert read <= READING_GIT_BOUND, f"{read} git calls in {len(spans)} readings"
    133:    assert sum(counted) <= STEP_GIT_BOUND, f"{sum(counted)} git calls in {len(counted)} steps"
    2041:READING_GIT_BOUND = 267
    2071:STEP_GIT_BOUND = 187

### Call 23

Command:
    sed -n 2484,2488p plugins/factory/scripts/landing.py; sed -n 2525,2529p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if count is None:
            return 0, []
        if count < bound:
            return count, []
        fork = factory._git(worktree, "merge-base", f"refs/heads/{base}", "HEAD")
        # The host's probe is given the change's checkout and may edit it: its parts are read again
        # after one ran (817 R13), never reused from before it.
        if not parts or (probe and cfg["land"].get("probe")):
            parts = land_parts(folder, pre or {}, worktree, cfg)
        if pre is None:

### Call 24

Command:
    uv run --group dev pytest -q tests/test_train_gate.py::test_a_green_train_of_three_gates_once 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 7.03s

### Call 25

Command:
    cp tests/test_train_gate.py /tmp/817_tg.py && python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_train_gate.py");t=p.read_text()
    t=t.replace("READING_GIT_BOUND = 267","READING_GIT_BOUND = 0").replace("STEP_GIT_BOUND = 187","STEP_GIT_BOUND = 0")
    t=t.replace('assert read <= READING_GIT_BOUND,','print("READ", read, "STEP", sum(counted)); assert read <= READING_GIT_BOUND,')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -s tests/test_train_gate.py::test_a_green_train_of_three_gates_once 2>&1 | grep -E "^READ" ; cp /tmp/817_tg.py tests/test_train_gate.py; git diff --stat tests/test_train_gate.py
Exit: 0
Output:
    READ 254 STEP 170
     tests/test_train_gate.py | 9 +++++----
     1 file changed, 5 insertions(+), 4 deletions(-)

### Call 26

Command:
    grep -n "^READING_GIT_BOUND\|^STEP_GIT_BOUND" tests/test_train_gate.py; uv run --group dev pytest -q tests/test_land_base.py::test_a_change_below_the_bound_is_never_compared_with_its_base tests/test_land_question.py::test_a_change_entry_reads_its_parts_once_but_after_a_probe tests/test_land_question.py::test_the_reads_dropped_change_no_signal tests/test_train_gate.py::test_a_green_train_of_three_gates_once 2>&1 | tail -1; rm -f /tmp/817_tg.py
Exit: 0
Output:
    2041:READING_GIT_BOUND = 267
    2071:STEP_GIT_BOUND = 187
    4 passed in 11.39s

### Call 27

Command:
    ls /tmp/817_tg.py 2>&1 | head -1; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 817 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ls: /tmp/817_tg.py: No such file or directory
    817-a-landing-records-what-made-it-ask: this code already passed an earlier check (2027-01-01T15:27:01Z), which the round's snapshot takes as its gate; nothing ran

### Call 28

Command:
    cat .sdlc/work/817-*/decisions.md; sed -n 1,22p .sdlc/work/817-*/spec.md | tail -12
Exit: 0
Stages: 0 0
Output:
    # Decisions

    - [x] R1 (person, revise): yes, send it back with three changes, and the intent was edited to match the first two. (1) Replace the `alone` count (R9, R10) with a running count of what would have cleared: starting from no kind removed, remov
    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    Nits taken in: none.

    What a landing records:

    1. **R1.** `land-check --asking` records the signal kinds of each asked change in that change's `LAND_SHOWN` entry, as `kinds`, beside its `lines` and `checks_sha`. The kinds are the distinct ones its batch entry carried, in `SIGNAL_KINDS`

