# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8aaf8d2d-28f6-4719-bd36-52c49cbc1a27
Task: review

### Call 1

Command:
    cd .sdlc/work/425-rule-matcher-drift-said-and-heredoc-bodies-scanned; ls -R; cat intent.md spec.md decisions.md checks.md 2>/dev/null; cat build/round-1.gate.md; git log --oneline -8; echo $SDLC_CPUS
Exit: 0
Output:
        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    6f0a2d24 Close 423-stopping-nits-carried-powershell-writes-counted-nits-read-once
    1e57ace6 A nit that predicts a stop is carried, PowerShell's file writes are counted, and open-seed reads the nits once
    2b2b7a08 Close 420-scratch-repos-never-gc-and-git-failures-say-why
    6ec289c2 Scratch repos never run git's background gc, and a failing git call in a test says why
    8f592bd3 Update 2026-12-10-13
    e2058c41 Close 419-a-reviewer-that-could-not-run-is-asked-again
    55c53086 A reviewer that couldn't run is asked again, never a dead stop
    80d5ce87 Close 410-say-one-thing-about-each-small-reading
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/425-rule-matcher-drift-said-and-heredoc-bodies-scanned; git status --short; git diff 6f0a2d24 -- . ':!.sdlc/work'
Exit: 0
Output:
    +++ b/plugins/factory/README.md
    @@ -392,7 +392,25 @@ spec.
       `allow` rules leave holds per command, and nothing is newly allowed or refused in what that
       capture shows. A newer `claude` holds per command on the same reading, and the session audit
       (`sdlc-factory-command-slots-off.json`, below) is the guard should a later version bind
    -  otherwise. A host's `deny`
    +  otherwise. Nothing checks the reading on a newer `claude` by itself, so the factory says so:
    +  each per-command session records the `claude` it ran under in
    +  `sdlc-factory-claude-seen.json` in the git common dir, from the version it already read, and
    +  while that is newer than the newest one rechecked (`RULES_MATCH_CONFIRMED`, 2.1.346), `agent`'s
    +  `note`, `start`'s `warnings` and `status`, under `■ Machine`, each say so in one line. The holds
    +  behave as before and nothing is refused. Rechecking is a person's step: in an empty scratch
    +  folder, run a nested `claude -p --output-format stream-json --verbose --setting-sources ''
    +  --strict-mcp-config --permission-prompts none --permission-mode <mode>` session, once under
    +  `default` and once under `bypassPermissions`, its `--settings` holding allow
    +  `Bash(touch sdlc-allowed:*)`, deny `Bash(touch sdlc-denied:*)` and ask
    +  `Bash(touch sdlc-asked:*)`, and `CLAUDE_CODE_SHELL_PREFIX` naming a script that appends its
    +  argument to a log and then runs it; ask it to run `touch sdlc-allowed`, `touch sdlc-denied`,
    ...
    </persisted-output>

### Call 3

Command:
    grep -n "def _call\|def cmd\|def _decide\|def _transcript\|^RUN\b\|^RUN =\|^SCRIPT" -A14 tests/test_guard.py | head -150; grep -n "^def main" -A40 scripts/guard.py
Exit: 0
Output:
    403-        pytest.param(f"diff <({RUN}) b", id="process-substitution"),
    570:def main(raw: bytes | None = None) -> int:
    571-    """Read the hook's JSON from stdin, print a decision or nothing, exit 0 always."""
    572-    try:
    573-        data = sys.stdin.buffer.read() if raw is None else raw
    574-        payload = json.loads(data.decode("utf-8", errors="replace"))
    575-    except (ValueError, OSError):
    576-        return 0
    577-    try:
    578-        found = decide(payload)
    579-    except Exception:
    580-        return 0
    581-    if found is not None:
    582-        sys.stdout.write(json.dumps(found) + "\n")
    583-        sys.stdout.flush()
    584-    return 0
    585-
    586-
    587-if __name__ == "__main__":
    588-    sys.exit(main())

### Call 4

