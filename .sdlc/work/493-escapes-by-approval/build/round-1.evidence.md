# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 95cd8f63-4b4a-470a-a4e1-3f02766b9891
Task: build

### Call 1

Command:
    ls .sdlc/work/493-escapes-by-approval && cat .sdlc/work/493-escapes-by-approval/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    1. Add `_approval(rec)`, in the shape of `_way()` and `_hand()`. It returns the introducing
       change's `landed["by"]` when that is `person`, `auto` or `autopilot`; `shipped` for a readable
       `Close` with no `Sdlc-Landed`; and `unrecorded` otherwise. Add an `APPROVALS` tuple.
    2. In the escape rate, build `approval_of` beside `way_of` and `hand_of`, pass an `approval=` filter
       to `window_rate()`, and add `now["by_approval"]` over each class's window changes.
    3. In the rework block, add `by_approval` and `by_version`: each declared link counted under its
       reworked change's class or plugin version, over that class's or version's closed changes. The
       version rows reuse `_version_rates()`'s horizon and `shown`/`not_yet` rule, through a shared
       helper rather than a copy.
    4. Render both in the report's escapes and rework tables. Name the keys in `skills/retro/SKILL.md`
       Step 0's `bugs` and `process` bullets and in `docs/REFERENCE.md` *Retrospectives*.

    Tests, beside the existing ones: a scratch history with person, auto and autopilot landings and
    one hand ship across two plugin versions, a bug attributed to each, and a declared rework link.
    They pin each class's escapes and changes, the rework splits, a young version shown `not_yet`, and
    that `autopilot` is counted in neither `auto` nor `person`.
    ?? .sdlc/work/493-escapes-by-approval/
    7af3030c File 2026-12-20-31
    28d25bd9 Close 487-put-back-changes-and-quiet-notices
    f6b6bed0 A put-back change names its landing, notices are said once where they hold, and the train's git bound is remeasured

### Call 2

Command:
    wc -l scripts/retro.py && grep -n "_way\|_hand\b\|def _hand\|by_way\|by_hand\|by_version\|_version_rates\|_plugin_version\|ESCAPE_HORIZON\|def window_rate\|landed\|rework\|not_yet\|APPROVAL\|WAYS" scripts/retro.py | head -150
