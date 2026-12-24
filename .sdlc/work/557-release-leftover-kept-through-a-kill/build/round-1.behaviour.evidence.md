# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a2405b8c-cc86-4cbe-8767-d0c0acbdff35
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/557-release-leftover-kept-through-a-kill; d=.sdlc/work/557-release-leftover-kept-through-a-kill; ls -R $d; git log --oneline -5; git status --short; git diff --stat main...HEAD
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 303.5s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/557-release-leftover-kept-through-a-kill; ls -R .sdlc/work/557-release-leftover-kept-through-a-kill; git log --oneline -5; git status --short; git diff --stat main...HEAD
Exit: 0
Output:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    session-start.jsonl
    step.md
    2b2d95cb Retire 2026-12-23-2
    d0f3b19f Update 2026-12-24-20
    c94c4dee Close 550-evidence-citations-by-what-ran
    26742d96 The evidence check matches a citation by what ran, not by how it is worded
    6ccce588 File 2026-12-24-17, 2026-12-24-18, 2026-12-24-19, 2026-12-24-20, 2026-12-24-21, 2026-12-24-22, 2026-12-24-23, 2026-12-24-24; Retire 2026-12-23-10, 2026-12-23-11
     M scripts/closing.py
     M tests/test_release_pull_request.py
    ?? .sdlc/work/557-release-leftover-kept-through-a-kill/

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/557-release-leftover-kept-through-a-kill; d=.sdlc/work/557-release-leftover-kept-through-a-kill; cat $d/build/round-1.gate.md; cat $d/build/round-1.md; cat $d/notes.md; ls $d/checks.md $d/decisions.md 2>&1; git diff
Exit: 0
Output:
    +    code, out = _release(root, capsys)
    +    assert code == 0 and "commit" not in out["done"], out
    +    assert _branch(remote) == made == _git(root, "rev-parse", REF) and len(_open(fake)) == 1
    +
    +
    +@pytest.mark.parametrize("before", [True, False])
    +@pytest.mark.parametrize("stop", ["record", "ref"])
    +def test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused(
    +    tmp_path, fake, remote, capsys, monkeypatch, stop, before
    +) -> None:
    +    """557: whatever the stop left, a commit release never pushed is refused with its command."""
    +    root, _ = _stopped_over_a_leftover(tmp_path, fake, capsys, monkeypatch, stop, before)
    +    theirs = pr._push_theirs(pr._teammate(tmp_path, remote), BRANCH, {"a.txt": "x"}, "A fixup")
    +    _refused(root, capsys, "A fixup", "never overwrites", "git push --force-with-lease")
    +    assert _branch(remote) == theirs and _open(fake) == []
    +
    +
     def test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal(
         tmp_path, fake, remote, capsys
     ) -> None:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/557-release-leftover-kept-through-a-kill; grep -n "def _release_foreign\|def _propose_release\|def _make_release\|def _save_release\|def _forget_release\|def _release_question\|def _release_pr\|def _release_commit\|def _leave_proposal\|def _drop_release_branch\|PROPOSED_REF" scripts/closing.py; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    2108:# branch alone, built without a checkout, and `sdlc.PROPOSED_REF` keeps it. Close pushes that branch
    2923:    commit under `sdlc.PROPOSED_REF`, then `entry` in `sdlc.PROPOSALS`, in place of any there, under
    2927:    ref, common = sdlc.PROPOSED_REF + name, sdlc.git_common_dir(main)
    3017:    ref = sdlc.PROPOSED_REF + c.branch
    3122:    if err := sdlc._git_err(c.main, "update-ref", sdlc.PROPOSED_REF + c.branch, made["close"]):
    3625:# and pushed as `sdlc.RELEASE_BRANCH` alone; there is no local branch, and `sdlc.PROPOSED_REF` keeps
    3666:def _release_pr(r: _ReleasePr, refused: list[str], plan, flags: tuple) -> int | None:
    3813:def _release_foreign(r: _ReleasePr) -> list[str]:
    3823:        pushed = sdlc._git(r.main, "rev-parse", "--verify", "-q", sdlc.PROPOSED_REF + branch)
    3862:def _propose_release(r: _ReleasePr) -> int:
    3886:    if err := sdlc._git_err(r.main, "update-ref", sdlc.PROPOSED_REF + branch, commit):
    3899:def _make_release(r: _ReleasePr, edits: list, begun: dict) -> str | None:
    3934:def _release_commit(r: _ReleasePr) -> tuple[str, str | None]:
    4193:def _drop_release_branch(r: _ReleasePr) -> None:
    4242:def _leave_proposal(r: _ReleasePr, report: dict) -> None:
    4269:def _save_release(r: _ReleasePr, **more) -> str | None:
    4284:def _forget_release(main: Path, report: dict, keep: str | None = None) -> None:
    4295:    ref = sdlc.PROPOSED_REF + sdlc.RELEASE_BRANCH
    4309:def _release_question(r: _ReleasePr) -> str:
    cpus=1

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/557-release-leftover-kept-through-a-kill; uv run --group dev pytest tests/test_release_pull_request.py -q -n 1 -k "leftover or ref_that or ref_keeps" 2>&1 | tail -30; git status --short
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 37.49s
     M scripts/closing.py
     M tests/test_release_pull_request.py
    ?? .sdlc/work/557-release-leftover-kept-through-a-kill/

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/557-release-leftover-kept-through-a-kill; sed -n 1,80p tests/test_release_pull_request.py; grep -n -A22 "^def _closed\b\|^def _closed(\|^def _release(\|^def _check(\|^def _back_to_pr\|^def _repo(\|^def _killed\|^class Stopped\|^def fake\|^def remote" tests/test_release_pull_request.py
Exit: 0
Output:
    1386-    _land(root, "002-more", "patch", "More")
    1387-
    1388-
    1389-@pytest.mark.parametrize("deleted", [True, False])
    1390-def test_the_next_proposal_goes_on_after_a_closed_one(
    1391-    tmp_path, fake, remote, capsys, deleted
    1392-) -> None:
    1393-    """543 R9, R10: the local release after a closed pull request deleted the branch or left it;
    1394-    the next proposal doesn't stop on release's own commit, and names it when it replaces one."""
    1395-    root, left, n = _closed(tmp_path, capsys, fake)
    1396-    key = _check(root, capsys)["leftover"]["approves"] if deleted else None
    1397-    code, out = _release(root, capsys, approved=key)
    1398-    assert code == 0 and ("branch_left" in out) is not deleted, out
    1399-    _back_to_pr(root)
    1400-    before = _all(root), _refs(remote)
    1401-    asked = _check(root, capsys)["question"]
    1402-    assert (_all(root), _refs(remote)) == before
    1403-    named = f"in place of `{left[:7]}`, which an earlier release left there"
    1404-    assert (named in asked) is not deleted and ("in place of" in asked) is not deleted, asked
    1405-    out = _yes(root, capsys)

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/557-release-leftover-kept-through-a-kill; W=$PWD; S=$(mktemp -d); cat > $S/test_e2e.py <<'EOF'
    """Scratch: a release SIGKILLed in a forked process, so no finally block runs."""
    import os, signal
    import pytest
    import test_release_pull_request as t

    @pytest.mark.parametrize("more", [False, True])
    @pytest.mark.parametrize("at", ["save-before", "save-after", "ref-before", "ref-after"])
    def test_killed(tmp_path, fake, remote, capsys, at, more):
        root, left, _ = t._closed(tmp_path, capsys, fake)
        t._release(root, capsys)
        t._back_to_pr(root)
        key = t._check(root, capsys)["approves"]
        pid = os.fork()
        if pid == 0:
            where, name = (t.closing, "_save_release") if at.startswith("save") else (t.sdlc, "_git_err")
            whole = getattr(where, name)
            def die(*a, **k):
                hit = "commit" in k if name == "_save_release" else a[1:3] == ("update-ref", t.REF)
                if hit and at.endswith("before"):
                    os.kill(os.getpid(), signal.SIGKILL)
                out = whole(*a, **k)
                if hit:
                    os.kill(os.getpid(), signal.SIGKILL)
                return out
            setattr(where, name, die)
            try:
                t.sdlc.cmd_release(root, approved=key)
            finally:
                os._exit(3)
        _, status = os.waitpid(pid, 0)
        assert os.WIFSIGNALED(status), status
        with capsys.disabled():
            print("\n", at, "more" if more else "same", "| status:", repr(t._git(root, "status", "--porcelain")),
                  "| record:", bool(t._record(root) and t._record(root).get("commit")))
        if more:
            t._land(root, "003-again", "patch", "Again")
        flags = {}
        if more:
            shown = t._check(root, capsys)
            with capsys.disabled():
                print("  question:", shown["question"][:200], "| refusals:", shown["refusals"])
            flags = {"approved": shown["approves"]}
        code, out = t._release(root, capsys, **flags)
        with capsys.disabled():
            print("  rerun:", code, out.get("state"), out["done"], out["refusals"])
        assert code == 0 and not out["refusals"]
        assert t._branch(remote) == t._record(root)["commit"] == t._git(root, "rev-parse", t.REF) != left
        assert len(t._open(fake)) == 1
    EOF
    PYTHONPATH=$W/tests:$S uv run --group dev pytest $S/test_e2e.py -p conftest -c $W/pyproject.toml --rootdir $S -p no:cacheprovider -q -s 2>&1 | tail -60; git status --short
