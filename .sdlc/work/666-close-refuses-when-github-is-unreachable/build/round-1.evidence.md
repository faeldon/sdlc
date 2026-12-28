# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 754a0a24-556b-4acb-9e28-7f930dc6df22
Task: build

### Call 1

Command:
    ls .sdlc/work/666-close-refuses-when-github-is-unreachable/ && cat .sdlc/work/666-close-refuses-when-github-is-unreachable/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Having the train read and report `kept_because` per change**, stopping or saying so at the run's end, as the notes recommended. With this design, `github` never skips an archive, so nothing is left for the train to report. `none` skips
    - **Checking at `land-check`, before the landing question.** Reachability is per process: `PATH` can differ between the session that asks and the run that closes, as the inferred cause of the fourteen misses shows. Close's own refusal is th
    - **Finishing a past-merge rerun locally and leaving the archive owed.** The issue would be left open with no record, the bug this change fixes. Refusing keeps that rerun in a state a failed archive step already leaves today, and it finishe
    - **Rewording the tracker's `gh isn't installed`** to name `PATH`. That string is shared with `upstream`, `pull_review`, `pr_reading` and their tests. The close refusal names the PATH itself.
    - **The subtraction, folding `github` into `none`'s behaviour or dropping the "nowhere to mirror to" branch altogether.** `none` still needs it: no archive is the answer there. The subtraction taken is smaller: `github` leaves that special
    - **An `Sdlc-Archive: skipped: <reason>` trailer.** For `github` nothing is skipped any more. For `none`, the `Close` commit's own tree holds `.sdlc/config.toml` with `target = "none"`, so history already says why there is no `Closes #N`.

    ## Verification

    - `uv run --group dev pytest tests/test_archive.py -q -k "unreachable or target_none or host_command"`: passes, R1 to R4. Run before the fix, R1's test fails because the close exits 0 and lands.
    - `uv run --group dev pytest tests/test_pull_request.py tests/test_land.py -q -k unreachable`: passes, R5 and R6.
    - `uv run --group dev pytest tests/test_sdlc.py tests/test_adoption.py -q -k close`: passes unedited, the rest of R4.
    - The change's `checks.md` section `## Close's docs say an unreachable GitHub refuses` exits 0, R7.
    - `./check.sh`: green. A test elsewhere that closed with target `github` and no `gh` or github.com remote, expecting a landing, would fail here. If one does, fix it by giving it the fake `gh` and a github.com remote, never by loosening the
    - The person's, optional and not a requirement: in a scratch host with `archive.target = "github"`, run `/sdlc:close` from a shell whose `PATH` lacks `gh`. It should stop at Step 1 with the archive refusal, and a rerun with `gh` back should

    ?? .sdlc/work/666-close-refuses-when-github-is-unreachable/
    dc5f2e63 File 2026-12-28-37
    a176cdc0 Close 660-reports-reads-and-fixed-nits
    e89fda67 A builder's report survives, a read never waits, and a fixed nit isn't filed

### Call 2

Command:
    grep -n "unavailable\|kept_because\|def _close_target\|def _tracker_refusals\|nowhere to mirror" scripts/closing.py | head -60; ls .sdlc/work/666-close-refuses-when-github-is-unreachable/build .sdlc/work/666-close-refuses-when-github-is-unreachable/runs
Exit: 0
Output:
    3462:    unread = None if c.unavailable else _read_proposal(c)  # said below, with the rest
    3465:    if c.unavailable or said == "unknown":
    3466:        why = c.unavailable or "GitHub couldn't be read"
    3514:    if c.unavailable is None and sdlc.ids_mode(c.main, c.cfg) == "github":
    3519:        f"{c.unavailable or 'archive.target is ' + repr(c.cfg['archive']['target'])}. Nothing was "
    3878:    if why := sdlc.archive_unavailable(r.main, r.cfg):
    4662:    if why := sdlc.archive_unavailable(r.main, r.cfg):
    5565:    away = found.unavailable() if opens else None
    .sdlc/work/666-close-refuses-when-github-is-unreachable/build:
    base-shots.md

    .sdlc/work/666-close-refuses-when-github-is-unreachable/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 3

Command:
    grep -n "def _close_target" -A 50 scripts/closing.py
Exit: 0
Output:
    1447-            "no change named, and this checkout isn't on an NNN-slug branch: give its number"
    1448-        )
    1449-        return c
    1450-    if len(found) != 1:
    1451-        report["refusals"].append(
    1452-            f"{ident!r} matches {'no' if not found else len(found)} worktree(s)"
    1453-            + (f": {', '.join(b for _, b in found)}" if found else "")
    1454-        )
    1455-        return c
    1456-    c.tree, c.branch = found[0]
    1457-    c.folder = sdlc.work_dir(c.tree) / c.branch
    1458-    c.kind = sdlc._stage(c.folder)
    1459-    report.update(change=c.branch, worktree=str(c.tree), branch=c.branch, kind=c.kind)
    1460-    return c
    1461-
    1462-
    1463-def _close_refusals(c: _Close) -> bool:
    1464-    """Whether close refuses the change, each reason added to the report's refusals: not shipped
    1465-    or dropped with its reason, a worktree or main checkout not clean, a base branch close
    1466-    can't use, a branch that can't fast-forward or carries another change, or a register its

### Call 4

Command:
    sed -n 1268,1290p scripts/closing.py; echo ----; sed -n 2245,2275p scripts/closing.py; echo ----; sed -n 3450,3530p scripts/closing.py; echo ---; sed -n 3870,3885p scripts/closing.py; sed -n 4655,4668p scripts/closing.py
Exit: 0
Output:
        if why := sdlc.archive_unavailable(r.main, r.cfg):
            return [f"no pull request can be opened or read from here: {why}"]
        if sdlc._git(r.main, "remote", "get-url", r.remote) is None:
            return [f"no remote {r.remote!r} to push {sdlc.RELEASE_BRANCH} to: set release.remote"]
        return []


    def _read_release(r: _ReleasePr) -> str | None:
        here, and a remote."""
        target = r.cfg["archive"]["target"]
        found = sdlc.tracker(r.main, r.cfg)
        if not (hasattr(found, "propose") and hasattr(found, "proposal")):
            why = f"{r.called} is proposed already" if r.entry else '[git] land = "pr" is set'
            return [f"{why}, which needs a tracker that opens pull requests, and archive.target "
                    f"{target!r} doesn't: set that to github"]  # fmt: skip
        if why := sdlc.archive_unavailable(r.main, r.cfg):
            return [f"no pull request can be opened or read from here: {why}"]
        if sdlc._git(r.main, "remote", "get-url", r.remote) is None:
            return [f"no remote {r.remote!r} to push a branch to: set release.remote"]
        return []

### Call 5

Command:
    grep -n "def cmd_close\b\|def cmd_close(" -A 60 scripts/closing.py | head -90; grep -n "def _close_pr(" -A 30 scripts/closing.py
Exit: 0
Output:
    2191-    before they are written."""
    2192-    c.report["land"] = "pr"  # said on a refusal too, so the skill knows which way this is
    2193-    if c.report["refusals"]:
    2194-        return _emit(c.report, 1)
    2195-    if c.kind == "dropped":
    2196-        return _close_dropped(c)
    2197-    if not _checkout_refusals(c):
    2198-        c.report["refusals"] += _tracker_refusals(c)
    2199-    if c.report["refusals"] or (why := _read_proposal(c)):
    2200-        return _refuse(c, *([] if c.report["refusals"] else [why]))
    2201-    # What `--check` shows, read before the fetch. Only what a yes named is ever recorded as
    2202-    # approved or run (`_agreed()`), whatever the fetch, here or anyone's, brings.
    2203-    c.shown = _plans(c)
    2204-    if why := _read_base(c):
    2205-        return _refuse(c, why)
    2206-    entry = c.entry or {}
    2207-    commit = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}")
    2208-    said = (c.answer or {}).get("state")
    2209-    if said not in ("merged", "closed"):
    2210-        _read_fixups(c)

### Call 6

Command:
    sed -n 1374,1415p scripts/closing.py; grep -n "def _close_here(" -A 25 scripts/closing.py
Exit: 0
Output:
    1394-    steps = _close_steps(c)
    1395-    if c.check_only:
    1396-        names = [name for name, _ in steps] + (["push"] if c.plan["on"] else [])
    1397-        names += ["deploy"] if c.deploy else []
    1398-        names += ["cleanup"] if c.wipe and c.wipe["runs"] else []
    1399-        c.report["skipped"] = [f"{name} (--check)" for name in names]
    1400-        return _emit(c.report, 0)
    1401-    # Every way out lets the deploy's lock go, a stop at `remove worktree` and a raise included
    1402-    # (488 R5): a crashed close then reads as one, never as a deploy still running.
    1403-    try:
    1404-        return _run_close_steps(c, steps)
    1405-    finally:
    1406-        _let_deploy_go(c)
    1407-
    1408-
    1409-def _emit(report: dict, code: int) -> int:
    1410-    """Print close's report, its keys in the order the steps wrote them, and return `code`. A name
    1411-    that isn't UTF-8, which a release reads (593), prints as JSON's escape."""
    1412-    print(sdlc._json_text(report))
    1413-    return code

### Call 7

Command:
    sed -n 1463,1530p scripts/closing.py
Exit: 0
Output:
            if sdlc.register_of(main) is sdlc.register_github:
                # Close's question names these as GitHub writes, not part of its commit (558 R11).
                report["register"]["on"] = "issues"
            report["refusals"] += [f"register: {r}" for r in planned["refusals"]]
        return bool(report["refusals"])


    def _checkout_refusals(c: _Close) -> bool:
        """The refusals every close shares, whichever way the change lands: not shipped or dropped
        with its reason, a worktree or main checkout not clean, or not on the base branch. True when
        the base branch can't be used at all, so nothing else can be checked. Sets `c.trunk`."""
        main, tree, branch, folder, kind = c.main, c.tree, c.branch, c.folder, c.kind
        report = c.report
        if kind not in sdlc.run_records.STAGE_LIFECYCLE["closes"]:
            report["refusals"].append(
                f"{branch} isn't shipped: {folder}/intent.md with stage: shipped is missing. Run "
                "/sdlc:ship first, or /sdlc:drop to drop it."
            )
        elif kind == "dropped" and not sdlc.dropped_reason((folder / "intent.md").read_text("utf-8")):
            report["refusals"].append(

### Call 8

Command:
    grep -rn "kept_because\|isn't installed\|no remote on github" tests/ | head -40; wc -l tests/test_archive.py; grep -n "^def \|^@pytest\|^def _\|^[A-Z_]* = " tests/test_archive.py | head -80
Exit: 0
Stages: 0 0
Output:
    598:@pytest.mark.parametrize(
    607:def test_main_hands_off_before_parsing_so_the_change_s_flags_reach_it(
    623:def test_ship_s_question_from_the_change_s_own_code_is_alone_on_stdout(tmp_path, capsys) -> None:
    631:def test_main_never_hands_off_a_command_that_only_reads(own_tree, monkeypatch) -> None:
    643:@pytest.mark.parametrize(
    678:def test_landing_reach_sorts_paths_into_what_each_needs(paths, reaches) -> None:
    682:def test_the_plugins_own_close_reports_what_reaches_its_sessions(
    693:def test_a_close_that_cant_read_the_changes_paths_says_so(
    709:def test_a_change_that_reaches_nothing_reports_no_reaches(
    722:def _transcript(home: Path, root: Path, branch: str, entries: list[dict]) -> None:
    730:SESSION = [
    739:def test_close_records_what_the_change_cost_as_trailers(tmp_path, gh, capsys, monkeypatch):
    757:def test_a_reader_that_fails_never_stops_the_close(tmp_path, gh, capsys, monkeypatch) -> None:
    776:FACTORY_FILES = {
    786:def _factory_shipped(root: Path, files: dict[str, str] = FACTORY_FILES) -> str:
    805:def test_close_records_rework_and_the_happy_path_from_the_factorys_files(
    826:def test_measuring_reads_each_transcript_once(tmp_path, gh, monkeypatch) -> None:
    863:def test_what_the_verifier_dropped_is_counted_on_each_reviewer(tmp_path, gh, capsys) -> None:
    879:def test_the_diffs_size_is_the_same_after_the_merge(tmp_path, gh) -> None:
    889:def test_rework_that_fails_drops_only_its_own_lines(tmp_path, gh, capsys, monkeypatch) -> None:

### Call 9

Command:
    sed -n 1,135p tests/test_archive.py; sed -n 1360,1445p tests/test_archive.py; grep -n "is_never_refused_on_its_artifacts" -A 30 tests/test_archive.py; grep -n "def gh\b\|def gh(" -A 30 tests/conftest.py
Exit: 0
Output:
    883-    monkeypatch.delenv("FAKE_GH_START", raising=False)
    884-    monkeypatch.delenv("FAKE_GH_DEFAULT", raising=False)
    885-    monkeypatch.delenv("FAKE_GH_NOAUTH", raising=False)
    886-    monkeypatch.delenv("FAKE_GH_SLEEP", raising=False)
    887-    monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)
    888-    monkeypatch.delenv("FAKE_GH_HOLD_PR", raising=False)
    889-    monkeypatch.delenv("FAKE_GH_REMOTE", raising=False)
    890-    monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
    891-    monkeypatch.delenv("FAKE_GH_LAG", raising=False)
    892-    monkeypatch.delenv("FAKE_GH_ASSOC", raising=False)
    893-    monkeypatch.delenv("FAKE_GH_PAGE", raising=False)
    894-    return lambda: (
    895-        json.loads(state.read_text(encoding="utf-8"))
    896-        if state.exists()
    897-        else {"issues": [], "calls": []}
    898-    )
    899-
    900-
    901-# Claude Code, as a fake `claude` on PATH that replies as each test sets, so the factory's tests
    902-# (tests/test_factory_*.py) run an agent's session without a model: the `claude` fixture.

### Call 10

Command:
    grep -n "_missing\b\|def _missing" -A 8 tests/test_pr_reading.py | head -30; grep -n "nogh" -B2 -A10 tests/test_pull_review.py | head -40; grep -n "def unavailable" -A 15 scripts/trackers/github.py
Exit: 0
Output:
    297-    elif how == "unfetched":
    298-        _git(host.bare, "update-ref", "-d", f"refs/pull/{NUMBER}/head")
    299-    elif how == "unrelated":
    300-        _git(host.theirs, "checkout", "-q", "--orphan", "alone")
    252:    def unavailable(self) -> str | None:
    253-        """Why this tracker can't run here, or None. Reads no network: whether `gh` is installed
    254-        and a remote points at GitHub, by its URL or by the SSH alias in it."""
    255-        if not shutil.which("gh"):
    256-            return "gh isn't installed"
    257-        remotes = self._remotes()
    258-        if any("github.com" in part for remote in remotes for part in remote):
    259-            return None
    260-        if any(self._alias_path(url) for _, url, _ in remotes):
    261-            return None
    262-        return "no remote on github.com"
    263-
    264-    def _remotes(self) -> list[tuple[str, str, str]]:
    265-        """Each line of `git remote -v`: the remote's name, its URL as git rewrites it
    266-        (`insteadOf`), and `fetch` or `push`."""
    267-        out = subprocess.run(

### Call 11

Command:
    sed -n 1,40p tests/test_pull_request.py; grep -n "^def \|^@pytest.fixture\|^class " tests/test_pull_request.py | head -60
Exit: 0
Stages: 0 0
Output:
    589:def _yes(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    596:def _refs(repo: Path) -> str:
    600:def _record(root: Path) -> dict:
    605:def _line(repo: Path, ref: str) -> list[str]:
    609:def test_the_first_run_proposes_the_change(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    634:def test_its_close_commit_says_what_a_local_one_does(
    665:def test_the_pull_request_says_what_check_showed(
    693:def _filed(fake, *numbers: int) -> None:
    701:def _says(tree: Path, branch: str, file: str, text: str) -> None:
    710:def _states(fake) -> dict[int, str]:
    722:def test_the_prose_closes_nothing(tmp_path, fake, remote, capsys, monkeypatch, file, text) -> None:
    737:def test_what_the_change_closes_still_closes(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    751:def test_a_body_over_github_s_limit_is_cut() -> None:
    761:def _refused(root, capsys, monkeypatch, fake, *said: str) -> dict:
    774:def test_a_tracker_with_no_pull_requests_is_named(tmp_path, fake, capsys, monkeypatch) -> None:
    782:def test_numbers_from_elsewhere_are_refused(tmp_path, fake, capsys, monkeypatch) -> None:
    795:def test_no_remote_is_refused(tmp_path, fake, capsys, monkeypatch) -> None:
    802:def test_a_repo_without_rebase_merge_is_refused(
    814:def test_commits_only_the_local_base_has_are_refused(
    826:def test_another_change_s_open_deploy_is_refused(

### Call 12

Command:
    sed -n 44,75p tests/test_pull_request.py; sed -n 192,215p tests/test_pull_request.py; sed -n 550,635p tests/test_pull_request.py; sed -n 761,800p tests/test_pull_request.py
Exit: 0
Output:
    def test_numbers_from_elsewhere_are_refused(tmp_path, fake, capsys, monkeypatch) -> None:
        """R10: a tracker that doesn't number changes, and a change numbered before GitHub did, whose
        `Closes #1` would close somebody else's issue."""
        root = _repo(tmp_path)
        _shipped(root)
        with monkeypatch.context() as m:
            m.setattr(sdlc._tracker_module("github").Tracker, "numbers", False)
            _refused(root, capsys, monkeypatch, fake, "numbered by GitHub")
        (issue,) = fake()["issues"]
        fake.set(issues=[{**issue, "body": "Somebody else's.", "labels": []}])
        _refused(root, capsys, monkeypatch, fake, "wasn't numbered from a GitHub issue")


    def test_no_remote_is_refused(tmp_path, fake, capsys, monkeypatch) -> None:
        """R10: `release.remote` names no remote here."""
        root = _repo(tmp_path, PR + '[release]\nremote = "upstream"\n')
        _shipped(root)
        _refused(root, capsys, monkeypatch, fake, "no remote 'upstream'")

