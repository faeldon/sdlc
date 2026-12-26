# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 972651e5-8220-444b-9d43-b04634f770ac
Task: build

### Call 1

Command:
    ls .sdlc/work/607-piped-runs-count-as-evidence/ && cat .sdlc/work/607-piped-runs-count-as-evidence/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Judging a whole-pipe citation by every stage, pipefail-style.** `pytest | grep FAILED` with no failures would read red. The intent's recommendation (the cited row's first stage, its producer) reads what the claim rests on.
    - **Reading the stage exits from the stream.** The stream has one exit per call (`_read_result()`), so it can't.

    ## Verification

    Run by the gate, with no person present:
    - `uv run --group dev pytest -q tests/test_evidence_record.py tests/test_machine.py tests/test_modules.py`: all pass. R2's zsh cases show as skipped only where zsh isn't installed.
    - `uv run --group dev pytest -q -m portable`: passes. Nothing here is marked portable, and nothing that is portable breaks.
    - `./check.sh`: ends green (ruff, format check, pytest, `claude plugin validate --strict`).
    - The change's `checks.md` sections (`piped runs counted in the prompts`, `stage exits documented`), run through `factory.py accept` at landing: each exits 0.

    The person's, since each is a paid factory session:
    - Build a change through `/sdlc-factory:build` where the builder pipes its tests (`pytest … | tail`). Healthy: its `build/round-<N>.evidence.md` shows `Stages: 0 0` under the piped calls, and the round's report goes to review with no `part-
    - If a piped run fails while the builder still cites it, the refusal reads `its last run exited <n>`, not `it ran only as part of`.
    - Optionally, on a host listed in `.sdlc/hosts.local`, watch that host's next factory build the same way. This repo's own counts (581, 585, 586, 587 and 588 on 2026-12-26) are the only measured baseline; no host's has been counted.

    ?? .sdlc/work/607-piped-runs-count-as-evidence/
    93f99fda Close 592-offer-hold-and-build
    b4ef2290 Offer both the hold and an immediate build when a change overlaps open ones
    3166bee0 File 2026-12-26-28, 2026-12-26-29

### Call 2

Command:
    wc -l plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_machine.py && grep -n "^def \|^[A-Z_]* = " plugins/factory/scripts/evidence.py
