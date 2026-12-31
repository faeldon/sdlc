# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a2f67ced-e1f9-4016-98fc-4fa29c85ecd9
Task: build

### Call 1

Command:
    ls .sdlc/work/792-*/ && cat .sdlc/work/792-*/intent.md && cat .sdlc/work/792-*/spec.md 2>/dev/null; git status --short; git log --oneline -3
Exit: 0
Output:
    - **The bugs' "How to see it", on GitHub.**
      - Bug 54: land a real change directly, then read its issue's labels and the first table in its text. They should say `stage: shipped` and carry its impact and spec.
      - Bug 53: in a direct train of two, `gh` refusing once can't be reproduced unattended against real GitHub. The fake `gh` tests stand in for it. A person who meets it should see `/sdlc-factory:land` finish the first change before it takes

    ## Boundaries

    - **Always:** finish a landed change's close before the train takes another step. Do it on the landing's yes, through close's own rerun, with `--approved` only as `_approved()` allows. Stop with the change named, what is left, and that a re
    - **Ask first:** a deploy or cleanup other than the ones the yes named stops for `/sdlc:close <NNN>`, which asks. Repairing issues already closed with the old text is the person's call.
    - **Never:**
      - push, force or rebase in the finish;
      - write in a landed change's worktree;
      - put back or eject a landed change;
      - add a member state or a train-state key;
      - change the tracker interface, a dropped change's issue rules, or an issue someone filed (beyond today's rules);
      - make a closed issue's archive post a comment it already holds.

    ?? .sdlc/work/
    82fb5255 Close 782-setup-applies-pull-request-defaults
    cb96cea3 A yes to pull requests at setup brings direct landing for admins and working auto-merge
    89bfc118 Close 780-a-landing-names-every-edit-it-finds

### Call 2

Command:
    cat .sdlc/work/792-*/plan.md; ls -R .sdlc/work/792-*/runs | head; git status --short -uall | head
Exit: 0
Stages: 0 0
Output:
    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/792-a-landing-finishes-every-close-it-started/intent.md
    ?? .sdlc/work/792-a-landing-finishes-every-close-it-started/plan.md
    ?? .sdlc/work/792-a-landing-finishes-every-close-it-started/runs/builder.sessions
    ?? .sdlc/work/792-a-landing-finishes-every-close-it-started/runs/costs.jsonl
    ?? .sdlc/work/792-a-landing-finishes-every-close-it-started/runs/machine-use.jsonl
    ?? .sdlc/work/792-a-landing-finishes-every-close-it-started/runs/session-start.jsonl
    ?? .sdlc/work/792-a-landing-finishes-every-close-it-started/runs/spec-draft.md
    ?? .sdlc/work/792-a-landing-finishes-every-close-it-started/runs/spec-questions.md
    ?? .sdlc/work/792-a-landing-finishes-every-close-it-started/runs/spec-writer.sessions
    ?? .sdlc/work/792-a-landing-finishes-every-close-it-started/spec.md

### Call 3

Command:
    wc -l scripts/trackers/github.py scripts/closing.py scripts/land_change.py plugins/factory/scripts/landing.py plugins/factory/scripts/train.py scripts/sdlc.py scripts/run_records.py && grep -n "def archive\|def _holds\|def _kept\|def _managed\|def _wanted\|def _reconcile\|def _fill_and_close\|def _change_issue" scripts/trackers/github.py
