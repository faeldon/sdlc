# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ca8b1c22-e035-44b4-b9e6-703f8bfbcde3
Task: build

### Call 1

Command:
    ls .sdlc/work/667-next-up-box-skips-held-seeds && cat .sdlc/work/667-next-up-box-skips-held-seeds/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Never re-rank: the box takes the first eligible row in `next_up()`'s order.
    - `startable`, `groups` and each row's `taken_by` are unchanged.

    ## Open questions

    - None.

    ## Approach

    In `register()`, set `next` to the first row of `found["items"]` whose `command` doesn't start with
    `held by `, or None. `seed_command()` words that prefix for a seed another lead's draft holds and
    for no other row, so the rule follows the command the row already carries. Check whether
    `board.html` marks the highlighted row from `reg.next` (it reads `const next = reg.next`); if so it
    follows without an edit. Add tests in `tests/test_board.py`: a seed draft holding the first ready
    idea makes `next` the second; a draft holding the only ready idea makes `next` None; the lead's own
    row stays eligible.
    ?? .sdlc/work/667-next-up-box-skips-held-seeds/
    9744777f Close 665-gate-queue-says-which-wait
    e182d5f3 A wait in the gate queue says which kind of wait it is
    71479f30 Close 664-remote-check-takes-no-slot

### Call 2

Command:
    grep -n "def register\b\|def register(" scripts/board.py && grep -n "held by" scripts/sdlc.py scripts/board.py scripts/board.html | head -20 && grep -n "reg.next\|\.next\b" scripts/board.html | head
Exit: 0
Stages: 0 0
Output:
    322:def register(root: Path, home: Path, cfg: dict) -> dict:
    scripts/sdlc.py:8862:    return f"parked on {park['resource']}, held by {park['holder']}; {when}"
    scripts/sdlc.py:10843:    something to release. A unit held by its own problem is said, never a refusal of the others
    scripts/sdlc.py:12831:            return f"held by seed {holder}'s draft"
    scripts/sdlc.py:17232:            print(f"{head}held by the problems above")
    scripts/sdlc.py:17350:    """Who holds the memory, from the factory's last reading (468 R14): `memory held by <name>,
    scripts/sdlc.py:17357:    line = f"memory held by {outside['name']}, {_gb(outside['bytes'])} GB"
    scripts/board.py:441:    read. Only then is the run lock tried, once: held by another process, the run's figures,
    scripts/board.html:1318:    r.taken_by ? h("div", { class: "meta held" }, `held by ${r.taken_by}`)
    scripts/board.html:1479:// reading says pressure and names the largest process outside the factory, `memory held by
    scripts/board.html:1485:  return `memory held by ${out.name}, ${gb(out.bytes)} GB${own}`;
    251:.next { margin-top: 6px; font-size: 12px; }
    252:.next code { font-size: 12px; overflow-wrap: anywhere; }
    470:.next-box { border: 1px solid var(--accent); background: var(--ready-bg); border-radius: 8px; padding: 8px 10px; margin: 0 0 8px; }
    471:.next-box p { margin: 0 0 4px; }
    503:.seed-row.next-up { border-left: 3px solid var(--accent); background: var(--ready-bg); }
    1334:  const next = reg.next;
    1607:      return h("li", { class: "row", title: `next: ${c.next}` },

### Call 3

Command:
    sed -n 322,380p scripts/board.py && sed -n 12810,12840p scripts/sdlc.py && sed -n 1325,1360p scripts/board.html && grep -n "def test.*register\|seed_draft\|held by seed" tests/test_board.py | head -30
Exit: 0
Stages: 0 0
Output:
      const waiting = reg.groups.flatMap((g) => g.waiting);
      if (seedFilter === "all" && waiting.length) {
    695:    assert len(json.loads(_get(url + "/state.json")[1])["seed_drafts"]) == 1
    745:    assert st["register"]["count"] == 4 and len(st["seed_drafts"]) == 2
    2234:    assert [(d["seed"], d["state"]) for d in st["seed_drafts"]] == [("2026-11-20-1", "specifying")]
    2628:        _state({**card, "touched_ago": 190}, seed_drafts=[draft]),
    2629:        _state({**card, "touched_ago": 190}, seed_drafts=[draft], register=_reg()),
    2630:        _state({**card, "touched_ago": 190}, seed_drafts=[draft], register=_reg(),
    5501:def test_the_register_is_status_s_ranking(repo, monkeypatch) -> None:
    5532:def test_the_register_leaves_out_a_shipped_changes_seed(repo, monkeypatch) -> None:
    5550:def test_the_board_reads_the_register_cache(tmp_path, monkeypatch) -> None:
    5588:def test_a_register_that_wont_read_is_a_problem_not_a_failure(repo, monkeypatch) -> None:
    5633:    return {d["seed"]: d for d in board.state(root)["seed_drafts"]}
    5648:        return {d["seed"]: d for d in st["seed_drafts"]}
    5670:    before = records.seed_drafts(repo, 0.0), _drafts(repo)
    5676:    assert (records.seed_drafts(repo, 0.0), _drafts(repo)) == before
    5732:    """287 R9: seed cards come from `seed_drafts` into Designing, before its changes and in its
    5737:    st = _state(_card("008", "designing"), seed_drafts=[draft], register=_reg())
    6336:def test_the_register_gives_nits_the_ready_group(repo, monkeypatch) -> None:
    6410:            "machine": None, "instructions": [], "register": None, "seed_drafts": [],

