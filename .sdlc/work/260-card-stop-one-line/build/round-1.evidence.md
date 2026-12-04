# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0d561a0f-e45c-4ee3-ace0-332a7c97f524
Task: build

### Call 1

Command:
    ls .sdlc/work/260-card-stop-one-line && cat .sdlc/work/260-card-stop-one-line/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Add a mending and a stopped card to `tests/fixtures/board/changes`, so the ui and ux reviewers'
      screenshots show both.

    ## Constraints

    - The board stays read-only and builds every node with `textContent`, never from a string of HTML
      (AGENTS.md, *The board*).
    - `status` and the board place a change in a column by the same rule (`column()`); this changes
      only how a card looks, never which column it's in.
    - No problem's text is lost: the fold opens to it word for word.

    ## Open questions

    - Should a stopped card's state line also link `runs/stopped.md`, or is the fold enough?
    - Is a parked card (waiting on a host's resource) neutral like mending, or does it need you once
      its deadline nears?
    ?? .sdlc/work/260-card-stop-one-line/
    b34d2ff File 2026-12-04-34
    e56491c Update 2026-12-04-4, 2026-12-04-5, 2026-12-04-20, 2026-12-04-21, 2026-12-04-22
    05f6478 File 2026-12-04-33

### Call 2

Command:
    ls .sdlc/work/260-card-stop-one-line/runs; wc -l scripts/board.html scripts/board.py; grep -n "stopped\|flag\|mending\|landing stopped\|park\|gate running\|class=\|className" scripts/board.html | head -120
Exit: 0
Output:
    234:    if (k === "class") el.className = v;
    445:// has followed out of its bound, and on a stop the problems that stopped it.
    447:const STEP_WORDS = { done: "✓ ", current: "now: ", paused: "waiting on you: ", parked: "⏸ ", stopped: "stopped: ", todo: "" };
    471:  for (const why of p.problems || []) parts.push(h("div", { class: "flag" }, `landing stopped: ${why}`));
    472:  // A run stopped early goes to the approver with rounds left: each reason, in plain words.
    473:  for (const s of (p.early && p.early.stuck) || []) parts.push(h("div", { class: "flag" }, `stopped early: kept two rounds running: ${s}`));
    474:  for (const u of (p.early && p.early.untestable) || []) parts.push(h("div", { class: "flag" }, `stopped early: no test can show ${u}`));
    491:  const flags = [];
    492:  for (const p of c.problems || []) flags.push(h("div", { class: "flag" }, p));
    493:  // A stop its supervisor is mending (233) flags what is being mended, not a stop.
    494:  const mending = c.progress && c.progress.step === "mend";
    495:  for (const p of (c.stopped && c.stopped.problems) || []) flags.push(h("div", { class: "flag" }, `${mending ? "mending" : "stopped"}: ${p}`));
    496:  // A signal flags the card only at the stage it belongs to, as its column does (board.py).
    497:  for (const d of c.stage === "build" ? c.pending || [] : []) flags.push(h("div", { class: "flag" }, `${d.id} waits on you: ${d.text}`));
    498:  if (c.stage === "test" && c.decision === "ESCALATE" && !c.answered) flags.push(h("div", { class: "flag" }, "the approver escalated it to you"));
    525:    flags,
    546:    return h("div", { class: "autopilot-band" }, h("strong", {}, "autopilot stopped"),
    563:    h("span", {}, `opened ${a.counts.opened} · built ${a.counts.built} · landed ${a.counts.landed} · parked ${a.counts.parked}`),
    584:    $("autopilot").className = band ? band.className : "autopilot-band";
    618:  $("status").className = down ? "status down" : "status";

### Call 3

Command:
    sed -n 60,130p scripts/board.html; sed -n 220,260p scripts/board.html; sed -n 430,540p scripts/board.html
Exit: 0
Output:
        factory && c.rounds.length ? h("div", { class: "rounds" }, c.rounds.map(roundRow)) : null,
        factory && c.progress ? progressRow(c.progress) : null,
        factory && c.assumed.length ? h("div", { class: "meta" }, `${c.assumed.length} default(s) assumed`) : null,
        factory ? h("div", { class: "meta" }, money(c.cost)) : null,
        flags,
        c.needs && c.needs.length ? h("div", { class: "needs" }, `needs you: ${c.needs.join(" · ")}`) : null,
        h("div", { class: "next" }, "next: ", h("code", {}, c.next)));
    }

    // A count of seconds as the page shows it, so the render key changes only when what a person
    // sees does: a poll that changes nothing on screen rebuilds nothing, and focus stays put.
    function shownAs(k, v) {
      if (k === "touched_ago") return ago(v);
      if (k === "elapsed") return v === null || v === undefined ? v : dur(v);
      if (k === "fraction") return v === null || v === undefined ? v : Math.round(v * 100);
      return v;
    }

    // An autopilot run's band (245), from `st.autopilot` alone: its figures while it runs, how it
    // ended and where its summary is, that it was interrupted, or a quiet line for a state that won't

### Call 4

Command:
    grep -n "stopped\|read_stop\|mend\|\"way\"\|way" scripts/board.py | head -60; grep -n "def read_stop" -A60 scripts/factory_records.py
Exit: 0
Output:
    243-    out["notes"] = [m.group(1) for m in map(NOTE_RE.match, lines) if m]
    244-    return out
    245-
    246-
    247-STAMP_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
    248-
    249-
    250-def capped_park(park: dict, minutes: int) -> dict:
    251-    """`park` with its deadline cut to `SINCE` plus `minutes`, the base branch's `[park]
    252-    deadline`, and its retry to that deadline (229). A copy of `factory.py`'s `capped_park()`,
    253-    which takes the config the minutes come from, pinned to it."""
    254-
    255-    def when(stamp: str) -> datetime:
    256-        return datetime.strptime(stamp, STAMP_FORMAT).replace(tzinfo=UTC)
    257-
    258-    cap = when(park["since"]) + timedelta(minutes=minutes)
    259-    deadline = min(when(park["deadline"]), cap)
    260-    retry = min(when(park["retry"]), deadline)
    261-    return {**park, "deadline": deadline.strftime(STAMP_FORMAT),
    262-            "retry": retry.strftime(STAMP_FORMAT)}  # fmt: skip

### Call 5

Command:
    sed -n 390,460p scripts/board.py; sed -n 600,680p scripts/board.py; grep -n "def needs_of" -A60 scripts/sdlc.py | grep -n "stop\|mend\|park\|needs" ; grep -n "def mend_running" -A25 scripts/sdlc.py
