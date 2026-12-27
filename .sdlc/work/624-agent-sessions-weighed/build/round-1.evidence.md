# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8e82cc16-3714-497c-b534-a4916d14acb9
Task: build

### Call 1

Command:
    ls .sdlc/work/624-agent-sessions-weighed && cat .sdlc/work/624-agent-sessions-weighed/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
       the busy lock, `child_env()`, `watched_texts()` and the command audit.
    2. Write `evaluation.md` as a table, one row per part:
       - the part;
       - how the factory does it, by function;
       - the built-in that might do it, if any;
       - covers, partly or no, with the evidence;
       - what moving it would lose.

       Then the cost, behaviour and availability paragraphs, and the verdict with its reason. Take
       the cost from the agent runs' recorded figures. A background session's own cost is unmeasured
       unless its docs say otherwise.
    3. Add the overlap markers to `docs/FEATURES.md`'s `factory` entry, after the existing
       `tool:Workflow`, in the verdict's state.
    4. Add the short README paragraph.
    5. Put any part worth taking over later in `notes.md` as an unticked line with its proposed seed.
    6. Run `./check.sh`.
    ?? .sdlc/work/624-agent-sessions-weighed/
    b8a3eb4e File 2026-12-27-9, 2026-12-27-10
    f3bc440a Close 604-marshal-adds-ready-changes
    21b2abf2 The marshal adds ready changes with no signal to a train under way

### Call 2

Command:
    grep -n "tool:Workflow\|overlap\|cli:\|flag:" docs/FEATURES.md | head -40; grep -n "overlap\|cli:\|flag:\|MARKER\|marker" tests/test_feature_map.py | head -40; grep -n "overlap" scripts/retro.py | head -40
Exit: 0
Stages: 0 0
Output:
    111:    """431 R12: every `Overlaps:` clause in the map reads through `overlap_markers()`, the one
    112:    reader, with no problem; and the reader refuses an unknown kind or state, a malformed marker,
    115:    rows, problems = sdlc.retro.overlap_markers(text)
    125:        assert sdlc.retro.overlap_markers(line.format(bad))[1], bad
    127:    assert sdlc.retro.overlap_markers(late)[1]
    128:    good = line.format("`flag:--worktree` (wrap), `agent:Explore` (keep)")
    129:    assert sdlc.retro.overlap_markers(good) == (
    7423:def overlap_markers(text: str) -> tuple[list[tuple[str, str, str, str]], list[str]]:
    7424:    """Each overlap marker in `docs/FEATURES.md`'s text as (feature, kind, name, state), and a
    7464:def _overlaps(home: Path, newest: dict, probed: dict | None) -> tuple[list, list, list[str]]:
    7465:    """(overlaps, wraps, problems) in the plugin's own repo: each marker with its presence in the
    7472:        return [], [], ["docs/FEATURES.md couldn't be read for its overlap markers"]
    7473:    markers, problems = overlap_markers(text)
    7475:    overlaps, wraps = [], []
    7484:        overlaps.append(row)
    7488:    return overlaps, wraps, problems
    7495:    plugin's own repo, the overlap markers and wraps. Reads files alone, never runs `claude`."""
    7532:        overlaps, wraps, bad = _overlaps(home, newest, probed[1] if probed else None)
    7533:        figures.update(overlaps=overlaps, wraps=wraps)
    7536:        figures.update(overlaps={"state": "unmeasured", "why": OWN_ONLY_WHY},

### Call 3

Command:
    sed -n 10,20p docs/FEATURES.md; sed -n 7400,7500p scripts/retro.py; sed -n 105,140p tests/test_feature_map.py; ls .sdlc/reports/ | grep harness
Exit: 0
Output:
        line = "- **`x`**: y. Overlaps: {}. Specified: `README.md`. Depends on: nothing."
        for bad in ("`skill:x` (unevaluated)", "`command:x` (adopted)", "command:x (keep)",
                    "`command:x` (keep), `command:x` (wrap)"):  # fmt: skip
            assert sdlc.retro.overlap_markers(line.format(bad))[1], bad
        late = "- **`x`**: y. Specified: `README.md`. Overlaps: `command:x` (keep). Depends on: z."
        assert sdlc.retro.overlap_markers(late)[1]
        good = line.format("`flag:--worktree` (wrap), `agent:Explore` (keep)")
        assert sdlc.retro.overlap_markers(good) == (
            [("x", "flag", "--worktree", "wrap"), ("x", "agent", "Explore", "keep")],
            [],
        )


    def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
        """R13: every skill is on the map, every stage written `stage: <value>`, and its `WAIT:` nodes
        are exactly the skills whose `SKILL.md` has a WAIT heading."""
        text = _text(PROCESS)
        assert len(re.findall(r"^```mermaid\nflowchart ", text, re.M)) == 3, "three loops"
        assert [s for s in _skills() if s not in text] == []
    ls: .sdlc/reports/: No such file or directory

### Call 4

Command:
    grep -n "^MARKER_RE\|^MARKER_KINDS\|^MARKER_STATES\|^HARNESS_CLI_KINDS" -A4 scripts/retro.py; ls ../../../.sdlc/reports/ | grep harness; python3 -c "
    import json;d=json.load(open('../../../.sdlc/reports/harness-2026-12-27.json'));print(d.keys());print(json.dumps(d,indent=0)[:4000])"
Exit: 0
Output:
    "name": "sdlc",
    "marketplace": "sdlc",
    "version": "2.2.0",
    "enabled": true
    },
    {
    "name": "sdlc",
    "marketplace": "sdlc",
    "version": "2.0.0",
    "enabled": true
    },
    {
    "name": "sdlc",
    "marketplace": "sdlc",
    "version": "2.0.0",
    "enabled": true
    },
    {
    "name": "sdlc",
    "mar

### Call 5

Command:
    python3 -c "
    import json;d=json.load(open('../../../.sdlc/reports/harness-2026-12-27.json'));print(json.dumps(d['session'],indent=0));print(d['why'])"; claude --version
Exit: 0
Output:
    "team-onboarding",
    "ultrareview",
    "update-config",
    "usage",
    "usage-credits",
    "verify",
    "workflow-authoring",
    "workflow-launch-exec"
    ],
    "agents": [
    "Explore",
    "Plan",
    "claude",
    "general-purpose",
    "statusline-setup",
    "web-fetch"
    ]
    }
    {}
    2.1.352 (Claude Code)