### Call 4

Command:
    grep -n "function seedRow" -A12 scripts/board.html && sed -n 5495,5535p tests/test_board.py && sed -n 6330,6400p tests/test_board.py && sed -n 700,750p tests/test_board.py
Exit: 0
Output:
        common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
        before = _git(root, "status", "--porcelain", "--ignored")
        listed = sorted(p.name for p in common.iterdir())
        reports = root / ".sdlc" / "reports"

        def held() -> dict[str, tuple[bytes, float]]:
            return {p.relative_to(reports).as_posix(): (p.read_bytes(), p.stat().st_mtime)
                    for p in reports.rglob("*") if p.is_file()}  # fmt: skip

        kept = held()
        for path in ("/", "/state.json", "/file?change=003-draft-export&path=decision.md"):
            _get(url + path)
        st = json.loads(_get(url + "/state.json")[1])
        assert {c["change"]: c for c in st["changes"]}["016-draft-tags"]["progress"]["step"] == "review"
        # 455 R2: the count is what can start now, the waiting seed left out.
        assert st["register"]["count"] == 4 and len(st["seed_drafts"]) == 2
        _get(url + "/state.json", "POST")
        assert _git(root, "status", "--porcelain", "--ignored") == before
        assert held() == kept, "the seed folders are as they were"
        assert sorted(p.name for p in common.iterdir()) == listed, "nothing new in the git common dir"

### Call 5

Command:
    grep -n "def _seed_folder\|def _register\b\|def _register(" -A22 tests/test_board.py | head -70; grep -n "taken_by" tests/test_board.py | head
