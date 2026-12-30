# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 008b06fa-21a9-44e6-85c1-52775e2cbbcd
Task: build

### Call 1

Command:
    ls .sdlc/work/771-*/ && cat .sdlc/work/771-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    1. **Give the register one lookup by id.** `register_github.py` gets a function that returns the entries for
       given ids whether they are open or already retired. `history_of()` already works this out from an issue's
       comments, and `retired_ever()` already lists issues of any state. The file backend keeps today's search of
       git history.
    2. **`fix_trailers()` asks the register.** On issues it uses that lookup. Both callers, close's own step and
       the pull request's, keep calling it as they do now. A rerun finds the entry though it is retired. On a
       failed read it writes `unknown`, and the report says why.
    3. **The retrospective reads a fixed bug in one place.** One helper takes a change's recorded fixes and fills
       each `unknown` from the entry on GitHub, never replacing a recorded value. `bugs_retro()`, the escape
       rates and the rework links all read through it. The read isn't limited to the window, since the rate also
       compares the window before.
    4. **What stays unknown is said.** The bugs' figures give the count of fixes with unknown details and why.
    5. **Tests.** Extend `tests/test_bugs.py` and the issues-register tests, which today check these lines only
       with the register in a file: a direct landing, a train's, a pull request's, a rerun after the entry was
       retired, GitHub unreadable at close and at the retrospective, and a past `unknown` filled in.
    ?? .sdlc/work/
    363ac61e Close 752-a-stopped-patch-round-says-what-it-wrote
    708f21b6 A stopped patch round says what it wrote, so a private file added later is refused
    b4a7b8c8 Close 747-a-review-leaves-the-change-and-its-records-whole

### Call 2

