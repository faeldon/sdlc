# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: eb0ffddc-0265-4c13-bfd5-6cd65eb733ae
Task: build

### Call 1

Command:
    ls .sdlc/work/675-seed-filters-say-where-each-seed-is/ && cat .sdlc/work/675-seed-filters-say-where-each-seed-is/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Computing the count in `board.py` or in the page.** That would put the rule in two places, which is how today's mismatch between the button and `status` began.
    - **Keeping a draft-held seed under Not started until its change opens.** The intent's Outcome defines Not started as "no seed draft and no open change holds" the entry, and a draft already offers no command for it (306, 661).
    - **Keeping the `Waiting` section under All, or adding a fourth `Waiting` filter.** Not started has to show waiting rows, so a separate section would list them twice. A fourth filter would bring back the overlap this change removes.
    - **Making `■ Next up: N` the not-started count.** That header counts the ranked lines printed under it, and the lines include rows a draft holds. Giving it another number would make the header and the list disagree. The new line carries th

    ## Verification

    - `./check.sh`: ruff, the format check, `pytest --static`, the suite and `claude plugin validate --strict` all pass. The healthy end is the plugin validate's success line and a pytest summary with no failures or errors.
    - `uv run --group dev pytest -q tests/test_next_up.py tests/test_board.py tests/test_sdlc.py -k "not_started or in_progress or waiting or register or drawer or filter or startable or shipped or dropped"`: all pass, and the tests R4 names pa
    - `uv run --group dev pytest -q -m browser tests/test_board_browser.py`: the drawer's filters, the count and the reopen pass in Chromium.
    - `factory.py accept` on the change's `checks.md`: `## The docs name the new filters and count` exits 0.
    - **The person's:**
      - Open the board on this repo. The Seeds button's number equals `sdlc.py status`'s `Not started` number, and `status --json`'s `next_up.not_started`. With the register as it stood on 2026-12-29 (one waiting seed, the rest held), it reads
      - `sdlc.py status --all` names each waiting seed and what it waits on.
      - Ship's ui and ux passes on the drawer, for the three pills, the `unranked` tag, a waiting row and a held row.

    ?? .sdlc/work/675-seed-filters-say-where-each-seed-is/
    48655077 Close 671-sdlc-commands-read-git-once
    f04dd964 One sdlc.py command asks git each question once
    175419ad File 2026-12-29-11

### Call 2

Command:
    ls -R .sdlc/work/675-seed-filters-say-where-each-seed-is/build .sdlc/work/675-seed-filters-say-where-each-seed-is/runs | head; grep -n "def next_up\|def _next_themes\|def _groom_unranked\|startable" scripts/sdlc.py | head -50
Exit: 0
Stages: 0 0
Output:
    .sdlc/work/675-seed-filters-say-where-each-seed-is/build:
    base-shots.md

    .sdlc/work/675-seed-filters-say-where-each-seed-is/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    12926:def next_up(home: Path, cfg: dict, holding: list[dict], today: date, reading=_UNREAD) -> dict:
    12995:    startable = sum(1 for e in [*every, *nits] if e["id"] not in taken_ids)
    13106:            "startable": startable}  # fmt: skip
    13137:def _next_themes(
    13566:def _groom_unranked(home: Path, cfg: dict, entries: list[dict], today: date) -> dict:
    17841:                                      "seeds": found["seeds"], "startable": found["startable"]},

### Call 3

Command:
    grep -n "waiting on earlier\|Next up\|being built\|Ready to build\|Needs a decision" scripts/sdlc.py | head -40; wc -l tests/test_next_up.py tests/test_board.py tests/test_board_browser.py scripts/board.html scripts/board.py
Exit: 0
Output:
    12884:    """The command that starts a change from `rows` (Next up's seed rows, each with its `id`,
    13567:    """`unranked`: each seed `next_up()` puts under *Needs a decision* (its `decide` group) with no
    13988:    `Reason <id>:` body line; an entry being built, or a nit an open change takes in
    14215:            refusals.append(f"{k} is being built{f' by {by}' if by else ''}: a groom leaves it")
    14315:                f"{k} is being built{f' by {by}' if by else ''}: its change's close removes it, "
    14651:    # Where an issue can go: each change still being built, with its intent's path, in its own
    17631:        print(f"\n■ Next up: {len(nxt['items'])}")
    17652:            print(f"    Ready to build: {len(ready)}")
    17655:            print(f"    Needs a decision: {len(decide)}" + (f" ({low} low)" if low else ""))
    17672:            print(f"    {nxt['waiting']} waiting on earlier seeds")
    17674:            print(f"    {len(nxt['building'])} being built")
    17808:    arg("--all", action="store_true", help="every candidate in Next up, grouped by theme"),
    17812:        help="Next up's ranked items, each seed's standing and the open instructions as JSON",
    18001:    # As Next up holds its seed: a fix that has shipped is being built until close retires it.
        1273 tests/test_next_up.py
        8807 tests/test_board.py
         888 tests/test_board_browser.py
        2137 scripts/board.html
        1848 scripts/board.py
       14953 total

### Call 4

Command:
    sed -n 17830,17850p scripts/sdlc.py; grep -n "^def \|startable\|taken_by\|waiting" tests/test_next_up.py | head -120
Exit: 0
Stages: 0 0
Output:
    1126:    assert _next(root, dropped)["waiting"] == 1
    1136:def test_an_opened_and_held_seed_is_building_not_waiting(tmp_path: Path) -> None:
    1138:    the waiting count, so never both a waiting seed and a held change."""
    1150:    assert nxt["items"] == [] and nxt["waiting"] == 0
    1153:def test_status_json_carries_each_seeds_standing(tmp_path: Path, capsys, monkeypatch) -> None:
    1173:    assert set(data) == {"items", "warnings", "seeds", "startable"}
    1176:    assert data["startable"] == 2, data["startable"]
    1188:def test_startable_leaves_out_taken_and_waiting_seeds(tmp_path: Path) -> None:
    1189:    """455 R1: `startable` counts the ready ideas and bugs and the open nits of any cost, less
    1191:    or `_nit_claims()`), and never a waiting seed; the themes' counts are unchanged."""
    1205:    assert before["startable"] == 7, before["startable"]
    1218:    assert after["startable"] == 4, after["startable"]
    1224:def test_a_taken_row_says_what_holds_it(tmp_path: Path) -> None:
    1225:    """661: each row of `all` carries `taken_by`, read from `taken_ids`: the change a nit is taken
    1227:    draft holds, None for a free row; the free rows are exactly the ones `startable` counts."""
    1247:    held = {r["id"]: r["taken_by"] for g in found["all"] for r in g["items"]}
    1256:    assert found["startable"] == sum(1 for v in held.values() if v is None) == 2
    1260:def test_a_waiting_bug_carries_its_severity(tmp_path: Path) -> None:
    1261:    """455 R26: a waiting row carries `severity`, a bug's `Severity:` line, else None, as a ready
    1272:    severity = {w["title"]: w["severity"] for w in group["waiting"]}

### Call 5

Command:
    grep -n "def register\|startable\|not_started\|\"count\"" scripts/board.py | head; grep -n "SEED_FILTERS\|seedFilter\|seedsView\|seedRow\|seed-waiting\|startable\|Not taken\|not-taken\|function shows\|reg.count\|seeds not\|nothing is free\|nothing free\|Ready to build\|Needs a decision" scripts/board.html | head -60
Exit: 0
Stages: 0 0
Output:
    357:        "count": found["startable"],
    1305:function seedRow(r, next) {
    1324:const SEED_FILTERS = [["free", "Not taken"], ["all", "All"], ["ready", "Ready to build"],
    1325:  ["decide", "Needs a decision"]];
    1327:let seedFilter = "free";
    1332:function seedsView(reg) {
    1337:    SEED_FILTERS.map(([key, label]) => h("button", { type: "button", class: "pill-btn", "data-filter": key,
    1338:      "aria-pressed": String(seedFilter === key) },
    1345:  const groups = reg.groups.map((g) => ({ ...g, shown: g.items.filter((r) => shows(r, seedFilter)) }))
    1349:    out.push(h("p", { class: "empty" }, seedFilter === "free" && anyOpen
    1350:      ? "nothing free to start: All shows what holds each open seed" : "no open seeds"));
    1356:      h("ul", {}, g.shown.map((r) => seedRow(r, next))),
    1360:  if (seedFilter === "all" && waiting.length) {
    1361:    out.push(h("section", { class: "seed-waiting" }, h("h4", {}, "Waiting"),
    1362:      h("ul", {}, waiting.map((r) => seedRow(r, null)))));
    1702:  const count = !reg ? "" : reg.problem ? "register: can't read" : plural(reg.count, "open seed");
    1706:      reg && !reg.problem ? reg.count : "!"));
    2002:  $("d-doc").replaceChildren(h("div", { class: "seeds-view" }, seedsView(shown.register)));
    2089:    seedFilter = filter.dataset.filter;
    2091:    const back = $("d-doc").querySelector(`[data-filter="${CSS.escape(seedFilter)}"]`);

### Call 6

Command:
    sed -n 320,375p scripts/board.py; sed -n 1270,1375p scripts/board.html; sed -n 1690,1712p scripts/board.html; sed -n 1990,2010p scripts/board.html; sed -n 2075,2100p scripts/board.html
Exit: 0
Output:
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
    // A copy button anywhere in the drawer, the register's view or a change's Yours section (457

### Call 7

Command:
    grep -n "def test_.*\(drawer\|register\|seed\|filter\|not_taken\|waiting\)" tests/test_board.py tests/test_board_browser.py; ls tests/fixtures/board/
Exit: 0
Output:
    tests/test_board.py:7379:def test_closing_a_deploys_drawer_returns_to_its_card() -> None:
    tests/test_board.py:7615:def test_the_drawer_shows_a_rounds_table() -> None:
    tests/test_board.py:7787:def test_a_seed_row_leads_with_its_kind() -> None:
    tests/test_board.py:7825:def test_a_theme_heading_counts_what_the_filter_shows() -> None:
    tests/test_board.py:7838:def test_the_drawer_opens_on_what_nothing_has_taken(repo, monkeypatch) -> None:
    tests/test_board.py:7874:def test_not_taken_says_nothing_is_free_when_every_seed_is_held() -> None:
    tests/test_board.py:7888:def test_the_filter_picked_holds_across_polls_and_reopens() -> None:
    tests/test_board.py:8309:def test_the_drawer_head_follows_the_card() -> None:
    tests/test_board.py:8338:def test_the_drawer_links_its_github_issue() -> None:
    tests/test_board.py:8354:def test_the_drawer_links_a_waiting_change_s_pull_request() -> None:
    tests/test_board_browser.py:167:def test_the_drawer_holds_focus_and_returns_it_to_its_card(board_url, chromium) -> None:
    tests/test_board_browser.py:343:def test_the_register_count_opens_the_seeds_view(board_url, chromium) -> None:
    tests/test_board_browser.py:651:def test_the_seeds_drawer_filters_from_the_left(board_url, chromium) -> None:
    tests/test_board_browser.py:722:def test_the_next_seeds_copy_says_copied(board_url, chromium) -> None:
    tests/test_board_browser.py:732:def test_the_next_seeds_copy_says_when_it_failed(board_url, chromium) -> None:
    tests/test_board_browser.py:741:def test_the_row_opens_the_drawer_at_yours(board_url, chromium) -> None:
    tests/test_board_browser.py:797:def test_the_change_drawer_groups_its_files(board_url, chromium) -> None:
    build.sh
    changes
    serve.sh

### Call 8

Command:
    sed -n 5480,5600p tests/test_board.py; sed -n 6380,6410p tests/test_board.py
Exit: 0
Output:
               "Paths: `scripts/drafts.py`\nCost: S\nValue: low\nRaised by: 003-draft-export "
               "(correctness)\n")  # fmt: skip
        found: list[dict] = []
        real = sdlc.next_up

        def keep(*a, **k):
            found.append(real(*a, **k))
            return found[-1]

        monkeypatch.setattr(sdlc, "next_up", keep)
        reg = board.state(repo)["register"]
        [got] = found
        rows = [r for g in reg["groups"] for r in g["items"]]
        theirs = [r for g in got["all"] for r in g["items"]]
        assert [r["id"] for r in rows] == [r["id"] for r in theirs], "next_up()'s order"
        nits = [r for r in rows if r["kind"] == "nit"]
        assert nits and all(r["group"] == "ready" for r in nits), nits
        for mine, row in zip(rows, theirs, strict=True):
            assert mine == {**row, **({"group": "ready"} if row["kind"] == "nit" else {})}, mine
        assert all("group" not in r for r in theirs if r["kind"] == "nit"), "its own rows untouched"

### Call 9

Command:
    sed -n 7700,7960p tests/test_board.py
Exit: 0
Output:
    # ---------------------------------------------------------------- answers the build doesn't follow


    def _vouch(repo: Path, folder: Path, rel: str, text: str) -> None:
        """Record `rel` written in change `folder`, vouched in the records ledger as the script does."""
        records = sdlc.run_records
        _write(folder / rel, text)
        with (repo / ".git" / records.RECORDS_LEDGER).open("a", encoding="utf-8", newline="\n") as f:
            f.write(records.ledger_line(folder.name, rel, text))


    def _unbuilt_ready(repo: Path, name: str) -> Path:
        """A READY at `test` whose reviewer's default the person answered otherwise at decide."""
        folder = _worktree(repo, name, 2, "test", commit=["src/ready.py"], factory=True)
        _write(folder / "build" / "round-1.md", "Built.\n\n## Evidence\n\n$ ./check.sh\nexit: 0\n")
        _write(folder / "reviews" / "round-1" / "code.md", "VERDICT: PASS\n")
        _write(folder / "decision.md", "DECISION: READY\n\nIt does what the spec says.\n")
        _write(folder / "decisions.md", "# Decisions\n\n"
               "- [x] D1 (code round 1, default): page at 50 → decided: 100\n")  # fmt: skip
        return folder

### Call 10

Command:
    sed -n 335,380p tests/test_board_browser.py; sed -n 645,725p tests/test_board_browser.py; grep -n "def _reg\b\|def _reg(" -A25 tests/test_board.py | head -40; grep -n "^REGISTER" -A60 tests/test_board.py | head -70
Exit: 0
Stages: 0 0
Output:
    5489-
    5490-def _register(root: Path) -> None:
    5491-    _write(root / ".sdlc" / "work" / "inbox.md", REGISTER)
    5492-
    5493-
    5494-def _status_next(root: Path) -> dict:
    5495-    a = sdlc.analyze(root)
    5496-    cfg = sdlc.load_config(root)[0]
    5497-    return sdlc.next_up(root, cfg, a["holding"], date.fromisoformat(a["today"]))
    5498-
    5499-
    5500-@pytest.mark.portable
    5501-def test_the_register_is_status_s_ranking(repo, monkeypatch) -> None:
    5502-    """287 R1, R3, 455 R2: the board's register is `next_up()`'s, as `status` calls it: its count
    5503-    `startable`, fewer than the themes' counts summed, its groups `all` in order, its next the
    5504-    first item; a waiting seed shows only under its theme's `waiting`, with what it waits on."""
    5505-    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
    5506-    _register(repo)
    5507-    reg = board.state(repo)["register"]
    5508-    found = _status_next(repo)

### Call 11

Command:
    grep -n "^def inbox_entries\|^ENTRY_RE\|^ENTRY_HEAD\|^INBOX_HEAD\|^def is_building\|^def _nit_claims\|^def nit_entries" scripts/sdlc.py; grep -n "def inbox_entries" -A40 scripts/sdlc.py | grep -n "re\.\|match" | head; grep -n "^HEADING_RE\|^ENTRY_HEADING\|_HEAD_RE = " scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    221:ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2})-(\d+)\]\s*\[([^\]]+)\]\s*(.+)$")
    2564:def inbox_entries(root: Path) -> list[dict]:
    2679:def nit_entries(root: Path) -> tuple[list[dict], list[str]]:
    2757:def is_building(idea: dict) -> bool:
    14163:def _nit_claims(home: Path, ids: list[str], listed=_UNREAD) -> dict[str, str]:
    19:2582-        if FENCE_RE.match(line):
    30:2593-        elif current is not None and (body := BODY_RE.match(line.strip())):
    9762:HEADING_RE = re.compile(r"^(#{1,6}) ")

