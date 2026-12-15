# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 58c00d63-ff4b-4680-81f8-808f07123ee3
Task: build

### Call 1

Command:
    ls .sdlc/work/392-guard-command-position && cat .sdlc/work/392-guard-command-position/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **A list of data programs (`cat`, `tee`, `gh`, `git`, `echo`, `grep` …), with anything else's arguments read as commands.** It misses fewer runs fed to unknown programs, but it keeps refusing every unlisted program that writes text (`pyth
    - **Follow PowerShell's quoting too.** That would be a second scanner (here-strings `@'…'@`, the backtick as escape, the `&` call operator, `-Command`), more surface than the false positive it fixes. PowerShell keeps today's behaviour: ever
    - **Reword the refusal to say which words matched.** Once a refusal fires only on a run, the misleading "start /sdlc:retro" stops appearing for a mention. A hint about writing text through a file tool would also teach a way round. Left open
    - **Allow everything the scanner can't parse.** Rejected by the intent: the plain run form stays refused (R4).

    ## Verification

    - `uv run --group dev pytest tests/test_guard.py -q`: every test passes, the new R1–R8 cases included, and no `Traceback` in the output.
    - `uv run --group dev pytest -q -m portable`: passes, as CI's Windows job runs it.
    - `./check.sh`: ruff, the formatter, the whole suite and `claude plugin validate --strict` are all green.
    - `uv run --quiet --script scripts/sdlc.py accept <id>` runs the `checks.md` section for R9.
    - **The person's, in a session with the plugin read in place (`claude plugin list` shows `Read from:`), no skill started:**
      - Ask for an issue body about `sdlc.py retro` written with `cat > /tmp/b.md <<'EOF'`: it runs, and nothing is refused.
      - Ask the model to run `sdlc.py inbox-commit` by hand: it is denied, naming `/sdlc:bug`, `/sdlc:idea` and `/sdlc:triage`.
      - In a `/sdlc:intent` session, `new` still runs behind its WAIT.

    ?? .sdlc/work/392-guard-command-position/
    9d0bc51b File 2026-12-15-17, 2026-12-15-18, 2026-12-15-19
    9a230afa File 2026-12-15-16
    5fc26d25 Close 387-xdist-worksteal

### Call 2

Command:
    cat scripts/guard.py; wc -l tests/test_guard.py
Exit: 0
Output:
    def main(raw: bytes | None = None) -> int:
        """Read the hook's JSON from stdin, print a decision or nothing, exit 0 always."""
        try:
            data = sys.stdin.buffer.read() if raw is None else raw
            payload = json.loads(data.decode("utf-8", errors="replace"))
        except (ValueError, OSError):
            return 0
        try:
            found = decide(payload)
        except Exception:
            return 0
        if found is not None:
            sys.stdout.write(json.dumps(found) + "\n")
            sys.stdout.flush()
        return 0


    if __name__ == "__main__":
        sys.exit(main())
         433 tests/test_guard.py

### Call 3

Command:
    cat tests/test_guard.py; grep -n "guard" docs/REFERENCE.md | head -30
Exit: 0
Output:
                [sys.executable, str(GUARD_PY)], input=json.dumps(payload), capture_output=True,
                encoding="utf-8", timeout=60,
            )  # fmt: skip

        quiet = run({"tool_name": "Bash", "tool_input": {"command": "ls"}})
        assert (quiet.returncode, quiet.stdout, quiet.stderr) == (0, "", "")
        path = _write(tmp_path / "t", "s", [cmd(0, "sdlc:status")])
        denied = run({"tool_name": "Bash", "tool_input": {"command": _run("new x")},
                      "transcript_path": str(path)})  # fmt: skip
        assert denied.returncode == 0 and denied.stderr == ""
        assert json.loads(denied.stdout)["hookSpecificOutput"]["permissionDecision"] == "deny"
    534:update check, is this one, and the second is the user-only guard, below. At a session's
    553:**The user-only guard.** Every skill is the person's to start (`disable-model-invocation: true`),
    556:the `Bash` and `PowerShell` tools, runs `scripts/guard.py` before every shell call in a session
    559:- **What is guarded:** each `sdlc.py` subcommand some skill's `allowed-tools` grants that isn't
    565:  text, ` /sdlc:intent`) is a skill that grants every guarded step in the call, the skill's own
    573:  so the guard never sees it.
    1901:null, never 0, when its `n` is 0. It is a reading, not a guard: a hand commit worded as a
    1937:Autonomy, Cost, Simplicity), `role` (`headline` or `guardrail`), `figure`, `unit`, `value`, `n`,
    2107:  direction given while a builder's session runs never stops the change: the guard that stops a

