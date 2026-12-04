# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 648aad7a-0214-4501-b1e3-8f7c620c3bfc
Task: build

### Call 1

Command:
    ls .sdlc/work/283-board-stop-lines-fold && cat .sdlc/work/283-board-stop-lines-fold/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - In `board.html`, build `progressRow()`'s early-stop lines with the neutral state class 260 uses
      for mending, and route `c.problems` through 260's fold helper; every node still built with
      `textContent`.
    - A fixture card for each case under `tests/fixtures/board/`, and tests in `tests/test_board.py`
      beside 260's.

    ## Constraints

    - The board writes nothing and serves `127.0.0.1` alone; every node is built with `textContent`,
      never from HTML.
    - `column()` and `needs_of()` are unchanged: only how a card draws what it already reads.

    ## Open questions

    - With a single stopped-early reason, one neutral line or still a fold?
    ?? .sdlc/work/283-board-stop-lines-fold/
    dca251e Close 276-stop-on-agent-ledger-edit
    78227d5 A factory run stops when an agent edits decisions.md or spec.md
    191b1c4 Close 274-decision-records-version

### Call 2

Command:
    sed -n 380,620p scripts/board.html && grep -n "flag\|details\|problems\|stopped early\|function fold\|mending" scripts/board.html | head -80
Exit: 0
Output:
    518:  const n = problems.length;
    519:  return h("details", { class: "fold", "data-fold": c.change },
    521:    h("ul", {}, problems.map(problemLine)));
    537:  const flags = [];
    538:  for (const p of c.problems || []) flags.push(h("div", { class: "flag" }, p));
    539:  // A stop says what it needs in one line (260): one its supervisor is mending (233) a state line,
    541:  // its way on the `next:` line. Its problems, or a landing's stop's, fold under the card.
    542:  const mending = c.progress && c.progress.step === "mend";
    543:  const mend = mending ? c.mending || {} : null;
    544:  const state = mend ? `mending the ${mend.role || "builder"}: asking it again for ` +
    547:    ...((c.stopped && c.stopped.problems) || []),
    548:    ...(c.progress && c.progress.kind === "land" ? c.progress.problems || [] : []),
    550:  // A signal flags the card only at the stage it belongs to, as its column does (board.py).
    551:  for (const d of c.stage === "build" ? c.pending || [] : []) flags.push(h("div", { class: "flag" }, `${d.id} waits on you: ${d.text}`));
    552:  if (c.stage === "test" && c.decision === "ESCALATE" && !c.answered) flags.push(h("div", { class: "flag" }, "the approver escalated it to you"));
    580:    flags,
    650:  const unfolded = new Set([...document.querySelectorAll("details.fold[open]")].map((d) => d.dataset.fold));
    652:    ? document.activeElement.closest("details.fold") : null;
    662:  for (const d of $("board").querySelectorAll("details.fold")) d.open = unfolded.has(d.dataset.fold);
    664:    const back = document.querySelector(`details.fold[data-fold="${CSS.escape(heldFold.dataset.fold)}"] summary`);

### Call 3

Command:
    grep -n "fold\|260\|mending\|\.state\b\|def test_\|node\|playwright" tests/test_board.py | head -120; ls tests/fixtures/board/ 2>/dev/null | head -30; sed -n 85,110p scripts/board.html; grep -n "needs-you\|column ===\|\.needs\b\|\.state " scripts/board.html | head
Exit: 0
Output:
      font-size: 12px; color: var(--muted); background: var(--panel); border: 1px solid var(--line);
      border-top: 0; border-radius: 0 0 8px 8px; padding: 4px 12px 6px; box-shadow: var(--shadow);
    }
    .card-wrap:has(> .card.needs-you) .fold { border-left: 3px solid var(--stop); }
    .fold summary { cursor: pointer; }
    .fold summary:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
    .fold ul { margin: 4px 0 0; padding-left: 1.2em; color: var(--ink); overflow-wrap: anywhere; }
    .fold li + li { margin-top: 4px; }
    .fold code { font-size: 11.5px; }
    .rounds { margin-top: 6px; display: grid; gap: 4px; }
    56:.col.needs-you .col-head h2 { color: var(--stop); }
    65:.card.needs-you { border-left: 3px solid var(--stop); }
    92:.needs { margin-top: 6px; font-size: 12px; font-weight: 600; color: var(--stop); overflow-wrap: anywhere; }
    95:.state { font-size: 12px; color: var(--muted); margin-top: 6px; overflow-wrap: anywhere; }
    104:.card-wrap:has(> .card.needs-you) .fold { border-left: 3px solid var(--stop); }
    231:  { key: "needs-you", label: "Needs you", who: "what each card says it needs" },
    241:    ? [...COLUMNS.filter((c) => c.key === "needs-you"), ...COLUMNS.filter((c) => c.key !== "needs-you")]
    581:    c.needs && c.needs.length ? h("div", { class: "needs" }, `needs you: ${c.needs.join(" · ")}`) : null,
    655:    const cards = st.changes.filter((c) => c.column === col.key);
    692:    const need = st.changes.filter((c) => c.column === "needs-you").length;

### Call 4

Command:
    grep -rln "details.fold\|\"fold\"\|fold(c\|class: \\\\\"state\|260" tests/ | head; ls tests/fixtures/board/changes; cat tests/fixtures/board/build.sh | head -60
Exit: 0
Output:
      name=$(basename "$src")
      tree=".claude/worktrees/$name"
      g worktree add -q -b "$name" "$tree" main
      mkdir -p "$tree/.sdlc/work"
      cp -R "${src%/}" "$tree/.sdlc/work/$name"
      step="$tree/.sdlc/work/$name/runs/step.md"
      if [ -f "$step" ]; then
        sed "s/^SINCE: @NOW@\$/SINCE: $(date -u +%Y-%m-%dT%H:%M:%SZ)/" "$step" > "$step.new"
        mv "$step.new" "$step"
      fi
      verdict=$(sed -n "s/^$name //p" "$changes/gates")
      if [ "$verdict" = fail ]; then
        printf 'red\n' > "$tree/RED"
      fi
      g -C "$tree" add -A
      g -C "$tree" commit -q -m "$name"
      if [ -n "$verdict" ]; then
        (cd "$tree" && uv run --quiet --script "$sdlc" gate "$name" > /dev/null) || true
      fi
    done

### Call 5

Command:
    grep -n "fold\|260\|def test_\|fixture\|state\b" tests/test_board_browser.py | head -80; grep -n "fixtures/board\|FIXTURE\|260" tests/test_board.py | head