Exit: 0
Output:
    1245:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    1251:def never_ran_findings(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    1261:SHAPE_INSIDE = "inside"
    1262:SHAPE_PIPE = "pipe"
    1263:SHAPE_CHAIN = "chain"
    1264:SHAPE_CD = "cd"
    1265:SHAPE_ALIKE = "alike"
    1266:SHAPE_UNSEEN = "unseen"
    1269:def _never_ran_shape(calls: list[dict], text: str, name: str, inside: bool) -> str:
    1300:def _wrong(text: str, run: Run) -> str | None:
    1330:def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    1412:def _problem(text: str, never_ran: dict | None = None) -> dict:
    1417:def write_evidence_record(
    1454:SHELL_TOOLS = ("Bash", "PowerShell")
    1457:EXIT_CODE_RE = re.compile(r"^Exit code (-?\d+)$")
    1460:ECHO_EXIT_RE = re.compile(r"""\s*;\s*echo\s+(["'])exit:\s*\$\?\1\s*$""")
    1463:def _result_text(content: object) -> str:
    1476:def session_calls(stdout: str) -> list[dict] | None:
    1530:def _not_executed(events: list[dict]) -> set[str]:
    1549:def _read_result(call: dict, block: dict) -> None:

### Call 3

Command:
    sed -n 1,460p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        return hashlib.sha256("\n".join(keys).encode("utf-8")).hexdigest()[:16]


    BACKSLASHES_RE = re.compile(r"\\+")


    def _unescaped(text: str) -> str:
        """`text` with each run of backslashes as one (550 R6): Markdown's escaping doubles them."""
        return BACKSLASHES_RE.sub(r"\\", text)


    def _command_key(command: str) -> str:
        """A command as a citation matches it: runs of whitespace collapsed, an echoed exit
        (`ECHO_EXIT_RE`) dropped, so a citation with or without it names the same call (R3, R8), any
        credential redacted as the record redacts it, and each run of backslashes one (`_unescaped()`).
        Its words are `_command_words()`'s (477)."""
        return _unescaped(" ".join(_command_words(command)))


    # The whitespace `str.split()` breaks on that is ASCII (477): the runs a key collapses, inside

### Call 4

Command:
    sed -n 720,1060p plugins/factory/scripts/evidence.py
Exit: 0
Output:
    EVIDENCE_NO_RECORD = "evidence record"
    CITED_NEVER_RAN = "the session never ran it"
    CITED_NO_EXIT = "its last run has no exit"
    CITED_PART_RUN = "it ran only as part of"
    CITED_RED_RUN = "its last run exited"
    CITED_REFUSED = "the harness refused every run of it before it started"
    # A plain citation of a call a hook refused whole (402, `_hook_refused()`).
    CITED_HOOK_REFUSED = "a hook refused its last run before it started"
    # A never-ran citation inside a call the script can't read (473, `_unread_run()`): said after
    # `CITED_NEVER_RAN`'s words, so its mend's cause stays `never-run`, with the reason.
    CITED_UNSPLIT = "which the script can't split into its commands"
    # A behaviour check whose record's latest run holds no call that started and gave an exit (563):
    # its one evidence problem, since its citations are never read.
    RAN_NOTHING = "its session ran no command"


    # The harness's words for a Bash call it refused before the command started (322 R1), each the
    # start of the call's `why` as a record writes it: an auto mode classifier's denial
    # (`tests/fixtures/stream-bash-calls.jsonl`) and its no-verdict for a call sent beside others
    # (2026-12-08-19). Only these: an unknown wording stays a run with no exit (`CITED_NO_EXIT`).

### Call 5

Command:
    sed -n 1200,1570p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        says."""
        text = _result_text(block.get("content"))
        call["output"] = text
        if call["why"] == "it ran in the background":
            return
        first, _, rest = text.partition("\n")
        if block.get("is_error") is True and (m := EXIT_CODE_RE.match(first.strip())):
            call.update(exit=int(m.group(1)), why=None, output=rest)
        elif block.get("is_error") is True:
            call["why"] = first.strip() or "the tool gave an error with no text"
        elif block.get("is_error") is False:
            call.update(exit=0, why=None)
        else:
            call["why"] = "its result didn't say whether it failed"
        if call["exit"] == 0 and ECHO_EXIT_RE.search(call["command"]):
            echoed = [m.group(1) for m in map(EXIT_RE.match, text.splitlines()) if m]
            if echoed:
                call["exit"] = int(echoed[-1])
            else:
                call.update(exit=None, why="its echoed exit isn't in its output")

### Call 6

Command:
    grep -n "def command_prefix\|def cmd_command_run\|def cli_command_run\|def _agent_shell\|BASH_TOOL_RE\|def tool_command\|def slot_free\|def command_kind\|def command_slots\|command-stages\|command-log\|def _claude\b\|def _claude(" plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    9338:def _claude(
    9473:COMMAND_LOG = "sdlc-factory-command-log-{}.txt"
    9487:BASH_TOOL_RE = re.compile(r"\beval .* (?:< /dev/null )?&& pwd -P >\| \S+\s*$", re.S)
    9687:def command_slots(root: Path, change: str, level: str, record: Path | None) -> dict | None:
    9731:def command_prefix(plan: dict, log: Path) -> str:
    9926:def _agent_shell(command: str) -> list[str]:
    9960:def tool_command(script: str) -> str | None:
    9961:    """The agent's own command in a Bash tool's `script` (`BASH_TOOL_RE`), or None unless what
    9975:def slot_free(script: str, root: Path, cwd: Path) -> bool:
    10076:def command_kind(script: str, remote: bool = False) -> str:
    10115:def cmd_command_run(
    10120:    (`BASH_TOOL_RE`) is noted in the session's `log`. A slot-free read (`slot_free()`, 560) then
    10129:    bash = BASH_TOOL_RE.search(command) is not None
    10185:def cli_command_run(root: Path, args) -> int:

### Call 7

Command:
    sed -n 9338,9500p plugins/factory/scripts/factory.py
Exit: 0
Output:
    COMMAND_TIMEOUT_HOOK_RE = re.compile(r"^sdlc-factory-command-timeout-[0-9a-f]+\.sh$")
    SHELL_PREFIX_ENV = "CLAUDE_CODE_SHELL_PREFIX"
    # The Bash tool's script as Claude Code hands it to the prefix: the agent's command `eval`'d, then
    # the shell's directory written for the next call. Only such a script is noted in the log, and it
    # takes a slot unless it is a slot-free read (`slot_free()`, 560). The ` < /dev/null` is left out
    # for a command with a heredoc or a `<` of its own (374 R5).
    BASH_TOOL_RE = re.compile(r"\beval .* (?:< /dev/null )?&& pwd -P >\| \S+\s*$", re.S)


    def rules_finding(capture: dict) -> str | None:
        """What a permission capture (376 R1) shows Bash rules match with a prefix set: `"command"`
        when, under `default`, the allowed command ran and the plain one was refused, and, under
        `bypassPermissions`, the denied one was refused and the plain one ran; `"wrapper"` when the
        allowed one was refused under `default` and the denied one ran under `bypassPermissions`;
        None for anything else, a missing mode or command included. Pure."""
        runs = capture.get("runs") if isinstance(capture, dict) else None
        modes, commands = ("default", "bypassPermissions"), ("allowed", "denied", "asked", "plain")
        try:
            seen = {(m, c, k): runs[m][c][k] is True
                    for m in modes for c in commands for k in ("ran", "refused")}  # fmt: skip

### Call 8

Command:
    sed -n 9687,9760p plugins/factory/scripts/factory.py && echo ------- && sed -n 9900,10200p plugins/factory/scripts/factory.py
Exit: 0
Output:
        arg("--record", help="the change folder its wait and use are recorded in"),
        arg("--log", help="the session's log of its Bash calls, which the audit reads"),
        arg("command", nargs="+", help="the script Claude Code hands its shell prefix"),
    )
    def cli_command_run(root: Path, args) -> int:
        record = Path(args.record) if args.record else None
        log = Path(args.log) if args.log else None
        script = args.command[0] if len(args.command) == 1 else shlex.join(args.command)
        return cmd_command_run(Path(args.root), args.change, args.level, record, script, log)


    def holds(role: str, reply: str, task: str | None = None) -> bool:
        """Whether a reply holds what `role` is asked to give: a reviewer's `VERDICT:` line, the
        approver's `DECISION:` line (its `CHECKS:` line for `land-checks`), the arbiter's `- KEPT:`
        or `- DROPPED:` line, the builder's `## Evidence`, or the spec-writer's draft (a bare `---`,
        its frontmatter's opening, as `split_draft()` finds it). It only picks which of a session's
        replies `agent` files, never what the reply says: `verdicts` and `land-verdicts` still read
        the file."""
        lines = reply.splitlines()
        if role in run_records.REVIEWERS:

### Call 9

Command:
    ls tests/fixtures/shell-prefix/ && python3 -c "
    import json;d=json.load(open('tests/fixtures/shell-prefix/captured.json'));print(json.dumps(d,indent=1)[:4000])" ; grep -n "cmd_command_run\|def test.*command_run\|_agent_shell\|command_prefix" tests/test_machine.py | head -60
Exit: 0
Output:
     "date": "2026-12-14",
     "how": "a nested `claude -p` session with CLAUDE_CODE_SHELL_PREFIX naming a script that copied its one argument to a file, then ran it; the shell snapshot's path and the cwd file's swapped for @SNAPSHOT@ and @CWD_FILE@",
     "commands": {
      "plain.txt": "echo captured",
      "heredoc.txt": "cat <<'EOF'\nfrom a heredoc\nEOF",
      "redirect.txt": "cat < input.txt"
     }
    }
    1755:    return factory.cmd_command_run(
    1790:def test_a_command_run_passes_its_exit_through(tmp_path, monkeypatch, code) -> None:
    1814:def test_a_command_runs_where_it_is_started(tmp_path, monkeypatch) -> None:
    1852:    assert factory._agent_shell("x") == [shell, "-c", "x"]
    1873:    assert factory.cmd_command_run(root, NAME, "normal", folder, hook, log) == 4
    1886:    assert factory.cmd_command_run(root, NAME, "normal", folder, script, log) == 0
    2131:        code = factory.cmd_command_run(
    2280:def test_paths_are_judged_from_where_the_command_runs(tmp_path, outcome) -> None:
    2362:            done = subprocess.run(factory._agent_shell(script)).returncode
    2365:            done = factory.cmd_command_run(root, NAME, "normal", None, script)
    2394:    subprocess.run(factory._agent_shell(_tool("cat README.md")), check=True)
    2434:        if list(argv[:2]) != list(factory._agent_shell("x")[:2]) or "CHECK" not in argv[-1]:

### Call 10

Command:
    cat tests/fixtures/shell-prefix/plain.txt | tail -c 600; echo; echo ----; cat tests/fixtures/shell-prefix/heredoc.txt | tail -c 300; echo; echo ---; sed -n 1700,1900p tests/test_machine.py
Exit: 0
Output:
    def _held_and_logged(root: Path, script: str, capfd) -> str:
        """Run `script` through `command-run` as the prefix would, asserting it was held (374 R5):
        one line in the session's log and a use row with step `command`. Its stdout."""
        folder = root / ".sdlc" / "work" / NAME
        log = root.parent / "log.txt"
        log.unlink(missing_ok=True)
        capfd.readouterr()
        assert factory.cmd_command_run(root, NAME, "normal", folder, script, log) == 0
        assert len(log.read_text(encoding="utf-8").splitlines()) == 1
        rows = (folder / factory.run_records.MACHINE_USE).read_text(encoding="utf-8").splitlines()
        assert json.loads(rows[-1])["step"] == "command"
        return capfd.readouterr().out


    def test_a_heredoc_command_holds_its_slot(tmp_path, capfd, monkeypatch) -> None:
        """374 R5: a heredoc call, which the Bash tool hands over with no ` < /dev/null`, holds its
        slot and is logged, its output its own."""
        root = _pool(tmp_path, monkeypatch)
        command = "cat <<'EOF'\nfrom a heredoc\nEOF"
        assert _held_and_logged(root, _tool(command, redirect=False), capfd) == "from a heredoc\n"

### Call 11

Command:
    grep -n "def memo_call" -A12 plugins/factory/scripts/factory.py; grep -n "command_prefix\|COMMAND_LOG\|def command_audit" tests/*.py plugins/factory/scripts/*.py | grep -v "^plugins/factory/scripts/factory.py:97" | head -30
Exit: 0
Output:
    679:def memo_call(fn):
    680-    """`fn` run under `git_memo()` for each call (388 R1): every command function carries it,
    681-    `factory.py`'s as a decorator and each loaded module's by `_memo_commands()` as it is bound,
    682-    so a call made without `main()` asks each read once, and inside `main()`'s memo it is the
    683-    same one. `git_memo` is this module's global, read as the call starts, so a test's stand-in
    684-    reaches it. The wrapper is marked `_memo_call`, which `tests/test_git_reads.py` checks every
    685-    command function for."""
    686-
    687-    @functools.wraps(fn)
    688-    def call(*args, **kwargs):
    689-        with globals()["git_memo"]():
    690-            return fn(*args, **kwargs)
    691-
    plugins/factory/scripts/factory.py:9348:    started with `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own (`command_prefix()`), so
    plugins/factory/scripts/factory.py:9366:        log = plan["where"] / COMMAND_LOG.format(key)
    plugins/factory/scripts/factory.py:9371:            prefix.write_text(command_prefix(plan, log), encoding="utf-8", newline="\n")
    plugins/factory/scripts/factory.py:9426:# in the git common dir (`command_prefix()`), so Claude Code runs every shell command of the
    plugins/factory/scripts/factory.py:9473:COMMAND_LOG = "sdlc-factory-command-log-{}.txt"
    plugins/factory/scripts/factory.py:9851:def command_audit(plan: dict, log: Path, done: object) -> str | None:

### Call 12

Command:
    sed -n 9851,9900p plugins/factory/scripts/factory.py; grep -rn "command_prefix\|COMMAND_LOG\b\|command-log" tests/ | head -30
Exit: 0
Output:
        """`machine_slots()` for an agent session (355 R4), its wait recorded in `record`, the change
        folder, when there is one (359 R10). With per-command holds (`command_slots()`, 363), the
        session's commands take its weight and the session itself none: it takes nothing and waits
        for nothing (R2), but still writes its use row, at weight 0, and `AGENT_HOLD` holds the plan
        for `_claude()`. Under the fallback it holds `kind`'s weight for the whole session, as
        before: `agent`, or `ui-agent` for a UI reviewer whose hold covers its screenshots, its
        weight in `AGENT_HOLD` for the block. `whole` takes the fallback whatever `command_slots()`
        would say (419 R11): the session waits its turn for its weight and holds it while it runs,
        and its commands, run with no wrapper, can't be refused for room."""
        weight = run_records.step_weight(kind, machine["slots"])
        plan = None if whole else command_slots(root, change, level, record)
        held = weight if plan is not None else 0
        with machine_pool.machine_slots(
            root, machine, change, kind, level, held, step="agent", record=record
        ) as got:
            AGENT_HOLD.update(weight=0 if plan is not None else weight, commands=plan, note=None)
    tests/test_machine.py:2979:        logs = list(_common(root).glob("sdlc-factory-command-log-*"))
    tests/fixtures/evidence-560-behaviour.evidence.md:87:    grep -n "log" plugins/factory/scripts/factory.py | grep -in "def cmd_command_run\|args.log\|COMMAND_LOG" | head; ls -d /var/folders/77/*/T/tmp.SgbFxcyEHv/* 2>&1
    tests/fixtures/evidence-560-behaviour.evidence.md:90:    20:8644:        log = plan["where"] / COMMAND_LOG.format(key)
    tests/fixtures/evidence-560-behaviour.evidence.md:91:    24:8751:COMMAND_LOG = "sdlc-factory-command-log-{}.txt"

### Call 13

Command:
    grep -n "^def test.*wrapper\|^def test.*prefix\|^def test.*session.*remov\|^def _fake_claude\|^def _stand\|SHELL_PREFIX_ENV" tests/test_machine.py | head -30; sed -n 2930,3010p tests/test_machine.py
Exit: 0
Output:
    def test_a_fallback_session_has_no_prefix(tmp_path, monkeypatch) -> None:
        """R3: under the fallback (here, no `claude` version) the env names no prefix, and the session
        is told the weight it holds."""
        root = _pool(tmp_path, monkeypatch)
        calls = _real_session(monkeypatch)
        machine = factory.load_config(root)[0]["machine"]
        with factory.agent_hold(root, machine, NAME):
            factory._claude(["claude", "-p", "x", "--session-id", "s-9"], root)
        [call] = calls
        assert factory.SHELL_PREFIX_ENV not in call["env"]
        assert call["env"][factory.MACHINE_HELD] == "1"


    @pytest.mark.parametrize(
        ("host", "told"),
        [({}, ("420000", "900000")),
         ({"BASH_DEFAULT_TIMEOUT_MS": "60000", "BASH_MAX_TIMEOUT_MS": "3600000"},
          ("360000", "3900000")),
         ({"BASH_DEFAULT_TIMEOUT_MS": "x"}, ("420000", "900000"))],

### Call 14

Command:
    grep -n "^def _real_session" -A40 tests/test_machine.py; sed -n 3380,3440p tests/test_machine.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "_claude", session)
        _, out = _run(capsys, ENTRIES[which], root)
        assert out["note"].startswith("3 of the session's 4"), out


    # ---------------------------------------------------------------- 366: admission by measured fit


    def _hist(step: str, level: str, cores: list[float]) -> list[dict]:
        return [{"step": step, "level": level, "cores": c, "at": "2026-12-14T00:00:00Z"} for c in cores]


    @pytest.mark.portable
    def test_measured_cores_is_the_ninetieth_percentile_of_recent_rows() -> None:
        """366 R1: the 90th percentile, by nearest rank, of the last `HISTORY_ROWS` rows of the
        step and level, each row's cores its `cores` or `cpu / wall`; rows of another step or level,
        with no wall, or that won't parse are skipped."""
        assert (factory.HISTORY_ROWS, factory.HISTORY_MIN) == (20, 5)
        rows = _hist("gate", "normal", [100.0] * 5)  # older than the last 20: dropped
        rows += _hist("gate", "normal", [float(n) for n in range(1, 21)])

### Call 15

Command:
    sed -n 1,120p tests/test_evidence_record.py; grep -n "def test_a_piped_part_says_how_to_cite_it" -A30 tests/test_evidence_record.py; grep -n "part-run\|CITED_PART_RUN" tests/*.py | head
Exit: 0
Output:
    1356-        assert "run it unpiped, or after `set -o pipefail`" in found[0], unsure
    1357-    found = _parted(tmp_path, pytest_, [_call(f"{pytest_} && make", 1)])
    1358-    assert found[0].endswith("run it on its own, or join it with `&&`"), "no pipe, 259's words"
    1359-
    1360-
    1361-# ---------------------------------------------------------------- 300: the path placeholder
    1362-
    1363-
    1364-def test_a_placeholder_citation_matches_its_checkouts_run(tmp_path) -> None:
    1365-    """300: a citation that writes `<path-to-clone>` for the main checkout's path, or for a
    tests/test_evidence_record.py:1288:        assert len(found) == 1 and ev.CITED_PART_RUN in found[0], found
    tests/test_evidence_record.py:1502:             "READ_NOT_RUN", "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN",
    tests/test_evidence_record.py:2054:    assert len(found) == 1 and ev.CITED_PART_RUN in found[0], found
    tests/test_evidence_record.py:2292:        assert exit == 0 or factory.evidence.CITED_PART_RUN in found[0], (ran, found)
    tests/test_evidence_record.py:2300:    `part-run`; the behaviour check's citation, and one that is the whole call, pass as ever."""
    tests/test_evidence_record.py:2312:        assert len(found) == 1 and ev.CITED_PART_RUN in found[0], (ran, found)
    tests/test_evidence_record.py:2313:        assert factory.mend_causes("builder", found) == ["part-run"], found
    tests/test_evidence_record.py:2326:    assert len(found) == 1 and ev.CITED_PART_RUN in found[0], found
    tests/test_evidence_record.py:2406:        ev.CITED_PART_RUN: _call(f"{parts[2]}; ls", 0),
    tests/test_evidence_record.py:2475:    exit untold: the builder's citation stops as `part-run`, naming the call, and one of a call

### Call 16

Command:
    grep -n "^def _parted\|^def _call\|^def _judge\|^def _record\|^def _reply\|^def _setup\|^def _write" -A22 tests/test_evidence_record.py | head -120
Exit: 0
Output:
    1072-
    1073-
    1074-def _matched(tmp_path, cited: str, calls: list[dict]) -> bool:
    1075-    """Whether the builder's judge finds a run of `cited` among `calls`, whatever it makes of the
    1076-    run's exit: no never-ran problem. A behaviour check's citations are never read (563), so the
    1077-    matcher is shown on the builder's."""
    1078-    found = _parted(tmp_path, cited, calls)
    1079-    return not [p for p in found if factory.evidence.CITED_NEVER_RAN in p]
    1080-
    1081-
    1082-def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    1083-    """249: a citation that is one stage of a pipeline or one command of a chain in a call the
    1084-    session ran counts as run, whatever the call's exit; one in no call is still never run, and a
    1085-    part of a call with no exit still has none."""
    1086-    calls = [
    1087-        _call('grep -n "own\\|code" autopilot.py | head -30', 0),
    1088-        _call("ruff check a.py && ruff format --check a.py && git status --short", 1),
    1089-        _call("cat gate.md | head -12; ls build", 0),
    1090-        _call("uv run pytest -q t.py | tail -3", None, why="it ran in the background"),
    1091-    ]

### Call 17

Command:
    grep -n "read_evidence_record" tests/*.py scripts/*.py plugins/factory/scripts/*.py | head -20; ls tests/fixtures/*.evidence.md; grep -n "EVIDENCE_NAMES" -A12 tests/test_modules.py | head -30
Exit: 0
Output:
    351-    "_pipefail", "_piped", "_part_exit", "NEGATED", "_expected_run", "_flipped",
    352-    "EVIDENCE_NO_SECTION", "EVIDENCE_CITES_NOTHING", "EVIDENCE_NO_RECORD",
    353-    "CITED_NEVER_RAN", "CITED_NO_EXIT", "CITED_PART_RUN", "CITED_RED_RUN",
    --
    447:    "evidence": EVIDENCE_NAMES,
    448-    "parking": PARKING_NAMES,
    449-    "holding": HOLDING_NAMES,
    450-    "machine_pool": MACHINE_NAMES,
    451-    "train": TRAIN_NAMES,
    452-    "patch_round": PATCH_NAMES,
    453-}
    454-
    455-
    456-def _factory_beside(name: str) -> list[Path]:
    457-    """The modules bound to `factory.py` but `name`: all eight others (500 R6)."""
    458-    return [path for other, path in FACTORY_BOUND.items() if other != name]
    459-
    --
    606:        pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
    607-        pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),

### Call 18

Command:
    sed -n 300,330p tests/test_evidence_record.py; sed -n 2090,2110p tests/test_evidence_record.py; sed -n 600,625p tests/test_modules.py
Exit: 0
Output:
            pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
            pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
            pytest.param(FACTORY_PY, HOLDING_PY, HOLDING_NAMES, id="holding"),
            pytest.param(FACTORY_PY, MACHINE_PY, MACHINE_NAMES, id="machine_pool"),
            pytest.param(FACTORY_PY, TRAIN_PY, TRAIN_NAMES, id="train"),
            pytest.param(FACTORY_PY, PATCH_PY, PATCH_NAMES, id="patch_round"),
        ],
    )
    def test_the_named_code_lives_in_its_module(script: Path, module: Path, names: set[str]) -> None:
        """R1, R2: each named entry is defined in the module and not in the script, so the module's
        path in `[review] sensitive` names the code."""
        assert module.exists(), f"{module.name} is missing"
        in_script = names & _defined(_tree(script))
        missing = names - _defined(_tree(module))
        assert not in_script, f"{script.name} still defines {sorted(in_script)}"
        assert not missing, f"{module.name} lacks {sorted(missing)}"


    def test_close_push_and_the_lock_live_in_closing() -> None:
        """R1, by its own name."""

### Call 19

Command:
    cd /tmp && which zsh bash; /bin/bash --version | head -1; f=$(mktemp); for sh in /bin/bash /bin/zsh; do : > $f; case $sh in *bash) ps=PIPESTATUS;; *) ps=pipestatus;; esac; cap="{ __sdlc_rc=\$? __sdlc_st=(\"\${$ps[@]}\"); { \\builtin printf %s KEY; \\builtin printf ' %s' \"\${__sdlc_st[@]}\"; \\builtin printf '\\n'; } >> $f || :; (\\builtin exit \"\$__sdlc_rc\"); } 2>/dev/null"; for cmd in "sh -c 'exit 3' | cat" "IFS=,; sh -c 'exit 2' | cat | true" "set -x; false | true" "yes | head -1" "set -e; sh -c 'exit 4' | false"; do word="$cmd
    $cap"; $sh -c "eval $(printf %q "$word") < /dev/null && pwd -P >| /dev/null"; echo "$sh [$cmd] rc=$?"; done; cat $f; done
Exit: 0
Output:
    /bin/bash [set -e; sh -c 'exit 4' | false] rc=1
    KEY 3
    KEY 2
    KEY 1
    KEY 141
    /bin/zsh [sh -c 'exit 3' | cat] rc=0
    /bin/zsh [IFS=,; sh -c 'exit 2' | cat | true] rc=0
    +(eval):1> false
    +(eval):1> true
    +zsh:1> pwd -P
    /bin/zsh [set -x; false | true] rc=0
    y
    /bin/zsh [yes | head -1] rc=0
    /bin/zsh [set -e; sh -c 'exit 4' | false] rc=1
    KEY 3 0
    KEY 2,0,0
    KEY 1 0
    KEY 141 0
    KEY 4 1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/607-piped-runs-count-as-evidence

### Call 20

Command:
    cd /tmp && f=$(mktemp); for sh in /bin/bash /bin/zsh; do : > $f; case $sh in *bash) ps=PIPESTATUS;; *) ps=pipestatus;; esac; cap="{ __sdlc_st=(\"\$?\" \"\${$ps[@]}\"); { \\builtin printf %s KEY; \\builtin printf ' %s' \"\${__sdlc_st[@]:1}\"; \\builtin printf '\\n'; } >> $f || :; (\\builtin exit \"\${__sdlc_st[@]:0:1}\"); } 2>/dev/null"; for cmd in "sh -c 'exit 3' | cat" "IFS=,; sh -c 'exit 2' | cat | true" "set -x; false | true" "yes | head -1" "set -e; sh -c 'exit 4' | false" "setopt KSH_ARRAYS 2>/dev/null; true | sh -c 'exit 5'" "! false | true" "set -u; true | true"; do word="$cmd
    $cap"; $sh -c "eval $(printf %q "$word") < /dev/null && pwd -P >| /dev/null"; echo "$sh [$cmd] rc=$?"; done; cat $f; done 2>&1
Exit: 0
Output:
    /bin/zsh [IFS=,; sh -c 'exit 2' | cat | true] rc=0
    +(eval):1> true
    +(eval):1> false
    +zsh:1> pwd -P
    /bin/zsh [set -x; false | true] rc=0
    y
    /bin/zsh [yes | head -1] rc=0
    /bin/zsh [set -e; sh -c 'exit 4' | false] rc=1
    /bin/zsh [setopt KSH_ARRAYS 2>/dev/null; true | sh -c 'exit 5'] rc=5
    /bin/zsh [! false | true] rc=1
    /bin/zsh [set -u; true | true] rc=0
    KEY 3 0
    KEY 2,0,0
    KEY 1 0
    KEY 141 0
    KEY 4 1
    KEY 0
    KEY 1 0
    KEY 0 0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/607-piped-runs-count-as-evidence

### Call 21

Command:
    /bin/bash -c 'sh -c "exit 3" | cat
    x=("$?" "${PIPESTATUS[@]}"); echo "n=${#x[@]} all=${x[*]}"'; /bin/bash -c 'eval "sh -c \"exit 3\" | cat
    x=(\"\$?\" \"\${PIPESTATUS[@]}\"); echo n=\${#x[@]} \${x[*]}"'; /bin/bash -c 'eval "sh -c \"exit 3\" | cat
    { x=(\"\$?\" \"\${PIPESTATUS[@]}\"); echo n=\${#x[@]} \${x[*]}; } 2>/dev/null"'; /bin/bash -c 'eval "sh -c \"exit 3\" | cat
    { x=(\"\$?\" \"\${PIPESTATUS[@]}\"); echo n=\${#x[@]} \${x[*]}; } "'
Exit: 0
Output:
    n=3 all=0 3 0
    n=3 0 3 0
    n=3 0 3 0
    n=3 0 3 0

### Call 22

Command:
    /bin/bash -c 'x=(0 3 0); printf " %s" "${x[@]:1}"; echo; printf "<%s>" "${x[@]:0:1}"; echo'; /bin/bash -c 'x=(0 3 0); \builtin printf " %s" "${x[@]:1}"; echo'; /bin/zsh -c 'IFS=,; x=("0" "3" "0"); printf " %s" "${x[@]:1}"; echo; setopt KSH_ARRAYS; printf "<%s>" "${x[@]:0:1}"; echo'
Exit: 0
Output:
     3 0
    <0>
     3 0
     3 0
    <0>

### Call 23

Command:
    mkdir -p /tmp/sdlc607 && cat > /tmp/sdlc607/try.py <<'EOF'
    import shlex, subprocess, sys, tempfile, os
    def capture(shell, key, path):
        ps = "pipestatus" if shell.endswith("zsh") else "PIPESTATUS"
        return ("{ __sdlc_stages=(\"$?\" \"${%s[@]}\"); { \\builtin printf %%s %s; "
                "\\builtin printf ' %%s' \"${__sdlc_stages[@]:1}\"; \\builtin printf '\\n'; } >> %s || :; "
                "(\\builtin exit \"${__sdlc_stages[@]:0:1}\"); } 2>/dev/null") % (ps, key, shlex.quote(path))
    cmds = sys.argv[1:]
    for shell in ("/bin/bash", "/bin/zsh"):
        for cmd in cmds:
            f = tempfile.mktemp(); open(f, "w").close()
            cwd = tempfile.mktemp()
            word = cmd + "\n" + capture(shell, "KEY", f)
            for w, tag in ((cmd, "orig"), (word, "capt")):
                script = f"eval {shlex.quote(w)} < /dev/null && pwd -P >| {cwd}"
                d = subprocess.run([shell, "-c", script], capture_output=True)
                cw = open(cwd).read() if os.path.exists(cwd) else None
                if os.path.exists(cwd): os.unlink(cwd)
                print(shell, tag, repr(cmd), d.returncode, d.stdout, d.stderr, cw is not None)
            print("   line:", open(f).read().strip())
    EOF
    python3 /tmp/sdlc607/try.py "sh -c 'exit 3' | cat" "IFS=,; sh -c 'exit 2' | cat | true" "set -x; false | true" "yes | head -1" "set -e; sh -c 'exit 4' | false" "setopt KSH_ARRAYS 2>/dev/null; true | sh -c 'exit 5'" "! false | true" "set -u; true | true" "set -o noclobber; echo a | cat" "echo a | cat # c" "echo a | cat;" "echo a | cat
    exit 3" "cat <<EOF | grep x
    xa
    b
    EOF"
Exit: 0
Output:
    /bin/zsh capt '! false | true' 1 b'' b'' False
       line: KEY 1 0
    /bin/zsh orig 'set -u; true | true' 0 b'' b'' True
    /bin/zsh capt 'set -u; true | true' 0 b'' b'' True
       line: KEY 0 0
    /bin/zsh orig 'set -o noclobber; echo a | cat' 0 b'a\n' b'' True
    /bin/zsh capt 'set -o noclobber; echo a | cat' 0 b'a\n' b'' True
       line: KEY 0 0
    /bin/zsh orig 'echo a | cat # c' 0 b'a\n' b'' True
    /bin/zsh capt 'echo a | cat # c' 0 b'a\n' b'' True
       line: KEY 0 0
    /bin/zsh orig 'echo a | cat;' 0 b'a\n' b'' True
    /bin/zsh capt 'echo a | cat;' 0 b'a\n' b'' True
       line: KEY 0 0
    /bin/zsh orig 'echo a | cat\nexit 3' 3 b'a\n' b'' False
    /bin/zsh capt 'echo a | cat\nexit 3' 3 b'a\n' b'' False
       line:
    /bin/zsh orig 'cat <<EOF | grep x\nxa\nb\nEOF' 0 b'xa\n' b'' True
    /bin/zsh capt 'cat <<EOF | grep x\nxa\nb\nEOF' 0 b'xa\n' b'' True
       line: KEY 0 0

### Call 24

Command:
    /bin/zsh -c $'eval \'set -x; true\' && pwd -P >| /dev/null'; /bin/zsh -c $'eval \'set -x; true\ntrue\' && pwd -P >| /dev/null'; /bin/zsh -c $'eval \'set -x; true;{ true; } 2>/dev/null\' && pwd -P >| /dev/null'; /bin/zsh -c $'eval \'set -x; true\n{ LINENO=$((LINENO-1)); } 2>/dev/null\' && pwd -P >| /dev/null'; echo ---; /bin/zsh -c $'eval \'set -x; true\ntrue\' && echo $LINENO'
Exit: 0
Output:
    +(eval):1> true
    +zsh:1> pwd -P
    +(eval):1> true
    +(eval):2> true
    +zsh:2> pwd -P
    +(eval):1> true
    +zsh:1> pwd -P
    +(eval):1> true
    ---
    +(eval):1> true
    +(eval):2> true
    +zsh:2> echo 2
    2

### Call 25

Command:
    /bin/bash -c $'eval \'set -x; true\ntrue\' && pwd -P >| /dev/null; echo $LINENO'; /bin/bash -c $'PS4=\'+$LINENO> \'; eval \'set -x; true\ntrue\' && pwd -P >| /dev/null'; /bin/bash -c $'PS4=\'+$LINENO> \'; eval \'set -x; true\' && pwd -P >| /dev/null'; /bin/zsh -c $'eval \'set -x; true;{ x=("$?" "${pipestatus[@]}"); } 2>/dev/null\' && pwd -P >| /dev/null'
Exit: 0
Output:
    ++ true
    ++ true
    + pwd -P
    + echo 1
    1
    ++1> true
    ++2> true
    +1> pwd -P
    ++0> true
    +0> pwd -P
    +(eval):1> true
    +zsh:1> pwd -P

### Call 26

Command:
    sed -n 2380,2400p tests/test_machine.py; grep -n "command-run" docs/FEATURES.md; grep -n "Shown, not said\|Per-command slots" plugins/factory/README.md; grep -n "unpiped" plugins/factory/agents/*.md
Exit: 0
Output:
            lines = told.read_text(encoding="utf-8").splitlines()
            told.unlink()
            return dict(line.split("=", 1) for line in lines if "=" in line)

        subprocess.run(factory._agent_shell(_tool("cat README.md")), check=True)
        bare = env()
        assert _command_run(root, "cat README.md") == 0
        free = env()
        for name in (factory.AGENT_SESSION_ENV, "SDLC_CPUS"):
            assert free.get(name) == bare[name], name
        assert free["SDLC_CPUS"] == "77" and factory.MACHINE_HELD not in free
    90:- **`command-run`**: the wrapper each factory session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to, since agents hold per command by default: a Bash call, a heredoc or a `<` redirect included, holds an agent's slot of the ma
    91:- **`command-timeout`**: the `PreToolUse` hook a per-command session is given, which raises a Bash call's own `timeout` by its wait for a slot, changing nothing else and deciding no permission. Specified: `plugins/factory/README.md`. Dep
    494:  it thinks (*Per-command slots*, below); only where that can't be relied on does the session hold its slot whole. The weights are the plugin's; no key sets one. A gate on its fixed weight holds
    552:- **Per-command slots.** Agents hold per command by default: `factory.py agent` starts each
    831:- **Shown, not said.** Every builder report and resolver report ends with `## Evidence`: each
    plugins/factory/agents/builder.md:347:its last run was unpiped and not before a `;`: behind a pipe the exit is the last stage's, and
    plugins/factory/agents/builder.md:348:before a `;` it can't be read. Before citing one whose last run was piped, run it again unpiped
    plugins/factory/agents/resolver.md:75:its last run was unpiped and not before a `;`: behind a pipe the exit is the last stage's, and
    plugins/factory/agents/resolver.md:76:before a `;` it can't be read. Before citing one whose last run was piped, run it again unpiped

### Call 27

Command:
    grep -n "^@pytest\|^def test" tests/test_evidence_record.py | sed -n '1,4p'; grep -n "^import\|^from" tests/test_evidence_record.py tests/test_machine.py | head; tail -30 tests/test_evidence_record.py
Exit: 0
Output:
        assert "isn't one the script wrote" in forged, forged


    @pytest.mark.parametrize("change", ["560", "561"])
    def test_560_and_561_behaviour_checks_pass(tmp_path, change) -> None:
        """563: 560's and 561's round-1 behaviour replies, which cite as list items, and their
        records, read again: no evidence problem, since each session ran its commands."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        reply = folder / "reviews" / "round-1" / "behaviour.md"
        record = folder / "build" / "round-1.behaviour.evidence.md"
        for path, name in ((reply, f"evidence-{change}-behaviour.md"),
                           (record, f"evidence-{change}-behaviour.evidence.md")):  # fmt: skip
            path.parent.mkdir(parents=True, exist_ok=True)
            text = (FIXTURES / name).read_text(encoding="utf-8")
            if path == record:
                factory._vouch(root, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\n")
        assert "- `$ " in reply.read_text(encoding="utf-8"), "the list-item shape"
        assert factory.evidence.evidence_problems(root, folder, reply, "behaviour") == []

### Call 28

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    # ---------------------------------------------------------------- 607: a pipe's stage exits


    def _staged(command: str, exit: int | None, stages: list[int] | None) -> dict:
        """A call of `command` that exited `exit`, its pipe's recorded `stages` (607 R5)."""
        return {**_call(command, exit), "stages": stages}


    def _line(command: str, *exits: int) -> str:
        return " ".join([factory.evidence.stage_key(command), *map(str, exits)])


    @pytest.mark.portable
    def test_stage_key_is_a_short_sha256_of_the_command() -> None:
        """607 R5: the first 16 hex characters of the sha256 of the command's UTF-8."""
        command = "uv run pytest -q | tail -5 # é"
        want = hashlib.sha256(command.encode("utf-8")).hexdigest()[:16]
        assert factory.evidence.stage_key(command) == want


    @pytest.mark.portable
    def test_stage_lines_go_to_the_calls_they_belong_to() -> None:
        """607 R5: each call with an exit takes the first unused line of its command's key, in the
        file's order, when it agrees with the call's exit (the last stage's, or the rightmost non-zero
        one); a disagreeing line, an unclaimed one and a malformed one are no call's, and a call with
        no exit takes none."""
        staged = factory.evidence.staged_calls
        piped, other = "pytest -q | tail -5", "make | cat"
        calls = [_call(piped, 0), _call(piped, 1), _call(other, 0)]
        lines = "\n".join([_line(piped, 1, 0), _line(piped, 0, 1), _line("unrun | x", 0, 0),
                           "nothing here", f"{factory.evidence.stage_key(other)} 0 x",
                           _line(other, 2, 1)]) + "\n"  # fmt: skip
        got = staged(calls, lines)
        assert [c["stages"] for c in got] == [[1, 0], [0, 1], None], "in order; 2 1 disagrees with 0"
        assert [c["command"] for c in got] == [piped, piped, other]
        assert "stages" not in calls[0], "the calls given are left as they were"
        pipefail = staged([_call(piped, 2)], _line(piped, 2, 0) + "\n")
        assert pipefail[0]["stages"] == [2, 0], "the rightmost non-zero agrees, as under pipefail"
        assert staged([_call(piped, 3)], _line(piped, 1, 0) + "\n")[0]["stages"] is None
        later = staged([_call(piped, 1), _call(piped, 0)], _line(piped, 0, 0) + "\n")
        assert [c["stages"] for c in later] == [None, [0, 0]], "a line no earlier call agrees with"
        none = staged([_call(piped, None, why="it ran in the background")], _line(piped, 0, 0))
        assert none[0]["stages"] is None, "a call with no exit takes none"
        assert [c["stages"] for c in staged(calls, "")] == [None, None, None]
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "stage_key or stage_lines" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_evidence_record.py:2645: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_stage_key_is_a_short_sha256_of_the_command
    FAILED tests/test_evidence_record.py::test_stage_lines_go_to_the_calls_they_belong_to
    2 failed, 118 deselected in 3.68s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "stage_key or stage_lines" 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 118 deselected in 0.07s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_stage_lines_go_to_the_calls_they_belong_to 2>&1 | grep -E "assert|Error|passed|failed" | head -5
Exit: 0
Output:
    >       assert [c["stages"] for c in got] == [[1, 0], [0, 1], None], "in order; 2 1 disagrees with 0"
    E       AssertionError: in order; 2 1 disagrees with 0
    E       assert [[1, 0], [0, 1], [2, 1]] == [[1, 0], [0, 1], None]
    tests/test_evidence_record.py:2652: AssertionError
    1 failed in 0.10s

### Call 31

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    @pytest.mark.portable
    def test_a_calls_stages_round_trip_through_the_record() -> None:
        """607 R6: a call with stage exits gets `Stages:` on the line after its `Exit:` line, read
        back as `stages`; a call without them is written as before and read back with `stages` None,
        as is every committed fixture; an output line reading `Stages: …` is output."""
        ev = factory.evidence
        plain = [_call("ls", 0, "Stages: 9 9"), _call("make", None, why="no result came")]
        staged = [_staged("pytest -q | tail -5", 0, [1, 0]), *plain]
        text = ev.evidence_run_text(1, "s-1", "build", staged)
        assert "Exit: 0\nStages: 1 0\nOutput:\n" in text, text
        got = ev.read_evidence_record(text)
        assert [c["stages"] for c in got] == [[1, 0], None, None]
        assert [c["output"] for c in got] == ["", "Stages: 9 9", ""]
        assert ev.evidence_run_text(1, "s-1", "build", staged[1:]) == ev.evidence_run_text(
            1, "s-1", "build", [{k: v for k, v in c.items() if k != "stages"} for c in plain]
        ), "no stages: today's bytes"
        assert "Stages:" not in ev.evidence_run_text(1, "s-1", "build", staged[1:]).replace(
            "    Stages: 9 9", ""
        )
        for record in sorted(FIXTURES.glob("*.evidence.md")):
            calls = ev.read_evidence_record(record.read_text(encoding="utf-8"))
            assert calls and all(c["stages"] is None for c in calls), record.name
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_calls_stages_round_trip_through_the_record 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: ## Run 1
    E
    E         Session: s-1
    E         Task: build
    E

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    old = '''        lines += [f"### Call {i}", "", "Command:", *_indented(call["command"].rstrip("\\n"))]
            lines += [exit_line, "Output:", *_indented("\\n".join(output)), ""]'''
    new = '''        lines += [f"### Call {i}", "", "Command:", *_indented(call["command"].rstrip("\\n"))]
            lines += [exit_line]
            if call.get("stages"):
                lines += [f"{STAGES_FIELD}{' '.join(map(str, call['stages']))}"]
            lines += ["Output:", *_indented("\\n".join(output)), ""]'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''        elif m := RECORD_EXIT_RE.match(line):
                call["exit"] = int(m.group(1)) if m.group(1) is not None else None
                call["why"] = m.group(2)
                field = None'''
    new2 = old2 + '''
            elif m := RECORD_STAGES_RE.match(line):
                call["stages"] = [int(word) for word in m.group(1).split()]
                field = None'''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    old3 = '''            call = {"run": run, "command": [], "exit": None, "why": None, "output": []}'''
    new3 = '''            call = {"run": run, "command": [], "exit": None, "why": None, "stages": None,
                        "output": []}  # fmt: skip'''
    assert s.count(old3) == 1
    s = s.replace(old3, new3)
    old4 = '''RECORD_EXIT_RE = re.compile(r"^Exit: (?:(-?\\d+)|none \\((.*)\\))$")'''
    new4 = old4 + '''
    # A call's final pipeline's stage exits (607 R6), on the line after its `Exit:` line, written only
    # for a call that has them: a record without them is as it was.
    STAGES_FIELD = "Stages: "
    RECORD_STAGES_RE = re.compile(r"^Stages: (-?\\d+(?: -?\\d+)*)$")'''
    assert s.count(old4) == 1
    s = s.replace(old4, new4)
    p.write_text(s)
    EOF
    grep -n "STAGES_FIELD\|RECORD_STAGES_RE\|\"stages\"" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    199:STAGES_FIELD = "Stages: "
    200:RECORD_STAGES_RE = re.compile(r"^Stages: (-?\d+(?: -?\d+)*)$")
    401:        if call.get("stages"):
    402:            lines += [f"{STAGES_FIELD}{' '.join(map(str, call['stages']))}"]
    416:            call = {"run": run, "command": [], "exit": None, "why": None, "stages": None,
    428:        elif m := RECORD_STAGES_RE.match(line):
    429:            call["stages"] = [int(word) for word in m.group(1).split()]
    493:        out.append({**call, "stages": stages})

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    old = '''    it wrote over when it has one (`Replaced:`, 337 R6), and each call's command, its exit
        (`Exit: none (<why>)` when it has none) and its output's last `EVIDENCE_TAIL` lines, each cut
        at `EVIDENCE_WIDTH` characters."""'''
    new = '''    it wrote over when it has one (`Replaced:`, 337 R6), and each call's command, its exit
        (`Exit: none (<why>)` when it has none), its stage exits when it has them (`Stages:`, 607 R6)
        and its output's last `EVIDENCE_TAIL` lines, each cut at `EVIDENCE_WIDTH` characters."""'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    """Every call an evidence record holds, oldest first, as `{"run", "command", "exit", "why",
        "output"}`: the record `evidence_run_text()` writes, read back."""'''
    new = '''    """Every call an evidence record holds, oldest first, as `{"run", "command", "exit", "why",
        "stages", "output"}`: the record `evidence_run_text()` writes, read back, `stages` None for a
        call with no `Stages:` line, every call of a record written before 607 included."""'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_calls_stages_round_trip_through_the_record 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Output:
    1 passed in 0.06s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_calls_stages_round_trip_through_the_record 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Output:
    E       assert [None, None, None] == [[1, 0], None, None]
    E
    E         At index 0 diff: None != [1, 0]

### Call 35

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    def test_a_recorded_stage_exit_judges_its_citation(tmp_path) -> None:
        """607 R7: where a call's stage exits apply, a citation of one stage is judged by that stage's
        exit, and one of several stages in a row, the whole pipe or the whole call included, by the
        first of them; a `! ` citation flips it as ever."""
        red = factory.evidence.CITED_RED_RUN
        pipe, cd_pipe = "pytest -q | tail -5", "cd x && pytest -q | tail -5"
        assert _parted(tmp_path, "pytest -q", [_staged(pipe, 0, [0, 0])]) == []
        for cited, ran in (("pytest -q", pipe), (pipe, pipe), (cd_pipe, cd_pipe),
                           ("pytest -q", cd_pipe), (pipe, cd_pipe)):  # fmt: skip
            found = _parted(tmp_path, cited, [_staged(ran, 0, [1, 0])])
            assert found == [f"build/round-1.md: `{cited}`: {red} 1"], (cited, ran)
        assert _parted(tmp_path, "tail -5", [_staged(pipe, 0, [1, 0])]) == [], "its own stage's 0"
        killed = _parted(tmp_path, "pytest -q", [_staged("pytest -q | head -1", 0, [141, 0])])
        assert killed == [f"build/round-1.md: `pytest -q`: {red} 141"]
        assert _parted(tmp_path, "! grep x f | wc -l", [_staged("grep x f | wc -l", 0, [1, 0])]) == []
        three = "pytest -q | grep FAILED | tail -1"
        assert _parted(tmp_path, "grep FAILED", [_staged(three, 0, [0, 1, 0])]) == [
            f"build/round-1.md: `grep FAILED`: {red} 1"
        ]
        assert _parted(tmp_path, "pytest -q | grep FAILED", [_staged(three, 0, [0, 1, 0])]) == []
        after = "ruff check a.py; pytest -q | tail -5"
        assert _parted(tmp_path, "pytest -q", [_staged(after, 1, [1, 0])]) == [
            f"build/round-1.md: `pytest -q`: {red} 1"
        ], "after `;`, whatever the call's exit"


    def test_stage_exits_dont_apply_where_the_pipe_may_not_have_run_last(tmp_path) -> None:
        """607 R7: a final pipeline after `&&` in a call that exited non-zero, one after `||`, a call
        holding a compound command, a count of stage exits that isn't the pipeline's, and a cited
        command before a `;` are each judged as with no stage exits, still refused."""
        cases = [
            ("make", "pytest -q | tail -5 && make | cat", 1, [0, 1]),
            ("pytest -q", "false || pytest -q | tail -5", 0, [1, 0]),
            ("pytest -q", "for t in a b; do pytest -q $t; done | tail -5", 0, [0, 0]),
            ("pytest -q $t", "for t in a b; do pytest -q $t; done | tail -5", 0, [0, 0]),
            ("pytest -q", "pytest -q | tail -5", 0, [0]),
            ("pytest -q", "pytest -q | tail -5", 0, [0, 0, 0]),
            ("pytest -q", "pytest -q; make | cat", 0, [0, 0]),
        ]
        for cited, ran, exit, stages in cases:
            found = _parted(tmp_path, cited, [_staged(ran, exit, stages)])
            assert found and found == _parted(tmp_path, cited, [_call(ran, exit)]), (ran, found)


    def test_with_no_stages_a_pipe_judges_as_before(tmp_path) -> None:
        """607 R8: a call with no stage exits, as a fallback session's, an older record's or a
        skipped capture's is, is judged as before 607: a piped part is `part-run`, a whole-pipe
        citation takes the call's exit, and a background run and a call kept whole are refused."""
        ev = factory.evidence
        pipe = "pytest -q | tail -3"
        [found] = _parted(tmp_path, "pytest -q", [_call(pipe, 0)])
        assert ev.CITED_PART_RUN in found and factory.mend_causes("builder", [found]) == ["part-run"]
        assert _parted(tmp_path, pipe, [_call(pipe, 0)]) == []
        assert _parted(tmp_path, pipe, [_call(pipe, 1)]) == [f"build/round-1.md: `{pipe}`: "
                                                             f"{ev.CITED_RED_RUN} 1"]  # fmt: skip
        [background] = _parted(tmp_path, "pytest -q", [_call(pipe, None, why="it ran in the background")])
        assert ev.CITED_NO_EXIT in background
        [whole] = _parted(tmp_path, "pytest -q", [_call("pytest -q | tail -3 & wait", 0)])
        assert ev.CITED_PART_RUN in whole, whole
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "recorded_stage_exit or dont_apply or judges_as_before" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    E       assert ['build/round...-o pipefail`'] == []
    E
    E         Left contains one more item: "build/round-1.md: `pytest -q`: it ran only as part of `pytest -q | tail -5`, whose exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"
    E         Use -v to get more diff
    1 failed, 2 passed, 121 deselected in 0.80s

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    old = '''def _run_in(call: dict, text: str, flip: bool) -> Run | None:
        """How `call` ran citation `text` as written (550 R1): it is that command, or, split into its
        parts (`command_parts()`, an echoed exit dropped first), holds it as one or several in a row.
        Several take the exit of the last (`_part_exit()`, `flip` for a `! ` citation's bare command,
        300), told as what was expected only when the call tells the exit of each (550 R7), since one
        before it may have failed or never run; the latest place whose exit is told wins (263). None
        when it ran no such command."""
        ran, cited = (ECHO_EXIT_RE.sub("", t) for t in (call["command"], text))
        if _command_key(ran) == _command_key(cited):
            return call, True, call["exit"], False, flip
        parts, wanted = command_parts(ran), command_parts(cited)
        untold = None
        for last in _rows(parts, wanted):
            if len(wanted) == len(parts):
                return call, True, call["exit"], False, flip
            row = [j for j in range(last - len(wanted) + 1, last) if parts[j + 1][0] != "|"]
            exit = call["exit"]
            told = [None if exit is None else _part_exit(parts, j, exit, flip) for j in [*row, last]]
            known = told[-1]
            if known is not None and (None not in told or _flipped(known, flip)):
                return call, False, known, False, flip
            untold = untold or (call, False, None, _piped(parts, last), flip)
        return untold
    '''
    new = '''# The words that open or close a compound command (607 R7): a call holding a part led by one is
    # never judged by its stage exits, which might be a keyword part's.
    COMPOUND_WORDS = frozenset({"if", "then", "elif", "else", "fi", "case", "esac", "for", "select",
                                "while", "until", "do", "done", "function", "{", "}"})  # fmt: skip


    def _final_stages(parts: list[tuple[str, str]], call: dict) -> tuple[int, list[int]] | None:
        """Where the final pipeline of a call of `parts` starts, and its stage exits, when the call's
        recorded `stages` (607 R6) are that pipeline's (R7): the call holds no compound command
        (`COMPOUND_WORDS`), there is a stage exit for each of the pipeline's stages, and the pipeline
        is known to have run last, being the call's first command or after a `;`, or after `&&` in a
        call that exited 0. None otherwise: the call is judged as one with none."""
        stages, exit = call.get("stages"), call["exit"]
        if not stages or exit is None:
            return None
        if any(text.split()[:1] and text.split()[0] in COMPOUND_WORDS for _, text in parts):
            return None
        first = len(parts) - 1
        while first and parts[first][0] == "|":
            first -= 1
        if len(parts) - first != len(stages):
            return None
        sep = parts[first][0]
        return (first, stages) if sep in ("", ";") or (sep == "&&" and exit == 0) else None


    def _run_in(call: dict, text: str, flip: bool) -> Run | None:
        """How `call` ran citation `text` as written (550 R1): it is that command, or, split into its
        parts (`command_parts()`, an echoed exit dropped first), holds it as one or several in a row.
        Several take the exit of the last (`_part_exit()`, `flip` for a `! ` citation's bare command,
        300), told as what was expected only when the call tells the exit of each (550 R7), since one
        before it may have failed or never run; the latest place whose exit is told wins (263). Where
        the call's stage exits apply (`_final_stages()`, 607 R7), a row ending in its final pipeline
        takes the exit of its first stage there, the whole call that pipeline's first stage's. None
        when it ran no such command."""
        ran, cited = (ECHO_EXIT_RE.sub("", t) for t in (call["command"], text))
        parts = command_parts(ran)
        final = _final_stages(parts, call)
        whole = call["exit"] if final is None else final[1][0]
        if _command_key(ran) == _command_key(cited):
            return call, True, whole, False, flip
        wanted = command_parts(cited)
        untold = None
        for last in _rows(parts, wanted):
            if len(wanted) == len(parts):
                return call, True, whole, False, flip
            start = last - len(wanted) + 1
            row = [j for j in range(start, last) if parts[j + 1][0] != "|"]
            exit = call["exit"]
            told = [None if exit is None else _part_exit(parts, j, exit, flip) for j in [*row, last]]
            staged = final is not None and last >= final[0]
            if staged:
                told[-1] = final[1][max(start, final[0]) - final[0]]
            known = told[-1]
            if known is not None and (None not in told or _flipped(known, flip)):
                return call, False, known, False, flip
            untold = untold or (call, False, None, not staged and _piped(parts, last), flip)
        return untold
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py -k "recorded_stage_exit or dont_apply or judges_as_before" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    3 passed, 121 deselected in 0.83s

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evidence_record.py")
    s = p.read_text()
    old = '''    """263: a cited command run piped into another is refused, the pipeline's exit being its last
        stage's, and the refusal names the pipe and both ways to cite it; after an unconditional
        `set -o pipefail` in the same call, every stage's exit is told by the pipeline's."""
        pytest_ = "uv run --group dev pytest -q tests/test_a.py"
        piped = f"{pytest_} 2>&1 | tail -3"
        assert _parted(tmp_path, pytest_, [_call(piped, 0, "1 failed")]) == [
            f"build/round-1.md: `{pytest_}`: it ran only as part of `{piped}`, whose exit is its "
            "pipe's last stage's: run it unpiped, or after `set -o pipefail`"
        ]'''
    new = '''    """263: a cited command run piped into another is refused, the pipeline's exit being its last
        stage's, and the refusal names the pipe, says its stage exits weren't recorded and to run it
        unpiped, offering no `set -o pipefail` (607 R9); after an unconditional `set -o pipefail` in
        the same call, every stage's exit is still told by the pipeline's, as an older record's."""
        pytest_ = "uv run --group dev pytest -q tests/test_a.py"
        piped = f"{pytest_} 2>&1 | tail -3"
        assert _parted(tmp_path, pytest_, [_call(piped, 0, "1 failed")]) == [
            f"build/round-1.md: `{pytest_}`: it ran only as part of `{piped}`, whose exit is its "
            "pipe's last stage's, and its pipe's stage exits weren't recorded: run it unpiped"
        ]'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''        assert "run it unpiped, or after `set -o pipefail`" in found[0], unsure'''
    new = '''        assert found[0].endswith("stage exits weren't recorded: run it unpiped"), unsure'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -rn "or after \`set -o pipefail\`\|or after .set -o pipefail" tests/ plugins/ docs/ README.md | grep -v "\.evidence\.md" | head
Exit: 0
Output:
    tests/test_evidence_record.py:1119:        "exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"
    plugins/factory/scripts/evidence.py:93:passes a failed pytest, and its refusal says to run it unpiped or after `set -o pipefail`, under
    plugins/factory/scripts/evidence.py:1412:                "unpiped, or after `set -o pipefail`")  # fmt: skip

### Call 38

Command:
    sed -n 1105,1125p tests/test_evidence_record.py
Exit: 0
Output:
    def test_a_cited_part_has_no_better_exit_than_the_call_s(tmp_path) -> None:
        """249: for the builder and the resolver, a cited part passes only where the call's exit is
        that part's: the last stage of the last command after a `;` (any exit), or the last stage of
        any command in an `&&` run after the last `;` or `||` when the call exited 0. A failing
        pytest behind `| tail` is refused, never passed, and the refusal names the pipe (263); any
        other part the call's exit doesn't tell names the `&&` way (259)."""
        hidden = "uv run pytest -q t.py"
        piped = _call(f"{hidden} 2>&1 | tail -4", 0, "1 failed")
        found = _parted(tmp_path, hidden, [piped])
        assert found == [
            f"build/round-1.md: `{hidden}`: it ran only as part of `{hidden} 2>&1 | tail -4`, whose "
            "exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"
        ], found
        for role in ("builder", "resolver"):
            assert _parted(tmp_path, "tail -4", [piped], role) == [], role
        chain = _call("ruff check a.py && ruff format --check a.py && git status --short", 0)
        for cited in ("ruff check a.py", "ruff format --check a.py", "git status --short"):
            assert _parted(tmp_path, cited, [chain]) == [], cited

### Call 39

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "piped_part_says or no_better_exit" 2>&1 | grep -E "passed|failed" ; sed -n 1405,1415p plugins/factory/scripts/evidence.py
Exit: 0
Output:
            pytest behind `| tail` is refused, never passed, and the refusal names the pipe (263); any
            piped = _call(f"{hidden} 2>&1 | tail -4", 0, "1 failed")
    >       assert _parted(tmp_path, pytest_, [_call(piped, 0, "1 failed")]) == [
    2 failed, 122 deselected in 0.36s
                    "doesn't run, else cite a run that started")  # fmt: skip
        if call["exit"] is None:
            return f"{CITED_NO_EXIT} ({why})"
        if known is not None:
            return _flipped(known, flip)
        if piped:
            return (f"{CITED_PART_RUN} `{shown}`, whose exit is its pipe's last stage's: run it "
                    "unpiped, or after `set -o pipefail`")  # fmt: skip
        # `&&` tells a part's exit only when it is 0, which `!` refuses (300).
        join = "" if text.startswith(NEGATED) else ", or join it with `&&`"
        return (f"{CITED_PART_RUN} `{shown}`, whose exit doesn't tell for it: run it on its "

### Call 40

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 58%]
    ....................................................                     [100%]
    124 passed in 8.11s

### Call 41

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    SDLC_CPUS=1

### Call 42

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_recorded_stage_exit_judges_its_citation 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       assert ['build/round...n it unpiped'] == []
    E
    E         Left contains one more item: "build/round-1.md: `pytest -q`: it ran only as part of `pytest -q | tail -5`, whose exit is its pipe's last stage's, and its pipe's stage exits weren't recorded: run it unpiped"

### Call 43

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_evidence_record.py::test_stage_exits_dont_apply_where_the_pipe_may_not_have_run_last 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: ('pytest -q | tail -5 && make | cat', [])
    E           assert ([])
    1 failed in 0.15s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_stage_exits_dont_apply_where_the_pipe_may_not_have_run_last 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    1 passed in 0.62s

### Call 45

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_stage_exits_dont_apply_where_the_pipe_may_not_have_run_last 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: a keyword part is never given a stage's exit
    E       assert ['build/round...run exited 1'] == []
    E

### Call 46

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "dont_apply or recorded_stage or piped_part_says or no_better_exit" 2>&1 | tail -1
Exit: 0
Output:
    4 passed, 120 deselected in 1.35s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_with_no_stages_a_pipe_judges_as_before 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert [] == ['build/round...run exited 1']
    E
    E         Right contains one more item: 'build/round-1.md: `pytest -q | tail -3`: its last run exited 1'

### Call 48

Command:
    grep -on "evidence\.[_A-Za-z]*" plugins/factory/scripts/factory.py | awk -F: '{print $3}' | sort | uniq -c | sort -rn | head -30; grep -n "^def _windows\|^def session_marker" plugins/factory/scripts/factory.py
Exit: 0
Output:
      51
    5764:def session_marker() -> dict[str, str]:
    9547:def _windows() -> bool:

### Call 49

Command:
    grep -o "evidence\.[_A-Za-z]*" plugins/factory/scripts/factory.py | sort | uniq -c | sort -rn | head -30
Exit: 0
Output:
       2 evidence._refused
       2 evidence._redacted
       1 evidence.UNRECORDED
       1 evidence.READ_NOT_RUN
       1 evidence.RAN_NOTHING
       1 evidence.md
       1 evidence.EXIT_CODE_RE
       1 evidence.EVIDENCE_NO_SECTION
       1 evidence.EVIDENCE_NO_RECORD
       1 evidence.EVIDENCE_CITES_NOTHING
       1 evidence.EVIDENCE
       1 evidence.CITED_REFUSED
       1 evidence.CITED_RED_RUN
       1 evidence.CITED_PART_RUN
       1 evidence.CITED_NO_EXIT
       1 evidence.CITED_NEVER_RAN
       1 evidence.CITED_HOOK_REFUSED
       1 evidence.cited_commands
       1 evidence._result_text
       1 evidence._record_evidence

### Call 50

Command:
    sed -n 2335,2378p tests/test_machine.py; grep -n "^ZSH\|shutil.which(\"zsh\")\|which(\"zsh\")" tests/*.py | head
Exit: 0
Output:
            where = tmp_path / f"{name}-cwd"
            script = _tool(command, str(where))
            if name == "bare":
                done = subprocess.run(factory._agent_shell(script)).returncode
            else:
                assert factory.slot_free(script, root, Path())
                done = factory.cmd_command_run(root, NAME, "normal", None, script)
            got = capfd.readouterr()
            seen.append((done, got.out, got.err, where.exists() and where.read_text(encoding="utf-8")))
        assert seen[0] == seen[1] and seen[0][0] == code, seen
        assert seen[1][3] == (False if code else f"{(root / 'src').resolve()}\n")


    def test_a_slot_free_reads_environment(tmp_path, monkeypatch) -> None:
        """560 R6: it keeps the agent-session marker and the session's `SDLC_CPUS`, as a bare run
        would, and is told of no weight held, since it holds none."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.chdir(root)
        told, shell = tmp_path / "env.txt", tmp_path / "bin" / "bash"
        shell.parent.mkdir()

### Call 51

Command:
    tail -5 tests/test_machine.py; grep -n "^import\|^from" tests/test_machine.py
Exit: 0
Output:
        assert factory.measured_overhead(rows, "land_remote") == 5.0
        assert factory.measured_overhead(rows, "bisect_remote") is None
        assert factory.measured_overhead([far("bisect_remote", 1.0)] * 4, "bisect_remote") is None
    3:from it, through the gate queue, and is told its share of the machine in `SDLC_CPUS`."""
    5:from __future__ import annotations
    7:import importlib.util
    8:import inspect
    9:import json
    10:import os
    11:import re
    12:import shlex
    13:import shutil
    14:import subprocess
    15:import sys
    16:import threading
    17:from contextlib import ExitStack, contextmanager, suppress
    18:from datetime import datetime, timedelta
    19:from pathlib import Path
    21:import pytest
    22:from factory_helpers import (

### Call 52

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- 607: a pipe's stage exits.
    # `command-run`, told a session's stage file, runs a Bash call whose final pipeline has two or
    # more stages with a capture after it, in the eval's own word, which appends the pipeline's stage
    # exits to the file and changes nothing the command does.

    STAGE_SHELLS = [
        pytest.param(shutil.which("bash") or "bash", id="bash"),
        pytest.param(
            shutil.which("zsh") or "zsh",
            id="zsh",
            marks=pytest.mark.skipif(shutil.which("zsh") is None, reason="no zsh installed"),
        ),
    ]


    def _stage_file(tmp_path: Path) -> Path:
        """An empty stage file, as `_claude()` makes one (607 R4)."""
        stages = tmp_path / "stages.txt"
        stages.write_text("", encoding="utf-8", newline="\n")
        return stages


    def _staged_run(root: Path, script: str, stages: Path | None, log: Path | None = None) -> int:
        folder = root / ".sdlc" / "work" / NAME
        return factory.cmd_command_run(root, NAME, "normal", folder, script, log, stages)


    @pytest.mark.parametrize("shell", STAGE_SHELLS)
    def test_a_piped_call_records_its_stage_exits(tmp_path, monkeypatch, capfd, shell) -> None:
        """607 R1: a Bash call whose final pipeline has two stages writes one line, its command's key
        and each stage's exit, a red producer's behind a green `cat` included (`(exit 3)` would be a
        subshell the split keeps whole, so `sh -c` stands in); a slot-free piped read writes its line
        too; the call's own output and exit come through."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setenv("CLAUDE_CODE_SHELL", shell)
        monkeypatch.chdir(root)
        stages = _stage_file(tmp_path)
        red = "sh -c 'echo out; exit 3' | cat"
        assert _staged_run(root, _tool(red), stages) == 0
        assert capfd.readouterr().out == "out\n"
        read = "cat README.md | head -1"
        assert factory.slot_free(_tool(read), root, Path())
        assert _staged_run(root, _tool(read), stages) == 0
        key = factory.evidence.stage_key
        assert stages.read_text(encoding="utf-8") == f"{key(red)} 3 0\n{key(read)} 0 0\n"


    NO_STAGE_LINE = [
        "echo a & echo b",
        "echo a | cat &&",
        "echo a; echo b",
        "echo a |& cat",
        "echo a | cat \\",
        "trap 'echo x' EXIT; echo a | cat",
        "echo a | cat # a comment",
        "cat <<'EOF' | grep a\na\nEOF",
        "for x in a; do echo $x; done | cat",
        "echo a",
    ]


    @pytest.mark.parametrize("shell", STAGE_SHELLS)
    def test_no_stage_line_for_a_shape_it_cant_read(tmp_path, monkeypatch, capfd, shell) -> None:
        """607 R1: a call the evidence split keeps whole (a background `&`, a trailing `&&`, a `|&`),
        a final pipeline of one stage, a command a capture can't follow on its own line (a trailing
        backslash, a trailing comment, a heredoc's closing line) or that holds `trap` or a compound
        command, a script that is no Bash call, and a run told no stage file each write no line and
        run the script exactly as handed."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setenv("CLAUDE_CODE_SHELL", shell)
        monkeypatch.chdir(root)
        stages = _stage_file(tmp_path)
        handed = []
        real = factory._agent_shell

        def shell_of(script: str) -> list[str]:
            handed.append(script)
            return real(script)

        monkeypatch.setattr(factory, "_agent_shell", shell_of)
        scripts = [_tool(command, redirect="<<" not in command) for command in NO_STAGE_LINE]
        for script in [*scripts, "echo a | cat"]:
            _staged_run(root, script, stages)
        _staged_run(root, _tool("echo a | cat"), None)
        assert stages.read_text(encoding="utf-8") == ""
        assert handed == [*scripts, "echo a | cat", _tool("echo a | cat")]
        capfd.readouterr()


    STAGED_ALIKE = [
        "echo plain",
        "echo a | cat",
        "sh -c 'echo out; echo err >&2; exit 3' | cat",
        "yes | head -1",
        "printf 'a\\nb\\n' | grep -q a",
        "cat <<'EOF' | grep b\na\nb\nEOF",
        "set -u; echo a | cat",
        "set -e; sh -c 'exit 4' | cat",
        "set -e; echo a | false",
        "set -x; echo a | cat",
        "set -o noclobber; echo a | cat",
        "echo a | cat # done",
        "echo a | cat;",
        "echo a | cat; exit 3",
        "IFS=,; sh -c 'exit 2' | cat | cat",
        "! echo a | grep -q b",
    ]


    @pytest.mark.parametrize("shell", STAGE_SHELLS)
    @pytest.mark.parametrize("command", STAGED_ALIKE)
    def test_a_staged_command_behaves_as_it_would(tmp_path, monkeypatch, capfd, shell, command) -> None:
        """607 R2: run through `command-run` with a stage file, and through `_agent_shell()` with the
        script unchanged, each command gives the same stdout and stderr bytes, the same exit and the
        same cwd file, in bash and in zsh; `command-run` sets no shell option."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setenv("CLAUDE_CODE_SHELL", shell)
        monkeypatch.chdir(root)
        stages = _stage_file(tmp_path)
        seen = []
        for name in ("bare", "staged"):
            where = tmp_path / f"{name}-cwd"
            script = _tool(command, str(where), redirect="<<" not in command)
            capfd.readouterr()
            if name == "bare":
                done = subprocess.run(factory._agent_shell(script)).returncode
                done = 128 - done if done < 0 else done
            else:
                done = _staged_run(root, script, stages)
            got = capfd.readouterr()
            seen.append((done, got.out, got.err, where.exists() and where.read_text(encoding="utf-8")))
        assert seen[0] == seen[1], seen


    def test_what_command_run_decides_reads_the_script_as_handed(
        tmp_path, monkeypatch, capfd
    ) -> None:
        """607 R3: a slot-free piped read stays slot-free, noted once in the log, holding nothing,
        and a piped `pytest` is still sized `suite`: each decided from the script as handed, never
        the one with the capture."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.chdir(root)
        stages, log = _stage_file(tmp_path), tmp_path / "log.txt"
        read = _tool("cat README.md | head -1")
        assert _staged_run(root, read, stages, log) == 0
        assert len(log.read_text(encoding="utf-8").splitlines()) == 1
        use = root / ".sdlc" / "work" / NAME / factory.run_records.MACHINE_USE
        assert not use.exists(), "slot-free: no hold, so no use row"
        sized = []
        monkeypatch.setattr(factory, "command_kind",
                            lambda script, remote=False: sized.append(script) or "suite")  # fmt: skip
        piped = _tool("uv run pytest -q --version | tail -1")
        _staged_run(root, piped, stages, log)
        assert sized and set(sized) == {piped}, sized
        assert json.loads(use.read_text(encoding="utf-8").splitlines()[-1])["size"] == "suite"
        capfd.readouterr()
    EOF
    grep -n '"size"' plugins/factory/scripts/machine_pool.py | head -3; ls tests/ | head -0
Exit: 1
Output:
    343:                                    **({"size": size} if size else {}),
    382:            key = (old.get("step"), old.get("level"), old.get("size"), old.get("scope"))
    856:                and row.get("size") in sizes):  # fmt: skip
    head: illegal line count -- 0

### Call 53

Command:
    grep -n "README" tests/factory_helpers.py | head -5; uv run --group dev pytest -q tests/test_machine.py -k "stage_exits or stage_line or behaves_as_it_would or reads_the_script_as_handed" 2>&1 | tail -8
Exit: 0
Output:
    113:    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    FAILED tests/test_machine.py::test_a_staged_command_behaves_as_it_would[echo a | cat; exit 3-bash]
    FAILED tests/test_machine.py::test_a_staged_command_behaves_as_it_would[echo a | cat; exit 3-zsh]
    FAILED tests/test_machine.py::test_a_staged_command_behaves_as_it_would[IFS=,; sh -c 'exit 2' | cat | cat-bash]
    FAILED tests/test_machine.py::test_a_staged_command_behaves_as_it_would[IFS=,; sh -c 'exit 2' | cat | cat-zsh]
    FAILED tests/test_machine.py::test_a_staged_command_behaves_as_it_would[! echo a | grep -q b-bash]
    FAILED tests/test_machine.py::test_a_staged_command_behaves_as_it_would[! echo a | grep -q b-zsh]
    FAILED tests/test_machine.py::test_what_command_run_decides_reads_the_script_as_handed
    37 failed, 550 deselected in 9.47s

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()

    old = '''def tool_command(script: str) -> str | None:
        """The agent's own command in a Bash tool's `script` (`BASH_TOOL_RE`), or None unless what
        follows its first `eval` is exactly one word, an optional `< /dev/null` and
        `&& pwd -P >| <file>`, the file one plain path the shell expands nothing in (560 R5). A
        `ValueError` for a quote left open. Pure."""
        at = re.search(r"(?:^|\\s)(eval\\s.*)", script, re.S)
        text = at.group(1).rstrip() if at else ""
        words = shlex.split(text)
        if words[2:4] == ["<", "/dev/null"]:
            del words[2:4]
        if len(words) != 7 or [words[0], *words[2:6]] != ["eval", "&&", "pwd", "-P", ">|"]:
            return None
        return words[1] if text.endswith(f" {shlex.quote(words[6])}") else None
    '''
    new = '''def _tool_parts(script: str) -> tuple[str, str, bool, str] | None:
        """A Bash tool's `script` (`BASH_TOOL_RE`) as `(before, command, stdin, cwd_file)`: the text
        before its first `eval`, the agent's own command, whether a ` < /dev/null` follows it, and
        the file `pwd -P` is written to; None unless what follows that `eval` is exactly one word, an
        optional `< /dev/null` and `&& pwd -P >| <file>`, the file one plain path the shell expands
        nothing in (560 R5). A `ValueError` for a quote left open. Pure."""
        at = re.search(r"(?:^|\\s)(eval\\s.*)", script, re.S)
        text = at.group(1).rstrip() if at else ""
        words = shlex.split(text)
        stdin = words[2:4] == ["<", "/dev/null"]
        if stdin:
            del words[2:4]
        if len(words) != 7 or [words[0], *words[2:6]] != ["eval", "&&", "pwd", "-P", ">|"]:
            return None
        if not text.endswith(f" {shlex.quote(words[6])}"):
            return None
        return script[: at.start(1)], words[1], stdin, words[6]


    def tool_command(script: str) -> str | None:
        """The agent's own command in a Bash tool's `script` (`_tool_parts()`), or None. A
        `ValueError` for a quote left open. Pure."""
        told = _tool_parts(script)
        return told[1] if told else None


    def staged_script(script: str, shell: str, stages: Path) -> str:
        """`script`, a Bash tool's, with a capture of its command's final pipeline's stage exits
        after the command, in the eval's own word (607 R1): one brace group, joined on the command's
        last line (`evidence.capture_joiner()`), that reads `$?` and the stage exits (`PIPESTATUS`,
        zsh's `pipestatus` when `shell` is zsh) in one assignment, appends
        `<evidence.stage_key()> <exit> …` to the file `stages`, and gives back the command's exit,
        its own stderr, `set -x`'s trace of it included, sent to /dev/null. Nothing else in the
        script moves: the text before the `eval` is kept and its ending rebuilt from its own parse
        (`_tool_parts()`). `script` itself when no capture can follow its command, or the script
        won't parse. Pure."""
        try:
            told = _tool_parts(script)
        except ValueError:
            return script
        joiner = evidence.capture_joiner(told[1]) if told else None
        if told is None or joiner is None:
            return script
        before, command, stdin, cwd_file = told
        status = "pipestatus" if PurePosixPath(shell).name == "zsh" else "PIPESTATUS"
        key, path = evidence.stage_key(command), shlex.quote(str(stages))
        capture = (
            f'{{ __sdlc_stages=("$?" "${{{status}[@]}}"); '
            f"{{ \\\\builtin printf %s {key}; "
            "\\\\builtin printf ' %s' \\"${__sdlc_stages[@]:1}\\"; \\\\builtin printf '\\\\n'; } "
            f">> {path} || :; "
            '(\\\\builtin exit "${__sdlc_stages[@]:0:1}"); } 2>/dev/null'
        )
        word = shlex.quote(f"{command}{joiner}{capture}")
        rest = " < /dev/null" if stdin else ""
        return f"{before}eval {word}{rest} && pwd -P >| {shlex.quote(cwd_file)}"
    '''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''@memo_call
    def cmd_command_run(
        root: Path, change: str, level: str, record: Path | None, command: str,
        log: Path | None = None,
    ) -> int:  # fmt: skip'''
    new = '''@memo_call
    def cmd_command_run(
        root: Path, change: str, level: str, record: Path | None, command: str,
        log: Path | None = None, stages: Path | None = None,
    ) -> int:  # fmt: skip'''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''    `COMMAND_BUSY_EXIT` (R7). A script that is no Bash call runs unheld and unnoted
        (`_run_unheld()`)."""
        bash = BASH_TOOL_RE.search(command) is not None
        if bash and log is not None:
            with suppress(OSError), log.open("a", encoding="utf-8", newline="\\n") as f:
                f.write(f"{_utc_now()}\\n")
        if not bash or slot_free(command, root, Path()):
            try:
                return _run_unheld(command)'''
    new = '''    `COMMAND_BUSY_EXIT` (R7). A script that is no Bash call runs unheld and unnoted
        (`_run_unheld()`). Told the session's `stages` file, a Bash call, slot-free or held, runs
        with a capture of its final pipeline's stage exits (`staged_script()`, 607 R1); all the rest
        is decided from `command` as handed (R3)."""
        bash = BASH_TOOL_RE.search(command) is not None
        if bash and log is not None:
            with suppress(OSError), log.open("a", encoding="utf-8", newline="\\n") as f:
                f.write(f"{_utc_now()}\\n")
        run = command
        if bash and stages is not None and stages.is_file():
            run = staged_script(command, _agent_shell("")[0], stages)
        if not bash or slot_free(command, root, Path()):
            try:
                return _run_unheld(run)'''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''                done = subprocess.run(
                        _agent_shell(command),
                        env={**child_env(machine_pool.machine_share(weight, machine["slots"])),'''
    new = '''                done = subprocess.run(
                        _agent_shell(run),
                        env={**child_env(machine_pool.machine_share(weight, machine["slots"])),'''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''    arg("--log", help="the session's log of its Bash calls, which the audit reads"),
        arg("command", nargs="+", help="the script Claude Code hands its shell prefix"),
    )
    def cli_command_run(root: Path, args) -> int:
        record = Path(args.record) if args.record else None
        log = Path(args.log) if args.log else None
        script = args.command[0] if len(args.command) == 1 else shlex.join(args.command)
        return cmd_command_run(Path(args.root), args.change, args.level, record, script, log)'''
    new = '''    arg("--log", help="the session's log of its Bash calls, which the audit reads"),
        arg("--stages", help="the session's stage file, each piped call's stage exits (607)"),
        arg("command", nargs="+", help="the script Claude Code hands its shell prefix"),
    )
    def cli_command_run(root: Path, args) -> int:
        record = Path(args.record) if args.record else None
        log = Path(args.log) if args.log else None
        stages = Path(args.stages) if args.stages else None
        script = args.command[0] if len(args.command) == 1 else shlex.join(args.command)
        return cmd_command_run(Path(args.root), args.change, args.level, record, script, log, stages)'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "stage_exits or stage_line or behaves_as_it_would or reads_the_script_as_handed" 2>&1 | tail -8
Exit: 0
Output:
    ----------------------------- Captured stderr call -----------------------------
    error: Failed to spawn: pytest
      cause: No such file or directory (os error 2)
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_no_stage_line_for_a_shape_it_cant_read[bash]
    FAILED tests/test_machine.py::test_no_stage_line_for_a_shape_it_cant_read[zsh]
    FAILED tests/test_machine.py::test_what_command_run_decides_reads_the_script_as_handed
    3 failed, 34 passed, 550 deselected in 3.53s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "stage_line_for_a_shape_it_cant_read and bash or reads_the_script_as_handed" 2>&1 | grep -E "^E  " | head -12
Exit: 0
Output:
    E       assert ['', "eval 'e...ev/null", ...] == ["eval 'echo ...ev/null', ...]
    E
    E         At index 0 diff: '' != "eval 'echo a & echo b' < /dev/null && pwd -P >| /dev/null"
    E         Left contains 10 more items, first extra item: ''
    E         Use -v to get more diff
    E       KeyError: 'size'

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    `[commands]`, which go through `_sh()`."""
        for name in ("CLAUDE_CODE_SHELL", "SHELL"):
            given = os.environ.get(name) or ""
            if PurePosixPath(given).name in ("bash", "zsh"):
                return [given, "-c", command]
        return ["bash", "-c", command]
    '''
    new = '''    `[commands]`, which go through `_sh()`."""
        return [_agent_shell_path(), "-c", command]


    def _agent_shell_path() -> str:
        """The shell `_agent_shell()` runs a script in: `CLAUDE_CODE_SHELL`, else `SHELL`, each only
        when it is bash or zsh, else `bash`."""
        for name in ("CLAUDE_CODE_SHELL", "SHELL"):
            given = os.environ.get(name) or ""
            if PurePosixPath(given).name in ("bash", "zsh"):
                return given
        return "bash"
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''        run = staged_script(command, _agent_shell("")[0], stages)'''
    new = '''        run = staged_script(command, _agent_shell_path(), stages)'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)

    p = Path("tests/test_machine.py")
    s = p.read_text()
    old = '''    sized = []
        monkeypatch.setattr(factory, "command_kind",
                            lambda script, remote=False: sized.append(script) or "suite")  # fmt: skip
        piped = _tool("uv run pytest -q --version | tail -1")
        _staged_run(root, piped, stages, log)
        assert sized and set(sized) == {piped}, sized
        assert json.loads(use.read_text(encoding="utf-8").splitlines()[-1])["size"] == "suite"
        capfd.readouterr()'''
    new = '''    sized = []
        real = factory.command_kind

        def kind(script: str, remote: bool = False) -> str:
            sized.append((script, real(script, remote)))
            return sized[-1][1]

        monkeypatch.setattr(factory, "command_kind", kind)
        piped = _tool("pytest -q | tail -1")
        _staged_run(root, piped, stages, log)
        assert sized and {script for script, _ in sized} == {piped}, sized
        assert sized[0][1] == "suite"
        assert stages.read_text(encoding="utf-8").count("\\n") == 2, "both ran with the capture"
        capfd.readouterr()'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "stage_exits or stage_line or behaves_as_it_would or reads_the_script_as_handed or bash_tools_shell" 2>&1 | tail -3
Exit: 0
Output:
    ...........................................                              [100%]
    43 passed, 544 deselected in 3.62s

### Call 57

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    sys.path.insert(0, "tests")
    from factory_helpers import factory
    s = "source /snap 2>/dev/null || true && eval 'pytest -q | tail -5' < /dev/null && pwd -P >| /tmp/cwd-x"
    print(factory.staged_script(s, "/bin/zsh", Path("/tmp/st ages.txt")))
    print(factory.staged_script(s.replace(" < /dev/null", ""), "/bin/bash", Path("/tmp/s.txt")))
    EOF
Exit: 0
Output:
    source /snap 2>/dev/null || true && eval 'pytest -q | tail -5;{ __sdlc_stages=("$?" "${pipestatus[@]}"); { \builtin printf %s 61822426f62513d7; \builtin printf '"'"' %s'"'"' "${__sdlc_stages[@]:1}"; \builtin printf '"'"'\n'"'"'; } >> '"'"'/
    source /snap 2>/dev/null || true && eval 'pytest -q | tail -5;{ __sdlc_stages=("$?" "${PIPESTATUS[@]}"); { \builtin printf %s 61822426f62513d7; \builtin printf '"'"' %s'"'"' "${__sdlc_stages[@]:1}"; \builtin printf '"'"'\n'"'"'; } >> /tmp/s

### Call 58

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "test_a_piped_call_records_its_stage_exits" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert '' == 'dfc23cb49336...97509c8 0 0\n'
    E
    E         - dfc23cb493369a53 3 0
    E         - 90d7286d497509c8 0 0

### Call 59

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "behaves_as_it_would" 2>&1 | grep -E "^FAILED|passed|failed" | head -6
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_staged_command_behaves_as_it_would[set -x; echo a | cat-zsh]
    1 failed, 31 passed, 555 deselected in 2.85s

### Call 60

Command:
    grep -n "    size = command_kind(command)" plugins/factory/scripts/factory.py
Exit: 0
Output:
    10195:    size = command_kind(command)

### Call 61

Command:
    uv run --group dev pytest -q tests/test_machine.py::test_what_command_run_decides_reads_the_script_as_handed 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: [('eval \'pytest -q | tail -1;{ __sdlc_stages=("$?" "${pipestatus[@]}"); { \\builtin printf %s dab95c9aac21b78e; \\bui...dev/null && pwd -P >| /dev/null', 'suite'), ("eval 'pytest -q | tail -1' < /dev/null && pwd -P
    E       assert ([('eval \'pytest -q | tail -1;{ __sdlc_stages=("$?" "${pipestatus[@]}"); { \\builtin printf %s dab95c9aac21b78e; \\bui...dev/null && pwd -P >| /dev/null', 'suite'), ("eval 'pytest -q | tail -1' < /dev/null && pwd -P >| /dev/
    E

### Call 62

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "stage_line_for_a_shape and bash" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       assert ["eval 'echo ...ev/null', ...] == ["eval 'echo ...ev/null', ...]
    E
    E         At index 6 diff: 'eval \'echo a | cat # a comment;{ __sdlc_stages=("$?" "${PIPESTATUS[@]}"); { \\builtin printf %s 9b17d7b694600863; \\builtin printf \'"\'"\' %s\'"\'"\' "${__sdlc_stages[@]:1}"; \\builtin printf \'"\'"\'\\n\'"\'"\
    E         Use -v to get more diff

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    old = '''    parts, why = _split(command)
        first = len(parts) - 1
        while first and parts[first][0] == "|":
            first -= 1
        if why or len(parts) - first < 2 or "trap" in command.lower():
            return None
        if any(text.split()[:1] and text.split()[0] in COMPOUND_WORDS for _, text in parts):
            return None
        if (len(command) - len(command.rstrip("\\\\"))) % 2:'''
    new = '''    parts, why = _split(command)
        if why or len(parts) - _final_start(parts) < 2 or "trap" in command.lower():
            return None
        if _compound(parts) or (len(command) - len(command.rstrip("\\\\"))) % 2:'''
    assert s.count(old) == 1, 1; s = s.replace(old, new)
    old = '''    if any(text.split()[:1] and text.split()[0] in COMPOUND_WORDS for _, text in parts):
            return None
        first = len(parts) - 1
        while first and parts[first][0] == "|":
            first -= 1
        if len(parts) - first != len(stages):'''
    new = '''    first = _final_start(parts)
        if _compound(parts) or len(parts) - first != len(stages):'''
    assert s.count(old) == 1, 2; s = s.replace(old, new)
    old = '''def _final_stages(parts'''
    new = '''def _final_start(parts: list[tuple[str, str]]) -> int:
        """Where a call's final pipeline starts among its `parts`: after the last separator that
        isn't `|` (607 R1)."""
        first = len(parts) - 1
        while first and parts[first][0] == "|":
            first -= 1
        return first


    def _compound(parts: list[tuple[str, str]]) -> bool:
        """Whether any of a call's `parts` is led by a compound command's word (`COMPOUND_WORDS`)."""
        return any(text.split()[:1] and text.split()[0] in COMPOUND_WORDS for _, text in parts)


    def _final_stages(parts'''
    assert s.count(old) == 1, 3; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py tests/test_evidence_record.py -k "stage or behaves_as_it_would or reads_the_script_as_handed or piped_part or no_better_exit or judges_as_before" 2>&1 | tail -2
Exit: 0
Output:
    ...............................................                          [100%]
    47 passed, 664 deselected in 4.95s

### Call 64

Command:
    grep -n "^def _wrapper_log" -A8 tests/test_machine.py
Exit: 0
Output:
    3293:def _wrapper_log(env: dict) -> Path:
    3294-    """The log the session's wrapper, named in `env`, has `command-run` write."""
    3295-    text = Path(env[factory.SHELL_PREFIX_ENV]).read_text(encoding="utf-8")
    3296-    words = shlex.split(text.splitlines()[1])
    3297-    return Path(words[words.index("--log") + 1])
    3298-
    3299-
    3300-def _audited(root: Path, capsys, monkeypatch, short: int) -> dict:
    3301-    """Run a build whose session streams the fixture, its wrapper having noted every call that ran

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    old = '''    assert Path(named["--log"]).parent == _common(root)
        assert not prefix.exists() and not Path(named["--log"]).exists()
    '''
    new = '''    assert Path(named["--log"]).parent == _common(root)
        assert not prefix.exists() and not Path(named["--log"]).exists()
        stages = Path(named["--stages"])
        assert stages.parent == _common(root) and not stages.exists(), "607 R4"
        key = factory.COMMAND_PREFIX_RE.match(prefix.name) and prefix.name.split("-")[-1][:-3]
        assert stages.name == factory.COMMAND_STAGES.format(key)
        assert Path(named["--log"]).name == factory.COMMAND_LOG.format(key)
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    s += '''

    def _stages_of(env: dict) -> Path:
        """The stage file the session's wrapper, named in `env`, has `command-run` write (607 R4)."""
        text = Path(env[factory.SHELL_PREFIX_ENV]).read_text(encoding="utf-8")
        words = shlex.split(text.splitlines()[1])
        return Path(words[words.index("--stages") + 1])


    def _piped_stream(command: str, exit: int) -> str:
        """A stream-json session that ran one Bash call of `command`, which exited `exit`."""
        use = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": command}}
        result = {"type": "tool_result", "tool_use_id": "toolu_1",
                  "content": "ok" if not exit else f"Exit code {exit}\\nfailed",
                  "is_error": bool(exit)}  # fmt: skip
        events = [
            {"type": "assistant", "message": {"content": [use]}},
            {"type": "user", "message": {"content": [result]}},
            {"type": "assistant", "message": {"content": [{"type": "text", "text": "Done."}]}},
            {"type": "result", "subtype": "success", "is_error": False, "result": "Done."},
        ]
        return "".join(json.dumps(e) + "\\n" for e in events)


    @pytest.mark.parametrize("ending", ["ok", "failed", "timeout"])
    def test_no_stage_file_is_left_after_a_session(tmp_path, monkeypatch, slots_on, ending) -> None:
        """607 R4: a per-command session's stage file is there, empty, while it runs, and gone once
        it ends, whether it succeeds, fails or times out; a session that succeeds gives back its calls
        with the stage exits the file held for them."""
        root = _pool(tmp_path, monkeypatch)
        command = "pytest -q | tail -5"
        seen = {}
        real = factory.subprocess.run

        def run(argv, *a, **k):
            if argv[0] != "claude":
                return real(argv, *a, **k)
            stages = _stages_of(k["env"])
            seen["empty"] = stages.read_text(encoding="utf-8") == ""
            stages.write_text(f"{factory.evidence.stage_key(command)} 1 0\\n", encoding="utf-8")
            if ending == "timeout":
                raise subprocess.TimeoutExpired(argv, 1)
            return subprocess.CompletedProcess(argv, ending != "ok", _piped_stream(command, 0), "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
            code, _, _, _, calls = factory._claude(["claude", "-p", "x"], root)
        assert seen["empty"]
        assert list(_common(root).glob("sdlc-factory-command-stages-*")) == []
        assert list(_common(root).glob("sdlc-factory-command-*")) == []
        if ending == "timeout":
            assert code == 124 and calls is None
        else:
            assert [c["stages"] for c in calls] == [[1, 0]], calls


    def test_a_fallback_session_has_no_stage_file(tmp_path, monkeypatch) -> None:
        """607 R4: under the fallback the session has no wrapper and no stage file, and its calls
        carry no stage exits."""
        root = _pool(tmp_path, monkeypatch)
        calls = _real_session(monkeypatch, stdout=_piped_stream("pytest -q | tail -5", 0))
        with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
            *_, ran = factory._claude(["claude", "-p", "x"], root)
        assert factory.SHELL_PREFIX_ENV not in calls[0]["env"]
        assert [c["stages"] for c in ran] == [None]
        assert list(_common(root).glob("sdlc-factory-command-stages-*")) == []
    '''
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "no_stage_file_is_left or fallback_session_has_no_stage or given_its_command_wrapper" 2>&1 | tail -8
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_session_is_given_its_command_wrapper_as_its_shell_prefix[normal]
    FAILED tests/test_machine.py::test_a_session_is_given_its_command_wrapper_as_its_shell_prefix[land]
    FAILED tests/test_machine.py::test_no_stage_file_is_left_after_a_session[ok]
    FAILED tests/test_machine.py::test_no_stage_file_is_left_after_a_session[failed]
    FAILED tests/test_machine.py::test_no_stage_file_is_left_after_a_session[timeout]
    FAILED tests/test_machine.py::test_a_fallback_session_has_no_stage_file - Key...
    6 failed, 585 deselected in 1.42s

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''    slots = load_config(cwd)[0]["machine"]["slots"]
        plan = AGENT_HOLD.get("commands")
        log = prefix = hook = None
        if plan is not None:
            key = uuid.uuid4().hex
            log = plan["where"] / COMMAND_LOG.format(key)
            prefix = plan["where"] / COMMAND_PREFIX.format(key)
            hook = plan["where"] / COMMAND_TIMEOUT_HOOK.format(key)
            timeouts = bash_timeouts()
            try:
                prefix.write_text(command_prefix(plan, log), encoding="utf-8", newline="\\n")
                prefix.chmod(0o700)
                hook.write_text(command_timeout_hook(int(timeouts["BASH_MAX_TIMEOUT_MS"])),
                                encoding="utf-8", newline="\\n")  # fmt: skip
                hook.chmod(0o700)
            except OSError as e:
                for made in (prefix, hook):
                    with suppress(OSError):
                        made.unlink(missing_ok=True)
                return 127, [], f"the session's command wrapper couldn't be written: {e}", None, None'''
    new = '''    slots = load_config(cwd)[0]["machine"]["slots"]
        plan = AGENT_HOLD.get("commands")
        log = prefix = hook = stages = None
        staged = ""
        if plan is not None:
            key = uuid.uuid4().hex
            log = plan["where"] / COMMAND_LOG.format(key)
            prefix = plan["where"] / COMMAND_PREFIX.format(key)
            hook = plan["where"] / COMMAND_TIMEOUT_HOOK.format(key)
            stages = plan["where"] / COMMAND_STAGES.format(key)
            timeouts = bash_timeouts()
            try:
                # Made empty first (607 R4): zsh's `NO_CLOBBER` refuses `>>` to a file not there.
                stages.write_text("", encoding="utf-8", newline="\\n")
                prefix.write_text(command_prefix(plan, log, stages), encoding="utf-8", newline="\\n")
                prefix.chmod(0o700)
                hook.write_text(command_timeout_hook(int(timeouts["BASH_MAX_TIMEOUT_MS"])),
                                encoding="utf-8", newline="\\n")  # fmt: skip
                hook.chmod(0o700)
            except OSError as e:
                for made in (prefix, hook, stages):
                    with suppress(OSError):
                        made.unlink(missing_ok=True)
                return 127, [], f"the session's command wrapper couldn't be written: {e}", None, None'''
    assert s.count(old) == 1, 1; s = s.replace(old, new)
    old = '''            with suppress(OSError):
                    prefix.unlink(missing_ok=True)
                with suppress(OSError):
                    hook.unlink(missing_ok=True)
        replies, results = _stream(done.stdout or "")
        figures = _figures(results)
        calls = evidence.session_calls(done.stdout or "")'''
    new = '''            with suppress(OSError):
                    prefix.unlink(missing_ok=True)
                with suppress(OSError):
                    hook.unlink(missing_ok=True)
                with suppress(OSError, UnicodeDecodeError):
                    staged = stages.read_text(encoding="utf-8")
                with suppress(OSError):
                    stages.unlink(missing_ok=True)
        replies, results = _stream(done.stdout or "")
        figures = _figures(results)
        calls = evidence.session_calls(done.stdout or "")
        calls = None if calls is None else evidence.staged_calls(calls, staged)'''
    assert s.count(old) == 1, 2; s = s.replace(old, new)
    old = '''    Once it ends, its stream is audited (`command_audit()`, R11), the note left in
        `AGENT_HOLD["note"]`, and its wrappers and log are removed. Under the fallback, its'''
    new = '''    Once it ends, its stream is audited (`command_audit()`, R11), the note left in
        `AGENT_HOLD["note"]`, and its wrappers and log are removed, and so is its stage file
        (`COMMAND_STAGES`, 607 R4), made empty before it starts and read once it ends, so its calls
        carry the stage exits `command-run` wrote for them (`evidence.staged_calls()`); a fallback
        session's carry none. Under the fallback, its'''
    assert s.count(old) == 1, 3; s = s.replace(old, new)
    old = '''# Each session's wrapper, the executable `CLAUDE_CODE_SHELL_PREFIX` names, removed with its log.'''
    new = '''# Each per-command session's stage file (607 R4), beside its log with the same key: `command-run`
    # appends a line for each piped Bash call's stage exits, which `_claude()` reads once the session
    # ends, then removes with the log.
    COMMAND_STAGES = "sdlc-factory-command-stages-{}.txt"
    ''' + old
    assert s.count(old) == 1, 4; s = s.replace(old, new)
    old = '''def command_prefix(plan: dict, log: Path) -> str:
        """The wrapper a per-command session's `CLAUDE_CODE_SHELL_PREFIX` names (R3): a `sh` script
        that hands the script Claude Code gives it to this very file's `command-run`, for the plan's
        change, its level, its folder and the session's `log`, so the wrapper, `command-run` and the'''
    new = '''def command_prefix(plan: dict, log: Path, stages: Path | None = None) -> str:
        """The wrapper a per-command session's `CLAUDE_CODE_SHELL_PREFIX` names (R3): a `sh` script
        that hands the script Claude Code gives it to this very file's `command-run`, for the plan's
        change, its level, its folder, the session's `log` and its `stages` file when given (607
        R4), so the wrapper, `command-run` and the'''
    assert s.count(old) == 1, 5; s = s.replace(old, new)
    old = '''    if plan["record"] is not None:
            words += ["--record", str(plan["record"])]
        return f'#!/bin/sh\\nexec {shlex.join(words)} -- "$@"\\n\''''
    new = '''    if plan["record"] is not None:
            words += ["--record", str(plan["record"])]
        if stages is not None:
            words += ["--stages", str(stages)]
        return f'#!/bin/sh\\nexec {shlex.join(words)} -- "$@"\\n\''''
    assert s.count(old) == 1, 6; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_machine.py -k "no_stage_file_is_left or fallback_session_has_no_stage or given_its_command_wrapper or failed_session_still_removes or runs_a_bash_call_through_the_real" 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_no_stage_file_is_left_after_a_session[ok]
    FAILED tests/test_machine.py::test_no_stage_file_is_left_after_a_session[failed]
    2 failed, 6 passed, 583 deselected in 1.40s

### Call 67

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "no_stage_file_is_left and ok" 2>&1 | grep -E "^E  " | head -6
Exit: 0
Output:
    E       AssertionError: assert [PosixPath('/...ts-off.json')] == []
    E
    E         Left contains one more item: PosixPath('<tmp>/pytest-of-<user>/pytest-733/test_no_stage_file_is_left_aft0/repo/.git/sdlc-factory-command-slots-off.json')
    E         Use -v to get more diff

### Call 68

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "no_stage_file_is_left or fallback_session_has_no_stage or given_its_command_wrapper or failed_session_still_removes or runs_a_bash_call_through_the_real" 2>&1 | tail -2
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 583 deselected in 1.38s

### Call 69

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "no_stage_file_is_left" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -4
Exit: 0
Output:
        @pytest.mark.parametrize("ending", ["ok", "failed", "timeout"])
    E       AssertionError: assert [PosixPath('/...48aa944.txt')] == []
    ______________ test_no_stage_file_is_left_after_a_session[failed] ______________
    ending = 'failed'

### Call 70

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    def test_a_red_producer_behind_a_green_tail_is_refused_end_to_end(
        tmp_path, monkeypatch, capfd
    ) -> None:
        """607 R12: a real red producer piped into a green `tail`, run through `command-run` with a
        stage file, its call read from a stream as `session_calls()` reads it and given its stage
        exits, written to the record and judged: the producer's citation is refused as exited 1, and
        the same path with a green producer passes. Any link that drops the stage exits fails it."""
        ev = factory.evidence
        root = _change(tmp_path)
        monkeypatch.chdir(root)
        stages = tmp_path / "stages.txt"
        for producer, red in (("sh -c 'echo 1 failed; exit 1'", True), ("echo 1 passed", False)):
            stages.write_text("", encoding="utf-8", newline="\n")
            command = f"{producer} | tail -5"
            script = f"eval {shlex.quote(command)} < /dev/null && pwd -P >| /dev/null"
            assert factory.cmd_command_run(root, NAME, "normal", None, script, None, stages) == 0
            calls = ev.session_calls(_stream((command, capfd.readouterr().out, False)))
            calls = ev.staged_calls(calls, stages.read_text(encoding="utf-8"))
            reply = f"Done.\n\n## Evidence\n\n$ {producer}\n"
            found = _judged(tmp_path, "build/round-1.md", reply, calls)
            want = [f"build/round-1.md: `{producer}`: {ev.CITED_RED_RUN} 1"] if red else []
            assert found == want, (producer, found)
    EOF
    sed -i '' 's/^import re$/import re\nimport shlex/' tests/test_evidence_record.py 2>/dev/null; grep -n "^import" tests/test_evidence_record.py
Exit: 0
Output:
    11:import hashlib
    12:import json
    13:import re
    14:import shlex
    15:import tempfile
    18:import pytest
    [This command modified 1 file you've previously read: tests/test_evidence_record.py. Call Read before editing.]

### Call 71

Command:
    git status --short && uv run --group dev pytest -q tests/test_evidence_record.py::test_a_red_producer_behind_a_green_tail_is_refused_end_to_end 2>&1 | tail -2
Exit: 0
Output:
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M tests/test_evidence_record.py
     M tests/test_machine.py
    ?? .sdlc/work/607-piped-runs-count-as-evidence/
    .                                                                        [100%]
    1 passed in 0.41s

### Call 72

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_red_producer_behind_a_green_tail_is_refused_end_to_end 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
            for producer, red in (("sh -c 'echo 1 failed; exit 1'", True), ("echo 1 passed", False)):
    E           AssertionError: ("sh -c 'echo 1 failed; exit 1'", ["build/round-1.md: `sh -c 'echo 1 failed; exit 1'`: it ran only as part of `sh -c '...it 1' | tail -5`, whose exit is its pipe's last stage's, and its pipe's stage exits weren't
    E           assert ['build/round...n it unpiped'] == ['build/round...run exited 1']

### Call 73

Command:
    sed -n 341,375p tests/test_modules.py
Exit: 0
Output:
        "FILE_READERS", "READ_NOT_RUN", "_reads_a_file", "evidence_problems",
        "EXIT_CODE_RE", "ECHO_EXIT_RE", "_result_text", "session_calls", "_read_result",
        # 490: one judgement, its never-ran findings and their shapes.
        "_judged", "_problem", "never_ran_findings", "SHAPE_INSIDE", "SHAPE_PIPE", "SHAPE_CHAIN",
        "SHAPE_CD", "SHAPE_ALIKE", "SHAPE_UNSEEN", "_never_ran_shape",
        # 550: the readings a citation's run is looked up by.
        "BACKSLASHES_RE", "_unescaped", "Run", "_keys", "_rows", "_run_in", "_named", "LEADING_CD_RE",
        "_bare_cd", "_chain", "_found", "SEPARATOR_RE", "_nested", "_inside_run", "WORD_EDGE",
        "_unread_run", "_wrong",
    }  # fmt: skip

    # 293 R1: the park (the host's busy answer, the record and its two moves) and readiness.
    PARKING_NAMES = {
        "_park", "busy_of", "busy_line", "park_fields", "park_text",
        "park_now", "_gate_busy", "cmd_park",
        # 468: an agent step's park, and its removal as the step's session starts.
        "_agent_busy", "drop_agent_park",
        # 475: a gate's park, removed at an attempt that isn't busy, never an agent's.
        "drop_gate_park",
        "cmd_ready", "ready",

### Call 74

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_windows.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 87%]
    ......................................................................   [100%]
    574 passed in 37.81s

### Call 75

Command:
    sed -n 340,356p plugins/factory/agents/builder.md; echo ----; sed -n 68,84p plugins/factory/agents/resolver.md
Exit: 0
Output:
    ```
    $ uv run pytest -q tests/test_drafts.py
    ----
    For each file: what you took from each side and why; where both sides changed the same code, how
    you combined them; and anything you couldn't keep, with which spec it leaves short. Then anything
    you noticed and left alone.

    **End it with `## Evidence`:** cite each command your claims rest on, as `$ <command>`, and cite a
    green run. The script reads each exit from your session, and its record keeps each command's exit
    and the last 20 lines of its output. Pipe what you like while you work, but cite a command only if
    its last run was unpiped and not before a `;`: behind a pipe the exit is the last stage's, and
    before a `;` it can't be read. Before citing one whose last run was piped, run it again unpiped
    and cite that run. A check whose success is a non-zero exit is cited negated:
    `! git grep -n "<old name>" -- docs`.

    ````
    ## Evidence

    ```
    $ uv run pytest -q tests/test_drafts.py

### Call 76

Command:
    grep -rn "unpiped\|Pipe what you like" tests/*.py scripts/ plugins/factory/scripts/ docs/ README.md plugins/factory/README.md skills/ plugins/factory/skills/ 2>/dev/null | grep -v "^tests/test_evidence_record.py" | head
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:93:passes a failed pytest, and its refusal says to run it unpiped or after `set -o pipefail`, under
    plugins/factory/scripts/evidence.py:1448:                "pipe's stage exits weren't recorded: run it unpiped")  # fmt: skip

### Call 77

Command:
    python3 - <<'EOF'
    from pathlib import Path
    old = '''and the last 20 lines of its output. Pipe what you like while you work, but cite a command only if
    its last run was unpiped and not before a `;`: behind a pipe the exit is the last stage's, and
    before a `;` it can't be read. Before citing one whose last run was piped, run it again unpiped
    and cite that run. A check whose success is a non-zero exit is cited negated:'''
    new = '''and the last 20 lines of its output. Pipe what you like: a piped run counts for its command when
    your session's record holds the pipe's stage exits, which the factory records for each call it
    runs through its command wrapper. Where it didn't record them, the check refuses the citation and
    says so; run that command again unpiped. A command before a `;`, or run in the background, still
    can't be read. A check whose success is a non-zero exit is cited negated:'''
    for name in ("builder", "resolver"):
        p = Path(f"plugins/factory/agents/{name}.md")
        s = p.read_text()
        assert s.count(old) == 1, name
        p.write_text(s.replace(old, new))
    EOF
    git diff --stat plugins/factory/agents/
Exit: 0
Output:
     plugins/factory/agents/builder.md  | 9 +++++----
     plugins/factory/agents/resolver.md | 9 +++++----
     2 files changed, 10 insertions(+), 8 deletions(-)

### Call 78

Command:
    grep -n "def test_the_evidence_docstring_holds_the_rules" -A30 tests/*.py | head -45; grep -n "def test_the_docs_point_to_the_evidence_module" -A20 tests/*.py | head -25
Exit: 0
Output:
    tests/test_modules.py-1102-    """292 R10: the factory README and AGENTS.md name `evidence.py` and leave its rules to its
    tests/test_modules.py-1103-    docstring: neither names a function it defines but `evidence_problems()`."""
    tests/test_modules.py-1104-    functions = set(_functions(_tree(EVIDENCE_PY))) - {"evidence_problems"}
    tests/test_modules.py-1105-    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py-1106-        text = path.read_text(encoding="utf-8")
    tests/test_modules.py-1107-        assert "evidence.py" in text, f"{path.name} doesn't name evidence.py"
    tests/test_modules.py-1108-        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))
    tests/test_modules.py-1109-        assert not named, f"{path.name} names {named}: leave them to evidence.py's docstring"
    tests/test_modules.py-1110-
    tests/test_modules.py-1111-
    tests/test_modules.py-1112-def test_the_park_and_readiness_live_in_parking() -> None:
    tests/test_modules.py-1113-    """293 R1, by its own name: every park and readiness name is `parking.py`'s, and `factory.py`
    tests/test_modules.py-1114-    keeps none of them."""
    tests/test_modules.py-1115-    test_the_named_code_lives_in_its_module(FACTORY_PY, PARKING_PY, PARKING_NAMES)
    tests/test_modules.py-1116-
    tests/test_modules.py-1117-
    tests/test_modules.py-1118-def test_parking_defines_no_constant() -> None:
    tests/test_modules.py-1119-    """293 R4: every constant, regex and path the park reads stays in `factory.py`, or, the
    tests/test_modules.py-1120-    park record's own, in `run_records.py` (495); the module's one top-level assignment is its
    tests/test_modules.py-1121-    binding."""

### Call 79

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/evidence.py")
    s = p.read_text()
    old = '''whitespace adding none, 414). The call's exit is a part's own only for the last stage of the last
    command, or of any command in a trailing `&&` run when the call exited 0, so `pytest … | tail` never
    passes a failed pytest, and its refusal says to run it unpiped or after `set -o pipefail`, under
    which every stage is read as the last, but for a `! ` citation's earlier stage a non-zero exit,
    which a later stage may have given (300). Several commands in a row pass only when the call tells
    the exit of each; a last one known red is red whatever came before it.
    '''
    new = '''whitespace adding none, 414). The call's exit is a part's own only for the last stage of the last
    command, or of any command in a trailing `&&` run when the call exited 0, so `pytest … | tail` never
    passes a failed pytest. Under a `set -o pipefail` the call sets itself, every stage is still read
    as the last, but for a `! ` citation's earlier stage a non-zero exit, which a later stage may have
    given (300), so a record written before 607 judges as it did. Several commands in a row pass only
    when the call tells the exit of each; a last one known red is red whatever came before it.

    A pipe's stage exits (607). In a per-command session, `command-run` runs a Bash call whose final
    pipeline (its parts after the last separator that isn't `|`) has two stages or more with a capture
    after it on its own last line (`capture_joiner()`), which appends the call's key
    (`stage_key()`) and each stage's exit to the session's stage file; `agent` gives each call the
    first unused line of its key whose exits agree with its own (the last stage's, or the rightmost
    non-zero one) (`staged_calls()`), and the record keeps them as `Stages: <exit> …` on the line
    after the call's `Exit:`. They apply only to a call holding no compound command (`if`, `for`,
    `{` and their kin, `COMPOUND_WORDS`), with an exit for each of the final pipeline's stages, that
    pipeline known to have run last (the call's first command, or after a `;`, or after `&&` in a call
    that exited 0) (`_final_stages()`). Then a citation of one of its stages is judged by that stage's
    exit, and of several in a row, the whole pipe or the whole call included, by the first of them,
    the producer's: a red `pytest` behind a green `tail` is red, and one a closing `head` killed is
    141. Where none apply (no line: a fallback session, a capture skipped or stopped by `exit`; an
    older record), the pipe's refusal says its stage exits weren't recorded and to run the command
    unpiped. A `;` before it, a background run and a call the split keeps whole are refused as ever.
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
    none: run in the background, refused, no result) and its output's last `EVIDENCE_TAIL` (20) lines.'''
    new = '''appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
    none: run in the background, refused, no result), its pipe's stage exits when recorded
    (`Stages:`, 607, *A pipe's stage exits* below) and its output's last `EVIDENCE_TAIL` (20) lines.'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 548,560p plugins/factory/README.md; sed -n 826,845p plugins/factory/README.md
Exit: 0
Output:
      build so far is in the worktree, and the run asks you to approve it as its WAIT's question
      does, before anything builds on it. The builder that raised it is then resumed for round P,
      rewrites `plan.md` against the approved spec, and builds to it. Round P is gated, reviewed
      against the spec and decided like any, its round limit counted from P. Nothing is moved by
      hand. A change is upgraded once and never back, and `fresh` holds an upgraded run where it is.
    - **Shown, not said.** Every builder report and resolver report ends with `## Evidence`: each
      command its claims rest on, cited as `$ <command>`. The agent never copies an exit or output:
      after each run, `agent` writes every shell call the session ran, from its own stream, into the
      reply's evidence record (`build/round-<N>.evidence.md` and its kin), credentials redacted and
      vouched for in the records ledger, and the script checks each citation against that record
      (`evidence_problems()`), never the reply's own lines. A citation the check refuses is a stop, and
      its mend names each one. A behaviour check has a record too, and is judged by it alone: its
      `## Evidence` says in prose what it ran and what it showed, which the script never parses, and it
      stops only when its record's latest run holds no command that started and gave an exit; its
      failing command is its finding. A citation is matched by what ran, not by how it is worded: by
      a call that is that command or holds it as one or more of its commands, whatever folder a `cd`
      before it names.
      The rules (whose exit a chain tells, `set -o pipefail`, a `! ` citation, a run the harness refused
      before it started, a record never written) are `scripts/evidence.py`'s docstring.
      A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session

### Call 80

Command:
    sed -n 560,572p plugins/factory/README.md
Exit: 0
Output:
      (`grep`, `cat`, `head`, `tail`, `wc`, `test`, `git log`, `git show`, `git diff` and the rest of
      `read_only_command()`'s), or `sed -n` printing lines by number (`sed -n '10,40p' <file>`), or
      `ls`, run in the session's checkout and naming no path outside the folder it runs in. One command
      off the list, a redirect, a substitution, an unquoted glob, or a word starting `#`, and the whole
      call holds its slot. It changes no permission: the rules have already decided the call. Anything
      else the harness runs that way
      (a host's hook, an MCP server) runs as it would, holding nothing, as the session itself holds
      nothing while it thinks. So a gate waits only behind commands that are running, never behind a
      session thinking. Admitted by measured fit, a command reserves what commands of its own size have
      used (`command_kind()`): a `suite` (`check.sh`, `factory.py check`, or `pytest` given no test path
      or `-n` above 1) what full runs used, a `remote` (a `check.sh` given `--remote`, or `factory.py
      check` where the base branch names `round_check` and `round_remote`) what remote runs used, and
      never the suite's, any other command what small ones used, about a core. A `remote` check that

### Call 81

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''  to `factory.py command-run`. A Bash call takes the agent's slot for as long as it runs: it prints
      nothing of its wait, its output and exit pass through unchanged, and it runs in the shell the
      Bash tool uses, so a `cd` still carries to the next call. A **slot-free read** is the exception: it'''
    new = '''  to `factory.py command-run`. A Bash call takes the agent's slot for as long as it runs: it prints
      nothing of its wait, its output and exit pass through unchanged, and it runs in the shell the
      Bash tool uses, so a `cd` still carries to the next call. A piped call also has its final
      pipeline's stage exits recorded, by a capture after the command in the session's stage file
      (`sdlc-factory-command-stages-<key>.txt`, removed with the wrapper), which changes nothing the
      command does and sets no shell option (*Shown, not said*). A **slot-free read** is the exception: it'''
    assert s.count(old) == 1, 1; s = s.replace(old, new)
    old = '''  The rules (whose exit a chain tells, `set -o pipefail`, a `! ` citation, a run the harness refused
      before it started, a record never written) are `scripts/evidence.py`'s docstring.'''
    new = '''  The rules (whose exit a chain tells, a pipe stage's recorded exit, `set -o pipefail`, a `! `
      citation, a run the harness refused before it started, a record never written) are
      `scripts/evidence.py`'s docstring.'''
    assert s.count(old) == 1, 2; s = s.replace(old, new)
    p.write_text(s)
    p = Path("docs/FEATURES.md")
    s = p.read_text()
    old = '''holds an agent's slot of the machine's pool for as long as it runs, its output and exit passed through unchanged, and past its wait never runs;'''
    new = '''holds an agent's slot of the machine's pool for as long as it runs, its output and exit passed through unchanged, and past its wait never runs; a piped call also has its final pipeline's stage exits recorded for the evidence check, changing nothing the command does;'''
    assert s.count(old) == 1, 3; s = s.replace(old, new)
    p.write_text(s)
    EOF
    git diff --stat
Exit: 0
Output:
     docs/FEATURES.md                    |   2 +-
     plugins/factory/README.md           |  10 +-
     plugins/factory/agents/builder.md   |   9 +-
     plugins/factory/agents/resolver.md  |   9 +-
     plugins/factory/scripts/evidence.py | 178 ++++++++++++++++++++++++---
     plugins/factory/scripts/factory.py  | 115 +++++++++++++++---
     tests/test_evidence_record.py       | 172 +++++++++++++++++++++++++-
     tests/test_machine.py               | 236 ++++++++++++++++++++++++++++++++++++
     tests/test_modules.py               |   4 +
     9 files changed, 680 insertions(+), 55 deletions(-)

### Call 82

Command:
    git grep -n -e "--log" -e "command-log-" -e "COMMAND_LOG" -- docs README.md plugins/factory/README.md AGENTS.md; git grep -n "or after \`set -o pipefail\`" -- docs README.md plugins AGENTS.md; git grep -n "sdlc-factory-command-" -- docs README.md plugins/factory/README.md AGENTS.md
Exit: 0
Output:
    plugins/factory/README.md:554:  (`sdlc-factory-command-run-<key>.sh`), so Claude Code hands every shell command the session runs
    plugins/factory/README.md:559:  (`sdlc-factory-command-stages-<key>.txt`, removed with the wrapper), which changes nothing the
    plugins/factory/README.md:581:  (`sdlc-factory-command-slots-off.json`, below) is the guard should a later version bind
    plugins/factory/README.md:614:  own (`sdlc-factory-command-timeout-<key>.sh`), which runs `factory.py command-timeout`; it
    plugins/factory/README.md:624:  that ran outside the wrapper (a slot-free read goes through it, and is counted). That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the

### Call 83

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 84

Command:
    uv run --quiet --script scripts/sdlc.py accept 607
Exit: 0
Output:
        },
        {
          "name": "stage exits documented",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF \"A pipe's stage exits (607)\" || exit 1\ntr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF 'the record keeps them as `Stages: <ex
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "93f99fda3d46f8df79e5cc56d51594f1035c6c21",
      "problems": [],
      "warnings": []
    }

### Call 85

Command:
    uv run --group dev ruff check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_machine.py tests/test_modules.py; uv run --group dev ruff format --check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_machine.py tests/test_modules.py
Exit: 1
Output:
    2750 |                                                          f"{ev.CITED_RED_RUN} 1"]  # fmt: skip
         -     [background] = _parted(tmp_path, "pytest -q", [_call(pipe, None, why="it ran in the background")])
    2751 +     [background] = _parted(
    2752 +         tmp_path, "pytest -q", [_call(pipe, None, why="it ran in the background")]
    2753 +     )
    2754 |     assert ev.CITED_NO_EXIT in background
         |

    unformatted: File would be reformatted
        --> tests/test_machine.py:5410:62
         |
    5409 |
         - def test_what_command_run_decides_reads_the_script_as_handed(
         -     tmp_path, monkeypatch, capfd
         - ) -> None:
    5410 + def test_what_command_run_decides_reads_the_script_as_handed(tmp_path, monkeypatch, capfd) -> None:
    5411 |     """607 R3: a slot-free piped read stays slot-free, noted once in the log, holding nothing,
         |

    2 files would be reformatted, 3 files already formatted

### Call 86

Command:
    uv run --group dev ruff format tests/test_evidence_record.py tests/test_machine.py && uv run --group dev ruff check plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_machine.py tests/test_modules.py && git diff --stat
Exit: 0
Output:
    2 files reformatted
    All checks passed!
     docs/FEATURES.md                    |   2 +-
     plugins/factory/README.md           |  10 +-
     plugins/factory/agents/builder.md   |   9 +-
     plugins/factory/agents/resolver.md  |   9 +-
     plugins/factory/scripts/evidence.py | 178 ++++++++++++++++++++++++---
     plugins/factory/scripts/factory.py  | 115 +++++++++++++++---
     tests/test_evidence_record.py       | 174 ++++++++++++++++++++++++++-
     tests/test_machine.py               | 234 ++++++++++++++++++++++++++++++++++++
     tests/test_modules.py               |   4 +
     9 files changed, 680 insertions(+), 55 deletions(-)
    [This command modified 2 files you've previously read: tests/test_machine.py, tests/test_evidence_record.py. Call Read before editing.]

### Call 87

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_evidence_record.py tests/test_modules.py tests/test_feature_map.py tests/test_windows.py -k "not slow" 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
    1 failed, 712 passed, 1 deselected in 56.79s

### Call 88

Command:
    grep -n "def test_the_evidence_prompts_ask_for_citations" -A40 tests/test_evidence_record.py | grep -n "unpiped\|pipe\|assert" | head -20
Exit: 0
Output:
    7:868-    a command only if its last run was unpiped, and to rerun one that wasn't before citing it."""
    8:869-    assert f"the last {factory.evidence.EVIDENCE_TAIL} lines of its output" in CITES_GREEN
    11:872-        assert CITES_GREEN in text, name
    13:874-    assert SAYS_WHAT_RAN in text
    14:875-    assert "$ <command>" not in text and "`$ `" not in text
    24:885-    """249: a call's parts are its pipeline stages and chained commands, split at an unquoted
    28:889-    assert parts("grep -n 'a|b' f.py | head -30") == [("", "grep -n 'a|b' f.py"), ("|", "head -30")]
    29:890-    assert parts('grep -n "a\\|b" f.py') == [("", 'grep -n "a\\|b" f.py')]
    30:891-    assert parts("grep a\\|b f") == [("", "grep a\\|b f")]
    31:892-    assert parts("ruff check a && ruff format --check a || true; git status") == [
    34:895-    assert parts("cd x\npytest 2>&1 | tail -4") == [
    39:900-        assert parts(whole) == [("", whole)], whole
    40:901-    assert parts("a | b # c | d") == [("", "a"), ("|", "b")], "a comment is no split"

### Call 89

Command:
    grep -n "^CITES_GREEN" -A14 tests/test_evidence_record.py; sed -n 858,876p tests/test_evidence_record.py
Exit: 0
Output:
    857-    "evidence for a CHANGE, never a stop."
    858-)
    )


    @pytest.mark.portable
    def test_the_evidence_prompts_ask_for_citations() -> None:
        """R12, 550 R15, 563: the builder and the resolver are asked to cite each command their claims
        rest on, a green run of it, and told no more of how to word one: the script matches a citation
        by what ran. The behaviour check is asked for prose, with no citation syntax: its
        record alone is judged. 573: they are told the record keeps each command's exit and its
        output's last `EVIDENCE_TAIL` lines. 582: as they write the citations, they are asked to cite
        a command only if its last run was unpiped, and to rerun one that wasn't before citing it."""
        assert f"the last {factory.evidence.EVIDENCE_TAIL} lines of its output" in CITES_GREEN
        for name in ("builder.md", "resolver.md"):
            text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
            assert CITES_GREEN in text, name
        text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
        assert SAYS_WHAT_RAN in text
        assert "$ <command>" not in text and "`$ `" not in text

### Call 90

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evidence_record.py")
    s = p.read_text()
    old = '''    "command's exit and the last 20 lines of its output. Pipe what you like while you work, but "
        "cite a command only if its last run was unpiped and not before a `;`: behind a pipe the exit "
        "is the last stage's, and before a `;` it can't be read. Before citing one whose last run was "
        "piped, run it again unpiped and cite that run. A check whose success is a non-zero exit is "
        'cited negated: `! git grep -n "<old name>" -- docs`.'
    )'''
    new = '''    "command's exit and the last 20 lines of its output. Pipe what you like: a piped run counts "
        "for its command when your session's record holds the pipe's stage exits, which the factory "
        "records for each call it runs through its command wrapper. Where it didn't record them, the "
        "check refuses the citation and says so; run that command again unpiped. A command before a "
        "`;`, or run in the background, still can't be read. A check whose success is a non-zero exit "
        'is cited negated: `! git grep -n "<old name>" -- docs`.'
    )'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    output's last `EVIDENCE_TAIL` lines. 582: as they write the citations, they are asked to cite
        a command only if its last run was unpiped, and to rerun one that wasn't before citing it."""'''
    new = '''    output's last `EVIDENCE_TAIL` lines. 582, as 607 R10 rewords it: as they write the citations,
        they are told a piped run counts where its stage exits were recorded, to run a command again
        unpiped where the check says they weren't, and that a `;` or a background run still can't be
        read."""'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.19s

### Call 91

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 607 2>&1 | tail -25
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/607-piped-runs-count-as-evidence/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 92

Command:
    git status --short && ls .sdlc/work/607-piped-runs-count-as-evidence/ .sdlc/work/607-piped-runs-count-as-evidence/build 2>/dev/null; git diff HEAD --stat | tail -1
Exit: 0
Output:
     M docs/FEATURES.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/resolver.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M tests/test_evidence_record.py
     M tests/test_machine.py
     M tests/test_modules.py
    ?? .sdlc/work/607-piped-runs-count-as-evidence/
    .sdlc/work/607-piped-runs-count-as-evidence/:
    checks.md
    intent.md
    plan.md
    runs
    spec.md
     9 files changed, 690 insertions(+), 62 deletions(-)

### Call 93

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 607 > /tmp/sdlc607/gate.log 2>&1; echo "exit=$?"; grep -E "passed|failed|error" /tmp/sdlc607/gate.log | head -5
Exit: 0
Output:
    exit=1
    1 failed, 2118 passed, 50 skipped in 394.53s (0:06:34)
    ##[error]Process completed with exit code 1.

### Call 94

Command:
    grep -nE "^FAILED|^E  " /tmp/sdlc607/gate.log | head -20
Exit: 0
Output:
    81:E       AssertionError: [(0, 'a
    82:E         ', '++ echo a
    83:E         ++ cat
    84:E         + pwd -P
    85:E         ', '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_a_staged_command_behaves_9...', '++ cat
    86:E         ++ echo a
    87:E         + pwd -P
    88:E         ', '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_a_staged_command_behaves_9/repo
    89:E         ')]
    90:E       assert (0, 'a\n', '+...ves_9/repo\n') == (0, 'a\n', '+...ves_9/repo\n')
    92:E         At index 2 diff: '++ echo a\n++ cat\n+ pwd -P\n' != '++ cat\n++ echo a\n+ pwd -P\n'
    94:E         Full diff:
    95:E           (
    96:E               0,
    97:E               'a\n',
    98:E         +     '++ echo a\n'
    99:E               '++ cat\n'
    100:E         -     '++ echo a\n'
    101:E               '+ pwd -P\n',
    102:E               '/tmp/pytest-of-runner/pytest-0/popen-gw1/test_a_staged_command_behaves_9/repo\n',

### Call 95

Command:
    uv run --group dev pytest -q tests/test_machine.py -k "behaves_as_it_would" 2>&1 | grep -E "^FAILED|passed|failed" | head -4
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_staged_command_behaves_as_it_would[set -x; echo a | cat-zsh]
    1 failed, 31 passed, 559 deselected in 3.01s

### Call 96

Command:
    for i in 1 2 3; do uv run --group dev pytest -q tests/test_machine.py -k "behaves_as_it_would" 2>&1 | tail -1; done; uv run --group dev ruff format --check tests/test_machine.py tests/test_evidence_record.py
Exit: 0
Output:
    32 passed, 559 deselected in 2.56s
    32 passed, 559 deselected in 2.56s
    32 passed, 559 deselected in 2.64s
    2 files already formatted

### Call 97

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 607
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/607-piped-runs-count-as-evidence/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: 972651e5-8220-444b-9d43-b04634f770ac
Task: mend
Replaced: 22fbea3bd244838d

### Call 1

Command:
    git grep -n -e "--log" -e "command-log-" -e "COMMAND_LOG" -- docs README.md plugins/factory/README.md AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 2

Command:
    git grep -n "or after \`set -o pipefail\`" -- docs README.md plugins AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    git grep -n "sdlc-factory-command-" -- docs README.md plugins/factory/README.md AGENTS.md
Exit: 0
Output:
    plugins/factory/README.md:554:  (`sdlc-factory-command-run-<key>.sh`), so Claude Code hands every shell command the session runs
    plugins/factory/README.md:559:  (`sdlc-factory-command-stages-<key>.txt`, removed with the wrapper), which changes nothing the
    plugins/factory/README.md:581:  (`sdlc-factory-command-slots-off.json`, below) is the guard should a later version bind
    plugins/factory/README.md:614:  own (`sdlc-factory-command-timeout-<key>.sh`), which runs `factory.py command-timeout`; it
    plugins/factory/README.md:624:  that ran outside the wrapper (a slot-free read goes through it, and is counted). That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the

### Call 4

Command:
    git grep -n -e "--log" -e "command-log-" -e "COMMAND_LOG" -- docs README.md plugins/factory/README.md AGENTS.md >/dev/null; echo "first=$?"; git grep -n "or after \`set -o pipefail\`" -- docs README.md plugins AGENTS.md >/dev/null; echo "second=$?"
Exit: 0
Output:
    first=1
    second=1

## Run 3

Session: 1ad8df24-4289-4db8-8c5a-a79b185d86b8
Task: reask
Replaced: 7c3493d5706cc736

### Call 1

Command:
    cat .sdlc/work/607-piped-runs-count-as-evidence/build/round-1.md; ls .sdlc/work/607-piped-runs-count-as-evidence/ .sdlc/work/607-piped-runs-count-as-evidence/build; git status --short
Exit: 0
Output:
    plan.md
    runs
    spec.md

    .sdlc/work/607-piped-runs-count-as-evidence/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
     M docs/FEATURES.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/resolver.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M tests/test_evidence_record.py
     M tests/test_machine.py
     M tests/test_modules.py
    ?? .sdlc/work/607-piped-runs-count-as-evidence/

### Call 2

Command:
    git grep -n -e "--log" -e "command-log-" -e "COMMAND_LOG" -- docs README.md plugins/factory/README.md AGENTS.md; echo "exit=$?"
Exit: 0
Output:
    exit=1

### Call 3

Command:
    git grep -n -e "--log" -e "command-log-" -e "COMMAND_LOG" -- docs README.md plugins/factory/README.md AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    git grep -n "or after \`set -o pipefail\`" -- docs README.md plugins AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    git grep -n "sdlc-factory-command-" -- docs README.md plugins/factory/README.md AGENTS.md
Exit: 0
Output:
    plugins/factory/README.md:554:  (`sdlc-factory-command-run-<key>.sh`), so Claude Code hands every shell command the session runs
    plugins/factory/README.md:559:  (`sdlc-factory-command-stages-<key>.txt`, removed with the wrapper), which changes nothing the
    plugins/factory/README.md:581:  (`sdlc-factory-command-slots-off.json`, below) is the guard should a later version bind
    plugins/factory/README.md:614:  own (`sdlc-factory-command-timeout-<key>.sh`), which runs `factory.py command-timeout`; it
    plugins/factory/README.md:624:  that ran outside the wrapper (a slot-free read goes through it, and is counted). That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py accept 607
Exit: 0
Output:
        },
        {
          "name": "stage exits documented",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF \"A pipe's stage exits (607)\" || exit 1\ntr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF 'the record keeps them as `Stages: <ex
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "93f99fda3d46f8df79e5cc56d51594f1035c6c21",
      "problems": [],
      "warnings": []
    }

### Call 7

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 607
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/607-piped-runs-count-as-evidence/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

