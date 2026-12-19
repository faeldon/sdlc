# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f7f9dbf9-05a3-4636-9b79-30a128131547
Task: build

### Call 1

Command:
    ls .sdlc/work/479-findings-never-hold-a-change && cat .sdlc/work/479-findings-never-hold-a-change/intent.md .sdlc/work/479-findings-never-hold-a-change/spec.md && git status --short && git log --oneline -3
Exit: 75
Output:
    479-findings-never-hold-a-change: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/479-findings-never-hold-a-change; git status --short; git log --oneline -3
Exit: 0
Output:
    intent.md
    plan.md
    runs
    spec.md
    ?? .sdlc/work/479-findings-never-hold-a-change/
    983bbd03 File 2026-12-20-1
    4339791b File 2026-12-19-36
    ed293950 Close 473-unsplit-citation-says-why

### Call 3

Command:
    grep -n "def needs_of" -A80 scripts/sdlc.py | head -130; grep -n "def decide_step" -A30 scripts/sdlc.py
Exit: 0
Output:
    7814-
    7815-def answered(rec: dict) -> bool:
    7816-    """An escalation the person has answered: an ESCALATE at `test` that needs nothing more, which
    7817-    `needs_of()` allows only with a ledger line, a reason or a `D<n>` reason's ticked line (471),
    7818-    every line ticked, every gate reason
    7819-    cleared by a current green hand gate, and any `Reconsider` section's line answered."""
    7820-    # A ship under way holds back the escalation's needs, which answers none of them.
    7821-    unshipped = {**rec, "shipping": None}
    7822-    return (
    7823-        rec.get("stage") == "test" and rec.get("decision") == "ESCALATE" and not needs_of(unshipped)
    7824-    )
    7825-
    7826-
    7827-# The board's columns, by the state of the work, the same for a change built by hand or by the
    7828-# factory (`board.html`'s `COLUMNS`, keyed as these): a stage's own column by its `stage:` line, or
    7829-# by `seen_stage()` for a change built by hand. `status` prints its sections by them too.
    7830-BY_STAGE = {"plan": "planned", "design": "designing", "build": "building", "ready": "ready"}
    7831-
    7832-
    7833-def column(entry: dict) -> str:

### Call 4

Command:
    sed -n 7720,7802p scripts/sdlc.py; cat .sdlc/work/479-findings-never-hold-a-change/plan.md; ls .sdlc/work/479-findings-never-hold-a-change/runs
Exit: 0
Output:
    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions

### Call 5

Command:
    cd plugins/factory/scripts && grep -n "def land_parts\|def land_shown\|def land_question\|def land_message\|def _land_step\|def _dispose\|def persons_impact\|def train_names\|checks_sha\|def land_signals\|SEEN\|\"finding\"" landing.py factory.py | head -60
