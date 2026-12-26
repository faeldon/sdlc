# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7dc397de-d1c7-4208-b238-6ec18469e2e9
Task: build

### Call 1

Command:
    ls .sdlc/work/593-release-paths-round-trip && cat .sdlc/work/593-release-paths-round-trip/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - Does the release commit's message or changelog list file names? If one does, how is a non-UTF-8
      name shown there? Recommended: escaped, as `git` itself quotes it with `core.quotePath`.

    ## Approach

    Add `_git_paths(home, *args) -> list[str] | None` beside `_git()`: runs git with `-z` output,
    `encoding="utf-8", errors="surrogateescape"`, and returns the NUL-split names (None when git fails).
    Use it in `_tracked_changes()`, `_others()` (dropping `replace`), `_put_back()`'s and
    `_restore_release()`'s `ls-tree`, and wherever `closing.py`'s proposed release reads names it
    compares or hands back. Names stay `str` with surrogates, which `subprocess` (`os.fsencode`) and
    `pathlib` turn back into the original bytes on POSIX. Check every place a release prints or writes
    a name (its JSON, its question, the commit message, `changelog`), and escape a surrogate there. Add
    the scratch-repo test for `after_bump` and `prepare`, locally and through `closing._release_pr()`'s
    path, skipped where the filesystem refuses the name.
    ?? .sdlc/work/593-release-paths-round-trip/
    d6f43f69 The landing's leak scan reads every file it would push
    d93f58fc Close 590-retro-reads-the-issue-register
    12d6cf93 Retro reads the issue register's history

### Call 2

Command:
    grep -n "_tracked_changes\|def _others\|_others(\|def _put_back\|_put_back(\|_restore_release\|def _after_bump\|def _prepare\|def _git(\|errors=\"replace\"" scripts/sdlc.py scripts/closing.py | head -80
Exit: 0
Output:
    scripts/sdlc.py:16051:        text = (root / doc).read_text(encoding="utf-8", errors="replace")
    scripts/closing.py:468:    trains = log.read_text(encoding="utf-8", errors="replace") if log and log.is_file() else ""
    scripts/closing.py:1088:        errors="replace",
    scripts/closing.py:1244:def _carries_others(main: Path, branch: str, trunk: str) -> list[str]:
    scripts/closing.py:1360:    A branch carrying another change's commits (`_carries_others()`: a train that stopped part
    scripts/closing.py:1484:    elif not landed and (others := _carries_others(main, branch, trunk)):
    scripts/closing.py:1980:            stderr=subprocess.PIPE, encoding="utf-8", errors="replace", env=sdlc.host_env(),
    scripts/closing.py:1996:    mode, so they are decoded as UTF-8 with `errors="replace"`."""
    scripts/closing.py:1998:        return captured.decode("utf-8", errors="replace")
    scripts/closing.py:2009:            errors="replace", timeout=CLEANUP_TIMEOUT, stdin=subprocess.DEVNULL,
    scripts/closing.py:2103:        errors="replace", stdin=subprocess.DEVNULL, env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),
    scripts/closing.py:2271:        ["git", "-C", str(main), *args], capture_output=True, encoding="utf-8", errors="replace",
    scripts/closing.py:2417:def _others_commits(
    scripts/closing.py:2617:    if others := _carries_others(c.main, c.branch, c.trunk):
    scripts/closing.py:2998:        capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
    scripts/closing.py:4052:        sdlc._restore_release(r.plan)
    scripts/closing.py:4057:    sdlc._restore_release(r.plan, built=not why)
    scripts/closing.py:5331:        _say_others(r)
    scripts/closing.py:5345:def _say_others(r: _RecordPr) -> None:
    scripts/closing.py:5362:# How many open pull requests `_say_others()` looks through, and for how long.

### Call 3

Command:
    sed -n 1225,1260p scripts/sdlc.py && echo ---- && sed -n 10480,10560p scripts/sdlc.py && echo ---- && sed -n 10780,11120p scripts/sdlc.py
Exit: 0
Output:
        """Whether the remote holds `ref` as this repo does: a rerun's push is skipped, not repeated."""
        return _remote_sha(home, remote, ref) == _git(home, "rev-parse", ref)


    def _holds(home: Path, branch: str, sha: str) -> bool:
        """Whether `branch` here holds the commit `sha`."""
        return _git_err(home, "merge-base", "--is-ancestor", sha, branch) is None


    def _unpushed(home: Path, cfg: dict) -> dict | None:
        """What the base branch holds that its remote-tracking ref doesn't: each commit, the
        closed and dropped changes among them, the oldest one's age, and the issues their closing
        lines would close, read by the tracker's `closed_by()` when it has one. Read locally, never
        over the network, so a tracking ref older than the remote under-counts and never errs; None
        with no tracking ref to compare against."""
        remote, trunk = cfg["release"]["remote"], cfg["git"]["base"]
        if not trunk:
            return None
        ref = f"refs/remotes/{remote}/{trunk}"
        if _git(home, "rev-parse", "-q", "--verify", ref) is None:

### Call 4