Exit: 0
Output:
    5505-    if stop.get("way") != "mend" or not mend or not now:
    5506-        return None
    5507-    # Stamps in one fixed UTC form compare as text.
    5508-    return mend if now < mend["deadline"] else None
    5509-
    5510-
    5511-def needs_of(rec: dict) -> list[str]:
    5512-    """What a change needs from the person, as short texts, from fields already read: `stage`,
    5513-    `id`, `tier`, `problems`, `stopped`, `mending` (`factory_records.mending()`), `parked` and
    5514-    `now` (a park and the caller's clock, as stamps), `land_stop`, `decision`, `reconsider`,
    5515-    `pending`, `assumed`, `ledger_lines`, `reasons`, `looks`, `gate` (the hand gate's record),
    5516-    `spec_filled` and `shipping` (`shipping_of()`). The one place the rules live, so the board and
    5517-    `status` can't disagree; it reads nothing itself, the clock included.
    5518-    Every problem first, at any stage; then, while a ship by hand is under way (245), nothing
    5519-    more but at its question, `answer ship's question`; at `test` or `shipped`, the landing's
    5520-    stages, a stopped
    5521-    landing (`land_stop`, `factory_records.read_land_stop()`), naming the step it stopped after;
    5522-    a closed change nothing more; at `build` a stop (nothing for a `mend` stop being mended within
    5523-    the agent's timeout, `mend_running()`, and past it the mend left unanswered), or with none a
    5524-    park past its deadline (its supervisor gone before it recorded the stop), then each blocking

### Call 6

Command:
    grep -n "FACTORY_STOP_NEEDS" -A8 scripts/sdlc.py | head -14; ls tests | grep -i board; ls tests/fixtures/board tests/fixtures/board/changes 2>/dev/null; grep -rln "board.html" tests | head; grep -n "def mending" -A30 scripts/factory_records.py | head -40
Exit: 0
Output:
    289-    since = datetime.strptime(rec["since"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
    290-    deadline = datetime.fromtimestamp(since.timestamp() + AGENT_TIMEOUT, UTC)
    291-    return {
    292-        "role": rec["role"], "round": rec["round"], "since": rec["since"],
    293-        "deadline": deadline.strftime("%Y-%m-%dT%H:%M:%SZ"),
    294-    }  # fmt: skip
    295-
    296-
    297-def read_land_stop(folder: Path) -> dict | None:
    298-    """The stop a factory landing recorded in `folder`'s `runs/land-step.md`, a `stop` or a train's
    299-    `eject` (`LAND_STOPS`, as the board reads them): the step it stopped after (`after`, None when
    300-    the record names none) and its problems as the factory worded them, the plain line first. None
    301-    for a landing under way, no record, or one that won't read: a landing is the factory's until
    302-    its record says it stopped, so `status` never says it did on a guess; the board reads a
    303-    garbled record as a problem of its own."""
    304-    try:
    305-        lines = (folder / LAND_STEP).read_text(encoding="utf-8", errors="replace")
    306-    except OSError:
    307-        return None
    308-    lines = lines.splitlines()

### Call 7

Command:
    cat tests/fixtures/board/build.sh | head -80; grep -n "board.html\|def test_.*html\|HTML\b" tests/test_board.py | head -60; head -60 tests/test_board_browser.py
Exit: 0
Output:
        subprocess.run(
            ["sh", str(FIXTURE / "build.sh"), str(FIXTURE / "changes"), str(root)],
            check=True,
            capture_output=True,
            encoding="utf-8",
        )
        sdlc = _load("sdlc_board_browser", ROOT / "scripts" / "sdlc.py")
        server = sdlc._load_board().serve(root, 0)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield root, f"http://127.0.0.1:{server.server_address[1]}/"
        finally:
            server.shutdown()
            server.server_close()


    @pytest.fixture
    def chromium():
        sync_api = pytest.importorskip(

### Call 8

Command:
    sed -n 60,400p tests/test_board_browser.py; for d in tests/fixtures/board/changes/0*; do echo "== $d"; find $d -type f | sed 's|.*/changes/||'; done; cat tests/fixtures/board/changes/gates; uv run --group dev python -c "import playwright; print('pw ok')"
Exit: 0
Output:
    011-draft-preview/intent.md
    011-draft-preview/build/round-1.md
    011-draft-preview/runs/builder.sessions
    011-draft-preview/reviews/round-1/code.md
    == tests/fixtures/board/changes/012-draft-publish
    012-draft-publish/intent.md
    012-draft-publish/decision.md
    012-draft-publish/build/round-1.md
    012-draft-publish/runs/land-step.md
    012-draft-publish/runs/builder.sessions
    012-draft-publish/reviews/round-1/code.md
    012-draft-publish/reviews/land-1/behaviour.md
    # The hand gates build.sh runs, by change: pass or fail.
    003-draft-export fail
    004-draft-search pass
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 40ms
    pw ok

### Call 9

Command:
    cd tests/fixtures/board/changes && cat 006-draft-purge/runs/stopped.md 006-draft-purge/intent.md 012-draft-publish/runs/land-step.md 005-draft-sharing/runs/step.md; cd ../../../..; grep -n "fixture\b\|FIXTURE\|006-draft-purge\|012-draft-publish\|fixtures/board" tests/test_board.py | head -40
Exit: 0
Output:
    ROUND: 1
    MOVES: 1
    LIMIT: 3
    SINCE:
    STEP: review
    ROUND: 1
    LIMIT: 2
    REVIEWERS: code, test
    87:@pytest.fixture
    562:@pytest.fixture
    1678:FIXTURE = ROOT / "tests" / "fixtures" / "board"
    1683:    """120 (decision-1): the shots are rendered from the fixture, so each stop record in it is
    1685:    records = sorted((FIXTURE / "changes").glob(f"*/{factory.STOPPED}"))
    1686:    assert records, "the fixture holds a stopped run"
    1697:    """133: each landing record in the fixture is what `land_step_text()` writes for its fields."""
    1698:    records = sorted((FIXTURE / "changes").glob(f"*/{factory.LAND_STEP}"))
    1699:    assert records, "the fixture holds a landing"
    1713:    a card can show, built by the fixture's own script, so a screenshot shows them all."""
    1717:        ["sh", str(FIXTURE / "build.sh"), str(FIXTURE / "changes"), str(repo)],
    1722:    assert set(cards) == {p.name for p in (FIXTURE / "changes").iterdir() if p.is_dir()}

### Call 10

Command:
    sed -n 1670,1800p tests/test_board.py; grep -n "mending\|mend" tests/test_board.py | head -40
Exit: 0
Output:
    3521:    """A run stopped for a `mend` (or `way`) whose builder mend started `ago` seconds ago, its
    3522:    records as `verdicts --record` and `agent --task mend` write them."""
    3526:    out = {"next": "mend", "round": 1, "limit": 3, "reviewers": FULL, "role": "builder"}
    3532:def test_a_card_being_mended_is_building_with_a_mending_step(repo) -> None:
    3533:    """233: a `mend` stop whose mend started is Building, its track at the builder's step marked
    3534:    `mending builder`, its time running with no typical figure; once its mend is used up (`rerun`)
    3536:    _mending_run(repo, "mend", 60)
    3540:    assert steps[0] == {"name": "build", "state": "current", "label": "mending builder"}
    3543:    assert card["next"].startswith("the factory is mending the builder: wait for it"), card["next"]
    3545:    assert 'c.progress.step === "mend"' in page and '`${mending ? "mending" : "stopped"}' in page
    3546:    _mending_run(repo, "rerun", 60)
    3550:    _mending_run(repo, "mend", sdlc.factory_records.AGENT_TIMEOUT + 60)
    3554:    assert need.startswith("stopped: mending the builder since ") and need.endswith(
    3559:def test_status_lists_a_change_being_mended_under_building(repo, monkeypatch, capsys) -> None:
    3560:    """233: `status` reads the mend as the board does: under Building, saying it is mending,
    3561:    while the mend runs, and under Needs you once it is left past the agent's timeout."""
    3562:    _mending_run(repo, "mend", 60)
    3565:    assert "013" in building and "mending, " in building, out
    3566:    assert "→ the factory is mending the builder: wait for it" in building, building
    3568:    _mending_run(repo, "mend", sdlc.factory_records.AGENT_TIMEOUT + 60)

### Call 11

Command:
    grep -n "data-change\|dataset.change\|\.card\b\|addEventListener(\"click\"\|closest(" scripts/board.html | head -30; sed -n 3515,3560p tests/test_board.py; grep -n "flag" tests/test_board.py | head -30
