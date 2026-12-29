# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 60e2d9ea-179d-42db-9290-7a24b9790601
Task: build

### Call 1

Command:
    ls .sdlc/work/674-retro-figures-name-code-and-keep-test-time/ && cat .sdlc/work/674-retro-figures-name-code-and-keep-test-time/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      the top 10 pairs was code with code. Both read the last 30 closed changes (`ARCH_LOOKBACK`),
      against 124 closed since the last retrospective.
    - **Its report keeps no test time.** None of the 8 committed reports under `.sdlc/retros/` has a
      Tests section, so no retrospective can say whether the suite grew or which file's share rose.
    - **In this repo the timed pass never finishes.** `retro.test_times` runs the whole suite under a
      600 second limit; the suite takes 7 min 48 s on a quiet machine and longer while factory runs
      hold it, and the direction doc records that it "ran out its 600 seconds again". No test has
      been named for its time.
    - **Nothing shows what a code unit costs the tests.** A measured run started 576,501 child
      processes; the largest rows were test code itself (60,527), `factory.py:_changed_with_fork`
      (35,795) and `sdlc.py:_config_at` (23,550), and the fake `gh` was started 16,484 times. A
      process count held within 0.2% across two machines where seconds differed 2.7 times. No list
      the retrospective prints shows any of it.

    ## Outcome

    For any host:

    ...
    </persisted-output>

### Call 2

Command:
    ls -R .sdlc/work/674-retro-figures-name-code-and-keep-test-time/build .sdlc/work/674-retro-figures-name-code-and-keep-test-time/runs | head -30; git log --oneline -1 --format='%H %s'; echo $SDLC_CPUS; git log --oneline -15 | cat
Exit: 0
Stages: 0 0
Output:
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    94d0373ffd0f87fea57801d6d752571119343053 Close 669-fake-gh-in-process
    1
    94d0373f Close 669-fake-gh-in-process
    badbd8f3 The tests' fake gh runs in the test's own process
    9e2cfa25 Close 670-tests-fewer-launches-one-parse-no-clock-waits
    1a30892b Tests launch fewer children, parse the scripts once and wait on events
    3c47abd0 File 2026-12-29-5, 2026-12-29-6
    30bb39fc File 2026-12-29-1, 2026-12-29-2, 2026-12-29-3, 2026-12-29-4
    2a4fada8 Close 666-close-refuses-when-github-is-unreachable
    449c9d51 A close that can't reach GitHub stops instead of landing unarchived
    2934a74c Close 667-next-up-box-skips-held-seeds
    fe718e26 The board's Next up box never names a seed another draft holds
    94e9561e Close 668-train-tests-keep-light-listing
    39933a40 Train tests that rewrite config.toml keep the light listing
    9744777f Close 665-gate-queue-says-which-wait
    e182d5f3 A wait in the gate queue says which kind of wait it is
    71479f30 Close 664-remote-check-takes-no-slot

### Call 3

Command:
    wc -l scripts/indicators.py scripts/retro.py tests/test_indicators.py tests/test_retro.py tests/impact_map.py tests/conftest.py tests/in_process.py tests/test_windows.py tests/test_function_heat.py templates/retro.md && grep -n "^def \|^[A-Z_]* = " scripts/indicators.py
