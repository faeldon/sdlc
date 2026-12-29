# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ebef8bba-4c57-4548-9064-09c0240a3fca
Task: build

### Call 1

Command:
    ls .sdlc/work/676-survey-of-tests-and-structure/ && cat .sdlc/work/676-survey-of-tests-and-structure/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      ten costliest test files held 62%.
    - **Its structure seeds have been module moves.** The last two retrospectives filed five, all
      moves, and `factory.py` is larger than before its split. The pass weighs "a hotspot or growing
      code file that a coupled pair backs" for a split, from git alone, with no cost beside it.
    - **The look that worked was done by hand.** On 2026-12-29 eighteen readers gave 179 test
      findings and 24 code findings, each checked by a second reader. The checks mattered: 40 of the
      179 were weakened, and 19 of the 24 code findings were cut or refuted. 58% of the corrected
      saving was shared setup and running in-process, which no list the retrospective prints points
      at. That run was a one-off workflow, with no skill a host could run.

    The person's decisions: bad test design is often a sign of bad design in the code under test, so
    the two are reviewed together, in one skill and one session; hosts must be able to use it; where
    the code's design causes test cost, the code changes first.

    ## Outcome

    - One read-only core skill, working name `survey`, that a person runs when the retrospective
      points at it or when they choose.
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/676-survey-of-tests-and-structure/plan.md; ls -R .sdlc/work/676-survey-of-tests-and-structure/build .sdlc/work/676-survey-of-tests-and-structure/runs; git status --short; git log --oneline -3
Exit: 0
Output:
    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    .sdlc/work/676-survey-of-tests-and-structure/build:
    base-shots.md

    .sdlc/work/676-survey-of-tests-and-structure/runs:
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/676-survey-of-tests-and-structure/
    487fccec Close 674-retro-figures-name-code-and-keep-test-time
    32ba7f70 The retrospective's figures name code and keep test time
    9314e063 Close 675-seed-filters-say-where-each-seed-is

### Call 3

Command:
    wc -l scripts/retro.py scripts/indicators.py scripts/sdlc.py skills/retro/SKILL.md tests/test_retro.py tests/test_skills.py && grep -n "^def \|^[A-Z_]* = " scripts/retro.py | head -200