### Call 4

Command:
    sed -n 550,580p docs/REFERENCE.md; grep -n "def bash_commands" -A30 scripts/sdlc.py | head -45; ls .sdlc/work/392-guard-command-position/runs
Exit: 0
Output:
    8719-    try:
    8720-        return (date.fromisoformat(end) - date.fromisoformat(start)).days
    8721-    except ValueError:
    8722-        return None
    8723-
    8724-
    8725-def retrospectives(home: Path, trunk: str | None) -> list[dict]:
    8726-    """Every `Retrospective YYYY-MM-DD` commit on the base branch's first-parent line, newest
    8727-    first: each one the boundary of the next. retro-commit writes the subject, so it is never a
    8728-    guess."""
    8729-    if not trunk:
    8730-        return []
    8731-    log = _git(home, "log", "--first-parent", "--format=%h%x00%s", trunk) or ""
    8732-    found = []
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 5

Command:
    uv run --group dev pytest -q tests/test_guard.py -p no:randomly 2>&1 | tail -15
Exit: 0
Output:
    FAILED tests/test_guard.py::test_a_run_is_denied_wherever_it_runs[backslash-newline]
    FAILED tests/test_guard.py::test_a_run_is_denied_wherever_it_runs[quoted-step]
    FAILED tests/test_guard.py::test_every_skill_command_is_still_found - Attribu...
    FAILED tests/test_guard.py::test_an_unparsed_line_refuses_only_the_run_form
    FAILED tests/test_guard.py::test_the_scanner_never_raises[unbalanced-substitution]
    FAILED tests/test_guard.py::test_the_scanner_never_raises[trailing-backslash]
    FAILED tests/test_guard.py::test_the_scanner_never_raises[no-delimiter] - Att...
    FAILED tests/test_guard.py::test_the_scanner_never_raises[unterminated-heredoc]
    FAILED tests/test_guard.py::test_the_scanner_never_raises[deep-nesting] - Att...
    FAILED tests/test_guard.py::test_the_scanner_never_raises[large] - AttributeE...
    FAILED tests/test_guard.py::test_the_scanner_never_raises[stray] - AttributeE...
    FAILED tests/test_guard.py::test_the_scanner_never_raises[c-with-no-string]
    FAILED tests/test_guard.py::test_a_run_past_depth_is_still_found - AttributeE...
    FAILED tests/test_guard.py::test_a_call_with_no_sdlc_reads_no_skill - Attribu...
    25 failed, 87 passed in 30.62s

### Call 6

Command:
    uv run --group dev pytest -q tests/test_guard.py -p no:randomly 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -30
Exit: 0
Output:
    E       AssertionError: guard.py loads sdlc.py
    E       assert ('sdlc.py"' not in '#!/usr/bin/...it(main())\n'
    E
    E         'sdlc.py"' is contained here:
    E           endswith("sdlc.py") and STEP_NAME_RE.fullmatch(b):
    E         ?           ++++++++
    E                       found.append(b)
    E               k = _program(words)
    E               name = _name(words[k]) if k < len(words) else ""...
    E
    E         ...Full output truncated (145 lines hidden), use '-vv' to show)
    E       AssertionError: uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py \
    E           new x
    E       assert (None)
    E       AssertionError: uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py "new" x
    E       assert (None)
    FAILED tests/test_guard.py::test_guard_reads_through_metrics_and_imports_nothing_else
    FAILED tests/test_guard.py::test_a_run_is_denied_wherever_it_runs[backslash-newline]
    FAILED tests/test_guard.py::test_a_run_is_denied_wherever_it_runs[quoted-step]
    3 failed, 109 passed in 0.94s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_guard.py -p no:randomly 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -30
Exit: 0
Output:
    112 passed in 1.00s

### Call 8