Exit: 0
Output:
    173:        assert fold.locator("summary").inner_text().strip() == "3 problems"
    174:        fold.locator("summary").click()
    175:        assert fold.get_attribute("open") is not None
    178:        cut = fold.locator("code[title]").first
    184:def test_an_open_fold_stays_open_across_a_poll(board_url, chromium) -> None:
    185:    """260: a poll that rebuilds the cards keeps a fold the person opened open, its focus kept."""
    191:    summary = page.locator(f'details.fold[data-fold="{name}"] summary')
    195:    folder = next(root.glob(f".claude/worktrees/{name}/.sdlc/work/{name}"))
    196:    (folder / "notes.md").write_text("# Notes\n", encoding="utf-8", newline="\n")
    198:    fold = page.locator(f'details.fold[data-fold="{name}"]')
    199:    assert fold.get_attribute("open") is not None
    200:    held = "() => document.activeElement.closest('details.fold')?.dataset.fold"
    1678:FIXTURE = ROOT / "tests" / "fixtures" / "board"
    1685:    records = sorted((FIXTURE / "changes").glob(f"*/{factory.STOPPED}"))
    1698:    records = sorted((FIXTURE / "changes").glob(f"*/{factory.LAND_STEP}"))
    1717:        ["sh", str(FIXTURE / "build.sh"), str(FIXTURE / "changes"), str(repo)],
    1722:    assert set(cards) == {p.name for p in (FIXTURE / "changes").iterdir() if p.is_dir()}
    1728:    # 260: a stop the supervisor is mending, and one waiting on the person, each with long
    2621:    and the problems of a stop in the card's fold, in text (260)."""
    3566:    assert '"mending" : "stopped"' not in page, "260: a mend is a state line, never a flag"

### Call 6

Command:
    sed -n 1,210p tests/test_board_browser.py; sed -n 1670,1780p tests/test_board.py; sed -n 2610,2640p tests/test_board.py; sed -n 3550,3575p tests/test_board.py
