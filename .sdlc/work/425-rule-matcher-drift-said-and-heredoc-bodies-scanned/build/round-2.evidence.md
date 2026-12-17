# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2faf4aca-0821-4dd1-af8b-45c64b0b74d5
Task: rework

### Call 1

Command:
    grep -n "_shell_heredoc" -A22 scripts/guard.py | sed -n 1,30p; sed -n 560,575p docs/REFERENCE.md
Exit: 0
Output:
    406-    that won't parse whole (an apostrophe in prose) is read line by line, as the shell reads its
    407-    script, its backslash-newlines joined first, each line scanned as commands and one that still
    408-    won't parse matched on its text (`subcommands()`). So a run in it is found whatever wraps it
    409-    (`sudo`, `env`, a path), and the rest of the call is still scanned, never left to `RUN_RE`."""
    - **What is guarded:** each `sdlc.py` subcommand some skill's `allowed-tools` grants that isn't
      read-only (`new`, `sync`, `ship`, `close`, `drop`, `base`, `release` and the rest), read from
      the skills themselves. The read-only subcommands, and those no skill runs as its step
      (`upgrade`, `accept`, `gate`, `run-cases`, `hosts`), are left to your rules and the session's
      mode, as before.
    - **Where a step is matched:** where the call would run it: as the command, in a chain, a
      subshell, `$(…)` or backticks, or in a heredoc or string fed to a shell (`bash <<EOF`,
      `sh -c "…"`, `eval "…"`). Text the call only writes is not a run: a quoted heredoc (an issue
      body written with `cat > body.md <<'EOF'`), a quoted argument (`git commit -m "…"`), a
      comment. A line the guard can't parse is refused only where it runs a step in the plain form.
      A PowerShell call is matched on its text, so a mention there is refused too.
    - **Inside its skill**, it prints nothing: when the newest slash command you typed (or sent as
      text, ` /sdlc:intent`) is a skill that grants every guarded step in the call, the skill's own
      rules decide, with no prompt beyond its WAIT. Your plain replies after it keep it the skill's;
      any other slash command you type ends it.
    - **Outside it**, it denies the call, in every permission mode, `auto` included, naming the skill

### Call 2

Command:
    python3 - <<'PY'
    from pathlib import Path
    p = Path("scripts/guard.py")
    s = p.read_text()
    start = s.index("def _shell_heredoc(")
    end = s.index("def _judge(")
    new = '''def _shell_heredoc(body: str, depth: int, found: list[str]) -> None:
        """A quoted heredoc's body fed to a shell (425): scanned whole, as any text a shell runs. One
        that won't parse whole (an apostrophe in prose) is read as the shell reads its script: lines
        gathered until what is gathered parses (a quote, a `$(` or a backslash-newline spanning
        lines, a comment ending in a backslash ending at its line, all `_scan()`'s reading), each
        such chunk scanned as commands, and an unterminated tail, or one past `CHUNK_LINES`, matched
        on its text (`subcommands()`). So a run in it is found whatever wraps it (`sudo`, `env`, a
        path), and the rest of the call is still scanned. `RUN_RE`'s matches in the body are added
        too, so the fallback never loses a run the whole call's `RUN_RE` reading found."""
        got: list[str] = []
        try:
            _scan(body, 0, depth + 1, got)
        except _Unparsed:
            got = []
            lines = body.split("\\n")
            chunk: list[str] = []
            for k, line in enumerate(lines):
                chunk.append(line)
                if len(chunk) > CHUNK_LINES:
                    got.extend(subcommands("\\n".join([*chunk, *lines[k + 1 :]])))
                    chunk = []
                    break
                if _continued(line) and k + 1 < len(lines):
                    continue
                steps: list[str] = []
                try:
                    _scan("\\n".join(chunk), 0, depth + 1, steps)
                except _Unparsed:
                    continue
                got.extend(steps)
                chunk = []
            if chunk:
                got.extend(subcommands("\\n".join(chunk)))
            got.extend(RUN_RE.findall(body))
        found.extend(got)


    def _continued(line: str) -> bool:
        """Whether `line` ends in a backslash that escapes its newline: an odd run of them. One that
        ends a comment doesn't, which `_scan()` reads once the next line is gathered."""
        return (len(line) - len(line.rstrip("\\\\"))) % 2 == 1


    '''
    s = s[:start] + new + s[end:]
    s = s.replace('''# How many nested texts the scanner follows; past it the innermost text is matched as text.
    DEPTH = 8
    ''', '''# How many nested texts the scanner follows; past it the innermost text is matched as text.
    DEPTH = 8
    # How many lines of a quoted shell heredoc's body are gathered into one chunk before the rest is
    # matched as text (`_shell_heredoc()`), so a long body with an unmatched quote stays cheap.
    CHUNK_LINES = 200
    ''')
    s = s.replace('''shell whose body won't parse whole (an apostrophe in prose) is read line by line, as the shell
    reads its script, a line that still won't parse matched on its text (`_shell_heredoc()`). Any''',
    '''shell whose body won't parse whole (an apostrophe in prose) is read line by line, as the shell
    reads its script, an unterminated tail matched on its text (`_shell_heredoc()`). Any''')
    p.write_text(s)
    PY
    grep -n "CHUNK_LINES\|unterminated tail" scripts/guard.py
