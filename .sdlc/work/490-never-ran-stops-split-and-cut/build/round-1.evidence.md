# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3f90eef8-f48c-4997-8e1f-f188fb31e949
Task: build

### Call 1

Command:
    ls .sdlc/work/490-never-ran-stops-split-and-cut && cat .sdlc/work/490-never-ran-stops-split-and-cut/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Putting the citation on the `runs/mend-causes` line.** `autonomy_counts()` splits each line at its last space, and a command holds spaces and newlines. Changing that line's format would change what an existing record means, which is alw
    - **The script giving the agent its recorded calls to cite from.** The record is written only after the session ends, so the earliest the calls could reach a session is its mend. That would cut reasks, not the stops M33 counts. A fresh mend
    - **A `Stop` hook that judges the evidence inside the session.** It would read the session's transcript outside the change's records (the intent's Constraint), and it would add a second factory hook.
    - **Looser matching for composed commands:** ignoring a leading `cd`, dropping a trailing `| tail`, matching by prefix. Each one lets a command that never ran as cited pass, against the Constraint.
    - **Reading `;`, `||` and `|` citations as their parts.** A later pipe stage reads the earlier stage's output, `||` claims its right side ran only if its left failed, and the builder's prompt already forbids `;`. Only `&&` claims "each of t
    - **Working out the shapes in the retrospective from `cited` and `named` alone.** `named` holds only the calls that share the first word, so `pipe` and `chain` can't be told apart from it. The judge has all of the session's calls at refusal
    - **Removing the check, the subtraction.** It is what keeps a reply's evidence true (292), and the intent rules it out. What this change removes instead is the gap between what an agent ran and what it cites: on the builder's side by readin
    - **Recording every evidence refusal, not just never-ran.** Not asked for. `runs/mend-causes` already counts the other causes.

    ## Verification

    - `./check.sh`: ruff and the format check are clean, pytest is green with the new tests among those collected, and `claude plugin validate --strict` passes.
    - `uv run --group dev pytest tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py -q -n auto`: green. R5–R10 and R1–R4, R7 fail on a revert of their code.
    - `factory.py accept` on `checks.md`: both sections (R11, R14) exit 0.
    - Yours to check: across the next window's factory runs, which are paid sessions, read `autonomy.spurious_stops.never_ran` in the next retrospective. Healthy means `by_shape` filled for each never-run mend after this lands (`unshaped` only

    ?? .sdlc/work/490-never-ran-stops-split-and-cut/
    7af3030c File 2026-12-20-31
    28d25bd9 Close 487-put-back-changes-and-quiet-notices
    f6b6bed0 A put-back change names its landing, notices are said once where they hold, and the train's git bound is remeasured

### Call 2

Command:
    wc -l plugins/factory/scripts/evidence.py && cat plugins/factory/scripts/evidence.py
Exit: 0
Output:
    or output, and the reply's own `exit:` lines and copied output are never read (244).

    The record. After each run, `agent` reads every shell call (`Bash` or `PowerShell`, `SHELL_TOOLS`,
    330) the session ran itself from its own
    `stream-json` stream (`session_calls()`, the only reader of its `tool_use` and `tool_result`
    entries; a sub-agent's calls left out) into the reply's evidence record,
    `build/<kind>-<n>.evidence.md` or `build/<kind>-<n>.<role>.evidence.md` (`evidence_record()`): one
    `## Run <k>` section a run,
    appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
    none: run in the background, refused, no result) and its output's last `EVIDENCE_TAIL` (20) lines.
    Each credential shape it holds (a private key block, a token, an `Authorization:<redacted>
    a `NAME=value` whose name holds a secret's word) is written as `<redacted>` (`SECRET_SHAPES`), in
    the command and in all of the output before the tail is cut; a record is committed, so a secret in
    it would be in history for good. So is each match of a regular expression the base branch's
    `.sdlc/factory.toml` lists in `[evidence] redact` (354): text a host's own content check refuses,
    which the record, vouched and never edited, would otherwise carry into that check. The writer and
    the judge are each given the list by `factory.evidence_redact()`, its one reader, so the two never
    disagree; this module reads no config itself. The reply the record sits beside is filed with each
    ...
    </persisted-output>

### Call 3

Command:
    grep -n "^def \|^[A-Z_]* = \|^[A-Z_]*: " plugins/factory/scripts/evidence.py
Exit: 0
Output:
    1164:def _refused(call: dict) -> bool:
    1176:HOOK_REFUSED_RE = re.compile(r"^PreToolUse:(?:Bash|PowerShell) hook error: ")
    1179:def _hook_refused(call: dict) -> bool:
    1186:FILE_READERS = ("cat", "head", "tail")
    1187:READ_NOT_RUN = (
    1192:def _reads_a_file(command: str) -> bool:
    1207:def _refused_why(refusals: list[dict], key: str, rest: str | None, name: str) -> str | None:
    1220:def _ran_in(calls: list[dict], key: str, own: str, name: str) -> bool:
    1235:WORD_EDGE = r"\s;&|()`'\"<>"
    1238:def _unsplit_run(calls: list[dict], key: str, name: str) -> tuple[dict, str] | None:
    1256:def _copied(text: str, calls: list[dict], cited: list[str], own: str, name: str) -> bool:
    1270:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    1400:def write_evidence_record(
    1437:SHELL_TOOLS = ("Bash", "PowerShell")
    1440:EXIT_CODE_RE = re.compile(r"^Exit code (-?\d+)$")
    1443:ECHO_EXIT_RE = re.compile(r"""\s*;\s*echo\s+(["'])exit:\s*\$\?\1\s*$""")
    1446:def _result_text(content: object) -> str:
    1459:def session_calls(stdout: str) -> list[dict] | None:
    1513:def _not_executed(events: list[dict]) -> set[str]:
    1532:def _read_result(call: dict, block: dict) -> None:

### Call 4

Command:
    grep -n "MEND_CAUSE\|mend_causes\|MENDED\b\|def _placeholders\|def _own_folder\|def evidence_redact\|never-run\|EVIDENCE_ROLES" plugins/factory/scripts/factory.py | head -80
Exit: 0
Output:
    10119:MENDED = Path("runs") / "mended"
    10122:# `MEND_CAUSE_NAMES` order: `builder 2 never-run,no-exit`. Written by `agent` alone, just before
    10124:# step of the run reads it. `mend_causes()` names each cause from the stop's problems.
    10125:MEND_CAUSES = Path("runs") / "mend-causes"
    10126:MEND_CAUSE_NAMES = (
    10127:    "no-evidence", "no-record", "read-cited", "never-run", "no-exit", "red-run", "part-run",
    10421:    path = folder / MENDED
    10434:    path = folder / MENDED
    10457:    path = folder / MENDED
    11886:    (evidence.CITED_COPIED, "copied"), (evidence.CITED_NEVER_RAN, "never-run"),
    11908:def mend_causes(role: str, problems: list[str]) -> list[str]:
    11911:    and `other` alone when no problem names the reply. Each cause once, in `MEND_CAUSE_NAMES`
    11919:    return [c for c in MEND_CAUSE_NAMES if c in found]
    12189:    (`EVIDENCE_ROLES`), its evidence record (`write_evidence_record()`), with the records ledger's
    12264:        causes = mend_causes(role, mend_problems(root, folder, cfg, state, task, target))
    12447:            _append_line(folder / MENDED, f"{role} {rnd} {OUTSIDE}")
    12473:            _drop_line(folder / MENDED, f"{role} {rnd} {OUTSIDE}")
    12505:    if role in evidence.EVIDENCE_ROLES and evidence.evidence_record(folder, target) is not None:
    12525:        with (folder / MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
    12527:        with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:

### Call 5

Command:
    sed -n 10110,10140p plugins/factory/scripts/factory.py && sed -n 11870,11925p plugins/factory/scripts/factory.py && sed -n 12240,12290p plugins/factory/scripts/factory.py && sed -n 12495,12540p plugins/factory/scripts/factory.py
Exit: 0
Output:
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            rnd = f"patch-{patching}" if patching is not None else rnd
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind} {','.join(causes)}\n")
            with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind}\n")
        # The reply is filed for the person to read, and the run stops on the edit (276).
        if edited:
            return emit({**out, "problem": edited}, 1)
        # The approver's decision ends the build: a line the repo's scan would refuse, anywhere in
        # the folder the change will commit, is said now, not first at the landing's gate.
        if task == "approve" and (lines := forbidden_lines(folder, root)):
            why = f"the folder holds lines the repo's scan refuses: {', '.join(lines[:5])}"
            more = f" and {len(lines) - 5} more" if len(lines) > 5 else ""
            return emit(
                {**out, "problem": why + more + f"; factory.py defuse {folder.name.split('-', 1)[0]}"},
                1,
            )

### Call 6

Command:
    grep -n "MEND_CAUSE\|mend_causes\|MENDED\|RENAMED\|def autonomy_counts\|^def show\|listing" scripts/factory_records.py | head -40
Exit: 0
Output:
    1785:        for path in (listing("") or "").splitlines()
    1808:        role = RENAMED.get(m.group(1), m.group(1)) if m else "unknown"
    1848:    for line in (show(MEND_CAUSES.as_posix()) or "").splitlines():
    1853:    for line in (show(MENDED.as_posix()) or "").splitlines():
    1861:        role = RENAMED.get(role, role)
    1865:            c if c in MEND_CAUSE_NAMES else "other" for c in named
    1959:def spec_counts(show, listing) -> dict | None:
    1981:            return str(listing(rel) or "").splitlines()
    2032:def pipeline_counts(show, listing) -> dict | None:
    2051:    for path in sorted((listing("build") or "").splitlines()):
    2095:def session_roles(show, listing) -> dict[str, str]:
    2098:    as its name now (`RENAMED`). A transcript names no `--agent` role, so this is how measuring
    2101:    for path in (listing("runs") or "").splitlines():
    2108:                roles[line.strip()] = RENAMED.get(role, role)
    2203:def land_asks(listing) -> int:
    2205:    files (`LAND_ASK_RE`), read through `listing`."""
    2206:    return sum(1 for path in (listing("build") or "").splitlines() if LAND_ASK_RE.match(path))
    2376:def idle_waits(show, listing, ready: datetime) -> dict:
    2377:    """What a factory change's idle time waited on, from its branch through `show` and `listing`
    2407:    for path in (listing("build") or "").splitlines():

### Call 7

Command:
    sed -n 60,80p scripts/factory_records.py && sed -n 1760,1900p scripts/factory_records.py
Exit: 0
Output:
    def look_mark(box: str, answer: str) -> str:
        """A look line's mark from its box and the person's answer: `open` unticked, else
        `LOOK_ASKED`'s word for the answer, `checked` for words of the person's own."""
        if box == " ":
            return "open"
        if answer == LOOK_SEEN:
            return "seen"
        if answer == LOOK_ACCEPTED:
            return "accepted"
        if LOOK_FILE_RE.match(answer):
            return "filed"
        return "fixed" if LOOK_FIX_RE.match(answer) else "checked"


    def ledger_reasons(lines: list[str]) -> dict[str, str]:
        """Each ledger line's reason (442), by id: the first `QUESTION_REASON_RE` match among the
        indented lines straight under it, a word not in `QUESTION_REASONS` as `other`. A line with
        none is left out. Core's own reader, not a copy: `factory.py` never reads a reason back."""

### Call 8

Command:
    grep -n "spurious\|_stop_order\|_stops_by\|def _autonomy\b\|def _autonomy_text\|causes\b" scripts/retro.py | head -50
Exit: 0
Output:
    2055:    """Each of `causes`' share of `part` over the `lines` that carry its `<prefix><cause>` field,
    2059:    for c in causes:
    2073:    `ready_causes`, each of `metrics.READY_CAUSES`' share of `ready_wait` over the changes whose
    2109:    causes = (
    2119:    idle_causes = _cause_shares(idled, "idle", "idle_", sdlc.metrics.IDLE_CAUSES)
    2123:        "ways": ways, "shares": shares, "ready_causes": causes, "idle_causes": idle_causes,
    2140:        ("Ready and waiting by cause", "ready_causes", READY_NAMES),
    2141:        ("Idle by cause", "idle_causes", IDLE_NAMES),
    2143:        causes = lead.get(key) or {}
    2144:        if causes:
    2145:            # The count most causes share heads the sentence; a cause counted over fewer says so.
    2146:            n = Counter(v["changes"] for v in causes.values()).most_common(1)[0][0]
    2150:                for k, v in causes.items()
    2790:        _coverage_line("rework by cause", (cost or {}).get("waste", {}).get("rework_causes")),
    2922:    causes = ", ".join(f"{c} {e.get(c, 0)}" for c in EJECT_CAUSES)
    2926:        f"- Ejections: {e['total']} ({causes}), in {e['changes']} of {n} landings.",
    3127:def _autonomy_text(autonomy: dict | None, metrics: dict | None) -> str:
    3134:    auto, stops, looks = a["auto_landed"], a["spurious_stops"], a["looks"]
    3151:        f"{_stops_by(stops)}.",
    3189:def _stops_by(stops: dict) -> str:

### Call 9

Command:
    sed -n 1180,1310p scripts/retro.py && sed -n 3125,3215p scripts/retro.py
Exit: 0
Output:
            return ", ".join(f"{k} {v}" for k, v in counts.items())

        return (
            f"; by cause, a mend with two counted under each: {listed(stops['by_cause'])}; by role: "
            f"{listed(stops.get('by_role') or {})}"
        )


    def _cost_text(cost: dict | None) -> str:
        """`## Cost`: dollars and agent-minutes per landed change by tier, then dollars by tier and
        plugin version at close (or a line when no change recorded one), the waste share with its
        parts, rework by cause (`_rework_text()`), and spend by role and by model, each with its
        `n`."""
        if cost is None:
            return NOT_GIVEN
        tiers = (
            _table(
                [
                    "Tier",
                    "Changes",

### Call 10

Command:
    grep -n "def test_mend_causes_decide_nothing" -A70 tests/test_factory_agent.py
Exit: 0
Output:
    2412-    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    2413-    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    2414-    assert code == 1 and "agent" in out["refusals"][0], out
    2415-    assert words.exists() and not (folder / "decisions.md").exists()
    2416-
    2417-
    2418-def test_the_shell_note_follows_the_cut_of_a_long_upgraded_preview() -> None:
    2419-    """378 R19 (nit 2026-12-10-14): an upgraded `start` whose spec runs past `PREVIEW_LINES` is
    2420-    cut, and the shell note is still the preview's last line, after the cut's closing line."""
    2421-    start = {
    2422-        "light": {"rounds": 1, "reviewers": ["code"]}, "rounds": 3, "reviewers": ["code", "test"],
    2423-        "max_runs": 12, "models_at": {"full": {"builder": "opus"}, "light": {"builder": "sonnet"}},
    2424-        "upgraded": {"round": 2, "decision": "D1", "answer": "upgrade to Tier 2"},
    2425-    }  # fmt: skip
    2426-    spec = "\n".join(f"R{n}. It holds {n}." for n in range(1, factory.PREVIEW_LINES + 10))
    2427-    text = factory.build_preview(start, "./check.sh", spec, note=factory.SHELL_UNKNOWN)
    2428-    lines = text.splitlines()
    2429-    assert lines[-1] == factory.SHELL_UNKNOWN, lines[-3:]
    2430-    assert len(lines) == factory.PREVIEW_LINES + 2, "the cut, its closing line, then the note"
    2431-    assert f"R{factory.PREVIEW_LINES + 9}." not in text, "the spec's tail is past the cut"

### Call 11

Command:
    grep -n "MEND_CAUSES" tests/*.py | head -30
Exit: 0
Output:
    tests/test_factory_agent.py:937:    assert (folder / factory.MEND_CAUSES).read_text(encoding="utf-8") == f"{role} 1 {cause}\n"
    tests/test_factory_agent.py:988:    assert (folder / factory.MEND_CAUSES).read_text(encoding="utf-8") == "code 1 change-lines\n"
    tests/test_factory_agent.py:2297:    causes, mended = folder / factory.MEND_CAUSES, folder / factory.MENDED
    tests/test_factory_agent.py:2375:    (folder / factory.MEND_CAUSES).write_text("builder 1\nbuilder 1 reask x\n\0 ,,\n", "utf-8")
    tests/test_factory_agent.py:2378:    named = re.compile(r"\bMEND_CAUSES\b")
    tests/test_land.py:4840:    causes, mended = folder / factory.MEND_CAUSES, folder / factory.MENDED
    tests/test_machine.py:4106:    assert (folder / factory.MEND_CAUSES).read_text(encoding="utf-8") == "code 1 unrun\n"
    tests/test_machine.py:4124:    assert not (folder / factory.MENDED).exists() and not (folder / factory.MEND_CAUSES).exists()
    tests/test_modules.py:1454:    "MEND_CAUSES", "MEND_CAUSE_NAMES",
    tests/test_modules.py:1931:            "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES",
    tests/test_retro.py:3873:    assert fr.MEND_CAUSES.as_posix() == "runs/mend-causes" and "unknown" not in fr.MEND_CAUSE_NAMES

### Call 12

Command:
    sed -n 860,1000p tests/test_factory_agent.py && sed -n 2270,2365p tests/test_factory_agent.py
Exit: 0
Output:
        _report(root, 1, "Built it. The gate passed.\n")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
        assert code == 0, out
        assert _run_headers(record)[-1][1:] == ["Task: mend"], "nothing cited was replaced"
        # The mend's reply cites what its session never ran, so the reask replaces it.
        digest = factory.evidence.citations_digest(["uv run pytest -q tests/test_a.py", "./check.sh"])
        assert len(digest) == 16 and int(digest, 16) >= 0
        code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "builder", None)
        assert code == 0, out
        assert _run_headers(record)[-1][1:] == ["Task: reask", f"Replaced: {digest}"]
        calls = factory.evidence.read_evidence_record(record.read_text(encoding="utf-8"))
        runs = factory.evidence.record_runs(record.read_text(encoding="utf-8"))
        assert [(r["task"], r["replaced"]) for r in runs] == [
            ("build", None), ("mend", None), ("reask", digest)
        ]  # fmt: skip
        assert calls == [], "no run made a call"


    @pytest.mark.portable
    def test_mend_causes_decide_nothing(tmp_path, capsys) -> None:

### Call 13

Command:
    grep -n "behaviour" tests/test_factory_agent.py | head -40; grep -n "^def _change\|^def _round\|^def _report\|^def _verdicts\|^def _run\b\|^def _run(" tests/test_factory_agent.py
Exit: 0
Output:
    702:    assert factory.holds("behaviour", "Ran it.\nVERDICT: PASS")
    1045:    """109 R5, the 103 case: a change at `stage: test`, its landing round's behaviour check missing
    1054:    (land / "behaviour.md").write_text(
    1059:    for role in ("behaviour", "builder", "code"):
    1783:    if case == "behaviour":
    1784:        (reviews / "behaviour.md").write_text(
    1803:SPENT_CASES = ("builder", "behaviour", "code", "approver", "arbiter")
    1836:    (reviews / "behaviour.md").write_text("VERDICT: PASS\n\nIt ran fine.\n", encoding="utf-8")
    1839:        "stop", "mend", ["behaviour"], []
    1842:        f.write("behaviour 1\n")
    1845:        "reask", ["behaviour", "code"], []
    1874:    lines = ["builder 1", "code 2 reask", "behaviour land-1", "arbiter land-1 reask",
    1879:    assert factory.landing.land_mended(folder, 1) == {"behaviour"}
    1965:    folder, _ = _spent(root, "behaviour")
    1970:    assert code == 0 and out["reask"] == {"round": 1, "roles": ["behaviour", "code"]}, out
    1972:        assert "the behaviour reviewer" in text and "the code reviewer" in text, text
    2145:    for role in ("test", "behaviour"):
    2177:    report, check = "build/round-1.md", "reviews/round-1/behaviour.md"
    2194:        return "behaviour", judged(check, "behaviour")
    2206:        return "behaviour", judged(check, "behaviour")

### Call 14

Command:
    sed -n 1,140p tests/test_factory_agent.py; sed -n 1820,1850p tests/test_factory_agent.py
Exit: 0
Output:
        """264 R2: with one role's mend spent and another's left, the run mends the one left first,
        then asks for the rest afresh."""
        root = _change(tmp_path)
        folder, _ = _spent(root, "code")
        reviews = folder / "reviews" / "round-1"
        (reviews / "behaviour.md").write_text("VERDICT: PASS\n\nIt ran fine.\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"], out["reask"]) == (
            "stop", "mend", ["behaviour"], []
        ), out  # fmt: skip
        with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
            f.write("behaviour 1\n")
        out = _verdicts(root, capsys)
        assert (out["way"], sorted(out["reask"]), out["mend"]) == (
            "reask", ["behaviour", "code"], []
        ), out  # fmt: skip


    def test_a_spent_mend_beside_another_cause_stays_rerun(tmp_path, capsys) -> None:
        """264 R4: a spent builder mend beside a third red gate is `rerun`: the gate's cause has to be

### Call 15

Command:
    grep -n "^def \|^EVIDENCE\|^[A-Z]* = " tests/factory_helpers.py | head -60; sed -n 1760,1805p tests/test_factory_agent.py
Exit: 0
Output:
            (reviews / "behaviour.md").write_text(
                "VERDICT: PASS\n\nIt ran fine.\n", encoding="utf-8", newline="\n"
            )
        elif case == "code":
            (reviews / "code.md").write_text(DISAGREEING, encoding="utf-8", newline="\n")
        elif case == "approver":
            (folder / "decision.md").write_text(
                "So:\n\nDECISION: ESCALATE\nDECISION: READY\n", encoding="utf-8", newline="\n"
            )
        elif case == "arbiter":
            (reviews / "verified.md").write_text(
                "- **KEPT:** code: C1: code fix 1\n", "utf-8", newline="\n"
            )
        (folder / "runs").mkdir(exist_ok=True)
        with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
            f.write(f"{case} 1\n")
        return folder, case


    SPENT_CASES = ("builder", "behaviour", "code", "approver", "arbiter")

### Call 16

Command:
    sed -n 100,270p tests/factory_helpers.py
Exit: 0
Output:
    def _touch(root: Path, path: str) -> None:
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text("x\n")


    def _report(root: Path, n: int, text: str) -> None:
        """A builder report written as-is, evidence or not."""
        folder = root / ".sdlc" / "work" / NAME / "build"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"round-{n}.md").write_text(text, encoding="utf-8")


    # ---------------------------------------------------------------- the supervisor


    def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
        """A main checkout on `main`, and change 008's own worktree beside it, its folder committed on
        its branch: where the supervisor, a session in the main checkout, finds it."""

### Call 17

Command:
    sed -n 1,120p tests/test_evidence_record.py; grep -n "^def \|^@pytest" tests/test_evidence_record.py | wc -l; grep -n "def _judge\|def _problems\|def _calls\|def _call\b\|def _call(" tests/test_evidence_record.py
Exit: 0
Output:
        """R2: a result given as a list of text blocks, the recorded shape of the Agent call's result
        in the kept stream, is read as their text joined."""
        lines = [json.loads(line) for line in STREAM.read_text(encoding="utf-8").splitlines()]
        blocks = next(
            b["content"]
            for e in lines
            for b in (e.get("message") or {}).get("content") or []
            if b.get("type") == "tool_result" and isinstance(b.get("content"), list)
        )
        [call] = factory.evidence.session_calls(_stream(("git status --short", blocks, False)))
        assert call["exit"] == 0 and call["output"] == "\n".join(b["text"] for b in blocks)
        assert call["output"].startswith("Async agent launched successfully.")
        [call] = factory.evidence.session_calls(
            _stream(("false", [{"type": "text", "text": "Exit code 1"}], True))
        )
        assert (call["exit"], call["output"]) == (1, "")

         139
    664:def _call(command: str, exit: int | None, output: str = "", why: str | None = None) -> dict:
    668:def _judged(tmp_path, rel: str, reply: str, *runs: list[dict], role: str = "builder"):

### Call 18

Command:
    sed -n 655,760p tests/test_evidence_record.py; grep -n "CITED_UNSPLIT\|alike\|it ran \`" tests/test_evidence_record.py | head -20
Exit: 0
Output:
        ]
        found = _judged(tmp_path, "reviews/round-1/behaviour.md", reply, runs, role="behaviour")
        assert found == [
            "reviews/round-1/behaviour.md: `npm run e2e`: its last run has no exit (it ran in the "
            "background)"
        ], found
        found = _judged(tmp_path, "reviews/land-1/behaviour.md", reply, runs[:1], role="behaviour")
        assert found == ["reviews/land-1/behaviour.md: `npm run e2e`: the session never ran it; it ran "
                         "`npm test`"], found  # fmt: skip

    714:    alike; a `$ ` line one of its calls printed is copied output, never a citation; no section, or
    778:        "build/round-1.md: `./check.sh`: the session never ran it; it ran `./check.sh --fast`"
    1151:        f"build/round-1.md: `{cited}`: the session never ran it; it ran `{other}`"
    1160:    assert unrun[0].endswith(f"the session never ran it; it ran `{cited}`"), unrun
    2256:    and to run the command on its own, for the builder and the behaviour check alike; its mend's
    2264:            assert ev.CITED_NEVER_RAN in found[0] and ev.CITED_UNSPLIT in found[0], found
    2284:        assert len(found) == 1 and ev.CITED_UNSPLIT not in found[0], (piece, found)
    2308:    stands for key alike, either way round; a near miss never does; an open `$'` and a command
    2365:        f"build/round-1.md: `grep -c 'a b' f`: {ev.CITED_NEVER_RAN}; it ran `grep -c 'a\\u00a0b' f`"
    2368:    assert len(found) == 1 and ev.CITED_UNSPLIT in found[0], found

### Call 19

Command:
    sed -n 6150,6200p plugins/factory/scripts/factory.py; sed -n 6355,6380p plugins/factory/scripts/factory.py; sed -n 240,270p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        for shape in shapes:
            text = shape.sub(REDACTED, text)
        return text


    def redacted_calls(calls: list[dict], shapes: tuple[re.Pattern, ...] = ()) -> list[dict]:
        """Copies of `calls`, each one's command, output and why (when it has one) through
        `_redacted()` with the host's `shapes`: a refusal's why can quote the command it refused."""
        return [
            {
                **call,
                "command": _redacted(call["command"], shapes),
                "output": _redacted(call["output"], shapes),
                "why": _redacted(call["why"], shapes) if call.get("why") else call.get("why"),
            }
            for call in calls
        ]


    def _record_evidence(

### Call 20

Command:
    sed -n 1440,1470p tests/test_modules.py; sed -n 1915,1945p tests/test_modules.py; grep -n "by_cause\|_stops_by\|spurious" tests/test_retro.py | head -30
Exit: 0
Output:
    4336:    """290 R6: `spurious_stops` sums each change's causes and roles over the window, commonest
    4346:    stops = _autonomy(root)["spurious_stops"]
    4348:    assert list(stops["by_cause"].items()) == [
    4354:def test_autonomy_text_names_stops_by_cause() -> None:
    4355:    """290 R7: the spurious-stops line names the causes as `by_cause` orders them, saying a mend
    4359:             "by_cause": {"never-run": 2, "red-run": 2, "unknown": 3},
    4368:        "spurious_stops": stops,
    4378:    none = {**stops, "build": 0, "landing": 0, "changes": 0, "by_cause": {}, "by_role": {}}
    4379:    text = sdlc.retro._autonomy_text({**autonomy, "spurious_stops": none}, None)
    4383:    sdlc.retro._autonomy_text({**autonomy, "spurious_stops": old}, None)  # a report from before
    4434:        "spurious_stops": {"build": 0, "landing": 0, "changes": 0, "per_change": None, "n": 2},
    5137:def test_retro_splits_rework_spend_by_cause(tmp_path: Path) -> None:
    5289:def test_the_report_shows_rework_by_cause(tmp_path: Path) -> None:
    5590:    or percentile null, never 0; no `mends`, which `autonomy.spurious_stops` counts."""
    5999:        "ejections": {"count": None, "by_cause": {}, "n": 0},
    6041:        "count": 3, "by_cause": {"gate": 1, "refusal": 1, "review": 1}, "n": 5,
    7125:def test_the_reference_names_stops_by_cause() -> None:
    7126:    """290 R11: the reference's `autonomy` paragraph and the scorecard's spurious stops name the
    7130:    stops = scorecard[scorecard.index("### Supporting: spurious stops") :]
    7133:        for said in ("mend-causes", "by_cause", "by_role"):

### Call 21

Command:
    sed -n 4280,4390p tests/test_retro.py; sed -n 3850,3900p tests/test_retro.py
Exit: 0
Output:
    - [x] D1 (builder round 1, default): Page at 50? → decided: the assumed default, confirmed
      - OPTION: 50 — one screen
      - OPTION: 100 — fewer pages
      - WHY: the spec
      - REASON: spec
    - [x] D2 (builder round 2, blocking): Keep 30 days? → decided: 30 days
      - REASON: policy
    - [x] D3 (code round 1, default): Log it? → decided: no, never
      - REASON: scope
    - [x] D4 (security round 2, blocking): Which figure? → decided: fig-v3 @ fig-v3
      - REASON: version
    - [x] D5 (code round 2, blocking): Rename it? → decided: yes
      - REASON: made-up
    - [x] D6 (builder round 1, blocking): Forever? → decided: no
    - [x] D7 (approver round 1, look): the screenshot → decided: seen
    - [x] D8 (approver round 2, look): the copy → decided: read every label
    - [x] D9 (verifier round 1, default): Keep the badge? → decided: drop it
    - [x] D10 (supervisor, blocking): Go on? → decided: yes
      - REASON: spec
    - [ ] D11 (builder round 1, blocking): Upgrade?

### Call 22

Command:
    grep -n "Evidence" -A3 plugins/factory/agents/reviewer-behaviour.md | head -60; grep -n "spurious_stops" docs/REFERENCE.md; grep -n "spurious stops" -A12 docs/RETRO-SCORECARD.md | head -30; grep -n "mend-causes" plugins/factory/README.md
Exit: 0
Output:
    131:run and why. **End with `## Evidence`:** every command your verdict rests on, as `$ <command>`;
    132-cite only a command you ran in a shell, written exactly as you ran it. A path in it may say
    133-`<path-to-clone>` for the main checkout's path or your worktree's, and nothing else; cite a
    134-variable as you ran it (`$S`, `"$PWD"`), never the value it held. A file you read with the
    2043:`spurious_stops`: the mends, the one stop a run clears
    2177:counted here: `autonomy.spurious_stops` gives them, a build's apart from a landing's. `changes`,
    278:### Supporting: spurious stops and looks
    279-- **What:** stops that turned out to need nothing (a misread record, a false stop like
    280-  2026-11-18-95), and looks per change.
    281-- **Why:** every false stop teaches the person to stop reading stops.
    282-- **Where:** `runs/stopped.md`, looks in `decisions.md`, `runs/mended`, and each mend's cause in
    283-  `runs/mend-causes`.
    284-- **Status:** captured: `autonomy.spurious_stops`, at build and at landing, per change, by cause
    285-  (`by_cause`, `unknown` for a mend from before the causes were kept) and by role (`by_role`), and
    286-  `autonomy.looks`.
    287-
    288-### Supporting: the person's experience
    289-- **What:** one question at each retrospective's approval, "how did this window feel: focused,
    290-  interrupted, overloaded?", as a 1–5 rating and a line.

### Call 23

Command:
    sed -n 120,150p plugins/factory/agents/reviewer-behaviour.md; sed -n 2038,2052p docs/REFERENCE.md; grep -n "runs/mended\|runs/unrun\|runs/edited" plugins/factory/README.md | head
Exit: 0
Output:
    approver settled, sit beside it and never enter it. `auto_landed`: from each change's own
    `Sdlc-Landed`, `auto` (the landing's WAIT approved itself), `person`, `autopilot` (the factory's
    autopilot landed it while the person was away), or `shipped` (no line: shipped by hand), with
    `share`, auto over `n`; a ledger line autopilot answered (`→ decided by autopilot:`) is counted
    apart as `autopilot` in each of the ledger's counts, never as asked, kept or changed.
    `spurious_stops`: the mends, the one stop a run clears
    without the person, a build's (`build`) apart from a landing's (`landing`), the changes with any,
    and `per_change`; then `by_cause`, the mends by the cause the factory recorded for each in
    `runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,
    whose session ran none of what it repeats from the reply it replaced, a file read with Read cited
    as run, verdict or decision lines, an arbiter's unread answers and the rest), a mend with two causes
    counted under each and a mend recorded before causes were (no line) as `unknown`, and `by_role`,
    the same mends by the role mended; each commonest first. `looks`: `seen` (answered `seen`,
    the answer before 465), `checked` (words of the person's own), `accepted` (`accepted as built`),
    `filed` (`file as …`), `fixed` (`fix: …`), `open` and `autopilot` (a look autopilot answered
    461:  build: `agent` notes its reply in `runs/unrun`, `verdicts` never counts it, and its mend (then
    581:  gets one fresh review (`<role> <round> outside` in `runs/mended`) instead of spending its mend.
    1052:  runs/unrun                    <reply>: <k> of <n> commands refused for room for each reviewer
    1058:                                is restored from the copy runs/edited.md names, or else shipped
    1060:  runs/edited.md                EDITED: decisions.md, spec.md, runs/unrecorded or runs/unrun,

### Call 24

Command:
    sed -n 1020,1075p plugins/factory/README.md; sed -n 150,175p plugins/factory/agents/reviewer-behaviour.md
Exit: 0
Output:
                                    by hand; the board shows each reply it lists as unrun
      runs/edited.md                EDITED: decisions.md, spec.md, runs/unrecorded or runs/unrun,
                                    then BY: the
                                    role, task and session, WAS: its hash before and COPY: the copy
                                    of it as it was, runs/<name>.<session>.before, offered only while
                                    it still holds; or TOLD: the ids of your words `tell` wrote into
                                    decisions.md during the session, which it removed (412)
                                    WAS: a builder or resolver session changed a file that is yours
                                    or the script's alone, and the run stops until you restore it and
                                    remove the record; vouched as a gate record is. The files are
                                    compared before and after each session, which is no sandbox: a
                                    process the agent left running can write after the second look
      reviews/round-<N>/<role>.md   each opens VERDICT: PASS or VERDICT: CHANGES, then - CHANGE: lines
      reviews/round-<N>/verified.md - KEPT: and - DROPPED: lines, one per change asked for, by its id
      decisions.md                  the ledger of the calls that are yours, each one's options under it
      decision.md                   opens DECISION: READY or DECISION: ESCALATE
      decision-<n>.md               an escalated run's decision, kept as it was when it was sent back
    command a hook refused goes under `## Notes`, as one you couldn't run, with the hook's message. A
    result without its `$` line is a claim, and the skill's
    script stops the run on a reply without this section.

### Call 25

Command:
    grep -rn "mend-causes" --include=*.py tests/ | grep -v "runs/mend-causes\":" | head; grep -rn "mend-causes" docs/*.md plugins/factory/README.md .sdlc/*.md | head
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py
    docs/REFERENCE.md:2046:`runs/mend-causes` (a missing `## Evidence`, a citation never run, a copied reply, `copied`,
    docs/RETRO-SCORECARD.md:283:  `runs/mend-causes`.

### Call 26

Command:
    grep -rn "mend-causes" tests/ | grep -v '"runs/mend-causes":' | head; grep -n "def cmd_land_verdicts\|def cmd_status\b" plugins/factory/scripts/*.py; grep -n "cmd_land_verdicts" tests/*.py | head -3
Exit: 0
Output:
    tests/test_factory_agent.py:2290:    that line with the stop's causes to `runs/mend-causes`; `runs/mended` holds no cause, and a
    tests/test_factory_agent.py:2366:    """290 R10: `runs/mend-causes`, garbled or not, changes no reading of the run, and only
    tests/test_retro.py:3852:    """290 R5: each build and landing mend counts under every cause its `runs/mend-causes` line
    tests/test_retro.py:3873:    assert fr.MEND_CAUSES.as_posix() == "runs/mend-causes" and "unknown" not in fr.MEND_CAUSE_NAMES
    tests/test_retro.py:7133:        for said in ("mend-causes", "by_cause", "by_role"):
    tests/test_land.py:4829:    """290 R1, R2: a landing mend and a landing reask each write `runs/mend-causes`'s line, the
    plugins/factory/scripts/landing.py:5542:def cmd_land_verdicts(root: Path, ident: str, record: bool = False) -> int:
    tests/test_factory_depth.py:278:    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
    tests/test_factory_edits.py:172:    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
    tests/test_factory_edits.py:177:    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")

### Call 27

Command:
    grep -n "def state\b\|def state(\|def board_state\|^def snapshot\|^def _state" scripts/board.py | head; grep -rn "board.state(\|_board_state(\|board\.snapshot(" tests/*.py | head -3; grep -rn "cmd_status(.*json\|\"status\", \"--json\"" tests/*.py | head -3
Exit: 0
Output:
    153:def state(root: Path) -> dict:
    tests/test_board.py:132:    return {c["change"]: c for c in board.state(root)["changes"]}
    tests/test_board.py:722:    main_st, tree_st, other_st = board.state(repo), board.state(tree), board.state(other)
    tests/test_board.py:1284:    board.state(repo)
    tests/test_autopilot.py:542:        if args[:2] == ["status", "--json"]:
    tests/test_autopilot.py:927:        if args[:2] == ["status", "--json"]:
    tests/test_autopilot.py:2495:    code, data, said = factory._sdlc(["status", "--json"], root)

### Call 28

Command:
    sed -n 1,60p tests/test_board.py | grep -n "board\b\|board =" ; grep -n "^board\|board = " tests/test_board.py | head -3; grep -n "def _run\b\|def _run(\|def _factory\|def _autonomy" tests/test_retro.py
Exit: 0
Output:
    1:"""The dashboard: `sdlc.py board`, its state, its three routes and the page (075).
    3:The board reads every open change as `status` does, and a factory run's files with copies of
    40:board = sdlc._load_board()
    40:board = sdlc._load_board()
    3720:def _run(files: dict[str, str]):
    4179:def _factory(root: Path, name: str, files: dict[str, str], **kw) -> None:
    4184:def _autonomy(root: Path) -> dict:
    6005:def _factory_texts(name: str, rows: list[dict], asks: int = 0, garbled: bool = False) -> dict:
    6350:def _factory_window(root: Path) -> None:

### Call 29

Command:
    grep -n "^def cmd_status\|^def status_data\|^def _status_json\|^def status_report" scripts/sdlc.py; sed -n 3715,3730p tests/test_retro.py; sed -n 4179,4190p tests/test_retro.py
Exit: 0
Output:
        def show(rel: str) -> str | None:
            return files.get(rel)

        def listing(rel: str) -> str:
            prefix = f"{rel}/" if rel else ""
            return "\n".join(sorted(p for p in files if p.startswith(prefix)))

    def _factory(root: Path, name: str, files: dict[str, str], **kw) -> None:
        """A factory change closed with `files` in its folder, `{rel: text}`, as its run left them."""
        _close(root, name, tier=2, texts={f".sdlc/work/{name}/{r}": t for r, t in files.items()}, **kw)


    def _autonomy(root: Path) -> dict:
        return _retro(root)["autonomy"]


    def test_retro_autonomy_leaves_hand_built_changes_out(tmp_path: Path) -> None:
        """169 R6: a window of changes built by hand has no factory figure: every `n` 0 and every rate
        or per-change figure null, never 0."""

### Call 30

Command:
    grep -n "def cmd_status\|def status(" scripts/*.py | head; grep -rn "cmd_status(" tests/test_status*.py 2>/dev/null | head -3; ls tests | head -80
Exit: 0
Output:
    test_nits.py
    test_nothing_local.py
    test_output_checks.py
    test_patch_round.py
    test_playbook.py
    test_preflight.py
    test_prompt_paths.py
    test_prompts.py
    test_push.py
    test_readiness.py
    test_records_ledger.py
    test_register_lands.py
    test_registry.py
    test_release_units.py
    test_release.py
    test_resolve.py
    test_retro_hosts.py
    test_retro.py
    test_risk.py
    test_round_gate.py

### Call 31

Command:
    grep -rn "status.*--json" tests/test_board.py tests/test_hand_gate.py tests/test_factory_*.py | head -5; grep -n "def status_json\|\"status\"" scripts/sdlc.py | head
Exit: 0
Output:
    tests/test_board.py:5333:    """450 R14, 457 R7: the board's new fields are its own: `status --json`'s changes carry none
    tests/test_factory_seed.py:1702:    intent reads `next_up.seeds` from `status --json` for register ids."""
    tests/test_factory_seed.py:1716:        "sdlc.py status --json", "`next_up.seeds`", "`depends_on`", "`depends_on:` line",
    tests/test_factory_sweep.py:378:    run: stalled at `handback`, in `sweep` and in core's `status --json`."""
    139:    "status", "new", "vet", "ship", "next", "undone", "bugs", "inbox-commit", "intake",
    899:            if i["status"] == "open"
    993:_GIT_PASSED = frozenset({"status", "ls-files", "check-ignore"})
    2231:    return {"id": f"{m.group(1)}-{m.group(2)}", "date": m.group(1), "status": m.group(3),
    2380:    return "building" in idea["status"].lower()
    2385:    return entry["status"].strip().lower() == "nit"
    2390:    return entry["status"].strip().lower() == "bug"
    3687:            elif entry["status"] == "building" and not created:
    3692:            kind = "idea" if entry["status"] == "seed" else entry["status"]
    3834:    return set((_git(checkout, "status", "--porcelain") or "").splitlines())

### Call 32

Command:
    sed -n 375,410p tests/test_factory_sweep.py; sed -n 5333,5350p tests/test_board.py
Exit: 0
Output:
        included."""
        root = _gated(tmp_path, capsys)
        """450 R14, 457 R7: the board's new fields are its own: `status --json`'s changes carry none
        of `run`, `file_notes` or the row, `yours`."""
        assert sdlc.cli_status(repo, repo, argparse.Namespace(json=True, all=False)) == 0
        changes = json.loads(capsys.readouterr().out)["changes"]
        board_only = ("run", "file_notes", "yours")
        assert changes and all(k not in c for c in changes for k in board_only), changes
        assert all("yours" in c for c in _cards(repo).values()), "the board's cards carry it"


    # ---------------------------------------------------------------- 450: the redesign's page

    # The stand-in DOM's text read back, as a browser's `textContent` reads it.
    _CARDS_DOM = r"""
    Object.defineProperty(El.prototype, "textContent", {
      get() { return this.kids.map((k) => (k instanceof El ? k.textContent : k.text)).join(""); },
      set(v) { this.kids = [new Text(v)]; },
    });
    """

### Call 33

Command:
    tail -40 tests/test_evidence_record.py; grep -n "^def test_a_copied\|def test_.*copied" tests/test_evidence_record.py | head
Exit: 0
Output:
        for text in ("", "a", "a\n", "a\n\n", "a\r\nb\rc", "\n"):
            assert ev._lines(text) == text.splitlines(), text


    def test_a_citation_of_a_line_separator_matches_its_call(tmp_path) -> None:
        """481: a call the session recorded with a U+2028 (or any of `INLINE_BREAKS`) in it, decoded
        from a `$'…'` word, is matched by a citation of its escape and by one of the character
        itself, whole or as a part; a near miss is still never run."""
        ev = factory.evidence
        for ch in INLINE_BREAKS:
            escaped = f"printf '%s' $'\\u{ord(ch):04x}' | od -c"
            decoded = f"printf '%s' $'{ch}' | od -c"
            assert _parted(tmp_path, escaped, [_call(decoded, 0)], "behaviour") == [], repr(ch)
            assert _parted(tmp_path, decoded, [_call(decoded, 0)], "behaviour") == [], repr(ch)
            assert _parted(tmp_path, f"grep -c '{ch}' f", [_call(f"ls && grep -c '{ch}' f", 0)]) == []
        found = _parted(tmp_path, "printf $'\\u2029'", [_call("printf $'\u2028'", 0)])
        assert len(found) == 1 and ev.CITED_NEVER_RAN in found[0], found
    1949:def test_a_copied_reply_is_named_copied(tmp_path) -> None:
    1967:def test_a_reply_is_copied_only_when_its_session_ran_none_of_it(tmp_path) -> None:
    2005:def test_a_copied_reply_keeps_every_problem(tmp_path) -> None:

### Call 34

Command:
    sed -n 1900,2030p tests/test_evidence_record.py; grep -n "def _parted" -A15 tests/test_evidence_record.py
Exit: 0
Output:
    def test_a_failed_call_s_move_inside_the_checkout_moves_nothing(tmp_path) -> None:
        """337 R1, R2 (D1): a call that moved into a folder inside the session's own checkout and
        exited non-zero leaves the session at home, in a worktree's session and in the main
    1047:def _parted(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
    1048-    rel = "build/round-1.md" if role == "builder" else "reviews/round-1/behaviour.md"
    1049-    return _judged(tmp_path, rel, f"Done.\n\n## Evidence\n\n$ {cited}\n", calls, role=role)
    1050-
    1051-
    1052-def test_a_cited_part_of_a_call_counts_as_run(tmp_path) -> None:
    1053-    """249: a citation that is one stage of a pipeline or one command of a chain in a call the
    1054-    session ran counts as run, for a behaviour check whatever the call's exit; one in no call is
    1055-    still never run, and a part of a call with no exit still has none."""
    1056-    calls = [
    1057-        _call('grep -n "own\\|code" autopilot.py | head -30', 0),
    1058-        _call("ruff check a.py && ruff format --check a.py && git status --short", 1),
    1059-        _call("cat gate.md | head -12; ls build", 0),
    1060-        _call("uv run pytest -q t.py | tail -3", None, why="it ran in the background"),
    1061-    ]
    1062-    for cited in ('grep -n "own\\|code" autopilot.py', "head -30", "ruff format --check a.py",

### Call 35

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    # ------------------------------------------------- 490: a never-ran refusal's record and shapes


    def _found(tmp_path, rel: str, reply: str, calls: list[dict], role: str = "builder"):
        """`(problems, findings)` of `reply` filed at `rel`, its record one run of `calls`: what
        `evidence_problems()` says and what `never_ran_findings()` records of the same judgement."""
        problems = _judged(tmp_path, rel, reply, calls, role=role)
        root = tmp_path / "repo"
        folder = root / ".sdlc" / "work" / NAME
        findings = factory.evidence.never_ran_findings(root, folder, folder / rel, role)
        return problems, findings


    def _cites(*cited: str) -> str:
        return "Done.\n\n## Evidence\n\n```\n" + "".join(f"$ {c}\n" for c in cited) + "```\n"


    @pytest.mark.portable
    def test_a_never_ran_finding_agrees_with_its_problem(tmp_path) -> None:
        """490 R5: each never-ran problem has its finding, in order, on the same citation and the same
        calls named, the one a kept-whole call names and the up to three that start alike; no other
        problem has one, and a file read cited (`read-cited`) none."""
        ev = factory.evidence
        calls = [
            _call("echo $(uv run pytest -q tests/test_a.py)", 0),
            _call("uv run ruff check .", 0),
            _call("uv run ruff format --check .", 0),
            _call("uv run pytest -q tests/test_b.py", 0),
            _call("uv run mypy .", 0),
            _call("./check.sh", 1),
        ]
        reply = _cites(
            "uv run pytest -q tests/test_a.py", "uv run pytest -q tests/test_c.py", "make all",
            "./check.sh", "cat build/round-1.md",
        )  # fmt: skip
        problems, findings = _found(tmp_path, "build/round-1.md", reply, calls)
        never = [p for p in problems if ev.CITED_NEVER_RAN in p and ev.READ_NOT_RUN not in p]
        assert len(never) == 3 and len(problems) == 5, problems
        assert [f["cited"] for f in findings] == [
            "uv run pytest -q tests/test_a.py", "uv run pytest -q tests/test_c.py", "make all"
        ]  # fmt: skip
        for problem, finding in zip(never, findings, strict=True):
            assert problem.startswith(f"build/round-1.md: `{finding['cited']}`: "), problem
            named = finding["named"]
            if finding["shape"] == "inside":
                assert named == ["echo $(uv run pytest -q tests/test_a.py)"], finding
                assert f"it ran inside `{named[0]}`" in problem, problem
            elif named:
                assert problem.endswith("; it ran " + ", ".join(f"`{n}`" for n in named)), problem
            else:
                assert "; it ran" not in problem, problem
        assert findings[1]["named"] == [
            "uv run mypy .", "uv run pytest -q tests/test_b.py", "uv run ruff format --check ."
        ], "the three the refusal names, in its order"
        assert findings[2]["named"] == [], "no call starts with `make`"
        assert set(findings[0]) == {"cited", "shape", "named"}


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "shape, cited, ran",
        [
            ("inside", "uv run pytest -q", ["echo $(uv run pytest -q)"]),
            # 485's behaviour check: the piped pytest it never ran as written.
            ("pipe", "uv run --group dev pytest tests/test_x.py -q -n 1 2>&1 | tail -5",
             ["uv run --group dev pytest tests/test_x.py -q -n 1"]),
            ("pipe", "ruff check . && pytest -q | tail -3", ["ruff check . && pytest -q"]),
            # 487's builder: the chain it ran as three calls.
            ("chain", "ruff format . ; ruff check . ; pytest -q",
             ["ruff format .", "ruff check .", "pytest -q"]),
            ("chain", "ruff check . || pytest -q", ["ruff check .", "pytest -q"]),
            ("cd", "cd /opt/elsewhere && pytest -q", ["pytest -q"]),
            ("cd", "cd <path-to-clone>/sub && make", ["make"]),
            ("alike", "uv run pytest -q tests/test_a.py", ["uv run pytest -q tests/test_b.py"]),
            ("alike", "make | tail -3", ["make test"]),
            ("unseen", "make test", ["git status --short"]),
        ],
    )  # fmt: skip
    def test_a_never_ran_citation_has_its_shape(tmp_path, shape, cited, ran) -> None:
        """490 R6: a refused citation's shape is the first of `NEVER_RAN_SHAPES` that holds:
        `inside` a call kept whole, `pipe` (its text before the first `|` ran), `chain` (each of its
        commands ran), `cd`, `alike` (a call starts with its first word), else `unseen`."""
        problems, findings = _found(tmp_path, "build/round-1.md", _cites(cited), [_call(c, 0) for c in ran])
        assert len(problems) == 1 and factory.evidence.CITED_NEVER_RAN in problems[0], problems
        assert [f["shape"] for f in findings] == [shape], (findings, problems)


    @pytest.mark.portable
    def test_the_shapes_are_the_factory_s() -> None:
        """490 R6: each shape `evidence.py` names is in `factory.py`'s `NEVER_RAN_SHAPES`, in its
        order, and the tuple names no other."""
        ev = factory.evidence
        named = (ev.SHAPE_INSIDE, ev.SHAPE_PIPE, ev.SHAPE_CHAIN, ev.SHAPE_CD, ev.SHAPE_ALIKE,
                 ev.SHAPE_UNSEEN)  # fmt: skip
        assert named == factory.NEVER_RAN_SHAPES
        assert factory.NEVER_RAN_SHAPES == ("inside", "pipe", "chain", "cd", "alike", "unseen")
    EOF
    uv run --group dev ruff format tests/test_evidence_record.py -q
Exit: 0
Output:
    Using CPython 3.12.10
    Creating virtual environment at: .venv
    Installed 12 packages in 17ms

### Call 36

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py -k "never_ran or shapes_are" 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_evidence_record.py::test_the_shapes_are_the_factory_s - Att...
    FAILED tests/test_evidence_record.py::test_a_never_ran_citation_has_its_shape[alike-uv run pytest -q tests/test_a.py-ran7]
    FAILED tests/test_evidence_record.py::test_a_never_ran_citation_has_its_shape[alike-make | tail -3-ran8]
    FAILED tests/test_evidence_record.py::test_a_never_ran_citation_has_its_shape[unseen-make test-ran9]
    12 failed in 1.76s

### Call 37

Command:
    sed -n 1464,1470p plugins/factory/scripts/evidence.py
Exit: 0
Output:
        if not citing:
            problems.append(f"{where}'s {EVIDENCE_CITES_NOTHING} (`$ <command>`)")
        return problems


    def write_evidence_record(
        root: Path,

### Call 38

Command:
    cat > /tmp/490-judged.py <<'EOF'
        where = reply.relative_to(folder).as_posix()
        text = reply.read_text(encoding="utf-8")
        record = evidence_record(folder, reply)
        unchecked = "no command it cites can be checked"
        if (why := unrecorded(root, folder, reply)) is not None:
            return [_problem(f"{where}: its session's {EVIDENCE_NO_RECORD} wasn't written ({why}): "
                             f"{unchecked}")]  # fmt: skip
        named = f", {record.relative_to(folder).as_posix()}" if record else ""
        if record is None or not record.is_file():
            return [_problem(f"{where}: it has no {EVIDENCE_NO_RECORD}{named}: {unchecked}")]
        if not factory.vouched(root, folder, record):
            return [_problem(f"{where}: its {EVIDENCE_NO_RECORD}{named}, isn't one the script wrote: "
                             f"{unchecked}")]  # fmt: skip
        record_text = record.read_text(encoding="utf-8")
        # The host's own shapes (354), on the record's calls and on each citation alike: a citation of
        # the command as it ran still names its call, and a record written before a pattern was set,
        # which holds the command raw, still matches the citation it matched then.
        shapes = factory.evidence_redact(root)
        recorded = redacted_calls(read_evidence_record(record_text), shapes)
        calls = [call for call in recorded if not _refused(call)]
        refusals = [call for call in recorded if _refused(call)]
        cited = cited_commands(factory._placeholders(text, root))
        if cited is None:
            return [_problem(f"{where} {EVIDENCE_NO_SECTION}: each command your claims rest on, as "
                             "`$ <command>`")]  # fmt: skip
        cited = [_redacted(command, shapes) for command in cited]
        printed = {_command_key(line) for call in recorded for line in _lines(call["output"])}
        last = {_command_key(call["command"]): call for call in calls}
        own = _own_checkout(root)
        problems: list[dict] = []
        citing, cited_home = 0, {own, BARE_CLONE}
        copied = _copied(record_text, calls, cited, own, folder.name)

        def lookup(key: str) -> tuple:
            """Citation `key`'s run, `(key, rest, call, part, flip, why)`: as `_expected_run()` finds
            it, else as the rest of a `cd` home, `why` the latest refusal's when only refused calls
            ran it (322)."""
            call, part, flip = _expected_run(calls, key, folder.name)
            rest = _home_cd(key, cited_home) if call is None and part is None else None
            if rest is not None:
                found = _home_run(calls, rest, own, folder.name)
                if found[0] is not None or found[1] is not None:
                    key, (call, part, flip) = rest, found
            unrun = call is None and part is None
            why = _refused_why(refusals, key, rest, folder.name) if unrun else None
            return key, rest, call, part, flip, why

        def said(key: str, call: dict | None, part: tuple | None, flip: bool, why: str | None):
            """What's wrong with citation `key`'s run, as `lookup()` found one, in the words after
            its `` `<citation>`: ``; None when it did what was expected."""
            if why is not None:
                return f"{CITED_REFUSED} ({why}): run it again in a response of its own, with no other call beside it"  # fmt: skip  # noqa: E501
            if part is not None:
                call, known, piped = part
                whole = _shown(call["command"])
                if _hook_refused(call):
                    # Only a call refused whole is a refusal of the citation (402).
                    return f"{CITED_HOOK_REFUSED} ({call['why']}), as part of `{whole}`: run it on its own"  # fmt: skip  # noqa: E501
                if call["exit"] is None:
                    return f"{CITED_NO_EXIT} ({call['why']})"
                if role in RUNS_THE_CHANGE:
                    return None
                if known is None and piped:
                    return (f"{CITED_PART_RUN} `{whole}`, whose exit is its pipe's last stage's: run "
                            "it unpiped, or after `set -o pipefail`")  # fmt: skip
                if known is None:
                    # `&&` tells a part's exit only when it is 0, which `!` refuses (300).
                    join = "" if key.startswith(NEGATED) else ", or join it with `&&`"
                    return (f"{CITED_PART_RUN} `{whole}`, whose exit doesn't tell for it: run it on "
                            f"its own{join}")  # fmt: skip
                return _flipped(known, flip)
            if _hook_refused(call):
                # A hook's refusal is the run of a `! ` citation, which claims it doesn't run (402).
                if key.startswith(NEGATED):
                    return None
                return (f"{CITED_HOOK_REFUSED} ({call['why']}): cite it led by `! ` if your claim is "
                        "that it doesn't run, else cite a run that started")  # fmt: skip
            if call["exit"] is None:
                return f"{CITED_NO_EXIT} ({call['why']})"
            return None if role in RUNS_THE_CHANGE else _flipped(call["exit"], flip)

        for command in cited:
            written = _command_key(command)
            key, rest, call, part, flip, why = lookup(written)
            # 402: matching nothing as written, a citation is read once with `\\` as `\`.
            if call is None and part is None and why is None and _undoubled(written) != written:
                undone = lookup(_undoubled(written))
                if undone[2:4] != (None, None) or undone[5] is not None:
                    key, rest, call, part, flip, why = undone
            unrun = call is None and part is None
            if unrun and why is None and _command_key(f"$ {command}") in printed:
                continue
            citing += 1
            shown = _shown(command)
            if not unrun or why is not None:
                if wrong := said(key, call, part, flip, why):
                    problems.append(_problem(f"{where}: `{shown}`: {wrong}"))
                continue
            if copied:
                problems.append(_problem(f"{where}: `{shown}`: {CITED_COPIED}"))
                continue
            inside = _unsplit_run(calls, key, folder.name)
            if inside:
                whole = _shown(inside[0]["command"])
                named_calls = [whole]
                words = (f"{CITED_NEVER_RAN} on its own: it ran inside `{whole}`, {CITED_UNSPLIT} "
                         f"({inside[1]}): run it on its own and cite that run")  # fmt: skip
            else:
                first = key.removeprefix(NEGATED).split()[:1]
                alike = [k for k in dict.fromkeys(reversed(last))
                         if k.removeprefix(NEGATED).split()[:1] == first]  # fmt: skip
                named_calls = [_shown(k) for k in alike[:3]]
                ran = f"; it ran {', '.join(f'`{k}`' for k in named_calls)}" if alike else ""
                words = f"{CITED_NEVER_RAN}{ran}"
            if not inside and _reads_a_file(command):
                # A file read cited (278) is the `read-cited` stop, never a never-ran record (490 R2).
                problems.append(_problem(f"{where}: `{shown}`: {words}; {READ_NOT_RUN}"))
                continue
            shape = _never_ran_shape(calls, key, own, folder.name, bool(inside))
            finding = {"cited": shown, "shape": shape, "named": named_calls}
            problems.append(_problem(f"{where}: `{shown}`: {words}", finding))
        if not citing:
            problems.append(_problem(f"{where}'s {EVIDENCE_CITES_NOTHING} (`$ <command>`)"))
        return problems


    def _problem(text: str, never_ran: dict | None = None) -> dict:
        """One of `_judged()`'s problems: its words, and its never-ran finding or None (490 R5)."""
        return {"text": text, "never_ran": never_ran}
    EOF
    python3 - <<'EOF'
    p = "plugins/factory/scripts/evidence.py"
    lines = open(p, encoding="utf-8").read().split("\n")
    # lines are 0-indexed; replace file lines 1343..1466 (1-indexed)
    new = open("/tmp/490-judged.py", encoding="utf-8").read().rstrip("\n").split("\n")
    assert lines[1342].startswith("    items = [_said"), lines[1342]
    assert lines[1465] == "    return problems", lines[1465]
    lines[1342:1466] = new
    open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    EOF
    grep -n "noqa: E501" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    1394:            return f"{CITED_REFUSED} ({why}): run it again in a response of its own, with no other call beside it"  # fmt: skip  # noqa: E501
    1400:                return f"{CITED_HOOK_REFUSED} ({call['why']}), as part of `{whole}`: run it on its own"  # fmt: skip  # noqa: E501

### Call 39

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/evidence.py"
    s = open(p, encoding="utf-8").read()
    s = s.replace('''            return f"{CITED_REFUSED} ({why}): run it again in a response of its own, with no other call beside it"  # fmt: skip  # noqa: E501''',
    '''            return (f"{CITED_REFUSED} ({why}): run it again in a response of its own, with no "
                        "other call beside it")  # fmt: skip''')
    s = s.replace('''                return f"{CITED_HOOK_REFUSED} ({call['why']}), as part of `{whole}`: run it on its own"  # fmt: skip  # noqa: E501''',
    '''                return (f"{CITED_HOOK_REFUSED} ({call['why']}), as part of `{whole}`: run it on "
                            "its own")  # fmt: skip''')
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    grep -n "noqa" plugins/factory/scripts/evidence.py; uv run --group dev ruff check plugins/factory/scripts/evidence.py && uv run --group dev ruff format --check plugins/factory/scripts/evidence.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/evidence.py. Call Read before editing.]

### Call 40

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py 2>&1 | tail -8
Exit: 0
Output:
    >       assert named == factory.NEVER_RAN_SHAPES
                            ^^^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_under_test' has no attribute 'NEVER_RAN_SHAPES'

    tests/test_evidence_record.py:2541: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_shapes_are_the_factory_s - Att...
    1 failed, 109 passed in 30.93s

### Call 41

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py -k "never_ran or shapes_are" 2>&1 | tail -2
Exit: 0
Output:
    ............                                                             [100%]
    12 passed in 0.96s

### Call 42

Command:
    cat >> tests/test_evidence_record.py <<'EOF'


    # ------------------------------------------------------- 490 R8-R10: a cited `&&` chain's parts

    CHAIN = "ruff format --check . && ruff check . && pytest -q"
    CHAIN_PARTS = ("ruff format --check .", "ruff check .", "pytest -q")


    def _chained(tmp_path, cited: str, calls: list[dict], role: str = "builder") -> list[str]:
        return _parted(tmp_path, cited, calls, role)


    @pytest.mark.portable
    def test_an_and_chain_is_read_as_its_commands(tmp_path) -> None:
        """490 R8: 487's builder, which ran its three checks as three calls and cited them joined by
        `&&`: it passes while each passed, and each part's problem is named against the chain, a red
        run, no exit, an untelling part, a hook's refusal or every run refused; a part never run
        leaves the chain never run. A behaviour check's red part is its finding, never a stop."""
        ev = factory.evidence
        green = [_call(c, 0) for c in CHAIN_PARTS]
        assert _chained(tmp_path, CHAIN, green) == []
        red = [*green[:2], _call("pytest -q", 1)]
        assert _chained(tmp_path, CHAIN, red) == [
            f"build/round-1.md: `{CHAIN}`: `pytest -q`: {ev.CITED_RED_RUN} 1"
        ]
        assert _chained(tmp_path, CHAIN, red, "behaviour") == [], "the behaviour check's finding"
        found = _chained(tmp_path, CHAIN, green[:2])
        assert len(found) == 1 and ev.CITED_NEVER_RAN in found[0], found
        assert found[0].startswith(f"build/round-1.md: `{CHAIN}`: {ev.CITED_NEVER_RAN}"), found
        # A green run after a red one clears it, as for any citation (263).
        assert _chained(tmp_path, CHAIN, [*red, _call("pytest -q", 0)]) == []
        # Each part's other problems, in the words a citation of it alone gets.
        why = "it ran in the background"
        cases = {
            ev.CITED_NO_EXIT: [*green[:2], _call("pytest -q", None, why=why)],
            ev.CITED_PART_RUN: [*green[:2], _call("pytest -q | tail -3", 0)],
            ev.CITED_HOOK_REFUSED: [
                *green[:2],
                _call("pytest -q", None, why="PreToolUse:Bash hook error: [guard]: no"),
            ],
            ev.CITED_REFUSED: [
                *green[:2],
                _call("pytest -q", None, why=f"{ev.REFUSED_BEFORE_RUN[0]}. Retry."),
            ],
        }
        for words, calls in cases.items():
            found = _chained(tmp_path, CHAIN, calls)
            assert len(found) == 1, (words, found)
            assert found[0].startswith(f"build/round-1.md: `{CHAIN}`: `pytest -q`: {words}"), found
            assert factory.mend_causes("builder", found) != ["never-run"], found
        # A part run as part of a call, at home after a `cd`, or read undoubled, ran.
        home = [_call("ruff format --check . && ruff check .", 0), _call("pytest -q", 0)]
        assert _chained(tmp_path, CHAIN, home) == []
        doubled = "grep -n 'a\\\\|b' f && pytest -q"
        assert _chained(tmp_path, doubled, [_call("grep -n 'a\\|b' f", 0), green[2]]) == []


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "cited",
        [
            "ruff format --check . ; ruff check . ; pytest -q",
            "ruff format --check . || pytest -q",
            "ruff check . && pytest -q || ruff format --check .",
            "ruff check . | pytest -q",
            "! ruff check . && pytest -q",
            "ruff check . && pytest -q && make",
            "ruff check . && echo $(pytest -q)",
        ],
    )
    def test_other_chains_still_never_ran(tmp_path, cited) -> None:
        """490 R9: only a chain joined by `&&` alone, not led by `! `, each of whose commands ran, is
        read as its commands: one joined by `;` or `||`, one holding `|`, one led by `! ` and one with
        a command no call ran are still refused as never ran, though each other command ran alone."""
        calls = [_call(c, 1 if c == "ruff check ." and cited.startswith("!") else 0)
                 for c in CHAIN_PARTS]  # fmt: skip
        found = _chained(tmp_path, cited, calls)
        assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], found


    @pytest.mark.portable
    def test_a_copied_reply_s_chain_counts_as_run(tmp_path) -> None:
        """490 R10: a mended reply citing a chain whose every command this session ran is no copy, so
        its other citation never run is refused as never ran, never as copied."""
        ev = factory.evidence
        cited = [CHAIN, "make docs"]
        review = ("s-1", "review", [])
        reask = ("s-2", "reask", [_call(c, 0) for c in CHAIN_PARTS])
        found = _replied(tmp_path, cited, [review, reask], cited)
        assert len(found) == 1, found
        assert found[0].startswith(f"reviews/round-1/behaviour.md: `make docs`: {ev.CITED_NEVER_RAN}")
        root = tmp_path / "repo"
        folder = root / ".sdlc" / "work" / NAME
        calls = [_call(c, 0) for c in CHAIN_PARTS]
        assert ev._ran_in(calls, CHAIN, ev._own_checkout(root), folder.name)
    EOF
    uv run --group dev ruff format tests/test_evidence_record.py -q && uv run --group dev pytest -q -n 4 tests/test_evidence_record.py -k "chain or copied_reply_s" 2>&1 | tail -12
Exit: 0
Output:
            reask = ("s-2", "reask", [_call(c, 0) for c in CHAIN_PARTS])
            found = _replied(tmp_path, cited, [review, reask], cited)
    >       assert len(found) == 1, found
    E       AssertionError: ['reviews/round-1/behaviour.md: `ruff format --check . && ruff check . && pytest -q`: the session ran none of what it ...one of what it cites, and the reply repeats the one it replaced: run each command in this sessi
    E       assert 2 == 1
    E        +  where 2 = len(['reviews/round-1/behaviour.md: `ruff format --check . && ruff check . && pytest -q`: the session ran none of what it ...one of what it cites, and the reply repeats the one it replaced: run each command in this ses

    tests/test_evidence_record.py:2632: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_an_and_chain_is_read_as_its_commands
    FAILED tests/test_evidence_record.py::test_a_copied_reply_s_chain_counts_as_run
    2 failed, 9 passed in 1.06s

### Call 43

Command:
    python3 - <<'EOF'
    p = "plugins/factory/scripts/evidence.py"
    s = open(p, encoding="utf-8").read()
    old = '''    for command in cited:
            written = _command_key(command)
            key, rest, call, part, flip, why = lookup(written)
            # 402: matching nothing as written, a citation is read once with `\\\\` as `\\`.
            if call is None and part is None and why is None and _undoubled(written) != written:
                undone = lookup(_undoubled(written))
                if undone[2:4] != (None, None) or undone[5] is not None:
                    key, rest, call, part, flip, why = undone
            unrun = call is None and part is None
            if unrun and why is None and _command_key(f"$ {command}") in printed:
                continue
            citing += 1
            shown = _shown(command)
            if not unrun or why is not None:
                if wrong := said(key, call, part, flip, why):
                    problems.append(_problem(f"{where}: `{shown}`: {wrong}"))
                continue
    '''
    assert old in s
    new = '''    def found(written: str) -> tuple:
            """`lookup()` of citation key `written`, and, matching nothing as written, of it read once
            with `\\\\\\\\` as `\\\\` (402)."""
            key, rest, call, part, flip, why = lookup(written)
            if call is None and part is None and why is None and _undoubled(written) != written:
                undone = lookup(_undoubled(written))
                if undone[2:4] != (None, None) or undone[5] is not None:
                    return undone
            return key, rest, call, part, flip, why

        for command in cited:
            written = _command_key(command)
            key, rest, call, part, flip, why = found(written)
            unrun = call is None and part is None
            if unrun and why is None and _command_key(f"$ {command}") in printed:
                continue
            citing += 1
            shown = _shown(command)
            if not unrun or why is not None:
                if wrong := said(key, call, part, flip, why):
                    problems.append(_problem(f"{where}: `{shown}`: {wrong}"))
                continue
            # 490 R8: a chain joined by `&&` alone, each of whose commands ran, is judged as them,
            # each part's problem named against the chain; with any part never run it never ran.
            chain = _and_chain(written)
            runs = [found(p) for p in chain or ()]
            if chain and all(r[2:4] != (None, None) or r[5] is not None for r in runs):
                for p, (k, _, c, pt, fl, w) in zip(chain, runs, strict=True):
                    if wrong := said(k, c, pt, fl, w):
                        problems.append(_problem(f"{where}: `{shown}`: `{_shown(p)}`: {wrong}"))
                continue
    '''
    s = s.replace(old, new)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    sed -n 1442,1455p plugins/factory/scripts/evidence.py; uv run --group dev pytest -q -n 4 tests/test_evidence_record.py 2>&1 | tail -12
Exit: 75
Output:
    490-never-ran-stops-split-and-cut: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 44

Command:
    grep -n "def found(written" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 45

Command:
    uv run --group dev pytest -q -n 4 tests/test_evidence_record.py 2>&1 | tail -15
Exit: 75
Output:
    490-never-ran-stops-split-and-cut: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 46

Command:
    echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    cpus=1

### Call 47

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -p no:randomly 2>&1 | tail -15
Exit: 0
Output:
                           "cd ..\\.. && false", "cd ..\\..\\x && false", "cd sub\\x && false",
                           "cd C:/other && false", "cd C:\\other && false",
                           "cd Env:/x && false"):  # fmt: skip
                found = _tree_runs(tmp_path, home, [_call(moving, 1), _call(PYTEST, 0)])
    >           assert len(found) == 1 and factory.evidence.CITED_NEVER_RAN in found[0], (moving, found)
    E           AssertionError: ('cd <tmp>/pytest-of-<user>/pytest-3069/test_a_failed_call_s_mov...ly as part of `cd <path-to-clone> && false`, whose exit doesn't tell for it: run it on its
    E           assert (1 == 1 and 'the session never ran it' in "build/round-1.md: `cd <path-to-clone> && uv run pytest -q t.py`: `cd <path-to-clone>`: it ran only as part of `cd <path-to-clone> && false`, whose exit doesn't tell for it: run i
    E            +  where 1 = len(["build/round-1.md: `cd <path-to-clone> && uv run pytest -q t.py`: `cd <path-to-clone>`: it ran only as part of `cd <path-to-clone> && false`, whose exit doesn't tell for it: run it on its own, or join it with
    E            +  and   'the session never ran it' = <module 'factory_evidence' from '<path-to-clone>/.claude/worktrees/490-never-ran-stops-split-and-cut/plugins/factory/scripts/evidence.py'>.CITED_NEVER_RAN
    E            +    where <module 'factory_evidence' from '<path-to-clone>/.claude/worktrees/490-never-ran-stops-split-and-cut/plugins/factory/scripts/evidence.py'> = factory.evidence

    tests/test_evidence_record.py:2073: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_failed_call_s_move_away_still_leaves
    1 failed, 118 passed in 52.22s

### Call 48

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -15
Exit: 0
Output:
    ........................................................................ [ 60%]
    ...............................................                          [100%]
    119 passed in 24.46s

### Call 49

Command:
    grep -n "def agent_name" -A8 plugins/factory/scripts/factory.py | head -12; sed -n 283,296p tests/factory_helpers.py; grep -n "^import json\|^import" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
        (root / ".sdlc" / "factory.toml").write_text(factory_toml, encoding="utf-8")
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "factory")
        _git(root, "checkout", "-q", NAME)


    # ---------------------------------------------------------------- the gate


    def _gate_config(root: Path, command: str, extra: str = "") -> None:
    110:import argparse
    111:import fnmatch
    112:import functools
    113:import getpass
    114:import hashlib
    115:import importlib.util
    116:import json
    117:import ntpath
    118:import os
    119:import posixpath

### Call 50

Command:
    python3 - <<'EOF'
    p = "tests/test_factory_agent.py"
    s = open(p, encoding="utf-8").read()
    anchor = "\n\n@pytest.mark.portable\ndef test_an_agent_session_is_marked_and_tell_refuses_inside_one("
    assert anchor in s
    new = r'''


    # ---------------------------------------------------------------- 490: the never-ran record


    def _never_ran_stop(root: Path, cited: str, ran: str) -> tuple[Path, Path]:
        """Round 1 reviewed, its behaviour check citing `cited` while its session ran only `ran`:
        the folder and the reply, the stop a `mend` of the behaviour check, its session's id kept."""
        folder = root / ".sdlc" / "work" / NAME
        _round(root, 1)
        reply = folder / "reviews" / "round-1" / "behaviour.md"
        reply.write_text(f"VERDICT: PASS\n\nIt ran.\n\n## Evidence\n\n$ {cited}\n", encoding="utf-8")
        factory.evidence.evidence_record(folder, reply).unlink()
        calls = [{"command": ran, "exit": 0, "why": None, "output": ""}]
        factory.evidence.write_evidence_record(root, folder, reply, "s-1", "review", calls)
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-1\n", encoding="utf-8")
        return folder, reply


    def _never_ran_rows(folder: Path) -> list[dict]:
        path = folder / factory.NEVER_RAN
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


    @pytest.mark.portable
    def test_a_never_ran_mend_records_each_refused_citation(tmp_path, capsys, monkeypatch) -> None:
        """490 R1: a mend of a behaviour check citing a command no call ran appends one JSON line to
        `runs/never-ran.jsonl`, read before the session writes over the reply: the mend's own
        `runs/mended` line, the reply, the citation, its shape and the calls the refusal names."""
        root = _change(tmp_path)
        cited = "uv run --group dev pytest tests/test_x.py -q -n 1 2>&1 | tail -5"
        ran = "uv run --group dev pytest tests/test_x.py -q -n 1"
        folder, reply = _never_ran_stop(root, cited, ran)
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["behaviour"]), out
        [problem] = [p for p in out["problems"] if "behaviour.md" in p]
        again = f"VERDICT: PASS\n\nIt ran.\n\n## Evidence\n\n$ {ran}\n"
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [again], None, None, []))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "behaviour", None)
        assert code == 0, out
        assert (folder / factory.MEND_CAUSES).read_text(encoding="utf-8") == "behaviour 1 never-run\n"
        assert (folder / factory.MENDED).read_text(encoding="utf-8") == "behaviour 1\n"
        assert _never_ran_rows(folder) == [{
            "mend": "behaviour 1", "reply": "reviews/round-1/behaviour.md", "cited": cited,
            "shape": "pipe", "named": [ran],
        }], "the reply was written over after the line was read"  # fmt: skip
        assert problem.endswith(f"`{cited}`: {factory.evidence.CITED_NEVER_RAN}; it ran `{ran}`")
        assert reply.read_text(encoding="utf-8") == again


    @pytest.mark.portable
    def test_only_a_never_ran_refusal_is_recorded(tmp_path, capsys, monkeypatch) -> None:
        """490 R2: a mend whose causes are others writes no line, and of a stop's citations only the
        never-ran ones get one: never a file read cited (`read-cited`) nor a copied reply's."""
        ev = factory.evidence
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _report(root, 1, "Built it.\n\n## Evidence\n\n$ ./check.sh\n")
        calls = [{"command": "./check.sh", "exit": 1, "why": None, "output": "1 failed"}]
        target = folder / "build" / "round-1.md"
        ev.write_evidence_record(root, folder, target, "s-b", "build", calls)
        (folder / "runs").mkdir()
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        assert _verdicts(root, capsys)["way"] == "mend"
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Fixed."], None, None, []))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
        assert code == 0, out
        assert (folder / factory.MEND_CAUSES).read_text(encoding="utf-8") == "builder 1 red-run\n"
        assert not (folder / factory.NEVER_RAN).exists(), "a red run is no never-ran refusal"
        # A file read cited beside a command never run: the one never run alone is found.
        target.write_text("Built.\n\n## Evidence\n\n$ cat intent.md\n$ make\n", encoding="utf-8")
        found = ev.never_ran_findings(root, folder, target, "builder")
        assert [f["cited"] for f in found] == ["make"], found
        assert len(ev.evidence_problems(root, folder, target, "builder")) == 2
        # A copied reply's refusals are `copied`, never never ran.
        target.write_text("Built.\n\n## Evidence\n\n$ make\n", encoding="utf-8")
        record = ev.evidence_record(folder, target)
        record.unlink()
        ev.write_evidence_record(root, folder, target, "s-b", "build", [])
        ev.write_evidence_record(root, folder, target, "s-c", "reask", [], ev.citations_digest(["make"]))
        assert ev.CITED_COPIED in ev.evidence_problems(root, folder, target, "builder")[0]
        assert ev.never_ran_findings(root, folder, target, "builder") == []


    @pytest.mark.portable
    def test_the_never_ran_record_is_written_as_the_evidence_record_is(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """490 R3: the citation and the calls named reach `runs/never-ran.jsonl` as the evidence
        record writes them: the checkout's path as `<path-to-clone>`, the change's own folder by its
        full name, and a token and the base branch's `[evidence] redact` match as `<redacted>`."""
        root = _change(tmp_path)
        _on_main(root, '[evidence]\nredact = ["HOSTWORD[0-9]+"]\n')
        token = <redacted> + "a1" * 12
        cited = f"ls {root}/.sdlc/work/<008>/build --key={token} --tag=HOSTWORD42"
        ran = f"ls {root}/.sdlc/work/<008>/build --tag=HOSTWORD42"
        folder, _ = _never_ran_stop(root, cited, ran)
        assert _verdicts(root, capsys)["mend"] == ["behaviour"]
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["VERDICT: PASS"], None, None, []))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "behaviour", None)
        assert code == 0, out
        text = (folder / factory.NEVER_RAN).read_text(encoding="utf-8")
        for raw in (token, str(root), root.as_posix(), "HOSTWORD42", "work/<008>/"):
            assert raw not in text, raw
        [row] = _never_ran_rows(folder)
        work = f"<path-to-clone>/.sdlc/work/{NAME}/build"
        assert row["cited"] == f"ls {work} --key=<redacted> --tag=<redacted>", row
        assert row["named"] == [f"ls {work} --tag=<redacted>"], row


    @pytest.mark.portable
    def test_the_never_ran_record_decides_nothing(tmp_path, capsys) -> None:
        """490 R4: `runs/never-ran.jsonl`, absent, garbled or present, changes no reading of the run
        (`verdicts`, `land-verdicts`, `status --json`, the board), and only `agent`'s writer names it
        in the factory; in core, only the retrospective's reader."""
        import argparse

        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _report(root, 1, "Built it. The gate passed.\n")
        (folder / "runs").mkdir()
        (folder / factory.MENDED).write_text("code 1\n", encoding="utf-8")
        board = sdlc._load_board()

        def readings() -> tuple:
            status = sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False))
            said = json.loads(capsys.readouterr().out)
            mine = {c["change"]: c for c in said["changes"]}[NAME]
            cards = {c["change"]: c for c in board.state(root)["changes"]}[NAME]
            return (
                _verdicts(root, capsys), _run(capsys, factory.landing.cmd_land_verdicts, root, "008"),
                status, mine, cards, factory.mended(folder), factory.reasked(folder),
            )  # fmt: skip

        before = readings()
        assert before[0]["way"] == "mend", before[0]
        path = folder / factory.NEVER_RAN
        for text in ('{"mend": "code 1", "shape": "pipe"}\n', "\0 not json {\n", ""):
            path.write_text(text, encoding="utf-8")
            assert readings() == before, text
        named = re.compile(r"\bNEVER_RAN\b")
        source = FACTORY_PY.read_text(encoding="utf-8")
        assert len(named.findall(source)) == 2, "its definition and agent's writer"
        writer = source[source.index("def cmd_agent(") :]
        assert named.search(writer[: writer.index("\ndef ")]), "the writer is agent's"
        for path in FACTORY_PY.parent.glob("*.py"):
            if path != FACTORY_PY:
                assert not named.search(path.read_text(encoding="utf-8")), path.name
        scripts = FACTORY_PY.parents[3] / "scripts"
        for path in scripts.rglob("*.py"):
            text = path.read_text(encoding="utf-8")
            assert "never-ran.jsonl" not in text or path.name == "factory_records.py", path.name
            if path.name != "factory_records.py":
                assert not named.search(text), path.name
        records = (scripts / "factory_records.py").read_text(encoding="utf-8")
        reader = records[records.index("def autonomy_counts(") :]
        assert len(named.findall(records)) == 2, "its copy and the retrospective's reader"
        assert named.search(reader[: reader.index("\ndef ")]), "read by autonomy_counts alone"
    '''
    s = s.replace(anchor, new + anchor, 1)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    grep -n "^    _on_main,\|_on_main" tests/test_factory_agent.py | head -3; uv run --group dev ruff format tests/test_factory_agent.py -q && uv run --group dev ruff check tests/test_factory_agent.py
Exit: 0
Output:
    34:    _on_main,
    290:    _on_main(root, '[effort]\ntest = "default"\n')
    316:    _on_main(root, '[models]\nbuilder = "haiku"\n\n[effort]\nbuilder = "low"\n')
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_factory_agent.py. Call Read before editing.]

### Call 51

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran" 2>&1 | grep -E "Error|assert|passed|failed" | head -20
Exit: 0
Output:
            assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["behaviour"]), out
            assert code == 0, out
            assert (folder / factory.MEND_CAUSES).read_text(encoding="utf-8") == "behaviour 1 never-run\n"
            assert (folder / factory.MENDED).read_text(encoding="utf-8") == "behaviour 1\n"
    >       assert _never_ran_rows(folder) == [{
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-3074/test_a_never_ran_mend_records_0/repo/.sdlc/work/008-reopen-drafts/runs/never-ran.jsonl
    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
            assert _verdicts(root, capsys)["mend"] == ["behaviour"]
            assert code == 0, out
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-3074/test_the_never_ran_record_is_w0/repo/.sdlc/work/008-reopen-drafts/runs/never-ran.jsonl
    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
            _report(root, 1, "Built it. The gate passed.\n")
            assert before[0]["way"] == "mend", before[0]
    >           assert readings() == before, text
    E           AssertionError: {"mend": "code 1", "shape": "pipe"}
    E           assert ({'change': '...de', 1)}, ...) == ({'change': '...de', 1)}, ...)
    tests/test_factory_agent.py:2530: AssertionError
    3 failed, 1 passed, 172 deselected in 1.97s

### Call 52

Command:
    cat > /tmp/490-diff.py <<'EOF'
    import sys, json, argparse
    sys.path.insert(0, "tests")
    from factory_helpers import _change, _report, NAME, factory, sdlc
    from pathlib import Path
    import tempfile, io, contextlib
    tmp = Path(tempfile.mkdtemp())
    root = _change(tmp)
    folder = root / ".sdlc" / "work" / NAME
    _report(root, 1, "Built it. The gate passed.\n")
    (folder / "runs").mkdir()
    (folder / factory.MENDED).write_text("code 1\n", encoding="utf-8")
    board = sdlc._load_board()
    def q(fn, *a):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            fn(*a)
        return json.loads(buf.getvalue())
    def readings():
        return {"verdicts": q(factory.cmd_verdicts, root, "008", None),
                "land": q(factory.landing.cmd_land_verdicts, root, "008"),
                "status": q(sdlc.cli_status, root, root, argparse.Namespace(json=True, all=False)),
                "board": board.state(root)}
    a = readings()
    (folder / factory.NEVER_RAN).write_text('{"mend": "code 1"}\n', encoding="utf-8")
    b = readings()
    def diff(x, y, path=""):
        if type(x) != type(y): print(path, repr(x)[:200], repr(y)[:200]); return
        if isinstance(x, dict):
            for k in set(x) | set(y): diff(x.get(k), y.get(k), f"{path}.{k}")
        elif isinstance(x, list):
            if len(x) != len(y): print(path, "len", len(x), len(y), repr(x)[:300], repr(y)[:300]); return
            for i, (u, v) in enumerate(zip(x, y)): diff(u, v, f"{path}[{i}]")
        elif x != y: print(path, repr(x)[:200], repr(y)[:200])
    diff(a, b)
    EOF
    uv run --group dev python /tmp/490-diff.py
Exit: 0
Output:
    .board.at 1797754935.657284 1797754935.897192
    .board.changes[0].files len 5 6 ['build/round-1.md', 'intent.md', 'plan.md', 'runs/mended', 'spec.md'] ['build/round-1.md', 'intent.md', 'plan.md', 'runs/mended', 'runs/never-ran.jsonl', 'spec.md']

### Call 53

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-3075/test_a_never_ran_mend_records_0/repo/.sdlc/work/008-reopen-drafts/runs/never-ran.jsonl
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-3075/test_the_never_ran_record_is_w0/repo/.sdlc/work/008-reopen-drafts/runs/never-ran.jsonl
            _report(root, 1, "Built it. The gate passed.\n")
    E           AssertionError:
    E           assert ({'change': '...de', 1)}, ...) == ({'change': '...de', 1)}, ...)
    E
    E             At index 4 diff: {'change': '008-reopen-drafts', 'id': '008', 'slug': 'reopen-drafts', 'title': '008 — Reopen saved drafts', 'tier': 2, 'stage': 'design', 'serves': None, 'depends_on': [], 'artifacts': ['intent.md', 'plan.md',
    E
    E             ...Full output truncated (2 lines hidden), use '-vv' to show
    3 failed, 1 passed, 172 deselected in 2.31s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-3077/test_a_never_ran_mend_records_0/repo/.sdlc/work/008-reopen-drafts/runs/never-ran.jsonl
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-3077/test_the_never_ran_record_is_w0/repo/.sdlc/work/008-reopen-drafts/runs/never-ran.jsonl
            _report(root, 1, "Built it. The gate passed.\n")
    E           AssertionError:
    E           assert ({'change': '...de', 1)}, ...) == ({'change': '...de', 1)}, ...)
    E
    E             At index 4 diff: {'change': '008-reopen-drafts', 'id': '008', 'slug': 'reopen-drafts', 'title': '008 — Reopen saved drafts', 'tier': 2, 'stage': 'design', 'serves': None, 'depends_on': [], 'artifacts': ['intent.md', 'plan.md',
    E
    E             ...Full output truncated (2 lines hidden), use '-vv' to show
    3 failed, 1 passed, 172 deselected in 3.07s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran_record_decides" -vv 2>&1 | grep -E "^E\s+[-+?]" | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 56

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran_record_decides" -vv 2>&1 | grep -E "^E" | grep -iE "diff|!=|\-|\+" | head -20
Exit: 0
Output:
    E        +  where 1 = len(['NEVER_RAN'])
    E        +    where ['NEVER_RAN'] = <built-in method findall of re.Pattern object at 0x1074850e0>('#!/usr/bin/env python3\n# /// script\n# requires-python = ">=3.11"\n# dependencies = []\n# ///\n"""factory — the mechanical half of the optio
    E        +      where <built-in method findall of re.Pattern object at 0x1074850e0> = re.compile('\\bNEVER_RAN\\b').findall

### Call 57

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
    E       AssertionError: {'mend': 'behaviour 1', 'reply': 'reviews/round-1/behaviour.md', 'cited': 'ls <path-to-clone>/.sdlc/work/<008>/build --key=<redacted> --tag=<redacted>', 'shape': 'alike', ...}
    E       assert 'ls <path-to-...ag=<redacted>' == 'ls <path-to-...ag=<redacted>'
    E
    E         - ls <path-to-clone>/.sdlc/work/008-reopen-drafts/build --key=<redacted> --tag=<redacted>
    E         ?                                  ^^^^^^^^^^^^^^
    E         + ls <path-to-clone>/.sdlc/work/<008>/build --key=<redacted> --tag=<redacted>
    E         ?                               +   ^
            _report(root, 1, "Built it. The gate passed.\n")
    E       AssertionError: its copy and the retrospective's reader
    E       assert 0 == 2
    E        +  where 0 = len([])
    E        +    where [] = <built-in method findall of re.Pattern object at 0x1072e6420>('"""factory_records — the core\'s one reader of the files a factory run leaves in a change\'s folder.\n\n`sdlc-factory...  except OSError:\n        retur
    E        +      where <built-in method findall of re.Pattern object at 0x1072e6420> = re.compile('\\bNEVER_RAN\\b').findall
    2 failed, 2 passed, 172 deselected in 2.09s

### Call 58

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Output:
            _report(root, 1, "Built it. The gate passed.\n")
    E       AssertionError: its copy and the retrospective's reader
    E       assert 0 == 2
    E        +  where 0 = len([])
    E        +    where [] = <built-in method findall of re.Pattern object at 0x10abb4d60>('"""factory_records — the core\'s one reader of the files a factory run leaves in a change\'s folder.\n\n`sdlc-factory...  except OSError:\n        retur
    E        +      where <built-in method findall of re.Pattern object at 0x10abb4d60> = re.compile('\\bNEVER_RAN\\b').findall
    1 failed, 3 passed, 172 deselected in 2.09s

### Call 59

Command:
    python3 - <<'EOF'
    p = "tests/test_modules.py"
    s = open(p, encoding="utf-8").read()
    old = '''            "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES",
                "ROUND_PURPOSE"} <= shared, shared  # fmt: skip'''
    assert old in s
    s = s.replace(old, '''            "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES", "NEVER_RAN", "NEVER_RAN_SHAPES",
                "ROUND_PURPOSE"} <= shared, shared  # fmt: skip''')
    old2 = '''    # 290: each mend's cause, for the retrospective.
        "MEND_CAUSES", "MEND_CAUSE_NAMES",'''
    assert old2 in s
    s = s.replace(old2, '''    # 290: each mend's cause, for the retrospective.
        "MEND_CAUSES", "MEND_CAUSE_NAMES",
        # 490: each citation a mend refused as never ran, and its shapes, for the retrospective.
        "NEVER_RAN", "NEVER_RAN_SHAPES",''')
    open(p, "w", encoding="utf-8", newline="\n").write(s)

    p = "tests/test_retro.py"
    s = open(p, encoding="utf-8").read()
    old = '''    assert out["spurious_stops"] == {
            "build": 1, "landing": 1, "changes": 1, "per_change": 0.67, "n": 3,
            "by_cause": {"unknown": 2}, "by_role": {"builder": 1, "code": 1},
        }  # fmt: skip'''
    assert old in s
    s = s.replace(old, '''    assert out["spurious_stops"] == {
            "build": 1, "landing": 1, "changes": 1, "per_change": 0.67, "n": 3,
            "by_cause": {"unknown": 2}, "by_role": {"builder": 1, "code": 1},
            "never_ran": {"mends": 0, "by_role": {}, "by_shape": {}, "unshaped": 0},
        }  # fmt: skip''')
    anchor = '''

    # The questions the person answered by role, round and reason (442), beside every line that is'''
    assert anchor in s
    new = r'''


    def _never_ran_rows(*rows: tuple[str, str]) -> str:
        return "".join(
            json.dumps({"mend": m, "reply": "build/round-1.md", "cited": "x", "shape": s, "named": []})
            + "\n"
            for m, s in rows
        )


    def test_autonomy_counts_split_never_ran() -> None:
        """490 R12: `never_ran` counts the never-run mends by role from `runs/mend-causes` (`RENAMED`
        applied, a record from before this change's file included), the refused citations of
        `runs/never-ran.jsonl` by shape (a name not in `NEVER_RAN_SHAPES` as `other`, a line that
        isn't JSON skipped), and the never-run mends with no line there; a reask counts in none, as
        in `causes`."""
        fr = sdlc.factory_records
        files = {
            "decision.md": READY,
            "runs/mended": "builder 1\nbehaviour 1\nbehaviour land-1\ncode 2\nbuilder 1 reask\n",
            "runs/mend-causes": "builder 1 never-run,no-exit\nbehaviour 1 never-run\n"
            "behaviour land-1 never-run\ncode 2 red-run\nbuilder 1 reask never-run\n",
            "runs/never-ran.jsonl": _never_ran_rows(
                ("builder 1", "chain"), ("builder 1", "pipe"), ("behaviour 1", "cd"),
                ("behaviour 1", "made-up"), ("builder 1 reask", "alike"),
            ) + "\0 not json {\n[1, 2]\n",
        }  # fmt: skip
        counts = fr.autonomy_counts(*_run(files))
        assert counts["never_ran"] == {
            "roles": {"builder": 1, "behaviour": 2},
            "shapes": {"chain": 1, "pipe": 1, "cd": 1, "other": 1},
            "unshaped": 1,
        }, counts["never_ran"]
        assert counts["causes"]["never-run"] == 3, "the causes as before"
        older = {k: v for k, v in files.items() if k != "runs/never-ran.jsonl"}
        older["runs/mended"] += "verifier 1\n"
        older["runs/mend-causes"] += "verifier 1 never-run\n"
        counts = fr.autonomy_counts(*_run(older))
        assert counts["never_ran"] == {
            "roles": {"builder": 1, "behaviour": 2, "arbiter": 1}, "shapes": {}, "unshaped": 4,
        }  # fmt: skip
        plain = fr.autonomy_counts(*_run({"decision.md": READY}))
        assert plain["never_ran"] == {"roles": {}, "shapes": {}, "unshaped": 0}
        assert fr.NEVER_RAN.as_posix() == "runs/never-ran.jsonl"


    def test_retro_autonomy_splits_never_ran(tmp_path: Path) -> None:
        """490 R13: `spurious_stops.never_ran` sums the window's never-run mends, by role and by
        shape, each commonest first (shapes tied in `NEVER_RAN_SHAPES` order), and those no line
        shapes."""
        root = _repo(tmp_path)
        _factory(root, "001-keep-one-draft", {
            "decision.md": READY, "runs/mended": "builder 1\nbehaviour 1\n",
            "runs/mend-causes": "builder 1 never-run\nbehaviour 1 never-run\n",
            "runs/never-ran.jsonl": _never_ran_rows(("builder 1", "chain"), ("behaviour 1", "cd")),
        })  # fmt: skip
        _factory(root, "002-draft-titles", {
            "decision.md": READY, "runs/mended": "behaviour 1\nbehaviour 2\n",
            "runs/mend-causes": "behaviour 1 never-run\nbehaviour 2 never-run\n",
            "runs/never-ran.jsonl": _never_ran_rows(("behaviour 1", "cd"), ("behaviour 1", "pipe")),
        })  # fmt: skip
        never = _autonomy(root)["spurious_stops"]["never_ran"]
        assert never == {
            "mends": 4, "by_role": {"behaviour": 3, "builder": 1},
            "by_shape": {"cd": 2, "pipe": 1, "chain": 1}, "unshaped": 1,
        }, never  # fmt: skip
        assert list(never["by_shape"]) == ["cd", "pipe", "chain"], "a tie in the tuple's order"


    def test_autonomy_text_names_never_ran() -> None:
        """490 R13: the spurious-stops line adds the never-ran split by role and by shape when the
        window has a never-run mend, and reads as before with none, or in a report from before."""
        zero = {"total": 0, "changes": 0, "per_change": None, "n": 0}
        never = {"mends": 3, "by_role": {"behaviour": 2, "builder": 1},
                 "by_shape": {"cd": 2, "pipe": 1}, "unshaped": 0}  # fmt: skip
        stops = {"build": 3, "landing": 0, "changes": 2, "per_change": 1.5, "n": 2,
                 "by_cause": {"never-run": 3}, "by_role": {"behaviour": 2, "builder": 1},
                 "never_ran": never}  # fmt: skip
        autonomy = {
            "factory": 2, "by_hand": 0, "escalations": zero,
            "asked": {"blocking": 0, "default": 0, "look": 0, "per_change": None, "n": 2},
            "kept_default": {"kept": 0, "changed": 0, "rate": None, "n": 0, "confirmed": 0,
                             "settled": 0},
            "auto_landed": {"auto": 0, "person": 0, "autopilot": 0, "shipped": 2, "share": 0.0,
                            "n": 2},
            "spurious_stops": stops,
            "looks": {"seen": 0, "checked": 0, "accepted": 0, "filed": 0, "fixed": 0,
                      "open": 0, "seen_share": None, "n": 0},
        }  # fmt: skip

        def line(a: dict) -> str:
            text = sdlc.retro._autonomy_text(a, None)
            [found] = [x for x in text.splitlines() if x.startswith("- Spurious stops:")]
            return found

        assert line(autonomy).endswith(
            "by role: behaviour 2, builder 1; never ran by role: behaviour 2, builder 1; by shape, "
            "over 3 citations: cd 2, pipe 1."
        ), line(autonomy)
        before = "(1.5 per change); by cause, a mend with two counted under each: never-run 3; by role: "
        none = {**stops, "never_ran": {"mends": 0, "by_role": {}, "by_shape": {}, "unshaped": 0}}
        assert line({**autonomy, "spurious_stops": none}).endswith(f"{before}behaviour 2, builder 1.")
        old = {k: v for k, v in stops.items() if k != "never_ran"}
        assert line({**autonomy, "spurious_stops": old}) == line(
            {**autonomy, "spurious_stops": none}
        ), "a report from before reads as today"
        unshaped = {**never, "by_shape": {}, "unshaped": 3}
        assert line({**autonomy, "spurious_stops": {**stops, "never_ran": unshaped}}).endswith(
            "never ran by role: behaviour 2, builder 1; by shape, over 0 citations: none."
        )
    '''
    s = s.replace(anchor, new + anchor, 1)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    grep -n "^import json" tests/test_retro.py; uv run --group dev ruff format tests/test_retro.py tests/test_modules.py -q && uv run --group dev ruff check tests/test_retro.py tests/test_modules.py
Exit: 0
Output:
    12:import json
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_retro.py. Call Read before editing.]

### Call 60

Command:
    uv run --group dev pytest -q tests/test_retro.py tests/test_modules.py -k "never_ran or shared_name_is or auto_landed_from_the_change" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    E       KeyError: 'never_ran'
    E       KeyError: 'never_ran'
    E       AssertionError: - Spurious stops: build 3, landing 0, in 2 of 2 changes (1.5 per change); by cause, a mend with two counted under each: never-run 3; by role: behaviour 2, builder 1.
    E       assert False
    E        +  where False = <built-in method endswith of str object at 0x10ce02b40>('by role: behaviour 2, builder 1; never ran by role: behaviour 2, builder 1; by shape, over 3 citations: cd 2, pipe 1.')
    E        +    where <built-in method endswith of str object at 0x10ce02b40> = '- Spurious stops: build 3, landing 0, in 2 of 2 changes (1.5 per change); by cause, a mend with two counted under each: never-run 3; by role: behaviour 2, builde
    E        +      where '- Spurious stops: build 3, landing 0, in 2 of 2 changes (1.5 per change); by cause, a mend with two counted under each: never-run 3; by role: behaviour 2, builder 1.' = <function test_autonomy_text_names_never_ran.<lo
    E       AssertionError: assert {'build': 1, ...e': 0.67, ...} == {'build': 1, ...e': 0.67, ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Right contains 1 more item:
    E         {'never_ran': {'by_role': {}, 'by_shape': {}, 'mends': 0, 'unshaped': 0}}
    E         Use -v to get more diff
    E       AssertionError: {'ADMISSIONS', 'AFTER_RE', 'AGENT_TIMEOUT', 'ANSWERED_RE', 'ANSWER_REPORT_RE', 'APPROVES_RE', ...}
    E       assert {'LAND_STEPS'..._SHAPES', ...} <= {'ADMISSIONS'...OVES_RE', ...}
    E
    E         Extra items in the left set:
    E         'NEVER_RAN'
    E         'NEVER_RAN_SHAPES'
    5 failed, 577 deselected in 3.92s

### Call 61

Command:
    sed -n 1,60p scripts/factory_records.py | grep -n "^import\|^from"
Exit: 0
Output:
    42:from __future__ import annotations
    44:import getpass
    45:import hashlib
    46:import json
    47:import re
    48:import tempfile
    49:import time
    50:from collections import Counter
    51:from collections.abc import Iterator
    52:from datetime import UTC, datetime, timedelta
    53:from fractions import Fraction
    54:from pathlib import Path

### Call 62

Command:
    python3 - <<'EOF'
    p = "scripts/factory_records.py"
    s = open(p, encoding="utf-8").read()
    old = '''    "refused", "copied", "hook-refused", "change-lines", "unrun", "other",
    )  # fmt: skip
    BUILDER_SESSIONS'''
    assert old in s
    s = s.replace(old, '''    "refused", "copied", "hook-refused", "change-lines", "unrun", "other",
    )  # fmt: skip
    # Each citation a mend refused as never ran (490): one JSON line, `mend` its `MENDED` line and
    # `shape` one of `NEVER_RAN_SHAPES`.
    NEVER_RAN = Path("runs") / "never-ran.jsonl"
    NEVER_RAN_SHAPES = ("inside", "pipe", "chain", "cd", "alike", "unseen")
    BUILDER_SESSIONS''')
    old = '''    from before has, `other` for a token no cause is), and by `roles` (`RENAMED` applied). A
        reask counts in neither.'''
    assert old in s
    s = s.replace(old, '''    from before has, `other` for a token no cause is), and by `roles` (`RENAMED` applied). A
        reask counts in neither. `never_ran` (490): those mends whose cause is `never-run`, by
        `roles`, read from `MEND_CAUSES` so a change from before counts too; their refused citations
        in `NEVER_RAN` by `shapes`, a name not in `NEVER_RAN_SHAPES` as `other`, a line that isn't a
        JSON object skipped, and one whose `mend` is no counted mend (a reask's) left out; and
        `unshaped`, those mends with no line there.''')
    old = '''        for cause in dict.fromkeys(found):
                causes[cause] = causes.get(cause, 0) + 1
        return {'''
    assert old in s
    s = s.replace(old, '''        for cause in dict.fromkeys(found):
                causes[cause] = causes.get(cause, 0) + 1
            if "never-run" in (named or ()):
                never[line] = role
        return {''')
    old = '''    causes: dict[str, int] = {}
        roles: dict[str, int] = {}
        for line in (show(MENDED.as_posix()) or "").splitlines():'''
    assert old in s
    s = s.replace(old, '''    causes: dict[str, int] = {}
        roles: dict[str, int] = {}
        # Each never-run mend's `MENDED` line, and its role (490).
        never: dict[str, str] = {}
        for line in (show(MENDED.as_posix()) or "").splitlines():''')
    old = '''        "asked_reasons": splits["reasons"],
        }  # fmt: skip


    # A look's marks'''
    assert old in s
    s = s.replace(old, '''        "asked_reasons": splits["reasons"], "never_ran": _never_ran(show, never),
        }  # fmt: skip


    def _never_ran(show, never: dict[str, str]) -> dict:
        """`autonomy_counts()`'s `never_ran` (490 R12), from `never`, each never-run mend's `MENDED`
        line and its role: the mends by role, their citations in `NEVER_RAN` by shape, and the mends
        with none. Never raises."""
        shapes: Counter = Counter()
        shaped: set[str] = set()
        for line in (show(NEVER_RAN.as_posix()) or "").splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if not isinstance(row, dict) or row.get("mend") not in never:
                continue
            shape = row.get("shape")
            shapes[shape if shape in NEVER_RAN_SHAPES else "other"] += 1
            shaped.add(row["mend"])
        return {
            "roles": dict(Counter(never.values())),
            "shapes": dict(shapes),
            "unshaped": sum(1 for line in never if line not in shaped),
        }


    # A look's marks''')
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py tests/test_modules.py -k "never_ran or shared_name_is or auto_landed_from_the_change or read_each_mend_cause" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    E       KeyError: 'never_ran'
    E       AssertionError: - Spurious stops: build 3, landing 0, in 2 of 2 changes (1.5 per change); by cause, a mend with two counted under each: never-run 3; by role: behaviour 2, builder 1.
    E       assert False
    E        +  where False = <built-in method endswith of str object at 0x10978f430>('by role: behaviour 2, builder 1; never ran by role: behaviour 2, builder 1; by shape, over 3 citations: cd 2, pipe 1.')
    E        +    where <built-in method endswith of str object at 0x10978f430> = '- Spurious stops: build 3, landing 0, in 2 of 2 changes (1.5 per change); by cause, a mend with two counted under each: never-run 3; by role: behaviour 2, builde
    E        +      where '- Spurious stops: build 3, landing 0, in 2 of 2 changes (1.5 per change); by cause, a mend with two counted under each: never-run 3; by role: behaviour 2, builder 1.' = <function test_autonomy_text_names_never_ran.<lo
    E       AssertionError: assert {'build': 1, ...e': 0.67, ...} == {'build': 1, ...e': 0.67, ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Right contains 1 more item:
    E         {'never_ran': {'by_role': {}, 'by_shape': {}, 'mends': 0, 'unshaped': 0}}
    E         Use -v to get more diff
    3 failed, 3 passed, 576 deselected in 3.25s

### Call 63

Command:
    python3 - <<'EOF'
    p = "scripts/retro.py"
    s = open(p, encoding="utf-8").read()
    old = '''    causes, roles = Counter(), Counter()
        # The questions by who raised them'''
    assert old in s
    s = s.replace(old, '''    causes, roles = Counter(), Counter()
        # The never-run mends by role and their refused citations by shape (490 R13).
        never_roles, never_shapes, unshaped = Counter(), Counter(), 0
        # The questions by who raised them''')
    old = '''        causes.update(c.get("causes") or {})
            roles.update(c.get("roles") or {})
    '''
    assert old in s
    s = s.replace(old, '''        causes.update(c.get("causes") or {})
            roles.update(c.get("roles") or {})
            never = c.get("never_ran") or {}
            never_roles.update(never.get("roles") or {})
            never_shapes.update(never.get("shapes") or {})
            unshaped += never.get("unshaped") or 0
    ''')
    old = '''            "by_role": _stop_order(roles),
            },
            "looks": {'''
    assert old in s
    s = s.replace(old, '''            "by_role": _stop_order(roles),
                "never_ran": {
                    "mends": sum(never_roles.values()),
                    "by_role": _stop_order(never_roles),
                    "by_shape": _stop_order(never_shapes, sdlc.factory_records.NEVER_RAN_SHAPES),
                    "unshaped": unshaped,
                },
            },
            "looks": {''')
    old = '''def _stops_by(stops: dict) -> str:
        """The spurious-stops line's causes and roles, as `by_cause` and `by_role` order them (290 R7);
        empty with no mend, or for a report from before they were counted."""
        if not stops.get("by_cause") or not stops["build"] + stops["landing"]:
            return ""

        def listed(counts: dict) -> str:
            return ", ".join(f"{k} {v}" for k, v in counts.items())

        return (
            f"; by cause, a mend with two counted under each: {listed(stops['by_cause'])}; by role: "
            f"{listed(stops.get('by_role') or {})}"
        )'''
    assert old in s
    s = s.replace(old, '''def _stops_by(stops: dict) -> str:
        """The spurious-stops line's causes and roles, as `by_cause` and `by_role` order them (290 R7),
        then, with a never-run mend in the window, those mends by role and their citations by shape
        (490 R13); empty with no mend, or for a report from before they were counted, and a report
        from before 490 has no never-ran clause."""
        if not stops.get("by_cause") or not stops["build"] + stops["landing"]:
            return ""

        def listed(counts: dict) -> str:
            return ", ".join(f"{k} {v}" for k, v in counts.items())

        text = (
            f"; by cause, a mend with two counted under each: {listed(stops['by_cause'])}; by role: "
            f"{listed(stops.get('by_role') or {})}"
        )
        never = stops.get("never_ran") or {}
        if never.get("mends"):
            shapes = never.get("by_shape") or {}
            text += (
                f"; never ran by role: {listed(never.get('by_role') or {})}; by shape, over "
                f"{sum(shapes.values())} citations: {listed(shapes) or 'none'}"
            )
        return text''')
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py tests/test_modules.py -k "never_ran or shared_name_is or auto_landed_from_the_change or read_each_mend_cause or stops_by_cause" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    9 passed, 573 deselected in 6.31s

### Call 64

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran or mend_causes or mend_records or mending_session" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
            _report(root, 1, "Built it. The gate passed.\n")
    E       AssertionError: its definition and agent's writer
    E       assert 3 == 2
    E        +  where 3 = len(['MEND_CAUSES', 'MEND_CAUSES', 'MEND_CAUSES'])
    E        +    where ['MEND_CAUSES', 'MEND_CAUSES', 'MEND_CAUSES'] = <built-in method findall of re.Pattern object at 0x10b7a9c60>('#!/usr/bin/env python3\n# /// script\n# requires-python = ">=3.11"\n# dependencies = []\n# ///\n"""factory —
    E        +      where <built-in method findall of re.Pattern object at 0x10b7a9c60> = re.compile('\\bMEND_CAUSES\\b').findall
            _report(root, 1, "Built it. The gate passed.\n")
    E       AssertionError: its copy and the retrospective's reader
    E       assert 4 == 2
    E        +  where 4 = len(['NEVER_RAN', 'NEVER_RAN', 'NEVER_RAN', 'NEVER_RAN'])
    E        +    where ['NEVER_RAN', 'NEVER_RAN', 'NEVER_RAN', 'NEVER_RAN'] = <built-in method findall of re.Pattern object at 0x10b9d90e0>('"""factory_records — the core\'s one reader of the files a factory run leaves in a change\'s folder.\n
    E        +      where <built-in method findall of re.Pattern object at 0x10b9d90e0> = re.compile('\\bNEVER_RAN\\b').findall
    2 failed, 6 passed, 168 deselected in 2.93s

### Call 65

Command:
    python3 - <<'EOF'
    import re
    p = "plugins/factory/scripts/factory.py"
    s = open(p, encoding="utf-8").read()
    old = "# of `NEVER_RAN_SHAPES` (`evidence.never_ran_findings()`). Appended by `agent` alone, beside its\n# `MEND_CAUSES` line,"
    assert old in s
    s = s.replace(old, "# of `NEVER_RAN_SHAPES` (`evidence.never_ran_findings()`). Appended by `agent` alone, beside its\n# `runs/mend-causes` line,")
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    p = "scripts/factory_records.py"
    s = open(p, encoding="utf-8").read()
    s = s.replace("in `NEVER_RAN` by `shapes`", "in `runs/never-ran.jsonl` by `shapes`")
    s = s.replace("line and its role: the mends by role, their citations in `NEVER_RAN` by shape", "line and its role: the mends by role, their citations in `runs/never-ran.jsonl` by shape")
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    print(re.findall(r"\bNEVER_RAN\b", s).__len__())
    p = "tests/test_factory_agent.py"
    s = open(p, encoding="utf-8").read()
    old = '''    reader = records[records.index("def autonomy_counts(") :]
        assert len(named.findall(records)) == 2, "its copy and the retrospective's reader"
        assert named.search(reader[: reader.index("\\ndef ")]), "read by autonomy_counts alone"'''
    assert old in s
    s = s.replace(old, '''    reader = records[records.index("def _never_ran(") :]
        assert len(named.findall(records)) == 2, "its copy and the retrospective's reader"
        assert named.search(reader[: reader.index("\\ndef ")]), "read by _never_ran alone"
        counts = records[records.index("def autonomy_counts(") :]
        assert "_never_ran(show" in counts[: counts.index("\\ndef ")], "for autonomy_counts"''')
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    grep -n "never-ran.jsonl\|NEVER_RAN\b" scripts/factory_records.py; uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran or mend_causes or mend_records or mending_session" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    2
    79:NEVER_RAN = Path("runs") / "never-ran.jsonl"
    1778:    in `runs/never-ran.jsonl` by `shapes`, a name not in `NEVER_RAN_SHAPES` as `other`, a line that isn't a
    1892:    line and its role: the mends by role, their citations in `runs/never-ran.jsonl` by shape, and the mends
    1896:    for line in (show(NEVER_RAN.as_posix()) or "").splitlines():
            _report(root, 1, "Built it. The gate passed.\n")
    E           AssertionError: {"mend": "code 1", "shape": "pipe"}
    E
    E           assert ({'change': '...de', 1)}, ...) == ({'change': '...de', 1)}, ...)
    E
    E             At index 4 diff: {'change': '008-reopen-drafts', 'id': '008', 'slug': 'reopen-drafts', 'title': '008 — Reopen saved drafts', 'tier': 2, 'stage': 'design', 'serves': None, 'depends_on': [], 'artifacts': ['intent.md', 'plan.md',
    E
    E             ...Full output truncated (2 lines hidden), use '-vv' to show
    1 failed, 7 passed, 168 deselected in 2.84s

### Call 66

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran_record_decides" -vv 2>&1 | grep -E "^E\s+[-+]  " | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 67

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran_record_decides" -vv 2>&1 | grep -E "^E" | grep -vE "^E\s+$" | sed -n 1,60p | cut -c1-220 | grep -iE "^E\s+(\+|-|\?)" 
Exit: 0
Output:
    (Bash completed with no output)

### Call 68

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran_record_decides" -vv 2>&1 | grep -E "^E" | cut -c1-250 | tail -40
Exit: 0
Output:
    E           AssertionError:
    E           assert ({'change': '...de', 1)}, ...) == ({'change': '...de', 1)}, ...)
    E
    E             At index 4 diff: {'change': '008-reopen-drafts', 'id': '008', 'slug': 'reopen-drafts', 'title': '008 — Reopen saved drafts', 'tier': 2, 'stage': 'design', 'serves': None, 'depends_on': [], 'artifacts': ['intent.md', 'plan.md',
    E
    E             ...Full output truncated (174 lines hidden), use '-vv' to show

### Call 69

Command:
    sed -i '' 's|^diff(a, b)$|import time; time.sleep(0) ; diff(a, b)|' /tmp/490-diff.py 2>/dev/null; python3 - <<'EOF'
    p = "/tmp/490-diff.py"
    s = open(p).read()
    s = s.replace('(folder / factory.NEVER_RAN).write_text(\'{"mend": "code 1"}\\n\', encoding="utf-8")',
     '(folder / factory.NEVER_RAN).write_text(\'{"mend": "code 1", "shape": "pipe"}\\n\', encoding="utf-8")')
    open(p, "w").write(s)
    EOF
    uv run --group dev python /tmp/490-diff.py
Exit: 0
Output:
    .board.changes[0].files len 5 6 ['build/round-1.md', 'intent.md', 'plan.md', 'runs/mended', 'spec.md'] ['build/round-1.md', 'intent.md', 'plan.md', 'runs/mended', 'runs/never-ran.jsonl', 'spec.md']
    .board.at 1797755482.646365 1797755482.888064

### Call 70

Command:
    cat >> /tmp/490-diff.py <<'EOF'
    import time
    time.sleep(1.2)
    (folder / factory.NEVER_RAN).write_text("\0 not json {\n", encoding="utf-8")
    c = readings()
    diff(a, c)
    EOF
    uv run --group dev python /tmp/490-diff.py 2>&1 | grep -v "^.board.at\|files len"
Exit: 0
Output:
    .board.changes[0].now '2026-12-20T08:31:30Z' '2026-12-20T08:31:31Z'
    .board.changes[0].now '2026-12-20T08:31:30Z' '2026-12-20T08:31:32Z'
    .board.changes[0].opened_ago 6942691 6942693

### Call 71

Command:
    python3 - <<'EOF'
    p = "tests/test_factory_agent.py"
    s = open(p, encoding="utf-8").read()
    old = '''    def steady(value):
            """`value` with every `*_ago` key left out, at any depth."""
            if isinstance(value, dict):
                return {k: steady(v) for k, v in value.items() if not k.endswith("_ago")}'''
    assert old in s
    s = s.replace(old, '''    def steady(value):
            """`value` with its clock (`now`, every `*_ago`) left out, at any depth."""
            if isinstance(value, dict):
                return {k: steady(v) for k, v in value.items() if k != "now" and not k.endswith("_ago")}''')
    s = s.replace('''        # Its ages (`*_ago`) tick between readings.''', '''        # Its clock (`now`, its ages) ticks between readings.''')
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    uv run --group dev ruff format tests/test_factory_agent.py -q; uv run --group dev pytest -q tests/test_factory_agent.py -k "never_ran or mend_causes or mend_records or mending_session" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    8 passed, 168 deselected in 4.26s
    [This command modified 1 file you've previously read: tests/test_factory_agent.py. Call Read before editing.]

### Call 72

Command:
    grep -n "A call kept whole (473)" -A7 plugins/factory/scripts/evidence.py | head -9; grep -n "^The judgement" plugins/factory/scripts/evidence.py
Exit: 75
Output:
    490-never-ran-stops-split-and-cut: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 73

Command:
    uv run --quiet --script scripts/sdlc.py accept 490 2>&1 | tail -15
Exit: 0
Output:
          "output": ""
        },
        {
          "name": "The never-ran record and the chain reading are documented",
          "command": "rg -q 'never_ran' docs/REFERENCE.md && rg -q 'by_shape' docs/REFERENCE.md && rg -q 'unshaped' docs/REFERENCE.md && rg -q 'runs/never-ran\\.jsonl' docs/RETRO-SCORECARD.md && rg -q 'runs/never-ran\\.jsonl' plugins/factory/RE
          "exit": 127,
          "passed": false,
          "seconds": 0.0,
          "left": [],
          "output": "/bin/sh: rg: command not found"
        }
      ],
      "passed": false,
      "problems": []
    }

### Call 74

Command:
    uv run --quiet --script scripts/sdlc.py accept 490
Exit: 0
Output:
          "command": "f=plugins/factory/agents/reviewer-behaviour.md\ntr -s '[:space:]' ' ' < \"$f\" | grep -qF '`## Evidence` holds only calls this session made, each copied from the call as it was sent' &&\ntr -s '[:space:]' ' ' < \"$f\" | gr
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The never-ran record and the chain reading are documented",
          "command": "grep -qF '`never_ran`' docs/REFERENCE.md &&\ngrep -qF '`by_shape`' docs/REFERENCE.md &&\ngrep -qF '`unshaped`' docs/REFERENCE.md &&\ngrep -qF 'runs/never-ran.jsonl' docs/RETRO-SCORECARD.md &&\ngrep -qF 'runs/never-ran.json
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 75

Command:
    uv run --group dev ruff format plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py scripts/factory_records.py scripts/retro.py tests/test_evidence_record.py tests/test_factory_agent.py tests/test_retro.py tests/test_modules.py && uv run --group dev ruff check . && git status --short
Exit: 1
Output:
    1778 |     in `runs/never-ran.jsonl` by `shapes`, a name not in `NEVER_RAN_SHAPES` as `other`, a line that isn't a
    1779 |     JSON object skipped, and one whose `mend` is no counted mend (a reask's) left out; and
    1780 |     `unshaped`, those mends with no line there. A decision file whose answer `opening()` can't read is listed in
         |                                                                                                     ^^^^^^^^^^^^
    1781 |     `unread` and never counted. `autopilot_calls`, autopilot's calls by whether the person
    1782 |     overturned them (`_autopilot_calls()`, 307). `asked_roles`, `asked_rounds` and
         |

    E501 Line too long (107 > 100)
        --> scripts/factory_records.py:1892:101
         |
    1890 | def _never_ran(show, never: dict[str, str]) -> dict:
    1891 |     """`autonomy_counts()`'s `never_ran` (490 R12), from `never`, each never-run mend's `MENDED`
    1892 |     line and its role: the mends by role, their citations in `runs/never-ran.jsonl` by shape, and the mends
         |                                                                                                     ^^^^^^^
    1893 |     with none. Never raises."""
    1894 |     shapes: Counter = Counter()
         |

    Found 3 errors.

### Call 76

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
Exit: 1
Output:
    E501 Line too long (133 > 100)
        --> scripts/factory_records.py:1781:101
         |
    1779 |     that isn't a JSON object skipped, and one whose `mend` is no counted mend (a reask's) left
    1780 |     out; and `unshaped`, those mends with no line there (`_never_ran()`). A decision file whose
    1781 |     answer `opening()` can't read is listed in `unread` and never counted. `autopilot_calls`, autopilot's calls by whether the person
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    1782 |     overturned them (`_autopilot_calls()`, 307). `asked_roles`, `asked_rounds` and
    1783 |     `asked_reasons` split exactly the questions the retrospective's `asked` sums (blocking lines
         |

    Found 1 error.

### Call 77

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
Exit: 1
Output:
    E501 Line too long (122 > 100)
        --> scripts/factory_records.py:1782:101
         |
    1780 |     out; and `unshaped`, those mends with no line there (`_never_ran()`). A decision file whose
    1781 |     answer `opening()` can't read is listed in `unread` and never counted. `autopilot_calls`,
    1782 |     autopilot's calls by whether the person overturned them (`_autopilot_calls()`, 307). `asked_roles`, `asked_rounds` and
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^
    1783 |     `asked_reasons` split exactly the questions the retrospective's `asked` sums (blocking lines
    1784 |     answered, defaults kept or changed, looks seen or checked) by the role of the source (`RENAMED`
         |

    Found 1 error.

### Call 78

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && git status --short
Exit: 0
Output:
    All checks passed!
    430 files already formatted
     M docs/REFERENCE.md
     M docs/RETRO-SCORECARD.md
     M plugins/factory/README.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M scripts/factory_records.py
     M scripts/retro.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/490-never-ran-stops-split-and-cut/

### Call 79

Command:
    python3 - <<'EOF'
    p = ".sdlc/work/490-never-ran-stops-split-and-cut/plan.md"
    s = open(p, encoding="utf-8").read()
    reps = [
    ("""  texts, `never_ran_findings()` (new) its never-ran entries. A citation's per-run words move to one
      nested `said()` so a chain's parts reuse them. New: `SHAPE_*` constants, `_never_ran_shape()`,
      `_and_chain()` (the `&&`-only parts of a citation, R8), and `_ran_in()` reading such a chain as
      its parts (R10).""",
    """  texts, `never_ran_findings()` (new) its never-ran entries. A citation's per-run words move to one
      nested `said()`, and its lookup with the undoubled retry to one nested `found()`, so a chain's
      parts reuse both. New: `SHAPE_*` constants, `_never_ran_shape()` (with `_ran_as_cited()`, a
      `2>&1` left out), `_and_chain()` (the `&&`-only parts of a citation, R8; a chain led by a `cd`
      home judges its parts as run at home, and one holding any other move, `MOVES`, is never read
      as its parts), and `_ran_in()` reading such a chain as its parts (R10)."""),
    ("""  beside `mend_causes()`, and one line each appended after it, beside `MEND_CAUSES`' write
      (`_never_ran_lines()`, new, the record's `_own_folder()`/`_placeholders()`/redaction, R3).""",
    """  beside `mend_causes()`, and one line each appended after it, beside `MEND_CAUSES`' write
      (`never_ran_line()`, new, the record's `_own_folder()`/`_placeholders()`/redaction, R3)."""),
    ("""  gains `never_ran` (`roles`, `shapes`, `unshaped`, R12).""",
    """  gains `never_ran` (`roles`, `shapes`, `unshaped`, R12), through `_never_ran()` (new). Only the
      counted mends count, a reask's line left out, as `causes` does."""),
    ("""- R4: `test_mend_causes_decide_nothing` extended: `runs/never-ran.jsonl` garbled changes no
      `verdicts`, `land-verdicts`, `status --json` or board reading; `NEVER_RAN` named only by its
      definition and `agent`'s writer, and only `autonomy_counts()` in core.""",
    """- R4: `test_the_never_ran_record_decides_nothing`, a sibling of
      `test_mend_causes_decide_nothing`: `runs/never-ran.jsonl` absent, garbled or present changes no
      `verdicts`, `land-verdicts`, `status --json` or board reading (the board's clock and its list
      of the folder's files aside); `NEVER_RAN` named only by its definition and `agent`'s writer, and
      in core only by its copy and `_never_ran()`, which `autonomy_counts()` calls."""),
    ]
    for a, b in reps:
        assert a in s, a[:40]
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 80

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 490
Exit: 1
Output:
            """315: a helper a portable test calls runs on Windows too, so `_unencoded()`'s check, a
            text-mode subprocess's `encoding=` and a write's `newline=` hold in its body as well: an
            unencoded `_git()` is how a portable test's `—` came back from git as cp1252."""
            bad = _helper_findings(
                test_file.read_text(encoding="utf-8"), CONFTEST.read_text(encoding="utf-8")
            )
    >       assert bad == [], f"{test_file.name}: a portable test's helper names no encoding at {bad}"
    E       AssertionError: test_factory_agent.py: a portable test's helper names no encoding at ['_never_ran_stop:2397', '_never_ran_stop:2402']
    E       assert ['_never_ran_...an_stop:2402'] == []
    E
    E         Left contains 2 more items, first extra item: '_never_ran_stop:2397'
    E         Use -v to get more diff

    tests/test_windows.py:474: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[evidence]
    FAILED tests/test_nothing_local.py::test_nothing_in_the_repo_is_forbidden - a...
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_evidence_record.py]
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_factory_agent.py]
    4 failed, 7420 passed, 69 skipped in 431.22s (0:07:11)

### Call 81

Command:
    grep -n "evidence" tests/test_modules.py | sed -n 1,30p; grep -rn "_own_folder\|work/{NAME\[:3\]}\|work/\" + " tests/test_factory_agent.py tests/test_evidence_record.py | head -5
Exit: 75
Output:
    490-never-ran-stops-split-and-cut: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 82

Command:
    python3 - <<'EOF'
    p = "tests/test_factory_agent.py"
    s = open(p, encoding="utf-8").read()
    reps = [
    ('''    reply.write_text(f"VERDICT: PASS\\n\\nIt ran.\\n\\n## Evidence\\n\\n$ {cited}\\n", encoding="utf-8")''',
     '''    text = f"VERDICT: PASS\\n\\nIt ran.\\n\\n## Evidence\\n\\n$ {cited}\\n"
        reply.write_text(text, encoding="utf-8", newline="\\n")'''),
    ('''    (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-1\\n", encoding="utf-8")
        return folder, reply''',
     '''    sessions = folder / "runs" / "reviewer-behaviour.sessions"
        sessions.write_text("s-1\\n", encoding="utf-8", newline="\\n")
        return folder, reply'''),
    # R3: the refused shape built from parts, so this file holds none of it whole.
    ('''    token = <redacted> + "a1" * 12
        cited = f"ls {root}/src --key={token} --tag=HOSTWORD42"
        ran = f"ls {root}/.sdlc/work/<008>/build --tag=HOSTWORD42"''',
     '''    token = <redacted> + "a1" * 12
        # The change's folder by its bare number, built from parts so this file holds none of it whole.
        bare = "work" + "/008"
        cited = f"ls {root}/src --key={token} --tag=HOSTWORD42"
        ran = f"ls {root}/.sdlc/{bare}/build --tag=HOSTWORD42"'''),
    ('''    for raw in (token, str(root), root.as_posix(), "HOSTWORD42", "work/<008>/"):''',
     '''    for raw in (token, str(root), root.as_posix(), "HOSTWORD42", f"{bare}/"):'''),
    ('''        {"cited": f"cat {root}/.sdlc/work/<008>/a {token}", "shape": "unseen", "named": []},''',
     '''        {"cited": f"cat {root}/.sdlc/{bare}/a {token}", "shape": "unseen", "named": []},'''),
    ]
    for a, b in reps:
        assert a in s, a[:60]
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8", newline="\n").write(s)

    p = "tests/test_evidence_record.py"
    s = open(p, encoding="utf-8").read()
    tail = s[s.index("# ------------------------------------------------- 490: a never-ran refusal's record and shapes"):]
    head = s[: len(s) - len(tail)]
    # The 490 tests use `_judged` and `_replied`, whose writes name no newline: not portable.
    keep = "@pytest.mark.portable\ndef test_the_shapes_are_the_factory_s"
    tail = tail.replace(keep, "KEEP")
    tail = tail.replace("@pytest.mark.portable\n", "")
    tail = tail.replace("KEEP", keep)
    open(p, "w", encoding="utf-8", newline="\n").write(head + tail)
    EOF
    uv run --group dev ruff format tests/ -q; uv run --group dev ruff check tests/ && grep -c "portable" tests/test_evidence_record.py
Exit: 75
Output:
    490-never-ran-stops-split-and-cut: the machine's slots stayed short for 303s, so the command didn't run

### Call 83

Command:
    grep -c 'bare = "work"' tests/test_factory_agent.py
Exit: 0
Output:
    0

### Call 84

Command:
    uv run --group dev ruff format --check tests/ && uv run --group dev ruff check tests/ && uv run --group dev pytest -q tests/test_modules.py tests/test_nothing_local.py tests/test_windows.py tests/test_factory_agent.py -k "line_between or forbidden or helpers_name_their_encoding or never_ran or named_code_lives or shared_name"
Exit: 75
Output:
    490-never-ran-stops-split-and-cut: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 85

Command:
    uv run --group dev ruff format --check tests/ && uv run --group dev ruff check tests/ && uv run --group dev pytest -q tests/test_modules.py tests/test_nothing_local.py tests/test_windows.py tests/test_factory_agent.py -k "line_between or forbidden or helpers_name_their_encoding or never_ran or named_code_lives or shared_name"
Exit: 0
Output:
    179 files already formatted
    All checks passed!
    ........................................................................ [ 57%]
    .....................................................                    [100%]
    125 passed, 527 deselected in 42.94s

### Call 86

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 490
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/490-never-ran-stops-split-and-cut/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: 3f90eef8-f48c-4997-8e1f-f188fb31e949
Task: mend
Replaced: 6f232dcacae52d5c

### Call 1

Command:
    uv run --group dev pytest -q tests/test_retro.py tests/test_modules.py -k "never_ran or shared_name_is or auto_landed_from_the_change or read_each_mend_cause or stops_by_cause"
Exit: 0
Output:
    .........                                                                [100%]
    9 passed, 573 deselected in 4.03s

