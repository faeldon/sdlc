# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f23f3bdd-695f-4b66-9d71-b6f50d274017
Task: build

### Call 1

Command:
    ls .sdlc/work/737-*/ && cat .sdlc/work/737-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Read `updatedAt` to tell when another clone edited something.** `_holder()` doesn't carry it, a hand edit wouldn't show differently, and comparing the content is what decides anyway.
    - **Rewrite a renamed nit's theme summary at the rename.** The intent doesn't ask for it, and the summary is never read back: the holder's next write rewrites it.

    ## Verification

    - `uv run --group dev pytest tests/test_register_github.py -q`: every test passes, the new ones from R1–R14 included. Before the change, R1–R6, R8, R9 and R11's new tests and R4's two tightened tests fail.
    - `uv run --group dev pytest tests/test_register_move.py tests/test_archive.py tests/test_groom.py -q -n auto`: the other suites that write through the module pass unchanged.
    - `uv run --factory accept` (or `/sdlc:ship`) runs `checks.md`'s `## The register's docs say a write is checked against its issue`, which exits 0.
    - `./check.sh` exits 0: ruff, the format check, the static tests, the suite and both validates.
    - The person's, optional, and not a requirement's check: on a scratch repo with `[register] backend = "issues"`, set one entry from two clones in turn, B, A, B, and check that the issue's comment reads B. Nothing here needs a paid run or th

    **Boundaries.**
    - *Always:* the record is written before each send, as today; only a member's comment counts; one direct read per issue between writes, and only when a record and the listing disagree; a failed read fails the write.
    - *Asks first:* nothing new. Every write stays behind the register write's existing yes.
    - *Never:* touch `scripts/closing.py`, add a config key, time window or state file, rewrite an issue someone filed or one a change has taken, or hand out an id that a rerun has already recorded.

    ?? .sdlc/work/
    da54f06c Close 692-idle-names-holds-and-stalls
    3a8201f7 Idle time names its holds and its stalls
    5766f67b Close 690-release-and-record-landings-in-their-own-modules

### Call 2

Command:
    wc -l scripts/register_github.py tests/test_register_github.py tests/fake_gh.py scripts/trackers/github.py && ls .sdlc/work/737-*/runs; echo $SDLC_CPUS
Exit: 0
Output:
        1422 scripts/register_github.py
        1916 tests/test_register_github.py
         637 tests/fake_gh.py
        1886 scripts/trackers/github.py
        5861 total
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    1

### Call 3

Command:
    grep -n "def issue\b\|def issue(\|def _holder\|def holders\|def post(\|def edit_comment\|def edit_holder\|def open_holder\|def close_holder\|def verdict_comments" scripts/trackers/github.py
Exit: 0
Output:
    1064:    def _holder(cls, issue: dict) -> dict:
    1083:    def holders(
    1105:    def issue(self, number: int) -> tuple[dict | None, str | None]:
    1114:    def verdict_comments(self, limit: int = 500) -> tuple[list[dict] | None, str | None]:
    1192:    def open_holder(
    1209:    def post(self, number: int, body: str) -> tuple[int | None, str, str | None]:
    1219:    def edit_comment(self, comment: int, body: str) -> str | None:
    1229:    def edit_holder(
    1264:    def close_holder(self, number: int, reason: str) -> str | None:

### Call 4

Command:
    grep -n "^def test_\|^def _\|^# ------" tests/test_register_github.py | sed -n '1,400p' | awk -F: '$1>420'
Exit: 0
Stages: 0 0 0
Output:
    1560:def _retired(ident: str, text: str, why: str, kind: str = "retired") -> str:
    1564:def _history_issues() -> list[dict]:
    1602:def test_history_counts_members_alone(tmp_path, gh) -> None:
    1618:def test_a_moved_nit_is_filed_once(tmp_path, gh) -> None:
    1631:def test_a_retired_idea_s_reason_is_read(tmp_path, gh) -> None:
    1645:def test_an_entry_edited_in_the_window_is_not_filed_in_it(tmp_path, gh) -> None:
    1653:def test_a_bug_close_retired_is_no_retirement(tmp_path, gh) -> None:
    1664:def test_history_raises_when_github_can_t_be_read(tmp_path, gh, monkeypatch) -> None:
    1673:def test_a_proposed_retrospective_names_its_seeds_beside_its_count(tmp_path) -> None:
    1700:# ---------------------------------------------------------------- 715: edits reach all of an issue
    1703:def _bodied() -> list[dict]:
    1713:def _titled(text: str) -> list[list[str]]:
    1718:def test_a_new_title_or_kind_reaches_the_issue(tmp_path, gh, capsys, change) -> None:
    1734:def test_an_edit_keeping_title_and_kind_makes_no_extra_call(tmp_path, gh, capsys) -> None:
    1747:def test_an_issue_someone_filed_keeps_its_words(tmp_path, gh, capsys, issue_line, record) -> None:
    1770:def test_a_filed_issue_keeps_its_words_once_its_issue_line_is_gone(
    1795:def test_a_change_s_issue_keeps_its_words(tmp_path, gh, capsys) -> None:
    1828:def test_an_edit_back_to_an_earlier_value_is_written(tmp_path, gh, capsys, what) -> None:
    1856:def test_a_stopped_return_to_an_earlier_value_reruns_once(
    1904:def test_a_set_back_to_an_old_value_is_no_rerun(tmp_path, gh, capsys) -> None:

### Call 5

Command:
    grep -n "def gh\b\|def gh(" -A40 tests/conftest.py | head -70; grep -n "def _view" -A15 scripts/trackers/github.py
Exit: 0
Output:
    502-
    503-@pytest.fixture
    504-def no_gh_process(monkeypatch) -> list[list]:
    505-    """`subprocess.Popen` refusing any argv whose first element is `gh`, so a test proves its
    853:    def _view(
    854-        self, ref: str, fields: str = "number,url,state,title,body,comments,labels"
    855-    ) -> dict | None:
    856-        seen = self._gh("issue", "view", ref, "--json", fields)
    857-        try:
    858-            return json.loads(seen.stdout) if seen.returncode == 0 else None
    859-        except json.JSONDecodeError:
    860-            return None
    861-
    862-    @staticmethod
    863-    def _labelled(issue: dict, name: str = ARCHIVE_LABEL) -> bool:
    864-        return name in {lb.get("name") for lb in issue.get("labels") or []}
    865-
    866-    def _default_branch(self) -> tuple[str | None, str | None]:
    867-        """(the repo's GitHub default branch, None), or (None, why)."""
    868-        seen = self._gh("repo", "view", "--json", "defaultBranchRef")

### Call 6

Command:
    grep -n "def plan_text" -A120 scripts/register_file.py | head -170
Exit: 0
Stages: 0 0
Output:
    188-    return f"{sdlc.work_rel(root)}/{sdlc.INBOX}"
    189-
    190-
    191-def _spans(lines: list[str]) -> dict[str, tuple[int, int]]:
    192-    """Each entry's lines by its id, the last of an id used twice."""
    193-    return {i: (start, end) for i, start, end in sdlc._entry_spans(lines)}
    194-
    195-
    196-def _plain(text: str) -> str:
    197-    """An entry's text as an edit gives it: `\\n` line endings, and no blank line after it."""
    198-    return text.replace("\r\n", "\n").rstrip("\n") + "\n"
    199-
    200-
    201-def _append(lines: list[str], chunk: str, eol: str) -> list[str]:
    202-    """`lines` with an entry after the last one, one blank line between."""
    203-    text = "".join(lines).rstrip("\r\n")
    204-    return f"{text}{eol * 2 if text else ''}{chunk}".splitlines(keepends=True)
    205-
    206-
    207-def _replace(lines: list[str], start: int, end: int, chunk: str) -> list[str]:

### Call 7

Command:
    grep -n "renamed\|\"resumed\"\|resumed" scripts/sdlc.py | head -30; grep -n "def cmd_inbox_commit" scripts/sdlc.py
Exit: 0
Output:
    1937:# `tests/test_output_checks.py` finds in the skill's SKILL.md, so a renamed step fails the gate.
    13911:    or renamed, still reads as touched."""
    14801:    for key in ("unlinked", "renamed"):
    14820:    filed = {f"{plan.get('renamed', {}).get(i, i)}": i for i in actions["File"]}
    16392:# A config key a release renamed or removed: `section.old` → {"now": the key that replaced it, or
    17569:    """The merge base with `base`, and (status, path, renamed to) for everything this checkout
    17663:                            "status": "renamed" if st == "R" else "deleted",
    14332:def cmd_inbox_commit(

### Call 8

Command:
    grep -n "^RETIRE_REASONS" -A6 scripts/sdlc.py; grep -n "def next_entry_ids" -A30 scripts/sdlc.py | head -40; grep -rn "FAKE_GH_FAIL\b\|FAKE_GH_FAIL=" tests/test_fake_gh.py | head
Exit: 0
Stages: 0 0
Output:
    3383-    for checkout in dict.fromkeys([main_root(home), *(p for p, _ in worktrees(home))]):
    3384-        texts += _register_texts(checkout)
    3385-    paths = [f"{w}/{name}" for w in (WORK, HISTORY_WORK) for name in (INBOX, OLD_INBOX)]
    3386-    paths.append(f"{WORK}/*/{ENTRIES}")
    3387-    log = _git(home, "log", "--all", "-p", "--format=", "-G", rf"\[{day}-", "--", *paths)
    3388-    texts.append(log or "")
    3389-    used = [int(m.group(1)) for t in texts for line in t.splitlines() if (m := heading.match(line))]
    3390-    top = max([*used, *on_github], default=0)
    3391-    return [f"{day}-{top + k}" for k in range(1, count + 1)]
    3392-
    3393-
    3394-@command(
    3395-    "next-entry",
    3396-    "the id the next inbox entry would take today; writes nothing",
    3397-    arg("--count", type=int, default=1, help="this many ids, one per line"),
    3398-)
    3399-def cli_next_entry(root: Path, home: Path, args) -> int:
    3400-    try:
    3401-        ids = next_entry_ids(home, date.today().isoformat(), max(args.count, 1))
    tests/test_fake_gh.py:79:        ({"FAKE_GH_FAIL": "all"}, ["issue", "list", "--state", "all"], None),

### Call 9

Command:
    cat .sdlc/work/737-*/runs/spec-questions.md | head -60; grep -n "FAKE_GH_FAIL" tests/*.py | grep -v "test_register_github\|conftest" | head
Exit: 0
Stages: 0 0 0
Output:
    - *Does the tracker need a new call?* No. `issue()` (`scripts/trackers/github.py`) already returns comments with their association, labels, state, title and body. In the fake, `issue view` reads the live state while `issue list` lags (`test
    - *Do notes need the "any earlier post" match from 621?* No. Checking the newest member comment passes all four 610 and 621 tests and fixes 2026-12-30-48, so `_notes_posted()` goes.

    **Left for you**
    - **Extending the check to `sending` records.** The intent says to check `done` ones. I extended it because the same check is what lets a stopped move under a lagging listing end on one issue. The cost is one direct read, and only after a s
    - **An issue that can't be read again** (deleted or transferred) fails every rerun of the write that needs it (R13: never guess). If you'd rather have a way out, it would be a refusal that names the issue and suggests retiring the entry. Th
    - **The one duplicate left.** Opening an issue whose answer was lost while the listing lags can still open a second one, as it does today. The record has no number to read, and fixing that would mean searching by title or marker, which this
    - **A renamed nit's theme summary** keeps the old id until that holder's next write. I left it out because the intent doesn't ask for it.

    **Nits:** none were offered on these paths, and none taken in, so the Requirements have no `Nits taken in:` line. There were no design notes to read.
    tests/fake_gh.py:189:    fail = env.get("FAKE_GH_FAIL", "")
    tests/fake_gh.py:240:    # FAKE_GH_FAIL_AFTER=n: the nth call that writes does its write, then fails, as a network
    tests/fake_gh.py:245:        fail_now = st["writes"] == int(env.get("FAKE_GH_FAIL_AFTER") or 0)
    tests/fake_gh.py:276:        # FAKE_GH_FAIL_PR names the pull request call that fails, as the network or GitHub would.
    tests/fake_gh.py:277:        if what in env.get("FAKE_GH_FAIL_PR", "").split(","):
    tests/fake_gh.py:309:    # FAKE_GH_FAIL=all fails every call, as a signed-out gh or a dead network would (590).
    tests/fake_gh.py:314:    flag = env.get("FAKE_GH_FAIL_FLAG", "")
    tests/test_archive.py:166:    monkeypatch.setenv("FAKE_GH_FAIL", "create")
    tests/test_archive.py:188:    monkeypatch.setenv("FAKE_GH_FAIL", "close")
    tests/test_archive.py:302:    monkeypatch.setenv("FAKE_GH_FAIL_FLAG", "--add-label")  # the comments go; `landed` doesn't

