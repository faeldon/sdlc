# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ddc9bccf-1c81-4ab6-babc-acd16228f4f9
Task: build

### Call 1

Command:
    ls .sdlc/work/617-release-paths-stay-literal && cat .sdlc/work/617-release-paths-stay-literal/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      the same way, should change with `_git()`. The seed doesn't name it; left out unless the build
      finds it on a release path.

    ## Approach

    Nits taken in: 2026-12-26-46.

    In `scripts/sdlc.py`, give `_put_back()`'s `reset`, `ls-tree` and `checkout` and `commit()`'s `add`
    a leading `--literal-pathspecs`, and in `scripts/closing.py` the proposed release's
    `add -f -- *report["files"]` (its `_git_bytes` loop at `:4089`) and `_release_unready()`'s
    `ls-tree`, which also moves to `sdlc._git_paths()` in place of `sdlc._git()` and the hand split.
    In `_git()`, stop decoding stderr strictly: capture it as bytes or decode it with
    `errors="replace"`, keeping stdout's strict decode and the memo unchanged, and catch nothing new.
    In `_handoff()`, print both reports with `sdlc._json_text()`. Tests in `tests/test_release.py`
    (beside 593's at `:1191–1260`), `tests/test_release_pull_request.py`, and the close hand-off tests,
    each a scratch repo with a file named `*` (or a non-UTF-8 name) and an ignored file beside it.
    ?? .sdlc/work/617-release-paths-stay-literal/
    ac13948a Update 2026-12-26-45, 2026-12-26-49; Groom register
    dfb879ab Retire 2026-12-27-1
    9ae08689 Close 613-comments-only-where-code-cant-say

### Call 2

Command:
    sed -n 1225,1300p scripts/sdlc.py; grep -n "def _git_paths\|def _git_bytes\|def _put_back\|def git_memo" scripts/sdlc.py
Exit: 0
Output:
    def _utf8_streams() -> None:
        """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
        `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
        for stream in (sys.stdout, sys.stderr):
            with suppress(AttributeError, ValueError, OSError):
                stream.reconfigure(encoding="utf-8")


    def _sh(command: str) -> list[str]:
        """The argv that runs a host's command, or a check's, through `sh -c` on every platform:
        `/bin/sh`, as `shell=True` uses, and on Windows the `sh` on PATH, Git for Windows', never
        `cmd.exe`, so one config means one thing everywhere. Raises OSError when Windows has none.
        `trackers/command.py` keeps a copy, pinned to this one by a test."""
        if os.name != "nt":
    1133:def git_memo():
    1150:def git_memo_off():
    1263:def _git_paths(root: Path, *args: str) -> list[str] | None:
    10589:def _put_back(home: Path, paths: list[str]) -> None:

### Call 3

Command:
    sed -n 10560,10620p scripts/sdlc.py; echo ----; sed -n 11040,11100p scripts/sdlc.py
Exit: 0
Output:
        steps = [
            *_release_edits(rel),
            ("commit", commit),
            *((_step_label(p, "tag"), partial(_make_tag, home, made, p["tag"], p["notes"]))
              for p in rel.picks),
            *((_step_label(p, "note"), partial(_note_prepared, home, p["tag"], h))
              for p, h in prepared),
        ]  # fmt: skip
        # In this plugin's repo, what release's question says of the skills' cases: advice, never a
        # refusal.
        if (cases := _release_cases(home)) is not None:
            report["cases"] = cases
        if check_only:
            names = [name for name, _ in steps]
            if in_flight and r.leftover and r.leftover["deletes"]:
                names.append("delete branch")
            report["skipped"] = [f"{name} (--check)" for name in names]
            return emit(0)
        for i, (name, step) in enumerate(steps):
            if err := step():

### Call 4

Command:
    grep -n "def _release_unready\|def _handoff\|report\[\"files\"\]\|literal-pathspecs" scripts/closing.py
Exit: 0
Output:
    1062:def _handoff(main: Path, argv: list[str], ran: str, report: dict, release=None) -> int:
    3979:def _release_unready(r: _ReleasePr) -> list[str]:
    3991:    if files := r.report["files"]:
    4054:    swept = [f for f in report["files"] if f in r.plan.strays and f not in r.plan.created]
    4089:        for args in (["read-tree", r.tip], ["add", "-f", "--", *report["files"]], ["write-tree"]):
    4263:    report["files"] = list(dict.fromkeys(f for u in units for f in u["files"]))
    4809:            made = _git_bytes(r.main, "--literal-pathspecs", *args, env=env)
    5081:            sdlc._git(main, "--literal-pathspecs", "reset", "-q", "--", *paths)
    5082:            listed = sdlc._git(main, "--literal-pathspecs", "ls-tree", "-r", "--name-only", "-z",
    5086:                main, "--literal-pathspecs", "checkout", "-q", "HEAD", "--", *known

### Call 5

Command:
    sed -n 1062,1140p scripts/closing.py; echo ----; sed -n 3975,4000p scripts/closing.py; echo ---; sed -n 4075,4105p scripts/closing.py
Exit: 0
Output:
        with tempfile.TemporaryDirectory(prefix="sdlc-release-") as tmp:
            env = {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
            # Forced: a file `after_bump` staged goes in as a local release takes it, ignored or not.
            for args in (["read-tree", r.tip], ["add", "-f", "--", *report["files"]], ["write-tree"]):
                made = _git_bytes(r.main, *args, env=env)
                if made.returncode:
                    break
        if not made.returncode:
            tree = made.stdout.decode("utf-8").strip()
            said = ("-m", r.plan.subject, "-m", report["notes"])
            made = _git_bytes(r.main, "commit-tree", tree, "-p", r.tip, *said)
        if made.returncode:
            return "", f"commit failed: {made.stderr.decode('utf-8', 'replace').strip()}"
        return made.stdout.decode("utf-8").strip(), None


    def _tell_release(r: _ReleasePr) -> int:
        """Open or update the pull request for the commit just pushed, and record it."""
        entry, report = r.entry, r.report
        body = (

### Call 6

Command:
    grep -n "def _git_err" -A18 scripts/sdlc.py; sed -n 1150,1290p tests/test_release.py
Exit: 0
Output:
            f"prepare failed: release.prepare changed tracked files: {ODD}; build into an "
            "untracked or ignored path"
        ]
        assert _git(root, "rev-parse", "HEAD") == head and _git(root, "tag", "-l", "v0.4.3") == ""
        assert _git(root, "diff", "--cached", "--name-only", "HEAD") == ""
        if where == "disk":  # held in the index alone, it has no text to check out
            assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
            assert (root / ODD).read_text(encoding="utf-8") == "old\n"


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

### Call 7

Command:
    grep -n "^def _locked\|^def _prepared\|^CONFIG\|^def _repo\|^def _run\b\|^def _run(" -A14 tests/test_release.py | head -100
Exit: 0
Stages: 0 0
Output:
    576-    root = _locked(tmp_path, "echo {version} >> uv.lock")
    577-    code, out = _run(capsys, sdlc.cmd_release, root)
    578-    assert code == 0, out["refusals"]
    579-    assert out["done"] == ["version files", "after bump", "commit", "tag"]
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
    968-BUILD = "mkdir -p dist && touch dist/pkg-{version}.tgz && ls dist"
    969-
    970-
    971-def test_prepare_runs_after_the_bump_and_its_output_is_noted_on_the_tag(tmp_path, capsys):
    972-    root = _prepared(tmp_path, BUILD)
    973-    code, out = _run(capsys, sdlc.cmd_release, root)

### Call 8

Command:
    cd /tmp && rm -rf lp && mkdir lp && cd lp && git init -q && echo a > '*' && echo b > x && printf 'secret.env\n' > .gitignore && git add -A && git commit -qm i && echo s > secret.env && echo n > notes.txt && echo c >> '*' && git add -- '*'; git status --short; git reset -q; git -c core.quotepath=off add -f -- '*'; git status --short --ignored
Exit: 0
Output:
    M  *
    A  notes.txt
    M  *
    A  notes.txt
    A  secret.env
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/617-release-paths-stay-literal

### Call 9

Command:
    grep -n "^def \|after_bump\|ODD\|udc" tests/test_release_pull_request.py | head -120
Exit: 0
Stages: 0 0
Output:
    1239:def test_a_commit_somebody_pushed_is_never_deleted(
    1281:def test_only_their_commits_are_listed(tmp_path, fake, remote, capsys, monkeypatch, how) -> None:
    1313:def test_no_branch_is_deleted_without_its_yes(tmp_path, fake, remote, capsys, key) -> None:
    1324:def test_git_push_off_deletes_nothing(tmp_path, fake, remote, capsys) -> None:
    1341:def test_a_remote_that_refuses_deletions_keeps_the_branch(tmp_path, fake, remote, capsys) -> None:
    1355:def test_a_leftover_never_stops_a_local_release(tmp_path, fake, remote, capsys, why) -> None:
    1378:def test_check_of_a_closed_one_writes_nothing(tmp_path, fake, remote, capsys, theirs) -> None:
    1389:def test_a_push_the_record_missed_is_still_release_s_own(
    1409:def test_a_proposal_with_no_pull_request_keeps_its_branch(
    1430:def _back_to_pr(root: Path) -> None:
    1437:def test_the_next_proposal_goes_on_after_a_closed_one(
    1460:def test_a_stopped_proposal_names_its_leftover(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1479:def test_the_ref_keeps_the_commit_that_is_on_the_branch(
    1505:def _stopped_over_a_leftover(tmp_path, fake, capsys, monkeypatch, stop, before) -> tuple[Path, str]:
    1525:def test_a_proposal_stopped_over_a_leftover_still_replaces_it(
    1545:def test_a_ref_that_can_t_be_moved_is_moved_by_the_rerun(tmp_path, fake, remote, capsys) -> None:
    1563:def test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused(
    1573:def test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal(
    1594:def test_one_pull_request_carries_every_unit(tmp_path, fake, remote, capsys, unit, tags) -> None:
    1607:def test_no_unit_is_tagged_when_one_can_t_be(tmp_path, fake, remote, capsys, monkeypatch) -> None:

### Call 10

Command:
    sed -n 1,135p tests/test_release_pull_request.py; sed -n 195,260p tests/test_release_pull_request.py; sed -n 380,460p tests/test_release_pull_request.py
Exit: 0
Output:
            assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""


    def test_a_stray_named_with_bytes_that_aren_t_utf_8_is_never_taken(
        tmp_path, fake, remote, capsys
    ) -> None:
        """593: R4's stray, named with bytes that aren't UTF-8: read before the release and again from
        what `git add -A` staged, the two names match, so it is refused, never proposed. Skipped where
        the filesystem refuses the name."""
        sweep = 'after_bump = "echo new > lock.txt && git add -A"\n'
        root = _repo(tmp_path, _config(more=LOG + sweep))
        try:
            (root / rel.ODD).write_text("my own\n", encoding="utf-8")
        except OSError as e:
            pytest.skip(f"this filesystem refuses a name that isn't UTF-8: {e}")
        before = _refs(remote)
        out = _refused(root, capsys, rel.ODD, "before the release")
        assert (root / rel.ODD).read_text(encoding="utf-8") == "my own\n"
        assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
        assert _refs(remote) == before and _record(root) is None and out["done"]

### Call 11

Command:
    sed -n 4000,4015p scripts/closing.py; grep -n "_release_unready\|_put_back(" scripts/*.py; grep -n "pytestmark\|portable" tests/test_release.py tests/test_release_pull_request.py tests/test_pull_request.py | head; grep -n "_handoff" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/in_process.py:41:        "test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff",
    tests/test_adoption.py:823:def test_the_plugins_own_pull_request_is_proposed_through_both_handoffs(
    tests/test_adoption.py:846:def test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs(
    tests/test_archive.py:354:    monkeypatch.setattr(sdlc.closing, "_handoff", record)
    tests/test_archive.py:471:def test_no_handoff_when_the_change_leaves_scripts_alone(own_tree) -> None:
    tests/test_archive.py:477:def test_no_handoff_when_the_running_copy_is_the_changes(own_tree, monkeypatch) -> None:
    tests/test_archive.py:485:def test_the_variable_stops_a_second_handoff_and_turns_the_first_off(
    tests/test_archive.py:494:def test_no_handoff_off_a_change_branch(own_tree) -> None:
    tests/test_land.py:118:def test_a_pinned_sdlc_call_stops_the_own_script_handoff(tmp_path, monkeypatch) -> None:
    tests/test_modules.py:65:    "_handoff",
    tests/test_modules.py:1645:CORE_RERUNS = {"_handoff", "_run_own"}
    tests/test_modules.py:1693:    so are the script's re-runs of itself, `_handoff()` and `_run_own()`; fewer host commands
    tests/test_train.py:375:    """What `_handoff()` reads of a child process: its two pipes, its exit, and a kill."""
    tests/test_train.py:408:def test_the_handoff_asks_for_the_release_only_on_its_own_hold(tmp_path, monkeypatch) -> None:
    tests/test_train.py:419:        cl._handoff(root, ["001"], "merged", dict(report), **kwargs)
    tests/test_train.py:451:def test_the_handoff_passes_the_hold_and_the_child_takes_no_lock(tmp_path, monkeypatch) -> None:
    tests/test_train.py:634:    scope; `_handoff()` runs it on this interpreter. The list returned gains each child
    tests/test_train.py:635:    `_handoff()` starts."""
    tests/test_train.py:687:                result["code"] = sdlc.closing._handoff(
    tests/test_train.py:716:    """451 R5: `_handoff()` lets its hold go on the first line that is exactly `RELEASE_LINE` and

### Call 12

Command:
    sed -n 370,450p tests/test_train.py; sed -n 10895,10915p scripts/sdlc.py; sed -n 3900,3935p scripts/closing.py; grep -n "class _ReleasePr" -A30 scripts/closing.py | head -40
Exit: 0
Stages: 0 0
Output:
    3786-        self.entry: dict | None = sdlc.release_proposal(main)
    3787-        self.answer: dict | None = None  # the tracker's reading of the pull request
    3788-        self.stands: str | None = None  # `run_records.release_state()`'s
    3789-        self.tip: str | None = None  # the base branch's commit on the remote
    3790-        self.remote_branch: str | None = None  # the release's branch on the remote
    3791-        self.plan = None  # `sdlc._Release`, what this run would make
    3792-        self.key = ""  # what a yes to this run covers, `_release_covers()`'s
    3793-        self.late: list[dict] = []  # what landed after the proposal and before its merge
    3794-        self.due: list[dict] = []  # the merged release's units whose tag isn't made
    3795-        self.leftover: dict | None = None  # the branch a closed one left, `_release_leftover()`'s
    3796-        self.report: dict = {
    3797-            "version": None, "next": None, "tag": None, "files": [], "changes": [], "notes": "",
    3798-            "refusals": [], "done": [], "skipped": [], "undo": None, "land": "pr",
    3799-        }  # fmt: skip
    3800-
    3801-    @property
    3802-    def fresh(self) -> bool:
    3803-        """Whether no release in flight counts for this run: none was proposed, or its pull request
    3804-        was closed unmerged. A first run that stopped before opening one still counts."""
    3805-        begins = sdlc.run_records.RELEASE_LIFECYCLE["begins"]

### Call 13

Command:
    grep -n "def _local_ahead\|def _release_foreign\|def _no_rebase_merge" -A12 scripts/closing.py | head -60
Exit: 0
Stages: 0 0
Output:
    2445-            "the repo doesn't allow rebase merging, the one way that lands what is proposed as it "
    2446-            'was committed: turn on "Allow rebase merging" in its settings on GitHub'
    2447-        )
    2448-    return None
    2449-
    2450-
    --
    3958:def _release_foreign(r: _ReleasePr) -> list[str]:
    3959-    """The refusal for a commit on `sdlc-release` that release didn't push, listed; it also sets
    3960-    `r.remote_branch`, the one commit the push's lease names. With no release in flight, the commit
    3961-    its ref names is release's own too: a closed one's, left there by the local release after it."""
    3962-    entry, branch = r.entry or {}, sdlc.RELEASE_BRANCH
    3963-    r.remote_branch, why = _remote_tip(r, branch)
    3964-    if why:
    3965-        return [why]
    3966-    sha, pushed = r.remote_branch, entry.get("pushed")
    3967-    if not entry:
    3968-        pushed = sdlc._git(r.main, "rev-parse", "--verify", "-q", sdlc.PROPOSED_REF + branch)
    3969-    if sha in (None, entry.get("commit"), pushed):
    3970-        return []

### Call 14

Command:
    cd /tmp && rm -rf g && mkdir g && cd g && git init -q && git ls-files --error-unmatch "$(printf 'caf\351.lock')" 2>&1 | od -c | head -3
Exit: 0
Output:
    0000000    e   r   r   o   r   :       p   a   t   h   s   p   e   c
    0000020    '   c   a   f 351   .   l   o   c   k   '       d   i   d
    0000040    n   o   t       m   a   t   c   h       a   n   y       f   i
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/617-release-paths-stay-literal

### Call 15

Command:
    grep -rn "_git_paths\|_json_text" tests/*.py | head; sed -n 1,40p tests/test_release.py | head -32; grep -n "^def _close\|^def _ship" -A3 tests/test_release.py
Exit: 0
Output:
    def _load():
        spec = importlib.util.spec_from_file_location("sdlc_release", ROOT / "scripts" / "sdlc.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load()

    PKG = '{\n  "name": "demo",\n  "version": "{v}",\n  "private": <redacted>
    PYPROJECT = '[project]\nname = "demo"\nversion = "{v}"\n\n[tool.ruff]\ntarget-version = "py311"\n'
    75:def _ship(root: Path, name: str, impact: str | None = "patch", title: str = "") -> None:
    76-    """The change's own commit: its folder, shipped, and the code it carries."""
    77-    nid, slug = name.split("-", 1)
    78-    folder = root / ".sdlc" / "work" / name
    --
    88:def _close(root: Path, name: str, impact: str | None = "patch", title: str = "") -> None:
    89-    """What close leaves: the change's commit, then `Close NNN-slug` removing its folder."""
    90-    _ship(root, name, impact, title)
    91-    _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")

### Call 16

Command:
    grep -n "^import json" tests/test_train.py; uv run --group dev pytest -q -p no:randomly tests/test_release.py -k "isn_t_utf_8_is_never_unready or error_names_a_path or as_a_glob" tests/test_release_pull_request.py::test_a_file_named_as_a_glob_is_proposed_alone tests/test_train.py::test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed 2>&1 | grep -E "^(FAILED|ERROR|E  )|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       assert '{\n  "name":...e": true\n}\n' == '{}\n'
    E
    E         - {}
    E         ?  -
    E         + {
    E         +   "name": "demo",
    E         +   "version": "0.4.2",
    E         +   "private": <redacted>
    E         + }
    E       AssertionError: ['*', 'pkg.json', 'secret.env']
    E       assert ['*', 'pkg.js... 'secret.env'] == ['*', 'pkg.json']
    E
    E         Left contains one more item: 'secret.env'
    E         Use -v to get more diff
    FAILED tests/test_release.py::test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8
    FAILED tests/test_release.py::test_a_committed_name_that_isn_t_utf_8_is_never_unready
    FAILED tests/test_release.py::test_a_file_named_as_a_glob_is_released_alone
    FAILED tests/test_release.py::test_putting_back_a_file_named_as_a_glob_leaves_the_rest
    FAILED tests/test_release_pull_request.py::test_a_file_named_as_a_glob_is_proposed_alone
    5 failed, 114 deselected in 3.10s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
            passed = {LOCK_HELD_ENV: lock} if depth else {}
                passed[LOCK_RELEASE_ENV] = token
                env={**sdlc.host_env(), HANDOFF_ENV: ran, **passed},
    E           UnicodeEncodeError: 'utf-8' codec can't encode character '\udce9' in position 55: surrogates not allowed
    FAILED tests/test_train.py::test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed
    1 failed in 0.45s

### Call 18

Command:
    python3 - <<'EOF'
    import re,pathlib
    p=pathlib.Path("scripts/sdlc.py"); s=p.read_text()
    reps=[
    ('            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True,\n            env=git_env(),\n        )  # fmt: skip\n        answer = out.stdout.strip()',
     '            ["git", "-C", str(root), *args], capture_output=True, check=True, env=git_env()\n        )\n        answer = out.stdout.decode("utf-8").strip()'),
    ('    _git_err(home, "reset", "-q", "HEAD", "--", *paths)\n    if known := _git_paths(home, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *paths):\n        _git_err(home, "checkout", "-q", "--", *known)',
     '    _git_err(home, "--literal-pathspecs", "reset", "-q", "HEAD", "--", *paths)\n    listed = ("--literal-pathspecs", "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *paths)\n    if known := _git_paths(home, *listed):\n        _git_err(home, "--literal-pathspecs", "checkout", "-q", "--", *known)'),
    ('        err = _git_err(home, "add", "--", *report["files"]) or _git_err(',
     '        err = _git_err(home, "--literal-pathspecs", "add", "--", *report["files"]) or _git_err('),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("scripts/sdlc.py"); s=p.read_text()
    a='            ["git", "-C", str(root), *args], capture_output=True, check=True, env=git_env()\n        )\n        answer = out.stdout.decode("utf-8").strip()'
    b='            ["git", "-C", str(root), *args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,\n            encoding="utf-8", check=True, env=git_env(),\n        )  # fmt: skip\n        answer = out.stdout.strip()'
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    """stdout of a git command run in `root`, or None if git is absent or the command fails. While'''
    b='''    """stdout of a git command run in `root`, or None if git is absent or the command fails, its
        error never read, so one naming a path that isn't UTF-8 can't raise (617). While'''
    assert s.count(a)==1; s=s.replace(a,b)
    p.write_text(s)
    EOF
    sed -n 1238,1262p scripts/sdlc.py
Exit: 0
Output:
        as one, and any `write` empties the memo before it runs; with none open, git runs every
        time, and on any thread but the main one nothing is served from it or kept in it."""
        memo = _GIT_MEMO if _main_thread() else None
        cls = _git_class(args) if _GIT_MEMO is not None else "pass"
        key = (str(root), args)
        if cls == "keep" and memo is not None and key in memo:
            return memo[key]
        if cls == "write" and _GIT_MEMO is not None:
            _GIT_MEMO.clear()
        try:
            out = subprocess.run(
                ["git", "-C", str(root), *args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                encoding="utf-8", check=True, env=git_env(),
            )  # fmt: skip
            answer = out.stdout.strip()
        except (subprocess.CalledProcessError, FileNotFoundError):
            answer = None
        if cls == "keep" and memo is not None:
            memo[key] = answer
        return answer

### Call 20

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("scripts/closing.py"); s=p.read_text()
    reps=[
    ('        print(json.dumps(out, indent=2, ensure_ascii=False))\n        return code','        print(sdlc._json_text(out))\n        return code'),
    ('    print(json.dumps(report, indent=2, ensure_ascii=False))\n    return 1\n\n\nCLEANUP_TIMEOUT','    print(sdlc._json_text(report))\n    return 1\n\n\nCLEANUP_TIMEOUT'),
    ('''        held = sdlc._git(r.main, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *files)
            known = set((held or "").split("\\0"))''',
    '''        listed = ("--literal-pathspecs", "ls-tree", "-r", "--name-only", "-z", "HEAD", "--")
            known = set(sdlc._git_paths(r.main, *listed, *files) or [])'''),
    ('["add", "-f", "--", *report["files"]], ["write-tree"]):\n            made = _git_bytes(r.main, *args, env=env)',
     '["add", "-f", "--", *report["files"]], ["write-tree"]):\n            made = _git_bytes(r.main, "--literal-pathspecs", *args, env=env)'),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    p.write_text(s)
    EOF
    sed -n 4083,4095p scripts/closing.py
Exit: 0
Output:
        if sdlc._git(r.main, "rev-parse", "HEAD") != r.tip:
            return "", (f"{r.trunk} moved while the release's commands ran, so its files were put "
                        "back: release again")  # fmt: skip
        with tempfile.TemporaryDirectory(prefix="sdlc-release-") as tmp:
            env = {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
            # Forced: a file `after_bump` staged goes in as a local release takes it, ignored or not.
            for args in (["read-tree", r.tip], ["add", "-f", "--", *report["files"]], ["write-tree"]):
                made = _git_bytes(r.main, "--literal-pathspecs", *args, env=env)
                if made.returncode:
                    break
        if not made.returncode:
            tree = made.stdout.decode("utf-8").strip()
            said = ("-m", r.plan.subject, "-m", report["notes"])

### Call 21

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_release.py tests/test_release_pull_request.py tests/test_train.py 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    Command did not complete within its 420s timeout and was moved to the background (ID: bzrz3npuj). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-617-release-paths-stay-literal/d

### Call 22

Command:
    git grep -n "_git()\`.*strict\|strict.*\`_git()\`" -- docs README.md scripts plugins | head; echo $SDLC_CPUS
Exit: 0
Output:
    1

### Call 23

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-617-release-paths-stay-literal/ddc9bccf-1c81-4ab6-babc-acd16228f4f9/tasks/bzrz3npuj.output; for i in $(seq 90); do grep -qE "passed|failed|error" $f && break; sleep 5; done; tail -5 $f
Exit: 0
Output:
    ........................................................................ [ 96%]
    .....................                                                    [100%]
    663 passed, 6 skipped in 839.18s (0:13:59)

    [exited with code 0]

### Call 24

Command:
    grep -n '"--literal-pathspecs", "add", "--"\|"--literal-pathspecs", \*args, env=env\|print(sdlc._json_text(out))' scripts/sdlc.py scripts/closing.py
Exit: 0
Output:
    scripts/sdlc.py:11074:        err = _git_err(home, "--literal-pathspecs", "add", "--", *report["files"]) or _git_err(
    scripts/closing.py:1125:        print(sdlc._json_text(out))
    scripts/closing.py:4090:            made = _git_bytes(r.main, "--literal-pathspecs", *args, env=env)
    scripts/closing.py:4809:            made = _git_bytes(r.main, "--literal-pathspecs", *args, env=env)

### Call 25

Command:
    uv run --group dev pytest -q tests/test_release.py::test_a_file_named_as_a_glob_is_released_alone tests/test_release_pull_request.py::test_a_file_named_as_a_glob_is_proposed_alone tests/test_train.py::test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed 2>&1 | grep -E "^(FAILED|E   +[A-Z])|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: ['*', 'notes.txt', 'pkg.json', 'pyproject.toml']
    E         At index 1 diff: 'notes.txt' != 'pkg.json'
    E         Left contains one more item: 'pyproject.toml'
    E         Use -v to get more diff
    E       AssertionError: ['*', 'pkg.json', 'secret.env']
    E         Left contains one more item: 'secret.env'
    E         Use -v to get more diff
            passed = {LOCK_HELD_ENV: lock} if depth else {}
                passed[LOCK_RELEASE_ENV] = token
                env={**sdlc.host_env(), HANDOFF_ENV: ran, **passed},
    E           UnicodeEncodeError: 'utf-8' codec can't encode character '\udce9' in position 55: surrogates not allowed
    FAILED tests/test_release.py::test_a_file_named_as_a_glob_is_released_alone
    FAILED tests/test_release_pull_request.py::test_a_file_named_as_a_glob_is_proposed_alone
    FAILED tests/test_train.py::test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed
    3 failed in 6.96s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_release.py::test_putting_back_a_file_named_as_a_glob_leaves_the_rest tests/test_release.py::test_a_committed_name_that_isn_t_utf_8_is_never_unready tests/test_release.py::test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8 2>&1 | grep -E "^(FAILED|E   +[A-Z])|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert '' == 'pkg.json'
    E       UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 3: invalid continuation byte
    E       UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe9 in position 20: invalid continuation byte
    FAILED tests/test_release.py::test_putting_back_a_file_named_as_a_glob_leaves_the_rest
    FAILED tests/test_release.py::test_a_committed_name_that_isn_t_utf_8_is_never_unready
    FAILED tests/test_release.py::test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8
    3 failed in 1.14s

### Call 27

Command:
    git diff --stat && uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests && uv run --group dev pytest -q tests/test_release.py::test_putting_back_a_file_named_as_a_glob_leaves_the_rest tests/test_release.py::test_a_committed_name_that_isn_t_utf_8_is_never_unready tests/test_release.py::test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8 tests/test_release.py::test_a_file_named_as_a_glob_is_released_alone tests/test_release_pull_request.py::test_a_file_named_as_a_glob_is_proposed_alone tests/test_train.py::test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed tests/test_windows.py
Exit: 1
Output:
     scripts/closing.py                 | 10 +++---
     scripts/sdlc.py                    | 16 +++++----
     tests/test_release.py              | 73 ++++++++++++++++++++++++++++++++++++++
     tests/test_release_pull_request.py | 18 ++++++++++
     tests/test_train.py                | 23 ++++++++++++
     5 files changed, 128 insertions(+), 12 deletions(-)
    E501 Line too long (104 > 100)
        --> tests/test_release.py:1300:101
         |
    1300 | # ---------------------------------------------------------------- a name git would read as a glob (617)
         |                                                                                                     ^^^^
    1301 |
    1302 | GLOB_SH = "'*'"
         |

    Found 1 error.

### Call 28

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests && uv run --group dev pytest -q tests/test_release.py::test_putting_back_a_file_named_as_a_glob_leaves_the_rest tests/test_release.py::test_a_committed_name_that_isn_t_utf_8_is_never_unready tests/test_release.py::test_git_answers_none_when_its_error_names_a_path_that_isn_t_utf_8 tests/test_release.py::test_a_file_named_as_a_glob_is_released_alone tests/test_release_pull_request.py::test_a_file_named_as_a_glob_is_proposed_alone tests/test_train.py::test_the_handoff_prints_a_child_s_escaped_name_as_it_was_printed tests/test_windows.py
Exit: 0
Output:
    All checks passed!
    229 files already formatted
    ........................................................................ [ 18%]
    ........................................................................ [ 37%]
    ........................................................................ [ 56%]
    ........................................................................ [ 75%]
    ........................................................................ [ 93%]
    .......................                                                  [100%]
    383 passed in 13.34s

### Call 29

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 617 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/617-release-paths-stay-literal/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    617-release-paths-stay-literal: the remote gate warns: the gate mirror's Actions budget runs out in about 1.3 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $54 would carry it there

### Call 30

Command:
    ls -t .sdlc/work/617-release-paths-stay-literal/runs/ 2>/dev/null | head; git status --short
Exit: 0
Output:
    machine-use.jsonl
    owed.md
    builder.sessions
    session-start.jsonl
     M scripts/closing.py
     M scripts/sdlc.py
     M tests/test_release.py
     M tests/test_release_pull_request.py
     M tests/test_train.py
    ?? .sdlc/work/617-release-paths-stay-literal/