Command:
    grep -n "def _git_err" -A22 scripts/sdlc.py; grep -n "read-tree\|\"add\", \"-f\"\|strays\|_tracked_changes\|_others\|ls-files\|ls-tree\|diff\", \"--name" scripts/closing.py
Exit: 0
Output:
    2527:        gone = _git_said(main, "diff", "--name-only", "-z", "--diff-filter=D", "--find-renames",
    2617:    if others := _carries_others(c.main, c.branch, c.trunk):
    2672:        listed = _git_bytes(main, "ls-tree", "-r", "-z", "--name-only", commit, "--", folder)
    2673:        steps: list[tuple[list[str], bytes | None]] = [(["read-tree", commit], None)]
    3066:        both = (sdlc._git(c.tree, "diff", "--name-only", "--diff-filter=U") or "").splitlines()
    3967:    said, back = _others_commits(r, branch, sha, pushed)
    3988:        held = sdlc._git(r.main, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *files)
    4050:    swept = [f for f in report["files"] if f in r.plan.strays and f not in r.plan.created]
    4085:        for args in (["read-tree", r.tip], ["add", "-f", "--", *report["files"]], ["write-tree"]):
    4369:            said, _ = _others_commits(r, branch, sha, entry.get("pushed"), *ours)
    4682:    said, back = _others_commits(r, branch, sha, pushed)
    4741:        made = _git_bytes(main, "read-tree", tree, env=env)
    4749:                held = _git_said(main, "ls-files", "--stage", "--", path, env=env) or ""
    4779:        for args in (["read-tree", head], *add, ["write-tree"]):
    4916:        named = sdlc._git(main, "diff", "--name-only", "--no-renames", "-z", base, commit) or ""
    5041:            listed = sdlc._git(main, "--literal-pathspecs", "ls-tree", "-r", "--name-only", "-z",
    5331:        _say_others(r)
    5345:def _say_others(r: _RecordPr) -> None:
    5362:# How many open pull requests `_say_others()` looks through, and for how long.
    5383:    held = (sdlc._git(main, "ls-tree", "--name-only", work) or "").splitlines()

### Call 5

Command:
    grep -n "strays\|\.here\b\|rel.here\|class _Release\b" scripts/sdlc.py | head -30
Exit: 0
Output:
    10664:class _Release:
    10676:        self.strays: set[str] = set()  # what was untracked as the first `after_bump` ran
    10679:        self.here: set[str] | None = None  # for such a one, `strays` with what git ignored too
    10848:        if rel.here is not None:
    10849:            for rel_path in left - rel.here:
    10851:            left &= rel.here
    10891:        rel.strays, rel.bumped = before, True
    10895:            rel.here = _others(home)

### Call 6

Command:
    sed -n 3950,4130p scripts/closing.py
Exit: 0
Output:
        })  # fmt: skip
        if said["error"]:
            return _refuse(r, f"{sdlc.RELEASE_BRANCH} is pushed, but its pull request isn't up to "
                              f"date: {said['error']}. Nothing is lost: release again")  # fmt: skip
        pr = {k: said[k] for k in ("number", "url", "auto_merge", "why")}
        seen = {"state": "open", "head": entry["commit"], "sha": None, **pr}
        err = _save_release(r, number=pr["number"], url=pr["url"], told=r.key, seen=_seen(seen))
        if err:
            return _refuse(r, err)
        report["done"].append("pull request")
        r.stands = sdlc.run_records.release_state(r.entry, "open", False)
        report.update(state=r.stands, pr={**report.get("pr", {}), **pr})
        return _said_waiting(r)


    def _said_waiting(r: _ReleasePr) -> int:
        """Report a release that waits: what moves it on, GitHub by itself or a person, and that it has
        no tag yet."""
        tags = _tags_of(r.entry["plan"])
        if r.report["pr"].get("auto_merge"):

### Call 7

Command:
    sed -n 1260,1285p scripts/sdlc.py; grep -n "json.dumps" scripts/closing.py | head -30; grep -n "def _refuse\b\|def _ask_release\|def _save_release" -A25 scripts/closing.py | head -120
Exit: 0
Output:
    4502-        return _emit(report, 1)
    4503-    if r.plan is not None and (cases := sdlc._release_cases(r.main)) is not None:
    4504-        report["cases"] = cases
    4505-    report["asks"] = r.fresh or r.entry.get("approved") != r.key
    4506-    asked = dict.fromkeys(("question", "preview", "approves"))
    4507-    if report["asks"]:
    4508-        units = r.entry["plan"] if r.plan is None else _release_units(r.plan)
    4509-        # First, so long notes never cut them off.
    4510-        lines = [f"Tag, once merged: {_tags_of(units)}", f"Files: {', '.join(report['files'])}"]
    4511-        lines += ["", *report["notes"].splitlines()]
    4512-        asked = {"question": _release_question(r), "approves": r.key,
    4513-                 "preview": sdlc._preview_cut("\n".join(lines), None)}  # fmt: skip
    4514-    report.update(asked)
    4515-    return _emit(report, 0)
    4516-
    4517-
    4518-# ---------------------------------------------------------------- a record through a pull request
    4519-#
    4520-# `[git] land = "pr"` (554): a retrospective and a setup refresh, one path for both. The commit is
    4521-# made off the checkout, from the files the skill wrote there, and pushed to a branch of its own;

