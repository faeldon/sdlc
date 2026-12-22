# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9403336d-18f9-4d41-90a0-810a2f2d3c58
Task: rework

### Call 1

Command:
    cat .sdlc/work/534-release-through-a-pull-request/reviews/round-1/verified.md; cat .sdlc/work/534-release-through-a-pull-request/decisions.md; git status --short; git log -1 --format=%h; sed -n 75,90p AGENTS.md; grep -n "A tag the remote lacks may have only" -B3 -A3 docs/REFERENCE.md
Exit: 0
Output:
    `run_records.py` through their binding, as `sdlc.run_records`. `run_records.py` is the one reader
    of a factory run's records (495), loaded by both scripts with nothing bound into it: by `sdlc.py`
    from beside it, and by `factory.py` from beside the `sdlc.py` of its own version that
    `sdlc_path()` names. A record is parsed there alone: no factory script defines a name it defines,
    but the pairs `tests/test_modules.py` lists in `KEPT_APART`. `closing.py`, `landing.py` and
    `train.py` are apart so `[review] sensitive` can name them: a function lives there when it is
    close's, the push's, the lock's, the landing's or the train's, or only code there calls it
    (`tests/test_modules.py`). Each module's docstring is its contract.

    **The base branch: `git.base`.** `main` in this file means the base branch a host names in
    `[git] base`, or that `_resolve_trunk()` detects (`main`, else `origin/HEAD`'s branch). The code
    passes it as `trunk`, since `base` already means a boundary or a merge base there. Never write
    `main` into a git call: `test_no_git_call_names_main_itself` fails on one, and a host on `master`
    1893-needs a unit. A unit held by its own problem (a bad `impact:` among its changes, its tag missing)
    1894-is named, and the others still release. In a changelog two units share, each unit's section is
    1895-headed `<name> <version>`, in config order. `/sdlc:publish` pushes each unit's current tag and runs
    1896:each unit's `publish`. A tag the remote lacks may have only `Release …` commits after it, another
    1897-unit's release. `config` warns of a unit with no `name` or one used twice, no `paths` or
    1898-`version_files`, a version file two units name, a `tag` without `{version}` or with a placeholder
    1899-other than `{version}` and `{name}`, two units whose tags could match one another's, and

### Call 2

Command:
    sed -n 9600,9960p scripts/sdlc.py; grep -n "def _untracked" -A14 scripts/sdlc.py; grep -n "def _put_back" -A14 scripts/sdlc.py
Exit: 0
Output:
    9551-    if not paths:
    9552-        return
    9553-    _git(home, "reset", "-q", "HEAD", "--", *paths)
    9554-    out = _git(home, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *paths) or ""
    9555-    if known := [p for p in out.split("\0") if p]:
    9547:def _put_back(home: Path, paths: list[str]) -> None:
    9548-    """Put these paths back as HEAD has them: unstaged, and their HEAD text checked out. A path
    9549-    HEAD lacks is left untracked, never deleted, and kept out of the checkout, whose whole
    9550-    pathspec git refuses over one path it can't match."""
    9551-    if not paths:
    9552-        return
    9553-    _git(home, "reset", "-q", "HEAD", "--", *paths)
    9554-    out = _git(home, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *paths) or ""
    9555-    if known := [p for p in out.split("\0") if p]:
    9556-        _git(home, "checkout", "-q", "--", *known)
    9557-
    9558-
    9559-def _lean(records: list[dict], metrics: bool) -> list[dict]:
    9560-    """Each change as printed: without the `metrics` its `Close` commit's trailers hold, which no
    9561-    skill reads one change at a time, unless `metrics` asks for them. Only what is printed loses

### Call 3

Command:
    grep -n "Release due" -B12 -A14 scripts/sdlc.py; sed -n 515,650p tests/test_release_pull_request.py; sed -n 238,345p tests/test_release_pull_request.py; grep -n "def _refuse" -A12 scripts/closing.py; grep -n "def _merge\b" -A40 tests/test_pull_request.py
Exit: 0
Output:
    890-    else:
    891-        run("merge", "-q", "--no-ff", "-m", f"Merge {branch}", head)
    892-    _git(clone, "push", "-q", "origin", "main")
    893-    sha = _git(clone, "rev-parse", "main")
    894-    prs = fake()["prs"]
    895-    pr = next(p for p in prs if p["headRefName"] == branch and p["state"] == "OPEN")
    896-    fake.pr(pr["number"], state="MERGED", headRefOid=head, mergeCommit={"oid": sha})
    897-    # `Closes #N` in its body, as GitHub acts on it.
    898-    issues = fake()["issues"]
    899-    for issue in issues:
    900-        if f"Closes #{issue['number']}\n" in pr["body"]:
    901-            issue["state"] = "CLOSED"
    902-    fake.set(issues=issues)
    903-    return sha
    904-
    905-
    906-def _proposed(root, capsys, monkeypatch, slug: str = "thing", **more) -> tuple[Path, str]:
    907-    """A change shipped and proposed."""
    908-    tree, branch = _shipped(root, slug, **more)
    909-    code, out = _yes(root, branch[:3], capsys, monkeypatch)

### Call 4

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_release_pull_request.py"); s = p.read_text(encoding="utf-8")
    def before(mark, new):
        global s
        assert s.count(mark) == 1, (s.count(mark), mark[:80])
        s = s.replace(mark, new + mark)
    before('''# ---------------------------------------------------------------- finishing

    ''', '''def test_another_unit_is_asked_again(tmp_path, fake, remote, capsys) -> None:
        """R9: `--unit` naming another release while one waits is another plan: asked, refused without
        that question's key, and after it the same pull request proposes that unit."""
        root = _units(tmp_path)
        _yes(root, capsys, unit="writer")
        shown = _check(root, capsys, unit="reader")
        assert shown["state"] == "stale" and shown["asks"] is True, shown
        assert "Release reader 0.5.0 again, in place of the Release writer 0.4.3" in shown["question"]
        before = _refs(root), _refs(remote), _record(root)["commit"]
        _refused(root, capsys, "/sdlc:release", unit="reader")
        assert (_refs(root), _refs(remote), _record(root)["commit"]) == before
        code, out = _release(root, capsys, unit="reader", approved=shown["approves"])
        assert code == 0 and out["state"] == "proposed", out
        (one,) = fake()["prs"]
        assert one["title"] == "Release reader 0.5.0" == pr._line(remote, BRANCH)[0]


    def test_another_base_branch_is_asked_again(tmp_path, fake, remote, capsys) -> None:
        """R9: the question names the branch the pull request goes into, so with `git.base` changed the
        same plan is asked again, and nothing is pushed without that yes."""
        root = _repo(tmp_path)
        old = _yes(root, capsys)["next"]
        _git(root, "checkout", "-q", "-b", "next")
        text = _config().replace("[git]\\n", '[git]\\nbase = "next"\\n')
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "commit", "-q", "-am", "Another base")
        _git(root, "push", "-q", "origin", "next")
        shown = _check(root, capsys)
        assert shown["next"] == old and shown["asks"] is True, shown
        assert "into next" in shown["question"]
        pushed = _git(remote, "rev-parse", BRANCH)
        _refused(root, capsys, "/sdlc:release")
        assert _git(remote, "rev-parse", BRANCH) == pushed
        assert fake()["prs"][0]["baseRefName"] == "main"


    ''')
    before('''def test_a_squash_the_person_tagged_is_finished(''', '''def test_a_merge_that_holds_other_files_is_refused(tmp_path, fake, remote, capsys) -> None:
        """R11: one commit, one parent, the release's subject and the head it pushed, and still not what
        was proposed: its files are compared too."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        _merge(tmp_path, remote, fake, BRANCH)
        clone = tmp_path / "github"
        (clone / "slipped-in.txt").write_text("x\\n", encoding="utf-8")
        _git(clone, "add", "-A")
        _git(clone, "commit", "-q", "--amend", "--no-edit")
        _git(clone, "push", "-q", "--force", "origin", "main")
        sha = _git(clone, "rev-parse", "main")
        fake.pr(fake()["prs"][0]["number"], mergeCommit={"oid": sha})
        base, tags = _git(root, "rev-parse", "main"), _tags(root)
        _refused(root, capsys, "doesn't hold the files", "Nothing was tagged", f" {sha}")
        assert (_git(root, "rev-parse", "main"), _tags(root)) == (base, tags) and _record(root)


    @pytest.mark.parametrize("where", ["here", "unfetched", "side"])
    def test_no_tag_names_a_commit_the_base_doesn_t_hold(
        tmp_path, fake, remote, capsys, where
    ) -> None:
        """The spec's *Always*, R10: whatever GitHub says it merged, a commit the remote's base branch
        doesn't hold on its own line is never tagged: put back after it was fetched here, put back
        before, or there only as a merge's second parent."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        sha, base = _merge(tmp_path, remote, fake, BRANCH), _record(root)["base"]
        if where != "unfetched":
            _git(root, "fetch", "-q", "origin")
        _git(remote, "update-ref", "refs/heads/main", base)
        if where == "side":
            clone = tmp_path / "github"
            _git(clone, "checkout", "-q", "-B", "main", base)
            _git(clone, "merge", "-q", "--no-ff", "-m", "Merge theirs", sha)
            _git(clone, "push", "-q", "origin", "main")
        tags = _tags(root), _tags(remote)
        said = "doesn't hold" if where == "unfetched" else "isn't on main's own line"
        out = _refused(root, capsys, sha[:10], said)
        assert not out["done"] and (_tags(root), _tags(remote)) == tags
        assert _git(root, "rev-parse", "main") == base and _record(root)["base"] == base


    ''')
    before('''def _set_config(root: Path, text: str) -> None:
    ''', '''@pytest.mark.parametrize("path", ["CHANGELOG.md", "pkg.json"])
    def test_a_release_file_nobody_committed_is_never_taken(
        tmp_path, fake, remote, capsys, path
    ) -> None:
        """R4, R5: a file of the release on the disk alone would leave it for the pull request's
        commit, its only copy, so it is refused first, and is as it was."""
        root = _repo(tmp_path, _config(more=LOG))
        if path == "pkg.json":
            _git(root, "rm", "-q", "--cached", path)
            _git(root, "commit", "-q", "-m", "Untrack it")
            _git(root, "push", "-q", "origin", "main")
        else:
            (root / path).write_text("# Changelog\\n\\nyears of it\\n", encoding="utf-8")
        text = (root / path).read_text(encoding="utf-8")
        for flags in ({"check_only": True}, {}):
            out = _refused(root, capsys, path, "isn't committed", **flags)
        assert out["skipped"] == [] == out["done"], "a run refused first lists no --check step"
        assert (root / path).read_text(encoding="utf-8") == text
        assert _record(root) is None and fake()["prs"] == []


    def test_a_stray_file_after_bump_stages_is_never_taken(tmp_path, fake, remote, capsys) -> None:
        """R4: `git add -A` sweeps in a file that was here untracked before the release: nothing is
        proposed, and it stays, untracked. One the command itself made goes in."""
        sweep = 'after_bump = "echo new > lock.txt && git add -A"\\n'
        root = _repo(tmp_path, _config(more=LOG + sweep))
        (root / "mine.txt").write_text("my own\\n", encoding="utf-8")
        before = _refs(remote)
        out = _refused(root, capsys, "mine.txt", "before the release")
        assert "lock.txt" not in " ".join(out["refusals"])
        assert "CHANGELOG.md" not in " ".join(out["refusals"])
        assert (root / "mine.txt").read_text(encoding="utf-8") == "my own\\n"
        assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
        assert _refs(remote) == before and _record(root) is None
        (root / "mine.txt").unlink()
        (root / "lock.txt").unlink()
        assert _release(root, capsys)[0] == 0
        added = _git(remote, "show", "--diff-filter=A", "--name-only", "--format=", BRANCH)
        assert added.splitlines() == ["CHANGELOG.md", "lock.txt"]


    ''')
    before('''def test_unreleased_says_a_release_is_in_flight(''', '''@pytest.mark.parametrize("units", [False, True])
    def test_a_release_in_flight_is_not_said_due_too(
        tmp_path, fake, remote, capsys, monkeypatch, units
    ) -> None:
        """R19: `■ Release due` leaves out what the release in flight carries, and still names a unit it
        doesn't."""
        due = "due_after_changes = 1\\ndue_after_days = 0\\n"
        more = (UNITS if units else VERSIONS).replace("[release]\\n", "[release]\\n" + due)
        root = _units(tmp_path) if units else _repo(tmp_path, _config(more=more))
        if units:
            _set_config(root, _config(more=more))
            _touching(root, "003-write", "writer/more.txt", "minor")
            _git(root, "push", "-q", "origin", "main")

        def due_line() -> str:
            monkeypatch.chdir(root)
            monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
            capsys.readouterr()
            assert sdlc.main() == 0
            out = capsys.readouterr().out
            return "".join(x for x in out.splitlines() if x.startswith("■ Release due"))

        assert ("reader" in due_line() and "writer" in due_line()) if units else due_line()
        _yes(root, capsys, **({"unit": "writer"} if units else {}))
        after = due_line()
        assert ("reader" in after and "writer" not in after) if units else after == ""


    ''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format tests/test_release_pull_request.py; uv run --group dev ruff check tests
    uv run --group dev pytest -q -n 4 --dist worksteal --tb=short tests/test_release_pull_request.py -k "another_unit or another_base or other_files or base_doesn_t_hold or nobody_committed or stray_file or said_due" 2>&1 | grep -E "^(E  |FAILED|tests/.*: in)|passed|failed" | cut -c1-240
Exit: 0
Output:
    E   AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json', 'CHANGELOG.md'], ...}
    E   assert (0 == 1)
    tests/test_release_pull_request.py:315: in test_a_stray_file_after_bump_stages_is_never_taken
    tests/test_release_pull_request.py:103: in _refused
    E   AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json', 'CHANGELOG.md', 'lock.txt', 'mine.txt'], ...}
    E   assert (0 == 1)
    E   assert False
    tests/test_release_pull_request.py:630: in test_another_base_branch_is_asked_again
    E   AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...}
    E   assert ('0.5.0' == '0.5.0'
    E
    E       0.5.0 and False is True)
    E   assert False
    FAILED tests/test_release_pull_request.py::test_a_release_file_nobody_committed_is_never_taken[CHANGELOG.md]
    FAILED tests/test_release_pull_request.py::test_a_release_file_nobody_committed_is_never_taken[pkg.json]
    FAILED tests/test_release_pull_request.py::test_a_stray_file_after_bump_stages_is_never_taken
    FAILED tests/test_release_pull_request.py::test_a_release_in_flight_is_not_said_due_too[False]
    FAILED tests/test_release_pull_request.py::test_another_base_branch_is_asked_again
    FAILED tests/test_release_pull_request.py::test_a_release_in_flight_is_not_said_due_too[True]
    6 failed, 6 passed in 8.10s

### Call 5

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert s.count(old) == 1, (path, s.count(old), old[:90])
            s = s.replace(old, new)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit("scripts/closing.py",
    ('''    if r.check_only or r.report["refusals"]:
            names = [*(name''', '''    if r.report["refusals"] and not r.check_only:
            return _refuse(r)
        if r.check_only:
            names = [*(name'''),
    ('''    """The key of what a yes to this run covers: the plan, where its tag goes, and each change that
        landed too late for it. "" with nothing planned, which no yes gives."""
    ''', '''    """The key of what a yes to this run covers: the plan, the branch its pull request goes into,
        where its tag goes, and each change that landed too late for it. "" with nothing planned, which
        no yes gives."""
    '''),
    ('''    named = {"units": [{k: u[k] for k in COVERED} for u in units], "remote": r.remote,
                 "push": push["on"]}  # fmt: skip
    ''', '''    named = {"units": [{k: u[k] for k in COVERED} for u in units], "base": r.trunk,
                 "remote": r.remote, "push": push["on"]}  # fmt: skip
    '''),
    ('''    if why := _no_rebase_merge(r):
            found.append(why)
        return found


    # ------------------------------------------------ proposing a release''', '''    # Once the commit is made its new files leave the disk, so one that is there alone would have
        # its only copy in the pull request.
        if files := r.report["files"]:
            held = sdlc._git(r.main, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *files)
            known = set((held or "").split("\\0"))
            if loose := [f for f in files if f not in known and (r.main / f).exists()]:
                found.append(
                    f"{', '.join(loose)} isn't committed on {r.trunk}, and the release would take it "
                    "off the disk: commit it there or move it away, and release again"
                )
        if why := _no_rebase_merge(r):
            found.append(why)
        return found


    # ------------------------------------------------ proposing a release'''),
    ('''        report["done"].append(name)
        commit, why = _release_commit(r)
    ''', '''        report["done"].append(name)
        # What `after_bump` staged of the person's own (`git add -A`) is never proposed, nor deleted.
        swept = [f for f in report["files"] if f in r.plan.strays and f not in r.plan.created]
        if swept:
            sdlc._restore_release(r.plan)
            return (f"after_bump staged {', '.join(swept)}, which was here untracked before the "
                    "release: commit it, ignore it or move it away, or have the command stage only its "
                    "own files, and release again")  # fmt: skip
        commit, why = _release_commit(r)
    '''))
    edit("scripts/sdlc.py",
    ('''        self.created: list[str] = []  # files its edits wrote that weren't there
    ''', '''        self.created: list[str] = []  # files its edits wrote that weren't there
            self.strays: set[str] = set()  # untracked before the first `after_bump`, `created` too
            self.bumped = False  # whether an `after_bump` has run
    '''),
    ('''    before = _untracked(home)
        _, err = _run_release_command(home, p["after_bump"], _release_key(p, "after_bump"))
    ''', '''    before = _untracked(home)
        if not rel.bumped:
            rel.strays, rel.bumped = before, True
        _, err = _run_release_command(home, p["after_bump"], _release_key(p, "after_bump"))
    '''),
    ('''    rdue = (rel or {}).get("due")
        if rdue and rdue["due"]:
    ''', '''    # Not for what a release in flight carries: its own line, under Unreleased, says what is next.
        in_flight = said["units"] if said else []
        rdue = (rel or {}).get("due")
        if rdue and rdue["due"] and None not in in_flight:
    '''),
    ('''    dues = [u for u in (rel or {}).get("units") or [] if (u.get("due") or {}).get("due")]
    ''', '''    dues = [u for u in (rel or {}).get("units") or []
                if (u.get("due") or {}).get("due") and u["name"] not in in_flight]  # fmt: skip
    '''))
    edit("AGENTS.md", ('''`train.py` are apart so `[review] sensitive` can name them: a function lives there when it is
    close's, the push's, the lock's, the landing's or the train's, or only code there calls it
    (`tests/test_modules.py`). Each module's docstring is its contract.
    ''', '''`train.py` are apart so `[review] sensitive` can name them: a function lives there when it is
    close's, the push's, the lock's, a release's through a pull request, the landing's or the train's,
    or only code there calls it (`tests/test_modules.py`). Each module's docstring is its contract.
    '''))
    edit("docs/REFERENCE.md", ('''each unit's `publish`. A tag the remote lacks may have only `Release …` commits after it, another
    unit's release. `config` warns''', '''each unit's `publish`. A tag the remote lacks may have only `Release …` commits after it, another
    unit's release (with `[git] land = "pr"`, landed work may follow it too: *Through a pull request*,
    below). `config` warns'''),
    ('''- **A commit on `sdlc-release` that release didn't push** is listed and never overwritten.
    ''', '''- **A commit on `sdlc-release` that release didn't push** is listed and never overwritten.
    - **A file only your disk has** is never proposed: a changelog or version file nobody committed is
      refused first, and so is a file that was untracked before the release and `after_bump` staged.
    '''),
    ('''There is no `undo`. `/sdlc:status` shows the release in place of the next one's line, from what
    release last saw, never asking GitHub.''', '''There is no `undo`. `/sdlc:status` shows the release in place of the next one's line, and says no
    release due for what it carries, from what release last saw, never asking GitHub.'''))
    edit("skills/release/pull-request.md", ('''- **Merged by squash, with''', '''- **A file nobody committed.** A changelog or version file that is only on the disk, or one that was
      untracked before the release and `after_bump` staged: it is the human's, and stays where it is.
      They commit it, move it away, or narrow what the command stages.
    - **Merged by squash, with'''))
    EOF
    grep -n "the lock's" scripts/closing.py tests/test_modules.py docs/CONTRIBUTING.md | head
    uv run --group dev ruff format scripts tests; uv run --group dev ruff check scripts tests
    uv run --group dev pytest -q -n 4 --dist worksteal --tb=short tests/test_release_pull_request.py tests/test_release_lifecycle.py 2>&1 | grep -E "^(E  |FAILED|tests/.*: in)|passed|failed" | cut -c1-400
Exit: 0
Output:
    scripts/closing.py:21:here when it is one of close's, the push's or the lock's named entries, or when only code here
    scripts/closing.py:3029:    # In the lock's one hold, the deploy first: a rerun that finds `landed` never writes it again,
    202 files left unchanged
    All checks passed!
    117 passed in 60.77s (0:01:00)
    [This command modified 3 files you've previously read: skills/release/pull-request.md, scripts/closing.py, scripts/sdlc.py. Call Read before editing.]

### Call 6

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert s.count(old) == 1, (path, s.count(old), old[:90])
            s = s.replace(old, new)
        p.write_text(s, encoding="utf-8", newline="\n")
    edit("scripts/closing.py", ('''here when it is one of close's, the push's or the lock's named entries, or when only code here
    calls it; anything''', '''here when it is one of the named entries of close, the push, the lock or a release through a pull
    request, or when only code here calls it; anything'''))
    edit("scripts/sdlc.py", ("# untracked before the first `after_bump`, `created` too\n", "# what was untracked as the first `after_bump` ran\n"))
    EOF
    sed -n 18,28p scripts/closing.py; grep -n "\bsaid\b" scripts/sdlc.py | awk -F: '$1>14500 && $1<14800'; uv run --group dev ruff check scripts; uv run --group dev ruff format --check scripts; shasum scripts/closing.py scripts/sdlc.py | tee "$TMPDIR/b534/good2.sha"; grep -n "not r.fresh and flags\|if tree != sdlc\|if not _held_here(main, sha)\|if _held_here(main, r.tip) and sha" scripts/closing.py
Exit: 0
Output:
    20 | The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives
    21 | here when it is one of the named entries of close, the push, the lock or a release through a pull
    22 | request, or when only code here calls it; anything `sdlc.py` (or `retro.py`, `board.py`) also calls stays there. A constant moves
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    23 | only when it is named or its whole commented block moves, so a family of pinned copies never
    24 | splits.
       |

    Found 1 error.
    12 files already formatted
    89c31466074b6ed3c6b5240fc0c21967d8115976  scripts/closing.py
    b2b19e4c3118c55b69ee1df4a0ceebbd918002bc  scripts/sdlc.py
    2876:    if not _held_here(main, sha):
    2898:        if tree != sdlc._git(main, "rev-parse", f"{row[0]}^{{tree}}"):
    3019:    if tree != sdlc._git(c.main, "rev-parse", f"{sha}^{{tree}}"):
    3290:    if not r.fresh and flags == (None, None):
    3614:    if tree != sdlc._git(main, "rev-parse", f"{sha}^{{tree}}"):
    3662:    if not _held_here(main, sha):
    3667:    if _held_here(main, r.tip) and sha not in (
    [This command modified 2 files you've previously read: scripts/sdlc.py, scripts/closing.py. Call Read before editing.]

### Call 7

Command:
    uv run --group dev ruff check scripts; shasum scripts/closing.py scripts/sdlc.py > "$TMPDIR/b534/good2.sha"; cat "$TMPDIR/b534/good2.sha"
Exit: 0
Output:
    All checks passed!
    fc7bc2f7825ecffed40b9980f45badefa5183156  scripts/closing.py
    b2b19e4c3118c55b69ee1df4a0ceebbd918002bc  scripts/sdlc.py

### Call 8

Command:
    uv run --group dev pytest -q -n 4 --dist worksteal --tb=short tests/test_release_pull_request.py -k "another_unit or other_files or base_doesn_t_hold" 2>&1 | grep -E "^(E  |FAILED|tests/.*: in)|passed|failed" | cut -c1-300
Exit: 0
Output:
    E   assert ('proposed' == 'stale'
    E
    E     - stale
    E     + proposed)
    tests/test_release_pull_request.py:755: in test_no_tag_names_a_commit_the_base_doesn_t_hold
    tests/test_release_pull_request.py:103: in _refused
    E   AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...}
    E   assert (1 == 1 and False)
    E    +  where False = all(<generator object _refused.<locals>.<genexpr> at 0x107a0b760>)
    tests/test_release_pull_request.py:823: in test_a_late_change_to_another_unit_asks_nothing
    tests/test_release_pull_request.py:87: in _check
    E   AssertionError: {'version': None, 'next': None, 'tag': None, 'files': ['writer/pkg.json'], ...}
    E   assert 1 == 0
    FAILED tests/test_release_pull_request.py::test_no_tag_names_a_commit_the_base_doesn_t_hold[here]
    FAILED tests/test_release_pull_request.py::test_no_tag_names_a_commit_the_base_doesn_t_hold[side]
    FAILED tests/test_release_pull_request.py::test_a_merge_that_holds_other_files_is_refused
    FAILED tests/test_release_pull_request.py::test_another_unit_is_asked_again
    FAILED tests/test_release_pull_request.py::test_no_tag_names_a_commit_the_base_doesn_t_hold[unfetched]
    FAILED tests/test_release_pull_request.py::test_a_late_change_to_another_unit_asks_nothing
    6 failed in 7.74s

### Call 9

Command:
    shasum -c "$TMPDIR/b534/good2.sha"; uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/534-release-through-a-pull-request/plan.md"); s = p.read_text(encoding="utf-8")
    old = '''- **Host commands aren't run again for a commit'''
    assert s.count(old) == 1
    s = s.replace(old, '''- **A file only the disk has is refused, not taken** (round 1's review). A proposal takes its new
      files off the disk, so an uncommitted changelog or version file, or an untracked file `after_bump`
      staged, stops it. A local release is unchanged: it commits them and they stay.
    - **The key holds the base branch too** (round 1's review), since the question names it.
    ''' + old)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    git grep -n "commits after it" -- docs skills AGENTS.md README.md scripts; git grep -n "or only code there calls it\|the lock's named entries\|the lock's, the landing's" -- . ':!.sdlc/work'
Exit: 0
Output:
    scripts/closing.py: OK
    scripts/sdlc.py: OK
    docs/REFERENCE.md:1896:each unit's `publish`. A tag the remote lacks may have only `Release …` commits after it, another
    scripts/sdlc.py:10170:    `Release …` commits after it, another unit's release (R11), and nothing else, unless
    skills/publish/SKILL.md:53:only `Release …` commits after it, another unit's release.
    AGENTS.md:85:or only code there calls it (`tests/test_modules.py`). Each module's docstring is its contract.

### Call 10

Command:
    uv run --group dev python - <<'EOF'
    from pathlib import Path
    p = Path("skills/publish/SKILL.md"); s = p.read_text(encoding="utf-8")
    old = "only `Release …` commits after it, another unit's release.\n"
    assert s.count(old) == 1
    s = s.replace(old, "only `Release …` commits after it, another unit's release, unless `git.land` is `pr` as above.\n")
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    sed -n 43,54p skills/publish/SKILL.md
Exit: 0
Output:
    `unpushed`, what `main` holds that the remote doesn't (its commits, the closed changes and the
    issues a push closes), and every refusal: not the main checkout, not on `main` or uncommitted
    changes, no tag for the current version (`/sdlc:release` first), `main` moved past a tag the
    remote doesn't have yet (changes were closed after the release; release again so they are in it;
    with `git.land` at `pr`, only while the remote's `main` isn't where this one is), or no such remote. Once the tag is on the remote, `main` past it is landed work, pushed alone. With no
    `release.version_files` there is no version, tag or command (each null): `will_run` is at most
    `push <git.base>`, and the question is the push-only one below.
    With `config`'s `release.unit` listing units, `publish --check` gives `units`: each unit's
    `name`, `version`, `tag`, `command` and `prepared`. Its steps are `push tag <tag>` for each unit's
    tag and `publish command <unit>` for each unit's command, and a unit tag the remote lacks may have
    only `Release …` commits after it, another unit's release, unless `git.land` is `pr` as above.
    `will_run` names the steps a yes would run, and `already` those the remote or the notes show done:

### Call 11

Command:
    uv run --group dev pytest -q -n 4 --dist worksteal tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_lifecycles.py tests/test_release.py tests/test_release_units.py tests/test_push.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_skills.py tests/test_modules.py tests/test_feature_map.py tests/test_suite_shape.py
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 17%]
    ........................................................................ [ 23%]
    ........................................................................ [ 29%]
    ........................................................................ [ 35%]
    ........................................................................ [ 41%]
    ........................................................................ [ 47%]
    ........................................................................ [ 53%]
    ........................................................................ [ 59%]
    ........................................................................ [ 65%]
    ........................................................................ [ 71%]
    ........................................................................ [ 77%]
    ........................................................................ [ 83%]
    ........................................................................ [ 89%]
    ......................................................................s. [ 95%]
    .....................................................                    [100%]
    1204 passed, 1 skipped in 143.50s (0:02:23)