Exit: 0
Output:
        assert card["needs"] == ["stopped: fix its cause and rerun"]
        _mending_run(repo, "mend", sdlc.factory_records.AGENT_TIMEOUT + 60)
        card = _cards(repo)["013-draft-escapes"]
        assert card["column"] == "needs-you" and card["progress"] is None
        [need] = card["needs"]
        assert need.startswith("stopped: mending the builder since ") and need.endswith(
            "with no reply: rerun /sdlc-factory:build 013 if no session runs it"
        ), need


    def test_status_lists_a_change_being_mended_under_building(repo, monkeypatch, capsys) -> None:
        """233: `status` reads the mend as the board does: under Building, saying it is mending,
    118:           "- [ ] D2 (builder round 2, default): keep the old flag\n")  # fmt: skip
    439:    as the title, the needs line and the flags already do."""
    762:    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    870:    assert re.search(r"p\.early.*stuck.*\"flag\".*stopped early", row, re.S), row
    871:    assert re.search(r"p\.early.*untestable.*\"flag\".*stopped early", row, re.S), row
    1178:    return re.sub(r"/\*.*?\*/", "", css, flags=re.S), script
    2603:    and each problem of a stop as a flag, in text."""
    2608:    assert re.search(r'for \(const why of p\.problems \|\| \[\]\).*"flag".*landing stopped', row)

### Call 12

Command:
    sed -n 585,700p scripts/board.html; sed -n 15,58p scripts/board.html; sed -n 130,186p scripts/board.html
Exit: 0
Output:
    }
    .md pre.md-code code { background: none; padding: 0; }
    .md pre.md-front { margin: 0 0 1em; padding: 6px 10px; border-left: 3px solid var(--line); color: var(--muted); }
    .md blockquote { padding: 0 0 0 10px; border-left: 3px solid var(--line); color: var(--muted); }
    .md hr { border: 0; border-top: 1px solid var(--line); margin: 1.2em 0; }
    .md .md-table { overflow-x: auto; }
    .md .md-table:focus-visible, .md pre.md-code:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
    .md table { border-collapse: collapse; font-size: 13px; }
    .md th, .md td { border: 1px solid var(--line); padding: 4px 8px; text-align: left; vertical-align: top; overflow-wrap: normal; }
    .md th { background: var(--chip); }
    @media (max-width: 760px) {
      .d-body { flex-direction: column; }
      .files { width: auto; max-height: 30vh; border-right: 0; border-bottom: 1px solid var(--line); }
    }
    [hidden] { display: none !important; }
    </style>
    </head>
    <body>
    <header>
      <h1 id="repo">Change board</h1>

### Call 13

Command:
    grep -n "def next_action" -A50 scripts/board.py | grep -n -i "stop\|mend\|park" ; sed -n 5540,5575p scripts/sdlc.py
Exit: 0
Output:
                needs.append(f"parked past its deadline: free {park['resource']}")
            needs += pending
        elif stage == "test" and rec.get("decision") == "ESCALATE":
            needs += pending
            if n := len(rec.get("assumed") or []):
                needs.append(f"confirm {n} default" + ("s" if n > 1 else ""))
            if rec.get("reconsider"):
                needs.append("reconsider the approach")
            needs += [f"acknowledge {d['id']}" for d in rec.get("looks") or []]
            reasons = rec.get("reasons") or []
            gate = rec.get("gate") or {}
            green = bool(gate.get("current")) and gate.get("verdict") == "PASS"
            if any(r["kind"] == "gate" for r in reasons) and not green:
                needs.append("gate it green")
            unfiled = any(r["kind"] == "look" and not r.get("filed") for r in reasons)
            if (not reasons and not rec.get("ledger_lines")) or unfiled:
                needs.append("read the escalation")
        elif stage == "plan" and rec.get("tier") == 2 and rec.get("spec_filled"):
            needs.append("approve its spec")
        return needs

### Call 14

Command:
    sed -n 797,900p scripts/board.py
Exit: 0
Output:
            if mend := sdlc.mend_running(entry):
                # A stop its supervisor is mending (233): the person waits, unless its session ended.
                return (
                    f"the factory is mending the {mend['role']}: wait for it, or "
                    f"/sdlc-factory:build {entry['id']} if its session ended"
                )
            return entry["stopped"]["next"]
        if ids and stage == "build":
            return decide
        if step := sdlc.decide_step(entry):
            # An escalation at `test` is answered one item at a time in the factory's `decide`, a
            # look acknowledged there too.
            seen = [n.removeprefix("acknowledge ") for n in entry["needs"]
                    if n.startswith("acknowledge ")]  # fmt: skip
            asked = [n.removeprefix("confirm ") for n in entry["needs"] if n.startswith("confirm ")]
            what = " and ".join(filter(None, [", ".join(ids + seen), *asked]))
            return f"{step} for {what}, then /sdlc:ship, or /sdlc-factory:land with the others ready"
        if "gate it green" in (entry.get("needs") or []):
            # A `gate` reason alone is left: the hand gate, green on the change as it stands, clears it.
            return f"sdlc.py gate {entry['id']}, once its gate's fault is fixed"

### Call 15

Command:
    grep -n "^AGENT_TIMEOUT" scripts/factory_records.py plugins/factory/scripts/factory.py; grep -n "def stop_text\|def step_text" -A22 plugins/factory/scripts/factory.py | head -60; grep -n "markers\|browser" pyproject.toml; timeout 300 uv run --group dev pytest -q tests/test_board_browser.py 2>&1 | tail -3
Exit: 0
Output:
    3220-    lines = [
    3221-        f"STEP: {out['next']}", f"ROUND: {rnd}", f"LIMIT: {out.get('limit') or ''}",
    3222-        f"REVIEWERS: {', '.join(out.get('reviewers') or [])}", f"SINCE: {since}",
    3223-    ]  # fmt: skip
    3224-    if after:
    3225-        lines.append(f"AFTER: {after}")
    3226-    if out.get("depth") in ("full", "light"):
    3227-        lines.append(f"DEPTH: {out['depth']}")
    3228-    if out.get("role"):
    3229-        lines.append(f"ROLE: {out['role']}")
    3230-    lines += early_lines(out.get("stuck") or [], out.get("untestable") or [])
    3231-    return "\n".join(line.rstrip() for line in lines) + "\n"
    3232-
    3233-
    3234-def _record_step(folder: Path, out: dict) -> None:
    3235-    """Write `runs/step.md` for this reading, keeping the record's `SINCE:` while its step and
    13:# board in a browser (tests/test_board_browser.py): test dependencies only, never a script's.
    37:markers = [
    39:  "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed",
    zsh: command not found: timeout

### Call 16

Command:
    uv run --group dev pytest -q tests/test_board_browser.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 19.93s

### Call 17

Command:
    cat tests/fixtures/board/changes/006-draft-purge/build/round-1.md tests/fixtures/board/changes/006-draft-purge/runs/builder.sessions; grep -n "WAYS = \|WAYS_WHY" -A6 plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    3174-    lines += early_lines(stuck, untestable)
    3175-    return "\n".join(lines) + "\n"
    3176-
    3177-
    3178-def early_lines(stuck: list[str], untestable: list[str]) -> list[str]:
    --
    5306:WAYS = {
    5307-    "ship": "read the commit, then /sdlc:ship {id}",
    5308-    "mend": "rerun /sdlc-factory:build {id}, or /sdlc:ship {id}",
    5309-    "rerun": "fix its cause, then /sdlc-factory:build {id}, or /sdlc:ship {id}",
    5310-    "parked": "free {resource} (held by {holder}), then /sdlc-factory:build {id}",
    5311-}
    5312-# The longer sentence under it, in the record's body, which the board's drawer shows. No reader
    --
    5314:WAYS_WHY = {
    5315-    "ship": "An agent committed, which no agent may: read the commit, then ship it by hand with"
    5316-    " /sdlc:ship {id}.",
    5317-    "mend": (
    5318-        "A reply lacked its ## Evidence, or held answers that disagree. Rerunning"
    5319-        " /sdlc-factory:build {id} asks an agent again, once, for the reply in its shape; if that"

### Call 18

Command:
    C=tests/fixtures/board/changes && mkdir -p $C/013-draft-rename/runs $C/013-draft-rename/build && cat > $C/013-draft-rename/intent.md <<'EOF'
    ---
    id: 013
    slug: draft-rename
    tier: 1
    impact: minor
    stage: build
    created: 2026-11-10
    updated: 2026-11-12
    idea:
    depends_on:
    ---

    # 013 — Rename drafts

    ## Problem

    A draft keeps the name it was saved with.

    ## Outcome

    - A draft can be renamed.

    ## Open questions

    - ~~Can two drafts share a name?~~ Resolved: yes.
    EOF
    cp $C/006-draft-purge/runs/builder.sessions $C/013-draft-rename/runs/ && cp $C/006-draft-purge/build/round-1.md $C/013-draft-rename/build/ && cat > /tmp/gen260.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    C = Path("tests/fixtures/board/changes")
    chain = ("uv run --group dev pytest -q tests/test_{0}.py; uv run --group dev ruff check src/{0}.py;"
             " uv run --group dev ruff format --check src/{0}.py; git diff --stat")
    def problems(word):
        c = chain.format(word)
        return [
            f"build/round-1.md cites `{c}`, whose last run in the session failed (exit 1): a chain's exit is its last command's, so run each command on its own and cite each",
            f"build/round-1.md cites `{c}` again under its slice 2, with the same exit",
            "build/round-1.md has no ## Evidence line for `uv run --group dev pytest -q tests/test_drafts.py::test_a_long_name_is_kept`, which its report says passed",
        ]
    for name, word in (("006-draft-purge", "purge"), ("013-draft-rename", "rename")):
        (C / name / f.STOPPED).write_text(f.stop_text(name, "mend", problems(word)), encoding="utf-8", newline="\n")
    out = {"next": "mend", "round": 1, "limit": 3, "reviewers": [], "role": "builder"}
    (C / "013-draft-rename" / f.STEP).write_text(f.step_text(out, "@NOW@"), encoding="utf-8", newline="\n")
    EOF
    uv run --quiet --script plugins/factory/scripts/factory.py --help >/dev/null 2>&1; uv run --group dev python /tmp/gen260.py && cat $C/013-draft-rename/runs/step.md $C/006-draft-purge/runs/stopped.md
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    STEP: mend
    ROUND: 1
    LIMIT: 3
    REVIEWERS:
    SINCE: @NOW@
    ROLE: builder
    STOPPED: mend
    NEXT: rerun /sdlc-factory:build 006, or /sdlc:ship 006

    A reply lacked its ## Evidence, or held answers that disagree. Rerunning /sdlc-factory:build 006 asks an agent again, once, for the reply in its shape; if that reply still lacks it, ship it by hand with /sdlc:ship 006.

    - PROBLEM: build/round-1.md cites `uv run --group dev pytest -q tests/test_purge.py; uv run --group dev ruff check src/purge.py; uv run --group dev ruff format --check src/purge.py; git diff --stat`, whose last run in the session failed (ex
    - PROBLEM: build/round-1.md cites `uv run --group dev pytest -q tests/test_purge.py; uv run --group dev ruff check src/purge.py; uv run --group dev ruff format --check src/purge.py; git diff --stat` again under its slice 2, with the same ex
    - PROBLEM: build/round-1.md has no ## Evidence line for `uv run --group dev pytest -q tests/test_drafts.py::test_a_long_name_is_kept`, which its report says passed

### Call 19

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_board_fixture_shows_every_card_state tests/test_board.py::test_the_board_fixture_stops_as_the_factory_writes 2>&1 | tail -5
Exit: 0
Output:
    tests/test_board.py:1732: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_board_fixture_shows_every_card_state - A...
    1 failed, 1 passed in 1.87s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_board.py::test_the_board_fixture_shows_every_card_state 2>&1 | grep -E "^E " | head -5
Exit: 0
Output:
    E       AssertionError: a card being mended
    E       assert False
    E        +  where False = any(<generator object test_the_board_fixture_shows_every_card_state.<locals>.<genexpr> at 0x107db9d80>)

### Call 21

Command:
    python3 - <<'EOF'
    p = "tests/fixtures/board/build.sh"
    s = open(p).read()
    s = s.replace("""# and each change `gates` names gets""", """# a fixture `runs/step.md`'s `SINCE: @NOW@` is stamped with the build's time, so a mend reads as
    # running, and each change `gates` names gets""", 1)
    s = s.replace("""  cp -R "${src%/}" "$tree/.sdlc/work/$name"
    """, """  cp -R "${src%/}" "$tree/.sdlc/work/$name"
      step="$tree/.sdlc/work/$name/runs/step.md"
      if [ -f "$step" ]; then
        sed "s/^SINCE: @NOW@\\$/SINCE: $(date -u +%Y-%m-%dT%H:%M:%SZ)/" "$step" > "$step.new"
        mv "$step.new" "$step"
      fi
    """, 1)
    open(p, "w").write(s)
    EOF
    sed -n 1,10p tests/fixtures/board/build.sh; grep -n "step.md" -A4 tests/fixtures/board/build.sh; uv run --group dev pytest -q tests/test_board.py::test_the_board_fixture_shows_every_card_state 2>&1 | tail -2
Exit: 0
Output:
    # a fixture `runs/step.md`'s `SINCE: @NOW@` is stamped with the build's time, so a mend reads as
    # running, and each change `gates` names gets a current hand-gate record (`sdlc.py gate`) that passes or
    # fails as it says. The commits are the scratch repo's alone, by a `fixture` identity; <changes>
    # is only read. The board fixture's data for the UI review (`[ui] fixture` in .sdlc/factory.toml),
    # and for tests/test_board.py.
    set -eu
    changes=$(cd "$1" && pwd)
    4:# a fixture `runs/step.md`'s `SINCE: @NOW@` is stamped with the build's time, so a mend reads as
    5-# running, and each change `gates` names gets a current hand-gate record (`sdlc.py gate`) that passes or
    6-# fails as it says. The commits are the scratch repo's alone, by a `fixture` identity; <changes>
    7-# is only read. The board fixture's data for the UI review (`[ui] fixture` in .sdlc/factory.toml),
    8-# and for tests/test_board.py.
    --
    39:  step="$tree/.sdlc/work/$name/runs/step.md"
    40-  if [ -f "$step" ]; then
    41-    sed "s/^SINCE: @NOW@\$/SINCE: $(date -u +%Y-%m-%dT%H:%M:%SZ)/" "$step" > "$step.new"
    42-    mv "$step.new" "$step"
    43-  fi
    .                                                                        [100%]
    1 passed in 1.68s

### Call 22

Command:
    python3 - <<'EOF'
    p = "tests/fixtures/board/build.sh"
    s = open(p).read()
    old = s[s.index("# build.sh"):s.index("set -eu")]
    new = """# build.sh <changes> <dir>: a scratch repo at <dir>, new, for `sdlc.py board` to show. Each folder
    # of <changes> becomes a change on its own branch, in its own worktree under .claude/worktrees/;
    # a `runs/step.md` saying `SINCE: @NOW@` gets the build's time there, so a mend reads as running;
    # and each change `gates` names gets a current hand-gate record (`sdlc.py gate`) that passes or
    # fails as it says. The commits are the scratch repo's alone, by a `fixture` identity; <changes>
    # is only read. The board fixture's data for the UI review (`[ui] fixture` in .sdlc/factory.toml),
    # and for tests/test_board.py.
    """
    s = s.replace(old, new)
    open(p, "w").write(s)
    EOF
    head -9 tests/fixtures/board/build.sh
Exit: 0
Output:
    #!/bin/sh
    # build.sh <changes> <dir>: a scratch repo at <dir>, new, for `sdlc.py board` to show. Each folder
    # of <changes> becomes a change on its own branch, in its own worktree under .claude/worktrees/;
    # a `runs/step.md` saying `SINCE: @NOW@` gets the build's time there, so a mend reads as running;
    # and each change `gates` names gets a current hand-gate record (`sdlc.py gate`) that passes or
    # fails as it says. The commits are the scratch repo's alone, by a `fixture` identity; <changes>
    # is only read. The board fixture's data for the UI review (`[ui] fixture` in .sdlc/factory.toml),
    # and for tests/test_board.py.
    set -eu

### Call 23

Command:
    cat >> tests/test_board_browser.py <<'EOF'


    # The text nodes a card and its fold draw in the stop colour, as `[class, text]`: each element
    # with text of its own whose computed colour is `--stop`'s.
    RED_LINES = """(name) => {
      const probe = document.createElement('span');
      probe.style.color = 'var(--stop)';
      document.body.append(probe);
      const stop = getComputedStyle(probe).color;
      probe.remove();
      const card = document.querySelector(`.card[data-change="${name}"]`);
      const root = card.closest('.card-wrap') || card;
      return [...root.querySelectorAll('*')]
        .filter((el) => [...el.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()))
        .filter((el) => getComputedStyle(el).color === stop)
        .map((el) => [el.className, el.textContent]);
    }"""

    # A folded problem's words as recorded: each shortened code span read as its `title`.
    UNFOLDED = """(name) => [...document.querySelectorAll(`details.fold[data-fold="${name}"] li`)].map((li) =>
      [...li.childNodes].map((n) => n.title ? '`' + n.title + '`'
        : n.nodeName === 'CODE' ? '`' + n.textContent + '`' : n.textContent).join(''))"""


    def _problems(root: Path, name: str) -> list[str]:
        stopped = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}/runs/stopped.md"))
        lines = stopped.read_text(encoding="utf-8").splitlines()
        return [line.removeprefix("- PROBLEM: ") for line in lines if line.startswith("- PROBLEM: ")]


    @pytest.mark.browser
    def test_a_stop_is_one_line_and_its_problems_fold(board_url, chromium) -> None:
        """260: a card being mended says so in one line, not red; a stopped card's one red line is
        its `needs you:`; each card's problems fold closed, open to their words, a long command cut to
        its first words with the whole as its title, and the fold opens no drawer."""
        root, url = board_url
        page = chromium.new_page()
        page.set_default_timeout(PATIENT)
        page.goto(url)
        page.locator('.card[data-change="013-draft-rename"]').wait_for()

        mending = page.locator('.card[data-change="013-draft-rename"]')
        assert mending.locator(".state").inner_text() == (
            "mending the builder: asking it again for round 1's reply"
        )
        assert mending.locator(".flag").count() == 0
        assert page.evaluate(RED_LINES, "013-draft-rename") == []

        red = page.evaluate(RED_LINES, "006-draft-purge")
        assert len(red) == 1 and red[0][0] == "needs", red
        assert red[0][1].startswith("needs you: stopped: "), red

        for name in ("006-draft-purge", "013-draft-rename"):
            fold = page.locator(f'details.fold[data-fold="{name}"]')
            assert fold.get_attribute("open") is None
            assert fold.locator("summary").inner_text().strip() == "3 problems"
            fold.locator("summary").click()
            assert fold.get_attribute("open") is not None
            assert page.evaluate("() => document.getElementById('drawer').hidden")
            assert page.evaluate(UNFOLDED, name) == _problems(root, name)
            cut = fold.locator("code[title]").first
            assert cut.inner_text().endswith("…") and len(cut.inner_text()) < 48
            assert "git diff --stat" in cut.get_attribute("title")


    @pytest.mark.browser
    def test_an_open_fold_stays_open_across_a_poll(board_url, chromium) -> None:
        """260: a poll that rebuilds the cards keeps a fold the person opened open, its focus kept."""
        root, url = board_url
        page = chromium.new_page()
        page.set_default_timeout(PATIENT)
        page.goto(url)
        name = "006-draft-purge"
        summary = page.locator(f'details.fold[data-fold="{name}"] summary')
        summary.wait_for()
        summary.click()
        old = summary.element_handle()
        folder = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}"))
        (folder / "notes.md").write_text("# Notes\n", encoding="utf-8", newline="\n")
        page.wait_for_function("(el) => !el.isConnected", arg=old)
        fold = page.locator(f'details.fold[data-fold="{name}"]')
        assert fold.get_attribute("open") is not None
        assert page.evaluate("() => document.activeElement.closest('details.fold')?.dataset.fold") == name
    EOF
    uv run --group dev pytest -q tests/test_board_browser.py -k "fold" 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    E           playwright._impl._errors.TimeoutError: Locator.inner_text: Timeout 120000ms exceeded.
    E           Call log:
    E             - waiting for locator(".card[data-change=\"013-draft-rename\"]").locator(".state")
    E           playwright._impl._errors.TimeoutError: Locator.wait_for: Timeout 120000ms exceeded.
    E           Call log:
    E             - waiting for locator("details.fold[data-fold=\"006-draft-purge\"] summary") to be visible
    2 failed, 2 deselected in 246.33s (0:04:06)

### Call 24

Command:
    python3 - <<'EOF'
    p = "scripts/board.html"
    s = open(p).read()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)

    rep(""".flag { font-size: 12px; color: var(--stop); margin-top: 6px; overflow-wrap: anywhere; }
    """, """.flag { font-size: 12px; color: var(--stop); margin-top: 6px; overflow-wrap: anywhere; }
    /* A run's state that asks nothing of the person (260), such as a mend under way: never red. */
    .state { font-size: 12px; color: var(--muted); margin-top: 6px; overflow-wrap: anywhere; }
    /* A card with problems to fold (260): the card's button, and under it, as its foot, the fold. A
       <details> can't sit inside the button, so the two sit in one wrapper. */
    .card-wrap { margin: 0 0 8px; }
    .card-wrap > .card { margin: 0; border-bottom-left-radius: 0; border-bottom-right-radius: 0; }
    .fold {
      font-size: 12px; color: var(--muted); background: var(--panel); border: 1px solid var(--line);
      border-top: 0; border-radius: 0 0 8px 8px; padding: 4px 12px 6px; box-shadow: var(--shadow);
    }
    .card-wrap.needs-you .fold { border-left: 3px solid var(--stop); }
    .fold summary { cursor: pointer; }
    .fold summary:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
    .fold ul { margin: 4px 0 0; padding-left: 1.2em; color: var(--ink); overflow-wrap: anywhere; }
    .fold li + li { margin-top: 4px; }
    .fold code { font-size: 11.5px; }
    """)

    rep("""// A landing's track is the same row, labelled with its landing round, the base branch's moves it
    // has followed out of its bound, and on a stop the problems that stopped it.""",
    """// A landing's track is the same row, labelled with its landing round and the base branch's moves
    // it has followed out of its bound; on a stop its problems are the card's fold (`fold()`).""")
    rep("""  for (const why of p.problems || []) parts.push(h("div", { class: "flag" }, `landing stopped: ${why}`));
    """, "")

    rep("""function card(c) {""", """// A problem as its record words it, each long code span in it (a chained command, most often) cut
    // to its first words, its whole text the span's title: nothing of it is lost, only folded away.
    const CODE_SHOWN = 32;
    function problemLine(text) {
      const parts = text.split("`");
      // An odd backtick closes nothing: the text after it stays text.
      if (parts.length % 2 === 0) parts.push(parts.pop() ? "`" + parts.splice(-1, 1, "")[0] : "`");
      return h("li", {}, parts.map((part, i) => {
        if (i % 2 === 0) return part;
        if (part.length <= CODE_SHOWN) return h("code", {}, part);
        const words = [];
        for (const w of part.split(/\\s+/)) {
          if (words.length && [...words, w].join(" ").length > CODE_SHOWN) break;
          words.push(w);
        }
        return h("code", { title: part }, `${words.join(" ")} …`);
      }));
    }

    // A stop's problems, folded under its card (260): its one line says what the stop needs, and
    // these are the detail behind it, opened on asking.
    function fold(c, problems) {
      const n = problems.length;
      return h("details", { class: "fold", "data-fold": c.change },
        h("summary", {}, `${n} problem${n === 1 ? "" : "s"}`),
        h("ul", {}, problems.map(problemLine)));
    }

    function card(c) {""")

    rep("""  // A stop its supervisor is mending (233) flags what is being mended, not a stop.
      const mending = c.progress && c.progress.step === "mend";
      for (const p of (c.stopped && c.stopped.problems) || []) flags.push(h("div", { class: "flag" }, `${mending ? "mending" : "stopped"}: ${p}`));
    """, """  // A stop says what it needs in one line (260): one its supervisor is mending (233) a state line,
      // not red, since it asks nothing of the person; any other the red `needs you:` line below, and
      // its way on the `next:` line. Its problems, or a landing's stop's, fold under the card.
      const mending = c.progress && c.progress.step === "mend";
      const mend = mending ? c.mending || {} : null;
      const state = mend ? `mending the ${mend.role || "builder"}: asking it again for ` +
        `${mend.round ? `round ${mend.round}'s` : "its"} reply` : null;
      const folded = [
        ...((c.stopped && c.stopped.problems) || []),
        ...(c.progress && c.progress.kind === "land" ? c.progress.problems || [] : []),
      ];
    """)

    rep("""  return h("button", { class: `card ${c.column}`, type: "button", "data-change": c.change },""",
        """  const button = h("button", { class: `card ${c.column}`, type: "button", "data-change": c.change },""")
    rep("""    factory ? h("div", { class: "meta" }, money(c.cost)) : null,
        flags,""", """    factory ? h("div", { class: "meta" }, money(c.cost)) : null,
        state ? h("div", { class: "state" }, state) : null,
        flags,""")
    rep("""    h("div", { class: "next" }, "next: ", h("code", {}, c.next)));
    }""", """    h("div", { class: "next" }, "next: ", h("code", {}, c.next)));
      return folded.length ? h("div", { class: `card-wrap ${c.column}` }, button, fold(c, folded)) : button;
    }""")

    rep("""  const held = document.activeElement && document.activeElement.dataset
        ? document.activeElement.dataset.change : null;
    """, """  const held = document.activeElement && document.activeElement.dataset
        ? document.activeElement.dataset.change : null;
      // A fold the person opened stays open, and its summary keeps focus (260).
      const unfolded = new Set([...document.querySelectorAll("details.fold[open]")].map((d) => d.dataset.fold));
      const heldFold = document.activeElement && document.activeElement.closest
        ? document.activeElement.closest("details.fold") : null;
    """)
    rep("""  $("board").replaceChildren(...cols);
    """, """  $("board").replaceChildren(...cols);
      for (const d of $("board").querySelectorAll("details.fold")) d.open = unfolded.has(d.dataset.fold);
      if (heldFold && !open) {
        const back = document.querySelector(`details.fold[data-fold="${CSS.escape(heldFold.dataset.fold)}"] summary`);
        if (back) back.focus();
      }
    """)
    open(p, "w").write(s)
    EOF
    grep -n "parts.push(parts.pop" scripts/board.html
Exit: 0
Output:
    499:  if (parts.length % 2 === 0) parts.push(parts.pop() ? "`" + parts.splice(-1, 1, "")[0] : "`");

### Call 25

Command:
    uv run --group dev pytest -q tests/test_board_browser.py -k "fold" 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    2 passed, 2 deselected in 11.55s

### Call 26

Command:
    uv run --group dev pytest -q -n 4 tests/test_board.py 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Output:
    FAILED tests/test_board.py::test_no_column_key_is_a_class_the_page_styles_on_its_own
    FAILED tests/test_board.py::test_the_page_labels_a_landing_track_and_says_why_it_stopped
    FAILED tests/test_board.py::test_a_card_being_mended_is_building_with_a_mending_step
    3 failed, 363 passed, 29 skipped in 35.38s

### Call 27

Command:
    grep -n "def test_no_column_key_is_a_class_the_page_styles_on_its_own" -A25 tests/test_board.py; sed -n 2598,2615p tests/test_board.py
Exit: 0
Output:
    779-
    780-def _run_at(
        ledger's letter) and landing rounds `L1`: display labels only, no file is named otherwise."""
        script = _page_parts()[1]
        rounds = re.search(r"function roundRow\(r\) \{(.*?)\n\}", script, re.S).group(1)
        assert "`B${r.round}`" in rounds and "R${" not in rounds
        row = re.search(r"function progressRow\(p\) \{(.*?)\n\}", script, re.S).group(1)
        assert "`B${p.round}" in row and "L${p.round}" in row and "R${" not in row
        assert "R${" not in script, "no round label reads R anywhere on the page"


    @pytest.mark.portable
    def test_the_page_labels_a_landing_track_and_says_why_it_stopped() -> None:
        """133: a landing's row names itself and its round, the moves it followed out of its bound,
        and each problem of a stop as a flag, in text."""
        script = _page_parts()[1]
        row = re.search(r"function progressRow\(p\) \{(.*?)\n\}", script, re.S).group(1)
        assert 'p.kind === "land"' in row and "`landing${" in row
        assert "base moved ${p.moves} of" in row
        assert re.search(r'for \(const why of p\.problems \|\| \[\]\).*"flag".*landing stopped', row)

### Call 28

Command:
    python3 - <<'EOF'
    p = "scripts/board.html"
    s = open(p).read()
    for old, new in [
      (".card-wrap.needs-you .fold {", ".card-wrap:has(> .card.needs-you) .fold {"),
      ('h("div", { class: `card-wrap ${c.column}` }, button', 'h("div", { class: "card-wrap" }, button'),
    ]:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    open(p, "w").write(s)
    p = "tests/test_board.py"
    s = open(p).read()
    for old, new in [
      ("""    and each problem of a stop as a flag, in text.\"\"\"""",
       """    and the problems of a stop in the card's fold, in text (260).\"\"\""""),
      ("""    assert re.search(r'for \\(const why of p\\.problems \\|\\| \\[\\]\\).*"flag".*landing stopped', row)""",
       """    assert "p.problems" not in row, "a landing's problems fold under its card, never flags"
        card = re.search(r"function card\\(c\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert re.search(r'c\\.progress\\.kind === "land" \\? c\\.progress\\.problems', card), card"""),
      ("""    assert 'c.progress.step === "mend"' in page and '`${mending ? "mending" : "stopped"}' in page""",
       """    assert 'c.progress.step === "mend"' in page and "`mending the ${mend.role" in page
        assert '"mending" : "stopped"' not in page, "260: a mend is a state line, never a flag\""""),
    ]:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    open(p, "w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_no_column_key_is_a_class_the_page_styles_on_its_own tests/test_board.py::test_the_page_labels_a_landing_track_and_says_why_it_stopped tests/test_board.py::test_a_card_being_mended_is_building_with_a_mending_step
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 2.34s

### Call 29

Command:
    rm -rf /tmp/b260 && mkdir -p /tmp/b260 && cat > /tmp/b260/shot.py <<'EOF'
    import importlib.util, subprocess, threading, sys
    from pathlib import Path
    from playwright.sync_api import sync_playwright
    ROOT = Path.cwd()
    root = Path("/tmp/b260/repo")
    subprocess.run(["sh", "tests/fixtures/board/build.sh", "tests/fixtures/board/changes", str(root)], check=True, capture_output=True)
    spec = importlib.util.spec_from_file_location("s", ROOT / "scripts/sdlc.py"); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
    srv = s._load_board().serve(root, 0); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1400, "height": 1000})
        pg.goto(f"http://127.0.0.1:{srv.server_address[1]}/"); pg.locator('details.fold').first.wait_for()
        pg.screenshot(path="/tmp/b260/closed.png", full_page=True)
        pg.locator('details.fold[data-fold="006-draft-purge"] summary').click()
        pg.locator('details.fold[data-fold="006-draft-purge"] code[title]').first.hover()
        pg.screenshot(path="/tmp/b260/open.png", full_page=True)
        b.close()
    srv.shutdown()
    EOF
    uv run --group dev python /tmp/b260/shot.py 2>&1 | grep -v VIRTUAL_ENV; ls /tmp/b260
Exit: 0
Output:
    closed.png
    open.png
    repo
    shot.py

### Call 30

Command:
    uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py && uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (106 > 100)
       --> tests/test_board_browser.py:137:101
        |
    136 | # A folded problem's words as recorded: each shortened code span read as its `title`.
    137 | UNFOLDED = """(name) => [...document.querySelectorAll(`details.fold[data-fold="${name}"] li`)].map((li) =>
        |                                                                                                     ^^^^^^
    138 |   [...li.childNodes].map((n) => n.title ? '`' + n.title + '`'
    139 |     : n.nodeName === 'CODE' ? '`' + n.textContent + '`' : n.textContent).join(''))"""
        |

    E501 Line too long (102 > 100)
       --> tests/test_board_browser.py:200:101
        |
    198 |     fold = page.locator(f'details.fold[data-fold="{name}"]')
    199 |     assert fold.get_attribute("open") is not None
    200 |     assert page.evaluate("() => document.activeElement.closest('details.fold')?.dataset.fold") == name
        |                                                                                                     ^^

    Found 2 errors.

### Call 31

Command:
    uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_board_browser.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .............................s.sssssss...................s.............. [ 17%]
    ..............s.........................sssssss.............sssss....... [ 34%]
    .s......s.....s....s...s................................................ [ 51%]
    ................ss...................................................... [ 69%]
    ........................................................................ [ 86%]
    .........................................................                [100%]
    388 passed, 29 skipped in 41.46s

### Call 32

Command:
    python3 - <<'EOF'
    p = "tests/test_board_browser.py"
    s = open(p).read()
    s = s.replace('''UNFOLDED = """(name) => [...document.querySelectorAll(`details.fold[data-fold="${name}"] li`)].map((li) =>
      [...li.childNodes]''', '''UNFOLDED = """(name) => [...document.querySelectorAll(`details.fold[data-fold="${name}"] li`)]
      .map((li) => [...li.childNodes]''')
    s = s.replace('''    assert page.evaluate("() => document.activeElement.closest('details.fold')?.dataset.fold") == name''',
    '''    held = "() => document.activeElement.closest('details.fold')?.dataset.fold"
        assert page.evaluate(held) == name''')
    open(p, "w").write(s)
    EOF
    uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py && uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    unformatted: File would be reformatted
        --> tests/test_board.py:1735:14
         |
    1734 |     ), "a card being mended"
         -     landing =[c for c in factory_cards if (c.get("progress") or {}).get("kind") == "land"]
    1735 +     landing = [c for c in factory_cards if (c.get("progress") or {}).get("kind") == "land"]
    1736 |     assert any(c["column"] == "landing" for c in landing), "a landing under way, tracked"
         |

    1 file would be reformatted, 1 file already formatted

