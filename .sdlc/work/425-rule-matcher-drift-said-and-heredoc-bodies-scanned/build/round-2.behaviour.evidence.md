# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e42c5066-b27e-4489-a1e1-870e748222c5
Task: review

### Call 1

Command:
    cd .sdlc/work/425-*; ls -R . ; cat intent.md checks.md decisions.md build/round-2.gate.md; git log --oneline -8; git status --short
Exit: 0
Output:
    1e57ace6 A nit that predicts a stop is carried, PowerShell's file writes are counted, and open-seed reads the nits once
    2b2b7a08 Close 420-scratch-repos-never-gc-and-git-failures-say-why
    6ec289c2 Scratch repos never run git's background gc, and a failing git call in a test says why
    8f592bd3 Update 2026-12-10-13
    e2058c41 Close 419-a-reviewer-that-could-not-run-is-asked-again
    55c53086 A reviewer that couldn't run is asked again, never a dead stop
    80d5ce87 Close 410-say-one-thing-about-each-small-reading
     M ../../../AGENTS.md
     M ../../../docs/REFERENCE.md
     M ../../../plugins/factory/README.md
     M ../../../plugins/factory/scripts/factory.py
     M ../../../plugins/factory/skills/build/SKILL.md
     M ../../../scripts/factory_records.py
     M ../../../scripts/guard.py
     M ../../../scripts/sdlc.py
     M ../../../tests/test_gate_queue.py
     M ../../../tests/test_guard.py
     M ../../../tests/test_machine.py
     M ../../../tests/test_modules.py
    ?? ./

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/425-rule-matcher-drift-said-and-heredoc-bodies-scanned && git diff scripts/guard.py tests/test_guard.py docs/REFERENCE.md AGENTS.md; git diff plugins/factory/scripts/factory.py scripts/sdlc.py scripts/factory_records.py plugins/factory/README.md
Exit: 0
Output:
    -    # The slots live holds take, by kind, and how they were admitted (366 R13): left out while
    -    # nothing holds any, which is most of the time.
    -    if (m := a.get("machine")) and m["used"]:
    +    # The slots live holds take, by kind, and how they were admitted (366 R13), and a newer
    +    # `claude`'s rule matching (425): left out while nothing holds any and the note is unset,
    +    # which is most of the time.
    +    if (m := a.get("machine")) and (m["used"] or m.get("rules")):
             kinds = ", ".join(f"{k} {n}" for k, n in m["by_kind"].items())
             by = m["by_admission"]
             print(
                 f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
                 f"slots by measured fit {by['fit']}, by fixed weight {by['weight']}"
    +            if m["used"]
    +            else "\n■ Machine"
             )
    +        if m.get("rules"):
    +            print(f"    ⚠  {m['rules']}")

         # Left out where releasing isn't set up and nothing has landed: most repos, most of the time.
         rel = a.get("release")

### Call 3

Command:
    python3 -B -c '
    import importlib.util as u
    s=u.spec_from_file_location("g","scripts/guard.py");g=u.module_from_spec(s);s.loader.exec_module(g)
    R="uv run --quiet --script /x/sdlc.py new x"
    P="echo we don" + chr(39) + "t wait"
    q=chr(39)
    def h(*l,sh="bash",o="<<'"'"'EOF'"'"'"): return "\n".join([sh+" "+o,*l,"EOF"])
    for name,c in [("comment",h(P,"# clean up \\",R)),("trailing",h(P,"cd /tmp  # then \\",R)),("spanning",h("echo "+q+"a","b"+q+"; "+R+"; echo "+q+"c","d"+q,P)),("sudo",h(P,"sudo "+R)),("env-dq",h(P,"env A=1 "+R,sh="sh",o="<<\"EOF\"")),("tab",h(P,"sudo "+R,sh="zsh",o="<<-'"'"'EOF'"'"'")),("path",h(P,"/usr/bin/env "+R)),("prose only",h(P)),("cat",h(P,"sudo "+R,sh="cat"))]:
        print(name, g.run_steps(c))
    '