### Call 13

Command:
    grep -rn "can be opened from here\|def _dropped\b\|def _dropped(" tests/ | head; grep -n "def _dropped(" -A 15 tests/test_archive.py; grep -n "def _shipped_by_hand" -A 15 tests/test_archive.py
Exit: 0
Output:
    1058-    if fixes:
    1059-        text = text.replace("depends_on:", f"fixes: {fixes}\ndepends_on:", 1)
    1060-    intent.write_text(text + "\n## Dropped\n\nThe drafts it reopens are gone.\n\nMore.\n")
    1061-    for name, text in (extra or {}).items():
    1151:def _shipped_by_hand(root: Path, text_edit=lambda t: t) -> Path:
    1152-    """A change stamped `stage: shipped` and committed in its worktree without `sdlc.py ship`, its
    1153-    intent passed through `text_edit` first: what a model writing the steps by hand leaves."""
    1154-    folder = _open(root, "thing")
    1155-    intent = folder / "intent.md"
    1156-    text = intent.read_text().replace("impact:\n", "impact: none\n", 1)
    1157-    intent.write_text(text_edit(text.replace("stage: plan", "stage: shipped")))
    1158-    tree = sdlc.checkout_of(folder)
    1159-    _git(tree, "add", "-A")
    1160-    _git(tree, "commit", "-q", "-m", "ship by hand")
    1161-    return folder
    1162-
    1163-
    1164-def test_close_refuses_an_incomplete_change_before_merging(tmp_path, gh, capsys) -> None:
    1165-    root = _repo(tmp_path)
    1166-    folder = _shipped_by_hand(root, lambda t: t.replace("origin: self\n", ""))

