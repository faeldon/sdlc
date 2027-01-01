# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5410a4bb-02fb-49ba-8624-45e1fa3a90e0
Task: build

### Call 1

Command:
    ls .sdlc/work/812-change-records-for-every-repo/ && cat .sdlc/work/812-change-records-for-every-repo/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **A hand-bumped schema version instead of the code digest.** It is a rule someone forgets to follow. In this repo the plugin is read in place, so the version doesn't move with each edit. The digest is a fact.
    - **A parser of `Sdlc-*` lines or `findings.md` inside `change_records.py`.** That would be a second reader that drifts from the first.
    - **Filling unknown fix details from GitHub** (`fixed_bugs()`). It needs the network, and the file would then hold what git doesn't.
    - **Open bugs from the register as "what got through."** A register on issues isn't in git. A fixed bug's `Sdlc-Fixes` line is what close writes for every repo.
    - **Tables for `Sdlc-Totals`, `Sdlc-Rework`, `Sdlc-Review` and `Sdlc-Lead`.** The Outcome asks for findings, what got through, and each stage's time, tokens and stops. Each of these can be added later the same way.
    - **`retro.indicators`' rows.** They are measured once per retrospective, too rarely to set beside single changes, and each committed report keeps them.
    - **The survey rebuilding and writing the file.** It would break 676's promise that the survey writes nothing before its WAIT. It reads a current file and otherwise builds in memory.

    ## Verification

    - `./check.sh`: ruff and the format check are clean. pytest passes, with the new tests in `tests/test_change_records.py` and `test_survey_writes_nothing` unchanged. `claude plugin validate --strict` passes.
    - `uv run --group dev pytest tests/test_change_records.py tests/test_retro.py -q -n auto --dist worksteal` passes.
    - The person runs, in this repo, `uv run --quiet --script scripts/sdlc.py records 'select stage, count(*), sum(stops) from stage group by stage'` twice. The first prints `"rebuilt": true` after a few seconds. The second prints `"rebuilt": f
    - The person runs one query in a host repo with no factory, for example `select f.change, f.rank, f.disposition, b.bug from finding f left join fixed_bug b on b.introducer = f.change`, and gets rows.
    - The person runs `/sdlc:retro` and `/sdlc:survey` once each. The failures table and the survey's "failed in N recorded gates" lines match the last report's figures for the same window.

    ?? .sdlc/work/
    ce538709 Close 811-query-change-records
    c7471277 Query a repo's change records, and see when a test last failed
    42965d55 Close 799-unit-changelogs-and-newer-register-reading

### Call 2

Command:
    wc -l scripts/change_records.py scripts/retro.py scripts/metrics.py tests/test_change_records.py && ls .sdlc/work/812-change-records-for-every-repo/build .sdlc/work/812-change-records-for-every-repo/runs; cat scripts/change_records.py
Exit: 0
Output:
    def open_read_only(path: Path) -> sqlite3.Connection:
        """The file at `path`, opened `mode=ro` under `_authorize()`, extensions never enabled."""
        conn = sqlite3.connect(f"{path.resolve().as_uri()}?mode=ro", uri=True)
        conn.set_authorizer(_authorize)
        return conn


    def run(conn, sql: str, limit: int) -> dict:
        """The one statement `sql` on `conn`: its `columns`, its first `limit` `rows` and `more`, the
        number left out; or `error`, why SQLite refused it, a second statement included."""
        try:
            cursor = conn.execute(sql)
            columns = [d[0] for d in cursor.description or ()]
            rows = [list(r) for r in cursor.fetchmany(limit)]
            more = sum(1 for _ in cursor)
        except (sqlite3.Error, sqlite3.Warning) as e:
            return {"error": str(e)}
        return {"columns": columns, "rows": rows, "more": more}

### Call 3

Command:
    grep -n "records\|_review_at\|_failures\|_survey_failures\|_scrub\|read_host\|_read_hosts\|TEST_CASES\|_ledger_dir\|def introducer\|def bugs_retro" scripts/retro.py | head -150
Exit: 0
Stages: 0 0
Output:
    6201:        show, listing = _records_at(home, rec)
    6386:    each path `REPEAT_LEAST` or more closed changes touched within `REPEAT_DAYS` (records, the
    6645:    now (`run_records.RENAMED`: the verifier is the arbiter). A role line without `edits=` was
    6651:    renamed = sdlc.run_records.RENAMED
    6826:    the escapes and their rates and the declared rework all read the records after it. Asks
    6865:def bugs_retro(
    6898:    # On issues no commit records either (590 R6): the issues spans' marks do, and while GitHub
    6929:    def introducer(by: str) -> str | None:
    6939:                _review_at(home, name, rec["sha"], rec.get("findings"))
    7027:    # And which review panel it ran under (569 R15), each change's records read once.
    7345:def _review_at(home: Path, name: str, sha: str, counts: dict | None) -> dict:
    7348:    text = _records_at(home, {"sha": sha, "name": name})[0](sdlc.FINDINGS)
    7399:# The `Sdlc-Totals` and `Sdlc-Stage` fields a host's records keep: numbers alone.
    7494:def read_host(path: Path) -> dict | str:
    7495:    """One host's records, or the word for why it can't be read (R4, R5): its closed and dropped
    7605:def _scrub(value: object, words: set[str]) -> tuple[object, int]:
    7614:            out[k], m = _scrub(v, words)
    7623:            got, m = _scrub(v, words)
    7631:    """The counts over safe records (`_host_safe()`'s): every figure None when no host was read,
    7681:    config keys and templates by the hosts that set or override them, from safe records alone."""

### Call 4

Command:
    sed -n 1,60p scripts/retro.py && sed -n 200,225p scripts/retro.py && sed -n 440,480p scripts/retro.py
Exit: 0
Output:
        if lookback is not None:
            _, rows, present = lookback
            read = _reader(home, cfg["git"]["base"])
            drifted = indicators.drifted_tests(rows, _kind(cfg), _skip(home), present, read)
        return {
            "times": times, "drifted": drifted, "due": bool(times.get("slow") or drifted),
            "failures": _failures(home, cfg, named, times.get("slowest") or []),
        }  # fmt: skip


    def _product(
        home: Path,
        cfg: dict,
        doc: dict,
        changes: list[dict],
        open_recs: list[dict],
        direction: dict,
        bases: dict[str, str | None],
        marked: dict[str, dict] | None = None,
    ) -> dict:

### Call 5

Command:
    sed -n 3845,4160p scripts/retro.py
Exit: 0
Output:
            conn.close()
        if "error" in out:
            return sdlc._refused(f"records: the query was refused: {out['error']}")
        said = {"path": path.as_posix(), "tables": held, "names": day if cases else None, **out}
        print(json.dumps(said, indent=2, ensure_ascii=False, default=str))
        return 0


    # ---------------------------------------------------------------- the scorecard's sections (184)

    NOT_GIVEN = "Not given."
    GUARDED = (
        "Quality and Simplicity are guarded by Speed's lead time, and Cost by Quality's escape rate."
    )
    OUTCOMES_MOVED = (
        "Outcomes moved: scored by the retrospective's product pass, in the direction doc, not here."
    )


    def _num(value) -> str:

### Call 6

Command:
    grep -n "_survey_failures" scripts/*.py tests/*.py | head; sed -n 6860,6960p scripts/retro.py; sed -n 7340,7420p scripts/retro.py
Exit: 0
Output:
    HOST_NUMBERS = (*COMPARED, "target", "allowance", "gate", "extra", "harness", "command")


    def host_list(text: str) -> tuple[list[Path], list[Path]]:
        """The listed host paths and the `!`-excluded ones in a host list's `text` (R3), each `~`
        expanded and resolved, in order: one path a line, blank and `#` lines ignored. Pure but for
        resolving."""
        paths: list[Path] = []
        excluded: list[Path] = []
        for line in text.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            into = excluded if line.startswith("!") else paths
            into.append(Path(line.removeprefix("!").strip()).expanduser().resolve())
        return paths, excluded


    def _git_dir(path: Path) -> bool:
        return sdlc._git(path, "rev-parse", "--git-dir") is not None

### Call 7

Command:
    sed -n 7420,7640p scripts/retro.py
Exit: 0
Output:
                    n += 1
                    continue
                got, m = _scrub(v, words)
                kept.append(got)
                n += m
            return kept, n
        return value, 0


    def _pool(closed: list[dict], dropped: list[dict], read: int) -> dict:
        """The counts over safe records (`_host_safe()`'s): every figure None when no host was read,
        since `n` is 0; honest zeros when hosts were read and hold none."""
        keys = ("closed", "dropped", "by_way", "tiers", "dropped_at", "escapes", "prompts", "metrics",
                "drop_share")  # fmt: skip
        if not read:
            return dict.fromkeys(keys)
        summary = metrics_summary(closed)
        groups = {
            k: {g: v[g] for g in ("changes", "median", "target", "stages")}
            for k, v in summary["groups"].items()

### Call 8

Command:
    grep -n "def _read_hosts" -A45 scripts/retro.py; sed -n 9040,9150p scripts/retro.py
Exit: 0
Output:
        out["drifted"] = drifted[: indicators.TOP]
        timed = _test_files(last["tests"])
        if timed:
            found = [r | {"path": r["file"] in present} for r in timed]
            out["cost"]["tests"] = SURVEY_ROWS
        else:
            found = [r | {"path": True} for r in drifted]
            where = "the last report holds no Tests table" if since else "no retrospective report yet"
            out["cost"]["tests"] = SURVEY_TESTS_NONE.format(where=where)
        candidates = {p for p in present if not skip(p) and kind(p) in ("code", "tests")}
        out["tests"] = [c for c in found if within(c["file"])][:tests]
        for c in out["tests"]:
            loaded = indicators.loads(c["file"], read, candidates, kind) if c["path"] else set()
            c["loads"] = sorted(loaded)
        _survey_failures(home, cfg, out["tests"])
        rows = _code_rows(last["indicators"], kind, present, unit, within)
        out.update(other=rows["other"], unread=rows["unread"], units=rows["units"])
        counted = {u["unit"] for u in rows["units"]}
        if not counted:
            out["cost"]["code"] = SURVEY_CODE_NONE

### Call 9

Command:
    grep -n "^def \|^STAGES\|^[A-Z_]* = " scripts/metrics.py | head -80; grep -n "def parse_trailers" -A80 scripts/metrics.py | head -140
Exit: 0
Stages: 0 0
Output:
    2539-        elif key == "use" and name:
    2540-            out.setdefault("use", {})[name] = fields
    2541-        elif key == "aftergate" and name:
    2542-            out.setdefault("after_gate", {})[name] = fields
    2543-        elif key == "blocked" and name:
    2544-            out["blocked"][name] = fields.get("minutes", 0)
    2545-        elif key == "byhand":
    2546-            stages = str(fields.get("stages") or "none")
    2547-            out["by_hand"] = [] if stages == "none" else stages.split(",")
    2548-        elif key == "review" and name:
    2549-            out.setdefault("reviews", {})[name] = fields
    2550-        elif key in ("fixes", "retired", "triaged") and name:
    2551-            out.setdefault(key, {})[name] = fields
    2552-        elif key == "machine":
    2553-            # The class is a hash, kept as written: `01234567` read as an int is another class.
    2554-            raw = [w.partition("=")[2] for w in words if w.startswith("class=")]
    2555-            out[key] = {**fields, **({"class": raw[-1]} if raw else {})}
    2556-        else:
    2557-            out[key] = fields
    2558-    return out if found else None

### Call 10

Command:
    grep -n "Sdlc-Stage\|\"question\"\|'question'\|stops\|def summarize\|def trailers\|permission" scripts/metrics.py | head -60
Exit: 0
Stages: 0 0
Output:
    1505:            stop = {"stage": current or "intent", "kind": "question", "reply": None}
    1507:                span["stops"].append({**stop, "kind": "extra", "dialog": True})
    1509:                stops.append(stop)
    1514:            stops_now = span["stops"] if span else []
    1515:            asking = [s for s in stops_now if s.get("dialog") and not s["reply"]]
    1518:        elif kind == "permission":
    1587:    for stop in stops:
    1617:        "stops": sum(s["gate"] + s["question"] + s["extra"] for s in stages.values()),
    1619:        # Measured against its own gates: a change that stops only at them is on target.
    1622:        # Tool prompts the person answered, beside `stops`, never in it; and the modes they could
    1626:        # Entries that are neither a stop nor the person's reply, beside `stops`: their presence
    1631:        # A gate that passed itself: beside `stops`, never in it.
    1655:        "stops": stops,
    1656:        # Each gated skill's stops typed after its WAIT was answered (`Sdlc-AfterGate`).
    1684:        "stops": [],
    1734:    """The gated skills a person answered `revise` inside. An upper bound, like the stops."""
    2039:def trailers(summary: dict) -> list[str]:
    2059:            "question": s["question"],
    2069:        lines.append(f"Sdlc-Stage: {name} {_pairs(fields)}")
    2093:        lines.append(f"Sdlc-AfterGate: {_word(skill)} stops={n}")

### Call 11

Command:
    sed -n 1325,1375p scripts/metrics.py; sed -n 1580,1640p scripts/metrics.py; sed -n 2039,2110p scripts/metrics.py; sed -n 100,130p scripts/metrics.py
Exit: 0
Output:
    plan gates, which are `question` and `plan`, and never a `config` decision. Its `name` is the
    tool, and for a shell the program, led by the shell's name, from `_prompt_name()`:
    `Bash:git:push`, `PowerShell:git:push`. It is written as an `Sdlc-Prompt` line and `prompts=`; a
    `Close` commit from before that carries `permission=`, which counted questions and plan
    approvals, and is never read as prompts.

    `edit.role` is set on an edit a sub-agent made, and absent on the session's own. `artifact()` is
    the classifier, public so a reader of the change's diff names its files the same way. A session
    the factory ran as one of its agents (`roles`) is a `subagent` run like a sub-agent's, and its own
    sub-agents (the builder's read-only explorers) are runs of their own types. A sub-agent belongs to
    the counted entries by the call that started it, and a workflow's agents by the `Workflow` call
    whose result names their run (`_agent_transcripts()`), each a run of its own type,
    `workflow-subagent` unless the workflow named another.

    The factory's supervisor carries several changes from one session in the main checkout: a change
    keeps of it only the `/sdlc-factory:build` naming it and the dialogs whose question names its
    `NNN-slug` (`_supervised()`), so its span holds its own gate and decisions alone.

    No message text, file path or session id leaves `read_events`: a reply is a class (approve,
    fix, revise, other), an edit an artifact kind, a check pass or fail. `fix` is asking for the

### Call 12

Command:
    sed -n 305,322p scripts/metrics.py; grep -n "def _value" -A12 scripts/metrics.py; grep -n "def _findings_from_text" -A60 scripts/sdlc.py | head -90; grep -n "^FINDING_BY\|^FINDINGS\b\|^FINDINGS =\|^FINDING_RANKS\|^FINDING_PASSES\|^FINDING_DISP\|FINDING_[A-Z]* = " scripts/sdlc.py
Exit: 0
Output:
    2651-                f"Disposition must be one of {'|'.join(DISPOSITIONS)}, got {disposition!r}"
    2652-            )
    2653-        elif disposition in DISMISSALS and not fields.get("Reason"):
    2654-            wrong.append(f"`{disposition}` with no `Reason:` line")
    2655-        elif disposition == "fix" and not fields.get("Fix"):
    2656-            wrong.append("`fix` with no `Fix:` line saying the change")
    2657-        elif disposition == "fix" and rank == "pre-existing":
    2658-            wrong.append("a pre-existing finding is filed as a bug, never `fix`")
    2659-        if "By" in fields and fields["By"] not in FINDING_BY:
    2660-            wrong.append(f"By must be one of {'|'.join(FINDING_BY)}, got {fields['By']!r}")
    2661-        if wrong:
    2662-            problems += [f"{FINDINGS}: {ident}: {w}" for w in wrong]
    2663-            continue
    2664-        entries.append(
    2473:FINDINGS = "findings.md"
    2474:FINDING_RE = re.compile(r"^##\s+F(\d+)\.\s*\[([^\]]+)\]\s*\[([^\]]+)\]\s*(.+)$")
    2475:FINDING_RANKS = {"important": "important", "nit": "nit", "pre-existing": "preexisting"}
    2476:FINDING_PASSES = ("correctness", "contract", "cost", "context")
    2482:FINDING_KEYS = ("Evidence", "Class", "Disposition", "Reason", "By", "Fix")
    2506:FINDING_BY = ("fresh", *SHIP_PASSES, *AGENT_ROLES)

### Call 13

Command:
    sed -n 2664,2685p scripts/sdlc.py; sed -n 2473,2510p scripts/sdlc.py; grep -n "def severities" -A25 scripts/sdlc.py; grep -n "Sdlc-Findings\|\"findings\"\]\|rec\[\"findings\"\]\|\"findings\":" scripts/sdlc.py | head -20
Exit: 0
Stages: 0 0
Output:
    2977-            elif bullet is not None and line.startswith("  "):
    2978-                bullet += " " + line.strip()
    2979-            elif bullet is not None:
    2980-                break
    2981-            elif inside and (m := SEVERITY_RE.match(line)):
    2982-                bullet = m.group(1)
    2983-        words = re.findall(r"`([^`]+)`", bullet or "")
    2984-        if words:
    2985-            return words
    2986-    return []
    2987-
    2472:# refuses while one is still `open`; the `Sdlc-Findings` trailer is counted from the file.
    2511:    never a factory agent's: the ones the `Sdlc-Findings` trailer and `findings`' counts are of,
    2674:    """The `Sdlc-Findings` line for a change's findings: the count by rank and by pass, as ship
    2701:    return "Sdlc-Findings: " + " ".join(words)
    4902:    left (`agents`), and the `Sdlc-Findings` line ship's commit carries."""
    4925:    `open`, their counts and the `Sdlc-Findings` line, so ship never counts by hand. Exits 1 on a
    10838:        rec["metrics"] = rec["findings"] = rec["landed"] = None
    10843:            rec["findings"] = (own or {}).get("findings")
    15615:        "findings": _findings_report(path),

### Call 14

Command:
    sed -n 2686,2702p scripts/sdlc.py; sed -n 10790,10870p scripts/sdlc.py
Exit: 0
Output:
                    "close_sha": close_sha,
                    "close_date": close_date,
                    "close_at": close_at,
                    "measured_at": measured_at,
                }
            )
        return found


    # The fields `closed_changes()` reads of each commit on the walk; with `read`, `_walk()` adds the
    # full id, the full parents and the body after them.
    WALK_FORMAT = "%h%x00%p%x00%cs%x00%cI%x00%aI%x00%s"


    def _walk(home: Path, span: str, read: bool) -> tuple[list[tuple], dict[str, str]]:
        """The base branch's first-parent line over `span`, oldest first: each commit's `%h`, `%p`,
        `%cs`, `%cI`, `%aI` and `%s`, its full id and its full parents as a list; and with `read`,
        every commit's body by its full id, stripped as `_git()` strips one. Without `read`, the one
        `log` the walk always ran, by line; with it, one `log -z`, each field and each commit ended
        by NUL, which no body can hold."""

### Call 15