Exit: 0
Output:
    3700:        block = lead if ways["changes"][way] else {**lead, "missing_because": _no_way(way)}
    3704:        process["rework"]["per_change"], w["closed"])  # fmt: skip
    3718:    for way, said in CARD_WAYS.items():
    3723:        said = "Median dollars per landed change" + (f", tier {tier}" if tier else "")
    3756:    and paths, `days_open` and `release`; the dropped changes; the rework, the bugs, the Value band
    3758:    the process views, the metrics, the cost (`_cost()`'s one call, `_landed` popped into
    3759:    `by_way()`), the figures by way, autonomy, the pipeline, the workarounds and the spend; with
    3781:    rework, questions, unnamed = _rework(home, trunk, changes, bases, diffs)
    3792:    subtraction = _subtraction(home, cfg, since, changes, rows, rework)
    3793:    process = process_views(changes, dropped, rework, questions, bugs, since, today, previous)
    3794:    ways = by_way(changes, process["lead"], cost.pop("_landed"), bugs, since, today)
    3804:        "paths": paths, "diffs": diffs, "rework": rework, "questions": questions, "bugs": bugs,
    3807:        "cost": cost, "by_way": ways, "autonomy": autonomy, "spec": spec,
    4540:def _rework(
    4547:    """Retro's rework, from what people declared, and the questions blame raises beside it.
    4549:    A link is declared on a change's own `reworks:` line, or by a bug it fixed whose
    4550:    `Introduced by:` names a change: `{change, reworks, days, via}`, the earlier change anywhere in
    4551:    history (`dropped` when it never landed), whatever the gap. A question is what blame finds and
    4571:                "change": later["name"], "reworks": name, "via": [],
    4582:        for ident in rec.get("reworks") or []:

### Call 3

Command:
    sed -n 1000,1045p scripts/retro.py && sed -n 1980,2030p scripts/retro.py && sed -n 2210,2300p scripts/retro.py
Exit: 0
Output:
            "landing_catches": bugs.get("landing_catches") if factory else None,
            "cycle": None, "time": None, "wip": None, "capacity": None,
            # Each tier's reach for the person's minutes, over all its changes, measured or not, so a
            # null median says why even when `time` is None (189 R11).
            "response": {tier: _coverage(rows, _minutes_measured, _minutes_why)
                         for tier, rows in by_tier(changes).items()},
            "lead": lead_view(changes),
            "underneath": underneath(changes, previous),
            "by_hand": _by_hand_view(changes),
        }  # fmt: skip
        if not measured:
            return out
        out["cycle"] = {
            tier: {
                "n": len(rows),
                "elapsed": median([totals(c)["elapsed"] for c in rows]),
                "max": max(totals(c)["elapsed"] for c in rows),
                "agent": median([totals(c).get("agent") for c in rows]),
                "days_open": median([c.get("days_open") for c in rows]),
            }

### Call 4

Command:
    grep -n "def window_rate\|def _version_rates\|def _bugs\|\"by_version\"\|way_of\|hand_of" scripts/retro.py
Exit: 0
Output:
    2590:    versions = rate.get("by_version") or {}
    5446:    way_of = {by: _way(history[n]) if (n := introducer(by)) else "unknown" for _, by in attributed}
    5449:    hand_of = {by: _hand(history[n]) if (n := introducer(by)) else "unrecorded"
    5452:    def window_rate(
    5459:            and (way is None or way_of[by] == way)
    5460:            and (hand is None or hand_of[by] == hand)
    5558:            "by_version": by_version,
    5568:def _version_rates(

### Call 5

Command:
    sed -n 5340,5660p scripts/retro.py
Exit: 0
Output:
                row["wrong"] += f["disposition"] == "wrong"
        ranked = [s for s in order if s in rows] + sorted(set(rows) - set(order))
        return {s: rows[s] for s in ranked}, unknown


    # A finding's `Class:` when a landing round raised it (`factory.py`'s `finding_section()`).
    LANDING_CLASS_RE = re.compile(r"\blanding round \d+$")


    def _landing_catches(changes: list[dict], review) -> dict[str, int]:
        """How often a landing caught what a factory run's build rounds passed: `reviewed`, the
        window's changes whose findings.md holds any finding `By:` a factory role; `caught`, those of
        them holding an `important` one whose `Class:` names a landing round, `fixed` or `recorded`,
        each change once. A factory run that left no findings isn't counted, so the rate can only
        read high, never hide a catch."""
        reviewed = caught = 0
        for rec in changes:
            found = review(rec["name"])["findings"]
            if not any(f.get("by") in sdlc.AGENT_ROLES for f in found):
                continue

### Call 6

Command:
    sed -n 1195,1300p scripts/retro.py; grep -n '"landed"' scripts/sdlc.py scripts/metrics.py | head
Exit: 0
Output:
                "shipped": n - by["auto"] - by["person"] - by["autopilot"],
                "share": _share(by["auto"], n),
                "n": n,
            },
            "spurious_stops": {
                "build": get("mends", "build"),
                "landing": get("mends", "landing"),
                "changes": sum(1 for _, c in found if any(c["mends"].values())),
                "per_change": _share(mends, n),
                "n": n,
                # Each mend under every cause its record names (290): `unknown` before it was kept.
                "by_cause": _stop_order(causes, sdlc.factory_records.MEND_CAUSE_NAMES),
                "by_role": _stop_order(roles),
            },
            "looks": {
                **{k: get("looks", k) for k in sdlc.factory_records.LOOK_ASKED},
                "open": get("looks", "open"),
    scripts/sdlc.py:8679:            rec["metrics"] = rec["findings"] = rec["landed"] = None
    scripts/sdlc.py:8686:                rec["landed"] = (own or {}).get("landed")
    scripts/metrics.py:2228:    landed = (tip or {}).get("landed")

### Call 7

Command:
    sed -n 8650,8700p scripts/sdlc.py; sed -n 2215,2250p scripts/metrics.py
Exit: 0
Output:
        value = landed.get("unreviewed")
        if (isinstance(value, int) and value >= 0) or value == "unknown":
            summary["totals"]["unreviewed"] = value


    def in_change_trailers(done: dict, first_time: dict, spiked: dict | None) -> list[str]:
        """`rework()`, `happy()` and `spike()` as their own `Sdlc-*` lines, after `trailers()`' and
        apart from them, so those stay exactly as they were."""
        fields = {k: v for k, v in done.items() if k != "reviews"}
        lines = [f"Sdlc-Rework: {_pairs(fields)}"] if fields else []
        for role, r in sorted((done.get("reviews") or {}).items()):
            lines.append(f"Sdlc-Review: {_word(role)} {_pairs(r)}")
        lines.append(f"Sdlc-Happy: {_pairs(first_time)}")
        if spiked:
            lines.append(f"Sdlc-Spike: {_pairs(spiked)}")
        return lines


    def _word_text(value: str) -> str:
        """Coverage is a short phrase: kept readable, but never a path."""

### Call 8

Command:
    sed -n 4540,4640p scripts/retro.py; sed -n 3760,3800p scripts/retro.py
Exit: 0
Output:
        rework, questions, unnamed = _rework(home, trunk, changes, bases, diffs)
        bugs = bugs_retro(home, cfg, since, changes, today)
        cost = _cost(home, changes, dropped)
        pipeline = _pipeline(home, changes, previous)
        # The passes above read each change's records, once under `retro()`'s memo (429); what
        # follows reads tags, kept since 438, and the working tree, which `sdlc._git()` never keeps,
        # a change's `release` first.
        for rec in changes:
            rec["release"] = _release_of(home, cfg, rec["sha"], rec)
        value = value_band(home, cfg, since, changes, bases, paths)
        workarounds, unknown = _workarounds(home, cfg, since, changes, dropped, bases)
        subtraction = _subtraction(home, cfg, since, changes, rows, rework)
        process = process_views(changes, dropped, rework, questions, bugs, since, today, previous)
        ways = by_way(changes, process["lead"], cost.pop("_landed"), bugs, since, today)
        shown = _surface(home, cfg, changes, since) if surface else None
        last = _last_rows(home, since)
        harness, harness_problems = harness_figures(home)
        card = scorecard(
            process, autonomy, ways, cost, workarounds, shown if sdlc._own_repo(home) else None,
            last["scorecard"],

### Call 9

Command:
    grep -n "memo\|429" scripts/retro.py | head -30; grep -n "by_version\|by_hand\|by_way" skills/retro/SKILL.md docs/REFERENCE.md templates/retro.md | head -30
Exit: 0
Output:
    3785:    # The passes above read each change's records, once under `retro()`'s memo (429); what
    3817:@_memoised
    4936:@_memoised
    5487:    # The same bugs by the window their introducing change closed in (429 R1), whenever they
    5572:    left out) over an equal horizon (429 R5, R6): each version's closed changes, and the
    5700:    """Whether a review finding names an escaped bug (429 R7): the bug's text cites it, by its id
    5725:    fixed bug's text at its fixing change's own commit, before close retired it (429 R8)."""
    6925:@_memoised
    skills/retro/SKILL.md:70:  (closed and dropped, `by_way`, `tiers`, `dropped_at`, `escapes`, `prompts`, `metrics`), `busiest`
    skills/retro/SKILL.md:91:- `by_way`: the factory against the person's own changes, and those whose `Close` records no way
    skills/retro/SKILL.md:129:  (split by the introducing change's way in `window.by_way`, with `older`, those from changes
    skills/retro/SKILL.md:133:  the one before; and `rate.by_version`, by plugin version at close over `horizon_days` past each
    skills/retro/SKILL.md:395:   `hosts.all.by_way.factory`, with `hosts.read.read` as its `n` and the note that it is one
    skills/retro/SKILL.md:397:   `hosts.busiest` beside this repo's `by_way` where the cost of building by hand is in question.
    docs/REFERENCE.md:1773:window (with `window.by_way`, the same rate for each way: the bugs whose introducing change was
    docs/REFERENCE.md:1780:`rate.by_version`, by the plugin version each change closed with, the bugs reported within
    docs/REFERENCE.md:1805:`by_way` compares the factory's changes with the person's. A change's way is its `Close` commit's
    docs/REFERENCE.md:1812:(`bugs.rate.window.by_way`) gives all three ways. `cost` gives each way `tokens`, the median of
    docs/REFERENCE.md:2025:window, however long ago it landed. `factory` and `by_hand` say how many of each closed; a change
    docs/REFERENCE.md:2122:`runs/machine-use.jsonl`, `build/land-accept.md` and `conflicts.md`) and from its `Sdlc-Landed`. `factory` and `by_hand` are as in `autonomy`; a change built by hand is in

### Call 10

Command:
    sed -n 2440,2480p scripts/retro.py; sed -n 2560,2625p scripts/retro.py; sed -n 3395,3510p scripts/retro.py
Exit: 0
Output:
                )  # fmt: skip
            )
        if not process["cycle"] and process["lead"]["measured"]:
            values["cycle"] = _lead_text(process["lead"])
        if scored:
            speed = [
                values["cycle"], "Throughput by week:\n\n" + values["throughput"],
                "Where the time went:\n\n" + values["time"],
                "Work in progress and capacity:\n\n" + values["capacity"],
                _by_way_text(ways) if ways else "",
                _pipeline_speed_text(pipeline, w),
            ]  # fmt: skip
            quality = [
                "Escapes:\n\n" + values["escapes"], "Rework:\n\n" + values["rework"],
                _pipeline_quality_text(pipeline), _spec_text(figures.get("spec")),
            ]  # fmt: skip
            values.update(
                scorecard=_scorecard_text(
                    card, value, process, spend, metrics, cost, figures.get("harness")
                ),

### Call 11

Command:
    grep -rln "by_version\|by_hand\b" tests | head; grep -n "def test.*by_version\|def test.*by_hand\|def test.*version_rate\|def test.*rework" tests/*.py | head -30
Exit: 0
Output:
    tests/test_factory_loop.py:243:def test_changes_rework_until_the_rounds_run_out(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:688:def test_a_change_is_verified_before_any_rework(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1231:def test_rework_hands_the_builder_its_cheap_nits(tmp_path) -> None:
    tests/test_factory_loop.py:1305:def test_a_round_with_only_nits_is_never_reworked(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1539:def test_a_snapshot_says_what_the_rework_changed(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2008:def test_a_person_step_still_reworks(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2219:def test_a_rework_round_an_answer_adds_to_reviews_in_full(tmp_path, capsys, monkeypatch) -> None:
    tests/test_metrics.py:696:def test_a_revise_chosen_in_a_dialog_counts_as_rework(tmp_path) -> None:
    tests/test_metrics.py:1134:def test_a_clean_change_is_happy_at_every_stage_with_no_rework() -> None:
    tests/test_metrics.py:1145:def test_a_circling_change_counts_each_kind_of_rework() -> None:
    tests/test_metrics.py:1224:def test_a_failed_check_in_test_is_a_test_rework_not_a_build_one() -> None:
    tests/test_metrics.py:1235:def test_a_spike_and_the_way_back_are_never_rework(path: list[str]) -> None:
    tests/test_metrics.py:1266:def test_the_factorys_rework_comes_from_its_files_and_its_builders_edits() -> None:
    tests/test_metrics.py:2460:def test_the_spec_line_leaves_rework_alone() -> None:
    tests/test_metrics.py:2916:def test_by_hand_names_each_stage_a_step_ran_outside_its_skill() -> None:
    tests/test_metrics.py:2937:def test_the_by_hand_trailer_round_trips() -> None:
    tests/test_retro.py:407:def test_rework_is_what_a_later_change_declares_whatever_the_gap(tmp_path: Path) -> None:
    tests/test_retro.py:422:def test_a_reworks_id_naming_no_change_is_a_problem(tmp_path: Path) -> None:
    tests/test_retro.py:570:def test_a_fixed_bug_s_introducer_is_rework_merged_with_a_declared_link(tmp_path) -> None:
    tests/test_retro.py:1383:def test_retro_reads_rework_within_each_change_apart_from_follow_up_rework(tmp_path) -> None:

### Call 12

Command:
    sed -n 1,140p tests/test_bugs.py | head -160; sed -n 1060,1200p tests/test_bugs.py; grep -n "by_hand" tests/test_bugs.py tests/test_retro.py | head
Exit: 0
Output:
        root = _repo(tmp_path)
        _reviewed(root, "001-start", "src/drafts.py", FINDINGS, TRAILER)
        _reviewed(root, "002-list", "src/list/view.py", None, TRAILER)
        out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
        assert out["important"] == [
            {"change": "001-start", "id": "F1", "pass": "correctness",
             "title": "A draft saved twice keeps two",
             "class": "a write with no check for the row it replaces", "disposition": "fixed",
             "by": None}
        ]  # fmt: skip
    tests/test_bugs.py:770:                "by_hand": {
    tests/test_bugs.py:1032:    new = ("by_way", "by_hand", "older", "unplaced")  # the readings beside it, pinned on their own
    tests/test_retro.py:3734:def test_autonomy_counts_are_none_for_a_change_built_by_hand() -> None:
    tests/test_retro.py:4195:    assert (out["factory"], out["by_hand"]) == (0, 2)
    tests/test_retro.py:4268:        "factory": 2, "by_hand": 0, "escalations": zero,
    tests/test_retro.py:4310:    assert (out["factory"], out["by_hand"]) == (3, 1)
    tests/test_retro.py:4362:        "factory": 2, "by_hand": 0, "escalations": zero,
    tests/test_retro.py:4429:        "factory": 2, "by_hand": 0, "escalations": zero, "asked": asked,
    tests/test_retro.py:5403:def _by_hand(root: Path, name: str, tokens: tuple[int, int, int], **kw) -> None:
    tests/test_retro.py:5428:    _by_hand(root, "002-draft-titles", (100, 50, 10), closed="2026-10-10")

### Call 13

Command:
    sed -n 720,800p tests/test_bugs.py; sed -n 1020,1040p tests/test_bugs.py; grep -n "Sdlc-Landed" tests/test_retro.py | head -5; sed -n 400,425p tests/test_retro.py
Exit: 0
Output:
    def test_rework_is_what_a_later_change_declares_whatever_the_gap(tmp_path: Path) -> None:
        """R3: a `reworks:` line is the signal; three changes adding to one file are not rework."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", closed="2026-10-02", files=("src/drafts.py",))
        _close(root, "002-keep-one-draft", closed="2026-10-09", files=("src/drafts.py",))
        _close(root, "003-draft-titles", closed="2026-10-22", files=("src/drafts.py",),
               reworks="[001]")  # fmt: skip
        out = _retro(root)
        assert out["rework"] == [
            {"change": "003-draft-titles", "reworks": "001-reopen-drafts", "via": ["reworks"],
             "days": 20}
        ]  # fmt: skip
        assert out["rework_questions"] == [], "appending to a shared file touches nothing"


    def test_a_reworks_id_naming_no_change_is_a_problem(tmp_path: Path) -> None:
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", reworks="[099]")
        out = _retro(root)

