# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 79187df3-1507-443d-b907-fa0bcc176b91
Task: build

### Call 1

Command:
    ls .sdlc/work/324-test-gaps-gate-popen && cat .sdlc/work/324-test-gaps-gate-popen/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      record the script didn't write is never added to)

    ## Constraints

    - No script changes, unless a scan newly finds a real breach; then the fix is the smallest one,
      named in the notes.
    - The `Popen` scan test is `portable` if the existing scan tests are.

    ## Approach

    Add a test beside `test_an_unvouched_pass_is_not_passed` that writes a landing gate record by hand,
    with no ledger line, then runs `gate <NNN> --land` and asserts the refusal names the record, no
    check runs, and the file is unchanged. In `tests/test_windows.py`, widen the two scans' call
    matcher from `subprocess.run(` to `subprocess.run(` and `subprocess.Popen(`, and add one test per
    scan that feeds it a `Popen` call breaking its rule (no `encoding=` on a text-mode call; `shell=True`)
    and asserts it is caught.
    ?? .sdlc/work/324-test-gaps-gate-popen/
    ae1d52d6 Close 313-host-skill-cases
    c97a9847 A host declares its own skills' cases, and ship and the landing run them
    9557a43a Close 310-gate-faster

### Call 2

Command:
    cat tests/test_windows.py && grep -n "Popen" -r scripts plugins/factory/scripts | head; grep -n "_unvouched_refusal" plugins/factory/scripts/*.py
Exit: 0
Output:
        factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
        assert _function(factory, "_utf8_streams") == _function(SDLC_PY, "_utf8_streams")


    def test_paths_shown_are_posix(tmp_path: Path) -> None:
        """R9: a repo path is what git prints, forward slashes, whatever the platform's separator."""
        root = tmp_path / "r"
        assert sdlc._shown(root / "scripts" / "ci.sh", root) == "scripts/ci.sh"
    plugins/factory/scripts/landing.py:3334:            proc = subprocess.Popen(
    plugins/factory/scripts/factory.py:9986:def _stop(proc: subprocess.Popen) -> None:
    plugins/factory/scripts/factory.py:10086:def _up(proc: subprocess.Popen, host: str, port: int, timeout: float) -> tuple[str | None, bool]:
    plugins/factory/scripts/factory.py:10111:) -> tuple[subprocess.Popen | None, int | None]:
    plugins/factory/scripts/factory.py:10142:            proc = subprocess.Popen(
    plugins/factory/scripts/factory.py:4766:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    plugins/factory/scripts/factory.py:5763:        if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:5773:        if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:5810:    if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:8517:    if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/factory.py:8549:    if why := _unvouched_refusal(root, folder, path):
    plugins/factory/scripts/landing.py:1427:        why = factory._unvouched_refusal(root, folder, path)

### Call 3

Command:
    sed -n 4760,4790p plugins/factory/scripts/factory.py && sed -n 5740,5850p plugins/factory/scripts/factory.py && grep -rn "Popen" scripts .sdlc/*.py | head; sed -n 3330,3345p plugins/factory/scripts/landing.py; sed -n 10140,10152p plugins/factory/scripts/factory.py
Exit: 0
Output:
            for argv, proc, out_f, err_f in started:
                code = proc.wait()
                texts = []
                for f in (out_f, err_f):
                    f.seek(0)
                    texts.append(f.read().decode("utf-8", "replace"))
                try:
                continue
            try:
                proc = subprocess.Popen(
                    _sh(record["serve"]), cwd=root, stdin=subprocess.DEVNULL, stdout=sink,
                    stderr=subprocess.STDOUT, env=child_env(), **group,
                )  # fmt: skip
            except OSError as e:
                record["problem"] = f"the dev server couldn't be started: {e}"
                return None, port
            why, lost = _up(proc, host, port, ui["timeout"])
            if why is None:
                return proc, port
            _stop(proc)

### Call 4

Command:
    grep -n "test_an_unvouched_pass_is_not_passed" -A40 tests/test_land.py; grep -rn "isn't a record the script wrote" tests | head; grep -rn '"--land"' tests/*.py | head -20
Exit: 0
Output:
    2258-    assert "passed on the build" not in factory.landing.land_shown([{"change": "x", **parts}])
    2259-    asked = factory.landing.land_question([{"change": folder.name, **parts}], "main")
    2260-    assert "its acceptance checks run as shown, and again as stacked" in asked
    2261-    assert "accept" in factory.landing._land_readiness(tree, folder, "person")["before"]
    2262-
    2263-
    2264-def _ledger_rows(tree: Path) -> list[dict]:
    tests/test_train.py:2264:    assert f"build/land-1.{record}.md isn't a record the script wrote" in said, out
    tests/test_evidence_record.py:441:    assert len(found) == 1 and "runs/unrecorded isn't a record the script wrote" in found[0], found
    tests/test_evidence_record.py:465:    assert len(found) == 1 and "isn't a record the script wrote" in found[0], found
    tests/test_factory_edits.py:137:    assert any("isn't a record the script wrote" in p for p in out["problems"]), out
    tests/test_records_ledger.py:152:        and "build/round-1.gate.md isn't a record the script wrote" in (out["refusals"][0])
    tests/test_records_ledger.py:178:        and "build/round-1.gate.md isn't a record the script wrote" in (out["refusals"][0])
    tests/test_land.py:362:        assert any(f"{record} isn't a record the script wrote" in p for p in out["problems"]), out
    tests/test_land.py:2069:    assert code == 1 and "isn't a record the script wrote" in out["refusals"][0], out
    tests/test_land.py:2291:        code == 1 and "build/land-accept.md isn't a record the script wrote" in (out["refusals"][0])
    tests/test_land.py:2314:        code == 1 and "build/land-accept.md isn't a record the script wrote" in (out["refusals"][0])
    tests/test_train.py:2456:    assert not met(said(["gate", "--land"])) and not met(said(["accept", "002-bb"]))
    tests/test_train.py:2457:    problem = said(["gate", "--land"], said="", out={"problem": LOCKED})
    tests/test_train.py:3740:    assert code == 1 and "--land" in out["refusals"][0], out

### Call 5

Command:
    sed -n 2225,2270p tests/test_train.py; sed -n 120,185p tests/test_records_ledger.py
Exit: 0
Output:
        root = _change(tmp_path)
        _gate_config(root, "echo ok")
        _build_report(root, 1)
        folder = root / ".sdlc" / "work" / NAME
        record = folder / "build" / "round-1.gate.md"
        assert _gate(root, capsys)[0] == 0
        rows = _rows(root)
        forged = tmp_path / "forged.md"
        forged.write_text(FORGED.format(build="abc"), encoding="utf-8", newline="\n")
        _gate_config(root, f"cp {forged} {record}")
        code, out = _gate(root, capsys)
        assert (
            code == 1
            and "build/round-1.gate.md isn't a record the script wrote" in (out["refusals"][0])
        ), out
        assert record.read_text(encoding="utf-8") == FORGED.format(build="abc"), "never appended to"
        assert _rows(root) == rows, "nothing vouched"


    # ---------------------------------------------------------------- R9: across worktrees

### Call 6

Command:
    grep -n "land=True\|cmd_gate" tests/test_land.py | head -20; sed -n 2040,2075p tests/test_land.py; grep -n "^def cmd_gate\|^def gate" -A6 plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    4458:def gate_path(folder: Path, n: int) -> Path:
    4459-    return folder / "build" / f"round-{n}.gate.md"
    4460-
    4461-
    4462-def build_hash(folder: Path, n: int) -> str:
    4463-    """Round `n`'s build as the gate judges it: its report and its snapshot together. A fix adds
    4464-    to the report and is snapshotted again, so it is always a new build, gated again."""
    --
    4857:def gate_reasons(root: Path, folder: Path) -> dict | None:
    4858-    """The current decision's `gate` reasons, each `{"text", "cleared"}`, and the hand gate's
    4859-    `record` path: one green hand gate clears them all, and a later edit makes it stale. None
    4860-    without a `gate` reason."""
    4861-    texts = [r["text"] for r in escalation_reasons(folder) if r["kind"] == "gate"]
    4862-    if not texts:
    4863-        return None
    --
    5183:def gate_dependents(root: Path, change: str) -> int:
    5184-    """How many open changes wait on `change` (309 R6): each change worktree's own, not `stage:
    5185-    dropped` and not `change` itself, whose `depends_on:` or `runs/held.md` names it, matched by
    5186-    `names_change()`, each counted once. A tree whose `intent.md` won't read (not UTF-8, or gone

### Call 7

Command:
    sed -n 300,390p tests/test_land.py
Exit: 0
Output:
        root = _repo(tmp_path)
        busy = 'echo "SDLC-BUSY-RESOURCE: staging db"; echo "SDLC-BUSY-HOLDER: 219-other"; exit 75'
        _config(root, f"[commands]\ncheck = {json.dumps(busy)}\n")
        (root / ".sdlc" / "factory.toml").write_text("[park]\nexit = 75\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "park")
        tree = _ready(root, "held", "held's one")
        (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
        _git(root, "add", "elsewhere.txt")
        _git(root, "commit", "-q", "-m", "main moves on")
        out = _stack(root, tree, capsys)
        assert (out["state"], out["round"]) == ("stacked", 1), out
        code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
        assert code == 1 and out["verdict"] == "BUSY", out
        assert "staging db held by 219-other until unknown" in out["problem"], out
        folder = _folder(tree)
        assert not factory.land_gate_path(folder, 1).exists()
        assert not (folder / factory.PARKED).exists()
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "gate", out

### Call 8

Command:
    grep -n "^def _forge\|^def _config\|^def _stack" -A12 tests/test_land.py
Exit: 0
Output:
    2328-
    2329-
    2330-@needs_uv
    2331-@pytest.mark.parametrize("record", ["accept", "round gate"])
    2332-def test_land_refuses_a_hand_written_record(tmp_path, capsys, record) -> None:
    2333-    """199 R3: a well-formed green `build/land-accept.md` with the right `Build:`, or a green
    --
    3147:def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    3148-    """The change landed and stacked on the base through a train of one, as the skill does it:
    3149-    `land --by` (committed), then the stack the reading names. Returns the stack's output, state
    3150-    `stacked` with its round when the base moved, else the reading, `next: close`."""
    3151-    num = tree.name.split("-")[0]
    3152-    code, out = _run(capsys, factory.landing.cmd_land, tree, num, by)
    3153-    assert (code, out["state"]) == (0, "committed"), out
    3154-    _train(root, capsys, [tree], by)
    3155-    code, reading = _run(capsys, factory.landing.cmd_train, root)
    3156-    if reading["next"] != "stack":
    3157-        return reading
    3158-    code, out = _run(capsys, factory.landing.cmd_resolve, tree, num, False, onto=reading["onto"])
    3159-    assert code == 0, out

### Call 9

Command:
    grep -n "^import json\|^from\|^import" tests/test_land.py | head
Exit: 0
Output:
    9:from __future__ import annotations
    11:import contextlib
    12:import importlib.util
    13:import io
    14:import json
    15:import re
    16:import shutil
    17:import subprocess
    18:import sys
    19:from pathlib import Path

### Call 10

Command:
    uv run --group dev pytest tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write -q 2>&1 | tail -8
Exit: 0
Output:
    E       assert not True
    E        +  where True = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-3957/test_gate_land_refuses_a_landi0/ran').exists

    tests/test_land.py:2258: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write
    1 failed in 74.05s (0:01:14)

### Call 11

Command:
    git diff --stat plugins/ && uv run --group dev pytest tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write -q 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 4.52s

### Call 12

Command:
    uv run --group dev pytest tests/test_windows.py::test_a_popen_breaking_a_rule_is_caught -q 2>&1 | tail -5
Exit: 0
Output:
    tests/test_windows.py:267: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_a_popen_breaking_a_rule_is_caught - assert...
    1 failed in 0.08s

### Call 13

Command:
    uv run --group dev pytest tests/test_windows.py -q 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 92%]
    ............                                                             [100%]
    156 passed in 29.06s

### Call 14

Command:
    uv run --group dev ruff check tests/test_windows.py tests/test_land.py && uv run --group dev ruff format --check tests/test_windows.py tests/test_land.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (101 > 100)
       --> tests/test_windows.py:259:101
        |
    257 | def test_a_popen_breaking_a_rule_is_caught() -> None:
    258 |     """Seed 2026-12-08-21: the encoding and `shell=` scans read `subprocess.Popen` as they read
    259 |     `subprocess.run`, so a new `Popen` in text mode with no encoding, or with `shell=True`, fails."""
        |                                                                                                     ^
    260 |     source = (
    261 |         "subprocess.Popen(argv, text=True)\n"
        |

    Found 1 error.

### Call 15

Command:
    uv run --group dev pytest -q tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write tests/test_windows.py::test_a_popen_breaking_a_rule_is_caught tests/test_windows.py::test_every_text_subprocess_names_its_encoding tests/test_windows.py::test_no_shell_true_anywhere tests/test_windows.py::test_every_portable_test_names_its_encoding
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 60%]
    ................................................                         [100%]
    120 passed in 9.78s

### Call 16

Command:
    git diff --quiet -- plugins scripts && git status --short
Exit: 0
Output:
     M tests/test_land.py
     M tests/test_windows.py
    ?? .sdlc/work/324-test-gaps-gate-popen/

### Call 17

Command:
    uv run --group dev ruff check tests/test_windows.py tests/test_land.py && uv run --group dev ruff format --check tests/test_windows.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 18

Command:
    uv run --group dev pytest -q tests/test_land.py::test_gate_land_refuses_a_landing_record_it_didnt_write tests/test_windows.py::test_a_popen_breaking_a_rule_is_caught tests/test_windows.py::test_every_text_subprocess_names_its_encoding tests/test_windows.py::test_no_shell_true_anywhere tests/test_windows.py::test_every_portable_test_names_its_encoding
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 60%]
    ................................................                         [100%]
    120 passed in 11.79s