Exit: 0
Output:
    38:reads its script, an unterminated tail matched on its text (`_shell_heredoc()`). Any
    93:CHUNK_LINES = 200
    412:    such chunk scanned as commands, and an unterminated tail, or one past `CHUNK_LINES`, matched
    425:            if len(chunk) > CHUNK_LINES:

### Call 3

Command:
    grep -n 'id="on-the-unparsed-line"' -A8 tests/test_guard.py
Exit: 0
Output:
    451:        pytest.param(f"bash <<'EOF'\nsudo {RUN} --why it's\nEOF", id="on-the-unparsed-line"),
    452-    ],
    453-)
    454-def test_a_quoted_shell_heredoc_is_read_line_by_line(tmp_path: Path, capsys, command) -> None:
    455-    """425: a quoted heredoc fed to a shell whose body won't parse whole is read line by line, so
    456-    a run in it is refused whatever wraps it, an unparsed line matched on its text."""
    457-    assert guard.run_steps(command) == ["new"], command
    458-    got = _decide(capsys, _call(tmp_path, command, [cmd(0, "sdlc:status")]))
    459-    assert got and got["permissionDecision"] == "deny", command

### Call 4

Command:
    python3 - <<'PY'
    from pathlib import Path
    p = Path("tests/test_guard.py")
    s = p.read_text()
    a = '''        pytest.param(f"bash <<'EOF'\\nsudo {RUN} --why it's\\nEOF", id="on-the-unparsed-line"),
        ],
    )'''
    b = '''        pytest.param(f"bash <<'EOF'\\nsudo {RUN} --why it's\\nEOF", id="on-the-unparsed-line"),
            # A backslash ending a comment continues nothing: the next line is a command (round 1).
            pytest.param(f"bash <<'EOF'\\n{PROSE}\\n# clean up \\\\\\n{RUN}\\nEOF", id="comment-backslash"),
            pytest.param(f"bash <<'EOF'\\n{PROSE}\\ncd /tmp  # then \\\\\\n{RUN}\\nEOF",
                         id="trailing-comment-backslash"),  # fmt: skip
            # A quoted string spanning lines, with a run between two of them, as bash reads it.
            pytest.param(f"bash <<'EOF'\\necho 'a\\nb'; {RUN}; echo 'c\\nd'\\n{PROSE}\\nEOF",
                         id="quotes-spanning-lines"),  # fmt: skip
        ],
    )'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    a2 = '''    assert guard.run_steps(command) == ["new"], command
        got = _decide(capsys, _call(tmp_path, command, [cmd(0, "sdlc:status")]))'''
    assert s.count(a2) == 1
    s = s.replace(a2, '''    assert set(guard.run_steps(command)) == {"new"}, command
        got = _decide(capsys, _call(tmp_path, command, [cmd(0, "sdlc:status")]))''')
    s = s.replace('''    """425: a quoted heredoc fed to a shell whose body won't parse whole is read line by line, so
        a run in it is refused whatever wraps it, an unparsed line matched on its text."""''',
    '''    """425: a quoted heredoc fed to a shell whose body won't parse whole is read as bash reads it,
        lines gathered until they parse, so a run in it is refused whatever wraps it, an unterminated
        tail matched on its text, a comment's backslash continuing nothing, a quote spanning lines
        read as one string."""''')
    p.write_text(s)
    PY
    uv run --group dev pytest -q tests/test_guard.py
Exit: 1
Output:
            """425: a quoted heredoc fed to a shell whose body won't parse whole is read as bash reads it,
            lines gathered until they parse, so a run in it is refused whatever wraps it, an unterminated
            tail matched on its text, a comment's backslash continuing nothing, a quote spanning lines
            read as one string."""
    >       assert set(guard.run_steps(command)) == {"new"}, command
    E       AssertionError: bash <<'EOF'
    E         echo we don't wait
    E         sudo uv run --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py \
    E           new x
    E         EOF
    E       assert set() == {'new'}
    E
    E         Extra items in the right set:
    E         'new'
    E         Use -v to get more diff

    tests/test_guard.py:466: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_guard.py::test_a_quoted_shell_heredoc_is_read_line_by_line[backslash-newline]
    1 failed, 129 passed in 1.07s

### Call 5

Command:
    python3 - <<'PY'
    from pathlib import Path
    p = Path("scripts/guard.py")
    s = p.read_text()
    for a, b in [
     ('got.extend(subcommands("\\n".join([*chunk, *lines[k + 1 :]])))', 'got.extend(NAMED_RE.findall("\\n".join([*chunk, *lines[k + 1 :]])))'),
     ('            got.extend(subcommands("\\n".join(chunk)))', '            got.extend(NAMED_RE.findall("\\n".join(chunk)))'),
     ("on its text (`subcommands()`). So a run in it", "on its text (`NAMED_RE`, a backslash-newline included). So a run in it"),
    ]:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    PY
    uv run --group dev ruff format scripts/guard.py tests/test_guard.py && uv run --group dev pytest -q tests/test_guard.py
Exit: 0
Output:
    1 file reformatted, 1 file left unchanged
    ........................................................................ [ 55%]
    ..........................................................               [100%]
    130 passed in 33.74s
    [This command modified 2 files you've previously read: tests/test_guard.py, scripts/guard.py. Call Read before editing.]

### Call 6

Command:
    uv run --group dev pytest -q tests/test_guard.py --durations=4 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 55%]
    ..........................................................               [100%]
    ============================= slowest 4 durations ==============================
    0.07s call     tests/test_guard.py::test_the_script_runs_on_its_own
    0.01s call     tests/test_guard.py::test_a_run_is_denied_wherever_it_runs[eval]
    0.01s call     tests/test_guard.py::test_guarded_is_the_skills_rules_less_read_only
    0.01s call     tests/test_guard.py::test_guard_reads_through_metrics_and_imports_nothing_else
    130 passed in 0.95s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_guard.py --durations=3
Exit: 0
Output:
    ........................................................................ [ 54%]
    ...........................................................              [100%]
    ============================= slowest 3 durations ==============================
    0.07s call     tests/test_guard.py::test_the_script_runs_on_its_own
    0.07s call     tests/test_guard.py::test_the_scanner_never_raises[large-shell]
    0.02s call     tests/test_guard.py::test_guard_reads_through_metrics_and_imports_nothing_else
    131 passed in 1.06s

### Call 8

Command:
    grep -n "for the board's strip and \`status\`'s \`Machine\` line" AGENTS.md; sed -n 328,336p AGENTS.md
Exit: 0
Output:
    the gate queue there while it waits, its cause noted (`_note_cause()`), and the hand gate's hold
    there while it holds its slots (`_take_hold()`, `_hand_slot()`, 309, 374), the three files core
    writes for the factory to read, its copies pinned, and reads the queue's tickets and the person's
    urgent marks, for the hand gate, `status` and the board (`gate_queue()`), and the holds of the
    steps holding slots and the last memory reading (`HOLD_NAME`, `MACHINE_READING`), for the board's
    strip and `status`'s `Machine` line (`machine_use()`, 359, 366), never removing one but the hand
    gate's own, and, at ship's yes alone, ticks a run's open
    defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and reads
    the train's run lock, for the board and `status` (`train_run_held()`), the train log in the git

### Call 9

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (119 > 100)
       --> scripts/guard.py:413:101
        |
    411 |     lines, a comment ending in a backslash ending at its line, all `_scan()`'s reading), each
    412 |     such chunk scanned as commands, and an unterminated tail, or one past `CHUNK_LINES`, matched
    413 |     on its text (`NAMED_RE`, a backslash-newline included). So a run in it is found whatever wraps it (`sudo`, `env`, a
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    414 |     path), and the rest of the call is still scanned. `RUN_RE`'s matches in the body are added
    415 |     too, so the fallback never loses a run the whole call's `RUN_RE` reading found."""
        |

    Found 1 error.

### Call 10

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    E501 Line too long (121 > 100)
       --> scripts/guard.py:414:101
        |
    412 |     such chunk scanned as commands, and an unterminated tail, or one past `CHUNK_LINES`, matched
    413 |     on its text (`NAMED_RE`, a backslash-newline included). So a run in it is found whatever
    414 |     wraps it (`sudo`, `env`, a path), and the rest of the call is still scanned. `RUN_RE`'s matches in the body are added
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^
    415 |     too, so the fallback never loses a run the whole call's `RUN_RE` reading found."""
    416 |     got: list[str] = []
        |

    Found 1 error.

### Call 11

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    410 files already formatted

### Call 12

Command:
    uv run --group dev pytest -q tests/test_guard.py tests/test_nothing_local.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [ 48%]
    ........................................................................ [ 96%]
    ......                                                                   [100%]
    150 passed in 1.81s

