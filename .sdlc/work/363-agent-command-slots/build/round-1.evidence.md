# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c4b41ccf-26a2-4ea0-b131-852d2f85c494
Task: build

### Call 1

Command:
    ls .sdlc/work/363-agent-command-slots/ && cat .sdlc/work/363-agent-command-slots/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Run unattended, by the gate:

    - `./check.sh`: ruff, the format check, the whole suite and `claude plugin validate --strict` all pass.
    - `uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_factory_agent.py tests/test_feature_map.py tests/test_windows.py`: every test R1–R14 names passes, and every test already in those files passes unchan

    The person's (paid, or needing a real harness), before landing:

    1. **Run one real factory build on a `[machine] slots` pool**, with Claude Code at or past `COMMAND_SLOTS_FROM`. Healthy looks like this:
       - The board's strip shows `agent` slots in use only while a builder's or reviewer's command runs, and none while they think.
       - No `sdlc-factory-command-slots-off.json` appears in the git common dir.
       - The build's `build/*.evidence.md` cite the commands as the agent wrote them, with their real exits.
       - The session hits no permission refusal on a wrapped command under the base branch's `mode`.
    2. **Save one real `PreToolUse` hook input from that run as a test fixture**, so R4's test reads the harness's real shape, not the spec's (the review's *A transcript's shape assumed, not read*).
    3. **Compare a run of several builds and a landing with the intent's run.** Load should stay near the core count, and gates should wait less: `runs/machine-waits.jsonl`'s `pool` seconds for `gate` rows go down.
    4. **Time a builder's round before and after.** Every Bash call now costs two `uv run` starts. If a round's wall time goes up by more than its gates' wait went down, say so before landing.

    ?? .sdlc/work/363-agent-command-slots/
    d8a1a3f3 Close 360-measure-step-cores
    98210659 Measure the cores and memory each heavy factory step uses
    90f08fc5 File 2026-12-13-26

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py && grep -n "def agent_hold\|def machine_slots\|def step_weight\|def held_weight\|def child_env\|def _claude\b\|def _claude(\|def cmd_agent\|def cmd_autopilot_agent\|def cmd_seed_spec\|def _slot_dir\|def machine_share\|def slot_range\|class SlotWaitExpired\|SLOT_WAIT\b =\|AGENT_HOLD\|MACHINE_HELD\|def shots\|LAND_TASKS =\|def _machine\b\|def _machine(\|^def command\|def git_common\|TICKET_KINDS" plugins/factory/scripts/factory.py | head -80
Exit: 0
Output:
    5573:    said = os.environ.get(MACHINE_HELD, "")
    5666:def child_env(cpus: int | None = None) -> dict[str, str]:
    5671:    own children (216 R2), nor `MACHINE_HELD`, an agent's own hint (355 R7); with `cpus`,
    5678:    markers = (AUTOPILOT_RUN_ENV, landing.TRAIN_RUN_ENV, *ROUND_ENV, MACHINE_HELD)
    5755:    already holds (`MACHINE_HELD`, 355 R7), its output straight through and its exit code
    6479:LAND_TASKS = (
    6883:def _claude(
    6893:    that weight in `MACHINE_HELD` (R7), so a `check` it runs counts it; `--by autopilot` and a
    6896:    weight = AGENT_HOLD["weight"] or 1
    6901:            env={**child_env(machine_share(weight, slots)), MACHINE_HELD: str(weight)},
    6919:AGENT_HOLD = {"weight": 0}
    6923:def agent_hold(
    6928:    reviewer whose hold covers its screenshots, its weight in `AGENT_HOLD` for the block; its
    6931:        AGENT_HOLD["weight"] = step_weight(kind, machine["slots"], machine["gate_jobs"])
    6935:            AGENT_HOLD["weight"] = 0
    7742:def cmd_agent(
    8054:def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
    8152:UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV", MACHINE_HELD)
    9437:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    10201:def shots(root: Path, folder: Path, label: str, ui: dict, role: str) -> tuple[list[Path], dict]:

### Call 3

Command:
    sed -n 380,410p plugins/factory/scripts/factory.py && sed -n 950,1060p plugins/factory/scripts/factory.py && sed -n 4800,4960p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def slot_range(kind: str, slots: int, gate_jobs: int) -> range:
        """The slots a ticket of `kind` may lock in a pool of `slots` (355 R6): an agent only the top
        `slots - gate_weight + 1`, so a check inside one always finds the rest; a gate or an accept
        any, a gate's turn among them (`gate_turns()`). Pure; `factory_records.py` keeps a copy,
        pinned."""
        if kind == "agent":
            return range(step_weight("gate", slots, gate_jobs) - 1, slots)
        return range(0, slots)


    def slot_pick(kind: str, weight: int, left: set[int], slots: int, gate_jobs: int) -> list[int]:
        """The slots of `left` a ticket of `kind` would take, at most `weight`, best first: an agent
        the highest of its range; a gate the lowest free turn, none without one, and then the lowest
        slots that are no turn before another gate's turn; an accept the same order, with no turn of
        its own. Pure; `factory_records.py` keeps a copy, pinned."""
        if kind == "agent":
            return [k for k in reversed(slot_range(kind, slots, gate_jobs)) if k in left][:weight]
        turns = gate_turns(slots, gate_jobs)
        first = []
        if kind == "gate":

### Call 4

Command:
    sed -n 5300,5800p plugins/factory/scripts/factory.py
Exit: 0
Output:
                "gate",
                "normal",
                held_weight(),
                step="check",
                record=folder,
            ):
                sys.stdout.flush()
                try:
                    done = _run_check(root, command, catch, cpus)
                except subprocess.TimeoutExpired:
                    print(f"{folder.name}: timed out after {GATE_TIMEOUT}s", file=sys.stderr,
                          flush=True)  # fmt: skip
                    return 1
                except OSError as e:
                    print(f"{folder.name}: didn't run: {e}", file=sys.stderr, flush=True)
                    return 1
        except SlotWaitExpired as e:
            print(f"{folder.name}: {e}, so the check didn't run", file=sys.stderr, flush=True)
            return 1
        if catch:

### Call 5

Command:
    sed -n 6870,6960p plugins/factory/scripts/factory.py && sed -n 7742,8160p plugins/factory/scripts/factory.py
Exit: 0
Output:
    FACTORY_SCRIPT = Path(__file__).resolve()
    SDLC_TIMEOUT = 3600
    # The variable that stops `sdlc.py`'s own-script handoff: a copy of its `OWN_SCRIPT_ENV`, pinned.
    OWN_SCRIPT_ENV = "SDLC_OWN_SCRIPT"
    # The environment a landing step runs `sdlc.py` in: without a flag that would stop close handing
    # itself to the main checkout's script and then the merged one, and without this session's
    # virtualenv, so `uv` builds the script's own, and from `host_env()`, so nothing `sdlc.py` runs
    # finds this script's environment on `PATH` behind its own (332). The landing's `ship` and
    # `preflight` are pinned (`_sdlc(..., pinned=True)`) to this factory's own version, never the
    # change's, so the half of a landing that calls them and the half that answers always come from
    # one tree (269).
    UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV", MACHINE_HELD)
    # What the approver proposes as the change's release impact, read by land.
    # The release impacts, a copy of `sdlc.py`'s `IMPACTS`, pinned by `tests/test_train.py`: what a
    # person may give a change at the landing (`train --begin --impact`, 275).
    IMPACTS = ("major", "minor", "patch", "none")
    IMPACT_RE = re.compile(r"^\s*- IMPACT:\s*(major|minor|patch|none)\b")
    # Who passed the batch's gate, on each landed change's commit: the person, or no one (`auto`).
    LANDED = "Sdlc-Landed"
    FRESH_SKIPPED = "Fresh review: skipped, the factory's rounds stand in"

### Call 6

Command:
    sed -n 9437,9560p plugins/factory/scripts/factory.py | grep -n "agent_hold\|_claude\|session\|uuid" ; grep -n "def session_calls" -A60 plugins/factory/scripts/evidence.py | head -90
Exit: 0
Output:
    1152-                if call is not None:
    1153-                    _read_result(call, block)
    1154-    return calls
    1155-
    1156-
    1157-def _read_result(call: dict, block: dict) -> None:
    1158-    """Fill `call`'s exit, why and output from its `tool_result` block, as `session_calls()`
    1159-    says."""
    1160-    text = _result_text(block.get("content"))
    1161-    call["output"] = text
    1162-    if call["why"] == "it ran in the background":
    1163-        return
    1164-    first, _, rest = text.partition("\n")
    1165-    if block.get("is_error") is True and (m := EXIT_CODE_RE.match(first.strip())):
    1166-        call.update(exit=int(m.group(1)), why=None, output=rest)
    1167-    elif block.get("is_error") is True:
    1168-        call["why"] = first.strip() or "the tool gave an error with no text"
    1169-    elif block.get("is_error") is False:
    1170-        call.update(exit=0, why=None)
    1171-    else:

### Call 7

Command:
    wc -l tests/test_machine.py tests/test_gate_queue.py && grep -n "^def \|^@pytest\|^from\|^import\|^[A-Z_]* = " tests/test_machine.py | head -120
Exit: 0
Output:
    756:def test_the_acceptance_checks_are_told_their_share(tmp_path, monkeypatch) -> None:
    775:LEVELS = {"accept": ("accept", "land"), "precheck": ("accept", "normal"),
    779:@pytest.mark.parametrize("step", list(LEVELS))
    780:def test_each_heavy_step_asks_its_level(tmp_path, monkeypatch, step) -> None:
    805:def test_no_host_command_sees_the_agents_hold(tmp_path, monkeypatch) -> None:
    831:CHECKS = "# Checks\n\n## It holds\n\nWhy.\n\n```sh\ntrue\n```\n"
    832:PASSED = {"passed": True, "checks": [{"name": "It holds", "exit": 0, "passed": True}]}
    835:def _stage(folder: Path, stage: str) -> None:
    842:def _step_change(tmp_path: Path, monkeypatch, kind: str, slots: int = 6) -> tuple[Path, list, Path]:
    871:def _claude_told(told: list):
    882:STEPS = {
    893:def _ran(told: list, seen: Path) -> list[str]:
    898:@pytest.mark.parametrize("kind", list(STEPS))
    899:def test_each_kind_of_step_waits_for_its_weight(tmp_path, capfd, monkeypatch, kind) -> None:
    915:SHARES = {"gate": "12", "land": "12", "land-build": "12", "check": "12", "accept": "12",
    919:@pytest.mark.parametrize("kind", list(STEPS))
    920:def test_each_step_is_told_its_share(tmp_path, capfd, monkeypatch, kind) -> None:
    931:def test_the_agents_session_is_told_its_share(tmp_path, monkeypatch) -> None:
    952:def test_an_accept_past_the_wait_records_nothing(tmp_path, capfd, monkeypatch) -> None:
    971:def test_a_prechecks_wait_is_not_in_its_ready_wait(tmp_path, capfd, monkeypatch) -> None:

### Call 8

Command:
    sed -n 1,40p tests/test_machine.py && sed -n 345,700p tests/test_machine.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "machine_slots", slots)
        monkeypatch.setattr(factory, "_claude", session)
        monkeypatch.setattr(factory, "_utc_now", _ticking(factory._utc_now))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and taken, out
        rows = factory.cost_rows(folder)
        assert rows and rows[-1]["started"] >= taken[0], (rows, taken)


    def _ticking(real):
        """`_utc_now()` a second later at each call, so an order of stamps can be read."""
        calls = []

        def now() -> str:
            calls.append(1)
            when = datetime.strptime(real(), "%Y-%m-%dT%H:%M:%SZ") + timedelta(seconds=len(calls))
            return when.strftime("%Y-%m-%dT%H:%M:%SZ")

        return now

### Call 9

Command:
    cat tests/conftest.py | head -80 && sed -n 700,760p tests/test_machine.py && sed -n 800,830p tests/test_machine.py && sed -n 865,950p tests/test_machine.py
Exit: 0
Output:
    def test_the_agents_session_is_told_its_share(tmp_path, monkeypatch) -> None:
        """R11: the real `_claude()` sets `SDLC_CPUS` from the weight its hold took: 3 for an agent
        and 6 for a UI reviewer, on 18 cores in a pool of 6."""
        root = _agent_change(tmp_path, monkeypatch, 6)
        monkeypatch.setattr(factory, "usable_cores", lambda: 18)
        monkeypatch.setenv("SDLC_CPUS", "77")
        seen, real = [], factory.subprocess.run

        def run(argv, *a, **k):
            if argv[0] != "claude":
                return real(argv, *a, **k)
            seen.append(k["env"]["SDLC_CPUS"])
            return subprocess.CompletedProcess(argv, 0, "", "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        for kind in ("agent", "ui-agent"):
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME, kind):
                factory._claude(["claude"], root)
        assert seen == ["3", "6"]

### Call 10

Command:
    grep -rln "FAKE_CLAUDE\|fake_claude\|/ \"claude\"\|'claude'" tests | head; grep -rn "def fake_claude\|FAKE_CLAUDE =" tests | head; which claude && claude --version
Exit: 0
Output:
    tests/conftest.py
    tests/test_train.py
    tests/test_factory_agent.py
    tests/test_prompts.py
    tests/train_driver.py
    tests/test_factory_decisions.py
    tests/test_update.py
    tests/test_autopilot.py
    tests/test_factory_gate.py
    tests/test_round_tests.py
    tests/conftest.py:270:FAKE_CLAUDE = """\
    tests/test_prompts.py:620:FAKE_CLAUDE = """\
    tests/test_update.py:110:FAKE_CLAUDE = r"""#!/usr/bin/env python3
    tests/train_driver.py:217:FAKE_CLAUDE = """\
    tests/train_driver.py:288:def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):
    <home>/.nvm/versions/node/v20.0.0/bin/claude
    2.1.346 (Claude Code)

### Call 11

Command:
    sed -n 255,330p tests/conftest.py; sed -n 210,300p tests/train_driver.py; sed -n 615,650p tests/test_prompts.py
Exit: 0
Output:
        import subprocess

        root = tmp_path / "repo"
        folder = root / ".sdlc" / "work" / NAME
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(INTENT.replace("stage: build", "stage: design"), "utf-8")
        for artifact in ("spec.md", "plan.md"):
            (folder / artifact).write_text(f"# 008 — {artifact}\n\nWritten.\n", encoding="utf-8")
        for args in (["init", "-q", "-b", "main"], ["add", "-A"], ["commit", "-q", "-m", "init"],
                     ["checkout", "-q", "-b", NAME]):  # fmt: skip
            subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)
        return root


    @needs_files
    @pytest.mark.parametrize(
        "name, old, new, why",
        [
            ("build", "## upgraded\n", "## upgrade\n", "part upgrade"),
            ("build", "## first\n", "## first\n\nx\n\n## extra\n", "part extra"),

### Call 12

Command:
    ls ~/.claude/cache/ 2>/dev/null; f=$(ls ~/.claude/cache/changelog.md 2>/dev/null) && grep -n -i "updatedInput\|modify tool input\|PreToolUse" "$f" | head -40
Exit: 0
Output:
    4592:- Windows: Fixed PreToolUse and PermissionRequest hooks that set no shell failing open when Git for Windows isn't installed; a guard that fails now blocks the call
    4658:- Fixed managed-settings `PreToolUse` hooks that deny a tool call with `"continue": false`, and managed `prompt` hooks that block one, refusing the call but not ending the turn
    4956:- Security: Fixed PreToolUse hook approvals and auto mode bypassing the permission prompt for file reads from network (UNC) paths
    5159:- Fixed some permission rules and safety checks not being applied to a tool call after a PreToolUse hook rewrote its input
    5297:- Fixed OpenTelemetry `claude_code.tool.blocked_on_user` spans reporting `unknown` source or decision in `-p` and SDK sessions and for PreToolUse hook approvals
    5323:- Fixed PreToolUse and PermissionRequest hooks being skipped when matching them failed or the tool's input could not be serialized to JSON; the call is now blocked
    6038:- Fixed `mcp_tool` hooks on blocking events (PreToolUse and similar) being skipped while their MCP server was still connecting; they now wait for it, up to the MCP connect timeout
    6675:- Fixed cloud sessions rejecting every subagent tool call ("updatedInput … failed schema validation") when a workflow or agent approval was applied after the session's worker restarted
    6713:- Improved hook feedback: while a SessionStart, UserPromptSubmit, PreToolUse or SessionEnd hook runs, the spinner says so with elapsed time, and Esc cancels a prompt waiting on a SessionStart hook
    7479:- Fixed background sessions waiting silently when a `PermissionRequest` or `PreToolUse` hook prints an invalid answer: the `claude agents` row now names the hook and the schema error
    7713:- Fixed OpenTelemetry trace fragmentation: tool executions deferred by a `PreToolUse` hook now resume in the original turn's trace instead of starting a new trace
    8128:- Fixed PreToolUse auto-allow hooks bypassing tool restrictions in background agent tasks (summaries, compaction, renames)
    8436:- Fixed auto mode overriding a PreToolUse hook's `ask` decision for unsandboxed Bash — a hook `ask` now floors the decision at a prompt
    10163:- Hooks: `PostToolUse` and `PostToolUseFailure` hook inputs now include `duration_ms` (tool execution time, excluding permission prompts and PreToolUse hooks)
    10418:- Fixed `PermissionRequest` hooks returning `updatedInput` not being re-checked against `permissions.deny` rules; `setMode:'bypassPermissions'` updates now respect `disableBypassPermissionsMode`
    10419:- Fixed `PreToolUse` hook `additionalContext` being dropped when the tool call fails
    10525:- Fixed `permissions.deny` rules not overriding a PreToolUse hook's `permissionDecision: "ask"` — previously the hook could downgrade a deny into a prompt
    10740:- Fixed `PreToolUse` hooks that emit JSON to stdout and exit with code 2 not correctly blocking the tool call
    10756:- Added `"defer"` permission decision to `PreToolUse` hooks — headless sessions can pause at a tool call and resume with `-p --resume` to have the hook re-evaluate
    10775:- Fixed PreToolUse/PostToolUse hooks to receive `file_path` as an absolute path for Write/Edit/Read tools, matching the documented behavior

### Call 13

Command:
    f=~/.claude/cache/changelog.md; grep -n "^## " $f | head -3; awk '/^## /{v=$2} /updatedInput|modify tool inputs|permissionDecision/{print v": "substr($0,1,220)}' $f
Exit: 0
Output:
    3:## 2.1.346
    89:## 2.1.345
    197:## 2.1.341
    2.1.326: - Improved how a PreToolUse hook's `updatedInput` is kept when more than one hook answers a tool call; the rewrite now runs in more cases
    2.1.300: - Changed hooks: `updatedInput` from PreToolUse and PermissionRequest hooks is now validated like Claude's own input: unknown keys are dropped, and input the tool rejects denies the call
    2.1.271: - Fixed cloud sessions rejecting every subagent tool call ("updatedInput … failed schema validation") when a workflow or agent approval was applied after the session's worker restarted
    2.1.110: - Fixed `PermissionRequest` hooks returning `updatedInput` not being re-checked against `permissions.deny` rules; `setMode:'bypassPermissions'` updates now respect `disableBypassPermissionsMode`
    2.1.101: - Fixed `permissions.deny` rules not overriding a PreToolUse hook's `permissionDecision: "ask"` — previously the hook could downgrade a deny into a prompt
    2.1.85: - PreToolUse hooks can now satisfy `AskUserQuestion` by returning `updatedInput` alongside `permissionDecision: "allow"`, enabling headless integrations that collect answers via their own UI
    2.1.0: - Fixed PreToolUse hooks to allow `updatedInput` when returning `ask` permission decision, enabling hooks to act as middleware while still requesting user consent
    2.0.10: - PreToolUse hooks can now modify tool inputs

### Call 14

Command:
    f=~/.claude/cache/changelog.md; awk '/^## /{v=$2} /rewrote its input|Changed hooks: .updatedInput/{print v": "substr($0,1,200)}' $f; cd <path-to-clone>/.claude/worktrees/363-agent-command-slots && grep -n "_sh\b\|_sh(" tests/test_windows.py | head -20; grep -n "def _sh" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    9784-    found = []
    9785-    if seed_ids(folder) != shown.get("ids"):
    9786-        found.append(f"the seed group changed since start showed it: run start {seed} again")
    9787-    if _base_setup(main) != shown.get("setup"):
    9788-        found.append(
    9789-            f"commands.worktree_setup changed since start showed it: run start {seed} again"
    --
    9859:def _shown_setup(folder: Path) -> str | None:
    9860-    """The setup command `start` showed, from `shown`; None when it showed none."""
    9861-    try:
    9862-        shown = json.loads((folder / SEED_SHOWN).read_text(encoding="utf-8"))
    9863-    except (OSError, ValueError):
    9864-        return None
    9865-    return shown.get("setup") if isinstance(shown, dict) else None
    9866-
    9867-
    9868-def _listed_value(ids: list[str]) -> str:
    9869-    """A frontmatter value as intent writes it: `[a, b]`."""
    9870-    return f"[{', '.join(ids)}]"
    9871-

### Call 15

Command:
    sed -n 250,300p tests/test_windows.py; grep -n "shell=True\|-c\"\|\"-c\"" tests/test_windows.py | head
Exit: 0
Output:
            mode = given[0].value if given and isinstance(given[0], ast.Constant) else ""
            writes = isinstance(mode, str) and set(mode) & set("wax+") and "b" not in mode
            if writes and "newline" not in _keywords(c):
                bad.append(c.lineno)
        return sorted(bad)


    @pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
    def test_every_file_written_is_lf(script: Path) -> None:
        """R8: without `newline=`, a write on Windows turns every `\\n` into `\\r\\n`."""
        bad = _unlf_writes(script)
        assert bad == [], f"{script.name}: a text write without newline= at {bad}"


    def test_a_write_mode_open_without_newline_is_caught() -> None:
    258:    """R7: a host's commands go through `_sh()`, never `shell=True`, which is `cmd.exe` there."""
    270:        'subprocess.Popen("echo hi", shell=True)\n'
    568:    """R7: `/bin/sh -c` as `shell=True` used; on Windows the `sh` on PATH, or a refusal."""
    570:        assert sdlc._sh("echo hi") == ["/bin/sh", "-c", "echo hi"]
    573:    assert sdlc._sh("echo hi") == [r"C:\Git\usr\bin\sh.exe", "-c", "echo hi"]

### Call 16

Command:
    grep -n "\`check\`\|\`urgent\`\|\`gate\`" docs/FEATURES.md | head; grep -n "factory.py\|COMMAND_RE\|def test" tests/test_feature_map.py | head -30; grep -n "def machine_use" -A40 scripts/sdlc.py | head -60
Exit: 0
Output:
    3870-            hold = records.read_hold(path.read_text(encoding="utf-8"))
    3871-        except (OSError, UnicodeDecodeError):
    3872-            hold = None
    3873-        if hold is not None:
    3874-            out["used"] += hold["weight"]
    3875-            out["by_kind"][hold["kind"]] = out["by_kind"].get(hold["kind"], 0) + hold["weight"]
    3876-    with suppress(OSError, UnicodeDecodeError):
    3877-        out["reading"] = records.read_reading(
    3878-            (where / records.MACHINE_READING).read_text(encoding="utf-8")
    3879-        )
    3880-    return out
    3881-
    3882-
    3883-def _hand_dependents(home: Path, change: str) -> int:
    3884-    """How many open changes wait on `change` (309 R14): each change folder `change_dirs()` finds,
    3885-    not `stage: dropped` and not `change` itself, whose `depends_on:` or `runs/held.md` names it,
    3886-    matched by `names_change()`, each counted once."""
    3887-    count = 0
    3888-    for folder in change_dirs(home):
    3889-        if folder.name == change or _stage(folder) == "dropped":

### Call 17

Command:
    sed -n 1,110p tests/test_feature_map.py; grep -n "factory.py\b.*\`\|^- \*\*\`factory" docs/FEATURES.md | head -40
Exit: 0
Output:
        for term, rest in entries.items():
            spec = SPECIFIED_RE.search(rest)
            assert spec, f"{term}: no Specified: path"
            assert (ROOT / spec[1]).exists(), f"{term}: {spec[1]} doesn't exist"
            depends = DEPENDS_RE.search(rest)
            assert depends, f"{term}: no Depends on:"
            if depends[1] != "nothing":
                named = re.findall(r"`([^`]+)`", depends[1])
                assert named, f"{term}: Depends on: names no term"
                assert set(named) <= set(entries) - {term}, f"{term}: {set(named) - set(entries)}"
        text = _text(FEATURES)
        graph = re.search(r"```mermaid\n(graph [A-Z]{2}\n.*?)```", text, re.S)
        assert graph, "one Mermaid graph"
        sections = re.findall(r"^## (.+)$", text, re.M)
        assert sorted(NODE_RE.findall(graph[1])) == sorted(sections)


    def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    72:- **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Specified: `plugins/factory/README.md`. Depends on: `change`, `gate`.
    167:- **`checks.md`**: a change's acceptance checks, each a block ship reruns before it commits, and the factory landing reruns through `factory.py accept`, before its commit unless the build's `precheck` already passed it on the change as

### Call 18

Command:
    grep -n "machine\|slot\|SDLC_CPUS" docs/FEATURES.md | cut -c1-300; grep -rn "COMMAND_RE\|@command" tests/test_feature_map.py scripts/retro.py | head
Exit: 0
Output:
    192:- **`Sdlc-Use`**: what each kind of heavy factory step used of the machine: its runs, wall and CPU seconds, the share it was given, the slots it held and its peak memory. Specified: `scripts/metrics.py`. Depends on: `factory`.
    scripts/retro.py:3323:# A command's registration, read from a script's text: `@command("name"` or `@command(` with the
    scripts/retro.py:3325:COMMAND_RE = re.compile(r'@command\(\s*"([a-z][a-z0-9-]*)"')
    scripts/retro.py:3385:        found = sorted(set(COMMAND_RE.findall(script.read_text(encoding="utf-8"))))
    scripts/retro.py:3493:    """Each `@command("name")` in `texts` with the `section.key`s of `config` it reads by name:
    scripts/retro.py:3499:    """Each `@command("name")` in `texts`, scripts sharing one namespace, with the `section.key`s
    scripts/retro.py:3923:    the `@command` registry, keys without a `setup.json`."""
    scripts/retro.py:3926:    core = COMMAND_RE.findall(sdlc._git(home, "show", f"{tag}:scripts/sdlc.py") or "")
    scripts/retro.py:3927:    more = COMMAND_RE.findall(
    scripts/retro.py:3937:        # `core` is empty only at a tag from before the `@command` registry (or with no

### Call 19

Command:
    grep -rln "COMMANDS\b\|registry\|_commands()" tests/*.py | head; grep -rn "def test.*command.*\(readme\|doc\|listed\)" tests/ | head; grep -n "STEPS = \|^STEPS\b" plugins/factory/scripts/factory.py; grep -n "urgent\b" plugins/factory/README.md | head -5
Exit: 0
Output:
    tests/in_process.py
    tests/test_autopilot.py
    tests/test_deprecations.py
    tests/test_modules.py
    tests/test_readiness.py
    tests/test_nits.py
    tests/test_registry.py
    tests/test_preflight.py
    tests/test_retro_hosts.py
    tests/test_skills.py
    tests/test_factory_seed.py:1333:def test_seed_commands_are_documented() -> None:
    6384:LAND_STEPS = (
    6444:STEPS = (
    8855:RESOLVE_STEPS = 20
    325:  landing's `accept`, and an agent's landing task), then `urgent`, then `normal` (a build round's
    330:  longest. A `normal` step that has waited 30 minutes counts as `urgent`, ahead of fresher `normal`
    369:  uv run --quiet --script <factory>/scripts/factory.py urgent <NNN>

### Call 20

Command:
    sed -n 6440,6480p plugins/factory/scripts/factory.py; grep -n "def test" tests/test_registry.py | head -20; grep -n "def test" -A12 tests/test_skills.py | grep -n "factory.*command\|COMMANDS" | head
Exit: 0
Output:
        "land-review": "land", "land-arbitrate": "land", "land-checks": "land",
        "reask": "rerun", "land-reask": "rerun",
    }  # fmt: skip
    # The tasks that are the build in the run's first round and rework after it.
    ROUND_PURPOSE = ("build", "review", "arbitrate", "decided", "direct")
    # The landing's tasks: the builder resolving a rebase's conflicts or making a fix the person asked
    # for, the resolver resolving a train's, the review of the change as it now stands on the base
    # branch, and the mend and the reask of a landing reply `land-verdicts` names. Never steps of the
    # build's loop, so `verdicts` names none.
    LAND_TASKS = (
        "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
    54:def test_every_parser_is_built_by_the_registry(path: Path) -> None:
    90:def test_each_command_sits_beside_its_handler(path: Path) -> None:
    115:def test_main_runs_a_stand_in_handler(monkeypatch, tmp_path) -> None:
    137:def test_the_permission_lists_name_registered_commands() -> None:
    147:def test_contributing_names_every_own_script_command() -> None:
    158:def test_a_command_registered_twice_is_refused(path: Path) -> None:
    167:def test_help_order_names_only_registered_commands(path: Path) -> None:
    188:def test_the_registry_copies_match(name: str) -> None:
    1880:2641-    """216 R7: autopilot's `allowed-tools` holds a rule for each `factory.py` command it runs and

### Call 21

Command:
    sed -n 160,200p tests/test_registry.py; grep -n "HELP_ORDER" plugins/factory/scripts/factory.py | head -3
Exit: 0
Output:
        assert not unknown, f"HELP_ORDER names unregistered commands: {unknown}"
        listed = list(mod._parser("d", False)._subparsers._group_actions[0].choices)
        rest = [n for n in mod.COMMANDS if n not in order]
        assert listed == [n for n in order] + rest


    def _source(path: Path, name: str) -> str:
        node = _top(_tree(path), name)
        if ast.get_docstring(node) is not None and isinstance(node, ast.FunctionDef):
            node.body = node.body[1:]
        return ast.unparse(node)


    @pytest.mark.parametrize("name", HELPERS)
    def test_the_registry_copies_match(name: str) -> None:
        """R12: `factory.py` never imports `sdlc.py`, so it keeps a copy of the registry, pinned."""
        assert _source(FACTORY_PY, name) == _source(SDLC_PY, name)
    165:# adding or changing a command never edits `main`. `HELP_ORDER` pins the order `--help` lists them
    207:    """The script's parser, one subparser a registered command, in `HELP_ORDER` then the rest: the
    211:    for name in [*HELP_ORDER, *(n for n in COMMANDS if n not in HELP_ORDER)]:

### Call 22

Command:
    sed -n 160,260p plugins/factory/scripts/factory.py; grep -n "^def main" -A50 plugins/factory/scripts/factory.py | head -70
Exit: 0
Output:
    9112-    host = main / ".sdlc" / "templates" / name
    --
    10634:def main() -> int:
    10635-    _utf8_streams()
    10636-    take_markers()
    10637-    ap = _parser("The sdlc-factory layer's mechanism.", True)
    10638-    args = ap.parse_args()
    10639-    root = repo_root()
    10640-    # A command about one change runs in its checkout; `seed`'s ids (a list) name register
    10641-    # entries, never a change, so they leave `root` as it is.
    10642-    if isinstance(ident := getattr(args, "id", None), str) and ident:
    10643-        root = change_root(root, ident)
    10644-    try:
    10645-        return COMMANDS[args.cmd].run(root, args)
    10646-    except UsageError as e:
    10647-        ap.error(str(e))
    10648-
    10649-
    10650-if __name__ == "__main__":
    10651-    sys.exit(main())

### Call 23

Command:
    grep -n "^def repo_root" -A15 plugins/factory/scripts/factory.py; grep -n "^def take_markers" -A25 plugins/factory/scripts/factory.py; grep -n "^def _utf8_streams" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5299-    said, where = loop_marker(AUTOPILOT_RUN_ENV), _slot_dir(root)
    5300-    if not said or where is None:
    5301-        return False
    5302-    lock = where / AUTOPILOT_RUN_LOCK
    631:def _utf8_streams() -> None:
    632-    """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
    633-    `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
    634-    for stream in (sys.stdout, sys.stderr):
    635-        with suppress(AttributeError, ValueError, OSError):
    636-            stream.reconfigure(encoding="utf-8")
    637-
    638-
    639-def _sh(command: str) -> list[str]:
    640-    """The argv that runs the host's gate, and `[ui]`'s server and screenshots, through `sh -c`
    641-    on every platform, as `sdlc.py` runs a host's commands: `/bin/sh`, and on Windows the `sh` on
    642-    PATH, Git for Windows', never `cmd.exe`. Raises OSError when Windows has none. Copied from
    643-    `sdlc.py`, pinned by a test."""
    644-    if os.name != "nt":
    645-        return ["/bin/sh", "-c", command]
    646-    found = shutil.which("sh")

### Call 24

Command:
    grep -n "^def host_env" -A30 plugins/factory/scripts/factory.py; grep -n "^def emit" -A10 plugins/factory/scripts/factory.py
Exit: 0
Output:
    674-    def named(name: str) -> list[str]:
    675-        if flavour is ntpath:
    676-            return [k for k in out if k.upper() == name]
    677-        return [name] if name in out else []
    678-
    679-    for key in named("VIRTUAL_ENV"):
    680-        if out[key] and norm(out[key]) == own:
    681-            del out[key]
    682-    for key in named("PATH"):
    1761:def emit(out: dict, code: int = 0) -> int:
    1762-    print(json.dumps(out, indent=2, ensure_ascii=False))
    1763-    return code
    1764-
    1765-
    1766-def cmd_config(root: Path) -> int:
    1767-    cfg, warnings = load_config(root)
    1768-    return emit({"config_file": str(CONFIG_FILE), **cfg, "warnings": warnings})
    1769-
    1770-
    1771-@command(

### Call 25

Command:
    ls tests/fixtures | head -30; head -c 1500 tests/fixtures/stream-bash-calls.jsonl; echo; grep -c . tests/fixtures/stream-bash-calls.jsonl; grep -o '"name": *"[A-Za-z]*"' tests/fixtures/stream-bash-calls.jsonl | sort | uniq -c; grep -o '"parent_tool_use_id": *"[^"]*"' tests/fixtures/stream-bash-calls.jsonl | head -3
Exit: 0
Output:
    eval-trace-no-git.jsonl
    evidence-327-behaviour.evidence.md
    evidence-327-behaviour.md
    evidence-part-behaviour.evidence.md
    evidence-part-behaviour.md
    land-record-cases.json
    opening-cases.json
    plugin-list.json
    stream-bash-calls.jsonl
    stream-powershell-calls.jsonl
    stream-two-replies.jsonl
    verified-in-own-words
    {"type": "system", "subtype": "init", "session_id": "5b2f0e2a-6f43-4c1e-9d3a-2b8c4f7e1a90"}
    {"type": "assistant", "message": {"model": "claude-opus-5-5", "id": "msg_011Cgy5RXbwp2AMy3SUWuJwx", "type": "message", "role": "assistant", "content": [{"type": "tool_use", "id": "toolu_01QxLMg3BjrnSrSgJnrwxdf5", "name": "Bash", "input": {"
    {"type": "user", "message": {"role": "user", "content": [{"tool_use_id": "toolu_01QxLMg3BjrnSrSgJnrwxdf5", "type": "tool_result"
    17
       1 "name": "Agent"
       7 "name": "Bash"
    "parent_tool_use_id": "toolu_01872EFTWhJewJmhery6VeLr"
    "parent_tool_use_id": "toolu_01872EFTWhJewJmhery6VeLr"

### Call 26

Command:
    grep -n "machine_use\|def test_\|^def _" tests/test_gate_queue.py | head -60
Exit: 0
Output:
    395:def test_a_dead_ticket_is_ignored_and_cleared(tmp_path) -> None:
    409:def test_nothing_preempts_a_running_gate(tmp_path) -> None:
    424:def test_memory_pressure_holds_the_head_of_the_queue(tmp_path, monkeypatch) -> None:
    450:def test_an_uncontested_gate_starts_as_before(tmp_path, capsys) -> None:
    467:def test_the_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait(
    501:def test_a_gate_behind_the_head_waits_on_memory(tmp_path, capsys, monkeypatch) -> None:
    543:def test_a_waiting_gate_says_its_place(tmp_path, capsys) -> None:
    587:def _urgent_file(root: Path) -> Path:
    591:def _main_and_tree(tmp_path: Path) -> tuple[Path, Path]:
    606:def test_urgent_is_set_in_the_common_dir_alone(tmp_path, capsys) -> None:
    634:def test_urgent_is_the_persons_alone(tmp_path, capsys, monkeypatch) -> None:
    652:def _dead_ticket(root: Path, token: <redacted> = "1-deadbeef") -> list[Path]:
    662:def _status(root: Path, capsys, monkeypatch) -> list[str]:
    670:def test_status_shows_each_kind_waiting(tmp_path, capsys, monkeypatch) -> None:
    711:def test_a_ticket_without_a_cause_still_reads(mod) -> None:
    722:def test_status_names_each_waits_cause(tmp_path, capsys, monkeypatch) -> None:
    744:def _ticket_causes(root: Path) -> list:
    755:def test_a_waiting_ticket_names_its_cause(tmp_path, monkeypatch, cause) -> None:
    783:def test_a_wait_that_cant_be_recorded_still_runs_its_step(tmp_path, monkeypatch) -> None:
    812:def test_a_wait_that_switches_cause_says_so_and_splits_its_seconds(tmp_path, monkeypatch) -> None:

### Call 27

Command:
    sed -n 1,60p tests/test_gate_queue.py; sed -n 180,240p tests/test_gate_queue.py; sed -n 662,712p tests/test_gate_queue.py; grep -rn "machine_use(" tests/*.py | head -5
Exit: 0
Output:
        finally:
            for token, fd in tickets:
                factory._drop_ticket(where, token, fd)


    # ---------------------------------------------------------------- 359: why a step waits


    TICKET = {"change": "008-x", "level": "normal", "dependents": 0, "pid": 7, "since": 1.0}


    @pytest.mark.portable
    @pytest.mark.parametrize("mod", [factory, records], ids=["factory", "records"])
    def test_a_ticket_without_a_cause_still_reads(mod) -> None:
        """359 R1: a ticket's `cause` reads as written when it is `slots` or `memory`; without one,
    tests/test_board.py:4536:    assert sdlc.machine_use(repo) == {**got, "used": 0, "by_kind": {}}
    tests/test_board.py:4562:        used = sdlc.machine_use(repo)
    tests/test_board.py:4570:    """359 R7, R16: reading the machine tries the holds' locks alone: neither `machine_use()` nor
    tests/test_board.py:4583:            used = sdlc.machine_use(repo)
    tests/test_metrics.py:2520:    """360 R9: `machine_use()` keeps good rows in order, reads a missing peak, share, weight or

### Call 28

Command:
    grep -n "^def _use_end\|^def _use_start\|^def _append_wait\|USE_ROWS\|machine-use" plugins/factory/scripts/factory.py | head; grep -n "^def _use_end" -A40 plugins/factory/scripts/factory.py | head -50
Exit: 0
Output:
    5205-    except Exception:  # measuring never stops a step, nor masks what the step raised
    5206-        pass
    5207-
    5208-
    5209-def _ticket_alive(lock: Path) -> bool:
    5210-    """Whether another process holds a ticket's lock now: a lock file that is gone, or that this
    5211-    process can take, is a gate gone. Opened read-only, never created."""
    5212-    try:
    5213-        fd = os.open(lock, os.O_RDONLY)
    5214-    except OSError:
    5215-        return False
    5216-    try:
    5217-        if _try_lock(fd):
    5218-            _unlock(fd)
    5219-            return False
    5220-        return True
    5221-    finally:
    5222-        os.close(fd)
    5223-
    5224-

### Call 29

Command:
    grep -n "^def \|^[A-Z_]* = " tests/factory_helpers.py | head -40; grep -n "^def _change\b\|^def _change(" -A25 tests/factory_helpers.py; grep -n "^def _run(" -A10 tests/factory_helpers.py; grep -n "^def _on_main" -A15 tests/factory_helpers.py; grep -n "^HOLD_NAME\|^HOLD_GLOB\|^HOLD_LOCK\|^SLOT_NAME" plugins/factory/scripts/factory.py
Exit: 0
Output:
    253:def _on_main(root: Path, factory_toml: str) -> None:
    254-    """Commit `factory_toml` as the base branch's `.sdlc/factory.toml`, back on the change after."""
    255-    _git(root, "checkout", "-q", "main")
    256-    (root / ".sdlc").mkdir(exist_ok=True)
    257-    (root / ".sdlc" / "factory.toml").write_text(factory_toml, encoding="utf-8")
    258-    _git(root, "add", ".sdlc/factory.toml")
    259-    _git(root, "commit", "-q", "-m", "factory")
    260-    _git(root, "checkout", "-q", NAME)
    261-
    262-
    263-# ---------------------------------------------------------------- the gate
    264-
    265-
    266-def _gate_config(root: Path, command: str, extra: str = "") -> None:
    267-    """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,
    268-    whose own checkout then has no config of its own."""
    4798:SLOT_NAME = "sdlc-factory-gate-{}.lock"
    5078:HOLD_NAME = "sdlc-factory-gate-hold-{}.json"
    5079:HOLD_LOCK = "sdlc-factory-gate-hold-{}.lock"
    5080:HOLD_GLOB = "sdlc-factory-gate-hold-*.json"

### Call 30

Command:
    grep -n "machine-waits" plugins/factory/scripts/factory.py | head -3; grep -n "def _take_plan\|def take_plan" -A6 plugins/factory/scripts/factory.py | head; grep -n "factory = \|factory_helpers" tests/factory_helpers.py | head -3
Exit: 0
Output:
    5082:MACHINE_WAITS = Path("runs") / "machine-waits.jsonl"
    4969:def take_plan(
    4970-    queue: list[dict], mine: str, free: set[int], slots: int, gate_jobs: int, strict: bool = False
    4971-) -> list[int] | None:
    4972-    """The slots ticket `mine` takes now, or None while it waits (355 R5): `queue` in
    4973-    `queue_order()`'s order, each ticket with its `kind` and `weight`; `free`, the slots free now.
    4974-    Each ticket ahead claims, of the free slots, those `slot_pick()` gives it, up to its weight,
    4975-    so a light step behind never starves a heavy one; one that may take none of them (an agent
    27:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")

### Call 31

Command:
    uv run --group dev pytest -q tests/test_command_slots.py -x 2>&1 | tail -5
Exit: 0
Output:
    tests/test_command_slots.py:60: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_command_slots.py::test_a_command_holds_its_slot_while_it_runs
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed in 1.02s

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = """    held: int = 0, *, step: str | None = None, record: Path | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        \"\"\"Hold a step's weight in the machine's pool for the `with` block (355 R4), waiting its turn"""
    new = """    held: int = 0, *, step: str | None = None, record: Path | None = None,
        wait: float | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        \"\"\"Hold a step's weight in the machine's pool for the `with` block (355 R4), waiting its turn"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = """    changes; the waits share one clock of at most `SLOT_WAIT` seconds: past it, `SlotWaitExpired`"""
    new2 = """    changes; the waits share one clock of at most `wait` seconds (`SLOT_WAIT` when not given; an
        agent's command waits `COMMAND_WAIT`, 363 R7): past it, `SlotWaitExpired`"""
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    old3 = """    where = _slot_dir(root)
        slots, jobs = machine["slots"], machine["gate_jobs"]
        weight = step_weight(kind, slots, jobs)
        need = max(0, weight - held)"""
    new3 = """    where = _slot_dir(root)
        limit = SLOT_WAIT if wait is None else wait
        slots, jobs = machine["slots"], machine["gate_jobs"]
        weight = step_weight(kind, slots, jobs)
        need = max(0, weight - held)"""
    assert s.count(old3) == 1
    s = s.replace(old3, new3)
    start = s.index(new3)
    end = s.index("# The machine's share each step is given (237")
    body = s[start:end]
    assert body.count("time.monotonic() - start >= SLOT_WAIT") == 2
    body = body.replace("time.monotonic() - start >= SLOT_WAIT", "time.monotonic() - start >= limit")
    s = s[:start] + body + s[end:]
    p.write_text(s)
    EOF
    grep -n ">= limit\|>= SLOT_WAIT" plugins/factory/scripts/factory.py
Exit: 0
Output:
    5492:                if time.monotonic() - start >= limit:
    5509:                if time.monotonic() - start >= limit:

### Call 33

Command:
    sed -n 5154,5180p plugins/factory/scripts/factory.py; grep -n "^import\|^from" plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    114:import os
    115:import posixpath
    116:import re
    117:import shlex
    118:import shutil
    119:import socket
    120:import stat
    121:import subprocess
    122:import sys
    123:import tempfile
    124:import time
    125:import tomllib
    126:import uuid
    127:from collections.abc import Iterator
    128:from contextlib import ExitStack, contextmanager, nullcontext, suppress
    129:from datetime import UTC, date, datetime
    130:from pathlib import Path, PurePosixPath, PureWindowsPath
    131:from string import Template
    132:from typing import BinaryIO
    133:from urllib.parse import urlparse

### Call 34

Command:
    uv run --group dev pytest -q tests/test_command_slots.py 2>&1 | tail -15
Exit: 0
Output:
    ............                                                             [100%]
    12 passed in 4.98s

### Call 35

Command:
    cat >> tests/test_command_slots.py <<'EOF'


    # ---------------------------------------------------------------- R4: command-hook


    def _hook_input(**over) -> str:
        given = {
            "session_id": "s-1", "hook_event_name": "PreToolUse", "tool_name": "Bash",
            "tool_input": {"command": "pytest -q tests/test_x.py", "description": "Run x"},
            "tool_use_id": "toolu_1",
        }  # fmt: skip
        for key, value in over.items():
            if value is None:
                given.pop(key, None)
            else:
                given[key] = value
        return json.dumps(given)


    def _hook(root: Path, capsys, monkeypatch, text: str) -> tuple[int, str, list[str]]:
        """Run `command-hook` on `text` as its stdin: its exit, its stdout, and the session's log."""
        monkeypatch.setattr("sys.stdin", __import__("io").StringIO(text))
        folder = root / ".sdlc" / "work" / NAME
        code = factory.cmd_command_hook(root, NAME, "normal", folder, "s-1")
        log = _common(root) / factory.COMMAND_LOG.format("s-1")
        ids = log.read_text(encoding="utf-8").split() if log.is_file() else []
        return code, capsys.readouterr().out, ids


    def _prefix(root: Path) -> str:
        folder = root / ".sdlc" / "work" / NAME
        return factory.command_call("command-run", root, NAME, "normal", folder)


    def test_the_command_hook_rewrites_a_bash_call(tmp_path, capsys, monkeypatch) -> None:
        """R4: a Bash call is logged by its id, and its input comes back with the command run under
        `command-run`, the original one quoted argument, and the timeout raised by `COMMAND_WAIT`;
        every other key of the input kept."""
        root = _pool(tmp_path, monkeypatch)
        code, out, ids = _hook(root, capsys, monkeypatch, _hook_input())
        assert code == 0 and ids == ["toolu_1"]
        answer = json.loads(out)["hookSpecificOutput"]
        assert answer["hookEventName"] == "PreToolUse"
        given = answer["updatedInput"]
        assert given["description"] == "Run x"
        assert given["command"] == _prefix(root) + " " + shlex.quote("pytest -q tests/test_x.py")
        assert shlex.split(given["command"])[-1] == "pytest -q tests/test_x.py"
        assert given["timeout"] == factory.BASH_DEFAULT_TIMEOUT + factory.COMMAND_WAIT * 1000


    @pytest.mark.parametrize(
        ("timeout", "raised"),
        [(1000, 1000 + 300_000), (400_000, 600_000), (600_000, 600_000), ("x", 420_000)],
    )
    def test_the_command_hook_raises_the_timeout_within_the_tools(
        tmp_path, capsys, monkeypatch, timeout, raised
    ) -> None:
        """R4: the call's own timeout (the default for one that isn't a number) plus the wait,
        capped at the tool's longest."""
        root = _pool(tmp_path, monkeypatch)
        given = {"command": "make", "timeout": timeout}
        _, out, _ = _hook(root, capsys, monkeypatch, _hook_input(tool_input=given))
        assert json.loads(out)["hookSpecificOutput"]["updatedInput"]["timeout"] == raised


    UNTOUCHED = {
        "another tool": {"tool_name": "Read", "tool_input": {"file_path": "/x"}},
        "no command": {"tool_input": {"description": "nothing"}},
        "a command not a string": {"tool_input": {"command": ["ls"]}},
        "no id": {"tool_use_id": None},
        "no input": {"tool_input": None},
    }


    @pytest.mark.parametrize("case", [*UNTOUCHED, "not json", "a list", "already wrapped"])
    def test_the_command_hook_leaves_anything_else_alone(tmp_path, capsys, monkeypatch, case) -> None:
        """R4: another tool, a missing field, input that won't read, or a command that already runs
        under `command-run`: nothing printed, nothing logged, exit 0."""
        root = _pool(tmp_path, monkeypatch)
        if case == "not json":
            text = "{not json"
        elif case == "a list":
            text = "[]"
        elif case == "already wrapped":
            wrapped = _prefix(root) + " " + shlex.quote("ls")
            text = _hook_input(tool_input={"command": wrapped})
        else:
            text = _hook_input(**UNTOUCHED[case])
        assert _hook(root, capsys, monkeypatch, text) == (0, "", [])


    def test_the_command_hook_never_decides_a_permission(tmp_path, capsys, monkeypatch) -> None:
        """R4: the hook's answer holds no `permissionDecision` and no `decision`, so the session's
        permission mode judges every call."""
        root = _pool(tmp_path, monkeypatch)
        _, out, _ = _hook(root, capsys, monkeypatch, _hook_input())
        answer = json.loads(out)
        assert set(answer) == {"hookSpecificOutput"}
        assert set(answer["hookSpecificOutput"]) == {"hookEventName", "updatedInput"}
        assert "decision" not in out and "permissionDecision" not in out


    def test_a_rewritten_command_runs_as_written(tmp_path, monkeypatch) -> None:
        """R4, R5: the rewritten command, run by a shell as the Bash tool would, runs the agent's own
        command through the real script, quotes and all, and passes its exit through."""
        root = _pool(tmp_path, monkeypatch)
        folder = root / ".sdlc" / "work" / NAME
        original = "printf '%s|' \"a b\" 'c'\"'\"'d'; exit 5"
        answer = factory.hook_answer(_hook_input(tool_input={"command": original}),
                                     _prefix(root))  # fmt: skip
        assert answer is not None
        done = subprocess.run(
            ["bash", "-c", answer[0]["hookSpecificOutput"]["updatedInput"]["command"]],
            cwd=folder, capture_output=True, encoding="utf-8", timeout=120,
            env={k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"},
        )  # fmt: skip
        assert (done.returncode, done.stdout) == (5, "a b|c'd|"), done.stderr
    EOF
    uv run --group dev pytest -q tests/test_command_slots.py 2>&1 | tail -15
Exit: 0
Output:
    FAILED tests/test_command_slots.py::test_the_command_hook_raises_the_timeout_within_the_tools[1000-301000]
    FAILED tests/test_command_slots.py::test_the_command_hook_raises_the_timeout_within_the_tools[400000-600000]
    FAILED tests/test_command_slots.py::test_the_command_hook_raises_the_timeout_within_the_tools[600000-600000]
    FAILED tests/test_command_slots.py::test_the_command_hook_raises_the_timeout_within_the_tools[x-420000]
    FAILED tests/test_command_slots.py::test_the_command_hook_leaves_anything_else_alone[another tool]
    FAILED tests/test_command_slots.py::test_the_command_hook_leaves_anything_else_alone[no command]
    FAILED tests/test_command_slots.py::test_the_command_hook_leaves_anything_else_alone[a command not a string]
    FAILED tests/test_command_slots.py::test_the_command_hook_leaves_anything_else_alone[no id]
    FAILED tests/test_command_slots.py::test_the_command_hook_leaves_anything_else_alone[no input]
    FAILED tests/test_command_slots.py::test_the_command_hook_leaves_anything_else_alone[not json]
    FAILED tests/test_command_slots.py::test_the_command_hook_leaves_anything_else_alone[a list]
    FAILED tests/test_command_slots.py::test_the_command_hook_leaves_anything_else_alone[already wrapped]
    FAILED tests/test_command_slots.py::test_the_command_hook_never_decides_a_permission
    FAILED tests/test_command_slots.py::test_a_rewritten_command_runs_as_written
    15 failed, 12 passed in 7.24s

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = """    answer, ident = found
        where = _slot_dir(root)
        if where is not None:"""
    new = """    answer, ident = found
        where = _slot_dir(root)
        if where is not None and SESSION_RE.fullmatch(session):"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """NO_COMMAND_SLOTS = "SDLC_NO_COMMAND_SLOTS"
    """
    new = """NO_COMMAND_SLOTS = "SDLC_NO_COMMAND_SLOTS"
    # A session's id as it may name a log file: never a path.
    SESSION_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
    """
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_command_slots.py 2>&1 | tail -8
Exit: 0
Output:
    ...........................                                              [100%]
    27 passed in 7.99s

### Call 37

Command:
    cat >> tests/test_command_slots.py <<'EOF'


    # ---------------------------------------------------------------- R1, R2, R3: the switch

    NEW = (2, 1, 346)


    @pytest.fixture
    def slots_on(monkeypatch):
        """Per-command holds as a supported `claude` gets them: the suite's switch off, and the
        version a stand-in, so no test runs `claude --version`."""
        monkeypatch.delenv(factory.NO_COMMAND_SLOTS, raising=False)
        monkeypatch.setattr(factory, "_claude_version", lambda: NEW)
        monkeypatch.setattr(factory, "_windows", lambda: False)


    def _seen_in_session(root: Path, monkeypatch) -> list[dict]:
        """Stand in for `_claude()`, noting what the session would see: its hold, and the holds."""
        seen: list[dict] = []

        def session(argv, cwd):
            seen.append({"weight": factory.AGENT_HOLD["weight"],
                         "commands": factory.AGENT_HOLD.get("commands"), "holds": _holds(root)})
            return 0, ["Built it.\n\n## Evidence\n\n$ true\n"], None, None  # fmt: skip

        monkeypatch.setattr(factory, "_claude", session)
        return seen


    FALLBACKS = ["no pool", "windows", "no version", "an old version", "turned off"]


    @pytest.mark.parametrize("why", FALLBACKS)
    def test_command_slots_fall_back_to_the_whole_session_hold(
        tmp_path, capsys, monkeypatch, slots_on, why
    ) -> None:
        """R1: with no pool, on Windows, with a `claude` whose version won't read or is older than
        `COMMAND_SLOTS_FROM`, or one `COMMAND_SLOTS_OFF` names, the session holds its weight for its
        whole life, as before: the hold in place while the session runs, and no hook."""
        root = _pool(tmp_path, monkeypatch)
        if why == "no pool":
            monkeypatch.setattr(factory, "_slot_dir", lambda root: None)
        elif why == "windows":
            monkeypatch.setattr(factory, "_windows", lambda: True)
        elif why == "no version":
            monkeypatch.setattr(factory, "_claude_version", lambda: None)
        elif why == "an old version":
            monkeypatch.setattr(factory, "_claude_version", lambda: (2, 1, 325))
        else:
            off = {"version": "2.1.346", "missed": 1, "at": "2026-12-13T00:00:00Z"}
            (_common(root) / factory.COMMAND_SLOTS_OFF).write_text(json.dumps(off), encoding="utf-8")
        seen = _seen_in_session(root, monkeypatch)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        [s] = seen
        assert s["weight"] == factory.step_weight("agent", 4, 1) and s["commands"] is None
        if why != "no pool":
            assert [(h["change"], h["step"], h["weight"]) for h in s["holds"]] == [(NAME, "agent", 1)]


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
         ("Claude Code\n", None), ("v2.1\n", None)],
    )
    def test_the_claude_version_is_read_as_dotted_numbers(monkeypatch, text, version) -> None:
        """R1: `claude --version`'s first dotted number, None for anything else or a failed run."""
        monkeypatch.setattr(factory.subprocess, "run",
                            lambda argv, **k: subprocess.CompletedProcess(argv, 0, text, ""))  # fmt: skip
        assert factory._claude_version() == version

        def fails(argv, **k):
            raise OSError("no claude")

        monkeypatch.setattr(factory.subprocess, "run", fails)
        assert factory._claude_version() is None


    def test_a_session_with_command_slots_waits_for_nothing(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R2: with per-command holds on and every slot held, the session starts at once, holding
        nothing: no hold file while it runs, and no wait or problem."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        seen = _seen_in_session(root, monkeypatch)
        with ExitStack() as stack:
            _hold_slots(stack, root, range(4))
            code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and "problem" not in out, out
        [s] = seen
        assert s["weight"] == 0 and s["holds"] == [] and s["commands"]["change"] == NAME
        waits = root / ".sdlc" / "work" / NAME / factory.MACHINE_WAITS
        assert not waits.exists()


    def _real_session(monkeypatch, stdout: str = "") -> list[dict]:
        """Stand in for the `claude` the real `_claude()` runs: each call's argv and env noted."""
        calls: list[dict] = []
        real = factory.subprocess.run

        def run(argv, *a, **k):
            if argv[0] != "claude":
                return real(argv, *a, **k)
            calls.append({"argv": list(argv), "env": k.get("env")})
            return subprocess.CompletedProcess(argv, 0, stdout, "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        return calls


    @pytest.mark.parametrize("level", ["normal", "land"])
    def test_a_session_is_given_its_command_hook_on_its_argv(
        tmp_path, monkeypatch, slots_on, level
    ) -> None:
        """R3: the session's argv carries one `--settings`, whose JSON holds one hook, `PreToolUse`
        on `Bash`, running this very script's `command-hook` for the change, its level, its folder
        and a log of its own; the session holds nothing, so its env has no `SDLC_MACHINE_HELD`."""
        root = _pool(tmp_path, monkeypatch)
        folder = root / ".sdlc" / "work" / NAME
        calls = _real_session(monkeypatch)
        machine = factory.load_config(root)[0]["machine"]
        with factory.agent_hold(root, machine, NAME, "agent", level, record=folder):
            factory._claude(["claude", "-p", "x", "--session-id", "s-9"], root)
        [call] = calls
        argv = call["argv"]
        assert argv.count("--settings") == 1
        settings = json.loads(argv[argv.index("--settings") + 1])
        assert list(settings) == ["hooks"] and list(settings["hooks"]) == ["PreToolUse"]
        [entry] = settings["hooks"]["PreToolUse"]
        assert entry["matcher"] == "Bash"
        [hook] = entry["hooks"]
        assert hook["type"] == "command"
        words = shlex.split(hook["command"])
        assert words[:6] == ["uv", "run", "--quiet", "--script", str(factory.FACTORY_SCRIPT),
                             "command-hook"]  # fmt: skip
        assert Path(words[4]).is_absolute()
        named = dict(zip(words[6::2], words[7::2], strict=True))
        assert named["--root"] == str(root) and named["--change"] == NAME
        assert named["--level"] == level and named["--record"] == str(folder)
        assert factory.SESSION_RE.fullmatch(named["--session"])
        assert factory.MACHINE_HELD not in call["env"]


    def test_a_fallback_session_has_no_hook(tmp_path, monkeypatch) -> None:
        """R3: under the fallback (here the suite's own switch) the argv has no `--settings`, and
        the session is told the weight it holds."""
        root = _pool(tmp_path, monkeypatch)
        calls = _real_session(monkeypatch)
        machine = factory.load_config(root)[0]["machine"]
        with factory.agent_hold(root, machine, NAME):
            factory._claude(["claude", "-p", "x", "--session-id", "s-9"], root)
        [call] = calls
        assert "--settings" not in call["argv"] and call["env"][factory.MACHINE_HELD] == "1"
    EOF
    uv run --group dev pytest -q tests/test_command_slots.py 2>&1 | tail -18
Exit: 0
Output:
    tests/test_command_slots.py:409: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_command_slots.py::test_the_claude_version_is_read_as_dotted_numbers[2.1.346 (Claude Code)\n-version0]
    FAILED tests/test_command_slots.py::test_the_claude_version_is_read_as_dotted_numbers[10.0\n-version1]
    FAILED tests/test_command_slots.py::test_the_claude_version_is_read_as_dotted_numbers[-None]
    FAILED tests/test_command_slots.py::test_the_claude_version_is_read_as_dotted_numbers[Claude Code\n-None]
    FAILED tests/test_command_slots.py::test_the_claude_version_is_read_as_dotted_numbers[v2.1\n-None]
    ERROR tests/test_command_slots.py::test_command_slots_fall_back_to_the_whole_session_hold[no pool]
    ERROR tests/test_command_slots.py::test_command_slots_fall_back_to_the_whole_session_hold[windows]
    ERROR tests/test_command_slots.py::test_command_slots_fall_back_to_the_whole_session_hold[no version]
    ERROR tests/test_command_slots.py::test_command_slots_fall_back_to_the_whole_session_hold[an old version]
    ERROR tests/test_command_slots.py::test_command_slots_fall_back_to_the_whole_session_hold[turned off]
    ERROR tests/test_command_slots.py::test_a_marker_for_another_version_leaves_command_slots_on
    ERROR tests/test_command_slots.py::test_a_session_with_command_slots_waits_for_nothing
    ERROR tests/test_command_slots.py::test_a_session_is_given_its_command_hook_on_its_argv[normal]
    ERROR tests/test_command_slots.py::test_a_session_is_given_its_command_hook_on_its_argv[land]
    5 failed, 28 passed, 9 errors in 7.60s

### Call 38

Command:
    grep -n "^def _claude(" plugins/factory/scripts/factory.py && sed -n "$(grep -n '^def _claude(' plugins/factory/scripts/factory.py | cut -d: -f1),+60p" plugins/factory/scripts/factory.py
Exit: 0
Output:
    @contextmanager
    def agent_hold(
        root: Path, machine: dict, change: str, kind: str = "agent", level: str = "normal",
        record: Path | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        """`machine_slots()` for an agent session (355 R4): `kind` `agent`, or `ui-agent` for a UI
        reviewer whose hold covers its screenshots, its weight in `AGENT_HOLD` for the block; its
        wait recorded in `record`, the change folder, when there is one (359 R10)."""
        with machine_slots(root, machine, change, kind, level, step="agent", record=record) as got:
            AGENT_HOLD["weight"] = step_weight(kind, machine["slots"], machine["gate_jobs"])
            try:
                yield got
            finally:
                AGENT_HOLD["weight"] = 0


    def _agent_wait_problem(e: SlotWaitExpired) -> str:
        """What an agent past the machine's wait reports (355 R8): the slots or the memory."""
        what = "memory" if isinstance(e, MemoryWaitExpired) else "the machine's slots"
        return f"no agent session ran: {e}, so {what} stayed short past the wait"

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    a = s.index("def _claude(\n    argv: list[str], cwd: Path\n)")
    b = s.index("def _agent_wait_problem(e: SlotWaitExpired)")
    new = '''def _claude(
        argv: list[str], cwd: Path
    ) -> tuple[int, list[str], str | None, dict | None, list[dict] | None]:
        """Run one headless agent session and return its exit, its replies in order (`_stream()`),
        what went wrong, its figures (`_figures()`), a failed session's included, and the Bash calls
        it ran (`session_calls()`, None with no stream). A session fails on a non-zero exit, no
        `result` event, an error on the last one, or no reply with any text, and then returns no
        reply. Text mode in UTF-8 whatever the locale, no shell, nothing read from stdin.

        With per-command holds (`AGENT_HOLD["commands"]`, 363), the session holds nothing: its argv
        gets the command hook (`command_settings()`, R3), so each Bash call takes an agent's weight
        for as long as it runs, its environment `child_env()` with an agent's share and no
        `MACHINE_HELD`; once it ends, its stream is audited (`command_audit()`, R11), the note left
        in `AGENT_HOLD["note"]`. Under the fallback, its environment is `child_env()` with the share
        of the weight `agent_hold()` holds for it for its whole life (355 R11), so a builder's own
        runs leave room for the steps beside it, and that weight in `MACHINE_HELD` (R7), so a `check`
        it runs counts it. Either way `--by autopilot` and a train's in-loop steps stay the loops'
        alone, whatever a session runs with its `Bash`."""
        slots = load_config(cwd)[0]["machine"]["slots"]
        plan = AGENT_HOLD.get("commands")
        log = None
        if plan is not None:
            key = uuid.uuid4().hex
            log = plan["where"] / COMMAND_LOG.format(key)
            argv = [*argv, "--settings", command_settings(plan, key)]
            env = child_env(machine_share(1, slots))
        else:
            weight = AGENT_HOLD["weight"] or 1
            env = {**child_env(machine_share(weight, slots)), MACHINE_HELD: str(weight)}
        try:
            done = subprocess.run(
                argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=AGENT_TIMEOUT, env=env,
            )  # fmt: skip
        except subprocess.TimeoutExpired:
            return 124, [], f"the agent ran past {AGENT_TIMEOUT // 60} minutes", None, None
        except OSError as e:
            return 127, [], f"claude couldn't be run: {e}", None, None
        finally:
            if log is not None:
                AGENT_HOLD["note"] = command_audit(plan, log, locals().get("done"))
        replies, results = _stream(done.stdout or "")
        figures = _figures(results)
        calls = evidence.session_calls(done.stdout or "")
        if done.returncode or not results or results[-1].get("is_error") or not replies:
            tail = (done.stderr or done.stdout or "").strip()[-500:]
            why = f"the agent session failed: {tail or 'no reply'}"
            return done.returncode or 1, [], why, figures, calls
        return 0, replies, None, figures, calls


    # What this process's agent session holds in the machine's pool while `agent_hold()`'s block
    # runs: `weight`, 0 outside it and with per-command holds; `commands`, the per-command plan
    # (`command_slots()`), when its commands take the weight instead (363); and `note`, what the
    # audit of its stream found (R11). What `_claude()` tells the session, and how it starts it.
    AGENT_HOLD: dict = {"weight": 0}


    def _windows() -> bool:
        return os.name == "nt"


    def _claude_version() -> tuple[int, ...] | None:
        """The running `claude`'s version, the dotted number `claude --version` starts with, or None
        when it won't run or read (R1). Run beside `_claude()` alone, on `agent`'s path."""
        try:
            done = subprocess.run(
                ["claude", "--version"], capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=30, env=child_env(),
            )  # fmt: skip
        except (OSError, subprocess.SubprocessError):
            return None
        m = re.match(r"\\s*(\\d+(?:\\.\\d+)+)(?!\\S*\\.)", done.stdout or "")
        if done.returncode or not m:
            return None
        return tuple(int(n) for n in m.group(1).split("."))


    def _version_text(version: tuple[int, ...]) -> str:
        return ".".join(map(str, version))


    def command_slots(
        root: Path, change: str, level: str, record: Path | None
    ) -> dict | None:
        """The per-command plan for a session about to start (R1), or None for the fallback, the
        whole-session hold: None with no pool (`_slot_dir()`), on Windows, with the suite's own
        `NO_COMMAND_SLOTS`, with a `claude` whose version won't read or is older than
        `COMMAND_SLOTS_FROM`, or one `COMMAND_SLOTS_OFF` names. The plan names the session's
        checkout, change, level and change folder, the git common dir and the version."""
        where = _slot_dir(root)
        if where is None or _windows() or os.environ.get(NO_COMMAND_SLOTS) == "1":
            return None
        version = _claude_version()
        if version is None or version < COMMAND_SLOTS_FROM:
            return None
        with suppress(OSError, ValueError, AttributeError):
            off = json.loads((where / COMMAND_SLOTS_OFF).read_text(encoding="utf-8"))
            if off.get("version") == _version_text(version):
                return None
        return {"root": root, "change": change, "level": level, "record": record, "where": where,
                "version": _version_text(version)}  # fmt: skip


    def command_settings(plan: dict, key: str) -> str:
        """The `--settings` JSON a per-command session starts with (R3): one `PreToolUse` hook on
        `Bash`, this script's `command-hook` for the plan's change, its level, its folder and the
        log `key`. Given on the argv alone, so it reaches no session but those `agent` starts. Pure."""
        hook = command_call("command-hook", plan["root"], plan["change"], plan["level"],
                            plan["record"]) + " " + shlex.join(["--session", key])  # fmt: skip
        entry = {"matcher": "Bash", "hooks": [{"type": "command", "command": hook}]}
        return json.dumps({"hooks": {"PreToolUse": [entry]}})


    def shell_call_ids(stdout: str) -> list[str] | None:
        """The id of every shell call (`evidence.SHELL_TOOLS`) a session's stream holds, a
        sub-agent's included (which `evidence.session_calls()` leaves out), in order: what the audit
        looks for in the session's log (R11). None when no line is an event."""
        ids, events = [], 0
        for line in stdout.splitlines():
            try:
                event = json.loads(line)
            except ValueError:
                continue
            if not isinstance(event, dict) or not isinstance(event.get("type"), str):
                continue
            events += 1
            message = event.get("message")
            content = message.get("content") if isinstance(message, dict) else None
            if event["type"] != "assistant" or not isinstance(content, list):
                continue
            for block in content:
                if (
                    isinstance(block, dict) and block.get("type") == "tool_use"
                    and block.get("name") in evidence.SHELL_TOOLS
                ):  # fmt: skip
                    ids.append(str(block.get("id")))
        return ids if events else None


    def command_audit(plan: dict, log: Path, done: object) -> str | None:
        """Whether every shell call of a per-command session ran held (R11): each id in its stream
        (`shell_call_ids()`) looked for in its `log`. Any missing writes `COMMAND_SLOTS_OFF`, naming
        the `claude` version and how many, and returns the note saying so; never a problem. The log
        is removed either way; no stream (`done` None, or no event in it) is no audit."""
        try:
            logged = set(log.read_text(encoding="utf-8").split()) if log.is_file() else set()
        except OSError:
            logged = set()
        with suppress(OSError):
            log.unlink(missing_ok=True)
        stdout = getattr(done, "stdout", None)
        ids = shell_call_ids(stdout) if isinstance(stdout, str) else None
        missed = [i for i in ids or [] if i not in logged]
        if not missed:
            return None
        off = {"version": plan["version"], "missed": len(missed), "at": _utc_now()}
        with suppress(OSError):
            (plan["where"] / COMMAND_SLOTS_OFF).write_text(json.dumps(off) + "\\n", encoding="utf-8",
                                                           newline="\\n")  # fmt: skip
        return (
            f"{len(missed)} of the session's {len(ids)} commands ran without taking their slot, so "
            f"per-command holds are off for claude {plan['version']}: its sessions hold their weight "
            "whole, as before"
        )


    @contextmanager
    def agent_hold(
        root: Path, machine: dict, change: str, kind: str = "agent", level: str = "normal",
        record: Path | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip
        """`machine_slots()` for an agent session (355 R4), its wait recorded in `record`, the change
        folder, when there is one (359 R10). With per-command holds (`command_slots()`, 363), the
        session's commands take its weight and the session itself none: it takes nothing and waits
        for nothing (R2), but still writes its use row, at weight 0, and `AGENT_HOLD` holds the plan
        for `_claude()`. Under the fallback it holds `kind`'s weight for the whole session, as
        before: `agent`, or `ui-agent` for a UI reviewer whose hold covers its screenshots, its
        weight in `AGENT_HOLD` for the block."""
        weight = step_weight(kind, machine["slots"], machine["gate_jobs"])
        plan = command_slots(root, change, level, record)
        held = weight if plan is not None else 0
        with machine_slots(
            root, machine, change, kind, level, held, step="agent", record=record
        ) as got:
            AGENT_HOLD.update(weight=0 if plan is not None else weight, commands=plan, note=None)
            try:
                yield got
            finally:
                AGENT_HOLD.clear()
                AGENT_HOLD["weight"] = 0


    '''
    s = s[:a] + new + s[b:]
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_command_slots.py 2>&1 | tail -18
Exit: 0
Output:
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x108d38530>

        def test_a_fallback_session_has_no_hook(tmp_path, monkeypatch) -> None:
            """R3: under the fallback (here the suite's own switch) the argv has no `--settings`, and
            the session is told the weight it holds."""
            root = _pool(tmp_path, monkeypatch)
            calls = _real_session(monkeypatch)
            machine = factory.load_config(root)[0]["machine"]
            with factory.agent_hold(root, machine, NAME):
                factory._claude(["claude", "-p", "x", "--session-id", "s-9"], root)
    >       [call] = calls
            ^^^^^^
    E       ValueError: too many values to unpack (expected 1)

    tests/test_command_slots.py:492: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_command_slots.py::test_a_fallback_session_has_no_hook - Val...
    1 failed, 41 passed in 10.99s

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = """        env = {**child_env(machine_share(weight, slots)), MACHINE_HELD: str(weight)}
        try:
            done = subprocess.run("""
    new = """        env = {**child_env(machine_share(weight, slots)), MACHINE_HELD: str(weight)}
        done = None
        try:
            done = subprocess.run("""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = 'AGENT_HOLD["note"] = command_audit(plan, log, locals().get("done"))'
    assert s.count(old) == 1
    s = s.replace(old, 'AGENT_HOLD["note"] = command_audit(plan, log, done)')
    p.write_text(s)
    c = Path("tests/conftest.py")
    t = c.read_text()
    old = '''def _scripts_that_read_memory() -> list[ModuleType]:'''
    new = '''@pytest.fixture(autouse=True)
    def no_command_slots(monkeypatch) -> None:
        """A test never runs `claude --version` nor gives a session the command hook (363): the
        factory takes per-command holds only with a supported `claude`, which a fake `claude` on PATH
        would be asked for. `SDLC_NO_COMMAND_SLOTS=1` (the script's `NO_COMMAND_SLOTS`) keeps every
        session on the whole-session hold, in this process and every child; a test of per-command
        holds unsets it."""
        monkeypatch.setenv("SDLC_NO_COMMAND_SLOTS", "1")


    def _scripts_that_read_memory() -> list[ModuleType]:'''
    assert t.count(old) == 1
    c.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_command_slots.py 2>&1 | tail -3
Exit: 0
Output:
    ..........................................                               [100%]
    42 passed in 11.25s

### Call 41

Command:
    cat >> tests/test_command_slots.py <<'EOF'


    # ---------------------------------------------------------------- R8: a gate and a session


    def test_a_gate_never_waits_behind_a_thinking_session(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R8: a pool of 4, the gate weighing 3 and the agents' room slots 2 and 3, slot 3 held by
        another agent. A gate started while a per-command session thinks takes its slots at once,
        where under the whole-session hold it would wait behind the session's slot 2."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        machine = factory.machine_of(4)
        gates = []

        def session(argv, cwd):
            try:
                with factory.machine_slots(root, machine, "009-other", "gate") as (_, waited):
                    gates.append(waited)
            except factory.SlotWaitExpired:
                gates.append("waited past its wait")
            return 0, ["Built it.\n\n## Evidence\n\n$ true\n"], None, None

        monkeypatch.setattr(factory, "_claude", session)
        with ExitStack() as stack:
            _hold_slots(stack, root, [3])
            _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
            assert gates == [0.0]
            monkeypatch.setenv(factory.NO_COMMAND_SLOTS, "1")
            _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
            assert gates == [0.0, "waited past its wait"], "the fallback's session held slot 2"


    # ---------------------------------------------------------------- R10: a UI reviewer's shots

    UI = '[ui]\nserve = "serve"\nshoot = "shoot {url} {out}"\npaths = ["web/"]\n'


    def _ui_change(tmp_path: Path, monkeypatch) -> Path:
        from factory_helpers import _build_report, _touch

        root = _change(tmp_path)
        _on_main(root, f"[machine]\nslots = 4\n\n{UI}")
        monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
        _touch(root, "web/page.html")
        _build_report(root, 1)
        return root


    def test_a_ui_reviews_hold_covers_only_its_screenshots(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R10: with per-command holds, a UI reviewer holds 2 slots, step `shots`, around its
        screenshots alone, and none once `claude` starts."""
        root = _ui_change(tmp_path, monkeypatch)
        shot, ran = [], []

        def shots(root_, folder, label, ui, role):
            shot.append([(h["step"], h["weight"]) for h in _holds(root)])
            return [], {"problem": None}

        def session(argv, cwd):
            ran.append((factory.AGENT_HOLD["weight"], _holds(root)))
            return 0, ["VERDICT: PASS\n"], None, None

        monkeypatch.setattr(factory, "shots", shots)
        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
        assert code == 0, out
        assert shot == [[("shots", 2)]] and ran == [(0, [])]


    def test_a_ui_reviews_screenshots_wait_for_their_two_slots(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R10: with one slot of the agents' room held, the screenshots' 2 slots never come free:
        past the wait, the review reports the machine's slots and shoots nothing."""
        root = _ui_change(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        shot = []
        monkeypatch.setattr(factory, "shots", lambda *a: shot.append(1) or ([], {"problem": None}))
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["VERDICT: PASS\n"], None, None))
        with factory.machine_slots(root, factory.machine_of(4), "001-agent", "agent"):
            code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "ui", None)
        assert code == 1 and "the machine's slots" in out["problem"] and not shot, out


    # ---------------------------------------------------------------- R11: the audit


    def _stream_ids() -> list[str]:
        return factory.shell_call_ids(STREAM.read_text(encoding="utf-8"))


    def test_the_audit_reads_every_shell_call_a_subagents_included() -> None:
        """R11: every Bash call in the fixture's stream, the sub-agent's among them, which the
        evidence record leaves out; no stream is None."""
        text = STREAM.read_text(encoding="utf-8")
        ids = factory.shell_call_ids(text)
        assert len(ids) == 7 and len(set(ids)) == 7
        own = factory.evidence.session_calls(text)
        assert len(own) < len(ids), "the fixture holds a sub-agent's calls"
        assert factory.shell_call_ids("not a stream\n") is None


    def _audited(root: Path, capsys, monkeypatch, leave_out: int) -> dict:
        """Run a build whose session streams the fixture, its hook having logged every call but
        `leave_out` of them; `cmd_agent`'s output."""
        ids = _stream_ids()
        stream = STREAM.read_text(encoding="utf-8")
        real = factory.subprocess.run

        def run(argv, *a, **k):
            if argv[0] != "claude":
                return real(argv, *a, **k)
            settings = json.loads(argv[argv.index("--settings") + 1])
            hook = settings["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
            key = shlex.split(hook)[-1]
            log = _common(root) / factory.COMMAND_LOG.format(key)
            log.write_text("".join(f"{i}\n" for i in ids[leave_out:]), encoding="utf-8")
            return subprocess.CompletedProcess(argv, 0, stream, "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0 and "problem" not in out, out
        assert list(_common(root).glob("sdlc-factory-command-log-*")) == [], "the log stays"
        return out


    def test_an_unheld_command_turns_command_slots_off(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R11: a session one of whose calls the log never saw writes `COMMAND_SLOTS_OFF` with the
        version and how many were missed, and says so in a `note`, never a problem; the reply is
        filed as usual, and the next session falls back (R1)."""
        root = _pool(tmp_path, monkeypatch)
        out = _audited(root, capsys, monkeypatch, 1)
        assert "per-command holds are off" in out["note"] and out["to"], out
        off = json.loads((_common(root) / factory.COMMAND_SLOTS_OFF).read_text(encoding="utf-8"))
        assert (off["version"], off["missed"]) == ("2.1.346", 1)
        plan = factory.command_slots(root, NAME, "normal", None)
        assert plan is None


    def test_a_session_whose_commands_were_all_held_leaves_no_marker(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """R11: every call logged: no marker, no note, and the log removed."""
        root = _pool(tmp_path, monkeypatch)
        out = _audited(root, capsys, monkeypatch, 0)
        assert "note" not in out
        assert not (_common(root) / factory.COMMAND_SLOTS_OFF).exists()


    def test_a_failed_session_still_removes_its_log(tmp_path, monkeypatch, slots_on) -> None:
        """R11: a session that couldn't run leaves no log behind."""
        root = _pool(tmp_path, monkeypatch)

        def run(argv, *a, **k):
            settings = json.loads(argv[argv.index("--settings") + 1])
            key = shlex.split(settings["hooks"]["PreToolUse"][0]["hooks"][0]["command"])[-1]
            (_common(root) / factory.COMMAND_LOG.format(key)).write_text("x\n", encoding="utf-8")
            raise OSError("no claude")

        monkeypatch.setattr(factory.subprocess, "run", run)
        machine = factory.load_config(root)[0]["machine"]
        with factory.agent_hold(root, machine, NAME):
            code, *_ = factory._claude(["claude", "-p", "x"], root)
        assert code == 127
        assert list(_common(root).glob("sdlc-factory-command-log-*")) == []
    EOF
    uv run --group dev pytest -q tests/test_command_slots.py 2>&1 | tail -10
Exit: 0
Output:
    E       ValueError: '--settings' is not in list

    tests/test_command_slots.py:654: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_command_slots.py::test_a_gate_never_waits_behind_a_thinking_session
    FAILED tests/test_command_slots.py::test_a_ui_reviews_hold_covers_only_its_screenshots
    FAILED tests/test_command_slots.py::test_a_ui_reviews_screenshots_wait_for_their_two_slots
    FAILED tests/test_command_slots.py::test_an_unheld_command_turns_command_slots_off
    FAILED tests/test_command_slots.py::test_a_failed_session_still_removes_its_log
    5 failed, 44 passed in 12.05s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_command_slots.py -k "gate_never or covers_only or unheld" 2>&1 | grep -E "^E |Error|assert" | head -20
Exit: 0
Output:
                assert gates == [0.0]
    >           assert gates == [0.0, "waited past its wait"], "the fallback's session held slot 2"
    E           AssertionError: the fallback's session held slot 2
    E           assert [0.0] == [0.0, 'waited past its wait']
    E
    E             Right contains one more item: 'waited past its wait'
    E             Use -v to get more diff
    tests/test_command_slots.py:525: AssertionError
            assert code == 0, out
    >       assert shot == [[("shots", 2)]] and ran == [(0, [])]
    E       AssertionError: assert ([[]] == [[('shots', 2)]]
    E
    E         At index 0 diff: [] != [('shots', 2)]
    E         Use -v to get more diff)
    tests/test_command_slots.py:564: AssertionError
    >       assert "per-command holds are off" in out["note"] and out["to"], out
    E       KeyError: 'note'
    tests/test_command_slots.py:632: KeyError

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_command_slots.py")
    s = p.read_text()
    old = """        assert gates == [0.0]
            monkeypatch.setenv(factory.NO_COMMAND_SLOTS, "1")
            _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
            assert gates == [0.0, "waited past its wait"], "the fallback's session held slot 2"
    """
    new = """        assert gates == [0.0]
            monkeypatch.setenv(factory.NO_COMMAND_SLOTS, "1")
            with factory.agent_hold(root, machine, NAME):
                session(["claude"], root)
            assert gates == [0.0, "waited past its wait"], "the fallback's session held slot 2"
    """
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """    def run(argv, *a, **k):
            settings = json.loads(argv[argv.index("--settings") + 1])"""
    new = """    real = factory.subprocess.run

        def run(argv, *a, **k):
            if argv[0] != "claude":
                return real(argv, *a, **k)
            settings = json.loads(argv[argv.index("--settings") + 1])"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "with hold:" plugins/factory/scripts/factory.py
Exit: 0
Output:
    8205:    with hold:
    9812:    with hold:

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = """    with hold:
            if shooting:
                rnd = state["round"] if task == "review" else mend_round(state, role)
                label = f"land-{land_round(folder)}" if task in LAND_TASKS else f"round-{rnd}"
                paths, record = shots(root, folder, label, cfg["ui"], role)
    """
    new = """    with hold:
            if shooting:
                rnd = state["round"] if task == "review" else mend_round(state, role)
                label = f"land-{land_round(folder)}" if task in LAND_TASKS else f"round-{rnd}"
                # With per-command holds the session holds nothing, so the screenshots, which run
                # outside it, hold a UI reviewer's weight of their own, let go before `claude`
                # starts (363 R10); under the fallback the session's hold covers them.
                try:
                    with (
                        machine_slots(root, cfg["machine"], folder.name, "ui-agent", level,
                                      step="shots", record=folder)  # fmt: skip
                        if AGENT_HOLD.get("commands") is not None
                        else nullcontext()
                    ):
                        paths, record = shots(root, folder, label, cfg["ui"], role)
                except SlotWaitExpired as e:
                    out = {"change": folder.name, "task": task, "role": role}
                    return emit({**out, "problem": _agent_wait_problem(e)}, 1)
    """
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """        code, replies, problem, figures, *streamed = _claude(argv, root)
        edited = session_edits(root, folder, role, task, session, watched) if watched else None
        calls = streamed[0] if streamed else None
        if figures:
            record_cost(folder, session, role, model, figures, started, _utc_now(), tagged)
        out = {"change": folder.name, "task": task, "role": role, "model": model, "session": session}
        out.update(to=target.relative_to(root).as_posix() if target else None, exit=code)
    """
    new = """        code, replies, problem, figures, *streamed = _claude(argv, root)
            # What the audit of the session's commands found (363 R11): a note, never a problem.
            note = AGENT_HOLD.get("note")
        edited = session_edits(root, folder, role, task, session, watched) if watched else None
        calls = streamed[0] if streamed else None
        if figures:
            record_cost(folder, session, role, model, figures, started, _utc_now(), tagged)
        out = {"change": folder.name, "task": task, "role": role, "model": model, "session": session}
        out.update(to=target.relative_to(root).as_posix() if target else None, exit=code)
        if note:
            out["note"] = note
    """
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_command_slots.py 2>&1 | tail -5
Exit: 0
Output:
    .................................................                        [100%]
    49 passed in 12.38s

### Call 45

Command:
    n=$(grep -n "^def cmd_seed_spec" plugins/factory/scripts/factory.py | cut -d: -f1); sed -n "$((n+36)),$((n+80))p" plugins/factory/scripts/factory.py
Exit: 0
Output:
            started = _utc_now()
            code, replies, problem, figures, *_ = _claude(argv, main)
        if figures:
            record_cost(folder, session, role, model, figures, started, _utc_now(), tagged)
        out = {"seed": seed, "task": "spec", "role": role, "model": model, "session": session,
               "to": (folder / SPEC_DRAFT).relative_to(main).as_posix(), "exit": code}  # fmt: skip
        if problem:
            return emit({**out, "problem": problem}, 1)
        reply = next((r for r in reversed(replies) if holds(role, r)), replies[-1])
        return emit({**out, **_file_draft(main, folder, _placeholders(reply, main))})


    OUTCOME_ID_RE = re.compile(r"\bO\d+\b")


    def serving_clause(serves: str, outcomes: list[dict] | None) -> str | None:
        """`/sdlc:intent`'s serving clause for a draft's `serves:` value: each outcome with its name,
        `serving no outcome` for none, and None, no clause, without a product doc (`outcomes`)."""
        if outcomes is None:
            return None

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = """        started = _utc_now()
            code, replies, problem, figures, *_ = _claude(argv, main)
        if figures:
            record_cost(folder, session, role, model, figures, started, _utc_now(), tagged)
        out = {"seed": seed, "task": "spec", "role": role, "model": model, "session": session,
               "to": (folder / SPEC_DRAFT).relative_to(main).as_posix(), "exit": code}  # fmt: skip
    """
    new = """        started = _utc_now()
            code, replies, problem, figures, *_ = _claude(argv, main)
            note = AGENT_HOLD.get("note")
        if figures:
            record_cost(folder, session, role, model, figures, started, _utc_now(), tagged)
        out = {"seed": seed, "task": "spec", "role": role, "model": model, "session": session,
               "to": (folder / SPEC_DRAFT).relative_to(main).as_posix(), "exit": code}  # fmt: skip
        if note:
            out["note"] = note
    """
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """            started = _utc_now()
                code, replies, problem, figures, *_ = _claude(argv, main)
        except SlotWaitExpired as e:
            return emit({"task": task, "role": role, "problem": _agent_wait_problem(e)}, 1)
        if figures:
            record_cost(run, session, role, AUTOPILOT_MODEL, figures, started, _utc_now(),
                        {"purpose": "autopilot", "task": task})  # fmt: skip
        out = {"task": task, "role": role, "model": AUTOPILOT_MODEL, "session": session,
               "to": target.relative_to(main).as_posix(), "exit": code}  # fmt: skip
    """
    new = """            started = _utc_now()
                code, replies, problem, figures, *_ = _claude(argv, main)
                note = AGENT_HOLD.get("note")
        except SlotWaitExpired as e:
            return emit({"task": task, "role": role, "problem": _agent_wait_problem(e)}, 1)
        if figures:
            record_cost(run, session, role, AUTOPILOT_MODEL, figures, started, _utc_now(),
                        {"purpose": "autopilot", "task": task})  # fmt: skip
        out = {"task": task, "role": role, "model": AUTOPILOT_MODEL, "session": session,
               "to": target.relative_to(main).as_posix(), "exit": code}  # fmt: skip
        if note:
            out["note"] = note
    """
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 47

Command:
    cat >> tests/test_gate_queue.py <<'EOF'


    # ---------------------------------------------------------------- 363: an agent's command


    def test_the_board_counts_a_commands_hold(tmp_path) -> None:
        """363 R12: an agent's command, held by `command-run`'s hold, reads in core as an agent's
        session did: `machine_use()` counts it under `agent`, and a command waiting for its slot is
        a ticket of kind `agent`, weight 1, in `gate_queue()`."""
        root = _change(tmp_path)
        machine = factory.machine_of(4)
        with factory.command_hold(root, machine, NAME):
            assert sdlc.machine_use(root)["by_kind"] == {"agent": 1}
        assert sdlc.machine_use(root)["by_kind"] == {}
        where = _common(root)
        # A pool of 4: the agents' room is slots 2 and 3; both held, so a command waits.
        fds = [os.open(where / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT) for k in (2, 3)]
        try:
            for fd in fds:
                assert factory._try_lock(fd)
            done = []

            def waiter() -> None:
                try:
                    with factory.command_hold(root, machine, "010-build", wait=20):
                        done.append("held")
                except factory.SlotWaitExpired:
                    done.append("gave up")

            thread = threading.Thread(target=waiter)
            thread.start()
            _until(lambda: sdlc.gate_queue(root))
            assert [(q["change"], q["kind"], q["weight"]) for q in sdlc.gate_queue(root)] == [
                ("010-build", "agent", 1)
            ]
            for fd in fds:
                factory._unlock(fd)
            thread.join(30)
            assert done == ["held"] and sdlc.gate_queue(root) == []
        finally:
            for fd in fds:
                os.close(fd)
    EOF
    uv run --group dev pytest -q tests/test_gate_queue.py -k commands_hold 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 44 deselected in 0.81s

### Call 48

Command:
    echo "SDLC_CPUS=${SDLC_CPUS:-unset}"
Exit: 0
Output:
    SDLC_CPUS=1

### Call 49

Command:
    uv run --group dev pytest -q -n 1 tests/test_command_slots.py tests/test_machine.py tests/test_gate_queue.py tests/test_registry.py tests/test_windows.py tests/test_modules.py
Exit: 1
Output:
            command added without it fails here. The check, the build and `claude` pass it the share of
            `gate_jobs`, one argument; the setup and the UI commands pass none, so they are never given an
            `SDLC_CPUS` of the script's."""
            wrong, given, shares = [], set(), {}
            for path in FACTORY_SCRIPTS:
                for function, call in _children(path):
                    env = _given_child_env(call)
                    if env is not None:
                        given.add(function)
                        shares.setdefault(function, []).append(len(env.args) + len(env.keywords))
                    elif not _git_call(call) and function not in OWN_ENV:
                        wrong.append(f"{path.name}:{call.lineno} in {function}")
    >       assert not wrong, f"these start a child without child_env(): {wrong}"
    E       AssertionError: these start a child without child_env(): ['factory.py:6917 in _claude', 'factory.py:7163 in cmd_command_run']
    E       assert not ['factory.py:6917 in _claude', 'factory.py:7163 in cmd_command_run']

    tests/test_modules.py:983: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_every_host_command_gets_child_env - Assert...
    1 failed, 671 passed in 116.31s (0:01:56)

### Call 50

Command:
    sed -n 920,1000p tests/test_modules.py
Exit: 0
Output:
                elif not _git_call(call) and function not in OWN_ENV:
                    wrong.append(f"{path.name}:{call.lineno} in {function}")
        assert not wrong, f"these start a child without child_env(): {wrong}"
        assert given >= HOST_CHILDREN, f"no child_env() in {sorted(HOST_CHILDREN - given)}"
        shared = sorted(f for f in SHARED_CHILDREN if set(shares[f]) != {1})
        unshared = sorted(f for f in UNSHARED_CHILDREN if set(shares[f]) != {0})
        assert not shared, f"child_env() is given no jobs in {shared}: they take the share"
        assert not unshared, f"child_env() is given jobs in {unshared}: they take no SDLC_CPUS"


    # 332 R4: the core's host commands today, each a `_sh(...)` child, by the function it is in.
    CORE_HOST_CHILDREN = {
        "cmd_lookup", "cmd_accept", "cmd_gate", "_host_scope", "_run_host_cases", "cmd_release",
        "cmd_publish", "_evidence", "_step_cleanup", "archive",
    }  # fmt: skip
    # R5: the script's re-runs of itself, each building its child's environment from `host_env()`.
    CORE_RERUNS = {"_handoff", "_run_own"}


    def _given_host_env(call: ast.Call) -> bool:

### Call 51

Command:
    grep -n "^HOST_CHILDREN\|^SHARED_CHILDREN\|^UNSHARED_CHILDREN\|^OWN_ENV" -A6 tests/test_modules.py
Exit: 0
Output:
    911:OWN_ENV = {"memory_pressure", "_stop", "_sdlc", "run_step", "_run_one", "_run_group"}
    912-# The host's commands and `claude`, each of which must take `child_env()`: the check, the build
    913-# and `claude` with the share of `gate_jobs` (one argument), the setup and the UI commands with no
    914-# share of the script's (none), as REFERENCE.md's *The machine's share* promises.
    915:SHARED_CHILDREN = {"_run_check", "_claude"}
    916:UNSHARED_CHILDREN = {"_run_setup", "_serve", "shots"}
    917:HOST_CHILDREN = SHARED_CHILDREN | UNSHARED_CHILDREN
    918-
    919-
    920-def _children(path: Path):
    921-    """Each `subprocess.run` or `subprocess.Popen` call in `path`, with the top-level function
    922-    it is in."""
    923-    for top in _tree(path).body:

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = """        argv = [*argv, "--settings", command_settings(plan, key)]
            env = child_env(machine_share(1, slots))
        else:
            weight = AGENT_HOLD["weight"] or 1
            env = {**child_env(machine_share(weight, slots)), MACHINE_HELD: str(weight)}
        done = None
        try:
            done = subprocess.run(
                argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=AGENT_TIMEOUT, env=env,
            )  # fmt: skip"""
    new = """        argv = [*argv, "--settings", command_settings(plan, key)]
            weight, told = 1, {}
        else:
            weight = AGENT_HOLD["weight"] or 1
            told = {MACHINE_HELD: str(weight)}
        done = None
        try:
            done = subprocess.run(
                argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=AGENT_TIMEOUT,
                env={**child_env(machine_share(weight, slots)), **told},
            )  # fmt: skip"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """    weight = step_weight("agent", machine["slots"], machine["gate_jobs"])
        env = {**child_env(machine_share(weight, machine["slots"])), MACHINE_HELD: str(weight)}
        try:"""
    new = """    weight = step_weight("agent", machine["slots"], machine["gate_jobs"])
        try:"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """                done = subprocess.run(_agent_shell(command), env=env)"""
    new = """                done = subprocess.run(
                        _agent_shell(command),
                        env={**child_env(machine_share(weight, machine["slots"])),
                             MACHINE_HELD: str(weight)},
                    )  # fmt: skip"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    t = Path("tests/test_modules.py")
    x = t.read_text()
    old = """# share of the script's (none), as REFERENCE.md's *The machine's share* promises.
    SHARED_CHILDREN = {"_run_check", "_claude"}"""
    new = """# share of the script's (none), as REFERENCE.md's *The machine's share* promises. An agent's own
    # command under `command-run` (363) takes an agent's share too.
    SHARED_CHILDREN = {"_run_check", "_claude", "cmd_command_run"}"""
    assert x.count(old) == 1
    t.write_text(x.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_every_host_command_gets_child_env tests/test_command_slots.py 2>&1 | tail -3
Exit: 0
Output:
    ..................................................                       [100%]
    50 passed in 43.60s

### Call 53

Command:
    grep -n "machine's share\|SDLC_CPUS" docs/REFERENCE.md | head; grep -n "^#\+ .*[Mm]achine\|slots\b" plugins/factory/README.md | head -20
Exit: 0
Output:
    105:The agents fill only the slots where a person would otherwise judge: drafting, building,
    295:  from one pool of machine slots, the base branch's `[machine] slots` (unset, the usable cores),
    300:  sets one. A gate holds one of the pool's first `gate_jobs` slots, its turn, and takes the rest of
    305:  printing `NNN-slug: waiting for 7 gate slots (9 of 10 in use)` (an agent names its own room first:
    306:  `waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the pool)`), and
    309:  once it holds its slots. A step waits at most `SLOT_WAIT` (an hour): past it, a build round's gate
    311:  train; a `check` exits 1, an agent reports a problem naming the machine's slots, and a `precheck`
    317:  its slots, printing `NNN-slug: waiting for memory (the machine reports memory pressure)` once, on
    321:- **The gate queue.** Freed slots go to the waiting step first in line, never to whichever poller
    323:  ticket beside the slot locks in the git common dir, naming its kind and the slots it waits for,
    326:  gate, a `check`, a `precheck`, an agent, a hand gate). Each step ahead claims the free slots it
    337:  waited 40s)`. A waiting step writes why into its ticket each time the reason changes: `slots`
    338:  while the slots it needs aren't free, `memory` while they are but the machine reports pressure.
    341:  Once a step holds its slots it keeps a hold beside them (`sdlc-factory-gate-hold-<token>.json`
    344:  them how many of the pool's slots are in use, by kind of step, and the last reading. Only the
    348:  slots (`pool`) and for memory (`memory`), and whether it took its slots (`took`, `false` for a
    353:  `runs/machine-use.jsonl` as it lets its slots go, failed or timed out included: what it used, its children's CPU seconds and
    363:  used against the share given and the slots held: the evidence for sizing `[machine] slots`.
    792:# slots = 10                               # the pool every heavy step takes its weight from:
    794:                                           # cores * weight / slots in SDLC_CPUS

### Call 54

Command:
    sed -n 292,320p plugins/factory/README.md; sed -n 297,330p docs/REFERENCE.md
Exit: 0
Output:
    default pool of 18 on 18 cores a gate is told 13 and an agent session 1; for a hand gate without
    the factory it is every core. This changed with the machine budget: under `gate_jobs = 1` a gate
    and every agent session were told every core. The script sets it over any value already in the
    environment, and nothing else the plugin runs is given it: not the factory's other host commands
    (`open-seed`'s `[commands] worktree_setup`, and `shots`' `[ui] serve` and `[ui] shoot`, which see
    `SDLC_CPUS` only as the factory's own environment has it), and not ship's commands, a hand
    `sdlc.py accept`, or the retrospective's.

    A check may ignore it and behave exactly as before. One that starts a worker per core can take
    its share instead, falling back to every core when run by hand:

    ```sh
    pytest -n "${SDLC_CPUS:-auto}"
    make -j"${SDLC_CPUS:-$(nproc)}"
    cargo build --jobs "${SDLC_CPUS:-0}"      # or a tool's own --jobs, -j or -n
    ```

    So the steps holding the pool fill the machine once, not once each. Before a factory step takes
    its free slots it also reads the machine's memory pressure (macOS's kernel pressure level of
    warn or worse, Linux's PSI `some avg10` of 10 or more, else `MemAvailable` under a tenth of

### Call 55

Command:
    grep -n "every heavy step" -A4 AGENTS.md
Exit: 0
Output:
    363:the spec itself its record (`move_spec()`), so no agent edits an approved spec; every heavy step
    364-(a gate, `check`, `precheck`, `accept`, an agent session) holds its plugin-defined weight of the
    365-base branch's `[machine] slots` (`step_weight()`, `machine_slots()`), locks in the git common dir,
    366-never `sdlc.lock`, given in the gate queue's order (`queue_order()`: landings, then urgent, then
    367-dependents and the longest wait; `take_plan()`), and is told its share in `SDLC_CPUS`; a gate,

### Call 56

Command:
    grep -n "^- \*\*\`factory\`\*\*\|^- \*\*\`parked\`\*\*" docs/FEATURES.md; sed -n 66,76p docs/FEATURES.md | cut -c1-120
Exit: 0
Output:
    72:- **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Specified: `plugins/factory/README.md`. Depends on: `change`, `gate`.
    73:- **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the perso
    - **`landed`**: committed on the base branch: a change's own commit, then its `Close` commit. Specified: `docs/REFERENCE
    - **`retro`**: the outermost loop: a look across every change and release since the last retrospective, ending in one `R
    - **`direction`**: the doc of goals, milestones and the next major release that the retro keeps. Specified: `templates/d
    - **`outcome`**: a line of the product doc saying what users get, which goals and changes cite and the retro scores. Spe
    - **`drift`**: what a newer plugin changed in a doc setup copied, told apart from what the host changed, so setup can pr
    - **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean.
    - **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a
    - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), wi

    ## Skills

### Call 57

Command:
    grep -n "^def step_weight" -A6 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1032:def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
    1033-    """The slots a step of `kind` takes from a pool of `slots` (355 R3): a gate and an accept the
    1034-    pool's `GATE_SHARE` divided by `gate_jobs`, an agent session 1, a UI reviewer's (whose hold
    1035-    covers its screenshots) 2; each between 1 and `slots`. The plugin's alone: no host key sets
    1036-    one. Pure; `factory_records.py` keeps a copy, pinned."""
    1037-    if kind in ("gate", "accept"):
    1038-        weight = max(1, (slots * GATE_SHARE[0] // GATE_SHARE[1]) // max(1, gate_jobs))

### Call 58

Command:
    grep -rn "step_weight" tests/test_modules.py tests/test_machine.py | grep -i "source\|_function\|docstring" | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 59

Command:
    sh -c "grep -q '^- \*\*\`command-hook\`\*\*: ' docs/FEATURES.md && grep -q '^- \*\*\`command-run\`\*\*: ' docs/FEATURES.md"
Exit: 0
Output:
    (Bash completed with no output)

### Call 60

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_command_slots.py tests/test_gate_queue.py tests/conftest.py tests/test_modules.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_command_slots.py tests/test_gate_queue.py tests/conftest.py tests/test_modules.py
Exit: 1
Output:
    7250 | /         with suppress(OSError):
    7251 | |             with (where / COMMAND_LOG.format(session)).open("a", encoding="utf-8",
    7252 | |                                                             newline="\n") as f:  # fmt: skip
         | |_______________________________________________________________________________^
    7253 |                   f.write(ident + "\n")
    7254 |       print(json.dumps(answer), flush=True)
         |
    help: Combine `with` statements

    E501 Line too long (102 > 100)
       --> tests/test_command_slots.py:416:101
        |
    414 |     """R1: `claude --version`'s first dotted number, None for anything else or a failed run."""
    415 |     monkeypatch.setattr(factory.subprocess, "run",
    416 |                         lambda argv, **k: subprocess.CompletedProcess(argv, 0, text, ""))  # fmt: skip
        |                                                                                                     ^^
    417 |     assert factory._claude_version() == version
        |

    Found 2 errors.

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = """        with suppress(OSError):
                with (where / COMMAND_LOG.format(session)).open("a", encoding="utf-8",
                                                                newline="\\n") as f:  # fmt: skip
                    f.write(ident + "\\n")"""
    new = """        log = where / COMMAND_LOG.format(session)
            with suppress(OSError), log.open("a", encoding="utf-8", newline="\\n") as f:
                f.write(ident + "\\n")"""
    assert s.count(old) == 1, s.count(old)
    p.write_text(s.replace(old, new))
    t = Path("tests/test_command_slots.py")
    x = t.read_text()
    old = """    monkeypatch.setattr(factory.subprocess, "run",
                            lambda argv, **k: subprocess.CompletedProcess(argv, 0, text, ""))  # fmt: skip
    """
    new = """    def ran(argv, **k):
            return subprocess.CompletedProcess(argv, 0, text, "")

        monkeypatch.setattr(factory.subprocess, "run", ran)
    """
    assert x.count(old) == 1
    t.write_text(x.replace(old, new))
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_command_slots.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_command_slots.py tests/test_gate_queue.py tests/conftest.py tests/test_modules.py
Exit: 0
Output:
    1 file reformatted, 1 file left unchanged
    All checks passed!
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, tests/test_command_slots.py. Call Read before editing.]

### Call 62

Command:
    uv run --group dev pytest -q -n 1 tests/test_command_slots.py tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py tests/test_windows.py tests/test_registry.py tests/test_feature_map.py tests/test_factory_agent.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 25%]
    ........................................................................ [ 34%]
    ........................................................................ [ 42%]
    ........................................................................ [ 51%]
    ........................................................................ [ 60%]
    ........................................................................ [ 68%]
    ........................................................................ [ 77%]
    ........................................................................ [ 85%]
    ........................................................................ [ 94%]
    ...............................................                          [100%]
    839 passed in 210.61s (0:03:30)

### Call 63

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 363
Exit: 0
Output:
    363-agent-command-slots: waiting for 6 gate slots (8 of 10 in use)
    363-agent-command-slots: place 1 in line for 6 gate slots (normal; 1 open changes wait on it; waited 0s)
    Command did not complete within its 600s timeout and was moved to the background (ID: boqvmbrtd). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf

### Call 64

Command:
    git diff --stat && git diff plugins/factory/scripts/factory.py | grep "^[-+]" | grep -v "^+++\|^---" | head -80
Exit: 0
Output:
    +
    +def _claude_version() -> tuple[int, ...] | None:
    +    """The running `claude`'s version, the dotted number `claude --version` starts with, or None
    +    when it won't run or read (R1). Run beside `_claude()` alone, on `agent`'s path."""
    +    try:
    +        done = subprocess.run(
    +            ["claude", "--version"], capture_output=True, encoding="utf-8", errors="replace",
    +            stdin=subprocess.DEVNULL, timeout=30, env=child_env(),
    +        )  # fmt: skip
    +    except (OSError, subprocess.SubprocessError):
    +        return None
    +    m = re.match(r"\s*(\d+(?:\.\d+)+)(?!\S*\.)", done.stdout or "")
    +    if done.returncode or not m:
    +        return None
    +    return tuple(int(n) for n in m.group(1).split("."))
    +
    +
    +def _version_text(version: tuple[int, ...]) -> str:
    +    return ".".join(map(str, version))
    +

### Call 65

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/boqvmbrtd.output; for i in $(seq 110); do grep -qE "passed|failed|error" "$f" 2>/dev/null && break; sleep 5; done; tail -c 1500 "$f"
Exit: 0
Output:
    363-agent-command-slots: waiting for 6 gate slots (8 of 10 in use)
    363-agent-command-slots: place 1 in line for 6 gate slots (normal; 1 open changes wait on it; waited 0s)
    All checks passed!
    401 files already formatted

### Call 66

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/boqvmbrtd.output; for i in $(seq 110); do grep -qE "[0-9]+ (passed|failed)" "$f" 2>/dev/null && break; sleep 5; done; tail -c 2500 "$f"
Exit: 0
Output:
    ........................................................................ [ 75%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 79%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 82%]
    ........................................................................ [ 83%]
    ........................................................................ [ 85%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 88%]
    ........................................................................ [ 90%]
    ........................................................................ [ 91%]
    ........................................................................ [ 92%]
    ........................................................................ [ 93%]
    ........................................................................ [ 94%]
    ........................................................................ [ 96%]
    ........................................................................ [ 97%]
    ..................................................................

### Call 67

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/boqvmbrtd.output; for i in $(seq 110); do grep -qE "[0-9]+ (passed|failed) in" "$f" 2>/dev/null && break; sleep 5; done; grep -E "^FAILED|^ERROR|passed in|failed in" "$f"
Exit: 0
Output:
    (Bash completed with no output)

### Call 68

Command:
    cat .pytest_cache/v/cache/lastfailed 2>/dev/null | head -20
Exit: 0
Output:
    {}

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = 'm = re.match(r"\\s*(\\d+(?:\\.\\d+)+)(?!\\S*\\.)", done.stdout or "")'
    assert s.count(old) == 1, old
    p.write_text(s.replace(old, 'm = re.match(r"\\s*(\\d+(?:\\.\\d+)+)", done.stdout or "")'))
    EOF
    grep -n 're.match(r"\\s\*(\\d+' plugins/factory/scripts/factory.py && uv run --group dev pytest -q tests/test_command_slots.py -k version
Exit: 0
Output:
    6961:    m = re.match(r"\s*(\d+(?:\.\d+)+)", done.stdout or "")
    ........                                                                 [100%]
    8 passed, 41 deselected in 1.68s

### Call 70

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 363
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bhybhx7ji. Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/bhybhx7ji.out

### Call 71

Command:
    grep -rln "COMMANDS\b" tests/ | xargs grep -ln "factory" | head; grep -rn "def test.*every.*command" tests/*.py | head -20
Exit: 0
Output:
    tests/test_registry.py
    tests/test_retro_hosts.py
    tests/in_process.py
    tests/test_autopilot.py
    tests/test_surface.py
    tests/test_modules.py
    tests/fixtures/evidence-part-behaviour.evidence.md
    tests/test_modules.py:969:def test_every_host_command_gets_child_env() -> None:
    tests/test_modules.py:1044:def test_every_core_host_command_gets_host_env() -> None:
    tests/test_registry.py:147:def test_contributing_names_every_own_script_command() -> None:
    tests/test_land.py:1708:def test_every_landing_call_to_an_own_script_command_is_pinned() -> None:
    tests/test_surface.py:140:def test_the_factory_command_regex_finds_every_command() -> None:
    tests/test_skills.py:1271:def test_every_command_a_skill_runs_has_a_rule(skill: Path) -> None:
    tests/test_skills.py:1279:def test_every_rule_is_for_a_command_the_skill_runs(skill: Path) -> None:

### Call 72

Command:
    grep -n "COMMANDS" tests/test_autopilot.py tests/in_process.py tests/test_retro_hosts.py | head; sed -n 130,160p tests/test_surface.py
Exit: 0
Output:
        """R3: the copy of the registry `retro.py` reads from each script's text finds what each
        script registers, so a new decorator shape fails here."""
        factory = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
        loaded = _load("factory_surface", factory)
        found = sdlc.retro.COMMAND_RE.findall(factory.read_text(encoding="utf-8"))
        assert sorted(found) == sorted(loaded.COMMANDS)
        core = sdlc.retro.COMMAND_RE.findall((ROOT / "scripts" / "sdlc.py").read_text("utf-8"))
        assert sorted(core) == sorted(sdlc.COMMANDS)


    def test_the_factory_is_listed_only_when_in_play(tmp_path: Path, monkeypatch) -> None:
        """R3: the factory's skills and commands, tagged as its, when it is enabled or the repo is the
        plugin's own; left out otherwise."""
        root = _repo(tmp_path)
        assert not [i for i in _surface(root)["items"] if i["plugin"] == "sdlc-factory"]
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
        listed = {i["name"] for i in _surface(root)["items"] if i["plugin"] == "sdlc-factory"}
        assert {"sdlc-factory:build", "factory.py:land", "factory.py:check"} <= listed
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
        monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)

### Call 73

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/bhybhx7ji.output; for i in $(seq 115); do grep -qE "[0-9]+ (passed|failed)[ ,].* in [0-9]" "$f" 2>/dev/null && break; sleep 5; done; grep -E "^FAILED|^ERROR| in [0-9.]+s" "$f" | tail -20; tail -c 300 "$f"
Exit: 0
Output:
    ..... [ 85%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 88%]
    ...............................................

### Call 74

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/bhybhx7ji.output; for i in $(seq 115); do grep -qE " in [0-9.]+s" "$f" 2>/dev/null && break; sleep 5; done; grep -E "^FAILED|^ERROR| in [0-9.]+s|^[_]{3,} " "$f" | tail -30; grep -c F "$f"
Exit: 0
Output:
    _______ test_the_selection_on_this_repo_is_bounded[evidence_problems-21] _______
    __________ test_the_selection_on_this_repo_is_bounded[queue_order-13] __________
    ________ test_the_selection_on_this_repo_is_bounded[_resolve_trunk-39] _________
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[evidence_problems-21]
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[queue_order-13]
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[_resolve_trunk-39]
    3 failed, 5854 passed, 62 skipped in 698.71s (0:11:38)
    6

### Call 75

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/bhybhx7ji.output; awk '/test_the_selection_on_this_repo_is_bounded\[queue_order-13\] ___/,/^____.*_resolve_trunk/' "$f" | grep -E "^E |assert|def test|bound" | head -30; cd <path-to-clone>/.claude/worktrees/363-agent-command-slots && grep -n "def test_the_selection_on_this_repo_is_bounded" -B30 tests/test_round_tests.py | head -60
Exit: 0
Output:
    952-    doesn't hold: it is a superset of any round's, so this errs toward picking."""
    953-    change, names, file = case
    954-    picked = file in rounds.select_names(ROOT, names)
    955-    assert picked != ((change, file) in KNOWN_MISSES), (change, file)
    956-
    957-
    958-def test_the_known_misses_are_bounded() -> None:
    959-    """R6: the corpus isn't empty, every known miss is one of its cases, and they are at most a
    960-    fifth of it."""
    961-    cases = {(change, file) for change, _, file in CORPUS}
    962-    assert CORPUS and set(KNOWN_MISSES) <= cases
    963-    assert len(KNOWN_MISSES) * 5 <= len(CORPUS)
    964-
    965-
    966-@pytest.mark.parametrize(
    967-    ("name", "cap"),
    968-    [("evidence_problems", 21), ("queue_order", 13), ("cmd_ready", 24), ("render_issue", 8),
    969-     ("folder_ignores", 61), ("_resolve_trunk", 39)],
    970-)  # fmt: skip
    971:def test_the_selection_on_this_repo_is_bounded(name, cap) -> None:

### Call 76

Command:
    sed -n 971,990p tests/test_round_tests.py; git log --oneline -3 -- tests/test_round_tests.py; git log -1 --format=%s -S'("queue_order", 13)' -- tests/test_round_tests.py
Exit: 0
Output:
        `_resolve_trunk`'s rose by one with 355's `tests/test_machine.py`, which calls the factory's
        `cmd_gate` and `cmd_accept`, names `sdlc.py` defines too."""
        picked = set(rounds.select_names(ROOT, {name})) - {"tests/test_round_tests.py"}
        assert len(picked) <= cap, sorted(picked)


    WIDE_LISTERS = {
        # Each lists `skills/ship/SKILL.md` through a part, a tuple or a listing it can't fully read.
        "tests/test_list_part.py": (
            HEAD + 'def test_it(name):\n    assert list((ROOT / "skills" / name).glob("*.md"))\n'
        ),
        "tests/test_list_tuple.py": (
            HEAD + 'def test_it():\n    for d in (ROOT / "skills", ROOT / "docs"):\n'
            '        assert list(d.rglob("*.md"))\n'
        ),
        "tests/test_list_listed.py": (
    7ba33d9e One machine budget for the factory instead of separate contention knobs
    41c3fca2 The round gate runs only the tests a change can reach
    da464db3 A round gate on a shared script runs the tests that change can reach, not most of the suite
    A round gate on a shared script runs the tests that change can reach, not most of the suite

### Call 77

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k selection_on_this_repo 2>&1 | grep -E "assert [0-9]+ <=|passed|failed"
Exit: 0
Output:
    E       assert 22 <= 21
    E       assert 14 <= 13
    E       assert 40 <= 39
    3 failed, 3 passed, 63 deselected in 76.22s (0:01:16)

### Call 78

Command:
    for n in $(grep -oE "^(def [a-zA-Z_]+|[A-Z_]+ =)" tests/test_command_slots.py | sed -E 's/^def //; s/ =$//'); do grep -qE "^(def $n\(|$n = )" tests/test_machine.py && echo "clash: $n"; done; sed -n 1,20p tests/test_command_slots.py | grep import
Exit: 0
Output:
    clash: _common
    clash: _holds
    clash: UI
    from __future__ import annotations
    import json
    import os
    import shlex
    import subprocess
    import threading
    from contextlib import ExitStack
    from pathlib import Path
    import pytest
    from factory_helpers import NAME, ROOT, _change, _gate_config, _on_main, _run, factory

### Call 79

Command:
    grep -n "^def _holds" -A8 tests/test_machine.py; grep -n "^def _common" -A6 tests/test_machine.py | head -8
Exit: 0
Output:
    1024:def _holds(root: Path) -> list[dict]:
    1025-    return [json.loads(p.read_text(encoding="utf-8"))
    1026-            for p in sorted(_common(root).glob(factory.HOLD_GLOB))]  # fmt: skip
    1027-
    1028-
    1029-def test_a_step_holding_slots_says_so_and_clears_it(tmp_path) -> None:
    1030-    """359 R4: while a step holds its slots it keeps a hold in the git common dir (its change,
    1031-    kind, step, weight, slots and since) whose lock is held; the hold goes however the step
    1032-    ends."""
    448:def _common(root: Path) -> Path:
    449-    out = subprocess.run(
    450-        ["git", "rev-parse", "--path-format=absolute", "--git-common-dir"], cwd=root,
    451-        capture_output=True, encoding="utf-8", check=True,
    452-    )  # fmt: skip
    453-    return Path(out.stdout.strip())
    454-

### Call 80

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    src = Path("tests/test_command_slots.py").read_text()
    body = src[src.index('STREAM = ROOT'):]
    # Drop the helpers and constant test_machine.py already has.
    body = re.sub(r'\ndef _common\(root: Path\) -> Path:\n(?:    .*\n|\n(?=    ))*', '\n', body)
    body = re.sub(r'\ndef _holds\(root: Path\) -> list\[dict\]:\n(?:    .*\n|\n(?=    ))*', '\n', body)
    body = body.replace("UI = '[ui]\\nserve = \"serve\"\\nshoot = \"shoot {url} {out}\"\\npaths = [\"web/\"]\\n'\n", "")
    assert "def _common" not in body and "def _holds" not in body and "\nUI = " not in body
    head = '''

    # ---------------------------------------------------------------- 363: an agent's commands take
    # its weight, not its session. A session `factory.py agent` starts is given a `PreToolUse` hook on
    # its argv (`command-hook`), which rewrites each Bash call to run under `command-run`, which holds
    # one agent slot for the command's life; where that can't be relied on, the session holds its
    # weight for its whole life, as before.

    '''
    m = Path("tests/test_machine.py")
    t = m.read_text()
    t = t.replace("import os\nimport subprocess\n", "import os\nimport shlex\nimport subprocess\n", 1)
    t = t.replace("import sys\nimport tomllib\n", "import sys\nimport threading\nimport tomllib\n", 1)
    assert "import shlex" in t and "import threading" in t
    m.write_text(t.rstrip("\n") + "\n" + head + body)
    EOF
    git rm -q --cached tests/test_command_slots.py 2>/dev/null; rm tests/test_command_slots.py && uv run --group dev ruff format tests/test_machine.py && uv run --group dev ruff check tests/test_machine.py
Exit: 0
Output:
    1 file reformatted
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_machine.py. Call Read before editing.]

### Call 81

Command:
    uv run --group dev pytest -q tests/test_machine.py tests/test_round_tests.py
Exit: 0
Output:
    ........................................................................ [ 25%]
    ........................................................................ [ 51%]
    ........................................................................ [ 77%]
    ...............................................................          [100%]
    279 passed in 185.22s (0:03:05)

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/363-agent-command-slots/plan.md")
    s = p.read_text()
    old = """- `tests/test_command_slots.py` (new): R1–R11 tests.
    - `tests/test_gate_queue.py`: `test_the_board_counts_a_commands_hold` (R12).
    - `tests/test_machine.py`: unchanged. Its tests run under the fallback."""
    new = """- `tests/test_machine.py`: R1–R11 tests, in a section of their own at the end, as the spec's
      Verification names that file. Its earlier tests are unchanged and run under the fallback.
    - `tests/test_gate_queue.py`: `test_the_board_counts_a_commands_hold` (R12).
    - `tests/test_modules.py`: `cmd_command_run` joins `SHARED_CHILDREN`, the children that take
      `child_env()` with a share."""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """- **R13's FEATURES entries are proved by an acceptance check.**"""
    new = """- **No new test file.** The tests first went into a new `tests/test_command_slots.py`. That file
      calls `queue_order()`, `evidence_problems()` and `_resolve_trunk()`'s neighbours, so it pushed
      three of `test_round_tests.py`'s measured selection caps (D1's) up by one each. In
      `tests/test_machine.py`, which each selection already picks, the caps stand unchanged.
    - **R13's FEATURES entries are proved by an acceptance check.**"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    echo done
Exit: 0
Output:
    done

### Call 83

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 363
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bc2ngcbr4. Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/bc2ngcbr4.out

### Call 84

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/bc2ngcbr4.output; for i in $(seq 115); do grep -qE " in [0-9.]+s" "$f" 2>/dev/null && break; sleep 5; done; grep -E "^FAILED|^ERROR| in [0-9.]+s" "$f" | tail -10
Exit: 0
Output:
    (Bash completed with no output)

### Call 85

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-363-agent-command-slots/c4b41ccf-26a2-4ea0-b131-852d2f85c494/tasks/bc2ngcbr4.output; for i in $(seq 115); do grep -qE " in [0-9.]+s" "$f" 2>/dev/null && break; sleep 5; done; grep -E "^FAILED|^ERROR| in [0-9.]+s" "$f" | tail -10; tail -c 200 "$f"
Exit: 0
Output:
    5855 passed, 62 skipped in 694.75s (0:11:34)
    con.

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

    [exited with code 0]

### Call 86

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/conftest.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_gate_queue.py tests/conftest.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    5 files already formatted

### Call 87

Command:
    uv run --group dev pytest -q -n 1 tests/test_gate_queue.py tests/test_modules.py tests/test_windows.py tests/test_registry.py tests/test_feature_map.py tests/test_surface.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 71%]
    ........................................................................ [ 85%]
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    506 passed in 93.21s (0:01:33)

### Call 88

Command:
    grep -q '^- \*\*`command-hook`\*\*: ' docs/FEATURES.md && grep -q '^- \*\*`command-run`\*\*: ' docs/FEATURES.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 89

Command:
    git status --short && git rev-parse --abbrev-ref HEAD && git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M tests/conftest.py
     M tests/test_gate_queue.py
     M tests/test_machine.py
     M tests/test_modules.py
    ?? .sdlc/work/363-agent-command-slots/
    363-agent-command-slots
    d8a1a3f3 Close 360-measure-step-cores

