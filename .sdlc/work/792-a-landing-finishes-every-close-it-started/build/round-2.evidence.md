# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a2f67ced-e1f9-4016-98fc-4fa29c85ecd9
Task: rework

### Call 1

Command:
    sed -n 1380,1400p tests/test_train.py; grep -n "def test_a_train_holding_an_unmade_fix_stops_and_carries_it\|def test_a_landed_change_with_its_worktree_standing_is_finished_first\|def test_a_finish_asked_for_another_deploy_stops_before_close\|def test_stop_leaves_a_landed_unfinished_change_and_names_it\|^def _landed_unfinished" tests/test_train.py
Exit: 0
Output:
        assert "stray.txt" not in _git(root, "ls-tree", "-r", "--name-only", "main").splitlines()


    # ------------------------------------------------- a fix a train stored before 456 (R21)


    @needs_uv
    def _landed_unfinished(root: Path, tree: Path, capsys, monkeypatch) -> None:
        """The train's next close lands `tree`'s change on the base, then stops at `remove worktree`:
        recorded `landed`, its worktree still standing."""
        reading = drive_train(factory, root, capsys, until=lambda o: o.get("next") == "close")[-1]
        assert reading["change"] == tree.name, reading
        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, "_step_remove_worktree", lambda c: "the worktree was busy")
            code, out = _run(capsys, factory.landing.cmd_land_close, tree, tree.name[:3])
    1393:def _landed_unfinished(root: Path, tree: Path, capsys, monkeypatch) -> None:
    1406:def test_a_landed_change_with_its_worktree_standing_is_finished_first(
    1429:def test_a_finish_asked_for_another_deploy_stops_before_close(
    1460:def test_stop_leaves_a_landed_unfinished_change_and_names_it(tmp_path, capsys, monkeypatch) -> None:
    1476:def test_a_train_holding_an_unmade_fix_stops_and_carries_it(tmp_path, capsys, how) -> None:

### Call 2

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    head456 = "# ------------------------------------------------- a fix a train stored before 456 (R21)\n\n\n@needs_uv\n"
    start = s.index(head456)
    block_start = start + len(head456)
    end = s.index('@pytest.mark.parametrize("how", ["stop", "eject"])\ndef test_a_train_holding_an_unmade_fix')
    block = s[block_start:end]  # helper + 3 tests, ending in blank lines
    block = block.replace('@pytest.mark.parametrize("n", [1, 3])\ndef test_a_landed', '@needs_uv\n@pytest.mark.parametrize("n", [1, 3])\ndef test_a_landed')
    block = block.replace('\ndef test_a_finish_asked', '\n@needs_uv\ndef test_a_finish_asked')
    block = block.replace('\ndef test_stop_leaves_a_landed', '\n@needs_uv\ndef test_stop_leaves_a_landed')
    assert block.count("@needs_uv") == 3
    head792 = "# ------------------------------------------------- a close a train stopped past its commit (792)\n\n\n"
    s = s[:start] + head792 + block + head456 + s[end:]
    open(p,'w',newline="\n").write(s)
    EOF
    grep -n "needs_uv\|^# ---.*\(456\|792\)\|^def _landed_unfinished\|^def test_a_train_holding" tests/test_train.py | sed -n '/792/,$p' | head -12; uv run --group dev ruff check tests/test_train.py && uv run --group dev ruff format --check tests/test_train.py
Exit: 0
Output:
    1389:# ------------------------------------------------- a close a train stopped past its commit (792)
    1392:def _landed_unfinished(root: Path, tree: Path, capsys, monkeypatch) -> None:
    1404:@needs_uv
    1429:@needs_uv
    1461:@needs_uv
    1477:# ------------------------------------------------- a fix a train stored before 456 (R21)
    1480:@needs_uv
    1482:def test_a_train_holding_an_unmade_fix_stops_and_carries_it(tmp_path, capsys, how) -> None:
    All checks passed!
    1 file already formatted
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 3

Command:
    grep -n "def _wanted\|def _managed\|def _labels_held" -A16 scripts/trackers/github.py | head -70
Exit: 0
Stages: 0 0
Output:
    1541-        return {f"{g}: {v}" for g, values in change["vocabulary"].items() for v in values}
    1542-
    1543-    @classmethod
    1544:    def _labels_held(cls, issue: dict, change: dict) -> bool:
    1545-        """Whether the labels sync manages on `issue` are exactly the ones the change should
    1546-        carry."""
    1547-        have = {lb.get("name") for lb in issue.get("labels") or []}
    1548-        return (have & cls._managed(change)) == cls._wanted(change) - {ARCHIVE_LABEL}
    1549-
    1550-    def _reconcile(self, url: str, change: dict) -> tuple[list[str], list[str], str | None]:
    1551-        """Labels and blocked-by links brought in line with the change: (done, skipped, error).
    1552-        Only managed labels and links to other changes' issues are ever removed."""
    1553-        # The project doc's fields are read only when it turns them on.
    1554-        extra = ",milestone,projectItems,assignees" if change.get("fields") else ""
    1555-        seen = self._view(url, "labels,blockedBy,subIssues" + extra)
    1556-        if seen is None:
    1557-            return [], [], f"gh issue view failed on {url}"
    1558-        have = {lb.get("name") for lb in seen.get("labels") or []}
    1559-        wanted = self._wanted(change)
    1560-        add = wanted - have

### Call 4

Command:
    grep -n "def test_an_issue_github_closed_before_close_gets_the_landed_text_and_labels" -B4 -A40 tests/test_archive.py
Exit: 0
Output:
    1087-        landed = ("sdlc", "tier: 1", "stage: shipped", "impact: none")
    1088-        issue["labels"] = [{"name": n} for n in landed]
    1089-    _put(state)
    1090-    calls = len(gh()["calls"])
    1091-    code, out = _close(root, capsys, "001")
    1092-    assert code == 0 and not _on_main(root, name), out
    1093-    later = [c[:2] for c in gh()["calls"][calls:]]
    1094-    assert ["issue", "close"] not in later and ["issue", "comment"] not in later, later
    1095-    [issue] = gh()["issues"]
    1096-    names = {lb["name"] for lb in issue["labels"]}
    1097-    assert "stage: shipped" in names and "stage: plan" not in names, names
    1098-    assert "tier: 1" in names and "impact: none" in names, names
    1099-    assert issue["body"] != opened and "<b>intent.md</b>" in issue["body"]
    1100-    assert issue["state"] == "CLOSED"
    1101-
    1102-
    1103-def test_sync_leaves_a_landed_issue_alone(tmp_path, gh, capsys) -> None:
    1104-    root = _repo(tmp_path)
    1105-    name = _shipped(root)
    1106-    _hooked(root, capsys, name)

### Call 5

Command:
    grep -n "\.archive(" tests/*.py | head; grep -n "def test_an_issue_already_closed_reads_as_archived" -A30 tests/*.py | head -45
Exit: 0
Stages: 0 0
Output:
    tests/test_archive.py-1055-    calls = len(gh()["calls"])
    tests/test_archive.py-1056-    hook.unlink()
    tests/test_archive.py-1057-    code, out = _close(root, capsys, "001")
    tests/test_archive.py-1058-    assert code == 0 and not _on_main(root, name), out
    tests/test_archive.py-1059-    later = [c[:2] for c in gh()["calls"][calls:]]
    tests/test_archive.py-1060-    assert ["issue", "edit"] not in later and ["issue", "close"] not in later
    tests/test_archive.py-1061-    assert "closes" not in out["archive"]
    tests/test_archive.py-1062-    assert "Closes" not in _git(root, "log", "-1", "--format=%B", "main")
    tests/test_archive.py-1063-
    tests/test_archive.py-1064-
    tests/test_archive.py-1065-@pytest.mark.parametrize("stale", ["text and labels", "text"])
    tests/test_archive.py-1066-def test_an_issue_github_closed_before_close_gets_the_landed_text_and_labels(
    tests/test_archive.py-1067-    tmp_path, gh, capsys, stale
    tests/test_archive.py-1068-) -> None:
    tests/test_archive.py-1069-    """Bug 2026-12-31-54 (792 R9): GitHub closed the issue as the `Close` commit reached it, so it
    tests/test_archive.py-1070-    still holds the text and `stage: plan` it was opened with, or, where a sync set the labels
    tests/test_archive.py-1071-    since, the text alone. Close writes the landed body and labels over it, and closes or
    tests/test_archive.py-1072-    comments nothing."""
    tests/test_archive.py-1073-    root = _repo(tmp_path)
    tests/test_archive.py-1074-    folder = _open(root)

### Call 6

Command:
    grep -n '"vocabulary"' scripts/*.py scripts/trackers/*.py | head; sed -n 3780,3815p tests/test_archive.py
Exit: 0
Output:
        intents.write(folder / "intent.md")
        mark = sdlc.register_github.FILED_MARK
        kept = f"{mark}\n{trg.FILED_BODY}"
        for _ in range(2):
            capsys.readouterr()
            assert sdlc.cmd_sync(root, "010") == 0, capsys.readouterr()
            body = _issue(gh, 10)["body"]
            assert mark + body.partition(mark)[2] == kept, body
            assert body.startswith("<!-- sdlc:010-keep-pins -->"), body
        change = sdlc._tracker_change(root, folder)
        assert change["keep_from"] == mark
        tracker = sdlc.tracker(root, sdlc.load_config(root)[0])
        url, why = tracker.archive(change)
        assert why is None and url.endswith("/issues/10"), why
        body = _issue(gh, 10)["body"]
        assert mark + body.partition(mark)[2] == kept, body
        assert body.startswith(change["body"].rstrip("\n") + "\n\n" + mark), body


    # ---------------------------------------------------------------- the register's history (590)

### Call 7

Command:
    sed -n 10290,10315p scripts/sdlc.py; grep -n "def _shipped\b\|def _shipped(" -A20 tests/test_archive.py | head -30
Exit: 0
Stages: 0 0
Output:
    104-    root: Path, slug: str = "thing", extra: dict[str, str] | None = None, origin: str = ""
    105-) -> str:
    106-    """A change opened, written, shipped and committed in its worktree, as close finds it; its
    107-    name. Its folder on main, once landed, is `root / ".sdlc" / "work" / name`. `origin` is its
    108-    intent's `origin:` line."""
    109-    folder = _open(root, slug)
    110-    intent = folder / "intent.md"
    111-    intent.write_text(intent.read_text().replace("impact:\n", "impact: none\n", 1))
    112-    if origin:
    113-        _with_origin(root, slug, origin)
    114-    for name, text in (extra or {}).items():
    115-        (folder / name).write_text(text, encoding="utf-8")
    116-    assert _ship_all(root, folder.name.split("-")[0]) == 0
    117-    tree = sdlc.checkout_of(folder)
    118-    _git(tree, "add", "-A")
    119-    _git(tree, "commit", "-q", "-m", f"ship {folder.name}")
    120-    return folder.name
    121-
    122-
    123-def _close(root: Path, capsys, ident: str, check: bool = False) -> tuple[int, dict]:

### Call 8

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_an_archived_issue_with_an_impact_outside_the_vocabulary_is_left_alone 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'number': 1, 'title': 'The thing', 'url': 'https://github.com/o/r/issues/1', 'state': 'OPEN', ...}
    E       assert 'OPEN' == 'CLOSED'
    E
    E         - CLOSED
    E         + OPEN
    1 failed in 0.46s

### Call 9

Command:
    grep -n "    def archive" -A45 scripts/trackers/github.py | head -60
Exit: 0
Stages: 0 0
Output:
    1873-        if shut:
    1874-            self.closed_because = None  # closed already: close closes nothing now
    1875-        # An issue is archived by an earlier run only when it holds what close writes: GitHub
    1876-        # closes a shipped change's issue as the push reaches it, before close has written it
    1877-        # (792 R9), and a dropped change's can be closed by hand or a sync before its reason was
    1878-        # written. On an issue someone filed, only the text above their part is compared (585 R8).
    1879-        have = issue.get("body") or ""
    1880-        kept = self._kept(issue, change)
    1881-        above = have if kept is None else have[: len(have) - len(kept)]
    1882-        told = above.split() == body.split()
    1883-        labelled = reason == "not planned" or self._labels_held(issue, change)
    1884-        if self._holds(issue, marker, comments) and (shut or land) and told and labelled:
    1885-            # Archived by an earlier run that stopped before deleting.
    1886-            self._settle(change, None if shut else self._closing(url), land)
    1887-            return url, None
    1888-        # Closed but not archived: sync closes a dropped change's issue without the comments.
    1889-        # Landed but no push will close it: close it now.
    1890-        body = self._body(issue, change)
    1891-        edited = self._gh("issue", "edit", url, "--body-file", "-", stdin=body)
    1892-        if edited.returncode != 0:

### Call 10

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_an_archived_issue_with_an_impact_outside_the_vocabulary_is_left_alone 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [['issue', 'view'], ['repo', 'view'], ['issue', 'edit'], ['issue', 'view'], ['label', 'create'], ['issue', 'edit'], ...]
    E       assert ['issue', 'edit'] not in [['issue', 'view'], ['repo', 'view'], ['issue', 'edit'], ['issue', 'view'], ['label', 'create'], ['issue', 'edit'], ...]
    1 failed in 0.48s

### Call 11

Command:
    uv run --group dev pytest -q -n 1 tests/test_archive.py -k "impact_outside_the_vocabulary or github_closed_before_close or already_closed_reads_as_archived" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed in 2.01s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "github_closed_before_close" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -6
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 247 deselected in 1.80s

### Call 13

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert old in s, (p, old); open(p,'w',newline="\n").write(s.replace(old,new,1))
    p='tests/test_archive.py'
    rep(p, '''@pytest.mark.parametrize("stale", ["text and labels", "text"])
    def test_an_issue_github_closed_before_close_gets_the_landed_text_and_labels(''',
    '''@pytest.mark.parametrize("stale", ["text and labels", "text", "labels"])
    def test_an_issue_github_closed_before_close_gets_the_landed_text_and_labels(''')
    rep(p, '''    still holds the text and `stage: plan` it was opened with, or, where a sync set the labels
        since, the text alone. Close writes the landed body and labels over it, and closes or
        comments nothing."""''', '''    still holds the text and `stage: plan` it was opened with, or, where a sync set the labels
        since, the text alone, or the landed text with the labels it was opened with. Close writes the
        landed body and labels over it, and closes or comments nothing."""''')
    rep(p, '''    if stale == "text":
            landed = ("sdlc", "tier: 1", "stage: shipped", "impact: none")
            issue["labels"] = [{"name": n} for n in landed]
        _put(state)''', '''    if stale == "text":
            landed = ("sdlc", "tier: 1", "stage: shipped", "impact: none")
            issue["labels"] = [{"name": n} for n in landed]
        if stale == "labels":
            opened = issue["body"] = sdlc._tracker_change(root, folder)["body"]
        _put(state)''')
    rep(p, '''    assert issue["body"] != opened and "<b>intent.md</b>" in issue["body"]
        assert issue["state"] == "CLOSED"''', '''    assert (issue["body"] == opened) == (stale == "labels"), issue["body"]
        assert "<b>intent.md</b>" in issue["body"] and issue["state"] == "CLOSED"''')
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k "github_closed_before_close" 2>&1 | grep -E "^E  .*ssert|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'sdlc', 'stage: plan', 'tier: 1'}
    E       assert ('stage: shipped' in {'sdlc', 'stage: plan', 'tier: 1'})
    1 failed, 2 passed, 247 deselected in 3.25s

### Call 14

Command:
    uv run --group dev ruff check tests/test_archive.py tests/test_train.py scripts/trackers/github.py && uv run --group dev ruff format --check tests/test_archive.py tests/test_train.py scripts/trackers/github.py && uv run --group dev pytest -q -n 1 tests/test_archive.py tests/test_register_github.py tests/test_direct_landing.py "tests/test_train.py::test_a_landed_change_with_its_worktree_standing_is_finished_first" tests/test_train.py::test_a_finish_asked_for_another_deploy_stops_before_close tests/test_train.py::test_stop_leaves_a_landed_unfinished_change_and_names_it tests/test_train.py::test_a_train_holding_an_unmade_fix_stops_and_carries_it 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    3 files already formatted
    .............................                                            [100%]
    461 passed in 283.79s (0:04:43)

### Call 15

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 792 2>&1 | grep -v "remote-gate-time" | grep -E "FAILED|passed|failed|Validation|red|green|warns" | tail -15
Exit: 0
Stages: 1 0 0 0
Output:
    8 passed, 785 deselected in 1.50s
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    1 failed, 3501 passed, 28 skipped in 253.84s (0:04:13)
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    Remote gate red (red at gate (3): pytest): run 52910598354
    792-a-landing-finishes-every-close-it-started: the remote gate warns: the gate mirror's Actions budget runs out in about 0.6 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there

### Call 16

Command:
    uv run --group dev ruff check tests/test_archive.py && uv run --group dev ruff format --check tests/test_archive.py && uv run --group dev pytest -q tests/test_suite_shape.py tests/test_archive.py::test_an_archived_issue_with_an_impact_outside_the_vocabulary_is_left_alone 2>&1 | tail -2
Exit: 1
Stages: 1
Output:
    E501 Line too long (101 > 100)
        --> tests/test_archive.py:1105:101
         |
    1105 | def test_an_archived_issue_with_an_impact_outside_the_vocabulary_is_left_alone(tmp_path, gh) -> None:
         |                                                                                                     ^
    1106 |     """792 R9: the labels compared are those sync manages alone, so an `impact:` label no
    1107 |     vocabulary holds, which the archive adds and never counts, doesn't send each rerun down the
         |

    Found 1 error.

### Call 17

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q tests/test_suite_shape.py tests/test_archive.py::test_an_archived_issue_with_an_impact_outside_the_vocabulary_is_left_alone 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    572 files already formatted
    .......                                                                  [100%]
    7 passed in 2.00s

### Call 18

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 792 2>&1 | grep -v "remote-gate-time" | grep -E "FAILED|passed|failed|Validation|Remote gate|warns" | tail -10
Exit: 0
Stages: 0 0 0 0
Output:
    8 passed, 785 deselected in 1.50s
    Remote gate run 52911749770 dispatched
    Remote gate passed: run 52911749770
    ✔ Validation passed
    ✔ Validation passed
    792-a-landing-finishes-every-close-it-started: the remote gate warns: the gate mirror's Actions budget runs out in about 0.6 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there

## Run 2

Session: a2f67ced-e1f9-4016-98fc-4fa29c85ecd9
Task: direct

### Call 1

Command:
    sed -n 1,45p .sdlc/work/792-*/spec.md; echo ----; cat .sdlc/work/792-*/decisions.md
Exit: 0
Output:
       - that it has landed on the base branch;
       - what is left: close's `skipped` steps;
       - close's own refusal.

       Its `way_on` says that rerunning `/sdlc-factory:land` finishes it, or `/sdlc:close <NNN>` does. The finish writes nothing in the change's worktree (close refuses a worktree that isn't clean), and puts back or ejects nothing. A test fails
    5. **R5.** Run the landing that stopped, then a finish that fails again, then one that succeeds. Across the three runs, each register entry is created once, each issue comment is posted once, and the change's issue is closed at most once. A
    6. **R6.** `train --stop` leaves a member at `landed` whose worktree stands just as it is. It is never put back, and is named in the output's `left_unfinished` with `/sdlc:close <NNN>`. A test in `tests/test_train.py` fails if `--stop` touc
    7. **R7.** The train's state gains no key. A state written before this change (a member at `landed` with 780's `fixes_unknown`, a `direct` mark, a `proposed` record) reads and resumes as before. The existing tests in `tests/test_land_pr.py`

    **`status` names the unfinished close**

    ----
    # Decisions

    - [ ] D1 (builder round 1, default): Add a `ready` list to `status --json` (`{change, kind, unfinished}`) to carry R8's `unfinished: true`, since `--json` had no ready records before? Going ahead with the new key unless told otherwise.
      - OPTION: add the `ready` key — R8's JSON part holds as worded; one more key in the status JSON
      - OPTION: drop R8's JSON part and keep the text lines — no new key; a JSON reader can't see an unfinished close
      - WHY: the spec asks for `unfinished: true` on a `--json` ready record, and none existed to carry it
      - REASON: spec
    - [x] R1 (person, direction): Before a landing finishes a change the train recorded as landed, check that the base branch still holds that change's `Close` commit, as `status` does. If it doesn't, refuse and say so, in both `_unfinished()`

