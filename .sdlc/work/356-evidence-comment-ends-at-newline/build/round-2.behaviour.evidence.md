# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 942e7f39-4c62-424d-bd7f-090e63b11182
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/356-evidence-comment-ends-at-newline; ls .sdlc/work/356-evidence-comment-ends-at-newline .sdlc/work/356-evidence-comment-ends-at-newline/*/; git log --oneline | head; git status --short
Exit: 0
Output:
    arbiter.sessions
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    667805c6 Close 355-machine-budget
    7ba33d9e One machine budget for the factory instead of separate contention knobs
    8e44abdb File 2026-12-13-12
    d9f37a6a Close 354-evidence-redact-host-patterns
    cc6ad9c5 A host can name what evidence records redact, so its own content check never ejects a change for a command the builder ran
    c02ef28b Close 352-evidence-heredoc-parts
    095c6763 A cited command from a call that holds a heredoc counts as run
    c6d53b20 Close 353-tests-ignore-global-git-config
    3017dae7 Tests read no global or system git config, so commit signing can't fail the suite
    f5f949c7 Retire 2026-12-13-5
     M plugins/factory/scripts/evidence.py
     M tests/test_evidence_record.py
    ?? .sdlc/work/356-evidence-comment-ends-at-newline/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/356-evidence-comment-ends-at-newline/.sdlc/work/356-evidence-comment-ends-at-newline; cat intent.md decisions.md notes.md build/round-2.gate.md build/round-2.md; ls reviews/round-1; cat reviews/round-1/behaviour.md; ls checks.md 2>/dev/null; git -C ../../.. diff
Exit: 0
Output:
    +        assert parts(whole) == [("", whole)], whole
    +
    +
    +def test_a_command_after_a_comment_line_counts_as_run(tmp_path) -> None:
    +    """356: a call opening with a comment line, cited by the command after it, reads as run; the
    +    exit rule for the builder stands, and the comment itself is never a command that ran."""
    +    call = _call("# probe the store\ncd wt && python3 x.py", 0)
    +    assert _parted(tmp_path, "python3 x.py", [call]) == []
    +    assert _parted(tmp_path, "cd wt", [call], "behaviour") == []
    +    assert "doesn't tell" in _parted(tmp_path, "cd wt", [{**call, "exit": 1}])[0]
    +    assert "the session never ran it" in _parted(tmp_path, "# probe the store", [call])[0]
    +    for command in ("# probe\npython3 x", "python3 x  # probe", "python3 x\n# done"):
    +        lone = _call(command, 0)
    +        for role in ("builder", "behaviour"):
    +            assert _parted(tmp_path, "python3 x", [lone], role) == [], (command, role)
    +        red = _parted(tmp_path, "python3 x", [{**lone, "exit": 1}])
    +        assert red == ["build/round-1.md: `python3 x`: its last run exited 1"], (command, red)


     @pytest.mark.portable

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/356-evidence-comment-ends-at-newline; grep -n "ECHO_EXIT\|^def \|_EXIT_RE" plugins/factory/scripts/evidence.py; sed -n 630,860p plugins/factory/scripts/evidence.py; grep -n -A8 "^ECHO_EXIT_RE\|^HEREDOC_RE" plugins/factory/scripts/evidence.py; grep -n -A40 "^def _parted" tests/test_evidence_record.py; grep -n -B2 -A8 "^def _call(" tests/test_evidence_record.py
Exit: 0
Output:
    1024-    """249: for the builder and the resolver, a cited part passes only where the call's exit is
    1025-    that part's: the last stage of the last command after a `;` (any exit), or the last stage of
    1026-    any command in an `&&` run after the last `;` or `||` when the call exited 0. A failing
    1027-    pytest behind `| tail` is refused, never passed, and the refusal names the pipe (263); any
    1028-    other part the call's exit doesn't tell names the `&&` way (259)."""
    1029-    hidden = "uv run pytest -q t.py"
    1030-    piped = _call(f"{hidden} 2>&1 | tail -4", 0, "1 failed")
    1031-    found = _parted(tmp_path, hidden, [piped])
    1032-    assert found == [
    647-
    648-
    649:def _call(command: str, exit: int | None, output: str = "", why: str | None = None) -> dict:
    650-    return {"command": command, "exit": exit, "why": why, "output": output}
    651-
    652-
    653-def _judged(tmp_path, rel: str, reply: str, *runs: list[dict], role: str = "builder"):
    654-    """`evidence_problems()` on `reply` filed at `rel`, its record holding one run per `runs`."""
    655-    root = tmp_path / "repo"
    656-    if not root.exists():
    657-        root = _change(tmp_path)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/356-evidence-comment-ends-at-newline; sed -n 1155,1200p plugins/factory/scripts/evidence.py; mktemp -d
Exit: 0
Output:
        text = _result_text(block.get("content"))
        call["output"] = text
        if call["why"] == "it ran in the background":
            return
        first, _, rest = text.partition("\n")
        if block.get("is_error") is True and (m := EXIT_CODE_RE.match(first.strip())):
            call.update(exit=int(m.group(1)), why=None, output=rest)
        elif block.get("is_error") is True:
            call["why"] = first.strip() or "the tool gave an error with no text"
        elif block.get("is_error") is False:
            call.update(exit=0, why=None)
        else:
            call["why"] = "its result didn't say whether it failed"
        if call["exit"] == 0 and ECHO_EXIT_RE.search(call["command"]):
            echoed = [m.group(1) for m in map(EXIT_RE.match, text.splitlines()) if m]
            if echoed:
                call["exit"] = int(echoed[-1])
            else:
                call.update(exit=None, why="its echoed exit isn't in its output")
    <tmp>/tmp.3dRfvSqIcs

### Call 5

Command:
    S=<tmp>/tmp.3dRfvSqIcs; W="$PWD"; mkdir "$S/base"; git show main:plugins/factory/scripts/evidence.py > "$S/base/evidence_base.py"; cat > "$S/probe.py" <<'EOF'
    import importlib.util, pathlib, sys, tempfile
    W = pathlib.Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("t", W / "tests/test_evidence_record.py")
    t = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(W / "tests"))
    spec.loader.exec_module(t)
    ev = t.factory.evidence
    def j(cited, command, exit, role="builder", out=""):
        d = pathlib.Path(tempfile.mkdtemp(dir=sys.argv[2]))
        r = t._parted(d, cited, [t._call(command, exit, out)], role)
        print(repr(command), "cite", repr(cited), exit, role, "->", r or "OK")
    for c in ("# probe\npython3 x", "python3 x  # probe", "python3 x # run it", "python3 x\n# done"):
        for role in ("builder", "behaviour"):
            j("python3 x", c, 0, role)
        j("python3 x", c, 1)
        j("python3 x", c, None)
    j("python3 x", "# probe\ncat > y <<EOF\na\nEOF\npython3 x", 0)
    j("python3 x", "cat > y <<EOF # w\na\nEOF\npython3 x", 0)
    j("python3 x", "echo '# python3 x'", 0)
    j("python3 x", "# python3 x", 0)
    j("python3 x", "echo a # ; python3 x", 0)
    j("python3 x", "cat <<EOF\n# c\npython3 x\nEOF", 0)
    # echoed exit with a comment: call["exit"] is the printed one
    j("python3 x", '# c\npython3 x; echo "exit: $?"', 1, out="exit: 1")
    j("python3 x", 'python3 x # c; echo "exit: $?"', 0)
    j("python3 x", '# c\npython3 x | tail -1', 0)
    j("python3 x", '# c\npython3 x;', 1)
    j("python3 x", 'python3 x # c\n# d\n', 0)
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "$S/probe.py" "$W" "$S"
Exit: 0
Output:
    'python3 x  # probe' cite 'python3 x' None builder -> ['build/round-1.md: `python3 x`: its last run has no exit (no exit)']
    'python3 x # run it' cite 'python3 x' 0 builder -> OK
    'python3 x # run it' cite 'python3 x' 0 behaviour -> OK
    'python3 x # run it' cite 'python3 x' 1 builder -> ['build/round-1.md: `python3 x`: its last run exited 1']
    'python3 x # run it' cite 'python3 x' None builder -> ['build/round-1.md: `python3 x`: its last run has no exit (no exit)']
    'python3 x\n# done' cite 'python3 x' 0 builder -> OK
    'python3 x\n# done' cite 'python3 x' 0 behaviour -> OK
    'python3 x\n# done' cite 'python3 x' 1 builder -> ['build/round-1.md: `python3 x`: its last run exited 1']
    'python3 x\n# done' cite 'python3 x' None builder -> ['build/round-1.md: `python3 x`: its last run has no exit (no exit)']
    '# probe\ncat > y <<EOF\na\nEOF\npython3 x' cite 'python3 x' 0 builder -> OK
    'cat > y <<EOF # w\na\nEOF\npython3 x' cite 'python3 x' 0 builder -> OK
    "echo '# python3 x'" cite 'python3 x' 0 builder -> ['build/round-1.md: `python3 x`: the session never ran it']
    '# python3 x' cite 'python3 x' 0 builder -> ['build/round-1.md: `python3 x`: the session never ran it']
    'echo a # ; python3 x' cite 'python3 x' 0 builder -> ['build/round-1.md: `python3 x`: the session never ran it']
    'cat <<EOF\n# c\npython3 x\nEOF' cite 'python3 x' 0 builder -> ['build/round-1.md: `python3 x`: the session never ran it']
    '# c\npython3 x; echo "exit: $?"' cite 'python3 x' 1 builder -> ['build/round-1.md: `python3 x`: its last run exited 1']
    'python3 x # c; echo "exit: $?"' cite 'python3 x' 0 builder -> OK
    '# c\npython3 x | tail -1' cite 'python3 x' 0 builder -> ["build/round-1.md: `python3 x`: it ran only as part of `# c python3 x | tail -1`, whose exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"]
    '# c\npython3 x;' cite 'python3 x' 1 builder -> ['build/round-1.md: `python3 x`: its last run exited 1']
    'python3 x # c\n# d\n' cite 'python3 x' 0 builder -> OK

### Call 6

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_comment_ends_at_its_newline tests/test_evidence_record.py::test_a_command_after_a_comment_line_counts_as_run tests/test_evidence_record.py::test_a_call_splits_into_its_parts
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 1.71s

### Call 7

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.3dRfvSqIcs/probe.py "$PWD" <tmp>/tmp.3dRfvSqIcs
Exit: 0
Output:
    'python3 x  # probe' cite 'python3 x' None builder -> ['build/round-1.md: `python3 x`: its last run has no exit (no exit)']
    'python3 x # run it' cite 'python3 x' 0 builder -> OK
    'python3 x # run it' cite 'python3 x' 0 behaviour -> OK
    'python3 x # run it' cite 'python3 x' 1 builder -> ['build/round-1.md: `python3 x`: its last run exited 1']
    'python3 x # run it' cite 'python3 x' None builder -> ['build/round-1.md: `python3 x`: its last run has no exit (no exit)']
    'python3 x\n# done' cite 'python3 x' 0 builder -> OK
    'python3 x\n# done' cite 'python3 x' 0 behaviour -> OK
    'python3 x\n# done' cite 'python3 x' 1 builder -> ['build/round-1.md: `python3 x`: its last run exited 1']
    'python3 x\n# done' cite 'python3 x' None builder -> ['build/round-1.md: `python3 x`: its last run has no exit (no exit)']
    '# probe\ncat > y <<EOF\na\nEOF\npython3 x' cite 'python3 x' 0 builder -> OK
    'cat > y <<EOF # w\na\nEOF\npython3 x' cite 'python3 x' 0 builder -> OK
    "echo '# python3 x'" cite 'python3 x' 0 builder -> ['build/round-1.md: `python3 x`: the session never ran it']
    '# python3 x' cite 'python3 x' 0 builder -> ['build/round-1.md: `python3 x`: the session never ran it']
    'echo a # ; python3 x' cite 'python3 x' 0 builder -> ['build/round-1.md: `python3 x`: the session never ran it']
    'cat <<EOF\n# c\npython3 x\nEOF' cite 'python3 x' 0 builder -> ['build/round-1.md: `python3 x`: the session never ran it']
    '# c\npython3 x; echo "exit: $?"' cite 'python3 x' 1 builder -> ['build/round-1.md: `python3 x`: its last run exited 1']
    'python3 x # c; echo "exit: $?"' cite 'python3 x' 0 builder -> OK
    '# c\npython3 x | tail -1' cite 'python3 x' 0 builder -> ["build/round-1.md: `python3 x`: it ran only as part of `# c python3 x | tail -1`, whose exit is its pipe's last stage's: run it unpiped, or after `set -o pipefail`"]
    '# c\npython3 x;' cite 'python3 x' 1 builder -> ['build/round-1.md: `python3 x`: its last run exited 1']
    'python3 x # c\n# d\n' cite 'python3 x' 0 builder -> OK