### Call 8

Command:
    sed -n 1115,1135p scripts/closing.py; sed -n 2565,2575p scripts/closing.py; grep -n "def _replace_json" -A15 scripts/sdlc.py; grep -n "def _release_units" -A20 scripts/closing.py | grep -n files
Exit: 0
Output:
    5307:def _replace_json(common: Path, path: Path, data: dict) -> None:
    5308-    """Write `data` to `path` in the git common dir by temp file and `os.replace()`, so a reader
    5309-    never sees half of it, as `factory.py`'s `_record_write()` does; raises OSError."""
    5310-    tmp_fd, tmp = tempfile.mkstemp(dir=common, prefix=".sdlc-factory-tmp-")
    5311-    os.close(tmp_fd)
    5312-    try:
    5313-        Path(tmp).write_text(json.dumps(data), encoding="utf-8", newline="\n")
    5314-        os.replace(tmp, path)
    5315-    except BaseException:
    5316-        Path(tmp).unlink(missing_ok=True)
    5317-        raise
    5318-
    5319-
    5320-def _take_ticket(common: Path, change: str, dependents: int, weight: int) -> tuple[str, int]:
    5321-    """`machine_pool.py`'s `_take_ticket()` at `normal`, a gate's of `weight`: the lock taken first,
    5322-    then the content written by temp file and `os.replace()`. Returns the token and the lock's
    9:3920-            "files": [*unit["version_files"], *log], "paths": unit["paths"],
    16:3927-COVERED = ("name", "version", "next", "tag", "notes", "files", "after_bump", "prepare")

### Call 9

Command:
    grep -rln "after_bump" tests | head; grep -n "def test.*after_bump\|def test.*prepare\|543\|not UTF-8\|utf-8 name\|\\\\xff\|surrogate" tests/test_release*.py 2>/dev/null | head -40; ls tests | head -80
Exit: 0
Output:
    test_host_cases.py
    test_inbox.py
    test_indicators.py
    test_intake.py
    test_land_pr.py
    test_land.py
    test_lifecycles.py
    test_machine.py
    test_metrics.py
    test_modules.py
    test_next_up.py
    test_nits.py
    test_nothing_local.py
    test_output_checks.py
    test_patch_lifecycle.py
    test_patch_round.py
    test_playbook.py
    test_pr_reading.py
    test_preflight.py
    test_prompt_paths.py

### Call 10

Command:
    sed -n 1,140p tests/test_release_pull_request.py; sed -n 300,420p tests/test_release_pull_request.py
Exit: 0
Output:
            encoding, errors = more.pop("encoding"), more.pop("errors", None)
            made = run(args, *rest, **more)
            added.append(args)
            made.stdout = (made.stdout + b"caf\xe9.log\0").decode(encoding, errors or "strict")
            made.stderr = made.stderr.decode(encoding, errors or "strict")
            return made

        with monkeypatch.context() as m:
            m.setattr(subprocess, "run", listing)
            code, out = _release(root, capsys)
        assert added and code == (1 if fails else 0), out
        assert ("exited 3" in " ".join(out["refusals"])) is fails and out["untracked"] == []
        assert _git(root, "status", "--porcelain") == "" and not (root / "lock.txt").exists()
        assert (_record(root) is None) is fails


    def _set_config(root: Path, text: str) -> None:
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "commit", "-q", "-am", "Another setting")
        _git(root, "push", "-q", "origin", "main")

### Call 11

Command:
    sed -n 540,620p tests/test_release.py; sed -n 1000,1025p tests/test_release.py; sed -n 1130,1180p tests/test_release.py; grep -n "^LOG\b\|^LOG =" tests/test_release_pull_request.py
Exit: 0
Output:
        assert (root / "new.txt").exists() and out["untracked"] == ["new.txt"]


    def test_a_prepare_that_stages_a_file_is_refused_and_unstaged(tmp_path: Path, capsys) -> None:
        root = _prepared(tmp_path, "echo x >> README.md; git add README.md")
        (root / "README.md").write_text("a repo\n", encoding="utf-8")
        _git(root, "add", "README.md")
        _git(root, "commit", "-q", "-m", "a readme")
        head = _git(root, "rev-parse", "HEAD")
        code, out = _run(capsys, sdlc.cmd_release, root)
        assert code == 1 and "README.md" in out["refusals"][0]
        assert _git(root, "rev-parse", "HEAD") == head
        assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""


    def test_a_failed_release_removes_the_changelog_it_created(tmp_path: Path, capsys) -> None:
        config = CONFIG + 'changelog = "CHANGELOG.md"\nafter_bump = "exit 1"\n'
        root = _repo(tmp_path, config=config)
        _close(root, "002-reopen-drafts", "patch")
    197:LOG = VERSIONS + 'changelog = "CHANGELOG.md"\n'

### Call 12

Command:
    cd "$(mktemp -d)" && python3 -c "
    import os; open(os.fsdecode(b'caf\xe9.lock'),'w').write('x'); print(os.listdir(b'.'))"; git init -q . && git add -A && git -c core.quotePath=true ls-files && git ls-files -z | od -c | head -3
Exit: 0
Output:
    Traceback (most recent call last):
      File "<string>", line 2, in <module>
        import os; open(os.fsdecode(b'caf\xe9.lock'),'w').write('x'); print(os.listdir(b'.'))
                   ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    OSError: [Errno 92] Illegal byte sequence: 'caf\udce9.lock'
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/593-release-paths-round-trip

### Call 13

Command:
    d=$(mktemp -d); cd $d && git init -q . && git commit -q --allow-empty -m init && n=$(printf 'caf\351.lock') && b=$(echo old | git hash-object -w --stdin) && git update-index --add --cacheinfo 100644,$b,"$n" && git update-index --skip-worktree "$n" && git commit -q -m add && git status --porcelain --untracked-files=no; echo "status=$?"; b2=$(echo new | git hash-object -w --stdin); git update-index --cacheinfo 100644,$b2,"$n"; git diff --name-only HEAD; echo ---; git add -- "$n"; echo "add=$?"; git commit -q -m x; echo "commit=$?"; git show --name-only --format= HEAD; git reset -q HEAD -- "$n"; echo "reset=$?"; git ls-tree -r --name-only HEAD -- "$n"; git checkout -q -- "$n"; echo "co=$?"; git status --porcelain; git --version
Exit: 0
Output:
    status=0
    "caf\351.lock"
    ---
    add=0
    commit=0
    "caf\351.lock"
    reset=0
    error: pathspec 'caf�.lock' did not match any file(s) known to git
    co=1
    git version 2.56.0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/593-release-paths-round-trip

### Call 14

Command:
    grep -n "runs-on\|pytest\|check.sh" .github/workflows/check.yml; grep -n "^def _run\b\|^def _run(\|^def _git(\|^def _repo(\|^CONFIG\|^def _prepared" -A8 tests/test_release.py | head -60
Exit: 0
Output:
    --
    99:def _run(capsys, fn, *args) -> tuple[int, dict]:
    100-    code = fn(*args)
    101-    return code, json.loads(capsys.readouterr().out)
    102-
    103-
    104-def _state(root: Path) -> tuple[str, str, str]:
    105-    return _git(root, "status", "--porcelain"), _git(root, "tag"), _git(root, "rev-parse", "HEAD")
    106-
    107-
    --
    959:def _prepared(tmp_path: Path, prepare: str, publish: str | None = None) -> Path:
    960-    """A repo with `release.prepare` (and maybe `release.publish`) set and a patch to release."""
    961-    config = CONFIG + f"prepare = {json.dumps(prepare)}\n"
    962-    config += f"publish = {json.dumps(publish)}\n" if publish else ""
    963-    root = _repo(tmp_path, config=config)
    964-    _close(root, "002-reopen-drafts", "patch")
    965-    return root
    966-
    967-

### Call 15

Command:
    grep -n "def _emit" -A8 scripts/closing.py scripts/sdlc.py; grep -n "def _release_pr\b" -A40 scripts/closing.py | grep -n "emit\|print" ; grep -n "def changelog_section" -A15 scripts/sdlc.py | head -20
Exit: 0
Output:
    scripts/closing.py-1411-
    scripts/closing.py-1412-def _close_target(
    scripts/closing.py-1413-    root: Path, main: Path, ident: str | None, check_only: bool, own_repo: bool
    scripts/closing.py-1414-) -> _Close:
    10441:def changelog_section(home: Path, version: str, notes: str, today: str) -> str:
    10442-    """This release's changelog section, from the changelog template (the host's, else the
    10443-    plugin's), ending in one newline. Filled by `str.replace`, so a brace in a note is text, and
    10444-    `{{notes}}` last, so a placeholder a note holds stays as written."""
    10445-    text = template_path(home, "changelog.md")[0].read_text(encoding="utf-8")
    10446-    text = text.replace("{{version}}", version).replace("{{date}}", today)
    10447-    return text.replace("{{notes}}", notes).rstrip("\r\n") + "\n"
    10448-
    10449-
    10450-def with_changelog(text: str, section: str) -> str:
    10451-    """`text` with this release's section added: right after the first `CHANGELOG_MARKER` line
    10452-    when there is one, every byte above it kept; else on top, under its `# ` title when it has
    10453-    one."""
    10454-    lines = text.splitlines(keepends=True)
    10455-    at = next((i for i, line in enumerate(lines) if line.strip() == CHANGELOG_MARKER), None)
    10456-    if at is not None:

### Call 16

Command:
    grep -n "^def _refuse\|_emit(" scripts/closing.py | head -30
Exit: 0
Output:
    3178:    return _emit(report, 0)
    3207:    return _emit(c.report, 0)
    3219:    return _emit(c.report, 0)
    3540:        return _emit(c.report, 1)
    3565:        return _emit(report, 0)
    3710:        return _emit(report, 1)
    3731:    return _emit(report, 0)
    4135:    return _emit(r.report, 0)
    4297:    return _emit(report, 0)
    4502:        return _emit(report, 1)
    4515:    return _emit(report, 0)
    4982:        return _emit(report, 0)
    4996:        return _ask_record(r, names) if r.check_only else _emit(report, 1)
    5071:        return _emit(report, 1)
    5149:    return _emit(r.report, 0)
    5184:        return _emit(report, 1)
    5195:    return _emit(report, 0)
    5333:        return _emit(report, 1)
    5342:    return _emit(report, 0)
    5467:    _emit({"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}, 0)

### Call 17

Command:
    sed -n 1,30p tests/test_git_reads.py; grep -rn "_others\b\|\"_others\"\|_git_err\b" tests/*.py | grep -v "_others_commits\|carries_others" | head
Exit: 0
Output:
    SCRIPTS = ROOT / "plugins" / "factory" / "scripts"


    def _load(name: str, path: Path):
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    tests/test_board_browser.py:473:def test_the_strip_names_what_waits_on_others(board_url, chromium) -> None:
    tests/test_factory_ui.py:104:def test_the_ui_reviewers_scale_like_the_others(role) -> None:
    tests/test_register_lands.py:194:    real = sdlc._git_err
    tests/test_register_lands.py:203:    monkeypatch.setattr(sdlc, "_git_err", flaky)
    tests/test_release_pull_request.py:1469:            _killed(m, sdlc, "_git_err", before,
    tests/test_release_pull_request.py:1565:    old, run = _tags(root), sdlc._git_err
    tests/test_release_pull_request.py:1573:        m.setattr(sdlc, "_git_err", failing)
    tests/test_sdlc.py:2861:    real = sdlc._git_err
    tests/test_sdlc.py:2867:    monkeypatch.setattr(sdlc, "_git_err", recording)
    tests/test_skills.py:867:# A git call naming push: `_git(home, "push", …)`, `_git_err(…)`, or a `["git", …]` list.

### Call 18

Command:
    sed -n 1,32p tests/test_release.py; sed -n 1180,1200p tests/test_release.py
Exit: 0
Output:
        code, _ = _run(capsys, sdlc.cmd_release, root)
        assert code == 1 and not (root / "CHANGELOG.md").exists()
        fixed = CONFIG + 'changelog = "CHANGELOG.md"\n'
        (root / ".sdlc" / "config.toml").write_text(fixed, encoding="utf-8")
        _git(root, "commit", "-q", "-am", "after_bump fixed")
        code, out = _run(capsys, sdlc.cmd_release, root)
        assert code == 0, out["refusals"]
        assert (root / "CHANGELOG.md").read_text(encoding="utf-8").count("## 0.4.3") == 1


    def test_reference_names_the_changelog_marker_and_the_notes_push() -> None:
        text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        for needed in (
            "<!-- sdlc:releases -->",
            "--notes-from-tag",
            "refs/notes/sdlc`",
            "__version__",
            "`changelog.md`",
        ):
            assert needed in text, needed

### Call 19

Command:
    uv run --group dev pytest -q tests/test_release.py -k "isn_t_utf_8" 2>&1 | tail -30
Exit: 0
Output:
        stdout, stderr = self._communicate(input, endtime, timeout)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:2153: in _communicate
        stdout = self._translate_newlines(stdout,
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <Popen: returncode: 0 args: ['git', '-C', '/private/var/folders/77/7hp7dyv13...>
    data = b'caf\xe9.lock\x00pkg.json\x00pyproject.toml\x00', encoding = 'utf-8'
    errors = 'strict'

        def _translate_newlines(self, data, encoding, errors):
    >       data = data.decode(encoding, errors)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 3: invalid continuation byte

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:1086: UnicodeDecodeError
    =========================== short test summary info ============================
    FAILED tests/test_release.py::test_a_tracked_name_that_isn_t_utf_8_is_released[index]
    FAILED tests/test_release.py::test_a_prepare_touching_a_name_that_isn_t_utf_8_is_put_back[index]
    2 failed, 2 skipped, 109 deselected in 4.70s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_release.py -k "isn_t_utf_8" 2>&1 | tail -30
Exit: 0
Output:
        stdout, stderr = self._communicate(input, endtime, timeout)
                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:2157: in _communicate
        stderr = self._translate_newlines(stderr,
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    self = <Popen: returncode: 255 args: ['git', '-C', '/private/var/folders/77/7hp7dyv...>
    data = b'error: unable to create file caf\xe9.lock: Illegal byte sequence\n'
    encoding = 'utf-8', errors = 'strict'

        def _translate_newlines(self, data, encoding, errors):
    >       data = data.decode(encoding, errors)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 32: invalid continuation byte

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:1086: UnicodeDecodeError
    =========================== short test summary info ============================
    FAILED tests/test_release.py::test_a_tracked_name_that_isn_t_utf_8_is_released[index]
    FAILED tests/test_release.py::test_a_prepare_touching_a_name_that_isn_t_utf_8_is_put_back[index]
    2 failed, 2 skipped, 109 deselected in 2.47s

### Call 21

Command:
    sed -n 10533,10540p scripts/sdlc.py
Exit: 0
Output:
        return _others(home, "--exclude-standard") or set()


    def _put_back(home: Path, paths: list[str]) -> None:
        """Put these paths back as HEAD has them: unstaged, and their HEAD text checked out. A path
        HEAD lacks is left untracked, never deleted, and kept out of the checkout, whose whole
        pathspec git refuses over one path it can't match."""
        if not paths:

