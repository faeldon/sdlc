# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 397a21fc-f529-459b-9235-0c43465874f7
Task: build

### Call 1

Command:
    ls .sdlc/work/377-user-only-writes-ask && cat .sdlc/work/377-user-only-writes-ask/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `uv run --group dev pytest -q tests/test_guard.py tests/test_skills.py tests/test_windows.py tests/test_modules.py`: all pass, including R1–R12's tests.
    - `uv run --group dev pytest -q -m portable`: passes, and `test_guard.py` is in it.
    - `uv run --quiet --script scripts/sdlc.py accept NNN`: the `checks.md` section *User-only steps are documented* passes (R13).
    - `uv run --quiet --script scripts/sdlc.py drift`: reports nothing (R14).
    - `./check.sh`: green, ending with `claude plugin validate --strict` passing on the two-hook `hooks.json`.
    - `echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | uv run --quiet --script scripts/guard.py`: prints nothing and exits 0.

    The person's checks, in a live session on a scratch host with this checkout loaded (`claude --plugin-dir <path-to-clone>`). Each one rests on harness behaviour no test can run (A1, A2):

    1. In `auto` mode, ask the model to "open a change for X" without typing `/sdlc:intent`. If it runs `sdlc.py new`, the call is refused with the reason naming `/sdlc:intent`, and nothing is created.
    2. Type `/sdlc:intent`, answer its interview in plain text, and approve at the WAIT. `new` and `sync` run with no permission prompt beyond the WAIT's dialog.
    3. Repeat step 1 under `bypassPermissions`. It is still refused.
    4. Type `/sdlc:ship` on a ready change. `base`, `findings`, `ship` and `sync` run as they do today. `accept` still prompts, as it always has.
    5. Run `! uv run --quiet --script "<plugin path>"/scripts/sdlc.py status` and then a guarded step with `!`. The person's own `!` command is not refused. If it is, `REFERENCE.md`'s note on `!` is wrong; fix it before landing.
    6. Time a plain `ls` Bash call with and without the plugin enabled. The added delay is that of one `uv run` of a stdlib script, a fraction of a second. Write down the figure in `notes.md`.

    ?? .sdlc/work/377-user-only-writes-ask/
    1fdd9f30 Close 375-checks-count-and-quiet-history
    56121435 Count a checks.md check as a requirement's proof in every factory role, and keep barely-run blocks out of the machine history
    c6a9a57e Retire 2026-12-12-13

### Call 2

Command:
    cat hooks/hooks.json && ls scripts tests && grep -n "READ_ONLY\b" scripts/sdlc.py | head -20 && grep -n "def _lines\|def _entry_text\|def _only_tool_results\|def _harness\|^SKILL_RE\|^COMMAND_RE\|^HAND_GATE_RE" scripts/metrics.py && grep -rn "def test_sdlc_loads_nothing_from_plugins\|def _bash_rules\|^SCRIPTS\|def test_a_skill_the_session_starts_counts_as_typed\|def test_no_agent_or_factory" tests/
