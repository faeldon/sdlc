# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 02f8ad5c-0cce-48c7-a7a1-4e49e56dd792
Task: build

### Call 1

Command:
    git status --short | head; git log --oneline -5; ls -la .sdlc/work/532-pr-landing-hardening; cat .sdlc/work/532-pr-landing-hardening/*.md; wc -l scripts/closing.py scripts/run_records.py tests/*clos* tests/*pr* scripts/trackers/*.py
Exit: 1
Output:
    - `uv run --group dev pytest -q tests/test_pull_request.py tests/test_proposal_lifecycle.py`: all
      pass. The R2, R5 and R8 tests fail on the base branch's `scripts/`.
    - `uv run --group dev pytest -q tests/test_adoption.py tests/test_archive.py tests/test_push.py`:
      all pass, with only the new handoff tests added.
    - `uv run --group dev pytest -q tests/test_skills.py tests/test_modules.py tests/test_sdlc.py`: all
      pass.
    - `sdlc.py accept <NNN>`, with the change's own script: each `checks.md` section (R15, R18) exits 0.
    - `./check.sh`: green, with ruff, the formatter check, pytest and `claude plugin validate --strict`
      all run.

    For the person, and no requirement's check:

    - **GitHub's own reading of a quoted reference.** In a throwaway repo, open a pull request whose body
      says "fixes `#1`" and merge it. Issue 1 should stay open, and the pull request should list no
      linked issue. This is the one assumption no offline test can prove.
    - **The setup skill's case**, a paid run through `sdlc.py run-cases`, if you want to see that a
      repo already set up gets the same short answer as before.

    (eval):1: no matches found: tests/*clos*

### Call 2

Command:
    cd .sdlc/work/532-pr-landing-hardening; tail -n +60 intent.md; echo ------; cat plan.md; ls runs; cat decisions.md 2>/dev/null; cd -; wc -l scripts/closing.py scripts/run_records.py scripts/trackers/*.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_adoption.py; cat skills/close/pull-request.md
Exit: 0
Output:
    - Exit 0 with `state` `proposed`: the pull request is open and waiting. That is no failure, and the
      change hasn't landed.
    - Exit 0 with `state` `closed`: somebody closed it unmerged. `next` gives the two ways on, and which
      is the human's to say.
    - Exit 0 with `remove worktree` in `done`: merged, checked and finished.
    - Exit 1: a step refused, with `done` saying what was. A rerun goes on from there and opens no second
      pull request. A rebase that conflicts leaves the branch, the remote and the pull request as they
      were: `/sdlc:ship NNN` resolves it, then close again.

    ## Step 4

    For a change that is waiting, report its `url`, its approvals and checks, and `next` as printed. With
    `auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and merge*,
    never squash or a merge commit. With `renumbered`, name each register entry filed under another id,
    the old and the new. Say that the worktree and branch stay until it has merged.

    For one that is finished, report as `SKILL.md` says, and that nothing was pushed: GitHub moved the
    base branch. With `unrecorded`, repeat what won't be counted, and that `artifacts_kept` names the
    ref that still holds its folder. With `proposal_left`, say its record is still there and why.

### Call 3

Command:
    cat scripts/trackers/github.py; grep -n "^def \|^class " scripts/closing.py
Exit: 0
Output:
    import subprocess
    from pathlib import Path

    ARCHIVE_LABEL = "sdlc"
    DESCRIPTION = "A change tracked by the sdlc plugin"
    # Archived on the local base branch, open until its Close commit reaches the default branch. Never
    # one of the labels `_reconcile()` manages, so nothing removes it.
    LANDED = "landed"
    # An issue triage has recorded, as an inbox entry, on a change's `closes:` line, or as a verdict
    # that closed it; and one waiting on its author for more detail. Neither is ever managed by sync.
    TRIAGED = "triaged"
    NEEDS_INFO = "needs-info"
    NEEDS_INFO_MARKER = "<!-- sdlc:needs-info -->"
    # One colour per group, so a list of issues reads by group at a glance.
    COLOURS = {
        ARCHIVE_LABEL: "C5DEF5", "tier": "5319E7", "stage": "FBCA04", "impact": "D93F0B",
        LANDED: "0E8A16", TRIAGED: "BFD4F2", NEEDS_INFO: "D876E3",
    }  # fmt: skip
    ...
    </persisted-output>

### Call 4

Command:
    grep -n "^def \|^class " scripts/closing.py; grep -n "^def \|^[A-Z_]* = " scripts/trackers/github.py; grep -n "closing(\|ALLOWS\|proposal(" -r scripts docs tests | grep -v "^scripts/closing.py:.*#" | head -60
Exit: 0
Output:
    tests/test_factory_decisions.py:824:        _closing(root, "[12]")
    tests/test_factory_decisions.py:847:def _closing(root: Path, value: str | None) -> Path:
    tests/test_factory_decisions.py:862:    folder = _closing(root, "[12]")
    tests/test_factory_decisions.py:867:    _closing(root, None)
    tests/test_factory_decisions.py:876:    _closing(root, "[12, 15]")
    tests/test_factory_decisions.py:878:    _closing(root, "[15]")
    tests/test_factory_decisions.py:896:    folder = _closing(root, "[12]")
    tests/test_factory_decisions.py:900:    _closing(root, None)
    tests/test_proposal_lifecycle.py:72:    said = sdlc.tracker(root, sdlc.load_config(root)[0]).proposal(number) if number else {}
    tests/test_archive.py:1868:def _shipped_closing(root: Path, closes: str) -> str:
    tests/test_archive.py:1881:    _shipped_closing(root, "50, 51")
    tests/test_archive.py:1897:    _shipped_closing(root, "50, 99")
    tests/test_pull_request.py:308:        out = _tracker(tmp_path).proposal(ref)
    tests/test_pull_request.py:330:    assert _tracker(tmp_path).proposal(n)["checks"] == said
    tests/test_pull_request.py:337:    out = _tracker(tmp_path).proposal(n)
    tests/test_pull_request.py:344:    out = _tracker(tmp_path).proposal(None)
    tests/test_pull_request.py:349:        out = _tracker(tmp_path).proposal(None)
    tests/test_pull_request.py:352:    out = _tracker(tmp_path).proposal(None)
    tests/test_pull_request.py:1710:def test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal(
    tests/test_modules.py:525:def test_close_push_and_the_lock_live_in_closing() -> None:

### Call 5

Command:
    grep -n "owns(\|_pr_text\|_fitted\|_step_unrecorded\|_step_delete_branch\|_unmerged\|_close_dropped\|_pr_commit\|_save(\|cmd_pr_check\|_refresh\|_step_verify\|merged_drop\|reset --keep" scripts/closing.py
Exit: 0
Output:
    2778:    err = _save(c, number=said["number"], url=said["url"], told=entry["commit"], seen=_seen(seen))
    2811:    if err := _save(c, seen=_seen(answer), **_approving(c, _commands(c.shown))):
    2819:    if not c.check_only and (err := _save(c, seen=_seen(c.answer))):
    2880:def _unmerged(c: _Close) -> list[str]:
    2904:        f"branch <name>`), put the change back to what merged with `git -C {c.tree} reset --keep "
    2920:    if refusals := refusals + _unmerged(c):
    2923:        _save(c, seen=_seen(c.answer, problem="shape"))
    2938:    if (more := _approving(c, ran)) and (err := _save(c, **more)):
    2956:        ("verify", _step_unrecorded if c.tidy else _step_shape),
    2960:        ("delete branch", _step_delete_branch),
    2972:    if left := _unmerged(c):
    2981:    return _step_verify(c)
    2984:def _step_unrecorded(c: _Close) -> str | None:
    2986:    if left := _unmerged(c):
    3012:    return _save(c, landed=c.answer["sha"], seen=_seen(c.answer))
    3015:def _close_dropped(c: _Close) -> int:
    3025:              f"reset --keep {entry.get('commit', '')[:10]}` in {c.tree}, then /sdlc:close "
    3134:        report["refusals"] += _unmerged(c)
    3151:        title, body = _pr_text(c)
    3234:def cmd_pr_check(root: Path) -> int:

### Call 6

Command:
    sed -n 1040,1118p scripts/closing.py; echo =======; sed -n 1240,1385p scripts/closing.py; echo ====; sed -n 1599,1680p scripts/closing.py; echo; sed -n 1800,1836p scripts/closing.py
Exit: 0
Output:
        err = sdlc._git_err(main, "branch", "-d", branch)
        # Its start is on the `Close` commit now; a ref left behind is said, never refused.
        if err is None and sdlc._git(main, "rev-parse", "--verify", "-q", start):
            gone = sdlc._git_err(main, "update-ref", "-d", start)
            if gone:
                report["base_ref"] = f"{start} kept: {gone}"
        if err is None and c.entry is not None:
            _forget_proposal(c)
        # A resolution's refs (`cmd_resolve()`) go with the branch, the work they kept landed.
        for which in sdlc.RESOLVE_REFS if err is None else ():
            ref = sdlc._resolve_ref(which, branch)
            left = sdlc._git(main, "rev-parse", "--verify", "-q", ref) and sdlc._git_err(
                main, "update-ref", "-d", ref
            )
            if left:
                report.setdefault("resolve_refs", []).append(f"{ref} kept: {left}")
        return err


    def _step_push(c: _Close) -> None:

### Call 7

Command:
    sed -n 2082,2275p scripts/closing.py; echo ======; sed -n 2336,2397p scripts/closing.py; echo =====; sed -n 2470,2800p scripts/closing.py
Exit: 0
Output:
        report["done"].append("pull request")
        report.update(state="proposed", pr={**report.get("pr", {}), **{
            k: said[k] for k in ("number", "url", "auto_merge", "why")}})  # fmt: skip
        _say_next(c)
        return _emit(report, 0)


    def _say_next(c: _Close) -> None:
        """What moves a proposed change on, in the report: GitHub by itself, or the person."""
        number = _number(c)
        if c.report["pr"].get("auto_merge"):
            c.report["next"] = f"GitHub merges it once the repo's rules pass; then /sdlc:close {number}"
        else:
            c.report["next"] = (f"auto-merge is off: once it is approved and its checks pass, "
                                f"{sdlc.BY_HAND_MERGE}, then /sdlc:close {number}")  # fmt: skip


    def _wait(c: _Close) -> int:
        """Say how the pull request stands, turning auto-merge on when it is off: never a failed close,
        since nothing here waits on close."""

### Call 8

Command:
    sed -n 2817,3292p scripts/closing.py
Exit: 0
Output:
            base,
            _found("closes", not part, "finish each change part way through a close: "
                   + ", ".join(f"/sdlc:close {n.split('-')[0]}" for n in part)),
            _found("deploys", not open_, "; ".join(open_)),
        ]  # fmt: skip
        settings = "in the repo's settings on GitHub"
        auto = f'turn on "Allow auto-merge" {settings}, or merge each one by hand (Rebase and merge)'
        off = f"turn it off {settings}: no release or retro counts a change merged that way"
        twice = (
            "if your CI deploys when a pull request merges, unset commands.land_deploy: close runs it"
        )
        ways = {k: None if allows.get(k) is None else not allows[k] for k in ("squash", "merge")}
        advice = [
            _found("auto-merge", allows.get("auto_merge"), auto if allows.get("signed_in") else unread),
            _found("squash merging off", ways["squash"], unread if ways["squash"] is None else off),
            _found("merge commits off", ways["merge"], unread if ways["merge"] is None else off),
            _found("land_deploy", None if cfg["commands"]["land_deploy"] else True, twice),
        ]
        _emit({"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}, 0)
        return 1 if any(p["state"] == "unmet" for p in required) else 0

### Call 9

Command:
    sed -n 40,110p scripts/trackers/github.py; sed -n 120,300p scripts/trackers/github.py; sed -n 985,1005p scripts/trackers/github.py
Exit: 0
Output:
            )
            return False

        @staticmethod
        def closed_by(message: str) -> list[int]:
            """The issues a commit message closes once it reaches the default branch: its `Closes #N`
            lines. Reads no network, so `status` can count what a push would close."""
            return [int(n) for n in CLOSING_RE.findall(message)]

        @staticmethod
        def _closing(url: str) -> str:
            """The line GitHub reads on the default branch to close the issue at `url`."""
            return f"Closes #{url.rstrip('/').rsplit('/', 1)[1]}"

        def archive(self, change: dict) -> tuple[str | None, str | None]:
            """(issue URL, None) once an issue holds every artifact, archived; (None, why) not.

            The change goes into the issue it was numbered from. Labels and links are set on the
            way; one GitHub won't set doesn't stop the archive, since the artifacts are what close
            has to have mirrored. A dropped change's issue is closed as not planned. A shipped one's

### Call 10

Command:
    sed -n 1,860p tests/test_pull_request.py
Exit: 0
Output:
        root = tmp_path / "repo"
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
        (root / ".sdlc" / "work" / "inbox.md").write_text("# Register\n", encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        if remote:
            bare = _bare(tmp_path)
            bare.parent.mkdir(parents=True)
            _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
            _git(root, "remote", "add", "origin", str(bare))
            _git(root, "push", "-q", "origin", "main")
        return root


    def _bare(tmp_path: Path) -> Path:
    ...
    </persisted-output>

### Call 11

Command:
    sed -n 860,1932p tests/test_pull_request.py
Exit: 0
Output:
        head = _git(clone, "rev-parse", f"origin/{branch}")
        if how == "rebase":
            for sha in _git(clone, "rev-list", "--reverse", f"main..{head}").splitlines():
                run("cherry-pick", "--allow-empty", sha)
        elif how == "squash":
            run("merge", "--squash", "-q", head)
            run("commit", "-q", "-m", f"{branch} (#1)")
        else:
            run("merge", "-q", "--no-ff", "-m", f"Merge {branch}", head)
        _git(clone, "push", "-q", "origin", "main")
        sha = _git(clone, "rev-parse", "main")
        prs = fake()["prs"]
        pr = next(p for p in prs if p["headRefName"] == branch and p["state"] == "OPEN")
        fake.pr(pr["number"], state="MERGED", headRefOid=head, mergeCommit={"oid": sha})
        # `Closes #N` in its body, as GitHub acts on it.
        issues = fake()["issues"]
        for issue in issues:
    ...
    </persisted-output>

### Call 12

Command:
    sed -n 60,330p tests/test_pull_request.py
Exit: 0
Output:
            assert (out["approvals"], out["checks"]) == (1, "passing")
            assert (out["mergeable"], out["auto_merge"], out["why"]) == ("mergeable", True, None)
        _never_merges(fake())


    @pytest.mark.parametrize(
        "rollup, said",
        [
            ([], "none"),
            ([{"status": "IN_PROGRESS", "conclusion": ""}], "pending"),
            ([{"state": "PENDING"}, {"state": "SUCCESS"}], "pending"),
            ([{"state": "FAILURE"}, {"status": "QUEUED"}], "failing"),
            ([{"status": "COMPLETED", "conclusion": "SKIPPED"}, {"state": "SUCCESS"}], "passing"),
        ],
    )
    def test_the_checks_state(tmp_path, fake, rollup, said) -> None:
        """R4: a check run and a commit status are read alike."""
        n = _tracker(tmp_path).propose(CHANGE)["number"]
        fake.pr(n, statusCheckRollup=rollup)
        assert _tracker(tmp_path).proposal(n)["checks"] == said

### Call 13

Command:
    sed -n 330,600p tests/test_pull_request.py
Exit: 0
Output:
    ) -> None:
        """R10: the repo's settings, and settings that can't be read, never guessed."""
        root = _repo(tmp_path)
        _shipped(root)
        fake.set(allows={"rebaseMergeAllowed": False})
        _refused(root, capsys, monkeypatch, fake, "Allow rebase merging")
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "settings")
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

### Call 14

Command:
    sed -n 868,1200p tests/test_pull_request.py
Exit: 0
Output:
        _, branch = _proposed(root, capsys, monkeypatch)
        assert not (root / "deployed").exists() and not (root / "cleaned").exists()
        _merge(tmp_path, remote, fake, branch)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["done"][-2:] == ["deploy", "cleanup"], out
        assert (root / "deployed").read_text() == (root / "cleaned").read_text() == "001\n"
        assert sdlc.deploy_record(root) == {}


    FINISHING = ["_step_take_base", "_step_shape", "_step_archive", "_step_record_landing",
                 "_step_remove_worktree", "_note_deploying"]  # fmt: skip


    @pytest.mark.parametrize("stop", FINISHING)
    @pytest.mark.parametrize("before", [True, False])
    def test_a_finish_stopped_at_any_step_runs_the_deploy_once(
        tmp_path, fake, remote, capsys, monkeypatch, stop, before
    ) -> None:
        """R19: killed before or after each step, the rerun finishes and the deploy ran once."""
        if (stop, before) == ("_step_remove_worktree", False):

### Call 15

Command:
    grep -n "^def \|^    def " tests/test_pull_request.py | sed -n '1,200p'; grep -n "pr-check\|ADVICE" tests/*.py | head -40
Exit: 0
Output:
    1739:def test_a_change_s_paths_leave_out_the_base_it_landed_on(
    1751:def test_the_retrospective_counts_the_review_wait(
    1769:def test_a_window_with_no_pull_request_says_nothing_of_them(
    1783:def _said(root: Path, capsys, monkeypatch) -> tuple[str, dict]:
    1794:def test_status_and_the_board_say_what_a_proposed_change_waits_on(
    1823:def test_a_local_close_is_shown_as_before(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1843:def _pr_check(root: Path, capsys) -> tuple[int, dict, dict]:
    1851:def test_pr_check_on_a_repo_that_is_ready(tmp_path, fake, remote, capsys) -> None:
    1867:def _half_closed(root: Path) -> None:
    1873:def _open_deploy(root: Path) -> None:
    1877:def _behind_theirs(root: Path) -> None:
    1897:def test_pr_check_names_each_prerequisite_unmet(
    1910:def _set_config(root: Path, text: str) -> None:
    1914:def test_pr_check_s_advice_never_fails_it(tmp_path, fake, remote, capsys) -> None:
    1926:def test_pr_check_says_what_it_couldn_t_read(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    tests/test_pull_request.py:1840:ADVICE = ["auto-merge", "squash merging off", "merge commits off", "land_deploy"]
    tests/test_pull_request.py:1844:    """`pr-check`'s exit, its report, and each line of it by name."""
    tests/test_pull_request.py:1858:    assert [p["name"] for p in out["advice"]] == ADVICE
    tests/test_pull_request.py:1864:    assert "pr-check" in sdlc.COMMANDS and "pr-check" not in sdlc.READ_ONLY
    tests/test_pull_request.py:1922:    assert [by_name[n]["state"] for n in ADVICE] == ["unmet"] * 3 + ["unknown"]

### Call 16

Command:
    grep -n "graphql\|deleteBranch\|Allowed\|\"prs\"\|calls\|def \|Closes" tests/conftest.py | head -120
Exit: 0
Output:
    307:st["calls"].append(args)
    310:def done(code=0, out=None):
    317:def find(ref):
    324:def top():
    328:def every(flag):
    332:def said(body):
    339:def shaped(i, keys):
    354:def pr_fails(what):
    362:def pr_shape(p):
    397:if args[:2] == ["api", "graphql"]:
    400:    if "autoMergeAllowed" in asked:
    406:        allowed = {"rebaseMergeAllowed": True, "squashMergeAllowed": False,
    407:                   "mergeCommitAllowed": False, "autoMergeAllowed": True}
    414:        one = next(p for p in st["prs"] if f"id={p['id']}" in args)
    489:    prs = st.setdefault("prs", [])
    560:def gh(tmp_path: Path, monkeypatch):
    580:        else {"issues": [], "calls": []}
    592:def bash_calls(reply, tag):
    622:    bash_calls(reply, i)
    631:def claude(tmp_path: Path, monkeypatch):

### Call 17

Command:
    sed -n 295,590p tests/conftest.py
Exit: 0
Output:
        monkeypatch.delenv("FAKE_GH_START", raising=False)
        monkeypatch.delenv("FAKE_GH_DEFAULT", raising=False)
        monkeypatch.delenv("FAKE_GH_NOAUTH", raising=False)
        monkeypatch.delenv("FAKE_GH_SLEEP", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)
        monkeypatch.delenv("FAKE_GH_REMOTE", raising=False)
        return lambda: (
            json.loads(state.read_text(encoding="utf-8"))
            if state.exists()
            else {"issues": [], "calls": []}
        )


    # Claude Code, as a fake `claude` on PATH that replies as each test sets, so the factory's tests
    # (tests/test_factory_*.py) run an agent's session without a model: the `claude` fixture.
    FAKE_CLAUDE = """\
    #!/usr/bin/env python3
    import json, os, re, sys

    # As a real session streams them (244): a Bash call for each command the reply cites with an

### Call 18

Command:
    sed -n 1205,1520p tests/test_pull_request.py; sed -n 1836,1932p tests/test_pull_request.py
Exit: 0
Output:
    def test_pr_check_s_advice_never_fails_it(tmp_path, fake, remote, capsys) -> None:
        """R29: what only helps is said and changes no exit; a deploy the repo names may be right, so
        it is `unknown`."""
        root = _repo(tmp_path, GITHUB + '[commands]\nland_deploy = "true"\n')
        fake.set(allows={"autoMergeAllowed": False, "squashMergeAllowed": True,
                         "mergeCommitAllowed": True})  # fmt: skip
        code, _, by_name = _pr_check(root, capsys)
        assert code == 0
        assert [by_name[n]["state"] for n in ADVICE] == ["unmet"] * 3 + ["unknown"]
        assert "land_deploy" in by_name["land_deploy"]["do"]


    def test_pr_check_says_what_it_couldn_t_read(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R29: a GitHub that didn't answer is `unknown`, which fails nothing by itself."""
        root = _repo(tmp_path, GITHUB)
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "settings")
        code, _, by_name = _pr_check(root, capsys)
        assert code == 0 and by_name["rebase merging"]["state"] == "unknown"
        assert by_name["gh signed in"]["state"] == "unknown" and "boom" in by_name["auto-merge"]["do"]

### Call 19

Command:
    sed -n 1,420p tests/test_adoption.py
Exit: 0
Output:
        # The retro loop over both: it counts what closed and released, then records one commit,
        # which the next retrospective starts after.
        looked = json.loads(_run(root, "retro").stdout)
        assert looked["since"] is None
        assert [c["id"] for c in looked["changes"]] == ["001"]
        assert [r["tag"] for r in looked["releases"]] == ["v0.1.0", "v0.2.0"]
        (root / ".sdlc" / "DIRECTION.md").write_text("# Direction\n", encoding="utf-8")
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".sdlc" / "work" / "inbox.md").write_text("# Ideas\n", encoding="utf-8")
        recorded = _run(root, "retro-commit")
        assert recorded.returncode == 0, recorded.stdout + recorded.stderr
        assert _git(root, "log", "-1", "--format=%s").startswith("Retrospective ")
        again = json.loads(_run(root, "retro").stdout)
        assert again["since"]["sha"] == _git(root, "rev-parse", "--short", "HEAD")
        assert again["changes"] == [] and again["releases"] == []
        assert _git(root, "status", "--porcelain") == ""


    def test_before_the_first_change_and_after_the_last_everything_answers(tmp_path: Path) -> None:
        """Close removes each change's folder, so a repo with nothing open is the usual state, not only

### Call 20

Command:
    sed -n 420,795p tests/test_adoption.py; sed -n 1,110p tests/test_proposal_lifecycle.py
Exit: 0
Output:
    @pytest.mark.parametrize(
        "entry, answer, moved, state",
        [
            (None, "open", False, None),
            ({"close": "a"}, None, True, None),
            ({"number": 1}, "open", False, "proposed"),
            ({"number": 1}, "open", True, "stale"),
            ({"number": 1}, "merged", True, "merged"),
            ({"number": 1}, "closed", False, "closed"),
            ({"number": 1}, "unknown", False, "proposed"),
            ({"number": 1, "seen": {"state": "closed"}}, "open", False, "proposed"),
            ({"number": 1, "seen": {"state": "closed"}}, None, False, "closed"),
            ({"number": 1, "seen": {"state": "merged"}}, "unknown", False, "merged"),
        ],
    )
    @pytest.mark.portable
    def test_the_proposal_s_state(entry, answer, moved, state) -> None:
        """R27: the pure reader, over every state, a reopened PR and an answer that wasn't read."""
        assert sdlc.run_records.proposal_state(entry, answer, moved) == state

### Call 21

Command:
    grep -n "def _same_run" -A 22 scripts/closing.py; grep -n "test_a_pull_request_s_question_is_the_script_s" -A 32 tests/test_skills.py; grep -n "setup" tests/test_skills.py | head -60; wc -l skills/setup/*.md; cat skills/setup/SKILL.md
Exit: 0
Output:
    git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"
    ```

    and for a refresh's refused commit, or `uncommitted` paths an earlier run left (`readiness`):

    ```
    git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"
    ```

    Then the next step: `/sdlc:intent` for the first change.

    ## Out of scope

    - Pushing, opening an issue (`/sdlc:intent` opens the first), or committing what an earlier run left.
    - Rewriting an existing `CLAUDE.md`, `AGENTS.md`, review or process doc. Additions are proposed as diffs.
    - Writing templates in `.sdlc/templates/`. The plugin's are generic and work; a repo adds its own
      later, and `reset` only removes one.
    - Removing the setup. That's `/sdlc:uninstall`.
    - Allowing anything that writes. `new`, `ship`, `close` and `archive` keep asking.
    - Recording the profile. The answers steer the drafts; no config key keeps them.

### Call 22

Command:
    grep -n "pr-check\|closing keyword\|pull request" docs/*.md README.md plugins/factory/README.md skills -r | head -60; sed -n 405,460p docs/CONTRIBUTING.md; grep -n "Landing through a pull request" -A 130 docs/REFERENCE.md | sed -n 1,200p
Exit: 0
Output:
    461-be undone: `uv` sets `VIRTUAL_ENV` before the plugin's first line runs, so a `VIRTUAL_ENV` you had
    462-set yourself is gone by then, though your venv's folder on `PATH` stays. Every git command the
    463-plugin runs gets the same environment, so a hook git fires (`pre-commit`, `post-checkout`,
    464-`pre-push` and the rest) finds your `python` as it does in your shell. Each gate attempt's record
    465-says, on its `Python:` line after `Exit:`, the `python` (else `python3`) that the check's `PATH`
    466-finds first, or `none on PATH`: an interpreter that isn't the host's shows there at a glance.
    467-
    468-### The machine's share: `SDLC_CPUS`
    469-
    470-With `sdlc-factory`, one budget covers the machine: the base branch's `[machine] slots` in
    471-`.sdlc/factory.toml`, a pool of slots that every heavy step the factory starts takes a weight from
    472-before it starts, waiting its turn when the pool is full (`plugins/factory/README.md`, *One
    473-machine budget*; [`plugins/factory/MACHINE.md`](../plugins/factory/MACHINE.md) explains the
    474-model, the waits and the board's strip for a newcomer). Unset, the pool is the usable cores. A gate and an acceptance run weigh three
    475-quarters of the pool, an agent one slot, a UI reviewer two. The top-level `gate_jobs` key is no
    476-longer read: `[machine] slots` replaces it, and `factory.py config` and setup name a line that
    477-still sets it. Agents hold per command by default: an
    478-agent's slot is taken by each Bash call its session runs, for as long as that call runs, never by
    479-the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`. Bash permission
    480-rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346, so a host's

### Call 23

Command:
    sed -n 2286,2334p scripts/closing.py; grep -n "def _own_repo" -A 14 scripts/sdlc.py; sed -n 1388,1434p scripts/closing.py; sed -n 1487,1514p scripts/closing.py; grep -n "requires-python" scripts/sdlc.py pyproject.toml; cat tests/uv_run.py | head -60; sed -n 1212,1370p tests/test_skills.py; grep -rn "reset --keep" skills docs plugins/factory/README.md | head; grep -n "^def cmd_drop" -A 75 scripts/sdlc.py | grep -n "commit" 
Exit: 0
Output:
        for gone in ("sdlc.py move-work", "sdlc.py answers", "--answers", "`work moved`", "migrate:"):
            assert gone not in text, gone


    def test_setup_asks_what_kind_of_repo_first() -> None:
        skill = ROOT / "skills" / "setup" / "SKILL.md"
        drafts = (skill.parent / "drafts.md").read_text(encoding="utf-8")
        step2 = drafts.split("## Step 2")[1].split("## Step 3")[0]
        for question in ("**Kind:**", "**Who runs it:**", "**Where changes are tracked:**"):
            assert question in step2, f"the profile round asks {question}"
        assert 'target = "none"' in step2, "a local repo mirrors nothing"
    skills/release/SKILL.md:160:  it is pushed, `git tag -d <tag> && git reset --keep HEAD~1` takes the release back, a command
    docs/REFERENCE.md:424:  doesn't, set them aside with `git branch <name> <base>`, then `git reset --keep <remote>/<base>`.
    docs/REFERENCE.md:1813:published, `git tag -d <tag> && git reset --keep HEAD~1` takes it back. `/sdlc:publish`, behind an
    3:7023-    place, and commit its folder with the state `new` wrote beside it. Close then lands the record
    5:7025-    without it, and refused while anything else in the worktree is uncommitted, which is the
    6:7026-    human's to commit or discard. A shipped change is refused too, unless it waits on a pull
    48:7068-    # A `Drop` commit keeps the base's tree, so an entry held here would never be filed.
    61:7081-            "uncommitted paths outside the change's folder, to commit or discard first: "
    76:7096-    for args in (["add", "--", *adds], ["commit", "-q", "-m", f"Record why {name} was dropped"]):

### Call 24

Command:
    grep -n "_steps(\"setup\")\|def _steps" -A 6 tests/test_skills.py | head -40; grep -rn "squash merging off\|merge commits off\|pr-check\|mergeCommitAllowed\|squashMergeAllowed" --include=* -r . --exclude-dir=.git --exclude-dir=.claude -l | grep -v "^./.sdlc/work"; ls evals; grep -n "pr-check\|git.land\|\[git\] land" -r evals skills .sdlc/*.md docs/PROCESS.md | head -20; cat .sdlc/work/532-pr-landing-hardening/runs/builder.sessions; grep -n "12-22-" .sdlc/work/inbox.md | head -20
Exit: 0
Output:
    skills/close/SKILL.md:3:description: Close a shipped change from the session you're in — bring the session back to the main checkout, fast-forward main to the change's branch, mirror its folder to the tracker (its GitHub issue by default),
    skills/close/SKILL.md:43:**A repo can land through pull requests instead.** With `[git] land = "pr"` on the base branch,
    skills/drop/SKILL.md:42:change goes to `/sdlc:close`, unless it was proposed through a pull request (`[git] land = "pr"`)
    docs/PROCESS.md:54:  wclose -.->|git.land is pr| proposed["a pull request, waiting on review<br/>GitHub merges it by rebase; a later close finishes the change"]
    docs/PROCESS.md:241:Where the base branch's `[git] land` is `"pr"`, the change's entry in close's record, what GitHub
    02f8ad5c-0cce-48c7-a7a1-4e49e56dd792
    5:## [2026-12-22-13] [idea] PR landing: fold a teammate's fixups into the change's commit
    18:## [2026-12-22-14] [idea] PR landing: pick a change up from its remote branch
    30:## [2026-12-22-15] [idea] PR landing: release through a pull request
    42:## [2026-12-22-16] [idea] PR landing: the board and status for teams
    55:## [2026-12-22-17] [idea] PR landing: review a teammate's pull request
    69:## [2026-12-22-27] [idea] An instruct skill for the queue, and the board's panel named for it
    87:## [2026-12-22-19] [nit] Quote closing keywords in the intent's prose in the PR body
    98:## [2026-12-22-20] [idea] Offer pr-check and `[git] land` in setup
    104:## [2026-12-22-21] [nit] Have pr-check advise deleting merged branches
    115:## [2026-12-22-22] [nit] the intent's prose goes into the PR body as written, so "fixes #12" there closes that issue on merge, which `owns()` guards against only for the change's own number; the builder's `notes.md` has this open
    125:## [2026-12-22-23] [nit] no test runs a PR-mode close in the plugin's own repo, so neither handoff (propose, or finish with `--unrecorded` passed on) is exercised
    135:## [2026-12-22-24] [nit] when a dropped change turns out to have merged, the refusal says to run `git reset --keep <the proposed commit>`; if the change was shipped again before the drop, that also discards the newer commits, and the ne
    145:## [2026-12-22-25] [nit] `--unrecorded` after a refresh that stopped between its rebase and its record, then a squash, fails at `delete branch` with the worktree already gone, and a rerun finds no worktree, so the branch and the record
    155:## [2026-12-22-26] [nit] nothing pins that `pull-request.md`'s Step 3 passes `--approved <approves>`; without it a changed deploy is refused after every yes, so assert the flag in this test

### Call 25

Command:
    grep -n "gone\|closes_errors\|class Tracker" scripts/trackers/github.py | head; sed -n 112,120p scripts/trackers/github.py; grep -n "owns\|_tracker_module" tests/test_modules.py scripts/sdlc.py | head; tail -30 tests/test_pull_request.py | head -5
Exit: 0
Output:
        def __init__(self, home: Path, cfg: dict) -> None:
            self.home = home
            self.cfg = cfg
            # Set by `archive()`: the line the Close commit carries so GitHub closes the issue on the
    scripts/sdlc.py:6228:    host's runner owns its reruns, traces and verdicts; a skip exits 0, a failure 1."""
    scripts/sdlc.py:6474:    """Stamp a change shipped and stage what it owns, for /sdlc:ship to commit: every tracked path
    scripts/sdlc.py:6908:    """Stage what change `path` owns in its checkout `tree`, but `leave`: every tracked path with
    scripts/sdlc.py:8555:    return _tracker_module(target).make(home, cfg)
    scripts/sdlc.py:8558:def _tracker_module(name: str):
    scripts/sdlc.py:12821:    """The paths setup owns in `root`, as git prints them: the config, its record, the shared
    scripts/sdlc.py:12832:    """The paths setup owns (`setup_owned()`) that `git status` lists in `root`. Never read into
    scripts/sdlc.py:12990:        # The paths setup owns with uncommitted changes, which its report names the commit for.
    scripts/sdlc.py:13023:# Setup's life after the first run. A host owns the docs setup copied from `defaults/`, so a newer
    scripts/sdlc.py:13202:    """Every path setup may commit (436): what it owns (`setup_owned()`), each doc of
        code, out, by_name = _pr_check(root, capsys)
        assert code == 1 and by_name[name]["state"] == "unmet", out
        assert do in by_name[name]["do"], by_name[name]
        # What stands on the broken one is unknown, never met on nothing.
        assert not [p for p in out["prerequisites"] if p["state"] != "met" and not p["do"]]

### Call 26

Command:
    cat > /tmp/532_t1.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pull_request.py")
    t = p.read_text(encoding="utf-8")

    t = t.replace("import json\nimport os\nimport subprocess\n", "import json\nimport os\nimport re\nimport subprocess\n", 1)

    old = '''    # `Closes #N` in its body, as GitHub acts on it.
        issues = fake()["issues"]
        for issue in issues:
            if f"Closes #{issue['number']}\\n" in pr["body"]:
                issue["state"] = "CLOSED"
    '''
    new = '''    # Each issue its body closes, as GitHub acts on it, wherever in the text it says so.
        issues = fake()["issues"]
        for issue in issues:
            if issue["number"] in _closers(pr["body"]):
                issue["state"] = "CLOSED"
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)

    anchor = '''def test_the_plugin_never_names_a_merge_or_a_review() -> None:
    '''
    assert t.count(anchor) == 1
    tests = '''KEYWORDS = ("close", "closes", "closed", "fix", "fixes", "fixed", "resolve", "resolves", "resolved")


    def _closers(body: str) -> list[int]:
        """The issues a pull request's text closes as it merges: each number right after a closing
        keyword, whatever marks stand between the two. Read word by word, and never with the tracker's
        pattern, so a gap in that one shows here."""
        text, found = body.lower(), []
        for word in re.finditer(r"[a-z]+", text):
            before = text[word.start() - 1] if word.start() else " "
            rest = text[word.end() :]
            near = rest.lstrip(" \\t\\r\\n:*_~[(<>")
            if word.group() not in KEYWORDS or before.isalnum() or near == rest:
                continue
            for start in (r"#", r"gh-", r"[\\w.-]+/[\\w.-]+#", r"https?://[\\w.]+/[\\w.-]+/[\\w.-]+/issues/"):
                if said := re.match(rf"{start}(\\d+)", near):
                    found.append(int(said.group(1)))
        return found


    PAIRED = [
        "{k} {r}", "{k}: {r}", "{k}:{r}", "{k} :  {r}", "{k}\\n{r}", "{k}\\n\\n{r}", "> {k}\\n> {r}",
        "**{k}** {r}", "**{k}:** {r}", "_{k}_ {r}", "*{k} {r}*", "{k} **{r}**", "{k} _{r}_",
        "~~{k}~~ {r}", "{k} [{r}](https://example.com)", "{k} ({r})", "{k} <{r}>", "`{k} {r}`",
        "```\\n{k} {r}\\n```", "a stray ` and {k} {r}", "- {k} {r}, {k} {r}.", "closes/{k} {r}",
    ]  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize("ref", ["#12", "GH-12", "o/r-x.y#12", "https://github.com/o/r/issues/12"])
    @pytest.mark.parametrize("shape", PAIRED)
    def test_no_closing_pair_survives_defusing(shape, ref) -> None:
        """532 R1, R4: each keyword before each form of reference, in either case and through each mark
        markdown puts between them: a reader that shares nothing with the tracker finds none left, only
        backticks were added, and a second pass adds no more."""
        defused = sdlc._tracker_module("github").Tracker.defused
        for word in KEYWORDS:
            for k, r in ((word, ref), (word.title(), ref.lower()), (word.upper(), ref.upper())):
                text = f"Before. {shape.format(k=k, r=r)} after\\n"
                assert 12 in _closers(text), f"the test's reader misses {text!r}"
                out = defused(text)
                assert _closers(out) == [], out
                assert out.replace("`", "") == text.replace("`", "") and defused(out) == out


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "text",
        [
            "see #12", "the fix for drafts", "## Fix\\n\\nA fixed width.\\n", "prefixes #12",
            "closing #12", "fixture/repo#12", "fix #12abc", "fixes `#12`", "close it, as #12 says",
            "Fixed: 12 of them", "https://github.com/o/fix/issues/12", "",
        ],
    )  # fmt: skip
    def test_prose_with_no_pair_is_sent_as_it_is(text) -> None:
        """532 R4: byte for byte, where no keyword stands right before a reference."""
        assert sdlc._tracker_module("github").Tracker.defused(text) == text


    '''
    t = t.replace(anchor, tests + anchor)

    anchor = '''def test_a_body_over_github_s_limit_is_cut() -> None:
    '''
    assert t.count(anchor) == 1
    tests = '''def _filed(fake, *numbers: int) -> None:
        """Issues somebody else filed, open."""
        made = [{"number": n, "title": "Theirs", "url": f"https://github.com/o/r/issues/{n}",
                 "state": "OPEN", "labels": [], "body": "", "comments": [], "reason": None,
                 "assignees": [], "blockedBy": []} for n in numbers]  # fmt: skip
        fake.set(issues=[*fake()["issues"], *made])


    def _says(tree: Path, branch: str, file: str, text: str) -> None:
        """`text` added to a file of the shipped change's folder, in its one commit."""
        path = tree / ".sdlc" / "work" / branch / file
        held = path.read_text(encoding="utf-8") if path.exists() else ""
        path.write_text(held + text, encoding="utf-8")
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "--amend", "--no-edit")


    def _states(fake) -> dict[int, str]:
        return {i["number"]: i["state"] for i in fake()["issues"]}


    @pytest.mark.parametrize(
        "file, text",
        [
            ("intent.md", "\\nThis fixes #12, and\\n**closes:** o/r#12.\\n"),
            ("findings.md", "# Findings\\n\\n## F1. [nit] [correctness] It says it fixes #12\\n\\n"
                            "Evidence: a.py:1\\nClass: only here\\nDisposition: fixed\\n"),
        ],
    )  # fmt: skip
    def test_the_prose_closes_nothing(
        tmp_path, fake, remote, capsys, monkeypatch, file, text
    ) -> None:
        """532 R2: an intent, or a finding's title, that says "fixes #12" with nothing on `closes:`: the
        merge closes the change's own issue and leaves 12 open; the person's file is as written."""
        root = _repo(tmp_path)
        tree, branch = _shipped(root)
        _filed(fake, 12)
        _says(tree, branch, file, text)
        assert _yes(root, "001", capsys, monkeypatch)[0] == 0
        body = fake()["prs"][0]["body"]
        assert "fixes `#12`" in body and body.startswith("Closes #1\\n")
        _merge(tmp_path, remote, fake, branch)
        assert _states(fake) == {1: "CLOSED", 12: "OPEN"}
        assert "fixes #12" in _git(remote, "show", f"main~1:.sdlc/work/{branch}/{file}")


    def test_what_the_change_closes_still_closes(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """532 R3: its own number and each on its `closes:` line head the text as before, the prose
        naming the same ones or not."""
        root = _repo(tmp_path)
        tree, branch = _shipped(root, closes="[41, 42]")
        _filed(fake, 41, 42, 43)
        _says(tree, branch, "intent.md", "\\nIt closes #1 and fixes #41, not that it fixed #43.\\n")
        assert _yes(root, "001", capsys, monkeypatch)[0] == 0
        body = fake()["prs"][0]["body"]
        assert body.splitlines()[:3] == ["Closes #1", "Closes #41", "Closes #42"]
        _merge(tmp_path, remote, fake, branch)
        assert _states(fake) == {1: "CLOSED", 41: "CLOSED", 42: "CLOSED", 43: "OPEN"}


    '''
    t = t.replace(anchor, tests + anchor)
    p.write_text(t, encoding="utf-8")
    EOF
    python3 /tmp/532_t1.py && SDLC_CPUS=${SDLC_CPUS:-4} && echo "cpus $SDLC_CPUS" && uv run --group dev pytest -q -n $SDLC_CPUS tests/test_pull_request.py -k "defusing or prose or still_closes or merged or never" 2>&1 | tail -25
Exit: 0
Output:
    FAILED tests/test_pull_request.py::test_no_closing_pair_survives_defusing[closes/{k} {r}-#12]
    FAILED tests/test_pull_request.py::test_no_closing_pair_survives_defusing[closes/{k} {r}-GH-12]
    FAILED tests/test_pull_request.py::test_no_closing_pair_survives_defusing[closes/{k} {r}-o/r-x.y#12]
    FAILED tests/test_pull_request.py::test_no_closing_pair_survives_defusing[closes/{k} {r}-https://github.com/o/r/issues/12]
    FAILED tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is[see #12]
    FAILED tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is[the fix for drafts]
    FAILED tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is[## Fix\n\nA fixed width.\n]
    FAILED tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is[prefixes #12]
    FAILED tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is[closing #12]
    FAILED tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is[fixture/repo#12]
    FAILED tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is[fix #12abc]
    FAILED tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is[fixes `#12`]
    FAILED tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is[close it, as #12 says]
    FAILED tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is[Fixed: 12 of them]
    FAILED tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is[https://github.com/o/fix/issues/12]
    FAILED tests/test_pull_request.py::test_prose_with_no_pair_is_sent_as_it_is[]
    FAILED tests/test_pull_request.py::test_the_prose_closes_nothing[intent.md-\nThis fixes #12, and\n**closes:** o/r#12.\n]
    FAILED tests/test_pull_request.py::test_the_prose_closes_nothing[findings.md-# Findings\n\n## F1. [nit] [correctness] It says it fixes #12\n\nEvidence: a.py:1\nClass: only here\nDisposition: fixed\n]
    FAILED tests/test_pull_request.py::test_what_the_change_closes_still_closes
    103 failed, 16 passed in 39.38s

### Call 27

Command:
    cat > /tmp/532_c1.py <<'EOF'
    from pathlib import Path
    p = Path("scripts/trackers/github.py")
    t = p.read_text(encoding="utf-8")
    a = '''CLOSING_RE = re.compile(r"^Closes #(\\d+)", re.M)
    '''
    assert t.count(a) == 1
    t = t.replace(a, a + '''# A closing keyword with an issue reference right after it, as GitHub reads one anywhere in a pull
    # request's text (532): the keyword and what stands between, then the reference. Between them it
    # takes white space, a colon, markdown's marks and an HTML tag, and it errs towards a match, which
    # costs a pair of backticks where a miss closes somebody's issue.
    CLOSING_PAIR_RE = re.compile(
        r"((?<![a-z0-9])(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)(?![a-z0-9])"
        r"(?:\\\\?[\\s:*_~\\[(<>]|<(?!https?:)[/!a-z][^<>]*>)+)"
        r"(\\\\?(?:(?:https?://)?[\\w.:-]+/[\\w.-]+/[\\w.-]+/(?:issues|pull)/[0-9]+(?:[?#][\\w=&%-]*)?"
        r"|[\\w.-]+/[\\w.-]+#[0-9]+|(?:\\#|gh-)[0-9]+)(?![a-z0-9]))",
        re.I,
    )
    ''')
    a = '''        return "\\n".join(f"Closes #{n}" for n in numbers)

    '''
    assert t.count(a) == 1
    t = t.replace(a, a + '''    @staticmethod
        def defused(text: str) -> str:
            """`text` with every reference a closing keyword stands right before put in backticks, so a
            pull request that quotes somebody's prose closes nothing by it: "fixes #12" becomes
            "fixes `#12`". The same everywhere, a code span and a fence included, since telling a real
            one from a stray backtick takes a markdown parser: a backtick always comes between the two.
            A second pass changes nothing. Pure, so it is tested on every platform."""
            return CLOSING_PAIR_RE.sub(r"\\1`\\2`", text)

    ''')
    p.write_text(t, encoding="utf-8")

    p = Path("scripts/closing.py")
    t = p.read_text(encoding="utf-8")
    a = '''    review = "\\n".join(listed) or "No findings recorded."
        return title, _fitted(f"{closes}\\n\\n{intent}\\n\\n## Review\\n\\n{review}\\n".lstrip(), folder)
    '''
    assert t.count(a) == 1
    t = t.replace(a, '''    review = "\\n".join(listed) or "No findings recorded."
        prose = f"{intent}\\n\\n## Review\\n\\n{review}\\n"
        # Theirs to write, never to close an issue by: only the lines on top do that (532).
        prose = mirror.defused(prose) if hasattr(mirror, "defused") else prose
        return title, _fitted(f"{closes}\\n\\n{prose}".lstrip(), folder)
    ''')
    a = '''    where no unclosed fence or comment below can hide them, then the intent, then what ship's
        review found. Cut by line at GitHub's limit, naming the folder that holds the rest."""
    '''
    assert t.count(a) == 1
    t = t.replace(a, '''    where no unclosed fence or comment below can hide them, then the intent, then what ship's
        review found, both with their closing keywords defused by the tracker. Cut by line at GitHub's
        limit, naming the folder that holds the rest."""
    ''')
    p.write_text(t, encoding="utf-8")

    p = Path("tests/test_pull_request.py")
    t = p.read_text(encoding="utf-8")
    a = '''    text, found = body.lower(), []
        for word in'''
    assert t.count(a) == 1
    t = t.replace(a, '''    text, found = re.sub(r"<(?!http)[^<>]*>|\\\\", "", body.lower()), []
        for word in''')
    a = '''"closes/{k} {r}",
    ]'''
    assert t.count(a) == 1
    t = t.replace(a, '''"closes/{k} {r}",
        "<b>{k}</b> {r}", "{k} <b>{r}</b>", "{k} \\\\[{r}\\\\]", "{k} \\\\{r}",
    ]''')
    p.write_text(t, encoding="utf-8")
    EOF
    python3 /tmp/532_c1.py && sed -n 45,62p scripts/trackers/github.py && uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "defusing or prose or still_closes or merged or never or check_showed or limit" 2>&1 | tail -25
Exit: 0
Output:
        @pytest.mark.parametrize("shape", PAIRED)
        def test_no_closing_pair_survives_defusing(shape, ref) -> None:
            """532 R1, R4: each keyword before each form of reference, in either case and through each mark
            markdown puts between them: a reader that shares nothing with the tracker finds none left, only
            backticks were added, and a second pass adds no more."""
            defused = sdlc._tracker_module("github").Tracker.defused
            for word in KEYWORDS:
                for k, r in ((word, ref), (word.title(), ref.lower()), (word.upper(), ref.upper())):
                    text = f"Before. {shape.format(k=k, r=r)} after\n"
    >               assert 12 in _closers(text), f"the test's reader misses {text!r}"
    E               AssertionError: the test's reader misses 'Before. close <o/r-x.y#12> after\n'
    E               assert 12 in []
    E                +  where [] = _closers('Before. close <o/r-x.y#12> after\n')

    tests/test_pull_request.py:397: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_no_closing_pair_survives_defusing[{k} <{r}>-#12]
    FAILED tests/test_pull_request.py::test_no_closing_pair_survives_defusing[{k} <{r}>-GH-12]
    FAILED tests/test_pull_request.py::test_no_closing_pair_survives_defusing[{k} <{r}>-o/r-x.y#12]
    3 failed, 134 passed in 38.52s

### Call 28

Command:
    cat > /tmp/532_c2.py <<'EOF'
    from pathlib import Path
    p = Path("scripts/trackers/github.py")
    t = p.read_text(encoding="utf-8")
    def sub(a, b):
        global t
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    sub(r'''r"(?:\\?[\s:*_~\[(<>]|<(?!https?:)[/!a-z][^<>]*>)+)"''', r'''r"(?:\\?[\s:*_~\[(<>]|<[/!a-z][^<>]*>)+)"''')
    sub(r'''(?:\#|gh-)''', '''(?:#|gh-)''')
    p.write_text(t, encoding="utf-8")
    p = Path("tests/test_pull_request.py")
    t = p.read_text(encoding="utf-8")
    sub(r'''re.sub(r"<(?!http)[^<>]*>|\\", "", body.lower())''', r'''re.sub(r"</?[a-z]+( [^<>]*)?>|\\", "", body.lower())''')
    sub('''"{k} <{r}>", ''', '''"{k} <{r}>", "{k} <{r}> {r}", ''')
    p.write_text(t, encoding="utf-8")
    EOF
    python3 /tmp/532_c2.py; uv run --group dev ruff format tests/test_pull_request.py scripts; uv run --group dev ruff check tests/test_pull_request.py scripts; uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "defusing or prose or still_closes" 2>&1 | tail -5; python3 - <<'EOF'
    import importlib.util,time,random
    s=importlib.util.spec_from_file_location("g","scripts/trackers/github.py");g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
    d=g.Tracker.defused
    for bad in ("fix "+"<>"*50000,"fix "+"<a"*50000,"fix"+" "*100000,"fix "*30000,"fix "+"a"*60000,"fix "+"a/"*30000,"fix "+"a:"*30000):
        t=time.time();d(bad);print(bad[:8],round(time.time()-t,2))
    random.seed(1)
    toks=["fix","closes","#12","GH-3","o/r#4","https://github.com/o/r/issues/5"," ","\n","*","_","`","<",">","<b>","[","]","(",")",":","\\","x"]
    for _ in range(200000):
        x="".join(random.choice(toks) for _ in range(8))
        y=d(x)
        if d(y)!=y: print("again",repr(x),repr(y),repr(d(y)));break
    EOF
Exit: 0
Output:
        |                                                                                                     ^^^^^^^^
    386 |     "```\n{k} {r}\n```", "a stray ` and {k} {r}", "- {k} {r}, {k} {r}.", "closes/{k} {r}",
    387 |     "<b>{k}</b> {r}", "{k} <b>{r}</b>", "{k} \\[{r}\\]", "{k} \\{r}",
        |

    Found 1 error.
    bringing up nodes...

    ........................................................................ [ 58%]
    ...................................................                      [100%]
    123 passed in 5.58s
    fix <><> 0.02
    fix <a<a 0.0
    fix      0.02
    fix fix  0.01
    fix aaaa 0.0
    fix a/a/ 0.0
    fix a:a: 0.0
    again '<closes <(closes_o/r#4' '<closes <(`closes_o/r#4`' '<closes <(`closes_`o/r#4``'
    [This command modified 2 files you've previously read: tests/test_pull_request.py, scripts/trackers/github.py. Call Read before editing.]

### Call 29

Command:
    cat > /tmp/532_c3.py <<'EOF'
    from pathlib import Path
    p = Path("scripts/trackers/github.py")
    t = p.read_text(encoding="utf-8")
    i = t.index("# A closing keyword with an issue reference right after"); j = t.index("# A workflow run's conclusions")
    t = t[:i] + r'''# An issue as GitHub reads one in text: its URL, `owner/repo#12`, `#12` or `GH-12`.
    REFERENCE = (
        r"\\?(?:(?:https?://)?[\w.:-]+/[\w.-]+/[\w.-]+/(?:issues|pull)/[0-9]+(?:[?#][\w=&%-]*)?"
        r"|[\w.-]+/[\w.-]+#[0-9]+|(?:#|gh-)[0-9]+)(?![a-z0-9])"
    )
    # One already in backticks, which `defused()` leaves alone, or a closing keyword, what stands after
    # it, and the reference right behind (532). Between them it takes white space, a colon, markdown's
    # marks and an HTML tag, and it errs towards a match: that costs a pair of backticks, where a miss
    # closes somebody's issue.
    CLOSING_PAIR_RE = re.compile(
        rf"`{REFERENCE}`"
        r"|((?<![a-z0-9])(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)(?![a-z0-9])"
        rf"(?:\\?[\s:*_~\[(<>]|<[/!a-z][^<>]*>)+)({REFERENCE})",
        re.I,
    )
    ''' + t[j:]
    a = '''        return CLOSING_PAIR_RE.sub(r"\\1`\\2`", text)
    '''
    assert t.count(a) == 1
    t = t.replace(a, '''        return CLOSING_PAIR_RE.sub(lambda m: f"{m[1]}`{m[2]}`" if m[1] else m[0], text)
    ''')
    p.write_text(t, encoding="utf-8")
    p = Path("tests/test_pull_request.py")
    t = p.read_text(encoding="utf-8")
    a = '''"{k} <{r}> {r}", "`{k} {r}`",
    '''
    assert t.count(a) == 1
    t = t.replace(a, '''"{k} <{r}> {r}",
        "`{k} {r}`",
    ''')
    p.write_text(t, encoding="utf-8")
    EOF
    python3 /tmp/532_c3.py; uv run --group dev ruff format tests/test_pull_request.py scripts; uv run --group dev ruff check tests/test_pull_request.py scripts; git diff scripts/trackers; cat > /tmp/532_fuzz.py <<'EOF'
    import importlib.util,time,random,re
    s=importlib.util.spec_from_file_location("g","scripts/trackers/github.py");g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
    d=g.Tracker.defused
    for bad in ("fix "+"<>"*50000,"fix "+"<a"*50000,"fix"+" "*100000,"fix "*30000,"fix "+"a"*60000,"fix "+"a/"*30000,"`"*60000,"`"+"a/"*30000, "`a"*30000):
        t=time.time();d(bad);print(bad[:8],round(time.time()-t,2))
    random.seed(1)
    toks=["fix","closes","#12","GH-3","o/r#4","https://github.com/o/r/issues/5"," ","\n","*","_","`","<",">","<b>","[","]","(",")",":","\\","x"]
    n=0
    for _ in range(300000):
        x="".join(random.choice(toks) for _ in range(8))
        y=d(x)
        if d(y)!=y:
            n+=1
            if n<6: print("again",repr(x),repr(y),repr(d(y)))
    print(n)
    EOF
    python3 /tmp/532_fuzz.py; uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "defusing or prose or still_closes" 2>&1 | tail -5
Exit: 0
Output:
    +
         def propose(self, change: dict) -> dict:
             """Open a pull request from the pushed `change["branch"]` into `change["base"]`, or bring
             the one already open from it up to date, then turn on auto-merge by rebase for the
    fix <><> 0.02
    fix <a<a 0.0
    fix      0.02
    fix fix  0.01
    fix aaaa 0.0
    fix a/a/ 0.0
    ```````` 0.01
    `a/a/a/a 0.0
    `a`a`a`a 0.01
    0
    bringing up nodes...

    ........................................................................ [ 58%]
    ...................................................                      [100%]
    123 passed in 8.32s
    [This command modified 2 files you've previously read: tests/test_pull_request.py, scripts/trackers/github.py. Call Read before editing.]

### Call 30

Command:
    cat > /tmp/532_c4.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pull_request.py")
    t = p.read_text(encoding="utf-8")
    a = '''    body = fake()["prs"][0]["body"]
        assert "fixes `#12`" in body and body.startswith("Closes #1\\n")
        _merge(tmp_path, remote, fake, branch)
        assert _states(fake) == {1: "CLOSED", 12: "OPEN"}
    '''
    assert t.count(a) == 1
    t = t.replace(a, '''    _merge(tmp_path, remote, fake, branch)
        assert _states(fake) == {1: "CLOSED", 12: "OPEN"}
        body = fake()["prs"][0]["body"]
        assert "fixes `#12`" in body and body.startswith("Closes #1\\n")
    ''')
    p.write_text(t, encoding="utf-8")
    EOF
    python3 /tmp/532_c4.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 31

Command:
    uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "defusing or prose or still_closes" 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | sort | uniq -c | sort -rn | cut -c1-170 | head -50
Exit: 0
Output:
       1 FAILED tests/test_pull_request.py::test_no_closing_pair_survives_defusing[_{k}_ {r}-GH-12]
       1 E       AssertionError: assert ['Closes #1',... '## Problem'] == ['Closes #1',... 'Closes #42']
       1 E       AssertionError: assert 'prefixes `#12`' == 'prefixes #12'
       1 E               AssertionError: Before. closes/close GH-12 after
       1 E               AssertionError: Before. close:GH-12 after
       1 E               AssertionError: Before. close: GH-12 after
       1 E               AssertionError: Before. close GH-12 after
       1 E               AssertionError: Before. close <GH-12> GH-12 after
       1 E               AssertionError: Before. close <GH-12> after
       1 E               AssertionError: Before. close <b>GH-12</b> after
       1 E               AssertionError: Before. close \GH-12 after
       1 E               AssertionError: Before. close \[GH-12\] after
       1 E               AssertionError: Before. close **GH-12** after
       1 E               AssertionError: Before. close [GH-12](https://example.com) after
       1 E               AssertionError: Before. close (GH-12) after
       1 E               AssertionError: Before. close :  GH-12 after
       1 E               AssertionError: Before. close _GH-12_ after
       1 E               AssertionError: Before. a stray ` and close GH-12 after
       1 E               AssertionError: Before. ~~close~~ GH-12 after
       1 E               AssertionError: Before. > close

### Call 32

Command:
    uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "prose_closes" 2>&1 | grep -E "^E  +(assert|Assert)|^FAILED|passed|failed" | cut -c1-170
Exit: 0
Output:
    E       AssertionError: assert {1: 'CLOSED', 12: 'CLOSED'} == {1: 'CLOSED', 12: 'OPEN'}
    E       AssertionError: assert {1: 'CLOSED', 12: 'CLOSED'} == {1: 'CLOSED', 12: 'OPEN'}
    FAILED tests/test_pull_request.py::test_the_prose_closes_nothing[intent.md-\nThis fixes #12, and\n**closes:** o/r#12.\n]
    FAILED tests/test_pull_request.py::test_the_prose_closes_nothing[findings.md-# Findings\n\n## F1. [nit] [correctness] It says it fixes #12\n\nEvidence: a.py:1\nClass: onl
    2 failed in 3.63s

### Call 33

Command:
    grep -n "^def frontmatter_list" -A 22 scripts/sdlc.py; cat > /tmp/532_t2.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pull_request.py")
    t = p.read_text(encoding="utf-8")
    anchor = '''@pytest.mark.parametrize("opened", [False, True])
    def test_a_change_pushed_and_never_recorded_as_proposed_can_be_dropped(
    '''
    assert t.count(anchor) == 1
    tests = '''def _run_printed(out: dict) -> None:
        """Run the one `git reset --keep` a refusal prints, as the person would."""
        (back,) = [part for part in " ".join(out["refusals"]).split("`") if "reset --keep" in part]
        subprocess.run(["sh", "-c", back], check=True, capture_output=True)


    @pytest.mark.parametrize("reworded", [False, True])
    def test_a_dropped_change_that_merged_keeps_what_was_shipped_since(
        tmp_path, fake, remote, capsys, monkeypatch, reworded
    ) -> None:
        """532 R5: proposed, shipped again, dropped, then the earlier head merged: the command goes back
        to before the drop, also one a second /sdlc:drop reworded, so the later commit is still the
        branch's; the next close lists it, and its own way on finishes the change and keeps it."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        fix = _more(tree)
        assert _dropped(root, tree, branch, capsys)[0] == 0
        if reworded:
            intent = tree / ".sdlc" / "work" / branch / "intent.md"
            text = intent.read_text(encoding="utf-8")
            intent.write_text(text.replace("went away", "moved"), encoding="utf-8")
            _git(tree, "commit", "-q", "-am", "Say why better")
        _merge(tmp_path, remote, fake, branch)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "isn't a drop" in " ".join(out["refusals"]), out
        _run_printed(out)
        assert _git(root, "rev-parse", branch) == fix
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "the fix" in " ".join(out["refusals"]) and tree.exists(), out
        _git(root, "branch", "kept", branch)
        _run_printed(out)
        assert _yes(root, "001", capsys, monkeypatch)[0] == 0 and not tree.exists()
        assert _git(root, "rev-parse", "kept") == fix


    def test_a_dropped_change_that_merged_is_put_back_and_finished(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """532 R6: not shipped again, the command leaves the branch at the commit that was proposed, and
        the next close finishes the change."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        proposed = _record(root)[branch]["commit"]
        assert _dropped(root, tree, branch, capsys)[0] == 0
        _merge(tmp_path, remote, fake, branch)
        _run_printed(_close(root, "001", capsys, monkeypatch)[1])
        assert _git(root, "rev-parse", branch) == proposed
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and not tree.exists() and _record(root) == {}, out


    def test_commits_after_the_drop_are_named_before_the_reset(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """532 R7: the reset would take them, so they are listed with the branch to keep them on, said
        before it; one in the change's own folder alone isn't work to keep."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        assert _dropped(root, tree, branch, capsys)[0] == 0
        (tree / ".sdlc" / "work" / branch / "notes.md").write_text("x\\n", encoding="utf-8")
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "a note of its own")
        (tree / "late.txt").write_text("x\\n", encoding="utf-8")
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "a late thought")
        late = _git(tree, "rev-parse", "HEAD")
        _merge(tmp_path, remote, fake, branch)
        _, out = _close(root, "001", capsys, monkeypatch)
        why = " ".join(out["refusals"])
        assert "a late thought" in why and "a note of its own" not in why, out
        assert why.index("a late thought") < why.index(f"git -C {tree} branch <name>")
        assert why.index("branch <name>") < why.index("reset --keep")
        _git(tree, "branch", "kept")
        _run_printed(out)
        assert _close(root, "001", capsys, monkeypatch)[0] == 0 and not tree.exists()
        assert _git(root, "rev-parse", "kept") == late


    def test_a_drop_never_committed_is_undone_in_the_file(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """532: with no commit to undo, no reset is printed: the edit to the intent is what to undo."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        _merge(tmp_path, remote, fake, branch)
        intent = tree / ".sdlc" / "work" / branch / "intent.md"
        text = intent.read_text(encoding="utf-8").replace("stage: shipped", "stage: dropped", 1)
        intent.write_text(text, encoding="utf-8")
        code, out = _close(root, "001", capsys, monkeypatch)
        why = " ".join(out["refusals"])
        assert code == 1 and "never committed" in why and "intent.md" in why, out
        assert "reset --keep" not in why


    '''
    t = t.replace(anchor, tests + anchor)

    anchor = '''def test_unrecorded_is_refused_when_it_would_lose_something(
    '''
    assert t.count(anchor) == 1
    tests = '''@pytest.mark.parametrize("stop", ["_pr_commit", "_save"])
    def test_unrecorded_finishes_after_a_refresh_that_stopped(
        tmp_path, fake, remote, capsys, monkeypatch, stop
    ) -> None:
        """532 R8: the branch rebased and the record still naming the commit before it, then the pushed
        head squashed: `--unrecorded` finishes on its first run, leaving no worktree, branch or
        record."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\\n"}, "Theirs")

        def killed(*args, **more):
            raise Stopped

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, stop, killed)
            with pytest.raises(Stopped):
                _close(root, "001", capsys, monkeypatch)
        assert _git(root, "rev-parse", branch) != _record(root)[branch]["commit"]
        _merge(tmp_path, remote, fake, branch, "squash")
        code, out = _yes(root, "001", capsys, monkeypatch, unrecorded=True)
        assert code == 0 and "delete branch" in out["done"], out
        assert not tree.exists() and branch not in _git(root, "branch", "--list")
        assert _record(root) == {}


    @pytest.mark.parametrize("after", ["_step_unrecorded", "_step_record_landing"])
    def test_a_commit_after_unrecorded_verified_is_never_lost(
        tmp_path, fake, remote, capsys, monkeypatch, after
    ) -> None:
        """532 R9: a commit that reaches the branch once it was checked: the branch isn't moved off it
        or deleted, and close says it stopped there."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        _merge(tmp_path, remote, fake, branch, "squash")
        whole, made = getattr(sdlc.closing, after), []

        def late(c):
            err = whole(c)
            made.append(_more(tree))
            return err

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, after, late)
            code, out = _yes(root, "001", capsys, monkeypatch, unrecorded=True)
        assert code == 1 and "delete branch failed" in " ".join(out["refusals"]), out
        assert _git(root, "rev-parse", branch) == made[0]


    '''
    t = t.replace(anchor, tests + anchor)
    p.write_text(t, encoding="utf-8")
    EOF
    python3 /tmp/532_t2.py; uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "dropped_change_that or after_the_drop or drop_never or unrecorded" 2>&1 | grep -E "^E  +|^FAILED|passed|failed" | cut -c1-330
Exit: 0
Output:
    E       AssertionError: assert 'cdf304a60817...0eec0c40239f6' == '3596c52e6f56...c97b561017d22'
    E
    E         - 3596c52e6f56009c51b1ebf382ec97b561017d22
    E         + cdf304a60817f504c7b4aba1a280eec0c40239f6
    E       AssertionError: assert '1fe7524809d0...7fdfd2a775723' == 'c1c322cf3b53...69895bdaaec58'
    E
    E         - c1c322cf3b53d47925b628fe3bc69895bdaaec58
    E         + 1fe7524809d02267beae37c73267fdfd2a775723
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...on/pytest-4626/popen-gw0/test_commits_after_the_drop_ar0/repo/.claude/worktrees/001-thing, then
    E       assert ('a late thought' in "its pull request merged, so 001-thing landed and isn't a drop: undo it with `git reset --keep add3ba49f0` in /private...jafaeldon/pytest-4626/popen-gw0/test_commits_after_the_drop_ar0/repo/.claude/worktr
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...on/pytest-4626/popen-gw0/test_a_drop_never_committed_is0/repo/.claude/worktrees/001-thing, then
    E       assert (1 == 1 and 'never committed' in "its pull request merged, so 001-thing landed and isn't a drop: undo it with `git reset --keep e53ce8c809` in /private...jafaeldon/pytest-4626/popen-gw0/test_a_drop_never_committed_is0/repo/.c
    FAILED tests/test_pull_request.py::test_unrecorded_finishes_after_a_refresh_that_stopped[_pr_commit]
    FAILED tests/test_pull_request.py::test_unrecorded_finishes_after_a_refresh_that_stopped[_save]
    FAILED tests/test_pull_request.py::test_a_dropped_change_that_merged_keeps_what_was_shipped_since[False]
    FAILED tests/test_pull_request.py::test_a_dropped_change_that_merged_keeps_what_was_shipped_since[True]
    FAILED tests/test_pull_request.py::test_a_dropped_change_that_merged_is_put_back_and_finished
    FAILED tests/test_pull_request.py::test_commits_after_the_drop_are_named_before_the_reset
    FAILED tests/test_pull_request.py::test_a_drop_never_committed_is_undone_in_the_file
    7 failed, 7 passed in 31.85s

### Call 34

Command:
    cat > /tmp/532_c5.py <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text(encoding="utf-8")
    def sub(a, b, n=1):
        global t
        assert t.count(a) == n, (t.count(a), a)
        t = t.replace(a, b)
    sub('''    landed = (f"its pull request merged, so {c.branch} landed and isn't a drop: undo it with `git "
                  f"reset --keep {entry.get('commit', '')[:10]}` in {c.tree}, then /sdlc:close "
                  f"{_number(c)}")  # fmt: skip
        if said == "merged":
            return _refuse(c, landed)
    ''', '''    if said == "merged":
            return _refuse(c, _landed_drop(c))
    ''')
    sub('''                return _refuse(c, landed)
    ''', '''                return _refuse(c, _landed_drop(c))
    ''')
    sub('''def _close_dropped(c: _Close) -> int:
    ''', '''def _landed_drop(c: _Close) -> str:
        """The refusal for a dropped change whose pull request merged, with the command that undoes the
        drop: back to the parent of the commit that recorded it, the first one when a second /sdlc:drop
        reworded it, never to the commit proposed. The branch then holds everything shipped, and
        `_unmerged()` compares that with what merged. A commit made since the drop would go with it, so
        each that isn't the change's folder alone is listed, to be kept first."""
        main, branch = c.main, c.branch
        folder = f"{sdlc.work_rel(main)}/{branch}"
        intent = f"{folder}/intent.md"
        drop = None
        for sha in (sdlc._git(main, "log", "--format=%H", branch, "--", intent) or "").splitlines():
            text = sdlc._git(main, "show", f"{sha}:{intent}") or ""
            if sdlc.frontmatter_list(text, "stage") != ["dropped"]:
                break
            drop = sha
        landed = f"its pull request merged, so {branch} landed and isn't a drop: "
        again = f"then /sdlc:close {_number(c)}"
        if drop is None:
            return (
                f"{landed}the drop was never committed, so undo the edit to {intent} in {c.tree}, "
                f"{again}"
            )
        undo = f"`git -C {c.tree} reset --keep {sdlc._git(main, 'rev-parse', f'{drop}^')}`, {again}"
        since = sdlc._git(
            main, "log", "--format=%h %s", f"{drop}..{branch}", "--", ".", f":(exclude){folder}"
        )
        if not since:
            return f"{landed}undo it with {undo}"
        return (
            f"{landed}undoing it takes the commits made since: {'; '.join(since.splitlines())}. Keep "
            f"them on a branch of their own first (`git -C {c.tree} branch <name>`), then undo it with "
            f"{undo}"
        )


    def _close_dropped(c: _Close) -> int:
    ''')
    sub('''        self.asked: str | None = None  # `--approved`: the commands its question named, a key
    ''', '''        self.asked: str | None = None  # `--approved`: the commands its question named, a key
            self.verified: str | None = None  # the branch's tip `--unrecorded` checked, at `verify`
    ''')
    sub('''        # A squash holds none of the change's own commits, so `branch -d` would refuse them as
            # unmerged: the branch goes to the commit that carries their files, checked at `verify`.
            sdlc._git(main, "update-ref", f"refs/heads/{branch}", c.answer["sha"], c.entry["commit"])
    ''', '''        # A squash holds none of the change's own commits, so `branch -d` would refuse them as
            # unmerged: the branch goes to the commit that carries their files, from the tip checked at
            # `verify` alone. That is the branch's own, which a stopped refresh leaves ahead of the
            # record's; one a commit has reached since is neither moved nor deleted.
            sdlc._git(main, "update-ref", f"refs/heads/{branch}", c.answer["sha"], c.verified)
    ''')
    sub('''    entry, sha = c.entry, c.answer.get("sha")
        if left := _unmerged(c):
    ''', '''    entry, sha = c.entry, c.answer.get("sha")
        # Before the checks: a commit made while they run is one they may not have seen.
        c.verified = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}")
        if left := _unmerged(c):
    ''')
    p.write_text(t, encoding="utf-8")
    EOF
    python3 /tmp/532_c5.py; uv run --group dev ruff format scripts tests/test_pull_request.py; uv run --group dev ruff check scripts tests/test_pull_request.py; uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "drop or unrecorded" 2>&1 | grep -E "^E  +|^FAILED|passed|failed" | cut -c1-330
Exit: 0
Output:
    13 files left unchanged
    All checks passed!
    20 passed in 49.46s
    [This command modified 1 file you've previously read: scripts/closing.py. Call Read before editing.]

### Call 35

Command:
    uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "keeps_what_was or after_the_drop or unrecorded_finishes" 2>&1 | grep -E "^E  +|^FAILED|passed|failed" | cut -c1-250
Exit: 0
Output:
    E       assert (1 == 0)
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...un \'git branch -D 001-thing\'
    E         hint: Disable this message with "git config set advice.forceDeleteBranch false"'], ...}
    E       assert (1 == 0)
    E       AssertionError: assert 'b4da7c6b0897...e3c7dc9c116da' == '31ee9672a207...2747e4b815fb6'
    E
    E         - 31ee9672a20798d1c5d6cc712242747e4b815fb6
    E         + b4da7c6b089756f10c87f10d351e3c7dc9c116da
    E       AssertionError: assert 'a567d1c15cef...1c18c44cb0345' == '1e032b52aa40...62de447013481'
    E
    E         - 1e032b52aa404145e1abd4a947962de447013481
    E         + a567d1c15cef196fc10f96f49e61c18c44cb0345
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...0/repo/.claude/worktrees/001-thing reset --keep 44e85956cc71bc905f5d86e18ce3f2ab50a947e5`, then
    E       assert ('a late thought' in "its pull request merged, so 001-thing landed and isn't a drop: undo it with `git -C /private/var/folders/9f/0hvxdcbs0...drop_ar0/repo/.claude/worktrees/001-thing reset --keep 44e85956cc71bc905f5d86e18ce3
    FAILED tests/test_pull_request.py::test_unrecorded_finishes_after_a_refresh_that_stopped[_pr_commit]
    FAILED tests/test_pull_request.py::test_unrecorded_finishes_after_a_refresh_that_stopped[_save]
    FAILED tests/test_pull_request.py::test_a_dropped_change_that_merged_keeps_what_was_shipped_since[False]
    FAILED tests/test_pull_request.py::test_a_dropped_change_that_merged_keeps_what_was_shipped_since[True]
    FAILED tests/test_pull_request.py::test_commits_after_the_drop_are_named_before_the_reset
    5 failed in 12.29s

### Call 36

Command:
    uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "put_back_and or after_unrecorded_verified" 2>&1 | grep -E "^E  +|^FAILED|passed|failed" | cut -c1-250
Exit: 0
Output:
    >       assert code == 1 and "delete branch failed" in " ".join(out["refusals"]), out
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...unrecorded0/repo', 'archive': {'target': 'github', 'location': 'https://github.com/o/r/issues/1
    E       assert (0 == 1)
    >       assert code == 1 and "delete branch failed" in " ".join(out["refusals"]), out
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...unrecorded1/repo', 'archive': {'target': 'github', 'location': 'https://github.com/o/r/issues/1
    E       assert (0 == 1)
    E       AssertionError: assert '559a5240c1d8...2a0a1c3197641' == 'f15bd6b28c27...30582f751eb04'
    E
    E         - f15bd6b28c27b467aece866ee9430582f751eb04
    E         + 559a5240c1d84adfc19989671db2a0a1c3197641
    FAILED tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost[_step_unrecorded]
    FAILED tests/test_pull_request.py::test_a_commit_after_unrecorded_verified_is_never_lost[_step_record_landing]
    FAILED tests/test_pull_request.py::test_a_dropped_change_that_merged_is_put_back_and_finished
    3 failed in 7.02s

### Call 37

Command:
    uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "drop or unrecorded or never_lost" 2>&1 | tail -3; tail -12 scripts/sdlc.py; grep -n "^import\|^from" scripts/metrics.py
Exit: 0
Output:
        except UsageError as e:
            ap.error(str(e))


    if __name__ == "__main__":
        raise SystemExit(main())
    176:from before 359 carries the five but `idle_pool` and `idle_memory`. When reading the records for
    192:from history; a failure leaves it out and `Sdlc-Coverage` gains ` runtime=failed`. A `Close`
    229:from the operating system's accounting, `getrusage(RUSAGE_CHILDREN)`. `Sdlc-Use: <step> runs=<n>
    253:from the machine close runs on: that machine stands for the change's, since every timed record
    268:from __future__ import annotations
    270:import difflib
    271:import hashlib
    272:import json
    273:import re
    274:import shlex
    275:import statistics
    276:from collections import Counter
    277:from datetime import datetime, timedelta
    278:from pathlib import Path

### Call 38

Command:
    cat > /tmp/532_t3.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_adoption.py")
    t = p.read_text(encoding="utf-8")
    a = '''import intents
    import pytest
    from uv_run import uv_script as _uv
    '''
    assert t.count(a) == 1
    t = t.replace(a, '''import intents
    import pytest
    import test_pull_request as pr
    from uv_run import uv_script as _uv
    ''')
    anchor = '''def test_a_host_hears_what_an_update_changed_and_can_take_setup_out(tmp_path: Path) -> None:
    '''
    assert t.count(anchor) == 1
    tests = '''# Landing through a pull request: test_pull_request.py's fake GitHub, and the remote it merges in.
    fake, remote = pr.fake, pr.remote

    # Each run of the plugin's own script says which handoff started it, and with what, once asked to.
    HANDED = """

    import os as _os
    import sys as _sys

    if _os.environ.get("HANDED"):
        with open(_os.environ["HANDED"], "a", encoding="utf-8") as _f:
            _f.write(json.dumps([_os.environ.get("SDLC_CLOSE_RAN"), *_sys.argv[1:]]) + "\\\\n")
    """


    def _own_repo(tmp_path: Path, config: str) -> tuple[Path, Path]:
        """The plugin's own repo, landing through pull requests, its base branch on the remote; and the
        script of another copy, older than what it holds, to start a close from."""
        stale = _plugin_copy(tmp_path / "cache") / "scripts" / "sdlc.py"
        root = _plugin_copy(tmp_path / "plugin")
        metrics = root / "scripts" / "metrics.py"
        metrics.write_text(metrics.read_text(encoding="utf-8") + HANDED, encoding="utf-8")
        (root / ".gitignore").write_text(".claude/worktrees/\\n__pycache__/\\n", encoding="utf-8")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "the plugin")
        bare = pr._bare(tmp_path)
        bare.parent.mkdir(parents=True)
        _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
        _git(root, "remote", "add", "origin", str(bare))
        _git(root, "push", "-q", "origin", "main")
        return root, stale


    def _ship_own(root: Path, edit) -> tuple[Path, str]:
        """A change of the plugin's own, `edit` made in its worktree, shipped and committed there."""
        script = root / "scripts" / "sdlc.py"
        made = _by(script, root, "new", "thing", "--worktree")
        assert made.returncode == 0, made.stdout + made.stderr
        tree = root / ".claude" / "worktrees" / "001-thing"
        intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
        text = intents.written(intent.read_text(encoding="utf-8"))
        intent.write_text(text.replace("impact:\\n", "impact: none\\n", 1), encoding="utf-8")
        edit(tree)
        shipped = _by(script, tree, "ship", "001")
        assert shipped.returncode == 0, shipped.stdout + shipped.stderr
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", f"ship {tree.name}")
        return tree, tree.name


    def _closed_by(stale: Path, root: Path, *flags: str) -> tuple[dict, list[list]]:
        """A close of change 001 started from the `stale` copy: its report, and the arguments each
        script it was handed to was given, after which handoff that was."""
        log = root.parent / "handed.jsonl"
        log.unlink(missing_ok=True)
        ran = _by(stale, root, "close", "001", *flags, env={"HANDED": str(log)})
        assert ran.returncode == 0, ran.stdout + ran.stderr
        return json.loads(ran.stdout), [json.loads(s) for s in log.read_text("utf-8").splitlines()]


    @pytest.mark.skipif(os.name == "nt", reason="the fake gh is a shebang script, as test_archive's")
    def test_the_plugins_own_pull_request_is_proposed_through_both_handoffs(
        tmp_path: Path, fake, remote
    ) -> None:
        """532 R10: started from another copy, a close that proposes is main's script's, then, once the
        base branch has brought a teammate's edit to scripts/, that code's, which writes the `Close`:
        one pull request, one `Close` commit."""
        root, stale = _own_repo(tmp_path, pr.PR)
        _, branch = _ship_own(root, lambda t: (t / "templates" / "x.md").write_text("x\\n", "utf-8"))
        clone = pr._teammate(tmp_path, remote)
        _probe(clone, "theirs")
        _git(clone, "commit", "-q", "-am", "Theirs")
        _git(clone, "push", "-q", "origin", "main")
        out, handed = _closed_by(stale, root)
        assert (out["ran"], out["state"]) == ("merged code", "proposed"), out
        assert handed == [["home", "close", "001"], ["merged", "close", branch]]
        assert len(fake()["prs"]) == 1 and out["pr"]["number"] == fake()["prs"][0]["number"]
        assert pr._line(remote, branch) == [f"Close {branch}", f"ship {branch}", "Theirs", "the plugin"]
        assert "Sdlc-Probe: theirs" in _git(remote, "show", "-s", "--format=%B", branch)


    @pytest.mark.skipif(os.name == "nt", reason="the fake gh is a shebang script, as test_archive's")
    @pytest.mark.parametrize("how", ["rebase", "squash"])
    def test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs(
        tmp_path: Path, fake, remote, how
    ) -> None:
        """532 R11: a merged change to scripts/ is finished by main's script and then by its own code.
        Squashed, with a deploy nobody was asked about yet: `--unrecorded` and the yes's `--approved`
        reach each script, which refuses without them, and the deploy runs once."""
        deploy = '[commands]\\nland_deploy = "echo {id} >> deployed"\\n' if how == "squash" else ""
        root, stale = _own_repo(tmp_path, pr.PR + deploy)
        tree, branch = _ship_own(root, lambda t: _probe(t, "merged"))
        out, handed = _closed_by(stale, root)
        assert (out["ran"], out["state"]) == ("main's code", "proposed"), out
        sha = pr._merge(tmp_path, remote, fake, branch, how)
        flags = []
        if how == "squash":
            shown, _ = _closed_by(stale, root, "--unrecorded", "--check")
            flags = ["--unrecorded", "--approved", shown["approves"]]
        out, handed = _closed_by(stale, root, *flags)
        assert out["ran"] == "merged code" and out["state"] == "merged", out
        assert handed == [["home", "close", "001", *flags], ["merged", "close", branch, *flags]]
        assert _git(root, "rev-parse", "main") == sha == _git(remote, "rev-parse", "main")
        assert not tree.exists() and branch not in _git(root, "branch", "--list")
        assert pr._record(root) == {} and ("unrecorded" in out) == (how == "squash")
        deployed = root / "deployed"
        assert (deployed.read_text("utf-8") if deployed.exists() else "") == ("001\\n" if deploy else "")


    '''
    t = t.replace(anchor, tests + anchor)
    p.write_text(t, encoding="utf-8")
    EOF
    python3 /tmp/532_t3.py; uv run --group dev ruff format tests/test_adoption.py; uv run --group dev ruff check tests/test_adoption.py; uv run --group dev pytest -q -n 1 tests/test_adoption.py -k "handoffs" 2>&1 | grep -E "^E  +|^FAILED|passed|failed|rror" | cut -c1-900
Exit: 0
Output:
    1 file left unchanged
    All checks passed!
    E       AssertionError: ⚠  untracked outside the change's folder: templates/x.md. Name each with --add PATH to commit it with the change, or --leave PATH to keep it out, and re-run. Not stamping.
    E
    E       assert 1 == 0
    E        +  where 1 = CompletedProcess(args=['uv', 'run', '--quiet', '--script', '<tmp>/p.... Name each with --add PATH to commit it with the change, or --leave PATH to keep it out, and re-
    tests/test_adoption.py:796: AssertionError
    FAILED tests/test_adoption.py::test_the_plugins_own_pull_request_is_proposed_through_both_handoffs
    1 failed, 2 passed in 15.33s
    [This command modified 1 file you've previously read: tests/test_adoption.py. Call Read before editing.]

### Call 39

Command:
    cat > /tmp/532_t4.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_adoption.py")
    t = p.read_text(encoding="utf-8")
    a = '''    _, branch = _ship_own(root, lambda t: (t / "templates" / "x.md").write_text("x\\n", "utf-8"))
    '''
    assert t.count(a) == 1
    t = t.replace(a, '''    ignored = ".claude/worktrees/\\n__pycache__/\\n*.log\\n"
        _, branch = _ship_own(root, lambda t: (t / ".gitignore").write_text(ignored, "utf-8"))
    ''')
    p.write_text(t, encoding="utf-8")
    EOF
    python3 /tmp/532_t4.py; uv run --group dev ruff check tests/test_adoption.py; uv run --group dev pytest -q -n 1 tests/test_adoption.py -k "handoffs" 2>&1 | grep -E "^E  +|^FAILED|passed|failed|rror" | cut -c1-900; sed -n 2016,2022p scripts/closing.py; sed -n 1334,1348p scripts/closing.py
Exit: 0
Output:
    def _same_run(c: _Close) -> list[str]:
        """This run's arguments, for the script it hands the rest to."""
        return [
            c.branch, *(["--unrecorded"] if c.tidy else []),
        with the lock free, as a close that isn't handed off does. Both variables are cleared here
        before any other process starts.

        A branch carrying another change's commits (`_carries_others()`: a train that stopped part
        way leaves one stacked) is refused before anything is written: its fast-forward would put the
        other change on the base branch with no `Close`.

        With `[git] land = "pr"` on the base branch, or a change already proposed, it goes through a
        pull request instead (`_close_pr()`); `unrecorded` and `approved` are that way's flags."""
        # Before `main_root()`'s own git: no process this close starts carries either variable.
        held = os.environ.pop(LOCK_HELD_ENV, None)
        token = <redacted>, None)
        main = sdlc.main_root(root)
        _inherit_lock(main, held, release=token)
        own = sdlc._own_repo(main)

### Call 40

Command:
    grep -n 'c.asked\] if c.asked else \[\]\|return _handoff(main, _same_run(c), "merged", report)$\|argv += \["--unrecorded"\]' scripts/closing.py; sed -n 2726,2738p scripts/closing.py
Exit: 0
Output:
    1351:        argv += ["--unrecorded"] if unrecorded else []
    2023:        *(["--approved", c.asked] if c.asked else []),
    2724:        return _handoff(main, _same_run(c), "merged", report)
            if err := _make_proposal(c, again):
                return _refuse(c, err)
        entry = c.entry
        if c.remote_branch != entry["close"]:
            err = _push_change(
                main, c.remote, c.branch, entry["close"], c.remote_branch, c.trunk
            )  # fmt: skip
            if err:
                arrived = _foreign_commits(c)
                return _refuse(c, f"pushing {c.branch} failed: {err}. Nothing is lost: close again "
                                  "once the cause is fixed", *arrived)  # fmt: skip
            report["done"].append("push branch")
        if err := _save(c, pushed=entry["close"]):

### Call 41

Command:
    uv run --group dev pytest -q -n 1 tests/test_adoption.py -k "handoffs" 2>&1 | grep -E "^E  +|^FAILED|passed|failed|rror" | cut -c1-500
Exit: 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...en-gw0/test_the_plugins_own_pull_requ0/plugin', 'archive': {'target': 'github', 'location': Non
    E       assert ("main's code", 'proposed') == ('merged code', 'proposed')
    E
    E         At index 0 diff: "main's code" != 'merged code'
    E         Use -v to get more diff
    tests/test_adoption.py:827: AssertionError
    E       AssertionError: assert [['home', 'cl...-unrecorded']] == [['home', 'cl...6d30081f9ec']]
    E
    E         At index 1 diff: ['merged', 'close', '001-thing', '--unrecorded'] != ['merged', 'close', '001-thing', '--unrecorded', '--approved', 'f925e6d30081f9ec']
    E         Use -v to get more diff
    tests/test_adoption.py:854: AssertionError
    FAILED tests/test_adoption.py::test_the_plugins_own_pull_request_is_proposed_through_both_handoffs
    FAILED tests/test_adoption.py::test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs[squash]
    2 failed, 1 passed in 18.77s

### Call 42

Command:
    uv run --group dev pytest -q -n 1 tests/test_adoption.py -k "handoffs" 2>&1 | grep -E "^E  +|^FAILED|passed|failed|rror" | cut -c1-900
Exit: 0
Output:
    E           "kind": "shipped",
    E           "land": "pr",
    E           "state": "merged",
    E           "pr": {
    E             "number": 1001,
    E             "url": "https://github.com/o/r/pull/1001",
    E             "approvals": 0,
    E             "checks": "none",
    E             "mergeable": "mergeable",
    E             "auto_merge": true,
    E             "why": null
    E           },
    E           "ran": "main's code"
    E         }
    E
    E       assert 1 == 0
    E        +  where 1 = CompletedProcess(args=['uv', 'run', '--quiet', '--script', '<tmp>/p...   "mergeable": "mergeable",\n    "auto_merge": true,\n    "why": null\n  },\n  "ran": "main\'s c
    tests/test_adoption.py:808: AssertionError
    FAILED tests/test_adoption.py::test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs[squash]
    1 failed, 2 passed in 16.84s

### Call 43

Command:
    cat > /tmp/532_t5.py <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8")
    edit("tests/test_adoption.py", ('''    Squashed, with a deploy nobody was asked about yet: `--unrecorded` and the yes's `--approved`
        reach each script, which refuses without them, and the deploy runs once."""
    ''', '''    Squashed, with a deploy nobody was asked about yet: `--unrecorded` and the yes's `--approved`
        reach each script, and the deploy runs once. The arguments are compared, not only the end: the
        second script would find the yes in the record the first one wrote, with the flag lost."""
    '''))
    edit("tests/conftest.py", ('''"mergeCommitAllowed": False, "autoMergeAllowed": True}
    ''', '''"mergeCommitAllowed": False, "autoMergeAllowed": True,
                       "deleteBranchOnMerge": True}
    '''))
    edit("tests/test_pull_request.py",
    ('''    allows = {"rebase": True, "squash": True, "merge": False, "auto_merge": True}
    ''', '''    allows = {"rebase": True, "squash": True, "merge": False, "auto_merge": True,
                  "delete_branch": True}  # fmt: skip
    '''),
    ('''ADVICE = ["auto-merge", "squash merging off", "merge commits off", "land_deploy"]
    ''', '''ADVICE = ["auto-merge", "squash merging off", "merge commits off", "merged branches deleted",
              "land_deploy"]  # fmt: skip
    '''),
    ('''    """R29: every line of Design's list, all met, exit 0, with nothing changed here or there."""
    ''', '''    """R29: every line of Design's list, all met, exit 0, with nothing changed here or there; and
        GitHub asked once, for all it is asked (532 R14)."""
    '''),
    ('''    assert {tuple(c[:2]) for c in fake()["calls"]} == {("api", "graphql")}
    ''', '''    assert [c[:2] for c in fake()["calls"]] == [["api", "graphql"]]
    '''),
    ('''                     "mergeCommitAllowed": True})  # fmt: skip
    ''', '''                     "mergeCommitAllowed": True, "deleteBranchOnMerge": False})  # fmt: skip
    '''),
    ('''== ["unmet"] * 3 + ["unknown"]
    ''', '''== ["unmet"] * 4 + ["unknown"]
        # 532 R13: the branch it leaves behind, by the setting's own name.
        assert "Automatically delete head branches" in by_name["merged branches deleted"]["do"]
    '''),
    ('''    assert by_name["gh signed in"]["state"] == "unknown" and "boom" in by_name["auto-merge"]["do"]
    ''', '''    assert by_name["gh signed in"]["state"] == "unknown" and "boom" in by_name["auto-merge"]["do"]
        left = by_name["merged branches deleted"]
        assert left["state"] == "unknown" and "boom" in left["do"], "532 R13"
    '''))
    EOF
    python3 /tmp/532_t5.py; uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "pr_check or proposal_of_none" 2>&1 | grep -E "^E  +(Ass|ass|Key)|^FAILED|passed|failed" | cut -c1-300
Exit: 0
Output:
    E       AssertionError: assert {'rebase': Tr...e': True, ...} == {'rebase': Tr...e': True, ...}
    E       AssertionError: assert ['auto-merge'...'land_deploy'] == ['auto-merge'...'land_deploy']
    E       KeyError: 'merged branches deleted'
    E       KeyError: 'merged branches deleted'
    FAILED tests/test_pull_request.py::test_proposal_of_none_says_what_the_repo_allows
    FAILED tests/test_pull_request.py::test_pr_check_on_a_repo_that_is_ready - As...
    FAILED tests/test_pull_request.py::test_pr_check_s_advice_never_fails_it - Ke...
    FAILED tests/test_pull_request.py::test_pr_check_says_what_it_couldn_t_read
    4 failed, 10 passed in 5.76s

### Call 44

Command:
    cat > /tmp/532_c6.py <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8")
    edit("scripts/trackers/github.py",
    ('''    "merge": "mergeCommitAllowed", "auto_merge": "autoMergeAllowed",
    }''', '''    "merge": "mergeCommitAllowed", "auto_merge": "autoMergeAllowed",
        "delete_branch": "deleteBranchOnMerge",
    }'''),
    ('''        branch's tip and `sha` the commit it merged as; `auto_merge` is on only by rebase. With
            `ref` None, what the repo allows instead: `{rebase, squash, merge, auto_merge, why}`, each
            None when it can't be read."""
    ''', '''        branch's tip and `sha` the commit it merged as; `auto_merge` is on only by rebase. With
            `ref` None, what the repo allows instead: `{rebase, squash, merge, auto_merge,
            delete_branch, signed_in, why}`, each None when it can't be read; `delete_branch` is
            whether GitHub deletes a merged branch itself."""
    '''))
    edit("scripts/closing.py",
    ('''    advice = [
    ''', '''    delete = f'turn on "Automatically delete head branches" {settings}: close leaves them there'
        deletes = allows.get("delete_branch")
        advice = [
    '''),
    ('''        _found("merge commits off", ways["merge"], unread if ways["merge"] is None else off),
    ''', '''        _found("merge commits off", ways["merge"], unread if ways["merge"] is None else off),
            _found("merged branches deleted", deletes, unread if deletes is None else delete),
    '''))
    EOF
    python3 /tmp/532_c6.py; uv run --group dev ruff format scripts tests; uv run --group dev ruff check scripts tests; uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "pr_check or proposal_of_none" 2>&1 | tail -3
Exit: 0
Output:
    200 files left unchanged
    All checks passed!

    ..............                                                           [100%]
    14 passed in 5.51s
    [This command modified 2 files you've previously read: scripts/closing.py, scripts/trackers/github.py. Call Read before editing.]

### Call 45

Command:
    grep -n 'deletes = allows\|allows = found.proposal(None) if\|for p in required) else 0' scripts/closing.py; git diff --stat
Exit: 0
Output:
    3285:    allows = found.proposal(None) if opens and not away else {}
    3327:    deletes = allows.get("delete_branch")
    3336:    return 1 if any(p["state"] == "unmet" for p in required) else 0
     scripts/closing.py         |  62 ++++++++--
     scripts/trackers/github.py |  30 ++++-
     tests/conftest.py          |   3 +-
     tests/test_adoption.py     | 115 ++++++++++++++++++
     tests/test_pull_request.py | 291 +++++++++++++++++++++++++++++++++++++++++++--
     5 files changed, 481 insertions(+), 20 deletions(-)

### Call 46

Command:
    uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "pr_check" 2>&1 | grep -E "^E  +(Ass|ass|Key)|^FAILED|passed|failed" | cut -c1-300
Exit: 0
Output:
    E       AssertionError: assert [['api', 'gra...', 'graphql']] == [['api', 'graphql']]
    E       AssertionError: assert ['unmet', 'un...n', 'unknown'] == ['unmet', 'un...t', 'unknown']
    FAILED tests/test_pull_request.py::test_pr_check_on_a_repo_that_is_ready - As...
    FAILED tests/test_pull_request.py::test_pr_check_s_advice_never_fails_it - As...
    2 failed, 11 passed in 5.77s

### Call 47

Command:
    uv run --group dev pytest -q -n 1 tests/test_pull_request.py -k "pr_check" 2>&1 | grep -E "^E  +(Ass|ass|Key)|^FAILED|passed|failed" | cut -c1-300
Exit: 0
Output:
    E       assert 1 == 0
    FAILED tests/test_pull_request.py::test_pr_check_s_advice_never_fails_it - as...
    1 failed, 12 passed in 15.04s

### Call 48

Command:
    cat > /tmp/532_t6.py <<'EOF'
    import textwrap
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8")
    edit("tests/test_skills.py",
    ('''    assert "`question`" in side and "`asks`" in side


    ''', '''    assert "`question`" in side and "`asks`" in side
        # 532 R12: each run after a yes carries what the yes named, or a deploy it named is refused.
        step3 = side.split("## Step 3")[1].split("## Step 4")[0]
        script = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN>'
        assert [c for c in step3.splitlines() if c.startswith("uv run")] == [
            f"{script} --approved <approves>",
            f"{script} --unrecorded --approved <approves>",
        ]


    '''),
    ('''def test_setup_s_skill_stays_under_its_budget() -> None:
    ''', '''def test_setup_never_allows_pr_check() -> None:
        """532 R16: setup only names `pr-check`, which reads the network: no rule of its own, or of the
        ones it proposes for every session, runs it unasked."""
        assert not [r for r in _bash_rules(BY_ID["sdlc:setup"]) if "pr-check" in r]
        assert not [r for r in sdlc.ALLOW_RULES if "pr-check" in r]


    def test_setup_s_skill_stays_under_its_budget() -> None:
    '''))
    def w(s): return "\n".join(textwrap.wrap(" ".join(s.split()), 100, break_long_words=False, break_on_hyphens=False)) + "\n"
    edit("skills/setup/SKILL.md",
    ('''**With `complete` true and no argument, say the repo is set up, list `unset` as the commands a
    repo usually sets, and stop.** Nothing to write is a finished setup, and nothing below
    applies, but for one line: with `uncommitted` not empty, end with Step 6's refresh commit for those
    paths.
    ''', w('''**With `complete` true and no argument, say the repo is set up, list `unset` as the commands a
    repo usually sets, and stop.** Nothing to write is a finished setup, and nothing below applies, but for
    two lines: with `git.land` `pr`, say changes land through pull requests (`[git] land = "pr"`) and offer
    `sdlc.py pr-check`, as Step 6 does; with `uncommitted` not empty, end with its refresh commit for those paths.''')),
    ('''Start with the three profile answers and what each decided: which optional docs were drafted or
    left out, and how changes are numbered and archived. Then the attribution answer, when Step 2
    asked it, and what it wrote. Then each item and what became of it, what was left at its default
    and why, and anything the human still has to do (a `<` line left in a doc, `gh auth login`);
    after a refresh or a reset, what was taken and what was left in `report` and why. End with the
    commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit for the
    human to run instead, naming exactly the paths written, `.sdlc/setup.json` among them:
    ''', w('''Start with the three profile answers and what each decided: which optional docs were drafted or
    left out, and how changes are numbered and archived. Then the attribution answer, when Step 2
    asked it, and what it wrote. Then each item and what became of it, what was left at its default
    and why, and anything the human still has to do (a `<` line left in a doc, `gh auth login`);
    after a refresh or a reset, what was taken and what was left in `report` and why. With `archive.target` `github`,
    one line more: a base branch that takes changes only by pull request can set `[git] land = "pr"`, and
    `sdlc.py pr-check` lists what the repo needs first. Offer it, and run it only if the human asks. End with the
    commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit for the
    human to run instead, naming exactly the paths written, `.sdlc/setup.json` among them:''')),
    )
    EOF
    python3 /tmp/532_t6.py; wc -l skills/setup/SKILL.md; git diff skills | cat; sed -n 1,30p skills/setup/SKILL.md | head -5 >/dev/null
Exit: 0
Output:
    -Start with the three profile answers and what each decided: which optional docs were drafted or
    -left out, and how changes are numbered and archived. Then the attribution answer, when Step 2
    -asked it, and what it wrote. Then each item and what became of it, what was left at its default
    -and why, and anything the human still has to do (a `<` line left in a doc, `gh auth login`);
    -after a refresh or a reset, what was taken and what was left in `report` and why. End with the
    -commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit for the
    -human to run instead, naming exactly the paths written, `.sdlc/setup.json` among them:
    +Start with the three profile answers and what each decided: which optional docs were drafted or left
    +out, and how changes are numbered and archived. Then the attribution answer, when Step 2 asked it,
    +and what it wrote. Then each item and what became of it, what was left at its default and why, and
    +anything the human still has to do (a `<` line left in a doc, `gh auth login`); after a refresh or a
    +reset, what was taken and what was left in `report` and why. With `archive.target` `github`, one
    +line more: a base branch that takes changes only by pull request can set `[git] land = "pr"`, and
    +`sdlc.py pr-check` lists what the repo needs first. Offer it, and run it only if the human asks. End
    +with the commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit
    +for the human to run instead, naming exactly the paths written, `.sdlc/setup.json` among them:

     ```
     git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"

### Call 49

Command:
    python3 - <<'EOF'
    import textwrap,re
    t=open("skills/setup/SKILL.md").read().split("---\n",2)[2]
    fence=False
    for para in t.split("\n\n"):
        if "```" in para or para.startswith(("#",">","- ")) : continue
        ls=para.strip("\n").splitlines()
        w=textwrap.wrap(" ".join(" ".join(ls).split()),100,break_long_words=False,break_on_hyphens=False)
        if len(w)!=len(ls) or len(w[-1])<35: print(len(ls),len(w),len(w[-1]),ls[0][:70])
    EOF
Exit: 0
Output:
    9 9 23 `readiness` lists each item with `ok`, `missing`, `warn` or `n/a`, and
    5 5 16 **With `complete` true and no argument, say the repo is set up, list `
    3 4 8 Every item written should now be `ok`, `drift` included unless the hum

### Call 50

Command:
    cat > /tmp/532_t7.py <<'EOF'
    import textwrap
    from pathlib import Path
    p = Path("skills/setup/SKILL.md"); t = p.read_text(encoding="utf-8")
    def w(s): return "\n".join(textwrap.wrap(" ".join(s.split()), 100, break_long_words=False, break_on_hyphens=False))
    paras = t.split("\n\n")
    def para(start, *subs):
        (i,) = [i for i, x in enumerate(paras) if x.startswith(start)]
        s = " ".join(paras[i].split())
        for a, b in subs:
            assert s.count(a) == 1, a
            s = s.replace(a, b)
        paras[i] = w(s)
    para("`readiness` lists each item",
         ("repo's own task files", "repo's task files"), ("the plugin's default docs", "the default docs"),
         ("as resolved now;", "as resolved,"), ("than is installed here.", "than is installed."))
    para("**With `complete` true", ("Nothing to write is a finished setup, and nothing below applies, but for two lines:", "Nothing below applies but two lines:"))
    t = "\n\n".join(paras)
    a = '''- Writing templates in `.sdlc/templates/`. The plugin's are generic and work; a repo adds its own
      later, and `reset` only removes one.
    '''
    assert t.count(a) == 1
    t = t.replace(a, "- Writing templates in `.sdlc/templates/`. The plugin's work as they are; a repo adds its own later.\n")
    p.write_text(t, encoding="utf-8")
    EOF
    python3 /tmp/532_t7.py; wc -l skills/setup/SKILL.md; git diff skills | cat; uv run --group dev pytest -q -n 1 tests/test_skills.py 2>&1 | tail -5
Exit: 0
Output:
    +with the commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit
    +for the human to run instead, naming exactly the paths written, `.sdlc/setup.json` among them:

     ```
     git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"
    @@ -143,8 +145,7 @@ Then the next step: `/sdlc:intent` for the first change.

     - Pushing, opening an issue (`/sdlc:intent` opens the first), or committing what an earlier run left.
     - Rewriting an existing `CLAUDE.md`, `AGENTS.md`, review or process doc. Additions are proposed as diffs.
    -- Writing templates in `.sdlc/templates/`. The plugin's are generic and work; a repo adds its own
    -  later, and `reset` only removes one.
    +- Writing templates in `.sdlc/templates/`. The plugin's work as they are; a repo adds its own later.
     - Removing the setup. That's `/sdlc:uninstall`.
     - Allowing anything that writes. `new`, `ship`, `close` and `archive` keep asking.
     - Recording the profile. The answers steer the drafts; no config key keeps them.

    tests/test_skills.py:1341: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_setup_s_skill_stays_under_its_budget - Asse...
    1 failed, 564 passed in 10.41s

### Call 51

Command:
    sed 's/names the paths setup owns that have uncommitted changes/names the paths setup owns with uncommitted changes/' /tmp/532_t7.py >/dev/null; cat > /tmp/532_t8.py <<'EOF'
    import textwrap
    from pathlib import Path
    p = Path("skills/setup/SKILL.md"); t = p.read_text(encoding="utf-8")
    paras = t.split("\n\n")
    (i,) = [i for i, x in enumerate(paras) if x.startswith("`readiness` lists each item")]
    s = " ".join(paras[i].split())
    for a, b in (("the paths setup owns that have uncommitted changes", "setup's own paths with uncommitted changes"),):
        assert s.count(a) == 1
        s = s.replace(a, b)
    paras[i] = "\n".join(textwrap.wrap(s, 100, break_long_words=False, break_on_hyphens=False))
    p.write_text("\n\n".join(paras), encoding="utf-8")
    EOF
    python3 /tmp/532_t8.py; wc -l skills/setup/SKILL.md; uv run --group dev pytest -q -n 1 tests/test_skills.py 2>&1 | tail -3
Exit: 75
Output:
    532-pr-landing-hardening: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 52

Command:
    cat > /tmp/532_d.py <<'EOF'
    from pathlib import Path
    def edit(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8")
    edit("docs/REFERENCE.md",
    ('''A change shipped again while it waits can lose the race: GitHub merges the earlier commits before
    close pushes the new ones. Close then refuses to finish, `--unrecorded` too, lists what didn't merge
    and says how to keep it on a branch of its own.
    ''', '''**Only the lines on top close an issue.** GitHub acts on a closing keyword anywhere in a pull
    request's text, so close puts the reference after one in the intent's prose, or in a finding's
    title, in backticks: "fixes #12" is sent as "fixes `#12`", and closes nothing. The change's own issue
    and those on its `closes:` line are the `Closes #N` lines at the top. Your `intent.md` isn't edited.

    A change shipped again while it waits can lose the race: GitHub merges the earlier commits before
    close pushes the new ones. Close then refuses to finish, `--unrecorded` too, lists what didn't merge
    and says how to keep it on a branch of its own. A dropped change whose pull request turns out to have
    merged is no drop: close refuses it, with the command that takes the branch back to before the drop,
    and lists any commit made since, to keep first.
    '''),
    ('''overwritten. `[git] push` doesn't govern it. The branch stays on the remote after the merge unless
    the repo deletes merged branches itself.
    ''', '''overwritten. `[git] push` doesn't govern it. The branch stays on the remote after the merge unless
    the repo deletes merged branches itself (*Automatically delete head branches* in its settings).
    '''),
    ('''**To switch,** run `sdlc.py pr-check`, which changes nothing and lists each of these as `met`,
    `unmet` or `unknown`, with what to do:
    ''', '''**To switch,** run `sdlc.py pr-check`, which `/sdlc:setup` offers on a repo tracked on GitHub. It
    changes nothing and lists each of these as `met`, `unmet` or `unknown`, with what to do:
    '''),
    ('''It advises, and never fails on, auto-merge allowed, squash merging and merge commits turned off, and
    `commands.land_deploy` unset where your CI deploys on a merge. Then land an ordinary change that sets
    `land = "pr"`.
    ''', '''It advises, and never fails on, auto-merge allowed, squash merging and merge commits turned off,
    merged branches deleted by GitHub, and `commands.land_deploy` unset where your CI deploys on a merge.
    Then land an ordinary change that sets `land = "pr"`.
    '''))
    edit("docs/CONTRIBUTING.md",
    ('''  allows: `{rebase, squash, merge, auto_merge, signed_in, why}`, each None when it couldn't be read;
    ''', '''  allows: `{rebase, squash, merge, auto_merge, delete_branch, signed_in, why}`, each None when it
      couldn't be read. `delete_branch` is whether the host deletes a merged branch itself;
    '''),
    ('''  since the keyword is the host's: core puts them at the top of its text. Reads no network;
    ''', '''  since the keyword is the host's: core puts them at the top of its text. Reads no network;
    - `defused(text)`: `text` with nothing in it the host would close an issue by, and everything else
      as it was. Core passes the prose of a pull request through it, the intent and the findings, before
      it adds `closing()`'s lines. Pure, and a second pass changes nothing;
    '''))
    p = Path(".sdlc/work/532-pr-landing-hardening/checks.md")
    p.write_text('''# Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## Setup says a repo can land through pull requests, and offers pr-check

    R15: the two mentions are prose in the skill, in Step 0's `complete` stop and in Step 6, so only
    taking them out could fail this.

    ```sh
    step() { sed -n "/^## Step $1 /,/^## Step $2 /p" skills/setup/SKILL.md | tr -s '[:space:]' ' '; }
    zero=$(step 0 4) && six=$(sed -n '/^## Step 6 /,$p' skills/setup/SKILL.md | tr -s '[:space:]' ' ') &&
    printf '%s' "$zero" | grep -qF 'with `git.land` `pr`' &&
    printf '%s' "$zero" | grep -qF '[git] land = "pr"' &&
    printf '%s' "$zero" | grep -qF 'sdlc.py pr-check' &&
    printf '%s' "$six" | grep -qF 'With `archive.target` `github`' &&
    printf '%s' "$six" | grep -qF '[git] land = "pr"' &&
    printf '%s' "$six" | grep -qF 'sdlc.py pr-check'
    ```

    ## The reference says what is quoted, what pr-check advises and that setup offers it

    R18: prose in one section of `docs/REFERENCE.md`, which only an edit to it could undo.

    ```sh
    part=$(sed -n '/^### Landing through a pull request/,/^### Whether the factory/p' docs/REFERENCE.md | tr -s '[:space:]' ' ') &&
    printf '%s' "$part" | grep -qF 'fixes `#12`' &&
    printf '%s' "$part" | grep -qF 'merged branches deleted' &&
    printf '%s' "$part" | grep -qF '`/sdlc:setup` offers'
    ```

    ## The tracker's interface lists the new method and the new key

    R18: prose in *Writing a tracker*, which only an edit to it could undo.

    ```sh
    part=$(sed -n '/^## Writing a tracker/,/^## [^W]/p' docs/CONTRIBUTING.md | tr -s '[:space:]' ' ') &&
    printf '%s' "$part" | grep -qF '`defused(text)`' &&
    printf '%s' "$part" | grep -qF 'delete_branch'
    ```
    ''', encoding="utf-8")
    EOF
    python3 /tmp/532_d.py; uv run --quiet --script scripts/sdlc.py accept 532; git status --short; git grep -n "squash merging\|autoMergeAllowed\|auto_merge, " -- docs README.md scripts skills plugins | cat; git grep -n "prose" -- docs/PROCESS.md docs/FEATURES.md | grep -i "pull" | cat
Exit: 75
Output:
    532-pr-landing-hardening: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 53

Command:
    ls -la /tmp/532_t8.py /tmp/532_d.py; wc -l skills/setup/SKILL.md; git status --short
Exit: 75
Output:
    532-pr-landing-hardening: the machine's slots stayed short for 301.9s, so the command didn't run

### Call 54

Command:
    uptime; git status --short; wc -l skills/setup/SKILL.md
Exit: 75
Output:
    532-pr-landing-hardening: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 55

Command:
    uv run --quiet --script scripts/sdlc.py accept 532
Exit: 0
Output:
        },
        {
          "name": "The tracker's interface lists the new method and the new key",
          "command": "part=$(sed -n '/^## Writing a tracker/,$p' docs/CONTRIBUTING.md | tr -s '[:space:]' ' ') &&\nprintf '%s' \"$part\" | grep -qF '`defused(text)`' &&\nprintf '%s' \"$part\" | grep -qF 'delete_branch'",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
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

### Call 56

Command:
    git grep -n "merge commits turned off\|merge commits off\|auto_merge, \|squash merging" -- docs README.md skills plugins scripts; git grep -n "pr-check" -- docs README.md skills plugins AGENTS.md; git status --short; wc -l skills/setup/SKILL.md
Exit: 0
Output:
    docs/REFERENCE.md:423:It advises, and never fails on, auto-merge allowed, squash merging and merge commits turned off,
    scripts/closing.py:3330:        _found("squash merging off", ways["squash"], unread if ways["squash"] is None else off),
    scripts/closing.py:3331:        _found("merge commits off", ways["merge"], unread if ways["merge"] is None else off),
    scripts/trackers/github.py:206:        state, head, sha, approvals, checks, mergeable, auto_merge, why}`. `state` is `open`,
    scripts/trackers/github.py:281:        pushed commit `change["sha"]`: `{number, url, auto_merge, why, error}`. `why` is
    docs/FEATURES.md:59:- **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` commit and opened the pull request, GitHub merges it by rebase under th
    docs/REFERENCE.md:414:**To switch,** run `sdlc.py pr-check`, which `/sdlc:setup` offers on a repo tracked on GitHub. It
    skills/setup/SKILL.md:58:land through pull requests (`[git] land = "pr"`) and offer `sdlc.py pr-check`, as Step 6 does; with
    skills/setup/SKILL.md:127:`sdlc.py pr-check` lists what the repo needs first. Offer it, and run it only if the human asks. End
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/trackers/github.py
     M skills/setup/SKILL.md
     M tests/conftest.py
     M tests/test_adoption.py
     M tests/test_pull_request.py
     M tests/test_skills.py
    ?? .sdlc/work/532-pr-landing-hardening/
         150 skills/setup/SKILL.md

### Call 57

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_pull_request.py -k "question_is_the_script_s or never_allows_pr_check or local_close_stays_local" 2>&1 | grep -E "^E  +(Ass|ass)|^FAILED|passed|failed" | cut -c1-300
Exit: 0
Output:
    E       assert ['uv run --qu...--unrecorded'] == ['uv run --qu...d <approves>']
    E       assert not ['Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py pr-check *)']
    E           AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...open-gw0/test_a_local_close_stays_local0/repo', 'archive': {'target': 'github', 'location':
    E           assert (0 == 0 and not ({'asks', 'land', 'pr', 'question', 'state'} & {'approves', 'archive', 'asks', 'branch', 'change', 'done', ...}))
    E           AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...open-gw0/test_a_local_close_stays_local1/repo', 'archive': {'target': 'github', 'location':
    E           assert (0 == 0 and not ({'asks', 'land', 'pr', 'question', 'state'} & {'approves', 'archive', 'asks', 'branch', 'change', 'done', ...}))
    FAILED tests/test_skills.py::test_a_pull_request_s_question_is_the_script_s
    FAILED tests/test_skills.py::test_setup_never_allows_pr_check - assert not ['...
    FAILED tests/test_pull_request.py::test_a_local_close_stays_local[] - Asserti...
    FAILED tests/test_pull_request.py::test_a_local_close_stays_local[[git]\nland = "local"\n]
    4 failed in 2.72s

### Call 58

Command:
    git diff scripts skills docs; git status --short
Exit: 0
Output:
    @@ -143,8 +144,7 @@ Then the next step: `/sdlc:intent` for the first change.

     - Pushing, opening an issue (`/sdlc:intent` opens the first), or committing what an earlier run left.
     - Rewriting an existing `CLAUDE.md`, `AGENTS.md`, review or process doc. Additions are proposed as diffs.
    -- Writing templates in `.sdlc/templates/`. The plugin's are generic and work; a repo adds its own
    -  later, and `reset` only removes one.
    +- Writing templates in `.sdlc/templates/`. The plugin's work as they are; a repo adds its own later.
     - Removing the setup. That's `/sdlc:uninstall`.
     - Allowing anything that writes. `new`, `ship`, `close` and `archive` keep asking.
     - Recording the profile. The answers steer the drafts; no config key keeps them.
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/trackers/github.py
     M skills/setup/SKILL.md
     M tests/conftest.py
     M tests/test_adoption.py
     M tests/test_pull_request.py
     M tests/test_skills.py
    ?? .sdlc/work/532-pr-landing-hardening/

### Call 59

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    453 files already formatted

### Call 60

Command:
    uv run --group dev pytest -q -n 1 tests/test_pull_request.py tests/test_proposal_lifecycle.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 25%]
    ........................................................................ [ 50%]
    .............................................................s.......... [ 76%]
    ....................................................................     [100%]
    283 passed, 1 skipped in 292.14s (0:04:52)

### Call 61

Command:
    uv run --group dev pytest -q -n 1 tests/test_adoption.py tests/test_archive.py tests/test_push.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 29%]
    ........................................................................ [ 58%]
    ........................................................................ [ 88%]
    .............................                                            [100%]
    245 passed in 234.13s (0:03:54)

### Call 62

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_defaults.py tests/test_feature_map.py
Exit: 75
Output:
    532-pr-landing-hardening: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 63

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_defaults.py tests/test_feature_map.py
Exit: 1
Output:
        @pytest.mark.parametrize("test_file", TESTS, ids=lambda p: p.name)
        def test_every_portable_test_s_helpers_name_their_encoding(test_file: Path) -> None:
            """315: a helper a portable test calls runs on Windows too, so `_unencoded()`'s check, a
            text-mode subprocess's `encoding=` and a write's `newline=` hold in its body as well: an
            unencoded `_git()` is how a portable test's `—` came back from git as cp1252."""
            bad = _helper_findings(
                test_file.read_text(encoding="utf-8"), CONFTEST.read_text(encoding="utf-8")
            )
    >       assert bad == [], f"{test_file.name}: a portable test's helper names no encoding at {bad}"
    E       AssertionError: test_adoption.py: a portable test's helper names no encoding at ['_own_repo:770', '_own_repo:771', '_own_repo:773', '_ship_own:793']
    E       assert ['_own_repo:7...ship_own:793'] == []
    E
    E         Left contains 4 more items, first extra item: '_own_repo:770'
    E         Use -v to get more diff

    tests/test_windows.py:477: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_adoption.py]
    1 failed, 1216 passed in 53.30s

### Call 64

Command:
    cat > /tmp/532_f.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_adoption.py"); t = p.read_text(encoding="utf-8")
    i, j = t.index("def _own_repo("), t.index("def _closed_by(")
    part = t[i:j]
    assert part.count('encoding="utf-8")\n') == 4, part.count('encoding="utf-8")\n')
    part = part.replace('encoding="utf-8")\n', 'encoding="utf-8", newline="\\n")\n')
    t = t[:i] + part + t[j:]
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    python3 /tmp/532_f.py; uv run --group dev ruff format tests/test_adoption.py; sed -n 762,802p tests/test_adoption.py
Exit: 0
Output:
    def _ship_own(root: Path, edit) -> tuple[Path, str]:
        """A change of the plugin's own, `edit` made in its worktree, shipped and committed there."""
        script = root / "scripts" / "sdlc.py"
        made = _by(script, root, "new", "thing", "--worktree")
        assert made.returncode == 0, made.stdout + made.stderr
        tree = root / ".claude" / "worktrees" / "001-thing"
        intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
        text = intents.written(intent.read_text(encoding="utf-8"))
        intent.write_text(text.replace("impact:\n", "impact: none\n", 1), encoding="utf-8")
        edit(tree)
        shipped = _by(script, tree, "ship", "001")
        assert shipped.returncode == 0, shipped.stdout + shipped.stderr
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", f"ship {tree.name}")
        return tree, tree.name


    def _closed_by(stale: Path, root: Path, *flags: str) -> tuple[dict, list[list]]:

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("/tmp/532_f.py"); s = p.read_text()
    p.write_text(s.replace('p.write_text(t, encoding="utf-8", newline="\\n")', 'p.write_text(t, encoding="utf-8")'))
    EOF
    python3 /tmp/532_f.py && uv run --group dev ruff format tests/test_adoption.py && git diff tests/test_adoption.py | grep -n 'newline=' ; git diff --stat
Exit: 0
Output:
    1 file reformatted
    38:+    metrics.write_text(metrics.read_text(encoding="utf-8") + HANDED, encoding="utf-8", newline="\n")
    40:+        ".claude/worktrees/\n__pycache__/\n", encoding="utf-8", newline="\n"
    43:+    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8", newline="\n")
    64:+        text.replace("impact:\n", "impact: none\n", 1), encoding="utf-8", newline="\n"
     docs/CONTRIBUTING.md       |   6 +-
     docs/REFERENCE.md          |  22 ++--
     scripts/closing.py         |  62 ++++++++--
     scripts/trackers/github.py |  30 ++++-
     skills/setup/SKILL.md      |  44 +++----
     tests/conftest.py          |   3 +-
     tests/test_adoption.py     | 119 ++++++++++++++++++
     tests/test_pull_request.py | 291 +++++++++++++++++++++++++++++++++++++++++++--
     tests/test_skills.py       |  14 +++
     9 files changed, 541 insertions(+), 50 deletions(-)
    [This command modified 1 file you've previously read: tests/test_adoption.py. Call Read before editing.]

### Call 66

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_defaults.py tests/test_feature_map.py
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
    ........................................................................ [ 70%]
    ........................................................................ [ 76%]
    ........................................................................ [ 82%]
    ........................................................................ [ 88%]
    ........................................................................ [ 94%]
    .................................................................        [100%]
    1217 passed in 55.37s

### Call 67

Command:
    uv run --group dev pytest -q -n 1 tests/test_adoption.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........................                                                [100%]
    25 passed in 69.66s (0:01:09)

### Call 68

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    453 files already formatted

### Call 69

Command:
    uv run --quiet --script scripts/sdlc.py accept 532
Exit: 0
Output:
        },
        {
          "name": "The tracker's interface lists the new method and the new key",
          "command": "part=$(sed -n '/^## Writing a tracker/,$p' docs/CONTRIBUTING.md | tr -s '[:space:]' ' ') &&\nprintf '%s' \"$part\" | grep -qF '`defused(text)`' &&\nprintf '%s' \"$part\" | grep -qF 'delete_branch'",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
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

### Call 70

Command:
    ! git grep -nE "auto_merge, (signed_in, )?why\}., each|merge commits turned off, and" -- docs README.md scripts skills plugins
Exit: 0
Output:
    (Bash completed with no output)

### Call 71

Command:
    git status --short; git log --oneline -1; git diff scripts/closing.py | grep '^[-+]' | wc -l; git diff --quiet -- skills/close .sdlc/work/inbox.md && echo untouched
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/trackers/github.py
     M skills/setup/SKILL.md
     M tests/conftest.py
     M tests/test_adoption.py
     M tests/test_pull_request.py
     M tests/test_skills.py
    ?? .sdlc/work/532-pr-landing-hardening/
    dc99970b Close 527-land-through-a-pull-request
          64
    untouched

## Run 2

Session: 02f8ad5c-0cce-48c7-a7a1-4e49e56dd792
Task: fix

### Call 1

Command:
    tail -c 9000 .sdlc/work/532-pr-landing-hardening/build/round-1.gate.md; head -30 .sdlc/work/532-pr-landing-hardening/build/round-1.gate.md; git status --short
Exit: 0
Output:
        ........................................................................ [ 56%]
        ........................................................................ [ 57%]
        ........................................................................ [ 58%]
        ........................................................................ [ 59%]
        ........................................................................ [ 60%]
        ........................................................................ [ 61%]
        ........................................................................ [ 62%]
        ........................................................................ [ 63%]
        ........................................................................ [ 64%]
        ........................................................................ [ 65%]
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/trackers/github.py
     M skills/setup/SKILL.md
     M tests/conftest.py
     M tests/test_adoption.py
     M tests/test_pull_request.py
     M tests/test_skills.py
    ?? .sdlc/work/532-pr-landing-hardening/

### Call 2

Command:
    grep -n "closing\.\|^NAMES\|^READERS\|^RUN_IN_EVERY_STAGE\|^PASSES_ON\|_step_verify\|_close_target" tests/test_stage_lifecycle.py; n=$(grep -n "^NAMES" tests/test_stage_lifecycle.py | cut -d: -f1); sed -n "$((n-25)),$((n+75))p" tests/test_stage_lifecycle.py
Exit: 0
Output:
                if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}  # fmt: skip


    def _is_stage(module: str, node: ast.AST) -> bool:
        """Whether expression `node` holds a change's stage: a `stage` name, key or parameter, a call
        of `sdlc._stage()` (never `landing._stage()`, which stages a file), or a close's `kind`."""
        for n in ast.walk(node):
            name = getattr(n, "id", getattr(n, "attr", None))
            if isinstance(n, ast.Constant) and n.value == "stage" or name == "stage":
                return True
            if name == "_stage" and module in ("sdlc", "board", "closing", "retro"):
                return True
            if name == "kind" and module == "closing":
                return True
        return False


    def _reads(module: str, fn: ast.AST) -> bool:
        """Whether a function reads a change's stage. `metrics.py`'s own `STAGES` are the parts of a
        change's time, `intent` to `close`, never this line."""

### Call 3

Command:
    sed -n 800,812p tests/test_stage_lifecycle.py; uv run --group dev ruff format tests/test_stage_lifecycle.py
Exit: 0
Output:
    # names and those it doesn't: a stage added to the table is in neither, so each group fails until
    # it says there what it makes of it.
    NAMES = {
        ("dropped", "plan spike design build test ship shipped"): (
            "closing._close_pr closing._close_steps closing._landed_drop closing._machine_line "
            "closing._spec_trailer closing._use_lines closing._step_verify closing.measure_change "
            "factory._open_names holding.dep_states holding.waits_on landing.released_by machine_pool.gate_dependents "
            "retro._intent_follow sdlc._change_record sdlc._hand_dependents sdlc._nit_claims "
            "sdlc._open_claims sdlc._reached_before sdlc.recorded_issues"
        ),
        ("shipped dropped", "plan spike design build test ship"): (
            "closing._close_preview sdlc._open_change_names sdlc.cmd_groups sdlc.cmd_mark_spec "
            "sdlc.held_by_rebase sdlc.load_change sdlc.ready_to_close"
    1 file left unchanged

### Call 4

Command:
    uv run --group dev pytest -q -n 1 tests/test_stage_lifecycle.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....................................................                     [100%]
    52 passed in 36.74s

### Call 5

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    459 files already formatted