Command:
    grep -n "Sdlc-Fixes" scripts/*.py | head -20; grep -n "def _change_record" -A50 scripts/sdlc.py | grep -n "fixes\|rec\[\|rec = {" | head -30
Exit: 0
Stages: 0 0 0
Output:
    9:10759-    rec.update(serves=None, moves=[], reworks=[], fixes=[], origin=None, proposed=[])
    17:10767-        rec["problems"].append(f"{name}: its commit {sha} has no readable intent.md")
    19:10769-    rec["tier"] = post.get("tier")
    20:10770-    rec["impact"] = run_records.impact_now(str(post.get("impact") or ""))
    21:10771-    rec["created"] = str(post.get("created") or "")
    22:10772-    rec["ideas"] = intent_ideas(text or "")
    23:10773-    rec["idea"] = (rec["ideas"] or [""])[0]
    24:10774-    rec["reworks"] = reworks(text or "")
    25:10775-    rec["fixes"] = frontmatter_list(text or "", "fixes") or []
    26:10776-    rec["proposed"] = frontmatter_list(text or "", "proposed") or []
    29:10779-    rec["origin"] = origin[0] if len(origin) == 1 and origin[0] in ORIGINS else None
    32:10782-            rec["title"] = TITLE_ID_RE.sub("", line[2:].strip())
    34:10784-    rec["problem"] = first_paragraph(post.content or "", "Problem")
    35:10785-    rec["serves"] = serves_of(text or "")
    36:10786-    rec["moves"] = [
    42:10792-        rec["dropped_at"] = (frontmatter_list(text, "dropped_at") or [""])[0] or "unknown"
    43:10793-        rec["reason"] = first_paragraph(post.content or "", DROPPED)
    45:10795-    if rec["impact"] not in IMPACTS:
    46:10796-        rec["problems"].append(
    47:10797-            f"{name}: impact must be one of {'|'.join(IMPACTS)}, got {rec['impact']!r} in {sha}"

### Call 16

Command:
    sed -n 825,900p scripts/closing.py; sed -n 6815,6862p scripts/retro.py; sed -n 7280,7300p scripts/retro.py
Exit: 0
Output:
        return {"caught": caught, "reviewed": reviewed}


    def _bug_paths(raw: object) -> list[str] | None:
        """A bug's paths, from the register (a list) or an `Sdlc-Fixes` line's `paths=` (text, or
        `unknown`); None when nobody recorded them, as on a line written before the key."""
        if isinstance(raw, list):
            return raw or None
        if not isinstance(raw, str) or raw in ("", "unknown"):
            return None
        return [p for p in raw.split(",") if p]


    def _on_paths(evidence: str, paths: list[str] | None) -> bool | None:
        """Whether a finding's `Evidence:` path is one of an escaped bug's paths, under one, or holds
        one; None when the bug's paths are unknown."""
        if paths is None:
            return None
        where = (evidence.split() or [""])[0].split(":", 1)[0].strip("`").rstrip("/")
        for p in paths:

### Call 17

Command:
    sed -n 1,200p tests/test_change_records.py
Exit: 0
Output:
                             a["waited"], a["scope"], a["remote"], a["source"]))  # fmt: skip
        assert got == want
        parsed = records.parse_costs(COSTS.encode())
        last = records.session_lasts(parsed["rows"])
        sessions = _rows(
            conn, "select change, session, role, model, round, usd, ms, ended from session"
        )
        assert sessions == [
            (
                "001-reopen-drafts",
                s,
                r["role"],
                r["model"],
                r["round"],
                r.get("cost_usd"),
                r.get("duration_ms"),
                r.get("ended"),
            )
            for s, r in last.items()
        ]

### Call 18

Command:
    grep -n "^def \|^@pytest\|^# ---" tests/test_change_records.py; sed -n 380,560p tests/test_change_records.py
Exit: 0
Output:
    # ---------------------------------------------------------------- the failures (R10, R11, R15)


    def _failing_history(tmp_path: Path) -> Path:
        """Two failed attempts: 001's names `test_a`, 002's later one `test_a` and `test_b`, on a
        change whose `Close` records what it ran on; `test_c` never fails."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", _red("FAILED tests/test_drafts.py::test_a - boom"),
               closed="2026-10-02")  # fmt: skip
        _close(
            root,
            "002-draft-titles",
            _red("FAILED tests/test_drafts.py::test_a", "FAILED tests/test_drafts.py::test_b"),
            closed="2026-10-05",
            trailers=("Sdlc-Mode: factory", "Sdlc-Runtime: claude=2.1.0 models=opus plugin=1.2.0"),
        )
        _close(root, "003-keep-one-draft", {"build/gate.md": _gate(("PASS", 3.0, ()))},
               closed="2026-10-06")  # fmt: skip
        junit = _junit(tmp_path / "junit.xml", [
            ("tests.test_drafts", "test_a", 9.0), ("tests.test_drafts", "test_b", 5.0),

### Call 19

Command:
    sed -n 309,380p tests/test_change_records.py; sed -n 560,835p tests/test_change_records.py
Exit: 0
Output:
        assert code == 0, out
        assert out["rows"] == [["host-1:1", "host-1", "2", "factory", None, None, "2.1.0",
                                "claude-sonnet-4-5,opus", "1.2.0"]], out["rows"]  # fmt: skip
        closed = _records(root, capsys, "select close_at from change")[1]["rows"][0][0]
        assert closed == _git(host, "log", "-1", "--format=%cI"), closed
        code, out = _records(root, capsys, "select change, kind, n, attempt, verdict, exit, seconds, "
                             "scope, record from gate_attempt order by id")  # fmt: skip
        assert out["rows"] == [["host-1:1", "round", 1, 1, "FAIL", "1", 7.0, "full", None],
                               ["host-1:1", "round", 1, 2, "PASS", "0", 8.0, "full", None]]  # fmt: skip
        assert (out["tables"]["failed_line"], out["tables"]["failed_test"]) == (0, 0)
        assert out["tables"]["session"] == 0
        raw = (root / ".git" / sdlc.retro.RECORDS_FILE).read_bytes()
        commits = [_git(host, "rev-parse", r) for r in ("HEAD", "HEAD^")]
        for secret in (*SECRET, host.name, host.as_posix(), *commits, *(c[:7] for c in commits)):
            assert secret.encode() not in raw, secret
        plain = _repo(tmp_path, "plain")
        (plain / ".sdlc").mkdir()
        (plain / ".sdlc" / "hosts.local").write_text(f"{host.as_posix()}\n", encoding="utf-8")
        code, out = _records(plain, capsys, "select count(*) from change")
        assert code == 0 and out["rows"] == [[0]]

### Call 20

Command:
    sed -n 1480,1600p scripts/retro.py; grep -n "_keep_cases\|def cmd_retro" scripts/retro.py
Exit: 0
Output:
        return (
            len(parts) == 2
            and parts[0] == "build"
            and (rel == hand or sdlc.run_records.gate_kind(parts[1]) is not None)
        )


    def _share(part: int, n: int) -> float | None:
        """`part / n` to two places, or None when there is nothing to divide by."""
        return round(part / n, 2) if n else None


    def _cost_why(c: dict, waste: bool = False) -> str:
        """Why a change's cost (174 R8), or with `waste` its waste (R9), isn't measured: no rows (by
        hand, or a factory run that recorded none), rows from before purposes, or rows with no
    3902:def _keep_cases(home: Path, cases: list[dict] | None, day: date) -> None:
    8564:def cmd_retro(
    8571:    (`_keep_tests()`, 674 R6) and the test cases it read (`_keep_cases()`, 811 R7). It reads
    8588:    _keep_cases(home, cases, date.today())
    9272:def cmd_retro_commit(

### Call 21

Command:
    grep -n "def plugin_version\|def _ledger_dir\|def _own_repo\|def git_memo\|^PLUGIN_ROOT\|^SCRIPTS_DIR\|^GUIDE_DIR\|^ROOT =\|^PLUGIN =" -A8 scripts/sdlc.py | head -80; sed -n 8564,8600p scripts/retro.py
Exit: 0
Output:
            return 0 if parsed else 1
        if insights:
            print(json.dumps(retro_insights(home, cfg), indent=2, ensure_ascii=False))
            return 0 if parsed else 1
        cases: list[dict] = []
        counted = retro(home, cfg, cases=cases)
        _keep_tests(home, counted["tests"]["times"], date.today())
        _keep_cases(home, cases, date.today())
        out = _lean_out(counted, metrics)
        print(json.dumps(out, indent=2, ensure_ascii=False, default=str))
        return 0 if parsed else 1


    # ---------------------------------------------------------------- tune: each key and its figures

    # The keys that decide what a review or a gate checks (561): changing one can change it, which the
    # model judges and the person sees; never a claim that a given edit does.
    GUARDS_REVIEW = frozenset({
        "commands.check", "commands.round_check", "commands.land_rest", "commands.build",
        "commands.build_when", "docs.review", "docs.policy", "docs.context", "docs.reviewed",

### Call 22

Command:
    grep -n "def _discover" -A30 scripts/retro.py | head -40; grep -n "def _inventory" -A15 scripts/retro.py; grep -n "SEVERITY_RE\|def bug_entries" scripts/sdlc.py | head -5; grep -n "Bugs" -A8 guide/process.md | head -20
Exit: 0
Stages: 0 0
Output:
    5384-        for name, _ in _skill_dirs(factory)
    5385-    ]
    5386-    items += [
    5387-        {"kind": "command", "name": f"sdlc.py:{c}", "plugin": "sdlc"}
    5388-        for c in sorted(sdlc.COMMANDS)
    5389-        if cases or c not in OWN_REPO_COMMANDS
    5390-    ]
    5391-    script = sdlc.PLUGIN_DIR / FACTORY_DIR / "scripts" / "factory.py"
    2959:SEVERITY_RE = re.compile(r"^- \*\*severity:\*\*\s*(.*)$")
    2981:            elif inside and (m := SEVERITY_RE.match(line)):
    2989:def bug_entries(root: Path, words: list[str] | None = None) -> tuple[list[dict], list[str]]:
    379:#### Bugs: what's already broken
    380-
    381-A bug is something that shipped and is broken, with a way to see it: a `[bug]` entry in
    382-`.sdlc/work/inbox.md`, filed by `/sdlc:bug` with `Severity:` and `Paths:` lines, and an
    383-`Introduced by: NNN-slug` line once someone confirms which change let it through. A request for
    384-something nobody has built is an idea, and a finding in a diff under review is a nit or Important.
    385-Each is weighed the same way:
    386-
    387-- **severity:** `high`, it loses work, gives a wrong number or stops a stage · `med`, its output

### Call 23

Command:
    python3 -c "
    import sqlite3; c=sqlite3.connect(':memory:'); c.execute('CREATE TABLE finding (change TEXT, id TEXT, rank TEXT, pass TEXT, disposition TEXT, by TEXT, title TEXT)'); c.execute('insert into finding (change, id, by) values (1,2,3)'); print(c.execute('select by, f.by, pass, rank from finding f').fetchall()); print(sqlite3.sqlite_version)"; grep -n "def _minutes" -A4 scripts/metrics.py; grep -n "def names_change" -A10 scripts/sdlc.py; grep -n "^COMPARED" -A3 scripts/retro.py
Exit: 0
Output:
    1322:def _minutes(seconds: float) -> int:
    1323-    return int(round(seconds / 60))
    1324-
    1325-
    1326-def _blank_stage() -> dict:
    1732:def names_change(name: str, ident: str) -> bool:
    1733-    """Whether `ident`, as a human types it, names the change folder or branch `name`: `42`,
    1734-    `042`, `042-slug` and `042-slug` all name `042-slug`."""
    1735-    if ident.isdigit():
    1736-        return _number(name) == int(ident)
    1737-    return name == ident or name.startswith(f"{ident}-")
    1738-
    1739-
    1740-# The last id handed out, as the bare number, in `.sdlc/last-id`. "Last", not "next": the meaning
    1741-# is in the name, so nobody has to guess which side of the off-by-one the file is on. It is
    1742-# committed, so a fresh clone carries on from it, and removing a change's folder from
    1289:COMPARED = (
    1290-    "elapsed", "agent", "response", "away", "blocked", "stops", "required", "prompts",
    1291-    "ship_runs", "reenter", "in", "cache_read", "out",
    1292-)  # fmt: skip

### Call 24

Command:
    grep -rn "_review_at\|_read_hosts(\|read_host(\|_records_conn\|_records_hosts\|_records_host(" scripts tests plugins --include=*.py | grep -v "def " ; grep -n "def frontmatter_list" -A12 scripts/sdlc.py | head -16
Exit: 0
Output:
    scripts/retro.py:7908:        listed = _read_hosts(home)
    scripts/retro.py:9061:    conn = _records_conn(home, cfg, cases)
    scripts/sdlc.py:2606:    (`findings_entries()`) and one read from history (`_review_at()`)."""
    tests/test_retro_hosts.py:314:    got = sdlc.retro.read_host(host)
    tests/test_retro_hosts.py:341:    got = sdlc.retro.read_host(fetched)
    tests/test_retro_hosts.py:360:    got = sdlc.retro.read_host(ahead)
    tests/test_retro.py:189:    "_on_paths", "_review_at", "cmd_retro", "RERANK_KEYS", "register_drift", "cmd_retro_commit",
    2163:def frontmatter_list(text: str, key: str) -> list[str] | None:
    2164-    """The values on a frontmatter line, as written; None when the key is absent. Read as text,
    2165-    not through YAML, which takes a padded id for octal (`012` is 10) and a version for a float
    2166-    (`1.10` is 1.1): the plugin's own keys are ids and names, never numbers."""
    2167-    entry = _frontmatter_entry(text, key)
    2168-    return None if entry is None else entry[1]
    2169-
    2170-
    2171-def depends_on(text: str) -> list[str]:
    2172-    """The ids on an intent's `depends_on:` line: `[003, 012]`, `003`, or a block list."""
    2173-    return frontmatter_list(text, "depends_on") or []
    2174-
    2175-

### Call 25

Command:
    grep -n "def register_backend" -A20 scripts/sdlc.py | head -25; grep -n "RECORDS_CODE\|plugin_version" scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    12398-def register_of(root: Path):
    12399-    """The backend that holds the register of the repo `root` is in, with the four calls
    12400-    `scripts/register_file.py`'s docstring gives: the one place one is chosen. The file, unless
    12401-    the base branch says `issues` with the GitHub tracker; one that says `issues` without it reads
    12402-    nothing and writes nothing (`_Unreadable`)."""
    12403-    backend, why = register_backend(root)
    12404-    if why:
    12405-        return _Unreadable(why)
    12406-    return register_github if backend == "issues" else register_file
    12407-
    12408-
    12409-def leftover_register(root: Path) -> str | None:
    12410-    """With the register on issues, what the base branch's `.sdlc/work/inbox.md` still holds, as
    12411-    one line naming the way on, a move (589 R13); None when it holds no entry (558 R19), as after a
    12412-    move, which removes the file. Never read as the register."""
    1634:def _plugin_version(rec: dict) -> str:
    1697:    version each was closed with (`per_version`, `_plugin_version()`); the waste share and its
    1725:            per_version.setdefault(tier, {}).setdefault(_plugin_version(c["rec"]), []).append(c)
    7173:    """The escape rate by plugin version at close (`_plugin_version()`, `mixed` and `unrecorded`
    7195:        version = _plugin_version(rec)

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_change_records.py")
    s = p.read_text()
    old = '''    title: str | None = None,
        tier: bool = True,
    ) -> None:
        """A change's own commit holding its folder's `files`, then its `Close` removing it; with
        `tier` false, its intent records no tier."""
        nid, slug = name.split("-", 1)
        folder = root / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        text = INTENT.format(id=nid, slug=slug, title=title or slug.replace("-", " "))
        text = text if tier else text.replace("tier: 2\\n", "", 1)
    '''
    new = '''    title: str | None = None,
        tier: bool = True,
        own: tuple[str, ...] = (),
        fixes: tuple[str, ...] = (),
    ) -> None:
        """A change's own commit holding its folder's `files`, then its `Close` removing it; with
        `tier` false, its intent records no tier. `own` are trailers on the change's own commit, and
        `fixes` the ids on its intent's `fixes:`."""
        nid, slug = name.split("-", 1)
        folder = root / ".sdlc" / "work" / name
        folder.mkdir(parents=True)
        text = INTENT.format(id=nid, slug=slug, title=title or slug.replace("-", " "))
        text = text if tier else text.replace("tier: 2\\n", "", 1)
        if fixes:
            text = text.replace("idea:\\n", f"idea:\\nfixes: [{', '.join(fixes)}]\\n", 1)
    '''
    assert old in s
    s = s.replace(old, new)
    old2 = '''    _git(root, "commit", "-q", "-m", f"ship {name}", when=when)'''
    new2 = '''    mine = ["-m", "\\n".join(own)] if own else []
        _git(root, "commit", "-q", "-m", f"ship {name}", *mine, when=when)'''
    assert old2 in s
    s = s.replace(old2, new2)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    cat >> tests/test_change_records.py <<'EOF'


    # ---------------------------------------------------------------- 812: the tables any repo fills

    STAGE_SQL = (
        "select change, stage, elapsed, agent, response, away, blocked, gate, question, extra, stops, "
        "prompts, words, tokens_in, tokens_cache_create, tokens_cache_read, tokens_out from stage "
        "order by change, stage"
    )
    BUILD_STAGE = (
        "Sdlc-Stage: build segments=2 elapsed=30 agent=20 response=5 response_median=2 away=3 "
        "blocked=1 gate=1 question=2 extra=1 prompts=4 reply=approve checks=1 checks_failed=0 "
        "edits=code:3 words=12 in=100 cache_create=200 cache_read=300 out=40"
    )
    SHIP_STAGE = (
        "Sdlc-Stage: ship segments=1 elapsed=7 agent=4 response=1 response_median=1 away=0 blocked=0 "
        "gate=1 question=0 extra=0 prompts=0 reply=approve checks=0 checks_failed=0 edits=- words=3 "
        "in=10 cache_create=0 cache_read=50 out=8"
    )
    # A line from before `words`, `prompts`, `extra` and the cache tokens, with `permission=` instead.
    OLD_STAGE = (
        "Sdlc-Stage: build segments=1 elapsed=30 agent=20 response=5 away=3 blocked=1 gate=1 "
        "question=0 permission=2 reply=approve in=100 out=40"
    )
    FINDINGS_MD = """\
    # Findings

    ## F1. [important] [correctness] Drafts lose their title

    Evidence: scripts/drafts.py:10
    Class: lost-write
    Disposition: fixed
    By: code

    ## F2. [nit] [context] A stale comment

    Evidence: README.md:3
    Class: stale-doc
    Disposition: wrong
    Reason: it is current

    ## F3. [bogus] [correctness] A section that does not parse

    Evidence: scripts/drafts.py:1
    Class: other
    Disposition: fixed
    """
    FINDINGS_LINE = (
        "Sdlc-Findings: important=0 nit=1 preexisting=0 correctness=0 contract=0 cost=0 context=1 "
        "fixed=0 recorded=0 wrong=context:1 intentional=0 minor=0 fresh=0 fresh_wrong=0 agents=1 "
        "passes=0 passes_wrong=0"
    )
    # A trailer from before `fresh`, `agents` and the dispositions.
    OLD_FINDINGS_LINE = (
        "Sdlc-Findings: important=2 nit=1 preexisting=0 correctness=2 contract=0 cost=1 context=0"
    )
    REVIEW_SQL = (
        "select change, state, important, nit, preexisting, fresh, fresh_wrong, agents from review "
        "order by change"
    )
    FINDING_SQL = (
        "select change, id, rank, pass, disposition, by, title, class, evidence, reason from finding "
        "order by change, id"
    )
    FIXED_SQL = (
        "select change, bug, severity, reported, paths, introduced_by, introducer from fixed_bug "
        "order by change, bug"
    )


    def test_each_stage_line_is_a_row_of_what_the_reader_gives(tmp_path: Path, capsys) -> None:
        """812 R1: each `Sdlc-Stage` line on a hand-built change's `Close` is one `stage` row, its
        values `parse_trailers()`' `stages` unchanged, and `stops` the gate, question and extra."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", trailers=("Sdlc-Mode: manual", BUILD_STAGE, SHIP_STAGE))
        code, out = _records(root, capsys, STAGE_SQL)
        assert code == 0, out
        assert out["rows"] == [
            ["001-reopen-drafts", "build", 30, 20, 5, 3, 1, 1, 2, 1, 4, 4, 12, 100, 200, 300, 40],
            ["001-reopen-drafts", "ship", 7, 4, 1, 0, 0, 1, 0, 0, 1, 0, 3, 10, 0, 50, 8],
        ], out["rows"]
        read = sdlc.metrics.parse_trailers(BUILD_STAGE)["stages"]["build"]
        assert out["rows"][0][2:7] == [read[k] for k in ("elapsed", "agent", "response", "away",
                                                          "blocked")]  # fmt: skip
        assert out["rows"][0][-4:] == [read[k] for k in ("in", "cache_create", "cache_read", "out")]


    def test_an_older_stage_line_leaves_what_it_lacks_null(tmp_path: Path, capsys) -> None:
        """812 R1: a line from before `words`, `prompts`, `extra` and the cache tokens gives null for
        each, never 0, and a null `stops`, since one of its three is unknown; `permission=` is never
        read as `prompts`."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", trailers=(OLD_STAGE,))
        code, out = _records(root, capsys, STAGE_SQL)
        assert code == 0, out
        assert out["rows"] == [
            ["001-reopen-drafts", "build", 30, 20, 5, 3, 1, 1, 0, None, None, None, None, 100, None,
             None, 40],
        ], out["rows"]  # fmt: skip


    def test_one_rule_counts_a_stage_s_stops() -> None:
        """812 R1: `metrics.stops()` is gate + question + extra, None when any is unknown, and the
        total `summarize()` gives is its sum over the stages."""
        assert sdlc.metrics.stops({"gate": 1, "question": 2, "extra": 3}) == 6
        assert sdlc.metrics.stops({"gate": 1, "question": 2}) is None
        assert sdlc.metrics.stops({"gate": 1, "question": True, "extra": 0}) is None


    def _reviewed(root: Path) -> None:
        """001 with `findings.md` and the trailer, 002 with an old trailer alone, 003 with neither."""
        _close(root, "001-reopen-drafts", {"findings.md": FINDINGS_MD}, own=(FINDINGS_LINE,))
        _close(root, "002-draft-titles", own=(OLD_FINDINGS_LINE,))
        _close(root, "003-keep-one-draft")


    def test_each_change_s_review_is_a_row_in_its_state(tmp_path: Path, capsys) -> None:
        """812 R2: one `review` row a change, `file`, `trailer` or `unknown` as `_review_at()` words
        it, with the trailer's counts; null, never 0, where there is no trailer or it lacks the key."""
        root = _repo(tmp_path)
        _reviewed(root)
        code, out = _records(root, capsys, REVIEW_SQL)
        assert code == 0, out
        assert out["rows"] == [
            ["001-reopen-drafts", "file", 0, 1, 0, 0, 0, 1],
            ["002-draft-titles", "trailer", 2, 1, 0, None, None, None],
            ["003-keep-one-draft", "unknown", None, None, None, None, None, None],
        ], out["rows"]


    def test_each_finding_is_a_row_as_the_one_parser_reads_it(tmp_path: Path, capsys, monkeypatch):
        """812 R3: each finding of `findings.md` at the change's own commit is a `finding` row, `by`
        as written (a reviewer's role kept, null for ship's own); a section that doesn't parse gives
        none; and the rows are `_findings_from_text()`'s, so a stand-in for it changes them."""
        root = _repo(tmp_path)
        _reviewed(root)
        code, out = _records(root, capsys, FINDING_SQL)
        assert code == 0, out
        assert out["rows"] == [
            ["001-reopen-drafts", "F1", "important", "correctness", "fixed", "code",
             "Drafts lose their title", "lost-write", "scripts/drafts.py:10", None],
            ["001-reopen-drafts", "F2", "nit", "context", "wrong", None, "A stale comment",
             "stale-doc", "README.md:3", "it is current"],
        ], out["rows"]  # fmt: skip
        stand_in = {"id": "F9", "rank": "nit", "pass": "cost", "title": "stood in", "class": "c",
                    "disposition": "minor", "by": "test", "evidence": "e", "reason": "r"}  # fmt: skip
        monkeypatch.setattr(sdlc, "_findings_from_text", lambda text: ([stand_in], []))
        _close(root, "004-draft-order")
        code, out = _records(root, capsys, "select change, id, by, title from finding")
        assert code == 0 and out["rows"] == [["001-reopen-drafts", "F9", "test", "stood in"]], out


    def _fake_gh(tmp_path: Path, monkeypatch) -> Path:
        """A `gh` first on PATH that leaves a mark when called, and the mark's path."""
        bin_dir = tmp_path / "bin"
        bin_dir.mkdir()
        mark = tmp_path / "gh-called"
        gh = bin_dir / "gh"
        gh.write_text(f"#!/bin/sh\ntouch '{mark.as_posix()}'\nexit 1\n", encoding="utf-8")
        gh.chmod(0o755)
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        return mark


    def test_each_fixed_bug_is_a_row_as_recorded_and_github_is_never_asked(
        tmp_path: Path, capsys, monkeypatch
    ) -> None:
        """812 R4: each bug on the intent's `fixes:` or the `Close` commit's `Sdlc-Fixes:` is one
        `fixed_bug` row, its details as recorded and `unknown` null, one with no line all null, and
        `introducer` the closed change `introduced_by` names, or null; with the register on issues,
        building it never calls `gh`."""
        mark = _fake_gh(tmp_path, monkeypatch)
        root = _repo(tmp_path)
        _config(root, '[register]\nbackend = "issues"\n\n[archive]\ntarget = "github"\n')
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "the register on issues")
        _close(root, "001-reopen-drafts")
        _close(
            root, "002-draft-titles", fixes=("2026-09-01-1", "2026-09-02-1"),
            trailers=(
                "Sdlc-Fixes: 2026-09-01-1 severity=high reported=2026-09-01 "
                "introduced_by=001-reopen-drafts paths=scripts/drafts.py,README.md",
                "Sdlc-Fixes: 2026-09-03-1 severity=unknown reported=unknown introduced_by=999-gone "
                "paths=unknown",
            ),
        )  # fmt: skip
        code, out = _records(root, capsys, FIXED_SQL)
        assert code == 0, out
        assert out["rows"] == [
            ["002-draft-titles", "2026-09-01-1", "high", "2026-09-01", "scripts/drafts.py,README.md",
             "001-reopen-drafts", "001-reopen-drafts"],
            ["002-draft-titles", "2026-09-02-1", None, None, None, None, None],
            ["002-draft-titles", "2026-09-03-1", None, None, None, "999-gone", None],
        ], out["rows"]  # fmt: skip
        assert not mark.exists(), "building the file asked GitHub"


    def test_records_answer_in_a_repo_with_no_factory(tmp_path: Path, capsys) -> None:
        """812 R5: a repo with no factory, no remote, no product doc and only changes built by hand
        answers what review found and what got through, and each stage's time, tokens and stops."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", {"findings.md": FINDINGS_MD}, own=(FINDINGS_LINE,),
               trailers=("Sdlc-Mode: manual", BUILD_STAGE, SHIP_STAGE))  # fmt: skip
        _close(
            root, "002-draft-titles", fixes=("2026-09-01-1",),
            trailers=("Sdlc-Mode: manual", SHIP_STAGE,
                      "Sdlc-Fixes: 2026-09-01-1 severity=high reported=2026-09-01 "
                      "introduced_by=001-reopen-drafts paths=scripts/drafts.py"),
        )  # fmt: skip
        assert not (root / ".sdlc" / "factory.toml").exists() and not _git(root, "remote")
        code, out = _records(
            root, capsys,
            "select f.change, f.id, f.rank, f.disposition, b.bug, b.severity from finding f "
            "join fixed_bug b on b.introducer = f.change order by f.id",
        )  # fmt: skip
        assert code == 0, out
        assert out["rows"] == [
            ["001-reopen-drafts", "F1", "important", "fixed", "2026-09-01-1", "high"],
            ["001-reopen-drafts", "F2", "nit", "wrong", "2026-09-01-1", "high"],
        ], out["rows"]
        code, out = _records(
            root, capsys,
            "select stage, count(*), sum(stops), sum(elapsed), sum(tokens_out) from stage "
            "group by stage order by stage",
        )  # fmt: skip
        assert code == 0 and out["rows"] == [["build", 1, 4, 30, 40], ["ship", 2, 2, 14, 16]], out


    HOST_MARK = "okapi-marker"
    HOST_FINDINGS = f"""\
    # Findings

    ## F1. [important] [correctness] {HOST_MARK} title

    Evidence: {HOST_MARK}/drafts.py:10
    Class: {HOST_MARK}-class
    Disposition: fixed
    By: code

    ## F2. [nit] [context] Another {HOST_MARK}

    Evidence: {HOST_MARK}.md:3
    Class: stale
    Disposition: wrong
    Reason: {HOST_MARK} reason
    """


    def _marked_host(tmp_path: Path, name: str = "ibex-unique-repo") -> Path:
        """A host whose first change's review and second change's fixed bugs carry `HOST_MARK` in
        every text a row could hold."""
        host = _repo(tmp_path, name)
        _close(host, f"001-{HOST_MARK}-slug", {"findings.md": HOST_FINDINGS}, own=(FINDINGS_LINE,),
               trailers=("Sdlc-Mode: manual", BUILD_STAGE), title=HOST_MARK)  # fmt: skip
        _close(
            host, f"002-{HOST_MARK}-fix", fixes=(f"{HOST_MARK}-bug",),
            trailers=(
                f"Sdlc-Fixes: {HOST_MARK}-bug severity=high reported=2026-09-01 "
                f"introduced_by=001-{HOST_MARK}-slug paths={HOST_MARK}/drafts.py",
                f"Sdlc-Fixes: {HOST_MARK}-two severity={HOST_MARK} reported={HOST_MARK} "
                f"introduced_by={HOST_MARK} paths={HOST_MARK}",
            ),
        )  # fmt: skip
        return host


    def _listed(root: Path, *hosts: Path) -> None:
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "hosts.local").write_text(
            "".join(f"{h.as_posix()}\n" for h in hosts), encoding="utf-8"
        )


    def test_another_repo_s_new_rows_hold_counts_and_fixed_words_alone(tmp_path: Path, capsys):
        """812 R6: a listed host's changes get `stage`, `review`, `finding` and `fixed_bug` rows of
        numbers, fixed words, date-shaped days and its own `host-<k>:<n>` labels alone; the marker
        planted in its titles, evidence, classes, reasons, bug ids and paths is in no cell."""
        host = _marked_host(tmp_path)
        root = _own_plugin(tmp_path)
        _listed(root, host)
        code, out = _records(root, capsys, "select change, stage, elapsed, gate, stops, tokens_in "
                             "from stage")  # fmt: skip
        assert code == 0 and out["rows"] == [["host-1:1", "build", 30, 1, 4, 100]], out
        rows = _records(root, capsys, REVIEW_SQL)[1]["rows"]
        assert rows == [["host-1:1", "file", 0, 1, 0, 0, 0, 1],
                        ["host-1:2", "unknown", None, None, None, None, None, None]], rows  # fmt: skip
        rows = _records(root, capsys, FINDING_SQL.replace("order by change, id", "order by rank"))[1]
        assert rows["rows"] == [
            ["host-1:1", None, "important", "correctness", "fixed", "code", None, None, None, None],
            ["host-1:1", None, "nit", "context", "wrong", None, None, None, None, None],
        ], rows
        rows = _records(root, capsys, FIXED_SQL.replace("bug", "severity desc"))[1]["rows"]
        assert sorted(rows, key=str) == sorted([
            ["host-1:2", None, "high", "2026-09-01", None, None, "host-1:1"],
            ["host-1:2", None, None, None, None, None, None],
        ], key=str), rows  # fmt: skip
        conn = cr.open_read_only(root / ".git" / sdlc.retro.RECORDS_FILE)
        try:
            for table in cr.TABLES:
                for row in conn.execute(f"select * from {table}"):
                    assert not any(HOST_MARK in str(cell) for cell in row), (table, row)
        finally:
            conn.close()
        assert HOST_MARK.encode() not in (root / ".git" / sdlc.retro.RECORDS_FILE).read_bytes()


    # ---------------------------------------------------------------- 812: the file is reused


    def test_the_file_keeps_the_key_it_was_built_from(tmp_path: Path, capsys) -> None:
        """812 R7: a one-row `built` table holds the SHA-256 `_records_key()` works out; `built` is
        in neither `TABLES`, `--schema` nor the printed `tables`."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        code, out = _records(root, capsys, "select key from built")
        assert code == 0 and len(out["rows"]) == 1, out
        key = out["rows"][0][0]
        assert len(key) == 64 and int(key, 16) >= 0
        assert key == sdlc.retro._records_key(root, sdlc.load_config(root)[0], None)
        assert "built" not in cr.TABLES and "built" not in cr.schema()
        assert "built" not in out["tables"]


    def _rebuilt(root: Path, capsys, sql: str = "select count(*) from change") -> tuple[bool, list]:
        code, out = _records(root, capsys, sql)
        assert code == 0, out
        return out["rebuilt"], out["rows"]


    def test_a_second_query_reuses_the_file(tmp_path: Path, capsys, monkeypatch) -> None:
        """812 R8: with nothing changed, the second query runs on the file as it is, `rebuilt` false,
        and never builds."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        assert _rebuilt(root, capsys) == (True, [[1]])

        def broken(*args, **kwargs):
            raise AssertionError("rebuilt")

        monkeypatch.setattr(cr, "build", broken)
        assert _rebuilt(root, capsys) == (False, [[1]])


    def _reuses(root: Path, capsys, sql: str = "select count(*) from change") -> list:
        """The rows after a first query rebuilt and a second reused the file."""
        assert _rebuilt(root, capsys, sql)[0] is True
        again, rows = _rebuilt(root, capsys, sql)
        assert again is False
        return rows


    def test_a_commit_on_the_base_branch_rebuilds(tmp_path: Path, capsys) -> None:
        """812 R9: the base branch's commit."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        assert _reuses(root, capsys) == [[1]]
        _close(root, "002-draft-titles")
        assert _rebuilt(root, capsys) == (True, [[2]])


    def test_a_commit_on_a_listed_host_rebuilds(tmp_path: Path, capsys) -> None:
        """812 R9: a listed host's base branch's commit."""
        host = _repo(tmp_path, "ibex-unique-repo")
        _close(host, "001-reopen-drafts")
        root = _own_plugin(tmp_path)
        _listed(root, host)
        assert _reuses(root, capsys) == [[1]]
        _close(host, "002-draft-titles")
        assert _rebuilt(root, capsys) == (True, [[2]])


    def test_other_kept_test_names_rebuild(tmp_path: Path, capsys) -> None:
        """812 R9: `TEST_CASES` rewritten with another case."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", _red("FAILED tests/test_drafts.py::test_a - boom"))
        other = [{"test": "tests.test_drafts::test_b", "file": "tests/test_drafts.py"}]
        sdlc.retro._keep_cases(root, other, date.today())
        sql = "select test from failed_test"
        assert _reuses(root, capsys, sql) == []
        named = [{"test": "tests.test_drafts::test_a", "file": "tests/test_drafts.py"}]
        sdlc.retro._keep_cases(root, named, date.today())
        assert _rebuilt(root, capsys, sql) == (True, [["tests.test_drafts::test_a"]])


    def test_another_plugin_version_rebuilds(tmp_path: Path, capsys, monkeypatch) -> None:
        """812 R9: `plugin_version()`."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        assert _reuses(root, capsys) == [[1]]
        monkeypatch.setattr(sdlc, "plugin_version", lambda: "0.0.1")
        assert _rebuilt(root, capsys) == (True, [[1]])


    def test_a_changed_setting_rebuilds(tmp_path: Path, capsys) -> None:
        """812 R9: a `[retro] guards` entry added to the config."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        assert _reuses(root, capsys) == [[1]]
        _config(root, '[retro]\nguards = ["tests.test_drafts::test_a"]\n')
        assert _rebuilt(root, capsys) == (True, [[1]])


    def test_changed_records_code_rebuilds(tmp_path: Path, capsys, monkeypatch) -> None:
        """812 R9: a file edited under `RECORDS_CODE`."""
        code = tmp_path / "scripts"
        (code / "trackers").mkdir(parents=True)
        (code / "records.py").write_text("one = 1\n", encoding="utf-8")
        (code / "trackers" / "a.py").write_text("two = 2\n", encoding="utf-8")
        monkeypatch.setattr(sdlc.retro, "RECORDS_CODE", code)
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        assert _reuses(root, capsys) == [[1]]
        (code / "trackers" / "a.py").write_text("two = 3\n", encoding="utf-8")
        assert _rebuilt(root, capsys) == (True, [[1]])


    def test_a_line_added_to_the_host_list_rebuilds(tmp_path: Path, capsys) -> None:
        """812 R9: a line added to `.sdlc/hosts.local`."""
        first = _repo(tmp_path, "ibex-unique-repo")
        _close(first, "001-reopen-drafts")
        second = _repo(tmp_path, "tahr-unique-repo")
        _close(second, "001-reopen-drafts")
        root = _own_plugin(tmp_path)
        _listed(root, first)
        sql = "select name from change order by name"
        assert _reuses(root, capsys, sql) == [["host-1:1"]]
        _listed(root, first, second)
        assert _rebuilt(root, capsys, sql) == (True, [["host-1:1"], ["host-2:1"]])


    def _always(root: Path, capsys) -> None:
        """Two queries in a row, each rebuilding, and no key to match."""
        assert _rebuilt(root, capsys)[0] is True
        assert _rebuilt(root, capsys)[0] is True
        assert sdlc.retro._records_key(root, sdlc.load_config(root)[0], None) is None


    def test_the_file_811_left_is_rebuilt(tmp_path: Path, capsys) -> None:
        """812 R10: a file with no `built` table."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        path = root / ".git" / sdlc.retro.RECORDS_FILE
        conn = sqlite3.connect(path)
        conn.executescript("".join(f"CREATE TABLE {t} (x);\n" for t in cr.TABLES))
        conn.commit()
        conn.close()
        assert _rebuilt(root, capsys) == (True, [[1]])
        assert _rebuilt(root, capsys) == (False, [[1]])


    def test_a_file_that_isn_t_sqlite_is_rebuilt(tmp_path: Path, capsys) -> None:
        """812 R10: a file that isn't SQLite."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        (root / ".git" / sdlc.retro.RECORDS_FILE).write_bytes(b"not a database\n" * 64)
        assert _rebuilt(root, capsys) == (True, [[1]])


    def test_a_base_branch_that_doesn_t_resolve_always_rebuilds(tmp_path: Path, capsys) -> None:
        """812 R10: a base branch that doesn't resolve."""
        root = _repo(tmp_path)
        _config(root, '[git]\nbase = "gone"\n')
        assert sdlc.load_config(root)[0]["git"]["base"] == "gone"
        _always(root, capsys)


    def test_a_host_that_failed_always_rebuilds(tmp_path: Path, capsys, monkeypatch) -> None:
        """812 R10: a listed host whose state is `failed`."""
        host = _repo(tmp_path, "ibex-unique-repo")
        root = _own_plugin(tmp_path)
        _listed(root, host)
        monkeypatch.setattr(sdlc.retro, "_host_at", lambda path: "failed")
        _always(root, capsys)


    def test_unreadable_records_code_always_rebuilds(tmp_path: Path, capsys, monkeypatch) -> None:
        """812 R10: a `RECORDS_CODE` file that can't be read."""
        code = tmp_path / "scripts"
        code.mkdir()
        (code / "records.py").write_text("one = 1\n", encoding="utf-8")
        (code / "gone.py").symlink_to(code / "nowhere.py")
        monkeypatch.setattr(sdlc.retro, "RECORDS_CODE", code)
        root = _repo(tmp_path)
        _always(root, capsys)


    def test_the_retrospective_and_the_survey_read_the_same_file(tmp_path: Path, capsys, monkeypatch):
        """812 R11: `_failures()` and `_survey_failures()` read the current file, and give what they
        give built in memory with the file unavailable; a second `retro` run doesn't rebuild."""
        root = _failing_history(tmp_path)
        cfg = sdlc.load_config(root)[0]
        assert sdlc.retro.cmd_retro(root) == 0
        capsys.readouterr()
        _, cases = sdlc.retro._kept_cases(root)
        slowest = sdlc.retro._slowest(cases)
        built: list[int] = []
        real = cr.build
        monkeypatch.setattr(cr, "build", lambda *a: built.append(1) or real(*a))

        def surveyed() -> list[dict]:
            files = [{"file": "tests/test_drafts.py"}, {"file": "tests/test_sync.py"}]
            sdlc.retro._survey_failures(root, cfg, files)
            return files

        from_file = (sdlc.retro._failures(root, cfg, cases, slowest), surveyed())
        assert sdlc.retro.cmd_retro(root) == 0
        capsys.readouterr()
        assert built == [], "the file was current"
        assert from_file[0]["rows"] and from_file[1][0]["failures"]["failed"] == 2
        with monkeypatch.context() as m:
            m.setattr(sdlc, "_ledger_dir", lambda home: None)
            in_memory = sdlc.retro._failures(root, cfg, cases, slowest)
        with monkeypatch.context() as m:
            m.setattr(sdlc.retro, "_records_path", lambda home: None)
            assert (in_memory, surveyed()) == from_file
        assert len(built) == 2, "each built in memory"


    FIVE_TABLES = (
        "CREATE TABLE change (name TEXT, host TEXT, sha TEXT, close_sha TEXT, close_at TEXT, "
        "tier TEXT, way TEXT, claude TEXT, models TEXT, plugin TEXT);\n"
        "CREATE TABLE session (change TEXT, session TEXT, role TEXT, model TEXT, round INTEGER, "
        "usd REAL, ms INTEGER, ended TEXT);\n"
        "CREATE TABLE gate_attempt (id INTEGER PRIMARY KEY, change TEXT, record TEXT, kind TEXT, "
        "n INTEGER, attempt INTEGER, verdict TEXT, exit TEXT, seconds REAL, waited REAL, "
        "scope TEXT, remote TEXT, source TEXT);\n"
        "CREATE TABLE failed_line (attempt INTEGER, n INTEGER, text TEXT);\n"
        "CREATE TABLE failed_test (attempt INTEGER, test TEXT, file TEXT);\n"
    )


    def test_811_s_tables_are_kept_byte_for_byte() -> None:
        """812 R12: `--schema` prints 811's five `CREATE`s as they were, then the four new ones."""
        schema = cr.schema()
        assert schema.startswith(FIVE_TABLES), schema
        rest = schema[len(FIVE_TABLES) :].splitlines()
        assert [line.split(" (")[0] for line in rest] == [
            "CREATE TABLE stage", "CREATE TABLE review", "CREATE TABLE finding",
            "CREATE TABLE fixed_bug",
        ]  # fmt: skip
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_change_records.py")
    s = p.read_text()
    s = s.replace('''    """811 R2: `--schema` prints the five `CREATE TABLE` statements."""
        monkeypatch.setattr("sys.argv", ["sdlc.py", "records", "--schema"])
        assert sdlc.main() == 0
        printed = capsys.readouterr().out
        assert printed == cr.schema() and printed.count("CREATE TABLE") == 5''', '''    """811 R2, 812 R12: `--schema` prints the nine `CREATE TABLE` statements."""
        monkeypatch.setattr("sys.argv", ["sdlc.py", "records", "--schema"])
        assert sdlc.main() == 0
        printed = capsys.readouterr().out
        assert printed == cr.schema() and printed.count("CREATE TABLE") == 9''')
    p.write_text(s)
    EOF
    grep -n "count(\"CREATE TABLE\")" tests/test_change_records.py
Exit: 0
Output:
    151:    assert schema.count("CREATE TABLE") == 5
    483:    assert printed == cr.schema() and printed.count("CREATE TABLE") == 9

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_change_records.py")
    s = p.read_text()
    old = '''        "failed_test": ["attempt", "test", "file"],
        }  # fmt: skip
        for table, columns in want.items():
            got = [r[1] for r in conn.execute(f"PRAGMA table_info({table})")]
            assert got == columns, (table, got)
        schema = cr.schema()
        assert schema.count("CREATE TABLE") == 5'''
    new = '''        "failed_test": ["attempt", "test", "file"],
            "stage": ["change", "stage", "elapsed", "agent", "response", "away", "blocked", "gate",
                      "question", "extra", "stops", "prompts", "words", "tokens_in",
                      "tokens_cache_create", "tokens_cache_read", "tokens_out"],
            "review": ["change", "state", "important", "nit", "preexisting", "fresh", "fresh_wrong",
                       "agents"],
            "finding": ["change", "id", "rank", "pass", "disposition", "by", "title", "class",
                        "evidence", "reason"],
            "fixed_bug": ["change", "bug", "severity", "reported", "paths", "introduced_by",
                          "introducer"],
        }  # fmt: skip
        for table, columns in want.items():
            got = [r[1] for r in conn.execute(f"PRAGMA table_info({table})")]
            assert got == columns, (table, got)
        schema = cr.schema()
        assert schema.count("CREATE TABLE") == 9'''
    assert old in s
    s = s.replace(old, new)
    s = s.replace('''    """811 R2: the five tables with the Design's columns; `--schema`'s text is their `CREATE`s."""''',
     '''    """811 R2, 812 R1-R4: the nine tables with the Design's columns; `--schema`'s text is their
        `CREATE`s."""''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_change_records.py -n 4 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_change_records.py::test_the_file_keeps_the_key_it_was_built_from
    FAILED tests/test_change_records.py::test_a_commit_on_the_base_branch_rebuilds
    FAILED tests/test_change_records.py::test_each_change_s_review_is_a_row_in_its_state
    FAILED tests/test_change_records.py::test_other_kept_test_names_rebuild - Key...
    FAILED tests/test_change_records.py::test_a_changed_setting_rebuilds - KeyErr...
    FAILED tests/test_change_records.py::test_changed_records_code_rebuilds - Att...
    FAILED tests/test_change_records.py::test_another_repo_s_new_rows_hold_counts_and_fixed_words_alone
    FAILED tests/test_change_records.py::test_a_second_query_reuses_the_file - Ke...
    FAILED tests/test_change_records.py::test_a_file_that_isn_t_sqlite_is_rebuilt
    FAILED tests/test_change_records.py::test_a_commit_on_a_listed_host_rebuilds
    FAILED tests/test_change_records.py::test_a_base_branch_that_doesn_t_resolve_always_rebuilds
    FAILED tests/test_change_records.py::test_a_host_that_failed_always_rebuilds
    FAILED tests/test_change_records.py::test_another_plugin_version_rebuilds - K...
    FAILED tests/test_change_records.py::test_unreadable_records_code_always_rebuilds
    FAILED tests/test_change_records.py::test_each_stage_line_is_a_row_of_what_the_reader_gives
    FAILED tests/test_change_records.py::test_a_line_added_to_the_host_list_rebuilds
    FAILED tests/test_change_records.py::test_the_file_811_left_is_rebuilt - KeyE...
    FAILED tests/test_change_records.py::test_the_retrospective_and_the_survey_read_the_same_file
    FAILED tests/test_change_records.py::test_811_s_tables_are_kept_byte_for_byte
    26 failed, 27 passed in 15.39s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py")
    s = p.read_text()
    old = '''        "stops": sum(s["gate"] + s["question"] + s["extra"] for s in stages.values()),'''
    new = '''        "stops": sum(stops(s) for s in stages.values()),'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = '''def summarize('''
    new = '''STOP_KINDS = ("gate", "question", "extra")


    def stops(stage: dict) -> int | None:
        """A stage's stops: its gates, questions and extra stops, the one rule `summarize()`'s total
        and the change records' `stage` rows (812 R1) share; None when any of the three is not a
        number, as on a `Sdlc-Stage` line from before `extra`."""
        counts = [stage.get(k) for k in STOP_KINDS]
        if any(not isinstance(v, int | float) or isinstance(v, bool) for v in counts):
            return None
        return sum(counts)


    def summarize('''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 1,20p scripts/metrics.py
Exit: 0
Output:
    """What a change cost, from this repo's Claude Code session transcripts: its timeline, read once at
    close and written as `Sdlc-*` trailers on the `Close` commit, where history keeps it.

    Loaded by path from `sdlc.py`, like the trackers: `uv run --script` and the tests put different
    directories on sys.path. Pure functions only, and no import of `sdlc.py`.

    The contract the follow-ups extend, never redefine:

        read_events(dirs, branch, ident, check_cmd, roles=None, models=None) -> [event]   numbers
        summarize(events, dep_closes, cfg, way, tier) -> summary   stages, clocks, stops, tokens
        trailers(summary)                             -> [line]    `Sdlc-Key: name k=v k=v`
        parse_trailers(body)                          -> dict | None

    Rework within a change, read from the same events and summary, written on lines of its own:

        rework(events, summary, factory, final, tier) -> dict      `Sdlc-Rework`, `Sdlc-Review`
        happy(events, summary, factory, tier, done)   -> dict      `Sdlc-Happy`
        spike(events, summary, seeded=None)           -> dict | None   `Sdlc-Spike`
        in_change_trailers(done, first_time, spiked)  -> [line]

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/change_records.py")
    s = p.read_text()
    old = '''    "failed_test": ("attempt INTEGER", "test TEXT", "file TEXT"),
    }  # fmt: skip
    CHANGE_COLUMNS = tuple(c.split()[0] for c in TABLES["change"])
    ATTEMPT_COLUMNS = tuple(c.split()[0] for c in TABLES["gate_attempt"])[2:]
    '''
    new = '''    "failed_test": ("attempt INTEGER", "test TEXT", "file TEXT"),
        # 812: each stage a `Close` commit measured, each change's review, each finding its
        # `findings.md` held and each bug it fixed: what closing any change writes.
        "stage": ("change TEXT", "stage TEXT", "elapsed INTEGER", "agent INTEGER", "response INTEGER",
                  "away INTEGER", "blocked INTEGER", "gate INTEGER", "question INTEGER",
                  "extra INTEGER", "stops INTEGER", "prompts INTEGER", "words INTEGER",
                  "tokens_in INTEGER", "tokens_cache_create INTEGER", "tokens_cache_read INTEGER",
                  "tokens_out INTEGER"),
        "review": ("change TEXT", "state TEXT", "important INTEGER", "nit INTEGER",
                   "preexisting INTEGER", "fresh INTEGER", "fresh_wrong INTEGER", "agents INTEGER"),
        "finding": ("change TEXT", "id TEXT", "rank TEXT", "pass TEXT", "disposition TEXT", "by TEXT",
                    "title TEXT", "class TEXT", "evidence TEXT", "reason TEXT"),
        "fixed_bug": ("change TEXT", "bug TEXT", "severity TEXT", "reported TEXT", "paths TEXT",
                      "introduced_by TEXT", "introducer TEXT"),
    }  # fmt: skip
    CHANGE_COLUMNS = tuple(c.split()[0] for c in TABLES["change"])
    ATTEMPT_COLUMNS = tuple(c.split()[0] for c in TABLES["gate_attempt"])[2:]
    # Each `stage` column but the first two, by the field of `parse_trailers()`' `stages` it holds:
    # its own name, or for a token count the short name the trailer writes (`metrics.TOKEN_KEYS`).
    STAGE_FIELDS = {
        c: c.removeprefix("tokens_") for c in (c.split()[0] for c in TABLES["stage"][2:])
    }
    REVIEW_COUNTS = tuple(c.split()[0] for c in TABLES["review"][2:])
    FINDING_COLUMNS = tuple(c.split()[0] for c in TABLES["finding"][1:])
    FIXED_COLUMNS = tuple(c.split()[0] for c in TABLES["fixed_bug"][1:])
    # The key the file was built from (812 R7), outside `TABLES`: never in `--schema` or `tables`.
    BUILT = "CREATE TABLE built (key TEXT)"
    '''
    assert old in s
    s = s.replace(old, new)

    old = '''def build(conn, changes: list[dict], records_of, cases: list[dict] | None, hosts: list[dict],
              records) -> None:  # fmt: skip
        """Fill `conn` with the tables. `changes` are this repo's closed changes, each its
        `CHANGE_COLUMNS` and `rec`, which `records_of(rec)` turns into the `(show, listing)` pair over
        its folder. `cases` are the kept test cases (`{"test", "file", ...}`), None with none, when
        `failed_test` stays empty. `hosts` are other repos' rows, already reduced to numbers and fixed
        words: each `{"change": {...}, "attempts": [...]}`, with no session, line or test rows.
        `records` is `run_records`, whose readers parse every record. Commits nothing."""
        conn.executescript(schema())
        index = _indexed(cases) if cases else None
        for c in changes:
            conn.execute(_insert("change", CHANGE_COLUMNS), [c.get(k) for k in CHANGE_COLUMNS])
    '''
    new = '''def build(conn, changes: list[dict], records_of, cases: list[dict] | None, hosts: list[dict],
              records) -> None:  # fmt: skip
        """Fill `conn` with the tables. `changes` are this repo's closed changes, each its
        `CHANGE_COLUMNS` and `rec`, which `records_of(rec)` turns into the `(show, listing)` pair over
        its folder, and what `reviewed()` reads. `cases` are the kept test cases (`{"test", "file",
        ...}`), None with none, when `failed_test` stays empty. `hosts` are other repos' rows, already
        reduced to numbers and fixed words: each `{"change": {...}, "attempts": [...]}` and
        `reviewed()`'s, with no session, line or test rows. `records` is `run_records`, whose readers
        parse every record. Commits nothing."""
        conn.executescript(schema())
        index = _indexed(cases) if cases else None
        for c in changes:
            conn.execute(_insert("change", CHANGE_COLUMNS), [c.get(k) for k in CHANGE_COLUMNS])
            reviewed(conn, c["name"], c)
    '''
    assert old in s
    s = s.replace(old, new)

    old = '''    for h in hosts:
            row = h["change"]
            conn.execute(_insert("change", CHANGE_COLUMNS), [row.get(k) for k in CHANGE_COLUMNS])
            for a in h["attempts"]:
                _attempt(conn, row["name"], a)
    '''
    new = '''    for h in hosts:
            row = h["change"]
            conn.execute(_insert("change", CHANGE_COLUMNS), [row.get(k) for k in CHANGE_COLUMNS])
            for a in h["attempts"]:
                _attempt(conn, row["name"], a)
            reviewed(conn, row["name"], h)


    def reviewed(conn, change: str, given: dict) -> None:
        """A change's `stage`, `review`, `finding` and `fixed_bug` rows (812 R1-R4), from what
        `given` holds, already read: `stages`, `parse_trailers()`' `stages` with each one's `stops`;
        `review`, `_review_at()`'s `state`, `counts` and `findings`; and `fixed`, each fixed bug's
        `FIXED_COLUMNS`. A count that isn't a number, or a text that isn't a string, is null, never
        0; none of them, no rows."""
        for name, fields in (given.get("stages") or {}).items():
            conn.execute(
                _insert("stage", ("change", "stage", *STAGE_FIELDS)),
                [change, name, *(_number(fields.get(f)) for f in STAGE_FIELDS.values())],
            )
        review = given.get("review")
        if review is not None:
            counts = review.get("counts") if isinstance(review.get("counts"), dict) else {}
            conn.execute(
                _insert("review", ("change", "state", *REVIEW_COUNTS)),
                [change, _text(review.get("state")), *(_number(counts.get(k)) for k in REVIEW_COUNTS)],
            )
            conn.executemany(
                _insert("finding", ("change", *FINDING_COLUMNS)),
                [[change, *(_text(f.get(k)) for k in FINDING_COLUMNS)]
                 for f in review.get("findings") or ()],
            )  # fmt: skip
        conn.executemany(
            _insert("fixed_bug", ("change", *FIXED_COLUMNS)),
            [[change, *(_text(f.get(k)) for k in FIXED_COLUMNS)] for f in given.get("fixed") or ()],
        )


    def write_key(conn, key: str | None) -> None:
        """Keep `key`, what the file was built from (812 R7), as `built`'s one row, in the open
        transaction; None where it couldn't be told, which matches nothing."""
        conn.execute(BUILT)
        conn.execute("INSERT INTO built (key) VALUES (?)", [key])


    def read_key(conn) -> str | None:
        """The key the file was built from, or None: a file with no `built` table, as 811 left it,
        or no file SQLite can read."""
        try:
            row = conn.execute("SELECT key FROM built").fetchone()
        except sqlite3.Error:
            return None
        return row[0] if row and isinstance(row[0], str) else None
    '''
    assert old in s
    s = s.replace(old, new)

    old = '''The tables hold nothing git doesn't, and the file is rebuilt whole each time, so deleting it loses
    nothing. A gate record'''
    new = '''Beside the gate records, it fills what closing any change writes (812), each handed in as
    `retro.py` read it: each stage's numbers (`metrics.parse_trailers()`' `stages`, with
    `metrics.stops()`), the review `_review_at()` reads (the `Sdlc-Findings` counts and
    `sdlc._findings_from_text()`'s findings) and each fixed bug, as its `Sdlc-Fixes:` line records it.

    The tables hold nothing git doesn't, and the file is rebuilt whole whenever what it was built from
    changed: the key `retro._records_key()` works out, kept in a `built` table outside `TABLES`
    (`write_key()`, `read_key()`). So deleting it loses nothing. A gate record'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 31

Command:
    uv run --group dev python -c "
    import importlib.util, json
    from pathlib import Path
    spec = importlib.util.spec_from_file_location('s', 'scripts/sdlc.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    cfg = m.load_config(Path('.'))[0]
    def walk(v, p=''):
        if isinstance(v, dict):
            for k, x in v.items(): walk(x, p+'.'+str(k))
        elif isinstance(v, (list, tuple)):
            for x in v: walk(x, p)
        elif not isinstance(v, (str, int, float, bool, type(None))): print(p, type(v))
    walk(cfg); print(len(json.dumps(cfg, sort_keys=True, default=str)))
    "; grep -n "^import hashlib" scripts/retro.py
Exit: 0
Output:
    2905

### Call 32

Command:
    sed -n 6925,6945p scripts/retro.py
Exit: 0
Output:
        # Each `Introduced by:` value's change in history, worked out once however many bugs name it.
        introducers: dict[str, str | None] = {}

        def introducer(by: str) -> str | None:
            if by not in introducers:
                introducers[by] = next((n for n in history if sdlc.names_change(n, by)), None)
            return introducers[by]

        def review(name: str) -> dict:
            """What the change's ship review left, read once."""
            if name not in reviews:
                rec = history.get(name)
                reviews[name] = (
                    _review_at(home, name, rec["sha"], rec.get("findings"))
                    if rec
                    else {"state": "unknown", "counts": None, "findings": [], "problems": []}
                )
            return reviews[name]

        escapes: dict[str, dict] = {}

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old[:80])
        s = s.replace(old, new)

    rep("import functools\nimport importlib.util\n", "import functools\nimport hashlib\nimport importlib.util\n")

    # bugs_retro: the shared introducer and the new _review_at signature
    rep('''    reviews: dict[str, dict] = {}
        # Each `Introduced by:` value's change in history, worked out once however many bugs name it.
        introducers: dict[str, str | None] = {}

        def introducer(by: str) -> str | None:
            if by not in introducers:
                introducers[by] = next((n for n in history if sdlc.names_change(n, by)), None)
            return introducers[by]
    ''', '''    reviews: dict[str, dict] = {}
        introducer = _introducer(list(history))
    ''')
    rep('''                _review_at(home, name, rec["sha"], rec.get("findings"))
                    if rec''', '''                _review_at(_records_at(home, rec)[0], rec.get("findings"))
                    if rec''')
    rep('''def _review_at(home: Path, name: str, sha: str, counts: dict | None) -> dict:
        """What a closed change's ship review left, from its own commit: its findings.md (`file`), only
        the `Sdlc-Findings` counts (`trailer`), or neither (`unknown`, never a clean review)."""
        text = _records_at(home, {"sha": sha, "name": name})[0](sdlc.FINDINGS)
    ''', '''def _introducer(names: list[str]):
        """`introducer(by)`: the first of `names`, closed changes, an `Introduced by:` value names by
        `names_change()`, or None; each value worked out once however many bugs name it. Read by
        `bugs_retro()` and the change records' `fixed_bug` (812 R4)."""
        found: dict[str, str | None] = {}

        def introducer(by: str) -> str | None:
            if by not in found:
                found[by] = next((n for n in names if sdlc.names_change(n, by)), None)
            return found[by]

        return introducer


    # The words `_review_at()` gives a review's `state`.
    REVIEW_STATES = ("file", "trailer", "unknown")


    def _review_at(show, counts: dict | None) -> dict:
        """What a closed change's ship review left, from its own commit, read through `show`
        (`_records_at()`'s): its findings.md (`file`), only the `Sdlc-Findings` counts (`trailer`),
        or neither (`unknown`, never a clean review)."""
        text = show(sdlc.FINDINGS)
    ''')
    rep('''    return {
            "state": "file" if text else "trailer" if counts else "unknown",''', '''    return {
            "state": REVIEW_STATES[0] if text else REVIEW_STATES[1] if counts else REVIEW_STATES[2],''')
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old[:80])
        s = s.replace(old, new)

    rep('''def read_host(path: Path) -> dict | str:
        """One host's records, or the word for why it can't be read (R4, R5): its closed and dropped
        changes on its base branch, its `setup.json` version, the config keys it sets and the files
        under `.sdlc/templates/`, all at the newer of the local base and its remote-tracking ref
        (`_read_at()`, 439), with `at` and `why` saying which. Git reads alone (`log`, `show`,
        `rev-parse`, `rev-list`, `symbolic-ref`, `for-each-ref`): no host command, hook, fetch or
        write. Any failure while reading is `failed`, never raised."""
        if not path.is_dir():
            return "missing"
        try:
            if not _git_dir(path):
                return "not-a-repo"
            checkout = sdlc.main_root(path)
            trunk = sdlc.load_config(checkout)[0]["git"]["base"]
            if not trunk or sdlc._git(checkout, "rev-parse", "--verify", "-q", trunk) is None:
                return "no-base"
            ref, at, why = _read_at(checkout, trunk)
            try:''', '''def _host_at(path: Path) -> dict | str:
        """Where one host is read, or the word for why it can't be (R4, R5): its main `checkout`, its
        base branch `trunk`, the `ref` it is read at (`_read_at()`, 439) with `at` and `why`, and
        `head`, the commit `ref` names. `read_host()`'s first half, and all the change records' key
        reads of a host (812 R7). Git reads alone; any failure is `failed`, never raised."""
        if not path.is_dir():
            return "missing"
        try:
            if not _git_dir(path):
                return "not-a-repo"
            checkout = sdlc.main_root(path)
            trunk = sdlc.load_config(checkout)[0]["git"]["base"]
            if not trunk or sdlc._git(checkout, "rev-parse", "--verify", "-q", trunk) is None:
                return "no-base"
            ref, at, why = _read_at(checkout, trunk)
            head = sdlc._git(checkout, "rev-parse", "--verify", "-q", f"{ref}^{{commit}}")
            if head is None:
                return "failed"
            return {"checkout": checkout, "trunk": trunk, "ref": ref, "at": at, "why": why,
                    "head": head}  # fmt: skip
        except Exception:
            return "failed"


    def read_host(path: Path) -> dict | str:
        """One host's records, or the word for why it can't be read (R4, R5): its closed and dropped
        changes on its base branch, its `setup.json` version, the config keys it sets and the files
        under `.sdlc/templates/`, all at the newer of the local base and its remote-tracking ref
        (`_host_at()`), with `at` and `why` saying which. Git reads alone (`log`, `show`,
        `rev-parse`, `rev-list`, `symbolic-ref`, `for-each-ref`): no host command, hook, fetch or
        write. Any failure while reading is `failed`, never raised."""
        found = _host_at(path)
        if isinstance(found, str):
            return found
        checkout, trunk, ref, at, why = (found[k] for k in ("checkout", "trunk", "ref", "at", "why"))
        try:
            try:''')
    rep('''def _read_hosts(home: Path) -> dict | None:
        """The host list read and each host's state, for `hosts_figures()` and `cmd_hosts()`; None
        when there is no list. Each row is `(path, state, records)`, `state` one of `read`, `own`,
        `repeated` or an `UNREADABLE` word. A listed path a `!` line also excludes has no row and is
        never read (208 R3)."""''', '''def _read_hosts(home: Path, reader=None, discover: bool = True) -> dict | None:
        """The host list read and each host's state, for `hosts_figures()` and `cmd_hosts()`; None
        when there is no list. Each row is `(path, state, records)`, `state` one of `read`, `own`,
        `repeated` or an `UNREADABLE` word. A listed path a `!` line also excludes has no row and is
        never read (208 R3). Each host is read by `reader`, `read_host()` unless given (the change
        records' key gives `_host_at()`, 812 R7), and the unlisted installs found only with
        `discover`."""
        reader = reader or read_host''')
    rep('''        got = read_host(p)
            if isinstance(got, str):''', '''        got = reader(p)
            if isinstance(got, str):''')
    rep('''    unlisted, discovery = _discover(home, known)
        return {"rows": rows,''', '''    unlisted, discovery = _discover(home, known) if discover else (None, "unmeasured")
        return {"rows": rows,''')
    p.write_text(s)
    EOF
    grep -n "^def read_host" -A45 scripts/retro.py | tail -25
Exit: 0
Stages: 0 0
Output:
    7558-            "version": setup.get("version") if isinstance(setup, dict) else None,
    7559-            "keys": _keys_set(checkout, ref) or set(),
    7560-            # `git show <tree>` prints `tree <ref>`, a blank line, then one name a line.
    7561-            "templates": {n for n in listing.splitlines()[2:] if n and not n.endswith("/")},
    7562-        }
    7563-    except Exception:
    7564-        return "failed"
    7565-
    7566-
    7567-def _vocabulary(home: Path) -> dict[str, set[str]]:
    7568-    """The fixed words a host figure may hold (R7), by kind: the plugin's own names, from the code
    7569-    as it is now, the words this section uses, and a gate record's (`GATE_WORDS`, 811 R8)."""
    7570-    items = _inventory(home)
    7571-    names = {
    7572-        kind: {i["name"] for i in items if i["kind"] == kind}
    7573-        for kind in ("skill", "command", "key")
    7574-    }
    7575-    names["template"] = {p.name for p in sdlc.TEMPLATE_DIR.glob("*.md")}
    7576-    names["stage"] = set(sdlc.metrics.STAGES)
    7577-    names["reached"] = set(sdlc.REACHED)

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()

    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, (s.count(old), old[:80])
        s = s.replace(old, new)

    rep('''# The change records as one SQLite file, rebuilt whole from history by each `sdlc.py records` and
    # put in place by `os.replace`, so a run that fails leaves the old one whole (811 R1). In the git
    # common dir, never committed: a write with no WAIT, state like the main lock. Deleting it loses
    # nothing.
    RECORDS_FILE = "sdlc-records.sqlite"
    ''', '''# The change records as one SQLite file, rebuilt whole from history when what it was built from
    # changed (`_records_current()`, 812) and put in place by `os.replace`, so a run that fails leaves
    # the old one whole (811 R1). In the git common dir, never committed: a write with no WAIT, state
    # like the main lock. Deleting it loses nothing.
    RECORDS_FILE = "sdlc-records.sqlite"
    # The running plugin's code the file is built by: every `.py` under it is in the key (812 R7).
    RECORDS_CODE = Path(__file__).resolve().parent
    ''')

    rep('''def _records_hosts(home: Path) -> list[dict]:
        """The other repos' rows (811 R8), in the plugin's own repo with a host list alone, else
        none: each read host's closed changes as `change` rows labelled `host-<k>`, `k` by the list's
        order, each change `host-<k>:<n>`, with its gate attempts' numbers. Each is reduced by
        `_host_safe()`, and every string left outside `_vocabulary()` and `GATE_WORDS` is dropped
        (`_scrub()`) before the labels go on; then its close time and what it ran on, each value
        kept only in its shape (`_shaped()`). No commit id, and no session, line or test row."""
        if not sdlc._own_repo(home):
            return []
        listed = _read_hosts(home)
        if listed is None:
            return []
        vocab = _vocabulary(home)
        words = set().union(*vocab.values())
        out = []
        for k, (_, state, got) in enumerate(listed["rows"], 1):
            if state == "read":
                with sdlc.git_memo():
                    out += _records_host(got, f"host-{k}", vocab, words)
        return out


    def _records_host(got: dict, label: str, vocab: dict, words: set[str]) -> list[dict]:
        """One read host's rows for `_records_hosts()`, labelled `label`."""
        out = []
        ref = _read_at(got["checkout"], got["trunk"])[0]
        records_of = _records_readers(got["checkout"], got["closed"], ref)
        for n, rec in enumerate(got["closed"], 1):''', '''def _guide_severities() -> list[str]:
        """The guide's severity words, never a host's own (812 R6)."""
        return sdlc.severities(sdlc.GUIDE_DIR, {"docs": {"process": None}})


    def _records_words(vocab: dict[str, set[str]]) -> set[str]:
        """The words a host's rows may hold (811 R8, 812 R6): `_vocabulary()`'s, a review's states
        and a finding's ranks, passes, dispositions and `FINDING_BY`, and the guide's severities."""
        return set().union(
            *vocab.values(), REVIEW_STATES, sdlc.FINDING_RANKS.values(), sdlc.FINDING_PASSES,
            sdlc.DISPOSITIONS, sdlc.FINDING_BY, _guide_severities(),
        )  # fmt: skip


    def _records_hosts(home: Path) -> list[dict]:
        """The other repos' rows (811 R8, 812 R6), in the plugin's own repo with a host list alone,
        else none: each read host's closed changes as `change` rows labelled `host-<k>`, `k` by the
        list's order, each change `host-<k>:<n>`, with its gate attempts' numbers, each stage's
        numbers, its review's state and counts, each finding's rank, pass, disposition and `by`, and
        each fixed bug's severity. Each is reduced by `_host_safe()`, and every string left outside
        `_records_words()` is dropped (`_scrub()`) before the labels go on; then its close time, what
        it ran on and each fixed bug's reported day, each value kept only in its shape (`_shaped()`),
        and the bug's introducer as the host's own label. No commit id, and no session, line or test
        row, finding's id or text, bug id, `Introduced by:` or path."""
        if not sdlc._own_repo(home):
            return []
        listed = _read_hosts(home)
        if listed is None:
            return []
        vocab = _vocabulary(home)
        words = _records_words(vocab)
        out = []
        for k, (_, state, got) in enumerate(listed["rows"], 1):
            if state == "read":
                with sdlc.git_memo():
                    out += _records_host(got, f"host-{k}", vocab, words)
        return out


    def _numbers_only(fields: dict) -> dict:
        return {
            k: v for k, v in fields.items()
            if isinstance(v, int | float) and not isinstance(v, bool)
        }  # fmt: skip


    def _records_host(got: dict, label: str, vocab: dict, words: set[str]) -> list[dict]:
        """One read host's rows for `_records_hosts()`, labelled `label`."""
        out = []
        ref = _read_at(got["checkout"], got["trunk"])[0]
        records_of = _records_readers(got["checkout"], got["closed"], ref)
        names = [rec["name"] for rec in got["closed"]]
        introducer = _introducer(names)
        severities = set(_guide_severities())
        kept = set(change_records.STAGE_FIELDS.values())
        for n, rec in enumerate(got["closed"], 1):''')

    rep('''        (row, attempts), _ = _scrub([row, attempts], words)
            ran = _ran_on(rec)
            row["close_at"] = _shaped(rec.get("close_at"), HOST_DATE_RE)
            row["claude"] = _shaped(",".join(sorted(ran["claude"])), HOST_VERSION_RE)
            row["models"] = _shaped(",".join(sorted(ran["models"])), HOST_MODEL_RE)
            row["plugin"] = _shaped(",".join(sorted(ran["plugin"])), HOST_VERSION_RE)
            out.append({"change": row | {"name": f"{label}:{n}", "host": label},
                        "attempts": attempts})  # fmt: skip
        return out
    ''', '''        stages = {
                s: _numbers_only({k: v for k, v in f.items() if k in kept})
                for s, f in _stage_rows(rec).items() if s in sdlc.metrics.STAGES
            }  # fmt: skip
            seen = _review_at(show, rec.get("findings"))
            counts = seen["counts"] if isinstance(seen["counts"], dict) else {}
            review = {
                "state": seen["state"],
                "counts": _numbers_only({k: counts.get(k) for k in change_records.REVIEW_COUNTS}),
                "findings": [
                    {k: f.get(k) for k in ("rank", "pass", "disposition")}
                    | ({"by": f["by"]} if f.get("by") in sdlc.FINDING_BY else {})
                    for f in seen["findings"]
                ],
            }  # fmt: skip
            fixed = _fixed_rows(rec, introducer)
            bugs = [{"severity": f["severity"]} if f["severity"] in severities else {} for f in fixed]
            (row, attempts, stages, review, bugs), _ = _scrub(
                [row, attempts, stages, review, bugs], words
            )
            for bug, f in zip(bugs, fixed, strict=True):
                bug["reported"] = _shaped(f["reported"], HOST_DATE_RE)
                by = f["introducer"]
                bug["introducer"] = f"{label}:{names.index(by) + 1}" if by else None
            ran = _ran_on(rec)
            row["close_at"] = _shaped(rec.get("close_at"), HOST_DATE_RE)
            row["claude"] = _shaped(",".join(sorted(ran["claude"])), HOST_VERSION_RE)
            row["models"] = _shaped(",".join(sorted(ran["models"])), HOST_MODEL_RE)
            row["plugin"] = _shaped(",".join(sorted(ran["plugin"])), HOST_VERSION_RE)
            out.append({"change": row | {"name": f"{label}:{n}", "host": label},
                        "attempts": attempts, "stages": stages, "review": review,
                        "fixed": bugs})  # fmt: skip
        return out


    def _stage_rows(rec: dict) -> dict[str, dict]:
        """A closed change's stages as its `Close` commit's `Sdlc-Stage` lines give them
        (`parse_trailers()`' `stages`), each with its `stops` (`metrics.stops()`, 812 R1)."""
        stages = (rec.get("metrics") or {}).get("stages") or {}
        return {
            name: {**fields, "stops": sdlc.metrics.stops(fields)}
            for name, fields in stages.items() if isinstance(fields, dict)
        }  # fmt: skip


    def _fix_detail(value: object) -> str | None:
        """A fixed bug's detail as its `Sdlc-Fixes:` line records it, as text; None for `unknown` or
        none (812 R4)."""
        if value is None or isinstance(value, bool):
            return None
        text = str(value)
        return None if text in ("", "unknown") else text


    def _fixed_rows(rec: dict, introducer) -> list[dict]:
        """Each bug a closed change fixed (812 R4), each id once, its intent's `fixes:` first, then
        any more its `Close` commit's `Sdlc-Fixes:` lines name: the details as the line records them
        (`_fix_detail()`), all None with no line, and `introducer`, the closed change
        `introduced_by` names (`_introducer()`'s), or None. Never asks GitHub."""
        recorded = (rec.get("metrics") or {}).get("fixes") or {}
        rows = []
        for bug in dict.fromkeys([*(rec.get("fixes") or []), *recorded]):
            fields = recorded.get(bug) if isinstance(recorded.get(bug), dict) else {}
            said = {k: _fix_detail(fields.get(k)) for k in FIX_DETAILS}
            by = said["introduced_by"]
            rows.append({"bug": str(bug), **said, "introducer": introducer(by) if by else None})
        return rows
    ''')

    rep('''def _records_conn(home: Path, cfg: dict, cases: list[dict] | None, conn=None, hosts=()):
        """The change records built into `conn`, an in-memory one unless given (811 R2), over every
        closed change and `cases` as the names."""
        conn = conn if conn is not None else sqlite3.connect(":memory:")
        with sdlc.git_memo():
            changes = _record_changes(home, cfg)
            records_of = _records_readers(home, [c["rec"] for c in changes], cfg["git"]["base"])
            change_records.build(conn, changes, records_of, cases, list(hosts), sdlc.run_records)
        return conn
    ''', '''def _records_conn(home: Path, cfg: dict, cases: list[dict] | None, conn=None, hosts=()):
        """The change records built into `conn`, an in-memory one unless given (811 R2), over every
        closed change and `cases` as the names: each change with its stages, its review at its own
        commit and the bugs it fixed (812 R1-R4)."""
        conn = conn if conn is not None else sqlite3.connect(":memory:")
        with sdlc.git_memo():
            changes = _record_changes(home, cfg)
            records_of = _records_readers(home, [c["rec"] for c in changes], cfg["git"]["base"])
            introducer = _introducer([c["name"] for c in changes])
            for c in changes:
                rec = c["rec"]
                c["stages"] = _stage_rows(rec)
                c["review"] = _review_at(records_of(rec)[0], rec.get("findings"))
                c["fixed"] = _fixed_rows(rec, introducer)
            change_records.build(conn, changes, records_of, cases, list(hosts), sdlc.run_records)
        return conn


    def _code_digest(where: Path) -> str | None:
        """A digest of every `.py` file under `where`, by its path there and its bytes; None when one
        can't be read (812 R7, R10)."""
        digest = hashlib.sha256()
        try:
            for path in sorted(where.rglob("*.py"), key=lambda p: p.relative_to(where).as_posix()):
                digest.update(path.relative_to(where).as_posix().encode("utf-8") + b"\\0")
                digest.update(path.read_bytes() + b"\\0")
        except OSError:
            return None
        return digest.hexdigest()


    def _records_hosts_key(home: Path) -> object:
        """The hosts' part of the key (812 R7): in the plugin's own repo with a host list, the list's
        text, each listed row's state and the commit a read one would be read at (`_host_at()`, no
        history read), and the words host rows are scrubbed to; `{}` elsewhere. None when it can't
        tell: a host `failed`, or the list couldn't be read."""
        if not sdlc._own_repo(home):
            return {}
        try:
            listed = _read_hosts(home, _host_at, discover=False)
            if listed is None:
                return {}
            text = (home / HOSTS_FILE).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return None
        rows = []
        for _, state, got in listed["rows"]:
            if state == "failed":
                return None
            rows.append([state, got["head"] if state == "read" else None])
        return {"list": text, "rows": rows, "words": sorted(_records_words(_vocabulary(home)))}


    def _records_key(home: Path, cfg: dict, cases: list[dict] | None) -> str | None:
        """What the change records are built from, as one SHA-256 (812 R7): the base branch and the
        commit it names, the test names matched by, `plugin_version()`, `RECORDS_CODE`'s digest, the
        resolved config whole and, in the plugin's own repo with a host list, the hosts' part
        (`_records_hosts_key()`). None when any part can't be told, which matches no file."""
        trunk = cfg["git"]["base"]
        head = sdlc._git(home, "rev-parse", "--verify", "-q", f"{trunk}^{{commit}}") if trunk else None
        code = _code_digest(RECORDS_CODE)
        hosts = _records_hosts_key(home)
        if head is None or code is None or hosts is None:
            return None
        parts = {
            "base": [trunk, head],
            "cases": [[c.get("test"), c.get("file")] for c in cases] if cases else None,
            "plugin": sdlc.plugin_version(), "code": code, "config": cfg, "hosts": hosts,
        }  # fmt: skip
        text = json.dumps(parts, sort_keys=True, ensure_ascii=False, default=str)
        return hashlib.sha256(text.encode("utf-8")).hexdigest()


    def _records_path(home: Path) -> Path | None:
        """`RECORDS_FILE` in the git common dir; None outside a repo."""
        where = sdlc._ledger_dir(home)
        return where / RECORDS_FILE if where else None


    def _records_reused(path: Path, key: str | None):
        """The file at `path` opened read-only when it was built from `key` (812 R8), else None: no
        key, no file, no `built` table, or no file SQLite reads (R10)."""
        if key is None or not path.is_file():
            return None
        try:
            conn = change_records.open_read_only(path)
        except sqlite3.Error:
            return None
        if change_records.read_key(conn) == key:
            return conn
        conn.close()
        return None


    def _records_write(home: Path, cfg: dict, cases: list[dict] | None, path: Path, key) -> None:
        """Rebuild the file at `path` whole (811 R1), hosts included, with `key` in the same
        transaction as the rows, into a temporary name of this process put in place by
        `os.replace`. Raises `OSError` or `sqlite3.Error`, the old file left whole and no temporary
        name behind."""
        tmp = path.with_name(f"{RECORDS_FILE}.{os.getpid()}.tmp")
        try:
            tmp.unlink(missing_ok=True)
            conn = sqlite3.connect(tmp)
            try:
                _records_conn(home, cfg, cases, conn, _records_hosts(home))
                change_records.write_key(conn, key)
                conn.commit()
            finally:
                conn.close()
            os.replace(tmp, path)
        except (OSError, sqlite3.Error):
            tmp.unlink(missing_ok=True)
            raise


    def _records_current(home: Path, cfg: dict, cases: list[dict] | None, write: bool):
        """The change records and whether they were rebuilt (812 R8, R11): the file, read-only, when
        `_records_key()` matches the one it keeps; else, with `write`, the file rebuilt as `records`
        rebuilds it; else, or where it can't be written or opened, built in memory as before."""
        path = _records_path(home)
        if path is not None:
            key = _records_key(home, cfg, cases)
            conn = _records_reused(path, key)
            if conn is not None:
                return conn, False
            if write:
                try:
                    _records_write(home, cfg, cases, path, key)
                    return change_records.open_read_only(path), True
                except (OSError, sqlite3.Error):
                    pass
        return _records_conn(home, cfg, cases), True
    ''')

    rep('''    `unset` without `retro.test_times`, `none` with no gate attempt recorded, else `ok`. Built in
        memory; never a list of the tests that never failed."""''', '''    `unset` without `retro.test_times`, `none` with no gate attempt recorded, else `ok`. Read from
        the file, rebuilt when stale (`_records_current()`, 812 R11); never a list of the tests that
        never failed."""''')
    rep('''    conn = _records_conn(home, cfg, cases)
        try:
            found = change_records.failures(conn, [ids for *_, ids in wanted])''', '''    conn = _records_current(home, cfg, cases, write=True)[0]
        try:
            found = change_records.failures(conn, [ids for *_, ids in wanted])''')
    rep('''    cases and the slowest of them, rebuilt in memory. It runs no host command."""''', '''    cases and the slowest of them. It runs no host command."""''')

    rep('''def cmd_records(root: Path, query: str | None, schema: bool = False) -> int:
        """`sdlc.py records` (811 R1, R4, R5): with `schema`, each table's `CREATE`; else rebuild
        `RECORDS_FILE` in the git common dir from history, into a temporary name put in place by
        `os.replace`, then run `query` on it read-only and print the file's path, each table's rows,
        the day of the kept test names (null with none) and the query's `columns`, `rows` (at most
        `change_records.ROWS_SHOWN`) and `more`. A query SQLite or the guard refuses is exit 1 with
        why, the file unchanged. Writes nothing in a checkout."""''', '''def cmd_records(root: Path, query: str | None, schema: bool = False) -> int:
        """`sdlc.py records` (811 R1, R4, R5; 812 R8): with `schema`, each table's `CREATE`; else
        reuse `RECORDS_FILE` in the git common dir when `_records_key()` matches the one it keeps, or
        rebuild it from history (`_records_write()`), then run `query` on it read-only and print the
        file's path, whether it was `rebuilt`, each table's rows, the day of the kept test names (null
        with none) and the query's `columns`, `rows` (at most `change_records.ROWS_SHOWN`) and `more`.
        A query SQLite or the guard refuses is exit 1 with why, the file unchanged. Writes nothing in
        a checkout."""''')
    rep('''    day, cases = _kept_cases(home)
        path = where / RECORDS_FILE
        tmp = where / f"{RECORDS_FILE}.{os.getpid()}.tmp"
        try:
            tmp.unlink(missing_ok=True)
            conn = sqlite3.connect(tmp)
            try:
                _records_conn(home, cfg, cases, conn, _records_hosts(home))
                conn.commit()
            finally:
                conn.close()
            os.replace(tmp, path)
        except (OSError, sqlite3.Error) as e:
            tmp.unlink(missing_ok=True)
            return sdlc._refused(f"records: the file could not be built, and the old one stays: {e}")
        conn = change_records.open_read_only(path)
    ''', '''    day, cases = _kept_cases(home)
        path = where / RECORDS_FILE
        key = _records_key(home, cfg, cases)
        conn = _records_reused(path, key)
        rebuilt = conn is None
        if rebuilt:
            try:
                _records_write(home, cfg, cases, path, key)
            except (OSError, sqlite3.Error) as e:
                return sdlc._refused(
                    f"records: the file could not be built, and the old one stays: {e}"
                )
            conn = change_records.open_read_only(path)
    ''')
    rep('''    said = {"path": path.as_posix(), "tables": held, "names": day if cases else None, **out}''',
        '''    said = {"path": path.as_posix(), "rebuilt": rebuilt, "tables": held,
                "names": day if cases else None, **out}  # fmt: skip''')

    rep('''    them, each counted once, and the last; None with no cases kept, no gate attempt recorded or
        no kept case of the file. Built in memory; it writes nothing and runs no host command."""''', '''    them, each counted once, and the last; None with no cases kept, no gate attempt recorded or
        no kept case of the file. Read from the file only while it is current, else built in memory
        (`_records_current()`, 812 R11); it writes nothing and runs no host command."""''')
    rep('''    groups = [[k["test"] for k in cases if _case_file(k) == c["file"]] for c in files]
        conn = _records_conn(home, cfg, cases)''', '''    groups = [[k["test"] for k in cases if _case_file(k) == c["file"]] for c in files]
        conn = _records_current(home, cfg, cases, write=False)[0]''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_change_records.py -n 4 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
            code, out = _records(root, capsys, "select change, stage, elapsed, gate, stops, tokens_in "
                                 "from stage")  # fmt: skip
            assert code == 0 and out["rows"] == [["host-1:1", "build", 30, 1, 4, 100]], out
            rows = _records(root, capsys, REVIEW_SQL)[1]["rows"]
            assert rows == [["host-1:1", "file", 0, 1, 0, 0, 0, 1],
                            ["host-1:2", "unknown", None, None, None, None, None, None]], rows  # fmt: skip
            rows = _records(root, capsys, FINDING_SQL.replace("order by change, id", "order by rank"))[1]
            assert rows["rows"] == [
                ["host-1:1", None, "important", "correctness", "fixed", "code", None, None, None, None],
                ["host-1:1", None, "nit", "context", "wrong", None, None, None, None, None],
            ], rows
    >       rows = _records(root, capsys, FIXED_SQL.replace("bug", "severity desc"))[1]["rows"]
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'rows'

    tests/test_change_records.py:1143: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_change_records.py::test_records_rebuilds_its_file_in_the_git_common_dir
    FAILED tests/test_change_records.py::test_another_repo_s_new_rows_hold_counts_and_fixed_words_alone
    2 failed, 51 passed in 5.46s

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_change_records.py")
    s = p.read_text()
    old = '''    rows = _records(root, capsys, FIXED_SQL.replace("bug", "severity desc"))[1]["rows"]
        assert sorted(rows, key=str) == sorted([
            ["host-1:2", None, "high", "2026-09-01", None, None, "host-1:1"],
            ["host-1:2", None, None, None, None, None, None],
        ], key=str), rows  # fmt: skip'''
    new = '''    rows = _records(root, capsys, FIXED_SQL.replace("change, bug", "severity desc"))[1]["rows"]
        assert rows == [["host-1:2", None, "high", "2026-09-01", None, None, "host-1:1"],
                        ["host-1:2", None, None, None, None, None, None]], rows  # fmt: skip'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_change_records.py -n 4 2>&1 | grep -B30 "short test summary" | head -60
Exit: 0
Stages: 1 0 0
Output:
            assert code == 0 and out["rows"] == [["host-1:1", "build", 30, 1, 4, 100]], out
            rows = _records(root, capsys, REVIEW_SQL)[1]["rows"]
            assert rows == [["host-1:1", "file", 0, 1, 0, 0, 0, 1],
                            ["host-1:2", "unknown", None, None, None, None, None, None]], rows  # fmt: skip
            rows = _records(root, capsys, FINDING_SQL.replace("order by change, id", "order by rank"))[1]
            assert rows["rows"] == [
                ["host-1:1", None, "important", "correctness", "fixed", "code", None, None, None, None],
                ["host-1:1", None, "nit", "context", "wrong", None, None, None, None, None],
            ], rows
            rows = _records(root, capsys, FIXED_SQL.replace("change, bug", "severity desc"))[1]["rows"]
    >       assert rows == [["host-1:2", None, "high", "2026-09-01", None, None, "host-1:1"],
                            ["host-1:2", None, None, None, None, None, None]], rows  # fmt: skip
    E       AssertionError: [['high', 'high', '2026-09-01', None, None, 'host-1:1'], [None, None, None, None, None, None]]
    E       assert [['high', 'hi..., None, None]] == [['host-1:2',...e, None, ...]]
    E
    E         At index 0 diff: ['high', 'high', '2026-09-01', None, None, 'host-1:1'] != ['host-1:2', None, 'high', '2026-09-01', None, None, 'host-1:1']
    E         Use -v to get more diff

    tests/test_change_records.py:1144: AssertionError
    =========================== short test summary info ============================

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_change_records.py")
    s = p.read_text()
    old = '''FIXED_SQL.replace("change, bug", "severity desc")'''
    new = '''FIXED_SQL.replace("order by change, bug", "order by severity desc")'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_change_records.py -n 4 2>&1 | grep -B40 "short test summary" | head -60
Exit: 0
Stages: 1 0 0
Output:
            assert out["path"] == path.as_posix() and path.is_file()
            assert out["rows"] == [["001-reopen-drafts"], ["002-draft-titles"]] and out["more"] == 0
            assert out["tables"]["change"] == 2 and out["tables"]["gate_attempt"] == 2
            assert out["names"] is None and out["columns"] == ["name"]
            assert _git(root, "status", "--porcelain") == "", "nothing in the checkout"
            _close(root, "003-keep-one-draft")
            assert _records(root, capsys, "select count(*) from change")[1]["rows"] == [[3]]
            before = _digest(path)

            def broken(*args, **kwargs):
                raise sqlite3.OperationalError("disk I/O error")

            monkeypatch.setattr(cr, "build", broken)
            code, out = _records(root, capsys, "select 1")
    >       assert code == 1 and "disk I/O error" in out["refusals"][0], out
    E       AssertionError: {'path': '<tmp>/pytest-of-<user>/pytest-8311/popen-gw0/test_reco... 'rebuilt': False, 'tables': {'change': 3, 'session': 0, 'gate_attempt': 2, 'failed_line': 1, .
    E       assert (0 == 1)

    tests/test_change_records.py:458: AssertionError
    =========================== short test summary info ============================

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_change_records.py")
    s = p.read_text()
    old = '''    """811 R1, R5: `records` writes `sdlc-records.sqlite` in the git common dir alone, rebuilt from
        history on each run, and prints its path, each table's rows, the names' day and the query's
        rows; a build that fails partway leaves the old file whole and no temporary name behind."""'''
    new = '''    """811 R1, R5: `records` writes `sdlc-records.sqlite` in the git common dir alone, rebuilt from
        history once it changed (812 R8), and prints its path, each table's rows, the names' day and
        the query's rows; a build that fails partway leaves the old file whole and no temporary name
        behind."""'''
    assert old in s
    s = s.replace(old, new)
    old = '''    monkeypatch.setattr(cr, "build", broken)
        code, out = _records(root, capsys, "select 1")
        assert code == 1 and "disk I/O error" in out["refusals"][0], out'''
    new = '''    monkeypatch.setattr(cr, "build", broken)
        _close(root, "004-draft-order")
        code, out = _records(root, capsys, "select 1")
        assert code == 1 and "disk I/O error" in out["refusals"][0], out'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_change_records.py -n 4 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .....................................................                    [100%]
    53 passed in 5.87s

### Call 39

Command:
    echo "cpus=$SDLC_CPUS"; ls tests | grep -i "metric\|retro\|module\|windows\|nothing"; uv run --group dev pytest -q tests/test_retro.py tests/test_retro_hosts.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_metrics.py -n "${SDLC_CPUS:-4}" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    test_modules.py
    test_nothing_local.py
    test_retro_hosts.py
    test_retro.py
    test_windows.py
    FAILED tests/test_metrics.py::test_a_role_s_tools_are_listed_by_name - TypeEr...
    FAILED tests/test_metrics.py::test_a_powershell_call_is_counted_as_a_bash_one
    FAILED tests/test_metrics.py::test_an_alias_counts_as_a_write_only_from_the_powershell_tool
    FAILED tests/test_metrics.py::test_a_role_s_model_comes_from_its_costs[models0-model-a]
    FAILED tests/test_metrics.py::test_a_role_s_model_comes_from_its_costs[models1-model-a,model-b]
    FAILED tests/test_metrics.py::test_a_role_s_model_comes_from_its_costs[models2-provider-model-x]
    FAILED tests/test_metrics.py::test_a_role_s_model_comes_from_its_costs[models3-None]
    FAILED tests/test_metrics.py::test_a_role_s_model_comes_from_its_costs[None-None]
    FAILED tests/test_metrics.py::test_a_behaviour_count_that_fails_drops_only_its_fields
    FAILED tests/test_metrics.py::test_behaviour_trailers_carry_no_text - TypeErr...
    FAILED tests/test_metrics.py::test_runtime_is_read_from_each_entrys_version_and_model
    FAILED tests/test_metrics.py::test_the_spec_line_leaves_rework_alone - TypeEr...
    FAILED tests/test_metrics.py::test_the_by_hand_trailer_round_trips - TypeErro...
    FAILED tests/test_metrics.py::test_a_marshal_session_gets_its_own_role_line
    100 failed, 1440 passed in 199.95s (0:03:19)

### Call 40

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_the_by_hand_trailer_round_trips 2>&1 | grep -E "Error|error|\.py:[0-9]+" | head -12
Exit: 0
Stages: 1 0 0
Output:
    tests/test_metrics.py:3554:
    tests/test_metrics.py:84: in _summary
    scripts/metrics.py:1630: in summarize
    E   TypeError: 'list' object is not callable
    scripts/metrics.py:1630: TypeError

### Call 41

Command:
    awk 'NR>=1388 && NR<=1700 && /[^"_.a-z]stops[^"_a-z]/ {print NR": "$0}' scripts/metrics.py
Exit: 0
Output:
    1397:     """Stages as segments, the four clocks, stops against the gates required, and tokens, from
    1407:     stops: list[dict] = []
    1415:     span: dict | None = None  # the gated skill whose stops are being gathered
    1461:         stops.extend(span["stops"])
    1511:                         stops.append(stop)
    1516:             stops.append({"stage": current or "build", "kind": "gate", "reply": "approve"})
    1522:                 stops.append(stop)
    1600:     for stop in stops:
    1630:         "stops": sum(stops(s) for s in stages.values()),
    1632:         # Measured against its own gates: a change that stops only at them is on target.
    1635:         # Tool prompts the person answered, beside `stops`, never in it; and the modes they could
    1639:         # Entries that are neither a stop nor the person's reply, beside `stops`: their presence
    1644:         # A gate that passed itself: beside `stops`, never in it.
    1668:         "stops": stops,
    1669:         # Each gated skill's stops typed after its WAIT was answered (`Sdlc-AfterGate`).

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py")
    lines = p.read_text().split("\n")
    edits = {
     1407: ("    stops: list[dict] = []", "    stopped: list[dict] = []"),
     1461: ('        stops.extend(span["stops"])', '        stopped.extend(span["stops"])'),
     1511: ("                        stops.append(stop)", "                        stopped.append(stop)"),
     1516: ('            stops.append({"stage": current or "build", "kind": "gate", "reply": "approve"})', '            stopped.append({"stage": current or "build", "kind": "gate", "reply": "approve"})'),
     1522: ("                stops.append(stop)", "                stopped.append(stop)"),
     1600: ("    for stop in stops:", "    for stop in stopped:"),
     1668: ('        "stops": stops,', '        "stops": stopped,'),
    }
    for n, (old, new) in edits.items():
        assert lines[n-1] == old, (n, lines[n-1])
        lines[n-1] = new
    p.write_text("\n".join(lines))
    EOF
    awk 'NR>=1400 && NR<=1700 && /[^"_.a-z]stops[^"_a-z(]/ {print NR": "$0}' scripts/metrics.py | grep -v "#\|\"\"\"" ; uv run --group dev pytest -q tests/test_metrics.py -n 1 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 93%]
    ....................                                                     [100%]
    308 passed in 2.14s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_retro.py tests/test_retro_hosts.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_change_records.py -n 1 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 67%]
    ........................................................................ [ 72%]
    ........................................................................ [ 78%]
    ........................................................................ [ 84%]
    ........................................................................ [ 89%]
    ........................................................................ [ 95%]
    .............................................................            [100%]
    1285 passed in 207.57s (0:03:27)

### Call 44

Command:
    mkdir -p /tmp/p812 && cat > /tmp/p812/prove.py <<'EOF'
    """Each break: (req, file, old, new, test). Applies it, runs the test, restores the bytes."""
    import hashlib, subprocess, sys
    from pathlib import Path
    T = "tests/test_change_records.py::"
    B = [
     ("R1 stops", "scripts/metrics.py", "    return sum(counts)\n", "    return sum(counts[:2])\n", T+"test_each_stage_line_is_a_row_of_what_the_reader_gives"),
     ("R1 null", "scripts/change_records.py", "*(_number(fields.get(f)) for f in STAGE_FIELDS.values())", "*(_number(fields.get(f, 0)) for f in STAGE_FIELDS.values())", T+"test_an_older_stage_line_leaves_what_it_lacks_null"),
     ("R2", "scripts/change_records.py", "*(_number(counts.get(k)) for k in REVIEW_COUNTS)", "*(_number(counts.get(k, 0)) for k in REVIEW_COUNTS)", T+"test_each_change_s_review_is_a_row_in_its_state"),
     ("R3", "scripts/change_records.py", "[[change, *(_text(f.get(k)) for k in FINDING_COLUMNS)]", "[[change, *(_text(f.get(k)) if k != 'by' else None for k in FINDING_COLUMNS)]", T+"test_each_finding_is_a_row_as_the_one_parser_reads_it"),
     ("R4 unknown", "scripts/retro.py", '    return None if text in ("", "unknown") else text\n', '    return None if text == "" else text\n', T+"test_each_fixed_bug_is_a_row_as_recorded_and_github_is_never_asked"),
     ("R4 github", "scripts/retro.py", "        introducer = _introducer([c[\"name\"] for c in changes])\n", "        fixed_bugs(home, [c[\"rec\"] for c in changes])\n        introducer = _introducer([c[\"name\"] for c in changes])\n", T+"test_each_fixed_bug_is_a_row_as_recorded_and_github_is_never_asked"),
     ("R5", "scripts/retro.py", '        rows.append({"bug": str(bug), **said, "introducer": introducer(by) if by else None})', '        rows.append({"bug": str(bug), **said, "introducer": None})', T+"test_records_answer_in_a_repo_with_no_factory"),
     ("R6", "scripts/retro.py", '            bug["reported"] = _shaped(f["reported"], HOST_DATE_RE)', '            bug["reported"] = f["reported"]', T+"test_another_repo_s_new_rows_hold_counts_and_fixed_words_alone"),
     ("R7", "scripts/change_records.py", '    conn.execute("INSERT INTO built (key) VALUES (?)", [key])', '    conn.execute("INSERT INTO built (key) VALUES (?)", [None])', T+"test_the_file_keeps_the_key_it_was_built_from"),
     ("R8", "scripts/retro.py", "    if change_records.read_key(conn) == key:\n        return conn\n", "    if change_records.read_key(conn) == key and False:\n        return conn\n", T+"test_a_second_query_reuses_the_file"),
     ("R9 base", "scripts/retro.py", '        "base": [trunk, head],', '        "base": [trunk],', T+"test_a_commit_on_the_base_branch_rebuilds"),
     ("R9 host commit", "scripts/retro.py", '        rows.append([state, got["head"] if state == "read" else None])', '        rows.append([state, None])', T+"test_a_commit_on_a_listed_host_rebuilds"),
     ("R9 cases", "scripts/retro.py", '        "cases": [[c.get("test"), c.get("file")] for c in cases] if cases else None,', '        "cases": None,', T+"test_other_kept_test_names_rebuild"),
     ("R9 plugin", "scripts/retro.py", '        "plugin": sdlc.plugin_version(), "code": code, "config": cfg, "hosts": hosts,', '        "code": code, "config": cfg, "hosts": hosts,', T+"test_another_plugin_version_rebuilds"),
     ("R9 config", "scripts/retro.py", '        "plugin": sdlc.plugin_version(), "code": code, "config": cfg, "hosts": hosts,', '        "plugin": sdlc.plugin_version(), "code": code, "hosts": hosts,', T+"test_a_changed_setting_rebuilds"),
     ("R9 code", "scripts/retro.py", '            digest.update(path.read_bytes() + b"\\0")', '            digest.update(b"\\0")', T+"test_changed_records_code_rebuilds"),
     ("R9 host list", "scripts/retro.py", '    return {"list": text, "rows": rows, "words":', '    return {"rows": rows[:1], "words":', T+"test_a_line_added_to_the_host_list_rebuilds"),
     ("R10 811 file", "scripts/retro.py", "    if change_records.read_key(conn) == key:\n", "    if change_records.read_key(conn) in (key, None):\n", T+"test_the_file_811_left_is_rebuilt"),
     ("R10 not sqlite", "scripts/change_records.py", "    except sqlite3.Error:\n        return None\n    return row[0]", "    except sqlite3.OperationalError:\n        return None\n    return row[0]", T+"test_a_file_that_isn_t_sqlite_is_rebuilt"),
     ("R10 base", "scripts/retro.py", '    head = sdlc._git(home, "rev-parse", "--verify", "-q", f"{trunk}^{{commit}}") if trunk else None\n', '    head = sdlc._git(home, "rev-parse", "--verify", "-q", f"{trunk}^{{commit}}") or "none"\n', T+"test_a_base_branch_that_doesn_t_resolve_always_rebuilds"),
     ("R10 failed host", "scripts/retro.py", '        if state == "failed":\n            return None\n        rows.append', '        rows.append', T+"test_a_host_that_failed_always_rebuilds"),
     ("R10 code", "scripts/retro.py", "            digest.update(path.read_bytes() + b\"\\0\")\n    except OSError:\n        return None\n", "            digest.update(path.read_bytes() + b\"\\0\")\n    except OSError:\n        pass\n", T+"test_unreadable_records_code_always_rebuilds"),
     ("R11 retro", "scripts/retro.py", "    conn = _records_current(home, cfg, cases, write=True)[0]\n", "    conn = _records_conn(home, cfg, cases)\n", T+"test_the_retrospective_and_the_survey_read_the_same_file"),
     ("R11 survey", "scripts/retro.py", "    conn = _records_current(home, cfg, cases, write=False)[0]\n", "    conn = _records_conn(home, cfg, cases)\n", T+"test_the_retrospective_and_the_survey_read_the_same_file"),
     ("R12", "scripts/change_records.py", '    "failed_test": ("attempt INTEGER", "test TEXT", "file TEXT"),', '    "failed_test": ("attempt INTEGER", "test TEXT", "file TEXT", "line INTEGER"),', T+"test_811_s_tables_are_kept_byte_for_byte"),
    ]
    only = sys.argv[1:]
    for req, f, old, new, test in B:
        if only and req not in only:
            continue
        p = Path(f); raw = p.read_bytes(); text = raw.decode()
        assert text.count(old) == 1, (req, text.count(old))
        p.write_bytes(text.replace(old, new).encode())
        try:
            r = subprocess.run(["uv", "run", "--group", "dev", "pytest", "-q", "-x", "-p", "no:xdist", test], capture_output=True, text=True)
        finally:
            p.write_bytes(raw)
        out = r.stdout
        err = [l for l in out.splitlines() if l.startswith("E ")][:2]
        print(f"{req}: exit {r.returncode}; {' | '.join(e[:150] for e in err)}")
        r = subprocess.run(["uv", "run", "--group", "dev", "pytest", "-q", "-p", "no:xdist", test], capture_output=True, text=True)
        print(f"   restored: exit {r.returncode} {r.stdout.strip().splitlines()[-1]}")
    EOF
    shasum scripts/*.py tests/test_change_records.py > /tmp/p812/before.sha; uv run --group dev python /tmp/p812/prove.py 2>&1; shasum -c /tmp/p812/before.sha | grep -v OK$; echo "hash check done"
Exit: 0
Output:
       restored: exit 0 1 passed in 0.20s
    R9 host list: exit 1; E       AssertionError: assert (False, [['host-1:1']]) == (True, [['hos...['host-2:1']]) | E
       restored: exit 0 1 passed in 1.81s
    R10 811 file: exit 1; E       assert (False, [[0]]) == (True, [[1]]) | E
       restored: exit 0 1 passed in 0.19s
    R10 not sqlite: exit 1; E           sqlite3.DatabaseError: file is not a database
       restored: exit 0 1 passed in 0.12s
    R10 base: exit 1; E       assert False is True
       restored: exit 0 1 passed in 0.17s
    R10 failed host: exit 1; E       assert False is True
       restored: exit 0 1 passed in 1.39s
    R10 code: exit 1; E       assert False is True
       restored: exit 0 1 passed in 0.17s
    R11 retro: exit 1; E       AssertionError: the file was current | E       assert [1, 1, 1] == []
       restored: exit 0 1 passed in 2.16s
    R11 survey: exit 1; E       AssertionError: the file was current | E       assert [1] == []
       restored: exit 0 1 passed in 2.19s
    R12: exit 1; E       AssertionError: CREATE TABLE change (name TEXT, host TEXT, sha TEXT, close_sha TEXT, close_at TEXT, tier TEXT, way TEXT, claude TEXT, models T | E         CREATE TABLE session (change TEXT, session TEXT, role TEXT, mode
       restored: exit 0 1 passed in 0.04s
    hash check done

### Call 45

Command:
    grep -n "def backend_problem" -A20 scripts/sdlc.py | head -25; grep -n "def entries_of" -A30 scripts/register_github.py | grep -n "gh\|_run\|def " | head
Exit: 0
Stages: 0 0 0
Output:
    550-    backend = cfg["register"]["backend"]
    551-    if backend not in REGISTER_BACKENDS:
    552-        return f"register.backend must be {' or '.join(REGISTER_BACKENDS)}, got {backend}"
    553-    if backend == "issues" and cfg["archive"]["target"] != "github":
    554-        return (
    555-            'register.backend is "issues", which needs archive.target = "github": no entries '
    556-            "are read, and every register write refuses, until one of the two is changed"
    557-        )
    558-    return None
    559-
    560-
    561-# A `[cases]` table naming one command of its two, which reads as none (313 R2).
    562-CASES_HALF = "cases.scope and cases.run go together: neither is read"
    563-# What one `[[release.unit]]` may hold, each key's kind: a list of paths, or a string. The strings
    564-# but `name` are the ones it takes from `[release]` when it leaves them out (`UNIT_INHERITS`).
    565-UNIT_KEYS = {
    566-    "name": str, "paths": list, "version_files": list, "tag": str, "changelog": str,
    567-    "after_bump": str, "prepare": str, "publish": str,
    1:1849:def entries_of(home: Path, ids: Collection[str]) -> dict[str, dict]:
    27:1875-def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:

### Call 46

Command:
    sed -n 1849,1875p scripts/register_github.py; grep -n "def _once" -A15 scripts/retro.py | head -20
Exit: 0
Stages: 0 0
Output:
        return {i: seen[i] for i in wanted if i in seen}


    def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:
    566:def _once(key: tuple, read):
    567-    """`read()`, once a command under `_memoised`, else each call."""
    568-    if _HISTORY is None:
    569-        return read()
    570-    if key not in _HISTORY:
    571-        _HISTORY[key] = read()
    572-    return _HISTORY[key]
    573-
    574-
    575-def _when_of(at: str | None) -> datetime | None:
    576-    """An ISO time as an aware instant (a naive one read as UTC), None when it won't parse."""
    577-    try:
    578-        when = datetime.fromisoformat(str(at))
    579-    except (TypeError, ValueError):
    580-        return None
    581-    return when if when.tzinfo else when.replace(tzinfo=UTC)

### Call 47

Command:
    cat > /tmp/p812/dbg.py <<'EOF'
    import sys
    sys.path.insert(0, "tests")
    import test_change_records as t
    from pathlib import Path
    import tempfile, os
    tmp = Path(tempfile.mkdtemp())
    class MP:
        def setenv(self, k, v): os.environ[k] = v
    mark = t._fake_gh(tmp, MP())
    root = t._repo(tmp)
    t._config(root, '[register]\nbackend = "issues"\n\n[archive]\ntarget = "github"\n')
    t._git(root, "add", "-A"); t._git(root, "commit", "-q", "-m", "x")
    t._close(root, "001-reopen-drafts")
    t._close(root, "002-draft-titles", fixes=("2026-09-01-1",), trailers=("Sdlc-Fixes: 2026-09-01-1 severity=unknown reported=unknown introduced_by=unknown paths=unknown",))
    s = t.sdlc
    print(s.register_backend(root))
    recs = s.closed_changes(root, None, "main")
    print([r["metrics"] for r in recs])
    print(s.retro.fixed_bugs(root, recs), mark.exists())
    EOF
    uv run --group dev python /tmp/p812/dbg.py 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ('issues', None)
    [None, {'stages': {}, 'roles': {}, 'blocked': {}, 'fixes': {'2026-09-01-1': {'severity': 'unknown', 'reported': 'unknown', 'introduced_by': 'unknown', 'paths': 'unknown'}}}]
    {'count': 1, 'why': "GitHub can't be reached from here: no remote on github.com"} False

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_change_records.py")
    s = p.read_text()
    old = '''    `introducer` the closed change `introduced_by` names, or null; with the register on issues,
        building it never calls `gh`."""
        mark = _fake_gh(tmp_path, monkeypatch)
        root = _repo(tmp_path)
    '''
    new = '''    `introducer` the closed change `introduced_by` names, or null; with the register on issues
        and a remote on GitHub, where the retrospective would ask, building it never calls `gh`."""
        mark = _fake_gh(tmp_path, monkeypatch)
        root = _repo(tmp_path)
        _git(root, "remote", "add", "origin", "https://github.com/example/drafts.git")
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    shasum tests/test_change_records.py > /tmp/p812/t.sha; uv run --group dev python /tmp/p812/prove.py "R4 github" "R4 unknown"; shasum -c /tmp/p812/before.sha 2>&1 | grep -v "OK$"
Exit: 0
Stages: 1 0
Output:
    R4 unknown: exit 1; E       AssertionError: [['002-draft-titles', '2026-09-01-1', 'high', '2026-09-01', 'scripts/drafts.py,README.md', '001-reopen-drafts', ...], ..., Non | E       assert [['002-draft-...9-gone', ...]] == [['002-draft-...9-
       restored: exit 0 1 passed in 0.21s
    R4 github: exit 1; E       AssertionError: building the file asked GitHub | E       assert not True
       restored: exit 0 1 passed in 0.21s
    tests/test_change_records.py: FAILED
    shasum: WARNING: 1 computed checksum did NOT match

### Call 49

Command:
    grep -n "change records\|sdlc.py records\|change_records" docs/REFERENCE.md docs/FEATURES.md docs/CONTRIBUTING.md docs/PROCESS.md README.md plugins/factory/README.md AGENTS.md .sdlc/*.md 2>/dev/null
Exit: 0
Output:
    docs/REFERENCE.md:3723:### The change records: `sdlc.py records`
    docs/REFERENCE.md:3725:`sdlc.py records '<query>'` rebuilds `sdlc-records.sqlite` in the git common dir from history each
    docs/FEATURES.md:256:- **`change records`**: `sdlc.py records`, which rebuilds `sdlc-records.sqlite` in the git common dir from history each run (the closed changes, their agents' sessions, their gate attempts, each failed attempt's kept ou
    docs/FEATURES.md:257:- **`retro.guards`**: the test cases a repo keeps to catch a known mistake, each a case's id as `retro.test_times` gives it or the start of one, whose recorded failures the Tests section shows beside the slowest tests'.
    docs/FEATURES.md:258:- **`failures`**: `tests.failures`, for each of the slowest tests and each guard, in how many recorded gates it failed, when it last did and what it ran on then, with the figures' coverage and the sentence saying they u
    docs/CONTRIBUTING.md:589:| `scripts/change_records.py` | the change records' SQLite tables, built from what `retro.py` reads of history through `run_records.py`'s readers, and the read-only guard on `sdlc.py records`' query; loaded by `retr
    README.md:166:- **Releases.** Each change records at ship whether it is a `breaking`, `minor`, `patch` or no

### Call 50

Command:
    sed -n 3715,3790p docs/REFERENCE.md
Exit: 0
Output:
    Waits while a `depends_on:` change is still open count as **blocked**. It also records the stops
    (approvals, questions and anything else that waited on the person) against the approvals the way of
    running requires (by hand or by the factory) plus `metrics.stop_allowance`, and tokens per stage and
    per sub-agent role. A factory change owes `intent`, `run`, `ship` and `close`, and `spec` too when
    its spec was approved at a stage of its own. The factory's supervisor is a session in the main
    checkout carrying several changes: a change counts of it only the `/sdlc-factory:build` naming it
    and the dialogs whose question names its `NNN-slug`. Each agent the factory ran as a session of its
    own (`runs/<agent>.sessions` in the change's folder; its permission mode is `.sdlc/factory.toml`'s
    `mode`, read from the base branch, see the factory's README) counts as a run of that role, its own
    read-only sub-agents as runs of theirs, never as the person's stages. The agents a workflow started
    (Claude Code's `Workflow` tool) count as runs of their own types, `workflow-subagent` unless the
    workflow named another, when the call that launched it is one of the change's entries. A change `/sdlc-factory:land`
    landed owes `land` in place of `ship` and `close`: one approval per batch, which approves itself on
    a batch with no risk signal (`[land] auto` in `.sdlc/factory.toml`, read from the base branch,
    default on; `[land] batch`, default 5; `[land] behind`, default 20, the commits a change's branch
    may be behind the base branch before `land-check` signals it and `train --begin` brings it up to
    date before its first stack; `[land] probe`, unset by default,
    the host's own check of each change before the question). `land-check` runs the base branch's
    `[land] probe` once for each change, with no prompt, from a fresh checkout of the base branch's
    tip, `{checkout}` the change's worktree and `{base}` its merge base, each quoted, within 60

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    old = '''`sdlc.py records '<query>'` rebuilds `sdlc-records.sqlite` in the git common dir from history each
    time it runs, then runs the one query on it and prints the file's `path`, the rows each table
    holds (`tables`), the day of the test names it matched by (`names`, null with none kept), and the
    query's `columns`, `rows` (at most 200) and `more`, the number left out. The file is built under
    a temporary name and put in place whole, so a run that fails leaves the old one; it is never
    committed and never in a checkout, and deleting it loses nothing. `--schema` prints each table's
    `CREATE` statement. The tables:
    '''
    new = '''`sdlc.py records '<query>'` runs the one query on `sdlc-records.sqlite` in the git common dir and
    prints the file's `path`, whether it was `rebuilt` for this query, the rows each table holds
    (`tables`), the day of the test names it matched by (`names`, null with none kept), and the
    query's `columns`, `rows` (at most 200) and `more`, the number left out. `--schema` prints each
    table's `CREATE` statement.

    The file is reused until something it was built from changes, then rebuilt whole from history:
    the base branch's latest commit, the test names kept, the plugin's version, the plugin's scripts,
    the resolved `.sdlc/config.toml`, and, in the plugin's own repo with a host list, the list, each
    host's state and the commit it would be read at. The file keeps a digest of all of these, and a
    query that works out the same digest runs on the file as it is (`"rebuilt": false`). Where one of
    them can't be read (a base branch that doesn't resolve, a host that failed, a script that can't
    be read), or the file holds no digest or isn't SQLite, every query rebuilds: a stale answer is
    worse than a slow one. A rebuild writes under a temporary name and puts the file in place whole,
    so one that fails leaves the old file. The file is never committed and never in a checkout, and
    deleting it loses nothing. `/sdlc:retro`'s failure figures read the same file, rebuilding it when
    stale, and `/sdlc:survey` reads it only while it is current, building its figures in memory
    otherwise, so the survey still writes nothing. Nothing refreshes it when a change closes, since a
    teammate's changes arrive by a pull.

    The tables:
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''- `failed_test`: each kept test case a failed attempt's lines name, by `attempt`, `test` and
      `file`, matched as `tests.failures` matches them; empty with no cases kept.
    '''
    new = '''- `failed_test`: each kept test case a failed attempt's lines name, by `attempt`, `test` and
      `file`, matched as `tests.failures` matches them; empty with no cases kept.

    The next four are filled from what closing any change writes, by hand or by the factory, so they
    answer in any repo. A figure the change's commits don't record (a line written before the field
    was added, a change with no review recorded) is null, never 0.

    - `stage`: each `Sdlc-Stage` line on a change's `Close` commit: its `change` and `stage`, the
      minutes `elapsed`, `agent`, `response`, `away` and `blocked`, the counts `gate`, `question`,
      `extra`, `stops` (the three added up, null when any is), `prompts` and `words`, and the tokens
      `tokens_in`, `tokens_cache_create`, `tokens_cache_read` and `tokens_out`.
    - `review`: one row a change: its `state`, `file` when its own commit holds `findings.md`,
      `trailer` with only the `Sdlc-Findings` counts, `unknown` with neither; and that trailer's
      `important`, `nit`, `preexisting`, `fresh`, `fresh_wrong` and `agents`.
    - `finding`: each finding in the change's `findings.md`: its `change`, `id`, `rank`, `pass`,
      `disposition`, `by` (the reviewer's role as written, null for ship's own review), `title`,
      `class`, `evidence` and `reason`. A section that doesn't parse gives no row.
    - `fixed_bug`: each bug a change fixed, from its intent's `fixes:` and its `Close` commit's
      `Sdlc-Fixes:` lines: its `change`, `bug`, `severity`, `reported`, `paths` and `introduced_by`
      as the line records them (`unknown` is null, and a bug with no line has every detail null), and
      `introducer`, the closed change `introduced_by` names, or null. GitHub is never asked, even with
      the register on issues. "What did review find, and what got through?" joins `finding` to
      `fixed_bug` on `introducer`.
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''no title, path, test name, commit id or output line, and no session, line or test row. `records`
    is in neither `READ_ONLY` nor a setup's allow list, and no skill runs it: the harness asks each
    time.'''
    new = '''no title, path, test name, commit id or output line, and no session, line or test row. Their
    `stage` rows hold numbers alone; `review` its state and counts; `finding` only its `rank`, `pass`,
    `disposition` and `by`, never its id or text; and `fixed_bug` only a `severity` that is one of the
    guide's words, a `reported` shaped as a date and its `introducer` as `host-<k>:<n>`, never the bug
    id, `introduced_by` or paths. The file keeps a digest of what it was built from, never a host's
    commit id or path. `records` is in neither `READ_ONLY` nor a setup's allow list, and no skill runs
    it: the harness asks each time.'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)

    p = Path("docs/FEATURES.md")
    s = p.read_text()
    old = '''- **`change records`**: `sdlc.py records`, which rebuilds `sdlc-records.sqlite` in the git common dir from history each run (the closed changes, their agents' sessions, their gate attempts, each failed attempt's kept output lines and the test cases those lines name) and runs one read-only query on it, printed as JSON; never committed, so deleting it loses nothing, and never run without the person's yes.'''
    new = '''- **`change records`**: `sdlc.py records`, which runs one read-only query on `sdlc-records.sqlite` in the git common dir, printed as JSON with `rebuilt`, whether this query rebuilt it. The file is reused until something it was built from changes (the base branch's commit, the kept test names, the plugin's version and scripts, the config, a listed host), then rebuilt whole from history; it rebuilds whenever it can't tell. It holds the closed changes, their agents' sessions, their gate attempts, each failed attempt's kept output lines and the test cases those lines name, and, from what closing any change writes, each stage's time, tokens and stops, each review's counts, each finding and each fixed bug with the change that introduced it: a figure never recorded is null, never 0, and other repos' rows hold counts and fixed words alone. `/sdlc:retro` and `/sdlc:survey` read the same file. Never committed, so deleting it loses nothing, and never run without the person's yes.'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)

    p = Path("docs/CONTRIBUTING.md")
    s = p.read_text()
    old = '''| `scripts/change_records.py` | the change records' SQLite tables, built from what `retro.py` reads of history through `run_records.py`'s readers, and the read-only guard on `sdlc.py records`' query; loaded by `retro.py`, pure, as `metrics.py` is |'''
    new = '''| `scripts/change_records.py` | the change records' SQLite tables, built from what `retro.py` reads of history through `run_records.py`'s readers, `metrics.parse_trailers()` and `_findings_from_text()` (each stage, review, finding and fixed bug, null where a commit recorded none), the `built` key the file is reused by until what it was built from changes, and the read-only guard on `sdlc.py records`' query; loaded by `retro.py`, pure, as `metrics.py` is |'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    git grep -n "rebuilds .*each run\|rebuilt whole from history by each\|each time it runs" -- docs README.md scripts | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 52

Command:
    git grep -n "failed_test\|five tables\|the five\|:memory:\|Built in memory\|built in memory\|rebuilt in memory" -- docs README.md AGENTS.md scripts plugins/factory/README.md .sdlc/*.md skills | grep -v "^scripts/change_records.py:.*\"failed_test\"" | head -30
Exit: 0
Stages: 0 0 0
Output:
    docs/FEATURES.md:187:- **`attention band`**: Needs you and Stalled, one section headed with both counts, leading the page at every width above the five columns of the flow, one quiet line while both are empty. Specified: `scripts/board.html
    docs/REFERENCE.md:2074:`Workflow · N in flow` divider and the five columns of the flow: one section headed `Needs you 2 ·
    docs/REFERENCE.md:3758:- `failed_test`: each kept test case a failed attempt's lines name, by `attempt`, `test` and
    scripts/board.html:95:   gallery, over a labelled divider and the five columns of the flow; empty, a slim muted line.
    scripts/change_records.py:11:`sdlc.py records` puts in place or the `:memory:` one the retrospective and the survey build, and
    scripts/change_records.py:22:(`write_key()`, `read_key()`). So deleting it loses nothing. A gate record keeps only its output's last lines, so `failed_test` is a minimum: a failure
    scripts/change_records.py:158:    ...}`), None with none, when `failed_test` stays empty. `hosts` are other repos' rows, already
    scripts/change_records.py:273:            "FROM failed_test f JOIN gate_attempt g ON g.id = f.attempt "
    scripts/change_records.py:295:        f"SELECT COUNT(DISTINCT g.id) {own} JOIN failed_test f ON f.attempt = g.id"
    scripts/metrics.py:183:wait of 0. One from before 343 carries the five but `wait_gate`, one from before 359 none of
    scripts/metrics.py:199:unsplit, never an idle of 0, one from before 359 carries the five but `idle_pool` and
    scripts/retro.py:3857:# `failed_test` and the failure figures (811 R7): in the git common dir, never in a tree, a file
    scripts/retro.py:4105:    conn = conn if conn is not None else sqlite3.connect(":memory:")
    scripts/retro.py:4219:    rebuilds it; else, or where it can't be written or opened, built in memory as before."""
    scripts/retro.py:9301:    no kept case of the file. Read from the file only while it is current, else built in memory

### Call 53

Command:
    sed -n 1,30p scripts/change_records.py
Exit: 0
Output:
    `sdlc.py records` puts in place or the `:memory:` one the retrospective and the survey build, and
    guards the one query a person runs on the file: opened read-only, under an authorizer that allows
    reads, selects and functions but `load_extension`, one statement, at most `ROWS_SHOWN` rows.

    Beside the gate records, it fills what closing any change writes (812), each handed in as
    `retro.py` read it: each stage's numbers (`metrics.parse_trailers()`' `stages`, with
    `metrics.stops()`), the review `_review_at()` reads (the `Sdlc-Findings` counts and
    `sdlc._findings_from_text()`'s findings) and each fixed bug, as its `Sdlc-Fixes:` line records it.

    The tables hold nothing git doesn't, and the file is rebuilt whole whenever what it was built from
    changed: the key `retro._records_key()` works out, kept in a `built` table outside `TABLES`
    (`write_key()`, `read_key()`). So deleting it loses nothing. A gate record keeps only its output's last lines, so `failed_test` is a minimum: a failure
    fixed before a gate, or found outside one, leaves no row, and a test another's traceback names is
    counted too.
    """

    from __future__ import annotations

    import re
    import sqlite3

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/change_records.py")
    s = p.read_text()
    old = '''done at load but defining names. It fills whatever connection it is given, a file
    `sdlc.py records` puts in place or the `:memory:` one the retrospective and the survey build, and
    guards the one query'''
    new = '''done at load but defining names. It fills whatever connection it is given, the file `retro.py`
    puts in place (`_records_write()`) or the `:memory:` one the retrospective and the survey fall
    back to, and guards the one query'''
    assert old in s
    s = s.replace(old, new)
    old = '''The tables hold nothing git doesn't, and the file is rebuilt whole whenever what it was built from
    changed: the key `retro._records_key()` works out, kept in a `built` table outside `TABLES`
    (`write_key()`, `read_key()`). So deleting it loses nothing. A gate record keeps only its output's last lines, so `failed_test` is a minimum: a failure
    fixed before a gate, or found outside one, leaves no row, and a test another's traceback names is
    counted too.'''
    new = '''The tables hold nothing git doesn't, and the file is rebuilt whole whenever what it was built from
    changed: the key `retro._records_key()` works out, kept in a `built` table outside `TABLES`
    (`write_key()`, `read_key()`). So deleting it loses nothing. A gate record keeps only its output's
    last lines, so `failed_test` is a minimum: a failure fixed before a gate, or found outside one,
    leaves no row, and a test another's traceback names is counted too.'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''and tiers, a gate record's fixed words, and the section's own words), but for a `records` host
    row's close time, versions and models, each kept only in its shape (`_shaped()`); each host'''
    new = '''and tiers, a gate record's fixed words, and the section's own words), but for a `records` host
    row's close time, versions, models and a fixed bug's reported day, each kept only in its shape
    (`_shaped()`), and the `host-<k>:<n>` label of the change that introduced a bug; each host'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 20,32p scripts/retro.py
Exit: 0
Output:
    In the plugin's own repo alone, with a host list (`.sdlc/hosts.local`, gitignored), it also reads
    the host repos the list names, by git reads alone (`hosts_figures()`, and `records`' host rows,
    `_records_hosts()`). Every figure from them is a number, a bool, null or a word of a fixed
    vocabulary (`_vocabulary()`: the plugin's own skill, command, key and template names, its stages
    and tiers, a gate record's fixed words, and the section's own words), but for a `records` host
    row's close time, versions, models and a fixed bug's reported day, each kept only in its shape
    (`_shaped()`), and the `host-<k>:<n>` label of the change that introduced a bug; each host
    record is reduced to that before anything sums it (`_host_safe()`), and a string outside it is
    dropped as a last guard (`_scrub()`), so no host's name, path, title or prose reaches a figure,
    an insight bundle or a report, and nothing from a host is pooled with this repo's own figures.
    Only `sdlc.py hosts` prints paths, to the terminal.

### Call 56

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Stages: 0 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 57

Command:
    uv run --quiet --script scripts/sdlc.py accept 812 2>&1 | tail -15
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
      "base": "ce5387093eef706cc795125b9f206caa709579d4",
      "problems": [],
      "warnings": [
        "checks.md: ## The records docs say the reuse rule: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/812-change-records-for-every-repo/checks.md")
    s = p.read_text()
    start = s.index("```sh\n") + 6
    end = s.index("```", start)
    S = "[[:space:]]+"
    lines = [
     "grep -qF '\"rebuilt\": false' docs/REFERENCE.md",
     f"grep -qzE 'The{S}file{S}is{S}reused{S}until' docs/REFERENCE.md",
     f"grep -qzE 'is{S}null,{S}never{S}0' docs/REFERENCE.md",
     f"grep -qzE -- '-{S}`stage`:{S}each{S}`Sdlc-Stage`{S}line' docs/REFERENCE.md",
     f"grep -qzE -- '-{S}`review`:{S}one{S}row{S}a{S}change' docs/REFERENCE.md",
     f"grep -qzE -- '-{S}`finding`:{S}each{S}finding' docs/REFERENCE.md",
     f"grep -qzE -- '-{S}`fixed_bug`:{S}each{S}bug{S}a{S}change{S}fixed' docs/REFERENCE.md",
     f"grep -qzE 'its{S}`introducer`{S}as{S}`host-<k>:<n>`' docs/REFERENCE.md",
     f"grep -qzE 'with{S}`rebuilt`,{S}whether{S}this{S}query{S}rebuilt{S}it' docs/FEATURES.md",
     f"grep -qzE 'is{S}reused{S}until{S}something{S}it{S}was{S}built{S}from{S}changes' docs/FEATURES.md",
     f"grep -qzE 'rows{S}hold{S}counts{S}and{S}fixed{S}words{S}alone' docs/FEATURES.md",
     f"grep -czE 'from{S}history{S}each{S}run' docs/FEATURES.md | grep -qx 0",
     f"grep -qzE 'the{S}`built`{S}key{S}the{S}file{S}is{S}reused{S}by' docs/CONTRIBUTING.md",
     f"grep -qzE 'null{S}where{S}a{S}commit{S}recorded{S}none' docs/CONTRIBUTING.md",
    ]
    s = s[:start] + "\n".join(lines) + "\n" + s[end:]
    p.write_text(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 812 2>&1 | grep -E '"passed"|warnings|problems' -A2 | head
Exit: 0
Stages: 0 0 0
Output:
          "passed": true,
          "timed_out": false,
          "timeout": 300,
    --
      "passed": true,
      "timed_out": false,
      "base": "ce5387093eef706cc795125b9f206caa709579d4",
      "problems": [],
      "warnings": [
        "checks.md: ## The records docs say the reuse rule: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"

### Call 59

Command:
    uv run --quiet --script scripts/sdlc.py accept 812 2>&1 | grep -E '"passed"|"warnings"|"problems"' -A1 | tail -6
Exit: 0
Stages: 0 0 0
Output:
      "passed": true,
      "timed_out": false,
    --
      "problems": [],
      "warnings": []
    }

### Call 60

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests; git status --short
Exit: 0
Output:
    E501 Line too long (113 > 100)
        --> tests/test_change_records.py:1146:101
         |
    1144 |         ["host-1:1", None, "nit", "context", "wrong", None, None, None, None, None],
    1145 |     ], rows
    1146 |     rows = _records(root, capsys, FIXED_SQL.replace("order by change, bug", "order by severity desc"))[1]["rows"]
         |                                                                                                     ^^^^^^^^^^^^^
    1147 |     assert rows == [["host-1:2", None, "high", "2026-09-01", None, None, "host-1:1"],
    1148 |                     ["host-1:2", None, None, None, None, None, None]], rows  # fmt: skip
         |

    Found 2 errors.
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/change_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_change_records.py
    ?? .sdlc/work/

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/change_records.py")
    s = p.read_text()
    old = '''back to, and guards the one query a person runs on the file: opened read-only, under an authorizer that allows
    reads, selects and functions but `load_extension`, one statement, at most `ROWS_SHOWN` rows.'''
    new = '''back to, and guards the one query a person runs on the file: opened read-only, under an
    authorizer that allows reads, selects and functions but `load_extension`, one statement, at most
    `ROWS_SHOWN` rows.'''
    assert old in s; s = s.replace(old, new); p.write_text(s)
    p = Path("tests/test_change_records.py")
    s = p.read_text()
    old = '''    rows = _records(root, capsys, FIXED_SQL.replace("order by change, bug", "order by severity desc"))[1]["rows"]'''
    new = '''    by_severity = FIXED_SQL.replace("order by change, bug", "order by severity desc")
        rows = _records(root, capsys, by_severity)[1]["rows"]'''
    assert old in s; s = s.replace(old, new); p.write_text(s)
    EOF
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
      --> scripts/change_records.py:64:17
       |
    63 | # its own name, or for a token count the short name the trailer writes (`metrics.TOKEN_KEYS`).
       - STAGE_FIELDS = {
       -     c: c.removeprefix("tokens_") for c in (c.split()[0] for c in TABLES["stage"][2:])
       - }
    64 + STAGE_FIELDS = {c: c.removeprefix("tokens_") for c in (c.split()[0] for c in TABLES["stage"][2:])}
    65 | REVIEW_COUNTS = tuple(c.split()[0] for c in TABLES["review"][2:])
       |

    1 file would be reformatted, 264 files already formatted

### Call 62

Command:
    uv run --group dev ruff format scripts/change_records.py && uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests && git diff --stat
Exit: 0
Output:
    1 file reformatted
    All checks passed!
    265 files already formatted
     docs/CONTRIBUTING.md         |   2 +-
     docs/FEATURES.md             |   2 +-
     docs/REFERENCE.md            |  59 ++++-
     scripts/change_records.py    | 103 +++++++-
     scripts/metrics.py           |  29 ++-
     scripts/retro.py             | 379 +++++++++++++++++++++++-----
     tests/test_change_records.py | 574 ++++++++++++++++++++++++++++++++++++++++++-
     7 files changed, 1042 insertions(+), 106 deletions(-)
    [This command modified 1 file you've previously read: scripts/change_records.py. Call Read before editing.]

### Call 63

Command:
    uv run --group dev python - <<'EOF' 2>&1 | tail -8
    import importlib.util, time
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("s", "scripts/sdlc.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    home = m.main_root(Path("."))
    cfg = m.load_config(home)[0]
    r = m.retro
    for name, f in [("code", lambda: r._code_digest(r.RECORDS_CODE)), ("hosts", lambda: r._records_hosts_key(home)), ("key", lambda: r._records_key(home, cfg, r._kept_cases(home)[1]))]:
        t = time.perf_counter(); v = f(); print(name, round(time.perf_counter() - t, 3), "s", (str(v)[:20] if v is not None else None))
    t = time.perf_counter(); v = r._vocabulary(home); print("vocab", round(time.perf_counter()-t, 3))
    EOF
Exit: 0
Output:
    code 0.003 s 3558c025f6a1a60e6fc3
    hosts 0.506 s {'list': '~/projects
    key 0.385 s 6f8c0716ee1ccb81d04c
    vocab 0.001

### Call 64

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 812 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
                "def given(stage):\n    return stage\n"
                "def called(folder):\n    return sdlc._stage(folder)\n"
                "def writes(rec):\n    rec['stage'] = 'test'\n"
                'def other(rec):\n    """Its stage."""\n    return rec[\'tier\']\n'
            )
            assert lifecycles.found_in("board", sample, _reads) == {
                "board.key", "board.got", "board.given", "board.called",
            }  # fmt: skip
            named = [name for group in NAMES.values() for name in group.split()]
            lists = (READERS, RUN_IN_EVERY_STAGE, named, PASSES_ON)
            assert sum(map(len, lists)) == len(set().union(*lists)), "a function is in two lists"
            left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), *lists)
    >       assert not left, "\n".join(left)
    E       AssertionError: change_records.reviewed reads the state: list it
    E       assert not ['change_records.reviewed reads the state: list it']

    tests/test_stage_lifecycle.py:952: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out
    1 failed, 12590 passed, 95 skipped in 750.06s (0:12:30)

### Call 65

Command:
    grep -n "^def _reads" -A25 tests/test_stage_lifecycle.py; grep -n "^PASSES_ON\|^READERS\|^RUN_IN_EVERY_STAGE" -A3 tests/test_stage_lifecycle.py; grep -n "change_records\|retro\._stage_rows\|metrics\." tests/test_stage_lifecycle.py | head
Exit: 0
Stages: 0 0
Output:
    906-    a name given it, those written there or in a collection the name compared with was given, in
    907-    the function or, from `shared`, at the top of its script."""
    908-    own = _assigned(fn)
    909-    stages = {name for name, value in own.items() if _is_stage(module, value)
    910-              and not any(isinstance(n, ast.Compare) for n in ast.walk(value))}  # fmt: skip
    676:READERS = {
    677-    "sdlc.cli_status": (_both(_shown), _cells(
    678-        (("Needs you", "Needs you"), "- spike ship"), (("Planned", "Designing"), "plan"),
    679-        (("Designing", "Designing"), "design"), (("Building", "Building"), "build"),
    --
    797:RUN_IN_EVERY_STAGE = {
    798-    "factory._start_out": "R18, as `start`", "patch_round.patch_offer": "R18, as `patch`",
    799-    "sdlc.analyze": "R18, beside `artifact_gaps()`", "factory.cmd_stage": "R14, R15",
    800-    "sdlc.cmd_ship": "R14, R16", "sdlc.cmd_drop": "R14",
    --
    841:PASSES_ON = {
    842-    "sdlc._stage": "reads the `stage:` line, for the rest to ask of",
    843-    "sdlc._by_state": "gives a record with no column yet to `column()`",
    844-    "sdlc._change_lines": "prints it on the change's line in `status`",
    886:    """Whether a function reads a change's stage. `metrics.py`'s own `STAGES` are the parts of a

### Call 66

Command:
    sed -n 836,884p tests/test_stage_lifecycle.py; grep -n "def _is_stage" -A15 tests/test_stage_lifecycle.py
Exit: 0
Output:
                return True
        return False


    871:def _is_stage(module: str, node: ast.AST) -> bool:
    872-    """Whether expression `node` holds a change's stage: a `stage` name, key or parameter, a call
    873-    of `sdlc._stage()` (never `landing._stage()`, which stages a file), or a close's `kind`."""
    874-    for n in ast.walk(node):
    875-        name = getattr(n, "id", getattr(n, "attr", None))
    876-        if isinstance(n, ast.Constant) and n.value == "stage" or name == "stage":
    877-            return True
    878-        if name == "_stage" and module in ("sdlc", "board", "closing", "land_change", "retro"):
    879-            return True
    880-        if name == "kind" and module in ("closing", "land_change"):
    881-            return True
    882-    return False
    883-
    884-
    885-def _reads(module: str, fn: ast.AST) -> bool:
    886-    """Whether a function reads a change's stage. `metrics.py`'s own `STAGES` are the parts of a

### Call 67

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_stage_lifecycle.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ....................................................                     [100%]
    52 passed in 105.06s (0:01:45)

### Call 68

Command:
    git diff scripts/retro.py | sed -n 1,400p | grep "^[+-]" | grep -v "^+++\|^---" | head -330 | tail -200
Exit: 0
Stages: 0 0 0 0 0 0
Output:
    +    a checkout."""
    -    tmp = where / f"{RECORDS_FILE}.{os.getpid()}.tmp"
    -    try:
    -        tmp.unlink(missing_ok=True)
    -        conn = sqlite3.connect(tmp)
    +    key = _records_key(home, cfg, cases)
    +    conn = _records_reused(path, key)
    +    rebuilt = conn is None
    +    if rebuilt:
    -            _records_conn(home, cfg, cases, conn, _records_hosts(home))
    -            conn.commit()
    -        finally:
    -            conn.close()
    -        os.replace(tmp, path)
    -    except (OSError, sqlite3.Error) as e:
    -        tmp.unlink(missing_ok=True)
    -        return sdlc._refused(f"records: the file could not be built, and the old one stays: {e}")
    -    conn = change_records.open_read_only(path)
    +            _records_write(home, cfg, cases, path, key)
    +        except (OSError, sqlite3.Error) as e:

### Call 69

Command:
    git grep -n "sdlc-retro-cases\|TEST_CASES\|test cases it read\|keeps the test\|writes nothing but" -- docs README.md scripts/retro.py skills | head -20
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:522:out. Only you run it, since its paths must stay out of anything committed. It writes nothing but,
    docs/REFERENCE.md:3220:case's id, file, seconds and whether it was skipped, with the day, in `sdlc-retro-cases.json` in
    docs/REFERENCE.md:3716:`--paths <path>…` keeps the test files and units under those paths, matched as `[review]` lists
    scripts/retro.py:3854:# The fields of a test case `retro.test_times` gave that `TEST_CASES` keeps: its id
    scripts/retro.py:3861:TEST_CASES = "sdlc-retro-cases.json"
    scripts/retro.py:3907:    """Keep `_times()`'s cases as `TEST_CASES` for `day` (811 R7). Nothing without cases, so a
    scripts/retro.py:3910:    path = _cases_path(home, TEST_CASES)
    scripts/retro.py:3915:    tmp = path.with_name(f"{TEST_CASES}.{os.getpid()}.tmp")
    scripts/retro.py:3925:    path = _cases_path(home, TEST_CASES)
    scripts/retro.py:8819:    (`_keep_tests()`, 674 R6) and the test cases it read (`_keep_cases()`, 811 R7). It reads

### Call 70

Command:
    sed -n 3205,3240p docs/REFERENCE.md
Exit: 0
Output:
    the git common dir (state like the CI cache, never in a tree); a `failed` or `unset` reading
    leaves the kept one as it was. A guard entry names a case when it is the case's id, or the start
    of the id with `::` or `[` right after it (`tests.test_drafts` names every case of that class;
    `tests.test_drafts::test_keeps_one` that case and each of its parameters). A failed gate attempt
    names a case when the case's name and its file's stem, or its classname's last part where the case
    names no file, both stand as whole words on one kept line of the attempt's output. Each row gives
    the `test`, its `file`, whether it is a `guard`, `failed`, the recorded gate attempts naming it,
    and `last`, the change holding the newest of them, its close day and the `claude` and `models` it
    ran on (null with none). A guard no kept case matches is a row with `state: unmatched`. `coverage`
    counts the gate attempts recorded, those failed and those naming a test, and `note` says the
    figures undercount: a failure fixed before a gate, or found outside one, leaves no record, a gate
    keeps only the last lines of its output, and a test another test's output names is counted too. A
    test with no recorded failure is never called useless, and the list never holds every test that
    never failed. `state` is `unset` without `retro.test_times`, `none` with no gate attempt
    recorded, else `ok`. The report's `## Tests` section renders these after the times, as a table
    headed `| Test | Guard | Recorded gates failed | Last failed | Claude Code | Models |`, rebuilt from
    the cases kept on the report's day, then the coverage and the note; with `retro.test_times` unset,
    no cases kept that day, or no gate attempt, one "Nothing recorded" sentence.

    A suite that runs near the 600-second limit is better read from a report it already left: name a

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    old = '''headed `| Test | Guard | Recorded gates failed | Last failed | Claude Code | Models |`, rebuilt from
    the cases kept on the report's day, then the coverage and the note;'''
    new = '''headed `| Test | Guard | Recorded gates failed | Last failed | Claude Code | Models |`, over the
    cases kept on the report's day, then the coverage and the note. Both read the change records'
    file (`sdlc.py records`), rebuilt first when stale;'''
    assert old in s; s = s.replace(old, new); p.write_text(s)
    p = Path("scripts/retro.py")
    s = p.read_text()
    i = s.index("def cmd_retro(")
    print(s[i:i+900])
    EOF
Exit: 0
Output:
    def cmd_retro(
        root: Path, metrics: bool = False, report: bool = False, insights: bool = False
    ) -> int:
        """The retrospective's counts as JSON, each change's measured numbers only with `metrics`
        (their medians are always there), or with `report` the report `retro-commit` would write, as
        Markdown, or with `insights` each synthesis question and its figures (`retro_insights()`).
        Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6) and the test cases it read (`_keep_cases()`, 811 R7). It reads
        nothing outside the repo but, in the plugin's own repo with a host list, the listed host
        repos' history, by git reads alone (`hosts_figures()`)."""
        home = sdlc.main_root(root)
        cfg, _, parsed = sdlc.load_config(home)
        if report:
            # A draft there is previewed as `retro-commit` would render it; nothing i

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''    Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6) and the test cases it read (`_keep_cases()`, 811 R7). It reads'''
    new = '''    Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6) and the test cases it read (`_keep_cases()`, 811 R7), and, where its
        failure figures find the change records' file stale, that file (`_failures()`, 812 R11). It reads'''
    assert old in s; s = s.replace(old, new); p.write_text(s)
    EOF
    grep -n "and, where its" -A2 scripts/retro.py; grep -n "over the$" -A4 docs/REFERENCE.md | head -6
Exit: 0
Stages: 0 0
Output:
    8819:    (`_keep_tests()`, 674 R6) and the test cases it read (`_keep_cases()`, 811 R7), and, where its
    8820-    failure figures find the change records' file stale, that file (`_failures()`, 812 R11). It reads
    8821-    nothing outside the repo but, in the plugin's own repo with a host list, the listed host
    3236:headed `| Test | Guard | Recorded gates failed | Last failed | Claude Code | Models |`, over the
    3237-cases kept on the report's day, then the coverage and the note. Both read the change records'
    3238-file (`sdlc.py records`), rebuilt first when stale; with `retro.test_times` unset,
    3239-no cases kept that day, or no gate attempt, one "Nothing recorded" sentence.
    3240-
    --

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''    Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6) and the test cases it read (`_keep_cases()`, 811 R7), and, where its
        failure figures find the change records' file stale, that file (`_failures()`, 812 R11). It reads
        nothing outside the repo but, in the plugin's own repo with a host list, the listed host
        repos' history, by git reads alone (`hosts_figures()`)."""'''
    new = '''    Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6) and the test cases it read (`_keep_cases()`, 811 R7), and, where
        its failure figures find the change records' file stale, that file (`_failures()`, 812 R11).
        It reads nothing outside the repo but, in the plugin's own repo with a host list, the listed
        host repos' history, by git reads alone (`hosts_figures()`, `_records_hosts()`)."""'''
    assert old in s; s = s.replace(old, new); p.write_text(s)
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    old = '''cases kept on the report's day, then the coverage and the note. Both read the change records'
    file (`sdlc.py records`), rebuilt first when stale; with `retro.test_times` unset,
    no cases kept that day, or no gate attempt, one "Nothing recorded" sentence.'''
    new = '''cases kept on the report's day, then the coverage and the note. Both read the change records'
    file (`sdlc.py records`), rebuilt first when stale; with `retro.test_times` unset, no cases kept
    that day, or no gate attempt, one "Nothing recorded" sentence.'''
    assert old in s; s = s.replace(old, new); p.write_text(s)
    EOF
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    All checks passed!
    265 files already formatted
    [This command modified 2 files you've previously read: docs/REFERENCE.md, scripts/retro.py. Call Read before editing.]

### Call 74

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 812 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 75

Command:
    ls .sdlc/work/812-change-records-for-every-repo/build/; uv run --quiet --script scripts/sdlc.py accept 812 2>&1 | grep -E '"passed"|"warnings"' | tail -2; git status --short
Exit: 0
Output:
    base-shots.md
      "passed": true,
      "warnings": []
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/change_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_change_records.py
     M tests/test_stage_lifecycle.py
    ?? .sdlc/work/

### Call 76

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 812 2>&1 | tail -3; echo "exit $?"
Exit: 0
Output:
    812-change-records-for-every-repo: this code already passed an earlier check (2027-01-01T05:15:31Z), which the round's snapshot takes as its gate; nothing ran
    exit 0

## Run 2

Session: 5410a4bb-02fb-49ba-8624-45e1fa3a90e0
Task: fix

### Call 1

Command:
    grep -n "grep -qzE -- '-" .sdlc/work/812-change-records-for-every-repo/checks.md
Exit: 0
Output:
    23:grep -qzE -- '-[[:space:]]+`stage`:[[:space:]]+each[[:space:]]+`Sdlc-Stage`[[:space:]]+line' docs/REFERENCE.md
    24:grep -qzE -- '-[[:space:]]+`review`:[[:space:]]+one[[:space:]]+row[[:space:]]+a[[:space:]]+change' docs/REFERENCE.md
    25:grep -qzE -- '-[[:space:]]+`finding`:[[:space:]]+each[[:space:]]+finding' docs/REFERENCE.md
    26:grep -qzE -- '-[[:space:]]+`fixed_bug`:[[:space:]]+each[[:space:]]+bug[[:space:]]+a[[:space:]]+change[[:space:]]+fixed' docs/REFERENCE.md

### Call 2

Command:
    uv run --quiet --script scripts/sdlc.py accept 812 2>&1 | grep -E '"passed"|"warnings"|"problems"' -A1 | tail -5; uv run --quiet --script scripts/sdlc.py --help 2>&1 | grep -io "read-only[a-z -]*\|check-readonly\|readonly" | head -3
Exit: 0
Stages: 0 0 0
Output:
      "timed_out": false,
    --
      "problems": [],
      "warnings": []
    }
    read-only query on

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py accept 812 2>&1 | grep -c '"passed": true'; grep -n "follow symlinks" plugins/factory/scripts/*.py scripts/*.py | head -3
Exit: 0
Stages: 0 0
Output:
    2
    plugins/factory/scripts/landing.py:2791:    none of the flags that follow symlinks as it recurses (`GREP_FOLLOWS`, but for `ugrep`'s
    plugins/factory/scripts/landing.py:2834:                return f"`{word}` makes grep follow symlinks, which can lead out of the checkout"

### Call 4

Command:
    sed -n 2780,2800p plugins/factory/scripts/landing.py; grep -n "^def .*read_only\|^def check_refusal\|^def .*refus.*check\|def _readonly" plugins/factory/scripts/landing.py | head
Exit: 0
Stages: 0 0
Output:
        return None


    def read_only_command(text: str, checkout: Path) -> str | None:
        """Why the shell command `text`, a changed acceptance check, isn't on the read-only list
        (185 R5), or None when it is: every simple command in it (`_simple_commands()`) starts with
        one of `READ_ONLY_PROGRAMS`, named bare, with no `VAR=value` before it; `git` takes one of
        `READ_ONLY_GIT` as its very next word and none of `READ_ONLY_GIT_REFUSED`; each of `GREPS`
        none of the flags that follow symlinks as it recurses (`GREP_FOLLOWS`, but for `ugrep`'s
        `UGREP_EXTENSION`, any prefix of one of `GREP_FOLLOWS_LONG` grep would take for it, and
        `GREP_FOLLOWS_ACTION`) and none of ugrep's
        `GREP_REFUSED_LONG`, nor `---FILE`; and no word, nor an option's value (after `=`, or
        glued to a short option, or, for each of `GREPS`, to an `f` anywhere among joined short
        options, 764), is absolute, starts `~`, has a `..` component, or names an existing
        path that resolves outside `checkout`. That last rule sees only the paths the words name: a
        symlink out met by a program walking the tree itself is refused only by the grep flags above,
        grep being the one program on the list that can follow a link as it recurses. `text` must pass
        read both ways, its comments left out as the shell does and then kept as text, so a comment
    2769:def _path_refusal(word: str, checkout: Path) -> str | None:
    2786:def read_only_command(text: str, checkout: Path) -> str | None:

### Call 5

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, re
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("f", "plugins/factory/scripts/factory.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    text = Path(".sdlc/work/812-change-records-for-every-repo/checks.md").read_text()
    block = text.split("```sh\n", 1)[1].split("```", 1)[0]
    fn = getattr(m, "read_only_command", None) or m.landing.read_only_command
    print("whole block:", fn(block, Path(".").resolve()))
    for line in block.splitlines():
        why = fn(line, Path(".").resolve())
        if why: print(why, "|", line[:60])
    EOF
Exit: 0
Output:
    whole block: an empty command between separators

### Call 6

Command:
    grep -n "read_only_command(" plugins/factory/scripts/*.py | grep -v "def " | head; uv run --group dev python - <<'EOF'
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("f", "plugins/factory/scripts/factory.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    text = Path(".sdlc/work/812-change-records-for-every-repo/checks.md").read_text()
    block = text.split("```sh\n", 1)[1].split("```", 1)[0]
    fn = getattr(m, "read_only_command", None) or m.landing.read_only_command
    print("stripped:", fn(block.strip(), Path(".").resolve()))
    EOF
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:1120:    `read_only_command()` refuses, an open finding (378 R14), which no person has seen, an open
    plugins/factory/scripts/autopilot.py:1158:        if refused := factory.landing.read_only_command(check["command"], tree):
    plugins/factory/scripts/factory.py:5964:    """Each of change `folder`'s acceptance checks `landing.read_only_command()` refuses, as the
    plugins/factory/scripts/factory.py:5978:        if why := landing.read_only_command(command, root):
    plugins/factory/scripts/factory.py:11619:    checks' read-only list (`landing.read_only_command()`), or `sed -n` printing lines by number
    plugins/factory/scripts/factory.py:11656:            elif landing.read_only_command(shlex.join(words), here):
    plugins/factory/scripts/landing.py:40:`read_only_command()` passes and the approver judged harmless, never the approver alone) and
    plugins/factory/scripts/landing.py:2922:    `read_only_command()` (`off_list` names those that don't, which stops it before any agent),
    plugins/factory/scripts/landing.py:2950:        if why := read_only_command(c["command"], tree):
    plugins/factory/scripts/landing.py:2989:    check passes `read_only_command()`, run them through `sdlc.py accept`, as `factory.py
    stripped: None

### Call 7

Command:
    sed -n 5963,5985p plugins/factory/scripts/factory.py
Exit: 0
Output:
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
        """Write round `n`'s off-list record, vouched, one JSON line a check `off_list_checks()`

### Call 8

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("f", "plugins/factory/scripts/factory.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    root = Path(".").resolve()
    print(m.off_list_checks(root, root / ".sdlc/work/812-change-records-for-every-repo"))
    EOF
Exit: 0
Output:
    []

