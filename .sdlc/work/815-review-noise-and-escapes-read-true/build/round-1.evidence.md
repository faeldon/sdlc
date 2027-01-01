# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4430de20-c430-46ec-9436-57311b818242
Task: build

### Call 1

Command:
    ls .sdlc/work/815-review-noise-and-escapes-read-true && cat .sdlc/work/815-review-noise-and-escapes-read-true/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    and values, and each gains a note: `by report date; <k> of <n> from changes closed earlier`, with
    each way's own counts, or nothing extra when there were no escapes.

    The Quality, Autonomy and Tradeoffs questions get these rows already, since each bundle carries its
    pillar's. Give Autonomy's bundle the new row too, so its escape rates are never read without it. The
    sentence under the escapes table says which count it compares.

    **Tests**, each seen failing first:

    - each mark's disposition, a `same` of a kept finding and of a dropped one, a drop with no mark, and
      a round with no trial record unchanged;
    - a bug reported after the previous window ended is in `previous` and not in `previous_at_end`;
    - a window whose older bugs are all reported late gives `Escape rate` up and the new row not up;
    - each note, and that every existing row's name, value, last and trend are as they were;
    - the next retrospective reads the new row back from the report;
    - each of the three bundles holds both rates.
    ?? .sdlc/work/
    be3896a1 Close 813-save-questions-for-the-retrospective
    4de9d7f1 A repo saves its own questions, and the retrospective answers them
    85bb37a6 Close 814-one-reading-of-who-made-each-edit

### Call 2

