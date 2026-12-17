# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 725d94db-ab70-461c-9ec4-7f276e22de49
Task: build

### Call 1

Command:
    ls .sdlc/work/409-record-appends-never-follow-a-link && cat .sdlc/work/409-record-appends-never-follow-a-link/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Constraints

    - The earlier bindings removed are the dead ones: no reader's match changes.
    - No record path or format changes.

    ## Open questions

    None.

    ## Approach

    In `_record_write()`'s append branch, refuse a path that is a symlink before opening it (raise
    `OSError`, which every caller already drops), and where `os.O_NOFOLLOW` exists open with it so a
    link swapped in between the check and the open is refused too; keep `newline="\n"`. Delete the
    first `SINCE_RE` (line ~2160) and the first `FENCE_RE` (line ~2209), leaving the later bindings in
    force. Add a test with a symlinked record path pointing outside the tree.
    ?? .sdlc/work/409-record-appends-never-follow-a-link/
    e8f1cac0 Retire 2026-12-15-12
    8495e1f7 Retire 2026-12-10-10
    05243c01 Close 404-docs-say-what-the-code-does

### Call 2

Command:
    F=plugins/factory/scripts/factory.py && grep -n "^SINCE_RE\|^FENCE_RE\|SINCE_RE\b\|FENCE_RE\b" $F | head -40 && grep -n "def _record_write" -A30 $F && grep -rn "_record_write" tests | head
