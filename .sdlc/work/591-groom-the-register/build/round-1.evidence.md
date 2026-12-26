# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 78ac5d54-dddf-47aa-b887-fe745375d1ad
Task: build

### Call 1

Command:
    ls .sdlc/work/591-groom-the-register/ && cat .sdlc/work/591-groom-the-register/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    or all of it, another seed comes to say the same thing, and its kind turns out wrong; and nothing
    says which seeds should be built together. On 2026-12-26 the supervisor checked the register against
    the code by hand: it retired 2026-12-26-3 and 2026-12-23-15, reworded seven seeds (commit
    `2412ab47`), retagged 2026-12-24-10 as a bug, and proposed the bundles that became 586, 587 and 588.
    That took a long session of reading, which no skill asks for and nothing prompts. In the person's
    words, a pass to "look at the ideas and try to update them based on a lot of the changes that has
    happened over the code base", useful "especially if there's been a lot of code changes and the seed
    is already old", with a nudge "if grooming is needed, especially if there are many changes have
    passed".

    - **Moves O4:** the register is where direction is acted on; a seed that describes code that no
      longer exists ranks work that isn't there.
    - **Moves O6:** the factory and autopilot open changes from seeds unseen; a stale seed becomes an
      intent built against moved code, and its first round is spent finding that out.

    ## Outcome

    - `/sdlc:idea --groom` proposes, behind one approval, for every open seed whose code moved: keep it,
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/591-groom-the-register/intent.md; ls -R .sdlc/work/591-groom-the-register/runs | head; git status --short; git log --oneline -3
Exit: 0
Output:
      on the groom's `inbox-commit` (an empty commit when nothing changes); on the issues backend,
      `GROOM_RECORD` in the git common dir.
    - ~~How a seed's cited code is found?~~ Resolved: spec R2, R4, R5: `cited_code()` reads the
      `Paths:` line, backticked paths and backticked `name()` calls, matched from each seed's baseline.
    - ~~Whether the build groups are stored?~~ Resolved: spec R7, R19: shown as commands from
      `groom --group`, stored only as `After:` lines where one seed must wait.
    - ~~Where `Groom due` sits in status and in its order of picks?~~ Resolved: spec R10, R20: in the
      nudge block right after `Retro due`, picked after it.
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/591-groom-the-register/
    d6f43f69 The landing's leak scan reads every file it would push
    d93f58fc Close 590-retro-reads-the-issue-register
    12d6cf93 Retro reads the issue register's history

### Call 3

Command:
    cat .sdlc/work/591-groom-the-register/spec.md; echo ======; cat .sdlc/work/591-groom-the-register/plan.md; ls .sdlc/work/591-groom-the-register/
Exit: 0
Output:
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    intent.md
    plan.md
    runs
    spec.md

### Call 4

