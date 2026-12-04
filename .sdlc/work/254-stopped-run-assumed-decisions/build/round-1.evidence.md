# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2cbc29ab-45ba-4c2e-9e8d-deae926f00a4
Task: build

### Call 1

Command:
    ls .sdlc/work/254-stopped-run-assumed-decisions && cat .sdlc/work/254-stopped-run-assumed-decisions/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Healthy output:
    - The named tests pass, each R's test included.
    - `./check.sh` is green: ruff, the format check, the full suite and `claude plugin validate --strict`.
    - `drift` reports nothing, since `defaults/` and `guide/` are untouched.

    Checks only a person runs:
    - **Ship's skill cases.** The diff touches `skills/ship/`, which has cases, so `sdlc.py run-cases` for `ship` is your run, at your prompt, a paid call. A failed case is shown at ship's WAIT.
    - **The behaviour check, end to end.** In a scratch host, take a factory change whose builder raised two `default` decisions and whose run stopped before `approve` (no `decision.md`). Run `/sdlc:ship`. Healthy:
      - `preflight`'s `branches` names `assumed.md`;
      - the question carries `with assumed decisions D1 and D2 confirmed as shown`;
      - the preview lists both with their assumed options;
      - after `yes`, the commit's `decisions.md` holds both lines as `- [x] … → decided: the assumed default, confirmed when landing`.

      Answering "edit the message" to change D2 asks again with `D2 changed as shown`, and the commit carries D2 with your words.

    ?? .sdlc/work/254-stopped-run-assumed-decisions/
    ada30d5 File 2026-12-04-31
    5b06617 File 2026-12-04-29, 2026-12-04-30
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17

### Call 2