### Call 14

Command:
    grep -n "^def _close\|^def _retro\|^def _repo\|^def _factory" tests/test_retro.py; sed -n "$(grep -n '^def _close' tests/test_retro.py | cut -d: -f1),+60p" tests/test_retro.py
Exit: 0
Output:
        text = intent or INTENT.format(
            id=nid, slug=slug, tier=tier, impact=impact, created=created, title=slug.replace("-", " ")
        )
        if idea:
            text = text.replace("idea:\n", f'idea: "{idea}"\n', 1)
        if reworks:
            text = text.replace("idea:", f"reworks: {reworks}\nidea:", 1)
        if fixes:
            text = text.replace("idea:", f"fixes: {fixes}\nidea:", 1)
        if proposed:
            text = text.replace("idea:", f"proposed: {proposed}\nidea:", 1)
        (folder / "intent.md").write_text(text, encoding="utf-8")
        for rel in (*(files or (f"{slug}.txt",)), *rewrite):
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            kept = path.read_text() if path.exists() and rel not in rewrite else ""
            path.write_text(f"{kept}{name}\n", encoding="utf-8")
        for rel, body in (texts or {}).items():
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)

### Call 15

Command:
    sed -n 60,86p tests/test_retro.py; sed -n 146,175p tests/test_retro.py; grep -n "Introduced by" tests/test_retro.py | head -5; sed -n 565,600p tests/test_retro.py
