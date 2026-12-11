# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8869819a-b087-47a7-a84e-8d5af2df34d1
Task: build

### Call 1

Command:
    ls .sdlc/work/334-pin-git-call-overrides && cat .sdlc/work/334-pin-git-call-overrides/*.md && git log --oneline -3 && git status --short
Exit: 0
Output:
    Tests only, in `tests/test_modules.py` beside `test_each_git_call_keeps_its_overrides`, and the
    `GIT_EDITOR` setting in the tests that already drive rebases.

    1. Pin each override where it is passed, not only where it is set: extend the static test with a
       table, function by function (`landing._rebase_settling`, `landing.cmd_resolve`, `sdlc._go_on`'s
       callers, `sdlc._fetch_notes`, `updates`' `ls-remote` call, `sdlc._base_tree`, the push), of the
       `env=` expression each git call there passes and the override dict that reaches `git_env()`,
       read from the AST, and fail when a row's call passes nothing, `{}`, or a dict missing its key.
    2. Where the static form can't follow the value (a variable passed through), add a behavioural
       check instead, as 333's R6 test does: monkeypatch `subprocess.run` to record `env`, call the
       function on a scratch repo, and assert the recorded env holds the override.
    3. In the resolve and train tests that run `rebase --continue` for real (`tests/test_resolve.py`,
       `tests/test_train.py`), set `GIT_EDITOR=false` in the test's environment (monkeypatch), so the
       call's own `GIT_EDITOR=true` is what lets the rebase finish.
    4. Check each new assertion can fail: drop the override at each site in turn, run the test, see it
       go red, then put the override back. Record which site each test caught in the change's notes.
    0646c0dc File 2026-12-11-4
    fe3548bb Release 1.14.1
    d6a9a742 Close 333-git-hooks-without-plugin-env
    ?? .sdlc/work/334-pin-git-call-overrides/

### Call 2

Command:
    grep -n "test_each_git_call_keeps_its_overrides" -A80 tests/test_modules.py | head -150
Exit: 0
Output:
    1136-    "BUILD_RE", "SECONDS_RE", "WAITED_RE", "DEPTH_RE", "TRAIN_GATE_RE", "SCOPE_RE",
    1137-    # constants and paths
    1138-    "REASON_KINDS", "DECIDED", "SETTLED", "STOPPED", "STEP", "LAND_STEP", "LAND_STOPS",
    1139-    "LAND_STEPS", "AGENT_TIMEOUT", "RECONSIDER", "VERIFIED", "COSTS", "LAND_TIMES", "PAUSES",
    1140-    "REVIEWERS", "OPEN_BOX", "NO_DECISION", "GARBLED_LEDGER", "HAND_GATE", "CLONE_MARK",
    1141-    "HOME_MARK", "TMP_MARK", "USER_MARK", "TERM_MARK", "DEFUSE", "TERMS_FILE", "DECISION_FILE",
    1142-    "LEDGER_FILE", "BUILDER_SESSIONS", "SESSIONS", "ARCHIVE_RE", "MENDED", "KEPT_ANSWER",
    1143-    "CONFIRMED", "SUPERSEDED", "LOOK_SEEN", "PURPOSES", "WASTE", "EJECTIONS", "PARTS",
    1144-    "LAND_TRAIN", "LAND_ACCEPT", "SPEC_SESSIONS", "SPEC_DRAFT",
    1145-    # 245: autopilot's run, as the board's band reads it.
    1146-    "AUTOPILOT_STATE", "AUTOPILOT_RUN_LOCK", "AUTOPILOT_FILES", "review_debt", "change_risk",
    1147-    "autopilot_state",
    1148-    # readers
    1149-    "opening", "no_verdict", "read_stop", "read_land_stop", "landing", "first_build",
    1150-    "upgraded_build", "newest_round", "reasons", "reading", "read_step", "read_land_step",
    1151-    "read_land_times", "cost", "card_reading", "reviewed", "builder_started", "run_counts",
    1152-    "session_roles", "session_models", "gate_kind", "gate_seconds", "gate_attempts", "_login",
    1153-    "_terms", "placeholders", "timed_rows", "land_sinces", "autonomy_counts", "spend_rows",
    1154-    "read_gate_attempts", "resolved_files", "pipeline_counts", "specifying",
    1155-    # 180: the overrides retro reads, and core's reader of a fix asked at landing.

### Call 3

Command:
    grep -n "GIT_EDITOR\|GIT_TERMINAL_PROMPT\|GIT_LFS_SKIP\|GIT_INDEX_FILE\|def git_env\|def _go_on\|_go_on(\|def _fetch_notes\|def _base_tree\|def _rebase_settling\|def cmd_resolve\|def _push\b\|def _push(" scripts/*.py plugins/factory/scripts/*.py
Exit: 0
Output:
    scripts/closing.py:1408:def _push(home: Path, remote: str, ref: str) -> str | None:
    scripts/closing.py:1415:        errors="replace", stdin=subprocess.DEVNULL, env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),
    scripts/updates.py:64:            env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),
    plugins/factory/scripts/landing.py:2184:                env={"GIT_EDITOR": "true"},
    plugins/factory/scripts/landing.py:3725:def _rebase_settling(
    plugins/factory/scripts/landing.py:3835:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:
    plugins/factory/scripts/landing.py:3876:    env = {"GIT_EDITOR": "true"}
    scripts/sdlc.py:889:def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
    scripts/sdlc.py:892:    `GIT_EDITOR`, `GIT_TERMINAL_PROMPT`, `GIT_INDEX_FILE`) laid on top. A new dict each call,
    scripts/sdlc.py:4543:def _base_tree(home: Path, commit: str) -> Iterator[Path | None]:
    scripts/sdlc.py:4555:        env = {"GIT_INDEX_FILE": str(tmp / "index"), "GIT_LFS_SKIP_SMUDGE": "1"}
    scripts/sdlc.py:6014:def _go_on(tree: Path, over: dict) -> subprocess.CompletedProcess:
    scripts/sdlc.py:6033:def cmd_resolve(root: Path, ident: str | None, mode: str = "start") -> int:
    scripts/sdlc.py:6077:    env = {"GIT_EDITOR": "true"}
    scripts/sdlc.py:6108:            done = _go_on(tree, env)
    scripts/sdlc.py:6135:        done = _go_on(tree, env)
    scripts/sdlc.py:8000:def _fetch_notes(home: Path, remote: str) -> str | None:
    scripts/sdlc.py:8011:        env=git_env({"GIT_TERMINAL_PROMPT": "0"}),
    plugins/factory/scripts/factory.py:679:def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
    plugins/factory/scripts/factory.py:682:    `GIT_EDITOR`, `GIT_TERMINAL_PROMPT`, `GIT_INDEX_FILE`) laid on top. A new dict each call,

### Call 4

Command:
    grep -n "GIT_OVERRIDES\|GIT_ENV_GIVEN\|GIT_FORWARDERS" -A16 tests/test_modules.py | sed -n 1,80p; sed -n 2165,2200p plugins/factory/scripts/landing.py; sed -n 3725,3780p plugins/factory/scripts/landing.py; sed -n 3870,3920p plugins/factory/scripts/landing.py
Exit: 0
Output:
                         "head": (factory._git(root, "rev-parse", "HEAD") or "")[:12]})  # fmt: skip
        if onto is not None:
            state, mine = named
            if not mine.get("on"):
                return factory.emit(
                    {"refusals": [f"{folder.name} isn't committed yet: run land first"]}, 1
                )
            if factory._rebasing(root):
                return factory.emit({"refusals": ["a rebase is under way: resolve --continue"]}, 1)
            num = folder.name.split("-")[0]
            if why := _amend_record(root, folder):
                return _land_refused(root, folder, {}, why, _amend_plain(why, num))
            head = factory._git(root, "rev-parse", "HEAD") or ""
            if mine["on"] == onto:
                _fresh_round(folder, mine)
                mine["stacked"], mine["stacking"] = head, None
                write_train(root, state)
                return factory.emit({"change": folder.name, "state": "current", "head": head[:12]})
            (folder / "reviews" / f"land-{factory.land_round(folder) + 1}").mkdir(
                parents=True, exist_ok=True

### Call 5

Command:
    grep -n "env\b\|env)" plugins/factory/scripts/landing.py | sed -n '/^38[0-9][0-9]\|^39[0-9][0-9]\|^40[0-9][0-9]/p'; grep -n "def _git_run" -A20 plugins/factory/scripts/landing.py; sed -n 880,905p scripts/sdlc.py; grep -n "def _git_env" -A15 scripts/sdlc.py; sed -n 4543,4580p scripts/sdlc.py; sed -n 6014,6032p scripts/sdlc.py; sed -n 6075,6140p scripts/sdlc.py; sed -n 8000,8015p scripts/sdlc.py; sed -n 50,75p scripts/updates.py; sed -n 1405,1420p scripts/closing.py
Exit: 0
Output:
            return None, f"git ls-remote exited {out.returncode}" + (f": {said}" if said else "")
        tags = [m[1] for ln in out.stdout.splitlines() if (m := RELEASE_TAG_RE.match(ln.split()[-1]))]
        if not tags:
            return None, f"no X.Y.Z tag at {source}"
        return max(tags, key=sdlc._semver), None
        )


    def _push(home: Path, remote: str, ref: str) -> str | None:
        """Push one ref; why not, or None. The plugin's only push, called by publish, and by close and
        release when `git.push` names them. Never --force: a remote that has moved refuses, and that
        refusal is the answer. It never asks: no terminal prompt for credentials and stdin closed, so a
        remote that wants a password fails at once and is reported, rather than waiting on nobody."""
        made = subprocess.run(
            ["git", "-C", str(home), "push", "-q", remote, ref], capture_output=True, encoding="utf-8",
            errors="replace", stdin=subprocess.DEVNULL, env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),
        )  # fmt: skip
        if made.returncode == 0:
            return None
        return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"

### Call 6

Command:
    awk 'NR>=3835 && NR<=4100 && /env/ {print NR": "$0}' plugins/factory/scripts/landing.py; sed -n 1895,1900p plugins/factory/scripts/landing.py
Exit: 0
Output:
    3876:     env = {"GIT_EDITOR": "true"}
    3892:         done, files = _rebase_settling(root, tip, upstream, env)
    3924:         done, files = _rebase_settling(root, onto, mine["on"], env)
    4082:     done = _git_run(root, ["rebase", "--continue"], env=env)
        return subprocess.run(
            ["git", "-C", str(root), *args], input=input, capture_output=True, encoding="utf-8",
            env=factory.git_env(env),
        )  # fmt: skip

### Call 7

Command:
    grep -n "git_env(" scripts/*.py scripts/trackers/*.py plugins/factory/scripts/*.py | grep -v "def git_env"; grep -n "_go_on(\|_rebase_settling(\|_git_env(" scripts/*.py plugins/factory/scripts/*.py | grep -v "def "
Exit: 0
Output:
    scripts/sdlc.py:6340:            encoding="utf-8", check=True, env=git_env(),
    scripts/sdlc.py:6419:                    capture_output=True, check=True, env=git_env(),
    scripts/sdlc.py:7666:        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", env=git_env()
    scripts/sdlc.py:8011:        env=git_env({"GIT_TERMINAL_PROMPT": "0"}),
    scripts/sdlc.py:9497:            ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8", env=git_env()
    plugins/factory/scripts/autopilot.py:1338:        capture_output=True, encoding="utf-8", env=factory.git_env(),
    plugins/factory/scripts/factory.py:594:            env=git_env(),
    plugins/factory/scripts/factory.py:4936:        env=git_env(),
    plugins/factory/scripts/factory.py:5738:    this doesn't reach: git and its hooks, which get `git_env()` (333), and `sdlc.py`. Never
    plugins/factory/scripts/factory.py:8923:            capture_output=True, encoding="utf-8", check=True, env=git_env(),
    plugins/factory/scripts/factory.py:8963:            capture_output=True, encoding="utf-8", check=True, env=git_env(),
    plugins/factory/scripts/landing.py:1885:    shell, in `factory.git_env()`'s environment with `env`'s values over it (333). A command
    plugins/factory/scripts/landing.py:1893:            ["git", "-C", str(root), *args], capture_output=True, env=factory.git_env(env)
    plugins/factory/scripts/landing.py:1897:        env=factory.git_env(env),
    plugins/factory/scripts/landing.py:3846:    `stacked` or `conflict`. Either way `.sdlc/last-id` settles itself (`_rebase_settling()`).
    plugins/factory/scripts/landing.py:3892:        done, files = _rebase_settling(root, tip, upstream, env)
    plugins/factory/scripts/landing.py:3924:        done, files = _rebase_settling(root, onto, mine["on"], env)
    scripts/sdlc.py:4556:        made = _git_env(home, env, "read-tree", commit) is not None and _git_env(
    scripts/sdlc.py:6108:            done = _go_on(tree, env)
    scripts/sdlc.py:6135:        done = _go_on(tree, env)

### Call 8

Command:
    ls tests | head -100; grep -ln "resolve" tests/*.py; grep -n "GIT_EDITOR" tests/*.py; env | grep GIT_
Exit: 0
Output:
    tests/test_upstream.py
    tests/test_ship_marker.py
    tests/test_update.py
    tests/test_surface.py
    tests/test_train.py
    tests/train_driver.py
    tests/test_work_folder.py
    tests/test_windows.py
    tests/test_modules.py:1053:    ("sdlc.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    tests/test_modules.py:1060:    ("landing.py", "_land_close_step"): ["{'GIT_EDITOR': 'true'}"],
    tests/test_modules.py:1061:    ("landing.py", "cmd_resolve"): ["{'GIT_EDITOR': 'true'}"],
    tests/test_modules.py:1076:    """333 R4: `GIT_EDITOR` for resolve's and the landing's rebases, `GIT_TERMINAL_PROMPT` for
    tests/test_land.py:5533:    editor = {"GIT_EDITOR": "true"}
    tests/test_land.py:5537:    assert seen[0][1]["GIT_EDITOR"] == "true"
    tests/test_windows.py:723:    monkeypatch.setenv("GIT_EDITOR", "vi")
    tests/test_windows.py:728:    assert (plain["GIT_DIR"], plain["HOME"], plain["GIT_EDITOR"]) == ("/r/.git", "/h", "vi")
    tests/test_windows.py:730:    over = sdlc.git_env({"GIT_EDITOR": "true"})
    tests/test_windows.py:731:    assert over["GIT_EDITOR"] == "true" and over["PATH"] == plain["PATH"]
    tests/test_train.py:4225:    editor = {**os.environ, "GIT_EDITOR": "true"}
    GIT_EDITOR=true

### Call 9

Command:
    sed -n 4210,4240p tests/test_train.py; sed -n 5520,5540p tests/test_land.py; head -60 tests/test_resolve.py; grep -n "def run\b\|def run(\|subprocess\|environ\|monkeypatch" tests/test_resolve.py | head -30; grep -n "GIT_\|environ\|def _env\|setenv" tests/conftest.py tests/factory_helpers.py | head -30
Exit: 0
Output:
    tests/conftest.py:43:    monkeypatch.setenv("SDLC_NO_MEMORY_READING", "1")
    tests/conftest.py:53:path = os.environ["FAKE_GH_STATE"]
    tests/conftest.py:54:fail = os.environ.get("FAKE_GH_FAIL", "")
    tests/conftest.py:55:start = int(os.environ.get("FAKE_GH_START", "0"))
    tests/conftest.py:86:    who = os.environ.get("FAKE_GH_USER", "me")
    tests/conftest.py:109:flag = os.environ.get("FAKE_GH_FAIL_FLAG", "")
    tests/conftest.py:119:    time.sleep(float(os.environ.get("FAKE_GH_SLEEP") or 0))
    tests/conftest.py:125:    done(1 if os.environ.get("FAKE_GH_NOAUTH") else 0, out="token")
    tests/conftest.py:127:    done(out=os.environ.get("FAKE_GH_USER", "me"))
    tests/conftest.py:139:        name = os.environ.get("FAKE_GH_DEFAULT", "main")
    tests/conftest.py:235:    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    tests/conftest.py:236:    monkeypatch.setenv("FAKE_GH_STATE", str(state))
    tests/conftest.py:278:with open(os.environ["FAKE_CLAUDE_LOG"], "a", encoding="utf-8") as f:
    tests/conftest.py:280:code = int(os.environ.get("FAKE_CLAUDE_EXIT", "0"))
    tests/conftest.py:281:replies = json.loads(os.environ.get("FAKE_CLAUDE_REPLIES") or "null")
    tests/conftest.py:282:replies = replies or [os.environ.get("FAKE_CLAUDE_REPLY", "")]
    tests/conftest.py:283:figures = json.loads(os.environ.get("FAKE_CLAUDE_FIGURES", "{}"))
    tests/conftest.py:304:    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    tests/conftest.py:305:    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    tests/conftest.py:306:    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")

### Call 10

Command:
    grep -ln '"resolve", "--continue"\|"--continue"\|resolve --continue\|"resolve",' tests/*.py; grep -n '"--continue"' tests/*.py | head -30
Exit: 0
Output:
    tests/test_board.py
    tests/test_factory_agent.py
    tests/test_land.py
    tests/test_prompts.py
    tests/test_resolve.py
    tests/test_retro.py
    tests/test_ship_marker.py
    tests/test_train.py
    tests/test_skills.py
    tests/train_driver.py
    tests/test_land.py:3410:    assert code == 1 and "--onto" in out["refusals"][0] and "--continue" in out["refusals"][0]
    tests/test_land.py:3412:    for args in (["resolve", "001"], ["resolve", "001", "--onto", "main", "--continue"]):
    tests/test_land.py:5534:    factory.landing._git_run(tmp_path, ["rebase", "--continue"], env=editor)
    tests/test_resolve.py:107:    done = _json(_run(tree, "resolve", "001", "--continue"))
    tests/test_resolve.py:202:    done = _json(_run(tree, "resolve", "001", "--continue"))
    tests/test_ship_marker.py:97:    (["resolve", "001", "--continue"], "rebase"),
    tests/test_train.py:1220:        [["resolve", "002-b", "--continue"]]
    tests/test_train.py:4263:        done = run(root, ["rebase", "--continue"], env=editor)

### Call 11

Command:
    grep -n "cmd_resolve\|\"continue\"\|'continue'" tests/*.py | head -30; sed -n 1200,1230p tests/test_train.py; grep -n "continue\|environ" tests/train_driver.py | head
Exit: 0
Output:
        }
        groups, stop = factory.landing._run_plan(tmp_path, reading)
        assert stop is None and [[argv for argv, _ in g] for g in groups] == [
            [["resolve", "002-b", "--continue"]]
        ]
        groups, _ = factory.landing._run_plan(tmp_path, {**reading, "replayed": False})
        assert [g[0][0][0] for g in groups] == ["agent", "resolve"]


    @needs_uv
    def test_a_train_conflict_goes_to_the_resolver_with_every_change(tmp_path, capsys, monkeypatch):
        """R3 (147), 149 R1-R3, R9, R10: the conflict goes to the resolver as `train-resolve`, a fresh
        session whose prompt names every change in the train, its spec (`spec.md`, or `intent.md` at
        Tier 1) and its diff; its session id and cost land under `resolver`, the builder's records
    131:            # A replayed resolution (289 R6) is already written: only `--continue` runs.
    246:plan = json.loads(Path(os.environ["TRAIN_AGENTS"]).read_text(encoding="utf-8"))
    249:markers = [n for n in ("SDLC_FACTORY_AUTOPILOT_RUN", "SDLC_FACTORY_TRAIN_RUN") if n in os.environ]
    250:log = Path(os.environ["TRAIN_AGENTS_LOG"])
    269:with open(os.environ["TRAIN_AGENTS_LOG"], "a", encoding="utf-8") as f:
    304:    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")

### Call 12

Command:
    sed -n 1,60p tests/test_modules.py | grep -n "import\|def _tree" ; grep -n "^def _tree" -A6 tests/test_modules.py; head -50 tests/test_train.py | grep -n "import\|pytestmark\|fixture"; grep -n "autouse" tests/test_train.py tests/test_resolve.py tests/conftest.py
Exit: 0
Output:
    15:import inspect
    16:import json
    17:import os
    18:import re
    19:import shutil
    20:import signal
    21:import subprocess
    22:import sys
    23:import threading
    24:import time
    25:from datetime import UTC, datetime
    26:from pathlib import Path
    28:import pytest
    29:from factory_helpers import _recorded, git_calls, said_calls
    30:from train_driver import DRIVER_STEPS, asked, drive_train, fake_claude, verdict, verified
    31:from uv_run import uv_script
    37:    spec = importlib.util.spec_from_file_location(name, path)
    38:    mod = importlib.util.module_from_spec(spec)
    tests/conftest.py:14:@pytest.fixture(autouse=True)
    tests/conftest.py:33:@pytest.fixture(autouse=True)

### Call 13

Command:
    uv run --group dev pytest tests/test_modules.py::test_each_override_is_passed_where_it_is_set -q 2>&1 | tail -30
Exit: 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 30ms
    .                                                                        [100%]
    1 passed in 0.40s

### Call 14

Command:
    mkdir -p /tmp/sdlc334 && cat > /tmp/sdlc334/mutate.py <<'EOF'
    """Drop each override in turn, run the named tests, restore. argv[1:]: the test ids."""
    import subprocess, sys
    from pathlib import Path

    L = "plugins/factory/scripts/landing.py"
    S = "scripts/sdlc.py"
    M = [
        ("landing _rebase_settling onto", L, '["rebase", "-q", "--onto", onto, upstream], env=env)', '["rebase", "-q", "--onto", onto, upstream])'),
        ("landing _rebase_settling continue", L, '        done = _git_run(root, ["rebase", "--continue"], env=env)\n        _settle_counter(root)', '        done = _git_run(root, ["rebase", "--continue"])\n        _settle_counter(root)'),
        ("landing cmd_resolve continue", L, '    done = _git_run(root, ["rebase", "--continue"], env=env)\n', '    done = _git_run(root, ["rebase", "--continue"], env={})\n'),
        ("landing cmd_resolve rebase_settling", L, '_rebase_settling(root, tip, upstream, env)', '_rebase_settling(root, tip, upstream, {})'),
        ("landing cmd_resolve env emptied", L, '    env = {"GIT_EDITOR": "true"}\n    named = train_names', '    env = {"GIT_EDITOR": "true"}\n    env.clear()\n    named = train_names'),
        ("landing _land_close_step", L, 'env={"GIT_EDITOR": "true"},', 'env={},'),
        ("landing _git_run", L, '    return subprocess.run(\n        ["git", "-C", str(root), *args], input=input, capture_output=True, encoding="utf-8",\n        env=factory.git_env(env),', '    return subprocess.run(\n        ["git", "-C", str(root), *args], input=input, capture_output=True, encoding="utf-8",\n        env=factory.git_env(),'),
        ("sdlc _go_on caller", S, '            done = _go_on(tree, env)', '            done = _go_on(tree, {})'),
        ("sdlc _go_on", S, 'env=git_env(over))', 'env=git_env())'),
        ("sdlc _fetch_notes", S, '        env=git_env({"GIT_TERMINAL_PROMPT": "0"}),', '        env=git_env(),'),
        ("sdlc _base_tree lfs", S, ', "GIT_LFS_SKIP_SMUDGE": "1"}', '}'),
        ("sdlc _base_tree emptied", S, '        made = _git_env(home, env, "read-tree"', '        env = {}\n        made = _git_env(home, env, "read-tree"'),
        ("sdlc _git_env", S, '            env=git_env(env),', '            env=git_env(),'),
        ("updates ls-remote", "scripts/updates.py", 'env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),', 'env=sdlc.git_env(),'),
        ("closing _push", "scripts/closing.py", 'env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),', 'env=sdlc.git_env(),'),
    ]
    for name, path, old, new in M:
        p = Path(path)
        text = p.read_text(encoding="utf-8")
        assert text.count(old) == 1, (name, text.count(old))
        p.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
        try:
            done = subprocess.run(["uv", "run", "--quiet", "--group", "dev", "pytest", "-q", "-p", "no:cacheprovider", *sys.argv[1:]], capture_output=True, encoding="utf-8")
            last = done.stdout.strip().splitlines()[-1]
            print(f"{'RED ' if done.returncode else 'GREEN'} {name}: {last}")
        finally:
            p.write_text(text, encoding="utf-8", newline="\n")
    EOF
    cd <path-to-clone>/.claude/worktrees/334-pin-git-call-overrides && python3 /tmp/sdlc334/mutate.py tests/test_modules.py::test_each_override_is_passed_where_it_is_set; git status --short
Exit: 0
Output:
    RED  landing _rebase_settling onto: 1 failed in 0.38s
    RED  landing _rebase_settling continue: 1 failed in 0.39s
    Traceback (most recent call last):
      File "/tmp/sdlc334/mutate.py", line 27, in <module>
        assert text.count(old) == 1, (name, text.count(old))
               ^^^^^^^^^^^^^^^^^^^^
    AssertionError: ('landing cmd_resolve continue', 2)
     M tests/test_modules.py
    ?? .sdlc/work/334-pin-git-call-overrides/

### Call 15

Command:
    sed -n 4076,4086p plugins/factory/scripts/landing.py
Exit: 0
Output:
        # The agent's resolve run added its cost line to this tracked file mid-rebase: the change's
        # own record, so it goes into the rebased commit, or `--continue` refuses on it.
        # So did the agent's step, `resolve`, in the landing's step record.
        for record in own:
            if (folder / record).is_file():
                factory._git(root, "add", "--", (folder / record).relative_to(root).as_posix())
        done = _git_run(root, ["rebase", "--continue"], env=env)
        if named is not None:
            named[1].pop("conflict", None)
            named[1].pop("replayed", None)
        if done.returncode:

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("/tmp/sdlc334/mutate.py")
    t = p.read_text()
    t = t.replace("""'    done = _git_run(root, ["rebase", "--continue"], env=env)\\n', '    done = _git_run(root, ["rebase", "--continue"], env={})\\n'""",
     """'    done = _git_run(root, ["rebase", "--continue"], env=env)\\n    if named', '    done = _git_run(root, ["rebase", "--continue"], env={})\\n    if named'""")
    p.write_text(t)
    EOF
    python3 /tmp/sdlc334/mutate.py tests/test_modules.py::test_each_override_is_passed_where_it_is_set; git status --short
Exit: 0
Output:
    RED  landing _rebase_settling onto: 1 failed in 0.38s
    RED  landing _rebase_settling continue: 1 failed in 0.38s
    RED  landing cmd_resolve continue: 1 failed in 0.39s
    RED  landing cmd_resolve rebase_settling: 1 failed in 0.39s
    RED  landing cmd_resolve env emptied: 1 failed in 0.38s
    RED  landing _land_close_step: 1 failed in 0.40s
    RED  landing _git_run: 1 failed in 0.39s
    RED  sdlc _go_on caller: 1 failed in 0.39s
    RED  sdlc _go_on: 1 failed in 0.39s
    RED  sdlc _fetch_notes: 1 failed in 0.39s
    RED  sdlc _base_tree lfs: 1 failed in 0.38s
    RED  sdlc _base_tree emptied: 1 failed in 0.37s
    RED  sdlc _git_env: 1 failed in 0.37s
    RED  updates ls-remote: 1 failed in 0.36s
    RED  closing _push: 1 failed in 0.36s
     M tests/test_modules.py
    ?? .sdlc/work/334-pin-git-call-overrides/

### Call 17

Command:
    python3 /tmp/sdlc334/mutate.py tests/test_modules.py::test_each_git_call_keeps_its_overrides; git status --short
Exit: 0
Output:
    GREEN landing _rebase_settling onto: 1 passed in 0.37s
    GREEN landing _rebase_settling continue: 1 passed in 0.37s
    GREEN landing cmd_resolve continue: 1 passed in 0.37s
    GREEN landing cmd_resolve rebase_settling: 1 passed in 0.37s
    GREEN landing cmd_resolve env emptied: 1 passed in 0.37s
    RED  landing _land_close_step: 1 failed in 0.38s
    RED  landing _git_run: 1 failed in 0.40s
    GREEN sdlc _go_on caller: 1 passed in 0.37s
    RED  sdlc _go_on: 1 failed in 0.38s
    RED  sdlc _fetch_notes: 1 failed in 0.37s
    RED  sdlc _base_tree lfs: 1 failed in 0.37s
    GREEN sdlc _base_tree emptied: 1 passed in 0.35s
    RED  sdlc _git_env: 1 failed in 0.37s
    RED  updates ls-remote: 1 failed in 0.39s
    RED  closing _push: 1 failed in 0.39s
     M tests/test_modules.py
    ?? .sdlc/work/334-pin-git-call-overrides/

### Call 18

Command:
    sed -n 28,36p tests/test_resolve.py; sed -n 32,75p tests/test_train.py
Exit: 0
Output:
        )
        return out.stdout.strip()


    def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
        capsys.readouterr()
        code = fn(*args, **kwargs)
        return code, json.loads(capsys.readouterr().out)


    # ---------------------------------------------------------------- close's lock (R12–R15)


    def _plain_repo(tmp_path: Path) -> Path:
        """A repo with a register, its changes made by `sdlc.py new` in process: no `uv`."""
        root = tmp_path / "repo"
        root.mkdir()
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / INBOX).write_text(REGISTER, encoding="utf-8", newline="\n")

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    fix = '''

    @pytest.fixture(autouse=True)
    def _editor_fails(monkeypatch) -> None:
        """334: an editor that fails, so a rebase that lost its own `GIT_EDITOR=true` fails here
        rather than taking the shell's."""
        monkeypatch.setenv("GIT_EDITOR", "false")
    '''
    p = Path("tests/test_resolve.py"); t = p.read_text()
    old = '    pytest.mark.portable,\n]\n'
    assert t.count(old) == 1
    p.write_text(t.replace(old, old + fix, 1))
    p = Path("tests/test_train.py"); t = p.read_text()
    old = 'REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]\n'
    assert t.count(old) == 1
    p.write_text(t.replace(old, old + fix, 1))
    EOF
    git diff --stat
Exit: 0
Output:
     tests/test_modules.py | 98 +++++++++++++++++++++++++++++++++++++++++++++++++++
     tests/test_resolve.py |  7 ++++
     tests/test_train.py   |  7 ++++
     3 files changed, 112 insertions(+)

### Call 20

Command:
    uv run --group dev pytest -q -n 4 tests/test_resolve.py tests/test_train.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 26%]
    ........................................................................ [ 53%]
    ........................................................................ [ 80%]
    ..............................................s....                      [100%]
    266 passed, 1 skipped in 204.23s (0:03:24)

### Call 21

Command:
    cd /tmp/sdlc334 && python3 - <<'EOF'
    from pathlib import Path
    t = Path("mutate.py").read_text()
    t = t.replace("for name, path, old, new in M:", "import os\nonly = os.environ.get('ONLY', '')\nfor name, path, old, new in M:\n    if only and not any(o in name for o in only.split(',')):\n        continue")
    t = t.replace('"-p", "no:cacheprovider",', '"-p", "no:cacheprovider", "-n", "4",')
    Path("mutate.py").write_text(t)
    EOF
    cd <path-to-clone>/.claude/worktrees/334-pin-git-call-overrides && ONLY="sdlc _go_on" python3 /tmp/sdlc334/mutate.py tests/test_resolve.py; git status --short
Exit: 0
Output:
    GREEN sdlc _go_on caller: 3 passed in 5.28s
    RED  sdlc _go_on: 2 failed, 1 passed in 1.56s
     M tests/test_modules.py
     M tests/test_resolve.py
     M tests/test_train.py
    ?? .sdlc/work/334-pin-git-call-overrides/

### Call 22

Command:
    grep -n "^def test_.*\(conflict\|resolv\|close\|stack\|replay\)" tests/test_train.py | head -40
Exit: 0
Output:
    1166:def test_conflict_stages_keep_each_sides_mode(tmp_path, capsys) -> None:
    1179:def test_a_replay_never_writes_through_a_symlink(tmp_path, capsys, monkeypatch, how) -> None:
    1216:def test_train_run_skips_the_resolver_on_a_replay(tmp_path) -> None:
    1234:def test_a_train_conflict_goes_to_the_resolver_with_every_change(tmp_path, capsys, monkeypatch):
    1303:def test_a_train_conflict_in_a_non_ascii_path_resolves(tmp_path, capsys) -> None:
    1326:def test_train_resolve_runs_no_role_but_the_resolver(tmp_path, capsys, monkeypatch) -> None:
    1345:def test_a_stack_conflicting_on_last_id_too_resolves(tmp_path, capsys) -> None:
    1461:def test_resolve_continue_reads_status_once(tmp_path, capsys, monkeypatch) -> None:
    1491:def test_resolve_continue_refuses_when_status_cant_be_read(tmp_path, capsys, monkeypatch) -> None:
    1528:def test_an_ejected_change_stays_ejected_after_resolve_continue(tmp_path, capsys) -> None:
    1630:def test_a_modify_delete_conflict_reaches_the_resolver_and_lands(
    1769:def test_a_staged_path_the_replayed_commit_doesnt_own_is_refused(tmp_path, capsys, how) -> None:
    1822:def test_resolve_continue_with_no_rebase_under_way_is_refused(tmp_path, capsys) -> None:
    1846:def test_resolve_continue_reads_rebase_head_once(tmp_path, capsys, monkeypatch) -> None:
    1938:def test_a_move_mid_train_re_stacks_the_rest_and_counts_once(tmp_path, capsys) -> None:
    2083:def test_a_change_carrying_the_register_re_stacks_on_a_register_move(tmp_path, capsys) -> None:
    2509:def test_train_run_stops_at_a_resolve_with_no_conflict(tmp_path, capsys, monkeypatch) -> None:
    3480:def test_unchanged_checks_run_as_stacked_without_a_stop(tmp_path, capsys, monkeypatch) -> None:
    3514:def test_checks_failing_as_stacked_pause_as_a_review_ejection(tmp_path, capsys, monkeypatch):
    4569:def test_a_relanded_close_never_commits_a_staged_stray(tmp_path, capsys) -> None:

### Call 23

Command:
    ONLY="landing _rebase_settling continue,landing cmd_resolve continue,landing _land_close_step" python3 /tmp/sdlc334/mutate.py tests/test_train.py -k "conflict or resolv or re_stacks or three_lands or last_id or replay"; git status --short
Exit: 0
Output:
    RED  landing _rebase_settling continue: 3 failed, 24 passed in 42.58s
    RED  landing cmd_resolve continue: 18 failed, 9 passed in 52.81s
    GREEN landing _land_close_step: 27 passed in 91.15s (0:01:31)
     M tests/test_modules.py
     M tests/test_resolve.py
     M tests/test_train.py
    ?? .sdlc/work/334-pin-git-call-overrides/

### Call 24

Command:
    uv run --group dev ruff format tests/test_modules.py tests/test_resolve.py tests/test_train.py && uv run --group dev ruff check tests/test_modules.py tests/test_resolve.py tests/test_train.py && git diff --stat
Exit: 0
Output:
    2 files reformatted, 1 file left unchanged
    All checks passed!
     tests/test_modules.py | 98 +++++++++++++++++++++++++++++++++++++++++++++++++++
     tests/test_resolve.py |  8 +++++
     tests/test_train.py   |  8 +++++
     3 files changed, 114 insertions(+)
    [This command modified 2 files you've previously read: tests/test_train.py, tests/test_resolve.py. Call Read before editing.]

### Call 25

Command:
    git diff tests/test_resolve.py tests/test_train.py
Exit: 0
Output:
     > Every change request, one entry each.
    diff --git a/tests/test_train.py b/tests/test_train.py
    index cb854f6a..7c17b78f 100644
    --- a/tests/test_train.py
    +++ b/tests/test_train.py
    @@ -46,6 +46,14 @@ factory = _load("factory_train", ROOT / "plugins" / "factory" / "scripts" / "fac
     # diff touching README.md, a path outside tests/, calls in (227).
     REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]

    +
    +@pytest.fixture(autouse=True)
    +def _editor_fails(monkeypatch) -> None:
    +    """334: an editor that fails, so a rebase that lost its own `GIT_EDITOR=true` fails here
    +    rather than taking the shell's."""
    +    monkeypatch.setenv("GIT_EDITOR", "false")
    +
    +
     INBOX = ".sdlc/work/inbox.md"
     REGISTER = "# Inbox\n\n> The register.\n\n## [2026-10-01-1] [idea] Keep drafts\n\nThe first.\n"

### Call 26

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_suite_shape.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [ 51%]
    ...................................................................      [100%]
    139 passed in 30.15s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_each_override_is_passed_where_it_is_set tests/test_modules.py::test_each_git_call_keeps_its_overrides
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 1.92s

### Call 28

Command:
    uv run --group dev ruff format --check tests/test_modules.py tests/test_resolve.py tests/test_train.py && uv run --group dev ruff check tests/test_modules.py tests/test_resolve.py tests/test_train.py
Exit: 0
Output:
    3 files already formatted
    All checks passed!

### Call 29

Command:
    uv run --group dev pytest -q -n 4 tests/test_resolve.py tests/test_train.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 26%]
    ........................................................................ [ 53%]
    ........................................................................ [ 80%]
    ..............................................s....                      [100%]
    266 passed, 1 skipped in 333.56s (0:05:33)

