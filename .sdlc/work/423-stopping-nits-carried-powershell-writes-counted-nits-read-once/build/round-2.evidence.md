# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f0a1e6ea-d993-4180-85a3-1fe716e5dd74
Task: rework

### Call 1

Command:
    sed -n 636,652p scripts/metrics.py; grep -rn "_shell(" scripts plugins --include=*.py | grep -v "def _shell\|_agent_shell"; sed -n 2178,2188p docs/REFERENCE.md
Exit: 0
Output:
                writes, bg, test = _shell(str(inp.get("command") or ""), check)
                if writes:
                    count["shell_edits"] += 1
                    state["dirty"] = True
                if bg:
                    count["bg"] += 1
                    state["bg"].add(str(block.get("id")))
    scripts/metrics.py:69:by a named shape (`_shell()`), `bg=` those that went to the background (a result's
    scripts/metrics.py:646:            writes, bg, test = _shell(str(inp.get("command") or ""), check)
    without `tools=` or `words=` is read as unrecorded, never as none.

    Each agent role's `Sdlc-Role` line also says how that role worked, counted in the same pass over its
    transcripts: `model=`, the model `runs/costs.jsonl` records for a factory agent's sessions (several
    joined with `,`, left off when none is recorded), then `edits=` (Edit and Write tool calls),
    `shell_edits=` (shell commands that write a file: a redirect outside `/dev/` or a temp dir, `tee`,
    `sed -i`, `perl -i`, `patch`, `git apply`, or an inline Python script that writes), `bg=` (commands
    that went to the background), `tool_errors=`, `test_runs=` (runs of `[commands] check`, `sdlc.py
    gate`, or a common test runner) and `broke=` (a test run that couldn't parse or import the code,
    right after an edit). Each is a lower bound: a shape not named isn't counted. One `Sdlc-Calls:
    <role> <name>=<n> …` line a role names every tool it called, as `Sdlc-Tool` names them. Numbers and

### Call 2

Command:
    cat > /tmp/423_r2t.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_metrics.py")
    t = p.read_text(encoding="utf-8")
    old = '''        ("Add-Content notes.txt 'more'", True),
            ("ac notes.txt 'more'", True),
            ("New-Item -ItemType File -Path notes.txt", True),
            ("New-Item notes.txt -Value 'x'", True),
            ("ni notes.txt", True),
    '''
    new = '''        ("Add-Content notes.txt 'more'", True),
            ("New-Item -ItemType File -Path notes.txt", True),
            ("New-Item notes.txt -Value 'x'", True),
            # A `Bash` call's `ac` is the accounting command, its `ni` @antfu/ni's: neither writes.
            ("ac -p", False),
            ("ac -d", False),
            ("ni --version", False),
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    anchor = '''@pytest.mark.parametrize(
        "command, check, test",'''
    add = '''@pytest.mark.parametrize(
        "command, writes",
        [
            ("ac notes.txt 'more'", True),
            ("ni notes.txt", True),
            ("NI notes.txt", True),
            ("ni -ItemType Directory build", False),
            ("Get-Content lib.py", False),
        ],
    )
    def test_a_powershell_alias_writes_only_in_powershell(command: str, writes: bool) -> None:
        """423: `ac` and `ni` are `Add-Content` and `New-Item` only in a `PowerShell` call."""
        assert metrics._shell(command, None, "PowerShell")[0] is writes
        assert metrics._shell(command, None, "Bash")[0] is False


    '''
    assert t.count(anchor) == 1, t.count(anchor)
    t = t.replace(anchor, add + anchor)
    p.write_text(t, encoding="utf-8", newline="\\n".encode().decode("unicode_escape"))
    EOF
    uv run python /tmp/423_r2t.py && uv run --group dev pytest -q tests/test_metrics.py -k "shell_edit_is_known or powershell_alias" 2>&1 | tail -12
Exit: 0
Output:
    tests/test_metrics.py:1658: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[ac -p-False]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[ac -d-False]
    FAILED tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command[ni --version-False]
    FAILED tests/test_metrics.py::test_a_powershell_alias_writes_only_in_powershell[ac notes.txt 'more'-True]
    FAILED tests/test_metrics.py::test_a_powershell_alias_writes_only_in_powershell[ni notes.txt-True]
    FAILED tests/test_metrics.py::test_a_powershell_alias_writes_only_in_powershell[NI notes.txt-True]
    FAILED tests/test_metrics.py::test_a_powershell_alias_writes_only_in_powershell[ni -ItemType Directory build-False]
    FAILED tests/test_metrics.py::test_a_powershell_alias_writes_only_in_powershell[Get-Content lib.py-False]
    8 failed, 30 passed, 214 deselected in 0.58s

### Call 3

Command:
    cat > /tmp/423_r2m.py <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py")
    t = p.read_text(encoding="utf-8")
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('''# PowerShell's own cmdlets that write a file, and their aliases where no program shares them
    # (`sc` is `sc.exe` in PowerShell 7, so never read as `Set-Content`), matched case-insensitively.
    PS_WRITES = ("set-content", "out-file", "add-content", "ac", "new-item", "ni")''',
    '''# PowerShell's own cmdlets that write a file, matched case-insensitively in any shell call, since
    # no other program has their names; and their aliases, read only in a `PowerShell` call, since a
    # `Bash` call's `ac` is the accounting command and its `ni` @antfu/ni's. `sc` is never one:
    # PowerShell 7 runs `sc.exe` for it.
    PS_WRITES = ("set-content", "out-file", "add-content", "new-item")
    PS_WRITE_ALIASES = ("ac", "ni")''')
    sub('''def _shell(command: str, check: str | None) -> tuple[bool, bool, bool]:''',
    '''def _shell(command: str, check: str | None, tool: str = "Bash") -> tuple[bool, bool, bool]:''')
    sub('''    inline interpreter script that writes, or a PowerShell cmdlet in `PS_WRITES`, `New-Item` but
        of a directory), whether''',
    '''    inline interpreter script that writes, or a PowerShell cmdlet in `PS_WRITES`, or in `tool`
        `PowerShell` one of `PS_WRITE_ALIASES`, `New-Item` but of a directory), whether''')
    sub('''            elif program.lower() in PS_WRITES:''',
    '''            elif program.lower() in PS_WRITES or (
                    tool == "PowerShell" and program.lower() in PS_WRITE_ALIASES
                ):''')
    sub('''            writes, bg, test = _shell(str(inp.get("command") or ""), check)''',
    '''            writes, bg, test = _shell(str(inp.get("command") or ""), check, name)''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run python /tmp/423_r2m.py && uv run --group dev ruff format scripts/metrics.py tests/test_metrics.py && sed -n 858,870p scripts/metrics.py
Exit: 0
Output:
    2 files left unchanged
            words = words[at:]
        if words and INTERPRETERS.match(Path(words[0]).name) and words[1:2] == ["-m"]:
            words = words[2:]
        return [Path(words[0]).name, *words[1:]] if words else []


    def _shell(command: str, check: str | None, tool: str = "Bash") -> tuple[bool, bool, bool]:
        """What a shell command did (`Bash` or `PowerShell`), by its shape alone: whether it wrote a
        file (a redirect outside `SCRATCH`, `tee`, `sed -i`, `perl -i`, `patch`, `git apply`, an
        inline interpreter script that writes, or a PowerShell cmdlet in `PS_WRITES`, or in `tool`
        `PowerShell` one of `PS_WRITE_ALIASES`, `New-Item` but of a directory), whether it went to the background (a lone `&`), and whether it ran tests (the
        host's check, the hand gate, the factory's `check`, or `TEST_RUNNERS`). Each is a lower bound:
        a shape not named is missed."""

### Call 4

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "shell_edit_is_known or powershell_alias"
Exit: 0
Output:
    ......................................                                   [100%]
    38 passed, 214 deselected in 0.13s

### Call 5

Command:
    sed -n 1820,1860p tests/test_metrics.py
Exit: 0
Output:
    def test_a_powershell_call_is_counted_as_a_bash_one(tmp_path: Path) -> None:
        """330 R6: a `PowerShell` call is named `PowerShell:<program>[:<subcommand>]`, its writes,
        background runs and test runs counted by `_shell()` as a `Bash` call's, and its run of the
        host's check is a `check` event, as `stream-powershell-calls.jsonl`'s calls are shaped."""
        factory_check = "uv run --quiet --script /x/plugins/factory/scripts/factory.py check 012"
        builder = [
            user(0, "Build it."),
            asst(1, "m1", [tool("PowerShell", "p1", command="git push -q origin main")]),
            result(2, "p1"),
            asst(3, "m2", [tool("PowerShell", "p2", command="./check.sh")]),
            said(4, "p2", "Exit code 1\n1 failed", error=True),
            asst(5, "m3", [tool("PowerShell", "p3", command="echo x > a.py")]),
            result(6, "p3"),
            asst(7, "m4", [tool("PowerShell", "p4", command=factory_check)]),
            result(8, "p4"),
            asst(9, "m5", [tool("Bash", "b1", command="git status --short")]),
            result(10, "b1"),
        ]
        events = _role_events(tmp_path, {"sess-b": builder}, {"sess-b": "builder"},
                              check="./check.sh")  # fmt: skip

### Call 6

Command:
    sed -n 1860,1880p tests/test_metrics.py
Exit: 0
Output:
        lines = metrics.trailers(_summary(events, way="factory"))
        assert "Sdlc-Calls: builder Bash:git:status=1 PowerShell:check.sh=1 PowerShell:echo=1 " \
               "PowerShell:factory.py:check=1 PowerShell:git:push=1" in lines, lines  # fmt: skip
        line = _role_line(events)
        assert (line["test_runs"], line["shell_edits"], line["tool_errors"]) == (2, 1, 1), line
        events = _events(tmp_path / "ship", [
            cmd(0, "sdlc:ship"),
            asst(1, "m1", [tool("PowerShell", "g1", command="./check.sh")]),
            result(2, "g1", error=True),
            asst(3, "m2", [tool("PowerShell", "g2", command=factory_check)]),
            result(4, "g2"),
        ], check="./check.sh")  # fmt: skip
        ship = _summary(events)["stages"]["ship"]
        assert (ship["checks"], ship["checks_failed"]) == (2, 1)


    @pytest.mark.parametrize(
        "models, want",
        [
            ({"sess-b": "model-a"}, "model-a"),

### Call 7

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_an_alias_counts_as_a_write_only_from_the_powershell_tool
Exit: 75
Output:
    423-stopping-nits-carried-powershell-writes-counted-nits-read-once: the machine's slots stayed short for 301.7s, so the command didn't run

### Call 8

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_an_alias_counts_as_a_write_only_from_the_powershell_tool
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.20s

### Call 9

Command:
    grep -rn "inline Python script\|shell_edits=\` (shell" tests/ | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    uv run --group dev pytest -q -n 4 tests/test_metrics.py tests/test_guard.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 19%]
    ........................................................................ [ 39%]
    ........................................................................ [ 58%]
    ........................................................................ [ 78%]
    ........................................................................ [ 98%]
    .......                                                                  [100%]
    367 passed in 1.81s

### Call 11

Command:
    uv run --group dev ruff check scripts/metrics.py tests/test_metrics.py && uv run --group dev ruff format --check scripts/metrics.py tests/test_metrics.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 12

Command:
    sed -n 8,20p .sdlc/work/423-*/plan.md
Exit: 0
Output:
    - `plugins/factory/agents/approver.md`, `plugins/factory/agents/arbiter.md`: one shared sentence,
      that a nit predicting a stopped run is never minor and is carried to `notes.md`, at least as a
      seed. The approver's READY rule (`what is left is minor and written down in notes.md`) and its
      `- UNDONE:` dispositions read it; the arbiter's drop list (style or taste) gains the exception.
    - `scripts/metrics.py`: `_shell()` gains `PS_WRITES`, PowerShell's file-writing cmdlets and their
      unambiguous aliases (`Set-Content`, `Out-File`, `Add-Content`/`ac`, `New-Item`/`ni` of a
      file, never `-ItemType Directory`; never `sc`, which is `sc.exe` in PowerShell 7), matched case-insensitively as the segment's program, through
      the same `_segments()`/`_program()` walk the Bash shapes use. Its docstring and the module's no
      longer call those cmdlets missed.
    - `plugins/factory/scripts/factory.py`: a reader kept for one call, `_nits_reader(main)`, read at
      its first call only; `_seed_nits()`, `_group_closed()` and `beyond_refusals()` take it as an
      optional `read=`, and `cmd_open_seed()` gives both checks the same one. Other callers keep their
      own reading (no change in what they read).

