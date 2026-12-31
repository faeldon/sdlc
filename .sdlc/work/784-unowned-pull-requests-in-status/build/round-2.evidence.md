# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b3601efc-c811-4946-aad0-815ef8b33824
Task: rework

### Call 1

Command:
    cat .sdlc/work/784-unowned-pull-requests-in-status/reviews/round-1/verified.md; echo ======; cat .sdlc/work/784-unowned-pull-requests-in-status/decisions.md; echo =====; git diff --stat; git status --short .sdlc
Exit: 0
Output:
    - [x] R1 (person, direction): Fix it in this round: also list a pull request whose branch is only named like a change, such as 120-hotfix, when no such change exists. It changes how the approved spec decides which pull requests a change own
    =====
     docs/CONTRIBUTING.md              |  17 +-
     docs/FEATURES.md                  |   4 +-
     docs/REFERENCE.md                 |  30 ++-
     scripts/board.html                |  44 ++++-
     scripts/board.py                  |   7 +-
     scripts/land_record.py            |   5 +-
     scripts/pr_reading.py             |  17 +-
     scripts/sdlc.py                   | 184 +++++++++++++++++-
     scripts/trackers/github.py        |  38 ++--
     skills/status/SKILL.md            |  12 +-
     skills/triage/SKILL.md            |   8 +
     tests/test_board.py               |  57 ++++++
     tests/test_intake.py              |  48 +++++
     tests/test_pr_reading.py          | 384 +++++++++++++++++++++++++++++++++++++-
     tests/test_proposal_lifecycle.py  |   1 +
     tests/test_record_pull_request.py |  16 ++
     16 files changed, 822 insertions(+), 50 deletions(-)
    ?? .sdlc/work/

### Call 2

Command:
    grep -n "Pull requests no change owns\`, right after it" -A 20 docs/REFERENCE.md; git diff --stat -- .sdlc; git status --short --untracked-files=all .sdlc | head