Exit: 0
Stages: 0 0
Output:
    3429:def _by_way_text(ways: dict) -> str:
    3458:def _coverage_line(name: str, block: dict | None, note: str = "") -> str:
    3477:UNDERNEATH_NAMES = {"claude": "Claude Code", "models": "models", "plugin": "the plugin"}
    3480:def _underneath_text(under: dict) -> str:
    3511:def _coverage_lines(
    3543:NO_INDICATORS = (
    3548:def _code(text: str) -> str:
    3555:def _indicators_text(host: list[dict] | None) -> str:
    3587:TESTS_READING = "sdlc-retro-tests.json"
    3588:TESTS_VERSION = 1
    3590:TESTS_HEAD = ("Test figure", "Value", "Last retrospective", "Change")
    3591:TESTS_UNSET = (
    3594:TESTS_NONE = (
    3598:TESTS_FAILED = "No test times: retro.test_times gave no test case ({kinds})."
    3601:def _failure_kind(row: dict) -> str | None:
    3613:def _tests_reading_path(home: Path) -> Path | None:
    3618:def _keep_tests(home: Path, times: dict, day: date) -> None:
    3639:def _number(value: object) -> bool:
    3643:def _readable(data: object) -> bool:
    3661:def _kept_tests(home: Path, cfg: dict, day: date) -> dict:

### Call 4

Command:
    grep -n "^def \|^[A-Z_]* = " scripts/retro.py | sed -n '200,600p'; grep -n "^def \|^[A-Z_]* = " scripts/indicators.py
Exit: 0
Output:
    557:def drifted_tests(
    607:INDICATOR_HEAD = ("Indicator", "Unit", "Value", "Last retrospective", "Change")
    608:HEADER = "| " + " | ".join(INDICATOR_HEAD) + " |"
    610:NAME_MAX = 200
    611:UNIT_MAX = 40
    614:def _finite(value: float) -> bool:
    622:def _one_line(value: object, most: int) -> bool:
    626:def host_rows(output: str) -> tuple[list[dict] | None, str | None]:
    668:def cell(text: str) -> str:
    673:def number(value: float) -> str:
    680:def signed(change: float | None) -> str:
    691:def _cells(line: str) -> list[str]:
    707:def _parsed(text: str) -> float | None:
    717:def report_rows(
    742:def _day(value: object) -> date | None:
    750:def repeat_runs(
    785:def rework_chains(links: list[tuple[str, str]], least: int = 2) -> list[list[str]]:
    809:BULLET_KEY_RE = re.compile(r"- \*\*(.+?)\*\*(?: \(\d+\))?$")
    812:def bullet_leads(units: list[tuple[str, str]]) -> list[str]:
    817:def prompt_keys(units: list[tuple[str, str]], prompt: re.Pattern) -> list[str]:

### Call 5

Command:
    sed -n 390,430p scripts/retro.py && sed -n 3585,3712p scripts/retro.py && sed -n 6220,6355p scripts/retro.py && sed -n 8320,8380p scripts/retro.py
Exit: 0
Output:
    def cmd_tune(root: Path) -> int:
        """`tune()` of the main checkout as JSON, a key or an `overall` row a line, which keeps it
        short enough in most repos to show whole in a session. Writes nothing. Exit 1, saying why, when
        the config won't parse: no value it gave could be trusted."""
        home = sdlc.main_root(root)
        cfg, warnings, parsed = sdlc.load_config(home)
        if not parsed:
            return sdlc._refused(warnings[0])
        parts = []
        for name, part in tune(home, cfg).items():
            rows = [json.dumps(r, ensure_ascii=False) for r in (part if isinstance(part, list) else [])]
            said = "[\n" + ",\n".join(rows) + "\n]" if rows else json.dumps(part, ensure_ascii=False)
            parts.append(f'"{name}": {said}')
        print("{" + ",\n".join(parts) + "}")
        return 0


    # What a retrospective may change on an entry already in the register: its rank and its theme.
    RERANK_KEYS = ("Priority", "Theme")

### Call 6

Command:
    sed -n 240,340p scripts/indicators.py && sed -n 440,610p scripts/indicators.py && sed -n 700,745p scripts/indicators.py
Exit: 0
Output:
        lines = text.splitlines()
        for i, line in enumerate(lines):
            if line.strip() != header:
                continue
            for row in itertools.takewhile(lambda r: r.lstrip().startswith("|"), lines[i + 2 :]):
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

### Call 7

Command:
    grep -n "tune\b\|\"tune\"\|def last_retrospective\|def _reports_dir\|def _case_run_dir\|^HELP_ORDER\|^READ_ONLY\|^ALLOW_RULES\|def _refused\|def trunk_refusal\|def _load_retro\|def risk_paths\|def window_start" scripts/sdlc.py | head -40
Exit: 0
Stages: 0 0
Output:
    139:HELP_ORDER = (
    145:    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "tune",
    881:def trunk_refusal(home: Path, trunk: str | None, source: str = "config") -> str | None:
    1135:# `retro()`, `retro_report()`, `retro_insights()` and `tune()`.
    4355:def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
    5798:def _refused(why: str) -> int:
    7232:def _reports_dir(home: Path) -> Path:
    7243:def _case_run_dir(home: Path) -> Path:
    11806:def _load_retro():
    12426:    "tune",
    12430:def cli_tune(root: Path, home: Path, args) -> int:
    12431:    return retro.cmd_tune(root)
    12599:def window_start(since: dict | None) -> str | None:
    12605:def last_retrospective(home: Path, trunk: str | None) -> dict | None:
    15809:READ_ONLY = (
    15812:    "tune", "groom",
    15814:ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]

### Call 8

Command:
    sed -n 136,150p scripts/sdlc.py; sed -n 875,905p scripts/sdlc.py; sed -n 7225,7265p scripts/sdlc.py; sed -n 11800,11820p scripts/sdlc.py; sed -n 12400,12440p scripts/sdlc.py; sed -n 12595,12640p scripts/sdlc.py; sed -n 4355,4375p scripts/sdlc.py
Exit: 0
Output:
        return False
    def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
        """The `paths` any of `patterns` names, in order: an entry ending in `/` names every path under
        it, any other is an fnmatch glob over the repo-relative path, its `*` crossing `/`."""

        def named(p: str) -> bool:
            return any(
                p.startswith(pat) if pat.endswith("/") else fnmatch.fnmatchcase(p, pat)
                for pat in patterns
            )

        return [p for p in paths if named(p)]


    def _diff_rows(root: Path, path: Path, found=_UNREAD) -> list[tuple[str, str, str | None]] | None:
        """What change `path`'s checkout changes against its merge base with the base branch, as
        `changed_paths()` gives it, for ship's question and its preview alike: `found`, when the
        caller has read it (`_change_diff()`). None with no base branch or no merge base."""
        found = _change_diff(root, path) if found is _UNREAD else found
        return None if found is None else found[1]

### Call 9

Command:
    grep -n "def test_nothing_but_retro_runs_test_times\|def test_tune\|def test_.*drifted\|def test_last_rows\|def _retro_commit\|def _commit_retro\|def test_.*tests_table\|^def [a-z_]*(" tests/test_retro.py | head -80
Exit: 0
Stages: 0 0
Output:
    1077:def test_an_insight_may_name_a_seed_the_same_file_files(tmp_path: Path, capsys) -> None:
    1088:def test_a_failed_retro_commit_puts_the_register_back(tmp_path: Path, capsys) -> None:
    1106:def test_a_report_that_fails_puts_the_register_back(tmp_path: Path, capsys, monkeypatch) -> None:
    1126:def test_retro_commit_says_why_it_cant_read_the_register(tmp_path: Path, capsys) -> None:
    1137:def test_retro_commit_holds_the_lock_from_its_reading_to_its_commit(
    1168:def test_it_commits_the_direction_doc_and_the_seeds_and_nothing_else(tmp_path, capsys) -> None:
    1184:def test_retro_commit_writes_the_report_it_would_print(tmp_path: Path) -> None:
    1197:def test_retro_commit_refuses_a_report_already_there(tmp_path: Path, capsys) -> None:
    1210:def _stray(root: Path) -> None:
    1215:def _review_too(root: Path) -> None:
    1222:def _config_too(root: Path) -> None:
    1227:def _nothing(root: Path) -> None:
    1231:def _today_already(root: Path) -> None:
    1236:def _off_main(root: Path) -> None:
    1252:def test_it_refuses_before_writing_anything(tmp_path: Path, capsys, spoil, why) -> None:
    1261:def test_it_refuses_from_a_change_worktree(tmp_path: Path, capsys) -> None:
    1275:def _template_example() -> str:
    1284:def test_the_templates_example_parses_to_its_ids() -> None:
    1300:def test_the_template_itself_holds_no_items() -> None:
    1335:def test_statuses_reasons_successors_and_next_ids() -> None:

### Call 10

Command:
    sed -n 1,200p tests/test_retro.py; grep -n "test_nothing_but_retro_runs_test_times\|def test_tune\|test_due_is_slow_or_drifted\|def test_.*last_rows\|test_the_retro_proposes_pruning\|test_reference_names_test_times" tests/*.py
Exit: 0
Output:
    tests/test_factory_tune.py:523:def test_tune_notes_only_what_holds(tmp_path: Path, capsys) -> None:
    tests/test_factory_tune.py:557:def test_tune_copies_the_core_keys_figures_from_sdlc_tune(
    tests/test_factory_tune.py:617:def test_tune_s_core_part_is_null_with_why_when_sdlc_tune_can_t_be_read(
    tests/test_factory_tune.py:639:def test_tune_commit_names_the_factory_config_alone(tmp_path: Path, capsys, monkeypatch) -> None:
    tests/test_factory_tune.py:671:def test_tune_flags_go_with_commit(tmp_path: Path) -> None:
    tests/test_factory_tune.py:683:def test_tune_skill_writes_nothing_before_its_wait() -> None:
    tests/test_factory_tune.py:706:def test_tune_skill_points_to_setup_tune_for_the_core_keys() -> None:
    tests/test_retro.py:2455:def test_due_is_slow_or_drifted(tmp_path: Path) -> None:
    tests/test_retro.py:2508:def test_reference_names_test_times_and_its_format() -> None:
    tests/test_retro.py:2521:def test_nothing_but_retro_runs_test_times(tmp_path: Path, capsys, monkeypatch) -> None:
    tests/test_skills.py:1744:def test_tune_s_side_file_stays_short() -> None:
    tests/test_skills.py:3152:def test_the_retro_proposes_pruning_as_one_seed_and_edits_no_test() -> None:
    tests/test_tune.py:60:def test_tune_lists_every_key(tmp_path: Path, capsys) -> None:
    tests/test_tune.py:80:def test_tune_leaves_out_a_retired_key(tmp_path: Path, capsys, monkeypatch) -> None:
    tests/test_tune.py:87:def test_tune_refuses_a_config_that_wont_parse(tmp_path: Path, capsys) -> None:
    tests/test_tune.py:103:def test_tune_notes_and_guards(tmp_path: Path, capsys, monkeypatch) -> None:
    tests/test_tune.py:277:def test_tune_s_figures_are_the_retrospective_s(tmp_path: Path, capsys) -> None:
    tests/test_tune.py:380:def test_tune_reads_the_hand_gate(tmp_path: Path, capsys) -> None:
    tests/test_tune.py:515:def test_tune_runs_only_git_and_writes_nothing(tmp_path: Path, capsys, monkeypatch) -> None:
    tests/test_tune.py:552:def test_tune_reads_nothing_of_the_factory_s_own(tmp_path: Path, capsys) -> None:

### Call 11

Command:
    sed -n 2380,2620p tests/test_retro.py; sed -n 80,105p tests/test_tune.py
Exit: 0
Output:
    def test_tune_refuses_a_config_that_wont_parse(tmp_path: Path, capsys) -> None:
        """R1: with a config that won't parse nothing it says could be trusted: why, and exit 1."""
        root = _repo(tmp_path)
        _config(root, "[commands\n")
        assert _run(root) == 1
        out = json.loads(capsys.readouterr().out)
        assert list(out) == ["refusals"] and "config.toml won't parse" in out["refusals"][0], out


    GUARDS = {
        "commands.check", "commands.round_check", "commands.land_rest", "commands.build",
        "commands.build_when", "docs.review", "docs.policy", "docs.context", "docs.reviewed",
        "review.sensitive", "review.irreversible", "cases.scope", "cases.run",
    }  # fmt: skip


    def test_tune_notes_and_guards(tmp_path: Path, capsys, monkeypatch) -> None:
        """R10: `guards_review` is true for the keys that decide what a review or gate checks, and
        false for every other; a `note` is there in its two cases alone."""

### Call 12

Command:
    grep -n "^def retrospectives" -A40 scripts/sdlc.py | head -60; sed -n 3100,3125p scripts/retro.py; grep -n "^REPORTS\|^CASES_RUN" scripts/sdlc.py
Exit: 0
Output:
    def report_rel(today: date) -> str:
        """The report `retro-commit` writes for `today`, as a repo path."""
        return f"{sdlc.HOST_DIR}/{RETROS}/{today.isoformat()}.md"


    def insights_rel(today: date) -> str:
        """The insights draft the retro skill writes for `today` after its yes, which `retro-commit`
        renders into the report and removes, never commits (189 R6)."""
        return f"{sdlc.HOST_DIR}/{RETROS}/{today.isoformat()}.insights.md"


    def experience_rel(today: date) -> str:
        """The experience draft the retro skill writes for `today` after its yes, holding the person's
        rating answer verbatim, which `retro-commit` renders into the report and removes, never
        commits (190 R3, R5)."""
        return f"{sdlc.HOST_DIR}/{RETROS}/{today.isoformat()}.experience.md"

    6559:REPORTS = ".sdlc/reports"
    6560:CASES_RUN = "cases"  # a run's folder: `cases-<date>-<n>`

### Call 13

Command:
    grep -n "def test_skills_were_found\|^GATED\|^PREVIEW_NAMES\|^READS_CONFIG\|def test_idea_grants_explore_alone\|def test_instruct_writes_nothing_before_its_wait\|def test_the_retro_proposes_pruning\|def test_every_skill_says_where_it_runs\|_BUDGET\|budget" tests/test_skills.py | head -40; grep -rn "def test_instruct_writes_nothing_before_its_wait\|def test_every_skill_says_where_it_runs" tests/
Exit: 0
Output:
    124:READS_CONFIG = {
    244:def test_skills_were_found() -> None:
    262:    # Each is a budget or a gate, and letting the model trigger one on its own defeats the point
    330:PREVIEW_NAMES = {
    1454:def test_idea_grants_explore_alone() -> None:
    1738:def test_setup_s_skill_stays_under_its_budget() -> None:
    1899:def test_ship_s_skill_stays_under_its_budget() -> None:
    1901:    210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
    1912:FACTORY_BUDGETS = {"sdlc-factory:build": 31_800, "sdlc-factory:land": 33_000}
    1915:def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    1920:    for name, ceiling in FACTORY_BUDGETS.items():
    1926:ORIENTING_BUDGET = 6_000
    1927:BUILD_SKILL_BUDGET = 62_500
    1930:def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:
    1936:    assert orienting <= ORIENTING_BUDGET, f"orienting.md is {orienting} bytes"
    1939:    assert size <= BUILD_SKILL_BUDGET, f"the build skill's files are {size} bytes"
    3152:def test_the_retro_proposes_pruning_as_one_seed_and_edits_no_test() -> None:
    3787:def test_instruct_writes_nothing_before_its_wait() -> None:
    tests/test_skills.py:3787:def test_instruct_writes_nothing_before_its_wait() -> None:
    tests/test_surface.py:470:def test_every_skill_says_where_it_runs() -> None:

### Call 14

Command:
    sed -n 60,260p tests/test_skills.py; sed -n 325,380p tests/test_skills.py
Exit: 0
Output:
        "sdlc-factory:review": ["paths", "`why`"],
        "sdlc-factory:land": ["`land-check --asking`'s `preview`"],
        "sdlc-factory:decide": ["each answer"],
        "sdlc-factory:autopilot": ["`autopilot --preview`'s `shown`"],
        "sdlc-factory:instruct": ["the line exactly as it will be recorded"],
        "sdlc-factory:spike": ["`spike --question`'s `preview`"],
        "sdlc-factory:tune": ["diff"],
    }


    def test_every_gated_skill_names_its_preview() -> None:
        assert set(PREVIEW_NAMES) == GATED


    @pytest.mark.parametrize("name", sorted(GATED))
    def test_every_wait_names_its_preview(name: str) -> None:
        """210 R8, R9: the preview holds what that yes writes, named for the skill; where a script
        renders it, the skill asks the script's output as printed."""
        holds = _preview_holds(name)
        for word in PREVIEW_NAMES[name]:

### Call 15

Command:
    sed -n 260,325p tests/test_skills.py; sed -n 380,520p tests/test_skills.py
Exit: 0
Output:
        setup never offers a rule that runs it unasked."""
        skill = frontmatter.load(BY_ID["sdlc:review-pr"])
        before, after = re.split(r"(?m)^#+ .*WAIT.*$", skill.content, maxsplit=1)
        assert "--post" not in before and "sdlc.py review-pr --post <n> --key <key>" in after
        [(question, answers)] = GATE_QUESTION_RE.findall(_wait_section("sdlc:review-pr"))
        verdicts = [answer for _, answer in sdlc.pull_review.VERDICTS.values()]
        assert answers.split(" / ") == ["no", *verdicts]
        got = {"number": 12, "author": "alice", "login": "me", "auto_merge": False}
        asked = sdlc.pull_review._review_question(got, {})
        shown = f"{question} ({answers})"
        for said, value in (("<n>", "12"), ("<author>", "alice"), ("<login>", "me")):
            shown = shown.replace(said, value)
        assert shown == asked
        script = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py'
        assert set(skill["allowed-tools"]) == {
            "AskUserQuestion", "Agent", "Read", "Write", "Grep", "Glob",
            f"{script} config *)", f"{script} review-pr *)",
        }  # fmt: skip
        assert "review-pr" in sdlc.COMMANDS and "review-pr" not in sdlc.READ_ONLY
        assert not any("review-pr" in r for r in sdlc.ALLOW_RULES)

### Call 16

Command:
    sed -n 1440,1475p tests/test_skills.py; sed -n 1730,1750p tests/test_skills.py; sed -n 3140,3185p tests/test_skills.py; sed -n 3780,3810p tests/test_skills.py; sed -n 460,500p tests/test_surface.py; sed -n 4835,4870p scripts/retro.py
Exit: 0
Output:
        "sdlc:setup": "outside",
        "sdlc:status": "outside",
        "sdlc:triage": "outside",
        "sdlc:uninstall": "outside",
        "sdlc:update": "outside",
        "sdlc-factory:autopilot": "outside",
        "sdlc-factory:build": "supervised",
        "sdlc-factory:decide": "outside",
        "sdlc-factory:eval": "outside",
        "sdlc-factory:instruct": "outside",
        "sdlc-factory:land": "supervised",
        "sdlc-factory:review": "outside",
        # Before the change exists: what a spike costs is its row, carried into the change (584).
        "sdlc-factory:spike": "outside",
        "sdlc-factory:tune": "outside",
    }

    # A command's registration, read from a script's text: `@command("name"` or `@command(` with the
    # name on the next line. `factory.py` is never imported; the copy is pinned to both registries.
    COMMAND_RE = re.compile(r'@command\(\s*"([a-z][a-z0-9-]*)"')

### Call 17

Command:
    grep -n "pruning\|tests.due\|weighed for a split\|No test times\|^## \|retro.test_times\|\`tests\`" skills/retro/SKILL.md
Exit: 0
Output:
    38:## Step 0 — The counts (mechanical, no confirmation needed)
    174:  `deleted` and `by_kind` (`code`, `tests`, `docs`, told apart as `kinds` says: the conventions,
    177:  `tests` and `docs`; `lines` null with `gone` false is a binary or empty file, with `gone` true
    192:- `tests`: what the pruning pass reads. `times` comes from the host's `retro.test_times`
    195:  (`tests`, `skipped`, `untimed`), the total `seconds`, the `median`, the ten `slowest` (each with
    250:## Step 1 — Read what sets the lens
    274:## Step 2 — Five passes
    288:   that a coupled pair backs is weighed for a split; a `mixed` pair, a code file and its own test
    344:   Then the test suite. When `tests.due`, a pruning pass is one finding, and its disposition is
    349:   file for it: `tests` is the evidence. With `times.state` `failed`, say which command failed
    468:## Step 3 — Give each finding a disposition
    493:## Step 4 — Draft and show it
    521:## Step 5 — WAIT for explicit approval
    557:## Step 6 — Write and record it
    568:## Speed
    600:## Step 7 — Report and stop
    608:with: `No test times, so the pruning pass rests on history alone: set retro.test_times to run it
    620:## Out of scope
    629:- Editing or deleting a test: the pruning pass is a seed, and pruning is a later change.

### Call 18

Command:
    sed -n 185,205p skills/retro/SKILL.md; sed -n 280,295p skills/retro/SKILL.md; sed -n 340,356p skills/retro/SKILL.md; sed -n 598,631p skills/retro/SKILL.md; head -12 skills/retro/SKILL.md
Exit: 0
Output:
    - Editing the product doc's users, problem, measures, bets or Horizon: only its outcome lines.
    - Quoting evidence output into the direction doc, the product doc or `.sdlc/work/inbox.md`: findings
      are written in this skill's own words, and a line of evidence goes in only when the human
      approves that line at the WAIT. Evidence can hold what a host's users did. The same holds for
      `hosts`: its figures are cited in this skill's words, never a host named.
    - Editing or deleting a test: the pruning pass is a seed, and pruning is a later change.
    - Opening intents, cutting releases, and pushing: the script alone pushes, and only a proposed
      retrospective's own branch.
    ---
    name: retro
    description: Run a retrospective, the outermost loop — look across every change and release since the last one, from counts the script gathers, and make five passes (cost, architecture, process, product, direction). The product pass, when t
    argument-hint: "[an area to focus on]"
    allowed-tools:
      - AskUserQuestion
      - Read
      - Write
      - Edit
      - Agent
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro *)'

### Call 19

Command:
    cat plugins/factory/skills/spike/SKILL.md | head -120; wc -c plugins/factory/skills/spike/SKILL.md skills/*/SKILL.md
Exit: 0
Output:
        8714 plugins/factory/skills/spike/SKILL.md
       19293 skills/bug/SKILL.md
       18825 skills/close/SKILL.md
        2283 skills/dashboard/SKILL.md
        9043 skills/drop/SKILL.md
        6456 skills/health/SKILL.md
       18628 skills/idea/SKILL.md
       27472 skills/intent/SKILL.md
        8312 skills/publish/SKILL.md
       13680 skills/release/SKILL.md
       47913 skills/retro/SKILL.md
        8694 skills/review-pr/SKILL.md
       10545 skills/setup/SKILL.md
       33211 skills/ship/SKILL.md
       10723 skills/spec/SKILL.md
       18603 skills/status/SKILL.md
       14739 skills/triage/SKILL.md
        5672 skills/uninstall/SKILL.md
        5165 skills/update/SKILL.md
      287971 total

### Call 20

Command:
    sed -n 120,175p plugins/factory/skills/spike/SKILL.md; cat skills/uninstall/SKILL.md | sed -n '/WAIT/,/^## Step [0-9]* —/p' | head -40
Exit: 0
Stages: 0 0 0
Output:
    - Committing, pushing, or keeping the checkout: it is thrown away.
    - Editing the register, or the notes beyond the one section the end appends.
    ## Step 2 — WAIT for explicit approval

    Ask literally, listing every path:

    > `Remove these files and edits: <paths>? (yes / no)`

    Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order, labelled as written, `header` the skill's name, and every path in `remove`
    and every edit in `edit` as the `preview` of each yes option. A preview past 40 lines keeps its
    approving part and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no
    file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
    dismissed, empty, timed out or refused is a no. If the tool is unavailable or refused, ask the same
    text, answers in parentheses, right after what the preview holds, and stop.

    **Remove nothing until the human says yes.** Approval is for this list only: run `--check` again
    first if anything in the repo changed since Step 0.

    ## Step 3 — Remove

### Call 21

Command:
    grep -n "trunk_refusal(home, cfg\[\"git\"\]\[\"base\"\]\|trunk_refusal(home, trunk, \|base_source\|def load_config" scripts/sdlc.py | head; grep -n "^def command\|^def arg\b\|^def arg(" -A12 scripts/sdlc.py | head -40; grep -n "nargs" scripts/sdlc.py | head -5
Exit: 0
Stages: 0 0
Output:
    106-
    107-
    108:def command(name: str, about: str, *specs: tuple):
    109-    """Register the decorated adapter as command `name`, with its help line and its arguments in
    110-    the order its parser takes them. A name registered twice is refused as the script loads."""
    111-
    112-    def register(run):
    113-        if name in COMMANDS:
    114-            raise ValueError(f"command {name!r} is registered twice")
    115-        COMMANDS[name] = Command(run, about, specs)
    116-        return run
    117-
    118-    return register
    119-
    120-
    4262:    arg("id", nargs="?", help="the change, e.g. 023 (default: this checkout's)"),
    4318:    arg("field", nargs="*", help="milestone, project, assignees (default: all on)"),
    4450:    arg("--touching", nargs="*", help="only those these paths touch"),
    4580:    arg("group", nargs="+", help='one group each: "<id> … as <slug> tier <n>"'),
    4613:    arg("--touching", nargs="*", help="only those these paths touch"),

### Call 22

Command:
    ls tests/ | head -80; grep -n "^def _junit\|^def _report\|retros/\|Retrospective 20" tests/test_retro.py | head -20
Exit: 0
Stages: 0 0
Output:
    test_metrics.py
    test_modules.py
    1025:    assert _git(root, "log", "-1", "--format=%s") == "Retrospective 2026-10-24"
    1028:        ".sdlc/DIRECTION.md", ".sdlc/retros/2026-10-24.md", ".sdlc/work/inbox.md",
    1164:    assert held[0] == "in" and held[-1] == "Retrospective 2026-10-24", held
    1174:    assert _git(root, "log", "-1", "--format=%s") == "Retrospective 2026-10-24"
    1177:        ".sdlc/retros/2026-10-24.md",
    1205:    assert refusals == [".sdlc/retros/2026-10-24.md already exists: retro-commit writes the "
    1444:    assert _git(root, "log", "-1", "--format=%s") == "Retrospective 2026-10-24"
    1577:    _git(root, "commit", "-q", "-m", "Retrospective 2026-10-10")
    2301:def _junit(path: Path, seconds: list[float | None], skipped: int = 0) -> Path:
    2848:        ".sdlc/DIRECTION.md", ".sdlc/PRODUCT.md", ".sdlc/retros/2026-10-24.md",
    3052:    assert out["report"] == ".sdlc/retros/2026-10-24.md"
    4182:    _git(root, "commit", "-q", "-m", "Retrospective 2026-10-11")
    7247:def _report(root: Path) -> str:
    7912:    _git(root, "commit", "-q", "-m", "Retrospective 2026-10-12")
    7962:    for needed in ("`experience`", "1 to 4", "`.sdlc/retros/<date>.experience.md`",
    8060:    _git(root, "commit", "-q", "-m", "Retrospective 2026-10-24")
    9693:    h.git(root, "commit", "-q", "--allow-empty", "-m", "Retrospective 2026-11-05", *said,
    9826:    h.git(root, "commit", "-q", "-m", "Retrospective 2026-11-01", when="2026-11-01")

### Call 23

Command:
    tail -30 tests/test_retro.py; grep -n "def test_.*report_rows\|def test_.*junit_files" tests/test_indicators.py | head
Exit: 0
Stages: 0 0
Output:
        writes = [c for c in calls if c[:2] in (["issue", "create"], ["issue", "edit"],
                  ["issue", "comment"], ["issue", "close"]) or "--method" in c]  # fmt: skip
        assert writes == []
        assert all(n == 1 for n in Counter(map(tuple, calls)).values()), calls
        assert sum(c[0] == "api" and "/comments" in " ".join(c) for c in calls) == 1, calls
        report = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
        assert "zq-member-login" not in json.dumps(out, default=str)
        assert "zq-member-login" not in report


    def test_a_groom_commit_is_the_plugins() -> None:
        """591 R15: a register commit with a `Groom register` part, the groom's alone included, is one
        the plugin makes, so retro never counts it as a workaround; a hand commit naming it isn't."""
        commands = sdlc.retro._commands_commit
        assert commands(sdlc.GROOM_SUBJECT)
        assert commands(f"Retire 2026-10-02-1; Update 2026-10-01-1; {sdlc.GROOM_SUBJECT}")
        assert not commands("Groom register by hand")
        assert not commands(f"Fix a typo; {sdlc.GROOM_SUBJECT}")
    402:def test_junit_files_sums_each_file_and_never_turns_a_classname_into_a_path() -> None:
    697:def test_report_rows_reads_any_table_by_its_header_and_key_columns() -> None:

### Call 24

Command:
    cat >> tests/test_retro.py <<'EOF'


    # ---------------------------------------------------------------- the survey's reading list (676)


    def _survey_report(
        root: Path,
        day: str,
        rows: tuple[tuple[str, str, float], ...] = (),
        files: tuple[tuple[str, float, float], ...] = (),
    ) -> None:
        """A retrospective's report committed as `retro-commit` leaves one: indicator `rows` (name,
        unit, value) and a Tests table holding `files` (file, seconds, share)."""
        lines = [f"# Retrospective {day}", ""]
        if rows:
            lines += [sdlc.retro.indicators.HEADER, "|---|---|---|---|---|"]
            lines += [f"| {name} | {unit} | {value} | — | — |" for name, unit, value in rows]
            lines.append("")
        if files:
            lines += ["| " + " | ".join(sdlc.retro.TESTS_HEAD) + " |", "|---|---|---|---|"]
            lines += ["| Cases | 100 | — | — |", "| Seconds | 200 | — | — |"]
            for name, seconds, share in files:
                lines += [f"| Seconds: {name} | {seconds} | — | — |", f"| Share: {name} | {share} | — | — |"]
            lines.append("")
        path = root / ".sdlc" / "retros" / f"{day}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(lines), encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"Retrospective {day}")


    def _survey(root: Path, **kwargs) -> dict:
        cfg = sdlc.load_config(root)[0]
        return sdlc.retro.survey(root, cfg, today=date(2026, 10, 24), **kwargs)


    def _code(root: Path) -> None:
        """Four code files and their tests on the base branch: `src/b.py` and `src/c.py` changed
        together three times, and `tests/test_b.py` loads `src/b.py`."""
        _close(root, "001-reopen-drafts", files=("src/a.py", "src/d.py", "lib/x.py"),
               texts={"tests/test_b.py": "# checks src/b.py\n", "tests/test_a.py": "# a\n",
                      "tests/test_c.py": "# c\n", "tests/sub/test_d.py": "# d\n"})  # fmt: skip
        for n, slug in enumerate(("draft-titles", "draft-sync", "keep-one-draft"), 2):
            _close(root, f"00{n}-{slug}", files=("src/b.py", "src/c.py"))


    def test_survey_reads_the_last_committed_report_and_its_age(tmp_path: Path) -> None:
        """R1: the rows are the newest retrospective's report as committed, never an older one's or
        the working tree's, with its date and its age in days; null with no report."""
        root = _repo(tmp_path)
        _code(root)
        assert _survey(root, unit="lines")["report"] is None
        _survey_report(root, "2026-10-10", rows=(("src/a.py::older", "lines", 99),))
        _survey_report(root, "2026-10-20", rows=(("src/b.py::save", "lines", 10),))
        out = _survey(root, unit="lines")
        assert out["report"] == {"date": "2026-10-20", "age": 4, "path": ".sdlc/retros/2026-10-20.md"}
        assert [u["name"] for u in out["code"]] == ["src/b.py::save"]
        path = root / ".sdlc" / "retros" / "2026-10-20.md"
        path.write_text(path.read_text(encoding="utf-8") + "| src/a.py::edited | lines | 500 | — | — |\n",
                        encoding="utf-8")  # fmt: skip
        assert _survey(root, unit="lines") == out


    def test_survey_ranks_test_files_by_the_reports_seconds(tmp_path: Path) -> None:
        """R2: the Tests table's files by `Seconds:`, at most `--tests`, each with its seconds, share
        and the code it loads; a classname stays, with `path` false."""
        root = _repo(tmp_path)
        _code(root)
        files = (("tests/test_a.py", 10, 0.05), ("tests/test_b.py", 50, 0.25),
                 ("Drafts.Saving", 40, 0.2), ("tests/test_c.py", 30, 0.15))  # fmt: skip
        _survey_report(root, "2026-10-20", files=files)
        out = _survey(root)
        assert out["tests"] == [
            {"file": "tests/test_b.py", "seconds": 50, "share": 0.25, "path": True,
             "loads": ["src/b.py"]},
            {"file": "Drafts.Saving", "seconds": 40, "share": 0.2, "path": False, "loads": []},
            {"file": "tests/test_c.py", "seconds": 30, "share": 0.15, "path": True, "loads": []},
        ]  # fmt: skip
        assert out["cost"]["tests"] == "rows"
        assert [t["file"] for t in _survey(root, tests=4)["tests"]][-1] == "tests/test_a.py"


    def test_survey_falls_back_to_drifted_tests_with_cost_unmeasured(tmp_path: Path) -> None:
        """R2: with no Tests table the clusters are the drifted tests, and the cost of tests is said
        to be unmeasured, naming `retro.test_times`."""
        root = _repo(tmp_path)
        _drifting(root)
        out = _survey(root)
        assert [(t["file"], t["path"], t["loads"]) for t in out["tests"]] == [
            ("tests/test_drafts.py", True, ["src/drafts.py"])
        ]
        assert out["tests"][0]["later"] == 3
        assert out["drifted"] == [{k: v for k, v in out["tests"][0].items() if k not in ("path", "loads")}]
        assert out["cost"]["tests"] != "rows" and "retro.test_times" in out["cost"]["tests"]
        assert "unmeasured" in out["cost"]["tests"]


    def test_survey_ranks_code_units_only_by_a_named_unit(tmp_path: Path) -> None:
        """R3: units rank by the value under the unit `--unit` names, at most `--code`, each joined by
        path with its changes, lines, co-changed files and the clusters that load it; with no unit
        named, or one with no rows, `code` is empty and `units` counts each unit's rows."""
        root = _repo(tmp_path)
        _code(root)
        rows = (("src/a.py::f", "lines", 100), ("src/b.py::g", "lines", 300),
                ("src/c.py::h", "lines", 200), ("src/d.py::i", "lines", 50),
                ("src/a.py::f", "commits", 9))  # fmt: skip
        _survey_report(root, "2026-10-20", rows=rows, files=(("tests/test_b.py", 50, 0.25),))
        out = _survey(root)
        assert (out["code"], out["ranked_by"]) == ([], None)
        assert out["units"] == [{"unit": "commits", "rows": 1}, {"unit": "lines", "rows": 4}]
        assert out["cost"]["code"] != "rows" and "retro.indicators" in out["cost"]["code"]
        out = _survey(root, unit="lines")
        assert out["ranked_by"] == "lines" and out["cost"]["code"] == "rows"
        assert [u["name"] for u in out["code"]] == ["src/b.py::g", "src/c.py::h", "src/a.py::f"]
        b = out["code"][0]
        assert {k: b[k] for k in ("path", "symbol", "unit", "value", "changes", "lines_changed",
                                  "lines", "co_change", "paid_by")} == {  # fmt: skip
            "path": "src/b.py", "symbol": "g", "unit": "lines", "value": 300, "changes": 3,
            "lines_changed": 3, "lines": 3, "co_change": ["src/c.py"], "paid_by": ["tests/test_b.py"],
        }  # fmt: skip
        assert out["code"][2]["paid_by"] == [] and out["code"][2]["changes"] == 1
        assert len(_survey(root, unit="lines", code=4)["code"]) == 4
        out = _survey(root, unit="seconds")
        assert out["code"] == [] and out["ranked_by"] is None and "seconds" in out["cost"]["code"]
        assert "retro.indicators" in out["cost"]["code"]


    def test_survey_keeps_rows_naming_no_unit_apart(tmp_path: Path) -> None:
        """R3: a directory, a label, a whole file, or a symbol in a test or a doc is never a unit."""
        root = _repo(tmp_path)
        _code(root)
        rows = (("src/", "lines", 5), ("total", "lines", 9), ("src/a.py", "lines", 50),
                ("tests/test_a.py::t", "lines", 7), ("README.md::top", "lines", 3),
                ("src/a.py::f", "lines", 1))  # fmt: skip
        _survey_report(root, "2026-10-20", rows=rows)
        out = _survey(root, unit="lines")
        assert [u["name"] for u in out["code"]] == ["src/a.py::f"]
        assert sorted(o["name"] for o in out["other"]) == sorted(n for n, _, _ in rows[:-1])
        assert out["units"] == [{"unit": "lines", "rows": 1}]


    def test_survey_lists_a_gone_unit_as_unread(tmp_path: Path) -> None:
        """R3: a unit whose path the base branch no longer holds is unread, with why, never read."""
        root = _repo(tmp_path)
        _code(root)
        _survey_report(root, "2026-10-20", rows=(("src/gone.py::f", "lines", 500),
                                                 ("src/a.py::f", "lines", 1)))  # fmt: skip
        out = _survey(root, unit="lines")
        assert [u["name"] for u in out["code"]] == ["src/a.py::f"]
        [gone] = out["unread"]
        assert (gone["name"], gone["unit"]) == ("src/gone.py::f", "lines")
        assert "src/gone.py" in gone["why"] and "base branch" in gone["why"]


    def test_survey_narrows_by_paths_and_counts_its_runs(tmp_path: Path) -> None:
        """R4: `--paths` keeps the clusters and units under them, before the count is cut; `runs` is
        a reader and a checker for each cluster, each unit and the harness, read when a cluster is."""
        root = _repo(tmp_path)
        _code(root)
        files = (("tests/test_a.py", 50, 0.25), ("tests/test_b.py", 40, 0.2),
                 ("tests/test_c.py", 30, 0.15), ("tests/sub/test_d.py", 10, 0.05))  # fmt: skip
        rows = (("src/a.py::f", "lines", 100), ("src/b.py::g", "lines", 90),
                ("src/c.py::h", "lines", 80), ("lib/x.py::y", "lines", 10))  # fmt: skip
        _survey_report(root, "2026-10-20", rows=rows, files=files)
        out = _survey(root, unit="lines")
        assert (len(out["tests"]), len(out["code"]), out["harness"], out["runs"]) == (3, 3, True, 14)
        out = _survey(root, unit="lines", paths=["tests/sub/", "lib/"])
        assert [t["file"] for t in out["tests"]] == ["tests/sub/test_d.py"]
        assert [u["name"] for u in out["code"]] == ["lib/x.py::y"]
        assert (out["harness"], out["runs"]) == (True, 6)
        out = _survey(root, unit="lines", paths=["lib/*"])
        assert (out["tests"], out["harness"], out["runs"]) == ([], False, 2)


    def test_survey_words_its_question_and_preview(tmp_path: Path) -> None:
        """R5: the script words the question (each cluster, the harness, each unit and its unit, the
        runs) and the preview (every cluster and unit, unread, cost and the report's age), which stays
        under 40 lines however many it reads."""
        root = _repo(tmp_path)
        _code(root)
        files = tuple((f"tests/test_{n}.py", 50 - n, 0.01) for n in range(12))
        rows = tuple((f"src/a.py::f{n}", "lines", 100 - n) for n in range(12))
        _survey_report(root, "2026-10-20", rows=(*rows, ("src/gone.py::f", "lines", 1)), files=files)
        out = _survey(root, unit="lines")
        question = out["question"]
        for word in ("tests/test_0.py", "tests/test_2.py", "the test harness", "src/a.py::f0",
                     "src/a.py::f2", "by lines", "at most 14 agent runs"):  # fmt: skip
            assert word in question, word
        assert question.endswith("? (yes / change the scope / no)"), question
        assert out["why"] is None
        preview = out["preview"]
        for word in ("tests/test_0.py", "49", "src/a.py::f0", "100 lines", "src/gone.py::f",
                     "2026-10-20", "4 days", out["cost"]["tests"]):  # fmt: skip
            assert word in preview, word
        big = _survey(root, unit="lines", tests=12, code=12)
        assert len(big["preview"].splitlines()) <= 40, big["preview"]
        assert "tests/test_11.py" in big["preview"] and "src/a.py::f11" in big["preview"]


    def test_survey_with_nothing_to_read_asks_nothing(tmp_path: Path) -> None:
        """R5: no cluster and no unit, or no base branch, is no question, and `why` says why."""
        root = _repo(tmp_path)
        out = _survey(root)
        assert out["question"] is None and "nothing to read" in out["why"]
        cfg = sdlc.load_config(root)[0]
        cfg["git"]["base"] = None
        out = sdlc.retro.survey(root, cfg, today=date(2026, 10, 24))
        assert out["question"] is None
        assert out["why"] == sdlc.trunk_refusal(root, None, cfg["git"]["base_source"])


    def test_survey_refuses_a_config_that_wont_parse(tmp_path: Path, capsys) -> None:
        """R7: with a config that won't parse nothing it says could be trusted: why, and exit 1."""
        root = _repo(tmp_path)
        _config(root, "[retro\n")
        assert sdlc.retro.cmd_survey(root) == 1
        out = json.loads(capsys.readouterr().out)
        assert list(out) == ["refusals"] and "config.toml won't parse" in out["refusals"][0], out


    def _tree(path: Path) -> dict[str, bytes]:
        return {p.relative_to(path).as_posix(): p.read_bytes() for p in path.rglob("*") if p.is_file()}


    def test_survey_writes_nothing(tmp_path: Path, capsys, monkeypatch) -> None:
        """R6: no host command runs, nothing reaches `_evidence()` or the passes that run one, and the
        checkout and the git common dir are as they were."""
        root = _repo(tmp_path)
        _code(root)
        _config(root, '[retro]\nevidence = ["touch ran-evidence"]\nindicators = ["touch ran-rows"]\n'
                      'test_times = ["touch ran-times"]\n')  # fmt: skip
        _survey_report(root, "2026-10-20", rows=(("src/a.py::f", "lines", 1),),
                       files=(("tests/test_b.py", 50, 0.25),))  # fmt: skip
        for name in ("_evidence", "_times", "_tests", "_architecture"):
            monkeypatch.setattr(sdlc.retro, name, lambda *a, _n=name, **k: pytest.fail(f"{_n} ran"))
        before = (_tree(root), _state(root))
        assert sdlc.retro.cmd_survey(root, unit="lines") == 0
        out = json.loads(capsys.readouterr().out)
        assert out["question"] and out["code"]
        assert (_tree(root), _state(root)) == before
        assert not any((root / f).exists() for f in ("ran-evidence", "ran-rows", "ran-times"))


    def test_survey_report_gives_a_fresh_ignored_path(tmp_path: Path, capsys) -> None:
        """R8: a path under `.sdlc/reports/`, made ignoring itself, with a number no file there has,
        and no report written."""
        root = _repo(tmp_path)
        assert sdlc.retro.cmd_survey_report(root) == 0
        first = json.loads(capsys.readouterr().out)["report"]
        assert first == f".sdlc/reports/survey-{date.today().isoformat()}-1.md"
        assert not (root / first).exists()
        assert (root / ".sdlc" / "reports" / ".gitignore").read_text(encoding="utf-8") == "*\n"
        (root / first).write_text("# Survey\n", encoding="utf-8")
        assert _git(root, "status", "--porcelain") == ""
        assert sdlc.retro.cmd_survey_report(root) == 0
        assert json.loads(capsys.readouterr().out)["report"] == first.replace("-1.md", "-2.md")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    t = p.read_text()
    old = '''    """R2: `vet`, `status`, `config`, `readiness` and `retro --report` never run it."""
        root = _repo(tmp_path)
        _config(root, '[retro]\\ntest_times = ["touch ran-times"]\\n')
        monkeypatch.chdir(root)
        for argv in (["vet"], ["status"], ["config"], ["readiness"], ["retro", "--report"]):'''
    new = '''    """R2: `vet`, `status`, `config`, `readiness`, `retro --report` and `survey` (676 R6) never
        run it."""
        root = _repo(tmp_path)
        _config(root, '[retro]\\ntest_times = ["touch ran-times"]\\n')
        monkeypatch.chdir(root)
        for argv in (["vet"], ["status"], ["config"], ["readiness"], ["retro", "--report"],
                     ["survey"]):  # fmt: skip'''
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    grep -n "line-length" pyproject.toml
Exit: 0
Output:
    28:line-length = 100

### Call 26

Command:
    echo $SDLC_CPUS; uv run --group dev pytest -q tests/test_retro.py -k "survey or nothing_but_retro" -n 4 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
    ----------------------------- Captured stderr call -----------------------------
    usage: sdlc.py [-h]
                   {status,new,checkout,vet,ship,next,undone,bugs,entries,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,deployed,p
                   ...
    sdlc.py: error: argument cmd: invalid choice: 'survey' (choose from status, new, checkout, vet, ship, next, undone, bugs, entries, inbox-commit, intake, closes, preflight, mark-triaged, needs-info, next-entry, nits, groups, checks, findings
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_survey_falls_back_to_drifted_tests_with_cost_unmeasured
    FAILED tests/test_retro.py::test_survey_reads_the_last_committed_report_and_its_age
    FAILED tests/test_retro.py::test_survey_keeps_rows_naming_no_unit_apart - Att...
    FAILED tests/test_retro.py::test_survey_ranks_code_units_only_by_a_named_unit
    FAILED tests/test_retro.py::test_survey_ranks_test_files_by_the_reports_seconds
    FAILED tests/test_retro.py::test_survey_lists_a_gone_unit_as_unread - Attribu...
    FAILED tests/test_retro.py::test_survey_with_nothing_to_read_asks_nothing - A...
    FAILED tests/test_retro.py::test_survey_report_gives_a_fresh_ignored_path - A...
    FAILED tests/test_retro.py::test_survey_narrows_by_paths_and_counts_its_runs
    FAILED tests/test_retro.py::test_survey_words_its_question_and_preview - Attr...
    FAILED tests/test_retro.py::test_survey_refuses_a_config_that_wont_parse - At...
    FAILED tests/test_retro.py::test_survey_writes_nothing - AttributeError: modu...
    FAILED tests/test_retro.py::test_nothing_but_retro_runs_test_times - SystemEx...
    13 failed, 1 passed in 2.72s

### Call 27

Command:
    sed -n 1,52p scripts/retro.py | grep -n "import"; grep -n "^def _git(" -A16 scripts/sdlc.py; sed -n 665,690p scripts/indicators.py; sed -n 1,56p scripts/indicators.py | head -60
Exit: 0
Stages: 0 0
Output:
    A comment is told by line alone, the same for every host: an added line whose stripped text starts
    with its file's line-comment marker (`COMMENT_MARKERS`, by suffix). No parser: a docstring or block
    comment is code here, and a line inside a string that starts with the marker is a comment. Prose
    (`PROSE_SUFFIXES`) is never counted, and a suffix with no marker is counted as `unknown_lines`,
    never guessed at.
    """

    from __future__ import annotations

    import itertools
    import json
    import math
    import re
    import xml.etree.ElementTree as ET
    from collections import Counter
    from collections.abc import Callable
    from datetime import date
    from fnmatch import fnmatchcase
    from pathlib import PurePosixPath
    from statistics import median

### Call 28

Command:
    sed -n 1,30p tests/test_indicators.py | grep -n "import\|^ind\|= _load\|def _load" ; sed -n 697,712p tests/test_indicators.py
Exit: 0
Output:
    8:import importlib.util
    9:import re
    10:from pathlib import Path
    12:import pytest
    18:_spec = importlib.util.spec_from_file_location("sdlc_indicators_test", SOURCE)
    19:indicators = importlib.util.module_from_spec(_spec)
    def test_report_rows_reads_any_table_by_its_header_and_key_columns() -> None:
        """184 R7: one parser reads the indicator table and the scorecard's, each by its own header,
        keyed by the columns named and reading the column asked for."""
        head = ("Pillar", "Role", "Figure", "Unit", "Value", "n", "Trend")
        text = (
            "| Pillar | Role | Figure | Unit | Value | n | Trend |\n|---|---|---|---|---|---|---|\n"
            "| Speed | headline | Median lead time, factory | minutes | 76 | 6 | unknown |\n"
            "| Cost | headline | Median dollars | USD | — | 0 | unknown |\n\n" + TABLE
        )
        assert indicators.report_rows(text, head, keys=(0, 2), value=4) == {
            ("Speed", "Median lead time, factory"): 76, ("Cost", "Median dollars"): None,
        }  # fmt: skip
        assert indicators.report_rows(text, head, keys=(0, 2), value=5)[("Cost", "Median dollars")] == 0
        assert indicators.report_rows(text) == indicators.report_rows(TABLE)

### Call 29

Command:
    cat >> tests/test_indicators.py <<'EOF'


    @pytest.mark.portable
    def test_code_unit_splits_a_name_at_its_first_double_colon() -> None:
        """676 R3: `<path>::<symbol>` is a code unit, its symbol whatever follows the first `::`; a
        name with no path or no symbol on either side is none."""
        assert indicators.code_unit("src/drafts.py::save") == ("src/drafts.py", "save")
        assert indicators.code_unit("src/drafts.py::Drafts::save") == ("src/drafts.py", "Drafts::save")
        for name in ("total", "src/", "src/drafts.py", "::save", "src/drafts.py::", " :: "):
            assert indicators.code_unit(name) is None, name
    EOF
    uv run --group dev pytest -q tests/test_indicators.py -k code_unit 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_indicators.py::test_code_unit_splits_a_name_at_its_first_double_colon
    1 failed, 100 deselected in 0.04s

### Call 30

Command:
    grep -n "requires-python\|target-version" pyproject.toml scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    pyproject.toml:7:requires-python = ">=3.11"
    pyproject.toml:29:target-version = "py311"
    scripts/sdlc.py:3:# requires-python = ">=3.11"
    scripts/sdlc.py:10169:# or Python's `__version__ = "1.2.0"`. Not `target-version = ...` or `my__version__ = ...`: the

### Call 31

Command:
    uv run --group dev pytest -q tests/test_retro.py tests/test_indicators.py -k "survey or nothing_but_retro or code_unit" 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
    ...............                                                          [100%]
    15 passed, 571 deselected in 4.95s

### Call 32

Command:
    git status --short > /tmp/676-before.txt; time (uv run --quiet --script scripts/sdlc.py survey > /tmp/676-survey.json); python3 -c "
    import json; o=json.load(open('/tmp/676-survey.json'))
    print(o['report'], o['cost'], o['units'], o['ranked_by'], len(o['other']), [t['file'] for t in o['tests']], o['runs'])
    print(o['question']); print(o['preview'])"; git status --short | diff /tmp/676-before.txt - && echo unchanged
Exit: 0
Output:
    ( uv run --quiet --script scripts/sdlc.py survey > /tmp/676-survey.json; )  1.60s user 0.49s system 87% cpu 2.384 total
    {'date': '2026-12-24', 'age': 6, 'path': '.sdlc/retros/2026-12-24.md'} {'tests': 'unmeasured: the last report holds no Tests table, so the test files are the drifted ones; set retro.test_times to time them', 'code': 'unmeasured: no unit nam
    Survey 3 test files (tests/test_defaults.py, tests/test_train_lifecycle.py, tests/test_run_records.py) and the test harness, at most 8 agent runs? (yes / change the scope / no)
    Report: .sdlc/retros/2026-12-24.md, 2026-12-24, 6 days old
    Test files, drifted:
    - tests/test_defaults.py: drifted since 652-checks-written-to-run-unattended, in 11 later changes; loads plugins/factory/scripts/factory.py, scripts/sdlc.py
    - tests/test_train_lifecycle.py: drifted since 651-reviews-run-where-they-catch, in 8 later changes; loads check.sh, plugins/factory/scripts/factory.py, plugins/factory/scripts/landing.py, plugins/factory/scripts/patch_round.py, plugins/fac
    - tests/test_run_records.py: drifted since 648-checks-and-skips-read-what-they-say, in 7 later changes; loads check.sh, plugins/factory/scripts/factory.py, scripts/board.py, scripts/sdlc.py
    The test harness: the shared setup these files use, one reader
    Cost of the tests: unmeasured: the last report holds no Tests table, so the test files are the drifted ones; set retro.test_times to time them
    Cost of the code: unmeasured: no unit named; rank by one of `units` with --unit, as retro.indicators gives them
    At most 8 agent runs: a reader and a checker for each test file, the harness and each code unit
    unchanged

### Call 33

Command:
    time (uv run --quiet --script scripts/sdlc.py survey --unit lines > /tmp/676-survey.json); python3 -c "
    import json; o=json.load(open('/tmp/676-survey.json'))
    print(o['question']); print(o['preview']); print(o['other'][:3], o['unread'][:3])"
Exit: 0
Output:
    ( uv run --quiet --script scripts/sdlc.py survey --unit lines > ; )  1.59s user 0.48s system 98% cpu 2.091 total
    Survey 3 test files (tests/test_defaults.py, tests/test_train_lifecycle.py, tests/test_run_records.py) and the test harness, 3 code units by lines (plugins/factory/scripts/factory.py::cmd_agent, plugins/factory/scripts/factory.py::_task_pro
    Report: .sdlc/retros/2026-12-24.md, 2026-12-24, 6 days old
    Test files, drifted:
    - tests/test_defaults.py: drifted since 652-checks-written-to-run-unattended, in 11 later changes; loads plugins/factory/scripts/factory.py, scripts/sdlc.py
    - tests/test_train_lifecycle.py: drifted since 651-reviews-run-where-they-catch, in 8 later changes; loads check.sh, plugins/factory/scripts/factory.py, plugins/factory/scripts/landing.py, plugins/factory/scripts/patch_round.py, plugins/fac
    - tests/test_run_records.py: drifted since 648-checks-and-skips-read-what-they-say, in 7 later changes; loads check.sh, plugins/factory/scripts/factory.py, scripts/board.py, scripts/sdlc.py
    The test harness: the shared setup these files use, one reader
    Code units, by lines:
    - plugins/factory/scripts/factory.py::cmd_agent: 386 lines; 9 changes, 793 lines changed; 17032 lines in its file; changes with: docs/REFERENCE.md, plugins/factory/README.md, plugins/factory/skills/build/SKILL.md, scripts/run_records.py, te
    - plugins/factory/scripts/factory.py::_task_prompt: 303 lines; 9 changes, 793 lines changed; 17032 lines in its file; changes with: docs/REFERENCE.md, plugins/factory/README.md, plugins/factory/skills/build/SKILL.md, scripts/run_records.py,
    - plugins/factory/scripts/run_state.py::loop_state: 292 lines; 2 changes, 51 lines changed; 809 lines in its file; changes with: none; paid by: none
    Cost of the tests: unmeasured: the last report holds no Tests table, so the test files are the drifted ones; set retro.test_times to time them
    Cost of the code: the report's rows
    At most 14 agent runs: a reader and a checker for each test file, the harness and each code unit
    [{'name': 'plugins/factory/scripts/autopilot.py', 'unit': 'comment density', 'value': 0.179}, {'name': 'plugins/factory/scripts/autopilot.py', 'unit': 'narration share', 'value': 0.044}, {'name': 'plugins/factory/scripts/evidence.py', 'unit

### Call 34

Command:
    grep -n "@pytest.mark.parametrize(\"skill\", SKILLS\|@pytest.mark.parametrize(\"name\", sorted(BY_ID\|parametrize(\"skill\"\|def test_.*READS_CONFIG\|READS_CONFIG\[" tests/test_skills.py | head -40
Exit: 0
Stages: 0 0
Output:
    256:@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    537:@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    561:    for key in READS_CONFIG[name]:
    1094:@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    1595:@pytest.mark.parametrize("name", sorted(BY_ID))
    1699:@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    1715:@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    1825:@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    1831:@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    1839:@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    1863:@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    2648:@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    2665:@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    2680:@pytest.mark.parametrize("skill", SKILLS, ids=_id)

### Call 35

Command:
    for l in 537 1094 1595 1699 1715 1825 1831 1839 1863 2648 2665 2680; do sed -n "$((l+1)),$((l+22))p" tests/test_skills.py | sed '/^$/q'; echo ----; done
Exit: 0
Output:
            granted = [r for r in _bash_rules(skill) if _rule_regex(r).match(run)]
            assert not granted, f"{_id(skill)} would run `{cmd}` without a prompt"
        assert "run-cases" not in sdlc.READ_ONLY
        assert not any("run-cases" in r for r in sdlc.ALLOW_RULES)

    ----
    def test_no_skill_or_gate_runs_harness(skill: Path) -> None:
        """431 R8: no skill's rule runs `sdlc.py harness`, bare or with its paid `--probe`; it is in
        neither `READ_ONLY` nor `ALLOW_RULES`, and neither `check.sh` nor CI names it."""
        root = '"${CLAUDE_PLUGIN_ROOT}"/scripts'
        for cmd in (f"{root}/sdlc.py harness", f"{root}/sdlc.py harness --probe"):
            run = f"uv run --quiet --script {cmd}"
            granted = [r for r in _bash_rules(skill) if _rule_regex(r).match(run)]
            assert not granted, f"{_id(skill)} would run `{cmd}` without a prompt"
        assert "harness" in sdlc.COMMANDS and "harness" not in sdlc.READ_ONLY
        assert not any(" harness" in r for r in sdlc.ALLOW_RULES)
        gates = [ROOT / "check.sh", *sorted((ROOT / ".github" / "workflows").glob("*"))]
        assert [p.name for p in gates if "harness" in p.read_text(encoding="utf-8")] == []

    ----

### Call 36

Command:
    sed -n 545,575p tests/test_skills.py; cat skills/health/SKILL.md | head -60
Exit: 0
Stages: 0 0
Output:
    If `commands.scan` is set, run it from the repo root and note its exit code. That's the input.
    **The skill names the setting, not the scans** — which scans exist is the repo's business, so
    adding one is an edit to the repo rather than a rewrite of this prose.

    If it isn't set, the repo has configured no scans. Run the pipeline's own audit instead, and say in
    the report that it is the only scan there is:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet; echo "vet exit: $?"
    ```

    A scan is a different thing from the gate `/sdlc:ship` runs (`commands.check`), and from the
    slow gate it runs when a changed path matches (`commands.build`). Both gates run on this diff and
    answer "is the code correct", pass or fail. A scan (`commands.scan`) looks for drift across the
    whole repo and produces findings, which is a different question with a different response. A
    clean gate says nothing about what has been quietly drifting for three weeks.

    **What each finding means** is the repo's to say. If the file `docs.health` names exists
    (`.sdlc/HEALTH.md` unless the repo set another), read it once: it lists each finding a scan can
    report, what it means, and the response tier it usually gets, and its blind spots say what a clean

### Call 37

Command:
    grep -n "Explore" skills/idea/SKILL.md skills/idea/*.md | head; grep -n "def _rule_regex" -A12 tests/test_skills.py
Exit: 0
Output:
    skills/idea/SKILL.md:9:  - Agent(Explore)
    skills/idea/SKILL.md:143:| A grilling | Its three kinds of line, kept apart: each decision the person settled, as theirs, a bare yes to a recommendation included; each fact an Explore agent found, as looked up, with its path; each decision
    skills/idea/grill.md:26:`subagent_type: "Explore"` and never another type. An agent's prompt holds the question and the
    skills/idea/groom.md:37:Only the seeds whose `moved` is true are checked, each by an Explore agent, and every agent is
    skills/idea/SKILL.md:3:description: File an idea in .sdlc/work/inbox.md, or edit or retire one, or retire a nit — takes the idea in the person's own words, offers to grill an unclear one nobody discussed (plain-text rounds of decisions, eac
    skills/idea/SKILL.md:9:  - Agent(Explore)
    skills/idea/SKILL.md:143:| A grilling | Its three kinds of line, kept apart: each decision the person settled, as theirs, a bare yes to a recommendation included; each fact an Explore agent found, as looked up, with its path; each decision
    1814:def _rule_regex(rule: str) -> re.Pattern:
    1815-    """A `Bash(...)` rule as a regex: `*` matches anything, and a trailing ` *` the bare command."""
    1816-    body = re.escape(rule[len("Bash(") : -1])
    1817-    body = re.sub(r"\\ \\\*$", r"(?: .*)?", body).replace(r"\*", ".*")
    1818-    return re.compile(rf"^{body}$")
    1819-
    1820-
    1821-def _bash_rules(skill: Path) -> list[str]:
    1822-    return [t for t in frontmatter.load(skill)["allowed-tools"] if t.startswith("Bash")]
    1823-
    1824-
    1825-@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    1826-def test_no_skill_grants_all_of_bash(skill: Path) -> None:

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    t = p.read_text()
    reps = [
    ('''            "update",
                "review-pr",
            )  # fmt: skip''', '''            "update",
                "review-pr",
                "survey",
            )  # fmt: skip'''),
    ('''    "sdlc:review-pr": ["docs.review", "docs.policy"],
        "sdlc:retro": [''', '''    "sdlc:review-pr": ["docs.review", "docs.policy"],
        "sdlc:survey": ["retro.test_times", "retro.indicators"],
        "sdlc:retro": ['''),
    ('''    more = {"publish", "retro", "drop", "uninstall", "bug", "triage", "idea", "dashboard", "update",
                "review-pr"}  # fmt: skip''', '''    more = {"publish", "retro", "drop", "uninstall", "bug", "triage", "idea", "dashboard", "update",
                "review-pr", "survey"}  # fmt: skip'''),
    ('''    "sdlc:review-pr": ["`review-pr --render`'s `preview`"],''', '''    "sdlc:review-pr": ["`review-pr --render`'s `preview`"],
        "sdlc:survey": ["`survey`'s `preview`"],'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 39

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_surface.py -k "survey or were_found or every_skill_says_where" 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_skills.py::test_every_wait_asks_in_a_dialog[sdlc:survey] - ...
    FAILED tests/test_skills.py::test_every_wait_names_its_preview[sdlc:survey]
    FAILED tests/test_skills.py::test_every_gate_offers_two_to_four_answers[sdlc:survey]
    FAILED tests/test_skills.py::test_skills_read_host_specifics_from_config[sdlc:survey]
    FAILED tests/test_skills.py::test_survey_grants_explore_alone - KeyError: 'sd...
    FAILED tests/test_skills.py::test_survey_writes_nothing_before_its_wait - Key...
    FAILED tests/test_skills.py::test_survey_s_skill_stays_under_its_budget - Key...
    9 failed, 1 passed, 743 deselected in 0.57s

### Call 40

Command:
    wc -c skills/survey/SKILL.md; uv run --group dev pytest -q tests/test_skills.py tests/test_surface.py 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
        5667 skills/survey/SKILL.md
    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 28%]
    ........................................................................ [ 37%]
    ........................................................................ [ 46%]
    ........................................................................ [ 56%]
    ........................................................................ [ 65%]
    ........................................................................ [ 75%]
    ........................................................................ [ 84%]
    ........................................................................ [ 93%]
    ..............................................                           [100%]
    766 passed in 10.19s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_skills.py -k retro_points_at_the_survey 2>&1 | grep -E "Error|assert|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
                assert word in step0, word
    >           assert gone not in passes, gone
    E           AssertionError: pruning pass
    E           assert 'pruning pass' not in '— Five pass...e that does.'
    E               s.due`, a pruning pass is one finding, and its disposition is one seed, never a seed per test, naming each candidate and why it is one: a `slow` test with its seconds, its share and its multiple of the median; a `drifted` te

### Call 42

Command:
    grep -n "pruning\|weighed for a split" skills/retro/SKILL.md; uv run --group dev pytest -q tests/test_skills.py tests/test_retro.py 2>&1 | tail -6
Exit: 0
Stages: 1 0
Output:
    621:- Editing or deleting a test: `/sdlc:survey` reads the tests, and pruning is a later change.
    E       AssertionError: assert 'a `mixed` pair, a code file and its own test' in '— Five passes Each finding is one line: what it is, the evidence from Step 0 or 1, and its disposition (Step 3). 1. *... with `/sdlc:idea <id>`. A retrospecti

    tests/test_skills.py:3196: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_retro_points_at_the_survey_when_tests_are_due
    1 failed, 1214 passed in 137.80s (0:02:17)

### Call 43

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "retro" 2>&1 | tail -2; git grep -n "pruning pass\|pruning seed\|weighed for a split" -- skills docs scripts AGENTS.md README.md .sdlc/config.toml plugins guide defaults templates
Exit: 0
Output:
    ...........................................                              [100%]
    43 passed, 687 deselected in 0.42s
    .sdlc/config.toml:106:# Per-test run times for the pruning pass: the JUnit report the last full run of the suite left,
    docs/REFERENCE.md:91:test_times = ["cat build/junit.xml"]        # optional: each prints a JUnit XML report on stdout, read for the pruning pass
    docs/REFERENCE.md:2865:Its `tests` is what the pruning pass reads. `times` comes from `retro.test_times`: commands each
    docs/REFERENCE.md:2888:any test is `slow` or `drifted`, and `/sdlc:retro` then proposes a pruning pass: one seed naming
    scripts/retro.py:413:    """What the pruning pass reads: the suite's run times (`_times()`); the tests whose code moved
    scripts/retro.py:6239:    """The paths the architecture and pruning passes leave out: change folders and the register."""
    scripts/retro.py:6249:    for the architecture pass and the pruning pass both. A change in `sized`, the window's own
    scripts/sdlc.py:393:        # the pruning pass reads. The format, never the runner, is the plugin's.

### Call 44

Command:
    sed -n '/^\[review\]/,/^\[/p' .sdlc/config.toml | head -30; sed -n 100,112p .sdlc/config.toml; sed -n 388,396p scripts/sdlc.py
Exit: 0
Output:
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
      "uv run --quiet --script .sdlc/suite-cost.py processes",
    ]
    # Per-test run times for the pruning pass: the JUnit report the last full run of the suite left,
    # printed alone, never a run of its own, which overran the 600-second limit. Build the record by
    # hand within two days of a retrospective (`uv run --group dev python tests/suite_tally.py build`,
    # docs/CONTRIBUTING.md); a missing or older one fails, never old figures.
    test_times = ["uv run --quiet --script .sdlc/suite-cost.py times"]
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
            # What the architecture pass reads besides git: host commands printing measures only a
            # language can tell (complexity, dependency cycles), run by `retro` from the repo root.
            "indicators": [],
            # Host commands each printing a JUnit XML report of the test suite on stdout (run it, `cat`
            # a report the gate left, fetch CI's), run by `retro` from the repo root: the run times
            # the pruning pass reads. The format, never the runner, is the plugin's.
            "test_times": [],
            # The paths that are tests, and docs, when the conventions (`scripts/indicators.py`)
            # misread the host's layout: `dir/` prefixes or globs. Unset, the conventions.

### Call 45

Command:
    sed -n 6244,6256p scripts/retro.py
Exit: 0
Output:
    def _lookback(
        home: Path, trunk: str, sized: dict[str, list] | None = None
    ) -> tuple[list[dict], list[tuple[str, list]], set | None]:
        """The last `ARCH_LOOKBACK` closed changes, past the boundary, oldest first; each one's name
        and numstat rows; and every path on the base branch, None when the listing fails. Read once,
        for the architecture pass and the drifted tests both, and by `survey()`. A change in `sized`, the window's own
        rows by name, takes them from there; only the rest are read (438)."""
        sized = sized or {}
        recent = sdlc.closed_changes(home, None, trunk, read=False)[-ARCH_LOOKBACK:]
        rows = [
            (rec["name"], sized[rec["name"]] if rec["name"] in sized else _change_rows(home, rec)[1])
            for rec in recent

### Call 46

Command:
    sed -n 80,100p docs/REFERENCE.md; sed -n 2855,2900p docs/REFERENCE.md; grep -n "^## \|^### " docs/REFERENCE.md | sed -n '/Retrospectives/,+8p'
Exit: 0
Stages: 0 0
Output:
    loads the files its text on the base branch names (`sdlc.py`), and those whose stem an import
    line names (an `import`, `from … import`, `require(…)`, `use` or `#include`), and through each
    test helper it loads, that helper's. A data file under the tests (a golden, a fixture, a prompt:
    `.json`, `.txt`, `.md`, `.yaml` and the like) loads nothing and never drifts, since an exact test
    against it fails when its code's output moves. `due` is true when
    any test is `slow` or `drifted`, and `/sdlc:retro` then proposes a pruning pass: one seed naming
    every candidate and why. The retrospective never edits or deletes a test; pruning is a later
    change, reviewed at ship. A test a newer one repeats, or one that passes for the wrong reason, is
    in `unmeasured`: it needs per-test coverage or mutation results no host records here.

    `sdlc.py retro`'s JSON run also keeps that reading in the git common dir
    (`sdlc-retro-tests.json`, state like the CI cache, never in a tree): its day, `state`, `tests`,
    `seconds`, `files` and, for each command that failed, only its kind of failure (`exited N`,
    `timed out`, `could not start`, `truncated` or `not JUnit XML`), never its output, its stderr or
    a test's id. With `retro.test_times` unset it keeps nothing. The report's `## Tests` section
    renders that reading when it is the report's own day, as a table headed
    `| Test figure | Value | Last retrospective | Change |`: `Cases`, `Seconds`, then `Seconds: <file>`
    and `Share: <file>` for each of `files`, each against the last retrospective's report, which the
    2591:## Retrospectives
    3341:## Metrics

### Call 47

Command:
    sed -n 2900,2915p docs/REFERENCE.md; grep -n "^### " docs/REFERENCE.md | awk -F: '$1>2591 && $1<3341'
Exit: 0
Stages: 0 0
Output:
    and `Share: <file>` for each of `files`, each against the last retrospective's report, which the
    next one reads back.
    With `retro.test_times` unset, no reading kept that day, or a failed one, the section is one
    sentence, a failure's naming each command's kind of failure alone, and never an old figure: run
    `sdlc.py retro` on the day of the report.

    A suite that runs near the 600-second limit is better read from a report it already left: name a
    command that prints a kept report (a by-hand run's, the gate's or CI's) rather than one that runs
    the suite. That command should exit non-zero when the report is missing or stale, so the reading
    is `failed` and never old figures. A trend across reports means something only between reports
    from the same kind of run: a full local run, a gate's run under coverage and a CI run on other
    hardware each time the suite differently.

    Its `spend` sets what each closed change in the window spent beside its size. Each change's row
    (printed only with `--metrics`) holds its tier, its added code lines, how many of them are line
    comments, its agent `out` tokens, the person's `words` per stage, and its tool calls and their

### Call 48

Command:
    grep -n "retrospective's window\|^#### \|^### " docs/REFERENCE.md | head -30; awk 'NR>2591 && NR<3341 && /^\*\*|^### /' docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
    239:### Your own skills' cases: `[cases]`
    274:### Risky paths: `[review]`
    313:### The base branch: `[git] base`
    361:### Landing through a pull request: `[git] land`
    516:**A retrospective's window.** One proposed this way carries `Sdlc-Counted: <sha>`, the base commit
    586:### Reviewing a teammate's pull request: `/sdlc:review-pr`
    617:### Whether the factory is enabled: `config`'s `factory`
    634:### The environment a host's command gets
    651:### The machine's share: `SDLC_CPUS`
    736:### A host resource the check waits on: the factory's `[park]`
    1137:### Fitting the settings to your history: `/sdlc:setup tune`
    2184:### Going on with a change on another machine: `sdlc.py checkout`
    2596:`Sdlc-Counted` line names (*Landing through a pull request*, *A retrospective's window*): the
    3166:`land` is `"pr"`, it proposes them: *Landing through a pull request*, *A retrospective's window*).
    **Where the register was.** The register's history is read from where the register was each day.
    **What Claude Code offers: `sdlc.py harness`.** Run by you alone, never by a skill, the
    **Insights.** `## Insights` answers the synthesis questions: one per pillar from the plugin's
    **Experience.** `## Experience` records how working with the process felt to the person who lives

### Call 49

Command:
    uv run --group dev pytest -q tests/test_retro.py -k reference_names_test_times 2>&1 | grep -E "^E .*Error|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: `/sdlc:survey`
    1 failed, 484 deselected in 0.72s

### Call 50

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "reference_names_test_times" 2>&1 | tail -2; grep -rn "pruning" docs/ README.md AGENTS.md skills scripts | head
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_retro.py::test_reference_names_test_times_and_its_format - ...
    1 failed, 484 deselected in 1.81s
    docs/REFERENCE.md:2890:edits or deletes a test; pruning is a later change, reviewed at ship. A test a newer one repeats, or one that passes for the wrong reason, is
    skills/retro/SKILL.md:621:- Editing or deleting a test: `/sdlc:survey` reads the tests, and pruning is a later change.
    scripts/sdlc.py:5878:# The commit close last pushed for a change, kept from git's own pruning while the branch here

### Call 51

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "reference_names_test_times" 2>&1 | grep -E "^E " | head -3; grep -n "^## Metrics" docs/REFERENCE.md; sed -n "$(( $(grep -n '^## Metrics' docs/REFERENCE.md | cut -d: -f1) - 8 )),$(grep -n '^## Metrics' docs/REFERENCE.md | cut -d: -f1)p" docs/REFERENCE.md
Exit: 0
Output:
    E           AssertionError: `survey-report`
    E           assert '`survey-report`' in " `/sdlc:survey` reads the costliest test files and the code units they pay for, then has a second reader try to refut...uct.none_themes` groups the changes serving `none` by their seeds' themes; an u
    3378:## Metrics
    these), and `retro-commit` refuses a doc that drops an open id. `status` says a milestone has
    nothing left in its groups when every row is `closed`, `shipped`, `dropped` or `vanished`.
    A goal ends with the outcomes in the product doc it answers to (`- G1. … (O1, O3)`), and a
    milestone has a `Serves:` line beside `Groups:` naming its goal, its outcomes or both
    (`Serves: G1, O4`). With a product doc, `retro`'s `product.uncited` reports each open goal or
    milestone that reaches no open outcome, and `product.none_themes` groups the changes serving
    `none` by their seeds' themes; an uncited item is reported, never refused.

    ## Metrics

### Call 52

Command:
    s=$(grep -n '^### A survey of tests' docs/REFERENCE.md | cut -d: -f1); e=$(grep -n "neither command is in the allow list a setup proposes" docs/REFERENCE.md | cut -d: -f1); echo $s $e; sed -n "$((e+1)),$((e+2))p" docs/REFERENCE.md
Exit: 0
Output:
    2913 2948

    Its `spend` sets what each closed change in the window spent beside its size. Each change's row

### Call 53

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    lines = p.read_text(encoding="utf-8").split("\n")
    s, e = 2913 - 1, 2948  # the subsection, 1-based 2913..2948, and the blank line after it
    assert lines[s].startswith("### A survey of tests") and lines[e] == ""
    block = lines[s:e + 1]
    del lines[s:e + 1]
    m = lines.index("## Metrics")
    lines[m:m] = block
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    grep -n "^### A survey\|^## Metrics\|^Its \`spend\`" docs/REFERENCE.md
Exit: 0
Output:
    2913:Its `spend` sets what each closed change in the window spent beside its size. Each change's row
    3341:### A survey of tests and structure: `/sdlc:survey`
    3378:## Metrics

### Call 54

Command:
    sed -n 3336,3380p docs/REFERENCE.md | head -8; uv run --group dev pytest -q tests/test_retro.py -k "reference_names_test_times" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    A goal ends with the outcomes in the product doc it answers to (`- G1. … (O1, O3)`), and a
    milestone has a `Serves:` line beside `Groups:` naming its goal, its outcomes or both
    (`Serves: G1, O4`). With a product doc, `retro`'s `product.uncited` reports each open goal or
    milestone that reaches no open outcome, and `product.none_themes` groups the changes serving
    `none` by their seeds' themes; an uncited item is reported, never refused.

    ### A survey of tests and structure: `/sdlc:survey`

    1 passed, 484 deselected in 0.06s

### Call 55

Command:
    grep -n "sdlc:retro\|sdlc:idea\`\|sdlc:review-pr\|^## \|^### " docs/FEATURES.md | head -30; grep -n "retro\|idea\b" docs/PROCESS.md | head -40
Exit: 0
Stages: 0 0
Output:
    95:  retro --> insights["retro --insights<br/>one sdlc:insight agent per synthesis question, all at once"]
    96:  insights --> wretro["WAIT: /sdlc:retro"]
    97:  wretro --> written["writes: the direction doc, the product doc's outcomes, seeds, the insights draft and the experience draft, the report with its Insights and Experience; one Retrospective commit, never the drafts"]
    98:  health["/sdlc:health<br/>calls: config, vet<br/>tiers each finding"] --> idea
    99:  idea["/sdlc:idea<br/>calls: config, entries, next-entry, inbox-commit, groom<br/>offers a grilling: Explore agents look facts up"] --> widea["WAIT: /sdlc:idea"]
    100:  groomdue["status: ■ Groom due, from history alone"] --> groom["/sdlc:idea --groom<br/>calls: groom, then Explore agents on the seeds whose code moved<br/>keep, reword, retire or retag each; a theme for every idea and bug with none; th
    101:  groom --> widea
    112:  widea --> seeds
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

### Call 56

Command:
    sed -n 94,128p docs/FEATURES.md; sed -n 86,125p docs/PROCESS.md; grep -n "def test_the_process_map_holds_every_stage_skill_and_wait" -A40 tests/test_feature_map.py | head -60
Exit: 0
Stages: 0 0
Output:
    156-    assert not list((ROOT / "docs").glob("*.html"))
    157-
    158-
    159-# ---------------------------------------------------------------- one meaning per word (187)
    160-
    161-# Each term the vocabulary defines once, saying what it means now and what it never means.
    162-VOCABULARY = ("gate", "slow gate", "approval", "WAIT", "acceptance checks", "vet", "arbiter",
    163-              "verification", "validation", "parked")  # fmt: skip
    164-
    165-
    166-def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    167-    """227 R12.4: each of ship's passes (`PASS_NAMES`) has its `ship-<name>` entry, and the docs
    168-    review's list key `docs.reviewed` one too."""
    169-    entries = _entries()
    170-    assert [n for n in sdlc.PASS_NAMES if f"ship-{n}" not in entries] == []
    171-    assert "`sdlc:docs`" in entries["ship-docs"]
    172-    assert "docs.reviewed" in entries and "reviewed" in sdlc.CONFIG_KEYS["docs"]
    173-
    174-
    175-def test_every_vocabulary_term_has_an_entry() -> None:

### Call 57

Command:
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['/sdlc:survey'] == []
    E
    E         Left contains one more item: '/sdlc:survey'
    E         Use -v to get more diff
    E       AssertionError: assert ['/sdlc:survey'] == []
    E
    E         Left contains one more item: '/sdlc:survey'
    E         Use -v to get more diff

### Call 58

Command:
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 0 0 0
Output:
    15 passed in 1.69s

### Call 59

Command:
    grep -n "sdlc:retro\|sdlc:review-pr" README.md | head; git grep -n -i -E "\b(nineteen|twenty|eighteen|seventeen|[0-9]+) (core )?skills\b" -- README.md docs AGENTS.md plugins/factory/README.md .sdlc/*.md | head
Exit: 0
Stages: 1 0
Output:
    24:| `/sdlc:review-pr` | when a teammate's pull request waits on you, in a repo that lands through them: ship's reviewers draft one review, and your yes, which picks the verdict, posts it as you |
    28:| `/sdlc:retro` | after a few releases: look back across them and set the direction |
    169:  `/sdlc:retro` looks across what shipped (cost, architecture, process, product, direction), rewrites

### Call 60

Command:
    sed -n 8,40p README.md; sed -n 160,180p README.md
Exit: 0
Output:
    - **A product doc** (`.sdlc/PRODUCT.md`). Who the users are and the outcomes you're after, by id.
      Every change then says which outcome it serves, and retrospectives ask whether the work moved
      them. `/sdlc:setup` drafts it for a product, and `/sdlc:setup product` adds it later.
    - **Releases.** Each change records at ship whether it is a `breaking`, `minor`, `patch` or no
      change for your users. `/sdlc:release` proposes the version the closed changes add up to (a major
      version is only ever one you name), bumps your version files, commits and tags it, and in a GitHub
      repo pushes it; `/sdlc:publish` runs your publish command, and pushes whatever release didn't.
    - **Retrospectives.** After a couple of releases, `/sdlc:status` says **Retro due**.
      `/sdlc:retro` looks across what shipped (cost, architecture, process, product, direction), rewrites
      the direction doc (`.sdlc/DIRECTION.md`) and turns findings into seeds in `.sdlc/work/inbox.md`. It
      never edits code.
    - **Grooming the register.** Once enough changes have landed and a seed's code has moved,
      `/sdlc:status` says **Groom due**: `/sdlc:idea --groom` checks those seeds against the code and
      proposes keeping, rewording, retiring or retagging each, and a theme for every idea and bug with
      none, behind one yes. It lists the seeds nobody ranked for you to rank, and never ranks them.
    - **What each change cost.** `/sdlc:close` records each change's time, tokens, stops and rework
      on its `Close` commit, read from this repo's Claude Code transcripts on your machine, numbers
      only, never text. `metrics.transcripts = false` turns it off.
    - **Deeper review where it matters.** List risky paths in `.sdlc/config.toml`'s `[review]`
      (`sensitive`, `irreversible`). A diff touching a sensitive one gets a second, fresh-context

### Call 61

Command:
    grep -n "the factory's \`build\`" -B3 -A3 AGENTS.md | head; grep -rn "review-pr" docs/CONTRIBUTING.md .sdlc/SDLC.md .sdlc/REVIEW.md .sdlc/PRODUCT.md plugins/factory/README.md 2>/dev/null | head
Exit: 0
Stages: 0 0
Output:
    375-  description is >80 chars and says when *not* to use it; `disable-model-invocation: true` and
    376-  `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
    377-  `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, `review-pr`,
    378:  `survey`, and the factory's `build`, `eval`, `review`, `land`, `decide`, `instruct`, `spike` and `tune`) have
    379-  exactly one heading containing `WAIT`, in `SKILL.md`, which asks its literal question in an
    380-  `AskUserQuestion` dialog (2–4 answers, publish's and review-pr's `no` first, only a chosen yes
    381-  approves), its yes options carrying what the yes writes as their `preview` (cut past 40 lines to
    docs/CONTRIBUTING.md:566:| `scripts/pull_review.py` | a teammate's pull request read into the git common dir, its drafted review rendered, and posted once, for `/sdlc:review-pr`; loaded by `sdlc.py` like `closing.py`; its docstring is the c
    docs/CONTRIBUTING.md:677:`/sdlc:review-pr` needs five more, and refuses a tracker without them:

### Call 62

Command:
    sed -n 376,383p AGENTS.md
Exit: 0
Output:
      `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
      `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, `review-pr`,
      `survey`, and the factory's `build`, `eval`, `review`, `land`, `decide`, `instruct`, `spike`
      and `tune`) have exactly one heading containing `WAIT`, in `SKILL.md`, which asks its literal
      question in an
      `AskUserQuestion` dialog (2–4 answers, publish's and review-pr's `no` first, only a chosen yes
      approves), its yes options carrying what the yes writes as their `preview` (cut past 40 lines to
      its approving part, naming where the rest is; the script's own text where a script renders it,

### Call 63

Command:
    grep -n "def _check_refusal\|def check_is_read_only\|READ_ONLY_CHECK\|def _read_only_check\|unattended" plugins/factory/scripts/factory.py | head -10
Exit: 0
Stages: 0 0
Output:
    16879:    "run the factory from seed to landing, unattended, within bounds",

### Call 64

Command:
    grep -rn "read-only list\|READONLY_CHECK\|CHECK_COMMANDS\|SAFE_CHECK" scripts/*.py plugins/factory/scripts/*.py | head -10
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:4272:    a host command is the host's own read-only listing, run like `close_list`."""
    plugins/factory/scripts/factory.py:2373:        "checks run before stage: test when every command is on the read-only list, "
    plugins/factory/scripts/factory.py:5671:    read-only list are recorded then, named in `off_list` (`record_off_list()`, 652 R4)."""
    plugins/factory/scripts/factory.py:5702:# no shape the read-only list passes can say what it says.
    plugins/factory/scripts/factory.py:5711:    """Round `n`'s record of the checks the read-only list refuses (652 R4), beside its gate's."""
    plugins/factory/scripts/factory.py:11095:    checks' read-only list (`landing.read_only_command()`), or `sed -n` printing lines by number
    plugins/factory/scripts/factory.py:11711:        # Sent the red gate's record, the checks off the read-only list (652 R6), or both.
    plugins/factory/scripts/factory.py:12115:        # since the yes, every changed command on the read-only list, and no current judgement.
    plugins/factory/scripts/factory.py:13449:    changed ones both the read-only list and the approver cleared; and autopilot after its train
    plugins/factory/scripts/landing.py:2382:    """Why the shell command `text`, a changed acceptance check, isn't on the read-only list

### Call 65

Command:
    sed -n 2280,2460p plugins/factory/scripts/landing.py
Exit: 0
Output:
                        return why
        return text_why


    def checks_sha(folder: Path) -> str | None:
        """The sha256 of change `folder`'s `checks.md` bytes, or None when it has none: what the
        person's yes covered, as `train --begin` records it, and what the approver judged."""
        path = folder / "checks.md"
        return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


    def own_limit(check: dict) -> dict:
        """`{"timeout": <seconds>}` for a check, as `sdlc.py` gives it, whose own `Timeout:` line set
        its limit, else empty (529 R15): the repo's default is no part of a check, so moving it never
        makes an unchanged one read as edited."""
        return {"timeout": check["timeout"]} if check.get("timeout_set") else {}


    def limit_said(check: dict) -> str:
        """` (limit <n>s)` for a check that sets its own limit (`own_limit()`), else nothing."""

### Call 66

Command:
    uv run --quiet --script scripts/sdlc.py checks 676 2>&1 | head -30
Exit: 0
Stages: 0 0
Output:
      "checks": [
        {
          "name": "survey-skill-says-its-rules",
          "command": "grep -qF 'subagent_type: \"Explore\"' skills/survey/SKILL.md\ngrep -qzE 'Spawn[[:space:]]+the[[:space:]]+readers[[:space:]]+in[[:space:]]+one[[:space:]]+message' skills/survey/SKILL.md\ngrep -qzE 'spawn[[:space:]]+the[[:sp
          "timeout": 300,
          "timeout_set": false
        },
        {
          "name": "pruning-pass-retired",
          "command": "grep -rhoF 'pruning pass' skills docs scripts AGENTS.md README.md .sdlc/config.toml | wc -l | grep -qx ' *0'\ngrep -qF '| `/sdlc:survey` |' README.md\ngrep -qzE '`review-pr`,[[:space:]]+`survey`,[[:space:]]+and[[:space:]]+
          "timeout": 300,
          "timeout_set": false
        }
      ],
      "problems": [],
      "warnings": [
        "checks.md: ## survey-skill-says-its-rules: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>",
        "checks.md: ## pruning-pass-retired: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }

### Call 67

Command:
    grep -n "qF\|rhoF" .sdlc/work/676-survey-of-tests-and-structure/checks.md
Exit: 0
Output:
    19:grep -qF 'subagent_type: "Explore"' skills/survey/SKILL.md
    29:grep -qF '`## Tests` and `## Code`' skills/survey/SKILL.md
    31:grep -qF '/sdlc:idea <theme>: <what to do> (findings in <report path>)' skills/survey/SKILL.md
    42:grep -rhoF 'pruning pass' skills docs scripts AGENTS.md README.md .sdlc/config.toml | wc -l | grep -qx ' *0'
    43:grep -qF '| `/sdlc:survey` |' README.md

### Call 68

Command:
    uv run --quiet --script scripts/sdlc.py checks 676 2>&1 | python3 -c "import json,sys; o=json.load(sys.stdin); print(o['problems'], o['warnings'])"; uv run --quiet --script scripts/sdlc.py accept 676 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    [] []
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "487fccec8e6e668d4862fca7c359cddc43e818a4",
      "problems": [],
      "warnings": []
    }

### Call 69

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, json, subprocess
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("landing_probe", "plugins/factory/scripts/landing.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    out = json.loads(subprocess.run(["uv","run","--quiet","--script","scripts/sdlc.py","checks","676"],capture_output=True,text=True).stdout)
    for c in out["checks"]:
        print(c["name"], m.read_only_command(c["command"], Path.cwd()))
    EOF
Exit: 0
Output:
    survey-skill-says-its-rules `/sdlc:idea[[:space:]]+<theme>:[[:space:]]+<what[[:space:]]+to[[:space:]]+do>[[:space:]]+\(findings[[:space:]]+in[[:space:]]+<report[[:space:]]+path>\)` names a path outside the checkout
    pruning-pass-retired None

### Call 70

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, json, subprocess
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("landing_probe", "plugins/factory/scripts/landing.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    out = json.loads(subprocess.run(["uv","run","--quiet","--script","scripts/sdlc.py","checks","676"],capture_output=True,text=True).stdout)
    for c in out["checks"]:
        print(c["name"], m.read_only_command(c["command"], Path.cwd()))
    print(out["warnings"])
    EOF
    uv run --quiet --script scripts/sdlc.py accept 676 | python3 -c "import json,sys; o=json.load(sys.stdin); print(o['passed'], [(c['name'], c['passed']) for c in o['checks']])"
Exit: 0
Stages: 0 0
Output:
    survey-skill-says-its-rules None
    pruning-pass-retired None
    []
    True [('survey-skill-says-its-rules', True), ('pruning-pass-retired', True)]

### Call 71

Command:
    git grep -n "retro-commit\b.*tune\|tune.*board\|\`tune\`" -- docs README.md AGENTS.md tests/test_registry.py tests/test_surface.py plugins/factory/README.md | head -20
Exit: 0
Stages: 0 0
Output:
    AGENTS.md:379:  and `tune`) have exactly one heading containing `WAIT`, in `SKILL.md`, which asks its literal
    README.md:12:| `/sdlc:setup` | once per repo, and after each update: set it up, or refresh what the update changed; with `tune`, once changes have closed: fit the settings to how they ran |
    docs/CONTRIBUTING.md:558:| `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when its branch applies: when the script says so (ship's, from `prefligh
    docs/CONTRIBUTING.md:584:| `plugins/factory/scripts/tuning.py` | `tune`'s figures: each `factory.toml` setting beside what the window's run records show, read through `run_records.py`, loaded and bound as `landing.py` is |
    docs/FEATURES.md:81:- **`tune`**: `sdlc.py tune`, which prints each config key with its value, its default and the figures the last 30 closed changes hold for it, each with its `n` or why it is unmeasured. `/sdlc:setup tune` reads it and pr
    docs/FEATURES.md:114:- **`/sdlc:setup`**: sets a repo up for the plugin, or refreshes what an update changed under it, and commits what it wrote behind its one yes; with `tune`, it fits the settings to what the repo's history shows; with `r
    docs/REFERENCE.md:1161:in a retrospective: `tune` shows the indicator rows its last report holds, each
    docs/REFERENCE.md:1165:With a config that won't parse, `tune` says why and exits 1.
    plugins/factory/README.md:1788:                                           # and `tune` lists every kind it weighs
    plugins/factory/README.md:1865:`land_rest`, and `[review] sensitive`) are its, not this skill's: `tune` runs `sdlc.py tune` once
    plugins/factory/README.md:2160:The settings beside what the runs show (`tune`: the window, each key's figures, `few` and the keys

### Call 72

Command:
    grep -ln "def test_the_allowlist_covers_only_subcommands_that_read\|def test_the_permission_lists_name_registered_commands\|def test_help_order_names_only_registered_commands" tests/*.py; time uv run --group dev pytest -q tests/test_registry.py tests/test_surface.py tests/test_feature_map.py tests/test_skills.py tests/test_indicators.py tests/test_nothing_local.py tests/test_windows.py tests/test_modules.py tests/test_evals.py 2>&1 | tail -4
Exit: 0
Stages: 0
Output:
    tests/test_readiness.py
    tests/test_registry.py
    tests/test_feature_map.py:368: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
    1 failed, 1590 passed in 29.32s
    uv run --group dev pytest -q tests/test_registry.py tests/test_surface.py      28.23s user 3.72s system 97% cpu 32.666 total
    tail -4  0.00s user 0.01s system 0% cpu 32.665 total

### Call 73

Command:
    awk 'length > 100 {print NR": "length}' AGENTS.md; sed -n 379,396p AGENTS.md
Exit: 0
Output:
    12: 103
    381: 111
      and `tune`) have exactly one heading containing `WAIT`, in `SKILL.md`, which asks its literal
      question in an `AskUserQuestion` dialog (2–4 answers, publish's and review-pr's `no` first, only
      a chosen yes approves), its yes options carrying what the yes writes as their `preview` (cut past 40 lines to
      its approving part, naming where the rest is; the script's own text where a script renders it,
      as `preflight --preview`, `start`'s and `agent`'s `preview` and `land-check`'s `preview`), and
      as text, right after the preview's text, where none can be shown
      (`test_every_wait_asks_in_a_dialog`, `test_every_wait_names_its_preview`); where the script
      gives `details` beside its `question`, the dialog offers `show the details`, which prints them
      and asks again, approving nothing; metrics read a dialog's answer in the WAIT's span as the
      approval. A skill's side files (any other `*.md` in its folder) are part of it: `SKILL.md` names
      each, none holds frontmatter, a WAIT, a commit or `sdlc.py ship`, and the rules below cover
      their commands too. Every call to a script is literally
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/<script>`, never a host interpreter,
      where `<script>` is the plugin's own: `sdlc.py`, or `factory.py` for `sdlc-factory`. Each skill
      must run its script's `config` and name the config keys listed in `READS_CONFIG`.
    - **Only the named steps push** (`tests/test_skills.py::test_only_the_named_steps_push`): no
      skill has a `push` rule or runs `git push`; the core's two git pushes are in `closing.py`.
      `_push()`, never forced, is called only by `cmd_publish`, and through `_push_plan()` by

### Call 74

Command:
    git show HEAD:AGENTS.md | awk 'length > 100 {print NR": "length}'; sed -n 355,370p tests/test_feature_map.py
Exit: 0
Output:
    12: 103
        )
        found = _retired_names(_prose(tmp_path))
        assert sorted({int(f.split(":")[1]) for f in found}) == list(range(1, len(names) + 1)), found
        assert _retired_names(_prose(ROOT)) == []
        reference = _text(ROOT / RENAME_NOTE[0])
        assert any(line.startswith(RENAME_NOTE[1]) for line in reference.splitlines()), (
            "the note the exemption names is gone: drop the exemption"
        )


    def test_agents_md_fits_100_columns() -> None:
        """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
        lines = _text(ROOT / "AGENTS.md").splitlines()
        assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []

### Call 75

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_readiness.py 2>&1 | tail -2; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 1
Output:
    10023 |     ]
    10024 |     assert out["tests"][0]["later"] == 3
    10025 |     assert out["drifted"] == [{k: v for k, v in out["tests"][0].items() if k not in ("path", "loads")}]
          |                                                                                                     ^^^
    10026 |     assert out["cost"]["tests"] != "rows" and "retro.test_times" in out["cost"]["tests"]
    10027 |     assert "unmeasured" in out["cost"]["tests"]
          |

    B034 `re.split` should pass `maxsplit` and `flags` as keyword arguments to avoid confusion due to unintuitive argument positions
        --> tests/test_skills.py:1488:17
         |
    1486 |     """676 R11: above the WAIT heading no text tells the skill to `Write`, nor runs
    1487 |     `survey-report`, so nothing is written before the yes."""
    1488 |     before, _ = re.split(r"(?m)^#+ .*WAIT.*$", frontmatter.load(BY_ID["sdlc:survey"]).content, 1)
         |                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    1489 |     assert not re.search(r"\bWrite\b", before), "a `Write` before the yes"
    1490 |     assert "survey-report" not in before
         |

    Found 6 errors.

### Call 76

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    238 files already formatted

### Call 77

Command:
    uv run --group dev pytest -q tests/test_retro.py tests/test_indicators.py tests/test_skills.py -k "survey or nothing_but_retro or code_unit or reference_names_test_times or retro_points_at" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ......................................                                   [100%]
    38 passed, 1278 deselected in 5.73s

### Call 78

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_survey_reads_the_last_committed_report_and_its_age 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'date': '202...026-10-10.md'} == {'date': '202...026-10-20.md'}
    E
    E         Differing items:
    E         {'path': '.sdlc/retros/2026-10-10.md'} != {'path': '.sdlc/retros/2026-10-20.md'}

### Call 79

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_survey_reads_the_last_committed_report_and_its_age tests/test_retro.py::test_survey_ranks_test_files_by_the_reports_seconds 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [{'file': 'te...: False, ...}] == [{'file': 'te...': True, ...}]
    E
    E         At index 0 diff: {'file': 'tests/test_a.py', 'seconds': 10, 'share': 0.05, 'path': True, 'loads': []} != {'file': 'tests/test_b.py', 'seconds': 50, 'share': 0.25, 'path': True, 'loads': ['src/b.py']}
    E         Use -v to get more diff

### Call 80

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_survey_reads_the_last_committed_report_and_its_age tests/test_retro.py::test_survey_ranks_test_files_by_the_reports_seconds tests/test_retro.py::test_survey_falls_back_to_drifted_tests_with_cost_unmeasured 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [] == [('tests/test.../drafts.py'])]
    E
    E         Right contains one more item: ('tests/test_drafts.py', True, ['src/drafts.py'])
    E         Use -v to get more diff
    FAILED tests/test_retro.py::test_survey_falls_back_to_drifted_tests_with_cost_unmeasured

### Call 81

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_survey_falls_back_to_drifted_tests_with_cost_unmeasured tests/test_retro.py::test_survey_keeps_rows_naming_no_unit_apart 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['tests/test_...'src/a.py::f'] == ['src/a.py::f']
    E
    E         At index 0 diff: 'tests/test_a.py::t' != 'src/a.py::f'
    E         Left contains 2 more items, first extra item: 'README.md::top'
    E         Use -v to get more diff

### Call 82

Command:
    sed -n 8578,8581p scripts/retro.py | cat -A | cut -c1-80
Exit: 0
Stages: 0 0 0
Output:
    ····else:␊
    ········found·=·[r·|·{"path":·True}·for·r·in·drifted]␊
    ········where·="the·last·report·holds·no·Tests·table"·if·since·else·"no·retrospe
    ········out["cost"]["tests"]·=·SURVEY_TESTS_NONE.format(where=where)␊

### Call 83

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_survey_falls_back_to_drifted_tests_with_cost_unmeasured tests/test_retro.py::test_survey_keeps_rows_naming_no_unit_apart tests/test_retro.py::test_survey_ranks_code_units_only_by_a_named_unit 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['src/d.py::i...'src/c.py::h'] == ['src/b.py::g...'src/a.py::f']
    E
    E         At index 0 diff: 'src/d.py::i' != 'src/b.py::g'
    E         Use -v to get more diff
    FAILED tests/test_retro.py::test_survey_ranks_code_units_only_by_a_named_unit

### Call 84

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_survey_ranks_code_units_only_by_a_named_unit tests/test_retro.py::test_survey_lists_a_gone_unit_as_unread 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'path': 'src...ue': 300, ...} == {'path': 'src...ue': 300, ...}
    E
    E         Omitting 8 identical items, use -vv to show
    E         Differing items:
    E         {'paid_by': []} != {'paid_by': ['tests/test_b.py']}
    E         Use -v to get more diff
    E       AssertionError: assert ['src/gone.py...'src/a.py::f'] == ['src/a.py::f']
    E

### Call 85

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_survey_ranks_code_units_only_by_a_named_unit tests/test_retro.py::test_survey_lists_a_gone_unit_as_unread tests/test_retro.py::test_survey_narrows_by_paths_and_counts_its_runs 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['tests/test_...ts/test_c.py'] == ['tests/sub/test_d.py']
    E
    E         At index 0 diff: 'tests/test_a.py' != 'tests/sub/test_d.py'
    E         Left contains 2 more items, first extra item: 'tests/test_b.py'
    E         Use -v to get more diff
    FAILED tests/test_retro.py::test_survey_narrows_by_paths_and_counts_its_runs

### Call 86

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_survey_narrows_by_paths_and_counts_its_runs 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert (3, 3, True, 12) == (3, 3, True, 14)
    E
    E         At index 3 diff: 12 != 14
    E         Use -v to get more diff

### Call 87

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_survey_narrows_by_paths_and_counts_its_runs tests/test_retro.py::test_survey_words_its_question_and_preview tests/test_retro.py::test_survey_with_nothing_to_read_asks_nothing 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Survey 3 test files (tests/test_0.py, tests/test_1.py, tests/test_2.py) and the test harness, 3 code units by lines (src/a.py::f0, src/a.py::f1, src/a.py::f2), at most 14 agent runs? (yes / no)
    E       assert False
    E        +  where False = <built-in method endswith of str object at 0x1076671e0>('? (yes / change the scope / no)')
    E        +    where <built-in method endswith of str object at 0x1076671e0> = 'Survey 3 test files (tests/test_0.py, tests/test_1.py, tests/test_2.py) and the test harness, 3 code units by lines (src/a.py::f0, src/a.py::f1, src/a.py::f2), a
    E       AssertionError: assert ('Survey , at most 0 agent runs? (yes / no)' is None)
    FAILED tests/test_retro.py::test_survey_words_its_question_and_preview - Asse...
    FAILED tests/test_retro.py::test_survey_with_nothing_to_read_asks_nothing - A...
    2 failed, 1 passed in 1.04s

### Call 88

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_survey_words_its_question_and_preview tests/test_retro.py::test_survey_with_nothing_to_read_asks_nothing tests/test_retro.py::test_survey_writes_nothing tests/test_retro.py::test_nothing_but_retro_runs_test_times 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E   Failed: _tests ran
    E           AssertionError: ['survey'] ran test_times
    E           assert not True
    E            +  where True = exists()
    E            +    where exists = (PosixPath('<tmp>/pytest-of-<user>/pytest-4666/test_nothing_but_retro_runs_te0/repo') / 'ran-times').exists
    No call failed.
    FAILED tests/test_retro.py::test_survey_writes_nothing - Failed: _tests ran
    FAILED tests/test_retro.py::test_nothing_but_retro_runs_test_times - Assertio...
    2 failed, 2 passed in 1.31s

### Call 89

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_survey_words_its_question_and_preview 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Report: .sdlc/retros/2026-10-20.md, 2026-10-20, 4 days old
    E         Test files, by seconds:
    E         - tests/test_0.py (no such path: a name the runner gave): 50 s, 1.0% of the suite

### Call 90

Command:
    sed -n 8570,8574p scripts/retro.py; uv run --group dev pytest -q tests/test_retro.py::test_survey_words_its_question_and_preview tests/test_retro.py::test_survey_writes_nothing tests/test_retro.py::test_nothing_but_retro_runs_test_times tests/test_retro.py::test_survey_refuses_a_config_that_wont_parse tests/test_retro.py::test_survey_report_gives_a_fresh_ignored_path 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -8
Exit: 0
Stages: 1 0 0
Output:
            return texts[path]

        drifted =indicators.drifted_tests(named, kind, skip, present, read, top=len(present))
        out["drifted"] = drifted[: indicators.TOP]
        timed = _test_files(last["tests"])
    E       AssertionError: assert 0 == 1
    E        +  where 0 = <function cmd_survey at 0x108efcea0>(PosixPath('<tmp>/pytest-of-<user>/pytest-4668/test_survey_refuses_a_config_t0/repo'))
    E        +    where <function cmd_survey at 0x108efcea0> = <module 'sdlc_retro' from '<path-to-clone>/.claude/worktrees/676-survey-of-tests-and-structure/scripts/retro.py'>.cmd_survey
    E        +      where <module 'sdlc_retro' from '<path-to-clone>/.claude/worktrees/676-survey-of-tests-and-structure/scripts/retro.py'> = sdlc.retro
    E       AssertionError: assert '.sdlc/report...26-12-30-1.md' == '.sdlc/report...26-12-30-2.md'
    E
    E         - .sdlc/reports/survey-2026-12-30-2.md
    E         ?                                 ^

### Call 91

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts/retro.py tests/test_retro.py && uv run --group dev pytest -q tests/test_retro.py tests/test_indicators.py -k "survey or nothing_but_retro or code_unit" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    2 files already formatted
    15 passed, 571 deselected in 4.84s

### Call 92

Command:
    uv run --group dev pytest -q tests/test_surface.py::test_every_skill_says_where_it_runs tests/test_skills.py::test_the_retro_points_at_the_survey_when_tests_are_due tests/test_retro.py::test_reference_names_test_times_and_its_format tests/test_feature_map.py::test_every_fixed_term_has_an_entry 2>&1 | grep -E "^E   |^FAILED|passed|failed" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'sdlc:survey'} == set()
    E
    E         Extra items in the left set:
    E         'sdlc:survey'
    E         Use -v to get more diff
    E       AssertionError: assert 'the pruning pass' not in '— Report an.... Then stop.'
    E
    E         'the pruning pass' is contained here:
    E         ?           ^^^^^^^^^^^^^^^^^
    E           times, so the pruning pass rests on history alone: set retro.test_times to run it on run times too.` When `hosts.read.unlisted` is above 0, end with: `<n> installed repo(s) not in your host list: run sdlc.py hosts in a terminal
    E
    E         ...Full output truncated (2 lines hidden), use '-vv' to show

### Call 93

Command:
    uv run --group dev pytest -q tests/test_surface.py::test_every_skill_says_where_it_runs tests/test_skills.py::test_the_retro_points_at_the_survey_when_tests_are_due tests/test_retro.py::test_reference_names_test_times_and_its_format tests/test_feature_map.py::test_every_fixed_term_has_an_entry 2>&1 | grep -E "^FAILED|passed|failed|IndexError"
Exit: 0
Stages: 1 0
Output:
    E       IndexError: list index out of range
    tests/test_retro.py:2521: IndexError
    FAILED tests/test_surface.py::test_every_skill_says_where_it_runs - Assertion...
    FAILED tests/test_skills.py::test_the_retro_points_at_the_survey_when_tests_are_due
    FAILED tests/test_retro.py::test_reference_names_test_times_and_its_format - ...
    FAILED tests/test_feature_map.py::test_every_fixed_term_has_an_entry - Assert...
    4 failed in 0.26s

### Call 94

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_reference_names_test_times_and_its_format 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Retrospectives has no survey subsection
    E       assert '### A survey of tests and structure: `/sdlc:survey`' in '# sdlc reference\n\nWhat a repo using the plugin can set, and how the plugin behaves in it. The\n[README](../README.m...c-Coverage` says why, and the numbers are what
    1 failed in 0.60s

### Call 95

Command:
    uv run --group dev pytest -q tests/test_surface.py::test_every_skill_says_where_it_runs tests/test_skills.py::test_the_retro_points_at_the_survey_when_tests_are_due tests/test_retro.py::test_reference_names_test_times_and_its_format tests/test_feature_map.py::test_every_fixed_term_has_an_entry tests/test_feature_map.py::test_the_process_map_holds_every_stage_skill_and_wait 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    5 passed in 0.59s

### Call 96

Command:
    wc -c skills/survey/SKILL.md; uv run --group dev pytest -q tests/test_skills.py::test_survey_grants_explore_alone tests/test_skills.py::test_survey_writes_nothing_before_its_wait tests/test_skills.py::test_survey_s_skill_stays_under_its_budget 2>&1 | grep -E "^E   .*Error|^FAILED|passed|failed"
Exit: 0
Stages: 1 0
Output:
        6580 skills/survey/SKILL.md
    E       AssertionError: a `Write` before the yes
    E       AssertionError: survey's SKILL.md is 6580 bytes
    FAILED tests/test_skills.py::test_survey_grants_explore_alone - assert ['AskU...
    FAILED tests/test_skills.py::test_survey_writes_nothing_before_its_wait - Ass...
    FAILED tests/test_skills.py::test_survey_s_skill_stays_under_its_budget - Ass...
    3 failed in 0.13s

### Call 97

Command:
    wc -c skills/survey/SKILL.md; uv run --group dev pytest -q tests/test_skills.py -k survey 2>&1 | tail -1; uv run --quiet --script scripts/sdlc.py accept 676 | python3 -c "import json,sys; o=json.load(sys.stdin); print(o['passed'])"; git status --short; git diff --stat
Exit: 0
Output:
     M skills/retro/SKILL.md
     M tests/test_indicators.py
     M tests/test_retro.py
     M tests/test_skills.py
    ?? .sdlc/work/676-survey-of-tests-and-structure/
    ?? skills/survey/
     .sdlc/config.toml        |   5 +-
     AGENTS.md                |  16 +--
     README.md                |   1 +
     docs/FEATURES.md         |   1 +
     docs/PROCESS.md          |   3 +
     docs/REFERENCE.md        |  48 +++++++-
     scripts/indicators.py    |   9 ++
     scripts/retro.py         | 282 +++++++++++++++++++++++++++++++++++++++++++++--
     scripts/sdlc.py          |  27 ++++-
     skills/retro/SKILL.md    |  30 ++---
     tests/test_indicators.py |  10 ++
     tests/test_retro.py      | 274 ++++++++++++++++++++++++++++++++++++++++++++-
     tests/test_skills.py     |  61 ++++++++--
     13 files changed, 709 insertions(+), 58 deletions(-)

### Call 98

Command:
    uv run --group dev pytest -q tests/test_indicators.py::test_code_unit_splits_a_name_at_its_first_double_colon 2>&1 | grep -E "^E   .*Error|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E           AssertionError: src/drafts.py::
    1 failed in 0.03s

### Call 99

Command:
    uv run --group dev pytest -q tests/test_indicators.py::test_code_unit_splits_a_name_at_its_first_double_colon 2>&1 | tail -1; git diff scripts/retro.py | grep "^[-+]" | grep -v "^+++\|^---" | head -40
Exit: 0
Stages: 0 0 0 0
Output:
    +# The test files and code units `survey` lists unless told, and how many of each its preview shows
    +# with their figures before it names the rest on one line, so it stays under a WAIT's 40 lines.
    +SURVEY_TESTS = 3
    +SURVEY_CODE = 3
    +SURVEY_SHOWN = 3
    +SURVEY_ANSWERS = "(yes / change the scope / no)"
    +SURVEY_REPORT = "survey"
    +SURVEY_ROWS = "rows"
    +SURVEY_TESTS_NONE = (
    +    "unmeasured: {where}, so the test files are the drifted ones; set retro.test_times to time them"
    +)
    +SURVEY_CODE_NONE = (
    +    "unmeasured: the last report holds no <path>::<symbol> row; set retro.indicators to print them"
    +)
    +SURVEY_CODE_UNNAMED = (
    +    "unmeasured: no unit named; rank by one of `units` with --unit, as retro.indicators gives them"
    +)
    +SURVEY_CODE_EMPTY = (
    +    "unmeasured: no <path>::<symbol> row in the unit {unit!r}; rank by one of `units` with --unit, "
    +    "as retro.indicators gives them"

### Call 100

Command:
    sed -n 1,32p scripts/retro.py; sed -n 1,40p scripts/sdlc.py | grep -n "tune\|retro" ; git grep -n "cmd_tune\|\`tune\`, " -- docs/CONTRIBUTING.md | head
Exit: 0
Stages: 1 0
Output:
    where the base branch's config moves it between the file and GitHub issues (`_spans()`), git read
    for a file span and GitHub's marks for an issues span, through `_register_history()`, the one
    place that asks, once a command (`_once()`, opened by `_memoised`). Where changes land through a
    pull request, a drop is read back from its closed issue (`_issue_drops()`). Only `gh` reads are
    sent, through the tracker; a file register that lands locally sends none; and a figure GitHub
    couldn't give is null with its reason, never 0.

    In the plugin's own repo alone, with a host list (`.sdlc/hosts.local`, gitignored), it also reads
    the host repos the list names, by git reads alone (`hosts_figures()`). Every figure from them is a
    number, a bool, null or a word of a fixed vocabulary (`_vocabulary()`: the plugin's own skill,
    command, key and template names, its stages and tiers, and the section's own words); each host
    record is reduced to that before anything sums it (`_host_safe()`), and a string outside it is
    dropped as a last guard (`_scrub()`), so no host's name, path, title or prose reaches a figure,
    an insight bundle or a report, and nothing from a host is pooled with this repo's own figures.
    Only `sdlc.py hosts` prints paths, to the terminal.

    `sdlc` is unbound while this file loads, so a default argument here can't read it. What `status`
    and release call on every run (`retro_due()`, `next_up()`, the doc readers, the history walks)
    stays in `sdlc.py`.
    """

### Call 101

Command:
    git grep -n "retro-commit\`, \`tune\`\|\`tune\`, \`hosts\`\|tune.*hosts.*harness" -- docs README.md AGENTS.md | head; grep -n "retro.py" docs/CONTRIBUTING.md | head -5
Exit: 0
Stages: 0 0
Output:
    147:`tmp_path` tests of `tests/test_train.py`, `tests/test_land.py` and `tests/test_retro.py`. They
    560:| `scripts/retro.py` | the retrospective's readers, loaded by `sdlc.py` and reading its names as `sdlc.<name>` |
    561:| `scripts/closing.py` | close, the push and the main lock, loaded by `sdlc.py` like `retro.py`; apart so `[review] sensitive` names them, and a change touching it is reviewed in depth |

### Call 102

Command:
    git grep -n -E "\btune\b.{0,40}\bgroom\b|\bgroom\b.{0,40}\btune\b|HELP_ORDER" -- docs README.md AGENTS.md plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 103

Command:
    grep -n "static" check.sh | head -5; uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && time uv run --group dev pytest -q --static 2>&1 | tail -2
Exit: 0
Stages: 0
Output:
    39:# unless a remote can't run. Every form but `--rest` and `--failed` with ids runs the static tests
    40:# `tests/static_gate.py` names first (646), after ruff here and before any pytest run or remote;
    91:# The static tests `tests/static_gate.py` names (646), in about 2 s, before any pytest run or
    95:# factory runs the local command, whose own static step then decides the attempt.
    97:  if ! uv run --quiet --group dev pytest -q -p no:cacheprovider --static; then
    All checks passed!
    533 files already formatted
    ........                                                                 [100%]
    8 passed, 745 deselected in 1.41s
    uv run --group dev pytest -q --static 2>&1  1.45s user 0.05s system 99% cpu 1.508 total
    tail -2  0.00s user 0.00s system 0% cpu 1.507 total

### Call 104

Command:
    time uv run --group dev pytest -q tests/test_retro.py tests/test_skills.py tests/test_surface.py tests/test_feature_map.py tests/test_indicators.py tests/test_registry.py tests/test_readiness.py tests/test_nothing_local.py tests/test_windows.py tests/test_modules.py tests/test_defaults.py tests/test_evals.py tests/test_tune.py 2>&1 | tail -3
Exit: 0
Stages: 0
Output:
    ........................................................................ [ 98%]
    .............................                                            [100%]
    2261 passed in 182.16s (0:03:02)
    uv run --group dev pytest -q tests/test_retro.py tests/test_skills.py          102.51s user 68.65s system 92% cpu 3:05.54 total
    tail -3  0.00s user 0.01s system 0% cpu 3:05.53 total

### Call 105

Command:
    grep -n "plugin validate" check.sh | head -3; timeout 120 claude plugin validate --strict . 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    137:claude plugin validate --strict .
    138:claude plugin validate --strict plugins/factory
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 106

Command:
    sed -n 2884,2893p docs/REFERENCE.md; sed -n 2865,2866p docs/REFERENCE.md
Exit: 0
Output:
    line names (an `import`, `from … import`, `require(…)`, `use` or `#include`), and through each
    test helper it loads, that helper's. A data file under the tests (a golden, a fixture, a prompt:
    `.json`, `.txt`, `.md`, `.yaml` and the like) loads nothing and never drifts, since an exact test
    against it fails when its code's output moves. `due` is true when
    any test is `slow` or `drifted`, and `/sdlc:retro` then ends with a line pointing at
    `/sdlc:survey`, which reads the tests and the code they pay for (*A survey of tests and
    structure*, below). The retrospective never
    edits or deletes a test; pruning is a later change, reviewed at ship. A test a newer one repeats, or one that passes for the wrong reason, is
    in `unmeasured`: it needs per-test coverage or mutation results no host records here.

    Its `tests` is what the report's Tests table and `/sdlc:retro`'s survey line read. `times` comes from `retro.test_times`: commands each
    printing a JUnit XML report of the suite on stdout, the format nearly every runner can write

### Call 107

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_reference_names_test_times_and_its_format tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -1; uv run --quiet --script scripts/sdlc.py accept 676 | python3 -c "import json,sys; o=json.load(sys.stdin); print('accept', o['passed'])"
Exit: 0
Stages: 0 0
Output:
    24 passed in 3.11s
    accept True

### Call 108

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_reference_names_test_times_and_its_format tests/test_feature_map.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    16 passed in 1.74s

### Call 109

Command:
    sed -n 2865,2872p docs/REFERENCE.md; uv run --group dev pytest -q tests/test_retro.py::test_reference_names_test_times_and_its_format 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    Its `tests` is what the report's Tests table and `/sdlc:retro`'s survey line read. `times` comes
    from `retro.test_times`: commands each printing a JUnit XML report of the suite on stdout, the
    format nearly every runner can write (pytest's `--junitxml`, jest-junit, go-junit-report,
    Surefire, Gradle, cargo-nextest), so the plugin never learns which runner a host uses. A command
    may run the suite, `cat` a report the gate left, or fetch CI's. Each runs as `retro.evidence` does, but stopped after 600 seconds rather
    than 60 and kept up to 5,000,000 characters rather than 20,000; a report cut at that limit is a
    failure, never read in part. Every `<testcase>` is read at any depth, its id `classname::name` (or
    `file::name`), its `time` in seconds (a missing, unreadable or zero `time` is `untimed`), and a
    1 passed in 0.08s

### Call 110

Command:
    git log --oneline -1; git diff --cached --stat | tail -1; git status --short
Exit: 0
Output:
    487fccec Close 674-retro-figures-name-code-and-keep-test-time
     M .sdlc/config.toml
     M AGENTS.md
     M README.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/indicators.py
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/retro/SKILL.md
     M tests/test_indicators.py
     M tests/test_retro.py
     M tests/test_skills.py
    ?? .sdlc/work/676-survey-of-tests-and-structure/
    ?? skills/survey/

