# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 99663535-cbda-4f55-b510-4a556f2708db
Task: build

### Call 1

Command:
    ls .sdlc/work/715-register-edits-reach-their-issue/ && cat .sdlc/work/715-register-edits-reach-their-issue/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    one the entry was filed from (`filed_from_itself()`), read from the entry both as it was and as it
    becomes, since the edit itself may drop the `Issue:` line. Compare titles as GitHub keeps them,
    trimmed, so an unchanged one costs nothing.

    **The dropped edit.** When a write that sets a value (`edit:<id>`, `labels:<number>`,
    `body:<number>` and the new title step) is recorded `done`, the records of other values for that
    same target go. The newest value stays recorded, so a rerun still skips it; a return to an older one
    is sent. Check the run's own `update:` and `set:` keys too: a return to an old value must not be read
    as a stopped run resuming.

    **Tests**, in `tests/test_register_github.py` on its fake `gh`: a new title and a new kind each reach
    the title and body; an issue someone filed and one a change holds are left alone, the first also when
    the edit drops its `Issue:` line; text, priority and theme each go A, B, A, B and read back right;
    and a run stopped after each write, then rerun, ends the same with no write made twice.

    The tracker's doc and the reference's paragraph on edits say what an edit now writes.
    ?? .sdlc/work/
    4bb6f11d Close 714-pr-landings-run-the-suite-once
    3c758e44 This repo's pull-request landings run the suite once, in CI
    fdb960b3 Close 708-pr-landing-remote-check-is-the-gate

### Call 2

Command:
    wc -l scripts/register_github.py scripts/trackers/github.py tests/test_register_github.py && cat scripts/register_github.py
Exit: 0
Output:
    - Every entry is one comment, its first line `<!-- sdlc:entry:<id> -->`, then the entry's text as
      the file would hold it. Its holder is an open issue carrying a seed label (`KIND_LABELS`): one
      issue per idea or bug, its body marked `<!-- sdlc:seed:<id> -->`; one per theme for the nits,
      `Nits: <theme>`, marked `<!-- sdlc:nits:<theme> -->`. A body is a summary this module writes
      and never reads. An idea or a bug whose `Issue:` line's first issue someone filed is held on that
      issue itself (585, `_Run.filed()`, `adoptable()`): labelled, its entry posted, its body the
      filer's and never read, its seed's id read from the entry alone (`view()`), never from a marker
      in its body, even while a stopped run's `adopt:<id>:<N>` key waits on the entry (`adopting()`),
      and whether it was filed from itself too (`filed_from_itself()`); once a change takes it, the
      filer's body is kept below `FILED_MARK` (`adopt()`), and a drop gives it back as filed.
    - A retired entry's comment keeps its text under `<!-- sdlc:retired:<id> -->` and a line saying
      why; a nit moved to another theme's issue, under `<!-- sdlc:moved:<id> -->`. A seed's design notes
      are a comment of their own, `<!-- sdlc:notes:<id> -->`, never part of what `read()` returns.
    - Labels mirror the entry's lines (`sdlc:<kind>`, `theme:<name>`, `priority:<word>`) for people
      browsing GitHub: the text decides, and a label edited by hand is put back at the next write.

    Issue text is untrusted: an entry is read only from a comment whose first line is its marker, on a
    ...
    </persisted-output>

### Call 3

Command:
    grep -n "def edit_holder" -A45 scripts/trackers/github.py; grep -n "def holders" -A60 scripts/trackers/github.py | head -90
Exit: 0
Stages: 0 0
Output:
    1087-        for i in items:
    1088-            held.setdefault(i.get("number"), self._holder(i))
    1089-        return [held[n] for n in sorted(n for n in held if n is not None)], None
    1090-
    1091-    ISSUE_URL_RE = re.compile(r"/issues/(\d+)$")
    1092-    DROPPED_FIELDS = "number,title,body,labels,stateReason,createdAt,closedAt,comments"
    1093-
    1094-    def dropped_issues(self, limit: int = 1000) -> tuple[list[dict] | None, str | None]:
    1095-        """The closed issues labelled `sdlc` and `stage: dropped`, a change's dropped without a
    1096-        commit among them (590 R14), as `gh` gives them: their `number`, `title`, `body`, `labels`,
    1097-        `stateReason`, `createdAt`, `closedAt` and `comments`, each comment its `association` and
    1098-        `body` alone, no login; (issues, None), or (None, why). Core decides which is a drop, and
    1099-        which comment it trusts."""
    1100-        try:
    1101-            out = self._gh(
    1102-                "issue", "list", "--state", "closed", "--label", ARCHIVE_LABEL,
    1103-                "--label", "stage: dropped", "--json", self.DROPPED_FIELDS,
    1104-                "--limit", str(limit),
    1105-            )  # fmt: skip
    1106-        except OSError as e:

### Call 4

Command:
    sed -n 1,260p tests/test_register_github.py
Exit: 0
Output:
        _seeded(tmp_path, _holders())
        clean = sdlc.inbox_entries(root)
        held = _holders()
        held[2]["comments"].insert(1, comment())
        _seeded(tmp_path, held)
        (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE).unlink()
        got = sdlc.inbox_entries(root)
        if why == "more than one entry":
            clean.append({**sdlc.parse_entries(NIT.replace("01-3]", "01-9]"))[0]})
            clean.sort(key=lambda e: sdlc.register_github._order(e["id"]))
        assert got == clean
        found = sdlc.register_github.problems(root)
        assert any(why in p and "#3" in p for p in found), found
        assert any(why in p["detail"] for p in sdlc.analyze(root)["problems"])


    def test_an_entry_on_an_issue_with_no_seed_label_is_never_read() -> None:
        """R4: a member's entry comment on an issue that carries no seed label (one whose label was
        taken off, say) is no entry, whatever listing handed the issue over."""
        rg = sdlc.register_github

### Call 5

Command:
    grep -n "^def test_\|fail\|stop" tests/test_register_github.py | head -120; grep -n "def gh\b\|def gh(" -A40 tests/conftest.py | head -80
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

### Call 6

Command:
    sed -n 320,530p tests/test_register_github.py; sed -n 1040,1200p tests/test_register_github.py
Exit: 0
Output:
        assert {"sdlc", "tier: 1", "stage: plan", "sdlc:bug"} <= _labels(issue)
        mark = sdlc.register_github.FILED_MARK
        assert mark == "<!-- sdlc:filed -->"
        assert issue["body"] == f"<!-- sdlc:keep-pins -->\n{mark}\n{FILED_BODY}", issue["body"]
        assert issue["title"] == "pinned drafts gone??"


    def test_sync_keeps_a_filed_issue_s_title(tmp_path, gh, capsys) -> None:
        """585 R13: sync never retitles the change's issue someone filed: no `--title` edit, and the
        filer's title stays."""
        import intents

        root, folder = _taken(tmp_path, capsys)
        intents.write(folder / "intent.md")
        rec = sdlc.load_change(folder, root)
        assert sdlc.TITLE_ID_RE.sub("", rec["title"]) != "pinned drafts gone??"
        capsys.readouterr()
        assert sdlc.cmd_sync(root, "010") == 0, capsys.readouterr()
        assert not [c for c in gh()["calls"] if c[:2] == ["issue", "edit"] and "--title" in c]
        assert _issues(gh())[10]["title"] == "pinned drafts gone??"

### Call 7

Command:
    grep -n '"--title"\|--title\|"edit"' tests/conftest.py | head -30; grep -n "FAKE_GH_LAG\|FAIL_AFTER" tests/conftest.py | head; grep -n "def _issues\b\|^def _issues" -A5 tests/test_register_github.py; grep -n "\-\-title" scripts/trackers/github.py | head
Exit: 0
Stages: 0 0
Output:
    485:    monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
    486:    monkeypatch.delenv("FAKE_GH_LAG", raising=False)
    741:def _issues(state: dict) -> dict[int, dict]:
    742-    return {i["number"]: i for i in state["issues"]}
    743-
    744-
    745-def _new(root: Path, capsys, slug: str, seed: str, worktree: bool = True) -> tuple[int, str]:
    746-    capsys.readouterr()
    631:        text = ["--title", change["title"] or "", "--body-file", "-"]
    902:        args = ["issue", "create", "--title", title, "--body-file", "-", "--assignee", "@me"]
    1161:        args = ["issue", "create", "--title", title, "--body-file", "-"]
    1320:            "issue", "create", "--repo", repo, "--title", title, "--body-file", "-", stdin=body
    1613:            named = self._gh("issue", "edit", url, "--title", title)
    1615:                report["error"] = f"gh issue edit --title failed on {url}: {named.stderr.strip()}"

### Call 8

