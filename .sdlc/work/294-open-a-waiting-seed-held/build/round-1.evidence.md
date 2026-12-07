# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 72186dd1-df04-4fe8-ab9c-1b16e6c581f7
Task: build

### Call 1

Command:
    ls .sdlc/work/294-open-a-waiting-seed-held && cat .sdlc/work/294-open-a-waiting-seed-held/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `uv run --group dev pytest -q tests/test_next_up.py tests/test_factory_seed.py tests/test_skills.py -n auto`:
      all pass.
    - `uv run --quiet --script scripts/sdlc.py status --json` from the main checkout prints
      `next_up.seeds` with an entry for every idea and bug. While a change naming a seed's `After:`
      entry is open, that seed's `depends_on` holds the change's number. Its `items` are unchanged
      from before the change.
    - **The person's checks** (each a paid model call, never a requirement's check):
      - `sdlc.py run-cases` for the `build` and `intent` cases.
      - One real run: with a seed whose `After:` seed is an open change, run
        `/sdlc-factory:build <id>` from the main checkout. Healthy looks like this: no spec-writer run
        for a Tier 2; a question opening with the wait, its first answer `yes, hold until <n> land`;
        after the yes, a change at `stage: plan` with `depends_on: [<n>]` and `runs/held.md`; and
        `/sdlc:status` showing it held, not the seed as waiting.
      - With a seed whose `After:` seed is open but untaken: the refusal names that seed and says no
        change has taken it.

    ?? .sdlc/work/294-open-a-waiting-seed-held/
    816bcd7a Retire 2026-12-07-24
    aff71496 Close 293-park-module-and-child-env
    aface313 The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env

### Call 2