Exit: 0
Output:
        1931 scripts/trackers/github.py
        3039 scripts/closing.py
        2066 scripts/land_change.py
        5370 plugins/factory/scripts/landing.py
        4730 plugins/factory/scripts/train.py
       18645 scripts/sdlc.py
        5026 scripts/run_records.py
       40807 total
    920:    def _change_issue(self, change: dict) -> dict | None:
    1529:    def _wanted(change: dict) -> set[str]:
    1538:    def _managed(change: dict) -> set[str]:
    1543:    def _reconcile(self, url: str, change: dict) -> tuple[list[str], list[str], str | None]:
    1655:    def _kept(issue: dict, change: dict) -> str | None:
    1756:    def _holds(self, issue: dict, marker: str, comments: list[str]) -> bool:
    1767:    def _fill_and_close(
    1840:    def archive(self, change: dict) -> tuple[str | None, str | None]:

### Call 4

Command:
    sed -n 1520,1560p scripts/trackers/github.py && sed -n 1640,1931p scripts/trackers/github.py
Exit: 0
Output:
                    seen = self._view(str(n), "number,state")
                    if seen is None:
                        err = f"gh issue view failed on #{n}"
                    elif seen.get("state") == "CLOSED":
                        err = None
                    else:
                        made = self._gh(
                            "issue", "close", str(n), "--reason", "completed",
                            "--comment", texts.get("fixed", ""),
                        )  # fmt: skip
                        err = (
                            made.stderr.strip() or "gh issue close failed" if made.returncode else None
                        )
                if err:
                    self.closes_errors.append(f"#{n}: {err}")
            self.closes = "\n".join(lines) or None


    def make(home: Path, cfg: dict) -> Tracker:
        return Tracker(home, cfg)

### Call 5

Command:
    sed -n 900,960p scripts/trackers/github.py && grep -n "def _names\|def _labelled\|def _view" scripts/trackers/github.py
Exit: 0
Output:
            )
            try:
                return int(out.stdout.strip() or 0) + 1 if out.returncode == 0 else None
            except ValueError:
                return None

        def lookup(self, field: str) -> tuple[list[str] | None, str | None]:
            """The values GitHub has for an issue field, or why not: the repo's open milestones, the
            people who can be assigned, or the owner's projects (which need `read:project`)."""
            if field == "milestone":
                out = self._gh(
                    "api", "repos/{owner}/{repo}/milestones?state=open&per_page=100",
                    "--jq", "[.[].title]",
                )  # fmt: skip
            elif field == "assignees":
                out = self._gh(
                    "api", "repos/{owner}/{repo}/assignees?per_page=100", "--jq", "[.[].login]"
    896:    def _view(
    906:    def _labelled(issue: dict, name: str = ARCHIVE_LABEL) -> bool:
    1051:    def _names(issue: dict) -> set[str]:

### Call 6

Command:
    sed -n 880,904p scripts/trackers/github.py && sed -n 1048,1056p scripts/trackers/github.py && grep -n "def test_an_issue_already_closed_reads_as_archived\|^def \|^class \|^@pytest" tests/test_archive.py | head -80
Exit: 0
Stages: 0 0
Output:
    619:def test_a_text_report_ends_with_which_code_ran(tmp_path, capsys) -> None:
    626:def test_a_refusal_from_the_changes_own_code_stands(tmp_path, capsys) -> None:
    636:def test_a_refusal_said_only_on_stderr_stands(tmp_path, capsys) -> None:
    648:def test_a_change_script_that_cant_start_hands_back(tmp_path, capsys) -> None:
    657:def test_a_change_script_that_crashes_hands_back(tmp_path, capsys) -> None:
    664:@pytest.mark.parametrize("answer", [0, None])
    665:def test_main_runs_the_changes_own_script_or_carries_on(
    685:@pytest.mark.parametrize(
    694:def test_main_hands_off_before_parsing_so_the_change_s_flags_reach_it(
    710:def test_ship_s_question_from_the_change_s_own_code_is_alone_on_stdout(tmp_path, capsys) -> None:
    718:def test_main_never_hands_off_a_command_that_only_reads(own_tree, monkeypatch) -> None:
    730:@pytest.mark.parametrize(
    765:def test_landing_reach_sorts_paths_into_what_each_needs(paths, reaches) -> None:
    769:def test_the_plugins_own_close_reports_what_reaches_its_sessions(
    780:def test_a_close_that_cant_read_the_changes_paths_says_so(
    796:def test_a_change_that_reaches_nothing_reports_no_reaches(
    809:def _transcript(home: Path, root: Path, branch: str, entries: list[dict]) -> None:
    826:def test_close_records_what_the_change_cost_as_trailers(tmp_path, gh, capsys, monkeypatch):
    844:def test_a_reader_that_fails_never_stops_the_close(tmp_path, gh, capsys, monkeypatch) -> None:
    873:def _factory_shipped(root: Path, files: dict[str, str] = FACTORY_FILES) -> str:

### Call 7

Command:
    grep -rn "def test_an_issue_already_closed_reads_as_archived\|def test_a_dropped_change_" tests/ | head; grep -rln "def gh\b\|def gh(" tests/ | head
Exit: 0
Stages: 0 0
Output:
    tests/test_release.py:155:def test_a_dropped_change_is_never_released(tmp_path: Path) -> None:
    tests/test_worktree_lock.py:128:def test_a_dropped_change_s_locked_worktree_is_removed(tmp_path, capsys, monkeypatch) -> None:
    tests/test_register_github.py:1290:def test_a_dropped_change_leaves_its_seed_open(tmp_path, gh, capsys, monkeypatch) -> None:
    tests/test_register_github.py:1715:def test_a_dropped_change_gives_the_filed_issue_back(tmp_path, gh, capsys, monkeypatch) -> None:
    tests/test_cleanup.py:175:def test_a_dropped_change_runs_it_too(tmp_path, capsys, monkeypatch) -> None:
    tests/test_archive.py:1044:def test_an_issue_already_closed_reads_as_archived(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:1154:def test_a_dropped_change_records_no_fixes(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:1221:def test_a_dropped_change_carries_no_origin_trailer(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:1298:def test_a_dropped_change_closes_whatever_its_intent_lacks(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:1316:def test_a_dropped_change_is_recorded_on_main_and_its_issue_closed_not_planned(
    tests/test_remote_gate.py
    tests/conftest.py
    tests/remote_gate.py
    tests/test_ci.py
    tests/test_upstream.py

### Call 8

Command:
    grep -n "def test_an_issue_already_closed_reads_as_archived" -A45 tests/test_github.py
Exit: 2
Output:
    ugrep: warning: tests/test_github.py: No such file or directory

### Call 9

Command:
    sed -n 1,136p tests/test_archive.py && sed -n 1040,1160p tests/test_archive.py
Exit: 0
Output:
        as /sdlc:drop leaves it for close; its name. `fixes` is its intent's `fixes:` line."""
        folder = _open(root, slug)
        intent = folder / "intent.md"
        text = intent.read_text().replace("stage: plan\n", f"stage: {at}\n", 1)
        if fixes:
            text = text.replace("depends_on:", f"fixes: {fixes}\ndepends_on:", 1)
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

### Call 10

Command:
    sed -n 960,1043p tests/test_archive.py; grep -n "def gh\b" -A40 tests/conftest.py | head -60
Exit: 0
Stages: 0 0
Output:
    486-    monkeypatch.delenv("FAKE_GH_LAG", raising=False)
    487-    monkeypatch.delenv("FAKE_GH_ASSOC", raising=False)
    488-    monkeypatch.delenv("FAKE_GH_PAGE", raising=False)
    489-    if not request.node.get_closest_marker("real_gh"):
    490-        # Imported here, not at the top: a child process loads this file by path
    491-        # (`test_spawn_git.py`), where `tests/` isn't on `sys.path`.
    492-        import fake_gh
    493-
    494-        fake_gh.stand_in(monkeypatch, bin_dir / "gh", _scripts_with("_tracker_module"))
    495-        request.addfinalizer(lambda: fake_gh.check_refusals(request.node.nodeid))
    496-    return lambda: (
    497-        json.loads(state.read_text(encoding="utf-8"))
    498-        if state.exists()
    499-        else {"issues": [], "calls": []}
    500-    )
    501-
    502-
    503-@pytest.fixture
    504-def no_gh_process(monkeypatch) -> list[list]:
    505-    """`subprocess.Popen` refusing any argv whose first element is `gh`, so a test proves its

### Call 11

Command:
    grep -n "^def _put" -A8 tests/test_archive.py; sed -n 237,260p tests/test_archive.py
Exit: 0
Output:
        code, out = _close(root, capsys, "1")
        assert code == 0, out
        assert out["done"] == [
            "merge", "verify", "measure", "archive", "remove folder", "remove worktree", "delete branch"
        ]  # fmt: skip
        [issue] = gh()["issues"]
        # Archived but open: GitHub closes it when the Close commit reaches the default branch.
        assert issue["state"] == "OPEN" and {"name": "landed"} in issue["labels"]
        assert not [c for c in gh()["calls"] if c[:2] == ["issue", "close"]]
        assert "<!-- sdlc:001-thing -->" in issue["body"] and f"`{sha}`" in issue["body"]
        assert "<b>intent.md</b>" in issue["body"] and "<b>notes.md</b>" in issue["body"]
        assert "id: 001" not in issue["body"], "frontmatter is in the table, not pasted"
        assert out["archive"]["location"] == issue["url"]
        assert out["archive"]["closes"] == "Closes #1" and "closed_because" not in out["archive"]
        assert not _on_main(root, name)
        body = _git(root, "log", "-1", "--format=%b", "main")
        assert issue["url"] in body and "\nCloses #1\n" in body


    def test_the_closing_line_leaves_the_trailers_as_they_were(tmp_path, gh, capsys) -> None:

### Call 12

Command:
    echo $SDLC_CPUS; uv run --group dev pytest -q tests/test_archive.py -k "github_closed_before_close or already_closed_reads" 2>&1 | tail -20
Exit: 0
Stages: 0 0
Output:
    1
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 11ms
    ..                                                                       [100%]
    2 passed, 245 deselected in 1.87s

### Call 13

Command:
    cat > /tmp/dbg792.py <<'EOF'
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k "github_closed_before_close" 2>&1 | tail -3; grep -n "def _put\|FAKE_GH_STATE" tests/fake_gh.py | head
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 246 deselected in 0.69s
    8:named by `FAKE_GH_STATE` is the one store for both. The tests that keep a real process are named
    164:    """`gh args` answered from the state file `env["FAKE_GH_STATE"]` names: `(exit, stdout,
    188:    path = env["FAKE_GH_STATE"]

### Call 14

Command:
    grep -n '"marker"' scripts/*.py scripts/trackers/*.py | head
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:10272:        "marker": f"<!-- sdlc:{folder.name} -->",
    scripts/sdlc.py:10296:        change["marker"], change["body"], change["comments"] = parts
    scripts/sdlc.py:15045:                    "marker": f"<!-- sdlc:intake:{e['id']} -->",
    scripts/sdlc.py:15059:                "marker": f"<!-- sdlc:intake:{name} -->",
    scripts/sdlc.py:15073:            "marker": f"<!-- sdlc:triage:#{n} -->",
    scripts/sdlc.py:15864:            and any(r["marker"] in body for body in seen["comments"])
    scripts/sdlc.py:15869:        err = found.mark(n, r["comment"], r["marker"], parent=r["parent"], close=r["close"], **more)
    scripts/trackers/github.py:1853:        marker, body, comments = change["marker"], change["body"], change["comments"]

### Call 15

Command:
    sed -n 10240,10310p scripts/sdlc.py; grep -n "def render_issue" scripts/sdlc.py
Exit: 0
Output:
        parts = render_issue(home, folder, rec, branch, sha)
        if isinstance(parts, str):
            change["error"] = parts
        else:
            change["marker"], change["body"], change["comments"] = parts
        on_issues = register_of(home) is register_github
        if on_issues:
            # 585 R8: on an issue someone filed, the tracker rewrites only the text above this line.
            change["keep_from"] = register_github.FILED_MARK
        # A dropped change whose issue is a seed's (558 R13): the body the issue goes back to, which
        # the tracker sets in place of closing it.
        if rec["stage"] == "dropped" and on_issues:
            number = int(m.group(1))
            if found := register_github.seed_of(home, number):
                change["seed_body"] = register_github.return_body(home, number, *found)
        return change


    # ---------------------------------------------------------------- where a number comes from
    10192:def render_issue(

### Call 16

Command:
    sed -n 10192,10240p scripts/sdlc.py
Exit: 0
Output:
        }

        def fill(shown: list[tuple[str, str]], rest: list[str]) -> str:
            artifacts = "\n".join(b for _, b in shown)
            if rest:
                listed = ", ".join(f"`{n}`" for n in rest)
                artifacts += f"\n*Too long for this body, posted as comments at close: {listed}.*\n"
            body = template
            for key, value in {**values, "artifacts": artifacts}.items():
                body = body.replace("{{" + key + "}}", value)
            return f"{lead}\n{body}"

        keep = len(blocks)
        while keep and len(fill(blocks[:keep], [n for n, _ in blocks[keep:]])) > ISSUE_LIMIT:
            keep -= 1
        body = fill(blocks[:keep], [n for n, _ in blocks[keep:]])
        comments = [f"<!-- sdlc:{name}:{n} -->\n{b}" for n, b in blocks[keep:]]
        if any(len(p) > ISSUE_LIMIT for p in (body, *comments)):
            return f"an artifact is over GitHub's {ISSUE_LIMIT} characters; archive it by hand"
        return marker, body, comments

### Call 17

Command:
    grep -n "sdlc:{" scripts/sdlc.py | grep -v "sdlc:{name}:\|intake\|triage" | head -20
Exit: 0
Stages: 0 0 0
Output:
    1961:    return f"/sdlc:{skill} {step} ({words.strip('*')})"
    9853:            skills.add(f"sdlc:{parts[1]}")
    9859:            agents.add(f"sdlc:{parts[1].removesuffix('.md')}")
    10201:    marker = f"<!-- sdlc:{name} -->"
    10272:        "marker": f"<!-- sdlc:{folder.name} -->",

### Call 18

Command:
    grep -n "sdlc:{" scripts/trackers/github.py scripts/closing.py scripts/new_change.py 2>/dev/null | head; ls scripts
Exit: 0
Output:
    __pycache__
    board.html
    board.py
    ci_reading.py
    closing.py
    indicators.py
    land_change.py
    land_record.py
    land_release.py
    metrics.py
    pr_reading.py
    pull_review.py
    register_file.py
    register_github.py
    retro.py
    run_records.py
    sdlc.py
    trackers
    updates.py
    upstream.py

### Call 19

Command:
    grep -n "^def _sync" -A6 tests/test_archive.py
Exit: 0
Output:
    1599:def _sync(root: Path, capsys, ident: str) -> tuple[int, dict]:
    1600-    capsys.readouterr()
    1601-    code = sdlc.cmd_sync(root, ident)
    1602-    return code, json.loads(capsys.readouterr().out)
    1603-
    1604-
    1605-def test_tier_zero_never_reaches_github(tmp_path, gh, monkeypatch) -> None:

### Call 20

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "github_closed_before_close" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            calls = len(gh()["calls"])
            code, out = _close(root, capsys, "001")
            assert code == 0 and not _on_main(root, name), out
            later = [c[:2] for c in gh()["calls"][calls:]]
            assert ["issue", "close"] not in later and ["issue", "comment"] not in later, later
            [issue] = gh()["issues"]
            names = {lb["name"] for lb in issue["labels"]}
    >       assert "stage: shipped" in names and "stage: plan" not in names, names
    E       AssertionError: {'sdlc', 'stage: plan', 'tier: 1'}
    E       assert ('stage: shipped' in {'sdlc', 'stage: plan', 'tier: 1'})

    tests/test_archive.py:1092: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_an_issue_github_closed_before_close_gets_the_landed_text_and_labels
    1 failed, 246 deselected in 0.76s

### Call 21

Command:
    uv run --group dev pytest -q -n 1 tests/test_archive.py tests/test_direct_landing.py tests/test_register_github.py 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 16%]
    ........................................................................ [ 32%]
    ........................................................................ [ 48%]
    ........................................................................ [ 64%]
    ........................................................................ [ 80%]
    ........................................................................ [ 96%]
    ..................                                                       [100%]
    450 passed in 196.39s (0:03:16)

### Call 22

Command:
    sed -n 1,40p tests/test_direct_landing.py; grep -n "^def \|^@pytest" tests/test_direct_landing.py | head -60; grep -n "closes on push\|CLOSED\|Closes #" tests/fake_gh.py | head -20
Exit: 0
Stages: 0 0
Output:
    253:def test_a_local_base_ahead_is_refused(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    270:def test_a_commit_added_after_the_check_is_refused(
    289:def test_a_commit_added_while_the_run_reads_is_refused_under_the_lock(
    318:def test_a_direct_landing_pushes_first_then_finishes(
    356:@pytest.mark.parametrize("how", ["moved", "hook"])
    357:def test_a_refused_push_changes_nothing_here_or_there(
    400:def test_a_push_reported_failed_that_landed_still_finishes(
    419:def _unreadable(tmp_path, monkeypatch) -> None:
    431:def test_an_unreadable_remote_after_a_failed_push_keeps_the_record(
    446:def test_a_direct_record_the_remote_lacks_is_forgotten(
    468:def test_a_stop_between_the_push_and_the_finish_resumes_as_direct(
    489:@pytest.mark.parametrize("backend", ["file", "issues"])
    490:def test_a_direct_check_lists_the_steps_its_finish_runs(
    513:def test_the_finish_moves_nothing_it_can_t_take_back(
    543:def test_way_direct_survives_both_handoffs(tmp_path, fake, remote, monkeypatch) -> None:
    563:def test_status_says_a_direct_landing_waits_on_close() -> None:
    570:def test_a_change_landing_directly_can_t_be_dropped(tmp_path, fake) -> None:
    580:def test_a_direct_landing_is_landed_to_release_and_retro(
    620:            one["state"] = "CLOSED"
    629:        i["state"], i["reason"] = "CLOSED", args[args.index("--reason") + 1]

### Call 23

Command:
    sed -n 41,52p tests/test_direct_landing.py; sed -n 318,356p tests/test_direct_landing.py; sed -n 600,630p tests/fake_gh.py
Exit: 0
Output:
                warn("no pull requests found")
                done(1)
            if args[1] == "view":
                done(out=json.dumps(pr_shape(one)))
            if args[1] == "edit":
                one["body"] = read_stdin()
                one["title"] = args[args.index("--title") + 1]
                done(out=one["url"])
            if args[1] == "close":
                one["state"] = "CLOSED"
                one["comments"].append(args[args.index("--comment") + 1])
                done()
        if args[:2] == ["issue", "comment"]:
            i = find(args[2])
            i["comments"].append(said(read_stdin(), i["url"]))
            done(out=i["comments"][-1]["url"])
        if args[:2] == ["issue", "close"]:
            i = find(args[2])
            i["state"], i["reason"] = "CLOSED", args[args.index("--reason") + 1]
            if "--comment" in args:

### Call 24

Command:
    grep -n "^def fake\|^def remote\|^def _shipped\|^def _put\|^def _write\|^def _state\|^def _repo\|^def _close\b\|^def _close(" -A14 tests/test_pull_request.py | head -120
Exit: 0
Stages: 0 0
Output:
    2202-    """R22: through each state, `--check` leaves the repo, the remote and GitHub as they were, and
    2203-    `asks` is false only for the runs the first yes named."""
    2204-    root = _repo(tmp_path, DEPLOY + CLEAN)
    2205-
    --
    3377:def _writes(calls: list[list[str]]) -> list[list[str]]:
    3378-    """The calls among `calls` that would change something on GitHub."""
    3379-    verbs = {"PATCH", "POST", "PUT", "DELETE"}
    3380-    return [
    3381-        c for c in calls
    3382-        if {"-X", "--method", "--input"} & set(c) or verbs & set(c)
    3383-        or any(a.startswith("query=") and "mutation" in a for a in c)
    3384-        or c[:1] != ["api"] and c[:2] not in (["repo", "view"], ["auth", "token"])
    3385-    ]  # fmt: skip
    3386-
    3387-
    3388-@pytest.mark.parametrize("setup", [False, True])
    3389-def test_pr_check_makes_no_call_that_writes(tmp_path, fake, remote, capsys, setup) -> None:
    3390-    """782 R6: every `gh` call `pr-check`, `--setup` or not, makes is a GET or a GraphQL query,
    3391-    the tracker's `merge_requirements()` among them, on a protected branch where each of its

### Call 25

Command:
    sed -n 710,720p tests/test_pull_request.py; sed -n 980,1010p scripts/trackers/github.py
Exit: 0
Output:
            change is named after the number. No lock: GitHub hands out each number once, to whoever
            asks."""
            body = (
                f"<!-- sdlc:{slug} -->\nOpened by `/sdlc:intent`, which fills it in once the intent "
                "is written. Updated at each stage; archived by `/sdlc:close`.\n"
            )
            made = self._create(title, {ARCHIVE_LABEL, f"tier: {tier}", "stage: plan"}, body)
            url = _url(made)
            try:
                n = int(url.rstrip("/").rsplit("/", 1)[1])
            except (IndexError, ValueError):
                why = made.stderr.strip() or made.stdout.strip()
                return None, None, f"gh issue create failed: {why}"
            if n in used:
                left = self.drop(url, f"#{n} is already a change number here")
                what = f"it is still open: close it by hand ({left})" if left else "closed it"
                return (
                    None,
                    url,
                    (

### Call 26

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "direct_push_closed" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 34 deselected in 3.24s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py tests/test_archive.py -k "direct_push_closed or github_closed_before_close" 2>&1 | grep -E "Error|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: {'sdlc', 'stage: plan', 'tier: 1'}
    <path-to-clone>/.claude/worktrees/792-a-landing-finishes-every-close-it-started/tests/test_direct_landing.py:384: AssertionError
    E       AssertionError: {'sdlc', 'stage: plan', 'tier: 1'}
    tests/test_archive.py:1092: AssertionError
    2 failed, 280 deselected in 1.48s

### Call 28

Command:
    sed -n 1064,1100p tests/test_archive.py
Exit: 0
Output:
        opened = issue["body"]
        assert {"name": "stage: plan"} in issue["labels"], issue["labels"]
        issue["state"], issue["reason"] = "CLOSED", "completed"
        _put(state)
        calls = len(gh()["calls"])
        code, out = _close(root, capsys, "001")
        assert code == 0 and not _on_main(root, name), out
        later = [c[:2] for c in gh()["calls"][calls:]]
        assert ["issue", "close"] not in later and ["issue", "comment"] not in later, later
        [issue] = gh()["issues"]
        names = {lb["name"] for lb in issue["labels"]}
        assert "stage: shipped" in names and "stage: plan" not in names, names
        assert "tier: 1" in names and "impact: none" in names, names
        assert issue["body"] != opened and "<b>intent.md</b>" in issue["body"]
        assert issue["state"] == "CLOSED"


    def test_sync_leaves_a_landed_issue_alone(tmp_path, gh, capsys) -> None:
        root = _repo(tmp_path)
        name = _shipped(root)

### Call 29

Command:
    python3 - <<'EOF'
    p='tests/test_archive.py'
    s=open(p).read()
    s=s.replace('''def test_an_issue_github_closed_before_close_gets_the_landed_text_and_labels(
        tmp_path, gh, capsys
    ) -> None:
        """Bug 2026-12-31-54 (792 R9): GitHub closed the issue as the `Close` commit reached it, so it
        still holds the text and `stage: plan` it was opened with. Close writes the landed body and
        labels over it, and closes or comments nothing."""''','''@pytest.mark.parametrize("stale", ["text and labels", "text"])
    def test_an_issue_github_closed_before_close_gets_the_landed_text_and_labels(
        tmp_path, gh, capsys, stale
    ) -> None:
        """Bug 2026-12-31-54 (792 R9): GitHub closed the issue as the `Close` commit reached it, so it
        still holds the text and `stage: plan` it was opened with, or, where a sync set the labels
        since, the text alone. Close writes the landed body and labels over it, and closes or
        comments nothing."""''')
    s=s.replace('''    assert {"name": "stage: plan"} in issue["labels"], issue["labels"]
        issue["state"], issue["reason"] = "CLOSED", "completed"
        _put(state)''','''    assert {"name": "stage: plan"} in issue["labels"], issue["labels"]
        issue["state"], issue["reason"] = "CLOSED", "completed"
        if stale == "text":
            landed = ("sdlc", "tier: 1", "stage: shipped", "impact: none")
            issue["labels"] = [{"name": n} for n in landed]
        _put(state)''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k "github_closed_before_close" 2>&1 | grep -E "^E  .*Assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: {'sdlc', 'stage: plan', 'tier: 1'}
    E       AssertionError: assert ('<!-- sdlc:001-thing -->\n| Tier | Stage | Impact | Branch | Commit | Depends on | Updated |\n|---|---|---|---|---|---.../work/001-thing/</code> and is rewritten by the sdlc plugin at each stage. Edit the art
    2 failed, 246 deselected in 1.22s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "github_closed_before_close" 2>&1 | grep -E "^E  .*Assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert ('<!-- sdlc:001-thing -->\n| Tier | Stage | Impact | Branch | Commit | Depends on | Updated |\n|---|---|---|---|---|---.../work/001-thing/</code> and is rewritten by the sdlc plugin at each stage. Edit the art
    1 failed, 1 passed, 246 deselected in 1.04s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_archive.py tests/test_direct_landing.py -k "github_closed_before_close or direct_push_closed or already_closed_reads or already_mirrored" 2>&1 | grep -E "passed|failed"
Exit: 0
Stages: 0 0
Output:
    5 passed, 278 deselected in 3.17s

### Call 32

Command:
    grep -n "FILED_MARK\|585 R8\|someone filed" tests/test_register_github.py | head -20
Exit: 0
Stages: 0 0
Output:
    1688:    marker, then `FILED_MARK` alone on a line, then the filer's body byte for byte; no issue opened.
    1694:    mark = sdlc.register_github.FILED_MARK
    1701:    """585 R13: sync never retitles the change's issue someone filed: no `--title` edit, and the
    1716:    """585 R9: a change dropped from an issue someone filed gives it back as filed: its body the
    1746:    """585 R11: preflight's `closes` part names the change's own issue when someone filed it
    1791:    takes it still has their body kept below `FILED_MARK`: what decides is the member's entry."""
    1799:    mark = sdlc.register_github.FILED_MARK
    1823:    window, the issue someone filed holds no entry yet; a seed marker its filer planted in the body
    1858:    the open register, so preflight can't tell whether someone filed it: `filed_unread` says so for
    1913:    someone filed records that issue in the records ledger while it can be read, once, so the
    2262:    """An idea held on the issue someone filed keeps that issue's title and body through a
    2287:    """An idea held on the issue someone filed, its `Issue:` line dropped by one edit, keeps the
    2800:    """R10: a bug held on the issue someone filed, renamed for a teammate's id, has only its

### Call 33

Command:
    sed -n 1660,1745p tests/test_register_github.py
Exit: 0
Output:
        intent.write_text(intent.read_text() + "\n## Dropped\n\nNot wanted now.\n", encoding="utf-8")
        assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
        capsys.readouterr()
        assert sdlc.cmd_sync(root, "010") == 0, capsys.readouterr()
        issue = _issues(gh())[10]
        assert (issue["state"], _labels(issue), issue["body"]) == ("OPEN", seed, FILED_BODY), issue
        code, out = ta._close(root, capsys, "010")
        assert code == 0, out
        issue = _issues(gh())[10]
        assert (issue["state"], _labels(issue), issue["body"]) == ("OPEN", seed, FILED_BODY), issue
        assert sdlc.register_github.seed_of(root, 10)[0] == "2026-12-02-1"
        # `new` failing after it took the issue gives the filer's body back.
        monkeypatch.setattr(sdlc, "_add_worktree", lambda *a: (None, "boom"))
        code, said = _new(root, capsys, "keep-pins-again", "2026-12-02-1")
        assert code == 1 and "gave back" in said, said
        issue = _issues(gh())[10]
        assert (issue["state"], _labels(issue), issue["body"]) == ("OPEN", seed, FILED_BODY), issue


    def test_preflight_names_a_filed_own_issue(tmp_path, gh, capsys, monkeypatch) -> None:

### Call 34

Command:
    sed -n 1786,1822p tests/test_register_github.py; grep -n "^def _issues\|^def _labels\|^def _seeded\|^FILED_BODY\|^def _put\|^def _state" -A4 tests/test_register_github.py | head -40
Exit: 0
Stages: 0 0
Output:
    109-        json.dumps({"issues": issues, "calls": [], "clock": 100}), encoding="utf-8"
    110-    )
    --
    149:def _labels(issue: dict) -> set[str]:
    150-    return {lb["name"] for lb in issue["labels"]}
    151-
    152-
    153-# ---------------------------------------------------------------- R1
    --
    1238:def _issues(state: dict) -> dict[int, dict]:
    1239-    return {i["number"]: i for i in state["issues"]}
    1240-
    1241-
    1242-def _new(root: Path, capsys, slug: str, seed: str, worktree: bool = True) -> tuple[int, str]:
    --
    1552:FILED_BODY = "They vanish.\r\n\r\nSteps: pin one, reload.\n"
    1553-FILED_BUG = ("## [2026-12-02-1] [bug] Pinned drafts vanish\nSeverity: med\nPriority: high\n"
    1554-             "Issue: #10\n\nA pinned draft is gone after a reload.\n")  # fmt: skip
    1555-
    1556-

### Call 35

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "filed_issue_github_closed" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 169 deselected in 1.42s

### Call 36

Command:
    grep -n "        body = self._body(issue, change)" scripts/trackers/github.py
Exit: 0
Output:
    1695:        body = self._body(issue, change)
    1890:        body = self._body(issue, change)

### Call 37

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "filed_issue_github_closed" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'number': 10, 'title': 'pinned drafts gone??', 'url': 'https://github.com/o/r/issues/10', 'state': 'CLOSED', ...}
    E       assert ('<!-- sdlc:010-keep-pins -->\n| Tier | Stage | Impact | Branch | Commit | Depends on | Updated |\n|---|---|---|---|---...k/010-keep-pins/</code> and is rewritten by the sdlc plugin at each stage. Edit the artifacts, not this
    E        +  where False = <built-in method endswith of str object at 0x7b2ad10c00>('\n<!-- sdlc:filed -->\nThey vanish.\r\n\r\nSteps: pin one, reload.\n')

### Call 38

Command:
    python3 - <<'EOF'
    p='tests/test_register_github.py'
    s=open(p).read()
    s=s.replace('''    _set_impact = folder / "intent.md"
        _set_impact.write_text(_set_impact.read_text().replace("impact:\\n", "impact: none\\n", 1))''','''    intent = folder / "intent.md"
        intent.write_text(intent.read_text().replace("impact:\\n", "impact: none\\n", 1))''')
    open(p,'w').write(s)
    EOF
    grep -n 'intent = folder / "intent.md"' tests/test_register_github.py | head -3; uv run --group dev pytest -q tests/test_register_github.py -k "filed_issue_github_closed" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1300:    intent = folder / "intent.md"
    1377:    intent = folder / "intent.md"
    1725:    intent = folder / "intent.md"
    1 passed, 169 deselected in 1.26s

### Call 39

Command:
    grep -n "_managed\|_wanted\|put_back\|_finish_direct\|_pr_waiting\|fix_trailers" tests/test_modules.py | head -20
Exit: 0
Stages: 0 0
Output:
    879:    ("closing.py", "fix_trailers"): HISTORY,
    3204:def test_landed_tip_reads_a_put_back_tip() -> None:

### Call 40

Command:
    sed -n 840,900p tests/test_modules.py; grep -n "^def test.*live\|^def test.*placed\|^def test.*where_each\|HISTORY =" tests/test_modules.py | head
Exit: 0
Stages: 0 0
Output:
        ("retro.py", "_skip"): LEAVES_OUT,
    }


    def _names_the_register(tree: ast.Module) -> set[str]:
        """Each top-level function, class or assignment in `tree` whose code, docstrings aside,
        holds `INBOX`, `register_path` or a string with `inbox.md` in it."""
        found = set()
        for top in tree.body:
            prose = {
    713:def test_the_named_code_lives_in_its_module(script: Path, module: Path, names: set[str]) -> None:
    733:def test_close_push_and_the_lock_live_in_closing() -> None:
    738:def test_the_update_check_lives_in_updates() -> None:
    858:HISTORY = "reads what a commit held, which stays a file whatever the backend"
    1029:def test_the_landing_lives_in_landing() -> None:
    1034:def test_the_train_lives_in_train() -> None:
    1042:def test_the_patch_round_lives_in_patch_round() -> None:
    1254:def test_the_run_state_lives_in_run_state() -> None:
    1264:def test_the_evidence_lives_in_evidence() -> None:
    1317:def test_the_park_and_readiness_live_in_parking() -> None:

### Call 41

Command:
    sed -n 640,740p tests/test_modules.py; sed -n 1025,1042p tests/test_modules.py
Exit: 0
Output:
        """312 R1: the update check is `updates.py`'s, and the readers other modules share stay in
        `sdlc.py`, none of them taken by the module."""
        long = {path.name: found for path in LANDING_WAYS if (found := _too_long(_tree(path)))}
        assert not long, f"over 100 lines: {long}"


    def test_the_landing_lives_in_landing() -> None:
        """R2, by its own name."""
        test_the_named_code_lives_in_its_module(FACTORY_PY, LANDING_PY, LANDING_NAMES)


    def test_the_train_lives_in_train() -> None:
        """500 R2: every train name is `train.py`'s, and neither `landing.py` nor `factory.py`
        defines one."""
        test_the_named_code_lives_in_its_module(FACTORY_PY, TRAIN_PY, TRAIN_NAMES)
        in_landing = TRAIN_NAMES & _defined(_tree(LANDING_PY))
        assert not in_landing, f"landing.py still defines {sorted(in_landing)}"


    def test_the_patch_round_lives_in_patch_round() -> None:

### Call 42

Command:
    grep -n "^def \|^RUN_STEPS\|^[A-Z_]* = " plugins/factory/scripts/train.py | head -150
Exit: 0
Stages: 0 0
Output:
    2973:def _marshal_calls(state: dict) -> list[dict]:
    2977:def _call_for(state: dict, failure: str | None) -> dict | None:
    2984:def _next_call(folder: Path, state: dict) -> int:
    2995:def _record_failure(state: dict, key: str, cause: str, hit: str) -> dict | None:
    3009:def _loops(state: dict, row: dict | None) -> bool:
    3019:def _marshal_due(state: dict, failure: str | None) -> bool:
    3025:def _ask_marshal(state: dict, trees: dict[str, Path], why: str, name: str,
    3038:def _settled(call: dict | None, kind: str | None = None) -> bool:
    3043:def marshal_check(main: Path, cfg: dict, state: dict, trees: dict[str, Path], call: dict,
    3079:def _order_names(state: dict, idents: list[str]) -> tuple[list[str], str | None]:
    3090:def order_refusal(cfg: dict, state: dict, idents: list[str]) -> str | None:
    3128:def _red_record(state: dict, trees: dict[str, Path], red: dict) -> Path | None:
    3137:def _red_tail(state: dict, trees: dict[str, Path], red: dict) -> list[str]:
    3148:def _own_reds(trees: dict[str, Path], name: str, red: dict) -> list[str]:
    3165:def _own_from(state: dict, trees: dict[str, Path], name: str) -> str | None:
    3174:def _own_paths(state: dict, trees: dict[str, Path], name: str) -> set[str]:
    3190:def _names_path(line: str, paths: set[str]) -> bool:
    3197:EVIDENCE_MIN = 12
    3200:def _whole_lines(lines: list[str]) -> set[str]:
    3205:def _fault_refusal(state: dict, trees: dict[str, Path], call: dict, name: str,

### Call 43

Command:
    sed -n 1233,1400p plugins/factory/scripts/train.py
Exit: 0
Output:
                    return asking("plan", live[0], None)
        # 0b. A round the train opened on a live change, running or done and not yet amended in, takes
        # its next step before anything else in the train moves (581 R9, R14); a stopped one halts the
        # train for the person; a done one's kept lines are the next round's (R8); an empty round on a
        # red gates its prefix once more (R10).
        if state["by"] in TRAIN_PATCHERS:
            for name in live:
                tree = trees.get(name)
                if tree is None:
                    continue  # step 1 stops on it
                folder = tree / factory.work_rel(tree) / name
                step = _round_step(tree, folder, state, cfg)
                if upper := _paired_above(state, trees, name):
                    # A pair's two rounds, read together (614 R5, R7, R8, R11).
                    said = _pair_step(state, cfg, trees, name, upper, step)
                    if said is None:
                        continue
                    name, step = said["change"], said["step"]
                    tree = trees[name]
                    folder = tree / factory.work_rel(tree) / name

### Call 44

Command:
    grep -rn "RUN_STEPS" plugins/factory/scripts/*.py | head; grep -n "def member_state" -A30 scripts/run_records.py
Exit: 0
Output:
    1798-
    1799-# A change's stage (523), its intent's `stage:` line, which is the state: no function gives it. The
    1800-# states are in the order a change goes through them, `spike` aside, which is entered from any open
    1801-# stage and left to any (nothing records which it came from, so the table can't say `back`). `by
    1802-# hand` is a person's, or a skill's, edit of the line. A hand-built change ships from whatever
    1803-# stage its line says, since nothing moves that line between `plan` and `shipped`. `stays` is each
    1804-# stage a command may run in without moving it. The guards, each read where its step is taken:
    1805-# `starts` (a build) and `holds` by tier and stage, `patches` (a patch round), `prechecks`, `lands`
    1806-# and `closes`; `owes_spec` and `owes_plan` are the stages a Tier 2 owes each file at, and
    1807-# `owes_plan_by` the builds that owe the plan (`built_by()`, 597): a factory build's is its
    1808-# builder's choice. Where a restart or an upgrade may begin is `starts_from()`.
    1809-# `tests/test_stage_lifecycle.py`.
    1810-_OPEN = ("plan", "spike", "design", "build", "test", "ship")
    1811-STAGE_LIFECYCLE = {
    1812-    "states": (*_OPEN, "shipped", "dropped"),
    1813-    "transitions": (
    1814-        (None, "plan", "new"),
    1815-        *(
    1816-            (source, to, by)
    1817-            for source, to in (

### Call 45

Command:
    sed -n 3770,3830p plugins/factory/scripts/train.py; sed -n 3960,4200p plugins/factory/scripts/train.py
Exit: 0
Output:
                print(f"train: {' '.join(argv)} met git's lock: trying again", file=sys.stderr,
                      flush=True)  # fmt: skip
                time.sleep(LOCK_WAIT)
                factory._git_forget()
                results[i] = _run_group(main, [(argv, cwd)])[0]
                tries += 1
        return results


    # A SIGKILL of the loop alone, not its process group, leaves the step it started running (nit
    # 2026-11-18-69): an agent, a gate or a close lives on as an orphan. The run lock is held on the
    # loop's own descriptor, which no child inherits, so it goes with the loop, and a second `--run`
    # can start while the orphan still writes. The one guard is the loop's own: the same step named
    # twice with nothing changed stops it. The way out is to kill the group, as the kill tests do.
    def _run_loop(main: Path) -> int:
        """Read the train, take the step it names, read again: until `done`, or the first stop
        (R4), a cancel between steps (R7), or the same step named twice with nothing changed. With
        no memo open (`factory.git_memo_off()`, 385 R4): each step opens its own."""
        with factory.git_memo_off():
            return _run_steps(main)

### Call 46

Command:
    sed -n 4200,4400p plugins/factory/scripts/train.py
Exit: 0
Output:
        for row in (factory._git(root, "ls-files", "-u", "-z") or "").split("\0"):
            meta, tab, path = row.partition("\t")
            parts = meta.split()
            if tab and len(parts) == 3 and parts[2] in ("2", "3"):
                entry = found.setdefault(path, ["-", "-", "-", "-"])
                entry[int(parts[2]) - 2], entry[int(parts[2])] = parts[1], parts[0]
        return found


    def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
        """`LAND_RESOLUTION` for round `n`: each path's kept stage ids and its resolved file's blob,
        written into the object store (`hash-object -w`) so a later stack can replay it. Its ledger
        line goes first; a record the ledger can't vouch for is never written."""
        lines = [f"land-{n}"]
        for path, ids in kept.items():
            ours, theirs = ids[:2]
            there = (root / path).is_file()
            blob = factory._git(root, "hash-object", "-w", "--", path) if there else None
            lines.append(f"{ours} {theirs} {blob or '-'} {path}")
        text = "\n".join(lines) + "\n"

### Call 47

Command:
    grep -n "^def _run_plan" plugins/factory/scripts/train.py; sed -n "$(grep -n '^def _run_plan' plugins/factory/scripts/train.py | cut -d: -f1),+40p" plugins/factory/scripts/train.py
Exit: 0
Output:
        if nxt == "stop":
            return stop(reading.get("reason") or "the train stopped", f"{PUT_BACK}, then {RERUN}")
        if nxt == "reask":
            roles = (reading.get("verdict") or {}).get("reask") or []
            asks = ", ".join(f"factory.py agent {num} --task land-reask --role {r}" for r in roles)
            return stop(
                f"{name}'s landing reply from {', '.join(roles)} still won't read after its mend: "
                "asking afresh is a fresh session of each, a paid run, behind your prompt",
                f"{asks}, then {RERUN}; or {RERUN} to leave {num} out",
            )
        if nxt == "accept":
            # Read again from `checks.md` as it is now, just before the run (R9): a file edited since
            # the reading is never run on the reading's word.
            said, now = reading.get("checks") or {}, _clearance_now(main, reading)
            if not (said.get("clear") and now["clear"]):
                why = now["why"] if said.get("clear") else said.get("why") or now["why"]
                return stop(
                    f"{why}: {name}'s acceptance checks run again on it as stacked, behind your prompt",
                    f"factory.py accept {num}, then {RERUN}",

### Call 48

Command:
    sed -n 1975,2000p plugins/factory/scripts/train.py; sed -n 2889,2958p plugins/factory/scripts/train.py
Exit: 0
Output:
                                  for n in handed]  # fmt: skip
        return factory.emit(out)


    # ---------------------------------------------------------------- the marshal (596)
    #
    # A read-only agent that rules on the steps a fixed rule can't see across changes: the train's
    # order before anything is stacked (`plan`), another patch round on a change (`round`), a failure
    # whose pair (the change whose train round was amended last, the change it hit) repeats (`loop`),
    # a second resolution of a change's conflicts (`resolution`), and the change a red tip is at fault
    # for, before any bisect (`fault`). Only while two or more changes are live, and only in a state
    # `train --begin` wrote since (`marshal_on()`, R19). Each call is named once as the step
    # `marshal`, run by `agent <NNN> --task marshal` in that change's worktree, and its reply read at
    # the next reading (`_settle_call()`): checked (`marshal_check()`), recorded beside it
    # (`run_records.MARSHAL_CHECKED`), then acted on or fallen back from. A reply the ledger doesn't
    # vouch for stops the train. The script takes every step.


    # Why the train calls the marshal (R6, R8, R24), and the answers each call takes (R11).
    MARSHAL_WHYS = ("plan", "round", "loop", "resolution", "fault")

### Call 49

Command:
    grep -n "^def _land_close_step\|^def _direct_closed\|^def _pr_waiting\|^def _close_here\|^def _approved\|^def _close_check\|^def closed_on_base\|^def finished\|^def _pr_first\|^def _close_guards\|^def _pr_propose\|^def _direct_close\b\|^def _direct_close(" plugins/factory/scripts/landing.py
Exit: 0
Output:
    4147:def _land_close_step(root: Path, ident: str) -> int:
    4178:def _close_guards(root: Path, folder: Path) -> int | None:
    4268:def _close_here(root: Path, main: Path, folder: Path, ident: str, named: tuple | None) -> int:
    4327:def _pr_first(root: Path, folder: Path, state: dict | None, member: str | None) -> int | None:
    4353:def _close_check(main: Path, num: str) -> tuple[int, dict | None, str]:
    4358:def _approved(state: dict, name: str, shown: dict) -> tuple[list[str] | None, str | None]:
    4387:def _pr_propose(root: Path, main: Path, folder: Path, named: tuple | None) -> int:
    4461:def _pr_waiting(root: Path, folder: Path, state: dict, shown: dict | None = None) -> int:
    4615:def _direct_close(root: Path, main: Path, folder: Path, named: tuple) -> int:
    4655:def _direct_closed(
    4708:def closed_on_base(main: Path, state: dict, name: str) -> str | None:
    4743:def finished(main: Path, state: dict, mine: dict, close: str) -> None:

### Call 50

Command:
    sed -n 4147,4460p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if code or (closed or {}).get("state") != "proposed":
            why = "; ".join((closed or {}).get("refusals") or []) or said.strip()[-300:]
            return factory.emit({"change": name, "refusals": [why or f"close exited {code}"],
                                 "way_on": _way_on(num)}, 1)  # fmt: skip
        mine["proposed"] = {**_proposal(closed), "commits": commits}
        mine.pop("proposing", None)
        mine.pop("reproposes", None)
        out = {"change": name, "state": "proposed", "pr": closed.get("pr"),
               "next": closed.get("next"), "done": closed.get("done") or []}  # fmt: skip
        # A fixed bug close couldn't read (780), kept until the run that finishes the change says it.
        if unknown := closed.get("fixes_unknown"):
            mine["fixes_unknown"] = out["fixes_unknown"] = unknown
        factory.train.write_train(main, state)
        return factory.emit(out)


    def _own_commits(tree: Path, base: str) -> int:
        """How many commits the change's branch holds past the base branch: what close proposes."""
        count = factory._git(tree, "rev-list", "--count", f"refs/heads/{base}..HEAD")
        return int(count) if count and count.isdigit() else 0

### Call 51

Command:
    sed -n 4461,4780p plugins/factory/scripts/landing.py
Exit: 0
Output:
            state["expected"] = tip
            state["base_tip"] = mine["stacked"]
        else:
            state["moves"] += 1
            state["base_tip"] = state["expected"] = tip
            for name in factory.train.train_live(state):
                state["changes"][name]["stacked"] = None
        factory.train.write_train(main, state)


    def released_by(root: Path, closed: str, problems: list[str] | None = None) -> list[dict]:
        """The holds closing change `closed` released (303 R8), for `land --close`: each open change,
        by name, whose `runs/held.md` names `closed` and has no id still waiting (`dep_states()`),
        as `change` and `approves` (None for a plain or spent hold), and, for an approving one,
        `starts` and `why` from `release_state()` on `start`'s reading of it (`_start_out()`); and
        `instructions`, the person's open lines in the supervisor ledger naming it (434 R11), each
        problem reading that ledger added to `problems`. Reads only, and starts nothing: the
        supervisor waiting on the hold, or the person, starts it."""
        base = factory._base(root)
        lines, said = factory.open_instructions(root, base)

### Call 52

Command:
    wc -l tests/test_land_direct_train.py tests/test_land_pr.py tests/test_train_loop.py tests/test_train.py tests/test_status.py; sed -n 1,140p tests/test_land_direct_train.py
Exit: 0
Output:
        "only after a resolved conflict or a red gate (a full-depth behaviour review "
        "passed round 1)\n\n002-bb — bb\n  Impact: minor (its approver's)\n  Review: "
        "behaviour at landing only after a resolved conflict or a red gate (a full-depth "
        "behaviour review passed round 1)"
    )
    TODAY = {
        "pr": {
            "question": (
                "Yes proposes 2 changes in this order, 001-aa, 002-bb: each committed, stacked "
                "on main, gated once at the tip, and proposed one pull request at a time, each "
                "finished once GitHub merges it. A red or a kept change is patched in place, up "
                "to 3 rounds a change. The marshal may change the order (dependencies kept), put "
                "back a change that can't land on these terms, or stop the train for you.\n⚠ "
                "001-aa: land.auto is off on the base branch.\n⚠ 002-bb: land.auto is off on the "
                "base branch.\nApprove, on the full terms show the details prints? (yes / yes, "
                "with a change / show the details / leave one out)"
            ),
            "details": (
                "Propose 2 changes in this order, 001-aa, 002-bb, each shipped with its "
                "approver's impact as shown, or the one you give, committed, stacked in this "

### Call 53

Command:
    grep -n "^def \|^@pytest" tests/test_land_direct_train.py | sed -n 1,200p
Exit: 0
Stages: 0 0
Output:
    505:@pytest.mark.parametrize("by", ["person", "auto"])
    506:def test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session(
    526:def test_only_a_direct_train_records_its_way(tmp_path, fake, remote, capsys) -> None:
    545:def _direct_train(tmp_path, capsys, config: str = lp.PR + DIRECT_ROLE):
    553:def _closes(calls: list[list[str]]) -> list[list[str]]:
    558:def _body(repo, sha: str) -> str:
    562:def test_a_direct_train_lands_each_change_with_no_pull_request(
    604:def _at_close(root, capsys) -> dict:
    610:@pytest.mark.parametrize("case", ["role lowered", "deploy", "fold"])
    611:def test_a_direct_train_stops_rather_than_proposing(
    651:def test_a_change_the_marshal_adds_to_a_direct_train_is_proposed(
    681:def _stopped_after_the_push(root, capsys, monkeypatch) -> None:
    692:def remote_of(root):
    696:def test_a_direct_close_stopped_after_its_push_is_finished_on_rerun(
    720:def test_a_lost_race_stops_the_direct_train_cleanly(
    757:def test_stop_and_eject_leave_a_change_handed_to_close(
    777:def test_a_direct_close_the_train_never_heard_finish_is_recorded_landed(
    797:def _marked(reading, capsys, monkeypatch) -> None:
    813:def test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh(
    832:def test_a_mark_whose_check_won_t_read_is_kept(tmp_path, fake, remote, capsys, monkeypatch) -> None:

### Call 54

Command:
    sed -n 464,475p tests/test_land_direct_train.py; sed -n 545,845p tests/test_land_direct_train.py
Exit: 0
Output:
        assert len(closes) == 1 and closes[0][:5] == ["close", "001", "--way", "direct", "--approved"]
        mine = factory.read_train(root)["changes"]["001-aa"]
        assert mine["landed"] and "direct" not in mine, mine
        assert "Close 001-aa" in lp._git(remote, "log", "--format=%s", "main")


    def test_a_mark_whose_check_won_t_read_is_kept(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R11: a marked change whose `close --check` can't be read keeps its mark, closes nothing,
        and stops naming `/sdlc:close <NNN>`."""
        root = _direct_train(tmp_path, capsys)
        reading = _at_close(root, capsys)
        _marked(reading, capsys, monkeypatch)
        monkeypatch.setattr(landing, "_close_check", lambda main, num: (1, None, "no JSON here"))
        calls = lp._spy(monkeypatch)
        there = lp._git(remote, "rev-parse", "main")
        code, out = lp._close(reading, capsys)
        assert code == 1 and out["way_on"] == "/sdlc:close 001", out
        assert "no JSON here" in out["refusals"][0], out
        assert not _closes(calls) and lp._git(remote, "rev-parse", "main") == there
        assert factory.read_train(root)["changes"]["001-aa"]["direct"] == {"commits": 1}

### Call 55

Command:
    grep -n "FAKE_GH_FAIL\b\|FAKE_GH_FAIL_AFTER\|FAKE_GH_FAIL\"" tests/fake_gh.py | head; grep -n "def fail\|FAIL_AFTER" -A12 tests/fake_gh.py | head -50
Exit: 0
Stages: 0 0
Output:
    309:    # FAKE_GH_FAIL=all fails every call, as a signed-out gh or a dead network would (590).
    393:        # FAKE_GH_FAIL=comment-edit refuses it, nothing changed (737).
    240:    # FAKE_GH_FAIL_AFTER=n: the nth call that writes does its write, then fails, as a network
    241-    # that drops GitHub's answer would (558).
    242-    writes = ("issue create", "issue edit", "issue comment", "issue close")
    243-    if " ".join(args[:2]) in writes or (args[:1] == ["api"] and "--method" in args):
    244-        st["writes"] = st.get("writes", 0) + 1
    245:        fail_now = st["writes"] == int(env.get("FAKE_GH_FAIL_AFTER") or 0)
    246-    else:
    247-        fail_now = False
    248-
    249-    def done(code=0, out=None):
    250-        if fail_now and code == 0:
    251-            save()
    252-            warn("boom: the answer was lost")
    253-            raise _Exit(1)
    254-        _done(code, out)
    255-
    256-    def shaped(i, keys):
    257-        # The fields in gh's shapes: objects and connections, not what the state keeps.

### Call 56

Command:
    sed -n 185,240p tests/fake_gh.py; sed -n 300,330p tests/fake_gh.py
Exit: 0
Output:
            warn("boom: gh can't reach GitHub")
            done(1)
        # An edit carrying this flag fails, as GitHub refuses one field and not the rest.
        flag = env.get("FAKE_GH_FAIL_FLAG", "")
        if flag and args[:2] == ["issue", "edit"] and flag in args:
            warn(f"refused {flag}: missing required scopes [project]")
            done(1)
        if args[0] == "label":
            done()
        if args[:2] == ["run", "list"]:
            # The workflow runs the state holds, as `gh run list --json` gives them; the tracker
            # keeps only the tip's own. FAKE_GH_SLEEP hangs first, as a slow network does.
            sleep = float(env.get("FAKE_GH_SLEEP") or 0)
            if sleep > 0:
                hang("sleep", sleep)
            if fail == "run":
                warn("boom")
                done(1)
            done(out=st["runs"] if isinstance(st.get("runs"), str) else json.dumps(st.get("runs", [])))
        if args[:2] == ["auth", "token"]:

### Call 57

Command:
    grep -n "^def \|^[A-Z_]* = " scripts/closing.py | head -150
Exit: 0
Stages: 0 0
Output:
    2664:def landing_pull(main: Path, cfg: dict, check_only: bool) -> dict | None:
    2738:def _commands(plans: dict) -> dict:
    2748:def _commands_key(commands: dict, fold: dict | None = None) -> str:
    2759:def _local_ahead(c: _Close) -> list[str]:
    2776:def _others_commits(
    2793:def _no_rebase_merge(c) -> str | None:
    2809:def _git_bytes(main: Path, *args: str, data: bytes | None = None, env: dict | None = None):
    2816:def _git_said(main: Path, *args: str, env: dict | None = None) -> str | None:
    2822:def _fitted(body: str, folder: str) -> str:
    2845:def proposed_entry(main: Path, close: str) -> tuple[dict | None, str | None]:
    2870:def adopt_proposal(
    2911:def _push_change(
    2939:def _save(c: _Close, **more) -> str | None:
    2956:def _forget_proposal(c: _Close) -> None:
    2977:def _seen(answer: dict, **more) -> dict:
    2982:def _move_base(c: _Close) -> str | None:
    2989:def _ff_base(main: Path, trunk: str, tip: str | None) -> str | None:
    3001:def _replayed(main: Path, commit: str, base: str, onto: str) -> tuple[str | None, str | None]:
    3021:def _drops_apart(main: Path, cfg: dict, branch: str) -> bool:
    3030:def drop_clause(main: Path, cfg: dict, branch: str) -> str:

### Call 58

Command:
    sed -n 1482,1720p scripts/closing.py
Exit: 0
Output:
                planned = {"file": [], "retire": [], "gone": [], "refusals": [f"can't be read: {e}"]}
            report["register"] = {k: planned[k] for k in ("file", "retire", "gone")}
            _say_renumbered(report, planned.get("renumbered") or {}, False)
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

### Call 59

Command:
    sed -n 1872,2210p scripts/closing.py
Exit: 0
Output:
        for ref in resolve:
            if ref in there and (left := sdlc._git_err(main, "update-ref", "-d", ref)):
                report.setdefault("resolve_refs", []).append(f"{ref} kept: {left}")
        return None


    def _step_push(c: _Close) -> None:
        # Never a refusal: the change has landed, and publish pushes what this couldn't. In `done`
        # only once it went, so `done` never says main is on the remote when it isn't.
        sent = sdlc._unpushed(c.main, c.cfg)
        if err := _push(c.main, c.plan["remote"], f"refs/heads/{c.trunk}"):
            c.report["push_failed"] = (
                f"{err}; /sdlc:publish pushes it, or set [git] push = [] to leave it to publish"
            )
            return
        c.plan["closed"] = sent["closes"] if sent else []
        c.report["done"].append("push")


    def _step_deploy(c: _Close) -> None:

### Call 60

Command:
    sed -n 1102,1218p scripts/closing.py
Exit: 0
Output:
                    return undo(args[0], made.stderr.strip() or made.stdout.strip())
        return None


    def _register_beside(main: Path, branch: str, register, plan: dict, kept: tuple | None = None):
        """The file register's half of `_close_commit()`: what the commit stages (`files()`, even
        unchanged, so the index holds close's text and nothing another session may have staged
        meanwhile), and close's edits made on the working copy beside another session's: `(staged,
        put_back, why the working copy was left as it was)`."""
        staged = register.files(plan)
        beside = _branch_register_plan(main, branch, None, kept, plan.get("renumbered") or {})
        put_back, why = None, "; ".join(beside["refusals"])
        if not why:
            put_back, why = register.write(main, beside)
        return staged, put_back, why


    # Set on a close that another close handed off to: `home` once it runs main's script, `merged` once
    # it runs the code its own merge brought. Read only here, so a handoff never loops.
    HANDOFF_ENV = "SDLC_CLOSE_RAN"

### Call 61

Command:
    grep -n "^def \|^[A-Z_]* = " scripts/land_change.py
Exit: 0
Output:
    1761:def _found(name: str, state: bool | None, do: str) -> dict:
    1768:def _numbers_line(main: Path, found, unread: str | None) -> dict:
    1788:def _merge_requirements(found, trunk: str, unread: str | None) -> dict:
    1798:def _required_line(read: dict, trunk: str, named: list[str]) -> dict:
    1817:def _waits_line(read: dict, trunk: str) -> dict:
    1835:def _part_closed(main: Path, trunk: str) -> list[str]:
    1845:def _base_line(main: Path, trunk: str, remote: str) -> tuple[dict, str | None]:
    1863:def _base_said(main: Path, trunk: str, remote: str, theirs: str, ours: str | None) -> dict:
    1880:LAND_DAYS = 90
    1881:LAND_TEAM = 2
    1882:LAND_FACTS_TIMEOUT = 15.0
    1883:LAND_FACTS = ("requires_pr", "protected", "organisation", "authors")
    1886:def _any(*values: bool | None) -> bool | None:
    1891:def _all(*values: bool | None) -> bool | None:
    1896:def land_advice(facts: dict) -> tuple[str | None, str]:
    1923:def _land_facts(found, trunk: str | None, away: str | None, target: str) -> dict:
    1942:PR_DEFAULT_DIRECT = "admin"
    1943:AUTO_MERGE_OFFER = 'and turn on "Allow auto-merge" in the repo\'s settings on GitHub'
    1946:def _pr_defaults(found, allows: dict, github: bool) -> dict:
    1968:def cmd_pr_check(root: Path, setup: bool = False) -> int:

### Call 62

Command:
    sed -n 52,146p scripts/land_change.py; sed -n 213,260p scripts/land_change.py
Exit: 0
Output:
            c.entry = {**entry, "number": answer["number"], "url": answer["url"]}
        c.answer = answer
        return None


    def _landed_on(c: sdlc.closing._Close) -> str | None:
        """The base branch's commit the merged change sits on, or None while this repo doesn't hold
        it: the one before the change's first commit, or before the one commit a wrong merge made."""
        sha = (c.answer or {}).get("sha")
        if not sdlc.closing._held_here(c.main, sha):
            return None
        ours = sdlc._git(c.main, "show", "-s", "--format=%s", sha) == f"Close {c.branch}"
        back = int((c.entry or {}).get("commits") or 1) + 1 if ours else 1
        return sdlc._git(c.main, "rev-parse", "--verify", "-q", f"{sha}~{back}")


    def _plans(c: sdlc.closing._Close) -> dict:
        """The deploy and the cleanup this change's landing runs, `{deploy, cleanup}`, each its plan
        or None, from the config on the base branch as it was before the change: where it merged, or,
        until it has, the newest base branch this repo holds."""

### Call 63

Command:
    sed -n 1004,1120p scripts/land_change.py; sed -n 1383,1575p scripts/land_change.py
Exit: 0
Output:
        lacks = held and sdlc._git(c.main, "merge-base", "--is-ancestor", close, c.tip) is None
        ran = sdlc.closing._commands(_plans_at(c, entry["base"]))
        if lacks:
            names = ["forget"]
        else:
            names = [name for name, _ in _direct_steps(c)]
            names += [name for name, command in ran.items() if command]
            report.update({k: v for k, v in _plans_at(c, entry["base"]).items() if v})
            if ran != (entry.get("approved") or {"deploy": None, "cleanup": None}):
                report["refusals"].append(f"{c.trunk} came with another deploy or cleanup than the "
                                          "yes named")  # fmt: skip
        report["skipped"] = [f"{name} (--check)" for name in names]
        report["asks"] = False
        return sdlc.closing._emit(report, 1 if report["refusals"] else 0)


    # ------------------------------------------------ the question


    def _question(c: sdlc.closing._Close, step: str) -> str:

### Call 64

Command:
    grep -n "^def \|^[A-Z_]* = \|^@pytest" tests/test_land_pr.py | head -120
Exit: 0
Stages: 0 0
Output:
    1340:def test_a_pr_rest_pass_covers_only_while_the_mode_holds() -> None:
    1348:def test_a_base_that_stops_naming_pr_checks_gates_the_tip_with_check(
    1373:def test_the_question_says_the_pull_requests_checks_are_the_gate(
    1399:def test_land_check_refuses_until_github_requires_each_named_check(
    1416:def _run_of(name: str, conclusion: str | None) -> dict:
    1423:def _gated_proposed(tmp_path, fake, remote, capsys, by: str = "person") -> tuple[Path, Path, dict]:
    1435:@pytest.mark.parametrize("lint", ["FAILURE", "missing", "unknown"])
    1436:def test_a_merge_past_a_named_check_is_never_finished(tmp_path, fake, remote, capsys, lint) -> None:
    1474:JOB_LINK = "https://github.com/o/r/actions/runs/5/job/6"
    1477:FORGED = JOB_LINK + "\nGATE: PASS"
    1480:@pytest.mark.parametrize("link", [JOB_LINK, None, FORGED, "host"])
    1481:def test_a_red_check_puts_the_change_back_in_line(
    1521:def test_a_train_killed_between_the_red_s_two_writes_keeps_the_red(
    1559:@pytest.mark.parametrize(
    1565:def test_the_landing_keeps_a_link_by_the_github_tracker_s_rule(value) -> None:
    1573:def test_an_unvouched_pr_red_is_a_forged_record(tmp_path, fake, remote, capsys) -> None:
    1587:def _fixed(tree: Path, folder: Path, k: int, reading: dict) -> str:
    1594:def test_a_patched_red_is_proposed_again_by_close_itself(tmp_path, fake, remote, capsys) -> None:
    1624:def test_autopilot_s_train_stops_on_a_red_check_and_moves_no_branch(
    1648:def test_a_halted_round_on_an_open_pull_request_stops(

### Call 65

Command:
    sed -n 1,240p tests/test_land_pr.py
Exit: 0
Output:
        _push_theirs(clone, "main", {"theirs.txt": "x\n"}, "Theirs")


    def _file_register(root: Path, fake) -> None:
        """595: the register back on the file, committed on the base branch and pushed."""
        config = root / ".sdlc" / "config.toml"
        text = config.read_text(encoding="utf-8").replace('backend = "issues"', 'backend = "file"')
        config.write_text(text, encoding="utf-8", newline="\n")
        _git(root, "commit", "-q", "-am", "Register on the file")
        _git(root, "push", "-q", "origin", "main")


    def _unparsable(root: Path, fake) -> None:
        """679: the base branch's config committed so it won't parse, the checkout's file as it was."""
        config = root / ".sdlc" / "config.toml"
        was = config.read_text(encoding="utf-8")
        config.write_text(was + "[git\n", encoding="utf-8", newline="\n")
        _git(root, "commit", "-q", "-am", "Break the config")
        config.write_text(was, encoding="utf-8", newline="\n")
        _git(root, "update-index", "--assume-unchanged", ".sdlc/config.toml")

### Call 66

Command:
    grep -n "def drive_train" -A40 tests/*.py | head -60
Exit: 0
Stages: 0 0
Output:
    tests/train_driver.py-92-    one over those worktrees' changes `by` auto or person, unless one is under way, by the person
    tests/train_driver.py-93-    once the question is asked (`ask_first()`).
    tests/train_driver.py-94-    `resolve(tree, files)` writes a resolution, unless the reading says it was `replayed` or
    tests/train_driver.py-95-    `retried`;
    tests/train_driver.py-96-    `review(folder, n, role)` a verdict (PASS by default); `arbitrate(folder, verdict)` the
    tests/train_driver.py-97-    arbiter's answer (every change dropped by default);
    tests/train_driver.py-98-    `mend(folder, n, role)` the role's reply again (a passing one by default), recorded in
    tests/train_driver.py-99-    `runs/mended` as `agent --task land-mend` records it; `reask(folder, n, role)` the reply a
    tests/train_driver.py-100-    fresh session gives when the person chose to ask it afresh (`mend`'s by default), recorded as
    tests/train_driver.py-101-    `agent --task land-reask` records it (264); `checks(folder, n)` the approver's
    tests/train_driver.py-102-    judgement of a changed `checks.md` under the `Judged:` line the script writes (`CHECKS:
    tests/train_driver.py-103-    HARMLESS` by default). A patch round the train opens (581) runs as the loop runs it:
    tests/train_driver.py-104-    `builder(tree, folder, k, reading)` stands in for the builder at `patch-build` and `patch-fix`
    tests/train_driver.py-105-    (it edits the worktree, and returns the report's text, `Patched.` with its evidence when it
    tests/train_driver.py-106-    returns None), `patch_review(folder, k, role)` for a reviewer at `patch-check` (PASS by
    tests/train_driver.py-107-    default), each reply recorded with the build it read, and `patch_arbitrate(folder, k,
    tests/train_driver.py-108-    verdict)` for its arbiter (every change dropped by default). A pair's upper round (614) takes
    tests/train_driver.py-109-    its step, under the reading's `with`, right after the lower's, and `patch-aside` runs `train
    tests/train_driver.py-110-    --aside`. `marshal(reading)` is the
    tests/train_driver.py-111-    marshal's reply to the call a reading names (596), filed where `agent --task marshal` files it

### Call 67

Command:
    sed -n 111,260p tests/train_driver.py; sed -n 504,600p tests/test_land_pr.py
Exit: 0
Output:
    def test_a_local_train_runs_close_alone(tmp_path, capsys, monkeypatch) -> None:
        """R4: with `land = "local"`, `land --close` runs `sdlc.py close <NNN>` alone: no `--check`
        and no `pr-check`, and the train lands as it always has."""
        root = _repo(tmp_path, config="")
        _ready(root, "aa"), _ready(root, "bb")
        assert _begin(root, capsys)[0] == 0
        calls = _spy(monkeypatch)
        reading = drive_train(factory, root, capsys, strict=True)[-1]
        assert reading["next"] == "done" and len(reading["landed"]) == 2, reading
        asked = [c for c in calls if c[0] in ("close", "pr-check")]
        assert asked == [["close", "001"], ["close", "002"]], asked


    def test_another_deploy_than_the_yes_stops_before_the_proposal(
        tmp_path, fake, remote, capsys
    ) -> None:
        """R7: once the base names a deploy the landing's yes didn't, `land --close` proposes nothing:
        the train stops with both commands named and `/sdlc:close <NNN>` the way on."""
        root = _repo(tmp_path)

### Call 68

Command:
    sed -n 663,740p tests/test_land_pr.py; sed -n 929,1000p tests/test_land_pr.py
Exit: 0
Output:
            code, out = _close(_to(root, capsys), capsys)
            assert code == 0 and out["state"] == "proposed", out
            _merge(tmp_path, remote, fake, a.name)
        kill(monkeypatch)
        with pytest.raises(KeyboardInterrupt):
            _close(_to(root, capsys), capsys)
        capsys.readouterr()
        pushed = _on_remote(remote, a.name)  # close pushed before every kill point
        for _ in range(4):  # each kill is once: the rerun is the train's own
            reading = _to(root, capsys)
            if reading.get("next") in (None, "done", "stop"):
                break
            if reading["next"] == "wait" and _open_prs(fake):
                _merge(tmp_path, remote, fake, a.name)
            code, out = _close(reading, capsys)
            assert code == 0, out
        assert reading.get("next") == "done", reading
        assert len(fake.created()) == 1, fake.created()
        assert fake()["prs"][0]["headRefOid"] == pushed, "the commit pushed before the kill, alone"
        assert _first_parent(root).count(f"Close {a.name}") == 1

### Call 69

Command:
    grep -n "held=" tests/test_pull_request.py tests/test_direct_landing.py tests/test_land_pr.py tests/test_land_direct_train.py | head -10; grep -n "^HELD\|^IDEA\|^SEED\b\|^NEW_IDEA" tests/test_pull_request.py
Exit: 0
Output:
    tests/test_pull_request.py:752:    _, branch = _shipped(root, held=ENTRY.format(id="2026-12-01-1", title="Held"))
    tests/test_pull_request.py:1052:    _, branch = _shipped(root, held=first + "\n" + second)
    tests/test_pull_request.py:1081:    _shipped(root, held=held)
    tests/test_pull_request.py:1222:    _, branch = _shipped(root, held=ENTRY.format(id="2026-12-01-1", title="Held"))
    tests/test_pull_request.py:1259:    _, branch = _shipped(root, held=ENTRY.format(id="2026-12-01-1", title="Held"))
    tests/test_pull_request.py:1286:    _, branch = _shipped(root, held=ENTRY.format(id="2026-12-01-1", title="Held"))
    tests/test_pull_request.py:1466:                       held=ENTRY.format(id="2026-12-01-1", title="One"))  # fmt: skip
    tests/test_pull_request.py:1468:                       held=ENTRY.format(id="2026-12-01-2", title="Two"))  # fmt: skip
    tests/test_pull_request.py:1556:        root, capsys, monkeypatch, held=ENTRY.format(id="2026-12-01-1", title="H")
    tests/test_pull_request.py:1608:        root, capsys, monkeypatch, held=ENTRY.format(id="2026-12-01-1", title="H")

### Call 70

Command:
    grep -n "^ENTRY" -A4 tests/test_pull_request.py; sed -n 1545,1640p tests/test_pull_request.py
Exit: 0
Output:
        assert _refs(remote) == before and _record(root) == {}
        assert "refs/sdlc/" not in _refs(root)
        (issue,) = fake()["issues"]
        assert issue["state"] == "CLOSED" and "| shipped |" in issue["body"]
        assert out["archive"]["location"] == issue["url"]
        changes = sdlc.closed_changes(root, None, "main")
        assert [c["name"] for c in changes] == [branch]


    def test_a_merged_change_s_seeds_lose_their_filed_notes(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """545 R9: notes left for a bug the change fixes stay while its pull request waits, the
        register here still holding the bug, and go once a close finishes it."""
        root = _repo(tmp_path)
        bug = "## [2026-12-01-5] [bug] Drafts vanish\n\nThey do.\n\nSeverity: high\n"
        (root / ".sdlc" / "work" / "inbox.md").write_text(f"# Register\n\n{bug}", encoding="utf-8")
        _git(root, "commit", "-qam", "File 2026-12-01-5")
        _git(root, "push", "-q", "origin", "main")
        notes = sdlc._reports_dir(root) / "notes" / "2026-12-01-5.md"

### Call 71

Command:
    sed -n 1,80p tests/test_train.py; grep -n "^def \|^@pytest" tests/test_train.py | head -80
Exit: 0
Stages: 0 0
Output:
    1288:@pytest.mark.usefixtures("ejecting")
    1289:def test_the_step_memos_change_no_step(tmp_path, capsys, monkeypatch) -> None:
    1330:def _landed_alone(tmp_path: Path, line: str) -> tuple[Path, Path]:
    1342:def _train_of(root: Path, folder: Path, by: str, relanded: bool) -> None:
    1348:def test_only_the_persons_train_records_a_relanded_landing_as_theirs(tmp_path) -> None:
    1371:def test_a_relanded_close_never_commits_a_staged_stray(tmp_path, capsys) -> None:
    1393:@pytest.mark.parametrize("how", ["stop", "eject"])
    1394:def test_a_train_holding_an_unmade_fix_stops_and_carries_it(tmp_path, capsys, how) -> None:
    1432:@pytest.mark.portable
    1433:@pytest.mark.parametrize(
    1450:def test_train_run_stops_after_a_close_whose_deploy_stopped(
    1477:@pytest.mark.portable
    1478:@pytest.mark.parametrize(
    1486:def test_train_run_stops_at_a_waiting_deploy(tmp_path, capsys, monkeypatch, deploy, said) -> None:
    1499:@pytest.mark.portable
    1500:@pytest.mark.parametrize(
    1512:def test_deploy_said_agrees_with_deploy_line(deploy) -> None:
    1519:@pytest.mark.portable
    1520:def test_a_refused_push_and_a_stopped_deploy_are_both_named(tmp_path, capsys, monkeypatch) -> None:
    1537:@pytest.mark.portable

### Call 72

Command:
    sed -n 194,290p tests/test_train.py; sed -n 739,776p tests/test_train.py; grep -n "^def _three\|^def _ready\|^def _repo\|^def _begin\|^def _run\b\|^def _run(" -A15 tests/train_helpers.py | head -90
Exit: 0
Stages: 0 0
Output:
    185-    and the arbiter keeps it; every other reply passes."""
    186-
    187-    def review(folder: Path, n: int, role: str) -> None:
    --
    207:def _three(
    208-    tmp_path: Path, check: str | None = None, n: int = 3, light: bool = True
    209-) -> tuple[Path, list[Path]]:
    210-    """A host with three ready changes (or the first `n`), each editing a file of its own; with
    211-    `light`, the default, each reviewed at the light depth (`_repo()`)."""
    212-    root = _repo(tmp_path, check, light)
    213-    slugs = ("aa", "bb", "cc")[:n]
    214-    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in slugs]
    215-    return root, trees
    216-
    217-
    218-def _first_parent(root: Path) -> list[str]:
    219-    return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()
    220-
    221-
    222-def _state_file(root: Path) -> Path:

### Call 73

Command:
    sed -n 1393,1450p tests/test_train.py; grep -n "TRAIN_STEPS" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    @pytest.mark.parametrize(
        ("deploy", "said"),
        [
            ({"state": "stopped", "exit": 77, "line": '{"run": "./admin.sh 2"}',
              "command": "make deploy 002", "tail": {"stdout": [], "stderr": []}},
             '002-bb landed, but its deploy stopped (exit 77): {"run": "./admin.sh 2"}'),
            ({"state": "stopped", "exit": None, "line": "timed out after 1800s",
              "command": "make deploy 002"},
             "002-bb landed, but its deploy stopped (timed out): timed out after 1800s"),
            ({"state": "stopped", "exit": None, "why": "didn't run: no such shell",
              "command": "make deploy 002"},
             "002-bb landed, but its deploy stopped (never ran: didn't run: no such shell)"),
            # A report from an older close still stops the train.
            ({"state": "failed", "exit": 4, "line": "it broke"},
             "002-bb landed, but its deploy stopped (exit 4): it broke"),
        ],
    )  # fmt: skip
    def test_train_run_stops_after_a_close_whose_deploy_stopped(
    plugins/factory/scripts/train.py:11:reader: each reading (`_train_reading()`) names the next step, one of `TRAIN_STEPS`, and writes the
    plugins/factory/scripts/train.py:3765:TRAIN_STEPS = (

### Call 74

Command:
    sed -n 1,85p plugins/factory/scripts/train.py; sed -n 3755,3772p plugins/factory/scripts/train.py
Exit: 0
Output:
    # How many times the loop runs a step that met git's lock, and the seconds it waits before each
    # try after the first: a few seconds in all, the length of another process's `git status`.
    TRAIN_CANCEL = "sdlc-factory-train.cancel"


    TRAIN_RUN_ENV = "SDLC_FACTORY_TRAIN_RUN"


    RUN_UNDER_WAY = "a train --run is under way: wait for it to end, or train --cancel"


    # Every `next` a train's reading can name.
    TRAIN_STEPS = (
        "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
        "arbitrate", "mend", "reask", "patch", "patch-build", "patch-check", "patch-fix",
        "patch-arbitrate", "patch-mend", "patch-end", "patch-aside", "close", "wait", "marshal",
        "stop", "done",
    )  # fmt: skip

### Call 75

Command:
    uv run --group dev pytest -q tests/test_train.py -k "worktree_standing_is_finished_first or landed_unfinished_change" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert (0, 'done', None) == (0, 'finish', '001-aa')
    E
    E         At index 1 diff: 'done' != 'finish'
    E         Use -v to get more diff
    E       AssertionError: {'under_way': True, 'next': 'close', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-7431/test_a_landed_change_with_its_1/host/.claude/worktrees/00
    E       assert (0, 'close', '002-bb') == (0, 'finish', '001-aa')
    E
    E         At index 1 diff: 'close' != 'finish'
    E         Use -v to get more diff
    E       KeyError: 'left_unfinished'
    3 failed, 63 deselected in 7.40s

### Call 76

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''    "patch-arbitrate", "patch-mend", "patch-end", "patch-aside", "close", "wait", "marshal",
        "stop", "done",
    )  # fmt: skip'''
    new='''    "patch-arbitrate", "patch-mend", "patch-end", "patch-aside", "close", "wait", "finish",
        "marshal", "stop", "done",
    )  # fmt: skip'''
    assert old in s; s=s.replace(old,new)
    old='''    "close": (("land", "{change}", "--close"),),
        "wait": (("land", "{change}", "--close"),),
    '''
    new='''    "close": (("land", "{change}", "--close"),),
        "wait": (("land", "{change}", "--close"),),
        # A landed change's close, stopped before its worktree went, run again (792 R2).
        "finish": (("land", "{change}", "--close"),),
    '''
    assert old in s; s=s.replace(old,new)
    old='''    write_train(main, None)
        out = {"state": "stopped", "reason": reason, "put_back": put_back, "left_proposed": left,
               "problems": problems}  # fmt: skip
        if handed:
            out["left_direct"] = [{"change": n, "way_on": f"/sdlc:close {n.split('-')[0]}"}
                                  for n in handed]  # fmt: skip
        return factory.emit(out)'''
    new='''    # A landed change whose close is unfinished is left as it is, for close to finish (792 R6).
        unfinished = _unfinished(state, _change_checkouts(main))
        write_train(main, None)
        out = {"state": "stopped", "reason": reason, "put_back": put_back, "left_proposed": left,
               "problems": problems}  # fmt: skip
        if handed:
            out["left_direct"] = [{"change": n, "way_on": f"/sdlc:close {n.split('-')[0]}"}
                                  for n in handed]  # fmt: skip
        if unfinished:
            out["left_unfinished"] = [{"change": n, "way_on": f"/sdlc:close {n.split('-')[0]}"}
                                      for n in unfinished]  # fmt: skip
        return factory.emit(out)'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "worktree_standing_is_finished_first or landed_unfinished_change" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    3 passed, 63 deselected in 17.15s

### Call 77

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    def stop(why: str, left: list[str]) -> int:
            steps = ", ".join(s.removesuffix(" (--check)") for s in left) or "nothing close named"
            reason = (f"{name} has landed on {state['base']}, but its close stopped with {steps} "
                      f"left: {why}")  # fmt: skip
            return factory.emit({"change": name, "refusals": [reason], "way_on": way_on}, 1)
    '''
    new='''    def stop(why: str, left: list[str], closed: dict | None = None) -> int:
            steps = ", ".join(s.removesuffix(" (--check)") for s in left) or "nothing close named"
            reason = (f"{name} has landed on {state['base']}, but its close stopped with {steps} "
                      f"left: {why}")  # fmt: skip
            out = {**(closed or {}), "change": name, "refusals": [reason], "way_on": way_on}
            return factory.emit(out, 1)
    '''
    assert old in s; s=s.replace(old,new)
    old='''    if code:
            why = "; ".join(closed.get("refusals") or []) or f"close exited {code}"
            out = stop(why, closed.get("skipped") or [])
            return out
        return factory.emit({**closed, "change": name}, code)'''
    new='''    if code:
            why = "; ".join(closed.get("refusals") or []) or f"close exited {code}"
            return stop(why, closed.get("skipped") or [], closed)
        return factory.emit({**closed, "change": name})'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "worktree_standing_is_finished_first or landed_unfinished_change or driver_takes_every_step" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed, 62 deselected in 6.74s

### Call 78

Command:
    sed -n 1,80p tests/test_train_loop.py; grep -n "^def \|^@pytest" tests/test_train_loop.py | head -70; grep -n "^def _loop\|^def _stubbed_loop" -A25 tests/train_helpers.py
Exit: 0
Output:
    342-    readings = iter([reading, {"next": "done"}])
    343-    ran: list = []
    344-    monkeypatch.setattr(factory.train, "_run_one", lambda main, argv, cwd: (0, next(readings), ""))
    345-
    346-    def group(main: Path, members: list) -> list[dict]:
    347-        ran.append(members)
    348-        answer = {"code": 0, "said": "", "out": None, **(result or {})}
    349-        return [{"argv": argv, **answer} for argv, _ in members]
    350-
    351-    monkeypatch.setattr(factory.train, "_run_group", group)
    352-    capsys.readouterr()
    353-    code = factory.train._run_loop(tmp_path)
    354-    return code, json.loads(capsys.readouterr().out), ran
    355-
    356-
    357-def _step(nxt: str, **parts) -> dict:
    358-    return {"next": nxt, "change": "002-bb", "worktree": "nowhere", "by": "auto", **parts}
    359-
    360-
    361-def _answers(monkeypatch, results: list[dict]) -> list:

### Call 79

Command:
    sed -n 705,760p tests/test_train_loop.py; sed -n 182,225p tests/test_train_loop.py
Exit: 0
Output:
            "agent {change} --task patch-review --role {role}",
            "agent {change} --task patch-fix",
            "agent {change} --task patch-arbitrate",
            "agent {change} --task patch-mend --role {role}",
            "patch-verdicts {change} --record",
            "land {change} --patched",
            # A pair's upper round set aside, its code put back (614 R8).
            "train --aside {change}",
            # The marshal's ruling (596 R18), and nothing else for its step.
            "agent {change} --task marshal",
        }, commands
        assert factory.train.RUN_STEPS["marshal"] == (("agent", "{change}", "--task", "marshal"),)
        assert "marshal" in factory.train.TRAIN_STEPS
        # A gate's fault in autopilot's train, and a change the marshal put back (596 R10).
        assert factory.train.RUN_EJECTS == ("gate", "marshal")
        # 264 R9: a landing `reask` is a paid session, the person's: a stop, never a run step.
        assert set(factory.train.RUN_STOPS) == {"accept", "stop", "reask"}


    @pytest.mark.portable

### Call 80

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    name, num = folder.name, folder.name.split("-")[0]
        way_on = f"rerun /sdlc-factory:land, which finishes it, or /sdlc:close {num}"

        def stop(why: str, left: list[str], closed: dict | None = None) -> int:
            steps = ", ".join(s.removesuffix(" (--check)") for s in left) or "nothing close named"
            reason = (f"{name} has landed on {state['base']}, but its close stopped with {steps} "
                      f"left: {why}")  # fmt: skip
            out = {**(closed or {}), "change": name, "refusals": [reason], "way_on": way_on}
            return factory.emit(out, 1)

        code, shown, said = _close_check(main, num)'''
    new='''    name, num = folder.name, folder.name.split("-")[0]

        def stop(why: str, left: list[str], closed: dict | None = None) -> int:
            return _landed_stop(name, state["base"], why, left, closed)

        code, shown, said = _close_check(main, num)'''
    assert old in s; s=s.replace(old,new)
    old='''def _close_guards(root: Path, folder: Path) -> int | None:'''
    new='''def _landed_stop(name: str, base: str, why: str, left: list[str], closed: dict | None) -> int:
        """The stop of a close that failed once change `name` landed on `base` (792 R4): close's own
        report, if any, with one refusal naming the change, that it landed, the steps `left` and
        close's `why`, and the way on, a rerun of the landing, which finishes it."""
        steps = ", ".join(s.removesuffix(" (--check)") for s in left) or "nothing close named"
        reason = f"{name} has landed on {base}, but its close stopped with {steps} left: {why}"
        way_on = f"rerun /sdlc-factory:land, which finishes it, or /sdlc:close {name.split('-')[0]}"
        return factory.emit({**(closed or {}), "change": name, "refusals": [reason],
                             "way_on": way_on}, 1)  # fmt: skip


    def _close_failed(closed: dict | None, said: str, code: int) -> str:
        """Why a close that exited `code` failed: its refusals, else the end of what it printed."""
        return "; ".join((closed or {}).get("refusals") or []) or said.strip()[-300:] or (
            f"close exited {code}"
        )


    def _close_guards(root: Path, folder: Path) -> int | None:'''
    assert old in s; s=s.replace(old,new,1)
    old='''    code, closed, said = factory._sdlc(["close", num, *flags], main)
        if closed is None:
            return stop(said.strip()[-300:] or f"close exited {code}", [])
        if code:
            why = "; ".join(closed.get("refusals") or []) or f"close exited {code}"
            return stop(why, closed.get("skipped") or [], closed)
        return factory.emit({**closed, "change": name})'''
    new='''    code, closed, said = factory._sdlc(["close", num, *flags], main)
        if code or closed is None:
            return stop(_close_failed(closed, said, code), (closed or {}).get("skipped") or [], closed)
        return factory.emit({**closed, "change": name})'''
    assert old in s; s=s.replace(old,new)
    # _close_here: local landing
    old='''    if closed is not None and (not code or closed.get("done")):
            _report_released(main, folder.name, closed)
        if code and not (closed or {}).get("done") and folder.is_dir():'''
    new='''    if closed is not None and (not code or closed.get("done")):
            _report_released(main, folder.name, closed)
        if code and named is not None and named[1].get("landed"):
            return _landed_stop(folder.name, named[0]["base"], _close_failed(closed, said, code),
                                (closed or {}).get("skipped") or [], closed)  # fmt: skip
        if code and not (closed or {}).get("done") and folder.is_dir():'''
    assert old in s; s=s.replace(old,new)
    # _pr_waiting
    old='''    code, closed, said = factory._sdlc(["close", num, *flags], main)
        if close := closed_on_base(main, state, name):
            finished(main, state, mine, close)
            if closed is not None and (not code or closed.get("done")):
                _report_released(main, name, closed)
                if mine.get("fixes_unknown") and not closed.get("fixes_unknown"):
                    closed["fixes_unknown"] = mine["fixes_unknown"]
        if closed is None:'''
    new='''    code, closed, said = factory._sdlc(["close", num, *flags], main)
        if close := closed_on_base(main, state, name):
            finished(main, state, mine, close)
            if closed is not None and (not code or closed.get("done")):
                _report_released(main, name, closed)
                if mine.get("fixes_unknown") and not closed.get("fixes_unknown"):
                    closed["fixes_unknown"] = mine["fixes_unknown"]
            if code:
                return _landed_stop(name, state["base"], _close_failed(closed, said, code),
                                    (closed or {}).get("skipped") or [], closed)  # fmt: skip
        if closed is None:'''
    assert old in s; s=s.replace(old,new)
    # _direct_closed
    old='''    if close := closed_on_base(main, state, name):
            finished(main, state, mine, close)
            if closed is not None and (not code or closed.get("done")):
                _report_released(main, name, closed)
            return factory.emit({**(closed or {}), "change": name}, code)'''
    new='''    if close := closed_on_base(main, state, name):
            finished(main, state, mine, close)
            if closed is not None and (not code or closed.get("done")):
                _report_released(main, name, closed)
            if code:
                return _landed_stop(name, state["base"], _close_failed(closed, said, code),
                                    (closed or {}).get("skipped") or [], closed)  # fmt: skip
            return factory.emit({**(closed or {}), "change": name}, code)'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 81

Command:
    sed -n 677,690p tests/test_pull_request.py; sed -n 97,170p tests/train_helpers.py
Exit: 0
Output:
    LIGHT_PATH = "vault/**"
    LIGHT_LISTED = f"\n[review]\nsensitive = {json.dumps([LIGHT_PATH])}\n"


    def _reviewed(folder: Path, light: bool = False) -> None:
        """Round 1's reviews, every reviewer passing it, each vouched as a factory run leaves it; with
        `light`, the light depth's panel and those beside it, no security reviewer."""
        (folder / "reviews" / "round-1").mkdir(parents=True)
        for role in [r for r in REVIEWED if not (light and r == "security")]:
            (folder / "reviews" / "round-1" / f"{role}.md").write_text(
                verdict(factory, role), "utf-8", newline="\n"
            )
            _recorded(folder / "reviews" / "round-1" / f"{role}.md")


    def _move(root: Path, n: int) -> None:
        """The base branch moves on, touching nothing a change does."""
        (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
        _git(root, "add", f"elsewhere-{n}.txt")
        _git(root, "commit", "-q", "-m", f"main moves on, {n}")

### Call 82

Command:
    uv run --group dev pytest -q tests/test_train_loop.py -k "finishes_a_local_close" 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 227 deselected in 4.34s

### Call 83

Command:
    sed -n 236,264p tests/test_land_direct_train.py; grep -n "def ran" -A8 tests/test_pull_request.py
Exit: 0
Output:
        lp._ready(root, "bb")
        return root


    def _land_check(root, capsys, asking: bool = False, names: tuple = ()) -> dict:
        code, out = lp._run(capsys, landing.cmd_land_check, root, list(names), asking)
        assert code == 0, out
        return out


    @pytest.mark.parametrize(
    340:        def ran(self, *start: str) -> list[list[str]]:
    341-            return [c for c in self()["calls"] if c[: len(start)] == list(start)]
    342-
    343-    return Fake()
    344-
    345-
    346-def _tracker(home: Path):
    347-    return sdlc._tracker_module("github").make(home, {"archive": {"target": "github"}})
    348-

### Call 84

Command:
    grep -n "def _record\b\|def _record(" -A8 tests/test_pull_request.py; grep -n "sdlc:nit\|def write\b\|def write(" scripts/register_github.py | head
Exit: 0
Stages: 0 0
Output:
    739:def _record(root: Path) -> dict:
    740-    path = root / ".git" / "sdlc-proposals.json"
    741-    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    742-
    743-
    744-def _line(repo: Path, ref: str) -> list[str]:
    745-    return _git(repo, "log", "--first-parent", "--format=%s", ref).splitlines()
    746-
    747-
    10:  `Nits: <theme>`, marked `<!-- sdlc:nits:<theme> -->`. A body is a summary this module writes
    113:KIND_LABELS = {"idea": "sdlc:idea", "bug": "sdlc:bug", "nit": "sdlc:nit"}
    123:NITS_RE = re.compile(r"<!-- sdlc:nits:([^\n]*?) -->")
    1051:def write(home: Path, plan: dict):

### Call 85

Command:
    uv run --group dev pytest -q tests/test_land_direct_train.py -k "finishes_a_close_stopped or fails_again" 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'refusals': ["run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"]}
    E       assert 1 == 0
    tests/test_land_direct_train.py:859: AssertionError
    E       AssertionError: {'refusals': ["run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's NNN-slug branch"]}
    E       assert (1 == 1 and False)
    E        +  where False = <built-in method startswith of str object at 0x108ef3e50>('001-aa has landed on main')
    E        +    where <built-in method startswith of str object at 0x108ef3e50> = "run it from change 001's own worktree, or from the main checkout once /sdlc:intent has made one: this checkout is on 'main', and no worktree has that change's
    tests/test_land_direct_train.py:889: AssertionError
    2 failed, 52 deselected in 7.60s

### Call 86

Command:
    grep -n "^def find_change" -A40 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1599-
    1600-
    1601-def max_runs(cfg: dict) -> int:
    1602-    """The most agent runs one build can take, at the full depth: the builder, the approver, and
    1603-    each round's reviewers, arbiter, builder resume and the builder's fixes of a red gate. An
    1604-    upper bound to show before a person approves the cost, whatever depth the diff turns out to
    1605-    need. The docs reviewer is counted in every round, and with `[ui]` complete the UI reviewers
    1606-    too, since any round's diff can call them in."""
    1607-    ui = len(UI_REVIEWERS) if ui_complete(cfg.get("ui", {})) else 0
    1608-    runs = 2 + cfg["rounds"] * (len(cfg["reviewers"]) + ui + 1 + 2 + GATE_FIXES)
    1609-    return runs + trial.extra_runs(cfg)
    1610-
    1611-
    1612-# The base branch's review lists, read here because the factory's cached copy has no `sdlc.py`.
    1613-SDLC_CONFIG = Path(".sdlc") / "config.toml"
    1614-
    1615-
    1616-def _base(root: Path) -> str | None:
    1617-    """The branch a change lands on: `[git] base` in the main checkout's `.sdlc/config.toml`
    1618-    (`main_checkout()`), never a change's worktree's, which would let a change pick whose policy

### Call 87

Command:
    python3 - <<'EOF'
    p='tests/train_driver.py'
    s=open(p).read()
    old='''            # A landed change's close run again, from the main checkout as the loop runs it (792).
                code, done = _run(capsys, factory.landing.cmd_land_close, root, num)'''
    new='''            # A landed change's close run again (792), which runs close from the main checkout.
                code, done = _run(capsys, factory.landing.cmd_land_close, tree, num)'''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    p='tests/test_land_direct_train.py'
    s=open(p).read()
    n=s.count('lp._run(capsys, landing.cmd_land_close, root, "001")')
    s=s.replace('lp._run(capsys, landing.cmd_land_close, root, "001")','lp._run(capsys, landing.cmd_land_close, tree, "001")')
    open(p,'w').write(s); print(n)
    EOF
    uv run --group dev pytest -q tests/test_land_direct_train.py -k "finishes_a_close_stopped or fails_again" 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'close', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-7447/test_a_direct_train_finishes_a0/host/.claude/worktrees/00
    E       assert ('close' == 'close'
    E
    E           close and '002-bb' == '001-aa'
    E
    E         - 001-aa
    E         + 002-bb)
    tests/test_land_direct_train.py:606: AssertionError
    E       AssertionError: ([{'number': 1, 'title': 'aa', 'url': 'https://github.com/o/r/issues/1', 'state': 'CLOSED', ...}], ['<!-- sdlc:entry:2...
    E         A nit held to close.
    E
    E         Theme: docs
    E         Paths: docs/a.md
    E         Cost: S
    E         Value: low
    E         Raised by: 000-earlier (correctness)
    E         '])
    E       assert (1 + 1) == 1
    E        +  where 1 = len([{'number': 1, 'title': 'aa', 'url': 'https://github.com/o/r/issues/1', 'state': 'CLOSED', ...}])
    E        +  and   1 = sum(<generator object test_a_finish_that_fails_again_files_and_posts_nothing_twice.<locals>.<genexpr> at 0x10cbafac0>)

### Call 88

Command:
    python3 - <<'EOF'
    p='tests/test_land_direct_train.py'
    s=open(p).read()
    old='''    reading = _at_close(root, capsys)
        code, out = lp._close(reading, capsys)
        assert code == 0, out
        assert factory.read_train(root)["changes"]["002-bb"]["landed"]'''
    new='''    reading = lp._to(root, capsys)
        assert (reading["next"], reading["change"]) == ("close", "002-bb"), reading
        code, out = lp._close(reading, capsys)
        assert code == 0, out
        assert factory.read_train(root)["changes"]["002-bb"]["landed"]'''
    assert old in s; s=s.replace(old,new)
    old='''    issues = {i["title"]: i for i in fake()["issues"]}
        assert any("Held to close" in i["body"] or "Held to close" in t for t, i in issues.items())
        [own] = [i for i in fake()["issues"] if i["number"] == 1]'''
    new='''    assert _filed(fake) == 1, fake()["issues"]
        [own] = [i for i in fake()["issues"] if i["number"] == 1]'''
    assert old in s; s=s.replace(old,new)
    old='''    calls = fake()["calls"]
        made = [c for c in fake()["issues"] if "Held to close" in (c["body"] + c["title"])]
        posted = [c["body"] for i in fake()["issues"] for c in i.get("comments") or []]
        assert len(made) + sum("Held to close" in p for p in posted) == 1, (made, posted)
        assert len(posted) == len(set(posted)), posted
        closed = [c for c in calls if c[:3] == ["issue", "close", own := fake()["issues"][0]["url"]]]
        closed += [c for c in calls if c[:3] == ["issue", "close", "1"]]
        assert len(closed) <= 1 and own, closed'''
    new='''    assert _filed(fake) == 1, fake()["issues"]
        posted = [c["body"] for i in fake()["issues"] for c in i.get("comments") or []]
        assert len(posted) == len(set(posted)), posted
        own = next(i for i in fake()["issues"] if i["number"] == 1)
        shut = [c for c in fake()["calls"] if c[:2] == ["issue", "close"] and c[2] in ("1", own["url"])]
        assert len(shut) <= 1, shut'''
    assert old in s; s=s.replace(old,new)
    old='''def _pushes_of(monkeypatch, root) -> list[str]:'''
    new='''def _filed(fake) -> int:
        """How many times GitHub holds the held entry: as an issue of its own, or a comment marked for
        it on another, the change's own issue, which shows its `entries.md`, left out."""
        mark = "<!-- sdlc:entry:2026-12-01-1"
        seen = [i for i in fake()["issues"] if i["number"] != 1]
        return sum(mark in (i.get("body") or "") for i in seen) + sum(
            mark in (c.get("body") or "") for i in seen for c in i.get("comments") or []
        )


    def _pushes_of(monkeypatch, root) -> list[str]:'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_direct_train.py -k "finishes_a_close_stopped or fails_again" 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 52 deselected in 8.98s

### Call 89

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "whose_finish_stopped" 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-7449/test_a_merged_change_whose_fin0/host/.git/sdlc-proposals.json'
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    1 failed, 73 deselected in 4.76s

### Call 90

Command:
    python3 - <<'EOF'
    p='tests/test_land_pr.py'
    s=open(p).read()
    old='''    assert a.name not in json.loads((root / ".git" / "sdlc-proposals.json").read_text("utf-8"))'''
    new='''    proposals = root / ".git" / "sdlc-proposals.json"
        assert not proposals.exists() or a.name not in json.loads(proposals.read_text("utf-8"))'''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_pr.py -k "whose_finish_stopped" 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 73 deselected in 5.40s

### Call 91

Command:
    uv run --group dev pytest -q -n 1 tests/test_land_pr.py tests/test_land_direct_train.py tests/test_train_loop.py tests/test_train.py -k "whose_finish_stopped or finishes_a_close_stopped or fails_again or finishes_a_local_close or worktree_standing_is_finished_first" 2>&1 | grep -E "^E   +(Assert|assert)|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
            that failed). A `commit` runs what the reading
    E               AssertionError: {'refusals': ['pr-check: closes is unmet: finish each change part way through a close: /sdlc:close 001']}
    E       AssertionError: {'under_way': True, 'next': 'close', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-7453/popen-gw0/test_a_direct_train_finishes_a0/host/.claude/wo
    E       assert ('close', '002-bb') == ('finish', '001-aa')
            remove, failed = sdlc.closing._step_remove_worktree, []
                if c.branch == trees[0].name and not failed:
                    failed.append(c.branch)
    E       AssertionError: train: close 002-bb
    E       assert 'train: finish 001-aa' in 'train: close 002-bb\n'
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert (0, 'done', None) == (0, 'finish', '001-aa')
    E       AssertionError: {'under_way': True, 'next': 'close', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-7453/popen-gw0/test_a_landed_change_with_its_1/host/.claude/wo
    E       assert (0, 'close', '002-bb') == (0, 'finish', '001-aa')
    5 failed, 1 passed in 19.89s

### Call 92

Command:
    uv run --group dev pytest -q tests/test_land_direct_train.py -k "fails_again" 2>&1 | grep -E "^E   +(Assert|assert)|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-aa', 'refusals': ['the base branch lands through pull requests ([git] land = "pr"), which a landing train proposes: run /sdlc-factory:land 001, or /sdlc:close 001 by hand']}
    E       assert (1 == 1 and False)
    1 failed, 53 deselected in 3.69s

### Call 93

Command:
    uv run --group dev pytest -q tests/test_train.py -k "landed_unfinished_change" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'left_unfinished'
    1 failed, 65 deselected in 2.43s

### Call 94

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    assert out["left_unfinished"] == ['''
    new='''    assert out.get("left_unfinished") == ['''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "landed_unfinished_change" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'stopped', 'reason': 'the train was stopped', 'put_back': [{'change': '002-bb', 'undo': 'git reset --keep 0f025942b654458ee2ffeb4dbcd58d61bd820957', 'edits': None, 'head': '1e69e4f207a2'}], 'left_proposed':
    E       assert None == [{'change': '001-aa', 'way_on': '/sdlc:close 001'}]
    E        +  where None = <built-in method get of dict object at 0x109575480>('left_unfinished')

### Call 95

Command:
    uv run --group dev pytest -q tests/test_train.py -k "another_deploy_stops_before_close" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       TypeError: 'NoneType' object is not a mapping
    1 failed, 66 deselected in 1.58s

### Call 96

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    real, ran = factory.landing._close_check, []

        def asking(main, num):
            code, shown, said = real(main, num)
            return code, {**shown, "asks": True, "approves": "k",
                          "deploy": {"command": "make deploy 001"}}, said  # fmt: skip

        def spied(args, cwd, **more):
            ran.append(list(args))
            return (1, None, "") if args[0] == "close" else (0, {}, "")
    '''
    new='''    real, sdlc_run, ran = factory.landing._close_check, factory._sdlc, []

        def asking(main, num):
            code, shown, said = real(main, num)
            return code, {**shown, "asks": True, "approves": "k",
                          "deploy": {"command": "make deploy 001"}}, said  # fmt: skip

        def spied(args, cwd, **more):
            if "--check" in args:
                return sdlc_run(args, cwd, **more)
            ran.append(list(args))
            return 1, None, ""
    '''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_train.py -k "another_deploy_stops_before_close" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 66 deselected in 1.31s

### Call 97

Command:
    uv run --group dev pytest -q tests/test_train.py -k "another_deploy_stops_before_close" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-aa', 'refusals': ['001-aa has landed on main, but its close stopped with nothing close named left: close exited 1'], 'way_on': 'rerun /sdlc-factory:land, which finishes it, or /sdlc:close 001'}
    E       assert (1 == 1 and 'deploy make deploy 001' in '001-aa has landed on main, but its close stopped with nothing close named left: close exited 1')
    1 failed, 66 deselected in 1.25s

### Call 98

Command:
    grep -n "fixes_unknown" scripts/*.py plugins/factory/scripts/*.py | head -30; sed -n 830,900p scripts/closing.py
Exit: 0
Output:
                    for e in sdlc.parse_entries(sdlc._git(main, "show", f"{sha}:{rel}") or ""):
                        if e["id"] in fixes and e["id"] not in found:
                            found[e["id"]] = e
            lines = []
            for f in fixes:
                d = fix_fields(found.get(f))
                lines.append(
                    f"Sdlc-Fixes: {f} severity={d['severity']} reported={d['reported']} "
                    f"introduced_by={d['introduced_by']} paths={d['paths']}"
                )
            missing = [f for f in fixes if f not in found]
            if on_issues and missing and report is not None:
                why = unread or "GitHub holds no entry for it"
                report["fixes_unknown"] = {"ids": missing, "why": why}
            return lines
        except (OSError, ValueError):
            return []


    def origin_trailer(main: Path, branch: str, intent: str | None = None) -> list[str]:

### Call 99

Command:
    sed -n 2939,2990p scripts/closing.py; sed -n 540,600p scripts/land_change.py; sed -n 783,860p scripts/land_change.py
Exit: 0
Output:
        if why:
            return f"its Close commit wasn't made: {why}"
        if err := sdlc._git_err(c.main, "update-ref", sdlc.PROPOSED_REF + c.branch, made["close"]):
            return f"its Close commit couldn't be kept: {err}"
        told = (c.entry or {}).get("told")
        seen = {k: v for k, v in ((c.entry or {}).get("seen") or {}).items() if k != "problem"}
        c.report["done"].append("commit")
        # Recorded only once the branch holds them: a stop before this leaves the fixups to be asked
        # about again, where a record ahead of the branch would have the next push drop them.
        folded = {"folded": c.fold["tip"]} if c.fold else {}
        # The text the pull request shows is still this change's when only its base moved.
        return sdlc.closing._save(c, **made, **folded,
                                  **_approving(c, sdlc.closing._commands(c.shown)), seen=seen,
                                  told=commit if again and told == old else told)  # fmt: skip


    def _tell_github(c: sdlc.closing._Close) -> int:
        """Open or update the pull request for the branch just pushed, and record it: exit 0 once it is
        proposed, auto-merge or not."""
        entry, report = c.entry, c.report

### Call 100

Command:
    grep -n "fixes" scripts/metrics.py | head -20; grep -n "c.entry = \|self.entry\|entry = sdlc.proposals" scripts/closing.py scripts/land_change.py | head; grep -n "metrics" scripts/closing.py | head -5
Exit: 0
Stages: 0 0
Output:
    2550:        elif key in ("fixes", "retired", "triaged") and name:
    scripts/closing.py:1460:        self.entry: dict | None = None  # the change's entry in `sdlc.PROPOSALS`
    scripts/closing.py:2458:    c.entry = sdlc.proposals(main).get(branch)
    scripts/closing.py:2944:    c.entry = {**(c.entry or {}), **more}
    scripts/land_change.py:241:        c.entry = {**entry, "number": answer["number"], "url": answer["url"]}
    scripts/land_change.py:816:    c.entry = {k: v for k, v in entry.items() if k != "folded"}  # its fixups are in what is there
    328:    Files are named by `metrics.artifact`, as the edits were; the plugin's own state in `.sdlc/`
    340:        if plus.isdigit() and sdlc.metrics.artifact(path, branch) in ("code", "test"):
    361:    """`(first, ready, landing, intervals, source)` for `metrics.lead_time()`, from the first
    422:    """The spans of `metrics.READY_LATE` (518 R6, R7), from records with times in them:
    456:    """A factory change's `ready_wait`, `ready` to `end`, by cause (`metrics.ready_split()`, 308

### Call 101

Command:
    sed -n 2525,2565p scripts/metrics.py; sed -n 2450,2500p scripts/closing.py
Exit: 0
Output:
        land = at["git"]["land"] if at else "local"
        if land == "local":
            return False
        if land not in sdlc.LAND_MODES:
            c.report["refusals"].append(
                f"[git] land is {land!r} on {trunk}, and close knows only "
                f"{' and '.join(sdlc.LAND_MODES)}: set one, commit it, and close again"
            )
        elif landed:
            c.report["refusals"].append(
                f"{branch} is already on {trunk} with no pull request recorded, so there is nothing "
                'to propose: set [git] land = "local" on it to record the change here'
            )
        return True


    def _refuse(c: _Close, *why: str) -> int:
        """Close's report with each `why` refused, and exit 1."""
        c.report["refusals"] += why
        return _emit(c.report, 1)

### Call 102

Command:
    grep -n "^def put_back" -A40 scripts/sdlc.py; sed -n 1440,1480p scripts/closing.py
Exit: 0
Output:
            self.entry: dict | None = None  # the change's entry in `sdlc.PROPOSALS`
            self.tidy = False  # `--unrecorded`: finish a change merged in the wrong shape
            self.answer: dict | None = None  # the tracker's reading of the pull request
            self.state: str | None = None  # `run_records.proposal_state()`'s
            self.remote = ""  # `release.remote`
            self.tip: str | None = None  # the base branch's commit on the remote
            self.remote_branch: str | None = None  # the change's branch on the remote
            self.fold: dict | None = None  # the fixups there to fold (533), `_sort_fixups()`'s
            self.foreign: list[str] = []  # the refusal for commits there that can't be folded
            self.shown: dict = {}  # the deploy and cleanup plans `--check` could show
            self.asked: str | None = None  # `--approved`: the commands its question named, a key
            self.way = "pr"  # `--way`: `direct` for the answer `yes, land it directly` (682)
            # Whether a direct landing is offered (682), `_direct_offer()`'s; None with the key unset.
            self.direct: dict | None = None
            # The branch's tip `--unrecorded`, or a drop recorded on its issue alone, read at `verify`.
            self.verified: str | None = None
            self.apart = False  # a drop with no commit on the base branch (554), `_drops_apart()`'s
            # The branch's tip `_step_verify()` read, and the folder's files read there (`_kept()`).
            self.read_at: str | None = None
            self.texts: dict[str, str | None] = {}

### Call 103

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''    if not trunk:
            return False
        closed = _git(home, "log", f"refs/heads/{trunk}", "--first-parent", "--format=%s",
                      f"--grep=^{CLOSE_PREFIX}{branch}$")  # fmt: skip
        if closed is None or closed:
            return False
        tip = f"refs/heads/{branch}"'''
    new='''    if not trunk:
            return False
        if close_on_trunk(home, branch, trunk) != "":
            return False
        tip = f"refs/heads/{branch}"'''
    assert old in s; s=s.replace(old,new)
    old='''def put_back(home: Path, branch: str, trunk: str | None) -> bool:'''
    new='''def close_on_trunk(home: Path, branch: str, trunk: str) -> str | None:
        """The newest `Close <branch>` commit on the base branch's first-parent line: its sha, "" when
        the line holds none, None when git can't read it. How `put_back()`, `status` (792 R8) and close's
        `unknown_fixes()` tell that a change has landed. Read-only: one git read."""
        found = _git(home, "log", f"refs/heads/{trunk}", "--first-parent", "--format=%H",
                     f"--grep=^{CLOSE_PREFIX}{branch}$")  # fmt: skip
        return None if found is None else found.split("\\n", 1)[0]


    def put_back(home: Path, branch: str, trunk: str | None) -> bool:'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "^CLOSE_PREFIX" scripts/sdlc.py
Exit: 0
Output:
    10421:CLOSE_PREFIX = "Close "

### Call 104

Command:
    python3 - <<'EOF'
    p='scripts/closing.py'
    s=open(p).read()
    old='''def origin_trailer(main: Path, branch: str, intent: str | None = None) -> list[str]:'''
    new='''UNKNOWN_FIX_WHY = "its Close commit records it as reported=unknown"


    def unknown_fixes(c: _Close, close: str | None) -> None:
        """Name the fixed bugs the change's `Close` commit `close` records as `reported=unknown` in
        `c.report["fixes_unknown"]` (792 R13, R14), while the register is on GitHub issues and this
        run named none itself: their ids from its `Sdlc-Fixes:` lines, or, with no commit to read,
        the ones close kept in the change's `PROPOSALS` entry; their why the entry's kept one, else
        `UNKNOWN_FIX_WHY`."""
        if c.report.get("fixes_unknown") or sdlc.register_of(c.main) is not sdlc.register_github:
            return
        kept = (c.entry or {}).get("fixes_unknown") or {}
        body = sdlc._git(c.main, "show", "-s", "--format=%B", close) if close else None
        if body is None:
            ids = list(kept.get("ids") or [])
        else:
            fixes = (sdlc.metrics.parse_trailers(body) or {}).get("fixes") or {}
            ids = [f for f, said in fixes.items() if str(said.get("reported")) == "unknown"]
        if ids:
            c.report["fixes_unknown"] = {"ids": ids, "why": kept.get("why") or UNKNOWN_FIX_WHY}


    def origin_trailer(main: Path, branch: str, intent: str | None = None) -> list[str]:'''
    assert old in s; s=s.replace(old,new,1)
    old='''    if _close_refusals(c):
            return _emit(c.report, 1)
        _close_preview(c)
        steps = _close_steps(c)'''
    new='''    refused = _close_refusals(c)
        if c.kind == "shipped" and c.landed:
            # A rerun past the merge names what its `Close` commit recorded, never a fresh read.
            unknown_fixes(c, sdlc.close_on_trunk(c.main, c.branch, c.trunk) or None)
        if refused:
            return _emit(c.report, 1)
        _close_preview(c)
        steps = _close_steps(c)'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 105

Command:
    python3 - <<'EOF'
    p='scripts/land_change.py'
    s=open(p).read()
    # _close_pr: after _read_proposal
    old='''    if c.report["refusals"] or (why := _read_proposal(c)):
            return sdlc.closing._refuse(c, *([] if c.report["refusals"] else [why]))'''
    new='''    if c.report["refusals"] or (why := _read_proposal(c)):
            return sdlc.closing._refuse(c, *([] if c.report["refusals"] else [why]))
        # A fixed bug its `Close` commit recorded as unknown, named by every later run (792 R13).
        if c.entry is not None:
            sdlc.closing.unknown_fixes(c, c.entry.get("direct") or c.entry.get("close"))'''
    assert old in s; s=s.replace(old,new,1)
    # _pr_commit reuse
    old='''    if all(entry.get(k) == v for k, v in made.items()) and sdlc.closing._held_here(
            main, entry.get("close")
        ):
            return {**made, "close": entry["close"]}, None'''
    new='''    if all(entry.get(k) == v for k, v in made.items()) and sdlc.closing._held_here(
            main, entry.get("close")
        ):
            sdlc.closing.unknown_fixes(c, entry["close"])
            return {**made, "close": entry["close"]}, None'''
    assert old in s; s=s.replace(old,new,1)
    # _make_proposal save
    old='''    folded = {"folded": c.fold["tip"]} if c.fold else {}
        # The text the pull request shows is still this change's when only its base moved.
        return sdlc.closing._save(c, **made, **folded,'''
    new='''    folded = {"folded": c.fold["tip"]} if c.fold else {}
        _keep_unknown(c)
        # The text the pull request shows is still this change's when only its base moved.
        return sdlc.closing._save(c, **made, **folded,'''
    assert old in s; s=s.replace(old,new,1)
    old='''def _tell_github(c: sdlc.closing._Close) -> int:'''
    new='''def _keep_unknown(c: sdlc.closing._Close) -> None:
        """The fixed bugs this run's `Close` commit records as unknown, `{ids, why}`, set on the
        change's entry for the `_save()` that records the commit, or taken off it when it records
        none, so every later run names what the commit says (792 R13)."""
        entry = {k: v for k, v in (c.entry or {}).items() if k != "fixes_unknown"}
        if unknown := c.report.get("fixes_unknown"):
            entry["fixes_unknown"] = unknown
        c.entry = entry


    def _tell_github(c: sdlc.closing._Close) -> int:'''
    assert old in s; s=s.replace(old,new,1)
    # _land_direct save
    old='''        made = {k: made[k] for k in ("commit", "commits", "base")} | {"direct": made["close"]}
            if err := sdlc.closing._save(c, **made, approved=ran):'''
    new='''        made = {k: made[k] for k in ("commit", "commits", "base")} | {"direct": made["close"]}
            _keep_unknown(c)
            if err := sdlc.closing._save(c, **made, approved=ran):'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 106

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "unread_bug" 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 0 0 0
Output:
    3 passed, 74 deselected in 8.91s

### Call 107

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "unread_bug" 2>&1 | grep -E "^E   +(Assert|assert)|passed|failed" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/pytest-7467/test_a_killed_proposal_s_unrea0/host', 'archive': {'target': 'github', 'location': None}
    E       assert None == {'ids': ['2026-12-31-9'], 'why': 'GitHub holds no entry for it'}
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/py..., 'location': 'https://github.com/o/r/issues/1', 'closed_because': 'its pull request has merged
    E       assert None == {'ids': ['2026-12-31-9'], 'why': 'GitHub holds no entry for it'}
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/py..., 'location': 'https://github.com/o/r/issues/1', 'closed_because': 'its pull request has merged
    E       assert None == {'ids': ['2026-12-31-9'], 'why': 'its Close commit records it as reported=unknown'}
    3 failed, 74 deselected in 9.92s

### Call 108

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "unread_bug" 2>&1 | grep -E "^E   +(Assert|assert)|passed|failed" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/pytest-7468/test_a_killed_proposal_s_unrea0/host', 'archive': {'target': 'github', 'location': None}
    E       assert {'ids': ['202...rted=unknown'} == {'ids': ['202...entry for it'}
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/py..., 'location': 'https://github.com/o/r/issues/1', 'closed_because': 'its pull request has merged
    E       assert {'ids': ['202...rted=unknown'} == {'ids': ['202...entry for it'}
    3 failed, 74 deselected in 7.15s

### Call 109

Command:
    grep -n "^GITHUB\|^PR = " tests/test_pull_request.py; grep -n "^def entries_of" -A12 scripts/register_github.py
Exit: 0
Output:
    41:GITHUB = '[archive]\ntarget = "github"\n'
    42:PR = GITHUB + '[git]\nland = "pr"\n'
    1730:def entries_of(home: Path, ids: Collection[str]) -> dict[str, dict]:
    1731-    """Each of `ids`' entries, open or retired, as `parse_entries()` reads it from a member's
    1732-    newest mark (`history_of()`'s rule), by id: a fixed bug's details, for close's `Sdlc-Fixes:`
    1733-    and the retrospective (771). From the open holders `REGISTER_CACHE` holds when it holds every
    1734-    one and GitHub answered within `REGISTER_EVERY` seconds, as a close's own register step leaves
    1735-    it, else from one listing of the holders of any state. An id GitHub holds no entry for is left
    1736-    out. Raises `OSError` naming why when GitHub can't answer. Writes nothing but the cache's own
    1737-    reading."""
    1738-    home = sdlc.main_root(home)
    1739-    wanted = set(ids)
    1740-    if not wanted:
    1741-        return {}
    1742-    kept = cached(home)

### Call 110

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "local_close_rerun_past" 2>&1 | grep -E "^E  |passed|failed|Error" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...hive': {'target': 'github', 'location': 'https://github.com/o/r/issues/1', 'closes': 'Closes #1
    E       assert (0 == 1)
    <path-to-clone>/.claude/worktrees/792-a-landing-finishes-every-close-it-started/tests/test_land_pr.py:873: AssertionError
    1 failed, 77 deselected in 2.01s

### Call 111

Command:
    python3 - <<'EOF'
    p='tests/test_land_pr.py'
    s=open(p).read()
    old_start=s.index('def test_a_local_close_rerun_past_its_commit_names_what_the_commit_recorded(')
    old_end=s.index('def test_a_proposal_releases_no_hold(')
    block=s[old_start:old_end]
    new=block.replace('m.setattr(sdlc.closing, "_step_remove_worktree"','m.setattr(pr.sdlc.closing, "_step_remove_worktree"')
    new=new.replace('monkeypatch.setattr(sdlc.register_github, "entries_of"','monkeypatch.setattr(pr.sdlc.register_github, "entries_of"')
    new=new.replace('"why": sdlc.closing.UNKNOWN_FIX_WHY}, out  # fmt: skip','"why": pr.sdlc.closing.UNKNOWN_FIX_WHY}, out  # fmt: skip')
    s=s[:old_start]+new+s[old_end:]
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_pr.py -k "local_close_rerun_past" 2>&1 | grep -E "^E  |passed|failed|Error" | head -10
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 77 deselected in 1.91s

### Call 112

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "local_close_rerun_past" 2>&1 | grep -E "^E   +(Assert|assert)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...hive': {'target': 'github', 'location': 'https://github.com/o/r/issues/1', 'closes': 'Closes #1
    E       assert None == {'ids': ['2026-12-31-9'], 'why': 'its Close commit records it as reported=unknown'}
    1 failed, 77 deselected in 1.91s

### Call 113

Command:
    python3 - <<'EOF'
    p='tests/test_land_pr.py'
    s=open(p).read()
    old='''    root = _repo(tmp_path)
        a = _ready(root, "aa", {"aa.txt": "aa\\n", ".sdlc/work/001-aa/entries.md": f"# E\\n\\n{HELD}"})
        _ready(root, "bb")
        assert _begin(root, capsys)[0] == 0
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "proposed", out
        reading = _to(root, capsys)
        assert reading["next"] == "wait", reading
        _merge(tmp_path, remote, fake, a.name)
        there = _git(remote, "rev-parse", "main")
        real = sdlc.land_change._step_register
        with monkeypatch.context() as m:
            m.setattr(sdlc.land_change, "_step_register", lambda c: "GitHub said no")
            code, out = _close(reading, capsys)
        assert code == 1 and out["refusals"][0].startswith(f"{a.name} has landed on main"), out
        assert "GitHub said no" in out["refusals"][0] and a.is_dir(), out
        assert factory.read_train(root)["changes"][a.name]["landed"], "recorded landed"
        assert sdlc.land_change._step_register is real
        reading = _to(root, capsys, "finish")'''
    new='''    root, a = _merged_stopped(tmp_path, fake, remote, capsys, monkeypatch)
        there = _git(remote, "rev-parse", "main")
        reading = _to(root, capsys, "finish")'''
    assert old in s; s=s.replace(old,new)
    old='''def test_a_merged_change_whose_finish_stopped_is_finished_before_the_next('''
    new='''def _merged_stopped(tmp_path, fake, remote, capsys, monkeypatch) -> tuple[Path, Path]:
        """A train of 001-aa, holding a nit, and 002-bb: 001-aa proposed, merged by GitHub, and its
        finish stopped at its register step, recorded landed. The repo and 001-aa's worktree."""
        root = _repo(tmp_path)
        a = _ready(root, "aa", {"aa.txt": "aa\\n", ".sdlc/work/001-aa/entries.md": f"# E\\n\\n{HELD}"})
        _ready(root, "bb")
        assert _begin(root, capsys)[0] == 0
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "proposed", out
        reading = _to(root, capsys)
        assert reading["next"] == "wait", reading
        _merge(tmp_path, remote, fake, a.name)
        with monkeypatch.context() as m:
            m.setattr(sdlc.land_change, "_step_register", lambda c: "GitHub said no")
            code, out = _close(reading, capsys)
        assert code == 1 and out["refusals"][0].startswith(f"{a.name} has landed on main"), out
        assert "GitHub said no" in out["refusals"][0] and a.is_dir(), out
        assert factory.read_train(root)["changes"][a.name]["landed"], "recorded landed"
        return root, a


    def test_an_old_state_s_landed_unfinished_change_is_finished(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """792 R7: the train's state gains no key, so one written before 792, its landed member still
        holding the note 780 kept there, reads as `finish`, is finished, and the finish names it."""
        root, a = _merged_stopped(tmp_path, fake, remote, capsys, monkeypatch)
        path = factory.train.train_path(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        keys = {k for c in state["changes"].values() for k in c}
        state["changes"][a.name]["fixes_unknown"] = UNREAD_BUG
        path.write_text(json.dumps(state), encoding="utf-8", newline="\\n")
        reading = _to(root, capsys, "finish")
        assert (reading["next"], reading["change"]) == ("finish", a.name), reading
        code, out = _close(reading, capsys)
        assert code == 0 and not a.exists() and out.get("fixes_unknown") == UNREAD_BUG, out
        after = factory.read_train(root)
        assert {k for c in after["changes"].values() for k in c} <= keys | {"fixes_unknown"}, after


    def test_a_merged_change_whose_finish_stopped_is_finished_before_the_next('''
    assert old in s; s=s.replace(old,new)
    # UNREAD_BUG must be defined before use at call time: fine (module level).
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_land_pr.py -k "whose_finish_stopped or old_state_s_landed" 2>&1 | grep -E "^E  |passed|failed|Error" | head -10
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 77 deselected in 9.79s

### Call 114

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "old_state_s_landed" 2>&1 | grep -E "^E   +(Assert|assert)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/py..., 'location': 'https://github.com/o/r/issues/1', 'closed_because': 'its pull request has merged
    E       assert (0 == 0 and not False and None == {'ids': ['2026-12-31-9'], 'why': 'GitHub holds no entry for it'})
    1 failed, 78 deselected in 4.31s

### Call 115

Command:
    grep -n "def _close_line\|def proposal_said\|def train_of\|def _train_lines\|a\[\"ready\"\]" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    6059:def proposal_said(
    6291:def train_of(home: Path) -> dict | None:
    6325:def _train_lines(train: dict) -> list[str]:
    18020:def _close_line(rec: dict, a: dict) -> str:
    18441:    a["ready"] = ready_to_close(root, listed) + held_by_rebase(home, listed)
    18461:    for rec in a["open"] + a["ready"]:
    18536:    shipped = [rec["branch"] for rec in a["ready"] if rec["kind"] == "shipped"]
    18540:    for rec in a["ready"]:
    18568:    alive = _alive(a, a["ready"])

### Call 116

Command:
    sed -n 6059,6100p scripts/sdlc.py; sed -n 6291,6370p scripts/sdlc.py; sed -n 18020,18060p scripts/sdlc.py; sed -n 18430,18600p scripts/sdlc.py
Exit: 0
Output:
        rel_cfg = cfg["release"]
        a["release_due_after"] = (rel_cfg["due_after_changes"], rel_cfg["due_after_days"])
        a["retro_due"] = retro_due(home, cfg)
        a["retro_said"] = record_said(home, a["trunk"], "retro")
        a["register_move"] = record_said(home, a["trunk"], "register")
        # From history alone, never the seeds' text against the code (591 R8, R9).
        a["groom_due"] = groom_due(home, cfg)
        a["unpushed"] = _nudge(home, cfg)
        a["cases_nudge"] = cases_nudge(_cases_report(home, None))
        # Here, not in `analyze()`: `vet` never reads the registers for what comes next.
        a["next_up"] = next_up(
            home, cfg, a["holding"], date.fromisoformat(a["today"]), analyzed_ignores(a, root, home)
        )
        words = severities(home, cfg)
        # As Next up holds its seed: a fix that has shipped is being built until close retires it.
        fixing = {f for r in a["holding"] for f in r.get("fixes") or []}
        bugs = [b for b in bug_entries(home, words)[0] if b["id"] not in fixing]
        a["bugs"] = bugs_summary(bugs, words, date.fromisoformat(a["today"]))
        a["setup"] = setup_nudge(root)
        a["update"] = updates.update_nudge(root)

### Call 117

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''        rec["proposal"] = proposal_said(name, entry, rec.get("behind"), said_now.get(name))'''
    new='''        rec["proposal"] = proposal_said(name, entry, rec.get("behind"), said_now.get(name))
            # Landed on the base, its worktree still standing: its close stopped part way (792 R8).
            rec["unfinished"] = bool(
                rec["kind"] == "shipped" and a["trunk"] and close_on_trunk(home, name, a["trunk"])
            )'''
    assert old in s; s=s.replace(old,new,1)
    old='''    if wait := patching_step(rec | {"stage": rec.get("kind")}):
            return f"    {rec['id']}  {rec['slug']:<28} → {wait}"
        if waits := rec.get("proposal"):'''
    new='''    if wait := patching_step(rec | {"stage": rec.get("kind")}):
            return f"    {rec['id']}  {rec['slug']:<28} → {wait}"
        if rec.get("unfinished"):
            return (f"    {rec['id']}  {rec['slug']:<28} → {unfinished_said(a.get('trunk'), rec['id'])}")
        if waits := rec.get("proposal"):'''
    assert old in s; s=s.replace(old,new,1)
    old='''def _close_line(rec: dict, a: dict) -> str:'''
    new='''def unfinished_said(trunk: str | None, number: str) -> str:
        """What `status` says of a change landed on `trunk` whose close stopped part way (792 R8)."""
        return f"landed on {trunk}, its close unfinished: /sdlc:close {number} finishes it"


    def _close_line(rec: dict, a: dict) -> str:'''
    assert old in s; s=s.replace(old,new,1)
    old='''    on a pull request says so instead, with its link (`proposal_said()`, 527)."""
        if wait := patching_step'''
    new='''    on a pull request says so instead, with its link (`proposal_said()`, 527), and one landed on
        the base whose close stopped part way says that before either (`unfinished_said()`, 792)."""
        if wait := patching_step'''
    assert old in s; s=s.replace(old,new,1)
    # train_of
    old='''    trees = {branch: tree for tree, branch in _change_trees(home)}
        changes = []
        for member in members:
            name, step = member["change"], None
            if member["state"] is None:
                continue'''
    new='''    trees = {branch: tree for tree, branch in _change_trees(home)}
        trunk = load_config(home)[0]["git"]["base"]
        changes = []
        for member in members:
            name, step = member["change"], None
            if member["state"] is None:
                continue
            if member["state"] == "landed" and name in trees and trunk:
                # Its close stopped part way, its worktree still standing (792 R8).
                member = {**member, "unfinished": bool(close_on_trunk(home, name, trunk))}'''
    assert old in s; s=s.replace(old,new,1)
    old='''        elif c["state"] != "live":
                said = {"landed": "landed", "ejected": "put back"}[c["state"]]'''
    new='''        elif c.get("unfinished"):
                said = "landed, its close unfinished"
            elif c["state"] != "live":
                said = {"landed": "landed", "ejected": "put back"}[c["state"]]'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    grep -n "def train_of" -B2 -A12 scripts/sdlc.py | grep -n "unfinished\|landing (604" 
Exit: 0
Output:
    (Bash completed with no output)

### Call 118

Command:
    sed -n 1,60p tests/test_status.py; grep -n "^def \|^@pytest" tests/test_status.py | head -60
Exit: 0
Stages: 0 0
Output:
    163:def test_status_prints_rank_words_and_check(tmp_path, capsys, monkeypatch) -> None:
    182:def test_status_leads_with_the_name(tmp_path, capsys, monkeypatch) -> None:
    211:def test_status_shows_a_clarified_instructions_own_words(tmp_path, capsys, monkeypatch) -> None:
    247:def _deploys(root: Path) -> None:
    261:def _hold(root: Path, change: str) -> int:
    268:def _section(out: str, name: str) -> list[str]:
    274:def test_a_running_deploy_is_landing_not_needs_you(tmp_path, capsys, monkeypatch) -> None:
    303:def test_an_entry_in_a_state_status_never_writes_is_needs_you(
    328:def test_a_waiting_deploy_is_needs_you(tmp_path, capsys, monkeypatch) -> None:
    349:def test_a_stopped_deploy_shows_its_last_lines(tmp_path, capsys, monkeypatch) -> None:
    368:def test_status_names_the_landing_when_a_train_holds_the_deploy(
    394:def _enabled(root: Path, monkeypatch, on: bool | None) -> None:
    409:def test_status_says_the_plugin_is_enabled_right_after_its_first_line(
    424:def test_status_without_the_plugin_never_names_it(tmp_path, capsys, monkeypatch) -> None:
    452:def _train(root: Path, rows=TRAIN) -> Path:
    475:def _runs_a_loop(root: Path) -> int:
    483:def test_status_prints_the_train_and_json_carries_it(tmp_path, capsys, monkeypatch) -> None:
    514:def test_status_names_a_joined_change_and_the_next_landing(tmp_path, capsys, monkeypatch) -> None:
    539:def test_status_leaves_the_train_out_with_none(tmp_path, capsys, monkeypatch) -> None:
    554:def test_reading_the_train_writes_nothing(tmp_path, capsys, monkeypatch) -> None:

### Call 119

Command:
    sed -n 57,100p tests/test_status.py; sed -n 430,515p tests/test_status.py
Exit: 0
Output:
        assert out.index("■ Landing") < out.index("■ Train") < out.index("■ Problems")
        train = json.loads(_status(root, capsys, monkeypatch, "--json"))["train"]
        assert sdlc._train_lines(train) == section[1 : 2 + len(TRAIN)], "the text says what it holds"
        assert [(c["change"], c["state"]) for c in train["changes"]] == [
            (name, "landed" if "landed" in e else "ejected" if "ejected" in e else "live")
            for name, e, *_ in TRAIN
        ]
        assert (train["running"], train["command"]) == (False, "/sdlc-factory:land 008")
        fd = _runs_a_loop(root)
        try:
            out = _status(root, capsys, monkeypatch)
            train = json.loads(_status(root, capsys, monkeypatch, "--json"))["train"]
        finally:
            os.close(fd)
        assert _section(out, "Train")[1 + len(TRAIN)].strip() == "its loop is running"
        assert (train["running"], train["command"]) == (True, None)


    def test_status_names_a_joined_change_and_the_next_landing(tmp_path, capsys, monkeypatch) -> None:
        """604 R13: a change the marshal added says `(joined mid-train)` after its line, and each

### Call 120

Command:
    grep -n '"ready"' scripts/sdlc.py | head; grep -n "def ready_to_close" -A25 scripts/sdlc.py | head -40
Exit: 0
Stages: 0 0
Output:
    8475-    main = main_root(root)
    8476-    out = []
    8477-    for tree, branch in worktrees(root, listed):
    8478-        m = DIR_RE.match(branch)
    8479-        if not m or tree.resolve() == main.resolve():
    8480-            continue
    8481-        kind = _stage(work_dir(tree) / branch)
    8482-        if kind in ("shipped", "dropped"):
    8483-            out.append(
    8484-                {"id": m.group(1), "slug": m.group(2), "branch": branch, "worktree": str(tree),
    8485-                 "kind": kind}
    8486-            )  # fmt: skip
    8487-    return out
    8488-
    8489-
    8490-def held_by_rebase(root: Path, listed=_UNREAD) -> list[dict]:
    8491-    """Shipped or dropped changes a stopped rebase holds (a landing's, on a conflict its builder
    8492-    resolves), shaped as `ready_to_close()`'s: their worktree's HEAD is detached, so it can't see
    8493-    them, and the board keeps their cards (`rebasing_branches()`). Read-only. `listed` is
    8494-    `_checkouts()`'s, when the caller holds it."""

### Call 121

Command:
    grep -n 'json.dumps(a\|"--json"\|args.json' scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    7398:    return [*argv, "--json", str(run / "result.json")]
    17461:            [claude, "plugin", "list", "--json"],
    18417:        "--json",

### Call 122

Command:
    sed -n 18405,18440p scripts/sdlc.py; grep -n "print_status(a)\|_json_text(a\|json.dumps(_status" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    def cli_status(root: Path, home: Path, args) -> int:
        # One `worktree list`, the same from any checkout, for every reader below (671 R8).
        listed = _checkouts(root)
        a = analyze(root, listed=listed)
        if getattr(args, "json", False):
            # The factory's autopilot reads its candidates here (216 R10): `next_up()`'s items, in
            # rank order, each with its `id`, `group`, `rule`, `label`, `kind` and `theme`. Read-only.
            # Beside them, the direction doc's open goals and milestones, a run's goal (231 R1), and
            # the product doc's open outcome ids, null with no doc: the `serves:` an intent autopilot
            # opens may name (253).
            cfg = load_config(home)[0]
            found = next_up(
                home, cfg, a["holding"], date.fromisoformat(a["today"]), analyzed_ignores(a, root, home)
            )
            product = product_doc(home, cfg)
            outcomes = None if product is None else [
                i["id"] for i in product["items"] if i["status"] == "open"
            ]  # fmt: skip
            # And each seed's standing (294): its state, its `After:` seeds and the changes taking
    18627:    print_status(a)

### Call 123

Command:
    sed -n 18440,18460p scripts/sdlc.py
Exit: 0
Output:
            # them, which build's seed path and `/sdlc:intent <id>` read.
            # And the person's open instructions about the queue (434 R8).
            alive = _alive(a, ready_to_close(root, listed) + held_by_rebase(home, listed))
            lines, _ = instructions(home, cfg["git"]["base"], alive)
            # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null, and the
            # train under way as the text shows it, or null (524).
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"], "startable": found["startable"],
                                          "not_started": found["not_started"],
                                          "in_progress": found["in_progress"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes, "instructions": lines,
                              "changes": _stalled_changes(root, home, a, cfg["git"]["base"]),
                              "train": train_of(home), "deploys": deploys_of(home)}))  # fmt: skip
            return 0
        a["ready"] = ready_to_close(root, listed) + held_by_rebase(home, listed)
        a["deploys"] = deploys_of(home)
        a["factory"] = factory_enabled(home)[0]
        a["train"] = train_of(home)
        a["on_remote"] = remote_changes(home, load_config(home)[0], listed)

### Call 124

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''        alive = _alive(a, ready_to_close(root, listed) + held_by_rebase(home, listed))
            lines, _ = instructions(home, cfg["git"]["base"], alive)
            # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null, and the
            # train under way as the text shows it, or null (524).
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"], "startable": found["startable"],
                                          "not_started": found["not_started"],
                                          "in_progress": found["in_progress"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes, "instructions": lines,
                              "changes": _stalled_changes(root, home, a, cfg["git"]["base"]),
                              "train": train_of(home), "deploys": deploys_of(home)}))  # fmt: skip'''
    new='''        closable = ready_to_close(root, listed) + held_by_rebase(home, listed)
            alive = _alive(a, closable)
            lines, _ = instructions(home, cfg["git"]["base"], alive)
            # And each change close is for, and whether its close is unfinished (792 R8).
            ready = [{"change": r["branch"], "kind": r["kind"],
                      "unfinished": close_unfinished(home, r, cfg["git"]["base"])}
                     for r in closable]  # fmt: skip
            # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null, and the
            # train under way as the text shows it, or null (524).
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"], "startable": found["startable"],
                                          "not_started": found["not_started"],
                                          "in_progress": found["in_progress"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes, "instructions": lines,
                              "changes": _stalled_changes(root, home, a, cfg["git"]["base"]),
                              "ready": ready, "train": train_of(home),
                              "deploys": deploys_of(home)}))  # fmt: skip'''
    assert old in s; s=s.replace(old,new,1)
    old='''        # Landed on the base, its worktree still standing: its close stopped part way (792 R8).
            rec["unfinished"] = bool(
                rec["kind"] == "shipped" and a["trunk"] and close_on_trunk(home, name, a["trunk"])
            )'''
    new='''        rec["unfinished"] = close_unfinished(home, rec, a["trunk"])'''
    assert old in s; s=s.replace(old,new,1)
    old='''def close_on_trunk(home: Path, branch: str, trunk: str) -> str | None:'''
    new='''def close_unfinished(home: Path, rec: dict, trunk: str | None) -> bool:
        """Whether a change `ready_to_close()` lists is shipped and landed, its `Close` on the base
        branch's line while its worktree still stands: its close stopped part way (792 R8)."""
        return bool(rec["kind"] == "shipped" and trunk and close_on_trunk(home, rec["branch"], trunk))


    def close_on_trunk(home: Path, branch: str, trunk: str) -> str | None:'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 125

Command:
    sed -n 260,275p tests/test_status.py; cat >> tests/test_status.py <<'EOF'


    SHIPPED = INTENT.replace("stage: build", "stage: shipped")


    def _landed_unfinished(tmp_path: Path, way: str, train: bool) -> Path:
        """A repo whose change 001-thing is shipped in its worktree and landed on `main` with its
        `Close`, its close stopped before the worktree went: by `way`, `local`, `direct` (close's record
        of the direct landing) or `pr` (its record of the merged pull request); with `train`, a train
        under way records it landed."""
        root = tmp_path / "repo"
        root.mkdir()
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        tree = root / ".claude" / "worktrees" / "001-thing"
        _git(root, "worktree", "add", "-q", "-b", "001-thing", str(tree))
        folder = tree / ".sdlc" / "work" / "001-thing"
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(
            SHIPPED.format(id="001", slug="thing"), encoding="utf-8", newline="\n"
        )
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "ship 001-thing")
        base = _git(root, "rev-parse", "main")
        commit = _git(root, "rev-parse", "001-thing")
        _git(root, "merge", "-q", "--ff-only", "001-thing")
        _git(root, "commit", "-q", "--allow-empty", "-m", "Close 001-thing")
        close = _git(root, "rev-parse", "main")
        entry = {"commit": commit, "commits": 1, "base": base}
        if way == "direct":
            entry |= {"direct": close, "approved": {"deploy": None, "cleanup": None}}
        elif way == "pr":
            seen = {"state": "merged", "number": 7, "url": "https://github.com/o/r/pull/7"}
            entry |= {"close": close, "pushed": close, "told": commit, "number": 7,
                      "url": seen["url"], "landed": close, "seen": seen}  # fmt: skip
        if way != "local":
            (root / ".git" / "sdlc-proposals.json").write_text(
                json.dumps({"001-thing": entry}), encoding="utf-8"
            )
        if train:
            state = root / ".git" / sdlc.run_records.TRAIN_STATE
            state.write_text(json.dumps({"order": ["001-thing"], "base": "main",
                                         "changes": {"001-thing": {"landed": close}}}),
                             encoding="utf-8")  # fmt: skip
        return root


    @pytest.mark.parametrize("train", [False, True], ids=["alone", "in a train"])
    @pytest.mark.parametrize("way", ["local", "direct", "pr"])
    def test_status_names_a_landed_change_whose_close_is_unfinished(
        tmp_path, capsys, monkeypatch, way, train
    ) -> None:
        """Bug 2026-12-31-53 (792 R8): a shipped change whose `Close` is on the base's line, its
        worktree still standing, is listed under Landing as landed with its close unfinished and
        `/sdlc:close` the way on, in place of the pull request's words, however it landed and with or
        without a train; `--json`'s `ready` says `unfinished`; a train names it so too."""
        root = _landed_unfinished(tmp_path, way, train)
        out = _status(root, capsys, monkeypatch)
        line = next(ln for ln in out.splitlines() if ln.strip().startswith("001  thing"))
        assert line.split("→ ", 1)[1] == (
            "landed on main, its close unfinished: /sdlc:close 001 finishes it"
        ), line
        if train:
            section = _section(out, "Train")
            assert section[1].split(maxsplit=2)[2] == "landed, its close unfinished", section
        said = json.loads(_status(root, capsys, monkeypatch, "--json"))
        assert said["ready"] == [{"change": "001-thing", "kind": "shipped", "unfinished": True}], said
    EOF
    grep -n "^import pytest" tests/test_status.py || sed -i '' 's/^from pathlib import Path$/from pathlib import Path\n\nimport pytest/' tests/test_status.py; grep -n "^import pytest" tests/test_status.py
Exit: 0
Output:
    def _hold(root: Path, change: str) -> int:
        """`change`'s deploy lock, held as its close would hold it, until the descriptor is closed."""
        fd = os.open(root / ".git" / sdlc.DEPLOY_LOCK.format(change), os.O_RDWR | os.O_CREAT, 0o644)
        assert sdlc._try_lock(fd)
        return fd


    def _section(out: str, name: str) -> list[str]:
        """The lines of `status`'s section `name`, its heading included, up to the next one."""
        lines = out.split(f"\n■ {name}", 1)[1].split("\n■ ", 1)[0]
        return f"■ {name}{lines}".splitlines()


    def test_a_running_deploy_is_landing_not_needs_you(tmp_path, capsys, monkeypatch) -> None:
        """488 R9: a deploy whose close holds its lock prints under Landing, counted there and never
    15:import pytest
    [This command modified 1 file you've previously read: tests/test_status.py. Call Read before editing.]

### Call 126

Command:
    ls tests/ | grep -E "test_status" ; sed -n 8,18p tests/test_status.py
Exit: 0
Output:
    test_status.py
    import importlib.util
    import json
    import os
    import subprocess
    import sys
    from pathlib import Path

    import pytest

    ROOT = Path(__file__).resolve().parent.parent

### Call 127

Command:
    uv run --group dev pytest -q tests/test_status.py -k "close_is_unfinished" 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 0 0 0
Output:
    6 passed, 17 deselected in 1.37s

### Call 128

Command:
    uv run --group dev pytest -q tests/test_status.py -k "close_is_unfinished" 2>&1 | grep -E "^E   +(Assert|assert)|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError:     001  thing                        → /sdlc:close 001  (behind main by 1: rebase and ship again)
    E       assert '/sdlc:close ...d ship again)' == 'landed on ma...1 finishes it'
    E       AssertionError:     001  thing                        → /sdlc:close 001  (behind main by 1: rebase and ship again)
    E       assert '/sdlc:close ...d ship again)' == 'landed on ma...1 finishes it'
    E       AssertionError:     001  thing                        → landing directly: /sdlc:close 001 finishes it
    E       assert 'landing dire...1 finishes it' == 'landed on ma...1 finishes it'
    E       AssertionError:     001  thing                        → landing directly: /sdlc:close 001 finishes it
    E       assert 'landing dire...1 finishes it' == 'landed on ma...1 finishes it'

### Call 129

Command:
    uv run --group dev pytest -q tests/test_status.py -k "close_is_unfinished" 2>&1 | grep -E "^E   +(Assert|assert)|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ['■ Train: 1', '    1. 001-thing  landed', '    no loop runs it, and nothing in it is left to land']
    E           assert 'landed' == 'landed, its close unfinished'
    E           AssertionError: ['■ Train: 1', '    1. 001-thing  landed', '    no loop runs it, and nothing in it is left to land']
    E           assert 'landed' == 'landed, its close unfinished'
    E           AssertionError: ['■ Train: 1', '    1. 001-thing  landed', '    no loop runs it, and nothing in it is left to land']
    E           assert 'landed' == 'landed, its close unfinished'
    3 failed, 3 passed, 17 deselected in 1.36s

### Call 130

Command:
    python3 - <<'EOF'
    p='tests/test_status.py'
    s=open(p).read()
    old='''        assert section[1].split(maxsplit=2)[2] == "landed, its close unfinished", section
    '''
    new='''        assert section[1].split(maxsplit=2)[2] == "landed, its close unfinished", section
            assert section[2].strip() == "no loop runs it: /sdlc-factory:land 001", section
    '''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_status.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .......................                                                  [100%]
    23 passed in 4.75s

### Call 131

Command:
    grep -n "^CLOSING_NAMES\|^LANDING_NAMES\|^TRAIN_NAMES\|^LAND_CHANGE_NAMES\|^SDLC_NAMES\|^KEPT_IN_SDLC\|github.py" tests/test_modules.py | head -20
Exit: 0
Stages: 0 0
Output:
    37:REGISTER_GITHUB_PY = ROOT / "scripts" / "register_github.py"
    52:CLOSING_NAMES = {
    113:LAND_CHANGE_NAMES = {"_close_pr", "cmd_pr_check", "_land_direct", "_push_direct", "_propose"}
    206:LANDING_NAMES = {
    246:TRAIN_NAMES = {
    828:    """558: `register_github.py`'s docstring is the issues register's contract."""
    833:    assert not missing, f"register_github.py's docstring lacks {missing}"
    1933:GIT_EXEMPT = {("github.py", "remote"), ("github.py", "fetch")}
    2050:    ("github.py", "_fetch"): ["{**os.environ, 'GIT_TERMINAL_PROMPT': '0'}"],

### Call 132

Command:
    sed -n 52,112p tests/test_modules.py; sed -n 206,262p tests/test_modules.py
Exit: 0
Output:
    # 500 R2: the train: its command, state, reading, tip gate and build, ejection, run loop and
    # resolve, every entry `landing.py` held for them before 500, and the names the spec adds.
    TRAIN_NAMES = {
        "cmd_train",
        # 780: what a resolution drops from the register, read once the builder's resolve was gone.
        "frontmatter_ids",
        # 596: the marshal's prompt, which `agent --task marshal` sends.
        "marshal_prompt",
        "_train_fail",
        "_train_took_part",
        "_train_begin",
        "_train_reading",
        "_train_command",
        "_train_waits",
        "train_gating",
        "_train_gate",
        "_train_eject",
        "_train_stop",
        "_train_cancel",

### Call 133

Command:
    grep -n "_NAMES = {\|KEPT\b\|stays in\|SHARED" tests/test_modules.py | head -40
Exit: 0
Stages: 0 0
Output:
    374:EVIDENCE_NAMES = {
    391:PARKING_NAMES = {
    403:HOLDING_NAMES = {
    421:MACHINE_NAMES = {
    444:VERDICTS_NAMES = {
    455:TUNING_NAMES = {"tune", "TUNE_WINDOW", "TUNE_FEW", "LIGHTENS_REVIEW"}
    460:TRIAL_NAMES = {
    484:FACTORY_NAMES = {
    742:    left = SHARED_UPDATE_NAMES - _defined(_tree(SDLC_PY))
    744:    taken = SHARED_UPDATE_NAMES & _defined(_tree(UPDATES_PY))
    1052:    the two adapters stay in `factory.py`, the round's landing commit stays in `landing.py`, none
    1071:    """500 R5: every constant, regex and record path the patch round reads stays in `factory.py`,
    1186:    """500 R8: the commit stays in `landing.py`: neither module runs `git commit` through
    1324:    """293 R4: every constant, regex and path the park reads stays in `factory.py`, or, the
    1390:    """338 R4: every constant, regex and path the hold reads stays in `factory.py`, or, the
    1403:    `factory.py`, none in `holding.py`, and `hold` stays in the registry with its help line and
    1464:    """491 R3: every constant the pool reads stays in `factory.py`, or, a record's, in
    1495:MACHINE_DOC_NAMES = {
    1529:    """171 R4: every constant, regex and path the run's reading uses stays in `factory.py`, or, a
    1775:SHARED_CHILDREN = {"_run_check", "_session", "cmd_command_run"}

### Call 134

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    old='''    # 685: a local landing's reading of the remote's base, which release makes too.
        "landing_pull",
    }'''
    new='''    # 685: a local landing's reading of the remote's base, which release makes too.
        "landing_pull",
        # 792 R13, R14: the fixed bugs a change's `Close` commit records as unknown.
        "unknown_fixes",
    }'''
    assert old in s; s=s.replace(old,new,1)
    old='''    # 708 R2: whether a landing's pull requests' named checks are its gate, which `gate --land`
        # asks before it picks the command to run.
        "pr_gated",
    }'''
    new='''    # 708 R2: whether a landing's pull requests' named checks are its gate, which `gate --land`
        # asks before it picks the command to run.
        "pr_gated",
        # 792 R2: a landed change's close, stopped part way, run again.
        "_finish_landed",
    }'''
    assert old in s; s=s.replace(old,new,1)
    old='''TRAIN_NAMES = {
        "cmd_train",'''
    new='''TRAIN_NAMES = {
        "cmd_train",
        # 792 R1, R6: the landed members whose close is unfinished, which the reading and `--stop` read.
        "_unfinished",'''
    assert old in s; s=s.replace(old,new,1)
    old='''def test_nearly_ready_is_one_rule_in_factory() -> None:'''
    new='''GITHUB_PY = ROOT / "scripts" / "trackers" / "github.py"


    def test_the_landed_close_readers_live_where_their_callers_share_them() -> None:
        """792: `close_on_trunk()`, which `status` and close's `unknown_fixes()` both read, stays in
        `sdlc.py`, reached from `closing.py` as `sdlc.close_on_trunk`; `_labels_held()` is the GitHub
        tracker's own, beside the `_managed()` and `_wanted()` it compares."""
        assert "close_on_trunk" in _defined(_tree(SDLC_PY))
        assert "close_on_trunk" not in _defined(_tree(CLOSING_PY))
        assert "close_on_trunk" in _reached(_tree(CLOSING_PY), "sdlc")
        tracker = next(n for n in _tree(GITHUB_PY).body if isinstance(n, ast.ClassDef))
        held = {n.name for n in tracker.body if isinstance(n, ast.FunctionDef)}
        assert {"_labels_held", "_managed", "_wanted"} <= held, held


    def test_nearly_ready_is_one_rule_in_factory() -> None:'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 29%]
    ........................................................................ [ 58%]
    ........................................................................ [ 88%]
    .............................                                            [100%]
    245 passed in 9.47s

### Call 135

Command:
    git grep -n "kept in the train's state\|fixes_unknown\|reported=unknown" -- docs README.md plugins/factory/README.md plugins/factory/skills guide skills | head; git grep -n "Where the loop stops" -- plugins/factory/skills; git grep -n "^## Trackers\|^### Trackers" docs/REFERENCE.md
Exit: 0
Output:
    plugins/factory/README.md:280:  register on GitHub issues unread or holding no entry for it, is kept in the train's state from
    plugins/factory/README.md:281:  the proposal until the change is finished, and named by both runs' `fixes_unknown`, as the
    plugins/factory/skills/land/SKILL.md:318:Then each of the loop's `fixes_unknown`, a landed or proposed change whose close recorded a bug
    plugins/factory/skills/land/pr.md:77:the one that proposes it. A bug its close recorded as `unknown` (`fixes_unknown`) is reported by the
    skills/close/SKILL.md:218:fixed, from its `Sdlc-Fixes:` line; with `fixes_unknown`, say which it records as `unknown`, and
    plugins/factory/skills/land/resume.md:6:## Where the loop stops
    docs/REFERENCE.md:2476:## Trackers

### Call 136

Command:
    sed -n 265,300p plugins/factory/README.md; cat plugins/factory/skills/land/resume.md | head -60; sed -n 70,85p plugins/factory/skills/land/pr.md
Exit: 0
Output:
    `WHY`. A ruling the script refuses, or no reply (a session that failed never stops the loop),
    takes the rule's own step. A reply the records ledger doesn't vouch for stops the train, naming
    the file, as a forged gate record does. Report each call from the exit JSON's `marshal`: its why,
    change, ruling and outcome. Beside its ruling the marshal may add a change that became ready
    while the train ran (604); the script adds only one with no signal, which lands `by=auto
    joined=mid-train`. Report each addition from the exit JSON's `joined` (the changes that joined,
    in order) and `next` (each change proposed for the next landing, with why), each by name.

    ## Resuming

    A rerun of this skill finds the train under way (Step 0). With `running: true`, a loop is still
      checks, the pull request, `/sdlc:close <NNN>` and `train --stop`.

    ## The loop's exit

    Its JSON also has `proposed`: each change waiting on its pull request, with its `number` and `url`.
    Report each as waiting on GitHub, with its link, and that `/sdlc-factory:land` again finishes it
    once it merges. The holds a change releases are reported only by the run that finishes it, never by
    the one that proposes it. A bug its close recorded as `unknown` (`fixes_unknown`) is reported by the
    run that proposes it and again by the one that finishes it.

### Call 137

Command:
    sed -n 2476,2560p docs/REFERENCE.md | grep -n "archive\|closed\|landed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    4:optional. `archive.target` chooses one, loaded only then: with `none`, no tracker code runs and
    9:  are there lands it archived. A remote whose host is an SSH alias from
    21:  `landed` and reads it back before it removes the folder. The issue stays open until the change is
    26:  comment. A dropped change's issue is closed as not planned. Each issue on the intent's
    32:- **`command`**: the repo's own command (`archive.command`) archives the folder at close. It has no
    46:Whatever `archive.target` says, `/sdlc:bug` in a host can file a bug in the plugin itself on the

### Call 138

Command:
    sed -n 2490,2505p docs/REFERENCE.md
Exit: 0
Output:
      rendered from `templates/issue.md`: a table of the frontmatter, the intent's Problem and Outcome,
      then each artifact in its own collapsed section. It is rewritten after the approvals of
      `/sdlc:intent`, `/sdlc:spec` and `/sdlc:ship`, so it shows the change as it is, its title the
      intent's heading without the number; edit the artifacts, never the issue, which the next sync
      overwrites. A change listed in the intent's
      `depends_on:` line shows as blocking it. `/sdlc:close` renders it a last time, labels it
      `landed` and reads it back before it removes the folder. The issue stays open until the change is
      on GitHub: the `Close` commit says `Closes #N`, so GitHub closes it when that commit reaches the
      default branch, by close's own push (`[git] push`, on by default with GitHub), `/sdlc:publish`, a
      push of your own, or a merged pull request. Where the default branch isn't
      `main`, close closes the issue itself and says why. An artifact too long for the body becomes a
      comment. A dropped change's issue is closed as not planned. Each issue on the intent's
      `closes:` line is a sub-issue of the change's, so the person who filed it follows the change;
      one triage recorded that leaves the line is let go, and one a person added stays. The labels
      `triaged` and `needs-info` are triage's, never removed by sync. Setup offers a repo on GitHub
      two issue forms, `.github/ISSUE_TEMPLATE/sdlc-bug.yml` (with a severity dropdown from the

### Call 139

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''  `main`, close closes the issue itself and says why. An artifact too long for the body becomes a
      comment. A dropped change's issue is closed as not planned.'''
    new='''  `main`, close closes the issue itself and says why. An issue GitHub already closed, as a direct
      landing's push or a merged pull request closes it, counts as archived only once it holds the
      landed text and labels: otherwise close writes the landed text and labels over it, and closes or
      comments nothing twice (792). An artifact too long for the body becomes a comment. A dropped
      change's issue is closed as not planned.'''
    assert old in s; s=s.replace(old,new,1); open(p,'w').write(s)

    p='plugins/factory/README.md'
    s=open(p).read()
    old='''  counted against `[land] moves`. A bug the change fixes that close recorded as `unknown`, its
      register on GitHub issues unread or holding no entry for it, is kept in the train's state from
      the proposal until the change is finished, and named by both runs' `fixes_unknown`, as the
      loop's exit names it for a change landed any way.'''
    new='''  counted against `[land] moves`. A bug the change fixes that close recorded as `unknown`, its
      register on GitHub issues unread or holding no entry for it, is kept by close with the `Close`
      commit it records (its `PROPOSALS` entry, or the commit's own `Sdlc-Fixes:` line), and named by
      every later run's `fixes_unknown`, the one that finishes the change included, as the loop's exit
      names it for a change landed any way (792).'''
    assert old in s; s=s.replace(old,new,1); open(p,'w').write(s)
    EOF
    grep -n "train --stop. leaves it as it is\|left_direct\|land --close" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    109:last change a hold waits on reports it (`land --close`'s and `train --run`'s `released`, with
    286:  refuses a proposed change, and `train --stop` leaves it as it is, for `/sdlc:close NNN`. Where
    1319:`land --close`'s `released` the lines naming each change it releases. The ledger records
    1831:rewritten by a rerun, which replaces only the sections a factory role raised; `land --close` adds
    2370:The landing's own code (`land`, `land --close`, `land --patched`, `land-check` and

### Call 140

Command:
    grep -n "closed in order\|the changes are closed\|closes each change\|next step \`wait\`\|RUN_STEPS\|TRAIN_STEPS" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    274:  change makes the train's next step `wait`. The loop reads its pull request through `close
    301:  (779). On `yes, land directly` the train closes each change, but one the marshal adds,

### Call 141

Command:
    sed -n 300,320p plugins/factory/README.md; grep -n "landing train\b" plugins/factory/README.md | head -5; grep -n "close stops\|Close.*but its\|refused push\|push was refused" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
      times, but past a move that touches only the register it rebases each change as it closes, with
      no new gate or review and nothing counted against `[land] moves`. A rerun resumes a train under
      way, and the board shows each change's place in it. After
      your yes the skill runs any skills' cases still unnoted, then `train --begin`, which leaves out a
      change whose cases failed, hit the sandbox, were inconclusive or were skipped after your yes
      (its way on `/sdlc-factory:land <NNN>`, which shows the result and asks; the rest lands) and
      brings each far-behind change up to date, then the acceptance checks `--begin` names as still to
      run on the tree that will be committed (one not already passed on the build as it stands, the
      build's `precheck`, or a far-behind change's, whose bring-up moved it), each behind its own
      prompt, so each check runs once before the commit, then
      starts `factory.py train --run` in the background and ends its turn: the loop takes every
      step itself and starts the landing's agents, patches in place a change the gate found at fault
      or whose landing review kept changes, as your yes approved, runs each change's acceptance checks
      again as stacked while its `checks.md` is the
    81:hold is chosen: the landing train absorbs it. The question offers both, and recommends `yes`
    1129:and at `stage: shipped` for a change a train put back. While a landing train still has the change
    1394:| `resolver` | resolves a landing train's conflicted files, keeping every change's intent | only those files |
    1395:| `marshal` | rules on a landing train's order, its repeated failures and a red tip's fault, for the script to check and act on | no |
    1708:  runs/ejections.jsonl          each time a landing train put the change back, or its begin left
    329:  script's read-only list and the approver haven't both cleared, a refused push, a deploy that

### Call 142

Command:
    sed -n 320,345p plugins/factory/README.md
Exit: 0
Output:
      base commit with the same changes in the same order (its build record says `build: reused from
      land-<n>`, and the loop's output says so), and stops only where you're needed (any other ejection, a train stop, a red
      build, acceptance checks that ran out of time as stacked, checks changed since your yes that the
      script's read-only list and the approver haven't both cleared, a refused push, a deploy that
      stopped, a command or agent that fails), naming
      why and the way on. When the base branch names `[commands] land_deploy`, each change's
      `sdlc.py close` runs its deploy after its close (the factory runs none of its own), every
      change carries a `deploy` signal so the batch never passes itself, and the question's details name
      the command. A deploy that stopped (any exit but 0, a timeout, or one that never ran) stops the
      train with that change landed, never an ejection or an undo: the stop names how it ended and
      its own last line, `sdlc.py status` shows its kept lines, and nothing is read into them. Do
      what its output says, then `sdlc.py deployed <NNN>`, then `/sdlc-factory:land` again. A
      deploy that exits with a code the base branch's `[commands] land_deploy_handover` lists is
      `waiting` on you instead: it stops the train the same way, the change landed, and the stop
      says `is waiting on you (exit <n>)` with the step it printed as `{"command": …}` (shown, never
      run), else its last line. Do that step, then the same two. Autopilot ends its run at either.
      With the base
      branch's `close_cleanup_runs` true, the question's details and what it shows name the cleanup each close
      runs as its last step too (`Cleanup after its close:`), beside the deploy and never a signal.
      Since a close reads what it runs from the config an earlier change in the batch already landed,

### Call 143

Command:
    uv run --quiet --script scripts/sdlc.py accept 792 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "82fb52554867e4737b0a93d22aec9fa9e03df00a",
      "problems": [],
      "warnings": [
        "checks.md: ## The docs say a landing finishes its closes: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }

### Call 144

Command:
    git show HEAD:plugins/factory/README.md | grep -c '`finish`'; git show HEAD:plugins/factory/skills/land/resume.md | grep -c '`finish`'
Exit: 0
Output:
    0
    0

### Call 145

Command:
    python3 - <<'EOF'
    p='.sdlc/work/792-a-landing-finishes-every-close-it-started/checks.md'
    s=open(p).read()
    start=s.index('```sh\n'); end=s.index('```\n', start+6)
    block='''```sh
    grep -qzE 'next[[:space:]]+step[[:space:]]+is[[:space:]]+`finish`' plugins/factory/README.md
    grep -czE "kept[[:space:]]+in[[:space:]]+the[[:space:]]+train's[[:space:]]+state[[:space:]]+from" plugins/factory/README.md | grep -qx 0
    sed -n '/^## Where the loop stops/,/^## Resuming/p' plugins/factory/skills/land/resume.md | grep -qzE 'next[[:space:]]+step[[:space:]]+is[[:space:]]+`finish`'
    sed -n '/^## Trackers/,/^## /p' docs/REFERENCE.md | grep -qzE 'GitHub[[:space:]]+already[[:space:]]+closed'
    sed -n '/^## Trackers/,/^## /p' docs/REFERENCE.md | grep -qzE 'writes[[:space:]]+the[[:space:]]+landed[[:space:]]+text[[:space:]]+and[[:space:]]+labels'
    '''
    s=s[:start]+block+s[end:]
    open(p,'w').write(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 792 2>&1 | grep -E '"passed"|warnings' -A2 | head
Exit: 0
Stages: 0 0 0
Output:
          "passed": true,
          "timed_out": false,
          "timeout": 300,
    --
      "passed": true,
      "timed_out": false,
      "base": "82fb52554867e4737b0a93d22aec9fa9e03df00a",
    --
      "warnings": []
    }

### Call 146

Command:
    git grep -n '`patch-aside`\|left_direct\|left_proposed' -- README.md docs plugins/factory/README.md plugins/factory/skills skills | head -20; git grep -n '"instructions"\|`instructions`, \|`deploys`' -- docs README.md skills plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/skills/land/pr.md:59:  `left_direct`). It never falls back to proposing.
    plugins/factory/skills/land/resume.md:131:  (its `left_proposed`), and `train --eject` refuses one; it leaves a change handed to a direct
    plugins/factory/skills/land/resume.md:132:  close the same way (its `left_direct`, `pr.md`).
    plugins/factory/skills/land/steps.md:70:  and the tip is gated once. `patch-aside` (`train --aside <NNN>`) sets aside an upper round that
    docs/REFERENCE.md:3737:  lists them under *Your instructions* (and `status --json` as `instructions`, each with `rank`,

### Call 147

Command:
    sed -n 122,136p plugins/factory/skills/land/resume.md; sed -n 55,80p plugins/factory/skills/land/steps.md
Exit: 0
Output:
      path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]
      sensitive` path), as `/sdlc:ship` runs it for a change built by hand; recorded in
      `build/land-<n>.build.md`. Never bisected: a red build stops the train.
    - **`patch`**: as the yes approved, a red bisected to a change, or changes only its
      landing arbiter kept, is patched in place (`train --patch <NNN>`, then `patch-build` to
      `patch-end`, amending it in: `land <NNN> --patched`); the rest re-stack and are gated again.
      Up to 3 rounds a change; a fourth, a loop or changed terms stop the train. A marshal's `FAULT`
      proving two changes pairs their rounds: one `train --patch <NNN>` opens both, the upper's step
      under the reading's `with`, taken beside the lower's; neither is amended until both are done,
      and the tip is gated once. `patch-aside` (`train --aside <NNN>`) sets aside an upper round that
      changed a path the lower's did, to run again once the lower is amended in.
    - **`marshal`**: the marshal's ruling, two or more changes live (`agent <NNN> --task marshal`),
      acted on once checked: reorder, put back (`eject`, `cause` `marshal`, the loop's own) or stop.
    - **`eject`** with `cause` `gate`, in a train of autopilot's alone: the change at fault leaves the
      train (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`;
      the `undo` is kept in the loop's output), with the reason and the gate file amended into its
      commit; the rest re-stack and the new tip is gated again. When the first change is at fault
      twice in a row, the base branch's own check is the likelier fault: the train stops.
    - **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
      each missing reviewer, started together (`agent <NNN> --task land-review --role <role>`), the

### Call 148

Command:
    grep -n '^- \*\*`close`\|^- \*\*`wait`\|\*\*`close`\*\*\|\*\*`wait`\*\*' plugins/factory/skills/land/steps.md plugins/factory/skills/land/*.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/skills/land/steps.md:91:- **`close`**: `land <NNN> --close`, from the main checkout: its own commits rebased onto the base
    plugins/factory/skills/land/pr.md:48:- **`close`**: `land <NNN> --close`, as `SKILL.md` says, up to the close: the change's own commits
    plugins/factory/skills/land/pr.md:60:- **`wait`**: `land <NNN> --close` again, for the change waiting on its pull request. It reads the
    plugins/factory/skills/land/steps.md:91:- **`close`**: `land <NNN> --close`, from the main checkout: its own commits rebased onto the base

### Call 149

Command:
    grep -n -A8 "A landed change's \`finish\`" plugins/factory/skills/land/resume.md; git diff plugins/factory/README.md | head -40
Exit: 0
Stages: 0 0
Output:
    +  every later run's `fixes_unknown`, the one that finishes the change included, as the loop's exit
    +  names it for a change landed any way (792). A pull request closed unmerged stops the train
       with close's two ways on, nothing put back. A close that would ask about another deploy or cleanup than your yes
       named, or about a teammate's commits to fold, stops it for `/sdlc:close NNN`. `train --eject`
       refuses a proposed change, and `train --stop` leaves it as it is, for `/sdlc:close NNN`. Where
    @@ -305,7 +306,13 @@ reviewing, and deciding whether to escalate.
       train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`
       times, but past a move that touches only the register it rebases each change as it closes, with
       no new gate or review and nothing counted against `[land] moves`. A rerun resumes a train under
    -  way, and the board shows each change's place in it. After
    +  way, and the board shows each change's place in it. A change on the base whose close stopped
    +  after its `Close` reached it (a refused `gh` call, a worktree that wouldn't go) is recorded
    +  landed with its worktree standing, and the train's next step is `finish`, before any other: `land
    +  <NNN> --close` runs `sdlc.py close <NNN>` again on your yes, which resumes from its own record and
    +  pushes nothing twice (792). One that stops again stops the train, naming the change, that it
    +  landed, the steps left and close's refusal; `/sdlc-factory:land` again, or `/sdlc:close <NNN>`,
    +  finishes it, and `train --stop` leaves it as it is (`left_unfinished`). After
       your yes the skill runs any skills' cases still unnoted, then `train --begin`, which leaves out a
       change whose cases failed, hit the sandbox, were inconclusive or were skipped after your yes
       (its way on `/sdlc-factory:land <NNN>`, which shows the result and asks; the rest lands) and

### Call 150

Command:
    grep -rn "steps.md" tests/*.py | head; grep -rn "TRAIN_STEPS" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_retro.py:876:        "cases.md", "pr.md", "resume.md", "steps.md"
    tests/test_skills.py:63:    `steps.md`'s steps (615) before `resume.md`'s pointer."""
    tests/test_skills.py:66:    steps = (skill.parent / "steps.md").read_text(encoding="utf-8").split("\n## The steps\n", 1)[1]
    tests/test_skills.py:1431:    # 615: Step 3's steps the loop takes are in `steps.md`, `commit`'s filing among them.
    tests/test_skills.py:1432:    steps = (ROOT / "plugins" / "factory" / "skills" / "land" / "steps.md").read_text("utf-8")
    tests/test_skills.py:3603:        FACTORY / "skills" / "land" / "steps.md",
    tests/test_modules.py:278:    "TRAIN_STEPS",
    tests/test_modules.py:1257:    rules = ("TRAIN_STATE", "git common dir", "TRAIN_STEPS", "reusable_gate()", "build_due()",
    tests/test_train_patch.py:961:    """581 R17: a train round's steps (`patch` and each `ROUND_STEPS` names) are in `TRAIN_STEPS`,
    tests/test_train_patch.py:968:    assert rounds <= set(factory.train.TRAIN_STEPS), rounds - set(factory.train.TRAIN_STEPS)
    tests/test_train_patch.py:969:    for step in factory.train.TRAIN_STEPS:
    tests/test_train_loop.py:218:    assert "marshal" in factory.train.TRAIN_STEPS
    tests/test_train.py:741:    """147 R15: `TRAIN_STEPS` lists every `next` `_train_reading()` can emit (its own `done()`
    tests/test_train.py:756:    assert emitted <= set(factory.train.TRAIN_STEPS), emitted - set(factory.train.TRAIN_STEPS)
    tests/test_train.py:762:    assert set(factory.train.TRAIN_STEPS) <= taken, set(factory.train.TRAIN_STEPS) - taken
    tests/test_train.py:764:    assert covered == set(factory.train.TRAIN_STEPS), covered ^ set(factory.train.TRAIN_STEPS)

### Call 151

Command:
    sed -n 955,980p tests/test_train_patch.py; sed -n 738,770p tests/test_train.py
Exit: 0
Output:
        emitted |= set(re.findall(r'out\["next"\](?:, out\["\w+"\])? = \(?\s*"(\w+)"', verdicts))
        emitted |= {"eject", "stop"}  # `ejecting()` and `stopping()`
        emitted |= set(factory.train.ROUND_STEPS.values())  # a train round's, through `done(nxt)`
        emitted.discard("pass")  # a passing round goes on to the next change, never a step
        assert {"commit", "stack", "gate", "build", "review", "close", "done"} <= emitted
        assert emitted <= set(factory.train.TRAIN_STEPS), emitted - set(factory.train.TRAIN_STEPS)
        # The driver's own branches, read from its source: `nxt == "<step>"` and `nxt in (…)`.
        driver = inspect.getsource(drive_train)
        taken = set(re.findall(r'\bnxt == "([\w-]+)"', driver))
        for group in re.findall(r"\bnxt in \(([^)]*)\)", driver):
            taken |= set(re.findall(r'"([\w-]+)"', group))
        assert set(factory.train.TRAIN_STEPS) <= taken, set(factory.train.TRAIN_STEPS) - taken
        covered = set(factory.train.RUN_STEPS) | set(factory.train.RUN_STOPS) | {"done"}
        assert covered == set(factory.train.TRAIN_STEPS), covered ^ set(factory.train.TRAIN_STEPS)
        # 185: `accept` is both, the loop's own step while cleared and the person's while not.
        assert set(factory.train.RUN_STEPS) & set(factory.train.RUN_STOPS) == {"accept"}
        own = [f"def _{name}(" for name in ("drive", "land_train")]  # never this test's own text
        for path in (ROOT / "tests").glob("test_*.py"):
            text = path.read_text(encoding="utf-8")
            assert not any(d in text for d in own), path.name

### Call 152

Command:
    sed -n 120,140p plugins/factory/skills/land/resume.md; head -60 plugins/factory/scripts/train.py | grep -n "stop\|STEPS\|left_" 
Exit: 0
Stages: 0 0
Output:
      `train --stop` leaves a proposed change as it is, out of the train, naming `/sdlc:close <NNN>`
      (its `left_proposed`), and `train --eject` refuses one; it leaves a change handed to a direct
      close the same way (its `left_direct`, `pr.md`).
    - anything else: the loop takes it.

    Then `train --run` with `run_in_background`, as `SKILL.md`'s Step 3 says.

    ## After a context summary

    **After a context summary, and before answering "what's next",** read the train again (Step 0's
    `train`) and the sweep: the loop's exit may have been summarised away. A train under way whose
    4:(`cmd_train()`, its `--begin`, `--eject`, `--stop`, `--run` and `--cancel`) and `resolve`
    11:reader: each reading (`_train_reading()`) names the next step, one of `TRAIN_STEPS`, and writes the
    18:`MERGE_EVERY` seconds for up to `MERGE_WAIT`, then stops at, exit 0; `--eject` refuses it and
    19:`--stop` leaves it as it is.
    43:The branches move only by `resolve --onto`, `land --close`, `--eject` and `--stop`, each printing
    44:its undo; `--stop` puts every change not landed back the same way. Nothing here commits: the
    51:runs `RUN_STEPS` and no other command, holds `TRAIN_RUN_LOCK` in the git common dir for its whole
    53:(`RUN_EJECTS`) and stops at
    54:every step that is the person's (`RUN_STOPS`), and `--cancel` stops it between steps.

### Call 153

Command:
    sed -n 1,60p plugins/factory/scripts/train.py
Exit: 0
Output:
    for the next landing, or refused; one refused before its commit leaves the train (`_unjoin()`).

    The branches move only by `resolve --onto`, `land --close`, `--eject` and `--stop`, each printing
    its undo; `--stop` puts every change not landed back the same way. Nothing here commits: the
    commit, and every amend, is `landing.py`'s, the factory's one place that commits, through
    `sdlc.py`'s own `ship` and `close`, reached as `factory.landing.<name>`; `resolve --continue`
    replays a change's own commits onto its new base, as `git rebase` does.

    The loop: `train --run` takes the steps `train` names, each through the command the land skill
    ran, a subprocess of `factory.FACTORY_SCRIPT`, never this file, which has no path of its own; it
    runs `RUN_STEPS` and no other command, holds `TRAIN_RUN_LOCK` in the git common dir for its whole
    life, tells its children by `TRAIN_RUN_ENV`, ejects only a gate's fault and the marshal's put-back
    (`RUN_EJECTS`) and stops at
    every step that is the person's (`RUN_STOPS`), and `--cancel` stops it between steps.

    The line between here, `landing.py` and `factory.py` is a rule `tests/test_modules.py` holds: a
    function lives here when it is the train's named entry or only code here calls it; one both halves
    call stays in `landing.py` and is reached through the binding. `factory.py` loads this file by path
    and binds `factory` here to a live view of its own names right after, so a test's stand-in on
    `factory.train.<name>` reaches every caller; `factory` is unbound while this file loads, so

### Call 154

Command:
    git grep -n "status --json\|left_direct" -- README.md docs plugins/factory/README.md plugins/factory/skills skills | head -30
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1761:hold it until they land. `status --json` gives each idea's and bug's standing as `next_up.seeds`,
    docs/REFERENCE.md:1873:land. `status --json` gives the same as `train`: `changes` (`change`, `state`, `step`, `after`,
    docs/REFERENCE.md:1902:autopilot opened is its loop's while that loop runs, and never stalled then. `status --json` gives
    docs/REFERENCE.md:1990:card (`yours` on `/state.json`, which `status --json` never carries), and the card and its drawer
    docs/REFERENCE.md:2142:another included: `status --json`'s `next_up.not_started`, the number `/sdlc:status` prints on
    docs/REFERENCE.md:3565:`status --json` lists it under `direction.intents`, and `retro-commit` refuses a doc that drops it.
    docs/REFERENCE.md:3737:  lists them under *Your instructions* (and `status --json` as `instructions`, each with `rank`,
    plugins/factory/README.md:2098:`sdlc.py status --json`'s `direction`; or suggested from the register, a theme the open seeds
    plugins/factory/README.md:2305:`upgrade`, landing, the seed path (`config`, `status --json`, `new` and `sync`) and autopilot
    plugins/factory/README.md:2306:(`new`, `status --json`, `config`) alone it runs that `sdlc.py` (`sdlc-path`: the clone's, or
    plugins/factory/skills/land/pr.md:59:  `left_direct`). It never falls back to proposing.
    plugins/factory/skills/land/resume.md:132:  close the same way (its `left_direct`, `pr.md`).
    skills/intent/SKILL.md:60:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status --json
    skills/intent/SKILL.md:79:that proposal from the direction doc: read `direction.intents` from the same `status --json`, and

### Call 155

Command:
    sed -n 1865,1882p docs/REFERENCE.md; grep -n "Landing\b\|its close unfinished\|/sdlc:close <NNN> finishes\|landed, its" docs/REFERENCE.md | head -20
Exit: 0
Stages: 0 0
Output:
    223:happened. `status` shows a running deploy under Landing, with its command and since when, and
    230:card in Landing (`deploy · deploying`), and every other is a card in the attention band (`deploy ·
    400:### Landing through a pull request: `[git] land`
    437:`/sdlc:status` and the board show a proposed change under Landing with what GitHub says of its pull
    510:**Landing directly: `[git] direct`.** A base branch on `land = "pr"` may also name the lowest GitHub
    1159:`direct` question once, whether an admin may land directly and auto-merge be turned on (*Landing
    1174:   `[git] land` is `"pr"`, through a pull request of its own (*Landing through a pull request*,
    1247:with `land = "pr"` and `[git] direct` unset, the `direct` question (*Landing through a pull
    1261:checkout and proposed instead, and nothing is committed on the base branch here (*Landing through a
    1852:Ready` and `■ Landing`, each with its count, and one with nothing under it printed alone. `Landing`
    1857:request recorded says what it waits on instead, with its next step and its URL (*Landing through a
    1885:missing one is never taken for none (*Landing through a pull request* says how often it is read).
    1913:counts in the section's total; one still running is under Landing instead. The
    1945:(`runs/land-step.md`), at `test` before its commit or on a shipped change, whose Landing card says
    1962:hand whose review is written or whose gate is green), **Landing** (being shipped by hand, or
    1980:a stopped landing (`Landing stopped at gate · fix it, then land again`, or, while a patch round runs
    1981:on it, `Landing stopped at gate · patch round 1 is fixing it, wait`), an open escalation
    2001:Stalled, the accent in Ready, the gate's in Landing). The header holds, in order, a Seeds button
    2027:A change `/sdlc:ship` is working on sits under Landing, its card saying `shipping: <step>`
    2100:landing marked at its step with why, in Landing before its commit and after. Its next step names the

### Call 156

Command:
    sed -n 1848,1862p docs/REFERENCE.md
Exit: 0
Output:
    `memory held outside the factory`, with the retry and deadline.

    `status` groups the open changes by the board's columns (below), in its order, by the same rule
    (`column()` in `sdlc.py`, which the board calls): `■ Planned`, `■ Designing`, `■ Building`, `■
    Ready` and `■ Landing`, each with its count, and one with nothing under it printed alone. `Landing`
    lists each shipped or dropped change waiting on close, a stopped rebase's included, on a `→
    /sdlc:close NNN` line, but `→ /sdlc-factory:land NNN` for one a stopped train put back (its
    landing commit on its branch, no `Close` commit for it on the base), which lands again through the
    train's gate, and a factory landing in flight on its change's line. A shipped change with a pull
    request recorded says what it waits on instead, with its next step and its URL (*Landing through a
    pull request*). While a patch round runs on a
    put-back change, its line is the wait instead, `→ the factory is patching it, in patch round <k>:
    wait for it, or /sdlc-factory:build NNN if its session ended`, with no mark to rebase, and names
    the landing again once the round is done or stopped. The board's next step says the same, and
    waits for a patch round at `test` too.

### Call 157

Command:
    git diff scripts/sdlc.py | grep -n "unfinished" 
Exit: 0
Stages: 0 0
Output:
    10:+    says; a landed one whose checkout still stands `unfinished` when the base holds its `Close`
    27:+            member = {**member, "unfinished": bool(close_on_trunk(home, name, trunk))}
    36:+    # A landed one whose close is unfinished first: the landing finishes it before anything else.
    38:+                  if c.get("unfinished") or c["state"] in ("proposed", "live")), None)  # fmt: skip
    46:+        elif c.get("unfinished"):
    47:+            said = "landed, its close unfinished"
    55:+def close_unfinished(home: Path, rec: dict, trunk: str | None) -> bool:
    88:+def unfinished_said(trunk: str | None, number: str) -> str:
    90:+    return f"landed on {trunk}, its close unfinished: /sdlc:close {number} finishes it"
    100:+    the base whose close stopped part way says that before either (`unfinished_said()`, 792)."""
    103:+    if rec.get("unfinished"):
    104:+        return (f"    {rec['id']}  {rec['slug']:<28} → {unfinished_said(a.get('trunk'), rec['id'])}")
    116:+        # And each change close is for, and whether its close is unfinished (792 R8).
    118:+                  "unfinished": close_unfinished(home, r, cfg["git"]["base"])}
    137:+        rec["unfinished"] = close_unfinished(home, rec, a["trunk"])

### Call 158

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old="""each `landed` (`landed, its close unfinished` while its worktree
    stands, the first to land), `put back`"""
    new="""each `landed` (`landed, its close unfinished` while its worktree
    stands, and the land command then names it first), `put back`"""
    assert old in s
    s=s.replace(old,new)
    old2="`changes` (`change`, `state`, `step`, `after`,\n`waits`)"
    assert old2 in s, "no"
    s=s.replace(old2,"`changes` (`change`, `state`, `step`, `after`,\n`waits`, and `unfinished` on a landed one)")
    open(p,'w',newline="\n").write(s)
    EOF
    sed -n 1872,1880p docs/REFERENCE.md
Exit: 0
Output:
    `■ Train`, after those states and printed only while a factory's landing train is under way, lists
    its changes in the train's order, each `landed` (`landed, its close unfinished` while its worktree
    stands, and the land command then names it first), `put back` or at its own landing step (`at gate`,
    `at wait: stack on 012-sort-drafts`, `stopped at review`; `no step recorded` before its first), then
    `its loop is running`, or `no loop runs it: /sdlc-factory:land NNN`, for the first change still to
    land. `status --json` gives the same as `train`: `changes` (`change`, `state`, `step`, `after`,
    `waits`, and `unfinished` on a landed one), `running` and `command`, or null with no train, or one whose state won't read.

    `■ On the remote`, after that and printed only when it holds a change or a reason below, lists each

### Call 159

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    s=s.replace("""`waits`, and `unfinished` on a landed one), `running` and `command`, or null with no train, or one whose state won't read.""",
    """`waits`, and `unfinished` on a landed one), `running` and `command`, or null with no train, or one
    whose state won't read.""")
    s=s.replace("""`ready` list (`change`, `kind`, `unfinished`), each change waiting on close (792). A shipped change with a pull
    request recorded""","""`ready` list (`change`, `kind`, `unfinished`), each change waiting on close (792). A shipped
    change with a pull request recorded""")
    open(p,'w',newline="\n").write(s)
    EOF
    git diff docs/REFERENCE.md | grep '^+' | awk 'length>101'
Exit: 0
Stages: 0 0 0
Output:
    +change with a pull request recorded says what it waits on instead, with its next step and its URL (*Landing through a

### Call 160

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old="""change with a pull request recorded says what it waits on instead, with its next step and its URL (*Landing through a
    pull request*). While"""
    new="""change with a pull request recorded says what it waits on instead, with its next step and its URL
    (*Landing through a pull request*). While"""
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    799 |     intent = _folder(tree) / "intent.md"
    800 |     text = intent.read_text(encoding="utf-8").replace("origin:", "fixes: [2026-12-31-9]\norigin:", 1)
        |                                                                                                     ^
    801 |     intent.write_text(text, encoding="utf-8", newline="\n")
    802 |     return tree
        |

    E501 Line too long (102 > 100)
       --> tests/test_land_pr.py:901:101
        |
    899 |     assert _git(root, "log", "-1", "--format=%s", "main") == f"Close {branch}"
    900 |     found = {"id": "2026-12-31-9", "date": "2026-12-31", "fields": {}}
    901 |     monkeypatch.setattr(pr.sdlc.register_github, "entries_of", lambda home, ids: {found["id"]: found})
        |                                                                                                     ^^
    902 |     code, out = pr._close(root, "001", capsys, monkeypatch)
    903 |     assert code == 0 and not tree.exists(), out
        |

    Found 6 errors.
    [*] 1 fixable with `--fix`.

### Call 161

Command:
    python3 - <<'EOF'
    import re
    def rep(p, old, new):
        s=open(p).read(); assert old in s, (p, old); open(p,'w',newline="\n").write(s.replace(old,new,1))
    rep('scripts/sdlc.py', """    says; a landed one whose checkout still stands `unfinished` when the base holds its `Close`
        (`close_on_trunk()`, 792); whether a loop is `running` it (`train_run_held()`, tried only with a train); and with""",
    """    says; a landed one whose checkout still stands `unfinished` when the base holds its `Close`
        (`close_on_trunk()`, 792); whether a loop is `running` it (`train_run_held()`, tried only with
        a train); and with""")
    rep('scripts/sdlc.py', """    the line holds none, None when git can't read it. How `put_back()`, `status` (792 R8) and close's
        `unknown_fixes()` tell""", """    the line holds none, None when git can't read it. How `put_back()`, `status` (792 R8) and
        close's `unknown_fixes()` tell""")
    rep('scripts/sdlc.py', """        return (f"    {rec['id']}  {rec['slug']:<28} → {unfinished_said(a.get('trunk'), rec['id'])}")""",
    """        said = unfinished_said(a.get("trunk"), rec["id"])
            return f"    {rec['id']}  {rec['slug']:<28} → {said}\"""")
    rep('tests/test_land_direct_train.py', """    assert "rerun /sdlc-factory:land, which finishes it, or /sdlc:close 001" == out["way_on"]""",
    """    assert out["way_on"] == "rerun /sdlc-factory:land, which finishes it, or /sdlc:close 001\"""")
    rep('tests/test_land_pr.py', """    text = intent.read_text(encoding="utf-8").replace("origin:", "fixes: [2026-12-31-9]\\norigin:", 1)""",
    """    text = intent.read_text(encoding="utf-8")
        text = text.replace("origin:", "fixes: [2026-12-31-9]\\norigin:", 1)""")
    rep('tests/test_land_pr.py', """    monkeypatch.setattr(pr.sdlc.register_github, "entries_of", lambda home, ids: {found["id"]: found})""",
    """    held = {found["id"]: found}
        monkeypatch.setattr(pr.sdlc.register_github, "entries_of", lambda home, ids: held)""")
    EOF
    sed -n 18045,18053p scripts/sdlc.py; uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    4226 +         "; ".join((closed or {}).get("refusals") or [])
    4227 +         or said.strip()[-300:]
    4228 +         or (f"close exited {code}")
    4229 |     )
         |

    unformatted: File would be reformatted
        --> tests/test_train.py:1469:43
         |
    1468 |     assert code == 0, out
         -     assert out.get("left_unfinished") == [
         -         {"change": trees[0].name, "way_on": "/sdlc:close 001"}
         -     ], out
    1469 +     assert out.get("left_unfinished") == [{"change": trees[0].name, "way_on": "/sdlc:close 001"}], (
    1470 +         out
    1471 +     )
    1472 |     assert [p["change"] for p in out["put_back"]] == [trees[1].name], out
         |

    2 files would be reformatted, 554 files already formatted

### Call 162

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert old in s, (p, old); open(p,'w',newline="\n").write(s.replace(old,new,1))
    rep('plugins/factory/scripts/landing.py', """    return "; ".join((closed or {}).get("refusals") or []) or said.strip()[-300:] or (
            f"close exited {code}"
        )""", """    refusals = "; ".join((closed or {}).get("refusals") or [])
        return refusals or said.strip()[-300:] or f"close exited {code}\"""")
    rep('tests/test_train.py', """    assert out.get("left_unfinished") == [
            {"change": trees[0].name, "way_on": "/sdlc:close 001"}
        ], out""", """    left = [{"change": trees[0].name, "way_on": "/sdlc:close 001"}]
        assert out.get("left_unfinished") == left, out""")
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    556 files already formatted

### Call 163

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py tests/test_train_loop.py tests/test_land_direct_train.py tests/test_land_pr.py tests/test_status.py tests/test_modules.py tests/test_train_patch.py 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ......................................s................................. [ 20%]
    ........................................................................ [ 30%]
    ........................................................................ [ 40%]
    ........................................................................ [ 50%]
    ........................................................................ [ 60%]
    ........................................................................ [ 70%]
    ........................................................................ [ 80%]
    ........................................................................ [ 90%]
    ........................................................................ [100%]
    719 passed, 1 skipped in 707.11s (0:11:47)

### Call 164

Command:
    uv run --group dev pytest -q -n 1 tests/test_archive.py tests/test_direct_landing.py tests/test_register_github.py tests/test_pull_request.py tests/test_skills.py 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 87%]
    ........................................................................ [ 91%]
    ........................................................................ [ 95%]
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    1801 passed, 1 skipped in 407.43s (0:06:47)

### Call 165

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 792 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 16.127 tests/test_stage_lifecycle.py
    remote-gate-time 2.648 tests/test_stalled.py
    remote-gate-time 16.435 tests/test_surface.py
    remote-gate-time 44.614 tests/test_train.py
    remote-gate-time 60.054 tests/test_train_resolve.py
    remote-gate-time 2.649 tests/test_tune.py
    remote-gate-time 4.704 tests/test_unrun.py
    remote-gate-time 3.493 tests/test_update.py
    remote-gate-time 22.220 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_land_question.py::test_a_person_step_is_never_an_acceptance_check - AssertionError: assert {'accept', 'a...'commit', ...} == {'accept', 'a...'commit', ...}
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    FAILED tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other - AssertionError: ['never seen: landed to None by train']
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[landed] - AssertionError: ["landing._land_close_step in landed says '008-reopen-drafts has landed on main, but its close stopped with nothing
    FAILED tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out - AssertionError: ['train._unfinished reads the state: list it']
    FAILED tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing - AssertionError: /tmp/pytest-of-runner/pytest-0/popen-gw0/test_a_put_back_change_names_t0/repo/.sdlc/work — 4 open, 7 total   today: 2026-12-31
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: closing._close_here reads the state: list it
    Remote gate red (red at gate (2): pytest, gate (4): pytest, gate (1): pytest): run 52905865178
    792-a-landing-finishes-every-close-it-started: the remote gate warns: the gate mirror's Actions budget runs out in about 0.6 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there

### Call 166

Command:
    uv run --group dev pytest -q -n 1 tests/test_land_question.py::test_a_person_step_is_never_an_acceptance_check tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses "tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing" tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out tests/test_train_lifecycle.py 2>&1 | grep -E "^E |Error|assert" | head -60
Exit: 0
Stages: 1 0 0
Output:
    E                                       003 — Draft export
    E
    E         ■ Landing: 2
    E             033  draft-back                   → landed on main, its close unfinished: /sdlc:close 033 finishes it
    E             067  hand-landing                 → /sdlc:close 067  (behind main by 1: rebase and ship again)
    E
    E         ■ Unreleased: 1
    E             set release.version_files in .sdlc/config.toml to release them
    E             033  draft-back                   ?
    E
    E         ■ Problems: 22
    E             ⚠  .sdlc/work/001-reopen-drafts: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
    E             ⚠  .sdlc/work/001-reopen-drafts: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.
    E             ⚠  .sdlc/work/001-reopen-drafts: intent.md: no `## Approach` section. /sdlc:intent Step 3 — Draft and show it (Approach) supplies it.
    E             ⚠  .sdlc/work/002-draft-history: spec.md is still the template at stage: design
    E             ⚠  .sdlc/work/002-draft-history: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
    E             ⚠  .sdlc/work/002-draft-history: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.
    E             ⚠  .sdlc/work/003-draft-export: tier 2 at stage: test has no spec.md
    E             ⚠  .sdlc/work/003-draft-export: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
    E             ⚠  .sdlc/work/003-draft-export: intent.md: no `## Outcome` section. /sdlc:intent Step 1 — Interview (Outcome) supplies it.

### Call 167

Command:
    grep -n "def test_a_put_back_change_names_the_factory_s_landing" -A70 tests/test_board.py | grep -n "close 033\|Close\|landed\|033" | head -30
Exit: 0
Stages: 0 0 0
Output:
    3:4509-    its branch's tip, and no `Close` commit for it on the base) names `/sdlc-factory:land NNN` in
    4:4510-    `status` and on the board, as the factory's `_unlanded_shipped()` reads it; one shipped by hand
    5:4511-    still names `/sdlc:close NNN`, and so does the put-back one once its `Close` commit is on the
    7:4513-    folder = _worktree(repo, "033-draft-back", 1, "shipped", commit=["src/back.py"], factory=True)
    13:4519-    assert f"033  {'draft-back':<28} → /sdlc-factory:land 033\n" in out, out
    16:4522-    assert cards["033-draft-back"]["next"] == "/sdlc-factory:land 033"
    18:4524-    _git(repo, "commit", "-q", "--allow-empty", "-m", "Close 033-draft-back")
    20:4526-    assert f"033  {'draft-back':<28} → /sdlc:close 033" in out, out
    21:4527-    assert _cards(repo)["033-draft-back"]["next"] == "/sdlc:close 033"

### Call 168

Command:
    sed -n 4505,4530p tests/test_board.py; grep -n "R8" -A6 .sdlc/work/792-*/spec.md | head -20
Exit: 0
Stages: 0 0
Output:
        assert f"033  {'draft-back':<28} → /sdlc:close 033" in out, out
        assert _cards(repo)["033-draft-back"]["next"] == "/sdlc:close 033"


    @pytest.mark.portable
    46:8. **R8.** `sdlc.py status` reads one fact: whether the base branch's first-parent line holds `Close <branch>` (`put_back()`'s reading, made one shared helper).
    47-   - **Landing section.** A shipped change with its worktree still standing and its `Close <branch>` on that line is listed with `landed on <base>, its close unfinished: /sdlc:close <NNN> finishes it`. That wording replaces `proposal_sai
    48-   - **Train section.** Such a member's line says `landed, its close unfinished`.
    49-
    50-   A test in `tests/test_status.py` covers each way of landing, with and without a train's state, and fails on either line.
    51-
    52-**The issue says the change landed (bug 2026-12-31-54)**
    --
    121:**Status (`sdlc.py`).** `put_back()`'s first git read becomes a helper, `close_on_trunk(home, branch, trunk)`, which both `put_back()` and `status`'s loop over `a["ready"]` call. A shipped record whose `Close` is on the line gets `unfin
    122-
    123-**The archive (`trackers/github.py`).** In `archive()`, `told` compares the text above `_kept()` with the rendered body for every reason, not only `not planned`. A new `_labels_held(issue, change)` is true when `(have & _managed(change)
    124-- the body edit;
    125-- `_reconcile()`, whose label refusal never stops an archive;
    126-- `_fill_and_close()`, which skips posted comments by header and closes nothing when `shut`;
    127-- the read-back.

### Call 169

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert old in s, (p, old); open(p,'w',newline="\n").write(s.replace(old,new,1))
    rep('tests/test_board.py', """    still names `/sdlc:close NNN`, and so does the put-back one once its `Close` commit is on the
        base.\"\"\"""", """    still names `/sdlc:close NNN`, and so does the put-back one once its `Close` commit is on the
        base, its line then saying its close is unfinished (792 R8).\"\"\"""")
    rep('tests/test_board.py', """    assert f"033  {'draft-back':<28} → /sdlc:close 033" in out, out
        assert _cards(repo)["033-draft-back"]["next"]""", """    said = "landed on main, its close unfinished: /sdlc:close 033 finishes it"
        assert f"033  {'draft-back':<28} → {said}\\n" in out, out
        assert _cards(repo)["033-draft-back"]["next"]""")
    EOF
    sed -n 770,800p tests/test_land_question.py
Exit: 0
Output:
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        entry = batch["batch"][0]
        assert entry["checks"] == [] and entry["person"] == [STEP]
        assert not any("acceptance checks" in s for s in entry["signals"]), entry["signals"]
        assert factory.landing._checks_now(folder, tree)[0] == []
        assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["details"]
        assert set(factory.train.RUN_STEPS) == {
            "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
            "arbitrate", "mend", "close", "wait", "patch", "patch-build", "patch-check", "patch-fix",
            "patch-arbitrate", "patch-mend", "patch-end", "marshal", "patch-aside",
        }  # fmt: skip


    @needs_uv
    @pytest.mark.parametrize("check", [None, "true"], ids=["no-check", "check"])
    def test_land_check_words_an_ungated_question(tmp_path, capsys, check) -> None:
        """217 R7: `land-check` asks the ungated question only when the base branch names no
        `[commands] check`, read from the base branch, never the checkout."""
        root = _repo(tmp_path)
        if check:

### Call 170

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert old in s, (p, old); open(p,'w',newline="\n").write(s.replace(old,new,1))
    rep('tests/test_land_question.py', """    round, 596's `marshal` and 614's `patch-aside` beside them.\"\"\"""", """    round, 596's `marshal`, 614's `patch-aside` and 792's `finish` beside them.\"\"\"""")
    rep('tests/test_land_question.py', """        "patch-arbitrate", "patch-mend", "patch-end", "marshal", "patch-aside",
        }  # fmt: skip""", """        "patch-arbitrate", "patch-mend", "patch-end", "marshal", "patch-aside", "finish",
        }  # fmt: skip""")
    EOF
    grep -n "def test_a_killed_proposal_s_unread_bug_is_named_by_the_finish\|def test_an_old_record_s_unread_bug_is_read_from_its_close_commit" -A25 tests/test_land_pr.py | grep -n "monkeypatch\|def "
Exit: 0
Stages: 0 0
Output:
    1:824:def test_a_killed_proposal_s_unread_bug_is_named_by_the_finish(
    2:825-    tmp_path, fake, remote, capsys, monkeypatch
    19:842-def test_a_proposal_close_exited_on_still_names_its_unread_bug(
    20:843-    tmp_path, fake, remote, capsys, monkeypatch
    28:864:def test_an_old_record_s_unread_bug_is_read_from_its_close_commit(
    29:865-    tmp_path, fake, remote, capsys, monkeypatch
    49:885-def test_a_local_close_rerun_past_its_commit_names_what_the_commit_recorded(
    50:886-    tmp_path, fake, remote, capsys, monkeypatch

### Call 171

Command:
    sed -n 820,885p tests/test_land_pr.py
Exit: 0
Output:
    ) -> None:
        """792 R14: a proposal recorded before 792 keeps no note, and the train's copy is gone too: the
        finish names the bug its `Close` commit's `Sdlc-Fixes:` line records as unknown, with the
        fixed sentence for why."""
        root = _repo(tmp_path)
        a = _fixing(root, "aa")
        assert _begin(root, capsys)[0] == 0
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "proposed", out
        _train_forgets(root, a.name)
        path = root / ".git" / "sdlc-proposals.json"
        record = json.loads(path.read_text(encoding="utf-8"))
        assert record[a.name].pop("fixes_unknown") == UNREAD_BUG, record
        path.write_text(json.dumps(record), encoding="utf-8", newline="\n")
        out = _finished_naming(root, tmp_path, remote, fake, capsys, a.name)
        assert out.get("fixes_unknown") == {"ids": UNREAD_BUG["ids"],
                                            "why": sdlc.closing.UNKNOWN_FIX_WHY}, out  # fmt: skip


    def test_a_local_close_rerun_past_its_commit_names_what_the_commit_recorded(

### Call 172

Command:
    python3 - <<'EOF'
    p='tests/test_land_pr.py'
    s=open(p).read()
    for name in ("test_a_killed_proposal_s_unread_bug_is_named_by_the_finish", "test_an_old_record_s_unread_bug_is_read_from_its_close_commit"):
        old=f"def {name}(\n    tmp_path, fake, remote, capsys, monkeypatch\n) -> None:"
        assert old in s
        s=s.replace(old, f"def {name}(tmp_path, fake, remote, capsys) -> None:")
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format --check tests/test_land_pr.py; uv run --group dev pytest -q tests/test_train_lifecycle.py tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out 2>&1 | grep -E "^E " | head -30
Exit: 0
Stages: 1 0 0
Output:
    826 + ) -> None:
    827 |     """2026-12-31-50 (792 R13): close keeps the note with its proposal, so the train's own copy
    --------------------------------------------------------------------------------
    863 |
        - def test_an_old_record_s_unread_bug_is_read_from_its_close_commit(tmp_path, fake, remote, capsys) -> None:
    864 + def test_an_old_record_s_unread_bug_is_read_from_its_close_commit(
    865 +     tmp_path, fake, remote, capsys
    866 + ) -> None:
    867 |     """792 R14: a proposal recorded before 792 keeps no note, and the train's copy is gone too: the
        |

    1 file would be reformatted
    E       AssertionError: ['never seen: landed to None by train']
    E       assert not ['never seen: landed to None by train']
    E       AssertionError: ["landing._land_close_step in landed says '008-reopen-drafts has landed on main, but its close stopped with nothing close named left', its cell 'main moved since 008-reopen-drafts was gated'"]
    E       assert not ["landing._land_close_step in landed says '008-reopen-drafts has landed on main, but its close stopped with nothing close named left', its cell 'main moved since 008-reopen-drafts was gated'"]
    E       AssertionError: ['train._unfinished reads the state: list it']
    E       assert not ['train._unfinished reads the state: list it']
    E       AssertionError: closing._close_here reads the state: list it
    E       assert not ['closing._close_here reads the state: list it']

### Call 173

Command:
    uv run --group dev ruff format -q tests/test_land_pr.py && grep -n "MEMBER_LIFECYCLE" scripts/run_records.py | head; grep -n "^MEMBER_LIFECYCLE" -A80 scripts/run_records.py | grep -n "landed" 
Exit: 0
Stages: 0 0
Output:
    1737:# holds its lock; `begins` holds the states a second one may begin in. `MEMBER_LIFECYCLE` is one
    1754:MEMBER_LIFECYCLE = {
    1788:    """Change `name`'s state in `train`, as `read_train()` gives it, one of `MEMBER_LIFECYCLE`'s:
    2:1755-    "states": ("live", "proposed", "landed", "ejected"),
    8:1761-        ("live", "landed", "land --close"),
    10:1763-        ("proposed", "landed", "land --close"),  # GitHub merged it, and close finished it
    16:1769-        ("landed", None, "train --stop"),
    18:1771-        ("landed", None, "train"),  # the train ended
    21:1774-    "builds": (None, "landed", "ejected"),
    37:1790-    and not yet finished (555 R18): a `proposed` record and no `landed`."""
    41:1794-    if mine.get("landed"):
    42:1795-        return "landed"

### Call 174

Command:
    sed -n 1730,1800p scripts/run_records.py
Exit: 0
Output:
        holds the run lock (`held`), both the caller's to read."""
        if train is None:
            return None
        return "running" if held else "under way"


    def member_state(train: dict | None, name: str) -> str | None:
        """Change `name`'s state in `train`, as `read_train()` gives it, one of `MEMBER_LIFECYCLE`'s:
        None with no train, or one that doesn't name it. `proposed` is one whose pull request is open
        and not yet finished (555 R18): a `proposed` record and no `landed`."""
        mine = (train or {}).get("changes", {}).get(name)
        if mine is None:
            return None
        if mine.get("landed"):
            return "landed"
        return "ejected" if mine.get("ejected") else "proposed" if mine.get("proposed") else "live"


    # A change's stage (523), its intent's `stage:` line, which is the state: no function gives it. The
    # states are in the order a change goes through them, `spike` aside, which is entered from any open

### Call 175

Command:
    grep -n "def test_each_command_makes_a_changes_declared_moves_and_no_other\|def test_every_reader_of_a_changes_state_says_what_its_cell_does\|def test_no_reader_of_either_state_is_left_out" tests/test_train_lifecycle.py
Exit: 0
Output:
    218:def test_each_command_makes_a_changes_declared_moves_and_no_other(
    932:def test_every_reader_of_a_changes_state_says_what_its_cell_does(
    953:def test_no_reader_of_either_state_is_left_out() -> None:

### Call 176

Command:
    sed -n 150,330p tests/test_train_lifecycle.py
Exit: 0
Output:
                                                     "outcome": None}]}  # fmt: skip
        path.write_text(json.dumps(state), encoding="utf-8", newline="\n")
        tree = root / ".claude" / "worktrees" / NEXT
        folder = tree / ".sdlc" / "work" / NEXT
        file_ruling(factory, root, folder, "runs/marshal-1.md", "RULING: CONTINUE\nADD: 001\n")


    def _only_next(root: Path) -> None:
        """The train under way in `root` as one over 002 alone, so 001 is in none."""
        path = factory.train.train_path(root)
        state = json.loads(path.read_text(encoding="utf-8"))
        state["order"].remove(MINE)
        del state["changes"][MINE]
        path.write_text(json.dumps(state), encoding="utf-8", newline="\n")


    # A train state as `status` may meet it: good, and garbled in each way a reader can meet.
    TRAIN_TEXTS = [
        json.dumps({"order": ["002-bb", "001-aa", "003-cc"], "changes": {
            "001-aa": {}, "002-bb": {"landed": "0" * 40}, "003-cc": {"ejected": "its gate is red"}}}),

### Call 177

Command:
    sed -n 840,1000p tests/test_train_lifecycle.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_no_reader_of_either_state_is_left_out() -> None:
        """R9: every function in the scripts that reads the train's state or a change's in it is
        listed, and none that no longer does. The finder is shown to catch a sample."""
        sample = (
            "def asked(root):\n    return factory.read_train(root)\n"
            "def carded(card):\n    return card.get('loop_idle')\n"
            "def taken(state):\n    return state['ejected']\n"
            "def other(state):\n    return state['order']\n"
        )
        assert lifecycles.found_in("train", sample, _reads) == {
            "train.asked", "train.carded", "train.taken"
        }  # fmt: skip
        assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
        left = lifecycles.unlisted(
            lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
        )
        assert not left, left

### Call 178

Command:
    grep -n "_land_close_step\|_stop_unfinished\|\"train._train_stop\"\|def _stands" -A12 tests/test_train_lifecycle.py | head -80
Exit: 0
Stages: 0 0
Output:
    694-
    695-def _state_of(members: list[dict]) -> str | None:
    --
    832:    "landing._close_guards": "the checks `_land_close_step()` makes before a close, its cells",
    833-    "landing._close_here": "records a live change landed by its local close, for "
    834:    "`_land_close_step()`",
    835-    "landing._pr_first": "refuses a proposal unless the change is live and next, for "
    836:    "`_land_close_step()`",
    837-    "patch_round._patch_task": "finds the checkout holding a red the marshal laid on another "
    838-    "change (596), deciding nothing by the train's state",
    839-    "landing._land_commit": "reads whether the marshal added the change, for its commit's "
    840-    "`joined=` (604), deciding nothing by its state",
    841-    "landing.red_at_landing": "reads the train's gate entries for the change, whether one read "
    842-    "red at landing (651 R1), deciding nothing by its state",
    843-    "autopilot.preview": "warns of a train under way (729), deciding nothing by its state",
    844-    "autopilot.end_stopped": "names the train a crashed run left, with its ways on (729), "
    845-    "touching nothing",
    846-    "autopilot.resume_train": "the run's own train, which `train_there()` found standing still, "
    847-    "its live changes' `land-check` (D3), checks and `train --run`, or `train --stop` (729)",
    848-}

### Call 179

Command:
    grep -n "def _by_live\|def _closed" -A16 tests/test_train_lifecycle.py; sed -n 515,560p tests/test_train_lifecycle.py
Exit: 0
Output:
        entry = factory.read_train(root)["changes"].get(NAME)
        return entry and entry.get("failed")


    def _after(act: object, said: Callable[[], object]) -> object:
        return said()


    def _refused(run, fn, *args, **kwargs) -> str:
        out = run(fn, *args, **kwargs)[1]
        return "; ".join(out.get("refusals") or []) or out.get("state") or out.get("verdict") or ""


    LEAK = "notes.md:1"
    PATCHED_ONLY = "land --patched is a train's step"


    def _leaks(root: Path, run) -> list[str]:
        """The lines a landing gate refuses, with a home path in 008's folder and in the one below."""
        for name in ("007-below", NAME):

### Call 180

Command:
    grep -n "def _unfinished" -A8 plugins/factory/scripts/train.py; grep -n "def _change_checkouts" -A10 plugins/factory/scripts/*.py | head -14; sed -n 587,600p tests/test_train_lifecycle.py
Exit: 0
Output:
    plugins/factory/scripts/train.py-1240-    is gone has none, as git run in it had."""
    plugins/factory/scripts/train.py-1241-    found = {}
    plugins/factory/scripts/train.py-1242-    listed = dict(factory.worktrees(main))
    plugins/factory/scripts/train.py-1243-    for path in factory._all_checkouts(main):
    plugins/factory/scripts/train.py-1244-        if not path.is_dir():
    plugins/factory/scripts/train.py-1245-            continue
    MEMBER_READERS = {
        "run_records.member_state": (
            lambda root, run: records.member_state(factory.read_train(root), NAME),
            {None: None, "live": "live", "landed": "landed", "ejected": "ejected",
             "proposed": "proposed"}),
        "run_records.train_members": (
            lambda root, run: _state_of(records.train_members(_text(root))),
            {None: None, "live": "live", "landed": "landed", "ejected": "ejected",
             "proposed": "proposed"}),
        "sdlc.train_of": (
            lambda root, run: _state_of(sdlc.train_of(root)["changes"]),
            {None: None, "live": "live", "landed": "landed", "ejected": "ejected",
             "proposed": "proposed"}),
        "sdlc._train_lines": (

### Call 181

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert old in s, (p, old); open(p,'w',newline="\n").write(s.replace(old,new,1))
    p='tests/test_train_lifecycle.py'
    rep(p, """    "landing._land_close_step": (
            _closed, _by_live("moved", f"main moved since {NAME} was gated", f"{NAME} isn't shipped")),""",
    """    # 792: a landed one whose worktree stands is finished, its close run again.
        "landing._land_close_step": (
            _closed, {**_by_live("moved", f"main moved since {NAME} was gated", f"{NAME} isn't shipped"),
                      "landed": f"{NAME} has landed on main, but its close stopped with nothing close "
                      "named left"}),
        "train._unfinished": (
            lambda root, run: factory.train._unfinished(factory.read_train(root), {NAME: root}),
            {**_by_live([], []), "landed": [NAME]}),""")
    EOF
    uv run --group dev ruff format --check tests/test_train_lifecycle.py; uv run --group dev pytest -q "tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does" tests/test_train_lifecycle.py::test_no_reader_of_either_state_is_left_out tests/test_train_lifecycle.py::test_every_reader_has_a_cell_for_every_state 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    1 file already formatted
    ........                                                                 [100%]
    8 passed in 6.69s
    [This command modified 1 file you've previously read: tests/test_train_lifecycle.py. Call Read before editing.]

### Call 182

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert old in s, (p, old); open(p,'w',newline="\n").write(s.replace(old,new,1))
    p='tests/test_train_lifecycle.py'
    rep(p, """            elif state:
                    gone = {"bb": ENTRY["ejected"]} if way == "nothing left" else {}
                    _edit(root, aa={**ENTRY[state], "fault": "its gate is red"}, **gone)""",
    """            elif state:
                    gone = {"bb": ENTRY["ejected"]} if way == "nothing left" else {}
                    _edit(root, aa={**ENTRY[state], "fault": "its gate is red"}, **gone)
                    if state == "landed" and way == "nothing left":
                        # Its close finished: a landed change whose worktree stands is finished
                        # first (792).
                        tree = root / ".claude" / "worktrees" / MINE
                        _git(root, "worktree", "remove", "--force", str(tree))""")
    EOF
    uv run --group dev ruff format --check tests/test_train_lifecycle.py && uv run --group dev pytest -q -n 1 tests/test_train_lifecycle.py tests/test_board.py::test_a_put_back_change_names_the_factory_s_landing tests/test_land_question.py::test_a_person_step_is_never_an_acceptance_check tests/test_suite_shape.py 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    1 file already formatted
    use 'remove -f -f' to override or unlock first
    =========================== short test summary info ============================
    FAILED tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
    1 failed, 50 passed in 26.94s
    [This command modified 1 file you've previously read: tests/test_train_lifecycle.py. Call Read before editing.]

### Call 183

Command:
    python3 - <<'EOF'
    p='tests/test_train_lifecycle.py'
    s=open(p).read()
    old='_git(root, "worktree", "remove", "--force", str(tree))'
    assert old in s
    s=s.replace(old,'_git(root, "worktree", "remove", "--force", "--force", str(tree))  # it is locked')
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format --check tests/test_train_lifecycle.py && uv run --group dev ruff check tests/test_train_lifecycle.py && uv run --group dev pytest -q tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other 2>&1 | tail -4
Exit: 1
Stages: 1
Output:
    unformatted: File would be reformatted
       --> tests/test_train_lifecycle.py:267:26
        |
    266 |                     tree = root / ".claude" / "worktrees" / MINE
        -                     _git(root, "worktree", "remove", "--force", "--force", str(tree))  # it is locked
    267 +                     _git(
    268 +                         root, "worktree", "remove", "--force", "--force", str(tree)
    269 +                     )  # it is locked
    270 |             if way in ("pr", "waits", "merged", "red"):
        |

    1 file would be reformatted

### Call 184

Command:
    python3 - <<'EOF'
    p='tests/test_train_lifecycle.py'
    s=open(p).read()
    old='''                    # Its close finished: a landed change whose worktree stands is finished
                        # first (792).
                        tree = root / ".claude" / "worktrees" / MINE
                        _git(root, "worktree", "remove", "--force", "--force", str(tree))  # it is locked'''
    new='''                    # Its close finished: a landed change whose worktree stands is finished
                        # first (792). The worktree is locked, so it takes two `--force`s.
                        tree = str(root / ".claude" / "worktrees" / MINE)
                        _git(root, "worktree", "remove", "--force", "--force", tree)'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format --check tests/test_train_lifecycle.py && uv run --group dev ruff check tests/test_train_lifecycle.py && uv run --group dev pytest -q tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other 2>&1 | tail -4
Exit: 1
Stages: 1
Output:
    1 file already formatted
    E501 Line too long (101 > 100)
       --> tests/test_train_lifecycle.py:666:101
        |
    664 |     # 792: a landed one whose worktree stands is finished, its close run again.
    665 |     "landing._land_close_step": (
    666 |         _closed, {**_by_live("moved", f"main moved since {NAME} was gated", f"{NAME} isn't shipped"),
        |                                                                                                     ^
    667 |                   "landed": f"{NAME} has landed on main, but its close stopped with nothing close "
    668 |                   "named left"}),
        |

    Found 1 error.

### Call 185

Command:
    python3 - <<'EOF'
    p='tests/test_train_lifecycle.py'
    s=open(p).read()
    old='''        _closed, {**_by_live("moved", f"main moved since {NAME} was gated", f"{NAME} isn't shipped"),
                      "landed": f"{NAME} has landed on main, but its close stopped with nothing close "
                      "named left"}),'''
    new='''        _closed, {
                **_by_live("moved", f"main moved since {NAME} was gated", f"{NAME} isn't shipped"),
                "landed": f"{NAME} has landed on main, but its close stopped with nothing close named "
                "left"}),'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format --check tests/test_train_lifecycle.py && uv run --group dev ruff check tests/test_train_lifecycle.py && uv run --group dev pytest -q -n 1 tests/test_train_lifecycle.py 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    1 file already formatted
    All checks passed!
    bringing up nodes...

    ...........................................                              [100%]
    43 passed in 23.35s
    [This command modified 1 file you've previously read: tests/test_train_lifecycle.py. Call Read before editing.]

### Call 186

Command:
    grep -n "def test_no_function_that_decides_by_a_stage_is_left_out" -A30 tests/test_stage_lifecycle.py; grep -n '"closing\.' tests/test_stage_lifecycle.py | head -20
Exit: 0
Stages: 0 0
Output:
    950-    assert sum(map(len, lists)) == len(set().union(*lists)), "a function is in two lists"
    951-    left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), *lists)
    952-    assert not left, "\n".join(left)
    953-
    954-
    955-@pytest.mark.portable
    956-def test_a_function_names_the_stages_its_entry_says() -> None:
    957-    """R17: the stages each function's source names are its entry's, each entry says what it
    958-    makes of every declared stage, and a function that passes the stage on names none. The reading
    959-    is shown on a sample, through a name given the stage and a collection named."""
    960-    sample = (
    961-        "def direct(rec):\n    return rec['stage'] in ('test', 'ship') and rec['x'] == 'plan'\n"
    962-        "def through(rec):\n    at = rec['stage']\n    return at == 'plan' or at in CLOSED\n"
    963-    )
    964-    shared = {"CLOSED": ast.parse("('shipped', 'dropped')").body[0].value}
    367:    "closing._close_refusals": ("closes", (1,), None, _committed),
    368:    "closing._checkout_refusals": ("closes", (1,), None, _committed),
    810:        "closing._spec_trailer closing._use_lines closing._step_verify closing.measure_change "
    817:        "closing._close_preview closing._through_pr sdlc._open_change_names sdlc.cmd_groups "
    849:    "closing._close_target": "sets the close's `kind`, which `_close_refusals()` asks of",

### Call 187

Command:
    sed -n 795,870p tests/test_stage_lifecycle.py; grep -n "def _reads" -A15 tests/test_stage_lifecycle.py
Exit: 0
Output:
        return {n.targets[0].id: n.value for n in ast.walk(body)
                if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}  # fmt: skip


    885:def _reads(module: str, fn: ast.AST) -> bool:
    886-    """Whether a function reads a change's stage. `metrics.py`'s own `STAGES` are the parts of a
    887-    change's time, `intent` to `close`, never this line."""
    888-    given = {a.arg for a in [*fn.args.args, *fn.args.kwonlyargs]}
    889-    body = ast.Module([n for n in fn.body if not isinstance(n, ast.Expr)
    890-                       or not isinstance(n.value, ast.Constant)], [])  # fmt: skip
    891-    taken = "stage" in given or fn.name == "_stage" and module == "sdlc"
    892-    loads = [n for n in ast.walk(body) if isinstance(n, ast.Subscript | ast.Call | ast.Attribute)
    893-             and isinstance(getattr(n, "ctx", ast.Load()), ast.Load)]  # fmt: skip
    894-    asked = any(
    895-        _is_stage(module, n.slice if isinstance(n, ast.Subscript) else n.func)
    896-        or isinstance(n, ast.Call) and any(
    897-            isinstance(a, ast.Constant) and a.value == "stage" for a in n.args)
    898-        for n in loads if not isinstance(n, ast.Attribute)
    899-    ) or any(isinstance(n, ast.Attribute) and n.attr == "kind"
    900-             and module in ("closing", "land_change") for n in loads)  # fmt: skip

### Call 188

Command:
    python3 - <<'EOF'
    p='tests/test_stage_lifecycle.py'
    s=open(p).read()
    old='''        "board.state factory._commit_failed landing.unmade_edits run_records.landed_tip "
            "sdlc._shipped"'''
    new='''        "board.state closing._close_here factory._commit_failed landing.unmade_edits "
            "run_records.landed_tip sdlc._shipped"'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format --check tests/test_stage_lifecycle.py && uv run --group dev pytest -q -n 1 tests/test_stage_lifecycle.py tests/test_suite_shape.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    1 file already formatted

    ..........................................................               [100%]
    58 passed in 28.35s

### Call 189

Command:
    git grep -n "next_up\|stalled\b" -- skills/status | head; git grep -n "fixes_unknown" -- README.md docs plugins/factory/README.md plugins/factory/skills skills | head
Exit: 0
Stages: 0 0
Output:
    skills/status/SKILL.md:3:description: Report the current state of this repo's change pipeline (.sdlc/work/ — what's open, at what stage, what's stalled) and give the person's next steps, numbered, each with the command to run. Use when the
    skills/status/SKILL.md:83:step its supervisor owes, with nothing running on it, and under it `stalled at <step> for <n>
    skills/status/SKILL.md:166:**Required artifacts by tier** — a change missing one of these is stalled, whatever its stage says:
    skills/status/SKILL.md:247:   the one its `needs you:`, `stalled at` or `→` line names, and its `⚠` lines are the why.
    plugins/factory/README.md:282:  every later run's `fixes_unknown`, the one that finishes the change included, as the loop's exit
    plugins/factory/skills/land/SKILL.md:318:Then each of the loop's `fixes_unknown`, a landed or proposed change whose close recorded a bug
    plugins/factory/skills/land/pr.md:77:the one that proposes it. A bug its close recorded as `unknown` (`fixes_unknown`) is reported by the
    skills/close/SKILL.md:218:fixed, from its `Sdlc-Fixes:` line; with `fixes_unknown`, say which it records as `unknown`, and

### Call 190

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 792 2>&1 | grep -v "remote-gate-time" | tail -20
Exit: 0
Stages: 0 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/792-a-landing-finishes-every-close-it-started/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    792-a-landing-finishes-every-close-it-started: the remote gate warns: the gate mirror's Actions budget runs out in about 0.6 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there

### Call 191

Command:
    ls .sdlc/work/792-*/build/ 2>/dev/null; git status --porcelain | head -40
Exit: 0
Stages: 0 0
Output:
     M plugins/factory/skills/land/steps.md
     M scripts/closing.py
     M scripts/land_change.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M tests/test_archive.py
     M tests/test_board.py
     M tests/test_direct_landing.py
     M tests/test_land_direct_train.py
     M tests/test_land_pr.py
     M tests/test_land_question.py
     M tests/test_modules.py
     M tests/test_register_github.py
     M tests/test_stage_lifecycle.py
     M tests/test_status.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
     M tests/test_train_loop.py
     M tests/train_driver.py
    ?? .sdlc/work/

## Run 2

Session: a2f67ced-e1f9-4016-98fc-4fa29c85ecd9
Task: fix

### Call 1

Command:
    for f in plugins/factory/skills/land/resume.md plugins/factory/README.md; do printf '%s ' $f; tr '\n' ' ' < $f | grep -oE 'next +step +is +`finish`' | wc -l; done; tr '\n' ' ' < docs/REFERENCE.md | grep -oE 'GitHub +already +closed[^.]*\.' ; git diff docs/REFERENCE.md | grep -n "already closed" 
Exit: 0
Output:
    plugins/factory/skills/land/resume.md        1
    plugins/factory/README.md        1
    GitHub already closed, as a direct   landing's push or a merged pull request closes it, counts as archived only once it holds the   landed text and labels: otherwise close writes the landed text and labels over it, and closes or   comments
    43:+  `main`, close closes the issue itself and says why. An issue GitHub already closed, as a direct

### Call 2

Command:
    uv run --quiet --script scripts/sdlc.py accept 792 2>&1 | tail -20
Exit: 0
Stages: 0 0
Output:
      "checks": [
        {
          "name": "The docs say a landing finishes its closes",
          "command": "grep -qzE 'next[[:space:]]+step[[:space:]]+is[[:space:]]+`finish`' plugins/factory/README.md\ngrep -czE \"kept[[:space:]]+in[[:space:]]+the[[:space:]]+train's[[:space:]]+state[[:space:]]+from\" plugins/factory/README.md |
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
      "base": "82fb52554867e4737b0a93d22aec9fa9e03df00a",
      "problems": [],
      "warnings": []
    }

### Call 3

Command:
    grep -rn "isn't a read-only program the list names" plugins/factory/scripts/*.py scripts/*.py | head -3
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:2810:            return f"`{program}` isn't a read-only program the list names"

### Call 4

Command:
    sed -n 2770,2812p plugins/factory/scripts/landing.py | grep -n "def " 
Exit: 0
Stages: 0 0
Output:
    10:def read_only_command(text: str, checkout: Path) -> str | None:

### Call 5

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, sys, re
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    text = Path(".sdlc/work/792-a-landing-finishes-every-close-it-started/checks.md").read_text()
    block = re.search(r"```sh\n(.*?)```", text, re.S).group(1)
    print(repr(f.landing.read_only_command(block, Path.cwd())))
    EOF
Exit: 0
Output:
    'an empty command between separators'

### Call 6

Command:
    grep -n "read_only_command(" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/autopilot.py:1101:    `read_only_command()` refuses, an open finding (378 R14), which no person has seen, an open
    plugins/factory/scripts/autopilot.py:1139:        if refused := factory.landing.read_only_command(check["command"], tree):
    plugins/factory/scripts/factory.py:5960:    """Each of change `folder`'s acceptance checks `landing.read_only_command()` refuses, as the
    plugins/factory/scripts/factory.py:5974:        if why := landing.read_only_command(command, root):
    plugins/factory/scripts/factory.py:11615:    checks' read-only list (`landing.read_only_command()`), or `sed -n` printing lines by number
    plugins/factory/scripts/factory.py:11652:            elif landing.read_only_command(shlex.join(words), here):
    plugins/factory/scripts/landing.py:40:`read_only_command()` passes and the approver judged harmless, never the approver alone) and
    plugins/factory/scripts/landing.py:2779:def read_only_command(text: str, checkout: Path) -> str | None:
    plugins/factory/scripts/landing.py:2915:    `read_only_command()` (`off_list` names those that don't, which stops it before any agent),
    plugins/factory/scripts/landing.py:2943:        if why := read_only_command(c["command"], tree):

### Call 7

Command:
    sed -n 5958,5980p plugins/factory/scripts/factory.py
Exit: 0
Output:
        precheck judges it, read through `sdlc.py checks` as `check_warnings()` reads them, with
        `name`, `command` and the list's `why`, but one naming `"$SDLC_BASE"` (`NAMES_BASE_RE`).
        [] with no `checks.md`; None when the call fails, which is never a refusal."""
        if not (folder / "checks.md").is_file():
            return []
        code, found, _ = _sdlc(["checks", folder.name], root)
        if code or found is None:
            return None
        out = []
        for check in found.get("checks") or []:
            command = str(check.get("command") or "")
            if NAMES_BASE_RE.search(command):
                continue
            if why := landing.read_only_command(command, root):
                out.append({"name": check.get("name"), "command": command,
                            "why": _placeholders(" ".join(why.split()), root)})  # fmt: skip
        return out


    def record_off_list(root: Path, folder: Path, n: int) -> list[str]:

### Call 8

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    root = Path.cwd()
    print(f.off_list_checks(root, root / ".sdlc/work/792-a-landing-finishes-every-close-it-started"))
    EOF
Exit: 0
Output:
    []

### Call 9

Command:
    grep -qzE 'next[[:space:]]+step[[:space:]]+is[[:space:]]+`finish`,[[:space:]]+before[[:space:]]+any[[:space:]]+other' plugins/factory/skills/land/steps.md; echo "steps.md: $?"; grep -qzE 'counts[[:space:]]+as[[:space:]]+archived[[:space:]]+only[[:space:]]+once[[:space:]]+it[[:space:]]+holds[[:space:]]+the[[:space:]]+landed[[:space:]]+text[[:space:]]+and[[:space:]]+labels' README.md; echo "README.md: $?"; git show HEAD:docs/REFERENCE.md | grep -qzE 'GitHub[[:space:]]+already[[:space:]]+closed,[[:space:]]+as[[:space:]]+a[[:space:]]+direct'; echo "REFERENCE at HEAD: $?"
Exit: 0
Output:
    steps.md: 1
    README.md: 1
    REFERENCE at HEAD: 1