## Run 3

Session: a2f67ced-e1f9-4016-98fc-4fa29c85ecd9
Task: decided

### Call 1

Command:
    grep -n "_unfinished\|def _train_reading\|def done\|refuse(\|def _train_stop" plugins/factory/scripts/train.py | head -40
Exit: 0
Stages: 0 0
Output:
    21:`land --close` running `sdlc.py close` again, and `--stop` leaves it as it is (`_unfinished()`).
    1252:def _unfinished(state: dict, trees: dict[str, Path]) -> list[str]:
    1259:def _train_reading(main: Path, cfg: dict, state: dict) -> int:
    1273:    def done(step: str, name: str | None = None, **more) -> int:
    1343:    if unfinished := _unfinished(state, trees):
    2902:def _train_stop(main: Path, state: dict) -> int:
    2948:    unfinished = _unfinished(state, _change_checkouts(main))
    2956:        out["left_unfinished"] = [{"change": n, "way_on": f"/sdlc:close {n.split('-')[0]}"}

### Call 2

Command:
    sed -n 1259,1360p plugins/factory/scripts/train.py
Exit: 0
Output:
        # first, by close's own rerun (792 R1): its worktree is close's record that it isn't done.
        member_state = factory.run_records.member_state
        if unfinished := _unfinished(state, trees):
            return done("finish", unfinished[0])
        # 0. A change proposed through its pull request waits on it, before anything else moves (555
        # R10): one pull request at a time, and nothing written in its worktree.
        for name in [n for n in state["order"] if member_state(state, n) == "proposed"]:
            mine = state["changes"][name]
            if name in trees:
                return done("wait", name, pr=mine["proposed"])
            # Its worktree gone: close finished it before the train heard (R16), or the person did.
            if close := factory.landing.closed_on_base(main, state, name):
                factory.landing.finished(main, state, mine, close)
                continue
            return stopping(
                f"{name}'s worktree is gone while it waits on #{mine['proposed'].get('number')}, and "
                f"{base} has no Close {name} that close proposed: /sdlc:close {name.split('-')[0]} by "
                "hand"
            )
        # A change handed to a direct close whose worktree is gone: close finished it before the

### Call 3

Command:
    grep -n "def closed_on_base" -A28 plugins/factory/scripts/landing.py; grep -n "\"--grep\", f\"^Close\|--grep=^Close\|\^Close {" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    4778-    lines = factory._git(main, "log", "--first-parent", "--format=%H %s", span) or ""
    4779-    mine = (state.get("changes") or {}).get(name) or {}
    4780-    proposed, direct = mine.get("proposed") or {}, bool(mine.get("direct"))
    4781-    want = str(proposed.get("commits") or "")
    4782-    for line in lines.splitlines():
    4783-        sha, _, subject = line.partition(" ")
    4784-        if subject != f"Close {name}":
    4785-            continue
    4786-        shown = factory._git(main, "show", "-s", "--format=%P%x00%B", sha) or ""
    4787-        parents, _, body = shown.partition("\0")
    4788-        if len(parents.split()) != 1:
    4789-            continue
    4790-        for said in body.splitlines():
    4791-            key, _, rest = said.partition(":")
    4792-            if key.strip() != LANDED_VIA:
    4793-                continue
    4794-            fields = factory._words(rest)[1]
    4795-            count = fields.get("commits", "")
    4796-            if direct and fields.get("way") == "direct":
    plugins/factory/scripts/patch_round.py:258:                  f"--grep=^Close {folder.name}$")  # fmt: skip

