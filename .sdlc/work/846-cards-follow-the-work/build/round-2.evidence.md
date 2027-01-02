# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 00931b20-2951-48a0-9e76-1fb5d48c59f8
Task: rework

### Call 1

Command:
    cat .sdlc/work/846-cards-follow-the-work/reviews/round-1/verified.md | head -60; sed -n 13680,13740p scripts/sdlc.py; grep -n "def inbox_entries\|def nit_entries\|def register_of\|def seed_context\|unreadable" scripts/sdlc.py | head -30
Exit: 0
Stages: 0 0
Output:
            return sorted(
    1067:    deciding. Files only: nothing run, nothing of the factory's read, and a missing or unreadable
    2387:    rest. Never raises: an unreadable or malformed file is a problem, and a section with one is
    2529:    findings.md. Never raises: an unreadable or malformed file is a problem, and a section with
    2722:def inbox_entries(root: Path) -> list[dict]:
    2837:def nit_entries(root: Path) -> tuple[list[dict], list[str]]:
    3293:    # merges, and allocation counts the open folders and worktrees itself. Only an unreadable one
    8256:    `problems`, what makes the file unreadable (a stray line before the first entry, a `## ` line
    8508:    now, since a pull request merges without a word here: merged or unreadable is a refusal, never
    11359:    if state == "unreadable" and "release" in cfg["git"]["push"]:
    12476:def register_of(root: Path):
    12750:    run from a change's worktree, GitHub unreadable, an id GitHub holds with other text this move
    13623:def seed_context(
    17579:    manifest, unreadable = read_manifest(root)
    17590:    if unreadable:
    17595:                "class": "unreadable",
    17596:                "detail": unreadable,
    17807:    manifest, unreadable = read_manifest(root)
    17809:    if unreadable:
    17810:        return f"{unreadable}  /sdlc:setup"

### Call 2

Command:
    sed -n 2722,2760p scripts/sdlc.py; sed -n 2837,2870p scripts/sdlc.py; sed -n 13640,13680p scripts/sdlc.py
Exit: 0
Output:
        states = {e["title"]: "building" for e in ideas if is_building(e) or e["title"] in building}
        # What takes an `After:` seed (294 R2): the first open change naming it that isn't dropped,
        # which close will remove, whatever a dropped one names before it.
        live = {f"{r['id']}-{r['slug']}" for r in holding if r.get("stage") != "dropped"}
        taker = {
            e["title"]: next((c for ref, c in named if c in live and ref_matches(ref, e)), None)
            for e in ideas
        }
        open_titles = {
            e["title"] for e in ideas
            if e["title"] not in states or (holder[e["title"]] and not taker[e["title"]]
                                            and not is_building(e))
        }  # fmt: skip
        for e in ideas:
            states.setdefault(e["title"], _seed_state(e, open_titles, building))
        every = sorted((e for e in ideas if states[e["title"]] == "ready"), key=lambda e: e["date"])
        # High and low are ranked apart from the rules between them, so an entry without a
        # `Priority:` line ranks among the rest exactly as it did before there was one.
        high = [e for e in every if entry_priority(e) == "high"]
        low = [e for e in every if entry_priority(e) == "low"]

### Call 3

Command:
    sed -n 2870,2900p scripts/sdlc.py; grep -n "can't be read" scripts/sdlc.py | head; grep -n "def register\b\|def register(\|standing" scripts/board.py
Exit: 0
Output:
        """What retro weighs: how many are open, and per theme how many and how old the oldest is."""
        themes: dict[str, dict] = {}
        for n in nits:
    849:    """Why `[git] land` can't be read at `ref`, the commit `trunk` names: its `.sdlc/config.toml`
    2063:        return [_gap("intent.md", "intent scaffold", "intent.md can't be read")]
    2397:        out["problems"].append(f"{CHECKS} can't be read: {e}")
    2541:        out["problems"].append(f"{FINDINGS} can't be read: {e}")
    2726:    a template's example is never an entry. A register that can't be read holds none:
    2838:    """Every open nit, the register's `[nit]` entries, and what about them can't be read. A retired
    2844:        return [], [f"can't be read: {e}"]
    3396:    change's `entries.md` there, which close files. One that can't be read is left out."""
    3439:        print(f"⚠  no id is given while the register on GitHub can't be read: {e}", file=sys.stderr)
    3736:    """(each branch on `remote` that names change `ident`, why it can't be read), asked of the
    44:`run_records.seed_drafts()`, by the register's standing that same `next_up()` call read (846),
    235:    # The register's standing this reading already took (846 R12); none when it failed, so a
    238:    standing = reg.pop("standing", None)
    243:        "seed_drafts": sdlc.run_records.seed_drafts(home, now, standing),
    344:def register(root: Path, home: Path, cfg: dict, listed: list | None = None) -> dict:
    354:    when the reading holds it. `standing` is the register's as `next_up()` read it (846 R12),
    376:        "standing": found["standing"],

### Call 4

Command:
    sed -n 13623,13642p scripts/sdlc.py; grep -n "seed_context(" scripts/*.py plugins/factory/scripts/*.py; grep -n "def seed_drafts" -A40 scripts/run_records.py | head -60
Exit: 0
Stages: 0 0
Output:
    5212-    every card is kept, `gone` empty and `holds` its ids. Nothing is deleted."""
    5213-    try:
    5214-        folders = sorted(p for p in (home / SEEDS).iterdir() if p.is_dir())
    5215-    except OSError:
    5216-        return []
    5217-    cards = []
    5218-    for card in (seed_draft(f, now) for f in folders):
    5219-        if card is None:
    5220-            continue
    5221-        gone = [] if standing is None else [
    5222-            {"id": i, "by": standing.get(i)} for i in card["ids"]
    5223-            if i not in standing or standing[i] is not None
    5224-        ]  # fmt: skip
    5225-        if gone and len(gone) == len(card["ids"]):
    5226-            continue
    5227-        left = {g["id"] for g in gone}
    5228-        lead_gone = bool(card["ids"]) and card["ids"][0] in left
    5229-        holds = [] if lead_gone else [i for i in card["ids"] if i not in left]
    5230-        cards.append({**card, "gone": gone, "holds": holds})
    5231-    return cards

### Call 5

Command:
    sed -n 14400,14440p scripts/sdlc.py
Exit: 0
Output:
        for row in seeds:
            for p in row["cites"]["paths"]:
                cited.setdefault(p, []).append(row["id"])
        counts = Counter(t for e in entries if (t := entry_theme(e)))
        report = {
            "last_groom": groom, "due": groom_due(home, cfg), "factory": factory_enabled(home)[0],
            "seeds": seeds,
            "shared": [{"path": p, "ids": ids} for p, ids in cited.items() if len(ids) > 1],
            "themeless": [
                r["id"] for e, r in zip(entries, seeds, strict=True)
                if r["kind"] != "nit" and not r["theme"] and not r["taken_by"] and not is_building(e)
            ],
            "themes": dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))),
        } | _groom_unranked(home, cfg, entries, today)  # fmt: skip
        if asked:
            context = seed_context(home, standing={r["id"]: r["taken_by"] for r in seeds})
            report["groups"] = [
                {"ids": ids, "command": seed_command(
                    [{"id": i, "title": by_id[i]["title"], "issues": entry_issues(by_id[i])}
                     for i in ids], *context)}

### Call 6

Command:
    grep -n "def test_a_seed_card_follows_the_registers_standing" -A60 tests/test_board.py | head -80; grep -n "def test_a_seed_card_names_each_seed_that_has_gone" -A50 tests/test_board.py | head -60
Exit: 0
Stages: 0 0
Output:
    9309-    ]
    9291:def test_a_seed_card_names_each_seed_that_has_gone() -> None:
    9292-    """846 R12: a seed card names each id that has gone, `<id> left the register` or `<id> taken by
    9293-    <change>`, one line each, and its number lists only the ids the draft still holds, or its lead
    9294-    once that has gone."""
    9295-    draft = {"seed": "2026-11-02-1", "ids": ["2026-11-02-1", "2026-11-05-1", "2026-11-06-1"],
    9296-             "holds": ["2026-11-02-1"], "tier": 1, "title": "Drafts lose their title",
    9297-             "state": "waits", "problems": [],
    9298-             "gone": [{"id": "2026-11-05-1", "by": None},
    9299-                      {"id": "2026-11-06-1", "by": "009-keep-drafts"}]}  # fmt: skip
    9300-    lead = {**draft, "holds": [], "gone": [{"id": "2026-11-02-1", "by": None}]}
    9301-    seed, led = _run_cards("[seedCard(input.draft), seedCard(input.lead)]",
    9302-                           {"draft": draft, "lead": lead})  # fmt: skip
    9303-    lines = [_text(n) for n in _nodes(seed, "div") if n["attrs"].get("class") == "gone"]
    9304-    assert lines == ["2026-11-05-1 left the register", "2026-11-06-1 taken by 009-keep-drafts"]
    9305-    assert _text(seed).startswith("2026-11-02-1seed"), _text(seed)
    9306-    assert _text(led).startswith("2026-11-02-1seed"), _text(led)
    9307-    assert [_text(n) for n in _nodes(led, "div") if n["attrs"].get("class") == "gone"] == [
    9308-        "2026-11-02-1 left the register"
    9309-    ]

### Call 7

Command:
    sed -n 1205,1230p scripts/board.html
Exit: 0
Output:
      line.textContent = g.by ? `${g.id} taken by ${g.by}` : `${g.id} left the register`;
      return line;
    }
    function seedCard(d) {
      const running = d.state === "specifying" && d.elapsed !== null && d.elapsed !== undefined;
      const held = d.holds || d.ids;
      return h("div", { class: "card seed", "data-seed": d.seed },
        h("div", { class: "card-top" },
          h("span", { class: "num" }, held.join(", ") || d.seed),
          h("span", { class: "badge seed" }, "seed"),
          d.tier ? h("span", { class: "badge" }, `T${d.tier}`) : null),
        h("div", { class: "title" }, d.title || d.seed),
        h("div", { class: "state" }, SEED_STATE[d.state] || d.state, running ? ` · ${dur(d.elapsed)} so far` : null),
        (d.gone || []).map(goneLine),
        d.problems.length ? fold(`seed ${d.seed}`, plural(d.problems.length, "problem"), d.problems) : null);
    }

    // A landed change's open deploy (448 R11, 488 R10), facts alone: one its close still runs is a
    // card in Landing; any other is the person's, in the attention band. Never a change card. It
    // opens its own drawer (463 R13), its badge what happened in words: one that handed the rest to

### Call 8

Command:
    grep -n "^def _drafts\|^def _seed_folder" -A15 tests/test_board.py | head -40; grep -n "next_up(" tests/test_factory_seed.py | head -5; grep -n "def test_.*standing\|def _draft_folder" tests/test_factory_seed.py
Exit: 0
Output:
    5814-    return {d["seed"]: d for d in board.state(root)["seed_drafts"]}
    5815-
    5816-
    5817-@pytest.mark.portable
    5818-def test_a_seed_folder_shows_a_card_until_it_opens(served) -> None:
    5819-    """287 R4, R6: a seed folder with `entry.md` is a card in `/state.json`, named by its lead and
    5820-    titled by its draft's heading, else its lead entry's; a folder without `entry.md`, or one
    5821-    `open-seed` has opened, shows nothing, and none shows once the folder is gone."""
    5822-    root, url, _ = served
    5823-    folder = _seed_folder(root, "2026-11-06-1", "1", more=("2026-11-07-1",))
    5824-    _seed_folder(root, "2026-11-08-1", "1", heading="# A draft with no NNN heading")
    5825-    (root / ".sdlc" / "reports" / "seeds" / "2026-11-09-1").mkdir()
    5826-
    5827-    def cards() -> dict[str, dict]:
    5828-        st = json.loads(_get(url + "/state.json")[1])
    1541:        found = sdlc.next_up(root, sdlc.load_config(root)[0], [], date.today())["items"]
    3058:        found = sdlc.next_up(root, sdlc.load_config(root)[0], [], date.today())
    3107:        found = sdlc.next_up(root, sdlc.load_config(root)[0], holding, date.today())
    2998:def _draft_folder(home: Path, lead: str, ids: list[str]) -> Path:
    3008:def test_a_drafts_gone_seeds_follow_the_registers_standing(tmp_path) -> None:

### Call 9

Command:
    grep -n "^from datetime\|^import datetime\|date\b" tests/test_board.py | head -3; uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_seed_card_follows_the_registers_standing tests/test_board.py::test_a_seed_card_names_each_seed_that_has_gone 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
                     "gone": [{"id": "2026-11-02-1", "by": None}]}  # fmt: skip
            seed, led, none = _run_cards(
                "[seedCard(input.draft), seedCard(input.lead), seedCard(input.empty)]",
                {"draft": draft, "lead": lead, "empty": empty},
            )
            lines = [_text(n) for n in _nodes(seed, "div") if n["attrs"].get("class") == "gone"]
            assert lines == ["2026-11-05-1 left the register", "2026-11-06-1 taken by 009-keep-drafts"]
            assert _text(seed).startswith("2026-11-02-1seed"), _text(seed)
    >       assert _text(led).startswith("2026-11-05-1, 2026-11-06-1seed"), _text(led)
    E       AssertionError: 2026-11-02-1seedT1Drafts lose their titleits draft waits for your yes2026-11-02-1 left the register
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0x10b0925e0>('2026-11-05-1, 2026-11-06-1seed')
    E        +    where <built-in method startswith of str object at 0x10b0925e0> = '2026-11-02-1seedT1Drafts lose their titleits draft waits for your yes2026-11-02-1 left the register'.startswith
    E        +      where '2026-11-02-1seedT1Drafts lose their titleits draft waits for your yes2026-11-02-1 left the register' = _text({'tag': 'div', 'attrs': {'class': 'card seed', 'data-seed': '2026-11-02-1'}, 'kids': [{'tag': 'div', 'attrs'

    tests/test_board.py:9324: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_seed_card_follows_the_registers_standing
    FAILED tests/test_board.py::test_a_seed_card_names_each_seed_that_has_gone - ...
    2 failed in 15.03s

### Call 10

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_seed_card_follows_the_registers_standing 2>&1 | grep -E "^E|Error" | head -8
Exit: 0
Stages: 1 0 0
Output:
                    raise OSError("the register can't be read")
    E           AssertionError: an unread register hides none
    E           assert [] == ['2026-11-06-...2026-11-08-1']
    E
    E             Right contains 2 more items, first extra item: '2026-11-06-1'
    E             Use -v to get more diff
    tests/test_board.py:9287: AssertionError

### Call 11

Command:
    grep -n '"standing"\|\["standing"\]\|standing=' scripts/sdlc.py scripts/board.py plugins/factory/scripts/*.py; uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_seed_card_follows_the_registers_standing tests/test_board.py::test_a_seed_card_names_each_seed_that_has_gone 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:13846:            "standing": standing}  # fmt: skip
    scripts/sdlc.py:14440:        context = seed_context(home, standing={r["id"]: r["taken_by"] for r in seeds})
    scripts/board.py:238:    standing = reg.pop("standing", None)
    scripts/board.py:376:        "standing": found["standing"],
    ..                                                                       [100%]
    2 passed in 0.59s

### Call 12

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_seed_card_follows_the_registers_standing tests/test_board.py::test_a_seed_card_names_each_seed_that_has_gone 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: an unread register hides none
    E           assert [] == ['2026-11-06-...2026-11-08-1']
    E       AssertionError: 2026-11-02-1seedT1Drafts lose their titleits draft waits for your yes2026-11-02-1 left the register
    E       assert False
    2 failed in 0.56s

### Call 13

Command:
    sed -n '/^## The seed card/,$p' .sdlc/work/846-cards-follow-the-work/checks.md; git grep -n -i "card's number\|its number\|lead once\|holds || \|d.holds" -- docs README.md scripts/board.py scripts/run_records.py plugins/factory/README.md skills | head
Exit: 0
Stages: 0 0
Output:
    ## The seed card names its gone seeds

    The page builds the gone line with `textContent`, never from a string of HTML, which only a revert
    of that line could change.

    ```sh
    grep -qF 'line.textContent = g.by ? `${g.id} taken by ${g.by}` : `${g.id} left the register`;' scripts/board.html
    grep -qF '(d.gone || []).map(goneLine)' scripts/board.html
    ```
    README.md:152:  change through its stages and holds its artifacts once it closes. Without GitHub, a counter in
    docs/CONTRIBUTING.md:732:- `pull(ref, into=None)`: one pull request by its number or its link: `{repo, number, url, author,
    docs/FEATURES.md:92:- **`rewrite`**: the third fixed edit of an approved Tier 2 spec, beside `amend` and moving a requirement to Verification: one requirement changed to the person's words, marked `(changed by D<n>)`, or struck through, mar
    docs/REFERENCE.md:173:`commands.land_deploy` names a landed change's deploy, `{id}` its number. Unset by default, and
    docs/REFERENCE.md:345:and fast-forwards the local one when it is strictly behind, the main checkout has it out and holds
    docs/REFERENCE.md:865:given. Wherever per-command holds can't be relied on (Windows, a `CLAUDE_CODE_SHELL_PREFIX` of
    docs/REFERENCE.md:1387:never zero. Four are always unmeasured, since no record holds them: a builder's own check runs,
    docs/REFERENCE.md:1784:so, unless another record holds it now.
    docs/REFERENCE.md:1829:it), or one carrying the `[building]` tag older versions wrote. A change that has shipped holds its
    docs/REFERENCE.md:1949:change, its change closed or dropped, or its number another change's here or on the base branch

### Call 14

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_board.py tests/test_factory_seed.py tests/test_next_up.py tests/test_status.py -k "seed or draft or next_up or standing or register" 2>&1 | tail -3; uv run --group dev ruff check scripts/sdlc.py tests/test_board.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_board.py
Exit: 0
Output:
    ........................................................................ [ 66%]
    .......................................................................  [100%]
    215 passed in 41.93s
    All checks passed!
    2 files already formatted

### Call 15

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 846 2>&1 | tail -15; echo "exit ${PIPESTATUS[0]}"
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/846-cards-follow-the-work/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    exit

### Call 16

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 846 > /tmp/846-check.log 2>&1; echo "exit $?"; grep -E "passed|failed|error" /tmp/846-check.log | head -8
Exit: 0
Stages: 0 0
Output:
    exit 0
    846-cards-follow-the-work: this code already passed an earlier check (2027-01-02T01:23:29Z), which the round's snapshot takes as its gate; nothing ran