### Call 22

Command:
    uv run --group dev pytest -q tests/test_release.py -k "isn_t_utf_8" 2>&1 | tail -30
Exit: 0
Output:
                        # POSIX _communicate already populated the output so
                        # far into the TimeoutExpired exception.
                        process.wait()
                    raise
                except:  # Including KeyboardInterrupt, communicate handled that.
                    process.kill()
                    # We don't call process.wait() as .__exit__ does that for us.
                    raise
                retcode = process.poll()
                if check and retcode:
    >               raise CalledProcessError(retcode, process.args,
                                             output=stdout, stderr=stderr)
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-827/test_a_tracked_name_that_isn_t1/repo', 'cat-file', 'blob', 'HEAD:caf\udce9.lock']

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:571: CalledProcessError
    - output of `git -C <tmp>/pytest-of-<user>/pytest-827/test_a_tracked_name_that_isn_t1/repo cat-file blob HEAD:caf\udce9.lock` -
    fatal: path 'caf�.lock' does not exist in 'HEAD'
    =========================== short test summary info ============================
    FAILED tests/test_release.py::test_a_tracked_name_that_isn_t_utf_8_is_released[index]
    1 failed, 1 passed, 2 skipped, 109 deselected in 2.78s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_release.py -k "isn_t_utf_8" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_release.py:1242: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_release.py::test_a_tracked_name_that_isn_t_utf_8_is_released[index]
    1 failed, 1 passed, 2 skipped, 109 deselected in 2.54s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_release.py -k "isn_t_utf_8" 2>&1 | grep -B5 "Error" | head -30