Command:
    S=$(mktemp -d) && cat > "$S/e2e.py" <<'PY'
    import json, subprocess, sys
    cases = {
     "sudo after apostrophe": "bash <<'EOF'\necho we don't wait\nsudo uv run --script sdlc.py new x\nEOF",
     "env, sh": "sh <<'EOF'\necho we don't wait\nenv A=1 python3 /opt/x/sdlc.py new x\nEOF",
     "zsh dq": "zsh <<\"EOF\"\necho we don't wait\nsudo sdlc.py new x\nEOF",
     "dash tab": "bash <<-'EOF'\n\techo we don't wait\n\tsudo sdlc.py new x\n\tEOF",
     "prose only": "bash <<'EOF'\necho we don't wait\nEOF",
     "not a shell": "cat <<'EOF'\necho we don't wait\nsudo sdlc.py new x\nEOF",
    }
    for k, c in cases.items():
        r = subprocess.run([sys.executable, "scripts/guard.py"], input=json.dumps({"tool_name":"Bash","tool_input":{"command":c}}), capture_output=True, text=True)
        d = json.loads(r.stdout)["hookSpecificOutput"]["permissionDecision"] if r.stdout.strip() else "nothing"
        print(f"{k}: exit {r.returncode}, {d}")
    PY
    echo $S
Exit: 0
Output:
    <tmp>/tmp.IE8nuA6HCD

### Call 5

Command:
    python3 <tmp>/tmp.IE8nuA6HCD/e2e.py
Exit: 0
Output:
    sudo after apostrophe: exit 0, ask
    env, sh: exit 0, ask
    zsh dq: exit 0, ask
    dash tab: exit 0, ask
    prose only: exit 0, nothing
    not a shell: exit 0, ask

### Call 6

Command:
    grep -n "^def _write\|^def cmd\|^from\|^import\|_write =\|cmd =" -A14 tests/test_guard.py | head -70
Exit: 0
Output:
    14:import sys
    15:from pathlib import Path
    16-
    17:import pytest
    18:from test_metrics import _skill_call, _write, asst, cmd, result, tool, user
    19:from test_skills import SKILLS, _bash_rules, _plugin
    20-
    21-pytestmark = pytest.mark.portable
    22-
    23-ROOT = Path(__file__).resolve().parents[1]
    24-GUARD_PY = ROOT / "scripts" / "guard.py"
    25-SDLC_PY = ROOT / "scripts" / "sdlc.py"
    26-SCRIPT = '"${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py'
    27-
    28-
    29-def _load(name: str, path: Path):
    30-    spec = importlib.util.spec_from_file_location(name, path)
    31-    mod = importlib.util.module_from_spec(spec)
    32-    spec.loader.exec_module(mod)
    33-    return mod

### Call 7

Command:
    grep -n "^def _write\|^def cmd\|^def user\|^def _rec\|^def _line\|^def _ts" -A16 tests/test_metrics.py
Exit: 0
Output:
    56-    return {"type": "assistant", "timestamp": _at(t), "gitBranch": branch,
    57-            "message": {"id": mid, "content": content, "usage": usage}}  # fmt: skip
    --
    69:def _write(folder: Path, name: str, entries: list[dict]) -> Path:
    70-    folder.mkdir(parents=True, exist_ok=True)
    71-    path = folder / f"{name}.jsonl"
    72-    path.write_text("\n".join(json.dumps(e) for e in entries) + "\n", encoding="utf-8")
    73-    return path
    74-
    75-
    76-def _events(tmp_path: Path, *sessions: list[dict], check: str | None = "./check.sh") -> list:
    77-    folder = tmp_path / "projects" / "-made-up-repo"
    78-    for n, entries in enumerate(sessions):
    79-        _write(folder, f"s{n}", entries)
    80-    return metrics.read_events([folder], BRANCH, "012", check)
    81-
    82-
    83-def _summary(events: list, deps: dict | None = None, way: str = "manual", tier: int = 2):
    84-    return metrics.summarize(events, deps or {}, CFG, way, tier)
    85-

### Call 8