### Call 14

Command:
    sed -n 234,318p tests/test_archive.py; sed -n 1060,1075p tests/test_archive.py
Exit: 0
Output:
    # ---------------------------------------------------------------- which code runs the close


        intent.write_text(text + "\n## Dropped\n\nThe drafts it reopens are gone.\n\nMore.\n")
        for name, text in (extra or {}).items():
            (folder / name).write_text(text, encoding="utf-8")
        assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
        return folder.name


    def test_a_dropped_change_records_no_fixes(tmp_path, gh, capsys) -> None:
        """Nit 2026-10-25-22: a bug a dropped change meant to fix isn't fixed, so its `Drop` commit
        names none; retro would count it fixed. A shipped one's `Close` does (test_adoption)."""
        root = _repo(tmp_path)
        name = _dropped(root, fixes="[2026-10-01-1]")
        code, out = _close(root, capsys, "001")
        assert code == 0, out
        assert out["kind"] == "dropped"
        intent = _git(root, "show", f"main^2:.sdlc/work/{name}/intent.md")

### Call 15

Command:
    grep -n "^BASE_REF\|^DROP_PREFIX" scripts/sdlc.py; grep -n "BASE_REF" tests/test_archive.py | head -5
Exit: 0
Stages: 1 0
Output:
    855:BASE_REFUSED = "refused: "
    10039:DROP_PREFIX = "Drop "
    10052:BASE_REF = "refs/sdlc/base/"

### Call 16