### Call 6

Command:
    cd /tmp && claude --help 2>&1 | grep -n -i -E "bg|background|--name|agents|attach|logs|stop|respawn| rm |session-id|resume|output-format|fork" ; for c in agents attach logs stop respawn rm; do echo "=== $c"; timeout 20 claude $c --help 2>&1 | head -40; done
Exit: 0
Output:
      Open the background session in this terminal (← to return to agent view · ctrl+z to drop back to your shell). The session keeps running either way. Part of the session name works in place of the id. Put a name with spaces in quotes.
    === logs
    Usage: claude logs <id|name>

      Print the background session's recent terminal output. Part of the session name works in place of the id. Put a name with spaces in quotes.
    === stop
    Usage: claude stop <id>

      Stop a background session. Its conversation is kept; resume it later with `claude attach <id>`.
    === respawn
    Usage: claude respawn <id>|--all

      Restart a background session (or all of them) so it picks up the current Claude binary.
    === rm
    Usage: claude rm <id> [--discard-unpushed <commit>@<worktree-id>] [--force-remove-worktree <worktree-id>]

      If it's safe, remove a background session from the list and delete its worktree. Its conversation is kept: `claude --resume` lists it. Unlike `stop`, works on already-exited sessions.
      --discard-unpushed <commit>@<worktree-id>  also discard the worktree's unpushed commits (and any uncommitted changes) while it is still the same worktree at that commit — pass the value a previous 'claude rm <id>' reported
      --force-remove-worktree <worktree-id>      delete the worktree directory even though the WorktreeRemove hook or git couldn't remove it (its repository must list it as a worktree, or have dropped it in a removal that couldn't delete it; no
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/624-agent-sessions-weighed

### Call 7

Command:
    cd /tmp && claude --help 2>&1 | sed -n 30,50p; claude --help 2>&1 | sed -n 140,150p; claude --help 2>&1 | sed -n 236,252p; timeout 20 claude agents --help 2>&1 | sed -n 40,80p
