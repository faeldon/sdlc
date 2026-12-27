# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4af92613-580d-4a60-85a9-b1f3e6db0878
Task: build

### Call 1

Command:
    ls .sdlc/work/627-sweep-sees-live-sessions && cat .sdlc/work/627-sweep-sees-live-sessions/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      field name only the role `owed_by()` says is running?

    ## Approach

    A reader beside `busy_live()`, `live_sessions()`, runs `claude agents --json` once per sweep through
    `child_env()` with a short timeout, and returns a map of `sessionId` to `status`, or None with why it
    couldn't read. `cmd_sweep()` calls it once before its loop. For each change it reads the newest id of
    each `runs/<agent>.sessions` in the folder (one id a line, as `factory.py agent` writes them) and
    sets `session` to the first whose id the map holds, as `{role, session_id, status}`, or `none`; null
    with `why` when the reader returned None. `disagree` is set when `live` is true and `session` is
    `none`, or `live` is false and `session.status` is `busy`. The build skill's sweep paragraph says to
    report a `disagree` to the person, naming the change, and to take no step on it. Tests fake `claude`
    on `PATH` with a script printing fixed rows: a listed agent session, none, a non-array, a missing
    binary, a row from another worktree with a matching `cwd` but another id (not matched), and the
    disagree cases; and a test that sweep makes one `claude` call however many changes it lists.
    AGENTS.md's sentence on where `factory.py` runs `claude`, and the README's *Mechanism*, name the read.
    ?? .sdlc/work/627-sweep-sees-live-sessions/
    bbe95352 Close 614-train-patches-faults-together
    54461f63 A train patches independent faults together, mends an unreadable arbiter reply, and a handback says when to land
    8efcfebd Close 625-tunes-are-pointed-to

### Call 2