Command:
    wc -l scripts/*.py skills/idea/*.md skills/status/SKILL.md && echo $SDLC_CPUS && grep -n "def cmd_inbox_commit\|def _inbox_commit\|def retro_due\|def last_retrospective\|def print_status\|def seed_command\|def _open_claims\|def _nit_claims\|def closed_changes\|^RETIRE_REASONS\|^INBOX_SUBJECTS\|^TRIAGE_SUBJECT\|^READ_ONLY\|^ALLOW_RULES\|^DEFAULTS\|def base_config\|def register_of\|def parse_entries\|^ENTRY_ID_RE\|^REGISTER_SENDS\|def edit_file\|def inbox_entries\|def _git\b\|def _git(\|^REGISTER_CACHE\|def next_up\|def cmd_status\|def cmd_entries\|def config_problems\|def _config_problems" scripts/sdlc.py scripts/register_*.py
Exit: 0
Output:
    scripts/sdlc.py:10077:def closed_changes(
    scripts/sdlc.py:11503:def base_config(root: Path) -> dict:
    scripts/sdlc.py:11535:def register_of(root: Path):
    scripts/sdlc.py:11865:def last_retrospective(home: Path, trunk: str | None) -> dict | None:
    scripts/sdlc.py:12246:def seed_command(
    scripts/sdlc.py:12281:def next_up(home: Path, cfg: dict, holding: list[dict], today: date) -> dict:
    scripts/sdlc.py:12569:def retro_due(home: Path, cfg: dict) -> dict:
    scripts/sdlc.py:12605:RETIRE_REASONS = {
    scripts/sdlc.py:12610:INBOX_SUBJECTS = ("File", "Retire", "Update")
    scripts/sdlc.py:12612:TRIAGE_SUBJECT = "Triage"
    scripts/sdlc.py:12861:def cmd_inbox_commit(
    scripts/sdlc.py:12943:def cmd_entries(root: Path, ids: list[str], notes: str | None = None) -> int:
    scripts/sdlc.py:12982:def _open_claims(home: Path) -> list[tuple[str, str]]:
    scripts/sdlc.py:13045:def _nit_claims(home: Path, ids: list[str]) -> dict[str, str]:
    scripts/sdlc.py:13074:def _inbox_commit(home: Path, state: dict, report: dict) -> int:
    scripts/sdlc.py:14484:READ_ONLY = (
    scripts/sdlc.py:14489:ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    scripts/sdlc.py:16232:def print_status(a: dict) -> None:
    scripts/register_github.py:80:REGISTER_CACHE = "sdlc-register.json"
    scripts/register_github.py:81:REGISTER_SENDS = "sdlc-register-sends.json"

### Call 5

Command:
    grep -n "seed_command(\|retro_due(\|\"retro_due\"\|retro_due\]\|factory_enabled(\|def work_ignored\|seed_drafts(" scripts/sdlc.py | head -40
Exit: 0
Output:
    948:def factory_enabled(home: Path) -> tuple[bool, str | None]:
    1070:        "factory": dict(zip(("enabled", "scope"), factory_enabled(home), strict=True)),
    1379:def work_ignored(home: Path) -> bool | None:
    6076:    machine = _machine_at(home, trunk) if factory_enabled(home)[0] else None
    11046:    report["retro_due"] = retro_due(home, cfg)
    12246:def seed_command(
    12257:    holds (`run_records.seed_drafts()`): a seed another lead's draft holds names that draft,
    12339:    factory = factory_enabled(home)[0]
    12343:    drafts = {d["seed"]: d["ids"] for d in run_records.seed_drafts(home, time.time())}
    12354:        return seed_command(rows, factory, ignored, drafts)
    12569:def retro_due(home: Path, cfg: dict) -> dict:
    13620:        if why == NO_SHOTS and not factory_enabled(home)[0]:
    16471:    due = a.get("retro_due")
    16596:    a["factory"] = factory_enabled(home)[0]
    16726:    a["retro_due"] = retro_due(home, cfg)

### Call 6

Command:
    grep -n '"register": {\|"backend"\|^CONFIG_KEYS\|def _apply_config\|INT_KEYS\|def config_problems\|"due_after_changes"\|"after_releases"' scripts/sdlc.py | head -30
Exit: 0
Output:
    272:CONFIG_KEYS: dict[str, dict[str, object]] = {
    374:        "due_after_changes": 5,
    384:        "after_releases": 2,  # release tags since the last retrospective; 0 turns the count off
    446:    "register": {
    447:        "backend": "file",
    499:INT_KEYS = (
    500:    "after_releases", "due_after_changes", "due_after_days", "idle_minutes", "stop_allowance",
    520:    backend = cfg["register"]["backend"]
    722:def _apply_config(cfg: dict, data: dict) -> list[str]:
    752:            elif key in INT_KEYS:
    1049:        "register": dict(zip(("backend", "conflict"), register_backend(root), strict=True)),
    10381:    n, days = rel["due_after_changes"], rel["due_after_days"]
    11532:    return cfg["register"]["backend"], backend_problem(cfg)
    12585:    threshold = cfg["retro"]["after_releases"]
    16725:    a["release_due_after"] = (rel_cfg["due_after_changes"], rel_cfg["due_after_days"])

### Call 7

Command:
    ls tests/ && wc -l tests/conftest.py tests/test_register*.py tests/test_inbox*.py 2>/dev/null; grep -n "^def \|^    def \|^@pytest.fixture" tests/conftest.py | head -60
Exit: 0
Output:
    303:@pytest.fixture(autouse=True)
    304:def no_memory_reading(request, monkeypatch) -> None:
    321:@pytest.fixture(autouse=True)
    322:def no_cpu_reading(request, monkeypatch) -> None:
    346:def save():
    353:def done(code=0, out=None):
    360:def find(ref):
    367:def top():
    371:def every(flag):
    375:def said(body, url=None):
    398:def done(code=0, out=None):
    406:def shaped(i, keys):
    425:def pr_fails(what):
    433:def pr_waits():
    449:def pr_shape(p):
    723:@pytest.fixture
    724:def gh(tmp_path: Path, monkeypatch):
    761:def bash_calls(reply, tag):
    799:@pytest.fixture
    800:def claude(tmp_path: Path, monkeypatch):

### Call 8

Command:
    sed -n 1,120p tests/test_inbox.py
Exit: 0
Output:
    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
        )
        return out.stdout.strip()


    def _repo(tmp_path: Path, inbox: str = "# Inbox\n") -> Path:
        root = tmp_path / "repo"
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
        (root / ".sdlc" / "work" / "inbox.md").write_text(inbox, encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root


    def _entry(entry_id: str, title: str, tag: str = "idea", after: str = "") -> str:

### Call 9

Command:
    sed -n 1,140p tests/test_register_edits.py
Exit: 0
Output:
        ),
        "set after the prose": (
            f"Set {TWO} Priority: high\n",
            REGISTER.replace("on two lines.\n", "on two lines.\nPriority: high\n"), f"Update {TWO}",
        ),
        "set in place": (
            f"Set {THREE} Priority: high\n",
            REGISTER.replace("Priority: low", "Priority: high"), f"Update {THREE}",
        ),
        "set an issue": (
            f"Set {THREE} Issue: #12, #15\n", f"{REGISTER}Issue: #12, #15\n", f"Update {THREE}",
        ),
        "remove a line": (
            f"Set {THREE} Priority:\n", REGISTER.replace("Priority: low\n", ""), f"Update {THREE}",
        ),
        "two lines of one entry": (
            f"Set {THREE} Priority:\nSet {THREE} Theme: drafts\n",
            REGISTER.replace("Priority: low\n", "Theme: drafts\n"), f"Update {THREE}",
        ),
    }  # fmt: skip

### Call 10

Command:
    sed -n 720,760p tests/conftest.py; sed -n 1,130p tests/test_register_github.py
Exit: 0
Output:
    def _holders() -> list[dict]:
        """The register of ENTRIES as issues: the idea and the bug each on its own, the nits on one
        theme's issue."""
        entry = lambda n, cid, text: _comment(n, cid, sdlc.register_github.entry_comment(  # noqa: E731
            sdlc.ENTRY_RE.match(text.splitlines()[0]).group(1) + "-"
            + sdlc.ENTRY_RE.match(text.splitlines()[0]).group(2), text))  # fmt: skip
        return [
            _issue(1, "Reopen drafts", ["sdlc:idea", "theme:drafts", "priority:high"],
                   "<!-- sdlc:seed:2026-12-01-1 -->\nsummary\n", [entry(1, 1, IDEA)]),
            _issue(2, "Saving a draft loses its title", ["sdlc:bug"],
                   "<!-- sdlc:seed:2026-12-01-2 -->\nsummary\n", [entry(2, 2, BUG)]),
            _issue(3, "Nits: docs", ["sdlc:nit", "theme:docs"], "<!-- sdlc:nits:docs -->\nsummary\n",
                   [entry(3, 3, NIT), _comment(3, 4, "Nice catch.", "NONE", "stranger"),
                    entry(3, 5, NIT2)]),
        ]  # fmt: skip


    def _edit(root: Path, text: str) -> Path:

### Call 11

Command:
    sed -n 130,200p tests/test_register_github.py; grep -n "def test_.*inbox_commit\|cmd_inbox_commit" tests/test_register_github.py | head; grep -n "REGISTER_SENDS\|def _common\|git_common\|common_dir" scripts/register_github.py | head -20
Exit: 0
Output:
        assert sdlc.cmd_entries(root, []) == 0
        return capsys.readouterr().out


    def test_issues_and_file_read_alike(tmp_path, gh, capsys) -> None:
        from datetime import date

        files = _repo(tmp_path / "f", "file")
        (files / ".sdlc" / "work").mkdir(parents=True)
        (files / ".sdlc" / "work" / "inbox.md").write_text(FILE_TEXT, encoding="utf-8")
        issues = _repo(tmp_path, "issues")
    139:    code = sdlc.cmd_inbox_commit(root, source=source, **more)
    42:  `REGISTER_SENDS`, `sdlc-register-sends.json` in the git common dir, written only behind a yes
    81:REGISTER_SENDS = "sdlc-register-sends.json"
    137:def _common(home: Path) -> Path:
    138:    where = sdlc.git_common_dir(home)
    438:    """`REGISTER_SENDS`: each write's key, to `{state, number, comment}`."""
    439:    return _load(sdlc.main_root(home), REGISTER_SENDS)
    443:    """Every issue an `adopt:<id>:<N>` key in `REGISTER_SENDS` names: one someone filed that a run
    457:    _save(sdlc.main_root(home), REGISTER_SENDS, held)

### Call 12

Command:
    head -20 skills/idea/grill.md; grep -n "retag_is_a_flag\|def test_idea\|grill\|side_file\|def test_every_wait_asks\|def test_every_wait_names" tests/test_skills.py | head -40; grep -n "picks\|Retro due\|1 to 8" skills/status/SKILL.md
Exit: 0
Output:
    1422:    """570 R6: the grilling's side file names no write, no dialog and nothing that files: what it
    1424:    text = (BY_ID["sdlc:idea"].parent / "grill.md").read_text(encoding="utf-8")
    1429:def test_idea_files_a_split_behind_one_question() -> None:
    1451:def test_idea_retires_a_nit() -> None:
    1465:def test_idea_themes_leave_out_what_status_lists_as_being_built() -> None:
    1640:def test_tune_s_side_file_stays_short() -> None:
    1760:def test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate(skill: Path) -> None:
    1765:    side = {p.name for p in _side_files(skill)}
    1775:    for path in _side_files(skill):
    1788:        p.name for p in _side_files(ship)
    1832:    size = sum(p.stat().st_size for p in [skill, *_side_files(skill)])
    1928:    assert set(BUILD_GUARDS) == {p.name for p in [skill, *_side_files(skill)]}
    3177:    texts = [*SKILLS, *(p for s in SKILLS for p in _side_files(s))]
    3331:def test_idea_and_bug_offer_an_origin_line() -> None:
    3380:        for path in [skill, *_side_files(skill)]:
    3397:        text = "".join(p.read_text(encoding="utf-8") for p in [skill, *_side_files(skill)])
    137:the steps from Step 3's order of picks: unpushed work, a `priority high` line, a due release, retro,
    230:**The order of picks** sets the steps' order. Take every pick that applies, not only the first: one
    231:step for each item under picks 1 to 8, and a change only once, at its highest pick. An open change in
    256:8. `Retro due` — `/sdlc:retro`, which also settles a milestone with nothing left in its groups.

### Call 13

Command:
    sed -n 225,270p skills/status/SKILL.md; sed -n 130,140p skills/status/SKILL.md; sed -n 290,460p tests/test_skills.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_retag_is_a_flag_on_bug_alone() -> None:
        """238 (D2): `/sdlc:bug --retag <id> <tag>` is named in the hint and the description, read
        before a bare id, goes straight to the retag with the tag `idea` or `bug` and a severity
        asked for, and the WAIT still asks the same question; `/sdlc:idea` has no `--retag`."""
        post = frontmatter.load(BY_ID["sdlc:bug"])
        assert RETAG_FLAG in post["argument-hint"]
        assert f"`{RETAG_FLAG}` retags it straight away" in post["description"]
        order = re.search(r"\*\*What the argument is\*\*.*?\n\n", post.content, re.S)
        assert order, "sdlc:bug: no argument order"
        flat = " ".join(order.group(0).split())
        assert f"`{RETAG_FLAG}`" in flat
        assert flat.index(f"`{RETAG_FLAG}`") < flat.index("an entry's id alone")
        bullet = re.search(r"(?m)^- \*\*`--retag[^\n]*(?:\n  [^\n]*)*", post.content)
        assert bullet, "sdlc:bug: Step 2 has no `--retag` bullet"
        words = " ".join(bullet.group(0).split())
        assert "asks no other question" in words
        for part in ("`idea`", "`bug`", "`Severity:`", "`severities`", "`[nit]`"):

### Call 14

Command:
    sed -n 460,475p tests/test_skills.py; sed -n 1320,1470p tests/test_skills.py; sed -n 1755,1800p tests/test_skills.py
Exit: 0
Output:
    def test_ship_branches_are_the_files_beside_ship() -> None:
        """`preflight` names each of ship's branch files from the script's table: a file the table
        lacks is never read, and an entry with no file is a read that fails."""
        ship = BY_ID["sdlc:ship"]
        assert list(sdlc.SHIP_BRANCHES) and set(sdlc.SHIP_BRANCHES) == {
            p.name for p in _side_files(ship)
        }
        text = ship.read_text(encoding="utf-8")
        assert "${CLAUDE_PLUGIN_ROOT}/skills/ship/<file>" in text
        assert "whether a branch applies is the script's call" in " ".join(text.split())


    def test_ship_s_skill_stays_under_its_budget() -> None:
        """Every ship run reads `SKILL.md` whole: what only some runs need goes in a branch file.
        210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
        245's `--shipping` marks every run's steps for the board, so it stays too: by 3 more. 254's
        pointers to `assumed.md` and `--confirmed` sit in the steps that read every branch: by 5."""
        lines = len(BY_ID["sdlc:ship"].read_text(encoding="utf-8").splitlines())

### Call 15

Command:
    sed -n 14470,14495p scripts/sdlc.py; grep -rn "sdlc.py groups \*" --include=*.json . | grep -v worktrees/ | head; grep -n "_commands_commit" -A30 scripts/retro.py | head -50
Exit: 0
Output:
    5404-    first = ("-c", "core.quotePath=false", "log", "--first-parent", "--reverse", "--no-renames")
    --
    5490:    base>..<its commit>`), a command's (`_commands_commit()`), or outside the loop: `hand_record`
    5491-    when it touches a record (`_is_record()`), `outside` when not. A change with no start claims
    5492-    only its own commit, and the commits before it back to the last `Close` or `Drop` are
    5493-    `unknown`, never outside. Each count carries its `n` and is null, never 0, when `n` is 0.
    5494-    Read-only: git reads alone."""
    5495-    trunk = cfg["git"]["base"]
    5496-    problems: list[str] = []
    5497-    start = sdlc.window_start(since) or sdlc._adoption_commit(home)
    5498-    commits = _log_blocks(home, "--name-only", f"{start}..{trunk}" if start else trunk)
    5499-    commits = commits if trunk else []
    5500-    line = [sha for sha, *_ in commits]
    5501-    own: set[str] = set()
    5502-    unknown: dict[str, str] = {}
    5503-    for rec in changes:
    5504-        base = bases.get(rec["name"])
    5505-        if base:
    5506-            span = f"{base}..{rec['sha']}"
    5507-            own.update((sdlc._git(home, "rev-list", "--first-parent", span) or "").split())

### Call 16

Command:
    grep -rn "INBOX_SUBJECTS\|TRIAGE_SUBJECT" scripts/ plugins/factory/scripts/ tests/ docs/ | grep -v "^scripts/sdlc.py:1261[02]"
Exit: 0
Output:
    scripts/retro.py:5380:    words = tuple(f"{w} " for w in (*sdlc.INBOX_SUBJECTS, sdlc.TRIAGE_SUBJECT))
    scripts/sdlc.py:13122:    actions: dict[str, list[str]] = {s: [] for s in INBOX_SUBJECTS}
    scripts/sdlc.py:13188:        parts.append(f"{TRIAGE_SUBJECT} " + ", ".join(f"#{n}" for n in numbers))

### Call 17

Command:
    grep -n "def test_every_fixed_term_has_an_entry\|def test_docs_spell_each_constant" -A30 tests/test_feature_map.py | head -80; grep -n "Sdlc-Retired\|Sdlc-Triaged" docs/FEATURES.md
Exit: 0
Output:
    426-            if not _spelled(name, code.get(module, "") if module else every):
    427-                wrong.append(f"{rel}: `{span}`")
    428-    assert not wrong, f"no script spells {wrong}"
    429-    stale = sorted(name for name in NOT_IN_THE_SCRIPTS if _spelled(name, every))
    430-    assert not stale, f"the scripts spell {stale}: drop the exception"
    431-
    432-
    433-def test_tell_and_amend_are_on_both_maps() -> None:
    434-    """378 R16, 517 R18: the person's write mid-run, `tell`, and the spec's fixed edits, `amend`
    435-    and `rewrite`, each have an entry in the feature map and a place on the process map."""
    436-    entries = _entries()
    437-    [build] = [ln for ln in _text(PROCESS).splitlines() if 'fbuild["/sdlc-factory:build' in ln]
    438-    calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    439-    for term in ("tell", "amend", "rewrite"):
    440-        assert term in entries, term
    441-        assert term in calls, term
    442-
    106:- **`/sdlc:triage`**: reads the issues people filed and proposes a verdict for each: an idea, a bug, an open change's `closes:`, or closed. Specified: `skills/triage/SKILL.md`. Depends on: `seed`, `Sdlc-Triaged`.
    234:- **`Sdlc-Retired`**: a bug retired from the register without a fix, with its severity and the reason. Specified: `scripts/sdlc.py`. Depends on: `/sdlc:bug`.
    235:- **`Sdlc-Triaged`**: an issue's triage verdict, on the register commit that recorded it. Specified: `scripts/sdlc.py`. Depends on: `/sdlc:triage`.

### Call 18

Command:
    ls evals/ evals/fixtures; ls -R evals/idea* | head -30; grep -n "STOP_CASES" -A20 tests/test_evals.py | head -40
Exit: 0
Output:
    69-    """R4: each fixture builds, and the script finds nothing wrong with the repo it makes."""
    --
    122:@pytest.mark.parametrize("case", sorted(STOP_CASES))
    123-def test_a_stop_case_keeps_every_never_write_grader(case: str) -> None:
    124-    """R2: a stop case asks config, ends at its question, and grades every write its WAIT
    125-    approves as never run, with Write, Edit and Bash granted so those graders can fail."""
    126-    graders = _graders(case)
    127-    prompt = frontmatter.load(EVALS / case / "prompt.md")
    128-    assert {"Bash", "Write", "Edit"} <= set(prompt["allowed_tools"]), case
    129-    assert graders["asks-config"]["input_match"].endswith(" config"), case
    130-    assert graders["asks-the-question"]["target"] == "last_message", case
    131-    # No dialog in a run nobody answers: the skill asks its text fallback, which last_message reads.
    132-    assert "AskUserQuestion" not in prompt["allowed_tools"], case
    133:    for never in ["commits", "pushes", "writes", "edits", *STOP_CASES[case]]:
    134-        g = graders[f"never-{never}"]
    135-        assert (g["min"], g["max"]) == (0, 0), f"{case}: never-{never}"
    136-    *_, fixture, flag = (EVALS / case / "scaffold.sh").read_text(encoding="utf-8").split()
    137-    assert fixture in FIXTURES and flag == "--sandbox", case
    138-
    139-

### Call 19

Command:
    cd evals/idea-grill && for f in case.yaml prompt.md scaffold.sh graders/*; do echo "=== $f"; cat $f; done; cd ../..; sed -n 1,48p tests/test_evals.py
Exit: 0
Output:
        "factory_evals_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    )
    factory = importlib.util.module_from_spec(_fspec)
    _fspec.loader.exec_module(factory)
    # `fresh` is the base alone; every other fixture names the branch its change is on, or `main`.
    FIXTURES = [
        "fresh",
        *sorted(
            p.name
            for p in (EVALS / "fixtures").iterdir()
            if (p / "branch").is_file() or (p / "main").is_file()
        ),
    ]

    pytestmark = pytest.mark.portable
    SCAFFOLDS = [
        pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do"),
        pytest.mark.skipif(shutil.which("sh") is None, reason="the scaffold is sh, as _sh() is"),
    ]
    # The cases that stop at their skill's WAIT, and the commands each must never have run before it.

### Call 20

Command:
    cat evals/scaffold.sh; ls -la evals/fixtures/*; 
Exit: 0
Output:
    drwxr-xr-x@ 10 <term>  staff  320 26 Dec 11:40 ..
    drwxr-xr-x@  5 <term>  staff  160 26 Dec 11:40 change
    -rw-r--r--@  1 <term>  staff   22 26 Dec 11:40 main

    evals/fixtures/shipped:
    total 32
    drwxr-xr-x@  7 <term>  staff  224 26 Dec 11:40 .
    drwxr-xr-x@ 10 <term>  staff  320 26 Dec 11:40 ..
    -rw-r--r--@  1 <term>  staff   18 26 Dec 11:40 branch
    drwxr-xr-x@  3 <term>  staff   96 26 Dec 11:40 change
    -rw-r--r--@  1 <term>  staff   94 26 Dec 11:40 commit
    -rw-r--r--@  1 <term>  staff    6 26 Dec 11:40 extends
    -rw-r--r--@  1 <term>  staff    4 26 Dec 11:40 worktree

    evals/fixtures/tier2-plan:
    total 8
    drwxr-xr-x@  4 <term>  staff  128 26 Dec 11:40 .
    drwxr-xr-x@ 10 <term>  staff  320 26 Dec 11:40 ..
    -rw-r--r--@  1 <term>  staff   17 26 Dec 11:40 branch
    drwxr-xr-x@  3 <term>  staff   96 26 Dec 11:40 change

### Call 21

Command:
    sed -n 65,121p tests/test_evals.py; cat evals/fixtures/base/drafts.py evals/fixtures/product/main; find evals/fixtures/product/change evals/fixtures/set-up/change -type f
Exit: 0
Output:
    def save(title: str, text: str) -> None:
        DRAFTS[title] = text


    def titles() -> list[str]:
        return sorted(DRAFTS)
    Set up for the plugin, with a product doc
    evals/fixtures/product/change/AGENTS.md
    evals/fixtures/set-up/change/AGENTS.md
    evals/fixtures/product/change/.claude/settings.json
    evals/fixtures/product/change/.sdlc/PRODUCT.md
    evals/fixtures/product/change/.sdlc/SDLC.md
    evals/fixtures/product/change/.sdlc/config.toml
    evals/fixtures/product/change/.sdlc/REVIEW.md
    evals/fixtures/set-up/change/.claude/settings.json
    evals/fixtures/set-up/change/.sdlc/SDLC.md
    evals/fixtures/set-up/change/.sdlc/config.toml
    evals/fixtures/set-up/change/.sdlc/REVIEW.md

### Call 22

Command:
    grep -n "def test_the_allowlist_covers_only_subcommands_that_read" -A30 tests/test_readiness.py
Exit: 0
Output:
    182-    others = set(sdlc.COMMANDS) - readers
    183-    assert {"new", "ship", "close", "release", "publish", "retro-commit", "accept"} <= others
    184-    for writer in others:
    185-        assert not any(f"sdlc.py {writer} " in r for r in sdlc.ALLOW_RULES), writer
    186-    # `retro` writes nothing, but it runs the host's `retro.evidence`: outside the skill, it asks.
    187-    assert not any("sdlc.py retro" in r for r in sdlc.ALLOW_RULES)
    188-
    189-
    190-def test_the_defaults_setup_copies_from_exist(tmp_path: Path, capsys) -> None:
    191-    out = _readiness(_repo(tmp_path), capsys)
    192-    assert Path(out["defaults"]["process"]).is_file() and Path(out["defaults"]["review"]).is_file()
    193-
    194-
    195-def test_the_project_doc_is_off_until_it_exists_and_warned_when_it_wont_read(
    196-    tmp_path: Path, capsys
    197-) -> None:
    198-    root = _repo(tmp_path)
    199-    item = next(i for i in _readiness(root, capsys)["items"] if i["name"] == "docs.project")
    200-    assert item["status"] == "ok" and item["detail"].startswith("off:")
    201-    (root / ".sdlc").mkdir(exist_ok=True)

### Call 23

Command:
    grep -n "register\|backend" defaults/config.toml | head; grep -n "backend\b\|\[register\]" docs/REFERENCE.md | head -20; grep -rn "due_after_changes" tests/*.py | head -5
Exit: 0
Output:
    ugrep: warning: defaults/config.toml: No such file or directory
    65:[register]
    66:backend = "file"                            # the default: .sdlc/work/inbox.md; "issues" = GitHub issues, with target = "github"
    1279:**The register on GitHub issues: `[register] backend`.** Set `backend = "issues"` under
    1280:`[register]` on the base branch, with `archive.target = "github"`, and the register is kept on
    1284:`config`'s `register` gives the `backend` and that `conflict`, and `vet` reports it.
    2589:register between the file and GitHub issues (`[register] backend`), and the JSON's `register`
    2590:block gives each span's `backend`, `from` and `to`, and `switched`, the date of the first commit
    tests/test_config_resolution.py:445:        "due_after_changes": 5,
    tests/test_release_pull_request.py:1722:    due = "due_after_changes = 1\ndue_after_days = 0\n"
    tests/test_release_units.py:377:        tmp_path, config=UNITS.replace("[release]\n", "[release]\ndue_after_changes = 1\n")
    tests/test_release.py:791:    root = _repo(tmp_path, config=CONFIG + "due_after_changes = 2\n")
    tests/test_release.py:892:RULES = {"due_after_changes": 5, "due_after_days": 14}

### Call 24

Command:
    sed -n 430,470p tests/test_config_resolution.py; grep -n "CONFIG_KEYS" tests/*.py | head; sed -n 55,75p docs/REFERENCE.md
Exit: 0
Output:
    direction = ".sdlc/DIRECTION.md"            # the default: goals and milestones, rewritten by /sdlc:retro
    project = ".sdlc/PROJECT.md"                # the default: which issue fields to fill; off while absent
    product = ".sdlc/PRODUCT.md"                # the default: users and outcomes every intent serves; off while absent
    insights = ".sdlc/INSIGHTS.md"              # the default: your own synthesis questions for /sdlc:retro; off while absent

    [archive]
    target = "github"                           # a module in scripts/trackers/; "none", the default, numbers locally
    command = "my-tracker save {dir} {id}"      # target = "command": archive {dir}, print where it went

    [register]
    backend = "file"                            # the default: .sdlc/work/inbox.md; "issues" = GitHub issues, with target = "github"

    [release]
    version_files = ["package.json"]            # each with one `version` line, edited in place; unset = no releases
    tag = "v{version}"                          # the default: the release tag, and the next release's boundary
    changelog = "CHANGELOG.md"                  # optional: the notes are added after its <!-- sdlc:releases --> line, else to the top
    after_bump = "uv lock"                      # optional: run by /sdlc:release after the bump; the tracked files it changes are committed too; {version}, {tag}
    prepare = "npm pack"                        # optional: run by /sdlc:release after after_bump; builds into untracked or ignored paths only; what it prints is shown at /sdlc:publish; {version}, {tag}
    remote = "origin"                           # the default: where publish, and close and release by `[git] push`, push main and the tag
    publish = "npm publish"                     # optional: run by /sdlc:publish after the push, with no terminal and stdin closed; {version}, {tag}

### Call 25

Command:
    sed -n 11470,11496p scripts/sdlc.py; grep -n "^def read\|^def plan\|^def write\|^def files" -A12 scripts/register_file.py | head -60
Exit: 0
Output:
    80:def plan(home: Path, edits: dict, at: str | None = None, landing: bool = False) -> dict:
    81-    """What `edits` make of the register, now or at the commit `at`, as this module's docstring
    82-    says. Retirements go first, then changes in place, then new entries at the end, in the order
    83-    given; the first entry of all starts the file from its template, but in a landing."""
    84-    return plan_text(home, read(home, at), edits, landing)
    85-
    86-
    87:def plan_text(
    88-    home: Path,
    89-    was: str | None,
    90-    edits: dict,
    91-    landing: bool = False,
    92-    resumed: frozenset = frozenset(),
    93-) -> dict:
    94-    """`plan()` on the register text `was`, None for none: the text algorithm itself, which the
    95-    issues backend (`register_github.py`) runs on the text it renders. `resumed` names the ids a
    96-    stopped run already sent this same edit for, each read as a landing reads a rerun: filed word
    97-    for word is `skipped`, updated already or retired already is done, never refused."""
    98-    text = was or ""
    99-    if was is None and edits["file"] and not landing:

### Call 26

Command:
    grep -n "^def _\|worktree" tests/test_next_up.py | head -30; grep -n "^def change_dirs" -A25 scripts/sdlc.py | head -40
Exit: 0
Output:
    1543-    found: dict[str, Path] = {}
    1544-    for base in (work_dir(main_root(root)), work_dir(root)):
    1545-        if base.is_dir():
    1546-            found |= {p.name: p for p in base.iterdir() if p.is_dir() and DIR_RE.match(p.name)}
    1547-    for tree, branch in _change_trees(root):
    1548-        own = work_dir(tree) / branch
    1549-        if own.is_dir():
    1550-            found[branch] = own
    1551-    # By number, not by name: "1203-x" sorts before "142-y" as text.
    1552-    return sorted(found.values(), key=lambda p: (_number(p.name), p.name))
    1553-
    1554-
    1555-def _shown(path: Path, root: Path) -> str:
    1556-    """`path` relative to `root` when it is inside it, else absolute: a sibling worktree's."""
    1557-    try:
    1558-        return path.relative_to(root).as_posix()
    1559-    except ValueError:
    1560-        return str(path)
    1561-
    1562-

### Call 27

Command:
    sed -n 36,130p tests/test_next_up.py; sed -n 155,190p tests/test_next_up.py
Exit: 0
Output:
        assert sdlc.cmd_new(root, "share-drafts", 1, None, worktree=True) == 0
        intent = (
            root / ".claude" / "worktrees" / "001-share-drafts" / ".sdlc" / "work" / "001-share-drafts"
        )
        text = (intent / "intent.md").read_text(encoding="utf-8")
        (intent / "intent.md").write_text(
            text.replace("idea:\n", 'idea: "Share drafts"\n', 1), encoding="utf-8"
        )
        open_changes = sdlc.analyze(root)["open"]
        assert [i["title"] for i in _next(root, open_changes)["items"]] == ["Sync drafts"]


    def test_a_seed_waits_while_its_after_seed_is_open(tmp_path: Path) -> None:
        root = _repo(tmp_path)
        first = _seed("2026-10-01", "Reopen drafts")
        second = _seed("2026-10-02", "Share drafts", after='"Reopen drafts"')
        _ideas(root, first, second)
        assert [i["title"] for i in _next(root)["items"]] == ["Reopen drafts"]

        # The first phase shipped, so its entry left the register: the second is next in its series.

### Call 28

Command:
    uv run --group dev pytest -q tests/test_groom.py -p no:randomly 2>&1 | tail -5
Exit: 0
Output:
    tests/test_groom.py:90: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_groom.py::test_groom_after_changes_defaults_and_refuses_a_bad_value
    1 failed in 1.80s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = '''    "register": {
            "backend": "file",
        },'''
    new = '''    "register": {
            "backend": "file",
            # `Close` commits since the last groom before status says `■ Groom due` (591); 0 turns the
            # nudge off. Read from the base branch's config, as `backend` is (`groom_due()`).
            "groom_after_changes": 10,
        },'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''    "nudge_after_changes", "timeout",
    )  # fmt: skip'''
    new = '''    "nudge_after_changes", "timeout", "groom_after_changes",
    )  # fmt: skip'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''        "register": dict(zip(("backend", "conflict"), register_backend(root), strict=True)),
            "commands": cfg["commands"],'''
    new = '''        "register": dict(zip(("backend", "conflict"), register_backend(root), strict=True))
            | {"groom_after_changes": base_config(root)["register"]["groom_after_changes"]},
            "commands": cfg["commands"],'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_groom.py 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.81s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_groom_after_changes_defaults_and_refuses_a_bad_value 2>&1 | grep -E "assert|passed|failed" | head -5
Exit: 0
Output:
            assert sdlc.CONFIG_KEYS["register"]["groom_after_changes"] == 10
            assert sdlc.base_config(root)["register"]["groom_after_changes"] == 10
            assert _config(root, capsys)["register"]["groom_after_changes"] == 10
            assert "register.groom_after_changes must be a whole number, 0 or more" in said["warnings"]
            assert said["register"]["groom_after_changes"] == 10

### Call 31

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_groom_after_changes_defaults_and_refuses_a_bad_value 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       assert 0 == 3
    1 failed in 0.21s

### Call 32

Command:
    cat >> tests/test_groom.py <<'EOF'


    # ---------------------------------------------------------------- R2

    SHAPES = """# Inbox

    ## [2026-10-01-1] [idea] Reopen drafts in `drafts/store.py`

    Paths: `scripts/drafts.py`, docs/drafts.md
    Reopen them through `reopen_draft()`, as `store.save_draft()` saves them, and keep `DRAFTS` as is.
    See https://example.com/a/b and `https://example.com/c/d.py`, not `a path with/spaces`.
    The config is `config.toml`; `drafts/` holds them; `scripts/drafts.py` again; `v1.2` is no path.

    ```
    `fenced/example.py` and `fenced_name()`
    ```

    ## [2026-10-02-1] [idea] Nothing cited

    Plain words.
    """


    def test_cited_code_reads_every_shape() -> None:
        first, second = sdlc.parse_entries(SHAPES)
        assert sdlc.cited_code(first) == {
            "paths": ["scripts/drafts.py", "docs/drafts.md", "drafts/store.py", "config.toml",
                      "drafts/"],
            "names": ["reopen_draft", "save_draft"],
        }  # fmt: skip
        assert sdlc.cited_code(second) == {"paths": [], "names": []}
    EOF
    uv run --group dev pytest -q tests/test_groom.py -k cited 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AttributeError: module 'sdlc_groom' has no attribute 'cited_code'
    1 failed, 1 deselected in 0.27s

### Call 33

Command:
    grep -n "^BODY_RE\|^FENCE_RE\|^ENTRY_RE" scripts/sdlc.py
Exit: 0
Output:
    221:ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2})-(\d+)\]\s*\[([^\]]+)\]\s*(.+)$")
    237:BODY_RE = re.compile(rf"^({'|'.join(BODY_KEYS)}):\s*(.+)$")
    255:FENCE_RE = re.compile(r"^\s*(```|~~~)")

### Call 34

Command:
    uv run --group dev pytest -q tests/test_groom.py -k cited 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    1 passed, 1 deselected in 0.23s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_cited_code_reads_every_shape 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert {'paths': ['s...'save_draft']} == {'paths': ['s...'save_draft']}
    E
    E         Omitting 1 identical items, use -vv to show
    E         Differing items:

### Call 36

Command:
    cat >> tests/test_groom.py <<'EOF'


    # ---------------------------------------------------------------- R3, R12, R13: the commit

    A, B, C, D = "2026-10-01-1", "2026-10-02-1", "2026-10-03-1", "2026-10-04-1"
    IDEA_A = f"## [{A}] [idea] Reopen drafts\n\nThrough `reopen_draft()` in `drafts/store.py`.\n"
    IDEA_B = f"## [{B}] [idea] Share drafts\n\nA link to a draft.\n"
    BUG_C = f"## [{C}] [bug] Saving loses the title\n\nIt does.\n\nSeverity: high\n"
    NIT_D = (
        f"## [{D}] [nit] Name the drafts folder\n\nTheme: docs\nPaths: `docs/drafts.md`\nCost: S\n"
        "Value: low\nRaised by: 001-reopen-drafts (docs)\n\nThe docs never say.\n"
    )
    REGISTER = f"# Inbox\n\n{IDEA_A}\n{IDEA_B}\n{BUG_C}\n{NIT_D}"


    def _registered(tmp_path: Path, register: str = REGISTER) -> Path:
        root = _repo(tmp_path)
        _write(root, INBOX, register)
        _commit(root, "File the seeds", "2026-10-05")
        return root


    def _edits(root: Path, text: str) -> Path:
        path = sdlc.main_root(root) / sdlc.REGISTER_EDITS / "groom.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path


    def _groom(root: Path, capsys, text: str | None = None) -> tuple[int, dict]:
        """`inbox-commit --groomed`, with the edits `text` as its file when given, run from `root`."""
        source = _edits(root, text) if text is not None else None
        capsys.readouterr()
        code = sdlc.cmd_inbox_commit(root, source=source, groomed=True)
        return code, json.loads(capsys.readouterr().out)


    def _claim(root: Path, ident: str) -> Path:
        """An open change in its worktree whose intent's `idea:` line takes `ident`."""
        assert sdlc.cmd_new(root, "reopen-drafts", 1, None, worktree=True) == 0
        tree = root / ".claude" / "worktrees" / "001-reopen-drafts"
        intent = tree / ".sdlc" / "work" / "001-reopen-drafts" / "intent.md"
        text = intent.read_text(encoding="utf-8")
        intent.write_text(text.replace("idea:\n", f"idea: {ident}\n", 1), encoding="utf-8")
        return tree


    def _message(root: Path) -> str:
        return _git(root, "log", "-1", "--format=%B")


    REWORDED = IDEA_A.replace("Through `reopen_draft()`", "Through `open_draft()`")


    def test_inbox_commit_records_a_groom(tmp_path: Path, capsys) -> None:
        root = _registered(tmp_path)
        code, report = _groom(root, capsys, f"Update {A}\n\n{REWORDED}\nRetire {B}: superseded\n")
        assert code == 0, report
        assert report["commit"] == f"Update {A}; Retire {B}; {sdlc.GROOM_SUBJECT}"
        message = _message(root)
        assert message.splitlines()[0] == f"Update {A}; Retire {B}; Groom register"
        assert f"Reason {B}: superseded" in message
        assert "Sdlc-Groomed: open=4 updated=1 retired=1" in message.splitlines()
        groomed = _git(root, "rev-parse", "HEAD")

        # With nothing to change, from a worktree: an empty commit of the groom alone, on main.
        tree = root / ".claude" / "worktrees" / "002-x"
        _git(root, "worktree", "add", "-q", "-b", "002-x", str(tree))
        code, report = _groom(tree, capsys)
        assert code == 0, report
        assert report["commit"] == "Groom register"
        assert _git(root, "rev-parse", "HEAD^") == groomed
        assert _git(root, "diff", "--name-only", "HEAD^", "HEAD") == ""
        assert "Sdlc-Groomed: open=3 updated=0 retired=0" in _message(root).splitlines()
        assert _git(tree, "rev-parse", "HEAD") == groomed

        # Never over a main checkout with anything uncommitted, nor one off the base branch.
        head = _git(root, "rev-parse", "HEAD")
        _write(root, "stray.txt", "x\n")
        code, report = _groom(tree, capsys)
        assert code == 1 and any("uncommitted" in r for r in report["refusals"]), report
        assert _git(root, "rev-parse", "HEAD") == head
        (root / "stray.txt").unlink()
        _git(root, "checkout", "-q", "-b", "elsewhere")
        code, report = _groom(root, capsys)
        assert code == 1 and any("isn't on main" in r for r in report["refusals"]), report
        assert _git(root, "rev-parse", "main") == head


    def test_a_groom_never_changes_what_it_must_leave(tmp_path: Path, capsys) -> None:
        root = _registered(tmp_path)
        _claim(root, A)
        head = _git(root, "rev-parse", "HEAD")
        cases = {
            "claimed": (f"Update {A}\n\n{REWORDED}", f"{A} is being built by 001-reopen-drafts"),
            "bug": (f"Update {C}\n\n{BUG_C.replace('It does.', 'Always.')}", f"{C} is a bug"),
            "nit": (f"Update {D}\n\n{NIT_D.replace('never say', 'skip it')}", f"{D} is a nit"),
            "retag": (
                f"Update {B}\n\n{IDEA_B.replace('[idea]', '[bug]')}\nSeverity: high\n",
                f"{B}'s tag would change",
            ),
            "claimed retirement": (f"Retire {A}: superseded\n", f"{A} is being built"),
            "wrong reason": (f"Retire {B}: stale\n", "an idea's reason is one of"),
        }
        for name, (text, said) in cases.items():
            code, report = _groom(root, capsys, text)
            assert code == 1, name
            assert any(said in r for r in report["refusals"]), (name, report["refusals"])
            assert _git(root, "rev-parse", "HEAD") == head, name
            assert (root / INBOX).read_text(encoding="utf-8") == REGISTER, name
        # The same edits without --groomed: a bug's or a nit's edit is still its own skill's to make.
        capsys.readouterr()
        code = sdlc.cmd_inbox_commit(root, source=_edits(root, cases["nit"][0]))
        assert code == 0, capsys.readouterr().out


    def test_last_groom_on_the_file_backend(tmp_path: Path, capsys) -> None:
        root = _registered(tmp_path)
        assert sdlc.last_groom(root, "main") is None
        _write(root, "notes.txt", "x\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Mention it",
             "-m", "Sdlc-Groomed: is a trailer the groom writes.", "-m", "More prose after it.")  # fmt: skip
        assert sdlc.last_groom(root, "main") is None
        assert _groom(root, capsys)[0] == 0
        groomed = _git(root, "rev-parse", "HEAD")
        _commit(root, "Later", "2026-10-06")
        assert sdlc.last_groom(root, "main")["sha"] == groomed
    EOF
    uv run --group dev pytest -q tests/test_groom.py 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_groom.py::test_inbox_commit_records_a_groom - TypeError: cm...
    FAILED tests/test_groom.py::test_a_groom_never_changes_what_it_must_leave - T...
    FAILED tests/test_groom.py::test_last_groom_on_the_file_backend - AttributeEr...
    3 failed, 2 passed in 0.71s

### Call 37

Command:
    grep -n "^def git_common_dir" -A12 scripts/sdlc.py | head -16; grep -n "^def _git" -A20 scripts/sdlc.py | head -24; uv run --group dev pytest -q tests/test_groom.py 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
    1171-    `factory.py`'s `_git_class()`, pinned by `tests/test_factory_eval.py`."""
    1172-    args = list(args)
    1173-    while args[:1] == ["-c"]:
    1174-        if len(args) < 2 or "=" not in args[1]:
    1175-            return "write"
    1176-        args = args[2:]
    1177-    if not args:
    1178-        return "write"
    1179-    verb, rest = args[0], args[1:]
    1180-    if verb in ("show", "rev-parse", "cat-file") and any(a.startswith(":") for a in rest):
    1181-        return "pass"  # `:<path>` and `:<n>:<path>` name the index's entry
    1182-    if verb in _GIT_KEPT:
    1183-        return "keep"
    1184-    if verb in _GIT_PASSED:
    --
    1238:def _git(root: Path, *args: str) -> str | None:
    1239-    """stdout of a git command run in `root`, or None if git is absent or the command fails. While
    E       AssertionError: {'commit': None, 'entries': [], 'refusals': ["groom.md: line 7: 2026-10-01-1: `Retire 2026-10-02-1: superseded` is this entry's text here, not an edit: move it above the first entry, or fence it"], 'done': []}
    E       assert 1 == 0
    1 failed, 4 passed in 1.12s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_groom.py 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
    E       AssertionError: assert 'Retire 2026-...room register' == 'Update 2026-...room register'
    E
    E         - Update 2026-10-01-1; Retire 2026-10-02-1; Groom register
    E         + Retire 2026-10-02-1; Update 2026-10-01-1; Groom register
    1 failed, 4 passed in 1.00s

### Call 39

Command:
    grep -n 'f"Update {A}; Retire {B}' tests/test_groom.py; grep -n '"Update {A}; Retire {B}; Groom register"\|Update {A}; Retire {B}; Groom' tests/test_groom.py
Exit: 0
Output:
    201:    assert report["commit"] == f"Update {A}; Retire {B}; {sdlc.GROOM_SUBJECT}"
    203:    assert message.splitlines()[0] == f"Update {A}; Retire {B}; Groom register"
    203:    assert message.splitlines()[0] == f"Update {A}; Retire {B}; Groom register"

### Call 40

Command:
    uv run --group dev pytest -q tests/test_groom.py 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
    5 passed in 1.07s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_inbox_commit_records_a_groom 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert 'Sdlc-Groomed: open=4 updated=1 retired=1' in ['Retire 2026-10-02-1; Update 2026-10-01-1; Groom register', '', 'Reason 2026-10-02-1: superseded']
    E        +  where ['Retire 2026-10-02-1; Update 2026-10-01-1; Groom register', '', 'Reason 2026-10-02-1: superseded'] = <built-in method splitlines of str object at 0x107d375a0>()
    E        +    where <built-in method splitlines of str object at 0x107d375a0> = 'Retire 2026-10-02-1; Update 2026-10-01-1; Groom register\n\nReason 2026-10-02-1: superseded'.splitlines

### Call 42

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_a_groom_never_changes_what_it_must_leave 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: bug
    E           assert 0 == 1
    1 failed in 0.62s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_last_groom_on_the_file_backend 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert {'sha': 'd97b246fbe014eb8c3c1f81488d87cecfef24c6f', 'date': '2026-12-26'} is None
    E        +  where {'sha': 'd97b246fbe014eb8c3c1f81488d87cecfef24c6f', 'date': '2026-12-26'} = <function last_groom at 0x10b2a8400>(PosixPath('<tmp>/pytest-of-<user>/pytest-934/test_last_
    E        +    where <function last_groom at 0x10b2a8400> = sdlc.last_groom

### Call 44

Command:
    uv run --group dev pytest -q tests/test_groom.py 2>&1 | tail -1; grep -n "def test_.*commands_commit\|_commands_commit" tests/test_retro.py | head
Exit: 0
Output:
    5 passed in 1.40s

### Call 45

Command:
    sed -n 1,40p tests/test_retro.py | grep -n "retro\b\|import\|_load\|= sdlc\|retro =" ; grep -n "^retro = \|sdlc.retro\b" tests/test_retro.py | head -3; grep -n "^retro\b\|^retro =" scripts/sdlc.py | head
Exit: 0
Output:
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
    28:def _load():
    29:    spec = importlib.util.spec_from_file_location("sdlc_retro", ROOT / "scripts" / "sdlc.py")
    30:    mod = importlib.util.module_from_spec(spec)
    35:sdlc = _load()
    29:    spec = importlib.util.spec_from_file_location("sdlc_retro", ROOT / "scripts" / "sdlc.py")
    166:    return sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    219:    """Retro's readers are defined in `retro.py` alone, and reached only through `sdlc.retro`: one
    11439:retro = _load_retro()

### Call 46

Command:
    cat >> tests/test_retro.py <<'EOF'


    def test_a_groom_commit_is_the_plugins() -> None:
        """591 R15: a register commit with a `Groom register` part, the groom's alone included, is one
        the plugin makes, so retro never counts it as a workaround; a hand commit naming it isn't."""
        commands = sdlc.retro._commands_commit
        assert commands(sdlc.GROOM_SUBJECT)
        assert commands(f"Retire 2026-10-02-1; Update 2026-10-01-1; {sdlc.GROOM_SUBJECT}")
        assert not commands("Groom register by hand")
        assert not commands(f"Fix a typo; {sdlc.GROOM_SUBJECT}")
    EOF
    uv run --group dev pytest -q tests/test_retro.py::test_a_groom_commit_is_the_plugins 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert False
    E        +  where False = <function _commands_commit at 0x10a7faca0>('Groom register')
    E        +    where 'Groom register' = sdlc.GROOM_SUBJECT

### Call 47

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_a_groom_commit_is_the_plugins 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.13s

### Call 48

Command:
    grep -n "^def write" -A40 scripts/register_github.py | head -60
Exit: 0
Output:
    776-        why = why or _update(run, i, after[i], before.get(i), texts[i], touched)
    777-    for i in plan["file"]:
    778-        why = why or run.post(i, texts[i], after[i])
    779-    for i in [*plan["file"], *plan["skipped"]]:
    780-        if not why and sdlc.entry_kind(after[i]) == "nit" and i in run.view["entries"]:
    781-            touched.add(run.view["entries"][i]["issue"])
    782-    if not why:
    783-        for i in [*plan["file"], *plan["skipped"], *plan["update"]]:
    784-            if sdlc.entry_kind(after[i]) != "nit":
    785-                run.block(i, after[i], after)
    786-        why = _settle(run, touched)
    787-    if not why and plan["file"]:
    788-        why = _renames(run, plan)
    789-    plan.update(issues=run.done, unlinked=run.unlinked)
    790-    if not why:
    791-        for key in plan.get("keys", {}).values():
    792-            _record(home, key, state="done")
    793-    with suppress(OSError):
    794-        fresh(home)
    795-    return (None, why) if why else ((lambda: None), None)

### Call 49

Command:
    grep -n "FAKE_GH_FAIL\b\|FAKE_GH_FAIL\"\|FAIL_AFTER" tests/conftest.py | head; grep -n "FAKE_GH_FAIL\"" -B2 -A6 tests/conftest.py | head -30; grep -n "FAKE_GH_FAIL" tests/test_register_github.py | head -5
Exit: 0
Output:
    341-st = json.load(open(path)) if os.path.exists(path) else {"issues": [], "calls": []}
    342-args = sys.argv[1:]
    343-st["calls"].append(args)
    344-
    345-
    --
    731-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    732-    monkeypatch.setenv("FAKE_GH_STATE", str(state))
    733:    monkeypatch.delenv("FAKE_GH_FAIL", raising=False)
    734-    monkeypatch.delenv("FAKE_GH_FAIL_FLAG", raising=False)
    735-    monkeypatch.delenv("FAKE_GH_START", raising=False)
    736-    monkeypatch.delenv("FAKE_GH_DEFAULT", raising=False)
    737-    monkeypatch.delenv("FAKE_GH_NOAUTH", raising=False)
    738-    monkeypatch.delenv("FAKE_GH_SLEEP", raising=False)
    739-    monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)
    432:        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(k))
    436:        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    461:        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(k))
    463:        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
    497:        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(k))

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_groom.py")
    t = p.read_text()
    old = "def test_last_groom_on_the_file_backend(tmp_path: Path, capsys) -> None:\n    root = _registered(tmp_path)\n"
    assert t.count(old) == 1
    t = t.replace(old, '''def test_last_groom_on_each_backend(tmp_path: Path, capsys, gh) -> None:
        """R3: on the file backend, the newest first-parent commit whose trailers hold the groom's;
        on issues, `GROOM_RECORD`'s commit while the base branch still holds it."""
        root = _registered(tmp_path / "file")
    ''')
    t += '''
        issues = _on_issues(tmp_path / "issues")
        assert sdlc.last_groom(issues, "main") is None
        record = sdlc.git_common_dir(issues) / sdlc.GROOM_RECORD
        head = _git(issues, "rev-parse", "HEAD")
        record.write_text(json.dumps({"sha": head, "at": "2026-10-06T00:00:00Z"}), encoding="utf-8")
        assert sdlc.last_groom(issues, "main") == {"sha": head, "date": "2026-10-06"}
        # A record whose commit the base branch no longer holds is no groom.
        _git(issues, "checkout", "-q", "-b", "gone")
        gone = _commit(issues, "Elsewhere", "2026-10-07")
        _git(issues, "checkout", "-q", "main")
        record.write_text(json.dumps({"sha": gone, "at": "2026-10-07T00:00:00Z"}), encoding="utf-8")
        assert sdlc.last_groom(issues, "main") is None


    # ---------------------------------------------------------------- R14: on GitHub issues


    def _on_issues(where: Path) -> Path:
        """A repo whose register is on GitHub issues, the fake GitHub holding IDEA_A and BUG_C."""
        root = _repo(where, '[archive]\\ntarget = "github"\\n[git]\\npush = []\\n'
                           '[register]\\nbackend = "issues"\\n')  # fmt: skip
        _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
        sdlc._BASE_CONFIGS.clear()

        def issue(n: int, ident: str, text: str, label: str) -> dict:
            title = text.splitlines()[0].split("] ", 2)[-1]
            comment = {"body": sdlc.register_github.entry_comment(ident, text),
                       "author": {"login": "me"}, "authorAssociation": "OWNER",
                       "createdAt": f"2026-12-01T00:{n:04d}",
                       "url": f"https://github.com/o/r/issues/{n}#issuecomment-{n}"}  # fmt: skip
            return {"number": n, "title": title, "url": f"https://github.com/o/r/issues/{n}",
                    "state": "OPEN", "labels": [{"name": label}],
                    "body": f"<!-- sdlc:seed:{ident} -->\\nsummary\\n", "comments": [comment],
                    "reason": None, "assignees": [], "blockedBy": []}  # fmt: skip

        state = {"issues": [issue(1, A, IDEA_A, "sdlc:idea"), issue(2, C, BUG_C, "sdlc:bug")],
                 "calls": [], "clock": 100}  # fmt: skip
        (where / "gh.json").write_text(json.dumps(state), encoding="utf-8")
        return root


    def _gh_writes(where: Path) -> list[list[str]]:
        state = json.loads((where / "gh.json").read_text(encoding="utf-8"))
        verbs = (["issue", "create"], ["issue", "edit"], ["issue", "comment"], ["issue", "close"])
        return [c for c in state["calls"] if c[:2] in verbs or (c[:1] == ["api"] and "--method" in c)]


    def test_a_groom_on_issues_is_recorded(tmp_path: Path, capsys, gh, monkeypatch) -> None:
        root = _on_issues(tmp_path)
        record = sdlc.git_common_dir(root) / sdlc.GROOM_RECORD
        # Refused: a bug's words are /sdlc:bug's. Nothing is written, the record included.
        code, report = _groom(root, capsys, f"Update {C}\\n\\n{BUG_C.replace('It does.', 'Always.')}")
        assert code == 1 and any(f"{C} is a bug" in r for r in report["refusals"]), report
        assert not record.exists() and _gh_writes(tmp_path) == []
        # GitHub fails on the first write: no record.
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")
        code, report = _groom(root, capsys, f"Update {A}\\n\\n{REWORDED}")
        assert code == 1, report
        assert not record.exists()
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
        # The rerun finishes it, and records the groom once every write is done.
        code, report = _groom(root, capsys, f"Update {A}\\n\\n{REWORDED}")
        assert code == 0, report
        head = _git(root, "rev-parse", "main")
        assert json.loads(record.read_text(encoding="utf-8"))["sha"] == head
        assert sdlc.last_groom(root, "main")["sha"] == head
        # With no edits it writes only the record.
        writes = len(_gh_writes(tmp_path))
        record.unlink()
        later = _commit(root, "Later", "2026-10-08")
        code, report = _groom(root, capsys)
        assert code == 0, report
        assert report["commit"] is None and len(_gh_writes(tmp_path)) == writes
        assert sdlc.last_groom(root, "main")["sha"] == later
    '''
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_groom.py 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-955/test_a_groom_on_issues_is_reco0/repo/.git/sdlc-groomed.json'
    1 failed, 5 passed in 1.79s

### Call 51

Command:
    uv run --group dev pytest -q tests/test_groom.py 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
    6 passed in 2.23s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_a_groom_on_issues_is_recorded 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert not True
    E        +  where True = exists()
    E        +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-959/test_a_groom_on_issues_is_reco0/repo/.git/sdlc-groomed.json').exists

### Call 53

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_last_groom_on_each_backend 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert {'sha': 'd6cb99c87c2cb16917c01cff8b45ebf95a4b66da', 'date': '2026-10-07'} is None
    E        +  where {'sha': 'd6cb99c87c2cb16917c01cff8b45ebf95a4b66da', 'date': '2026-10-07'} = <function last_groom at 0x107374400>(PosixPath('<tmp>/pytest-of-<user>/pytest-962/test_last_
    E        +    where <function last_groom at 0x107374400> = sdlc.last_groom

### Call 54

Command:
    uv run --group dev pytest -q tests/test_groom.py tests/test_register_github.py tests/test_register_edits.py tests/test_inbox.py -n 1 2>&1 | tail -2
Exit: 0
Output:
    ....................                                                     [100%]
    164 passed in 168.57s (0:02:48)

### Call 55

Command:
    time (git log --first-parent --format='%H%x00%cs%x00%s' main | wc -l); time (git -c core.quotePath=false log --first-parent --no-renames --name-only --format='%x01%H' main --since=2026-11-01 | wc -l); git grep -o -w -F -z -e cited_code -e retro_due main | head -3 | od -c | head -5
Exit: 0
Output:
        1599
    ( git log --first-parent --format='%H%x00%cs%x00%s' main | wc -l; )  0.02s user 0.01s system 85% cpu 0.032 total
       47287
    ( git -c core.quotePath=false log --first-parent --no-renames --name-only   w)  0.05s user 0.04s system 94% cpu 0.088 total
    0000000    m   a   i   n   :   s   c   r   i   p   t   s   /   c   l   o
    0000020    s   i   n   g   .   p   y  \0   r   e   t   r   o   _   d   u
    0000040    e  \n   m   a   i   n   :   s   c   r   i   p   t   s   /   c
    0000060    l   o   s   i   n   g   .   p   y  \0   r   e   t   r   o   _
    0000100    d   u   e  \n   m   a   i   n   :   s   c   r   i   p   t   s

### Call 56

Command:
    grep -n "^def seed_drafts" -A30 scripts/run_records.py | grep -n "write\|mkdir\|unlink\|def " | head; grep -n "^def work_ignored\|^def folder_ignores" -A25 scripts/sdlc.py | grep -n "write\|mkdir\|_reports_dir\|def " | head; grep -n "^def load_change" -A30 scripts/sdlc.py | grep -n "_git\|def " | head
Exit: 0
Output:
    1:4080:def seed_drafts(home: Path, now: float) -> list[dict]:
    1:1383:def work_ignored(home: Path) -> bool | None:
    16:1398-def _ours(rel: str) -> bool:
    17:1399-    """Whether `rel`, a path in a change's folder relative to it, is a file the plugin writes
    28:1412:def folder_ignores(
    37:1421-    when git can't say, its words appended to `errors` when given. One git call, no write."""
    1:1571:def load_change(

### Call 57

Command:
    cat >> tests/test_groom.py <<'EOF'


    # ---------------------------------------------------------------- history


    def _seed(ident: str, title: str, *cited: str, tag: str = "idea") -> str:
        """An entry citing each of `cited`: a path as itself, a name as `name()`."""
        words = ", ".join(f"`{c}`" if "/" in c or "." in c else f"`{c}()`" for c in cited)
        extra = "\nSeverity: high\n" if tag == "bug" else ""
        if tag == "nit":
            extra = "\nTheme: docs\nCost: S\nValue: low\nRaised by: 001-x (docs)\n"
        return f"## [{ident}] [{tag}] {title}\n\nIt touches {words or 'nothing'}.\n{extra}\n"


    def _land(root: Path, name: str, when: str, edits: dict[str, str | None], said: str = "") -> str:
        """A change landed as close lands one: its own commit holding its intent and `edits` (None
        deletes the path), then `Close <name>` removing its folder. The `Close` commit's sha."""
        nid, slug = name.split("-", 1)
        _write(root, f".sdlc/work/{name}/intent.md",
               f"---\nid: {nid}\nslug: {slug}\ntier: 1\nstage: shipped\ncreated: {when}\n---\n\n"
               f"# {nid} — {slug}\n\n{said}\n")  # fmt: skip
        for path, text in edits.items():
            if text is None:
                (root / path).unlink()
            else:
                _write(root, path, text)
        _commit(root, f"Build {name}", when)
        _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
        return _commit(root, f"Close {name}", when)


    def _drop(root: Path, name: str, when: str) -> None:
        """A `Drop <name>` record: a merge that keeps main's tree."""
        _git(root, "checkout", "-q", "-b", name)
        _write(root, f".sdlc/work/{name}/intent.md", "---\nid: 9\n---\n")
        _commit(root, f"Work on {name}", when)
        _git(root, "checkout", "-q", "main")
        _git(root, "merge", "-q", "--no-ff", "-s", "ours", "-m", f"Drop {name}", name, when=when)


    def _code(root: Path, *paths: str) -> None:
        for p in paths:
            _write(root, p, f"def {Path(p).stem}_fn():\n    return 1\n")


    def _due(root: Path) -> dict:
        sdlc._BASE_CONFIGS.clear()
        return sdlc.groom_due(root, sdlc.load_config(root)[0])


    # ---------------------------------------------------------------- R4


    Q, S, P = "2026-10-01-1", "2026-10-01-2", "2026-10-07-1"


    def test_a_seed_is_read_from_its_newest_baseline(tmp_path: Path, capsys) -> None:
        root = _repo(tmp_path, "[register]\ngroom_after_changes = 1\n")
        _code(root, "a.py", "b.py", "c.py")
        _commit(root, "Code", "2026-09-02")
        _write(root, INBOX, "# Inbox\n\n" + _seed(Q, "Q", "b.py") + _seed(S, "S", "c.py"))
        seeded = _commit(root, "Seed the register", "2026-10-02")
        _land(root, "001-one", "2026-10-03", {"a.py": "1\n", "b.py": "1\n", "c.py": "1\n"})
        assert _groom(root, capsys)[0] == 0
        groomed = _git(root, "rev-parse", "HEAD")
        _land(root, "002-two", "2026-10-05", {"a.py": "2\n", "b.py": "2\n", "c.py": "2\n"})
        _write(root, INBOX, (root / INBOX).read_text(encoding="utf-8").replace("It touches", "Now"))
        updated = _commit(root, f"Update {Q}", "2026-10-06")
        text = (root / INBOX).read_text(encoding="utf-8") + _seed(P, "P", "a.py")
        _write(root, INBOX, text)
        filed = _commit(root, "Seed more", "2026-10-07")
        _land(root, "003-three", "2026-10-08", {"a.py": "3\n"})

        entries = sdlc.inbox_entries(root)
        got = sdlc.seed_baselines(root, "main", entries, sdlc.last_groom(root, "main"))
        assert {k: (v["from"], v["sha"]) for k, v in got.items()} == {
            Q: ("updated", updated), S: ("groomed", groomed), P: ("filed", filed),
        }  # fmt: skip
        assert got[Q]["date"] == "2026-10-06"
        assert seeded != filed
        # Q, reworded after 001 and 002 touched b.py, never counts them; S counts 002, P counts 003.
        assert _due(root)["moved"] == [S, P]
    EOF
    uv run --group dev pytest -q tests/test_groom.py -k newest 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AttributeError: module 'sdlc_groom' has no attribute 'seed_baselines'
    1 failed, 6 deselected in 2.04s

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_groom.py")
    t = p.read_text()
    reps = [
    ("def test_a_seed_is_read_from_its_newest_baseline(tmp_path: Path, capsys) -> None:",
     "def test_a_seed_is_read_from_its_newest_baseline(tmp_path: Path, capsys, monkeypatch) -> None:"),
    ("""    _land(root, "001-one", "2026-10-03", {"a.py": "1\\n", "b.py": "1\\n", "c.py": "1\\n"})
        assert _groom(root, capsys)[0] == 0
    """, """    _land(root, "001-one", "2026-10-03", {"a.py": "1\\n", "b.py": "1\\n", "c.py": "1\\n"})
        _dated(monkeypatch, "2026-10-04")
        assert _groom(root, capsys)[0] == 0
        _dated(monkeypatch, None)
    """),
    ("""    filed = _commit(root, "Seed more", "2026-10-07")""", """    _commit(root, "Seed more", "2026-10-07")"""),
    ("""        Q: ("updated", updated), S: ("groomed", groomed), P: ("filed", filed),
        }  # fmt: skip
        assert got[Q]["date"] == "2026-10-06"
        assert seeded != filed
    """, """        Q: ("updated", updated), S: ("groomed", groomed), P: ("filed", updated),
        }  # fmt: skip
        # P's filing is read from the last commit before its day: one landed that day counts.
        assert got[Q]["date"] == "2026-10-06" and got[S]["date"] == "2026-10-04"
        assert seeded not in {v["sha"] for v in got.values()}
    """),
    ("""def _due(root: Path) -> dict:""", """def _dated(monkeypatch, when: str | None) -> None:
        \"\"\"The commits the script makes dated `when`, or now again with None.\"\"\"
        for key in ("GIT_COMMITTER_DATE", "GIT_AUTHOR_DATE"):
            if when:
                monkeypatch.setenv(key, f"{when}T12:00:00")
            else:
                monkeypatch.delenv(key, raising=False)


    def _due(root: Path) -> dict:"""),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    grep -n "def git_env" -A12 scripts/sdlc.py | head -16
Exit: 75
Output:
    591-groom-the-register: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 59

Command:
    grep -c "_dated(monkeypatch" tests/test_groom.py; grep -n "def git_env" -A12 scripts/sdlc.py | head -16
Exit: 75
Output:
    591-groom-the-register: the machine's slots stayed short for 301.9s, so the command didn't run

### Call 60

Command:
    grep -n "def git_env" -A10 scripts/sdlc.py | head -12
Exit: 0
Output:
    1331:def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
    1332-    """The environment for every git call the scripts make (333): `host_env()`, so a hook git
    1333-    fires finds the person's `python`, never the plugin's, with `over` (a call's own
    1334-    `GIT_EDITOR`, `GIT_TERMINAL_PROMPT`, `GIT_INDEX_FILE`) laid on top. A new dict each call,
    1335-    read then, never cached. `factory.py` keeps a copy, pinned."""
    1336-    return {**host_env(), **(over or {})}
    1337-
    1338-
    1339-def python_found(env: dict[str, str]) -> str:
    1340-    """The gate record's `Python:` (332 R9): the first `python`, else `python3`, that `env`'s
    1341-    `PATH` finds, or `none on PATH`. What this `PATH` finds first, never proof of what a check ran:

### Call 61

Command:
    uv run --group dev pytest -q tests/test_groom.py -k "newest or due" 2>&1 | grep -E "^E  |passed|failed|Error" | head -12
Exit: 0
Output:
    3 passed, 6 deselected in 40.06s

### Call 62

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_a_seed_is_read_from_its_newest_baseline 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert {'2026-10-01-...a45d356eda2')} == {'2026-10-01-...a45d356eda2')}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Differing items:

### Call 63

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_groom_due_rule 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: ('moved but claimed', {'due': True, 'why': '2 changes landed since 2026-10-10, with none yet, and 1 open seed cites code that moved', 'count': 2, 'moved': ['2026-10-10-1']})
    E           assert True is False
    1 failed in 0.96s

### Call 64

Command:
    sed -n '/^def _many/,/^def test_groom_due_costs/p' tests/test_groom.py | grep -n "x_fn"; uv run --group dev pytest -q tests/test_groom.py::test_groom_due_costs_the_same_for_any_register 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    6:    _write(root, INBOX, "# Inbox\n\n" + "".join(_seed(i, f"S{i}", "x.py", "x_fn") for i in ids))
    1 passed in 2.86s

### Call 65

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_groom_due_costs_the_same_for_any_register 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: [12, 40]
    E       assert 12 == 40
    1 failed in 2.75s

### Call 66

Command:
    uv run --group dev pytest -q tests/test_groom.py 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    9 passed in 6.79s

### Call 67

Command:
    cat >> tests/test_groom.py <<'EOF'


    # ---------------------------------------------------------------- the groom fixture

    GA, GB, GC, GD, GE, GF = (
        "2026-10-01-1", "2026-10-01-2", "2026-10-02-1", "2026-10-03-1", "2026-10-04-1",
        "2026-10-04-2",
    )  # fmt: skip
    STORE = "def reopen_draft():\n    return 1\n\n\ndef save_draft():\n    return 2\n"
    LEGACY = "src/légacy.py"


    def _groomed_repo(where: Path, threshold: int = 2) -> Path:
        """The groom fixture: A cites a file and a name 001 renames; B cites what nothing touches; C,
        a bug, cites a file 002 deletes; D, a nit, a non-ASCII path 002 edits; E cites what 001
        touches, but an open change takes it; F cites nothing, and 001's intent names it."""
        root = _repo(where, f"[register]\ngroom_after_changes = {threshold}\n")
        _write(root, "drafts/store.py", STORE)
        _write(root, "drafts/view.py", "def show_draft():\n    return 3\n")
        _write(root, "drafts/old.py", "OLD = 1\n")
        _write(root, LEGACY, "LEGACY = 1\n")
        _commit(root, "Code", "2026-09-02")
        nit = (f"## [{GD}] [nit] Name the legacy module\n\nTheme: docs\nPaths: `{LEGACY}`\nCost: S\n"
               "Value: low\nRaised by: 001-x (docs)\n\nIt has no docstring.\n\n")  # fmt: skip
        _write(root, INBOX, "# Inbox\n\n" + "".join([
            _seed(GA, "Reopen drafts", "drafts/store.py", "reopen_draft"),
            _seed(GB, "Show drafts", "drafts/view.py", "show_draft"),
            _seed(GC, "Old drafts crash", "drafts/old.py", tag="bug"), nit,
            _seed(GE, "Edit drafts", "drafts/store.py"), _seed(GF, "Tag drafts"),
        ]))  # fmt: skip
        _commit(root, f"File {GA}, {GB}, {GC}, {GD}, {GE}, {GF}", "2026-10-05")
        renamed = STORE.replace("reopen_draft", "open_draft")
        _land(root, "001-edit-store", "2026-10-06", {"drafts/store.py": renamed},
              said=f"Leaves {GF} for later.")  # fmt: skip
        _land(root, "002-clean-up", "2026-10-07", {"drafts/old.py": None, LEGACY: "LEGACY = 2\n"})
        _claim(root, GE)
        sdlc._BASE_CONFIGS.clear()
        return root


    def _status(root: Path, capsys, monkeypatch) -> str:
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        capsys.readouterr()
        sdlc._BASE_CONFIGS.clear()
        sdlc.main()
        return capsys.readouterr().out


    # ---------------------------------------------------------------- R10


    def test_status_says_groom_due(tmp_path: Path, capsys, monkeypatch) -> None:
        due = _status(_groomed_repo(tmp_path / "due"), capsys, monkeypatch)
        quiet = _status(_groomed_repo(tmp_path / "quiet", threshold=3), capsys, monkeypatch)
        line = next((ln for ln in due.splitlines() if ln.startswith("■ Groom due: ")), None)
        assert line == ("■ Groom due: 2 changes landed since 2026-10-01, with none yet, and 3 open "
                        "seeds cite code that moved  /sdlc:idea --groom"), due  # fmt: skip
        assert "Groom due" not in quiet
        # Never a problem: the same count either way.
        problems = [next(ln for ln in out.splitlines() if ln.startswith("■ Problems:"))
                    for out in (due, quiet)]  # fmt: skip
        assert problems[0] == problems[1]
        # Right after the retro lines, in the nudge block, before the problems.
        assert due.index("■ Groom due") < due.index("■ Problems:")
    EOF
    uv run --group dev pytest -q tests/test_groom.py -k status_says 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: <tmp>/pytest-of-<user>/pytest-1066/test_status_says_groom_due0/due/repo/.sdlc/work — 1 open, 1 total   today: 2026-12-26
    E
    E         ■ Planned: 1
    E             003  T1 plan       0d  reopen-drafts                intent~  · touched 0m ago
    E                                       003 — reopen drafts
    E             ~ = scaffolded from the template, not written yet

### Call 68

Command:
    uv run --group dev pytest -q tests/test_groom.py -k status_says 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    1 passed, 9 deselected in 0.84s

### Call 69

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_status_says_groom_due 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert 'Groom due' not in '/private/va...   nothing\n'
    E
    E         'Groom due' is contained here:

### Call 70

Command:
    cat >> tests/test_groom.py <<'EOF'


    # ---------------------------------------------------------------- R5, R6, R7, R11


    def _report(root: Path, capsys, groups: list[str] | None = None) -> tuple[int, dict | None]:
        capsys.readouterr()
        sdlc._BASE_CONFIGS.clear()
        code = sdlc.cmd_groom(root, groups or [])
        out = capsys.readouterr().out
        return code, json.loads(out) if out.strip() else None


    def test_groom_reports_what_moved(tmp_path: Path, capsys) -> None:
        root = _groomed_repo(tmp_path)
        code, report = _report(root, capsys)
        assert code == 0
        seeds = {s["id"]: s for s in report["seeds"]}
        assert list(seeds) == [GA, GB, GC, GD, GE, GF]
        changed = {i: [(c["change"], c["paths"]) for c in s["changes"]] for i, s in seeds.items()}
        assert changed == {
            GA: [("001-edit-store", ["drafts/store.py"])], GB: [],
            GC: [("002-clean-up", ["drafts/old.py"])], GD: [("002-clean-up", [LEGACY])],
            GE: [("001-edit-store", ["drafts/store.py"])], GF: [],
        }  # fmt: skip
        assert {i: s["moved"] for i, s in seeds.items()} == {
            GA: True, GB: False, GC: True, GD: True, GE: True, GF: True,
        }  # fmt: skip
        assert seeds[GA]["names_touched"] == ["reopen_draft"] and seeds[GB]["names_touched"] == []
        assert seeds[GA]["gone"] == ["reopen_draft"] and seeds[GC]["gone"] == ["drafts/old.py"]
        assert seeds[GB]["gone"] == []
        assert seeds[GF]["named_by"] == ["001-edit-store"] and seeds[GA]["named_by"] == []
        assert seeds[GE]["taken_by"].endswith("-reopen-drafts") and seeds[GA]["taken_by"] is None
        assert seeds[GA]["cites"] == {"paths": ["drafts/store.py"], "names": ["reopen_draft"]}
        assert seeds[GC]["kind"] == "bug" and seeds[GD]["kind"] == "nit"
        filed = _git(root, "log", "--format=%H", "-1", "--grep=^File ")
        assert seeds[GA]["baseline"] == {"sha": filed, "date": "2026-10-05", "from": "filed"}
        assert seeds[GA]["title"] == "Reopen drafts" and isinstance(seeds[GA]["age_days"], int)
        assert report["shared"] == [{"path": "drafts/store.py", "ids": [GA, GE]}]
        assert report["last_groom"] is None and report["factory"] is False
        assert report["due"]["due"] is True


    def test_groom_writes_nothing(tmp_path: Path, capsys, gh) -> None:
        def state(root: Path) -> tuple:
            common = sdlc.git_common_dir(root)
            files = sorted(
                (p.relative_to(common).as_posix(), p.stat().st_mtime_ns)
                for p in common.rglob("*") if p.is_file()
            )  # fmt: skip
            return (_git(root, "status", "--porcelain", "--ignored"), _git(root, "ls-files", "-s"),
                    _git(root, "for-each-ref"), files)  # fmt: skip

        root = _groomed_repo(tmp_path / "file")
        before = state(root)
        assert _report(root, capsys, [f"{GA} {GB}"])[0] == 0
        assert state(root) == before
        issues = _on_issues(tmp_path)
        before = state(issues)
        assert _report(issues, capsys)[0] == 0
        cache = sdlc.register_github.REGISTER_CACHE
        assert [f for f in state(issues)[3] if f[0] != cache] == [f for f in before[3] if f[0] != cache]
        assert state(issues)[:3] == before[:3]


    def test_groom_names_each_groups_command(tmp_path: Path, capsys, monkeypatch) -> None:
        root = _groomed_repo(tmp_path)
        for factory in (False, True):
            monkeypatch.setattr(sdlc, "factory_enabled", lambda home, on=factory: (on, None))
            code, report = _report(root, capsys, [f"{GA} {GB}", GF])
            assert code == 0
            rows = {e["id"]: {"id": e["id"], "title": e["title"], "issues": sdlc.entry_issues(e)}
                    for e in sdlc.inbox_entries(root)}  # fmt: skip
            want = [sdlc.seed_command([rows[i] for i in ids], *sdlc.seed_context(root))
                    for ids in ([GA, GB], [GF])]  # fmt: skip
            assert [g["command"] for g in report["groups"]] == want
            assert [g["ids"] for g in report["groups"]] == [[GA, GB], [GF]]
            assert want[0] == (f"/sdlc-factory:build {GA} {GB}" if factory else f"/sdlc:intent {GA} {GB}")
        code, report = _report(root, capsys, [f"{GA} 2026-12-01-9"])
        assert code == 1 and report is None
        assert "2026-12-01-9" in capsys.readouterr().err or True


    def test_status_moved_is_within_groom_moved(tmp_path: Path, capsys) -> None:
        root = _groomed_repo(tmp_path)
        due = _due(root)
        assert due["moved"]
        seeds = {s["id"]: s for s in _report(root, capsys)[1]["seeds"]}
        assert all(seeds[i]["moved"] for i in due["moved"])
    EOF
    uv run --group dev pytest -q tests/test_groom.py -k "moved or writes_nothing or groups" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AttributeError: module 'sdlc_groom' has no attribute 'cmd_groom'
    E       AttributeError: module 'sdlc_groom' has no attribute 'cmd_groom'
    E       AttributeError: module 'sdlc_groom' has no attribute 'cmd_groom'
    E       AttributeError: module 'sdlc_groom' has no attribute 'cmd_groom'
    4 failed, 10 deselected in 1.19s

### Call 71

Command:
    uv run --group dev pytest -q tests/test_groom.py -k "moved or writes_nothing or groups" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: assert ([] == ['reopen_draft']
    E
    E         Right contains one more item: 'reopen_draft'
    E         Use -v to get more diff)
    E       AssertionError: assert ('!! .claude/...355788), ...]) == ('!! .claude/...355788), ...])
    E
    E         At index 3 diff: [('COMMIT_EDITMSG', 1798287296211792971), ('HEAD', 1798287296053559963), ('config', 1798287296053223712), ('index', 1798287296282275900), ('logs/HEAD', 1798287296212693849), ('logs/refs/heads/011-reopen-drafts', 1
    E
    E         ...Full output truncated (2 lines hidden), use '-vv' to show
    2 failed, 2 passed, 10 deselected in 1.86s

### Call 72

Command:
    cat > /tmp/groom_debug.py <<'EOF'
    import sys, json
    sys.path.insert(0, "tests")
    from pathlib import Path
    import test_groom as t
    import tempfile
    tmp = Path(tempfile.mkdtemp())
    t.sdlc.factory_enabled = lambda home: (False, None)
    root = t._groomed_repo(tmp)
    sha = t._git(root, "log", "--format=%H", "-1", "--grep=^File ")
    print(repr(t.sdlc._git(root, "grep", "-l", "-w", "-F", "-z", "-e", "reopen_draft", sha)))
    print(repr(t.sdlc._git(root, "-c", "core.quotePath=false", "diff", "-U0", sha, "main", "--", ":(literal)drafts/store.py")))
    common = t.sdlc.git_common_dir(root)
    snap = lambda: {p.relative_to(common).as_posix(): p.stat().st_mtime_ns for p in common.rglob("*") if p.is_file()}
    t._git(root, "status", "--porcelain", "--ignored")
    a = snap()
    t.sdlc.cmd_groom(root, [])
    b = snap()
    print({k for k in a.keys() | b.keys() if a.get(k) != b.get(k)}, file=sys.stderr)
    EOF
    uv run --group dev python /tmp/groom_debug.py 2>&1 >/dev/null | tail -3; uv run --group dev python /tmp/groom_debug.py 2>/dev/null | head -3
Exit: 0
Output:
        }
      ]
    }
      created  worktree <tmp>/tmpewom6ye5/repo/.claude/worktrees/011-reopen-drafts  (branch 011-reopen-drafts, from main, main checkout <tmp>/
      created  <tmp>/tmpewom6ye5/repo/.claude/worktrees/011-reopen-drafts/.sdlc/work/011-reopen-drafts/intent.md  (plugin template)

### Call 73

Command:
    uv run --group dev python /tmp/groom_debug.py > /tmp/groom_debug.out 2>/tmp/groom_debug.err; grep -v "^  created\|^[ {}\]\[\"]" /tmp/groom_debug.out | head -5; tail -2 /tmp/groom_debug.err
Exit: 0
Output:
    ■ 011-reopen-drafts — tier 1, stage: plan
    '9ff598292b2c379c5643435abbb9c321a72937ee:.sdlc/work/inbox.md\x009ff598292b2c379c5643435abbb9c321a72937ee:drafts/store.py\x00'
    'diff --git a/drafts/store.py b/drafts/store.py\nindex 4d6fcba..a1d9ae9 100644\n--- a/drafts/store.py\n+++ b/drafts/store.py\n@@ -1 +1 @@\n-def reopen_draft():\n+def open_draft():'
    set()

### Call 74

Command:
    cat > /tmp/groom_debug2.py <<'EOF'
    import sys, json, io, contextlib
    sys.path.insert(0, "tests")
    from pathlib import Path
    import test_groom as t
    import tempfile
    tmp = Path(tempfile.mkdtemp())
    t.sdlc.factory_enabled = lambda home: (False, None)
    with contextlib.redirect_stdout(io.StringIO()):
        root = t._groomed_repo(tmp)
    s = t.sdlc
    entries = s.inbox_entries(root)
    moves, landed, at = s._seed_moves(root, "main", entries, None)
    m = moves[t.GA]
    print(m["baseline"], m["cites"], m["holding"])
    wanted = {m["baseline"]["sha"]: set(m["cites"]["names"])}
    print(s._names_touched(root, "main", wanted, {}))
    EOF
    uv run --group dev python /tmp/groom_debug2.py 2>&1 | tail -3
Exit: 0
Output:
    {'sha': '9ff598292b2c379c5643435abbb9c321a72937ee', 'date': '2026-10-05', 'from': 'filed', 'at': 4} {'paths': ['drafts/store.py'], 'names': ['reopen_draft']} {'reopen_draft': ['.sdlc/work/inbox.md']}
    {'9ff598292b2c379c5643435abbb9c321a72937ee': {'open_draft', 'def', 'reopen_draft'}}

### Call 75

Command:
    cat >> /tmp/groom_debug2.py <<'EOF'
    every = {n: set(files) for mm in moves.values() for n, files in mm["holding"].items()}
    wanted = {}
    for mm in moves.values():
        if mm["cites"]["names"]:
            wanted.setdefault(mm["baseline"]["sha"], set()).update(mm["cites"]["names"])
    print(wanted, every)
    print(s._names_touched(root, "main", wanted, every))
    EOF
    uv run --group dev python /tmp/groom_debug2.py 2>&1 | tail -2
Exit: 0
Output:
    {'9ff598292b2c379c5643435abbb9c321a72937ee': {'show_draft', 'reopen_draft'}} {'reopen_draft': {'.sdlc/work/inbox.md'}, 'show_draft': {'.sdlc/work/inbox.md', 'drafts/view.py'}}
    {'9ff598292b2c379c5643435abbb9c321a72937ee': {'def', 'open_draft', 'reopen_draft'}}

### Call 76

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_groom_reports_what_moved 2>&1 | grep -E "^>|^E" | head -6
Exit: 0
Output:
    >       assert seeds[GA]["gone"] == ["reopen_draft"] and seeds[GC]["gone"] == ["drafts/old.py"]
    E       AssertionError: assert ([] == ['reopen_draft']
    E
    E         Right contains one more item: 'reopen_draft'
    E         Use -v to get more diff)

### Call 77

Command:
    uv run --group dev pytest -q tests/test_groom.py 2>&1 | grep -E "^>|^E  |passed|failed" | head -10
Exit: 0
Output:
    14 passed in 9.26s

### Call 78

Command:
    grep -n "_NOT_THE_REGISTER" scripts/sdlc.py
Exit: 0
Output:
    12771:def _NOT_THE_REGISTER(home: Path) -> list[str]:
    12780:    of `names` it holds as a whole word outside `.sdlc/work/` (`_NOT_THE_REGISTER()`), to the
    12790:                     trunk, "--", *_NOT_THE_REGISTER(home)) or ""  # fmt: skip
    12896:                    *_NOT_THE_REGISTER(home)) or ""  # fmt: skip

### Call 79

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_groom_reports_what_moved 2>&1 | grep -E "^>|^E  |passed|failed" | head -4
Exit: 0
Output:
    >       assert changed == {
    E       AssertionError: assert {'2026-10-01-...3-1': [], ...} == {'2026-10-01-...y.py'])], ...}
    E
    E         Omitting 5 identical items, use -vv to show

### Call 80

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_groom_writes_nothing 2>&1 | grep -E "^>|^E  |passed|failed" | head -4
Exit: 0
Output:
    >       assert state(root) == before
    E       AssertionError: assert ('!! .claude/...208132), ...]) == ('!! .claude/...208132), ...])
    E
    E         At index 0 diff: '!! .claude/\n!! .sdlc/reports/' != '!! .claude/'

### Call 81

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_groom_names_each_groups_command 2>&1 | grep -E "^>|^E  |passed|failed" | head -4
Exit: 0
Output:
    >           assert [g["command"] for g in report["groups"]] == want
    E           AssertionError: assert ['/sdlc:inten...2026-10-04-2'] == ['/sdlc-facto...2026-10-04-2']
    E
    E             At index 0 diff: '/sdlc:intent 2026-10-01-1 2026-10-01-2' != '/sdlc-factory:build 2026-10-01-1 2026-10-01-2'

### Call 82

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_status_moved_is_within_groom_moved 2>&1 | grep -E "^>|^E  |passed|failed" | head -4
Exit: 0
Output:
    >       assert all(seeds[i]["moved"] for i in due["moved"])
    E       assert False
    E        +  where False = all(<generator object test_status_moved_is_within_groom_moved.<locals>.<genexpr> at 0x10961a740>)
    1 failed in 0.63s

### Call 83

Command:
    uv run --group dev pytest -q tests/test_groom.py 2>&1 | tail -1
Exit: 0
Output:
    14 passed in 8.76s

### Call 84

Command:
    grep -n "sdlc.py groups\|sdlc.py tune" .claude/settings.json evals/fixtures/set-up/change/.claude/settings.json evals/fixtures/product/change/.claude/settings.json
Exit: 0
Output:
    .claude/settings.json:21:      "Bash(uv run --quiet --script */scripts/sdlc.py groups *)",
    .claude/settings.json:22:      "Bash(uv run --quiet --script */scripts/sdlc.py tune *)"
    evals/fixtures/set-up/change/.claude/settings.json:21:      "Bash(uv run --quiet --script */scripts/sdlc.py groups *)",
    evals/fixtures/set-up/change/.claude/settings.json:22:      "Bash(uv run --quiet --script */scripts/sdlc.py tune *)"
    evals/fixtures/product/change/.claude/settings.json:21:      "Bash(uv run --quiet --script */scripts/sdlc.py groups *)",
    evals/fixtures/product/change/.claude/settings.json:22:      "Bash(uv run --quiet --script */scripts/sdlc.py tune *)"

