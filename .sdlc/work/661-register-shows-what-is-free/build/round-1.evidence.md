# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 86693a7b-2b0a-459e-98bd-2f2ecd1d8a01
Task: build

### Call 1

Command:
    ls .sdlc/work/661-register-shows-what-is-free && cat .sdlc/work/661-register-shows-what-is-free/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `status`'s printed text doesn't change.

    ## Open questions

    - Is the default filter Not taken on every open, or only until the person picks another?

    ## Approach

    In `next_up()`, mark each row in `all` whose id is in `taken_ids` with what holds it (`taken_by`:
    the change for a nit taken in, `seed <lead>'s draft` for a draft), so the board reads the same set
    `startable` counts. In `board.html`, add `["free", "Not taken"]` first in `SEED_FILTERS` and make it
    the default, its predicate a row with no `taken_by` (a waiting seed is never in it); under the other
    filters a taken row shows `held by <taken_by>` and no copy button. Tests in `tests/test_board.py`
    (the button's count equals the Not taken pill's, a taken row is left out of it and shown held under
    All) and `tests/test_next_up.py` (`taken_by` on a nit an open change takes in and on a seed a draft
    holds), each failing without the change.
    ?? .sdlc/work/661-register-shows-what-is-free/
    0a0785bf File 2026-12-28-30
    10b21abf Refresh the sdlc setup for 2.3.0
    023abb11 Release 2.3.0

### Call 2

Command:
    grep -n "def next_up\|taken_ids\|startable" scripts/sdlc.py | head -50; grep -n "def register\|startable\|taken" scripts/board.py | head; grep -n "SEED_FILTERS\|function seedsView\|function seedRow\|seedFilter\|taken" scripts/board.html | head -40
