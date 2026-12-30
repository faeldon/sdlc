# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 394ad1fe-b2e1-4868-89c9-0ebd3072869b
Task: build

### Call 1

Command:
    ls .sdlc/work/760-a-changed-answer-waits-for-its-build && cat .sdlc/work/760-a-changed-answer-waits-for-its-build/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    1. **Ask for proof the builder had the answer.** In `unbuilt_answers()`, a default whose answer changed no
       longer clears on a `BUILT` line alone, whether from a later round, from its own round
       (`built_after_raise()`) or from a patch round. It clears on a vouched directed or answered record that names
       it, as today, or on a `BUILT` line from a done patch round whose ask record was sent it, the rule 693 already
       applies to an overturned call.
    2. **Record what a restart starts from.** `cmd_restart()` adds a line to `build/round-<R>.restart.md` naming the
       changed answers decided by then, vouched like the run's other records. A `BUILT` line in a report of round
       `<R>` or later clears an answer that line names. `read_restarts()` still reads a record without it.
    3. **Leave the other lines alone.** Kept defaults, blocking answers, looks and overturned calls keep today's
       rules and their tests.
    4. **Make the same edit in `run_records.unbuilt()`**, with the parity tests in `tests/test_modules.py` covering
       the new cases.
    5. **Tests first.** The bug's own case (D2 raised in round 1, built in round 2, then answered the other way); a
       builder's own default built in its round; a patch round not sent the answer; a restart with the answer given
       before it, and after its rebuild; and a restart record without the new line. Change what
       `test_unbuilt_answers_reads_both_halves_from_disk` pins only where the rule above changes it.
    ?? .sdlc/work/
    363ac61e Close 752-a-stopped-patch-round-says-what-it-wrote
    708f21b6 A stopped patch round says what it wrote, so a private file added later is refused
    b4a7b8c8 Close 747-a-review-leaves-the-change-and-its-records-whole

### Call 2

