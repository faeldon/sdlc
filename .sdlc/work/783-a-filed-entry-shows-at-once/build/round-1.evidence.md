# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 952964f4-3153-4940-8498-699d92866fc5
Task: build

### Call 1

Command:
    ls .sdlc/work/783-a-filed-entry-shows-at-once && cat .sdlc/work/783-a-filed-entry-shows-at-once/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Affected

    - **Area:** the register on GitHub issues
    - **Files & components:** `scripts/register_github.py`, `tests/test_register_github.py`,
      `docs/REFERENCE.md`
    - **Downstream:** hosts whose register is on GitHub issues: one more GitHub read per issue just written
    - **Contracts:** a write with no WAIT, state like the main lock (`REGISTER_CACHE`'s own); core never
      calls `gh`; the tracker never reads `.sdlc/`

    ## Constraints

    - No new file, config key or command.
    - The board's readings still never ask GitHub.
    - A copy written by an older version is still read, and an older version still reads the new one.

    ## Open questions
    ?? .sdlc/work/
    7c957bc1 Close 753-a-change-worktree-is-locked
    62c7cc15 A change's worktree is locked against a cleanup, and three small guards read what they should
    4b5ca114 Close 779-landing-recommends-a-way

### Call 2

Command:
    wc -l scripts/register_github.py tests/test_register_github.py && sed -n 1,140p scripts/register_github.py
Exit: 0
Output:
    ANY_MARK_RE = re.compile(r"<!-- sdlc:(?:entry|retired|moved):(\d{4}-\d{2}-\d{2}-\d+) -->")
    SEED_RE = re.compile(r"<!-- sdlc:seed:(\d{4}-\d{2}-\d{2}-\d+) -->")
    NITS_RE = re.compile(r"<!-- sdlc:nits:([^\n]*?) -->")
    # How many board readings are under way (`copy_only()`), each reading only the copy.
    _COPY_ONLY = [0]
    _COPY_LOCK = threading.Lock()


    @contextmanager
    def copy_only():
        """Readers inside it read only the copy and ask GitHub nothing, as the board's do (R10).
        Counted, so the board's threads overlap and one reading ending leaves another's alone, and
        nothing outlives the `with`, an exception included."""
        with _COPY_LOCK:
            _COPY_ONLY[0] += 1
        try:
            yield
        finally:
            with _COPY_LOCK:
                _COPY_ONLY[0] -= 1

### Call 3

Command:
    grep -n "REGISTER_CACHE\|def \|_save\|_cache\|issue(" scripts/register_github.py | head -150
Exit: 0
Stages: 0 0
Output:
    1472:def filed_by_someone(root: Path, number: int) -> bool | None:
    1491:def _given_body(body: str, ident: str, entry: dict) -> str:
    1501:def return_body(root: Path, number: int, ident: str, entry: dict) -> str:
    1511:def give_back(home: Path, number: int) -> str | None:
    1533:def verdict_comment(verdict: str, ref: str, why: str) -> str:
    1538:def _comment_order(comment: dict) -> tuple:
    1545:def _newest(issue: dict, mark: str) -> str | None:
    1556:def _post_once(
    1569:            issue, why = _tracker(home).issue(number)
    1585:def post_verdict(home: Path, number: int, verdict: str, ref: str, why: str):
    1602:def verdicts(home: Path) -> dict[int, dict]:
    1613:def _verdict_of(issue: dict) -> dict | None:
    1635:def _later(at: str, since: str | None) -> bool:
    1644:def history(home: Path, since: str | None) -> dict:
    1654:def history_of(comments: list[dict], since: str | None = None) -> dict:
    1713:def retired_ever(home: Path) -> list[dict]:
    1730:def entries_of(home: Path, ids: Collection[str]) -> dict[str, dict]:
    1733:    and the retrospective (771). From the open holders `REGISTER_CACHE` holds when it holds every
    1756:def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:
    1767:        def shows(issue: dict) -> bool:

### Call 4

Command:
    sed -n 143,280p scripts/register_github.py && sed -n 440,460p scripts/register_github.py
Exit: 0
Output:
        return day, int(n)


    def render(seen: dict) -> str:
        """The entries `view()` read, as one register's text: the heading, then each in id order, a
        blank line between."""
        texts = [seen["entries"][i]["text"] for i in sorted(seen["entries"], key=_order)]
        return HEADING + "".join(f"\n{t}" for t in texts)


    def read(root: Path, at: str | None = None) -> str | None:
        """The register as text, as this module's docstring says; raises `OSError` when it can't be
        read and there is no copy."""
        return render(view(_holders(root), adopting(root)))


    def problems(root: Path) -> list[str]:
        """What `vet` names of the register on issues: each comment that carries an entry marker and
        isn't an entry. [] when it can't be read: `status` says that."""
        try:

### Call 5

Command:
    sed -n 785,970p scripts/register_github.py && sed -n 1051,1100p scripts/register_github.py && sed -n 1400,1600p scripts/register_github.py
Exit: 0
Output:
            return None, why
        _record(home, key, state="done", number=number, comment=comment, url=url)
        return url, None


    def post_verdict(home: Path, number: int, verdict: str, ref: str, why: str):
        """Record triage's verdict on issue `number` as its comment, once: (its URL, why not)."""
        home = sdlc.main_root(home)
        body = verdict_comment(verdict, ref, why)
        # The newest verdict is this one, never merely an older one there (621), its why compared
        # by words, as `verdicts()` keeps spaces inside a line.
        words = lambda said: " ".join(said.split())  # noqa: E731
        this = (verdict, ref, words(why))
        same = lambda v: bool(v) and (v["verdict"], v["ref"], words(v["why"])) == this  # noqa: E731
        try:
            return _post_once(home, f"verdict:{number}:{_digest(body)}", number, body,
                              lambda: same(verdicts(home).get(number)),
                              lambda issue: same(_verdict_of(issue)))  # fmt: skip
        except OSError as e:
            return None, str(e)

### Call 6

Command:
    grep -n "def issue\b\|def issue(\|def holders\|def _holder" -A25 scripts/trackers/github.py | head -120; grep -n "FAKE_GH_LAG\|FAKE_GH_LOG\|calls\.log\|def _fake\|def gh_\|^def \|fixture" tests/test_register_github.py | head -120
Exit: 0
Stages: 0 0
Output:
    1856:def test_a_closed_own_issue_is_filed_unread(tmp_path, gh, capsys) -> None:
    1877:def _factory(monkeypatch):
    1891:def _naming_its_seed(folder: Path, seed: str | None) -> Path:
    1903:def _closed(tmp_path: Path, root: Path, number: int) -> None:
    1911:def test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal(tmp_path, gh, capsys, monkeypatch):
    1936:def test_an_own_issue_closed_before_start_keeps_its_signal(tmp_path, gh, capsys, monkeypatch):
    1964:def test_triage_tells_an_adopted_issue_once(tmp_path, gh, capsys) -> None:
    2005:def test_retro_commit_on_issues(tmp_path, gh, capsys, monkeypatch) -> None:
    2048:def test_issue_text_names_no_agent() -> None:
    2068:def _mark(n: int, cid: int, body: str, made: str, edited: str | None = None,
    2074:def _retired(ident: str, text: str, why: str, kind: str = "retired") -> str:
    2078:def _history_issues() -> list[dict]:
    2116:def test_history_counts_members_alone(tmp_path, gh) -> None:
    2132:def test_a_moved_nit_is_filed_once(tmp_path, gh) -> None:
    2145:def test_a_retired_idea_s_reason_is_read(tmp_path, gh) -> None:
    2159:def test_an_entry_edited_in_the_window_is_not_filed_in_it(tmp_path, gh) -> None:
    2167:def test_a_bug_close_retired_is_no_retirement(tmp_path, gh) -> None:
    2178:def test_history_raises_when_github_can_t_be_read(tmp_path, gh, monkeypatch) -> None:
    2187:def test_a_proposed_retrospective_names_its_seeds_beside_its_count(tmp_path) -> None:
    2217:def _bodied() -> list[dict]:

### Call 7

Command:
    sed -n 1,160p tests/test_register_github.py && sed -n 270,420p tests/test_register_github.py && sed -n 465,510p tests/test_register_github.py && sed -n 584,665p tests/test_register_github.py
Exit: 0
Output:
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        assert len(sdlc.inbox_entries(root)) == 4
        cache = sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE
        kept = json.loads(cache.read_text())
        damaged = json.loads(json.dumps(kept["holders"]))
        first = next(i for i, h in enumerate(damaged) if len(h["comments"]) >= 2)
        if how in DAMAGE:
            DAMAGE[how](damaged[first])
        else:
            damaged[first] = "x"
        cache.write_text(json.dumps({**kept, "holders": damaged}))
        assert len(sdlc.inbox_entries(root)) == 4, "read from GitHub again"
        cache.write_text(json.dumps({**kept, "holders": damaged}))
        ids = [e["id"] for e in sdlc.inbox_entries(root)]
        cache.write_text(json.dumps({**kept, "holders": damaged}))
        assert set(sdlc.register_github.entries_of(root, ids)) == set(ids)


    def test_a_leftover_file_is_named(tmp_path, gh, capsys, monkeypatch) -> None:

### Call 8

Command:
    grep -n "LAG\|lag" tests/conftest.py | head -30
Exit: 0
Stages: 0 0
Output:
    477:    monkeypatch.delenv("FAKE_GH_FAIL_FLAG", raising=False)
    486:    monkeypatch.delenv("FAKE_GH_LAG", raising=False)

### Call 9

Command:
    sed -n 440,500p tests/conftest.py; grep -rn "FAKE_GH_LAG" tests/ | grep -v test_register_github | head; 
Exit: 0
Stages: 0 0 0
Output:
        monkeypatch.delenv("FAKE_GH_REMOTE", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
        monkeypatch.delenv("FAKE_GH_LAG", raising=False)
        monkeypatch.delenv("FAKE_GH_ASSOC", raising=False)
        monkeypatch.delenv("FAKE_GH_PAGE", raising=False)
        if not request.node.get_closest_marker("real_gh"):
            # Imported here, not at the top: a child process loads this file by path
            # (`test_spawn_git.py`), where `tests/` isn't on `sys.path`.
            import fake_gh

            fake_gh.stand_in(monkeypatch, bin_dir / "gh", _scripts_with("_tracker_module"))
            request.addfinalizer(lambda: fake_gh.check_refusals(request.node.nodeid))
        return lambda: (
            json.loads(state.read_text(encoding="utf-8"))
            if state.exists()
            else {"issues": [], "calls": []}
        )
    tests/conftest.py:486:    monkeypatch.delenv("FAKE_GH_LAG", raising=False)
    tests/fake_gh.py:519:        # FAKE_GH_LAG: a listing that lags every write, as GitHub's search index can (587): while
    tests/fake_gh.py:522:        if env.get("FAKE_GH_LAG"):

### Call 10

Command:
    sed -n 500,560p tests/fake_gh.py; grep -n "lagged\|\"seen\"\|snapshot" tests/fake_gh.py | head
Exit: 0
Stages: 0 0
Output:
                i["body"] = read_stdin()
            if "--title" in args:
                i["title"] = args[args.index("--title") + 1]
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
    523:            issues = st.setdefault("lagged", json.loads(json.dumps(st["issues"])))

### Call 11

Command:
    grep -n "self.tracker\.\|tracker\.\(edit\|post\|close\|open\|link\|block\)\|_tracker(home)\." scripts/register_github.py
Exit: 0
Output:
    877:            n, url, why = self.tracker.open_holder(
    905:            found, why = self.tracker.issue(first)
    920:            return {"number": first}, self.tracker.edit_holder(first, add=labels)
    928:            found, why = self.tracker.issue(first)
    954:            comment, url, why = self.tracker.post(number, body)
    982:        held, why = self.once(key, lambda: (None, self.tracker.edit_holder(number, add, remove)),
    994:        _, why = self.once(key, lambda: (None, self.tracker.edit_comment(comment, body)),
    1010:                               lambda by=by: (None, self.tracker.block(number, by)))  # fmt: skip
    1035:            lambda: (None, self.tracker.edit_holder(number, body=body, title=title)),
    1044:                           lambda: (None, self.tracker.close_holder(number, reason)),
    1146:                      lambda: (None, run.tracker.edit_comment(comment, body)),
    1188:                              lambda c=c, body=body: (None, run.tracker.edit_comment(
    1218:            lambda: (None, run.tracker.edit_holder(number, {RETIRED_LABEL}, gone)),
    1247:            lambda n=number, body=body: (None, run.tracker.edit_holder(n, body=body)),
    1300:            lambda c=comment, body=body: (None, run.tracker.edit_comment(c, body)),
    1437:    if why := tracker.edit_holder(number, added, body=body):
    1525:    return tracker.edit_holder(number, remove=gone, body=_given_body(holder.get("body") or "",
    1569:            issue, why = _tracker(home).issue(number)
    1578:    comment, url, why = _tracker(home).post(number, body)
    1749:    found, why = _tracker(home).holders((*KIND_LABELS.values(), RETIRED_LABEL), every=True)

### Call 12

Command:
    sed -n 973,1050p scripts/register_github.py; sed -n 1139,1230p scripts/register_github.py; sed -n 1240,1252p scripts/register_github.py; sed -n 1292,1305p scripts/register_github.py
Exit: 0
Output:
                lambda n=number, body=body: (None, run.tracker.edit_holder(n, body=body)),
                number, _worded(None, body),
            )  # fmt: skip
            if why:
                return why
        return None
            if not new:
                new = sdlc.next_entry_ids(run.home, i.rpartition("-")[0])[0]
                _record(run.home, rename, to=new)
            text = chunk.replace(f"[{i}]", f"[{new}]", 1)
            body = entry_comment(new, text)
            number = mine.get("number")
            _, why = run.once(
                rename,
                lambda c=comment, body=body: (None, run.tracker.edit_comment(c, body)),
                number, _comment_holds(comment, body),
            )  # fmt: skip
            if why:
                return why
            entry = sdlc.parse_entries(text)[0]

### Call 13

Command:
    sed -n 354,380p scripts/register_github.py; grep -n "def _checked_now" -A6 scripts/sdlc.py; sed -n 1756,1774p scripts/register_github.py; grep -n "give_back\|\.adopt(" scripts/*.py | grep -v "^scripts/register_github.py" 
Exit: 0
Stages: 0 0
Output:
        """Post seed `ident`'s design notes as a comment on its holder, once (R8's record): (its URL
        or None, why not)."""
        home = sdlc.main_root(home)
        try:
            seen = view(fresh(home), adopting(home))
            number = (seen["entries"].get(ident) or {}).get("issue")
            if number is None:
                return None, f"{ident} isn't on GitHub, so its notes have nowhere to go"
            mark = _mark("notes", ident)

            def shows(issue: dict) -> bool:
                said = _newest(issue, mark)
                return said is not None and said.strip() == text.strip()

            return _post_once(home, f"notes:{ident}:{_digest(text)}", number, f"{mark}\n{text}",
                              lambda: shows(seen["issues"][number]), shows)  # fmt: skip
        except OSError as e:
            return None, str(e)
    scripts/sdlc.py:3605:            number, issue, err = register_github.adopt(home, seed, slug, tier, used)
    scripts/sdlc.py:3617:            left = register_github.give_back(home, number)

### Call 14

Command:
    sed -n 3595,3625p scripts/sdlc.py; sed -n 1238,1330p tests/test_register_github.py
Exit: 0
Output:
        assert issue["state"] == "OPEN" and _labels(issue) == seed and issue["body"] == body
        assert issue["comments"][0]["body"].startswith("<!-- sdlc:entry:2026-12-01-1 -->")
        assert len(issue["comments"]) == 1, "nothing posted: the Drop commit is the change's record"
        assert "2026-12-01-1" in [e["id"] for e in sdlc.inbox_entries(root)]
        # `new` failing after it took the issue gives it back.
        monkeypatch.setattr(sdlc, "_add_worktree", lambda *a: (None, "boom"))
        code, said = _new(root, capsys, "save-title", "2026-12-01-2")
        assert code == 1 and "gave back" in said, said
        issue = _issues(gh())[2]
        assert issue["state"] == "OPEN" and _labels(issue) == {"sdlc:bug"}
        assert "<!-- sdlc:save-title -->" not in issue["body"]


    # ---------------------------------------------------------------- R14

    NEW_IDEA = "## [2026-12-02-1] [idea] Pin a draft\nTheme: drafts\n\nA pinned draft stays on top.\n"
    NOTES = "# Pin a draft\n\nWhy pinning, and what it costs.\n"


    def _with_notes(root: Path) -> Path:

### Call 15

Command:
    grep -n "fail ==\|fail in\|FAKE_GH_FAIL\b\|\"view\"" tests/fake_gh.py | head -40
Exit: 0
Stages: 0 0
Output:
    189:    fail = env.get("FAKE_GH_FAIL", "")
    309:    # FAKE_GH_FAIL=all fails every call, as a signed-out gh or a dead network would (590).
    310:    if fail == "all":
    326:        if fail == "run":
    384:        # FAKE_GH_FAIL=comment-edit refuses it, nothing changed (737).
    385:        if fail == "comment-edit":
    402:        if fail == "comments":
    482:    if args[:2] == ["repo", "view"]:
    484:            if fail == "repo":
    507:        if fail == "project":
    602:        if args[1] == "view":
    622:    if args[:2] == ["issue", "view"]:

### Call 16

Command:
    sed -n 185,200p tests/fake_gh.py; sed -n 595,640p tests/fake_gh.py
Exit: 0
Output:
            done()
        if args[:2] == ["issue", "view"]:
            i = find(args[2])
            if i is None:
                done(1)
            keys = args[args.index("--json") + 1].split(",")
            out = shaped(i, keys)
            if "blockedBy" in out:
                # As gh gives it: a GraphQL connection, not a list.
                links = i.get("blockedBy") or []
                out["blockedBy"] = {"nodes": [{"number": x} for x in links], "totalCount": len(links)}
            # And the fields in gh's shapes: objects, not the names the state keeps.
            if "milestone" in out:
                out["milestone"] = {"title": i["milestone"]} if i.get("milestone") else None
            if "projectItems" in keys:
                out["projectItems"] = [{"title": p} for p in i.get("projects") or []]
            if "assignees" in out:
                out["assignees"] = [{"login": a} for a in i.get("assignees") or []]
            done(out=json.dumps(out))
        warn("unexpected: " + " ".join(args))

### Call 17

Command:
    tail -30 tests/test_register_github.py; grep -n "^# ------" tests/test_register_github.py | tail -3
Exit: 0
Stages: 0 0
Output:
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, [*_holders(), _issue(11, "Saving loses the title", [], "Again.", [])])
        for said in ("First.", "Second.", "First."):
            if what == "notes":
                url, why = rg.post_notes(root, "2026-12-01-1", f"{said}\n")
            else:
                url, why = rg.post_verdict(root, 11, "duplicate", "#2", said)
            assert why is None and url, (url, why)
        if what == "notes":
            assert rg.notes_of(root, "2026-12-01-1") == "First.\n"
            mark, number = "<!-- sdlc:notes:2026-12-01-1 -->", 1
        else:
            assert rg.verdicts(root)[11]["why"] == "First."
            mark, number = rg.VERDICT_MARK, 11
        posted = [c for c in _issues(gh())[number]["comments"] if c["body"].startswith(mark)]
        assert len(posted) == 3, posted
    2065:# ---------------------------------------------------------------- the register's history (590)
    2214:# ---------------------------------------------------------------- 715: edits reach all of an issue
    2434:# ---------------------------------------------------------------- 737: skipped only when shown

### Call 18

Command:
    cat >> tests/test_register_github.py <<'EOF'


    # ---------------------------------------------------------------- 783: a write shows at once


    def _views(state: dict) -> int:
        return len([c for c in state["calls"] if c[:2] == ["issue", "view"]])


    def _lagging(tmp_path, monkeypatch, holders: list[dict]) -> Path:
        """A repo whose GitHub holds `holders` and lists them as they are now for good, as a listing
        that lags every write does."""
        root = _repo(tmp_path)
        _seeded(tmp_path, holders)
        monkeypatch.setenv("FAKE_GH_LAG", "1")
        return root


    NEW_NIT = NIT.replace("01-3]", "02-5]").replace("Theme: docs", "Theme: ui")


    @pytest.mark.parametrize("text", [NEW_IDEA, NIT2.replace("01-4]", "02-4]"), NEW_NIT],
                             ids=["idea", "nit on its theme's issue", "nit on a new issue"])  # fmt: skip
    def test_a_filed_entry_is_read_at_once(tmp_path, gh, capsys, monkeypatch, text) -> None:
        """With a listing that lags the write, the entry just filed is in the copy readers read, and a
        second fresh read inside the window doesn't take it out."""
        root = _lagging(tmp_path, monkeypatch, _holders())
        ident = sdlc.parse_entries(text)[0]["id"]
        code, report = _commit(root, capsys, _edit(root, text))
        assert code == 0, report
        assert ident in [e["id"] for e in sdlc.inbox_entries(root)]
        assert f"[{ident}]" in sdlc.register_github.read(root)
        sdlc.register_github.fresh(root)
        assert ident in [e["id"] for e in sdlc.inbox_entries(root)]


    def test_an_edit_shows_its_new_text_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
        root = _lagging(tmp_path, monkeypatch, _holders())
        edited = IDEA.replace("they closed.", "they closed, from the list.")
        code, report = _commit(root, capsys, _edit(root, "Update 2026-12-01-1\n\n" + edited))
        assert code == 0, report
        assert "from the list." in sdlc.register_github.read(root)
        sdlc.register_github.fresh(root)
        assert "from the list." in sdlc.register_github.read(root)


    def test_a_retired_entry_is_gone_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
        root = _lagging(tmp_path, monkeypatch, _holders())
        code, report = _commit(root, capsys, _edit(root, "Retire 2026-12-01-1: declined\n"))
        assert code == 0, report
        assert "2026-12-01-1" not in [e["id"] for e in sdlc.inbox_entries(root)]
        sdlc.register_github.fresh(root)
        assert "2026-12-01-1" not in [e["id"] for e in sdlc.inbox_entries(root)]


    def _copied(root: Path, number: int) -> dict:
        return {h["number"]: h for h in sdlc.register_github.cached(root)["holders"]}[number]


    def test_a_taken_seed_shows_its_change_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
        root = _lagging(tmp_path, monkeypatch, _holders())
        code, said = _new(root, capsys, "reopen-drafts", "2026-12-01-1")
        assert code == 0, said
        assert {"sdlc", "tier: 1", "stage: plan"} <= set(_copied(root, 1)["labels"])


    def test_a_seed_given_back_shows_as_the_seed_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        monkeypatch.setattr(sdlc, "_add_worktree", lambda *a: (None, "boom"))
        code, said = _new(root, capsys, "save-title", "2026-12-01-2")
        assert code == 1 and "gave back" in said, said
        assert "sdlc" not in _copied(root, 2)["labels"]
        assert "<!-- sdlc:save-title -->" not in _copied(root, 2)["body"]


    def test_an_issue_that_can_t_be_read_keeps_the_listing(tmp_path, gh, capsys, monkeypatch) -> None:
        """A direct read that fails fails no write, and the copy keeps what the listing said."""
        root = _lagging(tmp_path, monkeypatch, _holders())
        monkeypatch.setenv("FAKE_GH_FAIL", "view")
        edited = IDEA.replace("they closed.", "they closed, from the list.")
        code, report = _commit(root, capsys, _edit(root, "Update 2026-12-01-1\n\n" + edited))
        assert code == 0, report
        assert _issues(gh())[1]["comments"][0]["body"].endswith(edited)
        assert "they closed.\n" in sdlc.register_github.read(root)


    @pytest.mark.parametrize("wrote", [None, "old", "damaged", "a damaged time"])
    def test_nothing_written_lately_reads_no_issue(tmp_path, gh, wrote) -> None:
        """With nothing written in the window, a fresh read lists the holders and reads no issue; a
        copy's `wrote` that is old or damaged is read as none, and the old one is dropped."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
        if wrote:
            held = {"old": {"1": "2026-01-01T00:00:00+00:00"}, "damaged": "x",
                    "a damaged time": {"1": 3, "x": sdlc._checked_now()}}[wrote]  # fmt: skip
            cache.write_text(json.dumps({"wrote": held}), encoding="utf-8")
        rg.fresh(root)
        assert _views(gh()) == 0
        assert len(sdlc.inbox_entries(root)) == 4
        assert not json.loads(cache.read_text()).get("wrote")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "at_once or can_t_be_read_keeps or nothing_written_lately" -p no:randomly 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
        def test_a_seed_given_back_shows_as_the_seed_at_once(tmp_path, gh, capsys, monkeypatch) -> None:
            root = _repo(tmp_path)
            _seeded(tmp_path, _holders())
            monkeypatch.setattr(sdlc, "_add_worktree", lambda *a: (None, "boom"))
            code, said = _new(root, capsys, "save-title", "2026-12-01-2")
            assert code == 1 and "gave back" in said, said
    >       assert "sdlc" not in _copied(root, 2)["labels"]
    E       AssertionError: assert 'sdlc' not in ['sdlc', 'sdlc:bug', 'stage: plan', 'tier: 1']

    tests/test_register_github.py:2906: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_a_filed_entry_is_read_at_once[idea]
    FAILED tests/test_register_github.py::test_a_filed_entry_is_read_at_once[nit on its theme's issue]
    FAILED tests/test_register_github.py::test_a_filed_entry_is_read_at_once[nit on a new issue]
    FAILED tests/test_register_github.py::test_an_edit_shows_its_new_text_at_once
    FAILED tests/test_register_github.py::test_a_retired_entry_is_gone_at_once - ...
    FAILED tests/test_register_github.py::test_a_taken_seed_shows_its_change_at_once
    FAILED tests/test_register_github.py::test_a_seed_given_back_shows_as_the_seed_at_once
    7 failed, 5 passed, 169 deselected in 1.54s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "at_once" -p no:randomly 2>&1 | grep -E "^E " | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert '2026-12-02-1' in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert '2026-12-02-4' in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert '2026-12-02-5' in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert 'from the list.' in '# Register\n\n## [2026-12-01-1] [idea] Reopen drafts\nTheme: drafts\nPriority: high\n\nA person can reopen a draft th...drafts.md`\nCost: S\nValue: low\nRaised by: 012-reopen-drafts (docs)
    E        +  where '# Register\n\n## [2026-12-01-1] [idea] Reopen drafts\nTheme: drafts\nPriority: high\n\nA person can reopen a draft th...drafts.md`\nCost: S\nValue: low\nRaised by: 012-reopen-drafts (docs)\n\nThe docs never say how long a
    E        +    where <function read at 0x10b4bf060> = <module 'sdlc_register_github' from '<path-to-clone>/.claude/worktrees/783-a-filed-entry-shows-at-once/scripts/register_github.py'>.read
    E        +      where <module 'sdlc_register_github' from '<path-to-clone>/.claude/worktrees/783-a-filed-entry-shows-at-once/scripts/register_github.py'> = sdlc.register_github
    E       AssertionError: assert '2026-12-01-1' not in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert {'sdlc', 'sta...n', 'tier: 1'} <= {'priority:hi...theme:drafts'}
    E
    E         Extra items in the left set:
    E         'tier: 1'
    E         'sdlc'
    E         'stage: plan'
    E       AssertionError: assert 'sdlc' not in ['sdlc', 'sdlc:bug', 'stage: plan', 'tier: 1']

### Call 21

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "at_once or can_t_be_read_keeps or nothing_written_lately" -p no:randomly 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    12 passed, 169 deselected in 0.87s

### Call 22

Command:
    ls tests | grep -i "regist\|modules\|board" ; echo cpus=$SDLC_CPUS; uv run --group dev pytest -q -n ${SDLC_CPUS:-4} tests/test_register_github.py tests/test_modules.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    test_register_github.py
    test_register_lands.py
    test_register_move.py
    test_registry.py
    cpus=1
    E             Paths: `docs/drafts.md`
    E             Cost: S
    E             Value: low
    E             Raised by: 012-reopen-drafts (docs)
    E
    E             The docs never say where drafts are kept.
    E
    E           assert (6 - 0) == 0
    E            +  where 6 = _issue_reads({'issues': [{'number': 10, 'title': 'pinned drafts gone??', 'url': 'https://github.com/o/r/issues/10', 'state': 'OPEN'...n', ...], ['label', 'create', 'sdlc:idea', '--color', 'C5DEF5', '--description',
    E            +    where {'issues': [{'number': 10, 'title': 'pinned drafts gone??', 'url': 'https://github.com/o/r/issues/10', 'state': 'OPEN'...n', ...], ['label', 'create', 'sdlc:idea', '--color', 'C5DEF5', '--description', ...], ...], 'c

    tests/test_register_github.py:2574: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_a_run_with_nothing_in_dispute_reads_no_issue
    1 failed, 424 passed in 135.76s (0:02:15)

### Call 23

Command:
    grep -n "def _issue_reads" -A6 tests/test_register_github.py; grep -n "def test_a_run_with_nothing_in_dispute_reads_no_issue" -B3 -A30 tests/test_register_github.py
Exit: 0
Output:
    2567-        ("Retire 2026-12-01-2: wontfix\n", 0),
    2568-        (FILED_BUG, 1),
    2569-    ]
    2570-    for text, reads in steps:
    2571-        before = _issue_reads(gh())
    2572-        code, report = _commit(root, capsys, _edit(root, text))
    2573-        assert code == 0, (text, report)
    2574-        assert _issue_reads(gh()) - before == reads, text
    2575-    before = _issue_reads(gh())
    2576-    assert rg.post_notes(root, "2026-12-01-1", "Notes.\n")[1] is None
    2577-    assert rg.post_verdict(root, 11, "duplicate", "#2", "Filed twice.")[1] is None
    2578-    assert _issue_reads(gh()) == before
    2579-    pin = NEW_IDEA.replace("02-1]", "02-2]")
    2580-    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(gh()["writes"] + 2))
    2581-    assert _commit(root, capsys, _edit(root, pin))[0] == 1
    2582-    monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    2583-    code, report = _commit(root, capsys, _edit(root, pin))
    2584-    assert code == 0, report
    2585-    assert _issue_reads(gh()) == before
    2586-    assert len(_copies(gh(), "2026-12-02-2")) == 1

### Call 24

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "nothing_in_dispute" 2>&1 | tail -2; uv run --group dev pytest -q -n 1 tests/test_register_edits.py tests/test_register_lands.py tests/test_register_move.py tests/test_board.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 180 deselected in 0.40s
    ........................................................................ [ 94%]
    ....................................................                     [100%]
    829 passed, 87 skipped in 122.84s (0:02:02)

### Call 25

Command:
    cat >> tests/test_register_github.py <<'EOF'


    def test_a_failed_read_keeps_what_was_written(tmp_path, gh, capsys, monkeypatch) -> None:
        """The copy saved after a failed read keeps `wrote`, so the next read still reads the issue
        just written directly."""
        root = _lagging(tmp_path, monkeypatch, _holders())
        assert _commit(root, capsys, _edit(root, NEW_IDEA))[0] == 0
        monkeypatch.setenv("FAKE_GH_FAIL", "list")
        with pytest.raises(OSError):
            sdlc.register_github.fresh(root)
        monkeypatch.delenv("FAKE_GH_FAIL")
        sdlc.register_github.fresh(root)
        assert "2026-12-02-1" in [e["id"] for e in sdlc.inbox_entries(root)]


    def test_a_post_is_read_directly_and_a_strangers_issue_left_out(tmp_path, gh, monkeypatch) -> None:
        """Notes just posted are read from their issue, past a lagging listing; a verdict's issue the
        register doesn't hold stays out of the copy."""
        rg = sdlc.register_github
        root = _lagging(tmp_path, monkeypatch, [*_holders(), _issue(11, "Lost", [], "Again.", [])])
        assert rg.post_notes(root, "2026-12-01-1", "Notes.\n")[1] is None
        assert rg.post_verdict(root, 11, "duplicate", "#2", "Filed twice.")[1] is None
        rg.fresh(root)
        assert rg.notes_of(root, "2026-12-01-1") == "Notes.\n"
        assert 11 not in [h["number"] for h in rg.cached(root)["holders"]]
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "failed_read_keeps or strangers_issue_left" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed, 181 deselected in 2.45s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "failed_read_keeps" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    __________________ test_a_failed_read_keeps_what_was_written ___________________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-7215/test_a_failed_read_keeps_what_0')
        def test_a_failed_read_keeps_what_was_written(tmp_path, gh, capsys, monkeypatch) -> None:

### Call 27

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "failed_read_keeps" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    __________________ test_a_failed_read_keeps_what_was_written ___________________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-7216/test_a_failed_read_keeps_what_0')
        def test_a_failed_read_keeps_what_was_written(tmp_path, gh, capsys, monkeypatch) -> None:

### Call 28

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "failed_read_keeps" 2>&1 | grep -E "Error|[0-9]+ (passed|failed)" | head -5
Exit: 0
Stages: 1 0 0
Output:
            with pytest.raises(OSError):
    E       AssertionError: assert '2026-12-02-1' in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    tests/test_register_github.py:2951: AssertionError
    1 failed, 182 deselected in 0.29s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "failed_read_keeps or at_once or post_is_read" 2>&1 | grep -E "^E  +Assert|[0-9]+ (passed|failed)|^FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert '2026-12-02-1' in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert '2026-12-02-4' in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert '2026-12-02-5' in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert 'from the list.' in '# Register\n\n## [2026-12-01-1] [idea] Reopen drafts\nTheme: drafts\nPriority: high\n\nA person can reopen a draft th...drafts.md`\nCost: S\nValue: low\nRaised by: 012-reopen-drafts (docs)
    E       AssertionError: assert '2026-12-01-1' not in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert {'sdlc', 'sta...n', 'tier: 1'} <= {'priority:hi...theme:drafts'}
    E       AssertionError: assert '2026-12-02-1' in ['2026-12-01-1', '2026-12-01-2', '2026-12-01-3', '2026-12-01-4']
    E       AssertionError: assert '' == 'Notes.\n'
    FAILED tests/test_register_github.py::test_a_filed_entry_is_read_at_once[idea]
    FAILED tests/test_register_github.py::test_a_filed_entry_is_read_at_once[nit on its theme's issue]
    FAILED tests/test_register_github.py::test_a_filed_entry_is_read_at_once[nit on a new issue]
    FAILED tests/test_register_github.py::test_an_edit_shows_its_new_text_at_once
    FAILED tests/test_register_github.py::test_a_retired_entry_is_gone_at_once - ...
    FAILED tests/test_register_github.py::test_a_taken_seed_shows_its_change_at_once
    FAILED tests/test_register_github.py::test_a_failed_read_keeps_what_was_written
    FAILED tests/test_register_github.py::test_a_post_is_read_directly_and_a_strangers_issue_left_out
    8 failed, 1 passed, 174 deselected in 0.91s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "post_is_read" 2>&1 | grep -E "^E  +Assert|[0-9]+ (passed|failed)" | head
Exit: 0
Stages: 1 0 0
Output:
    1 failed, 182 deselected in 0.14s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "post_is_read" 2>&1 | grep -E "^E " | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert 11 not in [1, 2, 3, 11]

### Call 32

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "nothing_written_lately" 2>&1 | grep -E "^E  |^FAILED|[0-9]+ (passed|failed)" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 1 == 0
    E        +  where 1 = _views({'issues': [{'number': 1, 'title': 'Reopen drafts', 'url': 'https://github.com/o/r/issues/1', 'state': 'OPEN', ...}, {..., 'sdlc:retired', ...], ['issue', 'view', '1', '--json', 'number,url,state,title,body,labe
    E        +    where {'issues': [{'number': 1, 'title': 'Reopen drafts', 'url': 'https://github.com/o/r/issues/1', 'state': 'OPEN', ...}, {..., 'sdlc:retired', ...], ['issue', 'view', '1', '--json', 'number,url,state,title,body,labels,commen
    FAILED tests/test_register_github.py::test_nothing_written_lately_reads_no_issue[old]
    1 failed, 3 passed, 179 deselected in 0.24s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "nothing_written_lately" 2>&1 | grep -E "^E  |^FAILED|[0-9]+ (passed|failed)" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E           ValueError: invalid literal for int() with base 10: 'x'
    FAILED tests/test_register_github.py::test_nothing_written_lately_reads_no_issue[a damaged time]
    1 failed, 3 passed, 179 deselected in 0.26s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "at_once or failed_read_keeps" 2>&1 | grep -E "^FAILED|[0-9]+ (passed|failed)" | head
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_register_github.py::test_a_filed_entry_is_read_at_once[idea]
    FAILED tests/test_register_github.py::test_a_filed_entry_is_read_at_once[nit on its theme's issue]
    FAILED tests/test_register_github.py::test_a_filed_entry_is_read_at_once[nit on a new issue]
    FAILED tests/test_register_github.py::test_an_edit_shows_its_new_text_at_once
    FAILED tests/test_register_github.py::test_a_retired_entry_is_gone_at_once - ...
    FAILED tests/test_register_github.py::test_a_failed_read_keeps_what_was_written
    6 failed, 2 passed, 175 deselected in 0.79s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "at_once or failed_read_keeps" 2>&1 | grep -E "^E  +Assert|^FAILED|[0-9]+ (passed|failed)" | head
Exit: 0
Stages: 0 0 0
Output:
    8 passed, 175 deselected in 0.64s

### Call 36

Command:
    cat >> tests/test_register_github.py <<'EOF'


    def test_an_issue_just_opened_is_in_the_copy(tmp_path, gh, capsys, monkeypatch) -> None:
        """A filing stopped after its issue opened leaves that issue in the copy, read directly past a
        lagging listing, so a reader finds the holder the rerun posts on."""
        root = _lagging(tmp_path, monkeypatch, _holders())
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")
        assert _commit(root, capsys, _edit(root, NEW_IDEA))[0] == 1
        [opened] = [i["number"] for i in gh()["issues"] if i["title"] == "Pin a draft"]
        assert opened in [h["number"] for h in sdlc.register_github.cached(root)["holders"]]
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "just_opened" 2>&1 | grep -E "^E  |[0-9]+ (passed|failed)" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert 4 in [1, 2, 3]
    1 failed, 183 deselected in 0.25s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "just_opened" 2>&1 | tail -1
Exit: 0
Stages: 1 0
Output:
    1 failed, 183 deselected in 0.16s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "just_opened" 2>&1 | grep -E "^E  " | head; python3 -c "
    import json;print(json.load(open('/dev/null')) if 0 else '')"
Exit: 0
Output:
    E       assert 4 in [1, 2, 3]

### Call 39

Command:
    grep -n 'FAKE_GH_FAIL_AFTER", "1"' tests/test_register_github.py
Exit: 0
Output:
    519:    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")
    1448:    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")
    1492:    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")
    2020:    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")
    2970:    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")

### Call 40

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "just_opened" 2>&1 | grep -E "^E  |[0-9]+ (passed|failed)" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 183 deselected in 0.36s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "just_opened" 2>&1 | grep -E "^E  |[0-9]+ (passed|failed)" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert 4 in [1, 2, 3]
    1 failed, 183 deselected in 0.23s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "just_opened or taken_seed_shows" 2>&1 | grep -E "^E  +Assert|^FAILED|[0-9]+ (passed|failed)" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'sdlc', 'sta...n', 'tier: 1'} <= {'priority:hi...theme:drafts'}
    FAILED tests/test_register_github.py::test_a_taken_seed_shows_its_change_at_once
    1 failed, 1 passed, 182 deselected in 0.44s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "given_back_shows or taken_seed_shows" 2>&1 | grep -E "^E  +Assert|^FAILED|[0-9]+ (passed|failed)" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'sdlc' not in ['sdlc', 'sdlc:bug', 'stage: plan', 'tier: 1']
    FAILED tests/test_register_github.py::test_a_seed_given_back_shows_as_the_seed_at_once
    1 failed, 1 passed, 182 deselected in 0.78s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "post_is_read or given_back_shows" 2>&1 | grep -E "^E  +Assert|^FAILED|[0-9]+ (passed|failed)" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'sdlc' not in ['sdlc', 'sdlc:bug', 'stage: plan', 'tier: 1']
    E       AssertionError: assert '' == 'Notes.\n'
    FAILED tests/test_register_github.py::test_a_seed_given_back_shows_as_the_seed_at_once
    FAILED tests/test_register_github.py::test_a_post_is_read_directly_and_a_strangers_issue_left_out
    2 failed, 182 deselected in 0.40s

### Call 45

Command:
    git diff --stat && uv run --group dev pytest -q tests/test_register_github.py -k "at_once or can_t_be_read_keeps or nothing_written_lately or failed_read_keeps or post_is_read or just_opened or nothing_in_dispute" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
     scripts/register_github.py    |  64 ++++++++++++++++---
     tests/fake_gh.py              |   3 +-
     tests/test_register_github.py | 142 +++++++++++++++++++++++++++++++++++++++++-
     3 files changed, 200 insertions(+), 9 deletions(-)
    16 passed, 168 deselected in 1.22s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "can_t_be_read_keeps" 2>&1 | grep -E "^E  +Assert|[0-9]+ (passed|failed)" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'they closed.\n' in '# Register\n\n## [2026-12-01-2] [bug] Saving a draft loses its title\nSeverity: high\nAfter: 2026-12-01-1\n\nThe titl...drafts.md`\nCost: S\nValue: low\nRaised by: 012-reopen-drafts (docs)
    1 failed, 183 deselected in 0.14s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "can_t_be_read_keeps" 2>&1 | tail -1; grep -n "REGISTER_EVERY\|300 seconds\|five minutes\|copy is kept\|sdlc-register.json" docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
    1 passed, 183 deselected in 0.15s
    447:once every five minutes (so at most twice with both in use), and again at once after close pushes,
    1586:A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other
    1587:readers that only show read GitHub again at most every five minutes, and the board never asks,

### Call 48

Command:
    sed -n 1580,1596p docs/REFERENCE.md
Exit: 0
Output:
    dispute reads no issue more. A value an edit replaced is no longer recorded as sent, so setting an
    entry back to it writes it again. A move posts the entry on its new issue before it marks the old
    comment moved, so a move stopped between the two and run again ends on one issue; an entry an
    earlier stop left held twice with the same text is cleared by one retire. Each id close gives a held entry in place of its own is recorded there too, before its
    first write, so a rerun files under that id and `next-entry` never gives it again; a rerun on a
    clone without the record finds the entry by its text.
    A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other
    readers that only show read GitHub again at most every five minutes, and the board never asks,
    showing the copy as `status` last read it. Offline, `status` says how old the copy it shows is and
    why GitHub couldn't be reached, a write refuses, writing nothing, and `next-entry` gives no id. The
    issues filed this way are the register's, never intake's: triage passes over every one. When the
    base branch's `.sdlc/work/inbox.md` still holds entries, `status` and `vet` say how many and the
    way on, a move: set `backend` back to `"file"` there, then run `/sdlc:setup register`. They are
    never read as the register.

    **Moving a register to GitHub issues: `/sdlc:setup register`.** A repo whose register is the file
    moves it with one yes. The question's preview names the repo the issues go on and lists every

### Call 49

Command:
    sed -n 1570,1581p docs/REFERENCE.md
Exit: 0
Output:
    `open-seed`) passes `new --seed <id>`, so an idea's or a bug's own issue becomes the change's,
    numbering it; a change dropped from one gives the issue back, open, as the seed.

    Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    write recorded as sent is skipped only when its issue shows it: the listing first, and the issue
    read directly when the listing disagrees, as it does while GitHub's listing lags a write. So an
    edit another clone or someone on GitHub made since is written over, a label taken off by hand is
    put back, and notes or a verdict set back to earlier text are posted again. When that issue can't
    be read, the write fails, saying which and why, and a rerun finishes it. A run with nothing in
    dispute reads no issue more. A value an edit replaced is no longer recorded as sent, so setting an
    entry back to it writes it again. A move posts the entry on its new issue before it marks the old

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text(encoding="utf-8")
    old1 = """be read, the write fails, saying which and why, and a rerun finishes it. A run with nothing in
    dispute reads no issue more. A value"""
    new1 = """be read, the write fails, saying which and why, and a rerun finishes it. With nothing in
    dispute, a run's checks read no issue more. A value"""
    old2 = """readers that only show read GitHub again at most every five minutes, and the board never asks,
    showing the copy as `status` last read it."""
    new2 = """readers that only show read GitHub again at most every five minutes, and the board never asks,
    showing the copy as `status` last read it. An entry just written shows at once all the same: for
    five minutes after a write, each reading reads the issues it touched directly, past a listing that
    lags, and an issue that can't be read keeps what the listing said."""
    assert t.count(old1) == 1 and t.count(old2) == 1
    p.write_text(t.replace(old1, new1).replace(old2, new2), encoding="utf-8", newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 51

Command:
    git grep -n "reads no issue more\|no issue more\|every five minutes\|REGISTER_EVERY" -- README.md docs/ scripts/ plugins/ | grep -v "^scripts/register_github.py:1[0-9][0-9]:" | head; uv run --group dev ruff check scripts/register_github.py tests/test_register_github.py tests/fake_gh.py && uv run --group dev ruff format --check scripts/register_github.py tests/test_register_github.py tests/fake_gh.py
Exit: 1
Output:
    scripts/register_github.py:303:    `REGISTER_EVERY` seconds (or while the last ask is, when that failed), else GitHub, falling
    E501 Line too long (103 > 100)
       --> scripts/register_github.py:255:101
        |
    253 |         now = sdlc._checked_now()
    254 |         _save(home, REGISTER_CACHE, {**kept, "wrote": {**_wrote(kept),
    255 |                                                        **{str(n): now for n in numbers}}})  # fmt: skip
        |                                                                                                     ^^^

    E501 Line too long (101 > 100)
        --> tests/test_register_github.py:2858:101
         |
    2857 | @pytest.mark.parametrize("text", [NEW_IDEA, NIT2.replace("01-4]", "02-4]"), NEW_NIT],
    2858 |                          ids=["idea", "nit on its theme's issue", "nit on a new issue"])  # fmt: skip
         |                                                                                                     ^
    2859 | def test_a_filed_entry_is_read_at_once(tmp_path, gh, capsys, monkeypatch, text) -> None:
    2860 |     """With a listing that lags the write, the entry just filed is in the copy readers read, and a
         |

    Found 2 errors.

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text(encoding="utf-8")
    old = """be read, the write fails, saying which and why, and a rerun finishes it. With nothing in
    dispute, a run's checks read no issue more. A value an edit replaced is no longer recorded as sent, so setting an
    entry back to it writes it again."""
    new = """be read, the write fails, saying which and why, and a rerun finishes it. With nothing in
    dispute, a run's checks read no issue more. A value an edit replaced is no longer recorded as
    sent, so setting an entry back to it writes it again."""
    assert t.count(old) == 1
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    EOF
    sed -n 1576,1592p docs/REFERENCE.md; uv run --group dev ruff check scripts/register_github.py tests/test_register_github.py tests/fake_gh.py && uv run --group dev ruff format --check scripts/register_github.py tests/test_register_github.py tests/fake_gh.py
Exit: 1
Output:
    clone without the record finds the entry by its text.
    A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other
    readers that only show read GitHub again at most every five minutes, and the board never asks,
    showing the copy as `status` last read it. An entry just written shows at once all the same: for
    five minutes after a write, each reading reads the issues it touched directly, past a listing that
    lags, and an issue that can't be read keeps what the listing said. Offline, `status` says how old the copy it shows is and
    why GitHub couldn't be reached, a write refuses, writing nothing, and `next-entry` gives no id. The
    issues filed this way are the register's, never intake's: triage passes over every one. When the
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_register_github.py:2858:12
         |
    2857 | @pytest.mark.parametrize(
         -     "text", [NEW_IDEA, NIT2.replace("01-4]", "02-4]"), NEW_NIT],
    2858 +     "text",
    2859 +     [NEW_IDEA, NIT2.replace("01-4]", "02-4]"), NEW_NIT],
    2860 |     ids=["idea", "nit on its theme's issue", "nit on a new issue"],
         |

    1 file would be reformatted, 2 files already formatted

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text(encoding="utf-8")
    old = """lags, and an issue that can't be read keeps what the listing said. Offline, `status` says how old the copy it shows is and
    why GitHub couldn't be reached,"""
    new = """lags, and an issue that can't be read keeps what the listing said. Offline, `status` says how
    old the copy it shows is and why GitHub couldn't be reached,"""
    assert t.count(old) == 1
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format tests/test_register_github.py && uv run --group dev ruff check scripts tests -q && git diff docs/REFERENCE.md
Exit: 0
Output:
    -entry back to it writes it again. A move posts the entry on its new issue before it marks the old
    +be read, the write fails, saying which and why, and a rerun finishes it. With nothing in
    +dispute, a run's checks read no issue more. A value an edit replaced is no longer recorded as
    +sent, so setting an entry back to it writes it again. A move posts the entry on its new issue before it marks the old
     comment moved, so a move stopped between the two and run again ends on one issue; an entry an
     earlier stop left held twice with the same text is cleared by one retire. Each id close gives a held entry in place of its own is recorded there too, before its
     first write, so a rerun files under that id and `next-entry` never gives it again; a rerun on a
     clone without the record finds the entry by its text.
     A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other
     readers that only show read GitHub again at most every five minutes, and the board never asks,
    -showing the copy as `status` last read it. Offline, `status` says how old the copy it shows is and
    -why GitHub couldn't be reached, a write refuses, writing nothing, and `next-entry` gives no id. The
    +showing the copy as `status` last read it. An entry just written shows at once all the same: for
    +five minutes after a write, each reading reads the issues it touched directly, past a listing that
    +lags, and an issue that can't be read keeps what the listing said. Offline, `status` says how
    +old the copy it shows is and why GitHub couldn't be reached, a write refuses, writing nothing, and `next-entry` gives no id. The
     issues filed this way are the register's, never intake's: triage passes over every one. When the
     base branch's `.sdlc/work/inbox.md` still holds entries, `status` and `vet` say how many and the
     way on, a move: set `backend` back to `"file"` there, then run `/sdlc:setup register`. They are
    [This command modified 2 files you've previously read: tests/test_register_github.py, docs/REFERENCE.md. Call Read before editing.]

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text(encoding="utf-8")
    reps = [("""sent, so setting an entry back to it writes it again. A move posts the entry on its new issue before it marks the old
    comment moved, so""", """sent, so setting an entry back to it writes it again. A move posts the entry on its new issue
    before it marks the old comment moved, so"""),
    ("""old the copy it shows is and why GitHub couldn't be reached, a write refuses, writing nothing, and `next-entry` gives no id. The
    issues filed""", """old the copy it shows is and why GitHub couldn't be reached, a write refuses, writing nothing,
    and `next-entry` gives no id. The issues filed""")]
    for a, b in reps:
        assert t.count(a) == 1
        t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    sed -n 1576,1596p docs/REFERENCE.md | awk '{print length": "$0}' | cut -c1-60
Exit: 0
Stages: 0 0 0
Output:
    96: edit another clone or someone on GitHub made since is wr
    97: put back, and notes or a verdict set back to earlier tex
    88: be read, the write fails, saying which and why, and a re
    93: dispute, a run's checks read no issue more. A value an e
    93: sent, so setting an entry back to it writes it again. A
    117: before it marks the old comment moved, so a move stoppe
    160: earlier stop left held twice with the same text is clea
    95: first write, so a rerun files under that id and `next-en
    53: clone without the record finds the entry by its text.
    88: A reading is cached in `sdlc-register.json` there too: `
    94: readers that only show read GitHub again at most every f
    96: showing the copy as `status` last read it. An entry just
    98: five minutes after a write, each reading reads the issue
    93: lags, and an issue that can't be read keeps what the lis
    94: old the copy it shows is and why GitHub couldn't be reac
    130: and `next-entry` gives no id. The issues filed this way
    96: base branch's `.sdlc/work/inbox.md` still holds entries,
    95: way on, a move: set `backend` back to `"file"` there, th
    27: never read as the register.
    0:

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("docs/REFERENCE.md")
    lines = p.read_text(encoding="utf-8").split("\n")
    s = next(i for i, l in enumerate(lines) if l.startswith("Every write is recorded first, in `sdlc-register-sends.json`"))
    m = next(i for i in range(s, s + 40) if lines[i].startswith("A reading is cached in `sdlc-register.json`"))
    e = next(i for i in range(m, m + 40) if lines[i] == "")
    wrap = lambda ls: textwrap.wrap(" ".join(ls), 100, break_long_words=False, break_on_hyphens=False)
    before = " ".join(lines[s:e]).split()
    new = wrap(lines[s:m]) + wrap(lines[m:e])
    assert " ".join(new).split() == before
    lines[s:e] = new
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    git diff --stat docs/REFERENCE.md; awk 'NR>=1570 && NR<=1600 && length>100' docs/REFERENCE.md
Exit: 0
Output:
     docs/REFERENCE.md | 43 +++++++++++++++++++++++--------------------
     1 file changed, 23 insertions(+), 20 deletions(-)

### Call 56

Command:
    git grep -n "comment-edit" -- tests docs README.md | grep -v "fail ==\|setenv" | head; git grep -n "sdlc-register.json" -- docs README.md plugins | head
Exit: 0
Stages: 0 0
Output:
    tests/fake_gh.py:384:        # FAKE_GH_FAIL=comment-edit refuses it, nothing changed (737).
    docs/CONTRIBUTING.md:583:| `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry
    docs/REFERENCE.md:1587:A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers

### Call 57

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 783 2>&1 | tail -25
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/783-a-filed-entry-shows-at-once/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    783-a-filed-entry-shows-at-once: the remote gate warns: the gate mirror's Actions budget runs out in about 0.7 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $4 would carry it there

### Call 58

Command:
    ls .sdlc/work/783-a-filed-entry-shows-at-once/ .sdlc/work/783-a-filed-entry-shows-at-once/build 2>/dev/null; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 783 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .sdlc/work/783-a-filed-entry-shows-at-once/:
    intent.md
    runs
    783-a-filed-entry-shows-at-once: this code already passed an earlier check (2026-12-31T03:11:08Z), which the round's snapshot takes as its gate; nothing ran

### Call 59

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M docs/REFERENCE.md
     M scripts/register_github.py
     M tests/fake_gh.py
     M tests/test_register_github.py
    ?? .sdlc/work/
    7c957bc1 Close 753-a-change-worktree-is-locked