Command:
    grep -n "def agent_findings\|def read_verified\|trial_marks\|def _disposition" plugins/factory/scripts/*.py scripts/*.py | head -40; grep -n "by_close\|previous\b\|RATE_MIN_CHANGES\|Escape rate" scripts/retro.py | head -80
Exit: 0
Stages: 0 0
Output:
    3471:        f"{said(by_close['window'], True)}, {said(by_close['previous'], False)}."
    3595:        row("Escape rate", lambda w: cell(esc[w]["rate"], esc[w]["changes"])),
    3626:    now, before = under["window"], under["previous"]
    4621:                        ("the last", pipeline["gates"]["previous"])):  # fmt: skip
    4760:    both = f"attempts this window {shares('window')}, the last {shares('previous')}."
    5258:              for k in ("reported", "fixed", "days_to_fix", "rate", "previous", "trend")]],
    5487:    both, or when either side rests on fewer than `RATE_MIN_CHANGES`."""
    5490:    if min(n, last[1]) < RATE_MIN_CHANGES:
    5537:    add("Quality", "headline", "Escape rate", "per change", esc["rate"], w["closed"], esc,
    5538:        {"last": esc["previous"], "trend": esc["trend"]})  # fmt: skip
    5551:        add("Autonomy", "guardrail", f"Escape rate, {said}", "per change", got["rate"],
    5624:    previous = _previous_window(home, trunk, since)
    5632:    pipeline = _pipeline(home, changes, previous, counts)
    5645:        changes, dropped, rework, questions, bugs, since, today, previous, splits
    5662:        "previous": previous, "value": value, "process": process,
    7516:    if before and min(now["changes"], before["changes"]) >= RATE_MIN_CHANGES:
    7533:    by_close = {
    7535:        "previous": close_rate(before_names) if before_names is not None else None,
    7590:            "previous": before,
    7592:            "by_close": by_close,

### Call 3

Command:
    sed -n 7400,7620p scripts/retro.py
Exit: 0
Output:
    def _version_rates(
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

### Call 4

Command:
    sed -n 5440,5620p scripts/retro.py
Exit: 0
Output:
        (`experience_last`, 190 R9) and test figures (`tests_last`, 674 R7), from the same read of its
        report. Each closed change keeps
        its `problems`, which `retro()` pops; `problems` here are what the passes found. Read-only."""
        trunk = cfg["git"]["base"]
        since = sdlc.last_retrospective(home, trunk)
        start = sdlc.window_start(since)
        changes = sdlc.closed_changes(home, start, trunk)
        fixed_bugs(home, changes)
        bases: dict[str, str | None] = {}
        rows: dict[str, list] = {}
        paths: dict[str, list[str]] = {}
        for rec in changes:
            # A change ships as one commit or several, and its size is all of them: its branch from
            # where it started. Without that start, the last commit still says what it touched.
            bases[rec["name"]], rows[rec["name"]] = _change_rows(home, rec)
            paths[rec["name"]] = [path for path, _, _ in rows[rec["name"]]]
            rec["days_open"] = sdlc._days_between(rec["created"], rec["close_date"])
        dropped = sdlc.dropped_changes(home, start, trunk)
        # And those dropped through a pull request, which no commit records (590 R14).
        if issued := _issue_dropped(home, cfg, since):

### Call 5

Command:
    sed -n 3040,3080p scripts/retro.py; echo ----; sed -n 3440,3480p scripts/retro.py; echo ----; grep -n '"escapes"\]\|\["escapes"\]\|escapes.*by_way\|def by_way\|def _bundle\|bundle' scripts/retro.py | head -60
Exit: 0
Stages: 0 0
Output:
    30:an insight bundle or a report, and nothing from a host is pooled with this repo's own figures: a
    3170:def by_way(
    3462:        n, closed = r["escapes"], r["changes"]
    3585:    tput, esc = ways["throughput"], ways["escapes"]
    3664:        ("lead time", process["lead"]), ("escape rate", process["escapes"]),
    5257:            [[_said(process["escapes"][k], unread.get("bugs.reported") if k == "reported" else None)
    5328:            "Escapes:\n\n" + values["escapes"], "Rework:\n\n" + values["rework"],
    5536:    esc = process["escapes"]
    5550:        got = ways["escapes"][way]
    8804:# bundle also gets its pillar's scorecard rows (Tradeoffs all of them), `process.window` and
    8807:# bundle also gets `hosts.state`, `hosts.why` and `hosts.read` (`INSIGHT_EVERY`), and its pillar's
    8836:# The paths every bundle carries, whatever its pillar.
    8838:# Under a path a bundle names, what it never carries: the host's indicator rows.
    8919:def insight_bundles(out: dict, questions: list[dict], own: bool) -> list[dict]:
    8925:    bundles = []
    8941:        bundles.append({**q, "data": data})
    8942:    return bundles
    9025:    figures (`insight_bundles()`), and `problems`, the question doc's. The figures are `retro()`'s
    9026:    with every host command list emptied, so none runs and no output of one is in a bundle.
    9033:        "questions": insight_bundles(out, questions, sdlc._own_repo(home)),

### Call 6

Command:
    sed -n 8795,8945p scripts/retro.py; sed -n 3170,3240p scripts/retro.py
Exit: 0
Output:
                way: {
                    "closed": len(of[way]),
                    "weeks": round(weeks, 1),
                    "per_week": round(len(of[way]) / weeks, 2) if days >= 7 else None,
                    "why": None if days >= 7 else "window under a week",
                }
                for way in WAYS
            },  # fmt: skip
            "cost": {way: cost(way) for way in WAYS},
            "escapes": {way: escapes(way) for way in WAYS},
        }


    # Where a retrospective's report is committed, under the host's `.sdlc/`, one a day.
    RETROS = "retros"


    def report_rel(today: date) -> str:
        """The report `retro-commit` writes for `today`, as a repo path."""
        return f"{sdlc.HOST_DIR}/{RETROS}/{today.isoformat()}.md"

### Call 7

Command:
    sed -n 3221,3330p plugins/factory/scripts/factory.py; echo -----; sed -n 5640,5790p plugins/factory/scripts/factory.py; echo ----; sed -n 2480,2560p scripts/run_records.py
Exit: 0
Output:
        an `approver` row that began before the run's first landing step (`land_sinces()`), the mark
        close's lead time takes as `ready`; else None. It reads no clock."""
        rows = timed_rows(_text_or_empty(folder / COSTS))
        started = min(r[0] for r in rows).timestamp() if rows else builder_started(folder)
        if started is None:
            return None
        ended = None
        if decided and stage in ("test", "shipped", "dropped"):
            sinces = land_sinces(_text_or_empty(folder / LAND_TIMES))
            landing = min(sinces) if sinces else None
            done = [r[1] for r in rows if r[2] == "approver" and (landing is None or r[0] < landing)]
            ended = max(done).timestamp() if done else None
        return {"started": started, "ended": ended}


    def _reply_note(lines: list[str], rel: str, unrun: dict[str, str]) -> dict:
        """A review reply's note: its verdict word, `CHANGES` with its count, `UNRUN` for one the
        `UNRUN` note lists, or `no verdict`, as `card_reading()` reads each."""
        if rel in unrun:
            return {"note": "UNRUN", "tone": None}

### Call 8

Command:
    sed -n 40,80p plugins/factory/scripts/trial.py; sed -n 400,470p plugins/factory/scripts/trial.py; grep -n "TRIAL_MARK" scripts/run_records.py | head; grep -n "read_verified(" plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
        """Round 1's rework sessions' cost (R16), from a change's `costs.jsonl`: the rows of the
        `rework` task for round 1, as `run_records.parse_costs()` totals them."""
        lines = []
        for line in costs.splitlines():
            with suppress(ValueError):
                row = json.loads(line)
    2452:TRIAL_MARKS = ("important", "minor", "false", "spec")
    2453:TRIAL_MARK_RE = re.compile(r"^(important|minor|false|spec|same (C\d+))\s*:")
    2498:    by id: `{"kept", "mark", "same"}`, `mark` one of `TRIAL_MARKS`, `same` for a join (`same` then
    2510:        mark = TRIAL_MARK_RE.match(ident.group(2))
    plugins/factory/scripts/factory.py:3006:        verified, wrong = read_verified(
    plugins/factory/scripts/factory.py:3176:    file's line order. The arbitrate prompt and `read_verified()` both number from here, so an id
    plugins/factory/scripts/factory.py:3221:def read_verified(
    plugins/factory/scripts/factory.py:12303:        # Each kept change in the reviewer's own words, as `read_verified()` resolved it: the
    plugins/factory/scripts/landing.py:5252:    verified, wrong = factory.read_verified(
    plugins/factory/scripts/landing.py:5385:    (`read_verified()`). None when that round kept nothing, or its `verified.md` is missing or
    plugins/factory/scripts/landing.py:5394:        verified, wrong = factory.read_verified(path / factory.run_records.VERIFIED, k, reviews)
    plugins/factory/scripts/patch_round.py:678:        verified, wrong = factory.read_verified(
    plugins/factory/scripts/run_state.py:370:        _, wrong = factory.read_verified(
    plugins/factory/scripts/trial.py:881:    """`read_verified()`'s hook (R12): each `code` answer of `answers` given its `mark`, and the

### Call 9

Command:
    sed -n 875,930p plugins/factory/scripts/trial.py; sed -n 2990,3030p plugins/factory/scripts/factory.py; grep -n "def _resolve\b\|def _resolve(" -A30 plugins/factory/scripts/factory.py | head -50
Exit: 0
Stages: 0 0
Output:
    3209-        return match[2], ""
    3210-    if any(a[1:] == (role, text) for a in asked):
    3211-        return text, ""
    3212-    lead = _change_lead(text)
    3213-    leads = [a[2] for a in asked if a[1] == role and lead and _change_lead(a[2]) == lead]
    3214-    if len(leads) == 1:
    3215-        return leads[0], ""
    3216-    if len(leads) > 1:
    3217-        return None, f"{text}, whose lead {lead} {len(leads)} of {role}'s changes open with"
    3218-    return None, f"{text}, which no review of {label} asks for"
    3219-
    3220-
    3221-def read_verified(
    3222-    path: Path, n: int, reviews: dict, where: str | None = None, trial_record: dict | None = None
    3223-) -> tuple[dict | None, list[str]]:
    3224-    """The arbiter's `KEPT` and `DROPPED` lines for round `n`, or None before it answered. Each
    3225-    answer is resolved to the change it names (`_resolve()`) and carries the reviewer's text, so
    3226-    every reader sees the change as it was asked. Every `CHANGE:` the round's `CHANGES` verdicts
    3227-    ask for is answered exactly once, and every answer names one: anything else is a problem, so
    3228-    no change is reworked or dropped unread. `where` names the file in a problem: a build round's

### Call 10

Command:
    cat templates/findings.md | head -40; grep -n "intentional" plugins/factory/scripts/factory.py | head; grep -n "wrong.*why\|is recorded as\|\`wrong\`" plugins/factory/README.md docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
    > `## Evidence` section: each command on a `$ ` line, then the tail of its output.

    ## F1. [<important|nit|pre-existing>] [<correctness|contract|cost|context>] <what's wrong>

    <What's wrong and what it breaks, in a sentence or two.>

    Evidence: <path:line, read, never guessed from a name>
    Class: <the kind of mistake, and whether it appears elsewhere>
    Disposition: <open|fix|fixed|recorded|wrong|intentional|minor>
    Fix: <the exact change, for fix; otherwise delete this line>
    Reason: <why, for wrong, intentional or minor; otherwise delete this line>
    608:> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
    plugins/factory/README.md:458:  shown, as ship's `wrong` does; each undone note carried to the
    docs/REFERENCE.md:2408:touches, said on a `Fix:` line), then `fixed`, `recorded` (as a nit or a bug), or `wrong`,
    docs/REFERENCE.md:2956:source (`ship`, `fresh`, then each factory role) the findings by rank, those answered `wrong`, and
    docs/REFERENCE.md:3835:  `wrong`, `intentional` or `recorded`). It never says which finding concerned which bug: no
    docs/REFERENCE.md:4066:those were answered `wrong`, then `agents`: how many findings a factory run's agents left in the
    docs/REFERENCE.md:4068:`passes_wrong`, how many of those were answered `wrong`. Every other key counts ship's own alone
    docs/REFERENCE.md:4119:Where a change's finding came from is recorded as `Sdlc-Origin: host` or `Sdlc-Origin: self`, from
    docs/REFERENCE.md:4291:Where a change started is recorded as `Sdlc-Base: <sha>`: the base branch's tip just before close

### Call 11

Command:
    grep -n "dropped.*wrong\|wrong.*dropped\|drops.*wrong\|as \`wrong\`" plugins/factory/README.md docs/*.md README.md plugins/factory/scripts/*.py scripts/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:5684:    the last landing round kept it and no later one followed; one it dropped is `wrong` with its
    plugins/factory/scripts/factory.py:9382:    it, a file holding any words, which is never dropped or attached to the wrong line."""
    plugins/factory/scripts/trial.py:357:            wrong.append((ident, "is dropped but marked important"))

### Call 12

Command:
    grep -n "wrong" plugins/factory/README.md | head -20; grep -n "Escape rate\|by_close\|escapes from changes closed" docs/REFERENCE.md | head -20
Exit: 0
Stages: 0 0
Output:
    458:  shown, as ship's `wrong` does; each undone note carried to the
    1384:nothing and asks nothing (the scope is wrong, a premise of the spec doesn't hold), is a
    1682:                                once, By: its role, as fixed, recorded, wrong (the arbiter's
    2129:`- LEAVE: <seed> — fixed|wrong|off-goal — <what shows it>` lines anywhere. The script refuses a
    2131:empty reason, a fixed or wrong LEAVE citing no path that exists, a seed it didn't give, or more WAVE
    2219:the seeds left for you as already fixed or wrong, every call it made, each budget and what spent
    2947:it or from no closed change; `rate.by_close`, the same bugs counted by the window their
    3060:- **Escape rate:** none; it rests on every closed change.

### Call 13

Command:
    sed -n 1675,1690p plugins/factory/README.md; sed -n 2935,2960p docs/REFERENCE.md; grep -n "scorecard\|Scorecard" docs/REFERENCE.md | head -30
Exit: 0
Stages: 0 0
Output:
    `findings.md`, or one that no longer parses, whose review's `problems` say which sections, each
    with its `by`. `review_sources` compares the two ways of building from the one record: for each
    source (`ship`, `fresh`, then each factory role) the findings by rank, those answered `wrong`, and
    the changes it reviewed, counted from every `findings.md` in the window; a change with none read
    is in `review_unknown`, never a review that found nothing. The report gives one line per source.
    `landing_catches` says how often a factory change's landing caught what its build rounds passed:
    `reviewed`, the window's changes with any finding a factory role raised, and `caught`, those of
    1319:`retro.md` needs its `## Scorecard` and `## Indicators` sections and `{{scorecard}}` and
    1320:`{{indicators}}`, or the next retrospective has no table to compare its scorecard and indicators
    2990:never a zero for missing data, and the report gives one sentence each, opening its *Scorecard*
    3057:  same per tier, over every change of that tier, so the scorecard's median response says why it
    3063:after the pillar table in *Scorecard*, gives one *Coverage* line per headline, giving the changes it
    3512:After the window's sentence it opens with the scorecard (`## Scorecard`): the Value band (work mix,
    3572:`sdlc.py retro`'s `scorecard` is that table: `rows`, each with its `pillar` (Speed, Quality,
    3598:scorecard rows (every row for Tradeoffs), `process.window`, `process.underneath` and
    3640:Override the template in `.sdlc/templates/`: an override without its `## Scorecard`, `## Spend` or
    3641:`## Indicators` section and their `{{scorecard}}`, `{{spend}}` and `{{indicators}}` is reported as
    3642:breaking after an update, since the next retrospective reads the scorecard and indicator tables
    3645:without one just doesn't show it. An override without `{{scorecard}}` renders as before, its `{{window}}` holding the
    3818:header the next retrospective reads back (the scorecard's, the indicators', the tests', the

### Call 14

Command:
    sed -n 3560,3605p docs/REFERENCE.md
Exit: 0
Output:
    `a hint: under half the changes`. Minutes are written to one decimal place, so a short median
    response isn't flattened to a whole minute; the first retrospective after 189 compares against its
    predecessor's whole-minute values, so a response row's trend there can move by rounding alone.
    `last` is the same row's value in the last retrospective's committed report, read back from its
    table as the indicators are (the escape rate keeps `process.escapes`' own `previous` and `trend`),
    and `trend` is `up`, `down` or `flat` against it, the value compared as the table writes it,
    `unknown` with no `last` or when either side rests on fewer than five changes. The report and the
    JSON come from one function, so they never disagree.

    **Insights.** `## Insights` answers the synthesis questions: one per pillar from the plugin's
    `guide/insights.md`, Value, Speed, Quality, Autonomy, Cost, Simplicity and Tradeoffs, and any your
    `docs.insights` adds. `sdlc.py retro --insights` prints each question (`title`, `pillar`,
    `question`) with its `data`: only the figures of `retro`'s output that pillar is given, its
    scorecard rows (every row for Tradeoffs), `process.window`, `process.underneath` and
    `hosts.read` (with `hosts.state`, or `hosts.why` when unmeasured), and
    `problems`, your question doc's. It writes nothing and runs no host command: the figures are
    counted with `retro.evidence`, `retro.indicators` and `retro.test_times` emptied, and no bundle
    holds their output. `/sdlc:retro` gives each question to its own `sdlc:insight` agent at once
    (`Read`, `Grep` and `Glob` alone), which returns one shape, fixed by the script and never by a
    question doc:

### Call 15

Command:
    grep -ln "def test.*scorecard\|scorecard(" tests/*.py plugins/factory/tests/*.py 2>/dev/null; grep -n "by_close" tests/*.py | head; grep -ln "agent_findings" tests/*.py plugins/factory/tests/*.py 2>/dev/null
Exit: 0
Output:
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 16

Command:
    grep -rln "scorecard(\|by_close\|agent_findings" tests | head; grep -rn "by_close" tests | head
Exit: 0
Stages: 0 0
Output:
    tests/test_land_question.py
    tests/test_retro.py
    tests/test_land_pr.py
    tests/test_bugs.py
    tests/test_trial.py
    tests/test_factory_loop.py
    tests/test_land_pr.py:1786:def test_a_patched_red_is_proposed_again_by_close_itself(tmp_path, fake, remote, capsys) -> None:
    tests/test_bugs.py:840:            "by_close": {"window": {"escapes": 0, "changes": 0, "rate": None}, "previous": None},
    tests/test_bugs.py:1134:def test_the_escape_rate_by_close_counts_bugs_by_their_change_s_window(tmp_path: Path) -> None:
    tests/test_bugs.py:1139:    assert rate["by_close"] == {
    tests/test_bugs.py:1228:def test_without_two_retrospectives_the_window_before_has_no_by_close_reading(
    tests/test_bugs.py:1234:    assert rate["by_close"] == {

### Call 17

Command:
    sed -n 820,850p tests/test_bugs.py; sed -n 1040,1260p tests/test_bugs.py
Exit: 0
Output:
    def test_without_two_retrospectives_there_is_no_window_before(tmp_path: Path) -> None:
        root = _repo(tmp_path)
        _close(root, "001-start", "src/a.py")
        _git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-10-01")
        rate = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]["rate"]
        assert rate["previous"] is None and rate["trend"] == "unknown"
        assert [r["date"] for r in sdlc.retrospectives(root, "main")] == ["2026-10-01"]


    def test_the_windows_important_findings_are_listed_and_the_unreviewed_counted(
        tmp_path: Path,
    ) -> None:
        root = _repo(tmp_path)
        _reviewed(root, "001-start", "src/drafts.py", FINDINGS, TRAILER)
        _reviewed(root, "002-list", "src/list/view.py", None, TRAILER)
        out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
        assert out["important"] == [
            {"change": "001-start", "id": "F1", "pass": "correctness",
             "title": "A draft saved twice keeps two",
             "class": "a write with no check for the row it replaces", "disposition": "fixed",

### Call 18

Command:
    grep -n "def test.*scorecard\|def _card\|scorecard(" tests/test_retro.py | head -30; grep -n "def test.*bundle\|insight_bundles" tests/test_retro.py | head
Exit: 0
Stages: 0 0
Output:
    7142:def _card(out: dict, own: bool = False, last: dict | None = None) -> dict:
    7143:    return sdlc.retro.scorecard(
    7153:def test_scorecard_rows_for_a_host_and_for_the_plugin(tmp_path: Path) -> None:
    7173:def _card_row(text: str, figure: str) -> list[str]:
    7208:def test_a_first_scorecard_has_no_last_and_no_trend(tmp_path: Path) -> None:
    7358:def test_the_scorecard_holds_the_value_band_table_and_trust_band_once(tmp_path: Path) -> None:
    7442:def test_an_override_without_the_scorecard_is_breaking() -> None:
    7513:def test_every_null_scorecard_row_names_its_reason(tmp_path: Path) -> None:
    6083:def test_the_cost_bundle_carries_rework_causes(tmp_path: Path) -> None:
    6089:    data = sdlc.retro.insight_bundles(out, [question], own=False)[0]["data"]
    9373:    data = sdlc.retro.insight_bundles(out, [question], own=False)[0]["data"]

### Call 19

Command:
    sed -n 7100,7360p tests/test_retro.py
Exit: 0
Output:
        return sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))


    def test_the_report_s_sections_come_in_order(tmp_path: Path) -> None:
        """184 R1: the template's `##` sections, in order, each with its one placeholder, and none
        left in the report."""
        template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
        assert re.findall(r"^## (.+)$", template, re.M) == SECTIONS
        for name in SECTIONS:
            assert _part(template, name).strip() == "{{" + name.lower() + "}}", name
        root = _repo(tmp_path)
        _factory_window(root)
        text = _report(root)
        assert re.findall(r"^## (.+)$", text, re.M) == SECTIONS
        assert "{{" not in text


    def test_the_scorecard_holds_the_value_band_table_and_trust_band_once(tmp_path: Path) -> None:
        """184 R2: the Value band, then the pillar table, then the Trust band, in `## Scorecard`;
        `## Window` is the window's sentence alone; the by-way table is Speed's."""

### Call 20

Command:
    grep -n "agent_findings\|def test" tests/test_trial.py | grep -n "agent_findings" ; grep -n "agent_findings" tests/test_trial.py tests/test_factory_loop.py | head
Exit: 0
Stages: 0 0
Output:
    15:774:    found = {f["text"]: f for f in factory.agent_findings(rounds)}
    tests/test_trial.py:774:    found = {f["text"]: f for f in factory.agent_findings(rounds)}
    tests/test_factory_loop.py:1207:    filed = [i["file"]["text"] for i in factory.agent_findings(_carried_rounds(root)) if i["file"]]
    tests/test_factory_loop.py:1238:    found = factory.agent_findings(rounds)
    tests/test_factory_loop.py:1250:        for i in factory.agent_findings(_carried_rounds(root))
    tests/test_factory_loop.py:1331:    assert [i["file"]["text"] for i in factory.agent_findings(rounds) if i["file"]] == [
    tests/test_factory_loop.py:3620:             factory.agent_findings(_carried_rounds(root), patched)}  # fmt: skip

### Call 21

Command:
    sed -n 680,800p tests/test_trial.py
Exit: 0
Output:
    ID = factory.trial.IDENTITY


    def _history(tmp_path: Path) -> Path:
        """A main checkout on `main` with one commit, where changes land and open."""
        root = tmp_path / "repo"
        root.mkdir(parents=True)
        (root / "README.md").write_text("a repo\n", encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root


    def _row(role: str, usd: float, seconds: int = 60, identity: str | None = ID, **more) -> str:
        row = {"session": f"s-{role}-{usd}-{seconds}", "role": role, "model": "opus",
               "cost_usd": usd, "duration_ms": seconds * 1000, **more}  # fmt: skip
        if identity:
            row["trial"] = identity
        return json.dumps(row)

### Call 22

Command:
    grep -n "^def finished\|^def asked_changes" -A14 plugins/factory/scripts/factory.py
Exit: 0
Output:
    3425-
    3426-def record_finished(root: Path, folder: Path, rounds: list[dict]) -> None:
    3427-    """Mark each build round a `verdicts --record` reading finds complete and has no mark yet,
    3428-    `FINISHED: <the reviewers it was complete against>`, vouched first and never written when the
    --
    3444:def finished(r: dict) -> bool:
    3445-    """Whether round `r`'s findings are read (747 R13): finished, by its mark or by being complete,
    3446-    and a landing round, which carries no mark, while it is complete."""
    3447-    return r.get("finished", r["complete"])
    3448-
    3449-
    3450-def _judge_rounds(
    3451-    root: Path,
    3452-    folder: Path,
    3453-    cfg: dict,
    3454-    run: dict,
    3455-    rounds: list[dict],
    3456-    first: int,
    3457-    listed: list[str],
    3458-    docs: list[str],

### Call 23

Command:
    sed -n 1,60p tests/test_trial.py; sed -n 660,682p tests/test_trial.py
Exit: 0
Output:
            elif role != "code":
                _review(root, 1, role, "VERDICT: PASS")
        _review(root, 1, "code", "VERDICT: CHANGES", *OURS)
        _stand_in(monkeypatch, [TWO], [])
        assert _code_review(root, capsys)[1]["trial"] == "filed"
        return root


    def _answer(root: Path, *lines: str) -> None:
        path = _folder(root) / "reviews" / "round-1" / "verified.md"
        path.write_text("".join(f"{x}\n" for x in lines), encoding="utf-8")


    GOOD = (
        "- KEPT: code: C1: important: the put-back drops its git errors",
        "- DROPPED: code: C2: same C1: the same fault — joined",
        "- DROPPED: code: C3: minor: twice is harmless — it writes the same bytes",
        "- DROPPED: code: C4: spec: the draft is lost — R3 says a draft may go",
        "- KEPT: security: C5: a token logged",
    )

### Call 24

Command:
    uv run --group dev pytest -q tests/test_trial.py -k "dropped_finding_is_recorded or minor_and_spec" 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
                asked[3]: ("wrong", "why 4"),
                asked[4]: ("wrong", "why 5"),
                asked[5]: ("fixed", "why 6"),
                asked[6]: ("intentional", "why 7"),
            }
    E       AssertionError: assert {'a.py:1: kep...'why 4'), ...} == {'a.py:1: kep...'why 4'), ...}
    E
    E         Omitting 3 identical items, use -vv to show
    E         Differing items:
    E         {'a.py:7: same as spec': ('wrong', 'why 7')} != {'a.py:7: same as spec': ('intentional', 'why 7')}
    E         {'a.py:6: same as kept': ('wrong', 'why 6')} != {'a.py:6: same as kept': ('fixed', 'why 6')}
    E         {'a.py:2: minor': ('wrong', 'why 2')} != {'a.py:2: minor': ('minor', 'why 2')}
    E         {'a.py:3: spec': ('wrong', 'why 3')} != {'a.py:3: spec': ('intentional', 'why 3')}
    E         Use -v to get more diff

    tests/test_trial.py:812: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_trial.py::test_minor_and_spec_findings_reach_notes_and_never_rework
    FAILED tests/test_trial.py::test_a_dropped_finding_is_recorded_by_its_mark - ...
    2 failed, 23 deselected in 1.35s

### Call 25

Command:
    grep -n "^NIT_REASON\|^PATCH_FIXED_REASON\|^DROP_WHY" plugins/factory/scripts/factory.py
Exit: 0
Output:
    461:DROP_WHY = " — "
    623:NIT_REASON = "raised by an agent; not weighed or filed"
    632:PATCH_FIXED_REASON = "fixed by patch round {round}, whose direction names it"

### Call 26

Command:
    sed -n 455,463p plugins/factory/scripts/factory.py
Exit: 0
Output:
            ),
            strict=True,
        )
    )
    # The person's answers that take a before-build step off the landing's list (R18).
    BEFORE_BUILD_SETTLED_RE = re.compile(r"^\s*(done|not needed)\b", re.I)
    DROP_WHY = " — "
    # An answer may open with its change's id, `C<n>`, as the arbitrate prompt numbers them
    # (`asked_changes()`), then say the change in its own words.

### Call 27

Command:
    uv run --group dev pytest -q tests/test_trial.py tests/test_factory_loop.py -k "dropped_finding_is_recorded or minor_and_spec or findings" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ........                                                                 [100%]
    8 passed, 278 deselected in 2.31s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_trial.py -k "dropped_finding_is_recorded" 2>&1 | grep -E "^E.*!=|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E         {'a.py:7: same as spec': ('wrong', 'why 7')} != {'a.py:7: same as spec': ('intentional', 'why 7')}
    E         {'a.py:6: same as kept': ('wrong', 'why 6')} != {'a.py:6: same as kept': ('fixed', 'why 6')}
    1 failed, 24 deselected in 0.19s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_trial.py -k "dropped_finding_is_recorded" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'a.py:1: kep... 'wrong', ...} == {'a.py:1: kep... 'wrong', ...}
    E
    E         Omitting 3 identical items, use -vv to show
    E         Differing items:
    E         {'a.py:3: spec': 'intentional'} != {'a.py:3: spec': 'wrong'}

### Call 30

Command:
    uv run --group dev pytest -q tests/test_trial.py -k "dropped_finding_is_recorded" 2>&1 | grep -E "^E .*!=|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E         {'a.py:3: spec': ('minor', 'why 3')} != {'a.py:3: spec': ('intentional', 'why 3')}
    E         {'a.py:7: same as spec': ('minor', 'why 7')} != {'a.py:7: same as spec': ('intentional', 'why 7')}
    1 failed, 24 deselected in 0.22s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_trial.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .........................                                                [100%]
    25 passed in 13.88s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "as_it_stood" 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'previous_at_end'
    1 failed, 123 deselected in 2.25s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_bugs.py 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'reported': ...ged': {}, ...} == {'reported': ...ged': {}, ...}
    E
    E         Omitting 13 identical items, use -vv to show
    E         Differing items:
    E         {'rate': {'window': {'escapes': 0, 'changes': 0, 'rate': None, 'by_way': {'factory': {'escapes': 0, 'changes': 0, 'rat...', 'by_close': {'window': {'escapes': 0, 'changes': 0, 'rate': None}, 'previous': None, 'previous_at_end': No
    E         Use -v to get more diff
    E       AssertionError: assert {'window': {'... 'rate': 0.0}} == {'window': {'... 'rate': 0.2}}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'previous_at_end': {'changes': 5, 'escapes': 0, 'rate': 0.0}}
    E         Use -v to get more diff
    E       AssertionError: assert {'window': {'...at_end': None} == {'window': {'...evious': None}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'previous_at_end': None}
    E         Use -v to get more diff
    3 failed, 121 passed in 27.20s

### Call 34

Command:
    sed -n 800,822p tests/test_bugs.py
Exit: 0
Output:
        root = _repo(tmp_path)
        out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]
        assert out == {
            "reported": {},
            "fixed": {},
            "retired": {},
            "triaged": {},
            "days_to_fix": {"median": None, "max": None},
            "open": [],
            "escapes": [],
            "unattributed": 0,
            "rate": {
                "window": {
                    "escapes": 0,
                    "changes": 0,
                    "rate": None,
                    "by_way": {
                        w: {"escapes": 0, "changes": 0, "rate": None}
                        for w in ("factory", "manual", "unknown")
                    },

### Call 35

Command:
    python3 - <<'EOF'
    p='tests/test_bugs.py'
    s=open(p).read()
    s=s.replace('''                "by_way": {
                        w: {"escapes": 0, "changes": 0, "rate": None}
                        for w in ("factory", "manual", "unknown")
                    },''','''                "by_way": {
                        w: {"escapes": 0, "changes": 0, "rate": None, "older": 0}
                        for w in ("factory", "manual", "unknown")
                    },''',1)
    s=s.replace('''            "by_close": {"window": {"escapes": 0, "changes": 0, "rate": None}, "previous": None},''','''            "by_close": {
                    "window": {"escapes": 0, "changes": 0, "rate": None},
                    "previous": None,
                    "previous_at_end": None,
                },''',1)
    s=s.replace('''        "previous": {"escapes": 1, "changes": 5, "rate": 0.2},
        }
    ''','''        "previous": {"escapes": 1, "changes": 5, "rate": 0.2},
            "previous_at_end": {"escapes": 0, "changes": 5, "rate": 0.0},
        }
    ''',1)
    s=s.replace('''        "window": {"escapes": 0, "changes": 1, "rate": 0.0},
            "previous": None,
        }''','''        "window": {"escapes": 0, "changes": 1, "rate": 0.0},
            "previous": None,
            "previous_at_end": None,
        }''',1)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_bugs.py 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    124 passed in 30.29s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "as_it_stood" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'escapes': 2..., 'rate': 0.4} == {'escapes': 1..., 'rate': 0.2}
    E
    E         Omitting 1 identical items, use -vv to show
    E         Differing items:

### Call 37

Command:
    grep -rn '\["escapes"\] ==\|"escapes": {"reported"\|escapes\"\]\) ==' tests | head
Exit: 0
Stages: 2 0
Output:
    ugrep: error: error at position 58
    \|"escapes": {"reported"\|escapes\"\]\) ==
                        mismatched ( )___/

### Call 38

Command:
    grep -rnF '["escapes"] ==' tests | head; grep -rnF '"days_to_fix": ' tests | grep -v bugs | head
Exit: 0
Stages: 0 0 0
Output:
    tests/test_retro_hosts.py:440:    assert w["escapes"] == {"fixes": 0, "reworks": 1}
    tests/test_retro_hosts.py:450:    assert a["escapes"] == {"fixes": 1, "reworks": 1}
    tests/test_retro.py:615:    assert sum(w["escapes"] for w in window["by_way"].values()) == window["escapes"] == 3
    tests/test_retro.py:661:    assert sum(a["escapes"] for a in window["by_approval"].values()) == window["escapes"] == 5
    tests/test_retro.py:715:    assert sum(p["escapes"] for p in window["by_panel"].values()) == window["escapes"] == 6
    tests/test_retro.py:3026:    assert out["escapes"] == {"reported": 1, "fixed": 1, "days_to_fix": 2, "rate": 0.25,
    tests/test_retro.py:9658:    assert out["bugs"]["rate"]["window"]["by_panel"]["by hand"]["escapes"] == 2
    tests/test_bugs.py:787:    assert out["escapes"] == [
    tests/test_bugs.py:1117:    assert out["rate"]["previous"]["escapes"] == 1
    tests/test_bugs.py:1118:    assert out["rate"]["window"]["escapes"] == 0, "a retired or unattributed bug never counts"
    tests/test_retro.py:2991:    "reported": {"high": 1}, "fixed": {"high": 1}, "days_to_fix": {"median": 2},
    tests/test_retro.py:3026:    assert out["escapes"] == {"reported": 1, "fixed": 1, "days_to_fix": 2, "rate": 0.25,

### Call 39

Command:
    sed -n 2985,3035p tests/test_retro.py
Exit: 0
Output:
            {"week": "2026-10-12", "tiers": {"1": 1}, "total": 1},
        ]
        assert out["cycle"]["1"] == {"n": 1, "elapsed": 120, "max": 120, "agent": 60, "days_open": 0}
        assert out["cycle"]["2"]["n"] == 2 and out["cycle"]["2"]["elapsed"] == 45
        assert out["time"]["sums"] == {"agent": 105, "response": 30, "away": 15, "blocked": 0}
        assert out["time"]["agent_share"] == 0.7
        assert out["wip"] == {"spans": 3, "median": 2, "max": 2}
        assert {k: r["n"] for k, r in out["capacity"].items()} == {"1": 1, "2": 2, "3+": 0}
        assert out["capacity"]["2"]["elapsed"] == 90
        assert out["rework"] == {"links": 1, "reworked": 1, "per_change": 0.25, "questions": 2}
        assert out["escapes"] == {"reported": 1, "fixed": 1, "days_to_fix": 2, "rate": 0.25,
                                  "previous": 0.0, "trend": "up",
                                  "coverage": {"measured": 4, "of": 4, "greyed": False},
                                  "missing_because": {}}  # fmt: skip


    def test_with_nothing_measured_the_timed_views_say_so_never_zero() -> None:
        """R2: unmeasured changes are counted where they can be, never as zeros where they can't."""
        out = _views([_rec("001-a", 1, "2026-10-05", None, None)])
        assert out["window"]["measured"] == 0 and out["throughput"][0]["total"] == 1

### Call 40

Command:
    grep -n "^def _close\|^def _repo\|^def _bug\|^def _inbox" -A16 tests/test_bugs.py | head -80
Exit: 0
Stages: 0 0
Output:
    103-    (root / ".sdlc").mkdir(exist_ok=True)
    104-    (root / ".sdlc" / "SDLC.md").write_text(
    --
    1194:def _closed_on(root: Path, name: str, day: str, monkeypatch, version: str | None) -> None:
    1195-    """`_close` on `day`, its `Close` carrying the plugin `version` it closed with, if any."""
    1196-    monkeypatch.setenv("GIT_COMMITTER_DATE", f"{day}T12:00:00")
    1197-    _close(root, name, f"src/{name}.py")
    1198-    if version:
    1199-        _git(root, "commit", "-q", "--amend", "-m", f"Close {name}", "-m",
    1200-             f"Sdlc-Runtime: plugin={version}")  # fmt: skip
    1201-    monkeypatch.delenv("GIT_COMMITTER_DATE")
    1202-
    1203-
    1204-def _versions(tmp_path: Path, monkeypatch) -> Path:
    1205-    """1.9.0's one change closed 2026-09-01, with bugs on day 28 and day 29 after; 1.10.0's
    1206-    closed 2026-10-15, ten days before the retrospective, with a bug the next day; and a change
    1207-    that recorded no version."""
    1208-    root = _repo(tmp_path)
    1209-    _closed_on(root, "001-keep-drafts", "2026-09-01", monkeypatch, "1.9.0")
    1210-    _closed_on(root, "002-share-drafts", "2026-10-15", monkeypatch, "1.10.0")

### Call 41

Command:
    grep -n "^def _way" -A14 scripts/retro.py; grep -n "def _last_rows\|_last_rows(" scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    2764-
    2765-
    2766-# The parts of a change's lead time (`metrics.LEAD_PARTS`), as the report names them.
    2767-LEAD_NAMES = {
    2768-    "queued": "queued", "agents": "agents working", "idle": "idle",
    2769-    "ready_wait": "ready and waiting", "landing": "landing",
    2770-}  # fmt: skip
    2771-
    2772-
    2773-# What a ready change waited on (`metrics.READY_CAUSES`, 308, 343, 518), as the report names
    3732:# The Tests table's header line, which the next retrospective reads back (`_last_rows()`).
    3822:    and each file's seconds and share, each against `last` (`_last_rows()`'s `tests`), with the
    3888:# The failures table's header line: never `TESTS_HEAD`, so `_last_rows()` reads the times alone.
    5375:# The Experience table's header line, which the next retrospective reads back (`_last_rows()`).
    5413:    `last` (`_last_rows()`'s `experience`), then the line, outside the table so a `|` in it can't
    5459:# The pillar table's header line, which the next retrospective reads back (`_last_rows()`).
    5649:    last = _last_rows(home, since)
    7203:def _last_rows(home: Path, since: dict | None) -> dict[str, dict]:
    7249:        last = _last_rows(home, since)["indicators"] if last is None else last
    9146:    found = _last_rows(home, since)["indicators"]

### Call 42

Command:
    sed -n 1,62p tests/test_bugs.py | grep -n "import\|^from\|sdlc =" 
Exit: 0
Stages: 0 0
Output:
    6:from __future__ import annotations
    8:import importlib.util
    9:import inspect
    10:import json
    11:import subprocess
    12:import sys
    13:import threading
    14:from datetime import date
    15:from pathlib import Path
    17:import intents
    18:import pytest
    19:from register_forms import both_forms, record, said
    25:    spec = importlib.util.spec_from_file_location("sdlc_bugs", ROOT / "scripts" / "sdlc.py")
    26:    mod = importlib.util.module_from_spec(spec)
    31:sdlc = _load()

### Call 43

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "closing_window or own_counts or names_each_escape" 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'Median response, tier 1' == 'Escape rate,...losing window'
    E
    E         - Escape rate, by closing window
    E         + Median response, tier 1
    tests/test_bugs.py:1194: AssertionError
    E       AssertionError: assert '' == 'by report da...losed earlier'
    E
    E         - by report date; 2 of 3 from changes closed earlier
    tests/test_bugs.py:1212: AssertionError
    E       KeyError: ('Quality', 'Escape rate, by closing window')
    tests/test_bugs.py:1236: KeyError
    E       assert 'By the window the introducing change closed in: 0.2 this window (1 escape over 5 changes), against 0 the window befor...ended, by the bugs reported by then (0 over 5); with every bug reported since, the window before reads 0
    tests/test_bugs.py:1261: AssertionError
    4 failed, 123 deselected in 5.78s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "closing_window or own_counts or names_each_escape" 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: Autonomy
    E           assert 'Escape rate, by closing window' in {'Escape rate, by hand', 'Escape rate, factory', 'Median response, tier 1', 'Questions answered per factory change'}
    tests/test_bugs.py:1241: AssertionError
    E       assert 'By the window the introducing change closed in: 0.2 this window (1 escape over 5 changes), against 0 the window befor...ended, by the bugs reported by then (0 over 5); with every bug reported since, the window before reads 0
    tests/test_bugs.py:1261: AssertionError
    2 failed, 2 passed, 123 deselected in 5.62s

### Call 45

Command:
    grep -n "^def _num" -A8 scripts/retro.py; sed -n 3455,3490p scripts/retro.py
Exit: 0
Output:
        # The scorecard's comparison (815): the window before as it stood when it ended.
        before = (
            "none the window before (no two retrospectives bound one)"
            if since is None or then is None
            else f"against {shown(then).replace(' (', ' the window before as it stood when it ended, by the bugs reported by then (', 1)}"
        )
        later = (
            f"; with every bug reported since, the window before reads {shown(since)}"
            if since is not None and then is not None and since != then
            else ""
        )
        n = window.get("escapes") or 0
        text = (
            "\n\nBy the window the introducing change closed in: "
            f"{rate_now} this window ({escapes} over {closed}), {before}{later}."
            f"\n\nOf this window's {n} escape{'' if n == 1 else 's'} by report date, "
            f"{window.get('older') or 0} came from changes closed before it and "
            f"{window.get('unplaced') or 0} from no closed change."
        )
        versions = rate.get("by_version") or {}

### Call 46

Command:
    python3 - <<'EOF'
    p='tests/test_bugs.py'
    s=open(p).read()
    s=s.replace('changes), against 0 the window before','changes), against 0.0 the window before',1)
    open(p,'w',newline="\n").write(s)
    EOF
    grep -rn "the window before (\|none the window before" tests scripts | grep -v "^scripts/retro.py:34" | head; uv run --group dev pytest -q tests/test_bugs.py 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 0 0 0
Output:
    tests/test_bugs.py:1123:    a change closed in the window before (002), one from a change closed before that (001), one
    127 passed in 30.27s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "closing_window or own_counts" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    3 passed, 124 deselected in 3.66s

### Call 48

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "dates_an_escape" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'pillar': 'Q...ue': 0.0, ...} == {'pillar': 'Q...ue': 0.0, ...}
    E
    E         Omitting 5 identical items, use -vv to show
    E         Differing items:
    E         {'trend': 'down'} != {'trend': 'flat'}
    E         {'last': 0.4} != {'last': 0.0}

### Call 49

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "closing_window or own_counts or dates_an_escape" 2>&1 | grep -E "^E  |^E   *assert|passed|failed|Error:" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'by report da...losed earlier' == 'by report da...losed earlier'
    E
    E         - by report date; 2 of 2 from changes closed earlier
    E         ?                 ^
    E         + by report date; 0 of 2 from changes closed earlier
    E         ?                 ^
    E       AssertionError: assert 'by report da...losed earlier' == 'by report da...losed earlier'
    E
    E         - by report date; 2 of 3 from changes closed earlier
    E         ?                 ^
    E         + by report date; 0 of 3 from changes closed earlier
    E         ?                 ^

### Call 50

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "reaches_every" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: Autonomy
    E           assert 'Escape rate, by closing window' in {'Escape rate, by hand', 'Escape rate, factory', 'Median response, tier 1', 'Questions answered per factory change'}
    1 failed, 126 deselected in 2.68s

### Call 51

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "dates_an_escape" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'factory': 2... 'unknown': 0} == {'factory': 0... 'unknown': 2}
    E
    E         Differing items:
    E         {'unknown': 0} != {'unknown': 2}

### Call 52

Command:
    python3 - <<'EOF'
    p='tests/test_retro.py'
    s=open(p).read()
    s=s.replace('''    ("Quality", "headline", "Escape rate"),
        ("Autonomy", "headline", "Median response, tier 1"),''','''    ("Quality", "headline", "Escape rate"),
        ("Quality", "headline", "Escape rate, by closing window"),
        ("Autonomy", "headline", "Median response, tier 1"),''',1)
    s=s.replace('''[*HOST_ROWS[:11], SURFACE_ROW, *HOST_ROWS[11:]]''','''[*HOST_ROWS[:12], SURFACE_ROW, *HOST_ROWS[12:]]''',1)
    s=s.replace('''    assert escape["note"] == row["note"], "the two rows give one reason"''','''    assert escape["note"] == f"by report date; {row['note']}", "the two rows give one reason"''',1)
    s=s.replace('''                              "previous": 0.0, "trend": "up",
                                  "coverage"''','''                              "previous": 0.0, "trend": "up", "older": 0, "escapes": 0,
                                  "by_close": None, "coverage"''',1)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_bugs.py tests/test_retro_hosts.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E         + by report date; no factory change in the window
    E         ? ++++++++++++++++
    E               AssertionError: Autonomy
    E               assert {'Autonomy', 'Quality'} <= {'Autonomy'}
    E
    E                 Extra items in the left set:
    E                 'Quality'
    E           AssertionError: assert {'escapes': 1...0, 'older': 0} == {'escapes': 1..., 'rate': 1.0}
    E
    E             Omitting 3 identical items, use -vv to show
    E             Left contains 1 more item:
    E             {'older': 0}
    E             Use -v to get more diff
    E               AssertionError: Escape rate, by closing window
    E               assert None == 0.0
    FAILED tests/test_retro.py::test_escape_rate_is_split_by_the_introducing_change_s_way
    FAILED tests/test_retro.py::test_every_null_scorecard_row_names_its_reason - ...
    FAILED tests/test_retro.py::test_each_insight_gets_only_its_pillars_figures
    FAILED tests/test_retro.py::test_introducers_are_resolved_once_whatever_the_bugs
    FAILED tests/test_retro.py::test_a_second_retrospective_carries_the_first_s_values_as_last

### Call 53

Command:
    for t in test_escape_rate_is_split_by_the_introducing_change_s_way test_every_null_scorecard_row_names_its_reason test_each_insight_gets_only_its_pillars_figures test_introducers_are_resolved_once_whatever_the_bugs; do n=$(grep -n "def $t" tests/test_retro.py | cut -d: -f1); sed -n "${n},$((n+45))p" tests/test_retro.py | awk 'NR>1 && /^def /{exit} {print}'; echo =====; done
Exit: 0
Output:
            (tmp_path / str(bugs)).mkdir()
            root = _repo(tmp_path / str(bugs))
            _bugs_from_one_change(root, bugs)
            cfg = sdlc.load_config(root)[0]
            changes = sdlc.closed_changes(root, None, "main")
            calls = []
            real = sdlc.names_change
            monkeypatch.setattr(
                sdlc, "names_change", lambda *a, seen=calls, real=real: seen.append(a) or real(*a)
            )
            out = sdlc.retro.bugs_retro(root, cfg, None, changes, date(2026, 10, 24))
            monkeypatch.setattr(sdlc, "names_change", real)
            assert out["rate"]["window"]["by_way"]["manual"] == {
                "escapes": bugs, "changes": 1, "rate": float(bugs),
            }  # fmt: skip
            counts.append(len(calls))
        assert counts[0] == counts[1], counts


    =====

### Call 54

Command:
    python3 - <<'EOF'
    p='tests/test_retro.py'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''        "factory": {"escapes": 1, "changes": 1, "rate": 1.0},
            "manual": {"escapes": 1, "changes": 2, "rate": 0.5},
            "unknown": {"escapes": 1, "changes": 0, "rate": None},
        }''','''        "factory": {"escapes": 1, "changes": 1, "rate": 1.0, "older": 0},
            "manual": {"escapes": 1, "changes": 2, "rate": 0.5, "older": 0},
            "unknown": {"escapes": 1, "changes": 0, "rate": None, "older": 0},
        }''')
    rep('''    assert null["Escape rate, factory"] == "no factory change in the window"''','''    assert null["Escape rate, factory"] == "by report date; no factory change in the window"''')
    rep('''        if q["pillar"] != "Tradeoffs":
                assert {r["pillar"] for r in rows} <= {q["pillar"]}, q["title"]''','''        if q["pillar"] != "Tradeoffs":
                # 815: but for another pillar's row the bundle is given by name.
                own = [r for r in rows if (q["pillar"], r["figure"]) not in sdlc.retro.INSIGHT_ROWS]
                assert {r["pillar"] for r in own} <= {q["pillar"]}, q["title"]''')
    rep('''            "escapes": bugs, "changes": 1, "rate": float(bugs),
            }''','''            "escapes": bugs, "changes": 1, "rate": float(bugs), "older": 0,
            }''')
    rep('''    for figure, r in now.items():
            if figure != "Escape rate":''','''    for figure, r in now.items():
            # The two escape rates by window keep their own last (815 for the closing window's).
            if figure not in ("Escape rate", "Escape rate, by closing window"):''')
    rep('''    assert {(r["last"], r["trend"]) for r in rows if r["figure"] != "Escape rate"} == {''','''    assert {(r["last"], r["trend"]) for r in rows
                if r["figure"] not in ("Escape rate", "Escape rate, by closing window")} == {''')
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_bugs.py tests/test_retro_hosts.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Stages: 0 0 0
Output:
    646 passed in 62.75s (0:01:02)

### Call 55

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "first_scorecard" 2>&1 | tail -1; git grep -n "Escape rate\b\|escape rate by way\|its pillar's scorecard rows\|scorecard rows (every row" -- README.md docs plugins/factory/README.md guide skills agents | head -20
Exit: 0
Stages: 0 0
Output:
    1 passed, 490 deselected in 4.43s
    docs/REFERENCE.md:3060:- **Escape rate:** none; it rests on every closed change.
    docs/REFERENCE.md:3577:answered per factory change, the escape rate by way, the median dollars per landed change by tier,
    docs/REFERENCE.md:3598:scorecard rows (every row for Tradeoffs), `process.window`, `process.underneath` and

### Call 56

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1, a
        s=s.replace(a,b)
    rep('''rework links per closed change, the escape rate, the person's median response by tier, questions
    answered per factory change, the escape rate by way,''','''rework links per closed change, the escape rate, the escape rate by closing window, the person's
    median response by tier, questions answered per factory change, the escape rate by way,''')
    rep('''`last` is the same row's value in the last retrospective's committed report, read back from its
    table as the indicators are (the escape rate keeps `process.escapes`' own `previous` and `trend`),''','''The escape rate and the escape rate by way count by report date, and their notes say so, with
    how many of the escapes came from changes closed earlier (`by report date; 2 of 3 from changes
    closed earlier`), or `by report date` alone with none. `Escape rate, by closing window` counts the
    same bugs by the window their change closed in (`rate.by_close`): its `last` is the window before
    as it stood when it ended (`previous_at_end`) and its trend is against that, so an older window is
    never read as worse only for having had longer to show its bugs; its note gives what the window
    before has come to since, when that differs.
    `last` is the same row's value in the last retrospective's committed report, read back from its
    table as the indicators are (the escape rate keeps `process.escapes`' own `previous` and `trend`),''')
    rep('''scorecard rows (every row for Tradeoffs), `process.window`,''','''scorecard rows (every row for Tradeoffs, and for Autonomy the escape rate by closing window too),
    `process.window`,''')
    rep('''introducing change closed in, whenever reported, for this window and the one before; and''','''introducing change closed in, whenever reported, for this window and the one before, and
    `previous_at_end`, the one before as it stood when it ended, its bugs reported before then alone;
    and''')
    rep('''rate as by report date and gives the other two beneath it.''','''rate as by report date and gives the other two beneath it, comparing this window with the one
    before as it ended, then saying what that one reads with every bug reported since.''')
    open(p,'w',newline="\n").write(s)
    p='plugins/factory/README.md'
    s=open(p).read()
    rep('''                                once, By: its role, as fixed, recorded, wrong (the arbiter's
                                    drop) or a nit, a nit to file with its Theme:, Cost: and Value::''','''                                once, By: its role, as fixed, recorded, wrong (the arbiter's
                                    drop; in a trial round, by its mark: minor, intentional for
                                    spec, or what a same C<k> joins) or a nit, a nit to file with
                                    its Theme:, Cost: and Value::''')
    open(p,'w',newline="\n").write(s)
    EOF
    sed -n 3574,3600p docs/REFERENCE.md
Exit: 0
Output:
    the surface's share used (the plugin's own repo alone), and the commits outside the loop, records
    edited by hand and register entries restored. A null value reads `—`, with its block's most
    counted `missing_because` reason (`none in the window` without one) as its note, never 0: the
    person's response by `process.response`, a question answered per factory change `built by hand`,
    the escape rate and lead time by way `no <way> change in the window`, the commits outside the
    loop and records edited by hand `no commit on the base branch in the window`, and the entries
    restored `no register entry added in the window`. A greyed block's note says
    `a hint: under half the changes`. Minutes are written to one decimal place, so a short median
    response isn't flattened to a whole minute; the first retrospective after 189 compares against its
    predecessor's whole-minute values, so a response row's trend there can move by rounding alone.
    The escape rate and the escape rate by way count by report date, and their notes say so, with
    how many of the escapes came from changes closed earlier (`by report date; 2 of 3 from changes
    closed earlier`), or `by report date` alone with none. `Escape rate, by closing window` counts the
    same bugs by the window their change closed in (`rate.by_close`): its `last` is the window before
    as it stood when it ended (`previous_at_end`) and its trend is against that, so an older window is
    never read as worse only for having had longer to show its bugs; its note gives what the window
    before has come to since, when that differs.
    `last` is the same row's value in the last retrospective's committed report, read back from its
    table as the indicators are (the escape rate keeps `process.escapes`' own `previous` and `trend`),
    and `trend` is `up`, `down` or `flat` against it, the value compared as the table writes it,

### Call 57

Command:
    grep -n "def insight_bundles" -A5 scripts/retro.py; git grep -n "escape rate\|Escape rate" -- scripts/retro.py | grep -i "docstring\|\"\"\"" | head; git grep -n "by_close" -- docs README.md plugins/factory/README.md scripts/*.py | grep -v "^scripts/retro.py" | head
Exit: 0
Stages: 0 0 0
Output:
    8976:def insight_bundles(out: dict, questions: list[dict], own: bool) -> list[dict]:
    8977-    """Each question with its `data`: the paths of `retro()`'s (lean) output `INSIGHT_DATA` names
    8978-    for its pillar, less `INSIGHT_LEFT_OUT`, its pillar's scorecard rows (every row for
    8979-    Tradeoffs), and `INSIGHT_EVERY`'s paths. `surface` only when `own`, the
    8980-    plugin's own repo. Pure."""
    8981-    rows = (out.get("scorecard") or {}).get("rows") or []
    scripts/retro.py:3171:    reason the escape rate and the lead time by way both give."""
    scripts/retro.py:3270:    escape rate by whether the introducing change did, `unrecorded` a column of its own."""
    scripts/retro.py:3298:    """The escape rate by who approved the introducing change's landing (493), a row each of
    scripts/retro.py:3310:    """The escape rate by the review panel the introducing change ran under (569 R15), a row
    scripts/retro.py:3456:    """The escape rate's other readings, under the table's by-report-date one (429 R3): by the
    scripts/retro.py:5555:        """An escape rate's dating, with how many of its escapes came from older changes."""
    scripts/retro.py:7659:    """The escape rate by plugin version at close (`_plugin_version()`, `mixed` and `unrecorded`
    docs/REFERENCE.md:2947:it or from no closed change; `rate.by_close`, the same bugs counted by the window their
    docs/REFERENCE.md:3594:same bugs by the window their change closed in (`rate.by_close`): its `last` is the window before

### Call 58

Command:
    sed -n 8855,8862p scripts/retro.py; uv run --group dev ruff format scripts/retro.py plugins/factory/scripts/factory.py tests/test_bugs.py tests/test_retro.py tests/test_trial.py && uv run --group dev ruff check scripts/retro.py plugins/factory/scripts/factory.py tests/test_bugs.py tests/test_retro.py tests/test_trial.py; git status --short
Exit: 0
Output:
    5 files left unchanged
    E501 Line too long (102 > 100)
        --> tests/test_retro.py:3028:101
         |
    3026 |     assert out["escapes"] == {"reported": 1, "fixed": 1, "days_to_fix": 2, "rate": 0.25,
    3027 |                               "previous": 0.0, "trend": "up", "older": 0, "escapes": 0,
    3028 |                               "by_close": None, "coverage": {"measured": 4, "of": 4, "greyed": False},
         |                                                                                                     ^^
    3029 |                               "missing_because": {}}  # fmt: skip
         |

    Found 1 error.
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/retro.py
     M tests/test_bugs.py
     M tests/test_retro.py
     M tests/test_trial.py
    ?? .sdlc/work/

### Call 59

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 815 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/815-review-noise-and-escapes-read-true/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it run

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 60

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 815 2>&1 | grep -E "passed|failed|error|check:|green|red" | head
Exit: 0
Stages: 0 0 0
Output:
    815-review-noise-and-escapes-read-true: this code already passed an earlier check (2027-01-01T15:31:46Z), which the round's snapshot takes as its gate; nothing ran