### Call 12

Command:
    sed -n 2564,2640p scripts/sdlc.py; sed -n 2757,2765p scripts/sdlc.py
Exit: 0
Output:
    def ref_matches(ref: str, entry: dict) -> bool:
        """Whether a reference names this entry: an id its id, a title its title."""
        kind, value = entry_ref(ref)
        if kind == "id":
            return entry.get("id") == value
        return _seed_title(entry["title"]) == value


    def same_ref(a: str, b: str) -> bool:
        """Whether two references name the same thing as written: id to id, title to title."""
        return entry_ref(a) == entry_ref(b)
    def is_building(idea: dict) -> bool:
        """The idea is tagged `[building]`, which older versions of intent wrote and nothing writes
        now: read for good, alongside the open changes' claims (`_open_claims()`)."""
        return "building" in idea["status"].lower()


    def is_nit(entry: dict) -> bool:
        """A finding ship approved unfixed, `[nit]`: put forward by theme, never as a seed."""
        return entry["status"].strip().lower() == "nit"

### Call 13

Command:
    grep -n '"id": None\|id=None\|\["id"\] = None' scripts/register_github.py scripts/register_file.py scripts/sdlc.py | head; grep -n "def read\b\|def read(" scripts/register_github.py scripts/register_file.py; cat .sdlc/work/675-seed-filters-say-where-each-seed-is/runs/spec-questions.md | head -60