Command:
    F=plugins/factory/scripts/factory.py; grep -n "def busy_live\|def cmd_sweep\|claude --version\|def child_env\|STALL_MINUTES =\|\.sessions\|def _claude\|\"claude\"" $F | head -50; grep -rn "sweep" tests/*.py | cut -c1-150 | head -40
Exit: 0
Stages: 0 0 0
Output:
    tests/test_factory_sweep.py:371:    assert _sweep(root, capsys)[NAME]["stalled"] is True
    tests/test_factory_sweep.py:373:    found = _sweep(root, capsys)[NAME]
    tests/test_factory_sweep.py:390:def test_sweep_lists_a_ready_change_at_handback(tmp_path, capsys) -> None:
    tests/test_factory_sweep.py:392:    run: stalled at `handback`, in `sweep` and in core's `status --json`."""
    tests/test_factory_sweep.py:400:    found = _sweep(root, capsys)[NAME]
    tests/test_factory_sweep.py:421:def test_sweep_writes_nothing(tmp_path, capsys) -> None:
    tests/test_factory_sweep.py:422:    """435 R8: `sweep` writes, creates and removes no file, a dead busy file and a lock it tries
    tests/test_factory_sweep.py:433:    assert _sweep(root, capsys)[NAME]["stalled"] is True
    tests/test_release_pull_request.py:310:    """R4: `git add -A` sweeps in a file that was here untracked before the release: nothing is
    tests/test_release_pull_request.py:312:    sweep = 'after_bump = "echo new > lock.txt && git add -A"\n'
    tests/test_release_pull_request.py:313:    root = _repo(tmp_path, _config(more=LOG + sweep))
    tests/test_release_pull_request.py:467:    sweep = 'after_bump = "echo new > lock.txt && git add -A"\n'
    tests/test_release_pull_request.py:468:    root = _repo(tmp_path, _config(more=LOG + sweep))
    tests/test_stalled.py:4:board's card. The factory's side is `tests/test_factory_sweep.py`.
    tests/test_stalled.py:20:from test_factory_sweep import HOLD_LOCK, SCRIPTS, _age, _args, _folder
    tests/test_skills.py:2028:    "sweep",
    tests/test_skills.py:2733:        # 435 R13: and `sweep`, read after a context summary.
    tests/test_skills.py:2735:        for cmd in ("config", "sdlc-path", "land-check", "train", "instruct", "sweep")
    tests/test_stage_lifecycle.py:828:        "autopilot.hand_back factory._record_owed factory.cmd_sweep factory.cmd_tell "
    tests/test_suite_shape.py:16:# since a list taken from pytest would sweep in those asked for their effect (`recwarn`, `request`).

### Call 3

Command:
    F=plugins/factory/scripts/factory.py; sed -n 9825,9860p $F; sed -n 12100,12210p $F; sed -n 7077,7110p $F
Exit: 0
Output:
        (332). Nor a session's own `CLAUDE_CODE_SHELL_PREFIX` (363): a wrapper `_claude()` wrote is
        taken out, a host's own kept. Nor the person's `CLAUDE_CODE_EFFORT_LEVEL`, and always
        `CLAUDE_CODE_DISABLE_WORKFLOWS=1` (454 R7): a session's effort is its `--effort` flag alone, and
        no setting of the person's fans out workflow agents the factory neither sees nor counts."""
        markers = (
            AUTOPILOT_RUN_ENV, train.TRAIN_RUN_ENV, *ROUND_ENV, *BISECT_ENV, MACHINE_HELD,
            AGENT_SESSION_ENV, EFFORT_ENV,
        )  # fmt: skip
        env = {k: v for k, v in host_env().items() if k not in markers}
        env[NO_WORKFLOWS_ENV] = "1"
        # A session's own command wrapper (363) reaches nothing it runs; a host's own prefix does.
        if COMMAND_PREFIX_RE.match(PurePosixPath(env.get(SHELL_PREFIX_ENV, "")).name):
            del env[SHELL_PREFIX_ENV]
        if cpus is not None:
            env[SDLC_CPUS] = str(cpus)
        return env


    def _kill_group(proc: subprocess.Popen) -> tuple | None:
        """End a timed-out host command and everything it started (458): its process group, by

### Call 4

Command:
    sed -n 1,80p tests/test_factory_sweep.py; sed -n 295,440p tests/test_factory_sweep.py; grep -n "sessions" scripts/run_records.py | head -30
Exit: 0
Stages: 0 0
Output:
        dead.write_text("", encoding="utf-8")
        old = time.time() - 3600
        os.utime(dead, (old, old))
        # git refreshes its index's stat cache on a read: let it settle first.
        _git(root, "status", "--porcelain")
        before = _tree(root, _common(root))
        assert _sweep(root, capsys)[NAME]["stalled"] is True
        assert _tree(root, _common(root)) == before
    5:landing records, costs and sessions) through this one module, which ships in `sdlc` (495).
    65:# The files, by name: the approver's decision and the ledger in the folder, a builder's sessions.
    88:BUILDER_SESSIONS = Path("runs") / "builder.sessions"
    89:SESSIONS = ".sessions"
    90:# A Tier 2's spec-writer: its sessions, one id a line, each added as it starts, and the draft it
    92:SPEC_SESSIONS = Path("runs") / "spec-writer.sessions"
    318:# (`costs.jsonl`'s `role`, `runs/<role>.sessions`), a build step or a landing step. `factory.py`'s.
    341:# Each agent run's figures, one JSON object a line, beside the `.sessions` files measuring reads.
    854:    """When the run's first builder session started (`runs/builder.sessions`' mtime), or None
    890:    `runs/spec-writer.sessions` has no `runs/costs.jsonl` row, so it hasn't returned, and the file
    2852:    """The sessions the factory ran as its agents, by session id, from the change's
    2853:    `runs/<role>.sessions`: one id a line, written by `factory.py agent`, a role from before read

### Call 5

Command:
    sed -n 2845,2900p scripts/run_records.py; grep -n "FAKE_CLAUDE\|def claude\|autouse" tests/conftest.py | head; 
Exit: 0
Stages: 0 0
Output:
        """The builder's `{"model", "effort"}` for a card (455 R16): the newest `builder` row of
        `SESSION_STARTS`, written as its session starts, else of `COSTS`, written as it ends; a row
        that won't parse, or names no model, is passed over; None without one. Display only: it
        decides nothing, and reads no ledger."""
        for rel in (SESSION_STARTS, COSTS):
            rows = _json_rows(_text_or_empty(folder / rel))
            found = [r for r in rows if r.get("role") == "builder" and isinstance(r.get("model"), str)]
            if found:
                effort = found[-1].get("effort")
                return {"model": found[-1]["model"],
    173:@pytest.fixture(scope="session", autouse=True)
    204:@pytest.fixture(scope="session", autouse=True)
    221:@pytest.fixture(scope="session", autouse=True)
    257:@pytest.fixture(autouse=True)
    269:    running the suite would see the person's write refused. Named, never autouse: a test of that
    280:@pytest.fixture(autouse=True)
    303:@pytest.fixture(autouse=True)
    321:@pytest.fixture(autouse=True)
    797:FAKE_CLAUDE = """\
    823:with open(os.environ["FAKE_CLAUDE_LOG"], "a", encoding="utf-8") as f:

### Call 6

Command:
    sed -n 170,340p tests/conftest.py; sed -n 790,900p tests/conftest.py
Exit: 0
Output:
        print(json.dumps({"type": "result", "is_error": code != 0, "result": reply, **figures}))
    sys.exit(code)
    """


    @pytest.fixture
    def claude(tmp_path: Path, monkeypatch):
        """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir()
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        log = tmp_path / "claude.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
        monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
        return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 7

Command:
    cd /tmp && timeout 20 claude agents --json < /dev/null | python3 -c "import json,sys; r=json.load(sys.stdin); print(type(r).__name__, len(r)); print(sorted(r[0].keys()) if r else None); print({x.get('status') for x in r})"; claude --version
Exit: 0
Output:
    list 12
    ['cwd', 'id', 'kind', 'name', 'sessionId', 'startedAt', 'state']
    {None, 'busy', 'idle'}
    2.1.352 (Claude Code)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/627-sweep-sees-live-sessions

### Call 8

Command:
    cd /tmp && timeout 20 claude agents --json < /dev/null | python3 -c "
    import json,sys
    for x in json.load(sys.stdin): print(x.get('kind'), x.get('status'), x.get('state'), sorted(x.keys()))"
Exit: 0
Stages: 0 0
Output:
    background None blocked ['cwd', 'id', 'kind', 'name', 'sessionId', 'startedAt', 'state']
    interactive busy None ['cwd', 'kind', 'name', 'pid', 'sessionId', 'startedAt', 'status']
    interactive idle None ['cwd', 'kind', 'name', 'pid', 'sessionId', 'startedAt', 'status']
    interactive busy None ['cwd', 'kind', 'name', 'pid', 'sessionId', 'startedAt', 'status']
    interactive busy None ['cwd', 'kind', 'name', 'pid', 'sessionId', 'startedAt', 'status']
    interactive busy None ['cwd', 'kind', 'name', 'pid', 'sessionId', 'startedAt', 'status']
    interactive busy None ['cwd', 'kind', 'name', 'pid', 'sessionId', 'startedAt', 'status']
    interactive busy None ['cwd', 'kind', 'name', 'pid', 'sessionId', 'startedAt', 'status']
    interactive busy None ['cwd', 'kind', 'name', 'pid', 'sessionId', 'startedAt', 'status']
    interactive busy None ['cwd', 'kind', 'name', 'pid', 'sessionId', 'startedAt', 'status']
    interactive busy None ['cwd', 'kind', 'name', 'pid', 'sessionId', 'startedAt', 'status']
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/627-sweep-sees-live-sessions

### Call 9

Command:
    grep -n "sweep" plugins/factory/skills/build/SKILL.md plugins/factory/README.md docs/*.md README.md | cut -c1-220; grep -n "runs \`claude\`\|one place it runs" -r AGENTS.md plugins/factory/README.md docs/ | cut -c1-250; grep -n "markers\|real_memory" pyproject.toml
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:37:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep *)'
    plugins/factory/skills/build/SKILL.md:317:**After a context summary, and before answering "what's next",** read the sweep: an exit you
    plugins/factory/skills/build/SKILL.md:321:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep
    plugins/factory/README.md:1196:supervisor's goal, the reads that start each update (`status`, `sweep`, `train`, `instruct --list`
    plugins/factory/README.md:1525:                                sweep, /sdlc:status
    plugins/factory/README.md:1534:one whose exit was missed. Each removes its own file as it exits; `sweep`, `/sdlc:status` and the
    plugins/factory/README.md:1960:(`sweep`, read-only, from `runs/owed.md` and the busy locks, which the build skill reads after a
    docs/CONTRIBUTING.md:193:its ref; a run killed past catching leaves a ref the next gate of the same login sweeps once it is
    docs/FEATURES.md:92:- **`sweep`**: `factory.py sweep`, the read-only reading of each factory change at `stage: build`: the step its supervisor would take now, whose step that is, whether an `agent`, `gate`, `check` or `p
    docs/FEATURES.md:180:- **`Stalled`**: a factory change idle at a step only its supervisor takes, or whose run ended before it recorded one, nothing running on it for more than ten minutes, naming the step and `/sdlc-fact
    plugins/factory/README.md:1956:(`agent`, the one place it runs `claude`); an approved spec draft copied into `spec.md` byte for
    docs/REFERENCE.md:3145:`sdlc.py retro`'s `harness` reads those files alone and never runs `claude`. With none it is
    AGENTS.md:334:runs `claude`, and `_run_check()` the one place it runs a host's command, but for `open-seed`'s
    38:markers = [
    41:  "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",

### Call 10

Command:
    sed -n 310,335p plugins/factory/skills/build/SKILL.md; sed -n 1950,1966p plugins/factory/README.md; sed -n 1520,1540p plugins/factory/README.md; sed -n 92p docs/FEATURES.md; sed -n 36,50p pyproject.toml; sed -n 330,338p AGENTS.md
Exit: 0
Output:
    ```
    - **`sweep`**: `factory.py sweep`, the read-only reading of each factory change at `stage: build`: the step its supervisor would take now, whose step that is, whether an `agent`, `gate`, `check` or `precheck` is running on it (its busy lock
    # The Windows CI job runs only these: a test that must pass there too is marked, so the job's
    # reach is written down rather than implied.
    markers = [
      "portable: must pass on Windows too; the Windows CI job runs only these",
      "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed",
      "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",
      "real_cpu: reads this machine's CPU, which every other test turns off (conftest.py)",
      "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",
    ]
    factory README's *What sdlc reads and writes of the factory's* lists all `sdlc` touches; a run's
    records alone are read in `scripts/run_records.py`, which both load. Agents that judge have no
    Write; only the builder and the resolver edit, no agent commits, and no agent but the builder runs
    `checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent` is the one place it
    runs `claude`, and `_run_check()` the one place it runs a host's command, but for `open-seed`'s
    `worktree_setup`, `shots`' `[ui]` commands and `land-check`'s `[land] probe`, whose `SDLC-PROBE:`
    line is a signal alone. Every child gets `child_env()`, built on `host_env()`, and every git call
    `git_env()`. `landing.py` is the one place it commits, through `sdlc`'s own `ship` and `close`,
    but for `tune --commit`, which commits `.sdlc/factory.toml` alone through `sdlc`'s own

### Call 11

Command:
    grep -n "^def _change" -A40 tests/factory_helpers.py | head -60; grep -n "^NAME" tests/factory_helpers.py
Exit: 0
Output:
    126-        "# 008 — spec.md\n\nWritten.\n\n## Requirements\n\nR1. It holds.\n", encoding="utf-8"
    127-    )
    128-    (folder / "plan.md").write_text("# 008 — plan.md\n\nWritten.\n", encoding="utf-8")
    129-    return root
    130-
    131-
    132-def _run(capsys, fn, *args) -> tuple[int, dict]:
    133-    code = fn(*args)
    134-    return code, json.loads(capsys.readouterr().out)
    135-
    136-
    137-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    138-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    139-    folder.mkdir(parents=True, exist_ok=True)
    140-    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    141-    tail = EVIDENCE if role == "behaviour" else ""
    142-    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    143-    (folder / f"{role}.md").write_text(text, encoding="utf-8")
    144-    if role == "behaviour":
    31:NAME = "008-reopen-drafts"

### Call 12

Command:
    cat >> tests/test_factory_sweep.py <<'EOF'


    # ---------------------------------------------------------------- 627: the change's live session

    # A stand-in `claude` that logs each call and prints `AGENTS_OUT` for `agents --json`, exiting
    # `AGENTS_EXIT`.
    FAKE_AGENTS = """\
    #!/usr/bin/env python3
    import os, sys
    with open(os.environ["AGENTS_LOG"], "a", encoding="utf-8") as f:
        f.write(" ".join(sys.argv[1:]) + "\\n")
    sys.stdout.write(os.environ.get("AGENTS_OUT", ""))
    sys.exit(int(os.environ.get("AGENTS_EXIT", "0")))
    """


    def _agents(tmp_path: Path, monkeypatch, rows, code: int = 0) -> Path:
        """A `claude` on PATH whose `agents --json` prints `rows` (JSON unless already text); returns
        the log of its calls."""
        bin_dir = tmp_path / "agents-bin"
        bin_dir.mkdir(exist_ok=True)
        (bin_dir / "claude").write_text(FAKE_AGENTS, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        log = tmp_path / "agents.log"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("AGENTS_LOG", str(log))
        monkeypatch.setenv("AGENTS_OUT", rows if isinstance(rows, str) else json.dumps(rows))
        monkeypatch.setenv("AGENTS_EXIT", str(code))
        return log


    def _sessions(root: Path, role: str, *ids: str) -> None:
        runs = _folder(root) / "runs"
        runs.mkdir(parents=True, exist_ok=True)
        (runs / f"{role}.sessions").write_text("".join(f"{i}\n" for i in ids), encoding="utf-8")


    @pytest.mark.real_sessions
    def test_sweep_names_the_changes_listed_session(tmp_path, capsys, monkeypatch) -> None:
        """627: a session `claude agents --json` lists whose id is the newest in one of the change's
        `runs/<agent>.sessions` is the change's `session`, its role, id and status; busy with no busy
        lock held, the two disagree, and `stalled` keeps its rule."""
        root = _gated(tmp_path, capsys)
        _age(root, factory.run_records.STALL_MINUTES + 1)
        _sessions(root, "builder", "s-old", "s-new")
        _sessions(root, "arbiter", "s-arb")
        rows = [
            {"sessionId": "s-new", "status": "busy", "cwd": str(root), "kind": "interactive"},
            {"sessionId": "s-elsewhere", "status": "idle", "cwd": "/somewhere", "name": "x"},
            {"sessionId": "s-background", "state": "blocked", "kind": "background"},
        ]
        _agents(tmp_path, monkeypatch, rows)
        found = _sweep(root, capsys)[NAME]
        assert found["session"] == {"role": "builder", "session_id": "s-new", "status": "busy"}
        assert "why" not in found
        assert found["live"] is False and found["stalled"] is True, found
        assert "busy" in found["disagree"] and "lock" in found["disagree"], found
        _agents(tmp_path, monkeypatch, [{**rows[0], "status": "idle"}])
        found = _sweep(root, capsys)[NAME]
        assert (found["session"]["status"], found["disagree"]) == ("idle", None), found


    @pytest.mark.real_sessions
    def test_sweep_matches_a_session_by_its_id_alone(tmp_path, capsys, monkeypatch) -> None:
        """627: a session in the change's own worktree under another id, or one listed under an id
        older than the newest, is not the change's: `none`; held with a busy lock, the two disagree."""
        root = _gated(tmp_path, capsys)
        _sessions(root, "builder", "s-old", "s-new")
        rows = [
            {"sessionId": "s-person", "status": "busy", "cwd": str(root), "name": NAME},
            {"sessionId": "s-old", "status": "busy", "cwd": str(root)},
        ]
        _agents(tmp_path, monkeypatch, rows)
        found = _sweep(root, capsys)[NAME]
        assert (found["session"], found["disagree"]) == ("none", None), found
        monkeypatch.setattr(factory, "busy_live", lambda root, change: True)
        found = _sweep(root, capsys)[NAME]
        assert found["session"] == "none" and found["live"] is True, found
        assert "lock" in found["disagree"] and "no" in found["disagree"], found
        assert str(root) not in json.dumps(found) and "/somewhere" not in json.dumps(found)


    @pytest.mark.real_sessions
    @pytest.mark.parametrize(
        ("out", "code"),
        [("{}", 0), ("not json", 0), ("[]", 3), ('[{"id": "x", "status": "busy"}]', 0), ("[1]", 0)],
    )
    def test_an_unreadable_listing_leaves_sweep_as_it_was(tmp_path, capsys, monkeypatch, out, code):
        """627: output that isn't a JSON array of rows with a `sessionId`, or a failed call, gives a
        null `session` with a `why`, never `none`, and every other field as without the reading."""
        root = _gated(tmp_path, capsys)
        _age(root, factory.run_records.STALL_MINUTES + 1)
        _sessions(root, "builder", "s-new")
        monkeypatch.setattr(factory, "live_sessions", lambda: ({}, None))
        before = _sweep(root, capsys)[NAME]
        monkeypatch.undo()
        _agents(tmp_path, monkeypatch, out, code)
        found = _sweep(root, capsys)[NAME]
        assert found["session"] is None and found["why"], found
        assert found["disagree"] is None
        rest = {k: v for k, v in found.items() if k not in ("session", "why", "disagree")}
        assert rest == {k: v for k, v in before.items() if k not in ("session", "disagree")}


    @pytest.mark.real_sessions
    def test_no_claude_leaves_sweep_as_it_was(tmp_path, capsys, monkeypatch) -> None:
        """627: with no `claude` to run, `session` is null with a `why`."""
        root = _gated(tmp_path, capsys)
        bin_dir = tmp_path / "git-only"
        bin_dir.mkdir()
        (bin_dir / "git").symlink_to(shutil.which("git"))
        monkeypatch.setenv("PATH", str(bin_dir))
        found = _sweep(root, capsys)[NAME]
        assert found["session"] is None and "claude" in found["why"], found
        assert (found["next"], found["owed"], found["live"]) == ("gate", "supervisor", False)


    @pytest.mark.real_sessions
    def test_sweep_lists_sessions_once_however_many_changes(tmp_path, capsys, monkeypatch) -> None:
        """627: one `claude agents --json` a sweep, never one a change."""
        root = _gated(tmp_path, capsys)
        other = "009-other-drafts"
        tree = tmp_path / "other"
        _git(root, "worktree", "add", "-q", "-b", other, str(tree))
        folder = tree / ".sdlc" / "work" / other
        folder.mkdir(parents=True)
        intent = (_folder(root) / "intent.md").read_text(encoding="utf-8")
        (folder / "intent.md").write_text(intent, encoding="utf-8")
        log = _agents(tmp_path, monkeypatch, [])
        code = factory.run_command(root, _args("sweep"))
        out = json.loads(capsys.readouterr().out)
        assert code == 0 and {NAME, other} <= {c["change"] for c in out["changes"]}, out
        assert log.read_text(encoding="utf-8").splitlines() == ["agents --json"]
    EOF
    grep -n "^import\|^from" tests/test_factory_sweep.py | head
Exit: 0
Stages: 0 0
Output:
    8:from __future__ import annotations
    10:import argparse
    11:import ast
    12:import json
    13:import os
    14:import subprocess
    15:import sys
    16:import time
    17:from datetime import UTC, datetime, timedelta
    18:from pathlib import Path

### Call 13

Command:
    python3 - <<'EOF'
    p='tests/test_factory_sweep.py'
    s=open(p).read()
    s=s.replace('''    monkeypatch.setattr(factory, "live_sessions", lambda: ({}, None))
        before = _sweep(root, capsys)[NAME]
        monkeypatch.undo()
    ''','''    _agents(tmp_path, monkeypatch, [])
        before = _sweep(root, capsys)[NAME]
    ''')
    s=s.replace("import os\nimport subprocess\n","import os\nimport shutil\nimport subprocess\n",1)
    s=s.replace('''    assert found == {"change": NAME, "next": "gate", "round": 1, "owed": "supervisor",
                         "live": False, "idle_since": at, "stalled": True}, found  # fmt: skip''','''    assert found == {"change": NAME, "next": "gate", "round": 1, "owed": "supervisor",
                         "live": False, "idle_since": at, "stalled": True, "session": None,
                         "why": "not read in a test", "disagree": None}, found  # fmt: skip''')
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 14

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_sweep.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    ERROR tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[rewrite]
    ERROR tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[upgrade]
    ERROR tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[restart]
    ERROR tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[amend]
    ERROR tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[park]
    ERROR tests/test_factory_sweep.py::test_each_writer_leaves_the_owed_record[verdicts]
    ERROR tests/test_factory_sweep.py::test_no_record_off_build_or_from_a_plain_reading
    ERROR tests/test_factory_sweep.py::test_the_owed_record_reads_back - Attribut...
    ERROR tests/test_factory_sweep.py::test_owed_by_covers_every_step - Attribute...
    ERROR tests/test_factory_sweep.py::test_the_loop_never_reads_owed - Attribute...
    ERROR tests/test_factory_sweep.py::test_sweep_lists_a_change_idle_at_gate - A...
    ERROR tests/test_factory_sweep.py::test_sweep_never_flags_a_live_session - At...
    ERROR tests/test_factory_sweep.py::test_sweep_lists_a_ready_change_at_handback
    ERROR tests/test_factory_sweep.py::test_sweep_writes_nothing - AttributeError...
    9 failed, 23 errors in 2.00s

### Call 15

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_sweep.py tests/test_stalled.py tests/test_factory_spike.py 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 60%]
    ................................................                         [100%]
    120 passed in 11.22s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_sweep_matches_a_session_by_its_id_alone 2>&1 | grep -E "assert|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    1 failed in 9.26s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_sweep_matches_a_session_by_its_id_alone 2>&1 | grep -E "^E " | head -4
Exit: 0
Stages: 1 0 0
Output:
    E               KeyError: 's-new'

### Call 18

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_sweep_matches_a_session_by_its_id_alone 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'next': 'gate', 'round': 1, 'owed': 'supervisor', ...}
    E       assert ({'role': 'bu...lock is held") == ('none', None)
    E
    E         At index 0 diff: {'role': 'builder', 'session_id': 's-old', 'status': 'busy'} != 'none'

### Call 19

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_sweep_matches_a_session_by_its_id_alone "tests/test_factory_sweep.py::test_an_unreadable_listing_leaves_sweep_as_it_was" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
            """627: output that isn't a JSON array of rows with a `sessionId`, or a failed call, gives a
    E       assert ('none' is None)
    1 failed, 5 passed in 2.89s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_sweep_names_the_changes_listed_session 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       TypeError: argument of type 'NoneType' is not iterable
    1 failed in 0.57s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_sweep_names_the_changes_listed_session 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'next': 'gate', 'round': 1, 'owed': 'supervisor', ...}
    E       assert (None)
    1 failed in 0.69s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_sweep_matches_a_session_by_its_id_alone 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'next': 'gate', 'round': 1, 'owed': 'supervisor', ...}
    E       assert (None)
    1 failed in 0.64s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_sweep_lists_sessions_once_however_many_changes 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['agents --js...gents --json'] == ['agents --json']
    1 failed in 0.67s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_no_claude_leaves_sweep_as_it_was 2>&1 | grep -E "^E  .*(assert|Error)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'next': 'gate', 'round': 1, 'owed': 'supervisor', ...}
    E       assert ('none' is None)
    1 failed in 0.48s

### Call 25

Command:
    git diff --stat && uv run --group dev pytest -q -n 4 tests/test_factory_sweep.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
     plugins/factory/scripts/factory.py |  75 +++++++++++++++++++-
     pyproject.toml                     |   1 +
     tests/conftest.py                  |  11 +++
     tests/test_factory_sweep.py        | 136 ++++++++++++++++++++++++++++++++++++-
     4 files changed, 220 insertions(+), 3 deletions(-)
    ................................                                         [100%]
    32 passed in 6.37s

### Call 26

Command:
    grep -n "seed_spec_prompt\|def cmd_seed_spec\|13894" plugins/factory/scripts/factory.py | head -3; grep -rn "one place it runs" plugins docs AGENTS.md README.md | cut -c1-160
Exit: 0
Stages: 0 0
Output:
    13871:def seed_spec_prompt(main: Path, folder: Path, words: str | None, recheck: bool) -> str:
    13892:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    13965:        argv = ["claude", "-p", seed_spec_prompt(main, folder, words, recheck)]
    plugins/factory/README.md:1956:(`agent`, the one place it runs `claude` for a session); an approved spec draft copied into `spec.md` byte for
    AGENTS.md:335:`claude agents --json` (`live_sessions()`), and `_run_check()` the one place it runs a host's command, but for `open-seed`'s

### Call 27

Command:
    sed -n 331,338p AGENTS.md
Exit: 0
Output:
    records alone are read in `scripts/run_records.py`, which both load. Agents that judge have no
    Write; only the builder and the resolver edit, no agent commits, and no agent but the builder runs
    `checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent` is the one place it
    runs a `claude` session, the only other runs the read-only `claude --version` and `sweep`'s
    `claude agents --json` (`live_sessions()`), and `_run_check()` the one place it runs a host's command, but for `open-seed`'s
    `worktree_setup`, `shots`' `[ui]` commands and `land-check`'s `[land] probe`, whose `SDLC-PROBE:`
    line is a signal alone. Every child gets `child_env()`, built on `host_env()`, and every git call
    `git_env()`. `landing.py` is the one place it commits, through `sdlc`'s own `ship` and `close`,

### Call 28

Command:
    python3 - <<'EOF'
    p='docs/FEATURES.md'
    s=open(p).read()
    old="stalled when the step is the supervisor's, nothing runs and it has been idle more than ten minutes. The build skill reads it after a context summary."
    assert old in s
    s=s.replace(old, "stalled when the step is the supervisor's, nothing runs and it has been idle more than ten minutes. Beside them, the change's live agent session from one `claude agents --json` a sweep, and a `disagree` line where the lock and the session differ, which the supervisor tells the person and which never votes. The build skill reads it after a context summary.")
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_skills.py tests/test_windows.py tests/test_nothing_local.py tests/test_stage_lifecycle.py tests/test_modules.py tests/test_factory_sweep.py 2>&1 | tail -3; uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_sweep.py tests/conftest.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_sweep.py tests/conftest.py
Exit: 0
Output:
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    2 failed, 1379 passed in 32.53s
    All checks passed!
    3 files already formatted
    [This command modified 1 file you've previously read: docs/FEATURES.md. Call Read before editing.]

### Call 29

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets 2>&1 | grep -E "^E " | head -8; grep -n "_BUDGET\|budget" tests/test_skills.py | head
Exit: 0
Stages: 0 0
Output:
    E           AssertionError: sdlc-factory:build's SKILL.md is 31721 bytes, past its 31500
    E           assert 31721 <= 31500
    261:    # Each is a budget or a gate, and letting the model trigger one on its own defeats the point
    1715:def test_setup_s_skill_stays_under_its_budget() -> None:
    1876:def test_ship_s_skill_stays_under_its_budget() -> None:
    1878:    210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
    1887:FACTORY_BUDGETS = {"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}
    1890:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    1895:    for name, ceiling in FACTORY_BUDGETS.items():
    1901:ORIENTING_BUDGET = 6_000
    1902:BUILD_SKILL_BUDGET = 62_500
    1905:def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:

### Call 30

Command:
    wc -c plugins/factory/skills/build/SKILL.md; uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_skills.py 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
       31541 plugins/factory/skills/build/SKILL.md
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    2 failed, 695 passed in 14.48s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | grep -E "^E |FAILED" | head -6; sed -n 312,322p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    E       assert [338] == []
    E
    E         Left contains one more item: 338
    E         Use -v to get more diff
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...

    Run every `agent`, `gate` and `precheck` call below with `run_in_background`; when it exits, read
    its JSON and take the next step for that change. A `note` in it is said to the person once, and
    stops nothing. A `problem` or a refusal is a stop, reported for that change alone.

    **After a context summary, and before answering "what's next",** read the sweep: an exit you
    were woken for may have been summarised away, and nothing else would take its step.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep
    ```

### Call 32

Command:
    sed -n 336,342p AGENTS.md
Exit: 0
Output:
    command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]` commands and `land-check`'s
    `[land] probe`, whose `SDLC-PROBE:` line is a signal alone. Every child gets `child_env()`, built
    on `host_env()`, and every git call `git_env()`. `landing.py` is the one place it commits, through `sdlc`'s own `ship` and `close`,
    but for `tune --commit`, which commits `.sdlc/factory.toml` alone through `sdlc`'s own
    `setup-commit`, behind `/sdlc-factory:tune`'s yes (616); a batch lands as a train (`train.py`),
    its `train --run` stopped between steps by `--cancel`. No agent edits an approved spec (`move`,
    `amend` and `rewrite`, on the person's answer, are its only edits), and `tell` and `instruct` are

### Call 33

Command:
    wc -c plugins/factory/skills/build/SKILL.md; awk 'length>100{print FILENAME": "FNR}' AGENTS.md; uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_skills.py 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
       31509 plugins/factory/skills/build/SKILL.md
    AGENTS.md: 12
    AGENTS.md: 340
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    2 failed, 695 passed in 14.05s

### Call 34

Command:
    wc -c plugins/factory/skills/build/SKILL.md; awk 'length>100{print FILENAME": "FNR}' AGENTS.md; git diff -U0 AGENTS.md | head -30; uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_skills.py 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    -`worktree_setup`, `shots`' `[ui]` commands and `land-check`'s `[land] probe`, whose `SDLC-PROBE:`
    -line is a signal alone. Every child gets `child_env()`, built on `host_env()`, and every git call
    -`git_env()`. `landing.py` is the one place it commits, through `sdlc`'s own `ship` and `close`,
    -but for `tune --commit`, which commits `.sdlc/factory.toml` alone through `sdlc`'s own
    -`setup-commit`, behind `/sdlc-factory:tune`'s yes (616); a batch lands as a train (`train.py`),
    -its `train --run` stopped between steps by `--cancel`. No agent edits an approved spec (`move`,
    -`amend` and `rewrite`, on the person's answer, are its only edits), and `tell` and `instruct` are
    -refused in an agent's session. A record is a verdict only while the
    +runs a `claude` session, the only other runs the read-only `claude --version` and `sweep`'s
    +`claude agents --json` (`live_sessions()`), and `_run_check()` the one place it runs a host's
    +command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]` commands and `land-check`'s
    +`[land] probe`, whose `SDLC-PROBE:` line is a signal alone. Every child gets `child_env()`, built
    +on `host_env()`, and every git call `git_env()`. `landing.py` is the one place it commits, through
    +`sdlc`'s own `ship` and `close`, but for `tune --commit`, which commits `.sdlc/factory.toml` alone
    +through `sdlc`'s own `setup-commit`, behind `/sdlc-factory:tune`'s yes (616); a batch lands as a
    +train (`train.py`), its `train --run` stopped between steps by `--cancel`. No agent edits an
    +approved spec (`move`, `amend` and `rewrite`, on the person's answer, are its only edits), and
    +`tell` and `instruct` are refused in an agent's session. A record is a verdict only while the
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 696 passed in 14.18s

### Call 35

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 627 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 169.379 tests/test_pull_request.py
    remote-gate-time 2.896 tests/test_push.py
    remote-gate-time 1.064 tests/test_readiness.py
    remote-gate-time 2.667 tests/test_register_edits.py
    remote-gate-time 23.369 tests/test_register_move.py
    remote-gate-time 11.914 tests/test_release_lifecycle.py
    remote-gate-time 3.085 tests/test_release_units.py
    remote-gate-time 6.532 tests/test_resolve.py
    remote-gate-time 2.207 tests/test_ship_rounds.py
    remote-gate-time 18.293 tests/test_stage_lifecycle.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_git_reads.py::test_every_child_process_empties_the_memo - AssertionError: a child process the memo isn't emptied for: ['factory.py:live_sessions']
    Remote gate red (red at gate (1): pytest): run 52070156944
    627-sweep-sees-live-sessions: the remote gate warns: the gate mirror's Actions budget runs out in about 0.5 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

### Call 36

Command:
    grep -n "def test_every_child_process_empties_the_memo" -A40 tests/test_git_reads.py | head -60; grep -n "_claude_version" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    325-
    326-@pytest.mark.portable
    327-def test_a_lock_or_a_wait_empties_the_memo(tmp_path) -> None:
    328-    """385 R3: a lock taken through `_try_lock()` empties the memo, so a tip another process moved
    329-    while it waited is read anew; and every function in the factory's scripts that sleeps empties
    330-    it too."""
    331-    root = _repo(tmp_path)
    332-    fd = os.open(tmp_path / "a.lock", os.O_RDWR | os.O_CREAT, 0o644)
    333-    try:
    334-        with factory.git_memo():
    335-            old = factory._git(root, "rev-parse", "HEAD")
    336-            _git(root, "commit", "-q", "--allow-empty", "-m", "moved")
    337-            assert factory._git(root, "rev-parse", "HEAD") == old, "the memo's, as yet"
    338-            assert factory._try_lock(fd)
    339-            new = factory._git(root, "rev-parse", "HEAD")
    340-            factory._unlock(fd)
    341-    finally:
    342-        os.close(fd)
    9833:def _claude_version() -> tuple[int, ...] | None:
    9990:    version = _claude_version()

### Call 37

Command:
    grep -n "NO_REF_MOVES" -A3 tests/test_git_reads.py | head -12; grep -n "_claude_version\")" -B1 -A2 tests/test_git_reads.py
Exit: 0
Output:
    204:NO_REF_MOVES = {
    205-    ("factory.py", "_claude_version"): "`claude --version` prints a number",
    206-    ("factory.py", "_shell_parses"): "`<shell> -n` reads an agent's command and runs nothing",
    207-    ("machine_pool.py", "memory_pressure"): "the platform's memory-pressure reader, no git",
    --
    304:    but the memo's runners and those `NO_REF_MOVES` names with the reason its process can't move
    305-    a ref; each of those still starts one."""
    306-    functions = _functions()
    307-    starts = {"subprocess.run", "subprocess.Popen"}
    --
    313:        and (file, name) not in RUNNERS | set(NO_REF_MOVES)
    314-    ]
    204-NO_REF_MOVES = {
    205:    ("factory.py", "_claude_version"): "`claude --version` prints a number",
    206-    ("factory.py", "_shell_parses"): "`<shell> -n` reads an agent's command and runs nothing",
    207-    ("machine_pool.py", "memory_pressure"): "the platform's memory-pressure reader, no git",

### Call 38

Command:
    uv run --group dev pytest -q tests/test_git_reads.py 2>&1 | tail -1; uv run --group dev ruff format --check tests/test_git_reads.py
Exit: 0
Output:
    17 passed in 3.20s
    1 file already formatted

### Call 39

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 627 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    627-sweep-sees-live-sessions: the remote gate warns: the gate mirror's Actions budget runs out in about 0.4 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

### Call 40

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_sweep.py tests/test_git_reads.py tests/test_stalled.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 78%]
    ....................                                                     [100%]
    92 passed in 7.72s

### Call 41

Command:
    git grep -n "factory.py sweep\|(\`sweep\`" -- README.md docs plugins/factory/README.md
Exit: 0
Output:
    docs/FEATURES.md:92:- **`sweep`**: `factory.py sweep`, the read-only reading of each factory change at `stage: build`: the step its supervisor would take now, whose step that is, whether an `agent`, `gate`, `check` or `precheck` is running
    plugins/factory/README.md:1960:(`sweep`, read-only, from `runs/owed.md` and the busy locks, which the build skill reads after a

