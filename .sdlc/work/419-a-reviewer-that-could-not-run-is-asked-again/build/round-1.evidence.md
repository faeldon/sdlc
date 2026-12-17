# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f46b2ac0-fba6-42b0-964f-464eecd6dbbb
Task: build

### Call 1

Command:
    ls .sdlc/work/419-*/ && cat .sdlc/work/419-*/intent.md .sdlc/work/419-*/spec.md && cat .sdlc/work/419-*/plan.md; git status --short; git log --oneline -3
Exit: 0
Output:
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
    ?? .sdlc/work/419-a-reviewer-that-could-not-run-is-asked-again/
    2ec2289c Close 418-landing-fix-to-own-records-is-a-fix
    ec005f87 A landing fix that edits only the change's own checks.md, plan.md or intent.md is taken as stacked
    75e69217 Close 414-evidence-splits-blank-lines-and-redacts-replies

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py && grep -n "def verdict_unread\|def verdict_told\|def verdict_mend\|def _no_verdict\|MEND_MARKERS\|MEND_CAUSE_NAMES\|def read_rounds\|def _rounds_at_depth\|def land_verdict\|def land_reviews\|def holds\|def unanswered\|def preamble\|def opening\|COMMAND_BUSY_EXIT\|BUSY_RE\|def cmd_command_run\|def agent_hold\|def cmd_agent\|def _record_mend\|def _reask_prompt\|def _land_task\|def loop_state\|lists no - CHANGE\|def _agent_wait_problem\|def mend_round\|def land_mended\|def _note_unrecorded\|def session_calls\|def _refused\|CHANGE_RE =" plugins/factory/scripts/*.py scripts/factory_records.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:8358:    `COMMAND_BUSY_EXIT` (R7). Any other script runs unheld (`_run_unheld()`)."""
    plugins/factory/scripts/factory.py:8393:        return COMMAND_BUSY_EXIT
    plugins/factory/scripts/factory.py:8414:def holds(role: str, reply: str, task: str | None = None) -> bool:
    plugins/factory/scripts/factory.py:8905:def _reask_prompt(
    plugins/factory/scripts/factory.py:8937:MEND_MARKERS = (
    plugins/factory/scripts/factory.py:8967:    `MEND_MARKERS` cause, every arbiter problem `arbiter-answers`, one of no known shape `other`,
    plugins/factory/scripts/factory.py:8968:    and `other` alone when no problem names the reply. Each cause once, in `MEND_CAUSE_NAMES`
    plugins/factory/scripts/factory.py:8973:        else next((cause for marker, cause in MEND_MARKERS if marker in p), "other")
    plugins/factory/scripts/factory.py:8976:    return [c for c in MEND_CAUSE_NAMES if c in found]
    plugins/factory/scripts/factory.py:8999:def _land_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Path, bool] | str:
    plugins/factory/scripts/factory.py:9241:def cmd_agent(
    plugins/factory/scripts/landing.py:191:def land_mended(folder: Path, n: int) -> set[str]:
    plugins/factory/scripts/landing.py:4679:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    plugins/factory/scripts/landing.py:4791:def land_reviews(path: Path, roles: list[str]) -> dict[str, dict]:
    plugins/factory/scripts/parking.py:107:    found = {m.group(1).lower(): m.group(2) for m in factory.BUSY_RE.finditer(output or "")}
    plugins/factory/scripts/run_state.py:168:def loop_state(
    scripts/factory_records.py:70:MEND_CAUSE_NAMES = (
    scripts/factory_records.py:84:CHANGE_RE = re.compile(r"^\s*- CHANGE:\s*(.+?)\s*$")
    scripts/factory_records.py:243:def opening(lines: list[str], regex: re.Pattern) -> tuple[int, re.Match] | None:
    scripts/factory_records.py:1084:            c if c in MEND_CAUSE_NAMES else "other" for c in named

### Call 3

Command:
    sed -n 2330,2620p plugins/factory/scripts/factory.py
Exit: 0
Output:
        run: dict,
        rounds: list[dict],
        first: int,
        listed: list[str],
        docs: list[str],
    ) -> None:
        """Add to `run` the reviewers that join it, the UI reviewers (`ui_review()`) and the docs
        reviewer (`docs_review()`), and each answer's round's reading (`answered`), and judge each
        round's `complete` against them, in place."""
        run["ui"] = ui_review(cfg, rounds, run["changed"])
        if run["ui"]:
            run["reviewers"] += [r for r in UI_REVIEWERS if r not in run["reviewers"]]
        run["docs"] = docs_review(docs, rounds, run["changed"], root)
        if run["docs"] and "docs" not in run["reviewers"]:
            run["reviewers"].append("docs")
        # Each round only answers wrote is judged against its own reading (257), in order, so the
        # round after reads this one's `complete` as judged.
        run["answered"] = {}
        for n in sorted({r["round"] for r in rounds} | {build_round(folder)} - {0}):
            reading = answer_round(root, folder, cfg, run, rounds, n, first, listed, docs)

### Call 4

Command:
    sed -n 7390,7420p plugins/factory/scripts/factory.py && sed -n 7670,7740p plugins/factory/scripts/factory.py && sed -n 3850,3880p plugins/factory/scripts/factory.py
Exit: 0
Output:
        its own."""
        path = folder / STEP
        try:
            before = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            before = None
        old = read_step(before or "") or {}
        out = {"next": "mend", "round": rnd, "limit": old.get("limit"), "role": role,
               "reviewers": old.get("reviewers") or [], "depth": old.get("depth")}  # fmt: skip
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(step_text(out, _utc_now()), encoding="utf-8", newline="\n")
        return before


    def _unrecord_mend(folder: Path, before: str | None) -> None:
        """Put `runs/step.md` back as it was before a mend whose session failed, so no card says
        `mending` while no session runs."""
        path = folder / STEP
        if before is None:
            path.unlink(missing_ok=True)

### Call 5

Command:
    sed -n 7930,7950p plugins/factory/scripts/factory.py && sed -n 8250,8440p plugins/factory/scripts/factory.py
Exit: 0
Output:
        lines = reply.splitlines()
        if role in REVIEWERS:
            return any(map(VERDICT_RE.match, lines))
        if role == "approver":
            return any(map(CHECKS_RE.match if task == "land-checks" else DECISION_RE.match, lines))
        if role == "arbiter":
            return any(KEPT_RE.match(line) or DROPPED_RE.match(line) for line in lines)
        if role in ("spec-writer", "intent-writer"):
            return any(line.rstrip("\r\n") == "---" for line in lines)
        if role == "autopilot-planner":
            return any(re.match(r"^\s*(- WAVE:|NONE\s*$)", line) for line in lines)
        return evidence.EVIDENCE in [line.strip() for line in lines]


    def purpose_of(
        task: str, role: str, rnd: int | None, first: int, land: int | None, earlier: list[dict]
    ) -> str:
        """What a run of `task` for `role` is for, one of `PURPOSES`: a `rerun` when a row `earlier`
        in the change's `costs.jsonl` ran the same `RERUNNABLE` task for the same role in the same
        round (`rnd`) or landing round (`land`); else the task's own (`TASK_PURPOSE`), or, for

### Call 6

Command:
    sed -n 8895,9060p plugins/factory/scripts/factory.py
Exit: 0
Output:
            for name in state["order"]:
                each = state["changes"][name]
                if each.get("ejected") or not each.get("pre"):
                    continue
                rel_each = f"{work_rel(root)}/{name}"
                intent = _git(root, "show", f"{each['pre']}:{rel_each}/intent.md") or ""
                title = next(
                    (ln[2:].strip() for ln in intent.splitlines() if ln.startswith("# ")), name
                )
                spec = "spec.md" if frontmatter(intent).get("tier") == "2" else "intent.md"
                this = " " + prompt_part("train-resolve", "this") if name == folder.name else ""
                listed.append(
                    prompt_part(
                        "train-resolve",
                        "change",
                        name=name,
                        this=this,
                        title=title,
                        pre=each["pre"],
                        rel=rel_each,

### Call 7

Command:
    sed -n 9060,9240p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _spec_preview(root: Path, folder: Path) -> str | None:
        """The spec draft's `## Requirements`, the part the gate's yes approves, as its WAIT's dialog
        preview (210), cut against `runs/spec-draft.md`, which holds the rest. None with no draft."""
        path = folder / SPEC_DRAFT
        if not path.is_file():
            return None
        return _requirements_preview(path.read_text(encoding="utf-8"), path.relative_to(root))


    def _requirements_preview(text: str, path: Path) -> str:
        """`text`'s `## Requirements` section, heading and all, cut to `PREVIEW_LINES` against `path`;
        a line saying it has none when it has none."""
        body = _section(text, "## Requirements").strip("\n")
        if not body:
            return f"{path.as_posix()} has no ## Requirements section"
        return _preview_cut(f"## Requirements\n\n{body}", path.as_posix())


    @memo_call

### Call 8

Command:
    sed -n 9241,9700p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # `preflight` are pinned (`_sdlc(..., pinned=True)`) to this factory's own version, never the
    # change's, so the half of a landing that calls them and the half that answers always come from
    # one tree (269).
    UNSET_FOR_SDLC = ("SDLC_CLOSE_RAN", OWN_SCRIPT_ENV, "VIRTUAL_ENV", MACHINE_HELD)
    # What the approver proposes as the change's release impact, read by land.
    # The release impacts, a copy of `sdlc.py`'s `IMPACTS`, pinned by `tests/test_train.py`: what a
    # person may give a change at the landing (`train --begin --impact`, 275).
    IMPACTS = ("major", "minor", "patch", "none")
    IMPACT_RE = re.compile(r"^\s*- IMPACT:\s*(major|minor|patch|none)\b")
    # Who passed the batch's gate, on each landed change's commit: the person, or no one (`auto`).
    LANDED = "Sdlc-Landed"
    FRESH_SKIPPED = "Fresh review: skipped, the factory's rounds stand in"
    # What the approver proposes for each undone notes.md item, and for each irreversible path the
    # diff touches: read by land-check, which shows them, and by land, which writes them. A
    # `pre-existing:` item may be proposed as a bug, `→ bug: <severity>: <path>[, <path>…]: <title>`,
    # and any item as a nit, `→ nit: <path>[, <path>…]: <title> {<theme> <cost> <value>}` (371): the
    # bug's `paths: title` split, less the severity, and the reviewers' weights, any cost and value
    # read so the landing can say why one outside the rubric is carried as a seed instead.
    UNDONE_RE = re.compile(r"^\s*- UNDONE:\s*(.+?)\s+→\s+(seed|dropped|bug|nit):\s*(.+?)\s*$")
    BUG_PROPOSAL_RE = re.compile(r"^([^\s:]+):\s*(.*?):\s+(.+)$")

### Call 9

Command:
    sed -n 1,60p plugins/factory/scripts/run_state.py && sed -n 160,420p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        ):
            out["next"], out["round"] = "rework", last["round"]
        elif out["directing"]:
            # The approver reads a build that followed every direction (273 R4).
            out["next"], out["round"] = "direct", last["round"]
        else:
            out["next"], out["round"], out["exhausted"] = "approve", last["round"], exhausted
        # The round's reading as an answer's round, at a review alone (257).
        out["answered"] = run["answered"].get(out["round"]) if out["next"] == "review" else None
        # The cheap nits a rework is handed, the round's own (`cheap_nits()`), and the ones the round
        # after it reviews: none when it starts a restarted or upgraded run, which starts fresh.
        # The docs round's rework, and its review, hand no nits: its builder edits the kept docs alone.
        out["handed"] = []
        rnd = out["round"]
        prev = next((r for r in rounds if r["round"] == (rnd or 0) - 1), None)
        fresh = {(restart or {}).get("round"), (upgrade or {}).get("round")}
        out["docs_round"] = out["next"] == "rework" and due
        if docs:
            fresh.add(docs["round"])
        if out["next"] == "rework" and not out["docs_round"]:

### Call 10

Command:
    sed -n 4679,4844p plugins/factory/scripts/landing.py && sed -n 185,215p plugins/factory/scripts/landing.py
Exit: 0
Output:
        pairs = (line.partition(" ") for line in lines)
        return {factory.RENAMED.get(r, r) for r, _, rnd in pairs if rnd.strip() == f"land-{n}"}


    def land_reasked(folder: Path, n: int) -> set[str]:
        """The roles `agent` has asked afresh in landing round `n` (264), from the
        `<role> land-<n> reask` lines of `runs/mended`, which `land_mended()` skips."""
        path = folder / factory.MENDED
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        want = [f"land-{n}", factory.REASK]
        return {factory.RENAMED.get(p[0], p[0]) for p in map(str.split, lines) if p[1:] == want}


    def cases_failures(record: dict | None) -> dict[str, list[str]]:
        """Each failed case in a run's `scope.json` and the graders that failed in its runs, in
        order, once each. A copy of `sdlc.py`'s `cases_failures()`, pinned by a test."""
        out: dict[str, list[str]] = {}
        verdicts = (record or {}).get("verdicts")
        for case, v in sorted(verdicts.items()) if isinstance(verdicts, dict) else []:
            if not isinstance(v, dict) or v.get("result") != "failed":

### Call 11

Command:
    sed -n 240,330p plugins/factory/scripts/evidence.py && sed -n 915,970p plugins/factory/scripts/evidence.py && sed -n 1180,1259p plugins/factory/scripts/evidence.py && grep -n "UNRECORDED\|def unrecorded" plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
            echoed = [m.group(1) for m in map(EXIT_RE.match, text.splitlines()) if m]
            if echoed:
                call["exit"] = int(echoed[-1])
            else:
                call.update(exit=None, why="its echoed exit isn't in its output")
    plugins/factory/scripts/evidence.py:120:`runs/unrecorded`, `UNRECORDED`, vouched in the records ledger, and a note it doesn't vouch for a
    plugins/factory/scripts/evidence.py:171:UNRECORDED = Path("runs") / "unrecorded"
    plugins/factory/scripts/evidence.py:259:    why there is none, never raising. Either way `UNRECORDED` is told (`_note_unrecorded()`).
    plugins/factory/scripts/evidence.py:275:    """`UNRECORDED` with the reply at `target`'s line dropped, and, when `why` is given, its line
    plugins/factory/scripts/evidence.py:283:    path = folder / UNRECORDED
    plugins/factory/scripts/evidence.py:305:# Why a reply stops when `UNRECORDED` is there and the records ledger doesn't vouch for it.
    plugins/factory/scripts/evidence.py:306:UNRECORDED_FORGED = (
    plugins/factory/scripts/evidence.py:307:    f"{UNRECORDED.as_posix()} isn't a record the script wrote: remove it, then rerun"
    plugins/factory/scripts/evidence.py:311:def unrecorded(root: Path, folder: Path, reply: Path) -> str | None:
    plugins/factory/scripts/evidence.py:312:    """Why the latest run of the reply at `reply` has no record (`UNRECORDED`), or None. A note
    plugins/factory/scripts/evidence.py:314:    has one, else `UNRECORDED_FORGED`, so a line deleted by hand never reads as no failed write
    plugins/factory/scripts/evidence.py:316:    path, rel = folder / UNRECORDED, reply.relative_to(folder).as_posix()
    plugins/factory/scripts/evidence.py:326:    return None if factory.vouched(root, folder, path) else UNRECORDED_FORGED
    plugins/factory/scripts/factory.py:4576:# ledger vouched before its latest line (`evidence.UNRECORDED`, 298 R6).
    plugins/factory/scripts/landing.py:4557:           factory.evidence.UNRECORDED, LAND_RESOLUTION)  # fmt: skip

### Call 12

Command:
    head -c 3000 tests/fixtures/stream-bash-calls.jsonl; echo; grep -n "is_error\": true" tests/fixtures/stream-bash-calls.jsonl | head -3 | cut -c1-600; grep -n "landing.py:4557" /dev/null; sed -n 4545,4565p plugins/factory/scripts/landing.py; sed -n 4570,4585p plugins/factory/scripts/factory.py
Exit: 0
Output:
        # A moved file the resolution changed, staged or not: its text is neither side's.
        carried = [p for p in moved if _neither_side(root, p)]
        if stray:
            backups = _sed_backups(stray, [*files, *moved], entries)
    EDITS_ROLES = ("builder", "resolver")
    # The record of an agent's edit to a file that is the person's or the script's alone (276).
    EDITED = Path("runs") / "edited.md"
    # The files no agent may change in its own session: the person's answers, the approved spec, the
    # record of an edit to either, so a later session can't clear a stop by removing it, and the note
    # of a reply whose evidence record couldn't be written, so a session can't put back a version the
    # ledger vouched before its latest line (`evidence.UNRECORDED`, 298 R6).
    WATCHED = ("decisions.md", "spec.md", EDITED.as_posix(), "runs/unrecorded")


    # The marker of an agent's own session (378 R4): `_claude()` gives it to every session, an agent's
    # own commands keep it (`session_marker()`), and `child_env()` strips it from every host command.
    # `tell`, the person's write, refuses while it is set. Like `AUTOPILOT_RUN_ENV`, a guard against
    # an agent running `tell` by accident, not a boundary against one that unsets it on purpose.
    AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
    # The ledger's third row (378 R2): the person's write of `decisions.md` through `tell`, from the

### Call 13

Command:
    cat plugins/factory/prompts/mend.md; grep -n '"mend"' plugins/factory/scripts/factory.py | head; grep -n "def test_a_changes_verdict_with_nothing_to_change_stops_the_run" -A40 tests/test_factory_loop.py
Exit: 0
Output:
    1617-        assert got["round"] == out["round"] and got["limit"] == out["limit"]
    1618-        assert got["reviewers"] == out["reviewers"]
    1619-        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", got["since"])
    1620-    assert got["step"] == "stop" and _stopped(root).is_file(), "stopped.md does as it did"
    1621-
    1622-
    1623-@pytest.mark.portable
    1624-def test_record_writes_the_runs_depth(tmp_path, capsys) -> None:
    1625-    """175 R6: every reading names its depth in `runs/step.md` as `DEPTH:`, read back as `depth`;
    1626-    a record without the line reads as None."""
    1627-    root = _change(tmp_path)
    1628-    _build_report(root, 1)
    1629-    _, out = _record(root, capsys, _head(root))
    1630-    assert out["depth"] in ("full", "light")
    1631-    text = _step(root).read_text(encoding="utf-8")
    1632-    assert f"DEPTH: {out['depth']}" in text.splitlines()
    1633-    assert _fields(root)["depth"] == out["depth"]
    1634-    assert factory.read_step("STEP: build\nROUND: 1\n")["depth"] is None
    1635-    assert "DEPTH" not in factory.step_text({"next": "build", "round": 1}, "2026-11-19T10:00:00Z")
    1636-

### Call 14

Command:
    grep -n "def test.*mend\|def test.*reask\|def _claude_stub\|def _fake_claude\|monkeypatch.setattr(factory, \"_claude\"" tests/*.py | head -60; grep -n "PROMPT_PARTS\|\"mend\": (" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    tests/test_factory_decisions.py:2323:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_decisions.py:2380:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_docs.py:428:def test_the_build_skill_names_the_amend_step() -> None:
    tests/test_factory_edits.py:28:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_loop.py:351:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: calls.append(argv))
    tests/test_factory_loop.py:1927:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None, []))
    tests/test_factory_loop.py:2217:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None, []))
    tests/test_factory_loop.py:2234:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None, []))
    tests/test_factory_loop.py:2363:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_loop.py:2467:    monkeypatch.setattr(factory, "_claude", builder)
    tests/test_factory_loop.py:2571:def test_only_the_persons_answer_amends_the_spec(tmp_path, ledger, amends) -> None:
    tests/test_factory_loop.py:2581:def test_a_decided_amendment_names_the_amend_step(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2607:def test_amend_adds_one_numbered_requirement_and_nothing_else(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2635:def test_amend_rerun_adds_nothing(tmp_path, capsys) -> None:
    7319:    "mend": (
    7422:PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
    7468:    "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),
    7491:    (`PROMPT_PARTS`). Read on every call, never cached, from the plugin alone (`PROMPTS_DIR`);
    7494:    declared = PROMPT_PARTS[name]
    7548:    if values.keys() != PROMPT_PARTS[name][key]:

### Call 15

Command:
    sed -n 7422,7470p plugins/factory/scripts/factory.py; sed -n 1,80p tests/test_factory_agent.py; sed -n 530,700p tests/test_factory_agent.py; sed -n 1440,1600p tests/test_factory_agent.py; sed -n 1890,2030p tests/test_factory_agent.py
Exit: 0
Output:
                      "upgraded": "decision answer round rel", "autopilot": "policy"},
            "fix": {"main": "round rel"},
            "review": {"main": "round", "upgraded": "decision", "reworked": "reworked kept settled",
                       "directed": "directions",
                       "raise-again": "", "handed": "handed", "earlier": "before nits",
                       "answered": "round before answers delta settled",
                       "versions": "mismatches"},
            "arbitrate": {"main": "round", "counts": "untouched repeats settled",
                          "directed": "directions"},
            "rework": {"main": "round rel verified", "handed": "", "docs": "paths"},
            "approve": {"main": "", "upgraded": "round decision", "stuck": "round before stuck",
                        "untestable": "untestable", "person": "person", "next-step": "reconsider",
                        "exhausted": "",
                        "undone": "", "irreversible": "base touched", "autopilot": "policy",
                        "directed": "directions"},
            "decided": {"main": "decided answer", "version": "decided version",
                        "reviews": "round rel", "again": "decided answer"},
            "mend": {"evidence": "problems", "verdict": "", "no-verdict": "", "decision": "",
    ...
    </persisted-output>

### Call 16

Command:
    f=<home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-419-a-reviewer-that-could-not-run-is-asked-again/f46b2ac0-fba6-42b0-964f-464eecd6dbbb/tool-results/brfm8102e.txt; sed -n 30,200p $f
Exit: 0
Output:
    def test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver(
        tmp_path, capsys, claude, monkeypatch
    ) -> None:
        """109 R10, 140 R7: a decision.md whose DECISION: lines disagree, none of them first, is a
        stop the run mends once, resuming the approver's own session and writing its whole new reply
        over the old."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _round(root, 1)
        decision = folder / "decision.md"
        decision.write_text("So:\n\nDECISION: ESCALATE\nDECISION: READY\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
        (folder / "runs").mkdir()
        (folder / "runs" / "approver.sessions").write_text("s-a\n", encoding="utf-8")
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "DECISION: READY\n\nFine.")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "approver", None)
        assert code == 0 and out["to"] == f".sdlc/work/{NAME}/decision.md", out
        argv = claude()[-1]["argv"]
        assert argv[-2:] == ["--resume", "s-a"] and "sdlc-factory:approver" in argv

### Call 17

Command:
    sed -n 600,680p tests/test_factory_agent.py; sed -n 1420,1500p tests/test_factory_agent.py; sed -n 1895,1980p tests/test_factory_agent.py
Exit: 0
Output:
        assert not set(factory.MEND_CAUSE_NAMES) & set(mended.read_text(encoding="utf-8").split())


    def _run_headers(record: Path) -> list[list[str]]:
        """Each `## Run`'s header lines in `record`, up to its first call or its end."""
        runs: list[list[str]] = []
        for line in record.read_text(encoding="utf-8").splitlines():
            if line.startswith("## Run "):
                runs.append([])
            elif runs and line.startswith(("### Call", "The session ran no command.")):
                runs[-1].append("|")
            elif runs and line and "|" not in runs[-1]:
                runs[-1].append(line)
        return [[h for h in run if h != "|"] for run in runs]


    @pytest.mark.portable
    def test_a_mending_session_records_what_it_replaced(tmp_path, capsys, monkeypatch) -> None:
        """337 R6: a mend or reask that writes over a reply holding `## Evidence` adds `Replaced:
        <digest>` after `Task:` in its run's header, the digest of that earlier reply's citations,

### Call 18

Command:
    sed -n 1835,1900p tests/test_factory_agent.py; grep -n "def claude\b\|def claude(" -A30 tests/conftest.py tests/factory_helpers.py | head -80
Exit: 0
Output:
            )
            return "approver", factory.run_state.unreasoned(folder, [], "ESCALATE")
        assert cause == "arbiter-answers", cause
        path = folder / "reviews" / "round-1" / "verified.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("- **KEPT:** code: C1: code fix 1\n", encoding="utf-8", newline="\n")
    tests/conftest.py:430:def claude(tmp_path: Path, monkeypatch):
    tests/conftest.py-431-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    tests/conftest.py-432-    bin_dir = tmp_path / "claude-bin"
    tests/conftest.py-433-    bin_dir.mkdir()
    tests/conftest.py-434-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    tests/conftest.py-435-    (bin_dir / "claude").chmod(0o755)
    tests/conftest.py-436-    log = tmp_path / "claude.jsonl"
    tests/conftest.py-437-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    tests/conftest.py-438-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    tests/conftest.py-439-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    tests/conftest.py-440-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    tests/conftest.py-441-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    tests/conftest.py-442-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    tests/conftest.py-443-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 19

Command:
    grep -n "land-mend\|land_mend\|\"land-reask\"" tests/*.py | head -30
Exit: 0
Output:
    tests/test_land.py:4278:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    tests/test_land.py:4284:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    tests/test_land.py:4306:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    tests/test_land.py:4312:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    tests/test_land.py:4332:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "arbiter", None)
    tests/test_land.py:4354:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    tests/test_land.py:4363:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    tests/test_land.py:4368:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    tests/test_land.py:4380:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    tests/test_land.py:4385:    """109 R14, 147: the landing's loop runs `land-mend` for each role `land-verdicts` names."""
    tests/test_land.py:4387:        ("agent", "{change}", "--task", "land-mend", "--role", "{role}"),
    tests/test_land.py:6157:    monkeypatch.setattr(L, "land_mended", lambda folder, n: {"behaviour"})
    tests/test_prompts.py:321:    return c.land("land-reask", role)
    tests/test_prompts.py:370:def _land_mend(c: Case, role: str) -> str:
    tests/test_prompts.py:375:    return c.land("land-mend", role)
    tests/test_prompts.py:510:    "land-mend-arbiter": lambda c: _land_mend(c, "arbiter"),
    tests/test_prompts.py:511:    "land-mend-verdict": lambda c: _land_mend(c, "code"),
    tests/test_prompts.py:512:    "land-mend-evidence": lambda c: _land_mend(c, "behaviour"),
    tests/test_prompts.py:697:def test_land_mend_is_refused_on_either_of_its_files(tmp_path, monkeypatch, name) -> None:
    tests/test_prompts.py:698:    """Nit 2026-11-19-8: `land-mend` sends parts of two files, `mend.md` and `land-review.md`, and

### Call 20

Command:
    sed -n 4150,4245p tests/test_land.py; grep -n "test_prompts\|PROMPT_CASES\|def test_every_prompt" tests/test_prompts.py | head; sed -n 490,530p tests/test_prompts.py
Exit: 0
Output:
        "land-mend-verdict": lambda c: _land_mend(c, "code"),
        "land-mend-evidence": lambda c: _land_mend(c, "behaviour"),
        # 216 R20: under autopilot alone, the spec-writer, builder and approver are asked for the
        # contracts they'd break or relax; and autopilot's own two agents, the planner and the
        # intent-writer, each told its brief.
        "spec-autopilot": lambda c: _autopilot(c, "spec", _state(next="spec"), "spec-writer"),
        "build-autopilot": lambda c: _autopilot(c, "build", _state(), "builder"),
        "approve-autopilot": lambda c: _autopilot(
            c, "approve", _reviewed(2, next="approve"), "approver"
        ),  # fmt: skip
        "autopilot-wave": lambda c: factory.autopilot_prompt("wave", BRIEF + "wave.md", None, "x"),
        "autopilot-intent": lambda c: factory.autopilot_prompt(
            "intent", BRIEF + "intent-2026-11-21-3.md", "2026-11-21-3", ".sdlc/templates/intent.md"
        ),
    }


    def _marked(text: str, root: Path) -> str:
        """`text` with what varies by run marked: the script's own path, then the temp root."""
        script = factory.FACTORY_SCRIPT.as_posix()

### Call 21

Command:
    sed -n 530,640p tests/test_prompts.py; sed -n 330,380p tests/test_prompts.py; ls tests/fixtures | grep -i prompt
Exit: 0
Output:
    def _land_checks(c: Case) -> str:
        approved = [{"name": "Its file", "command": "test -f src/a.py"}]
        edited = {"name": "Says it", "command": "grep -q 'keep' src/a.py"}
        cleared = {"step": "checks", "why": "", "approved": approved, "current": [*approved, edited],
                   "changed": [edited], "removed": []}  # fmt: skip
        c.mp.setattr(factory.landing, "checks_clearance", lambda root, folder, mine: cleared)
        return c.land("land-checks", "approver")


    def _land_mend(c: Case, role: str) -> str:
        c.preamble = role == "code"
        problems = ["reviews/land-1/verified.md: C1 answered twice", "reviews/round-1/verified.md: x",
                    "reviews/land-1/behaviour.md: `npm test` has no `exit:` line"]  # fmt: skip
        c.verdict = {"next": "mend", "mend": [role], "problems": problems}
        return c.land("land-mend", role)


    DIRECTIONS = (
        "# Decisions\n\n- [x] R1 (person, direction): keep the screen in this change, in mock mode\n"
        "- [x] R2 (person, direction): name the flag `mock`\n"

### Call 22

Command:
    grep -n "^class Case" -A80 tests/test_prompts.py | head -120; grep -n "def _mend\b\|def _mend(\|def _mend_unanswered\|def _reask(" -A16 tests/test_prompts.py
Exit: 0
Output:
    303-    return c.task(state, "mend", role)
    304-
    305-
    306:def _reask(c: Case, role: str) -> str:
    307-    """264 R5: a role whose reply still won't read after its mend, asked afresh: its own task's
    308-    prompt for the round, then what the script found, as its mend words it."""
    309-    problems = ["build/round-1.md: no evidence",
    310-                "reviews/round-1/behaviour.md: `npm test` has no `exit:` line"]  # fmt: skip
    311-    c.preamble = role == "code"
    312-    state = _reviewed(1, next="stop", way="reask", reask=[role], problems=problems)
    313-    return c.task(state, "reask", role)
    314-
    315-
    316-def _land_reask(c: Case, role: str) -> str:
    317-    """264 R8: a landing reply still unread after its mend, asked afresh in a fresh session."""
    318-    c.preamble = role == "code"
    319-    problems = ["reviews/land-1/behaviour.md: `npm test` has no `exit:` line"]
    320-    c.verdict = {"next": "reask", "reask": [role], "mend": [], "problems": problems}
    321-    return c.land("land-reask", role)
    322-

### Call 23

Command:
    sed -n 8850,8900p plugins/factory/scripts/factory.py
Exit: 0
Output:
                prompt_part("mend", "arbitrate", problems="; ".join(found)),
                folder / "reviews" / f"round-{reviewed}" / VERIFIED,
                False,
            )
        if verdict_mend(folder, state, role):
            reply = folder / "reviews" / f"round-{reviewed}" / f"{role}.md"
            return verdict_told(reply), reply, False
        if role == "builder":
            where = f"build/round-{state['built']}.md"
            return evidence_mend(state["problems"], where), folder / where, False
        if role in evidence.RUNS_THE_CHANGE:
            where = f"reviews/round-{reviewed}/{role}.md"
            return (
                head + prompt_part("review", "main", round=reviewed) + " "
                + evidence_mend(state["problems"], where),
                folder / where,
                False,
            )  # fmt: skip
        return (
            f"only the builder and {', '.join(evidence.RUNS_THE_CHANGE)} owe evidence; a reviewer, "

### Call 24

Command:
    grep -n "AGENT_HOLD\b\|AGENT_HOLD\[\|AGENT_HOLD.get\|CLAUDE_CODE_SHELL_PREFIX" plugins/factory/scripts/factory.py | head -30; grep -n "^def vouched\|^def _vouch\|^def command_slots" plugins/factory/scripts/factory.py
Exit: 0
Output:
    7872:AGENT_HOLD: dict = {"weight": 0}
    7875:# `factory.py agent` starts is given `CLAUDE_CODE_SHELL_PREFIX` (D7), naming a wrapper of its own
    7900:# Each session's wrapper, the executable `CLAUDE_CODE_SHELL_PREFIX` names, removed with its log.
    7908:SHELL_PREFIX_ENV = "CLAUDE_CODE_SHELL_PREFIX"
    8082:    `CLAUDE_CODE_SHELL_PREFIX` in their `env`, which would replace the factory's own prefix (374
    8097:    `CLAUDE_CODE_SHELL_PREFIX` of the host's own already set, in this process's environment or in
    8130:    """The wrapper a per-command session's `CLAUDE_CODE_SHELL_PREFIX` names (R3): a `sh` script
    8285:    for nothing (R2), but still writes its use row, at weight 0, and `AGENT_HOLD` holds the plan
    8288:    weight in `AGENT_HOLD` for the block."""
    8295:        AGENT_HOLD.update(weight=0 if plan is not None else weight, commands=plan, note=None)
    8299:            AGENT_HOLD.clear()
    8300:            AGENT_HOLD["weight"] = 0
    9391:                    if AGENT_HOLD.get("commands") is not None
    9455:        note = AGENT_HOLD.get("note")
    9630:            note = AGENT_HOLD.get("note")
    11120:        note = AGENT_HOLD.get("note")
    4509:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    4538:def vouched(root: Path, folder: Path, path: Path) -> bool:
    4549:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    8094:def command_slots(root: Path, change: str, level: str, record: Path | None) -> dict | None:

### Call 25

Command:
    sed -n 7795,7870p plugins/factory/scripts/factory.py; grep -n "def _claude_env\|def child_env" plugins/factory/scripts/factory.py; grep -n "agent_hold\|command_slots" tests/*.py | head -20
Exit: 0
Output:
    tests/conftest.py:132:def no_command_slots(monkeypatch) -> None:
    tests/test_machine.py:882:    with factory.agent_hold(root, factory.machine_of(4), NAME, "ui-agent"):
    tests/test_machine.py:1005:        with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME, kind):
    tests/test_machine.py:2029:def test_command_slots_fall_back_to_the_whole_session_hold(
    tests/test_machine.py:2072:def test_command_slots_are_on_at_their_version_and_modes(
    tests/test_machine.py:2124:    assert factory.command_slots(linked, NAME, "normal", None) is not None
    tests/test_machine.py:2127:    assert factory.command_slots(linked, NAME, "normal", None) is None
    tests/test_machine.py:2130:    assert factory.command_slots(linked, NAME, "normal", None) is None
    tests/test_machine.py:2144:    """The plan `command_slots()` gives a session with `permissions` in the project's settings,
    tests/test_machine.py:2149:    return factory.command_slots(root, NAME, "normal", None)
    tests/test_machine.py:2202:    assert (factory.command_slots(root, NAME, "normal", None) is not None) is on
    tests/test_machine.py:2247:    assert factory.command_slots(root, NAME, "normal", None) is not None
    tests/test_machine.py:2256:    assert factory.command_slots(root, NAME, "normal", None) is None
    tests/test_machine.py:2259:def test_a_marker_for_another_version_leaves_command_slots_on(
    tests/test_machine.py:2302:    assert factory.command_slots(root, NAME, "normal", None) is None
    tests/test_machine.py:2305:def test_a_session_with_command_slots_waits_for_nothing(
    tests/test_machine.py:2359:    with factory.agent_hold(root, machine, NAME, "agent", level, record=folder):
    tests/test_machine.py:2400:    with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
    tests/test_machine.py:2415:    with factory.agent_hold(root, machine, NAME):
    tests/test_machine.py:2447:    with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):

### Call 26

Command:
    sed -n 125,145p tests/conftest.py; sed -n 2305,2370p tests/test_machine.py; grep -n "def test.*command_run\|cmd_command_run" tests/test_machine.py | head
Exit: 0
Output:
        calls = _real_session(monkeypatch, during=during)
        machine = factory.load_config(root)[0]["machine"]
        argv = ["claude", "-p", "x", "--session-id", "s-9"]
        with factory.agent_hold(root, machine, NAME, "agent", level, record=folder):
            factory._claude(list(argv), root)
        [call] = calls
        assert call["argv"][: len(argv)] == argv and factory.MACHINE_HELD not in call["env"]
        assert call["argv"][len(argv)] == "--settings" and len(call["argv"]) == len(argv) + 2
        prefix, text, executable = call["during"]
        assert prefix.parent == _common(root) and executable
        assert factory.COMMAND_PREFIX_RE.match(prefix.name)
        first, line = text.splitlines()
        assert first == "#!/bin/sh"
        words = shlex.split(line)
        assert words[0] == "exec" and words[-2:] == ["--", "$@"]
    1568:    return factory.cmd_command_run(
    1603:def test_a_command_run_passes_its_exit_through(tmp_path, monkeypatch, code) -> None:
    1627:def test_a_command_runs_where_it_is_started(tmp_path, monkeypatch) -> None:
    1686:    assert factory.cmd_command_run(root, NAME, "normal", folder, hook, log) == 4
    1699:    assert factory.cmd_command_run(root, NAME, "normal", folder, script, log) == 0

### Call 27

Command:
    grep -n "^def _pool\|^def slots_on\|^def _seen_in_session\|^def _hold_slots" -A25 tests/test_machine.py tests/conftest.py | head -120; sed -n 1555,1605p tests/test_machine.py; grep -n "stayed short for" tests/*.py | head
Exit: 0
Output:
            NAME, "agent", "command", 1
        ), held  # fmt: skip
        assert _holds(root) == [] and len(log.read_text(encoding="utf-8").splitlines()) == 1


    def test_a_held_command_keeps_the_agent_session_marker(tmp_path, monkeypatch) -> None:
        """378 R4: `child_env()` strips the agent-session marker, and `command-run` gives it back to
        the agent's own held command, so a `tell` run from an agent's Bash call is refused."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        seen = tmp_path / "seen.txt"
        marker = factory.AGENT_SESSION_ENV
        assert _command_run(root, f'printf %s "${marker}" > {shlex.quote(str(seen))}') == 0
        assert seen.read_text(encoding="utf-8") == "1"


    @pytest.mark.parametrize("code", [0, 3])
    def test_a_command_run_passes_its_exit_through(tmp_path, monkeypatch, code) -> None:
        """R5: `command-run` exits with the command's own exit code."""
        root = _pool(tmp_path, monkeypatch)

### Call 28

Command:
    grep -n "COMMAND_BUSY_EXIT\|didn't run" tests/test_machine.py | head; 
Exit: 0
Output:
    1884:    exits `COMMAND_BUSY_EXIT` with one line on stderr naming the machine's slots; the call is
    1892:    assert code == factory.COMMAND_BUSY_EXIT and not made.exists()
    1904:    assert _command_run(root, "true") == factory.COMMAND_BUSY_EXIT

### Call 29

Command:
    sed -n 1875,1912p tests/test_machine.py
Exit: 0
Output:
        err = capfd.readouterr().err.strip().splitlines()
        assert len(err) == 1 and "the machine's slots" in err[0], err
        assert len(log.read_text(encoding="utf-8").splitlines()) == 1


    def test_a_command_past_a_memory_wait_says_memory(tmp_path, capfd, monkeypatch) -> None:
        """R7: a command whose slot was free but the machine short of memory names the memory."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "COMMAND_WAIT", 0.3)
        monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
        monkeypatch.setattr(factory, "_short_of_memory", lambda: True)
        assert _command_run(root, "true") == factory.COMMAND_BUSY_EXIT
        err = capfd.readouterr().err.strip().splitlines()
        assert len(err) == 1 and "memory" in err[0], err


    def test_a_command_with_no_pool_runs_unlimited(tmp_path, monkeypatch) -> None:
        """R5: outside a git repo there is no pool, and the command runs as it would bare."""
        root = _pool(tmp_path, monkeypatch)
        monkeypatch.setattr(factory, "_slot_dir", lambda root: None)

### Call 30

Command:
    grep -n "class SlotWaitExpired\|class MemoryWaitExpired" -A12 plugins/factory/scripts/factory.py; sed -n 4505,4560p plugins/factory/scripts/factory.py
Exit: 0
Output:
        unreadable file or ledger vouches nothing, and a line that won't parse is skipped."""
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            return False
        return vouched_text(root, folder, path.relative_to(folder).as_posix(), text)


    def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
        """`vouched()` for a record's `text` read from anywhere, a commit included: a ledger line
        names change `folder`, `record` (its POSIX path from the folder) and `text`'s hash."""
        where = _slot_dir(root)
        if where is None:
            return False
        try:
            want = json.loads(_ledger_line(folder.name, record, text))
            lines = (where / RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError, ValueError):
            return False
        for line in lines:

### Call 31

Command:
    sed -n 1,80p tests/test_factory_loop.py | grep -n "import\|from" ; grep -n "^def _review\b\|^def _review(" -A15 tests/factory_helpers.py; grep -n "^def _round(" -A30 tests/factory_helpers.py
Exit: 0
Output:
    188-
    189-
    190-def _main_moves(root: Path, *names: str) -> None:
    191-    """A commit on `main` for each name, adding that file, then back on the change's branch."""
    192-    _git(root, "checkout", "-q", "main")
    193-    for name in names:
    194-        (root / name).write_text(f"{name}\n", encoding="utf-8")
    195-        _git(root, "add", name)
    196-        _git(root, "commit", "-q", "-m", f"main adds {name}")
    197-    _git(root, "checkout", "-q", NAME)
    198-
    199-
    200-# ---------------------------------------------------------------- verdicts and the loop
    201-
    202-
    203-def _verdicts(root, capsys, head=None) -> dict:
    204-    return _run(capsys, factory.cmd_verdicts, root, "008", head)[1]
    205-
    206-
    207-# ---------------------------------------------------------------- the stop record (085)

### Call 32

Command:
    uv run --group dev pytest tests/test_factory_loop.py::test_a_changes_verdict_with_nothing_to_change_stops_the_run -q 2>&1 | tail -5
Exit: 0
Output:
    tests/test_factory_loop.py:1603: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_a_changes_verdict_with_nothing_to_change_stops_the_run
    1 failed in 1.40s

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''            at, m = answer
                after = lines[at + 1 :]
                changes = [c.group(1) for c in map(CHANGE_RE.match, after) if c]
                if m.group(1) == "CHANGES" and not changes:
                    # Nothing to verify or rework: a malformed reply, refused like one with no verdict.
                    problems.append(
                        f"reviews/{kind}-{n}/{role}.md says VERDICT: CHANGES but lists no - CHANGE: "
                        "line"
                    )
                    continue
    '''
    new = '''            at, m = answer
                after = lines[at + 1 :]
                changes = [c.group(1) for c in map(CHANGE_RE.match, after) if c]
                if m.group(1) == "CHANGES" and not changes:
                    # Nothing to verify or rework: its reviewer's to give again (419 R1).
                    problems.append(_bare_changes(n, role, kind))
                    continue
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''def preamble(path: Path) -> bool:'''
    new = '''def _bare_changes(n: int, role: str, kind: str = "round") -> str:
        """The problem a round's reply is when its verdict is CHANGES and it lists no change (419)."""
        return f"reviews/{kind}-{n}/{role}.md says VERDICT: CHANGES but {NO_CHANGE_LINE}"


    # The words a bare CHANGES problem holds, its mend's cause marker (`MEND_MARKERS`).
    NO_CHANGE_LINE = "lists no - CHANGE: line"


    def bare_changes(path: Path) -> bool:
        """Whether a reply's verdict `opening()` reads is CHANGES with no `- CHANGE:` line after it
        (419 R1): nothing to arbitrate or rework, which a mend may ask the reviewer to give again."""
        if not path.is_file():
            return False
        lines = path.read_text(encoding="utf-8").splitlines()
        answer = opening(lines, VERDICT_RE)
        if not answer or answer[1].group(1) != "CHANGES":
            return False
        return not any(map(CHANGE_RE.match, lines[answer[0] + 1 :]))


    def unread_problem(n: int, role: str, kind: str, path: Path) -> str:
        """The problem a reply `verdict_unread()` names is, word for word as the round's reading
        says it, so a stop's mendable problem and the round's are one string: a bare CHANGES's
        (`_bare_changes()`), else `_no_verdict()`'s."""
        return _bare_changes(n, role, kind) if bare_changes(path) else _no_verdict(n, role, kind)


    def preamble(path: Path) -> bool:'''
    s = s.replace(old, new, 1)
    old = '''def verdict_unread(path: Path) -> bool:
        """Whether a reviewer's reply has no verdict `opening()` reads and a mend may ask for one:
        verdict lines that disagree (`preamble()`) or none at all (`unanswered()`)."""
        return preamble(path) or unanswered(path, VERDICT_RE)


    def verdict_told(path: Path) -> str:
        """The mend's words for a reply `verdict_unread()` names, saying which the script found."""
        return prompt_part("mend", "verdict" if preamble(path) else "no-verdict")
    '''
    new = '''def verdict_unread(path: Path) -> bool:
        """Whether a reviewer's reply has no verdict the round can use and a mend may ask for one:
        verdict lines that disagree (`preamble()`), none at all (`unanswered()`), or a CHANGES that
        lists no change (`bare_changes()`, 419)."""
        return preamble(path) or unanswered(path, VERDICT_RE) or bare_changes(path)


    def verdict_told(path: Path) -> str:
        """The mend's words for a reply `verdict_unread()` names, saying which the script found."""
        if bare_changes(path):
            return prompt_part("mend", "no-change")
        return prompt_part("mend", "verdict" if preamble(path) else "no-verdict")
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''    "refused", "copied", "hook-refused", "other",
    )  # fmt: skip'''
    new = '''    "refused", "copied", "hook-refused", "change-lines", "unrun", "other",
    )  # fmt: skip'''
    assert old in s
    s = s.replace(old, new)
    old = '''    ("holds no VERDICT", "verdict-lines"), (evidence.EVIDENCE_NO_SECTION, "no-evidence"),'''
    new = '''    ("holds no VERDICT", "verdict-lines"), (NO_CHANGE_LINE, "change-lines"),
        (evidence.EVIDENCE_NO_SECTION, "no-evidence"),'''
    assert old in s
    s = s.replace(old, new)
    old = '''        "mend": {"evidence": "problems", "verdict": "", "no-verdict": "", "decision": "",'''
    new = '''        "mend": {"evidence": "problems", "verdict": "", "no-verdict": "", "no-change": "",
                     "decision": "",'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n '"mend": {"evidence"' -A3 plugins/factory/scripts/factory.py
Exit: 0
Output:
    7478:        "mend": {"evidence": "problems", "verdict": "", "no-verdict": "", "no-change": "",
    7479-                 "decision": "",
    7480-                 "no-decision": "", "confirm": "problems", "reason": "", "arbitrate": "problems"},
    7481-        "reask": {"builder": "rel round"},

### Call 34

Command:
    sed -n 65,76p scripts/factory_records.py
Exit: 0
Output:
    REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
    # The mends `agent` filed: `<role> <round>` for a build's, `<role> land-<n>` for a landing's.
    MENDED = Path("runs") / "mended"
    # Each mend's cause (290): its `MENDED` line, a space, then its causes `,`-joined.
    MEND_CAUSES = Path("runs") / "mend-causes"
    MEND_CAUSE_NAMES = (
        "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
        "verdict-lines", "decision-lines", "uncarried-default", "no-reason", "arbiter-answers",
        "refused", "copied", "hook-refused", "other",
    )  # fmt: skip
    BUILDER_SESSIONS = Path("runs") / "builder.sessions"
    SESSIONS = ".sessions"

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    s = p.read_text()
    old = '''    "refused", "copied", "hook-refused", "other",
    )  # fmt: skip'''
    assert old in s
    s = s.replace(old, '''    "refused", "copied", "hook-refused", "change-lines", "unrun", "other",
    )  # fmt: skip''')
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_factory_loop.py::test_a_changes_verdict_with_nothing_to_change_stops_the_run tests/test_factory_agent.py::test_a_bare_changes_is_mended_then_reasked_then_handed -q 2>&1 | tail -15
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 1.56s

### Call 36

Command:
    sed -i '' 's|factory.unrun_problem("reviews/round-1/code.md", "2 of 2")|factory.unrun_problem("reviews/round-1/code.md", "2 of 2 commands refused for room")|' tests/test_factory_agent.py && grep -n 'unrun_problem(' tests/test_factory_agent.py
Exit: 0
Output:
    1927:        return "code", [factory.unrun_problem("reviews/round-1/code.md", "2 of 2 commands refused for room")]
    [This command modified 1 file you've previously read: tests/test_factory_agent.py. Call Read before editing.]

### Call 37

Command:
    ls tests/ | grep -- '-E$'; grep -n "^def _landing\|^PASSED\|^def _recorded\|^def _replies\|^NO_EXIT" -A14 tests/test_land.py | head -90
Exit: 0
Output:
    4092-    out = _stack(root, tree, capsys)
    4093-    assert (out["state"], out["round"]) == ("stacked", 1), out
    4094-    return root, tree
    4095-
    --
    4097:def _replies(
    4098-    monkeypatch, reply: str, figures: dict | None = None, ran: str | None = None
    4099-) -> list[list[str]]:
    4100-    """A stand-in for `claude -p` that replies `reply`, reporting `figures`, its session's stream
    4101-    the calls `ran` says it ran (`reply`'s own when None, `said_calls()`); the argv of each call,
    4102-    in order."""
    4103-    calls: list[list[str]] = []
    4104-
    4105-    def fake(argv: list[str], cwd: Path):
    4106-        calls.append(argv)
    4107-        return 0, [reply], None, figures, said_calls(reply if ran is None else ran)
    4108-
    4109-    monkeypatch.setattr(factory, "_claude", fake)
    4110-    return calls
    4111-

### Call 38

Command:
    uv run --group dev pytest tests/test_land.py::test_a_landing_bare_changes_is_mended_never_arbitrated -q 2>&1 | grep -E "assert|Error|passed|failed" | head -8
Exit: 0
Output:
            assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    >       assert out["problems"] == [factory._bare_changes(1, "behaviour", "land")], out
    E       AssertionError: {'change': '001-mended', 'round': 1, 'reviews': {'behaviour': {'verdict': 'CHANGES', 'changes': []}}, 'missing': [], ...}
    E       assert ['reviews/lan...n be checked'] == ['reviews/lan...CHANGE: line']
    tests/test_land.py:4244: AssertionError
    1 failed in 1.84s

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''        if role not in reviews:
                problem = factory._no_verdict(n, role, "land")
                problems.append(problem)'''
    new = '''        if role not in reviews:
                problem = factory.unread_problem(n, role, "land", file)
                problems.append(problem)'''
    assert old in s; s = s.replace(old, new)
    old = '''    """The replies in landing round folder `path` of each of `roles` whose verdict reads
        (`opening()`), `{role: {verdict, changes}}`: a role with no file, or none read, is left out."""
        reviews = {}
        for role in roles:
            file = path / f"{role}.md"
            if not file.is_file():
                continue
            lines = file.read_text(encoding="utf-8").splitlines()
            if found := factory.opening(lines, factory.VERDICT_RE):
                at, m = found
                reviews[role] = {
                    "verdict": m.group(1),
                    "changes": [c.group(1) for c in map(factory.CHANGE_RE.match, lines[at + 1 :]) if c],
                }
        return reviews'''
    new = '''    """The replies in landing round folder `path` of each of `roles` whose verdict reads
        (`opening()`), `{role: {verdict, changes}}`: a role with no file, none read, or a CHANGES that
        lists no change (419 R4, `bare_changes()`'s case, a mend's), is left out."""
        reviews = {}
        for role in roles:
            file = path / f"{role}.md"
            if not file.is_file():
                continue
            lines = file.read_text(encoding="utf-8").splitlines()
            if found := factory.opening(lines, factory.VERDICT_RE):
                at, m = found
                changes = [c.group(1) for c in map(factory.CHANGE_RE.match, lines[at + 1 :]) if c]
                if m.group(1) == "CHANGES" and not changes:
                    continue
                reviews[role] = {"verdict": m.group(1), "changes": changes}
        return reviews'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_land.py::test_a_landing_bare_changes_is_mended_never_arbitrated -q 2>&1 | grep -E "assert|Error|passed|failed" | head -8
Exit: 0
Output:
    1 passed in 1.52s

### Call 40

Command:
    sed -n 1,60p tests/factory_helpers.py; grep -n "^def said_calls\|^def _recorded\|^def _run\b\|^def _run(" -A12 tests/factory_helpers.py
Exit: 0
Output:
    141-        return []
    142-    calls: list[dict] = []
    143-    for line in lines[[line.strip() for line in lines].index("## Evidence") + 1 :]:
    144-        if line.lstrip().startswith("$ "):
    145-            calls.append({"command": line.strip()[2:], "exit": 0, "why": None, "output": ""})
    146-        elif calls and (m := factory.evidence.EXIT_RE.match(line)):
    --
    151:def _recorded(reply: Path, text: str | None = None) -> None:
    152-    """A vouched evidence record for the reply at `reply`, in a change's folder, written by
    153-    `write_evidence_record()` from the calls the reply says it ran (`said_calls()`), as `agent`
    154-    writes one from a real session: a reply filed by hand is judged on its record, since 280
    155-    judges no reply without one. A reply that owes no record is left as it is."""
    156-    folder = next(p for p in reply.parents if p.parent.name == "work")
    157-    record = factory.evidence.evidence_record(folder, reply)
    158-    if record is None:
    159-        return
    160-    root = folder.parents[2]
    161-    if record.is_file():
    162-        record.unlink()
    163-    text = reply.read_text(encoding="utf-8") if text is None else text

### Call 41

Command:
    uv run --group dev pytest tests/test_unrun.py -q 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_unrun.py::test_unrun_reply_says_how_many_were_refused_and_needs_a_stream
    FAILED tests/test_unrun.py::test_the_room_line_is_read_by_its_regex[False] - ...
    FAILED tests/test_unrun.py::test_the_room_line_is_read_by_its_regex[True] - A...
    FAILED tests/test_unrun.py::test_holds_takes_an_unrun_reply - AssertionError:...
    15 failed in 0.30s

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''COMMAND_WAIT = 5 * 60
    COMMAND_BUSY_EXIT = 75
    '''
    new = '''COMMAND_WAIT = 5 * 60
    COMMAND_BUSY_EXIT = 75
    # The one line `command-run` prints on stderr past that wait (R7), `what` one of `ROOM_WHAT`, and
    # the regex that reads it back out of a session's stream (419 R6): built from the line itself, so
    # the writer and the reader can't drift. Named apart from parking's `BUSY_RE`, a host's own line.
    ROOM_LINE = "{change}: {what} stayed short for {waited}s, so the command didn't run"
    ROOM_WHAT = ("the machine's slots", "memory")
    ROOM_RE = re.compile(
        "^"
        + re.escape(ROOM_LINE)
        .replace(re.escape("{change}"), r"\\S+")
        .replace(re.escape("{what}"), "(?:" + "|".join(map(re.escape, ROOM_WHAT)) + ")")
        .replace(re.escape("{waited}"), r"[0-9.e+-]+")
        + r"[ \\t\\r]*$",
        re.M,
    )
    '''
    assert old in s; s = s.replace(old, new)
    old = '''    except SlotWaitExpired as e:
            what = "memory" if isinstance(e, MemoryWaitExpired) else "the machine's slots"
            print(f"{change}: {what} stayed short for {e.waited:g}s, so the command didn't run",
                  file=sys.stderr, flush=True)  # fmt: skip
            return COMMAND_BUSY_EXIT'''
    new = '''    except SlotWaitExpired as e:
            what = ROOM_WHAT[1] if isinstance(e, MemoryWaitExpired) else ROOM_WHAT[0]
            print(ROOM_LINE.format(change=change, what=what, waited=f"{e.waited:g}"),
                  file=sys.stderr, flush=True)  # fmt: skip
            return COMMAND_BUSY_EXIT'''
    assert old in s; s = s.replace(old, new)
    old = '''    lines = reply.splitlines()
        if role in REVIEWERS:
            return any(map(VERDICT_RE.match, lines))'''
    new = '''    lines = reply.splitlines()
        if role in REVIEWERS:
            return any(map(VERDICT_RE.match, lines)) or unrun_said(reply)'''
    assert old in s; s = s.replace(old, new)
    old = '''def purpose_of(
        task: str, role: str, rnd: int | None, first: int, land: int | None, earlier: list[dict]
    ) -> str:'''
    new = '''# A reviewer's first line saying what couldn't run for the machine's room (419 R15): no verdict,
    # and believed only beside a refusal its session's stream shows (`unrun_reply()`).
    UNRUN_RE = re.compile(r"^\\s*UNRUN:")


    def unrun_said(reply: str) -> bool:
        """Whether a reply's first line that isn't blank opens `UNRUN:` (419 R13)."""
        first = next((line for line in reply.splitlines() if line.strip()), "")
        return bool(UNRUN_RE.match(first))


    def _refused_for_room(call: dict) -> bool:
        """Whether a shell call exited `COMMAND_BUSY_EXIT` with `command-run`'s line (`ROOM_RE`):
        refused for the machine's slots or memory, never run. A 75 of the command's own isn't."""
        return call.get("exit") == COMMAND_BUSY_EXIT and bool(ROOM_RE.search(call.get("output") or ""))


    def unrun_reply(calls: list[dict] | None, reply: str) -> str | None:
        """Why a reviewer's session couldn't run its commands, `<k> of <n> commands refused for room`,
        or None (419 R5): read from the calls its own stream shows (`evidence.session_calls()`), never
        the reply's claims alone. Unrun when the session started a call and every started call was
        refused for room (`_refused_for_room()`), or when one was and the reply opens `UNRUN:`
        (`unrun_said()`). A call the harness refused before it ran (`evidence._refused()`) never
        started; no stream (None), no call, or a 75 without the line is never unrun. Pure."""
        if not calls:
            return None
        started = [c for c in calls if not evidence._refused(c)]
        refused = [c for c in started if _refused_for_room(c)]
        if not refused or (len(refused) < len(started) and not unrun_said(reply)):
            return None
        return f"{len(refused)} of {len(started)} commands refused for room"


    def purpose_of(
        task: str, role: str, rnd: int | None, first: int, land: int | None, earlier: list[dict]
    ) -> str:'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_unrun.py -q 2>&1 | tail -5
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 0.36s

### Call 43

Command:
    grep -n 'cmd_agent, root, "008", "review"' tests/*.py | head -5
Exit: 0
Output:
    tests/test_factory_agent.py:362:    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    tests/test_factory_agent.py:372:    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    tests/test_factory_agent.py:383:    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    tests/test_factory_agent.py:1199:        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    tests/test_factory_agent.py:1222:    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)

### Call 44

Command:
    sed -n 350,390p tests/test_factory_agent.py
Exit: 0
Output:
        changed = "VERDICT: CHANGES\n- CHANGE: src/drafts.py:3: the check I waited on failed"
        monkeypatch.setenv("FAKE_CLAUDE_REPLIES", json.dumps([verdict, changed, "Done."]))
        (folder / "reviews" / "round-1" / "code.md").unlink()
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 0, out
        assert (
            (folder / "reviews" / "round-1" / "code.md")
            .read_text(encoding="utf-8")
            .startswith("VERDICT: CHANGES")
        )

        # No reply holds a verdict: the last is filed, and a stop the reviewer is mended for (301).
        monkeypatch.setenv("FAKE_CLAUDE_REPLIES", json.dumps(["Reading the diff.", "I ran out."]))
        (folder / "reviews" / "round-1" / "code.md").unlink()
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 0, out
        filed = (folder / "reviews" / "round-1" / "code.md").read_text(encoding="utf-8")
        assert filed == "I ran out.\n"
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["code"]), out

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_unrun.py")
    s = p.read_text()
    s = s.replace('''from factory_helpers import (
        NAME,
        _change,
        _round,
        _run,
        _verdicts,
        factory,
    )''', '''from factory_helpers import (
        FULL,
        NAME,
        _build_report,
        _change,
        _run,
        _verdicts,
        factory,
    )''')
    s += '''

    # ---------------------------------------------------------------- R7-R10: the note and the round


    def _session(monkeypatch, reply: str, *results: tuple[str, str, bool | None]) -> list[list[str]]:
        """A stand-in `_claude()` replying `reply`, its stream's calls `results`; each argv, in order."""
        seen: list[list[str]] = []
        calls = _calls(*results)

        def run(argv, cwd):
            seen.append(argv)
            return 0, [reply], None, None, calls

        monkeypatch.setattr(factory, "_claude", run)
        return seen


    def _unrun_note(root):
        return root / FOLDER / factory.UNRUN


    def _review_all(root, capsys, monkeypatch, reply: str, *results) -> None:
        for role in FULL:
            _session(monkeypatch, reply, *results)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
            assert code == 0, out


    PASS = "VERDICT: PASS\\n\\nEvery requirement has its code.\\n\\n## Evidence\\n\\n$ git diff\\n"


    def test_an_unrun_pass_is_never_counted(tmp_path, capsys, monkeypatch) -> None:
        """419 R7, R8: each reviewer whose every command was refused for room gets a vouched line in
        `runs/unrun`, and its PASS is never counted: the round stops with a `mend` for each, its
        problem naming the reply and the machine's room. A mend whose session ran its commands drops
        its line, and its verdict reads."""
        root = _change(tmp_path)
        folder = root / FOLDER
        _build_report(root, 1)
        _review_all(root, capsys, monkeypatch, PASS, REFUSED, STARVED)
        note = _unrun_note(root)
        lines = note.read_text(encoding="utf-8").splitlines()
        assert lines == [
            f"reviews/round-1/{role}.md: 2 of 2 commands refused for room" for role in FULL
        ], lines
        assert factory.vouched(root, folder, note), "vouched before it was written"
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "mend"), out
        assert sorted(out["mend"]) == sorted(FULL), out
        assert all(factory.UNRUN_MARK in p for p in out["problems"]), out["problems"]
        assert {p.split(":", 1)[0] for p in out["problems"]} == {
            f"reviews/round-1/{role}.md" for role in FULL
        }
        assert out["rounds"][0]["reviews"] == {} and not out["rounds"][0]["complete"]
        # The mend's session ran its commands: its line goes, the rest stay, still vouched.
        _session(monkeypatch, PASS, RAN)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
        assert code == 0, out
        lines = note.read_text(encoding="utf-8").splitlines()
        assert "reviews/round-1/code.md" not in "".join(lines) and len(lines) == 3, lines
        assert factory.vouched(root, folder, note)
        out = _verdicts(root, capsys)
        assert "code" in out["rounds"][0]["reviews"] and "code" not in out["mend"], out


    def test_an_unvouched_unrun_note_is_a_stop(tmp_path, capsys, monkeypatch) -> None:
        """419 R9: a `runs/unrun` the records ledger doesn't vouch for (a line deleted by hand) is a
        stop naming the file, never read as nothing."""
        root = _change(tmp_path)
        _build_report(root, 1)
        _review_all(root, capsys, monkeypatch, PASS, REFUSED)
        _review_all(root, capsys, monkeypatch, PASS, RAN)
        note = _unrun_note(root)
        assert note.read_text(encoding="utf-8") == "" and factory.vouched(root, root / FOLDER, note)
        assert _verdicts(root, capsys)["next"] == "approve"
        note.write_text("", encoding="utf-8")
        note.write_text("\\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "rerun"), out
        assert factory.UNRUN_FORGED in out["problems"], out


    def test_a_reviewer_that_ran_one_command_reads_as_today(tmp_path, capsys, monkeypatch) -> None:
        """419 R10: a session with one call refused for room and one that ran, its reply a PASS with
        no `UNRUN:` line, is counted as PASS, and leaves no line in `runs/unrun`."""
        root = _change(tmp_path)
        _build_report(root, 1)
        _review_all(root, capsys, monkeypatch, PASS, RAN, REFUSED)
        note = _unrun_note(root)
        assert not note.exists() or note.read_text(encoding="utf-8") == ""
        assert _verdicts(root, capsys)["next"] == "approve"


    def test_an_unrun_line_without_a_refusal_is_no_verdict(tmp_path, capsys, monkeypatch) -> None:
        """419 R13: a reply opening `UNRUN:` whose session the stream doesn't show refused is filed,
        and read as a reply with no verdict: today's `no-verdict` mend."""
        root = _change(tmp_path)
        folder = root / FOLDER
        _build_report(root, 1)
        _review_all(root, capsys, monkeypatch, PASS, RAN)
        said = "UNRUN: uv run pytest -q\\n\\nThe tests wouldn't start."
        _session(monkeypatch, said, RAN)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 0, out
        reply = folder / "reviews" / "round-1" / "code.md"
        assert reply.read_text(encoding="utf-8").startswith("UNRUN:")
        out = _verdicts(root, capsys)
        assert (out["way"], out["mend"]) == ("mend", ["code"]), out
        assert out["problems"] == [factory._no_verdict(1, "code")], out
        seen = _session(monkeypatch, PASS, RAN)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
        assert code == 0, out
        assert seen[0][seen[0].index("-p") + 1] == factory.prompt_part("mend", "no-verdict")
    '''
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_unrun.py -q 2>&1 | tail -6
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_unrun.py::test_an_unrun_pass_is_never_counted - AttributeEr...
    FAILED tests/test_unrun.py::test_an_unvouched_unrun_note_is_a_stop - Assertio...
    FAILED tests/test_unrun.py::test_a_reviewer_that_ran_one_command_reads_as_today
    FAILED tests/test_unrun.py::test_an_unrun_line_without_a_refusal_is_no_verdict
    4 failed, 15 passed in 2.20s

### Call 46

Command:
    uv run --group dev pytest tests/test_unrun.py -q -k "ran_one or without_a_refusal" 2>&1 | grep -E "^E " | head -10
Exit: 0
Output:
    E       AttributeError: module 'factory_under_test' has no attribute 'UNRUN'
    E       AssertionError: {'refusals': ["verdicts says 'approve', not 'review'"]}
    E       assert 1 == 0

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_unrun.py")
    s = p.read_text()
    old = '''def _review_all(root, capsys, monkeypatch, reply: str, *results) -> None:
        for role in FULL:'''
    new = '''def _review_all(root, capsys, monkeypatch, reply: str, *results, roles=FULL) -> None:
        for role in roles:'''
    assert old in s; s = s.replace(old, new)
    old = '''    _review_all(root, capsys, monkeypatch, PASS, REFUSED)
        _review_all(root, capsys, monkeypatch, PASS, RAN)
        note = _unrun_note(root)
        assert note.read_text(encoding="utf-8") == "" and factory.vouched(root, root / FOLDER, note)
        assert _verdicts(root, capsys)["next"] == "approve"
        note.write_text("", encoding="utf-8")
        note.write_text("\\n", encoding="utf-8")
        out = _verdicts(root, capsys)'''
    new = '''    _review_all(root, capsys, monkeypatch, PASS, REFUSED)
        note = _unrun_note(root)
        assert factory.vouched(root, root / FOLDER, note)
        note.write_text("", encoding="utf-8")
        out = _verdicts(root, capsys)'''
    assert old in s; s = s.replace(old, new)
    old = '''    _review_all(root, capsys, monkeypatch, PASS, RAN)
        said = '''
    new = '''    _review_all(root, capsys, monkeypatch, PASS, RAN, roles=FULL[1:])
        said = '''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 48

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()

    # read_rounds gains unrun
    old = '''def read_rounds(
        folder: Path, reviewers: list[str], kind: str = "round"
    ) -> tuple[list[dict], list[str]]:
        """Every `reviews/round-<N>/`, in order (the landing's `reviews/land-<n>/` with `kind`
        `land`): each reviewer's verdict, the changes it asks for, the pre-existing problems it found
        and its nits, the arbiter's answer when there is one, and whether the round is complete for
        `reviewers`, the ones the run's depth expects. A file with no verdict `opening()` reads is a
        problem, never a guess."""'''
    new = '''def read_rounds(
        folder: Path, reviewers: list[str], kind: str = "round", unrun: dict[str, str] | None = None
    ) -> tuple[list[dict], list[str]]:
        """Every `reviews/round-<N>/`, in order (the landing's `reviews/land-<n>/` with `kind`
        `land`): each reviewer's verdict, the changes it asks for, the pre-existing problems it found
        and its nits, the arbiter's answer when there is one, and whether the round is complete for
        `reviewers`, the ones the run's depth expects. A file with no verdict `opening()` reads is a
        problem, never a guess; so is a reply `unrun` lists (`{reply path from the folder: why}`,
        `unrun_replies()`, 419 R8), whose session ran nothing its verdict could rest on: left out,
        never counted."""
        unrun = unrun or {}'''
    assert old in s; s = s.replace(old, new)
    old = '''            file = path / f"{role}.md"
                if not file.is_file():
                    continue
                lines = file.read_text(encoding="utf-8").splitlines()
                answer = opening(lines, VERDICT_RE)
                if not answer:
                    problems.append(_no_verdict(n, role, kind))
                    continue'''
    new = '''            file = path / f"{role}.md"
                if not file.is_file():
                    continue
                rel = f"reviews/{kind}-{n}/{role}.md"
                if rel in unrun:
                    problems.append(unrun_problem(rel, unrun[rel]))
                    continue
                lines = file.read_text(encoding="utf-8").splitlines()
                answer = opening(lines, VERDICT_RE)
                if not answer:
                    problems.append(_no_verdict(n, role, kind))
                    continue'''
    assert old in s; s = s.replace(old, new)

    # _rounds_at_depth
    old = '''    rounds, problems = read_rounds(folder, cfg["reviewers"])
        restarts, wrong = read_restarts(folder)'''
    new = '''    unrun, forged = unrun_replies(root, folder)
        rounds, problems = read_rounds(folder, cfg["reviewers"], unrun=unrun)
        problems += [forged] if forged else []
        restarts, wrong = read_restarts(folder)'''
    assert old in s; s = s.replace(old, new)
    old = '''    run["restart"], run["upgrade"] = restart, upgrade
        return rounds, problems, run'''
    new = '''    run["restart"], run["upgrade"] = restart, upgrade
        run["unrun"] = unrun
        return rounds, problems, run'''
    assert old in s; s = s.replace(old, new)
    old = '''    newer of the two; and the docs round's reading (`docs_round`, or None, 271), a round complete
        once its docs reviewer replied and never beyond `[light]`."""'''
    new = '''    newer of the two; and the docs round's reading (`docs_round`, or None, 271), a round complete
        once its docs reviewer replied and never beyond `[light]`; and the replies `runs/unrun` lists
        (`unrun`, 419), each left out of its round, an unvouched note a problem (`UNRUN_FORGED`)."""'''
    assert old in s; s = s.replace(old, new)

    # the unrun record helpers, after unread_problem
    old = '''def preamble(path: Path) -> bool:'''
    new = '''# The note of each reviewer reply whose session couldn't run its commands for the machine's room
    # (419 R7): `<reply path from the folder>: <k> of <n> commands refused for room` a line, written by
    # `agent` alone from the session's stream (`unrun_reply()`, `_note_unrun()`), vouched in the
    # records ledger, and read by `verdicts` and `land-verdicts` (`unrun_replies()`).
    UNRUN = Path("runs") / "unrun"
    # Why every reply stops when `UNRUN` is there and the records ledger doesn't vouch for it (R9).
    UNRUN_FORGED = f"{UNRUN.as_posix()} isn't a record the script wrote: remove it, then rerun"
    # The words an unrun reply's problem holds, its mend's cause marker (`MEND_MARKERS`) and the sign
    # a mend or reask reads to tell it the `unrun` part (`unrun_told()`).
    UNRUN_MARK = "its commands were refused for the machine's room, so its verdict isn't read"


    def unrun_problem(rel: str, why: str) -> str:
        """The problem a reply `runs/unrun` lists is (419 R8): its path, why, and `UNRUN_MARK`."""
        return f"{rel}: {why}: {UNRUN_MARK}"


    def unrun_told(problems: list[str], where: str) -> bool:
        """Whether `problems` name the reply at `where` (its path from the folder) unrun (419 R11)."""
        return any(p.startswith(f"{where}: ") and UNRUN_MARK in p for p in problems)


    def unrun_replies(root: Path, folder: Path) -> tuple[dict[str, str], str | None]:
        """The replies `UNRUN` lists, `{reply path from the folder: why}`, and `UNRUN_FORGED` when the
        note is there and the records ledger doesn't vouch for it (419 R9), so a line deleted by hand
        never lets a reply's verdict count; else None. No note, no reply, no problem."""
        path = folder / UNRUN
        if not path.exists():
            return {}, None
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError):
            lines = []
        found = {}
        for line in lines:
            rel, sep, why = line.partition(": ")
            if sep:
                found[rel] = why
        return found, None if vouched(root, folder, path) else UNRUN_FORGED


    def _note_unrun(root: Path, folder: Path, target: Path, why: str | None) -> None:
        """`UNRUN` with the reply at `target`'s line dropped, and, when `why` is given (this run's
        session was unrun, `unrun_reply()`), its line added (419 R7), as `evidence._note_unrecorded()`
        keeps `runs/unrecorded`: each version vouched in the records ledger before it is written, a
        note the ledger doesn't vouch for kept unvouched, so the stop it is survives another reply's
        run, and a note that can't be written left."""
        path = folder / UNRUN
        rel = target.relative_to(folder).as_posix()
        try:
            old = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
            lines = [line for line in old if not line.startswith(f"{rel}: ")]
            trusted = not path.exists() or vouched(root, folder, path) or (bool(old) and not lines)
            if why is not None:
                lines.append(f"{rel}: {why}")
            if lines or path.is_file():
                text = "".join(f"{line}\\n" for line in lines)
                if trusted:
                    with suppress(OSError):
                        _vouch(root, folder, path, text)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8", newline="\\n")
        except (OSError, UnicodeDecodeError):
            pass


    def preamble(path: Path) -> bool:'''
    assert s.count(old) == 1; s = s.replace(old, new)

    # MEND markers / cause, prompt part
    old = '''    ("holds no VERDICT", "verdict-lines"), (NO_CHANGE_LINE, "change-lines"),'''
    new = '''    (UNRUN_MARK, "unrun"), ("holds no VERDICT", "verdict-lines"),
        (NO_CHANGE_LINE, "change-lines"),'''
    assert old in s; s = s.replace(old, new)
    old = '''"no-change": "",
                     "decision": "",'''
    new = '''"no-change": "",
                     "unrun": "", "decision": "",'''
    assert old in s; s = s.replace(old, new)

    # verdict_mend
    old = '''    rnd = state["rounds"][-1]["round"] if state.get("rounds") else 0
        reply = folder / "reviews" / f"round-{rnd}" / f"{role}.md"
        return bool(rnd) and role in REVIEWERS and verdict_unread(reply)'''
    new = '''    rnd = state["rounds"][-1]["round"] if state.get("rounds") else 0
        reply = folder / "reviews" / f"round-{rnd}" / f"{role}.md"
        unrun = unrun_told(state.get("problems") or [], f"reviews/round-{rnd}/{role}.md")
        return bool(rnd) and role in REVIEWERS and (unrun or verdict_unread(reply))'''
    assert old in s; s = s.replace(old, new)
    old = '''    """Whether `mend` for `role` resumes that agent's own session to answer in its shape: a
        reviewer whose reply in the last round holds no verdict the script reads (`verdict_unread()`),
        the approver, or the arbiter. A behaviour check owing evidence runs afresh instead."""'''
    new = '''    """Whether `mend` for `role` resumes that agent's own session to answer in its shape: a
        reviewer whose reply in the last round holds no verdict the script reads (`verdict_unread()`)
        or whose session couldn't run its commands (`unrun_told()`, 419, so it keeps what it read),
        the approver, or the arbiter. A behaviour check owing evidence runs afresh instead."""'''
    assert old in s; s = s.replace(old, new)

    # _task mend branch
    old = '''    if verdict_mend(folder, state, role):
            reply = folder / "reviews" / f"round-{reviewed}" / f"{role}.md"
            return verdict_told(reply), reply, False'''
    new = '''    if verdict_mend(folder, state, role):
            reply = folder / "reviews" / f"round-{reviewed}" / f"{role}.md"
            return reviewer_told(state["problems"], folder, reply), reply, False'''
    assert old in s; s = s.replace(old, new)

    # reask prompt
    old = '''    where = f"reviews/round-{reviewed}/{role}.md"
        reply = folder / where
        told = verdict_told(reply) if verdict_unread(reply) else evidence_mend(state["problems"], where)
        return f"{head}{prompt_part('review', 'main', round=reviewed)} {told}", reply, False'''
    new = '''    where = f"reviews/round-{reviewed}/{role}.md"
        reply = folder / where
        told = reviewer_told(state["problems"], folder, reply)
        return f"{head}{prompt_part('review', 'main', round=reviewed)} {told}", reply, False'''
    assert old in s; s = s.replace(old, new)

    old = '''def verdict_told(path: Path) -> str:'''
    new = '''def reviewer_told(problems: list[str], folder: Path, reply: Path) -> str:
        """A reviewer's mend or reask words for the stop's `problems`: the `unrun` part when they name
        its reply unrun (419 R11), chosen first, since an unrun reply may be unread too; else
        `verdict_told()`'s for a reply with no verdict read; else the evidence mend's."""
        where = reply.relative_to(folder).as_posix()
        if unrun_told(problems, where):
            return prompt_part("mend", "unrun")
        return verdict_told(reply) if verdict_unread(reply) else evidence_mend(problems, where)


    def verdict_told(path: Path) -> str:'''
    assert old in s; s = s.replace(old, new)

    # land-mend / land-reask
    old = '''        if verdict_unread(where / f"{role}.md"):
                return verdict_told(where / f"{role}.md"), where / f"{role}.md", False
            planned = _land_task(root, folder, "land-review", role)'''
    new = '''        reply = where / f"{role}.md"
            if unrun_told(state["problems"], f"reviews/land-{n}/{role}.md") or verdict_unread(reply):
                return reviewer_told(state["problems"], folder, reply), reply, False
            planned = _land_task(root, folder, "land-review", role)'''
    assert old in s; s = s.replace(old, new)
    old = '''        elif verdict_unread(where / f"{role}.md"):
                told = verdict_told(where / f"{role}.md")
            else:
                told = evidence_mend(state["problems"], f"reviews/land-{n}/{role}.md")
            return f"{own[0]} {told}", own[1], False'''
    new = '''        else:
                told = reviewer_told(state["problems"], folder, where / f"{role}.md")
            return f"{own[0]} {told}", own[1], False'''
    assert old in s; s = s.replace(old, new)

    # agent_hold whole
    old = '''def agent_hold(
        root: Path, machine: dict, change: str, kind: str = "agent", level: str = "normal",
        record: Path | None = None,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip'''
    new = '''def agent_hold(
        root: Path, machine: dict, change: str, kind: str = "agent", level: str = "normal",
        record: Path | None = None, whole: bool = False,
    ) -> Iterator[tuple[int | None, float]]:  # fmt: skip'''
    assert old in s; s = s.replace(old, new)
    old = '''    weight in `AGENT_HOLD` for the block."""
        weight = step_weight(kind, machine["slots"], machine["gate_jobs"])
        plan = command_slots(root, change, level, record)'''
    new = '''    weight in `AGENT_HOLD` for the block. `whole` takes the fallback whatever `command_slots()`
        would say (419 R11): the session waits its turn for its weight and holds it while it runs,
        and its commands, run with no wrapper, can't be refused for room."""
        weight = step_weight(kind, machine["slots"], machine["gate_jobs"])
        plan = None if whole else command_slots(root, change, level, record)'''
    assert old in s; s = s.replace(old, new)

    # cmd_agent: starved
    old = '''    if mending:
            causes = mend_causes(role, mend_problems(root, folder, cfg, state, task, target))'''
    new = '''    if mending:
            causes = mend_causes(role, mend_problems(root, folder, cfg, state, task, target))
        # A mend or reask of a reply whose session couldn't run its commands holds its session whole,
        # so it waits for room and none of its commands can be refused for it (419 R11).
        starved = (
            mending
            and role in REVIEWERS
            and target.relative_to(folder).as_posix() in unrun_replies(root, folder)[0]
        )'''
    assert old in s; s = s.replace(old, new)
    old = '''    resumed = resumed or bool(task == "land-mend" and (role == "arbiter" or verdict_unread(target)))'''
    new = '''    resumed = resumed or bool(
            task == "land-mend" and (role == "arbiter" or starved or verdict_unread(target))
        )'''
    assert old in s; s = s.replace(old, new)
    old = '''                level,
                    record=folder,
                )
            )
        except SlotWaitExpired as e:
            out = {"change": folder.name, "task": task, "role": role}
            return emit({**out, "problem": _agent_wait_problem(e)}, 1)'''
    new = '''                level,
                    record=folder,
                    whole=starved,
                )
            )
        except SlotWaitExpired as e:
            out = {"change": folder.name, "task": task, "role": role}
            return emit({**out, "problem": _agent_wait_problem(e)}, 1)'''
    assert old in s; s = s.replace(old, new)
    old = '''    if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:
            out["evidence"] = evidence._record_evidence(
                root, folder, target, session, task, calls, replaced
            )'''
    new = '''    if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:
            out["evidence"] = evidence._record_evidence(
                root, folder, target, session, task, calls, replaced
            )
        # Whether a reviewer's session could run its commands, from its own stream: its line in
        # `runs/unrun` dropped, and added only when this run's session couldn't (419 R7).
        if role in REVIEWERS and task in (*reviewing, "mend", "land-mend"):
            why = unrun_reply(calls, reply)
            _note_unrun(root, folder, target, why)
            if why:
                out["unrun"] = why'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n '^    reviewing = ' plugins/factory/scripts/factory.py
Exit: 0
Output:
    9502:    reviewing = ("review", "land-review", REASK, "land-reask")

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/run_state.py")
    s = p.read_text()
    old = '''    # A last-round reply with no verdict read, its lines disagreeing or none at all (301), or a
        # CHANGES with no change (419).
        for role in factory.REVIEWERS if last else ():
            reply = folder / "reviews" / f"round-{last['round']}" / f"{role}.md"
            if factory.verdict_unread(reply):'''
    new = '''    # A last-round reply whose session couldn't run its commands for the machine's room (419 R8),
        # or with no verdict read, its lines disagreeing or none at all (301), or a CHANGES with no
        # change (419 R1).
        for role in factory.REVIEWERS if last else ():
            rel = f"reviews/round-{last['round']}/{role}.md"
            reply = folder / rel
            if rel in run["unrun"] and reply.is_file():
                problem = factory.unrun_problem(rel, run["unrun"][rel])
                mendable.setdefault(role, []).append(problem)
            elif factory.verdict_unread(reply):'''
    assert old in s; s = s.replace(old, new)
    old = '''the vouched `runs/parked.md`, the vouched
    `runs/edited.md` (an agent's edit of `decisions.md` or
    `spec.md`, a stop),'''
    new = '''the vouched `runs/parked.md`, the vouched
    `runs/edited.md` (an agent's edit of `decisions.md` or
    `spec.md`, a stop), the vouched `runs/unrun` (a reviewer reply whose session couldn't run its
    commands for the machine's room, never counted, 419),'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)

    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''    reviews = land_reviews(path, wanted)
        for role in wanted:
            file = path / f"{role}.md"
            if not file.is_file():
                continue
            if role not in reviews:'''
    new = '''    reviews = land_reviews(path, wanted)
        for role in wanted:
            file = path / f"{role}.md"
            if not file.is_file():
                continue
            # A reply whose session couldn't run its commands for the machine's room is never counted
            # (419 R12): left out of `reviews`, its role's to give again.
            rel = f"reviews/land-{n}/{role}.md"
            if rel in run["unrun"]:
                reviews.pop(role, None)
                problem = factory.unrun_problem(rel, run["unrun"][rel])
                problems.append(problem)
                mendable.setdefault(role, []).append(problem)
                continue
            if role not in reviews:'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "def land_verdict" -A8 plugins/factory/scripts/landing.py | head; grep -n "^def _rounds_at_depth\|problems += \[forged\]" plugins/factory/scripts/factory.py
Exit: 0
Output:
    4679:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:
    4680-    """Landing round `n`'s verdicts and the step it takes next, as `land-verdicts` emits them for
    4681-    the round under way: the one reading of whether a landing review passed, which
    4682-    `resolution_signals()` asks too, `settled` (see `_land_gate_state()`)."""
    4683-    path = folder / "reviews" / f"land-{n}"
    4684-    resolved = (folder / "runs" / "land-resolved").is_file()
    4685-    fixed = factory.land_ask(folder, n) is not None
    4686-    rounds, _, run = factory._rounds_at_depth(root, folder, cfg)
    4687-    wanted = list(run["reviewers"]) if resolved or fixed else ["behaviour"]
    2664:def _rounds_at_depth(root: Path, folder: Path, cfg: dict) -> tuple[list[dict], list[str], dict]:
    2675:    problems += [forged] if forged else []

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''    # An agent's edit of the person's ledger or the spec, in a build or a landing session (276).
        problems += factory.edit_problems(root, folder)
        # The rebased change'''
    new = '''    # An agent's edit of the person's ledger or the spec, in a build or a landing session (276).
        problems += factory.edit_problems(root, folder)
        # A note of unrun replies the script didn't write is a stop, never read as none (419 R9).
        if forged := factory.unrun_replies(root, folder)[1]:
            problems.append(forged)
        # The rebased change'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_unrun.py -q 2>&1 | tail -8
Exit: 0
Output:
    E       assert 1 == 0

    tests/test_unrun.py:250: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_unrun.py::test_an_unrun_pass_is_never_counted - AssertionEr...
    FAILED tests/test_unrun.py::test_an_unvouched_unrun_note_is_a_stop - Assertio...
    FAILED tests/test_unrun.py::test_an_unrun_line_without_a_refusal_is_no_verdict
    3 failed, 16 passed in 2.05s

### Call 51

Command:
    uv run --group dev pytest tests/test_unrun.py -q 2>&1 | grep -E "^E  " | cut -c1-400 | head -12
Exit: 0
Output:
    E           AssertionError: {'refusals': ["verdicts says 'stop', not 'review'"]}
    E           assert 1 == 0
    E           AssertionError: {'refusals': ["verdicts says 'stop', not 'review'"]}
    E           assert 1 == 0
    E       AssertionError: {'refusals': ['prompts/mend.md, part unrun: missing, and the script sends it']}
    E       assert 1 == 0

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_unrun.py")
    s = p.read_text()
    old = '''def _review_all(root, capsys, monkeypatch, reply: str, *results, roles=FULL) -> None:
        for role in roles:
            _session(monkeypatch, reply, *results)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
            assert code == 0, out
    '''
    new = '''def _review_all(root, capsys, monkeypatch, reply: str, *results, roles=FULL) -> None:
        """Each of `roles` reviews round 1 through `agent`, its session's calls `results`. An unrun
        reply stops the round as an unread one does, so once one is filed the rest are filed as
        `agent` files them, the reply and its `runs/unrun` line (`_note_unrun()`)."""
        folder = root / FOLDER
        for role in roles:
            if _verdicts(root, capsys)["next"] == "review":
                _session(monkeypatch, reply, *results)
                code, out = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
                assert code == 0, out
                continue
            target = folder / "reviews" / "round-1" / f"{role}.md"
            target.write_text(reply, encoding="utf-8", newline="\\n")
            factory._note_unrun(root, folder, target, factory.unrun_reply(_calls(*results), reply))
    '''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_unrun.py -q 2>&1 | grep -E "^E  |passed|failed" | cut -c1-400 | head -12
Exit: 0
Output:
    19 passed in 3.07s

### Call 53

Command:
    grep -n "^from factory_helpers\|said_calls" tests/test_land.py | head -3; uv run --group dev pytest tests/test_land.py -q -k "unrun_pass or bare_changes" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-400 | head
Exit: 0
Output:
    25:from factory_helpers import _recorded, git_calls, said_calls
    4101:    the calls `ran` says it ran (`reply`'s own when None, `said_calls()`); the argv of each call,
    4107:        return 0, [reply], None, figures, said_calls(reply if ran is None else ran)
    E       AssertionError: assert ['--resume', ...4554d35d5b67'] == ['--resume', 's-b']
    E
    E         At index 1 diff: '0816a924-6448-4d7e-8396-4554d35d5b67' != 's-b'
    E         Use -v to get more diff
    1 failed, 1 passed, 267 deselected in 3.45s

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    old = '''    assert code == 0 and out["unrun"] == "1 of 1 commands refused for room", out
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")'''
    new = '''    assert code == 0 and out["unrun"] == "1 of 1 commands refused for room", out
        session = out["session"]
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")'''
    assert old in s; s = s.replace(old, new)
    old = '''    assert argv[-2:] == ["--resume", "s-b"]
        assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun")'''
    new = '''    assert argv[-2:] == ["--resume", session], "the reviewer keeps what it read"
        assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun")'''
    assert old in s; s = s.replace(old, new)
    old = '''    (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-b\\n", encoding="utf-8")
        busy = '''
    new = '''    busy = '''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_land.py -q -k "unrun_pass or bare_changes" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-400 | head
Exit: 0
Output:
    2 passed, 267 deselected in 3.41s

### Call 55

Command:
    grep -n "_real_session(monkeypatch, " tests/test_machine.py | head -5; grep -n "^STREAM\|^def _ok_stream\|\"type\": \"result\"" tests/test_machine.py | head -5; sed -n 1,60p tests/test_machine.py | grep -n "import\|^from\|    _" | head -40
Exit: 0
Output:
    10:import re
    11:import shlex
    12:import subprocess
    13:import sys
    14:import threading
    15:import tomllib
    16:from contextlib import ExitStack, contextmanager
    17:from datetime import datetime, timedelta
    18:from pathlib import Path
    20:import pytest
    21:from factory_helpers import (
    24:    _build_report,
    25:    _change,
    26:    _gate_config,
    27:    _on_main,
    28:    _round,
    29:    _run,
    30:    _touch,
    37:    spec = importlib.util.spec_from_file_location(name, path)
    38:    mod = importlib.util.module_from_spec(spec)

### Call 56

Command:
    sed -n 19,36p tests/test_machine.py; sed -n 2700,2740p tests/test_machine.py; tail -c 600 tests/fixtures/stream-bash-calls.jsonl
Exit: 0
Output:
        assert code == 0 and "problem" not in out, out
        left = [p.name for p in _common(root).glob("sdlc-factory-command-*")
                if p.name != factory.COMMAND_SLOTS_OFF]  # fmt: skip
        assert left == [], f"the log or wrapper stays: {left}"
        return out


    def test_an_unheld_command_turns_command_slots_off(tmp_path, capsys, monkeypatch, slots_on) -> None:
        """R11: a session one of whose calls that ran never went through its wrapper writes
        `COMMAND_SLOTS_OFF` with the version and how many were missed, and says so in a `note`,
        never a problem; the reply is filed as usual, and the next session falls back (R1)."""
        root = _pool(tmp_path, monkeypatch)
        out = _audited(root, capsys, monkeypatch, 1)
        assert "per-command holds are off" in out["note"] and out["to"], out
        off = json.loads((_common(root) / factory.COMMAND_SLOTS_OFF).read_text(encoding="utf-8"))
        assert (off["version"], off["missed"]) == (factory._version_text(NEW), 1)
        assert factory.command_slots(root, NAME, "normal", None) is None

    ence_geo": "global", "iterations": [{"input_tokens": 2, "output_tokens": 2112, "cache_read_input_tokens": 204780, "cache_creation_input_tokens": 1710, "cache_creation": {"ephemeral_5m_input_tokens": 0, "ephemeral_1h_input_tokens": 1710}, "t
    {"type": "result", "subtype": "success", "is_error": false, "result": "Done.", "session_id": "5b2f0e2a-6f43-4c1e-9d3a-2b8c4f7e1a90"}

### Call 57

Command:
    grep -n "^def _stream" -A25 plugins/factory/scripts/factory.py | head -35
Exit: 0
Output:
    7876-    replies: list[str] = []
    7877-    results: list[dict] = []
    7878-    for line in stdout.splitlines():
    7879-        try:
    7880-            event = json.loads(line)
    7881-        except ValueError:
    7882-            continue
    7883-        if not isinstance(event, dict):
    7884-            continue
    7885-        text = None
    7886-        if event.get("type") == "assistant":
    7887-            message = event.get("message")
    7888-            content = message.get("content") if isinstance(message, dict) else None
    7889-            blocks = [
    7890-                b["text"]
    7891-                for b in (content if isinstance(content, list) else [])
    7892-                if isinstance(b, dict)
    7893-                and b.get("type") == "text"
    7894-                and isinstance(b.get("text"), str)
    7895-            ]

### Call 58

Command:
    cat >> tests/test_machine.py <<'EOF'


    # ---------------------------------------------------------------- 419 R11: an unrun reply's mend


    def _unrun_round(root: Path) -> Path:
        """Round 1 reviewed, its code reviewer's reply listed in a vouched `runs/unrun`, its session
        one to resume: the folder."""
        folder = root / ".sdlc" / "work" / NAME
        _round(root, 1)
        reply = folder / "reviews" / "round-1" / "code.md"
        factory._note_unrun(root, folder, reply, "3 of 3 commands refused for room")
        (folder / "runs" / "reviewer-code.sessions").write_text("s-code\n", encoding="utf-8")
        return folder


    def _mended_stream() -> str:
        """A session that ran `git diff` and replied with a verdict, as `claude` streams it."""
        use = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": "git diff"}}
        done = {"type": "tool_result", "tool_use_id": "toolu_1", "content": "diff", "is_error": False}
        text = {"type": "text", "text": "VERDICT: PASS\n\nThe diff holds each requirement."}
        events = [
            {"type": "assistant", "message": {"content": [use]}, "parent_tool_use_id": None},
            {"type": "user", "message": {"content": [done]}, "parent_tool_use_id": None},
            {"type": "assistant", "message": {"content": [text]}, "parent_tool_use_id": None},
            {"type": "result", "subtype": "success", "is_error": False, "result": "x"},
        ]
        return "\n".join(json.dumps(e) for e in events) + "\n"


    def test_an_unrun_mend_holds_its_session_whole(tmp_path, capsys, monkeypatch, slots_on) -> None:
        """419 R11: with per-command holds on, the mend of a reply whose commands were refused for
        room holds an agent's weight for its whole session: its env names no
        `CLAUDE_CODE_SHELL_PREFIX` and carries `SDLC_MACHINE_HELD`, so none of its commands can exit
        75 for room; it is told the `unrun` part, resumes its own session, and records `unrun` as its
        cause. Its session ran its commands, so its line leaves `runs/unrun`."""
        root = _pool(tmp_path, monkeypatch)
        folder = _unrun_round(root)
        assert factory.command_slots(root, NAME, "normal", folder) is not None, "per command is on"

        def during(env):
            return {"weight": factory.AGENT_HOLD["weight"], "holds": _holds(root)}

        calls = _real_session(monkeypatch, _mended_stream(), during)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
        assert code == 0 and "problem" not in out, out
        [call] = calls
        assert factory.SHELL_PREFIX_ENV not in call["env"], "no wrapper: no command refused for room"
        assert call["env"][factory.MACHINE_HELD] == str(call["during"]["weight"])
        assert call["during"]["weight"] > 0 and call["during"]["holds"], "the weight held, whole"
        argv = call["argv"]
        assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun")
        assert argv[argv.index("--resume") + 1] == "s-code"
        assert (folder / factory.MEND_CAUSES).read_text(encoding="utf-8") == "code 1 unrun\n"
        assert (folder / factory.UNRUN).read_text(encoding="utf-8") == ""


    def test_an_unrun_mend_past_its_wait_spends_nothing(
        tmp_path, capsys, monkeypatch, slots_on
    ) -> None:
        """419 R11: with every slot held past `SLOT_WAIT`, the unrun mend runs no session and records
        no mend and no cause, so the next run of the same step waits again."""
        root = _pool(tmp_path, monkeypatch)
        folder = _unrun_round(root)
        monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
        calls = _real_session(monkeypatch, _mended_stream())
        with ExitStack() as stack:
            _hold_slots(stack, root, range(4))
            code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
        assert code == 1 and "no agent session ran" in out["problem"], out
        assert calls == []
        assert not (folder / factory.MENDED).exists() and not (folder / factory.MEND_CAUSES).exists()
        out = _run(capsys, factory.cmd_verdicts, root, "008", None)[1]
        assert (out["way"], out["mend"]) == ("mend", ["code"]), out
    EOF
    uv run --group dev pytest tests/test_machine.py -q -k "unrun_mend" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-400 | head
Exit: 0
Output:
    2 passed, 387 deselected in 1.46s

### Call 59

Command:
    cp plugins/factory/scripts/factory.py /tmp/factory419.bak && python3 -c "
    from pathlib import Path; p=Path('plugins/factory/scripts/factory.py'); s=p.read_text(); assert s.count('whole=starved,')==1; p.write_text(s.replace('whole=starved,','whole=False,'))" && uv run --group dev pytest tests/test_machine.py -q -k "holds_its_session_whole" 2>&1 | grep -E "^E  |passed|failed" | head -3; cp /tmp/factory419.bak plugins/factory/scripts/factory.py && grep -c "whole=starved," plugins/factory/scripts/factory.py
Exit: 0
Output:
    E       AssertionError: no wrapper: no command refused for room
    E       assert 'CLAUDE_CODE_SHELL_PREFIX' not in {'AI_AGENT': 'claude-code_2-1-351_agent', 'ANACONDA_HOME': '/opt/homebrew/anaconda3', 'BASH_DEFAULT_TIMEOUT_MS': '720000', 'BASH_MAX_TIMEOUT_MS': '1200000', ...}
    E        +  where 'CLAUDE_CODE_SHELL_PREFIX' = factory.SHELL_PREFIX_ENV
    1

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    s = p.read_text()
    old = '''def _reask(c: Case, role: str) -> str:'''
    new = '''def _mend_reviewer(c: Case, why: str) -> str:
        """419: a reviewer's CHANGES with no change (`no-change`), or a reply whose session's commands
        were refused for the machine's room (`unrun`), resumed and asked for its whole reply again."""
        rel = "reviews/round-1/code.md"
        if why == "no-change":
            c.write(rel, "VERDICT: CHANGES\\n\\nThe tests are thin.\\n")
            problems = [factory._bare_changes(1, "code")]
        else:
            c.write(rel, "VERDICT: PASS\\n")
            problems = [factory.unrun_problem(rel, "3 of 3 commands refused for room")]
        state = _reviewed(1, next="stop", problems=problems, mend=["code"])
        return c.task(state, "mend", "code")


    def _reask(c: Case, role: str) -> str:'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''    "mend-no-decision": lambda c: _mend_unanswered(c, "approver"),'''
    new = '''    "mend-no-decision": lambda c: _mend_unanswered(c, "approver"),
        "mend-no-change": lambda c: _mend_reviewer(c, "no-change"),
        "mend-unrun": lambda c: _mend_reviewer(c, "unrun"),'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "^RECORDED" tests/test_prompts.py; SDLC_RECORD_PROMPTS=1 uv run --group dev pytest tests/test_prompts.py -q -k "mend-no-change or mend-unrun" 2>&1 | tail -2; ls tests/fixtures/prompts 2>/dev/null | grep -E "no-change|unrun"
Exit: 0
Output:
    29:RECORDED = Path(__file__).resolve().parent / "prompts"
    ..                                                                       [100%]
    2 passed, 97 deselected in 0.21s

### Call 61

Command:
    cat tests/prompts/mend-no-change.txt tests/prompts/mend-unrun.txt; git status --short tests/prompts
Exit: 0
Output:
    Your reply says VERDICT: CHANGES but lists no - CHANGE: line, so there is nothing for the arbiter to check or the builder to rework. Reply again, the whole reply, with one VERDICT: line as the first line and nothing before it: VERDICT: CHAN
    ?? tests/prompts/mend-unrun.txt

### Call 62

Command:
    echo $SDLC_CPUS && uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_prompts.py tests/test_factory_agent.py tests/test_factory_loop.py tests/test_modules.py tests/test_unrun.py tests/test_evidence_record.py 2>&1 | tail -8
Exit: 0
Output:
    1
    E       AssertionError: {'refusals': ["tell is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert 1 == 0

    tests/test_factory_loop.py:2457: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_a_stop_names_its_way - AssertionError...
    FAILED tests/test_factory_loop.py::test_a_direction_told_during_a_review_reads_as_direct_not_stop
    2 failed, 667 passed in 118.65s (0:01:58)

### Call 63

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_stop_names_its_way 2>&1 | grep -E "^E  |^>|def test" | cut -c1-300 | head -12; grep -n "def test_a_stop_names_its_way" -A30 tests/test_factory_loop.py | grep -n "CHANGES\|rerun" 
Exit: 0
Output:
        def test_a_stop_names_its_way(tmp_path, capsys) -> None:
    >       assert _verdicts(root, capsys)["way"] == "rerun"
    E       AssertionError: assert 'mend' == 'rerun'
    E
    E         - rerun
    E         + mend
    2:568-    """R4: HEAD moved is ship, a missing evidence alone is mend, anything else is rerun. A reply
    3:569-    with no verdict is a mend too (301); a CHANGES that lists no change is no reply to mend."""
    8:574-    _review(root, 1, "code", "VERDICT: CHANGES")
    9:575-    assert _verdicts(root, capsys)["way"] == "rerun"
    20:586-    _review(root, 1, "code", "VERDICT: CHANGES")
    21:587-    assert _verdicts(root, capsys)["way"] == "rerun", "a missing evidence and another problem"

### Call 64

Command:
    sed -n 565,592p tests/test_factory_loop.py
Exit: 0
Output:
        assert _verdicts(root, capsys)["way"] == "mend"
        _review(root, 1, "code", "VERDICT: CHANGES")
        assert _verdicts(root, capsys)["way"] == "rerun"

        root = _change(tmp_path / "evidence")
        _report(root, 1, "Built it. The gate passed.\n")
        assert _verdicts(root, capsys)["way"] == "mend"
        _round(root, 1)
        _report(root, 1, "Built it. The gate passed.\n")
        behaviour = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "behaviour.md"
        behaviour.write_text("VERDICT: PASS\n\n## Notes\n\nIt ran fine.\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["way"], len(out["problems"])) == ("mend", 2)
        _review(root, 1, "code", "VERDICT: CHANGES")
        assert _verdicts(root, capsys)["way"] == "rerun", "a missing evidence and another problem"

        root = _change(tmp_path / "moved")
        head = _head(root)
        _report(root, 1, "Built it.\n")
        _git(root, "add", "-A")

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_loop.py")
    s = p.read_text()
    old = '''    """R4: HEAD moved is ship, a missing evidence alone is mend, anything else is rerun. A reply
        with no verdict is a mend too (301); a CHANGES that lists no change is no reply to mend."""
        root = _change(tmp_path / "verdict")
        _round(root, 1)
        _review(root, 1, "code", "Looks fine to me!")
        assert _verdicts(root, capsys)["way"] == "mend"
        _review(root, 1, "code", "VERDICT: CHANGES")
        assert _verdicts(root, capsys)["way"] == "rerun"
    '''
    new = '''    """R4: HEAD moved is ship, a missing evidence alone is mend, anything else is rerun. A reply
        with no verdict is a mend too (301), and so is a CHANGES that lists no change (419 R1); a
        review with no build report for its round is no reply to mend."""
        root = _change(tmp_path / "verdict")
        _round(root, 1)
        _review(root, 1, "code", "Looks fine to me!")
        assert _verdicts(root, capsys)["way"] == "mend"
        _review(root, 1, "code", "VERDICT: CHANGES")
        assert _verdicts(root, capsys)["way"] == "mend"
        _review(root, 1, "code", "VERDICT: PASS")
        _review(root, 2, "code", "VERDICT: PASS")
        assert _verdicts(root, capsys)["way"] == "rerun"
    '''
    assert old in s; s = s.replace(old, new)
    old = '''    _review(root, 1, "code", "VERDICT: CHANGES")
        assert _verdicts(root, capsys)["way"] == "rerun", "a missing evidence and another problem"'''
    new = '''    _review(root, 2, "code", "VERDICT: PASS")
        assert _verdicts(root, capsys)["way"] == "rerun", "a missing evidence and another problem"'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py::test_a_stop_names_its_way 2>&1 | tail -2; env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_factory_loop.py::test_a_direction_told_during_a_review_reads_as_direct_not_stop 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.18s
    .                                                                        [100%]
    1 passed in 2.41s

### Call 66

Command:
    for f in plugins/factory/agents/reviewer-*.md; do echo "== $f"; grep -n "^## \|75" $f; done
Exit: 0
Output:
    == plugins/factory/agents/reviewer-security.md
    17:## What you're given
    51:## How to review
    74:## Later rounds, and what isn't this change's
    87:## What you return
    == plugins/factory/agents/reviewer-test.md
    16:## What you're given
    55:## What to check
    84:## Later rounds, and what isn't this change's
    97:## What you return
    == plugins/factory/agents/reviewer-ui.md
    16:## What you're given
    39:## What to look for
    54:## Later rounds, and what isn't this change's
    66:## What you return
    == plugins/factory/agents/reviewer-ux.md
    17:## What you're given
    37:## What to look for
    52:## Later rounds, and what isn't this change's
    64:## What you return

### Call 67

Command:
    sed -n 99,140p plugins/factory/agents/reviewer-code.md; echo ====; sed -n 64,90p plugins/factory/agents/reviewer-ux.md; grep -rn "reviewer-.*md\|agents/reviewer" tests/test_factory_docs.py | head -5
Exit: 0
Output:
    A finding that is really the person's call (the spec doesn't say what should happen, or a fix
    trades one user's need against another's) is not a CHANGE: raise it as `- DECISION: [blocking]
    ...` or `[default] ...` with the options and your recommendation. Read `decisions.md` first: an
    answered decision is settled. A default that replaces an earlier one of yours or another agent's
    names it: `- DECISION: [default] (supersedes D<n>) <the new default>`, and the earlier line is
    marked superseded. Only an open default can be superseded: a ticked line with `→ decided:` is the
    person's and can't be superseded, so raise a `[blocking]` one if you think it wrong.

    Under a decision's line, give its alternatives: two to four indented `- OPTION:` lines, your own
    default first, each `<option> — <its pros and cons>`, then one `- WHY:` line saying why you chose
    it. The ledger keeps them under the line, and the approver and the person weigh it from them:

    ```
    - DECISION: [default] Log the draft id? Assuming no.
      - OPTION: no — nothing to leak; a report is harder to trace
    tests/test_factory_docs.py:64:    agent = (ROOT / "plugins" / "factory" / "agents" / "reviewer-docs.md").read_text("utf-8")
    tests/test_factory_docs.py:273:    agent = (ROOT / "plugins" / "factory" / "agents" / "reviewer-code.md").read_text("utf-8")
    tests/test_factory_docs.py:408:    files = [FACTORY / "agents" / "builder.md", *sorted((FACTORY / "agents").glob("reviewer-*.md"))]
    tests/test_factory_docs.py:409:    assert FACTORY / "agents" / "reviewer-behaviour.md" in files

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    para = """A command that exits 75 with a line saying the machine's slots or memory stayed short never
    ran: the factory gave it no room in time. Try it once more. If what your verdict rests on still
    can't run, don't guess a verdict: make the first line `UNRUN: <the commands that couldn't run>`,
    with no VERDICT line, and the factory asks you again once it holds room for you.

    """
    for role in ("code", "security", "test", "behaviour", "ui", "ux", "docs"):
        p = Path(f"plugins/factory/agents/reviewer-{role}.md")
        s = p.read_text()
        head = "## What you return\n\n"
        i = s.index(head) + len(head)
        j = s.index("\n\n", i) + 2
        assert s[i:].startswith("The first line is exactly") or True
        print(role, repr(s[i:i+40]))
        s = s[:j] + para + s[j:]
        p.write_text(s)
    EOF
Exit: 0
Output:
    code 'The first line is exactly `VERDICT: PASS'
    security 'The first line is exactly `VERDICT: PASS'
    test 'The first line is exactly `VERDICT: PASS'
    behaviour 'The first line is exactly `VERDICT: PASS'
    ui 'The first line is exactly `VERDICT: PASS'
    ux 'The first line is exactly `VERDICT: PASS'
    docs 'The first line is exactly `VERDICT: PASS'

### Call 69

Command:
    grep -n "runs/unrecorded" AGENTS.md plugins/factory/README.md; grep -n "75\|COMMAND_BUSY\|refused for\|stayed short" plugins/factory/README.md | head
Exit: 0
Output:
    AGENTS.md:429:session changed `decisions.md`, `spec.md` or `runs/unrecorded`, a stop (`session_edits()`), the
    AGENTS.md:430:vouched `runs/unrecorded`, a reply whose evidence record couldn't be written
    plugins/factory/README.md:827:  runs/unrecorded               <reply>: <why> for each reply whose session's evidence record
    plugins/factory/README.md:831:  runs/edited.md                EDITED: decisions.md, spec.md or runs/unrecorded, then BY: the
    396:  exits 75, with one line on stderr naming the machine's slots or memory, and the session's Bash
    953:# exit = 75                                # the check's exit code meaning busy: unset, nothing
    954:                                           # parks; 75 (EX_TEMPFAIL) is the one to use; 2-255,

### Call 70

Command:
    sed -n 388,402p plugins/factory/README.md; sed -n 820,836p plugins/factory/README.md; sed -n 425,433p AGENTS.md
Exit: 0
Output:
                                    strays; read only while the records ledger vouches for it
      runs/unrecorded               <reply>: <why> for each reply whose session's evidence record
                                    couldn't be written, its stop; read only while the records
                                    ledger vouches for it, and one it doesn't is a stop for every
                                    reply
      runs/edited.md                EDITED: decisions.md, spec.md or runs/unrecorded, then BY: the
                                    role, task and session, WAS: its hash before and COPY: the copy
                                    of it as it was, runs/<name>.<session>.before, offered only while
                                    it still holds; or TOLD: the ids of your words `tell` wrote into
                                    decisions.md during the session, which it removed (412)
                                    WAS: a builder or resolver session changed a file that is yours
    and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`; it runs `sdlc.py`'s own
    `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing.
    `verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    `runs/parked.md`, the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    session changed `decisions.md`, `spec.md` or `runs/unrecorded`, a stop (`session_edits()`), the
    vouched `runs/unrecorded`, a reply whose evidence record couldn't be written
    (`evidence_problems()`), the vouched `build/land-accept.md` and whether `checks.md` exists
    (`prechecked()`, so it names `precheck` before `handback`), and the vouched answered and directed
    round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the clock only

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    s = p.read_text()
    old = '''vouched `runs/unrecorded`, a reply whose evidence record couldn't be written
    (`evidence_problems()`), the vouched'''
    new = '''vouched `runs/unrecorded`, a reply whose evidence record couldn't be written
    (`evidence_problems()`), the vouched `runs/unrun`, a reviewer reply whose session's commands were
    refused for the machine's room, never counted and mended under a whole-session hold
    (`unrun_reply()`, 419), the vouched'''
    assert old in s; s = s.replace(old, new); p.write_text(s)

    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''  runs/edited.md                EDITED: decisions.md, spec.md or runs/unrecorded, then BY: the'''
    new = '''  runs/unrun                    <reply>: <k> of <n> commands refused for room for each reviewer
                                    reply whose session couldn't run its commands for the machine's
                                    room (419), its stop: written by agent from the session's
                                    stream; read only while the records ledger vouches for it, and
                                    one it doesn't is a stop for every reply
      runs/edited.md                EDITED: decisions.md, spec.md or runs/unrecorded, then BY: the'''
    assert old in s; s = s.replace(old, new)
    old = '''  is held as any other. A command whose slot doesn't come free in 5 minutes never runs: it
      exits 75, with one line on stderr naming the machine's slots or memory, and the session's Bash'''
    new = '''  is held as any other. A command whose slot doesn't come free in 5 minutes never runs: it
      exits 75, with one line on stderr naming the machine's slots or memory. A reviewer whose every
      command exited so, or one that did and whose reply opens `UNRUN:`, gave no verdict on the
      build: `agent` notes its reply in `runs/unrun`, `verdicts` never counts it, and its mend (then
      its reask) runs under a whole-session hold, waiting for an agent's weight and holding it, so
      none of its commands can be refused for room (419). And the session's Bash'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 394,404p plugins/factory/README.md
Exit: 0
Output:
      that matched the wrapper could never unbind one. A Bash call with a heredoc or a `<` of its own
      is held as any other. A command whose slot doesn't come free in 5 minutes never runs: it
      exits 75, with one line on stderr naming the machine's slots or memory. A reviewer whose every
      command exited so, or one that did and whose reply opens `UNRUN:`, gave no verdict on the
      build: `agent` notes its reply in `runs/unrun`, `verdicts` never counts it, and its mend (then
      its reask) runs under a whole-session hold, waiting for an agent's weight and holding it, so
      none of its commands can be refused for room (419). And the session's Bash
      timeouts (`BASH_DEFAULT_TIMEOUT_MS`, `BASH_MAX_TIMEOUT_MS`, the host's own or the tool's
      defaults) are raised by those 5 minutes, so a command never has less time to run. A call's own
      timeout, which the model sets on the call, is raised by the wait too: the session is started
      with `--settings` holding one `PreToolUse` hook, matcher `Bash`, naming a second wrapper of its

### Call 72

Command:
    for r in code security test behaviour ui ux docs; do grep -q 'UNRUN:' "plugins/factory/agents/reviewer-$r.md" || exit 1; done
Exit: 0
Output:
    (Bash completed with no output)

### Call 73

Command:
    grep -q 'runs/unrun' AGENTS.md && grep -q 'runs/unrun' plugins/factory/scripts/run_state.py && grep -q 'runs/unrun' plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 74

Command:
    uv run --group dev ruff format . && uv run --group dev ruff check .
Exit: 1
Output:
         |
    4265 |     folder = _folder(tree)
         -     reply = folder / "reviews" / "land-1" / "behaviour.md"
    4266 +     folder / "reviews" / "land-1" / "behaviour.md"
    4267 |     busy = f"Exit code 75\n{folder.name}: the machine's slots stayed short for 300s, so the "
         |
    note: This is an unsafe fix and may change runtime behavior

    E501 Line too long (101 > 100)
       --> tests/test_unrun.py:147:101
        |
    146 | def _session(monkeypatch, reply: str, *results: tuple[str, str, bool | None]) -> list[list[str]]:
    147 |     """A stand-in `_claude()` replying `reply`, its stream's calls `results`; each argv, in order."""
        |                                                                                                     ^
    148 |     seen: list[list[str]] = []
    149 |     calls = _calls(*results)
        |

    Found 3 errors.
    1 unsafe fix available with `--fix --unsafe-fixes`.

### Call 75

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/run_state.py")
    s = p.read_text()
    old = '''`spec.md`, a stop), the vouched `runs/unrun` (a reviewer reply whose session couldn't run its
    commands for the machine's room, never counted, 419), the vouched `build/land-accept.md` and whether `checks.md` exists (whether'''
    new = '''`spec.md`, a stop), the vouched `runs/unrun` (a reviewer reply whose session couldn't run its
    commands for the machine's room, never counted, 419), the vouched `build/land-accept.md` and
    whether `checks.md` exists (whether'''
    assert old in s; p.write_text(s.replace(old, new))
    p = Path("tests/test_land.py")
    s = p.read_text()
    old = '''    folder = _folder(tree)
        reply = folder / "reviews" / "land-1" / "behaviour.md"
        busy = '''
    assert old in s; p.write_text(s.replace(old, '''    folder = _folder(tree)
        busy = '''))
    p = Path("tests/test_unrun.py")
    s = p.read_text()
    old = '''    """A stand-in `_claude()` replying `reply`, its stream's calls `results`; each argv, in order."""'''
    assert old in s; p.write_text(s.replace(old, '''    """A stand-in `_claude()` replying `reply`, its stream's calls `results`: each argv."""'''))
    EOF
    uv run --group dev ruff format . && uv run --group dev ruff check .
Exit: 0
Output:
    404 files left unchanged
    All checks passed!
    [This command modified 3 files you've previously read: tests/test_land.py, plugins/factory/scripts/run_state.py, tests/test_unrun.py. Call Read before editing.]

### Call 76

Command:
    ls .sdlc/work/419-*/ && test -f .sdlc/work/419-*/notes.md && cat .sdlc/work/419-*/notes.md