Exit: 0
Stages: 0 0
Output:
    - **Whether `startable` stays:** it stays, unchanged. Nothing in `plugins/` reads it, but `status --json` documents it. Dropping it would remove a documented key for no gain, so the spec keeps it and adds `not_started` and `in_progress` nex
    - **What the tag is called:** `unranked`, with the same rule groom's `unranked` already uses (a `decide` row with no `Priority:` line, `_groom_unranked()`), so the word means one thing in both places. One consequence: a `priority low` row i
    - **Whether the `Waiting` section stays:** it goes. Waiting rows sit in their theme's group, because Not started has to show them.

    **Left for you:**
    - **`■ Next up: N` keeps counting the ranked lines under it**, which can include rows a draft holds. So that header and the new `Not started` count can differ by the draft-held rows. The spec keeps the header as it is (see *Alternatives rej
    - **Entries with no id:** R2 makes them rows of `status --all` and the drawer, where today they show only in the top ten. That changes `--all` a little for a register still holding pre-id entries. Without it, the count and the drawer could

    **Design notes accounted for:**
    - **The count covers every seed not started:** R1, R6.
    - **The present filters confuse:** R7.
    - **Three filters on one question:** R7–R9.
    - **Ranking is a tag:** R10.
    - **A draft takes a seed out of the count:** R1, resolved above.
    - **`status` changes with the board:** partly taken. The count is R14 and `--all`'s waiting seeds are R15. Renaming its groups is not taken, as above, and is under *Alternatives rejected*. The intent leaves that question open rather than de
    - **The notes' line numbers:** not used. `scripts/sdlc.py` moved while I read it, so the spec names functions only.

    **Nits:** the prompt offered none and the intent names none, so none are taken in and the spec has no `Nits taken in:` line.

    **Unread:** none. The notes name no image or file outside the repo.

### Call 14

Command:
    grep -rn "_next_themes\|\[\"all\"\]\|\.get(\"all\")\|\[\"waiting\"\]" scripts/ plugins/factory/scripts/ | grep -v "^scripts/sdlc.py:1317\|a.get(\"all\")" | head -30; grep -n "^NO_THEME" scripts/sdlc.py
Exit: 0
Output:
    scripts/board.py:354:        for g in found["all"]
    scripts/sdlc.py:13070:    themes, grouped = _next_themes(
    scripts/sdlc.py:13137:def _next_themes(
    scripts/sdlc.py:17640:            for group in nxt["all"]:
    scripts/sdlc.py:17671:        if nxt["waiting"]:
    scripts/sdlc.py:17982:    a["all"] = getattr(args, "all", False)
    scripts/retro.py:7142:    w, a = hosts["window"], hosts["all"]
    12836:NO_THEME = "(no theme)"

### Call 15

Command:
    cat >> tests/test_next_up.py <<'EOF'


    # ---------------------------------------------------------------- 675: where each seed has got to


    def _free_and_held(found: dict) -> dict:
        """Each row of `all`, by its id (or its title, with none), to its `taken_by` and `waits_on`."""
        rows = [r for g in found["all"] for r in [*g["items"], *g["waiting"], *g.get("held", [])]]
        by = {r["id"] or r["title"]: (r["taken_by"], r.get("waits_on")) for r in rows}
        assert len(by) == len(rows), "an entry listed twice"
        return by


    @pytest.mark.portable
    def test_not_started_counts_waiting_seeds_and_leaves_out_held_ones(tmp_path: Path) -> None:
        """675 R1: `not_started` counts every open entry no seed draft and no holding change holds, a
        waiting seed included: 455's register, 8 before the draft and the two changes, 5 after."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
            _entry("2026-10-02", "Saving twice", "bug", "Theme: drafts", "Severity: high"),
            _entry("2026-10-03", "Sync drafts", "idea", "Theme: drafts"),
            _after("2026-10-04", "Merge drafts", "Share drafts"),
            _nit("005-1", "drafts", "2026-10-05"),
            _nit("006-1", "drafts", "2026-10-06", cost="M"),
            _nit("007-1", "drafts", "2026-10-07"),
            _nit("008-1", "drafts", "2026-10-08"),
        )
        assert _next(root)["not_started"] == 8, _next(root)["not_started"]
        _draft(root, "2026-10-03-1")
        _write(
            root,
            ".sdlc/work/009-tidy/intent.md",
            "---\nid: 009\nslug: tidy\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
            "updated: 2026-10-20\n---\n\n# 009 — tidy\n\n## Approach\n\n"
            "Nits taken in: 2026-10-07-1.\n",
        )
        after = _next(root, [{"id": "010", "slug": "keep", "fixes": ["2026-10-08-1"]}])
        assert after["not_started"] == 5, after["not_started"]
        free = sorted(k for k, (by, _) in _free_and_held(after).items() if by is None)
        assert free == ["2026-10-01-1", "2026-10-02-1", "2026-10-04-1", "2026-10-05-1",
                        "2026-10-06-1"], free  # fmt: skip


    @pytest.mark.portable
    def test_every_open_entry_is_not_started_or_in_progress(tmp_path: Path, monkeypatch) -> None:
        """675 R2, R3: every open entry is one row of `all`, free (`taken_by` None) or held (what
        holds it), and `not_started + in_progress` is the number of rows; a waiting row says what it
        waits on, an idea a change holds is a `held` row naming the change, and a theme only held
        entries carry gets a group after the ones `themes` orders."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
            _entry("2026-10-02", "Merge drafts", "idea", "Theme: drafts",
                   'After: "Share drafts", "Loose idea"'),
            _entry("2026-10-03", "Split drafts", "idea", "Theme: drafts", 'After: "Share drafts"'),
            _entry("2026-10-04", "Sync drafts", "idea", "Theme: drafts"),
            _entry("2026-10-05", "Keep drafts", "idea", "Theme: drafts"),
            _entry("2026-10-06", "Rename logs", "building", "Theme: logs"),
            _nit("007-1", "drafts", "2026-10-07"),
            _nit("008-1", "drafts", "2026-10-08"),
        )  # fmt: skip
        _draft(root, "2026-10-03-1")
        _write(
            root,
            ".sdlc/work/011-tidy/intent.md",
            "---\nid: 011\nslug: tidy\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
            "updated: 2026-10-20\n---\n\n# 011 — tidy\n\n## Approach\n\n"
            "Nits taken in: 2026-10-07-1.\n",
        )
        # An entry with no id, which no heading the parser reads can give today.
        real = sdlc.inbox_entries
        loose = {"id": None, "date": "2026-10-09", "status": "idea", "title": "Loose idea",
                 "after": [], "fields": {}, "text": []}  # fmt: skip
        monkeypatch.setattr(sdlc, "inbox_entries", lambda home: [*real(home), loose])
        changes = [
            {"id": "009", "slug": "sync", "ideas": ["2026-10-04-1"]},
            {"id": "010", "slug": "keep", "stage": "shipped", "ideas": ["2026-10-05-1"]},
            {"id": "012", "slug": "fix", "fixes": ["2026-10-08-1"]},
        ]
        found = _next(root, changes)
        assert _free_and_held(found) == {
            "2026-10-01-1": (None, None),
            "2026-10-02-1": (None, ["2026-10-01-1", '"Loose idea"']),
            "2026-10-03-1": ("seed 2026-10-03-1's draft", ["2026-10-01-1"]),
            "2026-10-04-1": ("009-sync", []),
            "2026-10-05-1": ("010-keep", []),
            "2026-10-06-1": ("tagged [building]", []),
            "2026-10-07-1": ("011-tidy", None),
            "2026-10-08-1": ("012-fix", None),
            "Loose idea": (None, None),
        }, _free_and_held(found)
        assert (found["not_started"], found["in_progress"]) == (3, 6)
        assert [t["theme"] for t in found["themes"]] == ["drafts", sdlc.NO_THEME]
        assert [g["theme"] for g in found["all"]] == ["drafts", sdlc.NO_THEME, "logs"]
        logs = found["all"][-1]
        assert (logs["items"], logs["waiting"], logs["command"]) == ([], [], None), logs


    @pytest.mark.portable
    def test_status_json_carries_where_each_seed_has_got_to(
        tmp_path: Path, capsys, monkeypatch
    ) -> None:
        """675 R5: `status --json`'s `next_up` gives `not_started` and `in_progress`, as
        `next_up()` counts them."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Reopen drafts"),
            _after("2026-10-02", "Share drafts", "Sync drafts"),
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
        a = sdlc.analyze(root)
        want = sdlc.next_up(root, sdlc.load_config(root)[0], a["holding"], date.fromisoformat(a["today"]))
        assert (data["not_started"], data["in_progress"]) == (2, 1), data
        assert (want["not_started"], want["in_progress"]) == (2, 1), want


    def test_status_says_how_many_seeds_are_not_started(tmp_path: Path, capsys, monkeypatch) -> None:
        """675 R14: `status` prints `Not started: <n> · In progress: <m>` first under `■ Next up`, from
        `next_up()`, with or without `--all`; its ready and decide lines stay."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Reopen drafts"),
            _after("2026-10-02", "Share drafts", "Sync drafts"),
            _entry("2026-10-03", "Sync drafts"),
        )
        _draft(root, "2026-10-03-1")
        out = _status(root, capsys, monkeypatch)
        head = "\n■ Next up: 2\n    Not started: 2 · In progress: 1\n    Ready to build: "
        assert head in out, out
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
        sdlc.main()
        out = capsys.readouterr().out
        assert "\n■ Next up: 2\n    Not started: 2 · In progress: 1\n" in out, out


    def test_status_all_names_each_waiting_seed(tmp_path: Path, capsys, monkeypatch) -> None:
        """675 R15: `status --all` lists each waiting seed under the waiting count with what it waits
        on, and prints a theme's heading only with a line under it."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
            _entry("2026-10-02", "Sync drafts", "idea", "Theme: drafts"),
            _entry("2026-10-03", "Document syncing", "idea", "Theme: docs", 'After: "Sync drafts"'),
            _entry("2026-10-04", "Merge drafts", "idea", "Theme: drafts", 'After: "Share drafts"'),
        )
        _draft(root, "2026-10-02-1")
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
        sdlc.main()
        out = capsys.readouterr().out
        assert "    2 waiting on earlier seeds\n" in out, out
        assert "      2026-10-03-1 Document syncing — waits on 2026-10-02-1\n" in out, out
        assert "      2026-10-04-1 Merge drafts — waits on 2026-10-01-1\n" in out, out
        assert "    docs\n" not in out, "a theme only a waiting seed carries has no heading"
        assert "    drafts\n" in out, out
    EOF
    uv run --group dev pytest -q tests/test_next_up.py -k "not_started or in_progress or where_each or waiting_seed" -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    E             none ✅
    E
    E         ■ Needs you: 0
    E             nothing
    E
    E       assert '      2026-10-03-1 Document syncing — waits on 2026-10-02-1\n' in '<tmp>/pytest-of-<user>/pytest-4493/test_status_all_names_each_w...t 2026-10-02-1\n    docs\n    2 waiti

    <path-to-clone>/.claude/worktrees/675-seed-filters-say-where-each-seed-is/tests/test_next_up.py:1441: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_next_up.py::test_not_started_counts_waiting_seeds_and_leaves_out_held_ones
    FAILED tests/test_next_up.py::test_every_open_entry_is_not_started_or_in_progress
    FAILED tests/test_next_up.py::test_status_json_carries_where_each_seed_has_got_to
    FAILED tests/test_next_up.py::test_status_says_how_many_seeds_are_not_started
    FAILED tests/test_next_up.py::test_status_all_names_each_waiting_seed - Asser...
    5 failed, 1 passed, 49 deselected in 0.84s

### Call 16

Command:
    sed -n 13068,13122p scripts/sdlc.py | grep -n "rows"
Exit: 0
Stages: 0 0
Output:
    16:    # Where each open entry has got to (675 R1, R2), over the rows the board's drawer filters.
    17:    rows = [r for g in grouped for r in [*g["items"], *g["waiting"], *g["held"]]]
    18:    not_started = sum(1 for r in rows if r["taken_by"] is None)
    26:        for m_id, rows in verdicts.items():
    27:            if rows and all(
    28:                r["verdict"] in ("closed", "shipped", "dropped", "vanished") for r in rows
    53:            "in_progress": len(rows) - not_started}  # fmt: skip

### Call 17

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    s=s.replace('''    rows = [r for g in grouped for r in [*g["items"], *g["waiting"], *g["held"]]]
        not_started = sum(1 for r in rows if r["taken_by"] is None)''','''    entries = [r for g in grouped for r in [*g["items"], *g["waiting"], *g["held"]]]
        not_started = sum(1 for r in entries if r["taken_by"] is None)''',1)
    s=s.replace('''            "in_progress": len(rows) - not_started}  # fmt: skip''','''            "in_progress": len(entries) - not_started}  # fmt: skip''',1)
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n 13068,13122p scripts/sdlc.py | grep -n "entries"
Exit: 0
Stages: 0 0
Output:
    17:    entries = [r for g in grouped for r in [*g["items"], *g["waiting"], *g["held"]]]
    18:    not_started = sum(1 for r in entries if r["taken_by"] is None)
    53:            "in_progress": len(entries) - not_started}  # fmt: skip

### Call 18

Command:
    uv run --group dev pytest -q tests/test_next_up.py -k "not_started or in_progress or where_each or waiting_seed" -p no:randomly 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    E       assert '      2026-10-03-1 Document syncing — waits on 2026-10-02-1\n' in '<tmp>/pytest-of-<user>/pytest-4495/test_status_all_names_each_w...t 2026-10-02-1\n    docs\n    2 waiti

    <path-to-clone>/.claude/worktrees/675-seed-filters-say-where-each-seed-is/tests/test_next_up.py:1441: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_next_up.py::test_status_json_carries_where_each_seed_has_got_to
    FAILED tests/test_next_up.py::test_status_says_how_many_seeds_are_not_started
    FAILED tests/test_next_up.py::test_status_all_names_each_waiting_seed - Asser...
    3 failed, 3 passed, 49 deselected in 0.74s

### Call 19

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''        print(f"\\n■ Next up: {len(nxt['items'])}")
    '''
    new='''        print(f"\\n■ Next up: {len(nxt['items'])}")
            # Where the open entries have got to, as the board's Seeds button counts them (675 R14).
            print(f"    Not started: {nxt['not_started']} · In progress: {nxt['in_progress']}")
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''            for group in nxt["all"]:
                    print(f"    {group['theme']}")
    '''
    new='''            for group in nxt["all"]:
                    # A theme only waiting or held seeds carry has no line here (675 R15).
                    if not group["items"]:
                        continue
                    print(f"    {group['theme']}")
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''        if nxt["waiting"]:
                print(f"    {nxt['waiting']} waiting on earlier seeds")
    '''
    new='''        if nxt["waiting"]:
                print(f"    {nxt['waiting']} waiting on earlier seeds")
            if a.get("all"):
                for w in [w for g in nxt["all"] for w in g["waiting"]]:
                    name = f"{w['id']} {w['title']}" if w["id"] else w["title"]
                    print(f"      {name} — waits on {', '.join(w['waits_on'])}")
    '''
    assert s.count(old)==1; s=s.replace(old,new)
    old='''                                      "seeds": found["seeds"], "startable": found["startable"]},'''
    new='''                                      "seeds": found["seeds"], "startable": found["startable"],
                                          "not_started": found["not_started"],
                                          "in_progress": found["in_progress"]},'''
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_next_up.py -p no:randomly 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    <path-to-clone>/.claude/worktrees/675-seed-filters-say-where-each-seed-is/tests/test_next_up.py:1173: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_next_up.py::test_next_up_is_empty_without_registers - Asser...
    FAILED tests/test_next_up.py::test_status_prints_ten_then_counts_the_rest - A...
    FAILED tests/test_next_up.py::test_status_splits_next_up_into_ready_then_decide
    FAILED tests/test_next_up.py::test_status_json_carries_each_seeds_standing - ...
    4 failed, 51 passed in 5.50s

### Call 20

Command:
    sed -n 345,365p tests/test_next_up.py; sed -n 518,540p tests/test_next_up.py; uv run --group dev pytest -q tests/test_next_up.py -p no:randomly -k "ten_then or splits_next" 2>&1 | grep -E "^E" | head -20
Exit: 0
Stages: 1 0 0
Output:
        assert "Plain seed" in section[7] and "Ignored seed" in section[8]
        root = _repo(tmp_path / "plain")
        _ideas(root, _entry("2026-10-01", "Plain seed"))
        out = _status(root, capsys, monkeypatch)
        assert "    Ready to build: 0\n    Needs a decision: 1\n      idea  Plain seed" in out


    @pytest.mark.portable
    def test_status_all_offers_a_theme_s_ideas_as_one_change(tmp_path: Path, capsys, monkeypatch):
        """R3: a theme holding two or more entries, one an idea or a bug, prints the command that
        takes them all (306: its nits too)."""
    E       AssertionError: assert ['    Not sta... to build: 0'] == ['    Ready t...decision: 12']
    E
    E         At index 0 diff: '    Not started: 12 · In progress: 0' != '    Ready to build: 0'
    E         Use -v to get more diff
    E       AssertionError: assert ['    Not sta...n: 2 (1 low)'] == ['    Ready t...n: 2 (1 low)']
    E
    E         At index 0 diff: '    Not started: 7 · In progress: 0' != '    Ready to build: 5'
    E         Left contains one more item: '    Needs a decision: 2 (1 low)'
    E         Use -v to get more diff

### Call 21

Command:
    python3 - <<'EOF'
    p='tests/test_next_up.py'
    s=open(p).read()
    reps=[('''    section = out.split("■ Next up: 12\\n", 1)[1].split("\\n\\n", 1)[0].splitlines()''',
    '''    head = "■ Next up: 12\\n    Not started: 12 · In progress: 0\\n"
        section = out.split(head, 1)[1].split("\\n\\n", 1)[0].splitlines()'''),
    ('''    section = out.split("■ Next up: 7\\n", 1)[1].split("    Themes:", 1)[0].splitlines()''',
    '''    head = "■ Next up: 7\\n    Not started: 7 · In progress: 0\\n"
        section = out.split(head, 1)[1].split("    Themes:", 1)[0].splitlines()'''),
    ('''        "building": [], "all": [], "seeds": {}, "startable": 0,''',
    '''        "building": [], "all": [], "seeds": {}, "startable": 0, "not_started": 0,
            "in_progress": 0,'''),
    ('''    assert set(data) == {"items", "warnings", "seeds", "startable"}''',
    '''    assert set(data) == {"items", "warnings", "seeds", "startable", "not_started", "in_progress"}'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n 135,142p tests/test_next_up.py; uv run --group dev pytest -q tests/test_next_up.py -p no:randomly 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    def test_next_up_is_empty_without_registers(tmp_path: Path, capsys, monkeypatch) -> None:
        root = _repo(tmp_path)
        assert _next(root) == {
            "items": [], "done_milestones": [], "warnings": [], "themes": [], "waiting": 0,
            "building": [], "all": [], "seeds": {}, "startable": 0, "not_started": 0,
            "in_progress": 0,
        }  # fmt: skip
        assert "Next up" not in _status(root, capsys, monkeypatch)
    .......................................................                  [100%]
    55 passed in 5.79s

### Call 22

Command:
    grep -rln "Next up\|next_up" tests/ | head -20; echo $SDLC_CPUS
Exit: 0
Output:
    tests/test_git_reads.py
    tests/test_inbox.py
    tests/test_register_github.py
    tests/test_board_browser.py
    tests/test_retro.py
    tests/test_next_up.py
    tests/test_folder_ignores.py
    tests/test_status.py
    tests/test_register_move.py
    tests/test_board.py
    tests/test_sdlc.py
    tests/test_autopilot.py
    tests/test_skills.py
    tests/test_bugs.py
    tests/test_stage_lifecycle.py
    tests/test_factory_seed.py
    tests/test_groom.py
    1

### Call 23

Command:
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_git_reads.py tests/test_inbox.py tests/test_register_github.py tests/test_status.py tests/test_register_move.py tests/test_autopilot.py tests/test_bugs.py tests/test_groom.py tests/test_factory_seed.py tests/test_folder_ignores.py -x 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 43%]
    ........................................................................ [ 53%]
    ........................................................................ [ 64%]
    ........................................................................ [ 75%]
    ........................................................................ [ 86%]
    ........................................................................ [ 97%]
    ...................                                                      [100%]
    667 passed in 176.28s (0:02:56)

### Call 24

Command:
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_sdlc.py -k "shipped_change_holds_its_seeds_until_close or dropped_change_frees_its_seed or next_up or Next" 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    ..........                                                               [100%]
    10 passed, 346 deselected in 3.54s

### Call 25

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    reps=[('''    """287 R1, R3, 455 R2: the board's register is `next_up()`'s, as `status` calls it: its count
        `startable`, fewer than the themes' counts summed, its groups `all` in order, its next the
        first item; a waiting seed shows only under its theme's `waiting`, with what it waits on."""''',
    '''    """287 R1, R3, 675 R6: the board's register is `next_up()`'s, as `status` calls it: its count
        `not_started`, every open entry nothing holds, a waiting one included, its groups `all` in
        order, its next the first item; a waiting seed shows only under its theme's `waiting`, with
        what it waits on."""'''),
    ('''    assert reg["count"] == found["startable"] == 4 and total == 5, (reg["count"], total)''',
    '''    assert reg["count"] == found["not_started"] == 5 and total == 5, (reg["count"], total)'''),
    ('''    assert reg["count"] == _status_next(repo)["startable"]


    ''','''    assert reg["count"] == _status_next(repo)["not_started"]


    @pytest.mark.portable
    def test_a_waiting_seed_counts_while_the_rest_are_held(repo, monkeypatch) -> None:
        """675 R6: the register as it stood on 2026-12-29: B waits on A, a draft holds A, and an open
        change or a draft holds every other entry, so the count is 1, B the one row nothing holds."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, None))
        _write(repo / ".sdlc" / "work" / "inbox.md", "# Ideas\\n\\n"
               "## [2026-12-29-1] [idea] Reopen drafts\\n\\nWhy.\\nTheme: drafts\\n\\n"
               "## [2026-12-29-2] [idea] Share drafts\\n\\nWhy.\\nTheme: drafts\\n"
               'After: "Reopen drafts"\\n\\n'
               "## [2026-12-29-3] [idea] Sync drafts\\n\\nWhy.\\nTheme: drafts\\n\\n"
               "## [2026-12-29-4] [bug] Saving twice\\n\\nWhy.\\nSeverity: high\\n\\n"
               "## [2026-12-29-5] [nit] A small thing in drafts\\n\\nTheme: drafts\\n"
               "Paths: `scripts/drafts.py`\\nCost: S\\nValue: low\\n"
               "Raised by: 001-reopen-drafts (correctness)\\n")  # fmt: skip
        _holding_draft(repo, "2026-12-29-1")
        _holding_draft(repo, "2026-12-29-4")
        _write(
            repo / ".sdlc" / "work" / "009-sync" / "intent.md",
            "---\\nid: 009\\nslug: sync\\ntier: 1\\nstage: build\\ncreated: 2026-12-29\\n"
            "updated: 2026-12-29\\nidea: 2026-12-29-3\\n---\\n\\n# 009 — sync\\n\\n## Approach\\n\\n"
            "Nits taken in: 2026-12-29-5.\\n",
        )
        reg = board.state(repo)["register"]
        assert reg["count"] == 1, reg["count"]
        rows = [r for g in reg["groups"] for r in [*g["items"], *g["waiting"], *g["held"]]]
        assert [r["id"] for r in rows if r["taken_by"] is None] == ["2026-12-29-2"], rows
        assert len(rows) == 5, rows


    '''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "status_s_ranking or waiting_seed_counts or shipped_changes_seed" 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_register_is_status_s_ranking - Assertion...
    FAILED tests/test_board.py::test_the_register_leaves_out_a_shipped_changes_seed
    FAILED tests/test_board.py::test_a_waiting_seed_counts_while_the_rest_are_held
    3 failed, 762 deselected in 1.24s

### Call 26

Command:
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "waiting_seed_counts" 2>&1 | grep -E "^E" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 0
    E       assert 0 == 1

### Call 27

Command:
    python3 - <<'EOF'
    p='scripts/board.py'
    s=open(p).read()
    reps=[('''    passes it (`analyze()`'s `holding`), reshaped and never re-ranked. `count` is its `startable`
        (455 R2: the ready ideas and bugs and the open nits no change or seed draft holds, never a
        waiting seed), `groups` its `all`, in order, each nit row given the `ready` group, so the
        drawer still lists every open entry, each row's `taken_by` saying what holds it, so its Not
        taken filter lists exactly the rows `count` counts (661), and `next` its first item whose''',
    '''    passes it (`analyze()`'s `holding`), reshaped and never re-ranked. `count` is its
        `not_started` (675 R6: every open entry no seed draft and no open change holds, a waiting seed
        included), `groups` its `all`, in order, each nit row given the `ready` group, so the drawer
        lists every open entry, its ready and waiting rows and the `held` ones a change holds, each
        row's `taken_by` saying what holds it, so its Not started filter lists exactly the rows
        `count` counts (661, 675), and `next` its first item whose'''),
    ('''        "count": found["startable"],''','''        "count": found["not_started"],'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "status_s_ranking or waiting_seed_counts or shipped_changes_seed or nits_the_ready" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed, 761 deselected in 0.80s

### Call 28

Command:
    grep -n "^def _run_cards\|^def _nodes\|^def _text\|^def _part\|^def _labels\|^def _run_page\|^def _state\|^needs_node\|^def _seed_folder" tests/test_board.py; grep -n "^def _run_cards" -A30 tests/test_board.py | head -40
Exit: 0
Stages: 0 0
Output:
    6470-    "needs": [], "pending": [], "rounds": [], "assumed": [], "cost": None, "progress": None,
    6471-    "next": "/sdlc-factory:build 008", "run": None, "gate": None, "stalled": None, "findings": [],
    6472-}  # fmt: skip
    6473-YOURS = {"icon": "flag", "words": "Escalated", "more": 0, "path": "straight", "hover": "Escalated",
    6474-         "detail": [], "problems": [], "command": "/sdlc-factory:decide 008"}  # fmt: skip
    6475-
    6476-
    6477-def _card(ident: str, column: str, **more: object) -> dict:
    6478-    """A change's card as `/state.json` holds it, in `column`."""
    6479-    name = f"{ident}-change"
    6480-    return {**CARD, "change": name, "id": ident, "slug": "change", "title": f"{ident} — Change",
    6481-            "column": column, "files": [], "file_notes": {}, **more}  # fmt: skip
    6482-
    6483-
    6484-def _state(*changes: dict, **more: object) -> dict:
    6485-    """What `/state.json` serves for these cards, with nothing else open unless `more` says."""
    6486-    return {"repo": "drafts", "repo_id": "d1", "trunk": "main", "at": READ_AT,
    6487-            "reload_error": None, "changes": list(changes), "autopilot": None, "gate_queue": [],
    6488-            "machine": None, "instructions": [], "register": None, "seed_drafts": [],
    6489-            "deploys": [], **more}  # fmt: skip

### Call 29

Command:
    grep -n "seed-waiting\|\.meta\b\|\.meta \|\.held\|seed-row\|function plural\|\.kind\b\|\.kind \|next-up" scripts/board.html | head -30
Exit: 0
Stages: 0 0
Output:
    485:.kind.bug { color: var(--kind-bug); background: var(--kind-bug-bg); }
    486:.kind.idea { color: var(--kind-idea); background: var(--kind-idea-bg); }
    487:.kind.nit { color: var(--kind-nit); background: var(--kind-nit-bg); }
    488:.seed-row .seed-id { color: var(--muted); font-variant-numeric: tabular-nums; }
    502:.seed-row { padding: 6px 8px; border: 1px solid var(--line); border-radius: 6px; margin: 0 0 6px; }
    503:.seed-row.next-up { border-left: 3px solid var(--accent); background: var(--ready-bg); }
    924:  const build = p && p.kind === "build" ? p : null;
    940:  const land = p && p.kind === "land" ? p : null;
    963:  const land = p.kind === "land";
    1290:  const words = r.kind === "bug" && r.severity ? `bug · ${r.severity}` : r.kind;
    1291:  return h("span", { class: `kind ${r.kind}` }, icon(KIND_ICONS[r.kind] || "bulb", r.kind), words);
    1314:  return h("li", { class: marked ? "seed-row next-up" : "seed-row", "aria-current": marked ? "true" : null },
    1361:    out.push(h("section", { class: "seed-waiting" }, h("h4", {}, "Waiting"),
    1436:  const said = `waiting for the machine: place ${w.place} · ${w.kind} · ${dur(w.waited)} · ${w.said || CAUSE_WORDS[cause]}`;
    1576:    h("strong", {}, `${g.kind}`), g.step ? h("span", { class: "wait-step" }, ` ${g.step}`) : null, " · ",
    1589:  if (!(c.held && c.held.length)) return "lands after";
    1590:  return c.held_approves ? "paused · starts when they land" : "paused · asks when they land";
    1598:  const waits = changes.filter((c) => (c.waits_on && c.waits_on.length) || (c.held && c.held.length));
    1609:        h("code", {}, (c.waits_on && c.waits_on.length ? c.waits_on : c.held).join(", ")), " ",
    1966:  $("d-meta").replaceChildren(...head.meta);

### Call 30

Command:
    sed -n 478,510p scripts/board.html; grep -n "const plural\|plural = \|function plural" -A3 scripts/board.html | head
Exit: 0
Stages: 0 0
Output:
    .deploy-view h5 { margin: .8em 0 .3em; font-size: 12px; color: var(--muted); text-transform: uppercase; letter-spacing: .04em; }
    .deploy-view pre.deploy-tail { padding: 8px; border: 1px solid var(--line); border-radius: 6px; }
    .seeds-view { max-width: 72ch; overflow-wrap: anywhere; }
    .seeds-view h4 { margin: 1.2em 0 .4em; font-size: 14px; display: flex; align-items: baseline; }
    .seeds-view h4 .n { margin-left: auto; color: var(--muted); font-weight: 400; font-size: 12px; }
    .seeds-view h5 { margin: .8em 0 .3em; font-size: 12px; color: var(--muted); text-transform: uppercase; letter-spacing: .04em; }
    .seeds-view ul { list-style: none; margin: 0; padding: 0; }
    .seed-row { padding: 6px 8px; border: 1px solid var(--line); border-radius: 6px; margin: 0 0 6px; }
    .seed-row.next-up { border-left: 3px solid var(--accent); background: var(--ready-bg); }
    [hidden] { display: none !important; }
    </style>
    </head>
    <body>
    <header>
      <button class="seeds-btn" id="seeds" type="button" aria-haspopup="dialog" hidden></button>
      <div class="where">
    1037:const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;
    1038-
    1039-// A card's size (455 R15): four icons, each its figure and, spelled out, its label and title;
    1040-// what isn't known yet reads `–`. A card built by hand shows its tier and requirements alone.

### Call 31

Command:
    grep -n "paintSeeds\|lastSeeds\|seedsKey" scripts/board.html; sed -n 5694,5712p tests/test_board.py
Exit: 0
Output:
    2001:function paintSeeds() {
    2090:    paintSeeds();
    def _seed_folder(
        root: Path, lead: str, tier: str | None = None, heading: str = "# NNN — Folders for drafts",
        more: tuple[str, ...] = (),
    ) -> Path:  # fmt: skip
        """A seed group's private folder as `factory.py seed` leaves it: `entry.md` holding the lead's
        entry and `more`'s, and, with a `tier`, the supervisor's draft `intent.md`."""
        folder = root / ".sdlc" / "reports" / "seeds" / lead
        _write(folder / "entry.md", "\n".join(
            f"## [{i}] [idea] Draft folders {n}\n\nWhy it's worth doing.\n"
            for n, i in enumerate((lead, *more))
        ))  # fmt: skip
        if tier is not None:
            _write(folder / "intent.md", SEED_DRAFT.format(tier=tier, heading=heading))
        return folder


    def _drafts(root: Path) -> dict[str, dict]:
        return {d["seed"]: d for d in board.state(root)["seed_drafts"]}

### Call 32

Command:
    sed -n 1880,1915p scripts/board.html
Exit: 0
Output:
      try {
        const res = await fetch(`/file?change=${encodeURIComponent(change)}&path=${encodeURIComponent(path)}`,
          { cache: "no-store" });
        got = res.ok ? { path, text: await res.text() } : { path, text: null, note: `${path} can't be read (${res.status}).` };
      } catch (e) {
        got = { path, text: null, note: `${path} can't be read.` };
      }
      // Another file was asked for since: its own response paints the pane.
      if (ask !== asking) return;
      doc = got;
      paint();
    }

    // The drawer's groups of a change's files (450 R11), in order: its documents, its build rounds and
    // their gates, the newest review round, the earlier rounds (folded), its landing, its runs, and
    // anything else. Each as `[heading, files, label]`, `label` a file's name within the group.
    function fileGroups(files) {
      const round = (f) => { const m = f.match(/^reviews\/round-(\d+)\//); return m ? Number(m[1]) : null; };
      const rounds = files.map(round).filter((n) => n !== null);
      const newest = rounds.length ? Math.max(...rounds) : null;

### Call 33

Command:
    sed -n 1712,1724p scripts/board.html
Exit: 0
Output:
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
      const held = document.activeElement && document.activeElement.dataset
        ? document.activeElement.dataset.change : null;

### Call 34

Command:
    sed -n 2990,3045p tests/test_board.py; ls tests/ | grep -i "dom\|page\|js"
Exit: 0
Output:
    def _nodes(tree, tag: str | None = None) -> list[dict]:
        found = []
        for n in tree if isinstance(tree, list) else [tree]:
            if isinstance(n, dict):
                if tag is None or n["tag"] == tag:
                    found.append(n)
                found += _nodes(n["kids"], tag)
        return found


    def _text(tree) -> str:
        if isinstance(tree, str):
            return tree
        if isinstance(tree, list):
            return "".join(_text(n) for n in tree)
        return _text(tree["kids"])


    MARKDOWN = """\

### Call 35

Command:
    grep -n "^_FAKE_DOM" tests/test_board.py; python3 - <<'EOF'
    import re
    s=open('tests/test_board.py').read()
    i=s.index('_FAKE_DOM = ')
    blk=s[i:i+12000]
    for w in ['contains','activeElement','focus','CSS','escape','querySelector','dataset']:
        print(w, [m.start() for m in re.finditer(w, blk)][:3])
    EOF
Exit: 0
Output:
    2812:_FAKE_DOM = r"""
    contains [1311, 2796, 4107]
    activeElement [5259, 7241]
    focus [4248, 4318, 5197]
    CSS [5821]
    escape [5829]
    querySelector [3933, 4026, 4064]
    dataset [2927]

### Call 36

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    start=s.index('@needs_node\ndef test_a_theme_heading_counts_what_the_filter_shows')
    end=s.index('def _luminance(')
    new='''@needs_node
    def test_a_theme_heading_counts_what_the_filter_shows() -> None:
        """455 R28: each theme's heading shows, muted, how many of its seeds the filter in force
        shows, and the count follows the filter."""
        reg = {"groups": [{"theme": "drafts", "items": [*SEED_ROWS, {**SEED_ROWS[2], "id": "x",
                                                                    "taken_by": "009-tidy"}],
                           "command": None, "waiting": [WAITING_FREE], "held": [HELD_ROW]}],
               "next": None}  # fmt: skip
        got = _run_cards("[seedsView(input), (seedFilter = 'in-progress', seedsView(input)), "
                         "(seedFilter = 'all', seedsView(input))]", reg)  # fmt: skip
        heads = [[(_text(h4), _part(h4, "n")) for h4 in _nodes(view, "h4")] for view in got]
        assert [[t for t, _ in hs] for hs in heads] == [["drafts 5"], ["drafts 2"], ["drafts 7"]]
        assert heads[1][0][1]["attrs"]["title"] == "2 shown"


    def _seed_rows(view) -> dict[str, dict]:
        """Each seed row a view draws, by its id."""
        lis = [n for n in _nodes(view, "li") if "seed-row" in n["attrs"].get("class", "")]
        return {_text(_part(li, "seed-id")): li for li in lis}


    @needs_node
    def test_the_drawer_opens_on_what_has_not_started(repo, monkeypatch) -> None:
        """675 R7: three filters, Not started, In progress and All, the drawer opening on the first,
        each pill counted, Not started's the Seeds button's and the first two adding up to All's; a
        waiting seed is Not started, a nit an open change takes in and a seed a draft holds In
        progress, each saying what holds it with no command to copy; a free row keeps its own."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
        _register(repo)
        _write(
            repo / ".sdlc" / "work" / "009-tidy" / "intent.md",
            "---\\nid: 009\\nslug: tidy\\ntier: 1\\nstage: build\\ncreated: 2026-11-06\\n"
            "updated: 2026-11-06\\n---\\n\\n# 009 — tidy\\n\\n## Approach\\n\\n"
            "Nits taken in: 2026-11-04-1.\\n",
        )
        _seed_folder(repo, "2026-11-01-1")
        reg = board.state(repo)["register"]
        assert reg["count"] == 3, reg["count"]
        opened, going = _run_cards(
            "[seedsView(input), (seedFilter = 'in-progress', seedsView(input))]", reg
        )
        pills = [n for n in _nodes(opened, "button") if "data-filter" in n["attrs"]]
        assert [p["attrs"]["data-filter"] for p in pills] == ["not-started", "in-progress", "all"]
        assert [_text(p) for p in pills] == ["Not started 3", "In progress 2", "All 5"], pills
        assert [p["attrs"]["aria-pressed"] for p in pills] == ["true", "false", "false"]
        assert sorted(_seed_rows(opened)) == ["2026-11-02-1", "2026-11-03-1", "2026-11-05-1"]
        shown = _seed_rows(going)
        assert sorted(shown) == ["2026-11-01-1", "2026-11-04-1"], sorted(shown)
        for seed, holder in (("2026-11-01-1", "seed 2026-11-01-1's draft"),
                             ("2026-11-04-1", "009-tidy")):  # fmt: skip
            assert f"held by {holder}" in _text(shown[seed]), _text(shown[seed])
            assert not _nodes(shown[seed], "button"), "a taken row has nothing to copy"
        assert _nodes(_seed_rows(opened)["2026-11-02-1"], "button"), "a free row keeps its copy"


    HELD_ROW = {"id": "2026-11-06-1", "kind": "idea", "title": "Sync drafts", "age_days": 2,
                "issues": [], "after": [], "severity": None, "taken_by": "009-sync",
                "waits_on": []}  # fmt: skip
    WAITING_FREE = {**WAITING_ROW, "taken_by": None, "waits_on": ["2026-11-01-1"]}


    @needs_node
    def test_a_waiting_row_sits_in_its_theme_and_says_what_it_waits_on() -> None:
        """675 R8: a waiting row sits in its theme's group under Not started and All, says `waits on
        <ids>` in place of a command and has no copy button; there is no Waiting section."""
        reg = {"groups": [{"theme": "drafts", "items": [SEED_ROWS[0]], "command": None,
                           "waiting": [WAITING_FREE], "held": []}], "next": SEED_ROWS[0]}  # fmt: skip
        for view in _run_cards("[seedsView(input), (seedFilter = 'all', seedsView(input))]", reg):
            [group] = _classed(view, "seed-group")
            row = _seed_rows(group)["2026-11-03-1"]
            assert "waits on 2026-11-01-1" in _text(row), _text(row)
            assert not _nodes(row, "button"), "a waiting row has nothing to copy"
            assert not _classed(view, "seed-waiting"), "no Waiting section"


    @needs_node
    def test_a_held_row_says_what_holds_it_under_in_progress_and_all() -> None:
        """675 R9: under In progress and All each held row, a change's, a draft's on a waiting seed
        or a nit taken in, says `held by <what>`, never `waits on`, with no copy button; under In
        progress no theme offers its `as one change` command."""
        nit = {**SEED_ROWS[3], "taken_by": "011-tidy"}
        drafted = {**WAITING_FREE, "taken_by": "seed 2026-11-03-1's draft"}
        tagged = {**HELD_ROW, "id": "2026-11-07-1", "taken_by": "tagged [building]"}
        reg = {"groups": [{"theme": "drafts", "items": [SEED_ROWS[0], SEED_ROWS[2], nit],
                           "command": "/sdlc:intent 2026-11-02-1 2026-11-01-1",
                           "waiting": [drafted], "held": [HELD_ROW, tagged]}],
               "next": SEED_ROWS[0]}  # fmt: skip
        going, every = _run_cards("[(seedFilter = 'in-progress', seedsView(input)), "
                                  "(seedFilter = 'all', seedsView(input))]", reg)  # fmt: skip
        want = {"2026-11-04-1": "011-tidy", "2026-11-03-1": "seed 2026-11-03-1's draft",
                "2026-11-06-1": "009-sync", "2026-11-07-1": "tagged [building]"}  # fmt: skip
        assert sorted(_seed_rows(going)) == sorted(want), sorted(_seed_rows(going))
        for view in (going, every):
            rows = _seed_rows(view)
            for seed, holder in want.items():
                said = _text(rows[seed])
                assert f"held by {holder}" in said and "waits on" not in said, said
                assert not _nodes(rows[seed], "button"), "a held row has nothing to copy"
        assert "as one change" not in _text(going), "nothing to take as one change"
        assert "as one change" in _text(every)


    @needs_node
    def test_an_unranked_row_says_so() -> None:
        """675 R10: a Not started row in the `decide` group with no `Priority:` line carries an
        `unranked` tag; a ranked row, a `priority low` one, a nit and a held one carry none."""
        low = {**SEED_ROWS[1], "id": "2026-11-08-1", "priority": "low"}
        held = {**SEED_ROWS[1], "id": "2026-11-09-1", "taken_by": "009-sync"}
        rows = [SEED_ROWS[1], SEED_ROWS[0], low, SEED_ROWS[3], held, WAITING_FREE]
        got = _run_cards("[...input.map((r) => seedRow(r, null))]", rows)
        tags = [[_text(n) for n in _classed(row, "unranked")] for row in got]
        assert tags == [["unranked"], [], [], [], [], []], tags


    @needs_node
    def test_the_empty_filters_say_why() -> None:
        """675 R13: Not started, with every open seed held, says nothing is left to start and points
        to In progress; In progress, with nothing held, says nothing is in progress; an empty
        register says it has no open seeds under every filter."""
        held = {**SEED_ROWS[0], "taken_by": "009-tidy"}
        every_held = {"groups": [{"theme": "drafts", "items": [held], "command": None,
                                  "waiting": [], "held": [HELD_ROW]}], "next": None}  # fmt: skip
        none_held = {"groups": [{"theme": "drafts", "items": [SEED_ROWS[0]], "command": None,
                                 "waiting": [WAITING_FREE], "held": []}], "next": None}  # fmt: skip
        empty = {"groups": [], "next": None}
        got = _run_cards(
            "[seedsView(input.a), (seedFilter = 'in-progress', seedsView(input.b)),"
            " ...['not-started', 'in-progress', 'all'].map((k) => (seedFilter = k,"
            " seedsView(input.empty)))]",
            {"a": every_held, "b": none_held, "empty": empty},
        )
        said = [[_text(n) for n in _classed(view, "empty")] for view in got]
        assert said == [["nothing left to start: In progress shows what holds each open seed"],
                        ["nothing in progress"], ["no open seeds"], ["no open seeds"],
                        ["no open seeds"]], said  # fmt: skip


    @needs_node
    def test_the_filter_picked_holds_across_polls_and_reopens() -> None:
        """661, 675 R12: the drawer opens on Not started; the filter the person picks holds when a
        poll repaints the drawer and when it is closed and opened again, and focus stays on it."""
        st = _state(_card("008", "designing"), register=_reg())
        polled = _state(_card("008", "designing"), register={**_reg(), "count": 2})
        drive = """
          const pressed = () => $("d-doc").querySelector('[aria-pressed="true"]').dataset.filter;
          render(input.st);
          $("seeds").click();
          const first = pressed();
          $("d-doc").querySelector('[data-filter="in-progress"]').click();
          render(input.polled);
          const poll = pressed();
          const focused = document.activeElement.dataset.filter;
          $("d-close").click();
          $("seeds").click();
          return [first, poll, focused, pressed()];
        """
        got = _run_page(drive, {"st": st, "polled": polled})
        assert got == ["not-started", "in-progress", "in-progress", "in-progress"], got


    '''
    s=s[:start]+new+s[end:]
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "^def _classed\|^WAITING_ROW" tests/test_board.py
Exit: 0
Output:
    6498:def _classed(tree, cls: str) -> list[dict]:
    7812:WAITING_ROW = {"id": "2026-11-03-1", "kind": "bug", "severity": "low", "title": "Document it",

### Call 37

Command:
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "theme_heading_counts or opens_on_what_has_not or waiting_row_sits or held_row_says or unranked_row or empty_filters or filter_picked or copy_button or leads_with_its_kind" 2>&1 | grep -E "^(E  |FAILED|[0-9]+ (passed|failed))" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       assert [] == ['2026-11-03-...2026-11-07-1']
    E
    E         Right contains 4 more items, first extra item: '2026-11-03-1'
    E         Use -v to get more diff
    E       AssertionError: [[], [], [], [], [], []]
    E       assert [[], [], [], [], [], []] == [['unranked']...], [], [], []]
    E
    E         At index 0 diff: [] != ['unranked']
    E         Use -v to get more diff
    E       AssertionError: [['nothing free to start: All shows what holds each open seed'], ['no open seeds'], ['no open seeds'], ['no open seeds'], ['no open seeds']]
    E       assert [['nothing fr... open seeds']] == [['nothing le... open seeds']]
    E
    E         At index 0 diff: ['nothing free to start: All shows what holds each open seed'] != ['nothing left to start: In progress shows what holds each open seed']
    E         Use -v to get more diff
    E           RuntimeError: [stdin]:1763
    E                 $("d-doc").querySelector('[data-filter="in-progress"]').click();
    E                                                                        ^
    E
    E           TypeError: Cannot read properties of null (reading 'click')
    E               at [stdin]:1763:62

### Call 38

Command:
    python3 - <<'EOF'
    p='scripts/board.html'
    s=open(p).read()
    old_start=s.index('// One seed in the register\'s view: what `status --all` prints of it')
    old_end=s.index('// A count of seconds as the page shows it')
    new='''// One seed in the register's view: what `status --all` prints of it and the lines it carries.
    // The one `status` recommends next is marked, in its text and for assistive tech. It ends where
    // the seed has got to (675): a held row says what holds it, a waiting one what it waits on, and
    // only a free row's command can be copied. A free row nobody has ranked says so (`unranked`, as
    // `_groom_unranked()` reads it: the `decide` group with no `Priority:` line).
    function seedRow(r, next) {
      const marked = Boolean(next && r.id && r.id === next.id);
      const unranked = !r.taken_by && r.group === "decide" && !r.priority;
      const facts = [
        r.cost ? `cost ${r.cost}` : null,
        r.priority ? `priority ${r.priority}` : null,
        r.age_days !== null && r.age_days !== undefined ? `${r.age_days}d old` : null,
        ...(r.issues || []).map((n) => `Issue: #${n}`),
        ...(r.after || []).map((t) => `After: "${t}"`),
      ].filter(Boolean).map((f) => h("span", {}, f));
      if (unranked) facts.unshift(h("span", { class: "unranked" }, "unranked"));
      const waits = r.waits_on && r.waits_on.length ? r.waits_on : null;
      return h("li", { class: marked ? "seed-row next-up" : "seed-row", "aria-current": marked ? "true" : null },
        marked ? h("strong", {}, "next: ") : null,
        kindPill(r), " ", h("span", { class: "seed-id" }, r.id), " ", r.title,
        facts.length ? h("div", { class: "meta" }, facts) : null,
        r.taken_by ? h("div", { class: "meta held" }, `held by ${r.taken_by}`)
          : waits ? h("div", { class: "meta waits" }, `waits on ${waits.join(", ")}`)
          : r.command ? copyable(r.command) : null);
    }

    // The register's filters (675 R7), on one question, where each seed has got to: first, what the
    // Seeds button counts, a row nothing holds, a waiting one included; then the rows a draft or a
    // change holds; then every open entry.
    const SEED_FILTERS = [["not-started", "Not started"], ["in-progress", "In progress"], ["all", "All"]];
    // The filter the person chose, held across polls.
    let seedFilter = "not-started";

    // The register as `status` ranks it, from `st.register` alone: the filters, what it recommends
    // next with a button that copies its command, then each theme's seeds under the filter, its
    // ranked rows, its waiting ones and its held ones, and the command that takes the theme as one
    // change, but under In progress, where nothing shown can be taken.
    function seedsView(reg) {
      if (reg.problem) return [h("p", { class: "reg-problem" }, reg.problem)];
      const next = reg.next;
      const shows = (r, key) => key === "all" || (key === "not-started" ? !r.taken_by : Boolean(r.taken_by));
      const rowsOf = (g) => [...g.items, ...(g.waiting || []), ...(g.held || [])];
      const out = [h("div", { class: "pills", role: "group", "aria-label": "Show seeds" },
        SEED_FILTERS.map(([key, label]) => h("button", { type: "button", class: "pill-btn", "data-filter": key,
          "aria-pressed": String(seedFilter === key) },
          `${label} ${reg.groups.reduce((n, g) => n + rowsOf(g).filter((r) => shows(r, key)).length, 0)}`)))];
      out.push(next
        ? h("div", { class: "next-box" },
          h("p", {}, "Next up, as status ranks it: ", h("strong", {}, next.id ? `${next.id} ${next.title}` : next.title)),
          copyable(next.command))
        : h("p", {}, "Nothing ready to start next."));
      const groups = reg.groups.map((g) => ({ ...g, shown: rowsOf(g).filter((r) => shows(r, seedFilter)) }))
        .filter((g) => g.shown.length);
      const anyOpen = reg.groups.some((g) => rowsOf(g).length);
      if (!groups.length) {
        out.push(h("p", { class: "empty" }, !anyOpen ? "no open seeds"
          : seedFilter === "in-progress" ? "nothing in progress"
          : "nothing left to start: In progress shows what holds each open seed"));
      }
      for (const g of groups) {
        // Its heading counts what the filter in force shows of it (455 R28).
        out.push(h("section", { class: "seed-group" },
          h("h4", {}, g.theme, " ", h("span", { class: "n", title: `${g.shown.length} shown` }, g.shown.length)),
          h("ul", {}, g.shown.map((r) => seedRow(r, next))),
          g.command && seedFilter !== "in-progress"
            ? h("div", { class: "next" }, "as one change: ", h("code", {}, g.command)) : null));
      }
      return out;
    }

    '''
    s=s[:old_start]+new+s[old_end:]
    old='''  const count = !reg ? "" : reg.problem ? "register: can't read" : plural(reg.count, "open seed");'''
    new2='''  const count = !reg ? "" : reg.problem ? "register: can't read" : `${plural(reg.count, "seed")} not started`;'''
    assert s.count(old)==1; s=s.replace(old,new2)
    old='''  // The register's count, and its view while it is open, follow every poll: the button says
      // `Seeds` and the count, and is named by the count in words (450 R5).'''
    new3='''  // The register's count, and its view while it is open, follow every poll: the button says
      // `Seeds` and the count of seeds not started, and is named by it in words (450 R5, 675 R11).'''
    assert s.count(old)==1; s=s.replace(old,new3)
    old='''function paintSeeds() {
      $("d-doc").replaceChildren(h("div", { class: "seeds-view" }, seedsView(shown.register)));
    }'''
    new4='''// A poll's repaint gives the filter pill that had focus its focus back (675 R12).
    function paintSeeds() {
      const had = $("d-doc").contains(document.activeElement) ? document.activeElement.dataset.filter : null;
      $("d-doc").replaceChildren(h("div", { class: "seeds-view" }, seedsView(shown.register)));
      const back = had ? $("d-doc").querySelector(`[data-filter="${CSS.escape(had)}"]`) : null;
      if (back) back.focus();
    }'''
    assert s.count(old)==1; s=s.replace(old,new4)
    old='''.seed-row.next-up { border-left: 3px solid var(--accent); background: var(--ready-bg); }
    '''
    new5='''.seed-row.next-up { border-left: 3px solid var(--accent); background: var(--ready-bg); }
    .seed-row .unranked { padding: 0 6px; border: 1px solid var(--line); border-radius: 99px; }
    '''
    assert s.count(old)==1; s=s.replace(old,new5)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "seed-waiting" scripts/board.html; timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "theme_heading_counts or opens_on_what_has_not or waiting_row_sits or held_row_says or unranked_row or empty_filters or filter_picked or copy_button or leads_with_its_kind" 2>&1 | grep -E "^(E  |FAILED|[0-9]+ (passed|failed))" | head -30
Exit: 0
Stages: 0 0 0
Output:
    9 passed, 759 deselected in 0.85s

### Call 39

Command:
    grep -rn "Not taken\|open seed\|data-filter=\"free\|'free'\|\"free\"\|seed-waiting\|Ready to build [0-9]\|Needs a decision [0-9]" tests/ scripts/board.html | grep -v "test_next_up" | head -20; timeout 800 uv run --group dev pytest -q -p no:randomly -n 1 tests/test_board.py 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_board_browser.py:670:        assert page.locator("#d-doc .seed-waiting").count() == (key == "all"), key
    tests/test_board_browser.py:671:    assert 'After: "Reopen saved drafts"' in page.locator("#d-doc .seed-waiting").inner_text()
    tests/test_board.py:5834:    assert _text(button) == "Seeds1" and button["attrs"]["aria-label"] == "1 open seed"
    tests/test_board.py:7926:        assert not _classed(view, "seed-waiting"), "no Waiting section"
    tests/test_board.py:7970:    """675 R13: Not started, with every open seed held, says nothing is left to start and points
    tests/test_board.py:7972:    register says it has no open seeds under every filter."""
    tests/test_board.py:7986:    assert said == [["nothing left to start: In progress shows what holds each open seed"],
    tests/test_board.py:7987:                    ["nothing in progress"], ["no open seeds"], ["no open seeds"],
    tests/test_board.py:7988:                    ["no open seeds"]], said  # fmt: skip
    tests/test_gate_queue.py:1539:        ({"wait": {"kind": "short", "need": -1, "free": 2}}, "wait"),
    tests/test_gate_queue.py:1540:        ({"wait": {"kind": "short", "need": True, "free": 2}}, "wait"),
    tests/test_gate_queue.py:1541:        ({"wait": {"kind": "short", "need": float("nan"), "free": 2}}, "wait"),
    tests/test_gate_queue.py:1542:        ({"wait": {"kind": "short", "need": 3, "free": 2.5}}, "wait"),
    tests/test_gate_queue.py:1586:    ({"cause": "cpu", "wait": {"kind": "short", "need": 3, "free": 1}}, "cores reserved"),
    tests/test_gate_queue.py:1588:    ({"wait": {"kind": "short", "need": 3, "free": 1}}, "cause unknown"),
    FAILED tests/test_board.py::test_the_board_writes_nothing - assert (5 == 4)
    FAILED tests/test_board.py::test_the_board_fixture_shows_every_card_state - a...
    FAILED tests/test_board.py::test_the_count_opens_the_seeds_view_and_drafts_lead_designing
    FAILED tests/test_board.py::test_the_seeds_view_and_a_seed_card_are_built_from_their_fields
    4 failed, 677 passed, 87 skipped in 148.82s (0:02:28)

### Call 40

Command:
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "writes_nothing or shows_every_card_state or count_opens_the_seeds_view or built_from_their_fields" 2>&1 | grep -E "^E  |test_board.py:[0-9]+: " | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       assert (5 == 4)
    tests/test_board.py:745: AssertionError
    E       assert (4 == 3)
    tests/test_board.py:2232: AssertionError
    E       AssertionError: assert ('Seeds1' == 'Seeds1'
    E
    E           Seeds1 and '1 seed not started' == '1 open seed'
    E
    E         - 1 open seed
    E         + 1 seed not started)
    tests/test_board.py:5834: AssertionError
    E       AssertionError: the group's waiting seeds
    E       assert ('Waiting' in 'Not started 3In progress 0All 3Next up, as status ranks it: 2026-11-02-1 Drafts lose their title/sdlc:intent 2026-11-...· low 2026-11-03-1 Document it4d oldAfter: "Reopen saved drafts"as one change: /sdlc:inten
    tests/test_board.py:5870: AssertionError

### Call 41

Command:
    sed -n 725,750p tests/test_board.py; sed -n 2215,2236p tests/test_board.py; sed -n 5820,5880p tests/test_board.py
Exit: 0
Output:
            {"reg": reg, "draft": draft},
        )
        rows = [n for n in _nodes(view, "li") if "seed-row" in n["attrs"].get("class", "")]
        marked = [(r["attrs"]["class"], r["attrs"].get("aria-current"), _text(r)[:6]) for r in rows]
        assert marked == [("seed-row next-up", "true", "next: "), ("seed-row", None, "idea 2"),
                          ("seed-row", None, "bug · ")], marked  # fmt: skip
        facts = [_text(s) for s in _nodes(rows[1], "span") if not s["attrs"]]
        assert facts == ["priority 2", "5d old", "Issue: #12", 'After: "Name the draft helper"']
        said = _text(view)
        assert "as one change: /sdlc:intent pay down the [drafts] nits" in said, said
        assert "Waiting" in said and "Document it" in said, "the group's waiting seeds"
        assert "Next up, as status ranks it: 2026-11-02-1 Drafts lose their title" in said
        assert [(n["attrs"]["class"], _text(n)) for n in problem] == [
            ("reg-problem", "the register won't read")
        ]  # fmt: skip
        assert seed["attrs"] == {"class": "card seed", "data-seed": "2026-11-02-1"}
        assert _text(seed) == (
            "2026-11-02-1, 2026-11-05-1seedT2Drafts lose their titlethe spec-writer is running · "
            "1m so far"
        ), _text(seed)

### Call 42

Command:
    python3 - <<'EOF'
    p='tests/test_board.py'
    s=open(p).read()
    reps=[('''    # 455 R2: the count is what can start now, the waiting seed left out.
        assert st["register"]["count"] == 4 and len(st["seed_drafts"]) == 2''',
    '''    # 675 R6: the count is every open entry nothing holds, the waiting seed included.
        assert st["register"]["count"] == 5 and len(st["seed_drafts"]) == 2'''),
    ('''    # 455 R2: what can start now: the waiting idea is left out of the count.
        assert st["register"]["count"] == 3 and st["register"]["next"]["id"] == "2026-11-02-1"''',
    '''    # 675 R6: every open entry nothing holds: the waiting idea is counted.
        assert st["register"]["count"] == 4 and st["register"]["next"]["id"] == "2026-11-02-1"'''),
    ('''    assert _text(button) == "Seeds1" and button["attrs"]["aria-label"] == "1 open seed"''',
    '''    assert _text(button) == "Seeds1" and button["attrs"]["aria-label"] == "1 seed not started"'''),
    ('''    assert "Waiting" in said and "Document it" in said, "the group's waiting seeds"''',
    '''    assert "Document it" in said, "the group's waiting seeds, in the group (675 R8)"'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "writes_nothing or shows_every_card_state or count_opens_the_seeds_view or built_from_their_fields" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .....                                                                    [100%]
    5 passed, 763 deselected in 3.91s

### Call 43

Command:
    grep -n "inbox\|\[idea\]\|\[bug\]\|\[nit\]\|After:\|seeds/" tests/fixtures/board/build.sh | head -30; sed -n 455,475p tests/test_board_browser.py; uv run --group dev python -c "import playwright; print('ok')" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    @pytest.mark.browser
    def test_the_header_reads_in_order(board_url, chromium) -> None:
        """450 R5, 455 R3, R10: the header's Seeds button first, named by its count; the repo over its
        open count; a link per state, Needs you first, each with its column's count and its anchor,
        Needs you's and Stalled's the attention band; then the collapse and theme switches."""
        root, url = board_url
        page = chromium.new_page()
        st = _loaded(page, url)
        kids = page.evaluate(
            "() => [...document.querySelector('header').children].map((n) => n.id || n.className)"
        )
        assert kids == ["seeds", "where", "states", "collapse-all", "theme"], kids
        assert page.get_by_role("button", name="3 open seeds").count() == 1
        assert page.locator("#seeds").inner_text().split() == ["Seeds", "3"]
        open_count = sum(c["stage"] not in ("shipped", "dropped") for c in st["changes"])
        # 455 R3: the open count alone, never the base branch.
        assert page.locator("#totals").inner_text() == f"{open_count} open"
        counts = _counts(st)
    ok

### Call 44

Command:
    cat tests/fixtures/board/changes/inbox.md; sed -n 36,60p tests/fixtures/board/build.sh
Exit: 0
Output:
    if [ -f "$changes/seed-entry.md" ]; then
      seed=.sdlc/reports/seeds/2026-11-20-1
      mkdir -p "$seed/runs"
      printf '*\n' > .sdlc/reports/.gitignore
      cp "$changes/seed-entry.md" "$seed/entry.md"
      cp "$changes/seed-intent.md" "$seed/intent.md"
      printf 'fixture-spec-session\n' > "$seed/runs/spec-writer.sessions"
    fi

    # A gate record a change carries (`build/round-<n>.gate.md`, `build/land-<n>.gate.md`) is vouched
    # in the factory's records ledger, as the factory vouches each one it writes: a line of its change,
    # its path in the folder and its text's sha256.
    ledger="$(g rev-parse --path-format=absolute --git-common-dir)/sdlc-factory-records.jsonl"
    digest() {
      if command -v sha256sum > /dev/null 2>&1; then sha256sum "$1"; else shasum -a 256 "$1"; fi |
        cut -d ' ' -f 1
    }

    for src in "$changes"/[0-9]*-*/; do
      name=$(basename "$src")

### Call 45

Command:
    python3 - <<'EOF'
    p='tests/test_board_browser.py'
    s=open(p).read()
    reps=[('''    # 450 R5: the button says `Seeds` and the count, and is named by the count in words.
        page.wait_for_function(
            "() => /open seed/.test(document.getElementById('seeds').getAttribute('aria-label'))"
        )
        # 455 R2: what can start now, the waiting idea left out.
        assert count.get_attribute("aria-label") == "3 open seeds"''',
    '''    # 450 R5: the button says `Seeds` and the count, and is named by the count in words.
        page.wait_for_function(
            "() => /not started/.test(document.getElementById('seeds').getAttribute('aria-label'))"
        )
        # 675 R11: every open entry nothing holds, the waiting idea counted.
        assert count.get_attribute("aria-label") == "4 seeds not started"'''),
    ('''    # 661: it opens on Not taken, counted as the button is; a waiting seed shows under All.
        assert page.locator('#d-doc [aria-pressed="true"]').inner_text() == "Not taken 3"
        page.locator('#d-doc [data-filter="all"]').click()
        assert 'After: "Reopen saved drafts"' in page.locator("#d-doc").inner_text()''',
    '''    # 675 R7, R8: it opens on Not started, counted as the button is, a waiting seed among them.
        assert page.locator('#d-doc [aria-pressed="true"]').inner_text() == "Not started 4"
        assert 'After: "Reopen saved drafts"' in page.locator("#d-doc").inner_text()
        page.locator('#d-doc [data-filter="all"]').click()
        assert 'After: "Reopen saved drafts"' in page.locator("#d-doc").inner_text()'''),
    ('''    assert page.get_by_role("button", name="3 open seeds").count() == 1
        assert page.locator("#seeds").inner_text().split() == ["Seeds", "3"]''',
    '''    assert page.get_by_role("button", name="4 seeds not started").count() == 1
        assert page.locator("#seeds").inner_text().split() == ["Seeds", "4"]'''),
    ('''    """450 R10: the register opens from the left; its pills show every seed, those ready to build
        or those needing a decision, by `status`'s groups, the waiting seeds under All alone, and the
        pill chosen holds across a poll; Next up is boxed with a copy button."""''',
    '''    """450 R10, 675 R7, R12: the register opens from the left; its pills show the seeds not
        started, those in progress and every seed, a waiting seed in its theme's group, and the pill
        chosen holds across a poll; Next up is boxed with a copy button."""'''),
    ('''    rows = [r for g in st["register"]["groups"] for r in g["items"]]
        for key in ("ready", "decide", "all"):
            page.locator(f'[data-filter="{key}"]').click()
            assert page.locator(f'[data-filter="{key}"]').get_attribute("aria-pressed") == "true"
            want = [r["id"] for r in rows if key == "all" or r["group"] == key]
            assert want, key
            got = page.locator("#d-doc .seed-group .seed-row .seed-id").all_inner_texts()
            assert got == want, (key, got)
            assert page.locator("#d-doc .seed-waiting").count() == (key == "all"), key
        assert 'After: "Reopen saved drafts"' in page.locator("#d-doc .seed-waiting").inner_text()

        page.locator('[data-filter="decide"]').click()
        old = page.locator('[data-filter="decide"]').element_handle()''',
    '''    rows = [r for g in st["register"]["groups"] for r in [*g["items"], *g["waiting"], *g["held"]]]
        for key in ("not-started", "in-progress", "all"):
            page.locator(f'[data-filter="{key}"]').click()
            assert page.locator(f'[data-filter="{key}"]').get_attribute("aria-pressed") == "true"
            want = [r["id"] for r in rows
                    if key == "all" or (key == "in-progress") == bool(r.get("taken_by"))]  # fmt: skip
            got = page.locator("#d-doc .seed-group .seed-row .seed-id").all_inner_texts()
            assert got == want, (key, got)
            assert page.locator("#d-doc .seed-waiting").count() == 0, key
        assert page.locator("#d-doc .empty").count() == 0
        page.locator('[data-filter="in-progress"]').click()
        assert page.locator("#d-doc .empty").inner_text() == "nothing in progress"

        old = page.locator('[data-filter="in-progress"]').element_handle()'''),
    ('''    page.wait_for_function("(el) => !el.isConnected", arg=old)
        assert page.locator('[data-filter="decide"]').get_attribute("aria-pressed") == "true"''',
    '''    page.wait_for_function("(el) => !el.isConnected", arg=old)
        assert page.locator('[data-filter="in-progress"]').get_attribute("aria-pressed") == "true"
        assert page.evaluate("() => document.activeElement.dataset.filter") == "in-progress"'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 800 uv run --group dev pytest -q -p no:randomly -m browser tests/test_board_browser.py -k "register_count_opens or filters_from_the_left or header_reads_in_order" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    ...                                                                      [100%]
    3 passed, 21 deselected in 13.61s

### Call 46

Command:
    git grep -n "Not taken\|startable\|Ready to build\|Needs a decision\|waiting on earlier\|Waiting\b" -- docs README.md skills plugins/factory/README.md plugins/factory/skills AGENTS.md .sdlc/*.md | grep -v "^.sdlc/work" | head -40
Exit: 0
Stages: 0 0 0
Output:
    docs/REFERENCE.md:1285:under *Needs a decision* that have no `Priority:` line, with their milestone, cost, value and age,
    docs/REFERENCE.md:1569:**Ready to build**, what a person or a review already weighed, and the last two **Needs a
    docs/REFERENCE.md:1910:`next_up.startable`, while the themes `/sdlc:status` prints still list every open seed), and a click on it opens the register in a
    docs/REFERENCE.md:1912:with its count, are `Not taken`, where it opens, the seeds the button counts, the count the same (when a change
    docs/REFERENCE.md:1914:`All`; and `Ready to build` and `Needs a decision`, the seeds of that group, a nit counted ready.
    docs/REFERENCE.md:1922:`Waiting` section lists the seeds still waiting on another, with no copy button. A seed group `/sdlc-factory:build <register id>` is drafting before
    docs/REFERENCE.md:1931:next step, on hover over its Waiting on others row and as `/sdlc:status`'s `→` line, is `waits on 288, 290 to land, then
    docs/REFERENCE.md:2042:Waiting on others, shown only while a change waits on another, is one row per such change: `018
    plugins/factory/README.md:789:  third part, Waiting on others, lists each change that waits
    skills/idea/groom.md:30:with their counts, `unranked` (status's *Needs a decision*, less any with a priority) and
    skills/idea/groom.md:102:## 6. Needs a decision
    skills/status/SKILL.md:99:seeds, nits), then **`Needs a decision`**, the seeds no one has ranked, its low ones counted
    skills/status/SKILL.md:257:10. The first `Ready to build` line, else the first `Needs a decision` line — its own command, then

### Call 47

Command:
    sed -n 1560,1590p docs/REFERENCE.md; echo ----; sed -n 1904,1928p docs/REFERENCE.md; echo ----; sed -n 90,110p skills/status/SKILL.md
Exit: 0
Output:
    **`■ Next up` is what comes after the open changes**, so you never need `.sdlc/work/inbox.md`, the nits
    register or the direction doc to answer "what's next". The script collects candidates from them
    and orders them by a fixed rule: entries marked `Priority: high` first (`priority high · …`), then
    `bug` entries, then each open milestone's next grouped seed (`M1 (…)`), then the next seed in a
    series (`next in series after "…"`), then cost-`S` nits by theme (`nits`), then every other idea
    (`idea`), and entries marked `Priority: low` last. The list comes in two groups: **`Ready to
    build`**, what a person or a review already weighed (marked high, bugs, milestone and series
    seeds, nits), then **`Needs a decision`**, the seeds no one has ranked, its low ones counted
    (`(16 low)`): whether those are worth building at all is the person's call, never yours. Ten
    lines are shown across both, ready first, each with its reason, its
    `[theme]` when it has one, and the command that starts it: `/sdlc-factory:build` with the entry's
    id when the factory is enabled, which opens and builds it behind one question, else `/sdlc:intent`
    with it; a seed neither can open names its fix instead (`/sdlc:setup`, or the entry's `Issue:`
    line to fix), and one another seed's draft holds says `held by seed <lead>'s draft`, which is no
    command to recommend: recommend the lead's line instead, which takes the whole draft. `status
    --all` lists every candidate, grouped by theme, and under a theme holding two or more open
    entries, one an idea or a bug, the command that takes them as one change (less what a draft or an
    open change already takes). Recommend the command `status` names, as printed, never one you
    choose. A seed already being built, or waiting on

### Call 48

Command:
    sed -n 110,118p skills/status/SKILL.md; sed -n 1590,1596p docs/REFERENCE.md; grep -n "Seeds\b\|Not taken\|seed filter\|filters" docs/FEATURES.md docs/PROCESS.md | head
Exit: 0
Stages: 0 0
Output:
    choose. A seed already being built, or waiting on
    an earlier seed in its series, is left out; the counts of those waiting and of those being built
    come after the list, and `status --all` lists each one being built with the change that builds it.
    `Themes:` counts the open entries of each theme by kind, best-ranked theme first and `(no theme)`
    last: a theme is work that can be taken on together. `/sdlc:idea --groom` proposes a theme for
    every idea and bug with none, so `(no theme)` waits for the next groom. The lines below say which milestone has
    nothing left in its groups, and which `After:` lines can never be met (`⚠`).

    **The `~` markers in the artifact column are load-bearing.** `sdlc.py new --tier 2` scaffolds
    with the best-ranked line first and `(no theme)` last, then how many seeds wait on an `After:`.
    An open milestone whose grouped changes and seeds are all closed says so, for `/sdlc:retro` to
    settle, and an `After:` line that can never be met (it names nothing, or seeds that wait on each
    other) is a `⚠`, never a `vet` problem.

    Each open change's line ends with when it was last touched: its branch's own last commit, or the
    newest file its worktree has changed. One untouched for a day is `quiet`, and `/sdlc:status`
    docs/FEATURES.md:229:- **`Sdlc-Seeds`**: on a retrospective with the register on GitHub issues, the seeds it filed (`none` with none), which the next retrospective's follow-through reads, since the commit holds no register; none on a file r

### Call 49

Command:
    git grep -n "next_up\b\|next_up\.\|next_up'" -- docs README.md skills plugins/factory/README.md plugins/factory/skills | head
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1535:hold it until they land. `status --json` gives each idea's and bug's standing as `next_up.seeds`,
    docs/REFERENCE.md:1910:`next_up.startable`, while the themes `/sdlc:status` prints still list every open seed), and a click on it opens the register in a
    plugins/factory/README.md:1944:**What it takes.** The register's ready seeds within the bounds and the goal, in `next_up`'s order,
    skills/intent/SKILL.md:63:Read `next_up.seeds`, keyed by id. It covers ideas and bugs only: an id the register holds as a

### Call 50

Command:
    sed -n 1530,1540p docs/REFERENCE.md
Exit: 0
Output:
    `.sdlc/work/inbox.md` feed it: `[bug]` in place of `[idea]` marks something already broken, and an
    `After: <id>, <id>` line in a seed's body makes it wait while any seed it names is still in the
    register and not being built (a change at `stage: dropped` builds nothing). Once every seed it
    names is taken by an open change, it can be opened, by `/sdlc-factory:build <id>` or
    `/sdlc:intent <id>`, with those changes' numbers on its `depends_on:`, and the factory offers to
    hold it until they land. `status --json` gives each idea's and bug's standing as `next_up.seeds`,
    by id: its `state` (`ready`, `waiting` or `building`), the `change` taking it, each `After:` seed
    with its `id`, `title`, whether it is still `open` and the `change` taking it, and `depends_on`,
    those changes' numbers. An idea or a bug may also carry a `Theme:` line, as every nit
    does, a `Priority: high|med|low` line (`vet` reports any other word, and a `Priority:` on a
    nit, whose `Cost:` and `Value:` rank it), and an `Origin: host` line when it was found using the

### Call 51

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    reps=[
    ('''those changes' numbers. An idea or a bug may also carry a `Theme:` line, as every nit''',
    '''those changes' numbers; beside it, `next_up.not_started` counts the open entries no seed draft
    and no change holds, a waiting one included, and `next_up.in_progress` the rest, the numbers the
    board's Seeds button and `status`'s `Not started` line show. An idea or a bug may also carry a `Theme:` line, as every nit'''),
    ('''An entry with no `Priority:` line, or `med`, ranks as it would with none. The first five rules are''',
    '''Status's first line under `■ Next up` says where the open entries have got to, `Not started: 3 ·
    In progress: 2`: every idea, bug and nit no seed draft and no open change holds, a waiting one
    included, then the rest, the same count as the board's Seeds button.
    An entry with no `Priority:` line, or `med`, ranks as it would with none. The first five rules are'''),
    ('''with the best-ranked line first and `(no theme)` last, then how many seeds wait on an `After:`.
    An open milestone''',
    '''with the best-ranked line first and `(no theme)` last, then how many seeds wait on an `After:`,
    which `status --all` names, each `<id> <title> — waits on <ids>`.
    An open milestone'''),
    ('''header's Seeds button counts the seeds you could start now (each ready idea and bug, and each
    open nit, that no change holds, whether open or shipped and not yet closed: `status --json`'s
    `next_up.startable`, while the themes `/sdlc:status` prints still list every open seed), and a click on it opens the register in a
    drawer from the left as `status --all` ranks and groups it, never ranked again. Its filters, each
    with its count, are `Not taken`, where it opens, the seeds the button counts, the count the same (when a change
    or a draft holds every open seed, it says nothing is free to start and points to `All`);
    `All`; and `Ready to build` and `Needs a decision`, the seeds of that group, a nit counted ready.
    The filter you pick holds until the page reloads.''',
    '''header's Seeds button counts the seeds not started (each idea, bug and nit in the register that
    no seed draft and no change holds, whether open or shipped and not yet closed, a seed waiting on
    another included: `status --json`'s `next_up.not_started`, the number `/sdlc:status` prints on
    its `Not started` line), and a click on it opens the register in a
    drawer from the left as `status --all` ranks and groups it, never ranked again. Its three filters
    ask one question, where each seed has got to, each with its count: `Not started`, where it opens,
    the seeds the button counts (when a change or a draft holds every open seed, it says nothing is
    left to start and points to `In progress`); `In progress`, each seed a seed draft or a change
    holds (`nothing in progress` when none is); and `All`, the two together.
    The filter you pick holds until the page reloads.'''),
    ('''its own tint), then its id, cost, priority, age, `Issue:` and `After:` lines and the command that
    starts it with a copy button, or, for a seed a change or a seed draft holds, `held by` what holds
    it and nothing to copy, the one recommended marked, and the command that takes a theme as one
    change; under `All`, a
    `Waiting` section lists the seeds still waiting on another, with no copy button. A seed group''',
    '''its own tint), then its id, an `unranked` tag on a seed no one has ranked (one `status` puts under
    *Needs a decision* with no `Priority:` line), its cost, priority, age, `Issue:` and `After:` lines
    and the command that starts it with a copy button; a seed waiting on another sits in its theme
    with `waits on` the seeds it waits on, and a seed a change or a seed draft holds says `held by`
    what holds it, both with nothing to copy. The one recommended is marked, and the command that
    takes a theme as one change follows its seeds, but under `In progress`. A seed group'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:60]; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)

    p='skills/status/SKILL.md'
    s=open(p).read()
    a='''and orders them by a fixed rule: entries marked `Priority: high` first (`priority high · …`), then'''
    b='''and orders them by a fixed rule, after one line saying where the register's entries have got to,
    `Not started: <n> · In progress: <m>` (the board's Seeds count, a waiting seed included, then
    those a seed draft or a change holds): entries marked `Priority: high` first (`priority high · …`), then'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''come after the list, and `status --all` lists each one being built with the change that builds it.'''
    b='''come after the list, and `status --all` lists each one being built with the change that builds it
    and each one waiting with what it waits on (`<id> <title> — waits on <ids>`).'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    git diff --stat
Exit: 0
Output:
     docs/REFERENCE.md           |  37 +++++----
     scripts/board.html          |  60 ++++++++------
     scripts/board.py            |  13 +--
     scripts/sdlc.py             |  67 ++++++++++++---
     skills/status/SKILL.md      |   7 +-
     tests/test_board.py         | 198 ++++++++++++++++++++++++++++++++++----------
     tests/test_board_browser.py |  41 ++++-----
     tests/test_next_up.py       | 182 +++++++++++++++++++++++++++++++++++++++-
     8 files changed, 477 insertions(+), 128 deletions(-)

### Call 52

Command:
    python3 - <<'EOF'
    p='skills/status/SKILL.md'
    s=open(p).read()
    a='''and orders them by a fixed rule, after one line saying where the register's entries have got to,
    `Not started: <n> · In progress: <m>` (the board's Seeds count, a waiting seed included, then
    those a seed draft or a change holds): entries marked `Priority: high` first (`priority high · …`), then'''
    b='''and orders them by a fixed rule: entries marked `Priority: high` first (`priority high · …`), then'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''register or the direction doc to answer "what's next". The script'''
    b='''register or the direction doc to answer "what's next". Its first line says where the register's
    entries have got to, `Not started: <n> · In progress: <m>`: the board's Seeds count, a waiting
    seed included, then those a seed draft or a change holds. The script'''
    assert s.count(a)==1, 'x'; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    git diff skills/status/SKILL.md
Exit: 0
Output:
     above. An escalated change it leaves out has had every question answered and is ready to land.

     **`■ Next up` is what comes after the open changes**, so you never need `.sdlc/work/inbox.md`, the nits
    -register or the direction doc to answer "what's next". The script collects candidates from them
    +register or the direction doc to answer "what's next". Its first line says where the register's
    +entries have got to, `Not started: <n> · In progress: <m>`: the board's Seeds count, a waiting
    +seed included, then those a seed draft or a change holds. The script collects candidates from them
     and orders them by a fixed rule: entries marked `Priority: high` first (`priority high · …`), then
     `bug` entries, then each open milestone's next grouped seed (`M1 (…)`), then the next seed in a
     series (`next in series after "…"`), then cost-`S` nits by theme (`nits`), then every other idea
    @@ -109,7 +111,8 @@ entries, one an idea or a bug, the command that takes them as one change (less w
     open change already takes). Recommend the command `status` names, as printed, never one you
     choose. A seed already being built, or waiting on
     an earlier seed in its series, is left out; the counts of those waiting and of those being built
    -come after the list, and `status --all` lists each one being built with the change that builds it.
    +come after the list, and `status --all` lists each one being built with the change that builds it
    +and each one waiting with what it waits on (`<id> <title> — waits on <ids>`).
     `Themes:` counts the open entries of each theme by kind, best-ranked theme first and `(no theme)`
     last: a theme is work that can be taken on together. `/sdlc:idea --groom` proposes a theme for
     every idea and bug with none, so `(no theme)` waits for the next groom. The lines below say which milestone has

### Call 53

Command:
    grep -cF '`Waiting`' docs/REFERENCE.md; grep -cF 'Not taken' docs/REFERENCE.md; grep -cF 'next_up.startable' docs/REFERENCE.md; grep -cF 'unranked' docs/REFERENCE.md
Exit: 0
Output:
    0
    0
    0
    2

### Call 54

Command:
    grep -qF '— waits on <ids>' docs/REFERENCE.md && echo ok1; uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -5
Exit: 0
Stages: 0 0
Output:
    ok1
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

### Call 55

Command:
    uv run --quiet --script scripts/sdlc.py accept 675 2>&1 | tail -8; git status --short
Exit: 0
Output:
      "passed": true,
      "timed_out": false,
      "base": "4865507772bb629705263acc414b8e7da16be61b",
      "problems": [],
      "warnings": [
        "checks.md: ## The docs name the new filters and count: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/board.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_board.py
     M tests/test_board_browser.py
     M tests/test_next_up.py
    ?? .sdlc/work/675-seed-filters-say-where-each-seed-is/

### Call 56

Command:
    python3 - <<'EOF'
    p='.sdlc/work/675-seed-filters-say-where-each-seed-is/checks.md'
    s=open(p).read()
    start=s.index('```sh\n')
    end=s.index('```\n', start+6)
    block='''```sh
    S='[[:space:]]+'
    grep -qzE "\\`Not${S}started\\`" docs/REFERENCE.md
    grep -qzE "\\`In${S}progress\\`" docs/REFERENCE.md
    grep -qF 'next_up.not_started' docs/REFERENCE.md
    grep -qF '`unranked`' docs/REFERENCE.md
    grep -qzE "\\`waits${S}on\\`" docs/REFERENCE.md
    grep -qzE "Not${S}started:${S}3" docs/REFERENCE.md
    grep -qzE "<title>${S}—${S}waits${S}on${S}<ids>" docs/REFERENCE.md
    grep -czE "Not${S}taken" docs/REFERENCE.md | grep -qx 0
    grep -cF '`Waiting`' docs/REFERENCE.md | grep -qx 0
    grep -cF 'next_up.startable' docs/REFERENCE.md | grep -qx 0
    grep -qzE "Not${S}started:${S}<n>${S}·${S}In${S}progress:${S}<m>" skills/status/SKILL.md
    grep -qzE "<title>${S}—${S}waits${S}on${S}<ids>" skills/status/SKILL.md
    grep -qF '`not_started`' scripts/board.py
    grep -czE "is${S}its${S}\\`startable\\`" scripts/board.py | grep -qx 0
    '''
    s=s[:start]+block+s[end:]
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n '/```sh/,/```$/p' .sdlc/work/675-seed-filters-say-where-each-seed-is/checks.md; uv run --quiet --script scripts/sdlc.py accept 675 2>&1 | grep -E '"passed"|warnings|greps|problems' 
Exit: 0
Stages: 0 0
Output:
    S='[[:space:]]+'
    grep -qzE "\`Not${S}started\`" docs/REFERENCE.md
    grep -qzE "\`In${S}progress\`" docs/REFERENCE.md
    grep -qF 'next_up.not_started' docs/REFERENCE.md
    grep -qF '`unranked`' docs/REFERENCE.md
    grep -qzE "\`waits${S}on\`" docs/REFERENCE.md
    grep -qzE "Not${S}started:${S}3" docs/REFERENCE.md
    grep -qzE "<title>${S}—${S}waits${S}on${S}<ids>" docs/REFERENCE.md
    grep -czE "Not${S}taken" docs/REFERENCE.md | grep -qx 0
    grep -cF '`Waiting`' docs/REFERENCE.md | grep -qx 0
    grep -cF 'next_up.startable' docs/REFERENCE.md | grep -qx 0
    grep -qzE "Not${S}started:${S}<n>${S}·${S}In${S}progress:${S}<m>" skills/status/SKILL.md
    grep -qzE "<title>${S}—${S}waits${S}on${S}<ids>" skills/status/SKILL.md
    grep -qF '`not_started`' scripts/board.py
    grep -czE "is${S}its${S}\`startable\`" scripts/board.py | grep -qx 0
    ```
          "passed": true,
      "passed": true,
      "problems": [],
      "warnings": []

### Call 57

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py --help 2>&1 | tr ',' '\n' | grep -i "check\|accept" | head
Exit: 0
Stages: 0 0 0 0
Output:
    check
    precheck
    land-check
    accept
    check
    precheck
    land-check
    accept
        spike               a spike on an open seed in a throwaway checkout of the
     --check

### Call 58

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py precheck --help 2>&1 | head -15
Exit: 0
Stages: 0 0
Output:
    usage: factory.py precheck [-h] id

    positional arguments:
      id

    options:
      -h, --help  show this help message and exit

### Call 59

Command:
    grep -n "def cmd_precheck" -A25 plugins/factory/scripts/factory.py | head -40
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 60

Command:
    grep -rn "def cmd_precheck\|\"precheck\"" plugins/factory/scripts/*.py | head -5
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:297:    "urgent", "restart", "upgrade", "move", "rewrite", "precheck",
    plugins/factory/scripts/factory.py:7190:BUSY_STEPS = ("agent", "gate", "check", "precheck")
    plugins/factory/scripts/factory.py:9639:    "amend", "rewrite", "upgrade", "spec", "parked", "direct", "precheck", "handback", "done",
    plugins/factory/scripts/factory.py:9643:    "agent", "gate", "check", "precheck", "tell", "move", "amend", "rewrite", "upgrade",
    plugins/factory/scripts/factory.py:13625:    "precheck",

### Call 61

Command:
    sed -n 13615,13640p plugins/factory/scripts/factory.py; grep -rn "def _precheck\|def precheck\|read_only_check\|def check_refusal\|def _check_refused" plugins/factory/scripts/*.py scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    @command(
        "precheck",
        "run a change's read-only acceptance checks before stage test, or hold them; at stage build",
        arg("id"),
    )
    def cli_precheck(root: Path, args) -> int:
        return landing.cmd_precheck(root, args.id)


    def _before_commit(folder: Path) -> bool:
        """Whether the landing hasn't committed the change yet: it is still at `stage: test`."""
        meta = run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        return meta.get("stage") == "test"


    def _note_line(folder: Path, line_re: re.Pattern, line: str) -> None:
        """Set `line` in `findings.md`'s note, by line: in place of the one `line_re` reads, else after
    plugins/factory/scripts/run_state.py:159:def prechecked(root: Path, folder: Path) -> bool:

### Call 62

Command:
    grep -n "def cmd_precheck" -A30 plugins/factory/scripts/landing.py | grep -n "read_only\|refus\|safe\|def \|factory\.\w*(" | head -20
Exit: 0
Stages: 0 0 0
Output:
    1:2574:def cmd_precheck(root: Path, ident: str) -> int:
    4:2577-    check passes `read_only_command()`, run them through `sdlc.py accept`, as `factory.py
    5:2578-    accept` does (`factory._accept_attempt()`), and record the `PASS` or `FAIL` attempt on
    6:2579-    `factory.accept_build()`, holding an accept's weight in the machine's pool while they run
    12:2585-    for a refusal, nothing written."""
    13:2586-    folder, refusal = factory.find_change(root, ident)
    14:2587-    if refusal:
    15:2588-        return factory.emit({"refusals": [refusal]}, 1)
    18:2591-    path = factory.accept_path(folder)
    23:2596-    elif factory.read_decision(folder)[0] is None:
    28:2601-        why = factory._unvouched_refusal(root, folder, path)
    30:2603-        return factory.emit({**out, "refusals": [why]}, 1)

### Call 63

Command:
    grep -n "def read_only_command\|def _checks_read_only\|def checks_unattended\|read_only_command(" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    5721:    """Each of change `folder`'s acceptance checks `landing.read_only_command()` refuses, as the
    5735:        if why := landing.read_only_command(command, root):
    11095:    checks' read-only list (`landing.read_only_command()`), or `sed -n` printing lines by number
    11132:            elif landing.read_only_command(shlex.join(words), here):

### Call 64

Command:
    sed -n 5715,5745p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return []
        code, found, _ = _sdlc(["checks", folder.name], root)
        if code or found is None:
            return None
        out = []
        for check in found.get("checks") or []:
            command = str(check.get("command") or "")
            if NAMES_BASE_RE.search(command):
                continue
            if why := landing.read_only_command(command, root):
                out.append({"name": check.get("name"), "command": command,
                            "why": _placeholders(" ".join(why.split()), root)})  # fmt: skip
        return out


    def record_off_list(root: Path, folder: Path, n: int) -> list[str]:
        """Write round `n`'s off-list record, vouched, one JSON line a check `off_list_checks()`
        gives, and return their names; with none, or checks that can't be read, remove any record
        of the round instead, so the loop reads none and goes on as before (652 R4)."""
        path = off_list_path(folder, n)

### Call 65

Command:
    cat > /tmp/675_offlist.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    root = Path.cwd()
    spec = importlib.util.spec_from_file_location("factory_675", root / "plugins/factory/scripts/factory.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    print(m.off_list_checks(root, root / ".sdlc/work/675-seed-filters-say-where-each-seed-is"))
    EOF
    uv run --group dev python /tmp/675_offlist.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    [{'name': 'The docs name the new filters and count', 'command': 'S=\'[[:space:]]+\'\ngrep -qzE "\\`Not${S}started\\`" docs/REFERENCE.md\ngrep -qzE "\\`In${S}progress\\`" docs/REFERENCE.md\ngrep -qF \'next_up.not_started\' docs/REFERENCE.md\

### Call 66

Command:
    python3 - <<'EOF'
    p='.sdlc/work/675-seed-filters-say-where-each-seed-is/checks.md'
    s=open(p).read()
    start=s.index('```sh\n')
    end=s.index('```\n', start+6)
    W='[[:space:]]+'
    block=f'''```sh
    grep -qzE '`Not{W}started`' docs/REFERENCE.md
    grep -qzE '`In{W}progress`' docs/REFERENCE.md
    grep -qF 'next_up.not_started' docs/REFERENCE.md
    grep -qF '`unranked`' docs/REFERENCE.md
    grep -qzE '`waits{W}on`' docs/REFERENCE.md
    grep -qzE 'Not{W}started:{W}3' docs/REFERENCE.md
    grep -qzE '<title>{W}—{W}waits{W}on{W}<ids>' docs/REFERENCE.md
    grep -czE 'Not{W}taken' docs/REFERENCE.md | grep -qx 0
    grep -cF '`Waiting`' docs/REFERENCE.md | grep -qx 0
    grep -cF 'next_up.startable' docs/REFERENCE.md | grep -qx 0
    grep -qzE 'Not{W}started:{W}<n>{W}·{W}In{W}progress:{W}<m>' skills/status/SKILL.md
    grep -qzE '<title>{W}—{W}waits{W}on{W}<ids>' skills/status/SKILL.md
    grep -qF '`not_started`' scripts/board.py
    grep -czE 'is{W}its{W}`startable`' scripts/board.py | grep -qx 0
    '''
    s=s[:start]+block+s[end:]
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev python /tmp/675_offlist.py 2>&1 | tail -2; uv run --quiet --script scripts/sdlc.py accept 675 2>&1 | grep -E '"passed"|"warnings"|greps' 
Exit: 0
Stages: 0 0
Output:
    []
          "passed": true,
      "passed": true,
      "warnings": []

### Call 67

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_next_up.py::test_not_started_counts_waiting_seeds_and_leaves_out_held_ones 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 7
    E       assert 7 == 8
    1 failed in 0.26s

### Call 68

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_next_up.py::test_every_open_entry_is_not_started_or_in_progress 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'2026-10-01-1': (None, None), '2026-10-07-1': ('011-tidy', None), '2026-10-08-1': ('012-fix', None), '2026-10-02-1': (None, ['2026-10-01-1', '"Loose idea"']), ...}
    E       assert {'2026-10-01-...idea"']), ...} == {'2026-10-01-...nc', []), ...}
    E

### Call 69

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_next_up.py::test_every_open_entry_is_not_started_or_in_progress 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'2026-10-01-1': (None, None), '2026-10-07-1': ('011-tidy', None), '2026-10-08-1': ('012-fix', None), '2026-10-02-1': (None, ['2026-10-01-1', None]), ...}
    E       assert {'2026-10-01-..., None]), ...} == {'2026-10-01-...nc', []), ...}
    E
    E         Omitting 8 identical items, use -vv to show
    E         Differing items:
    E         {'2026-10-02-1': (None, ['2026-10-01-1', None])} != {'2026-10-02-1': (None, ['2026-10-01-1', '"Loose idea"'])}

### Call 70

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_next_up.py::test_status_json_carries_where_each_seed_has_got_to 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'not_started'
    1 failed in 0.28s

### Call 71

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_next_up.py::test_status_json_carries_where_each_seed_has_got_to 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'items': [{'rule': 'idea', 'label': 'idea', 'title': 'Sync drafts', 'id': '2026-10-03-1', ...}], 'warnings': [], 'see...ends_on': []}, '2026-10-03-1': {'state': 'ready', 'change': None, 'after': [], 'depends_on': []
    E       assert (None, 1) == (2, 1)
    E

### Call 72

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_waiting_seed_counts_while_the_rest_are_held 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 0
    E       assert 0 == 1
    1 failed in 0.46s

### Call 73

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_drawer_opens_on_what_has_not_started 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [{'tag': 'button', 'attrs': {'type': 'button', 'class': 'pill-btn', 'data-filter': 'not-started', 'aria-pressed': 'tru...', 'attrs': {'type': 'button', 'class': 'pill-btn', 'data-filter': 'all', 'aria-pressed': 'fals
    E       assert ['Not started...s 2', 'All 5'] == ['Not started...s 2', 'All 5']
    E

### Call 74

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_waiting_row_sits_in_its_theme_and_says_what_it_waits_on 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: bug · low 2026-11-03-1 Document it4d oldAfter: "Reopen saved drafts"
    E           assert 'waits on 2026-11-01-1' in 'bug · low 2026-11-03-1 Document it4d oldAfter: "Reopen saved drafts"'
    E            +  where 'bug · low 2026-11-03-1 Document it4d oldAfter: "Reopen saved drafts"' = _text({'tag': 'li', 'attrs': {'class': 'seed-row'}, 'kids': [{'tag': 'span', 'attrs': {'class': 'kind bug'}, 'kids': [{'tag'...': 'span', 'attrs'

### Call 75

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_held_row_says_what_holds_it_under_in_progress_and_all 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: nothing to take as one change
    E       assert 'as one change' not in 'Not started...2026-11-01-1'
    E

### Call 76

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_an_unranked_row_says_so 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [['unranked'], [], ['unranked'], [], [], []]
    E       assert [['unranked']...], [], [], []] == [['unranked']...], [], [], []]
    E

### Call 77

Command:
    timeout 600 uv run --group dev pytest -q -p no:randomly -m browser tests/test_board_browser.py::test_the_register_count_opens_the_seeds_view 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           playwright._impl._errors.TimeoutError: Page.wait_for_function: Timeout 120000ms exceeded.
    1 failed in 122.47s (0:02:02)

### Call 78

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_count_opens_the_seeds_view_and_drafts_lead_designing 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('Seeds1' == 'Seeds1'
    E
    E           Seeds1 and '1 open seed' == '1 seed not started'
    E

### Call 79

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_filter_picked_holds_across_polls_and_reopens 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.13s

### Call 80

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_filter_picked_holds_across_polls_and_reopens 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['not-started', 'in-progress', None, 'in-progress']
    E       assert ['not-started...'in-progress'] == ['not-started...'in-progress']
    E
    E         At index 2 diff: None != 'in-progress'

### Call 81

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_empty_filters_say_why 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [['nothing left to start: In progress shows what holds each open seed'], ['nothing left to start: In progress shows what holds each open seed'], ['no open seeds'], ['no open seeds'], ['no open seeds']]
    E       assert [['nothing le... open seeds']] == [['nothing le... open seeds']]
    E

### Call 82

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_next_up.py::test_status_says_how_many_seeds_are_not_started 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: <tmp>/pytest-of-<user>/pytest-4574/test_status_says_how_many_seed0/repo/.sdlc/work — 0 open, 0 total   today: 2026-12-29
    E
    E         ■ Planned: 0

### Call 83

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_next_up.py::test_status_all_names_each_waiting_seed 2>&1 | grep -E "^E  |passed|failed" | head -2
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: <tmp>/pytest-of-<user>/pytest-4575/test_status_all_names_each_wai0/repo/.sdlc/work — 0 open, 0 total   today: 2026-12-29
    E

### Call 84

Command:
    uv run --quiet --script scripts/sdlc.py accept 675 2>&1 | grep -E '"passed"|"failed"|exit' | head -4
Exit: 0
Stages: 1 0 0
Output:
          "exit": 1,
          "passed": false,
      "passed": false,

### Call 85

Command:
    uv run --quiet --script scripts/sdlc.py accept 675 2>&1 | grep -E '^  "passed"'; timeout 800 uv run --group dev pytest -q -p no:randomly tests/test_next_up.py tests/test_board.py -k "not_started or in_progress or where_each or waiting_seed or status_s_ranking or shipped_changes_seed or theme_heading or opens_on_what or waiting_row_sits or held_row_says or unranked_row or empty_filters or filter_picked or count_opens or built_from_their_fields or ten_then or splits_next or empty_without or seeds_standing or startable or taken_row" 2>&1 | tail -2; timeout 600 uv run --group dev pytest -q -p no:randomly -m browser tests/test_board_browser.py -k "register_count_opens or filters_from_the_left or header_reads" 2>&1 | tail -1; git diff --stat | tail -1
Exit: 0
Stages: 0 0
Output:
      "passed": true,
    ........................                                                 [100%]
    24 passed, 799 deselected in 2.38s
    3 passed, 21 deselected in 10.51s
     8 files changed, 477 insertions(+), 128 deletions(-)

### Call 86

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/board.py tests/test_next_up.py tests/test_board.py tests/test_board_browser.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/board.py tests/test_next_up.py tests/test_board.py tests/test_board_browser.py; git grep -n "Seeds button\|seed filter\|Not taken\|startable\|open seeds\b" -- docs README.md plugins/factory/README.md skills plugins/factory/skills .sdlc/PRODUCT.md AGENTS.md | head
Exit: 0
Stages: 0 0
Output:
    E501 Line too long (102 > 100)
        --> tests/test_next_up.py:1402:101
         |
    1400 |     data = json.loads(capsys.readouterr().out)["next_up"]
    1401 |     a = sdlc.analyze(root)
    1402 |     want = sdlc.next_up(root, sdlc.load_config(root)[0], a["holding"], date.fromisoformat(a["today"]))
         |                                                                                                     ^^
    1403 |     assert (data.get("not_started"), data.get("in_progress")) == (2, 1), data
    1404 |     assert (want["not_started"], want["in_progress"]) == (2, 1), want
         |

    Found 1 error.
    README.md:14:| `/sdlc:dashboard` | to watch it: a live board of every open change in your browser, on localhost, with the register's open seeds a click away and any seed the factory is drafting. Read-only |
    docs/REFERENCE.md:1540:board's Seeds button and `status`'s `Not started` line show. An idea or a bug may also carry a `Theme:` line, as every nit
    docs/REFERENCE.md:1572:included, then the rest, the same count as the board's Seeds button.
    docs/REFERENCE.md:1775:Stalled, the accent in Ready, the gate's in Landing). The header holds, in order, a Seeds button
    docs/REFERENCE.md:1914:header's Seeds button counts the seeds not started (each idea, bug and nit in the register that
    plugins/factory/README.md:1922:`sdlc.py status --json`'s `direction`; or suggested from the register, a theme the open seeds
    plugins/factory/skills/autopilot/SKILL.md:52:last retrospective set in the direction doc, a register theme the open seeds point at, or one you

### Call 87

Command:
    sed -n 1773,1780p docs/REFERENCE.md; sed -n 1536,1542p docs/REFERENCE.md
Exit: 0
Output:
    quiet, while both are 0. An empty column of the flow shows an empty-card icon, no sentence. A
    card's column is said by its left stripe alone (red under Needs you, the stall colour under
    Stalled, the accent in Ready, the gate's in Landing). The header holds, in order, a Seeds button
    counting the seeds you could start (below), the repo with its open changes (`12 open`) and the
    live status line, a link per state, each with its count, that jumps to its column (both Needs you
    and Stalled to the band), and two switches. The collapse switch folds every card to its top row,
    its title, its action row and one line: a pill (its live step, else its first badge), then its
    run's clock and cost. A
    by id: its `state` (`ready`, `waiting` or `building`), the `change` taking it, each `After:` seed
    with its `id`, `title`, whether it is still `open` and the `change` taking it, and `depends_on`,
    those changes' numbers; beside it, `next_up.not_started` counts the open entries no seed draft
    and no change holds, a waiting one included, and `next_up.in_progress` the rest, the numbers the
    board's Seeds button and `status`'s `Not started` line show. An idea or a bug may also carry a `Theme:` line, as every nit
    does, a `Priority: high|med|low` line (`vet` reports any other word, and a `Priority:` on a
    nit, whose `Cost:` and `Value:` rank it), and an `Origin: host` line when it was found using the

### Call 88

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    reps=[('''Stalled, the accent in Ready, the gate's in Landing). The header holds, in order, a Seeds button
    counting the seeds you could start (below), the repo''','''Stalled, the accent in Ready, the gate's in Landing). The header holds, in order, a Seeds button
    counting the seeds not started (below), the repo'''),
    ('''those changes' numbers; beside it, `next_up.not_started` counts the open entries no seed draft
    and no change holds, a waiting one included, and `next_up.in_progress` the rest, the numbers the
    board's Seeds button and `status`'s `Not started` line show. An idea or a bug may also carry a `Theme:` line, as every nit
    does,''','''those changes' numbers; beside it, `next_up.not_started` counts the open entries no seed draft
    and no change holds, a waiting one included, and `next_up.in_progress` the rest, the numbers the
    board's Seeds button and `status`'s `Not started` line show. An idea or a bug may also carry a
    `Theme:` line, as every nit does,'''),
    ]
    for a,b in reps:
        assert s.count(a)==1,a[:50]; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    p='tests/test_next_up.py'
    s=open(p).read()
    a='''    a = sdlc.analyze(root)
        want = sdlc.next_up(root, sdlc.load_config(root)[0], a["holding"], date.fromisoformat(a["today"]))
        assert (data.get("not_started")'''
    b='''    a = sdlc.analyze(root)
        cfg = sdlc.load_config(root)[0]
        want = sdlc.next_up(root, cfg, a["holding"], date.fromisoformat(a["today"]))
        assert (data.get("not_started")'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff check scripts/sdlc.py scripts/board.py tests/test_next_up.py tests/test_board.py tests/test_board_browser.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/board.py tests/test_next_up.py tests/test_board.py tests/test_board_browser.py; sed -n 1540,1546p docs/REFERENCE.md
Exit: 0
Output:
    All checks passed!
    unformatted: File would be reformatted
         --> scripts/sdlc.py:13208:1
          |
    13207 |     )
    13208 +
    13209 |     def kept(e: dict, taken_by: str | None) -> dict:
          |

    1 file would be reformatted, 4 files already formatted
    board's Seeds button and `status`'s `Not started` line show. An idea or a bug may also carry a
    `Theme:` line, as every nit does, a `Priority: high|med|low` line (`vet` reports any other word, and a `Priority:` on a
    nit, whose `Cost:` and `Value:` rank it), and an `Origin: host` line when it was found using the
    plugin in another repo, never naming which; `/sdlc:intent` proposes it as the change's `origin:`.
    Each line's command is the one that starts it: `/sdlc-factory:build <id>` when the factory is
    enabled (`factory_enabled()`, the settings files alone), which opens and builds it behind one
    question, else `/sdlc:intent <id>`; a seed neither can open names its fix instead, `/sdlc:setup`
    [This command modified 2 files you've previously read: docs/REFERENCE.md, tests/test_next_up.py. Call Read before editing.]

### Call 89

Command:
    uv run --group dev ruff format scripts/sdlc.py && python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    a='''`Theme:` line, as every nit does, a `Priority: high|med|low` line (`vet` reports any other word, and a `Priority:` on a
    nit, whose'''
    b='''`Theme:` line, as every nit does, a `Priority: high|med|low` line (`vet` reports any other word,
    and a `Priority:` on a nit, whose'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    git diff --stat scripts/sdlc.py; uv run --quiet --script scripts/sdlc.py accept 675 2>&1 | grep -E '^  "passed"'
Exit: 0
Stages: 0 0
Output:
    1 file reformatted
     scripts/sdlc.py | 68 +++++++++++++++++++++++++++++++++++++++++++++++----------
     1 file changed, 56 insertions(+), 12 deletions(-)
      "passed": true,
    [This command modified 2 files you've previously read: docs/REFERENCE.md, scripts/sdlc.py. Call Read before editing.]

### Call 90

Command:
    git diff scripts/sdlc.py scripts/board.html
Exit: 0
Output:
             if nxt["waiting"]:
                 print(f"    {nxt['waiting']} waiting on earlier seeds")
    +        if a.get("all"):
    +            for w in [w for g in nxt["all"] for w in g["waiting"]]:
    +                name = f"{w['id']} {w['title']}" if w["id"] else w["title"]
    +                print(f"      {name} — waits on {', '.join(w['waits_on'])}")
             if nxt["building"]:
                 print(f"    {len(nxt['building'])} being built")
             if a.get("all"):
    @@ -17838,7 +17880,9 @@ def cli_status(root: Path, home: Path, args) -> int:
             # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null, and the
             # train under way as the text shows it, or null (524).
             print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
    -                                      "seeds": found["seeds"], "startable": found["startable"]},
    +                                      "seeds": found["seeds"], "startable": found["startable"],
    +                                      "not_started": found["not_started"],
    +                                      "in_progress": found["in_progress"]},
                               "direction": direction_open(home, cfg),
                               "outcomes": outcomes, "instructions": lines,
                               "changes": _stalled_changes(root, home, a, cfg["git"]["base"]),

### Call 91

Command:
    uv run --group dev ruff check scripts/sdlc.py && uv run --group dev ruff format --check scripts/sdlc.py && uv run --group dev pytest -q -p no:randomly tests/test_next_up.py 2>&1 | tail -1
Exit: 1
Stages: 1
Output:
    E501 Line too long (103 > 100)
         --> scripts/sdlc.py:13218:101
          |
    13216 |     named = {t["theme"] for t in themes}
    13217 |     met = [entry_theme(e) or NO_THEME for e, _ in held]
    13218 |     only_held = sorted({t for t in met if t not in named}, key=lambda t: (t == NO_THEME, met.index(t)))
          |                                                                                                     ^^^
    13219 |     grouped = []
    13220 |     for t in [*themes, *({"theme": t} for t in only_held)]:
          |

    Found 1 error.

### Call 92

Command:
    uv run --group dev ruff check scripts/sdlc.py && uv run --group dev ruff format --check scripts/sdlc.py && uv run --group dev pytest -q -p no:randomly tests/test_next_up.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    1 file already formatted
    55 passed in 5.20s

### Call 93

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 675 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/675-seed-filters-say-where-each-seed-is/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it ru

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    675-seed-filters-say-where-each-seed-is: the remote gate warns: the gate mirror's Actions budget runs out in about 2.0 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $7 would carry it there

### Call 94

Command:
    ls .sdlc/work/675-seed-filters-say-where-each-seed-is/build/; ls -t .sdlc/work/675-seed-filters-say-where-each-seed-is/runs/ | head; git status --short
Exit: 0
Output:
    base-shots.md
    owed.md
    machine-use.jsonl
    machine-waits.jsonl
    builder.sessions
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    costs.jsonl
    spec-writer.sessions
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/board.py
     M scripts/sdlc.py
     M skills/status/SKILL.md
     M tests/test_board.py
     M tests/test_board_browser.py
     M tests/test_next_up.py
    ?? .sdlc/work/675-seed-filters-say-where-each-seed-is/

### Call 95

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 675 > /tmp/675_check.log 2>&1; echo "exit $?"; head -5 /tmp/675_check.log; grep -nE "passed|failed|error" /tmp/675_check.log | head -10; cat .sdlc/work/675-seed-filters-say-where-each-seed-is/build/owed.md | head -20
Exit: 0
Stages: 1 0
Output:
    exit 0
    675-seed-filters-say-where-each-seed-is: this code already passed an earlier check (2026-12-29T14:49:53Z), which the round's snapshot takes as its gate; nothing ran
    1:675-seed-filters-say-where-each-seed-is: this code already passed an earlier check (2026-12-29T14:49:53Z), which the round's snapshot takes as its gate; nothing ran
    [31m[bat error][0m: '.sdlc/work/675-seed-filters-say-where-each-seed-is/build/owed.md': No such file or directory (os error 2)