### Call 33

Command:
    uv run --group dev ruff format tests/test_board.py tests/test_board_browser.py && git diff --stat
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 1 file left unchanged
     scripts/board.html                                 | 77 ++++++++++++++++++--
     tests/fixtures/board/build.sh                      |  8 ++-
     .../board/changes/006-draft-purge/runs/stopped.md  |  4 +-
     tests/test_board.py                                | 16 ++++-
     tests/test_board_browser.py                        | 84 ++++++++++++++++++++++
     5 files changed, 178 insertions(+), 11 deletions(-)
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 34

Command:
    grep -rn "mending:\|landing stopped:\|in red\|flags the card\|each problem" docs README.md plugins/factory/README.md scripts/board.py | head
Exit: 0
Output:
    docs/REFERENCE.md:697:of `quiet`, with each problem on a `⚠` line and the step that moves it on, ship it by hand or rerun
    docs/REFERENCE.md:714:each problem, at any stage; at `build`, a stop's way on in plain words (`stopped: fix its cause and
    docs/REFERENCE.md:1217:dropped (tier, impact, size, days open, the first paragraph of each problem, what they cost),

### Call 35

Command:
    sed -n 690,730p docs/REFERENCE.md
Exit: 0
Output:
    `status` ends with `■ Needs you`, the board's sixth column: each change waiting on the person, its
    line, and under it a `needs you:` line saying what it waits for, or `nothing` when none is. The
    texts are the board's (below), read by the same rules: `fix:` and
    each problem, at any stage; at `build`, a stop's way on in plain words (`stopped: fix its cause and
    rerun`, `stopped: rerun to ask an agent again`, `stopped: review an agent's commit`, or `stopped:
    read runs/stopped.md` for a record that won't read, `stopped: free what it waits on and rerun`
    for a park past its deadline, and `stopped: mending the <role> since HH:MM with no reply: rerun
    /sdlc-factory:build NNN if no session runs it` for a mend past the agent's timeout), `parked past its deadline: free <resource>` for a park past its
    deadline that no stop has recorded yet, and `decide D<n>` for each unticked blocking decision; for an ESCALATE at `test`, `decide D<n>`, `confirm N defaults`, `reconsider the
    approach` (its `decision.md` holds that section), `acknowledge D<n>` for each `look` the approver
    escalated for (`- ESCALATED: look: <what to look at> — <why>`, filed in the ledger as
    `(approver round <R>, look)`, its decide question quoting the target before ` — `),
    `gate it green` while a `gate` reason (`- ESCALATED: gate: <why>`) has no green hand gate on the
    change as it stands (below), and, with no such reason and no decision line at all in its ledger,
    `read the escalation` (a default the approver settled, `→ settled by the approver:`, is no decision
    line here and never counted as an answer, nor as a default to confirm), the line ending with
    `/sdlc-factory:decide NNN`, where the person answers them one at a time, while it holds a
    decision, a default or a look; `landing stopped at <step>` for a factory landing that stopped
    (`runs/land-step.md`), at `test` before its commit or on a shipped change, whose Landing card says
    so too; and `approve its spec` for a Tier 2 at `plan` whose `spec.md` is written

### Call 36

Command:
    grep -n "card" docs/REFERENCE.md | sed -n 1,60p | grep -i "stop\|mend\|problem\|red"
Exit: 0
Output:
    765:red with none, its last line), and its exit, as `./check.sh: 3309 passed, exit 0`. A card with
    774:A change whose worktree is stopped mid-rebase (by `resolve`, or a landing) keeps its card, shipped
    782:named first, before the problem a card also has; on an escalation at `test`, a decision or
    811:`/sdlc:close` or `/sdlc:ship`, while it runs; once it stops, the card is in Needs you (`landing
    820:a loop holds that lock, each train card not stopped says `running unattended: train --run takes

### Call 37

Command:
    sed -n 755,830p docs/REFERENCE.md
Exit: 0
Output:
    `/sdlc:close` or `/sdlc:ship`, while it runs; once it stops, the card is in Needs you (`landing
    stopped at <step>`), each reason a plain line with the tool's own words under it, and names the way
    on: fix what it names, then `/sdlc-factory:land`, or by hand `/sdlc:ship` before its commit and
    `/sdlc:close` after. After the landing's yes no session acts on it: `factory.py train --run`,
    started in the background by `/sdlc-factory:land`, takes each step itself, ejects a change the gate
    found at fault and lands the rest, and stops at any other ejection, a train stop, checks to run
    again as stacked or a refused push, recording the stop and the way on in the change's
    `runs/land-step.md`. One loop runs at a time, under a run lock in the git common dir
    (`sdlc-factory-train-run.lock`), and `train --cancel` stops it after the step in flight. While
    a loop holds that lock, each train card not stopped says `running unattended: train --run takes
    each step`; the board reads the lock only while a train card is under way, opening it read-only
    and never creating it, and `runs/land-step.md` alone never claims a live loop. While
    `/sdlc-factory:autopilot` runs, the page has a red border and a band at the top: its time used and
    left, its cost against its cap, its review debt and change risk against their limits, the wave
    under way, the changes it opened, built, landed and parked, and its calls waiting for review,
    linked to the run's `escalations.md`. It is read from autopilot's state and run lock in the git
    common dir, opened read-only and never created, the lock tried only when the state exists. Once
    the run ends, the band says when and why, with a link to its `summary.md`, for a day; a run whose
    loop died says it was interrupted. A card autopilot opened carries an `autopilot` mark. A
    click opens

### Call 38

Command:
    python3 - <<'EOF'
    p = "docs/REFERENCE.md"
    s = open(p).read()
    for old, new in [
     ("""a stop being mended stays under Building, its step `mending <role>`, until its reply, or Needs
    you past the agent's 3-hour timeout); a run""",
      """a stop being mended stays under Building, its step `mending <role>`, until its reply, or Needs
    you past the agent's 3-hour timeout). A stop says what it needs in one line: one being mended a
    line not in red, `mending the <role>: asking it again for round <n>'s reply`, and any other its
    red `needs you:` line, its way on the `next:` line. Its problems, and a stopped landing's, fold
    under the card (`3 problems`), opening to each in the record's words, a long command in one cut
    to its first words, whole on hover. Red is kept for what needs the person; a run""") ,
     ("""(`landing
    stopped at <step>`), each reason a plain line with the tool's own words under it, and names the way""",
      """(`landing
    stopped at <step>`), its reasons in the card's fold, and names the way"""),
    ]:
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    open(p, "w").write(s)
    EOF
    git diff docs/REFERENCE.md | head -30