Exit: 0
Output:
        rows = {r["reworks"]: r["via"] for r in _retro(root)["rework"]}
        assert rows == {
            "001-reopen-drafts": ["reworks", "bug 2026-10-05-1"],
            "002-draft-titles": ["bug 2026-10-06-1"],
        }


    def test_escape_rate_is_split_by_the_introducing_change_s_way(tmp_path: Path) -> None:
        """176 R7: each escape carries its introducer's way, `unknown` when history doesn't hold it;
        the window's rate is split by way over each way's closed changes, null with none, and the
        split's escapes sum to the window's."""
        root = _repo(tmp_path)
        _filed(root, "# Inbox\n\n## [2026-10-07-1] [bug] Drafts lose titles\n\nWhat happens.\n\n"
                     "Severity: low\nIntroduced by: 099\n\n")  # fmt: skip
        _close(root, "001-reopen-drafts", trailers=("Sdlc-Mode: factory",))
        _close(root, "002-draft-titles", trailers=("Sdlc-Mode: manual",))
        fixes = (
            "Sdlc-Mode: manual",
            "Sdlc-Fixes: 2026-10-05-1 severity=high reported=2026-10-05 introduced_by=001",
            "Sdlc-Fixes: 2026-10-06-1 severity=low reported=2026-10-06 introduced_by=002-draft-titles",

### Call 16

Command:
    sed -n 600,640p tests/test_retro.py; grep -n "^def _filed" tests/test_retro.py
Exit: 0
Output:
        assert [c["fixes"] for c in _retro(root)["changes"]] == [["2026-10-01-1", "2026-10-02-1"], []]


    def test_counts_tiers_impacts_and_what_history_cannot_measure(tmp_path: Path) -> None:
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts", tier=1, impact="patch")
        _close(root, "002-keep-one-draft", tier=2, impact="minor")
        _close(root, "003-draft-titles", tier=2, impact="minor")
        out = _retro(root)
        assert out["tiers"] == {"1": 1, "2": 2}
        assert out["impacts"] == {"patch": 1, "minor": 2}
        assert any("findings caught at ship" in u["signal"] for u in out["unmeasured"])
        # 180 R13: a hand edit on a change's own branch has no shape history can tell apart.
        assert any(u["signal"] == "a change's own records edited by hand before it landed"
                   for u in out["unmeasured"])  # fmt: skip


    def test_releases_are_the_tags_since_the_last_retrospective(tmp_path: Path) -> None:
        root = _repo(tmp_path)
    3151:def _filed(root: Path, text: str) -> None:

### Call 17

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "approv or rework_links" 2>&1 | tail -15
Exit: 0
Output:
            """493: the escapes part gives the rate by approval, the rework part the links by approval
            and by version, the young version named on one line."""
            root = _repo(tmp_path)
            _approvals(root)
            text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    >       assert "| Introduced by a change approved by | Escapes | Changes | Rate |" in text
    E       assert '| Introduced by a change approved by | Escapes | Changes | Rate |' in "# Retrospective report\n\n> How the process ran from the start of history to 2026-10-24, from the numbers `/sdlc:clos...none |\n| Required fields | — | 0

    tests/test_retro.py:701: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_escapes_are_split_by_who_approved_the_landing
    FAILED tests/test_retro.py::test_rework_links_are_split_by_the_reworked_change_s_approval
    FAILED tests/test_retro.py::test_rework_links_by_version_follow_the_escape_horizon
    FAILED tests/test_retro.py::test_the_report_shows_the_approval_and_rework_splits
    4 failed, 402 deselected in 5.62s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "approv or rework_links" 2>&1 | grep -E "^E " | head -12
Exit: 0
Output:
    E       AttributeError: module 'sdlc_retro' has no attribute 'APPROVALS'
    E       KeyError: 'by_approval'
    E       KeyError: 'by_version'
    E       assert '| Introduced by a change approved by | Escapes | Changes | Rate |' in "# Retrospective report\n\n> How the process ran from the start of history to 2026-10-24, from the numbers `/sdlc:clos...none |\n| Required fields | — | 0

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old1 = '''    hand_of = {by: _hand(history[n]) if (n := introducer(by)) else "unrecorded"
                   for _, by in attributed}  # fmt: skip

        def window_rate(
            first: str | None, last: str | None, closed: int, way: str | None = None,
            hand: str | None = None,
        ):  # fmt: skip
            n = sum(
                (first is None or r >= first)
                and (last is None or r < last)
                and (way is None or way_of[by] == way)
                and (hand is None or hand_of[by] == hand)
                for r, by in attributed
            )'''
    new1 = '''    hand_of = {by: _hand(history[n]) if (n := introducer(by)) else "unrecorded"
                   for _, by in attributed}  # fmt: skip

        # And who approved its landing (493), `unrecorded` for one history doesn't hold.
        approval_of = {by: _approval(history.get(introducer(by) or "")) for _, by in attributed}

        def window_rate(
            first: str | None, last: str | None, closed: int, way: str | None = None,
            hand: str | None = None, approval: str | None = None,
        ):  # fmt: skip
            n = sum(
                (first is None or r >= first)
                and (last is None or r < last)
                and (way is None or way_of[by] == way)
                and (hand is None or hand_of[by] == hand)
                and (approval is None or approval_of[by] == approval)
                for r, by in attributed
            )'''
    assert s.count(old1) == 1
    s = s.replace(old1, new1)
    old2 = '''        h: window_rate(start, None, sum(_hand(c) == h for c in changes), hand=h) for h in HANDS
        }
    '''
    new2 = old2 + '''    # And by who approved the introducing change's landing, over that class's changes (493).
        now["by_approval"] = {
            a: window_rate(start, None, sum(_approval(c) == a for c in changes), approval=a)
            for a in APPROVALS
        }
    '''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "escapes_are_split_by_who" 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 405 deselected in 2.14s

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''    gone = {d["name"]: d["drop_date"] for d in sdlc.dropped_changes(home, None, trunk)}
        links: dict[tuple[str, str], dict] = {}
        problems: list[str] = []

        def link(later: dict, ident: str, why: str) -> bool:
            name = next((n for n in [*closed, *gone] if sdlc.names_change(n, ident)), None)
            if name is None:
                return False
            if name != later["name"]:
                row = links.setdefault((later["name"], name), {
                    "change": later["name"], "reworks": name, "via": [],
                    "days": sdlc._days_between(closed.get(name) or gone.get(name) or "",
                                          later["close_date"]),
                })  # fmt: skip
                if name not in closed:
                    row["dropped"] = True
                if why not in row["via"]:
                    row["via"].append(why)
            return True

        for rec in changes:
            for ident in rec.get("reworks") or []:
                if not link(rec, ident, "reworks"):
                    problems.append(f"{rec['name']}: reworks {ident!r} names no change")
            for bug_id, fixed in ((rec.get("metrics") or {}).get("fixes") or {}).items():
                by = str(fixed.get("introduced_by") or "")
                if by and by != "unknown":
                    link(rec, by, f"bug {bug_id}")

    '''
    new = '''    gone = {d["name"]: d["drop_date"] for d in sdlc.dropped_changes(home, None, trunk)}
        links, problems = _declared_links(changes, closed, gone)

    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''    questions = [hit for pair, hit in hits.items() if pair not in links]
        return list(links.values()), questions, problems
    '''
    new2 = '''    pairs = {(r["change"], r["reworks"]) for r in links}
        questions = [hit for pair, hit in hits.items() if pair not in pairs]
        return links, questions, problems


    def _declared_links(
        changes: list[dict], closed: dict[str, str], gone: dict[str, str]
    ) -> tuple[list[dict], list[str]]:
        """The rework links `changes` declare (`_rework()`'s rule, and the version split's over all
        history, 493): each change's `reworks:` ids and its fixed bugs' `Introduced by:`, resolved
        against the `closed` and dropped (`gone`) changes' close or drop dates, one link a pair with
        every reason, and a problem for each `reworks:` id naming no change."""
        links: dict[tuple[str, str], dict] = {}
        problems: list[str] = []

        def link(later: dict, ident: str, why: str) -> bool:
            name = next((n for n in [*closed, *gone] if sdlc.names_change(n, ident)), None)
            if name is None:
                return False
            if name != later["name"]:
                row = links.setdefault((later["name"], name), {
                    "change": later["name"], "reworks": name, "via": [],
                    "days": sdlc._days_between(closed.get(name) or gone.get(name) or "",
                                          later["close_date"]),
                })  # fmt: skip
                if name not in closed:
                    row["dropped"] = True
                if why not in row["via"]:
                    row["via"].append(why)
            return True

        for rec in changes:
            for ident in rec.get("reworks") or []:
                if not link(rec, ident, "reworks"):
                    problems.append(f"{rec['name']}: reworks {ident!r} names no change")
            for bug_id, fixed in ((rec.get("metrics") or {}).get("fixes") or {}).items():
                by = str(fixed.get("introduced_by") or "")
                if by and by != "unknown":
                    link(rec, by, f"bug {bug_id}")
        return list(links.values()), problems
    '''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    p.write_text(s)
    EOF
    grep -n "links\b" scripts/retro.py | sed -n 1,5p >/dev/null; uv run --group dev pytest -q tests/test_retro.py -k "rework" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_retro.py::test_rework_links_by_version_follow_the_escape_horizon
    FAILED tests/test_retro.py::test_the_report_shows_the_approval_and_rework_splits
    3 failed, 14 passed, 389 deselected in 13.04s

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    start = s.index("def _version_rates(")
    end = s.index("# Who a finding's `By:` says raised it")
    new = '''def _version_rates(
        history: dict[str, dict], attributed: list[tuple[str, str]], introducer, today: date
    ) -> dict:
        """The escape rate by plugin version at close (`_plugin_version()`, `mixed` and `unrecorded`
        left out) over an equal horizon (429 R5, R6): each version's closed changes, and the
        attributed bugs reported within `ESCAPE_HORIZON_DAYS` of their introducing change's close,
        by `_version_split()`'s rule. Over all history, since a version spans windows."""
        hits = [(introducer(by), reported) for reported, by in attributed]
        return _version_split(history, hits, today, "escapes", "rate")


    def _version_split(
        history: dict[str, dict], hits: list[tuple[str | None, str]], today: date, count: str,
        ratio: str,
    ) -> dict:  # fmt: skip
        """`hits` (a change's name, or None, and the day it was hit) counted under the plugin version
        the change closed with, over each version's closed changes in `history`, as `count` and its
        share as `ratio`: the escape rate's (`_version_rates()`) and the rework links' (493). A hit
        counts only within `ESCAPE_HORIZON_DAYS` of its change's close. A version is `shown` once its
        newest change closed that long before `today`, so every shown row has had the whole horizon
        on every change; a younger one is `not_yet`, with the day it gets there, and never a figure."""
        horizon = ESCAPE_HORIZON_DAYS
        of: dict[str, str] = {}
        rows: dict[str, dict] = {}
        for name, rec in history.items():
            version = _plugin_version(rec)
            if version in ("mixed", "unrecorded") or not rec.get("close_date"):
                continue
            of[name] = version
            row = rows.setdefault(version, {"changes": 0, "hits": 0, "newest": rec["close_date"]})
            row["changes"] += 1
            row["newest"] = max(row["newest"], rec["close_date"])
        for name, day in hits:
            if name not in of:
                continue
            days = sdlc._days_between(history[name]["close_date"], day)
            if days is not None and days <= horizon:
                rows[of[name]]["hits"] += 1
        shown, not_yet = [], []
        for version in sorted(rows, key=_version_order):
            row = rows[version]
            age = sdlc._days_between(row["newest"], today.isoformat())
            if age is not None and age >= horizon:
                shown.append(
                    {"version": version, "changes": row["changes"], count: row["hits"],
                     ratio: _share(row["hits"], row["changes"])}
                )  # fmt: skip
            else:
                reached = date.fromisoformat(row["newest"]) + timedelta(days=horizon)
                not_yet.append(
                    {"version": version, "changes": row["changes"], "from": reached.isoformat()}
                )
        return {"horizon_days": horizon, "shown": shown, "not_yet": not_yet}


    '''
    s = s[:start] + new + s[end:]
    p.write_text(s)
    EOF
    grep -n "def _share" scripts/retro.py && sed -n "$(grep -n 'def _share' scripts/retro.py | cut -d: -f1),+5p" scripts/retro.py
Exit: 0
Output:
    987:def _share(part: int, n: int) -> float | None:
    def _share(part: int, n: int) -> float | None:
        """`part / n` to two places, or None when there is nothing to divide by."""
        return round(part / n, 2) if n else None


    def _cost_why(c: dict, waste: bool = False) -> str:

### Call 22

Command:
    grep -rn "process_views(" scripts tests | grep -v "def " | head
Exit: 0
Output:
    scripts/retro.py:3811:    process = process_views(changes, dropped, rework, questions, bugs, since, today, previous)
    tests/test_retro.py:2606:    return sdlc.retro.process_views(changes, [], rework, [{}, {}], BUGS, since, date(2026, 10, 24))

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''def process_views(
        changes: list[dict], dropped: list[dict], rework: list[dict], questions: list[dict],
        bugs: dict, since: dict | None, today: date, previous: list[dict] | None = None,
    ) -> dict:  # fmt: skip
        """The retrospective's process views, the report's figures: cycle time, throughput, where the
        time went, how many changes ran at once and what that did to them, rework and escapes, and
        what ran underneath against `previous`, the last window's changes (`underneath()`). Only'''
    new = '''def rework_splits(
        changes: list[dict], rework: list[dict], history: list[dict], today: date
    ) -> dict:
        """The rework links split by the reworked (earlier) change (493), for `process.rework`:
        `by_approval`, the window's links (`rework`) under the reworked change's `_approval()` class
        (`unrecorded` for one history doesn't hold, a dropped one included), over that class's
        closed changes in the window, as `per_change` is over all of them; and `by_version`, every
        link `history` declares (`_declared_links()`), counted under the reworked change's plugin
        version within `ESCAPE_HORIZON_DAYS` of its close, by `_version_split()`'s rule."""
        of = {c["name"]: c for c in history}
        counts = Counter(_approval(of.get(r["reworks"])) for r in rework)
        by_approval = {}
        for a in APPROVALS:
            closed = sum(_approval(c) == a for c in changes)
            by_approval[a] = {"links": counts[a], "changes": closed,
                              "per_change": _share(counts[a], closed)}  # fmt: skip
        links, _ = _declared_links(history, {n: c["close_date"] for n, c in of.items()}, {})
        hits = [(r["reworks"], of[r["change"]]["close_date"]) for r in links]
        by_version = _version_split(of, hits, today, "links", "per_change")
        return {"by_approval": by_approval, "by_version": by_version}


    def process_views(
        changes: list[dict], dropped: list[dict], rework: list[dict], questions: list[dict],
        bugs: dict, since: dict | None, today: date, previous: list[dict] | None = None,
        splits: dict | None = None,
    ) -> dict:  # fmt: skip
        """The retrospective's process views, the report's figures: cycle time, throughput, where the
        time went, how many changes ran at once and what that did to them, rework (with `splits`,
        `rework_splits()`'s, beside its counts) and escapes, and
        what ran underneath against `previous`, the last window's changes (`underneath()`). Only'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''            "questions": len(questions),
            },
            "escapes": {'''
    new2 = '''            "questions": len(questions),
                **(splits or {}),
            },
            "escapes": {'''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    old3 = '''    process = process_views(changes, dropped, rework, questions, bugs, since, today, previous)
    '''
    new3 = '''    splits = rework_splits(changes, rework, sdlc.closed_changes(home, None, trunk), today)
        process = process_views(
            changes, dropped, rework, questions, bugs, since, today, previous, splits
        )
    '''
    assert s.count(old3) == 1
    s = s.replace(old3, new3)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "approv or rework_links" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E       assert '| Introduced by a change approved by | Escapes | Changes | Rate |' in "# Retrospective report\n\n> How the process ran from the start of history to 2026-10-24, from the numbers `/sdlc:clos...none |\n| Required fields | — | 0
    1 failed, 3 passed, 402 deselected in 4.49s

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''def _table(head: list[str], rows: list[list]) -> str:'''
    new = '''def _approval_text(bugs: dict | None) -> str:
        """The escape rate by who approved the introducing change's landing (493), a row each of
        `APPROVALS`; nothing before the split existed."""
        rate = ((bugs or {}).get("rate") or {}).get("window", {}).get("by_approval")
        if not rate:
            return ""
        rows = [[a, *(rate.get(a, {}).get(k) for k in ("escapes", "changes", "rate"))]
                for a in APPROVALS]  # fmt: skip
        return "\\n\\n" + _table(["Introduced by a change approved by", "Escapes", "Changes", "Rate"],
                                rows)  # fmt: skip


    def _rework_splits_text(rework: dict) -> str:
        """The rework links by the reworked change's approval and by its plugin version at close
        (493), the young versions named on one line, as the escape rate's are; nothing without the
        splits."""
        text = ""
        if approval := rework.get("by_approval"):
            text += "\\n\\n" + _table(
                ["Reworked change approved by", "Links", "Changes", "Links per change"],
                [[a, *(approval[a][k] for k in ("links", "changes", "per_change"))]
                 for a in APPROVALS],
            )  # fmt: skip
        versions = rework.get("by_version") or {}
        days = versions.get("horizon_days")
        if versions.get("shown"):
            text += (
                f"\\n\\nBy the reworked change's plugin version at close, the links declared within "
                f"{days} days of its close:\\n\\n"
                + _table(
                    ["Version", "Changes", "Links", "Links per change"],
                    [[r[k] for k in ("version", "changes", "links", "per_change")]
                     for r in versions["shown"]],
                )  # fmt: skip
            )
        if versions.get("not_yet"):
            named = ", ".join(f"{r['version']} (on {r['from']})" for r in versions["not_yet"])
            text += f"\\n\\nRework links not yet {days} days past their newest change: {named}."
        return text


    def _table(head: list[str], rows: list[list]) -> str:'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''            [[process["rework"][k] for k in ("links", "reworked", "per_change", "questions")]],
            ),
    '''
    new2 = '''            [[process["rework"][k] for k in ("links", "reworked", "per_change", "questions")]],
            ) + _rework_splits_text(process["rework"]),
    '''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    old3 = '''        + _by_hand_text(process.get("by_hand"), figures.get("bugs")),  # fmt: skip
    '''
    new3 = '''        + _by_hand_text(process.get("by_hand"), figures.get("bugs"))
            + _approval_text(figures.get("bugs")),  # fmt: skip
    '''
    assert s.count(old3) == 1
    s = s.replace(old3, new3)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "approv or rework_links" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    4 passed, 402 deselected in 4.73s

### Call 25

Command:
    uv run --group dev pytest -q -n 8 tests/test_bugs.py tests/test_retro.py 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Output:
    FAILED tests/test_bugs.py::test_retro_counts_no_bugs_as_nothing - AssertionEr...
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[5-5-2-2-flat]
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[4-5-1-3-unknown]
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[5-5-1-3-up]
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[5-4-1-3-unknown]
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[5-5-3-1-down]
    6 failed, 479 passed in 53.39s

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_bugs.py")
    s = p.read_text()
    old = '''                    for w in ("hand", "skill", "unrecorded")
                    },
                    "older": 0,'''
    new = '''                    for w in ("hand", "skill", "unrecorded")
                    },
                    "by_approval": {
                        w: {"escapes": 0, "changes": 0, "rate": None}
                        for w in ("person", "auto", "autopilot", "shipped", "unrecorded")
                    },
                    "older": 0,'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''    new = ("by_way", "by_hand", "older", "unplaced")  # the readings beside it, pinned on their own'''
    new2 = '''    # The readings beside it, pinned on their own.
        new = ("by_way", "by_hand", "by_approval", "older", "unplaced")'''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    p.write_text(s)
    EOF
    grep -n "def test_retro_counts_no_bugs_as_nothing\|def test_the_escape_rate_moves_against" tests/test_bugs.py