Exit: 0
Output:
    comment ['new']
    trailing ['new']
    spanning ['new']
    sudo ['new']
    env-dq ['new']
    tab ['new']
    path ['new']
    prose only []
    cat ['new']

### Call 4

Command:
    python3 -B -c '
    import importlib.util as u
    s=u.spec_from_file_location("g","scripts/guard.py");g=u.module_from_spec(s);s.loader.exec_module(g)
    R="uv run --quiet --script /x/sdlc.py new x"
    for c in ["cat <<\x27EOF\x27\necho we don\x27t wait\nsudo "+R+"\nEOF", "cat <<\x27EOF\x27\nhello\nEOF"]:
        print(repr(c), g.run_steps(c))
        try:
            f=[]; g._scan(c,0,0,f); print(f)
        except Exception as e: print(type(e), e)
    '
Exit: 0
Output:
    "cat <<'EOF'\necho we don't wait\nsudo uv run --quiet --script /x/sdlc.py new x\nEOF" ['new']
    <class 'TypeError'> zip() takes no keyword arguments
    "cat <<'EOF'\nhello\nEOF" []
    <class 'TypeError'> zip() takes no keyword arguments

### Call 5

Command:
    uv run --quiet --group dev python -B -c '
    import importlib.util as u
    s=u.spec_from_file_location("g","scripts/guard.py");g=u.module_from_spec(s);s.loader.exec_module(g)
    R="uv run --quiet --script /x/sdlc.py new x"
    P="echo we don" + chr(39) + "t wait"
    q=chr(39)
    def h(*l,sh="bash",o="<<'"'"'EOF'"'"'"): return "\n".join([sh+" "+o,*l,"EOF"])
    for name,c in [("comment",h(P,"# clean up \\",R)),("trailing",h(P,"cd /tmp  # then \\",R)),("spanning",h("echo "+q+"a","b"+q+"; "+R+"; echo "+q+"c","d"+q,P)),("sudo",h(P,"sudo "+R)),("env-dq",h(P,"env A=1 "+R,sh="sh",o="<<\"EOF\"")),("tab",h(P,"sudo "+R,sh="zsh",o="<<-'"'"'EOF'"'"'")),("path",h(P,"/usr/bin/env "+R)),("prose only",h(P)),("cat",h(P,"sudo "+R,sh="cat"))]:
        print(name, g.run_steps(c))
    '
Exit: 0
Output:
    comment ['new', 'new']
    trailing ['new', 'new']
    spanning ['new', 'new']
    sudo ['new']
    env-dq ['new']
    tab ['new']
    path ['new']
    prose only []
    cat []

### Call 6

Command:
    uv run --quiet --group dev python -B -c '
    import json, subprocess, sys, tempfile, pathlib
    d = pathlib.Path(tempfile.mkdtemp(prefix="beh425-"))
    t = d / "t.jsonl"
    t.write_text(json.dumps({"type":"user","message":{"role":"user","content":"<command-name>/sdlc:status</command-name>"}}) + "\n", encoding="utf-8", newline="\n")
    R = "uv run --quiet --script /x/sdlc.py new x"
    P = "echo we don\x27t wait"
    def h(*l): return "\n".join(["bash <<\x27EOF\x27", *l, "EOF"])
    cases = [("sudo", h(P, "sudo " + R)), ("comment-backslash", h(P, "# clean up \\", R)), ("spanning", h("echo \x27a", "b\x27; " + R + "; echo \x27c", "d\x27", P)), ("prose only", h(P)), ("prose then mention", h(P) + "\ngit commit -m \"a; sdlc.py new x\"")]
    for name, c in cases:
        p = subprocess.run([sys.executable, "-B", "scripts/guard.py"], input=json.dumps({"hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":{"command":c},"transcript_path":str(t),"cwd":str(pathlib.Path.cwd())}), capture_output=True, text=True, encoding="utf-8")
        print(name, p.returncode, p.stdout.strip()[:300] or "(silent)")
    t.unlink(); d.rmdir()
    '