Command:
    S=<tmp>/tmp.IE8nuA6HCD; cat > "$S/e2e2.py" <<'PY'
    import json, subprocess, sys, pathlib
    t = pathlib.Path(__file__).parent / "s.jsonl"
    t.write_text(json.dumps({"type":"user","timestamp":"2026-12-17T10:00:00.000Z","gitBranch":"x","message":{"content":"<command-name>/sdlc:status</command-name>\n<command-args></command-args>"}}) + "\n")
    run = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py new x'
    p = "echo we don't wait"
    cases = {
     "sudo after apostrophe": f"bash <<'EOF'\n{p}\nsudo {run}\nEOF",
     "env, sh": f"sh <<'EOF'\n{p}\nenv A=1 {run}\nEOF",
     "zsh dq": f"zsh <<\"EOF\"\n{p}\nsudo {run}\nEOF",
     "dash tab": f"bash <<-'EOF'\n\t{p}\n\tsudo {run}\n\tEOF",
     "path, continuation": f"bash <<'EOF'\n{p}\nsudo python3 /opt/x/sdlc.py \\\n new x\nEOF",
     "prose only": f"bash <<'EOF'\n{p}\nEOF",
     "not a shell": f"cat <<'EOF'\n{p}\nsudo {run}\nEOF",
     "unquoted, sudo (as before)": f"bash <<EOF\n{p}\nsudo {run}\nEOF",
     "unquoted, plain (as before)": f"bash <<EOF\n{p}\n{run}\nEOF",
    }
    for k, c in cases.items():
        r = subprocess.run([sys.executable, "scripts/guard.py"], input=json.dumps({"tool_name":"Bash","tool_input":{"command":c},"transcript_path":str(t)}), capture_output=True, text=True)
        d = json.loads(r.stdout)["hookSpecificOutput"]["permissionDecision"] if r.stdout.strip() else "nothing"
        print(f"{k}: exit {r.returncode}, {d}")
    PY
    python3 "$S/e2e2.py"
Exit: 0
Output:
    sudo after apostrophe: exit 0, ask
    env, sh: exit 0, ask
    zsh dq: exit 0, ask
    dash tab: exit 0, ask
    path, continuation: exit 0, nothing
    prose only: exit 0, nothing
    not a shell: exit 0, ask
    unquoted, sudo (as before): exit 0, ask
    unquoted, plain (as before): exit 0, ask

### Call 9

Command:
    grep -n "^def decide" -A75 scripts/guard.py
Exit: 0
Output:
    569-
    570-def main(raw: bytes | None = None) -> int:
    571-    """Read the hook's JSON from stdin, print a decision or nothing, exit 0 always."""
    572-    try:
    573-        data = sys.stdin.buffer.read() if raw is None else raw
    574-        payload = json.loads(data.decode("utf-8", errors="replace"))
    575-    except (ValueError, OSError):
    576-        return 0
    577-    try:
    578-        found = decide(payload)
    579-    except Exception:
    580-        return 0
    581-    if found is not None:
    582-        sys.stdout.write(json.dumps(found) + "\n")
    583-        sys.stdout.flush()
    584-    return 0
    585-
    586-
    587-if __name__ == "__main__":
    588-    sys.exit(main())

### Call 10

Command:
    S=<tmp>/tmp.IE8nuA6HCD; cat > "$S/dbg.py" <<'PY'
    import importlib.util, sys, pathlib
    s = importlib.util.spec_from_file_location("g", "scripts/guard.py"); g = importlib.util.module_from_spec(s); s.loader.exec_module(g)
    p = "echo we don't wait"
    for c in [f"cat <<'EOF'\n{p}\nsudo python3 sdlc.py new x\nEOF", f"bash <<'EOF'\n{p}\nsudo python3 /opt/x/sdlc.py \\\n new x\nEOF"]:
        print(repr(c), g.NAMED_RE.findall(c), g.run_steps(c))
    m = g._metrics()
    e = m._lines(pathlib.Path(__file__).parent / "s.jsonl")
    print(e)
    if e is not None: print(g.active_skill(e, m))
    print(m._lines.__doc__)
    PY
    python3 "$S/dbg.py"