Command:
    grep -n "def next_up\|def _seed_state\|def cli_status\|\"next_up\"" scripts/sdlc.py | head; grep -n "def _seed_items\|def cmd_seed\b\|def cmd_seed(\|def _group_closed\|def cmd_seed_start\|def missing_nits\|def held_question\|def seed_question\|def seed_preview\|def _shown_refusals\|def cmd_open_seed\|def waits_on\|def dep_states\|def depends_ids\|def seed_ids\|def cmd_hold\|def seed_command" plugins/factory/scripts/*.py
Exit: 0
Output:
    8054:def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dict:
    11970:    nxt = a.get("next_up")
    12074:def cli_status(root: Path, home: Path, args) -> int:
    12088:        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"]},
    12190:    a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    plugins/factory/scripts/factory.py:1569:def held_question(question: str, waits: list[dict], who: str, seed: bool) -> tuple[str, dict]:
    plugins/factory/scripts/factory.py:1710:def depends_ids(text: str) -> list[str]:
    plugins/factory/scripts/factory.py:1746:def dep_states(
    plugins/factory/scripts/factory.py:1819:def waits_on(
    plugins/factory/scripts/factory.py:5079:def cmd_hold(root: Path, ident: str, on: str) -> int:
    plugins/factory/scripts/factory.py:7974:def _seed_items(main: Path) -> tuple[list[dict], list[str] | None, str | None]:
    plugins/factory/scripts/factory.py:8027:def seed_ids(folder: Path) -> list[str] | None:
    plugins/factory/scripts/factory.py:8095:def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
    plugins/factory/scripts/factory.py:8325:def seed_question(
    plugins/factory/scripts/factory.py:8370:def seed_preview(
    plugins/factory/scripts/factory.py:8396:def missing_nits(folder: Path, tier: int) -> list[str]:
    plugins/factory/scripts/factory.py:8413:def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    plugins/factory/scripts/factory.py:8539:def _shown_refusals(main: Path, folder: Path, seed: str, tier: str | None) -> list[str]:
    plugins/factory/scripts/factory.py:8594:def _group_closed(main: Path, group: list[dict]) -> list[str]:
    plugins/factory/scripts/factory.py:8628:def cmd_open_seed(root: Path, seed: str) -> int:

### Call 3

Command:
    grep -n "def test_a_seed_whose_after_seed_is_being_built\|def test_a_seed_waits_while\|def test_next_up_is_empty_without\|def test_status_json\|^def _\|^def [a-z_]*(" tests/test_next_up.py | head -60
Exit: 0
Output:
    448:def _mixed(root: Path) -> None:
    465:def test_each_rule_is_ready_or_needs_a_decision(tmp_path: Path) -> None:
    478:def test_status_splits_next_up_into_ready_then_decide(tmp_path: Path, capsys, monkeypatch) -> None:
    496:def test_status_all_offers_a_theme_s_ideas_as_one_change(tmp_path: Path, capsys, monkeypatch):
    519:def test_a_change_taking_two_seeds_leaves_both_out(tmp_path: Path) -> None:
    528:def test_a_milestone_seed_shipped_second_on_an_idea_line_is_shipped(tmp_path: Path) -> None:
    537:def test_status_counts_a_milestone_with_a_retired_seed_done(tmp_path: Path) -> None:
    556:def test_themes_count_every_open_entry_by_kind_best_ranked_first(
    585:def test_status_all_lists_every_candidate_once_by_theme(
    610:def test_open_change_shows_when_it_was_last_touched(tmp_path: Path, capsys, monkeypatch) -> None:
    630:def test_a_folder_in_the_main_checkout_is_touched_only_by_its_own_files(
    656:def test_a_stopped_factory_run_is_marked_on_its_status_line(
    700:def test_status_points_at_the_themes_pass_from_five_themeless(
    726:def test_inbox_commit_records_a_themes_pass_as_one_update(tmp_path: Path, capsys) -> None:
    751:def test_next_up_lists_what_open_changes_build(tmp_path: Path) -> None:
    775:def test_status_counts_and_lists_what_is_being_built(tmp_path: Path, capsys, monkeypatch) -> None:
    803:def _factory_on(monkeypatch) -> None:
    808:def test_a_seed_names_build_with_the_factory_on(tmp_path: Path, monkeypatch) -> None:
    821:def test_a_seed_neither_path_opens_names_its_fix(tmp_path: Path, monkeypatch) -> None:
    842:def test_status_all_names_build_for_a_theme_with_the_factory_on(

### Call 4

Command:
    wc -l tests/test_factory_seed.py && grep -n "^def \|^@pytest\|^[A-Z_]* = " tests/test_factory_seed.py | head -150
Exit: 0
Output:
    1021:def test_worktree_setup_runs_once_after_new_and_never_before_the_yes(
    1071:def test_a_failed_worktree_setup_is_reported_not_a_stop(tmp_path, capsys, monkeypatch) -> None:
    1087:def test_setup_sees_no_marker_and_no_share(tmp_path, monkeypatch) -> None:
    1099:def test_open_seed_refuses_under_autopilot(tmp_path, capsys, monkeypatch) -> None:
    1116:def test_a_held_seed_opens_with_depends_on_and_no_builder_run(
    1163:GITHUB = '[archive]\ntarget = "github"\n\n[git]\npush = []\n'
    1167:def test_nothing_public_before_the_yes(tmp_path, capsys, monkeypatch, gh) -> None:
    1197:@pytest.mark.portable
    1198:def test_seed_copies_are_autopilots(tmp_path) -> None:
    1211:def _status_commands(root: Path, monkeypatch) -> dict[str, str]:
    1219:def test_status_names_build_only_where_seed_takes_it(tmp_path, capsys, monkeypatch) -> None:
    1250:SKILL = ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md"
    1251:RUN = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'
    1254:def _bash_commands(text: str) -> list[tuple[int, str]]:
    1266:@pytest.mark.portable
    1267:def test_build_skill_opens_a_seed_behind_its_one_wait() -> None:
    1287:@pytest.mark.portable
    1288:def test_build_skill_opens_a_group_and_reports_its_setup() -> None:
    1306:@pytest.mark.portable
    1307:def test_seed_commands_are_documented() -> None:

### Call 5

Command:
    grep -n "S1\|S2\|S3\|S4\|seed\|hold" plugins/factory/skills/build/SKILL.md | head -80; ls plugins/factory/skills/build/
Exit: 0
Output:
    374:`hold.answer` (`yes, hold until 288 and 290 land`), with `yes` second. That answer, chosen or
    375:typed, is the hold, never a `yes, <words>` direction: run Step 3's hold, and nothing after it. An
    376:answer in `hold.typed` is left out of the dialog, and is still taken when typed in Other.
    377:`hold.answer` is a yes option and carries the same preview as `yes`.
    381:then `start`'s `preview` with a spec draft, or `start`'s `preview` alone without one or for a seed
    382:(whose own holds the intent and the spec's Requirements), each exactly as printed, as the
    384:and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them
    387:parentheses, right after what the preview holds, and stop.
    395:ship's `findings.md` is: it writes only the change's own uncommitted folder, holds only the
    407:**On the hold's answer** (`hold.answer`, chosen or typed), open and hold the change, and start no
    408:agent. For a seed, run `open-seed` first, as below. With a spec draft, run `write-spec` and
    412:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on>
    415:`--on` takes `hold.on`'s numbers joined by commas. `hold` adds them to the change's
    422:**For a seed, first open the change** the yes approved:
    425:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
    435:`decisions.md` with it, records its `closes:`, syncs the issue and removes the seed folder. It
    441:below as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s `head`
    547:     its `holder`, the next `retry` and the `deadline`, which the host's answer never moves).
    718:     resource and its holder, and leave it. The person frees the resource and reruns
    SKILL.md

### Call 6

Command:
    grep -n "Step 0\|status\|register id\|depends_on" skills/intent/SKILL.md | head -40; ls skills/intent
Exit: 0
Output:
    16:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status *)'
    37:## Step 0 — Orient (mechanical, no confirmation needed)
    41:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status && \
    51:argument that is an entry's id (`2026-10-01-2`, as `/sdlc:status` prints it) names that entry, and
    52:several ids name several, a theme's seeds taken as one change (`status --all` prints the command
    63:When `status` printed `■ Setup`, say that line once, as printed, before Step 1, and go on: the
    67:open changes in other worktrees are listed by `status`. If `config` says `work.ignored: true`, stop
    74:**An argument holding `;` is a batch:** several changes, each a group of register ids, opened in
    102:  (`status` lists them): each one goes on the frontmatter's `depends_on:` line by id,
    103:  `depends_on: [003]`, and a tracker that links issues shows it as blocked by that one. When the
    204:`/sdlc:status` showed earlier. Other sessions open changes too, and a number shown here is only
    299:under `depends_on:`, exactly as shown in Step 3.
    304:entry by it. That line is all that marks a seed taken: `status`, `bugs`, `nits` and `groups` read
    309:add `fixes: [<id>, <id>]` under `depends_on:`, each bug's id, and draft the Problem from the
    310:entry's own description and repro. Leave the entry as it is, tag and all: `status` leaves out a
    315:`depends_on:`, every number of each, so the issues they were filed from close with the change. `/sdlc:ship`
    batch.md
    SKILL.md

### Call 7

Command:
    grep -n '"after"' scripts/sdlc.py | head -20; grep -n "def inbox_entries" scripts/sdlc.py
Exit: 0
Output:
    1589:            if body.group(1) == "After" and not current["after"]:
    1590:                current["after"] = refs_in(body.group(2))
    1597:        e["after"] = [by_id.get(r, r) for r in e["after"]]
    2782:GROUP_KEYS = ("as", "tier", "after")
    2788:    group: dict = {"ids": [], "slug": None, "tier": None, "after": None}
    2802:                group["slug" if word == "as" else "after"] = slugify(value) or value
    2815:        ready = next((g for g in waiting if not g["after"] or g["after"] in placed), None)
    2890:        if g["after"] and g["after"] not in by_slug:
    2892:        elif g["after"] and (made := by_slug[g["after"]]["created"]):
    2894:    order, cycle = _group_order([g for g in groups if g["after"] in (None, *by_slug)])
    8001:    if any(t in open_titles for t in entry["after"]):
    8083:    dangling = {t for e in ideas for t in e["after"] if t not in known}
    8113:                "priority": entry_priority(e), "after": list(e["after"])}  # fmt: skip
    8149:                seed(rule, f'next in series after "{e["after"][-1]}"', e)
    8151:                if e["after"] and not any(t in known or t in unmet for t in e["after"])
    8190:        for t in e["after"]
    8193:    waiting = {e["title"]: e["after"] for e in ideas if states[e["title"]] == "waiting"}
    8264:                  "cost": n["cost"], "issues": [], "after": [],
    8273:                 "issues": entry_issues(e), "after": list(e["after"])}
    1556:def inbox_entries(root: Path) -> list[dict]:

### Call 8

Command:
    grep -n "def analyze" scripts/sdlc.py && sed -n "$(grep -n 'def analyze' scripts/sdlc.py | cut -d: -f1),+60p" scripts/sdlc.py | grep -n "stage\|open\b\|\"open\"" | head
Exit: 0
Output:
    1903:def analyze(root: Path, today: date | None = None) -> dict:
    25:        tier, stage = rec["tier"], rec["stage"]
    27:        if stage == "dropped":
    44:                        "detail": f"stage: dropped with no `## {DROPPED}` section saying why: "
    51:        # A finding still `open` is a review not yet answered, which only `ship` refuses.
    54:        if tier is None or stage is None:
    57:            if tier != 2 or stage not in due_from:

### Call 9

Command:
    sed -n 392,400p tests/test_next_up.py && tail -30 tests/test_next_up.py && grep -n "^import json\|^import" tests/test_next_up.py
Exit: 0
Output:
        """284: a theme's ideas taken as one change are build's, through status's own printing."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
            _entry("2026-10-02", "Sync drafts", "idea", "Theme: drafts"),
            _nit("004-1", "drafts", "2026-10-04"),
        )
        _factory_on(monkeypatch)
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
        sdlc.main()
        out = capsys.readouterr().out
        assert "→ /sdlc-factory:build 2026-10-01-1 2026-10-02-1  (its ideas as one change)" in out
        assert "→ /sdlc-factory:build 2026-10-01-1\n" in out
        assert "→ /sdlc:intent pay down the [drafts] nits" in out, "free words stay intent's"
    6:import importlib.util
    7:import os
    8:import subprocess
    12:import pytest

### Call 10

Command:
    cat >> tests/test_next_up.py <<'EOF'


    # ---------------------------------------------------------------- 294: a seed's standing


    def _after(day: str, title: str, *after: str) -> str:
        return _entry(day, title, "idea", "After: " + ", ".join(f'"{t}"' for t in after))


    @pytest.mark.portable
    def test_a_seeds_standing_names_each_after_seed_and_its_change(tmp_path: Path) -> None:
        """294 R1: `seeds` holds every idea and bug with an id: its state, the change taking it, each
        `After:` seed with its id, whether it is still open and the change taking it, and the taken
        ones' numbers on `depends_on`, as text, ascending by value."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Reopen drafts"),
            _entry("2026-10-02", "Share drafts"),
            _after("2026-10-03", "Sync drafts", "Reopen drafts", "Share drafts", "Gone drafts"),
            _entry("2026-10-04", "Saving twice", "bug", "Severity: high"),
            _nit("004-1", "drafts", "2026-10-04"),
        )
        nxt = _next(root, [{"id": "009", "slug": "reopen", "ideas": ["2026-10-01-1"]}])
        seeds = nxt["seeds"]
        assert set(seeds) == {"2026-10-01-1", "2026-10-02-1", "2026-10-03-1", "2026-10-04-1"}
        assert seeds["2026-10-01-1"] == {
            "state": "building", "change": "009-reopen", "after": [], "depends_on": [],
        }  # fmt: skip
        assert seeds["2026-10-04-1"] == {
            "state": "ready", "change": None, "after": [], "depends_on": [],
        }  # fmt: skip
        assert seeds["2026-10-03-1"] == {
            "state": "waiting",
            "change": None,
            "after": [
                {"id": "2026-10-01-1", "title": "Reopen drafts", "open": True, "change": "009-reopen"},
                {"id": "2026-10-02-1", "title": "Share drafts", "open": True, "change": None},
                {"id": None, "title": "Gone drafts", "open": False, "change": None},
            ],
            "depends_on": ["009"],
        }

        # Both taken: ready, and the numbers sorted by value, `1000` after `999`.
        nxt = _next(root, [{"id": "1000", "slug": "reopen", "ideas": ["2026-10-01-1"]},
                           {"id": "999", "slug": "share", "ideas": ["2026-10-02-1"]}])  # fmt: skip
        sync = nxt["seeds"]["2026-10-03-1"]
        assert (sync["state"], sync["depends_on"]) == ("ready", ["999", "1000"]), sync


    @pytest.mark.portable
    def test_an_after_seed_held_only_by_a_dropped_change_still_waits(tmp_path: Path) -> None:
        """294 R2: a change at `stage: dropped`, waiting on close, takes no `After:` seed."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Reopen drafts"),
            _after("2026-10-02", "Share drafts", "Reopen drafts"),
        )
        dropped = [{"id": "009", "slug": "reopen", "stage": "dropped", "ideas": ["2026-10-01-1"]}]
        share = _next(root, dropped)["seeds"]["2026-10-02-1"]
        assert share["state"] == "waiting" and share["depends_on"] == [], share
        assert share["after"][0]["change"] is None, share
        assert _next(root, dropped)["waiting"] == 1


    @pytest.mark.portable
    def test_an_opened_and_held_seed_is_building_not_waiting(tmp_path: Path) -> None:
        """294 R3: once a change names the seed on `idea:`, it is `building`, in neither `items` nor
        the waiting count, so never both a waiting seed and a held change."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Reopen drafts"),
            _after("2026-10-02", "Share drafts", "Reopen drafts"),
        )
        nxt = _next(root, [{"id": "009", "slug": "reopen", "ideas": ["2026-10-01-1"]},
                           {"id": "010", "slug": "share", "stage": "plan",
                            "ideas": ["2026-10-02-1"]}])  # fmt: skip
        share = nxt["seeds"]["2026-10-02-1"]
        assert (share["state"], share["change"]) == ("building", "010-share"), share
        assert nxt["items"] == [] and nxt["waiting"] == 0


    def test_status_json_carries_each_seeds_standing(tmp_path: Path, capsys, monkeypatch) -> None:
        """294 R4: `status --json` gives `next_up.seeds` beside `items` and `warnings`, `items` as
        `next_up()` ranks them."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Reopen drafts"),
            _after("2026-10-02", "Share drafts", "Reopen drafts"),
            _entry("2026-10-03", "Sync drafts"),
        )
        _write(
            root,
            ".sdlc/work/009-reopen/intent.md",
            "---\nid: 009\nslug: reopen\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
            "updated: 2026-10-20\nidea: 2026-10-01-1\n---\n\n# 009 — reopen\n",
        )
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--json"])
        sdlc.main()
        data = json.loads(capsys.readouterr().out)["next_up"]
        assert set(data) == {"items", "warnings", "seeds"}
        assert data["seeds"]["2026-10-02-1"]["depends_on"] == ["009"]
        a = sdlc.analyze(root)
        want = sdlc.next_up(root, sdlc.load_config(root)[0], a["open"], date.fromisoformat(a["today"]))
        assert json.dumps(data["items"]) == json.dumps(want["items"])
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    python3 - <<'EOF'
    p='tests/test_next_up.py'
    s=open(p).read()
    s=s.replace("import importlib.util\nimport os\n","import importlib.util\nimport json\nimport os\n",1)
    s=s.replace('''        "building": [], "themeless": 0, "all": [],
        }  # fmt: skip''','''        "building": [], "themeless": 0, "all": [], "seeds": {},
        }  # fmt: skip''',1)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_next_up.py -k "standing or dropped_change or opened_and_held or empty_without" 2>&1 | tail -8
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/294-open-a-waiting-seed-held/tests/test_next_up.py:966: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_next_up.py::test_next_up_is_empty_without_registers - Asser...
    FAILED tests/test_next_up.py::test_a_seeds_standing_names_each_after_seed_and_its_change
    FAILED tests/test_next_up.py::test_an_after_seed_held_only_by_a_dropped_change_still_waits
    FAILED tests/test_next_up.py::test_an_opened_and_held_seed_is_building_not_waiting
    FAILED tests/test_next_up.py::test_status_json_carries_each_seeds_standing - ...
    5 failed, 36 deselected in 11.23s

### Call 12

Command:
    uv run --group dev pytest -q -n auto tests/test_next_up.py 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........................................                                [100%]
    41 passed in 2.95s

### Call 13

Command:
    grep -rn '"themeless"' tests/ scripts/board.py | grep -v test_next_up | head; grep -n "_seed_items" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7974:def _seed_items(main: Path) -> tuple[list[dict], list[str] | None, str | None]:
    plugins/factory/scripts/factory.py:8142:    items, open_ids, why_items = _seed_items(main) if not why else ([], None, None)
    plugins/factory/scripts/factory.py:8455:    _, open_ids, why_items = _seed_items(main) if not refusals and not why else ([], None, None)
    plugins/factory/scripts/factory.py:8597:    items, _, why = _seed_items(main)

### Call 14

Command:
    sed -n 1180,1250p tests/test_factory_seed.py && sed -n 1,60p tests/factory_helpers.py | grep -n "def _run" -A12
Exit: 0
Output:
            if command == f"/sdlc-factory:build {ids}":
                assert code == 0 and out["refusals"] == [], (ids, out)
                _run(capsys, factory.cmd_seed, root, ids.split()[0], True)
            else:
                assert command.startswith("fix ") and BAD_ISSUE in command, (ids, command)
                assert code == 1 and any("Issue:" in r for r in out["refusals"]), (ids, out)

        # A host that ignores the folder never tracked it: `check-ignore` reads the index.
        (root / ".gitignore").write_text(".claude/worktrees/\n.sdlc/work/\n", encoding="utf-8")
        _git(root, "rm", "-q", "--cached", ".sdlc/work/inbox.md")
        _git(root, "commit", "-qam", "ignore the work folder")
        assert set(_status_commands(root, monkeypatch).values()) == {"/sdlc:setup"}
        code, out = _run(capsys, factory.cmd_seed, root, IDEA)
        assert code == 1 and any("ignored" in r for r in out["refusals"]), out


    # ---------------------------------------------------------------- R14, R16: the skill and docs


    SKILL = ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md"

### Call 15

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    # ---------------------------------------------------------------- 294: a seed that waits

    WAITS = "2026-12-04-40"
    BOTH = "2026-12-04-41"
    OLD = "2026-12-04-42"
    AFTER_OLD = "2026-12-04-43"
    AFTER_REGISTER = f"""
    ## [{WAITS}] [idea] Sync kept drafts

    After: {IDEA}

    Sync them.

    ## [{BOTH}] [idea] Merge kept drafts

    After: {IDEA}, {BUG}

    Merge them.

    ## [{OLD}] [building] Older drafts work

    Tagged by hand.

    ## [{AFTER_OLD}] [idea] Tidy older drafts

    After: {OLD}

    Tidy them.
    """


    def _after_host(tmp_path: Path, config: str = "") -> Path:
        """`_host()` with seeds whose `After:` lines name its idea, its bug and a legacy tagged one."""
        root = _host(tmp_path, config)
        register = root / ".sdlc" / "work" / "inbox.md"
        register.write_text(REGISTER + AFTER_REGISTER, encoding="utf-8", newline="\n")
        _git(root, "commit", "-qam", "seeds that wait")
        return root


    OLD_WORDS = "unknown, or an open change takes it"


    @needs_uv
    def test_seed_gives_the_after_seeds_changes_as_depends_on(tmp_path, capsys) -> None:
        """294 R5: a seed whose `After:` seeds are each taken is accepted, and `seed` gives their
        changes' numbers as `depends_on`, the group's union; a taken `After:` seed with no change to
        name (a legacy tag) is a warning, not a number."""
        root = _after_host(tmp_path)
        _taken(root, IDEA)
        code, out = _run(capsys, factory.cmd_seed, root, WAITS)
        assert code == 0 and out["depends_on"] == ["009"] and out["warnings"] == [], out
        _run(capsys, factory.cmd_seed, root, WAITS, True)
        code, out = _run(capsys, factory.cmd_seed, root, [FILED, WAITS])
        assert code == 0 and out["depends_on"] == ["009"], out
        _run(capsys, factory.cmd_seed, root, FILED, True)
        code, out = _run(capsys, factory.cmd_seed, root, AFTER_OLD)
        assert code == 0 and out["depends_on"] == [], out
        [warning] = out["warnings"]
        assert OLD in warning and "[building]" in warning, warning
        _run(capsys, factory.cmd_seed, root, AFTER_OLD, True)
        code, out = _run(capsys, factory.cmd_seed, root, IDEA.replace("34", "38"))
        assert code == 1, "a nit's id is a nit's refusal"


    @needs_uv
    def test_seed_refusals_say_why_a_seed_is_not_open(tmp_path, capsys) -> None:
        """294 R6: each id that isn't ready is refused with its reason: it waits on its `After:`
        seeds (each named, with whether a change took it), an open change takes it (named) or a tag
        does, or no entry has the id; never the old words."""
        root = _after_host(tmp_path)
        code, out = _run(capsys, factory.cmd_seed, root, WAITS)
        [why] = out["refusals"]
        assert code == 1 and why.startswith(f"{WAITS} waits on its After: seeds"), why
        assert f"{IDEA} (no change has taken it)" in why, why
        _taken(root, IDEA)
        cases = {
            BOTH: [f"{BOTH} waits on its After: seeds", f"{IDEA} (taken by 009-keep-drafts)",
                   f"{BUG} (no change has taken it)"],
            IDEA: [f"{IDEA} is already taken by open change 009-keep-drafts"],
            OLD: [f"{OLD} is tagged [building]"],
            "2026-01-01-1": ["2026-01-01-1: no entry in the register has that id"],
        }  # fmt: skip
        for seed, words in cases.items():
            code, out = _run(capsys, factory.cmd_seed, root, seed)
            [why] = out["refusals"]
            assert code == 1 and all(w in why for w in words), (seed, why)
            assert OLD_WORDS not in why and "isn't among" not in why, why


    @needs_uv
    def test_open_seed_says_why_a_seed_is_no_longer_open(tmp_path, capsys, monkeypatch) -> None:
        """294 R7: `open-seed` refuses a group member no longer ready with the same three reasons."""
        root = _after_host(tmp_path)
        _taken(root, IDEA)
        code, out = _run(capsys, factory.cmd_seed, root, WAITS)
        assert code == 0, out
        folder = root / SEEDS / WAITS
        draft = _draft(1).replace("depends_on:\n", "depends_on: [009]\n")
        (folder / "intent.md").write_text(draft, encoding="utf-8", newline="\n")
        code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
        assert code == 0, out
        intent = root.parent / "wt" / ".sdlc" / "work" / "009-keep-drafts" / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("stage: plan", "stage: dropped"),
                          encoding="utf-8", newline="\n")  # fmt: skip
        code, out = _run(capsys, factory.cmd_open_seed, root, WAITS)
        [why] = out["refusals"]
        assert code == 1 and f"{WAITS} waits on its After: seeds" in why, why
        assert f"{IDEA} (no change has taken it)" in why, why
        register = root / ".sdlc" / "work" / "inbox.md"
        register.write_text(REGISTER, encoding="utf-8", newline="\n")
        code, out = _run(capsys, factory.cmd_open_seed, root, WAITS)
        assert code == 1 and out["refusals"] == [f"{WAITS}: no entry in the register has that id"]
        assert not (folder / "opened").exists()
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 16

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    s=s.replace('''    _run(capsys, factory.cmd_seed, root, AFTER_OLD, True)
        code, out = _run(capsys, factory.cmd_seed, root, IDEA.replace("34", "38"))
        assert code == 1, "a nit's id is a nit's refusal"
    ''','')
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n auto tests/test_factory_seed.py -k "depends_on_as or not_open or no_longer_open" 2>&1 | grep -E "Error|assert|passed|failed" | head -20
Exit: 0
Output:
    >       assert code == 1 and why.startswith(f"{WAITS} waits on its After: seeds"), why
    E       AssertionError: 2026-12-04-40 isn't among status's open seeds: unknown, or an open change takes it
    E       assert (1 == 1 and False)
    tests/test_factory_seed.py:1395: AssertionError
            assert code == 0, out
            assert code == 0, out
    >       assert code == 1 and f"{WAITS} waits on its After: seeds" in why, why
    E       AssertionError: 2026-12-04-40 is no longer an open seed: another change took it, or it left the register
    E       assert (1 == 1 and '2026-12-04-40 waits on its After: seeds' in '2026-12-04-40 is no longer an open seed: another change took it, or it left the register')
    tests/test_factory_seed.py:1429: AssertionError
    2 failed in 3.21s

### Call 17

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''def _seed_items(main: Path) -> tuple[list[dict], list[str] | None, str | None]:
        """`sdlc.py status --json`'s `next_up` items and the product doc's open outcome ids (None with
        no product doc), or why they can't be read."""
        code, data, said = _sdlc(["status", "--json"], main)
        if code or data is None:
            return [], None, f"sdlc.py status couldn't be read: {said.strip()[-300:]}"
        items = list((data.get("next_up") or {}).get("items") or [])
        outcomes = data.get("outcomes")
        return items, list(outcomes) if isinstance(outcomes, list) else None, None
    '''
    new='''def _seed_items(main: Path) -> tuple[list[dict], list[str] | None, str | None, dict]:
        """`sdlc.py status --json`'s `next_up` items, the product doc's open outcome ids (None with no
        product doc), or why they can't be read, and each seed's standing by id (`next_up.seeds`,
        294): its `state`, `change`, `after` and `depends_on`."""
        code, data, said = _sdlc(["status", "--json"], main)
        if code or data is None:
            return [], None, f"sdlc.py status couldn't be read: {said.strip()[-300:]}", {}
        found = data.get("next_up") or {}
        items = list(found.get("items") or [])
        seeds = found.get("seeds") if isinstance(found.get("seeds"), dict) else {}
        outcomes = data.get("outcomes")
        return items, list(outcomes) if isinstance(outcomes, list) else None, None, seeds


    def not_open(ident: str, seeds: dict) -> str:
        """Why seed `ident` isn't open, from its standing in `seeds` (294 R6): it waits on its
        `After:` seeds, each named with the change that took it or none; an open change takes it, or
        a `[building]` tag; or no entry in the register has that id."""
        seed = seeds.get(ident)
        if seed is None:
            return f"{ident}: no entry in the register has that id"
        if seed.get("state") == "waiting":
            after = [
                f"{a.get('id') or a.get('title')} ("
                + (f"taken by {a['change']}" if a.get("change") else "no change has taken it") + ")"
                for a in seed.get("after") or [] if a.get("open")
            ]  # fmt: skip
            return (
                f"{ident} waits on its After: seeds, {_listed(after)}: it opens once a change has "
                "taken each"
            )
        if seed.get("state") == "building":
            if seed.get("change"):
                return f"{ident} is already taken by open change {seed['change']}"
            return f"{ident} is tagged [building]: an open change takes it"
        return f"{ident} isn't ready to open"


    def after_warnings(ident: str, seeds: dict) -> list[str]:
        """A taken `After:` seed of `ident` with no change to name, a legacy `[building]` tag, which
        sets no wait (294 R5)."""
        seed = seeds.get(ident) or {}
        if seed.get("state") != "ready":
            return []
        return [
            f"{ident} comes after {a.get('id') or a.get('title')}, tagged [building] with no open "
            "change to name: no wait is set on it"
            for a in seed.get("after") or [] if a.get("open") and not a.get("change")
        ]  # fmt: skip


    def group_depends(ids: list[str], seeds: dict) -> list[str]:
        """The numbers of the changes the group's `After:` seeds wait on, once each, ascending by
        value: the union of each id's `depends_on` (294 R5)."""
        found = {n for i in ids for n in (seeds.get(i) or {}).get("depends_on") or []}
        return sorted(found, key=int)
    '''
    assert old in s
    s=s.replace(old,new,1)

    old='''    items, open_ids, why_items = _seed_items(main) if not why else ([], None, None)
        for problem'''
    new='''    items, open_ids, why_items, seeds = _seed_items(main) if not why else ([], None, None, {})
        for problem'''
    assert old in s; s=s.replace(old,new,1)

    old='''            out["refusals"].append(
                    f"{i} isn't among status's open seeds: unknown, or an open change takes it{hint}"
                )'''
    new='''            out["refusals"].append(not_open(i, seeds) + hint)'''
    assert old in s; s=s.replace(old,new,1)

    old='''        ids_from=(config.get("archive") or {}).get("ids_from"), base=_base(main),
            worktree_setup=_base_setup(main),
        )  # fmt: skip
        return emit(out)'''
    new='''        ids_from=(config.get("archive") or {}).get("ids_from"), base=_base(main),
            worktree_setup=_base_setup(main), depends_on=group_depends(ids, seeds),
            warnings=[w for i in ids for w in after_warnings(i, seeds)],
        )  # fmt: skip
        return emit(out)'''
    assert old in s; s=s.replace(old,new,1)

    old='''    _, open_ids, why_items = _seed_items(main) if not refusals and not why else ([], None, None)'''
    new='''    _, open_ids, why_items, _ = (
            _seed_items(main) if not refusals and not why else ([], None, None, {})
        )'''
    assert old in s; s=s.replace(old,new,1)

    old='''    """Why the group can't open now: an idea or bug no longer among `status`'s open seeds, or a
        nit an open change took (`_seed_nits()`, read only when the group holds a nit)."""
        items, _, why = _seed_items(main)
        if why:
            return [why]
        found = [
            f"{e['id']} is no longer an open seed: another change took it, or it left the register"
            for e in group if e["kind"] != "nit" and not any(i.get("id") == e["id"] for i in items)
        ]  # fmt: skip'''
    new='''    """Why the group can't open now: an idea or bug no longer among `status`'s open seeds, said
        as `seed` says it (`not_open()`), or a nit an open change took (`_seed_nits()`, read only
        when the group holds a nit)."""
        items, _, why, seeds = _seed_items(main)
        if why:
            return [why]
        found = [
            not_open(e["id"], seeds)
            for e in group if e["kind"] != "nit" and not any(i.get("id") == e["id"] for i in items)
        ]  # fmt: skip'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w',newline="\n").write(s)
    EOF
    grep -n "def _listed" plugins/factory/scripts/factory.py
Exit: 0
Output:
    1449:def _listed(names: list[str]) -> str:
    8672:def _listed_value(ids: list[str]) -> str:

### Call 18

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    for a,b in [('("unknown", "", "isn\'t among")','("unknown", "", "no entry in the register")'),
                ('("taken", "", "isn\'t among")','("taken", "", "already taken by open change")'),
                ('("group-unknown", "", "isn\'t among")','("group-unknown", "", "no entry in the register")'),
                ('("group-taken", "", "isn\'t among")','("group-taken", "", "already taken by open change")'),
                ('assert code == 1 and "no longer an open seed" in out["refusals"][0], out','assert code == 1 and "already taken by open change" in out["refusals"][0], out')]:
        assert a in s, a
        s=s.replace(a,b,1)
    open(p,'w',newline="\n").write(s)
    EOF
    grep -rn "isn't among\|no longer an open seed" tests/ plugins/ skills/ docs/ | grep -v "^tests/test_factory_seed.py.*isn't among\" not in" | head
Exit: 0
Output:
    tests/test_factory_agent.py:1340:    """257 R10: security isn't among a narrowed round's missing reviewers, so it is refused."""
    tests/test_factory_agent.py:1345:    assert "security isn't among round 2's missing reviewers" in out["refusals"][0]
    tests/test_skills.py:538:    answers in all, and `yes, without plan mode` isn't among them."""
    plugins/factory/scripts/factory.py:6201:            return f"{role} isn't among round {rnd}'s missing reviewers: {state['missing']}"
    skills/intent/SKILL.md:238:and `yes, without plan mode` isn't among them. For **Tier 1**: `…off <git.base>, then plan it here

### Call 19

Command:
    uv run --group dev pytest -q -n auto tests/test_factory_seed.py 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    58 passed in 8.40s

### Call 20

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    def _waiting_seed(tmp_path: Path, capsys, ids: list[str], tier: int, depends: str) -> tuple:
        """`_after_host()` with 009 taking IDEA, the group `ids` prepared and a draft of `tier` whose
        `depends_on:` is `depends`; the host and the seed folder."""
        root = _after_host(tmp_path)
        _taken(root, IDEA)
        code, out = _run(capsys, factory.cmd_seed, root, ids)
        assert code == 0, out
        folder = root / SEEDS / ids[0]
        draft = _draft(tier).replace("depends_on:\n", f"depends_on: {depends}\n".replace(": \n", ":\n"))
        (folder / "intent.md").write_text(draft, encoding="utf-8", newline="\n")
        return root, folder


    @needs_uv
    def test_seed_start_refuses_a_draft_that_drops_an_after_wait(tmp_path, capsys) -> None:
        """294 R8: a draft whose `depends_on:` leaves out a number the group's `After:` seeds give is
        refused, naming it, and writes no `shown`; with it, `start` asks."""
        root, folder = _waiting_seed(tmp_path, capsys, [WAITS], 1, "")
        code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
        [why] = out["refusals"]
        assert code == 1 and "009" in why and "depends_on" in why and f"start {WAITS}" in why, why
        assert not (folder / "shown").exists()
        draft = (folder / "intent.md").read_text(encoding="utf-8")
        (folder / "intent.md").write_text(draft.replace("depends_on:\n", "depends_on: [009]\n"),
                                          encoding="utf-8", newline="\n")  # fmt: skip
        code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
        assert code == 0 and out["hold"]["on"] == ["009"], out


    @needs_uv
    def test_seed_start_offers_the_hold_alone_to_a_tier_2_with_no_spec(tmp_path, capsys) -> None:
        """294 R9: a Tier 2 with no spec draft, a `depends_on` wait and no nit is asked the hold alone:
        no plain yes, no `revise a requirement`, no Requirements in the preview, `shown` with no spec;
        with a nit in the group, only `edits` waits, or no wait, it is refused as before."""
        root, folder = _waiting_seed(tmp_path / "a", capsys, [WAITS], 2, "[009]")
        code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
        assert code == 0 and out["refusals"] == [] and out["hold_only"] is True, out
        assert out["hold"]["on"] == ["009"] and out["hold"]["typed"] == [], out["hold"]
        q = out["question"]
        assert q.startswith("NNN-keep-drafts waits on 009-keep-drafts (depends_on)"), q
        assert "with no spec, held at stage: plan, its spec drafted when the hold is released" in q, q
        assert q.endswith(
            "(yes, hold until 009 land / draft the spec now / edit the intent / change the tier)"
        ), q
        assert "write this spec" not in q and "revise a requirement" not in q
        assert out["preview"].startswith("Waits on: 009-keep-drafts (depends_on)\n")
        assert "## Requirements" not in out["preview"]
        shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
        assert (shown["spec"], shown["hold_only"]) == (None, True), shown

        # A nit in the group: the spec carries it, so the spec is drafted first.
        root, folder = _waiting_seed(tmp_path / "b", capsys, [WAITS, NIT], 2, "[009]")
        code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
        assert code == 1 and "--task spec" in out["refusals"][0], out

        # Only an `edits` wait: no hold-only form.
        root = _after_host(tmp_path / "c")
        (root / "src").mkdir()
        (root / "src" / "drafts.py").write_text("x = 1\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-qm", "drafts")
        _taken(root, IDEA)
        tree = root.parent / "wt"
        (tree / "src" / "drafts.py").write_text("x = 2\n", encoding="utf-8")
        _git(tree, "commit", "-qam", "edit drafts")
        code, out = _run(capsys, factory.cmd_seed, root, FILED)
        assert code == 0, out
        folder = root / SEEDS / FILED
        (folder / "intent.md").write_text(_draft(2) + "\nIt edits `src/drafts.py`.\n",
                                          encoding="utf-8", newline="\n")  # fmt: skip
        code, out = _run(capsys, factory.cmd_seed_start, root, FILED, "build")
        assert code == 1 and "--task spec" in out["refusals"][0], out

        # No wait at all.
        code, out = _run(capsys, factory.cmd_seed, root, BUG)
        (root / SEEDS / BUG / "intent.md").write_text(_draft(2), encoding="utf-8", newline="\n")
        code, out = _run(capsys, factory.cmd_seed_start, root, BUG, "build")
        assert code == 1 and "--task spec" in out["refusals"][0], out
        assert not (root / SEEDS / BUG / "shown").exists()
    EOF
    uv run --group dev pytest -q -n auto tests/test_factory_seed.py -k "drops_an_after_wait or hold_alone" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-40', 'folder': '.sdlc/reports/seeds/2026-12-04-40', 'for': 'build', 'tier': 2, ...}
    E       assert (1 == 0)
    E       ValueError: not enough values to unpack (expected 1, got 0)
    2 failed in 1.71s

### Call 21

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()

    # missing_waits beside missing_nits
    old='''def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:'''
    new='''def _group_has_nit(folder: Path) -> bool:
        """Whether the group `entry.md` holds takes in a nit."""
        entry = folder / SEED_ENTRY
        text = entry.read_text(encoding="utf-8") if entry.is_file() else ""
        return any((m := ENTRY_TAG_RE.match(e)) and m.group(1) == "nit" for _, e in seed_entries(text))


    def missing_waits(folder: Path, seeds: dict) -> list[str]:
        """The numbers the group's `After:` seeds wait on (`group_depends()`, from `status --json`'s
        standing) that the draft intent's `depends_on:` leaves out (294 R8), matched by value, so
        `9` and `009` are one number."""
        ids = seed_ids(folder) or []
        path = folder / "intent.md"
        have = depends_ids(path.read_text(encoding="utf-8")) if path.is_file() else []
        values = {int(h) for h in have if h.isdigit()}
        return [n for n in group_depends(ids, seeds) if int(n) not in values]


    def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:'''
    assert old in s; s=s.replace(old,new,1)

    old='''    (`missing_nits()`), or no base."""'''
    new='''    (`missing_nits()`), a `depends_on:` that leaves out a change the group's `After:` seeds wait
        on (`missing_waits()`), or no base. A Tier 2 with no spec draft, no nit in the group and a
        `depends_on:` wait is asked the hold alone (`hold_only`, 294 R9): it opens with no spec,
        held at `stage: plan`, and its spec is drafted when the hold is released."""'''
    assert old in s; s=s.replace(old,new,1)

    old='''    elif tier == 2 and not spec_draft.is_file():
            refusals.append(f"no spec draft yet: run agent {seed} --task spec first")
        elif missing := missing_nits(folder, tier):'''
    new='''    elif tier == 2 and not spec_draft.is_file() and _group_has_nit(folder):
            refusals.append(no_spec)
        elif missing := missing_nits(folder, tier):'''
    assert old in s; s=s.replace(old,new,1)

    old='''    spec_draft = folder / SPEC_DRAFT
        if purpose != "build":'''
    new='''    spec_draft = folder / SPEC_DRAFT
        no_spec = f"no spec draft yet: run agent {seed} --task spec first"
        if purpose != "build":'''
    assert old in s; s=s.replace(old,new,1)

    old='''    _, open_ids, why_items, _ = (
            _seed_items(main) if not refusals and not why else ([], None, None, {})
        )
        refusals += [p for p in (why, why_items) if p]
        if refusals:
            return emit(out, 1)'''
    new='''    _, open_ids, why_items, seeds = (
            _seed_items(main) if not refusals and not why else ([], None, None, {})
        )
        refusals += [p for p in (why, why_items) if p]
        if not refusals and (gap := missing_waits(folder, seeds)):
            refusals.append(
                f"the draft's depends_on: leaves out {_listed(gap)}, the changes its After: seeds "
                f"wait on: add them, then run start {seed} again"
            )
        # What the change would wait on (291): the draft's `depends_on:`, and the open changes whose
        # diffs touch a path the drafts name. A seed is no change yet, so nothing waits on it.
        spec = spec_draft.read_text(encoding="utf-8") if tier == 2 and spec_draft.is_file() else None
        texts = [text, spec] if spec is not None else [text]
        waits, warned = ([], []) if refusals else waits_on(main, out["base"], depends_ids(text),
                                                           None, texts)  # fmt: skip
        hold_only = tier == 2 and spec is None
        if hold_only and not refusals and not any(
            "depends_on" in w["why"].split("; ") for w in waits
        ):
            refusals.append(no_spec)
        out["hold_only"] = hold_only
        if refusals:
            return emit(out, 1)'''
    assert old in s; s=s.replace(old,new,1)

    old='''    spec = spec_draft.read_text(encoding="utf-8") if tier == 2 else None
        # What the change would wait on (291): the draft's `depends_on:`, and the open changes whose
        # diffs touch a path the drafts name. A seed is no change yet, so nothing waits on it.
        texts = [text, spec] if spec is not None else [text]
        out["waits_on"], warned = waits_on(main, base, depends_ids(text), None, texts)
        out["warnings"] += warned
        if out["waits_on"]:
            out["question"], out["hold"] = held_question(
                out["question"], out["waits_on"], f"NNN-{out['slug']}", seed=True
            )
        waits = out["waits_on"] or None
        out["preview"] = seed_preview(text, spec, out, check, setup=setup, waits=waits)
        shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if tier == 2 else None,
                 "ids": ids, "setup": setup}  # fmt: skip'''
    new='''    out["waits_on"] = waits
        out["warnings"] += warned
        if out["waits_on"]:
            out["question"], out["hold"] = held_question(
                out["question"], out["waits_on"], f"NNN-{out['slug']}", seed=True,
                spec_on_release=hold_only,
            )  # fmt: skip
        out["preview"] = seed_preview(text, spec, out, check, setup=setup, waits=waits or None)
        shown = {"intent": _sha(folder / "intent.md"), "spec": _sha(spec_draft) if spec else None,
                 "ids": ids, "setup": setup, "hold_only": hold_only}  # fmt: skip'''
    assert old in s; s=s.replace(old,new,1)

    # seed_question: drop spec clause when hold_only
    old='''    if tier == 2:
            question += ", write this spec (the spec-writer's draft run already spent)"'''
    new='''    if tier == 2 and not start.get("hold_only"):
            question += ", write this spec (the spec-writer's draft run already spent)"'''
    assert old in s; s=s.replace(old,new,1)

    # held_question
    old='''def held_question(question: str, waits: list[dict], who: str, seed: bool) -> tuple[str, dict]:
        """`question` with the hold put first (291 R3), and the `hold` its yes runs: `on`, the numbers
        it waits on, in order; `answer`, `yes, hold until <on> land`; and `typed`, each answer the cut
        to four leaves out, still taken when typed. The question opens by naming each wait and its
        `why`, saying the hold sets `depends_on:` and starts no agent (and, for a seed, still opens the
        change), then asks `question` as it was, its answers after the hold's and `yes` first."""
        body, _, answers = question.rpartition(" (")
        on = [DIR_RE.match(w["change"]).group(1) for w in waits]
        answer = f"yes, hold until {_listed(on)} land"
        shown = [answer, "yes", *(a for a in answers.rstrip(")").split(" / ") if a != "yes")]
        items = _listed([f"{w['change']} ({w['why']})" for w in waits])
        opens = (
            "still opens the change (its number, worktree, issue and setup, and a Tier 2's spec), "
            if seed
            else ""
        )'''
    new='''def held_question(
        question: str, waits: list[dict], who: str, seed: bool, spec_on_release: bool = False
    ) -> tuple[str, dict]:
        """`question` with the hold put first (291 R3), and the `hold` its yes runs: `on`, the numbers
        it waits on, in order; `answer`, `yes, hold until <on> land`; and `typed`, each answer the cut
        to four leaves out, still taken when typed. The question opens by naming each wait and its
        `why`, saying the hold sets `depends_on:` and starts no agent (and, for a seed, still opens the
        change), then asks `question` as it was, its answers after the hold's and `yes` first. With
        `spec_on_release` (a Tier 2 seed with no spec draft, 294 R9) the hold opens the change with no
        spec, and its answers are the hold's, `draft the spec now`, `edit the intent` and `change the
        tier`, with no plain `yes`."""
        body, _, answers = question.rpartition(" (")
        on = [DIR_RE.match(w["change"]).group(1) for w in waits]
        answer = f"yes, hold until {_listed(on)} land"
        if spec_on_release:
            shown = [answer, "draft the spec now", "edit the intent", "change the tier"]
        else:
            shown = [answer, "yes", *(a for a in answers.rstrip(")").split(" / ") if a != "yes")]
        items = _listed([f"{w['change']} ({w['why']})" for w in waits])
        if spec_on_release:
            opens = (
                "still opens the change (its number, worktree, issue and setup) with no spec, held "
                "at stage: plan, its spec drafted when the hold is released, "
            )
        elif seed:
            opens = "still opens the change (its number, worktree, issue and setup, and a Tier 2's spec), "
        else:
            opens = ""'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n auto tests/test_factory_seed.py 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: assert {'intent': 'e...p': None, ...} == {'intent': 'e...'setup': None}
    E
    E         Omitting 4 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'hold_only': False}
    E         Use -v to get more diff
    1 failed, 59 passed in 22.17s

### Call 22

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    old='''        "ids": [IDEA],
            "setup": None,
        }'''
    assert old in s
    s=s.replace(old,'''        "ids": [IDEA],
            "setup": None,
            "hold_only": False,
        }''',1)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n auto tests/test_factory_seed.py 2>&1 | tail -1; uv run --group dev ruff format scripts/sdlc.py plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_next_up.py && uv run --group dev ruff check scripts/sdlc.py plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_next_up.py
Exit: 0
Output:
    60 passed in 20.78s
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files reformatted, 2 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    [This command modified 3 files you've previously read: scripts/sdlc.py, plugins/factory/scripts/factory.py, tests/test_factory_seed.py. Call Read before editing.]

### Call 23

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    @needs_uv
    def test_a_held_seed_opens_at_plan_with_no_spec_and_holds(tmp_path, capsys) -> None:
        """294 R10: on a hold-only `shown`, `open-seed` opens a Tier 2 at `stage: plan` with `new`'s
        scaffold `spec.md`, the draft's `depends_on:` and no spec draft moved; `hold` then holds it, and
        `start` on it gives the hold while 009 is open. A spec draft that appeared after `start` showed
        none is refused."""
        root, folder = _waiting_seed(tmp_path, capsys, [WAITS], 2, "[009]")
        code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
        assert code == 0 and out["hold_only"], out
        (folder / "runs").mkdir()
        (folder / "runs" / "spec-draft.md").write_text(DRAFTED_SPEC, encoding="utf-8")
        code, out = _run(capsys, factory.cmd_open_seed, root, WAITS)
        assert code == 1 and any("spec draft" in r for r in out["refusals"]), out
        (folder / "runs" / "spec-draft.md").unlink()

        code, out = _run(capsys, factory.cmd_open_seed, root, WAITS)
        assert code == 0 and out["refusals"] == [], out
        name = out["change"]
        number = name.split("-")[0]
        tree, change = _change_of(root, name)
        text = (change / "intent.md").read_text(encoding="utf-8")
        assert (_line(text, "tier"), _line(text, "stage")) == ("2", "plan"), text
        assert _line(text, "depends_on") == "[009]", text
        assert factory._scaffold((change / "spec.md").read_text(encoding="utf-8"))
        assert not (change / "runs" / "spec-draft.md").exists()
        code, out = _run(capsys, factory.cmd_hold, tree, number, "009")
        assert code == 0, out
        assert factory.held(change) == ["009"]
        code, out = _run(capsys, factory.cmd_start, tree, number, "build")
        assert out["hold"] and out["hold"]["on"] == ["009"] and out["spec"] is True, out
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "opens_at_plan" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-40', 'change': None, 'worktree': None, 'head': None, ...}
    E       assert (1 == 0)
    1 failed, 60 deselected in 5.26s

### Call 24

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    old='''    assert code == 1 and any("spec draft" in r for r in out["refusals"]), out
        (folder / "runs" / "spec-draft.md").unlink()'''
    assert old in s
    s=s.replace(old,'''    assert code == 1 and any("appeared" in r for r in out["refusals"]), out
        (folder / "runs" / "spec-draft.md").unlink()''',1)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "opens_at_plan" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-40', 'change': None, 'worktree': None, 'head': None, ...}
    E       assert (1 == 0)
    1 failed, 60 deselected in 3.96s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k "opens_at_plan" 2>&1 | grep -E "refusals|^>" | head
Exit: 0
Output:
            assert code == 1 and any("appeared" in r for r in out["refusals"]), out
    >       assert code == 0 and out["refusals"] == [], out

### Call 26

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k "opens_at_plan" -vv 2>&1 | grep -oE "'refusals': \[[^]]*\]" | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k "opens_at_plan" -vv 2>&1 | grep -iE "refus|sdlc.py new" | head
Exit: 0
Output:
            none is refused."""
            assert code == 1 and any("appeared" in r for r in out["refusals"]), out
    >       assert code == 0 and out["refusals"] == [], out

### Call 28

Command:
    sed -i.bak 's|    assert code == 0 and out\["refusals"\] == \[\], out\n    name = out\["change"\]|X|' tests/test_factory_seed.py; rm -f tests/test_factory_seed.py.bak; python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    old='''    code, out = _run(capsys, factory.cmd_open_seed, root, WAITS)
        assert code == 0 and out["refusals"] == [], out
        name = out["change"]
        number = name.split("-")[0]
        tree, change = _change_of(root, name)
        text = (change / "intent.md")'''
    assert old in s
    s=s.replace(old,old.replace('out["refusals"] == [], out','out["refusals"] == [], out["refusals"]'),1)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "opens_at_plan" 2>&1 | grep -E "^E  " | head -3
Exit: 0
Output:
    E       AssertionError: ["sdlc.py new refused: ⚠  a change with slug 'keep-drafts' already exists"]
    E       assert (1 == 0)
    [This command modified 1 file you've previously read: tests/test_factory_seed.py. Call Read before editing.]

### Call 29

Command:
    python3 - <<'EOF'
    p='tests/test_factory_seed.py'
    s=open(p).read()
    old='''    draft = _draft(tier).replace("depends_on:\\n", f"depends_on: {depends}\\n".replace(": \\n", ":\\n"))'''
    assert old in s, "draft"
    s=s.replace(old,'''    draft = _draft(tier, "sync-drafts")
        draft = draft.replace("depends_on:\\n", f"depends_on: {depends}\\n".replace(": \\n", ":\\n"))''',1)
    old='''    assert q.startswith("NNN-keep-drafts waits on 009-keep-drafts (depends_on)"), q'''
    assert old in s
    s=s.replace(old,old.replace("NNN-keep-drafts","NNN-sync-drafts"),1)
    open(p,'w',newline="\n").write(s)
    EOF
    grep -n '"sync-drafts"\|_waiting_seed(tmp' tests/test_factory_seed.py | head; uv run --group dev pytest -q -n auto tests/test_factory_seed.py 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    1439:def _waiting_seed(tmp_path: Path, capsys, ids: list[str], tier: int, depends: str) -> tuple:
    1447:    draft = _draft(tier, "sync-drafts")
    1457:    root, folder = _waiting_seed(tmp_path, capsys, [WAITS], 1, "")
    1474:    root, folder = _waiting_seed(tmp_path / "a", capsys, [WAITS], 2, "[009]")
    1491:    root, folder = _waiting_seed(tmp_path / "b", capsys, [WAITS, NIT], 2, "[009]")
    1527:    root, folder = _waiting_seed(tmp_path, capsys, [WAITS], 2, "[009]")
    61 passed in 11.30s

### Call 30

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    @pytest.mark.portable
    def test_build_and_intent_write_the_after_wait() -> None:
        """294 R11: build's seed path writes `seed`'s `depends_on`, skips S3 for a Tier 2 that waits,
        offers `draft the spec now` and holds a hold-only seed with `open-seed` and `hold` alone;
        intent reads `next_up.seeds` from `status --json` for register ids."""
        build = " ".join(SKILL.read_text(encoding="utf-8").split())
        for words in (
            "`depends_on:` (`seed`'s `depends_on`, as given",
            "A Tier 2 that waits skips S3.",
            "go straight to S4",
            "`draft the spec now` (offered when `hold_only`): run S3, then S4 again",
            "run `open-seed` and `hold` only, with no `write-spec` and no `stage`",
        ):
            assert words in build, words
        intent = " ".join((ROOT / "skills" / "intent" / "SKILL.md").read_text(encoding="utf-8").split())
        for words in ("sdlc.py status --json", "`next_up.seeds`", "`depends_on`", "`depends_on:` line"):
            assert words in intent, words
    EOF
    uv run --group dev ruff format tests/test_factory_seed.py && uv run --group dev pytest -q -n auto tests/test_factory_seed.py tests/test_skills.py tests/test_next_up.py 2>&1 | grep -E "^E  |passed|failed|FAILED" | head
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file left unchanged
    616 passed in 42.35s
    [This command modified 1 file you've previously read: tests/test_factory_seed.py. Call Read before editing.]

### Call 31

Command:
    grep -n "After:\|status --json" docs/REFERENCE.md | head -20; echo ---; grep -n "held\|hold\|seed" plugins/factory/README.md | head -40
Exit: 0
Output:
    462:approved spec. Autopilot holds a change at `direct` for you.
    488:placeholder, `${round}`, which the script fills (`$$` is a literal `$`). A wording change is an
    490:host's `.sdlc/`, so every repo's agents read the same text. A file whose parts or placeholders
    534:  runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
    537:  runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; written
    538:                                by hold, read by status and the board at plan or design
    541:                                runs/<name>.<session>.before, offered only while it still holds
    586:Before a seed's yes, its drafts live in the main checkout, never in a change's folder, ignored by
    587:git, and `open-seed` moves what the change keeps into it:
    590:.sdlc/reports/seeds/<id>/
    591:  entry.md                      the register entry, as seed read it
    599:  shown                         the hashes of the drafts start showed, which open-seed checks
    600:  opened                        the change open-seed made, written as soon as new made it, so a
    621:quoted output, as a placeholder (the number in `<` and `>`). The approver's step stops the change
    622:when its folder still holds such a line (one written by hand, or filed before this rule), naming the
    695:stacked = 1.5                              # times this when its train held more than one
    718:page that shows only what its data holds needs data holding each state a change could add. Name it
    724:server started; seeding a database or building a repo from it is `serve`'s job.
    736:bounds it: which seeds or themes it may take, a dollar cap, the hours it may run, and the highest
    750:and the intent-writer for each seed's intent (`agent --task intent --seed`, its brief carrying the

### Call 32

Command:
    sed -n 640,652p docs/REFERENCE.md; echo ----; sed -n 28,56p plugins/factory/README.md; grep -n "\-\-json" docs/REFERENCE.md | head
Exit: 0
Output:
    `open-seed` makes the change through `sdlc.py new` (its worktree, branch and issue), runs that
    setup command once from the main checkout, as `/sdlc:intent` does (a failure reported, never a
    stop), writes the intent and the spec draft as they were shown, with the number filled and the
    group on `idea:`, `fixes:` and `closes:`, and the run starts. A no removes the folder
    (`seed <id> --discard`) and leaves the seeds in the register. A `;` batch goes through
    `/sdlc:intent`.

    A change that should land after others can be opened now and built later. `start` reads its
    `depends_on:` and gives `waits_on`: each change it names that has no `Close` commit on the base
    branch yet. It also proposes each other open change whose diff touches a path the intent or spec
    (or a seed's drafts) names, for the person to confirm. With any, on a change no builder has
    started, the question's first answer is `yes, hold until <numbers> land`. That answer opens the
    change, for a seed through `open-seed` and for a Tier 2 through `write-spec` and `stage design`.
    It then runs `hold <NNN> --on <numbers>`, which sets `depends_on:` in place, writes `runs/held.md`
    and starts no agent. `/sdlc:status` and the board show what the change waits on, and name
    `/sdlc-factory:build NNN` once the last of those has closed.

    What stays deterministic, and the person's, is manual mode's:

    423:one `claude plugin list --json`, at most once a day: the answer is cached in `sdlc-update.json` in

### Call 33

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''`After: <id>, <id>` line in a seed's body makes it wait while any seed it names is still in the
    register and not being built.'''
    assert old in s
    s=s.replace(old,'''`After: <id>, <id>` line in a seed's body makes it wait while any seed it names is still in the
    register and not being built (a change at `stage: dropped` builds nothing). Once every seed it
    names is taken by an open change, it can be opened, by `/sdlc-factory:build <id>` or
    `/sdlc:intent <id>`, with those changes' numbers on its `depends_on:`, and the factory offers to
    hold it until they land. `status --json` gives each idea's and bug's standing as `next_up.seeds`,
    by id: its `state` (`ready`, `waiting` or `building`), the `change` taking it, each `After:` seed
    with its `id`, `title`, whether it is still `open` and the `change` taking it, and `depends_on`,
    those changes' numbers.''',1)
    open(p,'w',newline="\n").write(s)
    p='plugins/factory/README.md'
    s=open(p).read()
    old='''and starts no agent. `/sdlc:status` and the board show what the change waits on, and name
    `/sdlc-factory:build NNN` once the last of those has closed.'''
    assert old in s
    s=s.replace(old,old+'''

    A seed whose `After:` seeds are each taken by an open change is opened the same way: `seed` gives
    those changes' numbers as `depends_on`, the draft carries them (`start` refuses one that leaves a
    number out), and a Tier 2 skips the spec-writer. Its question offers the hold alone, with `draft
    the spec now` beside it, and the hold opens the change with no spec, at `stage: plan`, so its spec
    is drafted when the hold is released, on that day's base. A seed that can't be opened is refused
    with its reason: it waits on `After:` seeds no change has taken (each named), an open change
    already takes it, or no entry has the id.''',1)
    open(p,'w',newline="\n").write(s)
    EOF
    git diff --stat
Exit: 0
Output:
     docs/REFERENCE.md                     |   8 +-
     plugins/factory/README.md             |   8 ++
     plugins/factory/scripts/factory.py    | 182 ++++++++++++++++++------
     plugins/factory/skills/build/SKILL.md |  35 +++--
     scripts/sdlc.py                       |  50 ++++++-
     skills/intent/SKILL.md                |  13 +-
     tests/test_factory_seed.py            | 257 +++++++++++++++++++++++++++++++++-
     tests/test_next_up.py                 | 112 ++++++++++++++-
     8 files changed, 604 insertions(+), 61 deletions(-)

### Call 34

Command:
    git diff plugins/factory/scripts/factory.py | sed -n 1,400p | grep "^[+-]" | head -150
Exit: 0
Output:
    -    _, open_ids, why_items = _seed_items(main) if not refusals and not why else ([], None, None)
    +    _, open_ids, why_items, seeds = (
    +        _seed_items(main) if not refusals and not why else ([], None, None, {})
    +    )
    +    if not refusals and (gap := missing_waits(folder, seeds)):
    +        refusals.append(
    +            f"the draft's depends_on: leaves out {_listed(gap)}, the changes its After: seeds "
    +            f"wait on: add them, then run start {seed} again"
    +        )
    +    # What the change would wait on (291): the draft's `depends_on:`, and the open changes whose
    +    # diffs touch a path the drafts name. A seed is no change yet, so nothing waits on it.
    +    spec = spec_draft.read_text(encoding="utf-8") if tier == 2 and spec_draft.is_file() else None
    +    texts = [text, spec] if spec is not None else [text]
    +    waits, warned = ([], []) if refusals else waits_on(main, out["base"], depends_ids(text),
    +                                                       None, texts)  # fmt: skip
    +    hold_only = tier == 2 and spec is None
    +    if hold_only and not refusals and not any("depends_on" in w["why"].split("; ") for w in waits):
    +        refusals.append(no_spec)
    +    out["hold_only"] = hold_only
    -    spec = spec_draft.read_text(encoding="utf-8") if tier == 2 else None

### Call 35

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a='''    """Whether the group `entry.md` holds takes in a nit."""'''
    assert a in s; s=s.replace(a,'''    """Whether the group `entry.md` holds has a nit among it."""''',1)
    a='''    waits, warned = ([], []) if refusals else waits_on(main, out["base"], depends_ids(text),
                                                           None, texts)  # fmt: skip'''
    assert a in s
    s=s.replace(a,'''    waits, warned = [], []
        if not refusals:
            waits, warned = waits_on(main, out["base"], depends_ids(text), None, texts)''',1)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/sdlc.py tests/test_factory_seed.py tests/test_next_up.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 36

Command:
    git show HEAD:plugins/factory/skills/build/SKILL.md | tr -s '[:space:]' ' ' | grep -c "draft the spec now"; git show HEAD:skills/intent/SKILL.md | grep -c "next_up.seeds"
Exit: 0
Output:
    0
    0

### Call 37

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 294 2>&1 | tail -30
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: bvqgmgbn1). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-294-open-a-waiting-seed-held/721

### Call 38

Command:
    uv run --group dev pytest -q -n auto tests/test_next_up.py tests/test_factory_seed.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 23%]
    ........................................................................ [ 35%]
    ........................................................................ [ 46%]
    ........................................................................ [ 58%]
    ........................................................................ [ 70%]
    ........................................................................ [ 81%]
    ........................................................................ [ 93%]
    ........................................                                 [100%]
    616 passed in 55.84s

### Call 39

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    380 files already formatted

### Call 40

Command:
    grep -ln "held_question\|seed_question\|_seed_items\|next_up(\|status\", \"--json\|\"seeds\"" tests/*.py
Exit: 0
Output:
    tests/test_board.py
    tests/test_autopilot.py
    tests/test_bugs.py
    tests/test_board_browser.py
    tests/test_factory.py
    tests/test_prompts.py
    tests/test_modules.py
    tests/test_next_up.py
    tests/test_sdlc.py
    tests/test_inbox.py
    tests/test_factory_seed.py
    tests/test_retro.py

### Call 41

Command:
    uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_autopilot.py tests/test_bugs.py tests/test_factory.py tests/test_prompts.py tests/test_modules.py tests/test_inbox.py tests/test_feature_map.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ................s......s..ssss.s.s.......s.............................. [  8%]
    .............s............ss....sssss.............s........s.....s.s.sss [ 17%]
    s................s.............s........................................ [ 26%]
    .......ss............................................................... [ 34%]
    ........................................................................ [ 43%]
    ........................................................................ [ 52%]
    ........................................................................ [ 61%]
    ........................................................................ [ 69%]
    ........................................................................ [ 78%]
    ........................................................................ [ 87%]
    ........................................................................ [ 96%]
    ...............................                                          [100%]
    794 passed, 29 skipped in 128.68s (0:02:08)

### Call 42

Command:
    for i in $(seq 55); do test -s /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-294-open-a-waiting-seed-held/72186dd1-df04-4fe8-ab9c-1b16e6c581f7/tasks/bvqgmgbn1.output && break; sleep 10; done; tail -20 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-294-open-a-waiting-seed-held/72186dd1-df04-4fe8-ab9c-1b16e6c581f7/tasks/bvqgmgbn1.output
Exit: 0
Output:
    [killed]

## Run 2

Session: 72186dd1-df04-4fe8-ab9c-1b16e6c581f7
Task: fix

### Call 1

Command:
    tail -60 .sdlc/work/294-open-a-waiting-seed-held/build/round-1.gate.md
Exit: 0
Output:
            @pytest.mark.portable
            def test_no_test_takes_a_fixture_it_never_uses() -> None:
                found = [
                    f"{path.name}: {each}"
                    for path in sorted(TESTS.glob("test_*.py"))
                    for each in unused_fixtures(path.read_text(encoding="utf-8"))
                ]
        >       assert found == [], "drop the argument:\n" + "\n".join(found)
        E       AssertionError: drop the argument:
        E         test_factory_seed.py: test_open_seed_says_why_a_seed_is_no_longer_open: monkeypatch
        E       assert ['test_factor... monkeypatch'] == []
        E
        E         Left contains one more item: 'test_factory_seed.py: test_open_seed_says_why_a_seed_is_no_longer_open: monkeypatch'
        E         Use -v to get more diff

        tests/test_suite_shape.py:55: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
        1 failed, 4857 passed, 30 skipped in 540.37s (0:09:00)

### Call 2

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_factory_seed.py::test_open_seed_says_why_a_seed_is_no_longer_open
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 66.68s (0:01:06)