### Call 12

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    534-release-through-a-pull-request: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 13

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    469 files already formatted

### Call 14

Command:
    uv run --quiet --script scripts/sdlc.py accept 534
Exit: 0
Output:
      "checks": [
        {
          "name": "The docs say release lands this way",
          "command": "set -e\nflat() { tr -s '[:space:]' ' '; }\npart() { awk -v h=\"$2\" 'index($0, h) == 1 {on = 1; next} on && /^##* / {exit} on' \"$1\" | flat; }\nif flat < docs/REFERENCE.md | grep -qF 'A release still pushes the base branc
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "dc99970b6febddc28219b13f88a2009eebf42d79",
      "problems": [],
      "warnings": []
    }

### Call 15

Command:
    git grep -n "commits after it" -- docs skills AGENTS.md README.md scripts
Exit: 0
Output:
    docs/REFERENCE.md:1896:each unit's `publish`. A tag the remote lacks may have only `Release …` commits after it, another
    scripts/sdlc.py:10170:    `Release …` commits after it, another unit's release (R11), and nothing else, unless
    skills/publish/SKILL.md:53:only `Release …` commits after it, another unit's release, unless `git.land` is `pr` as above.

### Call 16

Command:
    git log -1 --format=%h; git diff --stat HEAD -- .sdlc/work/inbox.md tests/test_release.py tests/test_release_units.py tests/test_push.py tests/test_pull_request.py
Exit: 0
Output:
    dc99970b

