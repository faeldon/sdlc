# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6c842f29-8fb8-49d7-9613-78c700045699
Task: build

### Call 1

Command:
    cd .sdlc/work/541-shipped-change-holds-its-seed && ls -R . && cat *.md; git status --short; git log --oneline | head -3
Exit: 0
Output:
    - Should a shipped change's seed show beside it with a word saying it is waiting on its close (`—
      535, shipped`), or as any change being built? The Approach shows it as being built, with no new
      wording.

    ## Approach

    Give `next_up()` the changes that hold seeds, the open ones and those at `stage: shipped`, from
    one place. That place is either a list `analyze()` returns beside `open` (such as `holding`: every
    change whose stage isn't `dropped`), or a helper the three callers share. `status` text, `status
    --json` and the board's `register()` then pass that list. Inside `next_up()`, the `live` set
    already leaves a dropped change out of `taker` and the nit claims; keep it, so passing a dropped
    change by mistake still frees its seed. Say in `next_up()`'s docstring that a shipped change holds
    its seeds until close. Add the two `tests/test_sdlc.py` cases from the Outcome, with a shipped
    change in a worktree as `analyze()` finds it, and run the board's register test to confirm its
    count leaves the seed out.
    ?? ./
    24055f1d Close 535-checkout-from-remote
    db9e8620 A change in review can be picked up on another machine from its remote branch
    e3861269 Close 534-release-through-a-pull-request

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed && git grep -nE "next_up\(|\"open\"\]|\bopen_changes\b|\[\"closing\"\]|live\b.*dropped|startable\(" -- scripts plugins/factory/scripts tests docs/*.md AGENTS.md skills plugins/*/skills | cut -c1-200; grep -n "^def analyze\|^def next_up\|^def cli_status\|^def seed_drafts\|^def nit" scripts/sdlc.py
Exit: 0
Output:
    tests/test_retro.py:1787:    assert product["outcomes"]["O3"]["open"] == ["004-open"]
    tests/test_sdlc.py:473:    assert a["open"][0]["age_days"] == 16
    tests/test_sdlc.py:898:        assert [r["id"] for r in sdlc.analyze(where)["open"]] == ["001", "002"], where
    tests/test_sdlc.py:1956:    assert a["open"][0]["open_questions"] == 2
    tests/test_sdlc.py:2130:    [rec] = sdlc.analyze(tmp_path, today=date(2026, 10, 17))["open"]
    tests/test_sdlc.py:2138:    [rec] = sdlc.analyze(tmp_path, today=date(2026, 10, 17))["open"]
    tests/test_sdlc.py:3653:    found = sdlc.next_up(root, sdlc.load_config(root)[0], building, date(2026, 10, 25))
    tests/test_ship_ledger.py:155:    assert counts["defaults"]["confirmed"] == 3 and counts["defaults"]["open"] == 0
    tests/test_stage_lifecycle.py:642:    """What a seed waits on whose `After:` names the seed 008 takes, as `next_up()` reads it."""
    tests/test_stage_lifecycle.py:651:    found = sdlc.next_up(root, cfg, [_rec(stage, idea="2026-12-01-1")], today)
    tests/test_supervisor.py:469:    assert states["S1"]["open"] is False and states["S1"]["why"] == "landed", states
    tests/test_supervisor.py:470:    assert states["S2"]["open"] is True and states["S2"]["stale"] is True, states
    tests/test_supervisor.py:471:    assert states["S3"]["open"] is True and states["S3"]["stale"] is False, states
    2418:def nit_entries(root: Path) -> tuple[list[dict], list[str]]:
    2475:def nit_touches(nit: dict, paths: list[str]) -> bool:
    2480:def nits_summary(nits: list[dict], today: date) -> dict:
    2683:def analyze(root: Path, today: date | None = None) -> dict:
    11369:def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dict:
    11861:def nits_taken_in(folder: Path, ids: list[str]) -> list[str]:
    15208:def cli_status(root: Path, home: Path, args) -> int:

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/541-shipped-change-holds-its-seed && git grep -niE "being built|open change (already )?(takes|names|holds)|taken by an open|open change's" -- '*.md' scripts plugins/factory/scripts | grep -v '^.sdlc/\(work\|retros\)' | cut -c1-260
Exit: 0
Output:
    scripts/trackers/github.py:597:                    f"issue #{n} has a number a locally numbered open change already holds, so "
    skills/dashboard/SKILL.md:18:serves only the files inside an open change's own folder. This skill starts it and stops there:
    skills/idea/SKILL.md:84:  said with a line on why. A nit an open change takes in (by id on its `Nits taken in:` line, or
    skills/idea/SKILL.md:91:would put back, and stop. Otherwise, see what is being built:
    skills/idea/SKILL.md:97:Under *Next up*, its `N being built` line lists each entry an open change's `idea:` or `fixes:`
    skills/idea/SKILL.md:100:leaving out each entry that list names: status counts no theme for a seed being built, and its
    skills/idea/SKILL.md:101:change takes it out of the register at ship. With no *Next up* section, no idea or bug is open but those being built, and there is nothing
    skills/intent/SKILL.md:62:no change has taken yet) or `building` (an open change already takes it) is named with that
    skills/retro/SKILL.md:117:  being built (their change's) are left out.
    skills/retro/SKILL.md:432:   Never a nit or an entry being built: `entries` leaves both out. A seed you judge no longer
    skills/status/SKILL.md:52:**Each open change's line ends with when it was last touched**: `· touched 12m ago`, from its
    skills/status/SKILL.md:106:open change already takes). Recommend the command `status` names, as printed, never one you
    skills/status/SKILL.md:107:choose. A seed already being built, or waiting on
    skills/status/SKILL.md:108:an earlier seed in its series, is left out; the counts of those waiting and of those being built
    skills/status/SKILL.md:109:come after the list, and `status --all` lists each one being built with the change that builds it.
    skills/triage/SKILL.md:3:description: Triage the GitHub issues people filed — reads the open issues no change claims, checks each against the code and the closed changes, proposes a verdict with its evidence (file it as an idea or a bug, ad
    skills/triage/SKILL.md:29:an inbox entry, a place on an open change's `closes:` line, or a verdict that closes it now. Every
    skills/triage/SKILL.md:62:- **`open_changes`**: the changes still being built, each with its intent's path and its
    templates/direction.md:4:> the repo is headed, not what is being built: the changes are in `.sdlc/work/`, the seeds in
    templates/inbox.md:16:> the open change's `idea:` line marks the seed taken, with no edit here, and that change's commit

### Call 4

Command:
    sed -n 2683,2910p scripts/sdlc.py; echo ------; sed -n 11290,11480p scripts/sdlc.py; echo -----; sed -n 11861,11905p scripts/sdlc.py
Exit: 0
Output:
    def _claimed_by(entry: dict, claims: list[tuple[str, str]]) -> str | None:
        """The first open change `claims` (`_open_claims()`) says builds or fixes this entry, by its
        folder name; None when none does."""
        return next((name for ref, name in claims if ref_matches(ref, entry)), None)


    def _as_written(entry: dict | None) -> dict | None:
        """An entry as its own lines hold it: without `after`, which `parse_entries()` resolves to the
        title of an entry still in the file, so a neighbour's removal would read as an edit. The
        `After:` line as written stays in `fields`."""
        return entry and {k: v for k, v in entry.items() if k != "after"}


    def _inbox_commit(root: Path, home: Path, state: dict, report: dict) -> int:
        """`cmd_inbox_commit()`'s work, under its lock: the exit code, with `report` filled in.
        `state` is what the command resolved before taking the lock."""
        cfg, register, rel = state["cfg"], state["register"], state["rel"]
        ids, in_tree = state["ids"], state["in_tree"]

### Call 5

Command:
    sed -n 11740,11800p scripts/sdlc.py; echo -----; sed -n 11965,12010p scripts/sdlc.py; echo ------; sed -n 15005,15110p scripts/sdlc.py; echo; sed -n 15160,15235p scripts/sdlc.py; echo -----; sed -n 15335,15420p scripts/sdlc.py; echo ---- ; sed -n 235,330p scripts/board.py; git grep -n "nits_taken_in\|taken_nits\|taken_by" -- scripts plugins
Exit: 0
Output:
            return False
        finally:
            os.close(fd)


    def _autopilot_read(home: Path) -> tuple[dict | None, str | None]:
        """Autopilot's state, read-only: `(None, None)` with no state file, `(None, why)` for one
        that won't read, else `(state, None)` (`run_records.autopilot_state()`)."""
        records = sdlc.run_records
    plugins/factory/scripts/factory.py:12001:    `taken_by` both null), or why they can't be read; from `read` (`_nits_reader()`) when
    plugins/factory/scripts/factory.py:12008:        if n.get("building") is None and n.get("taken_by") is None
    plugins/factory/scripts/factory.py:12017:    `taken_by` both null), not in `exclude`, with a path that is a file `holding.named_paths()`
    plugins/factory/scripts/factory.py:12042:        if n.get("building") is None and n.get("taken_by") is None and n.get("id") not in exclude
    plugins/factory/scripts/factory.py:12541:    the change (`sdlc.py nits`'s `building`, else `taken_by`). `start` asks it before the
    plugins/factory/scripts/factory.py:12551:    held = {n.get("id"): n.get("building") or n.get("taken_by") for n in data.get("nits") or []}
    scripts/sdlc.py:3957:    a `Nits taken in:` or held `Retire` line (`taken_by`, `_nit_claims()`), else null. None when
    scripts/sdlc.py:3975:        n["taken_by"] = taken.get(n["id"])
    scripts/sdlc.py:11861:def nits_taken_in(folder: Path, ids: list[str]) -> list[str]:
    scripts/sdlc.py:11874:    id on a `Nits taken in:` line (`nits_taken_in()`), or on a `Retire <id>:` line of its
    scripts/sdlc.py:11883:        for i in [*nits_taken_in(p, ids), *retiring]:

### Call 6

Command:
    sed -n 3600,3680p tests/test_sdlc.py; echo ----; sed -n 5060,5110p tests/test_board.py; echo ---; sed -n 625,670p tests/test_stage_lifecycle.py; echo; sed -n 165,215p tests/test_next_up.py; echo; sed -n 1155,1215p tests/test_next_up.py; echo; sed -n 1098,1150p docs/REFERENCE.md; sed -n 58,72p guide/process.md; sed -n 98,112p plugins/factory/README.md; sed -n 345,375p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        ranked, only when the bounds' seeds name it, and inside a run (`state`) only when the run's
        approved ranking names it too (513 R1, R2). A seed whose `Issue:` line names an issue, or
        can't be read (`issues` None), only when the bounds' seeds name it: text an outsider wrote is
        built unseen only by the person's choice (D9). A goal's `scope`, when it has one, keeps only
        the seeds it names: a goal narrows, never widens (231 R3). Under `ranking` the ranked seeds
        come first, in its order, then the rest in `next_up`'s (513 R3)."""
        taken = set((state or {}).get("seeds") or {})
        scope = (goal or {}).get("scope")
        ranked_in_run = {r["seed"] for r in (state or {}).get("ranking") or []}
        found = []
        for item in items:
            if not item.get("id") or item["id"] in taken:
                continue
            if item.get("group") != "ready":
                if item["id"] not in bounds["seeds"]:
                    continue
                if state is not None and item["id"] not in ranked_in_run:
                    continue
            if scope is not None and item["id"] not in scope:
                continue

### Call 7

Command:
    sed -n 11480,11592p scripts/sdlc.py; echo -----; sed -n 3945,3985p scripts/sdlc.py; sed -n 14465,14490p scripts/sdlc.py; sed -n 11885,11960p plugins/factory/scripts/factory.py; sed -n 215,262p tests/test_next_up.py; sed -n 1085,1160p tests/test_next_up.py; git grep -n "_seeds_wait" tests; git grep -n '"building_ideas"' -- scripts plugins tests | head; sed -n 50,75p skills/intent/SKILL.md; sed -n 100,112p skills/status/SKILL.md; sed -n 86,102p skills/idea/SKILL.md
Exit: 0
Output:
    `Themes:` counts the open entries of each theme by kind, best-ranked theme first and `(no theme)`
    last: a theme is work that can be taken on together. With five or more ideas and bugs lacking a
    theme, a line says so and names `/sdlc:idea --themes`, which proposes them all behind one approval:
      it, naming the change.

    **Themes for what has none**, when the argument is `--themes` (status says `N ideas and bugs have
    no theme`). Only from the main checkout: when `work.dir` is inside `.claude/worktrees/`, say that
    a worktree's copy of each entry may be older than the main checkout's, which filing from here
    would put back, and stop. Otherwise, see what is being built:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status --all
    ```

    Under *Next up*, its `N being built` line lists each entry an open change's `idea:` or `fixes:`
    line names (or, in an older register, the `[building]` tag), one `<id> <title> — <change>` line
    each. From the register you read in Step 0, take every `[idea]` and `[bug]` with no `Theme:` line,
    leaving out each entry that list names: status counts no theme for a seed being built, and its
    change takes it out of the register at ship. With no *Next up* section, no idea or bug is open but those being built, and there is nothing
    to propose: say so and stop. Propose a theme for each:

