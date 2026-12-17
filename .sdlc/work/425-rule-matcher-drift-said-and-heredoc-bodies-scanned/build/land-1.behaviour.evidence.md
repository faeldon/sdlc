# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 055c71e5-8e88-4e03-9dbc-a8872d701468
Task: land-review

### Call 1

Command:
    d=.sdlc/work/425-rule-matcher-drift-said-and-heredoc-bodies-scanned; ls -R $d; git diff --stat 1f138026fb7032ed5b38a3e7d366f2b07db81bb8...HEAD; echo cpus $SDLC_CPUS
Exit: 0
Output:
     .../runs/mend-causes                               |    1 +
     .../runs/mended                                    |    1 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    3 +
     .../runs/step.md                                   |    6 +
     AGENTS.md                                          |    4 +-
     docs/REFERENCE.md                                  |    6 +-
     plugins/factory/README.md                          |   20 +-
     plugins/factory/scripts/factory.py                 |   51 +-
     plugins/factory/skills/build/SKILL.md              |    6 +-
     scripts/factory_records.py                         |   32 +
     scripts/guard.py                                   |   74 +-
     scripts/sdlc.py                                    |   19 +-
     tests/test_gate_queue.py                           |   28 +
     tests/test_guard.py                                |   70 ++
     tests/test_machine.py                              |   92 ++
     tests/test_modules.py                              |    4 +
     54 files changed, 3526 insertions(+), 22 deletions(-)
    cpus 1

### Call 2

Command:
    git diff 1f138026fb7032ed5b38a3e7d366f2b07db81bb8...HEAD -- scripts plugins tests AGENTS.md docs
Exit: 0
Output:
    +strip and `status`'s `Machine` line (`machine_use()`, 359, 366), and the `claude` version the
    +newest per-command session ran under (`CLAUDE_SEEN`), for `status`'s newer-`claude` note (425),
    +never removing one but the hand
     gate's own, and, at ship's yes alone, ticks a run's open
     defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and reads
     the train's run lock, for the board and `status` (`train_run_held()`), the train log in the git
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index c8bfa5ed..45946be4 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -566,7 +566,11 @@ where `sdlc` is enabled:
       subshell, `$(…)` or backticks, or in a heredoc or string fed to a shell (`bash <<EOF`,
       `sh -c "…"`, `eval "…"`). Text the call only writes is not a run: a quoted heredoc (an issue
       body written with `cat > body.md <<'EOF'`), a quoted argument (`git commit -m "…"`), a
    -  comment. A line the guard can't parse is refused only where it runs a step in the plain form.
    +  comment. A quoted heredoc fed to a shell whose body won't parse whole (an apostrophe in prose)
    +  is read as the shell reads its script, lines gathered until they parse; from a quote that never
    +  closes to the end of the body (or past 200 gathered lines) it is matched on its text, a mention
    ...
    </persisted-output>

### Call 3

Command:
    d=.sdlc/work/425-rule-matcher-drift-said-and-heredoc-bodies-scanned; cat $d/decisions.md $d/decision.md $d/build/land-1.gate.md $d/reviews/round-2/behaviour.md; ls $d/checks.md 2>&1