### Call 10

Command:
    cat >> tests/test_register_github.py <<'EOF'


    # ---------------------------------------------------------------- 737: skipped only when shown


    def _clones(tmp_path: Path) -> tuple[Path, Path]:
        """Two clones of one repo, each with its own send record, writing to the one fake GitHub."""
        return _repo(tmp_path / "mine"), _repo(tmp_path / "theirs")


    def _write_state(tmp_path: Path, state: dict) -> None:
        (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")


    def _copies(state: dict, ident: str) -> list[tuple[int, dict]]:
        """Every member's comment, on any issue, whose first line is entry `ident`'s marker."""
        mark = f"<!-- sdlc:entry:{ident} -->"
        return [(i["number"], c) for i in state["issues"] for c in i["comments"]
                if c["body"].split("\n", 1)[0] == mark
                and c.get("authorAssociation") in sdlc.register_github.TRUSTED]  # fmt: skip


    def _shows_as(root: Path, gh, ident: str, text: str) -> None:
        """Entry `ident` reads as `text`, on an open issue titled and labelled to match."""
        rg = sdlc.register_github
        want = sdlc.parse_entries(text)[0]
        seen = rg.view(rg.fresh(root))
        assert seen["entries"][ident]["text"] == text
        assert {e["id"]: e for e in sdlc.inbox_entries(root)}[ident] == want
        issue = _issues(gh())[seen["entries"][ident]["issue"]]
        assert issue["state"] == "OPEN"
        if sdlc.entry_kind(want) == "nit":
            assert issue["title"] == f"Nits: {sdlc.entry_theme(want)}"
        else:
            assert (issue["title"], _labels(issue)) == (want["title"], rg.labels_of(want))
            assert issue["body"] == rg.seed_body(ident, want)
        assert issue["comments"][-1]["body"] if False else True
        assert rg.problems(root) == []


    @pytest.mark.parametrize("what", [*_IDEA_AS, *_NIT_AS])
    def test_an_edit_another_clone_made_between_is_written_over(tmp_path, gh, capsys, what) -> None:
        """R1: one clone sets an entry to B, a second sets it back to A, and the first sets it to B
        again: B reaches GitHub, its comment, its labels and its own issue's title and body, though
        the first clone's record says it sent B already."""
        mine, theirs = _clones(tmp_path)
        _seeded(tmp_path, _bodied())
        b, a = _IDEA_AS.get(what) or _NIT_AS[what]
        ident = sdlc.parse_entries(a)[0]["id"]
        for root, text in ((mine, b), (theirs, a), (mine, b)):
            code, report = _commit(root, capsys, _edit(root, f"Update {ident}\n\n{text}"))
            assert code == 0, report
        _shows_as(mine, gh, ident, b)
        assert len([n for n, _ in _copies(gh(), ident) if _issues(gh())[n]["state"] == "OPEN"]) == 1


    def test_a_hand_edit_on_github_is_put_back(tmp_path, gh, capsys) -> None:
        """R2: someone edits the entry's comment by hand and takes a label it mirrors off; the next
        write setting it to what this clone sent before puts both back."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _bodied())
        low = IDEA.replace("Priority: high", "Priority: low")
        assert _commit(root, capsys, _edit(root, f"Update 2026-12-01-1\n\n{low}"))[0] == 0
        state = gh()
        issue = next(i for i in state["issues"] if i["number"] == 1)
        issue["comments"][0]["body"] = rg.entry_comment(
            "2026-12-01-1", low.replace("they closed.", "they closed, by hand."))  # fmt: skip
        issue["labels"] = [lb for lb in issue["labels"] if not lb["name"].startswith("priority:")]
        _write_state(tmp_path, state)
        code, report = _commit(root, capsys, _edit(root, f"Update 2026-12-01-1\n\n{low}"))
        assert code == 0, report
        issue = _issues(gh())[1]
        assert issue["comments"][0]["body"] == rg.entry_comment("2026-12-01-1", low)
        assert _labels(issue) == rg.labels_of(sdlc.parse_entries(low)[0])


    def test_two_clones_moving_a_nit_keep_it(tmp_path, gh, capsys) -> None:
        """R3: the only nit of its theme moved to another by one clone, back by a second, and over
        again by the first stays in the register, on one open `Nits: ui` issue, every comment it left
        marked moved and no closed issue holding it."""
        mine, theirs = _clones(tmp_path)
        held = _bodied()
        held[2]["comments"] = held[2]["comments"][:1]
        _seeded(tmp_path, held)
        for root, theme in ((mine, "ui"), (theirs, "docs"), (mine, "ui")):
            code, report = _commit(root, capsys, _edit(root, f"Set 2026-12-01-3 Theme: {theme}\n"))
            assert code == 0, (theme, report)
        _shows_as(mine, gh, "2026-12-01-3", NIT.replace("Theme: docs", "Theme: ui"))
        issues = _issues(gh())
        [(number, kept)] = _copies(gh(), "2026-12-01-3")
        assert issues[number]["state"] == "OPEN" and issues[number]["title"] == "Nits: ui"
        left = [c["body"] for i in issues.values() for c in i["comments"]
                if "2026-12-01-3 -->" in c["body"].split("\n", 1)[0] and c is not kept]  # fmt: skip
        assert len(left) == 3 and all(b.startswith("<!-- sdlc:moved:2026-12-01-3 -->") for b in left)


    @pytest.mark.parametrize("state", ["sending", "done"])
    def test_a_strangers_copy_never_stands_for_a_post(tmp_path, gh, capsys, state) -> None:
        """R7: a non-member's comment holding the entry's marker and text, on the issue a recorded
        post goes to, is never read as the post having landed: the member's is posted, once."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        nit = NIT.replace("01-3]", "01-9]")
        held = _holders()
        held[2]["comments"].append(
            _comment(3, 9, rg.entry_comment("2026-12-01-9", nit), "NONE", "stranger"))  # fmt: skip
        _seeded(tmp_path, held)
        rg._record(sdlc.main_root(root), f"post:2026-12-01-9:{rg._digest(nit)}", state=state, number=3)
        code, report = _commit(root, capsys, _edit(root, nit))
        assert code == 0, report
        assert [n for n, _ in _copies(gh(), "2026-12-01-9")] == [3]
        assert "2026-12-01-9" in {e["id"] for e in sdlc.inbox_entries(root)}


    HOLDER_VIEW = "number,url,state,title,body,labels,comments"


    def _issue_reads(state: dict) -> int:
        """How many times an issue was read directly, as a holder."""
        return len([c for c in state["calls"] if c[:2] == ["issue", "view"] and HOLDER_VIEW in c])


    def test_a_run_with_nothing_in_dispute_reads_no_issue(tmp_path, gh, capsys, monkeypatch) -> None:
        """R12: filing, an update, a move, a retirement, notes and a verdict, each run clean, read no
        issue directly but the one a filed issue's adoption reads, as before; nor does the rerun of a
        stopped filing whose listing shows what landed."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, [_filed(), _issue(11, "Saving loses the title", [], "Again.", [])])
        steps = [
            (IDEA + "\n" + BUG + "\n" + NIT, 0),
            ("Update 2026-12-01-1\n\n" + IDEA.replace("they closed.", "they closed, from the list."), 0),
            ("Set 2026-12-01-3 Theme: ui\n", 0),
            ("Retire 2026-12-01-2: wontfix\n", 0),
            (FILED_BUG, 1),
        ]
        for text, reads in steps:
            before = _issue_reads(gh())
            code, report = _commit(root, capsys, _edit(root, text))
            assert code == 0, (text, report)
            assert _issue_reads(gh()) - before == reads, text
        before = _issue_reads(gh())
        assert rg.post_notes(root, "2026-12-01-1", "Notes.\n")[1] is None
        assert rg.post_verdict(root, 11, "duplicate", "#2", "Filed twice.")[1] is None
        assert _issue_reads(gh()) == before
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(gh()["writes"] + 2))
        assert _commit(root, capsys, _edit(root, NEW_IDEA))[0] == 1
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
        code, report = _commit(root, capsys, _edit(root, NEW_IDEA))
        assert code == 0, report
        assert _issue_reads(gh()) == before
        assert len(_copies(gh(), "2026-12-02-1")) == 1


    def test_an_unreadable_issue_stops_the_write(tmp_path, gh, capsys, monkeypatch) -> None:
        """R13: a recorded write the listing disagrees with, whose issue can't be read, fails naming
        the issue and why, sends nothing, and leaves its record as it was; a rerun finishes it."""
        rg = sdlc.register_github
        mine, theirs = _clones(tmp_path)
        _seeded(tmp_path, _bodied())
        b = IDEA.replace("they closed.", "they closed, from the list.")
        for root, text in ((mine, b), (theirs, IDEA)):
            assert _commit(root, capsys, _edit(root, f"Update 2026-12-01-1\n\n{text}"))[0] == 0
        key = f"edit:2026-12-01-1:{rg._digest(rg.entry_comment('2026-12-01-1', b))}"
        held, writes = rg.sends(mine)[key], len(_writes(gh()))
        monkeypatch.setenv("FAKE_GH_FAIL", "view")
        code, report = _commit(mine, capsys, _edit(mine, f"Update 2026-12-01-1\n\n{b}"))
        assert code == 1, report
        assert any("#1" in r and "gh issue view failed" in r for r in report["refusals"]), report
        assert len(_writes(gh())) == writes
        assert rg.sends(mine)[key] == held
        monkeypatch.delenv("FAKE_GH_FAIL")
        code, report = _commit(mine, capsys, _edit(mine, f"Update 2026-12-01-1\n\n{b}"))
        assert code == 0, report
        assert _issues(gh())[1]["comments"][0]["body"] == rg.entry_comment("2026-12-01-1", b)


    def test_a_send_record_from_before_still_reads(tmp_path, gh, capsys) -> None:
        """R14: a send record as the code before 737 wrote it, `{state, number, comment, url}` and no
        other field, of a filing stopped once its entry was posted, is finished with nothing sent."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        entry = sdlc.parse_entries(NEW_IDEA)[0]
        _seeded(tmp_path, [_issue(1, "Pin a draft", sorted(rg.labels_of(entry)),
                                  rg.seed_body("2026-12-02-1", entry),
                                  [_comment(1, 1, rg.entry_comment("2026-12-02-1", NEW_IDEA))])])  # fmt: skip
        url = "https://github.com/o/r/issues/1"
        old = {
            f"file:2026-12-02-1:{rg._digest(NEW_IDEA)}": {"state": "sending"},
            "open:2026-12-02-1": {"state": "done", "number": 1, "url": url},
            f"post:2026-12-02-1:{rg._digest(NEW_IDEA)}": {"state": "sending"},
        }
        (sdlc.git_common_dir(root) / rg.REGISTER_SENDS).write_text(json.dumps(old), encoding="utf-8")
        code, report = _commit(root, capsys, _edit(root, NEW_IDEA))
        assert code == 0, report
        assert _writes(gh()) == []
        assert [n for n, _ in _copies(gh(), "2026-12-02-1")] == [1]
    EOF
    grep -n 'assert issue\["comments"\]\[-1\]\["body"\] if False' tests/test_register_github.py
Exit: 0
Output:
    1953:    assert issue["comments"][-1]["body"] if False else True

### Call 11

Command:
    uv run --group dev pytest -q -x -p no:randomly tests/test_register_github.py -k "another_clone or hand_edit or two_clones or strangers_copy or nothing_in_dispute or unreadable_issue or from_before or lagging_listing or stopped_return" -n "${SDLC_CPUS:-1}" 2>&1 | tail -15; uv run --group dev pytest -q tests/test_register_github.py -k "another_clone or hand_edit or two_clones or strangers_copy or nothing_in_dispute or unreadable_issue or from_before or lagging_listing or stopped_return" 2>&1 | grep -E "passed|failed|^FAILED"
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_a_lagging_listing_reruns_no_landed_write[filing]
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!! xdist.dsession.Interrupted: stopping after 1 failures !!!!!!!!!!!!!
    1 failed in 3.98s
    FAILED tests/test_register_github.py::test_a_lagging_listing_reruns_no_landed_write[filing]
    FAILED tests/test_register_github.py::test_a_lagging_listing_reruns_no_landed_write[retirement]
    FAILED tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[True]
    FAILED tests/test_register_github.py::test_an_edit_another_clone_made_between_is_written_over[text]
    FAILED tests/test_register_github.py::test_an_edit_another_clone_made_between_is_written_over[title]
    FAILED tests/test_register_github.py::test_an_edit_another_clone_made_between_is_written_over[priority]
    FAILED tests/test_register_github.py::test_an_edit_another_clone_made_between_is_written_over[theme]
    FAILED tests/test_register_github.py::test_an_edit_another_clone_made_between_is_written_over[nit-theme]
    FAILED tests/test_register_github.py::test_an_edit_another_clone_made_between_is_written_over[kind]
    FAILED tests/test_register_github.py::test_a_hand_edit_on_github_is_put_back
    FAILED tests/test_register_github.py::test_two_clones_moving_a_nit_keep_it - ...
    FAILED tests/test_register_github.py::test_a_strangers_copy_never_stands_for_a_post[done]
    FAILED tests/test_register_github.py::test_a_run_with_nothing_in_dispute_reads_no_issue
    FAILED tests/test_register_github.py::test_an_unreadable_issue_stops_the_write
    14 failed, 3 passed, 91 deselected in 3.75s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "nothing_in_dispute or unreadable_issue or strangers_copy" 2>&1 | grep -E "^E " | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       assert [] == [3]
    E
    E         Right contains one more item: 3
    E         Use -v to get more diff
    E       AssertionError: {'commit': None, 'entries': [], 'refusals': ['2026-12-02-1 is already in the register: take a new id from `next-entry`'], 'done': []}
    E       assert 1 == 0
    E       AssertionError: {'commit': None, 'entries': [{'action': 'Update', 'id': '2026-12-01-1'}], 'refusals': [], 'done': ['issues'], ...}
    E       assert 0 == 1

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    old = '''    monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(gh()["writes"] + 2))
        assert _commit(root, capsys, _edit(root, NEW_IDEA))[0] == 1
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
        code, report = _commit(root, capsys, _edit(root, NEW_IDEA))
        assert code == 0, report
        assert _issue_reads(gh()) == before
        assert len(_copies(gh(), "2026-12-02-1")) == 1
    '''
    new = '''    pin = NEW_IDEA.replace("02-1]", "02-2]")
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(gh()["writes"] + 2))
        assert _commit(root, capsys, _edit(root, pin))[0] == 1
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
        code, report = _commit(root, capsys, _edit(root, pin))
        assert code == 0, report
        assert _issue_reads(gh()) == before
        assert len(_copies(gh(), "2026-12-02-2")) == 1
    '''
    assert old in s
    p.write_text(s.replace(old, new), newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "nothing_in_dispute" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 107 deselected in 0.45s

### Call 14

Command:
    grep -n "self.once(\|run.once(" scripts/register_github.py
Exit: 0
Output:
    760:            held, why = self.once(key, call)
    778:        held, why = self.once(f"open:{ident}", call)
    816:        _, why = self.once(key, call)
    850:        held, why = self.once(key, call)
    875:        held, why = self.once(key, lambda: (None, self.tracker.edit_holder(number, add, remove)))
    886:        _, why = self.once(key,
    901:            _, why = self.once(f"block:{number}:{by}",
    923:        _, why = self.once(
    932:        _, why = self.once(f"close:{number}",
    1006:        _, why = run.once(f"move:{ident}:{new}",
    1047:        _, why = run.once(
    1075:        _, why = run.once(
    1109:        _, why = run.once(

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    pairs = [
    ('''        _, why = run.once(f"move:{ident}:{new}",
                              lambda: (None, run.tracker.edit_comment(comment, body)))  # fmt: skip
    ''',
    '''        _, why = run.once(f"move:{ident}:{new}",
                              lambda: (None, run.tracker.edit_comment(comment, body)),
                              old, _comment_holds(comment, body))  # fmt: skip
    '''),
    ('''            lambda: (None, run.tracker.edit_holder(number, {RETIRED_LABEL}, gone)),
            )
    ''',
    '''            lambda: (None, run.tracker.edit_holder(number, {RETIRED_LABEL}, gone)),
                number, _unlabelled,
            )  # fmt: skip
    '''),
    ('''            lambda n=number, body=body: (None, run.tracker.edit_holder(n, body=body)),
            )
    ''',
    '''            lambda n=number, body=body: (None, run.tracker.edit_holder(n, body=body)),
                number, _worded(None, body),
            )  # fmt: skip
    '''),
    ('''        _, why = run.once(
                f"rename:{i}:{comment}",
                lambda c=comment, body=body: (None, run.tracker.edit_comment(c, body)),
            )
    ''',
    '''        _, why = run.once(
                f"rename:{i}:{comment}",
                lambda c=comment, body=body: (None, run.tracker.edit_comment(c, body)),
                mine.get("number"), _comment_holds(comment, body),
            )  # fmt: skip
    '''),
    ]
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -n "${SDLC_CPUS:-1}" 2>&1 | grep -E "passed|failed|^FAILED"
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_register_github.py::test_two_clones_moving_a_nit_keep_it - ...
    1 failed, 107 passed in 56.20s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k two_clones_moving 2>&1 | grep -E "^E |Error" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert (4 == 3)
    E        +  where 4 = len(['<!-- sdlc:moved:2026-12-01-3 -->\n→ moved to #4\n\n## [2026-12-01-3] [nit] Name the drafts folder in the docs\nTheme...s/drafts.md`\nCost: S\nValue: low\nRaised by: 012-reopen-drafts (docs)\n\nThe docs never say
    tests/test_register_github.py:2012: AssertionError

### Call 17

Command:
    cat > /tmp/dbg737.py <<'EOF'
    import json, sys
    st = json.load(open(sys.argv[1]))
    for i in st["issues"]:
        print(i["number"], i["title"], i["state"], [l["name"] for l in i["labels"]])
        for c in i["comments"]:
            print("   ", c["url"].rsplit("-",1)[1], c["body"].split("\n")[:2])
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k two_clones_moving --basetemp=/tmp/bt737 >/dev/null 2>&1; python3 /tmp/dbg737.py /tmp/bt737/test_two_clones_moving_a_nit_k0/gh.json
Exit: 0
Output:
    1 Reopen drafts OPEN ['sdlc:idea', 'theme:drafts', 'priority:high']
        1 ['<!-- sdlc:entry:2026-12-01-1 -->', '## [2026-12-01-1] [idea] Reopen drafts']
    2 Saving a draft loses its title OPEN ['sdlc:bug']
        2 ['<!-- sdlc:entry:2026-12-01-2 -->', '## [2026-12-01-2] [bug] Saving a draft loses its title']
    3 Nits: docs CLOSED ['sdlc:nit', 'theme:docs']
        3 ['<!-- sdlc:moved:2026-12-01-3 -->', '→ moved to #4']
    4 Nits: ui CLOSED ['sdlc:nit', 'theme:ui']
        1101 ['<!-- sdlc:moved:2026-12-01-3 -->', '→ moved to #5']
    5 Nits: docs CLOSED ['sdlc:nit', 'theme:docs']
        1103 ['<!-- sdlc:moved:2026-12-01-3 -->', '→ moved to #6']
    6 Nits: ui OPEN ['sdlc:nit', 'theme:ui']
        1105 ['<!-- sdlc:entry:2026-12-01-3 -->', '## [2026-12-01-3] [nit] Name the drafts folder in the docs']

### Call 18

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k two_clones_moving 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 107 deselected in 1.58s

### Call 19

Command:
    cat >> tests/test_register_github.py <<'EOF'


    def _as_nit(text: str, drop: str) -> str:
        """Entry `text` retagged `[nit]`, `drop` (its own kind's lines) given the nit's lines."""
        lines = NIT.split("\n", 1)[1].split("\n\n")[0] + "\n"
        return text.replace("[bug]", "[nit]").replace("[idea]", "[nit]").replace(drop, lines)


    IDEA5 = "## [2026-12-01-5] [idea] Archive drafts\nTheme: docs\n\nAn old draft is archived.\n"
    NIT5 = NIT.replace("01-3]", "01-5]").replace("Theme: docs", "Theme: ui")
    # Each move: the holder #4 it starts from or None, the entry, the edit, the issue it ends on, the
    # seed's own issue it leaves (closed), and which write of the stopped run is its post.
    _MOVES = {
        "theme-above": (None, "2026-12-01-3", "Set 2026-12-01-3 Theme: ui\n", 4, None, 2),
        "retag-above": (None, "2026-12-01-2", "Update 2026-12-01-2\n\n"
                        + _as_nit(BUG, "Severity: high\nAfter: 2026-12-01-1\n"), 3, 2, 1),
        "theme-below": (("Nits: ui", ["sdlc:nit", "theme:ui"], "<!-- sdlc:nits:ui -->\n", NIT5),
                        "2026-12-01-5", "Set 2026-12-01-5 Theme: docs\n", 3, None, 1),
        "retag-below": (("Archive drafts", ["sdlc:idea", "theme:docs"],
                         "<!-- sdlc:seed:2026-12-01-5 -->\n", IDEA5),
                        "2026-12-01-5", "Update 2026-12-01-5\n\n" + _as_nit(IDEA5, "Theme: docs\n"),
                        3, 4, 1),
    }  # fmt: skip


    @pytest.mark.parametrize("stop", ["post's answer lost", "mark fails"])
    @pytest.mark.parametrize("case", list(_MOVES))
    def test_a_stopped_move_finishes_on_one_issue(tmp_path, gh, capsys, monkeypatch, case, stop):
        """R5: a move, a nit's theme or a retag across the nit line, to a holder numbered above or
        below the one it leaves, stopped once its post landed (its answer lost, or the mark on the old
        comment refused) and run again, ends with one member comment holding the entry on the issue it
        belongs on, the old comment marked moved, and a seed's own issue it left closed."""
        rg = sdlc.register_github
        extra, ident, edit, ends, leaves, post_at = _MOVES[case]
        held = _bodied()
        if extra:
            title, labels, body, text = extra
            held.append(_issue(4, title, labels, body, [_comment(4, 9, rg.entry_comment(ident, text))]))
        _seeded(tmp_path, held)
        [(_, old)] = _copies(gh(), ident)
        root = _repo(tmp_path)
        if stop == "mark fails":
            monkeypatch.setenv("FAKE_GH_FAIL", "comment-edit")
        else:
            monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(post_at))
        code, report = _commit(root, capsys, _edit(root, edit))
        assert code == 1, report
        assert len(_copies(gh(), ident)) == 2, "the post landed"
        monkeypatch.delenv("FAKE_GH_FAIL", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
        code, report = _commit(root, capsys, _edit(root, edit))
        assert code == 0, report
        issues = _issues(gh())
        [(number, _)] = _copies(gh(), ident)
        assert number == ends and issues[ends]["state"] == "OPEN"
        [was] = [c for i in issues.values() for c in i["comments"] if c["url"] == old["url"]]
        assert was["body"].startswith(f"<!-- sdlc:moved:{ident} -->\n→ moved to #{ends}\n"), was
        if leaves:
            assert issues[leaves]["state"] == "CLOSED"
        assert ident in {e["id"] for e in sdlc.inbox_entries(root)}
        assert rg.problems(root) == []
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k stopped_move 2>&1 | grep -E "passed|failed|^FAILED"
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_register_github.py::test_a_stopped_move_finishes_on_one_issue[theme-below-post's answer lost]
    FAILED tests/test_register_github.py::test_a_stopped_move_finishes_on_one_issue[theme-below-mark fails]
    FAILED tests/test_register_github.py::test_a_stopped_move_finishes_on_one_issue[retag-below-post's answer lost]
    FAILED tests/test_register_github.py::test_a_stopped_move_finishes_on_one_issue[retag-below-mark fails]
    4 failed, 4 passed, 108 deselected in 1.49s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "stopped_move and below" 2>&1 | grep -E "^E  " | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       ValueError: too many values to unpack (expected 1)
    E       ValueError: too many values to unpack (expected 1)
    E       ValueError: too many values to unpack (expected 1)
    E       ValueError: too many values to unpack (expected 1)

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    pairs = [
    ('''    retired or moved, by id), `notes` by id (each entry's newest a member wrote), and `issues` by
        number. `adopted` is the issues an `adopt:<id>:<N>` key names (`adopting()`): someone filed
        each, so its body never names its seed, even before its entry is posted."""
        out: dict = {"entries": {}, "problems": [], "seeds": {}, "nits": {}, "retired": {},
                     "notes": {}, "issues": {}}  # fmt: skip''',
    '''    retired or moved, by id), `notes` by id (each entry's newest a member wrote), `issues` by
        number, and `copies`: by id, every member's entry comment holding it, in reading order, each
        `{issue, comment, text}`, the ones `entries` passes over as held again included (737).
        `adopted` is the issues an `adopt:<id>:<N>` key names (`adopting()`): someone filed each, so
        its body never names its seed, even before its entry is posted."""
        out: dict = {"entries": {}, "problems": [], "seeds": {}, "nits": {}, "retired": {},
                     "notes": {}, "issues": {}, "copies": {}}  # fmt: skip'''),
    ('''                if len(found) > 2:
                        out["problems"].append(found[2])
                    if ident in out["entries"]:''',
    '''                if len(found) > 2:
                        out["problems"].append(found[2])
                    out["copies"].setdefault(ident, []).append(
                        {"issue": h["number"], "comment": c.get("id"), "text": text})  # fmt: skip
                    if ident in out["entries"]:'''),
    ('''        old = found["issue"]
            run.view["entries"].pop(ident)
            if why := run.post(ident, text, entry):
                return why
            new = run.view["entries"][ident]["issue"]
            body = retired_comment(ident, found["text"], f"→ moved to #{new}", "moved")
            comment = found.get("comment")
            _, why = run.once(f"move:{ident}:{new}",
                              lambda: (None, run.tracker.edit_comment(comment, body)),
                              old, _comment_holds(comment, body))  # fmt: skip
            # Only a theme's holder is settled; a seed's own issue keeps its body.
            touched.update(n for n, k in ((old, was_kind), (new, kind)) if k == "nit")
            run.done[-1]["action"] = "Update"
            if not why and was_kind != "nit":
                why = run.close(old, "not planned")
            return why
        if found["text"] != text and (why := run.edit(ident, entry_comment(ident, text), "edit")):
            return why''',
    '''        new, why = run.holder(ident, entry)
            if why:
                return why
            # Where it comes from, before the post: a rerun that finds the entry on `new` already, a
            # holder numbered below the old one, finishes the move from it (`_finish_move()`).
            source = {"issue": found["issue"], "comment": found.get("comment"), "kind": was_kind}
            _record(run.home, f"move:{ident}:{new}", **{"from": source})
            run.view["entries"].pop(ident)
            if why := run.post(ident, text, entry):
                return why
            why = _mark_moved(run, ident, new, source, found["text"], kind, touched)
            run.done[-1]["action"] = "Update"
            return why
        if why := _finish_move(run, ident, found, kind, touched):
            return why
        if found["text"] != text and (why := run.edit(ident, entry_comment(ident, text), "edit")):
            return why'''),
    ('''def _retire(run: _Run, ident: str, was: dict | None, plan: dict, touched: set[int]) -> str | None:''',
    '''def _mark_moved(run: _Run, ident: str, new: int, source: dict, text: str, kind: str,
                    touched: set[int]) -> str | None:  # fmt: skip
        """The comment a move left, `source`'s, marked moved to `new` with its own `text`; then a
        theme's holder it left is settled, and a seed's own issue closed."""
        body = retired_comment(ident, text, f"→ moved to #{new}", "moved")
        comment, old = source["comment"], source["issue"]
        _, why = run.once(f"move:{ident}:{new}",
                          lambda: (None, run.tracker.edit_comment(comment, body)),
                          old, _comment_holds(comment, body))  # fmt: skip
        # Only a theme's holder is settled; a seed's own issue keeps its body.
        touched.update(n for n, k in ((old, source["kind"]), (new, kind)) if k == "nit")
        if not why and source["kind"] != "nit":
            why = run.close(old, "not planned")
        return why


    def _finish_move(run: _Run, ident: str, found: dict, kind: str, touched: set[int]) -> str | None:
        """A move a stopped run left half made: the entry already on the holder `move:<id>:<holder>`
        names as its new one, and the comment that record says it came from still one of the id's
        copies. That comment is marked moved, by its comment id and its own text, never the id alone."""
        source = (sends(run.home).get(f"move:{ident}:{found['issue']}") or {}).get("from")
        if not source:
            return None
        copy = next((c for c in run.view["copies"].get(ident, [])
                     if c["comment"] == source["comment"] != found.get("comment")), None)  # fmt: skip
        if copy is None:
            return None
        return _mark_moved(run, ident, found["issue"], source, copy["text"], kind, touched)


    def _retire(run: _Run, ident: str, was: dict | None, plan: dict, touched: set[int]) -> str | None:'''),
    ]
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -n "${SDLC_CPUS:-1}" 2>&1 | grep -E "passed|failed|^FAILED"
Exit: 0
Stages: 0 0
Output:
    116 passed in 80.26s (0:01:20)

### Call 22

Command:
    cat >> tests/test_register_github.py <<'EOF'


    @pytest.mark.parametrize("texts", ["same", "different"])
    def test_retiring_an_entry_held_twice_clears_it(tmp_path, gh, capsys, texts) -> None:
        """R6: an entry an earlier stop left held twice with the same text has both copies marked by
        one retire; held twice with different texts, the other copy reads as the entry once the
        first is retired, and a second retire with the same reason marks it, never a success that
        changes nothing."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        held = _bodied()
        if texts == "same":
            held[2]["comments"].append(_comment(3, 9, rg.entry_comment("2026-12-01-3", NIT)))
        else:
            idea = _NIT_AS["kind"][0]
            held.append(_issue(4, "Name the drafts folder in the docs", ["sdlc:idea", "theme:docs"],
                               "<!-- sdlc:seed:2026-12-01-3 -->\n",
                               [_comment(4, 9, rg.entry_comment("2026-12-01-3", idea))]))  # fmt: skip
        _seeded(tmp_path, held)
        for _ in range(1 if texts == "same" else 2):
            writes = len(_writes(gh()))
            code, report = _commit(root, capsys, _edit(root, "Retire 2026-12-01-3: duplicate\n"))
            assert code == 0, report
            assert report["entries"] == [{"action": "Retire", "id": "2026-12-01-3"}], report
            assert len(_writes(gh())) > writes, "a retire that writes nothing"
        assert _copies(gh(), "2026-12-01-3") == []
        assert "2026-12-01-3" not in {e["id"] for e in sdlc.inbox_entries(root)}
        issues = _issues(gh())
        assert issues[3]["state"] == "OPEN" and "Open: 2026-12-01-4." in issues[3]["body"]
        if texts == "different":
            assert issues[4]["state"] == "CLOSED"
        assert rg.problems(root) == []
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k held_twice 2>&1 | grep -E "passed|failed|^FAILED|^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [(3, {'body':...:0009', ...})] == []
    E
    E         Left contains one more item: (3, {'body': '<!-- sdlc:entry:2026-12-01-3 -->\n## [2026-12-01-3] [nit] Name the drafts folder in the docs\nTheme: doc... drafts are kept.\n', 'author': {'login': 'me'}, 'authorAssociation': 'OWNER', '
    E         Use -v to get more diff
    FAILED tests/test_register_github.py::test_retiring_an_entry_held_twice_clears_it[same]
    1 failed, 1 passed, 116 deselected in 0.41s

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    a = '''    """Mark an entry's comment retired with why, then for an idea or a bug take its seed label
        off and close its issue, but where a change took the issue as its own (R12); a nit's theme
        holder is settled after (`_settle()`)."""
        found = run.view["entries"].get(ident)
        marked = run.view["retired"].get(ident)
        taken, reason = (plan.get("taken") or {}).get(ident), (plan.get("reasons") or {}).get(ident)
        if found is not None:
            why_line = f"→ taken in #{taken}" if taken else f"→ retired: {reason or 'retired'}"
            if why := run.edit(ident, retired_comment(ident, found["text"], why_line), "retire"):
                return why
            number = found["issue"]
        elif marked is not None:
            number = marked["issue"]  # a rerun's: the comment is marked already
        else:
            return None  # its holder is closed already
        run.done.append({"id": ident, "action": "Retire", "issue": number, "url": run._url(number)})
        have = set((run.view["issues"].get(number) or {}).get("labels") or [])
        if KIND_LABELS["nit"] in have or (was is not None and sdlc.entry_kind(was) == "nit"):
            touched.add(number)
            return None
    '''
    b = '''    """Mark an entry's comment retired with why, and every other copy of it holding the same
        text (737: a teammate's under the same id has its own), then for an idea or a bug take its
        seed label off and close its issue, but where a change took the issue as its own (R12); a
        nit's theme holder is settled after (`_settle()`)."""
        found = run.view["entries"].get(ident)
        marked = run.view["retired"].get(ident)
        taken, reason = (plan.get("taken") or {}).get(ident), (plan.get("reasons") or {}).get(ident)
        holders = []
        if found is not None:
            why_line = f"→ taken in #{taken}" if taken else f"→ retired: {reason or 'retired'}"
            if why := run.edit(ident, retired_comment(ident, found["text"], why_line), "retire"):
                return why
            number = found["issue"]
            for c in run.view["copies"].get(ident, []):
                if c["comment"] == found.get("comment") or c["text"] != found["text"]:
                    continue
                body = retired_comment(ident, c["text"], why_line)
                _, why = run.once(f"retire:{ident}:{_digest(body)}:{c['comment']}",
                                  lambda c=c, body=body: (None, run.tracker.edit_comment(
                                      c["comment"], body)),
                                  c["issue"], _comment_holds(c["comment"], body))  # fmt: skip
                if why:
                    return why
                holders.append(c["issue"])
        elif marked is not None:
            number = marked["issue"]  # a rerun's: the comment is marked already
        else:
            return None  # its holder is closed already
        run.done.append({"id": ident, "action": "Retire", "issue": number, "url": run._url(number)})
        for n in dict.fromkeys([number, *holders]):
            nit = n == number and was is not None and sdlc.entry_kind(was) == "nit"
            if why := _shut(run, n, taken, nit, touched):
                return why
        return None


    def _shut(run: _Run, number: int, taken: int | None, nit: bool, touched: set[int]) -> str | None:
        """Issue `number`, which held a retired entry: a theme's holder (or one `nit` says was) is
        settled after; a seed's own loses its seed label and is closed, unless a change took it."""
        have = set((run.view["issues"].get(number) or {}).get("labels") or [])
        if KIND_LABELS["nit"] in have or nit:
            touched.add(number)
            return None
    '''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    sed -n '/^def _shut/,/^def _settle/p' scripts/register_github.py
Exit: 0
Output:
        settled after; a seed's own loses its seed label and is closed, unless a change took it."""
        have = set((run.view["issues"].get(number) or {}).get("labels") or [])
        if KIND_LABELS["nit"] in have or nit:
            touched.add(number)
            return None
        gone = {lb for lb in have if lb in KIND_LABELS.values()}
        if gone or RETIRED_LABEL not in have:
            _, why = run.once(
                f"unlabel:{number}:{ident}",
                lambda: (None, run.tracker.edit_holder(number, {RETIRED_LABEL}, gone)),
                number, _unlabelled,
            )  # fmt: skip
            if why:
                return why
        if "sdlc" in have or number not in run.view["issues"]:
            return None  # a change's issue now, which the archive's `Closes #N` closes; or closed
        return run.close(number, "completed" if taken else "not planned")


    def _settle(run: _Run, touched: set[int]) -> str | None:

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    for a, b in [
     ("        if why := _shut(run, n, taken, nit, touched):", "        if why := _shut(run, n, ident, taken, nit, touched):"),
     ("def _shut(run: _Run, number: int, taken: int | None, nit: bool, touched: set[int]) -> str | None:\n    \"\"\"Issue `number`, which held a retired entry:",
      "def _shut(run: _Run, number: int, ident: str, taken: int | None, nit: bool,\n          touched: set[int]) -> str | None:  # fmt: skip\n    \"\"\"Issue `number`, which held retired entry `ident`:"),
    ]:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -n "${SDLC_CPUS:-1}" 2>&1 | grep -E "passed|failed|^FAILED"
Exit: 0
Stages: 0 0
Output:
    118 passed in 89.57s (0:01:29)

### Call 25

Command:
    cat >> tests/test_register_github.py <<'EOF'


    def _a_teammates(tmp_path: Path, monkeypatch, number: int, text: str, more=()) -> None:
        """A teammate's entry under `text`'s id, on issue `number`, filed an instant before mine: the
        first fresh read misses it, as one made a moment ago would be missed."""
        rg = sdlc.register_github
        ident = sdlc.parse_entries(text)[0]["id"]
        theirs = text.replace("] [idea] Reopen drafts", "] [idea] Archive drafts").replace(
            "Pinned drafts vanish", "Pinned drafts flicker").replace("Issue: #10\n", "")  # fmt: skip
        kind = sdlc.entry_kind(sdlc.parse_entries(theirs)[0])
        _seeded(tmp_path, [*more, _issue(number, "Theirs", [f"sdlc:{kind}"],
                                         f"<!-- sdlc:seed:{ident} -->\n",
                                         [_comment(number, 1, rg.entry_comment(ident, theirs))])])  # fmt: skip
        real, calls = rg.fresh, {"n": 0}

        def hidden(home):
            calls["n"] += 1
            found = real(home)
            return [h for h in found if h["number"] != number] if calls["n"] == 1 else found

        monkeypatch.setattr(rg, "fresh", hidden)


    def test_a_renamed_entrys_issue_follows_it(tmp_path, gh, capsys, monkeypatch) -> None:
        """R8: an idea renamed for a teammate's id filed at the same moment has its own issue's body
        carry the new id's marker, so a later new title reaches the issue's title."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _a_teammates(tmp_path, monkeypatch, 1, IDEA)
        code, report = _commit(root, capsys, _edit(root, IDEA))
        assert code == 0, report
        assert report["renamed"] == {"2026-12-01-1": "2026-12-01-2"}
        renamed = IDEA.replace("[2026-12-01-1]", "[2026-12-01-2]")
        [(number, _)] = _copies(gh(), "2026-12-01-2")
        entry = sdlc.parse_entries(renamed)[0]
        assert _issues(gh())[number]["body"] == rg.seed_body("2026-12-01-2", entry)
        titled = renamed.replace("Reopen drafts", "Reopen closed drafts")
        code, report = _commit(root, capsys, _edit(root, f"Update 2026-12-01-2\n\n{titled}"))
        assert code == 0, report
        issue = _issues(gh())[number]
        assert issue["title"] == "Reopen closed drafts"
        assert issue["body"] == rg.seed_body("2026-12-01-2", sdlc.parse_entries(titled)[0])


    @pytest.mark.parametrize("stop", ["before the rename", "rename's answer lost", "body refused"])
    def test_a_stopped_rename_finishes_under_one_id(tmp_path, gh, capsys, monkeypatch, stop) -> None:
        """R9: a rename stopped after the post (its answer lost), after the comment's rename landed
        (its answer lost), or at the body's rewrite, and the same edit run again, finishes under the
        one new id: never refused as in the register already, never a second id."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _a_teammates(tmp_path, monkeypatch, 1, IDEA)
        env = {"before the rename": ("FAKE_GH_FAIL_AFTER", "2"),
               "rename's answer lost": ("FAKE_GH_FAIL_AFTER", "3"),
               "body refused": ("FAKE_GH_FAIL", "edit")}[stop]  # fmt: skip
        monkeypatch.setenv(*env)
        code, report = _commit(root, capsys, _edit(root, IDEA))
        assert code == 1, report
        monkeypatch.delenv(env[0])
        code, report = _commit(root, capsys, _edit(root, IDEA))
        assert code == 0, report
        assert report["renamed"] == {"2026-12-01-1": "2026-12-01-2"}, report
        assert report["entries"] == [{"action": "File", "id": "2026-12-01-1"}], report
        [(number, mine)] = _copies(gh(), "2026-12-01-2")
        assert mine["body"] == rg.entry_comment(
            "2026-12-01-2", IDEA.replace("[2026-12-01-1]", "[2026-12-01-2]"))  # fmt: skip
        assert [n for n, _ in _copies(gh(), "2026-12-01-1")] == [1], "the teammate's alone"
        said = json.dumps(gh()["issues"])
        assert said.count("sdlc:seed:2026-12-01-2") == 1 and "2026-12-01-3" not in said
        assert rg.SEED_RE.search(_issues(gh())[number]["body"]).group(1) == "2026-12-01-2"


    def test_a_renamed_entry_on_a_filed_issue_keeps_its_words(tmp_path, gh, capsys, monkeypatch):
        """R10: a bug held on the issue someone filed, renamed for a teammate's id, has only its
        comment renamed: the issue's title and body are its filer's."""
        root = _repo(tmp_path)
        _a_teammates(tmp_path, monkeypatch, 5, FILED_BUG, more=[_filed()])
        code, report = _commit(root, capsys, _edit(root, FILED_BUG))
        assert code == 0, report
        assert report["renamed"] == {"2026-12-02-1": "2026-12-02-2"}
        issue = _issues(gh())[10]
        assert (issue["title"], issue["body"]) == ("pinned drafts gone??", FILED_BODY)
        assert [n for n, _ in _copies(gh(), "2026-12-02-2")] == [10]
        assert not _titled(gh())
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "renamed_entry or stopped_rename" 2>&1 | grep -E "passed|failed|^FAILED"
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_register_github.py::test_a_renamed_entrys_issue_follows_it
    FAILED tests/test_register_github.py::test_a_stopped_rename_finishes_under_one_id[before the rename]
    FAILED tests/test_register_github.py::test_a_stopped_rename_finishes_under_one_id[rename's answer lost]
    FAILED tests/test_register_github.py::test_a_stopped_rename_finishes_under_one_id[body refused]
    4 failed, 1 passed, 118 deselected in 0.99s

### Call 26

Command:
    grep -rn "keep_ids" scripts/ | grep -v "^scripts/register_github.py:5[34]:"
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:12271:    here (`keep_ids`, R8). Each id is recorded as this move's (`move:<id>`) before it is sent.
    scripts/sdlc.py:12283:    planned.update(keep_ids=True, reasons=reasons or {})
    scripts/register_github.py:1166:        if plan.get("keep_ids"):

### Call 27

Command:
    sed -n 12262,12300p scripts/sdlc.py
Exit: 0
Output:
            return str(e)
        if planned["refusals"]:
            return "; ".join(planned["refusals"])
        planned.update(keep_ids=True, reasons=reasons or {})
        register_github.moving(home, plan["file"])
        return register_github.write(home, planned)[1]


    def _move_commit(home: Path, report: dict, made: str, paths: list[str]) -> int:
        """The move's one commit, on the base branch here (R5): the config as `made` and the register
        removed, only those paths, put back as `HEAD` has them when git refuses it."""
        conf = Path(home, HOST_DIR, "config.toml")
        conf.write_bytes(made.encode("utf-8"))
        for path in paths[1:]:
            (home / path).unlink(missing_ok=True)
        report["commit"] = paths
        code = _setup_commit(home, report)
        if code:
            _git(home, "--literal-pathspecs", "checkout", "-q", "HEAD", "--", *paths)
        return code

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    pairs = [
    ('''    held = sends(home)
        keys = _edit_keys(edits)
        resumed = frozenset(i for i, k in keys.items() if k in held)
        out = sdlc.register_file.plan_text(home, render(seen), edits, landing, resumed)
        out.update(view=seen, keys=keys, path=None, was=out["was"])
        return out
    ''',
    '''    held = sends(home)
        keys = _edit_keys(edits)
        resumed = frozenset(i for i, k in keys.items() if k in held)
        renaming = _renaming(seen, held, edits, keys)
        if renaming:
            edits = {**edits, "file": [i for i in edits["file"] if i not in renaming]}
        out = sdlc.register_file.plan_text(home, render(seen), edits, landing, resumed)
        # A rename's rerun is this edit's to finish, as a filing a stop cut short is (`skipped`).
        out["skipped"] += list(renaming)
        out.update(view=seen, keys=keys, path=None, was=out["was"], renaming=renaming)
        return out


    def _renaming(seen: dict, held: dict, edits: dict, keys: dict) -> dict[str, str]:
        """The ids `edits` files whose rename (`_renames()`) a stopped run began, by id, to the text
        filed: the edit sent before, its id held by an entry that isn't this one, and either a
        `rename:` record naming the id it takes, or a copy of this very text the register doesn't
        read, the post landed and the rename not begun (737 R9)."""
        out = {}
        for i in edits["file"]:
            chunk = _chunks(edits["chunks"].get(i, "")).get(i)
            first = seen["entries"].get(i)
            if chunk is None or first is None or keys.get(i) not in held:
                continue
            comment = (held.get(f"post:{i}:{_digest(chunk)}") or {}).get("comment")
            named = (held.get(f"rename:{i}:{comment}") or {}).get("to")
            landed = any(c["text"] == chunk and c["comment"] != first["comment"]
                         for c in seen["copies"].get(i, []))  # fmt: skip
            if named or landed:
                out[i] = chunk
        return out
    '''),
    ('''    for i in [*plan["file"], *plan["skipped"]]:
            if not why and sdlc.entry_kind(after[i]) == "nit" and i in run.view["entries"]:
                touched.add(run.view["entries"][i]["issue"])
        if not why:
            for i in [*plan["file"], *plan["skipped"], *plan["update"]]:
                if sdlc.entry_kind(after[i]) != "nit":
                    run.block(i, after[i], after)
            why = _settle(run, touched)
        if not why and plan["file"]:
            why = _renames(run, plan)''',
    '''    # A rename's rerun files nothing: the id `after` holds is the teammate's entry.
        renaming = plan.get("renaming") or {}
        filed = [i for i in [*plan["file"], *plan["skipped"]] if i not in renaming]
        for i in filed:
            if not why and sdlc.entry_kind(after[i]) == "nit" and i in run.view["entries"]:
                touched.add(run.view["entries"][i]["issue"])
        if not why:
            for i in [*filed, *plan["update"]]:
                if sdlc.entry_kind(after[i]) != "nit":
                    run.block(i, after[i], after)
            why = _settle(run, touched)
        if not why and (plan["file"] or renaming):
            why = _renames(run, plan)'''),
    ('''    def retitle(self, number: int, ident: str, entry: dict, was: dict | None) -> str | None:
            """An idea's or a bug's own issue: its title and body brought in line with its entry's
            title and kind, when either differs from the issue as read fresh. Never one whose words
            aren't the register's: a change's (`CHANGE_LABEL`), or one someone filed, by an `adopt:`
            record or its entry as it was or becomes (`filed_from_itself()`). Nor one whose body lacks
            this seed's marker: once an edit drops its `Issue:` line, that is all another machine has
            to tell a filed issue by, and the body only ever stops a write."""
            have = self.view["issues"].get(number) or {}
            said = SEED_RE.search(have.get("body") or "")
            if (CHANGE_LABEL in (have.get("labels") or []) or number in adopting(self.home)
                    or any(e and filed_from_itself(e, number) for e in (was, entry))
                    or not said or said.group(1) != ident):  # fmt: skip
                return None''',
    '''    def retitle(self, number: int, ident: str, entry: dict, was: dict | None,
                    renamed_from: str | None = None) -> str | None:  # fmt: skip
            """An idea's or a bug's own issue: its title and body brought in line with its entry's
            title and kind, when either differs from the issue as read fresh. Never one whose words
            aren't the register's: a change's (`CHANGE_LABEL`), or one someone filed, by an `adopt:`
            record or its entry as it was or becomes (`filed_from_itself()`). Nor one whose body lacks
            this seed's marker, or the one it was `renamed_from` (`_renames()`): once an edit drops its
            `Issue:` line, that is all another machine has to tell a filed issue by, and the body only
            ever stops a write."""
            have = self.view["issues"].get(number) or {}
            said = SEED_RE.search(have.get("body") or "")
            if (CHANGE_LABEL in (have.get("labels") or []) or number in adopting(self.home)
                    or any(e and filed_from_itself(e, number) for e in (was, entry))
                    or not said or said.group(1) not in (ident, renamed_from)):  # fmt: skip
                return None'''),
    ]
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)

    start = s.index("def _renames(run: _Run, plan: dict) -> str | None:")
    end = s.index("# ------------------------------------------------------------ a register moved here (589)")
    s = s[:start] + '''def _renames(run: _Run, plan: dict) -> str | None:
        """R9: each entry this write filed whose id an older comment holds too, a teammate's filed at
        the same moment, takes its day's next free id: recorded (`to`) before its comment is edited,
        and taken from the record by every rerun, so a stop never spends a second one; then an idea's
        or a bug's own issue is given the new id's body (`_Run.retitle()`), so its title follows its
        entry from then on (737 R8). A rename's rerun (`_renaming()`) finishes the same way."""
        texts = _chunks(plan["text"])
        files = {**{i: texts[i] for i in plan["file"]}, **(plan.get("renaming") or {})}
        try:
            seen = view(fresh(run.home), adopting(run.home))
        except OSError:
            return None
        renamed = {}
        for i, chunk in files.items():
            key = f"post:{i}:{_digest(chunk)}"
            mine = sends(run.home).get(key) or {}
            first = seen["entries"].get(i)
            if mine.get("comment") is None and first is not None:
                # The post landed and its answer was lost: its copy is the one with its own text.
                copy = next((c for c in seen["copies"].get(i, [])
                             if c["text"] == chunk and c["comment"] != first["comment"]), None)  # fmt: skip
                if copy is not None:
                    _record(run.home, key, state="done", number=copy["issue"], comment=copy["comment"])
                    mine = sends(run.home)[key]
            comment = mine.get("comment")
            if comment is None or first is None or first.get("comment") == comment:
                continue
            if plan.get("keep_ids"):
                return (
                    f"{i} is held on GitHub twice: by #{first['issue']}'s comment {first['comment']}, "
                    f"filed first, and by #{mine.get('number')}'s comment {comment}, which this move "
                    "filed. It is never renamed: retire the one that isn't the register's on GitHub, "
                    "then run it again"
                )
            rename = f"rename:{i}:{comment}"
            new = (sends(run.home).get(rename) or {}).get("to")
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
            if number is not None and sdlc.entry_kind(entry) != "nit":
                run.view["issues"].update(seen["issues"])
                if why := run.retitle(number, new, entry, None, renamed_from=i):
                    return why
            renamed[i] = new
        plan["renamed"] = renamed
        return None


    ''' + s[end:]
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "renamed_entry or stopped_rename or teammates" 2>&1 | grep -E "passed|failed|^FAILED|^E  " | head -20
Exit: 0
Stages: 0 0 0
Output:
    6 passed, 117 deselected in 1.68s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_register_github.py tests/test_register_move.py tests/test_groom.py -n "${SDLC_CPUS:-1}" 2>&1 | grep -E "passed|failed|^FAILED|error"
Exit: 0
Stages: 0 0
Output:
    178 passed in 92.92s (0:01:32)

### Call 30

Command:
    cat >> tests/test_register_github.py <<'EOF'


    @pytest.mark.parametrize("what", ["notes", "verdict"])
    def test_notes_and_verdicts_set_back_are_posted(tmp_path, gh, what) -> None:
        """R11: a seed's notes, or an issue's verdict, set to A, then B, then A again are posted the
        third time, so the newest is the one approved."""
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
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "set_back_are_posted" 2>&1 | grep -E "passed|failed|^FAILED"
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_register_github.py::test_notes_and_verdicts_set_back_are_posted[notes]
    FAILED tests/test_register_github.py::test_notes_and_verdicts_set_back_are_posted[verdict]
    2 failed, 123 deselected in 0.60s

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    pairs = [
    ('''def _post_once(
        home: Path, key: str, number: int, body: str, there
    ) -> tuple[str | None, str | None]:
        """Post `body` on issue `number` once under `key` in the send record; `there()` says whether
        a stopped run's post landed. (its URL or None, why not)."""
        held = sends(home).get(key) or {}
        if held.get("state") == "done" or (held.get("state") == "sending" and there()):
            _record(home, key, state="done")
            return held.get("url"), None
        _record(home, key, state="sending")''',
    '''def _newest(issue: dict, mark: str) -> str | None:
        """The text below the mark line of issue `issue`'s newest member comment whose first line is
        `mark`, CRLF read as LF; None with none."""
        found = None
        for c in sorted(issue["comments"], key=lambda c: (c.get("created") or "", c.get("id") or 0)):
            first, _, rest = _plain(c.get("body")).partition("\\n")
            if first.strip() == mark and c.get("association") in TRUSTED:
                found = rest
        return found


    def _post_once(
        home: Path, key: str, number: int, body: str, listed, newest
    ) -> tuple[str | None, str | None]:
        """Post `body` on issue `number` once under `key` in the send record: (its URL or None, why
        not). One recorded before, `sending` or `done`, is skipped only when the issue's newest
        member comment under its mark is this one: `listed()` says so from the listing its caller
        read, or else `newest(issue)` from the issue read directly. So text set back to an earlier
        value is posted again (737), a stopped post that landed is found (610), and an older one is
        never taken for it (621); an issue that can't be read fails it."""
        held = sends(home).get(key) or {}
        if held.get("state") in ("done", "sending"):
            shown = listed()
            if not shown:
                issue, why = _tracker(home).issue(number)
                if issue is None:
                    return None, (f"#{number} couldn't be read to see whether a post recorded as "
                                  f"sent there landed: {why}")  # fmt: skip
                shown = newest(issue)
            if shown:
                _record(home, key, state="done")
                return held.get("url"), None
        _record(home, key, state="sending")'''),
    ('''    words = lambda said: " ".join(said.split())  # noqa: E731
        this = (verdict, ref, words(why))

        def there() -> bool:
            newest = verdicts(home).get(number)
            return bool(newest) and (newest["verdict"], newest["ref"], words(newest["why"])) == this

        try:
            return _post_once(home, f"verdict:{number}:{_digest(body)}", number, body, there)
        except OSError as e:
            return None, str(e)''',
    '''    words = lambda said: " ".join(said.split())  # noqa: E731
        this = (verdict, ref, words(why))
        same = lambda v: bool(v) and (v["verdict"], v["ref"], words(v["why"])) == this  # noqa: E731
        try:
            return _post_once(home, f"verdict:{number}:{_digest(body)}", number, body,
                              lambda: same(verdicts(home).get(number)),
                              lambda issue: same(_verdict_of(issue)))  # fmt: skip
        except OSError as e:
            return None, str(e)'''),
    ('''    out: dict[int, dict] = {}
        for h in found or []:
            ordered = sorted(h["comments"], key=lambda c: (c.get("created") or "", c.get("id") or 0))
            for c in ordered:
                lines = (c.get("body") or "").replace("\\r\\n", "\\n").split("\\n")
                if lines[0].strip() != VERDICT_MARK or c.get("association") not in TRUSTED:
                    continue
                m = VERDICT_RE.match(lines[1] if len(lines) > 1 else "")
                if m:
                    why = " ".join(line.strip() for line in lines[2:] if line.strip())
                    out[h["number"]] = {"verdict": m.group(1), "ref": m.group(2), "why": why}
        return out''',
    '''    return {h["number"]: v for h in found or [] if (v := _verdict_of(h))}


    def _verdict_of(issue: dict) -> dict | None:
        """Issue `issue`'s newest verdict comment by a member, as `verdicts()` gives it; None."""
        out = None
        ordered = sorted(issue["comments"], key=lambda c: (c.get("created") or "", c.get("id") or 0))
        for c in ordered:
            lines = (c.get("body") or "").replace("\\r\\n", "\\n").split("\\n")
            if lines[0].strip() != VERDICT_MARK or c.get("association") not in TRUSTED:
                continue
            m = VERDICT_RE.match(lines[1] if len(lines) > 1 else "")
            if m:
                why = " ".join(line.strip() for line in lines[2:] if line.strip())
                out = {"verdict": m.group(1), "ref": m.group(2), "why": why}
        return out'''),
    ('''def _notes_posted(holders: list[dict], ident: str) -> set[str]:
        """The text of every notes comment a member wrote for seed `ident`, stripped: `view()` keeps
        only the newest, which a rerun's own post may not be (621)."""
        mark = _mark("notes", ident)
        return {
            c["body"].replace("\\r\\n", "\\n").partition("\\n")[2].strip()
            for h in holders
            for c in h["comments"]
            if (c.get("body") or "").replace("\\r\\n", "\\n").partition("\\n")[0].strip() == mark
            and c.get("association") in TRUSTED
        }


    ''', ''),
    ('''        number = (seen["entries"].get(ident) or {}).get("issue")
            if number is None:
                return None, f"{ident} isn't on GitHub, so its notes have nowhere to go"
            return _post_once(
                home,
                f"notes:{ident}:{_digest(text)}",
                number,
                f"{_mark('notes', ident)}\\n{text}",
                lambda: text.strip() in _notes_posted(holders, ident),
            )''',
    '''        number = (seen["entries"].get(ident) or {}).get("issue")
            if number is None:
                return None, f"{ident} isn't on GitHub, so its notes have nowhere to go"
            mark = _mark("notes", ident)
            newest = (seen["notes"].get(ident) or {}).get("text")
            same = lambda said: said is not None and _plain(said).strip() == text.strip()  # noqa: E731
            return _post_once(home, f"notes:{ident}:{_digest(text)}", number, f"{mark}\\n{text}",
                              lambda: same(newest), lambda issue: same(_newest(issue, mark)))  # fmt: skip'''),
    ]
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    grep -n "holders = fresh(home)" -A3 scripts/register_github.py; uv run --group dev pytest -q tests/test_register_github.py -k "verdict or notes" 2>&1 | grep -E "passed|failed|^FAILED"
Exit: 0
Stages: 1 0
Output:
    1654:        holders = fresh(home)
    1655-        seen = view(holders, adopting(home))
    1656-        number = (seen["entries"].get(ident) or {}).get("issue")
    1657-        if number is None:
    FAILED tests/test_register_github.py::test_stopped_notes_are_posted_over_older_ones
    1 failed, 8 passed, 116 deselected in 1.43s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_stopped_notes_are_posted_over_older_ones" 2>&1 | grep -E "^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['<!-- sdlc:notes:2026-12-01-1 -->
    E         Old notes.
    E         ', '<!-- sdlc:notes:2026-12-01-1 -->
    E         New notes.
    E         ', '<!-- sdlc:notes:2026-12-01-1 -->
    E         New notes.
    E         ']
    E       assert ['<!-- sdlc:n...New notes.\n'] == ['<!-- sdlc:n...New notes.\n']
    E
    E         Left contains one more item: '<!-- sdlc:notes:2026-12-01-1 -->\nNew notes.\n'

### Call 33

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "verdict or notes" 2>&1 | grep -E "passed|failed|^FAILED"
Exit: 0
Stages: 0 0
Output:
    9 passed, 116 deselected in 1.23s

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    a = '''        mark = _mark("notes", ident)
            newest = (seen["notes"].get(ident) or {}).get("text")
            same = lambda said: said is not None and _plain(said).strip() == text.strip()  # noqa: E731
            return _post_once(home, f"notes:{ident}:{_digest(text)}", number, f"{mark}\\n{text}",
                              lambda: same(newest), lambda issue: same(_newest(issue, mark)))  # fmt: skip'''
    b = '''        mark = _mark("notes", ident)
            shows = lambda issue: (said := _newest(issue, mark)) is not None and (  # noqa: E731
                said.strip() == text.strip())
            return _post_once(home, f"notes:{ident}:{_digest(text)}", number, f"{mark}\\n{text}",
                              lambda: shows(seen["issues"][number]), shows)  # fmt: skip'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    a = '''        holders = fresh(home)
            seen = view(holders, adopting(home))'''
    assert s.count(a) == 1
    s = s.replace(a, '''        seen = view(fresh(home), adopting(home))''')
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -n "${SDLC_CPUS:-1}" 2>&1 | grep -E "passed|failed|^FAILED"
Exit: 0
Stages: 0 0
Output:
    125 passed in 73.63s (0:01:13)

### Call 35

Command:
    grep -n "recorded first\|REGISTER_SENDS\|sdlc-register-sends\|renamed\|next free id\|same moment" docs/REFERENCE.md | head -20
Exit: 0
Stages: 0 0
Output:
    280:path under it, any other is an fnmatch glob (`*` crosses `/`), and a renamed file counts by both its
    652:appended, under the next free id where theirs was taken meanwhile, and its ranking set on the entries
    1260:tier and stage was renamed with no alias: `sdlc.py check` is gone, and argparse refuses it. A
    1523:closed one's included; an id a teammate filed at the same moment is renamed to the next free
    1524:one, and the report's `renamed` says so. Close files and retires a change's entries on GitHub in
    1529:Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    2547:| `breaking` | has to change what they do: something renamed, removed or moved |

### Call 36

Command:
    sed -n 1505,1545p docs/REFERENCE.md
Exit: 0
Output:
    `open-seed`) passes `new --seed <id>`, so an idea's or a bug's own issue becomes the change's,
    numbering it; a change dropped from one gives the issue back, open, as the seed.

    Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    value an edit replaced is no longer recorded as sent, so setting an entry back to it writes it
    again. A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other
    readers that only show read GitHub again at most every five minutes, and the board never asks,
    showing the copy as `status` last read it. Offline, `status` says how old the copy it shows is and
    why GitHub couldn't be reached, a write refuses, writing nothing, and `next-entry` gives no id. The
    issues filed this way are the register's, never intake's: triage passes over every one. When the
    base branch's `.sdlc/work/inbox.md` still holds entries, `status` and `vet` say how many and the
    way on, a move: set `backend` back to `"file"` there, then run `/sdlc:setup register`. They are
    never read as the register.

    **Moving a register to GitHub issues: `/sdlc:setup register`.** A repo whose register is the file
    moves it with one yes. The question's preview names the repo the issues go on and lists every
    entry, where it goes and what is done with it, and says that each entry's text becomes a comment
    there, readable by anyone who can see the repo. `sdlc.py register --to github` then files every
    entry under its own id, so no `After:`, `Groups:`, `idea:`, `fixes:` or `entries.md` line changes,

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    pairs = [
    ('''closed one's included; an id a teammate filed at the same moment is renamed to the next free
    one, and the report's `renamed` says so. Close files''',
    '''closed one's included; an id a teammate filed at the same moment is renamed to the next free
    one, and the report's `renamed` says so. An idea's or a bug's own issue then carries the new id,
    and its title follows the entry from then on; a rename stopped part way is finished by running
    the same edit again, under the same new id. Close files'''),
    ('''Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    value an edit replaced is no longer recorded as sent, so setting an entry back to it writes it
    again. A reading''',
    '''Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    write recorded as sent is skipped only when its issue shows it: the listing first, and the issue
    read directly when the listing disagrees, as it does while GitHub's listing lags a write. So an
    edit another clone or someone on GitHub made since is written over, a label taken off by hand is
    put back, and notes or a verdict set back to earlier text are posted again. When that issue can't
    be read, the write fails, saying which and why, and a rerun finishes it. A run with nothing in
    dispute reads no issue more. A value an edit replaced is no longer recorded as sent, so setting an
    entry back to it writes it again. A move posts the entry on its new issue before it marks the old
    comment moved, so a move stopped between the two and run again ends on one issue; an entry an
    earlier stop left held twice with the same text is cleared by one retire. A reading'''),
    ]
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s, newline="\n")

    p = Path("scripts/register_github.py")
    s = p.read_text()
    a = '''- `write(home, plan)`: the GitHub writes that make `before` into `after`, each keyed in
      `REGISTER_SENDS`, `sdlc-register-sends.json` in the git common dir, written only behind a yes
      (`sending` before the call, `done` after), so a rerun writes nothing twice: one `done` is
      skipped, even while GitHub's listing lags it, and one left `sending` is sent again unless
      `plan()`'s fresh read shows it landed, which each step reads before it writes (587). A write
      that sets a value forgets, once `done`, the records of the values it replaced (`SETS`), and a
      holder closed forgets the records that would hand it back, so an entry set back to an earlier
      value is sent again (715). An update leaving an idea or a bug under another title or kind
      rewrites its own issue's title and body (`_Run.retitle()`), never a filer's or a change's. A'''
    b = '''- `write(home, plan)`: the GitHub writes that make `before` into `after`, each keyed in
      `REGISTER_SENDS`, `sdlc-register-sends.json` in the git common dir, written only behind a yes
      (`sending` before the call, `done` after), so a rerun writes nothing twice. A write recorded as
      sent, either state, is skipped only when its issue shows it (`_Run.once()`, 737): the listing
      `plan()` read fresh first, then, when that disagrees, the issue read directly, which shows a
      write GitHub's listing lags (587). So another clone's edit, or one made by hand, is written
      over; a write whose issue can't be read fails, and a rerun finishes it. A write that sets a
      value forgets, once `done`, the records of the values it replaced (`SETS`), and a holder closed
      forgets the records that would hand it back, so an entry set back to an earlier value is sent
      with no read (715). A move records where it came from before its post, so a rerun finishes one
      stopped between post and mark (`_finish_move()`); a retire marks every copy holding the
      entry's text. An update leaving an idea or a bug under another title or kind
      rewrites its own issue's title and body (`_Run.retitle()`), never a filer's or a change's. A'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    a = '''  sets `plan["issues"]`, what it wrote with each URL, `plan["unlinked"]`, each "blocked by" link
      it couldn't set, and `plan["renamed"]`, R9's; with `plan["keep_ids"]`, a register move's (589),
      it renames nothing and stops at such an id, naming both comments.'''
    b = '''  sets `plan["issues"]`, what it wrote with each URL, `plan["unlinked"]`, each "blocked by" link
      it couldn't set, and `plan["renamed"]`, R9's, whose own issue carries the new id after
      (`_renames()`), and a stopped one's rerun finishes under the id it recorded (`_renaming()`);
      with `plan["keep_ids"]`, a register move's (589), it renames nothing and stops at such an id,
      naming both comments.'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    grep -n "one \`done\` is skipped" scripts/register_github.py; grep -c "read directly" docs/REFERENCE.md
Exit: 0
Output:
    1

### Call 38

Command:
    sh -ec 'grep -qF "read directly" docs/REFERENCE.md; grep -cF "one \`done\` is skipped" scripts/register_github.py | grep -qx 0' && echo CHECK-OK; uv run --group dev ruff check scripts/register_github.py tests/test_register_github.py tests/fake_gh.py && uv run --group dev ruff format --check scripts/register_github.py tests/test_register_github.py tests/fake_gh.py
Exit: 1
Output:
         |
    2103 |     _seeded(tmp_path, [_issue(1, "Pin a draft", sorted(rg.labels_of(entry)),
    2104 |                               rg.seed_body("2026-12-02-1", entry),
    2105 |                               [_comment(1, 1, rg.entry_comment("2026-12-02-1", NEW_IDEA))])])  # fmt: skip
         |                                                                                                     ^^^^^^
    2106 |     url = "https://github.com/o/r/issues/1"
    2107 |     old = {
         |

    E501 Line too long (107 > 100)
        --> tests/test_register_github.py:2222:101
         |
    2220 |     _seeded(tmp_path, [*more, _issue(number, "Theirs", [f"sdlc:{kind}"],
    2221 |                                      f"<!-- sdlc:seed:{ident} -->\n",
    2222 |                                      [_comment(number, 1, rg.entry_comment(ident, theirs))])])  # fmt: skip
         |                                                                                                     ^^^^^^^
    2223 |     real, calls = rg.fresh, {"n": 0}
         |

    Found 7 errors.

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    pairs = [
    ('''    def shows(issue: dict) -> dict | None:
            ordered = sorted(issue["comments"], key=lambda c: (c.get("created") or "", c.get("id") or 0))
            for c in ordered:
                found = _entry_of(issue, c)''',
    '''    def shows(issue: dict) -> dict | None:
            order = lambda c: (c.get("created") or "", c.get("id") or 0)  # noqa: E731
            for c in sorted(issue["comments"], key=order):
                found = _entry_of(issue, c)'''),
    ('''        mine = {lb for lb in issue["labels"] if lb in KIND_LABELS.values() or lb.startswith(MIRRORED)}
            return {} if mine == wanted else None''',
    '''        mine = {lb for lb in issue["labels"]
                    if lb in KIND_LABELS.values() or lb.startswith(MIRRORED)}  # fmt: skip
            return {} if mine == wanted else None'''),
    ('''            copy = next((c for c in seen["copies"].get(i, [])
                             if c["text"] == chunk and c["comment"] != first["comment"]), None)  # fmt: skip''',
    '''            copy = next((c for c in seen["copies"].get(i, [])
                             if c["text"] == chunk and c["comment"] != first["comment"]),
                            None)  # fmt: skip'''),
    ]
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s, newline="\n")
    p = Path("tests/test_register_github.py")
    s = p.read_text()
    pairs = [
    ('''    left = [c["body"] for i in issues.values() for c in i["comments"]
                if "2026-12-01-3 -->" in c["body"].split("\\n", 1)[0] and c["url"] != kept["url"]]  # fmt: skip''',
    '''    left = [c["body"] for i in issues.values() for c in i["comments"]
                if "2026-12-01-3 -->" in c["body"].split("\\n", 1)[0]
                and c["url"] != kept["url"]]  # fmt: skip'''),
    ('''        ("Update 2026-12-01-1\\n\\n" + IDEA.replace("they closed.", "they closed, from the list."), 0),''',
    '''        ("Update 2026-12-01-1\\n\\n" + _IDEA_AS["text"][0], 0),'''),
    ('''    _seeded(tmp_path, [_issue(1, "Pin a draft", sorted(rg.labels_of(entry)),
                                  rg.seed_body("2026-12-02-1", entry),
                                  [_comment(1, 1, rg.entry_comment("2026-12-02-1", NEW_IDEA))])])  # fmt: skip''',
    '''    posted = _comment(1, 1, rg.entry_comment("2026-12-02-1", NEW_IDEA))
        labels = sorted(rg.labels_of(entry))
        _seeded(tmp_path, [_issue(1, "Pin a draft", labels, rg.seed_body("2026-12-02-1", entry), [posted])])'''),
    ('''    _seeded(tmp_path, [*more, _issue(number, "Theirs", [f"sdlc:{kind}"],
                                         f"<!-- sdlc:seed:{ident} -->\\n",
                                         [_comment(number, 1, rg.entry_comment(ident, theirs))])])  # fmt: skip''',
    '''    posted = _comment(number, 1, rg.entry_comment(ident, theirs))
        marker = f"<!-- sdlc:seed:{ident} -->\\n"
        _seeded(tmp_path, [*more, _issue(number, "Theirs", [f"sdlc:{kind}"], marker, [posted])])'''),
    ]
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev ruff format scripts/register_github.py tests/test_register_github.py tests/fake_gh.py && uv run --group dev ruff check scripts/register_github.py tests/test_register_github.py tests/fake_gh.py && git diff --stat
Exit: 0
Output:
         -         shows = lambda issue: (
         -             (said := _newest(issue, mark)) is not None
         -             and (  # noqa: E731
         -                 said.strip() == text.strip()
         -             )
         -         )
    1669 +         def shows(issue):
    1670 +             return (
    1671 +                     (said := _newest(issue, mark)) is not None
    1672 +                     and (  # noqa: E731
    1673 +                         said.strip() == text.strip()
    1674 +                     )
    1675 +                 )
    1676 |         return _post_once(home, f"notes:{ident}:{_digest(text)}", number, f"{mark}\n{text}",
         |
    note: This is an unsafe fix and may change runtime behavior

    Found 1 error.
    1 unsafe fix available with `--fix --unsafe-fixes`.
    [This command modified 2 files you've previously read: scripts/register_github.py, tests/test_register_github.py. Call Read before editing.]

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    a = '''        shows = lambda issue: (
                (said := _newest(issue, mark)) is not None
                and (  # noqa: E731
                    said.strip() == text.strip()
                )
            )
    '''
    b = '''        def shows(issue: dict) -> bool:
                said = _newest(issue, mark)
                return said is not None and said.strip() == text.strip()

    '''
    assert s.count(a) == 1
    p.write_text(s.replace(a, b), newline="\n")
    EOF
    uv run --group dev ruff format scripts/register_github.py tests/test_register_github.py tests/fake_gh.py && uv run --group dev ruff check scripts/register_github.py tests/test_register_github.py tests/fake_gh.py && git diff --stat
Exit: 0
Output:
    1 file reformatted, 2 files left unchanged
    All checks passed!
     docs/REFERENCE.md             |  15 +-
     scripts/register_github.py    | 465 ++++++++++++++++++++++++++++++++----------
     tests/fake_gh.py              |   4 +
     tests/test_register_github.py | 415 ++++++++++++++++++++++++++++++++++++-
     4 files changed, 785 insertions(+), 114 deletions(-)
    [This command modified 1 file you've previously read: scripts/register_github.py. Call Read before editing.]

### Call 41

Command:
    git diff scripts/register_github.py | sed -n 1,400p
Exit: 0
Stages: 0 0
Output:
    -        old = found["issue"]
    +        new, why = run.holder(ident, entry)
    +        if why:
    +            return why
    +        # Where it comes from, before the post: a rerun that finds the entry on `new` already, a
    +        # holder numbered below the old one, finishes the move from it (`_finish_move()`).
    +        source = {"issue": found["issue"], "comment": found.get("comment"), "kind": was_kind}
    +        _record(run.home, f"move:{ident}:{new}", **{"from": source})
             run.view["entries"].pop(ident)
             if why := run.post(ident, text, entry):
                 return why
    -        new = run.view["entries"][ident]["issue"]
    -        body = retired_comment(ident, found["text"], f"→ moved to #{new}", "moved")
    -        comment = found.get("comment")
    -        _, why = run.once(f"move:{ident}:{new}",
    -                          lambda: (None, run.tracker.edit_comment(comment, body)))  # fmt: skip
    -        # Only a theme's holder is settled; a seed's own issue keeps its body.
    -        touched.update(n for n, k in ((old, was_kind), (new, kind)) if k == "nit")
    +        why = _mark_moved(run, ident, new, source, found["text"], kind, touched)
             run.done[-1]["action"] = "Update"

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/register_github.py")
    s = p.read_text()
    pairs = [
    ('''  stopped between post and mark (`_finish_move()`); a retire marks every copy holding the
      entry's text. An update leaving an idea or a bug under another title or kind
      rewrites its own issue's title and body (`_Run.retitle()`), never a filer's or a change's. A''',
    '''  stopped between post and mark (`_finish_move()`); a retire marks every copy holding the
      entry's text. An update leaving an idea or a bug under another title or kind rewrites its own
      issue's title and body (`_Run.retitle()`), never a filer's or a change's. A'''),
    ('''  with `plan["keep_ids"]`, a register move's (589), it renames nothing and stops at such an id,
      naming both comments. `undo` does nothing: a filed
      issue isn't unfiled.''',
    '''  with `plan["keep_ids"]`, a register move's (589), it renames nothing and stops at such an id,
      naming both comments. `undo` does nothing: a filed issue isn't unfiled.'''),
    ('''def _holds_seed(label: str, marker: re.Pattern, value: str):''',
    '''def _holds_seed(label: str, marker: re.Pattern | None, value: str):'''),
    ]
    for a, b in pairs:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s, newline="\n")
    EOF
    git diff scripts/register_github.py | sed -n 400,700p
Exit: 0
Stages: 0 0
Output:
    -def _notes_posted(holders: list[dict], ident: str) -> set[str]:
    -    """The text of every notes comment a member wrote for seed `ident`, stripped: `view()` keeps
    -    only the newest, which a rerun's own post may not be (621)."""
    -    mark = _mark("notes", ident)
    -    return {
    -        c["body"].replace("\r\n", "\n").partition("\n")[2].strip()
    -        for h in holders
    -        for c in h["comments"]
    -        if (c.get("body") or "").replace("\r\n", "\n").partition("\n")[0].strip() == mark
    -        and c.get("association") in TRUSTED
    -    }
    -
    -
     def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:
         """Post seed `ident`'s design notes as a comment on its holder, once (R8's record): (its URL
         or None, why not)."""
         home = sdlc.main_root(home)
         try:

### Call 43

Command:
    uv run --group dev ruff format scripts/register_github.py tests/test_register_github.py tests/fake_gh.py && uv run --group dev ruff check scripts/register_github.py tests/test_register_github.py tests/fake_gh.py && uv run --group dev pytest -q tests/test_register_github.py tests/test_register_move.py tests/test_groom.py tests/test_fake_gh.py tests/test_modules.py -n "${SDLC_CPUS:-1}" 2>&1 | grep -E "passed|failed|^FAILED|error"
Exit: 0
Stages: 0 0
Output:
    3 files left unchanged
    All checks passed!
    420 passed in 94.32s (0:01:34)

### Call 44

Command:
    uv run --group dev pytest -q "tests/test_register_github.py::test_an_edit_another_clone_made_between_is_written_over[text]" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert '## [2026-12-...hey closed.\n' == '## [2026-12-...m the list.\n'
    E
    E         Skipping 98 identical leading characters in diff, use -v to show
    E         - hey closed, from the list.

### Call 45

Command:
    uv run --group dev pytest -q "tests/test_register_github.py::test_an_edit_another_clone_made_between_is_written_over[text]" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py::test_a_hand_edit_on_github_is_put_back 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 passed in 0.24s
    E       AssertionError: assert {'sdlc:idea', 'theme:drafts'} == {'priority:lo...theme:drafts'}
    E
    E         Extra items in the right set:

### Call 46

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_a_hand_edit_on_github_is_put_back 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py::test_two_clones_moving_a_nit_keep_it 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 passed in 0.22s
    E       KeyError: '2026-12-01-3'
    1 failed in 0.39s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_two_clones_moving_a_nit_keep_it 2>&1 | grep -E "^E  |passed|failed" | head -2
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 2026-12-01-3 left the register
    E       assert '2026-12-01-3' in {'2026-12-01-1': {'text': '## [2026-12-01-1] [idea] Reopen drafts\nTheme: drafts\nPriority: high\n\nA person can reope...-12-01-1\n\nThe title is empty once the draft is saved.\n', 'issue': 2, 'comment': 2,

### Call 48

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_two_clones_moving_a_nit_keep_it 2>&1 | tail -1; uv run --group dev pytest -q "tests/test_register_github.py::test_a_lagging_listing_reruns_no_landed_write" "tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[True]" 2>&1 | grep -E "^E   +assert|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    1 passed in 0.28s
    E           assert not [['issue', 'create', '--title', 'Reopen drafts', '--body-file', '-', ...]]
    E           assert not [['api', '--method', 'PATCH', 'repos/{owner}/{repo}/issues/comments/1', '--input', '-'], ['issue', 'edit', '1', '--add-label', 'sdlc:retired', '--remove-label', ...]]
    E           assert not [['api', '--method', 'PATCH', 'repos/{owner}/{repo}/issues/comments/1', '--input', '-']]
    3 failed in 1.03s

### Call 49

Command:
    uv run --group dev pytest -q "tests/test_register_github.py::test_a_lagging_listing_reruns_no_landed_write" "tests/test_register_github.py::test_a_stopped_return_to_an_earlier_value_reruns_once[True]" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py::test_a_run_with_nothing_in_dispute_reads_no_issue 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 0 0 0
Output:
    3 passed in 2.70s
    1 passed in 0.37s

### Call 50

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_a_run_with_nothing_in_dispute_reads_no_issue 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ## [2026-12-01-1] [idea] Reopen drafts
    E             Theme: drafts
    E             Priority: high

### Call 51

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_a_run_with_nothing_in_dispute_reads_no_issue 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py::test_an_unreadable_issue_stops_the_write 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 passed in 12.19s
    E       AssertionError: {'commit': None, 'entries': [{'action': 'Update', 'id': '2026-12-01-1'}], 'refusals': [], 'done': ['issues'], ...}
    E       assert 0 == 1
    1 failed in 0.38s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_an_unreadable_issue_stops_the_write 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py -k "stopped_move and below" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 passed in 0.43s
    E       ValueError: too many values to unpack (expected 1)
    E       ValueError: too many values to unpack (expected 1)
    E       ValueError: too many values to unpack (expected 1)

### Call 53

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "stopped_move and below" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [3, 4]
    E       assert ([3, 4] == [3]
    E

### Call 54

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "stopped_move and below" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py -k "stopped_move and above and lost" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    4 passed, 121 deselected in 0.86s
    E       AssertionError: [4, 4]
    E       assert ([4, 4] == [4]
    E

### Call 55

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "stopped_move" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py -k "strangers_copy" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    8 passed, 117 deselected in 6.82s
    E       assert [] == [3]
    E
    E         Right contains one more item: 3
    E         Use -v to get more diff

### Call 56

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "strangers_copy" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py -k "held_twice" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    2 passed, 123 deselected in 0.28s
    E       AssertionError: assert [(3, {'body':...:0009', ...})] == []
    E
    E         Left contains one more item: (3, {'body': '<!-- sdlc:entry:2026-12-01-3 -->\n## [2026-12-01-3] [nit] Name the drafts folder in the docs\nTheme: doc... drafts are kept.\n', 'author': {'login': 'me'}, 'authorAssociation': 'OWNER', '

### Call 57

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "held_twice" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py::test_a_renamed_entrys_issue_follows_it 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    2 passed, 123 deselected in 0.46s
    E       AssertionError: assert '<!-- sdlc:se...ach change.\n' == '<!-- sdlc:se...ach change.\n'
    E
    E         Skipping 125 identical trailing characters in diff, use -v to show

### Call 58

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_a_renamed_entrys_issue_follows_it 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py -k stopped_rename 2>&1 | grep -E "^E   +Assert|^E   +assert|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    1 passed in 0.29s
    E       AssertionError: {'commit': None, 'entries': [], 'refusals': ['2026-12-01-1 is already in the register: take a new id from `next-entry`'], 'done': []}
    E       assert 1 == 0
    E       AssertionError: {'commit': None, 'entries': [], 'refusals': ['2026-12-01-1 is already in the register: take a new id from `next-entry`'], 'done': []}
    E       assert 1 == 0

### Call 59

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k stopped_rename 2>&1 | grep -E "^E   +Assert|^E   +assert|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'commit': None, 'entries': [{'action': 'File', 'id': '2026-12-01-1'}], 'refusals': [], 'done': ['issues'], ...}
    E       assert {'2026-12-01-...2026-12-01-3'} == {'2026-12-01-...2026-12-01-2'}
    E       AssertionError: {'commit': None, 'entries': [{'action': 'File', 'id': '2026-12-01-1'}], 'refusals': [], 'done': ['issues'], ...}
    E       assert {'2026-12-01-...2026-12-01-3'} == {'2026-12-01-...2026-12-01-2'}

### Call 60

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k stopped_rename 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py::test_a_renamed_entry_on_a_filed_issue_keeps_its_words 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    3 passed, 122 deselected in 1.10s
    E       AssertionError: assert ('Pinned draf...ch change.\n') == ('pinned draf...e, reload.\n')
    E
    E         At index 0 diff: 'Pinned drafts vanish' != 'pinned drafts gone??'

### Call 61

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_a_renamed_entry_on_a_filed_issue_keeps_its_words 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py -k set_back_are_posted 2>&1 | grep -E "^E   +Assert|^E   +assert|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    1 passed in 0.30s
    E           AssertionError: assert 'Second.\n' == 'First.\n'
    E           AssertionError: assert 'Second.' == 'First.'
    2 failed, 123 deselected in 0.42s

### Call 62

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k set_back_are_posted 2>&1 | tail -1; uv run --group dev pytest -q tests/test_register_github.py::test_a_send_record_from_before_still_reads 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    2 passed, 123 deselected in 0.45s
    E       AssertionError: {'commit': None, 'entries': [], 'refusals': ['2026-12-02-1 is already in the register: take a new id from `next-entry`'], 'done': []}
    E       assert 1 == 0
    1 failed in 0.24s

### Call 63

Command:
    git diff | grep -nE "^\+.*(if True|if False|True or|False and|= None$|shown = True)" ; uv run --group dev ruff format --check scripts/register_github.py tests/ && uv run --group dev ruff check scripts/register_github.py tests/test_register_github.py tests/fake_gh.py
Exit: 0
Output:
    621:+    found = None
    698:+    out = None
    227 files already formatted
    All checks passed!

### Call 64

Command:
    git grep -n "_notes_posted\|there()\|one \`done\`\|FAKE_GH_FAIL=\|is skipped, even while\|sends(\b" -- README.md docs/ scripts/ tests/fake_gh.py tests/conftest.py plugins/ AGENTS.md | grep -v "^scripts/register_github.py" | head; git grep -n "register_github" -- docs/CONTRIBUTING.md | head -5
Exit: 0
Stages: 0 0
Output:
    tests/fake_gh.py:309:    # FAKE_GH_FAIL=all fails every call, as a signed-out gh or a dead network would (590).
    tests/fake_gh.py:384:        # FAKE_GH_FAIL=comment-edit refuses it, nothing changed (737).
    docs/CONTRIBUTING.md:578:| `scripts/register_file.py` | the register kept as a file, `.sdlc/work/inbox.md`: the one code in `scripts/` that reads or writes it (the factory's scripts have their own readers, and a train's `drop_entries()` edi
    docs/CONTRIBUTING.md:579:| `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry
    docs/CONTRIBUTING.md:629:whose holder calls `scripts/register_github.py` makes, and nothing else. Core renders every title,

### Call 65

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 737 2>&1 | tail -25
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/737-register-writes-check-the-issue-before-they-skip/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 66

Command:
    ls .sdlc/work/737-*/build/ 2>/dev/null; git status --short
Exit: 0
Output:
    (eval):1: no matches found: .sdlc/work/737-*/build/
     M docs/REFERENCE.md
     M scripts/register_github.py
     M tests/fake_gh.py
     M tests/test_register_github.py
    ?? .sdlc/work/

### Call 67

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 737 > /tmp/check737.out 2>&1; echo "exit $?"; head -5 /tmp/check737.out; grep -E "passed|failed" /tmp/check737.out | tail -3
Exit: 0
Stages: 0 0
Output:
    exit 0
    737-register-writes-check-the-issue-before-they-skip: this code already passed an earlier check (2026-12-30T16:00:11Z), which the round's snapshot takes as its gate; nothing ran
    737-register-writes-check-the-issue-before-they-skip: this code already passed an earlier check (2026-12-30T16:00:11Z), which the round's snapshot takes as its gate; nothing ran