### Call 4

Command:
    grep -n "def _finish_landed" -A45 plugins/factory/scripts/landing.py; sed -n 2940,2962p plugins/factory/scripts/train.py; grep -n "^def _git" -A12 plugins/factory/scripts/factory.py | head -16
Exit: 0
Stages: 0 0
Output:
    # ---------------------------------------------------------------- the marshal (596)
    #
    751:def _git_class(args: tuple[str, ...] | list[str]) -> str:
    752-    """How the memo treats a git command's `args` (310): `keep`, a read of refs and objects
    753-    (`_GIT_KEPT`, `diff` naming two revisions, `branch --show-current`, `worktree list
    754-    --porcelain`, a `tag` that only lists, a `grep` naming a revision); `pass`, a read of the
    755-    working tree or the index (an index path, `:<path>`, included), run every time; `write`,
    756-    anything else, an argv not recognised included, which empties the memo before it runs. A
    757-    leading `-c <key>=<value>` is read past (438), so the verb after it decides."""
    758-    args = list(args)
    759-    while args[:1] == ["-c"]:
    760-        if len(args) < 2 or "=" not in args[1]:
    761-            return "write"
    762-        args = args[2:]
    763-    if not args:
    --
    829:def _git_forget() -> None:
    830-    """Empty the open memo, if one is: a command it can't see into may have moved a ref. Called

### Call 5

Command:
    grep -n "^def _git(" -A14 plugins/factory/scripts/factory.py
Exit: 0
Output:
    878:def _git(root: Path, *args: str) -> str | None:
    879-    """stdout of a git command run in `root`, or None if git is absent or the command fails."""
    880-    code, out = _git_call(root, args, "text")
    881-    return out.strip() if code == 0 else None
    882-
    883-
    884-def _git_z(root: Path, *args: str) -> list[str] | None:
    885-    """The `\\0`-separated fields a git listing run with `-z` prints in `root`, read as git printed
    886-    them: never through `_git()`, whose strip takes a first path's leading space (246). None if git
    887-    is absent or the command fails."""
    888-    code, out = _git_call(root, args, "z")
    889-    return [f for f in out.split("\0") if f] if code == 0 else None
    890-
    891-
    892-def _utf8_streams() -> None:

### Call 6

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1, (p, old); open(p,'w',newline="\n").write(s.replace(old,new,1))
    p='plugins/factory/scripts/train.py'
    rep(p, '''def _unfinished(state: dict, trees: dict[str, Path]) -> list[str]:
        """The members at `landed` whose worktree still stands, in the train's order: each landed on
        the base, its close stopped before it removed the worktree (792)."""
        member_state = factory.run_records.member_state
        return [n for n in state["order"] if member_state(state, n) == "landed" and n in trees]''',
    '''def _unfinished(main: Path, state: dict, trees: dict[str, Path]) -> list[tuple[str, str | None]]:
        """The members at `landed` whose worktree still stands, in the train's order, each with why it
        can't be finished, None while the base still holds its `Close` (`close_gone()`, 792 R1): each
        landed on the base, its close stopped before it removed the worktree."""
        member_state, base = factory.run_records.member_state, state["base"]
        return [(n, factory.landing.close_gone(main, base, n)) for n in state["order"]
                if member_state(state, n) == "landed" and n in trees]  # fmt: skip''')
    rep(p, '''    # 00. A change landed on the base whose close stopped before its worktree went is finished
        # first, by close's own rerun (792 R1): its worktree is close's record that it isn't done.
        member_state = factory.run_records.member_state
        if unfinished := _unfinished(state, trees):
            return done("finish", unfinished[0])''',
    '''    # 00. A change landed on the base whose close stopped before its worktree went is finished
        # first, by close's own rerun (792 R1): its worktree is close's record that it isn't done. One
        # whose `Close` the base no longer holds stops the train, never merged or closed again.
        member_state = factory.run_records.member_state
        if unfinished := _unfinished(main, state, trees):
            name, gone = unfinished[0]
            if gone:
                return stopping(f"{gone}: {factory.landing.close_back(base, name)}")
            return done("finish", name)''')
    rep(p, '''    unfinished = _unfinished(state, _change_checkouts(main))''',
    '''    unfinished = _unfinished(main, state, _change_checkouts(main))''')
    rep(p, '''        out["left_unfinished"] = [{"change": n, "way_on": f"/sdlc:close {n.split('-')[0]}"}
                                      for n in unfinished]  # fmt: skip''',
    '''        out["left_unfinished"] = [
                {"change": n, "way_on": factory.landing.close_back(state["base"], n)} if gone
                else {"change": n, "way_on": f"/sdlc:close {n.split('-')[0]}"}
                for n, gone in unfinished
            ]  # fmt: skip''')
    EOF
    uv run --group dev ruff check plugins/factory/scripts && uv run --group dev ruff format --check plugins/factory/scripts
Exit: 0
Output:
    All checks passed!
    12 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/train.py. Call Read before editing.]

### Call 7

Command:
    grep -n "stop_reason" plugins/factory/scripts/*.py scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/train.py:1291:        state["stop_reason"] = why
    plugins/factory/scripts/train.py:2909:    reason = state.get("stop_reason") or "the train was stopped"

### Call 8

Command:
    uv run --group dev ruff format -q tests/test_train.py && uv run --group dev pytest -q tests/test_train.py -k "close_the_base_lost or worktree_standing_is_finished_first or another_deploy or stop_leaves_a_landed" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Stages: 0 0 0
Output:
    5 passed, 63 deselected in 10.62s
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 9

Command:
    uv run --group dev pytest -q tests/test_train.py -k "close_the_base_lost" 2>&1 | grep -E "^E  |^>|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    >       assert code == 1 and lost in out["refusals"][0], out
    E       AssertionError: {'change': '001-aa', 'refusals': ['001-aa has landed on main, but its close stopped with nothing close named left: the...hose_clo0/host) has uncommitted changes'], 'way_on': 'rerun /sdlc-factory:land, which finishes
    E       assert (1 == 1 and 'main no longer holds its Close 001-aa commit' in '001-aa has landed on main, but its close stopped with nothing close named left: the main checkout (/private/var/folde...31s3j_278136t8cr0000gn/T/pytest-of-jafaeld
    1 failed, 67 deselected in 2.37s

### Call 10

Command:
    grep -n 'update-ref", "refs/heads/main", f"{close}^1"' tests/test_train.py
Exit: 0
Output:
    1443:    _git(root, "update-ref", "refs/heads/main", f"{close}^1")

### Call 11

Command:
    uv run --group dev pytest -q tests/test_train.py -k "close_the_base_lost" 2>&1 | grep -E "^E  |^>|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    >       assert code == 1 and lost in out["refusals"][0], out
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/py.../host', 'archive': {'target': 'none', 'location': None, 'kept_because': 'archive.target is none
    E       assert (0 == 1)
    1 failed, 67 deselected in 5.27s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_train.py -k "close_the_base_lost" 2>&1 | grep -E "^E  |^>|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    >       assert (code, out["next"]) == (0, "stop"), out
    E       AssertionError: {'under_way': True, 'next': 'finish', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-7674/test_a_landed_change_whose_clo0/host/.claude/worktrees/0
    E       assert (0, 'finish') == (0, 'stop')
    E
    E         At index 1 diff: 'finish' != 'stop'
    E         Use -v to get more diff

### Call 13

Command:
    grep -n "train._unfinished\|has landed on main, but its close stopped with nothing close named" -A3 tests/test_train_lifecycle.py | head; grep -n '"_finish_landed"' tests/test_modules.py
Exit: 0
Output:
    668:            "landed": f"{NAME} has landed on main, but its close stopped with nothing close named "
    669-            "left"}),
    670:    "train._unfinished": (
    671:        lambda root, run: factory.train._unfinished(factory.read_train(root), {NAME: root}),
    672-        {**_by_live([], []), "landed": [NAME]}),
    673-    "factory.accept_base": (
    674-        lambda root, run: factory.accept_base(root, _folder(root)) is not None,
    245:    "_finish_landed",

### Call 14

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1, (p, old); open(p,'w',newline="\n").write(s.replace(old,new,1))
    p='tests/test_train_lifecycle.py'
    rep(p, '''            "landed": f"{NAME} has landed on main, but its close stopped with nothing close named "
                "left"}),''', '''            # Its `Close` not on the base, as `_stands()` leaves it: refused (D2).
                "landed": f"{NAME} is recorded landed, but main no longer holds its Close {NAME} "
                "commit, so nothing is merged or closed again"}),''')
    rep(p, '''        lambda root, run: factory.train._unfinished(factory.read_train(root), {NAME: root}),''',
    '''        lambda root, run: [n for n, _ in factory.train._unfinished(
                root, factory.read_train(root), {NAME: root})],''')
    rep('tests/test_modules.py', '''    "_finish_landed",''', '''    "_finish_landed",
        "close_gone",
        "close_back",''')
    EOF
    sed -n 235,255p tests/test_modules.py
Exit: 0
Output:
        "read_only_command",
        "_simple_commands",
        "_path_refusal",
        # 581 R9: `land --patched`, a train round amended into the landing commit.
        "cmd_land_patched",
        # 708 R2: whether a landing's pull requests' named checks are its gate, which `gate --land`
        # asks before it picks the command to run.
        "pr_gated",
        # 792 R2: a landed change's close, stopped part way, run again.
        "_finish_landed",
        "close_gone",
        "close_back",
    }

    # 500 R2: the train: its command, state, reading, tip gate and build, ejection, run loop and
    # resolve, every entry `landing.py` held for them before 500, and the names the spec adds.
    TRAIN_NAMES = {
        "cmd_train",
        # 792 R1, R6: the landed members whose close is unfinished, which the reading and `--stop` read.
        "_unfinished",

### Call 15

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    old='''    "_finish_landed",
        "close_gone",'''
    new='''    "_finish_landed",
        # 792 R1 (D2): whether the base still holds a landed change's `Close`, read by both halves.
        "close_gone",'''
    assert s.count(old)==1; s=s.replace(old,new); open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q -n 1 tests/test_train_lifecycle.py tests/test_modules.py tests/test_train.py tests/test_train_loop.py tests/test_land_direct_train.py tests/test_land_pr.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    576 files already formatted
    ........................................................................ [ 90%]
    .....................................................................    [100%]
    716 passed, 1 skipped in 657.73s (0:10:57)

### Call 16

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1, (p, old); open(p,'w',newline="\n").write(s.replace(old,new,1))
    rep('plugins/factory/skills/land/resume.md', '''<NNN>`. A deploy or cleanup the yes didn't name stops it for `/sdlc:close <NNN>`, which asks.
    `train --stop` leaves such a change as it is, in its `left_unfinished`.''',
    '''<NNN>`. A deploy or cleanup the yes didn't name stops it for `/sdlc:close <NNN>`, which asks.
    One whose `Close` the base branch no longer holds, moved back by hand, is never finished: the
    reading stops the train, and `land <NNN> --close` refuses, naming the change and the lost commit,
    with nothing merged or closed again; report its way on, the `Close` put back on the base first.
    `train --stop` leaves such a change as it is, in its `left_unfinished`.''')
    rep('plugins/factory/skills/land/steps.md', '''  yes, resuming from its own record and pushing nothing twice (`resume.md`).''',
    '''  yes, resuming from its own record and pushing nothing twice (`resume.md`); refused, nothing
      merged or closed again, while the base no longer holds its `Close`.''')
    rep('plugins/factory/README.md', '''  landed, the steps left and close's refusal; `/sdlc-factory:land` again, or `/sdlc:close <NNN>`,
      finishes it, and `train --stop` leaves it as it is (`left_unfinished`).''',
    '''  landed, the steps left and close's refusal; `/sdlc-factory:land` again, or `/sdlc:close <NNN>`,
      finishes it, and `train --stop` leaves it as it is (`left_unfinished`). One whose `Close` the
      base no longer holds, moved back by hand, is refused instead, by the reading and `land --close`
      alike, and never merged or closed again: its way on puts the `Close` back first.''')
    rep('plugins/factory/scripts/train.py', '''`land --close` running `sdlc.py close` again, and `--stop` leaves it as it is (`_unfinished()`).''',
    '''`land --close` running `sdlc.py close` again, and `--stop` leaves it as it is (`_unfinished()`);
    one whose `Close` the base no longer holds stops the train instead (`landing.close_gone()`).''')
    EOF
    git diff plugins/factory/README.md | grep "^+" | awk 'length>101'; uv run --quiet --script scripts/sdlc.py accept 792 2>&1 | grep -E '"passed"|warnings' | head -3
Exit: 0
Stages: 0 0 0
Output:
          "passed": true,
      "passed": true,
      "warnings": []

### Call 17

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 792 2>&1 | grep -v "remote-gate-time" | grep -E "FAILED|passed|failed|Validation|Remote gate|warns" | tail -10
Exit: 0
Stages: 0 0 0 0
Output:
    8 passed, 785 deselected in 10.49s
    Remote gate run 52918848203 dispatched
    Remote gate passed: run 52918848203
    ✔ Validation passed
    ✔ Validation passed
    792-a-landing-finishes-every-close-it-started: the remote gate warns: the gate mirror's Actions budget runs out in about 0.6 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $4 would carry it there