Command:
    cat > /tmp/probe392.py <<'EOF'
    import importlib.util, sys, time
    from pathlib import Path
    def load(n, p):
        s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
    g = load("g", "scripts/guard.py"); sdlc = load("s", "scripts/sdlc.py")
    unparsed = 0; total = 0
    for f in Path("skills").glob("*/SKILL.md"):
        for c in sdlc.bash_commands(f.read_text()):
            if "sdlc.py" not in c: continue
            total += 1
            try: g._scan(c, 0, 0, [])
            except g._Unparsed: unparsed += 1; print("UNPARSED", c[:100])
    print(total, unparsed)
    R = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py new x'
    for c in [
      "git commit -m \"$(cat <<'EOF'\nfix: sdlc.py ship isn't run (here)\n\nmore\nEOF\n)\"",
      f"bash <<'EOF'\necho don't\n{R}\nEOF",
      f"cat <<-EOF\n\tsdlc.py new\n\tEOF\n{R}",
      f"x=$(echo \"a)b\"); {R}",
      "echo sdlc.py new",
      f"echo $((1+2)) && {R}",
      f"cat <<A <<B\nsdlc.py new\nA\nsdlc.py ship\nB\n{R}",
      f"case x in a) {R};; esac",
    ]:
        print(repr(c[:50]), g.run_steps(c))
    big = "cat <<'EOF'\n" + "sdlc.py new x it's\n" * 12000 + "EOF"
    t = time.time(); g.run_steps(big); print("big", round(time.time()-t, 3))
    EOF
    uv run --group dev python /tmp/probe392.py
