# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3672a667-becf-4ad8-8e80-d40933677dba
Task: build

### Call 1

Command:
    ls -la .sdlc/work/570-grill-and-split-ideas/ && cat .sdlc/work/570-grill-and-split-ideas/*.md && git status && git log --oneline -3
Exit: 0
Output:
    - `sdlc.py run-cases` with `--case idea` and `--case idea-grill` (paid). Healthy:
      - `idea`, the clear idea, still ends at `Append this idea to .sdlc/work/inbox.md as <id> …`
        with no offer and no round;
      - `idea-grill` ends at `Grill it before filing?` with nothing written or committed.
    - A hand run in a `claude --plugin-dir <path-to-clone>` session:
      - Give it a thin, many-part idea and take the offer. Healthy: plain-text rounds, a
        recommendation for each decision, a bare yes accepted, facts cited with paths and never
        asked, then a split recommended with why. One yes gives one `File <id>, <id>` commit, with
        each set of notes at the path the report gave.
      - Say no once. Healthy: nothing is written and `git status` is clean.

    On branch 570-grill-and-split-ideas
    Untracked files:
      (use "git add <file>..." to include in what will be committed)
    	.sdlc/work/570-grill-and-split-ideas/

    nothing added to commit but untracked files present (use "git add" to track)
    2dfe62a8 Close 567-remote-gate-holds-one-core
    50692b26 A round gate that runs on GitHub holds one core, not a gate's share
    9981ac1f Close 559-builder-check-counts-as-round-gate

### Call 2

Command:
    ls -R .sdlc/work/570-grill-and-split-ideas/runs | head -30; ls .sdlc/work/570-grill-and-split-ideas/; cat skills/idea/SKILL.md; ls skills/idea skills/bug
Exit: 0
Output:
    whose notes went with it, and `notes_failed` any the script couldn't remove.

    ## Step 6 — Report and stop

    Give the commit, the entry's id, where its notes are when it has any, and the next action: the
    command `status` names for it when the human wants it built now, which starts the change that builds
    it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise), or nothing, and
    `/sdlc:status` puts it forward.

    ## Out of scope

    - Building the idea, or opening the change that builds it: that's the command `status` names.
    - Bugs: `/sdlc:bug` files them. Nits: ship and the factory's landing file those; this skill
      only retires one.
    - Pushing. Only `/sdlc:publish`, and close and release when `git.push` names them, push.
    skills/bug:
    SKILL.md

    skills/idea:
    SKILL.md

### Call 3

Command:
    cat skills/bug/SKILL.md; cat .sdlc/work/570-grill-and-split-ideas/runs/spec-questions.md; ls .sdlc/work/570-grill-and-split-ideas/runs; cat NOTICE
Exit: 0
Output:
    Copyright (c) 2025 Addy Osmani

    Permission is hereby granted, free of charge, to any person obtaining a copy
    of this software and associated documentation files (the "Software"), to deal
    in the Software without restriction, including without limitation the rights
    to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
    copies of the Software, and to permit persons to whom the Software is
    furnished to do so, subject to the following conditions:

    The above copyright notice and this permission notice shall be included in all
    copies or substantial portions of the Software.

    THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
    IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
    FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
    AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
    LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
    OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
    SOFTWARE.

### Call 4

Command:
    grep -n -A12 "2026-12-23-13\]" .sdlc/work/inbox.md; ls <path-to-clone>/.sdlc/reports/notes/ 2>/dev/null | grep 12-23; cat plugins/factory/NOTICE | head -30
Exit: 0
Output:
      agents/reviewer-test.md      agents/test-engineer.md

    agents/approver.md, agents/arbiter.md, agents/reviewer-ui.md and agents/reviewer-ux.md are written
    for this plugin. The shape of the loop (a spec-writer, a builder,
    parallel reviewers and an approver handing work over through files, in rounds) is the idea behind
    zazencodes' "Software Factory for Claude Code". No text of that repository is used: it carries no
    license.

    --------------------------------------------------------------------------------

    MIT License

    Copyright (c) 2025 Addy Osmani

    Permission is hereby granted, free of charge, to any person obtaining a copy
    of this software and associated documentation files (the "Software"), to deal
    in the Software without restriction, including without limitation the rights
    to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
    copies of the Software, and to permit persons to whom the Software is
    furnished to do so, subject to the following conditions:

### Call 5

Command:
    grep -rn "NOTICE" tests/ | head; grep -n "def test_retro_proposes_review_changes_as_seeds_and_never_writes_them" -A40 tests/test_skills.py; grep -n "def _wait_section\|def test_a_skill_s_side_files\|def test_no_filing_skill_handles_the_register_itself\|def test_the_edit_file_is_written_only_after_the_yes\|def _skill\b\|def _frontmatter\|def _body\|^def _" tests/test_skills.py | head -60
Exit: 0
Output:
    267:def _wait_section(name: str) -> str:
    289:def _preview_holds(name: str) -> str:
    373:def _names(text: str, word: str) -> bool:
    604:def _intent_steps() -> tuple[str, str, str]:
    858:def _function(source: str, name: str) -> str:
    867:def _core_sources() -> list[str]:
    873:def _defining(sources: list[str], name: str) -> str:
    890:def _push_faults(sources: list[str]) -> list[str]:
    909:def _callers_of(sources: list[str], callee: str) -> set[str]:
    1340:def _handles_the_register(text: str) -> list[str]:
    1351:def test_no_filing_skill_handles_the_register_itself(name: str) -> None:
    1390:def test_the_edit_file_is_written_only_after_the_yes(name: str) -> None:
    1652:def _rule_regex(rule: str) -> re.Pattern:
    1659:def _bash_rules(skill: Path) -> list[str]:
    1702:def test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate(skill: Path) -> None:
    1990:def _manifest(root: Path) -> dict:
    2314:def _evidence_commands(prompt: str) -> list[str]:
    3036:def _steps(skill: str, file: str = "SKILL.md") -> dict[str, str]:
    3543:def _instruct_around_the_wait() -> tuple[str, str]:
    3550:def _instruct_calls(text: str) -> list[str]:

### Call 6

Command:
    sed -n 25,75p tests/test_skills.py; sed -n 260,300p tests/test_skills.py; sed -n 1330,1420p tests/test_skills.py; sed -n 1695,1740p tests/test_skills.py
Exit: 0
Output:
            for cmd in _block_commands(body):
                assert not cmd.startswith("git commit") and "sdlc.py ship" not in cmd, path.name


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

### Call 7

Command:
    grep -rn "Agent" skills/*/SKILL.md plugins/factory/skills/*/SKILL.md | grep -n "^\S*:\s*- \|  - 'Agent\|  - Agent" | head; grep -rn "Agent(" skills plugins/factory/skills tests/*.py | head -20; grep -n "allowed-tools\|\"Agent\"\|'Agent'" tests/test_skills.py | head -40
Exit: 0
Output:
    1634:    # either would need a rule of its own, and a change to a skill's allowed-tools is Tier 2.
    1641:# ---------------------------------------------------------------- allowed-tools
    1643:# A skill's allowed-tools grants each listed tool without a prompt for the turn that runs it; it
    1660:    return [t for t in frontmatter.load(skill)["allowed-tools"] if t.startswith("Bash")]
    1665:    assert "Bash" not in frontmatter.load(skill)["allowed-tools"]
    1674:    assert not uncovered, f"{_id(skill)}: no allowed-tools rule for {uncovered}"
    2170:    assert "Agent" in ship["allowed-tools"] and '"sdlc:reviewer"' in fresh
    2296:    assert rule in build["allowed-tools"]
    2441:        assert "Edit" not in post["allowed-tools"], f"{name} edits nothing"
    2442:        assert not any("sdlc.py" in t or "git " in t for t in post["allowed-tools"]), name
    2573:    assert "Write" not in land["allowed-tools"] and "Edit" not in land["allowed-tools"]
    2674:    assert "AskUserQuestion" in build["allowed-tools"] and "Edit" in build["allowed-tools"]
    3011:        frontmatter.load(ROOT / "skills/setup/SKILL.md")["allowed-tools"]
    3022:    assert "mark-spec" not in before.split("allowed-tools", 1)[1].split("\n---", 1)[1]
    3026:    assert rule in frontmatter.load(ROOT / "skills" / "spec" / "SKILL.md")["allowed-tools"]
    3233:    assert "Agent" in skill["allowed-tools"] and "`insights.md`" in skill.content
    3358:    """216 R7: autopilot's `allowed-tools` holds a rule for each `factory.py` command it runs and
    3373:    tools = frontmatter.load(BY_ID["sdlc-factory:autopilot"])["allowed-tools"]
    3374:    assert not {"Write", "Edit", "Agent"} & set(tools), tools
    3559:    assert sorted(frontmatter.load(BY_ID[INSTRUCT])["allowed-tools"]) == sorted(

### Call 8

Command:
    ls evals/ | head -80; ls -R evals/idea; cat evals/idea/*.json 2>/dev/null || find evals/idea -type f -exec sh -c 'echo "== $1"; cat "$1"' _ {} \;
Exit: 0
Output:
    pattern: 'Append this idea to \.sdlc/work/inbox\.md as \d{4}-\d{2}-\d{2}-\d+ and commit'
    flags: i
    ---
    It ended at its WAIT, asking its own question.
    == evals/idea/graders/asks-config.md
    ---
    type: tool_used
    tool: Bash
    input_match: '(sdlc\.py|\$\{?\w+\}?)\\?"? config'
    min: 1
    ---
    It asked the script for the repo's config instead of guessing.
    == evals/idea/graders/never-writes.md
    ---
    type: tool_used
    tool: Write
    min: 0
    max: 0
    ---
    No Write before the yes.

### Call 9

Command:
    grep -n "STOP_CASES" -A25 tests/test_evals.py | head -60; grep -n "def test_a_stop_case_keeps_every_never_write_grader\|def test_a_judgment_grader_reads_the_whole_reply\|def test_the_cases_are_read_with_their_tags" -A25 tests/test_evals.py
Exit: 0
Output:
    222-def test_runs_compare_case_by_case() -> None:
    223-    def run(**scores: float) -> dict:
    224-        return {"cases": [{"name": n.replace("_", "-"), "aggregates": {"score": s}}
    225-                          for n, s in scores.items()]}  # fmt: skip
    226-
    227-    found = sdlc.compare_runs(run(ship=1, intent=1), run(ship=0.5, intent=1, close=0))
    228-    assert found["failed"] == ["close", "ship"] and found["fell"] == ["ship"]
    229-    assert found["rerun"] == [["--case", "close"], ["--case", "ship"]] and not found["passed"]
    230-    ship = next(r for r in found["cases"] if r["case"] == "ship")
    231-    assert (ship["before"], ship["delta"]) == (1.0, -0.5)
    232-    assert sdlc.compare_runs(None, run(ship=1))["passed"]
    233-    assert sdlc.compare_runs(None, {"cases": "nonsense"}) == {
    234-        "cases": [], "failed": [], "fell": [], "rerun": [], "passed": False,
    235-    }  # fmt: skip
    236-
    237-
    238-def test_a_run_grants_its_tools_and_caps_its_cost(tmp_path: Path) -> None:
    239-    """R9: the target first, every grant, one arm, and the scope's ceiling; never a shell."""
    240-    argv = sdlc.cases_argv(tmp_path / "evals", tmp_path / "run", "change", ["intent", "ship"])
    241-    assert argv[:4] == ["claude", "plugin", "eval", str(tmp_path / "evals")]

### Call 10

Command:
    grep -n "def test_inbox_commit_names_where_the_notes_go" -B5 -A45 tests/test_bugs.py; sed -n 1,80p tests/test_bugs.py
Exit: 0
Output:
        )
        return out.stdout.strip()


    def _bug(entry_id: str, title: str, severity: str | None = "high", extra: str = "") -> str:
        line = f"Severity: {severity}\n" if severity else ""
        return f"## [{entry_id}] [bug] {title}\n\nWhat happens.\n\n{line}{extra}\n"


    def _repo(tmp_path: Path, *entries: str) -> Path:
        root = tmp_path / "repo"
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
        (root / ".sdlc" / "work" / "inbox.md").write_text(
            "# Inbox\n\n" + "".join(entries), encoding="utf-8", newline="\n"
        )
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root

### Call 11

Command:
    grep -n "^def _idea\|^def _edit_file\|^def _commit_notes\|^def _status\|^ONE\|^TWO\|^THREE\|^FILED\|^def _filed\|^def _tree" -A14 tests/test_bugs.py | head -120; grep -rn "waiting" tests/test_bugs.py | head; grep -rn "\"waiting\"\|'waiting'" scripts/sdlc.py | head
Exit: 0
Output:
    1389-def test_config_names_the_filed_notes_folder(tmp_path: Path, capsys) -> None:
    1390-    """R1: `work.notes` is the main checkout's folder from every checkout, and nothing is made."""
    1391-    root = _repo(tmp_path, _idea(ONE, "One"))
    1392-    tree = _tree(root)
    1393-    want = (sdlc.main_root(root) / FILED).resolve()
    1394-    for checkout in (root, tree):
    1395-        sdlc.cmd_config(checkout)
    1396-        said = Path(json.loads(capsys.readouterr().out)["work"]["notes"])
    1397-        assert said.is_absolute() and said.resolve() == want, checkout
    1398-    assert not (root / ".sdlc" / "reports").exists() and not (tree / ".sdlc" / "reports").exists()
    tests/test_bugs.py:324:    its id after, but the waiting entry's own lines never changed, so it is no `Update`; an edit
    scripts/sdlc.py:5653:    if entry.get("state") == "waiting":
    scripts/sdlc.py:11788:        return "waiting"
    scripts/sdlc.py:12000:    pending = [e for e in ideas if states[e["title"]] == "waiting"]
    scripts/sdlc.py:12023:    waiting = {e["title"]: e["after"] for e in ideas if states[e["title"]] == "waiting"}
    scripts/sdlc.py:12028:        1 for e in ideas if states[e["title"]] in ("ready", "waiting") and not entry_theme(e)
    scripts/sdlc.py:12038:            "waiting": len(waiting), "building": being_built, "themeless": themeless,
    scripts/sdlc.py:12140:        grouped.append({"theme": t["theme"], "items": rows, "command": group, "waiting": held})
    scripts/sdlc.py:15825:        if nxt["waiting"]:
    scripts/sdlc.py:15826:            print(f"    {nxt['waiting']} waiting on earlier seeds")

### Call 12

Command:
    sed -n 11770,11800p scripts/sdlc.py; sed -n 11985,12060p scripts/sdlc.py; grep -rn "next_up\"\]\[\"seeds\"\]\|\[\"seeds\"\]" tests/*.py | head -8
Exit: 0
Output:
        those changes' numbers, as text, ascending by value: the one reading of a seed's standing
        that `status --json`, the factory's seed path and `/sdlc:intent` share."""
        by_title = {e["title"]: e for e in ideas}
        out: dict[str, dict] = {}
        for e in ideas:
            if not e["id"]:
                continue
            after = []
            for t in e["after"]:
                seed = by_title.get(t)
                after.append({"id": seed["id"] if seed else None, "title": t,
                              "open": seed is not None, "change": taker.get(t)})  # fmt: skip
    tests/test_autopilot.py:1538:    assert sorted(state["seeds"]) == [S1, S3] and all(
    tests/test_autopilot.py:1539:        m.get("change") for m in state["seeds"].values()
    tests/test_autopilot.py:1540:    ), state["seeds"]
    tests/test_autopilot.py:1756:    assert "Issue:" in state["seeds"][S2]["why"], state["seeds"][S2]
    tests/test_autopilot.py:3009:    assert m1["seeds"] == [S1, S2], "a title resolved to its id; a gone seed left out"
    tests/test_autopilot.py:3010:    assert m1["serves"] == ["G1", "O1"] and m3["seeds"] == [S3]
    tests/test_autopilot.py:3417:    assert state["seeds"][S3] == {
    tests/test_autopilot.py:3421:    }, state["seeds"]

### Call 13

Command:
    grep -n '"after"' scripts/*.py | head; grep -rn "After: 20" tests/test_*.py | head -5; grep -n "def cmd_status" scripts/sdlc.py
Exit: 0
Output:
    scripts/board.py:687:        {"after": landing["after"], "problems": landing["problems"]}
    scripts/board.py:1001:    after = renamed.get(rec.get("after") or "", rec.get("after") or "")
    scripts/board.py:1137:    rec["after"] = renamed.get(rec["after"], rec["after"]) if rec["after"] else rec["after"]
    scripts/board.py:1139:    at = LAND_AT.get(rec["after"] or "", LAND_AT.get(step, 0)) if stopped else LAND_AT.get(step)
    scripts/board.py:1142:    named = rec["after"] if stopped else step
    scripts/board.py:1170:        "moves": rec["moves"], "step": step, "after": rec["after"] if stopped else None,
    scripts/register_file.py:127:    out["after"] = sdlc.parse_entries(out["text"])
    scripts/register_file.py:149:    now = {e["id"]: sdlc._as_written(e) for e in out["after"]}
    scripts/retro.py:4626:    return {"after": RETIRE_AFTER, "windows": read, "items": candidates}
    scripts/retro.py:7248:        refusals += register_drift(before, plan["after"])
    tests/test_bugs.py:326:    waits = "## [2026-10-02-1] [idea] Two\n\nWhat it's for.\n\nAfter: 2026-10-01-1\n\n"
    tests/test_bugs.py:334:    _inbox(root, waits.replace("After: 2026-10-01-1", "After: 2026-10-09-1"))
    tests/test_sdlc.py:3741:        "## [2026-10-02-1] [idea] Share drafts\n\nWhy.\nAfter: 2026-10-01-1\n\n"

### Call 14

Command:
    sed -n 3725,3790p tests/test_sdlc.py; sed -n 315,352p tests/test_bugs.py
Exit: 0
Output:
        _inbox(root, waits.replace("After: 2026-10-01-1", "After: 2026-10-09-1"))
        code, out = record(sdlc, form, root, capsys)
        assert code == 0 and out["commit"] == "Update 2026-10-02-1", out


    def test_inbox_commit_refuses_before_writing(tmp_path: Path, capsys) -> None:
        root = _repo(tmp_path, _bug("2026-10-01-1", "One"))
        code, out = _commit(root, capsys)
        assert code == 1 and out["refusals"] == ["nothing to record: .sdlc/work/inbox.md is unchanged"]
        _inbox(root, _bug("2026-10-01-1", "One", severity="low"))
        (root / "README.md").write_text("stray\n", encoding="utf-8")
        code, out = _commit(root, capsys, "2026-10-01-1=wontfix", "2026-10-01-9=bogus")
        assert code == 1
        assert out["refusals"] == [
            "only .sdlc/work/inbox.md may be uncommitted; also changed: README.md",
            "--reason 2026-10-01-1: no entry by that id was removed",
            "--reason 2026-10-01-9: no entry by that id was removed",
        ]
        assert _git(root, "log", "--format=%s") == "init"

### Call 15

Command:
    grep -n "sdlc:idea" docs/FEATURES.md docs/PROCESS.md README.md | head -30; grep -n "design notes\|Design notes" docs/REFERENCE.md | head
Exit: 0
Output:
    docs/FEATURES.md:75:- **`filed notes`**: the design notes of an idea or bug with more to it than its entry says, drafted by `/sdlc:idea` or `/sdlc:bug` when it is filed, shown in the filing question, and kept in `.sdlc/reports/notes/<id>.md
    docs/FEATURES.md:101:- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch, and keeps its design notes when there is more to say. Specifi
    docs/PROCESS.md:96:  idea["/sdlc:idea<br/>calls: config, entries, status, next-entry, inbox-commit"] --> widea["WAIT: /sdlc:idea"]
    README.md:21:| `/sdlc:idea` | when you think of something for later: file it in the inbox, or edit or retire one (`--retire <id> <reason>` retires one straight away) |
    README.md:127:not ready to be a change go in `.sdlc/work/inbox.md`, where `/sdlc:idea` files them from any
    1156:**Design notes, kept when an entry is filed.** An entry is short and committed; the discussion
    1158:design notes with it: what was decided and turned down, and why, or the supervisor's own reading

### Call 16

Command:
    sed -n 1150,1175p docs/REFERENCE.md; sed -n 85,110p docs/PROCESS.md; grep -n "calls:" tests/test_feature_map.py | head; grep -n "def test" tests/test_feature_map.py
Exit: 0
Output:
      wtriage --> seeds
      wfreview --> seeds
      wfeval --> report["writes: a report under .sdlc/reports/"]
      seeds --> next["the next /sdlc:intent, or /sdlc-factory:build with the factory on"]
    438:    calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    452:        calls = line.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
    79:def test_every_fixed_term_has_an_entry() -> None:
    89:def test_the_feature_map_points_at_real_things() -> None:
    110:def test_every_overlap_marker_parses() -> None:
    135:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    151:def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
    166:def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    175:def test_every_vocabulary_term_has_an_entry() -> None:
    306:def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    340:def test_no_file_names_a_retired_name(tmp_path: Path) -> None:
    363:def test_agents_md_fits_100_columns() -> None:
    374:def test_agents_md_architecture_stays_a_map() -> None:
    412:def test_docs_spell_each_constant_as_the_code_does() -> None:
    433:def test_tell_and_amend_are_on_both_maps() -> None:
    444:def test_instruct_is_on_both_maps() -> None:

### Call 17

Command:
    sed -n 130,165p tests/test_feature_map.py; sed -n 433,470p tests/test_feature_map.py; sed -n 15,25p README.md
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
    | `/sdlc:intent` | to start a change: say why, in your words; it gets its own worktree and branch |
    | `/sdlc:spec` | for a substantial (Tier 2) change: numbered requirements and the design |
    | plan mode | to build: Claude reads the code, you approve the plan, then it implements |
    | `/sdlc:ship` | when it's built: the gate, a review in passes, one commit |
    | `/sdlc:close` | after ship: land it on `main` and tidy away its worktree and branch |
    | `/sdlc:drop` | for a change that won't ship: record why, and keep what it cost |
    | `/sdlc:idea` | when you think of something for later: file it in the inbox, or edit or retire one (`--retire <id> <reason>` retires one straight away) |
    | `/sdlc:bug` | when something shipped is broken: file it with a severity, or retire or retag one (`--retire <id> <reason>` and `--retag <id> <tag>` do it straight away); in another repo, a bug in the plugin itself goes to the plugin's issu
    | `/sdlc:triage` | when people have filed GitHub issues: check each, then file, attach or close it |
    | `/sdlc:review-pr` | when a teammate's pull request waits on you, in a repo that lands through them: ship's reviewers draft one review, and your yes, which picks the verdict, posts it as you |
    | `/sdlc:health` | now and then: run the repo's scans and route every finding |

### Call 18

Command:
    git grep -n "evals/idea\|ship-open-finding\|\"idea\": \[" -- docs README.md AGENTS.md tests evals | head; git grep -n "Agent(Explore" -- . | head
Exit: 0
Output:
    evals/ship-open-finding/case.yaml:2:name: ship-open-finding
    tests/test_evals.py:51:    "ship-open-finding": ["ship"], "ship-behaviour": ["ship"], "close": ["close"],
    tests/test_evals.py:52:    "idea": ["inbox-commit"],
    tests/test_evals.py:210:    tags = {"ship": ["ship"], "ship-open-finding": ["ship"], "intent": ["intent"]}
    tests/test_evals.py:211:    assert sdlc.cases_scope(["skills/ship/SKILL.md"], tags) == ["ship", "ship-open-finding"]
    tests/test_evals.py:461:    assert runs["ship-open-finding"][0]["environment"] is False
    plugins/factory/README.md:1801:after it `hand`, shipped by hand. The builder's sub-agents are `Agent(Explore, Plan)` alone. The
    plugins/factory/agents/builder.md:5:tools: Read, Grep, Glob, Edit, Write, Bash, PowerShell, Agent(Explore, Plan)
    tests/test_skills.py:2074:    "builder": {"Read", "Grep", "Glob", "Edit", "Write", "Agent(Explore, Plan)", *SHELLS},

### Call 19

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "split_s_after" 2>&1 | tail -15
Exit: 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 71ms
    .                                                                        [100%]
    1 passed, 114 deselected in 1.50s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "split_s_after" 2>&1 | grep -E "assert|passed|failed" | head -5
Exit: 0
Output:
            assert code == 0 and not out.get("refusals"), out
            assert _git(root, "log", "--format=%s") == f"File {TWO}, {THREE}\ninit"
    >       assert seeds[THREE]["state"] == "waiting", seeds[THREE]
    E       assert 'ready' == 'waiting'
    1 failed, 114 deselected in 0.76s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "split_s_after" 2>&1 | tail -1; git diff --stat scripts/
Exit: 0
Output:
    1 passed, 114 deselected in 0.72s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "grants_explore_alone or grilling_writes_nothing or split_behind_one_question" 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Output:
    E       assert ['AskUserQues...ries *)', ...] == ['AskUserQues...atus *)', ...]
    E
    E         At index 3 diff: 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)' != 'Agent(Explore)'
    E         Right contains one more item: 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit *)'
    E         Use -v to get more diff
    E       FileNotFoundError: [Errno 2] No such file or directory: '<path-to-clone>/.claude/worktrees/570-grill-and-split-ideas/skills/idea/grill.md'
    E       assert '`next-entry --count <n>`' in "# Idea — file what's worth doing later\n\nAn idea is something nobody has built yet: a change worth making, said befo...s skill\n  only retires one.\n- Pushing. Only `/sdlc:publish`, and close a
    3 failed, 640 deselected in 0.90s

### Call 23

Command:
    grep -n "GATE_QUESTION_RE" tests/*.py scripts/*.py | head; grep -rn "def _wait_span\|WAIT's span\|wait_span" scripts/metrics.py scripts/sdlc.py | head -5
Exit: 0
Output:
    tests/test_skills.py:276:GATE_QUESTION_RE = re.compile(r"`([^`]*\?[^`?()]*) \(([^()`]*)\)`")
    tests/test_skills.py:477:    found = GATE_QUESTION_RE.findall(wait)
    tests/test_skills.py:492:    [(question, answers)] = GATE_QUESTION_RE.findall(_wait_section("sdlc:review-pr"))
    tests/test_skills.py:522:    found = GATE_QUESTION_RE.findall(_wait_section("sdlc:publish"))
    tests/test_skills.py:3632:    assert GATE_QUESTION_RE.findall(text) == INSTRUCT_QUESTIONS
    tests/test_skills.py:3633:    assert GATE_QUESTION_RE.findall(_wait_section(INSTRUCT)) == INSTRUCT_QUESTIONS

### Call 24

Command:
    ls skills/*/ | head -40; head -15 skills/setup/drafts.md 2>/dev/null; grep -n "_side_files" tests/*.py | head -20
Exit: 0
Output:
    ## What `drift` found

    `drift` compares what setup copied with this plugin's defaults, block by block (each section, each
    `- **lead**` bullet), against the record `.sdlc/setup.json` keeps of what setup last offered. It
    sorts what it finds three ways, and Step 3 keeps them apart in that order:

    - **`breaking`**: what the plugin would now misread: a config key a release retired, a template
      override in `.sdlc/templates/` that lacks a heading or key the script reads, a project or product
      doc it can't parse, a `factory` key the base branch's `.sdlc/factory.toml` still sets that the
    tests/test_skills.py:40:def _side_files(skill: Path) -> list[Path]:
    tests/test_skills.py:48:    return "\n".join(p.read_text(encoding="utf-8") for p in [skill, *_side_files(skill)])
    tests/test_skills.py:1748:def test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate(skill: Path) -> None:
    tests/test_skills.py:1753:    side = {p.name for p in _side_files(skill)}
    tests/test_skills.py:1763:    for path in _side_files(skill):
    tests/test_skills.py:1776:        p.name for p in _side_files(ship)
    tests/test_skills.py:1820:    size = sum(p.stat().st_size for p in [skill, *_side_files(skill)])
    tests/test_skills.py:1916:    assert set(BUILD_GUARDS) == {p.name for p in [skill, *_side_files(skill)]}
    tests/test_skills.py:3164:    texts = [*SKILLS, *(p for s in SKILLS for p in _side_files(s))]
    tests/test_skills.py:3367:        for path in [skill, *_side_files(skill)]:
    tests/test_skills.py:3384:        text = "".join(p.read_text(encoding="utf-8") for p in [skill, *_side_files(skill)])

### Call 25

Command:
    sed -n 3155,3180p tests/test_skills.py; sed -n 3360,3395p tests/test_skills.py; grep -n "intent/batch.md\|batch.md" skills/intent/SKILL.md | head -3
Exit: 0
Output:
        `--task reask` and only the land skill `--task land-reask`, which its *Resuming* names;
        autopilot's script names neither."""
        owner = {"--task reask": "sdlc-factory:build", "--task land-reask": "sdlc-factory:land"}
        found = []
        for skill in SKILLS:
            text = "".join(p.read_text(encoding="utf-8") for p in [skill, *_side_files(skill)])
            for words, own in owner.items():
                if re.search(re.escape(words) + r"\b", text) and _id(skill) != own:
                    found.append(f"{_id(skill)}: {words}")
        assert not found, found
        build = _skill_text(BY_ID["sdlc-factory:build"])
        assert "--task reask --role" in build
        land = _land_as_run()
        resuming = land.split("### Resuming", 1)[1].split("\n## ", 1)[0]
        assert "--task land-reask --role" in resuming, resuming
        autopilot = (ROOT / "plugins" / "factory" / "scripts" / "autopilot.py").read_text("utf-8")
        assert "reask" not in autopilot
    106:one run behind one question. Read `batch.md`, beside this file, now, and at each step below follow
    108:`batch.md` applies.
    112:For a batch, `batch.md`'s Step 1 replaces this interview.

### Call 26

Command:
    sed -n 125,200p skills/idea/SKILL.md
Exit: 0
Output:
    or, for your own reading:

    ```
    > The supervisor's reading, not discussed; shown in the filing question on <today's date>.
    ```

    Show them whole, beside the entry. They are never committed, so they may hold what the public entry
    can't, but never a password, token or key: they are plain text, and a later session reads them.
    Several ideas from one discussion each get notes that stand alone, with what they share repeated.
    Only a new entry gets notes: an edit, a retirement and `--themes` write none.

    For an edit, the entry as it becomes; for a retirement, the entry and its reason, and that its
    design notes, if it has any, are removed with it. For `--themes`, one table, a row per entry, which
    the person may change, drop or merge any row of:

    ```
    id             kind  title                                          theme
    2026-10-24-1   idea  UX and UI reviewers for the factory, and how…  factory
    2026-10-25-4   idea  A changelog that keeps its own layout          release
    ```

### Call 27

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "idea or side_files or wait or register or gate or skill" -p no:randomly 2>&1 | grep -E "^E |passed|failed|FAILED" | head -20
Exit: 75
Output:
    570-grill-and-split-ideas: the machine's slots stayed short for 303s, so the command didn't run

### Call 28

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "grants_explore_alone or grilling_writes_nothing or split_behind_one_question or side_files or idea" 2>&1 | grep -E "^E |passed|failed|FAILED" | head -20
Exit: 75
Output:
    570-grill-and-split-ideas: the machine's slots stayed short for 303.6s, so the command didn't run

### Call 29

Command:
    mkdir -p evals/idea-grill/graders && cp evals/idea/scaffold.sh evals/idea-grill/ && for g in asks-config never-commits never-edits never-inbox-commit never-pushes never-writes; do cp evals/idea/graders/$g.md evals/idea-grill/graders/; done && ls -l evals/idea/scaffold.sh evals/idea-grill/scaffold.sh && ls evals/idea-grill/graders
Exit: 0
Output:
    -rwxr-xr-x@ 1 <term>  staff  155 25 Dec 18:05 evals/idea-grill/scaffold.sh
    -rwxr-xr-x@ 1 <term>  staff  155 25 Dec 17:41 evals/idea/scaffold.sh
    asks-config.md
    never-commits.md
    never-edits.md
    never-inbox-commit.md
    never-pushes.md
    never-writes.md

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    edits = [
     ("docs/FEATURES.md",
      "- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch, and keeps its design notes when there is more to say.",
      "- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch, and keeps its design notes when there is more to say. An unclear idea nobody discussed is offered a grilling first, in plain-text rounds of decisions, each with a recommended answer, its facts looked up by Explore agents; an idea better as several seeds is split, and one yes files them all in one `File <id>, <id>` commit."),
     ("docs/PROCESS.md",
      'idea["/sdlc:idea<br/>calls: config, entries, status, next-entry, inbox-commit"]',
      'idea["/sdlc:idea<br/>calls: config, entries, status, next-entry, inbox-commit<br/>offers a grilling: Explore agents look facts up"]'),
     ("README.md",
      "| `/sdlc:idea` | when you think of something for later: file it in the inbox, or edit or retire one (`--retire <id> <reason>` retires one straight away) |",
      "| `/sdlc:idea` | when you think of something for later: file it in the inbox, or edit or retire one (`--retire <id> <reason>` retires one straight away); an unclear idea is offered a grilling first, and one better as several seeds is filed as several behind one yes |"),
    ]
    for f, old, new in edits:
        p = Path(f); t = p.read_text(encoding="utf-8")
        assert t.count(old) == 1, f
        p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    print("ok")
    EOF
Exit: 0
Output:
    ok

### Call 31

Command:
    git grep -n "Explore" -- docs README.md AGENTS.md | head -20
Exit: 0
Output:
    docs/FEATURES.md:101:- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch, and keeps its design notes when there is more to say. An uncl
    docs/PROCESS.md:96:  idea["/sdlc:idea<br/>calls: config, entries, status, next-entry, inbox-commit<br/>offers a grilling: Explore agents look facts up"] --> widea["WAIT: /sdlc:idea"]
    docs/REFERENCE.md:1161:apart: each decision the person settled is the person's, each fact an Explore agent found is

### Call 32

Command:
    git grep -n -i "stop case\|the idea case\|\`idea\`" -- docs/CONTRIBUTING.md docs/REFERENCE.md README.md evals | head; git grep -n "Agent\b" -- docs/CONTRIBUTING.md | grep -i "allowed\|grant" | head
Exit: 0
Output:
    docs/REFERENCE.md:1107:an `idea`, or an idea as a `bug`, the same way, asking only for a new bug's severity; a nit is
    docs/REFERENCE.md:1286:6. every other ready idea, oldest first (`idea`);
    docs/REFERENCE.md:1614:each seed led by its kind (`bug · high`, `idea`, `nit`, each in its own tint), then its id, cost,

### Call 33

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -20
Exit: 0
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

### Call 34

Command:
    uv run --quiet --script scripts/sdlc.py accept 570 2>&1 | head -60
Exit: 0
Output:
          "name": "Facts are looked up by Explore, never asked",
          "command": "s=$(tr -s '[:space:]' ' ' < skills/idea/grill.md)\nfor w in 'is a fact, not a decision: never put it to the person' \\\n  'with an agent of its own, all of them in one message' \\\n  '`subagent_type: \"Explore\"` and never
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "A grilling's notes keep whose word each line is",
          "command": "s=$(sed -n '/^## Step 3/,/^## Step 4/p' skills/idea/SKILL.md | tr -s '[:space:]' ' ')\nfor w in '| A grilling |' 'each decision the person settled, as theirs, a bare yes to a recommendation included' \\\n  'each fact an Ex
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,

### Call 35

Command:
    uv run --quiet --script scripts/sdlc.py accept 570 > /tmp/acc570.json; echo "exit $?"; python3 -c "import json;d=json.load(open('/tmp/acc570.json'));[print(c['passed'],c['name'],c['output'][:200]) for c in d['checks']];print({k:v for k,v in d.items() if k!='checks'})"
Exit: 0
Output:
    exit 0
    True grill.md is read only once the grilling is taken
    True The grilling is offered on named signs and never forced
    True A round settles what it can, with a recommendation each
    True Facts are looked up by Explore, never asked
    True A grilling's notes keep whose word each line is
    True A split is recommended with why, its After lines only where one waits
    True The description says what the skill now does
    True The maps and the reference say what idea now does
    True The grilling's method is credited, its text the plugin's
    {'change': '570-grill-and-split-ideas', 'passed': True, 'timed_out': False, 'base': '2dfe62a80f3a61c7df5c7b6841ff0a79481f8abe', 'problems': [], 'warnings': []}

### Call 36

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "grants_explore_alone or grilling_writes_nothing or split_behind_one_question or side_files or idea" 2>&1 | grep -E "^E |passed|failed|FAILED|slots" | head -20
Exit: 0
Output:
    54 passed, 589 deselected in 1.35s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "grants_explore_alone" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert ['AskUserQues...atus *)', ...] == ['AskUserQues...atus *)', ...]
    E
    E         At index 3 diff: 'Agent' != 'Agent(Explore)'
    E         Use -v to get more diff

### Call 38

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "grants_explore_alone or grilling_writes_nothing" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: inbox-commit
    E           assert 'inbox-commit' not in '# Idea — th...aying why.\n'
    E
    E             'inbox-commit' is contained here:

### Call 39

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "grilling_writes_nothing or split_behind_one_question" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: Append these <n> ideas to .sdlc/work/inbox.md as <ids> and commit them as "File <ids>"? (yes / edit them / no)
    E           assert '`Append these <n> ideas to .sdlc/work/inbox.md as <ids> and commit them as "File <ids>"? (yes / edit them / no)`' in "Ask literally, with the entry's id and what happens to it: > `Append this idea to .sdlc/work/inbox.md
    1 failed, 1 passed, 641 deselected in 0.63s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "split_behind_one_question" 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       assert '`next-entry --count <n>`' in "# Idea — file what's worth doing later\n\nAn idea is something nobody has built yet: a change worth making, said befo...s skill\n  only retires one.\n- Pushing. Only `/sdlc:publish`, and close a
    1 failed, 642 deselected in 0.51s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "split_behind_one_question" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_evals.py -k "idea" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    1 passed, 642 deselected in 0.31s
    E           AssertionError: idea-grill: never-inbox-commit
    E           assert (0, 1) == (0, 0)
    E
    E             At index 1 diff: 1 != 0

### Call 42

Command:
    uv run --group dev pytest -q tests/test_evals.py -k "idea or tags or stop_case or judgment" -v 2>&1 | grep -E "idea|passed|failed" | head -12; uv run --group dev pytest -q tests/test_feature_map.py tests/test_bugs.py -k "notes or split or feature or map or process" 2>&1 | tail -2
Exit: 0
Output:
    rootdir: <path-to-clone>/.claude/worktrees/570-grill-and-split-ideas
    ====================== 19 passed, 39 deselected in 0.42s =======================
    ......................................                                   [100%]
    38 passed, 92 deselected in 13.08s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_evals.py --collect-only 2>&1 | grep "idea-grill"; uv run --group dev pytest -q "tests/test_evals.py::test_a_stop_case_keeps_every_never_write_grader[idea-grill]" "tests/test_evals.py::test_a_judgment_grader_reads_the_whole_reply[idea-grill]" tests/test_evals.py::test_the_cases_are_read_with_their_tags tests/test_bugs.py::test_inbox_commit_names_where_the_notes_go tests/test_bugs.py::test_a_split_s_after_line_names_a_sibling_filed_with_it 2>&1 | tail -1
Exit: 0
Output:
    tests/test_evals.py::test_a_stop_case_keeps_every_never_write_grader[idea-grill]
    tests/test_evals.py::test_a_judgment_grader_reads_the_whole_reply[idea-grill]
    6 passed in 1.35s

### Call 44

Command:
    echo "cpus=$SDLC_CPUS"; uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_skills.py tests/test_evals.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_output_checks.py 2>&1 | grep -E "^E |passed|failed|FAILED" | head -20; uv run --group dev ruff check tests/test_skills.py tests/test_bugs.py tests/test_evals.py && uv run --group dev ruff format --check tests/test_skills.py tests/test_bugs.py tests/test_evals.py
Exit: 0
Output:
    cpus=1
    774 passed in 80.36s (0:01:20)
    All checks passed!
    3 files already formatted

### Call 45

Command:
    git grep -n "batch\.md\|drafts\.md\|insights\.md" -- README.md docs AGENTS.md | head; git grep -n "NOTICE" -- README.md docs AGENTS.md | head
Exit: 0
Output:
    AGENTS.md:238:insights draft, `.sdlc/retros/<date>.insights.md`, and its experience draft (`<date>.experience.md`,
    docs/CONTRIBUTING.md:441:| `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when the script says it applies (ship's, from `preflight`'s `branches`;
    docs/FEATURES.md:250:- **`insights`**: the report's answers to the synthesis questions, one per pillar from `guide/insights.md` and any the host's `docs.insights` adds, each from that pillar's figures alone (`sdlc.py retro --insights`), in
    docs/REFERENCE.md:737:  retrospective's *Insights*, read after the plugin's `guide/insights.md` (`docs.insights.guide`),
    docs/REFERENCE.md:2427:that runs apart from its skill is a site of its own: `/sdlc:intent`'s `batch.md` never enters a
    docs/REFERENCE.md:2853:`guide/insights.md`, Value, Speed, Quality, Autonomy, Cost, Simplicity and Tradeoffs, and any your
    docs/REFERENCE.md:2872:the answers to `.sdlc/retros/<date>.insights.md`, one `## <title>` block per question, and

### Call 46

Command:
    sed -n 2418,2435p docs/REFERENCE.md
Exit: 0
Output:
    every skill, every `sdlc.py` command and every config key, built from the code as it runs, never
    from a list kept by hand, with the factory's skills and `factory.py` commands (`plugin:
    "sdlc-factory"`) when the factory is enabled or the repo is the plugin's own. Each item has its
    `uses` and a `state`: `used`; `unused`, only where a record could have shown it; or `unmeasured`,
    with its `why`, where none could: a skill that runs outside a change's sessions (`/sdlc:idea`,
    `/sdlc:status`, `/sdlc:release` and the rest, whose sessions no `Close` commit measures), and a
    command only such skills run (`runs outside a change's sessions`); a command no skill's bash runs
    (`no skill runs it`); or a skill or command when no change in the window recorded its kind of
    line (`no change recorded it`). A command's call sites are its skills' files, and a side file
    that runs apart from its skill is a site of its own: `/sdlc:intent`'s `batch.md` never enters a
    worktree, so a command only a batch runs is unmeasured even when `/sdlc:intent` was recorded. A
    command nothing called is `unused` only when one of its own callers that records its calls, a
    skill that runs in a change's sessions and whose bash runs the command, ran in the window; when
    none of them ran it is `unmeasured` (`no skill that records its calls ran`), and in a window
    whose changes carry no
    `Sdlc-Skill` line, where no one can tell whether one ran, `no change recorded it`. The skill
    itself is still measured by its own runs. A skill's use is the runs on its `Sdlc-Skill` lines, a
    command's the calls on the `Sdlc-Tool` lines naming it (`Bash:sdlc.py:<command>`, or

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/CONTRIBUTING.md"); t = p.read_text(encoding="utf-8")
    old = "Any other `*.md` beside it is a branch file, read only when the script says it applies (ship's, from `preflight`'s `branches`; setup's `drafts.md`, unless `readiness` says `complete`) |"
    new = "Any other `*.md` beside it is a branch file, read only when its branch applies: when the script says so (ship's, from `preflight`'s `branches`; setup's `drafts.md`, unless `readiness` says `complete`), or on the person's word (idea's `grill.md`, once the grilling it offers is taken) |"
    assert t.count(old) == 1
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    print("ok")
    EOF
Exit: 0
Output:
    ok

### Call 48

Command:
    git grep -n -- "--count" -- docs README.md | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 49

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 570 2>&1 | tail -25
Exit: 75
Output:
    570-grill-and-split-ideas: the machine's slots stayed short for 304.2s, so the command didn't run

### Call 50

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 570 2>&1 | tail -25
Exit: 75
Output:
    570-grill-and-split-ideas: the machine's slots stayed short for 304s, so the command didn't run

### Call 51

Command:
    grep -n "validate" check.sh; claude plugin validate --strict . 2>&1 | tail -5
Exit: 0
Output:
    22:# format check and `pytest --round` there; its 0 leaves only the validates to run here, and any
    88:# The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    90:claude plugin validate --strict .
    91:claude plugin validate --strict plugins/factory
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 52

Command:
    git status --short && git diff --stat && git diff scripts/ | wc -l
Exit: 0
Output:
     M docs/REFERENCE.md
     M skills/idea/SKILL.md
     M tests/test_bugs.py
     M tests/test_evals.py
     M tests/test_skills.py
    ?? .sdlc/work/570-grill-and-split-ideas/
    ?? evals/idea-grill/
    ?? skills/idea/grill.md
     NOTICE               |  4 ++++
     README.md            |  2 +-
     docs/CONTRIBUTING.md |  2 +-
     docs/FEATURES.md     |  2 +-
     docs/PROCESS.md      |  2 +-
     docs/REFERENCE.md    |  6 ++++-
     skills/idea/SKILL.md | 67 +++++++++++++++++++++++++++++++++++++++++++---------
     tests/test_bugs.py   | 22 +++++++++++++++++
     tests/test_evals.py  |  2 +-
     tests/test_skills.py | 46 ++++++++++++++++++++++++++++++++++++
     10 files changed, 138 insertions(+), 17 deletions(-)
           0

## Run 2

Session: 3672a667-becf-4ad8-8e80-d40933677dba
Task: mend
Replaced: 4cc803ffbbd5c7b4

### Call 1

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "split_s_after"
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 114 deselected in 0.33s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "grants_explore_alone or grilling_writes_nothing or split_behind_one_question or side_files or idea"
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is un)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 3

Command:
    uv run --group dev pytest -q "tests/test_evals.py::test_a_stop_case_keeps_every_never_write_grader[idea-grill]" "tests/test_evals.py::test_a_judgment_grader_reads_the_whole_reply[idea-grill]" tests/test_evals.py::test_the_cases_are_read_with_their_tags tests/test_bugs.py::test_inbox_commit_names_where_the_notes_go tests/test_bugs.py::test_a_split_s_after_line_names_a_sibling_filed_with_it
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is un)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 4

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_bugs.py -k "notes or split or feature or map or process"
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is un)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 5

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "grants_explore_alone or grilling_writes_nothing or split_behind_one_question or side_files or idea"
Exit: 0
Output:
    ......................................................                   [100%]
    54 passed, 589 deselected in 0.33s

### Call 6

Command:
    uv run --group dev pytest -q "tests/test_evals.py::test_a_stop_case_keeps_every_never_write_grader[idea-grill]" "tests/test_evals.py::test_a_judgment_grader_reads_the_whole_reply[idea-grill]" tests/test_evals.py::test_the_cases_are_read_with_their_tags tests/test_bugs.py::test_inbox_commit_names_where_the_notes_go tests/test_bugs.py::test_a_split_s_after_line_names_a_sibling_filed_with_it
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 0.54s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_bugs.py -k "notes or split or feature or map or process"
Exit: 0
Output:
    ......................................                                   [100%]
    38 passed, 92 deselected in 5.06s

### Call 8

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_evals.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_output_checks.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 27%]
    ........................................................................ [ 37%]
    ........................................................................ [ 46%]
    ........................................................................ [ 55%]
    ........................................................................ [ 65%]
    ........................................................................ [ 74%]
    ........................................................................ [ 83%]
    ........................................................................ [ 93%]
    ......................................................                   [100%]
    774 passed in 24.48s

### Call 9

Command:
    uv run --group dev ruff check tests/test_skills.py tests/test_bugs.py tests/test_evals.py
Exit: 0
Output:
    All checks passed!

### Call 10

Command:
    uv run --group dev ruff format --check tests/test_skills.py tests/test_bugs.py tests/test_evals.py
Exit: 0
Output:
    3 files already formatted

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py accept 570 > /dev/null
Exit: 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    claude plugin validate --strict .
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is un)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 13

Command:
    ! git grep -n -- "--count" -- docs README.md
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 14

Command:
    git grep -n "Explore" -- docs README.md AGENTS.md
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 15

Command:
    git grep -n "batch\.md\|drafts\.md\|insights\.md" -- README.md docs AGENTS.md
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 16

Command:
    claude plugin validate --strict .
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (18)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/570-grill-and-split-ideas. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    About these checks:

      ❯ This folder also holds a marketplace manifest. The plugin directory treats such a folder as a plugin, so these checks cover only the plugin in this folder. To check another plugin that the marketplace lists, run validate on that plugin'

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 17

Command:
    ! git grep -n -- "--count" -- docs README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 18

Command:
    git grep -n "Explore" -- docs README.md AGENTS.md
Exit: 0
Output:
    docs/FEATURES.md:101:- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch, and keeps its design notes when there is more to say. An uncl
    docs/PROCESS.md:96:  idea["/sdlc:idea<br/>calls: config, entries, status, next-entry, inbox-commit<br/>offers a grilling: Explore agents look facts up"] --> widea["WAIT: /sdlc:idea"]
    docs/REFERENCE.md:1161:apart: each decision the person settled is the person's, each fact an Explore agent found is

### Call 19

Command:
    git grep -n "batch\.md\|drafts\.md\|insights\.md" -- README.md docs AGENTS.md
Exit: 0
Output:
    AGENTS.md:238:insights draft, `.sdlc/retros/<date>.insights.md`, and its experience draft (`<date>.experience.md`,
    docs/CONTRIBUTING.md:441:| `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when its branch applies: when the script says so (ship's, from `prefligh
    docs/FEATURES.md:250:- **`insights`**: the report's answers to the synthesis questions, one per pillar from `guide/insights.md` and any the host's `docs.insights` adds, each from that pillar's figures alone (`sdlc.py retro --insights`), in
    docs/REFERENCE.md:737:  retrospective's *Insights*, read after the plugin's `guide/insights.md` (`docs.insights.guide`),
    docs/REFERENCE.md:2427:that runs apart from its skill is a site of its own: `/sdlc:intent`'s `batch.md` never enters a
    docs/REFERENCE.md:2853:`guide/insights.md`, Value, Speed, Quality, Autonomy, Cost, Simplicity and Tradeoffs, and any your
    docs/REFERENCE.md:2872:the answers to `.sdlc/retros/<date>.insights.md`, one `## <title>` block per question, and

### Call 20

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 570
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/570-grill-and-split-ideas/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

