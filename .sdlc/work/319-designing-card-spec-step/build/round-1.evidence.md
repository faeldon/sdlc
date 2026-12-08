# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b55745ee-02d5-40cf-91da-0b853ffaed6e
Task: build

### Call 1

Command:
    ls .sdlc/work/319-designing-card-spec-step/ && cat .sdlc/work/319-designing-card-spec-step/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Constraints

    - The board stays read-only: the step comes from what the run already wrote.

    ## Open questions

    - Which record marks the spec-writer as started: its `runs/spec-writer.sessions` line, or the
      draft file's absence?

    ## Approach

    In `_progress()`, for a change at `stage: plan` or `design` with a spec-writer session recorded
    and no `spec.md` written past its scaffold, add a `spec` step: running (with its elapsed time from
    the session record's time) while no draft exists, waiting on the person once `runs/spec-draft.md`
    is in. Add the fixture states and tests; let the UI and UX reviewers see the card. Run the gate.
    ?? .sdlc/work/319-designing-card-spec-step/
    dd9537a6 Retire 2026-11-22-47
    d7c9a45a Retire 2026-11-20-37
    5dde159b Retire 2026-11-18-99

### Call 2

Command:
    ls .sdlc/work/319-designing-card-spec-step/runs && grep -n "_progress\|def _step\|step.md\|spec-draft\|spec-writer\|sessions" scripts/board.py | head -60
Exit: 0
Output:
    builder.sessions
    step.md
    17:supervisor's last reading named (`runs/step.md`), timed against the median of that step in closed
    19:`test` or `shipped` with a `runs/land-step.md`) shows the landing's track instead, from the step
    23:and tried only while such a card exists, so `land-step.md` alone never claims a live loop. Nothing
    92:# the builder at its own build (`_mend_progress()`).
    94:# A landing's track, from `runs/land-step.md`: its seven positions, and where each step the record
    198:    lock. The lock is tried only when such a card exists, once a read; `land-step.md` alone
    288:    run's own sessions and each change it opened, as `run_usd()` sums them), its two budgets,
    465:            lambda: _progress(entry, folder, problems, history, now),
    563:def _progress(
    567:    hint, from the supervisor's last reading (`runs/step.md`) and the run's files: None for a
    569:    way (`runs/builder.sessions`, no builder report yet)."""
    571:        return _mend_progress(entry, mend, now)
    582:        return _land_progress(entry, folder, problems, history, now)
    654:def _mend_progress(entry: dict, mend: dict, now: float) -> dict:
    678:def _land_progress(
    681:    """A landing's track, from the step its last command recorded (`runs/land-step.md`): the
    800:    """One run's seconds by step, from its `costs.jsonl` rows in the order its sessions ended: the

### Call 3

Command:
    grep -n "spec-draft\|spec-writer.sessions\|\.sessions\|SESSIONS\|spec-questions\|def run_step\|step.md" scripts/factory_records.py plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/factory.py:3941:    """Write `runs/land-step.md` for landing step `step`, keeping `SINCE:` while the step and
    plugins/factory/scripts/factory.py:4040:    other step removes it; and every reading is written to `runs/step.md` (`step_text()`) for the
    plugins/factory/scripts/factory.py:4591:            # A session id is read from `runs/<agent>.sessions`, which the agent can edit.
    plugins/factory/scripts/factory.py:6126:    """Copy `runs/spec-draft.md` into `spec.md`, byte for byte, once the person said yes, or, with
    plugins/factory/scripts/factory.py:6159:    "copy runs/spec-draft.md into spec.md, once",
    plugins/factory/scripts/factory.py:6309:# `runs/<agent>.sessions`, which is how measuring tells an agent's session from the person's.
    plugins/factory/scripts/factory.py:6312:# Each agent run's figures, one JSON object a line, beside the `.sessions` files measuring reads.
    plugins/factory/scripts/factory.py:6341:STEP = Path("runs") / "step.md"
    plugins/factory/scripts/factory.py:6360:# (`- PROBLEM:` lines). Beside `runs/step.md`, whose shape stays the build's.
    plugins/factory/scripts/factory.py:6361:LAND_STEP = Path("runs") / "land-step.md"
    plugins/factory/scripts/factory.py:6507:# has now: a role (`costs.jsonl`'s `role`, `runs/<role>.sessions`, `runs/mended`), a build step
    plugins/factory/scripts/factory.py:6677:SPEC_DRAFT = Path("runs") / "spec-draft.md"
    plugins/factory/scripts/factory.py:6678:SPEC_QUESTIONS = Path("runs") / "spec-questions.md"
    plugins/factory/scripts/factory.py:7078:    """The prompt a task sends, the file its reply goes to (for the spec draft `runs/spec-draft.md`,
    plugins/factory/scripts/factory.py:7664:    """Write a spec-writer's reply as `runs/spec-draft.md` and `runs/spec-questions.md`, each over
    plugins/factory/scripts/factory.py:7681:    preview (210), cut against `runs/spec-draft.md`, which holds the rest. None with no draft."""
    plugins/factory/scripts/factory.py:7710:    one that did the work. Writes only in the change's folder: the reply, `runs/<agent>.sessions`,
    plugins/factory/scripts/factory.py:7795:    sessions = folder / "runs" / f"{agent_name(role)}.sessions"
    plugins/factory/scripts/factory.py:7808:        if not sessions.is_file() and old and (sessions.parent / f"{old[0]}.sessions").is_file():
    plugins/factory/scripts/factory.py:7809:            sessions = sessions.parent / f"{old[0]}.sessions"

### Call 4

Command:
    sed -n 400,500p scripts/factory_records.py && sed -n 1790,1860p scripts/factory_records.py
Exit: 0
Output:
                and ids[-1] not in {row.get("session") for row in rows}
                and now - mtime < AGENT_TIMEOUT
            ):
                state, since = "specifying", mtime
            elif (folder / SPEC_DRAFT).is_file():
                state = "waits"
            else:
                state = "undrafted"
        return {"seed": folder.name, "ids": [i for i, _ in entries], "title": title, "tier": tier,
                "state": state, "since": since, "problems": problems}  # fmt: skip


    def seed_drafts(home: Path, now: float) -> list[dict]:
        """Every seed folder under the main checkout's SEEDS that is still a draft (`seed_draft()`), in
        name order; none when the folder isn't there or won't list."""
        try:
            folders = sorted(p for p in (home / SEEDS).iterdir() if p.is_dir())
        except OSError:
            return []
        return [card for f in folders if (card := seed_draft(f, now)) is not None]

### Call 5

Command:
    sed -n 1,130p scripts/board.py && sed -n 430,800p scripts/board.py
Exit: 0
Output:
            tier = (sdlc.frontmatter_list(sdlc._git(home, "show", f"{at}/intent.md") or "", "tier")
                    or [""])[0]  # fmt: skip
            if costs is None or not tier.isdigit():
                continue
            gates: dict[str, list[float]] = {"round": [], "land": []}
            for gate in (sdlc._git(home, "ls-tree", "--name-only", f"{at}/build") or "").splitlines():
                if kind := sdlc.factory_records.gate_kind(gate):
                    text = sdlc._git(home, "show", f"{at}/build/{gate}") or ""
                    gates[kind] += sdlc.factory_records.gate_seconds(text)
            times = sdlc._git(home, "show", f"{at}/{sdlc.factory_records.LAND_TIMES.as_posix()}") or ""
            for step, values in step_samples(costs, gates["round"], gates["land"], times).items():
                if values:
                    found.setdefault((step, int(tier)), {})[name] = values
        return found


    def step_samples(
        costs: str, gates: list[float], land_gates: list[float] = (), land_times: str = ""
    ) -> dict[str, list[float]]:
        """One run's seconds by step, from its `costs.jsonl` rows in the order its sessions ended: the

### Call 6

Command:
    grep -n "specifying\|def column\|Designing\|designing" scripts/sdlc.py | head -40; grep -n "progress\|specifying" scripts/board.html | head -80
Exit: 0
Output:
    6250:BY_STAGE = {"plan": "planned", "design": "designing", "build": "building", "ready": "ready"}
    6253:def column(entry: dict) -> str:
    6263:    else by how far it has got: Planned, Designing or Building (a
    6265:    `plan` whose spec is under way, `specifying` from `factory_records.specifying()`, is
    6266:    Designing, its `stage:` line untouched). The one rule: the board and `status` both call it."""
    6275:    if stage == "plan" and entry["mode"] == "factory" and entry.get("specifying"):
    6276:        return "designing"
    12202:    ("planned", "Planned"), ("designing", "Designing"), ("building", "Building"),
    123:.progress { margin-top: 6px; display: grid; gap: 4px; }
    495:function progressRow(p) {
    522:  return h("div", { class: "progress" }, parts);
    575:  const mending = c.progress && c.progress.step === "mend";
    585:    ...(c.progress && c.progress.kind === "land" ? c.progress.problems || [] : []),
    590:  const reasons = factory && c.progress ? earlyReasons(c.progress) : [];
    616:    factory && c.progress ? progressRow(c.progress) : null,
    635:  specifying: "the spec-writer is running",
    640:  const running = d.state === "specifying" && d.elapsed !== null && d.elapsed !== undefined;

### Call 7

Command:
    sed -n 6240,6300p scripts/sdlc.py; sed -n 440,680p scripts/board.html; grep -n "specifying" scripts/*.py | head -30
Exit: 0
Output:
      if (reg.problem) return [h("p", { class: "flag" }, reg.problem)];
      const next = reg.next;
      const out = [next
        ? h("p", {}, "Next, as status ranks it: ", h("strong", {}, next.id ? `${next.id} ${next.title}` : next.title),
          " ", h("code", {}, next.command))
        : h("p", {}, "Nothing ready to start next.")];
      if (!reg.groups.length) out.push(h("p", { class: "empty" }, "no open seeds"));
      for (const g of reg.groups) {
    scripts/factory_records.py:463:def specifying(folder: Path) -> bool:
    scripts/factory_records.py:535:    `looks` the current look lines still open, and `specifying`, whether its spec is under way
    scripts/factory_records.py:536:    (`specifying()`). A look line is current only while it names the newest round and the
    scripts/factory_records.py:540:             "specifying": False}  # fmt: skip
    scripts/factory_records.py:587:    found["specifying"] = specifying(folder)
    scripts/factory_records.py:659:    (`specifying()`), each file that won't parse a line added to `problems`."""
    scripts/factory_records.py:720:        "accept": accept_verdict(folder), "specifying": read["specifying"],
    scripts/factory_records.py:1760:SEED_STATES = ("intent", "specifying", "waits", "undrafted")
    scripts/factory_records.py:1796:    `specifying()` applies to a change: `intent` with no draft; `specifying` while the newest
    scripts/factory_records.py:1840:            state, since = "specifying", mtime
    scripts/sdlc.py:6265:    `plan` whose spec is under way, `specifying` from `factory_records.specifying()`, is
    scripts/sdlc.py:6275:    if stage == "plan" and entry["mode"] == "factory" and entry.get("specifying"):

### Call 8

Command:
    sed -n 7780,7830p plugins/factory/scripts/factory.py; grep -n "AGENT_TIMEOUT\s*=" scripts/factory_records.py; grep -n "spec-writer.sessions\|SPEC_SESSIONS\|spec-draft\|specifying" tests/test_board.py | head -30
Exit: 0
Output:
            sessions.parent.mkdir(parents=True, exist_ok=True)
            with sessions.open("a", encoding="utf-8", newline="\n") as f:
                f.write(session + "\n")
        # Once nothing is left to refuse it, the landing's step this session takes.
    149:AGENT_TIMEOUT = 3 * 3600
    644:    _write(running / "runs" / "spec-writer.sessions", "s-1\n")
    962:    _write(folder / "runs" / "spec-writer.sessions", "s-1\n")
    1763:    assert [(d["seed"], d["state"]) for d in st["seed_drafts"]] == [("2026-11-20-1", "specifying")]
    3345:        "097-spec-draft": {"runs/spec-writer.sessions": "s-1\n", "runs/spec-draft.md": "# d\n",
    3347:        "098-spec-running": {"runs/spec-writer.sessions": "s-1\ns-2\n",
    3349:        "099-spec-gone": {"runs/spec-writer.sessions": "s-1\n",
    3358:    want = {"096-spec-step": "designing", "097-spec-draft": "designing",
    4203:    """287 R5, R6: a card's state is `intent` with no draft, `specifying` while the newest
    4210:    _write(running / "runs" / "spec-writer.sessions", "s-1\n")
    4212:    _write(drafted / "runs" / "spec-writer.sessions", "s-1\n")
    4214:    _write(drafted / "runs" / "spec-draft.md", "# spec\n")
    4217:    _write(stale / "runs" / "spec-writer.sessions", "s-1\n")
    4219:    os.utime(stale / "runs" / "spec-writer.sessions", (old, old))
    4225:        "2026-11-10-1": "intent", "2026-11-11-1": "specifying", "2026-11-12-1": "waits",
    4228:    mtime = (running / "runs" / "spec-writer.sessions").stat().st_mtime

### Call 9

Command:
    sed -n 3320,3375p tests/test_board.py; sed -n 940,1000p tests/test_board.py; grep -n "^def _\|^def test_.*progress\|^def state\|^def _state" tests/test_board.py | head -40
Exit: 0
Output:
    1613:def _serve_copy(served_board, repo: Path):
    1909:def _status(root: Path, monkeypatch, capsys) -> tuple[str, dict]:
    1926:def _needs_folders(root: Path) -> None:
    2132:def _render_markdown(text: str, base: str, files: list[str]) -> list:
    2158:def _nodes(tree, tag: str | None = None) -> list[dict]:
    2168:def _text(tree) -> str:
    2355:def _landing_at(
    2529:def _run_lock_path(root: Path) -> Path:
    2535:def _hold_run_lock(root: Path) -> int:
    2542:def _let_go(fd: int) -> None:
    2547:def _in_train(root: Path, step: str, k: int, name: str, after: str | None = None) -> Path:
    2815:def _drawer(files: dict[str, str], steps: list[tuple[str, str]]) -> dict:
    2929:def _factory_at_state(root: Path, state: str, name: str | None = None) -> str:
    2944:def _hand_at_state(root: Path, state: str, name: str | None = None) -> str:
    3160:def _sections(out: str) -> dict[str, list[str]]:
    3173:def _placed(out: str) -> dict[str, str]:
    3207:def _land_steps_written(path: Path) -> set[str]:
    3523:def _parked_at(root: Path, deadline: str, since: str = PARK_SINCE) -> Path:
    3593:def _mending_run(root: Path, way: str, ago: int) -> Path:
    3672:def _stamp(seconds_ago: float = 0) -> str:

### Call 10

Command:
    grep -n "^\[ui\]" -A8 .sdlc/config.toml; ls tests/fixtures* 2>/dev/null | head; grep -rln "spec-writer.sessions" tests scripts | head
Exit: 0
Output:
    board
    close-output.json
    eval-trace-no-git.jsonl
    evidence-part-behaviour.evidence.md
    evidence-part-behaviour.md
    land-record-cases.json
    opening-cases.json
    plugin-list.json
    stream-bash-calls.jsonl
    stream-two-replies.jsonl
    tests/test_factory_agent.py
    tests/test_retro.py
    tests/test_board.py
    tests/test_factory_seed.py
    tests/fixtures/board/build.sh
    scripts/factory_records.py

### Call 11

Command:
    ls tests/fixtures/board; grep -n "spec-writer\|spec-draft\|plan\b\|_change\|^[a-z_]*()" tests/fixtures/board/build.sh | head -50; wc -l tests/fixtures/board/build.sh
Exit: 0
Output:
    build.sh
    changes
    serve.sh
    19:g() {
    38:# .sdlc/reports/ that ignores itself, its spec-writer session started now, so it reads as running.
    45:  printf 'fixture-spec-session\n' > "$seed/runs/spec-writer.sessions"
          68 tests/fixtures/board/build.sh

### Call 12

Command:
    cat tests/fixtures/board/build.sh; ls tests/fixtures/board/changes; ls -R tests/fixtures/board/changes | head -60
Exit: 0
Output:
    tests/fixtures/board/changes/005-draft-sharing/build:
    round-1.md

    tests/fixtures/board/changes/005-draft-sharing/reviews:
    round-1

    tests/fixtures/board/changes/005-draft-sharing/reviews/round-1:
    code.md

    tests/fixtures/board/changes/005-draft-sharing/runs:
    builder.sessions
    step.md

    tests/fixtures/board/changes/006-draft-purge:
    build
    intent.md
    runs

    tests/fixtures/board/changes/006-draft-purge/build:
    round-1.md

### Call 13

Command:
    grep -n "fixtures\" / \"board\"\|fixtures/board\|FIXTURE\|014-draft-notify\|013-draft-rename" tests/*.py | head -20; cat tests/fixtures/board/changes/002-draft-history/intent.md | head -20; head -5 tests/fixtures/board/changes/002-draft-history/spec.md
Exit: 0
Output:
    stage: design
    created: 2026-11-10
    updated: 2026-11-12
    idea:
    depends_on:
    ---

    # 002 — Draft history

    ## Problem

    An edit can't be undone.

    ## Outcome

    # 002 — Draft history · spec

    ## Requirements

    1. **R1.** A draft lists its last ten versions.

### Call 14

Command:
    sed -n 1740,1800p tests/test_board.py; cat tests/fixtures/board/changes/001-draft-labels/intent.md
Exit: 0
Output:
    stage: plan
    created: 2026-11-10
    updated: 2026-11-12
    idea:
    depends_on:
    ---

    # 001 — Label drafts

    ## Problem

    Drafts can't be told apart.

    ## Outcome

    - A label on each draft.

    ## Open questions

    - ~~Which drafts count?~~ Resolved: every saved one.

### Call 15

Command:
    grep -n '"progress"\|\["progress"\]\|progress\.kind\|\.kind ==' scripts/sdlc.py scripts/board.py scripts/board.html | head -20; grep -n "^def _json_rows\|^COSTS" scripts/factory_records.py
Exit: 0
Output:
    scripts/board.html:496:  const land = p.kind === "land";
    scripts/board.html:522:  return h("div", { class: "progress" }, parts);
    scripts/board.html:585:    ...(c.progress && c.progress.kind === "land" ? c.progress.problems || [] : []),
    scripts/board.py:201:        p for c in changes if (p := c.get("progress")) and p.get("kind") == "land"
    scripts/board.py:463:        entry["progress"] = read(
    scripts/board.py:468:        if entry["progress"] and entry["progress"]["kind"] == "build":
    scripts/board.py:469:            entry["progress"]["plan"] = read(
    scripts/board.py:482:    landing = entry.get("progress") or {}
    scripts/board.py:861:    landing = entry.get("progress") or {}
    198:COSTS = Path("runs") / "costs.jsonl"
    1230:def _json_rows(text: str) -> list[dict]:

### Call 16

Command:
    sed -n 850,875p scripts/board.py; grep -n "def next_action" -A30 scripts/board.py | grep -n "progress\|plan" 
Exit: 0
Output:
        still to make or a look to acknowledge, a gate reason the hand gate clears, the approver's
        decision, a factory build, a red gate, then the stage's own step
        (`PRECEDENCE` and `BOTH` in `tests/test_board.py` pin every pair)."""
        stage, tier = entry.get("seen") or entry["stage"], entry["tier"]
        landing = entry.get("progress") or {}
        # A stopped rebase comes first: until it ends, no step of the stage's applies, and its
        # conflicted files may be what won't read. A factory landing's agent resolves its own
        # (the record names `resolve`, no stop): the person waits, or lands it again if its session
        # ended. Any other, `sdlc.py resolve` finishes or undoes, and an undo keeps what was resolved
        # under `refs/sdlc/end/<branch>` (`sdlc.RESOLVE_REFS`).
        resolving = landing.get("kind") == "land" and landing.get("step") == "resolve"
        if entry.get("rebasing") and resolving and not landing.get("stopped"):
            return (
                "its agent is resolving a conflict: wait for it, or "
                f"/sdlc-factory:land {entry['id']} if its session ended"
            )
        if entry.get("rebasing"):
            ident = entry["id"]
            return (
    14:861-    landing = entry.get("progress") or {}

### Call 17

Command:
    sed -n 1,30p tests/test_board.py | grep -n "import"; sed -n 77,135p tests/test_board.py
Exit: 0
Output:
        _write(three / "decisions.md", "# Decisions\n\n"
               "- [x] D1 (code round 1, default): CSV or JSON → decided: CSV\n"
               "- [ ] D2 (builder round 2, default): keep the old flag\n")  # fmt: skip

        four = _change(root, "004-draft-purge", 1, "build", "Draft purge")
        _write(four / "runs" / "builder.sessions", "s-2\n")
        _write(four / "reviews" / "round-1" / "code.md", "Looks fine to me.\n")
        _write(four / "decisions.md", "- [ ] D1 (code round 1, blocking): purge after 30 or 90 days?\n")

        _change(root, "005-old-thing", 1, "shipped", "Old thing")
        return root


    def _cards(root: Path) -> dict[str, dict]:
        return {c["change"]: c for c in board.state(root)["changes"]}


    @pytest.mark.portable
    def test_every_open_change_is_on_the_board_with_its_next_step(repo) -> None:
        cards = _cards(repo)

### Call 18

Command:
    grep -n "^sdlc\b\|^sdlc =\|^board =" tests/test_board.py | head; uv run --group dev pytest tests/test_board.py::test_a_designing_card_shows_its_spec_step -q 2>&1 | tail -8
Exit: 0
Output:
    37:sdlc = _load("sdlc_board_under_test", ROOT / "scripts" / "sdlc.py")
    39:board = sdlc._load_board()
    >       assert running["kind"] == "spec" and running["step"] == "spec"
                   ^^^^^^^^^^^^^^^
    E       TypeError: 'NoneType' object is not subscriptable

    tests/test_board.py:1004: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_designing_card_shows_its_spec_step - TypeE...
    1 failed in 6.42s

### Call 19

Command:
    uv run --group dev pytest tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_a_run_without_a_record_has_no_track -q 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 2.99s

### Call 20

Command:
    cd <path-to-clone>/.claude/worktrees/319-designing-card-spec-step/tests/fixtures/board/changes && cat gates; for d in */; do printf '%s ' "$d"; grep -m1 '^stage:' $d/intent.md; ls $d; done 2>/dev/null | head -60; cat 002-draft-history/spec.md
Exit: 0
Output:
    intent.md
    reviews
    runs
    012-draft-publish/ stage: shipped
    build
    decision.md
    intent.md
    reviews
    runs
    013-draft-rename/ stage: build
    build
    # 002 — Draft history · spec

    ## Requirements

    1. **R1.** A draft lists its last ten versions.

    ## Design

    One function.

### Call 21

Command:
    find . -name costs.jsonl | head -2 | xargs head -2; cat 001-draft-labels/intent.md | sed -n 1,12p
Exit: 0
Output:
    {"session": "s-builder", "role": "builder", "model": "opus", "cost_usd": 1.2, "duration_ms": 600000}
    {"session": "s-code", "role": "code", "model": "sonnet", "cost_usd": 0.3, "duration_ms": 120000}
    ---
    id: 001
    slug: draft-labels
    tier: 1
    impact: minor
    stage: plan
    created: 2026-11-10
    updated: 2026-11-12
    idea:
    depends_on:
    ---

### Call 22

Command:
    mkdir -p 015-draft-filters/runs 016-draft-folders/runs && cat > 015-draft-filters/intent.md <<'EOF'
    ---
    id: 015
    slug: draft-filters
    tier: 2
    impact: minor
    stage: plan
    created: 2026-11-10
    updated: 2026-11-12
    idea:
    depends_on:
    ---

    # 015 — Filter drafts

    ## Problem

    A long list of drafts can't be narrowed.

    ## Outcome

    - Drafts filter by label and by date.
    EOF
    cat > 016-draft-folders/intent.md <<'EOF'
    ---
    id: 016
    slug: draft-folders
    tier: 2
    impact: minor
    stage: plan
    created: 2026-11-10
    updated: 2026-11-12
    idea:
    depends_on:
    ---

    # 016 — Draft folders

    ## Problem

    Drafts can't be grouped.

    ## Outcome

    - A draft sits in one folder, and a folder lists its drafts.
    EOF
    for n in 015-draft-filters:015 016-draft-folders:016; do d=${n%%:*}; printf '# %s — spec\n\n<Numbered requirements.>\n<Design.>\n' "${n##*:}" > $d/spec.md; done
    printf 'fixture-spec-015\n' > 015-draft-filters/runs/spec-writer.sessions
    printf 'fixture-spec-016\n' > 016-draft-folders/runs/spec-writer.sessions
    printf '{"session": "fixture-spec-016", "role": "spec-writer", "model": "opus", "cost_usd": 0.8, "duration_ms": 420000}\n' > 016-draft-folders/runs/costs.jsonl
    printf '# 016 — Draft folders · spec\n\n## Requirements\n\n1. **R1.** A draft sits in one folder.\n' > 016-draft-folders/runs/spec-draft.md
    ls -R 015-draft-filters 016-draft-folders
Exit: 0
Output:
    015-draft-filters:
    intent.md
    runs
    spec.md

    015-draft-filters/runs:
    spec-writer.sessions

    016-draft-folders:
    intent.md
    runs
    spec.md

    016-draft-folders/runs:
    costs.jsonl
    spec-draft.md
    spec-writer.sessions

### Call 23

Command:
    cd <path-to-clone>/.claude/worktrees/319-designing-card-spec-step && uv run --group dev pytest tests/test_board.py::test_the_board_fixture_shows_every_card_state -q 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 8.26s

### Call 24

Command:
    uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_modules.py tests/test_board_browser.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 80%]
    ........................................................................ [ 93%]
    ..................................                                       [100%]
    509 passed, 29 skipped in 88.04s (0:01:28)

### Call 25

Command:
    uv run --group dev ruff check scripts/board.py scripts/factory_records.py tests/test_board.py && uv run --group dev ruff format --check scripts/board.py scripts/factory_records.py tests/test_board.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

### Call 26

Command:
    grep -rn "step track\|first spec draft\|records no step" docs README.md plugins/factory/README.md | head
Exit: 0
Output:
    docs/FEATURES.md:156:- **`step track`**: a factory run's round as a row of its steps, the current one timed. Specified: `scripts/board.html`. Depends on: `factory`.

### Call 27

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M scripts/board.py
     M scripts/factory_records.py
     M tests/fixtures/board/build.sh
     M tests/test_board.py
    ?? .sdlc/work/319-designing-card-spec-step/
    ?? tests/fixtures/board/changes/015-draft-filters/
    ?? tests/fixtures/board/changes/016-draft-folders/
    dd9537a6 Retire 2026-11-22-47

## Run 2

Session: b55745ee-02d5-40cf-91da-0b853ffaed6e
Task: mend

### Call 1

Command:
    uv run --group dev pytest tests/test_board.py::test_a_designing_card_shows_its_spec_step tests/test_board.py::test_a_run_without_a_record_has_no_track -q
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 0.70s

### Call 2

Command:
    uv run --group dev pytest tests/test_board.py::test_the_board_fixture_shows_every_card_state -q
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 4.13s

### Call 3

Command:
    uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_modules.py tests/test_board_browser.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ......ss....................................s.sssssss................... [ 13%]
    .s.....................................s..........s..................... [ 26%]
    ...ssssss......ss.s.ss....s.....s.......s.............s......s.......... [ 40%]
    ........................................................................ [ 53%]
    ........................................................................ [ 66%]
    ........................................................................ [ 80%]
    ........................................................................ [ 93%]
    ..................................                                       [100%]
    509 passed, 29 skipped in 156.22s (0:02:36)