Command:
    grep -n "def unbuilt_answers\|def built_after_raise\|def cmd_restart\|def read_restarts\|def unbuilt\b\|def unbuilt(" plugins/factory/scripts/*.py scripts/*.py; wc -l plugins/factory/scripts/factory.py scripts/run_records.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:3570:def read_restarts(folder: Path) -> tuple[list[dict], list[str]]:
    plugins/factory/scripts/factory.py:4657:def built_after_raise(folder: Path, d: dict) -> bool:
    plugins/factory/scripts/factory.py:4720:def unbuilt_answers(root: Path, folder: Path) -> list[dict]:
    plugins/factory/scripts/factory.py:9798:def cmd_restart(root: Path, ident: str, words: str | None) -> int:
    scripts/run_records.py:1481:def unbuilt(folder: Path, ledger: Path | None = None) -> list[dict]:
       17475 plugins/factory/scripts/factory.py
        4925 scripts/run_records.py
       22400 total

### Call 3

Command:
    sed -n 4560,4860p plugins/factory/scripts/factory.py
Exit: 0
Output:
        for d in sorted(read_ledger(folder), key=lambda d: int(d["id"][1:])):
            if not d.get("version"):
                continue
            r, text = named.get(d["id"], (None, None))
            if text != d["version"]:
                found.append({"id": d["id"], "approved": d["version"], "named": text, "round": r})
        return found


    def _take_refusal(entry: dict | None, target: str, carried: set[str]) -> str | None:
        """Why `ask --take` can't put ledger line `target` back among the items (693 R11), or None:
        only a settled default or a carried one (`carried`) is taken."""
        if entry is None:
            return f"there is no {target} in decisions.md"
        if entry["kind"] == "look":
            return f"{target} is a look: decide asks it while it is open"
        if entry["kind"] == "finding":
            return f"{target} is a finding: decide shows it while it is unread"
        if entry["kind"] != "default":
            return f"{target} is blocking: decide asks it while it is open"

### Call 4

Command:
    sed -n 3530,3660p plugins/factory/scripts/factory.py
Exit: 0
Output:
        return found


    def rewrite_answers(ledger: list[dict], by: str = "person") -> list[dict]:
        """Every ledger line that changes or drops a requirement (517 R7): blocking, ticked and
        decided by `by`, the person unless asked otherwise (never superseded), its answer, before any
        ` @ <version>`, starting `change R<n> to: <words>` or `drop R<n>`. Each with `requirement`,
        `kind` (`change` or `drop`) and `words`, a change's words (a drop's are None). Only the
        person's rewrite a requirement; `rewrite` asks for autopilot's to say why it refuses."""
        found = []
        for d in ledger:
            if d["kind"] != "blocking" or d["decided_by"] != by:
                continue
            answer = answer_version(d["answer"] or "")[0]
            if m := CHANGE_ANSWER_RE.match(answer):
                found.append(d | {"requirement": m.group(1).upper(), "kind": "change",
                                  "words": m.group(2)})  # fmt: skip
            elif m := DROP_ANSWER_RE.match(answer):
                found.append(d | {"requirement": m.group(1).upper(), "kind": "drop", "words": None})
        return found

### Call 5

Command:
    sed -n 9798,9960p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def patch_short(name: str, patch: dict, check: str | None) -> tuple[str, list[str]]:
        """A patch round's short form (499 R4): the opening line naming the round and what it builds,
        its answer ids among them, and `⚠ ` no gate when the base names no round check."""
        if patch["running"]:
            return f"Yes goes on with patch round {patch['round']} on {name}, where it stopped.", []
        opening = (
            f"Yes opens patch round {patch['round']} on {name}: the builder, resumed, builds "
            f"{patch_builds(patch)}, left uncommitted with the decision and stage as they stand."
        )
        return opening, [] if check else [NO_GATE_EYE]


    @command(
        "patch",
        "open a patch round on a change at stage test, after the person's yes",
        arg("id"),
        arg("--words", help="the person's words in decisions.md (R1), if any"),
    )
    def cli_patch(root: Path, args) -> int:
        return patch_round.cmd_patch(root, args.id, args.words)

### Call 6

Command:
    sed -n 1300,1620p scripts/run_records.py; grep -n "RESTART_RE\|WORDS_RE" scripts/run_records.py plugins/factory/scripts/*.py | head -20
Exit: 0
Stages: 0 0
Output:
                seen.add(ident)
                ident = lines[ident][2]
            if ident in lines and ident != did and lines[ident][0].startswith("builder"):
                named.append(lines[ident])
        return bool(named) and all(kind == "default" and followed for _, kind, _, followed in named)


    scripts/run_records.py:71:RESTART_RE = re.compile(r"^RESTART: (decision-(\d+)\.md)\s*$")
    scripts/run_records.py:3000:    names (`RESTART_RE`). None when the folder holds no draft, spec-writer session or decision.
    scripts/run_records.py:3036:            if lines and (m := RESTART_RE.match(lines[0])):
    plugins/factory/scripts/factory.py:465:# A restart record's `WORDS:` line (its first is `run_records.RESTART_RE`'s): the person's own
    plugins/factory/scripts/factory.py:468:WORDS_RE = re.compile(r"^WORDS: (R\d+)\s*$")
    plugins/factory/scripts/factory.py:469:RESTART_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, restart\): (.+?)\s*$")
    plugins/factory/scripts/factory.py:3564:        m = RESTART_WORDS_RE.match(line)
    plugins/factory/scripts/factory.py:3583:        m = run_records.RESTART_RE.match(lines[0]) if lines else None
    plugins/factory/scripts/factory.py:3591:        words = next((w.group(1) for w in map(WORDS_RE.match, lines[1:]) if w), None)
    plugins/factory/scripts/factory.py:9874:PATCH_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, patch\): (.+?)\s*$")
    plugins/factory/scripts/landing.py:313:FIX_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, fix\): (.+?)\s*$")
    plugins/factory/scripts/landing.py:320:        m = FIX_WORDS_RE.match(line)
    plugins/factory/scripts/patch_round.py:52:        m = factory.PATCH_WORDS_RE.match(line)

### Call 7

Command:
    grep -n "def vouched\b\|def vouched(\|def vouch\|def record_directed\|def record_answer\|def directed_ids\|def answered_ids\|def _write_record\|def write_record" plugins/factory/scripts/*.py scripts/run_records.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:1946:def answered_ids(root: Path, folder: Path) -> list[str]:
    plugins/factory/scripts/factory.py:1961:def record_answer(root: Path, folder: Path, report: Path, decided: str, before: str | None) -> bool:
    plugins/factory/scripts/factory.py:2004:def directed_ids(root: Path, folder: Path, lo: int, hi: int | None = None) -> list[str]:
    plugins/factory/scripts/factory.py:2021:def record_directed(root: Path, folder: Path, n: int, ids: list[str]) -> bool:
    plugins/factory/scripts/factory.py:6169:def vouched(root: Path, folder: Path, path: Path) -> bool:
    plugins/factory/scripts/factory.py:6180:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    scripts/run_records.py:3629:def vouched_in(ledger: Path, change: str, record: str, text: str) -> bool:

### Call 8

Command:
    sed -n 1930,2045p plugins/factory/scripts/factory.py; sed -n 6120,6200p plugins/factory/scripts/factory.py
Exit: 0
Output:
        """`vouched()` for a record's `text` read from anywhere, a commit included: a ledger line
        names change `folder`, `record` (its POSIX path from the folder) and `text`'s hash."""
        where = _slot_dir(root)
        if where is None:
            return False
        try:
            want = json.loads(_ledger_line(folder.name, record, text))
            lines = (where / run_records.RECORDS_LEDGER).read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError, ValueError):
            return False
        for line in lines:
            try:
                if json.loads(line) == want:
                    return True
            except ValueError:
                continue
        return False


    def ever_vouched(root: Path, folder: Path, record: str) -> bool:

### Call 9

Command:
    grep -n "PATCH_ANSWER_RE =\|DIRECTED_RE =\|ANSWERED_RE =\|^PATCH_RECORDS\|def patch_ask_builds\|def _done_patches\|def _built_after_raise\|def newest_round" scripts/run_records.py; sed -n 60,80p scripts/run_records.py; sed -n 455,470p plugins/factory/scripts/factory.py; sed -n 2990,3060p scripts/run_records.py
Exit: 0
Output:
            text = decision if rel == DECISION_FILE else read(rel) or ""
            answer = opening(text.splitlines(), DECISION_RE)
            said = [r["text"] for r in reasons(text.splitlines())]
            said.append(reconsider_section(text) or "")
            decisions.append({
                "rel": rel,
                "escalate": bool(answer) and answer[1].group(1) == "ESCALATE",
                "said": "\n".join(said).strip(),
            })  # fmt: skip
        return {
            "draft": draft, "writer": writer, "models": sorted(models), "revisions": revisions,
            "untestable": sorted(untestable), "decisions": decisions, "restarts": restarts,
        }  # fmt: skip


    def resolved_files(text: str) -> list[str]:
        """Every file a change's `conflicts.md` (`CONFLICTS`, core's own record, which `sdlc.py
        resolve` writes) says a resolution merged, each once, in order: its `- ` lines. The one rule
        `sdlc.py`'s `conflicts_resolved()` and `pipeline_counts()` both read it by."""
        return list(dict.fromkeys(ln[2:].strip() for ln in text.splitlines() if ln.startswith("- ")))

### Call 10

Command:
    grep -n "def test_unbuilt_answers_reads_both_halves_from_disk" -A140 tests/test_factory_decisions.py | head -200
Exit: 0
Stages: 0 0
Output:
    1528-    "# Decisions\n\n"
    1529-    "- [x] D1 (builder round 1, blocking): Page at 50 or 100? Recommend 50. → decided: 100\n"
    1530-    "- [x] D2 (builder round 1, blocking): Soft delete or hard? → decided: hard\n"
    1531-    "- [x] D3 (builder round 1, blocking): Retry twice? → decided: three times\n"
    1532-    "- [x] D4 (builder round 1, blocking): Notify by mail? → decided: by text\n"
    1533-    f"- [x] D5 (security round 1, default): Guard the paths? → decided: {KEPT}\n"
    1534-    "- [x] D6 (builder round 1, default): Sort by date? Going ahead with date. → decided: by name\n"
    1535-)
    1536-
    1537-
    1538-def _raised_and_built_fixture(tmp_path: Path) -> tuple[Path, Path]:
    1539-    """Every case R28 reads (456): a line the builder raised in round 1, `BUILT` in round 1's own
    1540-    report after the line that raised it, before it, inside a fence, with no raising line, by
    1541-    another role, and raised over two lines with a `(supersedes D<n>)` default."""
    1542-    root = _change(tmp_path, stage="test")
    1543-    folder = root / ".sdlc" / "work" / NAME
    1544-    (folder / "decisions.md").write_text(RAISED_LEDGER, encoding="utf-8", newline="\n")
    1545-    _build_report(
    1546-        root, 1,
    1547-        "- BUILT: D2: hard\n",

### Call 11

Command:
    sed -n 1300,1406p tests/test_factory_decisions.py; sed -n 1546,1640p tests/test_factory_decisions.py
Exit: 0
Output:
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _round(root, 1)
        (folder / "decisions.md").write_text(
            "# Decisions\n\n"
            "- [x] D1 (code round 1, blocking): Soft delete or hard? → decided: soft\n"
            "- [x] D2 (code round 1, blocking): Page at 50 or 100? → decided: 50\n",
            encoding="utf-8", newline="\n",
        )  # fmt: skip
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8", newline="\n")
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered it."], None, None))
        for decided in ("D1", "D2"):
            code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, decided)
            assert code == 0, out
        assert not any("BUILT" in p.read_text() for p in (folder / "build").glob("round-*.md"))
        assert factory.unbuilt_answers(root, folder) == []
        with (folder / "decisions.md").open("a", encoding="utf-8", newline="\n") as f:
            f.write("- [x] D3 (approver round 2, blocking): Log it? → decided: no\n")
        intent = folder / "intent.md"

### Call 12

Command:
    grep -n "record_answer(\|record_directed(" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:1961:def record_answer(root: Path, folder: Path, report: Path, decided: str, before: str | None) -> bool:
    plugins/factory/scripts/factory.py:2021:def record_directed(root: Path, folder: Path, n: int, ids: list[str]) -> bool:
    plugins/factory/scripts/factory.py:4729:    R28); a changed answer also when a vouched directed record names it (`record_directed()`), or
    plugins/factory/scripts/factory.py:4731:    (`record_answer()`, which a first `agent --task decided` writes in its place, 456 R2): the
    plugins/factory/scripts/factory.py:13131:        out["answered"] = record_answer(root, folder, target, decided, before)
    plugins/factory/scripts/factory.py:13136:    if m and record_directed(root, folder, int(m.group(1)), sent):

### Call 13

Command:
    sed -n 13060,13145p plugins/factory/scripts/factory.py
Exit: 0
Output:
        # The reply counts only for the build its session read, as written here (581 R6).
        if reading and (why := patch_round.record_review_build(root, folder, target, reading)):
            return emit({**out, "problem": "; ".join(p for p in (why, moved) if p)}, 1)
        # A round only answers wrote is recorded, so its review reads what they changed (257).
        if task == "decided":
            out["answered"] = record_answer(root, folder, target, decided, before)
        # The directions and answers the prompt carried, recorded for the round the reply went to,
        # so the session is never sent them again (273 R3); words written mid-session wait.
        sent = state.get("directing") or []
        m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None
        if m and record_directed(root, folder, int(m.group(1)), sent):
            out["directed"] = sent
        # The off-list checks the fix was sent, told once to this session (652 R6).
        told = (state.get("off_list") or []) if task == "fix" else []
        pairs = [(c["name"], c["command"]) for c in told]
        if told and record_told(root, folder, state["round"], pairs):
            out["told"] = [c["name"] for c in told]
        # What the session ran, from its own stream, beside the reply that owes evidence for it: a
        # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).
        if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:

### Call 14

Command:
    grep -n '"directing"\|directing\b' plugins/factory/scripts/factory.py | head -20
Exit: 0
Stages: 0 0
Output:
    13134:    sent = state.get("directing") or []

### Call 15

Command:
    grep -n 'directing' plugins/factory/scripts/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:13134:    sent = state.get("directing") or []
    plugins/factory/scripts/run_state.py:309:    out["directing"] = [d["id"] for d in out["directions"]] + [a["id"] for a in out["again"]]
    plugins/factory/scripts/run_state.py:465:    elif unreviewed and out["directing"] and not (gate and gate["current"] == "FAIL"):
    plugins/factory/scripts/run_state.py:496:    elif out["directing"]:

### Call 16

Command:
    sed -n 270,315p plugins/factory/scripts/run_state.py
Exit: 0
Output:
            number = folder.name.split("-", 1)[0]
            problems.append(
                f"build/round-{built}.md was written after decision.md, with no gate or reviewer "
                f"after it: ship it by hand with /sdlc:ship {number}, which reviews the change afresh"
            )
        gate, out["gate_why"] = _gate_state(root, folder, built) if built else (None, None)
        out["gate"] = gate
        # The person's directions the builder's session hasn't been sent (273 R2, R3): a restart
        # starts a fresh session, an upgrade resumes the same one.
        session = restart["round"] if restart else 1
        sent = set(factory.directed_ids(root, folder, session))
        out["directions"] = [d for d in factory.read_directions(folder) if d["id"] not in sent]
        out["again"] = _reanswered(root, folder, ledger, built) if unreviewed else []
        out["directing"] = [d["id"] for d in out["directions"]] + [a["id"] for a in out["again"]]
        # The checks the precheck would hold, untold to this session (652 R5).
        out["off_list"] = _off_list(root, folder, built, session) if unreviewed else []
        if gate and unreviewed and gate["current"] == "FAIL" and gate["fails"] > factory.GATE_FIXES:
            problems.append(
                f"the gate failed {gate['fails']} times in round {built}: exit {gate['exit']}"
            )

### Call 17

Command:
    grep -n "def _reanswered" -A40 plugins/factory/scripts/run_state.py
Exit: 0
Output:
    552-
    553-def _off_list(root: Path, folder: Path, built: int, session: int) -> list[dict]:
    554-    """The checks round `built`'s vouched off-list record names (`factory.off_list_path()`, 652
    555-    R5), each `{"name", "command", "why"}`, but those a vouched told line of the builder's session,
    556-    from round `session` on, names by name and command: a restart's fresh session is told again.
    557-    [] with no record, or one the ledger doesn't vouch for; a line that won't parse is skipped."""
    558-    path = factory.off_list_path(folder, built)
    559-    if not path.is_file() or not factory.vouched(root, folder, path):
    560-        return []
    561-    told_path = folder / factory.CHECKS_TOLD
    562-    told = set()
    563-    if factory.vouched(root, folder, told_path):
    564-        for line in told_path.read_text(encoding="utf-8").splitlines():
    565-            if (m := factory.TOLD_RE.match(line)) and int(m.group(1)) >= session:
    566-                told.add(m.group(2))
    567-    found = []
    568-    for line in path.read_text(encoding="utf-8").splitlines():
    569-        try:
    570-            check = json.loads(line)
    571-            name, command, why = str(check["name"]), str(check["command"]), str(check["why"])

### Call 18

Command:
    grep -rn "task decided\|--task decided" plugins/factory/skills plugins/factory/README.md | head; grep -n "def _decided_task\|task == \"decided\"" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/skills/build/answers.md:49:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py move <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
    plugins/factory/skills/build/answers.md:55:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py amend <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
    plugins/factory/skills/build/answers.md:61:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rewrite <NNN> && uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D>
    plugins/factory/skills/build/SKILL.md:385:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task decided --decision <D1>
    plugins/factory/README.md:924:- **An answer's round reads what the answer changed.** When `agent --task decided` writes a
    plugins/factory/README.md:1202:  answer already written stays in the ledger unbuilt, since `agent --task decided` refuses once
    plugins/factory/README.md:2238:session, start and, for `--task decided`, the decision it answers), for as long as its `claude`
    12249:    if task == "decided":
    12775:    if task == "decided" and not decided:
    13130:    if task == "decided":

### Call 19

Command:
    sed -n 370,400p plugins/factory/skills/build/SKILL.md; sed -n 12240,12275p plugins/factory/scripts/factory.py; sed -n 12770,12800p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return emit({"refusals": [why]}, 1)
        planned = _task(root, folder, state, task, role, decided, revise, recheck)
        if isinstance(planned, str):
            return emit({"refusals": [planned]}, 1)
        prompt, target, append = planned
        # A build whose last session failed and filed no report resumes it, once a round (643).
        again = task == "build" and report_again(root, folder, state)
        # A mend's causes are the stop it answers, read before its session changes the reply (290).
        mending = task in ("mend", "land-mend", REASK, "land-reask", "patch-mend")
        # The patch round a patch task works on (456).
        patching = (patch_state(root, folder) or {}).get("round") if task in PATCH_TASKS else None
        if mending:
            causes = mend_causes(role, mend_problems(root, folder, cfg, state, task, target))
        # A mend or reask of a reply whose session couldn't run its commands holds its session whole,
        # so it waits for room and none of its commands can be refused for it (419 R11).
        starved = (
            mending
            and role in run_records.REVIEWERS
            and target.relative_to(folder).as_posix() in unrun_replies(root, folder)[0]
        )

### Call 20

Command:
    grep -n "unbuilt" tests/test_modules.py | head -40
Exit: 0
Stages: 0 0
Output:
    3770:    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    3771:    assert [u["id"] for u in records.unbuilt(folder)] == ["D1", "D4"]
    3778:    """649: core's `unbuilt()` reads a reviewer's default naming a builder default the build
    3779:    follows as built, and every other echo case as `factory.py`'s `unbuilt_answers()` does, with
    3789:        assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder), name
    3790:        assert records.unbuilt(folder) == factory.unbuilt_answers(root, folder), name
    3791:    assert [u["id"] for u in records.unbuilt(folder)] == [
    3849:def test_core_reads_unbuilt_answers_as_the_factory_does(tmp_path, capsys, monkeypatch) -> None:
    3850:    """456 R4: `run_records.unbuilt()` reads the R1, R2 and R28 fixtures as `factory.py`'s
    3851:    `unbuilt_answers()` does, with the records ledger; with none, no directed or answered record or
    3857:    records = _load("run_records_unbuilt_pin", RECORDS_PY)
    3858:    root, folder = decisions._unbuilt_fixture(tmp_path / "r1")
    3860:    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    3861:    without = {u["id"] for u in records.unbuilt(folder)}
    3863:    assert without - {u["id"] for u in factory.unbuilt_answers(root, folder)} == {"D6", "D9", "D18"}
    3868:    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    3869:    assert records.unbuilt(folder) == factory.unbuilt_answers(root, folder)
    3870:    assert [u["id"] for u in records.unbuilt(folder)] == ["D2", "D3", "D4", "D5"]
    3878:    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    3879:    assert [u["id"] for u in records.unbuilt(folder, ledger)] == ["D3"]

### Call 21

Command:
    sed -n 3795,3900p tests/test_modules.py; grep -n "^def _change\|^def _build_report\|^def _answer\b\|^def _answer(\|^NAME\|^def _round(" tests/test_factory_decisions.py tests/factory_helpers.py 2>/dev/null; ls tests | head -80
Exit: 0
Stages: 0 0
Output:
    test_fake_gh.py
    test_feature_map.py
    test_findings.py
    test_folder_ignores.py
    test_function_heat.py
    test_gate_queue.py
    test_git_harness.py
    test_git_reads.py
    test_git_template.py
    test_groom.py
    test_groups.py
    test_hand_gate.py
    test_harness.py
    test_holding.py
    test_host_cases.py
    test_impact_gate.py
    test_inbox.py
    test_indicators.py
    test_intake.py
    test_land_base.py

### Call 22

Command:
    grep -rn "cmd_restart\|restart.md" tests/*.py | head -30; sed -n 120,240p tests/factory_helpers.py; sed -n 1225,1245p tests/test_factory_decisions.py
Exit: 0
Output:
    @pytest.mark.parametrize("stage", ["build", "design", "shipped"])
    def test_ask_refuses_a_change_not_at_test(tmp_path, capsys, stage) -> None:
        """137 R13: a run still building asks its own blocking decisions, through the supervisor."""
        root = _weighed(tmp_path, capsys, stage=stage)
        code, out = _run(capsys, factory.cmd_ask, root, "008", None)
        assert code == 1 and "stage: test" in out["refusals"][0], out


    def _answer(root: Path, ident: str, answer: str) -> None:
        path = root / ".sdlc" / "work" / NAME / "decisions.md"
        lines = path.read_text(encoding="utf-8").splitlines()
        lines = [
            "- [x]" + ln[5:] + factory.run_records.DECIDED + answer
            if ln.startswith(f"- [ ] {ident} ")
            else ln
            for ln in lines
        ]
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")

### Call 23

Command:
    sed -n 340,390p tests/factory_helpers.py; sed -n 1815,1860p tests/test_factory_decisions.py; sed -n 1970,1990p tests/test_factory_decisions.py; sed -n 2050,2065p tests/test_factory_decisions.py
Exit: 0
Output:
    def test_the_round_limit_counts_from_the_restart(tmp_path, capsys) -> None:
        """R7: escalated at round 3 of 3, restarted, round 4 with a kept change is a rework."""
            ("RESTART: decision-7.md\n", "decision-7.md, which doesn't exist"),
            ("RESTART: decision-1.md\nWORDS: R3\n", "R3"),
        ],
    )
    def test_a_bad_restart_record_stops_the_run(tmp_path, capsys, record, problem) -> None:
        """R10."""
        root = _change(tmp_path, 2, "test")
        folder = _escalated(root)
        _restart(root, capsys)
        (folder / "build" / "round-4.restart.md").write_text(record, encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"]) == ("stop", "rerun")
        assert any(problem in p for p in out["problems"]), out["problems"]


    def test_a_restarted_change_is_not_ready(tmp_path, capsys) -> None:

### Call 24

Command:
    sed -n 1,60p tests/test_factory_decisions.py | grep -n "import\|from" ; grep -n "^SLOW_GATE_STEPS" tests/test_factory_decisions.py
Exit: 0
Output:
    9:from __future__ import annotations
    11:import json
    12:import os
    13:import re
    14:import subprocess
    15:import sys
    16:from contextlib import suppress
    17:from pathlib import Path
    19:import in_process
    20:import pytest
    21:from factory_helpers import (
    1575:SLOW_GATE_STEPS = (

### Call 25

Command:
    sed -n 19,40p tests/test_factory_decisions.py; grep -n "^def _escalated\|^def _restart\|_escalated,\|_restart," tests/test_factory_decisions.py | head
Exit: 0
Stages: 0 0
Output:
        NAME,
        RECONSIDERED,
        UPGRADE_LINE,
        UPGRADE_Q,
        _build_report,
        _change,
        _escalated,
        _fields,
        _gate,
        _gate_config,
        _git,
        _head,
        _main_moves,
        _record,
        _restart,
        _review,
    31:    _escalated,
    39:    _restart,
    1636:def _restarted_with_answers(tmp_path: Path, capsys) -> tuple[Path, Path]:
    2538:def _escalated_for(tmp_path: Path, capsys, *reasons: str) -> Path:

### Call 26

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "changed_default or restart_records_the_changed or vouches_no_answer" 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
            """760: a restart record from before its `ANSWER:` lines, or one the ledger doesn't vouch for,
            still reads, and builds no changed default."""
            root, folder = _restarted_with_answers(tmp_path, capsys)
            (folder / "build" / "round-4.restart.md").write_text(record, encoding="utf-8", newline="\n")
            assert factory.read_restarts(folder)[1] == []
            _build_report(root, 4, "- BUILT: D1: by name\n")
    >       assert [u["id"] for u in factory.unbuilt_answers(root, folder)] == ["D1"]
    E       AssertionError: assert [] == ['D1']
    E
    E         Right contains one more item: 'D1'
    E         Use -v to get more diff

    tests/test_factory_decisions.py:1686: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_a_changed_default_waits_for_a_build_sent_its_answer
    FAILED tests/test_factory_decisions.py::test_a_changed_default_is_built_only_by_a_patch_round_sent_it
    FAILED tests/test_factory_decisions.py::test_a_restart_records_the_changed_answers_it_starts_from
    FAILED tests/test_factory_decisions.py::test_a_restart_record_that_vouches_no_answer_builds_none[written-before-760]
    FAILED tests/test_factory_decisions.py::test_a_restart_record_that_vouches_no_answer_builds_none[unvouched]
    5 failed, 1 passed, 235 deselected in 1.47s

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''        words = next((w.group(1) for w in map(WORDS_RE.match, lines[1:]) if w), None)
            if words and read_restart_words(folder, words) is None:'''
    new = '''        words = next((w.group(1) for w in map(WORDS_RE.match, lines[1:]) if w), None)
            answers = [a.group(1) for a in map(run_records.PATCH_ANSWER_RE.match, lines[1:]) if a]
            if words and read_restart_words(folder, words) is None:'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''        found.append({"round": n, "archive": archive, "words": words, "record": where})'''
    new = '''        found.append(
                {"round": n, "archive": archive, "words": words, "answers": answers, "record": where}
            )'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    """Every restart record, `build/round-<R>.restart.md`, oldest first, as its round, the archived
        decision it names, the id of the person's words (or None) and its own path in the folder; and'''
    new = '''    """Every restart record, `build/round-<R>.restart.md`, oldest first, as its round, the archived
        decision it names, the id of the person's words (or None), the changed defaults it starts from
        (its `ANSWER: D<n>` lines, `changed_default()`, 760; none in a record from before them) and its
        own path in the folder; and'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''        body = f"RESTART: {restart['archive']}\\n" + (f"WORDS: {words}\\n" if words else "")
            record.write_text(body, encoding="utf-8", newline="\\n")'''
    new = '''        body = f"RESTART: {restart['archive']}\\n" + (f"WORDS: {words}\\n" if words else "")
            body += "".join(f"ANSWER: {d['id']}\\n" for d in read_ledger(folder) if changed_default(d))
            try:
                _vouch(root, folder, record, body)
            except OSError as e:
                return emit({"refusals": [f"couldn't vouch for the restart record: {e}"]}, 1)
            record.write_text(body, encoding="utf-8", newline="\\n")'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    `decision-<n>.md`, byte for byte, then `stage: build`. With `words`, the id of the person's
        `(person, restart)` line in `decisions.md`, named in the record. Writes only the change's'''
    new = '''    `decision-<n>.md`, byte for byte, then `stage: build`. With `words`, the id of the person's
        `(person, restart)` line in `decisions.md`, named in the record, as is each changed default
        decided by then (`changed_default()`, 760), the record vouched before it is written. Writes
        only the change's'''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''def unbuilt_answers(root: Path, folder: Path) -> list[dict]:'''
    new = '''def changed_default(d: dict) -> bool:
        """Whether ledger line `d` is a default the person or autopilot answered the other way (760):
        decided, its words (any ` @ <version>` dropped) neither `KEPT_ANSWER` nor `CONFIRMED`, and no
        settled call overturned, which keeps 693's rule."""
        return (
            d["kind"] == "default"
            and d["decided"]
            and not d.get("overturned")
            and answer_version(d["answer"] or "")[0]
            not in (run_records.KEPT_ANSWER, run_records.CONFIRMED)
        )


    def restart_answers(root: Path, folder: Path) -> list[tuple[int, set[str]]]:
        """Each restart record the records ledger vouches for, as its round and the changed defaults
        it names (`read_restarts()`, 760): what that restart's rebuild started from."""
        return [
            (r["round"], set(r["answers"]))
            for r in read_restarts(folder)[0]
            if vouched(root, folder, folder / r["record"])
        ]


    def unbuilt_answers(root: Path, folder: Path) -> list[dict]:'''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''    A settled call the person overturned (`overturned`, 693 R14) is a changed answer built only by
        a done patch round whose ask record was sent it and whose report says `- BUILT:` for it.
        Each as `{id, source, question, why}`, `why` `changed` or `kept`, in id order."""'''
    new = '''    A settled call the person overturned (`overturned`, 693 R14) is a changed answer built only by
        a done patch round whose ask record was sent it and whose report says `- BUILT:` for it.
        A changed default (`changed_default()`, 760), whoever raised it, is built by no `BUILT` line
        alone, since one may say the default was built: only by a vouched directed or answered
        record, a done patch round sent it whose report says `- BUILT:` for it, or a `BUILT` line of
        a round from a vouched restart record naming it on (`restart_answers()`).
        Each as `{id, source, question, why}`, `why` `changed` or `kept`, in id order."""'''
    assert s.count(old) == 1; s = s.replace(old, new)

    old = '''        # A source naming no round (a supervisor's) reads as round 0: any `- BUILT:` line counts.
            raised = re.search(r"round (\\d+)$", d["source"])
            if rounds.get(d["id"], 0) > (int(raised.group(1)) if raised else 0) or d["id"] in patched:
                continue
            if built_after_raise(folder, d):
                continue
            if why == "changed":'''
    new = '''        if changed_default(d):
                # A `BUILT` line may say the default was built, not the answer (760): it counts only
                # from a round a builder had the answer in.
                if d["id"] in patched and d["id"] in sent:
                    continue
                restarts = restart_answers(root, folder) if restarts is None else restarts
                if any(d["id"] in ids and rounds.get(d["id"], 0) >= r for r, ids in restarts):
                    continue
            else:
                # A source naming no round (a supervisor's) reads as round 0: any `- BUILT:` counts.
                raised = re.search(r"round (\\d+)$", d["source"])
                if rounds.get(d["id"], 0) > (int(raised.group(1)) if raised else 0):
                    continue
                if d["id"] in patched or built_after_raise(folder, d):
                    continue
            if why == "changed":'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    directed: set[str] | None = None
        found = []
        looked = {r["text"] for r in escalation_reasons(folder) if r["kind"] == "look"}'''
    new = '''    directed: set[str] | None = None
        restarts: list[tuple[int, set[str]]] | None = None
        found = []
        looked = {r["text"] for r in escalation_reasons(folder) if r["kind"] == "look"}'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "changed_default or restart_records_the_changed or vouches_no_answer" 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_factory_decisions.py:1686: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_a_restart_record_that_vouches_no_answer_builds_none[unvouched]
    1 failed, 5 passed, 235 deselected in 0.82s

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    s = p.read_text()
    old = '''    ["RESTART: decision-1.md\\n", "RESTART: decision-1.md\\nANSWER: D1\\n"],
        ids=["written-before-760", "unvouched"],'''
    new = '''    ["RESTART: decision-1.md\\n", "RESTART: decision-1.md\\nANSWER: D1\\nANSWER: D2\\n"],
        ids=["written-before-760", "edited-by-hand"],'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py -n 4 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
                ("D2", "changed"),  # BUILT before the line that raised it
                ("D3", "changed"),  # no line in round 1's report raised it
                ("D4", "changed"),  # BUILT only inside a fence
                ("D5", "kept"),  # a reviewer raised it: only a later round's BUILT counts
            ], got
    E       AssertionError: [('D2', 'changed'), ('D3', 'changed'), ('D4', 'changed'), ('D5', 'kept'), ('D6', 'changed')]
    E       assert [('D2', 'chan...', 'changed')] == [('D2', 'chan...'D5', 'kept')]
    E
    E         Left contains one more item: ('D6', 'changed')
    E         Use -v to get more diff

    tests/test_factory_decisions.py:1567: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_a_built_line_after_the_raise_in_its_own_round_counts
    1 failed, 240 passed in 14.76s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_decisions.py")
    s = p.read_text()
    old = '''    raising line in that report, or for a line another role raised doesn't."""
        root, folder = _raised_and_built_fixture(tmp_path)'''
    new = '''    raising line in that report, or for a line another role raised doesn't. 760: nor for a
        default answered the other way, whose `BUILT` line may say the default was built."""
        root, folder = _raised_and_built_fixture(tmp_path)'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''        ("D5", "kept"),  # a reviewer raised it: only a later round's BUILT counts
        ], got'''
    new = '''        ("D5", "kept"),  # a reviewer raised it: only a later round's BUILT counts
            ("D6", "changed"),  # a default answered otherwise: no BUILT line alone builds it (760)
        ], got'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "D6: by name\|raised over two lines" tests/test_factory_decisions.py | head
Exit: 0
Stages: 0 0
Output:
    1541:    another role, and raised over two lines with a `(supersedes D<n>)` default."""
    1555:        "- BUILT: D3: three times\n- BUILT: D5: guarded\n- BUILT: D6: by name\n",

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    s = p.read_text()
    old = '''def unbuilt(folder: Path, ledger: Path | None = None) -> list[dict]:'''
    new = '''def _restart_answers(folder: Path, ledger: Path | None) -> list[tuple[int, set[str]]]:
        """Each restart record `ledger` vouches for, as its round and the changed defaults its
        `ANSWER:` lines name: a copy of `factory.py`'s `restart_answers()` (760), none with no
        ledger."""
        found = []
        for path in (folder / "build").glob("round-*.restart.md"):
            n = path.name[len("round-") : -len(".restart.md")]
            text = _vouched_record(folder, f"build/{path.name}", ledger) if n.isdigit() else None
            lines = (text or "").splitlines()
            if lines and RESTART_RE.match(lines[0]):
                ids = {a.group(1) for a in map(PATCH_ANSWER_RE.match, lines[1:]) if a}
                found.append((int(n), ids))
        return found


    def unbuilt(folder: Path, ledger: Path | None = None) -> list[dict]:'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    person overturned is changed until a done patch round sent it builds it (693 R14). Each `{id,
        source, question, why}`."""'''
    new = '''    person overturned is changed until a done patch round sent it builds it (693 R14), and a
        default answered the other way is built by no `BUILT` line alone (760): only a directed or
        answered record, a done patch round sent it, or a round from a restart record naming it on
        (`_restart_answers()`), each vouched. Each `{id, source, question, why}`."""'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    sent: set[str] | None = None
        found = []
        # A current look answered `fix:` (465 R8)'''
    new = '''    sent: set[str] | None = None
        restarts: list[tuple[int, set[str]]] | None = None
        found = []
        # A current look answered `fix:` (465 R8)'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''        raised = re.search(r"round (\\d+)$", source)
            if rounds.get(m.group(2), 0) > (int(raised.group(1)) if raised else 0):
                continue
            if m.group(2) in patched:
                continue
            if _built_after_raise(folder, m.group(2), source, m.group(4), rest.strip()):
                continue
            if why == "changed":'''
    new = '''        if m.group(4) == "default" and why == "changed":
                # A `BUILT` line may say the default was built, not the answer (760).
                if m.group(2) in patched and m.group(2) in to_patch:
                    continue
                restarts = _restart_answers(folder, ledger) if restarts is None else restarts
                if any(m.group(2) in ids and rounds.get(m.group(2), 0) >= r for r, ids in restarts):
                    continue
            else:
                raised = re.search(r"round (\\d+)$", source)
                if rounds.get(m.group(2), 0) > (int(raised.group(1)) if raised else 0):
                    continue
                if m.group(2) in patched:
                    continue
                if _built_after_raise(folder, m.group(2), source, m.group(4), rest.strip()):
                    continue
            if why == "changed":'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "^PATCH_ANSWER_RE\|^RESTART_RE" scripts/run_records.py
Exit: 0
Output:
    71:RESTART_RE = re.compile(r"^RESTART: (decision-(\d+)\.md)\s*$")
    1244:PATCH_ANSWER_RE = re.compile(r"^ANSWER: (D\d+)\s*$")

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    old = '''    assert [u["id"] for u in records.unbuilt(folder)] == ["D2", "D3", "D4", "D5"]
    '''
    new = '''    assert [u["id"] for u in records.unbuilt(folder)] == ["D2", "D3", "D4", "D5", "D6"]
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''def _reached_from(path: Path, entry: str) -> dict[str, ast.AST]:'''
    new = '''def test_core_reads_a_changed_default_as_the_factory_does(tmp_path, capsys) -> None:
        """760: `run_records.unbuilt()` reads a default answered the other way as `factory.py`'s
        `unbuilt_answers()` does: built in its own round and a later one, by a patch round not sent
        it and one sent it, by a restart that names it and an answer given after it, and on a restart
        record written before its `ANSWER:` lines; with no ledger, no record builds it."""
        import test_factory_decisions as decisions
        from factory_helpers import NAME, _build_report, factory

        records = _load("run_records_changed_default", RECORDS_PY)

        def agree(root: Path, folder: Path, want: list[str]) -> None:
            ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
            assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
            assert [u["id"] for u in records.unbuilt(folder, ledger)] == want

        root, folder = decisions._changed_default_fixture(tmp_path / "built")
        agree(root, folder, ["D1", "D2"])
        decisions._patched(root, folder, 1, "DIRECTION: R1\\n", "- BUILT: D2: open\\n")
        agree(root, folder, ["D1", "D2"])
        decisions._patched(root, folder, 2, "ANSWER: D2\\n", "- BUILT: D2: open\\n")
        agree(root, folder, ["D1"])
        assert [u["id"] for u in records.unbuilt(folder)] == ["D1", "D2"], "no ledger: no patch"

        root, folder = decisions._restarted_with_answers(tmp_path / "restart", capsys)
        agree(root, folder, ["D1"])
        _build_report(root, 4, "- BUILT: D1: by name\\n")
        agree(root, folder, [])
        assert [u["id"] for u in records.unbuilt(folder)] == ["D1"], "no ledger: no restart record"
        path = folder / "decisions.md"
        path.write_text(
            path.read_text(encoding="utf-8")
            + "- [x] D3 (code round 4, default): Wrap it? Assuming yes. → decided: no\\n",
            encoding="utf-8",
        )
        _build_report(root, 5, "- BUILT: D3: unwrapped\\n")
        agree(root, folder, ["D3"])
        (folder / "build" / "round-4.restart.md").write_text("RESTART: decision-1.md\\n")
        agree(root, folder, ["D1", "D3"])
        assert folder.name == NAME


    def _reached_from(path: Path, entry: str) -> dict[str, ast.AST]:'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "unbuilt or changed_default" tests/test_factory_decisions.py -n 4 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 0.95s

### Call 32

Command:
    echo "cpus=$SDLC_CPUS"; grep -n "        if changed_default(d):" plugins/factory/scripts/factory.py
Exit: 0
Output:
    cpus=1
    4808:        if changed_default(d):

### Call 33

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "test_a_changed_default_waits_for_a_build_sent_its_answer or test_a_restart_record_that_vouches_no_answer" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert [] == [('D1', 'chan...', 'changed')]
    E       AssertionError: assert [] == ['D1']
    E       AssertionError: assert [] == ['D1']
    3 failed, 238 deselected in 0.60s

### Call 34

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "test_a_changed_default_is_built_only_by_a_patch_round_sent_it" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [] == ['D1', 'D2']
    1 failed, 240 deselected in 1.00s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "test_a_restart_records_the_changed_answers_it_starts_from" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'RESTART: decision-1.md\n' == 'RESTART: dec...nANSWER: D1\n'
    1 failed, 240 deselected in 0.39s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "test_a_restart_records_the_changed_answers_it_starts_from or vouches_no_answer" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [] == ['D3']
    1 failed, 2 passed, 238 deselected in 0.64s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "test_a_restart_records_the_changed_answers_it_starts_from" 2>&1 | grep -E "^E  .*assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [] == ['D1']
    1 failed, 240 deselected in 0.37s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "vouches_no_answer" 2>&1 | grep -E "^E  .*assert|passed|failed|^FAILED" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [] == ['D1']
    FAILED tests/test_factory_decisions.py::test_a_restart_record_that_vouches_no_answer_builds_none[edited-by-hand]
    1 failed, 1 passed, 239 deselected in 0.49s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "test_core_reads_a_changed_default_as_the_factory_does" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [] == [{'id': 'D1',...': 'changed'}]
    1 failed, 235 deselected in 0.32s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "test_core_reads_a_changed_default_as_the_factory_does" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [] == [{'id': 'D3',...': 'changed'}]
    1 failed, 235 deselected in 0.34s

### Call 41

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_modules.py tests/test_factory_loop.py tests/test_factory_depth.py tests/test_board.py tests/test_stage_lifecycle.py tests/test_train_lifecycle.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_board.py::test_unbuilt_answers_send_a_ready_and_an_escalate_to_needs_you
    FAILED tests/test_board.py::test_the_card_names_its_unbuilt_answers - Asserti...
    FAILED tests/test_board.py::test_each_state_has_its_row_from_the_runs_files
    ERROR tests/test_train_lifecycle.py::test_the_trains_state_is_read_from_its_file_and_its_lock[None]
    ERROR tests/test_train_lifecycle.py::test_the_trains_state_is_read_from_its_file_and_its_lock[under way]
    ERROR tests/test_train_lifecycle.py::test_the_trains_state_is_read_from_its_file_and_its_lock[running]
    ERROR tests/test_train_lifecycle.py::test_a_changes_state_is_read_from_the_trains_file[None]
    ERROR tests/test_train_lifecycle.py::test_a_changes_state_is_read_from_the_trains_file[live]
    ERROR tests/test_train_lifecycle.py::test_a_changes_state_is_read_from_the_trains_file[proposed]
    ERROR tests/test_train_lifecycle.py::test_a_changes_state_is_read_from_the_trains_file[landed]
    ERROR tests/test_train_lifecycle.py::test_a_changes_state_is_read_from_the_trains_file[ejected]
    ERROR tests/test_train_lifecycle.py::test_each_command_makes_the_trains_declared_moves_and_no_other
    ERROR tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
    ERROR tests/test_train_lifecycle.py::test_a_train_begins_only_in_the_states_the_table_lets_it
    14 failed, 1601 passed, 87 skipped, 11 errors in 230.00s (0:03:50)

### Call 42

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_modules.py tests/test_factory_loop.py tests/test_factory_depth.py tests/test_board.py tests/test_stage_lifecycle.py tests/test_train_lifecycle.py --lf 2>&1 | grep -E "^(FAILED|ERROR)|^E  " | head -40
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 1 == 0
    E        +  where 1 = <function cmd_train at 0x10bb5fce0>(PosixPath('<tmp>/pytest-of-<user>/pytest-6686/popen-gw0/trains0/begun'), begin=['001', '002'], by='auto')
    E        +    where <function cmd_train at 0x10bb5fce0> = <module 'factory_train' from '<path-to-clone>/.claude/worktrees/760-a-changed-answer-waits-for-its-build/plugins/factory/scripts/train.py'>.cmd_train
    E        +      where <module 'factory_train' from '<path-to-clone>/.claude/worktrees/760-a-changed-answer-waits-for-its-build/plugins/factory/scripts/train.py'> = factory.train
    E       AssertionError: assert 1 == 0
    E        +  where 1 = <function cmd_train at 0x10bb5fce0>(PosixPath('<tmp>/pytest-of-<user>/pytest-6686/popen-gw0/trains0/begun'), begin=['001', '002'], by='auto')
    E        +    where <function cmd_train at 0x10bb5fce0> = <module 'factory_train' from '<path-to-clone>/.claude/worktrees/760-a-changed-answer-waits-for-its-build/plugins/factory/scripts/train.py'>.cmd_train
    E        +      where <module 'factory_train' from '<path-to-clone>/.claude/worktrees/760-a-changed-answer-waits-for-its-build/plugins/factory/scripts/train.py'> = factory.train
    E       AssertionError: assert 1 == 0
    E        +  where 1 = <function cmd_train at 0x10bb5fce0>(PosixPath('<tmp>/pytest-of-<user>/pytest-6686/popen-gw0/trains0/begun'), begin=['001', '002'], by='auto')
    E        +    where <function cmd_train at 0x10bb5fce0> = <module 'factory_train' from '<path-to-clone>/.claude/worktrees/760-a-changed-answer-waits-for-its-build/plugins/factory/scripts/train.py'>.cmd_train
    E        +      where <module 'factory_train' from '<path-to-clone>/.claude/worktrees/760-a-changed-answer-waits-for-its-build/plugins/factory/scripts/train.py'> = factory.train
    E       AssertionError: assert 1 == 0
    E        +  where 1 = <function cmd_train at 0x10bb5fce0>(PosixPath('<tmp>/pytest-of-<user>/pytest-6686/popen-gw0/trains0/begun'), begin=['001', '002'], by='auto')
    E        +    where <function cmd_train at 0x10bb5fce0> = <module 'factory_train' from '<path-to-clone>/.claude/worktrees/760-a-changed-answer-waits-for-its-build/plugins/factory/scripts/train.py'>.cmd_train
    E        +      where <module 'factory_train' from '<path-to-clone>/.claude/worktrees/760-a-changed-answer-waits-for-its-build/plugins/factory/scripts/train.py'> = factory.train
    E       AssertionError: assert 1 == 0
    E        +  where 1 = <function cmd_train at 0x10bb5fce0>(PosixPath('<tmp>/pytest-of-<user>/pytest-6686/popen-gw0/trains0/begun'), begin=['001', '002'], by='auto')
    E        +    where <function cmd_train at 0x10bb5fce0> = <module 'factory_train' from '<path-to-clone>/.claude/worktrees/760-a-changed-answer-waits-for-its-build/plugins/factory/scripts/train.py'>.cmd_train
    E        +      where <module 'factory_train' from '<path-to-clone>/.claude/worktrees/760-a-changed-answer-waits-for-its-build/plugins/factory/scripts/train.py'> = factory.train

### Call 43

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py -x -k "test_a_train_begins_only" 2>&1 | grep -iE "refus|Captured|\{" | head -10; uv run --group dev pytest -q tests/test_board.py -k "unbuilt_answers_send_a_ready or card_names_its_unbuilt or each_state_has_its_row" 2>&1 | grep -E "^E  " | head -20
Exit: 0
Stages: 1 0 0
Output:
    ---------------------------- Captured stdout setup -----------------------------
    {
      "refusals": [
    E           AssertionError: ['build answers D2, D12']
    E           assert ['build answers D2, D12'] == ['build answers D12']
    E
    E             At index 0 diff: 'build answers D2, D12' != 'build answers D12'
    E             Use -v to get more diff
    E       AssertionError: assert ('Answers not..., 'needs-you') == (None, [], 'ready')
    E
    E         At index 0 diff: 'Answers not built · build it first' != None
    E         Use -v to get more diff
    E       AssertionError: {'053-ready-row': ('wrench', 'Answers not built · build it first'), '054-esc-row': ('flag', 'Escalated · answer D3 · 1 more')}
    E       assert {'053-ready-r...D3 · 1 more')} == {'053-ready-r...· answer D3')}
    E
    E         Omitting 1 identical items, use -vv to show
    E         Differing items:
    E         {'054-esc-row': ('flag', 'Escalated · answer D3 · 1 more')} != {'054-esc-row': ('flag', 'Escalated · answer D3')}
    E         Use -v to get more diff

### Call 44

Command:
    uv run --group dev pytest -q tests/test_train_lifecycle.py -x -k "test_a_train_begins_only" 2>&1 | grep -A6 '"refusals"' | head -10; grep -n "def test_unbuilt_answers_send_a_ready_and_an_escalate_to_needs_you\|def test_the_card_names_its_unbuilt_answers\|def test_each_state_has_its_row_from_the_runs_files" tests/test_board.py
Exit: 0
Output:
      "refusals": [
        "train --begin --by auto lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"
      ]
    }
    =========================== short test summary info ============================
    ERROR tests/test_train_lifecycle.py::test_a_train_begins_only_in_the_states_the_table_lets_it
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    8114:def test_unbuilt_answers_send_a_ready_and_an_escalate_to_needs_you(
    8154:def test_the_card_names_its_unbuilt_answers(repo) -> None:
    8280:def test_each_state_has_its_row_from_the_runs_files(repo) -> None:

### Call 45

Command:
    sed -n 8060,8330p tests/test_board.py
Exit: 0
Output:
                        land_stop={"after": "gate", "problems": []},
                        problems=["notes.md couldn't be read: x"])  # fmt: skip
        assert stop["yours"]["words"] == "Landing stopped at gate · fix it, then land again · 1 more"
        patch = _decided(stage="test", decision="READY", unbuilt=UNBUILT,
                         patch={"state": "stopped", "round": 1, "why": "the gate was red"})  # fmt: skip
        assert patch["yours"]["words"] == "Answers not built · build it first · 1 more"
        other = _decided(stopped=STOP, pending=[{"id": "D1", "text": "30 or 90 days?"}],
                         findings=[{"id": "D2", "by": "code round 1", "text": "x"}])  # fmt: skip
        # A finding is no need (479 R1): the words name every need, and never the finding.
        words = other["yours"]["words"]
        assert words == "stopped: fix its cause and rerun · decide D1", words


    @pytest.mark.portable
    def test_the_path_badge_reads_the_happy_path_or_a_detour() -> None:
        """457 R4: a factory run at `test` with a decision and no stopped landing reads `straight` for
        a READY, its defaults assumed or a finding open, and `detour` for an ESCALATE, open or
        answered, or an answer not built; none for a stopped landing, a hand-built change, a stop at
        `build` or a stalled card."""
        paths = {

### Call 46

Command:
    grep -n "^TICKED\|^def _patched\|^def _escalated" -A14 tests/test_board.py | head -60
Exit: 0
Stages: 0 0
Output:
    1749-    pending decision the person has moved past leaves Needs you for the column that answer leads
    1750-    to."""
    1751-    _escalated(repo, "020-esc-shipped", "shipped", commit=["src/a.py"])
    1752-    _escalated(repo, "021-esc-dropped", "dropped")
    --
    2331:TICKED = (
    2332-    "# Decisions\n\n"
    2333-    "- [x] D1 (code round 1, blocking): keep drafts 30 days? → decided: 30\n"
    2334-    "- [x] D2 (builder round 1, default): page at 50 → decided: 50\n"
    2335-    "- [x] R1 (person, restart): try the other store\n"
    2336-)
    2337-
    2338-
    2339-@pytest.mark.portable
    2340-def test_an_answered_escalation_is_ready_to_ship(repo) -> None:
    2341-    """R5: every ledger line ticked and no Reconsider section: Ready to ship, marked answered."""
    2342-    folder = _escalated(repo, "040-esc-done", "test", commit=["src/done.py"])
    2343-    _write(folder / "decisions.md", TICKED)
    2344-    card = _cards(repo)["040-esc-done"]
    2345-    assert (card["column"], card["needs"], card["answered"]) == ("ready", [], True)

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    old = '''    """Patch round `k` of change `folder` done, its ask and done records vouched in `root`'s
        records ledger, its report `report` (R15: only a done round's `BUILT` lines count)."""
        _vouch(root, folder, f"build/patch-{k}.ask.md", "BASE-TREE: " + "a" * 40 + "\\n")'''
    new = '''    """Patch round `k` of change `folder` done, its ask and done records vouched in `root`'s
        records ledger, its report `report` (R15: only a done round's `BUILT` lines count), its ask
        sent each answer the report builds (760: only a round sent a changed default builds it)."""
        sent = "".join(f"ANSWER: {b}\\n" for b in re.findall(r"^- BUILT: (D\\d+)", report, re.M))
        _vouch(root, folder, f"build/patch-{k}.ask.md", sent + "BASE-TREE: " + "a" * 40 + "\\n")'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "^import re" tests/test_board.py; uv run --group dev pytest -q -n 1 tests/test_board.py 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    14:import re
    ........................................................................ [ 73%]
    ........................................................................ [ 82%]
    ........................................................................ [ 91%]
    ................................................................         [100%]
    697 passed, 87 skipped in 148.53s (0:02:28)

### Call 48

Command:
    grep -n "restart.md\|BUILT:" plugins/factory/README.md | head -40
Exit: 0
Stages: 0 0
Output:
    185:  no later builder round says it built, its `- BUILT: D<n>` line, unless it names a builder
    975:  keeps the old `decision.md` as `decision-<n>.md`, writes `build/round-<R>.restart.md` and sets
    1082:`- BUILT: D<n>` for since it was raised (or, for a run from before that rule, no builder was sent
    1085:it says `- BUILT: D<n>`, since the loop's builds followed the approver's call. `ask`, `/sdlc:status` and the board name them (`build answers D<n>`, the card's
    1103:then the builder, resumed, builds it and says `- BUILT:` for each answer it built. The base
    1137:| `mend` | one mend of a reply whose session ran nothing, whose record can't be trusted or whose verdict won't read, of a builder's report naming no `- BUILT:` line for an answer the round was given, or of a train round's `verified.md`
    1139:| `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for (a person's round), a reply still unread after its mend, a report still missing a `- BUILT:` line after its mend, an agent's edit of `decision
    1188:  builder report after it says `- BUILT: D<n>`) is never settled, carried or confirmed: the rework
    1611:  build/round-<N>.restart.md    RESTART: decision-<n>.md, and WORDS: R<k> with your words: round N
    1681:  build/patch-<k>.md            its builder's report, with a BUILT: line for each answer built
    2073:a reviewer or the approver raised that no later builder round says it built (`- BUILT: D<n>`,

### Call 49

Command:
    sed -n 1070,1100p plugins/factory/README.md; sed -n 1606,1616p plugins/factory/README.md; sed -n 970,980p plugins/factory/README.md
Exit: 0
Output:
      decisions.md                  the ledger of the calls that are yours, each one's options under it
      decision.md                   opens DECISION: READY or DECISION: ESCALATE
      decision-<n>.md               an escalated run's decision, kept as it was when it was sent back
      build/round-<N>.restart.md    RESTART: decision-<n>.md, and WORDS: R<k> with your words: round N
                                    starts the run again
      build/round-<N>.upgraded.md   UPGRADED: D<k>, the decision your answer upgraded to Tier 2 by:
                                    round N is the upgraded run's first
      notes.md                      - [ ] lines for what the last round still kept, and pre-existing ones
      findings.md                   every agent finding of every finished round, the landing's too,
      each before answering, and `leave one out` covers one you couldn't. A step is a signal, so the
      batch never passes itself over it, autopilot holds the change for you, and no agent, `accept` or
      the train loop ever runs one. A Tier 2's first-round `move`/`keep` question still comes first.
    - **An ESCALATE can go back.** `/sdlc-factory:build NNN` on an escalated change at `stage: test`
      asks once more, and on your yes (`yes, <words>` adds your own direction) `factory.py restart`
      keeps the old `decision.md` as `decision-<n>.md`, writes `build/round-<R>.restart.md` and sets
      `stage: build`. A fresh builder rebuilds from round R told the approver's reasons, and the new
      run is gated, reviewed and decided like any, its round limit and gate fixes counted from R. A
      READY decision never goes back: it is ship's.
    - **A Tier 1 that needs a spec is upgraded, once.** When the builder finds a Tier 1 change bigger
      than its Approach, it raises a blocking decision offering `upgrade to Tier 2`. If your answer

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''made, and a settled call you overturned (`  - OVERTURNED:` under it) until a done patch round sent
    it says `- BUILT: D<n>`, since the loop's builds followed the approver's call. `ask`,'''
    new = '''made, and a settled call you overturned (`  - OVERTURNED:` under it) until a done patch round sent
    it says `- BUILT: D<n>`, since the loop's builds followed the approver's call. A default you
    answered the other way, whoever raised it, is the same: a `- BUILT: D<n>` line may say the default
    was built, so only a builder the record shows had your answer clears it, one the loop sent it to,
    a done patch round sent it, or, after a restart whose record names it, a round of the rebuild.
    `ask`,'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''  build/round-<N>.restart.md    RESTART: decision-<n>.md, and WORDS: R<k> with your words: round N
                                    starts the run again'''
    new = '''  build/round-<N>.restart.md    RESTART: decision-<n>.md, WORDS: R<k> with your words, and an
                                    ANSWER: D<k> line for each default you answered the other way
                                    by then: round N starts the run again'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    git grep -n "restart.md" -- README.md docs plugins/factory/README.md plugins/factory/skills | grep -v "^plugins/factory/README.md:\(9[0-9][0-9]\|161\)" | head
Exit: 0
Stages: 0 1 0
Output:
    (Bash completed with no output)

### Call 51

Command:
    git grep -n "WORDS: R\|restart record\|round-<R>.restart" -- README.md docs plugins/factory/README.md plugins/factory/skills scripts/run_records.py | head; git grep -n "later builder round\|BUILT: D<n>" -- docs README.md | head
Exit: 0
Stages: 1 0
Output:
    plugins/factory/README.md:975:  keeps the old `decision.md` as `decision-<n>.md`, writes `build/round-<R>.restart.md` and sets
    plugins/factory/README.md:1615:  build/round-<N>.restart.md    RESTART: decision-<n>.md, WORDS: R<k> with your words, and an
    scripts/run_records.py:70:# A restart's record, `build/round-<R>.restart.md`: its first line names the archive it kept.
    scripts/run_records.py:1482:    """Each restart record `ledger` vouches for, as its round and the changed defaults its
    scripts/run_records.py:1506:    answered record, a done patch round sent it, or a round from a restart record naming it on
    scripts/run_records.py:3025:    `opening()` can't read never escalating; and `restarts`, the archive each restart record

### Call 52

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py scripts/run_records.py tests/test_factory_decisions.py tests/test_modules.py tests/test_board.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/run_records.py tests/test_factory_decisions.py tests/test_modules.py tests/test_board.py && git status --short
Exit: 0
Output:
    5 files left unchanged
    All checks passed!
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/run_records.py
     M tests/test_board.py
     M tests/test_factory_decisions.py
     M tests/test_modules.py
    ?? .sdlc/work/

### Call 53

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 760 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 8.163 tests/test_factory_sweep.py
    remote-gate-time 8.680 tests/test_factory_tune.py
    remote-gate-time 1.160 tests/test_harness.py
    remote-gate-time 15.739 tests/test_holding.py
    remote-gate-time 52.071 tests/test_land_direct_train.py
    remote-gate-time 30.667 tests/test_modules.py
    remote-gate-time 4.457 tests/test_nits.py
    remote-gate-time 22.329 tests/test_patch_round.py
    remote-gate-time 9.936 tests/test_release_lifecycle.py
    remote-gate-time 17.300 tests/test_retro_hosts.py
    remote-gate-time 1.572 tests/test_short_questions.py
    remote-gate-time 3.387 tests/test_status.py
    remote-gate-time 6.837 tests/test_suite_shape.py
    remote-gate-time 3.385 tests/test_tune.py
    remote-gate-time 3.542 tests/test_update.py
    remote-gate-time 18.920 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_windows.py::test_every_portable_test_names_its_encoding[test_modules.py] - AssertionError: test_modules.py: text read or written with no encoding at [3931]
    Remote gate red (red at gate (2): pytest): run 52861358237

### Call 54

Command:
    sed -n 3931p tests/test_modules.py
Exit: 0
Output:
        (folder / "build" / "round-4.restart.md").write_text("RESTART: decision-1.md\n")

### Call 55

Command:
    uv run --group dev ruff format --check tests/test_modules.py && uv run --group dev pytest -q "tests/test_windows.py::test_every_portable_test_names_its_encoding" tests/test_modules.py -k "encoding or changed_default" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    1 file already formatted
    ............                                                             [100%]
    156 passed, 235 deselected in 2.01s

### Call 56

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 760 2>&1 | grep -vE "^remote-gate-time" | tail -12
Exit: 0
Stages: 0 0 0
Output:
    Plugin directory checks for <path-to-clone>/.claude/worktrees/760-a-changed-answer-waits-for-its-build/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it r

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 57

Command:
    ls .sdlc/work/760-a-changed-answer-waits-for-its-build/build/ 2>/dev/null; git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/run_records.py
     M tests/test_board.py
     M tests/test_factory_decisions.py
     M tests/test_modules.py
    ?? .sdlc/work/