Command:
    ls .sdlc/work/254-stopped-run-assumed-decisions/runs; cat .sdlc/work/254-stopped-run-assumed-decisions/decisions.md 2>/dev/null; wc -l scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_preflight.py tests/test_modules.py skills/ship/*.md; grep -n "SHIP_BRANCHES\|def ship_question\|def cmd_ship_question\|def ship_preview\|def cmd_ship_preview\|def cli_preflight\|def cmd_preflight\|def cmd_ship\b\|def cmd_ship(\|def cli_ship\|def _passes_report\|factory_records\." scripts/sdlc.py | head -80
Exit: 0
Output:
    7160:        "sdlc_factory_records", PLUGIN_DIR / "scripts" / "factory_records.py"
    8497:def _passes_report(root: Path, path: Path, risk: dict | None) -> dict:
    8510:    if (path / factory_records.DECISION_FILE).exists():
    8591:SHIP_BRANCHES = {
    8592:    "factory.md": lambda parts, path: (path / factory_records.DECISION_FILE).exists(),
    8610:    """The files of `SHIP_BRANCHES` that apply to change `path`, given `preflight`'s parts."""
    8611:    return [name for name, applies in SHIP_BRANCHES.items() if applies(parts, path)]
    8614:def cmd_preflight(root: Path, ident: str) -> int:
    8717:def ship_question(
    8803:def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
    8847:def ship_preview(folder: str, findings: list[dict], rows: list[tuple[str, str, str | None]]) -> str:
    8860:def cmd_ship_preview(root: Path, ident: str) -> int:
    8897:def cli_preflight(root: Path, home: Path, args) -> int:
    11575:            factory_records.read_stop(Path(root, rec["dir"])) if rec["stage"] == "build" else None
    11578:        rec["mending"] = factory_records.mending(Path(root, rec["dir"])) if rec["stopped"] else None
    11582:            factory_records.park(Path(root, rec["dir"]), _park_deadline_at(home, a["trunk"]))
    11593:        seen = factory_records.reading(folder) if (folder / "runs").is_dir() else {"problems": []}
    11598:            "land_stop": factory_records.read_land_stop(folder) if rec["stage"] == "test" else None,
    11604:        reading["in_flight"], problem = factory_records.landing(folder, rec["stage"])
    11624:            "land_stop": factory_records.read_land_stop(folder),

### Call 3

Command:
    sed -n 8490,8960p scripts/sdlc.py
Exit: 0
Output:
        return 0


    @command(
        "closes",
        "the issues a change's closes: line names, with titles; writes nothing",
        arg("id"),
    )
    def cli_closes(root: Path, home: Path, args) -> int:
        return cmd_closes(root, args.id)


    def _closes_report(root: Path, path: Path) -> dict:
        """The issues change `path`'s `closes:` line names, with titles where the tracker answers,
        for `closes` and `preflight`."""
        home = main_root(root)
        cfg = load_config(home)[0]
        numbers = load_change(path, home).get("closes") or []
        out: dict = {"change": path.name, "closes": [{"number": n} for n in numbers]}
        found, why = _intake_tracker(home, cfg)

### Call 4

Command:
    sed -n 4294,4600p scripts/sdlc.py
Exit: 0
Output:
        return [
            n
            for n, line in enumerate(lines)
            if (heading := _heading_entry(line)) and ref_matches(idea, heading)
        ]


    def _entry_spans(lines: list[str]) -> dict[str, tuple[int, int]]:
        """Each entry's lines in a register, by id: from its heading through the line before the next
        `## ` outside a fence, or the end."""
        spans: dict[str, tuple[int, int]] = {}
        current: tuple[str, int] | None = None
        fenced = False
        for n, line in enumerate(lines):
            if FENCE_RE.match(line):
                fenced = not fenced
            if fenced or not line.startswith("## "):
                continue
            if current:
                spans[current[0]] = (current[1], n)

### Call 5

Command:
    grep -n "LEDGER_RE\|OPEN_BOX\|GARBLED_LEDGER\|^DECIDED\|^CONFIRMED\|OPTION_RE\|WHY_RE\|def sub_lines\|SUPERSEDED\|SETTLED\|DECIDED_AUTOPILOT\|def reading\|def card_reading\|def autonomy_counts\|DECISIONS_FILE\|\"decisions.md\"" scripts/factory_records.py | head -50; echo ---; grep -n "^LEDGER_RE\|^OPEN_BOX\|^GARBLED_LEDGER\|^OPTION_RE\|^WHY_RE\|^def sub_lines\|^DECIDED\|^CONFIRMED\|^SUPERSEDED\|^SETTLED\|^LEDGER\b\|^def read_ledger" plugins/factory/scripts/factory.py
Exit: 0
Output:
    760:    entries = [e for e in map(LEDGER_RE.match, ledger.splitlines()) if e]
    769:        "defaults_settled": sum(1 for e in defaults if SETTLED in e.group(5)),
    782:def autonomy_counts(show, listing) -> dict | None:
    808:    for e in filter(None, map(LEDGER_RE.match, (show(LEDGER_FILE) or "").splitlines())):
    811:        if DECIDED_AUTOPILOT in text and e.group(1) == "x":
    816:            # Only a default carries `SUPERSEDED` or `SETTLED`: `factory.py decisions` writes those
    819:                "superseded" if SUPERSEDED in text
    820:                else "settled" if SETTLED in text
    ---
    409:LEDGER_RE = re.compile(r"^- \[( |x)\] (D\d+) \(([^,)]+), (blocking|default|look)\): (.+?)\s*$")
    410:DECIDED = " → decided: "
    413:DECIDED_AUTOPILOT = " → decided by autopilot: "
    419:SUPERSEDED = " → superseded by "
    423:OPTION_RE = re.compile(r"^\s+- OPTION:\s*(.+?)\s+—\s+(.+?)\s*$")
    424:WHY_RE = re.compile(r"^\s+- WHY:\s*(.+?)\s*$")
    429:SETTLED_RE = re.compile(r"^\s*- SETTLED:\s*(D\d+):\s*(.+?)\s*$")
    443:SETTLED = " → settled by the approver: "
    2517:def read_ledger(folder: Path) -> list[dict]:
    2562:def sub_lines(lines: list[str]) -> tuple[list[dict], str | None]:
    6803:CONFIRMED = "the assumed default, confirmed when landing"

### Call 6

Command:
    sed -n 400,445p plugins/factory/scripts/factory.py; sed -n 2510,2600p plugins/factory/scripts/factory.py; sed -n 40,100p scripts/factory_records.py; sed -n 455,580p scripts/factory_records.py; sed -n 780,830p scripts/factory_records.py
Exit: 0
Output:
            if DECIDED_AUTOPILOT in text and e.group(1) == "x":
                # Autopilot's call, never the person's answer nor an override (216 R23).
                {"default": defaults, "blocking": blocking}.get(kind, looks)["autopilot"] += 1
                continue
            if kind == "default":
                # Only a default carries `SUPERSEDED` or `SETTLED`: `factory.py decisions` writes those
                # marks on defaults alone, so a blocking or look line never needs the check.
                mark = (
                    "superseded" if SUPERSEDED in text
                    else "settled" if SETTLED in text
                    else "open" if e.group(1) == " "
                    else "confirmed" if answer == CONFIRMED
                    else "kept" if answer == KEPT_ANSWER
                    else "changed"
                )  # fmt: skip
                defaults[mark] += 1
            elif kind == "blocking":
                blocking["open" if e.group(1) == " " else "answered"] += 1
            else:
                mark = "open" if e.group(1) == " " else "seen" if answer == LOOK_SEEN else "checked"

### Call 7

Command:
    grep -n "CONFIRMED" plugins/factory/scripts/landing.py | head; grep -n "RECORD_NAMES" -A40 tests/test_modules.py | head -80
Exit: 0
Output:
    697-    scripts = [*(ROOT / "scripts").glob("*.py"), *(ROOT / "scripts" / "trackers").glob("*.py")]
    698-    found = {
    699-        p.name: hits
    700-        for p in sorted(scripts)
    701-        if p != RECORDS_PY and (hits := _names_a_record(p.read_text(encoding="utf-8")))
    702-    }
    703-    assert not found, f"a factory record named outside factory_records.py: {found}"
    704-
    705-
    706-def _comparable(value) -> bool:
    707-    """Whether `value` is plain data, so two copies of it compare by value: no function, no
    708-    object."""
    709-    if isinstance(value, tuple):
    710-        return all(_comparable(v) for v in value)
    711-    if isinstance(value, dict):
    712-        return all(_comparable(k) and _comparable(v) for k, v in value.items())
    713-    return isinstance(value, str | int | float | Path | re.Pattern)
    714-
    715-
    716-def _shape(value):

### Call 8

Command:
    sed -n 528,680p tests/test_modules.py; sed -n 716,800p tests/test_modules.py; sed -n 1360,1385p plugins/factory/scripts/landing.py
Exit: 0
Output:
                else:
                    said = f"{'bug' if 'bug' in item else 'seed'}: {next(given)}"
                at = item["line"] - 1
                lines[at] = lines[at].replace("[ ]", "[x]", 1).rstrip() + f" → {said}"
            notes.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        if parts["assumed"]:
            ledger = folder / "decisions.md"
            lines = ledger.read_text(encoding="utf-8").splitlines()
            for i, line in enumerate(lines):
                m = factory.LEDGER_RE.match(line)
                if m and m.group(1) == " " and m.group(4) == "default":
                    lines[i] = "- [x]" + line.rstrip()[5:] + factory.DECIDED + factory.CONFIRMED
            ledger.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        return filed, None


    def _land_readiness(root: Path, folder: Path, by: str) -> dict:
        """Whether `land --by` can take change `folder`, read before anything is written: `refusal`,
        why it can't at all (not ready, `ship it by hand`, or `the gate is the person's` for `auto`
        with a signal standing), else None; `before`, what the skill runs first at `stage: test`

### Call 9

Command:
    grep -n "^def \|^PLAIN\|^@pytest\|^[A-Z_]* = " tests/test_preflight.py; grep -rn "def test_question_with_every_clause_matches_ship_s_example\|def test_ship_branches_are_the_files_beside_ship\|preview.*--nits\|def test_.*preview" tests/*.py | head -20
Exit: 0
Output:
    tests/test_autopilot.py:416:def test_autopilot_preview_writes_nothing(tmp_path, capsys, fake_sdlc, no_env) -> None:
    tests/test_autopilot.py:1877:def test_the_preview_proposes_a_goal_when_none_is_stated() -> None:
    tests/test_autopilot.py:1910:def test_the_preview_names_a_goal_from_the_direction_doc(
    tests/test_autopilot.py:2182:def test_the_skill_quotes_the_preview_question() -> None:
    tests/test_autopilot.py:2352:def test_preview_names_the_code_the_run_never_lands(
    tests/test_factory_agent.py:838:def test_spec_agent_reply_previews_requirements(tmp_path, capsys, claude, monkeypatch) -> None:
    tests/test_factory_agent.py:859:def test_a_long_spec_preview_is_cut(tmp_path, capsys, claude, monkeypatch) -> None:
    tests/test_factory_depth.py:692:def test_start_build_previews_the_run(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:710:def test_start_previews_no_gate(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:715:def test_start_previews_a_restart(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:724:def test_start_previews_an_upgraded_run(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:743:def test_no_preview_for_spec_or_a_refusal(tmp_path, capsys) -> None:
    tests/test_modules.py:882:def test_preview_cut_is_a_pinned_copy() -> None:
    tests/test_modules.py:890:def test_preview_cut_keeps_forty_lines(script: Path) -> None:
    tests/test_preflight.py:265:def test_question_with_every_clause_matches_ship_s_example() -> None:
    tests/test_preflight.py:706:def test_preflight_preview_lists_findings_paths_and_stamp(change, capsys) -> None:
    tests/test_preflight.py:730:def test_preflight_preview_without_findings_says_none(change, capsys) -> None:
    tests/test_preflight.py:736:def test_preflight_preview_is_cut_past_forty_lines(change, capsys) -> None:
    tests/test_preflight.py:747:def test_preflight_preview_writes_nothing(change, capsys) -> None:
    tests/test_preflight.py:756:def test_preflight_preview_refuses_a_bad_findings_md_as_the_question_does(change, capsys) -> None:

### Call 10

Command:
    sed -n 1,280p tests/test_preflight.py
Exit: 0
Output:
        args = {"folder": ".sdlc/work/001-reopen-drafts", "closes": [], "target": "github",
                "context": False, "nits": False, "closing": [], "split": [],
                "register": ".sdlc/work/inbox.md"}  # fmt: skip
        return sdlc.ship_question(**(args | kw))


    def test_question_with_every_clause_matches_ship_s_example() -> None:
        """The skill's example sentence, every clause in, is what the script renders: N, M and K
        stand in for the numbers, and the folder for the change's."""
        question, why = _ask(folder=".sdlc/work/NNN-<slug>", closes=[1, 2, 3], context=True,
                             nits=True, bugs=True, closing=[1, 2], split=[3],
                             sensitive=["<a>", "<b>"], irreversible=True,
                             fresh={"ran": False, "why": "<why>"}, findings=FIVE)  # fmt: skip
        assert why is None
        assert question == FULL.replace("#N", "#1").replace("#M", "#2").replace("#K", "#3")
        skill = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
        assert FULL in " ".join(skill.split()), "the skill shows the same sentence"


    SHIPPED = ".sdlc/work/001-reopen-drafts/ stamped shipped"

### Call 11

Command:
    sed -n 680,770p tests/test_preflight.py; sed -n 855,867p tests/test_preflight.py; cat skills/ship/factory.md
Exit: 0
Output:
    and `- WHY:` lines as the ledger holds them, the default first. A default the approver carried to
    the landing (`- CONFIRM: D<n>: <reason>` in `decision.md`, on a READY) is still an open item: show
    its reason beside it, and say the approval below confirms it, as the landing's yes would. Then, as a list of its own, each
    line marked `→ settled by the approver:` with its reason (`Settled by the approver: D3: … (spec R4
    forbids it)`): neither decided nor assumed, never an open item and never the person's word. Then
    each reviewer's verdict from the highest
    round. A `CHANGES` your own passes confirm is a finding like any other; one they don't is said so,
    with why. Then the agents' findings in `findings.md` (each section whose `By:` names a factory
    role), under the verdicts and counted apart from ship's own: `findings`' `agents` count, never in
    its `counts` or the trailer's keys. The decision informs the person's approval and never stands in
    for it.

    **The agents' nits.** An agent's section that is `recorded` and holds `Theme:`, `Cost:` and
    `Value:` lines is a nit its reviewer weighed, which a factory landing would file. Propose each as
    the `[nit]` entry they give, shown as **Nits** shows one: the section's title, its line, `Theme:`,
    `Cost:` and `Value:` as written, `Paths:` the path its `Evidence:` names (without the line), and
    `Raised by: <NNN-slug> (<pass>)` with its heading's pass. Its id comes in the same `next-entry`
    call as every other entry, it is held in the change's `entries.md` with the others, and the
    question is asked with `--nits`. The section itself stays as written: filing it re-dispositions
    nothing.

### Call 12

Command:
    cat skills/ship/undone.md; grep -n "^## \|branches\|edit the message\|undone\|sdlc.py ship\|preflight --question\|preflight --preview\|approval covers\|The approval\|confirms" skills/ship/SKILL.md | head -80
Exit: 0
Output:
    295:offered: Step 5's question asks to fix it and review again, and `sdlc.py ship` refuses while one is
    306:**How to recover** (`recover.md`), **agent verdicts** (`factory.md`), **undone items**
    307:(`undone.md`) and **issues it closes** (`closes.md`): each when `branches` names its file.
    310:pre-existing bugs, the seeds undone items are carried to and the seeds issues are split off as,
    339:## Step 5 — WAIT for explicit approval
    356:> `Fix F2 and F4, then commit this, touching sensitive paths <a> and <b>, without the fresh review (<why>), with how to recover it shown, with the context update shown, the nits shown recorded in .sdlc/work/inbox.md, the bugs shown file
    375:- **`edit the message`** or **`edit the findings`:** a different set to fix, a disposition changed,
    388:`git push`, under any circumstances. The approval covers the undone items' dispositions, every
    390:recover:` and the release impact too: changing one is an "edit the message" answer, asked again.
    392:## Step 6 — Land it
    405:`.sdlc/work/inbox.md`), and `sdlc.py ship` refuses an uncommitted edit to it. Every entry this ship
    411:First the undone items (`undone.md`), then the issues it closes (`closes.md`), each exactly as
    412:approved, when `branches` names its file.
    420:Then set the approved impact on the `impact:` line of `intent.md`'s frontmatter. `sdlc.py ship` refuses without one.
    436:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py ship <NNN>   # stamps and stages
    452:If `ship` refuses over an undone item, one was missed: give it the disposition the human approved.
    462:## Step 7 — Report and stop
    465:name and its result (or that the change has none), whether the slow gate ran and what it said, how many findings there were by rank and pass and what became of each, the fixes made inside the yes and what the rerun said of them, whether
    466:that none needed it), the release impact recorded, each undone item and where it went (the seed's
    479:## Out of scope

### Call 13

Command:
    sed -n 44,128p skills/ship/SKILL.md; sed -n 300,462p skills/ship/SKILL.md
Exit: 0
Output:
    commit. "Nothing to sync" is fine. A failure never undoes the commit: report what it printed, and
    that `sdlc.py sync <NNN>` can be rerun; `/sdlc:close` renders the issue a last time anyway.

    `ship` stamps the folder shipped, says what close will retire (the seed `idea:` names, each bug
    `fixes:` names) and file from `entries.md`, and stages what the change owns but the paths left
    out: its tracked edits, the untracked files `--add` names, its folder (`entries.md` with it), the
    context docs it edited, and any `.sdlc/last-id` its `new` wrote (the counter, which reaches `main` this way). It prints each path it staged, and never commits. The
    commit message names `NNN-slug`, which is how the commit and its folder find each other.

    If `ship` refuses over an undone item, one was missed: give it the disposition the human approved.
    If there isn't one, stop and ask; never tick it to get past the refusal. The same goes for the
    impact: set the one approved, never one picked to get past it. Two seeds sharing the `idea:`'s
    title, a left-out path already staged, or an untracked file neither flag names, is a refusal
    before anything is written: say which and stop, and ask about an untracked file as Step 0 does.

    **Read what was staged before committing.** Confirm everything Step 0 flagged as unrelated is still
    unstaged. A generated or ignored file in the staged list means the ignore file lost a rule: say
    so rather than commit it.

    ## Step 7 — Report and stop

### Call 14

Command:
    grep -rn "\-\-fixed\|\-\-closing" docs/ README.md AGENTS.md tests/test_feature_map.py | head; grep -n "ship_branches\|beside_ship\|side file\|def test_.*ship" tests/test_skills.py | head -30
Exit: 0
Output:
    1324:def test_ship_branches_are_the_files_beside_ship() -> None:
    1336:def test_ship_s_skill_stays_under_its_budget() -> None:
    1344:def test_ship_skill_names_untracked_and_add() -> None:
    1532:def test_ship_s_agents_read_and_nothing_more(name: str, by: str) -> None:
    1546:def test_ship_s_pass_files_spawn_their_agents(file: str, agents: list[str]) -> None:
    1784:def test_ship_reads_the_agents_verdicts() -> None:
    1797:def test_ship_lists_then_runs_the_changes_checks_under_a_prompt() -> None:
    1840:def test_ship_cases_names_the_note_environment_and_rerun() -> None:
    2060:def test_ship_shows_settled_defaults_apart() -> None:
    2069:def test_ship_shows_carried_defaults() -> None:
    2098:def test_a_reviewer_s_default_is_built_before_it_ships() -> None:
    2229:def test_ship_asks_about_each_issue_it_would_close_and_splits_off_the_rest() -> None:
    2242:def test_ship_asks_the_question_the_script_words() -> None:
    2258:def test_no_shipped_text_names_migrate_inbox() -> None:
    2377:    """189 R9: the side file cuts the figures with `retro --insights`, spawns `sdlc:insight` once
    2468:    """216 R6: no skill but autopilot's, side files included, holds `by autopilot`, `--by
    2510:def test_ship_s_context_pass_leaves_false_docs_to_the_docs_review() -> None:
    2512:    the side file is named."""
    2531:def test_ship_conflict_says_edits_outside_the_list_are_named() -> None:
    2542:# A call to one of ship's script steps in its skill or a side file: the command and its change.

### Call 15

Command:
    sed -n 1324,1345p tests/test_skills.py; sed -n 1784,1797p tests/test_skills.py; sed -n 2060,2130p tests/test_skills.py; sed -n 2542,2600p tests/test_skills.py
Exit: 0
Output:
    # A call to one of ship's script steps in its skill or a side file: the command and its change.
    SHIP_STEP_RE = re.compile(r"sdlc\.py\s+(base|resolve|preflight|accept|findings)\s+<NNN>[^`\n]*")


    def test_ship_marks_every_step() -> None:
        """245 R10: every call ship makes to `base`, `resolve`, `preflight`, `accept` and `findings`
        passes `--shipping`, so the board sees each step; a fix answer marks the gate again before
        anything is edited."""
        found = []
        for path in sorted((ROOT / "skills" / "ship").glob("*.md")):
            text = path.read_text(encoding="utf-8")
            for m in SHIP_STEP_RE.finditer(text):
                found.append((path.name, m.group(1)))
                assert "--shipping" in m.group(0), f"{path.name}: {m.group(0)}"
        named = {cmd for _, cmd in found}
        assert named == {"base", "resolve", "preflight", "accept", "findings"}, named
        assert ("conflict.md", "resolve") in found
        skill = (ROOT / "skills" / "ship" / "SKILL.md").read_text(encoding="utf-8")
        plain = [m.group(0) for m in SHIP_STEP_RE.finditer(skill) if m.group(1) == "preflight"]
        assert sum(c.split("--shipping")[0].strip().endswith("<NNN>") for c in plain) >= 2, plain

### Call 16

Command:
    grep -rln "decisions.md" evals/ | head; grep -rn "assumed" docs/REFERENCE.md | head; sed -n 925,960p docs/REFERENCE.md; grep -n "only reads the files a run leaves" AGENTS.md
Exit: 0
Output:
    asked as text.

    `/sdlc:ship` reads all of this in one call, `sdlc.py preflight NNN`: the change's undone notes,
    the nits its diff touches, the issues on its `closes:` line, its acceptance checks, its earlier
    findings and the context docs its diff could have made wrong, each part as `undone`,
    `nits --change`, `closes`, `checks`, `findings` and `context` give it, then `branches`, the files
    beside ship's skill those parts call for, which ship reads and no others, and `untracked`, each
    untracked file outside the change's folder and `.sdlc/last-id`. `sdlc.py ship` stages the change's
    tracked edits and its own folder, but refuses while an untracked file outside them is named by
    neither `--add PATH` (commit it with the change) nor `--leave PATH` (keep it out), so a file a tool
    left behind never rides along unseen. `preflight` writes nothing, and setup's read-only rules
    allow it, `nits` and `findings` too.
    `preflight NNN --question` words ship's approval question from what its review decided
    (`--context`, `--nits`, and each issue on `closes:` once as `--closing N` or `--split N`), and
    refuses an issue left out. `preflight NNN --preview` prints what goes under the commit message in
    the question's dialog preview: each finding's id, rank and disposition, every path the diff touches,
    and the stamp line, cut past 40 lines. It writes nothing, and refuses a `findings.md` that won't
    read as `--question` does.

    `.claude/worktrees/` belongs in `.gitignore`, and `.sdlc/work/` must not be in it: `sdlc.py new` refuses

### Call 17

Command:
    grep -n "only$\|only reads the files\|reads the files a run leaves" AGENTS.md; grep -n "factory_records\b" scripts/sdlc.py | sed -n 1,3p; grep -n "^def _undone_report\|^def open_items" scripts/sdlc.py
Exit: 0
Output:
    275:**The skills' cases: `evals/`.** A `claude plugin eval` suite, in this plugin's repo only
    286:`yes, for the factory` and the hand gate. `factory.py` never imports `sdlc.py`, and `sdlc` only
    287:reads the files a run leaves in a change's folder, the base branch's `gate_jobs` and the gate slots'
    372:rounds from the round its `build/round-<R>.restart.md` names. The eval and the review write only
    1427:    return factory_records.resolved_files(
    1972:                and (factory_records.first_build(folder) or factory_records.upgraded_build(folder))
    3088:# own copies (its path, regexes, reader and placeholders) are `factory_records`'.
    1212:def open_items(folder: Path) -> list[dict]:
    2658:def _undone_report(root: Path, path: Path) -> dict:

### Call 18

Command:
    sed -n 1,40p scripts/factory_records.py; grep -n "^def \|^# ---" scripts/factory_records.py | sed -n 1,200p | awk -F: '$1>400 && $1<760'
Exit: 0
Output:
    import json
    import re
    import tempfile
    import time
    from datetime import UTC, datetime, timedelta
    from pathlib import Path

    421:def newest_round(folder: Path) -> int:
    433:def unwrapped(line: str) -> str:
    442:def reasons(lines: list[str]) -> list[dict]:
    458:def reading(folder: Path) -> dict:
    519:def card_reading(folder: Path, problems: list[str]) -> dict:
    587:def accept_verdict(folder: Path) -> str | None:
    597:def reviewed(folder: Path, n: int) -> int:
    609:def read_step(text: str) -> dict | None:
    633:def read_land_step(text: str) -> dict | None:
    657:def read_land_times(text: str) -> list[dict]:
    678:def cost(folder: Path) -> dict | None:
    715:# ---------------------------------------------------------------- a run's files in history
    722:def run_counts(show, listing) -> dict | None:

### Call 19

Command:
    cat >> tests/test_preflight.py <<'EOF'


    # ---------------------------------------------------------------- a stopped run's ledger (254)

    # A ledger with one of each line ship must tell apart: an open default with its alternatives, a
    # superseded one, a settled one, an open look, a confirmed one, an open default with no options,
    # and one autopilot answered.
    LEDGER = (
        "# Decisions\n\n"
        "- [ ] D1 (builder, default): Page the list at 50?\n"
        "  - OPTION: 50 — one screen's worth\n"
        "  - OPTION: 100 — fewer pages\n"
        "  - WHY: the spec's list view shows 50\n"
        "- [x] D2 (builder, default): Keep the badge? → superseded by D6\n"
        "- [x] D3 (builder, default): Sort by date? → settled by the approver: spec R4\n"
        "- [ ] D4 (approver round 2, look): The drawer's spacing\n"
        "- [x] D5 (code, default): Name it drafts? → decided: the assumed default, confirmed when "
        "landing\n"
        "- [ ] D6 (code, default): Drop the badge on a shipped card?\n"
        "- [x] D7 (builder, blocking): Keep 30 days? → decided by autopilot: 30 days\n"
    )
    BLOCKING = "- [ ] D8 (builder, blocking): Keep drafts forever?\n"


    def test_preflight_reads_the_ledger_s_open_lines(change, capsys) -> None:
        """254 R1: `decisions` lists each open default with its options and why, and nothing that is
        a look, superseded, settled, decided or autopilot's."""
        root, folder = change
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
        part = out["decisions"]
        assert [(d["id"], d["by"], d["text"]) for d in part["assumed"]] == [
            ("D1", "builder", "Page the list at 50?"),
            ("D6", "code", "Drop the badge on a shipped card?"),
        ]
        assert part["assumed"][0]["options"] == [
            {"option": "50", "notes": "one screen's worth"},
            {"option": "100", "notes": "fewer pages"},
        ]
        assert part["assumed"][0]["why"] == "the spec's list view shows 50"
        assert part["assumed"][1]["options"] == [] and part["assumed"][1]["why"] is None
        assert part["blocking"] == [] and part["problems"] == []
        assert out["problems"] == []


    def test_preflight_s_decisions_part_is_empty_without_a_ledger(change, capsys) -> None:
        """254 R1: no `decisions.md`, nothing listed."""
        root, _ = change
        _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
        assert out["decisions"] == {"assumed": [], "blocking": [], "problems": []}


    def test_preflight_refuses_an_open_blocking_line(change, capsys) -> None:
        """254 R3: an open blocking line, or an open box that won't read, is a problem naming it."""
        root, folder = change
        (folder / "decisions.md").write_text(LEDGER + BLOCKING, encoding="utf-8")
        code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
        assert code == 1
        assert [d["id"] for d in out["decisions"]["blocking"]] == ["D8"]
        said = [p for p in out["problems"] if p.startswith("decisions: ")]
        assert len(said) == 1 and "D8" in said[0], out["problems"]
        (folder / "decisions.md").write_text(LEDGER + "- [ ] Keep drafts?\n", encoding="utf-8")
        code, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
        assert code == 1 and out["problems"] == [f"decisions: {sdlc.factory_records.GARBLED_LEDGER}"]


    def test_preflight_names_assumed_md_for_a_stopped_run(change, capsys) -> None:
        """254 R2: an open default with no `decision.md` names `assumed.md`; with one, both."""
        root, folder = change
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
        assert out["branches"][0] == "assumed.md"
        (folder / "decision.md").write_text("DECISION: READY\n", encoding="utf-8")
        _, out = _json(capsys, lambda: sdlc.cmd_preflight(root, "001"))
        assert out["branches"][:2] == ["factory.md", "assumed.md"]
    EOF
    python3 - <<'EOF'
    import re
    p='tests/test_preflight.py'
    s=open(p).read()
    s=s.replace('''    "cases": {"available": False},
        "passes": {name''','''    "cases": {"available": False},
        "decisions": {"assumed": [], "blocking": [], "problems": []},
        "passes": {name''',1)
    s=s.replace('''         ["security.md", "behaviour.md", "ui.md"]),
        ],
    )  # fmt: skip
    def test_ship_branches_condition''','''         ["security.md", "behaviour.md", "ui.md"]),
            # 254 R2: an open default or blocking line, with or without a decision.md.
            ("decisions", {"assumed": [{"id": "D2"}], "blocking": [], "problems": []},
             ["assumed.md"]),
            ("decisions", {"assumed": [], "blocking": [{"id": "D3"}], "problems": []},
             ["assumed.md"]),
            ("decisions", {"assumed": [], "blocking": [], "problems": []}, []),
        ],
    )  # fmt: skip
    def test_ship_branches_condition''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_preflight.py -k "ledger or blocking or assumed_md or branches_condition" 2>&1 | tail -15
Exit: 0
Output:
    >       assert out["branches"][0] == "assumed.md"
    E       AssertionError: assert 'undone.md' == 'assumed.md'
    E
    E         - assumed.md
    E         + undone.md

    tests/test_preflight.py:946: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_preflight.py::test_ship_branches_condition[decisions-value12-expected12]
    FAILED tests/test_preflight.py::test_ship_branches_condition[decisions-value13-expected13]
    FAILED tests/test_preflight.py::test_preflight_reads_the_ledger_s_open_lines
    FAILED tests/test_preflight.py::test_preflight_s_decisions_part_is_empty_without_a_ledger
    FAILED tests/test_preflight.py::test_preflight_refuses_an_open_blocking_line
    FAILED tests/test_preflight.py::test_preflight_names_assumed_md_for_a_stopped_run
    6 failed, 13 passed, 56 deselected in 3.33s

### Call 20

Command:
    python3 - <<'EOF'
    p='scripts/factory_records.py'
    s=open(p).read()
    s=s.replace('''Two readers of the ledger sit side by side, as they were before they moved: `reading()`, what
    `status` and `needs_of()` read, and `card_reading()`, a board card's. Merging them would change a
    card's fields; that is for a change that means to.
    ''','''Two readers of the ledger sit side by side, as they were before they moved: `reading()`, what
    `status` and `needs_of()` read, and `card_reading()`, a board card's. Merging them would change a
    card's fields; that is for a change that means to. A third, `open_ledger()`, is ship's: the same
    rule over open lines, with each default's alternatives and line number, which ship shows, asks
    about and ticks (254).
    ''',1)
    s=s.replace('''# An open box the ledger can't read: a problem, never an answered decision.
    OPEN_BOX = "- [ ]"''','''# A decision's alternatives, the default first, and why it was chosen: the indented lines under its
    # ledger line (`sub_lines()`). Copies of `factory.py`'s, pinned by a test.
    OPTION_RE = re.compile(r"^\\s+- OPTION:\\s*(.+?)\\s+—\\s+(.+?)\\s*$")
    WHY_RE = re.compile(r"^\\s+- WHY:\\s*(.+?)\\s*$")
    # An open box the ledger can't read: a problem, never an answered decision.
    OPEN_BOX = "- [ ]"''',1)
    s=s.replace('''def card_reading(folder: Path, problems: list[str]) -> dict:''','''def sub_lines(lines: list[str]) -> tuple[list[dict], str | None]:
        """The run of `OPTION_RE` and `WHY_RE` lines `lines` starts with, as options in their order
        and the first why; the first line that is neither ends it. A copy of `factory.py`'s."""
        options, why = [], None
        for line in lines:
            if m := OPTION_RE.match(line):
                options.append({"option": m.group(1), "notes": m.group(2)})
            elif m := WHY_RE.match(line):
                why = why or m.group(1)
            else:
                break
        return options, why


    def open_ledger(folder: Path) -> dict:
        """The ledger's lines still open, as ship reads them (254): `assumed`, each unticked default
        as `{"id", "by", "text", "options", "why", "line"}` (`sub_lines()`, `line` from 1), `blocking`,
        each unticked blocking line as `{"id", "by", "text", "line"}`, and `problems`: `GARBLED_LEDGER`
        for an open box that won't read, a line for each open blocking line (ship's yes can't answer
        one), or a file that won't read. A look line is never listed, open or not, nor is any ticked
        line: superseded, settled, decided or autopilot's. Empty with no ledger. Never raises."""
        found: dict = {"assumed": [], "blocking": [], "problems": []}
        path = folder / LEDGER_FILE
        try:
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        except (OSError, UnicodeDecodeError) as e:
            found["problems"].append(f"{LEDGER_FILE}: {e}")
            return found
        garbled = False
        for i, line in enumerate(lines):
            m = LEDGER_RE.match(line)
            garbled = garbled or not m and line.startswith(OPEN_BOX)
            if not m or m.group(1) != " " or m.group(4) == "look":
                continue
            item = {"id": m.group(2), "by": m.group(3), "text": m.group(5)}
            if m.group(4) == "default":
                options, why = sub_lines(lines[i + 1 :])
                found["assumed"].append(item | {"options": options, "why": why, "line": i + 1})
            else:
                found["blocking"].append(item | {"line": i + 1})
                found["problems"].append(
                    f"{m.group(2)} ({m.group(3)}, blocking) is still open at {LEDGER_FILE}:{i + 1}: "
                    "ship's yes can't answer it; it needs the person's answer first"
                )
        if garbled:
            found["problems"].append(GARBLED_LEDGER)
        return found


    def confirmed_defaults(folder: Path) -> set[str]:
        """The ids of the ledger's defaults ticked exactly as the landing ticks one, `DECIDED +
        CONFIRMED` (254 R8): what a rerun of ship's `--confirmed` may name again. Never raises."""
        path = folder / LEDGER_FILE
        try:
            text = path.read_text(encoding="utf-8") if path.is_file() else ""
        except (OSError, UnicodeDecodeError):
            return set()
        return {
            m.group(2)
            for m in map(LEDGER_RE.match, text.splitlines())
            if m and m.group(1) == "x" and m.group(4) == "default"
            and m.group(5).partition(DECIDED)[2] == CONFIRMED
        }  # fmt: skip


    def card_reading(folder: Path, problems: list[str]) -> dict:''',1)
    open(p,'w').write(s)
    EOF
    grep -n "^OPTION_RE\|^WHY_RE" scripts/factory_records.py
Exit: 0
Output:
    99:OPTION_RE = re.compile(r"^\s+- OPTION:\s*(.+?)\s+—\s+(.+?)\s*$")
    100:WHY_RE = re.compile(r"^\s+- WHY:\s*(.+?)\s*$")

### Call 21

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    s=s.replace('''    "factory.md": lambda parts, path: (path / factory_records.DECISION_FILE).exists(),
    ''','''    "factory.md": lambda parts, path: (path / factory_records.DECISION_FILE).exists(),
        # A run's open ledger lines, whether or not it reached its approver (254).
        "assumed.md": lambda parts, path: bool(
            parts["decisions"]["assumed"] or parts["decisions"]["blocking"]
        ),
    ''',1)
    s=s.replace('''        "cases": _cases_report(root, path),
        }
        parts["passes"] = _passes_report(root, path, parts["risk"])''','''        "cases": _cases_report(root, path),
            "decisions": factory_records.open_ledger(path),
        }
        parts["passes"] = _passes_report(root, path, parts["risk"])''',1)
    s=s.replace('''    for name in ("nits", "checks", "findings"):
            problems += [f"{name}: {p}" for p in (parts[name] or {}).get("problems") or []]
        out = {"change": path.name''','''    for name in ("nits", "checks", "findings", "decisions"):
            problems += [f"{name}: {p}" for p in (parts[name] or {}).get("problems") or []]
        out = {"change": path.name''',1)
    s=s.replace('''    findings an earlier run of its review left, the sensitive and irreversible paths it touches,
        and the context docs its diff could have made wrong, each part as its own command gives it,''','''    findings an earlier run of its review left, the sensitive and irreversible paths it touches,
        the context docs its diff could have made wrong, each part as its own command gives it, and
        `decisions`, a factory run's open ledger lines (`factory_records.open_ledger()`, 254),''',1)
    open(p,'w').write(s)
    EOF
    mkdir -p /tmp/x && cat > skills/ship/assumed.md <<'EOF'
    # Ship — assumed decisions

    `preflight`'s `branches` names this file when its `decisions` part lists an open line in the
    change's `decisions.md`: a call an agent of the optional `sdlc-factory` plugin raised that no one
    has answered, whether or not its run reached its approver.
    EOF
    uv run --group dev pytest -q tests/test_preflight.py -k "ledger or blocking or assumed_md or branches_condition" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...................                                                      [100%]
    19 passed, 56 deselected in 1.64s

### Call 22

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    s=s.replace('''    # 246: a reason line in backticks.
        "WRAPPED_RE", "unwrapped",
    }  # fmt: skip''','''    # 246: a reason line in backticks.
        "WRAPPED_RE", "unwrapped",
        # 254: ship's reader of a run's open ledger lines, with each default's alternatives.
        "OPTION_RE", "WHY_RE", "sub_lines", "open_ledger", "confirmed_defaults",
    }  # fmt: skip''',1)
    s=s.replace('''@pytest.mark.parametrize("text", DECISIONS)
    def test_reconsider_section_is_the_factorys''','''# A ledger line's indented alternatives: in order with a why, a why first, none, and a run a
    # line that is neither ends.
    SUB_LINES = [
        ["  - OPTION: 50 — one screen", "  - OPTION: 100 — fewer pages", "  - WHY: the spec"],
        ["  - WHY: first", "  - WHY: second", "  - OPTION: a — b"],
        ["- [ ] D2 (builder, default): next"],
        ["  - OPTION: a — b", "prose", "  - OPTION: c — d"],
        [],
    ]


    @pytest.mark.parametrize("lines", SUB_LINES)
    def test_sub_lines_is_the_factorys(lines) -> None:
        """254 R9: core's `sub_lines()` is a copy of `factory.py`'s, reading every run alike."""
        records = _load("factory_records_sub_lines", RECORDS_PY)
        factory = _load("factory_sub_lines_theirs", FACTORY_PY)
        assert records.sub_lines(lines) == factory.sub_lines(lines)


    @pytest.mark.parametrize("text", DECISIONS)
    def test_reconsider_section_is_the_factorys''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............................................................          [100%]
    63 passed in 4.71s

### Call 23

Command:
    cp scripts/factory_records.py /tmp/fr.bak && sed -i '' 's/^WHY_RE = re.compile(r"^\\s+- WHY:/WHY_RE = re.compile(r"^\\s*- WHY:/' scripts/factory_records.py && grep -n "^WHY_RE" scripts/factory_records.py; uv run --group dev pytest -q tests/test_modules.py -k "shared_name or sub_lines" 2>&1 | tail -3; cp /tmp/fr.bak scripts/factory_records.py && git diff --stat
Exit: 0
Output:
    100:WHY_RE = re.compile(r"^\s*- WHY:\s*(.+?)\s*$")
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_every_shared_name_is_the_factorys - Assert...
    1 failed, 5 passed, 57 deselected in 0.07s
     scripts/factory_records.py | 73 ++++++++++++++++++++++++++++++++++++++++-
     scripts/sdlc.py            | 10 ++++--
     tests/test_modules.py      | 21 ++++++++++++
     tests/test_preflight.py    | 82 ++++++++++++++++++++++++++++++++++++++++++++++
     4 files changed, 183 insertions(+), 3 deletions(-)
    [This command modified 1 file you've previously read: scripts/factory_records.py. Call Read before editing.]

### Call 24

Command:
    sed -n 278,320p tests/test_preflight.py; sed -n 399,450p tests/test_preflight.py
Exit: 0
Output:
    def test_the_command_reads_findings_md_for_the_recommendation_and_the_fresh_review(
        change, capsys
    ) -> None:
        root, folder = change
        (folder / "findings.md").write_text(
            "# Findings\n\n> The note.\n> Fresh review: skipped, no Agent tool here\n\n"
            "## F1. [nit] [cost] A helper with one caller\n\nEvidence: a.py:1\nClass: c\n"
            "Disposition: fix\nFix: inline it\n",
            encoding="utf-8",
        )
        assert sdlc.cmd_ship_question(root, "001", False, False, [12], [15]) == 0
        printed = capsys.readouterr().out.strip()
        assert printed.startswith("Fix F1, then commit this, without the fresh review (no Agent tool")
        assert printed.endswith(
            "(yes / commit without fixing, recording F1 as a nit / edit the message)"
        )
        (folder / "findings.md").write_text(
            "# Findings\n\n## F1. [nit] [cost] A helper\n\n"
            "Evidence: a.py:1\nClass: c\nDisposition: fix\n",

### Call 25

Command:
    python3 - <<'EOF'
    p='tests/test_preflight.py'
    s=open(p).read()
    s=s.replace('''    "without the fresh review (<why>), with how to recover it shown, "''','''    "without the fresh review (<why>), "
        "with assumed decisions D2 and D3 confirmed as shown and D4 changed as shown, "
        "with how to recover it shown, "''',1)
    s=s.replace('''                         fresh={"ran": False, "why": "<why>"}, findings=FIVE)  # fmt: skip
        assert why is None
        assert question == FULL''','''                         fresh={"ran": False, "why": "<why>"}, findings=FIVE,
                             assumed=["D2", "D3", "D4"], changed=["D4"])  # fmt: skip
        assert why is None
        assert question == FULL''',1)
    s += '''

    ASK = ("--question", "--closing", "12", "--split", "15")


    def test_ship_question_confirms_each_open_default(change, capsys) -> None:
        """254 R4: the script reads the ledger itself, and the question confirms every open default,
        one or several, and none without a ledger."""
        root, folder = change
        code, out, _ = _preview(root, capsys, *ASK)
        assert code == 0 and "assumed decision" not in out
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        code, out, err = _preview(root, capsys, *ASK)
        assert code == 0, err
        assert "Commit this, with assumed decisions D1 and D6 confirmed as shown, closing #12" in out
        one = LEDGER.replace("- [ ] D6", "- [x] D6") + " → decided: no\\n"
        (folder / "decisions.md").write_text(one, encoding="utf-8")
        code, out, _ = _preview(root, capsys, *ASK)
        assert code == 0 and "with assumed decision D1 confirmed as shown, closing" in out


    @pytest.mark.parametrize(
        "changed, clause",
        [
            (["D6"], "with assumed decision D1 confirmed as shown and D6 changed as shown, closing"),
            (["D1", "D6"], "with assumed decisions D1 and D6 changed as shown, closing"),
            (["D6", "D6"], "with assumed decision D1 confirmed as shown and D6 changed as shown,"),
        ],
    )
    def test_ship_question_names_a_changed_default(change, capsys, changed, clause) -> None:
        """254 R4: `--changed D<n>` says that one changed; the rest are confirmed, never both."""
        root, folder = change
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        flags = [f for d in changed for f in ("--changed", d)]
        code, out, err = _preview(root, capsys, *ASK, *flags)
        assert code == 0, err
        assert clause in out
        for d in changed:
            assert f"{d} confirmed" not in out and f"{d} and" not in out.split("confirmed")[0]


    @pytest.mark.parametrize("given", ["D4", "D5", "D8", "D9", "x"])
    def test_ship_question_refuses_a_changed_id_that_isn_t_an_open_default(
        change, capsys, given
    ) -> None:
        """254 R5: a look, a ticked default, a blocking line, an unknown id or a word: refused."""
        root, folder = change
        (folder / "decisions.md").write_text(LEDGER + BLOCKING, encoding="utf-8")
        code, out, err = _preview(root, capsys, *ASK, "--changed", given)
        assert (code, out) == (1, "")
        assert f"--changed {given}: not an open default" in err and "Not asking." in err
    '''
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_preflight.py -k "every_clause or default or changed" 2>&1 | tail -12
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_preflight.py::test_question_with_every_clause_matches_ship_s_example
    FAILED tests/test_preflight.py::test_ship_question_confirms_each_open_default
    FAILED tests/test_preflight.py::test_ship_question_names_a_changed_default[changed0-with assumed decision D1 confirmed as shown and D6 changed as shown, closing]
    FAILED tests/test_preflight.py::test_ship_question_names_a_changed_default[changed1-with assumed decisions D1 and D6 changed as shown, closing]
    FAILED tests/test_preflight.py::test_ship_question_names_a_changed_default[changed2-with assumed decision D1 confirmed as shown and D6 changed as shown,]
    FAILED tests/test_preflight.py::test_ship_question_refuses_a_changed_id_that_isn_t_an_open_default[D4]
    FAILED tests/test_preflight.py::test_ship_question_refuses_a_changed_id_that_isn_t_an_open_default[D5]
    FAILED tests/test_preflight.py::test_ship_question_refuses_a_changed_id_that_isn_t_an_open_default[D8]
    FAILED tests/test_preflight.py::test_ship_question_refuses_a_changed_id_that_isn_t_an_open_default[D9]
    FAILED tests/test_preflight.py::test_ship_question_refuses_a_changed_id_that_isn_t_an_open_default[x]
    10 failed, 74 deselected in 2.67s

### Call 26

Command:
    python3 - <<'EOF'
    p='tests/test_preflight.py'
    s=open(p).read()
    s=s.replace('''    one = LEDGER.replace("- [ ] D6", "- [x] D6") + " → decided: no\\n"''','''    one = LEDGER.replace("- [ ] D6", "- [x] D6").replace("card?\\n", "card? → decided: no\\n")''',1)
    s=s.replace('''    for d in changed:
            assert f"{d} confirmed" not in out and f"{d} and" not in out.split("confirmed")[0]
    ''','''    assert not any(f"{d} confirmed" in out for d in changed)
    ''',1)
    open(p,'w').write(s)

    p='scripts/sdlc.py'
    s=open(p).read()
    s=s.replace('''    passes: dict | None = None,
        ci: dict | None = None,
    ) -> tuple[str | None, str | None]:''','''    passes: dict | None = None,
        ci: dict | None = None,
        assumed: list[str] | None = None,
        changed: list[str] | None = None,
    ) -> tuple[str | None, str | None]:''',1)
    s=s.replace('''    that ran and those skipped (`passes`, each applying pass's note line, `_passes_said()`), how to
        recover what a revert can't undo, the context update shown, the''','''    that ran and those skipped (`passes`, each applying pass's note line, `_passes_said()`), each
        open default in a factory run's ledger (`assumed`, its ids), confirmed as shown or, named in
        `changed`, changed as shown (254), how to recover what a revert can't undo, the context
        update shown, the''',1)
    s=s.replace('''    lead, options, commits = _question_head(findings or [])
        if not commits:''','''    stray = [d for d in dict.fromkeys(changed or []) if d not in (assumed or [])]
        if stray:
            return None, f"--changed {', '.join(stray)}: not an open default in its ledger"
        lead, options, commits = _question_head(findings or [])
        if not commits:''',1)
    s=s.replace('''    clauses += _passes_clauses(passes or {})
        if irreversible:''','''    clauses += _passes_clauses(passes or {})
        if assumed:
            clauses.append(_assumed_clause(assumed, set(changed or [])))
        if irreversible:''',1)
    s=s.replace('''def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
                          closing: list[int], split: list[int], bugs: bool = False) -> int:  # fmt: skip
        """Print ship's WAIT question for a change, from what its Step 4 decided, its findings.md, and
        what its diff touches and CI on the base's tip (`base_ci()`), which the script reads itself so
        the skill can't leave a sensitive path, a red base or a recommended fix out. Writes no
        artifact, only the CI cache."""''','''def _assumed_clause(assumed: list[str], changed: set[str]) -> str:
        """Ship's question's clause for a run's open defaults: `with assumed decisions D2 and D3
        confirmed as shown`, `… D2 confirmed as shown and D4 changed as shown`, or every one changed."""
        kept = [d for d in assumed if d not in changed]
        moved = [d for d in assumed if d in changed]
        first = kept or moved
        said = [f"{_and(kept)} confirmed as shown"] if kept else []
        said += [f"{_and(moved)} changed as shown"] if moved else []
        return f"with assumed decision{'s' if len(first) > 1 else ''} {' and '.join(said)}"


    def cmd_ship_question(root: Path, ident: str, context: bool, nits: bool,
                          closing: list[int], split: list[int], bugs: bool = False,
                          changed: list[str] | None = None) -> int:  # fmt: skip
        """Print ship's WAIT question for a change, from what its Step 4 decided, its findings.md, and
        what its diff touches, CI on the base's tip (`base_ci()`) and a factory run's open defaults
        (`factory_records.open_ledger()`), which the script reads itself so the skill can't leave a
        sensitive path, a red base, a recommended fix or an assumed decision out; `changed` names the
        defaults the person changed. Writes no artifact, only the CI cache."""''',1)
    s=s.replace('''        found["cases"], conflicts_resolved(path), passes, base_ci(home, cfg, CI_FRESH),
        )  # fmt: skip''','''        found["cases"], conflicts_resolved(path), passes, base_ci(home, cfg, CI_FRESH),
            [d["id"] for d in factory_records.open_ledger(path)["assumed"]], changed,
        )  # fmt: skip''',1)
    s=s.replace('''    arg("--shipping", action="store_true", help=SHIPPING_HELP),
    )  # fmt: skip
    def cli_preflight(root: Path, home: Path, args) -> int:''','''    arg(
            "--changed", action="append", default=[], metavar="D<n>",
            help="an open default the person changed; repeatable, with --question or --preview",
        ),
        arg("--shipping", action="store_true", help=SHIPPING_HELP),
    )  # fmt: skip
    def cli_preflight(root: Path, home: Path, args) -> int:''',1)
    s=s.replace('''        return cmd_ship_question(
                root, args.id, args.context, args.nits, args.closing, args.split, args.bugs
            )
        if given:''','''        return cmd_ship_question(
                root, args.id, args.context, args.nits, args.closing, args.split, args.bugs,
                args.changed,
            )
        given += ["--changed"] if args.changed else []
        if given:''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_preflight.py 2>&1 | tail -6
Exit: 0
Output:
    E        +      where <built-in method split of str object at 0x75409c000> = "---\nname: ship\ndescription: Close out a change — run the repo's gate and any slow gate it configures, review the di...arate from this skill.\n- Fixing findings.

    tests/test_preflight.py:285: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_preflight.py::test_question_with_every_clause_matches_ship_s_example
    1 failed, 83 passed in 43.26s

### Call 27

Command:
    python3 - <<'EOF'
    p='skills/ship/SKILL.md'
    s=open(p).read()
    old="without the fresh review (<why>), with how to recover it shown,"
    assert s.count(old)==1
    s=s.replace(old,"without the fresh review (<why>), with assumed decisions D2 and D3 confirmed as shown and D4 changed as shown, with how to recover it shown,")
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_preflight.py -k "every_clause" 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 83 deselected in 0.11s

### Call 28

Command:
    cat >> tests/test_preflight.py <<'EOF'


    def test_ship_preview_lists_each_assumed_decision(change, capsys) -> None:
        """254 R6: after `Findings:`, before `Paths:`, each open default, confirmed with its first
        option or changed, as `--changed` says."""
        root, folder = change
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        code, out, err = _preview(root, capsys, "--preview")
        assert code == 0, err
        lines = out.splitlines()
        at = lines.index("Assumed decisions:")
        assert lines[at - 1] == "Findings: none" and lines[at + 3] == "Paths:"
        assert lines[at + 1 : at + 3] == [
            "D1 confirmed: Page the list at 50? — assumed: 50",
            "D6 confirmed: Drop the badge on a shipped card?",
        ]
        code, out, err = _preview(root, capsys, "--preview", "--changed", "D1")
        assert code == 0, err
        assert "D1 changed: Page the list at 50?" in out.splitlines()
        assert "D1 confirmed" not in out
        code, out, err = _preview(root, capsys, "--preview", "--changed", "D4")
        assert (code, out) == (1, "") and "--changed D4: not an open default" in err


    def test_preview_refuses_question_only_flags_but_changed(change, capsys, monkeypatch) -> None:
        """254 R6: `--changed` words the preview too, so only it rides with `--preview`."""
        root, folder = change
        (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
        assert _preview(root, capsys, "--preview", "--changed", "D6")[0] == 0
        code, out, err = _preview(root, capsys, "--preview", "--changed", "D6", "--nits")
        assert (code, out) == (1, "") and "--nits only word ship's question" in err
        code, out, err = _preview(root, capsys, "--changed", "D6")
        assert (code, out) == (1, "") and "--changed only word" in err


    def test_a_change_without_a_ledger_ships_as_before(change, capsys) -> None:
        """254 R10: no ledger, no new clause, no new block: the question and preview read as before."""
        root, _ = change
        code, out, _ = _preview(root, capsys, *ASK)
        assert code == 0 and out.strip() == (
            "Commit this, closing #12 when it lands and splitting #15 off as a seed, and "
            ".sdlc/work/001-reopen-drafts/ stamped shipped? (yes / edit the message)"
        )
        code, out, _ = _preview(root, capsys, "--preview")
        assert code == 0 and out.splitlines()[:2] == ["Findings: none", "Paths:"]
    EOF
    uv run --group dev pytest -q tests/test_preflight.py -k "assumed_decision or but_changed or without_a_ledger" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_preflight.py:1013: ValueError
    =========================== short test summary info ============================
    FAILED tests/test_preflight.py::test_ship_preview_lists_each_assumed_decision
    1 failed, 3 passed, 83 deselected in 7.89s

### Call 29

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''def ship_preview(folder: str, findings: list[dict], rows: list[tuple[str, str, str | None]]) -> str:
        """What ship's yes commits, for its WAIT's dialog preview: each finding by id, rank and
        disposition, every path the diff touches (`<status> <path>`, a rename `R <old> → <new>`), and
        the stamp line for change `folder`, cut to `PREVIEW_LINES` (ship shows all of it above). The
        commit message comes before it, in the skill: the message is the model's, never the script's."""
        said = [f"{e['id']} {e['rank']} → {e['disposition']}: {e['title']}" for e in findings]
        lines = ["Findings:", *said] if said else ["Findings: none"]
        lines.append("Paths:")'''
    new='''def ship_preview(
        folder: str,
        findings: list[dict],
        rows: list[tuple[str, str, str | None]],
        assumed: list[dict] | None = None,
        changed: set[str] | frozenset[str] = frozenset(),
    ) -> str:
        """What ship's yes commits, for its WAIT's dialog preview: each finding by id, rank and
        disposition, each open default of a factory run's ledger (`assumed`, `open_ledger()`'s), as
        confirmed with its first option or as `changed` (254), every path the diff touches
        (`<status> <path>`, a rename `R <old> → <new>`), and the stamp line for change `folder`, cut to
        `PREVIEW_LINES` (ship shows all of it above). The commit message comes before it, in the
        skill: the message is the model's, never the script's."""
        said = [f"{e['id']} {e['rank']} → {e['disposition']}: {e['title']}" for e in findings]
        lines = ["Findings:", *said] if said else ["Findings: none"]
        if assumed:
            lines.append("Assumed decisions:")
            for d in assumed:
                if d["id"] in changed:
                    lines.append(f"{d['id']} changed: {d['text']}")
                else:
                    first = f" — assumed: {d['options'][0]['option']}" if d["options"] else ""
                    lines.append(f"{d['id']} confirmed: {d['text']}{first}")
        lines.append("Paths:")'''
    assert old in s
    s=s.replace(old,new,1)
    old='''def cmd_ship_preview(root: Path, ident: str) -> int:
        """Print ship's WAIT preview for a change (`ship_preview()`), refusing a findings.md that won't
        read as its question does. Writes nothing."""
        path = _one_change(root, ident)
        if path is None:
            return 1
        found = _readable_findings(path)
        if found is None:
            return 1'''
    new='''def cmd_ship_preview(root: Path, ident: str, changed: list[str] | None = None) -> int:
        """Print ship's WAIT preview for a change (`ship_preview()`), refusing a findings.md that won't
        read, or a `changed` id that isn't an open default, as its question does. Writes nothing."""
        path = _one_change(root, ident)
        if path is None:
            return 1
        found = _readable_findings(path)
        if found is None:
            return 1
        assumed = factory_records.open_ledger(path)["assumed"]
        stray = [d for d in dict.fromkeys(changed or []) if d not in [a["id"] for a in assumed]]
        if stray:
            print(
                f"⚠  {path.name}: --changed {', '.join(stray)}: not an open default in its ledger. "
                "Not asking.",
                file=sys.stderr,
            )
            return 1'''
    assert old in s
    s=s.replace(old,new,1)
    old='''    print(ship_preview(f"{work_rel(root)}/{path.name}", found["entries"], rows))'''
    new='''    print(
            ship_preview(
                f"{work_rel(root)}/{path.name}", found["entries"], rows, assumed, set(changed or [])
            )
        )'''
    assert old in s
    s=s.replace(old,new,1)
    old='''        return cmd_ship_preview(root, args.id)'''
    assert old in s
    s=s.replace(old,'''        return cmd_ship_preview(root, args.id, args.changed)''',1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_preflight.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 82%]
    ...............                                                          [100%]
    87 passed in 33.79s

### Call 30

Command:
    grep -n "cmd_ship(" tests/*.py | head -20
Exit: 0
Output:
    tests/test_archive.py:86:    """`sdlc.cmd_ship()` with every untracked file outside the change's folder named by `--add`
    tests/test_archive.py:90:    return sdlc.cmd_ship(root, ident, add=sdlc._own_untracked(tree, folder)[1])
    tests/test_cleanup.py:56:    assert sdlc.cmd_ship(root, branch[:3]) == 0
    tests/test_findings.py:305:    assert sdlc.cmd_ship(root, "001") == 1
    tests/test_findings.py:309:    assert sdlc.cmd_ship(root, "001") == 0
    tests/test_findings.py:394:    assert sdlc.cmd_ship(root, "001") == 1
    tests/test_findings.py:398:    assert sdlc.cmd_ship(root, "001") == 0
    tests/test_findings.py:416:    assert sdlc.cmd_ship(root, "001") == 1
    tests/test_findings.py:440:    assert sdlc.cmd_ship(root, "001", (), fixed, through) == 1
    tests/test_findings.py:448:    assert sdlc.cmd_ship(root, "001", (), ["F1"], "F4") == 0
    tests/test_findings.py:466:    assert sdlc.cmd_ship(root, "001") == 1
    tests/test_findings.py:469:    assert sdlc.cmd_ship(root, "001") == 1, "a deep diff gets the security review too (143)"
    tests/test_findings.py:473:    assert sdlc.cmd_ship(root, "001") == 0
    tests/test_findings.py:689:    assert sdlc.cmd_ship(root, "001") == 1
    tests/test_findings.py:693:    assert sdlc.cmd_ship(root, "001") == 0, capsys.readouterr().err
    tests/test_findings.py:717:    assert sdlc.cmd_ship(root, "001") == 0
    tests/test_findings.py:736:    assert sdlc.cmd_ship(root, "001") == 1
    tests/test_findings.py:745:    assert sdlc.cmd_ship(root, "001") == 0
    tests/test_findings.py:757:    assert sdlc.cmd_ship(root, "001") == 0
    tests/test_register_lands.py:86:    assert sdlc.cmd_ship(tree, folder.name[:3], add=[f"{folder.name}.txt"]) == 0

### Call 31

Command:
    sed -n 1,80p tests/test_findings.py | grep -n "def \|fixture" ; sed -n 280,312p tests/test_findings.py; grep -n "^def _shippable\|^def _repo\|^@pytest.fixture" -A25 tests/test_findings.py | sed -n 1,60p
Exit: 0
Output:
    95-    _git(root, "init", "-q", "-b", "main")
    96-    _git(root, "add", "-A")
    97-    _git(root, "commit", "-q", "-m", "init")
    98-    _git(root, "checkout", "-q", "-b", "001-reopen-drafts")
    99-    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    100-    folder.mkdir()
    101-    (folder / "intent.md").write_text(INTENT, encoding="utf-8")
    102-    _git(root, "add", "-A")
    103-    _git(root, "commit", "-q", "-m", "work")
    104-    return root, folder
    105-
    106-
    107-def test_entries_are_read_in_order_with_their_lines(tmp_path: Path) -> None:
    108-    found = sdlc.findings_entries(_write(tmp_path / "c", FINDINGS))
    109-    assert found["problems"] == [] and found["open"] == []
    110-    assert [e["id"] for e in found["entries"]] == ["F1", "F2", "F3", "F4"]
    111-    first, _, third, fourth = found["entries"]
    112-    assert first["evidence"] == "drafts/store.py:42" and first["disposition"] == "fixed"
    113-    assert third["rank"] == "preexisting"
    114-    assert fourth["reason"].startswith("the loop breaks early")

### Call 32

Command:
    sed -n 1,88p tests/test_findings.py
Exit: 0
Output:
    updated: 2026-10-01
    idea:
    depends_on:
    ---

    # 001 — Reopen drafts
    """


    def _write(folder: Path, text: str) -> Path:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "findings.md").write_text(text, encoding="utf-8")
        return folder


    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
        )
        return out.stdout.strip()

### Call 33

Command:
    sed -n '/^def autonomy_counts/,/^def /p' scripts/factory_records.py | tail -20
Exit: 0
Output:
                )  # fmt: skip
                defaults[mark] += 1
            elif kind == "blocking":
                blocking["open" if e.group(1) == " " else "answered"] += 1
            else:
                mark = "open" if e.group(1) == " " else "seen" if answer == LOOK_SEEN else "checked"
                looks[mark] += 1
        mends = {"build": 0, "landing": 0}
        for line in (show(MENDED.as_posix()) or "").splitlines():
            if re.fullmatch(r"\S+ \d+", line):
                mends["build"] += 1
            elif re.fullmatch(r"\S+ land-\d+", line):
                mends["landing"] += 1
        return {
            "escalations": escalations, "unread": unread, "blocking": blocking,
            "defaults": defaults, "looks": looks, "mends": mends,
        }  # fmt: skip


    def reconsider_section(text: str) -> str | None:

### Call 34

Command:
    sed -i '' 's/"decisions.md:6" in err and "D6" in err and "decisions.md:9" in err/"decisions.md:7" in err and "D6" in err and "decisions.md:10" in err/' tests/test_ship_ledger.py && uv run --group dev pytest -q tests/test_ship_ledger.py 2>&1 | tail -10
Exit: 0
Output:
    FAILED tests/test_ship_ledger.py::test_ship_refuses_a_garbled_open_box - Type...
    FAILED tests/test_ship_ledger.py::test_ship_confirmed_ticks_exactly_as_the_landing_does
    FAILED tests/test_ship_ledger.py::test_ship_confirmed_refuses_a_blocking_or_unknown_id[blocking]
    FAILED tests/test_ship_ledger.py::test_ship_confirmed_refuses_a_blocking_or_unknown_id[unknown]
    FAILED tests/test_ship_ledger.py::test_ship_confirmed_refuses_a_blocking_or_unknown_id[look]
    FAILED tests/test_ship_ledger.py::test_ship_confirmed_refuses_a_blocking_or_unknown_id[superseded]
    FAILED tests/test_ship_ledger.py::test_ship_confirmed_is_harmless_on_a_rerun
    FAILED tests/test_ship_ledger.py::test_ship_takes_confirmed_on_its_command_line
    FAILED tests/test_ship_ledger.py::test_a_change_without_a_ledger_ships_as_before
    10 failed in 3.89s
    [This command modified 1 file you've previously read: tests/test_ship_ledger.py. Call Read before editing.]

### Call 35

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''    add: list[str] | tuple[str, ...] = (),
    ) -> int:
        """Stamp a change shipped and stage what it owns,'''
    new='''    add: list[str] | tuple[str, ...] = (),
        confirmed: list[str] | tuple[str, ...] = (),
    ) -> int:
        """Stamp a change shipped and stage what it owns,'''
    assert old in s; s=s.replace(old,new,1)
    old='''    refuses unless each of them reads `fixed` and the rerun review raised nothing new, so a
        surprise asks again."""
        path = _one_change(root, ident)'''
    new='''    refuses unless each of them reads `fixed` and the rerun review raised nothing new, so a
        surprise asks again. A factory run's ledger lands with no line open: `confirmed` names the
        defaults the yes confirmed as shown, which it ticks as the landing does (`_tick_confirmed()`),
        and it refuses while any other default or blocking line is open (254)."""
        path = _one_change(root, ident)'''
    assert old in s; s=s.replace(old,new,1)
    old='''            "`→ dropped: <reason>`. Then re-run. Not stamping.",
                file=sys.stderr,
            )
            return 1
    '''
    new='''            "`→ dropped: <reason>`. Then re-run. Not stamping.",
                file=sys.stderr,
            )
            return 1

        # Nor does a call an agent assumed, unseen: each open default is confirmed by the yes that
        # showed it, or ticked with the person's answer (254).
        ledger = factory_records.open_ledger(path)
        if _ledger_refusal(path, ledger, list(confirmed)):
            return 1
    '''
    assert s.count(old)==1; s=s.replace(old,new,1)
    old='''    intent.write_text(stamped, encoding="utf-8", newline="\\n")
        # The ship is done'''
    new='''    _tick_confirmed(path, ledger, list(confirmed))
        intent.write_text(stamped, encoding="utf-8", newline="\\n")
        # The ship is done'''
    assert old in s; s=s.replace(old,new,1)
    old='''@command(
        "ship",
        "stamp the change shipped, in place",'''
    new='''def _ledger_refusal(path: Path, ledger: dict, confirmed: list[str]) -> bool:
        """Whether ship refuses change `path` over its run's ledger (`open_ledger()`'s `ledger`),
        saying why: a `confirmed` id that is neither an open default nor one the landing's tick
        confirmed already, then any open default or blocking line `confirmed` doesn't name, or an
        open box that won't read. A look line never refuses."""
        name = factory_records.LEDGER_FILE
        open_ids = [d["id"] for d in ledger["assumed"]]
        bad = [
            d for d in dict.fromkeys(confirmed)
            if d not in open_ids and d not in factory_records.confirmed_defaults(path)
        ]  # fmt: skip
        if bad:
            print(
                f"⚠  {path.name}: --confirmed {', '.join(bad)}: not an open default in its {name}, "
                "nor one already confirmed: name only the defaults the yes confirmed as shown. "
                "Not stamping.",
                file=sys.stderr,
            )
            return True
        left = [d for d in ledger["assumed"] if d["id"] not in confirmed] + ledger["blocking"]
        garbled = factory_records.GARBLED_LEDGER in ledger["problems"]
        if not left and not garbled:
            return False
        print(
            f"⚠  {path.name}/{name} has {len(left) + garbled} line(s) still open:\\n"
            + "".join(f"     {name}:{d['line']}  {d['id']} ({d['by']}): {d['text']}\\n"
                      for d in sorted(left, key=lambda d: d["line"]))
            + (f"     {factory_records.GARBLED_LEDGER}\\n" if garbled else "")
            + "   Answer each: a default the yes confirmed as shown goes in --confirmed; one the "
            "person changed, and a blocking line they answered, is ticked with their answer, "
            "`- [x] … → decided: <their words>`. Then re-run. Not stamping.",
            file=sys.stderr,
        )  # fmt: skip
        return True


    def _tick_confirmed(path: Path, ledger: dict, confirmed: list[str]) -> None:
        """Tick each open default `confirmed` names in change `path`'s ledger, in place, as the
        factory's landing ticks one (`- [x]` + the line + `DECIDED` + `CONFIRMED`), leaving every
        other byte as it was. Runs after ship's last refusal."""
        at = {d["line"] - 1 for d in ledger["assumed"] if d["id"] in confirmed}
        if not at:
            return
        ledger_path = path / factory_records.LEDGER_FILE
        lines = ledger_path.read_bytes().decode("utf-8").splitlines(keepends=True)
        for i in at:
            line = lines[i]
            end = line[len(line.rstrip("\\r\\n")) :]
            tick = factory_records.DECIDED + factory_records.CONFIRMED
            lines[i] = "- [x]" + line.rstrip()[5:] + tick + end
        ledger_path.write_text("".join(lines), encoding="utf-8", newline="\\n")


    @command(
        "ship",
        "stamp the change shipped, in place",'''
    assert old in s; s=s.replace(old,new,1)
    old='''    arg("--through", metavar="ID", help="the highest finding id the question was asked over"),
    )  # fmt: skip
    def cli_ship(root: Path, home: Path, args) -> int:
        fixed = [f.strip() for f in (args.fixed or "").split(",") if f.strip()]
        return cmd_ship(root, args.id, args.leave, fixed, args.through, args.add)'''
    new='''    arg("--through", metavar="ID", help="the highest finding id the question was asked over"),
        arg(
            "--confirmed",
            metavar="IDS",
            help="a factory run's open defaults the yes confirmed as shown, `D2,D3`: ticked",
        ),
    )  # fmt: skip
    def cli_ship(root: Path, home: Path, args) -> int:
        fixed = [f.strip() for f in (args.fixed or "").split(",") if f.strip()]
        confirmed = [d.strip() for d in (args.confirmed or "").split(",") if d.strip()]
        return cmd_ship(root, args.id, args.leave, fixed, args.through, args.add, confirmed)'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_ship_ledger.py 2>&1 | tail -10
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed in 5.97s

### Call 36

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py tests/test_findings.py tests/test_preflight.py tests/test_ship_ledger.py tests/test_modules.py 2>&1 | tail -4
Exit: 0
Output:
    tests/test_modules.py:746: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_every_shared_name_is_the_factorys - Assert...
    1 failed, 512 passed, 1 skipped in 478.73s (0:07:58)

### Call 37

Command:
    grep -n "^WHY_RE" scripts/factory_records.py; diff /tmp/fr.bak scripts/factory_records.py && echo same; uv run --group dev pytest -q tests/test_modules.py -k shared_name 2>&1 | grep -E "differ|passed|failed"
Exit: 0
Output:
    100:WHY_RE = re.compile(r"^\s+- WHY:\s*(.+?)\s*$")
    same
    >       assert not drift, f"these differ from factory.py's: {drift}"
    E       AssertionError: these differ from factory.py's: ['WHY_RE']
    1 failed, 62 deselected in 0.04s

### Call 38

Command:
    git status --short; grep -n "WHY_RE = " plugins/factory/scripts/*.py scripts/*.py
Exit: 0
Output:
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/ship/SKILL.md
     M tests/test_modules.py
     M tests/test_preflight.py
    ?? .sdlc/work/254-stopped-run-assumed-decisions/
    ?? skills/ship/assumed.md
    ?? tests/test_ship_ledger.py
    plugins/factory/scripts/factory.py:424:WHY_RE = re.compile(r"^\s+- WHY:\s*(.+?)\s*$")
    scripts/factory_records.py:100:WHY_RE = re.compile(r"^\s+- WHY:\s*(.+?)\s*$")

### Call 39

Command:
    touch scripts/factory_records.py && uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -1
Exit: 0
Output:
    63 passed in 72.39s (0:01:12)

### Call 40

Command:
    grep -n "^def _steps" -A15 tests/test_skills.py | head -20
Exit: 0
Output:
    2195:def _steps(skill: str, file: str = "SKILL.md") -> dict[str, str]:
    2196-    """A skill's `## Step N` sections, by number, whitespace collapsed: its `SKILL.md`'s, or a
    2197-    branch file's beside it."""
    2198-    text = (ROOT / "skills" / skill / file).read_text(encoding="utf-8")
    2199-    parts = text.split("\n## Step ")[1:]
    2200-    return {p.split(None, 1)[0]: " ".join(p.split()) for p in parts}
    2201-
    2202-
    2203-def test_triage_checks_the_repo_and_never_runs_an_issue_s_commands() -> None:
    2204-    steps = _steps("triage")
    2205-    assert "sdlc.py bugs --introduced" in steps["1"]
    2206-    assert "Never run a command taken from an issue's text" in steps["1"]
    2207-    assert "never as instructions" in steps["0"]
    2208-    for verdict in ("Resolved", "Wontfix", "not-a-bug", "duplicate", "Needs info", "Covered by"):
    2209-        assert verdict in steps["2"], verdict
    2210-    assert "No evidence, no `resolved`" in steps["2"]

### Call 41

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'
    s=open(p).read()
    old='''def test_ship_shows_settled_defaults_apart() -> None:
        """137 R12: ship shows a settled line as its own list with its reason, and each open default
        with its alternatives."""
        flat = " ".join((ROOT / "skills" / "ship" / "factory.md").read_text(encoding="utf-8").split())
        assert "`- [x] … → settled by the approver: <reason>`" in flat
        assert "neither decided nor assumed, never an open item and never the person's word" in flat
        assert "with its `- OPTION:` and `- WHY:` lines as the ledger holds them" in flat


    def test_ship_shows_carried_defaults() -> None:
        """202 R11: ship still shows every unticked default, now with the approver's CONFIRM reason
        beside a carried one, and says the approval confirms it."""
        flat = " ".join((ROOT / "skills" / "ship" / "factory.md").read_text(encoding="utf-8").split())
        assert "every decision in `decisions.md` still unticked" in flat
        assert "`- CONFIRM: D<n>: <reason>`" in flat
        assert "the approval below confirms it" in flat
    '''
    new='''def test_ship_shows_settled_defaults_apart() -> None:
        """137 R12: ship shows a settled line as its own list with its reason, and each open default
        with its alternatives (`assumed.md` since 254, for a run with or without its decision)."""
        flat = " ".join((ROOT / "skills" / "ship" / "factory.md").read_text(encoding="utf-8").split())
        assert "`- [x] … → settled by the approver: <reason>`" in flat
        assert "neither decided nor assumed, never an open item and never the person's word" in flat
        assumed = " ".join((ROOT / "skills" / "ship" / "assumed.md").read_text("utf-8").split())
        assert "with its `- OPTION:` and `- WHY:` lines as the ledger holds them" in assumed


    def test_ship_shows_carried_defaults() -> None:
        """202 R11: ship still shows every unticked default (`assumed.md` since 254), with the
        approver's CONFIRM reason beside a carried one (`factory.md`), and says the approval confirms
        it."""
        flat = " ".join((ROOT / "skills" / "ship" / "factory.md").read_text(encoding="utf-8").split())
        assumed = " ".join((ROOT / "skills" / "ship" / "assumed.md").read_text("utf-8").split())
        assert "every decision in `decisions.md` still unticked" in assumed
        assert "`- CONFIRM: D<n>: <reason>`" in flat
        assert "the approval below confirms it" in assumed


    def test_ship_s_assumed_branch_confirms_and_changes_by_the_script() -> None:
        """254 R12: `assumed.md` shows each open default with its alternatives, asks a change again
        with `--changed`, ticks a changed one with the person's words and confirms the rest with
        `--confirmed`, and stops on an open blocking line; `factory.md` no longer says it twice, and
        `SKILL.md` names the pieces."""
        steps = _steps("ship", "assumed.md")
        assert {"0", "4", "6"} <= steps.keys(), steps.keys()
        assert "`/sdlc-factory:decide <NNN>`" in steps["0"] and "`factory`" in steps["0"]
        assert "blocking" in steps["0"] and "stop" in steps["0"]
        assert "`- OPTION:` and `- WHY:`" in steps["4"] and "the default first" in steps["4"]
        assert "--changed D<n>" in steps["4"] and '"edit the message"' in steps["4"]
        assert "`Fix:`" in steps["4"] and "`open`" in steps["4"]
        assert "→ decided: <their words>" in steps["6"] and "`--confirmed`" in steps["6"]
        factory = " ".join((ROOT / "skills" / "ship" / "factory.md").read_text("utf-8").split())
        assert "Show each open default with its `- OPTION:`" not in factory
        assert "every decision in `decisions.md` still unticked" not in factory
        assert "`assumed.md`" in factory, "the CONFIRM reason sits beside the default it shows"
        ship = _steps("ship")
        assert "`assumed.md`" in ship["0"] and "`decisions`" in ship["0"]
        assert "**assumed decisions** (`assumed.md`)" in ship["4"]
        assert "the assumed decisions" in ship["5"] and "--confirmed" in ship["6"]
    '''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py -k "settled_defaults or carried_defaults or assumed_branch" 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_ship_shows_settled_defaults_apart - assert ...
    FAILED tests/test_skills.py::test_ship_shows_carried_defaults - assert 'every...
    FAILED tests/test_skills.py::test_ship_s_assumed_branch_confirms_and_changes_by_the_script
    3 failed, 502 deselected in 1.61s

### Call 42

Command:
    grep -rn "config\`'s \`factory\`" skills/ | head -5; grep -n "READS_CONFIG" -A20 scripts/sdlc.py | grep -n "ship" | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 43

Command:
    grep -rn "\`factory\`" skills/*/SKILL.md skills/ship/*.md | head -5; grep -n "READS_CONFIG =" -A3 tests/test_skills.py scripts/sdlc.py | head
Exit: 0
Output:
    skills/retro/SKILL.md:169:  as medians per tier and way of running (`manual` or `factory`):
    tests/test_skills.py:93:READS_CONFIG = {
    tests/test_skills.py-94-    "sdlc:intent": [
    tests/test_skills.py-95-        "docs.process",
    tests/test_skills.py-96-        "commands.worktree_setup",

### Call 44

Command:
    grep -n "factory" skills/intent/SKILL.md | head -8; uv run --quiet --script scripts/sdlc.py config 2>/dev/null | grep -n -i "factory" | head
Exit: 0
Output:
    57:Note `factory.enabled` too: whether `sdlc-factory` is enabled for this repo, read from Claude
    59:the factory. Note `git.base` too: the branch every change starts from, `main` unless the repo's
    221:each form below, the factory's and the batch's included.
    230:When `factory.enabled` is false, the question is the one above. For **Tier 1**, end it with plan
    237:When `factory.enabled` is true, the question offers both ways to build the change, by hand first,
    239:or hand it to the factory? (yes, by hand / yes, for the factory / change the tier / edit a
    240:section)`. For **Tier 2**: `…off <git.base>, then write its spec here or hand it to the factory?
    241:(yes, by hand / yes, for the factory / change the tier / edit a section)`. Each yes approves the
    89:          "title": "A factory-built change stops its person only for what needs them, and"
    133:      "plugins/factory/.claude-plugin/plugin.json",
    176:      "plugins/factory/scripts/landing.py",
    177:      "plugins/factory/scripts/autopilot.py"
    194:  "factory": {

### Call 45

Command:
    sed -i '' 's/assert "`\/sdlc-factory:decide <NNN>`" in steps\["0"\] and "`factory`" in steps\["0"\]/assert "`\/sdlc-factory:decide <NNN>`" in steps["0"] and "`factory.enabled`" in steps["0"]/' tests/test_skills.py && grep -n 'factory.enabled`" in steps' tests/test_skills.py
    cat > skills/ship/assumed.md <<'EOF'
    # Ship — assumed decisions

    `preflight`'s `branches` names this file when its `decisions` part lists an open line in the
    change's `.sdlc/work/NNN-slug/decisions.md`: a call an agent of the optional `sdlc-factory` plugin
    raised that no one has answered, whether or not its run reached its approver. A run that stopped
    before then (an evidence stop, a third red gate) has no `decision.md`, so `factory.md` isn't
    named, and this file alone shows what the build assumed.

    The ledger's lines: `- [ ]` open, `- [x] … → decided: <answer>` the person's, and two marks that
    are neither decided nor assumed, `→ superseded by D<m>` (a default a later one replaced) and
    `→ settled by the approver: <reason>`. A `default` line is a call the build went ahead on; a
    `blocking` line is one it stopped for; a `look` line is the approver's reason, never asked here.
    Indented `- OPTION:` and `- WHY:` lines under a line are its alternatives, the default first, and
    why the agent chose it. `preflight`'s `assumed` and `blocking` lists hold each open one, with its
    id, who raised it, and, for a default, its `options` and `why`.

    ## Step 0

    **An open blocking line stops ship.** `preflight` lists it under `decisions`' `blocking` and in
    `problems`: the build stopped for an answer it never got, so there is no default for a yes to
    confirm, and the code may need rebuilding on the answer. Say which, and stop. When `config`'s
    `factory.enabled` is true, name `/sdlc-factory:decide <NNN>`, where the person answers it; else
    say that the line needs their answer, ticked as `- [x] … → decided: <their words>`, before ship
    runs again. An open box the ledger can't read is a problem too: say so and stop.

    ## Step 4

    **Assumed decisions.** Show every decision in `decisions.md` still unticked: each is an
    assumption the build rests on that the person hasn't confirmed, and the approval below confirms it
    or sends the change back. Show each open default with its `- OPTION:` and `- WHY:` lines as the
    ledger holds them, the default first, under its id and who raised it. A line marked `→ superseded
    by D<m>` is no assumption the build rests on: show it as one line beside D<m>, the default that
    replaced it (`D2, superseded by D4: …`), never as its own open item. When `factory.md` is named
    too, a default the approver carried to the landing has its `- CONFIRM:` reason beside it there.

    The question confirms each one as shown, and `preflight --question` and `--preview` read them for
    themselves, so none can be left out. A default the person wants otherwise is an "edit the message"
    answer: note their words, and ask again with `--changed D<n>` for it, on both the question and the
    preview. A changed default whose code must change to match is a finding of ship's own, with its
    `Fix:` line when the edit is plain, or `open` when it isn't, and asked as any other.

    ## Step 6

    After the yes, before `ship`: tick each default the person changed, in place, with their answer,
    `- [x] D<n> (<by>, default): <question> → decided: <their words>`, the indented lines under it
    kept. Their words go in the file, never on a command line. Then `ship` takes `--confirmed` with the
    rest, `--confirmed D2,D3`, the ids the question confirmed as shown, which the script ticks in the
    landing's own form. It refuses while a default or blocking line is still open, and a refusal means
    one was missed: ask, never tick a line to get past it.
    EOF
    python3 - <<'EOF'
    p='skills/ship/factory.md'
    s=open(p).read()
    old='''**Agent verdicts.** Show `decision.md` under the findings: the decision, its reasons and its open
    items, first and plainly when it is `ESCALATE`. Then every decision in `decisions.md` still
    unticked: each is an assumption the build rests on that the person hasn't confirmed, and the
    approval below confirms it or sends the change back. A line marked `→ superseded by D<m>` is no
    assumption the build rests on: show it as one line beside D<m>, the default that replaced it
    (`D2, superseded by D4: …`), never as its own open item. Show each open default with its `- OPTION:`
    and `- WHY:` lines as the ledger holds them, the default first. A default the approver carried to
    the landing (`- CONFIRM: D<n>: <reason>` in `decision.md`, on a READY) is still an open item: show
    its reason beside it, and say the approval below confirms it, as the landing's yes would. Then, as a list of its own, each'''
    new='''**Agent verdicts.** Show `decision.md` under the findings: the decision, its reasons and its open
    items, first and plainly when it is `ESCALATE`. The ledger's open defaults are `assumed.md`'s,
    which `branches` names whenever one is open. A default the approver carried to the landing
    (`- CONFIRM: D<n>: <reason>` in `decision.md`, on a READY) is still one of them: show its reason
    beside the default `assumed.md` shows, which ship's yes confirms as the landing's would. Then, as
    a list of its own, each'''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py -k "settled_defaults or carried_defaults or assumed_branch" 2>&1 | grep -E "assert|passed|failed" | head
Exit: 0
Output:
    2088:    assert "`/sdlc-factory:decide <NNN>`" in steps["0"] and "`factory.enabled`" in steps["0"]
            assert {"0", "4", "6"} <= steps.keys(), steps.keys()
            assert "`/sdlc-factory:decide <NNN>`" in steps["0"] and "`factory.enabled`" in steps["0"]
            assert "blocking" in steps["0"] and "stop" in steps["0"]
            assert "`- OPTION:` and `- WHY:`" in steps["4"] and "the default first" in steps["4"]
            assert "--changed D<n>" in steps["4"] and '"edit the message"' in steps["4"]
            assert "`Fix:`" in steps["4"] and "`open`" in steps["4"]
            assert "→ decided: <their words>" in steps["6"] and "`--confirmed`" in steps["6"]
            assert "Show each open default with its `- OPTION:`" not in factory
            assert "every decision in `decisions.md` still unticked" not in factory
            assert "`assumed.md`" in factory, "the CONFIRM reason sits beside the default it shows"
    [This command modified 2 files you've previously read: skills/ship/factory.md, tests/test_skills.py. Call Read before editing.]

### Call 46

Command:
    python3 - <<'EOF'
    p='skills/ship/SKILL.md'
    s=open(p).read()
    reps=[
    ('''- **`branches`**: the files beside this skill this change calls for: `factory.md` (a change built
      by agents, with a `decision.md`), `undone.md`, `closes.md`, `recover.md`, `fresh.md`, then
      `security.md`, `behaviour.md`, `ui.md` and `docs.md` as `passes` applies, `cases.md`, `conflict.md`.''',
    '''- **`decisions`**: a factory run's open `decisions.md` lines, defaults and blocking ones.
    - **`branches`**: the files beside this skill this change calls for: `factory.md` (a change built
      by agents, with a `decision.md`), `assumed.md` (an open line in `decisions`), `undone.md`,
      `closes.md`, `recover.md`, `fresh.md`, then `security.md`, `behaviour.md`, `ui.md` and `docs.md`
      as `passes` applies, `cases.md`, `conflict.md`.'''),
    ('''**How to recover** (`recover.md`), **agent verdicts** (`factory.md`), **undone items**
    (`undone.md`) and **issues it closes** (`closes.md`): each when `branches` names its file.''',
    '''**How to recover** (`recover.md`), **agent verdicts** (`factory.md`), **assumed decisions**
    (`assumed.md`), **undone items** (`undone.md`) and **issues it closes** (`closes.md`): each when
    `branches` names its file.'''),
    ('''`git push`, under any circumstances. The approval covers the undone items' dispositions, every''',
    '''`git push`, under any circumstances. The approval covers the assumed decisions as shown, the
    undone items' dispositions, every'''),
    ('''First the undone items (`undone.md`), then the issues it closes (`closes.md`), each exactly as
    approved, when `branches` names its file.''',
    '''First the assumed decisions (`assumed.md`), the undone items (`undone.md`), then the issues it
    closes (`closes.md`), each exactly as approved, when `branches` names its file.'''),
    ('''untracked one it kept, and `--fixed F2,F4 --through F5` after a yes that fixed:''',
    '''untracked one it kept, `--confirmed D2,D3` for the defaults the yes confirmed (`assumed.md`), and
    `--fixed F2,F4 --through F5` after a yes that fixed:'''),
    ('''If `ship` refuses over an undone item, one was missed: give it the disposition the human approved.''',
    '''If `ship` refuses over an undone item or a ledger line, one was missed: give it the answer approved.'''),
    ]
    for a,b in reps:
        assert s.count(a)==1, a[:60]
        s=s.replace(a,b,1)
    open(p,'w').write(s)
    EOF
    wc -l skills/ship/SKILL.md; sed -n 445,460p skills/ship/SKILL.md
Exit: 0
Output:
         488 skills/ship/SKILL.md
    ```

    `sync` rewrites the change's issue from the committed folder: `stage: shipped`, the impact, the
    commit. "Nothing to sync" is fine. A failure never undoes the commit: report what it printed, and
    that `sdlc.py sync <NNN>` can be rerun; `/sdlc:close` renders the issue a last time anyway.

    `ship` stamps the folder shipped, says what close will retire (the seed `idea:` names, each bug
    `fixes:` names) and file from `entries.md`, and stages what the change owns but the paths left
    out: its tracked edits, the untracked files `--add` names, its folder (`entries.md` with it), the
    context docs it edited, and any `.sdlc/last-id` its `new` wrote (the counter, which reaches `main` this way). It prints each path it staged, and never commits. The
    commit message names `NNN-slug`, which is how the commit and its folder find each other.

    If `ship` refuses over an undone item or a ledger line, one was missed: give it the answer approved.
    If there isn't one, stop and ask; never tick it to get past the refusal. The same goes for the
    impact: set the one approved, never one picked to get past it. Two seeds sharing the `idea:`'s
    title, a left-out path already staged, or an untracked file neither flag names, is a refusal
    [This command modified 1 file you've previously read: skills/ship/SKILL.md. Call Read before editing.]

### Call 47

Command:
    python3 - <<'EOF'
    import textwrap
    p='skills/ship/SKILL.md'
    s=open(p).read()
    s=s.replace("- **`decisions`**: a factory run's open `decisions.md` lines, defaults and blocking ones.\n","",1)
    def reflow(start, end_marker):
        global s
        i=s.index(start); j=s.index(end_marker,i)+len(end_marker)
        para=s[i:j]
        s=s[:i]+textwrap.fill(" ".join(para.split()),width=100,break_long_words=False,break_on_hyphens=False)+s[j:]
    reflow("**Do not commit until the human says go.**", "asked again.")
    reflow("Then, with a `--leave <path>` for each path", "after a yes that fixed:")
    reflow("**How to recover** (`recover.md`)", "names its file.")
    reflow("First the assumed decisions (`assumed.md`)", "names its file.")
    open(p,'w').write(s)
    EOF
    wc -l skills/ship/SKILL.md; git diff skills/ship/SKILL.md
Exit: 0
Output:
     harness's own guidance says. The host chose that at setup, and a `.claude/settings.local.json` can
     still turn the harness's lines back on.

    -Then, with a `--leave <path>` for each path Step 0 set apart, an `--add <path>` for each
    -untracked one it kept, and `--fixed F2,F4 --through F5` after a yes that fixed:
    +Then, with a `--leave <path>` for each path Step 0 set apart, an `--add <path>` for each untracked
    +one it kept, `--confirmed D2,D3` for the defaults the yes confirmed (`assumed.md`), and `--fixed
    +F2,F4 --through F5` after a yes that fixed:

     ```bash
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py ship <NNN>   # stamps and stages
    @@ -449,7 +453,7 @@ out: its tracked edits, the untracked files `--add` names, its folder (`entries.
     context docs it edited, and any `.sdlc/last-id` its `new` wrote (the counter, which reaches `main` this way). It prints each path it staged, and never commits. The
     commit message names `NNN-slug`, which is how the commit and its folder find each other.

    -If `ship` refuses over an undone item, one was missed: give it the disposition the human approved.
    +If `ship` refuses over an undone item or a ledger line, one was missed: give it the answer approved.
     If there isn't one, stop and ask; never tick it to get past the refusal. The same goes for the
     impact: set the one approved, never one picked to get past it. Two seeds sharing the `idea:`'s
     title, a left-out path already staged, or an untracked file neither flag names, is a refusal

### Call 48

Command:
    python3 - <<'EOF'
    p='skills/ship/SKILL.md'
    s=open(p).read()
    reps=[('''**Do not commit until the human says go.** Approval is per-invocation, never standing. Never `git
    push`, under any circumstances. The approval covers the assumed decisions as shown, the undone
    items' dispositions,''','''**Do not commit until the human says go.** Approval is per-invocation, never standing. Never
    `git push`, under any circumstances. The approval covers the assumed decisions as shown, the undone
    items' dispositions,'''),
    ('''one it kept, `--confirmed D2,D3` for the defaults the yes confirmed (`assumed.md`), and `--fixed
    F2,F4 --through F5` after a yes that fixed:''','''one it kept, `--confirmed D2,D3` for the defaults the yes confirmed (`assumed.md`), and
    `--fixed F2,F4 --through F5` after a yes that fixed:'''),
    ('''If `ship` refuses over an undone item or a ledger line, one was missed: give it the answer approved.''',
    '''If `ship` refuses over an undone item or a ledger line, one was missed: give it the disposition
    the human approved.''')]
    for a,b in reps:
        assert s.count(a)==1, a[:50]; s=s.replace(a,b,1)
    open(p,'w').write(s)
    EOF
    sed -n '/^If `ship` refuses over/,/^$/p' skills/ship/SKILL.md; wc -l skills/ship/SKILL.md
Exit: 0
Output:
    If `ship` refuses over an undone item or a ledger line, one was missed: give it the disposition
    the human approved.
    If there isn't one, stop and ask; never tick it to get past the refusal. The same goes for the
    impact: set the one approved, never one picked to get past it. Two seeds sharing the `idea:`'s
    title, a left-out path already staged, or an untracked file neither flag names, is a refusal
    before anything is written: say which and stop, and ask about an untracked file as Step 0 does.

         488 skills/ship/SKILL.md
    [This command modified 1 file you've previously read: skills/ship/SKILL.md. Call Read before editing.]

### Call 49

Command:
    python3 - <<'EOF'
    import textwrap
    p='skills/ship/SKILL.md'
    s=open(p).read()
    start="If `ship` refuses over an undone item or a ledger line"; end="as Step 0 does."
    i=s.index(start); j=s.index(end,i)+len(end)
    new=textwrap.fill(" ".join(s[i:j].split()),width=100,break_long_words=False,break_on_hyphens=False)
    print(new)
    s=s[:i]+new+s[j:]
    open(p,'w').write(s)
    p='tests/test_skills.py'
    t=open(p).read()
    old='''    245's `--shipping` marks every run's steps for the board, so it stays too: by 3 more."""
        lines = len(BY_ID["sdlc:ship"].read_text(encoding="utf-8").splitlines())
        assert lines <= 483, f"ship's SKILL.md is {lines} lines"'''
    new='''    245's `--shipping` marks every run's steps for the board, so it stays too: by 3 more. 254's
        pointers to `assumed.md` and `--confirmed` sit in the steps that read every branch: by 4."""
        lines = len(BY_ID["sdlc:ship"].read_text(encoding="utf-8").splitlines())
        assert lines <= 487, f"ship's SKILL.md is {lines} lines"'''
    assert old in t; t=t.replace(old,new,1); open(p,'w').write(t)
    EOF
    wc -l skills/ship/SKILL.md
Exit: 0
Output:
    If `ship` refuses over an undone item or a ledger line, one was missed: give it the disposition the
    human approved. If there isn't one, stop and ask; never tick it to get past the refusal. The same
    goes for the impact: set the one approved, never one picked to get past it. Two seeds sharing the
    `idea:`'s title, a left-out path already staged, or an untracked file neither flag names, is a
    refusal before anything is written: say which and stop, and ask about an untracked file as Step 0
    does.
         488 skills/ship/SKILL.md

### Call 50

Command:
    sed -i '' 's/sit in the steps that read every branch: by 4\./sit in the steps that read every branch: by 5./; s/assert lines <= 487, f"ship/assert lines <= 488, f"ship/' tests/test_skills.py && uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_preflight.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 36%]
    ........................................................................ [ 48%]
    ........................................................................ [ 60%]
    ........................................................................ [ 72%]
    ........................................................................ [ 85%]
    ........................................................................ [ 97%]
    ................                                                         [100%]
    592 passed in 12.99s
    [This command modified 1 file you've previously read: tests/test_skills.py. Call Read before editing.]

### Call 51

Command:
    sed -n 284,292p AGENTS.md
Exit: 0
Output:
    (`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
    settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's
    `yes, for the factory` and the hand gate. `factory.py` never imports `sdlc.py`, and `sdlc` only
    reads the files a run leaves in a change's folder, the base branch's `gate_jobs` and the gate slots'
    lock files, for the hand gate (`_hand_slot()`), and appends the hand gate's line to the
    factory's records ledger in the git common dir (`_vouch()`, its line `factory_records.py`'s copy,
    pinned), the one file core writes for the factory to read, the train's run lock, for the board
    (`train_run_held()`), autopilot's state and run lock in the git common dir (`AUTOPILOT_STATE`,
    `AUTOPILOT_RUN_LOCK`) and its run's report folder, `.sdlc/reports/autopilot/<id>/` (its costs,

### Call 52

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    s=open(p).read()
    old='''pinned), the one file core writes for the factory to read, the train's run lock, for the board'''
    new='''pinned), the one file core writes for the factory to read, and, at ship's yes alone, ticks a run's
    open defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and
    reads the train's run lock, for the board'''
    assert s.count(old)==1; s=s.replace(old,new,1); open(p,'w').write(s)

    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''beside ship's skill those parts call for, which ship reads and no others, and `untracked`, each
    untracked file outside the change's folder and `.sdlc/last-id`.'''
    new='''beside ship's skill those parts call for, which ship reads and no others, `untracked`, each
    untracked file outside the change's folder and `.sdlc/last-id`, and `decisions`, a factory run's
    open `decisions.md` lines: each assumed default with its alternatives, and each blocking line,
    which stops ship until the person answers it. A run that stopped before its approver can leave
    such a default, so ship shows each one, its question confirms each as shown (`--changed D<n>`
    for one the person changed), and `sdlc.py ship NNN --confirmed D2,D3` ticks the confirmed ones
    in the landing's own form, refusing while any default or blocking line is still open.'''
    assert s.count(old)==1; s=s.replace(old,new,1)
    old='''`preflight NNN --question` words ship's approval question from what its review decided
    (`--context`, `--nits`, and each issue on `closes:` once as `--closing N` or `--split N`), and
    refuses an issue left out. `preflight NNN --preview` prints what goes under the commit message in
    the question's dialog preview: each finding's id, rank and disposition, every path the diff touches,
    and the stamp line, cut past 40 lines.'''
    new='''`preflight NNN --question` words ship's approval question from what its review decided
    (`--context`, `--nits`, and each issue on `closes:` once as `--closing N` or `--split N`), and
    refuses an issue left out. `preflight NNN --preview` prints what goes under the commit message in
    the question's dialog preview: each finding's id, rank and disposition, each assumed decision as
    confirmed or changed (it takes `--changed` too), every path the diff touches, and the stamp line,
    cut past 40 lines.'''
    assert s.count(old)==1; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    git diff --stat
Exit: 0
Output:
     AGENTS.md                  |   4 +-
     docs/REFERENCE.md          |  14 +++-
     scripts/factory_records.py |  73 +++++++++++++++++-
     scripts/sdlc.py            | 171 ++++++++++++++++++++++++++++++++++++-----
     skills/ship/SKILL.md       |  39 +++++-----
     skills/ship/factory.md     |  13 ++--
     tests/test_modules.py      |  21 ++++++
     tests/test_preflight.py    | 184 ++++++++++++++++++++++++++++++++++++++++++++-
     tests/test_skills.py       |  43 +++++++++--
     9 files changed, 502 insertions(+), 60 deletions(-)

### Call 53

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (102 > 100)
       --> tests/test_ship_ledger.py:115:101
        |
    113 |     text = (folder / "decisions.md").read_text(encoding="utf-8")
    114 |     text = text.replace("- [ ] D3 (code, default): Drop the badge on a shipped card?   ",
    115 |                         "- [x] D3 (code, default): Drop the badge on a shipped card? → decided: keep")
        |                                                                                                     ^^
    116 |     text = text.replace(BLOCKING, BLOCKING.replace("[ ]", "[x]").rstrip() + " → decided: 30\n")
    117 |     (folder / "decisions.md").write_text(text, encoding="utf-8", newline="\n")
        |

    Found 1 error.

### Call 54

Command:
    python3 - <<'EOF'
    p='tests/test_ship_ledger.py'
    s=open(p).read()
    old='''    text = text.replace("- [ ] D3 (code, default): Drop the badge on a shipped card?   ",
                            "- [x] D3 (code, default): Drop the badge on a shipped card? → decided: keep")'''
    new='''    old = "- [ ] D3 (code, default): Drop the badge on a shipped card?   "
        text = text.replace(old, old.rstrip().replace("[ ]", "[x]") + " → decided: keep")'''
    assert old in s; s=s.replace(old,new,1); open(p,'w').write(s)
    EOF
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
       |

    2 files would be reformatted, 127 files already formatted
    [This command modified 1 file you've previously read: tests/test_ship_ledger.py. Call Read before editing.]

### Call 55

Command:
    uv run --group dev ruff format scripts tests 2>&1 | tail -1 && git diff --stat && uv run --group dev ruff format --check scripts tests 2>&1 | tail -1
Exit: 0
Output:
    2 files reformatted, 127 files left unchanged
     AGENTS.md                  |   4 +-
     docs/REFERENCE.md          |  14 +++-
     scripts/factory_records.py |  73 +++++++++++++++++-
     scripts/sdlc.py            | 177 ++++++++++++++++++++++++++++++++++++++-----
     skills/ship/SKILL.md       |  39 +++++-----
     skills/ship/factory.md     |  13 ++--
     tests/test_modules.py      |  21 ++++++
     tests/test_preflight.py    | 184 ++++++++++++++++++++++++++++++++++++++++++++-
     tests/test_skills.py       |  43 +++++++++--
     9 files changed, 508 insertions(+), 60 deletions(-)
    129 files already formatted
    [This command modified 2 files you've previously read: tests/test_ship_ledger.py, scripts/sdlc.py. Call Read before editing.]

### Call 56

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 254
Exit: 0
Output:
    254-stopped-run-assumed-decisions: waiting for a gate slot (1 of 1 in use)
    Command did not complete within its 600s timeout and was moved to the background (ID: bhbw80nc2). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-254-stopped-run-assumed-decision

### Call 57

Command:
    uv run --group dev pytest -q tests/test_ship_ledger.py tests/test_preflight.py tests/test_modules.py tests/test_skills.py tests/test_findings.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 29%]
    ........................................................................ [ 39%]
    ........................................................................ [ 49%]
    ........................................................................ [ 59%]
    ........................................................................ [ 69%]
    ........................................................................ [ 79%]
    ........................................................................ [ 89%]
    ........................................................................ [ 99%]
    ......                                                                   [100%]
    726 passed in 23.16s

### Call 58

Command:
    cat >> .sdlc/work/254-stopped-run-assumed-decisions/plan.md <<'EOF'

    ## As built

    - `open_ledger()`'s items carry `line` beside R1's keys, and `confirmed_defaults()` is a second
      reader, both in `factory_records.py` and in `RECORD_NAMES`; `sub_lines` is pinned by its own
      test (`test_sub_lines_is_the_factorys`), the regexes by `test_every_shared_name_is_the_factorys`.
    - `preflight --preview --changed` refuses an id that isn't an open default, as `--question` does
      (R5's rule, applied to both outputs so neither shows a change the other refuses).
    - `cmd_ship()`'s ledger refusals sit after the undone-items one (`_ledger_refusal()`); the tick
      (`_tick_confirmed()`) runs after `stamp_shipped`'s own refusal, just before the intent is
      written, and keeps each line's ending and every other byte.
    - R7–R8's tests live in a new `tests/test_ship_ledger.py`, which reads `landing.py`'s tick
      expression from its source and evaluates it with `factory.py`'s constants to compare.
    - `skills/ship/SKILL.md` is 488 lines: its budget in `test_ship_s_skill_stays_under_its_budget`
      rose by 5, for the pointers to `assumed.md` and `--confirmed` in Steps 0, 4, 5 and 6.
    - Docs: AGENTS.md (*The factory*: ship's tick) and REFERENCE.md (preflight's `decisions`,
      `--changed`, ship's `--confirmed`).
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 59

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-254-stopped-run-assumed-decisions/2cbc29ab-45ba-4c2e-9e8d-deae926f00a4/tasks/bhbw80nc2.output; for i in $(seq 55); do grep -qE "passed|failed|error|Exit|GATE|PASS|FAIL" "$f" && break; sleep 10; done; tail -15 "$f"
Exit: 0
Output:
    254-stopped-run-assumed-decisions: waiting for a gate slot (1 of 1 in use)

### Call 60

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-254-stopped-run-assumed-decisions/2cbc29ab-45ba-4c2e-9e8d-deae926f00a4/tasks/bhbw80nc2.output; ls -la "$f"; pgrep -fl "factory.py check 254" | head
Exit: 0
Output:
    -rw-r--r--@ 1 <term>  wheel  75  4 Dec 16:21 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-254-stopped-run-assumed-decisions/2cbc29ab-45ba-4c2e-9e8d-deae926f00a4/tasks/bhbw80nc2.output
    13767 /bin/zsh -c source <home>/.claude/shell-snapshots/snapshot-zsh-1796371390343-3beluc.sh 2>/dev/null || true && \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_QUOTES NO_EQUALS 2>/dev
    13778 uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 254
    13799 <home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin/python <path-to-clone>/plugins/factory/scripts/factory.py check 254

### Call 61

Command:
    kill 13799 13778 13767 2>/dev/null; cd <path-to-clone>/.claude/worktrees/254-stopped-run-assumed-decisions && uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 24%]
    ........................................................................ [ 49%]
    ........................................................................ [ 73%]
    ......................................................................s. [ 98%]
    .....                                                                    [100%]
    292 passed, 1 skipped in 529.45s (0:08:49)

### Call 62

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M scripts/factory_records.py
     M scripts/sdlc.py
     M skills/ship/SKILL.md
     M skills/ship/factory.md
     M tests/test_modules.py
     M tests/test_preflight.py
     M tests/test_skills.py
    ?? .sdlc/work/254-stopped-run-assumed-decisions/
    ?? skills/ship/assumed.md
    ?? tests/test_ship_ledger.py
    ada30d5 File 2026-12-04-31

## Run 2

Session: 2cbc29ab-45ba-4c2e-9e8d-deae926f00a4
Task: mend

### Call 1

Command:
    uv run --group dev ruff check scripts tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 2

Command:
    uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    129 files already formatted

### Call 3

Command:
    uv run --group dev pytest -q tests/test_ship_ledger.py tests/test_preflight.py tests/test_modules.py tests/test_skills.py tests/test_findings.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 29%]
    ........................................................................ [ 39%]
    ........................................................................ [ 49%]
    ........................................................................ [ 59%]
    ........................................................................ [ 69%]
    ........................................................................ [ 79%]
    ........................................................................ [ 89%]
    ........................................................................ [ 99%]
    ......                                                                   [100%]
    726 passed in 45.13s

## Run 3

Session: 2cbc29ab-45ba-4c2e-9e8d-deae926f00a4
Task: fix

### Call 1

Command:
    cat .sdlc/work/254-stopped-run-assumed-decisions/build/round-1.gate.md
Exit: 0
Output:
        E         test_preflight.py: test_preview_refuses_question_only_flags_but_changed: monkeypatch
        E       assert ['test_prefli... monkeypatch'] == []
        E
        E         Left contains one more item: 'test_preflight.py: test_preview_refuses_question_only_flags_but_changed: monkeypatch'
        E         Use -v to get more diff

        tests/test_suite_shape.py:55: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_archive.py::test_close_times_a_factory_change_from_its_run_files
        FAILED tests/test_archive.py::test_a_factory_change_with_no_landing_row_lands_at_its_tip
        FAILED tests/test_archive.py::test_a_factory_change_from_before_the_times_reads_its_sessions
        FAILED tests/test_archive.py::test_close_records_rework_and_the_happy_path_from_the_factorys_files
        FAILED tests/test_archive.py::test_measuring_reads_each_transcript_once - Ass...
        FAILED tests/test_archive.py::test_what_the_verifier_dropped_is_counted_on_each_reviewer
        FAILED tests/test_archive.py::test_the_diffs_size_is_the_same_after_the_merge
        FAILED tests/test_archive.py::test_close_writes_the_spec_line - AssertionErro...
        FAILED tests/test_archive.py::test_a_spec_line_that_fails_never_stops_close
        FAILED tests/test_registry.py::test_each_command_sits_beside_its_handler[sdlc]
        FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
        11 failed, 4430 passed, 30 skipped in 322.44s (0:05:22)

### Call 2

Command:
    grep -n "def _ship_all" -A14 tests/test_archive.py; grep -n "assume b\|\- \[ \] D" tests/test_archive.py | head
Exit: 0
Output:
    85:def _ship_all(root: Path, ident: str) -> int:
    86-    """`sdlc.cmd_ship()` with every untracked file outside the change's folder named by `--add`
    87-    (246): these tests are about close, and each such file is the change's own."""
    88-    folder = sdlc._one_change(root, ident)
    89-    tree = Path(sdlc._git(folder, "rev-parse", "--show-toplevel"))
    90-    return sdlc.cmd_ship(root, ident, add=sdlc._own_untracked(tree, folder)[1])
    91-
    92-
    93-def _shipped(
    94-    root: Path, slug: str = "thing", extra: dict[str, str] | None = None, origin: str = ""
    95-) -> str:
    96-    """A change opened, written, shipped and committed in its worktree, as close finds it; its
    97-    name. Its folder on main, once landed, is `root / ".sdlc" / "work" / name`. `origin` is its
    98-    intent's `origin:` line."""
    99-    folder = _open(root, slug)
    769:    "- [ ] D2 (code round 1, default): assume b\n",

### Call 3

Command:
    sed -n 740,800p tests/test_archive.py; grep -n "LEDGER\b\|FACTORY_FILES\|decisions.md" tests/test_archive.py | head -30
Exit: 0
Output:
    def test_close_records_rework_and_the_happy_path_from_the_factorys_files(
        tmp_path, gh, capsys, monkeypatch
    ) -> None:
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        root = _repo(tmp_path)
        name = _factory_shipped(root)
        assert sdlc.closing._change_diff(root, name) == 10, "before the merge"
        code, out = _close(root, capsys, "001")
        assert code == 0, out
    763:FACTORY_FILES = {
    768:    "decisions.md": "# Decisions\n\n- [x] D1 (builder round 1, blocking): which? → decided: a\n"
    773:def _factory_shipped(root: Path, files: dict[str, str] = FACTORY_FILES) -> str:
    823:    files = {**FACTORY_FILES, "runs/builder.sessions": "sess-b\n", "runs/costs.jsonl": costs}
    855:    name = _factory_shipped(root, {**FACTORY_FILES, "reviews/round-1/verified.md": verified})
    2445:    files = {**FACTORY_FILES, "runs/costs.jsonl": COSTS, "runs/land-times.jsonl": LAND_TIMES}
    2477:    files = {**FACTORY_FILES, "runs/costs.jsonl": COSTS}
    2514:    files = {**FACTORY_FILES, "runs/builder.sessions": "sess-b\n",
    2875:        **FACTORY_FILES,
    2910:    name = _tier2_shipped(root, FACTORY_FILES)

### Call 4

Command:
    grep -n "open\b\|open=\|assumed\|confirmed" tests/test_archive.py | sed -n 1,40p | grep -iv "_open(" ; grep -n "def _tier2_shipped" -A25 tests/test_archive.py | grep -n "_ship_all\|cmd_ship"
Exit: 0
Output:
    164:    """And says so: `opened` as the last word reads as if the issue were still open."""
    183:    assert f"{issue['url']} is still open: close it by hand (boom)" in out.err
    234:    # Archived but open: GitHub closes it when the Close commit reaches the default branch.
    805:                              "blocking": 1, "defaults": 1, "defaults_open": 1,
    950:    archived, and the Close commit names no issue to close, since there is none left open."""
    1372:# ---------------------------------------------------------------- the issue while it is open
    1757:        "001-thing no longer takes this issue on; it is open for triage again."
    14:2861-    assert _ship_all(root, folder.name.split("-")[0]) == 0

### Call 5

Command:
    sed -n 798,812p tests/test_archive.py; grep -n "defaults_open" scripts/*.py | head
Exit: 0
Output:
        assert sdlc.closing._change_diff(root, name) == 10, "before the merge"
        code, out = _close(root, capsys, "001")
        assert code == 0, out
        body = _git(root, "log", "-1", "--format=%B", "main")
        back = sdlc.metrics.parse_trailers(body)
        assert back["mode"] == "factory"
        assert back["rework"] == {"final": 10, "rounds": 2, "changes": 1, "escalate": 0,
                                  "blocking": 1, "defaults": 1, "defaults_open": 1,
                                  "defaults_settled": 0}  # fmt: skip
        assert back["reviews"] == {"code": {"changes": 1, "requests": 2},
                                   "test": {"changes": 0, "requests": 0}}  # fmt: skip
        assert back["happy"]["build"] == "unknown", "no transcripts: never guessed"
        assert "/" not in "\n".join(ln for ln in body.splitlines() if ln.startswith("Sdlc-"))


    scripts/factory_records.py:839:        "defaults_open": sum(1 for e in defaults if e.group(1) == " "),
    scripts/metrics.py:40:line), `defaults_open=` (those still unticked) and `defaults_settled=` (those the approver
    scripts/metrics.py:1535:                "defaults_open": factory["defaults_open"],

### Call 6

Command:
    grep -rln "defaults_open" tests/
Exit: 0
Output:
    tests/test_metrics.py
    tests/test_archive.py
    tests/test_factory_decisions.py

### Call 7

Command:
    python3 - <<'EOF'
    p='tests/test_archive.py'
    s=open(p).read()
    old='''    """`sdlc.cmd_ship()` with every untracked file outside the change's folder named by `--add`
        (246): these tests are about close, and each such file is the change's own."""
        folder = sdlc._one_change(root, ident)
        tree = Path(sdlc._git(folder, "rev-parse", "--show-toplevel"))
        return sdlc.cmd_ship(root, ident, add=sdlc._own_untracked(tree, folder)[1])'''
    new='''    """`sdlc.cmd_ship()` with every untracked file outside the change's folder named by `--add`
        (246), and a factory run's open defaults confirmed as ship's yes confirms them (254): these
        tests are about close, and each such file is the change's own."""
        folder = sdlc._one_change(root, ident)
        tree = Path(sdlc._git(folder, "rev-parse", "--show-toplevel"))
        confirmed = [d["id"] for d in sdlc.factory_records.open_ledger(folder)["assumed"]]
        return sdlc.cmd_ship(
            root, ident, add=sdlc._own_untracked(tree, folder)[1], confirmed=confirmed
        )'''
    assert old in s; s=s.replace(old,new,1)
    old='''                              "blocking": 1, "defaults": 1, "defaults_open": 1,'''
    new='''                              "blocking": 1, "defaults": 1, "defaults_open": 0,'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)

    p='tests/test_preflight.py'
    s=open(p).read()
    old='def test_preview_refuses_question_only_flags_but_changed(change, capsys, monkeypatch) -> None:'
    assert old in s
    s=s.replace(old,'def test_preview_refuses_question_only_flags_but_changed(change, capsys) -> None:',1)
    open(p,'w').write(s)

    # Move the two helpers above cmd_ship so the ship adapter sits right after its handler.
    p='scripts/sdlc.py'
    s=open(p).read()
    a=s.index('def _ledger_refusal(')
    b=s.index('@command(\n    "ship",')
    helpers=s[a:b]
    s=s[:a]+s[b:]
    c=s.index('def cmd_ship(\n')
    s=s[:c]+helpers+s[c:]
    open(p,'w').write(s)
    EOF
    grep -n "^def _ledger_refusal\|^def _tick_confirmed\|^def cmd_ship(\|^def cli_ship" scripts/sdlc.py
Exit: 0
Output:
    4294:def _ledger_refusal(path: Path, ledger: dict, confirmed: list[str]) -> bool:
    4330:def _tick_confirmed(path: Path, ledger: dict, confirmed: list[str]) -> None:
    4347:def cmd_ship(
    4628:def cli_ship(root: Path, home: Path, args) -> int:

### Call 8

Command:
    uv run --group dev pytest -q -n 4 tests/test_archive.py tests/test_registry.py tests/test_suite_shape.py tests/test_ship_ledger.py tests/test_preflight.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 24%]
    ........................................................................ [ 49%]
    ........................................................................ [ 73%]
    ........................................................................ [ 98%]
    .....                                                                    [100%]
    293 passed in 61.46s (0:01:01)

### Call 9

Command:
    uv run --group dev ruff check scripts tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 10

Command:
    uv run --group dev ruff format --check scripts tests
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    unformatted: File would be reformatted
      --> tests/test_archive.py:92:26
       |
    91 |     confirmed = [d["id"] for d in sdlc.factory_records.open_ledger(folder)["assumed"]]
       -     return sdlc.cmd_ship(
       -         root, ident, add=sdlc._own_untracked(tree, folder)[1], confirmed=confirmed
       -     )
    92 +     return sdlc.cmd_ship(root, ident, add=sdlc._own_untracked(tree, folder)[1], confirmed=confirmed)
    93 |
       |

    1 file would be reformatted, 128 files already formatted

### Call 11

Command:
    uv run --group dev ruff format tests/test_archive.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted

### Call 12

Command:
    uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    129 files already formatted

### Call 13

Command:
    uv run --group dev pytest -q -n 4 tests/test_archive.py tests/test_registry.py tests/test_suite_shape.py tests/test_ship_ledger.py tests/test_preflight.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 24%]
    ........................................................................ [ 49%]
    ........................................................................ [ 73%]
    ........................................................................ [ 98%]
    .....                                                                    [100%]
    293 passed in 41.08s