Command:
    python3 - <<'EOF'
    p='tests/test_archive.py'
    s=open(p).read()
    s=s.replace('''def _reachable(root: Path, monkeypatch) -> None:
        monkeypatch.undo()
        _git(root, "remote", "set-url", "origin", "https://github.com/o/r.git")


    ''','')
    s=s.replace('''    merged = _git(root, "rev-parse", "main")
        _unreachable(root, monkeypatch, "gh")
        code, out = _close(root, capsys, "001")
        assert code == 1 and out["done"] == [], out
        _archive_refusal(out, "gh")
        assert _git(root, "rev-parse", "main") == merged and _on_main(root, name)
        _reachable(root, monkeypatch)
        code''','''    merged = _git(root, "rev-parse", "main")
        with monkeypatch.context() as m:
            _unreachable(root, m, "gh")
            code, out = _close(root, capsys, "001")
        assert code == 1 and out["done"] == [], out
        _archive_refusal(out, "gh")
        assert _git(root, "rev-parse", "main") == merged and _on_main(root, name)
        code''')
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k "unreachable" -n 4 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
        ) -> None:
            """R2: a dropped change's close refuses the same way, and no `Drop` commit is made."""
            root = _repo(tmp_path)
            name = _dropped(root)
            main, tip = _git(root, "rev-parse", "main"), _git(root, "rev-parse", name)
            _unreachable(root, monkeypatch, "gh")
            code, out = _close(root, capsys, "001")
    >       assert code == 1 and "record" not in out["done"], out
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...c0/repo', 'archive': {'target': 'github', 'location': None, 'kept_because': "gh isn't installed
    E       assert (0 == 1)

    tests/test_archive.py:370: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[remote-True]
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[gh-True]
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[remote-False]
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[gh-False]
    FAILED tests/test_archive.py::test_a_rerun_past_its_merge_with_github_unreachable_refuses_then_lands_archived
    FAILED tests/test_archive.py::test_a_drop_with_github_unreachable_refuses_before_its_record
    6 failed in 2.73s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "unreachable" -n 4 2>&1 | grep -E "^E  " | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...po', 'archive': {'target': 'github', 'location': None, 'kept_because': 'no remote on github.com
    E       assert 0 == 1
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...h0/repo', 'archive': {'target': 'github', 'location': None, 'kept_because': "gh isn't installed
    E       assert 0 == 1
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...po', 'archive': {'target': 'github', 'location': None, 'kept_because': 'no remote on github.com
    E       assert 0 == 1
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...h0/repo', 'archive': {'target': 'github', 'location': None, 'kept_because': "gh isn't installed
    E       assert 0 == 1
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...i0/repo', 'archive': {'target': 'github', 'location': None, 'kept_because': "gh isn't installed
    E       assert (0 == 1)
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...c0/repo', 'archive': {'target': 'github', 'location': None, 'kept_because': "gh isn't installed
    E       assert (0 == 1)

### Call 18

Command:
    sed -n 795,830p tests/test_pull_request.py
