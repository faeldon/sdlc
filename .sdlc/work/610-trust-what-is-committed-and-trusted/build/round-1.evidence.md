# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b13a7c76-f69d-4ffe-9d29-0f2c2fed863a
Task: build

### Call 1

Command:
    ls .sdlc/work/610-trust-what-is-committed-and-trusted/ && cat .sdlc/work/610-trust-what-is-committed-and-trusted/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      each edit to the named function.

    ## Open questions

    None.

    ## Approach

    Nits taken in: 2026-12-26-23, 2026-12-26-31, 2026-12-26-32.

    In `train.py`, read each pushed path's content with `git cat-file blob HEAD:<path>` (through the
    script's own git helper, with `git_env()`) instead of the working tree, and keep the scan's lines
    and file names as they are. In `scripts/sdlc.py`, filter `issue_drop()`'s overflow comments by
    `authorAssociation in TRUSTED`, as `history_of()` and `view()` do. In
    `scripts/register_github.py`, write a test that tries to reach `there()`'s skip; keep it if the test
    reaches it, otherwise remove it and pin that a rerun still posts once.
    ?? .sdlc/work/610-trust-what-is-committed-and-trusted/
    7cb077bd Close 607-piped-runs-count-as-evidence
    eef1098c A builder's piped test runs count as evidence
    13d6dfd6 Close 594-landing-scans-every-pushed-file

### Call 2