### Call 8

Command:
    git grep -n '"startable"\|"open", *$\|set(a) ==' -- tests | head; sed -n 672,760p tests/test_stage_lifecycle.py; grep -n "^def _repo\|^def _change\|^def _fm\|^def _git" -A14 tests/test_sdlc.py | head -80; sed -n 2680,2684p scripts/sdlc.py; grep -n "The board\b\|register" docs/REFERENCE.md | sed -n 1,60p | cut -c1-160; ls .sdlc/work; cat .sdlc/work/541-shipped-change-holds-its-seed/runs/session-start.jsonl | head -c 600
Exit: 0
Output:
    2109:commit held the register), and `on_paths` when its `Evidence:` shares a file with a bug's paths
    2171:names was a `[bug]` in the register at its base; else `capability` for `impact: major|minor`;
    2172:else `process` when every path it touched, past the change folders and the register, is under
    2183:to the register, each `done` (a change in the window names it on `idea:` or `fixes:`), `dropped`
    2184:(an `inbox-commit` subject since says `Retire` with its id), `carried` (still in the register) or
    2540:register commit whose every `; ` part is `File`, `Retire`, `Update` or `Triage`, `Release X.Y.Z`,
    2542:`hand_record` when it touches a record (a change folder or the register, a retrospective's report,
    2544:subject over `n`, the window's commits. `restored` lists each register entry a commit in the
    2562:`{path, changes, days}`, leaving out records, the register, `.sdlc/setup.json`, tests and, once
    2578:is one, and appends the seeds. It also re-ranks the register for the new direction: the same
    2583:refuses a register entry removed or changed beyond those two lines. With them it commits a report
    2642:one present that no register entry's `Evaluates: <kind>:<name> against <feature>` line already
    2653:edited by hand and register entries restored. A null value reads `—`, with its block's most
    2658:restored `no register entry added in the window`. A greyed block's note says
    2691:register doesn't hold. It renders each answer as `### <title>: <headline>`, the question, and the
    2745:the register in an `inbox-commit` `Retire`, matched by id or by its title as the register held it, or `vanished` with none of
    2899:  in the register. A check only the person runs is the approver's `- PERSON: <step>` line, shown
    541-shipped-change-holds-its-seed
    inbox.md
    {"session": "6c842f29-8fb8-49d7-9613-78c700045699", "role": "builder", "model": "opus", "effort": "medium", "model_from": "config"}

### Call 9

Command:
    grep -n "def _milestone_verdicts" -A75 scripts/sdlc.py; grep -n "def group_verdict\|def _group_verdict\|def _verdict" -A45 scripts/sdlc.py | head -120; git grep -n "_milestone_verdicts" ; grep -n "done_milestones" tests/*.py | head -20; grep -n "Every nit\|named against\|def _open_claims" -A14 scripts/sdlc.py | head -40
Exit: 0
Output:
    tests/test_next_up.py:138:        "items": [], "done_milestones": [], "warnings": [], "themes": [], "waiting": 0,
    tests/test_next_up.py:372:    assert _next(root)["done_milestones"] == ["M1"]
    tests/test_next_up.py:393:    assert out["done_milestones"] == ["M1"] and out["warnings"], "both readers ran"
    tests/test_next_up.py:576:    assert _next(root)["done_milestones"] == ["M1"]
    tests/test_next_up.py:594:    assert _next(root)["done_milestones"] == ["M1"]
    11809:def _open_claims(home: Path) -> list[tuple[str, str]]:
    11810-    """(reference, change) for each entry an open change builds or fixes, from its `idea:` and
    11811-    `fixes:` lines, which are all that mark an entry taken: nothing edits the register for it, so
    11812-    the base branch's register shows such an entry as it was filed. A shipped change claims its
    11813-    entries until close retires them; a dropped change claims nothing, so its seed is open again
    11814-    with no edit."""
    11815-    claims = []
    11816-    for p in change_dirs(home):
    11817-        rec = load_change(p, home)
    11818-        if rec["stage"] == "dropped":
    11819-            continue
    11820-        claims += [(r, p.name) for r in [*ideas_of(rec), *rec["fixes"]] if r]
    11821-    return claims
    11822-
    11823-

### Call 10

Command:
    cat > .sdlc/work/541-shipped-change-holds-its-seed/plan.md <<'EOF'
    # 541 — Plan

    ## Files to change

    - `scripts/sdlc.py`: `analyze()` returns `holding` beside `open`: every change whose stage isn't
      `dropped`. `cli_status()` (text and `--json`) passes it to `next_up()`, whose docstring says a
      shipped change holds its seeds until close. `next_up()`'s own logic doesn't change.
    - `scripts/board.py`: `register()` passes the same list.
    - `docs/REFERENCE.md`, `guide/process.md`: a shipped change holds its seed until close.
    - `.sdlc/setup.json`, by `sdlc.py record`, since `guide/` changes.
    - `tests/test_sdlc.py`, `tests/test_board.py`, `tests/test_next_up.py` (its `status --json` test
      compares with the list `status` passes).

    Reused: `_open_claims()` and `_nit_claims()` already count a shipped change and leave a dropped one
    out, so `inbox-commit` and `nits` agree with this and don't change.

    ## Work order

    1. `holding`, its three callers and their tests.
    2. The docs.

    ## Tests

    - `test_a_shipped_change_holds_its_seeds_until_close`: `building`, in no group, not `startable`,
      a nit held too, and `status`, `status --all` and `--json` agree; a seed after it reads as it
      does behind an open change; `open` still leaves the change out.
    - `test_a_dropped_change_frees_its_seed`: ready again through the same list.
    - `test_the_register_leaves_out_a_shipped_changes_seed`: the board's count and groups.

    ## Rollback

    `git revert` undoes all of it: nothing is written or published.
    EOF
    python3 - <<'EOF'
    p='tests/test_sdlc.py'; s=open(p,encoding='utf-8').read()
    mark="# ---------------------------------------------------------------- 291: a held change's wait\n"
    assert s.count(mark)==1
    new='''# ---------------------------------------------------------------- 541: what holds a seed


    def _seed_taken(tmp_path: Path, monkeypatch, stage: str) -> Path:
        """A register of two seeds, the second after the first, and two nits, with a change at `stage`
        in its worktree whose `idea:` names the first seed and the first nit."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
        root = _repo(tmp_path)
        nit = (
            "Theme: drafts\\nPaths: `scripts/drafts.py`\\nCost: S\\nValue: low\\n"
            "Raised by: 001-reopen-drafts (correctness)\\n\\n"
        )
        register = root / ".sdlc" / "work" / "inbox.md"
        register.parent.mkdir(parents=True)
        register.write_text(
            "# Ideas\\n\\nSeeds, not a backlog.\\n\\n"
            "## [2026-10-01-1] [idea] Reopen drafts\\n\\nWhy.\\n\\n"
            "## [2026-10-02-1] [idea] Share drafts\\n\\nWhy.\\nAfter: 2026-10-01-1\\n\\n"
            f"## [2026-10-03-1] [nit] A small thing in drafts\\n\\n{nit}"
            f"## [2026-10-03-2] [nit] Another small thing\\n\\n{nit}",
            encoding="utf-8",
            newline="\\n",
        )
        tree = root / ".claude" / "worktrees" / "009-reopen-drafts"
        _git(root, "worktree", "add", "-q", "-b", "009-reopen-drafts", str(tree), "main")
        fm = _fm(id="009", slug="reopen-drafts", stage=stage, idea="[2026-10-01-1, 2026-10-03-1]")
        _change(tree, "009-reopen-drafts", fm)
        return root


    def _status(root: Path, monkeypatch, capsys, *flags: str) -> str:
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status", *flags])
        sdlc.main()
        return capsys.readouterr().out


    def test_a_shipped_change_holds_its_seeds_until_close(tmp_path: Path, monkeypatch, capsys) -> None:
        """541: a change shipped and not closed holds each seed and nit it names, as an open one does,
        in `status`, `status --all` and `status --json`; `analyze()`'s `open` still leaves it out."""
        root = _seed_taken(tmp_path, monkeypatch, "shipped")
        a = sdlc.analyze(root)
        assert a["open"] == [] and [r["id"] for r in a["holding"]] == ["009"]

        found = sdlc.next_up(root, sdlc.load_config(root)[0], a["holding"], date(2026, 10, 25))
        standing = found["seeds"]["2026-10-01-1"]
        assert (standing["state"], standing["change"]) == ("building", "009-reopen-drafts"), standing
        listed = [r["id"] for r in found["items"]] + [r["id"] for g in found["all"] for r in g["items"]]
        assert "2026-10-01-1" not in listed, listed
        assert [b["id"] for b in found["building"]] == ["2026-10-01-1"]
        # The seed after it reads as it does behind an open change: taken, so it can be opened, with a
        # wait on the change until its close.
        after = found["seeds"]["2026-10-02-1"]
        assert (after["state"], after["depends_on"]) == ("ready", ["009"]), after
        assert found["startable"] == 2, "the seed after it and the nit no change takes"

        said = json.loads(_status(root, monkeypatch, capsys, "--json"))["next_up"]
        assert said["seeds"] == found["seeds"] and said["startable"] == 2, said
        text = _status(root, monkeypatch, capsys, "--all")
        assert "1 being built" in text and "Reopen drafts — 009-reopen-drafts" in text, text
        assert "/sdlc:intent 2026-10-01-1" not in text, text


    def test_a_dropped_change_frees_its_seed(tmp_path: Path, monkeypatch, capsys) -> None:
        """541: a dropped change, not yet closed, holds nothing: its seed is ready to build again."""
        root = _seed_taken(tmp_path, monkeypatch, "dropped")
        assert sdlc.analyze(root)["holding"] == []
        said = json.loads(_status(root, monkeypatch, capsys, "--json"))["next_up"]
        standing = said["seeds"]["2026-10-01-1"]
        assert (standing["state"], standing["change"]) == ("ready", None), standing
        assert "2026-10-01-1" in [r["id"] for r in said["items"]], said["items"]
        assert said["seeds"]["2026-10-02-1"]["state"] == "waiting"
        assert said["startable"] == 3, "the seed and both nits"


    '''
    s=s.replace(mark,new+mark); open(p,'w',encoding='utf-8',newline='\n').write(s)

    p='tests/test_board.py'; s=open(p,encoding='utf-8').read()
    mark='''@pytest.mark.portable
    def test_a_register_that_wont_read_is_a_problem_not_a_failure('''
    assert s.count(mark)==1
    s=s.replace(mark,'''@pytest.mark.portable
    def test_the_register_leaves_out_a_shipped_changes_seed(repo, monkeypatch) -> None:
        """541: a seed a shipped change names is held until its close: out of the board's count and
        its groups, as `status` leaves it out."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
        _register(repo)
        before = board.state(repo)["register"]
        assert before["next"]["id"] == "2026-11-02-1"
        _write(
            repo / ".sdlc" / "work" / "009-title" / "intent.md",
            "---\\nid: 009\\nslug: title\\ntier: 1\\nstage: shipped\\ncreated: 2026-11-04\\n"
            "updated: 2026-11-04\\nidea: 2026-11-02-1\\n---\\n\\n# 009 — title\\n",
        )
        reg = board.state(repo)["register"]
        assert reg["count"] == before["count"] - 1, (reg["count"], before["count"])
        assert "2026-11-02-1" not in [r["id"] for g in reg["groups"] for r in g["items"]]
        assert reg["count"] == _status_next(repo)["startable"]


    '''+mark)
    a='''    return sdlc.next_up(root, sdlc.load_config(root)[0], a["open"], date.fromisoformat(a["today"]))
    '''
    assert s.count(a)==1
    s=s.replace(a,'''    cfg = sdlc.load_config(root)[0]
        return sdlc.next_up(root, cfg, a["holding"], date.fromisoformat(a["today"]))
    ''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    sed -n 5025,5062p tests/test_board.py
    uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_sdlc.py::test_a_dropped_change_frees_its_seed tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed 2>&1 | tail -30
Exit: 0
Output:
            monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
            _register(repo)
            before = board.state(repo)["register"]
            assert before["next"]["id"] == "2026-11-02-1"
            _write(
                repo / ".sdlc" / "work" / "009-title" / "intent.md",
                "---\nid: 009\nslug: title\ntier: 1\nstage: shipped\ncreated: 2026-11-04\n"
                "updated: 2026-11-04\nidea: 2026-11-02-1\n---\n\n# 009 — title\n",
            )
            reg = board.state(repo)["register"]
    >       assert reg["count"] == before["count"] - 1, (reg["count"], before["count"])
    E       AssertionError: (4, 4)
    E       assert 4 == (4 - 1)

    tests/test_board.py:5124: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close
    FAILED tests/test_sdlc.py::test_a_dropped_change_frees_its_seed - KeyError: '...
    FAILED tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed
    3 failed in 2.36s

### Call 11

Command:
    python3 - <<'EOF'
    def sub(p, pairs):
        s=open(p,encoding='utf-8').read()
        for a,b,n in pairs:
            assert s.count(a)==n,(p,a,s.count(a)); s=s.replace(a,b)
        open(p,'w',encoding='utf-8',newline='\n').write(s)
    sub('scripts/sdlc.py',[
    ('''        "open": [r for r in changes if r["stage"] not in run_records.STAGE_LIFECYCLE["closes"]],
    ''','''        "open": [r for r in changes if r["stage"] not in run_records.STAGE_LIFECYCLE["closes"]],
            # What holds a register seed, for `next_up()` alone (541): the open changes and those
            # shipped and not yet closed, whose `Close` commit takes the seed out of the register.
            "holding": [r for r in changes if r["stage"] != "dropped"],
    ''',1),
    ('next_up(home, cfg, a["open"], date','next_up(home, cfg, a["holding"], date',2),
    ('''def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dict:
    ''','''def next_up(home: Path, cfg: dict, holding: list[dict], today: date) -> dict:
    ''',1),
    ('''    direction doc, ordered by NEXT_RULES. Read-only, and a missing file adds nothing. Also the
        open milestones with nothing left in their groups, and `After:` lines that can never be met."""
    ''','''    direction doc, ordered by NEXT_RULES. Read-only, and a missing file adds nothing. Also the
        open milestones with nothing left in their groups, and `After:` lines that can never be met.
        `holding` is `analyze()`'s: the changes that hold a seed, the open ones and those shipped, which
        hold theirs until close takes the seed out of the register (541)."""
    ''',1),
    ('''        for r in open_changes
            for ref in [*ideas_of(r)''','''        for r in holding
            for ref in [*ideas_of(r)''',1),
    ('for r in open_changes if r.get("stage") != "dropped"}','for r in holding if r.get("stage") != "dropped"}',1),
    ('open_names = [f"{r[\'id\']}-{r[\'slug\']}" for r in open_changes]','open_names = [f"{r[\'id\']}-{r[\'slug\']}" for r in holding]',1),
    ])
    sub('scripts/board.py',[
    ('sdlc.next_up(home, cfg, a["open"], date','sdlc.next_up(home, cfg, a["holding"], date',1),
    ('''one `next_up()` call on the open changes `status`
        passes it, reshaped''','''one `next_up()` call on the changes `status`
        passes it (`analyze()`'s `holding`), reshaped''',1),
    ])
    sub('tests/test_next_up.py',[('''    want = sdlc.next_up(root, sdlc.load_config(root)[0], a["open"], date.fromisoformat(a["today"]))
    ''','''    cfg = sdlc.load_config(root)[0]
        want = sdlc.next_up(root, cfg, a["holding"], date.fromisoformat(a["today"]))
    ''',1)])
    sub('docs/REFERENCE.md',[
    ('it), or one carrying the `[building]` tag older versions wrote. `status` counts them,','''it), or one carrying the `[building]` tag older versions wrote. A change that has shipped holds its
    seeds and nits the same way until its close takes them out of the register; a dropped one holds
    none. `status` counts them,''',1)])
    sub('guide/process.md',[('fixes; nothing edits the register for it. `[building]`','fixes, until its close; nothing edits the register for it. `[building]`',1)])
    EOF
    grep -n "open_changes" scripts/sdlc.py | sed -n 1,20p
    sed -n 60,70p guide/process.md; sed -n 243,252p scripts/board.py; cat plugins/factory/README.md | grep -n "sdlc.py record" | head -3
    uv run --quiet --script scripts/sdlc.py record; git status --short; git diff --stat
    uv run --group dev ruff check . ; uv run --group dev ruff format --check .
Exit: 0
Output:
     scripts/board.py      |  6 ++---
     scripts/sdlc.py       | 19 ++++++++-----
     tests/test_board.py   | 22 ++++++++++++++-
     tests/test_next_up.py |  3 ++-
     tests/test_sdlc.py    | 75 +++++++++++++++++++++++++++++++++++++++++++++++++++
     8 files changed, 118 insertions(+), 15 deletions(-)
    E501 Line too long (122 > 100)
       --> scripts/board.py:246:101
        |
    244 | def register(root: Path, home: Path, cfg: dict) -> dict:
    245 |     """The register as `status` ranks it (287): one `next_up()` call on the changes `status`
    246 |     passes it (`analyze()`'s `holding`), reshaped and never re-ranked. `count` is its `startable` (455 R2: the ready ideas
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^
    247 |     and bugs and the open nits no open change or seed draft takes, never a waiting seed),
    248 |     `groups` its `all`, in order, each nit row given the `ready` group, so the drawer still lists
        |

    Found 1 error.
    456 files already formatted
    [This command modified 4 files you've previously read: scripts/sdlc.py, tests/test_next_up.py, guide/process.md, docs/REFERENCE.md. Call Read before editing.]

### Call 12

Command:
    uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_sdlc.py::test_a_dropped_change_frees_its_seed tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed tests/test_board.py::test_the_register_is_status_s_ranking tests/test_next_up.py tests/test_defaults.py tests/test_stage_lifecycle.py 2>&1 | tail -30
Exit: 0
Output:
    ........................................................................ [ 30%]
    ........................................................................ [ 61%]
    ........................................................................ [ 92%]
    ..................                                                       [100%]
    234 passed in 41.80s

### Call 13

Command:
    python3 - <<'EOF'
    def sub(p,a,b):
        s=open(p,encoding='utf-8').read(); assert s.count(a)==1,a
        open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
    sub('scripts/board.py','''    passes it (`analyze()`'s `holding`), reshaped and never re-ranked. `count` is its `startable` (455 R2: the ready ideas
        and bugs and the open nits no open change or seed draft takes, never a waiting seed),
        `groups` its `all`, in order, each nit row given the `ready` group, so the drawer still lists
        every open entry, and `next` its first item, or None. A register that won't read is a
        `problem`, never a 500."""''','''    passes it (`analyze()`'s `holding`), reshaped and never re-ranked. `count` is its `startable`
        (455 R2: the ready ideas and bugs and the open nits no change or seed draft holds, never a
        waiting seed), `groups` its `all`, in order, each nit row given the `ready` group, so the
        drawer still lists every open entry, and `next` its first item, or None. A register that won't
        read is a `problem`, never a 500."""''')
    sub('guide/process.md','''fixes, until its close; nothing edits the register for it. `[building]` is the tag older versions wrote on an idea
    a change was building, still read as being built. A `[seed]` tag, from before ideas had their
    own, reads as `[idea]`.''','''fixes, until its close; nothing edits the register for it. `[building]` is the tag older versions
    wrote on an idea a change was building, still read as being built. A `[seed]` tag, from before
    ideas had their own, reads as `[idea]`.''')
    EOF
    uv run --quiet --script scripts/sdlc.py record; git diff scripts guide docs .sdlc/setup.json
Exit: 0
Output:
                 home, doc["items"], open_names, cfg["git"]["base"], history()
             )
    @@ -15214,7 +15219,7 @@ def cli_status(root: Path, home: Path, args) -> int:
             # the product doc's open outcome ids, null with no doc: the `serves:` an intent autopilot
             # opens may name (253).
             cfg = load_config(home)[0]
    -        found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    +        found = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))
             product = product_doc(home, cfg)
             outcomes = None if product is None else [
                 i["id"] for i in product["items"] if i["status"] == "open"
    @@ -15363,7 +15368,7 @@ def cli_status(root: Path, home: Path, args) -> int:
         a["unpushed"] = _nudge(home, cfg)
         a["cases_nudge"] = cases_nudge(_cases_report(home, None))
         # Here, not in `analyze()`: `vet` never reads the registers for what comes next.
    -    a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    +    a["next_up"] = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))
         words = severities(home, cfg)
         fixing = {f for r in a["open"] for f in r.get("fixes") or []}
         bugs = [b for b in bug_entries(home, words)[0] if b["id"] not in fixing]

### Call 14

Command:
    uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed 2>&1 | grep -E "^E  |^FAILED|passed|failed"
Exit: 0
Output:
    E       AssertionError: assert ([] == []
    E
    E         Use -v to get more diff and [] == ['009']
    E
    E         Right contains one more item: '009'
    E         Use -v to get more diff)
    E       AssertionError: (4, 4)
    E       assert 4 == (4 - 1)
    FAILED tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close
    FAILED tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed
    2 failed in 3.57s

### Call 15

Command:
    uv run --group dev pytest -q tests/test_sdlc.py::test_a_dropped_change_frees_its_seed 2>&1 | grep -E "^E  |^FAILED|passed|failed"
Exit: 0
Output:
    E       AssertionError: assert [{'id': '009'...ier': 1, ...}] == []
    E
    E         Left contains one more item: {'id': '009', 'slug': 'reopen-drafts', 'dir': '.claude/worktrees/009-reopen-drafts/.sdlc/work/009-reopen-drafts', 'tier': 1, ...}
    E         Use -v to get more diff
    FAILED tests/test_sdlc.py::test_a_dropped_change_frees_its_seed - AssertionEr...
    1 failed in 0.84s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E         ■ Next up: 2
    E             drafts
    E               nit S  A small thing in drafts  (81d)  → /sdlc:intent pay down the [drafts] nits
    E               nit S  Another small thing  (81d)  → /sdlc:intent pay down the [drafts] nits
    E             (no theme)
    E               idea  Reopen drafts  (83d)  → /sdlc:intent 2026-10-01-1
    E             1 waiting on earlier seeds
    E
    E         ■ Problems: 0
    E             none ✅
    E
    E         ■ Needs you: 0
    E             nothing
    E
    E       assert ('1 being built' in '<tmp>/pytest-of-<user>/pytest-5021/test_a_shipped_change_holds_...sdlc:intent 2026-10-01-1\n    1 waiting on e
    E       AssertionError: (4, 4)
    E       assert 4 == (4 - 1)
    FAILED tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close
    FAILED tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed
    2 failed in 1.29s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: {'items': [{'rule': 'nits', 'label': 'nits', 'title': '[drafts] 2 open, cost S', 'id': None, ...}, {'rule': 'idea', 'l...: [{'id': '2026-10-01-1', 'title': 'Reopen drafts', 'op
    E       assert ({'2026-10-01-...ends_on': []}} == {'2026-10-01-...on': ['009']}}
    E
    E         Differing items:
    E         {'2026-10-01-1': {'state': 'ready', 'change': None, 'after': [], 'depends_on': []}} != {'2026-10-01-1': {'state': 'building', 'change': '009-reopen-drafts', 'after': [], 'depends_on': []}}
    E         {'2026-10-02-1': {'state': 'waiting', 'change': None, 'after': [{'id': '2026-10-01-1', 'title': 'Reopen drafts', 'open': True, 'change': None}], 'depends_on': []}} != {'2026-10-02-1': {'stat
    E         Use -v to get more diff)
    FAILED tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close
    1 failed in 0.39s

### Call 18

Command:
    git diff scripts | grep '^[+-]'; git grep -n 'next_up(.*a\["' -- scripts
Exit: 0
Output:
    +        "holding": [r for r in changes if r["stage"] != "dropped"],
    -def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dict:
    +def next_up(home: Path, cfg: dict, holding: list[dict], today: date) -> dict:
    -    open milestones with nothing left in their groups, and `After:` lines that can never be met."""
    +    open milestones with nothing left in their groups, and `After:` lines that can never be met.
    +    `holding` is `analyze()`'s: the changes that hold a seed, the open ones and those shipped, which
    +    hold theirs until close takes the seed out of the register (541)."""
    -        for r in open_changes
    +        for r in holding
    -    live = {f"{r['id']}-{r['slug']}" for r in open_changes if r.get("stage") != "dropped"}
    +    live = {f"{r['id']}-{r['slug']}" for r in holding if r.get("stage") != "dropped"}
    -        open_names = [f"{r['id']}-{r['slug']}" for r in open_changes]
    +        open_names = [f"{r['id']}-{r['slug']}" for r in holding]
    -        found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    +        found = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))
    -    a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    +    a["next_up"] = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))
    scripts/board.py:253:        found = sdlc.next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))
    scripts/sdlc.py:15222:        found = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))
    scripts/sdlc.py:15371:    a["next_up"] = next_up(home, cfg, a["holding"], date.fromisoformat(a["today"]))

### Call 19

Command:
    git grep -nE 'a\["open"\], date|open_changes' -- docs guide README.md plugins/factory/README.md AGENTS.md; git grep -n "open change names\|taken by an open change\|open change already takes" -- docs README.md guide AGENTS.md skills plugins/factory; cat > .sdlc/work/541-shipped-change-holds-its-seed/notes.md <<'EOF'
    # 541 — Notes

    - [ ] `status`'s `■ Bugs` count leaves out a bug an open change fixes, read from `analyze()`'s
      `open`, so a bug a shipped change fixes counts as open until its close. Left as it is: the
      intent keeps every other reader of `open` unchanged.
    EOF
Exit: 0
Output:
    docs/REFERENCE.md:1106:names is taken by an open change, it can be opened, by `/sdlc-factory:build <id>` or
    docs/REFERENCE.md:1123:open change names on its `idea:` or `fixes:` line, which is all intent writes for it (the register
    plugins/factory/README.md:102:A seed whose `After:` seeds are each taken by an open change is opened the same way: `seed` gives
    plugins/factory/README.md:108:named), an open change already takes it, or no entry has the id.
    plugins/factory/scripts/autopilot.py:354:    bounds' seeds or themes: never a seed an open change already takes (which `next_up` leaves
    plugins/factory/skills/build/seed.md:37:taken yet, an open change already takes it, or no entry has the id) or an open nit no change takes,
    skills/intent/SKILL.md:62:no change has taken yet) or `building` (an open change already takes it) is named with that
    skills/status/SKILL.md:106:open change already takes). Recommend the command `status` names, as printed, never one you

### Call 20

Command:
    uv run --group dev pytest -q tests/test_sdlc.py::test_a_shipped_change_holds_its_seeds_until_close tests/test_sdlc.py::test_a_dropped_change_frees_its_seed tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed tests/test_board.py::test_the_register_is_status_s_ranking tests/test_next_up.py tests/test_stage_lifecycle.py tests/test_defaults.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 17%]
    ........................................................................ [ 34%]
    ........................................................................ [ 51%]
    ........................................................................ [ 68%]
    ........................................................................ [ 85%]
    ............................................................             [100%]
    420 passed in 79.36s (0:01:19)

### Call 21

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    457 files already formatted

### Call 22

Command:
    uv run --quiet --script scripts/sdlc.py drift; git status --short
Exit: 0
Output:
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets",
              "## Horizon"
            ]
          }
        }
      }
    }
     M .sdlc/setup.json
     M docs/REFERENCE.md
     M guide/process.md
     M scripts/board.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_next_up.py
     M tests/test_sdlc.py
    ?? .sdlc/work/541-shipped-change-holds-its-seed/