Exit: 0
Stages: 0 0
Output:
    1878-information alone. One that needs nobody yet, a draft, one whose checks are running or one merging
    1879-itself, is counted in a last line, `3 more need nobody yet: 1 merging itself, 1 with checks running,
    1880-1 draft`. The board shows the same in a section of its own after On the remote, never as a
    1881-change's card, and `sdlc.py intake` gives the counts as `pull_requests`, which `/sdlc:triage`
    1882-reports. All three read the one listing, so GitHub is asked no more often, and why some may be
    1883-missing is On the remote's note alone.
    1884-
    1885-`■ Stalled`, just above Needs you and printed only when it holds a change, lists each factory
    1886-change at `build` left idle at a step only its supervisor takes: its line, and under it `stalled at
    1887-<step> for 25 minutes: /sdlc-factory:build NNN`, how long it has sat (in hours past the hour,
    ?? .sdlc/work/784-unowned-pull-requests-in-status/build/base-shots.md
    ?? .sdlc/work/784-unowned-pull-requests-in-status/build/round-1.behaviour.evidence.md
    ?? .sdlc/work/784-unowned-pull-requests-in-status/build/round-1.evidence.md
    ?? .sdlc/work/784-unowned-pull-requests-in-status/build/round-1.files
    ?? .sdlc/work/784-unowned-pull-requests-in-status/build/round-1.finished
    ?? .sdlc/work/784-unowned-pull-requests-in-status/build/round-1.gate.md
    ?? .sdlc/work/784-unowned-pull-requests-in-status/build/round-1.md
    ?? .sdlc/work/784-unowned-pull-requests-in-status/build/round-1.panel.md
    ?? .sdlc/work/784-unowned-pull-requests-in-status/checks.md
    ?? .sdlc/work/784-unowned-pull-requests-in-status/decisions.md

### Call 3

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -1; uv run --quiet --script scripts/sdlc.py accept 784 2>&1 | grep -E '^  "passed"|"warnings"'
Exit: 0
Stages: 0 0
Output:
    23 passed in 3.11s
      "passed": true,
      "warnings": []

## Run 2

Session: b3601efc-c811-4946-aad0-815ef8b33824
Task: decided

### Call 1

Command:
    cat .sdlc/work/784-unowned-pull-requests-in-status/decisions.md | grep -n "^- \[" ; grep -n "^R4\." -A 3 .sdlc/work/784-unowned-pull-requests-in-status/spec.md
Exit: 0
Output:
    3:- [ ] D1 (builder round 1, default): `intake`'s `pull_requests.quiet` is the total count as a single number, not split by reason. Going ahead with the total unless told otherwise.
    8:- [ ] D2 (builder round 1, default): `pr_reading.for_status()` keeps a cached reading of a change it wasn't asked about while close's record still names it, so `intake`'s cache write no longer drops `status`'s readings. Going ahead unless
    14:- [x] R1 (person, direction): Fix it in this round: also list a pull request whose branch is only named like a change, such as 120-hotfix, when no such change exists. It changes how the approved spec decides which pull requests a change
    15:- [x] D3 (builder round 2, blocking): R1 against R4: list a pull request on a branch named like a change when no change of that name exists? Recommend changing R4. → decided: change R4 to: `sdlc.unowned_proposals(listing, owned)` stays p
    44:R4. `sdlc.unowned_proposals(listing, owned)` stays pure, and leaves out an entry only when it isn't a fork's and its branch is `RELEASE_BRANCH`, a full match of `RECORD_BRANCH_RE`, or in `owned`. `owned` is the names of the change folder
    45-
    46-R5. Of those left in, one that needs nobody yet is counted, not listed. The first rule that applies decides:
    47-   - a draft is `draft`;

### Call 2

Command:
    grep -n "^def _number" -A 8 scripts/sdlc.py; grep -n "unowned_proposals(" scripts/*.py tests/*.py | grep -v "def unowned"
Exit: 0
Stages: 0 0
Output:
    1709-    """Whether `ident`, as a human types it, names the change folder or branch `name`: `42`,
    1710-    `042`, `042-slug` and `042-slug` all name `042-slug`."""
    1711-    if ident.isdigit():
    scripts/board.py:58:(`sdlc.unowned_proposals()`, 784): each listed one a card in a section of its own after that one,
    scripts/board.py:245:        "unowned": sdlc.unowned_proposals(listing),
    scripts/pr_reading.py:10:of each, is `sdlc.remote_proposals()`'s, and which no change owns `sdlc.unowned_proposals()`'s
    scripts/sdlc.py:3874:# What `unowned_proposals()` counts, by why it needs nobody yet, in the order `status` names them.
    scripts/sdlc.py:15199:    quiet, note}`, how many are the person's, listed and counted (`unowned_proposals()`), and why
    scripts/sdlc.py:15206:    unowned = unowned_proposals(listing)
    scripts/sdlc.py:18082:# How `status` names each count of `unowned_proposals()`'s `quiet`, in `UNOWNED_QUIET`'s order.
    scripts/sdlc.py:18613:    a["unowned"] = unowned_proposals(listing)
    tests/test_board.py:8934:# 784: the open pull requests no change owns, as `sdlc.unowned_proposals()` gives them.
    tests/test_pr_reading.py:962:    got = sdlc.unowned_proposals({"open": [one], "more": False})
    tests/test_pr_reading.py:994:    got = sdlc.unowned_proposals({"open": [_listed(7, **more)], "more": False})
    tests/test_pr_reading.py:1039:    (got,) = sdlc.unowned_proposals({"open": [one], "more": False})["listed"]
    tests/test_pr_reading.py:1046:        (forked,) = sdlc.unowned_proposals({"open": [{**one, "fork": True}]})["listed"]
    tests/test_pr_reading.py:1068:    got = sdlc.unowned_proposals(listing)
    tests/test_pr_reading.py:1074:    assert sdlc.unowned_proposals(None) == {"listed": [], "quiet": {}}
    tests/test_pr_reading.py:1076:        assert sdlc.unowned_proposals(none) == {"listed": [], "quiet": {}}
    tests/test_pr_reading.py:1204:    assert st["unowned"] == sdlc.unowned_proposals(held)

### Call 3

Command:
    sed -n 935,966p tests/test_pr_reading.py
Exit: 0
Output:
        "012-sort-drafts": True,
        "sdlc-release": True,
        "sdlc-retro-2026-12-31-abc1234": True,
        "sdlc-setup-abc1234": True,
        "sdlc-register-abc1234": True,
        ALONE: False,
    }


    @pytest.mark.portable
    @pytest.mark.parametrize("fork", [False, True], ids=["the repo's", "a fork's"])
    @pytest.mark.parametrize("branch", OWNED)
    def test_which_pull_requests_no_change_owns(monkeypatch, branch, fork) -> None:
        """784 R4: the repo's own on a change's or the plugin's branch is owned, a fork's never; and
        nothing but the listing is read."""
        one = _listed(7, branch, isCrossRepository=fork)
        _no_git_or_tracker(monkeypatch)
        got = sdlc.unowned_proposals({"open": [one], "more": False})
        shown = [p["number"] for p in got["listed"]] + [n for n in got["quiet"].values() if n]
        assert shown == ([] if OWNED[branch] and not fork else [7]), got

### Call 4

Command:
    grep -n '^DROP_PREFIX\|^CLOSE_PREFIX' scripts/sdlc.py; python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pr_reading.py")
    s = p.read_text()
    start = s.index('OWNED = {\n    "012-sort-drafts": True,')
    end = s.index('    assert shown == ([] if OWNED[branch] and not fork else [7]), got\n') + len('    assert shown == ([] if OWNED[branch] and not fork else [7]), got\n')
    new = '''def _here(name: str):
        def made(root: Path) -> None:
            (root / ".sdlc" / "work" / name).mkdir()

        return made


    def _on_base(subject: str):
        def made(root: Path) -> None:
            pr._git(root, "commit", "-q", "--allow-empty", "-m", subject)

        return made


    HOTFIX = "120-hotfix"
    # R4's ways: the branch, what the repo holds, and whether the repo's own on it is owned.
    OWNED = {
        "a teammate's change": ("012-sort-drafts", None, True),
        "a change here": ("012-sort-drafts", _here("012-sort-drafts"), True),
        "the release's": ("sdlc-release", None, True),
        "a retrospective's": ("sdlc-retro-2026-12-31-abc1234", None, True),
        "setup's": ("sdlc-setup-abc1234", None, True),
        "the register's": ("sdlc-register-abc1234", None, True),
        "no change's name": (ALONE, None, False),
        "its number a change here": (HOTFIX, _here("120-sort-drafts"), False),
        "its number closed on the base": (HOTFIX, _on_base("Close 120-sort-drafts"), False),
        "its number dropped on the base": (HOTFIX, _on_base("Drop 120-sort-drafts"), False),
        "its own change closed": (HOTFIX, _on_base(f"Close {HOTFIX}"), False),
    }


    @pytest.mark.parametrize("fork", [False, True], ids=["the repo's", "a fork's"])
    @pytest.mark.parametrize("way", OWNED)
    def test_which_pull_requests_no_change_owns(tmp_path, monkeypatch, way, fork) -> None:
        """784 R4 (D3): the repo's own on the plugin's branch, or a change's that a folder here or a
        teammate's change owns, is left out, a fork's never; one only named like a change, its number
        another's or its change ended, is listed; and `unowned_proposals()` reads nothing but what it
        is given."""
        branch, prepare, owned = OWNED[way]
        root = pr._repo(tmp_path)
        if prepare:
            prepare(root)
        listing = {"open": [_listed(7, branch, isCrossRepository=fork)], "more": False}
        theirs, _ = sdlc.remote_proposals(root, sdlc.load_config(root)[0], listing)
        held = sdlc.owned_changes(root, theirs)
        _no_git_or_tracker(monkeypatch)
        got = sdlc.unowned_proposals(listing, held)
        shown = [p["number"] for p in got["listed"]] + [n for n in got["quiet"].values() if n]
        assert shown == ([] if owned and not fork else [7]), (got, held)
    '''
    s = s[:start] + new + s[end:]
    # other callers: pass an empty `owned`
    s = s.replace('sdlc.unowned_proposals({"open": [_listed(7, **more)], "more": False})', 'sdlc.unowned_proposals({"open": [_listed(7, **more)], "more": False}, set())')
    s = s.replace('(got,) = sdlc.unowned_proposals({"open": [one], "more": False})["listed"]', '(got,) = sdlc.unowned_proposals({"open": [one], "more": False}, set())["listed"]')
    s = s.replace('(forked,) = sdlc.unowned_proposals({"open": [{**one, "fork": True}]})["listed"]', '(forked,) = sdlc.unowned_proposals({"open": [{**one, "fork": True}]}, set())["listed"]')
    s = s.replace('    got = sdlc.unowned_proposals(listing)\n', '    got = sdlc.unowned_proposals(listing, {"012-sort-drafts"})\n')
    s = s.replace('assert sdlc.unowned_proposals(None) == {"listed": [], "quiet": {}}', 'assert sdlc.unowned_proposals(None, set()) == {"listed": [], "quiet": {}}')
    s = s.replace('assert sdlc.unowned_proposals(none) == {"listed": [], "quiet": {}}', 'assert sdlc.unowned_proposals(none, set()) == {"listed": [], "quiet": {}}')
    old = '''    "from a fork": (THEIRS, _from_a_fork, False),
    }
    '''
    new2 = '''    "from a fork": (THEIRS, _from_a_fork, False),
        "its number another change's": (THEIRS, _other_at_its_number, False),
    }
    '''
    assert old in s; s = s.replace(old, new2)
    old = '''def _from_a_fork(root: Path, tmp_path: Path, remote: Path) -> dict:
        return {"fork": True}
    '''
    new3 = old + '''

    def _other_at_its_number(root: Path, tmp_path: Path, remote: Path) -> None:
        (root / ".sdlc" / "work" / "012-other-drafts").mkdir()
    '''
    assert old in s; s = s.replace(old, new3)
    p.write_text(s)
    EOF
    grep -n 'sdlc.unowned_proposals(' tests/test_pr_reading.py
Exit: 0
Output:
    10531:CLOSE_PREFIX = "Close "
    10533:DROP_PREFIX = "Drop "
    995:    got = sdlc.unowned_proposals(listing, held)
    1027:    got = sdlc.unowned_proposals({"open": [_listed(7, **more)], "more": False}, set())
    1072:    (got,) = sdlc.unowned_proposals({"open": [one], "more": False}, set())["listed"]
    1079:        (forked,) = sdlc.unowned_proposals({"open": [{**one, "fork": True}]}, set())["listed"]
    1101:    got = sdlc.unowned_proposals(listing, {"012-sort-drafts"})
    1107:    assert sdlc.unowned_proposals(None, set()) == {"listed": [], "quiet": {}}
    1109:        assert sdlc.unowned_proposals(none, set()) == {"listed": [], "quiet": {}}
    1237:    assert st["unowned"] == sdlc.unowned_proposals(held)

### Call 5

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pr_reading.py")
    s = p.read_text()
    old = '''    assert st["unowned"] == sdlc.unowned_proposals(held)'''
    new = '''    owned = sdlc.owned_changes(proposed, st["remote_changes"])
        assert THEIRS in owned and st["unowned"] == sdlc.unowned_proposals(held, owned)'''
    assert old in s; s = s.replace(old, new)
    s += '''

    def test_a_branch_whose_number_is_another_change_s_is_none_on_the_remote(
        proposed, tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """784 R4 (D3): a fetched branch only named like a change, its number another change's here, is
        no teammate's change under On the remote, and its pull request is listed as one no change owns;
        a teammate's own stays where it was."""
        for branch in (HOTFIX, THEIRS):
            _on_remote(tmp_path, remote, branch)
        pr._git(proposed, "fetch", "-q", "origin")
        (proposed / ".sdlc" / "work" / "120-sort-drafts").mkdir()
        _opened(fake, _theirs(31, HOTFIX, title="Hot fix", author=BOT, autoMergeRequest=None))
        cfg = sdlc.load_config(proposed)[0]
        assert sdlc.remote_changes(proposed, cfg) == [THEIRS]
        assert _section(proposed, capsys, monkeypatch) == ["1", f"    {THEIRS} → sdlc.py checkout 012"]
        listed = _unowned(proposed, capsys, monkeypatch)
        assert listed[0] == "1" and listed[1].startswith("    #31  Hot fix  app/dependabot (bot)  ")
    '''
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_pr_reading.py | tail -1; uv run --group dev pytest -q -p no:randomly tests/test_pr_reading.py -k "no_change_owns or teammate_s or number_is_another or holds_them_apart or older_listing" 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    1 file left unchanged
    FAILED tests/test_pr_reading.py::test_an_older_listing_still_shows - TypeErro...
    FAILED tests/test_pr_reading.py::test_the_board_holds_them_apart_from_the_changes
    FAILED tests/test_pr_reading.py::test_a_branch_whose_number_is_another_change_s_is_none_on_the_remote
    26 failed, 11 passed, 120 deselected in 12.69s
    [This command modified 1 file you've previously read: tests/test_pr_reading.py. Call Read before editing.]

### Call 6

Command:
    grep -n "^def remote_changes" -A 14 scripts/sdlc.py; grep -n "^def remote_proposals" -A 34 scripts/sdlc.py | tail -16; grep -n "^def unowned_proposals" -A 30 scripts/sdlc.py | sed -n 1,20p; grep -n "^def _owned_branch" -A 10 scripts/sdlc.py
Exit: 0
Output:
    3889-    quiet, listed = dict.fromkeys(UNOWNED_QUIET, 0), []
    3890-    for p in listing["open"]:
    3891-        if not isinstance(p, dict) or _owned_branch(p):
    3892-            continue
    3893-        number = p.get("number")
    3894-        if not isinstance(number, int) or isinstance(number, bool):
    3895-            continue
    3896-        if why := _quiet_reason(p):
    3897-            quiet[why] += 1
    3911:def _owned_branch(entry: dict) -> bool:
    3912-    """Whether a listed pull request is a change's or the plugin's own: the repo's, on a change's
    3913-    branch, `RELEASE_BRANCH` or a record's. A fork's never is, whatever its branch is called."""
    3914-    if entry.get("fork"):
    3915-        return False
    3916-    branch = str(entry.get("branch") or "")
    3917-    return bool(
    3918-        DIR_RE.match(branch) or branch == RELEASE_BRANCH or RECORD_BRANCH_RE.fullmatch(branch)
    3919-    )
    3920-
    3921-

### Call 7

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''    """Each change on the remote alone, by branch, for `status`: a remote-tracking ref names it, no
        checkout here has it, and the base branch holds no `Close` or `Drop` of it. Read from local
        refs, so as fresh as the last fetch; [] with no base branch, which can't say what is closed.
        `listed` is `_checkouts()`'s, when the caller holds it."""''', '''    """Each change on the remote alone, by branch, for `status`: a remote-tracking ref names it, no
        checkout here has it, and the base branch holds no `Close` or `Drop` of it; nor does a change
        here or on the base branch hold its number under another name (`_numbered_otherwise()`). Read
        from local refs, so as fresh as the last fetch; [] with no base branch, which can't say what is
        closed. `listed` is `_checkouts()`'s, when the caller holds it."""''')
    rep('''    ended = _ended_on_base(home, cfg) if names else set()
        return sorted((n for n in names if n not in ended), key=lambda n: (_number(n), n))
    ''', '''    ended = _ended_on_base(home, cfg) if names else set()
        taken = ended | {d.name for d in change_dirs(home)} if names else set()
        kept = (n for n in names if n not in ended and not _numbered_otherwise(n, taken))
        return sorted(kept, key=lambda n: (_number(n), n))


    def _numbered_otherwise(name: str, taken: set[str]) -> bool:
        """Whether a change in `taken` holds `name`'s number under another name (784 D3): a branch of
        that name is then only named like a change, and no change's."""
        number = _number(name)
        return any(n != name and _number(n) == number for n in taken)
    ''')
    rep('''    `{change, title, said, url, command}`; why some may be missing, or None), from the `listing`
        `pr_reading.py` holds, None where nothing is read. One is a change's when it is no fork's, its
        branch has a change's name, no folder here is its own, and the base branch holds no `Close` or
        `Drop` of it: never by its tip, a `Close` commit, which holds no folder.''', '''    `{change, title, said, url, command}`; why some may be missing, or None), from the `listing`
        `pr_reading.py` holds, None where nothing is read. One is a change's when it is no fork's, its
        branch has a change's name, no folder here is its own, the base branch holds no `Close` or
        `Drop` of it, and neither holds its number under another name (`_numbered_otherwise()`):
        never by its tip, a `Close` commit, which holds no folder.''')
    rep('''        theirs = {name: p for name, p in theirs.items() if name not in here}
        if theirs:  # after the folders: it walks the base branch's whole history, at each board poll
            ended = _ended_on_base(main_root(root), cfg)
            theirs = {name: p for name, p in theirs.items() if name not in ended}
    ''', '''        theirs = {
                name: p
                for name, p in theirs.items()
                if name not in here and not _numbered_otherwise(name, here)
            }
        if theirs:  # after the folders: it walks the base branch's whole history, at each board poll
            ended = _ended_on_base(main_root(root), cfg)
            theirs = {
                name: p
                for name, p in theirs.items()
                if name not in ended and not _numbered_otherwise(name, ended)
            }
    ''')
    rep('''def unowned_proposals(listing: dict | None) -> dict:
        """The open pull requests into the base branch that no change owns, for `status`, the board and
        `intake` (784): `{listed, quiet}`, from the `listing` `pr_reading.py` holds, None where nothing
        is read. One is owned when it is no fork's and its branch is a change's, the release's or a
        record's (`_owned_branch()`).''', '''def owned_changes(root: Path, theirs: list[dict]) -> set[str]:
        """The names of the changes that own a branch (784 D3): each change folder here, and each
        teammate's change in `theirs`, `remote_proposals()`'s list."""
        return {d.name for d in change_dirs(root)} | {p["change"] for p in theirs}


    def unowned_proposals(listing: dict | None, owned: set[str]) -> dict:
        """The open pull requests into the base branch that no change owns, for `status`, the board and
        `intake` (784): `{listed, quiet}`, from the `listing` `pr_reading.py` holds, None where nothing
        is read. One is owned when it is no fork's and its branch is the release's, a record's or one
        in `owned`, `owned_changes()`'s (`_owned_branch()`), so a branch only named like a change is
        listed.''')
    rep('''        if not isinstance(p, dict) or _owned_branch(p):''', '''        if not isinstance(p, dict) or _owned_branch(p, owned):''')
    rep('''def _owned_branch(entry: dict) -> bool:
        """Whether a listed pull request is a change's or the plugin's own: the repo's, on a change's
        branch, `RELEASE_BRANCH` or a record's. A fork's never is, whatever its branch is called."""
        if entry.get("fork"):
            return False
        branch = str(entry.get("branch") or "")
        return bool(
            DIR_RE.match(branch) or branch == RELEASE_BRANCH or RECORD_BRANCH_RE.fullmatch(branch)
        )''', '''def _owned_branch(entry: dict, owned: set[str]) -> bool:
        """Whether a listed pull request is a change's or the plugin's own: the repo's, on a branch in
        `owned`, `RELEASE_BRANCH` or a record's. A fork's never is, whatever its branch is called."""
        if entry.get("fork"):
            return False
        branch = str(entry.get("branch") or "")
        return bool(branch in owned or branch == RELEASE_BRANCH or RECORD_BRANCH_RE.fullmatch(branch))''')
    rep('''    a["unowned"] = unowned_proposals(listing)''', '''    a["unowned"] = unowned_proposals(listing, owned_changes(root, a["remote_proposals"]))''')
    rep('''    unowned = unowned_proposals(listing)
        return {
            "yours": sum(1 for p in unowned["listed"] if p["yours"]),
            "listed": len(unowned["listed"]),
            "quiet": sum(unowned["quiet"].values()),
            "note": remote_proposals(root, cfg, listing)[1],
        }''', '''    theirs, note = remote_proposals(root, cfg, listing)
        unowned = unowned_proposals(listing, owned_changes(root, theirs))
        return {
            "yours": sum(1 for p in unowned["listed"] if p["yours"]),
            "listed": len(unowned["listed"]),
            "quiet": sum(unowned["quiet"].values()),
            "note": note,
        }''')
    p.write_text(s)
    p = Path("scripts/board.py")
    s = p.read_text()
    rep('''        "unowned": sdlc.unowned_proposals(listing),''', '''        "unowned": sdlc.unowned_proposals(listing, sdlc.owned_changes(root, remote_changes)),''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format scripts | tail -1; uv run --group dev ruff check scripts tests | tail -1; uv run --group dev pytest -q -p no:randomly tests/test_pr_reading.py -k "no_change_owns or teammate_s or number_is_another or holds_them_apart or older_listing" 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    19 files left unchanged
    All checks passed!
    .....................................                                    [100%]
    37 passed, 120 deselected in 7.64s
    [This command modified 2 files you've previously read: scripts/board.py, scripts/sdlc.py. Call Read before editing.]

### Call 8

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_pr_reading.py -k "no_change_owns or teammate_s or number_is_another" 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_pr_reading.py::test_which_pull_requests_are_a_teammate_s[its number another change's]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_no_change_owns[its number a change here-the repo's]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_no_change_owns[its number closed on the base-the repo's]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_no_change_owns[its number dropped on the base-the repo's]
    FAILED tests/test_pr_reading.py::test_a_branch_whose_number_is_another_change_s_is_none_on_the_remote
    5 failed, 30 passed, 122 deselected in 6.62s

### Call 9

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_pr_reading.py -k "no_change_owns or number_is_another" 2>&1 | grep -E "^FAILED|^E   +assert|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       assert [] == [7]
    E       assert [] == [7]
    E       assert [] == [7]
    E       assert [] == [7]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_no_change_owns[its number a change here-the repo's]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_no_change_owns[its number closed on the base-the repo's]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_no_change_owns[its number dropped on the base-the repo's]
    FAILED tests/test_pr_reading.py::test_which_pull_requests_no_change_owns[its own change closed-the repo's]

### Call 10

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''change. One is owned when it is the repo's own, never a fork's, on a change's branch,
    `sdlc-release` or a record's branch (a retrospective's, setup's or the register's), and is never
    listed.''', '''change. One is owned when it is the repo's own, never a fork's, on the branch of a change with a
    folder here or of a teammate's change On the remote lists, `sdlc-release` or a record's branch (a
    retrospective's, setup's or the register's), and is never listed. A branch only named like a
    change, its change closed or dropped, or its number another change's here or on the base branch
    (`120-hotfix` beside `120-sort-drafts`), is listed.''')
    rep('''`■ On the remote`, after that and printed only when it holds a change or a reason below, lists each
    change whose branch is on the remote with no checkout here and no `Close` or `Drop` on the base
    branch, as `NNN-slug → sdlc.py checkout NNN`.''', '''`■ On the remote`, after that and printed only when it holds a change or a reason below, lists each
    change whose branch is on the remote with no checkout here and no `Close` or `Drop` on the base
    branch, and whose number no other change here or on the base branch holds, as `NNN-slug →
    sdlc.py checkout NNN`.''')
    p.write_text(s)
    EOF
    git grep -n "change's name\|named like a change" -- docs skills README.md scripts/board.py scripts/pr_reading.py | head
Exit: 0
Stages: 0 0
Output:
    scripts/pr_reading.py:62:LISTING = "listing"  # its key among the readings: a change's name starts with a digit

### Call 11

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 784 2>&1 | grep -E "FAILED|Validation passed|red|green|nothing ran|error" | head -12
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_git_reads.py::test_each_command_lists_the_worktrees_once[status] - AssertionError: 2
    FAILED tests/test_git_reads.py::test_each_command_lists_the_worktrees_once[board] - AssertionError: 2
    ##[error]Process completed with exit code 1.
    FAILED tests/test_git_reads.py::test_each_command_lists_the_worktrees_once[status] - AssertionError: 2
    FAILED tests/test_git_reads.py::test_each_command_lists_the_worktrees_once[board] - AssertionError: 2
    Remote gate red (red at gate (3): pytest): run 52898986706

### Call 12

Command:
    grep -n "^def change_dirs" -A 8 scripts/sdlc.py; grep -n "remote_changes(\|remote_proposals(" scripts/sdlc.py scripts/board.py | grep -v "def "; grep -n "def test_each_command_lists_the_worktrees_once" -B 5 -A 25 tests/test_git_reads.py | head -50
Exit: 0
Stages: 0 0
Output:
    973-    monkeypatch.chdir(root)
    974-    board = sdlc._load_board()
    975-    run = {
    976-        "preflight": lambda: sdlc.cmd_preflight(root, "001"),
    977-        "status": lambda: sdlc.cli_status(root, root, types.SimpleNamespace(all=False, json=False)),
    978-        "status --json": lambda: sdlc.cli_status(
    979-            root, root, types.SimpleNamespace(all=False, json=True)
    980-        ),
    981-        "board": lambda: board.state(root),
    982-        "next_id": lambda: sdlc.next_id(root),
    983-    }[command]
    984-    calls = git_calls(monkeypatch)
    985-    run()
    986-    capsys.readouterr()
    987-    listings = _counted(calls, "worktree", "list", "--porcelain")
    988-    assert len(listings) == 1, len(listings)
    989-
    990-
    991-def _reading(command: str, root: Path):
    992-    """One in-process `status`, or one board `state()`, of the checkout `root`."""

### Call 13

Command:
    awk 'NR>=18480 && NR<=18640 && /listed/ {print NR": "$0}' scripts/sdlc.py | head; grep -n "^def cmd_status\|^def analyze\|^def cli_status" scripts/sdlc.py
Exit: 0
Output:
    18506:     listed = _checkouts(root)
    18507:     a = analyze(root, listed=listed)
    18525:         alive = _alive(a, ready_to_close(root, listed) + held_by_rebase(home, listed))
    18538:     a["ready"] = ready_to_close(root, listed) + held_by_rebase(home, listed)
    18542:     a["on_remote"] = remote_changes(home, load_config(home)[0], listed)
    3065:def analyze(root: Path, today: date | None = None, listed=_UNREAD) -> dict:
    3289:def analyzed_ignores(a: dict, root: Path, home: Path):
    18504:def cli_status(root: Path, home: Path, args) -> int:

### Call 14

Command:
    awk 'NR>=18504 && NR<=18640 && /^def /{print NR": "$0}' scripts/sdlc.py; sed -n 18540,18560p scripts/sdlc.py | grep -n "listed\|def \|_status_" 
Exit: 0
Stages: 0 0
Output:
    18504: def cli_status(root: Path, home: Path, args) -> int:
    3:    a["on_remote"] = remote_changes(home, load_config(home)[0], listed)

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, old, new):
        p = Path(path); s = p.read_text()
        assert s.count(old) == 1, (path, old)
        p.write_text(s.replace(old, new))
    edit("scripts/sdlc.py", '''def owned_changes(root: Path, theirs: list[dict]) -> set[str]:
        """The names of the changes that own a branch (784 D3): each change folder here, and each
        teammate's change in `theirs`, `remote_proposals()`'s list."""
        return {d.name for d in change_dirs(root)} | {p["change"] for p in theirs}''', '''def owned_changes(root: Path, theirs: list[dict], listed=_UNREAD) -> set[str]:
        """The names of the changes that own a branch (784 D3): each change folder here, and each
        teammate's change in `theirs`, `remote_proposals()`'s list. `listed` is `_checkouts()`'s, when
        the caller holds it."""
        return {d.name for d in change_dirs(root, listed)} | {p["change"] for p in theirs}''')
    edit("scripts/sdlc.py", '''    taken = ended | {d.name for d in change_dirs(home)} if names else set()''', '''    taken = ended | {d.name for d in change_dirs(home, listed)} if names else set()''')
    edit("scripts/sdlc.py", '''    a["unowned"] = unowned_proposals(listing, owned_changes(root, a["remote_proposals"]))''', '''    owned = owned_changes(root, a["remote_proposals"], listed)
        a["unowned"] = unowned_proposals(listing, owned)''')
    edit("scripts/board.py", '''        "unowned": sdlc.unowned_proposals(listing, sdlc.owned_changes(root, remote_changes)),''', '''        "unowned": sdlc.unowned_proposals(
                listing, sdlc.owned_changes(root, remote_changes, listed)
            ),''')
    EOF
    uv run --group dev ruff format scripts | tail -1; uv run --group dev ruff check scripts | tail -1; uv run --group dev pytest -q tests/test_git_reads.py 2>&1 | tail -1; uv run --group dev pytest -q -p no:randomly tests/test_pr_reading.py -k "no_change_owns or teammate_s or number_is_another or holds_them_apart" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    19 files left unchanged
    All checks passed!
    45 passed in 7.21s
    36 passed, 121 deselected in 7.61s
    [This command modified 2 files you've previously read: scripts/board.py, scripts/sdlc.py. Call Read before editing.]

### Call 16

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 784 2>&1 | grep -E "FAILED|Validation passed|Remote gate|nothing ran|##\[error\]" | head -8
Exit: 0
Stages: 0 0 0
Output:
    Remote gate run 52899802504 dispatched
    Remote gate passed: run 52899802504
    ✔ Validation passed
    ✔ Validation passed

### Call 17

Command:
    uv run --quiet --script scripts/sdlc.py accept 784 2>&1 | grep -E '^  "passed"|"warnings"'; git status --short | grep -v "^?? .sdlc"
Exit: 0
Stages: 0 0
Output:
      "passed": true,
      "warnings": []
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/board.py
     M scripts/land_record.py
     M scripts/pr_reading.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/status/SKILL.md
     M skills/triage/SKILL.md
     M tests/test_board.py
     M tests/test_intake.py
     M tests/test_pr_reading.py
     M tests/test_proposal_lifecycle.py
     M tests/test_record_pull_request.py