Exit: 0
Output:
        _mending_run(repo, "mend", 60)
        card = _cards(repo)["013-draft-escapes"]
        assert card["column"] == "building" and card["needs"] == [], card["needs"]
        steps = card["progress"]["steps"]
        assert steps[0] == {"name": "build", "state": "current", "label": "mending builder"}
        assert [s["state"] for s in steps[1:]] == ["todo"] * (len(board.TRACK) - 1)
        assert card["progress"]["elapsed"] >= 60 and card["progress"]["typical"] is None
        assert card["next"].startswith("the factory is mending the builder: wait for it"), card["next"]
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        assert 'c.progress.step === "mend"' in page and "`mending the ${mend.role" in page
        assert '"mending" : "stopped"' not in page, "260: a mend is a state line, never a flag"
        _mending_run(repo, "rerun", 60)
        card = _cards(repo)["013-draft-escapes"]
        assert card["column"] == "needs-you" and card["progress"] is None
        assert card["needs"] == ["stopped: fix its cause and rerun"]
        _mending_run(repo, "mend", sdlc.factory_records.AGENT_TIMEOUT + 60)
        card = _cards(repo)["013-draft-escapes"]
        assert card["column"] == "needs-you" and card["progress"] is None
        [need] = card["needs"]
        assert need.startswith("stopped: mending the builder since ") and need.endswith(

### Call 7

Command:
    cd tests/fixtures/board/changes && cat gates; for d in */; do echo "== $d"; find $d -type f | sort; done; grep -rl "UNTESTABLE\|STUCK\|EARLY\|untestable" . ; uv run --group dev python -c "import playwright; print('pw ok')"
Exit: 0
Output:
    011-draft-preview/runs/builder.sessions
    == 012-draft-publish/
    012-draft-publish/build/round-1.md
    012-draft-publish/decision.md
    012-draft-publish/intent.md
    012-draft-publish/reviews/land-1/behaviour.md
    012-draft-publish/reviews/round-1/code.md
    012-draft-publish/runs/builder.sessions
    012-draft-publish/runs/land-step.md
    == 013-draft-rename/
    013-draft-rename/build/round-1.md
    013-draft-rename/intent.md
    013-draft-rename/runs/builder.sessions
    013-draft-rename/runs/step.md
    013-draft-rename/runs/stopped.md
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `<path-to-clone>/.claude/worktrees/283-board-stop-lines-fold/.venv` and will be i
    Using CPython 3.12.12
    Creating virtual environment at: <path-to-clone>/.claude/worktrees/283-board-stop-lines-fold/.venv
    Installed 12 packages in 70ms
    pw ok

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/283-board-stop-lines-fold && grep -n "early\|untestable\|stuck" scripts/board.py scripts/factory_records.py | head -40; grep -n '"problems"\|problems.append\|problems =' scripts/board.py | head -30; sed -n 840,875p tests/test_board.py
Exit: 0
Output:
        out = {"next": "approve", "round": 2, "limit": 3, "reviewers": FULL, "stuck": [stuck],
               "untestable": [line]}  # fmt: skip
        _write(folder / factory.STEP, factory.step_text(out, "2026-11-17T10:00:00Z"))
        card = _cards(repo)["016-draft-tags"]
        progress = card["progress"]
        assert progress["early"] == {"stuck": [stuck], "untestable": [line]}
        assert _states(card) == TRACKS["approve"] and progress["step"] == "approve"
        assert progress["steps"][-1]["label"] == "approve (stuck, untestable)"
        out["untestable"] = []
        _write(folder / factory.STEP, factory.step_text(out, "2026-11-17T10:00:00Z"))
        assert _cards(repo)["016-draft-tags"]["progress"]["steps"][-1]["label"] == "approve (stuck)"
        assert card["column"] == "building" and card["needs"] == [], "the approver is still to decide"
        script = _page_parts()[1]
        row = re.search(r"function progressRow\(p\) \{(.*?)\n\}", script, re.S).group(1)
        assert re.search(r"p\.early.*stuck.*\"flag\".*stopped early", row, re.S), row
        assert re.search(r"p\.early.*untestable.*\"flag\".*stopped early", row, re.S), row


    @pytest.mark.portable
    def test_the_step_record_drops_an_empty_untestable_answer() -> None:

### Call 9

Command:
    rm -rf /tmp/fx283 && sh tests/fixtures/board/build.sh tests/fixtures/board/changes /tmp/fx283 && uv run --group dev python -c "
    import importlib.util,sys
    s=importlib.util.spec_from_file_location('sdlc','scripts/sdlc.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    b=m._load_board()
    for c in b.state(__import__('pathlib').Path('/tmp/fx283'))['changes']:
      print(c['change'],c['column'],c['problems'],(c.get('progress') or {}).get('early'))
    " 2>&1 | grep -v VIRTUAL; cat tests/fixtures/board/changes/005-draft-sharing/runs/step.md
Exit: 0
Output:
    001-draft-labels planned [] None
    002-draft-history designing [] None
    003-draft-export building [] None
    004-draft-search ready [] None
    005-draft-sharing building [] None
    006-draft-purge needs-you [] None
    007-draft-tags needs-you [] None
    008-draft-import needs-you [] None
    009-draft-merge ready [] None
    010-draft-archive landing [] None
    011-draft-preview needs-you ['reviews/round-1/code.md holds no VERDICT: PASS or VERDICT: CHANGES the script reads (first, or the only answer it gives)'] None
    012-draft-publish landing [] None
    013-draft-rename building [] None
    STEP: review
    ROUND: 1
    LIMIT: 2
    REVIEWERS: code, test

### Call 10

Command:
    sed -n 815,860p scripts/board.py; grep -n "def needs_of" -A40 scripts/sdlc.py | grep -n "problem" 
Exit: 0
Output:
            return f"{decide}, and fix what its problems name" if ids else "fix what its problems name"
        # A ship by hand under way (245): ship's session has it, and asks the person only its question.
        if ship := entry.get("shipping"):
            if ship["step"] == "asking":
                return (
                    f"answer ship's question in the session running /sdlc:ship {entry['id']} (rerun "
                    "it if that session ended)"
                )
            return (
                f"ship is at {ship['step']}: wait for it, or /sdlc:ship {entry['id']} if its session "
                "ended"
            )
        # A landing under way is the factory's, before its commit and after: never the hand-run
        # close or ship, until it stops, when the person takes it on.
        # A change already shipped, as a landing that stopped at its close is, is closed by hand, not
        # shipped again.
        if landing.get("kind") == "land" and landing.get("stopped"):
    3:5834-    `id`, `tier`, `problems`, `stopped`, `mending` (`factory_records.mending()`), `parked` and
    8:5839-    Every problem first, at any stage; then, while a ship by hand is under way (245), nothing
    21:5852-    needs = [f"fix: {p}" for p in rec.get("problems") or []]

### Call 11

Command:
    sed -n 335,400p scripts/board.py; sed -n 525,600p scripts/board.py; cat tests/fixtures/board/changes/011-draft-preview/reviews/round-1/code.md tests/fixtures/board/changes/013-draft-rename/runs/step.md
Exit: 0
Output:
        key = "rework" if step == "fix" else step
        found = (history or {}).get(f"{key}/{entry['tier']}") if running else None
        typical = found["seconds"] if found else None
        fraction = None
        if typical and elapsed is not None:
            fraction = round(min(elapsed / typical, CAP), 3)
        return {
            "kind": "build", "steps": steps, "round": rnd, "limit": rec["limit"], "step": step,
            "paused": paused, "stopped": False, "problems": [], "moves": None, "early": early,
            "elapsed": elapsed, "typical": typical if fraction is not None else None,
            "fraction": fraction, "samples": found["samples"] if fraction is not None else None,
            "plan": None,
        }  # fmt: skip
    Looks fine to me.
    STEP: mend
    ROUND: 1
    LIMIT: 3
    REVIEWERS:
    SINCE: @NOW@
    ROLE: builder

### Call 12

Command:
    grep -n "def findings_entries" -A50 scripts/sdlc.py | grep -n "problems\|append" | head; grep -n "errors.append\|errors +=" scripts/sdlc.py | head -20; grep -n "STUCK_RE\|UNTESTABLE_RE" scripts/factory_records.py | head -4; grep -n "def step_text" -A30 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    3731-    if after:
    3732-        lines.append(f"AFTER: {after}")
    3733-    if out.get("depth") in ("full", "light"):
    3734-        lines.append(f"DEPTH: {out['depth']}")
    3735-    if out.get("role"):
    3736-        lines.append(f"ROLE: {out['role']}")
    3737-    lines += early_lines(out.get("stuck") or [], out.get("untestable") or [])
    3738-    return "\n".join(line.rstrip() for line in lines) + "\n"
    3739-
    3740-
    3741-def _record_step(folder: Path, out: dict) -> None:
    3742-    """Write `runs/step.md` for this reading, keeping the record's `SINCE:` while its step and
    3743-    round hold, and on a pause (`PAUSES`) the step it paused at."""
    3744-    path = folder / STEP
    3745-    try:
    3746-        old = read_step(path.read_text(encoding="utf-8", errors="replace"))
    3747-    except OSError:
    3748-        old = None
    3749-    same = old and old["step"] == out["next"] and old["round"] == out.get("round")
    3750-    since = old["since"] if same and old["since"] else _utc_now()

### Call 13

Command:
    sed -n 1340,1400p scripts/sdlc.py; grep -n "^EVIDENCE_HEADING\|^FINDINGS =" scripts/sdlc.py; grep -n "def early_lines" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
                unfinished()
                command = None
                inside = line.strip() == EVIDENCE_HEADING
                continue
            if not inside:
    1296:FINDINGS = "findings.md"
    1323:EVIDENCE_HEADING = "## Evidence"
    3685:def early_lines(stuck: list[str], untestable: list[str]) -> list[str]:
    3686-    """The lines a record carries for a run stopped early (`early_stop()`): `- STUCK:` for each
    3687-    change its arbiter kept two rounds running, `- UNTESTABLE:` for each requirement its builder
    3688-    says no test can show. For the board's card; the loop never reads them back."""
    3689-    lines = [f"- STUCK: {' '.join(s.split())}" for s in stuck or ()]
    3690-    return lines + [f"- UNTESTABLE: {' '.join(u.split())}" for u in untestable or ()]
    3691-
    3692-
    3693-def _utc_now() -> str:
    3694-    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    3695-
    3696-
    3697-def read_step(text: str) -> dict | None:

### Call 14

Command:
    grep -n "fold\|\"flag\"\|c\.problems\|013-draft\|len(cards)" tests/test_board.py | grep -v "^.*def _" | head -30; grep -rn "draft-rename\|013-draft" tests/*.py .sdlc/*.toml 2>/dev/null | grep -v test_board_browser | head; grep -n "<script" scripts/board.html; find tests/fixtures/board/changes/008-draft-import -type f -exec sh -c 'echo "--- $1"; cat "$1"' _ {} \;
Exit: 0
Output:
    $ ./check.sh
    12 passed
    exit: 0
    --- tests/fixtures/board/changes/008-draft-import/runs/builder.sessions
    s-builder
    --- tests/fixtures/board/changes/008-draft-import/reviews/round-1/verified.md
    - KEPT: code: src/import.py:12: read the front matter
    --- tests/fixtures/board/changes/008-draft-import/reviews/round-1/code.md
    VERDICT: CHANGES
    - CHANGE: src/import.py:12: read the front matter

    ## Notes

    Read.
    --- tests/fixtures/board/changes/008-draft-import/reviews/round-2/code.md
    VERDICT: PASS

    ## Notes

    Read.

### Call 15

Command:
    cat tests/fixtures/board/changes/005-draft-sharing/intent.md tests/fixtures/board/changes/011-draft-preview/intent.md; cat tests/fixtures/board/changes/005-draft-sharing/build/round-1.md; ls .sdlc/templates 2>/dev/null; ls templates | head -30
Exit: 0
Output:
    - ~~Which drafts count?~~ Resolved: every saved one.
    Built slice 1.

    ## Evidence

    $ ./check.sh
    12 passed
    exit: 0
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md

### Call 16

Command:
    cat templates/plan.md
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 17

Command:
    cd <path-to-clone>/.claude/worktrees/283-board-stop-lines-fold/tests/fixtures/board/changes && mkdir -p 014-draft-notify/build 014-draft-notify/reviews/round-1 014-draft-notify/reviews/round-2 014-draft-notify/runs && cat > 014-draft-notify/intent.md <<'EOF'
    ---
    id: 014
    slug: draft-notify
    tier: 1
    impact: minor
    stage: build
    created: 2026-11-10
    updated: 2026-11-12
    idea:
    depends_on:
    ---

    # 014 — Notify on a shared draft

    ## Problem

    A reader never hears that a draft was shared.

    ## Outcome

    - Sharing a draft notifies its reader.

    ## Open questions

    - ~~Which drafts count?~~ Resolved: every saved one.
    EOF
    for r in 1 2; do printf 'Built slice 1.\n\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n' > 014-draft-notify/build/round-$r.md; printf 'VERDICT: CHANGES\n- CHANGE: src/notify.py:8: send once per reader\n\n## Notes\n\nRead.\n' > 014-draft-notify/reviews/round-$r/code.md; printf -- '- KEPT: code: src/notify.py:8: send once per reader\n' > 014-draft-notify/reviews/round-$r/verified.md; done
    printf 's-builder\n' > 014-draft-notify/runs/builder.sessions
    cat > 014-draft-notify/runs/step.md <<'EOF'
    STEP: approve
    ROUND: 2
    LIMIT: 3
    REVIEWERS: code
    SINCE: @NOW@
    - STUCK: code: src/notify.py:8: send once per reader
    - UNTESTABLE: R1: the notification reads well in a mail client, judged by eye
    EOF
    cat > 011-draft-preview/findings.md <<'EOF'
    # Findings

    > The review of the change: each finding, and what was done about it.

    ## Evidence

    $ uv run --group dev pytest -q tests/test_preview.py && git diff --stat main...HEAD -- src/preview.py src/render.py
    EOF
    cd ../../../.. && uv run --group dev python - <<'EOF' 2>&1 | grep -v VIRTUAL
    import importlib.util,subprocess,shutil,pathlib,sys
    sys.path.insert(0,'plugins/factory/scripts')
    s=importlib.util.spec_from_file_location('f','plugins/factory/scripts/factory.py');f=importlib.util.module_from_spec(s);s.loader.exec_module(f)
    t=pathlib.Path('tests/fixtures/board/changes/014-draft-notify/runs/step.md').read_text()
    print(f.read_step(t))
    shutil.rmtree('/tmp/fx283',ignore_errors=True)
    subprocess.run(['sh','tests/fixtures/board/build.sh','tests/fixtures/board/changes','/tmp/fx283'],check=True)
    s=importlib.util.spec_from_file_location('sdlc','scripts/sdlc.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    for c in m._load_board().state(pathlib.Path('/tmp/fx283'))['changes']:
      if c['id'] in ('011','014'): print(c['change'],c['column'],c['problems'],c['needs'],(c.get('progress') or {}).get('early'),(c.get('progress') or {}).get('steps'))
    EOF
Exit: 0
Output:
    {'step': 'approve', 'round': 2, 'limit': 3, 'reviewers': ['code'], 'since': None, 'after': None, 'stuck': ['code: src/notify.py:8: send once per reader'], 'untestable': ['R1: the notification reads well in a mail client, judged by eye'], 'd
    011-draft-preview needs-you ['findings.md: ## Evidence: `$ uv run --group dev pytest -q tests/test_preview.py && git diff --stat main...HEAD -- src/preview.py src/render.py` has no `exit:` line', 'reviews/round-1/code.md holds no VERDICT: P
    014-draft-notify building [] [] {'stuck': ['code: src/notify.py:8: send once per reader'], 'untestable': ['R1: the notification reads well in a mail client, judged by eye']} [{'name': 'build', 'state': 'done', 'label': 'build'}, {'name': 'g

### Call 18

Command:
    sed -i '' 's|git diff --stat main...HEAD -- src/preview.py src/render.py|git diff --stat -- src/preview.py src/render.py src/drafts.py|' tests/fixtures/board/changes/011-draft-preview/findings.md && cat tests/fixtures/board/changes/011-draft-preview/findings.md && uv run --group dev python - <<'EOF'
    import re,pathlib
    p=pathlib.Path('tests/test_board.py'); t=p.read_text()
    old='''    assert re.search(r"p\\.early.*stuck.*\\"flag\\".*stopped early", row, re.S), row
        assert re.search(r"p\\.early.*untestable.*\\"flag\\".*stopped early", row, re.S), row
    '''
    new='''    # 283: the approver, not the person, weighs an early stop: a neutral state line, never red.
        assert re.search(r"p\\.early.*\\"state\\".*stopped early", row, re.S), row
        assert '"flag"' not in row, "283: no early-stop line is a red flag"
    '''
    assert old in t; t=t.replace(old,new)
    old2='''    assert any(c["problems"] for c in cards.values()), "a file that won't read"
    '''
    new2='''    assert any(c["problems"] for c in cards.values()), "a file that won't read"
        # 283: a run stopped early with more than one reason, still the approver's, and a card whose
        # problems are many and long, so the shots show both folds.
        early = [(c.get("progress") or {}).get("early") or {} for c in factory_cards]
        assert any(len(e.get("stuck", []) + e.get("untestable", [])) >= 2 for e in early), "stopped early"
        assert any(
            len(c["problems"]) >= 2 and max(map(len, c["problems"])) > 120 for c in cards.values()
        ), "a card with long problems"
    '''
    assert old2 in t; t=t.replace(old2,new2); p.write_text(t)
    EOF
Exit: 0
Output:
    # Findings

    > The review of the change: each finding, and what was done about it.

    ## Evidence

    $ uv run --group dev pytest -q tests/test_preview.py && git diff --stat -- src/preview.py src/render.py src/drafts.py
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 19

Command:
    uv run --group dev pytest -q tests/test_board_browser.py tests/test_board.py::test_an_early_stop_shows_on_the_card tests/test_board.py::test_the_board_fixture_shows_every_card_state 2>&1 | tail -15
Exit: 0
Output:
    E           if (land && p.wait) parts.push(h("div", { class: "meta" }, p.wait));
    E           if (land && p.moves) parts.push(h("div", { class: "meta" }, `base moved ${p.moves} of ${p.limit || "?"} times`));
    E           // A run stopped early goes to the approver with rounds left: each reason, in plain words.
    E           for (const s of (p.early && p.early.stuck) || []) parts.push(h("div", { class: "flag" }, `stopped early: kept two rounds running: ${s}`));
    E           for (const u of (p.early && p.early.untestable) || []) parts.push(h("div", { class: "flag" }, `stopped early: no test can show ${u}`));
    E           return h("div", { class: "progress" }, parts);
    E       assert None
    E        +  where None = <function search at 0x102aad8a0>('p\\.early.*\\"state\\".*stopped early', '\n  const land = p.kind === "land";\n  const round = land ? `landing${p.round ? ` L${p.round}` : ""}`\n    : p.round ...("div", { class: "fl
    E        +    where <function search at 0x102aad8a0> = re.search
    E        +    and   re.DOTALL = re.S

    tests/test_board.py:871: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_an_early_stop_shows_on_the_card - AssertionE...
    1 failed, 5 passed in 26.08s

### Call 20

Command:
    sed -n 200,215p tests/test_board_browser.py
Exit: 0
Output:
        held = "() => document.activeElement.closest('details.fold')?.dataset.fold"
        assert page.evaluate(held) == name

### Call 21

Command:
    cat >> tests/test_board_browser.py <<'EOF'


    @pytest.mark.browser
    def test_a_stop_early_is_a_state_line_and_folds(board_url, chromium) -> None:
        """283: a run stopped early is the approver's to weigh, so nothing on its card is red; its
        reasons are one neutral line naming how many, folded open to each; one reason alone is one
        neutral line in full, and no fold."""
        root, url = board_url
        page = chromium.new_page()
        page.set_default_timeout(PATIENT)
        page.goto(url)
        name = "014-draft-notify"
        early = page.locator(f'.card[data-change="{name}"]')
        early.wait_for()
        assert early.locator(".flag").count() == 0
        assert early.locator(".state").inner_text() == "stopped early, for the approver: 2 reasons"
        assert page.evaluate(RED_LINES, name) == []

        fold = page.locator(f'details.fold[data-fold="{name} early"]')
        assert fold.get_attribute("open") is None
        assert fold.locator("summary").inner_text().strip() == "2 reasons it stopped early"
        fold.locator("summary").click()
        assert page.evaluate("() => document.getElementById('drawer').hidden")
        assert fold.locator("li").all_inner_texts() == [
            "kept two rounds running: code: src/notify.py:8: send once per reader",
            "no test can show R1: the notification reads well in a mail client, judged by eye",
        ]
        assert page.locator(f'details.fold[data-fold="{name}"]').count() == 0, "no problems to fold"

        one = """() => progressRow({kind: "build", steps: [], round: 2, limit: 3, fraction: null,
          elapsed: null, early: {stuck: [], untestable: ["R1: judged by eye"]}})
          .querySelector('.state').textContent"""
        assert page.evaluate(one) == "stopped early: no test can show R1: judged by eye"


    @pytest.mark.browser
    def test_a_cards_problems_fold_under_it(board_url, chromium) -> None:
        """283: a card's problems (a file that won't read) fold as a stop's do, one line naming how
        many, opening to each in full; the card's one red line is its `needs you:`, naming them by
        count, since a problem puts it under Needs you."""
        root, url = board_url
        page = chromium.new_page()
        page.set_default_timeout(PATIENT)
        page.goto(url)
        name = "011-draft-preview"
        card = page.locator(f'.card[data-change="{name}"]')
        card.wait_for()
        assert card.get_attribute("class").split() == ["card", "needs-you"]
        assert card.locator(".flag").count() == 0
        assert page.evaluate(RED_LINES, name) == [["needs", "needs you: fix its 2 problems"]]

        fold = page.locator(f'details.fold[data-fold="{name}"]')
        assert fold.get_attribute("open") is None
        assert fold.locator("summary").inner_text().strip() == "2 problems"
        fold.locator("summary").click()
        unfolded = page.evaluate(UNFOLDED, name)
        assert len(unfolded) == 2 and unfolded[0].startswith("findings.md: ## Evidence: `$ uv run")
        assert unfolded[0].endswith("src/drafts.py` has no `exit:` line"), unfolded
        assert unfolded[1].startswith("reviews/round-1/code.md holds no VERDICT"), unfolded
        cut = fold.locator("code[title]").first
        assert cut.inner_text().endswith("…") and len(cut.inner_text()) < 48
    EOF
    uv run --group dev pytest -q tests/test_board_browser.py -k "stop_early or problems_fold_under" 2>&1 | grep -E "Error|assert|passed|failed" | head -20
Exit: 0
Output:
    >       assert early.locator(".flag").count() == 0
    E       assert 2 == 0
    tests/test_board_browser.py:216: AssertionError
            assert card.get_attribute("class").split() == ["card", "needs-you"]
    >       assert card.locator(".flag").count() == 0
    E       assert 2 == 0
    tests/test_board_browser.py:250: AssertionError
    2 failed, 4 deselected in 6.94s

### Call 22

Command:
    uv run --group dev python - <<'EOF' 2>&1 | grep -v VIRTUAL
    import pathlib
    p=pathlib.Path('scripts/board.html'); t=p.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1,old; t=t.replace(old,new)
    rep('''  // A run stopped early goes to the approver with rounds left: each reason, in plain words.
      for (const s of (p.early && p.early.stuck) || []) parts.push(h("div", { class: "flag" }, `stopped early: kept two rounds running: ${s}`));
      for (const u of (p.early && p.early.untestable) || []) parts.push(h("div", { class: "flag" }, `stopped early: no test can show ${u}`));
    ''','''  // A run stopped early goes to the approver with rounds left, not yet to the person (283): a
      // state line, never red. One reason is said in full; more are counted, and fold under the card.
      const reasons = earlyReasons(p);
      if (reasons.length === 1) parts.push(h("div", { class: "state" }, `stopped early: ${reasons[0]}`));
      if (reasons.length > 1) parts.push(h("div", { class: "state" }, `stopped early, for the approver: ${reasons.length} reasons`));
    ''')
    rep('''function progressRow(p) {''','''// A run's stopped-early reasons, each in plain words.
    function earlyReasons(p) {
      const early = p.early || {};
      return [
        ...(early.stuck || []).map((s) => `kept two rounds running: ${s}`),
        ...(early.untestable || []).map((u) => `no test can show ${u}`),
      ];
    }

    function progressRow(p) {''')
    rep('''// A stop's problems, folded under its card (260): its one line says what the stop needs, and
    // these are the detail behind it, opened on asking.
    function fold(c, problems) {
      const n = problems.length;
      return h("details", { class: "fold", "data-fold": c.change },
        h("summary", {}, `${n} problem${n === 1 ? "" : "s"}`),
        h("ul", {}, problems.map(problemLine)));
    }''','''// What folds under a card (260), opened on asking: a card's problems, its stop's or its
    // landing's, whose one line above says what they need, and a run's stopped-early reasons (283),
    // whose state line counts them. `key` names the fold, so a poll keeps it open.
    function fold(key, summary, items) {
      return h("details", { class: "fold", "data-fold": key },
        h("summary", {}, summary), h("ul", {}, items.map(problemLine)));
    }

    const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;''')
    rep('''  const flags = [];
      for (const p of c.problems || []) flags.push(h("div", { class: "flag" }, p));
    ''','''  const flags = [];
    ''')
    rep('''  const folded = [
        ...((c.stopped && c.stopped.problems) || []),''','''  // A card's own problems (a file that won't read) fold with its stop's (283): each puts the card
      // under Needs you, and its `needs you:` line counts them rather than saying each in full again.
      const problems = c.problems || [];
      const folded = [
        ...problems,
        ...((c.stopped && c.stopped.problems) || []),''')
    rep('''    c.needs && c.needs.length ? h("div", { class: "needs" }, `needs you: ${c.needs.join(" · ")}`) : null,''','''    needs.length ? h("div", { class: "needs" }, `needs you: ${needs.join(" · ")}`) : null,''')
    rep('''  // A signal flags the card only at the stage''','''  const fixes = new Set(problems.map((p) => `fix: ${p}`));
      const own = (c.needs || []).filter((n) => !fixes.has(n));
      const needs = own.length < (c.needs || []).length ? [`fix its ${plural(problems.length, "problem")}`, ...own] : own;
      const reasons = factory && c.progress ? earlyReasons(c.progress) : [];
      // A signal flags the card only at the stage''')
    rep('''  const factory = c.mode === "factory";
      // The approver's word''','''  // The approver's word''')
    rep('''  const mending = c.progress && c.progress.step === "mend";''','''  const factory = c.mode === "factory";
      const mending = c.progress && c.progress.step === "mend";''')
    rep('''  return folded.length ? h("div", { class: "card-wrap" }, button, fold(c, folded)) : button;''','''  const folds = [
        folded.length ? fold(c.change, plural(folded.length, "problem"), folded) : null,
        reasons.length > 1 ? fold(`${c.change} early`, `${plural(reasons.length, "reason")} it stopped early`, reasons) : null,
      ].filter(Boolean);
      return folds.length ? h("div", { class: "card-wrap" }, button, folds) : button;''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_board_browser.py tests/test_board.py::test_an_early_stop_shows_on_the_card tests/test_board.py::test_the_board_fixture_shows_every_card_state 2>&1 | grep -E "^E|passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError:
    E           const land = p.kind === "land";
    E           const round = land ? `landing${p.round ? ` L${p.round}` : ""}`
    E             : p.round ? `B${p.round}${p.limit ? ` of ${p.limit}` : ""}` : null;
    E           const steps = p.steps.map((s) => h("span", { class: `step ${s.state}` },
    E             `${STEP_WORDS[s.state] || ""}${s.label}`));
    E           const parts = [h("div", { class: "track" }, round ? h("span", { class: "r" }, round) : null, steps)];
    E           if (p.fraction !== null && p.fraction !== undefined) {
    E             // Inside the card's button a role would be dropped: the line under it says the same in text.
    E             parts.push(h("div", { class: "bar", "aria-hidden": "true" },
    E               h("div", { class: "fill", style: `width: ${Math.round(p.fraction * 100)}%` })));
    E             parts.push(h("div", { class: "meta" },
    E               `${dur(p.elapsed)} · ~${dur(p.typical)} typical · estimate (${p.samples} runs)`));
    E           } else if (p.elapsed !== null && p.elapsed !== undefined) {
    E             // No typical time to draw against (an open-ended step, or none in history): no bar, never a guess.
    E             parts.push(h("div", { class: "meta" }, `${dur(p.elapsed)} so far${p.running ? " · running" : ""}`));
    E           }
    E           if (p.plan) parts.push(h("div", { class: "meta" }, `plan: ${p.plan.touched} of ${p.plan.named} files touched`));
    E           if (land && p.train) parts.push(h("div", { class: "meta" }, `${p.train} in a train`));
    E           if (land && p.unattended) parts.push(h("div", { class: "meta" }, "running unattended: train --run takes each step"));

### Call 23

Command:
    uv run --group dev python - <<'EOF' 2>&1 | grep -v VIRTUAL
    import pathlib
    p=pathlib.Path('tests/test_board.py'); t=p.read_text()
    old='''    assert re.search(r"p\\.early.*\\"state\\".*stopped early", row, re.S), row
    '''
    new='''    assert re.search(r"earlyReasons\\(p\\).*\\"state\\".*stopped early", row, re.S), row
        reasons = re.search(r"function earlyReasons\\(p\\) \\{(.*?)\\n\\}", script, re.S).group(1)
        assert "early.stuck" in reasons and "early.untestable" in reasons, reasons
    '''
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_board_browser.py tests/test_board.py::test_an_early_stop_shows_on_the_card tests/test_board.py::test_the_board_fixture_shows_every_card_state 2>&1 | grep -E "^E|passed|failed" | head -20
Exit: 0
Output:
    8 passed in 49.20s

### Call 24

Command:
    uv run --group dev pytest -q -n auto tests/test_board.py tests/test_board_browser.py 2>&1 | tail -4
Exit: 0
Output:
    tests/test_board.py:1976: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_a_needs_card_names_what_it_needs - Assertion...
    1 failed, 371 passed, 29 skipped in 44.06s

### Call 25

Command:
    uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py && uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (102 > 100)
        --> tests/test_board.py:1754:101
         |
    1752 |     # problems are many and long, so the shots show both folds.
    1753 |     early = [(c.get("progress") or {}).get("early") or {} for c in factory_cards]
    1754 |     assert any(len(e.get("stuck", []) + e.get("untestable", [])) >= 2 for e in early), "stopped early"
         |                                                                                                     ^^
    1755 |     assert any(
    1756 |         len(c["problems"]) >= 2 and max(map(len, c["problems"])) > 120 for c in cards.values()
         |

    Found 1 error.

### Call 26

Command:
    grep -rln "fixtures/board\|draft-preview\|draft-rename" tests/*.py | grep -v "test_board"; git diff --stat; git status --short
Exit: 0
Output:
    tests/test_factory_ui.py
     scripts/board.html          | 51 ++++++++++++++++++++++++++-----------
     tests/test_board.py         | 14 +++++++++--
     tests/test_board_browser.py | 61 +++++++++++++++++++++++++++++++++++++++++++++
     3 files changed, 110 insertions(+), 16 deletions(-)
     M scripts/board.html
     M tests/test_board.py
     M tests/test_board_browser.py
    ?? .sdlc/work/283-board-stop-lines-fold/
    ?? tests/fixtures/board/changes/011-draft-preview/findings.md
    ?? tests/fixtures/board/changes/014-draft-notify/

### Call 27

Command:
    grep -n "def test_a_needs_card_names_what_it_needs" -A45 tests/test_board.py | sed -n 1,60p; grep -n "fixtures/board\|draft-preview\|draft-rename\|014\|013" tests/test_factory_ui.py | head
Exit: 0
Output:
    1998-    assert re.search(r'k === "fraction"\)[^\n]*Math\.round\(v \* 100\)', body)
    1999-    assert "Math.round(p.fraction * 100)" in script, "the same percent the bar draws"
    2000-
    2001-
    2002-@pytest.mark.portable
    2003-def test_a_rebuild_puts_focus_back() -> None:
    2004-    """R14: the card that held focus gets it back after a rebuild, unless the drawer is open."""
    2005-    _, script = _page_parts()
    2006-    render = re.search(r"function render\(st\) \{(.*?)\n\}", script, re.S).group(1)
    2007-    held = render.index("document.activeElement")
    2008-    swap = render.index('$("board").replaceChildren(')
    2009-    back = re.search(r'querySelector\(`\[data-change="\$\{CSS\.escape\(held\)\}"\]`\)', render)
    2010-    assert held < swap < back.start(), "read before, restored after"
    2011-    assert re.search(r"if \(held && !open\)", render), "an open drawer keeps its focus"
    2012-    # `open` there is the drawer's: a local of that name in render() is read before it is set,
    2013-    # and throws whenever a card holds focus (107 round 1).
    2014-    assert not re.search(r"\b(const|let|var)\s+open\b", render), "render() shadows `open`"
    2015-    assert re.search(r"^let open = null;$", script, re.M), "the drawer's, at module level"
    94:    table, wrong = factory._ui_table({"fixture": "tests/fixtures/board/changes"})
    95:    assert (table["fixture"], wrong) == ("tests/fixtures/board/changes", [])

### Call 28

Command:
    uv run --group dev python - <<'EOF' 2>&1 | grep -v VIRTUAL
    import pathlib
    p=pathlib.Path('tests/test_board.py'); t=p.read_text()
    pairs=[('''    line = 'h("div", { class: "needs" }, `needs you: ${c.needs.join(" · ")}`)'
    ''','''    # 283: its `fix:` needs are counted, since the card's problems fold under it.
        line = 'h("div", { class: "needs" }, `needs you: ${needs.join(" · ")}`)'
        assert re.search(r"const needs = .*`fix its \\$\\{plural\\(problems\\.length", body), body
    '''),('''    assert any(len(e.get("stuck", []) + e.get("untestable", [])) >= 2 for e in early), "stopped early"
    ''','''    reasons = [len(e.get("stuck", []) + e.get("untestable", [])) for e in early]
        assert max(reasons) >= 2, "a run stopped early, with reasons to fold"
    ''')]
    for o,n in pairs:
        assert o in t,o; t=t.replace(o,n)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_board.py::test_a_needs_card_names_what_it_needs tests/test_board.py::test_the_board_fixture_shows_every_card_state 2>&1 | tail -2
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 6.37s

### Call 29

Command:
    uv run --group dev ruff check tests/test_board.py tests/test_board_browser.py && uv run --group dev ruff format --check tests/test_board.py tests/test_board_browser.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 30

Command:
    uv run --group dev pytest -q -n auto tests/test_board.py tests/test_board_browser.py tests/test_factory_ui.py tests/test_evals.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ..................s.........................sss.s.......s............... [ 14%]
    ..........s..s..............ss.....s...........ss....s.s...s.s......s... [ 29%]
    ....s..ss....s....s......s...s.....s..s................................. [ 44%]
    ..........................ss............................................ [ 59%]
    ........................................................................ [ 74%]
    ........................................................................ [ 89%]
    ....................................................                     [100%]
    455 passed, 29 skipped in 39.07s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_board_browser.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed in 37.71s

### Call 32

Command:
    grep -rn "stopped early\|problems fold\|red \`flag\`\|in red" docs/ README.md plugins/factory/README.md | head
Exit: 0
Output:
    docs/REFERENCE.md:797:line not in red, `mending the <role>: asking it again for round <n>'s reply`, and any other its
    docs/REFERENCE.md:800:to its first words, whole on hover. Red is kept for what needs the person. A run that stopped early reads
    plugins/factory/README.md:543:                                stopped early, its - STUCK: and - UNTESTABLE: lines; removed by
    plugins/factory/README.md:547:                                - STUCK: and - UNTESTABLE: lines when the run stopped early;

### Call 33

Command:
    sed -n 790,806p docs/REFERENCE.md
Exit: 0
Output:
    touched, and the command to run next; a change the factory ran on (its folder holds `runs/`) adds
    each round's verdicts, the arbiter's answers, its decisions and what its agents cost, each build
    round labelled `B<n>` (a landing's `L<n>`), and a step
    track of the round under way (build, gate, reviews *n/m*, arbitrate, rework, approve) read from the
    `runs/step.md` its supervisor's `verdicts --record` writes (and `agent --task mend` as it starts:
    a stop being mended stays under Building, its step `mending <role>`, until its reply, or Needs
    you past the agent's 3-hour timeout). A stop says what it needs in one line: one being mended a
    line not in red, `mending the <role>: asking it again for round <n>'s reply`, and any other its
    red `needs you:` line, its way on the `next:` line. Its problems, and a stopped landing's, fold
    under the card (`3 problems`), opening to each in the record's words, a long command in one cut
    to its first words, whole on hover. Red is kept for what needs the person. A run that stopped early reads
    `approve (stuck)` or `(untestable)` there, each reason a line on the card. The current step shows how long it has
    run against the median time that step took at that tier in the last 20 closed factory changes, a
    bar labelled an estimate that never fills past 95%, or its elapsed time alone with fewer than 3 of
    them; a Tier 2's card adds how many of the files `plan.md`'s `## Files to change` names its branch
    has touched (so an overriding `.sdlc/templates/plan.md` keeps that heading). A change the factory
    is landing shows the landing's track instead (its acceptance checks or cases, then ship, rebase,

### Call 34

Command:
    uv run --group dev python - <<'EOF' 2>&1 | grep -v VIRTUAL
    import pathlib
    p=pathlib.Path('docs/REFERENCE.md'); t=p.read_text()
    old='''red `needs you:` line, its way on the `next:` line. Its problems, and a stopped landing's, fold
    under the card (`3 problems`), opening to each in the record's words, a long command in one cut
    to its first words, whole on hover. Red is kept for what needs the person. A run that stopped early reads
    `approve (stuck)` or `(untestable)` there, each reason a line on the card. The current step shows how long it has'''
    new='''red `needs you:` line, its way on the `next:` line. Its problems, a stopped landing's, and a card's
    own (a file that won't read, which its `needs you:` line counts, `fix its 2 problems`), fold
    under the card (`3 problems`), opening to each in the record's words, a long command in one cut
    to its first words, whole on hover. Red is kept for what needs the person. A run that stopped early reads
    `approve (stuck)` or `(untestable)` there, and, since the approver weighs it first, a line not in
    red: one reason in full, more counted (`stopped early, for the approver: 2 reasons`) and folded
    under the card. The current step shows how long it has'''
    assert old in t; p.write_text(t.replace(old,new))
    EOF
    git diff --stat docs/
Exit: 0
Output:
     docs/REFERENCE.md | 7 +++++--
     1 file changed, 5 insertions(+), 2 deletions(-)

### Call 35

Command:
    grep -rln "REFERENCE.md" tests/*.py | xargs grep -ln "3 problems\|stopped early\|mending the\|Red is kept" ; echo done
Exit: 0
Output:
    done

### Call 36

Command:
    uv run --group dev python - <<'EOF' 2>&1 | grep -v VIRTUAL
    import pathlib
    p=pathlib.Path('.sdlc/work/283-board-stop-lines-fold/plan.md'); t=p.read_text()
    old='''  routes `c.problems` into the card's problem fold rather than one red `flag` each.
    '''
    new='''  routes `c.problems` into the card's problem fold rather than one red `flag` each. Since
      `needs_of()` (unchanged) gives each problem as a `fix: <problem>` need, the page draws those as
      one `fix its N problems` on the `needs you:` line, so a problem isn't said in full twice, in red.
    - `docs/REFERENCE.md`: the board paragraph says the early-stop line and both folds.
    '''
    assert old in t; t=t.replace(old,new)
    old='''- `tests/test_board.py`: `test_an_early_stop_shows_on_the_card` pins `state`, not `flag`; the
      fixture test asserts the stopped-early card and the long problem.
    '''
    new='''- `tests/test_board.py`: `test_an_early_stop_shows_on_the_card` pins `state`, not `flag`;
      `test_a_needs_card_names_what_it_needs` pins the counted `fix` need; the fixture test asserts
      the stopped-early card and the long problems.
    '''
    assert old in t; t=t.replace(old,new)
    t=t.replace('''- Card problems fold, red only under Needs you: `test_a_cards_problems_fold_under_it` (browser).''','''- Card problems fold, red only under Needs you, as one counted need:
      `test_a_cards_problems_fold_under_it` (browser), `test_a_needs_card_names_what_it_needs` (source).''')
    p.write_text(t)
    EOF
    git diff scripts/board.html | head -120
Exit: 0
Output:
    -  const factory = c.mode === "factory";
       // The approver's word is live only at `test`; past it (shipped, dropped) it is history.
       const chip = !c.decision ? null
         : c.stage === "test" ? c.decision
    @@ -578,9 +597,13 @@ function card(c) {
         factory ? h("div", { class: "meta" }, money(c.cost)) : null,
         state ? h("div", { class: "state" }, state) : null,
         flags,
    -    c.needs && c.needs.length ? h("div", { class: "needs" }, `needs you: ${c.needs.join(" · ")}`) : null,
    +    needs.length ? h("div", { class: "needs" }, `needs you: ${needs.join(" · ")}`) : null,
         h("div", { class: "next" }, "next: ", h("code", {}, c.next)));
    -  return folded.length ? h("div", { class: "card-wrap" }, button, fold(c, folded)) : button;
    +  const folds = [
    +    folded.length ? fold(c.change, plural(folded.length, "problem"), folded) : null,
    +    reasons.length > 1 ? fold(`${c.change} early`, `${plural(reasons.length, "reason")} it stopped early`, reasons) : null,
    +  ].filter(Boolean);
    +  return folds.length ? h("div", { class: "card-wrap" }, button, folds) : button;
     }

     // A count of seconds as the page shows it, so the render key changes only when what a person

### Call 37

Command:
    uv run --quiet --script scripts/sdlc.py vet 283
Exit: 2
Output:
    usage: sdlc.py [-h]
                   {status,new,vet,ship,next,undone,bugs,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,sync,lookup,config,readines
                   ...
    sdlc.py: error: unrecognized arguments: 283

### Call 38

Command:
    uv run --quiet --script scripts/sdlc.py vet
Exit: 0
Output:
    ■ Problems: 0
        none ✅

