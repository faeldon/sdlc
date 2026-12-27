# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d5ae6019-7d9a-49b2-a906-d3231ace23c9
Task: build

### Call 1

Command:
    ls .sdlc/work/626-groom-takes-themes-and-ranking/ && cat .sdlc/work/626-groom-takes-themes-and-ranking/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `checks.md`'s sections (`## The groom proposes themes`, `## The groom never proposes a
      priority`, `## The themes pass is gone`, `## The docs name the groom for themes`), each exiting
      0, run through ship's acceptance step.
    - `uv run --quiet --script scripts/sdlc.py groom` in this repo prints `themeless`, `themes`,
      `unranked` and `open_milestones` beside `seeds`, and `git status` shows nothing new afterwards.
    - `uv run --quiet --script scripts/sdlc.py status` prints `Themes:` with its `(no theme)` count and
      no line naming `--themes`.
    - `wc -w skills/idea/SKILL.md skills/idea/groom.md`, before and after: together they should hold
      fewer words than before, since the themes pass's prose goes (O7). The plan records both numbers.
    - The person's alone (`.sdlc/SDLC.md`, *Checks only a person runs*):
      - `sdlc.py run-cases` on `evals/idea-groom`, a paid run. Its grader's regex still matches both
        question texts.
      - One real `/sdlc:idea --groom` on this repo once the change lands. Its table should propose a
        theme for each untagged idea and bug and list the *Needs a decision* seeds with an empty
        priority cell, and its commit should hold only the lines approved.

    ?? .sdlc/work/626-groom-takes-themes-and-ranking/
    bbe95352 Close 614-train-patches-faults-together
    54461f63 A train patches independent faults together, mends an unreadable arbiter reply, and a handback says when to land
    8efcfebd Close 625-tunes-are-pointed-to

### Call 2

Command:
    grep -n "THEMELESS\|themeless\|def cmd_groom\|def _groom_refusals\|def next_up\|def _next_themes\|RERANK_KEYS\|def register_drift\|def kept\|def analyze\|def direction_items\|def groom_due\|def _inbox_commit\|def _inbox_issues\|def edit_file\|def entry_theme\|def entry_kind\|def is_building\|def ref_matches\|retro\.\b" scripts/sdlc.py | head -80; wc -l scripts/sdlc.py