Exit: 0
Output:
            back to git as the same bytes, commits it, and prints it as JSON's escape."""
            root = _locked(tmp_path, ODD_STEPS["after_bump", where])
            odd_name(root, where)
            code, out = _run(capsys, sdlc.cmd_release, root)
    >       assert code == 0, out["refusals"]
    E       AssertionError: ['commit failed: The following paths and/or pathspecs matched paths that exist
    E         outside of your sparse-checkout defini...Disable or modify the sparsity rules.
    E         hint: Disable this message with "git config set advice.updateSparsePath false"']
    E       assert 1 == 0

    tests/test_release.py:1242: AssertionError

### Call 25

Command:
    uv run --group dev pytest -q tests/test_release.py -k "isn_t_utf_8" 2>&1 | tail -3
Exit: 0
Output:
    s.s.                                                                     [100%]
    2 passed, 2 skipped, 109 deselected in 8.44s

### Call 26

Command:
    which docker podman colima orb 2>&1 | head; ls /Volumes
Exit: 0
Output:
    <home>/.docker/bin/docker
    podman not found
    colima not found
    orb not found
    Macintosh HD
    Recovery

### Call 27

Command:
    timeout 20 docker info --format '{{.ServerVersion}}' 2>&1 | tail -2; timeout 10 docker images --format '{{.Repository}}:{{.Tag}}' 2>&1 | head
Exit: 0
Output:
    Cannot connect to the Docker daemon at unix://<home>/.docker/run/docker.sock. Is the docker daemon running?
    Cannot connect to the Docker daemon at unix://<home>/.docker/run/docker.sock. Is the docker daemon running?

### Call 28

Command:
    grep -n "^def _git\b\|^def _git(" -A6 tests/test_pull_request.py; grep -n "def _refs" -A4 tests/test_pull_request.py
Exit: 0
Output:
    37:def _git(root: Path, *args: str) -> str:
    38-    out = subprocess.run(
    39-        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    40-    )
    41-    return out.stdout.strip()
    42-
    43-
    596:def _refs(repo: Path) -> str:
    597-    return _git(repo, "for-each-ref", "--format=%(refname) %(objectname)")
    598-
    599-
    600-def _record(root: Path) -> dict:

### Call 29

Command:
    uv run --group dev pytest -q tests/test_release_pull_request.py -k "round_trips_through" 2>&1 | grep -E "^E |passed|failed|Error" | head -30
Exit: 0
Output:
    E       UnicodeEncodeError: 'utf-8' codec can't encode character '\udce9' in position 119: surrogates not allowed
    scripts/closing.py:1408: UnicodeEncodeError
    E       UnicodeEncodeError: 'utf-8' codec can't encode character '\udce9' in position 901: surrogates not allowed
    scripts/closing.py:1408: UnicodeEncodeError
    2 failed, 2 skipped, 140 deselected in 3.81s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_release_pull_request.py -k "round_trips_through" 2>&1 | grep -E "^E |passed|failed|Error" | head -30
Exit: 0
Output:
    2 passed, 2 skipped, 140 deselected in 2.39s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_release_pull_request.py tests/test_release.py -k "isn_t_utf_8 or aren_t_utf_8 or name_that" 2>&1 | tail -3
Exit: 0
Output:
    ....s.s.ss.s.                                                            [100%]
    8 passed, 5 skipped, 245 deselected in 7.02s

### Call 32

Command:
    uv run --group dev pytest -q "tests/test_release.py::test_a_tracked_name_that_isn_t_utf_8_is_released[index]" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 3: invalid continuation byte
    1 failed in 1.35s

### Call 33

Command:
    uv run --group dev pytest -q "tests/test_release.py::test_a_tracked_name_that_isn_t_utf_8_is_released[index]" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       UnicodeEncodeError: 'utf-8' codec can't encode character '\udce9' in position 121: surrogates not allowed
    1 failed in 0.88s

### Call 34

Command:
    uv run --group dev pytest -q "tests/test_release.py::test_a_prepare_touching_a_name_that_isn_t_utf_8_is_put_back[index]" 2>&1 | grep -E "^E |passed|failed|in _put_back" | head -5
Exit: 0
Output:
    scripts/sdlc.py:10544: in _put_back
    E       UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 3: invalid continuation byte
    1 failed in 0.91s

### Call 35

Command:
    uv run --group dev pytest -q "tests/test_release.py::test_a_prepare_touching_a_name_that_isn_t_utf_8_is_put_back[index]" 2>&1 | grep -E "^E |passed|failed|in _put_back|in _git_err" | head -5
Exit: 0
Output:
    scripts/sdlc.py:10545: in _put_back
    scripts/sdlc.py:10497: in _git_err
    E       UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 32: invalid continuation byte
    1 failed in 0.86s

### Call 36

Command:
    uv run --group dev pytest -q "tests/test_release_pull_request.py::test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal[after_bump-index]" 2>&1 | grep -E "^E |passed|failed|in _restore_release" | head -5
Exit: 0
Output:
    scripts/sdlc.py:10860: in _restore_release
    E       UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 3: invalid continuation byte
    1 failed in 1.35s

### Call 37

Command:
    uv run --group dev pytest -q "tests/test_release_pull_request.py::test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal[after_bump-index]" 2>&1 | grep -E "^E |passed|failed|closing.py:" | head -5
Exit: 0
Output:
    scripts/closing.py:3859: in _release_pr
    scripts/closing.py:4038: in _propose_release
    scripts/closing.py:4124: in _tell_release
    scripts/closing.py:4136: in _said_waiting
    E       UnicodeEncodeError: 'utf-8' codec can't encode character '\udce9' in position 119: surrogates not allowed

### Call 38

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_release.py tests/test_release_pull_request.py tests/test_release_units.py tests/test_windows.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 97%]
    ..............                                                           [100%]
    657 passed, 5 skipped in 312.23s (0:05:12)

