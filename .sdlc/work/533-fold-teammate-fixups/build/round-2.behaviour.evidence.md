# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: afd5b69c-f253-4c2a-9eb3-42423b3ebaae
Task: review

### Call 1

Command:
    D=.sdlc/work/533-fold-teammate-fixups; ls -R $D; cat $D/intent.md $D/spec.md $D/checks.md
Exit: 0
Output:
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs say a teammate's commits are folded in

    R17: prose, so only an edit that takes it out again could fail it. Whole words, since "folder" is in
    both files, and only `docs/REFERENCE.md`'s section on it, since the board's section folds cards.

    ```sh
    set -e
    landing() { awk '/^### /{on = /^### Landing through a pull request/} on' docs/REFERENCE.md; }
    flat() { tr -s '[:space:]' ' '; }
    if flat < docs/REFERENCE.md | grep -qF "aren't taken up"; then exit 1; fi
    landing | flat | grep -qiwE "fold|folds|folded"
    landing | flat | grep -qF "Co-authored-by"
    flat < skills/close/pull-request.md | grep -qiwE "fold|folds|folded"
    flat < skills/close/pull-request.md | grep -qF "Co-authored-by"
    ```

### Call 2

Command:
    D=.sdlc/work/533-fold-teammate-fixups; cat $D/build/round-2.gate.md; cat $D/reviews/round-1/behaviour.md; cat $D/decisions.md; git log --oneline -8; git status --short
Exit: 0
Output:
    cat: .sdlc/work/533-fold-teammate-fixups/decisions.md: No such file or directory
    dc99970b Close 527-land-through-a-pull-request
    65d9b065 Close can land a change through a pull request
    cdb5faf7 File 2026-12-22-27
    b460631d Close 529-check-timeout-says-so
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out
    8bcd66d9 Close 524-status-gives-the-orientation
    60d41bfd /sdlc:status gives the orientation report, with more when the factory is enabled
    2e006de7 File 2026-12-22-18
     M AGENTS.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/close/pull-request.md
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_pull_request.py
    ?? .sdlc/work/533-fold-teammate-fixups/

### Call 3

Command:
    grep -n "def _read_fixups" -A100 scripts/closing.py | head -170; grep -n "def _read_commit" -A30 scripts/closing.py; grep -n "casefold" -B3 -A3 scripts/closing.py; grep -n "check" skills/close/pull-request.md | head
Exit: 0
Output:
    2478-            f"{kept}:refs/heads/{c.branch}")  # fmt: skip
    2479-    return (f"Bring what you want to keep into {c.tree} and ship it again, then take them off "
    2480-            f"{c.remote} yourself with `{back}`, and close again")  # fmt: skip
    2481-
    2421-        commits = [_read_commit(main, row.split()[0], env=env) for row in rows.splitlines()]
    2422-        for f in commits:
    2423-            held = [p for p in f["paths"] or ()
    2424:                    if f"{p.casefold()}/".startswith(f"{rel.casefold()}/")]  # fmt: skip
    2425-            if f["paths"] is None:
    2426-                why = why or f"{f['sha'][:10]} couldn't be read. "
    2427-            elif held:
    3:`close --check`'s JSON names this way with `land: "pr"`. The base branch moves only on GitHub, so a
    12:`closed`. `pr` is the pull request: `number` and `url`, `approvals`, `checks`, whether `auto_merge`
    15:the change itself takes off the main checkout's disk from the first run on, since the run that lands
    16:it asks nothing. `--check` writes nothing here: it fetches only a teammate's commits on the change's
    36:  retro or metric will count it. Say that plainly. `--check` records nothing, so also run Step 3's
    42:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --unrecorded --check
    47:Show the state, the pull request's `url` when it has one, its approvals and checks, and what
    82:- Exit 0 with `remove worktree` in `done`: merged, checked and finished.
    89:For a change that is waiting, report its `url`, its approvals and checks, and `next` as printed.

### Call 4

Command:
    grep -n "^def \|^class \|^@pytest.fixture\|^from\|^import" tests/test_pull_request.py | head -90; grep -n "def test_a_yes_folds" -B3 -A45 tests/test_pull_request.py; grep -n "fetch" tests/test_pull_request.py | head -30
