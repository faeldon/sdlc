# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7a3da204-1c4a-4948-8d06-49e98999227e
Task: rework

### Call 1

Command:
    grep -n "^def record_ui_left_out" -A22 plugins/factory/scripts/factory.py; grep -n "^def _unvouched_refusal" -A25 plugins/factory/scripts/factory.py; grep -n "_unvouched_refusal(" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    6414-def record_session_start(root: Path, folder: Path, row: dict) -> None:
    6415-    """Append `row` to `folder`'s `SESSION_STARTS`, vouched as the whole file it makes. Raises
    6416-    OSError when the ledger can't take it, writing nothing, which the callers let pass: that
    6417-    session then resumes as one with no row. The caller refuses an unvouched file first
    6418-    (`_unvouched_refusal()`), so an edited row is never vouched by the next."""
    6419-    path = folder / run_records.SESSION_STARTS
    6420-    before = path.read_text(encoding="utf-8") if path.is_file() else ""
    6421-    text = before + ("\n" if before and not before.endswith("\n") else "") + json.dumps(row) + "\n"
    6422-    _vouch(root, folder, path, text)
    6423-    path.parent.mkdir(parents=True, exist_ok=True)
    plugins/factory/scripts/factory.py:6311:    if _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:6376:    has refused a record the script didn't write (`_unvouched_refusal()`)."""
    plugins/factory/scripts/factory.py:6398:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    plugins/factory/scripts/factory.py:6418:    (`_unvouched_refusal()`), so an edited row is never vouched by the next."""
    plugins/factory/scripts/factory.py:6572:    if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:7934:        if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:7968:        if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:7981:        if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:8087:    if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:9854:    if why := _unvouched_refusal(root, folder, path):

### Call 2

Command:
    grep -n "^def shots(" -A75 plugins/factory/scripts/factory.py
Exit: 0
Output:
    16011-    if record["problem"]:
    16012-        served = log.read_text(encoding="utf-8", errors="replace").strip()[-500:]
    16013-        record["server_tail"] = served
    16014-    record_path.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8", newline="\n")
    16015-    return paths, record
    16016-
    16017-
    16018-def base_shots_dir(root: Path, folder: Path) -> Path:
    16019-    """The change's base screenshot set (651 R12): `.sdlc/reports/shots/<change>/base/`, its PNGs
    16020-    and `shots.json` in the folder itself, a layout no `<label>/<role>/shots.json` glob matches, so
    16021-    neither a UI reviewer nor ship's `_current_shots()` reads it as the change's."""
    16022-    return root / run_records.REPORTS / "shots" / folder.name / "base"
    16023-
    16024-
    16025-def names_ui_path(root: Path, folder: Path, ui: dict) -> bool:
    16026-    """Whether change `folder`'s intent or spec names a tracked path under `[ui] paths`, as
    16027-    `touches_sensitive()` reads named paths (`holding.named_paths()`)."""
    16028-    base = _base(root)
    16029-    if not base:
    16030-        return False

### Call 3

Command:
    grep -n "shots_left_out\|take_base_shots\|base_shots_dir\|record_ui_left_out" plugins/factory/scripts/*.py scripts/*.py tests/*.py | grep -v "^.*def " ; sed -n 12205,12240p plugins/factory/scripts/factory.py
Exit: 0
Output:
                try:
                    with (
                        machine_pool.machine_slots(
                            root,
                            cfg["machine"],
                            folder.name,
                            "ui-agent",
                            level,
                            step="shots",
                            record=folder,
                        )  # fmt: skip
                        if AGENT_HOLD.get("commands") is not None
                        else nullcontext()
                    ):
                        paths, record = shots(root, folder, label, cfg["ui"], role)
                except SlotWaitExpired as e:
                    out = {"change": folder.name, "task": task, "role": role}
                    return emit({**out, "problem": _agent_wait_problem(e)}, 1)
                if record["problem"]:
                    why = f"the screenshots failed, so the {role} review doesn't run blind: "

### Call 4

Command:
    grep -rn "\"taken\"\|'taken'" plugins/factory/scripts/factory.py | head -3; grep -rn "factory.shots(\|= shots(" tests/*.py plugins/factory/scripts/*.py | head; grep -n "^import hashlib\|^import" plugins/factory/scripts/factory.py | head -20
Exit: 0
Stages: 0 0
Output:
    121:import argparse
    122:import fnmatch
    123:import functools
    124:import hashlib
    125:import importlib.util
    126:import json
    127:import ntpath
    128:import os
    129:import posixpath
    130:import re
    131:import shlex
    132:import shutil
    133:import socket
    134:import stat
    135:import subprocess
    136:import sys
    137:import tempfile
    138:import threading
    139:import time
    140:import tomllib

### Call 5

Command:
    sed -n 176,190p tests/test_factory_ui.py
Exit: 0
Output:
        assert any("/drafts/" in s["command"] for s in record["shots"])
        first = record["shots"][0]["command"]
        assert first.endswith(f'"{(where / "index-1280x800.png").relative_to(root).as_posix()}"')
        # A round already shot is reused, never shot again.
        (tmp_path / "server.pid").unlink()
        again, record = factory.shots(root, folder, "round-1", ui, "ui")
        assert again == paths and not (tmp_path / "server.pid").exists()


    def test_shots_wait_for_the_server_where_the_url_says(tmp_path) -> None:
        """F1: the readiness check goes to `[ui] url`'s host, resolved to each of its addresses."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        ui = _ui(tmp_path, url="http://localhost:{port}", pages=["/"], widths=[[390, 844]])
        paths, record = factory.shots(root, folder, "round-1", ui, "ui")