Exit: 0
Output:
      @pytest.mark.parametrize("at", ["save-before", "save-after", "ref-before", "ref-after"])
      def test_killed(tmp_path, fake, remote, capsys, at, more):
    E       fixture 'fake' not found
    >       available fixtures: as_the_person, capfd, capfdbinary, caplog, capsys, capsysbinary, capteesys, claude, doctest_namespace, empty_git_template, gh, git_identity, monkeypatch, no_command_slots, no_cpu_reading, no_machine_hold, no_memo
    >       use 'pytest --fixtures [testpath]' for help on them.

    <tmp>/tmp.ULgNIASubV/test_e2e.py:6
    =========================== short test summary info ============================
    ERROR ../../../../../../../var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000gn/T/tmp.ULgNIASubV/test_e2e.py::test_killed[save-before-False]
    ERROR ../../../../../../../var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000gn/T/tmp.ULgNIASubV/test_e2e.py::test_killed[save-before-True]
    ERROR ../../../../../../../var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000gn/T/tmp.ULgNIASubV/test_e2e.py::test_killed[save-after-False]
    ERROR ../../../../../../../var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000gn/T/tmp.ULgNIASubV/test_e2e.py::test_killed[save-after-True]
    ERROR ../../../../../../../var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000gn/T/tmp.ULgNIASubV/test_e2e.py::test_killed[ref-before-False]
    ERROR ../../../../../../../var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000gn/T/tmp.ULgNIASubV/test_e2e.py::test_killed[ref-before-True]
    ERROR ../../../../../../../var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000gn/T/tmp.ULgNIASubV/test_e2e.py::test_killed[ref-after-False]
    ERROR ../../../../../../../var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000gn/T/tmp.ULgNIASubV/test_e2e.py::test_killed[ref-after-True]
    8 errors in 3.47s
     M scripts/closing.py
     M tests/test_release_pull_request.py
    ?? .sdlc/work/557-release-leftover-kept-through-a-kill/

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/557-release-leftover-kept-through-a-kill; W=$PWD; S=$(ls -dt ${TMPDIR:-/tmp}/tmp.*/test_e2e.py | head -1); S=$(dirname $S); sed -i '' 's/^import test_release_pull_request as t$/import test_release_pull_request as t\nfake, remote = t.fake, t.remote/' $S/test_e2e.py; PYTHONPATH=$W/tests:$S uv run --group dev pytest $S/test_e2e.py -p conftest -c $W/pyproject.toml --rootdir $S -p no:cacheprovider -q -s 2>&1 | tail -60; git status --short
Exit: 0
Output:
      rerun: 0 proposed ['version files', 'commit', 'push branch', 'pull request'] []
    .
     ref-before same | status: '' | record: True
      rerun: 0 proposed ['push branch', 'pull request'] []
    .
     ref-before more | status: '' | record: True
      question: Release 0.5.1: set it in pkg.json, commit "Release 0.5.1" with these notes on a branch of its own, push it to origin as sdlc-release and open a pull request into main, which GitHub merges by rebase on | refusals: []
      rerun: 0 proposed ['version files', 'commit', 'push branch', 'pull request'] []
    .
     ref-after same | status: '' | record: True
      rerun: 0 proposed ['push branch', 'pull request'] []
    .
     ref-after more | status: '' | record: True
      question: Release 0.5.1: set it in pkg.json, commit "Release 0.5.1" with these notes on a branch of its own, push it to origin as sdlc-release and open a pull request into main, which GitHub merges by rebase on | refusals: []
      rerun: 0 proposed ['version files', 'commit', 'push branch', 'pull request'] []
    .
    8 passed in 26.99s
     M scripts/closing.py
     M tests/test_release_pull_request.py
    ?? .sdlc/work/557-release-leftover-kept-through-a-kill/