Exit: 1
Output:
    checks.md
    intent.md
    plan.md
    runs
    spec.md
    (eval):1: no matches found: .sdlc/work/419-*/notes.md

### Call 77

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 419
Exit: 1
Output:
            # missing `## Evidence`, no verdict read (lines that disagree, or none at all, 301), the
            # arbiter's unread answers.
            mendable: dict[str, list[str]] = {}
            reviews = land_reviews(path, wanted)
            for role in wanted:
                file = path / f"{role}.md"
                if not file.is_file():
                    continue
                # A reply whose session couldn't run its commands for the machine's room is never counted
                # (419 R12): left out of `reviews`, its role's to give again.
                rel = f"reviews/land-{n}/{role}.md"
    >           if rel in run["unrun"]:
                          ^^^^^^^^^^^^
    E           KeyError: 'unrun'

    plugins/factory/scripts/landing.py:4701: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory
    FAILED tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory
    2 failed, 6426 passed, 76 skipped in 444.48s (0:07:24)

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''    mendable: dict[str, list[str]] = {}
        reviews = land_reviews(path, wanted)
        for role in wanted:'''
    new = '''    mendable: dict[str, list[str]] = {}
        reviews = land_reviews(path, wanted)
        unrun, forged = factory.unrun_replies(root, folder)
        for role in wanted:'''
    assert old in s; s = s.replace(old, new)
    old = '''        if rel in run["unrun"]:
                reviews.pop(role, None)
                problem = factory.unrun_problem(rel, run["unrun"][rel])'''
    new = '''        if rel in unrun:
                reviews.pop(role, None)
                problem = factory.unrun_problem(rel, unrun[rel])'''
    assert old in s; s = s.replace(old, new)
    old = '''    if forged := factory.unrun_replies(root, folder)[1]:
            problems.append(forged)'''
    new = '''    if forged:
            problems.append(forged)'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_land.py 2>&1 | tail -2