Exit: 0
Output:
    517:def drifted_tests(
    567:INDICATOR_HEAD = ("Indicator", "Unit", "Value", "Last retrospective", "Change")
    568:HEADER = "| " + " | ".join(INDICATOR_HEAD) + " |"
    570:NAME_MAX = 200
    571:UNIT_MAX = 40
    574:def _finite(value: float) -> bool:
    582:def _one_line(value: object, most: int) -> bool:
    586:def host_rows(output: str) -> tuple[list[dict] | None, str | None]:
    628:def cell(text: str) -> str:
    633:def number(value: float) -> str:
    640:def signed(change: float | None) -> str:
    651:def _cells(line: str) -> list[str]:
    667:def _parsed(text: str) -> float | None:
    677:def report_rows(
    702:def _day(value: object) -> date | None:
    710:def repeat_runs(
    745:def rework_chains(links: list[tuple[str, str]], least: int = 2) -> list[list[str]]:
    769:BULLET_KEY_RE = re.compile(r"- \*\*(.+?)\*\*(?: \(\d+\))?$")
    772:def bullet_leads(units: list[tuple[str, str]]) -> list[str]:
    777:def prompt_keys(units: list[tuple[str, str]], prompt: re.Pattern) -> list[str]:

### Call 4

Command:
    sed -n 1,130p scripts/indicators.py && sed -n 240,335p scripts/indicators.py && sed -n 425,470p scripts/indicators.py && sed -n 560,710p scripts/indicators.py
Exit: 0
Output:
                cells = _cells(row)
                if len(cells) != len(head):
                    continue
                key = tuple("" if cells[k] == "—" else cells[k] for k in keys)
                found[key] = None if key in found else _parsed(cells[value])
        return found


    # ---------------------------------------------------------------- what a change could remove (430)


    def _day(value: object) -> date | None:
        """An ISO date's day, or None when it doesn't read as one."""
        try:
            return date.fromisoformat(str(value)[:10])
        except ValueError:
            return None


    def repeat_runs(

### Call 5

Command:
    grep -n "def _architecture\|def _times\|def render_report\|def _last_rows\|def retro_report\|def _kind\|ARCH_LOOKBACK\|hotspots\|co_change\|TESTS_READING\|def cmd_retro\|TEST_TIMES\|def _lookback\|junit_times\|EVIDENCE_LIMIT =\|{{experience}}\|def _tests\b\|def _tests(" scripts/retro.py | head -80
Exit: 0
Stages: 0 0
Output:
    4144:def render_report(
    4163:    `{{experience}}` against `figures["experience_last"]` (`_experience_text()`); with none it
    4612:def retro_report(
    4620:    (`insight_answers()`'s), and `experience` the rating answer `{{experience}}` renders."""
    6019:def _kind(cfg: dict):
    6039:def _lookback(
    6042:    """The last `ARCH_LOOKBACK` closed changes, past the boundary, oldest first; each one's name
    6047:    recent = sdlc.closed_changes(home, None, trunk, read=False)[-ARCH_LOOKBACK:]
    6057:def _architecture(
    6060:    """What the architecture pass reads: size per tier over the window; hotspots and co-change
    6083:        "hotspots": indicators.hotspots(lookback, now, skip, present=present),
    6084:        "co_change": indicators.co_change(lookback, skip),
    6094:def _last_rows(home: Path, since: dict | None) -> dict[str, dict]:
    7433:def _kind_names(snapshot: dict | None, kind: str) -> set[str] | None:
    7840:def cmd_retro(
    7916:    """The last `ARCH_LOOKBACK` closed changes, across retrospectives (561 R7): listed first, then
    7919:    before = listed[-ARCH_LOOKBACK - 1]["close_sha"] if len(listed) > ARCH_LOOKBACK else None
    8142:            "changes": len(changes), "of": ARCH_LOOKBACK,
    8237:def cmd_retro_commit(
    8251:    `{{experience}}` (190 R5).

### Call 6

Command:
    grep -n "def cmd_retro\b\|def cmd_retro(\|def cmd_retro_commit\|CI_CACHE =\|UPDATE_CACHE =\|PR_CACHE =\|REGISTER_CACHE =\|def git_common\|def common_dir\|SHIP_MARKER =" scripts/sdlc.py | head; grep -n "retro" scripts/sdlc.py | grep -n "def \|_retro\." | head -30
Exit: 0
Stages: 0 0 0
Output:
    1405:def git_common_dir(root: Path) -> Path | None:
    4556:SHIP_MARKER = "sdlc-ship.{change}.json"
    51:11632:def _load_retro():
    61:12247:def cli_retro(root: Path, home: Path, args) -> int:
    68:12333:def cli_retro_commit(root: Path, home: Path, args) -> int:
    71:12385:def retrospectives(home: Path, trunk: str | None) -> list[dict]:
    75:12431:def last_retrospective(home: Path, trunk: str | None) -> dict | None:
    84:13141:def retro_due(home: Path, cfg: dict) -> dict:

### Call 7

Command:
    sed -n 60,100p scripts/retro.py; sed -n 280,460p scripts/retro.py
Exit: 0
Output:
    def _uncited(items: list[dict], outcomes: list[dict]) -> list[dict]:
        """The open goals and milestones, in the direction doc's order, whose citations reach no open
        outcome: a goal through the outcomes it ends with, a milestone through its `Serves:` line's
        outcomes and the outcomes of each goal it names, at whatever status. `why` is `none` when it
        reaches no outcome at all, `closed` when all it reaches is struck, and `unknown` when it names
        an id neither doc holds."""
        open_o = {o["id"] for o in outcomes if o["status"] == "open"}
        every_o = {o["id"] for o in outcomes}
        goals = {i["id"]: i for i in items if i["kind"] == "goal"}
        rows = []
        for item in items:
            # A proposed intent cites nothing: the change that opens it does (341 R2).
            if item["status"] != "open" or item["kind"] == "intent":
                continue
            reaches: list[str] = []
            unknown = False
            for ref in item["serves"]:
                if ref.startswith("G"):
                    unknown |= ref not in goals

### Call 8

Command:
    sed -n 6015,6200p scripts/retro.py
Exit: 0
Output:
        unread = bool(reading["issues"]) and reading["marks"] is None
        for r in (reading["marks"] or {}).get("retired") or []:
            if r["kind"] == "bug" and _in_spans(r["at"], reading["issues"]):
                retired.append({**{k: r[k] for k in ("id", "reason", "reported", "severity")},
                                "date": r["at"][:10]})  # fmt: skip
        for v in (reading["marks"] or {}).get("verdicts") or []:
            if _in_spans(v["at"], reading["issues"]):
                triaged[v["verdict"]] += 1

        def in_window(reported: str | None) -> bool:
            return bool(reported) and reported != "unknown" and (start is None or reported >= start)

        reported: dict[str, str] = {}
        for b in open_bugs:
            if b["id"] and in_window(b["reported"]):
                reported.setdefault(b["id"], b["severity"] or "unset")
        for f in fixed + retired:
            if in_window(f.get("reported")):
                reported.setdefault(f["id"], f.get("severity") or "unset")
        days = sorted(

### Call 9

Command:
    sed -n 4100,4320p scripts/retro.py
Exit: 0
Output:
        an empty section."""
        if not answers:
            return NOT_ANSWERED
        parts = []
        for a in answers:
            question = " ".join(a["question"].split())
            bullets = "\n".join(
                f"- {field}: {' '.join(a[field.lower()].split())}" for field in INSIGHT_FIELDS[1:]
            )
            parts.append(f"### {a['title']}: {' '.join(a['headline'].split())}\n\n*{question}*\n\n"
                         + bullets)  # fmt: skip
        return "\n\n".join(parts)


    # ---------------------------------------------------------------- the experience (190)

    # The Experience table's header line, which the next retrospective reads back (`_last_rows()`).
    EXPERIENCE_HEAD = ("Figure", "Value", "Last retrospective", "Trend")
    EXPERIENCE_FIGURE = "How working with the process felt (1 to 4)"
    EXPERIENCE_LABELS = {4: "smooth", 3: "fine", 2: "rough", 1: "in the way"}

### Call 10

Command:
    sed -n 4320,4420p scripts/retro.py; sed -n 4600,4700p scripts/retro.py; grep -n "def _indicators_text" -A30 scripts/retro.py | head -45
Exit: 0
Stages: 0 0
Output:
    3504-                 indicators.number(r["value"]),
    3505-                 "—" if r["last"] is None else indicators.number(r["last"]),
    3506-                 indicators.signed(r["change"])]
    3507-                for r in row["rows"]
    3508-            ])  # fmt: skip
    3509-        elif row["not_rows"].startswith(("failed", "timed out")):
    3510-            body = f"It {row['not_rows']}."
    3511-        else:
    3512-            body = (
    3513-                f"Its output isn't indicator rows ({row['not_rows']}), so it is in "
    3514-                "`sdlc.py retro`'s output only."
    3515-            )
    3516-        parts.append(f"{_code(row['command'])}\n\n{body}")
    3517-    return "\n\n".join(parts)
    3518-
    3519-
    3520-# ---------------------------------------------------------------- the scorecard's sections (184)
    3521-
    3522-NOT_GIVEN = "Not given."
    3523-GUARDED = (

### Call 11

Command:
    sed -n 7840,7915p scripts/retro.py; sed -n 8237,8330p scripts/retro.py; cat templates/retro.md
Exit: 0
Output:
    ## Autonomy

    {{autonomy}}

    ## Cost

    {{cost}}

    ## Spend

    {{spend}}

    ## Simplicity

    {{simplicity}}

    ## Hosts

    {{hosts}}

### Call 12

Command:
    grep -n "render_report(\|retro_report(" scripts/*.py plugins/factory/scripts/*.py | grep -v "def "; grep -n "CI_CACHE\b\|CI_CACHE =" scripts/*.py | head; grep -n "_CACHE = \|_MARKER = \|RANKING_FILE = \|LAND_SHOWN = " scripts/*.py plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    scripts/retro.py:8360:        r.build = lambda: {report_at: retro_report(home, cfg, day, answers, experience)}
    scripts/retro.py:8404:        text = retro_report(home, cfg, day, answers, experience)
    scripts/sdlc.py:1136:# None. Opened only by `retro.py`'s `retro()`, `retro_report()`, `retro_insights()` and `tune()`.
    scripts/sdlc.py:15981:    # The report's scorecard, spend and indicators views (`retro.render_report()`); the next
    scripts/ci_reading.py:7:(`CI_CACHE`), state like the update cache, never in a tree, keyed by the tip's branch and sha:
    scripts/ci_reading.py:40:CI_CACHE = "sdlc-ci.json"
    scripts/ci_reading.py:52:    return where / CI_CACHE if where else None
    scripts/ci_reading.py:77:        tmp = path.with_name(f"{CI_CACHE}.{os.getpid()}.tmp")
    scripts/ci_reading.py:85:    for the same tip comes from `CI_CACHE`; else the tracker's `ci()` is called, given
    scripts/sdlc.py:15589:# `preflight` keep the base's CI reading in `CI_CACHE`, and `status` each proposed change's in
    scripts/ci_reading.py:40:CI_CACHE = "sdlc-ci.json"
    scripts/pr_reading.py:52:PR_CACHE = "sdlc-pull-requests.json"
    scripts/pull_review.py:67:REVIEW_MARKER = "<!-- sdlc:review:"
    scripts/register_github.py:88:REGISTER_CACHE = "sdlc-register.json"
    scripts/sdlc.py:4556:SHIP_MARKER = "sdlc-ship.{change}.json"
    scripts/sdlc.py:10649:CHANGELOG_MARKER = "<!-- sdlc:releases -->"
    scripts/updates.py:45:UPDATE_CACHE = "sdlc-update.json"
    scripts/upstream.py:55:UPSTREAM_MARKER = "<!-- sdlc:host-bug:"
    plugins/factory/scripts/autopilot.py:411:RANKING_FILE = Path(".sdlc") / "reports" / "autopilot-ranking.md"
    plugins/factory/scripts/landing.py:991:LAND_SHOWN = "sdlc-factory-land-shown.json"

### Call 13

Command:
    sed -n 40,90p scripts/ci_reading.py; sed -n 8340,8420p scripts/retro.py; sed -n 15975,15990p scripts/sdlc.py; grep -n "def _memoised" -A25 scripts/retro.py | head -40
Exit: 0
Stages: 0 0
Output:
    4519-    def call(*args, **kwargs):
    4520-        global _HISTORY
    4521-        outer = _HISTORY is None
    4522-        if outer:
    4523-            _HISTORY = {}
    4524-        try:
    4525-            with sdlc.git_memo():
    4526-                return fn(*args, **kwargs)
    4527-        finally:
    4528-            if outer:
    4529-                _HISTORY = None
    4530-
    4531-    return call
    4532-
    4533-
    4534-def report_figures(home: Path, cfg: dict, today: date, *, surface: bool) -> dict:
    4535-    """The figures the report shows, and `retro()` gives, worked out once for the window since the
    4536-    last retrospective, so the two never disagree: each closed change's start (`bases`), its rows
    4537-    and paths, `days_open` and `release`; the dropped changes; the rework, the bugs, the Value band
    4538-    (before the process views, so each change's `work` is set when the weeks are counted by it),

### Call 14

Command:
    grep -n "def _ledger_dir" -A12 scripts/sdlc.py; grep -n "def test_agents_md_names_every_state_write" -A40 tests/test_modules.py
Exit: 0
Output:
    3082-    among them, and AGENTS.md's factory paragraph names that heading."""
    3083-    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    3084-    mechanism = readme.split("\n## Mechanism\n", 1)[1].split("\n## ", 1)[0]
    3085-    assert f"\n{CORES_READS_HEADING}\n" in mechanism, "the section isn't under ## Mechanism"
    3086-    section = mechanism.split(f"\n{CORES_READS_HEADING}\n", 1)[1].split("\n#", 1)[0]
    3087-    names = ("AUTOPILOT_STATE", "AUTOPILOT_RUN_LOCK", ".sdlc/reports/autopilot/", "TRAIN_STATE",
    3088-             "TRAIN_LOG", "SUPERVISOR_LEDGER", "CLAUDE_SEEN", "REMOTE_WARNING", "HOLD_NAME",
    3089-             "MACHINE_READING",
    3090-             "BUSY_GLOB", "runs/owed.md", "runs/step.md", "runs/land-step.md", "train_of()",
    3091-             "missing owed record", ".sdlc/reports/seeds/", ".sdlc/reports/shots/",
    3092-             "_vouch()", "_note_cause()", "_take_hold()")  # fmt: skip
    3093-    missing = [name for name in names if name not in section]
    3094-    assert not missing, f"the README's section doesn't name {missing}"
    3095-    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    3096-    factory = agents[agents.index("**The factory: `plugins/factory/`.**") :]
    3097-    factory = " ".join(factory[: factory.index("\n\n")].split())
    3098-    assert CORES_READS_HEADING.removeprefix("### ") in factory, "the map doesn't point to it"
    3099-
    3100-
    3101-# ---------------------------------------------------------------- 291: what a held change waits on

### Call 15

Command:
    grep -n "hotspots\|co_change\|junit_times\|^def test_\|^from\|^import\|^ind\|^[A-Z_]* = " tests/test_indicators.py | head -80
Exit: 0
Stages: 0 0
Output:
    384:def test_a_test_whose_code_moved_without_it_is_drifted() -> None:
    400:def test_a_test_moved_with_its_code_is_not_drifted() -> None:
    411:def test_a_deleted_test_is_never_drifted() -> None:
    419:def test_a_change_too_large_to_pair_drifts_nothing() -> None:
    427:def test_a_test_touched_by_a_change_too_large_to_pair_starts_again() -> None:
    439:def test_drift_skips_what_skip_says_and_reads_only_tests() -> None:
    448:def test_a_test_drifts_only_with_the_code_it_loads() -> None:
    464:def test_a_golden_never_drifts() -> None:
    482:def test_loads_follows_a_helper_the_test_imports() -> None:
    519:def test_loads_reads_names_and_imports(text: str, loaded: set[str]) -> None:
    532:def test_indicator_rows_are_read_from_json_lines() -> None:
    582:def test_output_that_isnt_rows_passes_through_with_its_reason(text: str, why: str) -> None:
    587:TABLE = """\
    605:def test_the_last_report_s_rows_are_read_back_by_their_header() -> None:
    617:def test_a_cell_escapes_what_a_table_would_split_on() -> None:
    623:def test_report_rows_reads_any_table_by_its_header_and_key_columns() -> None:
    639:def test_repeat_runs_counts_least_changes_within_days() -> None:
    664:def test_rework_chains_needs_least_links() -> None:
    674:def test_bullet_leads_reads_each_bold_lead_in_order() -> None:
    684:def test_prompt_keys_names_each_prompt_by_its_block() -> None:

### Call 16

Command:
    sed -n 14,48p tests/test_indicators.py; sed -n 100,135p tests/test_indicators.py; sed -n 320,366p tests/test_indicators.py
Exit: 0
Output:
            {"test": "tests/test_titles.py::test_titles", "file": "tests/test_titles.py",
             "seconds": 0.5, "skipped": False},
            {"test": "tests.test_sync::test_sync", "file": None, "seconds": 0.1, "skipped": True},
        ]  # fmt: skip
        bare = (
            '<testsuite><testcase classname="a" name="b"/>'
            '<testcase classname="a" name="c" time="0"/></testsuite>'
        )
        cases = indicators.junit_times(bare)["cases"]
        assert [(c["test"], c["seconds"]) for c in cases] == [("a::b", None), ("a::c", None)]


    @pytest.mark.parametrize("text", ["", "not xml", "<testsuite>", "<testsuites/>", "<a><b/></a>"])
    def test_junit_that_does_not_parse_is_an_error_not_a_raise(text: str) -> None:
        out = indicators.junit_times(text)
        assert out["cases"] == [] and out["error"], out


    def _change(*paths: str) -> list:
        return [(p, 1, 0) for p in paths]

### Call 17

Command:
    git grep -n "hotspots\|co_change" -- ':!.sdlc/work' ':!.sdlc/retros' | grep -v "^scripts/indicators.py" | cut -c1-220
Exit: 0
Stages: 0 0 0
Output:
    skills/retro/SKILL.md:177:  is a binary or empty file, with `gone` true a deleted one) and `co_change` (pairs three or
    skills/retro/SKILL.md:284:   Each finding cites the `architecture` number behind it: a hotspot, a `co_change` pair, a
    skills/retro/SKILL.md:289:   `hotspots` is one most changes had to touch: say whether that is a boundary missing.
    skills/setup/drafts.md:144:  figures only a language can tell (function hotspots, complexity, dependency cycles) for the
    tests/fixtures/evidence-561-behaviour.evidence.md:191:    **The window.** The retrospective counts since the last retrospective, which may be a day ago. Settings are structure, as hotspots are, so `tune` reuses `ARCH_LOO
    tests/test_function_heat.py:1:"""This repo's function-level hotspots for the retrospective's architecture pass: which top-level
    tests/test_indicators.py:2:medians per tier, hotspots, co-change, the largest files and each kind's totals. No repo needed;
    tests/test_indicators.py:102:def test_hotspots_rank_by_changes_then_churn_and_skip_the_change_folders() -> None:
    tests/test_indicators.py:108:    rows = indicators.hotspots(lookback, {"a.py": 5, "b.py": 80}, lambda p: p.startswith(".sdlc/"))
    tests/test_indicators.py:118:    rows = indicators.hotspots(lookback, {}, _none, present={"logo.png", "empty.py", "keep.py"})
    tests/test_indicators.py:123:def test_co_change_lists_a_pair_only_from_three_changes_together() -> None:
    tests/test_indicators.py:125:    assert indicators.co_change([pair, pair], _none) == []
    tests/test_indicators.py:126:    rows = indicators.co_change([pair, pair, pair, [("a.py", 1, 0)]], _none)
    tests/test_indicators.py:130:def test_co_change_leaves_a_huge_change_out_of_the_pairs() -> None:
    tests/test_indicators.py:132:    assert indicators.co_change([huge, huge, huge], _none) == []
    tests/test_retro.py:2483:    """F1: the hotspots' paths come from numstat, quoted by git's default; the path listing that
    tests/test_retro.py:2488:    hot = _retro(root)["architecture"]["hotspots"]
    tests/test_retro.py:2492:def test_hotspots_look_back_past_the_retrospective_while_size_stays_in_it(tmp_path) -> None:
    tests/test_retro.py:2503:    assert arch["hotspots"][0] == {
    tests/test_retro.py:2506:    assert not any(h["file"].startswith(".sdlc/work/") for h in arch["hotspots"])

### Call 18

Command:
    sed -n 135,160p tests/test_indicators.py
Exit: 0
Output:
            "file": "new.py", "lines": 60, "then": None, "growth": None,
        }  # fmt: skip
        assert all(
            r["then"] is None and r["growth"] is None for r in indicators.largest(now, None, skip)
        )


    def test_totals_count_files_and_lines_per_kind() -> None:
        counts = {"src/a.py": 10, "tests/test_a.py": 4, "README.md": 2, ".sdlc/work/inbox.md": 9}
        out = indicators.totals(counts, indicators.classify, lambda p: p.startswith(".sdlc/work/"))
        assert out == {
            "code": {"files": 1, "lines": 10},
            "tests": {"files": 1, "lines": 4},
            "docs": {"files": 1, "lines": 2},
        }


    def test_it_runs_nothing_and_never_imports_the_script() -> None:
        tree = ast.parse(SOURCE.read_text(encoding="utf-8"))
        names = set()

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_indicators.py")
    s = p.read_text()
    old_start = s.index("def test_hotspots_rank_by_changes_then_churn_and_skip_the_change_folders")
    old_end = s.index("def test_largest_says_growth_only_against_a_then")
    new = '''def test_hotspots_rank_by_changes_then_churn_and_skip_the_change_folders() -> None:
        lookback = [
            [("a.py", 1, 0), ("b.py", 50, 0), (".sdlc/work/001-x/intent.md", 9, 0)],
            [("a.py", 1, 0), ("b.py", 1, 0), ("gone.py", 0, 7)],
            [("a.py", 1, 0), (".sdlc/work/001-x/intent.md", 9, 0)],
        ]
        skip = lambda p: p.startswith(".sdlc/")  # noqa: E731
        rows = indicators.hotspots(lookback, {"a.py": 5, "b.py": 80}, indicators.classify, skip)
        assert rows["tests"] == rows["docs"] == []
        rows = rows["code"]
        assert [r["file"] for r in rows] == ["a.py", "b.py", "gone.py"]
        assert rows[0] == {"file": "a.py", "changes": 3, "lines_changed": 3, "lines": 5, "gone": None}
        assert rows[2]["lines"] is None


    def test_a_hotspot_with_no_lines_says_whether_it_is_gone() -> None:
        """R10 (nit 2026-11-12-1): `git grep -I -c` counts no binary or empty file, so `lines: None`
        alone can't tell one from a deleted file; the base branch's paths can."""
        lookback = [[("logo.png", 0, 0), ("empty.py", 0, 0), ("gone.py", 0, 7)]]
        present = {"logo.png", "empty.py", "keep.py"}
        rows = indicators.hotspots(lookback, {}, indicators.classify, _none, present=present)["code"]
        by = {r["file"]: (r["lines"], r["gone"]) for r in rows}
        assert by == {"logo.png": (None, False), "empty.py": (None, False), "gone.py": (None, True)}


    def test_hotspots_rank_each_kind_apart_so_docs_and_tests_never_crowd_out_code() -> None:
        """674 R1: ten doc files and ten test files that each outrank three code files leave the code
        list holding those three alone; each kind is its own ranking of at most `top` rows."""
        docs = [f"docs/d{n}.md" for n in range(indicators.TOP)]
        tests = [f"tests/test_t{n}.py" for n in range(indicators.TOP)]
        code = ["src/a.py", "src/b.py", "src/c.py"]
        lookback = [[(p, 1, 0) for p in docs + tests]] * 3 + [[(p, 1, 0) for p in code]]
        rows = indicators.hotspots(lookback, {}, indicators.classify, _none)
        assert set(rows) == {"code", "tests", "docs"}
        assert [r["file"] for r in rows["code"]] == code
        assert {r["file"] for r in rows["tests"]} == set(tests)
        assert {r["file"] for r in rows["docs"]} == set(docs)
        many = [[(f"src/m{n}.py", 1, 0) for n in range(indicators.TOP + 5)]]
        assert all(len(v) <= indicators.TOP for v in rows.values())
        assert len(indicators.hotspots(many, {}, indicators.classify, _none)["code"]) == indicators.TOP


    def test_co_change_lists_a_pair_only_from_three_changes_together() -> None:
        pair = [("a.py", 1, 0), ("b.py", 1, 0)]
        empty = {"code": [], "tests": [], "docs": [], "mixed": []}
        assert indicators.co_change([pair, pair], indicators.classify, _none) == empty
        rows = indicators.co_change([pair, pair, pair, [("a.py", 1, 0)]], indicators.classify, _none)
        assert rows == {**empty, "code": [{"files": ["a.py", "b.py"], "together": 3, "changes": [4, 3]}]}


    def test_co_change_leaves_a_huge_change_out_of_the_pairs() -> None:
        huge = [(f"f{n}.py", 1, 0) for n in range(indicators.PAIR_FILES_MAX + 1)]
        rows = indicators.co_change([huge, huge, huge], indicators.classify, _none)
        assert not any(rows.values())


    def test_a_code_with_code_pair_is_never_pushed_out_by_code_and_test_pairs() -> None:
        """674 R2: eleven code-and-test pairs that outrank one code-with-code pair go under `mixed`, and
        the code pair stays under `code`; a pair goes under the kind its two files share."""
        mixed = [[(f"src/m{n}.py", 1, 0), (f"tests/test_m{n}.py", 1, 0)] for n in range(11)]
        lookback = [sum(mixed, [])] * 4 + [[("src/a.py", 1, 0), ("src/b.py", 1, 0)]] * 3
        lookback += [[("docs/x.md", 1, 0), ("docs/y.md", 1, 0)]] * 3
        rows = indicators.co_change(lookback, indicators.classify, _none)
        assert set(rows) == {"code", "tests", "docs", "mixed"}
        assert [r["files"] for r in rows["code"]] == [["src/a.py", "src/b.py"]]
        assert [r["files"] for r in rows["docs"]] == [["docs/x.md", "docs/y.md"]]
        assert len(rows["mixed"]) == indicators.TOP
        assert all({indicators.classify(f) for f in r["files"]} == {"code", "tests"}
                   for r in rows["mixed"])  # fmt: skip
        assert all(len(v) <= indicators.TOP for v in rows.values())


    '''
    s = s[:old_start] + new + s[old_end:]
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_indicators.py -k "hotspot or co_change or code_with_code" 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_indicators.py::test_hotspots_rank_by_changes_then_churn_and_skip_the_change_folders
    FAILED tests/test_indicators.py::test_a_hotspot_with_no_lines_says_whether_it_is_gone
    FAILED tests/test_indicators.py::test_hotspots_rank_each_kind_apart_so_docs_and_tests_never_crowd_out_code
    FAILED tests/test_indicators.py::test_co_change_lists_a_pair_only_from_three_changes_together
    FAILED tests/test_indicators.py::test_co_change_leaves_a_huge_change_out_of_the_pairs
    FAILED tests/test_indicators.py::test_a_code_with_code_pair_is_never_pushed_out_by_code_and_test_pairs
    6 failed, 93 deselected in 0.10s

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/indicators.py")
    s = p.read_text()
    a = s.index("def hotspots(")
    b = s.index("def largest(")
    new = '''def hotspots(
        lookback: list[list[Row]],
        now: dict[str, int],
        kind: Callable[[str], str],
        skip: Callable[[str], bool],
        top: int = TOP,
        present: set[str] | None = None,
    ) -> dict[str, list[dict]]:
        """The files the most changes touched, ties to the more lines changed, ranked apart for each
        kind (674 R1), so docs and tests never crowd code out. `lines` is the file's size on the base
        branch now, None when it has none to count: a binary or empty file, or one that is gone.
        `gone` says which, from `present` (every path on the base branch), and is None without it."""
        changes: Counter = Counter()
        churn: Counter = Counter()
        for rows in lookback:
            for path in _files(rows, skip):
                changes[path] += 1
            for path, added, deleted in rows:
                if not skip(path):
                    churn[path] += (added or 0) + (deleted or 0)
        ranked = sorted(changes, key=lambda p: (-changes[p], -churn[p], p))
        out: dict[str, list[dict]] = {k: [] for k in KINDS}
        for p in ranked:
            rows = out[kind(p)]
            if len(rows) < top:
                rows.append(
                    {
                        "file": p,
                        "changes": changes[p],
                        "lines_changed": churn[p],
                        "lines": now.get(p),
                        "gone": None if present is None else p not in present,
                    }
                )
        return out


    def co_change(
        lookback: list[list[Row]],
        kind: Callable[[str], str],
        skip: Callable[[str], bool],
        least: int = PAIR_LEAST,
        top: int = TOP,
    ) -> dict[str, list[dict]]:
        """Pairs of files `least` or more changes touched together, the most first, then the pair whose
        rarer file nearly always brings the other: under the kind both files share, or `mixed` when
        they differ (674 R2), each list its own ranking. Every list is empty when no pair reaches
        `least`."""
        alone: Counter = Counter()
        together: Counter = Counter()
        for rows in lookback:
            files = _files(rows, skip)
            alone.update(files)
            if len(files) <= PAIR_FILES_MAX:
                together.update(itertools.combinations(sorted(files), 2))
        pairs = [p for p, n in together.items() if n >= least]
        pairs.sort(key=lambda p: (-together[p], -together[p] / min(alone[p[0]], alone[p[1]]), p))
        out: dict[str, list[dict]] = {k: [] for k in (*KINDS, "mixed")}
        for p in pairs:
            first, second = kind(p[0]), kind(p[1])
            rows = out[first if first == second else "mixed"]
            if len(rows) < top:
                rows.append(
                    {"files": list(p), "together": together[p], "changes": [alone[p[0]], alone[p[1]]]}
                )
        return out


    '''
    s = s[:a] + new + s[b:]
    s = s.replace("""    hotspots(lookback, now, skip)             -> [row]
        co_change(lookback, skip)                 -> [row]""", """    hotspots(lookback, now, kind, skip)       -> {kind: [row]}
        co_change(lookback, kind, skip)           -> {kind | "mixed": [row]}""")
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_indicators.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 72%]
    ...........................                                              [100%]
    99 passed in 0.70s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_indicators.py::test_hotspots_rank_each_kind_apart_so_docs_and_tests_never_crowd_out_code tests/test_indicators.py::test_a_code_with_code_pair_is_never_pushed_out_by_code_and_test_pairs 2>&1 | grep -E "^E  |assert|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
            assert set(rows) == {"code", "tests", "docs"}
    >       assert [r["file"] for r in rows["code"]] == code
    E       AssertionError: assert [] == ['src/a.py', ...', 'src/c.py']
    E
    E         Right contains 3 more items, first extra item: 'src/a.py'
    E         Use -v to get more diff
            assert set(rows) == {"code", "tests", "docs", "mixed"}
    >       assert [r["files"] for r in rows["code"]] == [["src/a.py", "src/b.py"]]
    E       AssertionError: assert [] == [['src/a.py', 'src/b.py']]
    E
    E         Right contains one more item: ['src/a.py', 'src/b.py']
    E         Use -v to get more diff

### Call 22

Command:
    uv run --group dev pytest -q tests/test_indicators.py::test_a_code_with_code_pair_is_never_pushed_out_by_code_and_test_pairs 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [['src/m0.py'..._m4.py'], ...] == [['src/a.py', 'src/b.py']]
    E
    E         At index 0 diff: ['src/m0.py', 'tests/test_m0.py'] != ['src/a.py', 'src/b.py']
    E         Left contains 9 more items, first extra item: ['src/m1.py', 'tests/test_m1.py']

### Call 23

Command:
    uv run --group dev pytest -q tests/test_indicators.py 2>&1 | tail -1; git diff --stat
Exit: 0
Output:
    99 passed in 0.16s
     scripts/indicators.py    | 61 +++++++++++++++++++++++++++++-------------------
     tests/test_indicators.py | 51 +++++++++++++++++++++++++++++++++++-----
     2 files changed, 82 insertions(+), 30 deletions(-)

### Call 24

Command:
    sed -n 2440,2530p tests/test_retro.py; grep -n "def test_the_architecture_block_stays_small_however_large_the_repo" -A40 tests/test_retro.py | head -50
Exit: 0
Stages: 0 0
Output:
    2724-    root = _repo(tmp_path)
    2725-    cfg = sdlc.load_config(root)[0]
    2726-    cfg["git"]["base"] = None
    2727-    assert sdlc.retro._architecture(root, cfg, None, [], sdlc.retro._kind(cfg)) is None
    2728-
    2729-
    2730-# ---------------------------------------------------------------- retro-commit and outcomes
    2731-
    2732-
    2733-def test_retro_commit_takes_the_product_doc_too(tmp_path: Path, capsys) -> None:
    2734-    root = _repo(tmp_path)
    2735-    _product(root)
    2736-    _git(root, "add", "-A")
    2737-    _git(root, "commit", "-q", "-m", "product doc")
    2738-    _direction(root)
    2739-    text = PRODUCT.replace(
    2740-        "- O1. **Unaided setup.** A new user finishes setup unaided", "- ~~O1. Setup~~ Done: 001"
    2741-    )
    2742-    (root / ".sdlc" / "PRODUCT.md").write_text(text, encoding="utf-8")
    2743-    code = sdlc.retro.cmd_retro_commit(root, date(2026, 10, 24))

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    s = s.replace('''    hot = _retro(root)["architecture"]["hotspots"]
        assert hot[0]["changes"] == 2 and hot[0]["gone"] is False, hot[0]
    ''', '''    hot = _retro(root)["architecture"]["hotspots"]["code"]
        assert hot[0]["changes"] == 2 and hot[0]["gone"] is False, hot[0]


    def test_a_hosts_test_paths_decide_which_hotspot_list_a_path_is_in(tmp_path) -> None:
        """674 R3: the lists are keyed through `_kind(cfg)`, so a path under `retro.test_paths` that
        the conventions read as code is a test's hotspot, and in no other list."""
        root = _repo(tmp_path)
        _config(root, '[retro]\\ntest_paths = ["checks/"]\\n')
        for name in ("001-reopen-drafts", "002-draft-titles", "003-sync-drafts"):
            _close(root, name, files=("checks/a.sh", "src/a.py"))
        arch = _retro(root)["architecture"]
        where = [k for k, rows in arch["hotspots"].items() if any(r["file"] == "checks/a.sh" for r in rows)]
        assert where == ["tests"], arch["hotspots"]
        assert [r["files"] for r in arch["co_change"]["mixed"]] == [["checks/a.sh", "src/a.py"]]
        assert set(arch["co_change"]) == {"code", "tests", "docs", "mixed"}
    ''')
    s = s.replace('''    assert arch["hotspots"][0] == {
            "file": "src/a.py", "changes": 2, "lines_changed": 2, "lines": 2, "gone": False,
        }  # fmt: skip
        assert not any(h["file"].startswith(".sdlc/work/") for h in arch["hotspots"])''', '''    assert arch["hotspots"]["code"][0] == {
            "file": "src/a.py", "changes": 2, "lines_changed": 2, "lines": 2, "gone": False,
        }  # fmt: skip
        every = [h for rows in arch["hotspots"].values() for h in rows]
        assert not any(h["file"].startswith(".sdlc/work/") for h in every)''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "non_ascii_hotspot or test_paths_decide or look_back_past or stays_small_however_large_the_repo" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       TypeError: hotspots() missing 1 required positional argument: 'skip'
    E       TypeError: hotspots() missing 1 required positional argument: 'skip'
    E       TypeError: hotspots() missing 1 required positional argument: 'skip'
    E       TypeError: hotspots() missing 1 required positional argument: 'skip'
    4 failed, 451 deselected in 5.81s

### Call 26

Command:
    grep -n "_architecture(" scripts/retro.py | head; uv run --group dev pytest -q tests/test_retro.py -k "non_ascii_hotspot or test_paths_decide or look_back_past or stays_small_however_large_the_repo" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    5861:        "architecture": _architecture(home, cfg, since, changes, kind, lookback),
    6057:def _architecture(
    4 passed, 451 deselected in 4.31s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_a_hosts_test_paths_decide_which_hotspot_list_a_path_is_in 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'code': [{'file': 'checks/a.sh', 'changes': 3, 'lines_changed': 3, 'lines': 3, ...}, {'file': 'src/a.py', 'changes': ...': 3, ...}, {'file': '.sdlc/config.toml', 'changes': 1, 'lines_changed': 2, 'lines': 2, ...}],
    E       assert ['code'] == ['tests']
    E

### Call 28

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_a_hosts_test_paths_decide_which_hotspot_list_a_path_is_in 2>&1 | tail -1; sed -n 6057,6066p scripts/retro.py
Exit: 0
Output:
    1 passed in 1.54s
    def _architecture(
        home: Path, cfg: dict, since: dict | None, changes: list[dict], kind, lookback=None
    ) -> dict | None:
        """What the architecture pass reads: size per tier over the window; hotspots and co-change
        over `lookback` (`_lookback()`, read here when not given); the largest files and each
        kind's totals now and at the last retrospective; and the host's `retro.indicators` output,
        through `_evidence()`. None without a base branch."""
        trunk = cfg["git"]["base"]
        if not trunk:
            return None

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_indicators.py")
    s = p.read_text()
    s = s.replace('''    assert out["cases"] == [
            {"test": "tests.test_drafts::test_reopen", "file": "tests/test_drafts.py",
             "seconds": 1.25, "skipped": False},
            {"test": "tests.test_drafts::test_save", "file": None, "seconds": None, "skipped": False},
            {"test": "tests/test_titles.py::test_titles", "file": "tests/test_titles.py",
             "seconds": 0.5, "skipped": False},
            {"test": "tests.test_sync::test_sync", "file": None, "seconds": 0.1, "skipped": True},
        ]  # fmt: skip''', '''    assert out["cases"] == [
            {"test": "tests.test_drafts::test_reopen", "file": "tests/test_drafts.py",
             "classname": "tests.test_drafts", "seconds": 1.25, "skipped": False},
            {"test": "tests.test_drafts::test_save", "file": None, "classname": "tests.test_drafts",
             "seconds": None, "skipped": False},
            {"test": "tests/test_titles.py::test_titles", "file": "tests/test_titles.py",
             "classname": None, "seconds": 0.5, "skipped": False},
            {"test": "tests.test_sync::test_sync", "file": None, "classname": "tests.test_sync",
             "seconds": 0.1, "skipped": True},
        ]  # fmt: skip''')
    anchor = '''@pytest.mark.parametrize("text", ["", "not xml", "<testsuite>", "<testsuites/>", "<a><b/></a>"])'''
    new = '''def test_junit_files_sums_each_file_and_never_turns_a_classname_into_a_path() -> None:
        """674 R4: cases sum per `file`, else per `classname` verbatim; a case with neither is in no
        row; `cases` counts the skipped, `seconds` the timed alone, `share` of every timed second, to
        three places; ranked by seconds, then file, at most `top`."""
        cases = [
            {"file": "tests/test_a.py", "classname": "tests.test_a", "seconds": 3.0, "skipped": False},
            {"file": "tests/test_a.py", "classname": "tests.test_a", "seconds": 1.0, "skipped": False},
            {"file": "tests/test_a.py", "classname": "tests.test_a", "seconds": None, "skipped": True},
            {"file": None, "classname": "tests.test_sync", "seconds": 2.0, "skipped": False},
            {"file": "tests/test_b.py", "classname": None, "seconds": 2.0, "skipped": False},
            {"file": None, "classname": None, "seconds": 1.0, "skipped": False},
            {"file": "tests/test_c.py", "classname": None, "seconds": None, "skipped": False},
        ]
        rows = indicators.junit_files(cases)
        assert rows == [
            {"file": "tests/test_a.py", "cases": 3, "seconds": 4.0, "share": 0.444},
            {"file": "tests.test_sync", "cases": 1, "seconds": 2.0, "share": 0.222},
            {"file": "tests/test_b.py", "cases": 1, "seconds": 2.0, "share": 0.222},
            {"file": "tests/test_c.py", "cases": 1, "seconds": 0, "share": 0.0},
        ]
        assert [r["file"] for r in indicators.junit_files(cases, top=2)] == [
            "tests/test_a.py", "tests.test_sync",
        ]  # fmt: skip
        read = indicators.junit_times(SUITES)["cases"]
        assert {r["file"] for r in indicators.junit_files(read)} == {
            "tests/test_drafts.py", "tests.test_drafts", "tests/test_titles.py", "tests.test_sync",
        }  # fmt: skip
        assert indicators.junit_files([]) == []


    '''
    s = s.replace(anchor, new + anchor)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_indicators.py -k "junit" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [{'test': 'te...ipped': True}] == [{'test': 'te...s': 0.1, ...}]
    E
    E         At index 0 diff: {'test': 'tests.test_drafts::test_reopen', 'file': 'tests/test_drafts.py', 'seconds': 1.25, 'skipped': False} != {'test': 'tests.test_drafts::test_reopen', 'file': 'tests/test_drafts.py', 'classname': 'tests.test_
    E         Use -v to get more diff
    E       AttributeError: module 'sdlc_indicators_test' has no attribute 'junit_files'. Did you mean: 'junit_times'?
    2 failed, 5 passed, 93 deselected in 0.14s

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/indicators.py")
    s = p.read_text()
    old = '''    """Every `<testcase>` of a JUnit XML report, at any depth, with its id (`classname::name`, or
        `file::name` without a classname), `file`, `seconds` and whether it was `skipped`. Text that
        isn't XML, or holds no test case, is an `error`, never a raise."""'''
    new = '''    """Every `<testcase>` of a JUnit XML report, at any depth, with its id (`classname::name`, or
        `file::name` without a classname), `file`, `classname` as the report gives it, `seconds` and
        whether it was `skipped`. Text that isn't XML, or holds no test case, is an `error`, never a
        raise."""'''
    assert old in s
    s = s.replace(old, new)
    old = '''                "file": case.get("file"),
                    "seconds": _seconds(case.get("time")),'''
    assert old in s
    s = s.replace(old, '''                "file": case.get("file"),
                    "classname": case.get("classname"),
                    "seconds": _seconds(case.get("time")),''')
    anchor = "def _is_data(path: str) -> bool:"
    s = s.replace(anchor, '''def junit_files(cases: list[dict], top: int = TOP) -> list[dict]:
        """`junit_times()`'s cases summed per file (674 R4): keyed by the case's `file`, else its
        `classname` verbatim, never turned into a path; a case with neither is in no row. Each row's
        `cases` counts the skipped too, `seconds` the timed alone, and `share` is of every timed
        second, to three places. The most seconds first, then by file, at most `top`."""
        counts: Counter = Counter()
        seconds: Counter = Counter()
        total = 0.0
        for case in cases:
            timed = None if case["skipped"] else case["seconds"]
            total += timed or 0
            key = case.get("file") or case.get("classname")
            if not key:
                continue
            counts[key] += 1
            seconds[key] += timed or 0
        ranked = sorted(counts, key=lambda k: (-seconds[k], k))[:top]
        return [
            {"file": k, "cases": counts[k], "seconds": round(seconds[k], 3),
             "share": round(seconds[k] / total, 3) if total else 0.0}
            for k in ranked
        ]  # fmt: skip


    ''' + anchor)
    s = s.replace('''    junit_times(text)                         -> {cases, error}             a JUnit XML report
    ''', '''    junit_times(text)                         -> {cases, error}             a JUnit XML report
        junit_files(cases, top)                   -> [{file, cases, seconds, share}]   per file
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_indicators.py 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 0 0 0
Output:
    100 passed in 0.17s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_indicators.py::test_junit_files_sums_each_file_and_never_turns_a_classname_into_a_path 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [{'file': 'te...'share': 0.0}] == [{'file': 'te...'share': 0.0}]
    E
    E         At index 1 diff: {'file': 'tests/test_b.py', 'cases': 1, 'seconds': 2.0, 'share': 0.222} != {'file': 'tests.test_sync', 'cases': 1, 'seconds': 2.0, 'share': 0.222}
    E         Use -v to get more diff

### Call 32

Command:
    uv run --group dev pytest -q tests/test_indicators.py 2>&1 | tail -1; grep -n "test_times_unset_failed_and_ok\|def test_the_tests_block_stays_small_however_large_the_suite" tests/test_retro.py
Exit: 0
Output:
    100 passed in 0.18s
    2259:def test_times_unset_failed_and_ok(tmp_path: Path) -> None:
    2304:def test_the_tests_block_stays_small_however_large_the_suite(tmp_path: Path) -> None:

### Call 33

Command:
    sed -n 2215,2440p tests/test_retro.py
Exit: 0
Output:
    def test_reference_names_test_times_and_its_format() -> None:
        """R12: the sample, the commands `sdlc.py` runs, and *Retrospectives*' contract."""
        text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        sample = text.split("[retro]\n")[1].split("\n[")[0]
        assert "test_times = [" in sample
        runs = " ".join(text.split("The commands `sdlc.py` runs itself")[1].split(")")[0].split())
        assert "`retro.test_times`" in runs
        retros = " ".join(text.split("## Retrospectives")[1].split("\n## ")[0].split())
        for needed in ("`retro.test_times`", "JUnit XML", "`<testcase>`", "600", "5,000,000",
                       "`tests`", "`drifted`", "`slow`", "`due`", "pruning pass"):  # fmt: skip
            assert needed in retros, needed


    def test_nothing_but_retro_runs_test_times(tmp_path: Path, capsys, monkeypatch) -> None:
        """R2: `vet`, `status`, `config`, `readiness` and `retro --report` never run it."""
        root = _repo(tmp_path)
        _config(root, '[retro]\ntest_times = ["touch ran-times"]\n')
        monkeypatch.chdir(root)

### Call 34

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_times_unset_failed_and_ok 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    ________________________ test_times_unset_failed_and_ok ________________________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4473/test_times_unset_failed_and_ok0')
        def test_times_unset_failed_and_ok(tmp_path: Path) -> None:

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''        "slowest": slowest,
            "slow": slow,
        }
    '''
    assert s.count(old) == 1
    s = s.replace(old, '''        "slowest": slowest,
            "slow": slow,
            "files": indicators.junit_files(cases),
        }
    ''')
    old = '''    with the counts, the median and the `TOP` slowest, `slow` those at least `SLOW_OVER` times
        the median and `SLOW_LEAST` seconds. Each command's row says what it gave, never its output."""'''
    assert old in s
    s = s.replace(old, '''    with the counts, the median and the `TOP` slowest, `slow` those at least `SLOW_OVER` times
        the median and `SLOW_LEAST` seconds, and `files`, the `TOP` files by seconds
        (`indicators.junit_files()`, 674 R5). Each command's row says what it gave, never its
        output."""''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py::test_times_unset_failed_and_ok tests/test_retro.py::test_the_tests_block_stays_small_however_large_the_suite 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 0 0 0
Output:
    2 passed in 1.31s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_times_unset_failed_and_ok 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    ________________________ test_times_unset_failed_and_ok ________________________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-4476/test_times_unset_failed_and_ok0')
        def test_times_unset_failed_and_ok(tmp_path: Path) -> None:

### Call 37

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_times_unset_failed_and_ok 2>&1 | grep -E "^E   " | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [{'file': 'te...'share': 1.0}] == [{'file': 'te...'share': 0.0}]
    E
    E         At index 0 diff: {'file': 'tests/test_drafts.py', 'cases': 2, 'seconds': 3.0, 'share': 1.0} != {'file': 'tests/test_drafts.py', 'cases': 3, 'seconds': 3.0, 'share': 1.0}

### Call 38

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_times_unset_failed_and_ok 2>&1 | tail -1; git diff --stat
Exit: 0
Output:
    1 passed in 0.20s
     scripts/indicators.py    | 92 ++++++++++++++++++++++++++++++++++--------------
     scripts/retro.py         | 12 ++++---
     tests/test_indicators.py | 91 +++++++++++++++++++++++++++++++++++++++++------
     tests/test_retro.py      | 26 ++++++++++++--
     4 files changed, 178 insertions(+), 43 deletions(-)

### Call 39

Command:
    grep -n "experience_last\|_last_rows(" scripts/retro.py | head; grep -n "^def retro(" scripts/retro.py; grep -n "def _state\b\|def _state(" -A12 tests/test_retro.py | head -20
Exit: 0
Stages: 0 0
Output:
    4404:# The pillar table's header line, which the next retrospective reads back (`_last_rows()`).
    4546:    (`experience_last`, 190 R9), from the same read of its report. Each closed change keeps
    4590:    last = _last_rows(home, since)
    4606:        "experience_last": last["experience"],
    5871:        "experience": {"last": f["experience_last"]},
    6098:def _last_rows(home: Path, since: dict | None) -> dict[str, dict]:
    5759:def retro(home: Path, cfg: dict, today: date | None = None) -> dict:
    169:def _state(root: Path) -> tuple[str, str]:
    170-    return _git(root, "status", "--porcelain"), _git(root, "rev-parse", "HEAD")
    171-
    172-
    173-def _record(root: Path, day: str = "2026-10-10") -> None:
    174-    (root / ".sdlc").mkdir(exist_ok=True)
    175-    (root / ".sdlc" / "DIRECTION.md").write_text(f"# Direction\n\n{day}\n", encoding="utf-8")
    176-    _git(root, "add", "-A")
    177-    _git(root, "commit", "-q", "-m", f"Retrospective {day}")
    178-
    179-
    180-# ---------------------------------------------------------------- where retro's code lives
    181-

### Call 40

Command:
    sed -n 4540,4612p scripts/retro.py; sed -n 5759,5780p scripts/retro.py; sed -n 5850,5900p scripts/retro.py
Exit: 0
Output:
        `unknown` for every change with no valid `origin:` line, never folded into `self`."""
        out: dict = {"host": [], "self": [], "unknown": []}
        for rec in changes:
            out[rec.get("origin") if rec.get("origin") in sdlc.ORIGINS else "unknown"].append(
                rec["name"]
            )
        return {**out, "n": len(changes)}


    def _change_rows(home: Path, rec: dict) -> tuple[str | None, list]:
        """A closed change's numstat rows: its whole branch from where it started, or, with no start,
        its last commit alone. The start comes first, None when it couldn't be found."""
        base = sdlc._change_base(home, rec["name"], rec["sha"], rec["close_sha"])
        if base:
            numstat = sdlc._git(home, "diff", "--numstat", "--no-renames", base, rec["sha"]) or ""
        else:
            numstat = (
                sdlc._git(home, "diff-tree", "--no-commit-id", "--numstat", "-r", rec["sha"]) or ""
            )
        return base, indicators.numstat_rows(numstat)

### Call 41

Command:
    grep -n "^def _table\|^def _num\b\|^def _num(\|^def _code(" -A14 scripts/retro.py | head -50; grep -n "^NO_INDICATORS" -A3 scripts/retro.py
Exit: 0
Output:
    --
    3534:def _num(value) -> str:
    3535-    """A figure as the report writes it, `—` for none."""
    3536-    return "—" if value is None else indicators.number(value)
    3537-
    3538-
    3539-def _scorecard_text(
    3540-    card: dict | None, value: dict | None, process: dict, spend: dict | None,
    3541-    metrics: dict | None, cost: dict | None, harness: dict | None = None,
    3542-    unmeasured: list[dict] | None = None,
    3543-) -> str:  # fmt: skip
    3544-    """`## Scorecard`: the Value band (`_value_text()`) and how outcomes are scored, the pillar
    3545-    table under `SCORECARD_HEAD`, which the next retrospective reads back, and what guards the
    3546-    pillars that have no guardrail row; then the Trust band: the coverage lines, what changed
    3547-    underneath, what Claude Code offers, and the signals no record holds."""
    3548-    parts = []
    3484:NO_INDICATORS = (
    3485-    "No indicators set: name commands in retro.indicators (.sdlc/config.toml) to see them here."
    3486-)
    3487-

### Call 42

Command:
    grep -n "render_report(" tests/*.py | head -20; grep -n "def _figures\|def _report_figures\|def _process_fixture\|{{experience}}" tests/test_retro.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_retro.py:2717:    text = sdlc.retro.render_report(template, {"process": _views([])}, indicators=host)
    tests/test_retro.py:2946:    text = sdlc.retro.render_report(template, {"process": out})
    tests/test_retro.py:2954:    text = sdlc.retro.render_report(
    tests/test_retro.py:3425:    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    tests/test_retro.py:3458:    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    tests/test_retro.py:3487:    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    tests/test_retro.py:3494:    text = sdlc.retro.render_report(template, {"process": _views(changes[:1])})
    tests/test_retro.py:3548:    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    tests/test_retro.py:3567:    text = sdlc.retro.render_report(template, {"process": _views(both)})
    tests/test_retro.py:3572:    alone = sdlc.retro.render_report(
    tests/test_retro.py:4158:    text = sdlc.retro.render_report("{{window}}", {"process": process})
    tests/test_retro.py:5218:    alone = sdlc.retro.render_report(template, {"process": views})
    tests/test_retro.py:5220:    empty = sdlc.retro.render_report(template, {"process": _views([])})
    tests/test_retro.py:6112:    assert "By way of building" not in sdlc.retro.render_report(
    tests/test_retro.py:7985:    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    7847:    """190 R10: `{{experience}}` is optional, so an override without it isn't breaking."""
    7849:    assert "{{experience}}" not in reads.get("placeholders", ())
    7857:    old = template.replace("## Experience\n\n{{experience}}\n\n", "")
    7858:    assert old != template and "{{experience}}" not in old
    7880:                   "`{{experience}}`"):  # fmt: skip

### Call 43

Command:
    sed -n 2700,2730p tests/test_retro.py; sed -n 7760,7900p tests/test_retro.py
Exit: 0
Output:
            assert needed in retros, needed
        process = (ROOT / "docs" / "PROCESS.md").read_text(encoding="utf-8")
        assert "the experience draft" in process.split('written["writes:')[1].split("\n")[0]


    def test_reference_and_step_0_name_the_aim_keys() -> None:
        """190 R14 (nit 2026-11-19-18): the aim keys 168 added are named where a reader looks."""
        text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        retros = text.split("## Retrospectives")[1].split("\n## ")[0]
        skill = (ROOT / "skills" / "retro" / "SKILL.md").read_text(encoding="utf-8")
        step0 = skill.split("## Step 0")[1].split("\n## Step 1")[0]
        for key in ("`work_mix`", "`time_to_users`", "`follow_through`"):
            assert key in retros, key
            assert key in step0, key


    # ---------------------------------------------------------------- origins


    def _from(name: str, origin: str | None) -> str:

### Call 44

Command:
    grep -n "^SECTIONS\|^def _report\b\|^def _report(\|^def _part\|^DAY =\|^def _direction" -A8 tests/test_retro.py | head -60; grep -rn '"Indicators"' tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    7164:def _report(root: Path) -> str:
    7165-    return sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    7166-
    7167-
    7168-def test_the_report_s_sections_come_in_order(tmp_path: Path) -> None:
    7169-    """184 R1: the template's `##` sections, in order, each with its one placeholder, and none
    7170-    left in the report."""
    7171-    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    7172-    assert re.findall(r"^## (.+)$", template, re.M) == SECTIONS
    --
    7540:DAY = date(2026, 10, 24)
    7541-
    7542-
    7543-def test_retro_commit_refuses_an_insight_missing_a_field(tmp_path: Path, capsys) -> None:
    7544-    """189 R6: a field left out, or empty, is a refusal naming the question and the field, found
    7545-    before anything is written."""
    7546-    root = _repo(tmp_path)
    7547-    _direction(root)
    7548-    _draft(root, DAY, Speed={"Recommendation": None}, Cost={"Headline": ""})
    tests/test_retro.py:7146:    "Indicators",

### Call 45

Command:
    sed -n 7139,7154p tests/test_retro.py; grep -n "^def _views" -A5 tests/test_retro.py | head; grep -n "^from\|^import" tests/test_retro.py | head -20
Exit: 0
Stages: 0 0
Output:
    2904:def _views(changes: list[dict]) -> dict:
    2905-    rework = [{"change": "003-c", "reworks": "001-a", "via": ["reworks"], "days": 1}]
    2906-    since = {"sha": "x", "date": "2026-10-01"}
    2907-    return sdlc.retro.process_views(changes, [], rework, [{}, {}], BUGS, since, date(2026, 10, 24))
    2908-
    2909-
    9:from __future__ import annotations
    11:import contextlib
    12:import importlib.util
    13:import json
    14:import os
    15:import re
    16:import shutil
    17:import subprocess
    18:import sys
    19:from collections import Counter
    20:from datetime import date
    21:from pathlib import Path
    23:import pytest

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    s = s.replace('''    "Indicators",
        "Autonomy",
        "Cost",''', '''    "Indicators",
        "Tests",
        "Autonomy",
        "Cost",''', 1)
    anchor = '''# ---------------------------------------------------------------- origins
    '''
    assert s.count(anchor) == 1
    new = '''# ---------------------------------------------------------------- the Tests section (674)

    TESTS_HEADER = "| Test figure | Value | Last retrospective | Change |"


    def _reading_path(root: Path) -> Path:
        return root / ".git" / sdlc.retro.TESTS_READING


    def _kept(root: Path) -> dict:
        return json.loads(_reading_path(root).read_text(encoding="utf-8"))


    def _ok_reading(day: str, tests: int, seconds: float, files: list[tuple]) -> dict:
        return {
            "version": 1, "day": day, "state": "ok", "tests": tests, "seconds": seconds,
            "files": [{"file": f, "cases": n, "seconds": sec, "share": share}
                      for f, n, sec, share in files],
            "failed": [],
        }  # fmt: skip


    def test_retro_keeps_a_reading_of_the_test_times_and_no_output(tmp_path: Path, capsys) -> None:
        """674 R6: the JSON run keeps the day, state, counts, files and each failure's kind in the git
        common dir; never a command's output, its stderr or a test's id. Unset keeps nothing, and a
        write that fails changes nothing `retro` prints or returns."""
        root = _repo(tmp_path)
        assert sdlc.retro.cmd_retro(root) == 0
        capsys.readouterr()
        assert not _reading_path(root).exists(), "unset keeps nothing"
        _junit(tmp_path / "junit.xml", [2.0, 1.0])
        leak = "echo leaked-out; echo leaked-err >&2; exit 3"
        _config(root, f'[retro]\\ntest_times = ["cat {(tmp_path / "junit.xml").as_posix()}", "{leak}"]\\n')
        assert sdlc.retro.cmd_retro(root) == 0
        printed = json.loads(capsys.readouterr().out)
        kept = _kept(root)
        assert set(kept) == {"version", "day", "state", "tests", "seconds", "files", "failed"}
        assert (kept["day"], kept["state"]) == (date.today().isoformat(), "ok")
        assert (kept["tests"], kept["seconds"], kept["failed"]) == (2, 3.0, ["exited 3"])
        assert kept["files"] == printed["tests"]["times"]["files"]
        raw = _reading_path(root).read_text(encoding="utf-8")
        assert "leaked" not in raw and "::" not in raw, raw
        _config(root, f'[retro]\\ntest_times = ["{leak}", "echo not xml", "exec /nowhere/at-all"]\\n')
        assert sdlc.retro.cmd_retro(root) == 0
        capsys.readouterr()
        kept = _kept(root)
        assert kept["state"] == "failed" and kept["failed"] == [
            "exited 3", "not JUnit XML", "exited 127",
        ], kept  # fmt: skip
        assert "leaked" not in _reading_path(root).read_text(encoding="utf-8")
        _reading_path(root).unlink()
        _reading_path(root).mkdir()
        assert sdlc.retro.cmd_retro(root) == 0
        assert json.loads(capsys.readouterr().out)["tests"]["times"]["state"] == "failed"


    def test_the_tests_table_reads_back_into_the_next_report(tmp_path: Path) -> None:
        """674 R7: `## Tests` shows cases, seconds and each file's seconds and share under its header,
        which `_last_rows()` reads back; the next report shows each against it, `value − last`, and
        `—` for a file new to the list."""
        template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
        first = _ok_reading("2026-10-24", 120, 30.5, [("tests/test_a|b.py", 100, 20.0, 0.656),
                                                      ("tests.test_sync", 20, 10.5, 0.344)])  # fmt: skip
        text = sdlc.retro.render_report(template, {"process": _views([])}, tests=first)
        assert TESTS_HEADER in _part(text, "Tests")
        root = _repo(tmp_path)
        rel = sdlc.retro.report_rel(DAY)
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Retrospective 2026-10-24")
        last = sdlc.retro._last_rows(root, {"sha": "HEAD", "date": "2026-10-24"})["tests"]
        assert last == {
            ("Cases",): 120, ("Seconds",): 30.5,
            ("Seconds: tests/test_a|b.py",): 20, ("Share: tests/test_a|b.py",): 0.656,
            ("Seconds: tests.test_sync",): 10.5, ("Share: tests.test_sync",): 0.344,
        }  # fmt: skip
        second = _ok_reading("2026-10-31", 130, 28.0, [("tests/test_a|b.py", 105, 21.0, 0.75),
                                                       ("tests/test_new.py", 25, 7.0, 0.25)])  # fmt: skip
        text = sdlc.retro.render_report(
            template, {"process": _views([]), "tests_last": last}, tests=second
        )
        part = _part(text, "Tests")
        for row in ("| Cases | 130 | 120 | +10 |", "| Seconds | 28 | 30.5 | −2.5 |",
                    "| Seconds: tests/test_a\\\\|b.py | 21 | 20 | +1 |",
                    "| Share: tests/test_a\\\\|b.py | 0.75 | 0.656 | +0.094 |",
                    "| Seconds: tests/test_new.py | 7 | — | — |"):  # fmt: skip
            assert row in part, (row, part)
        assert "test_sync" not in part


    def test_tests_without_figures_is_one_sentence(tmp_path: Path, capsys) -> None:
        """674 R8: unset, no reading for the report's day (missing, another day's, unreadable), or a
        failed one: one sentence, no table and no old figure; a failure's sentence names each kind of
        failure alone, nothing a command printed."""
        template = "## Tests\\n\\n{{tests}}\\n"
        unset = sdlc.retro.render_report(template, {"process": _views([])})
        assert "|" not in unset and "retro.test_times" in unset
        root = _repo(tmp_path)
        _config(root, '[retro]\\ntest_times = ["echo leaked-out; echo leaked-err >&2; exit 3"]\\n')
        cfg = sdlc.load_config(root)[0]
        day = date.today()
        seen = set()
        for kept in (None, "garbage", _ok_reading("2026-10-23", 9, 9.0, [("tests/old.py", 9, 9.0, 1)])):
            if kept is not None:
                _reading_path(root).write_text(
                    kept if isinstance(kept, str) else json.dumps(kept), encoding="utf-8"
                )
            view = sdlc.retro._kept_tests(root, cfg, day)
            text = sdlc.retro.render_report(template, {"process": _views([])}, tests=view)
            assert "|" not in text and "old.py" not in text and text.count(".") >= 1, text
            seen.add(text)
        assert len(seen) == 1, "a missing, unreadable or old reading reads the same"
        assert sdlc.retro.cmd_retro(root) == 0
        capsys.readouterr()
        text = sdlc.retro.retro_report(root, cfg, day)
        part = _part(text, "Tests")
        assert "exited 3" in part and "leaked" not in part and TESTS_HEADER not in part, part
        assert "\\n" not in part.strip(), "one sentence"


    def test_retro_commit_renders_the_kept_reading_and_never_reruns_test_times(
        tmp_path: Path, capsys
    ) -> None:
        """674 R9: `retro-commit` after `retro` reads the kept reading under its lock, runs no
        `retro.test_times`, and commits the reading's figures in its Tests table."""
        root = _repo(tmp_path)
        _junit(tmp_path / "junit.xml", [2.0, 1.0])
        ran = (tmp_path / "ran-times").as_posix()
        report = (tmp_path / "junit.xml").as_posix()
        _config(root, f'[retro]\\ntest_times = ["touch {ran} && cat {report}"]\\n')
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "config")
        assert sdlc.retro.cmd_retro(root) == 0
        capsys.readouterr()
        assert Path(ran).exists()
        Path(ran).unlink()
        _direction(root)
        assert sdlc.retro.cmd_retro_commit(root) == 0, capsys.readouterr().out
        assert not Path(ran).exists(), "retro-commit ran retro.test_times"
        committed = _git(root, "show", f"HEAD:{sdlc.retro.report_rel(date.today())}")
        part = _part(committed, "Tests")
        assert TESTS_HEADER in part and "| Cases | 2 |" in part and "| Seconds | 3 |" in part, part
        assert "| Seconds: tests/test_drafts.py | 3 |" in part, part


    def test_tests_is_not_a_template_read_and_an_override_without_it_renders() -> None:
        """674 R10: `{{tests}}` is optional, as `{{experience}}` is: an override without it renders,
        raising nothing and leaving no placeholder."""
        reads = sdlc.TEMPLATE_READS["retro.md"]
        assert "{{tests}}" not in reads.get("placeholders", ())
        assert "Tests" not in reads.get("headings", ())
        template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
        old = template.replace("## Tests\\n\\n{{tests}}\\n\\n", "")
        assert old != template and "{{tests}}" not in old
        reading = _ok_reading("2026-10-24", 2, 3.0, [("tests/test_a.py", 2, 3.0, 1.0)])
        text = sdlc.retro.render_report(old, {"process": _views([])}, tests=reading)
        assert "{{" not in text and TESTS_HEADER not in text


    '''
    s = s.replace(anchor, new + anchor)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "kept_reading or reads_back_into_the_next or without_figures_is_one or reruns_test_times or override_without_it_renders or sections_come_in_order" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['Window', 'S...Quality', ...] == ['Window', 'S...Quality', ...]
    E
    E         At index 7 diff: 'Autonomy' != 'Tests'
    E         Right contains one more item: 'Hosts'
    E         Use -v to get more diff
    E       TypeError: render_report() got an unexpected keyword argument 'tests'
            failed one: one sentence, no table and no old figure; a failure's sentence names each kind of
    E       AssertionError: assert ('|' not in '## Tests\n\n{{tests}}\n'
    E
    E         '|' is contained here:
    E           ## Tests
    E

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("templates/retro.md")
    s = p.read_text()
    old = """> figures in a section of its own, then the hosts: the counts from other repos
    > using this process, read only where the process itself is built. `sdlc.py retro-commit` writes
    > it and commits it with the retrospective; `sdlc.py retro` gives the same figures, and the next
    > retrospective reads back the scorecard's table, the experience's and the indicators'."""
    assert old in s, "note"
    s = s.replace(old, """> figures in a section of its own, the suite's run times from `retro.test_times` among them, then the
    > hosts: the counts from other repos using this process, read only where the process itself is
    > built. `sdlc.py retro-commit` writes it and commits it with the retrospective; `sdlc.py retro`
    > gives the same figures, and the next retrospective reads back the scorecard's table, the
    > experience's, the indicators' and the tests'.""")
    s = s.replace("## Indicators\n\n{{indicators}}\n\n", "## Indicators\n\n{{indicators}}\n\n## Tests\n\n{{tests}}\n\n")
    p.write_text(s)
    EOF
    sed -n 1,16p templates/retro.md
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 8, in <module>
    AssertionError: note
    # Retrospective report

    > How the process ran from {{since}} to {{today}}, from the numbers `/sdlc:close` recorded on each
    > `Close` commit, and the host's own figures from its `retro.indicators`. It opens with the
    > scorecard: the Value band, each pillar's headline and guardrail against the last retrospective,
    > and the Trust band. Then the insights: each synthesis question answered from its pillar's
    > figures, as approved at the retrospective's question. Then the experience: how working with the
    > process felt, the person's rating from 1 to 4 and their line, given at that question. Each
    > pillar's figures follow in a section of its own, then the hosts: the counts from other repos
    > using this process, read only where the process itself is built. `sdlc.py retro-commit` writes
    > it and commits it with the retrospective; `sdlc.py retro` gives the same figures, and the next
    > retrospective reads back the scorecard's table, the experience's and the indicators'.

    ## Window

    {{window}}

### Call 48

Command:
    sed -n 1,58p scripts/retro.py | grep -n "^import\|^from"
Exit: 0
Stages: 0 0
Output:
    33:from __future__ import annotations
    35:import ast
    36:import functools
    37:import importlib.util
    38:import json
    39:import math
    40:import os
    41:import re
    42:import statistics
    43:import subprocess
    44:import tempfile
    45:import tomllib
    46:from collections import Counter
    47:from datetime import UTC, date, datetime, timedelta
    48:from pathlib import Path

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()

    anchor = '''# ---------------------------------------------------------------- the scorecard's sections (184)
    '''
    assert s.count(anchor) == 1
    block = '''# ---------------------------------------------------------------- the Tests section (674)

    # The test times `sdlc.py retro`'s JSON run keeps for the report to render (674 R6): aggregates
    # alone, in the git common dir, state like the CI cache, never in a tree. Its `day` is what keeps
    # an old one out of a later report, so it is never removed.
    TESTS_READING = "sdlc-retro-tests.json"
    TESTS_VERSION = 1
    # The Tests table's header line, which the next retrospective reads back (`_last_rows()`).
    TESTS_HEAD = ("Test figure", "Value", "Last retrospective", "Change")
    TESTS_UNSET = (
        "No test times: name a command in retro.test_times (.sdlc/config.toml) to see them here."
    )
    TESTS_NONE = (
        "No test times: no reading of retro.test_times was kept on {day}, which `sdlc.py retro` keeps "
        "when it runs that day."
    )
    TESTS_FAILED = "No test times: retro.test_times gave no test case ({kinds})."


    def _failure_kind(row: dict) -> str | None:
        """A `_times()` command row's kind of failure, None for one that gave cases: from its exit,
        its error's start and its `truncated` flag, never the error's text, which holds stderr."""
        if not row["error"]:
            return None
        if row["exit"] is None:
            return "timed out" if row["error"].startswith("timed out") else "could not start"
        if row["exit"] != 0:
            return f"exited {row['exit']}"
        return "truncated" if row["truncated"] else "not JUnit XML"


    def _tests_reading_path(home: Path) -> Path | None:
        where = sdlc._ledger_dir(home)
        return where / TESTS_READING if where else None


    def _keep_tests(home: Path, times: dict, day: date) -> None:
        """Keep `_times()`'s reading as `TESTS_READING` for `day` (674 R6): its state, counts, files
        and each failing command's kind, never a command's output, stderr or a test's id. Nothing for
        `unset`; a write that fails leaves the old one and raises nothing."""
        path = _tests_reading_path(home)
        if path is None or times["state"] == "unset":
            return
        reading = {
            "version": TESTS_VERSION, "day": day.isoformat(), "state": times["state"],
            "tests": times.get("tests"), "seconds": times.get("seconds"),
            "files": times.get("files") or [],
            "failed": [k for row in times["commands"] if (k := _failure_kind(row))],
        }  # fmt: skip
        tmp = path.with_name(f"{TESTS_READING}.{os.getpid()}.tmp")
        try:
            tmp.write_text(json.dumps(reading, indent=2) + "\\n", encoding="utf-8", newline="\\n")
            os.replace(tmp, path)
        except OSError:
            tmp.unlink(missing_ok=True)


    def _number(value: object) -> bool:
        return isinstance(value, int | float) and type(value) is not bool and math.isfinite(value)


    def _readable(data: object) -> bool:
        """A kept reading this version wrote whole: an unreadable one renders as none, never raises."""
        if not isinstance(data, dict) or data.get("version") != TESTS_VERSION:
            return False
        failed = data.get("failed")
        if not isinstance(failed, list) or not all(isinstance(k, str) for k in failed):
            return False
        if data.get("state") == "failed":
            return True
        files = data.get("files")
        return (
            data.get("state") == "ok" and _number(data.get("tests")) and _number(data.get("seconds"))
            and isinstance(files, list)
            and all(isinstance(f, dict) and isinstance(f.get("file"), str) and _number(f.get("seconds"))
                    and _number(f.get("share")) for f in files)
        )  # fmt: skip


    def _kept_tests(home: Path, cfg: dict, day: date) -> dict:
        """What `{{tests}}` renders for a report on `day` (674 R8): `{"state": "unset"}` without
        `retro.test_times`; the kept reading when it is `day`'s and reads whole; else `{"state":
        "none", "day"}`. It reads one file and runs nothing (R9)."""
        if not cfg["retro"]["test_times"]:
            return {"state": "unset"}
        path = _tests_reading_path(home)
        try:
            data = json.loads(path.read_text(encoding="utf-8")) if path else None
        except (OSError, ValueError):
            data = None
        if _readable(data) and data.get("day") == day.isoformat():
            return data
        return {"state": "none", "day": day.isoformat()}


    def _tests_text(kept: dict | None, last: dict | None) -> str:
        """`## Tests` (674 R7, R8): an `ok` reading as a table under `TESTS_HEAD`, its cases, seconds
        and each file's seconds and share, each against `last` (`_last_rows()`'s `tests`), with the
        change `indicators.signed()` gives and `—` where there is no last value; else one sentence,
        a failure's naming each command's kind of failure alone. None reads as unset."""
        kept = kept or {"state": "unset"}
        if kept["state"] == "unset":
            return TESTS_UNSET
        if kept["state"] == "none":
            return TESTS_NONE.format(day=kept["day"])
        if kept["state"] == "failed":
            return TESTS_FAILED.format(kinds=", ".join(kept["failed"]) or "no kind kept")
        last = last or {}
        figures = [("Cases", kept["tests"]), ("Seconds", kept["seconds"])]
        for row in kept["files"]:
            name = " ".join(row["file"].split())
            figures += [(f"Seconds: {name}", row["seconds"]), (f"Share: {name}", row["share"])]
        rows = []
        for name, value in figures:
            before = last.get((name,))
            change = None if before is None else round(value - before, 3)
            rows.append(
                [indicators.cell(name), indicators.number(value), _num(before), indicators.signed(change)]
            )
        return _table(list(TESTS_HEAD), rows)


    '''
    s = s.replace(anchor, block + anchor)

    old = '''    experience: str | None = None,
    ) -> str:
        """The report: `template` with each `{{key}}` replaced'''
    assert old in s
    s = s.replace(old, '''    experience: str | None = None,
        tests: dict | None = None,
    ) -> str:
        """The report: `template` with each `{{key}}` replaced''')
    old = '''    (`_hosts_text()`), one line outside the plugin's own repo.
    '''
    assert s.count(old) == 1
    s = s.replace(old, '''    (`_hosts_text()`), one line outside the plugin's own repo. `tests` is `_kept_tests()`'s,
        rendered into `{{tests}}` against `figures["tests_last"]` (`_tests_text()`, 674 R7).
    ''')
    old = '''        "hosts": _hosts_text(figures.get("hosts")),
        }  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, '''        "hosts": _hosts_text(figures.get("hosts")),
            "tests": _tests_text(tests, figures.get("tests_last")),
        }  # fmt: skip''')
    old = '''        "experience_last": last["experience"],
            "hosts": hosts_figures(home, since),'''
    assert s.count(old) == 1
    s = s.replace(old, '''        "experience_last": last["experience"], "tests_last": last["tests"],
            "hosts": hosts_figures(home, since),''')
    old = '''    surface row only in the plugin's own repo; and the last retrospective's rating
        (`experience_last`, 190 R9), from the same read of its report.'''
    assert old in s
    s = s.replace(old, '''    surface row only in the plugin's own repo; and the last retrospective's rating
        (`experience_last`, 190 R9) and test figures (`tests_last`, 674 R7), from the same read of its
        report.''')
    old = '''    return render_report(template, f, indicators=host, insights=insights, experience=experience)'''
    assert old in s
    s = s.replace(old, '''    return render_report(
            template, f, indicators=host, insights=insights, experience=experience,
            tests=_kept_tests(home, cfg, today),
        )  # fmt: skip''')
    old = '''    runs them, the only host command it runs. `insights` are the answers `{{insights}}` renders
        (`insight_answers()`'s), and `experience` the rating answer `{{experience}}` renders."""'''
    assert old in s
    s = s.replace(old, '''    runs them, the only host command it runs. `insights` are the answers `{{insights}}` renders
        (`insight_answers()`'s), and `experience` the rating answer `{{experience}}` renders. The test
        times are the reading `retro` kept for `today` (`_kept_tests()`), never `retro.test_times`
        run again (674 R9)."""''')
    old = '''    return {
            "indicators": read(text),
            "scorecard": {k: (v, ns.get(k)) for k, v in values.items()},'''
    assert old in s
    s = s.replace(old, '''    return {
            "indicators": read(text),
            "tests": read(text, TESTS_HEAD, (0,), 1),
            "scorecard": {k: (v, ns.get(k)) for k, v in values.items()},''')
    old = '''    pillar row's `(value, n)` by `(pillar, figure)`. Each empty with no retrospective, none'''
    assert old in s
    s = s.replace(old, '''    pillar row's `(value, n)` by `(pillar, figure)`; `tests`, each Tests row's value by its figure
        (674 R7). Each empty with no retrospective, none''')
    old = '''    out = _lean_out(retro(home, cfg), metrics)
        print(json.dumps(out, indent=2, ensure_ascii=False, default=str))'''
    assert old in s
    s = s.replace(old, '''    counted = retro(home, cfg)
        _keep_tests(home, counted["tests"]["times"], date.today())
        out = _lean_out(counted, metrics)
        print(json.dumps(out, indent=2, ensure_ascii=False, default=str))''')
    old = '''    Markdown, or with `insights` each synthesis question and its figures (`retro_insights()`).
        Writes nothing. It reads'''
    assert old in s
    s = s.replace(old, '''    Markdown, or with `insights` each synthesis question and its figures (`retro_insights()`).
        Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6). It reads''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "kept_reading or reads_back_into_the_next or without_figures_is_one or reruns_test_times or override_without_it_renders or sections_come_in_order or test_times_writes_nothing or runs_test_times" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Stages: 0 0 0
Output:
    7 passed, 453 deselected in 3.13s

### Call 50

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_retro_keeps_a_reading_of_the_test_times_and_no_output 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
            assert set(kept) == {"version", "day", "state", "tests", "seconds", "files", "failed"}
            assert (kept["tests"], kept["seconds"], kept["failed"]) == (2, 3.0, ["exited 3"])
    >       assert kept["state"] == "failed" and kept["failed"] == [
    E       AssertionError: {'version': 1, 'day': '2026-12-29', 'state': 'failed', 'tests': None, ...}
    E       assert ('failed' == 'failed'
    E
    E           failed and ['exited 3', ... 'exited 126'] == ['exited 3', ... 'exited 127']
    E
    E         At index 2 diff: 'exited 126' != 'exited 127'
    E         Use -v to get more diff)
    1 failed in 1.59s

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    old = '''def test_retro_keeps_a_reading_of_the_test_times_and_no_output(tmp_path: Path, capsys) -> None:'''
    new = '''def test_retro_keeps_a_reading_of_the_test_times_and_no_output(
        tmp_path: Path, capsys, monkeypatch
    ) -> None:'''
    s = s.replace(old, new)
    old = '''    _config(root, f'[retro]\\ntest_times = ["{leak}", "echo not xml", "exec /nowhere/at-all"]\\n')
        assert sdlc.retro.cmd_retro(root) == 0
        capsys.readouterr()
        kept = _kept(root)
        assert kept["state"] == "failed" and kept["failed"] == [
            "exited 3", "not JUnit XML", "exited 127",
        ], kept  # fmt: skip'''
    assert old in s
    new = '''    monkeypatch.setattr(sdlc.retro, "TIMES_TIMEOUT", 0.5)
        monkeypatch.setattr(sdlc.retro, "TIMES_LIMIT", 50)
        junit = (tmp_path / "junit.xml").as_posix()
        _config(root, f'[retro]\\ntest_times = ["{leak}", "echo not xml", "sleep 5", "cat {junit}"]\\n')
        assert sdlc.retro.cmd_retro(root) == 0
        capsys.readouterr()
        kept = _kept(root)
        assert kept["state"] == "failed" and kept["failed"] == [
            "exited 3", "not JUnit XML", "timed out", "truncated",
        ], kept  # fmt: skip'''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py::test_retro_keeps_a_reading_of_the_test_times_and_no_output 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 3.14s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_retro_keeps_a_reading_of_the_test_times_and_no_output 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
            assert set(kept) == {"version", "day", "state", "tests", "seconds", "files", "failed"}
    >       assert (kept["tests"], kept["seconds"], kept["failed"]) == (2, 3.0, ["exited 3"])
    E       AssertionError: assert (2, 3.0, ['ex... leaked-err']) == (2, 3.0, ['exited 3'])
    E

### Call 53

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_the_tests_table_reads_back_into_the_next_report tests/test_retro.py::test_tests_without_figures_is_one_sentence 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('| Cases | 130 | 120 | +10 |', '
    E             | Test figure | Value | Last retrospective | Change |
    E             |---|---|---|---|
    E             | Cases |... | 0.75 | 0.656 | −0.094 |
    E             | Seconds: tests/test_new.py | 7 | — | — |
    E             | Share: tests/test_new.py | 0.25 | — | — |

### Call 54

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_tests_without_figures_is_one_sentence 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
            failed one: one sentence, no table and no old figure; a failure's sentence names each kind of
    E           AssertionError: ## Tests
    E
    E             | Test figure | Value | Last retrospective | Change |

### Call 55

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_retro_commit_renders_the_kept_reading_and_never_reruns_test_times 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: retro-commit ran retro.test_times
    E       assert not True
    E        +  where True = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-4486/test_retro_commit_renders_the_0/ran-times').exists

### Call 56

Command:
    grep -n '"placeholders": ("{{scorecard}}"' scripts/sdlc.py
Exit: 0
Output:
    15986:        "placeholders": ("{{scorecard}}", "{{spend}}", "{{indicators}}"),

### Call 57

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_tests_is_not_a_template_read_and_an_override_without_it_renders 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert '{{tests}}' not in ('{{scorecard}}', '{{spend}}', '{{indicators}}', '{{tests}}')
    E        +  where ('{{scorecard}}', '{{spend}}', '{{indicators}}', '{{tests}}') = <built-in method get of dict object at 0x10744a940>('placeholders', ())
    E        +    where <built-in method get of dict object at 0x10744a940> = {'headings': ('Scorecard', 'Spend', 'Indicators'), 'placeholders': ('{{scorecard}}', '{{spend}}', '{{indicators}}', '{{tests}}')}.get

### Call 58

Command:
    git diff --stat scripts/sdlc.py; uv run --group dev pytest -q -n 1 tests/test_retro.py -k "Tests or tests or test_times or report or retro_commit or experience or hotspot or architecture or sections" -p no:randomly 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    tests/test_retro.py:7328: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_render_report_takes_the_figures_whole - Asse...
    1 failed, 459 passed in 207.76s (0:03:27)

### Call 59

Command:
    grep -n "def test_render_report_takes_the_figures_whole" -A30 tests/test_retro.py
Exit: 0
Output:
    7333-
    7334-
    7335-def test_every_null_scorecard_row_names_its_reason(tmp_path: Path) -> None:
    7336-    """189 R11 (2026-11-19-64): a window that closed changes, none measured and none built by the
    7337-    factory: every null row says why, never `none in the window`."""
    7338-    root = _repo(tmp_path)
    7339-    _close(root, "001-reopen-drafts", tier=1, trailers=("Sdlc-Mode: manual",))
    7340-    _close(root, "002-draft-titles", tier=2, trailers=("Sdlc-Mode: manual",))
    7341-    rows = _retro(root)["scorecard"]["rows"]
    7342-    null = {r["figure"]: r["note"] for r in rows if r["value"] is None}
    7343-    assert {"Median response, tier 1", "Questions answered per factory change",
    7344-            "Escape rate, factory", "Register entries restored"} <= set(null), null  # fmt: skip
    7345-    assert [f for f, note in null.items() if note == sdlc.retro.NONE_NOTE] == []
    7346-    assert null["Questions answered per factory change"] == "built by hand"
    7347-    assert null["Escape rate, factory"] == "no factory change in the window"
    7348-    assert null["Register entries restored"] == "no register entry added in the window"
    7349-    assert null["Median response, tier 1"].startswith("not measured at close")
    7350-    out = _retro(root)
    7351-    ws = out["simplicity"]["workarounds"]
    7352-    assert ws["outside"]["missing_because"] == {}, "a window with commits counts them"

### Call 60

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -20
Exit: 0
Stages: 0 0
Output:
    {
      "base": "manifest",
      "version": {
        "manifest": "2.3.0",
        "plugin": "2.3.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/674-retro-figures-name-code-and-keep-test-time/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/674-retro-figures-name-code-and-keep-test-time/guide/review.md"
        },

### Call 61

Command:
    grep -n "retro" .sdlc/setup.json | head; uv run --quiet --script scripts/sdlc.py record 2>&1 | tail -5; git diff --stat .sdlc/setup.json
Exit: 0
Output:
    58:    "retro.after_releases",
    59:    "retro.doc_paths",
    60:    "retro.evidence",
    61:    "retro.indicators",
    62:    "retro.test_paths",
    63:    "retro.test_times",
    101:    "retro.md": "sha256:8e93d7de4549d43a",
      wrote  .sdlc/setup.json  (plugin 2.3.0, 3 doc(s))
     .sdlc/setup.json | 2 +-
     1 file changed, 1 insertion(+), 1 deletion(-)

### Call 62

Command:
    grep -rn "five writes\|five state\|writes made with no WAIT" --include=*.md --include=*.py . | grep -v "^./.sdlc/work\|^./.sdlc/retros\|\.claude/worktrees" | cut -c1-200
Exit: 0
Output:
    AGENTS.md:279:(`REGISTER_CACHE`, 558) are the five writes made with no WAIT outside the ten above, since each
    tests/test_board.py:4400:    """151 R6: five state headings right after the first line, in the board's order, each with
    tests/test_modules.py:3062:    """245 R19: AGENTS.md names the ship marker among the writes made with no WAIT (251 R17: with
    tests/test_modules.py:3069:    assert "SHIP_MARKER" in updates and "five writes made with no WAIT" in updates
    .sdlc/work/674-retro-figures-name-code-and-keep-test-time/runs/spec-questions.md:4:- **The new "write made with no WAIT" (Contracts touched).** The spec has `retro` keep its test reading in the git co
    .sdlc/work/674-retro-figures-name-code-and-keep-test-time/spec.md:33:12. R12. AGENTS.md names `TESTS_READING` among the writes made with no WAIT, now "six writes made with no WAIT". Its *Retrospective
    .sdlc/work/674-retro-figures-name-code-and-keep-test-time/spec.md:75:- **Five writes made with no WAIT becomes six. This is a policy edit, and it's the person's call.** AGENTS.md, *Updates*, lists the
    .sdlc/work/674-retro-figures-name-code-and-keep-test-time/intent.md:97:  "five writes made with no WAIT" sentence and its test, if the plugin keeps new state; a new
    .sdlc/work/674-retro-figures-name-code-and-keep-test-time/runs/spec-draft.md:33:12. R12. AGENTS.md names `TESTS_READING` among the writes made with no WAIT, now "six writes made with no WAIT". Its *Re
    .sdlc/work/674-retro-figures-name-code-and-keep-test-time/runs/spec-draft.md:75:- **Five writes made with no WAIT becomes six. This is a policy edit, and it's the person's call.** AGENTS.md, *Updates*

### Call 63

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_agents_md_names_every_state_write 2>&1 | grep -E "^E  |passed|failed" | head -3; sed -n 272,284p AGENTS.md
Exit: 0
Output:
    E       assert ('SHIP_MARKER' in "**Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json` (`test_sdlc_loads_not...o it is not in `READ_ONLY`. `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`).
    1 failed in 1.75s
    **Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
    (`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, at a session's
    `startup`, which only advises, never updates, and reaches the network at most once a day
    (`scripts/updates.py`'s docstring). Its cache (`UPDATE_CACHE`), the base branch's CI reading
    (`CI_CACHE`, `scripts/ci_reading.py`), each proposed change's pull request as GitHub has it
    (`PR_CACHE`, `scripts/pr_reading.py`), ship's marker of the step a ship by hand is at, holding its
    review rounds (`SHIP_MARKER`, `shipping_of()`), and the issues register's reading
    (`REGISTER_CACHE`, 558) are the five writes made with no WAIT outside the ten above, since each
    is state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
    keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. The
    factory makes one more, `land-check --asking`'s record of what the landing question shows
    (`LAND_SHOWN`, `landing.write_shown()`). `update` writes and reaches the network, so it is not in
    `READ_ONLY`. `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`). REFERENCE.md, *After an

### Call 64

Command:
    grep -n "^\*\*Retrospectives" -A6 AGENTS.md
Exit: 0
Output:
    199:**Retrospectives: `retro()`.** Read-only but for its report, and bounded by the newest
    200-`Retrospective YYYY-MM-DD` commit, which only `cmd_retro_commit` writes (or proposes, where `land`
    201-is `"pr"`), holding the direction doc, the register, the product doc and the report, nothing else.
    202-The report is from history but for the day's insights, each from an `sdlc:insight` agent, and the
    203-person's rating, drafts never committed. It runs the host's `retro.evidence`, `retro.indicators`
    204-and `retro.test_times` (`_evidence()`, the only place they run), so `retro` is not in `READ_ONLY`.
    205-Rework across changes is only what a change declares (`_rework()`). The register's history is

### Call 65

Command:
    sed -n 277,284p AGENTS.md
Exit: 0
Output:
    (`PR_CACHE`, `scripts/pr_reading.py`), ship's marker of the step a ship by hand is at, holding its
    review rounds (`SHIP_MARKER`, `shipping_of()`), the issues register's reading
    (`REGISTER_CACHE`, 558) and the retrospective's test times reading (`TESTS_READING`, 674) are the
    six writes made with no WAIT outside the ten above, since each
    is state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
    keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. The
    factory makes one more, `land-check --asking`'s record of what the landing question shows
    (`LAND_SHOWN`, `landing.write_shown()`). `update` writes and reaches the network, so it is not in

### Call 66

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_agents_md_names_every_state_write 2>&1 | tail -1; sed -n 278,286p AGENTS.md
Exit: 0
Output:
    1 passed in 0.04s
    (`CI_CACHE`, `scripts/ci_reading.py`), each proposed change's pull request as GitHub has it
    (`PR_CACHE`, `scripts/pr_reading.py`), ship's marker of the step a ship by hand is at, holding its
    review rounds (`SHIP_MARKER`, `shipping_of()`), the issues register's reading (`REGISTER_CACHE`,
    558) and the retrospective's test times reading (`TESTS_READING`, 674) are the six writes made
    with no WAIT outside the ten above, since each is state like the main lock, not an artifact, and
    dirties no checkout; on a deep diff a round also
    keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. The
    factory makes one more, `land-check --asking`'s record of what the landing question shows
    (`LAND_SHOWN`, `landing.write_shown()`). `update` writes and reaches the network, so it is not in

### Call 67

Command:
    sed -n 278,290p AGENTS.md; grep -rn "TESTS_READING\|Read-only but for its report\|five writes" docs/*.md README.md plugins/factory/README.md scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    (`CI_CACHE`, `scripts/ci_reading.py`), each proposed change's pull request as GitHub has it
    (`PR_CACHE`, `scripts/pr_reading.py`), ship's marker of the step a ship by hand is at, holding its
    review rounds (`SHIP_MARKER`, `shipping_of()`), the issues register's reading (`REGISTER_CACHE`,
    558) and the retrospective's test times reading (`TESTS_READING`, 674) are the six writes made
    with no WAIT outside the ten above, since each is state like the main lock, not an artifact, and
    dirties no checkout; on a deep diff a round also keeps each path's content as an unreferenced
    blob (`hash-object -w`), which `git gc` prunes. The factory makes one more, `land-check --asking`'s record of what the landing question shows
    (`LAND_SHOWN`, `landing.write_shown()`). `update` writes and reaches the network, so it is not in
    `READ_ONLY`. `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`). REFERENCE.md, *After an
    update*.

    **Output checks: `artifact_gaps()`.** A plain request is the person's consent to the step it
    names, so no hook stands between a model and a skill's step; the script checks what a step
    scripts/retro.py:3528:TESTS_READING = "sdlc-retro-tests.json"
    scripts/retro.py:3556:    return where / TESTS_READING if where else None
    scripts/retro.py:3560:    """Keep `_times()`'s reading as `TESTS_READING` for `day` (674 R6): its state, counts, files
    scripts/retro.py:3572:    tmp = path.with_name(f"{TESTS_READING}.{os.getpid()}.tmp")

### Call 68

Command:
    sed -n 270,288p AGENTS.md | awk '{ if (length($0) > 100) print "LONG: " $0 }'; uv run --group dev pytest -q tests/test_modules.py::test_agents_md_names_every_state_write 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 0.16s

### Call 69

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_agents_md_names_every_state_write 2>&1 | grep -E "^E  |passed|failed" | head -2
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('SHIP_MARKER' in "**Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json` (`test_sdlc_loads_not...o it is not in `READ_ONLY`. `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`).
    1 failed in 0.06s

### Call 70

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_agents_md_names_every_state_write 2>&1 | tail -1; grep -n "## Retrospectives" docs/REFERENCE.md; grep -n "hotspots\|test_times\|tests.times\|slowest\|{{experience}}" docs/REFERENCE.md | head -30
Exit: 0
Stages: 0 0
Output:
    1 passed in 0.02s
    2582:## Retrospectives
    91:test_times = ["cat build/junit.xml"]        # optional: each prints a JUnit XML report on stdout, read for the pruning pass
    142:`retro.evidence`, `retro.indicators`, `retro.test_times`, a project field's `command` lookup,
    1160:this version has no figure for. `retro.evidence`, `retro.indicators` and `retro.test_times` run only
    2827:`hotspots` (the ten files the most changes touched, with the lines changed and the file's size)
    2853:Its `tests` is what the pruning pass reads. `times` comes from `retro.test_times`: commands each
    2864:counts, the total `seconds`, the `median`, the ten `slowest` with each one's share of the total,
    3023:`checks` steps in `runs/land-times.jsonl`; and `slowest`, the ten checks with the highest median,
    3227:counted with `retro.evidence`, `retro.indicators` and `retro.test_times` emptied, and no bundle
    3270:`{{simplicity}}`), `{{insights}}` and `{{experience}}` are optional: an override without one just
    3276:`retro.evidence` or `retro.test_times`: `## Indicators` names each command in a code span, then its

### Call 71

Command:
    sed -n 2820,2880p docs/REFERENCE.md; sed -n 3255,3300p docs/REFERENCE.md
Exit: 0
Output:
    set. `sdlc.py retro --report` prints it without writing anything. It never edits code, skills, the
    process doc, the review doc or `.sdlc/config.toml`: a lesson an escape holds for the review (a
    failure class for the review doc, a path for `[review]`) is a seed with the exact text, made by a
    change that ship reviews.

    Goals and milestones in the direction doc keep ids across retrospectives (`- G1. …`, `### M1. …`
    with a `Groups:` line naming its changes and seeds), and each one ends struck through as `Done`,
    `Dropped: <reason>` or `Revised → M5: <reason>`, never silently gone. So does each intent title a
    retrospective proposes, `- I1. …` under `## Proposed intents`. `/sdlc:intent I1` opens it, writing
    `proposed: [I1]` on the change's intent, but the line stays open until a retrospective strikes it:
    `Done: <change>` once follow-through scores it done, else `Dropped:` or `Revised →`. Until then
    `status --json` lists it under `direction.intents`, and `retro-commit` refuses a doc that drops it.
    `retro` reports what each
    milestone's seeds and changes became (`direction.milestones`: a change `closed`, `open` or
    `unknown`; a seed `shipped` (a closed change names it on `idea:`, or, by id alone, fixed it,
    on its intent's `fixes:` or its `Close` commit's `Sdlc-Fixes:`), `open`, `dropped` when it left
    the register in an `inbox-commit` `Retire`, matched by id or by its title as the register held it, or `vanished` with none of
    these), and `retro-commit` refuses a doc that drops an open id. `status` says a milestone has
    nothing left in its groups when every row is `closed`, `shipped`, `dropped` or `vanished`.
    A goal ends with the outcomes in the product doc it answers to (`- G1. … (O1, O3)`), and a

### Call 72

Command:
    sed -n 170,200p skills/retro/SKILL.md; sed -n 280,300p skills/retro/SKILL.md; grep -n "test_times\|slowest\|tests\.times\|\`tests\`" skills/retro/SKILL.md | head
Exit: 0
Stages: 0 0
Output:
       is expected, not coupling. A finding with no number behind it says it rests on reading alone.
       A lock or generated file in `largest` is named and passed over. A code file at the top of
       `hotspots` is one most changes had to touch: say whether that is a boundary missing.
    3. **Process.** The process doc's signals, computed: change age, `rework` (each link with what it
       fixed), the tier mix (tier drift: is everything becoming Tier 2?),
       impacts per release. Ask about each of `rework_questions` that holds more than a line or two:
       whether the later change fixed the earlier one, and if so, that its `reworks:` line was missed.
       Say what each one says. Also
       each `unmeasured` signal, and whether it's worth a seed to measure it. From `metrics`:
       - where a change's time goes (agent against the human's response, away and blocked);
       - how far stops are above `required` and `target`;
       - which prompts recur across changes (`prompts`), against the modes they ran in: a prompt a
         skill's rules should have covered is a seed naming the skill and the rule; in `auto` the
         classifier decides and asks no one, so few prompts there says nothing about the rules;
    174:  `deleted` and `by_kind` (`code`, `tests`, `docs`, told apart as `kinds` says: the conventions,
    191:- `tests`: what the pruning pass reads. `times` comes from the host's `retro.test_times`
    194:  (`tests`, `skipped`, `untimed`), the total `seconds`, the `median`, the ten `slowest` (each with
    347:   file for it: `tests` is the evidence. With `times.state` `failed`, say which command failed
    605:so no product pass: run /sdlc:setup product to add one.` When `tests.times.state` isn't `ok`, end
    606:with: `No test times, so the pruning pass rests on history alone: set retro.test_times to run it

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/retro/SKILL.md")
    s = p.read_text()
    old = """  over the window. `hotspots` (the files the most changes touched; `lines` null with `gone` false
      is a binary or empty file, with `gone` true a deleted one) and `co_change` (pairs three or
      more changes touched together) read the last 30 closed changes, past `since` (`lookback`)."""
    assert old in s
    s = s.replace(old, """  over the window. `hotspots` (the files the most changes touched, ranked apart under `code`,
      `tests` and `docs`; `lines` null with `gone` false is a binary or empty file, with `gone` true
      a deleted one) and `co_change` (pairs three or more changes touched together, under the kind
      both files share or `mixed`) read the last 30 closed changes, past `since` (`lookback`).""")
    old = """  its `share` of the total) and `slow`, those at least ten times the median and a second."""
    assert old in s
    s = s.replace(old, """  its `share` of the total), `slow`, those at least ten times the median and a second, and
      `files`, the ten files by seconds, each with its `cases`, `seconds` and `share`.""")
    old = """   that a coupled pair backs is weighed for a split; a pair of a code file and its own test or doc
       is expected, not coupling."""
    assert old in s
    s = s.replace(old, """   that a coupled pair backs is weighed for a split; a `mixed` pair, a code file and its own test
       or doc, is expected, not coupling.""")
    old = """A code file at the top of
       `hotspots` is one most changes had to touch"""
    assert old in s
    s = s.replace(old, """A file at the top of
       `hotspots.code` is one most changes had to touch""")
    p.write_text(s)
    EOF
    git diff skills/retro/SKILL.md | head -50
Exit: 0
Stages: 0 0
Output:
    +  its `share` of the total), `slow`, those at least ten times the median and a second, and
    +  `files`, the ten files by seconds, each with its `cases`, `seconds` and `share`.
       `drifted` names each test whose code moved without it over the same 30 changes as
       `architecture`: the change that last touched it (`last_change`), the `code` files beside it
       there that it loads and that changed since, and in how many `later` changes; a golden or
    @@ -283,10 +285,10 @@ Each finding is one line: what it is, the evidence from Step 0 or 1, and its dis
        interface), the same logic in two places. Name the files and say what shape would fix it.
        Each finding cites the `architecture` number behind it: a hotspot, a `co_change` pair, a
        file's `growth`, a kind's `totals` against `then`, a `host` row. A hotspot or growing code file
    -   that a coupled pair backs is weighed for a split; a pair of a code file and its own test or doc
    -   is expected, not coupling. A finding with no number behind it says it rests on reading alone.
    -   A lock or generated file in `largest` is named and passed over. A code file at the top of
    -   `hotspots` is one most changes had to touch: say whether that is a boundary missing.
    +   that a coupled pair backs is weighed for a split; a `mixed` pair, a code file and its own test
    +   or doc, is expected, not coupling. A finding with no number behind it says it rests on reading alone.
    +   A lock or generated file in `largest` is named and passed over. A file at the top of
    +   `hotspots.code` is one most changes had to touch: say whether that is a boundary missing.
     3. **Process.** The process doc's signals, computed: change age, `rework` (each link with what it
        fixed), the tier mix (tier drift: is everything becoming Tier 2?),
        impacts per release. Ask about each of `rework_questions` that holds more than a line or two:

### Call 74

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    old = """`hotspots` (the ten files the most changes touched, with the lines changed and the file's size)
    and `co_change` (pairs of files three or more changes touched together, leaving out a change of
    more than 50 files) read the last 30 closed changes, past the retrospective (`lookback`), since
    one window is too few to show structure."""
    assert old in s
    s = s.replace(old, """`hotspots` (the files the most changes touched, with the lines changed and the file's size) and
    `co_change` (pairs of files three or more changes touched together, leaving out a change of more
    than 50 files) read the last 30 closed changes, past the retrospective (`lookback`), since one
    window is too few to show structure. Each is ranked apart per kind, ten to a list, so docs and
    tests never crowd code out: `hotspots` under `code`, `tests` and `docs`, and `co_change` under the
    kind both files of a pair share, or `mixed` for a pair across kinds, such as a code file and its
    test.""")
    old = """and `slow`: those at least ten times the median and at least a second. No command's output is
    kept."""
    assert old in s
    s = s.replace(old, """`slow`: those at least ten times the median and at least a second, and `files`: the ten files by
    seconds, each case summed under its `file` attribute, else its `classname` as the report gives it,
    never turned into a path, with the file's `cases` (skipped ones counted), `seconds` and `share` of
    the total. No command's output is kept.""")
    s = s.replace("""counts, the total `seconds`, the `median`, the ten `slowest` with each one's share of the total,
    `slow`: those""", """counts, the total `seconds`, the `median`, the ten `slowest` with each one's share of the total,
    `slow`: those""")
    p.write_text(s)
    EOF
    grep -n "the ten \`slowest\` with each one's share of the total," -A3 docs/REFERENCE.md
Exit: 0
Output:
    2867:counts, the total `seconds`, the `median`, the ten `slowest` with each one's share of the total,
    2868-`slow`: those at least ten times the median and at least a second, and `files`: the ten files by
    2869-seconds, each case summed under its `file` attribute, else its `classname` as the report gives it,
    2870-never turned into a path, with the file's `cases` (skipped ones counted), `seconds` and `share` of

### Call 75

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    anchor = """in `unmeasured`: it needs per-test coverage or mutation results no host records here.

    """
    assert s.count(anchor) == 1
    new = anchor + """`sdlc.py retro`'s JSON run also keeps that reading in the git common dir
    (`sdlc-retro-tests.json`, state like the CI cache, never in a tree): its day, `state`, `tests`,
    `seconds`, `files` and, for each command that failed, only its kind of failure (`exited N`,
    `timed out`, `could not start`, `truncated` or `not JUnit XML`), never its output, its stderr or
    a test's id. With `retro.test_times` unset it keeps nothing. The report's `## Tests` section
    renders that reading when it is the report's own day, as a table headed `| Test figure | Value |
    Last retrospective | Change |`: `Cases`, `Seconds`, then `Seconds: <file>` and `Share: <file>` for
    each of `files`, each against the last retrospective's report, which the next one reads back.
    With `retro.test_times` unset, no reading kept that day, or a failed one, the section is one
    sentence, a failure's naming each command's kind of failure alone, and never an old figure: run
    `sdlc.py retro` on the day of the report.

    A suite that runs near the 600-second limit is better read from a report it already left: name a
    command that prints a kept report (a by-hand run's, the gate's or CI's) rather than one that runs
    the suite. That command should exit non-zero when the report is missing or stale, so the reading
    is `failed` and never old figures. A trend across reports means something only between reports
    from the same kind of run: a full local run, a gate's run under coverage and a CI run on other
    hardware each time the suite differently.

    """
    s = s.replace(anchor, new)
    old = """`{{simplicity}}`), `{{insights}}` and `{{experience}}` are optional: an override without one just
    doesn't show it."""
    assert old in s
    s = s.replace(old, """`{{simplicity}}`), `{{insights}}`, `{{experience}}` and `{{tests}}` are optional: an override
    without one just doesn't show it.""")
    old = """reads them as zero. The report runs one host command, `retro.indicators`, as `retro` does, and never
    `retro.evidence` or `retro.test_times`: `## Indicators` names"""
    assert old in s
    s = s.replace(old, """reads them as zero. The report runs one host command, `retro.indicators`, as `retro` does, and never
    `retro.evidence` or `retro.test_times`, whose figures `## Tests` takes from the reading `retro`
    kept: `## Indicators` names""")
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py::test_reference_names_test_times_and_its_format tests/test_retro.py::test_the_retro_proposes_pruning_as_one_seed_and_edits_no_test tests/test_retro.py::test_reference_names_the_rating_and_its_draft 2>&1 | tail -2
Exit: 0
Stages: 4 0
Output:
    no tests ran in 0.49s

### Call 76

Command:
    grep -rn "def test_the_retro_proposes_pruning_as_one_seed_and_edits_no_test" tests/ | cut -c1-120; uv run --group dev pytest -q tests/test_retro.py::test_reference_names_test_times_and_its_format tests/test_retro.py::test_reference_names_the_rating_and_its_draft 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    tests/test_skills.py:3152:def test_the_retro_proposes_pruning_as_one_seed_and_edits_no_test() -> None:
    ..                                                                       [100%]
    2 passed in 0.22s

### Call 77

Command:
    sed -n 1,140p tests/impact_map.py
Exit: 0
Output:
        """The hook, in this process, when `LOG_ENV` and `ROOT_ENV` are set; whether it was."""
        logs, root = os.environ.get(LOG_ENV), os.environ.get(ROOT_ENV)
        if not logs or not root:
            return False
        import atexit

        _state["logs"], _state["prefixes"] = logs, _prefixes(root)
        sys.addaudithook(_hook)
        atexit.register(flush)
        return True


    def record_env(hooks: str, logs: str, root: str, coverage: bool = False) -> dict[str, str]:
        """The environment a recorded suite runs under: this file in `hooks` as `sitecustomize.py`,
        first on `PYTHONPATH`, logging to `logs` the reads under `root`; coverage's contexts too when
        `coverage`. No map, and no `SDLC_CHANGED`: the build runs every test."""
        import shutil

        shutil.copyfile(os.path.abspath(__file__), os.path.join(hooks, "sitecustomize.py"))
        env = {k: v for k, v in os.environ.items() if k not in (OWNER_ENV, "SDLC_CHANGED")}

### Call 78

Command:
    sed -n 140,482p tests/impact_map.py
Exit: 0
Output:
              f"{sum(1 for r in tests.values() if r['whole'])} flagged whole.")  # fmt: skip
        return 0


    def main(argv: list[str] | None = None) -> int:
        args = sys.argv[1:] if argv is None else argv
        if args != ["build"]:
            print("usage: impact_map.py build", file=sys.stderr)
            return 2
        try:
            return build(os.getcwd())
        except Exception as error:  # noqa: BLE001 - any failure writes nothing
            print(f"The map couldn't be built, so nothing was written: {error}", file=sys.stderr)
            return 1


    if __name__ == "__main__":
        sys.exit(main())
    elif __name__ == "sitecustomize":
        install()

### Call 79

Command:
    grep -n "MAX_AGE\|STAMP\|MAP_FILE\|^VERSION" tests/impact_gate.py | head; ls tests/ | grep -i "impact\|heat\|cost\|in_process\|fake"; grep -n "Popen\|_spawn_git\|__wrapped__\|FAKE_CLAUDE\|fake_gh" tests/conftest.py | head -40
Exit: 0
Stages: 0 0
Output:
    466:    teardown fails a test whose in-process call refused to wait (`fake_gh.check_refusals()`)."""
    489:        # (`test_spawn_git.py`), where `tests/` isn't on `sys.path`.
    490:        import fake_gh
    492:        fake_gh.stand_in(monkeypatch, bin_dir / "gh", _scripts_with("_tracker_module"))
    493:        request.addfinalizer(lambda: fake_gh.check_refusals(request.node.nodeid))
    503:    """`subprocess.Popen` refusing any argv whose first element is `gh`, so a test proves its
    507:    class NoGh(subprocess.Popen):
    514:    monkeypatch.setattr(subprocess, "Popen", NoGh)
    520:FAKE_CLAUDE = """\
    546:with open(os.environ["FAKE_CLAUDE_LOG"], "a", encoding="utf-8") as f:
    548:code = int(os.environ.get("FAKE_CLAUDE_EXIT", "0"))
    549:replies = json.loads(os.environ.get("FAKE_CLAUDE_REPLIES") or "null")
    550:replies = replies or [os.environ.get("FAKE_CLAUDE_REPLY", "")]
    551:figures = json.loads(os.environ.get("FAKE_CLAUDE_FIGURES", "{}"))
    569:    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    573:    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    574:    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    575:    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    576:    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    577:    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)

### Call 80

Command:
    sed -n 1,100p tests/conftest.py; sed -n 440,520p tests/conftest.py; sed -n 555,578p tests/conftest.py
Exit: 0
Output:
        print(json.dumps({"type": "result", "is_error": code != 0, "result": reply, **figures}))
    sys.exit(code)
    """


    @pytest.fixture
    def claude(tmp_path: Path, monkeypatch):
        """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir()
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        log = tmp_path / "claude.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
        monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
        return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 81

Command:
    grep -n "Popen\|__wrapped__\|_Guarded" tests/in_process.py | head -30; grep -rn "__wrapped__" tests/*.py | grep -v "^tests/conftest.py\|^tests/in_process.py" | head
Exit: 0
Stages: 0 0 0
Output:
    96:_REAL_POPEN = subprocess.Popen
    120:class _Guarded(_REAL_POPEN):
    121:    """`subprocess.Popen`, refusing a script process outside the boundary set (R7): `run`,
    122:    `check_output` and `Popen` itself all start through it."""
    258:    _sdlc.__wrapped__ = real
    296:    monkeypatch.setattr(subprocess, "Popen", _Guarded)
    tests/fake_gh.py:128:    _tracker_module.__wrapped__ = load
    tests/fake_gh.py:159:    _gh.__wrapped__ = own
    tests/test_board_browser.py:98:            next(chromium.__wrapped__())
    tests/test_fake_gh.py:126:        stand_in.__wrapped__(tracker, "issue", 1)
    tests/test_land.py:185:            assert factory._sdlc.__wrapped__(["config"], tmp_path, pinned=pinned)[0] == 0
    tests/test_land.py:196:    assert factory._sdlc(["config"], tmp_path) == factory._sdlc.__wrapped__(["config"], tmp_path)
    tests/test_land.py:3310:    real = getattr(factory._sdlc, "__wrapped__", factory._sdlc)
    tests/test_spawn_git.py:188:    wrapped = getattr(subprocess.Popen.__init__, "__wrapped__", None) is not None
    tests/test_spawn_git.py:209:    assert subprocess.Popen.__init__.__wrapped__ is conftest._REAL_INIT
    tests/test_spawn_git.py:221:print(init.__module__, getattr(init, "__wrapped__", init).__module__)

### Call 82

Command:
    sed -n 170,240p tests/test_spawn_git.py
Exit: 0
Output:
    init = subprocess.Popen.__init__
    print(init.__module__, getattr(init, "__wrapped__", init).__module__)
    print(second._REAL_INIT is getattr(init, "__wrapped__", init))
    """


    @pytest.mark.parametrize(("switch", "module"), [("1", "subprocess"), ("0", "first")])
    def test_a_child_importing_conftest_twice_wraps_once_or_not_at_all(switch, module):
        if switch == "0" and not MACOS:
            module = "subprocess"
        env = {**os.environ, "SDLC_TESTS_FORK_GIT": switch}
        out = subprocess.run(
            [sys.executable, "-c", SECOND_IMPORT, str(CONFTEST)],
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=True,
        )
        assert out.stdout.split() == [module, "subprocess", "True"]

### Call 83

Command:
    for f in scripts/*.py scripts/trackers/*.py plugins/factory/scripts/*.py; do python3 - "$f" <<'EOF'
    import ast, sys
    path = sys.argv[1]
    tree = ast.parse(open(path).read())
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef,)):
            calls = 0
            for n in ast.walk(node):
                if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name) and n.func.value.id == "subprocess" and n.func.attr in ("run", "Popen", "check_output", "call", "check_call"):
                    calls += 1
            if calls and len(node.body) < 40:
                print(f"{path}::{node.name} ({calls}, {node.end_lineno - node.lineno} lines)")
    EOF
    done 2>/dev/null | head -80
Exit: 0
Output:
    plugins/factory/scripts/factory.py::_shell_parses (1, 13 lines)
    plugins/factory/scripts/factory.py::_run_unheld (1, 9 lines)
    plugins/factory/scripts/factory.py::cmd_command_run (1, 76 lines)
    plugins/factory/scripts/factory.py::live_sessions (1, 31 lines)
    plugins/factory/scripts/factory.py::_sdlc (1, 32 lines)
    plugins/factory/scripts/factory.py::_conflicted (1, 11 lines)
    plugins/factory/scripts/factory.py::deleted_sides (1, 50 lines)
    plugins/factory/scripts/factory.py::_run_setup (1, 24 lines)
    plugins/factory/scripts/factory.py::_stop (1, 19 lines)
    plugins/factory/scripts/factory.py::_serve (1, 55 lines)
    plugins/factory/scripts/factory.py::shots (1, 70 lines)
    plugins/factory/scripts/landing.py::_git_env (1, 10 lines)
    plugins/factory/scripts/landing.py::_kill_group (1, 27 lines)
    plugins/factory/scripts/landing.py::run_probe (1, 52 lines)
    plugins/factory/scripts/landing.py::_git_run (2, 23 lines)
    plugins/factory/scripts/machine_pool.py::memory_pressure (1, 38 lines)
    plugins/factory/scripts/machine_pool.py::memory_figures (1, 40 lines)
    plugins/factory/scripts/machine_pool.py::process_list (1, 15 lines)
    plugins/factory/scripts/train.py::_run_one (1, 12 lines)
    plugins/factory/scripts/train.py::_run_group (1, 30 lines)

### Call 84

Command:
    grep -n "^def _git\w*\|^def git\w*(\|^def _run\b\|^def _run(\|^def _sh(\|^def _sdlc(\|^def _claude(\|^def _call(" scripts/*.py scripts/trackers/*.py plugins/factory/scripts/*.py | cut -c1-140
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:1323:def _sh(command: str) -> list[str]:
    scripts/sdlc.py:1383:def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
    scripts/sdlc.py:1405:def git_common_dir(root: Path) -> Path | None:
    scripts/sdlc.py:6852:def _git_env(root: Path, env: dict[str, str], *args: str) -> str | None:
    scripts/sdlc.py:8952:def _git_input(root: Path, text: str, *args: str) -> str | None:
    scripts/sdlc.py:10681:def _git_err(root: Path, *args: str) -> str | None:
    scripts/trackers/command.py:21:def _sh(command: str) -> list[str]:
    plugins/factory/scripts/factory.py:663:def git_memo():
    plugins/factory/scripts/factory.py:713:def git_memo_off():
    plugins/factory/scripts/factory.py:730:def _git_class(args: tuple[str, ...] | list[str]) -> str:
    plugins/factory/scripts/factory.py:808:def _git_forget() -> None:
    plugins/factory/scripts/factory.py:819:def _git_call(root: Path, args: tuple[str, ...] | list[str], kind: str) -> tuple[int, str]:
    plugins/factory/scripts/factory.py:849:def _git(root: Path, *args: str) -> str | None:
    plugins/factory/scripts/factory.py:855:def _git_z(root: Path, *args: str) -> list[str] | None:
    plugins/factory/scripts/factory.py:871:def _sh(command: str) -> list[str]:
    plugins/factory/scripts/factory.py:924:def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
    plugins/factory/scripts/factory.py:10283:def _claude(
    plugins/factory/scripts/factory.py:13126:def _sdlc(
    plugins/factory/scripts/landing.py:1466:def _git_env(root: Path, env: dict[str, str], *args: str) -> str | None:
    plugins/factory/scripts/landing.py:3260:def _git_run(

### Call 85

Command:
    sed -n 1,60p .sdlc/function-heat.py; grep -n "EVIDENCE_LIMIT\|def test_\|SCRIPT\|spec_from" tests/test_function_heat.py | head -20; sed -n 85,110p .sdlc/config.toml
Exit: 0
Output:
    # already in retro's own metrics.
    evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    # Function-level hotspots for the architecture pass: each top-level function in the scripts
    # `function-heat.py`'s `FILES` lists, with the commits since the last retrospective that rewrote
    # some of it and its size, read from the base branch. Then comment health for the Quality pillar,
    # Cost its guardrail: each script's comment density and the files outside 0.10-0.40, docstring
    # coverage of long and hot functions, the share of comments that narrate their line, and
    # comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, scheduled as the gate runs it, its
    # JUnit report printed alone on stdout. The report goes to a temp file, so the tree stays clean for
    # `retro-commit`; pytest's own output goes to /dev/null, and `;` lets a red suite still print its
    # times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --dist worksteal --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]

### Call 86

Command:
    sed -n 1,40p tests/test_function_heat.py; sed -n 115,160p tests/test_function_heat.py; grep -n "SCRIPTS\b\|^SCRIPTS\|def test_.*glob\|def test_every" tests/test_windows.py | head -20
Exit: 0
Stages: 0 0
Output:
        _git(repo, "checkout", "-q", "-b", "side")
    26:SCRIPTS = [
    321:@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
    322:def test_every_text_subprocess_names_its_encoding(script: Path) -> None:
    328:@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
    365:@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
    366:def test_every_file_written_is_lf(script: Path) -> None:
    507:def test_every_portable_test_names_its_encoding(test_file: Path) -> None:
    540:def test_every_portable_test_s_helpers_name_their_encoding(test_file: Path) -> None:
    604:def test_every_script_is_a_windows_script() -> None:
    613:    assert not found - set(SCRIPTS), sorted(p.name for p in found - set(SCRIPTS))
    616:def test_every_core_module_is_a_windows_script() -> None:
    618:    dropped from `SCRIPTS` fails here even while the glob above would miss its absence."""
    621:    missing = [name for name in modules if REPO / "scripts" / name not in SCRIPTS]
    622:    assert not missing, f"SCRIPTS lacks {missing}"
    625:def test_every_factory_script_is_checked_for_windows() -> None:
    627:    included, is in `SCRIPTS`, so the encoding and top-level-import checks never skip one."""
    629:    missing = [path.name for path in found if path not in SCRIPTS]
    630:    assert not missing, f"SCRIPTS lacks {missing}"
    635:    for script in SCRIPTS:

### Call 87

Command:
    sed -n 1,140p tests/test_windows.py
Exit: 0
Output:
                    self.refused.set()
                    raise OSError(errno.EACCES, "locked")
                else:
                    self.held[key] = fd


    def test_the_script_loads_and_claims_without_fcntl(tmp_path: Path, monkeypatch) -> None:
        """R1, R2: with `fcntl` gone, the script still loads, and two claims at once through the
        Windows pair take turns by its retry and get distinct numbers. The pair is set by hand, since
        a module loaded with `os.name` faked can't build its `Path` constants here."""
        fake = _FakeMsvcrt()
        monkeypatch.setitem(sys.modules, "fcntl", None)
        monkeypatch.setitem(sys.modules, "msvcrt", fake)
        mod = _load("sdlc_without_fcntl")
        monkeypatch.setattr(mod.closing, "_lock", mod.closing._msvcrt_lock)
        monkeypatch.setattr(mod.closing, "_unlock", mod.closing._msvcrt_unlock)
        real = mod.next_id

        def slow(home: Path) -> str:
            nid = real(home)

### Call 88

Command:
    sed -n 300,380p tests/test_windows.py; sed -n 600,660p tests/test_windows.py
Exit: 0
Output:
                for alias in node.names
            ] + [node.module for node in tree.body if isinstance(node, ast.ImportFrom) and node.module]
            assert not {"fcntl", "msvcrt", "termios", "pwd", "grp", "resource"} & set(top), script.name


    def test_the_shell_is_bin_sh_here_and_git_s_sh_on_windows(monkeypatch) -> None:
        """R7: `/bin/sh -c` as `shell=True` used; on Windows the `sh` on PATH, or a refusal."""
        if os.name != "nt":
            assert sdlc._sh("echo hi") == ["/bin/sh", "-c", "echo hi"]
        monkeypatch.setattr(os, "name", "nt")
        monkeypatch.setattr(shutil, "which", lambda name: r"C:\Git\usr\bin\sh.exe")
        assert sdlc._sh("echo hi") == [r"C:\Git\usr\bin\sh.exe", "-c", "echo hi"]
        monkeypatch.setattr(shutil, "which", lambda name: None)
        with pytest.raises(OSError, match="Git for Windows"):
            sdlc._sh("echo hi")


    def test_evidence_with_no_sh_is_a_row_saying_so(tmp_path: Path, monkeypatch) -> None:
        """R7: the refusal goes out through the call site's own error path, never a traceback."""
        monkeypatch.setattr(os, "name", "nt")

### Call 89

Command:
    grep -rln "impact_map\b\|impact_map.py\|\"impact_map\"" tests/*.py check.sh .github 2>/dev/null; grep -rn "fake_gh.py\|in_process.py" tests/static_gate.py tests/round_gate.py 2>/dev/null | head; ls tests/*.py | grep -v "/test_" 
Exit: 0
Stages: 0 0
Output:
    tests/test_round_gate.py
    check.sh
    tests/round_gate.py:28:    "tests/in_process.py",
    tests/conftest.py
    tests/factory_helpers.py
    tests/failed_gate.py
    tests/fake_gh.py
    tests/impact_gate.py
    tests/impact_map.py
    tests/in_process.py
    tests/intents.py
    tests/issue_history.py
    tests/lifecycles.py
    tests/orphans.py
    tests/register_forms.py
    tests/remote_gate.py
    tests/round_gate.py
    tests/static_gate.py
    tests/train_driver.py
    tests/uv_run.py

### Call 90

Command:
    sed -n 1,60p tests/round_gate.py; grep -n "impact_map" check.sh tests/remote_gate.py tests/conftest.py | head
Exit: 0
Stages: 0 0
Output:
    # What those files import or load that brings none of their tests back, and why. Each is shared
    # with test files that always run, which catch most of a change to it there, and the landing's
    # full gate catches the rest. `test_round_gate.py` fails on a load named in neither list.
    UNTRIGGERED: dict[str, str] = {
        "scripts/sdlc.py": "loaded by nearly every test file",
        "plugins/factory/scripts/factory.py": "loaded by every factory test file",
        "tests/factory_helpers.py": "the factory tests' shared helpers",
        "tests/intents.py": "intent text shared by the factory tests",
        "tests/uv_run.py": "the `uv run --script` helper shared by the suite",
        "scripts/closing.py": "close's own, tested by the close and push tests",
        "scripts/run_records.py": "the one reader of a run's records, loaded by both scripts",
        "scripts/metrics.py": "tested by test_metrics.py",
        "scripts/retro.py": "test_retro.py's trigger; test_land.py only empties a cache of it",
        "plugins/factory/scripts/evidence.py": "tested by test_evidence.py",
        "plugins/factory/scripts/holding.py": "tested by test_holding.py",
        "plugins/factory/scripts/parking.py": "tested by test_factory_park.py",
        "plugins/factory/scripts/machine_pool.py": "tested by test_machine.py and test_gate_queue.py",
    check.sh:13:# `uv run --group dev --with coverage python tests/impact_map.py build`), every test none of
    tests/remote_gate.py:65:common dir, rebuilt by hand: `uv run --group dev --with coverage python tests/impact_map.py
    tests/conftest.py:319:def no_impact_map():

### Call 91

Command:
    sed -n 24,60p tests/test_retro.py | grep -v "^$"; sed -n 96,140p tests/in_process.py; grep -n "^addopts\|filterwarnings\|\[tool.pytest" -A6 pyproject.toml | head -30
Exit: 0
Stages: 0 0
Output:
                    "mark the test real_processes and add it to REAL_PROCESS_TESTS"
                )
            super().__init__(args, *rest, **kwargs)


    def _bound(factory, sdlc, name: str):
        if name == "factory":
            return factory
        return sdlc if name == "sdlc" else getattr(sdlc, name, None)


    @contextmanager
    def _as_a_child(factory, sdlc, argv: list[str], cwd: Path, env: dict[str, str], step: bool):
    34:[tool.pytest.ini_options]
    35-testpaths = ["tests"]
    36-# The Windows CI job runs only these: a test that must pass there too is marked, so the job's
    37-# reach is written down rather than implied.
    38-markers = [
    39-  "portable: must pass on Windows too; the Windows CI job runs only these",
    40-  "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed, fails then under SDLC_BROWSER=required",

### Call 92

Command:
    uv run --group dev pytest -q tests/test_suite_cost.py 2>&1 | tail -4
Exit: 0
Stages: 2 0
Output:
    =========================== short test summary info ============================
    ERROR tests/test_suite_cost.py - FileNotFoundError: [Errno 2] No such file or...
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    1 error in 0.06s

### Call 93

Command:
    grep -n "SDLC_IMPACT_MAP\|SDLC_CHANGED" tests/conftest.py tests/impact_gate.py | head
Exit: 0
Stages: 0 0
Output:
    tests/conftest.py:104:        "SDLC_CHANGED holds one of their triggers, and, with a current impact map, every test "
    tests/conftest.py:105:        "none of whose reads SDLC_CHANGED holds (impact_gate.py)",
    tests/conftest.py:110:        help="a landing's remainder: only the tests --round leaves out for the same SDLC_CHANGED",
    tests/conftest.py:135:    in `SDLC_CHANGED` are deselected, and counted as pytest counts any, and then those the
    tests/conftest.py:138:    whatever `SDLC_CHANGED` holds. Under `--failed` (564 R12), every test but those the red gate
    tests/conftest.py:166:    kept, dropped = round_gate.deselect(items, os.environ.get("SDLC_CHANGED"), config.rootpath)
    tests/conftest.py:253:    if not round_gate.left_out(os.environ.get("SDLC_CHANGED")):
    tests/conftest.py:320:    """No map for any `pytest --round` a test starts (657 R5): `SDLC_IMPACT_MAP` empty, which
    tests/conftest.py:325:        patched.setenv("SDLC_IMPACT_MAP", "")
    tests/impact_gate.py:5:test the map holds none of whose reads is a line of `SDLC_CHANGED`. A test's reads are the repo

### Call 94

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 0 0 0
Output:
    15 passed in 1.12s

### Call 95

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py::test_off_unless_asked_it_leaves_popen_as_it_found_it tests/test_suite_cost.py::test_on_it_goes_around_the_wrapper_underneath 2>&1 | grep -E "^E  |passed|failed|DID NOT" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert <function _install.<locals>.counted at 0x10798eca0> is <function _spawn_git at 0x1073a59e0>
    E        +  where <function _install.<locals>.counted at 0x10798eca0> = <class 'subprocess.Popen'>.__init__
    E        +    where <class 'subprocess.Popen'> = subprocess.Popen
    E       AssertionError: assert <function Popen.__init__ at 0x107162e80> is <function underneath.<locals>.init at 0x10798d300>
    E        +  where <function Popen.__init__ at 0x107162e80> = <function _install.<locals>.counted at 0x10742be20>.__wrapped__
    E        +    where <function _install.<locals>.counted at 0x10742be20> = <class 'subprocess.Popen'>.__init__
    E        +      where <class 'subprocess.Popen'> = subprocess.Popen
    2 failed in 0.10s

### Call 96

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py::test_a_start_is_named_by_the_first_script_frame_that_is_no_helper tests/test_suite_cost.py::test_each_stand_in_is_counted_against_its_tracked_name 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'scripts/demo...locals>.inner' == 'scripts/demo.py::outer'
    E
    E         - scripts/demo.py::outer
    E         + scripts/demo.py::outer.<locals>.inner
    E       AssertionError: assert {} == {'tests/fake_...KE_CLAUDE': 1}
    E

### Call 97

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py::test_a_tally_that_cant_be_written_warns_and_changes_no_exit 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: .                                                                        [100%]Traceback (most recent call last):
    E           File "<frozen runpy>", line 198, in _run_module_as_main
    E           File "<frozen runpy>", line 88, in _run_code

### Call 98

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py::test_build_sums_every_worker_and_keeps_the_report tests/test_suite_cost.py::test_a_red_run_or_a_failure_replaces_nothing_and_leaves_no_temp 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'version': 1...ts/': 1}, ...} == {'version': 1...ts/': 1}, ...}
    E
    E         Omitting 3 identical items, use -vv to show
    E         Differing items:
    E         {'units': {'scripts/a.py::f': 3, 'tests/': 1}} != {'units': {'scripts/a.py::f': 5, 'tests/': 1}}
    E         {'stand_ins': {'tests/fake_gh.py': 2}} != {'stand_ins': {'tests/fake_gh.py': 3}}

### Call 99

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py::test_a_red_run_or_a_failure_replaces_nothing_and_leaves_no_temp 2>&1 | grep -E "^E  |^>|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    >       assert tally.build(repo, base="main", suite=red, at=NOW) == 1
    E       AssertionError: assert 0 == 1
    E        +  where 0 = <function build at 0x10b3ad260>(PosixPath('<tmp>/pytest-of-<user>/pytest-4521/test_a_red_run_or_a_failure_re0/repo'), base='main', suite=<function _suite.<locals>.r
    E        +    where <function build at 0x10b3ad260> = tally.build
    1 failed in 0.15s

### Call 100

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py -k "fresh or stale or widest or agree" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -14
Exit: 0
Stages: 1 0 0
Output:
            or missing one is `failed`, saying why, never old figures."""
            assert missing["state"] == "failed"
    >       assert stale["state"] == "failed" and "older than" in stale["commands"][0]["error"], stale
    E       AssertionError: {'state': 'ok', 'commands': [{'command': '<path-to-clone>/.claude/worktrees/674-retro-figures-...st-time/.sdlc/suite-cost.py times', 'exit': 0, 'error': None, 'truncated': False, ...}], 'tests
    E       assert ('ok' == 'failed'
    E
    E         - failed
    E         + ok)
    E       assert 0 != 0
    E        +  where 0 = <function processes at 0x106e8d760>(PosixPath('<tmp>/pytest-of-<user>/pytest-4522/test_processes_are_indicator_r0'), ((datetime.datetime(2026, 12, 29, 12, 0, tzinfo
    E        +    where <function processes at 0x106e8d760> = cost.processes
    E        +    and   datetime.timedelta(days=2) = cost.MAX_AGE
    E        +    and   datetime.timedelta(seconds=60) = <class 'datetime.timedelta'>(minutes=1)
    E        +      where <class 'datetime.timedelta'> = dt.timedelta

### Call 101

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py -k "fresh or stale or widest or agree" 2>&1 | grep -E "^FAILED|passed|failed" | head; uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py::test_the_widest_process_rows_stay_under_the_evidence_limit tests/test_suite_cost.py::test_the_builder_and_the_reader_agree_on_their_files_and_age 2>&1 | grep -E "^E  " | head -4
Exit: 0
Stages: 1 0 0
Output:
            or missing one is `failed`, saying why, never old figures."""
            assert missing["state"] == "failed"
    >       assert stale["state"] == "failed" and "older than" in stale["commands"][0]["error"], stale
    E       assert ('ok' == 'failed'
    E         - failed
            """R20: as the retrospective runs it, so its indicator row reads `failed: exited N`."""
    FAILED tests/test_suite_cost.py::test_times_gives_the_kept_report_while_the_record_is_fresh
    FAILED tests/test_suite_cost.py::test_processes_are_indicator_rows_and_refuse_a_stale_record
    FAILED tests/test_suite_cost.py::test_a_stale_record_exits_non_zero_from_the_command_line
    FAILED tests/test_suite_cost.py::test_the_widest_process_rows_stay_under_the_evidence_limit
    E       assert (23911 + 1) < 20000
    E        +  where 23911 = len('{"name": "scripts/000xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx...000000000, "unit": "test processes"}\n{"name": "tests/fake_gh.py", "value": 1000000000000
    E        +  and   20000 = <module 'sdlc_retro' from '<path-to-clone>/.claude/worktrees/674-retro-figures-name-code-and-keep-test-time/scripts/retro.py'>.EVIDENCE_LIMIT
    E        +    where <module 'sdlc_retro' from '<path-to-clone>/.claude/worktrees/674-retro-figures-name-code-and-keep-test-time/scripts/retro.py'> = sdlc.retro

### Call 102

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py::test_the_builder_and_the_reader_agree_on_their_files_and_age 2>&1 | grep -E "^E  |passed|failed" | head -4; grep -n "MAX_AGE =" tests/suite_tally.py
Exit: 0
Output:
    E           AssertionError: MAX_AGE
    E           assert datetime.timedelta(days=3) == datetime.timedelta(days=2)
    E            +  where datetime.timedelta(days=3) = getattr(tally, 'MAX_AGE')
    E            +  and   datetime.timedelta(days=2) = getattr(cost, 'MAX_AGE')
    44:MAX_AGE = dt.timedelta(days=3)

### Call 103

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py tests/test_windows.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ...............................................................          [100%]
    423 passed in 6.23s

### Call 104

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_suite_cost.py::test_both_are_held_to_the_windows_rules tests/test_windows.py::test_every_script_is_a_windows_script 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert (PosixPath('<path-to-clone>/.claude/worktrees/674-retro-figures-name-code-and-keep-test-time/tests/suite_tally.py') in [PosixPath('<path-to-clone>/.claude/worktr
    E        +  where [PosixPath('<path-to-clone>/.claude/worktrees/674-retro-figures-name-code-and-keep-test-time/s...n/<term>/sdlc/.claude/worktrees/674-retro-figures-name-code-and-keep-test-time/scripts/pr_
    E        +  and   [PosixPath('<path-to-clone>/.claude/worktrees/674-retro-figures-name-code-and-keep-test-time/s...n/<term>/sdlc/.claude/worktrees/674-retro-figures-name-code-and-keep-test-time/scripts/pr_
    E       AssertionError: ['suite-cost.py']

### Call 105

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/config.toml")
    s = p.read_text()
    old = '''# comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, scheduled as the gate runs it, its
    # JUnit report printed alone on stdout. The report goes to a temp file, so the tree stays clean for
    # `retro-commit`; pytest's own output goes to /dev/null, and `;` lets a red suite still print its
    # times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --dist worksteal --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']'''
    assert old in s
    new = '''# comments' share of the scripts' bytes. Then the processes each code unit started in the last
    # full run of the suite, from the suite record (`suite-cost.py processes`), which fails while the
    # record is missing or more than two days old.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
      "uv run --quiet --script .sdlc/suite-cost.py processes",
    ]
    # Per-test run times for the pruning pass: the JUnit report the last full run of the suite left,
    # printed alone, never a run of its own, which overran the 600-second limit. Build the record by
    # hand within two days of a retrospective (`uv run --group dev python tests/suite_tally.py build`,
    # docs/CONTRIBUTING.md); a missing or older one fails, never old figures.
    test_times = ["uv run --quiet --script .sdlc/suite-cost.py times"]'''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    git diff .sdlc/config.toml | head -40; uv run --quiet --script scripts/sdlc.py config >/dev/null && echo config-ok
Exit: 0
Output:
    +# record is missing or more than two days old.
     indicators = [
       "uv run --quiet --script .sdlc/function-heat.py",
       "uv run --quiet --script .sdlc/comment-health.py",
    +  "uv run --quiet --script .sdlc/suite-cost.py processes",
     ]
    -# Per-test run times for the pruning pass: the suite run once, scheduled as the gate runs it, its
    -# JUnit report printed alone on stdout. The report goes to a temp file, so the tree stays clean for
    -# `retro-commit`; pytest's own output goes to /dev/null, and `;` lets a red suite still print its
    -# times.
    -test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --dist worksteal --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    +# Per-test run times for the pruning pass: the JUnit report the last full run of the suite left,
    +# printed alone, never a run of its own, which overran the 600-second limit. Build the record by
    +# hand within two days of a retrospective (`uv run --group dev python tests/suite_tally.py build`,
    +# docs/CONTRIBUTING.md); a missing or older one fails, never old figures.
    +test_times = ["uv run --quiet --script .sdlc/suite-cost.py times"]
     # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
     # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
     test_paths = ["tests/"]
    config-ok

### Call 106

Command:
    grep -rn "config.toml" tests/*.py | grep -i "retro\|indicator\|test_times\|ROOT / \".sdlc\" / \"config" | head; grep -n "sensitive\|irreversible" -A6 .sdlc/config.toml | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_adoption.py:455:    (root / ".sdlc" / "config.toml").write_text('[archive]\ntarget = "none"\n', encoding="utf-8")
    tests/test_adoption.py:705:    (root / ".sdlc" / "config.toml").write_text('[archive]\ntarget = "none"\n', encoding="utf-8")
    tests/test_adoption.py:782:    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8", newline="\n")
    tests/test_adoption.py:895:    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
    tests/test_base_ci.py:46:    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    59:sensitive = [
    60-  ".claude-plugin/",
    61-  ".claude/settings.json",
    62-  "scripts/trackers/",
    63-  "check.sh",
    64-  ".github/workflows/",
    65-  "tests/remote_gate.py",
    --
    74:irreversible = ["defaults/", "templates/"]
    75-
    76-[release]
    77-# The plugins' version lives in their manifests and in pyproject.toml, bumped together: sdlc and
    78-# the optional sdlc-factory always release as one version.
    79-version_files = [
    80-  ".claude-plugin/plugin.json",

### Call 107

Command:
    grep -n "impact_map\|^## \|^### " docs/CONTRIBUTING.md | head -40
Exit: 0
Stages: 0 0
Output:
    9:## Working from a clone
    40:### When a change lands
    76:## The gate
    167:`uv run --group dev --with coverage python tests/impact_map.py build`. It clones the base branch's
    217:### The round gate off this machine
    234:gate* above: `impact-map.json`, rebuilt by `tests/impact_map.py build`) carries the map and the
    322:### A scratch folder for the suite
    348:### A test that can fail
    383:### The lifecycle tables
    426:## The skills' cases
    470:## How a change is made here
    506:## Design philosophy
    543:## Layout
    580:## Writing a tracker
    740:## Releasing

### Call 108

Command:
    sed -n 155,216p docs/CONTRIBUTING.md
Exit: 0
Output:
    named ids runs `pytest --static` (646): only the tests `STATIC` in `tests/static_gate.py` names,
    the skills' budgets, AGENTS.md's shape and the term scan, which read files alone and take about
    2 s, so a change rebased past one of them is red in seconds rather than at the end of the suite.
    Under `--remote` its red starts no remote: it exits 75 with the line a remote that couldn't run
    prints, naming the local gate, so no gate record says `Remote:` for a run that never started, and
    the factory's fallback runs the local gate, whose own static step decides the attempt. A test in
    the set takes no fixture, and `tests/test_static_gate.py` holds the set's run under 5 s.

    The tests marked `browser` drive the board's page in Chromium through Playwright, which is in the
    `dev` group and nowhere else: no plugin script declares or imports it, so it never reaches a host.
    Install the browser once with `uv run --group dev playwright install --only-shell chromium`.
    Without it those tests skip, with the reason in `pytest -rs`, and `./check.sh` stays green; CI's
    Linux job installs it, so they always run there. With `SDLC_BROWSER=required` in the environment,
    as on every shard of the remote gate, a browser test that can't start Chromium fails instead.

    Off the machine, `.github/workflows/check.yml` runs the same gate on Linux, all but `claude plugin
    validate`, and on Windows the tests marked `portable` (`uv run --group dev pytest -q -m portable`
    here). It runs on every branch push, which close, release and `/sdlc:publish` make, not on the tag
    pushed after, or by hand on a branch you pushed:
    `gh workflow run check.yml --ref <branch>`.

### Call 109

Command:
    grep -n "keeps that reading in the git common dir" -A11 docs/REFERENCE.md
Exit: 0
Output:
    2884:`sdlc.py retro`'s JSON run also keeps that reading in the git common dir
    2885-(`sdlc-retro-tests.json`, state like the CI cache, never in a tree): its day, `state`, `tests`,
    2886-`seconds`, `files` and, for each command that failed, only its kind of failure (`exited N`,
    2887-`timed out`, `could not start`, `truncated` or `not JUnit XML`), never its output, its stderr or
    2888-a test's id. With `retro.test_times` unset it keeps nothing. The report's `## Tests` section
    2889-renders that reading when it is the report's own day, as a table headed `| Test figure | Value |
    2890-Last retrospective | Change |`: `Cases`, `Seconds`, then `Seconds: <file>` and `Share: <file>` for
    2891-each of `files`, each against the last retrospective's report, which the next one reads back.
    2892-With `retro.test_times` unset, no reading kept that day, or a failed one, the section is one
    2893-sentence, a failure's naming each command's kind of failure alone, and never an old figure: run
    2894-`sdlc.py retro` on the day of the report.
    2895-

### Call 110

Command:
    mkdir -p /tmp/x 2>/dev/null; awk 'length($0) > 100 {print FILENAME": "FNR": "length($0)}' docs/REFERENCE.md docs/CONTRIBUTING.md skills/retro/SKILL.md AGENTS.md templates/retro.md | head; git diff -U0 docs/REFERENCE.md | grep "^@@" 
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md: 32: 122
    docs/REFERENCE.md: 33: 122
    docs/REFERENCE.md: 36: 124
    docs/REFERENCE.md: 40: 146
    docs/REFERENCE.md: 42: 102
    docs/REFERENCE.md: 43: 110
    docs/REFERENCE.md: 44: 121
    docs/REFERENCE.md: 45: 125
    docs/REFERENCE.md: 48: 101
    docs/REFERENCE.md: 49: 121
    @@ -2827,4 +2827,7 @@ either rule, and `kinds` says which held. `size` is each tier's medians over the
    @@ -2865,2 +2868,4 @@ counts, the total `seconds`, the `median`, the ten `slowest` with each one's sha
    @@ -2878,0 +2884,20 @@ in `unmeasured`: it needs per-test coverage or mutation results no host records
    @@ -3270,2 +3295,2 @@ back. The pillar sections (`{{speed}}`, `{{quality}}`, `{{autonomy}}`, `{{cost}}
    @@ -3276 +3301,2 @@ reads them as zero. The report runs one host command, `retro.indicators`, as `re

### Call 111

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 674 2>&1 | tail -20
Exit: 0
Output:
          "command": "sed -n '/^## The gate$/,/^### The round gate off this machine$/p' docs/CONTRIBUTING.md | grep -qF 'uv run --group dev python tests/suite_tally.py build'\nsed -n '/^## The gate$/,/^### The round gate off this machine$/p' do
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "94d0373ffd0f87fea57801d6d752571119343053",
      "problems": [],
      "warnings": [
        "checks.md: ## The docs name the keyed lists, the Tests section and kept reports: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[
        "checks.md: ## Contributing names the suite record: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }

### Call 112

Command:
    uv run --quiet --script scripts/sdlc.py accept 674 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['problems'], d['warnings'], [(c['name'] if 'name' in c else '', c['passed']) for c in d.get('checks', [])])"; uv run --quiet --script plugins/factory/scripts/factory.py --help 2>&1 | grep -io "precheck[^,]*" | head -3
Exit: 0
Stages: 0 0 0
Output:
    True [] [] [('The docs name the keyed lists, the Tests section and kept reports', True), ('No gate loads the tally', True), ("This repo's retro reads the kept record", True), ('Contributing names the suite record', True)]
    precheck
    precheck
    precheck            run a change's read-only acceptance checks before

### Call 113

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py precheck --help 2>&1 | head -15
Exit: 0
Stages: 0 0
Output:
    usage: factory.py precheck [-h] id

    positional arguments:
      id

    options:
      -h, --help  show this help message and exit

### Call 114

Command:
    uv run --group dev ruff check scripts/indicators.py scripts/retro.py tests/test_indicators.py tests/test_retro.py tests/test_modules.py tests/test_suite_cost.py tests/suite_tally.py tests/test_windows.py .sdlc/suite-cost.py 2>&1 | tail -30; uv run --group dev ruff format --check scripts/indicators.py scripts/retro.py tests/test_indicators.py tests/test_retro.py tests/test_modules.py tests/test_suite_cost.py tests/suite_tally.py tests/test_windows.py .sdlc/suite-cost.py 2>&1 | tail
Exit: 0
Stages: 1 0
Output:
    help: Rewrite as `dt.timedelta(days=2) == cost.MAX_AGE`
        |
    391 |         assert getattr(tally, name) == getattr(cost, name), name
        -     assert cost.MAX_AGE == dt.timedelta(days=2)
    392 +     assert dt.timedelta(days=2) == cost.MAX_AGE
    393 |
        |

    Found 12 errors.
    [*] 1 fixable with `--fix`.
        -            "PYTHONPATH": os.pathsep.join([str(ROOT / "tests"), os.environ.get("PYTHONPATH", "")])}
    199 +     env = {
    200 +         **os.environ,
    201 +         tally.ENV: str(tally_dir),
    202 +         "PYTHONPATH": os.pathsep.join([str(ROOT / "tests"), os.environ.get("PYTHONPATH", "")]),
    203 +     }
    204 |     return subprocess.run(
        |

    4 files would be reformatted, 5 files already formatted

### Call 115

Command:
    uv run --group dev ruff format scripts/indicators.py scripts/retro.py tests/test_indicators.py tests/test_retro.py tests/test_modules.py tests/test_suite_cost.py tests/suite_tally.py tests/test_windows.py .sdlc/suite-cost.py 2>&1 | tail -2; uv run --group dev ruff check --output-format concise scripts/indicators.py scripts/retro.py tests/test_indicators.py tests/test_retro.py tests/test_modules.py tests/test_suite_cost.py tests/suite_tally.py tests/test_windows.py .sdlc/suite-cost.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    4 files reformatted, 5 files left unchanged
    scripts/retro.py:6200:101: E501 Line too long (103 > 100)
    scripts/retro.py:7989:101: E501 Line too long (106 > 100)
    tests/test_retro.py:7970:101: E501 Line too long (101 > 100)
    tests/test_retro.py:7986:101: E501 Line too long (102 > 100)
    tests/test_suite_cost.py:1:101: E501 Line too long (101 > 100)
    tests/test_suite_cost.py:45:101: E501 Line too long (102 > 100)
    tests/test_suite_cost.py:46:101: E501 Line too long (102 > 100)
    tests/test_suite_cost.py:395:12: SIM300 [*] Yoda condition detected
    Found 8 errors.
    [*] 1 fixable with `--fix`.
    [This command modified 4 files you've previously read: tests/test_suite_cost.py, scripts/retro.py, tests/test_indicators.py, tests/test_retro.py. Call Read before editing.]

### Call 116

Command:
    sed -n 6198,6202p scripts/retro.py; sed -n 7987,7991p scripts/retro.py; sed -n 7968,7971p tests/test_retro.py; sed -n 7984,7988p tests/test_retro.py; sed -n 1,2p tests/test_suite_cost.py
Exit: 0
Output:
        """What the architecture pass reads: size per tier over the window; hotspots and co-change
        over `lookback` (`_lookback()`, read here when not given), each keyed by `kind` (674 R3), co-change
        with `mixed` for a pair across kinds; the largest files and each
        kind's totals now and at the last retrospective; and the host's `retro.indicators` output,
        Markdown, or with `insights` each synthesis question and its figures (`retro_insights()`).
        Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6). It reads nothing outside the repo but, in the plugin's own repo with a host
        list, the listed host repos' history, by git reads alone (`hosts_figures()`)."""
        home = sdlc.main_root(root)
        template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
        first = _ok_reading("2026-10-24", 120, 30.5, [("tests/test_a|b.py", 100, 20.0, 0.656),
                                                      ("tests.test_sync", 20, 10.5, 0.344)])  # fmt: skip
        text = sdlc.retro.render_report(template, {"process": _views([])}, tests=first)
        }  # fmt: skip
        second = _ok_reading("2026-10-31", 130, 28.0, [("tests/test_a|b.py", 105, 21.0, 0.75),
                                                       ("tests/test_new.py", 25, 7.0, 0.25)])  # fmt: skip
        text = sdlc.retro.render_report(
            template, {"process": _views([]), "tests_last": last}, tests=second
    """674: this repo's suite record, what a full run of the suite costs, by hand. `tests/suite_tally.py`
    counts each process the test's own process starts against the code unit that started it and

### Call 117

Command:
    python3 - <<'EOF'
    from pathlib import Path
    edits = {
     "scripts/retro.py": [
      ("""    over `lookback` (`_lookback()`, read here when not given), each keyed by `kind` (674 R3), co-change
        with `mixed` for a pair across kinds; the largest files and each
        kind's totals now and at the last retrospective;""",
       """    over `lookback` (`_lookback()`, read here when not given), each keyed by `kind` (674 R3),
        co-change with `mixed` for a pair across kinds; the largest files and each kind's totals now
        and at the last retrospective;"""),
      ("""    Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6). It reads nothing outside the repo but, in the plugin's own repo with a host
        list, the listed host repos' history, by git reads alone (`hosts_figures()`).""",
       """    Writes nothing but, in the JSON run, the test times' reading the report renders
        (`_keep_tests()`, 674 R6). It reads nothing outside the repo but, in the plugin's own repo
        with a host list, the listed host repos' history, by git reads alone (`hosts_figures()`)."""),
     ],
     "tests/test_retro.py": [
      ("""    first = _ok_reading("2026-10-24", 120, 30.5, [("tests/test_a|b.py", 100, 20.0, 0.656),
                                                      ("tests.test_sync", 20, 10.5, 0.344)])  # fmt: skip""",
       """    first = _ok_reading(
            "2026-10-24", 120, 30.5,
            [("tests/test_a|b.py", 100, 20.0, 0.656), ("tests.test_sync", 20, 10.5, 0.344)],
        )  # fmt: skip"""),
      ("""    second = _ok_reading("2026-10-31", 130, 28.0, [("tests/test_a|b.py", 105, 21.0, 0.75),
                                                       ("tests/test_new.py", 25, 7.0, 0.25)])  # fmt: skip""",
       """    second = _ok_reading(
            "2026-10-31", 130, 28.0,
            [("tests/test_a|b.py", 105, 21.0, 0.75), ("tests/test_new.py", 25, 7.0, 0.25)],
        )  # fmt: skip"""),
     ],
     "tests/test_suite_cost.py": [
      ('''"""674: this repo's suite record, what a full run of the suite costs, by hand. `tests/suite_tally.py`
    counts each process the test's own process starts against the code unit that started it and''',
       '''"""674: this repo's suite record, what a full run of the suite costs, by hand.
    `tests/suite_tally.py` counts each process the test's own process starts against the code unit that
    started it and'''),
      ("""    '<testcase classname="tests.test_drafts" name="test_a" file="tests/test_drafts.py" time="1.5"/>\\n'
        '<testcase classname="tests.test_drafts" name="test_b" file="tests/test_drafts.py" time="0.5"/>\\n'""",
       """    '<testcase classname="tests.test_drafts" name="test_a" file="tests/test_drafts.py"'
        ' time="1.5"/>\\n'
        '<testcase classname="tests.test_drafts" name="test_b" file="tests/test_drafts.py"'
        ' time="0.5"/>\\n'"""),
      ("    assert cost.MAX_AGE == dt.timedelta(days=2)", "    assert dt.timedelta(days=2) == cost.MAX_AGE"),
     ],
    }
    for f, pairs in edits.items():
        p = Path(f); s = p.read_text()
        for a, b in pairs:
            assert a in s, (f, a[:60])
            s = s.replace(a, b)
        p.write_text(s)
    EOF
    sed -n 1,6p tests/test_suite_cost.py; uv run --group dev ruff format scripts/retro.py tests/test_retro.py tests/test_suite_cost.py | tail -1; uv run --group dev ruff check --output-format concise scripts/ tests/ .sdlc/ plugins/ 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    """674: this repo's suite record, what a full run of the suite costs, by hand.
    `tests/suite_tally.py` counts each process the test's own process starts against the code unit that
    started it and
    builds the record; `.sdlc/suite-cost.py` prints the record's JUnit report and its process rows for
    the retrospective, refusing one that is missing or stale.
    """
    3 files left unchanged
    All checks passed!
    [This command modified 3 files you've previously read: scripts/retro.py, tests/test_retro.py, tests/test_suite_cost.py. Call Read before editing.]

### Call 118

Command:
    sed -n 6198,6204p scripts/retro.py; uv run --group dev ruff format --check . | tail -1; uv run --group dev pytest -q -p no:randomly tests/test_indicators.py tests/test_suite_cost.py tests/test_windows.py tests/test_modules.py::test_agents_md_names_every_state_write 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    ) -> dict | None:
        """What the architecture pass reads: size per tier over the window; hotspots and co-change
        over `lookback` (`_lookback()`, read here when not given), each keyed by `kind` (674 R3),
        co-change with `mixed` for a pair across kinds; the largest files and each kind's totals now
        and at the last retrospective; and the host's `retro.indicators` output,
        through `_evidence()`. None without a base branch."""
        trunk = cfg["git"]["base"]
    531 files already formatted
    524 passed in 6.37s

### Call 119

Command:
    git grep -n "{{indicators}}\|{{experience}}\|## Indicators\|sdlc-ci.json\|CI_CACHE" -- README.md docs/ guide/ skills/ plugins/factory/README.md | grep -v "^docs/REFERENCE.md:3[23]" | cut -c1-200; grep -n "retro" docs/PROCESS.md | head -20
Exit: 0
Stages: 0 0
Output:
    5:and the **retro loop** that looks across both and sets what comes next. Each stage shows its
    86:## The retro loop
    88:What the change and release loops leave in history comes back as seeds. The retrospective is due
    93:  history["history since the last Retrospective commit: Close and Drop commits, releases, trailers"] --> retro
    94:  retro["/sdlc:retro<br/>calls: config, retro, entries, next-entry, retro-commit<br/>five passes: cost, architecture, process, product, direction"]
    95:  retro --> insights["retro --insights<br/>one sdlc:insight agent per synthesis question, all at once"]
    96:  insights --> wretro["WAIT: /sdlc:retro"]
    97:  wretro --> written["writes: the direction doc, the product doc's outcomes, seeds, the insights draft and the experience draft, the report with its Insights and Experience; one Retrospective commit, never the drafts"]
    323:### A retrospective's pull request: `RETRO_RECORD_LIFECYCLE`
    325:Where the base branch's `[git] land` is `"pr"`, the record `retro-commit` keeps of the one
    326:retrospective in flight, what GitHub says of its pull request, and whether anything moved since the
    328:run stopped part way: `retro-commit` then makes its commit again. `merged` and `closed` are GitHub's
    329:word. `retro-commit` brings a merged one into the base branch here and is done with it. A closed one
    330:counts as none in flight, so the next retrospective starts afresh, and reopened it is proposed
    339:    [*] --> proposed: retro-commit
    340:    stale --> proposed: retro-commit
    347:    merged --> [*]: retro-commit
    348:    closed --> [*]: retro-commit
    353:The same states and moves for what setup wrote, one at a time and beside any retrospective's, with
    354:`setup-commit` in `retro-commit`'s place. It is `proposed` while it waits, `stale` once the base

### Call 120

Command:
    git grep -n "function-heat.py\|comment-health.py\|impact_map.py" -- README.md docs/ AGENTS.md .sdlc/SDLC.md .sdlc/REVIEW.md | cut -c1-180
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:167:`uv run --group dev --with coverage python tests/impact_map.py build`. It clones the base branch's
    docs/CONTRIBUTING.md:245:gate* above: `impact-map.json`, rebuilt by `tests/impact_map.py build`) carries the map and the
    docs/RETRO-SCORECARD.md:236:- **Where:** this repo's `.sdlc/comment-health.py`, under `retro.indicators`, beside function heat.

### Call 121

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_defaults.py tests/test_feature_map.py tests/test_skills.py tests/test_nothing_local.py tests/test_round_gate.py tests/test_spawn_git.py tests/test_static_gate.py tests/test_modules.py tests/test_function_heat.py 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 89%]
    ........................................................................ [ 95%]
    ...................................................                      [100%]
    1203 passed in 28.72s

### Call 122

Command:
    grep -n "^check\|^round_check\|^round_remote\|^land_remote" .sdlc/config.toml; uv run --quiet --script scripts/sdlc.py drift 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print({k: d[k] for k in ('breaking','refresh','report')})"
Exit: 0
Stages: 0 0
Output:
    7:check = "./check.sh"
    19:round_check = "./check.sh --round"
    20:round_remote = "./check.sh --round --remote"
    25:land_remote = "./check.sh --remote"
    {'breaking': [], 'refresh': [], 'report': []}

### Call 123

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 674 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/674-retro-figures-name-code-and-keep-test-time/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of wha

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    674-retro-figures-name-code-and-keep-test-time: the remote gate warns: the gate mirror's Actions budget runs out in about 2.0 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $7 would carry it there

### Call 124

Command:
    ls .sdlc/work/674-retro-figures-name-code-and-keep-test-time/build/ .sdlc/work/674-retro-figures-name-code-and-keep-test-time/runs/ | head -30; ls -t .sdlc/work/674-retro-figures-name-code-and-keep-test-time/runs/ | head -5
Exit: 0
Stages: 0 0
Output:
    .sdlc/work/674-retro-figures-name-code-and-keep-test-time/build/:
    base-shots.md

    .sdlc/work/674-retro-figures-name-code-and-keep-test-time/runs/:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    owed.md
    machine-use.jsonl
    machine-waits.jsonl
    builder.sessions
    session-start.jsonl

### Call 125

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 674 2>&1 | tail -5; echo "exit: $?"
Exit: 0
Output:
    674-retro-figures-name-code-and-keep-test-time: this code already passed an earlier check (2026-12-29T14:47:17Z), which the round's snapshot takes as its gate; nothing ran
    exit: 0

### Call 126

Command:
    git status --short; git diff --stat | tail -1; git rev-parse --short HEAD
Exit: 0
Output:
     M .sdlc/config.toml
     M .sdlc/setup.json
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M scripts/indicators.py
     M scripts/retro.py
     M skills/retro/SKILL.md
     M templates/retro.md
     M tests/test_indicators.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_windows.py
    ?? .sdlc/suite-cost.py
    ?? .sdlc/work/674-retro-figures-name-code-and-keep-test-time/
    ?? tests/suite_tally.py
    ?? tests/test_suite_cost.py
     13 files changed, 603 insertions(+), 91 deletions(-)
    94d0373f

## Run 2

Session: 60e2d9ea-179d-42db-9290-7a24b9790601
Task: fix

### Call 1

Command:
    grep -n "isn't a read-only program the list names" plugins/factory/scripts/*.py scripts/*.py | head -3; grep -n "^READ_ONLY_PROGRAMS\|^CHECK_PROGRAMS\|_PROGRAMS = \|READ_ONLY_CHECK" plugins/factory/scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:2411:            return f"`{program}` isn't a read-only program the list names"
    plugins/factory/scripts/landing.py:2294:READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",

### Call 2

Command:
    sed -n 2285,2300p plugins/factory/scripts/landing.py; ls .github/workflows/
Exit: 0
Output:
        while rest and not rest[0].strip():
            rest.pop(0)
        out = lines[:at] + gap + retire + ([""] + rest if rest else [])
        (folder / ENTRIES).write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


    # The programs a changed acceptance check may run unattended (185 R5), each read-only as called:
    # `git` only with `READ_ONLY_GIT`'s subcommands as its very next word, never with an option that
    # writes a file or runs a program (`READ_ONLY_GIT_REFUSED`). Everything else stops the train.
    READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
                                    "false", "git"})  # fmt: skip
    READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    READ_ONLY_GIT_REFUSED = ("--output", "--ext-diff", "--textconv")
    # grep's flags that follow a symlink while recursing (GNU `-R`, BSD `-S` and `-O`, ugrep `-R` and
    # `-S`), which the path rule can't see: a link inside the checkout read through to a file outside.
    GREP_FOLLOWS = frozenset("RSO")
    check.yml
    gate.yml

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py accept 674 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['problems'], d['warnings']); [print(c['name'], c['passed'], c['exit']) for c in d['checks']]"
Exit: 0
Stages: 1 0
Output:
    False [] []
    The docs name the keyed lists, the Tests section and kept reports True 0
    No gate loads the tally True 0
    This repo's retro reads the kept record True 0
    Contributing names the suite record False 2

### Call 4

Command:
    grep -qzE 'tests/impact_map\.py[[:space:]]+build`[^#]{0,3000}uv' docs/CONTRIBUTING.md; echo $?; grep -qzE 'tests/impact_map\.py[[:space:]]+build`[^#]*uv[[:space:]]+run[[:space:]]+--group[[:space:]]+dev[[:space:]]+python[[:space:]]+tests/suite_tally' docs/CONTRIBUTING.md; echo $?
Exit: 0
Output:
    grep: maximum repetition exceeds 255
    2
    1

### Call 5

Command:
    awk 'NR>=167 && NR<=190 && /#/ {print NR": "$0}' docs/CONTRIBUTING.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    grep -n "suite_tally.py build" docs/CONTRIBUTING.md; grep -qzE 'impact_map\.py[[:space:]]+build`[^#]*suite_tally' docs/CONTRIBUTING.md; echo a$?; grep -qzE 'impact_map\.py build`[^#]*suite_tally' docs/CONTRIBUTING.md; echo b$?; grep -qzE 'impact_map[^#]*suite_tally' docs/CONTRIBUTING.md; echo c$?
Exit: 0
Output:
    184:checkout: `uv run --group dev python tests/suite_tally.py build`. Like the map's build, it clones
    a1
    b1
    c1

### Call 7

Command:
    cd /tmp && printf 'a\nb\n' | grep -qzE 'a[^#]*b'; echo n$?; printf 'a\nb\n' | grep -qzE 'a([^#]|[[:space:]])*b'; echo s$?; grep --version | head -1
Exit: 0
Stages: 0 0
Output:
    n1
    s0
    ugrep 7.8.4 aarch64-apple-macosx +neon/AArch64; -P:pcre2jit; -z:zlib,bzip2,zstd,brotli,7z,tar/pax/cpio/zip
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/674-retro-figures-name-code-and-keep-test-time

### Call 8

Command:
    uv run --quiet --script scripts/sdlc.py accept 674 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['problems'], d['warnings']); [print(c['name'], c['passed'], c['exit']) for c in d['checks']]"
Exit: 0
Stages: 0 0
Output:
    True [] []
    The docs name the keyed lists, the Tests section and kept reports True 0
    No gate loads the tally True 0
    This repo's retro reads the kept record True 0
    Contributing names the suite record True 0

### Call 9

Command:
    awk 'NR>=2330 && NR<=2420 && /^def /{print NR": "$0}' plugins/factory/scripts/landing.py; grep -n "def .*read_only\|def unattended\|def _refused_check\|def check_refusal" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    2364: def _path_refusal(word: str, checkout: Path) -> str | None:
    2381: def read_only_command(text: str, checkout: Path) -> str | None:
    plugins/factory/scripts/landing.py:2381:def read_only_command(text: str, checkout: Path) -> str | None:

### Call 10

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, re
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory_ro", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    text = Path(".sdlc/work/674-retro-figures-name-code-and-keep-test-time/checks.md").read_text()
    for name, block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", text, re.S | re.M):
        print(name, "->", f.landing.read_only_command(block, Path.cwd()))
    EOF
Exit: 0
Output:
    The docs name the keyed lists, the Tests section and kept reports -> an empty command between separators
    No gate loads the tally -> an empty command between separators
    This repo's retro reads the kept record -> an empty command between separators
    Contributing names the suite record -> an empty command between separators

### Call 11

Command:
    sed -n 2381,2400p plugins/factory/scripts/landing.py; uv run --group dev python - <<'EOF'
    import importlib.util, re
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory_ro", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    text = Path(".sdlc/work/674-retro-figures-name-code-and-keep-test-time/checks.md").read_text()
    for name, block in re.findall(r"^## (.+?)\n.*?```sh\n(.*?)```", text, re.S | re.M):
        print(name, "->", f.landing.read_only_command(block.strip(), Path.cwd()))
    EOF
Exit: 0
Output:
        `READ_ONLY_GIT` as its very next word and none of `READ_ONLY_GIT_REFUSED`; each of `GREPS`
        none of the flags that follow symlinks as it recurses (`GREP_FOLLOWS`, but for `ugrep`'s
        `UGREP_EXTENSION`, any prefix of one of `GREP_FOLLOWS_LONG` grep would take for it, and
        `GREP_FOLLOWS_ACTION`) and none of ugrep's
        `GREP_REFUSED_LONG`, nor `---FILE`; and no word, nor an option's value (after `=`, or
        glued to a short option), is absolute, starts `~`, has a `..` component, or names an existing
        path that resolves outside `checkout`. That last rule sees only the paths the words name: a
        symlink out met by a program walking the tree itself is refused only by the grep flags above,
        grep being the one program on the list that can follow a link as it recurses. `text` must pass
        read both ways, its comments left out as the shell does and then kept as text, so a comment
        hides no command and none makes a check pass that its words had refused (562). It never runs
        anything, and never judges intent: `cat .env` passes, which is why the approver reads it
        too."""
        parts, why = _simple_commands(text)
        if why:
            return why
    The docs name the keyed lists, the Tests section and kept reports -> None
    No gate loads the tally -> None
    This repo's retro reads the kept record -> None
    Contributing names the suite record -> None

### Call 12

Command:
    grep -rlE 'suite_tally|SUITE_TALLY_DIR' check.sh tests/suite_tally.py .github/workflows | grep -c . | grep -qx 0; echo "gate check with a naming file: $?"; grep -qzE '### The round gate off this machine([^#]|[[:space:]])*tests/suite_tally\.py[[:space:]]+build' docs/CONTRIBUTING.md; echo "section grep from the wrong heading: $?"
Exit: 0
Output:
    gate check with a naming file: 1
    section grep from the wrong heading: 1