Exit: 0
Stages: 0 0
Output:
    12941:        items, every + pending, nits, today, command, nits_command, pending, taken_ids
    12976:            "startable": startable}  # fmt: skip
    17691:                                      "seeds": found["seeds"], "startable": found["startable"]},
    62:a second `board` on a taken port calls the board there its own only when the ids match; another
    320:def register(root: Path, home: Path, cfg: dict) -> dict:
    322:    passes it (`analyze()`'s `holding`), reshaped and never re-ranked. `count` is its `startable`
    340:        "count": found["startable"],
    398:    opened read-only, never created; a free lock is taken and let go at once, as `train.py`'s
    1778:    when the port is taken."""
    1305:function seedRow(r, next) {
    1322:const SEED_FILTERS = [["all", "All"], ["ready", "Ready to build"], ["decide", "Needs a decision"]];
    1324:let seedFilter = "all";
    1329:function seedsView(reg) {
    1334:    SEED_FILTERS.map(([key, label]) => h("button", { type: "button", class: "pill-btn", "data-filter": key,
    1335:      "aria-pressed": String(seedFilter === key) },
    1342:  const groups = reg.groups.map((g) => ({ ...g, shown: g.items.filter((r) => shows(r, seedFilter)) }))
    1353:  if (seedFilter === "all" && waiting.length) {
    1435:// reading only as it waits for slots, so between steps none is taken, and a reading older than
    2080:    seedFilter = filter.dataset.filter;
    2082:    const back = $("d-doc").querySelector(`[data-filter="${CSS.escape(seedFilter)}"]`);

### Call 3

Command:
    sed -n 12780,12990p scripts/sdlc.py; sed -n 310,360p scripts/board.py; sed -n 1280,1380p scripts/board.html; sed -n 2070,2090p scripts/board.html
Exit: 0
Output:
      }
      const b = e.target.closest("button[data-path]");
      if (b && open) show(open.change, b.dataset.path);
    });
    // A rendered link to another file of the change opens it here, and focus goes to the pane. In
    // the register's view, a filter shows its seeds.
    $("d-doc").addEventListener("click", (e) => {
      const filter = e.target.closest("[data-filter]");
      if (filter) {
        seedFilter = filter.dataset.filter;
        paintSeeds();
        const back = $("d-doc").querySelector(`[data-filter="${CSS.escape(seedFilter)}"]`);
        if (back) back.focus();
        return;
      }
      const a = e.target.closest("a[data-path]");
      if (!a) return;
      e.preventDefault();
      if (open) { show(open.change, a.dataset.path); $("d-pane").focus(); }
    });

### Call 4

Command:
    grep -n "def _next_themes\|def _nit_claims" scripts/sdlc.py
Exit: 0
Output:
    13007:def _next_themes(
    14028:def _nit_claims(home: Path, ids: list[str]) -> dict[str, str]:

### Call 5

Command:
    sed -n "$(grep -n 'def _next_themes' scripts/sdlc.py | cut -d: -f1),+95p" scripts/sdlc.py
Exit: 0
Output:
        version. Never runs one; `status` and release only say so."""
        since = last_retrospective(home, cfg["git"]["base"])
        every = _release_tags(home, cfg, None)
        in_range = _release_tags(home, cfg, since) if since else every
        regexes = {p["name"]: p["regex"] for p in release_tag_patterns(cfg)}

        def major(tag: str, unit: str | None) -> int | None:
            # A tag template without {version} names no version: no major rule, only the count.
            version_re = regexes.get(unit)
            m = version_re.match(tag) if version_re else None
            return _semver(m.group(1))[0] if m else None

        why = []
        threshold = cfg["retro"]["after_releases"]
        if threshold and len(in_range) >= threshold:
            names = ", ".join(t["tag"] for t in in_range)
            last = "the last retrospective" if since else "the start, with none yet"
            why.append(f"{len(in_range)} releases since {last} ({names})")
        for t in in_range:
            # Against the tag before it of the same unit: one unit's 2.x after another's 1.x is no

### Call 6

Command:
    sed -n "$(grep -n 'def _nit_claims' scripts/sdlc.py | cut -d: -f1),+30p" scripts/sdlc.py; grep -n '"id": None\|\["id"\] = None\|"id": m.group' scripts/sdlc.py | head
Exit: 0
Output:
        folder name; None when none does."""
        return next((name for ref, name in claims if ref_matches(ref, entry)), None)


    def _as_written(entry: dict | None) -> dict | None:
        """An entry as its own lines hold it: without `after`, which `parse_entries()` resolves to the
        title of an entry still in the file, so a neighbour's removal would read as an edit. The
        `After:` line as written stays in `fields`."""
        return entry and {k: v for k, v in entry.items() if k != "after"}


    def _groom_refusals(home: Path, updated: list[str], before: dict, after: dict) -> list[str]:
        """What a groom (591 R13) may not change, among the entries it updates: one an open change
    1630:        "id": m.group(1),
    8189:                {"id": m.group(1), "slug": m.group(2), "branch": branch, "worktree": str(tree),
    8209:                {"id": m.group(1), "slug": m.group(2), "branch": branch, "worktree": str(tree),
    9783:        "id": m.group(1), "slug": m.group(2), "name": name,
    9888:        "id": m.group(1),
    10187:    rec: dict = {"id": m.group(1), "slug": m.group(2), "name": name, "title": "", "tier": None}
    12927:                              "id": None, "kind": "nit", "theme": theme,

### Call 7

Command:
    grep -rn "_next_themes(" scripts/ tests/ | grep -v "def "; grep -n "startable\|draft\|Nits taken in" tests/test_next_up.py | head -30; grep -n "def test.*register\|startable\|seedFilter\|SEED_FILTERS\|node\b" tests/test_board.py | head -40
Exit: 0
Stages: 0 0
Output:
    2618:    `test_shown_as_holds_each_figure_as_the_page_shows_it` runs: a second more keeps every node,
    2643:@needs_node
    2660:@needs_node
    2662:    """R14: the card, chevron, deploy or fold that held focus gets it back on its new node after a
    2703:    copy button's `Copied` or `Copy failed`. What they say is run under node in
    2715:@needs_node
    2719:    node alone. The drawer's region stays silent but for a copy's result (455 R27)."""
    2783:@needs_node
    2809:# which a node that is hidden or off the page never takes; events, which bubble; and `fetch` and
    2924:  // 455 R14: an SVG node records its namespace, so a test reads it as it reads an HTML one.
    2928:  // As a browser's: a focused node taken off the page leaves the body active.
    3000:    page's whole script, in its scope, under node over the stand-in DOM. `input` is `given`. The
    3002:    throws is a `RuntimeError` holding node's words."""
    3015:    out = subprocess.run(["node", "-"], input=program, capture_output=True, encoding="utf-8")
    3022:    """`renderMarkdown()` as the page has it, run under node over the stand-in DOM."""
    3086:@needs_node
    3088:    """124: a `.md` file in the drawer reads as a document, every construct its own node."""
    3154:@needs_node
    3178:    any width. What it renders is run under node in
    3195:@needs_node

### Call 8

Command:
    grep -n "seedsView\|register(\|seed_drafts\|def _run_page\|def _register\|Nits taken in" tests/test_board.py | head -40; grep -n "seed_drafts\|startable\|taken" tests/test_next_up.py | head -30
Exit: 0
Stages: 0 0
Output:
    139:        "building": [], "all": [], "seeds": {}, "startable": 0,
    161:    still says `[seed]`: the change's `idea:` line alone marks it taken."""
    787:    """100 R3: an open change's `idea:` or `fixes:` line marks its entry taken, with no tag on it,
    880:    """284: a theme taken as one change is build's, through status's own printing, its nit
    971:def test_a_themes_group_leaves_out_what_is_taken(tmp_path: Path, monkeypatch) -> None:
    993:        "Nits taken in: 2026-10-06-1.\n",
    998:    assert groups["logs"] is None, "a lead's own draft is taken too: its line resumes it"
    1026:    whose only one is taken has no line, one with one of two taken counts 1, in `status --json`'s
    1041:        "Nits taken in: 2026-10-04-1, 2026-10-05-1.\n",
    1070:    `After:` seed with its id, whether it is still open and the change taking it, and the taken
    1101:    # Both taken: ready, and the numbers sorted by value, `1000` after `999`.
    1107:    # Two `After:` seeds taken by one change: its number once.
    1173:    assert set(data) == {"items", "warnings", "seeds", "startable"}
    1176:    assert data["startable"] == 2, data["startable"]
    1188:def test_startable_leaves_out_taken_and_waiting_seeds(tmp_path: Path) -> None:
    1189:    """455 R1: `startable` counts the ready ideas and bugs and the open nits of any cost, less
    1190:    every id `taken_ids` holds (a seed draft's, a nit an open change takes in by its `idea:` line
    1205:    assert before["startable"] == 7, before["startable"]
    1212:        "Nits taken in: 2026-10-07-1.\n",
    1218:    assert after["startable"] == 4, after["startable"]

### Call 9

Command:
    sed -n 960,1025p tests/test_next_up.py; sed -n 1185,1240p tests/test_next_up.py; sed -n 715,760p tests/test_board.py; sed -n 7680,7760p tests/test_board.py
Exit: 0
Output:
    def test_the_new_colours_meet_contrast() -> None:
        """455 R29: in light, the system's dark and the chosen dark, each kind pill's text on its tint
        meets 4.5:1 and each stripe colour 3:1 against `--panel` (WCAG's ratio)."""
        css, _ = _page_parts()
        blocks = [
            re.search(r"(?m)^:root \{(.*?)\}", css, re.S).group(1),
            re.search(r':root:not\(\[data-theme="light"\]\) \{(.*?)\}', css, re.S).group(1),
            re.search(r':root\[data-theme="dark"\] \{(.*?)\}', css, re.S).group(1),
        ]
        for block in blocks:
            props = dict(re.findall(r"--([\w-]+):\s*(#[0-9a-fA-F]{6})", block))
            for kind in ("bug", "idea", "nit"):
                ratio = _contrast(props[f"kind-{kind}"], props[f"kind-{kind}-bg"])
                assert ratio >= 4.5, (kind, ratio)
            for stripe in ("stop", "stall", "accent", "slot-gate"):
                ratio = _contrast(props[stripe], props["panel"])
                assert ratio >= 3, (stripe, ratio)


    # ---------------------------------------------------------------- answers the build doesn't follow

### Call 10

Command:
    sed -n 5440,5530p tests/test_board.py; sed -n 6305,6360p tests/test_board.py; grep -n "def _seed_folder\|def _run_cards\|def _nodes\|def _text\|def _part\|^SEED_ROWS\|^WAITING_ROW\|def _repo\b\|def _write\b" tests/test_board.py
Exit: 0
Output:
        changes = json.loads(capsys.readouterr().out)["changes"]
        board_only = ("run", "file_notes", "yours")
        assert changes and all(k not in c for c in changes for k in board_only), changes
        assert all("yours" in c for c in _cards(repo).values()), "the board's cards carry it"


    # ---------------------------------------------------------------- 450: the redesign's page


    def _run_cards(call: str, given: object) -> object:
        """`call`, an expression over the page's functions and `input` (`given`), as `_run_page()`
        reads it back."""
    79:def _write(path: Path, text: str) -> None:
    3027:def _nodes(tree, tag: str | None = None) -> list[dict]:
    3037:def _text(tree) -> str:
    5594:def _seed_folder(
    6358:def _run_cards(call: str, given: object) -> object:
    7366:def _part(tree, cls: str) -> dict:
    7658:SEED_ROWS = [
    7672:WAITING_ROW = {"id": "2026-11-03-1", "kind": "bug", "severity": "low", "title": "Document it",

### Call 11

Command:
    sed -n 5594,5612p tests/test_board.py; sed -n 3027,3045p tests/test_board.py; sed -n 7366,7375p tests/test_board.py; sed -n 7655,7680p tests/test_board.py; grep -n "^def _draft" -A15 tests/test_next_up.py
Exit: 0
Output:
    def test_a_seed_row_leads_with_its_kind() -> None:
        """455 R25: a register row leads with a tinted kind pill and its icon, a bug's severity beside
        its word; the id follows, muted; the meta line no longer says `severity`."""
        got = _run_cards("[...input.map((r) => seedRow(r, null))]", [*SEED_ROWS, WAITING_ROW])
    905:def _draft(root: Path, *ids: str, opened: bool = False) -> None:
    906-    """A seed draft folder led by `ids[0]`, holding `ids`, as `factory.py seed` writes one."""
    907-    folder = root / ".sdlc" / "reports" / "seeds" / ids[0]
    908-    folder.mkdir(parents=True)
    909-    text = "".join(f"## [{i}] [idea] Seed {i}\n\nIts text.\n\n" for i in ids)
    910-    (folder / "entry.md").write_text(text, encoding="utf-8", newline="\n")
    911-    if opened:
    912-        (folder / "opened").write_text("", encoding="utf-8", newline="\n")
    913-
    914-
    915-@pytest.mark.portable
    916-def test_a_seed_another_draft_holds_names_its_draft(tmp_path: Path, monkeypatch) -> None:
    917-    """306: a seed another lead's draft holds names that draft, never build, factory on or off;
    918-    the draft's lead names its whole group; an opened draft, whose change takes its seeds, and a
    919-    lead's draft of itself alone leave every line as before."""
    920-    root = _repo(tmp_path)

### Call 12

Command:
    uv run --group dev pytest -q tests/test_next_up.py::test_a_taken_row_says_what_holds_it 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    >       held = {r["id"]: r["taken_by"] for g in found["all"] for r in g["items"]}
                             ^^^^^^^^^^^^^
    E       KeyError: 'taken_by'

    tests/test_next_up.py:1247: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_next_up.py::test_a_taken_row_says_what_holds_it - KeyError:...
    1 failed in 0.82s

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old_sig = "    waiting: list[dict],\n    taken: set[str] = frozenset(),\n) -> tuple[list[dict], list[dict]]:"
    new_sig = "    waiting: list[dict],\n    taken: dict[str, str] | None = None,\n) -> tuple[list[dict], list[dict]]:"
    assert s.count(old_sig) == 1
    s = s.replace(old_sig, new_sig)
    old_doc = "    then its nits, less the `taken` ids (a draft's, or a nit an open change takes in), offered\n    while two or more are left, one an idea or a bug to lead it (284, 306), and its `waiting`\n    seeds, in register order, with no command: none can start yet (287).\"\"\""
    new_doc = "    then its nits, less the `taken` ids (a draft's, or a nit an open change takes in), offered\n    while two or more are left, one an idea or a bug to lead it (284, 306), and its `waiting`\n    seeds, in register order, with no command: none can start yet (287). Each row is a copy\n    carrying `taken_by`, what `taken` says holds it, else None (661).\"\"\"\n    taken = taken or {}"
    assert s.count(old_doc) == 1
    s = s.replace(old_doc, new_doc)
    old_rows = '        rows = [i for i in items if i["id"] and i["theme"] == name]\n'
    new_rows = '        rows = [{**i} for i in items if i["id"] and i["theme"] == name]\n'
    assert s.count(old_rows) == 1
    s = s.replace(old_rows, new_rows)
    old_tail = '                 for n in nits if (n["theme"] or None) == name]  # fmt: skip\n'
    new_tail = old_tail + '        for r in rows:\n            r["taken_by"] = taken.get(r["id"])\n'
    assert s.count(old_tail) == 1
    s = s.replace(old_tail, new_tail)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_next_up.py 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    ..................................................                       [100%]
    50 passed in 5.86s

### Call 14

Command:
    sed -n 5415,5442p tests/test_board.py; grep -n "^def repo\|^def served" -A12 tests/test_board.py | head -40; sed -n 6358,6375p tests/test_board.py
Exit: 0
Output:
    655-
    656-
    657-def _get(url: str, method: str = "GET", headers: dict | None = None) -> tuple[int, bytes, dict]:
    658-    req = urllib.request.Request(url, method=method, headers=headers or {})
    def _run_cards(call: str, given: object) -> object:
        """`call`, an expression over the page's functions and `input` (`given`), as `_run_page()`
        reads it back."""
        return _run_page(f"return ({call});", given)


    CARD = {
        "change": "008-reopen-drafts", "id": "008", "slug": "reopen-drafts",
        "title": "008 — Reopen drafts", "tier": 1, "stage": "build", "column": "building",
        "mode": "factory", "artifacts": ["intent.md"], "unfilled": [], "open_questions": 0,
        "undone": [], "checks": 0, "accept": None, "behind": None, "touched_ago": 60, "problems": [],
        "needs": [], "pending": [], "rounds": [], "assumed": [], "cost": None, "progress": None,
        "next": "/sdlc-factory:build 008", "run": None, "gate": None, "stalled": None, "findings": [],
    }  # fmt: skip
    YOURS = {"icon": "flag", "words": "Escalated", "more": 0, "path": "straight", "hover": "Escalated",
             "detail": [], "problems": [], "command": "/sdlc-factory:decide 008"}  # fmt: skip

### Call 15

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_drawer_opens_on_what_nothing_has_taken 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'all' == 'free'
    E
    E         - free
    E         + all
    1 failed in 1.08s

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.html")
    s = p.read_text()
    reps = [
    ("""// The one `status` recommends next is marked, in its text and for assistive tech. A waiting row
    // has no command, so nothing to copy.
    function seedRow(r, next) {""",
    """// The one `status` recommends next is marked, in its text and for assistive tech. A waiting row
    // has no command, so nothing to copy, nor has a taken one, which says what holds it (661).
    function seedRow(r, next) {"""),
    ("""    facts.length ? h("div", { class: "meta" }, facts.map((f) => h("span", {}, f))) : null,
        r.command ? copyable(r.command) : null);""",
    """    facts.length ? h("div", { class: "meta" }, facts.map((f) => h("span", {}, f))) : null,
        r.taken_by ? h("div", { class: "meta held" }, `held by ${r.taken_by}`)
          : r.command ? copyable(r.command) : null);"""),
    ("""// The register's filters (450 R10), by `status`'s two groups: a row's `group`, a nit's `ready`.
    const SEED_FILTERS = [["all", "All"], ["ready", "Ready to build"], ["decide", "Needs a decision"]];
    // The filter the person chose, held across polls.
    let seedFilter = "all";""",
    """// The register's filters (450 R10), by `status`'s two groups: a row's `group`, a nit's `ready`;
    // first, what the Seeds button counts, a row nothing holds (661).
    const SEED_FILTERS = [["free", "Not taken"], ["all", "All"], ["ready", "Ready to build"],
      ["decide", "Needs a decision"]];
    // The filter the person chose, held across polls.
    let seedFilter = "free";"""),
    ("""  const shows = (r, key) => key === "all" || r.group === key;""",
    """  const shows = (r, key) => key === "all" || (key === "free" ? !r.taken_by : r.group === key);"""),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_the_drawer_opens_on_what_nothing_has_taken 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.30s

### Call 17

Command:
    echo cpus=$SDLC_CPUS; uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_board.py tests/test_next_up.py 2>&1 | tail -4; grep -ln "next_up\|_next_themes\|status_all\|\"all\"\]" tests/*.py
Exit: 0
Output:
    cpus=1
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_seeds_view_and_a_seed_card_are_built_from_their_fields
    FAILED tests/test_board.py::test_every_ready_row_has_one_copy_button - Assert...
    2 failed, 717 passed, 87 skipped in 105.13s (0:01:45)
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_bugs.py
    tests/test_factory_seed.py
    tests/test_folder_ignores.py
    tests/test_groom.py
    tests/test_inbox.py
    tests/test_next_up.py
    tests/test_register_github.py
    tests/test_register_move.py
    tests/test_retro_hosts.py
    tests/test_retro.py
    tests/test_sdlc.py
    tests/test_skills.py
    tests/test_stage_lifecycle.py

### Call 18

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_seeds_view_and_a_seed_card_are_built_from_their_fields tests/test_board.py::test_every_ready_row_has_one_copy_button 2>&1 | grep -E "^E |^>|assert" | head -20; sed -n 5743,5790p tests/test_board.py
Exit: 0
Output:
        assert [(n["attrs"]["class"], _text(n)) for n in problem] == [
            ("reg-problem", "the register won't read")
        ]  # fmt: skip
        assert seed["attrs"] == {"class": "card seed", "data-seed": "2026-11-02-1"}
        assert _text(seed) == (
            "2026-11-02-1, 2026-11-05-1seedT2Drafts lose their titlethe spec-writer is running · "
            "1m so far"
        ), _text(seed)


    # ---------------------------------------------------------------- 291 R13: a held card


    @pytest.mark.portable
    def test_a_held_card_names_its_wait_then_the_build(repo) -> None:
        """291 R13: a held card carries `waits_on` and `held`, names its wait then the build while
        the change it waits on is open, the build alone once it has closed, and keeps its column."""
        _worktree(repo, "288-open-one", 1, "build")
        for name, tier, stage in (("008-held-drafts", 1, "plan"), ("009-held-specs", 2, "design")):
            tree = _worktree(repo, name, tier, stage).parents[2]

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    reps = [
    ('''        "[seedsView(input.reg), seedsView({ problem: 'the register won\\\\'t read' }), "''',
     '''        "[(seedFilter = 'all', seedsView(input.reg)), "
            "seedsView({ problem: 'the register won\\\\'t read' }), "'''),
    ('''                       "waiting": [WAITING_ROW]}], "next": SEED_ROWS[0]}  # fmt: skip
        got = _run_cards("seedsView(input)", reg)''',
     '''                       "waiting": [WAITING_ROW]}], "next": SEED_ROWS[0]}  # fmt: skip
        got = _run_cards("(seedFilter = 'all', seedsView(input))", reg)'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_the_seeds_view_and_a_seed_card_are_built_from_their_fields tests/test_board.py::test_every_ready_row_has_one_copy_button tests/test_board.py::test_a_theme_heading_counts_what_the_filter_shows 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed in 0.58s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_next_up.py::test_a_taken_row_says_what_holds_it tests/test_board.py::test_the_drawer_opens_on_what_nothing_has_taken 2>&1 | grep -E "^E   |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'2026-10-01-1': None, '2026-10-03-1': None, '2026-10-04-1': None, '2026-10-05-1': None, ...}
    E       assert {'2026-10-01-...1': None, ...} == {'2026-10-01-...1': None, ...}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Differing items:
    E         {'2026-10-07-1': None} != {'2026-10-07-1': '009-tidy'}
    E         {'2026-10-08-1': None} != {'2026-10-08-1': '010-keep'}
    E         {'2026-10-04-1': None} != {'2026-10-04-1': "seed 2026-10-03-1's draft"}

### Call 21

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_drawer_opens_on_what_nothing_has_taken 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Not taken 4
    E       assert 'Not taken 4' == 'Not taken 2'
    E
    E         - Not taken 2

### Call 22

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_drawer_opens_on_what_nothing_has_taken 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: idea 2026-11-01-1 Reopen drafts57d old/sdlc:intent 2026-11-01-1
    E           assert "held by seed 2026-11-01-1's draft" in 'idea 2026-11-01-1 Reopen drafts57d old/sdlc:intent 2026-11-01-1'
    E            +  where 'idea 2026-11-01-1 Reopen drafts57d old/sdlc:intent 2026-11-01-1' = _text({'tag': 'li', 'attrs': {'class': 'seed-row'}, 'kids': [{'tag': 'span', 'attrs': {'class': 'kind idea'}, 'kids': [{'tag...drafts', {'tag': 'div',
    1 failed in 0.35s

### Call 23

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_drawer_opens_on_what_nothing_has_taken tests/test_next_up.py::test_a_taken_row_says_what_holds_it 2>&1 | tail -1; grep -n "across polls\|seedFilter" tests/test_board.py | head; git diff --stat
Exit: 0
Output:
    2 passed in 0.36s
    5757:        "[(seedFilter = 'all', seedsView(input.reg)), "
    7700:    got = _run_cards("(seedFilter = 'all', seedsView(input))", reg)
    7721:    got = _run_cards("[seedsView(input), (seedFilter = 'ready', seedsView(input)), "
    7722:                     "(seedFilter = 'decide', seedsView(input))]", reg)  # fmt: skip
    7744:    opened, every = _run_cards("[seedsView(input), (seedFilter = 'all', seedsView(input))]", reg)
     scripts/board.html    | 15 +++++++++------
     scripts/sdlc.py       | 25 ++++++++++++++++---------
     tests/test_board.py   | 41 +++++++++++++++++++++++++++++++++++++++--
     tests/test_next_up.py | 36 ++++++++++++++++++++++++++++++++++++
     4 files changed, 100 insertions(+), 17 deletions(-)

### Call 24

Command:
    grep -n "seedFilter\|function paintSeeds\|paintSeeds()" scripts/board.html
Exit: 0
Output:
    1327:let seedFilter = "free";
    1338:      "aria-pressed": String(seedFilter === key) },
    1345:  const groups = reg.groups.map((g) => ({ ...g, shown: g.items.filter((r) => shows(r, seedFilter)) }))
    1356:  if (seedFilter === "all" && waiting.length) {
    1714:  if (open && open.seeds) paintSeeds();
    1990:  paintSeeds();
    1995:function paintSeeds() {
    2083:    seedFilter = filter.dataset.filter;
    2084:    paintSeeds();
    2085:    const back = $("d-doc").querySelector(`[data-filter="${CSS.escape(seedFilter)}"]`);

### Call 25

Command:
    grep -n "data-filter\|openSeeds\|paintSeeds\|d-doc" tests/test_board.py | head -20; sed -n 1985,2000p scripts/board.html
Exit: 0
Output:
    5724:        at: document.activeElement.id, view: copyOf($("d-doc")),
    7271:        head: $("drawer").querySelector(".d-head").textContent, doc: copyOf($("d-doc")),
    7745:    pills = [n for n in _nodes(opened, "button") if "data-filter" in n["attrs"]]
    7746:    assert [p["attrs"]["data-filter"] for p in pills][0] == "free"
      $("d-yours").replaceChildren();
      $("d-title").textContent = "The register";
      $("d-links").replaceChildren("");
      $("d-files").hidden = true;
      $("d-raw").hidden = true;
      paintSeeds();
      $("scrim").hidden = $("drawer").hidden = false;
      $("d-close").focus();
    }

    function paintSeeds() {
      $("d-doc").replaceChildren(h("div", { class: "seeds-view" }, seedsView(shown.register)));
    }

    // A landed change's open deploy, in the drawer (463 R13): no file list and no Raw toggle, only
    // its view, from `/state.json`'s `deploys`, repainted as they change.

### Call 26

Command:
    sed -n 5700,5740p tests/test_board.py; sed -n 1975,1985p scripts/board.html; sed -n 1705,1716p scripts/board.html
Exit: 0
Output:
    function openSeeds() {
      if (!shown || !shown.register) return;
      open = { seeds: true, change: null, files: [] };
      asking++;
      $("drawer").classList.add("left");
      $("d-meta").replaceChildren();
      $("d-row").replaceChildren();
      $("d-yours").replaceChildren();
      const totals = `${openCount} open`;
      if ($("totals").textContent !== totals) $("totals").textContent = totals;
      // A seed card's elapsed time, from `since` and the state's `at`, as the step track's is.
      const drafts = (st.seed_drafts || []).map((d) => ({ ...d,
        elapsed: d.since === null || d.since === undefined ? null : Math.max(Math.round(st.at - d.since), 0) }));
      const deploys = st.deploys || [];
      const key = JSON.stringify([st.changes, drafts, reg, deploys], shownAs);
      if (key === last) return;
      last = key;
      if (open && open.seeds) paintSeeds();
      if (open && open.deploy) paintDeploy();
      // The card that has focus gets it back once the cards are new nodes, as does its chevron.

### Call 27

Command:
    grep -n "^def _reg\b" -A12 tests/test_board.py; grep -n "querySelector\b\|querySelector(" tests/test_board.py | head -5; grep -n "CSS" tests/test_board.py | head -3
Exit: 0
Stages: 0 0
Output:
    6393-    """The register's part of the state, with one ready seed, its next."""
    6394-    group = {"theme": "drafts", "items": [SEED_ROWS[0]], "command": None, "waiting": []}
    6395-    return {"count": 1, "groups": [group], "next": SEED_ROWS[0]}
    6396-
    6397-
    6398-def _classed(tree, cls: str) -> list[dict]:
    6399-    return [n for n in _nodes(tree) if cls in n["attrs"].get("class", "").split()]
    6400-
    6401-
    6402-def _shown_cards(tree) -> list[str]:
    6403-    """The change each card in `tree` names, in order: a change's own or its deploy's."""
    6404-    cards = [n["attrs"] for n in _nodes(tree, "button") if "card" in n["attrs"]["class"].split()]
    1651:      const card = () => $("board").querySelector(".card");
    2678:      $("board").querySelector("details.fold").open = true;
    2680:        const was = $("board").querySelector(selector);
    2685:                $("board").querySelector("details.fold").open];
    2689:        $("board").querySelector(selector).focus();
    1580:    """099 (2026-11-17-24): no CSS `order` sets a look the DOM doesn't follow. The DOM's order is
    2580:    """457 R9: the CSS of the lines a card no longer draws (`needs you:`, stalled, `next:`, the
    2765:    """2026-11-17-52: the column head is two rows, CSS alone, at every width: the heading and its

### Call 28

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_filter_picked_holds_across_polls_and_reopens 2>&1 | grep -E "^E   |passed|failed|Error" | head -6
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.51s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_filter_picked_holds_across_polls_and_reopens 2>&1 | grep -E "^E   |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['free', 'free', 'free'] == ['free', 'ready', 'ready']
    E
    E         At index 1 diff: 'free' != 'ready'

### Call 30

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_filter_picked_holds_across_polls_and_reopens tests/test_board.py::test_the_drawer_opens_on_what_nothing_has_taken tests/test_next_up.py::test_a_taken_row_says_what_holds_it 2>&1 | tail -1; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -1; git grep -n "Ready to build\|Needs a decision" -- README.md docs/ plugins/factory/README.md | head; git grep -n "taken_ids\|startable" -- docs README.md | head
Exit: 0
Stages: 0 0
Output:
    3 passed in 0.40s
    All checks passed!
    234 files already formatted
    docs/REFERENCE.md:1282:under *Needs a decision* that have no `Priority:` line, with their milestone, cost, value and age,
    docs/REFERENCE.md:1566:**Ready to build**, what a person or a review already weighed, and the last two **Needs a
    docs/REFERENCE.md:1909:`Ready to build` and `Needs a decision`, each with its count, show the seeds of that group, a nit
    docs/REFERENCE.md:1907:`next_up.startable`, while the themes `/sdlc:status` prints still list every open seed), and a click on it opens the register in a

### Call 31

Command:
    sed -n 1900,1918p docs/REFERENCE.md; git grep -n "seedsView\|filters" -- scripts/board.py | head -5
Exit: 0
Stages: 1 0
Output:
    under way, the changes it opened, built, landed and parked, and its calls waiting for review,
    linked to the run's `escalations.md`. It is read from autopilot's state and run lock in the git
    common dir, opened read-only and never created, the lock tried only when the state exists. Once
    the run ends, the band says when and why, with a link to its `summary.md`, for a day; a run whose
    loop died says it was interrupted. A card autopilot opened carries an `autopilot` mark. The
    header's Seeds button counts the seeds you could start now (each ready idea and bug, and each
    open nit, that no change holds, whether open or shipped and not yet closed: `status --json`'s
    `next_up.startable`, while the themes `/sdlc:status` prints still list every open seed), and a click on it opens the register in a
    drawer from the left as `status --all` ranks and groups it, never ranked again. Its filters, `All`,
    `Ready to build` and `Needs a decision`, each with its count, show the seeds of that group, a nit
    counted ready; the one `status` recommends next is named at the top, its command with a copy
    button. Under them come each theme's seeds, the theme's heading counting those the filter shows,
    each seed led by its kind (`bug · high`, `idea`, `nit`, each in its own tint), then its id, cost,
    priority, age, `Issue:` and `After:` lines and the command that starts it with a copy button, the
    one recommended marked, and the command that takes a theme as one change; under `All`, a
    `Waiting` section lists the seeds still waiting on another, with no copy button. A seed group `/sdlc-factory:build <register id>` is drafting before
    any change exists (its folder under `.sdlc/reports/seeds/`) is a card of its own in Designing, by
    its ids and title, saying whether it is drafting its intent, its spec-writer is running (and for
    how long, until the agent's 3-hour timeout), its draft waits for your yes, or a Tier 2 has no

### Call 32

Command:
    git grep -n "All, Ready\|three filters\|SEED_FILTERS" -- docs README.md plugins scripts/board.py | head; grep -n "groups.*all\|drawer still lists" scripts/board.py | head -3
Exit: 0
Stages: 0 0
Output:
    324:    waiting seed), `groups` its `all`, in order, each nit row given the `ready` group, so the
    325:    drawer still lists every open entry, and `next` its first item, or None. A register that won't

### Call 33

Command:
    grep -n "taken_ids\|Callable" scripts/sdlc.py | sed -n 1,12p; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -1
Exit: 1
Stages: 1
Output:
    68:from collections.abc import Callable, Iterable, Iterator
    7755:def held_entries(text: str, verb: Callable[[int, str], None] | None = None) -> dict:
    12607:    retired: Callable[[], list[dict]] | None = None,
    12865:    taken_ids = set(holds)
    12868:    startable = sum(1 for e in [*every, *nits] if e["id"] not in taken_ids)
    12925:            cheap = [n for n in nits if n["cost"] == "S" and n["id"] not in taken_ids]
    13015:    command: Callable[[list[dict]], str],
    13016:    nits_command: Callable[[str], str],
    E501 Line too long (119 > 100)
       --> scripts/board.py:326:101
        |
    324 |     waiting seed), `groups` its `all`, in order, each nit row given the `ready` group, so the
    325 |     drawer still lists every open entry, each row's `taken_by` saying what holds it, so its Not
    326 |     taken filter lists exactly the rows `count` counts (661), and `next` its first item, or None. A register that won't
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^
    327 |     read is a `problem`, never a 500."""
    328 |     try:
        |

    Found 1 error.

### Call 34

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    234 files already formatted

### Call 35

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 661 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 12.602 tests/test_retro_hosts.py
    remote-gate-time 15.381 tests/test_round_gate.py
    remote-gate-time 0.195 tests/test_session_temp.py
    remote-gate-time 23.507 tests/test_skills.py
    remote-gate-time 0.278 tests/test_spawn_git.py
    remote-gate-time 3.373 tests/test_suite_shape.py
    remote-gate-time 4.670 tests/test_supervisor.py
    remote-gate-time 11.868 tests/test_surface.py
    remote-gate-time 2.614 tests/test_update.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_sdlc.py::test_next_up_rows_carry_their_entry_lines - AssertionError: assert {'rule': 'pri...10-02-1', ...} == {'rule': 'pri...10-02-1', ...}
    FAILED tests/test_board_browser.py::test_the_register_count_opens_the_seeds_view - assert 'After: "Reopen saved drafts"' in 'Not taken 3\nAll 3\nReady to build 2\nNeeds a decision 1\n\nNext up, as status ranks it: 2026-11-02-1 Drafts lose t
    Remote gate red (red at gate (4): pytest, gate (1): pytest): run 52267335857
    661-register-shows-what-is-free: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $117 would carry it there

### Call 36

Command:
    grep -n "def test_next_up_rows_carry_their_entry_lines" -A30 tests/test_sdlc.py | grep -n "assert\|==" ; grep -n "def test_the_register_count_opens_the_seeds_view" -A40 tests/test_board_browser.py | grep -n "Waiting\|After\|click\|filter" 
Exit: 0
Stages: 0 0
Output:
    20:3665-    bug = next(i for i in found["items"] if i["id"] == "2026-10-02-1")
    21:3666-    assert bug["severity"] == "high" and bug["priority"] == "high"
    22:3667-    assert bug["issues"] == [12] and bug["after"] == ["Reopen drafts"]
    24:3669-    assert next(r for r in rows if r["id"] == "2026-10-02-1") == bug
    25:3670-    nit = next(r for r in rows if r["id"] == "2026-10-03-1")
    26:3671-    assert nit["cost"] == "S" and nit["issues"] == [] and nit["after"] == []
    21:363-    count.click()
    29:371-    assert 'After: "Reopen saved drafts"' in page.locator("#d-doc").inner_text()

### Call 37

Command:
    sed -n 3660,3672p tests/test_sdlc.py; sed -n 340,380p tests/test_board_browser.py
Exit: 0
Output:
        seed = page.locator('section.designing .card.seed[data-seed="2026-11-20-1"]')
        assert seed.locator(".state").inner_text().startswith("the spec-writer is running")
        assert seed.locator(".title").inner_text() == "Folders for drafts"

        count.click()
        assert page.evaluate("() => document.activeElement.id") == "d-close"
        assert page.evaluate("() => document.getElementById('d-files').hidden")
        marked = page.locator(".seed-row.next-up")
        assert marked.count() == 1 and marked.get_attribute("aria-current") == "true"
        # 455 R25: the row leads with its kind, a bug's severity beside it.
        assert "2026-11-02-1" in marked.inner_text() and "bug · high" in marked.inner_text()
        assert "Drafts lose their title on save" in page.locator("#d-doc p").first.inner_text()
        assert 'After: "Reopen saved drafts"' in page.locator("#d-doc").inner_text()

        for _ in range(page.evaluate(FOCUSABLE) + 1):
            page.keyboard.press("Tab")
            assert page.evaluate(IN_DRAWER)
        page.keyboard.press("Escape")
        assert page.evaluate("() => document.getElementById('drawer').hidden")
        assert page.evaluate("() => document.activeElement.id") == "seeds"

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_sdlc.py"); s = p.read_text()
    a = '    assert next(r for r in rows if r["id"] == "2026-10-02-1") == bug\n'
    b = '    assert next(r for r in rows if r["id"] == "2026-10-02-1") == {**bug, "taken_by": None}\n'
    assert s.count(a) == 1; p.write_text(s.replace(a, b))
    p = Path("tests/test_board_browser.py"); s = p.read_text()
    a = '''    assert "Drafts lose their title on save" in page.locator("#d-doc p").first.inner_text()
        assert 'After: "Reopen saved drafts"' in page.locator("#d-doc").inner_text()
    '''
    b = '''    assert "Drafts lose their title on save" in page.locator("#d-doc p").first.inner_text()
        # 661: it opens on Not taken, counted as the button is; a waiting seed shows under All.
        assert page.locator('#d-doc [aria-pressed="true"]').inner_text() == "Not taken 3"
        page.locator('#d-doc [data-filter="all"]').click()
        assert 'After: "Reopen saved drafts"' in page.locator("#d-doc").inner_text()
    '''
    assert s.count(a) == 1; p.write_text(s.replace(a, b))
    EOF
    uv run --group dev pytest -q tests/test_sdlc.py::test_next_up_rows_carry_their_entry_lines tests/test_board_browser.py::test_the_register_count_opens_the_seeds_view 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ..                                                                       [100%]
    2 passed in 4.68s

### Call 39

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 661 2>&1 | grep -v "remote-gate-time" | tail -10
Exit: 0
Stages: 0 0 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    661-register-shows-what-is-free: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-29, before the month resets on 2027-01-01: raising it by $117 would carry it there

### Call 40

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 661 2>&1 | grep -v "remote-gate-time" | grep -iE "passed|green|already|red" | head -5; git status --short
Exit: 75
Output:
    661-register-shows-what-is-free: the machine's slots stayed short for 300.9s, so the command didn't run