Exit: 0
Stages: 0 0
Output:
    5620-    """A seed group's private folder as `factory.py seed` leaves it: `entry.md` holding the lead's
    5621-    entry and `more`'s, and, with a `tier`, the supervisor's draft `intent.md`."""
    5622-    folder = root / ".sdlc" / "reports" / "seeds" / lead
    5623-    _write(folder / "entry.md", "\n".join(
    5624-        f"## [{i}] [idea] Draft folders {n}\n\nWhy it's worth doing.\n"
    5625-        for n, i in enumerate((lead, *more))
    5626-    ))  # fmt: skip
    5627-    if tier is not None:
    5628-        _write(folder / "intent.md", SEED_DRAFT.format(tier=tier, heading=heading))
    5629-    return folder
    5630-
    5631-
    5632-def _drafts(root: Path) -> dict[str, dict]:
    5633-    return {d["seed"]: d for d in board.state(root)["seed_drafts"]}
    5634-
    5635-
    5636-@pytest.mark.portable
    5637-def test_a_seed_folder_shows_a_card_until_it_opens(served) -> None:
    5638-    """287 R4, R6: a seed folder with `entry.md` is a card in `/state.json`, named by its lead and
    7827:    held = {**SEED_ROWS[0], "taken_by": "009-tidy"}

### Call 6

Command:
    grep -n "^REGISTER = " -A30 tests/test_board.py | head -40; grep -rn "held by seed" tests | head
Exit: 0
Stages: 0 0
Output:
    5462-Priority: high
    5463-Theme: drafts
    5464-Issue: #12
    5465-
    5466-## [2026-11-03-1] [idea] Document reopening
    5467-
    5468-Why it's worth doing.
    5469-Theme: docs
    5470-After: "Reopen drafts"
    5471-
    5472-## [2026-11-04-1] [nit] A small thing in drafts
    5473-
    5474-Theme: drafts
    5475-Paths: `scripts/drafts.py`
    5476-Cost: S
    5477-Value: low
    5478-Raised by: 001-reopen-drafts (correctness)
    tests/test_next_up.py:934:        assert commands["2026-10-02-1"] == "held by seed 2026-10-01-1's draft", commands
    tests/test_skills.py:1064:    assert "`held by seed <lead>'s draft`, which is no command to recommend" in text, "306"
    tests/test_factory_seed.py:1529:    assert commands[FILED] == f"held by seed {IDEA}'s draft", commands

### Call 7

Command:
    sed -n 900,945p tests/test_next_up.py
Exit: 0
Output:
            _entry("2026-10-04", "Trim drafts"),
        )
        _draft(root, "2026-10-01-1", "2026-10-02-1")
        _draft(root, "2026-10-03-1")
        _draft(root, "2026-10-04-1", "2026-10-02-1", opened=True)
        for on in (True, False):
            monkeypatch.setattr(sdlc, "factory_enabled", lambda home, on=on: (on, None))
            commands = {i["id"]: i["command"] for i in _next(root)["items"]}
            assert commands["2026-10-02-1"] == "held by seed 2026-10-01-1's draft", commands
            way = "/sdlc-factory:build" if on else "/sdlc:intent"
            lead = "2026-10-01-1 2026-10-02-1" if on else "2026-10-01-1"
            assert commands["2026-10-01-1"] == f"{way} {lead}", commands
            assert commands["2026-10-03-1"] == f"{way} 2026-10-03-1", commands
            assert commands["2026-10-04-1"] == f"{way} 2026-10-04-1", commands
        monkeypatch.setattr(sdlc, "work_ignored", lambda home: True)
        assert {i["command"] for i in _next(root)["items"]} == {"/sdlc:setup"}


    @pytest.mark.portable
    def test_a_themes_group_takes_its_bugs_and_nits(tmp_path: Path, monkeypatch) -> None:

### Call 8

Command:
    sed -n 5532,5550p tests/test_board.py
Exit: 0
Output:
    def test_the_register_leaves_out_a_shipped_changes_seed(repo, monkeypatch) -> None:
        """541: a seed a shipped change names is held until its close: out of the board's count and
        its groups, as `status` leaves it out."""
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
        assert reg["count"] == before["count"] - 1, (reg["count"], before["count"])
        assert "2026-11-02-1" not in [r["id"] for g in reg["groups"] for r in g["items"]]
        assert reg["count"] == _status_next(repo)["startable"]


    def test_the_board_reads_the_register_cache(tmp_path, monkeypatch) -> None:

### Call 9

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "next_up_skips or next_up_is_none or next_up_keeps" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            _write(repo / ".sdlc" / "work" / "inbox.md",
                   "# Ideas\n\n## [2026-11-01-1] [idea] Reopen drafts\n\nWhy it's worth doing.\n")  # fmt: skip
            _holding_draft(repo, "2026-11-09-1", "2026-11-01-1")
            reg = board.state(repo)["register"]
            assert [i["id"] for i in _status_next(repo)["items"]] == ["2026-11-01-1"]
    >       assert reg["next"] is None, reg["next"]
    E       AssertionError: {'rule': 'idea', 'label': 'idea', 'title': 'Reopen drafts', 'id': '2026-11-01-1', ...}
    E       assert {'rule': 'idea', 'label': 'idea', 'title': 'Reopen drafts', 'id': '2026-11-01-1', ...} is None

    tests/test_board.py:5563: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_next_up_skips_a_seed_another_draft_holds[True]
    FAILED tests/test_board.py::test_next_up_skips_a_seed_another_draft_holds[False]
    FAILED tests/test_board.py::test_next_up_is_none_when_every_ready_row_is_held
    3 failed, 1 passed, 760 deselected in 3.60s

### Call 10

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "next_up_skips" 2>&1 | grep -E "^E" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'rule': 'priority', 'label': 'priority high · bug high', 'title': 'Drafts lose their title', 'id': '2026-11-02-1', ...}
    E       assert ({'rule': 'pri...11-02-1', ...} == {'rule': 'nit...d': None, ...}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Differing items:
    E         {'title': 'Drafts lose their title'} != {'title': '[drafts] 1 open, cost S'}

### Call 11

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "next_up or register" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .........                                                                [100%]
    9 passed, 755 deselected in 2.14s

### Call 12

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "next_up_skips or next_up_is_none or next_up_keeps" 2>&1 | grep -E "^(E  +Assert|FAILED|[0-9]+ )" 
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: {'rule': 'priority', 'label': 'priority high · bug high', 'title': 'Drafts lose their title', 'id': '2026-11-02-1', ...}
    E       AssertionError: {'rule': 'priority', 'label': 'priority high · bug high', 'title': 'Drafts lose their title', 'id': '2026-11-02-1', ...}
    E       AssertionError: {'rule': 'idea', 'label': 'idea', 'title': 'Reopen drafts', 'id': '2026-11-01-1', ...}
    FAILED tests/test_board.py::test_next_up_skips_a_seed_another_draft_holds[True]
    FAILED tests/test_board.py::test_next_up_skips_a_seed_another_draft_holds[False]
    FAILED tests/test_board.py::test_next_up_is_none_when_every_ready_row_is_held
    3 failed, 1 passed, 760 deselected in 1.14s

### Call 13

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "next_up_keeps" 2>&1 | grep -E "^(E  +Assert|FAILED|[0-9]+ )" 
Exit: 0
Stages: 0 0
Output:
    1 passed, 763 deselected in 9.43s

### Call 14

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "next_up_keeps" 2>&1 | grep -E "^(E  +Assert|FAILED|[0-9]+ )" 
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_board.py::test_next_up_keeps_a_drafts_own_lead - TypeError:...
    1 failed, 763 deselected in 0.36s

### Call 15

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "next_up_keeps" 2>&1 | grep -E "^(E  +Assert|FAILED|[0-9]+ )" 
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: None
    FAILED tests/test_board.py::test_next_up_keeps_a_drafts_own_lead - AssertionE...
    1 failed, 763 deselected in 0.76s

### Call 16

Command:
    uv run --group dev ruff format scripts/board.py tests/test_board.py && uv run --group dev ruff check scripts/board.py tests/test_board.py && git diff --stat && uv run --group dev pytest -q tests/test_board.py -k "next_up or register" 2>&1 | tail -2
Exit: 1
Stages: 1
Output:
    2 files left unchanged
    E501 Line too long (103 > 100)
        --> tests/test_board.py:5559:101
         |
    5557 |     monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, None))
    5558 |     _write(repo / ".sdlc" / "work" / "inbox.md",
    5559 |            "# Ideas\n\n## [2026-11-01-1] [idea] Reopen drafts\n\nWhy it's worth doing.\n")  # fmt: skip
         |                                                                                                     ^^^
    5560 |     _holding_draft(repo, "2026-11-09-1", "2026-11-01-1")
    5561 |     reg = board.state(repo)["register"]
         |

    Found 1 error.

### Call 17

Command:
    uv run --group dev ruff format --check scripts/board.py tests/test_board.py && uv run --group dev ruff check scripts/board.py tests/test_board.py && git diff --stat && uv run --group dev pytest -q tests/test_board.py -k "next_up or register" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    2 files already formatted
    All checks passed!
     scripts/board.py    |  6 ++++--
     tests/test_board.py | 48 ++++++++++++++++++++++++++++++++++++++++++++++++
     2 files changed, 52 insertions(+), 2 deletions(-)
    .........                                                                [100%]
    9 passed, 755 deselected in 2.61s

### Call 18

Command:
    git grep -n -i "next up\b.*\(box\|drawer\)\|drawer.*next up\|its first item" -- README.md docs plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    git grep -n -i "next up" -- README.md docs | head
Exit: 0
Stages: 0 0
Output:
    README.md:138:an `After: <id>` line to make it wait for another, and status's **Next up** puts forward the ten to
    docs/REFERENCE.md:1514:prints `■ Your instructions` after `■ Next up`, the ranked lines first, by rank: each line's id,
    docs/REFERENCE.md:1521:**What comes next.** `sdlc.py status` ends with a `■ Next up` section: what to start once the open

### Call 20

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 667 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/667-next-up-box-skips-held-seeds/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    667-next-up-box-skips-held-seeds: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $114 would carry it there

### Call 21

Command:
    ls .sdlc/work/667-next-up-box-skips-held-seeds/build/ ; cat .sdlc/work/667-next-up-box-skips-held-seeds/build/*gate* 2>/dev/null | head -20; git status --short
Exit: 0
Output:
    base-shots.md
    (eval):1: no matches found: .sdlc/work/667-next-up-box-skips-held-seeds/build/*gate*
     M scripts/board.py
     M tests/test_board.py
    ?? .sdlc/work/667-next-up-box-skips-held-seeds/