### Call 39

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/closing.py tests/test_release.py tests/test_release_pull_request.py; uv run --group dev ruff format --check scripts/sdlc.py scripts/closing.py tests/test_release.py tests/test_release_pull_request.py; git grep -n "surrogate\|errors=\"replace\"\|isn't UTF-8\|not UTF-8" -- docs README.md plugins/factory/README.md | head
Exit: 0
Output:
    All checks passed!
    4 files already formatted
    docs/REFERENCE.md:150:as UTF-8, with any byte that isn't UTF-8 replaced.

### Call 40

Command:
    sed -n 145,152p docs/REFERENCE.md; git grep -n "after_bump\|untracked" -- docs/REFERENCE.md | grep -i "name\|byte" | head
Exit: 0
Output:
    the repo root on every platform: `/bin/sh` on macOS and Linux, and on Windows the `sh` on `PATH`,
    Git for Windows', never `cmd.exe`. So one config means the same thing in every session, whichever
    shell Claude Code runs its own commands in there, PowerShell or Git Bash: the commands a host
    configures still run through Git for Windows' `sh`. With no `sh` on Windows the command is
    refused, saying so. Their output is read
    as UTF-8, with any byte that isn't UTF-8 replaced.

    With `commands.close_cleanup_runs = true`, `/sdlc:close` names the cleanup in its question, and a
    docs/REFERENCE.md:84:tag = "{name}/v{version}"                   # optional: else [release]'s; changelog, after_bump, prepare and publish too, each with {name}
    docs/REFERENCE.md:124:  checkout's, where it runs: a setup that links untracked data into the worktree names both.
    docs/REFERENCE.md:136:  `git -C {checkout} diff --name-only {base}` together with the untracked files,

