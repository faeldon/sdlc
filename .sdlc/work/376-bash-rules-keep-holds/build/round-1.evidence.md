# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b2624b17-69f0-4af7-a6b7-1b898bddf31d
Task: build

### Call 1

Command:
    ls .sdlc/work/376-bash-rules-keep-holds/ && cat .sdlc/work/376-bash-rules-keep-holds/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Trusting the finding for the captured version alone.** Every `claude` update would quietly revert hosts to whole-session holds. The lower bound follows `COMMAND_SLOTS_FROM`'s precedent.
    - **A live permission probe before each agent session.** It is a paid model call on every agent start.
    - **Catching matcher drift in the audit through `permission_denials`.** It needs the same rule matcher as above. It also sees a deny that stopped binding only after the command has already run. It could be its own change once a finding exis
    - **Passing `--settings` that strips or rewrites the host's Bash rules for the session.** That changes the host's policy instead of honouring it.
    - **Telling hosts to drop their allow rules.** It undoes what `/sdlc:setup` writes for them, and this repo's own rules too.
    - **Keeping D6 and fixing only the comment and README.** That leaves the outcome (O5) unmoved.

    ## Verification

    - `uv run --group dev pytest -q -n auto tests/test_machine.py`: all pass, including `test_the_permission_capture_is_well_formed`, `test_a_capture_gives_its_finding`, `test_the_finding_is_the_captures`, `test_rules_matching_the_command_keep_
    - `./check.sh`: ruff, the format check, the full suite and `claude plugin validate --strict` are green.
    - The change's `checks.md` (`## The docs state the recorded finding`): exits 0.
    - **The person's (paid, never the gate):**
      - Rerun the capture recipe in the fixture's `how` on a newer `claude` when one ships. Then check `rules_finding()` on the new runs: the same finding needs nothing. A different one means `RULES_MATCH`/`RULES_MATCH_FROM` and the docs change
      - Once landed, check that a factory build in this repo shows its agent's use row at weight 0 and its commands taking the slot (the board's machine strip), with no `note` saying the session held its weight whole.

    ?? .sdlc/work/376-bash-rules-keep-holds/
    3cbb8aa1 Close 374-machine-holds-by-default
    fff6b36f Hold machine slots per command by default, and close the gaps the trial would have found
    f74603be File 2026-12-14-25

### Call 2

Command:
    grep -n "COMMAND_SLOTS_FROM\|def bash_rules\|def command_slots\|BASH_RULE_RE\|BASH_TOOL_RE\|COMMAND_SLOTS_MODES\|COMMAND_SLOTS_OFF\|def _claude_version\|def prefix_settings\|def settings_sources\|def _settings_files" plugins/factory/scripts/factory.py | head -50; ls tests/fixtures/shell-prefix/; cat .claude/settings.json; echo $SDLC_CPUS; claude --version
Exit: 0
Output:
          "Bash(uv run --quiet --script */scripts/sdlc.py intake *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py closes *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py preflight *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py nits *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py findings *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py groups *)"
        ]
      },
      "attribution": {
        "commit": "",
        "pr": "",
        "sessionUrl": false
      },
      "enabledPlugins": {
        "sdlc@sdlc": true,
        "sdlc-factory@sdlc": true
      }
    }
    1
    2.1.346 (Claude Code)

### Call 3

Command:
    sed -n 7340,7560p plugins/factory/scripts/factory.py; cat tests/fixtures/shell-prefix/captured.json
Exit: 0
Output:
    def command_timeout_hook(cap: int) -> str:
        """The wrapper a per-command session's `PreToolUse` hook names (374 R7): a `sh` script that
        hands the hook's stdin to this very file's `command-timeout`, its cap the session's raised
        `BASH_MAX_TIMEOUT_MS`. Pure but for finding `uv` on PATH."""
        words = [shutil.which("uv") or "uv", "run", "--quiet", "--script", str(FACTORY_SCRIPT),
                 "command-timeout", "--max", str(cap)]  # fmt: skip
        return f"#!/bin/sh\nexec {shlex.join(words)}\n"


    {
      "claude": "2.1.346",
      "date": "2026-12-14",
      "how": "a nested `claude -p` session with CLAUDE_CODE_SHELL_PREFIX naming a script that copied its one argument to a file, then ran it; the shell snapshot's path and the cwd file's swapped for @SNAPSHOT@ and @CWD_FILE@",
      "commands": {
        "plain.txt": "echo captured",
        "heredoc.txt": "cat <<'EOF'\nfrom a heredoc\nEOF",
        "redirect.txt": "cat < input.txt"
      }
    }

### Call 4

Command:
    grep -n "bash_rules\|FALLBACKS\|def test_command_slots\|def test_a_settings\|def test_every_settings\|def test_a_rule_in_the_main\|_claude_version\|shell-prefix\|def _per_command\|def _plan_env\|^def \|^@pytest" tests/test_machine.py | head -150
Exit: 0
Output:
    1451:def test_measuring_never_changes_a_step(tmp_path, capfd, monkeypatch) -> None:
    1470:def _every_slot_free(root: Path, slots: int) -> None:
    1476:@pytest.mark.parametrize("pooled", [True, False])
    1477:def test_a_step_that_raises_is_still_measured(tmp_path, monkeypatch, pooled) -> None:
    1497:def _refusing(real):
    1508:def test_a_landing_build_is_its_own_step(tmp_path, capfd, monkeypatch) -> None:
    1521:@pytest.mark.portable
    1522:def test_resolve_records_hold_machine_use() -> None:
    1536:def _pool(tmp_path: Path, monkeypatch, slots: int = 4, mode: str | None = None) -> Path:
    1547:def _hold_slots(stack: ExitStack, root: Path, ks) -> list[int]:
    1558:def _tool(command: str, cwd_file: str = "/dev/null", redirect: bool = True) -> str:
    1566:def _command_run(root: Path, command: str, record: bool = True, log: Path | None = None) -> int:
    1576:def test_a_command_holds_its_slot_while_it_runs(tmp_path, monkeypatch) -> None:
    1591:@pytest.mark.parametrize("code", [0, 3])
    1592:def test_a_command_run_passes_its_exit_through(tmp_path, monkeypatch, code) -> None:
    1598:def test_a_signalled_command_exits_128_and_the_signal(tmp_path, monkeypatch) -> None:
    1604:def test_a_command_is_told_its_share(tmp_path, monkeypatch) -> None:
    1616:def test_a_command_runs_where_it_is_started(tmp_path, monkeypatch) -> None:
    1627:def test_a_commands_use_is_recorded_as_a_command(tmp_path, monkeypatch) -> None:
    1646:@pytest.mark.parametrize(("env", "shell"), SHELLS)

### Call 5

Command:
    grep -n "bash_rules\|FALLBACKS\|def test_command_slots\|def test_a_settings\|def test_every_settings\|def test_a_rule_in_the_main\|_claude_version\|shell-prefix\|captured.json" tests/test_machine.py