Exit: 0
Output:
    12246:    return retro.cmd_retro_commit(root, None, args.source, args.check, args.approved)
    12418:def direction_items(text: str) -> dict:
    12682:THEMELESS_NUDGE = 5
    12770:def next_up(home: Path, cfg: dict, holding: list[dict], today: date) -> dict:
    12936:    themeless = sum(
    12947:            "waiting": len(waiting), "building": being_built, "themeless": themeless,
    12980:def _next_themes(
    13054:    """Whether a retrospective is due, and why: `retro.after_releases` release tags since the last
    13330:def groom_due(home: Path, cfg: dict) -> dict:
    13405:def cmd_groom(root: Path, groups: list[str]) -> int:
    13996:def _groom_refusals(home: Path, updated: list[str], before: dict, after: dict) -> list[str]:
    14021:def _inbox_commit(home: Path, state: dict, report: dict) -> int:
    14214:def _inbox_issues(
    15660:            "retro.evidence",
    15673:            "retro.evidence",
    15850:    # The report's scorecard, spend and indicators views (`retro.render_report()`); the next
    15853:    "retro.md": {
    17461:        if nxt["themeless"] >= THEMELESS_NUDGE:
    17462:            n = nxt["themeless"]
       17826 scripts/sdlc.py

### Call 3

Command:
    cat skills/idea/SKILL.md; echo ======; cat skills/idea/groom.md; wc -w skills/idea/SKILL.md skills/idea/groom.md
Exit: 0
Output:
    ## 5. The table

    Lay the rows out as one table, which `SKILL.md`'s Step 3 shows, followed by each entry as it
    becomes and each retirement with its reason:

    ```
    id             kind  action    why
    2026-10-24-1   idea  reword    `cmd_close()` is in closing.py now; 512 did the push half
    2026-10-25-4   nit   retire    stale: the line it names went with 530
    2026-10-26-2   idea  retag     a broken step, not an idea: /sdlc:bug --retag 2026-10-26-2 bug
    2026-10-27-1   idea  —         taken by 588-reopen-drafts
    ```

    Then the groups, each with its command. A seed `moved` false is counted in a line under the
    table, not listed. With every row `keep`, the table says so, and the groom is still recorded:
    status counts from the last one.
        3411 skills/idea/SKILL.md
         829 skills/idea/groom.md
        4240 total

### Call 4

Command:
    sed -n 12670,13060p scripts/sdlc.py
Exit: 0
Output:
            entries = [r for r in rows if r["id"] and r["id"] not in taken]
            seeds = [r for r in entries if r["kind"] != "nit"]
            group = command(entries) if name and seeds and len(entries) > 1 else None
            held = [{"id": e["id"], "title": e["title"], "kind": entry_kind(e),
                     "age_days": _age_days({"created": e["date"]}, today),
                     "issues": entry_issues(e), "after": list(e["after"]),
                     "severity": e["fields"].get("Severity") if is_bug(e) else None}
                    for e in waiting if entry_theme(e) == name]  # fmt: skip
            grouped.append({"theme": t["theme"], "items": rows, "command": group, "waiting": held})
        return themes, grouped


    def retro_due(home: Path, cfg: dict) -> dict:
        """Whether a retrospective is due, and why: `retro.after_releases` release tags since the last
        one (or since the start, with none yet), or any release in that range that raised the major
        version. Never runs one; `status` and release only say so."""
        since = last_retrospective(home, cfg["git"]["base"])
        every = _release_tags(home, cfg, None)
        in_range = _release_tags(home, cfg, since) if since else every
        regexes = {p["name"]: p["regex"] for p in release_tag_patterns(cfg)}

### Call 5

Command:
    sed -n 13320,13560p scripts/sdlc.py
Exit: 0
Output:
        trailers, body, numbers = [], [], []
        for t in triaged:
            n, _, rest = t.partition("=")
            verdict, _, ref = rest.partition(":")
            if not n.strip().lstrip("#").isdigit():
                refusals.append(f"--triaged {t}: the issue is a number, <N>=<verdict>[:<ref>]")
                continue
            number = int(n.strip().lstrip("#"))
            if verdict not in TRIAGE_VERDICTS:
                refusals.append(f"--triaged {t}: the verdict is one of {'|'.join(TRIAGE_VERDICTS)}")
                continue
            if verdict in TRIAGE_REF_NEEDED and not ref.strip():
                refusals.append(f"--triaged {t}: a {verdict} verdict names what it rests on, :<ref>")
                continue
            if verdict not in TRIAGE_REF_NEEDED and number not in said:
                refusals.append(f"--triaged {t}: give the reason as --why {number}=<one line>")
                continue
            numbers.append(number)
            trailers.append(f"Sdlc-Triaged: #{number} verdict={verdict} ref={ref.strip() or '-'}")
            if number in said:

### Call 6

Command:
    sed -n 13990,14030p scripts/sdlc.py; sed -n 17440,17480p scripts/sdlc.py; grep -n "RERANK_KEYS\|def register_drift" -A30 scripts/retro.py | sed -n 1,80p
Exit: 0
Stages: 0 0
Output:
    8183-    if source is not None:
    8184-        read, refusals = sdlc.read_edits(home, source)
    8185-        edits = read["edits"] if read else edits
    8186-        named = [f"Update {i}" for i in edits["update"]] + [f"Retire {i}" for i in edits["retire"]]
    8187-        refusals += [f"{line}: a retrospective files seeds and sets their rank; /sdlc:idea or "
    8188-                     "/sdlc:bug does the rest" for line in named]  # fmt: skip
    8189-    plan = register.plan(home, edits)
    8190-    refusals += plan["refusals"]
    8191-    if not refusals:
    8192-        before = sdlc.parse_entries(register.read(home, "HEAD") or "")
    8193-        refusals += register_drift(before, plan["after"])
    8194-    if source is not None:
    8195-        ranked = {i for i, _, _ in edits["set"]}
    8196-        refusals += sdlc.priority_problems([e for e in plan["after"] if e["id"] in ranked])
    8197-        seeds = [e for e in plan["after"] if e["id"] in plan["file"]]
    8198-        words = sdlc.severities(home, cfg)
    8199-        for found in sdlc.entry_problems(seeds, words, plan["after"]).values():
    8200-            refusals += found
    8201-    return plan, refusals
    8202-

### Call 7

Command:
    sed -n 14030,14330p scripts/sdlc.py
Exit: 0
Output:
        if why:
            return None, why
        found = tracker(home, cfg)
        if not hasattr(found, "intake"):
            return None, f"the {cfg['archive']['target']} tracker reads no issues people file"
        return found, None


    def _verdicts(home: Path, trunk: str | None) -> dict[int, dict]:
        """Each issue an `Sdlc-Triaged:` trailer on the base branch names: its verdict, what it rests
        on, and the reason its commit gives; the newest for an issue that has several. With the
        register on issues (558), each verdict comment triage posted, read through the tracker
        (`register_github.verdicts()`), over the trailers written before."""
        out: dict[int, dict] = {}
        log = (
            (_git(home, "log", "--format=%x1e%B", "--grep=^Sdlc-Triaged:", trunk) or "")
            if trunk
            else ""
        )
        for body in reversed(log.split("\x1e")):

### Call 8

Command:
    ls tests | grep -i "groom\|next_up"; grep -n "^def \|^@pytest\|^import\|^from\|^[A-Z_]* = " tests/test_groom.py | head -80; wc -l tests/test_groom.py
Exit: 0
Output:
    402:def _due(root: Path) -> dict:
    413:def test_a_seed_is_read_from_its_newest_baseline(tmp_path: Path, capsys, monkeypatch) -> None:
    446:X = "2026-10-10-1"
    449:def _rule_repo(
    477:def test_groom_due_rule(tmp_path: Path, capsys, monkeypatch) -> None:
    504:def _calls(monkeypatch) -> list[tuple[str, ...]]:
    517:def _many(where: Path, seeds: int, changes: int, threshold: int = 1) -> Path:
    533:def test_groom_due_costs_the_same_for_any_register(tmp_path: Path, monkeypatch) -> None:
    557:STORE = "def reopen_draft():\n    return 1\n\n\ndef save_draft():\n    return 2\n"
    558:LEGACY = "src/légacy.py"
    561:def _groomed_repo(where: Path, threshold: int = 2) -> Path:
    594:def _status(root: Path, capsys, monkeypatch) -> str:
    606:def test_status_says_groom_due(tmp_path: Path, capsys, monkeypatch) -> None:
    624:def _report(root: Path, capsys, groups: list[str] | None = None) -> tuple[int, dict | None]:
    632:def test_groom_reports_what_moved(tmp_path: Path, capsys) -> None:
    662:def test_a_change_folder_or_the_register_never_moves_a_seed(tmp_path: Path, capsys) -> None:
    682:def test_groom_writes_nothing(tmp_path: Path, capsys, gh) -> None:
    705:def test_groom_names_each_groups_command(tmp_path: Path, capsys, monkeypatch) -> None:
    726:def test_status_moved_is_within_groom_moved(tmp_path: Path, capsys) -> None:
         731 tests/test_groom.py

### Call 9

Command:
    sed -n 1,360p tests/test_groom.py
Exit: 0
Output:
        # With no edits it writes only the record.
        writes = len(_gh_writes(tmp_path))
        record.unlink()
        later = _commit(root, "Later", "2026-10-08")
        code, report = _groom(root, capsys)
        assert code == 0, report
        assert report["commit"] is None and len(_gh_writes(tmp_path)) == writes
        assert sdlc.last_groom(root, "main")["sha"] == later


    # ---------------------------------------------------------------- history


    def _seed(ident: str, title: str, *cited: str, tag: str = "idea") -> str:
        """An entry citing each of `cited`: a path as itself, a name as `name()`."""
        words = ", ".join(f"`{c}`" if "/" in c or "." in c else f"`{c}()`" for c in cited)
        extra = "\nSeverity: high\n" if tag == "bug" else ""
        if tag == "nit":
            extra = "\nTheme: docs\nCost: S\nValue: low\nRaised by: 001-x (docs)\n"
        return f"## [{ident}] [{tag}] {title}\n\nIt touches {words or 'nothing'}.\n{extra}\n"

### Call 10

Command:
    sed -n 540,731p tests/test_groom.py
Exit: 0
Output:
                    for e in sdlc.inbox_entries(root)}  # fmt: skip
            want = [sdlc.seed_command([rows[i] for i in ids], *sdlc.seed_context(root))
                    for ids in ([GA, GB], [GF])]  # fmt: skip
            assert [g["command"] for g in report["groups"]] == want
            assert [g["ids"] for g in report["groups"]] == [[GA, GB], [GF]]
            assert want[0] == (
                f"/sdlc-factory:build {GA} {GB}" if factory else f"/sdlc:intent {GA} {GB}"
            )
        capsys.readouterr()
        assert sdlc.cmd_groom(root, [f"{GA} 2026-12-01-9"]) == 1
        said = capsys.readouterr()
        assert said.out == "" and "2026-12-01-9" in said.err


    def test_status_moved_is_within_groom_moved(tmp_path: Path, capsys) -> None:
        root = _groomed_repo(tmp_path)
        due = _due(root)
        assert due["moved"]
        seeds = {s["id"]: s for s in _report(root, capsys)[1]["seeds"]}
        assert all(seeds[i]["moved"] for i in due["moved"])

### Call 11

Command:
    grep -rn "themeless\|--themes\|THEMELESS\|Themes for what has none\|GROOM_QUESTIONS\|the unranked\|PREVIEW_NAMES\[\"sdlc:idea\"\]\|\"sdlc:idea\"" tests/ | grep -v "^tests/fixtures" | head -50
Exit: 0
Stages: 0 0 0
Output:
    tests/test_skills.py:413:    "sdlc:idea": f"{RETIRE_WORDS}, with no edit-or-retire question",
    tests/test_skills.py:469:    idea = frontmatter.load(BY_ID["sdlc:idea"])
    tests/test_skills.py:1439:    assert frontmatter.load(BY_ID["sdlc:idea"])["allowed-tools"] == [
    tests/test_skills.py:1457:    post = frontmatter.load(BY_ID["sdlc:idea"])
    tests/test_skills.py:1470:    assert (BY_ID["sdlc:idea"].parent / "groom.md").is_file()
    tests/test_skills.py:1475:GROOM_QUESTIONS = (
    tests/test_skills.py:1487:    wait = " ".join(_wait_section("sdlc:idea").split())
    tests/test_skills.py:1488:    for question in GROOM_QUESTIONS:
    tests/test_skills.py:1490:    holds = _preview_holds("sdlc:idea")
    tests/test_skills.py:1494:    text = frontmatter.load(BY_ID["sdlc:idea"]).content
    tests/test_skills.py:1502:    text = (BY_ID["sdlc:idea"].parent / "grill.md").read_text(encoding="utf-8")
    tests/test_skills.py:1511:    text = frontmatter.load(BY_ID["sdlc:idea"]).content
    tests/test_skills.py:1513:    wait = " ".join(_wait_section("sdlc:idea").split())
    tests/test_skills.py:1526:    assert "for several, every entry, each followed by its notes" in _preview_holds("sdlc:idea")
    tests/test_skills.py:1534:    retire = flat[flat.index("## Step 2") : flat.index("**Themes for what has none**")]
    tests/test_skills.py:1552:    themes = flat[flat.index("**Themes for what has none**") : flat.index("## Step 3")]
    tests/test_autopilot.py:909:    """`--preview` naming the ready seed and the unranked one, toward a stated goal."""
    tests/test_autopilot.py:1516:    """513 R14, R3, R12: a run under a ranking takes the unranked seed it names, plans in the
    tests/test_surface.py:453:    assert _item(s, "skill", "sdlc:idea")["why"] == "runs outside a change's sessions"
    tests/test_groom.py:309:    state = {"issues": [issue(1, A, IDEA_A, "sdlc:idea"), issue(2, C, BUG_C, "sdlc:bug")],

### Call 12

Command:
    sed -n 320,420p tests/test_skills.py; sed -n 1430,1570p tests/test_skills.py
Exit: 0
Output:
        assert f"Bash({run.rsplit(' ', 1)[0]} *)" in text
        themes = flat[flat.index("**Themes for what has none**") : flat.index("## Step 3")]
        assert "being built" in themes and "`idea:` or `fixes:`" in themes
        assert "leaving out those tagged `[building]`" not in themes


    def test_only_close_and_drop_leave_the_worktree() -> None:
        """Every stage before close writes its artifacts in the change's worktree, where the session
        already is, so none of them needs to step out and back. Drop ends a change the way close
        does, after its one approval. A spike on a seed (584) is no change's: its session steps out
        of its throwaway checkout to write the findings, and back in to keep working."""
        for skill in SKILLS:
            if _id(skill) not in ("sdlc:close", "sdlc:drop", "sdlc-factory:spike"):
                assert "ExitWorktree" not in _skill_text(skill), _id(skill)


    def test_drop_writes_the_reason_then_lands_through_the_script() -> None:
        """The reason is prose, so the skill writes it; the stamp, the commits and the removals are
        the script's, behind the one WAIT."""
        post = frontmatter.load(ROOT / "skills" / "drop" / "SKILL.md")

### Call 13

Command:
    sed -n 100,160p tests/test_next_up.py; sed -n 720,780p tests/test_next_up.py; grep -n "def _preview_holds" -A25 tests/test_skills.py
Exit: 0
Output:
    304-@pytest.mark.parametrize("name", sorted(GATED))
    305-def test_every_wait_asks_in_a_dialog(name: str) -> None:
    306-    """The gate is the plugin's main moment, and a line of text at the end of a draft is its least
    307-    prominent; on a phone its answers aren't even offered. Each WAIT asks in a dialog, approves
    308-    only on an explicit yes, and falls back to the text where no dialog can be shown. Its yes
    309-    options carry what the yes writes as their `preview`, so a draft that never reached the screen
    310-    is never approved unseen (210): past 40 lines, the preview keeps its approving part and names
    311-    where the rest is, and the text fallback asks right after what the preview holds."""
    312-    wait = _wait_section(name)
    313-    flat = " ".join(wait.split())
    314-    assert "Ask it with `AskUserQuestion`" in flat, name
    315-    assert "Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves" in flat, name
    316-    assert "dismissed, empty, timed out or refused is a no" in flat, name
    317-    assert "If the tool is unavailable or refused, ask the same text" in flat, name
    318-    assert "AskUserQuestion" in frontmatter.load(BY_ID[name])["allowed-tools"], name
    319-    assert _preview_holds(name), f"{name}: its WAIT never says what its preview holds"
    320-    assert (
    321-        'A preview past 40 lines keeps its approving part and ends "… <k> more lines in <path>", '
    322-        'or "… <k> more lines, shown above" when no file holds them yet.'
    323-    ) in flat, name

### Call 14

Command:
    sed -n 780,800p tests/test_next_up.py; git grep -n -e '--themes' -e 'THEMELESS' -e 'themes pass' -e 'no theme: ' -- ':!.sdlc/work/626-groom-takes-themes-and-ranking' | grep -v "^tests/test_skills.py\|^tests/test_next_up.py"
Exit: 0
Stages: 0 0
Output:
    plugins/factory/skills/autopilot/SKILL.md:186:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --begin --usd <usd> --hours <hours> --goal <goal.arg> --themes <theme…> --seeds <id…> --level <tier> --ranking <ranki
    scripts/sdlc.py:12679:# How many open ideas and bugs with no `Theme:` make status point at `/sdlc:idea --themes`, which
    scripts/sdlc.py:12682:THEMELESS_NUDGE = 5
    scripts/sdlc.py:17461:        if nxt["themeless"] >= THEMELESS_NUDGE:
    scripts/sdlc.py:17463:            print(f"    {n} ideas and bugs have no theme: /sdlc:idea --themes proposes them")
    skills/bug/SKILL.md:84:  it. A bug filed without one may get it later from `/sdlc:idea --themes`, the one edit of a bug
    skills/idea/SKILL.md:3:description: File an idea in .sdlc/work/inbox.md, or edit or retire one, or retire a nit — takes the idea in the person's own words, offers to grill an unclear one nobody discussed (plain-text rounds of decisions, eac
    skills/idea/SKILL.md:4:argument-hint: "[the idea, an entry's id to edit or retire, --retire <id> <reason> [why], --themes, or --groom]"
    skills/idea/SKILL.md:41:retire (Step 2); `--themes`, alone, is the themes pass (Step 2); `--groom`, alone, is the groom
    skills/idea/SKILL.md:83:`--themes`, `--groom`, an idea already discussed, or one that turns out to be a bug.
    skills/idea/SKILL.md:106:**Themes for what has none**, when the argument is `--themes` (status says `N ideas and bugs have
    skills/idea/SKILL.md:201:Only a new entry gets notes: an edit, a retirement and `--themes` write none.
    skills/idea/SKILL.md:215:lays it out, which the person may change or drop any row of. For `--themes`, one table, a row per
    skills/idea/SKILL.md:239:for `--themes`: `Add these <n> Theme: lines to .sdlc/work/inbox.md and commit them as "Update
    skills/idea/SKILL.md:257:`Mark <id>'s comment retired as <reason> and close its issue? (yes / no)`; for `--themes`:
    skills/idea/SKILL.md:267:`--themes`, the table; for `--groom`, the groom's table, then each entry as it becomes and each
    skills/idea/SKILL.md:276:notes shown with it only, for several, those entries and their notes, or for `--themes` and
    skills/idea/SKILL.md:282:and `--themes`: the first id's):
    skills/idea/SKILL.md:287:- **`--themes`:** a `Set <id> Theme: <theme>` line for each approved row.
    skills/status/SKILL.md:115:theme, a line says so and names `/sdlc:idea --themes`, which proposes them all behind one approval:

### Call 15

Command:
    ls evals/ | grep -i "idea\|theme"; grep -rn "changes nothing\|themes\|Groom register" evals/idea-groom* 2>/dev/null | head; sed -n 1570,1590p docs/REFERENCE.md; grep -n "Grooming the register" -A25 docs/REFERENCE.md | head -50
Exit: 0
Stages: 0 0
Output:
    3540-
    3541-Where a change's finding came from is recorded as `Sdlc-Origin: host` or `Sdlc-Origin: self`, from
    3542-its intent's `origin:` line, on `Close` commits only. A change whose intent has no line, or a word
    3543-other than those two, gets none, and a `Close` commit without it is unknown, never `self`; a
    3544-dropped change has none.
    3545-
    3546-Close also records the change's lead time and where it went, on one line: `Sdlc-Lead: lead=<m>
    3547-queued=<m> agents=<m> idle=<m> ready_wait=<m> landing=<m> source=<runs|transcripts|git>`, in
    3548-minutes. Lead time runs from when `new` opened the change, the `opened:` line it writes into
    3549-`intent.md` (UTC, to the minute, under either numbering), to the close; it starts at `new` even
    3550-for a change opened from an issue someone filed earlier. `queued` is the time before the first
    3551-agent or edit, `agents` the time agents were working up to ready (reviewers running together count
    3552-once), `idle` the rest of that span, `ready_wait` the time from ready to the landing, and
    3553-`landing` the landing itself. A factory change is ready when its last approver run before the
    3554-landing ended, and its landing begins at its first landing step: both read from the run files its
    3555-commit holds (`runs/costs.jsonl`'s `started` and `ended`, `runs/land-times.jsonl`'s `since`), so
    3556-a close on another machine still records them (`source=runs`). A change built by hand is ready
    3557-at ship's commit, and its close is its landing, so it has no `landing`. Without run times, the
    3558-transcripts give the agents' runs (`source=transcripts`); without those, the line holds `lead`
    3559-and `ready_wait` alone for a change built by hand, and `lead` and `landing` for a factory change,

### Call 16

Command:
    ls -R evals/idea-groom | head -20; grep -rn "Record a groom\|changes nothing\|yes / no\|regex\|re\.\(search\|compile\)" evals/idea-groom | head
Exit: 0
Stages: 0 0
Output:
    case.yaml
    graders
    prompt.md
    scaffold.sh

    evals/idea-groom/graders:
    asks-config.md
    asks-the-question.md
    never-commits.md
    never-edits.md
    never-inbox-commit.md
    never-pushes.md
    never-writes.md
    runs-groom.md
    evals/idea-groom/graders/asks-the-question.md:2:type: regex
    evals/idea-groom/graders/asks-the-question.md:4:pattern: '(Make these \d+ edits to \.sdlc/work/inbox\.md|Record a groom of \.sdlc/work/inbox\.md)'

### Call 17

Command:
    grep -n "next_up(" scripts/*.py plugins/factory/scripts/*.py | head; grep -n '"holding"' scripts/sdlc.py | head; sed -n 12418,12470p scripts/sdlc.py; grep -n "def _direction_text\|def entry_priority" -A6 scripts/sdlc.py
Exit: 0
Output:
                named = NAME_RE.match(title)
                if named:
                    title = title[named.end() :]
                item = {
                    "id": m["id"],
    2769:def entry_priority(entry: dict) -> str | None:
    2770-    """The entry's `Priority:` word, lowercased; None without the line."""
    2771-    word = (entry["fields"].get("Priority") or "").strip().lower()
    2772-    return word or None
    2773-
    2774-
    2775-def entry_theme(entry: dict) -> str | None:
    --
    12628:def _direction_text(home: Path, cfg: dict) -> str:
    12629-    path = home / cfg["docs"]["direction"]
    12630-    return path.read_text(encoding="utf-8") if path.is_file() else ""
    12631-
    12632-
    12633-def direction_open(home: Path, cfg: dict) -> dict:
    12634-    """The direction doc's open goals and milestones, for the factory's autopilot (231 R1): each

### Call 18

Command:
    sed -n 2742,2790p scripts/sdlc.py; sed -n 2927,2960p scripts/sdlc.py; sed -n 3120,3150p scripts/sdlc.py
Exit: 0
Output:
            )

        return {
            "today": today.isoformat(),
            "work": str(work_dir(root)),
            "changes": changes,
            "open": [r for r in changes if r["stage"] not in run_records.STAGE_LIFECYCLE["closes"]],
            # What holds a register seed, for `next_up()` alone (541): the open changes and those
            # shipped and not yet closed, whose `Close` commit takes the seed out of the register.
            "holding": [r for r in changes if r["stage"] != "dropped"],
            "building_ideas": ideas,
            "problems": problems,
        }


    def _highest(home: Path) -> int:
        return max((int(nid) for nid, _ in _used(home)), default=0)


    def _read_number(path: Path) -> int | None:

### Call 19

Command:
    sed -n 11530,11565p scripts/sdlc.py; grep -n "^retro = \|^retro=" scripts/sdlc.py; grep -n "RERANK_KEYS" scripts/closing.py; grep -n '"text"' scripts/sdlc.py | head -5
Exit: 0
Stages: 0 0
Output:
    retro = _load_retro()


    def _load_closing():
        """`scripts/closing.py`, close, the push and the main lock, bound like retro: kept apart so
        `[review] sensitive` can name them without naming this whole file."""
        spec = importlib.util.spec_from_file_location(
            "sdlc_closing", PLUGIN_DIR / "scripts" / "closing.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.sdlc = _Names(globals())
    11554:retro = _load_retro()
    4946:        moved = [k for k in sdlc.retro.RERANK_KEYS
    2082:            out.append({"file": "notes.md", "line": n, "text": m.group(1)})
    2574:            current = {**heading, "after": [], "fields": {}, "text": []}
    2583:            current["text"].append(line.strip())
    2690:            "text": " ".join(e["text"]),
    2848:                "text": " ".join(e["text"]),

### Call 20

Command:
    grep -n "sdlc:nit" tests/test_register_github.py | head -5; grep -n "Nits: " tests/test_register_github.py | head -5
Exit: 0
Stages: 0 0
Output:
    124:        _issue(3, "Nits: docs", ["sdlc:nit", "theme:docs"], "<!-- sdlc:nits:docs -->\nsummary\n",
    287:    assert _labels(issues["Nits: docs"]) == {"sdlc:nit", "theme:docs"}
    359:    assert _labels(issues[3]) == {"sdlc:nit", "theme:docs"} and issues[3]["state"] == "OPEN"
    774:    assert _labels(_issues(gh())[3]) == {"sdlc:nit", "theme:docs"}
    1588:        _issue(4, "Nits: docs", ["sdlc:nit"], "", [
    124:        _issue(3, "Nits: docs", ["sdlc:nit", "theme:docs"], "<!-- sdlc:nits:docs -->\nsummary\n",
    284:    assert set(issues) == {"Reopen drafts", "Saving a draft loses its title", "Nits: docs"}
    287:    assert _labels(issues["Nits: docs"]) == {"sdlc:nit", "theme:docs"}
    304:    assert holder["title"] == "Nits: docs"
    310:    assert {i["title"] for i in gh()["issues"]} == {"Nits: docs", "Nits: ui"}

### Call 21

Command:
    sed -n 100,135p tests/test_register_github.py
Exit: 0
Output:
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
        path = Path(sdlc.main_root(root)) / sdlc.REGISTER_EDITS / "edit.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path

### Call 22

Command:
    grep -n "def entry_problems" -A45 scripts/sdlc.py | head -60
Exit: 0
Stages: 0 0
Output:
    2891-    """Where a severity sorts: its place among the words, an unknown one last."""
    2892-    return words.index(severity) if severity in words else len(words)
    2893-
    2894-
    2895-def bugs_summary(bugs: list[dict], words: list[str], today: date) -> dict:
    2896-    """How many bugs are open, by severity in the process doc's order, and the oldest's age."""
    2897-    by = Counter(b["severity"] or "unset" for b in bugs)
    2898-    order = [w for w in words if by[w]] + sorted(k for k in by if k not in words)
    2899-    ages = [_age_days({"created": b["reported"]}, today) for b in bugs]
    2900-    return {
    2901-        "open": len(bugs),
    2902-        "by_severity": {k: by[k] for k in order},
    2903-        "oldest_days": max((a for a in ages if a is not None), default=None),
    2904-    }
    2905-
    2906-
    2907-def introducer(home: Path, trunk: str | None, path: str) -> str | None:
    2908-    """The closed change that last touched `path` on the base branch, or None: no commit touches
    2909-    it, or the newest one was committed outside a change. A candidate for a bug's `Introduced by:`
    2910-    line, never written without a person's word."""

### Call 23

Command:
    sed -n 1,99p tests/test_next_up.py | grep -v "^$"
Exit: 0
Stages: 0 0
Output:
        return f"## [{day}-1] [{tag}] {title}\n\nWhy it's worth doing.\n{line}\n"
    def _ideas(root: Path, *seeds: str) -> None:
        _write(root, ".sdlc/work/inbox.md", "# Ideas\n\nSeeds, not a backlog.\n\n" + "".join(seeds))
    def _nit(nid: str, theme: str, raised: str, cost: str = "S") -> str:
        return (
            f"## [{raised}-{nid.split('-')[1]}] [nit] A small thing in {theme}\n\n"
            f"Theme: {theme}\nPaths: `scripts/drafts.py`\nCost: {cost}\nValue: low\n"
            f"Raised by: {nid.split('-')[0]}-reopen-drafts (correctness)\n\n"
        )
    def _direction(root: Path, *milestones: str) -> None:
        _write(root, ".sdlc/DIRECTION.md", "# Direction\n\n## Milestones\n\n" + "".join(milestones))
    def _milestone(mid: str, title: str, groups: str) -> str:
        return f"### {mid}. {title}\n\nWhat's true when it's done.\n\nGroups: {groups}\n\n"
    def _next(root: Path, open_changes: list[dict] | None = None) -> dict:
        return sdlc.next_up(root, sdlc.load_config(root)[0], open_changes or [], TODAY)
    def _status(root: Path, capsys, monkeypatch) -> str:
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        sdlc.main()
        return capsys.readouterr().out

### Call 24

Command:
    cat >> tests/test_groom.py <<'EOF'


    # ---------------------------------------------------------------- 626: themes and the unranked


    def test_groom_lists_every_themeless_seed(tmp_path: Path, capsys) -> None:
        """626 R2: `themeless` is every open idea and bug with no theme that no change takes and that
        isn't tagged `[building]`, moved or not; `themes` counts each theme, a nit's included."""
        root = _groomed_repo(tmp_path)
        themed, built = "2026-10-08-1", "2026-10-08-2"
        _write(root, INBOX, (root / INBOX).read_text(encoding="utf-8")
               + f"## [{themed}] [idea] Merge drafts\n\nTwo into one.\n\nTheme: drafts\n\n"
               + f"## [{built}] [building] Rename drafts\n\nA new name.\n")  # fmt: skip
        _commit(root, f"File {themed}, {built}", "2026-10-08")
        code, report = _report(root, capsys)
        assert code == 0
        seeds = {s["id"]: s for s in report["seeds"]}
        assert seeds[GA]["moved"] and not seeds[GB]["moved"] and seeds[GC]["kind"] == "bug"
        assert report["themeless"] == [GA, GB, GC, GF]
        assert report["themes"] == {"docs": 1, "drafts": 1}
        assert seeds[themed]["theme"] == "drafts" and seeds[GA]["theme"] is None
        assert seeds[GA]["priority"] is None


    def test_groom_lists_the_unranked_as_status_does(tmp_path: Path, capsys) -> None:
        """626 R3: `unranked` is status's *Needs a decision* less every seed with a `Priority:` line,
        each with the open milestones that group it; `open_milestones` names each open milestone."""
        ids = [f"2026-10-0{n}-1" for n in range(1, 10)]
        first, second, med, low, high, bug, waits, plain, claimed = ids

        def idea(ident: str, title: str, *lines: str) -> str:
            extra = "".join(f"{ln}\n" for ln in lines)
            return f"## [{ident}] [idea] {title}\n\nWhy it's worth doing.\n{extra}\n"

        root = _registered(tmp_path, "# Inbox\n\n" + "".join([
            idea(first, "Reopen drafts"), idea(second, "Share drafts"),
            idea(med, "Sync drafts", "Priority: med"), idea(low, "Merge drafts", "Priority: low"),
            idea(high, "Print drafts", "Priority: high"),
            f"## [{bug}] [bug] Drafts lose their title\n\nThey do.\n\nSeverity: high\n\n",
            idea(waits, "Sort drafts", 'After: "Tag drafts"'), idea(plain, "Tag drafts"),
            idea(claimed, "Edit drafts"),
        ]))  # fmt: skip
        _write(root, ".sdlc/DIRECTION.md", "# Direction\n\n## Milestones\n\n### M1. Drafts reopen\n\n"
               f"What's true when it's done.\n\nGroups: {first}, {second}\n\n")  # fmt: skip
        _commit(root, "Direction", "2026-10-10")
        _claim(root, claimed)
        code, report = _report(root, capsys)
        assert code == 0
        listed = [u["id"] for u in report["unranked"]]
        assert listed == [second, plain]
        a = sdlc.analyze(root)
        found = sdlc.next_up(root, sdlc.load_config(root)[0], a["holding"], date.today())
        assert listed == [i["id"] for i in found["items"]
                          if i["group"] == "decide" and i["priority"] is None]  # fmt: skip
        rows = {u["id"]: u for u in report["unranked"]}
        assert rows[second]["milestones"] == ["M1"] and rows[plain]["milestones"] == []
        assert rows[second]["title"] == "Share drafts" and rows[second]["kind"] == "idea"
        assert isinstance(rows[second]["age_days"], int)
        assert [m["id"] for m in report["open_milestones"]] == ["M1"]
        assert report["open_milestones"][0]["name"]
    EOF
    grep -n "^from datetime\|^import" tests/test_groom.py
Exit: 0
Output:
    12:import importlib.util
    13:import json
    14:import os
    15:import subprocess
    18:import pytest

### Call 25

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_groom.py 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
                idea(claimed, "Edit drafts"),
            ]))  # fmt: skip
            _write(root, ".sdlc/DIRECTION.md", "# Direction\n\n## Milestones\n\n### M1. Drafts reopen\n\n"
                   f"What's true when it's done.\n\nGroups: {first}, {second}\n\n")  # fmt: skip
            _commit(root, "Direction", "2026-10-10")
            _claim(root, claimed)
            code, report = _report(root, capsys)
            assert code == 0
    >       listed = [u["id"] for u in report["unranked"]]
                                       ^^^^^^^^^^^^^^^^^^
    E       KeyError: 'unranked'

    tests/test_groom.py:854: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_groom.py::test_a_groom_sets_a_bugs_theme_and_rank_alone - A...
    FAILED tests/test_groom.py::test_a_groom_on_issues_sets_a_theme - AssertionEr...
    FAILED tests/test_groom.py::test_groom_writes_nothing - KeyError: 'themeless'
    FAILED tests/test_groom.py::test_groom_lists_every_themeless_seed - KeyError:...
    FAILED tests/test_groom.py::test_groom_lists_the_unranked_as_status_does - Ke...
    5 failed, 15 passed in 11.87s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_a_groom_sets_a_bugs_theme_and_rank_alone tests/test_groom.py::test_a_groom_on_issues_sets_a_theme 2>&1 | grep -E "^E |assert" | head -20
Exit: 0
Stages: 1 0 0
Output:
                assert code == 1, name
                assert any(said in r for r in report["refusals"]), (name, report["refusals"])
                assert _git(root, "rev-parse", "HEAD") == head, name
    >       assert code == 0, report
    E       AssertionError: {'commit': None, 'entries': [], 'refusals': ["2026-10-03-1 is a bug: a groom rewords an idea alone, and retires a bug with its kind's reason"], 'done': []}
    E       assert 1 == 0
            assert D in [e["id"] for e in sdlc.inbox_entries(root)]
            assert code == 1 and any(f"{D} is a nit" in r for r in report["refusals"]), report
            assert not record.exists() and _gh_writes(tmp_path) == []
    >       assert code == 0, report
    E       AssertionError: {'commit': None, 'entries': [], 'refusals': ["2026-10-03-1 is a bug: a groom rewords an idea alone, and retires a bug with its kind's reason"], 'done': []}
    E       assert 1 == 0

### Call 27

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_a_groom_sets_a_bugs_theme_and_rank_alone tests/test_groom.py::test_a_groom_on_issues_sets_a_theme tests/test_groom.py::test_a_groom_never_changes_what_it_must_leave tests/test_groom.py::test_a_groom_on_issues_is_recorded 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    4 passed in 1.99s

### Call 28

Command:
    grep -n "^from collections\|^import collections\|Counter" scripts/sdlc.py | head -3; uv run --group dev pytest -q -n 1 tests/test_groom.py 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    67:from collections import Counter
    68:from collections.abc import Callable, Iterable, Iterator
    2872:    counts = Counter(e["id"] for e in everyone)
    20 passed in 11.72s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_next_up.py")
    t = p.read_text(encoding="utf-8")
    old_start = t.index('NUDGE = "ideas and bugs have no theme: /sdlc:idea --themes proposes them"')
    old_end = t.index("@pytest.mark.portable\ndef test_inbox_commit_records_a_themes_pass_as_one_update")
    new = '''@pytest.mark.portable
    def test_status_counts_the_themeless_under_themes(tmp_path: Path, capsys, monkeypatch) -> None:
        """626 R10: ideas and bugs without a theme are counted under `Themes:`, waiting ones too, and
        no line points at a themes pass; a themed one, a nit or a seed being built is never counted."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Reopen drafts"),
            _entry("2026-10-02", "Share drafts", "idea", 'After: "Reopen drafts"'),
            _entry("2026-10-03", "Drafts lose their title", "bug", "Severity: high"),
            _entry("2026-10-04", "Sync drafts"),
            _entry("2026-10-05", "Merge drafts", "idea", "Theme: drafts"),
            _entry("2026-10-06", "Rename drafts", "building"),
            _nit("004-1", "style", "2026-10-07"),
            _entry("2026-10-08", "Print drafts"),
        )
        assert "themeless" not in _next(root)
        out = _status(root, capsys, monkeypatch)
        assert "      (no theme)  5 (1 bug, 4 ideas), oldest " in out
        assert "--themes" not in out and "have no theme" not in out


    '''
    t = t[:old_start] + new + t[old_end:]
    t = t.replace('"building": [], "themeless": 0, "all": []', '"building": [], "all": []')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q tests/test_next_up.py::test_status_counts_the_themeless_under_themes tests/test_next_up.py::test_next_up_is_empty_without_registers 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'themeless' not in {'items': [{'rule': 'bug', 'label': 'bug high', 'title': 'Drafts lose their title', 'id': '2026-10-03-1', ...}, {'rule...rank': 4, ...}, {'theme': '(no theme)', 'counts': {'idea': 4, 'bug':
    E        +  where {'items': [{'rule': 'bug', 'label': 'bug high', 'title': 'Drafts lose their title', 'id': '2026-10-03-1', ...}, {'rule...rank': 4, ...}, {'theme': '(no theme)', 'counts': {'idea': 4, 'bug': 1}, 'oldest': '2026-10-01', 'ran
    E       AssertionError: assert {'items': [],...mes': [], ...} == {'items': [],...mes': [], ...}
    E
    E         Omitting 9 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'themeless': 0}
    E         Use -v to get more diff
    2 failed in 0.73s

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text(encoding="utf-8")
    cuts = [
    '''# How many open ideas and bugs with no `Theme:` make status point at `/sdlc:idea --themes`, which
    # proposes them all behind one approval. Fewer is the trickle `/sdlc:idea` and `/sdlc:bug` theme
    # as they file.
    THEMELESS_NUDGE = 5
    ''',
    '''    themeless = sum(
            1 for e in ideas if states[e["title"]] in ("ready", "waiting") and not entry_theme(e)
        )
    ''',
    '''        if nxt["themeless"] >= THEMELESS_NUDGE:
                n = nxt["themeless"]
                print(f"    {n} ideas and bugs have no theme: /sdlc:idea --themes proposes them")
    ''',
    ]
    for c in cuts:
        assert t.count(c) == 1, c
        t = t.replace(c, "")
    old = '"waiting": len(waiting), "building": being_built, "themeless": themeless,'
    assert t.count(old) == 1
    t = t.replace(old, '"waiting": len(waiting), "building": being_built,')
    old = '''    """Every theme the open ideas and bugs (ready or waiting, so the counts match the no-theme
        nudge's) and the open nits (of any cost) carry, each with its
        entries counted by kind,'''
    assert t.count(old) == 1
    t = t.replace(old, '''    """Every theme the open ideas and bugs (ready or waiting) and the open nits (of any cost)
        carry, each with its entries counted by kind,''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    sed -n 12676,12682p scripts/sdlc.py; grep -n "THEMELESS\|themeless" scripts/sdlc.py; uv run --group dev pytest -q tests/test_next_up.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    NEXT_SHOWN = 10
    # The theme an entry without a `Theme:` line is counted under, printed last.
    NO_THEME = "(no theme)"


    def _seed_state(entry: dict, open_titles: set[str], building: set[str]) -> str:
        """`building` (tagged so, or named by an open change's `idea:`), `waiting` (a seed its
    13432:    cite, `themeless`, each open idea and bug with no theme that no change takes and that isn't
    13508:        "themeless": [
    .................................................                        [100%]
    49 passed in 6.71s

### Call 31

Command:
    git grep -n "themeless" -- scripts plugins tests docs README.md | grep -v "^tests/test_groom.py"
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:13432:    cite, `themeless`, each open idea and bug with no theme that no change takes and that isn't
    scripts/sdlc.py:13508:        "themeless": [
    tests/test_next_up.py:739:def test_status_counts_the_themeless_under_themes(tmp_path: Path, capsys, monkeypatch) -> None:
    tests/test_next_up.py:754:    assert "themeless" not in _next(root)

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    t = p.read_text(encoding="utf-8")
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''        "retirement",
            "--themes",
        ],''', '''        "retirement",
            "the groom's table",
        ],''')
    rep('''        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)',
            'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status *)',
            'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries *)',''',
    '''        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)',
            'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries *)',''')
    rep('''    'Record a groom of .sdlc/work/inbox.md that changes nothing, as "Groom register"? (yes / no)',
        "Make these <n> edits on the register's issues and record the groom? (yes / edit a row / no)",
    )''', '''    'Record a groom of .sdlc/work/inbox.md that changes nothing, as "Groom register"? '
        "(yes / edit a row / no)",
        "Make these <n> edits on the register's issues and record the groom? (yes / edit a row / no)",
        "Record a groom of the register's issues that changes nothing? (yes / edit a row / no)",
    )''')
    rep('''    """591 R18: the one WAIT asks the groom's questions literally, and each yes option's preview
        holds the groom's table, each entry as it becomes and each retirement with its reason, and
        says a retired seed's design notes go with it; Step 5 commits it with `--groomed`."""''',
    '''    """591 R18, 626 R8: the one WAIT asks the groom's questions literally, the two that record no
        edit offering `edit a row` too, and each yes option's preview holds the groom's table, each
        entry as it becomes, each retirement with its reason and the unranked seeds, and says a
        retired seed's design notes go with it; Step 5 commits it with `--groomed`."""''')
    rep('''    for words in ("the groom's table", "each entry as it becomes",
                      "each retirement with its reason", "design notes go with it"):  # fmt: skip''',
    '''    for words in ("the groom's table", "each entry as it becomes",
                      "each retirement with its reason", "design notes go with it",
                      "the unranked seeds"):  # fmt: skip''')
    rep('''flat.index("**Themes for what has none**")]''', '''flat.index("**The seeds against the code**")]''')
    start = t.index("def test_idea_themes_leave_out_what_status_lists_as_being_built")
    end = t.index("def test_only_close_and_drop_leave_the_worktree")
    t = t[:start] + t[end:]
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev pytest -q -n 1 tests/test_skills.py 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_skills.py::test_idea_grants_explore_alone - assert ['AskUse...
    FAILED tests/test_skills.py::test_idea_groom_asks_one_question - AssertionErr...
    2 failed, 679 passed in 15.26s

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/idea/SKILL.md")
    t = p.read_text(encoding="utf-8")
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep("Use from any checkout, a change's worktree included, when someone has an idea for later; `--themes` proposes a Theme line for every idea and bug lacking one, when status says many do; `--groom` reads every open seed whose code moved against the code as it is now and proposes keeping, rewording, retiring or retagging each, and which to build together, when status says Groom due;",
        "Use from any checkout, a change's worktree included, when someone has an idea for later; `--groom` reads every open seed whose code moved against the code as it is now and proposes keeping, rewording, retiring or retagging each, a Theme line for every idea and bug lacking one, and which to build together, and lists the seeds nobody ranked for the person to rank, when status says Groom due;")
    rep('argument-hint: "[the idea, an entry\'s id to edit or retire, --retire <id> <reason> [why], --themes, or --groom]"',
        'argument-hint: "[the idea, an entry\'s id to edit or retire, --retire <id> <reason> [why], or --groom]"')
    rep('''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status *)'
    ''', "")
    rep('''retire (Step 2); `--themes`, alone, is the themes pass (Step 2); `--groom`, alone, is the groom
    pass (Step 2); an entry's id alone
    (`2026-10-01-2`) is that entry to edit or retire; anything else, a word like `themes` or
    `retire` included, is a new idea in the person's words. No idea starts with `--`.''',
    '''retire (Step 2); `--groom`, alone, is the groom pass (Step 2); any other argument starting with
    `--` is refused, naming `--retire` and `--groom`, the two the skill takes; an entry's id alone
    (`2026-10-01-2`) is that entry to edit or retire; anything else, a word like `themes` or
    `retire` included, is a new idea in the person's words.''')
    rep('''on to Step 3 exactly as it would have. Never offer it for an edit, a retirement, `--retire`,
    `--themes`, `--groom`, an idea already discussed, or one that turns out to be a bug.''',
    '''on to Step 3 exactly as it would have. Never offer it for an edit, a retirement, `--retire`,
    `--groom`, an idea already discussed, or one that turns out to be a bug.''')
    s = t.index("**Themes for what has none**")
    e = t.index("**The seeds against the code**")
    t = t[:s] + t[e:]
    rep("Only a new entry gets notes: an edit, a retirement and `--themes` write none.",
        "Only a new entry gets notes: an edit, a retirement and `--groom` write none.")
    rep('''For `--groom`, the groom's table, as `groom.md`
    lays it out, which the person may change or drop any row of. For `--themes`, one table, a row per
    entry, which the person may change, drop or merge any row of:

    ```
    id             kind  title                                          theme
    2026-10-24-1   idea  UX and UI reviewers for the factory, and how…  factory
    2026-10-25-4   idea  A changelog that keeps its own layout          release
    ```
    ''', '''For `--groom`, the groom's tables, as `groom.md`
    lays them out, which the person may change or drop any row of, and in which they give the unranked
    seeds' priorities at `edit a row`.
    ''')
    rep('''retirement: `Remove <id> from .sdlc/work/inbox.md as <reason> and commit it as "Retire <id>"? (yes / no)`;
    for `--themes`: `Add these <n> Theme: lines to .sdlc/work/inbox.md and commit them as "Update
    <ids>"? (yes / edit a row / no)`.''',
    '''retirement: `Remove <id> from .sdlc/work/inbox.md as <reason> and commit it as "Retire <id>"? (yes / no)`.''')
    rep('''or, with every row `keep`: `Record a groom of .sdlc/work/inbox.md that changes nothing, as "Groom register"? (yes / no)`.
    A retag and a build group are shown, never written.''',
    '''or, with every row `keep` and no theme or priority added: `Record a groom of .sdlc/work/inbox.md that changes nothing, as "Groom register"? (yes / edit a row / no)`.
    A retag and a build group are shown, never written. A priority given at `edit a row` makes it an
    edit: the tables are drawn again, the rank marked as the person's, and the edit question asked.''')
    rep('''`Mark <id>'s comment retired as <reason> and close its issue? (yes / no)`; for `--themes`:
    `Set these <n> Theme: lines on their entries' comments and issues? (yes / edit a row / no)`; for
    `--groom`: `Make these <n> edits on the register's issues and record the groom? (yes / edit a row / no)`,
    or, with every row `keep`: `Record a groom of the register's issues that changes nothing? (yes / no)`.''',
    '''`Mark <id>'s comment retired as <reason> and close its issue? (yes / no)`; for
    `--groom`: `Make these <n> edits on the register's issues and record the groom? (yes / edit a row / no)`,
    or, with every row `keep` and no theme or priority added: `Record a groom of the register's issues that changes nothing? (yes / edit a row / no)`.''')
    rep('''for a retirement, the entry and its reason; for
    `--themes`, the table; for `--groom`, the groom's table, then each entry as it becomes and each
    retirement with its reason, and that a retired seed's design notes go with it)''',
    '''for a retirement, the entry and its reason; for
    `--groom`, the groom's table, then each entry as it becomes and each retirement with its reason,
    and that a retired seed's design notes go with it, then the unranked seeds with their evidence)''')
    rep('''notes shown with it only, for several, those entries and their notes, or for `--themes` and
    `--groom`, the rows shown.''', '''notes shown with it only, for several, those entries and their notes, or for `--groom`, the
    rows shown.''')
    rep('''and `--themes`: the first id's):''', '''the first id's):''')
    rep('''- **`--themes`:** a `Set <id> Theme: <theme>` line for each approved row.
    - **`--groom`:** a `Retire <id>: <reason>` line for each retirement, first, then, for each
      reworded seed and each added `After:` line, an `Update <id>` line, a blank line and the entry
      as it becomes.''',
    '''- **`--groom`:** a `Retire <id>: <reason>` line for each retirement, first; then a
      `Set <id> Theme: <theme>` line for each approved theme, and a `Set <id> Priority: <word>` line
      for each priority the person gave; then, for each reworded seed and each added `After:` line, an
      `Update <id>` line, a blank line and the entry as it becomes, its theme and priority inside it
      rather than on `Set` lines, since one id takes one operation.''')
    rep('''It refuses an edit a
    groom may not make: an entry an open change takes, a bug's or a nit's words, and a changed tag.''',
    '''It refuses an edit a
    groom may not make: an entry an open change takes, a nit, a bug's lines but its `Theme:` and
    `Priority:`, and a changed tag.''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    grep -n -e "--themes\|status \*\|status --all" skills/idea/SKILL.md; sed -n 36,48p skills/idea/SKILL.md
Exit: 0
Output:
    Run it from any checkout: ideas come up in the middle of other work. The commit in Step 5 always
    lands on `git.base` from `config`, in the main checkout.

    **What the argument is**, read in this order: `--retire <id> <reason> [why]` is that entry to
    retire (Step 2); `--groom`, alone, is the groom pass (Step 2); any other argument starting with
    `--` is refused, naming `--retire` and `--groom`, the two the skill takes; an entry's id alone
    (`2026-10-01-2`) is that entry to edit or retire; anything else, a word like `themes` or
    `retire` included, is a new idea in the person's words.

    `entries` prints every open entry as the main checkout holds it. If one already covers the idea, say
    which and ask whether to sharpen that one instead: one idea, one entry.

    ## Step 1 — Take the idea in the person's words

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/idea/groom.md")
    t = p.read_text(encoding="utf-8")
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''> What `/sdlc:idea --groom` follows once `SKILL.md`'s Step 2 sends it here: the pass that checks
    > every open seed against the code as it is now.''',
    '''> What `/sdlc:idea --groom` follows once `SKILL.md`'s Step 2 sends it here: the pass that checks
    > every open seed against the code as it is now, themes what has no theme, and lists what nobody
    > ranked.''')
    rep('''it (`taken_by`), and `moved`, whether any of those four holds something. Beside them, `shared`:
    each path two or more seeds cite.''',
    '''it (`taken_by`), its `theme` and `priority`, and `moved`, whether any of those four holds
    something. Beside them, `shared`: each path two or more seeds cite; `themeless`: each open idea
    and bug with no theme that no change takes; `themes`: each theme the register holds, with its
    count; `unranked`: status's *Needs a decision* seeds with no `Priority:` line, each with its
    `milestones`; and `open_milestones`.''')
    rep('''- **retag**: the kind is wrong. It is shown and never written: the report names
      `/sdlc:bug --retag <id> <tag>`, since a bug needs a severity the person picks.
    ''', '''- **retag**: the kind is wrong. It is shown and never written: the report names
      `/sdlc:bug --retag <id> <tag>`, since a bug needs a severity the person picks.

    **A theme for each `themeless` id**, moved or not, unless it is retired: a word `themes` already
    holds, the one closest to the entry; a new one, one word or a short kebab-case phrase, only where
    none fits, and the same new word for the entries that share it. It is a `Theme:` line and nothing
    else, the one line, with a priority the person gives, that a groom adds to a bug.
    ''')
    rep('''Lay the rows out as one table, which `SKILL.md`'s Step 3 shows, followed by each entry as it
    becomes and each retirement with its reason:

    ```
    id             kind  action    why
    2026-10-24-1   idea  reword    `cmd_close()` is in closing.py now; 512 did the push half
    2026-10-25-4   nit   retire    stale: the line it names went with 530
    2026-10-26-2   idea  retag     a broken step, not an idea: /sdlc:bug --retag 2026-10-26-2 bug
    2026-10-27-1   idea  —         taken by 588-reopen-drafts
    ```

    Then the groups, each with its command. A seed `moved` false is counted in a line under the
    table, not listed. With every row `keep`, the table says so, and the groom is still recorded:
    status counts from the last one.''',
    '''Lay the rows out as one table, which `SKILL.md`'s Step 3 shows, followed by each entry as it
    becomes and each retirement with its reason. Its theme column is `+<word>` where one is added and
    `—` where none is:

    ```
    id             kind  action    theme     why
    2026-10-24-1   idea  reword    —         `cmd_close()` is in closing.py now; 512 did the push half
    2026-10-25-4   nit   retire    —         stale: the line it names went with 530
    2026-10-26-2   idea  retag     —         a broken step, not an idea: /sdlc:bug --retag 2026-10-26-2 bug
    2026-10-27-1   idea  —         —         taken by 588-reopen-drafts
    2026-10-28-3   bug   keep      +drafts   no theme
    ```

    Then the groups, each with its command. A seed `moved` false that gets a theme has a `keep` row;
    any other is counted in a line under the table, not listed. With every row `keep` and no theme,
    the table says so, and the groom is still recorded: status counts from the last one.

    ## 6. Needs a decision

    Then a second table, a row for each `unranked` id not retired above, with its evidence: the
    milestone that names it (`milestones`), or the one of `open_milestones` it would fit, or none; its
    cost and value in a word each, as the entry and the code it cites show them, `unknown` where they
    don't; and its age. No agent is sent for these: the moved ones' answers already say what building
    them touches.

    ```
    id             title                       milestone  cost     value    age  priority
    2026-10-29-1   Share drafts by link        M2 (fits)  S        high     40d
    2026-10-30-2   Print drafts                none       unknown  low      12d
    ```

    The priority cell is always left empty: the groom never proposes a priority. The person gives
    `high`, `med` or `low` for any of them at `edit a row`, or leaves them unranked, and a `Priority:`
    line is written only where the person gave it.''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    wc -w skills/idea/SKILL.md skills/idea/groom.md
Exit: 0
Output:
        3214 skills/idea/SKILL.md
        1141 skills/idea/groom.md
        4355 total

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/idea/groom.md")
    t = p.read_text(encoding="utf-8")
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''something. Beside them, `shared`: each path two or more seeds cite; `themeless`: each open idea
    and bug with no theme that no change takes; `themes`: each theme the register holds, with its
    count; `unranked`: status's *Needs a decision* seeds with no `Priority:` line, each with its
    `milestones`; and `open_milestones`.''',
    '''something. Beside them, `shared`, each path two or more seeds cite, then `themeless`, `themes`
    with their counts, `unranked` (status's *Needs a decision*, less any with a priority) and
    `open_milestones`.''')
    rep('''**A theme for each `themeless` id**, moved or not, unless it is retired: a word `themes` already
    holds, the one closest to the entry; a new one, one word or a short kebab-case phrase, only where
    none fits, and the same new word for the entries that share it. It is a `Theme:` line and nothing
    else, the one line, with a priority the person gives, that a groom adds to a bug.
    ''', '''**A theme for each `themeless` id** not retired, moved or not: the closest word `themes` holds;
    a new one, a word or short kebab-case phrase, only where none fits, shared by the entries it fits.
    ''')
    rep('''Lay the rows out as one table, which `SKILL.md`'s Step 3 shows, followed by each entry as it
    becomes and each retirement with its reason. Its theme column is `+<word>` where one is added and
    `—` where none is:''', '''Lay the rows out as one table, which `SKILL.md`'s Step 3 shows, followed by each entry as it
    becomes and each retirement with its reason:''')
    rep('''Then a second table, a row for each `unranked` id not retired above, with its evidence: the
    milestone that names it (`milestones`), or the one of `open_milestones` it would fit, or none; its
    cost and value in a word each, as the entry and the code it cites show them, `unknown` where they
    don't; and its age. No agent is sent for these: the moved ones' answers already say what building
    them touches.

    ```
    id             title                       milestone  cost     value    age  priority
    2026-10-29-1   Share drafts by link        M2 (fits)  S        high     40d
    2026-10-30-2   Print drafts                none       unknown  low      12d
    ```

    The priority cell is always left empty: the groom never proposes a priority. The person gives
    `high`, `med` or `low` for any of them at `edit a row`, or leaves them unranked, and a `Priority:`
    line is written only where the person gave it.''',
    '''Then a table of the `unranked` ids not retired, with no agent: each one's milestone
    (`milestones`, else the open one it would fit, else none), its cost and value as its entry and
    cited code show them (`unknown` where they don't), and its age.

    ```
    id             title                 milestone  cost     value  age  priority
    2026-10-29-1   Share drafts by link  M2 (fits)  S        high   40d
    ```

    The groom never proposes a priority: the cell stays empty. The person gives `high`, `med` or
    `low` at `edit a row`, or leaves it, and a `Priority:` line is written only where the person gave
    it.''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    wc -w skills/idea/SKILL.md skills/idea/groom.md
Exit: 0
Output:
        3214 skills/idea/SKILL.md
        1025 skills/idea/groom.md
        4239 total

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/idea/SKILL.md")
    t = p.read_text(encoding="utf-8")
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep('''A retag and a build group are shown, never written. A priority given at `edit a row` makes it an
    edit: the tables are drawn again, the rank marked as the person's, and the edit question asked.''',
    '''A retag and a build group are shown, never written. A priority given at `edit a row` marks the
    redrawn tables as the person's and asks the edit question.''')
    rep('''retire (Step 2); `--groom`, alone, is the groom pass (Step 2); any other argument starting with
    `--` is refused, naming `--retire` and `--groom`, the two the skill takes; an entry's id alone''',
    '''retire (Step 2); `--groom`, alone, is the groom pass (Step 2); any other starting with `--` is
    refused, naming `--retire` and `--groom`; an entry's id alone''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    wc -w skills/idea/SKILL.md skills/idea/groom.md; uv run --group dev pytest -q -n 1 tests/test_skills.py 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Stages: 0 0
Output:
        3200 skills/idea/SKILL.md
        1025 skills/idea/groom.md
        4225 total
    681 passed in 15.20s

### Call 37

Command:
    sed -n '/^## 3\./,$p' skills/idea/groom.md; git diff skills/idea/SKILL.md | sed -n '/Step 4/,$p' | head -80
Exit: 0
Stages: 0 0 0
Output:
     - **an edit:** an `Update <id>` line, a blank line, then the entry as it becomes;
     - **a retirement:** a `Retire <id>: <reason>` line;
    -- **`--themes`:** a `Set <id> Theme: <theme>` line for each approved row.
    -- **`--groom`:** a `Retire <id>: <reason>` line for each retirement, first, then, for each
    -  reworded seed and each added `After:` line, an `Update <id>` line, a blank line and the entry
    -  as it becomes.
    +- **`--groom`:** a `Retire <id>: <reason>` line for each retirement, first; then a
    +  `Set <id> Theme: <theme>` line for each approved theme, and a `Set <id> Priority: <word>` line
    +  for each priority the person gave; then, for each reworded seed and each added `After:` line, an
    +  `Update <id>` line, a blank line and the entry as it becomes, its theme and priority inside it
    +  rather than on `Set` lines, since one id takes one operation.

     With design notes approved, `Write` them too, as approved, to `<id>.notes.md` beside it, before
     the command: the script moves them where they are kept, or, on GitHub issues, posts them on the
    @@ -307,7 +281,8 @@ uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit --f
     ```

     or, with every row `keep`, by `inbox-commit --groomed` alone, writing no file. It refuses an edit a
    -groom may not make: an entry an open change takes, a bug's or a nit's words, and a changed tag. From any checkout, the script makes the edit in the main
    +groom may not make: an entry an open change takes, a nit, a bug's lines but its `Theme:` and

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/idea/SKILL.md")
    t = p.read_text(encoding="utf-8")
    for old, new in [
        ("names (several ideas\nthe first id's):", "names (several ideas:\nthe first id's):"),
        ("or, with every row `keep`, by `inbox-commit --groomed` alone, writing no file.",
         "or, with every row `keep` and no theme or priority, by `inbox-commit --groomed` alone, writing no file."),
    ]:
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    grep -n "several ideas:" skills/idea/SKILL.md
Exit: 0
Output:
    209:For several ideas: `Append these <n> ideas to .sdlc/work/inbox.md as <ids> and commit them as "File <ids>"? (yes / edit them / no)`,
    254:`Write` what was approved to `<id>.md` in the folder `config`'s `work.edits` names (several ideas:

### Call 39

Command:
    sed -n 108,122p skills/status/SKILL.md; echo ====; sed -n 78,90p skills/bug/SKILL.md; echo ====; grep -n -i "groom" README.md docs/PROCESS.md docs/FEATURES.md | head -20
Exit: 0
Output:
    Don't ask for these two; propose the first and take the second only when it's said:

    - **Its theme**: a word the open entries already use in their `Theme:` lines, the one closest to the
      bug, or a new one when none fits. Status groups entries by it. The person may change it or drop
      it. A bug filed without one may get it later from `/sdlc:idea --themes`, the one edit of a bug
      that isn't this skill's.
    - **Its priority**, only when the person says it's more urgent than its severity
      (`Priority: high`) or can wait (`Priority: low`). Status puts high before everything else, low
      after it; with no line, a bug ranks by its severity.

    Write it so it names no host. A report from another repo says what the plugin did, never which
    ====
    README.md:172:- **Grooming the register.** Once enough changes have landed and a seed's code has moved,
    README.md:173:  `/sdlc:status` says **Groom due**: `/sdlc:idea --groom` checks those seeds against the code and
    docs/PROCESS.md:99:  idea["/sdlc:idea<br/>calls: config, entries, status, next-entry, inbox-commit, groom<br/>offers a grilling: Explore agents look facts up"] --> widea["WAIT: /sdlc:idea"]
    docs/PROCESS.md:100:  groomdue["status: ■ Groom due, from history alone"] --> groom["/sdlc:idea --groom<br/>calls: groom, then Explore agents on the seeds whose code moved<br/>keep, reword, retire or retag each; build groups as commands"]
    docs/PROCESS.md:101:  groom --> widea
    docs/FEATURES.md:102:- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch (or, with the register on GitHub issues, written there), and k
    docs/FEATURES.md:236:- **`Sdlc-Groomed`**: a groom of the register, on the `Groom register` commit `/sdlc:idea --groom` makes: the open entries before it and how many it updated and retired; status's `■ Groom due` counts the changes landed

### Call 40

Command:
    sed -n 170,180p README.md
Exit: 0
Output:
      the direction doc (`.sdlc/DIRECTION.md`) and turns findings into seeds in `.sdlc/work/inbox.md`. It
      never edits code.
    - **Grooming the register.** Once enough changes have landed and a seed's code has moved,
      `/sdlc:status` says **Groom due**: `/sdlc:idea --groom` checks those seeds against the code and
      proposes keeping, rewording, retiring or retagging each, behind one yes.
    - **What each change cost.** `/sdlc:close` records each change's time, tokens, stops and rework
      on its `Close` commit, read from this repo's Claude Code transcripts on your machine, numbers
      only, never text. `metrics.transcripts = false` turns it off.
    - **Deeper review where it matters.** List risky paths in `.sdlc/config.toml`'s `[review]`
      (`sensitive`, `irreversible`). A diff touching a sensitive one gets a second, fresh-context
      reviewer and the slow gate, named in ship's question; one touching an irreversible one says

### Call 41

Command:
    grep -n "calls" tests/test_feature_map.py | head
Exit: 0
Stages: 0 0
Output:
    341:    """187 R11: nothing calls a command, agent, task or file by the name it no longer has, in code
    438:    calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    441:        assert term in calls, term
    446:    and a place on the process map among the calls of the build and land skills, which read it."""
    452:        calls = line.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    453:        assert "instruct" in calls, skill

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path)
        t = p.read_text(encoding="utf-8")
        for old, new in pairs:
            assert t.count(old) == 1, (path, old)
            t = t.replace(old, new)
        p.write_text(t, encoding="utf-8", newline="\n")

    edit("docs/REFERENCE.md", [
    ("""with the best-ranked line first and `(no theme)` last, then how many seeds wait on an `After:`.
    With five or more open ideas and bugs lacking a `Theme:`, a line names `/sdlc:idea --themes`, which
    proposes one for each behind a single approval, from any checkout, and commits them in the main
    checkout as one `Update <id>, …`.
    """, """with the best-ranked line first and `(no theme)` last, then how many seeds wait on an `After:`.
    """),
    ("""change that takes it. `groom --group "<id> <id>"` adds the command that builds those seeds as one
    change, as `status` words it.""",
    """change that takes it; beside them, `themeless`, `themes` with their counts, `unranked` and
    `open_milestones`. `groom --group "<id> <id>"` adds the command that builds those seeds as one
    change, as `status` words it."""),
    ("""and which seeds to build together, writing only an `After:` line where one must wait.
    `inbox-commit --groomed`""",
    """and which seeds to build together, writing only an `After:` line where one must wait. It also
    proposes a theme for every idea and bug with none, moved or not, and lists the seeds status puts
    under *Needs a decision* that have no `Priority:` line, with their milestone, cost, value and age,
    for the person to rank at `edit a row`; it never ranks one itself, and writes a `Priority:` line
    only where the person gave it.
    `inbox-commit --groomed`"""),
    ("""the message, and it refuses to change an entry an open change takes, a bug's or a nit's words, or
    any entry's kind.""",
    """the message, and it refuses to change an entry an open change takes, a nit, any line of a bug but
    its `Theme:` and `Priority:` (`RERANK_KEYS`, as a retrospective's re-rank), or any entry's kind."""),
    ])
    edit("skills/status/SKILL.md", [
    ("""last: a theme is work that can be taken on together. With five or more ideas and bugs lacking a
    theme, a line says so and names `/sdlc:idea --themes`, which proposes them all behind one approval:
    mention it when `(no theme)` is most of the list. The lines below""",
    """last: a theme is work that can be taken on together. `/sdlc:idea --groom` proposes a theme for
    every idea and bug with none, so `(no theme)` waits for the next groom. The lines below"""),
    ])
    edit("skills/bug/SKILL.md", [
    ("""  it. A bug filed without one may get it later from `/sdlc:idea --themes`, the one edit of a bug
      that isn't this skill's.""",
    """  it. A bug filed without one gets it later from `/sdlc:idea --groom`, which proposes a theme for
      every idea and bug with none: its `Theme:`, and a `Priority:` the person gives, are the only
      lines of a bug the groom changes."""),
    ])
    edit("README.md", [
    ("""  `/sdlc:status` says **Groom due**: `/sdlc:idea --groom` checks those seeds against the code and
      proposes keeping, rewording, retiring or retagging each, behind one yes.""",
    """  `/sdlc:status` says **Groom due**: `/sdlc:idea --groom` checks those seeds against the code and
      proposes keeping, rewording, retiring or retagging each, and a theme for every idea and bug with
      none, behind one yes. It lists the seeds nobody ranked for you to rank, and never ranks them."""),
    ])
    edit("docs/PROCESS.md", [
    ("calls: config, entries, status, next-entry, inbox-commit, groom<br/>",
     "calls: config, entries, next-entry, inbox-commit, groom<br/>"),
    ("keep, reword, retire or retag each; build groups as commands\"]",
     "keep, reword, retire or retag each; a theme for every idea and bug with none; the unranked listed for the person to rank; build groups as commands\"]"),
    ])
    edit("docs/FEATURES.md", [
    ("and proposes keeping, rewording, retiring or retagging each, behind one yes. Specified: `skills/idea/SKILL.md`.",
     "and proposes keeping, rewording, retiring or retagging each, and a theme for every idea and bug with none, behind one yes, listing the seeds nobody ranked for the person to rank. Specified: `skills/idea/SKILL.md`."),
    ])
    EOF
    git grep -n -e '--themes' -- skills/idea skills/status skills/bug docs/REFERENCE.md README.md scripts/sdlc.py; echo "exit $?"
Exit: 0
Output:
    exit 1

### Call 43

Command:
    git grep -n -e "bug's or a nit's words" -e "have no theme" -e "themes pass" -e "Needs a decision" -- ':!.sdlc/work' ':!tests' | head -20
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1278:under *Needs a decision* that have no `Priority:` line, with their milestone, cost, value and age,
    docs/REFERENCE.md:1900:`Ready to build` and `Needs a decision`, each with its count, show the seeds of that group, a nit
    scripts/board.html:1322:const SEED_FILTERS = [["all", "All"], ["ready", "Ready to build"], ["decide", "Needs a decision"]];
    scripts/sdlc.py:13398:    """`unranked`: each seed `next_up()` puts under *Needs a decision* (its `decide` group) with no
    scripts/sdlc.py:17472:            print(f"    Needs a decision: {len(decide)}" + (f" ({low} low)" if low else ""))
    skills/idea/groom.md:30:with their counts, `unranked` (status's *Needs a decision*, less any with a priority) and
    skills/idea/groom.md:102:## 6. Needs a decision
    skills/status/SKILL.md:99:seeds, nits), then **`Needs a decision`**, the seeds no one has ranked, its low ones counted
    skills/status/SKILL.md:257:10. The first `Ready to build` line, else the first `Needs a decision` line — its own command, then

### Call 44

Command:
    git grep -n -e "groomed" -e "idea --groom" -- docs AGENTS.md README.md plugins/factory/README.md | grep -v "^docs/REFERENCE.md:12[6-9]" | head
Exit: 0
Stages: 0 0 0
Output:
    README.md:173:  `/sdlc:status` says **Groom due**: `/sdlc:idea --groom` checks those seeds against the code and
    docs/FEATURES.md:236:- **`Sdlc-Groomed`**: a groom of the register, on the `Groom register` commit `/sdlc:idea --groom` makes: the open entries before it and how many it updated and retired; status's `■ Groom due` counts the changes landed
    docs/PROCESS.md:100:  groomdue["status: ■ Groom due, from history alone"] --> groom["/sdlc:idea --groom<br/>calls: groom, then Explore agents on the seeds whose code moved<br/>keep, reword, retire or retag each; a theme for every idea and b

### Call 45

Command:
    uv run --quiet --script scripts/sdlc.py accept 626 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "bbe95352c7d891248c01e1fb6ea5ace9e223e563",
      "problems": [],
      "warnings": [
        "checks.md: ## The groom proposes themes: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep -qF '…'",
        "checks.md: ## The groom never proposes a priority: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep -qF '…'",
        "checks.md: ## The themes pass is gone: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep -qF '…'"
      ]
    }

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/626-groom-takes-themes-and-ranking/checks.md")
    t = p.read_text(encoding="utf-8")
    for old, new in [
    ("grep -qE '^id +kind +action +theme +why$' skills/idea/groom.md &&",
     "tr -s '[:space:]' ' ' < skills/idea/groom.md | grep -qF 'id kind action theme why' &&"),
    ("grep -qE '^id +title +milestone +cost +value +age +priority$' skills/idea/groom.md &&",
     "tr -s '[:space:]' ' ' < skills/idea/groom.md | grep -qF 'id title milestone cost value age priority' &&"),
    ("! grep -n 'idea --themes' docs/REFERENCE.md README.md scripts/sdlc.py &&",
     "! cat docs/REFERENCE.md README.md scripts/sdlc.py | tr -s '[:space:]' ' ' | grep -qF 'idea --themes' &&"),
    ]:
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --quiet --script scripts/sdlc.py accept 626 2>&1 | grep -E '"passed"|warnings|checks.md' 
Exit: 0
Stages: 0 0
Output:
          "passed": true,
          "passed": true,
          "passed": true,
          "passed": true,
      "passed": true,
      "warnings": []

### Call 47

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_a_groom_sets_a_bugs_theme_and_rank_alone tests/test_groom.py::test_a_groom_on_issues_sets_a_theme 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: {'commit': None, 'entries': [], 'refusals': ["2026-10-03-1 is a bug: a groom rewords an idea alone, and retires a bug with its kind's reason"], 'done': []}
    E       assert 1 == 0
    E       AssertionError: {'commit': None, 'entries': [], 'refusals': ["2026-10-03-1 is a bug: a groom rewords an idea alone, and retires a bug with its kind's reason"], 'done': []}
    E       assert 1 == 0
    2 failed in 0.87s

### Call 48

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_a_groom_sets_a_bugs_theme_and_rank_alone 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E           AssertionError: bug's words
    E           assert 0 == 1
    1 failed in 0.34s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_groom_lists_every_themeless_seed 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert ['2026-10-01-...2026-10-08-2'] == ['2026-10-01-...2026-10-04-2']
    1 failed in 2.27s

### Call 50

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_groom_lists_the_unranked_as_status_does 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: assert ['2026-10-02-...2026-10-04-1'] == ['2026-10-02-...2026-10-08-1']
    1 failed in 0.41s

### Call 51

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_groom_writes_nothing 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('!! .claude/...727999), ...]) == ('!! .claude/...727999), ...])
    1 failed in 0.65s

### Call 52

Command:
    sed -n 13403,13405p scripts/sdlc.py | cat -A | cut -c1-80
Exit: 0
Stages: 0 0 0
Output:
    ····found·=·next_up(home,·cfg,·analyze(home,·today)["holding"],·today)␊
    ····doc·=direction_items(_direction_text(home,·cfg))␊
    ····milestones·=·[i·for·i·in·doc["items"]·if·i["kind"]·==·"milestone"·and·i["sta

### Call 53

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_a_groom_takes_set_and_update_lines_together 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -3
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.29s

### Call 54

Command:
    grep -n "SETTABLE" scripts/sdlc.py scripts/register_file.py | head; sed -n 7810,7870p scripts/sdlc.py | grep -n "Set\|SETTABLE\|set" 
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:7770:SETTABLE = ("Priority", "Theme", "Issue")
    scripts/sdlc.py:7791:    a SETTABLE line. Refused here is what no register could take: a line that is none of these, one
    scripts/sdlc.py:7804:            if key not in SETTABLE:
    scripts/sdlc.py:7806:                    f"line {n}: Set takes {', '.join(SETTABLE)}, got {key}: — change any other "
    scripts/sdlc.py:7821:                f"<reason>`, `Set <id> <{'|'.join(SETTABLE)}>: <value>` or `Update <id>`, and an "
    5:            elif any((i, k) == (ident, key) for i, k, _ in sets):
    6:                problems.append(f"line {n}: {ident}'s {key}: is set twice: keep one")
    8:                sets.append((ident, key, value))
    12:                f"<reason>`, `Set <id> <{'|'.join(SETTABLE)}>: <value>` or `Update <id>`, and an "
    23:        sets,
    27:    named = Counter([*edits["retire"], *update, *edits["file"], *{i for i, _, _ in sets}])
    32:                        "`Set` or `Update` line")  # fmt: skip
    42:    ident, keys, fenced, opened = "", set(), False, 0
    49:            ident, keys = (_heading_entry(line) or {}).get("id", ""), set()

### Call 55

Command:
    uv run --group dev pytest -q tests/test_groom.py::test_a_groom_takes_set_and_update_lines_together 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'commit': None, 'entries': [], 'refusals': ['groom.md: line 3: Set takes Theme, Issue, got Priority: — change any other with `Update <id>`'], 'done': []}
    E       assert 1 == 0
    1 failed in 0.31s

### Call 56

Command:
    uv run --group dev pytest -q tests/test_next_up.py::test_status_counts_the_themeless_under_themes tests/test_next_up.py::test_next_up_is_empty_without_registers 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'themeless' not in {'items': [{'rule': 'bug', 'label': 'bug high', 'title': 'Drafts lose their title', 'id': '2026-10-03-1', ...}, {'rule...rank': 4, ...}, {'theme': '(no theme)', 'counts': {'idea': 4, 'bug':
    E       AssertionError: assert {'items': [],...mes': [], ...} == {'items': [],...mes': [], ...}
    2 failed in 0.31s

### Call 57

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_idea_groom_asks_one_question 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: Record a groom of the register's issues that changes nothing? (yes / edit a row / no)
    E           assert "`Record a groom of the register's issues that changes nothing? (yes / edit a row / no)`" in "Ask literally, with the entry's id and what happens to it: > `Append this idea to .sdlc/work/inbox.md as <id> and com... entry
    1 failed in 0.25s

### Call 58

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "idea_grants_explore_alone or rule" 2>&1 | grep -E "^FAILED|^E  +(Assertion|assert)|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       assert ['AskUserQues...atus *)', ...] == ['AskUserQues...ries *)', ...]
    E       AssertionError: sdlc:idea: rules for nothing it runs: ['Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status *)']
    E       assert not ['Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status *)']
    FAILED tests/test_skills.py::test_idea_grants_explore_alone - assert ['AskUse...
    FAILED tests/test_skills.py::test_every_rule_is_for_a_command_the_skill_runs[sdlc:idea]
    2 failed, 54 passed, 625 deselected in 0.20s

### Call 59

Command:
    uv run --quiet --script scripts/sdlc.py accept 626 2>&1 | grep -E '"name"|"passed"' 
Exit: 0
Stages: 1 0
Output:
          "name": "The groom proposes themes",
          "passed": true,
          "name": "The groom never proposes a priority",
          "passed": true,
          "name": "The themes pass is gone",
          "passed": false,
          "name": "The docs name the groom for themes",
          "passed": true,
      "passed": false,

### Call 60

Command:
    uv run --quiet --script scripts/sdlc.py accept 626 2>&1 | grep -E '"name"|"passed"'
Exit: 0
Stages: 1 0
Output:
          "name": "The groom proposes themes",
          "passed": true,
          "name": "The groom never proposes a priority",
          "passed": false,
          "name": "The themes pass is gone",
          "passed": true,
          "name": "The docs name the groom for themes",
          "passed": true,
      "passed": false,

### Call 61

Command:
    git diff --stat && uv run --group dev ruff format scripts/sdlc.py tests/test_groom.py tests/test_next_up.py tests/test_skills.py && uv run --group dev ruff check scripts/sdlc.py tests/test_groom.py tests/test_next_up.py tests/test_skills.py
Exit: 1
Output:
     skills/idea/SKILL.md   |  85 +++++++++++------------------
     skills/idea/groom.md   |  44 +++++++++++----
     skills/status/SKILL.md |   5 +-
     tests/test_groom.py    | 142 +++++++++++++++++++++++++++++++++++++++++++++++--
     tests/test_next_up.py  |  27 ++++------
     tests/test_skills.py   |  33 ++++--------
     12 files changed, 291 insertions(+), 143 deletions(-)
    4 files left unchanged
    E501 Line too long (119 > 100)
         --> scripts/sdlc.py:12984:101
          |
    12982 | ) -> tuple[list[dict], list[dict]]:
    12983 |     """Every theme the open ideas and bugs (ready or waiting) and the open nits (of any cost)
    12984 |     carry, each with its entries counted by kind, its oldest's age and its best-ranked line in `items`, ordered by that
          |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    12985 |     rank (a theme with no line, after those with one, oldest first), and NO_THEME last. And beside
    12986 |     it, for `status --all`, each theme's entries in rank order: its ranked seeds, then its nits,
          |

    Found 1 error.

### Call 62

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_groom.py tests/test_next_up.py tests/test_skills.py && uv run --group dev ruff format --check scripts/sdlc.py tests/
Exit: 1
Output:
    E501 Line too long (123 > 100)
         --> scripts/sdlc.py:12985:101
          |
    12983 |     """Every theme the open ideas and bugs (ready or waiting) and the open nits (of any cost)
    12984 |     carry, each with its entries counted by kind, its oldest's age and its best-ranked line in
    12985 |     `items`, ordered by that rank (a theme with no line, after those with one, oldest first), and NO_THEME last. And beside
          |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^
    12986 |     it, for `status --all`, each theme's entries in rank order: its ranked seeds, then its nits,
    12987 |     with the command that takes the theme as one change, `command`'s for its ranked ideas and bugs
          |

    Found 1 error.

### Call 63

Command:
    sed -n 12983,12994p scripts/sdlc.py
Exit: 0
Output:
        """Every theme the open ideas and bugs (ready or waiting) and the open nits (of any cost)
        carry, each with its entries counted by kind, its oldest's age and its best-ranked line in
        `items`, ordered by that rank (a theme with no line, after those with one, oldest first), and NO_THEME last. And beside
        it, for `status --all`, each theme's entries in rank order: its ranked seeds, then its nits,
        with the command that takes the theme as one change, `command`'s for its ranked ideas and bugs
        then its nits, less the `taken` ids (a draft's, or a nit an open change takes in), offered
        while two or more are left, one an idea or a bug to lead it (284, 306), and its `waiting`
        seeds, in register order, with no command: none can start yet (287)."""
        rank = {i["id"]: n for n, i in enumerate(items) if i["id"]}
        rank_of_nits = {i["theme"]: n for n, i in enumerate(items) if i["rule"] == "nits"}
        by: dict[str, dict] = {}

### Call 64

Command:
    uv run --group dev ruff check scripts/ tests/ && uv run --group dev ruff format --check scripts/ tests/
Exit: 0
Output:
    All checks passed!
    230 files already formatted

### Call 65

Command:
    before=$(git -C <path-to-clone> status --porcelain | md5) && uv run --quiet --script scripts/sdlc.py groom > /tmp/626-groom.json && python3 -c "
    import json; r=json.load(open('/tmp/626-groom.json')); print(sorted(r)); print('themeless', len(r['themeless']), 'unranked', len(r['unranked']), 'themes', list(r['themes'])[:5], 'milestones', r['open_milestones'][:2])" && after=$(git -C <path-to-clone> status --porcelain | md5) && test "$before" = "$after" && echo unchanged
Exit: 0
Output:
    ['due', 'factory', 'last_groom', 'open_milestones', 'seeds', 'shared', 'themeless', 'themes', 'unranked']
    themeless 1 unranked 2 themes ['register', 'retro'] milestones [{'id': 'M36', 'name': "The factory's first prescriptions are removed"}, {'id': 'M34', 'name': 'Escapes fall back under 0.05 per change'}]
    unchanged

### Call 66

Command:
    uv run --quiet --script scripts/sdlc.py status > /tmp/626-status.txt; grep -n -e "Themes:" -e "(no theme)" -e "--themes" -e "have no theme" /tmp/626-status.txt
Exit: 0
Output:
    120:    Themes:
    122:      (no theme)  1 (1 idea), oldest 0d

### Call 67

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_groom.py tests/test_next_up.py tests/test_skills.py tests/test_feature_map.py tests/test_output_checks.py tests/test_status.py tests/test_board.py tests/test_register_github.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 99%]
    ....                                                                     [100%]
    1573 passed, 87 skipped in 260.65s (0:04:20)

### Call 68

Command:
    git grep -n -e "entries, status, next-entry" -e "shared\`: each path two or more" -e "idea --themes" -e "themes pass" -- docs README.md AGENTS.md skills plugins scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 69

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 626 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/626-groom-takes-themes-and-ranking/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    626-groom-takes-themes-and-ranking: the remote gate warns: the gate mirror's Actions budget runs out in about 0.4 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

### Call 70

Command:
    ls .sdlc/work/626-groom-takes-themes-and-ranking/build/ 2>/dev/null; git status --short
Exit: 0
Output:
     M README.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/sdlc.py
     M skills/bug/SKILL.md
     M skills/idea/SKILL.md
     M skills/idea/groom.md
     M skills/status/SKILL.md
     M tests/test_groom.py
     M tests/test_next_up.py
     M tests/test_skills.py
    ?? .sdlc/work/626-groom-takes-themes-and-ranking/

## Run 2

Session: d5ae6019-7d9a-49b2-a906-d3231ace23c9
Task: mend
Replaced: 6f896acea399c15b

### Call 1

Command:
    uv run --quiet --script scripts/sdlc.py accept 626
Exit: 0
Output:
        },
        {
          "name": "The docs name the groom for themes",
          "command": "for f in docs/REFERENCE.md skills/status/SKILL.md skills/bug/SKILL.md README.md docs/PROCESS.md; do\n  tr -s '[:space:]' ' ' < \"$f\" | grep -qF 'a theme for every idea and bug with none' || { echo \"$f\"; exit 1; }\ndone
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
      "base": "bbe95352c7d891248c01e1fb6ea5ace9e223e563",
      "problems": [],
      "warnings": []
    }

### Call 2

Command:
    uv run --quiet --script scripts/sdlc.py status
Exit: 0
Output:
          idea  [retro] The factory's tune and the retrospective point to each other's tune  (0d)  → /sdlc-factory:build 2026-12-27-17
          idea  train put-back refuses naming the round's code edits, or carries them  (0d)  → /sdlc-factory:build 2026-12-27-18
        Themes:
          retro  1 (1 idea), oldest 0d
          (no theme)  1 (1 idea), oldest 0d
        5 being built
        M36 has nothing left in its groups: /sdlc:retro decides whether it's done
        M34 has nothing left in its groups: /sdlc:retro decides whether it's done

    ■ Skill evals: the skills' cases last ran in full on Claude Code 2.1.332; now 2.1.352: sdlc.py run-cases --full

    ■ Release due: breaking change 546; 33 changes of minor impact or higher  /sdlc:release

    ■ Groom due: 15 changes landed since the last groom, and 1 open seed cites code that moved  /sdlc:idea --groom

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py groom
Exit: 0
Output:
        },
        {
          "id": "2026-12-27-18",
          "title": "train put-back refuses naming the round's code edits, or carries them",
          "kind": "idea",
          "age_days": 0,
          "milestones": []
        }
      ],
      "open_milestones": [
        {
          "id": "M36",
          "name": "The factory's first prescriptions are removed"
        },
        {
          "id": "M34",
          "name": "Escapes fall back under 0.05 per change"
        }
      ]
    }