Command:
    ls tests/ | grep -i fake; grep -n "FAKE_GH = \|FAKE_GH=" tests/conftest.py; grep -n '"edit"\|--title\|LAG\|FAIL_AFTER' tests/fake_gh*.py tests/*.py 2>/dev/null | grep -v test_ | head -30
Exit: 0
Stages: 0 0 0
Output:
    tests/fake_gh.py:540:            i["title"] = args[args.index("--title") + 1]
    tests/fake_gh.py:587:                "title": args[args.index("--title") + 1], "body": read_stdin(),
    tests/fake_gh.py:600:        if args[1] == "edit":
    tests/fake_gh.py:602:            one["title"] = args[args.index("--title") + 1]
    tests/conftest.py:477:    monkeypatch.delenv("FAKE_GH_FAIL_FLAG", raising=False)
    tests/conftest.py:485:    monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
    tests/conftest.py:486:    monkeypatch.delenv("FAKE_GH_LAG", raising=False)
    tests/fake_gh.py:240:    # FAKE_GH_FAIL_AFTER=n: the nth call that writes does its write, then fails, as a network
    tests/fake_gh.py:245:        fail_now = st["writes"] == int(env.get("FAKE_GH_FAIL_AFTER") or 0)
    tests/fake_gh.py:314:    flag = env.get("FAKE_GH_FAIL_FLAG", "")
    tests/fake_gh.py:315:    if flag and args[:2] == ["issue", "edit"] and flag in args:
    tests/fake_gh.py:515:        # FAKE_GH_LAG: a listing that lags every write, as GitHub's search index can (587): while
    tests/fake_gh.py:518:        if env.get("FAKE_GH_LAG"):
    tests/fake_gh.py:530:            "number": n, "title": args[args.index("--title") + 1], "url": url, "state": "OPEN",
    tests/fake_gh.py:535:    if args[:2] == ["issue", "edit"]:
    tests/fake_gh.py:539:        if "--title" in args:
    tests/fake_gh.py:540:            i["title"] = args[args.index("--title") + 1]
    tests/fake_gh.py:587:                "title": args[args.index("--title") + 1], "body": read_stdin(),
    tests/fake_gh.py:600:        if args[1] == "edit":
    tests/fake_gh.py:602:            one["title"] = args[args.index("--title") + 1]

### Call 9

Command:
    grep -n "HOLDER_FIELDS =\|def _holder" -A22 scripts/trackers/github.py | head -50; sed -n 505,560p tests/fake_gh.py
Exit: 0
Output:
            names = [lb["name"] for lb in i["labels"]]
            names = [x for x in names if x not in every("--remove-label")] + every("--add-label")
            i["labels"] = [{"name": x} for x in names]
            links = i.setdefault("blockedBy", [])
            links[:] = [x for x in links if str(x) not in every("--remove-blocked-by")]
            links += [int(x) for x in every("--add-blocked-by")]
            if "--remove-parent" in args:
                i["parent"] = None
            if "--parent" in args:
                if i.get("parent"):
                    warn("issue already has a parent")
                    done(1)
                i["parent"] = int(args[args.index("--parent") + 1])
            if "--milestone" in args:
                i["milestone"] = args[args.index("--milestone") + 1]
            if "--remove-milestone" in args:
                i["milestone"] = None
            for field, noun in (("projects", "project"), ("assignees", "assignee")):
                have = [x for x in i.get(field) or [] if x not in every(f"--remove-{noun}")]
                i[field] = have + [x for x in every(f"--add-{noun}") if x not in have]

### Call 10

Command:
    grep -n "resumed" scripts/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    scripts/register_file.py:92:    resumed: frozenset = frozenset(),
    scripts/register_file.py:95:    issues backend (`register_github.py`) runs on the text it renders. `resumed` names the ids a
    scripts/register_file.py:110:        elif i in resumed:
    scripts/register_file.py:117:            _changed(out, i, lines != made or i in resumed, f"{i}: the update changes nothing: "
    scripts/register_file.py:125:            _changed(out, i, lines != made or i in resumed, f"{i}: `Set` changes nothing: its "
    scripts/register_file.py:136:        elif (landing or i in resumed) and _plain("".join(lines[slice(*left[i])])) == chunk:
    scripts/register_github.py:40:  already sent is read as a rerun (`resumed`).
    scripts/register_github.py:489:    resumed = frozenset(i for i, k in keys.items() if k in held)
    scripts/register_github.py:490:    out = sdlc.register_file.plan_text(home, render(seen), edits, landing, resumed)

### Call 11

Command:
    sed -n 85,160p scripts/register_file.py
Exit: 0
Output:
        out["after"] = sdlc.parse_entries(out["text"])
        out["refusals"] += _refusals(out, edits, landing)
        return out


    def _refusals(out: dict, edits: dict, landing: bool) -> list[str]:
        """Why a plan can't stand: an id taken or missing, and, but in a landing, an entry that
        wouldn't read back as its edit gives it, under a fence the register left open, say."""
        if landing:
            return [
                f"{sdlc.ENTRIES} holds {i}, which the register holds with other text: give the held "
                "entry a new id from `next-entry`"
                for i in out["clash"]
            ]
        found = [
            f"{i} isn't in the register: `entries` prints those that are"
            for i in dict.fromkeys(out["gone"])
        ]
        found += [f"{i} is already in the register: take a new id from `next-entry`"
                  for i in out["clash"]]  # fmt: skip

### Call 12

Command:
    grep -n "def parse_entries" -A30 scripts/sdlc.py | grep -n "title" ; sed -n 1580,1600p tests/test_register_github.py; grep -n "FILED_BUG = \|FILED_BODY = " -A6 tests/test_register_github.py | head -20
Exit: 0
Stages: 0 0
Output:
                _mark(4, 7, _retired("2026-12-05-1", nit5, "→ moved to #5", "moved"), day(5), day(7))]),
            _issue(5, "Nits: style", ["sdlc:nit"], "", [
                _mark(5, 8, entry("2026-12-05-1", nit5.replace("Theme: docs", "Theme: style")),
                      day(7))]),
            _issue(6, "A report", [], "", [
                _mark(6, 9, verdict("resolved", "#3", ""), day(8)),
                _mark(6, 10, verdict("wontfix", "-", "No."), day(9)),
                _mark(6, 11, verdict("wontfix", "-", "No."), day(9), None, "NONE", "stranger")]),
            _issue(9, "Drafts", ["sdlc:idea"], "", [
                _mark(9, 12, entry("2026-12-01-1", IDEA), day(1), day(10))]),
        ]  # fmt: skip

    1038:FILED_BODY = "They vanish.\r\n\r\nSteps: pin one, reload.\n"
    1039:FILED_BUG = ("## [2026-12-02-1] [bug] Pinned drafts vanish\nSeverity: med\nPriority: high\n"
    1040-             "Issue: #10\n\nA pinned draft is gone after a reload.\n")  # fmt: skip
    1041-
    1042-
    1043-def _filed(**more) -> dict:
    1044-    """Issue #10, filed by someone without push access, as intake offers it."""
    1045-    return {**_issue(10, "pinned drafts gone??", [], FILED_BODY, []), "author": "ana", **more}

### Call 13

Command:
    sed -n 1660,1697p tests/test_register_github.py
Exit: 0
Output:
        root = _repo(tmp_path)
        head = _git(root, "rev-parse", "HEAD")
        for of in ("retro", "setup"):
            r = SimpleNamespace(
                of=of,
                main=root,
                paths=[],
                build=lambda: {"note.md": "x\n"},
                subject="Retrospective 2026-12-02",
                seeds="Sdlc-Seeds: 2026-12-02-1",
            )
            commit, _, why = sdlc.closing._record_commit(r, head)
            assert why is None
            said = _git(root, "show", "-s", "--format=%(trailers:key=Sdlc-Seeds,valueonly)", commit)
            counted = _git(root, "show", "-s", "--format=%(trailers:key=Sdlc-Counted,valueonly)",
                           commit)  # fmt: skip
            if of == "retro":
                assert (said.strip(), counted.strip()) == ("2026-12-02-1", head)
            else:
                assert (said, counted) == ("", "")

### Call 14

Command:
    cat >> tests/test_register_github.py <<'EOF'


    # ---------------------------------------------------------------- 715: edits reach all of an issue


    def _bodied() -> list[dict]:
        """`_holders()`, the idea's and the bug's issues holding the bodies the register writes."""
        rg = sdlc.register_github
        held = _holders()
        for issue, text in ((held[0], IDEA), (held[1], BUG)):
            entry = sdlc.parse_entries(text)[0]
            issue["body"] = rg.seed_body(entry["id"], entry)
        return held


    def _titled(text: str) -> list[list[str]]:
        return [c for c in _writes(text) if c[:2] == ["issue", "edit"] and "--title" in c]


    @pytest.mark.parametrize("change", ["title", "kind"])
    def test_a_new_title_or_kind_reaches_the_issue(tmp_path, gh, capsys, change) -> None:
        """An update that leaves an idea under another title or kind rewrites its issue's title and
        the body that quotes them, in the same run."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _bodied())
        edited = {"title": IDEA.replace("Reopen drafts", "Reopen closed drafts"),
                  "kind": IDEA.replace("[idea]", "[bug]")}[change]  # fmt: skip
        code, report = _commit(root, capsys, _edit(root, "Update 2026-12-01-1\n\n" + edited))
        assert code == 0, report
        entry = sdlc.parse_entries(edited)[0]
        issue = _issues(gh())[1]
        assert issue["title"] == entry["title"]
        assert issue["body"] == sdlc.register_github.seed_body("2026-12-01-1", entry)
        assert _labels(issue) == sdlc.register_github.labels_of(entry)


    def test_an_edit_keeping_title_and_kind_makes_no_extra_call(tmp_path, gh, capsys) -> None:
        """A `Set` that leaves the title and kind as they were writes the comment and the labels
        alone: no title or body edit."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _bodied())
        code, report = _commit(root, capsys, _edit(root, "Set 2026-12-01-1 Priority: low\n"))
        assert code == 0, report
        assert len(_writes(gh())) == 2, _writes(gh())
        assert not [c for c in _writes(gh()) if "--body-file" in c or "--title" in c]


    @pytest.mark.parametrize("issue_line", ["kept", "dropped"])
    @pytest.mark.parametrize("record", ["here", "another machine's"])
    def test_an_issue_someone_filed_keeps_its_words(tmp_path, gh, capsys, issue_line, record) -> None:
        """An idea held on the issue someone filed keeps that issue's title and body through a
        retitle: read from its entry as it was, even when the edit drops its `Issue:` line, and from
        the `adopt:` record, whichever machine made it."""
        root = _repo(tmp_path)
        _seeded(tmp_path, [*_holders(), _filed()])
        assert _commit(root, capsys, _edit(root, FILED_BUG))[0] == 0
        if record != "here":
            sends = sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_SENDS
            sends.unlink()
        edited = FILED_BUG.replace("Pinned drafts vanish", "Pinned drafts are lost")
        if issue_line == "dropped":
            edited = edited.replace("Issue: #10\n", "")
        code, report = _commit(root, capsys, _edit(root, "Update 2026-12-02-1\n\n" + edited))
        assert code == 0, report
        issue = _issues(gh())[10]
        assert (issue["title"], issue["body"]) == ("pinned drafts gone??", FILED_BODY)
        assert not _titled(gh())
        assert issue["comments"][0]["body"] == sdlc.register_github.entry_comment(
            "2026-12-02-1", edited)  # fmt: skip


    def test_a_change_s_issue_keeps_its_words(tmp_path, gh, capsys) -> None:
        """A seed's issue a change has taken holds the change's title and body: a retitle of the seed
        leaves both."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _bodied())
        code, said = _new(root, capsys, "reopen-drafts", "2026-12-01-1")
        assert code == 0, said
        issue = _issues(gh())[1]
        assert "sdlc" in _labels(issue)
        was = (issue["title"], issue["body"])
        edited = IDEA.replace("Reopen drafts", "Reopen closed drafts")
        code, report = _commit(root, capsys, _edit(root, "Update 2026-12-01-1\n\n" + edited))
        assert code == 0, report
        assert (_issues(gh())[1]["title"], _issues(gh())[1]["body"]) == was
        assert not _titled(gh())


    _IDEA_AS = {
        "text": [IDEA.replace("they closed.", "they closed, from the list."), IDEA],
        "title": [IDEA.replace("Reopen drafts", "Reopen closed drafts"), IDEA],
        "priority": [IDEA.replace("Priority: high", "Priority: low"), IDEA],
        "theme": [IDEA.replace("Theme: drafts", "Theme: ui"), IDEA],
    }
    _NIT_AS = {
        "nit-theme": [NIT.replace("Theme: docs", "Theme: ui"), NIT],
        "kind": ["## [2026-12-01-3] [idea] Name the drafts folder in the docs\nTheme: docs\n\nWhere.\n",
                 NIT],
    }


    @pytest.mark.parametrize("what", [*_IDEA_AS, *_NIT_AS])
    def test_an_edit_back_to_an_earlier_value_is_written(tmp_path, gh, capsys, what) -> None:
        """An entry set to B, A, B, A, its text, title, priority, theme, or kind across the nit line,
        reaches GitHub each time: `entries` reads what was approved, on an open issue labelled and
        titled to match."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _bodied())
        pair = _IDEA_AS.get(what) or _NIT_AS[what]
        ident = sdlc.parse_entries(pair[1])[0]["id"]
        for step, text in enumerate(pair * 2):
            code, report = _commit(root, capsys, _edit(root, f"Update {ident}\n\n{text}"))
            assert code == 0, (step, report)
            want = sdlc.parse_entries(text)[0]
            got = {e["id"]: e for e in sdlc.inbox_entries(root)}
            assert got[ident] == want, step
            seen = rg.view(rg.fresh(root))
            assert seen["entries"][ident]["text"] == text, step
            issue = _issues(gh())[seen["entries"][ident]["issue"]]
            assert issue["state"] == "OPEN", step
            if sdlc.entry_kind(want) == "nit":
                assert issue["title"] == f"Nits: {sdlc.entry_theme(want)}", step
            else:
                assert (issue["title"], _labels(issue)) == (want["title"], rg.labels_of(want)), step
                assert issue["body"] == rg.seed_body(ident, want), step
        assert rg.problems(root) == []


    @pytest.mark.parametrize("lag", [False, True])
    def test_a_stopped_return_to_an_earlier_value_reruns_once(
        tmp_path, gh, capsys, monkeypatch, lag
    ) -> None:
        """The idea set low, then high, then back to low under a new title: each of that last edit's
        writes (the comment, the labels, the title and body) in turn lands and loses its answer, and
        the rerun ends where one clean run does, sending no write that landed before it, even while
        GitHub's listing lags."""
        priming = [IDEA.replace("Priority: high", "Priority: low"), IDEA]
        last = priming[0].replace("Reopen drafts", "Reopen closed drafts")

        def primed(root: Path, state: Path) -> None:
            monkeypatch.setenv("FAKE_GH_STATE", str(state))
            _seeded(tmp_path, _bodied())
            (tmp_path / "gh.json").rename(state)
            for text in priming:
                assert _commit(root, capsys, _edit(root, f"Update 2026-12-01-1\n\n{text}"))[0] == 0

        clean = _repo(tmp_path / "clean")
        primed(clean, tmp_path / "clean.json")
        before = len(_writes(json.loads((tmp_path / "clean.json").read_text())))
        assert _commit(clean, capsys, _edit(clean, f"Update 2026-12-01-1\n\n{last}"))[0] == 0
        want = json.loads((tmp_path / "clean.json").read_text())
        total = len(_writes(want)) - before
        assert total == 3, _writes(want)[before:]
        for k in range(1, total + 1):
            root = _repo(tmp_path / f"run{k}")
            state = tmp_path / f"run{k}.json"
            primed(root, state)
            if lag:
                monkeypatch.setenv("FAKE_GH_LAG", "1")
            monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(before + k))
            assert _commit(root, capsys, _edit(root, f"Update 2026-12-01-1\n\n{last}"))[0] == 1, k
            landed = _writes(json.loads(state.read_text()))[before:]
            assert len(landed) == k, (k, landed)
            monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
            code, report = _commit(root, capsys, _edit(root, f"Update 2026-12-01-1\n\n{last}"))
            assert code == 0, (k, report)
            monkeypatch.delenv("FAKE_GH_LAG", raising=False)
            got = json.loads(state.read_text())
            again = _writes(got)[before + k :]
            assert not [w for w in again if w in landed[: k - 1]], (k, landed, again)
            if not lag:
                assert got["issues"] == want["issues"], k
                assert sorted(map(str, _writes(got))) == sorted(map(str, _writes(want))), k
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "715 or new_title or extra_call or keeps_its_words or earlier_value" -p no:randomly 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
            assert _commit(clean, capsys, _edit(clean, f"Update 2026-12-01-1\n\n{last}"))[0] == 0
            want = json.loads((tmp_path / "clean.json").read_text())
            total = len(_writes(want)) - before
    >       assert total == 3, _writes(want)[before:]
    E       AssertionError: [['api', '--method', 'PATCH', 'repos/{owner}/{repo}/issues/comments/1', '--input', '-']]
    E       assert 1 == 3

    tests/test_register_github.py:1851: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_a_new_title_or_kind_reaches_the_issue[title]
    FAILED tests/test_register_github.py::test_a_new_title_or_kind_reaches_the_issue[kind]
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[text]
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[title]
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[priority]
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[theme]
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[nit-theme]
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[kind]
    FAILED tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[False]
    FAILED tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[True]
    10 failed, 6 passed, 75 deselected in 2.00s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "earlier_value_is_written or new_title" -p no:randomly 2>&1 | grep -E "^E  |^tests.*Error|step" | head -40
Exit: 0
Stages: 1 0 0
Output:
            for step, text in enumerate(pair * 2):
                assert code == 0, (step, report)
                assert got[ident] == want, step
                assert seen["entries"][ident]["text"] == text, step
                assert issue["state"] == "OPEN", step
                    assert issue["title"] == f"Nits: {sdlc.entry_theme(want)}", step
    >               assert (issue["title"], _labels(issue)) == (want["title"], rg.labels_of(want)), step
    E               AssertionError: 0
    E               assert ('Reopen draf...heme:drafts'}) == ('Reopen clos...heme:drafts'})
    E
    E                 At index 0 diff: 'Reopen drafts' != 'Reopen closed drafts'
    E                 Use -v to get more diff
    tests/test_register_github.py:1822: AssertionError
            for step, text in enumerate(pair * 2):
                assert code == 0, (step, report)
    >           assert got[ident] == want, step
    E           AssertionError: 2
    E           assert {'id': '2026-... drafts', ...} == {'id': '2026-... drafts', ...}
    E
    E             Omitting 6 identical items, use -vv to show

### Call 16

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "new_title or earlier_value_is_written" -p no:randomly 2>&1 | grep -E "^E  .*(Assert|assert )|AssertionError: [0-9]" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'Reopen drafts' == 'Reopen closed drafts'
    E       AssertionError: assert '<!-- sdlc:se...ach change.\n' == '<!-- sdlc:se...ach change.\n'
    E           AssertionError: 2
    E           assert {'id': '2026-... drafts', ...} == {'id': '2026-... drafts', ...}
    E               AssertionError: 0
    E               assert ('Reopen draf...heme:drafts'}) == ('Reopen clos...heme:drafts'})
    E           AssertionError: 2
    E           assert {'id': '2026-... drafts', ...} == {'id': '2026-... drafts', ...}
    E           AssertionError: 2
    E           assert {'id': '2026-... drafts', ...} == {'id': '2026-... drafts', ...}
    E           AssertionError: 2
    E           assert {'id': '2026-...he docs', ...} == {'id': '2026-...he docs', ...}
    E           AssertionError: 2
    E           assert {'id': '2026-...he docs', ...} == {'id': '2026-...he docs', ...}

### Call 17

Command:
    grep -rn "def edit_holder" scripts/ tests/ | grep -v "trackers/github.py"
Exit: 0
Output:
    (Bash completed with no output)

### Call 18

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 79%]
    ...................                                                      [100%]
    91 passed in 32.60s

### Call 19

Command:
    cat >> tests/test_register_github.py <<'EOF'


    def test_a_set_back_to_an_old_value_is_no_rerun(tmp_path, gh, capsys) -> None:
        """A `Set` that changes nothing is refused, even when an earlier run sent that same `Set`:
        the entry has been edited since, so its record is no stopped run's to resume."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _bodied())
        low = IDEA.replace("Priority: high", "Priority: low")
        for edit in ("Set 2026-12-01-1 Priority: low\n", "Update 2026-12-01-1\n\n" + IDEA,
                     "Update 2026-12-01-1\n\n" + low):  # fmt: skip
            assert _commit(root, capsys, _edit(root, edit))[0] == 0, edit
        writes = len(_writes(gh()))
        code, report = _commit(root, capsys, _edit(root, "Set 2026-12-01-1 Priority: low\n"))
        assert code == 1 and any("changes nothing" in r for r in report["refusals"]), report
        assert len(_writes(gh())) == writes
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -k old_value_is_no_rerun 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 91 deselected in 0.31s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -k old_value_is_no_rerun 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'commit': None, 'entries': [{'action': 'Update', 'id': '2026-12-01-1'}], 'refusals': [], 'done': ['issues'], ...}
    E       assert (0 == 1)
    1 failed, 91 deselected in 0.19s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "earlier_value or old_value or new_title or extra_call or keeps_its_words" 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[text]
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[title]
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[theme]
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[priority]
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[nit-theme]
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[kind]
    FAILED tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[False]
    FAILED tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[True]
    FAILED tests/test_register_github.py::test_a_set_back_to_an_old_value_is_no_rerun
    9 failed, 8 passed in 1.24s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "earlier_value" 2>&1 | grep -E "^FAILED|^E  .*AssertionError|passed|failed"
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[nit-theme]
    FAILED tests/test_register_github.py::test_an_edit_back_to_an_earlier_value_is_written[kind]
    2 failed, 6 passed in 1.13s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -k "earlier_value and (nit-theme or kind)" 2>&1 | grep -E "^E  " | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           KeyError: '2026-12-01-3'
    E           KeyError: '2026-12-01-3'

### Call 24

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -k "earlier_value and (nit-theme or kind)" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: 2
    E           assert None == {'id': '2026-12-01-3', 'date': '2026-12-01', 'status': 'nit', 'title': 'Name the drafts folder in the docs', ...}
    E            +  where None = <built-in method get of dict object at 0x10b9ec300>('2026-12-01-3')
    E            +    where <built-in method get of dict object at 0x10b9ec300> = {'2026-12-01-1': {'id': '2026-12-01-1', 'date': '2026-12-01', 'status': 'idea', 'title': 'Reopen drafts', ...}, '2026-...-12-01-4': {'id': '2026-12-01-4', 'date':
    E           AssertionError: 2
    E           assert None == {'id': '2026-12-01-3', 'date': '2026-12-01', 'status': 'idea', 'title': 'Name the drafts folder in the docs', ...}
    E            +  where None = <built-in method get of dict object at 0x10b4278c0>('2026-12-01-3')
    E            +    where <built-in method get of dict object at 0x10b4278c0> = {'2026-12-01-1': {'id': '2026-12-01-1', 'date': '2026-12-01', 'status': 'idea', 'title': 'Reopen drafts', ...}, '2026-...-12-01-4': {'id': '2026-12-01-4', 'date':

### Call 25

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "new_title" 2>&1 | grep -E "^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert 'Reopen drafts' == 'Reopen closed drafts'
    E       AssertionError: assert '<!-- sdlc:se...ach change.\n' == '<!-- sdlc:se...ach change.\n'
    2 failed in 0.34s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "keeps_its_words" 2>&1 | grep -E "^FAILED|^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert ('Pinned draf...ch change.\n') == ('pinned draf...e, reload.\n')
    FAILED tests/test_register_github.py::test_an_issue_someone_filed_keeps_its_words[another machine's-dropped]
    1 failed, 4 passed in 0.49s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "keeps_its_words" 2>&1 | grep -E "^FAILED|^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert ('Reopen clos...ch change.\n') == ('Reopen draf...ch change.\n')
    FAILED tests/test_register_github.py::test_a_change_s_issue_keeps_its_words
    1 failed, 4 passed in 0.49s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "issue_line_is_gone" 2>&1 | grep -E "^FAILED|^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert ('Pinned draf...ch change.\n') == ('pinned draf...e, reload.\n')
    FAILED tests/test_register_github.py::test_a_filed_issue_keeps_its_words_once_its_issue_line_is_gone[another machine's]
    1 failed, 1 passed in 0.53s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Stages: 0 0
Output:
    94 passed in 35.47s

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    old = '''@pytest.mark.parametrize("record", ["here", "another machine's"])
    def test_a_filed_issue_keeps_its_words_once_its_issue_line_is_gone(
        tmp_path, gh, capsys, record
    ) -> None:
        """An idea held on the issue someone filed, its `Issue:` line dropped by one edit, keeps the
        issue's title and body through a later retitle: by the `adopt:` record where it was made, and
        by the body, which holds no marker of the plugin's, where it wasn't."""
        root = _repo(tmp_path)
        _seeded(tmp_path, [*_holders(), _filed()])
    '''
    new = '''@pytest.mark.parametrize("record", ["here", "another machine's", "here, a marker planted"])
    def test_a_filed_issue_keeps_its_words_once_its_issue_line_is_gone(
        tmp_path, gh, capsys, record
    ) -> None:
        """An idea held on the issue someone filed, its `Issue:` line dropped by one edit, keeps the
        issue's title and body through a later retitle: by the `adopt:` record where it was made, even
        once its filer planted the seed's marker in the body, and by the body, which holds no marker of
        the plugin's, where it wasn't."""
        root = _repo(tmp_path)
        body = FILED_BODY
        if record.endswith("planted"):
            body = "<!-- sdlc:seed:2026-12-02-1 -->\\n" + FILED_BODY
        _seeded(tmp_path, [*_holders(), _filed(body=body)])
    '''
    assert old in s
    s = s.replace(old, new)
    old2 = '''    for text in (dropped, edited):
            code, report = _commit(root, capsys, _edit(root, "Update 2026-12-02-1\\n\\n" + text))
            assert code == 0, report
        issue = _issues(gh())[10]
        assert (issue["title"], issue["body"]) == ("pinned drafts gone??", FILED_BODY)
    '''
    new2 = '''    for text in (dropped, edited):
            code, report = _commit(root, capsys, _edit(root, "Update 2026-12-02-1\\n\\n" + text))
            assert code == 0, report
        issue = _issues(gh())[10]
        assert (issue["title"], issue["body"]) == ("pinned drafts gone??", body)
    '''
    assert old2 in s
    s = s.replace(old2, new2)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "issue_line_is_gone" 2>&1 | grep -E "^FAILED|^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert ('Pinned draf...ch change.\n') == ('pinned draf...e, reload.\n')
    FAILED tests/test_register_github.py::test_a_filed_issue_keeps_its_words_once_its_issue_line_is_gone[here, a marker planted]
    1 failed, 2 passed in 1.00s

### Call 31

Command:
    cat > /tmp/dbg715.py <<'EOF'
    import json
    import test_register_github as t
    def test_dbg(tmp_path, gh, capsys):
        root = t._repo(tmp_path)
        body = "<!-- sdlc:seed:2026-12-02-1 -->\n" + t.FILED_BODY
        t._seeded(tmp_path, [*t._holders(), t._filed(body=body)])
        print(t._commit(root, capsys, t._edit(root, t.FILED_BUG)))
        with capsys.disabled():
            print(json.dumps(t.sdlc.register_github.sends(root), indent=1))
            print([c for c in t._writes(gh())])
    EOF
    cp /tmp/dbg715.py tests/test_dbg715.py && uv run --group dev pytest -q tests/test_dbg715.py -p no:randomly -s 2>&1 | head -40; rm tests/test_dbg715.py
Exit: 0
Output:
    {
     "file:2026-12-02-1:c37210e003ec": {
      "state": "done"
     },
     "adopt:2026-12-02-1:10": {
      "state": "done",
      "number": 10
     },
     "post:2026-12-02-1:c37210e003ec": {
      "state": "done",
      "number": 10,
      "comment": 1101,
      "url": "https://github.com/o/r/issues/10#issuecomment-1101"
     }
    }
    [['issue', 'edit', '10', '--add-label', 'priority:high', '--add-label', 'sdlc:bug'], ['issue', 'comment', '10', '--body-file', '-']]
    (0, {'commit': None, 'entries': [{'action': 'File', 'id': '2026-12-02-1'}], 'refusals': [], 'done': ['issues'], 'triaged': [], 'issues': [{'id': '2026-12-02-1', 'action': 'File', 'issue': 10, 'url': 'https://github.com/o/r/issues/10'}]})
    .
    1 passed in 0.11s

### Call 32

Command:
    cat > tests/test_dbg715.py <<'EOF'
    import json
    import test_register_github as t
    def test_dbg(tmp_path, gh, capsys):
        root = t._repo(tmp_path)
        body = "<!-- sdlc:seed:2026-12-02-1 -->\n" + t.FILED_BODY
        t._seeded(tmp_path, [*t._holders(), t._filed(body=body)])
        t._commit(root, capsys, t._edit(root, t.FILED_BUG))
        dropped = t.FILED_BUG.replace("Issue: #10\n", "")
        edited = dropped.replace("Pinned drafts vanish", "Pinned drafts are lost")
        for text in (dropped, edited):
            r = t._commit(root, capsys, t._edit(root, "Update 2026-12-02-1\n\n" + text))
            with capsys.disabled():
                print(r)
                print(list(t.sdlc.register_github.sends(root)))
                print(t._writes(gh())[-3:])
    EOF
    uv run --group dev pytest -q tests/test_dbg715.py -p no:randomly -s 2>&1 | head -40; rm tests/test_dbg715.py
Exit: 0
Output:
    (0, {'commit': None, 'entries': [{'action': 'Update', 'id': '2026-12-02-1'}], 'refusals': [], 'done': ['issues'], 'triaged': [], 'issues': [{'id': '2026-12-02-1', 'action': 'Update', 'issue': 10, 'url': 'https://github.com/o/r/issues/10'}]}
    ['file:2026-12-02-1:c37210e003ec', 'adopt:2026-12-02-1:10', 'post:2026-12-02-1:c37210e003ec', 'update:2026-12-02-1:7982da6c296e', 'edit:2026-12-02-1:4b07135890c6']
    [['issue', 'edit', '10', '--add-label', 'priority:high', '--add-label', 'sdlc:bug'], ['issue', 'comment', '10', '--body-file', '-'], ['api', '--method', 'PATCH', 'repos/{owner}/{repo}/issues/comments/1101', '--input', '-']]
    (0, {'commit': None, 'entries': [{'action': 'Update', 'id': '2026-12-02-1'}], 'refusals': [], 'done': ['issues'], 'triaged': [], 'issues': [{'id': '2026-12-02-1', 'action': 'Update', 'issue': 10, 'url': 'https://github.com/o/r/issues/10'}]}
    ['file:2026-12-02-1:c37210e003ec', 'adopt:2026-12-02-1:10', 'post:2026-12-02-1:c37210e003ec', 'update:2026-12-02-1:25f741e3759e', 'edit:2026-12-02-1:5f42d581a289']
    [['issue', 'comment', '10', '--body-file', '-'], ['api', '--method', 'PATCH', 'repos/{owner}/{repo}/issues/comments/1101', '--input', '-'], ['api', '--method', 'PATCH', 'repos/{owner}/{repo}/issues/comments/1101', '--input', '-']]
    .
    1 passed in 0.15s

### Call 33

Command:
    grep -n 'if record != "here":' tests/test_register_github.py
Exit: 0
Output:
    1755:    if record != "here":
    1784:    if record != "here":

### Call 34

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "issue_line_is_gone" 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Stages: 0 0
Output:
    3 passed in 0.47s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "keeps_its_words or issue_line_is_gone" 2>&1 | grep -E "^FAILED|^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert ('Pinned draf...ch change.\n') == ('pinned draf...e, reload.\n')
    FAILED tests/test_register_github.py::test_a_filed_issue_keeps_its_words_once_its_issue_line_is_gone[here, a marker planted]
    1 failed, 7 passed in 0.58s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "keeps_its_words or issue_line_is_gone" 2>&1 | grep -E "^FAILED|^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert ('Pinned draf...ch change.\n') == ('pinned draf...e, reload.\n')
    FAILED tests/test_register_github.py::test_a_filed_issue_keeps_its_words_once_its_issue_line_is_gone[another machine's]
    1 failed, 7 passed in 0.53s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "extra_call" 2>&1 | grep -E "^FAILED|^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: [['api', '--method', 'PATCH', 'repos/{owner}/{repo}/issues/comments/1', '--input', '-'], ['issue', 'edit', '1', '--add-label', 'priority:low', '--remove-label', ...], ['issue', 'edit', '1', '--title', 'Reopen drafts'
    E       assert 3 == 2
    FAILED tests/test_register_github.py::test_an_edit_keeping_title_and_kind_makes_no_extra_call
    1 failed in 0.32s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "stopped_return" 2>&1 | grep -E "^FAILED|^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E               AssertionError: 3
    E               assert ["['api', '--...:high']", ...] == ["['api', '--...:high']", ...]
    FAILED tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[False]
    1 failed, 1 passed in 0.84s

### Call 39

Command:
    grep -n "def retitle" -A24 scripts/register_github.py
Exit: 0
Output:
    793-        this seed's marker: once an edit drops its `Issue:` line, that is all another machine has
    794-        to tell a filed issue by, and the body only ever stops a write."""
    795-        have = self.view["issues"].get(number) or {}
    796-        said = SEED_RE.search(have.get("body") or "")
    797-        if (CHANGE_LABEL in (have.get("labels") or []) or number in adopting(self.home)
    798-                or any(e and filed_from_itself(e, number) for e in (was, entry))
    799-                or not said or said.group(1) != ident):  # fmt: skip
    800-            return None
    801-        title, body = entry["title"].strip(), seed_body(ident, entry)
    802-        same = lambda a, b: a.replace("\r\n", "\n").strip() == b.strip()  # noqa: E731
    803-        why = self.tracker.edit_holder(number, body=body, title=title)
    804-        if not why and have:
    805-            have.update(title=title, body=body)
    806-        return why
    807-
    808-    def close(self, number: int, reason: str) -> str | None:
    809-        _, why = self.once(f"close:{number}",
    810-                           lambda: (None, self.tracker.close_holder(number, reason)))  # fmt: skip
    811-        if not why:
    812-            _forget_holder(self.home, number)

### Call 40

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "stopped_return" 2>&1 | grep -E "^FAILED|^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 0 0
Output:
    2 passed in 0.76s

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    reps = [
    ('''    """The idea set low, then high, then back to low under a new title: each of that last edit's
        writes (the comment, the labels, the title and body) in turn lands and loses its answer, and
        the rerun ends where one clean run does, sending no write that landed before it, even while
        GitHub's listing lags."""
        priming = [IDEA.replace("Priority: high", "Priority: low"), IDEA]
        last = priming[0].replace("Reopen drafts", "Reopen closed drafts")
    ''',
    '''    """The idea set low, then high, then back to low under a new title, beside the bug retitled:
        each of that last edit's writes (the comments, the labels, the titles and bodies) in turn lands
        and loses its answer, and the rerun ends where one clean run does, sending no write that
        landed before it, even while GitHub's listing lags."""
        priming = [IDEA.replace("Priority: high", "Priority: low"), IDEA]
        last = priming[0].replace("Reopen drafts", "Reopen closed drafts")
        last += "\\nUpdate 2026-12-01-2\\n\\n" + BUG.replace("loses its title", "drops its title")
    '''),
    ('''    assert total == 3, _writes(want)[before:]''', '''    assert total == 5, _writes(want)[before:]'''),
    ]
    for a, b in reps:
        assert a in s, a
        s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "stopped_return" 2>&1 | grep -E "^FAILED|^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       assert 1 == 0
    E       assert 1 == 0
    FAILED tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[True]
    FAILED tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[False]
    2 failed in 0.49s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -k "stopped_return and False" 2>&1 | grep -E "^E  " | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       assert 1 == 0

### Call 43

Command:
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -k "stopped_return and False" 2>&1 | grep -B5 "assert 1 == 0" | head -20
Exit: 0
Stages: 1 0 0
Output:
            clean = _repo(tmp_path / "clean")
            primed(clean, tmp_path / "clean.json")
            before = len(_writes(json.loads((tmp_path / "clean.json").read_text())))
    >       assert _commit(clean, capsys, _edit(clean, f"Update 2026-12-01-1\n\n{last}"))[0] == 0
    E       assert 1 == 0

### Call 44

Command:
    cat > tests/test_dbg715.py <<'EOF'
    import test_register_github as t
    def test_dbg(tmp_path, gh, capsys):
        root = t._repo(tmp_path)
        t._seeded(tmp_path, t._bodied())
        last = t.IDEA + "\nUpdate 2026-12-01-2\n\n" + t.BUG.replace("loses its title", "drops its title")
        r = t._commit(root, capsys, t._edit(root, "Update 2026-12-01-1\n\n" + last))
        with capsys.disabled():
            print(r)
    EOF
    uv run --group dev pytest -q tests/test_dbg715.py -p no:randomly -s 2>&1 | head -5; rm tests/test_dbg715.py
Exit: 0
Output:
    (1, {'commit': None, 'entries': [], 'refusals': ["edit.md: line 9: 2026-12-01-1: `Update 2026-12-01-2` is this entry's text here, not an edit: move it above the first entry, or fence it", '2026-12-01-2 is already in the register: take a new
    .
    1 passed in 0.09s

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    a = '''    last += "\\nUpdate 2026-12-01-2\\n\\n" + BUG.replace("loses its title", "drops its title")
    '''
    b = '''    last = "Update 2026-12-01-1\\nUpdate 2026-12-01-2\\n\\n" + last + "\\n" + BUG.replace(
            "loses its title", "drops its title")  # fmt: skip
    '''
    assert a in s
    s = s.replace(a, b)
    n = s.count('_edit(clean, f"Update 2026-12-01-1\\n\\n{last}")') + s.count('_edit(root, f"Update 2026-12-01-1\\n\\n{last}")')
    assert n == 3, n
    s = s.replace('_edit(clean, f"Update 2026-12-01-1\\n\\n{last}")', '_edit(clean, last)')
    s = s.replace('_edit(root, f"Update 2026-12-01-1\\n\\n{last}")', '_edit(root, last)')
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "stopped_return" 2>&1 | grep -E "^FAILED|^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: [['api', '--method', 'PATCH', 'repos/{owner}/{repo}/issues/comments/1', '--input', '-'], ['issue', 'edit', '1', '--add...'2', '--title', 'Saving a draft drops its title', '--body-file', ...], ['issue', 'edit', '2', '
    E       assert 6 == 5
    E       AssertionError: [['api', '--method', 'PATCH', 'repos/{owner}/{repo}/issues/comments/1', '--input', '-'], ['issue', 'edit', '1', '--add...'2', '--title', 'Saving a draft drops its title', '--body-file', ...], ['issue', 'edit', '2', '
    E       assert 6 == 5
    FAILED tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[True]
    FAILED tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[False]
    2 failed in 0.47s

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    a = '''        "loses its title", "drops its title")  # fmt: skip
    '''
    b = '''        "loses its title", "drops its title").replace("After: 2026-12-01-1\\n", "")  # fmt: skip
    '''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 -k "stopped_return" 2>&1 | grep -E "^FAILED|^E  .*(Assert|assert )|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E           AssertionError: (4, [['api', '--method', 'PATCH', 'repos/{owner}/{repo}/issues/comments/1', '--input', '-'], ['issue', 'edit', '1', '-...comments/2', '--input', '-'], ['issue', 'edit', '2', '--title', 'Saving a draft drops its t
    E           assert not [['issue', 'edit', '1', '--title', 'Reopen closed drafts', '--body-file', ...]]
    FAILED tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[True]
    1 failed, 1 passed in 1.14s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_register_github.py tests/test_trackers.py tests/test_modules.py -p no:randomly -n 4 2>&1 | grep -E "^FAILED|passed|failed"; uv run --group dev ruff check scripts/register_github.py scripts/trackers/github.py tests/test_register_github.py; uv run --group dev ruff format --check scripts/register_github.py scripts/trackers/github.py tests/test_register_github.py; git status --short
Exit: 0
Output:
        |

    unformatted: File would be reformatted
        --> tests/test_register_github.py:1821:14
         |
    1820 |     "nit-theme": [NIT.replace("Theme: docs", "Theme: ui"), NIT],
         -     "kind": ["## [2026-12-01-3] [idea] Name the drafts folder in the docs\nTheme: docs\n\nWhere.\n",
         -              NIT],
    1821 +     "kind": [
    1822 +         "## [2026-12-01-3] [idea] Name the drafts folder in the docs\nTheme: docs\n\nWhere.\n",
    1823 +         NIT,
    1824 +     ],
    1825 | }
         |

    2 files would be reformatted, 1 file already formatted
     M scripts/register_github.py
     M scripts/trackers/github.py
     M tests/test_register_github.py
    ?? .sdlc/work/

### Call 48

Command:
    sed -n 466,500p scripts/register_github.py
Exit: 0
Output:
        gone = [k for k in held if k != key and k.count(":") == 2
                and k.split(":")[0] in SETS[kind] and k.split(":")[1] == target]  # fmt: skip
        if gone:
            _save(sdlc.main_root(home), REGISTER_SENDS, {k: v for k, v in held.items() if k not in gone})


    def _forget_holder(home: Path, number: int) -> None:
        """Forget each record that would hand back issue `number` as an entry's holder, now that it is
        closed: its `open:`, `open-nits:` or `adopt:` key, so an entry that comes back opens anew."""
        held = sends(home)
        gone = [k for k, v in held.items()
                if (k.startswith(("open:", "open-nits:")) and v.get("number") == number)
                or (k.startswith("adopt:") and k.rpartition(":")[2] == str(number))]  # fmt: skip
        if gone:
            _save(sdlc.main_root(home), REGISTER_SENDS, {k: v for k, v in held.items() if k not in gone})


    def _edit_keys(edits: dict) -> dict[str, str]:
        """Each id an edit names, to the key its own writes are recorded under: what it does, and a
        digest of the text it does it with, so the same edit given again reads as a rerun."""

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    old_s = '''def _supersede(home: Path, key: str) -> None:
        """Forget the records of every other value `key`'s write replaced (`SETS`), so a return to
        one is sent again; `key`'s own stays, so a rerun still skips it."""
        kind, target = (key.split(":") + ["", ""])[:2]
        if kind not in SETS or key.count(":") != 2:
            return
        held = sends(home)
        gone = [k for k in held if k != key and k.count(":") == 2
                and k.split(":")[0] in SETS[kind] and k.split(":")[1] == target]  # fmt: skip
        if gone:
            _save(sdlc.main_root(home), REGISTER_SENDS, {k: v for k, v in held.items() if k not in gone})


    def _forget_holder(home: Path, number: int) -> None:
        """Forget each record that would hand back issue `number` as an entry's holder, now that it is
        closed: its `open:`, `open-nits:` or `adopt:` key, so an entry that comes back opens anew."""
        held = sends(home)
        gone = [k for k, v in held.items()
                if (k.startswith(("open:", "open-nits:")) and v.get("number") == number)
                or (k.startswith("adopt:") and k.rpartition(":")[2] == str(number))]  # fmt: skip
        if gone:
            _save(sdlc.main_root(home), REGISTER_SENDS, {k: v for k, v in held.items() if k not in gone})
    '''
    new_s = '''def _forget(home: Path, gone) -> None:
        """Take each record `gone(key, record)` says off `REGISTER_SENDS`."""
        held = sends(home)
        kept = {k: v for k, v in held.items() if not gone(k, v)}
        if len(kept) < len(held):
            _save(sdlc.main_root(home), REGISTER_SENDS, kept)


    def _supersede(home: Path, key: str) -> None:
        """Forget the records of every other value `key`'s write replaced (`SETS`), so a return to
        one is sent again; `key`'s own stays, so a rerun still skips it."""
        kind, _, target = key.partition(":")
        target = target.rpartition(":")[0]
        if kind not in SETS or key.count(":") != 2:
            return
        _forget(home, lambda k, _: k != key and k.count(":") == 2
                and k.split(":")[0] in SETS[kind] and k.split(":")[1] == target)  # fmt: skip


    def _forget_holder(home: Path, number: int) -> None:
        """Forget each record that would hand back issue `number` as an entry's holder, now that it is
        closed: its `open:`, `open-nits:` or `adopt:` key, so an entry that comes back opens anew."""
        _forget(home, lambda k, v: (k.startswith(("open:", "open-nits:")) and v.get("number") == number)
                or (k.startswith("adopt:") and k.rpartition(":")[2] == str(number)))  # fmt: skip
    '''
    assert old_s in s
    s = s.replace(old_s, new_s)
    p.write_text(s, newline="\n")
    t = Path("tests/test_register_github.py")
    ts = t.read_text()
    a = '''    edited = {"title": IDEA.replace("Reopen drafts", "Reopen closed drafts"),
                  "kind": IDEA.replace("[idea]", "[bug]").replace("Priority:", "Severity: low\\nPriority:")
                  }[change]  # fmt: skip
    '''
    b = '''    bug = IDEA.replace("[idea]", "[bug]").replace("Priority:", "Severity: low\\nPriority:")
        edited = {"title": IDEA.replace("Reopen drafts", "Reopen closed drafts"), "kind": bug}[change]
    '''
    assert a in ts
    ts = ts.replace(a, b)
    t.write_text(ts, newline="\n")
    EOF
    uv run --group dev ruff format scripts/register_github.py scripts/trackers/github.py tests/test_register_github.py && uv run --group dev ruff check scripts/register_github.py scripts/trackers/github.py tests/test_register_github.py
Exit: 0
Output:
    1 file reformatted, 2 files left unchanged
    All checks passed!
    [This command modified 2 files you've previously read: tests/test_register_github.py, scripts/register_github.py. Call Read before editing.]

### Call 50

Command:
    git diff scripts/register_github.py | sed -n 1,80p; ls tests | grep -i track
Exit: 0
Output:
    +        title and kind, when either differs from the issue as read fresh. Never one whose words
    +        aren't the register's: a change's (`CHANGE_LABEL`), or one someone filed, by an `adopt:`
    +        record or its entry as it was or becomes (`filed_from_itself()`). Nor one whose body lacks
    +        this seed's marker: once an edit drops its `Issue:` line, that is all another machine has
    +        to tell a filed issue by, and the body only ever stops a write."""
    +        have = self.view["issues"].get(number) or {}
    +        said = SEED_RE.search(have.get("body") or "")
    +        if (CHANGE_LABEL in (have.get("labels") or []) or number in adopting(self.home)
    +                or any(e and filed_from_itself(e, number) for e in (was, entry))
    +                or not said or said.group(1) != ident):  # fmt: skip
    +            return None
    +        title, body = entry["title"].strip(), seed_body(ident, entry)
    +        same = lambda a, b: a.replace("\r\n", "\n").strip() == b.strip()  # noqa: E731
    +        if same(have.get("title") or "", title) and same(have.get("body") or "", body):
    +            return None
    +        _, why = self.once(
    +            f"title:{number}:{_digest(title, body)}",
    +            lambda: (None, self.tracker.edit_holder(number, body=body, title=title)),
    +        )
    +        if not why and have:

### Call 51

Command:
    git grep -n "edit_holder" -- docs README.md plugins scripts | grep -v "self.tracker\|tracker.edit_holder\|def edit_holder"; git grep -n -i "rewritten at each\|its labels follow\|labels following\|REGISTER_SENDS\|sends.json\|written twice\|nothing twice" -- docs README.md | head -20
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:634:  `edit_holder(number, add, remove, body)`, `block(number, on)` and `close_holder(number,
    docs/CONTRIBUTING.md:577:| `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry
    docs/REFERENCE.md:1363:holds with other text; a rerun files nothing twice. `ship` refuses while the register has
    docs/REFERENCE.md:1518:Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    docs/REFERENCE.md:1519:and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    docs/REFERENCE.md:1537:part way commits nothing, and a rerun on the same yes files nothing twice. It refuses, before

### Call 52

Command:
    sed -n 625,645p docs/CONTRIBUTING.md; echo ----; sed -n 1490,1530p docs/REFERENCE.md
Exit: 0
Output:
    nit). Ids are still `YYYY-MM-DD-N`, the next one counted over every comment GitHub holds, a retired
    or closed one's included; an id a teammate filed at the same moment is renamed to the next free
    one, and the report's `renamed` says so. Close files and retires a change's entries on GitHub in
    its `Close` step, which then holds no register path, and `/sdlc:intent <id>` (or the factory's
    `open-seed`) passes `new --seed <id>`, so an idea's or a bug's own issue becomes the change's,
    numbering it; a change dropped from one gives the issue back, open, as the seed.

    Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers that
    only show read GitHub again at most every five minutes, and the board never asks, showing the copy
    as `status` last read it. Offline, `status` says how old the copy it shows is and why GitHub
    couldn't be reached, a write refuses, writing nothing, and `next-entry` gives no id. The
    issues filed this way are the register's, never intake's: triage passes over every one. When the
    base branch's `.sdlc/work/inbox.md` still holds entries, `status` and `vet` say how many and the
    way on, a move: set `backend` back to `"file"` there, then run `/sdlc:setup register`. They are
    never read as the register.

    **Moving a register to GitHub issues: `/sdlc:setup register`.** A repo whose register is the file
    moves it with one yes. The question's preview names the repo the issues go on and lists every

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    a = '''issue itself instead: labelled first, then its entry posted, so no second issue is opened. An edit
    edits the comment in place; retiring marks it retired, takes the
    seed label off for `sdlc:retired`, and closes an idea's or a bug's issue (a theme's once it holds no
    nit).'''
    b = '''issue itself instead: labelled first, then its entry posted, so no second issue is opened. An edit
    edits the comment in place, and the labels follow; an idea or a bug left under another title or
    kind has its issue's title and summary rewritten too, but on an issue someone filed or a change
    has taken, whose words are theirs. Retiring marks the comment retired, takes the
    seed label off for `sdlc:retired`, and closes an idea's or a bug's issue (a theme's once it holds no
    nit).'''
    assert a in s
    s = s.replace(a, b)
    a2 = '''and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A'''
    b2 = '''and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    value an edit replaced is no longer recorded as sent, so setting an entry back to it writes it again.
    A'''
    assert a2 in s
    s = s.replace(a2, b2)
    p.write_text(s, newline="\n")
    c = Path("docs/CONTRIBUTING.md")
    cs = c.read_text()
    a3 = '''  `edit_holder(number, add, remove, body)`, `block(number, on)` and `close_holder(number,
      reason)`: each one write,'''
    b3 = '''  `edit_holder(number, add, remove, body, title)`, `block(number, on)` and `close_holder(number,
      reason)`: each one write, `edit_holder` setting the body and the title only when each is given,'''
    assert a3 in cs
    cs = cs.replace(a3, b3)
    c.write_text(cs, newline="\n")
    EOF
    git diff docs/
Exit: 0
Output:
    @@ -1506,7 +1506,9 @@ factory's readers. Filing an idea or a bug opens its issue; a nit goes on its th
     opened if there is none. An idea or a bug whose `Issue:` line's first issue someone filed (open,
     carrying none of the register's labels, `sdlc` or `landed`, and holding no entry) is held on that
     issue itself instead: labelled first, then its entry posted, so no second issue is opened. An edit
    -edits the comment in place; retiring marks it retired, takes the
    +edits the comment in place, and the labels follow; an idea or a bug left under another title or
    +kind has its issue's title and summary rewritten too, but on an issue someone filed or a change
    +has taken, whose words are theirs. Retiring marks the comment retired, takes the
     seed label off for `sdlc:retired`, and closes an idea's or a bug's issue (a theme's once it holds no
     nit). Ids are still `YYYY-MM-DD-N`, the next one counted over every comment GitHub holds, a retired
     or closed one's included; an id a teammate filed at the same moment is renamed to the next free
    @@ -1517,6 +1519,8 @@ numbering it; a change dropped from one gives the issue back, open, as the seed.

     Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
     and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    +value an edit replaced is no longer recorded as sent, so setting an entry back to it writes it again.
    +A
     reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers that
     only show read GitHub again at most every five minutes, and the board never asks, showing the copy
     as `status` last read it. Offline, `status` says how old the copy it shows is and why GitHub

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    c = Path("docs/CONTRIBUTING.md")
    cs = c.read_text()
    a = '''  `edit_holder(number, add, remove, body, title)`, `block(number, on)` and `close_holder(number,
      reason)`: each one write, `edit_holder` setting the body and the title only when each is given, `post` giving the new comment's id and URL, each why it failed or None;
    '''
    b = '''  `edit_holder(number, add, remove, body, title)`, `block(number, on)` and `close_holder(number,
      reason)`: each one write, `edit_holder` setting the body and the title only when each is given,
      `post` giving the new comment's id and URL, each why it failed or None;
    '''
    assert a in cs; c.write_text(cs.replace(a, b), newline="\n")
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    a = '''and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    value an edit replaced is no longer recorded as sent, so setting an entry back to it writes it again.
    A
    reading is cached'''
    b = '''and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    value an edit replaced is no longer recorded as sent, so setting an entry back to it writes it
    again. A reading is cached'''
    assert a in s; p.write_text(s.replace(a, b), newline="\n")
    EOF
    sed -n 1519,1524p docs/REFERENCE.md
Exit: 0
Output:
    Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    value an edit replaced is no longer recorded as sent, so setting an entry back to it writes it
    again. A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers that
    only show read GitHub again at most every five minutes, and the board never asks, showing the copy

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    a = '''again. A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers that
    only show read GitHub again at most every five minutes, and the board never asks, showing the copy
    '''
    b = '''again. A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other
    readers that only show read GitHub again at most every five minutes, and the board never asks,
    showing the copy
    '''
    assert a in s; s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    sed -n 1519,1530p docs/REFERENCE.md
Exit: 0
Output:
    Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    value an edit replaced is no longer recorded as sent, so setting an entry back to it writes it
    again. A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other
    readers that only show read GitHub again at most every five minutes, and the board never asks,
    showing the copy
    as `status` last read it. Offline, `status` says how old the copy it shows is and why GitHub
    couldn't be reached, a write refuses, writing nothing, and `next-entry` gives no id. The
    issues filed this way are the register's, never intake's: triage passes over every one. When the
    base branch's `.sdlc/work/inbox.md` still holds entries, `status` and `vet` say how many and the
    way on, a move: set `backend` back to `"file"` there, then run `/sdlc:setup register`. They are

### Call 56

Command:
    sed -n 41,56p scripts/register_github.py | awk '{ if (length($0) > 100) print "LONG: " $0; else print }'
Exit: 0
Stages: 0 0
Output:
    - `write(home, plan)`: the GitHub writes that make `before` into `after`, each keyed in
      `REGISTER_SENDS`, `sdlc-register-sends.json` in the git common dir, written only behind a yes
      (`sending` before the call, `done` after), so a rerun writes nothing twice: one `done` is
      skipped, even while GitHub's listing lags it, and one left `sending` is sent again unless
      `plan()`'s fresh read shows it landed, which each step reads before it writes (587). A write
      that sets a value forgets, once `done`, the records of the values it replaced (`SETS`), and a
      holder closed forgets the records that would hand it back, so an entry set back to an earlier
      value is sent again (715). An update leaving an idea or a bug under another title or kind
    LONG:   rewrites its own issue's title and body (`_Run.retitle()`), never a filer's or a change's. A caller
      may name, by id, why each retired entry went: `plan["reasons"]` (a `RETIRE_REASONS` word,
      closed as not planned) or `plan["taken"]` (the change's issue number, closed as completed). It
      sets `plan["issues"]`, what it wrote with each URL, `plan["unlinked"]`, each "blocked by" link
      it couldn't set, and `plan["renamed"]`, R9's; with `plan["keep_ids"]`, a register move's (589),
      it renames nothing and stops at such an id, naming both comments. `undo` does nothing: a filed
      issue isn't unfiled.
    - `files(plan)`: always `{}`: no commit holds a register.

### Call 57

Command:
    sed -n 51,58p scripts/register_github.py
Exit: 0
Output:
      closed as not planned) or `plan["taken"]` (the change's issue number, closed as completed). It
      sets `plan["issues"]`, what it wrote with each URL, `plan["unlinked"]`, each "blocked by" link
      it couldn't set, and `plan["renamed"]`, R9's; with `plan["keep_ids"]`, a register move's (589),
      it renames nothing and stops at such an id, naming both comments. `undo` does nothing: a filed
      issue isn't unfiled.
    - `files(plan)`: always `{}`: no commit holds a register.

    A register moved here from its file (589) asks two more: `move_plan(home, text, retiring)`, what

### Call 58

Command:
    grep -n "def _update" -A6 scripts/register_github.py; uv run --group dev ruff check . -q && uv run --group dev ruff format --check -q . && echo LINT-OK; uv run --group dev pytest -q tests/test_register_github.py -p no:randomly -n 4 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    871:def _update(run: _Run, ident: str, entry: dict, was: dict | None, text: str,
    872-            touched: set[int]) -> str | None:  # fmt: skip
    873-    """Edit an entry's comment in place, its holder's labels following, and an idea's or a bug's
    874-    own issue's title and body (`_Run.retitle()`). A nit whose theme changed,
    875-    and an entry retagged into or out of `[nit]`, moves to the holder it now belongs on, marked
    876-    moved on the old one, and a seed's own issue it leaves, holding nothing now, is closed."""
    877-    found = run.view["entries"].get(ident)
    LINT-OK
    .......................                                                  [100%]
    95 passed in 43.67s

### Call 59

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 715 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 49.536 tests/test_land_direct_train.py
    remote-gate-time 4.288 tests/test_metrics.py
    remote-gate-time 23.248 tests/test_proposal_lifecycle.py
    remote-gate-time 1.351 tests/test_records_ledger.py
    remote-gate-time 6.304 tests/test_register_move.py
    remote-gate-time 6.507 tests/test_registry.py
    remote-gate-time 8.805 tests/test_release_lifecycle.py
    remote-gate-time 127.541 tests/test_retro.py
    remote-gate-time 23.396 tests/test_round_gate.py
    remote-gate-time 0.139 tests/test_run_records.py
    remote-gate-time 1.637 tests/test_short_questions.py
    remote-gate-time 0.441 tests/test_spawn_git.py
    remote-gate-time 2.952 tests/test_stalled.py
    remote-gate-time 7.302 tests/test_supervisor.py
    remote-gate-time 4.525 tests/test_unrun.py
    remote-gate-time 1.243 tests/test_upstream.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_register_move.py::test_a_proposed_move_follows_the_register_on_its_base - KeyError: 'Reopen drafts'
    Remote gate red (red at gate (3): pytest): run 52747349485

### Call 60

Command:
    uv run --group dev pytest -q tests/test_register_move.py -p no:randomly -k proposed_move_follows 2>&1 | grep -E "^E |test_register_move.py:[0-9]+" | head; grep -n "def test_a_proposed_move_follows_the_register_on_its_base" -A50 tests/test_register_move.py | grep -n "Reopen drafts"
Exit: 0
Stages: 0 0
Output:
    E       KeyError: 'Reopen drafts'
    tests/test_register_move.py:563: KeyError
    9:551-    text = rg.FILE_TEXT.replace("Reopen drafts", "Reopen a closed draft").replace(rg.BUG + "\n", "")
    21:563-    assert "Reopen a closed draft" in issues["Reopen drafts"]["comments"][0]["body"]

### Call 61

Command:
    sed -n 540,570p tests/test_register_move.py
Exit: 0
Output:
        text = rg.FILE_TEXT.replace("Reopen drafts", "Reopen a closed draft").replace(rg.BUG + "\n", "")
        theirs = rec._theirs(tmp_path, remote, {REGISTER: f"{text}\n{new}"}, "Theirs")
        rg._git(root, "fetch", "-q", "origin")
        shown = _check(root, capsys)
        assert shown["state"] == "stale" and shown["approves"] != key, shown
        actions = {e["id"]: e["action"] for e in shown["entries"]}
        assert actions == {IDS[0]: "update", IDS[1]: "retire", IDS[2]: "filed", IDS[3]: "filed",
                           "2026-12-03-1": "file"}  # fmt: skip
        code, out = _move(root, capsys, approved=shown["approves"])
        assert code == 0 and out["state"] == "proposed", out
        issues = {i["title"]: i for i in fake()["issues"]}
        assert "Archive old drafts" in issues
        assert "Reopen a closed draft" in issues["Reopen drafts"]["comments"][0]["body"]
        gone = issues["Saving a draft loses its title"]
        assert gone["state"] == "CLOSED" and gone["reason"] == "not planned"
        assert theirs[:7] in gone["comments"][0]["body"]
        seen = sdlc.register_github.view(sdlc.register_github.fresh(root))["entries"]
        assert sorted(seen) == [IDS[0], IDS[2], IDS[3], "2026-12-03-1"]
        commit = rg._git(remote, "rev-parse", f"refs/heads/{_record(root)['branch']}")
        said = rg._git(remote, "log", "-1", "--format=%s%x00%P", commit)

### Call 62

Command:
    uv run --group dev pytest -q tests/test_register_move.py -p no:randomly -n 4 2>&1 | tail -2; git grep -n '"Reopen drafts"\]' tests/ | head
Exit: 0
Stages: 141 0
Output:
    ...................................                                      [100%]
    35 passed in 2.62s
    tests/test_board.py:5525:        ("docs", "2026-11-03-1", ["Reopen drafts"])
    tests/test_board.py:8432:    assert [g["title"] for g in got] == ["Reopen drafts", "Reopen drafts"]
    tests/test_next_up.py:130:        "Share drafts": ["Reopen drafts"],
    tests/test_next_up.py:189:    assert [i["title"] for i in _next(root)["items"]] == ["Reopen drafts"]
    tests/test_next_up.py:452:    assert got["Reopen drafts"] == "high" and got["Sync drafts"] == "med"
    tests/test_register_github.py:285:    assert _labels(issues["Reopen drafts"]) == {"sdlc:idea", "theme:drafts", "priority:high"}
    tests/test_register_github.py:288:    assert "<!-- sdlc:seed:2026-12-01-1 -->" in issues["Reopen drafts"]["body"]
    tests/test_register_github.py:289:    [entry] = issues["Reopen drafts"]["comments"]
    tests/test_register_github.py:293:    assert bug["blockedBy"] == [issues["Reopen drafts"]["number"]]
    tests/test_register_move.py:271:    assert issues["Reopen drafts"]["body"].startswith(f"<!-- sdlc:seed:{IDS[0]} -->")

### Call 63

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 715 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 64

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 715 2>&1 | tail -3; git status --short; git diff --stat
Exit: 0
Output:
    715-register-edits-reach-their-issue: this code already passed an earlier check (2026-12-30T12:24:28Z), which the round's snapshot takes as its gate; nothing ran
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M scripts/register_github.py
     M scripts/trackers/github.py
     M tests/test_register_github.py
     M tests/test_register_move.py
    ?? .sdlc/work/
     docs/CONTRIBUTING.md          |   5 +-
     docs/REFERENCE.md             |  13 ++-
     scripts/register_github.py    |  81 ++++++++++++++--
     scripts/trackers/github.py    |   7 +-
     tests/test_register_github.py | 219 ++++++++++++++++++++++++++++++++++++++++++
     tests/test_register_move.py   |   3 +-
     6 files changed, 312 insertions(+), 16 deletions(-)