### Call 6

Command:
    grep -rn 'build").glob\|"build" / "\*\|build/\*\.md\|glob("\*\.md")' plugins/factory/scripts/*.py scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/autopilot.py:1023:    for path in sorted((folder / "build").glob("round-*.md")):
    plugins/factory/scripts/autopilot.py:1095:    for path in sorted(folder.rglob("*.md")):
    plugins/factory/scripts/landing.py:4339:    for path in (folder / "build").glob("land-*.gate.md"):
    plugins/factory/scripts/landing.py:4567:        roles = sorted(p.stem for p in path.glob("*.md") if p.name != factory.run_records.VERIFIED)
    plugins/factory/scripts/train.py:2196:    for path in (folder / "build").glob("*.gate.md"):
    plugins/factory/scripts/train.py:2945:    for path in sorted((folder / "build").glob("*.gate.md")):
    plugins/factory/scripts/factory.py:1941:    for path in (folder / "build").glob("round-*.answered.md"):
    plugins/factory/scripts/factory.py:2000:    for path in (folder / "build").glob("round-*.directed.md"):
    plugins/factory/scripts/factory.py:3402:    names = [p.stem[6:] for p in (folder / "build").glob("round-*.md")]
    plugins/factory/scripts/factory.py:3521:        p for p in (folder / "build").glob(f"round-*{suffix}") if p.name[6 : -len(suffix)].isdigit()

### Call 7

Command:
    sed -n 650,725p tests/test_factory_ui.py
Exit: 0
Output:
    def test_a_landing_round_s_ui_review_is_never_left_out(tmp_path, capsys, claude) -> None:
        """651 R13: a landing round's UI review always runs, its shots matching the base's or not."""
        root, folder = _shot_base_then_built(tmp_path, capsys)
        assert factory.shots_left_out(root, folder, "land-review", "ui", []) is None
        paths, record = factory.shots(root, folder, "round-1", factory.load_config(root)[0]["ui"], "ui")
        assert record["problem"] is None, record
        assert factory.shots_left_out(root, folder, "review", "ui", paths) == MATCHED
        for task in ("land-review", factory.REASK, "land-reask", "mend"):
            assert factory.shots_left_out(root, folder, task, "ui", paths) is None, task


    def test_a_forged_left_out_record_reads_as_none(tmp_path, capsys) -> None:
        """651 R14: a left-out record the records ledger doesn't vouch for leaves its role expected."""
        root, folder = _shot_base_then_built(tmp_path, capsys)
        (folder / "build" / "round-1.left-out.md").write_text(
            f"LEFT-OUT: ui: {MATCHED}\n", encoding="utf-8"
        )
        out = _verdicts(root, capsys)
        assert "ui" in out["missing"] and out["panel"]["left_out"] == [], out

### Call 8

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py 2>&1 | grep -E "^E  |passed|failed|^FAILED" | cut -c1-220 | head
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert 'LEFT-OUT: ui...T: ux: None\n' == 'LEFT-OUT: ui...e and width\n'
    E
    E         - LEFT-OUT: ui: its screenshots match the base's on every page and width
    E         - LEFT-OUT: ux: its screenshots match the base's on every page and width
    E         + LEFT-OUT: ui: None
    E         + LEFT-OUT: ux: None
    E       AssertionError: []
    E       assert {'code', 'security', 'ui'} <= set()
    E
    E         Extra items in the left set:

### Call 9

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py 2>&1 | grep -E "^E  |passed|failed|^FAILED" | cut -c1-220 | head
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: []
    E       assert {'code', 'security', 'ui'} <= set()
    E
    E         Extra items in the left set:
    E         'security'
    E         'code'
    E         'ui'
    E       assert "its screenshots match the base's on every page and width" is None
    E        +  where "its screenshots match the base's on every page and width" = <function shots_left_out at 0x107eca340>(PosixPath('<tmp>/pytest-of-<user>/pytest-3524/
    E        +    where <function shots_left_out at 0x107eca340> = factory.shots_left_out

### Call 10

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py 2>&1 | grep -E "^E  |passed|failed|^FAILED" | cut -c1-220 | head
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: []
    E       assert {'code', 'security'} <= set()
    E
    E         Extra items in the left set:
    E         'security'
    E         'code'
    FAILED tests/test_factory_ui.py::test_a_forged_line_for_another_role_is_never_vouched
    1 failed, 26 passed in 21.01s

### Call 11

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_ui.py")
    s = p.read_text(encoding="utf-8")
    old1 = """    assert factory.left_out_of(root, folder, 1) == []
        missing = _verdicts(root, capsys)["missing"]
        assert {"code", "security"} <= set(missing), missing
    """
    new1 = """    assert factory.left_out_of(root, folder, 1) == []
        _review(root, 1, "ux", "VERDICT: PASS")
        missing = _verdicts(root, capsys)["missing"]
        assert {"code", "security", "ui"} <= set(missing), missing
    """
    old2 = """    assert factory.left_out_of(root, folder, 1) == [{"role": "ui", "why": MATCHED}]
        assert "code" in _verdicts(root, capsys)["missing"]
    """
    new2 = """    assert factory.left_out_of(root, folder, 1) == [{"role": "ui", "why": MATCHED}]
        _review(root, 1, "ux", "VERDICT: PASS")
        missing = _verdicts(root, capsys)["missing"]
        assert "code" in missing and "ui" not in missing, missing
    """
    assert s.count(old1) == 1 and s.count(old2) == 1
    s = s.replace(old1, new1).replace(old2, new2)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py 2>&1 | grep -E "^E  |passed|failed|^FAILED" | cut -c1-220 | head
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: []
    E       assert {'code', 'security', 'ui'} <= set()
    E
    E         Extra items in the left set:
    E         'security'
    E         'code'
    E         'ui'
    FAILED tests/test_factory_ui.py::test_a_forged_line_for_another_role_is_never_vouched
    1 failed, 26 passed in 14.56s

### Call 12

Command:
    grep -n "def _review\b\|def _verdicts\|def claude\|def _build_report" -A14 tests/test_factory_ui.py tests/factory_helpers.py | head -90
Exit: 0
Stages: 0 0
Output:
    tests/factory_helpers.py-185-    here it only lets a stand-in reply say what its session ran. What a test's stand-in session
    tests/factory_helpers.py-186-    ran, given to `agent` as its stream's calls or written as the reply's record (`_recorded()`)."""
    tests/factory_helpers.py-187-    lines = text.splitlines()
    tests/factory_helpers.py-188-    if "## Evidence" not in [line.strip() for line in lines]:
    --
    tests/factory_helpers.py:251:def _verdicts(root, capsys, head=None) -> dict:
    tests/factory_helpers.py-252-    return _run(capsys, factory.cmd_verdicts, root, "008", head)[1]
    tests/factory_helpers.py-253-
    tests/factory_helpers.py-254-
    tests/factory_helpers.py-255-# ---------------------------------------------------------------- the stop record (085)
    tests/factory_helpers.py-256-
    tests/factory_helpers.py-257-
    tests/factory_helpers.py-258-def _record(root, capsys, head: str) -> tuple[int, dict]:
    tests/factory_helpers.py-259-    return _run(capsys, factory.cmd_verdicts, root, "008", head, True)
    tests/factory_helpers.py-260-
    tests/factory_helpers.py-261-
    tests/factory_helpers.py-262-def _head(root: Path) -> str:
    tests/factory_helpers.py-263-    return _git(root, "rev-parse", "--short", "HEAD")
    tests/factory_helpers.py-264-
    tests/factory_helpers.py-265-

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_ui.py")
    s = p.read_text(encoding="utf-8")
    old = """    _review(root, 1, "ux", "VERDICT: PASS")
        missing = _verdicts(root, capsys)["missing"]
        assert {"code", "security", "ui"} <= set(missing), missing
    """
    new = """    _review(root, 1, "ux", "VERDICT: PASS")
        v = _verdicts(root, capsys)
        missing = v["missing"]
        assert {"code", "security", "ui"} <= set(missing), {k: v[k] for k in v if k != "rounds"} | {"r": v["rounds"][-1:]}
    """
    s = s.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py -k forged_line 2>&1 | grep -E "^E  " | head -3 | cut -c1-3000
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'decision': None, 'head': '9d7a43b', 'head_moved': False, ...}
    E       assert {'code', 'security', 'ui'} <= set()
    E

### Call 14

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py -k forged_line -vv 2>&1 | grep -E "^E  " | head -3 | cut -c1-4000
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'decision': None, 'head': 'd15b607', 'head_moved': False, ...}
    E       assert {'code', 'security', 'ui'} <= set()
    E

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_ui.py")
    s = p.read_text(encoding="utf-8")
    s = s.replace('''    v = _verdicts(root, capsys)
        missing = v["missing"]
    ''', '''    v = _verdicts(root, capsys)
        import json as _j; Path("/tmp/651-v.json").write_text(_j.dumps(v, indent=1))
        missing = v["missing"]
    ''')
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py -k forged_line >/dev/null 2>&1; python3 -c "
    import json; v=json.load(open('/tmp/651-v.json'))
    for k in v:
      if k!='rounds': print(k, json.dumps(v[k])[:300])
    print(json.dumps(v['rounds'])[:1500])"
Exit: 0
Output:
    findings []
    built 1
    gate_why "the base branch's .sdlc/config.toml has no [commands] check"
    gate null
    directions []
    again []
    directing []
    park_stale false
    parked null
    reworked null
    settled []
    repeats []
    untouched []
    reask []
    next "stop"
    way "mend"
    answered null
    handed []
    docs_round false
    [{"round": 1, "kind": "round", "reviews": {"ux": {"verdict": "PASS", "changes": [], "preexisting": [], "nits": []}}, "complete": false, "verified": null, "start": false}]

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_ui.py")
    s = p.read_text(encoding="utf-8")
    old = '''    _review(root, 1, "ux", "VERDICT: PASS")
        v = _verdicts(root, capsys)
        import json as _j; Path("/tmp/651-v.json").write_text(_j.dumps(v, indent=1))
        missing = v["missing"]
        assert {"code", "security", "ui"} <= set(missing), {k: v[k] for k in v if k != "rounds"} | {"r": v["rounds"][-1:]}
    '''
    new = '''    _review(root, 1, "ui", "VERDICT: PASS")
        missing = _verdicts(root, capsys)["missing"]
        assert {"code", "security", "ux"} <= set(missing), missing
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    rm -f /tmp/651-v.json
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py 2>&1 | grep -E "^E  |passed|failed|^FAILED" | cut -c1-220 | head
Exit: 0
Stages: 0 0 0 0
Output:
    27 passed in 14.80s

### Call 17

Command:
    grep -n "def record_base_hashes\|def base_hashes\|def shots_left_out\|def record_ui_left_out\|def left_out_of" plugins/factory/scripts/factory.py
Exit: 0
Output:
    16079:def record_base_hashes(root: Path, folder: Path, paths: list[Path]) -> None:
    16089:def base_hashes(root: Path, folder: Path) -> dict[str, str]:
    16103:def shots_left_out(
    16132:def record_ui_left_out(root: Path, folder: Path, n: int, role: str, why: str) -> str | None:
    16152:def left_out_of(root: Path, folder: Path, n: int | None) -> list[dict]:

### Call 18

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_forged_line_for_another_role_is_never_vouched 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'task': 'review', 'role': 'ui', 'round': 1, ...}
    E       assert (0 == 0 and 'left_out' not in {'change': '008-reopen-drafts', 'task': 'review', 'role': 'ui', 'round': 1, ...})
    1 failed in 0.85s

### Call 19

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_a_forged_line_for_another_role_is_never_vouched 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       assert [{'role': 'co...e and width'}] == [{'role': 'ui...e and width'}]
    E
    E         At index 0 diff: {'role': 'code', 'why': 'x'} != {'role': 'ui', 'why': "its screenshots match the base's on every page and width"}
    E         Left contains one more item: {'role': 'ui', 'why': "its screenshots match the base's on every page and width"}

### Call 20

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_forged_shots_never_leave_a_review_out 2>&1 | grep -E "^E  |passed|failed|test_factory_ui.py:[0-9]+:" | cut -c1-200 | head -5
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'task': 'review', 'role': 'ui', 'round': 1, ...}
    E       assert (0 == 0 and 'left_out' not in {'change': '008-reopen-drafts', 'task': 'review', 'role': 'ui', 'round': 1, ...})
    tests/test_factory_ui.py:757: AssertionError
    1 failed in 0.62s

### Call 21

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_forged_shots_never_leave_a_review_out 2>&1 | grep -E "^E  |passed|failed|test_factory_ui.py:[0-9]+:" | cut -c1-200 | head -5
Exit: 0
Stages: 1 0 0 0
Output:
    E       assert "its screenshots match the base's on every page and width" is None
    E        +  where "its screenshots match the base's on every page and width" = <function shots_left_out at 0x108b02480>(PosixPath('<tmp>/pytest-of-ja
    E        +    where <function shots_left_out at 0x108b02480> = factory.shots_left_out
    tests/test_factory_ui.py:773: AssertionError
    1 failed in 1.81s

### Call 22

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py::test_forged_shots_never_leave_a_review_out 2>&1 | grep -E "^E  |passed|failed|test_factory_ui.py:[0-9]+:" | cut -c1-200 | head -5
Exit: 0
Stages: 1 0 0 0
Output:
    E       assert "its screenshots match the base's on every page and width" is None
    E        +  where "its screenshots match the base's on every page and width" = <function shots_left_out at 0x109342520>(PosixPath('<tmp>/pytest-of-ja
    E        +    where <function shots_left_out at 0x109342520> = factory.shots_left_out
    tests/test_factory_ui.py:767: AssertionError
    1 failed in 1.74s

### Call 23

Command:
    timeout 600 uv run --group dev pytest -q tests/test_factory_ui.py 2>&1 | tail -1; git diff --stat -- plugins/factory/scripts/factory.py | tail -1
Exit: 0
Stages: 0 0
Output:
    27 passed in 18.42s
     1 file changed, 231 insertions(+), 37 deletions(-)

### Call 24

Command:
    grep -n "panel.md\|left-out\|base-shots\|test reviewer stays out\|runs no test reviewer\|base set\|base's" plugins/factory/README.md | cut -c1-200
Exit: 0
Stages: 0 0
Output:
    973:  a light round runs the code and behaviour reviewers, and the light depth runs no test reviewer
    979:  `build/round-<N>.panel.md` and reads that record alone, once a run, at the light depth alone:
    1347:shoots a base set, once, of every page at every width while its worktree still is the base, under
    1349:stop); a build round's ui or ux review whose screenshots match the base's on every page and width,
    1351:`build/round-<N>.left-out.md` instead, which `verdicts`, the board's review step and the landing
    1352:question name with its reason. Any byte that differs, a base set missing or failed, and a landing
    1408:  build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines, SKIP: none or UNREAD: <why>: the
    1991:- **The light depth runs no test reviewer** (651): it caught nothing there in the window, and its
    1995:- **The test reviewer stays out of a Tier 1's light rounds**: 129's miss came with the landing's
    2255:  ship's UI review (`_ui_at()`, `_current_shots()`), never the base set in its `base/` folder,

### Call 25

Command:
    sed -n 1340,1360p plugins/factory/README.md; echo ----; sed -n 1395,1425p plugins/factory/README.md; echo ----; sed -n 1985,2003p plugins/factory/README.md; echo ---; sed -n 2248,2260p plugins/factory/README.md
Exit: 0
Output:
    - **`[light] rounds` stays 2 and `rounds` 3**: each miss came from rounds that passed, not rounds
      that ran out.
    - **The builder may skip the added light reviewers, never `code`** (569): reviewers were the
      window's largest cost after the builder (2026-12-24: behaviour 103 runs, test 63 at Tier 2),
      and a diff that only edits prose or a test needs fewer of them. The builder has read the diff it
      wrote, and the landing still runs behaviour on every light change, so a skipped build-round
    ---
      `take-notes`, read by the spec-writer, and put back by core's `drop` for each seed the register
      still holds (on GitHub issues, its issue still holds them, so none is put back). The factory's
      `spike --end` appends its section to the filed ones, never rewriting what is there.
    - **A change's spike rows**, `runs/spike.jsonl` on its branch, which close reads through
      `run_records.spike_rows()` into `Sdlc-Spike`'s seed keys (584); and `sdlc.py branch-figures`,
      which `spike --end` runs for a row's figures, so transcripts are read by `metrics.py` alone.
    - **The base branch's `[ui]` and the screenshot sets** under `.sdlc/reports/shots/<change>/`, for
      ship's UI review (`_ui_at()`, `_current_shots()`), never the base set in its `base/` folder,
      whose layout no `<label>/<role>/shots.json` glob matches.
    - **Its skill folders' names and `factory.py`'s `@command` names**, as text, for the
      retrospective's `surface` (`COMMAND_RE`).

    ## License

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text(encoding="utf-8")
    old_ui = """`.sdlc/reports/shots/<change>/base/` (a failed shot is only its record's, never the builder's
    stop); a build round's ui or ux review whose screenshots match the base's on every page and width,
    byte for byte, then starts no session, and `agent` writes the vouched
    `build/round-<N>.left-out.md` instead, which `verdicts`, the board's review step and the landing
    question name with its reason. Any byte that differs, a base set missing or failed, and a landing
    round's review run as before.
    """
    new_ui = """`.sdlc/reports/shots/<change>/base/` (a failed shot is only its record's, never the builder's
    stop), each PNG's hash vouched in the change folder's `build/base-shots.md`; a build round's ui or
    ux review whose screenshots match the base's on every page and width, byte for byte, each shot in
    that session and hashing to the recorded hash, then starts no session, and `agent` writes the
    vouched `build/round-<N>.left-out.md` instead, which `verdicts`, the board's review step and the
    landing question name with its reason. Any byte that differs, a set reused from disk, a base
    record missing, failed or unvouched, and a landing round's review run as before.
    """
    old_list = """                                records ledger vouches for it
      build/round-<N>.directed.md"""
    new_list = """                                records ledger vouches for it
      build/round-<N>.left-out.md   LEFT-OUT: <reviewer>: <why> lines, the ui or ux review a build
                                    round left out and why, written by agent when that session's
                                    screenshots match the base set's; read for ui and ux alone, only
                                    while the records ledger vouches for it
      build/base-shots.md           SHOT: <png> <sha256> lines, the base set's hashes, written by the
                                    first build session that shot it; read only while the records
                                    ledger vouches for it
      build/round-<N>.directed.md"""
    old_bul = """- **The light depth runs no test reviewer** (651): it caught nothing there in the window, and its
      one catch came at the full depth.
    """
    new_bul = """- **The light depth runs no test reviewer** (651), at either tier: it caught nothing there in the
      window, and its one catch came at the full depth. 129's miss, which once kept it out of a Tier
      1's light rounds alone, came with the landing's rebase, which no build round sees.
    """
    old_gone = """- **The test reviewer stays out of a Tier 1's light rounds**: 129's miss came with the landing's
      rebase, which no build round sees, and a Tier 1 has no numbered requirements to read tests
      against.
    """
    for o, n in ((old_ui, new_ui), (old_list, new_list), (old_bul, new_bul), (old_gone, "")):
        assert s.count(o) == 1, o[:60]
        s = s.replace(o, n)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    git grep -n "test reviewer stays out\|Tier 1's light rounds" -- . ':!.sdlc/work' | cut -c1-200
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    git grep -n "panel\.md\|byte for byte\|match the base" -- . ':!.sdlc/work' ':!tests/prompts' | grep -v "^plugins/factory/scripts/factory.py:.*def \|^tests/" | cut -c1-180
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/README.md:2044:an approved spec draft copied into `spec.md` byte for byte (`write-spec`); the screenshots a UI
    plugins/factory/scripts/factory.py:2526:    ` (<answers>)`, byte for byte. Its answers, then the long question's overflow on a `hold`'s
    plugins/factory/scripts/factory.py:5801:    return folder / "build" / f"round-{n}.panel.md"
    plugins/factory/scripts/factory.py:8434:    """Copy `runs/spec-draft.md` into `spec.md`, byte for byte, once the person said yes, or, with
    plugins/factory/scripts/factory.py:8939:    """The text of `rel` in the main checkout, stripped at both ends and kept byte for byte
    plugins/factory/scripts/factory.py:8986:    byte for byte otherwise; `names` (change numbers or seed ids, comma-separated, or none);
    plugins/factory/scripts/factory.py:9191:    `decision-<n>.md`, byte for byte, then `stage: build`. With `words`, the id of the person's
    plugins/factory/scripts/factory.py:12242:            # Shots byte for byte the base's leave the review out, with no session (651 R13).
    plugins/factory/scripts/factory.py:14291:    # The notes filed with the group's entries start the folder's own (545), byte for byte; one
    plugins/factory/scripts/factory.py:14843:    rest, byte for byte; None when it opens with no closed block."""
    plugins/factory/scripts/factory.py:14861:    added before its closing `---`, then the draft's body byte for byte, its first `# NNN` heading
    plugins/factory/scripts/factory.py:16100:SHOTS_MATCH = "its screenshots match the base's on every page and width"
    plugins/factory/scripts/patch_round.py:109:    """Whether a patch round's diff is reviewed (R13), and why: its `paths` match the base
    plugins/factory/scripts/train.py:109:    the next heading outside a fence, every other line left byte for byte. The ids it deleted, in
    plugins/factory/skills/build/SKILL.md:211:> ux reviewers, which start <serve>, each left out of a round whose screenshots match the base's,
    scripts/register_github.py:1082:    """The text below a `FILED_MARK` line alone in `body`, byte for byte: what someone filed on a
    scripts/run_records.py:1389:# The panel record (569 R2), `build/round-<N>.panel.md`, which `factory.py agent --task build`
    scripts/run_records.py:2900:    (569 R15): None with no panel record (`build/round-<N>.panel.md`) in the commit, else `STEP`'s
    scripts/run_records.py:4142:    byte for byte. A text the joined ones already hold whole is skipped, so notes that several
    scripts/sdlc.py:13648:    """Write notes `read_notes()` read, byte for byte, by a file beside `path` and `os.replace()`,

### Call 28

Command:
    sed -n 12232,12262p plugins/factory/scripts/factory.py
Exit: 0
Output:
                if (same := shots_left_out(root, folder, task, role, paths, record)) and not (
                    record_ui_left_out(root, folder, rnd, role, same)
                ):
                    out = {"change": folder.name, "task": task, "role": role, "round": rnd}
                    return emit({**out, "left_out": {"role": role, "why": same}})
                base = _base(root)
                changed = _changed_paths(root, base) if base else []
                prompt += (
                    f" Screenshots: {', '.join(p.as_posix() for p in paths)}. "
                    f"Changed: {', '.join(changed) or 'nothing'}."
                )
            # Autopilot never runs `start`, so the first agent of a run records `closes:` (219), and
            # the change's own issue someone filed (585 R11): the last check that can refuse, so a
            # refused agent leaves no session and no landing step (228 R6).
            try:
                record_closes(root, folder)
                record_filed_issue(root, folder)
            except OSError as e:
                return emit(
                    {"refusals": [f"couldn't record the intent's closes: in the ledger: {e}"]}, 1

### Call 29

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -3
Exit: 1
Stages: 1
Output:
    E501 Line too long (102 > 100)
         --> plugins/factory/scripts/factory.py:16062:101
          |
    16060 |         return None
    16061 |     _reports(root)
    16062 |     paths, record = shots(root, folder, "base", cfg["ui"], "base", where=base_shots_dir(root, folder))
          |                                                                                                     ^^
    16063 |     if record["problem"] is None and record["taken"]:
    16064 |         with suppress(OSError):
          |

    Found 1 error.

### Call 30

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    558 files already formatted

### Call 31

Command:
    timeout 800 uv run --group dev pytest -q tests/test_factory_ui.py tests/test_factory_depth.py tests/test_feature_map.py 2>&1 | tail -2; uv run --quiet --script scripts/sdlc.py accept 651 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ................................................................         [100%]
    136 passed in 46.50s
      "timed_out": false,
      "base": "5b9a93ae23a70b4e49f5326e864eb0c403c057af",
      "problems": [],
      "warnings": []
    }

### Call 32

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 651 > /tmp/651-check-r2.log 2>&1; echo "exit: $?" >> /tmp/651-check-r2.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bftfz4o82. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e/tasks/bftf

### Call 33

Command:
    for i in $(seq 160); do grep -q "^exit:" /tmp/651-check-r2.log && break; sleep 5; done; tail -15 /tmp/651-check-r2.log
Exit: 75
Output:
    651-reviews-run-where-they-catch: the machine's slots stayed short for 301.8s, so the command didn't run

### Call 34

Command:
    cat /tmp/651-check-r2.log | tail -5
Exit: 75
Output:
    651-reviews-run-where-they-catch: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 35

Command:
    for i in $(seq 100); do grep -q "^exit:" /tmp/651-check-r2.log && break; sleep 6; done; tail -6 /tmp/651-check-r2.log
Exit: 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    exit: 0

### Call 36

Command:
    grep -E "passed|failed|error" /tmp/651-check-r2.log | tail -4
Exit: 0
Stages: 0 0
Output:
    8 passed, 724 deselected in 2.42s
    11056 passed, 94 skipped in 658.20s (0:10:58)
    ✔ Validation passed
    ✔ Validation passed