Exit: 0
Output:
    749:def test_retro_counts_no_bugs_as_nothing(tmp_path: Path) -> None:
    1030:def test_the_escape_rate_moves_against_the_window_before(

### Call 27

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "no_bugs_as_nothing or moves_against_the_window_before or by_version or short_of_the_horizon"
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 71 deselected in 12.13s

### Call 28

Command:
    sed -n 120,140p skills/retro/SKILL.md; grep -n "rework" skills/retro/SKILL.md | head; sed -n 1765,1790p docs/REFERENCE.md; grep -n "rework" docs/REFERENCE.md | sed -n 1,20p
Exit: 0
Output:
    `landing_catches` says how often a factory change's landing caught what its build rounds passed:
    1168:arbitrate and rework, each said `✓`, `now:` or nothing, and a `→ now: <step>` line under them;
    1170:under way (build, gate, reviews *n/m*, arbitrate, rework, approve) is read from the
    1752:rework (each change that fixed an earlier one, as declared on its intent's `reworks: [041]` line
    1753:or by a fixed bug's `Introduced by:`, with `rework_questions` beside it: lines an earlier change
    1825:`fix` when its intent's `fixes:` names a bug, its `reworks:` names a change, or a seed its `idea:`
    2080:`purpose`: `spec`, `build`, `rework` (a round after the run's first), `gate-fix`, `mend`,
    2084:change), `ejected` (a landing's run that ended by an ejection), or its purpose; `rework`,
    2098:`waste.rework_causes` splits the `rework` part by what sent the build back, from the records alone:
    2099:a `rework` run is shared among the reviewer roles of its round's `- KEPT:` lines in
    2103:and `arbitrate` runs are shared equally among the `rework`, `decided` and `direct` runs that sent
    2107:`rework` part), `minutes`, `runs`, `rounds` (each change's round sent back that gave it a share;
    2109:`n` is those with a rework run, and a change is measured when none of its rework is
    2113:lines say how far `cost per landed change`, `waste share` and `rework by cause` rest, and its
    2211:or more declared rework links (C `reworks` B, which `reworks` A), oldest first; blame's questions
    2238:pipeline's gates and landing), *Quality* (escapes, who found what, rework, and the pipeline's red
    2296:rework links per closed change, the escape rate, the person's median response by tier, questions
    2367:(`{{cycle}}`, `{{throughput}}`, `{{time}}`, `{{capacity}}`, `{{rework}}`, `{{escapes}}`) still
    2617:`Sdlc-Spike`, never as rework.
    2776:branch. Retro's sizes, the rework `final` counts and `bugs --introduced` measure a change from

### Call 29

Command:
    sed -n 84,96p skills/retro/SKILL.md; sed -n 1748,1760p docs/REFERENCE.md
Exit: 0
Output:
      `templates["retro.md"]`; `sdlc.py retro --report` prints it.
    - `by_way`: the factory against the person's own changes, and those whose `Close` records no way
      (`unknown`, never guessed), from `Sdlc-Mode` alone: each way's closed `changes`, `lead` (median
      and 85th percentile), `throughput` (closed per week), `cost` (median tokens for both sides, and
      median dollars where `costs.jsonl` recorded them, each with `missing_because`; a hand-built
      change is missing dollars, never $0) and `escapes` (the escape rate over that way's changes).
      Every figure has its `n`; a small `n` is a hint, not a verdict.
    `sdlc.py status` says **Retro due** after `retro.after_releases` releases since the last one (2
    by default), or after any major release, and never runs it for you. `sdlc.py retro` counts, from
    history, everything since the last `Retrospective YYYY-MM-DD` commit: the changes closed and
    dropped (tier, impact, size, days open, the first paragraph of each problem, what they cost),
    rework (each change that fixed an earlier one, as declared on its intent's `reworks: [041]` line
    or by a fixed bug's `Introduced by:`, with `rework_questions` beside it: lines an earlier change
    wrote that a later one replaced, found by blame and asked about, never counted), open changes and
    seeds, release tags, the size of each skill, and what each change cost, from its `Close` commit's
    trailers. Its `origins` count the window's closed changes by their intent's `origin:` line, each a
    list of names: `host`, `self`, and `unknown` for a change with no line (every change closed before
    the line existed), with `n` the changes closed; the skill reads the `host` ones as evidence from
    use in another repo, and says nothing of origins when every change is `unknown`. Its `bugs` are
    the bugs reported, fixed and retired in the window, by severity and

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/retro/SKILL.md")
    s = p.read_text()
    old = '''  (split by the introducing change's way in `window.by_way`, with `older`, those from changes'''
    new = '''  (split by the introducing change's way in `window.by_way`, and by who approved its landing in
      `window.by_approval`: `person`, `auto`, `autopilot`, `shipped` (no `Sdlc-Landed`) and
      `unrecorded`, each apart, never folded together; with `older`, those from changes'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old2 = '''  `rework` and `escapes`. The four timed views'''
    new2 = '''  `rework` (its counts, with `by_approval`, the window's links by the reworked change's approval
      over that class's closed changes, and `by_version`, every declared link within `horizon_days`
      of the reworked change's close by its plugin version, `shown` or `not_yet` as `rate.by_version`
      is) and `escapes`. The four timed views'''
    assert s.count(old2) == 1; s = s.replace(old2, new2)
    p.write_text(s)

    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    old = '''built that way, over that way's changes closed in the window, null with none) and the one'''
    new = '''built that way, over that way's changes closed in the window, null with none, and
    `window.by_approval`, the same for who approved the introducing change's landing, from its
    `Sdlc-Landed: by=`: `person`, `auto`, `autopilot`, `shipped` when its commit has no
    `Sdlc-Landed`, or `unrecorded` when history holds no `Close` for it, never folded together) and
    the one'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old2 = '''wrote that a later one replaced, found by blame and asked about, never counted), open changes and'''
    new2 = '''wrote that a later one replaced, found by blame and asked about, never counted; `process.rework`
    splits the links by the reworked change, `by_approval` over each approval class's closed changes
    in the window, and `by_version` over every declared link in history within 28 days of the
    reworked change's close, by the plugin version it closed with, a version `shown` or `not_yet` as
    `rate.by_version`'s), open changes and'''
    assert s.count(old2) == 1; s = s.replace(old2, new2)
    p.write_text(s)
    EOF
    git diff --stat
Exit: 0
Output:
     docs/REFERENCE.md     |  12 ++-
     scripts/retro.py      | 210 +++++++++++++++++++++++++++++++++++++++-----------
     skills/retro/SKILL.md |   9 ++-
     tests/test_bugs.py    |   7 +-
     tests/test_retro.py   |  93 ++++++++++++++++++++++
     5 files changed, 281 insertions(+), 50 deletions(-)

### Call 31

Command:
    uv run --group dev ruff check scripts/retro.py tests/test_retro.py tests/test_bugs.py && uv run --group dev ruff format --check scripts/retro.py tests/test_retro.py tests/test_bugs.py
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> scripts/retro.py:2535:18
         |
    2534 |                 ["Version", "Changes", "Links", "Links per change"],
         -                 [[r[k] for k in ("version", "changes", "links", "per_change")]
         -                  for r in versions["shown"]],
    2535 +                 [
    2536 +                     [r[k] for k in ("version", "changes", "links", "per_change")]
    2537 +                     for r in versions["shown"]
    2538 +                 ],
    2539 |             )  # fmt: skip
         |

    1 file would be reformatted, 2 files already formatted

### Call 32

Command:
    uv run --group dev ruff format scripts/retro.py && git diff scripts/retro.py | grep -c "^[+-]"
Exit: 0
Output:
    1 file reformatted
    214
    [This command modified 1 file you've previously read: scripts/retro.py. Call Read before editing.]

### Call 33

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 493
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/493-escapes-by-approval/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 34

Command:
    uv run --group dev pytest -q tests/test_retro.py tests/test_bugs.py -k "approv or rework_links or rework or no_bugs_as_nothing or moves_against_the_window_before or by_version or short_of_the_horizon"
Exit: 0
Output:
    ...........................                                              [100%]
    27 passed, 458 deselected in 23.37s

## Run 2

Session: 95cd8f63-4b4a-470a-a4e1-3f02766b9891
Task: mend
Replaced: d9b3f99141129893

### Call 1

Command:
    uv run --group dev ruff check scripts/retro.py tests/test_retro.py tests/test_bugs.py
Exit: 0
Output:
    All checks passed!

### Call 2

Command:
    uv run --group dev ruff format --check scripts/retro.py tests/test_retro.py tests/test_bugs.py
Exit: 0
Output:
    3 files already formatted