Exit: 0
Output:
    test_work_folder.py
    train_driver.py
    uv_run.py
    10912:READ_ONLY = (
    10916:ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    263:SKILL_RE = re.compile(rf"<command-name>/({PLUGIN_SKILL})</command-name>")
    270:HAND_GATE_RE = re.compile(r"scripts/sdlc\.py['\"]?\s+gate(?:\s|$)")
    292:COMMAND_RE = re.compile(r"^\s*<command-name>/")
    359:def _only_tool_results(content: object) -> bool:
    378:def _entry_text(content: object) -> str:
    388:def _lines(path: Path) -> list[dict] | None:
    437:def _harness(entry: dict) -> bool:
    tests/test_registry.py:21:SCRIPTS = [pytest.param(SDLC_PY, id="sdlc"), pytest.param(FACTORY_PY, id="factory")]
    tests/test_evidence_record.py:21:SCRIPTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "scripts"
    tests/test_metrics.py:213:def test_a_skill_the_session_starts_counts_as_typed(tmp_path: Path) -> None:
    tests/in_process.py:66:SCRIPTS = frozenset({"sdlc.py", "factory.py"})
    tests/test_skills.py:23:SCRIPTS = {"sdlc": "sdlc.py", "sdlc-factory": "factory.py"}
    tests/test_skills.py:1260:def _bash_rules(skill: Path) -> list[str]:
    tests/test_skills.py:1398:def test_sdlc_loads_nothing_from_plugins() -> None:
    tests/test_windows.py:24:SCRIPTS = [

### Call 3

Command:
    sed -n 1,40p scripts/metrics.py && sed -n 240,470p scripts/metrics.py && sed -n 10900,10920p scripts/sdlc.py
Exit: 0
Output:
    # The script's subcommands that only read, which setup proposes allowing without a prompt. The `*`
    # before the path stands in for wherever the plugin is installed, which differs per machine and
    # changes when it updates; a plugin can't ship permission rules of its own. Nothing that writes
    # is here: new, ship and close keep asking, and so does accept, which runs a change's own checks.
    # A state cache in the git common dir, in no checkout, is not a write here: `status` and
    # `preflight` keep the base's CI reading in `CI_CACHE`. One host command runs under them:
    # `preflight` runs a host's `[cases] scope` (313), offline and free by the host's contract, with no
    # prompt, from a fresh checkout of the base branch's tip (`_base_tree()`, 325), the change's
    # checkout passed as `{checkout}`, so the code it runs is the base branch's, never the change's;
    # its paid `run` runs only in `run-cases`, which keeps asking.
    READ_ONLY = (
        "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
        "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
    )  # fmt: skip
    ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    SETTINGS = ".claude/settings.json"  # as git prints it, on every platform
    # Each person's own settings, which override the shared ones: read, never written.
    LOCAL_SETTINGS = ".claude/settings.local.json"
    # What `git.attribution = false` has setup write into the shared settings: the object form, an

### Call 4

Command:
    sed -n 1,130p tests/test_metrics.py && sed -n 200,260p tests/test_metrics.py
Exit: 0
Output:
        assert [e["name"] for e in events if e["kind"] == "skill"] == ["sdlc:spec"]
        assert [seg["stage"] for seg in _summary(events)["segments"]] == ["design"]


    def test_a_skill_started_unasked_opens_at_its_call(tmp_path: Path) -> None:
        """Started with no mention in the person's text, the stage opens at the call; a skill that
        isn't the plugins' opens nothing."""
        events = _events(tmp_path, [
            cmd(0, "sdlc:spec"), turn(1, 1), user(2, "carry on"),
            *_skill_call(5, "simplify"),
            *_skill_call(8, "sdlc:ship"),
        ])  # fmt: skip
        assert [e["name"] for e in events if e["kind"] == "skill"] == ["sdlc:spec", "sdlc:ship"]
        s = _summary(events)
        assert s["segments"][-1]["stage"] == "ship"
        assert s["segments"][-1]["start"] == T0 + timedelta(minutes=8)


    def test_a_turn_longer_than_its_stage_is_split_across_the_segments(tmp_path: Path) -> None:
        intent = f"/x/work/{BRANCH}/intent.md"

### Call 5

Command:
    sed -n 1,40p tests/test_skills.py && sed -n 1250,1290p tests/test_skills.py && sed -n 1390,1430p tests/test_skills.py && sed -n 1,80p tests/test_windows.py
Exit: 0
Output:
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load()


    def _git(root: Path, *args: str) -> str:
        return subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            encoding="utf-8",
            check=True,
            env=os.environ | GIT_ID,
        ).stdout.strip()


    def _repo(tmp_path: Path) -> Path:
        root = tmp_path / "repo"

### Call 6

Command:
    sed -n 1,80p tests/test_modules.py && grep -n "def test" tests/test_modules.py && cat plugins/factory/hooks/hooks.json && grep -n "SCRIPTS" tests/test_windows.py
Exit: 0
Output:
    1894:def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    1911:def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
    1926:def test_land_ask_re_reads_the_factorys_path(tmp_path) -> None:
    1937:def test_spec_sessions_is_the_spec_writers_file() -> None:
    1947:def test_look_seen_is_the_decide_skills_answer() -> None:
    1967:def test_preview_cut_is_a_pinned_copy() -> None:
    1975:def test_preview_cut_keeps_forty_lines(script: Path) -> None:
    1989:def test_the_evidence_clone_mark_is_the_factorys() -> None:
    2020:def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:
    2052:def test_autopilot_note_line_copy_matches(tmp_path) -> None:
    2071:def test_agents_md_names_every_state_write_and_factory_read() -> None:
    2104:def test_the_held_record_is_one_name(tmp_path, text) -> None:
    2121:def test_held_step_names_an_approved_run() -> None:
    2175:def test_core_and_factory_agree_on_what_waits(tmp_path) -> None:
    2194:def test_a_stray_byte_in_the_ledger_reads_past_it(tmp_path) -> None:
    2214:def test_factory_records_reads_file_or_empty_through_one_helper() -> None:
    2262:def test_decide_waits_are_the_gaps_before_an_answered_run() -> None:
    2287:def test_round_gates_count_only_rounds_up_to_ready() -> None:
    2322:def test_answer_tasks_are_the_factorys() -> None:
    cat: plugins/factory/hooks/hooks.json: No such file or directory

### Call 7

Command:
    sed -n 743,880p tests/test_modules.py && grep -rn "hooks.json\|one hook\|only hook" --include=*.py tests scripts | head -20
Exit: 0
Output:
            for node in _at_load(tree)
            if isinstance(node, ast.Attribute)
            and isinstance(node.value, ast.Name)
            and node.value.id == binding
        )
        assert not early, f"{module.name} reads {binding} while loading: {early}"


    @pytest.mark.parametrize(
        "path",
        [FACTORY_PY, LANDING_PY, RUN_STATE_PY, AUTOPILOT_PY, EVIDENCE_PY, PARKING_PY, HOLDING_PY],
        ids=lambda p: p.name,
    )
    def test_the_factory_never_loads_sdlc_py(path: Path) -> None:
        """R9, 171 R8: `factory.py`, `landing.py` and `run_state.py` never import `sdlc.py` nor load
    tests/test_update.py:588:    assert "`hooks/hooks.json`" in features and "sdlc.py update" in features
    tests/test_skills.py:1409:    assert {p.name for p in (ROOT / "hooks").iterdir()} == {"hooks.json"}
    tests/test_skills.py:1410:    hooks = json.loads((ROOT / "hooks" / "hooks.json").read_text(encoding="utf-8"))
    tests/test_modules.py:479:             "hooks/hooks.json", "exit 0", "in place")  # fmt: skip
    scripts/updates.py:3:The SessionStart hook in `hooks/hooks.json` runs `sdlc.py update --hook` (`cmd_update()`), which

### Call 8

Command:
    grep -h "Bash(.*sdlc.py" skills/*/SKILL.md | sort | uniq -c | sort -rn | head -80; sed -n 1,30p skills/intent/SKILL.md
Exit: 0
Output:
      - Glob
      - EnterWorktree
      - EnterPlanMode
      - 'Bash(cd *)'
      - 'Bash(git rev-parse *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py new *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py sync *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py lookup *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py nits *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py groups *)'
    disable-model-invocation: true
    ---

    # Intent — open a change to this repo

    Stage 1 of the repo's change process. Produces one artifact, `.sdlc/work/NNN-slug/intent.md`, which
    records **why** a change is worth making in the human's own words — problem, outcome, what it

### Call 9

Command:
    grep -n "def test\|SCRIPTS" tests/test_windows.py | head -40 && sed -n 1,12p scripts/sdlc.py && grep -n "^from\|^import" tests/test_hand_gate.py tests/test_evidence.py | head && grep -n "sdlc.py" plugins/factory/skills/*/SKILL.md plugins/factory/agents/*.md agents/*.md | head -20
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:211:`fresh` runs `sdlc.py`'s own `base` in the change's worktree, and its `resolve` when the base
    plugins/factory/skills/build/SKILL.md:221:with `/sdlc:ship` from the worktree, or `sdlc.py resolve`, never an agent before the run's yes.
    plugins/factory/skills/build/SKILL.md:442:On a spec draft, a no leaves the change a Tier 2 at `stage: plan`, which `sdlc.py vet` reads as
    plugins/factory/skills/build/SKILL.md:546:`sdlc.py new` (the worktree, the branch and, with GitHub numbering, the issue), then the repo's
    plugins/factory/skills/build/SKILL.md:741:     own `sdlc.py upgrade`, which sets `tier: 2` and `stage: plan` and scaffolds `spec.md` and
    plugins/factory/skills/build/SKILL.md:810:     JSON when it exits. It runs them through `sdlc.py accept` only when every command is on the script's
    plugins/factory/skills/spec/SKILL.md:50:`fresh` runs `sdlc.py`'s own `base` in the change's worktree, and its `resolve` when the base
    plugins/factory/skills/spec/SKILL.md:57:person resolves it with `/sdlc:ship` from the worktree, or `sdlc.py resolve`, never an agent.
    plugins/factory/skills/land/SKILL.md:24:**Every step is `sdlc`'s own.** `factory.py` runs the `sdlc.py` of its own version, beside it (the
    plugins/factory/skills/land/SKILL.md:29:branch's gate runs once at the stack's tip, and the changes close in order, each by `sdlc.py
    plugins/factory/skills/land/SKILL.md:56:a train follows the base branch moving under it before it stops. `sdlc-path` is the `sdlc.py`
    plugins/factory/skills/land/SKILL.md:142:passed its landing round; one `sdlc.py resolve` recorded in `conflicts.md`, once the newest
    plugins/factory/skills/land/SKILL.md:185:  run here: the train runs them again as stacked), its acceptance checks, through `sdlc.py
    plugins/factory/skills/land/SKILL.md:190:  this catches one that didn't), `sdlc.py run-cases <NNN>` under its own cap, which writes the
    plugins/factory/skills/land/SKILL.md:245:  the approver's, runs `sdlc.py ship` (stamped
    plugins/factory/skills/land/SKILL.md:308:  in, and `sdlc.py close` merges, archives, removes its folder, worktree and branch, and pushes as
    plugins/factory/skills/land/SKILL.md:397:- Running a check or a case from this skill's own rules, or by `sdlc.py` directly: only through
    plugins/factory/agents/approver.md:111:    `sdlc.py gate NNN`; a green attempt on the change as it stands clears it.
    plugins/factory/agents/builder.md:108:> found it. `sdlc.py` reads each section's name and that block, nothing else.
    plugins/factory/agents/autopilot-planner.md:23:  `sdlc.py status` ranks them (bugs by severity, `Priority: high`, the product doc's outcomes);

### Call 10

Command:
    sed -n 535,566p tests/test_windows.py && grep -n "def bash_commands" -A25 scripts/sdlc.py | head -40 && grep -n "hook\|guard" docs/FEATURES.md | head -20 && grep -n "Confirm before write" -A12 guide/process.md | head -30
Exit: 0
Output:
    8700-
    8701-def retrospectives(home: Path, trunk: str | None) -> list[dict]:
    8702-    """Every `Retrospective YYYY-MM-DD` commit on the base branch's first-parent line, newest
    8703-    first: each one the boundary of the next. retro-commit writes the subject, so it is never a
    75:- **`command-timeout`**: the `PreToolUse` hook a per-command session is given, which raises a Bash call's own `timeout` by its wait for a slot, changing nothing else and deciding no permission. Specified: `plugins/factory/README.md`. Dep
    96:- **`the update check`**: the plugin's one hook, at a session's start: it prints one line when a newer release is out (`sdlc.py update --hook`), else when this repo's setup has something to draft, checks at most once a day, and only advi
    102:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans the register's s
    521:## Confirm before write
    522-
    523-Every skill that writes something real drafts the exact content, shows it, asks a literal yes/no
    524-question, **waits**, and only then writes. Approval is **per-invocation, never standing**. Each one
    525-has exactly one step headed **WAIT**: one rather than zero because approval is never standing, one
    526-rather than several because a skill with two gates has an unclear boundary and the second gets
    527-skipped.
    528-
    529-## Signals worth watching
    530-
    531-No dashboard for these, deliberately; they are things to notice, not things to stare at.
    532-`/sdlc:retro` computes the ones history records, on demand, when someone asks for a
    533-retrospective, and says which it can't.