### Call 41

Command:
    cat > .sdlc/work/593-release-paths-round-trip/notes.md <<'EOF'
    # Notes

    > What the build of 593 left for later.

    ## Left for later

    - [ ] `_git()` decodes git's stderr strictly too, though it discards it: any `_git()` call whose git
      error names a path with bytes that aren't UTF-8 raises. 593 moved only the release's calls that
      hand such names back (`_put_back()`'s reset and checkout) to `_git_err()`.
    - [ ] `closing._handoff()` reparses a child's JSON and prints it with `json.dumps(…,
      ensure_ascii=False)`: a surrogate in it would raise there. Close reads no such names today.
    EOF
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 593
Exit: 1
Output:
    remote-gate-time 1.799 tests/test_metrics.py
    remote-gate-time 1.909 tests/test_nits.py
    remote-gate-time 4.157 tests/test_preflight.py
    remote-gate-time 47.729 tests/test_pull_review.py
    remote-gate-time 13.111 tests/test_release.py
    remote-gate-time 20.056 tests/test_remote_gate.py
    remote-gate-time 0.220 tests/test_risk.py
    remote-gate-time 20.531 tests/test_sdlc.py
    remote-gate-time 0.693 tests/test_ship_ledger.py
    remote-gate-time 2.893 tests/test_ship_rounds.py
    remote-gate-time 3.096 tests/test_status.py
    remote-gate-time 3.696 tests/test_unrun.py
    remote-gate-time 28.422 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_release_pull_request.py::test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal[after_bump-disk] - AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json', 'CHANGELOG.md', '
    FAILED tests/test_release_pull_request.py::test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal[prepare-disk] - AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json', 'CHANGELOG.md'], ...
    FAILED tests/test_release.py::test_a_tracked_name_that_isn_t_utf_8_is_released[disk] - AssertionError: assert 'caf\udce9.lock' in ['pkg.json', 'pyproject.toml', 'caf*.lock']
    FAILED tests/test_release.py::test_a_prepare_touching_a_name_that_isn_t_utf_8_is_put_back[disk] - assert (0 == 1)
    Remote gate red (red at gate (4): pytest, gate (2): pytest): run 51943645432

### Call 42

Command:
    uv run --group dev python -c "
    import sys; sys.path.insert(0,'tests'); import test_release as t
    for k,v in t.ODD_STEPS.items(): print(k, v)" && d=$(mktemp -d) && cd $d && /bin/sh -c "echo 0.4.3 >> \"\$(printf 'caf\\351.lock')\"" ; ls | od -c | head -2
Exit: 75
Output:
    593-release-paths-round-trip: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 43

Command:
    d=$(mktemp -d) && cd $d && /bin/sh -c "echo 0.4.3 >> \"\$(printf 'caf\\351.lock')\"" ; ls | od -c | head -2; cd <path-to-clone>/.claude/worktrees/593-release-paths-round-trip && sed -n 1194,1205p tests/test_release.py
Exit: 0
Output:
    /bin/sh: caf�.lock: Illegal byte sequence
    ODD = "caf\udce9.lock"
    ODD_SH = "$(printf 'caf\\351.lock')"
    # What each command does to the file: on disk, or, where the disk refuses the name, in git's
    # index alone, the way a sparse checkout holds a path it never writes.
    ODD_STEPS = {
        ("after_bump", "disk"): f'echo {{version}} >> "{ODD_SH}" && git add -A',
        ("after_bump", "index"): "git update-index --cacheinfo "
        f"100644,$(echo {{version}} | git hash-object -w --stdin),{ODD_SH}",
        ("prepare", "disk"): f'echo x >> "{ODD_SH}"',
        ("prepare", "index"): "git update-index --cacheinfo "
        f"100644,$(echo x | git hash-object -w --stdin),{ODD_SH}",
    }

### Call 44

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 593 2>&1 | grep -v "^remote-gate-time\|^\.\.\.\|^\[" | tail -25
Exit: 0
Output:
                if where == "disk":
    >               assert rel.odd_text(remote, BRANCH) == "old\n0.4.3\n"
    E               AssertionError: assert 'old\n0.5.0\n' == 'old\n0.4.3\n'
    E
    E                   old
    E                 - 0.4.3
    E                 + 0.5.0

    tests/test_release_pull_request.py:437: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_release_pull_request.py::test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal[after_bump-disk] - AssertionError: assert 'old\n0.5.0\n' == 'old\n0.4.3\n'

        old
      - 0.4.3
      + 0.5.0
    1 failed, 2189 passed, 87 skipped in 269.06s (0:04:29)
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_release_pull_request.py::test_a_tracked_name_that_isn_t_utf_8_round_trips_through_a_proposal[after_bump-disk] - AssertionError: assert 'old\n0.5.0\n' == 'old\n0.4.3\n'
    Remote gate red (red at gate (4): pytest): run 51945818011

### Call 45

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 593 2>&1 | grep -v "^remote-gate-time\|^\.\.\.\|^\[" | tail -8
Exit: 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 46

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 593 > /tmp/593-check.log 2>&1; echo "exit=$?"; grep -E "passed|failed|Remote gate|Validation" /tmp/593-check.log | tail -6
Exit: 0
Output:
    exit=0
    Remote gate run 51947445702 dispatched
    Remote gate passed: run 51947445702
    ✔ Validation passed
    ✔ Validation passed

### Call 47

Command:
    uv run --group dev pytest -q tests/test_release.py tests/test_release_pull_request.py -k "utf_8"
Exit: 0
Output:
    s.s.....s.s.s                                                            [100%]
    8 passed, 5 skipped, 245 deselected in 4.66s

### Call 48

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/closing.py tests/test_release.py tests/test_release_pull_request.py
Exit: 0
Output:
    All checks passed!

### Call 49

Command:
    git status --short
Exit: 0
Output:
     M scripts/closing.py
     M scripts/sdlc.py
     M tests/test_release.py
     M tests/test_release_pull_request.py
    ?? .sdlc/work/593-release-paths-round-trip/