Exit: 0
Output:
    5468-
    5469-def _note_ticket(where: Path, token: <redacted>, **fields: object) -> None:
    5470-    """Rewrite ticket `token` with `fields` over it, everything else as written: a step admitted
    5471-    by fit that falls back to its fixed weight rewrites its `weight` (366 R8)."""
    5472-    path = where / TICKET_NAME.format(token)
    5473-    try:
    5474-        data = json.loads(path.read_text(encoding="utf-8"))
    5475-        if isinstance(data, dict):
    5476-            _record_write(path, json.dumps({**data, **fields}))
    5477-    except (OSError, ValueError):
    tests/test_setup_lifecycle.py:120:def test_record_writes_the_manifest_shape(repo: Path, plugin: Path) -> None:
    tests/test_setup_lifecycle.py:993:def test_record_writes_the_review_as_answers_with_the_guide_s_hash(repo, plugin) -> None:
    tests/test_machine.py:1456:    monkeypatch.setattr(factory, "_record_write", _refusing(factory._record_write))
    tests/test_machine.py:1498:    """`_record_write()`, refusing the use record alone."""
    tests/test_machine.py:2995:    real = factory._record_write
    tests/test_machine.py:3004:    monkeypatch.setattr(factory, "_record_write", write)
    tests/test_factory_loop.py:372:def test_record_writes_a_stop_and_removes_it_once_clear(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1534:def test_record_writes_the_step_it_read(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1550:def test_record_writes_the_runs_depth(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1565:def test_record_writes_an_early_stops_reason(tmp_path, capsys) -> None:

### Call 3

Command:
    F=plugins/factory/scripts/factory.py && sed -n 2150,2215p $F && sed -n 3795,3815p $F && sed -n 3890,3905p $F && sed -n 7165,7180p $F && sed -n 10300,10312p $F && sed -n 1490,1510p tests/test_machine.py && grep -n "^import\|^from" tests/test_machine.py | head
Exit: 0
Output:
            if path.name == factory.MACHINE_USE.name:
                raise PermissionError(path)
            return real(path, text, append)

        return write


    def test_a_landing_build_is_its_own_step(tmp_path, capfd, monkeypatch) -> None:
        """360 R7: `gate --land --build` names its rows `build`, its wait's and its use's; the
        retrospective names `build` right after `gate`."""
    3:from it, through the gate queue, and is told its share of the machine in `SDLC_CPUS`."""
    5:from __future__ import annotations
    7:import importlib.util
    8:import json
    9:import os
    10:import re
    11:import shlex
    12:import subprocess
    13:import sys
    14:import threading

### Call 4

Command:
    grep -rn "SINCE_RE\|FENCE_RE" scripts plugins tests --include=*.py | grep -v "^plugins/factory/scripts/factory.py"
Exit: 0
Output:
    plugins/factory/scripts/holding.py:193:    for key, regex in (("since", factory.SINCE_RE), ("approves", factory.APPROVES_RE),
    plugins/factory/scripts/holding.py:319:        if factory.FENCE_RE.match(line):
    scripts/sdlc.py:225:FENCE_RE = re.compile(r"^\s*(```|~~~)")
    scripts/sdlc.py:1404:        if FENCE_RE.match(line):
    scripts/sdlc.py:1417:SH_FENCE_RE = re.compile(r"^\s*(```|~~~)\s*sh\s*$")
    scripts/sdlc.py:1441:        if FENCE_RE.match(line):
    scripts/sdlc.py:1443:                fence, sh = [], bool(SH_FENCE_RE.match(line))
    scripts/sdlc.py:1562:        if FENCE_RE.match(line):
    scripts/sdlc.py:1617:        if FENCE_RE.match(line):
    scripts/sdlc.py:1736:        if FENCE_RE.match(line):
    scripts/sdlc.py:5668:        if FENCE_RE.match(line):
    scripts/sdlc.py:5727:        if FENCE_RE.match(line):
    scripts/sdlc.py:7287:        if FENCE_RE.match(line):
    scripts/sdlc.py:7313:        if FENCE_RE.match(line):
    scripts/sdlc.py:7350:        if FENCE_RE.match(line):
    scripts/sdlc.py:8854:        if FENCE_RE.match(line):
    plugins/factory/scripts/parking.py:192:            "holder": factory.HOLDER_RE, "since": factory.SINCE_RE, "retry": factory.RETRY_RE,
    tests/test_board.py:1125:    for name in ("STEP_RE", "ROUND_RE", "LIMIT_RE", "REVIEWERS_RE", "SINCE_RE", "AFTER_RE",
    tests/test_modules.py:1345:    "ROUND_RE", "UPGRADED_FILE_RE", "LIMIT_RE", "REVIEWERS_RE", "SINCE_RE", "STUCK_RE",
    tests/test_defaults.py:73:        if sdlc.FENCE_RE.match(line):

### Call 5

Command:
    sed -n 14,60p tests/test_machine.py && sed -n 2985,3020p tests/test_machine.py && grep -n "portable\|symlink" tests/test_machine.py | head
Exit: 0
Output:
            ran.append(1)
            monkeypatch.setattr(factory.time, "monotonic", lambda: next(clock))
        monkeypatch.setattr(factory.time, "monotonic", real_clock)
        assert ran and tried and _history(root) == []
        [row] = _use_rows(record)
        assert row["cpu"] == 2.0 and row["step"] == "gate", row


    def _seed(root: Path, step: str, level: str, cores: float, n: int = 6) -> None:
        """Give `(step, level)` `n` runs of `cores` each in the machine's history."""
    189:@pytest.mark.portable
    206:@pytest.mark.portable
    218:@pytest.mark.portable
    237:@pytest.mark.portable
    262:@pytest.mark.portable
    276:@pytest.mark.portable
    287:@pytest.mark.portable
    299:@pytest.mark.portable
    316:@pytest.mark.portable
    333:@pytest.mark.portable

### Call 6

Command:
    uv run --group dev pytest tests/test_machine.py::test_a_record_append_never_follows_a_symlink -q 2>&1 | tail -8
Exit: 0
Output:
    >       with pytest.raises(OSError):
                 ^^^^^^^^^^^^^^^^^^^^^^
    E       Failed: DID NOT RAISE OSError

    tests/test_machine.py:3031: Failed
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_record_append_never_follows_a_symlink - ...
    1 failed in 1.43s

### Call 7

Command:
    F=plugins/factory/scripts/factory.py && grep -n "^import os\|O_BINARY" $F | head -3; sed -n 2156,2161p $F; sed -n 2208,2211p $F
Exit: 0
Output:
    115:import os
    HELD_RE = re.compile(r"^HELD: (.+?)\s*$")
    # An approving hold (303): what its yes approves, the digest of the run it approved
    # (`run_digest()`), and when `hold --release` spent it. `factory_records.py` copies the first and
    # the last, pinned.
    SINCE_RE = re.compile(r"^SINCE: (\S+)\s*$")
    APPROVES_RE = re.compile(r"^APPROVES: (build|spec)\s*$")
    HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
    FENCE_RE = re.compile(r"^\s*(```|~~~)")
    DEF_RE = re.compile(
        r"^(\s*)(?:export\s+(?:default\s+)?)?(?:async\s+)?(?:def|class|function)\s+([A-Za-z_$][\w$]*)"

### Call 8

Command:
    uv run --group dev pytest tests/test_machine.py::test_a_record_append_never_follows_a_symlink tests/test_machine.py::test_a_history_that_cannot_be_written_never_stops_a_step -q
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.26s

### Call 9

Command:
    test "$(grep -c '^SINCE_RE = ' plugins/factory/scripts/factory.py)" = 1 && test "$(grep -c '^FENCE_RE = ' plugins/factory/scripts/factory.py)" = 1 && grep -qF 'SINCE_RE = re.compile(r"^SINCE: (\d{4}-' plugins/factory/scripts/factory.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 409
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/409-record-appends-never-follow-a-link/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it run

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