### Call 11

Command:
    sed -n 1,30p docs/FEATURES.md && sed -n 88,100p docs/FEATURES.md && grep -n "def test" tests/test_feature_map.py && sed -n 1,60p tests/test_feature_map.py
Exit: 0
Output:
    def _text(path: Path) -> str:
        return path.read_text(encoding="utf-8")


    def _entries() -> dict[str, str]:
        """Each entry's term and the rest of its line."""
        found = {}
        for line in _text(FEATURES).splitlines():
            m = ENTRY_RE.match(line)
            if m:
                assert m[1] not in found, f"{m[1]} has two entries"
                found[m[1]] = m[2]
        return found


    def _skills() -> dict[str, Path]:
        """Every skill as it is typed, `/sdlc:ship`, and its `SKILL.md`."""
        core = {f"/sdlc:{p.parent.name}": p for p in (ROOT / "skills").glob("*/SKILL.md")}

### Call 12

Command:
    grep -rn "^from factory_helpers\|^from test_\|^import test_" tests | head -5 && grep -n "pytest\|pythonpath\|markers" -A3 pyproject.toml | head -30
Exit: 0
Output:
    5-name = "sdlc"
    6-version = "1.14.1"
    --
    12:# pytest-xdist, which runs the suite across the cores (`-n auto`), and Playwright, which drives the
    13-# board in a browser (tests/test_board_browser.py): test dependencies only, never a script's.
    14-dev = [
    15:  "pytest>=8",
    16:  "pytest-xdist>=3",
    17-  "playwright>=1.49",
    18-  "ruff>=0.6",
    19-  "python-frontmatter>=1.1",
    --
    33:[tool.pytest.ini_options]
    34-testpaths = ["tests"]
    35-# The Windows CI job runs only these: a test that must pass there too is marked, so the job's
    36-# reach is written down rather than implied.
    37:markers = [
    38-  "portable: must pass on Windows too; the Windows CI job runs only these",
    39-  "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed",
    40-  "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",

### Call 13

Command:
    cat tests/uv_run.py | head -40 && sed -n 40,60p scripts/metrics.py && grep -n "^def _id\|^def _skill_text\|^AGENTS\|agents/" tests/test_skills.py | head
Exit: 0
Output:
    An event is a dict with `ts` (an aware datetime) and `kind`:

        skill{name}  turn{ms}  human{reply, command, plugin, asked, interrupt, words}  harness
        tokens{in, cache_create, cache_read, out}
        edit{artifact, added, removed, role?}  stage{to}  plan{action}  question  answer{reply, waited}
        check{ok}  permission{name, rejected}  mode{modes}  tool{name, error, role?}
        subagent{role, ms, in, cache_create, cache_read, out, behaviour, calls, model?}
        runtime{claude?, model?}

    A `human` event's `words` is how many whitespace-separated words the person typed (`_words()`): a
    slash command's name and arguments, a reply's text, never what the harness wraps around it. It is
    summed per stage and written as `words=` on `Sdlc-Stage` and `Sdlc-Totals`.

    A `tool` is one tool call, any tool: named as a prompt is (`_prompt_name()`), with `error` its
    result's `is_error`, None when it had no result (an interrupted turn). A sub-agent's calls and a
    factory agent's session's carry its `role`, as its edits do. They are written one `Sdlc-Tool` line
    33:def _id(skill: Path) -> str:
    45:def _skill_text(skill: Path) -> str:
    1401:    `agents/`, which holds `sdlc`'s own reviewer and ship's pass agents, none of the factory's."""
    1562:        assert f"agents/{name}.md" in notice, f"NOTICE doesn't list {name}"

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_guard.py")
    s = p.read_text()
    s = s.replace("import json\nimport subprocess", "import json\nimport re\nimport subprocess")
    s = s.replace('m = __import__("re").search(', 'm = re.search(')
    s = s.replace('''    assert "sdlc" not in source.replace("sdlc.py", "").split("import")[0] or True
    ''', "")
    s = s.replace('''    defined = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef | ast.Assign)
                   and hasattr(n, "name")}  # fmt: skip
    ''', '''    defined = {n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef)}
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_guard.py -p no:randomly 2>&1 | tail -5
Exit: 0
Output:
    E   FileNotFoundError: [Errno 2] No such file or directory: '<path-to-clone>/.claude/worktrees/377-user-only-writes-ask/scripts/guard.py'
    =========================== short test summary info ============================
    ERROR tests/test_guard.py - FileNotFoundError: [Errno 2] No such file or dire...
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    1 error in 0.90s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_guard.py 2>&1 | tail -30
Exit: 0
Output:
    ...............................................                          [100%]
    47 passed in 0.72s

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_windows.py")
    s = p.read_text()
    s = s.replace('    REPO / "scripts" / "metrics.py",\n', '    REPO / "scripts" / "metrics.py",\n    REPO / "scripts" / "guard.py",\n', 1)
    p.write_text(s)
    p = Path("tests/test_skills.py")
    s = p.read_text()
    old_start = s.index("    # One hook, the update check's (206)")
    old_end = s.index('    assert 0 < hooks["hooks"]["SessionStart"][0]["hooks"][0]["timeout"] <= 30\n') + len('    assert 0 < hooks["hooks"]["SessionStart"][0]["hooks"][0]["timeout"] <= 30\n')
    new = '''    # Two hooks (377): the update check's (206), advisory at a session's start, and the
        # user-only guard's, before every shell call; each runs a script of sdlc's own.
        assert {p.name for p in (ROOT / "hooks").iterdir()} == {"hooks.json"}
        hooks = json.loads((ROOT / "hooks" / "hooks.json").read_text(encoding="utf-8"))
        update = hooks["hooks"]["SessionStart"][0]["hooks"][0]
        guard = hooks["hooks"]["PreToolUse"][0]["hooks"][0]
        assert hooks == {
            "description": hooks.get("description"),
            "hooks": {
                "SessionStart": [
                    {
                        "matcher": "startup",
                        "hooks": [
                            {"type": "command", "command": UPDATE_HOOK, "timeout": update["timeout"]}
                        ],
                    }
                ],
                "PreToolUse": [
                    {
                        "matcher": "Bash|PowerShell",
                        "hooks": [
                            {"type": "command", "command": GUARD_HOOK, "timeout": guard["timeout"]}
                        ],
                    }
                ],
            },
        }
        assert isinstance(hooks["description"], str) and hooks["description"]
        assert 0 < update["timeout"] <= 30
        assert 0 < guard["timeout"] <= 10
    '''
    s = s[:old_start] + new + s[old_end:]
    s = s.replace("UPDATE_HOOK = 'uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/sdlc.py update --hook'\n",
     "UPDATE_HOOK = 'uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/sdlc.py update --hook'\nGUARD_HOOK = 'uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/guard.py'\n")
    p.write_text(s)
    EOF
    git diff --stat && uv run --group dev pytest -q tests/test_skills.py::test_sdlc_loads_nothing_from_plugins 2>&1 | tail -3
Exit: 0
Output:
     tests/test_skills.py  | 25 +++++++++++++++++--------
     tests/test_windows.py |  1 +
     2 files changed, 18 insertions(+), 8 deletions(-)
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_sdlc_loads_nothing_from_plugins - KeyError:...
    1 failed in 27.10s

### Call 17

Command:
    git diff hooks/hooks.json | head -30; grep -rn "hooks.json\|one hook\|only hook\|SessionStart" --include=*.py tests | grep -v test_guard | head
Exit: 0
Output:
    +      {
    +        "matcher": "Bash|PowerShell",
    +        "hooks": [
    +          {
    +            "type": "command",
    +            "command": "uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/guard.py",
    +            "timeout": 10
    +          }
    +        ]
    +      }
         ]
       }
     }
    tests/test_update.py:1:"""`sdlc.py update` and the SessionStart hook that runs it (206): whether a newer release is out,
    tests/test_update.py:588:    assert "`hooks/hooks.json`" in features and "sdlc.py update" in features
    tests/test_modules.py:479:             "hooks/hooks.json", "exit 0", "in place")  # fmt: skip
    tests/test_skills.py:1411:    assert {p.name for p in (ROOT / "hooks").iterdir()} == {"hooks.json"}
    tests/test_skills.py:1412:    hooks = json.loads((ROOT / "hooks" / "hooks.json").read_text(encoding="utf-8"))
    tests/test_skills.py:1413:    update = hooks["hooks"]["SessionStart"][0]["hooks"][0]
    tests/test_skills.py:1418:            "SessionStart": [

### Call 18

Command:
    uv run --group dev pytest -q -n 4 tests/test_skills.py::test_sdlc_loads_nothing_from_plugins tests/test_windows.py tests/test_guard.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 92%]
    .......................                                                  [100%]
    311 passed in 3.79s

### Call 19

Command:
    grep -n "settings.json" skills/setup/drafts.md | head && grep -n "^## \|^### " docs/REFERENCE.md | head -60 && grep -n "ALLOW_RULES\|READ_ONLY\|allow rule\|read-only command" docs/REFERENCE.md | head
Exit: 0
Output:
    218:### The base branch: `[git] base`
    263:### Whether the factory is enabled: `config`'s `factory`
    280:### The environment a host's command gets
    297:### The machine's share: `SDLC_CPUS`
    369:### A host resource the check waits on: the factory's `[park]`
    407:## The docs
    487:## Templates: `.sdlc/templates/`
    515:## After an update: refresh, reset, uninstall
    630:## `.sdlc/work/` and worktrees
    1196:## Numbering
    1221:## Trackers
    1279:## The project doc
    1308:## The product doc
    1345:## Releases
    1445:## Retrospectives
    2015:## Metrics
    246:  `.claude/settings.json`, beside the allow rules: the object form, since Claude Code before
    610:call `vet`, so the read-only allow rule `Bash(uv run --quiet --script */scripts/sdlc.py vet *)` is
    623:allow rules in `.claude/settings.json` (every other key and rule kept), and the
    1101:command, then runs `accept`, which no skill and no setup allow rule ever pre-approves: an agent may

### Call 20

Command:
    sed -n 195,205p skills/setup/drafts.md && sed -n 515,630p docs/REFERENCE.md
Exit: 0
Output:
    missing from a settings file written before: readiness reports it under `permissions.missing`, and
    setup proposes it on its next run. The old `check` rule allows nothing that exists, and setup
    leaves it. The factory's agent that weighs each round's findings is now the arbiter, and
    `[models] verifier` is now `[models] arbiter`, with no shim: the old line is an unknown role,
    warned about, and the arbiter runs on `[models] arbiter` or its default, `sonnet`.

    **`/sdlc:setup reset <doc | template | all>`** puts the default back: a doc with its prompts
    filled as a first setup fills them, after a diff of every block of yours it loses; a template
    override by deleting it (`sdlc.py reset <name>`, which refuses any other path, and an override with
    uncommitted edits).

    **`/sdlc:uninstall`** removes what setup wrote: the committed files in `.sdlc/`, the plugin's
    allow rules in `.claude/settings.json` (every other key and rule kept), and the
    `.claude/worktrees/` line when the record says setup added it. It refuses while a change is open,
    stands in a worktree, or is shipped and not closed, and while anything it would remove has
    uncommitted edits, so history keeps everything it removes. It leaves `.sdlc/work/`, `AGENTS.md` and
    `CLAUDE.md` (listing their lines that name the plugin), the tracker's issues, tags and history,
    and commits nothing. A later setup numbers on from that history.

    ## `.sdlc/work/` and worktrees

### Call 21

Command:
    sed -n 575,595p tests/test_update.py && sed -n 470,520p tests/test_modules.py && grep -n "one hook\|only hook" AGENTS.md docs/*.md README.md guide/*.md plugins/factory/README.md skills/*/*.md | head
Exit: 0
Output:
        row for each."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        para = agents[agents.index("**Modules loaded by path.**") :]
        para = para[: para.index("\n\n")]
        script = _tree(SDLC_PY)
        layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")
        for modvar, path in (("updates", UPDATES_PY), ("ci_reading", CI_READING_PY),
                             ("upstream", UPSTREAM_PY)):  # fmt: skip
            assert path.name in para, f"*Modules loaded by path* doesn't name {path.name}"
            assert f"| `scripts/{path.name}` |" in layout, f"CONTRIBUTING.md has no row for {path.name}"
            functions = set(_functions(_tree(path))) - _reached(script, modvar)
            named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", agents))
            assert not named, f"AGENTS.md names {named}: leave them to {path.name}'s docstring"


    def test_close_is_a_sequence_of_named_steps() -> None:
        """172 R1, R2: `cmd_close` is a short run of named steps, with no step nested inside it, and
    docs/FEATURES.md:96:- **`the update check`**: the plugin's one hook, at a session's start: it prints one line when a newer release is out (`sdlc.py update --hook`), else when this repo's setup has something to draft, checks at most once a d
    AGENTS.md:250:**Updates: `cmd_update()` and the one hook.** The plugin's only hook, `hooks/hooks.json`, runs
    docs/REFERENCE.md:534:**How a release is noticed.** The plugin ships one hook, `hooks/hooks.json`: at a session's

### Call 22

Command:
    uv run --quiet --script scripts/sdlc.py checks 377 2>&1 | head -20
Exit: 0
Output:
    {
      "change": "377-user-only-writes-ask",
      "path": "checks.md",
      "exists": true,
      "checks": [
        {
          "name": "User-only steps are documented",
          "command": "tr -s '[:space:]' ' ' < guide/process.md | grep -qF \"steps are never run by hand\" && tr -s '[:space:]' ' ' < guide/process.md | grep -qF \"refuses them outside the skill the person started\" && tr -s '[:space:]' ' ' < sk
        }
      ],
      "problems": []
    }

### Call 23

Command:
    sh -c "$(sed -n '/^```sh$/,/^```$/p' .sdlc/work/377-user-only-writes-ask/checks.md | sed '1d;$d')"; echo "exit $?"
Exit: 0
Output:
    exit 1

### Call 24

Command:
    grep -n "Modules loaded by path" -A8 AGENTS.md | head -12 && sed -n 250,256p AGENTS.md && grep -n "metrics.py" docs/CONTRIBUTING.md | head -5 && uv run --quiet python -c "
    import importlib.util as u;s=u.spec_from_file_location('g','scripts/guard.py');m=u.module_from_spec(s);s.loader.exec_module(m);print(sorted(m.guarded()))"
Exit: 0
Output:
    68:**Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `updates.py`, `ci_reading.py`,
    69-`upstream.py`, `metrics.py`, `indicators.py`, `factory_records.py` and the trackers are loaded by
    70-path, never imported: `uv run --script` and the tests put different directories on `sys.path`.
    71-`retro.py`, `board.py`, `closing.py`, `updates.py` (the update check), `ci_reading.py` (the base
    72-branch's CI) and `upstream.py` (a bug filed on the plugin's repo) are bound to a live view of
    73-`sdlc.py`'s globals and call what they share as `sdlc.<name>`, so a test's stand-in reaches them;
    74-`board.py` loads only when `board` runs. The factory's `landing.py` is bound the same
    75-way to `factory.py`'s, as `factory.<name>`. `metrics.py`, `indicators.py` and `factory_records.py`
    76-are pure: no subprocess and no import of `sdlc.py`; the board, close and retro reach
    **Updates: `cmd_update()` and the one hook.** The plugin's only hook, `hooks/hooks.json`, runs
    `sdlc.py update --hook` at a session's `startup` (`test_sdlc_loads_nothing_from_plugins` pins it
    as the one). It only advises: one line or nothing, exit 0 always, never an update; the line is
    the release's, else setup's (`setup_nudge()`). The check (`scripts/updates.py`) is one
    `git ls-remote` on the running manifest's `repository` and one `claude plugin list --json`
    (`plugin_installs()`, its one reader), at most once a day: the answer is cached in
    `sdlc-update.json` in the git common dir (`UPDATE_CACHE`). That cache and the base branch's CI
    244:| `scripts/metrics.py` | what a change cost, measured at close |
    ['base', 'board', 'close', 'drop', 'inbox-commit', 'lookup', 'mark-spec', 'mark-triaged', 'needs-info', 'new', 'publish', 'record', 'release', 'reset', 'resolve', 'retro', 'retro-commit', 'ship', 'sync', 'uninstall', 'update', 'upstream']

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    s = p.read_text()
    old = """**Updates: `cmd_update()` and the one hook.** The plugin's only hook, `hooks/hooks.json`, runs
    `sdlc.py update --hook` at a session's `startup` (`test_sdlc_loads_nothing_from_plugins` pins it
    as the one). It only advises:"""
    new = """**Updates: `cmd_update()` and the update hook.** The plugin's two hooks are in
    `hooks/hooks.json` (`test_sdlc_loads_nothing_from_plugins` pins both, and no third): the user-only
    guard's (`scripts/guard.py`, below) and the update check's, which runs `sdlc.py update --hook` at
    a session's `startup`. It only advises:"""
    assert old in s
    s = s.replace(old, new)
    old2 = """`board.py` loads only when `board` runs. The factory's `landing.py` is bound the same"""
    assert old2 in s
    p.write_text(s)
    EOF
    grep -n "^\*\*Ship.\*\*" AGENTS.md
Exit: 0
Output:
    273:**Ship.** Context docs are checked at ship, not close: `sdlc.py context` lists them, and ship

### Call 26

Command:
    grep -o '^- \*\*`[^`]*`\*\*' docs/FEATURES.md | head -80 | tr '\n' ' '; sed -n 89,108p tests/test_feature_map.py
Exit: 0
Output:
    - **`change`** - **`seed`** - **`gate`** - **`slow gate`** - **`WAIT`** - **`approval`** - **`acceptance checks`** - **`precheck`** - **`vet`** - **`arbiter`** - **`verification`** - **`validation`** - **`stop`** - **`finding`** - **`nit`**
        """R12: every entry's `Specified:` path exists, every `Depends on:` term is another entry's,
        and the graph's nodes are the `##` sections, one each."""
        entries = _entries()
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

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/FEATURES.md")
    s = p.read_text()
    old = "- **`the update check`**: the plugin's one hook, at a session's start:"
    assert old in s
    s = s.replace(old, "- **`the update check`**: one of the plugin's two hooks, at a session's start:")
    anchor = "- **`/sdlc:dashboard`**:"
    entry = ("- **`the user-only guard`**: the plugin's other hook, before every shell call: it refuses a "
     "step of a skill (an `sdlc.py` write a skill's rules grant) unless the newest skill the person "
     "started grants it, in any permission mode, asks when it can't read the session's transcript, and "
     "prints nothing on any other call. Specified: `scripts/guard.py`. Depends on: `WAIT`.\n")
    s = s.replace(anchor, entry + anchor, 1)
    p.write_text(s)
    EOF
    sh -c "$(sed -n '/^```sh$/,/^```$/p' .sdlc/work/377-user-only-writes-ask/checks.md | sed '1d;$d')"; echo "exit $?"
Exit: 0
Output:
    exit 0

### Call 28

Command:
    sed -n 236,250p docs/CONTRIBUTING.md
Exit: 0
Output:
    | `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when the script says it applies (ship's, from `preflight`'s `branches`; setup's `drafts.md`, unle
    | `scripts/sdlc.py` | the mechanism, argparse subcommands |
    | `scripts/retro.py` | the retrospective's readers, loaded by `sdlc.py` and reading its names as `sdlc.<name>` |
    | `scripts/closing.py` | close, the push and the main lock, loaded by `sdlc.py` like `retro.py`; apart so `[review] sensitive` names them, and a change touching it is reviewed in depth |
    | `scripts/updates.py` | the update check, the session-start hook's line and `update`'s steps, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
    | `scripts/ci_reading.py` | CI on the base branch's tip, read through the tracker and cached, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
    | `scripts/upstream.py` | a host's bug in the plugin, rendered from an allowlist and filed on the plugin's repo, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
    | `scripts/trackers/` | one module per tracker, loaded by path only when `archive.target` names it |
    | `scripts/metrics.py` | what a change cost, measured at close |
    | `scripts/indicators.py` | what the retrospective's architecture pass counts, from git's output |
    | `docs/RETRO-SCORECARD.md` | the framework `/sdlc:retro` reports against: its pillars, what each metric means and where it comes from; a reference, read by nothing |
    | `templates/` | the shape of a file the plugin writes itself, each time it creates or rewrites one (the change artifacts, direction doc, issue, `inbox.md`, `notes.md`); a host overrides one in `.sdlc/templates/`; one shape, see `AGENTS.md`
    | `guide/` | the process and review guides, read in place from the plugin and never copied; a host's `.sdlc/SDLC.md` and `REVIEW.md` hold only its answers to them; one shape, see `AGENTS.md` |
    | `defaults/` | a doc `/sdlc:setup` copies into a host once, after which the host owns it: the plugin reads it, and a rerun of setup only proposes what a newer default changed (`drift`, against `.sdlc/setup.json`) (the process, review, proj
    | `plugins/factory/` | `sdlc-factory`, a second plugin with its own skills, agents and `factory.py`; its [README](../plugins/factory/README.md) describes it |

### Call 29

Command:
    uv run --quiet --script scripts/sdlc.py record && git status --short
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 1.14.1, 3 doc(s))
     M .sdlc/setup.json
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M guide/process.md
     M hooks/hooks.json
     M skills/setup/drafts.md
     M tests/test_skills.py
     M tests/test_windows.py
    ?? .sdlc/work/377-user-only-writes-ask/
    ?? scripts/guard.py
    ?? tests/test_guard.py

### Call 30

Command:
    git diff --stat .sdlc/setup.json && uv run --quiet --script scripts/sdlc.py drift | head -30
Exit: 0
Output:
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/377-user-only-writes-ask/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/377-user-only-writes-ask/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"

### Call 31

Command:
    uv run --group dev ruff format scripts/guard.py tests/test_guard.py tests/test_skills.py tests/test_windows.py && uv run --group dev ruff check scripts/guard.py tests/test_guard.py tests/test_skills.py tests/test_windows.py
Exit: 0
Output:
    1 file reformatted, 3 files left unchanged
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_guard.py. Call Read before editing.]

### Call 32

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_guard.py tests/test_skills.py tests/test_windows.py tests/test_modules.py tests/test_feature_map.py tests/test_defaults.py tests/test_update.py tests/test_nothing_local.py tests/test_suite_shape.py tests/test_metrics.py
Exit: 1
Output:
    ........................................................................ [ 93%]
    ........................................................................ [ 98%]
    ....................                                                     [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________
    [gw0] darwin -- Python 3.12.10 <path-to-clone>/.claude/worktrees/377-user-only-writes-ask/.venv/bin/python

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [254] == []
    E
    E         Left contains one more item: 254
    E         Use -v to get more diff

    tests/test_feature_map.py:337: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [2...
    1 failed, 1387 passed in 43.19s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_feature_map.py
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed in 0.33s

### Call 34

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 377
Exit: 1
Output:
        def test_the_selection_on_this_repo_is_bounded(name, cap) -> None:
            """R5, its caps D1's: one changed definition in a shared script picks at most its measured
            count on this checkout, `ALWAYS` included (the intent's before: 42, 57, 24, 29, 63, 68). This
            file names each one as this test's own data, so it picks itself, and isn't counted.
            `_resolve_trunk`'s rose by one with 355's `tests/test_machine.py`, which calls the factory's
            `cmd_gate` and `cmd_accept`, names `sdlc.py` defines too. 373 R3 added `command_parts`,
            `evidence.py`'s leaf, measured as built, below `evidence_problems`' cap."""
            picked = set(rounds.select_names(ROOT, {name})) - {"tests/test_round_tests.py"}
    >       assert len(picked) <= cap, sorted(picked)
    E       AssertionError: ['tests/test_acceptance.py', 'tests/test_adoption.py', 'tests/test_archive.py', 'tests/test_autopilot.py', 'tests/test_base_ci.py', 'tests/test_board.py', ...]
    E       assert 62 <= 61
    E        +  where 62 = len({'tests/test_acceptance.py', 'tests/test_adoption.py', 'tests/test_archive.py', 'tests/test_autopilot.py', 'tests/test_base_ci.py', 'tests/test_board.py', ...})

    tests/test_round_tests.py:1053: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[cmd_ready-24]
    FAILED tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded[folder_ignores-61]
    4 failed, 6225 passed, 62 skipped in 777.68s (0:12:57)

### Call 35

Command:
    echo "BASH_MAX=$BASH_MAX_TIMEOUT_MS BASH_DEFAULT=$BASH_DEFAULT_TIMEOUT_MS" && grep -n "rounds = \|spec_from_file_location" tests/test_round_tests.py | head -3 && uv run --group dev python -c "
    import importlib.util as u
    s=u.spec_from_file_location('r','.sdlc/round-tests.py');m=u.module_from_spec(s);s.loader.exec_module(m)
    from pathlib import Path
    for n in ('cmd_ready','folder_ignores'):
        p=set(m.select_names(Path('.'),{n}))
        print(n, 'tests/test_guard.py' in p, len(p))
    "
Exit: 0
Output:
    BASH_MAX=900000 BASH_DEFAULT=420000
    25:_spec = importlib.util.spec_from_file_location("sdlc_round_tests_test", SELECTOR)
    26:rounds = importlib.util.module_from_spec(_spec)
    1424:_corpus_spec = importlib.util.spec_from_file_location("sdlc_round_corpus_test", CORPUS_SCRIPT)
    cmd_ready True 26
    folder_ignores True 63

### Call 36

Command:
    grep -n "def select_names" -A40 .sdlc/round-tests.py | head -60
Exit: 0
Output:
    1278-    picked |= {t for t, text in tests.items() if set(WORD_RE.findall(text)) & prose}
    1279-    if files or scripts:
    1280-        shared = shared_assigned(root)
    1281-        picked |= {
    1282-            t for t, text in tests.items()
    1283-            if files and reads_doc(text, list(files), shared)
    1284-            or scripts and reads_source(text, list(scripts), shared)
    1285-        }  # fmt: skip
    1286-    bounded = reach(root, names) if names else set()
    1287-    found = commands(root)
    1288-    if starters or bounded & ({"main"} | set(found)):
    1289-        picked |= _starting(_graph_texts(root), tuple(tests.items()))
    1290-    if names:
    1291-        run = {c for d, c in found.items() if d in bounded}
    1292-        picked |= {
    1293-            t for t, text in tests.items()
    1294-            if set(WORD_RE.findall(text)) & names or code_names(text) & bounded
    1295-            or run & argv_strings(text)
    1296-        }  # fmt: skip
    1297-    return sorted(picked)

### Call 37

Command:
    uv run --group dev python -c "
    import importlib.util as u
    s=u.spec_from_file_location('r','.sdlc/round-tests.py');m=u.module_from_spec(s);s.loader.exec_module(m)
    from pathlib import Path
    root=Path('.')
    t=Path('tests/test_guard.py').read_text()
    for n in ('cmd_ready','folder_ignores'):
        b=m.reach(root,{n}); f=m.commands(root)
        print(n, 'main' in b, bool(b & set(f)), set(m.WORD_RE.findall(t))&{n}, m.code_names(t)&b, {c for d,c in f.items() if d in b} & m.argv_strings(t))
        print(' starting:', 'tests/test_guard.py' in m._starting(m._graph_texts(root), tuple(m._tests(root).items())))
    "
Exit: 0
Output:
    cmd_ready False True set() set() set()
     starting: True
    folder_ignores False True set() set() {'status', 'vet'}
     starting: True

### Call 38

Command:
    grep -n "def argv_strings\|def _starting" -A22 .sdlc/round-tests.py | head -60
Exit: 0
Output:
    1162-    one assigned to a name; every word of it when it won't parse."""
    1163-    tree = _parse(text)
    1164-    if tree is None:
    1165-        return set(WORD_RE.findall(text))
    1166-    held: list[ast.expr] = []
    1167-    for node in ast.walk(tree):
    1168-        if isinstance(node, ast.Call):
    1169-            held += node.args
    1170-            held += [k.value for k in node.keywords if k.arg == "args"]
    1171-        elif isinstance(node, ast.Assign | ast.AnnAssign) and node.value is not None:
    1172-            if isinstance(node.value, ast.List | ast.Tuple):
    1173-                held += node.value.elts
    1174-    out = set()
    1175-    for value in held:
    1176-        elts = value.elts if isinstance(value, ast.List | ast.Tuple) else [value]
    1177-        out |= {e.value for e in elts if isinstance(e, ast.Constant) and isinstance(e.value, str)}
    1178-    return out
    1179-
    1180-
    1181-def _call_name(call: ast.Call) -> str | None:

### Call 39

Command:
    uv run --group dev pytest -q tests/test_machine.py -k test_a_sessions_bash_timeouts_make_room_for_the_wait
Exit: 1
Output:
            """R7: a per-command session's Bash timeouts are the host's own (or the tool's defaults) plus
            `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had."""
            root = _pool(tmp_path, monkeypatch)
            for name, value in host.items():
                monkeypatch.setenv(name, value)
            calls = _real_session(monkeypatch)
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
                factory._claude(["claude", "-p", "x"], root)
            env = calls[0]["env"]
    >       assert (env["BASH_DEFAULT_TIMEOUT_MS"], env["BASH_MAX_TIMEOUT_MS"]) == told
    E       AssertionError: assert ('420000', '1200000') == ('420000', '900000')
    E
    E         At index 1 diff: '1200000' != '900000'
    E         Use -v to get more diff

    tests/test_machine.py:2414: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    2 failed, 1 passed, 374 deselected in 0.77s

### Call 40

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py -k test_a_sessions_bash_timeouts_make_room_for_the_wait
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 374 deselected in 0.63s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_round_tests.py -k test_the_selection_on_this_repo_is_bounded
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 98 deselected in 9.29s

### Call 42

Command:
    uv run --group dev pytest -q -n 4 tests/test_guard.py tests/test_skills.py tests/test_windows.py tests/test_modules.py tests/test_feature_map.py tests/test_defaults.py tests/test_update.py tests/test_round_tests.py
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 17%]
    ........................................................................ [ 23%]
    ........................................................................ [ 28%]
    ........................................................................ [ 34%]
    ........................................................................ [ 40%]
    ........................................................................ [ 46%]
    ........................................................................ [ 51%]
    ........................................................................ [ 57%]
    ........................................................................ [ 63%]
    ........................................................................ [ 69%]
    ........................................................................ [ 75%]
    ........................................................................ [ 80%]
    ........................................................................ [ 86%]
    ........................................................................ [ 92%]
    ........................................................................ [ 98%]
    ........................                                                 [100%]
    1248 passed in 28.83s

### Call 43

Command:
    uv run --group dev pytest -q -m portable tests/test_guard.py
Exit: 0
Output:
    ...............................................                          [100%]
    47 passed in 0.32s

### Call 44

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    404 files already formatted

### Call 45

Command:
    echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | uv run --quiet --script scripts/guard.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 46

Command:
    uv run --quiet --script scripts/sdlc.py accept 377
Exit: 0
Output:
    {
      "change": "377-user-only-writes-ask",
      "checks": [
        {
          "name": "User-only steps are documented",
          "command": "tr -s '[:space:]' ' ' < guide/process.md | grep -qF \"steps are never run by hand\" && tr -s '[:space:]' ' ' < guide/process.md | grep -qF \"refuses them outside the skill the person started\" && tr -s '[:space:]' ' ' < sk
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 47

Command:
    claude plugin validate --strict .
Exit: 0
Output:
    Hosts not read for: hooks (2), skills (17)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/377-user-only-writes-ask. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    About these checks:

      ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plugin'

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: 397a21fc-f529-459b-9235-0c43465874f7
Task: mend
Replaced: 0ba6deb69e7a18cc

### Call 1

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/377-user-only-writes-ask/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

### Call 2

Command:
    uv run --group dev pytest -q tests/test_guard.py
Exit: 0
Output:
    ...............................................                          [100%]
    47 passed in 0.87s