Exit: 0
Stages: 0 0
Output:
      --system-prompt-snapshot <on|off>     Record the system prompt once per
                                            conversation and reuse it verbatim on
                                            every request and resume. on (the
                                            default, except under --bare outside
                                            cloud and background sessions): the
                                            prompt is rendered on the conversation's
                                            first request — a --system-prompt or
                                            --append-system-prompt included — sent,
                                            and recorded; every later request and
                                            resume sends the record as-is, even when
                                            a later launch passes different text,
                                            until the conversation is compacted.
                                            off: never record; the prompt is
                                            rendered fresh every request (for
                                            iterating on prompt text). (choices:
      --settings <file-or-json>             Settings file or JSON string to apply to
                                            the agent view and dispatched sessions
      --strict-mcp-config                   Only use MCP servers from --mcp-config
                                            in dispatched sessions
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/624-agent-sessions-weighed

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/624-agent-sessions-weighed/plugins/factory/scripts && ls; grep -n "^def \(cmd_agent\|_claude\|vouched\|child_env\|host_env\|watched_texts\|_audit\|.*audit.*\|.*busy.*\|.*head.*moved\|_head\|.*cost.*\|.*stream.*\|verdicts\|cmd_verdicts\|.*session.*\)(" *.py | head -60
Exit: 0
Stages: 0 0
Output:
    factory.py:5733:def vouched(root: Path, folder: Path, path: Path) -> bool:
    factory.py:5820:def session_marker() -> dict[str, str]:
    factory.py:5890:def watched_texts(folder: Path) -> dict[str, bytes | None]:
    factory.py:5901:def session_edits(
    factory.py:6275:def record_session_start(root: Path, folder: Path, row: dict) -> None:
    factory.py:6288:def session_start(root: Path, folder: Path, session: str) -> dict | None:
    factory.py:6849:def _busy(root: Path, ident: str) -> Iterator[None]:
    factory.py:7069:def child_env(cpus: int | None = None) -> dict[str, str]:
    factory.py:9489:def _stream(stdout: str) -> tuple[list[str], list[dict]]:
    factory.py:9527:def _claude(
    factory.py:10065:def command_audit(plan: dict, log: Path, done: object) -> str | None:
    factory.py:10639:def cost_rows(folder: Path) -> list[dict]:
    factory.py:10654:def record_cost(
    factory.py:10676:def run_cost(folder: Path) -> dict:
    factory.py:11490:def cmd_agent(
    factory.py:12045:def busy_live(root: Path, change: str) -> bool | None:
    parking.py:115:def busy_of(code: int | None, output: str, cfg: dict, root: Path | None = None) -> dict | None:
    parking.py:214:def busy_line(busy: dict) -> str:
    parking.py:219:def _gate_busy(root: Path, folder: Path, n: int, busy: dict, cfg: dict, land: bool) -> int:
    parking.py:248:def _agent_busy(

### Call 9

Command:
    sed -n 9489,9700p factory.py
Exit: 0
Output:
    COMMAND_LOG = "sdlc-factory-command-log-{}.txt"
    # Each per-command session's stage file (607 R4), beside its log with the same key: `command-run`
    # appends one line for each Bash call it captures, its stage exits or its key alone, copied from
    # the run's own scratch file beside it, `<this name>.<hex>` (611 R5), which `_claude()` reads once
    # the session ends, then removes with the log and any scratch file left.
    COMMAND_STAGES = "sdlc-factory-command-stages-{}.txt"
    # Each session's wrapper, the executable `CLAUDE_CODE_SHELL_PREFIX` names, removed with its log.
    COMMAND_PREFIX = "sdlc-factory-command-run-{}.sh"
    COMMAND_PREFIX_RE = re.compile(r"^sdlc-factory-command-run-[0-9a-f]+\.sh$")
    # Each per-command session's `PreToolUse` hook (374 R7), beside its prefix with the same key: it
    # runs `command-timeout`, so a call's own timeout is raised by its wait for a slot. Removed with
    # the prefix; a fallback session has none.
    COMMAND_TIMEOUT_HOOK = "sdlc-factory-command-timeout-{}.sh"
    COMMAND_TIMEOUT_HOOK_RE = re.compile(r"^sdlc-factory-command-timeout-[0-9a-f]+\.sh$")
    SHELL_PREFIX_ENV = "CLAUDE_CODE_SHELL_PREFIX"
    # The Bash tool's script as Claude Code hands it to the prefix: the agent's command `eval`'d, then
    # the shell's directory written for the next call. Only such a script is noted in the log, and it
    # takes a slot unless it is a slot-free read (`slot_free()`, 560). The ` < /dev/null` is left out
    # for a command with a heredoc or a `<` of its own (374 R5).
    BASH_TOOL_RE = re.compile(r"\beval .* (?:< /dev/null )?&& pwd -P >\| \S+\s*$", re.S)

### Call 10

Command:
    sed -n 11490,11760p factory.py
Exit: 0
Output:
                       "model_from": model_from}  # fmt: skip
                # A row the ledger can't take is left out: its resume then runs as one with no
                # row, on `model_for()`'s model and no effort (R5), never a stop.
                with suppress(OSError):
                    record_session_start(root, folder, row)
            # A reask's session is never the role's to resume (264 R5): its next step resumes the one
            # that did the work.
            if not resumed and task not in (REASK, "land-reask"):
                sessions.parent.mkdir(parents=True, exist_ok=True)
                with sessions.open("a", encoding="utf-8", newline="\n") as f:
                    f.write(session + "\n")
            # Once nothing is left to refuse it, the landing's step this session takes.
            if task in LAND_TASK_STEP:
                _record_land(root, folder, LAND_TASK_STEP[task])
            elif task in ("mend", REASK):
                step_before = _record_mend(folder, mend_round(state, role), role)
            argv = ["claude", "-p", prompt, "--agent", f"sdlc-factory:{agent_name(role)}"]
            argv += ["--model", model, *effort_args(effort), "--permission-mode", cfg["mode"]]
            argv += ["--output-format", "stream-json", "--verbose", how, session]
            # What the run is for, fixed now, from the task, its round and the rows before it (174).

### Call 11

Command:
    sed -n 11760,11960p factory.py
Exit: 0
Output:
    def autopilot_prompt(task: str, brief: str, seed: str | None, template: str) -> str:
        """The planner's (`wave`) or the intent-writer's (`intent`) prompt, naming its brief."""
        if task == "wave":
            return prompt_part("autopilot", "wave", brief=brief)
        return prompt_part("autopilot", "intent", brief=brief, seed=seed, template=template)


    def _intent_template(main: Path) -> str:
        """The intent template `sdlc.py new` scaffolds from: the host's override, else the plugin's."""
        host = main / ".sdlc" / "templates" / "intent.md"
        if host.is_file():
            return host.relative_to(main).as_posix()
        path, _ = sdlc_path()
        return (path.parents[1] / "templates" / "intent.md").as_posix() if path else "intent.md"


    @memo_call
    def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
        """Run autopilot's planner (`wave`) or its intent-writer (`intent --seed`) as a fresh session

### Call 12

Command:
    for f in vouched watched_texts session_edits child_env _busy record_cost command_audit busy_live; do n=$(grep -n "^def $f(" factory.py | cut -d: -f1); sed -n "${n},$((n+14))p" factory.py | awk '/"""/{c++} {print} c==2{exit}'; echo ---; done; grep -n "HEAD moved\|head_moved\|HEAD.*moves\|commit stops\|def .*head" factory.py run_records.py ../../../scripts/run_records.py 2>/dev/null | head
Exit: 0
Output:
        what `tagged` says it was for: its `purpose`, `task`, and `round` or `land` (`cmd_agent()`).
        Numbers and names only, never a prompt or a reply."""
    ---
    def command_audit(plan: dict, log: Path, done: object) -> str | None:
        """Whether every shell call of a per-command session that ran went through its wrapper (R11):
        the calls its stream shows ran (`ran_shell_calls()`) against the lines `command-run` wrote in
        its `log`, one for each call, a slot-free read's included (560 R7). Fewer
        lines writes `COMMAND_SLOTS_OFF`, naming the `claude` version and how many were missed, and
        returns the note saying so; never a problem. The log is removed either way; no stream (`done`
        None, or no event in it) is no audit."""
    ---
    def busy_live(root: Path, change: str) -> bool | None:
        """Whether another process holds a busy lock for `change` now (435 R1, R5): each tried
        read-only, never created or removed (`_ticket_alive()`); None outside git, where none can be
        tried."""
    ---
    factory.py:7479:def measured_overhead(rows: list, remote: str) -> float | None:
    factory.py:7491:def remote_overhead(code: int | None, changed: list, seconds: float, output: str) -> float | None:
    factory.py:12419:def _section(text: str, heading: str) -> str:
    factory.py:14796:def _spike_heading(text: str) -> int | None:

### Call 13

Command:
    cd <path-to-clone>/.claude/worktrees/624-agent-sessions-weighed/plugins/factory && grep -rn "HEAD" skills/build/*.md | head -8; grep -n "def .*commit.*\|moved_head\|head_at\|\"head\"" scripts/factory.py scripts/run_state.py | head -15; grep -n "_figures\b\|^def _figures" scripts/factory.py | head -3
Exit: 0
Stages: 0 0
Output:
    skills/build/SKILL.md:61:`HEAD` moves.
    skills/build/SKILL.md:136:`start`'s: it is the `--head` every `verdicts` is given, and a run stops when `HEAD` moves.
    scripts/factory.py:9113:        "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
    scripts/factory.py:10822:    head = prompt_part("common", "head", rel=rel, root=root) + " "
    scripts/factory.py:11258:    head = prompt_part("common", "head", rel=rel, root=root) + " "
    scripts/factory.py:12293:    out["from"] = out["head"] = _git(root, "rev-parse", "--short", "HEAD")
    scripts/factory.py:12297:        out["head"] = _git(root, "rev-parse", "--short", "HEAD")
    scripts/factory.py:12346:    out["head"] = _git(root, "rev-parse", "--short", "HEAD")
    scripts/factory.py:12471:def _commit_failed(root: Path, folder: Path) -> bool:
    scripts/factory.py:12707:def _before_commit(folder: Path) -> bool:
    scripts/factory.py:13742:    head = prompt_part("common", "head", rel=rel, root=main)
    scripts/factory.py:14398:    out: dict = {"seed": seed, "change": None, "worktree": None, "head": None, "issue": None,
    scripts/run_state.py:227:    out: dict = {"change": folder.name, "rounds": rounds, "decision": decision, "head": tip}
    9465:def _figures(results: list[dict]) -> dict | None:
    9531:    what went wrong, its figures (`_figures()`), a failed session's included, and the Bash calls
    9614:    figures = _figures(results)

### Call 14

Command:
    sed -n 55,62p skills/build/SKILL.md; sed -n 130,137p skills/build/SKILL.md; sed -n 215,235p scripts/run_state.py; sed -n 9465,9488p scripts/factory.py
Exit: 0
Output:
        Each result's `usage`, `duration_ms` and `num_turns` are its own turn's, so they are summed;
        `total_cost_usd` is the session's total so far, the last result's, which on a `--resume`
        includes the runs before it, so `run_cost()` takes a session's last one. A field no result
        holds as a number is None."""

        def num(value: object) -> int | float | None:
            return value if isinstance(value, int | float) and not isinstance(value, bool) else None

        def total(values: list) -> int | float | None:
            found = [v for v in map(num, values) if v is not None]
            return sum(found) if found else None

        usages = [r["usage"] if isinstance(r.get("usage"), dict) else {} for r in results]
        figures = {
            "cost_usd": num(results[-1].get("total_cost_usd")) if results else None,
            "duration_ms": total([r.get("duration_ms") for r in results]),
            "turns": total([r.get("num_turns") for r in results]),
            **{key: total([u.get(field) for u in usages]) for key, field in USAGE_FIELDS.items()},
        }
        return figures if any(v is not None for v in figures.values()) else None

### Call 15

Command:
    cd <path-to-clone> && ls .claude/worktrees/*/.sdlc/work/*/runs/costs.jsonl 2>/dev/null | wc -l; python3 - <<'EOF'
    import json,glob,statistics as s
    rows=[]
    for p in glob.glob('.claude/worktrees/*/.sdlc/work/*/runs/costs.jsonl'):
        for l in open(p):
            try: rows.append(json.loads(l))
            except: pass
    print(len(rows), rows[0].keys() if rows else None)
    by={}
    for r in rows:
        by.setdefault(r.get('role'),[]).append(r)
    tot=[r.get('cost_usd') for r in rows if isinstance(r.get('cost_usd'),(int,float))]
    print('runs with cost',len(tot))
    for k,v in sorted(by.items(),key=lambda x:str(x[0])):
        c=[r['cost_usd'] for r in v if isinstance(r.get('cost_usd'),(int,float))]
        d=[r['duration_ms']/60000 for r in v if isinstance(r.get('duration_ms'),(int,float))]
        print(k,len(v), round(s.median(c),2) if c else None, round(s.median(d),1) if d else None)
    EOF
Exit: 0
Output:
           2
    3 dict_keys(['session', 'role', 'model', 'effort', 'model_from', 'cost_usd', 'duration_ms', 'turns', 'in', 'out', 'cache_create', 'cache_read', 'started', 'ended', 'purpose', 'task', 'round'])
    runs with cost 3
    spec-writer 3 4.37 7.9
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/624-agent-sessions-weighed

### Call 16

Command:
    git log -1 --format=%B f3bc440a | grep -i "^Sdlc-" | head -30
Exit: 0
Stages: 0 0 0
Output:
    Sdlc-Role: reviewer-code runs=1 agent=0 in=10 cache_create=53527 cache_read=163642 out=3213 model=sonnet edits=0 shell_edits=0 bg=0 tool_errors=0 test_runs=0 broke=0
    Sdlc-Role: reviewer-docs runs=1 agent=0 in=10 cache_create=30621 cache_read=127036 out=1535 model=sonnet edits=0 shell_edits=0 bg=0 tool_errors=0 test_runs=0 broke=0
    Sdlc-Role: reviewer-security runs=1 agent=3 in=30 cache_create=78699 cache_read=857387 out=14093 model=opus edits=0 shell_edits=0 bg=0 tool_errors=1 test_runs=0 broke=0
    Sdlc-Role: reviewer-test runs=1 agent=1 in=12 cache_create=46776 cache_read=204694 out=2888 model=sonnet edits=0 shell_edits=0 bg=0 tool_errors=0 test_runs=0 broke=0
    Sdlc-Role: spec-writer runs=1 agent=7 in=92 cache_create=194249 cache_read=5362334 out=47869 model=opus edits=0 shell_edits=0 bg=0 tool_errors=0 test_runs=0 broke=0
    Sdlc-Calls: approver Glob=1 Grep=1 Read=6
    Sdlc-Calls: arbiter Bash:grep=1 Bash:sed=1
    Sdlc-Calls: builder Bash:awk=1 Bash:cat=4 Bash:echo=1 Bash:factory.py:accept=2 Bash:factory.py:check=2 Bash:git:diff=2 Bash:git:grep=5 Bash:git:stash=1 Bash:git:status=2 Bash:grep=41 Bash:ls=3 Bash:python3=3 Bash:sed=36 Bash:tail=1 Bash:uv=
    Sdlc-Calls: reviewer-behaviour Bash:cat=1 Bash:for=2 Bash:ls=2
    Sdlc-Calls: reviewer-code Bash:cat=1 Bash:for=1 Bash:git:diff=1 Bash:ls=1 Read=1
    Sdlc-Calls: reviewer-docs Bash:git:diff=1 Bash:git:status=1 Bash:grep=1 Bash:sed=1
    Sdlc-Calls: reviewer-security Bash:cat=1 Bash:echo=1 Bash:git:diff=2 Bash:grep=6 Bash:head=1 Bash:ls=1 Bash:sed=2 Read=1
    Sdlc-Calls: reviewer-test Bash:grep=1 Bash:head=3 Bash:tail=1 Bash:unknown=1
    Sdlc-Calls: spec-writer Glob=2 Grep=28 Read=38
    Sdlc-Tool: AskUserQuestion calls=4 errors=0 build=3 ship=1
    Sdlc-Tool: Bash:awk calls=1 errors=0 build=1
    Sdlc-Tool: Bash:cat calls=7 errors=1 build=6 ship=1
    Sdlc-Tool: Bash:echo calls=2 errors=0 build=2
    Sdlc-Tool: Bash:factory.py:accept calls=2 errors=0 build=2
    Sdlc-Tool: Bash:factory.py:check calls=2 errors=0 build=2

### Call 17

Command:
    python3 - <<'EOF'
    import subprocess,json,statistics as s,re
    log=subprocess.run(['git','log','--first-parent','--format=%H %s','-n','400'],capture_output=True,text=True).stdout.splitlines()
    rows=[];changes=0
    for l in log:
        h,subj=l.split(' ',1)
        m=re.match(r'Close (\d{3,}-\S+)$',subj)
        if not m: continue
        out=subprocess.run(['git','show',f'{h}^1:.sdlc/work/{m.group(1)}/runs/costs.jsonl'],capture_output=True,text=True)
        if out.returncode: continue
        changes+=1
        for x in out.stdout.splitlines():
            try: rows.append(json.loads(x))
            except: pass
        if changes>=60: break
    print('changes',changes,'runs',len(rows))
    c=[r['cost_usd'] for r in rows if isinstance(r.get('cost_usd'),(int,float))]
    d=[r['duration_ms']/60000 for r in rows if isinstance(r.get('duration_ms'),(int,float))]
    print('median cost',round(s.median(c),2),'median min',round(s.median(d),1),'total',round(sum(c),0))
    by={}
    for r in rows: by.setdefault(r.get('role'),[]).append(r)
    for k,v in sorted(by.items(),key=lambda x:-len(x[1])):
        cc=[r['cost_usd'] for r in v if isinstance(r.get('cost_usd'),(int,float))]
        dd=[r['duration_ms']/60000 for r in v if isinstance(r.get('duration_ms'),(int,float))]
        print(k,len(v),round(s.median(cc),2) if cc else None,round(s.median(dd),1) if dd else None)
    EOF
Exit: 0
Output:
    changes 60 runs 792
    median cost 0.18 median min 0.5 total 1303.0
    builder 143 4.63 13.8
    behaviour 133 0.16 0.6
    code 98 0.17 0.3
    docs 95 0.14 0.2
    test 80 0.17 0.4
    security 70 0.55 1.0
    approver 59 0.16 0.3
    spec-writer 31 3.08 6.9
    resolver 26 0.16 0.6
    ui 19 0.12 0.1
    ux 19 0.15 0.2
    arbiter 16 0.12 0.2
    marshal 3 0.2 0.2

### Call 18

Command:
    cd /tmp && timeout 30 claude agents --json --all 2>&1 | python3 -c "import json,sys;d=json.load(sys.stdin);print(len(d));print(sorted({k for x in d for k in x}))" 2>&1 | head; timeout 20 claude agents --help 2>&1 | sed -n 38,60p
Exit: 0
Stages: 0 0
Output:
    12
    ['cwd', 'id', 'kind', 'name', 'pid', 'sessionId', 'startedAt', 'state', 'status']
      --setting-sources <sources>           Comma-separated list of setting sources
                                            to load (user, project, local).
      --settings <file-or-json>             Settings file or JSON string to apply to
                                            the agent view and dispatched sessions
      --strict-mcp-config                   Only use MCP servers from --mcp-config
                                            in dispatched sessions
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/624-agent-sessions-weighed

### Call 19

Command:
    cd /tmp && timeout 30 claude agents --json --all 2>&1 | python3 -c "import json,sys;d=json.load(sys.stdin);print({(x.get('kind'),x.get('state'),x.get('status')) for x in d})"
Exit: 0
Stages: 0 0
Output:
    {('interactive', None, 'idle'), ('background', 'done', None), ('interactive', None, 'busy'), ('background', 'blocked', None)}
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/624-agent-sessions-weighed

### Call 20

Command:
    grep -rn "run_in_background\|background\|Monitor\|wake" plugins/factory/skills/build/SKILL.md | head -10; grep -n "factory.py agent\|### .*agent\|## " plugins/factory/README.md | head -50
Exit: 0
Stages: 0 0
Output:
    1047:## Decisions that are yours
    1196:after the last item of `## Requirements`, `R<k>. <your words> (added by D<n>)`, `<k>` the next
    1236:## The agents
    1260:`## <part>` sections are the pieces the script picks and joins, one line each, and what varies is a
    1270:never make a run's depth full. Neither has a shell: before each runs, `factory.py agent` starts
    1289:### Each agent's effort, and Fable on your word
    1307:recommends, naming why, when the approver wrote `## Reconsider the approach`, the rounds ran out,
    1321:## What it leaves in the change's folder
    1325:  build/round-<N>.md            the builder's reports, each ending with its ## Evidence
    1326:  build/round-<N>.evidence.md   what each builder session ran, from its own stream: a ## Run
    1473:                                and its ## Evidence; build/patch-<k>.evidence.md its record
    1542:                                appends to .sdlc/reports/notes/<id>.md under ## From a spike
    1551:`factory.py agent` keeps those figures in `runs/costs.jsonl`: numbers and names only, never a
    1574:## Configuration: `.sdlc/factory.toml`
    1716:## Autopilot
    1770:the code it points at, and returns groups, each a `## <the risk it lowers for the goal>` heading
    1853:### Why these defaults
    1887:## Mechanism
    2029:### What sdlc reads and writes of the factory's
    2100:## License

### Call 21

Command:
    sed -n 1236,1275p plugins/factory/README.md; sed -n 1887,1905p plugins/factory/README.md; grep -n "factory.py agent" plugins/factory/README.md | head -20
Exit: 0
Stages: 0 0
Output:
    `scripts/factory.py` does what isn't left to a model: which change a session is in and whether its
    stage allows the step, where `HEAD` was, what verdict each review holds, the arbiter's
    answers, the ledger, the depth the diff calls for, and which step the loop takes next (`build`,
    `gate`, `fix`, `review`, `arbitrate`, `rework`, `decide`, `upgrade`, `spec`, `approve`, `parked`,
    `precheck`, `handback`, `done` or `stop`, each a row of *The loop's states*); a busy host's park,
    waited out (`park --wait`) or cleared past its deadline (`park --clear`); a Tier 1 change upgraded
    to Tier 2 on your answer (`upgrade`, through `sdlc`'s own
    `upgrade`); the gate itself, the base branch's check run on each build and recorded attempt by
    attempt (`gate`), its `[commands] build` once at a landing train's tip (`gate --land --build`, into
    `build/land-<n>.build.md`), and an agent's full run of the check, one row in the records ledger,
    which `snapshot` may take as the round's attempt (`check`, `take_check()`),
    through one function (`_run_check()`), the only places it runs a host's command (but for
    `open-seed`, which runs `[commands] worktree_setup` once after build's yes, the question naming it,
    and never under autopilot, `_run_setup()`, and `shots`, which starts `[ui] serve` and runs
    `[ui] shoot` for a UI reviewer's screenshots, `shots()`, and `land-check`, which runs the base
    branch's `[land] probe` for each change from a fresh base tree, read-only and with no prompt,
    `landing.run_probe()`), each heavy step holding its weight of
    620:- **Per-command slots.** Agents hold per command by default: `factory.py agent` starts each
    1270:never make a run's depth full. Neither has a shell: before each runs, `factory.py agent` starts
    1551:`factory.py agent` keeps those figures in `runs/costs.jsonl`: numbers and names only, never a

### Call 22

Command:
    sed -n 1905,1935p plugins/factory/README.md
Exit: 0
Output:
    (`sweep`, read-only, from `runs/owed.md` and the busy locks, which the build skill reads after a
    context summary); the landing's batch, its
    signals and its question (`land-check`, whose `sdlc.py preflight` runs a host's `[cases] scope`, offline
    and free by the host's contract, inside `sdlc.py`, never `factory.py`), the train and its next step (`train`, with `--begin`, its
    `--eject`, `--stop` and `--patch`, the last opening a train's own patch round; `train --run`, the
    loop that takes each step, under the run lock, and `--cancel`; the marshal's rulings on it,
    `agent --task marshal`, the loop's step `marshal`), each change's landing (`land`,
    `land --patched`, `resolve --onto`, `land-verdicts`), a patch round (`patch`, `gate --patch`,
    `patch-verdicts`, and `agent`'s `patch`, `patch-fix`, `patch-review`, `patch-arbitrate` and
    `patch-mend`), each landing step recorded as it starts in `runs/land-step.md` for the board's
    landing track (`land-verdicts --record` adds a stop and why, a plain line over the tool's words),
    its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,
    each recording its step before the commit; the loop runs `accept` itself only as stacked and
    cleared, and the approver's judgement of changed checks, `agent --task land-checks`), and the same
    checks cleared before a change leaves its build (`precheck`, run only when every command is on the
    read-only list, else held, an attempt recorded either way and never a landing step, so the
    landing's question shows them passed, carries no risk signal for them, and runs them only again as
    stacked); for the eval and the
    review, which bugs escaped and through which diff
    (`escapes`), the slice of code to look at (`slice`), a report folder (`report-dir`) and the eval's

### Call 23

Command:
    git grep -n "tool:Workflow\|flag:--worktree" -- ':!docs/FEATURES.md' | head; grep -n "AGENT_TIMEOUT =" scripts/run_records.py; grep -n "^def agent_hold\|^def sweep\|^def cmd_sweep" plugins/factory/scripts/*.py
Exit: 0
Output:
    tests/test_feature_map.py:128:    good = line.format("`flag:--worktree` (wrap), `agent:Explore` (keep)")
    tests/test_retro.py:8791:- **`worktree`**: a checkout. Overlaps: `flag:--worktree` (wrap). Specified: `guide/process.md`. Depends on: nothing.
    tests/test_retro.py:8792:- **`factory`**: builds. Overlaps: `tool:Workflow` (keep). Specified: `README.md`. Depends on: nothing.
    tests/test_retro.py:8965:    assert rows["flag:--worktree"]["present"] is False
    tests/test_retro.py:9001:    assert h["wraps"] == [{"feature": "worktree", "built_in": "flag:--worktree", "present": True,
    224:AGENT_TIMEOUT = 3 * 3600
    plugins/factory/scripts/factory.py:10095:def agent_hold(
    plugins/factory/scripts/factory.py:12065:def cmd_sweep(root: Path, now: datetime | None = None) -> int:

### Call 24

Command:
    uv run --group dev pytest -q tests/test_feature_map.py -n 2 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ...............                                                          [100%]
    15 passed in 2.36s

### Call 25

Command:
    uv run --quiet --script scripts/sdlc.py accept 624 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "b8a3eb4ef3b872a7381578b13252f4d4114ab424",
      "problems": [],
      "warnings": [
        "checks.md: ## The factory entry marks each weighed built-in keep: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep -
        "checks.md: ## The evaluation ends with a keep verdict: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep -qF '…'"
      ]
    }

### Call 26

Command:
    grep -n '^line=\|^grep -qx' .sdlc/work/624-agent-sessions-weighed/checks.md
Exit: 0
Output:
    17:line=$(grep -F -- '- **`factory`**:' docs/FEATURES.md) && for m in 'cli:agents' 'cli:stop' 'flag:--bg' 'tool:SendMessage' 'tool:ListAgents' 'tool:TaskStop' 'tool:Monitor'; do printf '%s' "$line" | grep -qF "\`$m\` (keep)" || exit 1; done
    33:grep -qx '\*\*Keep\.\*\* `factory.py agent` keeps its own headless `claude -p` call. A background session covers' .sdlc/work/624-agent-sessions-weighed/evaluation.md

### Call 27

Command:
    uv run --quiet --script scripts/sdlc.py accept 624 2>&1 | grep -E '"name"|"passed"|"code"'
Exit: 0
Stages: 1 0
Output:
          "name": "The factory entry marks each weighed built-in keep",
          "passed": false,
          "name": "The factory README says why it keeps its own call",
          "passed": true,
          "name": "The evaluation ends with a keep verdict",
          "passed": true,
      "passed": false,

### Call 28

Command:
    uv run --quiet --script scripts/sdlc.py accept 624 2>&1 | grep -E '"passed"|warnings' ; uv run --quiet --script scripts/sdlc.py vet 2>&1 | grep -i 624 | head
Exit: 0
Stages: 0 1 0
Output:
          "passed": true,
          "passed": true,
          "passed": true,
      "passed": true,
      "warnings": []

### Call 29

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 624 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/624-agent-sessions-weighed/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    624-agent-sessions-weighed: the remote gate warns: the gate mirror's Actions budget runs out in about 0.0 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $183 would carry it there

### Call 30

Command:
    ls .sdlc/work/624-agent-sessions-weighed/ .sdlc/work/624-agent-sessions-weighed/runs; git status --short
Exit: 0
Output:
    .sdlc/work/624-agent-sessions-weighed/:
    checks.md
    evaluation.md
    intent.md
    notes.md
    runs

    .sdlc/work/624-agent-sessions-weighed/runs:
    builder.sessions
    machine-use.jsonl
    owed.md
    session-start.jsonl
     M docs/FEATURES.md
     M plugins/factory/README.md
    ?? .sdlc/work/624-agent-sessions-weighed/

## Run 2

Session: 8e82cc16-3714-497c-b534-a4916d14acb9
Task: mend
Replaced: ce4efa5cd980b2d9

### Call 1

Command:
    uv run --quiet --script scripts/sdlc.py accept 624
Exit: 0
Output:
        },
        {
          "name": "The evaluation ends with a keep verdict",
          "command": "tr -s '[:space:]' ' ' < .sdlc/work/624-agent-sessions-weighed/evaluation.md | grep -qF '## Verdict **Keep.** `factory.py agent` keeps its own headless `claude -p` call.'",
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
      "base": "b8a3eb4ef3b872a7381578b13252f4d4114ab424",
      "problems": [],
      "warnings": []
    }

### Call 2

Command:
    uv run --group dev pytest -q tests/test_feature_map.py -n 2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............                                                          [100%]
    15 passed in 1.66s

### Call 3

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 624 > /dev/null 2>&1; echo "exit $?"
Exit: 0
Output:
    exit 0

### Call 4

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 624
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/624-agent-sessions-weighed/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    624-agent-sessions-weighed: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $184 would carry it there