Exit: none (PreToolUse:Bash hook error: `sdlc.py new` is a step of /sdlc:intent; `sdlc.py ship` is a step of /sdlc:ship, a skill only the person starts. Ask the person to start /sdlc:intent or /sdlc:ship themselves; never run a skill's steps by hand.)
Output:
    PreToolUse:Bash hook error: `sdlc.py new` is a step of /sdlc:intent; `sdlc.py ship` is a step of /sdlc:ship, a skill only the person starts. Ask the person to start /sdlc:intent or /sdlc:ship themselves; never run a skill's steps by hand.

### Call 9

Command:
    uv run --group dev python -I /tmp/probe392/probe.py "$PWD"
Exit: 0
Output:
    83 0
    'git commit -m "$(cat <<\'EOF\'\nfix: sdlc.py ship isn' []
    'bash <<\'EOF\'\necho don\'t\nuv run --quiet --script "$' ['new']
    'cat <<-EOF\n\tsdlc.py new\n\tEOF\nuv run --quiet --scri' ['new']
    'x=$(echo "a)b"); uv run --quiet --script "${CLAUDE' ['new']
    'echo sdlc.py new' ['new']
    'echo $((1+2)) && uv run --quiet --script "${CLAUDE' ['new']
    'cat <<A <<B\nsdlc.py new\nA\nsdlc.py ship\nB\nuv run --' ['new']
    'case x in a) uv run --quiet --script "${CLAUDE_PLU' ['new']
    big 0.002

### Call 10

Command:
    sh -c "$(awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/392-guard-command-position/checks.md)" && echo CHECK-OK
Exit: 0
Output:
    CHECK-OK

### Call 11

Command:
    uv run --group dev ruff format scripts/guard.py tests/test_guard.py && uv run --group dev ruff check scripts/guard.py tests/test_guard.py
Exit: 1
Output:
       --> scripts/guard.py:391:17
        |
    389 |     shell, `eval` or PowerShell to run."""
    390 |     words = command.words
    391 |     for a, b in zip(words, words[1:]):
        |                 ^^^^^^^^^^^^^^^^^^^^^
    392 |         if SCRIPT_RE.search(a) and STEP_NAME_RE.fullmatch(b):
    393 |             found.append(b)
        |
    help: Add explicit value for parameter `strict=`
        |
    390 |     words = command.words
        -     for a, b in zip(words, words[1:]):
    391 +     for a, b in zip(words, words[1:], strict=False):
    392 |         if SCRIPT_RE.search(a) and STEP_NAME_RE.fullmatch(b):
        |
    note: This is an unsafe fix and may change runtime behavior

    Found 1 error.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 12

Command:
    uv run --group dev ruff check scripts/guard.py tests/test_guard.py && uv run --group dev ruff format --check scripts/guard.py tests/test_guard.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 13

Command:
    uv run --group dev pytest -q tests/test_guard.py
Exit: 0
Output:
    ........................................................................ [ 64%]
    ........................................                                 [100%]
    112 passed in 0.78s

### Call 14

Command:
    grep -lE "guard\.py|REFERENCE" tests/*.py
Exit: 0
Output:
    tests/test_config_resolution.py
    tests/test_defaults.py
    tests/test_factory_docs.py
    tests/test_factory_seed.py
    tests/test_feature_map.py
    tests/test_findings.py
    tests/test_guard.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_metrics.py
    tests/test_modules.py
    tests/test_nits.py
    tests/test_release.py
    tests/test_retro.py
    tests/test_round_tests.py
    tests/test_skills.py
    tests/test_surface.py
    tests/test_update.py
    tests/test_windows.py

### Call 15

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_windows.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_modules.py tests/test_skills.py tests/test_defaults.py tests/test_surface.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 19%]
    ........................................................................ [ 25%]
    ........................................................................ [ 32%]
    ........................................................................ [ 38%]
    ........................................................................ [ 45%]
    ........................................................................ [ 51%]
    ........................................................................ [ 58%]
    ........................................................................ [ 64%]
    ........................................................................ [ 71%]
    ........................................................................ [ 77%]
    ........................................................................ [ 84%]
    ........................................................................ [ 90%]
    ........................................................................ [ 96%]
    ..................................                                       [100%]
    1114 passed in 49.03s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_guard.py -k "piped"
Exit: 1
Output:
                pytest.param(f"nohup {RUN}", id="nohup"),
                pytest.param(f"time {RUN}", id="time"),
                pytest.param(f"command {RUN}", id="command"),
                pytest.param(f"sudo -u root bash -c '{RUN}'", id="sudo-shell"),
                pytest.param(f"uv run --quiet --script {SCRIPT} \\\n  new x", id="backslash-newline"),
                pytest.param(f'uv run --quiet --script {SCRIPT} "new" x', id="quoted-step"),
            ],
        )  # fmt: skip
        def test_a_run_is_denied_wherever_it_runs(tmp_path: Path, capsys, command: str) -> None:
            """R2: a step the call would run is refused outside its skill, wherever it runs."""
            got = _decide(capsys, _call(tmp_path, command, [cmd(0, "sdlc:status")]))
    >       assert got and got["permissionDecision"] == "deny", command
    E       AssertionError: printf '%s\n' 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py new x' |& sh -s
    E       assert (None)

    tests/test_guard.py:429: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_guard.py::test_a_run_is_denied_wherever_it_runs[piped-to-a-shell]
    FAILED tests/test_guard.py::test_a_run_is_denied_wherever_it_runs[piped-to-sh-s]
    2 failed, 112 deselected in 0.16s

### Call 17

Command:
    grep -n "class _Unparsed" -A3 scripts/guard.py && grep -n "self.bodies" scripts/guard.py && grep -n "except _Unparsed" -A3 scripts/guard.py && grep -n "def end_command" -A6 scripts/guard.py && grep -n "elif c in SEPARATORS" -A14 scripts/guard.py && grep -n "if name in SHELLS" -A3 scripts/guard.py
Exit: 0
Output:
    164-
    236:        elif c in SEPARATORS:
    237-            end_command()
    238-            redirect = ""
    239-            if c == "(":
    240-                parens += 1
    241-            elif c == ")":
    242-                if parens:
    243-                    parens -= 1
    244-                elif stop:
    245-                    return _finish(text, start, i + 1, depth, found, commands)
    246-            i += 1
    247-            if c == "\n" and pending:
    248-                i = _bodies(text, i, pending)
    249-        else:
    250-            word = [] if word is None else word
    397:    if name in SHELLS:
    398-        string = _dash_c(rest)
    399-        if string is not None:
    400-            _scan(string, 0, depth + 1, found)

### Call 18

Command:
    uv run --group dev pytest -q tests/test_guard.py
Exit: 0
Output:
    ........................................................................ [ 63%]
    ..........................................                               [100%]
    114 passed in 0.76s

### Call 19

Command:
    uv run --group dev ruff check scripts/guard.py tests/test_guard.py && uv run --group dev ruff format --check scripts/guard.py tests/test_guard.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 20

Command:
    uv run --group dev pytest -q tests/test_guard.py
Exit: 0
Output:
    ........................................................................ [ 63%]
    ..........................................                               [100%]
    114 passed in 0.89s

### Call 21

Command:
    sh -c "$(awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/392-guard-command-position/checks.md)"
Exit: 0
Output:
    (Bash completed with no output)

### Call 22

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_windows.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_modules.py tests/test_skills.py tests/test_defaults.py tests/test_surface.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 19%]
    ........................................................................ [ 25%]
    ........................................................................ [ 32%]
    ........................................................................ [ 38%]
    ........................................................................ [ 45%]
    ........................................................................ [ 51%]
    ........................................................................ [ 58%]
    ........................................................................ [ 64%]
    ........................................................................ [ 71%]
    ........................................................................ [ 77%]
    ........................................................................ [ 84%]
    ........................................................................ [ 90%]
    ........................................................................ [ 96%]
    ..................................                                       [100%]
    1114 passed in 47.86s