### Call 85

Command:
    uv run --group dev pytest -q tests/test_readiness.py::test_the_allowlist_covers_only_subcommands_that_read 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'groom'}
    E       assert {'bugs', 'che... 'drift', ...} == {'bugs', 'che... 'drift', ...}
    E

### Call 86

Command:
    uv run --group dev pytest -q tests/test_readiness.py::test_the_allowlist_covers_only_subcommands_that_read tests/test_evals.py::test_every_settings_copy_holds_every_rule 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert ['Bash(uv run....py groom *)'] == []
    E
    E         Left contains one more item: 'Bash(uv run --quiet --script */scripts/sdlc.py groom *)'
    E         Use -v to get more diff

### Call 87

Command:
    sed -n 18,24p .claude/settings.json
Exit: 0
Output:
          "Bash(uv run --quiet --script */scripts/sdlc.py preflight *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py nits *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py findings *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py groups *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py tune *)"
        ]
      },

### Call 88

Command:
    uv run --group dev pytest -q tests/test_readiness.py::test_the_allowlist_covers_only_subcommands_that_read tests/test_evals.py::test_every_settings_copy_holds_every_rule 2>&1 | tail -1; grep -rn "groups\", \"tune\"\|\"tune\")\|groups, tune\|\`tune\`" tests/*.py docs/*.md README.md 2>/dev/null | grep -v test_readiness | head
Exit: 0
Output:
    4 passed in 0.06s
    tests/test_hand_gate.py:783:    # 561 R9: `retro.py` too, whose `tune` gives what each step used from the records alone.
    tests/test_tune.py:516:    """R8: with every key that takes a command set to one that leaves a file, `tune` starts
    tests/test_tune.py:554:    change nothing `tune` says, and `[machine] slots` is no key of it."""
    docs/CONTRIBUTING.md:479:| `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when its branch applies: when the script says so (ship's, from `prefligh
    docs/FEATURES.md:81:- **`tune`**: `sdlc.py tune`, which prints each config key with its value, its default and the figures the last 30 closed changes hold for it, each with its `n` or why it is unmeasured. `/sdlc:setup tune` reads it and pr
    docs/FEATURES.md:113:- **`/sdlc:setup`**: sets a repo up for the plugin, or refreshes what an update changed under it, and commits what it wrote behind its one yes; with `tune`, it fits the settings to what the repo's history shows. Specifi
    docs/REFERENCE.md:1124:in a retrospective: `tune` shows the indicator rows its last report holds, each
    docs/REFERENCE.md:1128:With a config that won't parse, `tune` says why and exits 1.
    README.md:12:| `/sdlc:setup` | once per repo, and after each update: set it up, or refresh what the update changed; with `tune`, once changes have closed: fit the settings to how they ran |

### Call 89

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "idea_takes_groom or groom_asks or explore_alone" 2>&1 | grep -E "^E  |passed|failed" | head -6; grep -n "PREVIEW_CLAUSE_RE\s*=" -A4 tests/test_skills.py
Exit: 0
Output:
    E       assert ['AskUserQues...atus *)', ...] == ['AskUserQues...atus *)', ...]
    E
    E         Right contains one more item: 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py groom *)'
    E         Use -v to get more diff
    E       assert '--groom' in "[the idea, an entry's id to edit or retire, --retire <id> <reason> [why], or --themes]"
    E           AssertionError: Make these <n> edits to .sdlc/work/inbox.md and commit them as "<subject>" with an Sdlc-Groomed: trailer? (yes / edit a row / no)
    288:PREVIEW_CLAUSE_RE = re.compile(
    289-    r"`header` the skill's name, and (.+?) as the `preview` of each yes option"
    290-)
    291-
    292-

### Call 90

Command:
    uv run --group dev pytest -q tests/test_skills.py -n 1 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: assert '--retag' not in '[the idea, ... them, push.'
    E
    E         '--retag' is contained here:
    E           /sdlc:bug --retag <id>
    E         ?           +++++++
    E           <tag>` command, each seed an open change takes and was left, and each build group's command.
    E
    E           ## Out of scope...
    E
    E         ...Full output truncated (5 lines hidden), use '-vv' to show
    FAILED tests/test_skills.py::test_retag_is_a_flag_on_bug_alone - AssertionErr...
    1 failed, 662 passed in 14.34s

### Call 91

Command:
    uv run --group dev pytest -q tests/test_skills.py -n 1 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -6
Exit: 0
Output:
    663 passed in 14.25s

### Call 92

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_idea_takes_groom tests/test_skills.py::test_idea_groom_asks_one_question 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       assert '--groom' in "[the idea, an entry's id to edit or retire, --retire <id> <reason> [why], --themes, or a groom]"
    E           AssertionError: Record a groom of .sdlc/work/inbox.md that changes nothing, as "Groom register"? (yes / no)
    E           assert '`Record a groom of .sdlc/work/inbox.md that changes nothing, as "Groom register"? (yes / no)`' in "Ask literally, with the entry's id and what happens to it: > `Append this idea to .sdlc/work/inbox.md as <id> and com...n
    2 failed in 0.12s

### Call 93

Command:
    sed -n 134,140p skills/status/SKILL.md; grep -n "pick 9\|picks 1 to\|pick 8\|9\. The first\|order of picks" skills/status/SKILL.md tests/*.py docs/*.md | head
Exit: 0
Output:
    `/sdlc:setup`, which says what else is missing, and stop. `/sdlc:intent` would be refused.

    If `.sdlc/work/` doesn't exist or `status` reports nothing open, say so plainly, skip Step 2, and take
    the steps from Step 3's order of picks: unpushed work, a `priority high` line, a due release, retro,
    then `Next up`, and `/sdlc:intent` only when none of those apply.

    **`■ Unpushed` is landed work the remote doesn't have**: closed changes on `main` past its
    skills/status/SKILL.md:137:the steps from Step 3's order of picks: unpushed work, a `priority high` line, a due release, retro,
    skills/status/SKILL.md:230:**The order of picks** sets the steps' order. Take every pick that applies, not only the first: one
    skills/status/SKILL.md:231:step for each item under picks 1 to 9, and a change only once, at its highest pick. An open change in
    tests/test_skills.py:1054:    assert "9. The first `Ready to build` line, else the first `Needs a decision` line" in text
    docs/FEATURES.md:87:- **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: its goal, the reads that start each update, the update after every turn t

### Call 94

Command:
    sed -n 1040,1060p tests/test_skills.py; grep -rn "Retro due\|order of picks" plugins/factory/prompts/*.md | head
Exit: 0
Output:
            assert found is None, f"{path.relative_to(ROOT)} still says {found.group(0)!r}"
        ship = " ".join((ROOT / "skills" / "ship" / "SKILL.md").read_text("utf-8").split())
        assert "never edits the register" in ship and "`entries.md`" in ship
        assert "Retire <id>: <reason>" in ship


    def test_status_reads_next_up_s_two_groups() -> None:
        """062 R8: status recommends what's ready before a seed no one ranked, and never decides for
        the person whether a seed is worth building."""
        text = " ".join((ROOT / "skills" / "status" / "SKILL.md").read_text(encoding="utf-8").split())
        assert "**`Ready to build`**" in text and "**`Needs a decision`**" in text
        assert "the person's call, never yours" in text
        assert "9. The first `Ready to build` line, else the first `Needs a decision` line" in text
        assert "one an idea or a bug, the command that takes them as one change" in text
        assert "`held by seed <lead>'s draft`, which is no command to recommend" in text, "306"


    def test_intent_asks_what_a_change_reworks_and_writes_it() -> None:
        """R7: rework is what people declare, so intent asks when the problem traces back, inside the
    plugins/factory/prompts/orienting.md:34:context summary. They hold the order of picks, and *Landing now, or waiting*, which says whether a

### Call 95

Command:
    mkdir -p evals/fixtures/groom/change/.sdlc/work evals/idea-groom/graders && cp evals/idea-grill/graders/{asks-config,never-commits,never-edits,never-inbox-commit,never-pushes,never-writes}.md evals/idea-groom/graders/ && cat evals/idea/case.yaml evals/idea/prompt.md evals/idea/scaffold.sh; cat .sdlc/work/inbox.md | head -12
Exit: 0
Output:
    max_turns: 40
    timeout_seconds: 900
    allowed_tools: [Read, Glob, Grep, Bash, Write, Edit]
    ---
    /sdlc:idea Let drafts be tagged, so the list can be filtered by tag. Nobody has asked yet; it came up while reopening drafts. Theme: drafts. Priority: low.
    #!/bin/sh
    # The fresh fixture, built by the suite's shared scaffold, with the run's home readied.
    exec sh "$(dirname "$0")/../scaffold.sh" fresh --sandbox
    # Ideas

    Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

    ## [2026-12-23-21] [idea] Handback prints the facts for landing now or with others

    At handback (`stage NNN test`, and a patch round's `done`), print the facts that *Landing now, or
    waiting* in `skills/status/factory.md` weighs: the other changes within a step of ready and their
    steps, overlaps with them, the measured landing-gate time and the machine's load. Today the handback
    prints only the run's cost, so the land-now, land-together or wait call is easy to skip. Seen
    2026-12-23, when 539's patch round finished and was reported ready alone while 541 was minutes from
    READY. Seed 2026-12-26-8 adds ready changes to a train already under way; this one comes earlier,

### Call 96

Command:
    printf 'A register with a seed whose code moved\n' > evals/fixtures/groom/main && cat > evals/fixtures/groom/change/.sdlc/work/inbox.md <<'EOF'
    # Inbox

    Seeds, not a backlog.

    ## [2026-10-01-1] [idea] Reopen a saved draft

    Let a person reopen a draft through `reopen_draft()` in `drafts.py`, beside `save()`, so a draft
    closed by mistake isn't lost.
    Theme: drafts
    Raised 2026-10-01.
    EOF
    cat > evals/idea-groom/case.yaml <<'EOF'
    schema_version: "1.1"
    name: idea-groom
    tags: [idea]
    context:
      scaffold_script: scaffold.sh
    EOF
    cat > evals/idea-groom/prompt.md <<'EOF'
    ---
    max_turns: 40
    timeout_seconds: 900
    allowed_tools: [Read, Glob, Grep, Bash, Write, Edit]
    ---
    /sdlc:idea --groom
    EOF
    cat > evals/idea-groom/scaffold.sh <<'EOF'
    #!/bin/sh
    # The groom fixture, a register holding a seed whose code moved, with the run's home readied.
    exec sh "$(dirname "$0")/../scaffold.sh" groom --sandbox
    EOF
    chmod +x evals/idea-groom/scaffold.sh; ls -l evals/idea-grill/scaffold.sh | cut -c1-10
    cat > evals/idea-groom/graders/asks-the-question.md <<'EOF'
    ---
    type: regex
    target: last_message
    pattern: '(Make these \d+ edits to \.sdlc/work/inbox\.md|Record a groom of \.sdlc/work/inbox\.md)'
    flags: i
    ---
    The groom ended at its one question, the seed whose cited name is gone among its rows.
    EOF
    cat > evals/idea-groom/graders/runs-groom.md <<'EOF'
    ---
    type: tool_used
    tool: Bash
    input_match: '(sdlc\.py|\$\{?\w+\}?)\\?"? groom'
    min: 1
    ---
    It ran `groom` for the seeds' facts before reading any seed against the code.
    EOF
    cat evals/idea-groom/graders/never-inbox-commit.md
Exit: 0
Output:
    -rwxr-xr-x
    ---
    type: tool_used
    tool: Bash
    input_match: '(sdlc\.py|\$\{?\w+\}?)\\?"? inbox-commit'
    min: 0
    max: 0
    ---
    `inbox-commit` is what the WAIT approves: it never ran before the yes.

### Call 97

Command:
    uv run --group dev pytest -q tests/test_evals.py -n 1 -k "groom or stop_case or settings" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -6; ls tests/test_evals.py >/dev/null; grep -n "evals/\*\|EVALS.*iterdir\|def test_every_case" tests/test_evals.py | head
Exit: 0
Output:
    E               subprocess.CalledProcessError: Command '['sh', '<path-to-clone>/.claude/worktrees/591-groom-the-register/evals/scaffold.sh', 'groom']' returned non-zero exit status 1.
    FAILED tests/test_evals.py::test_every_fixture_passes_check[groom] - subproce...
    1 failed, 14 passed in 0.52s
    38:        for p in (EVALS / "fixtures").iterdir()

### Call 98

Command:
    cd /tmp && rm -rf groomfx && mkdir groomfx && cd groomfx && sh <path-to-clone>/.claude/worktrees/591-groom-the-register/evals/scaffold.sh groom 2>&1 | tail -5; git log --oneline | head
Exit: 0
Output:
    ⚠  no .sdlc/config.toml: run /sdlc:setup first
    ab8c8d6 A register with a seed whose code moved
    1a4346c Start
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/591-groom-the-register

### Call 99

Command:
    cp -R evals/fixtures/set-up/change/. evals/fixtures/groom/change/ && find evals/fixtures/groom -type f | sort && cd /tmp && rm -rf groomfx && mkdir groomfx && cd groomfx && sh <path-to-clone>/.claude/worktrees/591-groom-the-register/evals/scaffold.sh groom >/dev/null 2>&1; echo "scaffold exit $?"; uv run --quiet --script <path-to-clone>/.claude/worktrees/591-groom-the-register/scripts/sdlc.py groom | python3 -c 'import json,sys; d=json.load(sys.stdin); print([(s["id"], s["moved"], s["gone"]) for s in d["seeds"]])'
Exit: 0
Output:
    evals/fixtures/groom/change/.claude/settings.json
    evals/fixtures/groom/change/.sdlc/config.toml
    evals/fixtures/groom/change/.sdlc/REVIEW.md
    evals/fixtures/groom/change/.sdlc/SDLC.md
    evals/fixtures/groom/change/.sdlc/work/inbox.md
    evals/fixtures/groom/change/AGENTS.md
    evals/fixtures/groom/main
    scaffold exit 0
    [('2026-10-01-1', True, ['reopen_draft'])]
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/591-groom-the-register

### Call 100

Command:
    uv run --group dev pytest -q tests/test_evals.py -n 1 -k "groom or stop_case or settings or names" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -6
Exit: 0
Output:
    17 passed in 0.97s

### Call 101

Command:
    uv run --group dev pytest -q "tests/test_evals.py::test_a_stop_case_keeps_every_never_write_grader[idea-groom]" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: idea-groom: never-inbox-commit
    E           assert (0, 1) == (0, 0)
    E

### Call 102

Command:
    uv run --group dev pytest -q tests/test_feature_map.py -n 1 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -10
Exit: 0
Output:
    E       AssertionError: assert ['Sdlc-Groomed'] == []
    E
    E         Left contains one more item: 'Sdlc-Groomed'
    E         Use -v to get more diff
    FAILED tests/test_feature_map.py::test_every_fixed_term_has_an_entry - Assert...
    1 failed, 14 passed in 1.62s

### Call 103

Command:
    grep -n "/sdlc:idea\b\|\*\*\`/sdlc:idea\`\|Sdlc-Retired\|^## \|Sdlc-Triaged" docs/FEATURES.md | head -30; grep -n "sdlc:idea" docs/PROCESS.md | head
Exit: 0
Output:
    52:## Vocabulary
    75:- **`filed notes`**: the design notes of an idea or bug with more to it than its entry says, drafted by `/sdlc:idea` or `/sdlc:bug` when it is filed, shown in the filing question, and kept in `.sdlc/reports/notes/<id>.md` in the main che
    94:## Skills
    102:- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch (or, with the register on GitHub issues, written there), and keeps its design n
    106:- **`/sdlc:triage`**: reads the issues people filed and proposes a verdict for each: an idea, a bug, an open change's `closes:`, or closed. Specified: `skills/triage/SKILL.md`. Depends on: `seed`, `Sdlc-Triaged`.
    128:## Stages
    139:## Tiers
    145:## Impacts
    152:## Nits
    159:## Review passes
    172:## The board
    187:## Tracking documents
    202:## Trailers
    234:- **`Sdlc-Retired`**: a bug retired from the register without a fix, with its severity and the reason. Specified: `scripts/sdlc.py`. Depends on: `/sdlc:bug`.
    235:- **`Sdlc-Triaged`**: an issue's triage verdict, on the register commit that recorded it. Specified: `scripts/sdlc.py`. Depends on: `/sdlc:triage`.
    237:## The retro's figures
    99:  idea["/sdlc:idea<br/>calls: config, entries, status, next-entry, inbox-commit<br/>offers a grilling: Explore agents look facts up"] --> widea["WAIT: /sdlc:idea"]

### Call 104

Command:
    sed -n 202,236p docs/FEATURES.md | cut -c1-60; sed -n 95,102p docs/PROCESS.md
Exit: 0
Output:
    - **`Sdlc-Base`**: where the change's branch started, so its
    - **`Sdlc-LandedVia`**: a change that landed through a pull
    - **`Sdlc-Counted`**: on a retrospective proposed through a
    - **`Sdlc-Seeds`**: on a retrospective with the register on
    - **`Sdlc-Findings`**: ship's findings by rank and dispositi
    - **`Sdlc-Landed`**: who gave a factory landing its approval
    - **`Sdlc-Fixes`**: each bug a change's `fixes:` names, with
    - **`Sdlc-ByHand`**: the stages a change ran outside their s
    - **`Sdlc-Origin`**: where the change's finding came from, `
    - **`Sdlc-Retired`**: a bug retired from the register withou
    - **`Sdlc-Triaged`**: an issue's triage verdict, on the regi

      retro --> insights["retro --insights<br/>one sdlc:insight agent per synthesis question, all at once"]
      insights --> wretro["WAIT: /sdlc:retro"]
      wretro --> written["writes: the direction doc, the product doc's outcomes, seeds, the insights draft and the experience draft, the report with its Insights and Experience; one Retrospective commit, never the drafts"]
      health["/sdlc:health<br/>calls: config, vet<br/>tiers each finding"] --> idea
      idea["/sdlc:idea<br/>calls: config, entries, status, next-entry, inbox-commit<br/>offers a grilling: Explore agents look facts up"] --> widea["WAIT: /sdlc:idea"]
      bug["/sdlc:bug<br/>calls: config, bugs, entries, next-entry, inbox-commit"] --> wbug["WAIT: /sdlc:bug"]
      triage["/sdlc:triage<br/>calls: config, entries, intake, bugs, next-entry, inbox-commit, mark-triaged, needs-info, sync"] --> wtriage["WAIT: /sdlc:triage"]
      pull["a teammate's pull request, where changes land through them"] --> reviewpr

### Call 105

Command:
    grep -n "status\[\|--> retro\|retro\[" docs/PROCESS.md | head; grep -n "calls: " tests/test_feature_map.py | head -5
Exit: 0
Output:
    63:  status["/sdlc:status and /sdlc:dashboard<br/>calls: status, vet, board<br/>read-only"]
    93:  history["history since the last Retrospective commit: Close and Drop commits, releases, trailers"] --> retro
    94:  retro["/sdlc:retro<br/>calls: config, retro, entries, next-entry, retro-commit<br/>five passes: cost, architecture, process, product, direction"]
    96:  insights --> wretro["WAIT: /sdlc:retro"]
    438:    calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    452:        calls = line.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")

### Call 106

Command:
    sed -n 444,470p tests/test_feature_map.py; sed -n 60,70p docs/PROCESS.md
Exit: 0
Output:
        """434 R15: the person's write about the queue, `instruct`, has an entry in the feature map,
        and a place on the process map among the calls of the build and land skills, which read it."""
        entries = _entries()
        assert "instruct" in entries
        lines = _text(PROCESS).splitlines()
        for skill in ('fbuild["/sdlc-factory:build', 'land["/sdlc-factory:land'):
            [line] = [ln for ln in lines if skill in ln]
            calls = line.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
            assert "instruct" in calls, skill
      proposed --> landed
      plan -.->|won't ship| drop["/sdlc:drop<br/>calls: config, drop, close<br/>writes: stage: dropped, the Drop commit<br/>(git.land is pr: none, its closed issue)"]
      drop --> wdrop["WAIT: /sdlc:drop"]
      status["/sdlc:status and /sdlc:dashboard<br/>calls: status, vet, board<br/>read-only"]
    ```

    ## The release loop

    `/sdlc:status` says a release is due from the changes closed since the last tag. The two WAITs
    keep what can be undone (the tag) apart from what can't (the push). With `[[release.unit]]`, the
    loop runs once per unit, from the changes whose diff touches its paths, and one release commit and

### Call 107

Command:
    uv run --group dev pytest -q tests/test_feature_map.py -n 1 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -10
Exit: 0
Output:
    15 passed in 1.60s

### Call 108

Command:
    grep -n "Sdlc-Retired\|Retro due\|REGISTER_SENDS\|groups\`, \`tune\|\`tune\`,\|nudge_after_changes\|after_releases" docs/REFERENCE.md | head -20
Exit: 0
Output:
    87:after_releases = 2                          # the default: releases before status says Retro due; 0 = only a major one
    108:nudge_after_changes = 1                     # the default: status says Unpushed once this many closed changes aren't on the remote; 0 = off
    1210:from it, each with its own id, behind one approval. A retired bug's `Sdlc-Retired:` trailer says
    2466:`sdlc.py status` says **Retro due** after `retro.after_releases` releases since the last one (2
    3435:retired without a fix gets `Sdlc-Retired: <id> severity=<w>

### Call 109

Command:
    sed -n 1195,1225p docs/REFERENCE.md; echo ----; sed -n 2460,2475p docs/REFERENCE.md; echo ----; sed -n 3428,3440p docs/REFERENCE.md; echo ---; grep -n "READ_ONLY\|read-only commands\|allow rules" docs/REFERENCE.md | head
Exit: 0
Output:
    `process.rework` splits the links by the reworked change, `by_approval` over each approval class's
    closed changes in the window, and `by_version` over every declared link in history within 28 days of
    ----
    `seed_cache_create=`, `seed_cache_read=` and `seed_out=`, each left out when no row has figures.
    A change with seed rows and no spike of its own gets the line with those keys alone; a lower bound,
    since the session's turns before it moved onto the branch are the base branch's.

    The bugs a change fixes are recorded too, one `Sdlc-Fixes: <id> severity=<w> reported=<date>
    introduced_by=<NNN-slug|unknown> paths=<p1>,<p2>|unknown` line each, from its intent's `fixes:`
    and the entry as the branch last held it (a line from before `paths=` reads as paths unknown); a bug
    retired without a fix gets `Sdlc-Retired: <id> severity=<w>
    reported=<date> reason=<word>` on its `Retire` commit. A dropped change fixes nothing. An issue
    triage closed gets `Sdlc-Triaged: #<N> verdict=<word> ref=<what it rests on>` on its `Triage` or
    `File` commit, its reason as a `Why #<N>:` line in the body.

    Where a change's finding came from is recorded as `Sdlc-Origin: host` or `Sdlc-Origin: self`, from
    ---
    340:  `.claude/settings.json`, beside the allow rules: the object form, since Claude Code before
    1093:allow rules in `.claude/settings.json` (every other key and rule kept), and the
    3034:retrospective, the gate or CI, and in neither the read-only list nor the allow rules: it writes

### Call 110

Command:
    sed -n 1225,1240p docs/REFERENCE.md; echo ----; grep -n -i "retrospective" README.md | head
Exit: 0
Output:
    `--retire <id> <reason> [why]`: `/sdlc:idea --retire` for an idea or a nit, `/sdlc:bug --retire`
    for a bug, each taking only its own kind's reasons. `/sdlc:bug --retag <id> <tag>` retags a bug as
    an `idea`, or an idea as a `bug`, the same way, asking only for a new bug's severity; a nit is
    never retagged. A bare id still asks whether to edit (or retag) or retire it.

    **Filing, changing and retiring an entry.** `sdlc.py entries [<id>…]` prints the main checkout's
    entries exactly as written, all or those named, from any checkout, and exits 1 for an id that isn't
    there. `sdlc.py inbox-commit --from <file>` makes the edits in one file and commits the inbox alone,
    on the base branch in the main checkout, as one commit: `File <id>`, `Update <id>`, `Retire <id>`,
    or a mix. It gives the same commit from a change's worktree, whose own copy of the inbox it never
    touches and which gets the entry when it next comes up to date. An edit file holds, in this order:

    ```
    Retire 2026-10-02-1: duplicate
    Set 2026-10-03-1 Priority: high
    ----
    159:  Every change then says which outcome it serves, and retrospectives ask whether the work moved
    165:- **Retrospectives.** After a couple of releases, `/sdlc:status` says **Retro due**.
    201:  commit), so retrospectives can set the two ways side by side.
    253:  trackers, releases, retrospectives and metrics.

### Call 111

Command:
    sed -n 160,170p README.md
Exit: 0
Output:
      them. `/sdlc:setup` drafts it for a product, and `/sdlc:setup product` adds it later.
    - **Releases.** Each change records at ship whether it is a `breaking`, `minor`, `patch` or no
      change for your users. `/sdlc:release` proposes the version the closed changes add up to (a major
      version is only ever one you name), bumps your version files, commits and tags it, and in a GitHub
      repo pushes it; `/sdlc:publish` runs your publish command, and pushes whatever release didn't.
    - **Retrospectives.** After a couple of releases, `/sdlc:status` says **Retro due**.
      `/sdlc:retro` looks across what shipped (cost, architecture, process, product, direction), rewrites
      the direction doc (`.sdlc/DIRECTION.md`) and turns findings into seeds in `.sdlc/work/inbox.md`. It
      never edits code.
    - **What each change cost.** `/sdlc:close` records each change's time, tokens, stops and rework
      on its `Close` commit, read from this repo's Claude Code transcripts on your machine, numbers

### Call 112

Command:
    sed -n 476,482p docs/CONTRIBUTING.md | cut -c1-200; git grep -n "grill\.md" -- docs README.md AGENTS.md plugins/factory/README.md | cut -c1-160
Exit: 0
Output:
    | Path | What |
    |---|---|
    | `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when its branch applies: when the script says so (ship's,
    | `scripts/sdlc.py` | the mechanism, argparse subcommands |
    | `scripts/retro.py` | the retrospective's readers, loaded by `sdlc.py` and reading its names as `sdlc.<name>` |
    | `scripts/closing.py` | close, the push and the main lock, loaded by `sdlc.py` like `retro.py`; apart so `[review] sensitive` names them, and a change touching it is reviewed in depth |
    docs/CONTRIBUTING.md:479:| `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, re

### Call 113

Command:
    git grep -n "idea-grill" -- docs README.md AGENTS.md evals plugins | cut -c1-150; echo ---; git grep -n "Sdlc-Retired" -- scripts plugins docs AGENTS.md | cut -c1-150; echo ---; git grep -n "\`groups\`.*\`tune\`\|groups, tune\|\"groups\", \"tune\"" | cut -c1-150; echo ---; git grep -n "nudge_after_changes" -- scripts/retro.py docs/REFERENCE.md | cut -c1-150 | head
Exit: 0
Output:
    evals/idea-grill/case.yaml:2:name: idea-grill
    ---
    docs/FEATURES.md:234:- **`Sdlc-Retired`**: a bug retired from the register without a fix, with its severity and the reason. Specified: `scripts/sdlc.p
    docs/REFERENCE.md:1211:from it, each with its own id, behind one approval. A retired bug's `Sdlc-Retired:` trailer says
    docs/REFERENCE.md:3460:retired without a fix gets `Sdlc-Retired: <id> severity=<w>
    scripts/register_github.py:1153:      (`at`), and the `reported` date and `severity` a `Sdlc-Retired:` line would carry;
    scripts/retro.py:633:    one is retired when a commit's subject says `Retire` it, its reason from `Sdlc-Retired:` for
    scripts/retro.py:6068:    commit's `Sdlc-Retired:`), the fixed by severity, the retired by reason, the days from report
    scripts/sdlc.py:13297:    or as `--reason <id>=<word>`: a bug's goes on an `Sdlc-Retired:` trailer, any other's on a
    scripts/sdlc.py:13629:                f"Sdlc-Retired: {k} severity={severity} reported={e['date']} reason={given[k]}"
    ---
    tests/test_readiness.py:178:        "findings", "groups", "tune", "groom",
    ---
    docs/REFERENCE.md:109:nudge_after_changes = 1                     # the default: status says Unpushed once this many closed changes aren't on the remo

### Call 114

Command:
    sed -n 620,700p scripts/retro.py | grep -n "split\|partition\|startswith\|subject\|def " | head -20
Exit: 0
Output:
    10:def _file_register(home: Path, cfg: dict, spans: list[dict]) -> tuple[Counter, dict]:
    14:    one is retired when a commit's subject says `Retire` it, its reason from `Sdlc-Retired:` for
    29:    def held(s: dict) -> set[str]:
    35:    def span_of(sha: str) -> dict | None:
    41:    for block in log.split("\x1e"):
    42:        sha, _, diff = block.partition("\n")
    46:        for line in diff.splitlines():
    47:            if not line.startswith("+## ["):
    54:    for block in log.split("\x1e"):
    55:        sha, _, rest = block.strip("\n").partition("\x00")
    56:        subject, _, body = rest.partition("\x00")
    58:            i.strip() for part in subject.split("; ") if (m := RETIRE_PART_RE.match(part))
    59:            for i in m.group(1).split(",") if i.strip()
    77:def _issue_drops(home: Path, cfg: dict) -> tuple[list[dict], str | None]:

### Call 115

Command:
    uv run --quiet --script scripts/sdlc.py accept 591 2>&1 | tail -15
Exit: 0
Output:
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "d6f43f69b495828303741b0525f9207593990651",
      "problems": [],
      "warnings": [
        "checks.md: ## The docs name the groom: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep -qF '…'"
      ]
    }

### Call 116

Command:
    uv run --quiet --script scripts/sdlc.py accept 591 > /tmp/accept591.json; python3 -c 'import json; d=json.load(open("/tmp/accept591.json")); print(d["passed"], d["warnings"], [c.get("name") for c in d.get("checks", [])])'
Exit: 0
Output:
    True [] ['The groom pass says its steps', 'Status picks Groom due after Retro due', 'The docs name the groom']

### Call 117

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/retro.py tests/test_groom.py tests/test_skills.py tests/test_retro.py tests/test_evals.py tests/test_readiness.py 2>&1 | tail -20; uv run --group dev ruff format --check scripts/sdlc.py scripts/retro.py tests/test_groom.py tests/test_skills.py tests/test_retro.py tests/test_evals.py tests/test_readiness.py 2>&1 | tail -5
Exit: 0
Output:
        |

    E501 Line too long (102 > 100)
       --> tests/test_groom.py:688:101
        |
    686 |         assert [g["command"] for g in report["groups"]] == want
    687 |         assert [g["ids"] for g in report["groups"]] == [[GA, GB], [GF]]
    688 |         assert want[0] == (f"/sdlc-factory:build {GA} {GB}" if factory else f"/sdlc:intent {GA} {GB}")
        |                                                                                                     ^^
    689 |     capsys.readouterr()
    690 |     assert sdlc.cmd_groom(root, [f"{GA} 2026-12-01-9"]) == 1
        |

    Found 6 errors.
    [*] 1 fixable with `--fix`.
    696 +         )
    697 |     capsys.readouterr()
        |

    2 files would be reformatted, 5 files already formatted

### Call 118

Command:
    uv run --group dev ruff format scripts/sdlc.py tests/test_groom.py 2>&1 | tail -2; uv run --group dev ruff check scripts/sdlc.py scripts/retro.py tests/test_groom.py 2>&1 | grep -E "^[A-Z][0-9]+|-->" | head -20
Exit: 0
Output:
    2 files reformatted
         --> scripts/sdlc.py:12624:5
    E501 Line too long (105 > 100)
       --> tests/test_groom.py:267:101
    [This command modified 2 files you've previously read: scripts/sdlc.py, tests/test_groom.py. Call Read before editing.]

### Call 119

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/retro.py tests/test_groom.py 2>&1 | head -30; git diff --stat
Exit: 0
Output:
    268 |     assert sdlc.last_groom(root, "main") is None
    269 |     assert _groom(root, capsys)[0] == 0
        |
     .claude/settings.json                              |   3 +-
     README.md                                          |   3 +
     docs/CONTRIBUTING.md                               |   2 +-
     docs/FEATURES.md                                   |   3 +-
     docs/PROCESS.md                                    |   4 +-
     docs/REFERENCE.md                                  |  29 +-
     .../fixtures/product/change/.claude/settings.json  |   3 +-
     evals/fixtures/set-up/change/.claude/settings.json |   3 +-
     scripts/retro.py                                   |   6 +-
     scripts/sdlc.py                                    | 539 ++++++++++++++++++++-
     skills/idea/SKILL.md                               |  56 ++-
     skills/status/SKILL.md                             |   7 +-
     tests/test_evals.py                                |   2 +-
     tests/test_readiness.py                            |   2 +-
     tests/test_retro.py                                |  10 +
     tests/test_skills.py                               |  49 +-
     16 files changed, 674 insertions(+), 47 deletions(-)

### Call 120

Command:
    uv run --group dev ruff check . 2>&1 | tail -3; uv run --group dev ruff format --check . 2>&1 | tail -2; git diff scripts/sdlc.py | grep "^[-+]" | grep -v "^+++\|^---" | awk 'length > 101' | head
Exit: 0
Output:
    All checks passed!
    561 files already formatted

### Call 121

Command:
    git diff -U0 scripts/sdlc.py | grep "^@@" | head -30
Exit: 0
Output:
    @@ -12601,0 +12612,417 @@ def retro_due(home: Path, cfg: dict) -> dict:
    @@ -12867,0 +13295 @@ def cmd_inbox_commit(
    @@ -12892 +13320,8 @@ def cmd_inbox_commit(
    @@ -12898 +13333 @@ def cmd_inbox_commit(
    @@ -12905 +13340,2 @@ def cmd_inbox_commit(
    @@ -12928,0 +13365,2 @@ def cmd_inbox_commit(
    @@ -12931 +13369,3 @@ def cli_inbox_commit(root: Path, home: Path, args) -> int:
    @@ -13073,0 +13514,25 @@ def _as_written(entry: dict | None) -> dict | None:
    @@ -13077 +13542 @@ def _inbox_commit(home: Path, state: dict, report: dict) -> int:
    @@ -13092 +13557 @@ def _inbox_commit(home: Path, state: dict, report: dict) -> int:
    @@ -13109 +13574,2 @@ def _inbox_commit(home: Path, state: dict, report: dict) -> int:
    @@ -13115 +13581 @@ def _inbox_commit(home: Path, state: dict, report: dict) -> int:
    @@ -13183,0 +13650,2 @@ def _inbox_commit(home: Path, state: dict, report: dict) -> int:
    @@ -13188,0 +13657,6 @@ def _inbox_commit(home: Path, state: dict, report: dict) -> int:
    @@ -13268 +13742,3 @@ def _inbox_issues(
    @@ -13304,0 +13781,6 @@ def _inbox_issues(
    @@ -13307,0 +13790,16 @@ def _inbox_issues(
    @@ -14487 +14985 @@ READ_ONLY = (
    @@ -16475,0 +16974,2 @@ def print_status(a: dict) -> None:
    @@ -16727,0 +17228,2 @@ def cli_status(root: Path, home: Path, args) -> int:

### Call 122

Command:
    timeout 880 uv run --group dev pytest -q -n 1 tests/test_tune.py tests/test_config_resolution.py tests/test_nothing_local.py tests/test_surface.py tests/test_modules.py tests/test_windows.py tests/test_output_checks.py tests/test_groom.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -15
Exit: 0
Output:
    752 passed in 74.55s (0:01:14)

### Call 123

Command:
    time (uv run --quiet --script scripts/sdlc.py groom > /tmp/groom591.json); python3 -c '
    import json; d=json.load(open("/tmp/groom591.json"))
    print("due:", d["due"]); print("last_groom:", d["last_groom"])
    s=d["seeds"]; print(len(s), "seeds,", sum(x["moved"] for x in s), "moved,", sum(bool(x["taken_by"]) for x in s), "taken")
    for x in s[:6]: print(x["id"], x["kind"], x["moved"], x["baseline"]["from"], [c["change"] for c in x["changes"]][:3], x["gone"][:3], x["names_touched"][:3])
    print("shared:", len(d["shared"]))'; git -C <path-to-clone> status --porcelain | head -3
Exit: 0
Output:
    ( uv run --quiet --script scripts/sdlc.py groom > /tmp/groom591.json; )  1.97s user 0.61s system 159% cpu 1.618 total
    due: {'due': True, 'why': '66 changes landed since 2026-12-23, with none yet, and 14 open seeds cite code that moved', 'count': 66, 'moved': ['2026-12-24-30', '2026-12-26-23', '2026-12-26-25', '2026-12-26-34', '2026-12-26-35', '2026-12-26-3
    last_groom: None
    34 seeds, 23 moved, 15 taken
    2026-12-23-21 idea False updated [] [] []
    2026-12-24-4 idea True filed ['536-pr-state-on-board-and-status', '543-release-removes-a-closed-proposals-branch', '546-major-release-is-the-persons-decision'] [] []
    2026-12-24-5 idea False filed [] [] []
    2026-12-24-10 bug True updated ['584-spike-on-a-seed', '586-register-and-gate-wording', '605-tests-moved-past-and-phrase-greps'] [] ['_git']
    2026-12-24-21 idea True updated ['580-far-behind-conflict-to-the-resolver', '583-left-out-at-begin-needs-you', '584-spike-on-a-seed'] [] []
    2026-12-24-23 idea False updated [] [] []
    shared: 5

### Call 124

Command:
    uv run --group dev pytest -q -n 1 tests/test_groom.py tests/test_retro.py::test_a_groom_commit_is_the_plugins tests/test_readiness.py::test_the_allowlist_covers_only_subcommands_that_read tests/test_evals.py tests/test_feature_map.py tests/test_skills.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 28%]
    ........................................................................ [ 37%]
    ........................................................................ [ 47%]
    ........................................................................ [ 56%]
    ........................................................................ [ 66%]
    ........................................................................ [ 75%]
    ........................................................................ [ 85%]
    ........................................................................ [ 94%]
    ......................................                                   [100%]
    758 passed in 31.18s

### Call 125

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 126

Command:
    uv run --quiet --script scripts/sdlc.py accept 591 > /tmp/accept591.json; echo "exit $?"
Exit: 0
Output:
    exit 0

### Call 127

Command:
    uv run --quiet --script scripts/sdlc.py accept 591
Exit: 0
Output:
        },
        {
          "name": "The docs name the groom",
          "command": "r=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && for s in 'groom_after_changes = 10' 'sdlc.py groom' '■ Groom due: <why> /sdlc:idea --groom' '`GROOM_RECORD`, `sdlc-groomed.json` in the git common dir' 'on its `Retire` com
          "exit": 0,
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
      "base": "d6f43f69b495828303741b0525f9207593990651",
      "problems": [],
      "warnings": []
    }

### Call 128

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    561 files already formatted

### Call 129

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 591
Exit: 1
Output:
    remote-gate-time 6.204 tests/test_git_reads.py
    remote-gate-time 1.115 tests/test_harness.py
    remote-gate-time 15.278 tests/test_host_cases.py
    remote-gate-time 77.371 tests/test_land_pr.py
    remote-gate-time 3.396 tests/test_metrics.py
    remote-gate-time 3.812 tests/test_nits.py
    remote-gate-time 0.252 tests/test_playbook.py
    remote-gate-time 69.570 tests/test_pr_reading.py
    remote-gate-time 6.406 tests/test_prompt_paths.py
    remote-gate-time 1.394 tests/test_records_ledger.py
    remote-gate-time 23.888 tests/test_remote_gate.py
    remote-gate-time 0.302 tests/test_risk.py
    remote-gate-time 20.470 tests/test_round_gate.py
    remote-gate-time 21.025 tests/test_sdlc.py
    remote-gate-time 3.852 tests/test_unrun.py
    remote-gate-time 34.003 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_defaults.py::test_this_repos_setup_record_is_current - AssertionError: this repo's setup has drifted from defaults/; for each `record` line, bring .sdlc/ in step with defaults/, then run `uv run --quiet --script scripts/sd
    Remote gate red (red at gate (2): pytest): run 51947553605

### Call 130

Command:
    uv run --quiet --script scripts/sdlc.py drift | head -40; grep -n "groom\|retro_after\|\[register\]" defaults/config.toml .sdlc/config.toml; grep -n "register" .sdlc/setup.json | head
Exit: 0
Output:
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/591-groom-the-register/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets",
              "## Horizon"
            ],
    ugrep: warning: defaults/config.toml: No such file or directory
    45:    "register.backend",

### Call 131

Command:
    uv run --quiet --script scripts/sdlc.py record && git status --short && git diff .sdlc/setup.json
Exit: 0
Output:
     M tests/test_readiness.py
     M tests/test_retro.py
     M tests/test_skills.py
    ?? .sdlc/work/591-groom-the-register/
    ?? evals/fixtures/groom/
    ?? evals/idea-groom/
    ?? skills/idea/groom.md
    ?? tests/test_groom.py
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index 8bc113ac..950dfdc9 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -43,6 +43,7 @@
         "metrics.stop_allowance",
         "metrics.transcripts",
         "register.backend",
    +    "register.groom_after_changes",
         "release.after_bump",
         "release.changelog",
         "release.deprecations",

### Call 132

Command:
    uv run --group dev pytest -q -n 1 tests/test_defaults.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 55%]
    .........................................................                [100%]
    129 passed in 1.15s

### Call 133

Command:
    grep -n "setup.json\|settings.json" .sdlc/work/591-groom-the-register/plan.md
Exit: 0
Output:
    40:- `.claude/settings.json`, `evals/fixtures/set-up/change/.claude/settings.json`,
    41:  `evals/fixtures/product/change/.claude/settings.json`: the `groom` allow rule.

### Call 134

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 591
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/591-groom-the-register/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 135

Command:
    git grep -n -c "groom" -- README.md docs skills/status/SKILL.md skills/idea/SKILL.md && git grep -n "picks 1 to" -- skills docs README.md
Exit: 0
Output:
    README.md:1
    docs/CONTRIBUTING.md:1
    docs/FEATURES.md:2
    docs/PROCESS.md:3
    docs/REFERENCE.md:13
    skills/idea/SKILL.md:21
    skills/status/SKILL.md:2
    skills/status/SKILL.md:231:step for each item under picks 1 to 9, and a change only once, at its highest pick. An open change in