Command:
    sed -n 1380,1480p plugins/factory/scripts/train.py && grep -n "def issue_drop" -A50 scripts/sdlc.py && grep -n "TRUSTED" scripts/*.py scripts/trackers/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    9633-        "reason": next((r for t in texts if (r := _dropped_reason(t))), ""),
    9634-        "metrics": None, "sha": None, "drop_sha": None, "source": "issue", "problems": [],
    9635-        "impact": "", "idea": "", "ideas": [], "fixes": [], "reworks": [],
    9636-    }  # fmt: skip
    9637-
    9638-
    9639-def _dropped_reason(text: str) -> str:
    9640-    """The first paragraph under the `Dropped` heading of the `intent.md` block an issue's text
    9641-    holds (`_artifact_block()` demotes it to `####`), or ""."""
    9642-    inside, block, out = False, False, []
    9643-    for line in text.splitlines():
    9644-        if "<b>intent.md</b>" in line:
    scripts/register_github.py:84:TRUSTED = ("OWNER", "MEMBER", "COLLABORATOR")
    scripts/register_github.py:254:    if comment.get("association") not in TRUSTED:
    scripts/register_github.py:280:    if comment.get("association") not in TRUSTED:
    scripts/register_github.py:321:                if c.get("association") in TRUSTED:
    scripts/register_github.py:1109:            if lines[0].strip() != VERDICT_MARK or c.get("association") not in TRUSTED:
    scripts/register_github.py:1165:        if c.get("association") not in TRUSTED:
    scripts/sdlc.py:9618:    # Only a trusted author's comment (`register_github.TRUSTED`): anyone can comment on an
    scripts/sdlc.py:9622:        if c.get("association") in register_github.TRUSTED

### Call 3

Command:
    grep -n "leak\|_scan\|refused line\|pushed" plugins/factory/scripts/train.py | head -60; grep -rn "issue_drop" tests/ | head
Exit: 0
Stages: 0 0
Output:
    1232:    leak scan refuses (`leak_lines()`, 484 D6, 594) is never reused: its `gate` is named, and is
    1251:        if found["scope"] == "full" and leak_lines(tree, tree / factory.work_rel(tree) / name):
    1663:def leak_lines(root: Path, folder: Path) -> list[str]:
    1664:    """Every line `leak_scan()` refuses, the change folders' first. A landing gate is red while
    1667:    in_folders, pushed = leak_scan(root, folder)
    1668:    return in_folders + pushed
    1671:def leak_scan(root: Path, folder: Path) -> tuple[list[str], list[str]]:
    1672:    """The lines the repo's leak scan refuses at a landing gate in checkout `root`, apart, the
    1677:    outside them (`pushed_leaks()`)."""
    1687:    return in_folders, pushed_leaks(root)
    1690:# `pushed_leaks()`'s hit when git can't list what the landing pushes: refused, never read as clean.
    1694:def pushed_leaks(root: Path) -> list[str]:
    2310:    worktree (R9), and the loop exits 0: nothing failed. A `stale` one is never pushed again here:
    tests/test_retro.py:9205:def test_an_issue_drop_reaches_every_reader(tmp_path: Path, gh) -> None:
    tests/test_archive.py:3643:    `issue_drop()` reads it back, with the reason under its intent's `Dropped`."""
    tests/test_archive.py:3659:    rec = sdlc.issue_drop(issue)
    tests/test_archive.py:3665:    assert (sdlc.issue_drop(old)["dropped_at"], sdlc.issue_drop(old)["proposed"]) == ("unknown", [])
    tests/test_archive.py:3681:    `association` and no login, and `issue_drop()` reads the reason only from a comment by an
    tests/test_archive.py:3698:    assert sdlc.issue_drop(issue)["reason"] == "The drafts it reopens are gone."
    tests/test_archive.py:3700:    assert sdlc.issue_drop(untrusted)["reason"] == ""

### Call 4

Command:
    sed -n 1655,1760p plugins/factory/scripts/train.py; sed -n 3670,3705p tests/test_archive.py; git log --oneline -3 -- tests/test_archive.py
Exit: 0
Output:
        import issue_history as h

        root = _repo(tmp_path)
        name = "001-reopen-drafts"
        body = f"<!-- sdlc:{name} -->\n<!-- sdlc:dropped reached=build proposed=- -->\n| Tier |\n"
        h.seed(tmp_path, [h.issue(
            1, "Reopen drafts", ["sdlc", "tier: 1", "stage: dropped"], [
                _intent_comment(name, "Anyone's reason.", "NONE", "drive-by"),
                _intent_comment(name, "The drafts it reopens are gone.", "MEMBER", "zq-member"),
            ], body, "CLOSED", "not planned", h.at("2026-11-01"), h.at("2026-11-04"))])  # fmt: skip
        (issue,), why = _github(root).dropped_issues()
        assert why is None
        assert [set(c) for c in issue["comments"]] == [{"association", "body"}] * 2
        assert [c["association"] for c in issue["comments"]] == ["NONE", "MEMBER"]
        assert sdlc.issue_drop(issue)["reason"] == "The drafts it reopens are gone."
        untrusted = {**issue, "comments": issue["comments"][:1]}
        assert sdlc.issue_drop(untrusted)["reason"] == ""
    12d6cf93 Retro reads the issue register's history
    912a2297 Triage on the issue register adopts the filed issue, never copies it
    d4dea6ff A major release is the person's decision, never added up from changes

### Call 5

Command:
    grep -n "_post_once\|def there\|sending\|def verdicts\|def plan\b\|def plan(" scripts/register_github.py | head -40
Exit: 0
Stages: 0 0
Output:
    43:  (`sending` before the call, `done` after), so a rerun writes nothing twice: one `done` is
    44:  skipped, even while GitHub's listing lags it, and one left `sending` is sent again unless
    478:def plan(home: Path, edits: dict, at: str | None = None, landing: bool = False) -> dict:
    575:        failed). One left `sending` runs again: a step that could find it landed has looked in
    580:        _record(self.home, key, state="sending")
    769:            _record(home, key, state="sending")
    1068:def _post_once(
    1074:    if held.get("state") == "done" or (held.get("state") == "sending" and there()):
    1077:    _record(home, key, state="sending")
    1090:        return _post_once(home, f"verdict:{number}:{_digest(body)}", number, body,
    1096:def verdicts(home: Path) -> dict[int, dict]:
    1229:        return _post_once(

### Call 6

Command:
    sed -n 30,60p scripts/register_github.py; sed -n 560,600p scripts/register_github.py; sed -n 1060,1130p scripts/register_github.py; sed -n 1215,1245p scripts/register_github.py
Exit: 0
Output:
    def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:
        """Post seed `ident`'s design notes as a comment on its holder, once (R8's record): (its URL
        or None, why not)."""
        home = sdlc.main_root(home)
        try:
            seen = view(fresh(home), adopting(home))
            number = (seen["entries"].get(ident) or {}).get("issue")
            if number is None:
                return None, f"{ident} isn't on GitHub, so its notes have nowhere to go"
            return _post_once(
                home,
                f"notes:{ident}:{_digest(text)}",
                number,
                f"{_mark('notes', ident)}\n{text}",
                lambda: ident in seen["notes"],
            )
        except OSError as e:
            return None, str(e)

### Call 7

Command:
    grep -rn "post_verdict\|_post_once\|post_notes" tests/ | head -20; grep -rn "pushed_leaks\|leak_scan" tests/ | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_modules.py:160:    "holder_of", "notes_of", "ids_used", "sends", "post_notes", "post_verdict", "verdicts",
    tests/test_factory_seed.py:2550:    ROOT / "scripts" / "register_github.py": {"", "post_notes"},
    tests/test_train_lifecycle.py:512:    return factory.train.leak_scan(root, _folder(root))[0]
    tests/test_train_lifecycle.py:577:    "train.leak_scan": (
    tests/test_train.py:5599:    read as clean: `pushed_leaks()` gives `UNLISTED`, which reddens the gate."""
    tests/test_train.py:5602:    assert factory.train.pushed_leaks(root) == []
    tests/test_train.py:5604:    assert factory.train.pushed_leaks(root) == [factory.train.UNLISTED]
    tests/test_factory_gate.py:874:    monkeypatch.setattr(factory.train, "leak_scan", lambda root, folder: (list(leaks), []))
    tests/test_modules.py:273:    "leak_scan",

### Call 8

Command:
    sed -n 5520,5610p tests/test_train.py; grep -rn "verdict_comments\|\.post(\|Triaged: verdict" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_pull_review.py:680:    code, out = host.post(shown["key"])
    tests/test_pull_review.py:738:    host.post(host.render(_finding(where))["verdicts"]["comment"]["key"])
    tests/test_pull_review.py:755:    host.post(host.render(_finding("src/drafts.py:10-21"))["verdicts"]["comment"]["key"])
    tests/test_pull_review.py:843:    host.post(host.render(_finding("src/drafts.py:4", text))["verdicts"]["comment"]["key"])
    tests/test_pull_review.py:880:        host.post(shown["key"])
    tests/test_pull_review.py:938:    code, out = host.post(shown["key"])
    tests/test_pull_review.py:956:    assert host.post("0" * 12)[0] == 1
    tests/test_pull_review.py:958:    code, out = host.post(key)
    tests/test_pull_review.py:962:    assert host.post(key)[0] == 1
    tests/test_pull_review.py:971:    assert host.post(host.render(DRAFT)["verdicts"]["comment"]["key"])[0] == 0
    tests/test_pull_review.py:991:    first = host.post(key)[1]["url"]
    tests/test_pull_review.py:993:    assert host.post(key) == (0, {"url": first, "verdict": "comment", "already": True})
    tests/test_pull_review.py:996:    assert host.post(key)[1]["url"] == first
    tests/test_pull_review.py:1008:    code, out = host.post(key)
    tests/test_pull_review.py:1012:    code, out = host.post(key)
    tests/test_pull_review.py:1015:    code, out = host.post(key)
    tests/test_pull_review.py:1026:    host.post(key)
    tests/test_pull_review.py:1030:    code, out = host.post(key)
    tests/test_pull_review.py:1058:    code, out = host.post(key)
    tests/test_pull_review.py:1069:    assert host.post(key)[0] == 0 and len(host.sent()) == 1

### Call 9

Command:
    grep -rln "verdict" tests/*.py | xargs grep -ln "register_github\|issue_history\|sends" ; grep -rn "\"sending\"\|'sending'\|state=\"sending\"\|REGISTER_SENDS\|_record(" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/factory_helpers.py:182:    `write_evidence_record()` from the calls the reply says it ran (`said_calls()`), as `agent`
    tests/factory_helpers.py:186:    record = factory.evidence.evidence_record(folder, reply)
    tests/factory_helpers.py:193:    factory.evidence.write_evidence_record(root, folder, reply, "s-test", "build", said_calls(text))
    tests/factory_helpers.py:239:def _record(root, capsys, head: str) -> tuple[int, dict]:
    tests/test_adoption.py:868:    assert pr._record(root) == {} and ("unrecorded" in out) == (how == "squash")
    tests/test_factory_agent.py:1694:def test_a_second_answer_adds_to_the_record(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_agent.py:2190:    factory.evidence.write_evidence_record(
    tests/test_factory_agent.py:2380:    calls = factory.evidence.read_evidence_record(record.read_text(encoding="utf-8"))
    tests/test_factory_agent.py:2423:    record = factory.evidence.evidence_record(folder, reply)
    tests/test_factory_agent.py:2427:    factory.evidence.write_evidence_record(root, folder, reply, "s-1", "build", calls)
    tests/test_factory_agent.py:2478:    ev.write_evidence_record(root, folder, target, "s-b", "build", calls)
    tests/test_factory_agent.py:2498:    record = ev.evidence_record(folder, target)
    tests/test_factory_agent.py:2500:    ev.write_evidence_record(root, folder, target, "s-b", "build", [])
    tests/test_factory_agent.py:2501:    ev.write_evidence_record(
    tests/test_factory_agent.py:2687:def test_a_rework_s_skip_lines_write_no_panel_record(tmp_path, capsys, monkeypatch):
    tests/test_factory_edits.py:244:def test_a_persons_write_row_vouches_no_record(tmp_path, capsys):
    tests/test_board.py:1056:def test_a_decision_or_a_stop_overrides_the_record(repo) -> None:
    tests/test_factory_park.py:503:def test_park_clear_removes_an_unvouched_record(tmp_path, capsys, monkeypatch) -> None:
    tests/test_deploy_lifecycle.py:97:        assert sdlc._write_deploy_record(root, change, entry) is None
    tests/test_deploy_lifecycle.py:103:    entry = sdlc.deploy_record(root).get(change)

### Call 10

Command:
    grep -n "verdict\|sending\|^def \|^import\|^from\|587" tests/test_register_github.py | head -120
Exit: 0
Stages: 0 0
Output:
    1459:def _mark(n: int, cid: int, body: str, made: str, edited: str | None = None,
    1465:def _retired(ident: str, text: str, why: str, kind: str = "retired") -> str:
    1469:def _history_issues() -> list[dict]:
    1472:    issues, an entry filed before the window and edited inside it, triage's verdicts, and a
    1473:    stranger's retired mark and verdict."""
    1475:    verdict = sdlc.register_github.verdict_comment
    1499:            _mark(6, 9, verdict("resolved", "#3", ""), day(8)),
    1500:            _mark(6, 10, verdict("wontfix", "-", "No."), day(9)),
    1501:            _mark(6, 11, verdict("wontfix", "-", "No."), day(9), None, "NONE", "stranger")]),
    1507:def test_history_counts_members_alone(tmp_path, gh) -> None:
    1508:    """590 R4: a stranger's retired mark and verdict count for nothing; a member's verdicts are
    1516:    assert seen["verdicts"] == [
    1517:        {"verdict": "resolved", "at": "2026-12-08T10:00:00Z"},
    1518:        {"verdict": "wontfix", "at": "2026-12-09T10:00:00Z"},
    1523:def test_a_moved_nit_is_filed_once(tmp_path, gh) -> None:
    1536:def test_a_retired_idea_s_reason_is_read(tmp_path, gh) -> None:
    1550:def test_an_entry_edited_in_the_window_is_not_filed_in_it(tmp_path, gh) -> None:
    1558:def test_a_bug_close_retired_is_no_retirement(tmp_path, gh) -> None:
    1569:def test_history_raises_when_github_can_t_be_read(tmp_path, gh, monkeypatch) -> None:
    1578:def test_a_proposed_retrospective_names_its_seeds_beside_its_count(tmp_path) -> None:

### Call 11

Command:
    sed -n 416,510p tests/test_register_github.py; sed -n 892,947p tests/test_register_github.py; sed -n 1355,1396p tests/test_register_github.py
Exit: 0
Output:
        )
        capsys.readouterr()
        assert sdlc.cmd_mark_triaged(root) == 0, capsys.readouterr().out
        issues = _issues(gh())
        for n in (10, 12):
            assert not {"triaged", "needs-info"} & _labels(issues[n]), (n, issues[n]["labels"])
            assert not issues[n].get("parent"), n
            told = [c["body"] for c in issues[n]["comments"] if "sdlc:intake:" in c["body"]]
            assert told == [f"{said[n]['marker']}\n{said[n]['comment']}"], told
        assert "triaged" in _labels(issues[11]) and issues[11]["parent"] == 10
        before = len(gh()["calls"])
        assert sdlc.cmd_mark_triaged(root) == 0, capsys.readouterr().out
        again = [c for c in gh()["calls"][before:] if c[:1] == ["issue"] and c[2:3] in (["10"], ["12"])]
        assert again == [], again


    # ---------------------------------------------------------------- R17


    def test_retro_commit_on_issues(tmp_path, gh, capsys, monkeypatch) -> None:

### Call 12

Command:
    grep -rn "FAKE_GH_FAIL_AFTER\|FAKE_GH_LAG" tests/ --include=*.py | grep -v "setenv\|delenv" | head; sed -n 60,160p tests/test_register_github.py; grep -n "def gh\b\|def gh(" -A15 tests/conftest.py
Exit: 0
Output:
    def test_an_unset_backend_is_the_file(tmp_path, backend) -> None:
        root = _repo(tmp_path, backend)
        assert sdlc.register_of(root) is sdlc.register_file
        assert sdlc.register_backend(root) == ("file", None)
    724:def gh(tmp_path: Path, monkeypatch):
    725-    """The fake gh on PATH; returns a reader for its state."""
    726-    bin_dir = tmp_path / "bin"
    727-    bin_dir.mkdir()
    728-    (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8", newline="\n")
    729-    (bin_dir / "gh").chmod(0o755)
    730-    state = tmp_path / "gh.json"
    731-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    732-    monkeypatch.setenv("FAKE_GH_STATE", str(state))
    733-    monkeypatch.delenv("FAKE_GH_FAIL", raising=False)
    734-    monkeypatch.delenv("FAKE_GH_FAIL_FLAG", raising=False)
    735-    monkeypatch.delenv("FAKE_GH_START", raising=False)
    736-    monkeypatch.delenv("FAKE_GH_DEFAULT", raising=False)
    737-    monkeypatch.delenv("FAKE_GH_NOAUTH", raising=False)
    738-    monkeypatch.delenv("FAKE_GH_SLEEP", raising=False)
    739-    monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)

### Call 13

Command:
    sed -n 380,400p tests/conftest.py; sed -n 590,615p tests/conftest.py; grep -n "def verdict_comments\|def post\b\|def post(" -A25 scripts/trackers/github.py | head -70
Exit: 0
Stages: 0 0
Output:
    993-        url = _url(said)
    994-        m = self.ISSUE_COMMENT_RE.search(url)
    995-        return (int(m.group(1)) if m else None), url, None
    996-
    997-    def edit_comment(self, comment: int, body: str) -> str | None:
    998-        """Replace comment `comment`'s text: None, or why not."""
    999-        made = self._gh(
    1000-            "api", "--method", "PATCH", f"repos/{{owner}}/{{repo}}/issues/comments/{comment}",
    1001-            "--input", "-", stdin=json.dumps({"body": body}),
    1002-        )  # fmt: skip
    1003-        if made.returncode != 0:
    1004-            return f"gh api failed editing comment {comment}: {made.stderr.strip()}"
    1005-        return None
    1006-
    1007-    def edit_holder(
    1008-        self,
    1009-        number: int,
    1010-        add: set[str] = frozenset(),
    1011-        remove: set[str] = frozenset(),
    1012-        body: str | None = None,

### Call 14

Command:
    grep -n "leak_lines\|leak_scan\|pushed_leaks" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6619:    """A landing gate's output for the lines the leak scan refuses (`train.leak_scan()`, 484 D6,
    plugins/factory/scripts/factory.py:7580:        in_folders, pushed = ([], []) if build else train.leak_scan(root, folder)
    plugins/factory/scripts/train.py:1232:    leak scan refuses (`leak_lines()`, 484 D6, 594) is never reused: its `gate` is named, and is
    plugins/factory/scripts/train.py:1251:        if found["scope"] == "full" and leak_lines(tree, tree / factory.work_rel(tree) / name):
    plugins/factory/scripts/train.py:1663:def leak_lines(root: Path, folder: Path) -> list[str]:
    plugins/factory/scripts/train.py:1664:    """Every line `leak_scan()` refuses, the change folders' first. A landing gate is red while
    plugins/factory/scripts/train.py:1667:    in_folders, pushed = leak_scan(root, folder)
    plugins/factory/scripts/train.py:1671:def leak_scan(root: Path, folder: Path) -> tuple[list[str], list[str]]:
    plugins/factory/scripts/train.py:1677:    outside them (`pushed_leaks()`)."""
    plugins/factory/scripts/train.py:1687:    return in_folders, pushed_leaks(root)
    plugins/factory/scripts/train.py:1690:# `pushed_leaks()`'s hit when git can't list what the landing pushes: refused, never read as clean.
    plugins/factory/scripts/train.py:1694:def pushed_leaks(root: Path) -> list[str]:

### Call 15

Command:
    sed -n 7530,7600p plugins/factory/scripts/factory.py; sed -n 1225,1260p plugins/factory/scripts/train.py
Exit: 0
Output:
        for _ in range(len(train_live(state)) + 1):
            step = _named_gate(main, cfg, state, trees)
            if step is None or step["next"] != "gate":
                return step
            name = step["change"]
            found = reusable_gate(state, name)
            if found is None:
                return bisecting(step)
            tree = trees[name]
            if found["scope"] == "full" and leak_lines(tree, tree / factory.work_rel(tree) / name):
                return step
            if found["scope"] != "full":
                if rest := land_rest_for(trees[name], state["base"], found):
                    step["rest"] = rest[0]
                    return step
                return bisecting(step)
            if why := _reuse_gate(trees[name], name, state["changes"][name]["stacked"], found):
                return {"next": "stop", "reason": why}
        return step

### Call 16

Command:
    grep -n "\"stacked\"\] = \|\[\"stacked\"\]=\|def _stack\b\|def stack\|stacked\": " plugins/factory/scripts/train.py | head; grep -n "^def _ready" -A30 tests/test_train.py | head -50
Exit: 0
Stages: 0 0
Output:
    835-    factory run leaves one. Returns its worktree. With `reported` false the round is built but
    836-    holds no report, snapshot or review yet, as when the builder's `check` runs (587)."""
    837-    assert sdlc.cmd_new(root, slug, tier, None, worktree=True) == 0
    838-    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    839-    folder = tree / ".sdlc" / "work" / tree.name
    840-    intent = intents.write(folder / "intent.md")
    841-    text = intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test")
    842-    intent.write_text(text.replace("stage: design", "stage: test"), encoding="utf-8", newline="\n")
    843-    if tier == 2:
    844-        (folder / "spec.md").write_text(
    845-            f"# {tree.name} — spec\n\n## Requirements\n\n1. R1. It does what {slug} says.\n",
    846-            encoding="utf-8",
    847-            newline="\n",
    848-        )
    849-        (folder / "plan.md").write_text(
    850-            "# plan\n\n## Files to change\n\n- README.md\n", "utf-8", newline="\n"
    851-        )
    852-    (folder / "decision.md").write_text(
    853-        "DECISION: READY\n\nIt does what it says.\n\n- IMPACT: minor — a test change\n",
    854-        encoding="utf-8",

### Call 17

Command:
    sed -n 300,340p plugins/factory/scripts/train.py; grep -n "def _named_gate" -A30 plugins/factory/scripts/train.py | head -50
Exit: 0
Stages: 0 0
Output:
    1274-    if factory._base_check(main, base) is None:
    1275-        return None
    1276-    live = train_live(state)
    1277-    m = len(live)
    1278-    # A train of one is gated too, even one that never moved (217): its build's gate ran on the
    1279-    # uncommitted tree, perhaps on an older base, never on the commit that lands.
    1280-    if forged := _read_gates(main, state, trees):
    1281-        return {"next": "stop", "reason": _forged_reason(forged)}
    1282-    tip_red = _tip_red(state)
    1283-    bound = _red_said(tip_red) if tip_red else None
    1284-    verdicts: dict[int, dict] = {}
    1285-    for i, name in enumerate(live):
    1286-        stacked = state["changes"][name].get("stacked")
    1287-        for g in state["gates"]:
    1288-            if g["change"] != name or g["commit"] != stacked:
    1289-                continue
    1290-            if g.get("scope") == "bisect" and (i + 1 == m or g.get("bisects") != bound):
    1291-                continue  # a bisect's verdict below this tip's red alone (564 R7)
    1292-            verdicts[i + 1] = g  # newest last
    1293-    # An empty round on a red (581 R10): its prefix gated once more, on the same commit, before

### Call 18

Command:
    grep -n "^def _git_call\|^def _git_z\|^def _git(" -A22 plugins/factory/scripts/factory.py | head -80
Exit: 0
Stages: 0 0
Output:
    853-    is absent or the command fails."""
    854-    code, out = _git_call(root, args, "z")
    855-    return [f for f in out.split("\0") if f] if code == 0 else None
    856-
    857-
    858-def _utf8_streams() -> None:
    859-    """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
    860-    `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
    861-    for stream in (sys.stdout, sys.stderr):
    862-        with suppress(AttributeError, ValueError, OSError):
    863-            stream.reconfigure(encoding="utf-8")
    864-
    865-
    866-def _sh(command: str) -> list[str]:
    867-    """The argv that runs the host's gate, and `[ui]`'s server and screenshots, through `sh -c`
    868-    on every platform, as `sdlc.py` runs a host's commands: `/bin/sh`, and on Windows the `sh` on
    869-    PATH, Git for Windows', never `cmd.exe`. Raises OSError when Windows has none. Copied from
    870-    `sdlc.py`, pinned by a test."""
    871-    if os.name != "nt":
    872-        return ["/bin/sh", "-c", command]

### Call 19

Command:
    sed -n 836,843p plugins/factory/scripts/factory.py; grep -n "^def _git_class" -A25 plugins/factory/scripts/factory.py | grep -n "cat-file\|KEEP\|keep" 
Exit: 0
Stages: 0 0
Output:
            answer = (done.returncode, done.stdout)
        except FileNotFoundError:
            answer = (-1, "")
        if cls == "keep" and memo is not None:
            memo[key] = answer
        return answer


    2:727-    """How the memo treats a git command's `args` (310): `keep`, a read of refs and objects
    16:741-    if verb in ("show", "rev-parse", "cat-file") and any(a.startswith(":") for a in rest):
    19:744-        return "keep"
    26:751-        return "keep" if two and "--cached" not in named else "pass"

### Call 20

Command:
    grep -n "^def _repo\|^def _commit\|^def _git\b\|^def _git(" -A22 tests/test_train.py | head -80; sed -n 1,60p tests/test_train.py | grep -n "import\|needs_uv\|factory ="
Exit: 0
Stages: 0 0
Output:
    18:import os
    19:import re
    20:import shlex
    21:import shutil
    22:import signal
    23:import subprocess
    24:import sys
    25:import threading
    26:import time
    27:from datetime import UTC, datetime
    28:from pathlib import Path
    30:import in_process
    31:import intents
    32:import pytest
    33:from factory_helpers import _recorded, git_calls, said_calls
    34:from train_driver import asked, drive_train, fake_claude, verdict, verified
    35:from uv_run import uv_script
    41:    spec = importlib.util.spec_from_file_location(name, path)
    42:    mod = importlib.util.module_from_spec(spec)
    48:factory = _load("factory_train", ROOT / "plugins" / "factory" / "scripts" / "factory.py")

### Call 21

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_the_leak_scan_reads_what_the_landing_pushes" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            (root / "docs" / "guide.md").write_text(dirty, encoding="utf-8", newline="\n")
            want = ["docs/guide.md:2"] if case == "dirty" else ["docs/guide.md:3"]
    >       assert factory.train.pushed_leaks(root) == want
    E       AssertionError: assert ['.sdlc/terms...s/guide.md:3'] == ['docs/guide.md:3']
    E
    E         At index 0 diff: '.sdlc/terms.local:1' != 'docs/guide.md:3'
    E         Left contains one more item: 'docs/guide.md:3'
    E         Use -v to get more diff

    tests/test_train.py:5630: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_leak_scan_reads_what_the_landing_pushes[symlink]
    FAILED tests/test_train.py::test_the_leak_scan_reads_what_the_landing_pushes[dirty]
    FAILED tests/test_train.py::test_the_leak_scan_reads_what_the_landing_pushes[uncommitted]
    3 failed, 402 deselected in 1.90s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_the_leak_scan_reads_what_the_landing_pushes" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-1233/test_the_leak_scan_reads_what_0/host/docs/link.md'
    E       AssertionError: assert [] == ['docs/guide.md:2']
    E
    E         Right contains one more item: 'docs/guide.md:2'
    E         Use -v to get more diff
    2 failed, 1 passed, 402 deselected in 1.40s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_train.py -k "test_the_leak_scan_reads_what_the_landing_pushes" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: assert [] == ['docs/link.md:1']
    E
    E             Right contains one more item: 'docs/link.md:1'
    E             Use -v to get more diff
    E       AssertionError: assert [] == ['docs/guide.md:2']
    E
    E         Right contains one more item: 'docs/guide.md:2'
    E         Use -v to get more diff
    2 failed, 1 passed, 402 deselected in 1.03s

### Call 24

Command:
    uv run --group dev pytest -q tests/test_train.py -k "leak_scan_reads_what or pushed_file_list_git or term_in_a_pushed_file" 2>&1 | tail -3; uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ......                                                                   [100%]
    6 passed, 399 deselected in 4.71s
    ........................................................................ [ 70%]
    ............................................................             [100%]
    204 passed in 32.47s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_train.py -k "leak_scan_reads_what" 2>&1 | grep -E "^E   +Assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E           AssertionError: assert [] == ['docs/link.md:1']
    E       AssertionError: assert [] == ['docs/guide.md:2']
    2 failed, 1 passed, 402 deselected in 0.56s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_train.py -k "leak_scan_reads_what" 2>&1 | grep -E "^E   +Assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert [] == ['docs/guide.md:3']
    1 failed, 2 passed, 402 deselected in 0.50s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_train.py -k "leak_scan_reads_what" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    3 passed, 402 deselected in 0.94s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "stopped_verdict_posts_once" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 70 deselected in 0.34s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "stopped_verdict_posts_once" 2>&1 | grep -E "^E   +Assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['<!-- sdlc:verdict -->
    1 failed, 70 deselected in 0.34s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "test_a_drop_s_reason_is_read_from_a_member_s_comment_alone" 2>&1 | grep -E "^E   +Assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 failed, 204 deselected in 1.40s

### Call 31

Command:
    git diff --stat; uv run --group dev pytest -q tests/test_archive.py tests/test_register_github.py -k "test_a_drop_s_reason_is_read_from_a_member_s_comment_alone or stopped_verdict_posts_once" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
     plugins/factory/scripts/train.py | 47 ++++++++++++++++++++++++++++------------
     tests/test_register_github.py    | 21 ++++++++++++++++++
     tests/test_train.py              | 27 +++++++++++++++++++++++
     3 files changed, 81 insertions(+), 14 deletions(-)
    2 passed, 274 deselected in 1.00s

### Call 32

Command:
    git grep -n -i "pushed_leaks\|files the landing pushes\|file the landing pushes\|pushed file" -- README.md docs plugins/factory/README.md plugins/factory/skills .sdlc/*.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 33

Command:
    git grep -n -i "terms.local" -- README.md docs plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:422:in the main checkout, gitignored as `.sdlc/terms.local` is: one absolute path a line (`~`
    docs/REFERENCE.md:822:its bare number and a term in the main checkout's `.sdlc/terms.local`, and every tracked file
    plugins/factory/README.md:484:  number, a term in the main checkout's `.sdlc/terms.local`), and every tracked file the landing

### Call 34

Command:
    sed -n 818,828p docs/REFERENCE.md; sed -n 480,490p plugins/factory/README.md
Exit: 0
Output:
    `round_check` and `land_rest`, passed on its tree as it lands. Every factory landing gate, a
    reused one included, first scans the change folders it covers for a home path, a change cited by
    its bare number and a term in the main checkout's `.sdlc/terms.local`, and every tracked file
    the landing adds or changes outside them for a term, so a gate run where the terms aren't (a
    remote one) can't push one, and is red on a hit, with nothing run (`Exit: leak`).
    `commands.bisect_check`, when you set it beside `check`, narrows a factory landing train's
    bisect: when the tip's `check` is red, each prefix below it that the reuse rules don't settle runs
    it in `check`'s place, told the absolute path of the tip's red gate record
    in `SDLC_RED_GATE` and the red attempt's number in `SDLC_RED_ATTEMPT`, its attempt marked
      `REUSED GATE:` line. Its commit's `Sdlc-Landed:` line says how it was gated,
      `gate=full|reused|rest|train|none`, for the retrospective's `gated` figures. Every landing
      gate, a reused or `land_rest` one too, first scans the folder of each change it covers, in its
      own worktree, for what the repo's leak scan refuses (a home path, a change cited by its bare
      number, a term in the main checkout's `.sdlc/terms.local`), and every tracked file the landing
      adds or changes outside the folders for a term, since a remote gate runs where the terms
      aren't: a hit is a red gate with nothing run (`Exit: leak`), naming each file and line, never
      the text. `factory.py defuse NNN` rewrites a folder's lines; a term in the change's code or
      docs is its builder's to take out. A red gate, or one that
      changes the tree, starts no reviewer: the builder fixes it, at most twice a round, and a third
      red gate stops the change for you. Light runs are gated like full ones. The gate's command

### Call 35

Command:
    cat templates/plan.md; ls templates | grep -i note
Exit: 0
Stages: 0 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    notes.md

### Call 36

Command:
    cat templates/notes.md
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 37

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 610 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    env:
      REF: d222f1c3aeee8b74478722843334c369734eb989
      SHARD: 1
      CHANGED: plugins/factory/scripts/train.py
    tests/test_train.py
      CHANGED_SET: true
      UV_CACHE_DIR: /home/<name>/work/_temp/setup-uv-cache
    ##[endgroup]
    plugins/factory/scripts/train.py:1739:5: SIM105 Use `contextlib.suppress(OSError, UnicodeDecodeError)` instead of `try`-`except`-`pass`
    Found 1 error.
    1 unsafe fix available with `--fix --unsafe-fixes`.
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    plugins/factory/scripts/train.py:1739:5: SIM105 Use `contextlib.suppress(OSError, UnicodeDecodeError)` instead of `try`-`except`-`pass`
    Remote gate red (red at gate (1): ruff check): run 51951492638

### Call 38

Command:
    grep -n "^import\|^from" plugins/factory/scripts/train.py
Exit: 0
Output:
    52:from __future__ import annotations
    54:import hashlib
    55:import json
    56:import os
    57:import re
    58:import shlex
    59:import subprocess
    60:import sys
    61:import tempfile
    62:import time
    63:from collections.abc import Iterator
    64:from contextlib import ExitStack, contextmanager
    65:from datetime import datetime
    66:from pathlib import Path

### Call 39

Command:
    uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py tests/test_register_github.py && uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/test_train.py tests/test_register_github.py && uv run --group dev pytest -q tests/test_train.py -k "leak_scan_reads_what or pushed_file_list_git or term_in_a_pushed_file" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    3 files already formatted
    6 passed, 399 deselected in 5.54s

### Call 40

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 610 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 41

Command:
    git status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/train.py
     M tests/test_register_github.py
     M tests/test_train.py
    ?? .sdlc/work/610-trust-what-is-committed-and-trusted/