Exit: 1
Output:
    "cat <<'EOF'\necho we don't wait\nsudo python3 sdlc.py new x\nEOF" ['new'] ['new']
    "bash <<'EOF'\necho we don't wait\nsudo python3 /opt/x/sdlc.py \\\n new x\nEOF" ['new'] []
    Traceback (most recent call last):
      File "<tmp>/tmp.IE8nuA6HCD/dbg.py", line 6, in <module>
        m = g._metrics()
      File "scripts/guard.py", line 476, in _metrics
        spec.loader.exec_module(mod)
      File "<frozen importlib._bootstrap_external>", line 850, in exec_module
      File "<frozen importlib._bootstrap>", line 228, in _call_with_frames_removed
      File "<path-to-clone>/.claude/worktrees/425-rule-matcher-drift-said-and-heredoc-bodies-scanned/scripts/metrics.py", line 260, in <module>
        TOKEN_KEYS = <redacted>, ("in", "cache_create", "cache_read", "out"), strict=True))
    TypeError: zip() takes no keyword arguments

### Call 11

Command:
    uv run --quiet --group dev python <tmp>/tmp.IE8nuA6HCD/e2e2.py
Exit: 0
Output:
    sudo after apostrophe: exit 0, deny
    env, sh: exit 0, deny
    zsh dq: exit 0, deny
    dash tab: exit 0, deny
    path, continuation: exit 0, deny
    prose only: exit 0, nothing
    not a shell: exit 0, nothing
    unquoted, sudo (as before): exit 0, nothing
    unquoted, plain (as before): exit 0, deny

### Call 12

Command:
    S=<tmp>/tmp.IE8nuA6HCD; cat > "$S/status.py" <<'PY'
    import json, os, pathlib, subprocess, tempfile
    d = pathlib.Path(tempfile.mkdtemp(dir=pathlib.Path(__file__).parent))
    script = str(pathlib.Path("scripts/sdlc.py").resolve())
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    g = lambda *a: subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=d, check=True, capture_output=True)
    g("init", "-q", "-b", "main")
    (d / ".sdlc").mkdir()
    (d / ".sdlc/config.toml").write_text("")
    g("add", "-A"); g("commit", "-q", "-m", "init")
    for v in (None, "2.1.346", "2.1.347"):
        if v: (d / ".git/sdlc-factory-claude-seen.json").write_text(json.dumps({"version": v}))
        r = subprocess.run(["uv", "run", "--quiet", "--script", script, "status"], cwd=d, env=env, capture_output=True, text=True)
        print(f"===== seen={v} exit {r.returncode}\n{r.stdout}{r.stderr}")
    PY
    python3 "$S/status.py"
Exit: 0
Output:
    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Machine
        ⚠  claude 2.1.347 is newer than 2.1.346, the newest whose Bash rule matching was rechecked: per-command holds still read Bash rules as matching the agent's own command; a person rechecks it by the recipe in the factory README's Per-comm

    ■ Setup: no record of the plugin version that set this repo up (now 1.15.0)  /sdlc:setup

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

### Call 13

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_machine.py::test_agent_says_a_newer_claude_in_its_note tests/test_machine.py::test_start_says_a_newer_claude_once tests/test_machine.py::test_a_claude_newer_than_the_confirmed_one_is_said tests/test_machine.py::test_per_command_holds_record_the_claude_they_ran_under tests/test_machine.py::test_the_confirmed_version_is_the_captures
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........                                                                [100%]
    9 passed in 5.50s

### Call 14

Command:
    python3 <tmp>/tmp.IE8nuA6HCD/status.py
Exit: 0
Output:
    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Machine
        ⚠  claude 2.1.347 is newer than 2.1.346, the newest whose Bash rule matching was rechecked: per-command holds still read Bash rules as matching the agent's own command; a person rechecks it by the recipe in the factory README's Per-comm

    ■ Setup: no record of the plugin version that set this repo up (now 1.15.0)  /sdlc:setup

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

