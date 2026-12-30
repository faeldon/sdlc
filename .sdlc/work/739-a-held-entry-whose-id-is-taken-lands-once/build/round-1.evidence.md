# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 918d2218-9b80-4fb7-898c-1bbd6fde8d37
Task: build

### Call 1

Command:
    ls -la .sdlc/work/739-*/ && cat .sdlc/work/739-*/intent.md .sdlc/work/739-*/spec.md .sdlc/work/739-*/decisions.md 2>/dev/null; git status --short; git log --oneline -3
Exit: 0
Output:
    ## Verification

    - `uv run --group dev pytest tests/test_register_github.py tests/test_register_lands.py tests/test_pull_request.py tests/test_direct_landing.py -q -n auto --dist worksteal`: all pass, R1–R12's new tests included. Before the change, R1–R7, R
    - `uv run --group dev pytest tests/test_adoption.py tests/test_archive.py -q -n auto`: they pass unchanged.
    - `uv run --factory accept` (or `/sdlc:ship`) runs `checks.md`'s `## Close names a held entry filed under another id`, which exits 0.
    - `./check.sh` exits 0: ruff, the format check, the static tests, the suite, and both validates.
    - The person's, optional, and not a requirement's check: on a scratch repo with `[register] backend = "issues"`, use a second clone to file an entry under the id a shipped change holds. Close with `land = "local"`, then repeat with `"pr"`,

    **Boundaries.**
    - *Always:* record a given id before the first register write. Apply the change's records before every plan. Rename only a clash seen before any post. Name every rename in the report.
    - *Asks first:* nothing new. Every write stays behind close's existing yes.
    - *Never:* record an id in `--check` or a proposal, replace a recorded id, give an id for a same-moment rename (that is the backend's, 737), read GitHub again when no held id clashes, or change a config key.

    # Decisions

    - [x] R1 (person, direction): R13's checks.md section must match its phrases across line breaks (grep the file whole, with its whitespace a class), and its check on skills/close/pull-request.md must look for wording this change adds: the wo
    ?? .sdlc/work/
    75dc1e74 Close 726-change-pr-and-direct-landing-in-their-own-module
    2fed9a82 A change's pull request and direct landing have a module of their own
    4f682e4c Close 693-defaults-confirmed-not-asked

### Call 2

Command:
    cat .sdlc/work/739-*/plan.md; ls -R .sdlc/work/739-*/build .sdlc/work/739-*/runs | head -40; echo $SDLC_CPUS
Exit: 0
Output:
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    .sdlc/work/739-a-held-entry-whose-id-is-taken-lands-once/build:
    base-shots.md

    .sdlc/work/739-a-held-entry-whose-id-is-taken-lands-once/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    owed.md
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    1

### Call 3

Command:
    wc -l scripts/closing.py scripts/land_change.py scripts/register_github.py scripts/register_file.py tests/test_register_github.py tests/test_register_lands.py tests/test_direct_landing.py && grep -n "_branch_register_plan\|_pr_register\|_register_beside\|renumbered\|next_entry_ids\|_step_register\|_check_direct\|_finish_direct\|_finish_steps\|_direct_steps\|Filed \|register_left" scripts/*.py | grep -v "^scripts/sdlc.py.*def \b"
Exit: 0
Stages: 0 0
Output:
    scripts/land_change.py:1045:def _finish_steps(c: sdlc.closing._Close) -> list[tuple[str, object]]:
    scripts/land_change.py:1049:        [("register", _step_register)] if sdlc.register_of(c.main) is sdlc.register_github else []
    scripts/land_change.py:1455:    return _finish_direct(c)
    scripts/land_change.py:1463:        return _finish_direct(c)
    scripts/land_change.py:1470:def _finish_direct(c: sdlc.closing._Close) -> int:
    scripts/land_change.py:1492:        [("register", _step_register)] if sdlc.register_of(c.main) is sdlc.register_github else []
    scripts/land_change.py:1537:def _check_direct(c: sdlc.closing._Close) -> int:
    scripts/land_change.py:1651:        return _check_direct(c)
    scripts/land_change.py:1681:        names = [name for name, _ in _finish_steps(c)]
    scripts/land_record.py:422:    the next free one, which the lines it added to its other files then name too (`renumbered`); and
    scripts/land_record.py:443:            renamed[i] = sdlc.next_entry_ids(main, day, taken + 1)[-1]
    scripts/land_record.py:476:        report["renumbered"] = renamed
    scripts/register_github.py:994:        new = sdlc.next_entry_ids(run.home, day)[0]
    scripts/run_records.py:115:# hold, depth or signal reads one. Filed as an indented `- REASON:` line, the last under its
    scripts/sdlc.py:3401:        ids = next_entry_ids(home, date.today().isoformat(), max(args.count, 1))
    scripts/sdlc.py:14975:                    comment = f"Filed with #{first} as {e['id']}; follow #{first} for progress."
    scripts/sdlc.py:14981:                    comment = (f"Filed as {e['id']} ([{e['status']}]) on this issue, which the "
    scripts/sdlc.py:14984:                    comment = f"Filed as {e['id']} ([{e['status']}]) {where}."
    scripts/sdlc.py:15064:            # Filed upstream by a host's `/sdlc:bug`: triage writes `Origin: host` on its entry.
    scripts/upstream.py:386:        parts = ["Filed from a host by `/sdlc:bug`, from the fields it allows and nothing else."]

### Call 4

Command:
    sed -n 900,1110p scripts/closing.py
Exit: 0
Output:
        depth 1, never one it inherited or nests in, it asks the child to say when its `Close` commit
        is made (`LOCK_RELEASE_ENV`, a fresh token), reads the child's stderr as it comes, and calls
        `release` once on the first line that is exactly `RELEASE_LINE` and that token: <redacted> then the
        lock is free while the child finishes. A child that never says so holds it until it exits, as
        before. Any exception while it waits, an interrupt included, kills the child and waits for
        it before going on, so no child runs on under a hold no process holds."""
        script = main / "scripts" / "sdlc.py"
        lock = str(_lock_path(main))
        depth = _lock_depth().get(lock, 0)
        passed = {LOCK_HELD_ENV: lock} if depth else {}
        token = <redacted>
        if release is not None and depth == 1 and lock not in _inherited():
            token = <redacted>
            passed[LOCK_RELEASE_ENV] = token
        child = subprocess.Popen(
            [*sdlc._script_cmd(), str(script), "close", *argv],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            encoding="utf-8",
            # Read as it comes: a byte that isn't UTF-8 must never stop the wait, killing the child.

### Call 5

Command:
    sed -n 1,120p scripts/land_change.py && sed -n 440,600p scripts/land_change.py
Exit: 0
Output:
        said = "Its artifacts are in the commit before it."
        for old, new in renamed.items():
            said += f"\nFiled {old} as {new}: the register had given {old} to another entry."
        closes = _closing_lines(c, intent or "") if way == "direct" else None
        message = sdlc.closing._close_message(branch, said, closes, trailers)
        args = ["commit-tree", tree, "-p", commit, *message]
        if again:
            proposed = sdlc._git(main, "show", "-s", "--format=%aI", entry["close"]) or ""
            dated = {"GIT_AUTHOR_DATE": proposed}
            done = sdlc.closing._git_bytes(main, *args, env=dated)
        else:
            done = sdlc.closing._git_bytes(main, *args)
        if done.returncode:
            return {}, f"git commit-tree failed: {done.stderr.decode('utf-8', 'replace').strip()}"
        return {**made, "close": done.stdout.decode("utf-8").strip()}, None


    def _same_change(main: Path, old: tuple[str, str], new: tuple[str, str]) -> bool:
        """Whether two `(base, tip)` spans hold the same change: the same commits, by author, date and
        message, with the same lines added and removed. A rebase onto a moved base keeps all of that;

### Call 6

Command:
    sed -n 1020,1060p scripts/land_change.py && sed -n 1440,1700p scripts/land_change.py
Exit: 0
Output:
            names = [name for name, _ in _finish_steps(c)]
        ran = sdlc.closing._commands(c.shown)
        if not proposing and c.state != "proposed":
            names += [name for name, command in ran.items() if command]
        report.update({k: v for k, v in c.shown.items() if v})
        report["skipped"] = [f"{name} (--check)" for name in names]
        if report["refusals"]:
            return sdlc.closing._emit(report, 1)
        lines = []
        if proposing:
            title, body = _pr_text(c)
            report["pr"] = {**report.get("pr", {}), "title": title, "body": body}
            lines = [title, "", *body.splitlines()]
        elif c.state == "proposed":
            lines = [report["next"]]
        # First, so a long pull request never cuts them off.
        folds = [
            f"Folded into the change: {f['author']}: {f['subject']} "
            f"({', '.join(map(_one_line, f['paths']))})"
            for f in (c.fold or {}).get("commits", [])

### Call 7

Command:
    sed -n 1500,1620p scripts/closing.py && grep -n "^def \|^SETS\|^REGISTER_SENDS\|REGISTER_SENDS" scripts/register_github.py
Exit: 0
Output:
    1081:def moving(home: Path, ids: list[str]) -> None:
    1087:    _save(sdlc.main_root(home), REGISTER_SENDS, held)
    1100:def adopt(home: Path, ident: str, slug: str, tier: int, used: set[int]):
    1137:def seed_of(root: Path, number: int) -> tuple[str, dict] | None:
    1150:def filed_text(body: str) -> str | None:
    1158:def filed_from_itself(entry: dict, number: int) -> bool:
    1165:def filed_by_someone(root: Path, number: int) -> bool | None:
    1184:def _given_body(body: str, ident: str, entry: dict) -> str:
    1194:def return_body(root: Path, number: int, ident: str, entry: dict) -> str:
    1204:def give_back(home: Path, number: int) -> str | None:
    1226:def verdict_comment(verdict: str, ref: str, why: str) -> str:
    1231:def _post_once(
    1248:def post_verdict(home: Path, number: int, verdict: str, ref: str, why: str):
    1267:def verdicts(home: Path) -> dict[int, dict]:
    1296:def _later(at: str, since: str | None) -> bool:
    1305:def history(home: Path, since: str | None) -> dict:
    1315:def history_of(comments: list[dict], since: str | None = None) -> dict:
    1374:def retired_ever(home: Path) -> list[dict]:
    1391:def _notes_posted(holders: list[dict], ident: str) -> set[str]:
    1404:def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:

### Call 8

Command:
    sed -n 1,113p scripts/register_github.py && sed -n 394,540p scripts/register_github.py
Exit: 0
Output:
    def plan(home: Path, edits: dict, at: str | None = None, landing: bool = False) -> dict:
        """What `edits` make of the register, read fresh, as this module's docstring says."""
        home = sdlc.main_root(home)
        seen = view(fresh(home), adopting(home))
        held = sends(home)
        keys = _edit_keys(edits)
        resumed = frozenset(i for i, k in keys.items() if k in held)
        out = sdlc.register_file.plan_text(home, render(seen), edits, landing, resumed)
        out.update(view=seen, keys=keys, path=None, was=out["was"])
        return out


    def files(plan: dict) -> dict[str, str]:
        """Nothing: no commit holds a register on issues."""
        return {}


    def _chunks(text: str) -> dict[str, str]:
        """Each entry's text in a register's `text`, by id, as a comment holds it."""

### Call 9

Command:
    grep -n "def register_plan\|def next_entry_ids\|def held_entries" scripts/*.py && sed -n 820,1010p scripts/register_github.py
Exit: 0
Output:
                    f"filed first, and by #{mine.get('number')}'s comment {comment}, which this move "
                    "filed. It is never renamed: retire the one that isn't the register's on GitHub, "
                    "then run it again"
                )
            day = i.rpartition("-")[0]
            new = sdlc.next_entry_ids(run.home, day)[0]
            text = _chunks(plan["text"])[i].replace(f"[{i}]", f"[{new}]", 1)
            body = entry_comment(new, text)
            _, why = run.once(
                f"rename:{i}:{comment}",
                lambda c=comment, body=body: (None, run.tracker.edit_comment(c, body)),
            )
            if why:
                return why
            renamed[i] = new
        plan["renamed"] = renamed
        return None


    # ------------------------------------------------------------ a register moved here (589)

### Call 10

Command:
    sed -n 240,300p scripts/closing.py && sed -n 3330,3420p scripts/sdlc.py && sed -n 1,243p scripts/register_file.py | grep -n "clash\|before\|skipped\|def " 
Exit: 0
Stages: 0 0
Output:
    102:                 "refusals": [], "before": sdlc.parse_entries(text),
    137:            out["skipped"].append(i)
    139:            out["clash"].append(i)
    146:def _refusals(out: dict, edits: dict, landing: bool) -> list[str]:
    153:            for i in out["clash"]
    160:              for i in out["clash"]]  # fmt: skip
    178:def _changed(out: dict, ident: str, moved: bool, why: str) -> None:
    186:def _rel(root: Path) -> str:
    191:def _spans(lines: list[str]) -> dict[str, tuple[int, int]]:
    196:def _plain(text: str) -> str:
    201:def _append(lines: list[str], chunk: str, eol: str) -> list[str]:
    207:def _replace(lines: list[str], start: int, end: int, chunk: str) -> list[str]:
    214:def _remove(lines: list[str], start: int, end: int) -> list[str]:
    215:    """`lines` without an entry: no blank line left trailing the one before it when it was last."""
    216:    before, after = lines[:start], lines[end:]
    217:    while not after and before and not before[-1].strip():
    218:        before.pop()
    219:    return before + after
    222:def _set(lines: list[str], start: int, end: int, key: str, value: str, eol: str) -> list[str]:
    225:    `parse_entries()` reads: outside a fence, and before a `#` line, which ends an entry."""

### Call 11

Command:
    sed -n 80,180p scripts/register_file.py && grep -n "def parse_entries" -A30 scripts/sdlc.py | head -50
Exit: 0
Stages: 0 0
Output:
    2709-        heading = _heading_entry(line)
    2710-        if heading:
    2711-            current = {**heading, "after": [], "fields": {}, "text": []}
    2712-            out.append(current)
    2713-        elif line.startswith("#"):
    2714-            current = None
    2715-        elif current is not None and (body := BODY_RE.match(line.strip())):
    2716-            current["fields"].setdefault(body.group(1), body.group(2).strip())
    2717-            if body.group(1) == "After" and not current["after"]:
    2718-                current["after"] = refs_in(body.group(2))
    2719-        elif current is not None and line.strip():
    2720-            current["text"].append(line.strip())
    2721-    # An `After:` naming an entry by id reads as that entry's title, so what waits on what is
    2722-    # worked out on titles either way; an id naming nothing stays as written.
    2723-    by_id = {e["id"]: e["title"] for e in out}
    2724-    for e in out:
    2725-        e["after"] = [by_id.get(r, r) for r in e["after"]]
    2726-    return out
    2727-
    2728-

### Call 12

Command:
    grep -n "^def \|^    def \|^@pytest\|^[A-Z_]* = " tests/test_register_github.py | head -150
Exit: 0
Stages: 0 0
Output:
    1673:def test_a_proposed_retrospective_names_its_seeds_beside_its_count(tmp_path) -> None:
    1703:def _bodied() -> list[dict]:
    1713:def _titled(text: str) -> list[list[str]]:
    1717:@pytest.mark.parametrize("change", ["title", "kind"])
    1718:def test_a_new_title_or_kind_reaches_the_issue(tmp_path, gh, capsys, change) -> None:
    1734:def test_an_edit_keeping_title_and_kind_makes_no_extra_call(tmp_path, gh, capsys) -> None:
    1745:@pytest.mark.parametrize("issue_line", ["kept", "dropped"])
    1746:@pytest.mark.parametrize("record", ["here", "another machine's"])
    1747:def test_an_issue_someone_filed_keeps_its_words(tmp_path, gh, capsys, issue_line, record) -> None:
    1769:@pytest.mark.parametrize("record", ["here", "another machine's", "here, a marker planted"])
    1770:def test_a_filed_issue_keeps_its_words_once_its_issue_line_is_gone(
    1795:def test_a_change_s_issue_keeps_its_words(tmp_path, gh, capsys) -> None:
    1812:_IDEA_AS = {
    1818:_NIT_AS = {
    1827:@pytest.mark.parametrize("what", [*_IDEA_AS, *_NIT_AS])
    1828:def test_an_edit_back_to_an_earlier_value_is_written(tmp_path, gh, capsys, what) -> None:
    1855:@pytest.mark.parametrize("lag", [False, True])
    1856:def test_a_stopped_return_to_an_earlier_value_reruns_once(
    1868:    def primed(root: Path, state: Path) -> None:
    1904:def test_a_set_back_to_an_old_value_is_no_rerun(tmp_path, gh, capsys) -> None:

### Call 13

Command:
    sed -n 1,155p tests/test_register_github.py && sed -n 530,745p tests/test_register_github.py
Exit: 0
Output:
        docs = issues[3]
        assert docs["state"] == "OPEN"
        marks = [c["body"].splitlines()[0] for c in docs["comments"] if "sdlc:" in c["body"]]
        assert marks == ["<!-- sdlc:retired:2026-12-01-3 -->", "<!-- sdlc:entry:2026-12-01-4 -->",
                         "<!-- sdlc:entry:2026-12-02-1 -->"]  # fmt: skip
        clean = _register_writes(want, number)
        for stop in range(1, len(clean) + 1):
            got, _ = _a_close(tmp_path / f"stop{stop}", capsys, monkeypatch, land, stop)
            assert _register_state(got, number) == _register_state(want, number), stop
            assert _register_writes(got, number) == clean, stop


    # ---------------------------------------------------------------- R12, R13


    def _issues(state: dict) -> dict[int, dict]:
        return {i["number"]: i for i in state["issues"]}


    def _new(root: Path, capsys, slug: str, seed: str, worktree: bool = True) -> tuple[int, str]:

### Call 14

Command:
    grep -n "def gh\b\|def gh(" -A30 tests/conftest.py | head -60; grep -n "FAKE_GH_FAIL_AFTER\|FAKE_GH_STATE\|FAKE_GH_FAIL\b\|FAKE_GH_[A-Z_]*" tests/*.py tests/**/* 2>/dev/null | grep -o "FAKE_GH_[A-Z_]*" | sort | uniq -c
Exit: 0
Stages: 0 0 0 0
Output:
    493-
    494-        fake_gh.stand_in(monkeypatch, bin_dir / "gh", _scripts_with("_tracker_module"))
    495-        request.addfinalizer(lambda: fake_gh.check_refusals(request.node.nodeid))
       4 FAKE_GH_ASSOC
      10 FAKE_GH_DEFAULT
      54 FAKE_GH_FAIL
      60 FAKE_GH_FAIL_AFTER
      20 FAKE_GH_FAIL_FLAG
      76 FAKE_GH_FAIL_PR
      12 FAKE_GH_HOLD_PR
      12 FAKE_GH_LAG
      12 FAKE_GH_NOAUTH
       8 FAKE_GH_PAGE
       4 FAKE_GH_PY
      20 FAKE_GH_REMOTE
       6 FAKE_GH_SIGNED_OUT
      10 FAKE_GH_SLEEP
      18 FAKE_GH_START
      52 FAKE_GH_STATE
      10 FAKE_GH_USER

### Call 15

Command:
    grep -n "^def _bare\|^def _repo\|^def _shipped\|^def _yes\|^def _merge\|^def _close\b\|^def _check\b\|^def _direct" tests/test_pull_request.py tests/test_direct_landing.py
Exit: 0
Output:
    tests/test_pull_request.py:52:def _repo(tmp_path: Path, config: str = PR, remote: bool = True) -> Path:
    tests/test_pull_request.py:71:def _bare(tmp_path: Path) -> Path:
    tests/test_pull_request.py:696:def _shipped(
    tests/test_pull_request.py:721:def _close(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    tests/test_pull_request.py:728:def _yes(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    tests/test_pull_request.py:1306:def _merge(tmp_path: Path, bare: Path, fake, branch: str, how: str = "rebase") -> str:
    tests/test_direct_landing.py:23:def _check(root, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    tests/test_direct_landing.py:27:def _direct(root, capsys, monkeypatch, **flags) -> tuple[int, dict]:

### Call 16

Command:
    sed -n 40,90p tests/test_pull_request.py; sed -n 690,745p tests/test_pull_request.py; sed -n 1300,1340p tests/test_pull_request.py; sed -n 1,120p tests/test_direct_landing.py
Exit: 0
Output:
    @pytest.mark.parametrize("floor", ["write", "maintain", "admin"])
    def test_direct_is_offered_by_rank_and_never_on_an_unknown_role(
        tmp_path, fake, remote, capsys, monkeypatch, floor
    ) -> None:
        """R5: offered at or above the floor (`read` < `triage` < `write` < `maintain` < `admin`),
        never below it, and never on a role GitHub didn't give: another word, or a failed read."""
        root = pr._repo(tmp_path, pr.PR + f'direct = "{floor}"\n')
        pr._shipped(root)
        rank = ("read", "triage", "write", "maintain", "admin")
        for said in (*ROLES, "OWNER", "fail"):
            fake.set(role=said)
            code, out = _check(root, capsys, monkeypatch)
            role = said.lower() if said in ROLES else None
            offered = role is not None and rank.index(role) >= rank.index(floor)
            assert code == 0 and out["direct"]["role"] == role, (said, out)
            assert out["direct"]["offered"] is offered, (said, out)
            assert (out["direct"]["why"] is None) is offered, (said, out)
            assert ("land it directly" in out["question"]) is offered, (said, out)

### Call 17

Command:
    grep -n "^def \|^class \|^@pytest" tests/test_register_lands.py; grep -n "_pr_register\|_Kept\|next_entry_ids\|plans_once\|gives_away" -n tests/test_register_lands.py
Exit: 0
Output:
    448:@pytest.mark.parametrize("case", ["landed", "none", "stuck", "dropped"])
    449:def test_close_removes_the_notes_of_what_it_retires(tmp_path, capsys, monkeypatch, case) -> None:
    493:def _reads(monkeypatch) -> list[str | None]:
    506:@pytest.mark.parametrize("at", ["main", None])
    507:def test_register_plan_reads_the_register_once(tmp_path, monkeypatch, at) -> None:
    526:def test_another_backend_is_still_read_then_planned(tmp_path, monkeypatch) -> None:
    535:@pytest.mark.parametrize("clash", [False, True])
    536:def test_pr_register_plans_once_with_no_clash(tmp_path, monkeypatch, clash) -> None:
    563:def _rel(folder: Path, name: str) -> str:
    572:class _Kept:
    623:def _keeping(root: Path) -> dict[str, str]:
    627:def test_a_second_backend_needs_no_edit_to_a_caller(tmp_path, capsys, monkeypatch) -> None:
    274:    assert sdlc.next_entry_ids(root, "2026-10-01") == ["2026-10-01-8"]
    278:    assert sdlc.next_entry_ids(root, "2026-10-01") == ["2026-10-01-8"], "the commit still counts"
    529:    kept = _Kept()
    536:def test_pr_register_plans_once_with_no_clash(tmp_path, monkeypatch, clash) -> None:
    537:    """672 R3: `_pr_register()` plans once when no held entry is renamed, and again only after
    554:    plan, renamed = sdlc.land_change._pr_register(c, at)
    572:class _Kept:
    639:    kept, opened = _Kept(), []

### Call 18

Command:
    sed -n 1,175p tests/test_register_lands.py; sed -n 490,706p tests/test_register_lands.py; grep -rn "gives_away" tests/ | head
Exit: 0
Stages: 0 0
Output:
        assert sdlc.retro.cmd_retro_commit(root, day, asked) == 0, capsys.readouterr().out
        assert KEPT in _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
        assert "Priority: high" in _keeping(root)["2026-10-01-1"] and "2026-10-24-1" in _keeping(root)
        assert {"plan", "write", "files"} <= reached()

        tree, folder = _open(root, "reopen", "2026-10-01-2")
        _held(folder, _entry("2026-10-25-1", "Held to close"))
        _ship(root, tree, folder)
        reached()
        code, out = _close(root, "001", capsys)
        assert code == 0 and "register_left" not in out, out
        assert _git(root, "log", "-1", "--format=%s") == f"Close {folder.name}"
        assert KEPT in _git(root, "show", "--name-only", "--format=", "HEAD").splitlines()
        assert "2026-10-01-2" not in _keeping(root) and "2026-10-25-1" in _keeping(root)
        assert _git(root, "status", "--porcelain") == ""
        assert {"plan", "write", "files"} <= reached()

        assert opened == [] and not (root / INBOX).exists(), opened
        assert INBOX not in _git(root, "ls-files").splitlines()
    tests/test_pull_request.py:1041:def test_a_held_id_the_base_gives_away_is_filed_under_the_next(

### Call 19

Command:
    grep -n "two_clashes\|renumbered\|Filed .* as" tests/*.py | head -30; sed -n 1030,1120p tests/test_pull_request.py
Exit: 0
Output:
        assert push(root, "origin", "001-thing", new, None, "main") is not None
        assert push(root, "origin", "001-thing", new, new, "main") is not None
        assert _git(_bare(tmp_path), "rev-parse", "001-thing") == head
        assert push(root, "origin", "001-thing", new, head, "main") is None
        assert _refs(_bare(tmp_path)).splitlines() == [
            f"refs/heads/001-thing {new}",
            f"refs/heads/main {head}",
        ]


    def test_a_commit_close_didn_t_push_is_never_overwritten(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R13: found before the push, on a branch never proposed and on one waiting, it is listed, and
        nothing is pushed."""
        root = _repo(tmp_path)
        _, branch = _shipped(root)
        clone = _teammate(tmp_path, remote)
        _git(clone, "push", "-q", "origin", f"origin/main:refs/heads/{branch}")
        theirs = _push_theirs(clone, branch, {"fix.txt": "x\n"}, "Their fixup")

### Call 20

Command:
    grep -n "def _run_close_steps" -A60 scripts/closing.py | head -90
Exit: 0
Stages: 0 0
Output:
    1786-            if name == "merge" and c.own_repo and _merged_scripts(main, before, trunk):
    1787-                # The rest runs as the code this merge brought, which says when its `Close`
    1788-                # commit is made, and this hold is let go then (`_hand_back()`).
    1789-                report["skipped"] = [n for n, _ in steps[i + 1 :]]
    1790-                return _handoff(main, _same_run(c), "merged", report, release=hold.close)
    1791-    if c.plan["on"]:
    1792-        _step_push(c)
    1793-    elif nudge := sdlc._nudge(main, c.cfg):
    1794-        report["unpushed"] = nudge
    1795-    if c.deploy:
    1796-        _step_deploy(c)
    1797-    if c.wipe and c.wipe["runs"]:
    1798-        _step_cleanup(c)
    1799-    return _emit(report, 0)
    1800-
    1801-
    1802-def _step_merge(c: _Close) -> str | None:
    1803-    # Under `_main_lock()`: a deploy another close recorded since `_close_refusals()` read it
    1804-    # still holds this merge (448 R9), since each close writes its `pending` under the same lock.
    1805-    if not c.landed and (held := _open_deploys(c)):

### Call 21

Command:
    sed -n 186,200p scripts/register_file.py; sed -n 539,545p scripts/register_github.py; grep -n "def _kept\b\|def _kept(" -A15 scripts/closing.py; grep -n "def held_entries" -A40 scripts/sdlc.py | head -50
Exit: 0
Stages: 0 0
Output:
    8036-                    "`## [<id>] [<kind>] <title>`, or fence it"
    8037-                )
    8038-            elif heading["id"] in out["ids"]:
    8039-                out["problems"].append(
    8040-                    f"line {n}: {heading['id']} is held twice: keep one, or take a new id from "
    8041-                    "`next-entry`"
    8042-                )
    8043-            else:
    8044-                out["ids"].append(heading["id"])
    8045-            seen = True
    8046-        elif not seen and line.strip() and not line.startswith(("# ", ">")):
    8047-            if m := RETIRE_LINE_RE.match(line.strip()):
    8048-                out["retire"].append((m.group(1), m.group(2).strip()))
    8049-            elif verb:
    8050-                verb(n, line.strip())
    8051-            else:
    8052-                out["problems"].append(
    8053-                    f"line {n}: neither a `Retire <id>: <reason>` line nor an entry"
    8054-                )
    8055-    for i, start, end in _entry_spans(lines):

### Call 22

Command:
    grep -n "_close_commit(" scripts/*.py; grep -n "def _step_remove_folder" -A30 scripts/closing.py
Exit: 0
Output:
    1896-    kept = (intent, _kept(c, sdlc.ENTRIES))
    1897-    err = _close_commit(c.main, c.branch, c.sha, where, trailers, closes, c.report, kept)
    1898-    if err is None and tracked and c.deploy:
    1899-        _note_deploying(c)
    1900-    return err
    1901-
    1902-
    1903-def _note_deploying(c: _Close) -> None:
    1904-    # This run landed the change: the deploy is `deploying` from now, inside the same hold of
    1905-    # `_main_lock()`, so a close that stops before it ends still leaves it seen (448 R8), and
    1906-    # under its own lock, held until its outcome is written (488 R5).
    1907-    entry = {"state": "deploying", "command": c.deploy["command"], "at": sdlc._checked_now()}
    1908-    if not _hold_deploy(c):
    1909-        c.unheld = True
    1910-        entry = {"state": "stopped", "command": c.deploy["command"], "exit": None,
    1911-                 "why": "its lock couldn't be taken", "at": entry["at"]}  # fmt: skip
    1912-    c.unrecorded = sdlc._write_deploy_record(c.main, c.branch, entry)
    1913-    if c.unrecorded:
    1914-        c.report["deploy_record_failed"] = c.unrecorded
    1915-

### Call 23

Command:
    sed -n 600,700p scripts/register_github.py
Exit: 0
Output:
            first = (sdlc.entry_issues(entry) or [None])[0]
            if first is None:
                return None, None
            key = f"adopt:{ident}:{first}"
            if key not in sends(self.home):
                if first in self.view["issues"]:
                    return None, None  # a seed's holder already, or a retired one's
                found, why = self.tracker.issue(first)
                if found is None:
                    return None, f"#{first}, {ident}'s Issue:, can't be read: {why}"
                if not adoptable(found):
                    return None, None
            else:
                found = None
            labels = labels_of(entry)
            # A stopped run's label that landed shows in `plan()`'s fresh read, which this step reads
            # before it writes (587): recorded done, with no second edit.
            have = (self.view["issues"].get(first) or {}).get("labels") or []
            if KIND_LABELS[sdlc.entry_kind(entry)] in have:
                _record(self.home, key, state="done", number=first)

### Call 24

Command:
    grep -n "^## \|^### \|renumber\|register" skills/close/SKILL.md | head -60; echo ----; grep -n "^## \|^### \|renumber\|register\|finished" skills/close/pull-request.md | head -60
Exit: 0
Stages: 0 0
Output:
    54:## Step 0 — The plan (mechanical, no confirmation needed)
    104:## Step 1 — Show it
    124:## Step 2 — WAIT for explicit approval
    153:When the JSON's `register.on` is `issues`, the register is on GitHub issues and no commit holds it:
    154:follow `fast-forward <git.base> to it` with `, file <register.file> and retire <register.retire>
    176:## Step 3 — Land it
    200:## Step 4 — Report and stop
    254:## Out of scope
    ----
    8:## Step 0
    12:`closed`. `unfinished`, true, is there when a `stale` is only an earlier close's own push or pull
    46:  human wants it finished all the same:
    59:## Step 1
    68:## Step 2
    78:cleanup command is another, or it is finished `--unrecorded`. A drop always asks, and so does a
    81:## Step 3
    108:- Exit 0 with `remove worktree` in `done`: merged, checked and finished, or, with `kept`, a drop
    114:## Step 4
    127:branch again before pushing more to it. With `renumbered`, name each register entry filed under
    130:For one that is finished, report as `SKILL.md` says, and that nothing was pushed: GitHub moved the

### Call 25

Command:
    sed -n 100,260p skills/close/SKILL.md; echo -----; sed -n 105,140p skills/close/pull-request.md
Exit: 0
Output:
    `done`), never forced, with no pull request. When it refuses because the push was refused, say so in
    GitHub's words as the refusal quotes them, that nothing changed here or there, and the two ways on:
    `/sdlc:close <NNN>` again, or answer `yes` to propose it. A refusal for a change behind the remote's
    base branch has the same two, with shipping it again on the new base in place of closing again.

    For a change that is waiting, report its `url`, its approvals and checks, and `next` as printed.
    With `auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and
    merge*, never squash or a merge commit. With `folded`, name each commit folded in and its author,
    and that a `Co-authored-by` line credits each one whose `credited` is `true`; the teammate takes the
    branch again before pushing more to it. With `renumbered`, name each register entry filed under
    another id, the old and the new. Say that the worktree and branch stay until it has merged.

    For one that is finished, report as `SKILL.md` says, and that nothing was pushed: GitHub moved the
    base branch. With `unrecorded`, repeat what won't be counted, and that `artifacts_kept` names the
    ref that still holds its folder. With `proposal_left`, say its record is still there and why.

    For a drop, say that its issue is the record (`archive.location`), that no commit was made and nothing
    pushed, and that `kept` names the ref holding its commits, which only this clone has. With
    `branch_left`, say the branch pushed for it earlier is still on the remote, with the command it gives,
    for the human to run.

### Call 26

Command:
    grep -n "Its limits\|next free id\|new id\|another id\|renumber\|held entr" docs/REFERENCE.md | head -30
Exit: 0
Stages: 0 0
Output:
    652:appended, under the next free id where theirs was taken meanwhile, and its ranking set on the entries
    717:**Its limits:**
    2367:**Its limits:**

### Call 27

Command:
    sed -n 680,740p docs/REFERENCE.md; grep -n "entries.md" docs/REFERENCE.md | head -20
Exit: 0
Stages: 0 0
Output:
      id. The second is given the next free one, and close says which.

    ### Reviewing a teammate's pull request: `/sdlc:review-pr`

    Where the base branch's `[git] land` is `"pr"`, `/sdlc:review-pr <number or link>`, run from the
    main checkout, has ship's reviewers read a teammate's open pull request, and posts one review under
    your own `gh` login once you say yes. It needs the GitHub tracker and a remote that is the pull
    request's repo. Your own pull request is refused, since `/sdlc:ship` reviewed it.

    - **What it reads.** The pull request's text, its diff from the merge base and the files at its
      head, into `sdlc-review/<n>/` in the git common dir. Nothing is checked out, no branch, index or
      remote-tracking ref moves, and nothing of the pull request's is run. A file that Claude Code would
    1186:- **`close`**, the same at ship's bar, and each entry the change's `entries.md` holds, only before
    1377:<reason>` line) is held in the change's own `.sdlc/work/NNN-slug/entries.md`, committed with it, and
    1386:uncommitted edits, and `/sdlc:drop` while `entries.md` holds an entry, which a drop would never
    1413:takes in (by id on its `Nits taken in:` line, or on a `Retire` line of its `entries.md`), which its
    1558:entry under its own id, so no `After:`, `Groups:`, `idea:`, `fixes:` or `entries.md` line changes,
    1686:register and every change's `entries.md`, and every commit that ever held either, so an id is never
    1870:<path>[, <path>…]: <title>`, which the landing holds in the change's `entries.md` for close to
    3698:  its yes holds it in the change's `entries.md`, once for the change and its `D<n>`, a bug with

### Call 28

Command:
    sed -n 1370,1420p docs/REFERENCE.md; sed -n 1680,1692p docs/REFERENCE.md
Exit: 0
Output:
    change's close retires. An entry an open change builds or fixes (its `idea:` or `fixes:` line) is
    never retired this way.
    `sdlc.py bugs` lists them (`--touching <path>…` to narrow), and `--introduced <path>…` names the
    closed change that last touched each path, a candidate for `Introduced by:` and never written
    without a person's word. `vet` reports a bug with no id, a severity outside the words, or an
    `Introduced by:` that names no change, and `status` prints a `■ Bugs` line. A change that fixes one
    names it on a `fixes: [<id>]` line in its intent (`/sdlc:intent <id>` writes it); `status` leaves
    never under *Needs you* (`plugins/factory/README.md`, *Your instructions about the queue*).

    **What comes next.** `sdlc.py status` ends with a `■ Next up` section: what to start once the open
    changes are done, from the main checkout's `.sdlc/work/inbox.md` and direction doc. A
    missing file adds nothing. Each entry's heading starts with its id, `## [2026-10-25-3] [idea]
    Title`: the day it came in and a count, from `sdlc.py next-entry`, which counts every checkout's
    register and every change's `entries.md`, and every commit that ever held either, so an id is never
    handed out twice. A heading without its
    count, a bare date, is not an entry. An `idea:`, `After:` or `Groups:` line names an
    entry by its id, written bare, or by its title, quoted, and titles are read for good, since the
    intents in history name seeds by them; `vet` reports an id used twice. Two optional forms in
    `.sdlc/work/inbox.md` feed it: `[bug]` in place of `[idea]` marks something already broken, and an
    `After: <id>, <id>` line in a seed's body makes it wait while any seed it names is still in the

### Call 29

Command:
    grep -n "^def fake" -B3 -A25 tests/test_pull_request.py | head -50; grep -n "viewerPermission\|role" tests/conftest.py tests/fake_gh.py | head
Exit: 0
Stages: 0 0
Output:
    341-            return [c for c in self()["calls"] if c[: len(start)] == list(start)]
    342-
    343-    return Fake()
    344-
    345-
    346-def _tracker(home: Path):
    347-    return sdlc._tracker_module("github").make(home, {"archive": {"target": "github"}})
    348-
    349-
    350-CHANGE = {"branch": "001-thing", "base": "main", "title": "A thing", "body": "Why.\n", "sha": "a"}
    tests/conftest.py:284:        for role in ("AUTHOR", "COMMITTER"):
    tests/conftest.py:285:            patched.setenv(f"GIT_{role}_NAME", "t")
    tests/conftest.py:286:            patched.setenv(f"GIT_{role}_EMAIL", "t@t")
    tests/conftest.py:542:                              "message": {"role": "assistant", "content": [use]}}))
    tests/conftest.py:544:                              "message": {"role": "user", "content": [result]}}))
    tests/conftest.py:560:    print(json.dumps({"type": "assistant", "message": {"role": "assistant", "content": content}}))
    tests/fake_gh.py:490:        if "viewerPermission" in args:
    tests/fake_gh.py:491:            # The signed-in account's role (682), as GitHub names it, `role` in the state;
    tests/fake_gh.py:493:            role = st.get("role", "ADMIN")
    tests/fake_gh.py:494:            if role == "fail":

### Call 30

Command:
    sed -n 745,760p tests/test_register_github.py && tail -20 tests/test_register_github.py && grep -n "FAIL_AFTER" -A8 tests/fake_gh.py | head -30
Exit: 0
Stages: 0 0
Output:
                     "Update 2026-12-01-1\n\n" + low):  # fmt: skip
            assert _commit(root, capsys, _edit(root, edit))[0] == 0, edit
        writes = len(_writes(gh()))
        code, report = _commit(root, capsys, _edit(root, "Set 2026-12-01-1 Priority: low\n"))
        assert code == 1 and any("changes nothing" in r for r in report["refusals"]), report
        assert len(_writes(gh())) == writes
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

### Call 31

Command:
    grep -n "_a_close(" tests/*.py
Exit: 0
Output:
    tests/test_archive.py:3336:def test_a_failed_runtime_read_never_stops_a_close(tmp_path, gh, capsys, monkeypatch) -> None:
    tests/test_land_pr.py:1110:def _a_close(root: Path, name: str, trailer: str | None, *parents: str) -> str:
    tests/test_land_pr.py:1136:    _a_close(root, name, None)
    tests/test_land_pr.py:1137:    _a_close(root, name, "Sdlc-LandedVia: way=pr commits=2")
    tests/test_land_pr.py:1138:    _a_close(root, name, "Sdlc-LandedVia: way=local commits=1")
    tests/test_land_pr.py:1140:    _a_close(root, name, "Sdlc-LandedVia: way=pr commits=1", side)
    tests/test_land_pr.py:1147:    made = _a_close(root, name, "Sdlc-Base: abc\nSdlc-LandedVia: way=pr commits=1")
    tests/test_push.py:357:def test_status_never_counts_a_commit_that_only_looks_like_a_close(tmp_path, capsys, monkeypatch):
    tests/test_register_github.py:706:def _a_close(
    tests/test_register_github.py:753:    want, (number,) = _a_close(tmp_path / "clean", capsys, monkeypatch, land, None)
    tests/test_register_github.py:766:        got, _ = _a_close(tmp_path / f"stop{stop}", capsys, monkeypatch, land, stop)

### Call 32

Command:
    python3 - <<'EOF'
    p='tests/test_register_github.py'
    s=open(p).read()
    s=s.replace('''    tmp_path, capsys, monkeypatch, land: str, stop: int | None, taken: bool = False
    ) -> tuple[dict, list]:
        """A change fixing the bug and retiring a nit, filing one, landed `land`, with GitHub losing
        its answer to the `stop`th write of the close and the close run again: what GitHub holds, and
        the change's number and the last run's report. With `taken`, a teammate filed first under the
        id the nit is held as (739)."""''','''    tmp_path, capsys, monkeypatch, land: str, stop: int | None, taken: bool = False,
        said: list | None = None,
    ) -> tuple[dict, list]:
        """A change fixing the bug and retiring a nit, filing one, landed `land`, with GitHub losing
        its answer to the `stop`th write of the close and the close run again: what GitHub holds, and
        the change's number. With `taken`, a teammate filed first under the id the nit is held as
        (739); `said` gets the last run's report."""''')
    s=s.replace('''    assert "inbox.md" not in landed, "the Close commit holds no register"
        return json.loads(state.read_text()), [number, out]''','''    assert "inbox.md" not in landed, "the Close commit holds no register"
        if said is not None:
            said.append(out)
        return json.loads(state.read_text()), [number]''')
    open(p,'w',newline="\n").write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 33

Command:
    grep -n "held=HELD\|    said: list | None = None," tests/test_register_github.py
Exit: 0
Output:
    708:    said: list | None = None,
    726:    _, branch = tpr._shipped(root, held=HELD, fixes="2026-12-01-2")

### Call 34

Command:
    uv run --group dev pytest -q -x tests/test_register_github.py -k "test_a_local_close_files_a_taken_id_under_the_next or test_a_renamed_entry_is_filed_once_after_any_stop" 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
                    {"issues": [*_holders(), *([_theirs()] if taken else [])]}, number
                ), "the first run writes no register"
                tpr._merge(tmp_path, bare, _State(state), branch)
            before = json.loads(state.read_text()).get("writes", 0)
            if stop is not None:
                monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(before + stop))
                code, out = _landing(root, branch[:3], capsys, monkeypatch, land)
                monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
            if stop is None or code != 0:
                # A write whose loss stops nothing (the archive's, say) leaves a finished close.
                code, out = _landing(root, branch[:3], capsys, monkeypatch, land)
    >       assert code == 0, (stop, out)
    E       AssertionError: (None, {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-ja...d holds 2026-12-02-1, which the register holds with other text: give the held entry a new id fr
    E       assert 1 == 0

    <path-to-clone>/.claude/worktrees/739-a-held-entry-whose-id-is-taken-lands-once/tests/test_register_github.py:743: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_a_local_close_files_a_taken_id_under_the_next
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 95 deselected in 2.05s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_renamed_entry_is_filed_once_after_any_stop" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: (None, {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-ja...d holds 2026-12-02-1, which the register holds with other text: give the held entry a new id fr
    E       assert 1 == 0
    E           AssertionError: 5
    E           assert ['<!-- sdlc:e...-12-02-3 -->'] == ['<!-- sdlc:e...-12-02-2 -->']
    E
    E             Left contains one more item: '<!-- sdlc:entry:2026-12-02-3 -->'
    E             Use -v to get more diff
    E           AssertionError: 5
    E           assert ['<!-- sdlc:e...-12-02-3 -->'] == ['<!-- sdlc:e...-12-02-2 -->']
    E
    E             Left contains one more item: '<!-- sdlc:entry:2026-12-02-3 -->'
    E             Use -v to get more diff
    3 failed, 96 deselected in 26.78s

### Call 36

Command:
    sed -n 1,60p scripts/closing.py | grep -n "^import\|^from" ; grep -n "^RE\|^[A-Z_]* = " scripts/closing.py | head -30; grep -n "def _entry_spans" -A12 scripts/sdlc.py
Exit: 0
Output:
    1178:DEPLOY_TIMEOUT = 1800  # seconds for the host's deploy; a hung one is stopped, never run again
    1179:DEPLOY_LINE = 300  # characters of a stopped deploy's last line, and of each tail line, kept
    1180:DEPLOY_TAIL = 20  # non-empty lines of each stream a stopped deploy's record keeps (463 R4)
    2280:LANDED_VIA = "Sdlc-LandedVia"
    2283:REMADE = ("Sdlc-Base", "Sdlc-Fixes", "Sdlc-Origin", LANDED_VIA)
    2414:PULL_BASE_TIMEOUT = 30
    2418:RUNNING_CODE = ("scripts/", "guide/", "templates/", "hooks/", ".claude-plugin/", "plugins/factory/")
    7988:def _entry_spans(lines: list[str]) -> list[tuple[str, int, int]]:
    7989-    """Each entry in a register's or an edit file's lines, in order: its id, and its lines from its
    7990-    heading through the line before the next `## ` outside a fence, or the end."""
    7991-    spans: list[tuple[str, int, int]] = []
    7992-    current: tuple[str, int] | None = None
    7993-    fenced = False
    7994-    for n, line in enumerate(lines):
    7995-        if FENCE_RE.match(line):
    7996-            fenced = not fenced
    7997-        if fenced or not line.startswith("## "):
    7998-            continue
    7999-        if current:
    8000-            spans.append((*current, n))

### Call 37

Command:
    sed -n 1,140p scripts/closing.py | grep -n "import\|^\"\"\"" | head; sed -n 1,60p scripts/closing.py
Exit: 0
Output:
    (`claim()` and `inbox-commit` take the lock, release and publish push, `main()` runs close), and
    the tests as `sdlc.closing.<name>`. `sdlc` is unbound while this file loads, so nothing evaluated
    at load (a default argument, a module-level statement) may read it.

    What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
    `cmd_publish`, by `cmd_close`, `cmd_release` and `land_release.py`'s `_push_tags()` through
    `_push_plan()`, and by `land_change.py`'s `_push_direct()`, a direct landing's (682) one push of its
    `Close` to the base branch, behind close's own answer. `_push_change()` is the one forced push,
    called by `land_change.py`'s `_propose()` for a change's own branch, by `land_release.py`'s
    `_propose_release()` and `_drop_release_branch()` for `sdlc.RELEASE_BRANCH`, and by
    `land_record.py`'s `_push_record()` and `_drop_record_branch()` for a record's own
    (`sdlc.RECORD_BRANCH_RE`): never the base's, with a lease naming the exact commit expected there.
    The branch a release's closed pull request left is deleted only by the local release after it, on a
    yes that named it and with `git.push` naming release. While a change waits on its pull request, its
    `Close` commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local
    branch, whose folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop
    is safe to rerun, and close never merges, approves or rebases on GitHub. `sdlc.py checkout` (535)
    writes that record too, on another machine: `proposed_entry()` reads it back from the `Close` commit
    close made, and `adopt_proposal()` keeps it. Close holds `_main_lock()` from its merge to its
    `Close` commit, reentrant within a thread and inherited by a handed-off close through

### Call 38

Command:
    python3 - <<'EOF'
    p='scripts/land_change.py'
    s=open(p).read()
    pairs=[
    ('''    register = sdlc.register_of(c.main)
        try:
            plan, renamed = _pr_register(c, c.trunk)
        except OSError as e:
            return f"the register can't be read: {e}. Close again once it can"
        if plan["refusals"]:
            return "; ".join(plan["refusals"])
        _, why = register.write(c.main, plan)
        c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
        c.report["register_issues"] = plan.get("issues") or []
        if renamed:
            c.report["renumbered"] = renamed
        return''','''    register = sdlc.register_of(c.main)
        try:
            plan = _pr_register(c, c.trunk)
        except OSError as e:
            return f"the register can't be read: {e}. Close again once it can"
        if plan["refusals"]:
            return "; ".join(plan["refusals"])
        # The ids given recorded before the first write (739), so a rerun files under them.
        sdlc.register_github.give(c.main, c.branch, plan["fresh"])
        _, why = register.write(c.main, plan)
        c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
        c.report["register_issues"] = plan.get("issues") or []
        renumbered = sdlc.closing._composed(plan["renumbered"], plan.get("renamed") or {})
        sdlc.closing._say_renumbered(c.report, renumbered, True)
        return'''),
    ('''    plan, renamed = _pr_register(c, c.tip if sdlc.closing._held_here(c.main, c.tip) else c.trunk)
        c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
        if renamed:
            c.report["renumbered"] = renamed
        return''','''    plan = _pr_register(c, c.tip if sdlc.closing._held_here(c.main, c.tip) else c.trunk)
        c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
        sdlc.closing._say_renumbered(c.report, plan["renumbered"], False)
        return'''),
    ('''def _pr_register(c: sdlc.closing._Close, at: str) -> tuple[dict, dict[str, str]]:
        """`register_plan()` for the change on the register commit `at` holds, and the held entries it
        filed under another id, `{old: new}`: two proposals can each hold an id the other lands first,
        so one the register gives to another entry takes its day's next free one instead of a refusal,
        and what the change's own held entries say of it follows."""
        main = c.main
        intent = sdlc.closing._kept(c, "intent.md") or ""
        held = sdlc.held_entries(sdlc.closing._kept(c, sdlc.ENTRIES) or "")
        renamed: dict[str, str] = {}
        first = sdlc.closing.register_plan(main, intent, held, at)
        for i in first["clash"]:
            day = i.rsplit("-", 1)[0]
            taken = sum(old.rsplit("-", 1)[0] == day for old in renamed)
            renamed[i] = sdlc.next_entry_ids(main, day, taken + 1)[-1]
        if not renamed:
            return first, renamed
        # One pass, so an id just given is never taken for one to replace.
        olds = re.compile(rf"(?<![\\w-])(?:{'|'.join(map(re.escape, renamed))})(?![\\w-])")
        chunks = {renamed.get(i, i): olds.sub(lambda m: renamed[m.group()], chunk)
                  for i, chunk in held["chunks"].items()}  # fmt: skip
        held = {**held, "ids": [renamed.get(i, i) for i in held["ids"]], "chunks": chunks}
        return sdlc.closing.register_plan(main, intent, held, at), renamed''','''def _pr_register(c: sdlc.closing._Close, at: str) -> dict:
        """`register_plan()` for the change on the register commit `at` holds, from the texts close
        kept, through close's own (`_branch_register_plan()`): two proposals can each hold an id the
        other lands first, so one the register gives to another entry takes its day's next free one
        instead of a refusal (`renumbered`), as a local close does."""
        kept = (sdlc.closing._kept(c, "intent.md"), sdlc.closing._kept(c, sdlc.ENTRIES))
        return sdlc.closing._branch_register_plan(c.main, c.branch, at, kept)'''),
    ('''    plan, renamed = _pr_register(c, commit)
        if plan["refusals"]:
            return {}, "; ".join(plan["refusals"])
        c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
        if renamed:
            c.report["renumbered"] = renamed
        tree, why = _pr_tree(main, commit, folder, sdlc.register_of(main).files(plan))''','''    plan = _pr_register(c, commit)
        if plan["refusals"]:
            return {}, "; ".join(plan["refusals"])
        c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
        sdlc.closing._say_renumbered(c.report, plan["renumbered"], False)
        files = sdlc.register_of(main).files(plan)
        tree, why = _pr_tree(main, commit, folder, files)'''),
    ('''    for old, new in renamed.items():
            said += f"\\nFiled {old} as {new}: the register had given {old} to another entry."''','''    # Only where the commit holds the register: on issues the finish gives the id (739 R11).
        for old, new in plan["renumbered"].items() if files else ():
            said += f"\\nFiled {old} as {new}: the register had given {old} to another entry."'''),
    ]
    for a,b in pairs:
        assert s.count(a)==1, a[:80]
        s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    python3 - <<'EOF'
    p='scripts/land_change.py'
    s=open(p).read()
    pairs=[
    ('''    sdlc._git(c.main, "update-ref", c.start, entry["base"])
        c.sha = sdlc._git(c.main, "rev-parse", "--short", c.branch) or "?"
        register = (
            [("register", _step_register)] if sdlc.register_of(c.main) is sdlc.register_github else []
        )
        steps = [
            ("merge", _step_take_direct),
            ("verify", _step_direct_shape),
            *register,
            ("archive", sdlc.closing._step_archive),
            ("record landing", _step_record_landing),
            ("remove worktree", sdlc.closing._step_remove_worktree),
            ("delete branch", sdlc.closing._step_delete_branch),
        ]
        try:
            return sdlc.closing._run_close_steps(c, steps)
        finally:
            sdlc.closing._let_deploy_go(c)
    ''','''    sdlc._git(c.main, "update-ref", c.start, entry["base"])
        c.sha = sdlc._git(c.main, "rev-parse", "--short", c.branch) or "?"
        if sdlc.register_of(c.main) is not sdlc.register_github:
            # The `Close` the remote now holds was the file register's write: its ids are final.
            sdlc.closing._say_renumbered(c.report, c.report.get("renumbered") or {}, True)
        try:
            return sdlc.closing._run_close_steps(c, _direct_steps(c))
        finally:
            sdlc.closing._let_deploy_go(c)


    def _direct_steps(c: sdlc.closing._Close) -> list[tuple[str, object]]:
        # The steps of a direct landing's finish, which its `--check` lists too (739 R12): the
        # register on GitHub issues is written once the remote holds the `Close` (558 R11).
        register = (
            [("register", _step_register)] if sdlc.register_of(c.main) is sdlc.register_github else []
        )
        return [
            ("merge", _step_take_direct),
            ("verify", _step_direct_shape),
            *register,
            ("archive", sdlc.closing._step_archive),
            ("record landing", _step_record_landing),
            ("remove worktree", sdlc.closing._step_remove_worktree),
            ("delete branch", sdlc.closing._step_delete_branch),
        ]
    '''),
    ('''        names = ["merge", "verify", "archive", "record landing", "remove worktree",
                     "delete branch", *(name for name, command in ran.items() if command)]  # fmt: skip''','''        names = [name for name, _ in _direct_steps(c)]
            names += [name for name, command in ran.items() if command]'''),
    ]
    for a,b in pairs:
        assert s.count(a)==1, a[:80]
        s=s.replace(a,b)
    open(p,'w',newline="\n").write(s)
    EOF
    grep -n "^import re\|re\.\(compile\|sub\|search\|match\|escape\|fullmatch\|findall\)" scripts/land_change.py | head
Exit: 0
Stages: 0 0
Output:
    26:import re
    598:        return log and re.sub(r"^(?:@@ .*|index [0-9a-f]+\.\.[0-9a-f]+.*)$", "", log, flags=re.M)
    629:CREDIT_RE = re.compile(r"^co-authored-by:.*<([^<>]*)>\s*$", re.I | re.M)
    630:TRAILER_LINE_RE = re.compile(r"[A-Za-z0-9-]+:\s|\s+\S")
    718:    intent = re.sub(rf"\A# {re.escape(heading)}\n+(?:>.*\n)*\n*", "", intent)
    1925:    ours = re.search(r"(\d+)\.(\d+)", sdlc._git(main, "version") or "")

### Call 40

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_local_close_files_a_taken_id_under_the_next or test_a_renamed_entry_is_filed_once_after_any_stop or test_close_files_on_issues_once" 2>&1 | grep -E "^E  |passed|failed|Error" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-<user>...hive': {'target': 'github', 'location': 'https://github.com/o/r/issues/5', 'closes': 'Closes #5
    E       assert {'2026-12-02-...2026-12-02-4'} == {'2026-12-02-...2026-12-02-2'}
    E
    E         Differing items:
    E         {'2026-12-02-1': '2026-12-02-4'} != {'2026-12-02-1': '2026-12-02-2'}
    E         Use -v to get more diff
    <path-to-clone>/.claude/worktrees/739-a-held-entry-whose-id-is-taken-lands-once/tests/test_register_github.py:808: AssertionError
    1 failed, 5 passed, 93 deselected in 109.32s (0:01:49)

### Call 41

Command:
    grep -n "2026-12-02-3" tests/test_register_github.py
Exit: 0
Output:
    778:## [2026-12-02-3] [nit] Say when a reopened draft moves
    811:    (follows,) = _marks(got, "2026-12-02-3")

### Call 42

Command:
    sed -i '' 's/2026-12-02-3\] \[nit\] Say when/2026-12-03-1] [nit] Say when/; s/_marks(got, "2026-12-02-3")/_marks(got, "2026-12-03-1")/' tests/test_register_github.py && grep -n "2026-12-03-1" tests/test_register_github.py && ls tests/*-E 2>/dev/null; uv run --group dev pytest -q tests/test_register_github.py -k "test_a_local_close_files_a_taken_id_under_the_next" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    778:## [2026-12-03-1] [nit] Say when a reopened draft moves
    811:    (follows,) = _marks(got, "2026-12-03-1")
    1423:               "body": "<!-- sdlc:seed:2026-12-03-1 -->\n" + FILED_BODY}  # fmt: skip
    1430:    third = "## [2026-12-03-1] [idea] Keep the pin order\n\nThe order is lost on a reload.\n"
    1433:    assert rg.holder_of(root, "2026-12-03-1") not in (None, 10), rg.holder_of(root, "2026-12-03-1")
    (eval):1: no matches found: tests/*-E
    .                                                                        [100%]
    1 passed, 98 deselected in 12.66s
    [This command modified 1 file you've previously read: tests/test_register_github.py. Call Read before editing.]

### Call 43

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_renamed_entry_is_filed_once_after_any_stop" 2>&1 | grep -E "^E  .*Assertion|passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    3 passed, 96 deselected in 63.61s (0:01:03)

### Call 44

Command:
    sed -n 301,385p scripts/register_github.py
Exit: 0
Output:
            if held:
                out["seeds"].setdefault(held, h["number"])
            elif h["number"] in adopted:
                out["problems"].append(
                    f"#{h['number']} was labelled to hold a seed someone filed, and its entry isn't "
                    "posted yet: the stopped run's rerun posts it"
                )
            elif said:
                out["seeds"].setdefault(said.group(1), h["number"])
            else:
                out["problems"].append(
                    f"#{h['number']} carries a seed label with no seed marker and no entry a member "
                    "wrote: it holds no seed"
                )
        return out


    def _order(ident: str) -> tuple[str, int]:
        day, _, n = ident.rpartition("-")
        return day, int(n)

### Call 45

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "only_the_writing or another_clone or taken_since or never_given_again or same_moment_rename or can_change or only_when_it_is_final" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -40
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'renumbered'
    E       AssertionError: {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-<user>...hive': {'target': 'github', 'location': 'https://github.com/o/r/issues/5', 'closes': 'Closes #5
    E       assert {'2026-12-02-...2026-12-02-2'} == {'2026-12-02-...2026-12-02-3'}
    E
    E         Differing items:
    E         {'2026-12-02-1': '2026-12-02-2'} != {'2026-12-02-1': '2026-12-02-3'}
    E         Use -v to get more diff
    E       AssertionError: {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-<user>..._same_mome3/repo', 'archive': {'target': 'github', 'location': 'https://github.com/o/r/issues/5
    E       assert {'2026-12-02-...2026-12-02-2'} == {'2026-12-02-...2026-12-02-3'}
    E
    E         Differing items:
    E         {'2026-12-02-1': '2026-12-02-2'} != {'2026-12-02-1': '2026-12-02-3'}
    E         Use -v to get more diff
    FAILED tests/test_register_github.py::test_only_the_writing_step_records_a_given_id
    FAILED tests/test_register_github.py::test_another_clone_finishes_a_renamed_entry_once
    FAILED tests/test_register_github.py::test_close_reports_a_same_moment_rename[False-local]
    FAILED tests/test_register_github.py::test_close_reports_a_same_moment_rename[False-pr]
    FAILED tests/test_register_github.py::test_close_reports_a_same_moment_rename[True-local]
    FAILED tests/test_register_github.py::test_close_reports_a_same_moment_rename[True-pr]
    6 failed, 8 passed, 98 deselected in 34.76s

### Call 46

Command:
    grep -n "test_pull_request\|tpr\.sdlc\|^sdlc = \|^import" tests/test_register_github.py | head; sed -n 1,40p tests/test_pull_request.py | grep -n "sdlc ="
Exit: 0
Stages: 0 0
Output:
    11:import importlib.util
    12:import json
    13:import re
    14:import subprocess
    17:import pytest
    31:sdlc = _load()
    665:    `tests/test_pull_request.py`'s `fake` is."""
    698:    import test_pull_request as tpr
    717:    import test_pull_request as tpr
    737:    import test_pull_request as tpr
    31:sdlc = _load()

### Call 47

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "only_the_writing or another_clone or same_moment_rename" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -40
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'renumbered'
    E       KeyError: 'renumbered'
    E       AssertionError: {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-<user>...hive': {'target': 'github', 'location': 'https://github.com/o/r/issues/5', 'closes': 'Closes #5
    E       assert {'2026-12-02-...2026-12-02-2'} == {'2026-12-02-...2026-12-02-3'}
    E
    E         Differing items:
    E         {'2026-12-02-1': '2026-12-02-2'} != {'2026-12-02-1': '2026-12-02-3'}
    E         Use -v to get more diff
    E       AssertionError: {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-<user>..._same_mome3/repo', 'archive': {'target': 'github', 'location': 'https://github.com/o/r/issues/5
    E       assert {'2026-12-02-...2026-12-02-2'} == {'2026-12-02-...2026-12-02-3'}
    E
    E         Differing items:
    E         {'2026-12-02-1': '2026-12-02-2'} != {'2026-12-02-1': '2026-12-02-3'}
    E         Use -v to get more diff
    FAILED tests/test_register_github.py::test_close_reports_a_same_moment_rename[False-local]
    FAILED tests/test_register_github.py::test_close_reports_a_same_moment_rename[False-pr]
    FAILED tests/test_register_github.py::test_close_reports_a_same_moment_rename[True-local]
    FAILED tests/test_register_github.py::test_close_reports_a_same_moment_rename[True-pr]
    4 failed, 3 passed, 105 deselected in 15.93s

### Call 48

Command:
    cat > /tmp/dbg739.py <<'EOF'
    import json, test_pull_request as tpr
    real_r = tpr.sdlc.register_github._renames
    def spy(run, plan):
        seen = tpr.sdlc.register_github.view(tpr.sdlc.register_github.fresh(run.home), ())
        i = plan["file"][0]
        print("FILE", plan["file"], "ENTRY", seen["entries"].get(i), "PROBLEMS", seen["problems"])
        print("SENDS", {k: v for k, v in tpr.sdlc.register_github.sends(run.home).items() if k.startswith("post:")})
        r = real_r(run, plan); print("RENAMED", plan.get("renamed"), r); return r
    tpr.sdlc.register_github._renames = spy
    EOF
    cp /tmp/dbg739.py tests/_dbg739.py && uv run --group dev pytest -q -s tests/test_register_github.py -k "same_moment_rename and False-local" -p _dbg739 2>&1 | grep -E "FILE|SENDS|RENAMED" | head; rm tests/_dbg739.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 49

Command:
    uv run --group dev pytest -q -s tests/test_register_github.py -k "same_moment_rename and False-local" 2>&1 | grep -E "DBG" | head
Exit: 0
Stages: 1 0 0
Output:
                print("DBG write", plan["file"], plan["skipped"], plan["clash"])
    s = 'DBG write [\'2026-12-02-1\'] [] []\n{\n  "change": "004-thing",\n  "main_checkout": "/private/var/folders/77/7hp7dyv1... "1f3203a ship 004-thing"\n    ],\n    "changes": 1,\n    "closes": [\n      4\n    ],\n    "oldest_days": 0\n  }\n

### Call 50

Command:
    cat > tests/conftest_dbg739.py <<'EOF'
    EOF
    rm tests/conftest_dbg739.py
    cat > /tmp/run739.py <<'EOF'
    import sys, json
    sys.path.insert(0, "tests")
    import test_pull_request as tpr
    rg = tpr.sdlc.register_github
    real = rg._renames
    def spy(run, plan):
        seen = rg.view(rg.fresh(run.home), ())
        i = plan["file"][0]
        sys.stderr.write(f"DBG entry {seen['entries'].get(i)} problems {seen['problems']}\n")
        sys.stderr.write(f"DBG sends {[ (k,v) for k,v in rg.sends(run.home).items() if k.startswith('post:')]}\n")
        r = real(run, plan)
        sys.stderr.write(f"DBG renamed {plan.get('renamed')} {r}\n")
        return r
    rg._renames = spy
    import pytest
    sys.exit(pytest.main(["-q", "-p", "no:cacheprovider", "tests/test_register_github.py", "-k", "same_moment_rename and False-local"]))
    EOF
    uv run --group dev python /tmp/run739.py 2>&1 | grep DBG | head
Exit: 0
Stages: 1 1 0
Output:
    (Bash completed with no output)

### Call 51

Command:
    sed 's/"-q", "-p"/"-q", "-s", "-p"/' /tmp/run739.py > /tmp/run739b.py && uv run --group dev python /tmp/run739b.py 2>&1 | grep -E "DBG|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    1 failed, 111 deselected in 1.48s

### Call 52

Command:
    uv run --group dev pytest -q -s tests/test_register_github.py -k "same_moment_rename and False-local" 2>&1 | grep -E "^DBG" | head -3
Exit: 0
Stages: 1 1 0
Output:
    (Bash completed with no output)

### Call 53

Command:
    uv run --group dev pytest -q -s tests/test_register_github.py -k "same_moment_rename and False-local" 2>&1 | grep -n "DBG" | cut -c1-1500 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    36:            print("DBG", made, plan.get("renamed"), v["entries"].get(planned), v["problems"],

### Call 54

Command:
    uv run --group dev pytest -q -s tests/test_register_github.py -k "same_moment_rename and False-local" 2>&1 | grep -E "^E " | cut -c1-600 | head
Exit: 0
Stages: 1 0 0 0
Output:
    E       KeyError: 'renumbered'

### Call 55

Command:
    grep -n 'file=sys.stderr)' tests/test_register_github.py
Exit: 0
Output:
    988:              [(k, x) for k, x in rg.sends(home).items() if k.startswith("post:")], file=sys.stderr)

### Call 56

Command:
    rm -f /tmp/dbg739.log; uv run --group dev pytest -q tests/test_register_github.py -k "same_moment_rename and False-local" >/dev/null 2>&1; cut -c1-1500 /tmp/dbg739.log
Exit: 0
Output:
    DBG (<function write.<locals>.<lambda> at 0x10b877ce0>, None) {} {'text': '## [2026-12-02-1] [nit] Say where a reopened draft goes\nTheme: docs\nPaths: `docs/drafts.md`\nCost: S\nValue: low\nRaised by: 004-thing (docs)\n\nThe docs never say

### Call 57

Command:
    rm -f /tmp/dbg739.log /tmp/run739*.py /tmp/dbg739.py; uv run --group dev pytest -q tests/test_register_github.py -k "same_moment_rename" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    5 passed, 107 deselected in 6.96s

### Call 58

Command:
    grep -n '@pytest.mark.parametrize("land", \["local", "pr"\])' tests/test_register_github.py
Exit: 0
Output:
    782:@pytest.mark.parametrize("land", ["local", "pr"])
    962:@pytest.mark.parametrize("land", ["local", "pr"])
    1012:@pytest.mark.parametrize("land", ["local", "pr"])

### Call 59

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "same_moment_rename or only_when_it_is_final or can_change or taken_since or never_given" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head
Exit: 0
Stages: 0 0 0
Output:
    15 passed, 100 deselected in 15.99s

### Call 60

Command:
    python3 - <<'EOF'
    p='tests/test_register_lands.py'
    s=open(p).read()
    s=s.replace('    real, asked = sdlc.closing.register_plan, sdlc.next_entry_ids\n','    real = sdlc.closing.register_plan\n')
    s=s.replace('    c = SimpleNamespace(main=root, branch=folder.name, read_at=None)\n','    c = SimpleNamespace(main=root, branch=folder.name)\n')
    s=s.replace('import json\nimport subprocess\n','import json\nimport subprocess\nimport sys\n')
    open(p,'w',newline="\n").write(s)
    EOF
    grep -n "^import" tests/test_register_lands.py; uv run --group dev pytest -q tests/test_register_lands.py 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    7:import importlib.util
    8:import json
    9:import subprocess
    10:import sys
    14:import intents
    15:import pytest
    E       TypeError: test_close_leaves_a_register_it_cannot_merge_into_and_says_why.<locals>.racing() takes from 2 to 4 positional arguments but 5 were given
    FAILED tests/test_register_lands.py::test_close_leaves_a_register_it_cannot_merge_into_and_says_why[changed]
    1 failed, 25 passed in 12.83s

### Call 61

Command:
    grep -n "def racing" -B12 -A10 tests/test_register_lands.py
Exit: 0
Output:
    422-    commit still made, and `register_left` says why."""
    423-    root, folder, planned = _shipped_with_a_held_entry(tmp_path)
    424-    if why == "refusals":
    425-        other = _entry("2026-10-02-1", "Someone else's").encode("utf-8")
    426-        _another_session_writes(monkeypatch, lambda b: b + b"\n" + other)
    427-    else:
    428-        _another_session_writes(monkeypatch, lambda b: b + b"\n" + LATE.encode("utf-8"))
    429-        real = sdlc.closing._branch_register_plan
    430-
    431:        def racing(main, branch, at=None, kept=None):
    432-            plan = real(main, branch, at, kept)
    433-            if at is None:  # close's plan on the working copy: a third edit lands after its read
    434-                reg = main / INBOX
    435-                reg.write_bytes(reg.read_bytes() + b"\nThe other session, still typing.\n")
    436-            return plan
    437-
    438-        monkeypatch.setattr(sdlc.closing, "_branch_register_plan", racing)
    439-    monkeypatch.chdir(root)
    440-    capsys.readouterr()
    441-    code = sdlc.closing.cmd_close(root, "001")

### Call 62

Command:
    uv run --group dev pytest -q tests/test_register_lands.py 2>&1 | tail -2; grep -rn "_branch_register_plan\|_pr_register" tests/ plugins/ scripts/ | grep -v "^scripts/closing.py\|^scripts/land_change.py" 
Exit: 0
Stages: 0 0
Output:
    ..........................                                               [100%]
    26 passed in 11.00s
    tests/test_register_lands.py:374:    planned = sdlc.closing._branch_register_plan(root, folder.name, "main")["text"]
    tests/test_register_lands.py:429:        real = sdlc.closing._branch_register_plan
    tests/test_register_lands.py:438:        monkeypatch.setattr(sdlc.closing, "_branch_register_plan", racing)
    tests/test_register_lands.py:571:def test_pr_register_plans_once_with_no_clash(tmp_path, capsys, monkeypatch, clash) -> None:
    tests/test_register_lands.py:573:    with no id asked for, and `_pr_register()` plans again only after renaming one, returning what
    tests/test_register_lands.py:586:        # Who asked `_branch_register_plan()` (two frames up) for this plan.
    tests/test_register_lands.py:596:    plan = sdlc.land_change._pr_register(c, at)

### Call 63

Command:
    grep -n "^def test_\|_check_direct\|skipped" tests/test_direct_landing.py | head -40
Exit: 0
Stages: 0 0
Output:
    121:def test_an_account_below_the_floor_sees_today_s_question(
    139:def test_a_qualifying_account_gets_the_third_answer_and_its_own_key(
    179:def test_the_run_reads_the_role_again(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    206:def test_way_direct_refuses_what_no_yes_named(
    234:def test_a_change_behind_the_remote_is_refused_and_never_rebased(
    253:def test_a_local_base_ahead_is_refused(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    270:def test_a_commit_added_after_the_check_is_refused(
    289:def test_a_commit_added_while_the_run_reads_is_refused_under_the_lock(
    318:def test_a_direct_landing_pushes_first_then_finishes(
    357:def test_a_refused_push_changes_nothing_here_or_there(
    400:def test_a_push_reported_failed_that_landed_still_finishes(
    431:def test_an_unreadable_remote_after_a_failed_push_keeps_the_record(
    446:def test_a_direct_record_the_remote_lacks_is_forgotten(
    468:def test_a_stop_between_the_push_and_the_finish_resumes_as_direct(
    489:def test_the_finish_moves_nothing_it_can_t_take_back(
    509:    assert code == 1 and "merge" in out["skipped"], out
    519:def test_way_direct_survives_both_handoffs(tmp_path, fake, remote, monkeypatch) -> None:
    539:def test_status_says_a_direct_landing_waits_on_close() -> None:
    546:def test_a_change_landing_directly_can_t_be_dropped(tmp_path, fake) -> None:
    556:def test_a_direct_landing_is_landed_to_release_and_retro(

### Call 64

Command:
    sed -n 468,520p tests/test_direct_landing.py
Exit: 0
Output:
            (root / "filed.txt").write_text("filed\n", encoding="utf-8")
            pr._git(root, "add", "-A")
            pr._git(root, "commit", "-q", "-m", "File it")
            return said

        with monkeypatch.context() as m:
            m.setattr(closing, "_push", pushing)
            code, out = _direct(root, capsys, monkeypatch)
        assert code == 1 and "merge" in out["skipped"], out
        assert pr._git(root, "log", "-1", "--format=%s", "main") == "File it"
        assert pr._record(root)[branch]["direct"] and tree.exists()
        pr._git(root, "rebase", "-q", "origin/main")
        pr._git(root, "push", "-q", "origin", "main")
        code, out = pr._close(root, "001", capsys, monkeypatch)
        assert code == 0 and not tree.exists() and not pr._record(root), out
        assert pr._line(root, "main")[:2] == ["File it", f"Close {branch}"]


    def test_way_direct_survives_both_handoffs(tmp_path, fake, remote, monkeypatch) -> None:
        """R16: the handoff to main's script and the one to the merged script both carry

### Call 65

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "lists_the_steps" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 32 deselected in 2.11s

### Call 66

Command:
    git grep -n "renumbered\|however the change lands\|next free id\|next free one" -- docs README.md skills plugins guide AGENTS.md | head -20
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:652:appended, under the next free id where theirs was taken meanwhile, and its ranking set on the entries
    docs/REFERENCE.md:729:  id. The second is given the next free one, and close says which.
    skills/close/pull-request.md:127:branch again before pushing more to it. With `renumbered`, name each register entry filed under
    skills/retro/pull-request.md:71:and left as they are; `renumbered`, each new entry whose id was taken meanwhile, the old id and the
    skills/ship/conflict.md:44:A resolution sometimes needs an edit beyond the conflicted files (a number one side renumbered, a

### Call 67

Command:
    sed -n '/^```sh$/,/^```$/p' .sdlc/work/739-*/checks.md | sed '1d;$d' > /tmp/chk739.sh && (set -e; . /tmp/chk739.sh) && echo PASS; git stash list >/dev/null; for f in skills/close/SKILL.md skills/close/pull-request.md docs/REFERENCE.md; do git show HEAD:$f > /tmp/base739_$(basename $f); done; sed 's#skills/close/SKILL.md#/tmp/base739_SKILL.md#; s#skills/close/pull-request.md#/tmp/base739_pull-request.md#; s#docs/REFERENCE.md#/tmp/base739_REFERENCE.md#' /tmp/chk739.sh | while read -r line; do sh -c "$line" && echo "base passes: $line" || echo "base fails"; done; uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -5
Exit: 0
Output:
    PASS
    base fails
    base fails
    base fails
    base fails
    base fails
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

### Call 68

Command:
    git diff --stat && git diff skills/ docs/ | head -90
Exit: 0
Stages: 0 0
Output:
     `deploy` in `done` (`deploy.state` `done`), say the deploy ran and exited 0. With `deploy.state`
    diff --git a/skills/close/pull-request.md b/skills/close/pull-request.md
    index 0650483a..014c33a9 100644
    --- a/skills/close/pull-request.md
    +++ b/skills/close/pull-request.md
    @@ -125,10 +125,12 @@ With `auto_merge` `false`, give `why`, and that a person merges it on GitHub wit
     merge*, never squash or a merge commit. With `folded`, name each commit folded in and its author,
     and that a `Co-authored-by` line credits each one whose `credited` is `true`; the teammate takes the
     branch again before pushing more to it. With `renumbered`, name each register entry filed under
    -another id, the old and the new. Say that the worktree and branch stay until it has merged.
    +another id, the old and the new, with `renumbered_note`. Say that the worktree and branch stay
    +until it has merged.

     For one that is finished, report as `SKILL.md` says, and that nothing was pushed: GitHub moved the
    -base branch. With `unrecorded`, repeat what won't be counted, and that `artifacts_kept` names the
    +base branch. With `renumbered`, name each register entry the finish filed under another id, the
    +old and the new, which is now the id it has on GitHub. With `unrecorded`, repeat what won't be counted, and that `artifacts_kept` names the
     ref that still holds its folder. With `proposal_left`, say its record is still there and why.

     For a drop, say that its issue is the record (`archive.location`), that no commit was made and nothing

### Call 69

Command:
    grep -n "given\|rename\|renumber" scripts/register_github.py | sed -n 1,40p | grep -n "^.*:[0-9]*:" | head -30; grep -n "R9's\|plan\[\"renamed\"\]" scripts/register_github.py
Exit: 0
Output:
    53:  it couldn't set, and `plan["renamed"]`, R9's; with `plan["keep_ids"]`, a register move's (589),
    1024:    plan["renamed"] = renamed

### Call 70

Command:
    sed -n 1040,1060p scripts/closing.py; sed -n 1085,1100p scripts/closing.py
Exit: 0
Output:
        """A `Close` commit's message as `-m` arguments, one a paragraph: the subject every reader of
        the base branch's line looks for, where the artifacts are (`said`) with `closes` under it, and
        the trailers last, where git reads them. The one shape, whichever way the change lands."""
        return [
            "-m", f"Close {branch}",
        so a rerun writes no second set of trailers or entries. `trailers` end the message, where git
        reads them as trailers; `closes`, the tracker's line for closing its issue on the push, ends
        the paragraph before. With the register on GitHub issues (558), its writes are made there
        first, after the merge and before this commit; through a pull request, by `_step_register()`
        once GitHub merged."""
        folder = f"{sdlc.work_rel(main)}/{branch}"
        if not sdlc._git(main, "ls-files", folder):
            return None
        said = f"Its artifacts are in {sha}" + (f", and archived to {where}." if where else ".")
        register = sdlc.register_of(main)

        def git(*args: str, data: bytes | None = None) -> subprocess.CompletedProcess:
            # Bytes in and out where a blob is written, so no newline is translated.
            return subprocess.run(["git", "-C", str(main), *args], input=data, capture_output=True,
                                  env=sdlc.git_env())  # fmt: skip

### Call 71

Command:
    sed -n '/^```sh$/,/^```$/p' .sdlc/work/739-*/checks.md | sed '1d;$d' > /tmp/chk739.sh && (set -e; . /tmp/chk739.sh) && echo CHECK PASS; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 1
Output:
    CHECK PASS
    E501 Line too long (101 > 100)
       --> scripts/closing.py:985:101
        |
    983 |         said = [
    984 |             f"{sdlc.ENTRIES} holds {back[i]}, which an earlier close of {branch} filed as {i}, "
    985 |             f"and the register now holds {i} with other text (#{(holders.get(i) or {}).get('issue')}"
        |                                                                                                     ^
    986 |             f"): retire the one that isn't this change's, then close again"
    987 |             for i in refused
        |

    Found 1 error.

### Call 72

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests; sed -n 36,44p scripts/land_change.py
Exit: 0
Output:
       --> tests/test_register_lands.py:199:62
        |
    198 |
        - def test_a_close_commit_names_a_new_id_only_when_it_is_final(
        -     tmp_path, capsys, monkeypatch
        - ) -> None:
    199 + def test_a_close_commit_names_a_new_id_only_when_it_is_final(tmp_path, capsys, monkeypatch) -> None:
    200 |     """739 R11: a local close's `Close` commit, made once the id is final, names it."""
        |

    2 files would be reformatted, 243 files already formatted


    def _step_register(c: sdlc.closing._Close) -> str | None:
        """Through a pull request, with the register on GitHub issues (558): once GitHub has merged,
        file and retire what the change holds, as a local close does before its commit, under the
        lock and R8's record, so a rerun after any stop writes nothing twice."""
        register = sdlc.register_of(c.main)
        try:
            plan = _pr_register(c, c.trunk)

### Call 73

Command:
    uv run --group dev ruff format tests/test_register_github.py tests/test_register_lands.py && uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -1; git diff scripts/land_change.py | head -30
Exit: 0
Stages: 0 0
Output:
    +    entry is recorded before the first write (739), and the report names it as the entry has it."""
         register = sdlc.register_of(c.main)
         try:
    -        plan, renamed = _pr_register(c, c.trunk)
    +        plan = _pr_register(c, c.trunk)
         except OSError as e:
             return f"the register can't be read: {e}. Close again once it can"
         if plan["refusals"]:
             return "; ".join(plan["refusals"])
    +    # The ids given recorded before the first write (739), so a rerun files under them.
    +    sdlc.register_github.give(c.main, c.branch, plan["fresh"])
         _, why = register.write(c.main, plan)
         c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
         c.report["register_issues"] = plan.get("issues") or []
    -    if renamed:
    -        c.report["renumbered"] = renamed
    +    renumbered = sdlc.closing._composed(plan["renumbered"], plan.get("renamed") or {})
    +    sdlc.closing._say_renumbered(c.report, renumbered, True)
         return f"the register on GitHub issues wasn't all written ({why}): close again" if why else None
    [This command modified 2 files you've previously read: tests/test_register_github.py, tests/test_register_lands.py. Call Read before editing.]

### Call 74

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; timeout 880 uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_register_github.py tests/test_register_lands.py tests/test_pull_request.py tests/test_direct_landing.py tests/test_modules.py 2>&1 | grep -E "^FAILED|^ERROR|passed|failed" | tail -15
Exit: 0
Stages: 0 0 0
Output:
    SDLC_CPUS=1
    967 passed, 1 skipped in 455.10s (0:07:35)

### Call 75

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_local_close_files_a_taken_id_under_the_next" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-220 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: (None, {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-ja...d holds 2026-12-02-1, which the register holds with other text: give the he
    E       assert 1 == 0
    1 failed, 114 deselected in 1.15s

### Call 76

Command:
    uv run --group dev pytest -q tests/test_register_lands.py -k "test_pr_register_plans_once_with_no_clash" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: [('_pr_register', {'retire': [], 'ids': ['2026-10-02-1'], 'chunks': {'2026-10-02-1': '## [2026-10-02-1] [idea] Page th...02-1'], 'chunks': {'2026-10-02-1': '## [2026-10-02-1] [
    E
    E         Carried forward.
    E         '}, 'problems': []})]

### Call 77

Command:
    uv run --group dev pytest -q tests/test_register_lands.py -k "test_a_local_close_on_the_file_register_renames_a_taken_id" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '001-reopen', 'main_checkout': '<tmp>/pytest-of-jafaeldo.../repo', 'archive': {'target': 'none', 'location': None,
    E       assert (0 == 0 and 'register_left' not in {'change': '001-reopen', 'main_checkout': '<tmp>/pytest-of-jafaeldo.../repo', 'archive': {'target':
    1 failed, 25 deselected in 0.61s

### Call 78

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_renamed_entry_is_filed_once_after_any_stop and pr" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed, 114 deselected in 35.94s

### Call 79

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_rerun_keeps_the_given_id_once_the_old_one_is_freed" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | cut -c1-200 | head -8
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: never got there
    E       KeyError: 'renumbered'
    FAILED tests/test_register_github.py::test_a_rerun_keeps_the_given_id_once_the_old_one_is_freed[local]
    FAILED tests/test_register_github.py::test_a_rerun_keeps_the_given_id_once_the_old_one_is_freed[pr]
    2 failed, 115 deselected in 13.62s

### Call 80

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_rerun_keeps_the_given_id_once_the_old_one_is_freed" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-<user>...he_given_i0/repo', 'archive': {'target': 'github', 'loc
    E       assert (0 == 0 and None == {'2026-12-02-1': '2026-12-02-2'})
    E        +  where None = <built-in method get of dict object at 0x107718f80>('renumbered')
    E        +    where <built-in method get of dict object at 0x107718f80> = {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-<user>...he_gi

### Call 81

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_rerun_keeps_the_given_id_once_the_old_one_is_freed" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 115 deselected in 8.71s

### Call 82

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_another_clone_finishes_a_renamed_entry_once" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-<user>...inishes_a_0/repo', 'archive': {'target': 'github', 'loc
    E       assert (0 == 0 and {'2026-12-02-...2026-12-02-3'} == {'2026-12-02-...2026-12-02-2'}
    E
    E         Differing items:

### Call 83

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_renamed_entry_is_filed_once_after_any_stop" 2>&1 | grep -E "^E  .*Error|^FAILED|passed|failed" | cut -c1-200 | head -8
Exit: 0
Stages: 1 0 0 0
Output:
    E           AssertionError: 4
    E           AssertionError: 1
    E           AssertionError: 1
    FAILED tests/test_register_github.py::test_a_renamed_entry_is_filed_once_after_any_stop[local]
    FAILED tests/test_register_github.py::test_a_renamed_entry_is_filed_once_after_any_stop[pr]
    FAILED tests/test_register_github.py::test_a_renamed_entry_is_filed_once_after_any_stop[direct]
    3 failed, 113 deselected in 20.39s

### Call 84

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_given_id_taken_since_is_refused" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-160 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-<user>...hive': {'target
    E       assert 0 == 1
    1 failed, 115 deselected in 1.72s

### Call 85

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_given_id_taken_since_is_refused" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-160 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E   KeyError: '2026-12-01-1'
    1 failed, 115 deselected in 0.82s

### Call 86

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_given_id_taken_since_is_refused" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: register: entries.md holds 2026-12-02-2, which the register holds with other text: give the held entry a new id from `next-entry`
    E       assert ('2026-12-02-1' in 'register: entries.md holds 2026-12-02-2, which the register holds with other text: give the held entry a new id from `next-entry`')
    1 failed, 115 deselected in 0.90s

### Call 87

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_only_the_writing_step_records_a_given_id" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert {'given:005-t...026-12-02-2'}} == {}
    E
    E         Left contains 1 more item:

### Call 88

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_an_id_a_close_gave_is_never_given_again" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert ['2026-12-02-1'] == ['2026-12-02-6']
    E
    E         At index 0 diff: '2026-12-02-1' != '2026-12-02-6'

### Call 89

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_close_reports_a_same_moment_rename" 2>&1 | grep -E "^E  .*Error|^FAILED|passed|failed" | cut -c1-200 | head -8
Exit: 0
Stages: 1 0 0 0
Output:
    E       KeyError: 'renumbered'
    E       KeyError: 'renumbered'
    E       KeyError: 'renumbered'
    E       AssertionError: {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-<user>...hive': {'target': 'github', 'location': 'https://github
    E       AssertionError: {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-<user>..._same_mome4/repo', 'archive': {'target': 'github', 'loc
    E       AssertionError: {'change': '005-thing', 'main_checkout': '<tmp>/pytest-of-<user>...ub.com/o/r/issues/5', 'closed_because': 'its Close comm
    FAILED tests/test_register_github.py::test_close_reports_a_same_moment_rename[False-local]
    FAILED tests/test_register_github.py::test_close_reports_a_same_moment_rename[False-pr]

### Call 90

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_close_reports_a_same_moment_rename" 2>&1 | grep -E "^E  .*Error|passed|failed" | cut -c1-120 | sort | uniq -c
Exit: 0
Stages: 1 0 0 0 0
Output:
       1 6 failed, 110 deselected in 13.80s
       3 E       AssertionError: {'change': '004-thing', 'main_checkout': '/private/var/folders/77/7hp7dyv131s3j_278136t8cr0000gn
       3 E       AssertionError: {'change': '005-thing', 'main_checkout': '/private/var/folders/77/7hp7dyv131s3j_278136t8cr0000gn

### Call 91

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_check_shows_a_new_id_as_one_that_can_change" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-160 | head -8
Exit: 0
Stages: 1 0 0 0
Output:
    E       KeyError: 'renumbered_note'
    E       KeyError: 'renumbered_note'
    E       KeyError: 'renumbered_note'
    FAILED tests/test_register_github.py::test_a_check_shows_a_new_id_as_one_that_can_change[local]
    FAILED tests/test_register_github.py::test_a_check_shows_a_new_id_as_one_that_can_change[pr]
    FAILED tests/test_register_github.py::test_a_check_shows_a_new_id_as_one_that_can_change[direct]
    3 failed, 113 deselected in 3.39s

### Call 92

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_check_shows_a_new_id_as_one_that_can_change" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-110 | sort | uniq -c | head
Exit: 0
Stages: 1 0 0 0 0 0
Output:
       1 3 failed, 113 deselected in 12.09s
       1 E        +    where <built-in method get of dict object at 0x10baeef00> = {'change': '005-thing', 'main_checko
       1 E        +    where <built-in method get of dict object at 0x10c6bca40> = {'change': '005-thing', 'main_checko
       1 E        +    where <built-in method get of dict object at 0x10c74d680> = {'change': '005-thing', 'main_checko
       3 E        +    where <module 'sdlc_closing' from '<path-to-clone>/.claude/worktrees/739
       3 E        +  and   'Each new id is given when the change lands, and can still change if someone files another e
       1 E        +  where None = <built-in method get of dict object at 0x10baeef00>('renumbered_note')
       1 E        +  where None = <built-in method get of dict object at 0x10c6bca40>('renumbered_note')
       1 E        +  where None = <built-in method get of dict object at 0x10c74d680>('renumbered_note')
       3 E       assert None == 'Each new id is given when the change lands, and can still change if someone files anot

### Call 93

Command:
    grep -n 'if files else ()' scripts/land_change.py
Exit: 0
Output:
    569:    for old, new in plan["renumbered"].items() if files else ():

### Call 94

Command:
    sed -n 556,560p scripts/land_change.py
Exit: 0
Output:
        else:
            sdlc.closing._step_measure(c)
        intent = sdlc.closing._kept(c, "intent.md")
        fixes = sdlc.closing.fix_trailers(main, branch, intent)
        if fixes:

### Call 95

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "test_a_close_commit_names_a_new_id_only_when_it_is_final" 2>&1 | grep -E "^E  .*Error|^FAILED|passed|failed" | cut -c1-140 | head -6
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: Close 005-thing
    E       AssertionError: Close 005-thing
    FAILED tests/test_register_github.py::test_a_close_commit_names_a_new_id_only_when_it_is_final[pr]
    FAILED tests/test_register_github.py::test_a_close_commit_names_a_new_id_only_when_it_is_final[direct]
    2 failed, 1 passed, 113 deselected in 4.94s

### Call 96

Command:
    uv run --group dev pytest -q tests/test_register_github.py tests/test_register_lands.py -k "test_a_close_commit_names_a_new_id_only_when_it_is_final" 2>&1 | grep -E "^E  .*Error|^FAILED|passed|failed" | cut -c1-140 | head -6
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: Close 005-thing
    E       AssertionError: assert 'Filed 2026-10-01-1 as 2026-10-01-5: the register had given 2026-10-01-1' in 'Close 001-reopen\n\nIts artifac
    FAILED tests/test_register_github.py::test_a_close_commit_names_a_new_id_only_when_it_is_final[local]
    FAILED tests/test_register_lands.py::test_a_close_commit_names_a_new_id_only_when_it_is_final
    2 failed, 2 passed, 138 deselected in 5.34s

### Call 97

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "test_a_direct_check_lists_the_steps_its_finish_runs" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-140 | head -6
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert ['merge', 've...elete branch'] == ['merge', 've...orktree', ...]
    E
    E         At index 2 diff: 'archive' != 'register'
    E         Right contains one more item: 'delete branch'
    E         Use -v to get more diff
    FAILED tests/test_direct_landing.py::test_a_direct_check_lists_the_steps_its_finish_runs[issues]

### Call 98

Command:
    git diff scripts/ | grep -nE "^\+.*(and False|if True|\{\}\.items|refused := \[\]|return renumbered$|filed = \{\}$|given = \{\}$)" ; echo "leftovers: $?"; git diff scripts/ | sed -n 1,400p | grep -c "^+" ; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -1
Exit: 0
Stages: 0 0
Output:
    leftovers: 1
    180
    All checks passed!
    245 files already formatted

### Call 99

Command:
    git diff scripts/closing.py | sed -n 1,200p
Exit: 0
Stages: 0 0
Output:
             if why and left is not None:
                 left["register_left"] = (
                     f"the register has uncommitted edits close left as they were ({why}); its `Close` "
    @@ -1064,7 +1170,7 @@ def _register_beside(main: Path, branch: str, register, plan: dict, kept: tuple
         meanwhile), and close's edits made on the working copy beside another session's: `(staged,
         put_back, why the working copy was left as it was)`."""
         staged = register.files(plan)
    -    beside = _branch_register_plan(main, branch, None, kept)
    +    beside = _branch_register_plan(main, branch, None, kept, plan.get("renumbered") or {})
         put_back, why = None, "; ".join(beside["refusals"])
         if not why:
             put_back, why = register.write(main, beside)
    @@ -1558,6 +1664,7 @@ def _close_refusals(c: _Close) -> bool:
             except OSError as e:
                 planned = {"file": [], "retire": [], "gone": [], "refusals": [f"can't be read: {e}"]}
             report["register"] = {k: planned[k] for k in ("file", "retire", "gone")}
    +        _say_renumbered(report, planned.get("renumbered") or {}, False)
             if sdlc.register_of(main) is sdlc.register_github:
                 # Close's question names these as GitHub writes, not part of its commit (558 R11).
                 report["register"]["on"] = "issues"

### Call 100

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 739 2>&1 | tail -25
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/739-a-held-entry-whose-id-is-taken-lands-once/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 101

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 739 2>&1 | grep -E "passed|failed|error|Error|green|red|check:|already" | head -15
Exit: 0
Stages: 0 0 0
Output:
    739-a-held-entry-whose-id-is-taken-lands-once: this code already passed an earlier check (2026-12-30T17:12:11Z), which the round's snapshot takes as its gate; nothing ran

### Call 102

Command:
    git grep -n "register-sends\|REGISTER_SENDS\|renumbered\|_check_direct\|_finish_direct\|ids_used" -- docs README.md AGENTS.md plugins/factory/README.md guide | head -20
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:580:| `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry
    docs/REFERENCE.md:1548:Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`

### Call 103

Command:
    sed -n 1540,1560p docs/REFERENCE.md
Exit: 0
Output:
    Ids are still `YYYY-MM-DD-N`, the next one counted over every comment GitHub holds, a retired or
    closed one's included; an id a teammate filed at the same moment is renamed to the next free
    one, and the report's `renamed` says so. Close files and retires a change's entries on GitHub in
    its `Close` step, which then holds no register path, and `/sdlc:intent <id>` (or the factory's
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

### Call 104

Command:
    sed -n '/^```sh$/,/^```$/p' .sdlc/work/739-*/checks.md | sed '1d;$d' > /tmp/chk739.sh && (set -e; . /tmp/chk739.sh) && echo CHECK PASS; uv run --group dev pytest -q tests/test_feature_map.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py 2>&1 | tail -1; git status --short; rm -f /tmp/chk739.sh /tmp/base739_*
Exit: 0
Output:
    CHECK PASS
    920 passed in 9.14s
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/land_change.py
     M scripts/register_github.py
     M skills/close/SKILL.md
     M skills/close/pull-request.md
     M tests/test_direct_landing.py
     M tests/test_pull_request.py
     M tests/test_register_github.py
     M tests/test_register_lands.py
    ?? .sdlc/work/

### Call 105

Command:
    git log --oneline -1 && git diff --stat | tail -1 && git status --short .sdlc/work/inbox.md
Exit: 0
Output:
    75dc1e74 Close 726-change-pr-and-direct-landing-in-their-own-module
     10 files changed, 624 insertions(+), 91 deletions(-)