Exit: 0
Output:
    sudo 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "`sdlc.py new` is a step of /sdlc:intent, a skill only the person starts. Ask the person to start /sdlc:intent themselve
    comment-backslash 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "`sdlc.py new` is a step of /sdlc:intent, a skill only the person starts. Ask the person to start /sdlc:int
    spanning 0 {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny", "permissionDecisionReason": "`sdlc.py new` is a step of /sdlc:intent, a skill only the person starts. Ask the person to start /sdlc:intent thems
    prose only 0 (silent)
    prose then mention 0 (silent)

### Call 7

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_guard.py -k "heredoc or unparsed" tests/test_machine.py::test_rules_note tests/test_modules.py
Exit: 4
Output:
    ERROR: not found: <path-to-clone>/.claude/worktrees/425-rule-matcher-drift-said-and-heredoc-bodies-scanned/tests/test_machine.py::test_rules_note
    (no match in any of [<Module test_machine.py>])


    no tests ran in 0.10s

### Call 8

Command:
    grep -n "rules_note\|seen_note\|CLAUDE_SEEN\|2.1.34[67]" tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py
Exit: 0
Output:
    tests/test_machine.py:1783:    return {"claude": "2.1.346", "date": "2026-12-14", "how": "x", "runs": runs}
    tests/test_machine.py:2197:    """425: `rules_note()` says, in one line, that a `claude` newer than `RULES_MATCH_CONFIRMED`
    tests/test_machine.py:2200:    note = factory.rules_note(factory._version_text(version))
    tests/test_machine.py:2206:        assert factory.rules_note(odd) is None
    tests/test_machine.py:2212:    """425: a plan for per-command holds records the `claude` version it read in `CLAUDE_SEEN`,
    tests/test_machine.py:2213:    which `seen_note()` reads back; a fallback records nothing. No other `claude` call is made."""
    tests/test_machine.py:2215:    seen = _common(root) / factory.CLAUDE_SEEN
    tests/test_machine.py:2223:    assert factory.seen_note(text) == factory.rules_note(factory._version_text(NEWER))
    tests/test_machine.py:2226:    assert factory.seen_note(seen.read_text(encoding="utf-8")) is None
    tests/test_machine.py:2228:        assert factory.seen_note(odd) is None
    tests/test_machine.py:2238:    seen = _common(root) / factory.CLAUDE_SEEN
    tests/test_machine.py:2241:    assert warnings.count(factory.rules_note(factory._version_text(NEWER))) == 1, warnings
    tests/test_machine.py:2348:    [("2.1.346 (Claude Code)\n", (2, 1, 346)), ("10.0\n", (10, 0)), ("", None),
    tests/test_machine.py:2835:    said = factory.rules_note(factory._version_text(NEWER))
    tests/test_gate_queue.py:987:    seen = _common(root) / factory.CLAUDE_SEEN
    tests/test_gate_queue.py:995:    said = factory.rules_note(newer)
    tests/test_modules.py:1771:    machine |= {"RULES_MATCH_CONFIRMED", "CLAUDE_SEEN"}
    tests/test_modules.py:1772:    for name in ("rules_note", "seen_note"):

### Call 9

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_guard.py tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py -k "heredoc or unparsed or claude or rules or newer or records"
Exit: 0
Output:
    ........................................................................ [ 46%]
    ........................................................................ [ 92%]
    ............                                                             [100%]
    156 passed, 581 deselected in 16.98s

### Call 10

Command:
    uv run --quiet --group dev python -B -c '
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
Exit: 0
Output:
    2.1.345 0 []
    2.1.346 0 []
    2.1.400 0 ['■ Machine', "    ⚠  claude 2.1.400 is newer than 2.1.346, the newest whose Bash rule matching was rechecked: per-command holds still read Bash rules as matching the agent's own command; a person rechecks it by the recipe in the