Exit: 1
Output:
    t.unlink(); d.rmdir()
    '
    $ uv run --quiet --group dev python -B -c '
    import json, subprocess, tempfile, pathlib, shutil, os
    d = pathlib.Path(tempfile.mkdtemp(prefix="beh425-"))
    run = lambda *a: subprocess.run(a, cwd=d, capture_output=True, text=True, encoding="utf-8")
    run("git","init","-q","-b","main")
    (d/".sdlc").mkdir(); (d/".sdlc/config.toml").write_text("", encoding="utf-8", newline="\n")
    run("git","add","."); run("git","-c","user.email=x@x","-c","user.name=x","commit","-qm","init")
    s = str(pathlib.Path("scripts/sdlc.py").resolve())
    for v in ["2.1.345", "2.1.346", "2.1.400"]:
        (d/".git/sdlc-factory-claude-seen.json").write_text(json.dumps({"version": v}), encoding="utf-8", newline="\n")
        p = run("uv","run","--quiet","--script",s,"status")
        lines = [l for l in p.stdout.splitlines() if "Machine" in l or "claude" in l]
        print(v, p.returncode, lines)
    shutil.rmtree(d)
    '
    $ uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_guard.py tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py -k "heredoc or unparsed or claude or rules or newer or records"
    ```
    ls: .sdlc/work/425-rule-matcher-drift-said-and-heredoc-bodies-scanned/checks.md: No such file or directory

### Call 4

Command:
    uv run --quiet --group dev python -B -c '
    import json, subprocess, sys, tempfile, pathlib, shutil
    d = pathlib.Path(tempfile.mkdtemp(prefix="beh425-"))
    t = d / "t.jsonl"
    t.write_text(json.dumps({"type":"user","message":{"role":"user","content":"<command-name>/sdlc:status</command-name>"}}) + "\n", encoding="utf-8", newline="\n")
    R = "uv run --quiet --script /x/sdlc.py new x"
    q = chr(39)
    P = "echo we don" + q + "t wait"
    def h(*l, sh="bash", o="<<" + q + "EOF" + q): return "\n".join([sh + " " + o, *l, "EOF"])
    cases = [("sudo", h(P, "sudo " + R)), ("env dq sh", h(P, "env A=1 " + R, sh="sh", o="<<\"EOF\"")), ("tab zsh path", h(P, "/usr/bin/sudo " + R, sh="zsh", o="<<-" + q + "EOF" + q)), ("comment-backslash", h(P, "# clean up \\", R)), ("spanning", h("echo " + q + "a", "b" + q + "; " + R + "; echo " + q + "c", "d" + q, P)), ("prose only", h(P)), ("prose then mention", h(P) + "\ngit commit -m \"a; sdlc.py new x\""), ("unquoted plain", h(P, R, o="<<EOF")), ("cat", h(P, "sudo " + R, sh="cat"))]
    for name, c in cases:
        p = subprocess.run([sys.executable, "-B", "scripts/guard.py"], input=json.dumps({"hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":{"command":c},"transcript_path":str(t),"cwd":str(pathlib.Path.cwd())}), capture_output=True, text=True, encoding="utf-8")
        out = p.stdout.strip()
        print(name, p.returncode, json.loads(out)["hookSpecificOutput"]["permissionDecision"] if out else "(silent)", p.stderr[-300:])
    shutil.rmtree(d)
    '
Exit: 0
Output:
    sudo 0 deny
    env dq sh 0 deny
    tab zsh path 0 deny
    comment-backslash 0 deny
    spanning 0 deny
    prose only 0 (silent)
    prose then mention 0 (silent)
    unquoted plain 0 deny
    cat 0 (silent)

### Call 5

Command:
    uv run --quiet --group dev python -B -c '
    import json, subprocess, tempfile, pathlib, shutil
    d = pathlib.Path(tempfile.mkdtemp(prefix="beh425-"))
    run = lambda *a: subprocess.run(a, cwd=d, capture_output=True, text=True, encoding="utf-8")
    run("git","init","-q","-b","main")
    (d/".sdlc").mkdir(); (d/".sdlc/config.toml").write_text("", encoding="utf-8", newline="\n")
    run("git","add","."); run("git","-c","user.email=x@x","-c","user.name=x","commit","-qm","init")
    s = str(pathlib.Path("scripts/sdlc.py").resolve())
    for v in ["2.1.345", "2.1.346", "2.1.400"]:
        (d/".git/sdlc-factory-claude-seen.json").write_text(json.dumps({"version": v}), encoding="utf-8", newline="\n")
        p = run("uv","run","--quiet","--script",s,"status")
        lines = p.stdout.splitlines()
        i = next((k for k, l in enumerate(lines) if "Machine" in l), None)
        print(v, p.returncode, lines[i:i+2] if i is not None else "no Machine section")
    shutil.rmtree(d)
    '
Exit: 0
Output:
    2.1.345 0 no Machine section
    2.1.346 0 no Machine section
    2.1.400 0 ['■ Machine', "    ⚠  claude 2.1.400 is newer than 2.1.346, the newest whose Bash rule matching was rechecked: per-command holds still read Bash rules as matching the agent's own command; a person rechecks it by the recipe in the

### Call 6

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_guard.py tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py -k "heredoc or unparsed or newer or confirmed_version or per_command_holds_record or start_says_a_newer or machine_records_names"
Exit: 0
Output:
    ..........................................                               [100%]
    42 passed, 700 deselected in 2.77s