Exit: 0
Output:
    .....................................................                    [100%]
    269 passed in 198.12s (0:03:18)

### Call 79

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/419-a-reviewer-that-could-not-run-is-asked-again/plan.md")
    s = p.read_text()
    old = '''- `plugins/factory/scripts/landing.py`: `land_reviews()` leaves out a bare CHANGES;
      `land_verdict()` uses `unread_problem()` and drops each listed unrun reply from `reviews` as
      its role's mendable problem (R4, R12).'''
    new = '''- `plugins/factory/scripts/landing.py`: `land_reviews()` leaves out a bare CHANGES;
      `land_verdict()` uses `unread_problem()`, reads `unrun_replies()` itself (not `run["unrun"]`,
      which tests that stand in `_rounds_at_depth()` don't give), drops each listed unrun reply from
      `reviews` as its role's mendable problem, and stops on `UNRUN_FORGED` (R4, R9, R12).'''
    assert old in s; s = s.replace(old, new)
    old = '''- `plugins/factory/scripts/factory.py`:'''
    new = '''- `plugins/factory/scripts/factory.py` (beside the names below, `reviewer_told()`, new: the one
      choice of a reviewer's mend or reask words, `unrun` first, used by `_task()`, `_reask_prompt()`
      and both landing tasks):'''
    assert old in s; s = s.replace(old, new, 1)
    old = '''- Tests: `tests/test_factory_loop.py` (R1 rewrite, R3, R5, R8–R10, R13), `tests/test_factory_agent.py`
      (R2, R7, mend causes), `tests/test_machine.py` (R6, R11), `tests/test_land.py` (R4, R12),
      `tests/test_prompts.py` + recorded copies (the new parts).'''
    new = '''- Tests: `tests/test_unrun.py` (new: R5–R10, R13), `tests/test_factory_loop.py` (the R1
      rewrite, and `test_a_stop_names_its_way`, which pinned a bare CHANGES as `rerun`: its "anything
      else is rerun" cases now use a review with no build report for its round),
      `tests/test_factory_agent.py` (R2, R3, both new mend causes), `tests/test_machine.py` (R11),
      `tests/test_land.py` (R4, R12), `tests/test_prompts.py` + recorded copies (`mend-no-change`,
      `mend-unrun`).'''
    assert old in s; s = s.replace(old, new)
    old = '''- R2, R3: `test_a_bare_changes_is_mended_then_reasked_then_handed` (prompt holds the part, resumed,
      cause `change-lines`, then `reask`, then `hand`).'''
    new = '''- R2, R3: `test_a_bare_changes_is_mended_then_reasked_then_handed` (prompt is the part, resumed,
      cause `change-lines`, then `reask`, then `hand`); `test_each_mend_cause_comes_from_its_own_stop`
      gains the `change-lines` and `unrun` cases.'''
    assert old in s; s = s.replace(old, new)
    old = '''- R5: `test_unrun_reply_reads_the_stream` (parametrized cases from real `tool_result` shapes).
    - R6: `test_the_room_line_is_read_by_its_regex` (stand-in `machine_slots()`, slots and memory).
    - R7: `test_agent_notes_an_unrun_reviewer_vouched` (line written, vouched; a mend that ran drops it).
    - R8: `test_an_unrun_pass_is_never_counted` (all PASS, all listed → mend stop per role).'''
    new = '''- R5: `test_unrun_reply_reads_the_stream` (parametrized cases from real `tool_result` shapes) and
      `test_unrun_reply_says_how_many_were_refused_and_needs_a_stream`.
    - R6: `test_the_room_line_is_read_by_its_regex` (stand-in `machine_slots()`, slots and memory).
    - R7, R8: `test_an_unrun_pass_is_never_counted` (lines written, vouched; all PASS, all listed →
      a mend stop per role; a mend whose session ran drops its line and its verdict reads).'''
    assert old in s; s = s.replace(old, new)
    old = '''- R11: `test_an_unrun_mend_holds_its_session_whole` (`test_machine.py`, `slots_on`, real `_claude()`
      env has no prefix; weight held; expired wait records no mend; cause `unrun`).'''
    new = '''- R11: `test_an_unrun_mend_holds_its_session_whole` (`test_machine.py`, `slots_on`, the real
      `_claude()`'s env has no prefix, weight held, cause `unrun`) and
      `test_an_unrun_mend_past_its_wait_spends_nothing`.'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 80

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 419
Exit: 1
Output:
    root = PosixPath('<tmp>/pytest-of-<user>/pytest-1538/popen-gw4/test_the_architecture_block_st0/repo')
    when = '2026-10-02T12:00:00', args = ('commit', '-q', '-m', 'ship 006-change-5')

        def _git(root: Path, *args: str, when: str | None = None) -> str:
            env = os.environ | ({"GIT_COMMITTER_DATE": when, "GIT_AUTHOR_DATE": when} if when else {})
            try:
                out = subprocess.run(
                    ["git", "-C", str(root), *args], capture_output=True, text=True, check=True, env=env
                )
            except subprocess.CalledProcessError as e:
    >           raise AssertionError(
                    f"git {' '.join(args)} exited {e.returncode}: {(e.stderr or '').strip()}"
                ) from e
    E           AssertionError: git commit -q -m ship 006-change-5 exited 128: fatal: could not parse HEAD

    tests/test_retro.py:70: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
    1 failed, 6427 passed, 76 skipped in 443.73s (0:07:23)

### Call 81

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 36.41s

### Call 82

Command:
    uv run --group dev pytest -q tests/test_unrun.py tests/test_prompts.py tests/test_modules.py tests/test_factory_loop.py::test_a_changes_verdict_with_nothing_to_change_stops_the_run tests/test_factory_loop.py::test_a_stop_names_its_way tests/test_factory_agent.py::test_a_bare_changes_is_mended_then_reasked_then_handed tests/test_factory_agent.py::test_each_mend_cause_comes_from_its_own_stop
Exit: 0
Output:
    ........................................................................ [ 25%]
    ........................................................................ [ 51%]
    ........................................................................ [ 76%]
    ..................................................................       [100%]
    282 passed in 29.99s

### Call 83

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_landing_bare_changes_is_mended_never_arbitrated tests/test_land.py::test_a_landing_unrun_pass_is_mended_not_counted tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory tests/test_machine.py::test_an_unrun_mend_holds_its_session_whole tests/test_machine.py::test_an_unrun_mend_past_its_wait_spends_nothing tests/test_machine.py::test_a_command_past_its_wait_never_runs tests/test_machine.py::test_a_command_past_a_memory_wait_says_memory
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed in 37.40s

### Call 84

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    405 files already formatted

### Call 85

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/agents/reviewer-docs.md
     M plugins/factory/agents/reviewer-security.md
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/agents/reviewer-ui.md
     M plugins/factory/agents/reviewer-ux.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M scripts/factory_records.py
     M tests/test_factory_agent.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_machine.py
     M tests/test_prompts.py
    ?? .sdlc/work/419-a-reviewer-that-could-not-run-is-asked-again/
    ?? tests/prompts/mend-no-change.txt
    ?? tests/prompts/mend-unrun.txt
    ?? tests/test_unrun.py
    2ec2289c Close 418-landing-fix-to-own-records-is-a-fix

## Run 2

Session: f46b2ac0-fba6-42b0-964f-464eecd6dbbb
Task: mend
Replaced: b7bf130099a4c9f0

### Call 1

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 26%]
    ........................................................................ [ 53%]
    ........................................................................ [ 80%]
    .....................................................                    [100%]
    269 passed in 198.34s (0:03:18)