Exit: 0
Output:
     `runs/step.md` its supervisor's `verdicts --record` writes (and `agent --task mend` as it starts:
     a stop being mended stays under Building, its step `mending <role>`, until its reply, or Needs
    -you past the agent's 3-hour timeout); a run that stopped early reads
    +you past the agent's 3-hour timeout). A stop says what it needs in one line: one being mended a
    +line not in red, `mending the <role>: asking it again for round <n>'s reply`, and any other its
    +red `needs you:` line, its way on the `next:` line. Its problems, and a stopped landing's, fold
    +under the card (`3 problems`), opening to each in the record's words, a long command in one cut
    +to its first words, whole on hover. Red is kept for what needs the person; a run that stopped early reads
     `approve (stuck)` or `(untestable)` there, each reason a line on the card. The current step shows how long it has
     run against the median time that step took at that tier in the last 20 closed factory changes, a
     bar labelled an estimate that never fills past 95%, or its elapsed time alone with fewer than 3 of
    @@ -809,7 +813,7 @@ or, for a step with no history or one that is open-ended (a conflict, a fix, a m
     run, a turn in a train), its elapsed time and `running`, never a made-up bar; and a stopped
     landing marked at its step with why, in Landing before its commit and after. Its next step names the landing, not
     `/sdlc:close` or `/sdlc:ship`, while it runs; once it stops, the card is in Needs you (`landing
    -stopped at <step>`), each reason a plain line with the tool's own words under it, and names the way
    +stopped at <step>`), its reasons in the card's fold, and names the way
     on: fix what it names, then `/sdlc-factory:land`, or by hand `/sdlc:ship` before its commit and
     `/sdlc:close` after. After the landing's yes no session acts on it: `factory.py train --run`,
     started in the background by `/sdlc-factory:land`, takes each step itself, ejects a change the gate

### Call 39

Command:
    python3 - <<'EOF'
    p = "docs/REFERENCE.md"
    s = open(p).read()
    s = s.replace("whole on hover. Red is kept for what needs the person; a run that stopped early reads",
                  "whole on hover. Red is kept for what needs the person. A run that stopped early reads", 1)
    open(p, "w").write(s)
    p = ".sdlc/work/260-card-stop-one-line/plan.md"
    s = open(p).read()
    old = """- Each folded problem: its text split on backticks; a code span longer than 48 characters shows
      its first four words and `…`, its whole text as `title`. The text outside code is whole."""
    new = """- Each folded problem: its text split on backticks; a code span longer than 32 characters shows
      its first words, up to 32 characters, and `…`, its whole text as `title`. The text outside code
      is whole, and an unmatched backtick stays text.
    - Built: `docs/REFERENCE.md`'s board section says how a stop reads now (a file the plan missed)."""
    assert old in s
    s = s.replace(old, new)
    open(p, "w").write(s)
    EOF
    grep -n "Red is kept" docs/REFERENCE.md
Exit: 0
Output:
    799:to its first words, whole on hover. Red is kept for what needs the person. A run that stopped early reads

### Call 40

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 260
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/260-card-stop-one-line/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 41

Command:
    cat > .sdlc/work/260-card-stop-one-line/notes.md <<'EOF'
    # Notes

    - [ ] `progressRow()`'s `stopped early: …` lines are still red `flag`s, though a run stopped early
      goes to the approver, not yet to the person: by 260's rule (red only for Needs you) they would
      be a neutral state line, or fold like a stop's problems.
    - [ ] A card's `c.problems` (a file that won't read) are still one red `flag` each, in full; a
      long one could fold the same way.
    EOF
    rm -rf /tmp/b260 /tmp/gen260.py; git status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M scripts/board.html
     M tests/fixtures/board/build.sh
     M tests/fixtures/board/changes/006-draft-purge/runs/stopped.md
     M tests/test_board.py
     M tests/test_board_browser.py
    ?? .sdlc/work/260-card-stop-one-line/
    ?? tests/fixtures/board/changes/013-draft-rename/

### Call 42

Command:
    uv run --group dev pytest -q tests/test_board_browser.py::test_a_stop_is_one_line_and_its_problems_fold tests/test_board_browser.py::test_an_open_fold_stays_open_across_a_poll tests/test_board.py::test_the_board_fixture_shows_every_card_state tests/test_board.py::test_the_board_fixture_stops_as_the_factory_writes tests/test_board.py::test_a_card_being_mended_is_building_with_a_mending_step tests/test_board.py::test_the_page_labels_a_landing_track_and_says_why_it_stopped tests/test_board.py::test_no_column_key_is_a_class_the_page_styles_on_its_own tests/test_board.py::test_the_page_is_self_contained_and_never_parses_data_as_html
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed in 26.69s

### Call 43

Command:
    uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 44

Command:
    uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