Exit: 0
Output:
        _refused(root, capsys, monkeypatch, fake, "couldn't read how origin merges")


    def test_commits_only_the_local_base_has_are_refused(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R10: each is listed, with both ways on, and never a rebase."""
        root = _repo(tmp_path)
        _shipped(root)
        _git(root, "commit", "-q", "--allow-empty", "-m", "File 2026-12-01-1")
        out = _refused(root, capsys, monkeypatch, fake, "File 2026-12-01-1", "/sdlc:publish",
                       "git reset --keep origin/main")  # fmt: skip
        assert "rebase" not in " ".join(out["refusals"])


    def test_another_change_s_open_deploy_is_refused(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R10: a deploy still open holds every landing."""
        root = _repo(tmp_path)

### Call 19

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "unreachable" 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ({'check_only': True}, {'change': '001-thing', 'main_checkout': '/private/var/folders/77/7hp7dyv131s3j_278136t8cr0000g...ept_because': "gh isn't installed"}, 'refusals': ["no pull request can be opened from here:
    E           assert (1 == 1 and False)
    E            +  where False = all(<generator object _refused.<locals>.<genexpr> at 0x10b047b90>)
    1 failed, 538 deselected in 9.60s

### Call 20

Command:
    ls tests/ | grep -i land; grep -n "\"--close\"\|'--close'\|close=" tests/test_land.py | head -20; grep -n "def _close_here" -A 40 plugins/factory/scripts/landing.py | head -60
Exit: 0
Stages: 0 0
Output:
    3719-                                 "moves": state["moves"]})  # fmt: skip
    3720-    if closed is not None and (not code or closed.get("done")):
    3721-        _report_released(main, folder.name, closed)
    3722-    if code and not (closed or {}).get("done") and folder.is_dir():
    3723-        plain = (closed or {}).get("refusals") or [
    3724-            f"sdlc.py close failed: run /sdlc:close {ident} by hand to see why"
    3725-        ]
    3726-        factory._record_land(root, folder, "stop", plain)
    3727-        _amend_record(root, folder)
    3728-    return factory.emit(closed or {"refusals": [said.strip()[-500:]]}, code)
    3729-
    3730-
    3731-def _report_released(main: Path, name: str, closed: dict) -> None:
    3732-    """Each hold closing change `name` released (303 R8), put on close's report as `released`:
    3733-    reported, never started, here, and only by the close that landed it (555 R21)."""
    3734-    problems: list[str] = []
    3735-    try:
    3736-        closed["released"] = released_by(main, name, problems)
    3737-    except Exception as e:  # noqa: BLE001 - the change has landed: a report never fails it
    3738-        closed["released"] = []

### Call 21

Command:
    sed -n 1,80p tests/test_land.py; grep -n "close\b.*refus\|refused close\|def test_.*close" tests/test_land.py | head -30
Exit: 0
Stages: 0 0
Output:
    2103:    the folder's, so close amends it in and closes, never refusing it as a stray."""
    2417:def test_the_landing_pins_every_ship_and_preflight_and_never_close(
    2755:    train's stack and `land --close` each refuse, naming it, and amend nothing."""
    2968:def test_an_auto_landing_never_closes_over_a_resolution_no_review_passed(tmp_path, capsys) -> None:
    5562:def test_a_far_behind_conflict_is_reviewed_again_before_it_closes(
    5568:    --close` refuses it until then too."""
    5962:def test_a_move_racing_close_reads_as_moved(tmp_path, capsys, monkeypatch) -> None:
    5963:    """R4: the base moves after the train's check and before close's merge, so close refuses. The
    6011:def test_a_register_only_move_racing_close_closes_next(tmp_path, capsys, monkeypatch) -> None:
    6291:def test_an_agent_refused_on_its_closes_leaves_nothing_recorded(
    6562:    after; without `--record` it writes nothing. A refused close records its refusal."""
    6670:def test_the_entries_factory_holds_are_the_ones_close_files(tmp_path, capsys) -> None:
    6906:def test_a_close_reports_the_holds_it_released(tmp_path, capsys) -> None:
    7994:def test_land_close_reports_released_whatever_the_supervisor_ledger(
    8072:def test_a_close_value_escapes_hidden_characters() -> None:
    8089:def test_a_close_key_shows_its_control_characters_escaped() -> None:
    8100:def test_a_change_that_sets_a_close_key_carries_a_signal(tmp_path, capsys) -> None:
    8181:def test_land_by_auto_refuses_a_change_that_sets_a_close_key(tmp_path) -> None:
    8243:def test_the_bases_cleanup_is_named_only_when_close_runs_it(tmp_path, capsys) -> None:
    8906:def test_a_filed_own_issue_is_an_issue_signal(tmp_path, closes) -> None:

### Call 22

Command:
    sed -n 6545,6620p tests/test_land.py
Exit: 0
Output:
        assert factory.run_records.read_land_step("STEP: review\n") is not None
        assert factory.run_records.read_land_step("landing, probably\n") is None


    @needs_uv
    def test_a_landing_stopped_by_a_tool_records_plain_words(tmp_path, capsys) -> None:
        """133 round 1: the record a person reads on the board says what failed and how to see why;
        the tool's own words stay in the landing's output, and (141) under the plain line in the
        record."""
        root = _repo(tmp_path)
        tree = _ready(root, "hooked", "hooked's one")
        _hook(root, "hook says no")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "hook says no" in out["refusals"][0], out
        stop = _land_step(_folder(tree))
        assert (stop["step"], stop["after"]) == ("stop", "ship"), stop
        assert stop["problems"][0] == (
            "its commit failed: the landing's output gives git's words; rerun it once fixed"
        )
        assert len(stop["problems"]) == 2 and "hook says no" in stop["problems"][1], stop

### Call 23

Command:
    sed -n 2085,2140p tests/test_land.py; grep -n "^def cmd_land(" -A 12 plugins/factory/scripts/landing.py; grep -n "^def _repo\|^def _ready\|^def _gated\|^def _folder\|^def _land_step" -A 22 tests/test_land.py | head -120
Exit: 0
Stages: 0 0
Output:
    6428-        factory.run_records.read_land_step(path.read_text(encoding="utf-8"))
    6429-        if path.is_file()
    6430-        else None
    6431-    )
    6432-
    6433-
    6434-def _committed_step(tree: Path, folder: Path, rev: str = "HEAD") -> dict | None:
    6435-    rel = (folder / factory.run_records.LAND_STEP).relative_to(tree).as_posix()
    6436-    return factory.run_records.read_land_step(_git(tree, "show", f"{rev}:{rel}"))
    6437-
    6438-
    6439-@pytest.mark.portable
    6440-def test_every_landing_stop_has_a_plain_line_over_its_raw_text(tmp_path, capsys) -> None:
    6441-    """2026-11-18-20: a stop a tool's words caused is recorded with a plain line first, saying what
    6442-    failed and what to do, the raw text under it, and the output keeps the raw words. Each of
    6443-    `_amend_record()`'s whys has one, naming the way on and none of git's words; a stop at the
    6444-    landing's close the same; the bound on the base branch's moves names `/sdlc:close`, since the
    6445-    change is committed by then (`/sdlc:ship` only as what brings it up to date first)."""
    6446-    folder = tmp_path / ".sdlc" / "work" / "012-draft-land"
    6447-    (folder / "runs").mkdir(parents=True)

### Call 24

Command:
    uv run --group dev pytest -q tests/test_land.py -k "unreachable" 2>&1 | grep -E "^E  |passed|failed|Error" | head -15
Exit: 0
Stages: 1 0 0
Output:
    E       ValueError: not enough values to unpack (expected 1, got 0)
    tests/test_land.py:2138: ValueError
    1 failed, 365 deselected in 2.87s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_land.py -k "unreachable" -l 2>&1 | grep -E "^out  |^code " | cut -c1-600
Exit: 0
Stages: 1 0 0
Output:
    code       = 0
    out        = {'change': '001-unarchived', 'main_checkout': '<tmp>/pytest-of-jafa...st', 'archive': {'target': 'github', 'location': None, 'kept_because': 'no remote on github.com'}, 'refusa

### Call 26

Command:
    uv run --group dev ruff check scripts/closing.py tests/test_archive.py tests/test_pull_request.py tests/test_land.py && uv run --group dev ruff format --check scripts/closing.py tests/test_archive.py tests/test_pull_request.py tests/test_land.py; uv run --group dev pytest -q -n 4 tests/test_archive.py tests/test_pull_request.py tests/test_land.py -k "unreachable or target_none or host_command or target_command" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    4 files already formatted
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 4.81s

### Call 27

Command:
    echo "cpus=$SDLC_CPUS"; files=$(grep -l 'target = \\\?"github\|target = "github"\|GITHUB' tests/*.py | tr '\n' ' '); echo $files; uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal $files 2>&1 | tail -15
Exit: 0
Output:
    cpus=1
    tests/issue_history.py tests/test_adoption.py tests/test_archive.py tests/test_base_ci.py tests/test_board.py tests/test_config_resolution.py tests/test_factory_seed.py tests/test_groom.py tests/test_intake.py tests/test_land_pr.py tests/te
    bringing up nodes...
    bringing up nodes...


    no tests ran in 38.93s

### Call 28

Command:
    uv run --group dev pytest -q -n 1 tests/test_archive.py tests/test_pull_request.py tests/test_land_pr.py tests/test_record_pull_request.py tests/test_push.py tests/test_adoption.py 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [  7%]
    ........................................................................ [ 14%]
    ........................................................................ [ 21%]
    ........................................................................ [ 29%]
    ........................................................................ [ 36%]
    ........................................................................ [ 43%]
    ........................................................................ [ 50%]
    ........................................................................ [ 58%]
    ................s....................................................... [ 65%]
    ........................................................................ [ 72%]
    ........................................................................ [ 79%]
    ........................................................................ [ 87%]
    ........................................................................ [ 94%]
    .......................................................                  [100%]
    990 passed, 1 skipped in 864.60s (0:14:24)

### Call 29

Command:
    uv run --group dev pytest -q -n 1 tests/test_archive.py tests/test_pull_request.py tests/test_land.py -k "unreachable" 2>&1 | grep -E "^(E   |FAILED|[0-9]+ (passed|failed))" | cut -c1-220
Exit: 0
Stages: 1 0 0
Output:
    E       assert 0 == 1
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...po', 'archive': {'target': 'github', 'location': None, 'kept_because': 'no
    E       assert 0 == 1
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...po', 'archive': {'target': 'github', 'location': None, 'kept_because': 'no
    E       assert 0 == 1
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...c0/repo', 'archive': {'target': 'github', 'location': None, 'kept_because':
    E       assert (0 == 1)
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...i0/repo', 'archive': {'target': 'github', 'location': None, 'kept_because':
    E       assert (0 == 1)
    E                   FileNotFoundError: [Errno 2] No such file or directory: 'gh'
    E       ValueError: not enough values to unpack (expected 1, got 0)
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[gh-False]
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[gh-True]
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[remote-False]
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[remote-True]
    FAILED tests/test_archive.py::test_a_drop_with_github_unreachable_refuses_before_its_record
    FAILED tests/test_archive.py::test_a_rerun_past_its_merge_with_github_unreachable_refuses_then_lands_archived
    FAILED tests/test_pull_request.py::test_a_pr_close_with_github_unreachable_refuses_with_the_archive_refusal
    FAILED tests/test_land.py::test_a_close_refused_for_an_unreachable_github_stops_the_landing
    8 failed in 7.59s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "unreachable" 2>&1 | grep -E "^(E   |[0-9]+ (passed|failed))" | cut -c1-260
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ({'check_only': True}, {'change': '001-thing', 'main_checkout': '/private/var/folders/77/7hp7dyv131s3j_278136t8cr0000g...arget': 'github', 'location': None}, 'refusals': ["no pull request can be opened from here:
    E           assert (1 == 1 and False)
    E            +  where False = all(<generator object _refused.<locals>.<genexpr> at 0x107c8f6b0>)
    1 failed, 538 deselected in 0.57s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_archive.py tests/test_sdlc.py -k "target_none_still_removes or test_close_lands_removes_the_folder_in_a_commit_and_tidies" 2>&1 | grep -E "^(E   |FAILED|[0-9]+ (passed|failed))" | cut -c1-200
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>..._removes0/repo', 'archive': {'target': 'none', 'locatio
    E       assert (1 == 0)
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...es_the_f0/repo', 'archive': {'target': 'none', 'locatio
    E       assert 1 == 0
    FAILED tests/test_archive.py::test_target_none_still_removes_the_folder - Ass...
    FAILED tests/test_sdlc.py::test_close_lands_removes_the_folder_in_a_commit_and_tidies
    2 failed, 566 deselected in 1.38s

### Call 32

Command:
    git diff scripts/closing.py; uv run --group dev pytest -q -n 1 tests/test_archive.py tests/test_pull_request.py tests/test_land.py tests/test_sdlc.py -k "unreachable or target_none or host_command or target_command or test_close_lands_removes_the_folder_in_a_commit_and_tidies" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    +    elif unavailable and cfg["archive"]["target"] == "github":
    +        report["refusals"].append(
    +            f"archive: {unavailable}. archive.target is github, so the change can't land without "
    +            "its issue archived and closed. Nothing was written: close again once gh is on this "
    +            "process's PATH and a remote names github.com, and it lands archived"
    +        )
         elif unavailable:
             report["refusals"].append(f"archive: {unavailable}")

    @@ -2258,8 +2265,6 @@ def _tracker_refusals(c: _Close) -> list[str]:
             return [f'[git] land = "pr" needs a tracker that opens pull requests, and '
                     f"archive.target {target!r} doesn't: set that to github, or land to local"
                     ]  # fmt: skip
    -    if c.unavailable:
    -        return [f"no pull request can be opened from here: {c.unavailable}"]
         if sdlc.ids_mode(c.main, c.cfg) != "github":
             return ['[git] land = "pr" needs changes numbered by GitHub\'s issues, which its pull '
                     f"request closes, and archive.target {target!r} doesn't number them"]  # fmt: skip
    ...............                                                          [100%]
    15 passed in 14.02s

### Call 33

Command:
    git grep -n "kept_because\|can't be reached\|GitHub can't\|nowhere to mirror\|Nowhere to mirror\|needs \`gh\` and a remote" -- ':!tests' ':!.sdlc/work' | cut -c1-300
Exit: 0
Stages: 0 0
Output:
    scripts/register_github.py:177:    GitHub can't answer, the copy kept with the failure beside it."""
    scripts/register_github.py:415:    when GitHub can't answer."""
    scripts/register_github.py:421:    retired and moved comments alike; raises `OSError` when GitHub can't answer."""
    scripts/register_github.py:637:        `(None, why)` when GitHub can't say, never opening a copy in its place. The labels go
    scripts/register_github.py:1200:    `verdict`, the `ref` it rests on and the `why` it gives. {} when GitHub can't answer, as the
    scripts/register_github.py:1239:    when GitHub can't answer, never an empty history. Asks GitHub every call, writes nothing."""
    scripts/register_github.py:1309:    Raises `OSError` naming why when GitHub can't answer."""
    scripts/retro.py:708:        return [], f"GitHub can't be reached from here: {away}"
    scripts/retro.py:773:    and only when called; [] when GitHub can't answer. None with no span on issues."""
    scripts/retro.py:6234:    # issues, from GitHub's marks, none while GitHub can't be read (590 R8).
    scripts/sdlc.py:3226:    fresh, on open and closed issues alike; it raises `OSError` when GitHub can't answer, and
    scripts/sdlc.py:3251:        print(f"⚠  no id is given while the register on GitHub can't be read: {e}", file=sys.stderr)
    scripts/sdlc.py:13750:        report["refusals"].append(f"the notes on GitHub can't be read: {e}")
    scripts/sdlc.py:13927:    Raises `OSError` when GitHub can't answer."""
    skills/close/SKILL.md:67:change will be mirrored: `archive.target`, and `archive.kept_because` when there is nowhere to
    skills/close/SKILL.md:68:mirror to here (`archive.target` is `none`, or GitHub can't be reached), which is a fine
    skills/close/SKILL.md:127:`<where>` is `its GitHub issue` or the host's command. When `archive.kept_because` is set, leave
    skills/drop/SKILL.md:52:mirrored) or `archive.kept_because` (why it won't be, which is fine). `config`'s `git.base` is
    skills/drop/SKILL.md:87:`<where>` is `its GitHub issue` or the host's command. When `archive.kept_because` is set, leave out `archive it to <where> and close it as not
    skills/intent/SKILL.md:322:opened one, or took the seed's. If it refuses because GitHub can't be reached, stop and say so: it never falls back to

### Call 34

Command:
    sed -n 60,100p skills/close/SKILL.md; echo ----; sed -n 2205,2250p docs/REFERENCE.md
Exit: 0
Output:
    refused. IDs are at least three digits.

    ## Trackers

    The change's own commit is the copy that counts; a tracker is where people read it, and it is
    optional. `archive.target` chooses one, loaded only then: with `none`, no tracker code runs and
    nothing needs `gh`. Only Tier 1 and 2 changes reach one: Tier 0 has no folder and no issue.

    - **`github`**: it needs `gh` and a remote on github.com. A remote whose host is an SSH alias from
      your `~/.ssh/config` (`git@github-work:o/r.git`) counts when `ssh -G` gives its `hostname` as
      `github.com` or `ssh.github.com`, GitHub's port-443 host; that reads your configuration and
      connects to nothing. The board links each change's issue by the same rule. One issue per change,
      labelled `sdlc`, `tier: N`, `stage: <stage>`
      and, once ship settles it, `impact: <impact>`, and assigned to whoever opened it. The body is
      rendered from `templates/issue.md`: a table of the frontmatter, the intent's Problem and Outcome,
      then each artifact in its own collapsed section. It is rewritten after the approvals of
      `/sdlc:intent`, `/sdlc:spec` and `/sdlc:ship`, so it shows the change as it is, its title the
      intent's heading without the number; edit the artifacts, never the issue, which the next sync
      overwrites. A change listed in the intent's
      `depends_on:` line shows as blocking it. `/sdlc:close` renders it a last time, labels it

### Call 35

Command:
    grep -n "^## \|^### \|Step 1\|refus" skills/close/SKILL.md | head -60
Exit: 0
Stages: 0 0
Output:
    3:description: Close a shipped change from the session you're in — bring the session back to the main checkout, fast-forward main to the change's branch, mirror its folder to the tracker (its GitHub issue by default), remove the folder from
    50:**Everything it runs refuses rather than forces.** `merge --ff-only` won't merge a `main` that has
    52:unmerged branch. A refusal is the answer, not an obstacle: say what it was and stop.
    54:## Step 0 — The plan (mechanical, no confirmation needed)
    66:The JSON names the change, its worktree and branch, the main checkout, every refusal, and where the
    92:`stopped` or `waiting` (handed to the person), close refuses, with that deploy's line: what
    103:## Step 1 — Show it
    107:`cleanup` will run when `cleanup.runs` is true (or `cleanup.because`), and every refusal. When
    113:`push.unpushed` null, say there's no tracking ref to list them from, and the push still goes. **If there are refusals, stop here** and say what each needs: `/sdlc:ship` first, commit
    117:## Step 2 — WAIT for explicit approval
    158:dismissed, empty, timed out or refused is a no. If the tool is unavailable or refused, ask the same
    163:## Step 3 — Land it
    179:     the remote refused is `push_failed`, never a failed close: the change has landed.
    183:   - Exit 1: a step refused. Report `done` and `skipped` exactly as printed. A failed mirror stops
    187:## Step 4 — Report and stop
    206:it ended, its exit (`deploy.exit`), or with none, `deploy.why` (it never ran: a refused push, a
    225:script didn't run is the human's command, which the repo may refuse from a session anyway.
    241:## Out of scope

### Call 36

Command:
    sed -n 103,116p skills/close/SKILL.md
Exit: 0
Output:
    ## Step 1 — Show it

    Show the human: the change, the worktree and branch that will go, the commit `main` will move to,
    where the change will be mirrored (or why it won't be), what `close_list` found, the command
    `cleanup` will run when `cleanup.runs` is true (or `cleanup.because`), and every refusal. When
    `deletes` lists any path, show every one, `ignored` first, saying the merge removes them from the
    main checkout's disk and history keeps them. When `push.on` is true, show what the push will send to `push.remote`:
    `push.unpushed.ahead`, one commit a line, the coming `Close` (or `Drop`) commit first, then the
    change's own, then anything else `main` holds that the remote doesn't (inbox commits, another
    change's close). It is all of it: git pushes the branch, not one change. With
    `push.unpushed` null, say there's no tracking ref to list them from, and the push still goes. **If there are refusals, stop here** and say what each needs: `/sdlc:ship` first, commit
    or remove the stray files, put the main checkout on `main` and commit what's in it, rebase the
    branch onto `main` and ship again, or fix `archive` in `.sdlc/config.toml`.

### Call 37

Command:
    python3 - <<'EOF'
    p='skills/close/SKILL.md'
    s=open(p).read()
    old='''change will be mirrored: `archive.target`, and `archive.kept_because` when there is nowhere to
    mirror to here (`archive.target` is `none`, or GitHub can't be reached), which is a fine
    answer: the folder still leaves `main`, and history keeps it.'''
    new='''change will be mirrored: `archive.target`, and `archive.kept_because` only where `archive.target`
    is `none`, which is a fine answer: the folder still leaves `main`, and history keeps it. With
    `github`, a GitHub close can't reach (no `gh`, or no remote on github.com) is a refusal, never a
    landing without its issue.'''
    assert old in s
    s=s.replace(old,new)
    old2='''branch onto `main` and ship again, or fix `archive` in `.sdlc/config.toml`.'''
    new2='''branch onto `main` and ship again, fix `archive` in `.sdlc/config.toml`, or, for an `archive:`
    refusal with `archive.target` `github`, put `gh` on the PATH of the process that runs close, or add
    a remote on github.com, and close again.'''
    assert old2 in s
    s=s.replace(old2,new2)
    open(p,'w',newline="\n").write(s)

    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''- **`github`**: it needs `gh` and a remote on github.com. A remote'''
    new='''- **`github`**: it needs `gh` and a remote on github.com. Without either, close refuses before
      it writes anything, rather than land the change with its issue left open; a rerun once both
      are there lands it archived. A remote'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    git diff skills/ docs/
Exit: 0
Output:
    -change will be mirrored: `archive.target`, and `archive.kept_because` when there is nowhere to
    -mirror to here (`archive.target` is `none`, or GitHub can't be reached), which is a fine
    -answer: the folder still leaves `main`, and history keeps it.
    +change will be mirrored: `archive.target`, and `archive.kept_because` only where `archive.target`
    +is `none`, which is a fine answer: the folder still leaves `main`, and history keeps it. With
    +`github`, a GitHub close can't reach (no `gh`, or no remote on github.com) is a refusal, never a
    +landing without its issue.

     **With `land` `pr` in the JSON, read `pull-request.md` now**, whatever `config` says: the script
     reads the base branch and the change's own record, and a change proposed before the key went back
    @@ -112,7 +113,9 @@ change's own, then anything else `main` holds that the remote doesn't (inbox com
     change's close). It is all of it: git pushes the branch, not one change. With
     `push.unpushed` null, say there's no tracking ref to list them from, and the push still goes. **If there are refusals, stop here** and say what each needs: `/sdlc:ship` first, commit
     or remove the stray files, put the main checkout on `main` and commit what's in it, rebase the
    -branch onto `main` and ship again, or fix `archive` in `.sdlc/config.toml`.
    +branch onto `main` and ship again, fix `archive` in `.sdlc/config.toml`, or, for an `archive:`
    +refusal with `archive.target` `github`, put `gh` on the PATH of the process that runs close, or add
    +a remote on github.com, and close again.

     ## Step 2 — WAIT for explicit approval

### Call 38

Command:
    grep -n "can be opened from here\|gh isn't\|unreachable\|kept_because" skills/close/*.md skills/drop/*.md plugins/factory/README.md plugins/factory/skills/*/*.md 2>/dev/null | head
Exit: 0
Stages: 0 0
Output:
    skills/close/SKILL.md:67:change will be mirrored: `archive.target`, and `archive.kept_because` only where `archive.target`
    skills/close/SKILL.md:130:`<where>` is `its GitHub issue` or the host's command. When `archive.kept_because` is set, leave
    skills/drop/SKILL.md:52:mirrored) or `archive.kept_because` (why it won't be, which is fine). `config`'s `git.base` is
    skills/drop/SKILL.md:87:`<where>` is `its GitHub issue` or the host's command. When `archive.kept_because` is set, leave out `archive it to <where> and close it as not

### Call 39

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Stages: 0 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 40

Command:
    uv run --quiet --script scripts/sdlc.py accept 666 2>&1 | tail -20
Exit: 0
Stages: 0 0
Output:
          "name": "Close's docs say an unreachable GitHub refuses",
          "command": "grep -cF \"GitHub can't be reached\" skills/close/SKILL.md | grep -qx 0\ngrep -qzE 'only[[:space:]]+where[[:space:]]+`archive.target`[[:space:]]+is[[:space:]]+`none`' skills/close/SKILL.md\ngrep -qzE 'put[[:space:]]+`gh`[[
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.2,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "dc5f2e6324fc975fb560330952801cea9f121980",
      "problems": [],
      "warnings": [
        "checks.md: ## Close's docs say an unreachable GitHub refuses: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file
      ]
    }

### Call 41

Command:
    uv run --quiet --script scripts/sdlc.py accept 666 2>&1 | grep -E '"passed"|warnings|problems' ; uv run --quiet --script scripts/sdlc.py accept 666 2>&1 | sed -n '/"warnings"/,$p'; git show HEAD:skills/close/SKILL.md | grep -czE "GitHub[[:space:]]+can't[[:space:]]+be[[:space:]]+reached"
Exit: 0
Stages: 0 0
Output:
          "passed": true,
      "passed": true,
      "problems": [],
      "warnings": []
      "warnings": []
    }
    1

### Call 42

Command:
    git grep -n "fix \`archive\`\|nowhere to mirror\|no pull request can be opened from here" -- ':!.sdlc/work'
Exit: 0
Output:
    guide/process.md:403:and delete the branch (`-d`, never `-D`). With nowhere to mirror to (`archive.target = "none"`),
    skills/close/SKILL.md:116:branch onto `main` and ship again, fix `archive` in `.sdlc/config.toml`, or, for an `archive:`
    tests/test_sdlc.py:1041:    """With nowhere to mirror to (no GitHub remote), the folder is still removed: the change's own

### Call 43

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 666 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 125.129 tests/test_release_pull_request.py
    remote-gate-time 7.335 tests/test_resolve.py
    remote-gate-time 16.147 tests/test_retro_hosts.py
    remote-gate-time 0.117 tests/test_run_records.py
    remote-gate-time 23.304 tests/test_sdlc.py
    remote-gate-time 2.656 tests/test_ship_marker.py
    remote-gate-time 5.158 tests/test_static_gate.py
    remote-gate-time 3.295 tests/test_status.py
    remote-gate-time 14.411 tests/test_surface.py
    remote-gate-time 4.081 tests/test_tune.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_pull_request.py::test_a_pr_close_with_github_unreachable_refuses_with_the_archive_refusal - FileNotFoundError: [Errno 2] No such file or directory: 'git'
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[gh-False] - FileNotFoundError: [Errno 2] No such file or directory: 'git'
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[gh-True] - FileNotFoundError: [Errno 2] No such file or directory: 'git'
    FAILED tests/test_archive.py::test_a_drop_with_github_unreachable_refuses_before_its_record - FileNotFoundError: [Errno 2] No such file or directory: 'git'
    FAILED tests/test_sdlc.py::test_the_source_guards_reach_closing_py - assert (not [] and not ['github.com'])
    FAILED tests/test_sdlc.py::test_core_never_calls_gh_itself[closing.py] - AssertionError: ['github.com'] belong in scripts/trackers/github.py
    Remote gate red (red at gate (2): pytest, gate (4): pytest, gate (1): pytest): run 52289220263
    666-close-refuses-when-github-is-unreachable: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $114 would carry it there

### Call 44

Command:
    grep -n "def test_core_never_calls_gh_itself" -B 15 -A 25 tests/test_sdlc.py | head -70
Exit: 0
Stages: 0 0
Output:
    1962-
    1963-
    1964-def _main_refs(source: str) -> list[str]:
    1965-    """Each string the code runs naming `main` as a ref, docstrings and `DEFAULT_TRUNK` aside."""
    1966-    import ast
    1967-
    1968-    tree = ast.parse(source)
    1969-    docstrings, allowed = set(), set()
    1970-    for node in ast.walk(tree):
    1971-        body = getattr(node, "body", None)
    1972-        first = body[0] if isinstance(body, list) and body else None
    1973-        if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
    1974-            docstrings.add(id(first.value))
    1975-        if isinstance(node, ast.Assign) and any(
    1976-            isinstance(t, ast.Name) and t.id == "DEFAULT_TRUNK" for t in node.targets
    1977-        ):
    1978-            allowed.add(id(node.value))
    1979-    ref = re.compile(r"^main$|refs/heads/main\b|\.\.main\b|^main[:^~]")
    1980-    return [
    1981-        f"line {node.lineno}: {node.value!r}"

### Call 45

Command:
    python3 - <<'EOF'
    p='tests/test_archive.py'
    s=open(p).read()
    old='''def _unreachable(root: Path, monkeypatch, how: str) -> None:
        """GitHub out of this process's reach, as the tracker reads it: no `gh` on PATH, the fake's
        or any other, or `origin` on a host that isn't github.com."""
        if how == "gh":
            dirs = os.environ["PATH"].split(os.pathsep)
            monkeypatch.setenv("PATH", os.pathsep.join(d for d in dirs if not Path(d, "gh").exists()))
        else:'''
    new='''def _no_gh(monkeypatch) -> None:
        """No `gh` found on PATH, the fake's or any other, while every other command still is: on a
        machine where `gh` shares a directory with `git`, a PATH without it would lose `git` too."""
        which = shutil.which
        monkeypatch.setattr(shutil, "which", lambda cmd, *a, **k: None if cmd == "gh" else which(cmd, *a, **k))


    def _unreachable(root: Path, monkeypatch, how: str) -> None:
        """GitHub out of this process's reach, as the tracker reads it: no `gh` found, or `origin` on
        a host that isn't github.com."""
        if how == "gh":
            _no_gh(monkeypatch)
        else:'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    p='tests/test_pull_request.py'
    s=open(p).read()
    old='''    dirs = os.environ["PATH"].split(os.pathsep)
        monkeypatch.setenv("PATH", os.pathsep.join(d for d in dirs if not Path(d, "gh").exists()))
    '''
    new='''    which = shutil.which
        monkeypatch.setattr(shutil, "which", lambda cmd, *a, **k: None if cmd == "gh" else which(cmd, *a, **k))
    '''
    assert old in s
    s=s.replace(old,new)
    s=s.replace('''    """666 R5: no `gh` on this process's PATH refuses''','''    """666 R5: no `gh` found on this process's PATH refuses''')
    s=s.replace("import re\nimport subprocess\n","import re\nimport shutil\nimport subprocess\n",1)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format tests/test_archive.py tests/test_pull_request.py && uv run --group dev ruff check tests/test_archive.py tests/test_pull_request.py scripts/closing.py && git diff tests/test_pull_request.py | head -40
Exit: 1
Stages: 1
Output:
    2 files reformatted
    E501 Line too long (101 > 100)
       --> tests/test_pull_request.py:806:101
        |
    804 |     tmp_path, fake, remote, capsys, monkeypatch
    805 | ) -> None:
    806 |     """666 R5: no `gh` found on this process's PATH refuses as a local close does, before anything is
        |                                                                                                     ^
    807 |     pushed, proposed or recorded."""
    808 |     root = _repo(tmp_path)
        |

    Found 1 error.

### Call 46

Command:
    uv run --group dev ruff check tests/ scripts/closing.py && uv run --group dev ruff format --check tests/test_archive.py tests/test_pull_request.py tests/test_land.py scripts/closing.py && uv run --group dev pytest -q -n 1 tests/test_archive.py tests/test_pull_request.py tests/test_land.py tests/test_sdlc.py -k "unreachable or target_none or host_command or target_command or test_close_lands_removes_the_folder_in_a_commit_and_tidies or gh_itself or source_guards_reach_closing" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    4 files already formatted
    .........................                                                [100%]
    25 passed in 8.98s

### Call 47

Command:
    uv run --group dev pytest -q -n 1 tests/test_archive.py tests/test_pull_request.py -k "unreachable" 2>&1 | grep -E "^(E   |FAILED|[0-9]+ (passed|failed))" | cut -c1-160
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...h1/repo', 'arch
    E       assert 0 == 1
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...po', 'archive':
    E       assert 0 == 1
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...po', 'archive':
    E       assert 0 == 1
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...c0/repo', 'arch
    E       assert (0 == 1)
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...i0/repo', 'arch
    E       assert (0 == 1)
    E           AssertionError: ({'check_only': True}, {'change': '001-thing', 'main_checkout': '/private/var/folders/77/7hp7dyv131s3j_278136t8cr0000g...0/repo', 'a
    E           assert (0 == 1)
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[gh-False]
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[gh-True]
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[remote-False]
    FAILED tests/test_archive.py::test_close_with_github_unreachable_refuses_before_its_merge[remote-True]
    FAILED tests/test_archive.py::test_a_drop_with_github_unreachable_refuses_before_its_record
    FAILED tests/test_archive.py::test_a_rerun_past_its_merge_with_github_unreachable_refuses_then_lands_archived
    FAILED tests/test_pull_request.py::test_a_pr_close_with_github_unreachable_refuses_with_the_archive_refusal
    7 failed in 4.24s

### Call 48

Command:
    git diff --stat && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 666 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
     docs/REFERENCE.md          |  4 ++-
     scripts/closing.py         | 15 +++++---
     skills/close/SKILL.md      | 11 +++---
     tests/test_archive.py      | 87 ++++++++++++++++++++++++++++++++++++++++++++++
     tests/test_land.py         | 26 ++++++++++++++
     tests/test_pull_request.py | 16 +++++++++
     6 files changed, 149 insertions(+), 10 deletions(-)
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    666-close-refuses-when-github-is-unreachable: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $114 would carry it there

