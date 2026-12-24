# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4e34b212-3832-4556-9d95-2d5e3c608c62
Task: build

### Call 1

Command:
    cd .sdlc/work/551-unrecorded-commit-mid-check-test && ls -R . && cat intent.md spec.md plan.md; cat decisions.md notes.md 2>/dev/null; git log --oneline -3; git status --short
Exit: 0
Output:
    ## Open questions

    None.

    ## Approach

    Extend `test_a_commit_after_unrecorded_verified_is_never_lost` with a case that patches
    `sdlc.closing._unmerged` to make the commit (`_more(tree)`) before calling the real one, or add a
    sibling test that does. Assert as the other cases do: exit 1, the refusal names the failed branch
    step, and `git rev-parse <branch>` is the commit made. Check that it fails with the read moved, then
    revert.

    Nits taken in: 2026-12-23-4.
    cat: spec.md: No such file or directory
    cat: plan.md: No such file or directory
    8fddd359 File 2026-12-24-8
    a08be7bb Close 544-failed-scratch-move-stays-home
    be073e6e A failed call into a scratch directory leaves the session at home
    ?? ./

### Call 2

Command:
    git grep -n -i "unrecorded\|mid.check\|mid_check" -- tests plugins scripts docs | cut -c1-220 | head -60
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/551-unrecorded-commit-mid-check-test && sed -n 1490,1660p tests/test_pull_request.py; grep -n "def _more" -A14 tests/test_pull_request.py
Exit: 0
Output:
    def _dropped(root: Path, tree: Path, branch: str, capsys) -> tuple[int, dict]:
        intent = tree / ".sdlc" / "work" / branch / "intent.md"
        if "## Dropped" not in intent.read_text(encoding="utf-8"):
    1460:def _more(tree: Path) -> str:
    1461-    """Another ship of a proposed change: a commit its pull request doesn't hold."""
    1462-    (tree / "thing.txt").write_text("the change, fixed\n", encoding="utf-8")
    1463-    _git(tree, "commit", "-q", "-am", "the fix")
    1464-    return _git(tree, "rev-parse", "HEAD")
    1465-
    1466-
    1467-@pytest.mark.parametrize("how", ["rebase", "squash"])
    1468-def test_a_commit_that_never_merged_is_never_lost(
    1469-    tmp_path, fake, remote, capsys, monkeypatch, how
    1470-) -> None:
    1471-    """R19, R20: shipped again, then the earlier head merged before close pushed the rest: `--check`
    1472-    and the run refuse before they write anything, `--unrecorded` too, and name the commit and the
    1473-    way on, which finishes the change and keeps the commit."""
    1474-    root = _repo(tmp_path)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/551-unrecorded-commit-mid-check-test && sed -n 3290,3400p scripts/closing.py; sed -n 1800,1850p scripts/closing.py; grep -n "_unmerged(\|\.verified" scripts/*.py
Exit: 0
Output:
    scripts/closing.py:1297:        self.verified: str | None = None  # the branch's tip `--unrecorded` checked, at `verify`
    scripts/closing.py:1831:        sdlc._git(main, "update-ref", f"refs/heads/{branch}", c.answer["sha"], c.verified)
    scripts/closing.py:3230:def _unmerged(c: _Close) -> list[str]:
    scripts/closing.py:3270:    if refusals := refusals + _unmerged(c):
    scripts/closing.py:3322:    if left := _unmerged(c):
    scripts/closing.py:3337:    c.verified = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}")
    scripts/closing.py:3338:    if left := _unmerged(c):
    scripts/closing.py:3371:    `_unmerged()` compares that with what merged. A commit made since the drop would go with it, so
    scripts/closing.py:3532:        report["refusals"] += _unmerged(c)
    scripts/sdlc.py:7911:def _unmerged(tree: Path) -> list[str]:
    scripts/sdlc.py:7927:    `_unmerged()` names them (`-z`, no strip), less the unmerged ones and `.sdlc/last-id`. At a
    scripts/sdlc.py:7937:    skip = {*_unmerged(tree), f".sdlc/{LAST_ID}"}
    scripts/sdlc.py:7972:    if rel not in _unmerged(tree):
    scripts/sdlc.py:8010:    if done.returncode and _rebasing(tree) and not _unmerged(tree):
    scripts/sdlc.py:8086:            files = _unmerged(tree)
    scripts/sdlc.py:8093:            if done.returncode and not _unmerged(tree):
    scripts/sdlc.py:8102:        files = _unmerged(tree)
    scripts/sdlc.py:8120:        if done.returncode and _rebasing(tree) and not _unmerged(tree):

### Call 5

Command:
    sed -n 3205,3288p scripts/closing.py; sed -n 3515,3540p scripts/closing.py; grep -n "^def _yes" -A22 tests/test_pull_request.py; grep -n "2026-12-23-4\b" -A8 .sdlc/work/inbox.md
Exit: 0
Output:
    525-    path = root / ".git" / "sdlc-proposals.json"
    526-    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    527-
    528-
    529-def _line(repo: Path, ref: str) -> list[str]:
    530-    return _git(repo, "log", "--first-parent", "--format=%s", ref).splitlines()
    531-
    532-
    533-def test_the_first_run_proposes_the_change(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    534-    """R7: the change's commit then its `Close` on its own remote branch, the folder gone, the
    535-    register edited, the base branch where it was, one PR with auto-merge, and the record."""
    22:## [2026-12-23-4] [nit] the R9 test adds its commit only after `_step_unrecorded` has returned, so moving the `c.verified` read below `_unmerged()` would still pass, although a commit made during the checks could then be lost; add a case
    23-
    24-Raised by the test review of 532-pr-landing-hardening, round 1: tests/test_pull_request.py:1508: the R9 test adds its commit only after `_step_unrecorded` has returned, so moving the `c.verified` read below `_unmerged()` would still pass
    25-
    26-Theme: tests
    27-Paths: tests/test_pull_request.py
    28-Cost: S
    29-Value: med
    30-Raised by: 532-pr-landing-hardening (correctness)

### Call 6

Command:
    cat > /tmp/e551.py <<'E'
    p="tests/test_pull_request.py"
    s=open(p,encoding="utf-8").read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r('''@pytest.mark.parametrize("after", ["_step_unrecorded", "_step_record_landing"])
    ''','''@pytest.mark.parametrize("after", ["_unmerged", "_step_unrecorded", "_step_record_landing"])
    ''')
    r('''    """532 R9: a commit that reaches the branch once it was checked: the branch isn't moved off it
        or deleted, and close says it stopped there."""
    ''','''    """532 R9: a commit that reaches the branch once it was checked, or while the rest of the checks
        run: the branch isn't moved off it or deleted, and close says it stopped there."""
    ''')
    r('''    whole, made = getattr(sdlc.closing, after), []

        def late(c):
            err = whole(c)
            made.append(_more(tree))
            return err

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, after, late)
            code, out = _yes(root, "001", capsys, monkeypatch, unrecorded=True)
    ''','''    whole, made = getattr(sdlc.closing, after), []
        verify = sdlc.closing._step_unrecorded

        def late(c):
            made.append(_more(tree))
            err = whole(c)
            return err

        def during(c):
            # `_unmerged()` runs before this step too, where a commit is refused before any step runs.
            with monkeypatch.context() as inner:
                inner.setattr(sdlc.closing, after, late)
                return verify(c)

        with monkeypatch.context() as m:
            if after == "_unmerged":
                m.setattr(sdlc.closing, "_step_unrecorded", during)
            else:
                m.setattr(sdlc.closing, after, late)
            code, out = _yes(root, "001", capsys, monkeypatch, unrecorded=True)
    ''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    E
    python3 /tmp/e551.py && uv run --group dev pytest -q "tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost" -k "_unmerged" 2>&1 | tail -30 | cut -c1-900
Exit: 0
Output:
                with monkeypatch.context() as inner:
                    inner.setattr(sdlc.closing, after, late)
                    return verify(c)

            with monkeypatch.context() as m:
                if after == "_unmerged":
                    m.setattr(sdlc.closing, "_step_unrecorded", during)
                else:
                    m.setattr(sdlc.closing, after, late)
                code, out = _yes(root, "001", capsys, monkeypatch, unrecorded=True)
    >       assert code == 1 and "delete branch failed" in " ".join(out["refusals"]), out
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...0679cfd544e5e1a7a389f85f`, and close again; then open a change for it and `git cherry-pick` tho
    E       assert (1 == 1 and 'delete branch failed' in 'verify failed: #1001 merged without work 001-thing holds, which finishing would remove: 4647efa the fix. Keep it on a...9c508a20679cfd544e5e1a7a389f85f`, and close again; then open a cha
    E        +  where 'verify failed: #1001 merged without work 001-thing holds, which finishing would remove: 4647efa the fix. Keep it on a...9c508a20679cfd544e5e1a7a389f85f`, and close again; then open a change for it and `git cherry-pick` th
    E        +    where <built-in method join of str object at 0x10116e530> = ' '.join

    <path-to-clone>/.claude/worktrees/551-unrecorded-commit-mid-check-test/tests/test_pull_request.py:1614: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost[_unmerged]
    1 failed, 2 deselected in 3.25s

### Call 7

Command:
    git diff --stat; uv run --group dev pytest -q "tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost" 2>&1 | grep -E "^E  |FAILED|passed|failed" | cut -c1-500
Exit: 0
Output:
     scripts/closing.py         |  2 +-
     tests/test_pull_request.py | 18 ++++++++++++++----
     2 files changed, 15 insertions(+), 5 deletions(-)
    >       assert code == 1 and "delete branch failed" in " ".join(out["refusals"]), out
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...unrecorded0/repo', 'archive': {'target': 'github', 'location': 'https://github.com/o/r/issues/1
    E       assert (0 == 1)
    FAILED tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost[_unmerged]
    1 failed, 2 passed in 7.72s

### Call 8

Command:
    rm /tmp/e551.py; git grep -n "Nits taken in" -- scripts plugins skills docs | cut -c1-260 | head
Exit: 0
Output:
    docs/REFERENCE.md:1033:never one an open change takes in (by id on its `Nits taken in:` line, or on a `Retire` line of its
    docs/REFERENCE.md:1146:key, the open change that takes it on a `Nits taken in:` line or a held `Retire` line, else null.
    docs/REFERENCE.md:1166:each nit's on its `Nits taken in:` line, and ship deletes each.
    plugins/factory/README.md:184:  the nits on its intent's or spec's `Nits taken in:` line retired, committed, and landed as a
    plugins/factory/agents/spec-writer.md:54:- **Nits taken in.** Take in the nits the intent names (in its Problem, or on a `Nits taken
    plugins/factory/agents/spec-writer.md:59:  requirement, and its id goes on the Requirements section's `Nits taken in: <id>, <id>` line; an
    plugins/factory/prompts/spec.md:10:Draft spec.md for this change. Every nit it takes in becomes a requirement, and its id goes on the Requirements section's `Nits taken in: <id>, <id>` line; an id written anywhere else is never taken in.
    plugins/factory/prompts/spec.md:22:These open nits sit on paths this change names: ${nits}. Take in only those of cost S, or of the change's own theme, whose path your design edits; each one taken becomes a requirement and goes on the Nits
    plugins/factory/scripts/factory.py:11108:# `Nits taken in:` line (`TAKEN_RE`) in one of these sections. An id anywhere else, in these
    plugins/factory/scripts/factory.py:11114:# An indented line that starts a list item of its own: never a `Nits taken in:` line's wrap.

### Call 9

Command:
    uv run --group dev pytest -q tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 6.98s

### Call 10

Command:
    uv run --group dev ruff check tests/test_pull_request.py && uv run --group dev ruff format --check tests/test_pull_request.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

### Call 11

Command:
    git diff --quiet HEAD -- scripts/closing.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    git status --short; git diff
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