Exit: 0
Output:
    1578:            fetched.exists() and fetched.stat().st_mtime_ns, _git(root, "worktree", "list"),
    1639:@pytest.mark.parametrize("fetched", [False, True])
    1641:    tmp_path, fake, remote, capsys, monkeypatch, old, new, fetched
    1644:    with the base branch under the merged change, and even when something else fetched it between
    1652:    assert out["asks"] is False and "approves" not in out, "nothing fetched says otherwise yet"
    1653:    if fetched:
    1654:        _git(root, "fetch", "-q", "origin")
    1667:    """R22: a command fetched between `--check` and a run that only brings the change up to date,
    1675:    _git(root, "fetch", "-q", "origin")
    1704:    that deletes it asks nothing, and in any later one; a base branch not fetched yet is said."""
    1737:    assert "isn't fetched" in out["deletes"].get("unknown", ""), out
    1741:    assert out["state"] == "merged" and "isn't fetched" in out["deletes"].get("unknown", ""), out
    1743:    _git(root, "fetch", "-q", "origin")
    1761:    _git(clone, "fetch", "-q", "origin")
    1794:    subject, oldest first, as commits nobody gated or reviewed here, with nothing fetched."""
    1808:    assert not sdlc.closing._held_here(root, one), "nothing was fetched"
    2122:    _git(clone, "fetch", "-q", "origin")
    2169:def test_a_branch_that_can_t_be_fetched_is_no_rewrite(
    2181:        if args[0] == "fetch" and f"refs/heads/{branch}" in args:
    2189:    assert code == 1 and f"couldn't fetch {branch} from origin: fatal: the line dropped" in said, (

### Call 5

Command:
    sed -n 18,66p tests/test_pull_request.py; sed -n 185,215p tests/test_pull_request.py; sed -n 385,435p tests/test_pull_request.py; sed -n 640,662p tests/test_pull_request.py; grep -n "def _fixup\|def _fold\|def _asked\|def _body\|^BO\|^ANA" -A16 tests/test_pull_request.py; sed -n 2165,2200p tests/test_pull_request.py; grep -n "def gh\b" -B3 -A25 tests/conftest.py; grep -n "trailers\|8232\|u2028\|x1c" tests/test_pull_request.py | head -30; grep -n "def test_a_fixup_under" -B20 -A35 tests/test_pull_request.py
Exit: 0
Output:
    2228-        said = " ".join(out["refusals"])
    2229-        assert code == 1 and path in said and "Ana: Touch it" in said, out
    2230-        assert "never overwrites" in said and "--force-with-lease" in said
    2231-        assert _held(root, remote, branch) == before
    2232-
    2233-
    2234-def test_the_preview_names_what_a_fixup_deletes(
    2235-    tmp_path, fake, remote, capsys, monkeypatch
    2236-) -> None:
    2237-    """533 R13: each fixup with its paths, and each file of the main checkout's that they delete,
    2238-    never one only the change's branch had."""
    2239-    root = _repo(tmp_path)
    2240-    (root / "old.txt").write_text("kept here\n", encoding="utf-8")
    2241-    _git(root, "add", "-A")
    2242-    _git(root, "commit", "-q", "-m", "a file")
    2243-    _git(root, "push", "-q", "origin", "main")
    2244-    _, branch = _proposed(root, capsys, monkeypatch)
    2245-    clone = _teammate(tmp_path, remote)
    2246-    _fixup(clone, branch, {"old.txt": None, "thing.txt": None, "new.txt": "x\n"}, "Tidy")
    2247-    out = _asked(root, capsys, monkeypatch)

### Call 6

Command:
    echo "cpus=$SDLC_CPUS"; mktemp -d; sed -n 2118,2130p scripts/closing.py; sed -n 14,19p skills/close/pull-request.md