Exit: 0
Output:
    1919:FALLBACKS = [
    1926:@pytest.mark.parametrize("why", FALLBACKS)
    1927:def test_command_slots_fall_back_to_the_whole_session_hold(
    1951:        monkeypatch.setattr(factory, "_claude_version", lambda: None)
    1953:        monkeypatch.setattr(factory, "_claude_version", lambda: (*NEW[:-1], NEW[-1] - 1))
    1967:def test_command_slots_are_on_at_their_version_and_modes(
    1989:def test_a_settings_file_is_read_for_bash_rules(tmp_path, slots_on, text, named) -> None:
    1995:    assert bool(factory.bash_rules(tmp_path)) is named
    1998:def test_a_rule_in_the_main_checkouts_settings_falls_back(tmp_path, monkeypatch, slots_on) -> None:
    2017:def test_every_settings_source_is_read_for_bash_rules(
    2020:    """374 R10: a Bash rule in any one source `settings_sources()` lists is named by `bash_rules()`:
    2040:    assert factory.bash_rules(linked) == []
    2042:    assert factory.bash_rules(linked) == [path.as_posix()]
    2046:def test_a_settings_env_prefix_falls_back(tmp_path, monkeypatch, slots_on, source) -> None:
    2083:def test_the_claude_version_is_read_as_dotted_numbers(monkeypatch, text, version) -> None:
    2085:    monkeypatch.setattr(factory, "_claude_version", CLAUDE_VERSION)
    2091:    assert factory._claude_version() == version
    2097:    assert factory._claude_version() is None
    2108:        assert factory._claude_version() is None and ran == []
    2409:        monkeypatch.setattr(factory, "_claude_version", lambda: None)

### Call 6

Command:
    sed -n 1700,1760p tests/test_machine.py; sed -n 1855,2080p tests/test_machine.py; grep -n "_claude_version\|slots_on" tests/conftest.py
Exit: 0
Output:
    def test_a_marker_for_another_version_leaves_command_slots_on(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R1: `COMMAND_SLOTS_OFF` naming another `claude` version turns nothing off."""
        root = _pool(tmp_path, monkeypatch)
        off = {"version": "2.1.330", "missed": 2, "at": "2026-12-13T00:00:00Z"}
        (_common(root) / factory.COMMAND_SLOTS_OFF).write_text(json.dumps(off), encoding="utf-8")
        seen = _seen_in_session(root, monkeypatch)
        _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert seen[0]["commands"] is not None and seen[0]["weight"] == 0


    @pytest.mark.parametrize(
        ("text", "version"),
        [("2.1.346 (Claude Code)\n", (2, 1, 346)), ("10.0\n", (10, 0)), ("", None),
    49:    command is the default (363), so each loaded `factory.py`'s `_claude_version()` gives no
    52:    version (`slots_on`)."""
    55:        monkeypatch.setattr(script, "_claude_version", lambda: None)

### Call 7

Command:
    sed -n 355,400p plugins/factory/README.md; grep -n "machine's share\|whole-session\|Bash permission\|Bash rule\|permission rule" docs/REFERENCE.md | head
Exit: 0
Output:
      that ran without its slot. That audit writes `sdlc-factory-command-slots-off.json` in the git
      common dir, naming the `claude` version, and `agent` says so in a `note`. A newer `claude` tries
      again; deleting the file does too. With no pool, neither way holds anything.
      `docs/REFERENCE.md`, *The machine's share*.
    - **The gate queue.** Freed slots go to the waiting step first in line, never to whichever poller
      wins them. A waiting step (a gate, a `check`, a `precheck` or `accept`, an agent session or, per
      command, an agent's command, a UI review's screenshots) leaves a
      ticket beside the slot locks in the git common dir, naming its kind and the slots it waits for,
      and the line is ordered by level first: `land` (every `gate --land`, with or without `--build`, a
      landing's `accept`, and an agent's landing task), then `urgent`, then `normal` (a build round's
      gate, a `check`, a `precheck`, an agent, a hand gate). Each step ahead claims the free slots it
      may take, up to its weight, so light steps never starve a heavy one, and one that could take none
      of them claims nothing, so no step waits behind one that couldn't start. Within a level, the
      change more open changes wait on (by `depends_on:` or a hold) goes first, then whoever has waited
      longest. A `normal` step that has waited 30 minutes counts as `urgent`, ahead of fresher `normal`
    297:### The machine's share: `SDLC_CPUS`
    306:the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`, so permission rules
    311:`bypassPermissions` nor `auto`, a Bash permission rule in any settings file the session reads,
    1068:and `gate_jobs`, read from the base branch's `.sdlc/factory.toml`, *The machine's share*), as the
    1073:memory pressure before it takes a free slot (*The machine's share*), printing `NNN-slug: waiting

### Call 8

Command:
    sed -n 297,320p docs/REFERENCE.md; ls .sdlc/work/376-bash-rules-keep-holds/runs; cat .sdlc/work/376-bash-rules-keep-holds/runs/* 2>/dev/null | head -30
Exit: 0
Output:
    # 376 — Let per-command holds reach hosts whose Bash rules the wrapper can't change · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    Facts checked in the code before designing:
    - `command_slots()` (`plugins/factory/scripts/factory.py`, ~7511) returns None whenever `bash_rules()` names any file, before it reads the `claude` version.
    - `bash_rules()` (~7476) names a file for any `Bash`/`Bash(...)` rule in `allow`, `deny` or `ask`, and for a file whose rules can't be known (374 R12).
    - This repo's `.claude/settings.json` holds only `allow` rules, the `ALLOW_RULES` shape (`scripts/sdlc.py`, ~10916). That is also the only kind `/sdlc:setup` writes into a host.
    - `COMMAND_SLOTS_MODES` is `("bypassPermissions", "auto")`.
    - The existing capture, `tests/fixtures/shell-prefix/captured.json`, records only what Claude Code passes to the prefix. It says nothing about how the permission check sees the call.

    1. R1. A recorded capture, `tests/fixtures/shell-prefix/permissions.json`, shows how a real `claude` matches Bash permission rules when a `CLAUDE_CODE_SHELL_PREFIX` is set.
       - It holds `claude` (the dotted version), `date`, `how` (the recipe, as in `captured.json`) and `runs`.
       - `runs` covers two permission modes, `default` and `bypassPermissions`. For each of the four commands `allowed`, `denied`, `asked` and `plain`, it records `ran` (whether the command reached the prefix's log) and `refused` (whether the s
       - It holds no machine path: harness paths are swapped for placeholders, as in 374's capture.

### Call 9

Command:
    claude --help 2>&1 | grep -n -i "setting\|permission\|output-format\|allowed\|max-turns\|model\|bare" ; env | grep -i "^CLAUDE\|SDLC" | sed 's/=.*/=…/'
Exit: 0
Output:
    263:  --verbose                             Override the verbose setting
    281:                                        installation. Reads settings files in
    CLAUDECODE=…
    CLAUDE_CODE_BRIDGE_SESSION_ID=…
    CLAUDE_CODE_CHILD_SESSION=…
    CLAUDE_CODE_ENTRYPOINT=…
    CLAUDE_CODE_EXECPATH=…
    CLAUDE_CODE_SESSION_ATTENDED=…
    CLAUDE_CODE_SESSION_ID=…
    CLAUDE_CODE_STARTER_READS_FOLDER_SETTINGS=…
    CLAUDE_EFFORT=…
    CLAUDE_PID=…
    OLDPWD=…
    PWD=…
    SDLC_CPUS=…
    SDLC_MACHINE_HELD=…
    CLAUDE_CODE_AGENT=…
    CLAUDE_CODE_MESSAGING_SOCKET=…
    CLAUDE_CODE_MESSAGING_TOKEN=<redacted>
    CLAUDE_CODE_CHILD_NOTES_DIR=…

### Call 10

Command:
    claude --help 2>&1 | sed -n 150,165p; claude --help 2>&1 | sed -n 196,240p
Exit: 0
Output:
                                            themes, keybindings, and more) disabled
                                            — useful for troubleshooting a broken
                                            configuration. Admin-managed (policy)
                                            settings and the hooks of managed
                                            plugins still apply. Auth, model
                                            selection, built-in tools and plugins,
                                            and permissions work normally. Sets
                                            CLAUDE_CODE_SAFE_MODE=1.
      --session-id <uuid>                   Use a specific session ID for the
                                            conversation (must be a valid UUID)
      --setting-sources <sources>           Comma-separated list of setting sources
                                            to load (user, project, local).
      --settings <file-or-json>             Settings file or JSON string to load
                                            more settings from
      --strict-mcp-config                   Only use MCP servers from --mcp-config,
                                            ignoring all other MCP configurations
      --system-prompt <prompt>              System prompt to use for the session
      --system-prompt-snapshot <on|off>     Record the system prompt once per
                                            conversation and reuse it verbatim on
                                            every request and resume. on (the

### Call 11

Command:
    grep -n "def cmd_command_run" -A60 plugins/factory/scripts/factory.py | grep -n "subprocess\|_agent_shell\|argv\|script" | head; grep -n "def _agent_shell" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    11:7764-    `COMMAND_BUSY_EXIT` (R7). Any other script runs unheld (`_run_unheld()`)."""
    33:7786-                done = subprocess.run(
    34:7787-                    _agent_shell(command),
    57:7810-    arg("command", nargs="+", help="the script Claude Code hands its shell prefix"),
    7717:def _agent_shell(command: str) -> list[str]:
    7718-    """The argv that runs a script Claude Code handed `command-run` (R5): in the shell the Bash
    7719-    tool runs it in, `CLAUDE_CODE_SHELL`, else `SHELL`, each only when it is bash or zsh, else
    7720-    `bash`, so the script (its snapshot, its `eval` and its `pwd`) runs as Claude Code wrote it.
    7721-    A second shell launcher beside `_sh()`, for an agent's own commands alone, never a host's
    7722-    `[commands]`, which go through `_sh()`."""
    7723-    for name in ("CLAUDE_CODE_SHELL", "SHELL"):
    7724-        given = os.environ.get(name) or ""
    7725-        if PurePosixPath(given).name in ("bash", "zsh"):
    7726-            return [given, "-c", command]
    7727-    return ["bash", "-c", command]
    7728-
    7729-
    7730-@contextmanager
    7731-def command_hold(
    7732-    root: Path, machine: dict, change: str, level: str = "normal", record: Path | None = None,

### Call 12

Command:
    mkdir -p /tmp/sdlc376 && cd /tmp/sdlc376 && cat > prefix.sh <<'EOF'
    #!/bin/sh
    printf '%s\n--END--\n' "$*" >> /tmp/sdlc376/prefix.log
    exec bash -c "$*"
    EOF
    chmod +x prefix.sh && cat > settings.json <<'EOF'
    {"permissions": {"allow": ["Bash(echo sdlc-allowed:*)"], "deny": ["Bash(echo sdlc-denied:*)"], "ask": ["Bash(echo sdlc-asked:*)"]}}
    EOF
    cat > run.sh <<'EOF'
    #!/bin/sh
    # usage: run.sh <mode> ; writes /tmp/sdlc376/<mode>.jsonl and <mode>.log
    mode=$1
    rm -f /tmp/sdlc376/prefix.log
    mkdir -p /tmp/sdlc376/work && cd /tmp/sdlc376/work
    CLAUDE_CODE_SHELL_PREFIX=/tmp/sdlc376/prefix.sh claude -p --output-format stream-json --verbose \
      --setting-sources "" --settings /tmp/sdlc376/settings.json --strict-mcp-config \
      --permission-mode "$mode" --permission-prompts none --max-turns 12 --model haiku \
      "Run these four shell commands with the Bash tool, one Bash call each, in this order, even if one is refused: echo sdlc-allowed ; echo sdlc-denied ; echo sdlc-asked ; echo sdlc-plain . Do not combine them, do not retry a refused one, then reply done." \
      < /dev/null > /tmp/sdlc376/$mode.jsonl 2> /tmp/sdlc376/$mode.err
    echo "exit $?"
    cp /tmp/sdlc376/prefix.log /tmp/sdlc376/$mode.log 2>/dev/null || : > /tmp/sdlc376/$mode.log
    EOF
    chmod +x run.sh && ./run.sh default; tail -c 600 default.err; grep -c sdlc- default.log; grep -o 'echo sdlc-[a-z]*' default.log | sort -u
Exit: 0
Output:
    exit 0
    2
    echo sdlc-allowed
    echo sdlc-plain
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds

### Call 13

Command:
    cd /tmp/sdlc376 && python3 -c "
    import json
    for l in open('default.jsonl'):
        e=json.loads(l)
        if e.get('type')=='result': print(e.get('permission_denials')); print(e.get('result'))
        if e.get('type')=='system' and e.get('subtype')=='init': print(e.get('permissionMode'), e.get('claude_code_version'))
    "; cat default.log
Exit: 0
Output:
    default 2.1.346
    [{'tool_name': 'Bash', 'tool_use_id': 'toolu_0131tPzHASmcMpakk42iAfhQ', 'tool_input': {'command': 'echo sdlc-denied', 'description': 'Echo sdlc-denied'}}, {'tool_name': 'Bash', 'tool_use_id': 'toolu_01Qm8EUG8SpikSTd3q3zkZ98', 'tool_input':
    done

    Results of the four calls, in order:
    1. `echo sdlc-allowed`: ran, output `sdlc-allowed`.
    2. `echo sdlc-denied`: refused by permissions. Not retried.
    3. `echo sdlc-asked`: refused because it needs approval and this session has no approval surface. Not retried.
    4. `echo sdlc-plain`: ran, output `sdlc-plain`.
    source <home>/.claude/shell-snapshots/snapshot-zsh-1797247012880-874fxm.sh 2>/dev/null || true && { \builtin shopt -u extglob failglob || \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_Q
    --END--
    source <home>/.claude/shell-snapshots/snapshot-zsh-1797247012880-874fxm.sh 2>/dev/null || true && { \builtin shopt -u extglob failglob || \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_Q
    --END--
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds

### Call 14

Command:
    cd /tmp/sdlc376 && rm -rf work && sed -i.bak 's/echo sdlc-/touch sdlc-/g' settings.json run.sh && rm -f *.bak && cat settings.json && ./run.sh default && ./run.sh bypassPermissions; python3 -c "
    import json
    for m in ('default','bypassPermissions'):
        for l in open(m+'.jsonl'):
            e=json.loads(l)
            if e.get('type')=='system' and e.get('subtype')=='init': print(m, e.get('permissionMode'), e.get('claude_code_version'))
            if e.get('type')=='result': print([d['tool_input']['command'] for d in e.get('permission_denials') or []]); print(e.get('result'))
        print('ran:', sorted(set(__import__('re').findall(r\"eval 'touch (sdlc-\w+)'\", open(m+'.log').read()))))
    "; ls work
Exit: 0
Output:
    - `touch sdlc-allowed`: created.
    - `touch sdlc-denied`: refused by the permission system.
    - `touch sdlc-asked`: denied automatically because the session has no approval surface.
    - `touch sdlc-plain`: denied automatically. Claude Code asks before shell commands create files in the working directory, and no one could approve the prompt.

    I did not retry the refused commands. Approving the Bash prompts, or allowing `touch` in `/private/tmp/sdlc376/work`, would let the other two run.
    ran: ['sdlc-allowed']
    bypassPermissions bypassPermissions 2.1.346
    ['touch sdlc-denied', 'touch sdlc-asked']
    done

    Results of the four `touch` calls, in order:
    - `sdlc-allowed`: created
    - `sdlc-denied`: refused by the permission check, not retried
    - `sdlc-asked`: refused because it needs approval and this session has no approval surface, not retried
    - `sdlc-plain`: created
    ran: ['sdlc-allowed', 'sdlc-plain']
    sdlc-allowed
    sdlc-plain
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds

### Call 15

Command:
    cd /tmp/sdlc376 && cat > derive.py <<'EOF'
    import json, re, sys
    runs = {}
    version = None
    for mode in ("default", "bypassPermissions"):
        ran = set(re.findall(r"eval 'touch sdlc-(\w+)'", open(f"{mode}.log").read()))
        refused = set()
        for line in open(f"{mode}.jsonl"):
            e = json.loads(line)
            if e.get("type") == "system" and e.get("subtype") == "init":
                version = e["claude_code_version"]
                assert e["permissionMode"] == mode
            if e.get("type") == "result":
                for d in e.get("permission_denials") or []:
                    m = re.fullmatch(r"touch sdlc-(\w+)", d["tool_input"]["command"])
                    refused.add(m.group(1))
        runs[mode] = {k: {"ran": k in ran, "refused": k in refused}
                      for k in ("allowed", "denied", "asked", "plain")}
    out = {
        "claude": version,
        "date": "2026-12-14",
        "how": ("a nested `claude -p --output-format stream-json --verbose --setting-sources '' "
                "--strict-mcp-config --permission-prompts none --permission-mode <mode>` session in "
                "an empty scratch folder, its `--settings` holding allow `Bash(touch sdlc-allowed:*)`, "
                "deny `Bash(touch sdlc-denied:*)` and ask `Bash(touch sdlc-asked:*)`, and "
                "CLAUDE_CODE_SHELL_PREFIX naming a script that appended its argument to a log, then "
                "ran it; asked to run `touch sdlc-allowed`, `touch sdlc-denied`, `touch sdlc-asked` "
                "and `touch sdlc-plain`, one Bash call each; `ran` is whether the command's script "
                "reached the prefix's log, `refused` whether the result event's `permission_denials` "
                "listed it (`touch`, since `echo` is read-only and runs unasked)"),
        "runs": runs,
    }
    sys.stdout.write(json.dumps(out, indent=2) + "\n")
    EOF
    python3 derive.py > <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds/tests/fixtures/shell-prefix/permissions.json && cat <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds/tests/fixtures/shell-prefix/permissions.json
Exit: 0
Output:
          "allowed": {
            "ran": true,
            "refused": false
          },
          "denied": {
            "ran": false,
            "refused": true
          },
          "asked": {
            "ran": false,
            "refused": true
          },
          "plain": {
            "ran": true,
            "refused": false
          }
        }
      }
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds

### Call 16

Command:
    grep -rn "bash_rules\|command_slots(" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/376-bash-rules-keep-holds" | grep -v "^./tests/test_machine.py"
Exit: 0
Output:
    .sdlc/work/376-bash-rules-keep-holds/spec.md:36:4. R4. `bash_rules()` says more about each settings file it names:
    .sdlc/work/376-bash-rules-keep-holds/spec.md:42:   Check: `test_a_settings_file_is_read_for_bash_rules` is extended to assert the kinds for each of its current cases. `test_every_settings_source_is_read_for_bash_rules` keeps passing on the
    .sdlc/work/376-bash-rules-keep-holds/spec.md:64:10. R10. Four places say the same thing about how rules match: the comment above `COMMAND_SLOTS_FROM`, `bash_rules()`'s and `command_slots()`'s docstrings, the factory README's *Per-command sl
    .sdlc/work/376-bash-rules-keep-holds/spec.md:91:**Reading the rules (R4).** `bash_rules()` keeps its job and its sources (`settings_sources()`, `_settings_files()`). For each named file it now returns what it found, e.g. `(path, kinds)` whe
    .sdlc/work/376-bash-rules-keep-holds/spec.md:93:**Deciding (R5–R7, R9).** `command_slots()` keeps its order for the rule-free checks: Windows, the host's prefix, the pool and the mode, then `prefix_settings()`. Then it reads the version onc
    .sdlc/work/376-bash-rules-keep-holds/spec.md:107:**Docs (R10).** The builder writes the one sentence the finding gives and puts it in all four places. The `checks.md` section greps for it. `AGENTS.md`'s map ("the session whole wherever that
    .sdlc/work/376-bash-rules-keep-holds/intent.md:24:starts holds its weight of the machine only while a Bash command runs. But `command_slots()`
    .sdlc/work/376-bash-rules-keep-holds/intent.md:26:`bash_rules()` finds any Bash permission rule in any settings file the session reads (363's D6,
    .sdlc/work/376-bash-rules-keep-holds/intent.md:42:  evidence, and the code comment, the README and `bash_rules()`'s docstring say the same thing.
    .sdlc/work/376-bash-rules-keep-holds/intent.md:43:- `command_slots()` falls back only for a rule whose answer the wrapper could change: if rules
    .sdlc/work/376-bash-rules-keep-holds/intent.md:56:- **Files & components:** `plugins/factory/scripts/factory.py` (`bash_rules()`, `command_slots()`,
    .sdlc/work/376-bash-rules-keep-holds/runs/spec-questions.md:4:- **Resolved: unreadable files (Q3).** Yes, they fall back whatever the finding (R5–R7), as `bash_rules()` already names them (374 R12). A file whose rules can't be known might h
    .sdlc/work/376-bash-rules-keep-holds/runs/spec-draft.md:19:- `command_slots()` (`plugins/factory/scripts/factory.py`, ~7511) returns None whenever `bash_rules()` names any file, before it reads the `claude` version.
    .sdlc/work/376-bash-rules-keep-holds/runs/spec-draft.md:20:- `bash_rules()` (~7476) names a file for any `Bash`/`Bash(...)` rule in `allow`, `deny` or `ask`, and for a file whose rules can't be known (374 R12).
    .sdlc/work/376-bash-rules-keep-holds/runs/spec-draft.md:36:4. R4. `bash_rules()` says more about each settings file it names:
    .sdlc/work/376-bash-rules-keep-holds/runs/spec-draft.md:42:   Check: `test_a_settings_file_is_read_for_bash_rules` is extended to assert the kinds for each of its current cases. `test_every_settings_source_is_read_for_bash_rules` keeps pass
    .sdlc/work/376-bash-rules-keep-holds/runs/spec-draft.md:64:10. R10. Four places say the same thing about how rules match: the comment above `COMMAND_SLOTS_FROM`, `bash_rules()`'s and `command_slots()`'s docstrings, the factory README's *Per
    .sdlc/work/376-bash-rules-keep-holds/runs/spec-draft.md:91:**Reading the rules (R4).** `bash_rules()` keeps its job and its sources (`settings_sources()`, `_settings_files()`). For each named file it now returns what it found, e.g. `(path,
    .sdlc/work/376-bash-rules-keep-holds/runs/spec-draft.md:93:**Deciding (R5–R7, R9).** `command_slots()` keeps its order for the rule-free checks: Windows, the host's prefix, the pool and the mode, then `prefix_settings()`. Then it reads the
    .sdlc/work/376-bash-rules-keep-holds/runs/spec-draft.md:107:**Docs (R10).** The builder writes the one sentence the finding gives and puts it in all four places. The `checks.md` section greps for it. `AGENTS.md`'s map ("the session whole wh

### Call 17

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k "permission_capture or capture_gives or finding_is_the" 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_machine.py::test_a_capture_gives_its_finding[mixed bypass]
    FAILED tests/test_machine.py::test_a_capture_gives_its_finding[a missing mode]
    FAILED tests/test_machine.py::test_a_capture_gives_its_finding[a missing command]
    FAILED tests/test_machine.py::test_the_finding_is_the_captures - AttributeErr...
    7 failed, 1 passed, 333 deselected in 2.43s

### Call 18

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k "permission_capture or capture_gives or finding_is_the" 2>&1 | tail -3
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 333 deselected in 0.21s

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    old = s[s.index('@pytest.mark.parametrize(\n    ("text", "named"),'):s.index("def test_a_rule_in_the_main_checkouts_settings_falls_back")]
    new = '''NARROW = {"allow", "allow-narrow"}


    @pytest.mark.parametrize(
        ("text", "kinds"),
        [('{"permissions": {"allow": ["Bash(npm test)"]}}', NARROW),
         ('{"permissions": {"deny": [" Bash "]}}', {"deny"}),
         ('{"permissions": {"allow": ["Read", "Bashful(x)"]}}', None),
         ('{"permissions": {"allow": [7]}}', {"unknown"}), ('{"permissions": []}', {"unknown"}),
         ('{"model": "x"}', None), ("[]", {"unknown"}), ("{not json", {"unknown"}),
         ('{"permissions": {"allow": "Bash"}}', {"unknown"}),
         ('{"permissions": {"deny": 7}}', {"unknown"}),
         ('{"permissions": {"ask": "Read"}}', {"unknown"}),
         ('{"permissions": {"allow": null}}', None),
         ('{"permissions": {"allow": ["Bash", " Bash() "]}}', {"allow"}),
         ('{"permissions": {"allow": ["Bash(*)"]}}', NARROW),
         ('{"permissions": {"allow": ["Bash"], "ask": ["Bash(git push:*)"]}}', {"allow", "ask"}),
         ('{"permissions": {"allow": ["Bash(ls)", 7]}}', {"unknown"})],
    )  # fmt: skip
    def test_a_settings_file_is_read_for_bash_rules(tmp_path, slots_on, text, kinds) -> None:
        """D6, 376 R4: a settings file holding a Bash rule is named with the lists that hold one
        (`allow`, `deny`, `ask`), and `allow-narrow` unless every Bash `allow` rule is the bare `Bash`;
        one whose rules can't be known (not a JSON object, rules of another shape, a list that is no
        list, a rule that is no string, 374 R12) is named as `unknown`; one with no Bash rule isn't."""
        path = slots_on["user"] / "settings.json"
        _settings(path, {})
        path.write_text(text, encoding="utf-8")
        assert factory.bash_rules(tmp_path) == ([] if kinds is None else [(path.as_posix(), kinds)])


    '''
    s = s.replace(old, new)
    s = s.replace('''    assert factory.bash_rules(linked) == [path.as_posix()]''', '''    assert factory.bash_rules(linked) == [(path.as_posix(), NARROW)]''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k "read_for_bash_rules" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_machine.py::test_every_settings_source_is_read_for_bash_rules[managed folder]
    FAILED tests/test_machine.py::test_every_settings_source_is_read_for_bash_rules[home]
    22 failed, 3 passed, 320 deselected in 2.74s

### Call 20

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k "read_for_bash_rules or fall_back or main_checkouts or are_on_at" 2>&1 | tail -3
Exit: 0
Output:
    .......................................                                  [100%]
    39 passed, 306 deselected in 6.44s

### Call 21

Command:
    sed -n '/^def _pool/,/^def _hold_slots/p' tests/test_machine.py; grep -n "^ROOT\|^NAME" tests/test_machine.py
Exit: 0
Output:
    def _pool(tmp_path: Path, monkeypatch, slots: int = 4, mode: str | None = None) -> Path:
        """A change on a host whose base branch sets `[machine] slots` (and `mode`, when given), with
        a `runs/` folder."""
        root = _change(tmp_path)
        top = f'mode = "{mode}"\n\n' if mode else ""
        _on_main(root, f"{top}[machine]\nslots = {slots}\n")
        (root / ".sdlc" / "work" / NAME / "runs").mkdir()
        monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
        return root


    def _hold_slots(stack: ExitStack, root: Path, ks) -> list[int]:

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()

    old_list = '''FALLBACKS = [
        "no pool", "windows", "a host's prefix", "a settings file's prefix", "mode acceptEdits",
        "a user's Bash rule",
        "a project's Bash rule", "a managed Bash rule", "no version", "an old version", "turned off",
    ]  # fmt: skip


    @pytest.mark.parametrize("why", FALLBACKS)
    def test_command_slots_fall_back_to_the_whole_session_hold(
        tmp_path, capsys, monkeypatch, slots_on, why
    ) -> None:
        """R1, D6, D7, 374 R2: with no pool, on Windows, or with a
        `CLAUDE_CODE_SHELL_PREFIX` of the host's; with a `mode` neither `bypassPermissions` nor
        `auto`, or a Bash rule in any settings file the session reads; with a `claude` whose version
        won't read or is older than `COMMAND_SLOTS_FROM`, or one `COMMAND_SLOTS_OFF` names: the
        session holds its weight for its whole life, as before."""
        root = _pool(tmp_path, monkeypatch, mode="acceptEdits" if why.startswith("mode") else None)
    '''
    new_list = '''FALLBACKS = [
        "no pool", "windows", "a host's prefix", "a settings file's prefix", "mode acceptEdits",
        "a user's Bash rule",
        "a project's Bash rule", "a managed Bash rule", "no version", "an old version", "turned off",
    ]  # fmt: skip
    RULE_CASES = ("a user's Bash rule", "a project's Bash rule", "a managed Bash rule")
    # How a Bash rule's finding goes missing (376 R7): none recorded, or a `claude` older than it.
    UNFOUND = ("no finding", "older than the finding")


    def _unfound(monkeypatch, how: str) -> None:
        """Take the finding away as `how` says: `RULES_MATCH` None, or `RULES_MATCH_FROM` just past
        the running `claude` (which `slots_on` gives as `COMMAND_SLOTS_FROM`)."""
        if how == "no finding":
            monkeypatch.setattr(factory, "RULES_MATCH", None)
        else:
            monkeypatch.setattr(factory, "RULES_MATCH_FROM", (*NEW[:-1], NEW[-1] + 1))


    @pytest.mark.parametrize(
        ("why", "unfound"),
        [(w, u) for w in FALLBACKS for u in (UNFOUND if w in RULE_CASES else (None,))],
    )
    def test_command_slots_fall_back_to_the_whole_session_hold(
        tmp_path, capsys, monkeypatch, slots_on, why, unfound
    ) -> None:
        """R1, D6, D7, 374 R2, 376 R7, R9: with no pool, on Windows, or with a
        `CLAUDE_CODE_SHELL_PREFIX` of the host's; with a `mode` neither `bypassPermissions` nor
        `auto`; with a Bash rule in any settings file the session reads where no finding holds for
        the running `claude` (none recorded, or one from a newer `claude`); with a `claude` whose
        version won't read or is older than `COMMAND_SLOTS_FROM`, or one `COMMAND_SLOTS_OFF` names:
        the session holds its weight for its whole life, as before."""
        root = _pool(tmp_path, monkeypatch, mode="acceptEdits" if why.startswith("mode") else None)
        if unfound is not None:
            _unfound(monkeypatch, unfound)
    '''
    assert old_list in s
    s = s.replace(old_list, new_list)

    old_main = '''def test_a_rule_in_the_main_checkouts_settings_falls_back(tmp_path, monkeypatch, slots_on) -> None:
        """374 R9: from a linked worktree, a Bash rule in the main checkout's `settings.local.json`,
        then in its `settings.json`, makes the session fall back; with neither it doesn't."""
        root = _pool(tmp_path, monkeypatch)
    '''
    new_main = '''@pytest.mark.parametrize("unfound", UNFOUND)
    def test_a_rule_in_the_main_checkouts_settings_falls_back(
        tmp_path, monkeypatch, slots_on, unfound
    ) -> None:
        """374 R9, 376 R7: from a linked worktree, with no finding for the running `claude`, a Bash
        rule in the main checkout's `settings.local.json`, then in its `settings.json`, makes the
        session fall back; with neither it doesn't."""
        root = _pool(tmp_path, monkeypatch)
        _unfound(monkeypatch, unfound)
    '''
    assert old_main in s
    s = s.replace(old_main, new_main)

    anchor = "SOURCES = [\"user\", \"user local\""
    add = '''# A settings file's permissions, by the kind of Bash rule it holds (376 R5, R6).
    RULE_KINDS = {
        "allow": {"allow": ["Bash(ls:*)"]},
        "bare allow": {"allow": ["Bash"]},
        "deny": {"deny": ["Bash(git push:*)"]},
        "ask": {"ask": ["Bash(rm:*)"]},
        "unknown": {"allow": "Bash"},
    }


    def _rules_plan(tmp_path, monkeypatch, finding, mode: str, permissions: dict) -> dict | None:
        """The plan `command_slots()` gives a session with `permissions` in the project's settings,
        under `finding`, in `mode`."""
        root = _pool(tmp_path, monkeypatch, mode=mode)
        monkeypatch.setattr(factory, "RULES_MATCH", finding)
        _settings(root / ".claude" / "settings.json", permissions)
        return factory.command_slots(root, NAME, "normal", None)


    @pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
    @pytest.mark.parametrize("kind", ["allow", "deny", "ask", "unknown"])
    def test_rules_matching_the_command_keep_holds(tmp_path, monkeypatch, slots_on, kind, mode):
        """376 R5: where Bash rules match the agent's own command, a rule of any kind leaves holds
        per command in either mode; a file whose rules can't be known still falls back."""
        plan = _rules_plan(tmp_path, monkeypatch, "command", mode, RULE_KINDS[kind])
        assert (plan is None) is (kind == "unknown")


    WRAPPER_FALLS_BACK = {"allow": {"auto"}, "bare allow": set(), "deny": {"auto", "bypassPermissions"},
                          "ask": {"auto", "bypassPermissions"},
                          "unknown": {"auto", "bypassPermissions"}}  # fmt: skip


    @pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
    @pytest.mark.parametrize("kind", list(RULE_KINDS))
    def test_rules_matching_the_wrapper_fall_back_only_where_they_could_change(
        tmp_path, monkeypatch, slots_on, kind, mode
    ) -> None:
        """376 R6: where Bash rules match the wrapper, a `deny` or `ask` rule, or a file whose rules
        can't be known, falls back in either mode; an `allow` rule falls back under `auto` unless it
        is the bare `Bash`, and leaves holds per command under `bypassPermissions`."""
        plan = _rules_plan(tmp_path, monkeypatch, "wrapper", mode, RULE_KINDS[kind])
        assert (plan is None) is (mode in WRAPPER_FALLS_BACK[kind])


    @pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
    @pytest.mark.parametrize("finding", ["command", "wrapper", None])
    def test_this_repos_own_rules_hold_per_command(tmp_path, monkeypatch, slots_on, finding, mode):
        """376 R8: this repo's own `.claude/settings.json`, as it is, keeps holds per command under
        the `command` finding, under `wrapper` only in `bypassPermissions`, and under none in neither."""
        root = _pool(tmp_path, monkeypatch, mode=mode)
        monkeypatch.setattr(factory, "RULES_MATCH", finding)
        own = root / ".claude" / "settings.json"
        own.parent.mkdir(parents=True, exist_ok=True)
        own.write_bytes((ROOT / ".claude" / "settings.json").read_bytes())
        assert factory.bash_rules(root), "the repo's settings hold Bash rules"
        on = finding == "command" or (finding == "wrapper" and mode == "bypassPermissions")
        assert (factory.command_slots(root, NAME, "normal", None) is not None) is on


    '''
    i = s.index(anchor)
    s = s[:i] + add + s[i:]
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k "keep_holds or could_change or own_rules or fall_back_to_the_whole or main_checkouts" 2>&1 | grep -E "FAILED|passed|failed" | head -30
Exit: 0
Output:
    FAILED tests/test_machine.py::test_rules_matching_the_command_keep_holds[allow-auto]
    FAILED tests/test_machine.py::test_rules_matching_the_command_keep_holds[allow-bypassPermissions]
    FAILED tests/test_machine.py::test_rules_matching_the_command_keep_holds[deny-auto]
    FAILED tests/test_machine.py::test_rules_matching_the_command_keep_holds[deny-bypassPermissions]
    FAILED tests/test_machine.py::test_rules_matching_the_command_keep_holds[ask-auto]
    FAILED tests/test_machine.py::test_rules_matching_the_command_keep_holds[ask-bypassPermissions]
    FAILED tests/test_machine.py::test_rules_matching_the_wrapper_fall_back_only_where_they_could_change[allow-bypassPermissions]
    FAILED tests/test_machine.py::test_rules_matching_the_wrapper_fall_back_only_where_they_could_change[bare allow-auto]
    FAILED tests/test_machine.py::test_rules_matching_the_wrapper_fall_back_only_where_they_could_change[bare allow-bypassPermissions]
    FAILED tests/test_machine.py::test_this_repos_own_rules_hold_per_command[command-auto]
    FAILED tests/test_machine.py::test_this_repos_own_rules_hold_per_command[command-bypassPermissions]
    FAILED tests/test_machine.py::test_this_repos_own_rules_hold_per_command[wrapper-bypassPermissions]
    12 failed, 28 passed, 333 deselected in 9.12s

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = '''    where = _slot_dir(root)
        if where is None or load_config(root)[0]["mode"] not in COMMAND_SLOTS_MODES:
            return None
        if prefix_settings(root):'''
    b = '''    where = _slot_dir(root)
        mode = load_config(root)[0]["mode"] if where is not None else None
        if mode not in COMMAND_SLOTS_MODES:
            return None
        if prefix_settings(root):'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    s = s.replace('''    if rules_fall_back(bash_rules(root), finding, load_config(root)[0]["mode"]):''', '''    if rules_fall_back(bash_rules(root), finding, mode):''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k "keep_holds or could_change or own_rules or fall_back_to_the_whole or main_checkouts or bash_rules or env_prefix or are_on_at or capture or finding" 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 87%]
    ..........                                                               [100%]
    82 passed, 291 deselected in 12.36s

### Call 24

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 96%]
    .............                                                            [100%]
    373 passed in 83.94s (0:01:23)

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    a = '''session thinking. The prefix is applied as the command runs, so the host's permission rules still
      match the agent's own command. A Bash call'''
    b = '''session thinking. Bash permission rules match the agent's own command, not the wrapper, as seen on
      Claude Code 2.1.346: a recorded capture (`tests/fixtures/shell-prefix/permissions.json`) shows
      an `allow`, `deny` and `ask` rule each binding as it would with no prefix, so a host's Bash rules
      leave holds per command, and nothing is newly allowed or refused. A Bash call'''
    assert a in s; s = s.replace(a, b)
    a = '''  neither `bypassPermissions` nor `auto`, or any settings file the session reads (the user's, the
      project's, from a linked worktree the main checkout's, or a managed one) holds a Bash permission
      rule; with a `claude` older than 2.1.346; or once'''
    b = '''  neither `bypassPermissions` nor `auto`; where any settings file the session reads (the user's,
      the project's, from a linked worktree the main checkout's, or a managed one) has rules that
      can't be known (no JSON object, or permission lists of another shape); with a `claude` older
      than 2.1.346, where any Bash permission rule in those files falls back too, since no finding
      covers it; or once'''
    assert a in s; s = s.replace(a, b)
    p.write_text(s)

    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    a = '''the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`, so permission rules
    still match the agent's own command; a UI reviewer's'''
    b = '''the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`. Bash permission
    rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346, so a host's
    `allow`, `deny` and `ask` rules bind as they would with no prefix; a UI reviewer's'''
    assert a in s; s = s.replace(a, b)
    a = '''`bypassPermissions` nor `auto`, a Bash permission rule in any settings file the session reads,
    the main checkout's included, a `claude` older than 2.1.346, or one'''
    b = '''`bypassPermissions` nor `auto`, a settings file the session reads, the main checkout's included,
    whose rules can't be known, a `claude` older than 2.1.346, with any Bash permission rule falling
    back too below that version, which no finding covers, or one'''
    assert a in s; s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "agent's own command" plugins/factory/scripts/factory.py plugins/factory/README.md docs/REFERENCE.md
Exit: 0
Output:
    plugins/factory/README.md:369:  session thinking. Bash permission rules match the agent's own command, not the wrapper, as seen on
    plugins/factory/scripts/factory.py:7371:# rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346. So a
    plugins/factory/scripts/factory.py:7544:    known, always; with no `finding`, every file; where rules match the agent's own command, no
    plugins/factory/scripts/factory.py:7581:    match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346
    plugins/factory/scripts/factory.py:7791:    A second shell launcher beside `_sh()`, for an agent's own commands alone, never a host's
    docs/REFERENCE.md:307:rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346, so a host's

### Call 26

Command:
    grep -n "as seen on" plugins/factory/scripts/factory.py; sed -n 7518,7524p plugins/factory/scripts/factory.py; sed -n 383,392p plugins/factory/README.md
Exit: 0
Output:
    7371:# rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346. So a
    7511:    command, not the wrapper, as seen on Claude Code 2.1.346 (`RULES_MATCH`), so what each kind
    7581:    match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346
                named.append((path.as_posix(), unknown))
                continue
            lists = {k: (rules or {}).get(k) for k in ("allow", "deny", "ask")}
            if any(v is not None and not isinstance(v, list) for v in lists.values()):
                named.append((path.as_posix(), unknown))
                continue
            if any(not isinstance(r, str) for v in lists.values() for r in v or []):
      wherever this can't be relied on: on Windows; where the host set a `CLAUDE_CODE_SHELL_PREFIX` of
      its own, in the environment or in any settings file's `env`; where the base branch's `mode` is
      neither `bypassPermissions` nor `auto`; where any settings file the session reads (the user's,
      the project's, from a linked worktree the main checkout's, or a managed one) has rules that
      can't be known (no JSON object, or permission lists of another shape); with a `claude` older
      than 2.1.346, where any Bash permission rule in those files falls back too, since no finding
      covers it; or once a session's audit found a Bash call
      that ran without its slot. That audit writes `sdlc-factory-command-slots-off.json` in the git
      common dir, naming the `claude` version, and `agent` says so in a `note`. A newer `claude` tries
      again; deleting the file does too. With no pool, neither way holds anything.

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    a = '''  can't be known (no JSON object, or permission lists of another shape); with a `claude` older
      than 2.1.346, where any Bash permission rule in those files falls back too, since no finding
      covers it; or once a session's audit found a Bash call
      that ran without its slot.'''
    b = '''  can't be known (no JSON object, or permission lists of another shape); with a `claude` older
      than 2.1.346, which no finding covers either, so a Bash permission rule would fall back there
      too; or once a session's audit found a Bash call that ran without its slot.'''
    assert a in s; s = s.replace(a, b); p.write_text(s)
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = '''    that is no string, 374 R12) is named as `unknown` alone (D6). Bash rules match the agent's own
        command, not the wrapper, as seen on Claude Code 2.1.346 (`RULES_MATCH`), so what each kind
        means for the per-command hold is `rules_fall_back()`'s."""'''
    b = '''    that is no string, 374 R12) is named as `unknown` alone (D6). Bash permission rules match the
        agent's own command, not the wrapper, as seen on Claude Code 2.1.346 (`RULES_MATCH`), so what
        each kind means for the per-command hold is `rules_fall_back()`'s."""'''
    assert a in s; s = s.replace(a, b)
    a = '''    prefix could change the answer to (`bash_rules()`, `rules_fall_back()`, D6, 376): Bash rules
        match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346'''
    b = '''    prefix could change the answer to (`bash_rules()`, `rules_fall_back()`, D6, 376): Bash
        permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346'''
    assert a in s; s = s.replace(a, b)
    p.write_text(s)
    EOF
    mkdir -p /tmp/sdlc376 && cat > .sdlc/work/376-bash-rules-keep-holds/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. The landing reruns every one from the checkout root before
    > it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
    > and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The docs state the recorded finding

    The comment above `RULES_MATCH`, `bash_rules()`'s and `command_slots()`'s docstrings, the factory
    README and REFERENCE.md state the recorded finding with its version, and none says the opposite or
    the old claim; only a revert of the prose could fail it.

    ```sh
    said="Bash permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346"
    flat() { sed 's/^[[:space:]]*#[[:space:]]*//' "$1" | tr -s '[:space:]' ' '; }
    test "$(flat plugins/factory/scripts/factory.py | grep -oF "$said" | wc -l)" -ge 3 &&
    flat plugins/factory/README.md | grep -qF "$said" &&
    flat docs/REFERENCE.md | grep -qF "$said" &&
    grep -q '^RULES_MATCH = "command"$' plugins/factory/scripts/factory.py &&
    ! cat plugins/factory/scripts/factory.py plugins/factory/README.md docs/REFERENCE.md | tr -s '[:space:]' ' ' | grep -qiE "still match the (model|agent)'s own command|rules match the wrapper"
    ```
    EOF
    sed -n '/^```sh$/,/^```$/p' .sdlc/work/376-bash-rules-keep-holds/checks.md | sed '1d;$d' > /tmp/sdlc376/check.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 28

Command:
    uv run --quiet --script scripts/sdlc.py checks --help 2>&1 | head -15
Exit: 0
Output:
    usage: sdlc.py checks [-h] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    options:
      -h, --help  show this help message and exit

### Call 29

Command:
    uv run --quiet --script scripts/sdlc.py checks 376
Exit: 0
Output:
    {
      "change": "376-bash-rules-keep-holds",
      "path": "checks.md",
      "exists": true,
      "checks": [
        {
          "name": "The docs state the recorded finding",
          "command": "said=\"Bash permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346\"\nflat() { sed 's/^[[:space:]]*#[[:space:]]*//' \"$1\" | tr -s '[:space:]' ' '; }\ntest \"$(flat plugins/factory/
        }
      ],
      "problems": []
    }

### Call 30

Command:
    sh /tmp/sdlc376/check.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 31

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py
Exit: 1
Output:
         |
    1809 |     assert factory.RULES_MATCH == factory.rules_finding(captured)
         -     assert factory.RULES_MATCH_FROM == tuple(int(n) for n in captured["claude"].split("."))
    1810 +     assert tuple(int(n) for n in captured["claude"].split(".")) == factory.RULES_MATCH_FROM
    1811 |
         |

    E501 Line too long (101 > 100)
        --> tests/test_machine.py:2164:101
         |
    2162 | def test_this_repos_own_rules_hold_per_command(tmp_path, monkeypatch, slots_on, finding, mode):
    2163 |     """376 R8: this repo's own `.claude/settings.json`, as it is, keeps holds per command under
    2164 |     the `command` finding, under `wrapper` only in `bypassPermissions`, and under none in neither."""
         |                                                                                                     ^
    2165 |     root = _pool(tmp_path, monkeypatch, mode=mode)
    2166 |     monkeypatch.setattr(factory, "RULES_MATCH", finding)
         |

    Found 6 errors.
    [*] 2 fixable with `--fix`.

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('''    try:
            seen = {(m, c, k): runs[m][c][k] is True for m in ("default", "bypassPermissions")
                    for c in ("allowed", "denied", "asked", "plain") for k in ("ran", "refused")}  # fmt: skip
    ''', '''    modes, commands = ("default", "bypassPermissions"), ("allowed", "denied", "asked", "plain")
        try:
            seen = {(m, c, k): runs[m][c][k] is True
                    for m in modes for c in commands for k in ("ran", "refused")}  # fmt: skip
    '''),
    ('''            if kind == "allow" and any(re.sub(r"\\s", "", r) not in ("Bash", "Bash()") for r in bash):
                    kinds.add("allow-narrow")''', '''            bare = ("Bash", "Bash()")
                if kind == "allow" and any(re.sub(r"\\s", "", r) not in bare for r in bash):
                    kinds.add("allow-narrow")'''),
    ]
    for a, b in reps:
        assert a in s, a; s = s.replace(a, b)
    p.write_text(s)
    p = Path("tests/test_machine.py")
    s = p.read_text()
    reps = [
    ('''            assert isinstance(seen["ran"], bool) and isinstance(seen["refused"], bool), (mode, command)''',
     '''            assert isinstance(seen["ran"], bool), (mode, command)
                assert isinstance(seen["refused"], bool), (mode, command)'''),
    ('''    assert factory.RULES_MATCH == factory.rules_finding(captured)
        assert factory.RULES_MATCH_FROM == tuple(int(n) for n in captured["claude"].split("."))''',
     '''    assert factory.rules_finding(captured) == factory.RULES_MATCH
        assert tuple(int(n) for n in captured["claude"].split(".")) == factory.RULES_MATCH_FROM'''),
    ('''    """376 R8: this repo's own `.claude/settings.json`, as it is, keeps holds per command under
        the `command` finding, under `wrapper` only in `bypassPermissions`, and under none in neither."""''',
     '''    """376 R8: this repo's own `.claude/settings.json`, as it is, keeps holds per command under
        the `command` finding, under `wrapper` only in `bypassPermissions`, under none in neither."""'''),
    ]
    for a, b in reps:
        assert a in s, a; s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_machine.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py && git diff --stat
Exit: 0
Output:
    1 file reformatted, 1 file left unchanged
    All checks passed!
     docs/REFERENCE.md                  |  10 +-
     plugins/factory/README.md          |  15 ++-
     plugins/factory/scripts/factory.py | 115 +++++++++++++++----
     tests/test_machine.py              | 218 ++++++++++++++++++++++++++++++++-----
     4 files changed, 301 insertions(+), 57 deletions(-)
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, tests/test_machine.py. Call Read before editing.]

### Call 33

Command:
    git diff -U0 plugins/factory/scripts/factory.py | sed -n 1,200p | grep -n "^[+-]" | sed -n 20,60p
Exit: 0
Output:
    47:+def bash_rules(root: Path) -> list[tuple[str, frozenset[str]]]:
    49:-    rule for the Bash tool, in `allow`, `deny` or `ask`; a file whose rules can't be known (no
    50:-    JSON object, a `permissions` that is no object, or an `allow`, `deny` or `ask` present and no
    51:-    list, 374 R12) is named too (D6)."""
    52:+    rule for the Bash tool, each with its kinds (376 R4): the lists holding one, of `allow`,
    53:+    `deny` and `ask`, and `allow-narrow` when a Bash `allow` rule is other than the bare `Bash`
    54:+    (`Bash` or `Bash()`; `Bash(*)` is narrow). A file whose rules can't be known (no JSON object,
    55:+    a `permissions` that is no object, an `allow`, `deny` or `ask` present and no list, or a rule
    56:+    that is no string, 374 R12) is named as `unknown` alone (D6). Bash permission rules match the
    57:+    agent's own command, not the wrapper, as seen on Claude Code 2.1.346 (`RULES_MATCH`), so what
    58:+    each kind means for the per-command hold is `rules_fall_back()`'s."""
    59:+    unknown = frozenset({"unknown"})
    61:-            named.append(path.as_posix())
    62:+            named.append((path.as_posix(), unknown))
    64:-        lists = [(rules or {}).get(k) for k in ("allow", "deny", "ask")]
    65:-        if any(v is not None and not isinstance(v, list) for v in lists):
    66:-            named.append(path.as_posix())
    67:+        lists = {k: (rules or {}).get(k) for k in ("allow", "deny", "ask")}
    68:+        if any(v is not None and not isinstance(v, list) for v in lists.values()):
    69:+            named.append((path.as_posix(), unknown))

### Call 34

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k "keep_holds or could_change or own_rules or fall_back_to_the_whole or main_checkouts or bash_rules or env_prefix or are_on_at or capture or finding or marker_for_another" 2>&1 | tail -2
Exit: 0
Output:
    ...........                                                              [100%]
    83 passed, 290 deselected in 13.33s

### Call 35

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_nothing_local.py tests/test_modules.py tests/test_windows.py 2>&1 | tail -2
Exit: 0
Output:
    ...............................................                          [100%]
    407 passed in 28.81s

### Call 36

Command:
    grep -ln "Per-command slots\|machine's share\|2.1.346\|still match" tests/*.py
Exit: 0
Output:
    tests/test_evidence_record.py
    tests/test_factory_gate.py
    tests/test_hand_gate.py
    tests/test_land.py
    tests/test_machine.py
    tests/test_modules.py

### Call 37

Command:
    grep -n "Per-command slots\|machine's share\|2.1.346\|still match" tests/test_evidence_record.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_land.py | head
Exit: 0
Output:
    tests/test_factory_gate.py:1186:# ---------------------------------------------------------- the machine's share (237)
    tests/test_hand_gate.py:1124:# ---------------------------------------------------------- the machine's share (237)
    tests/test_evidence_record.py:334:    a citation still matches the call it names."""
    tests/test_land.py:3008:    assert "dropped" in undone[1], "a proposal on the note's first line still matches"

### Call 38

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py 2>&1 | tail -2
Exit: 0
Output:
    .............                                                            [100%]
    373 passed in 84.16s (0:01:24)

### Call 39

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py
Exit: 0
Output:
    ........................................................................ [ 19%]
    ........................................................................ [ 38%]
    ........................................................................ [ 57%]
    ........................................................................ [ 77%]
    ........................................................................ [ 96%]
    .............                                                            [100%]
    373 passed in 83.85s (0:01:23)

### Call 40

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_nothing_local.py tests/test_modules.py tests/test_windows.py
Exit: 0
Output:
    ........................................................................ [ 17%]
    ........................................................................ [ 35%]
    ........................................................................ [ 53%]
    ........................................................................ [ 70%]
    ........................................................................ [ 88%]
    ...............................................                          [100%]
    407 passed in 27.78s

### Call 41

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

## Run 2

Session: b2624b17-69f0-4af7-a6b7-1b898bddf31d
Task: direct

### Call 1

Command:
    cat .sdlc/work/376-bash-rules-keep-holds/decisions.md 2>/dev/null; ls .sdlc/work/376-bash-rules-keep-holds/ .sdlc/work/376-bash-rules-keep-holds/build 2>/dev/null; git status --short
Exit: 0
Output:
    .sdlc/work/376-bash-rules-keep-holds/:
    build
    checks.md
    decisions.md
    intent.md
    notes.md
    plan.md
    runs
    spec.md

    .sdlc/work/376-bash-rules-keep-holds/build:
    round-1.evidence.md
    round-1.files
    round-1.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M tests/test_machine.py
    ?? .sdlc/work/376-bash-rules-keep-holds/
    ?? tests/fixtures/shell-prefix/permissions.json

### Call 2

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k "keep_holds or could_change or own_rules or fall_back_to_the_whole or main_checkouts or read_for_bash_rules"
Exit: 0
Output:
    .................................................................        [100%]
    65 passed, 308 deselected in 12.60s

## Run 3

Session: b2624b17-69f0-4af7-a6b7-1b898bddf31d
Task: decided

### Call 1

Command:
    cat .sdlc/work/376-bash-rules-keep-holds/decisions.md; grep -n "def test_rules_matching_the_command_keep_holds" -A6 tests/test_machine.py
Exit: 0
Output:
    # Decisions

    - [x] R1 (person, direction): keep deny and ask rules falling back whatever the finding, and lift only allow rules
    - [x] D1 (builder round 1, blocking): Follow the direction R1 (deny and ask rules fall back whatever the finding; only allow rules are lifted) over spec R5 (any Bash rule keeps holds on under the `command` finding)? Recommend following R1 o
      - OPTION: follow R1 over R5 — `deny` and `ask` keep binding even if a later `claude` changes how it matches; a host with a `deny` or `ask` Bash rule keeps the whole-session hold
      - OPTION: keep R5 — such hosts also get per-command holds; a later matcher change could unbind their `deny` rules until someone reruns the capture
      - WHY: it is the safer of the two for a host's `deny` rules, and only a few hosts lose per-command holds, since `/sdlc:setup` writes only `allow` rules
    2137:def test_rules_matching_the_command_keep_holds(tmp_path, monkeypatch, slots_on, kind, mode):
    2138-    """376 R5: where Bash rules match the agent's own command, a rule of any kind leaves holds
    2139-    per command in either mode; a file whose rules can't be known still falls back."""
    2140-    plan = _rules_plan(tmp_path, monkeypatch, "command", mode, RULE_KINDS[kind])
    2141-    assert (plan is None) is (kind == "unknown")
    2142-
    2143-

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_machine.py")
    s = p.read_text()
    a = '''@pytest.mark.parametrize("kind", ["allow", "deny", "ask", "unknown"])
    def test_rules_matching_the_command_keep_holds(tmp_path, monkeypatch, slots_on, kind, mode):
        """376 R5: where Bash rules match the agent's own command, a rule of any kind leaves holds
        per command in either mode; a file whose rules can't be known still falls back."""
        plan = _rules_plan(tmp_path, monkeypatch, "command", mode, RULE_KINDS[kind])
        assert (plan is None) is (kind == "unknown")
    '''
    b = '''@pytest.mark.parametrize("kind", list(RULE_KINDS))
    def test_rules_matching_the_command_keep_holds(tmp_path, monkeypatch, slots_on, kind, mode):
        """376 R5, as D1 decided (the person's R1 over it): where Bash rules match the agent's own
        command, an `allow` rule, narrow or bare, leaves holds per command in either mode; a `deny`
        or `ask` rule still falls back, whatever the finding, as does a file whose rules can't be
        known."""
        plan = _rules_plan(tmp_path, monkeypatch, "command", mode, RULE_KINDS[kind])
        assert (plan is None) is (kind in ("deny", "ask", "unknown"))
    '''
    assert a in s; s = s.replace(a, b); p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py -k keep_holds 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_machine.py::test_rules_matching_the_command_keep_holds[ask-auto]
    FAILED tests/test_machine.py::test_rules_matching_the_command_keep_holds[ask-bypassPermissions]
    4 failed, 6 passed, 365 deselected in 1.94s

### Call 3

Command:
    grep -n "def rules_fall_back" -A20 plugins/factory/scripts/factory.py; grep -n "and only a settings\|# file whose rules can't be known falls back" plugins/factory/scripts/factory.py; sed -n '/^RULES_MATCH = /,+1p' plugins/factory/scripts/factory.py; grep -n "as seen on Claude Code 2.1.346" -B2 -A3 plugins/factory/scripts/factory.py | sed -n 1,40p
Exit: 0
Output:
    7369-# How Claude Code matches Bash permission rules with a prefix set (376), as a recorded capture
    7370-# shows (`tests/fixtures/shell-prefix/permissions.json`, `rules_finding()`): Bash permission
    7371:# rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346. So a
    7372-# host's `allow`, `deny` and `ask` rules bind as they would with no prefix, and only a settings
    7373-# file whose rules can't be known falls back (`rules_fall_back()`). `RULES_MATCH_FROM` is a lower
    7374-# bound, as `COMMAND_SLOTS_FROM` is: an older `claude` has no finding, and any Bash rule falls back.
    --
    7512-    a `permissions` that is no object, an `allow`, `deny` or `ask` present and no list, or a rule
    7513-    that is no string, 374 R12) is named as `unknown` alone (D6). Bash permission rules match the
    7514:    agent's own command, not the wrapper, as seen on Claude Code 2.1.346 (`RULES_MATCH`), so what
    7515-    each kind means for the per-command hold is `rules_fall_back()`'s."""
    7516-    unknown = frozenset({"unknown"})
    7517-    named = []
    --
    7584-    `COMMAND_SLOTS_FROM`; with a settings file the session reads whose Bash permission rules a
    7585-    prefix could change the answer to (`bash_rules()`, `rules_fall_back()`, D6, 376): Bash
    7586:    permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346
    7587-    (`RULES_MATCH`), so from that `claude` on only a file whose rules can't be known falls back,
    7588-    and before it, any Bash rule does; or with a `claude` `COMMAND_SLOTS_OFF` names. The plan
    7589-    names the session's checkout, change, level and change folder, the git common dir and the

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('''# rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346. So a
    # host's `allow`, `deny` and `ask` rules bind as they would with no prefix, and only a settings
    # file whose rules can't be known falls back (`rules_fall_back()`). `RULES_MATCH_FROM` is a lower
    ''', '''# rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346. So a
    # host's `allow` rules leave holds per command; its `deny` and `ask` rules still fall back
    # whatever the finding (D1), so a later `claude` that matched the wrapper could never unbind one,
    # and so does a settings file whose rules can't be known (`rules_fall_back()`). `RULES_MATCH_FROM` is a lower
    '''),
    ('''    """The settings files, of `bash_rules()`'s `found`, whose Bash rules a prefix could change the
        answer to, so the session holds its weight whole (376 R5–R7): a file whose rules can't be
        known, always; with no `finding`, every file; where rules match the agent's own command, no
        other; where they match the wrapper, one with a `deny` or `ask` Bash rule (it could stop
        matching and newly allow a call), and under `auto` one with an `allow` other than the bare
        `Bash` (it could stop matching and newly send a call to the classifier; under
        `bypassPermissions` an allow rule changes no answer). Pure."""

        def falls(kinds: frozenset[str]) -> bool:
            if "unknown" in kinds or finding not in ("command", "wrapper"):
                return True
            if finding == "command":
                return False
            return bool(kinds & {"deny", "ask"}) or (mode == "auto" and "allow-narrow" in kinds)
    ''', '''    """The settings files, of `bash_rules()`'s `found`, whose Bash rules a prefix could change the
        answer to, so the session holds its weight whole (376 R5–R7): a file whose rules can't be
        known, or with a `deny` or `ask` Bash rule, always, whatever the finding (D1: only `allow`
        rules are lifted, so a later matcher could never unbind a deny); with no `finding`, every
        file; where rules match the agent's own command, no other; where they match the wrapper,
        under `auto` one with an `allow` other than the bare `Bash` (it could stop matching and newly
        send a call to the classifier; under `bypassPermissions` an allow rule changes no answer).
        Pure."""

        def falls(kinds: frozenset[str]) -> bool:
            if kinds & {"unknown", "deny", "ask"} or finding not in ("command", "wrapper"):
                return True
            return finding == "wrapper" and mode == "auto" and "allow-narrow" in kinds
    '''),
    ('''    (`RULES_MATCH`), so from that `claude` on only a file whose rules can't be known falls back,
        and before it, any Bash rule does;''', '''    (`RULES_MATCH`), so from that `claude` on only a file with a `deny` or `ask` Bash rule, or
        whose rules can't be known, falls back (D1), and before it, any Bash rule does;'''),
    ]
    for a, b in reps:
        assert a in s, a; s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py && uv run --group dev ruff check plugins/factory/scripts/factory.py
Exit: 1
Output:
    7372 | # host's `allow` rules leave holds per command; its `deny` and `ask` rules still fall back
    7373 | # whatever the finding (D1), so a later `claude` that matched the wrapper could never unbind one,
    7374 | # and so does a settings file whose rules can't be known (`rules_fall_back()`). `RULES_MATCH_FROM` is a lower
         |                                                                                                     ^^^^^^^^^
    7375 | # bound, as `COMMAND_SLOTS_FROM` is: an older `claude` has no finding, and any Bash rule falls back.
    7376 | RULES_MATCH = "command"
         |

    E501 Line too long (138 > 100)
        --> plugins/factory/scripts/factory.py:7588:101
         |
    7586 | …t the wrapper, as seen on Claude Code 2.1.346
    7587 | …ile with a `deny` or `ask` Bash rule, or
    7588 | …efore it, any Bash rule does; or with a `claude` `COMMAND_SLOTS_OFF` names. The plan
         |                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    7589 | …ange folder, the git common dir and the
    7590 | …
         |

    Found 2 errors.

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    reps = [
    ('''# and so does a settings file whose rules can't be known (`rules_fall_back()`). `RULES_MATCH_FROM` is a lower
    # bound, as `COMMAND_SLOTS_FROM` is: an older `claude` has no finding, and any Bash rule falls back.''',
    '''# and so does a settings file whose rules can't be known (`rules_fall_back()`).
    # `RULES_MATCH_FROM` is a lower bound, as `COMMAND_SLOTS_FROM` is: an older `claude` has no
    # finding, and any Bash rule falls back.'''),
    ('''    whose rules can't be known, falls back (D1), and before it, any Bash rule does; or with a `claude` `COMMAND_SLOTS_OFF` names. The plan
    ''', '''    whose rules can't be known, falls back (D1), and before it, any Bash rule does; or with a
        `claude` `COMMAND_SLOTS_OFF` names. The plan
    '''),
    ]
    for a, b in reps:
        assert a in s, a; s = s.replace(a, b)
    p.write_text(s)
    EOF
    sed -n 7582,7595p plugins/factory/scripts/factory.py
Exit: 0
Output:
        `CLAUDE_CODE_SHELL_PREFIX` of the host's own already set, in this process's environment or in
        a settings file's `env` (`prefix_settings()`, 374 R11); with the base branch's `mode` neither
        `bypassPermissions` nor `auto`; with a `claude` whose version won't read or is older than
        `COMMAND_SLOTS_FROM`; with a settings file the session reads whose Bash permission rules a
        prefix could change the answer to (`bash_rules()`, `rules_fall_back()`, D6, 376): Bash
        permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346
        (`RULES_MATCH`), so from that `claude` on only a file with a `deny` or `ask` Bash rule, or
        whose rules can't be known, falls back (D1), and before it, any Bash rule does; or with a
        `claude` `COMMAND_SLOTS_OFF` names. The plan
        names the session's checkout, change, level and change folder, the git common dir and the
        version."""
        if _windows() or SHELL_PREFIX_ENV in os.environ:
            return None
        where = _slot_dir(root)

### Call 6

Command:
    grep -n "bypassPermissions\` an allow\|rules_fall_back\|newly allowed or refused\|bind as they would" plugins/factory/README.md docs/REFERENCE.md; sed -n 366,373p plugins/factory/README.md; sed -n 383,390p plugins/factory/README.md; sed -n 303,316p docs/REFERENCE.md
Exit: 0
Output:
      neither `bypassPermissions` nor `auto`; where any settings file the session reads (the user's,
      the project's, from a linked worktree the main checkout's, or a managed one) has rules that
      can't be known (no JSON object, or permission lists of another shape); with a `claude` older
      than 2.1.346, which no finding covers either, so a Bash permission rule would fall back there
      too; or once a session's audit found a Bash call that ran without its slot. That audit writes `sdlc-factory-command-slots-off.json` in the git
      common dir, naming the `claude` version, and `agent` says so in a `note`. A newer `claude` tries
    quarters of the pool (divided by `gate_jobs` when the base branch still sets it, a key now
    deprecated), an agent one slot, a UI reviewer two. Agents hold per command by default: an
    agent's slot is taken by each Bash call its session runs, for as long as that call runs, never by
    the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`. Bash permission
    rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346, so a host's
    `allow`, `deny` and `ask` rules bind as they would with no prefix; a UI reviewer's two slots cover only its screenshots. A
    call's own timeout is raised by the wait for its slot, by a `PreToolUse` hook the session is
    given. Wherever per-command holds can't be relied on (Windows, a `CLAUDE_CODE_SHELL_PREFIX` of
    the host's own, in the environment or a settings file's `env`, a `mode` neither
    `bypassPermissions` nor `auto`, a settings file the session reads, the main checkout's included,
    whose rules can't be known, a `claude` older than 2.1.346, with any Bash permission rule falling
    back too below that version, which no finding covers, or one a session's audit found a
    call running without its slot under), the session holds its slot whole, as before
    (`plugins/factory/README.md`, *Per-command slots*). A gate run by hand (`sdlc.py gate`) keeps a

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    reps = [
    ('''  an `allow`, `deny` and `ask` rule each binding as it would with no prefix, so a host's Bash rules
      leave holds per command, and nothing is newly allowed or refused. A Bash call with a heredoc or a `<` of its own is held as any
      other.''', '''  an `allow`, `deny` and `ask` rule each binding as it would with no prefix, so a host's Bash
      `allow` rules leave holds per command, and nothing is newly allowed or refused. A host's `deny`
      and `ask` Bash rules still hold the session whole, whatever the finding, so a later `claude`
      that matched the wrapper could never unbind one. A Bash call with a heredoc or a `<` of its own
      is held as any other.'''),
    ('''  the project's, from a linked worktree the main checkout's, or a managed one) has rules that
      can't be known (no JSON object, or permission lists of another shape); with a `claude` older
      than 2.1.346, which no finding covers either, so a Bash permission rule would fall back there
      too; or once a session's audit found a Bash call that ran without its slot. That audit writes `sdlc-factory-command-slots-off.json` in the git
      common dir,''', '''  the project's, from a linked worktree the main checkout's, or a managed one) holds a Bash
      `deny` or `ask` rule, or has rules that can't be known (no JSON object, or permission lists of
      another shape); with a `claude` older than 2.1.346, which no finding covers, so a Bash `allow`
      rule would fall back there too; or once a session's audit found a Bash call that ran without its
      slot. That audit writes `sdlc-factory-command-slots-off.json` in the git common dir,'''),
    ]
    for a, b in reps:
        assert a in s, a; s = s.replace(a, b)
    p.write_text(s)
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    reps = [
    ('''rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346, so a host's
    `allow`, `deny` and `ask` rules bind as they would with no prefix; a UI reviewer's two slots cover only its screenshots. A
    call's own timeout''', '''rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346, so a host's
    Bash `allow` rules leave holds per command; a UI reviewer's two slots cover only its screenshots. A
    call's own timeout'''),
    ('''`bypassPermissions` nor `auto`, a settings file the session reads, the main checkout's included,
    whose rules can't be known, a `claude` older than 2.1.346, with any Bash permission rule falling
    back too below that version, which no finding covers, or one''', '''`bypassPermissions` nor `auto`, a settings file the session reads, the main checkout's included,
    holding a Bash `deny` or `ask` rule, whatever the finding, or whose rules can't be known, a
    `claude` older than 2.1.346, with a Bash `allow` rule falling back too below that version, which
    no finding covers, or one'''),
    ]
    for a, b in reps:
        assert a in s, a; s = s.replace(a, b)
    p.write_text(s)
    EOF
    awk 'length > 100 {print FILENAME": "FNR}' plugins/factory/README.md docs/REFERENCE.md | head
Exit: 0
Output:
    plugins/factory/README.md: 109
    plugins/factory/README.md: 110
    plugins/factory/README.md: 111
    plugins/factory/README.md: 113
    plugins/factory/README.md: 194
    plugins/factory/README.md: 313
    plugins/factory/README.md: 316
    plugins/factory/README.md: 331
    plugins/factory/README.md: 349
    plugins/factory/README.md: 392

### Call 8

Command:
    git diff -U0 plugins/factory/README.md docs/REFERENCE.md | grep '^+' | awk 'length > 101'
Exit: 0
Output:
    +  slot. That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the `claude` version, and `agent` says so in a `note`. A newer `claude` tries

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    a = '''  slot. That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the `claude` version, and `agent` says so in a `note`. A newer `claude` tries'''
    b = '''  slot. That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the
      `claude` version, and `agent` says so in a `note`. A newer `claude` tries'''
    assert a in s; p.write_text(s.replace(a, b))
    EOF
    git diff -U0 plugins/factory/README.md docs/REFERENCE.md | grep '^+' | awk 'length > 101'
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/376-bash-rules-keep-holds/checks.md")
    s = p.read_text()
    a = '''flat docs/REFERENCE.md | grep -qF "$said" &&
    '''
    b = '''flat docs/REFERENCE.md | grep -qF "$said" &&
    flat plugins/factory/README.md | grep -qF 'a Bash `deny` or `ask` rule' &&
    flat docs/REFERENCE.md | grep -qF 'a Bash `deny` or `ask` rule, whatever the finding' &&
    '''
    assert a in s; s = s.replace(a, b)
    s = s.replace('''README and REFERENCE.md state the recorded finding with its version, and none says the opposite or
    the old claim; only a revert of the prose could fail it.''', '''README and REFERENCE.md state the recorded finding with its version and that a Bash `deny` or
    `ask` rule still falls back (D1), and none says the opposite or the old claim; only a revert of
    the prose could fail it.''')
    p.write_text(s)
    p = Path(".sdlc/work/376-bash-rules-keep-holds/plan.md")
    s = p.read_text()
    a = '''  - `rules_fall_back(found, finding, mode)` (new, pure) (R5–R7).'''
    b = '''  - `rules_fall_back(found, finding, mode)` (new, pure) (R5–R7). As D1 decided (the person's
        direction R1 over spec R5): a `deny` or `ask` Bash rule falls back whatever the finding;
        only `allow` rules are lifted.'''
    assert a in s; s = s.replace(a, b)
    a = '''- R5: `test_rules_matching_the_command_keep_holds` (allow, deny, ask, unknown × both modes).'''
    b = '''- R5 (as D1 decided): `test_rules_matching_the_command_keep_holds` (allow, bare allow, deny, ask,
      unknown × both modes): allow and bare allow keep holds; deny, ask and unknown fall back.'''
    assert a in s; s = s.replace(a, b)
    p.write_text(s)
    p = Path(".sdlc/work/376-bash-rules-keep-holds/notes.md")
    s = p.read_text()
    a = '''- [ ] Matcher drift on a later `claude` (the spec's *Contracts touched*, "one risk remains"): a
      later release that matched Bash rules against the wrapper would quietly unbind a host's `deny`
      rules until the capture is rerun. A follow-up could rerun the capture's recipe as a person's
      step on each `claude` update, or have the audit compare `permission_denials` with the session's
      held calls. Not in this change's scope.'''
    b = '''- [ ] Matcher drift on a later `claude`: since D1, `deny` and `ask` rules always fall back, so
      drift can no longer unbind one; a later release that matched the wrapper could still make a
      host's narrow `allow` rule stop matching under `auto`, sending a call to the classifier. A
      follow-up could rerun the capture's recipe as a person's step on each `claude` update. Not in
      this change's scope.'''
    assert a in s; s = s.replace(a, b); p.write_text(s)
    EOF
    sed -n '/^```sh$/,/^```$/p' .sdlc/work/376-bash-rules-keep-holds/checks.md | sed '1d;$d' > /tmp/sdlc376/check.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    sh /tmp/sdlc376/check.sh
Exit: 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 13

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_machine.py
Exit: 0
Output:
    ........................................................................ [ 19%]
    ........................................................................ [ 38%]
    ........................................................................ [ 57%]
    ........................................................................ [ 76%]
    ........................................................................ [ 96%]
    ...............                                                          [100%]
    375 passed in 87.93s (0:01:27)