Exit: 0
Output:
    landing.py:1999:    if "checks_sha" in mine and sha == mine["checks_sha"]:
    landing.py:2131:def land_message(
    landing.py:2256:def _dispose(root: Path, folder: Path, pre: dict) -> tuple[list[str], str | None]:
    landing.py:2431:def _land_step(root: Path, ident: str, by: str) -> int:
    landing.py:3218:def train_names(root: Path, folder: Path) -> tuple[dict, dict] | None:
    landing.py:3226:def persons_impact(root: Path, folder: Path) -> str | None:
    landing.py:3526:        sha = checks_sha(folder)
    landing.py:3527:        approved[r["change"]] = {"checks_sha": sha,
    factory.py:2463:SEEN_RE = re.compile(r"^SEEN: (.+?)\s*$")
    factory.py:2575:        seen = (where / CLAUDE_SEEN).read_text(encoding="utf-8") if where is not None else ""
    factory.py:3947:    if entry["kind"] in ("look", "finding"):
    factory.py:4089:    found = {d["text"] for d in ledger if d["kind"] == "finding"}
    factory.py:4096:            {"id": added[-1], "source": source, "kind": "finding", "text": text}
    factory.py:4554:    if entry["kind"] == "finding":
    factory.py:8714:        if entry is None or entry["kind"] != "finding" or not entry["open"]:
    factory.py:10477:# `factory_records.py` keeps copies of it, `CLAUDE_SEEN`, `rules_note()` and `seen_note()`,
    factory.py:10482:CLAUDE_SEEN = "sdlc-factory-claude-seen.json"
    factory.py:10502:    """`rules_note()` for `CLAUDE_SEEN`'s JSON text, or None for one that won't read. `factory.py`
    factory.py:10762:        _record_write(where / CLAUDE_SEEN, json.dumps(seen) + "\n")
    factory.py:12043:    judged = landing.checks_sha(folder)[:16] if task == "land-checks" else None

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/479-findings-never-hold-a-change && sed -n 624,990p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if tracked is None:
            return set()
        return _base_ignored(root, [p for p in paths if p not in set(tracked)])


    UNREVIEWED_UNKNOWN = "no snapshot of its last review"
    # What the yes does for a change past `[land] behind` (415): `train --begin` brings it up to date
    # on the base before its first stack (`_bring_up_behind()`), said in its signal and the question.
    BEHIND_SAID = (
        "brought up to date on the base before its first stack, a conflict git can't settle left out "
        "for you to resolve by hand"
    )


    # Each signal's kind (216 R25), in the order `land_signals()` can give them: what autopilot's
    # change-risk budget weighs (`[autopilot.risk]`), counted by the script, never judged by a model.
    # `unread` is a preflight that couldn't be read, so nothing else is known.
    SIGNAL_KINDS = (
        "sensitive", "irreversible", "issue", "ci", "behind", "impact", "escalated", "open", "finding",
        "assumed", "settled", "resolved", "unbuilt", "unreviewed", "auto_off", "undone", "checks",

### Call 7

Command:
    sed -n 1516,1620p plugins/factory/scripts/landing.py
Exit: 0
Output:
                         "close, in order, stopping at the first owed or failed")  # fmt: skip
        if cleanup:
            parts.append(f"each change's cleanup ({cleanup}) run from the main checkout as its "
                         "close's last step")  # fmt: skip
        if any(c.get("commands") for c in batch):
            parts.append("what its changes set for a close to run taking effect as shown")
        resolved = "a conflict resolved by one landing agent and reviewed again"
        gate = (
            "gated once at the tip (a red tip bisected, the change at fault left out with why and "
            f"the rest landed; {resolved})"
            if gated
            else f"not gated, since {base} names no [commands] check ({resolved})"
        )
        return (
            f"Land {n} change{'s' if n != 1 else ''} in this order, {names}, {', '.join(parts)}, "
            f"committed, stacked in this order on {base}, {gate}, "
            f"brought up to date as often as {base} moves while "
            f"landing, up to {moves} times (a move that touches only the register rebased as each "
            "change closes, never gated or reviewed again), and closed in order, pushed as git.push "
            "says? "

### Call 8

Command:
    grep -n "land_parts(\|\"shown\"\|\[\"shown\"\]\|\*\*parts\|parts\[" plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:837:        words = parts[j][1].split()
    plugins/factory/scripts/evidence.py:838:        if words[:1] != ["set"] or (j + 1 < len(parts) and parts[j + 1][0] == "|"):
    plugins/factory/scripts/evidence.py:849:    if i + 1 >= len(parts) or parts[i + 1][0] != "|":
    plugins/factory/scripts/evidence.py:851:    while i and parts[i][0] == "|":
    plugins/factory/scripts/evidence.py:898:        if len(parts) == 1 and parts[0][1] == text.strip():
    plugins/factory/scripts/evidence.py:901:            words = _command_key(parts[i][1]).split()
    plugins/factory/scripts/factory.py:2978:    if len(parts) < 3 or not parts[1].strip().isdigit():
    plugins/factory/scripts/factory.py:2980:    return f"{_change_path(change)}:{parts[1].strip()}"
    plugins/factory/scripts/factory.py:6160:            if ".." in parts[i:]:
    plugins/factory/scripts/factory.py:6163:                rel = Path(*parts[:i]).resolve().relative_to(home)
    plugins/factory/scripts/factory.py:6167:            return CLONE_MARK + "".join(f"/{part}" for part in (*rel.parts, *parts[i:])) + slash
    plugins/factory/scripts/factory.py:7775:        if len(parts) != 4 or not all(p.isdigit() for p in parts[:3]):
    plugins/factory/scripts/factory.py:7777:        name = CONTROL_RE.sub("", parts[3].strip().rsplit("/", 1)[-1])[:PROCESS_NAME_CUT]
    plugins/factory/scripts/factory.py:7779:            found.append({"pid": int(parts[0]), "ppid": int(parts[1]),
    plugins/factory/scripts/factory.py:7780:                          "bytes": int(parts[2]) * 1024, "name": name})  # fmt: skip
    plugins/factory/scripts/factory.py:10055:        parts[key] = body
    plugins/factory/scripts/factory.py:10079:    return Template(parts[key]).substitute({k: str(v) for k, v in values.items()})
    plugins/factory/scripts/factory.py:10236:        if len(parts) == 3 and parts[1].isdigit() and parts[2] == REASK:
    plugins/factory/scripts/factory.py:10237:            found.add((RENAMED.get(parts[0], parts[0]), int(parts[1])))
    plugins/factory/scripts/factory.py:10259:        if len(parts) == 3 and parts[1].isdigit() and parts[2] == OUTSIDE:

### Call 9

Command:
    grep -n "land_parts" plugins/factory/scripts/*.py scripts/*.py tests/*.py | head -30
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1642:    with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
    plugins/factory/scripts/landing.py:1682:            "intent": intent_parts(folder), **land_parts(folder, pre or {}, worktree, cfg),
    plugins/factory/scripts/landing.py:2263:    (`land_parts()`'s `nits`) as a `[nit]` with its
    plugins/factory/scripts/landing.py:2265:    `file as …` (`land_parts()`'s `filed`, 465 R7) as an `[idea]` or a `[bug]`, opening with
    plugins/factory/scripts/landing.py:2273:    parts = land_parts(folder, pre, root, cfg)
    tests/test_autopilot.py:269:    monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)
    tests/test_factory_decisions.py:219:    assert factory.landing.land_parts(folder, {})["assumed"] == [], (
    tests/test_factory_decisions.py:2132:    parts = factory.landing.land_parts(folder, pre)
    tests/test_land.py:1017:    """465 R3: `land_parts()` gives the notes, the dialog lists them under `Shown at landing:`,
    tests/test_land.py:2708:    parts = factory.landing.land_parts(folder, pre, tree)
    tests/test_land.py:2780:    parts = factory.landing.land_parts(folder, pre, tree)
    tests/test_land.py:2800:    parts = factory.landing.land_parts(folder, pre, tree)
    tests/test_land.py:2891:    parts = factory.landing.land_parts(folder, pre, tree)
    tests/test_land.py:3314:    parts = factory.landing.land_parts(folder, pre)["undone"]
    tests/test_land.py:3323:    assert factory.landing.land_parts(folder, pre)["undone"][0]["seed"] == "Page the drafts"
    tests/test_land.py:3345:    assert factory.landing.land_parts(folder, pre)["undone"] == [
    tests/test_land.py:3381:    recover = factory.landing.land_parts(folder, {})["recover"]
    tests/test_land.py:3541:    parts = factory.landing.land_parts(folder, pre)["undone"]
    tests/test_land.py:3662:    [part] = factory.landing.land_parts(folder, pre)["undone"]
    tests/test_land.py:6092:    monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)

### Call 10

Command:
    sed -n 2131,2330p plugins/factory/scripts/landing.py
Exit: 0
Output:
                    f"carried forward when it landed: {item['text']}\nSee {rel}/notes.md in its "
                    f"commit.\nRaised {entry_id[:10]}.\n"
                )
            for entry_id, nit in zip(ids[len(seeds) : len(seeds) + len(nits)], nits, strict=True):
                text = text.rstrip("\n") + (
                    f"\n\n## [{entry_id}] [nit] {nit['title']}\n\nRaised by the {nit['role']} "
                    f"review of {folder.name}, round {nit['round']}: {nit['text']}\n\n"
                    f"Theme: {nit['theme']}\nPaths: {', '.join(nit['paths'])}\nCost: {nit['cost']}\n"
                    f"Value: {nit['value']}\nRaised by: {folder.name} ({nit['pass']})\n"
                )
                filed.append(entry_id)
            for entry_id, look in zip(ids[len(seeds) + len(nits) :], looks, strict=True):
                said = f"{look_mark(folder.name, look['id'])} {look['look']}"
                if bug := look.get("bug"):
                    text = text.rstrip("\n") + (
                        f"\n\n## [{entry_id}] [bug] {bug['title']}\n\nFound by the review of "
                        f"{folder.name}. {said}\nSee {rel}/decisions.md in its commit.\n\n"
                        f"Severity: {bug['severity']}\nPaths: {', '.join(bug['paths'])}\n"
                    )
                    continue

### Call 11

Command:
    sed -n 2330,2380p plugins/factory/scripts/landing.py; echo ----; sed -n 2431,2560p plugins/factory/scripts/landing.py
Exit: 0
Output:
        entries = _status_entries(root)
        if entries is None:
            return [], "git status failed in the change's worktree", STATUS_FAILED
        every = _all_untracked_outside(entries, folder, root)
        ignored = _base_ignored(root, every)
        found = [p for p in every if p not in ignored]
        leave = [f"--leave={p}" for p in every if p in ignored]
        if not found:
            return leave, None, None
        snap = factory.read_snapshot(folder, factory.build_round(folder))
        # A done patch round's builder wrote the files its snapshot names, as a build round's did (456).
        if (patched := patch_snapshot(root, folder)) is not None:
            snap = {**(snap or {}), **patched}
        if snap is None:
            why = (
                f"untracked outside the change's folder, with no snapshot of build round "
                f"{factory.build_round(folder)} to say whether the build wrote them: "
                + ", ".join(found)
            )
            return [], why, UNSNAPPED

### Call 12

Command:
    sed -n 3210,3250p plugins/factory/scripts/landing.py; echo ----; sed -n 3490,3560p plugins/factory/scripts/landing.py; grep -n "CONFIRMED =\|^DECIDED =\|^LEDGER_RE\|^def read_ledger" plugins/factory/scripts/factory.py
Exit: 0
Output:
        if len(left) == len(picked):
            # Nothing moved, and no train began: the provisional state goes, logged as no train.
            if path := train_path(main):
                path.unlink(missing_ok=True)
            return factory.emit({"refusals": list(left.values())}, 1)
        # A far-behind change git couldn't bring up to date is left out from the start, as ejected
        # on a refusal: nothing was stacked or committed, so there is nothing to put back (415).
        for name, reason in left.items():
            state["changes"][name]["ejected"] = reason
            state["ejections"].append({"change": name, "reason": reason, "cause": "refusal",
                                       "first": False})  # fmt: skip
        write_train(main, state)
        _log_train(main, {"began": state["began"]})
        out = {"state": "begun", "order": state["order"], "by": by, "base": base, "tip": tip}
        if brought or left:
    493:LEDGER_RE = re.compile(
    498:DECIDED = " → decided: "
    3553:def read_ledger(folder: Path) -> list[dict]:
    10479:RULES_MATCH_CONFIRMED = (2, 1, 346)
    12565:CONFIRMED = "the assumed default, confirmed when landing"

### Call 13

Command:
    sed -n 488,505p plugins/factory/scripts/factory.py; sed -n 3553,3640p plugins/factory/scripts/factory.py
Exit: 0
Output:
        the person chose a restart, which no patch round stands in for."""
        return any(
            is_reconsider(d["source"], d["kind"], d["text"]) and d["current"] and d["decided"]
            and (d["answer"] or "") != RECONSIDER_KEEP
            for d in ledger
        )  # fmt: skip


    # What decide offers for a look (465 R6), each with the answer it records: `<title>`, `<words>` and
    # the bug's parts are the person's, asked as text before decide's WAIT.
    LOOK_CHOICES = [
        {"choice": "accept as built", "records": LOOK_ACCEPTED},
        {"choice": "file it", "records": (
            "file as seed: <title> or file as bug: <severity>: <path>[, <path>…]: <title>"
        )},
        {"choice": "fix it", "records": "fix: <words>"},
    ]  # fmt: skip


    def ledger_risk(lines: list[str]) -> dict | None:

### Call 14

Command:
    grep -n "read finding\|def test_an_open_finding\|def test_decide_step\|def test_an_escalation_on_answered\|finding" tests/test_sdlc.py tests/test_board.py tests/test_status.py | head -50
Exit: 0
Output:
    tests/test_board.py:5012:    """378 R7, R9: an open finding is never `pending`, `assumed` or a ledger line in `reading()` or
    tests/test_board.py:5013:    `card_reading()`, both of which give it in `findings`; `open_ledger()`, as ship reads the
    tests/test_board.py:5014:    ledger, lists it nowhere and calls it no problem. A ticked finding is in none of them."""
    tests/test_board.py:5019:        "- [ ] D1 (builder round 1, finding): The scope is wrong.\n"
    tests/test_board.py:5020:        "- [x] D2 (code round 1, finding): R4 names no table. → decided: seen\n",
    tests/test_board.py:5028:        assert found["findings"] == want, found
    tests/test_board.py:5158:    `notes.md` its undone items and `findings.md` its dispositions; any other file none."""
    tests/test_board.py:5166:    _write(folder / "findings.md", "# Findings\n\n> The note.\n\n"
    tests/test_board.py:5203:        "findings.md": {"note": "1 fixed", "tone": None},
    tests/test_board.py:5293:    "next": "/sdlc-factory:build 008", "run": None, "gate": None, "stalled": None, "findings": [],
    tests/test_board.py:5298:def test_a_cards_findings_never_print_an_object() -> None:
    tests/test_board.py:5299:    """450 R4: a factory card's findings, its open finding lines, read as a count of them; a card
    tests/test_board.py:5300:    built by hand keeps its findings by disposition; neither prints `[object Object]`."""
    tests/test_board.py:5304:        {**CARD, "findings": lines},
    tests/test_board.py:5305:        {**CARD, "findings": lines[:1]},
    tests/test_board.py:5306:        {**CARD, "findings": []},
    tests/test_board.py:5307:        {**CARD, "mode": "manual", "findings": {"fixed": 2, "open": 1}},
    tests/test_board.py:5308:        {**CARD, "mode": "manual", "findings": {}},
    tests/test_board.py:5312:    assert "2 open findings" in texts[0] and "1 open finding" in texts[1], texts[:2]
    tests/test_board.py:5313:    assert "finding" not in texts[2] and "finding" not in texts[4], (texts[2], texts[4])

### Call 15

Command:
    sed -n 3760,3830p tests/test_sdlc.py; sed -n 2080,2125p tests/test_board.py; grep -n "read finding\|finding D" tests/test_board.py tests/test_status.py tests/test_land.py tests/test_factory*.py | head
Exit: 0
Output:
        assert card["needs"] == ["read the escalation", "read finding D1"], card
        _write(folder / "decisions.md", FINDING_SEEN)
        _write(folder / "decision.md", "DECISION: ESCALATE\n\n- ESCALATED: D2: which store?\n")
        card = _cards(repo)["046-esc-finding"]
        assert (card["column"], card["needs"]) == ("needs-you", ["read the escalation"]), card
        out, _ = _status(repo, monkeypatch, capsys)
        assert _placed(out)["046"] == "Needs you", out


    WEIGHED = (
        "# Decisions\n\n"
        "- [x] D1 (code round 1, default): log the draft id? → settled by the approver: spec R4\n"
        "- [ ] D2 (builder round 1, default): page at 50\n"
        "  - OPTION: 50 — one screen; a second page past it\n"
        "  - WHY: the list view shows 50\n"
    )
    tests/test_board.py:2110:    assert card["needs"] == ["read the escalation", "read finding D1"], card
    tests/test_board.py:6636:    assert esc["needs"] == ["decide D2", "gate it green", "read finding D5"], esc["needs"]
    tests/test_board.py:6639:    assert {"decide D2", "gate it green", "read finding D5"} <= set(row["detail"]), row["detail"]
    tests/test_board.py:6650:        "stopped: fix its cause and rerun · decide D1 · read finding D2"

### Call 16

Command:
    sed -n 6580,6660p tests/test_board.py; grep -n "^def _cards\|^def _status\|^def _placed\|^def _escalated\|^def _ready\b\|^def _factory_change\|^def _test_change\|^def _readied" tests/test_board.py
Exit: 0
Output:
        assert patch["yours"]["words"] == "Answers not built · build it first · 1 more"
        other = _decided(stopped=STOP, pending=[{"id": "D1", "text": "30 or 90 days?"}],
                         findings=[{"id": "D2", "by": "code round 1", "text": "x"}])  # fmt: skip
        assert other["yours"]["words"] == (
            "stopped: fix its cause and rerun · decide D1 · read finding D2"
        ), other["yours"]["words"]


    @pytest.mark.portable
    def test_the_path_badge_reads_the_happy_path_or_a_detour() -> None:
        """457 R4: a factory run at `test` with a decision and no stopped landing reads `straight` for
        a READY, its defaults assumed or a finding open, and `detour` for an ESCALATE, open or
        answered, or an answer not built; none for a stopped landing, a hand-built change, a stop at
        `build` or a stalled card."""
        paths = {
    131:def _cards(root: Path) -> dict[str, dict]:
    1422:def _escalated(root: Path, name: str, stage: str, commit=()) -> Path:
    2180:def _status(root: Path, monkeypatch, capsys) -> tuple[str, dict]:
    3603:def _placed(out: str) -> dict[str, str]:
    4541:def _status_next(root: Path) -> dict:

### Call 17

Command:
    sed -n 1000,1075p tests/test_land.py; grep -n "def test_the_landing_question_names_only\|def test_.*checks_sha\|checks_sha" tests/test_land.py tests/test_train.py | head
Exit: 0
Output:
        "  - RISK: low: a new user sees a blank page\n"
        "- [x] D2 (approver round 1, look): an open Medium finding → decided: file as bug: med: "
        "README.md, docs/a.md: The second line is never read\n"
        "  - RISK: medium: a reader misses the second line\n"
        "- [x] D3 (approver round 1, look): the copy → decided: accepted as built\n"
        "  - RISK: low: it reads flat\n"
        "- [x] D4 (approver round 0, look): an older look → decided: file as seed: Keep the old one\n"
    )


    @needs_uv
    def test_a_look_answered_file_is_held_for_close_once(tmp_path, capsys) -> None:
        """465 R7: each look answered `file as …`, current or not, is listed as `filed`, shown under
    tests/test_land.py:1195:def test_the_landing_question_names_only_what_the_batch_holds() -> None:
    tests/test_train.py:3940:    """185 R1: `--begin` records each change's `checks_sha` (its `checks.md`'s sha256, or null
    tests/test_train.py:3951:    assert mine["checks_sha"] == _sha(path), mine
    tests/test_train.py:3956:    assert other["checks_sha"] is None and other["checks"] == [], other
    tests/test_train.py:4053:    return tree, folder, {"checks_sha": "0" * 64, "checks": APPROVED}
    tests/test_train.py:4057:    sha = sha or factory.landing.checks_sha(folder)
    tests/test_train.py:4908:            "rounds_before": 0, "checks_sha": None, "checks": []}  # fmt: skip

### Call 18

Command:
    sed -n 3925,3960p tests/test_train.py; sed -n 1195,1260p tests/test_land.py
Exit: 0
Output:
        assert "$" not in only and "build" not in only, "185 R10: no build clause unless called for"
        built = factory.landing.land_question([_entry("001-a", build=True), _entry("002-b")], "main")
        assert "give, its slow gate run once at the tip, committed" in built, built
        assert "acceptance" not in built, "no checks clause without checks"
        assert only.startswith("Land 1 change in this order, 001-a,")
        cases_only = factory.landing.land_question([_entry("001-a", cases=cases)], "main")
        assert "its skills' cases run as shown (at most $5)," in cases_only
        assert "accepted" not in cases_only
        # 156 R15: a failed or skipped case, seen in the question, is accepted by its yes.
        for seen in ({"failed": [{"case": "ship-basic", "graders": []}]}, {"skipped": "declined"}):
            accepted = factory.landing.land_question([_entry("001-a", cases={**cases, **seen})], "main")
            assert ("its skills' cases run as shown (at most $5), its failed or skipped skills' cases "
                    "approved as shown, committed") in accepted, accepted  # fmt: skip
        notes = factory.landing.land_question(
            [_entry("001-a", undone=[{"line": 1, "text": "t", "seed": "t"}])], "main")  # fmt: skip
        assert "its undone notes carried or dropped as shown," in notes and "assumed" not in notes
        decided = factory.landing.land_question(
            [_entry("001-a", assumed=[{"id": "D1", "text": "t"}])], "main"
        )
        assert "its assumed decisions confirmed as shown," in decided and "undone" not in decided

### Call 19

Command:
    grep -n "^def _rec\b" -A12 tests/test_sdlc.py; grep -n "^def _d\b" -A5 tests/test_sdlc.py
Exit: 0
Output:
    2953:def _rec(**fields) -> dict:
    2954-    """A record as `needs_of()` reads it: an open change with nothing to say, then `fields`."""
    2955-    rec = {
    2956-        "stage": "build", "tier": 2, "problems": [], "stopped": None, "decision": None,
    2957-        "reconsider": False, "pending": [], "assumed": [], "ledger_lines": 0,
    2958-        "spec_filled": False,
    2959-    }  # fmt: skip
    2960-    return rec | fields
    2961-
    2962-
    2963-def _d(*ids: str) -> list[dict]:
    2964-    return [{"id": i, "by": "code round 1", "text": "which?"} for i in ids]
    2965-
    2963:def _d(*ids: str) -> list[dict]:
    2964-    return [{"id": i, "by": "code round 1", "text": "which?"} for i in ids]
    2965-
    2966-
    2967-@pytest.mark.portable
    2968-def test_needs_of_reads_nothing() -> None:

### Call 20

Command:
    sed -n 1400,1460p tests/test_board.py; sed -n 2180,2200p tests/test_board.py; sed -n 3603,3620p tests/test_board.py; grep -n "\"approved\"" tests/test_board.py | head -5
Exit: 0
Output:
        """Each change id `status` lists under a board state, and that state's heading."""
        return {
            m.group(1): head
            for head, lines in _sections(out).items()
            if head in (*STATES, "Needs you")
            for m in map(re.compile(r"^    (\d{3,})  ").match, lines)
            if m
        }


    def test_the_column_rule_is_sdlcs_alone(repo) -> None:
        """151 R1, R2: the column rule and how far a hand-built change has got live in `sdlc.py`; the
        board calls them, and defines neither again."""
        source = (ROOT / "scripts" / "board.py").read_text(encoding="utf-8")
        for name in ("column", "_seen", "_touched", "_rebasing"):
            assert f"def {name}(" not in source, name
        assert not re.search(r"^BY_STAGE\b", source, re.M)
    6559:    ("approved", {"stage": "test", "decision": "READY", "assumed": [{"id": "D2"}]},
    6690:    assert whys["approved"] == (
    6722:                  "flag-check": "escalation answered", "check": "approved"}  # fmt: skip

### Call 21

Command:
    sed -n 6530,6575p tests/test_board.py; grep -n "def yours" -A40 scripts/board.py | head -60
Exit: 0
Output:
    740-        n for n in own if n.startswith(ESCALATION_NEEDS) or n in ESCALATION_ONLY
    741-    ] if entry.get("stage") == "test" and entry.get("decision") == "ESCALATE" else []  # fmt: skip
    742-    unbuilt = [n for n in own if n.startswith("build answers ")] if entry.get("unbuilt_row") else []
    743-    icon, covered = None, []
    744-    if stop:
    745-        state, icon = "landing-stopped", "stop"
    746-        words = f"Landing stopped at {stop.get('after') or 'a step'} · fix it, then land again"
    747-        covered = [n for n in own if n.startswith("landing stopped at ")]
    748-    elif escalation:
    749-        state, icon, covered = "escalated", "flag", escalation
    750-        ids = [n.removeprefix("decide ") for n in escalation if n.startswith("decide ")]
    751-        parts: list[str] = []
    752-        for n in escalation:
    753-            if not n.startswith("decide "):
    754-                parts.append(n)
    755-            elif ids:
    756-                parts.append(f"answer {', '.join(ids)}")
    757-                ids = []
    758-        words = "Escalated · " + " · ".join(parts)
    759-    elif unbuilt:

### Call 22

Command:
    grep -n "^ESCALATION_NEEDS\|^ESCALATION_ONLY" -A4 scripts/board.py; sed -n 759,800p scripts/board.py; grep -n "def _decided" -A20 tests/test_board.py
Exit: 0
Output:
    6512-    """A card dict as `_entry()` leaves it: `fields` over a factory card at `build`, then its
    6513-    needs, answer, unbuilt row, next step, column and row, read by the calls `_entry()` makes, in
    6514-    its order."""
    6515-    card = {"change": "060-reopen-drafts", "id": "060", "slug": "reopen-drafts", "tier": 2,
    6516-            "stage": "build", "mode": "factory", "problems": [], "pending": [], "assumed": [],
    6517-            "findings": [], "decision": None, "stopped": None, "land_stop": None,
    6518-            "stalled": None, "progress": None, "unbuilt": [], **fields}  # fmt: skip
    6519-    card["needs"] = sdlc.needs_of(card)
    6520-    card["answered"] = sdlc.answered(card)
    6521-    card.update(board.unbuilt_row(card))
    6522-    card["next"] = board.next_action(card)
    6523-    card["column"] = sdlc.column(card)
    6524-    card["yours"] = board.yours(card)
    6525-    return card
    6526-
    6527-
    6528-LAND_STOP = {"kind": "land", "stopped": True, "after": "gate", "steps": [],
    6529-             "problems": ["the gate was red: `uv run --group dev pytest -q`"]}  # fmt: skip
    6530-UNBUILT = [{"id": "D1", "source": "code round 1", "question": "page at 50"}]
    6531-STALL = {"step": "arbitrate", "round": 2, "since": "2026-12-19T09:05:00Z", "by": None,

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    old1 = '''                   reasons=[{"kind": "gate"}],
                       findings=[{"id": "D5", "by": "code round 1", "text": "No table."}])  # fmt: skip
        assert esc["needs"] == ["decide D2", "gate it green", "read finding D5"], esc["needs"]
        row = esc["yours"]
        assert row["words"] == "Escalated · answer D2 · gate it green · 1 more", row["words"]
        assert {"decide D2", "gate it green", "read finding D5"} <= set(row["detail"]), row["detail"]'''
    new1 = '''                   reasons=[{"kind": "gate"}],
                       patch={"state": "stopped", "round": 1, "why": "red"})  # fmt: skip
        assert esc["needs"] == ["decide D2", "gate it green", "patch round 1 stopped: red"], esc
        row = esc["yours"]
        assert row["words"] == "Escalated · answer D2 · gate it green · 1 more", row["words"]
        assert {"decide D2", "gate it green", "patch round 1 stopped: red"} <= set(row["detail"])'''
    old2 = '''    assert other["yours"]["words"] == (
            "stopped: fix its cause and rerun · decide D1 · read finding D2"
        ), other["yours"]["words"]'''
    new2 = '''    # A finding is no need (479 R1): the words name every need, and never the finding.
        assert other["yours"]["words"] == (
            "stopped: fix its cause and rerun · decide D1"
        ), other["yours"]["words"]'''
    old3 = '''    assert card["needs"] == ["read the escalation", "read finding D1"], card'''
    new3 = '''    assert card["needs"] == ["read the escalation"], card'''
    for o, n in ((old1, new1), (old2, new2), (old3, new3)):
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 24

Command:
    grep -n "def _unbuilt_ready" -A20 tests/test_board.py; grep -n "^TICKED" -A4 tests/test_board.py
Exit: 0
Output:
    6440-    _write(folder / "decisions.md", "# Decisions\n\n"
    6441-           "- [x] D1 (code round 1, default): page at 50 → decided: 100\n")  # fmt: skip
    6442-    return folder
    6443-
    6444-
    6445-@pytest.mark.portable
    6446-def test_unbuilt_answers_send_a_ready_and_an_escalate_to_needs_you(
    6447-    repo, monkeypatch, capsys
    6448-) -> None:
    6449-    """456 R5: at `test`, an answer the build doesn't follow is `build answers D<n>` for a READY
    6450-    and an ESCALATE alike, so neither is Ready nor answered; a patch round running silences it
    6451-    and makes the column Building; a stopped one is `patch round <k> stopped: <why>`. `status`
    6452-    reads the same needs."""
    6453-    ready = _unbuilt_ready(repo, "050-ready-unbuilt")
    6454-    esc = _escalated(repo, "051-esc-unbuilt", "test", commit=["src/esc.py"])
    2028:TICKED = (
    2029-    "# Decisions\n\n"
    2030-    "- [x] D1 (code round 1, blocking): keep drafts 30 days? → decided: 30\n"
    2031-    "- [x] D2 (builder round 1, default): page at 50 → decided: 50\n"
    2032-    "- [x] R1 (person, restart): try the other store\n"

### Call 25

Command:
    SDLC_CPUS=${SDLC_CPUS:-2}; uv run --group dev pytest -q -p no:randomly tests/test_sdlc.py -k "open_finding_is_never or decide_step_never" tests/test_board.py::test_a_finding_alone_never_holds_a_card tests/test_board.py::test_an_escalation_on_answered_lines_is_ready tests/test_board.py::test_two_needs_keep_the_first_state_and_count_the_rest 2>&1 | tail -15
Exit: 0
Output:
            rec = _rec(findings=FINDINGS, mode="factory", stage="test", decision="READY", id="008")
    >       assert sdlc.decide_step(rec | {"needs": sdlc.needs_of(rec)}) is None
    E       AssertionError: assert '/sdlc-factory:decide 008' is None
    E        +  where '/sdlc-factory:decide 008' = <function decide_step at 0x10a5be660>(({'stage': 'test', 'tier': 2, 'problems': [], 'stopped': None, ...} | {'needs': ['read finding D6']}))
    E        +    where <function decide_step at 0x10a5be660> = sdlc.decide_step

    tests/test_sdlc.py:3804: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_an_open_finding_is_never_a_need[build] - Asse...
    FAILED tests/test_sdlc.py::test_an_open_finding_is_never_a_need[stopped] - As...
    FAILED tests/test_sdlc.py::test_an_open_finding_is_never_a_need[pending] - As...
    FAILED tests/test_sdlc.py::test_an_open_finding_is_never_a_need[ready] - Asse...
    FAILED tests/test_sdlc.py::test_an_open_finding_is_never_a_need[escalate] - A...
    FAILED tests/test_sdlc.py::test_decide_step_never_names_decide_for_findings_alone
    6 failed, 1 passed, 350 deselected in 27.11s

### Call 26

Command:
    grep -n "378 R9" scripts/*.py plugins/factory/scripts/*.py
Exit: 0
Output:
    scripts/factory_records.py:859:    `looks` the current look lines still open, `findings` the open finding lines (378 R9), never

### Call 27

Command:
    sed -n 855,865p scripts/factory_records.py
Exit: 0
Output:
        is none: it is no answer of the person's; a `look` line is none either), and `problems`: an
        open box the ledger can't read, or a file that won't. `reasons` are the current decision's
        `gate` and `look` reasons, each with whether it is `filed` (a look with a current ledger line)
        and `cleared` (a look answered; a gate never here: `needs_of()` reads the hand gate), and
        `looks` the current look lines still open, `findings` the open finding lines (378 R9), never
        pending, assumed or a decision line, and `specifying`, whether its spec is under way
        (`specifying()`). A look line is current only while it names the newest round and the
        current decision gives it word for word. `unbuilt`, the answers the build doesn't follow
        (`unbuilt()`), and `patch`, the newest patch round (`patch_reading()`), each read with the
        records `ledger` (456 R4): with none, no directed record or patch round counts. The
        Reconsider section is filed as a blocking line (465 R9), current by the same rule, pending

### Call 28

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_sdlc.py::test_an_open_finding_is_never_a_need tests/test_sdlc.py::test_decide_step_never_names_decide_for_findings_alone tests/test_board.py::test_a_finding_alone_never_holds_a_card tests/test_board.py::test_an_escalation_on_answered_lines_is_ready tests/test_board.py::test_two_needs_keep_the_first_state_and_count_the_rest 2>&1 | tail -15
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed in 9.90s

### Call 29

Command:
    mkdir -p /tmp/b479 && cp scripts/sdlc.py /tmp/b479/sdlc.py && git show HEAD:scripts/sdlc.py > scripts/sdlc.py && uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_finding_alone_never_holds_a_card tests/test_board.py::test_an_escalation_on_answered_lines_is_ready 2>&1 | tail -4; cp /tmp/b479/sdlc.py scripts/sdlc.py && git diff --stat scripts/sdlc.py
Exit: 75
Output:
    479-findings-never-hold-a-change: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 30

Command:
    git diff --stat scripts/sdlc.py; ls /tmp/b479 2>&1
Exit: 1
Output:
     scripts/sdlc.py | 17 ++++++-----------
     1 file changed, 6 insertions(+), 11 deletions(-)
    ls: /tmp/b479: No such file or directory

### Call 31

Command:
    grep -n "^def _entry\|^def _ready\|^def _folder\|^def _repo\|^def _run\b\|^def _git\b\|^def _begin\|^def drive_train\|^from\|^import\|drive_train" tests/test_land.py | head -30
Exit: 0
Output:
    16:import os
    17:import re
    18:import shutil
    19:import subprocess
    20:import sys
    21:from pathlib import Path
    23:import in_process
    24:import intents
    25:import pytest
    26:from factory_helpers import _recorded, git_calls, said_calls
    27:from in_process import REAL_PROCESS_TESTS, InProcessRefused
    28:from train_driver import drive_train
    57:def _git(root: Path, *args: str) -> str:
    64:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    435:def _repo(tmp_path: Path) -> Path:
    446:def _ready(
    729:def _folder(tree: Path) -> Path:
    1190:def _entry(name: str, **parts) -> dict:
    4120:    readings = drive_train(factory, root, capsys, [checked, deployed], "person", strict=True)
    5628:        drive_train(factory, root, capsys, [tree], "person", strict=True)

### Call 32

Command:
    sed -n 435,520p tests/test_land.py; sed -n 1186,1195p tests/test_land.py; sed -n 4095,4140p tests/test_land.py; sed -n 1,60p tests/train_driver.py
Exit: 0
Output:
        lines = [f"VERDICT: {says}", *(f"- CHANGE: {c}" for c in changes)]
        evidence = (
            "\n## Evidence\n$ true\nexit: 0\n" if role in factory.evidence.RUNS_THE_CHANGE else ""
        )
        return "\n".join(lines) + "\n" + evidence


    def verified(factory, folder: Path, n: int, kept=(), dropped=()) -> None:
        """The arbiter's answers, each `<role>: <change>` as the reviewer asked it."""
        lines = [f"- KEPT: {c}" for c in kept] + [f"- DROPPED: {c}" for c in dropped]
        (folder / "reviews" / f"land-{n}" / factory.VERIFIED).write_text(
            "\n".join(lines) + "\n", encoding="utf-8"
        )


    def asked(found: dict) -> list[str]:
        """Every change a landing round's reviewers asked for, as `<role>: <change>`."""
        return [
            f"{role}: {c}" for role, r in found["reviews"].items()
            if r["verdict"] == "CHANGES" for c in r["changes"]

### Call 33

Command:
    grep -n "^def _train\b" -A15 tests/test_land.py; grep -n "def drive_train" -A30 tests/train_driver.py | head -45
Exit: 0
Output:
    75-    checks=None,
    76-    strict: bool = False,
    77-    limit: int = 80,
    78-    until=None,
    79-) -> list[dict]:
    80-    """Run the train as the land skill did, step by step, in process. With `begin`, first begin
    81-    one over those worktrees' changes `by` auto or person, unless one is under way.
    82-    `resolve(tree, files)` writes a resolution, unless the reading says it was `replayed`;
    83-    `review(folder, n, role)` a verdict (PASS by default); `arbitrate(folder, verdict)` the
    84-    arbiter's answer (every change dropped by default);
    85-    `mend(folder, n, role)` the role's reply again (a passing one by default), recorded in
    86-    `runs/mended` as `agent --task land-mend` records it; `reask(folder, n, role)` the reply a
    87-    fresh session gives when the person chose to ask it afresh (`mend`'s by default), recorded as
    88-    `agent --task land-reask` records it (264); `checks(folder, n)` the approver's
    89-    judgement of a changed `checks.md` under the `Judged:` line the script writes (`CHECKS:
    90-    HARMLESS` by default). A `commit` runs what the reading says
    91-    comes `before` it (`accept`, `cases`); an `eject` runs `--eject` whatever its cause. With
    92-    `strict`, every gate must pass, no stack may conflict, a close must merge and a `stop` is a
    93-    failure. Stops at `done`, at `stop` (after `--stop`), or once `until(reading)` holds. Returns
    94-    every reading, an `eject`'s with what `--eject` printed as `did`."""

### Call 34

Command:
    sed -n 200,225p tests/test_factory_decisions.py
Exit: 0
Output:
        assert code == 1 and "D1 isn't a decided line" in out["refusals"][0], out

        monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **kw: (0, {}, ""))
        cfg = factory.load_config(root)[0]
        open_signal = "decisions still open or assumed in decisions.md"
        assert open_signal in factory.landing.land_signals(folder, root, "READY", cfg)[0], (
            "D2 is assumed"
        )
        path = folder / "decisions.md"
        path.write_text(path.read_text().replace("- [ ] D2", "- [x] D2").replace(
            "Page at 100.", "Page at 100. → decided: 100"))  # fmt: skip
        assert open_signal not in factory.landing.land_signals(folder, root, "READY", cfg)[0], (
            "D1 isn't open"
        )
        assert factory.landing.land_parts(folder, {})["assumed"] == [], (
            "a superseded line isn't assumed"
        )


    # ---------------------------------------------------------------- a default's alternatives

### Call 35

Command:
    grep -n "def _persons_impacts" -A25 plugins/factory/scripts/landing.py | head -35; grep -n "def by_refusal" -A15 plugins/factory/scripts/factory.py
Exit: 75
Output:
    479-findings-never-hold-a-change: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 36

Command:
    grep -n "def _persons_impacts" -A25 plugins/factory/scripts/landing.py | head -35; grep -n "def by_refusal" -A15 plugins/factory/scripts/factory.py
Exit: 75
Output:
    479-findings-never-hold-a-change: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 37

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_land_parts_lists_only_open_findings tests/test_land.py::test_findings_are_listed_and_named_in_the_question tests/test_land.py::test_land_by_person_ticks_only_the_findings_its_yes_saw tests/test_land.py::test_the_commit_lists_the_findings_seen_at_landing tests/test_train.py::test_train_begin_records_the_findings_its_yes_saw 2>&1 | grep -E "^(E  |FAILED|ERROR)|passed|failed" | head -30
Exit: 0
Output:
    E
    E         ...Full output truncated (5 lines hidden), use '-vv' to show
    E       AssertionError: shown
    E
    E         Written. See .sdlc/work/001-shown/.
    E
    E         Shown at landing:
    E         - the copy on the drafts page — it reads flat
    E         - a test leans on the session's settings — it may flake
    E
    E         Sdlc-Landed: by=person
    E
    E       assert 'Findings seen:\n- D5 (security round 2): the token reaches the log\n- D6 (builder round 1): an earlier one' in "shown\n\nWritten. See .sdlc/work/001-shown/.\n\nShown at landing:\n- the copy on the drafts page — it reads flat
    E       KeyError: 'findings'
    FAILED tests/test_land.py::test_land_parts_lists_only_open_findings - KeyErro...
    FAILED tests/test_land.py::test_findings_are_listed_and_named_in_the_question
    FAILED tests/test_land.py::test_land_by_person_ticks_only_the_findings_its_yes_saw
    FAILED tests/test_land.py::test_the_commit_lists_the_findings_seen_at_landing
    FAILED tests/test_train.py::test_train_begin_records_the_findings_its_yes_saw
    5 failed in 4.57s

### Call 38

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_land_parts_lists_only_open_findings tests/test_land.py::test_findings_are_listed_and_named_in_the_question tests/test_land.py::test_land_by_person_ticks_only_the_findings_its_yes_saw tests/test_land.py::test_the_commit_lists_the_findings_seen_at_landing tests/test_train.py::test_train_begin_records_the_findings_its_yes_saw 2>&1 | grep -E "^(E  |FAILED|ERROR)|passed|failed" | head -30
Exit: 0
Output:
    5 passed in 3.53s

### Call 39

Command:
    echo "${SDLC_CPUS:-unset}"
Exit: 0
Output:
    1

### Call 40

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py tests/test_train.py tests/test_sdlc.py tests/test_board.py tests/test_status.py -k "finding or shown or question or begin or decide_step or needs or answered or two_needs" 2>&1 | grep -E "^(E  |FAILED|ERROR)|passed|failed" | head -30
Exit: 0
Output:
    109 passed, 1450 deselected in 36.87s

### Call 41

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py::test_the_landing_reads_an_unread_finding_as_no_decision tests/test_autopilot.py::test_autopilot_never_answers_a_finding tests/test_autopilot.py::test_autopilot_holds_an_unseen_finding tests/test_factory_loop.py::test_verdicts_lists_open_findings_beside_any_step 2>&1 | tail -3; grep -rn "def test_ask_lists_open_findings" tests/
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 3.48s
    tests/test_factory_decisions.py:2996:def test_ask_lists_open_findings(tmp_path, capsys) -> None:

### Call 42

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py::test_ask_lists_open_findings
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.34s

### Call 43

Command:
    grep -rn "read finding\|open finding\|finding D<n>\|a finding\b" docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/SKILL.md plugins/factory/skills/build/SKILL.md plugins/factory/skills/decide/SKILL.md | head -40
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:802:   **Findings.** Whatever `next` names, the reading lists `findings`: each open finding line an
    plugins/factory/skills/build/SKILL.md:813:   It ticks the finding with their words, and refuses any line that isn't an open finding. Show
    plugins/factory/README.md:245:  decision, a finding no person has read, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
    plugins/factory/README.md:835:direction the build followed, as your word and not a finding. A direction that contradicts a
    plugins/factory/README.md:880:*Needs you* (`read finding D<n>`, at `build` and at `test`). Only you clear one: at `build`, the
    plugins/factory/README.md:883:to one sends nothing back to the build. Autopilot never answers a finding, and holds a change
    plugins/factory/README.md:1373:person's patch round builds it`, since autopilot never runs a patch round; an open finding (`- FINDING:`), which no person has seen, held as `a
    docs/REFERENCE.md:251:  person's prompt. Each failure is a finding marked `By: ship-behaviour`, and the commands run are
    docs/REFERENCE.md:1038:ESCALATE), `read finding D<n>` for each finding still open, the `/sdlc-factory:decide NNN` step
    docs/REFERENCE.md:1060:reason isn't green, or it holds no decision at all, an open finding at `build` or `test` (`read finding D<n>`),
    docs/REFERENCE.md:1358:output, with no `exit:` line. `sdlc.py findings` reads it as evidence, never as a finding, and
    docs/REFERENCE.md:1367:line the commit carries; `sdlc.py ship` refuses while a finding is `open` or `fix`, a deep
    docs/REFERENCE.md:2459:  when first seen, and the board and `status` show `read finding D<n>` under Needs you. Only the
    docs/REFERENCE.md:2468:  landing:`. An open finding of any severity is never a SHOWN line: it is a look, with its risk,
    docs/REFERENCE.md:2484:Autopilot never answers a finding, and holds a change carrying an open one (`a finding no person has
    plugins/factory/skills/decide/SKILL.md:153:`file as bug: <severity>: <path>[, <path>…]: <title>`, or `fix: <words>`; a finding's is `seen`, or

### Call 44

Command:
    sed -n 1030,1064p docs/REFERENCE.md; echo ----; sed -n 2450,2490p docs/REFERENCE.md; echo ----; sed -n 872,888p plugins/factory/README.md; echo ----; sed -n 798,818p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
       `stop`, removed on any other step. It also writes the step it read, with since when, to
       `.sdlc/work/NNN-slug/runs/step.md`, which the board's step track reads; leave both to it.

       **Findings.** Whatever `next` names, the reading lists `findings`: each open finding line an
       agent raised (`- FINDING:`), as `id`, `source` and `text`. A finding stops nothing and asks
       nothing. Tell the person each id the first time a reading lists it, naming the change, who
       raised it and its words, without stopping the run or asking a question. When the person answers
       one while the change is at `stage: build`, `Write` their words, as they gave them, to
       `.sdlc/work/NNN-slug/runs/tell.md` and record them on that line:

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to <D>
       ```

       It ticks the finding with their words, and refuses any line that isn't an open finding. Show
       the person the `words` it reports it wrote, exactly. A
       finding still open at `stage: test` is asked by `/sdlc-factory:decide`.

       - **`build`**: no builder report exists yet (a run that stopped before the first), or a
         restart's or an upgrade's round has none: go back to step 1. At an upgrade's round the

### Call 45

Command:
    grep -n "Shown at landing\|notes seen as shown\|land-check\b.*shown\|SHOWN" plugins/factory/skills/land/SKILL.md | head -20
Exit: 0
Output:
    92:decisions, `How to recover:` lines, agents' nits to file, `Shown at landing:`, the approver's
    93:`- SHOWN:` notes, information it gives the person to see, which the yes records as seen and the
    94:commit carries under `Shown at landing:`, and `Looks filed:`, each look the person answered `file
    96:`clear`, true when no change in the batch has a signal (a change with `- SHOWN:` notes has the
    174:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when
    179:an option in that order, labelled as written, `header` the skill's name, and `land-check`'s `shown`,

### Call 46

Command:
    sed -n 84,100p plugins/factory/skills/land/SKILL.md; grep -n "^## \|Step 1\|by id" plugins/factory/skills/land/SKILL.md | head -30
Exit: 0
Output:
    by the script; `shown`, what that question calls `as shown`, rendered by the script for the dialog
    (each change by its title, then its acceptance checks, `Person's steps`, cases, undone notes with their dispositions, assumed
    decisions, `How to recover:` lines, agents' nits to file, `Shown at landing:`, the approver's
    `- SHOWN:` notes, information it gives the person to see, which the yes records as seen and the
    commit carries under `Shown at landing:`, and `Looks filed:`, each look the person answered `file
    as seed: …` or `file as bug: …` in `/sdlc-factory:decide`, with the entry it is held as); and
    `clear`, true when no change in the batch has a signal (a change with `- SHOWN:` notes has the
    `shown` signal, so the person sees them).

    ## Step 1 — Show it

    45:## Step 0 — The batch (mechanical, no confirmation needed)
    59:in the batch is shown with that change in Step 1, in the person's words. It records and never
    99:## Step 1 — Show it
    111:<why>)`); each assumed decision by id, with what the build assumed; each
    168:## Step 2 — WAIT for explicit approval
    198:## Step 3 — The train, unattended
    208:  isn't `noted` (Step 1 runs them;
    408:## Step 4 — Report and stop
    431:## Out of scope

### Call 47

Command:
    sed -n 70,84p plugins/factory/skills/land/SKILL.md; sed -n 99,130p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    <why>)`); each assumed decision by id, with what the build assumed; each
    nit to file, its `shown` line, `[nit] <title> (<theme>, <cost>, <value>; <paths>)`; the
    `How to recover:` lines; the entry's `deploy` and `cleanup`, the base branch's deploy and, while
    its `close_cleanup_runs` is true, its cleanup, as its close runs each (`Deploy after its close:`,
    `Cleanup after its close:`); its `commands`, each close key its own `.sdlc/config.toml` sets,
    changes or removes (`key`, its `base` value and the value it `lands` with, under `What a close
    runs, as it sets it:`). Then the changes `excluded`, each with why and that `/sdlc:ship` from its
    worktree lands it, and any `over_limit`, which the next landing takes.
    With an empty batch, say why and stop.

    **Then each change's skills' cases, before the question,** so its yes approves what they did
    rather than what they might do. For each change in the batch whose `cases` has a `scope` or an `unread`
    and isn't `noted` (its `findings.md` says nothing of them yet), say its cases and that the run is paid and
    capped (at most $<cap_usd>, or that its cap is unknown when its scope is `unread`), then run it, named here and in no rule, so the harness asks first:
    `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`. It writes the
    `Skill evals:` line ship reads, the cases that failed included: a failed case (one that failed
    its rerun too), one the sandbox spoiled, or a skipped run is no stop here but a signal the question
    shows. A run takes minutes, so run it with the Bash tool's `run_in_background` and read its JSON
    when it exits, before the next step. When the person declines that prompt, record the decline in
    these words, never theirs, behind its own prompt:

### Call 48

Command:
    grep -rn "read finding" --include=*.md --include=*.py --include=*.html --include=*.js . | grep -v "^./.sdlc/work/479-findings-never-hold-a-change\|^./.claude/" | head
Exit: 0
Output:
    plugins/factory/scripts/landing.py:846:    `Shown at landing:`, the agents' unread findings `Findings to read:` (479 R6) and the `Looks
    tests/test_board.py:2149:    assert "read finding" not in out, out
    tests/test_sdlc.py:3789:    the needs the same record gets with `findings: []`, and never `read finding D<n>`, so it
    tests/test_sdlc.py:3794:    assert not any(n.startswith("read finding") for n in got), got
    tests/test_sdlc.py:3806:    assert sdlc.decide_step(rec | {"needs": ["read finding D6"]}) is None
    .sdlc/work/479-findings-never-hold-a-change/intent.md:22:`read finding D<n>` (378 R9), at `build` and at `test` alike, so `column()` puts the change in
    .sdlc/work/479-findings-never-hold-a-change/intent.md:39:  `needs you:` line names no `read finding D<n>`, and `decide_step()` names no
    .sdlc/work/479-findings-never-hold-a-change/intent.md:41:- The landing's question lists each unread finding of each change under its own heading
    .sdlc/work/479-findings-never-hold-a-change/intent.md:55:batch holding an unread finding still never approves itself (`--by auto`), so the person's yes
    .sdlc/work/inbox.md:98:`needs_of()` (`scripts/sdlc.py`) turns each open `- FINDING:` line into `read finding D<n>` (378 R9), so a change moves to Needs you on the board and in `status` while an agent's note waits to be read, though a findin

### Call 49

Command:
    grep -n -i "finding" plugins/factory/agents/approver.md | head; grep -rn "Needs you" plugins/factory/skills/decide/SKILL.md | head -5
Exit: 0
Output:
    32:You have no shell. You judge from the files, the reviewers' findings and how they changed round to
    44:**ESCALATE** when a person needs to look before anything else happens: a Critical or High finding
    51:approved. A ledger line already ticked, a finding's included, is answered: it is no reason to
    59:finding still open, a disagreement, a departure from the spec, a requirement with neither a test
    68:its yes records as seen. An open finding of any severity is never a SHOWN line: it is a look the
    71:look. What escalates still escalates: an open Critical or High finding, a disagreement, a
    128:    Critical or High finding still open, a disagreement, a departure from the spec, a requirement
    131:    person hasn't approved; any other open finding you won't let land unseen, a Medium among them,
    135:    the finding's own severity when it is one of the four, else your judgement. A look with no
    147:  never an open finding: the landing's question shows it, and its yes records it as seen.
    plugins/factory/skills/decide/SKILL.md:50:  `/sdlc:status` lists the open changes, and those that need deciding under `■ Needs you`.

### Call 50

Command:
    sh -c "$(awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/479-findings-never-hold-a-change/checks.md)" && echo PASS
Exit: 0
Output:
    PASS

### Call 51

Command:
    ! grep -q "read finding D" docs/REFERENCE.md plugins/factory/README.md scripts/sdlc.py && grep -q "its agents' findings read as shown" plugins/factory/skills/land/SKILL.md && grep -q "Findings to read" plugins/factory/skills/land/SKILL.md && grep -q "Findings seen:" plugins/factory/skills/land/SKILL.md && tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "offered by \`/sdlc-factory:decide\` to a person who wants to answer it first, and otherwise listed at the landing" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "seen at landing"
Exit: 0
Output:
    (Bash completed with no output)

### Call 52

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py tests/test_sdlc.py tests/test_board.py tests/test_land.py tests/test_train.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py tests/test_sdlc.py tests/test_board.py tests/test_land.py tests/test_train.py
Exit: 1
Output:
    E501 Line too long (103 > 100)
        --> plugins/factory/scripts/landing.py:3583:101
         |
    3581 |                                  "checks": _checks_now(folder, tree)[0] if sha else [],
    3582 |                                  "findings": [f["id"] for f in
    3583 |                                               open_findings(factory.read_ledger(folder))]}  # fmt: skip
         |                                                                                                     ^^^
    3584 |     state = {
    3585 |         "base": base, "by": by, "order": [r["change"] for r in picked],
         |

    Found 1 error.

### Call 53

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py tests/test_sdlc.py tests/test_board.py tests/test_land.py tests/test_train.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py tests/test_sdlc.py tests/test_board.py tests/test_land.py tests/test_train.py
Exit: 1
Output:
         |
    1108 |     assert batch["shown"].index("Shown at landing:") < batch["shown"].index("Findings to read:")
         -     assert "its approver's notes seen as shown, its agents' findings read as shown" in (
         -         batch["question"]
    1109 +     assert (
    1110 +         "its approver's notes seen as shown, its agents' findings read as shown"
    1111 +         in (batch["question"])
    1112 |     ), batch["question"]
    --------------------------------------------------------------------------------
    1117 |     )])  # fmt: skip
         -     assert shown.index("Shown at landing:") < shown.index("Findings to read:") < shown.index(
         -         "Looks filed:"
    1118 +     assert (
    1119 +         shown.index("Shown at landing:")
    1120 +         < shown.index("Findings to read:")
    1121 +         < shown.index("Looks filed:")
    1122 |     ), shown
         |

    2 files would be reformatted, 5 files already formatted

### Call 54

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py tests/test_sdlc.py tests/test_board.py tests/test_land.py tests/test_train.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py tests/test_sdlc.py tests/test_board.py tests/test_land.py tests/test_train.py
Exit: 0
Output:
    All checks passed!
    7 files already formatted

### Call 55

Command:
    mkdir -p /tmp/b479 && cp scripts/sdlc.py /tmp/b479/sdlc.py && git show HEAD:scripts/sdlc.py > scripts/sdlc.py && uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_a_finding_alone_never_holds_a_card tests/test_board.py::test_an_escalation_on_answered_lines_is_ready 2>&1 | grep -E "^(E  .*(Assert|assert)|FAILED)|passed|failed" | head -8; cp /tmp/b479/sdlc.py scripts/sdlc.py && git diff --stat scripts/sdlc.py
Exit: 0
Output:
    E       AssertionError: assert ('needs-you',...D9'], 'other') == ('ready', [], 'approved')
    E       AssertionError: {'change': '046-esc-finding', 'id': '046', 'slug': 'esc-finding', 'title': '046 — esc-finding', ...}
    E       assert ['read the es...d finding D1'] == ['read the escalation']
    FAILED tests/test_board.py::test_a_finding_alone_never_holds_a_card - Asserti...
    FAILED tests/test_board.py::test_an_escalation_on_answered_lines_is_ready - A...
    2 failed in 2.47s
     scripts/sdlc.py | 17 ++++++-----------
     1 file changed, 6 insertions(+), 11 deletions(-)

### Call 56

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 479
Exit: 1
Output:
            answer, `D<n> (<source>): <question>`, and its next step names the build then the landing;
            a decision still to make comes first."""
            folder = _unbuilt_ready(repo, "052-ready-row")
            card = _cards(repo)["052-ready-row"]
            assert card["unbuilt_row"] == "Answers not built · build it first"
            assert card["unbuilt_hover"] == ["D1 (code round 1): page at 50"]
            assert card["next"] == "/sdlc-factory:build 052 builds them, then /sdlc-factory:land"
            with (folder / "decisions.md").open("a", encoding="utf-8") as f:
                f.write("- [ ] D2 (code round 1, finding): R4 names no table.\n")
            card = _cards(repo)["052-ready-row"]
    >       assert card["next"].startswith("/sdlc-factory:decide 052"), card["next"]
    E       AssertionError: /sdlc-factory:build 052 builds them, then /sdlc-factory:land
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0x116cf8420>('/sdlc-factory:decide 052')
    E        +    where <built-in method startswith of str object at 0x116cf8420> = '/sdlc-factory:build 052 builds them, then /sdlc-factory:land'.startswith

    tests/test_board.py:6531: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_card_names_its_unbuilt_answers - Asserti...
    1 failed, 7316 passed, 69 skipped in 411.28s (0:06:51)

### Call 57

Command:
    sed -n 6518,6540p tests/test_board.py; grep -n "def next_action" -A40 scripts/board.py | grep -n "decide\|unbuilt\|builds them" 
Exit: 0
Output:
        card = _cards(repo)["052-ready-row"]
        assert card["unbuilt_row"] == "Answers not built · build it first"
        assert card["unbuilt_hover"] == ["D1 (code round 1): page at 50"]
        assert card["next"] == "/sdlc-factory:build 052 builds them, then /sdlc-factory:land"
        with (folder / "decisions.md").open("a", encoding="utf-8") as f:
            f.write("- [ ] D2 (code round 1, finding): R4 names no table.\n")
        card = _cards(repo)["052-ready-row"]
        assert card["next"].startswith("/sdlc-factory:decide 052"), card["next"]
        _write(folder / "build" / "patch-1.md", "Patched.\n- BUILT: D1: paged at 100\n")
        assert _cards(repo)["052-ready-row"]["unbuilt_row"], "R15: a round not done builds nothing"
        _patched(repo, folder, report="Patched.\n- BUILT: D1: paged at 100\n")
        _write(folder / "decisions.md", "# Decisions\n\n"
               "- [x] D1 (code round 1, default): page at 50 → decided: 100\n")  # fmt: skip
        card = _cards(repo)["052-ready-row"]
        assert (card["unbuilt_row"], card["unbuilt_hover"], card["column"]) == (None, [], "ready")


    38:1263-    # running `/sdlc-factory:build` (which asks it again when rerun; `/sdlc-factory:decide`
    40:1265-    # `decide`.
    41:1266-    ids = [n.removeprefix("decide ") for n in entry.get("needs") or [] if n.startswith("decide ")]

### Call 58

Command:
    grep -n "def next_action" scripts/board.py
Exit: 0
Output:
    1226:def next_action(entry: dict) -> str:

### Call 59

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_card_names_its_unbuilt_answers
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.39s

### Call 60

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_sdlc.py::test_an_open_finding_is_never_a_need tests/test_sdlc.py::test_decide_step_never_names_decide_for_findings_alone tests/test_board.py::test_a_finding_alone_never_holds_a_card tests/test_board.py::test_an_escalation_on_answered_lines_is_ready tests/test_board.py::test_two_needs_keep_the_first_state_and_count_the_rest tests/test_board.py::test_the_card_names_its_unbuilt_answers tests/test_land.py::test_land_parts_lists_only_open_findings tests/test_land.py::test_findings_are_listed_and_named_in_the_question tests/test_land.py::test_land_by_person_ticks_only_the_findings_its_yes_saw tests/test_land.py::test_the_commit_lists_the_findings_seen_at_landing tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds tests/test_land.py::test_shown_notes_are_asked_shown_and_committed tests/test_train.py::test_train_begin_records_the_findings_its_yes_saw tests/test_factory_decisions.py::test_the_landing_reads_an_unread_finding_as_no_decision tests/test_factory_decisions.py::test_ask_lists_open_findings tests/test_autopilot.py::test_autopilot_never_answers_a_finding tests/test_autopilot.py::test_autopilot_holds_an_unseen_finding tests/test_factory_loop.py::test_verdicts_lists_open_findings_beside_any_step
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed in 8.47s

### Call 61

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py tests/test_sdlc.py tests/test_board.py tests/test_land.py tests/test_train.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/factory_records.py plugins/factory/scripts/landing.py tests/test_sdlc.py tests/test_board.py tests/test_land.py tests/test_train.py
Exit: 0
Output:
    All checks passed!
    7 files already formatted

### Call 62

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/factory_records.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_land.py
     M tests/test_sdlc.py
     M tests/test_train.py
    ?? .sdlc/work/479-findings-never-hold-a-change/
    983bbd03 File 2026-12-20-1