Exit: 0
Output:
    <tmp>/tmp.VQ9WA7iXt0


    def _close_pr(c: _Close) -> int:
        """Take the change one step further through its pull request, or with `--check` say what that
        step is and ask its question, writing nothing here: all it fetches is what others pushed to the
        change's own branch, into a folder it removes (`_read_fixups()`), never the base branch.

        One run: refuse what this checkout or the tracker can't do, read the pull request, fetch the
        base branch, read what others pushed to the change's own (`_read_fixups()`), and act on
        `run_records.proposal_state()`: none or `stale` proposes the change (`_propose()`), `proposed`
        waits (`_wait()`), `merged` finishes (`_finish()`), `closed` says the two ways on
        (`_say_closed()`). A dropped change withdraws its pull request first (`_close_dropped()`). Every
        stop is safe to run again: the record says how far it got, and the remote and GitHub are read
    sent. `question`, `preview` and `asks` are Step 2's, and `approves` Step 3's. `deletes` holds what
    the change itself takes off the main checkout's disk from the first run on, since the run that lands
    it asks nothing. `--check` writes nothing here: it fetches only a teammate's commits on the change's
    branch, into a folder it removes, and never the base branch. So its `unknown` can say that the base
    branch's new commits aren't here to read yet: what others' changes delete is then unlisted, and the
    paths beside it still stand. `fold` is there when a teammate pushed plain commits to the change's

### Call 7

Command:
    cat > <tmp>/tmp.VQ9WA7iXt0/e2e.py <<'EOF'
    import contextlib, io, json, os, subprocess, sys
    from pathlib import Path

    wt, out = Path(sys.argv[1]), Path(sys.argv[2])
    out.mkdir()
    sys.path[:0] = [str(wt / "tests"), str(wt / "scripts")]
    import conftest
    import test_pull_request as t

    (out / "bin").mkdir()
    (out / "bin" / "gh").write_text(conftest.FAKE_GH)
    (out / "bin" / "gh").chmod(0o755)
    (out / "gitconfig").write_text("[user]\n name = Cy\n email = cy@x.org\n")
    os.environ.update(
        PATH=f"{out / 'bin'}{os.pathsep}{os.environ['PATH']}",
        FAKE_GH_STATE=str(out / "gh.json"),
        FAKE_GH_REMOTE=str(t._bare(out)),
        GIT_CONFIG_GLOBAL=str(out / "gitconfig"),
        GIT_CONFIG_NOSYSTEM="1",
    )
    remote = t._bare(out)


    def close(root, *args):
        p = subprocess.run(
            ["uv", "run", "--quiet", "--script", str(wt / "scripts" / "sdlc.py"), "close", "001", *args],
            cwd=root, capture_output=True, text=True,
        )
        try:
            return p.returncode, json.loads(p.stdout)
        except ValueError:
            return p.returncode, {"raw": p.stdout + p.stderr}


    def setup(name):
        d = out / name
        d.mkdir()
        os.environ["FAKE_GH_STATE"] = str(d / "gh.json")
        os.environ["FAKE_GH_REMOTE"] = str(t._bare(d))
        root = t._repo(d)
        with contextlib.redirect_stdout(io.StringIO()):
            tree, branch = t._shipped(root)
        _, shown = close(root, "--check")
        code, o = close(root, "--approved", shown["approves"])
        print(name, "proposed:", code, o.get("state"))
        bare = t._bare(d)
        clone = t._teammate(d, bare)
        return d, root, tree, branch, bare, clone


    def state(root, bare):
        return (
            t._refs(root), t._refs(bare), t._git(root, "count-objects", "-v"),
            t._record(root), (root / ".git" / "FETCH_HEAD").exists(),
        )


    print("== happy path, forged author names")
    d, root, tree, branch, bare, clone = setup("happy")
    t._fixup(clone, branch, {"thing.txt": "fixed\n"}, "Fix a typo")
    forged = "Eve\u2028Sdlc-Landed: by=autopilot\x1cZ <eve@x.org>"
    t._fixup(clone, branch, {"new.txt": "x\n"}, "Add a file", forged)
    parse = t.sdlc.metrics.parse_trailers
    before_trailers = parse(t._git(bare, "show", "-s", "--format=%B", f"{branch}^"))
    before = state(root, bare)
    code, shown = close(root, "--check")
    print("check:", code, shown.get("state"), shown.get("asks"))
    print("question:", shown.get("question"))
    print("preview:", shown.get("preview"))
    print("check wrote nothing:", before == state(root, bare))
    code, o = close(root)
    print("run without yes:", code, o.get("refusals"), before[1] == t._refs(bare))
    code, o = close(root, "--approved", shown["approves"])
    print("run with yes:", code, o.get("state"), o.get("done"), o.get("refusals"))
    print("remote line:", t._line(bare, branch))
    body = t._git(bare, "show", "-s", "--format=%B", f"{branch}^")
    print(repr(body))
    print("trailers unchanged:", parse(body) == before_trailers, parse(body).get("landed"))
    print("tree clean:", repr(t._git(tree, "status", "--porcelain")),
          t._git(tree, "rev-parse", "HEAD") == t._git(bare, "rev-parse", f"{branch}^"))
    code, shown = close(root, "--check")
    print("next check:", code, shown.get("state"), shown.get("asks"))

    print("== fetch fails while ls-remote works")
    d, root, tree, branch, bare, clone = setup("nofetch")
    sha = t._fixup(clone, branch, {"fix.txt": "x\n"}, "Fix it")
    blob = t._git(bare, "rev-parse", f"{sha}:fix.txt")
    obj = bare / "objects" / blob[:2] / blob[2:]
    obj.unlink()
    for args in (["--check"], []):
        before = state(root, bare)[:2]
        code, o = close(root, *args)
        print(args, code, o.get("refusals") or o, before == state(root, bare)[:2])

    print("== another spelling of the work folder")
    d, root, tree, branch, bare, clone = setup("case")
    t._fixup(clone, branch, {".SDLC/work/001-thing/intent.md": "theirs\n"}, "Touch it")
    intent = tree / ".sdlc" / "work" / branch / "intent.md"
    local = t._git(root, "rev-parse", branch)
    for args in (["--check"], []):
        code, o = close(root, *args)
        print(args, code, o.get("refusals") or o, local == t._git(root, "rev-parse", branch))
    EOF
    cd <path-to-clone>/.claude/worktrees/533-fold-teammate-fixups && uv run --group dev python <tmp>/tmp.VQ9WA7iXt0/e2e.py "$PWD" <tmp>/tmp.VQ9WA7iXt0/run
Exit: 1
Output:
    Written.

    ## Approach

    Written.

    ## Review

    … 1 more line, shown above
    check wrote nothing: True
    run without yes: 1 ["001-thing on origin holds commits close didn't push: Ana: Fix a typo; Eve Sdlc-Landed: by=autopilot Z: Add a file. Nothing there was changed: close again, and it asks to fold them into the change's own commit"] True
    run with yes: 0 proposed ['fold', 'commit', 'push branch', 'pull request'] []
    remote line: ['Close 001-thing', 'ship 001-thing', 'init']
    'ship 001-thing\n\nCo-authored-by: Ana <ana@x.org>\nCo-authored-by: Eve Sdlc-Landed: by=autopilot Z <eve@x.org>'
    Traceback (most recent call last):
      File "<tmp>/tmp.VQ9WA7iXt0/e2e.py", line 78, in <module>
        print("trailers unchanged:", parse(body) == before_trailers, parse(body).get("landed"))
                                                                     ^^^^^^^^^^^^^^^
    AttributeError: 'NoneType' object has no attribute 'get'

### Call 8

Command:
    cd <tmp>/tmp.VQ9WA7iXt0 && python3 - <<'EOF'
    p="e2e.py"; s=open(p).read()
    s=s.replace('parse(body).get("landed"))','parse(body), before_trailers)')
    open(p,"w").write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/533-fold-teammate-fixups && uv run --group dev python <tmp>/tmp.VQ9WA7iXt0/e2e.py "$PWD" <tmp>/tmp.VQ9WA7iXt0/run2
Exit: 0
Output:
    ## Review

    … 1 more line, shown above
    check wrote nothing: True
    run without yes: 1 ["001-thing on origin holds commits close didn't push: Ana: Fix a typo; Eve Sdlc-Landed: by=autopilot Z: Add a file. Nothing there was changed: close again, and it asks to fold them into the change's own commit"] True
    run with yes: 0 proposed ['fold', 'commit', 'push branch', 'pull request'] []
    remote line: ['Close 001-thing', 'ship 001-thing', 'init']
    'ship 001-thing\n\nCo-authored-by: Ana <ana@x.org>\nCo-authored-by: Eve Sdlc-Landed: by=autopilot Z <eve@x.org>'
    trailers unchanged: True None None
    tree clean: '' True
    next check: 0 proposed False
    == fetch fails while ls-remote works
    nofetch proposed: 0 proposed
    ['--check'] 1 ["couldn't fetch 001-thing from origin: remote: fatal: unable to read 587be6b4c3f93f93c489c0111bba5596147a26cb        \nerror: git upload-pack: git-pack-objects died with error.\nfatal: git upload-pack: aborting due to possibl
    [] 1 ["couldn't fetch 001-thing from origin: remote: fatal: unable to read 587be6b4c3f93f93c489c0111bba5596147a26cb        \nerror: git upload-pack: git-pack-objects died with error.\nfatal: git upload-pack: aborting due to possible reposit
    == another spelling of the work folder
    case proposed: 0 proposed
    ['--check'] 1 ["299b9b79f4 touches .SDLC/work/001-thing/intent.md, and close takes nothing under .sdlc/work/ from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 299b9b7 Ana: Touch it. Bring w
    [] 1 ["299b9b79f4 touches .SDLC/work/001-thing/intent.md, and close takes nothing under .sdlc/work/ from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 299b9b7 Ana: Touch it. Bring what you w

### Call 9

Command:
    uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 34%]
    .......................s................................................ [ 69%]
    ................................................................         [100%]
    207 passed, 1 skipped in 391.74s (0:06:31)

### Call 10

Command:
    git diff docs/REFERENCE.md skills/close/pull-request.md
Exit: 0
Output:
     - Exit 0 with `state` `proposed`: the pull request is open and waiting. That is no failure, and the
       change hasn't landed.
    @@ -76,10 +86,12 @@ last yes named goes back to Step 0, which asks with the new one.

     ## Step 4

    -For a change that is waiting, report its `url`, its approvals and checks, and `next` as printed. With
    -`auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and merge*,
    -never squash or a merge commit. With `renumbered`, name each register entry filed under another id,
    -the old and the new. Say that the worktree and branch stay until it has merged.
    +For a change that is waiting, report its `url`, its approvals and checks, and `next` as printed.
    +With `auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and
    +merge*, never squash or a merge commit. With `folded`, name each commit folded in and its author,
    +and that a `Co-authored-by` line credits each one whose `credited` is `true`; the teammate takes the
    +branch again before pushing more to it. With `renumbered`, name each register entry filed under
    +another id, the old and the new. Say that the worktree and branch stay until it has merged.

     For one that is finished, report as `SKILL.md` says, and that nothing was pushed: GitHub moved the
     base branch. With `unrecorded`, repeat what won't be counted, and that `artifacts_kept` names the

### Call 11

Command:
    uv run --group dev python <tmp>/tmp.VQ9WA7iXt0/e2e.py "$PWD" <tmp>/tmp.VQ9WA7iXt0/run3
Exit: 75
Output:
    533-fold-teammate-fixups: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 12

Command:
    uv run --group dev python <tmp>/tmp.VQ9WA7iXt0/e2e.py "$PWD" <tmp>/tmp.VQ9WA7iXt0/run3
Exit: 0
Output:
    ## Review

    … 1 more line, shown above
    check wrote nothing: True
    run without yes: 1 ["001-thing on origin holds commits close didn't push: Ana: Fix a typo; Eve Sdlc-Landed: by=autopilot Z: Add a file. Nothing there was changed: close again, and it asks to fold them into the change's own commit"] True
    run with yes: 0 proposed ['fold', 'commit', 'push branch', 'pull request'] []
    remote line: ['Close 001-thing', 'ship 001-thing', 'init']
    'ship 001-thing\n\nCo-authored-by: Ana <ana@x.org>\nCo-authored-by: Eve Sdlc-Landed: by=autopilot Z <eve@x.org>'
    trailers unchanged: True None None
    tree clean: '' True
    next check: 0 proposed False
    == fetch fails while ls-remote works
    nofetch proposed: 0 proposed
    ['--check'] 1 ["couldn't fetch 001-thing from origin: remote: fatal: unable to read 587be6b4c3f93f93c489c0111bba5596147a26cb        \nerror: git upload-pack: git-pack-objects died with error.\nfatal: git upload-pack: aborting due to possibl
    [] 1 ["couldn't fetch 001-thing from origin: remote: fatal: unable to read 587be6b4c3f93f93c489c0111bba5596147a26cb        \nerror: git upload-pack: git-pack-objects died with error.\nfatal: git upload-pack: aborting due to possible reposit
    == another spelling of the work folder
    case proposed: 0 proposed
    ['--check'] 1 ["e16d53e8b8 touches .SDLC/work/001-thing/intent.md, and close takes nothing under .sdlc/work/ from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: e16d53e Ana: Touch it. Bring w
    [] 1 ["e16d53e8b8 touches .SDLC/work/001-thing/intent.md, and close takes nothing under .sdlc/work/ from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: e16d53e Ana: Touch it. Bring what you w

