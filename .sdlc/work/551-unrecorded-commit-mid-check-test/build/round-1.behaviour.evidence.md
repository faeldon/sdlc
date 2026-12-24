# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8680dd80-22a8-4aed-a579-a2bd78f3f832
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/551-unrecorded-commit-mid-check-test; D=.sdlc/work/551-unrecorded-commit-mid-check-test; ls -R $D; git log --oneline -6; git status --short; echo CPUS=$SDLC_CPUS
Exit: 0
Output:
    .sdlc/work/551-unrecorded-commit-mid-check-test/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    session-start.jsonl
    step.md
    8fddd359 File 2026-12-24-8
    a08be7bb Close 544-failed-scratch-move-stays-home
    be073e6e A failed call into a scratch directory leaves the session at home
    6dde8e8a Close 536-pr-state-on-board-and-status
    de14a80d The board and status show each pull request as GitHub has it, and teammates' open ones
    d4822e21 Retrospective 2026-12-24
     M tests/test_pull_request.py
    ?? .sdlc/work/551-unrecorded-commit-mid-check-test/
    CPUS=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/551-unrecorded-commit-mid-check-test; D=.sdlc/work/551-unrecorded-commit-mid-check-test; cat $D/intent.md $D/decisions.md $D/build/round-1.md $D/build/round-1.gate.md $D/build/round-1.evidence.md; ls $D/checks.md; git diff
Exit: 0
Output:
         def late(c):
             err = whole(c)
             made.append(_more(tree))
             return err

    +    def during(c):
    +        # Only this step's `_unmerged()`: the ones before it run before `verify` reads the branch.
    +        with monkeypatch.context() as inner:
    +            inner.setattr(sdlc.closing, after, late)
    +            return verify(c)
    +
         with monkeypatch.context() as m:
    -        m.setattr(sdlc.closing, after, late)
    +        if after == "_unmerged":
    +            m.setattr(sdlc.closing, "_step_unrecorded", during)
    +        else:
    +            m.setattr(sdlc.closing, after, late)
             code, out = _yes(root, "001", capsys, monkeypatch, unrecorded=True)
         assert code == 1 and "delete branch failed" in " ".join(out["refusals"]), out
         assert _git(root, "rev-parse", branch) == made[0]

### Call 3

Command:
    mktemp -d "${TMPDIR:-/tmp}/beh551.XXXXXX"
Exit: 0
Output:
    <tmp>//beh551.D8gvNe

### Call 4

Command:
    uv run --group dev pytest -p no:cacheprovider -v tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost
Exit: 0
Output:
    ============================= test session starts ==============================
    platform darwin -- Python 3.14.11, pytest-9.1.1, pluggy-1.7.0 -- <path-to-clone>/.claude/worktrees/551-unrecorded-commit-mid-check-test/.venv/bin/python
    rootdir: <path-to-clone>/.claude/worktrees/551-unrecorded-commit-mid-check-test
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    collecting ... collected 3 items

    tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost[_unmerged] PASSED [ 33%]
    tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost[_step_unrecorded] PASSED [ 66%]
    tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost[_step_record_landing] PASSED [100%]

    ========================= 3 passed in 82.36s (0:01:22) =========================

### Call 5

Command:
    git diff --stat HEAD
Exit: 0
Output:
     tests/test_pull_request.py | 18 ++++++++++++++----
     1 file changed, 14 insertions(+), 4 deletions(-)

### Call 6

Command:
    rsync -a --exclude .git --exclude .venv --exclude .claude --exclude .sdlc/reports ./ <tmp>/beh551.D8gvNe/repo/
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    cd <tmp>/beh551.D8gvNe/repo && python3 -c '
    p="scripts/closing.py"
    s=open(p,encoding="utf-8").read()
    read="    c.verified = sdlc._git(c.main, \"rev-parse\", f\"refs/heads/{c.branch}\")\n"
    assert s.count(read)==1
    s=s.replace(read,"")
    i=s.index(read.join([""]) if False else "    if left := _unmerged(c):", s.index("def _step_unrecorded("))
    j=s.index("\ndef ", i)
    body=s[i:j].rstrip("\n")
    s=s[:i]+body.replace("\n    return", "\n"+read+"    return",1)+"\n"+s[j:] if "\n    return" in body else s[:i]+body+"\n"+read+s[j:]
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    ' && sed -n '/^def _step_unrecorded(/,/^def _[a-z_]*(/p' scripts/closing.py
Exit: 0
Output:
            return left[0]
        if _merged_shape(c) is None:
            return f"it merged as it was proposed, so nothing is lost: /sdlc:close {_number(c)} alone"
        parent = _landed_on(c)
        if parent is None:
            return f"{sha} isn't here to compare with what was proposed"
        tree, why = _replayed(c.main, entry["close"], entry["base"], parent)
        if why:
            return why
        if tree != sdlc._git(c.main, "rev-parse", f"{sha}^{{tree}}"):
            return (
                f"what merged isn't what close proposed: read `git diff {entry['pushed'][:10]} "
                f"{sha[:10]}`, keep what you need, then remove {c.tree} and {c.branch} by hand"
            )
        c.report["unrecorded"] = f"its commits aren't on {c.trunk}'s line, {UNCOUNTED}"
        c.verified = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}")
        return None

    def _step_record_landing(c: _Close) -> str | None:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/551-unrecorded-commit-mid-check-test

### Call 8

Command:
    cd <tmp>/beh551.D8gvNe/repo && <path-to-clone>/.claude/worktrees/551-unrecorded-commit-mid-check-test/.venv/bin/python -m pytest -p no:cacheprovider -q --tb=line tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost
Exit: 1
Output:
    F..                                                                      [100%]
    =================================== FAILURES ===================================
    E   AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...unrecorded0/repo', 'archive': {'target': 'github', 'location': 'https://github.com/o/r/issues/1'},
        assert (0 == 1)
    <path-to-clone>/.claude/worktrees/551-unrecorded-commit-mid-check-test/tests/test_pull_request.py:1614: AssertionError: {'change': '001-thing', 'main_checkout': '/private/var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000gn
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost[_unmerged]
    1 failed, 2 passed in 7.32s

### Call 9

Command:
    git diff --quiet HEAD -- scripts/closing.py
Exit: 0
Output:
    (Bash completed with no output)

