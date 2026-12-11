# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 26f148b9-2f65-444f-9d5f-97d3a113f892
Task: build

### Call 1

Command:
    ls .sdlc/work/333-git-hooks-without-plugin-env/ && cat .sdlc/work/333-git-hooks-without-plugin-env/*.md && git log --oneline -3 && git status --short
Exit: 0
Output:
    - `./check.sh`: ruff clean, ruff format clean, pytest green (the new tests are
      `test_git_env_is_host_env_with_its_overrides`, `test_every_git_call_gets_git_env`,
      `test_the_factory_s_git_calls_get_git_env`, `test_a_git_hook_finds_the_persons_python`, and the
      extended `test_the_copies_of_host_env_are_sdlc_s` and doc test), and
      `claude plugin validate --strict` passes.
    - `uv run --group dev pytest -q -m portable`: the static and unit tests pass, as CI's Windows job
      runs them.
    - `uv run --group dev pytest tests/test_adoption.py::test_a_git_hook_finds_the_persons_python -q`:
      passes. Reverting `_git()`'s or the `Close` loop's `env=` makes it fail, with the log showing a
      `.../uv/...` prefix.
    - **The person's:** on a host whose `pre-commit` (or `pre-push`) hook calls a bare `python` that
      needs the host's packages, run `/sdlc:ship` and `/sdlc:close` through the installed plugin, and
      if `sdlc-factory` is installed, a factory landing. Healthy means the hook runs and passes as it
      does in the person's shell, with no refusal naming the hook.

    77c8a0fd Close 332-host-commands-without-plugin-env
    6de548d6 A host's commands run in the person's environment, not the plugin's own
    82e18623 File 2026-12-11-1
    ?? .sdlc/work/333-git-hooks-without-plugin-env/

### Call 2

Command:
    grep -n "host_env\|def child_env\|take_markers()" scripts/*.py scripts/trackers/*.py plugins/factory/scripts/*.py | head -50; grep -rn "host_env\|child_env" tests/*.py | head -40
Exit: 0
Output:
    tests/test_modules.py:809:# The host's commands and `claude`, each of which must take `child_env()`: the check, the build
    tests/test_modules.py:832:def _given_child_env(call: ast.Call) -> ast.Call | None:
    tests/test_modules.py:833:    """The `child_env()` call `call` passes as `env=`, bare or as `factory.child_env()`, or as the
    tests/test_modules.py:834:    first entry a dict unpacks, values over it (`{**child_env(jobs), **extra}`, 321); None when
    tests/test_modules.py:842:            if isinstance(func, ast.Name) and func.id == "child_env":
    tests/test_modules.py:846:                and func.attr == "child_env"
    tests/test_modules.py:865:def test_every_host_command_gets_child_env() -> None:
    tests/test_modules.py:867:    `child_env()`; and each host command and `claude` takes `child_env()`, so a fifth host
    tests/test_modules.py:874:            env = _given_child_env(call)
    tests/test_modules.py:880:    assert not wrong, f"these start a child without child_env(): {wrong}"
    tests/test_modules.py:881:    assert given >= HOST_CHILDREN, f"no child_env() in {sorted(HOST_CHILDREN - given)}"
    tests/test_modules.py:884:    assert not shared, f"child_env() is given no jobs in {shared}: they take the share"
    tests/test_modules.py:885:    assert not unshared, f"child_env() is given jobs in {unshared}: they take no SDLC_CPUS"
    tests/test_modules.py:893:# R5: the script's re-runs of itself, each building its child's environment from `host_env()`.
    tests/test_modules.py:897:def _given_host_env(call: ast.Call) -> bool:
    tests/test_modules.py:898:    """Whether `call` passes as `env=` a `host_env()` call, bare or as `sdlc.host_env()`, or as
    tests/test_modules.py:906:            if isinstance(func, ast.Name) and func.id == "host_env":
    tests/test_modules.py:908:            if isinstance(func, ast.Attribute) and func.attr == "host_env":
    tests/test_modules.py:940:def test_every_core_host_command_gets_host_env() -> None:
    tests/test_modules.py:941:    """332 R4, R5: every child of `scripts/` whose argv is `_sh(...)` is given `host_env()`, and

### Call 3

Command:
    grep -nE '\["git"|\("git"|"git",' scripts/*.py scripts/trackers/*.py plugins/factory/scripts/*.py; grep -n "no-verify" scripts/*.py plugins/factory/scripts/*.py
Exit: 0
Output:
    scripts/retro.py:644:    trunk = cfg["git"]["base"]
    scripts/retro.py:2885:    trunk = cfg["git"]["base"]
    scripts/retro.py:3420:    trunk = cfg["git"]["base"]
    scripts/retro.py:3847:    trunk = cfg["git"]["base"]
    scripts/retro.py:3914:    trunk = cfg["git"]["base"]
    scripts/retro.py:4197:    trunk = cfg["git"]["base"]
    scripts/retro.py:4286:    trunk = cfg["git"]["base"]
    scripts/retro.py:4632:        trunk = sdlc.load_config(checkout)[0]["git"]["base"]
    scripts/retro.py:5343:    trunk = cfg["git"]["base"]
    scripts/retro.py:5344:    if why := sdlc.trunk_refusal(home, trunk, cfg["git"]["base_source"]):
    scripts/retro.py:5416:            ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8"
    plugins/factory/scripts/landing.py:1891:        return subprocess.run(["git", "-C", str(root), *args], capture_output=True, env=env)
    plugins/factory/scripts/landing.py:1893:        ["git", "-C", str(root), *args], input=input, capture_output=True, encoding="utf-8",
    plugins/factory/scripts/factory.py:593:            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8"
    plugins/factory/scripts/factory.py:1110:    git = data.get("git")
    plugins/factory/scripts/factory.py:4925:        ["git", "-C", str(checkout), "hash-object", "--stdin-paths"],
    plugins/factory/scripts/factory.py:8911:            ["git", "-C", str(root), "diff", "--name-only", "--diff-filter=U", "-z"],
    plugins/factory/scripts/factory.py:8951:            ["git", "-C", str(root), "ls-files", "--stage", "-z"],
    scripts/sdlc.py:6135:                _git(tree, "commit", "-q", "--no-verify", "-m", "sdlc: the resolved work, aborted")
    scripts/sdlc.py:6164:        if err := _git_err(tree, "commit", "-q", "--no-verify", "-m", ASIDE_MESSAGE):

### Call 4

Command:
    sed -n 600,640p tests/test_modules.py && sed -n 790,1010p tests/test_modules.py
Exit: 0
Output:
        "HOME_MARK", "TMP_MARK", "USER_MARK", "TERM_MARK", "DEFUSE", "TERMS_FILE", "DECISION_FILE",
        "LEDGER_FILE", "BUILDER_SESSIONS", "SESSIONS", "ARCHIVE_RE", "MENDED", "KEPT_ANSWER",
        "CONFIRMED", "SUPERSEDED", "LOOK_SEEN", "PURPOSES", "WASTE", "EJECTIONS", "PARTS",
        "LAND_TRAIN", "LAND_ACCEPT", "SPEC_SESSIONS", "SPEC_DRAFT",
        # 245: autopilot's run, as the board's band reads it.
        "AUTOPILOT_STATE", "AUTOPILOT_RUN_LOCK", "AUTOPILOT_FILES", "review_debt", "change_risk",
        "autopilot_state",
        # readers
        "opening", "no_verdict", "read_stop", "read_land_stop", "landing", "first_build",
        "upgraded_build", "newest_round", "reasons", "reading", "read_step", "read_land_step",
        "read_land_times", "cost", "card_reading", "reviewed", "builder_started", "run_counts",
        "session_roles", "session_models", "gate_kind", "gate_seconds", "gate_attempts", "_login",
        "_terms", "placeholders", "timed_rows", "land_sinces", "autonomy_counts", "spend_rows",
        "read_gate_attempts", "resolved_files", "pipeline_counts", "specifying",
        # 180: the overrides retro reads, and core's reader of a fix asked at landing.
        "ejections", "land_asks", "LAND_ASK_RE",
        # 222: a change parked on a host resource.
        "PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE", "ATTEMPTS_RE",
        "NOTE_RE", "read_park", "park", "CONTROL_RE",
        # 229: the park's deadline cut as `verdicts` cuts it.

### Call 5

Command:
    sed -n 785,900p scripts/sdlc.py
Exit: 0
Output:
            out[key] = flavour.pathsep.join(kept)
        return out


    def python_found(env: dict[str, str]) -> str:
        """The gate record's `Python:` (332 R9): the first `python`, else `python3`, that `env`'s
        `PATH` finds, or `none on PATH`. What this `PATH` finds first, never proof of what a check ran:
        on Windows, Git's `sh` searches its own translation of it. `factory.py` keeps a copy, pinned."""
        path = next((v for k, v in env.items() if k.upper() == "PATH"), None)
        found = path and (shutil.which("python", path=path) or shutil.which("python3", path=path))
        return found or "none on PATH"


    _MAIN_ROOTS: dict[Path, Path] = {}


    def main_root(root: Path) -> Path:
        """The main checkout, whichever worktree `root` is. Its git dir is the common one, so the
        parent of `--git-common-dir` is the same answer from the main checkout and from every
        worktree. Falls back to `root` outside git, uncached, since `git init` can still make it one.

### Call 6

Command:
    for l in 926 2264 3305 4519 5523 5917 5932 5946 5991 6005 6322 6401 7648 7990 9478; do echo "=== $l"; sed -n "$((l-6)),$((l+5))p" scripts/sdlc.py; done
Exit: 0
Output:
        made = subprocess.run(
            ["git", "-C", str(home), "fetch", "-q", remote, f"{NOTES_REF}:{NOTES_MIRROR}"],
            capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        )  # fmt: skip
        if made.returncode != 0:
            return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"
    === 9478
            steps = [["commit", "-q", "--allow-empty", *message]]
        if in_tree:
            register.parent.mkdir(parents=True, exist_ok=True)
            register.write_text(new_text, encoding="utf-8", newline="\n")
        for args in steps:
            made = subprocess.run(
                ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8"
            )
            if made.returncode != 0:
                refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
                if in_tree:
                    _git(home, "reset", "-q", "--", rel)

### Call 7

Command:
    grep -n "os.environ" scripts/*.py plugins/factory/scripts/*.py | grep -v "os.environ.get\|environ\[\|environ.pop\|setdefault" ; grep -n "_go_on\|_git_env(" scripts/sdlc.py
Exit: 0
Output:
    scripts/closing.py:1414:        errors="replace", stdin=subprocess.DEVNULL, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
    scripts/updates.py:64:            env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
    scripts/sdlc.py:846:    """A copy of `env` (`os.environ`) for a host's command, without the plugin's own environment
    scripts/sdlc.py:854:    out = dict(os.environ if env is None else env)
    scripts/sdlc.py:4520:            env={**os.environ, **env},
    scripts/sdlc.py:6060:    env = {**os.environ, "GIT_EDITOR": "true"}
    scripts/sdlc.py:7992:        env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
    plugins/factory/scripts/landing.py:2181:                env={**os.environ, "GIT_EDITOR": "true"},
    plugins/factory/scripts/landing.py:3873:    env = {**os.environ, "GIT_EDITOR": "true"}
    plugins/factory/scripts/factory.py:644:    """A copy of `sdlc.py`'s `host_env()`, pinned by a test: `env` (`os.environ`) without the
    plugins/factory/scripts/factory.py:647:    out = dict(os.environ if env is None else env)
    plugins/factory/scripts/factory.py:5440:    """Move the loops' markers from `os.environ` into `LOOP_MARKERS`: `main()`'s first step."""
    plugins/factory/scripts/factory.py:5442:        if name in os.environ:
    plugins/factory/scripts/factory.py:5454:    return {**os.environ, **LOOP_MARKERS}
    4514:def _git_env(root: Path, env: dict[str, str], *args: str) -> str | None:
    4541:        made = _git_env(home, env, "read-tree", commit) is not None and _git_env(
    5997:def _go_on(tree: Path, env: dict) -> subprocess.CompletedProcess:
    6091:            done = _go_on(tree, env)
    6118:        done = _go_on(tree, env)

### Call 8

Command:
    sed -n 4525,4560p scripts/sdlc.py; sed -n 6050,6125p scripts/sdlc.py
Exit: 0
Output:
            if marked:
                report["conflicted"] = files
                return refuse(f"conflict markers left in: {', '.join(marked)}")
            # Read before any `git add` changes the index it is read against.
            outside = _unstaged(tree)
            for f in files:
                _git(tree, "add", "--", f)
            for f in outside:
                _git(tree, "add", "-A", "--", f)
            if outside:
                report["outside"] = outside
                _set_pending(tree, branch, [*(_pending(tree, branch) or []), *outside])
            done = _go_on(tree, env)
            if done.returncode and _rebasing(tree) and not _unmerged(tree):
                return refuse(_stuck(tree, "the rebase won't go on", done))
            return step()

        if mode == "abort":
            start = _git(tree, "rev-parse", "--verify", "-q", ref["start"])
            if start is None:

### Call 9

Command:
    sed -n 6125,6175p scripts/sdlc.py; grep -n "env)" scripts/sdlc.py | sed -n 1,40p
Exit: 0
Output:
        _git(tree, "update-ref", ref["start"], before)
        aside = None
        if _dirty_paths(tree):
            _git(tree, "add", "-A")
            if err := _git_err(tree, "commit", "-q", "--no-verify", "-m", ASIDE_MESSAGE):
                _git(tree, "reset", "-q")
                return refuse(f"couldn't set the work aside: {err}")
            aside = _git(tree, "rev-parse", "HEAD")
            _git(tree, "update-ref", ref["aside"], aside or "")
            report["undo"] = (
                f"sdlc.py resolve {branch} --abort (the work as it was is commit {(aside or '')[:12]}, "
                f"{ref['aside']})"
            )
        else:
            report["undo"] = f"sdlc.py resolve {branch} --abort"
        _set_pending(tree, branch, [])
    854:    out = dict(os.environ if env is None else env)
    6006:                              capture_output=True, encoding="utf-8", env=env)  # fmt: skip
    6091:            done = _go_on(tree, env)
    6118:        done = _go_on(tree, env)

### Call 10

Command:
    sed -n 6175,6200p scripts/sdlc.py; sed -n 715,800p scripts/closing.py; sed -n 1370,1420p scripts/closing.py
Exit: 0
Output:
            sdlc.PLUGIN_DIR.resolve() == main.resolve()
            and os.environ.get(HANDOFF_ENV) != "merged"
            and before is not None
            and after != before
            and bool(sdlc._git(main, "diff", "--name-only", before, after, "--", "scripts"))
        )


    def _push(home: Path, remote: str, ref: str) -> str | None:
        """Push one ref; why not, or None. The plugin's only push, called by publish, and by close and
        release when `git.push` names them. Never --force: a remote that has moved refuses, and that
        refusal is the answer. It never asks: no terminal prompt for credentials and stdin closed, so a
        remote that wants a password fails at once and is reported, rather than waiting on nobody."""
        made = subprocess.run(
            ["git", "-C", str(home), "push", "-q", remote, ref], capture_output=True, encoding="utf-8",
            errors="replace", stdin=subprocess.DEVNULL, env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        )  # fmt: skip
        if made.returncode == 0:
            return None
        return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"

### Call 11

Command:
    sed -n 540,690p plugins/factory/scripts/factory.py; for l in 4925 8911 8951; do sed -n "$((l-3)),$((l+3))p" plugins/factory/scripts/factory.py; done; sed -n 1875,1900p plugins/factory/scripts/landing.py; grep -n "_git_run(" plugins/factory/scripts/*.py; sed -n 1330,1342p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2373:    done = _git_run(
    plugins/factory/scripts/landing.py:2394:    done = _git_run(
    plugins/factory/scripts/landing.py:2680:    done = _git_run(tree, ["reset", "-q", "--keep", mine["pre"]])
    plugins/factory/scripts/landing.py:3729:    done = _git_run(root, ["rebase", "-q", "--onto", onto, upstream], env=env)
    plugins/factory/scripts/landing.py:3735:        done = _git_run(root, ["rebase", "--continue"], env=env)
    plugins/factory/scripts/landing.py:3803:    shown = _git_run(root, ["show", f"{pre}:{rel}"], binary=True)
    plugins/factory/scripts/landing.py:3823:        got = _git_run(root, ["cat-file", "blob", sha], binary=True)
    plugins/factory/scripts/landing.py:4079:    done = _git_run(root, ["rebase", "--continue"], env=env)
    plugins/factory/scripts/factory.py:573:    `cmd_gate()` once its slot is taken, and `landing._git_run()` before a write (326)."""
            return False
        close = factory._git(main, "log", "--first-parent", "--format=%H %s", base) or ""
        sha = next((ln.split()[0] for ln in close.splitlines()
                    if ln.split(" ", 1)[-1] == f"{factory.CLOSE_PREFIX}{name}"), None)  # fmt: skip
        if not sha:
            return False
        done = subprocess.run(
            ["git", "-C", str(main), "merge-base", "--is-ancestor", sha, upstream],
            capture_output=True, encoding="utf-8",
        )  # fmt: skip
        return done.returncode == 0

### Call 12

Command:
    sed -n 2172,2186p plugins/factory/scripts/landing.py; sed -n 3715,3736p plugins/factory/scripts/landing.py; sed -n 3865,3880p plugins/factory/scripts/landing.py; sed -n 4070,4080p plugins/factory/scripts/landing.py; grep -n "def run_env\|^def loop_env" -A3 plugins/factory/scripts/factory.py | head; sed -n 5720,5740p plugins/factory/scripts/factory.py; sed -n 50,70p scripts/updates.py; sed -n 275,290p scripts/retro.py; sed -n 5410,5420p scripts/retro.py
Exit: 0
Output:
            shown = subprocess.run(
                ["git", "-C", str(home), "show", f"{ref}:{path}"],
                capture_output=True, encoding="utf-8", errors="replace",
            )  # fmt: skip
            return shown.stdout if shown.returncode == 0 else None

        return read


            retro_report(home, cfg, day, answers, experience), encoding="utf-8", newline="\n"
        )
        changed = sorted({*changed, report_at})
        report["paths"] = changed
        for args in (["add", "--", *changed], ["commit", "-q", "-m", report["commit"], "--", *changed]):
            made = subprocess.run(
                ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8"
            )
            if made.returncode != 0:
                refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
                path.unlink(missing_ok=True)

### Call 13

Command:
    grep -rn "GIT_EDITOR\|GIT_TERMINAL_PROMPT\|_git_run\|test_the_copies_of_host_env_are_sdlc_s" tests/*.py | head -20; grep -n "def test_.*shebang\|def test_.*persons\|host_env\|uv run\|VIRTUAL_ENV" tests/test_adoption.py | head -30
Exit: 0
Output:
    tests/test_push.py:370:    assert seen["stdin"] is subprocess.DEVNULL and seen["env"]["GIT_TERMINAL_PROMPT"] == "0"
    tests/test_windows.py:700:def test_the_copies_of_host_env_are_sdlc_s() -> None:
    tests/test_train.py:4221:    --continue`, `reset --keep`), run through `landing._git_run()` under an open memo, empties
    tests/test_train.py:4224:    run = factory.landing._git_run
    tests/test_train.py:4225:    editor = {**os.environ, "GIT_EDITOR": "true"}
    tests/test_train.py:4270:    """326 R2: no call in `landing.py` starts git but `_git_run()`'s own: a `subprocess` call whose
    tests/test_train.py:4277:        n for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name == "_git_run"
    tests/test_train.py:4291:    assert found == [], f"landing.py starts git outside _git_run() at lines {found}"
    4:one runs the script the way the skills do, `uv run --script`, in a scratch repo with nothing but a
    37:    # VIRTUAL_ENV is dropped so uv builds the script's own environment rather than reusing the one
    39:    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | GIT_ID
    89:    `close` through `uv run --script` against GitHub (the fake `gh` on PATH), lands with that
    458:def test_a_host_command_finds_the_persons_python(tmp_path: Path) -> None:
    459:    """332 R8: started as the skills start it, `uv run --script`, which puts its own environment's
    513:    dropped = ("VIRTUAL_ENV", "SDLC_CLOSE_RAN", "SDLC_OWN_SCRIPT")
    694:        env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | GIT_ID

### Call 14

Command:
    sed -n 1,88p tests/test_adoption.py; sed -n 455,560p tests/test_adoption.py; sed -n 4215,4268p tests/test_train.py; sed -n 640,740p tests/test_windows.py
Exit: 0
Output:
                ]
            ),
            "virtual_env": env.lower().replace("\\", "/"),
        }
        out = _host_env(given, prefix=env, base=r"C:\Python313", platform="nt")
        assert out == {"Path": ";".join([
            r"D:\Tools",
            r"D:\Cache\uv\cache\environments-v2\sdlc-abcd\Scripts",
            r"C:\Windows",
        ])}  # fmt: skip


    def test_the_copies_of_host_env_are_sdlc_s() -> None:
        """332 R3: `factory.py` and `trackers/command.py` can't import `sdlc.py`, so each keeps a copy
        of `host_env`, pinned here; the factory's `python_found` too, for the gate's record."""
        factory = REPO / "plugins" / "factory" / "scripts" / "factory.py"
        tracker = REPO / "scripts" / "trackers" / "command.py"
        for copy in (factory, tracker):
            assert _function(copy, "host_env") == _function(SDLC_PY, "host_env"), copy.name
        assert _function(factory, "python_found") == _function(SDLC_PY, "python_found")

### Call 15

Command:
    sed -n 1,40p tests/test_windows.py; grep -n "^ENV\|^ENV_BIN\|^def _host_env\|pytestmark" -A4 tests/test_windows.py | head -30; sed -n 1,40p tests/test_modules.py | grep -n "pytestmark\|import\|^[A-Z_]* ="
Exit: 0
Output:
    9:import ast
    10:import importlib.util
    11:import json
    12:import re
    13:from pathlib import Path
    15:import pytest
    17:pytestmark = pytest.mark.portable
    19:ROOT = Path(__file__).resolve().parents[1]
    20:SDLC_PY = ROOT / "scripts" / "sdlc.py"
    21:CLOSING_PY = ROOT / "scripts" / "closing.py"
    22:UPDATES_PY = ROOT / "scripts" / "updates.py"
    23:CI_READING_PY = ROOT / "scripts" / "ci_reading.py"
    24:UPSTREAM_PY = ROOT / "scripts" / "upstream.py"
    25:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    26:LANDING_PY = ROOT / "plugins" / "factory" / "scripts" / "landing.py"
    27:RUN_STATE_PY = ROOT / "plugins" / "factory" / "scripts" / "run_state.py"
    28:AUTOPILOT_PY = ROOT / "plugins" / "factory" / "scripts" / "autopilot.py"
    29:EVIDENCE_PY = ROOT / "plugins" / "factory" / "scripts" / "evidence.py"
    30:PARKING_PY = ROOT / "plugins" / "factory" / "scripts" / "parking.py"
    33:CLOSING_NAMES = {

### Call 16

Command:
    python3 - <<'EOF'
    p='tests/test_windows.py'
    s=open(p).read()
    old='''        assert _function(copy, "host_env") == _function(SDLC_PY, "host_env"), copy.name
        assert _function(factory, "python_found") == _function(SDLC_PY, "python_found")
    '''
    new='''        assert _function(copy, "host_env") == _function(SDLC_PY, "host_env"), copy.name
        assert _function(factory, "python_found") == _function(SDLC_PY, "python_found")
        assert _function(factory, "git_env") == _function(SDLC_PY, "git_env"), "333 R2"


    def test_git_env_is_host_env_with_its_overrides(monkeypatch) -> None:
        """333 R1: `git_env()` is `host_env()` with its caller's values over it, a new dict each call,
        never `os.environ` itself: the plugin's own `bin` and `VIRTUAL_ENV` are gone, and `GIT_DIR`,
        `HOME`, a person's own venv and the order of the other `PATH` entries are as given."""
        own = str(Path(ENV) / "bin")
        person = [str(Path("/opt/p/venv/bin")), str(Path("/usr/bin")), str(Path("/bin"))]
        monkeypatch.setattr(sdlc.sys, "prefix", ENV)
        monkeypatch.setattr(sdlc.sys, "base_prefix", "/usr")
        monkeypatch.setenv("PATH", os.pathsep.join([own, *person]))
        monkeypatch.setenv("VIRTUAL_ENV", ENV)
        monkeypatch.setenv("GIT_DIR", "/r/.git")
        monkeypatch.setenv("HOME", "/h")
        monkeypatch.setenv("GIT_EDITOR", "vi")
        before = dict(os.environ)
        plain = sdlc.git_env()
        assert plain == sdlc.host_env()
        assert plain["PATH"] == os.pathsep.join(person) and "VIRTUAL_ENV" not in plain
        assert (plain["GIT_DIR"], plain["HOME"], plain["GIT_EDITOR"]) == ("/r/.git", "/h", "vi")
        assert sdlc.git_env() is not plain
        over = sdlc.git_env({"GIT_EDITOR": "true"})
        assert over["GIT_EDITOR"] == "true" and over["PATH"] == plain["PATH"]
        assert dict(os.environ) == before, "it never edits os.environ"
        monkeypatch.setenv("VIRTUAL_ENV", "/opt/p/venv")
        assert sdlc.git_env()["VIRTUAL_ENV"] == "/opt/p/venv", "a person's own venv is kept"
    '''
    assert old in s
    open(p,'w').write(s.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_windows.py::test_git_env_is_host_env_with_its_overrides tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s 2>&1 | tail -5
Exit: 0
Output:
    tests/test_windows.py:590: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_git_env_is_host_env_with_its_overrides - A...
    FAILED tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s - ValueE...
    2 failed in 0.83s

### Call 17

Command:
    python3 - <<'EOF'
    fn='''def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
        """The environment for every git call the scripts make (333): `host_env()`, so a hook git
        fires finds the person's `python`, never the plugin's, with `over` (a call's own
        `GIT_EDITOR`, `GIT_TERMINAL_PROMPT`, `GIT_INDEX_FILE`) laid on top. A new dict each call,
        read then, never cached. `factory.py` keeps a copy, pinned."""
        return {**host_env(), **(over or {})}


    '''
    for p, anchor in (('scripts/sdlc.py','def python_found('),('plugins/factory/scripts/factory.py','def python_found(')):
        s=open(p).read()
        assert s.count(anchor)==1
        s=s.replace(anchor, fn+anchor)
        open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_windows.py::test_git_env_is_host_env_with_its_overrides tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.65s

### Call 18

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    anchor='def test_one_env_builder() -> None:'
    new='''# 333 R3: every git child either script starts, counted when the change was built; fewer found
    # means the check lost sight of some.
    GIT_CHILDREN_FLOOR = 34
    # The one git call left with the environment it inherits: a tracker never imports `sdlc.py`, and
    # `remote -v` reads config alone, firing no hook (333's spec, Design).
    GIT_EXEMPT = {("github.py", "remote")}
    GIT_ENV_OWNERS = {"sdlc", "factory"}


    def _git_argv(node: ast.AST) -> bool:
        """Whether `node` is a list literal starting `"git"`."""
        return (
            isinstance(node, ast.List)
            and bool(node.elts)
            and isinstance(node.elts[0], ast.Constant)
            and node.elts[0].value == "git"
        )


    def _given_git_env(call: ast.Call) -> bool:
        """Whether `call` passes as `env=` a `git_env(...)` call, bare or as `sdlc.git_env(...)` or
        `factory.git_env(...)`."""
        for keyword in call.keywords:
            value = keyword.value
            if keyword.arg == "env" and isinstance(value, ast.Call):
                func = value.func
                if isinstance(func, ast.Name) and func.id == "git_env":
                    return True
                if isinstance(func, ast.Attribute) and func.attr == "git_env":
                    return isinstance(func.value, ast.Name) and func.value.id in GIT_ENV_OWNERS
        return False


    def test_every_git_call_gets_git_env() -> None:
        """333 R3, R4, R8: every `subprocess` child of `scripts/` and the factory's scripts whose argv
        is a list literal starting `"git"` is given `git_env()` (or `sdlc.`/`factory.git_env()`),
        whose overrides carry what the call sets, never a spread of `os.environ`; no such list is
        anything but a child's argv, so an argv built elsewhere is caught; `--no-verify` appears only
        in `cmd_resolve()`'s two aside commits. `GIT_EXEMPT` is the one call left as it was."""
        paths = [
            *sorted((ROOT / "scripts").glob("*.py")),
            *sorted((ROOT / "scripts" / "trackers").glob("*.py")),
            *sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")),
        ]
        wrong, environ, stray, exempt, found, skips = [], [], [], set(), 0, []
        for path in paths:
            argvs = set()
            for function, call in _methods_too(path):
                first = call.args[0] if call.args else None
                if first is None or not _git_argv(first):
                    continue
                argvs.add(id(first))
                where = f"{path.name}:{call.lineno} in {function}"
                verb = next(
                    (e.value for e in first.elts[1:]
                     if isinstance(e, ast.Constant) and not str(e.value).startswith("-")),
                    None,
                )  # fmt: skip
                if (path.name, verb) in GIT_EXEMPT:
                    exempt.add((path.name, verb))
                    continue
                found += 1
                if not _given_git_env(call):
                    wrong.append(where)
                env = next((k.value for k in call.keywords if k.arg == "env"), None)
                if env is not None and "os.environ" in ast.unparse(env):
                    environ.append(where)
            tree = _tree(path)
            for top in tree.body:
                for fn in top.body if isinstance(top, ast.ClassDef) else [top]:
                    for node in ast.walk(fn):
                        if _git_argv(node) and id(node) not in argvs:
                            stray.append(f"{path.name}:{node.lineno}")
                        if isinstance(node, ast.Constant) and node.value == "--no-verify":
                            skips.append((path.name, getattr(fn, "name", "<module>")))
        assert not wrong, f"these start git without git_env(): {wrong}"
        assert not environ, f"these give git os.environ: {environ}"
        assert not stray, f"a git argv not run where it is written: {stray}"
        assert exempt == GIT_EXEMPT, exempt
        assert found >= GIT_CHILDREN_FLOOR, f"only {found} git children found"
        assert skips == [("sdlc.py", "cmd_resolve")] * 2, skips


    '''
    assert s.count(anchor)==1
    open(p,'w').write(s.replace(anchor,new+anchor))
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_every_git_call_gets_git_env 2>&1 | grep -E "AssertionError|passed|failed" | head
Exit: 0
Output:
    E       AssertionError: these start git without git_env(): ['closing.py:727 in _close_commit', 'closing.py:791 in _close_commit', 'closing.py:1378 in _ff_deletions', 'closing.py:1412 in _push', 'retro.py:282 in _reader', 'retro.py:5415 in c
    tests/test_modules.py:1039: AssertionError
    1 failed in 0.81s

### Call 19

Command:
    python3 - <<'EOF'
    def sub(p, pairs):
        s=open(p).read()
        for old,new in pairs:
            assert s.count(old)==1, (p, old)
            s=s.replace(old,new)
        open(p,'w').write(s)

    sub('tests/test_modules.py',[("GIT_CHILDREN_FLOOR = 34","GIT_CHILDREN_FLOOR = 31")])

    sub('scripts/sdlc.py',[
    ('''            ["git", "rev-parse", "--show-toplevel"],
                capture_output=True,
                encoding="utf-8",
                check=True,
            )''','''            ["git", "rev-parse", "--show-toplevel"],
                capture_output=True,
                encoding="utf-8",
                check=True,
                env=git_env(),
            )'''),
    ('''            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
            )
        except (subprocess.CalledProcessError, FileNotFoundError):
            return None
        return out.stdout.strip()


    def _utf8_streams''','''            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True,
                env=git_env(),
            )  # fmt: skip
        except (subprocess.CalledProcessError, FileNotFoundError):
            return None
        return out.stdout.strip()


    def _utf8_streams'''),
    ('''            ["git", "-C", str(home), "check-ignore", "-q", f"{work_rel(home)}/"],
                capture_output=True,
            ).returncode''','''            ["git", "-C", str(home), "check-ignore", "-q", f"{work_rel(home)}/"],
                capture_output=True,
                env=git_env(),
            ).returncode'''),
    ('''        ["git", "-C", str(home), "worktree", "add", "-b", name, str(tree), base],
            capture_output=True,
            encoding="utf-8",
        )''','''        ["git", "-C", str(home), "worktree", "add", "-b", name, str(tree), base],
            capture_output=True,
            encoding="utf-8",
            env=git_env(),
        )'''),
    ('''        ["git", "-C", str(checkout), "hash-object", "--stdin-paths"],
            input="".join(f"{p}\\n" for p in listed), capture_output=True, encoding="utf-8",
        )  # fmt: skip''','''        ["git", "-C", str(checkout), "hash-object", "--stdin-paths"],
            input="".join(f"{p}\\n" for p in listed), capture_output=True, encoding="utf-8",
            env=git_env(),
        )  # fmt: skip'''),
    ('''    """`_git()` with `env` over this process's environment: for a git call on an index of its
        own (`_base_tree()`)."""
        try:
            out = subprocess.run(
                ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True,
                env={**os.environ, **env},
            )  # fmt: skip''','''    """`_git()` with `env` over `git_env()`'s: for a git call on an index of its own
        (`_base_tree()`)."""
        try:
            out = subprocess.run(
                ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True,
                env=git_env(env),
            )  # fmt: skip'''),
    ('''        ["git", "-C", str(tree), "status", "--porcelain", "-z", "--untracked-files=all"],
            capture_output=True,
            encoding="utf-8",
        )''','''        ["git", "-C", str(tree), "status", "--porcelain", "-z", "--untracked-files=all"],
            capture_output=True,
            encoding="utf-8",
            env=git_env(),
        )'''),
    ('''            ["git", "-C", str(tree), "diff", "--name-only", "--diff-filter=U", "-z"],
                capture_output=True, encoding="utf-8", check=True,
            )''','''            ["git", "-C", str(tree), "diff", "--name-only", "--diff-filter=U", "-z"],
                capture_output=True, encoding="utf-8", check=True, env=git_env(),
            )'''),
    ('''            ["git", "-C", str(tree), "diff", "--name-only", "-z"],
                capture_output=True, encoding="utf-8", check=True,
            )''','''            ["git", "-C", str(tree), "diff", "--name-only", "-z"],
                capture_output=True, encoding="utf-8", check=True, env=git_env(),
            )'''),
    ('''            ["git", "-C", str(tree), "status", "--porcelain", "-z"],
                capture_output=True, encoding="utf-8", check=True,
            )''','''            ["git", "-C", str(tree), "status", "--porcelain", "-z"],
                capture_output=True, encoding="utf-8", check=True, env=git_env(),
            )'''),
    ('''        ["git", "-C", str(tree), "hash-object", "-w", "--stdin"],
            input="".join(f"{f}\\n" for f in files), capture_output=True, encoding="utf-8",
        )''','''        ["git", "-C", str(tree), "hash-object", "-w", "--stdin"],
            input="".join(f"{f}\\n" for f in files), capture_output=True, encoding="utf-8",
            env=git_env(),
        )'''),
    ('''def _go_on(tree: Path, env: dict) -> subprocess.CompletedProcess:''','''def _go_on(tree: Path, over: dict) -> subprocess.CompletedProcess:'''),
    ('''                              capture_output=True, encoding="utf-8", env=env)  # fmt: skip''','''                              capture_output=True, encoding="utf-8", env=git_env(over))  # fmt: skip'''),
    ('''    env = {**os.environ, "GIT_EDITOR": "true"}

        def finish() -> int:''','''    env = {"GIT_EDITOR": "true"}

        def finish() -> int:'''),
    ('''            ["git", "-C", str(root), *args], input=text, capture_output=True,
                encoding="utf-8", check=True,
            )''','''            ["git", "-C", str(root), *args], input=text, capture_output=True,
                encoding="utf-8", check=True, env=git_env(),
            )'''),
    ('''                    ["git", "-C", str(checkout), "cat-file", "blob", blobs[p]],
                        capture_output=True, check=True,
                    ).stdout''','''                    ["git", "-C", str(checkout), "cat-file", "blob", blobs[p]],
                        capture_output=True, check=True, env=git_env(),
                    ).stdout'''),
    ('''    made = subprocess.run(["git", "-C", str(root), *args], capture_output=True, encoding="utf-8")
        if made.returncode == 0:
            return None''','''    made = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", env=git_env()
        )
        if made.returncode == 0:
            return None'''),
    ('''        env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        )  # fmt: skip''','''        env=git_env({"GIT_TERMINAL_PROMPT": "0"}),
        )  # fmt: skip'''),
    ('''        made = subprocess.run(
                ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8"
            )
            if made.returncode != 0:
                refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
                if in_tree:''','''        made = subprocess.run(
                ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8", env=git_env()
            )
            if made.returncode != 0:
                refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
                if in_tree:'''),
    ])

    sub('scripts/closing.py',[
    ('''        return subprocess.run(["git", "-C", str(main), *args], input=data, capture_output=True)''',
    '''        return subprocess.run(
                ["git", "-C", str(main), *args], input=data, capture_output=True, env=sdlc.git_env()
            )'''),
    ('''                ["git", "-C", str(main), *args], capture_output=True, encoding="utf-8"
                )
                if made.returncode != 0:
                    return undo(args[0], made.stderr.strip() or made.stdout.strip())''','''                ["git", "-C", str(main), *args], capture_output=True, encoding="utf-8",
                    env=sdlc.git_env(),
                )  # fmt: skip
                if made.returncode != 0:
                    return undo(args[0], made.stderr.strip() or made.stdout.strip())'''),
    ('''                input="\\0".join(paths), capture_output=True, encoding="utf-8",
                )  # fmt: skip''','''                input="\\0".join(paths), capture_output=True, encoding="utf-8",
                    env=sdlc.git_env(),
                )  # fmt: skip'''),
    ('''env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},''','''env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),'''),
    ])

    sub('scripts/retro.py',[
    ('''            ["git", "-C", str(home), "show", f"{ref}:{path}"],
                capture_output=True, encoding="utf-8", errors="replace",
            )''','''            ["git", "-C", str(home), "show", f"{ref}:{path}"],
                capture_output=True, encoding="utf-8", errors="replace", env=sdlc.git_env(),
            )'''),
    ('''            ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8"
            )
            if made.returncode != 0:
                refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
                path.unlink''','''            ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8",
                env=sdlc.git_env(),
            )  # fmt: skip
            if made.returncode != 0:
                refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
                path.unlink'''),
    ])

    sub('scripts/updates.py',[('''env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},''','''env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),''')])

    sub('plugins/factory/scripts/factory.py',[
    ('''            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8"
            )
            answer = (done.returncode, done.stdout)''','''            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8",
                env=git_env(),
            )  # fmt: skip
            answer = (done.returncode, done.stdout)'''),
    ('''        ["git", "-C", str(checkout), "hash-object", "--stdin-paths"],
            input="".join(f"{p}\\n" for p in listed), capture_output=True, encoding="utf-8",
        )  # fmt: skip''','''        ["git", "-C", str(checkout), "hash-object", "--stdin-paths"],
            input="".join(f"{p}\\n" for p in listed), capture_output=True, encoding="utf-8",
            env=git_env(),
        )  # fmt: skip'''),
    ('''            ["git", "-C", str(root), "diff", "--name-only", "--diff-filter=U", "-z"],
                capture_output=True, encoding="utf-8", check=True,
            )''','''            ["git", "-C", str(root), "diff", "--name-only", "--diff-filter=U", "-z"],
                capture_output=True, encoding="utf-8", check=True, env=git_env(),
            )'''),
    ('''            ["git", "-C", str(root), "ls-files", "--stage", "-z"],
                capture_output=True, encoding="utf-8", check=True,
            )''','''            ["git", "-C", str(root), "ls-files", "--stage", "-z"],
                capture_output=True, encoding="utf-8", check=True, env=git_env(),
            )'''),
    ])

    sub('plugins/factory/scripts/landing.py',[
    ('''    shell. A command `factory._git_class()` calls a `write` (the commit, an amend, a rebase, a
        reset) empties an open memo first, so a read after it is git's; nothing it runs is kept.
        Raises what `subprocess.run` raises."""
        if factory._git_class(args) == "write":
            factory._git_forget()
        if binary:
            return subprocess.run(["git", "-C", str(root), *args], capture_output=True, env=env)
        return subprocess.run(
            ["git", "-C", str(root), *args], input=input, capture_output=True, encoding="utf-8",
            env=env,
        )  # fmt: skip''','''    shell, in `factory.git_env()`'s environment with `env`'s values over it (333). A command
        `factory._git_class()` calls a `write` (the commit, an amend, a rebase, a reset) empties an
        open memo first, so a read after it is git's; nothing it runs is kept. Raises what
        `subprocess.run` raises."""
        if factory._git_class(args) == "write":
            factory._git_forget()
        if binary:
            return subprocess.run(
                ["git", "-C", str(root), *args], capture_output=True, env=factory.git_env(env)
            )
        return subprocess.run(
            ["git", "-C", str(root), *args], input=input, capture_output=True, encoding="utf-8",
            env=factory.git_env(env),
        )  # fmt: skip'''),
    ('''                env={**os.environ, "GIT_EDITOR": "true"},''','''                env={"GIT_EDITOR": "true"},'''),
    ('''    env = {**os.environ, "GIT_EDITOR": "true"}''','''    env = {"GIT_EDITOR": "true"}'''),
    ])

    sub('plugins/factory/scripts/autopilot.py',[
    ('''        ["git", "-C", str(main), "merge-base", "--is-ancestor", sha, upstream],
            capture_output=True, encoding="utf-8",
        )''','''        ["git", "-C", str(main), "merge-base", "--is-ancestor", sha, upstream],
            capture_output=True, encoding="utf-8", env=factory.git_env(),
        )'''),
    ])
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_every_git_call_gets_git_env 2>&1 | tail -3; uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_every_git_call_gets_git_env - AssertionErr...
    1 failed in 0.76s
    All checks passed!
    205 files already formatted
    [This command modified 3 files you've previously read: tests/test_modules.py, scripts/sdlc.py, scripts/closing.py. Call Read before editing.]

### Call 20

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_every_git_call_gets_git_env 2>&1 | grep AssertionError; grep -n "^import os\|os\.\b" scripts/updates.py plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    E       AssertionError: a git argv not run where it is written: ['closing.py:728', 'closing.py:794', 'closing.py:1382', 'closing.py:1417', 'retro.py:283', 'retro.py:5416', 'sdlc.py:796', 'sdlc.py:813', 'sdlc.py:936', 'sdlc.py:2275', 'sdlc.p
    tests/test_modules.py:1041: AssertionError
    scripts/updates.py:35:import os
    scripts/updates.py:150:            tmp = path.with_name(f"{UPDATE_CACHE}.{os.getpid()}.tmp")
    scripts/updates.py:152:            os.replace(tmp, path)
    plugins/factory/scripts/landing.py:42:import os
    plugins/factory/scripts/landing.py:1262:    if os.path.lexists(path):
    plugins/factory/scripts/landing.py:3393:    fd = os.open(where / TRAIN_RUN_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    plugins/factory/scripts/landing.py:3402:        os.close(fd)
    plugins/factory/scripts/landing.py:3706:                    undos.append(undo)

### Call 21

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    for old,new in (("argvs.add(id(first))","argvs.add((first.lineno, first.col_offset))"),
                    ("if _git_argv(node) and id(node) not in argvs:","if _git_argv(node) and (node.lineno, node.col_offset) not in argvs:")):
        assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_modules.py >/dev/null; uv run --group dev pytest -q tests/test_modules.py::test_every_git_call_gets_git_env 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.76s
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 22

Command:
    uv run --group dev pytest -q -n 4 tests/test_resolve.py tests/test_train.py tests/test_host_cases.py tests/test_push.py tests/test_windows.py tests/test_modules.py
Exit: 1
Output:
            functions = _functions(_tree(CLOSING_PY))
            close = functions["cmd_close"]
            nested = [n.name for n in ast.walk(close) if n is not close and isinstance(n, ast.FunctionDef)]
            assert not nested, f"cmd_close defines {nested}: make each a top-level step"
            body = close.body[1:] if ast.get_docstring(close) else close.body
            lines = body[-1].end_lineno - body[0].lineno + 1
            assert lines <= 40, f"cmd_close's body is {lines} lines, over 40"
            long = {
                name: node.end_lineno - node.lineno + 1
                for name, node in functions.items()
                if node.end_lineno - node.lineno + 1 > 100
            }
    >       assert not long, f"over 100 lines: {long}"
    E       AssertionError: over 100 lines: {'_close_commit': 102}
    E       assert not {'_close_commit': 102}

    tests/test_modules.py:503: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_close_is_a_sequence_of_named_steps - Asser...
    1 failed, 726 passed, 1 skipped in 198.71s (0:03:18)

### Call 23

Command:
    grep -n "line-length" pyproject.toml; sed -n 725,731p scripts/closing.py; sed -n 790,800p scripts/closing.py
Exit: 0
Output:
    27:line-length = 100
        def git(*args: str, data: bytes | None = None) -> subprocess.CompletedProcess:
            # Bytes in and out where a blob is read or written, so no newline is translated.
            return subprocess.run(
                ["git", "-C", str(main), *args], input=data, capture_output=True, env=sdlc.git_env()
            )

        def read() -> str | None:
                ],
            ]  # fmt: skip
            for args in steps:
                made = subprocess.run(
                    ["git", "-C", str(main), *args], capture_output=True, encoding="utf-8",
                    env=sdlc.git_env(),
                )  # fmt: skip
                if made.returncode != 0:
                    return undo(args[0], made.stderr.strip() or made.stdout.strip())
        return None

### Call 24

Command:
    python3 - <<'EOF'
    p='scripts/closing.py'
    s=open(p).read()
    pairs=[('''        return subprocess.run(
                ["git", "-C", str(main), *args], input=data, capture_output=True, env=sdlc.git_env()
            )
    ''','''        return subprocess.run(["git", "-C", str(main), *args], input=data, capture_output=True,
                                  env=sdlc.git_env())  # fmt: skip
    '''),('''            made = subprocess.run(
                    ["git", "-C", str(main), *args], capture_output=True, encoding="utf-8",
                    env=sdlc.git_env(),
                )  # fmt: skip
    ''','''            made = subprocess.run(["git", "-C", str(main), *args], capture_output=True,
                                      encoding="utf-8", env=sdlc.git_env())  # fmt: skip
    ''')]
    for o,n in pairs:
        assert s.count(o)==1; s=s.replace(o,n)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_close_is_a_sequence_of_named_steps tests/test_modules.py::test_every_git_call_gets_git_env 2>&1 | tail -2
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.71s

### Call 25

Command:
    sed -n 1,40p tests/test_land.py | grep -n "import\|factory\|pytestmark"; grep -rn "def _load_factory\|^factory = \|_load(\"factory" tests/*.py | head
Exit: 0
Output:
    17:import subprocess
    18:import sys
    19:from pathlib import Path
    21:import pytest
    22:from factory_helpers import _recorded, said_calls
    23:from train_driver import drive_train
    29:    spec = importlib.util.spec_from_file_location(name, path)
    30:    mod = importlib.util.module_from_spec(spec)
    35:factory = _load("factory_landing", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    39:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    tests/factory_helpers.py:26:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    tests/test_decision_alternatives.py:15:factory = importlib.util.module_from_spec(_spec)
    tests/test_board.py:38:factory = _load("factory_board_pins", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    tests/test_evals.py:31:factory = importlib.util.module_from_spec(_fspec)
    tests/test_factory_gate.py:898:factory = importlib.util.module_from_spec(spec)
    tests/test_factory_gate.py:1313:factory = importlib.util.module_from_spec(spec)
    tests/test_factory_park.py:331:    return _load("factory_records_for_park", ROOT / "scripts" / "factory_records.py")
    tests/test_gate_queue.py:43:records = _load("factory_records_queue", RECORDS_PY)
    tests/test_gate_queue.py:143:factory = importlib.util.module_from_spec(spec)
    tests/test_gate_queue.py:156:factory = importlib.util.module_from_spec(spec)

### Call 26

Command:
    grep -n "pytestmark\|portable" tests/test_land.py | head -5; tail -5 tests/test_land.py
Exit: 0
Output:
    110:@pytest.mark.portable
    2959:@pytest.mark.portable
    4614:@pytest.mark.portable
    4761:@pytest.mark.portable
    5264:@pytest.mark.portable
        made_root = _repo(tmp_path / "made")
        made, _, _ = _already_made(made_root, capsys, "made")
        code, out = _run(capsys, L.cmd_land_fix, made, "001", None, True)
        assert (code, out["already_made"]) == (0, True), out
        assert "Fixed while landing" not in _git(made, "log", "-1", "--format=%B"), "nothing amended"

### Call 27

Command:
    cat >> tests/test_land.py <<'EOF'


    @pytest.mark.portable
    def test_the_factory_s_git_calls_get_git_env(monkeypatch, tmp_path) -> None:
        """333 R6, R7: with the plugin's own environment on `PATH`, `factory._git()`, with and without
        a memo, and `landing._git_run()`, text and binary, hand git `factory.git_env()`'s environment,
        the call's overrides over it; a `keep` read made twice under one memo still runs once."""
        env_dir = str(tmp_path / "plugin-env")
        own = str(Path(env_dir) / "bin")
        monkeypatch.setattr(factory.sys, "prefix", env_dir)
        monkeypatch.setattr(factory.sys, "base_prefix", str(tmp_path / "base"))
        monkeypatch.setenv("PATH", os.pathsep.join([own, str(Path("/usr/bin"))]))
        monkeypatch.setenv("VIRTUAL_ENV", env_dir)
        seen: list[tuple[list[str], object]] = []

        def run(argv, **kwargs):
            seen.append((argv, kwargs.get("env")))
            return subprocess.CompletedProcess(argv, 0, b"" if "encoding" not in kwargs else "x\n", "")

        monkeypatch.setattr(factory.subprocess, "run", run)
        plain = factory.git_env()
        assert own not in plain["PATH"].split(os.pathsep) and "VIRTUAL_ENV" not in plain
        factory._git(tmp_path, "status")
        with factory.git_memo():
            factory._git(tmp_path, "rev-parse", "HEAD")
            factory._git(tmp_path, "rev-parse", "HEAD")
        assert [argv[3:] for argv, _ in seen] == [["status"], ["rev-parse", "HEAD"]], "kept once"
        assert all(env == plain for _, env in seen), seen
        seen.clear()
        editor = {"GIT_EDITOR": "true"}
        factory.landing._git_run(tmp_path, ["rebase", "--continue"], env=editor)
        factory.landing._git_run(tmp_path, ["cat-file", "blob", "abc"], binary=True)
        assert [env for _, env in seen] == [factory.git_env(editor), plain], seen
        assert seen[0][1]["GIT_EDITOR"] == "true"
    EOF
    grep -n "^import os" tests/test_land.py || sed -n 9,20p tests/test_land.py
Exit: 0
Output:
    from __future__ import annotations

    import contextlib
    import importlib.util
    import io
    import json
    import re
    import shutil
    import subprocess
    import sys
    from pathlib import Path

### Call 28

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    s=s.replace("import json\nimport re\n","import json\nimport os\nimport re\n",1)
    open(p,'w').write(s)
    EOF
    cp plugins/factory/scripts/factory.py /tmp/333-factory.py && cp plugins/factory/scripts/landing.py /tmp/333-landing.py && python3 - <<'EOF'
    for p,o,n in (('plugins/factory/scripts/factory.py','''encoding="utf-8",
                env=git_env(),
            )  # fmt: skip
            answer''','''encoding="utf-8",
            )  # fmt: skip
            answer'''),('plugins/factory/scripts/landing.py','env=factory.git_env(env)\n        )','env=env\n        )')):
        s=open(p).read(); assert s.count(o)==1; open(p,'w').write(s.replace(o,n))
    EOF
    uv run --group dev pytest -q tests/test_land.py::test_the_factory_s_git_calls_get_git_env 2>&1 | grep -E "^E .*Assert|passed|failed" | head -3; cp /tmp/333-factory.py plugins/factory/scripts/factory.py && cp /tmp/333-landing.py plugins/factory/scripts/landing.py
Exit: 0
Output:
    E       AssertionError: [(['git', '-C', '<tmp>/pytest-of-<user>/pytest-4401/test_the_fac...31s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-4401/test_the_factory_s_git_calls_g0', 'rev
    1 failed in 0.47s

### Call 29

Command:
    git diff --stat && uv run --group dev pytest -q tests/test_land.py::test_the_factory_s_git_calls_get_git_env
Exit: 0
Output:
     plugins/factory/scripts/autopilot.py |  2 +-
     plugins/factory/scripts/factory.py   | 18 ++++++--
     plugins/factory/scripts/landing.py   | 17 +++++---
     scripts/closing.py                   | 11 ++---
     scripts/retro.py                     |  7 +--
     scripts/sdlc.py                      | 49 ++++++++++++++-------
     scripts/updates.py                   |  2 +-
     tests/test_land.py                   | 35 +++++++++++++++
     tests/test_modules.py                | 83 ++++++++++++++++++++++++++++++++++++
     tests/test_windows.py                | 27 ++++++++++++
     10 files changed, 214 insertions(+), 37 deletions(-)
    .                                                                        [100%]
    1 passed in 18.35s

### Call 30

Command:
    python3 - <<'EOF'
    p='tests/test_adoption.py'
    s=open(p).read()
    anchor='''# ---------------------------------------------------------------- the plugin closing its own'''
    new='''@pytest.mark.skipif(os.name == "nt", reason="the fake python and the hooks are shebang scripts")
    def test_a_git_hook_finds_the_persons_python(tmp_path: Path) -> None:
        """333 R5: started as the skills start it, `uv run --script`, the script's own git calls fire
        the host's hooks with the person's `PATH`: a hook calling a bare `python` gets the person's,
        from `new`'s `worktree add` (`post-checkout`) and close's `Close` commit (`pre-commit`)."""
        bin_dir = tmp_path / "bin"
        bin_dir.mkdir()
        fake = bin_dir / "python"
        fake.write_text("#!/bin/sh\\necho the-persons-python\\n", encoding="utf-8", newline="\\n")
        fake.chmod(0o755)
        log = tmp_path / "hooks.log"
        root = tmp_path / "host"
        root.mkdir()
        (root / ".gitignore").write_text(".claude/worktrees/\\n", encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")

        def hook(name: str) -> None:
            made = root / ".git" / "hooks" / name
            made.write_text(
                f"#!/bin/sh\\npython -c 'import sys; print(sys.prefix)' >> '{log}'\\n",
                encoding="utf-8",
                newline="\\n",
            )
            made.chmod(0o755)

        path = os.pathsep.join([str(bin_dir), os.environ["PATH"]])
        hook("post-checkout")
        made = _run(root, "new", "hooked", "--tier", "1", "--worktree", path=path)
        assert made.returncode == 0, made.stderr
        tree = root / ".claude" / "worktrees" / "001-hooked"
        intent = tree / ".sdlc" / "work" / "001-hooked" / "intent.md"
        intent.write_text(
            intent.read_text(encoding="utf-8").replace("impact:\\n", "impact: none\\n", 1),
            encoding="utf-8",
            newline="\\n",
        )
        (tree / "hooked.txt").write_text("the change itself\\n", encoding="utf-8", newline="\\n")
        assert _run(tree, "ship", "001", "--add", "hooked.txt", path=path).returncode == 0
        _git(tree, "commit", "-q", "-m", "ship 001")
        hook("pre-commit")
        closed = _run(root, "close", "001", path=path)
        assert closed.returncode == 0, closed.stdout + closed.stderr
        lines = log.read_text(encoding="utf-8").splitlines()
        assert len(lines) >= 2 and set(lines) == {"the-persons-python"}, lines


    '''
    assert s.count(anchor)==1
    open(p,'w').write(s.replace(anchor,new+anchor))
    EOF
    cp scripts/sdlc.py /tmp/333-sdlc.py && cp scripts/closing.py /tmp/333-closing.py && python3 - <<'EOF'
    for p,o,n in (('scripts/sdlc.py','''        encoding="utf-8",
            env=git_env(),
        )
        return (tree, None)''','''        encoding="utf-8",
        )
        return (tree, None)'''),('scripts/closing.py','encoding="utf-8", env=sdlc.git_env())  # fmt: skip\n            if made.returncode != 0:\n                return undo','encoding="utf-8")  # fmt: skip\n            if made.returncode != 0:\n                return undo')):
        s=open(p).read(); assert s.count(o)==1,(p); open(p,'w').write(s.replace(o,n))
    EOF
    uv run --group dev pytest -q tests/test_adoption.py::test_a_git_hook_finds_the_persons_python 2>&1 | grep -E "^E  |passed|failed" | head -4; cp /tmp/333-sdlc.py scripts/sdlc.py && cp /tmp/333-closing.py scripts/closing.py
Exit: 0
Output:
    E       AssertionError: ['<home>/.cache/uv/environments-v2/sdlc-d2ff4307a80ae09e', '<home>/.cache/uv/environments-v2/sdlc-d2ff4307a80ae09e']
    E       assert (2 >= 2 and {'/Users/jafa...4307a80ae09e'} == {'the-persons-python'}
    E        +  where 2 = len(['<home>/.cache/uv/environments-v2/sdlc-d2ff4307a80ae09e', '<home>/.cache/uv/environments-v2/sdlc-d2ff4307a80ae09e'])
    E

### Call 31

Command:
    uv run --group dev pytest -q tests/test_adoption.py::test_a_git_hook_finds_the_persons_python
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.81s

### Call 32

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    o='''        assert "host_env()" in text, f"{path.name} doesn't name host_env() (332 R10)"
    '''
    n=o+'''    assert "git_env()" in (ROOT / "AGENTS.md").read_text(encoding="utf-8"), "333 R9"
    '''
    assert s.count(o)==1
    s=s.replace(o,n).replace('''    """293 R12, 332 R10: the factory README and AGENTS.md name `parking.py`, `child_env()` and
        `host_env()`, and leave''','''    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `parking.py`, `child_env()`
        and `host_env()`, AGENTS.md `git_env()` too, and leave''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_the_docs_point_to_the_parking_module 2>&1 | tail -1; grep -n "core's host commands get too (332)" AGENTS.md
Exit: 0
Output:
    1 error in 0.04s
    406:environment without the plugin's own virtual environment that core's host commands get too (332);

### Call 33

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_the_docs_point_to_the_parking_module 2>&1 | grep -E "Error|error" | head -5; sed -n 612,628p tests/test_modules.py
Exit: 0
Output:
    E   IndentationError: unexpected indent
    1 error in 0.04s
                 "retry", "park --wait", "park --clear", "stage: test", "depends_on:")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc]
        assert not missing, f"parking.py's docstring lacks {missing}"


    def test_the_docs_point_to_the_parking_module() -> None:
        """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `parking.py`, `child_env()`
        and `host_env()`, AGENTS.md `git_env()` too, and leave the park's rules to the module's docstring: neither names a function
        it defines."""
        functions = set(_functions(_tree(PARKING_PY)))
        for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
            text = path.read_text(encoding="utf-8")
            assert "parking.py" in text, f"{path.name} doesn't name parking.py"
            assert "child_env()" in text, f"{path.name} doesn't name child_env()"
            assert "host_env()" in text, f"{path.name} doesn't name host_env() (332 R10)"
        assert "git_env()" in (ROOT / "AGENTS.md").read_text(encoding="utf-8"), "333 R9"
            named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))

### Call 34

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    pairs=[('''    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `parking.py`, `child_env()`
        and `host_env()`, AGENTS.md `git_env()` too, and leave the park's rules to the module's docstring: neither names a function
        it defines."""''','''    """293 R12, 332 R10, 333 R9: the factory README and AGENTS.md name `parking.py`, `child_env()`
        and `host_env()`, AGENTS.md `git_env()` too, and leave the park's rules to the module's
        docstring: neither names a function it defines."""'''),
    ('''    assert "git_env()" in (ROOT / "AGENTS.md").read_text(encoding="utf-8"), "333 R9"
            named = sorted(f for f in functions if re.search(rf"(?<![\\w.]){re.escape(f)}\\(\\)", text))
            assert not named, f"{path.name} names {named}: leave them to parking.py's docstring"
    ''','''        named = sorted(f for f in functions if re.search(rf"(?<![\\w.]){re.escape(f)}\\(\\)", text))
            assert not named, f"{path.name} names {named}: leave them to parking.py's docstring"
        assert "git_env()" in (ROOT / "AGENTS.md").read_text(encoding="utf-8"), "333 R9"
    ''')]
    for o,n in pairs:
        assert s.count(o)==1,o; s=s.replace(o,n)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_the_docs_point_to_the_parking_module 2>&1 | grep -E "^E  |passed|failed"|head -3; sed -n 400,410p AGENTS.md
Exit: 0
Output:
    E       AssertionError: 333 R9
    E       assert 'git_env()' in '# AGENTS.md\n\nThis file provides guidance to coding agents, Claude Code included, when working with code in this\nre...  matching `LICENSE`.\n\nTests load `scripts/sdlc.py` by path with `importlib`, since it
    E        +  where '# AGENTS.md\n\nThis file provides guidance to coding agents, Claude Code included, when working with code in this\nre...  matching `LICENSE`.\n\nTests load `scripts/sdlc.py` by path with `importlib`, since it is not an in
    for a park (`now`, which its caller may give): a host's check exiting the base branch's
    `[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops, by the rules
    `plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with
    `ready`'s list; every host command and agent session the factory starts gets its environment
    from `child_env()`, which leaves out the loops' markers and starts from `host_env()`, the
    environment without the plugin's own virtual environment that core's host commands get too (332);
    `STEPS` and the factory README's
    table bound every step. A builder report and a behaviour check end with `## Evidence`, citing
    the commands their claims rest on, which `evidence_problems()` alone judges against the record
    `agent` writes from the session's own stream (`build/*.evidence.md`, vouched), never the reply's

### Call 35

Command:
    python3 - <<'EOF'
    def sub(p,o,n):
        s=open(p).read(); assert s.count(o)==1,(p,o); open(p,'w').write(s.replace(o,n))
    sub('AGENTS.md','''environment without the plugin's own virtual environment that core's host commands get too (332);
    ''','''environment without the plugin's own virtual environment that core's host commands get too (332),
    and every git call either script makes gets `git_env()`, `host_env()` with the call's own values
    over it, so a hook git fires finds the person's `python` (333);
    ''')
    sub('scripts/sdlc.py','''    variable's name in any case. `factory.py` and `trackers/command.py` keep copies, pinned."""''','''    variable's name in any case. Every git call takes it too, through `git_env()` (333), so a
        hook git fires finds the same `python`. `factory.py` and `trackers/command.py` keep copies,
        pinned."""''')
    sub('plugins/factory/scripts/factory.py','''    this doesn't reach: git and its hooks, and `sdlc.py`.''','''    this doesn't reach: git and its hooks, which get `git_env()` (333), and `sdlc.py`.''')
    EOF
    uv run --group dev pytest -q tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s 2>&1 | tail -1; sed -n 5728,5740p plugins/factory/scripts/factory.py
Exit: 0
Output:
    2 passed in 0.85s
        return None


    def child_env(jobs: int | None = None) -> dict[str, str]:
        """The environment for every host command and agent session the factory starts (293): the
        check and the build, the worktree setup, the UI server, the screenshot command and `claude`.
        This one without the loops' markers (`AUTOPILOT_RUN_ENV`, `landing.TRAIN_RUN_ENV`), even when
        they are set here, so no host command or agent, nor anything it runs, is ever one of a loop's
        own children (216 R2); with `jobs`, `SDLC_CPUS` set to its share over any value already set
        (237 R3), and without, `SDLC_CPUS` as this process has it. `take_markers()` still guards what
        this doesn't reach: git and its hooks, which get `git_env()` (333), and `sdlc.py`. Never `ROUND_ENV` either, which only
        `_run_check()` sets, for a round check (321 R5). It starts from `host_env()`, so none of
        them finds the plugin's own virtual environment on `PATH` (332)."""

### Call 36

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    392 files already formatted

### Call 37

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 333
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/333-git-hooks-without-plugin-env/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 38

Command:
    python3 - <<'EOF'
    p='.sdlc/work/333-git-hooks-without-plugin-env/plan.md'
    s=open(p).read()
    pairs=[("""- Tests: `tests/test_windows.py` (R1 new test, R2 pin), `tests/test_modules.py` (R3/R4/R8 static
      test, R6/R7 behaviour test, R9 doc assertion), `tests/test_adoption.py` (R5 real hook).""","""- Tests: `tests/test_windows.py` (R1 new test, R2 pin), `tests/test_modules.py` (R3/R4/R8 static
      test, its floor 31, the git children found when built; R9 doc assertion), `tests/test_land.py`
      (R6/R7 behaviour test, beside the factory it loads), `tests/test_adoption.py` (R5 real hook).
    - `scripts/closing.py`'s two `_close_commit` calls are kept to their old line count, since
      `test_close_is_a_sequence_of_named_steps` caps a function at 100 lines."""),
    ("""- R6, R7: `tests/test_modules.py::test_the_factory_s_git_calls_get_git_env`""","""- R6, R7: `tests/test_land.py::test_the_factory_s_git_calls_get_git_env`""")]
    for o,n in pairs:
        assert s.count(o)==1,o; s=s.replace(o,n)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    uv run --group dev pytest -q tests/test_windows.py::test_git_env_is_host_env_with_its_overrides tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s tests/test_modules.py::test_every_git_call_gets_git_env tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_modules.py::test_close_is_a_sequence_of_named_steps tests/test_land.py::test_the_factory_s_git_calls_get_git_env tests/test_adoption.py::test_a_git_hook_finds_the_persons_python
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed in 3.39s