Command:
    grep -n "fix_trailers\|def _fix_\|Sdlc-Fixes" scripts/*.py scripts/trackers/*.py | head -60; wc -l scripts/closing.py scripts/register_github.py scripts/retro.py scripts/land_change.py
Exit: 0
Output:
    scripts/closing.py:830:def fix_trailers(main: Path, branch: str, intent: str | None = None) -> list[str]:
    scripts/closing.py:831:    """An `Sdlc-Fixes:` line for each bug the change's intent names on `fixes:`, with its
    scripts/closing.py:866:                f"Sdlc-Fixes: {f} severity={severity} reported={reported} "
    scripts/closing.py:1995:    fixes = fix_trailers(c.main, c.branch, intent)
    scripts/closing.py:2390:REMADE = ("Sdlc-Base", "Sdlc-Fixes", "Sdlc-Origin", LANDED_VIA)
    scripts/land_change.py:573:    fixes = sdlc.closing.fix_trailers(main, branch, intent)
    scripts/retro.py:6394:    date (open in the register, fixed on a `Close` commit's `Sdlc-Fixes:`, retired on a `Retire`
    scripts/retro.py:6806:    """A bug's paths, from the register (a list) or an `Sdlc-Fixes` line's `paths=` (text, or
    scripts/sdlc.py:9313:def _fix_diff(checkout: Path, paths: list[str], blobs: dict) -> str:
    scripts/sdlc.py:13106:    `fixes:` names, and the ids its `Close` commit's `Sdlc-Fixes:` trailers name, both read, so a
    scripts/sdlc.py:13150:            # named by id alone, on its intent's `fixes:` or its `Close` commit's `Sdlc-Fixes:`.
        2982 scripts/closing.py
        1707 scripts/register_github.py
        8950 scripts/retro.py
        2004 scripts/land_change.py
       15643 total

### Call 3

Command:
    sed -n 790,880p scripts/closing.py; sed -n 1970,2020p scripts/closing.py; sed -n 555,600p scripts/land_change.py
Exit: 0
Output:
        said = "Its artifacts are in the commit before it."
        # Only where the commit holds the register: on issues the finish gives the id (739 R11).
        for old, new in plan["renumbered"].items() if files else ():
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

### Call 4

Command:
    sed -n 1,120p scripts/register_github.py; grep -n "^def \|^class \|^    def " scripts/register_github.py
Exit: 0
Output:
    1366:def adopt(home: Path, ident: str, slug: str, tier: int, used: set[int]):
    1403:def seed_of(root: Path, number: int) -> tuple[str, dict] | None:
    1416:def filed_text(body: str) -> str | None:
    1424:def filed_from_itself(entry: dict, number: int) -> bool:
    1431:def filed_by_someone(root: Path, number: int) -> bool | None:
    1450:def _given_body(body: str, ident: str, entry: dict) -> str:
    1460:def return_body(root: Path, number: int, ident: str, entry: dict) -> str:
    1470:def give_back(home: Path, number: int) -> str | None:
    1492:def verdict_comment(verdict: str, ref: str, why: str) -> str:
    1497:def _comment_order(comment: dict) -> tuple:
    1504:def _newest(issue: dict, mark: str) -> str | None:
    1515:def _post_once(
    1544:def post_verdict(home: Path, number: int, verdict: str, ref: str, why: str):
    1561:def verdicts(home: Path) -> dict[int, dict]:
    1572:def _verdict_of(issue: dict) -> dict | None:
    1594:def _later(at: str, since: str | None) -> bool:
    1603:def history(home: Path, since: str | None) -> dict:
    1613:def history_of(comments: list[dict], since: str | None = None) -> dict:
    1672:def retired_ever(home: Path) -> list[dict]:
    1689:def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:

### Call 5

Command:
    sed -n 140,240p scripts/register_github.py; sed -n 260,440p scripts/register_github.py; sed -n 1590,1707p scripts/register_github.py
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
            mark = _mark("notes", ident)

            def shows(issue: dict) -> bool:
                said = _newest(issue, mark)
                return said is not None and said.strip() == text.strip()

            return _post_once(home, f"notes:{ident}:{_digest(text)}", number, f"{mark}\n{text}",
                              lambda: shows(seen["issues"][number]), shows)  # fmt: skip
        except OSError as e:
            return None, str(e)

### Call 6

Command:
    sed -n 1575,1595p scripts/register_github.py; grep -n "def register_of\|def register_backend\|register_file\b" scripts/sdlc.py | head; grep -n "^def \|^RETIRE" scripts/register_file.py; ls tests | grep -i "regist\|bug\|issue"
Exit: 0
Stages: 0 0
Output:
    61:def write(home: Path, plan: dict) -> tuple[Callable[[], None] | None, str | None]:
    80:def plan(home: Path, edits: dict, at: str | None = None, landing: bool = False) -> dict:
    87:def plan_text(
    146:def _refusals(out: dict, edits: dict, landing: bool) -> list[str]:
    178:def _changed(out: dict, ident: str, moved: bool, why: str) -> None:
    186:def _rel(root: Path) -> str:
    191:def _spans(lines: list[str]) -> dict[str, tuple[int, int]]:
    196:def _plain(text: str) -> str:
    201:def _append(lines: list[str], chunk: str, eol: str) -> list[str]:
    207:def _replace(lines: list[str], start: int, end: int, chunk: str) -> list[str]:
    214:def _remove(lines: list[str], start: int, end: int) -> list[str]:
    222:def _set(lines: list[str], start: int, end: int, key: str, value: str, eol: str) -> list[str]:
    issue_history.py
    register_forms.py
    test_bugs.py
    test_register_edits.py
    test_register_github.py
    test_register_lands.py
    test_register_move.py
    test_registry.py

### Call 7

Command:
    grep -n "Sdlc-Fixes\|fix_trailers" tests/*.py | head -40; grep -n "^def \|^class " tests/test_register_lands.py | head -60
Exit: 0
Stages: 0 0
Output:
    247:def test_close_and_inbox_commit_keep_both_entries(tmp_path, capsys, monkeypatch) -> None:
    284:def test_drop_refuses_while_the_change_holds_entries(tmp_path, capsys) -> None:
    302:def test_next_entry_counts_the_ids_a_change_holds(tmp_path) -> None:
    314:def test_a_held_split_seed_records_its_issue(tmp_path) -> None:
    326:def test_two_landings_and_an_idea_never_conflict_on_the_register(
    358:def _raw(root: Path, *args: str) -> bytes:
    365:def _shipped_with_a_held_entry(tmp_path: Path) -> tuple[Path, Path, str]:
    376:def _another_session_writes(monkeypatch, text) -> None:
    390:def test_close_commits_only_its_own_register_edits(tmp_path, capsys, monkeypatch) -> None:
    415:def test_close_leaves_a_register_it_cannot_merge_into_and_says_why(
    450:def test_a_failed_close_commit_keeps_another_sessions_register_edit(
    482:def test_close_removes_the_notes_of_what_it_retires(tmp_path, capsys, monkeypatch, case) -> None:
    526:def _reads(monkeypatch) -> list[str | None]:
    540:def test_register_plan_reads_the_register_once(tmp_path, monkeypatch, at) -> None:
    559:def test_another_backend_is_still_read_then_planned(tmp_path, monkeypatch) -> None:
    569:def test_pr_register_plans_once_with_no_clash(tmp_path, capsys, monkeypatch, clash) -> None:
    614:def _rel(folder: Path, name: str) -> str:
    623:class _Kept:
    674:def _keeping(root: Path) -> dict[str, str]:
    678:def test_a_second_backend_needs_no_edit_to_a_caller(tmp_path, capsys, monkeypatch) -> None:

### Call 8

Command:
    grep -n "^def \|^class \|^[A-Z_]* = " tests/test_register_github.py | head -150; wc -l tests/test_register_github.py
Exit: 0
Output:
    2143:_IDEA_AS = {
    2149:_NIT_AS = {
    2159:def test_an_edit_back_to_an_earlier_value_is_written(tmp_path, gh, capsys, what) -> None:
    2187:def test_a_stopped_return_to_an_earlier_value_reruns_once(
    2236:def test_a_set_back_to_an_old_value_is_no_rerun(tmp_path, gh, capsys) -> None:
    2254:def _clones(tmp_path: Path) -> tuple[Path, Path]:
    2259:def _write_state(tmp_path: Path, state: dict) -> None:
    2263:def _copies(state: dict, ident: str) -> list[tuple[int, dict]]:
    2271:def _shows_as(root: Path, gh, ident: str, text: str) -> None:
    2290:def test_an_edit_another_clone_made_between_is_written_over(tmp_path, gh, capsys, what) -> None:
    2305:def test_a_hand_edit_on_github_is_put_back(tmp_path, gh, capsys) -> None:
    2326:def test_two_clones_moving_a_nit_keep_it(tmp_path, gh, capsys) -> None:
    2348:def test_a_strangers_copy_never_stands_for_a_post(tmp_path, gh, capsys, state) -> None:
    2365:HOLDER_VIEW = "number,url,state,title,body,labels,comments"
    2368:def _issue_reads(state: dict) -> int:
    2373:def test_a_run_with_nothing_in_dispute_reads_no_issue(tmp_path, gh, capsys, monkeypatch) -> None:
    2406:def test_an_unreadable_issue_stops_the_write(tmp_path, gh, capsys, monkeypatch) -> None:
    2429:def test_a_send_record_from_before_still_reads(tmp_path, gh, capsys) -> None:
    2453:def _as_nit(text: str, drop: str) -> str:
        2650 tests/test_register_github.py

### Call 9

Command:
    sed -n 1,150p tests/test_register_github.py; sed -n 630,815p tests/test_register_github.py
Exit: 0
Output:
        assert issues[2]["comments"][0]["body"].startswith(
            f"<!-- sdlc:retired:2026-12-01-2 -->\n→ taken in #{number}\n"
        )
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


    # ---------------------------------------------------------------- 739

    TAKEN, GIVEN = "2026-12-02-1", "2026-12-02-2"
    FOLLOWS = """
    ## [2026-12-03-1] [nit] Say when a reopened draft moves

### Call 10

Command:
    sed -n 820,900p tests/test_modules.py; grep -n "HISTORY\b" tests/test_modules.py | head; sed -n 12155,12180p scripts/sdlc.py
Exit: 0
Output:
    def register_backend(root: Path) -> tuple[str, str | None]:
        """The base branch's `[register] backend`, and why it can't stand there, or None."""
        cfg = base_config(root)
        return cfg["register"]["backend"], backend_problem(cfg)


    def register_of(root: Path):
        """The backend that holds the register of the repo `root` is in, with the four calls
        `scripts/register_file.py`'s docstring gives: the one place one is chosen. The file, unless
        the base branch says `issues` with the GitHub tracker; one that says `issues` without it reads
        nothing and writes nothing (`_Unreadable`)."""
        backend, why = register_backend(root)
        if why:
            return _Unreadable(why)
        return register_github if backend == "issues" else register_file


    def leftover_register(root: Path) -> str | None:
        """With the register on issues, what the base branch's `.sdlc/work/inbox.md` still holds, as
        one line naming the way on, a move (589 R13); None when it holds no entry (558 R19), as after a

### Call 11

Command:
    grep -n '\["fixes"\]\|get("fixes")\|"fixes"' scripts/retro.py scripts/metrics.py | head -50
Exit: 0
Stages: 0 0
Output:
    scripts/retro.py:910:    if rec.get("fixes"):
    scripts/retro.py:911:        signals.append(("fix", "fixes"))
    scripts/retro.py:947:        refs = [*sdlc.ideas_of(rec), *(rec.get("fixes") or [])]
    scripts/retro.py:1039:             if any(sdlc.ref_matches(r, e) for r in [*sdlc.ideas_of(c), *(c.get("fixes") or [])])),
    scripts/retro.py:1056:         if any(sdlc.ref_matches(r, e) for r in [*sdlc.ideas_of(c), *(c.get("fixes") or [])])),
    scripts/retro.py:5668:        for bug_id, fixed in ((rec.get("metrics") or {}).get("fixes") or {}).items():
    scripts/retro.py:5792:        "fixes": {"count": fixes if n else None, "n": n},
    scripts/retro.py:6407:        for bug_id, f in ((rec.get("metrics") or {}).get("fixes") or {}).items():
    scripts/retro.py:6531:        for f in ((rec.get("metrics") or {}).get("fixes") or {}).values()
    scripts/retro.py:7109:            "fixes": len(m.get("fixes") or {}),
    scripts/retro.py:7171:            "fixes": sum((c["metrics"] or {}).get("fixes") or 0 for c in closed),
    scripts/metrics.py:2550:        elif key in ("fixes", "retired", "triaged") and name:

### Call 12

Command:
    sed -n 5640,5800p scripts/retro.py
Exit: 0
Output:
                if cause != "stop":
                    causes[cause] += 1
                else:
                    train = row.get("train")
                    trains.add(train if isinstance(train, str) else ("change", rec["name"]))
        return {
            "ejections": {
                "count": sum(causes.values()) if n else None, "by_cause": dict(sorted(causes.items())),
                "n": n,
            },
            "stops": {"count": len(trains) if n else None, "n": n},
            "fixes": {"count": fixes if n else None, "n": n},
        }  # fmt: skip


    def _workarounds(
        home: Path,
        cfg: dict,
        since: dict | None,
        changes: list[dict],

### Call 13

Command:
    sed -n 6385,6600p scripts/retro.py
Exit: 0
Output:
        # And by whether the introducing change ran a stage by hand, over that class's changes.
        now["by_hand"] = {
            h: window_rate(start, None, sum(_hand(c) == h for c in changes), hand=h) for h in HANDS
        }
        # And by who approved the introducing change's landing, over that class's changes (493).
        now["by_approval"] = {
            a: window_rate(start, None, sum(_approval(c) == a for c in changes), approval=a)
            for a in APPROVALS
        }
        # And by the review panel the introducing change ran under, over that class's changes (569
        # R15): the measure of a builder laying out its own light review.
        now["by_panel"] = {
            p: window_rate(start, None, sum(panel_of(c["name"]) == p for c in changes), panel=p)
            for p in PANELS
        }
        bounds = sdlc.retrospectives(home, trunk)
        before = None
        before_names: set[str] | None = None
        if len(bounds) >= 2:
            newer, older = bounds[0], bounds[1]

### Call 14

Command:
    sed -n 5630,5640p scripts/retro.py; grep -n "_rework_links\|def _register_history\|def _backend_at\|closed_changes(" scripts/retro.py | head -40
Exit: 0
Stages: 0 0
Output:
    def _declared_links(
        changes: list[dict], closed: dict[str, str], gone: dict[str, str]
    ) -> tuple[list[dict], list[str]]:
    547:def _backend_at(home: Path, ref: str | None) -> tuple[str, str | None]:
    625:def _register_history(home: Path, cfg: dict, since: dict | None) -> dict:
    2863:    return sdlc.closed_changes(home, older, sdlc.window_start(since))
    4773:    changes = sdlc.closed_changes(home, start, trunk)
    4806:    splits = rework_splits(changes, rework, sdlc.closed_changes(home, None, trunk), today)
    5392:    as `metrics`: `closed_changes()`'s walk without the intents, and every body in one git call."""
    5393:    recs = sdlc.closed_changes(home, older, newer, read=False)
    5549:                for c in sdlc.closed_changes(home, prev["tag"], tag)
    5594:        c["name"]: c["close_date"] for c in sdlc.closed_changes(home, None, trunk, read=False)
    6288:    recent = sdlc.closed_changes(home, None, trunk, read=False)[-ARCH_LOOKBACK:]
    6447:    history = {c["name"]: c for c in sdlc.closed_changes(home, None, trunk, read=True)}
    6602:        closed = sdlc.closed_changes(home, *span, read=False)
    7044:            "closed": sdlc.closed_changes(checkout, None, ref),
    8165:    listed = sdlc.closed_changes(home, None, trunk, read=False)
    8167:    return sdlc.closed_changes(home, before, trunk)

### Call 15

Command:
    sed -n 540,700p scripts/retro.py; grep -n "_declared_links(" scripts/retro.py; sed -n 4765,4815p scripts/retro.py; sed -n 6596,6640p scripts/retro.py
Exit: 0
Output:
        now["older"] = sum(introducer(by) not in (None, *now_names) for by in in_now)
        now["unplaced"] = sum(introducer(by) is None for by in in_now)
        by_close = {
            "window": close_rate(now_names),
            "previous": close_rate(before_names) if before_names is not None else None,
        }
        by_version = _version_rates(history, attributed, introducer, today)

        # The window's Important findings, for a class that recurs across changes, each with who
        # raised it, and the findings by who raised them (`_review_sources()`).
        important, important_unknown = [], 0
        for rec in changes:
            seen = review(rec["name"])
            if seen["state"] != "file":
                important_unknown += 1
                continue
            if seen["problems"]:  # what parsed is listed, but the count isn't known
                important_unknown += 1
            important += [
                {"change": rec["name"], **{k: f[k] for k in ("id", "pass", "title", "class",

### Call 16

Command:
    sed -n 2855,2890p scripts/retro.py; sed -n 5580,5605p scripts/retro.py; grep -n "^def _once" -A25 scripts/retro.py
Exit: 0
Output:
    535-    return _HISTORY[key]
    536-
    537-
    538-def _when_of(at: str | None) -> datetime | None:
    539-    """An ISO time as an aware instant (a naive one read as UTC), None when it won't parse."""
    540-    try:
    541-        when = datetime.fromisoformat(str(at))
    542-    except (TypeError, ValueError):
    543-        return None
    544-    return when if when.tzinfo else when.replace(tzinfo=UTC)
    545-
    546-
    547-def _backend_at(home: Path, ref: str | None) -> tuple[str, str | None]:
    548-    """Where the register was at commit `ref`, as `sdlc._config_at()` reads the config there:
    549-    `issues` or `file`, and why an `issues` there can't stand (`backend_problem()`), or None. A
    550-    ref with no config, or one that won't parse, is the defaults', as `base_config()` reads one."""
    551-    cfg = sdlc._config_at(home, ref) if ref else None
    552-    cfg = cfg or {section: dict(keys) for section, keys in sdlc.CONFIG_KEYS.items()}
    553-    if cfg["register"]["backend"] != "issues":
    554-        return "file", None

### Call 17

Command:
    grep -n "^def closed_changes" -A40 scripts/sdlc.py | head -70
Exit: 0
Stages: 0 0
Output:
    10606-        if DIR_RE.match(name) and parent:
    10607-            closes.append((name, close_sha, parent, close_date, close_at, measured_at, full,
    10608-                           parents))  # fmt: skip
    10609-    texts: dict[str, str | None] = {}
    10610-    if read:
    10611-        texts = _blobs(home, [f"{c[1]}^:{work_rel(home)}/{c[0]}/intent.md" for c in closes])
    10612-        # A first parent `since` cut is the only one the walk didn't hold.
    10613-        cut = [p[0] for *_, p in closes if len(p) == 1 and p[0] not in bodies]
    10614-        bodies.update(_bodies(home, cut))
    10615-    found = []
    10616-    for name, close_sha, parent, close_date, close_at, measured_at, full, parents in closes:
    10617-        text = texts.get(f"{close_sha}^:{work_rel(home)}/{name}/intent.md")
    10618-        rec = _change_record(name, text, parent, closed=True, read=read)
    10619-        # What close measured, on its own commit, and what ship's review found and who
    10620-        # landed it (a factory landing's `Sdlc-Landed`), on the change's: all trailers.
    10621-        rec["metrics"] = rec["findings"] = rec["landed"] = None
    10622-        if read:
    10623-            rec["metrics"] = metrics.parse_trailers(bodies.get(full))
    10624-            # A `%p` naming two parents is no revision `show` reads: no body, as before.
    10625-            own = metrics.parse_trailers(bodies.get(parents[0]) if len(parents) == 1 else None)

### Call 18

Command:
    sed -n 6640,6810p scripts/retro.py
Exit: 0
Output:
        for rec in changes:
            found = review(rec["name"])["findings"]
            if not any(f.get("by") in sdlc.AGENT_ROLES for f in found):
                continue
            reviewed += 1
            caught += any(
                f["rank"] == "important"
                and LANDING_CLASS_RE.search(f.get("class") or "")
                and f["disposition"] in ("fixed", "recorded")
                for f in found
            )
        return {"caught": caught, "reviewed": reviewed}


    def _bug_paths(raw: object) -> list[str] | None:
        """A bug's paths, from the register (a list) or an `Sdlc-Fixes` line's `paths=` (text, or
        `unknown`); None when nobody recorded them, as on a line written before the key."""
        if isinstance(raw, list):
            return raw or None
        if not isinstance(raw, str) or raw in ("", "unknown"):

### Call 19

Command:
    grep -n "unattributed\|days_to_fix" scripts/*.py skills/*/*.md docs/*.md | grep -v "^scripts/retro.py:66" | head -30
Exit: 0
Stages: 0 0 0
Output:
    scripts/retro.py:4233:    last = ("other", "unattributed")
    scripts/retro.py:4430:              for k in ("reported", "fixed", "days_to_fix", "rate", "previous", "trend")]],
    scripts/retro.py:6469:    unattributed = 0
    scripts/retro.py:6499:            unattributed += 1
    scripts/run_records.py:46:records can't say is `unattributed`, never dropped or folded into a cause, and every share is in
    scripts/run_records.py:402:REWORK_CAUSES = (*REVIEWERS, "answer", "direction", "other", "unattributed")
    scripts/run_records.py:3319:# Why a rework share is `unattributed`, as `rework_causes()` gives it, in the order a change's
    scripts/run_records.py:3344:    `unattributed` (None when none is).
    scripts/run_records.py:3352:    sender, and any other task are `unattributed`. Shares are exact: whole micro-dollars and
    scripts/run_records.py:3367:            return {"unattributed": Fraction(1)}, NO_ARBITER
    scripts/run_records.py:3384:            weights, why = {"unattributed": Fraction(1)}, NO_ROUNDS
    scripts/run_records.py:3397:            weights, why = {"unattributed": Fraction(1)}, NO_SENDER
    skills/retro/SKILL.md:133:  verdict), `days_to_fix` (median and max), `open` (oldest first), and `escapes`: each change a
    skills/retro/SKILL.md:140:  review; each escape's `named` counts its findings that name it. Then `unattributed`, the bugs
    skills/retro/SKILL.md:358:   the change and the findings it rests on. Say how many are `unattributed`, since an escape no
    skills/retro/SKILL.md:368:   A bug open long, or `days_to_fix` growing, is a finding whose disposition is the intent that
    docs/REFERENCE.md:2814:how many no one tied to a change (`unattributed`); `rate`, the escapes per closed change in this
    docs/REFERENCE.md:3221:the round before back. What the records can't say is `unattributed`, never dropped. Shares are
    docs/REFERENCE.md:3227:`unattributed`, else
    docs/RETRO-SCORECARD.md:197:- **Where:** `bugs.days_to_fix`.

### Call 20

Command:
    sed -n 125,150p skills/retro/SKILL.md; sed -n 2800,2830p docs/REFERENCE.md; grep -n "Sdlc-Fixes" docs/REFERENCE.md
Exit: 0
Output:
    how many no one tied to a change (`unattributed`); `rate`, the escapes per closed change in this
    window (with `window.by_way`, the same rate for each way: the bugs whose introducing change was
    built that way, over that way's changes closed in the window, null with none, and
    `window.by_approval`, the same for who approved the introducing change's landing, from its
    `Sdlc-Landed: by=`: `person`, `auto`, `autopilot`, `shipped` when its commit has no
    `Sdlc-Landed`, or `unrecorded` when history holds no `Close` for it, never folded together, and
    `window.by_panel`, the same for the review panel the introducing change ran under, from its
    commit's factory records: `chosen` for a light run whose builder skipped a reviewer and the skip
    stood, `light` for one without, `full`, `by hand` with no factory run, or `unrecorded` for a run
    with no depth recorded or a change history doesn't hold) and
    the one
    between the two retrospectives before it, by the bugs' reported dates, with a `trend` of `up`,
    `down`, `flat`, or `unknown` when either window has fewer than five closed changes, and
    `window.older` and `window.unplaced`, how many of this window's came from changes closed before
    it or from no closed change; `rate.by_close`, the same bugs counted by the window their
    introducing change closed in, whenever reported, for this window and the one before; and
    `rate.by_version`, by the plugin version each change closed with, the bugs reported within
    1441:`Sdlc-Fixes:` trailer for it.
    3529:on its intent's `fixes:` or its `Close` commit's `Sdlc-Fixes:`), `open`, `dropped` when it left
    3843:The bugs a change fixes are recorded too, one `Sdlc-Fixes: <id> severity=<w> reported=<date>

### Call 21

Command:
    sed -n 1435,1443p docs/REFERENCE.md; sed -n 3838,3860p docs/REFERENCE.md
Exit: 0
Output:
    since the session's turns before it moved onto the branch are the base branch's.

    The bugs a change fixes are recorded too, one `Sdlc-Fixes: <id> severity=<w> reported=<date>
    introduced_by=<NNN-slug|unknown> paths=<p1>,<p2>|unknown` line each, from its intent's `fixes:`
    and the entry as the branch last held it (a line from before `paths=` reads as paths unknown); a bug
    retired without a fix gets `Sdlc-Retired: <id> severity=<w>
    reported=<date> reason=<word>` on its `Retire` commit. A groom of the register gets
    `Sdlc-Groomed: open=<entries before> updated=<n> retired=<n>` on its `Groom register` commit
    (*Grooming the register*). A dropped change fixes nothing. An issue
    triage closed gets `Sdlc-Triaged: #<N> verdict=<word> ref=<what it rests on>` on its `Triage` or
    `File` commit, its reason as a `Why #<N>:` line in the body.

    Where a change's finding came from is recorded as `Sdlc-Origin: host` or `Sdlc-Origin: self`, from
    its intent's `origin:` line, on `Close` commits only. A change whose intent has no line, or a word
    other than those two, gets none, and a `Close` commit without it is unknown, never `self`; a
    dropped change has none.

    Close also records the change's lead time and where it went, on one line: `Sdlc-Lead: lead=<m>
    queued=<m> agents=<m> idle=<m> ready_wait=<m> landing=<m> source=<runs|transcripts|git>`, in
    minutes. Lead time runs from when `new` opened the change, the `opened:` line it writes into

### Call 22

Command:
    grep -n "FAKE_GH" tests/conftest.py | head -30; grep -n "def holders" -A40 scripts/trackers/github.py | head -60
Exit: 0
Stages: 0 0
Output:
    1104-
    1105-    def issue(self, number: int) -> tuple[dict | None, str | None]:
    1106-        """Issue `number` as GitHub has it now, in any state, as `_holder()` gives one: (issue,
    1107-        None), or (None, why). Read-only. The register reads it three ways: an issue someone filed,
    1108-        before it holds an entry there (`filed()`, 585); whether a write recorded as made landed,
    1109-        where the listing doesn't show it (`_shown()`, 737); and whether a post recorded as sent
    1110-        landed (`_post_once()`, 737)."""
    1111-        seen = self._view(str(int(number)), self.HOLDER_FIELDS)
    1112-        if seen is None:
    1113-            return None, f"gh issue view failed on #{int(number)}"
    1114-        return self._holder(seen), None
    1115-
    1116-    def verdict_comments(self, limit: int = 500) -> tuple[list[dict] | None, str | None]:
    1117-        """Where triage's verdicts are, as `_holder()` gives each issue: every open one, and every
    1118-        one labelled `triaged`, closed or not; (issues, None), or (None, why)."""
    1119-        found, why = self.holders((TRIAGED,), every=True, limit=limit)
    1120-        if found is None:
    1121-            return None, why
    1122-        items, why = self._issues(fields=self.HOLDER_FIELDS, limit=limit)
    1123-        if items is None:

### Call 23

Command:
    grep -rn "fixes" skills/close/ plugins/factory/skills/land/ 2>/dev/null | head; grep -n "def parse_entries" -A30 scripts/sdlc.py | grep -n "date" 
Exit: 0
Output:
    skills/close/SKILL.md:217:failed), which never stops a close. With `fixes`, name each bug the `Close` commit records as
    plugins/factory/skills/land/steps.md:58:  named by file and line; `factory.py defuse NNN` fixes a folder's.

### Call 24

Command:
    sed -n 210,224p skills/close/SKILL.md
Exit: 0
Output:
    Otherwise, with `archive.closes`, say the issue stays open, labelled `landed`, until `main`
    reaches GitHub, by `/sdlc:publish` or a push of the human's own, and GitHub closes it then. With
    `unpushed` in the report (push off), say what waits for a push, as status does: its closed
    changes and the issues a push closes, and `/sdlc:publish`. With
    `archive.closed_because`, say close closed the issue now, and why. Say what `measure`
    recorded on the `Close` commit, from its `coverage`: which stages this machine's transcripts saw,
    or `none:` and why (transcripts off in `metrics.transcripts`, none for this change, or the reader
    failed), which never stops a close. With `fixes`, name each bug the `Close` commit records as
    fixed, from its `Sdlc-Fixes:` line. With `renumbered`, name each register entry the run filed
    under another id, the old and the new: the new one is the id it has.
    When the report has `ran`, say which code ran the close:
    `main's code` (the session's own copy of the plugin wasn't the main checkout's) or `merged code`
    (the change brought the plugin's scripts, so its own code ran the steps after the merge). With
    `deploy` in `done` (`deploy.state` `done`), say the deploy ran and exited 0. With `deploy.state`
    `stopped`, say the change has landed all the same and close never runs its deploy again; say how

### Call 25

Command:
    grep -n "^def _repo\|^def _shipped\|^def _merge\b\|^def _yes\|^def _close\b" -A14 tests/test_pull_request.py | head -100
Exit: 0
Stages: 0 0
Output:
    739-def _record(root: Path) -> dict:
    740-    path = root / ".git" / "sdlc-proposals.json"
    741-    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    742-
    --
    1306:def _merge(tmp_path: Path, bare: Path, fake, branch: str, how: str = "rebase") -> str:
    1307-    """Merge `branch`'s pull request into the remote's main as GitHub does, each commit made again
    1308-    under its own committer and clock; the commit GitHub names as the merge."""
    1309-    clone = tmp_path / "github"
    1310-    if not clone.exists():
    1311-        _git(tmp_path, "clone", "-q", str(bare), str(clone))
    1312-    _git(clone, "fetch", "-q", "origin")
    1313-    _git(clone, "checkout", "-q", "-B", "main", "origin/main")
    1314-    env = {**os.environ, "GIT_COMMITTER_NAME": "GitHub", "GIT_COMMITTER_EMAIL": "g@example.com",
    1315-           "GIT_COMMITTER_DATE": "2027-01-05T09:00:00+00:00"}  # fmt: skip
    1316-
    1317-    def run(*args: str) -> None:
    1318-        subprocess.run(["git", "-C", str(clone), *args], check=True, env=env, capture_output=True)
    1319-
    1320-    head = _git(clone, "rev-parse", f"origin/{branch}")

### Call 26

Command:
    sed -n 845,870p tests/test_register_github.py; sed -n 1880,2004p tests/test_register_github.py
Exit: 0
Output:
        """590 R5: `→ retired: retired` and `→ taken in #N` are a shipped entry's marks, never a
        retirement a person made."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _history_issues())
        seen = sdlc.register_github.history(root, "2026-12-04T00:00:00Z")
        ids = {r["id"] for r in seen["retired"]}
        assert "2026-12-06-3" not in ids and "2026-12-06-4" not in ids
        assert {"2026-12-06-3", "2026-12-06-4"} <= set(seen["texts"])


    def test_history_raises_when_github_can_t_be_read(tmp_path, gh, monkeypatch) -> None:
        """590 R4, R18: an unreadable GitHub raises, naming why, never an empty history."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _history_issues())
        monkeypatch.setenv("FAKE_GH_FAIL", "comments")
        with pytest.raises(OSError, match="boom"):
            sdlc.register_github.history(root, None)


    def test_a_proposed_retrospective_names_its_seeds_beside_its_count(tmp_path) -> None:

### Call 27

Command:
    grep -n "FAKE_GH_FAIL\b\|FAKE_GH_FAIL\"" -A6 tests/fake_gh.py | head -30
Exit: 0
Stages: 0 0
Output:
    192-    st["calls"].append(args)
    193-
    194-    def say(value="") -> None:
    195-        stdout.write(f"{value}\n")
    --
    309:    # FAKE_GH_FAIL=all fails every call, as a signed-out gh or a dead network would (590).
    310-    if fail == "all":
    311-        warn("boom: gh can't reach GitHub")
    312-        done(1)
    313-    # An edit carrying this flag fails, as GitHub refuses one field and not the rest.
    314-    flag = env.get("FAKE_GH_FAIL_FLAG", "")
    315-    if flag and args[:2] == ["issue", "edit"] and flag in args:
    --
    384:        # FAKE_GH_FAIL=comment-edit refuses it, nothing changed (737).
    385-        if fail == "comment-edit":
    386-            warn("boom: the comment wasn't edited")
    387-            done(1)
    388-        wanted = next(a for a in args if "/issues/comments/" in a).rsplit("/", 1)[1]
    389-        for i in st["issues"]:
    390-            for c in i.get("comments") or []:

### Call 28

Command:
    python3 - <<'EOF'
    p='tests/test_register_github.py'
    s=open(p).read()
    s=s.replace('''def _holders() -> list[dict]:
        """The register of ENTRIES as issues: the idea and the bug each on its own, the nits on one
        theme's issue."""''','''def _holders(bug: str = BUG) -> list[dict]:
        """The register of ENTRIES as issues: the idea and the bug (`bug`) each on its own, the nits
        on one theme's issue."""''',1)
    s=s.replace('''               "<!-- sdlc:seed:2026-12-01-2 -->\\nsummary\\n", [entry(2, 2, BUG)]),''','''               "<!-- sdlc:seed:2026-12-01-2 -->\\nsummary\\n", [entry(2, 2, bug)]),''',1)
    s=s.replace('''    said: list | None = None,
        held: str = HELD,
    ) -> tuple[dict, list]:''','''    said: list | None = None,
        held: str = HELD,
        bug: str = BUG,
    ) -> tuple[dict, list]:''',1)
    s=s.replace('''    (739); `said` gets the last run's report and how many writes the close made."""
        import test_pull_request as tpr

        holders = [*_holders(), *([_theirs()] if taken else [])]''','''    (739); `said` gets the last run's report and how many writes the close made. `bug` is the
        fixed bug's entry as its issue holds it."""
        import test_pull_request as tpr

        holders = [*_holders(bug), *([_theirs()] if taken else [])]''',1)
    open(p,'w').write(s)
    EOF
    grep -n "bug: str = BUG\|_holders(bug)\|entry(2, 2, bug)" tests/test_register_github.py
Exit: 0
Output:
    113:def _holders(bug: str = BUG) -> list[dict]:
    123:               "<!-- sdlc:seed:2026-12-01-2 -->\nsummary\n", [entry(2, 2, bug)]),
    756:    bug: str = BUG,
    765:    holders = [*_holders(bug), *([_theirs()] if taken else [])]

### Call 29

Command:
    python3 - <<'EOF'
    p='tests/test_register_github.py'
    s=open(p).read()
    anchor='''# ---------------------------------------------------------------- 739

    TAKEN, GIVEN'''
    new='''# ---------------------------------------------------------------- 771

    TRACED = BUG.replace(
        "After: 2026-12-01-1\\n",
        "After: 2026-12-01-1\\nIntroduced by: 001-start\\nPaths: `src/drafts.py`, `src/save.py`\\n",
    )
    TRACED_FIX = (
        "Sdlc-Fixes: 2026-12-01-2 severity=high reported=2026-12-01 introduced_by=001-start "
        "paths=src/drafts.py,src/save.py"
    )
    UNKNOWN_FIX = (
        "Sdlc-Fixes: 2026-12-01-2 severity=unknown reported=unknown introduced_by=unknown "
        "paths=unknown"
    )


    def _fixes_on(root: Path) -> list[str]:
        """Every `Sdlc-Fixes:` line on the base branch's history."""
        log = _git(root, "log", "--format=%B", "main")
        return [line for line in log.splitlines() if line.startswith("Sdlc-Fixes:")]


    @pytest.mark.parametrize("land", ["local", "pr", "direct"])
    def test_a_close_on_issues_records_the_bug_as_its_entry_held_it(
        tmp_path, gh, capsys, monkeypatch, land
    ) -> None:
        """771: on issues, each way of landing records the fixed bug's severity, report date, origin
        and paths as its entry on GitHub held them, and says nothing went unread."""
        said: list = []
        _a_close(tmp_path, capsys, monkeypatch, land, None, said=said, bug=TRACED)
        assert _fixes_on(tmp_path / "repo") == [TRACED_FIX]
        assert "fixes_unknown" not in said[0], said[0]


    def test_a_close_rerun_after_the_bug_is_retired_still_records_it(
        tmp_path, gh, capsys, monkeypatch
    ) -> None:
        """771: a close stopped after any write, the bug's retirement included, and run again finds
        the bug's entry on its closed issue, and records it."""
        want, (number,) = _a_close(tmp_path / "clean", capsys, monkeypatch, "local", None, bug=TRACED)
        for stop in range(1, len(_register_writes(want, number)) + 1):
            _a_close(tmp_path / f"stop{stop}", capsys, monkeypatch, "local", stop, bug=TRACED)
            assert _fixes_on(tmp_path / f"stop{stop}" / "repo") == [TRACED_FIX], stop


    def test_a_close_that_can_t_read_the_bug_records_unknown_and_says_why(
        tmp_path, gh, capsys, monkeypatch
    ) -> None:
        """771: with GitHub unreadable at the fix's step, the close goes on, records `unknown` as
        before, and its report names the bug and why."""

        def unread(home, ids):
            raise OSError("GitHub couldn't be read: boom")

        monkeypatch.setattr(sdlc.register_github, "entries_of", unread)
        said: list = []
        _a_close(tmp_path, capsys, monkeypatch, "local", None, said=said, bug=TRACED)
        assert _fixes_on(tmp_path / "repo") == [UNKNOWN_FIX]
        assert said[0]["fixes_unknown"] == {
            "ids": ["2026-12-01-2"], "why": "GitHub couldn't be read: boom",
        }, said[0]  # fmt: skip


    def _lists_every(state: Path) -> int:
        """How many listings of issues of any state the fake GitHub took."""
        calls = json.loads(state.read_text())["calls"]
        return sum(c[:2] == ["issue", "list"] and "all" in c for c in calls)


    def test_a_fixed_bug_is_read_by_id_open_or_retired(tmp_path, gh) -> None:
        """771: `entries_of()` gives each id's entry from a member's newest mark, retired or open,
        leaves out an id GitHub holds none for (a stranger's mark is none), asks GitHub nothing when
        the reading just made holds them all, and raises when GitHub can't be read."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders(TRACED))
        state = tmp_path / "gh.json"
        sdlc.register_github.fresh(root)
        found = sdlc.register_github.entries_of(root, ["2026-12-01-2"])
        assert found["2026-12-01-2"]["fields"]["Introduced by"] == "001-start"
        assert _lists_every(state) == 0, "the reading just made held it"
        _seeded(tmp_path, _history_issues())
        found = sdlc.register_github.entries_of(root, ["2026-12-06-4", "2026-12-01-2", "2026-12-09-9"])
        assert _lists_every(state) > 0
        assert sorted(found) == ["2026-12-06-4"], "taken in a change; the others no member marked"
        assert (found["2026-12-06-4"]["date"], found["2026-12-06-4"]["fields"]["Severity"]) == (
            "2026-12-06", "high",
        )  # fmt: skip


    def test_entries_of_raises_when_github_can_t_be_read(tmp_path, gh, monkeypatch) -> None:
        """771: an unreadable GitHub raises, naming why, never an empty answer."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _history_issues())
        monkeypatch.setenv("FAKE_GH_FAIL", "all")
        with pytest.raises(OSError, match="boom"):
            sdlc.register_github.entries_of(root, ["2026-12-06-4"])


    '''
    assert anchor in s
    s=s.replace(anchor,new+anchor,1)
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -x tests/test_register_github.py -k "771 or entries_of or by_id or held_it or rerun_after or can_t_read_the_bug" -n 4 2>&1 | tail -15
Exit: 0
Stages: 2 0
Output:
    E           AssertionError: 1
    E           assert ['Sdlc-Fixes:...aths=unknown'] == ['Sdlc-Fixes:...,src/save.py']
    E
    E             At index 0 diff: 'Sdlc-Fixes: 2026-12-01-2 severity=unknown reported=unknown introduced_by=unknown paths=unknown' != 'Sdlc-Fixes: 2026-12-01-2 severity=high reported=2026-12-01 introduced_by=001-start paths=src/drafts.py,src/s
    E             Use -v to get more diff

    <path-to-clone>/.claude/worktrees/771-a-fixed-bug-keeps-its-details-on-issues/tests/test_register_github.py:855: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_a_close_on_issues_records_the_bug_as_its_entry_held_it[local]
    FAILED tests/test_register_github.py::test_a_close_on_issues_records_the_bug_as_its_entry_held_it[direct]
    FAILED tests/test_register_github.py::test_a_close_on_issues_records_the_bug_as_its_entry_held_it[pr]
    FAILED tests/test_register_github.py::test_a_close_rerun_after_the_bug_is_retired_still_records_it
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 4 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!! xdist.dsession.Interrupted: stopping after 1 failures !!!!!!!!!!!!!
    4 failed in 13.89s

### Call 30

Command:
    python3 - <<'EOF'
    for p,old,new in [('scripts/closing.py','    fixes = fix_trailers(c.main, c.branch, intent)\n','    fixes = fix_trailers(c.main, c.branch, intent, c.report)\n'),
     ('scripts/land_change.py','    fixes = sdlc.closing.fix_trailers(main, branch, intent)\n','    fixes = sdlc.closing.fix_trailers(main, branch, intent, c.report)\n')]:
        s=open(p).read(); assert s.count(old)==1; open(p,'w').write(s.replace(old,new))
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_register_github.py -k "held_it or rerun_after or can_t_read_the_bug or by_id_open or entries_of_raises" -n 4 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
                raise OSError("GitHub couldn't be read: boom")

            monkeypatch.setattr(sdlc.register_github, "entries_of", unread)
            said: list = []
            _a_close(tmp_path, capsys, monkeypatch, "local", None, said=said, bug=TRACED)
    >       assert _fixes_on(tmp_path / "repo") == [UNKNOWN_FIX]
    E       AssertionError: assert ['Sdlc-Fixes:...,src/save.py'] == ['Sdlc-Fixes:...aths=unknown']
    E
    E         At index 0 diff: 'Sdlc-Fixes: 2026-12-01-2 severity=high reported=2026-12-01 introduced_by=001-start paths=src/drafts.py,src/save.py' != 'Sdlc-Fixes: 2026-12-01-2 severity=unknown reported=unknown introduced_by=unknown paths=unkno
    E         Use -v to get more diff

    <path-to-clone>/.claude/worktrees/771-a-fixed-bug-keeps-its-details-on-issues/tests/test_register_github.py:870: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_a_close_that_can_t_read_the_bug_records_unknown_and_says_why
    1 failed, 6 passed in 18.37s

### Call 31

Command:
    python3 - <<'EOF'
    p='tests/test_register_github.py'
    s=open(p).read()
    old='''    monkeypatch.setattr(sdlc.register_github, "entries_of", unread)
        said: list = []'''
    new='''    import test_pull_request as tpr

        monkeypatch.setattr(tpr.sdlc.register_github, "entries_of", unread)
        said: list = []'''
    s=s.replace(old,new,1); open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_register_github.py -k "held_it or rerun_after or can_t_read_the_bug or by_id_open or entries_of_raises" -n 4 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 16.20s

### Call 32

Command:
    python3 - <<'EOF'
    p='tests/test_register_github.py'
    s=open(p).read()
    anchor='''def _lists_every(state: Path) -> int:'''
    new='''def test_a_bug_github_holds_no_entry_for_is_unknown_and_said(tmp_path, gh) -> None:
        """771: a fixed bug whose entry isn't on GitHub is recorded `unknown`, and the report says
        GitHub holds none; the bug it holds is recorded as held."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders(TRACED))
        report: dict = {}
        intent = "---\\nid: 001\\nfixes: [2026-12-01-2, 2026-12-09-9]\\n---\\n"
        lines = sdlc.closing.fix_trailers(root, "main", intent, report)
        assert lines == [TRACED_FIX, UNKNOWN_FIX.replace("2026-12-01-2", "2026-12-09-9")]
        assert report["fixes_unknown"] == {
            "ids": ["2026-12-09-9"], "why": "GitHub holds no entry for it",
        }  # fmt: skip


    '''
    s=s.replace(anchor,new+anchor,1); open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_register_github.py -k "holds_no_entry" 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 154 deselected in 0.22s

### Call 33

Command:
    timeout 600 uv run --group dev pytest -q tests/test_register_github.py -k "held_it and local" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['Sdlc-Fixes:...aths=unknown'] == ['Sdlc-Fixes:...,src/save.py']
    E
    E         At index 0 diff: 'Sdlc-Fixes: 2026-12-01-2 severity=unknown reported=unknown introduced_by=unknown paths=unknown' != 'Sdlc-Fixes: 2026-12-01-2 severity=high reported=2026-12-01 introduced_by=001-start paths=src/drafts.py,src/save.
    E         Use -v to get more diff

### Call 34

Command:
    timeout 600 uv run --group dev pytest -q tests/test_register_github.py -k "rerun_after or by_id_open" -n 2 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 0 > 0
    E           AssertionError: 6
    E           assert ['Sdlc-Fixes:...aths=unknown'] == ['Sdlc-Fixes:...,src/save.py']
    2 failed in 13.71s

### Call 35

Command:
    timeout 600 uv run --group dev pytest -q tests/test_register_github.py -k "by_id_open or can_t_read_the_bug or holds_no_entry" -n 3 2>&1 | grep -E "^E  +|passed|failed" | grep -v "^E  *$" | head -8
Exit: 0
Stages: 1 0 0 0
Output:
    E       KeyError: 'fixes_unknown'
    E       AssertionError: the reading just made held it
    E       assert 4 == 0
    E        +  where 4 = _lists_every(PosixPath('<tmp>/pytest-of-<user>/pytest-6657/popen-gw2/test_a_fixed_bug_is_read_by_id0/gh.json'))
    E       KeyError: 'fixes_unknown'
    3 failed in 1.88s

### Call 36

Command:
    timeout 900 uv run --group dev pytest -q tests/test_register_github.py tests/test_bugs.py tests/test_archive.py -n 6 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 96%]
    ................                                                         [100%]
    520 passed in 82.40s (0:01:22)

### Call 37

Command:
    sed -n 2535,2565p scripts/metrics.py; sed -n 1495,1560p tests/test_retro.py
Exit: 0
Output:
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "DIRECTION.md").write_text(
            '## Milestones\n\n### M1. Bugs\n\nGroups: "Drafts vanish"\n', encoding="utf-8"
        )
        rows = _retro(root)["direction"]["milestones"]["M1"]
        assert [r["verdict"] for r in rows] == ["vanished"]


    def test_a_milestone_whose_bug_was_fixed_follows_through_as_done(tmp_path: Path) -> None:
        """307 R3: a milestone open at the last retrospective whose only grouped seed a change fixed
        (and retired) follows through as `done`, never `dropped`."""
        root = _repo(tmp_path)
        bug = "## [2026-10-09-1] [bug] Drafts vanish\n\nWhy.\n\n"
        direction = "# Direction\n\n## Milestones\n\n### M1. No lost drafts\n\nGroups: 2026-10-09-1\n"
        _retrospective(root, "2026-10-10", direction, "# Inbox\n\n" + bug)
        _retire(root, "Retire 2026-10-09-1", bug)
        _close(root, "001-keep-drafts", fixes="[2026-10-09-1]", closed="2026-10-12",
               trailers=(FIXES_TRAILER.format("2026-10-09-1"),))  # fmt: skip
        milestones = _retro(root)["follow_through"]["milestones"]
        assert [(r["id"], r["verdict"]) for r in milestones["rows"]] == [("M1", "done")]

### Call 38

Command:
    grep -ln 'backend = \\\?"issues' tests/*.py; grep -n "def _issues_repo\|def _on_issues\|590 R6\|590 R18" tests/test_retro*.py tests/issue_history.py | head -20
Exit: 0
Stages: 1 0
Output:
    tests/issue_history.py
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_factory_seed.py
    tests/test_groom.py
    tests/test_intake.py
    tests/test_land_pr.py
    tests/test_pull_request.py
    tests/test_register_github.py
    tests/test_register_move.py

### Call 39

Command:
    sed -n 1,80p tests/issue_history.py; grep -n "^def \|^[A-Z_]* = " tests/issue_history.py; grep -ln "issue_history" tests/*.py
Exit: 0
Output:
    def seed(tmp_path: Path, issues: list[dict]) -> None:
        """The fake GitHub holding `issues`, its clock past every comment they hold."""
        state = {"issues": issues, "calls": [], "clock": 100}
        (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
    13:ON_ISSUES = '[archive]\ntarget = "github"\n[git]\npush = []\n[register]\nbackend = "issues"\n'
    14:ON_FILE = '[archive]\ntarget = "github"\n[git]\npush = []\n'
    15:ON_ISSUES_PR = ON_ISSUES.replace("push = []\n", 'push = []\nland = "pr"\n')
    18:def git(root: Path, *args: str, when: str | None = None) -> str:
    29:def configure(root: Path, text: str, when: str, subject: str = "Configure") -> None:
    37:def repo(tmp_path: Path, config: str = ON_ISSUES, when: str = "2026-11-01") -> Path:
    48:def at(day: str, hour: int = 10) -> str:
    53:def mark(n: int, cid: int, body: str, made: str, edited: str | None = None,
    63:def issue(n: int, title: str, labels: list[str], comments: list[dict], body: str = "",
    75:def seed(tmp_path: Path, issues: list[dict]) -> None:
    tests/round_gate.py
    tests/test_archive.py
    tests/test_bugs.py
    tests/test_retro_hosts.py
    tests/test_retro.py

### Call 40

Command:
    grep -n "issue_history\|ih\.\|^def test.*issues\|^def _close\b" tests/test_bugs.py | head -40
Exit: 0
Stages: 0 0
Output:
    88:def _close(root: Path, name: str, path: str) -> None:
    851:def test_retro_counts_the_issues_triage_closed_by_verdict(tmp_path: Path) -> None:
    1720:    import issue_history as h
    1739:def test_bugs_on_issues_come_from_the_issues(tmp_path: Path, gh) -> None:
    1742:    import issue_history as h
    1757:    import issue_history as h
    1789:def test_an_escaped_bug_s_text_on_issues_names_its_finding(tmp_path: Path, gh) -> None:
    1793:    import issue_history as h
    1825:    import issue_history as h

### Call 41

Command:
    sed -n 1700,1860p tests/test_bugs.py
Exit: 0
Output:
        fixes = (
            "Sdlc-Fixes: 2026-11-10-1 severity=high reported=2026-11-10 introduced_by=001-start "
            "paths=src/drafts.py"
        )
        _git(root, "commit", "-q", "--allow-empty", "-m", "Close 002-fix-drafts", "-m", fixes)
        monkeypatch.setenv("FAKE_GH_FAIL", "all")
        cfg, day = sdlc.load_config(root)[0], date(2026, 11, 25)
        out = sdlc.retro.retro(root, cfg, day)
        bugs, register = out["bugs"], out["register"]
        assert (bugs["reported"], bugs["retired"], bugs["triaged"]) == (None, None, None)
        assert (register["filed"], register["retired"]) == (None, None)
        why = register["unmeasured"]["bugs.reported"]
        assert why and register["unmeasured"] == dict.fromkeys(sdlc.retro.REGISTER_FIGURES, why)
        assert out["follow_through"]["seeds"] is None and out["follow_through"]["missing"]
        (escape,) = bugs["escapes"]
        assert {f["names"] for f in escape["review"]["findings"]} == {None}
        assert out["process"]["escapes"]["reported"] is None
        report = sdlc.retro.retro_report(root, cfg, day)
        assert f"| unmeasured: {why} |" in report, "the escapes table's Reported cell"
        assert f"couldn't be read: unmeasured: {why}." in report, "the window's register sentence"

### Call 42

Command:
    grep -n -i "to fix\|no one tied\|Unattributed" scripts/retro.py | head; grep -n "def retro_report\|def _bugs_lines\|def _bug_section\|\"bugs\"\]" scripts/retro.py | head -20
Exit: 0
Stages: 0 0
Output:
    1564:    of its rework is `unattributed`, else missing under the first of `REWORK_MISSING` its runs
    1583:    def unattributed(c: dict) -> list[str]:
    1584:        return [s["why"] for s in c["causes"] if s and "unattributed" in s["usd"]]
    1587:        said = unattributed(c)
    1593:        **_coverage(reworked, lambda c: not unattributed(c), why),
    4228:    runs, highest dollars first, `other` and `unattributed` last, then the block's `n`."""
    4233:    last = ("other", "unattributed")
    4427:            ["Reported", "Fixed", "Median days to fix", "Rate by report date",
    6396:    to fix, the open ones by age, and the escapes: each introducing change with its tier, and how
    6469:    unattributed = 0
    4840:def retro_report(
    6035:    rework, questions, bugs = f["rework"], f["questions"], f["bugs"]
    6507:        row["bugs"] += 1

### Call 43

Command:
    sed -n 4395,4450p scripts/retro.py; sed -n 2935,2965p scripts/retro.py
Exit: 0
Output:
                **(splits or {}),
            },
            "escapes": {
                # Null where GitHub held the reports and couldn't be read: never 0 (590 R18).
                "reported": None
                if bugs and bugs.get("reported") is None
                else sum((bugs.get("reported") or {}).values()),
                "fixed": sum((bugs.get("fixed") or {}).values()),
                "days_to_fix": (bugs.get("days_to_fix") or {}).get("median"),
                "rate": ((bugs.get("rate") or {}).get("window") or {}).get("rate"),
                "previous": ((bugs.get("rate") or {}).get("previous") or {}).get("rate"),
                "trend": (bugs.get("rate") or {}).get("trend"),
                # The rate rests on every closed change: none is left out of it.
                **_coverage(changes, lambda c: True, lambda c: ""),
            },
            "review_sources": bugs.get("review_sources") or {},
            # A window the factory built nothing in has no landing to catch anything: no figure.
            "landing_catches": bugs.get("landing_catches") if factory else None,
            "cycle": None, "time": None, "wip": None, "capacity": None,
            # Each tier's reach for the person's minutes, over all its changes, measured or not, so a

### Call 44

Command:
    grep -n "^def _bug\b\|^def _reviewed\|^FINDINGS\|^TRAILER\|^INTENT" -A12 tests/test_bugs.py | head -80; sed -n 1860,1875p tests/test_bugs.py
Exit: 0
Output:
    909-    folder.mkdir(parents=True)
    910-    (folder / "intent.md").write_text(INTENT.format(id=number, slug=slug), encoding="utf-8")
    911-    if findings:
    912-        (folder / "findings.md").write_text(findings, encoding="utf-8")
    913-    (root / path).parent.mkdir(parents=True, exist_ok=True)
    914-    (root / path).write_text(f"{name}\n", encoding="utf-8")
    --
    921:TRAILER = "Sdlc-Findings: important=1 nit=1 correctness=1 contract=0 cost=1 context=0"
    922-
    923-
    924-@pytest.mark.parametrize(
    925-    ("findings", "trailer", "state"),
    926-    [(FINDINGS, TRAILER, "file"), (None, TRAILER, "trailer"), (None, None, "unknown")],
    927-)
    928-def test_each_escape_carries_the_review_its_change_got(
    929-    tmp_path: Path, findings: str | None, trailer: str | None, state: str
    930-) -> None:
    931-    root = _repo(tmp_path)
    932-    _reviewed(root, "001-start", "src/drafts.py", findings, trailer)
    933-    _inbox(root, _bug("2026-10-10-1", "Two drafts", extra="Paths: src/drafts.py\n"

### Call 45

Command:
    cat >> tests/test_bugs.py <<'EOF'


    # ---------------------------------------------------------------- a fixed bug's details on issues (771)

    UNKNOWN_FIX = (
        "Sdlc-Fixes: 2026-11-10-1 severity=unknown reported=unknown introduced_by=unknown "
        "paths=unknown"
    )


    def _fixed_unknown(tmp_path: Path, config: str | None = None) -> Path:
        """A repo whose `002-fix-drafts` closed recording its bug's details `unknown`, as close did
        on issues before 771, and whose fake GitHub holds the bug's entry, retired on its closed issue
        by the close, tied to `001-start`, the change it names."""
        import issue_history as h

        root = h.repo(tmp_path, config or h.ON_ISSUES)
        bug = _bug("2026-11-10-1", "Two drafts",
                   extra="Introduced by: 001-start\nPaths: src/drafts.py\n")  # fmt: skip
        h.seed(tmp_path, [h.issue(12, "Two drafts", ["sdlc:retired"], [h.mark(
            12, 1, sdlc.register_github.retired_comment("2026-11-10-1", bug, "→ taken in #13"),
            h.at("2026-11-10"), h.at("2026-11-12"))], state="CLOSED", reason="completed")])  # fmt: skip
        _reviewed(root, "001-start", "src/drafts.py", FINDINGS, TRAILER)
        _git(root, "commit", "-q", "--allow-empty", "-m", "Close 002-fix-drafts", "-m", UNKNOWN_FIX)
        return root


    def test_a_past_unknown_fix_is_filled_from_its_entry_on_github(tmp_path: Path, gh) -> None:
        """771: a `Close` commit that recorded its bug `unknown` is read with the bug's severity,
        report date and origin from its entry on GitHub, in the bugs' figures, the escapes and their
        rate, and the declared rework; nothing is left unknown."""
        root = _fixed_unknown(tmp_path)
        out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 11, 25))
        bugs = out["bugs"]
        assert bugs["fixed"] == {"high": 1}
        assert bugs["reported"] == {"high": 1}
        assert bugs["days_to_fix"]["median"] is not None
        assert [e["change"] for e in bugs["escapes"]] == ["001-start"] and bugs["unattributed"] == 0
        assert bugs["escapes"][0]["escaped"][0]["paths"] == ["src/drafts.py"]
        assert bugs["rate"]["window"]["escapes"] == 1
        assert out["process"]["rework"]["links"] == 1, "002 reworks 001 through the bug"
        assert bugs["unknown_details"] == {"count": 0, "why": None}


    def test_a_fix_github_can_t_fill_is_counted_and_said(tmp_path: Path, gh, monkeypatch) -> None:
        """771: with GitHub unreadable, a fix recorded `unknown` stays so, and the bugs say how many
        and why, and the report names the figures it leaves as lower bounds."""
        root = _fixed_unknown(tmp_path)
        monkeypatch.setenv("FAKE_GH_FAIL", "all")
        cfg, day = sdlc.load_config(root)[0], date(2026, 11, 25)
        bugs = sdlc.retro.retro(root, cfg, day)["bugs"]
        assert bugs["fixed"] == {"unknown": 1}
        seen = bugs["unknown_details"]
        assert seen["count"] == 1 and "boom" in seen["why"], seen
        report = sdlc.retro.retro_report(root, cfg, day)
        assert "1 fixed bug has unknown details" in report, report
        assert seen["why"] in report


    def test_a_file_register_s_unknown_fix_asks_github_nothing(tmp_path: Path, gh) -> None:
        """771: with the register in a file, a fix recorded `unknown` is read as recorded, and the
        retrospective asks GitHub nothing for it."""
        import issue_history as h

        root = _fixed_unknown(tmp_path, h.ON_FILE)
        bugs = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 11, 25))["bugs"]
        assert bugs["fixed"] == {"unknown": 1} and bugs["unknown_details"] is None
        calls = json.loads((tmp_path / "gh.json").read_text(encoding="utf-8"))["calls"]
        assert not [c for c in calls if c[:2] == ["issue", "list"]], calls
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_bugs.py -k "past_unknown or can_t_fill or asks_github_nothing" -n 3 2>&1 | grep -E "^E  +|passed|failed" | grep -v "^E  *$" | head -12
Exit: 0
Stages: 1 0 0 0
Output:
    E       KeyError: 'unknown_details'
    E       AssertionError: assert {'unknown': 1} == {'high': 1}
    E         Left contains 1 more item:
    E         {'unknown': 1}
    E         Right contains 1 more item:
    E         {'high': 1}
    E         Use -v to get more diff
    E       KeyError: 'unknown_details'
    3 failed in 1.91s

### Call 46

Command:
    sed -n 860,890p scripts/closing.py
Exit: 0
Output:
                # The register loses the entry with the fix, so retro reads its paths here.
                paths = ",".join(
                    p.strip().strip("`").replace(" ", "")
                    for p in (fields.get("Paths") or "").split(",")
                    if p.strip()
                )
                lines.append(
                    f"Sdlc-Fixes: {f} severity={severity} reported={reported} "
                    f"introduced_by={introduced} paths={paths or 'unknown'}"
                )
            missing = [f for f in fixes if f not in found]
            if on_issues and missing and report is not None:
                why = unread or "GitHub holds no entry for it"
                report["fixes_unknown"] = {"ids": missing, "why": why}
            return lines
        except (OSError, ValueError):
            return []


    def origin_trailer(main: Path, branch: str, intent: str | None = None) -> list[str]:

### Call 47

Command:
    python3 - <<'EOF'
    p='scripts/closing.py'
    s=open(p).read()
    old='''        lines = []
            for f in fixes:
                e = found.get(f)
                fields = e["fields"] if e else {}
                severity = (fields.get("Severity") or "unknown").replace(" ", "-")
                introduced = (fields.get("Introduced by") or "unknown").strip()
                reported = e["date"] if e else "unknown"
                # The register loses the entry with the fix, so retro reads its paths here.
                paths = ",".join(
                    p.strip().strip("`").replace(" ", "")
                    for p in (fields.get("Paths") or "").split(",")
                    if p.strip()
                )
                lines.append(
                    f"Sdlc-Fixes: {f} severity={severity} reported={reported} "
                    f"introduced_by={introduced} paths={paths or 'unknown'}"
                )
    '''
    new='''        lines = []
            for f in fixes:
                d = fix_fields(found.get(f))
                lines.append(
                    f"Sdlc-Fixes: {f} severity={d['severity']} reported={d['reported']} "
                    f"introduced_by={d['introduced_by']} paths={d['paths']}"
                )
    '''
    assert old in s
    s=s.replace(old,new,1)
    anchor='def fix_trailers(\n'
    helper='''def fix_fields(entry: dict | None) -> dict[str, str]:
        """A fixed bug's details as an `Sdlc-Fixes:` line words them, from its register entry as
        `parse_entries()` reads it, or None: `severity`, `reported`, `introduced_by` and `paths`, each
        `unknown` where the entry has none. Close writes them, and the retrospective fills a past
        line's `unknown` from them (771). Pure."""
        fields = entry["fields"] if entry else {}
        # The register loses the entry with the fix, so retro reads its paths here.
        paths = ",".join(
            p.strip().strip("`").replace(" ", "")
            for p in (fields.get("Paths") or "").split(",")
            if p.strip()
        )
        return {
            "severity": (fields.get("Severity") or "unknown").replace(" ", "-"),
            "reported": entry["date"] if entry else "unknown",
            "introduced_by": (fields.get("Introduced by") or "unknown").strip(),
            "paths": paths or "unknown",
        }


    '''
    s=s.replace(anchor,helper+anchor,1)
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_bugs.py tests/test_archive.py -k "fix" -n 4 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_bugs.py::test_a_file_register_s_unknown_fix_asks_github_nothing
    3 failed, 16 passed in 3.32s

### Call 48

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''    open_bugs = sdlc.bug_entries(home, words)[0]
        fixed = []
        for rec in changes:'''
    new='''    open_bugs = sdlc.bug_entries(home, words)[0]
        unknown = fixed_bugs(home, changes)
        fixed = []
        for rec in changes:'''
    assert old in s; s=s.replace(old,new,1)
    old='''    history = {c["name"]: c for c in sdlc.closed_changes(home, None, trunk, read=True)}
        reviews: dict[str, dict] = {}'''
    new='''    history = {c["name"]: c for c in sdlc.closed_changes(home, None, trunk, read=True)}
        fixed_bugs(home, list(history.values()))
        reviews: dict[str, dict] = {}'''
    assert old in s; s=s.replace(old,new,1)
    old='''        "escapes": [{"change": n, **row} for n, row in sorted(escapes.items())],
            "unattributed": unattributed,'''
    new='''        "escapes": [{"change": n, **row} for n, row in sorted(escapes.items())],
            "unattributed": unattributed,
            "unknown_details": unknown,'''
    assert old in s; s=s.replace(old,new,1)
    old='''    changes = sdlc.closed_changes(home, start, trunk)
        bases: dict[str, str | None] = {}'''
    new='''    changes = sdlc.closed_changes(home, start, trunk)
        fixed_bugs(home, changes)
        bases: dict[str, str | None] = {}'''
    assert old in s; s=s.replace(old,new,1)
    old='''    splits = rework_splits(changes, rework, sdlc.closed_changes(home, None, trunk), today)'''
    new='''    every = sdlc.closed_changes(home, None, trunk)
        fixed_bugs(home, every)
        splits = rework_splits(changes, rework, every, today)'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_bugs.py -k "past_unknown or can_t_fill or asks_github_nothing" -n 3 2>&1 | grep -E "^E  +|passed|failed" | grep -v "^E  *$" | head -12
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: # Retrospective report
    E         > How the process ran from the start of history to 2026-11-25, from the numbers `/sdlc:close` recorded on each
    E         > `Close` commit, and the host's own figures from its `retro.indicators`. It opens with the
    E         > scorecard: the Value band, each pillar's headline and guardrail against the last retrospective,
    E         > and the Trust band. Then the insights: each synthesis question answered from its pillar's
    E         > figures, as approved at the retrospective's question. Then the experience: how working with the
    E         > process felt, the person's rating from 1 to 4 and their line, given at that question. Each
    E         > pillar's figures follow in a section of its own, the suite's run times from `retro.test_times`
    E         > among them, then the hosts: the counts from other repos using this process, read only where the
    E         > process itself is built. `sdlc.py retro-commit` writes it and commits it with the retrospective;
    E         > `sdlc.py retro` gives the same figures, and the next retrospective reads back the scorecard's
    E         > table, the experience's, the indicators' and the tests'.

### Call 49

Command:
    grep -n "^def _approval_text" -A22 scripts/retro.py
Exit: 0
Output:
    3176-    rate = ((bugs or {}).get("rate") or {}).get("window", {}).get("by_approval")
    3177-    if not rate:
    3178-        return ""
    3179-    rows = [[a, *(rate.get(a, {}).get(k) for k in ("escapes", "changes", "rate"))]
    3180-            for a in APPROVALS]  # fmt: skip
    3181-    return "\n\n" + _table(["Introduced by a change approved by", "Escapes", "Changes", "Rate"],
    3182-                            rows)  # fmt: skip
    3183-
    3184-
    3185-def _panel_text(bugs: dict | None) -> str:
    3186-    """The escape rate by the review panel the introducing change ran under (569 R15), a row
    3187-    each of `PANELS`; nothing before the split existed."""
    3188-    rate = ((bugs or {}).get("rate") or {}).get("window", {}).get("by_panel")
    3189-    if not rate:
    3190-        return ""
    3191-    rows = [[p, *(rate.get(p, {}).get(k) for k in ("escapes", "changes", "rate"))]
    3192-            for p in PANELS]  # fmt: skip
    3193-    return "\n\n" + _table(["Introduced by a change reviewed by", "Escapes", "Changes", "Rate"],
    3194-                            rows)  # fmt: skip
    3195-

### Call 50

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''def _approval_text(bugs: dict | None) -> str:'''
    new='''def _unknown_fixes_text(bugs: dict | None) -> str:
        """How many fixed bugs' details stayed unknown, and why (771): the figures they would move are
        lower bounds, never read as if those bugs weren't there; nothing when every fix was read."""
        seen = (bugs or {}).get("unknown_details") or {}
        n = seen.get("count") or 0
        if not n:
            return ""
        noun = "fixed bug has" if n == 1 else "fixed bugs have"
        return (
            f"\\n\\n{n} {noun} unknown details ({seen['why']}): the bugs reported, the days to fix, "
            "the escapes and their rates, and the declared rework are lower bounds."
        )


    def _approval_text(bugs: dict | None) -> str:'''
    assert old in s; s=s.replace(old,new,1)
    old='''        + _approval_text(figures.get("bugs"))
            + _panel_text(figures.get("bugs")),  # fmt: skip'''
    new='''        + _approval_text(figures.get("bugs"))
            + _panel_text(figures.get("bugs"))
            + _unknown_fixes_text(figures.get("bugs")),  # fmt: skip'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_bugs.py -k "past_unknown or can_t_fill or asks_github_nothing" -n 3 2>&1 | grep -E "^E  +|passed|failed" | grep -v "^E  *$" | head -6
Exit: 0
Stages: 0 0 0 0
Output:
    3 passed in 2.07s

### Call 51

Command:
    grep -n '                f\[k\] = known\[k\]\|    if backend != "issues":$\|            left += 1$\|    fixed_bugs(home, list(history.values()))\|^    fixed_bugs(home, changes)$' scripts/retro.py
Exit: 0
Output:
    4789:    fixed_bugs(home, changes)
    6422:    if backend != "issues":
    6446:            left += 1
    6451:                f[k] = known[k]
    6514:    fixed_bugs(home, list(history.values()))

### Call 52

Command:
    timeout 600 uv run --group dev pytest -q tests/test_bugs.py -k "past_unknown or asks_github_nothing" -n 2 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'unknown': 1} == {'high': 1}
    E       AssertionError: assert ({'unknown': 1} == {'unknown': 1}
    FAILED tests/test_bugs.py::test_a_past_unknown_fix_is_filled_from_its_entry_on_github
    FAILED tests/test_bugs.py::test_a_file_register_s_unknown_fix_asks_github_nothing
    2 failed in 1.91s

### Call 53

Command:
    timeout 600 uv run --group dev pytest -q tests/test_bugs.py -k "past_unknown or can_t_fill" -n 2 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       assert 0 == 1
    E       AssertionError: {'count': 0, 'why': None}
    E       assert (0 == 1)
    FAILED tests/test_bugs.py::test_a_past_unknown_fix_is_filled_from_its_entry_on_github
    FAILED tests/test_bugs.py::test_a_fix_github_can_t_fill_is_counted_and_said
    2 failed in 1.81s

### Call 54

Command:
    timeout 600 uv run --group dev pytest -q tests/test_bugs.py -k "past_unknown" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 002 reworks 001 through the bug
    E       assert 0 == 1
    FAILED tests/test_bugs.py::test_a_past_unknown_fix_is_filled_from_its_entry_on_github
    1 failed, 121 deselected in 1.56s

### Call 55

Command:
    git diff --stat && timeout 900 uv run --group dev pytest -q tests/test_bugs.py tests/test_retro.py tests/test_retro_hosts.py tests/test_modules.py tests/test_register_github.py tests/test_archive.py tests/test_skills.py -n 8 2>&1 | tail -6
Exit: 0
Stages: 1 0
Output:
     scripts/closing.py            |  64 ++++++++++++++-------
     scripts/land_change.py        |   2 +-
     scripts/register_github.py    |  26 +++++++++
     scripts/retro.py              |  72 +++++++++++++++++++++++-
     tests/test_bugs.py            |  69 +++++++++++++++++++++++
     tests/test_register_github.py | 128 ++++++++++++++++++++++++++++++++++++++++--
     6 files changed, 333 insertions(+), 28 deletions(-)
    E         Use -v to get more diff

    tests/test_bugs.py:805: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_bugs.py::test_retro_counts_no_bugs_as_nothing - AssertionEr...
    1 failed, 2044 passed in 180.73s (0:03:00)

### Call 56

Command:
    timeout 300 uv run --group dev pytest -q tests/test_bugs.py -k test_retro_counts_no_bugs_as_nothing 2>&1 | grep -E "^E " | head -12; sed -n 790,810p tests/test_bugs.py
Exit: 0
Output:
                "tier": 1,
                "way": "unknown",  # its Close records no Sdlc-Mode
                # Fixed: its title left with the entry, and a trailer from before `paths=`.
                "escaped": [{"id": "2026-10-01-1", "title": None, "severity": "high", "paths": None}],
                "review": {"state": "unknown", "counts": None, "findings": [], "problems": []},
                "named": 0,  # 429 R7: no findings, so none names it
            }
        ]
        assert out["unattributed"] == 1, "the open bug no one has attributed"


    def test_retro_counts_no_bugs_as_nothing(tmp_path: Path) -> None:
        root = _repo(tmp_path)
        out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
        assert out == {
            "reported": {},
            "fixed": {},
            "retired": {},
            "triaged": {},
            "days_to_fix": {"median": None, "max": None},

### Call 57

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''        "unknown_details": unknown,'''
    new='''        # On issues alone (771): a file register's figures are as they were.
            **({"unknown_details": unknown} if unknown is not None else {}),'''
    assert old in s; s=s.replace(old,new,1); open(p,'w').write(s)
    p='tests/test_bugs.py'
    s=open(p).read()
    old='''    assert bugs["fixed"] == {"unknown": 1} and bugs["unknown_details"] is None'''
    new='''    assert bugs["fixed"] == {"unknown": 1} and "unknown_details" not in bugs'''
    assert old in s; s=s.replace(old,new,1); open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_bugs.py -n 4 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..................................................                       [100%]
    122 passed in 14.06s

### Call 58

Command:
    git grep -n "retired_ever\|history_of()" -- docs README.md plugins/factory/README.md skills | head; git grep -n "Sdlc-Fixes" -- docs skills README.md | head -20
Exit: 0
Stages: 0 0
Output:
    docs/FEATURES.md:234:- **`Sdlc-Fixes`**: each bug a change's `fixes:` names, with its severity, when it was reported and the change that introduced it. Specified: `scripts/closing.py`. Depends on: `seed`.
    docs/REFERENCE.md:1441:`Sdlc-Fixes:` trailer for it.
    docs/REFERENCE.md:3529:on its intent's `fixes:` or its `Close` commit's `Sdlc-Fixes:`), `open`, `dropped` when it left
    docs/REFERENCE.md:3843:The bugs a change fixes are recorded too, one `Sdlc-Fixes: <id> severity=<w> reported=<date>
    skills/close/SKILL.md:218:fixed, from its `Sdlc-Fixes:` line. With `renumbered`, name each register entry the run filed
    skills/intent/SKILL.md:356:`Sdlc-Fixes:` trailer, which is how `/sdlc:retro` counts it fixed.
    skills/retro/SKILL.md:131:  `Close` commit's `Sdlc-Fixes:`) and `retired` (from each `Retire` commit's `Sdlc-Retired:`,
    skills/ship/SKILL.md:331:each as an `Sdlc-Fixes:` trailer. A listed bug the diff doesn't fix is an **Important** finding:

### Call 59

Command:
    python3 - <<'EOF'
    import re
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1,(p,old); open(p,'w').write(s.replace(old,new))
    rep('docs/REFERENCE.md', '''introduced_by=<NNN-slug|unknown> paths=<p1>,<p2>|unknown` line each, from its intent's `fixes:`
    and the entry as the branch last held it (a line from before `paths=` reads as paths unknown); a bug''',
    '''introduced_by=<NNN-slug|unknown> paths=<p1>,<p2>|unknown` line each, from its intent's `fixes:`
    and the entry as the branch last held it, or, with the register on GitHub issues, as its issue
    holds it, open or already retired (a line from before `paths=` reads as paths unknown). On issues, a
    bug GitHub couldn't be read for, or holds no entry for, is recorded `unknown` and named in close's
    report with why, and the retrospective fills a past line's `unknown` from the bug's entry on
    GitHub, never replacing a recorded value; a bug''')
    rep('skills/close/SKILL.md', '''fixed, from its `Sdlc-Fixes:` line. With `renumbered`,''',
    '''fixed, from its `Sdlc-Fixes:` line; with `fixes_unknown`, say which it records as `unknown`, and
    its `why`. With `renumbered`,''')
    EOF
    sed -n 2808,2816p docs/REFERENCE.md; sed -n 138,142p skills/retro/SKILL.md
Exit: 0
Output:
    beside the introducing change's number or slug, or its `Class:` whole) or it holds the bug's id,
    null when the bug's text couldn't be read (a fixed bug's is read as its fixing change's own
    commit held the register), and `on_paths` when its `Evidence:` shares a file with a bug's paths
    (null when they weren't recorded), which says only that it shares a file, never that the review
    saw the bug; each escape's `named` counts the findings that name it. `state` is `trailer` when
    only the `Sdlc-Findings` counts are, and `unknown`, never a clean review, when neither is. Then
    how many no one tied to a change (`unattributed`); `rate`, the escapes per closed change in this
    window (with `window.by_way`, the same rate for each way: the bugs whose introducing change was
    built that way, over that way's changes closed in the window, null with none, and
      text couldn't be read; and `on_paths` when it only shares a file with a bug, which is never
      evidence the review saw it), `trailer` (only the counts) or `unknown`, which is never a clean
      review; each escape's `named` counts its findings that name it. Then `unattributed`, the bugs
      no one tied to a change; `rate`, the escapes per closed change in this window by report date
      (split by the introducing change's way in `window.by_way`, and by who approved its landing in

### Call 60

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1,(p,old); open(p,'w').write(s.replace(old,new))
    rep('docs/REFERENCE.md', '''only the `Sdlc-Findings` counts are, and `unknown`, never a clean review, when neither is. Then
    how many no one tied to a change (`unattributed`); `rate`,''',
    '''only the `Sdlc-Findings` counts are, and `unknown`, never a clean review, when neither is. Then
    how many no one tied to a change (`unattributed`); with the register on issues,
    `unknown_details`, the window's fixed bugs whose `Sdlc-Fixes:` line held an `unknown` that no
    entry on GitHub could fill (`count`) and `why`, beside which the bugs reported, the days to fix,
    the escapes and the declared rework are lower bounds; `rate`,''')
    rep('skills/retro/SKILL.md', '''  review; each escape's `named` counts its findings that name it. Then `unattributed`, the bugs
      no one tied to a change; `rate`,''',
    '''  review; each escape's `named` counts its findings that name it. Then `unattributed`, the bugs
      no one tied to a change; on issues, `unknown_details`, the fixed bugs whose details no entry on
      GitHub could fill (`count`, and `why`), which leave the figures that need them lower bounds;
      `rate`,''')
    rep('scripts/register_github.py', '''raising `OSError` when GitHub can't answer; `retired_ever(home)` gives each entry ever retired,
    open or closed, as `{id, title}`, for a milestone's seeds.''',
    '''raising `OSError` when GitHub can't answer; `retired_ever(home)` gives each entry ever retired,
    open or closed, as `{id, title}`, for a milestone's seeds.

    One more, close's and the retrospective's (771): `entries_of(home, ids)`, each id's entry open or
    retired, a fixed bug's details, from the reading a close's register step just made when it holds
    them all, else one listing of every holder; raising `OSError` when GitHub can't answer.''')
    EOF
    sed -n 228,236p docs/FEATURES.md
Exit: 0
Output:
    - **`Sdlc-Base`**: where the change's branch started, so its size is all of its commits. Specified: `scripts/sdlc.py`. Depends on: `change`.
    - **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed, or one a qualifying account landed dire
    - **`Sdlc-Counted`**: on a retrospective proposed through a pull request, the base commit its figures were counted to, which the next retrospective's window starts from, so what landed while it waited is counted next time; none on a local o
    - **`Sdlc-Seeds`**: on a retrospective with the register on GitHub issues, the seeds it filed (`none` with none), which the next retrospective's follow-through reads, since the commit holds no register; none on a file register. Specified: `
    - **`Sdlc-Findings`**: ship's findings by rank and disposition, on the change's own commit. Specified: `scripts/sdlc.py`. Depends on: `findings.md`.
    - **`Sdlc-Landed`**: who gave a factory landing its approval: the person, the WAIT itself (`by=auto`, which keeps its name), or the factory's autopilot (`by=autopilot`), three values never read as one another. Specified: `plugins/factory/RE
    - **`Sdlc-Fixes`**: each bug a change's `fixes:` names, with its severity, when it was reported and the change that introduced it. Specified: `scripts/closing.py`. Depends on: `seed`.
    - **`Sdlc-ByHand`**: the stages a change ran outside their skill (`stages=none` with none), read from the transcripts' `sdlc.py new`, `mark-spec`, `ship` and `close` calls and the skill the person had started; none when the transcripts were
    - **`Sdlc-Origin`**: where the change's finding came from, `host` or `self`, from its intent's `origin:`; none when it named none. Specified: `scripts/closing.py`. Depends on: `origin:`.

### Call 61

Command:
    uv run --group dev ruff format scripts tests && uv run --group dev ruff check scripts tests && git diff --stat
Exit: 0
Output:
    1706 |       checked = _at(kept.get("checked"))
    1707 | /     if isinstance(kept.get("holders"), list) and checked is not None:
    1708 | |         if 0 <= _now() - checked < REGISTER_EVERY:
         | |__________________________________________________^
    1709 |               seen = history_of([c for h in kept["holders"] for c in h["comments"]])["entries"]
    1710 |               if wanted <= set(seen):
         |
    help: Combine `if` statements using `and`

    E501 Line too long (104 > 100)
        --> tests/test_bugs.py:1854:101
         |
    1854 | # ---------------------------------------------------------------- a fixed bug's details on issues (771)
         |                                                                                                     ^^^^
    1855 |
    1856 | UNKNOWN_FIX = (
         |

    Found 2 errors.
    [This command modified 2 files you've previously read: tests/test_bugs.py, tests/test_register_github.py. Call Read before editing.]

### Call 62

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1,(p,old); open(p,'w').write(s.replace(old,new))
    rep('scripts/register_github.py','''    checked = _at(kept.get("checked"))
        if isinstance(kept.get("holders"), list) and checked is not None:
            if 0 <= _now() - checked < REGISTER_EVERY:
                seen = history_of([c for h in kept["holders"] for c in h["comments"]])["entries"]
                if wanted <= set(seen):
                    return {i: seen[i] for i in wanted}''','''    checked = _at(kept.get("checked"))
        young = checked is not None and 0 <= _now() - checked < REGISTER_EVERY
        if isinstance(kept.get("holders"), list) and young:
            seen = history_of([c for h in kept["holders"] for c in h["comments"]])["entries"]
            if wanted <= set(seen):
                return {i: seen[i] for i in wanted}''')
    rep('tests/test_bugs.py','# ---------------------------------------------------------------- a fixed bug\'s details on issues (771)','# ---------------------------------------------------------- a fixed bug\'s details on issues (771)')
    EOF
    uv run --group dev ruff format scripts tests && uv run --group dev ruff check scripts tests && git diff tests/test_register_github.py | head -30
Exit: 0
Stages: 0 0
Output:
    +def _holders(bug: str = BUG) -> list[dict]:
    +    """The register of ENTRIES as issues: the idea and the bug (`bug`) each on its own, the nits
    +    on one theme's issue."""
         entry = lambda n, cid, text: _comment(n, cid, sdlc.register_github.entry_comment(  # noqa: E731
             sdlc.ENTRY_RE.match(text.splitlines()[0]).group(1) + "-"
             + sdlc.ENTRY_RE.match(text.splitlines()[0]).group(2), text))  # fmt: skip
    @@ -120,7 +120,7 @@ def _holders() -> list[dict]:
             _issue(1, "Reopen drafts", ["sdlc:idea", "theme:drafts", "priority:high"],
                    "<!-- sdlc:seed:2026-12-01-1 -->\nsummary\n", [entry(1, 1, IDEA)]),
             _issue(2, "Saving a draft loses its title", ["sdlc:bug"],
    -               "<!-- sdlc:seed:2026-12-01-2 -->\nsummary\n", [entry(2, 2, BUG)]),
    +               "<!-- sdlc:seed:2026-12-01-2 -->\nsummary\n", [entry(2, 2, bug)]),
             _issue(3, "Nits: docs", ["sdlc:nit", "theme:docs"], "<!-- sdlc:nits:docs -->\nsummary\n",
                    [entry(3, 3, NIT), _comment(3, 4, "Nice catch.", "NONE", "stranger"),
                     entry(3, 5, NIT2)]),
    @@ -753,14 +753,16 @@ def _a_close(
         taken: bool = False,
         said: list | None = None,
         held: str = HELD,
    [This command modified 2 files you've previously read: tests/test_bugs.py, scripts/register_github.py. Call Read before editing.]

### Call 63

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 771 2>&1 | tail -25
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/771-a-fixed-bug-keeps-its-details-on-issues/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what i

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 64

Command:
    ls .sdlc/work/771-*/build/ 2>/dev/null; git status --short
Exit: 0
Output:
    (eval):1: no matches found: .sdlc/work/771-*/build/
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/land_change.py
     M scripts/register_github.py
     M scripts/retro.py
     M skills/close/SKILL.md
     M skills/retro/SKILL.md
     M tests/test_bugs.py
     M tests/test_register_github.py
    ?? .sdlc/work/

