# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 16347aae-84f7-41c1-9c02-3dcacd303fb2
Task: build

### Call 1

Command:
    ls .sdlc/work/343-idle-and-rest-causes && cat .sdlc/work/343-idle-and-rest-causes/intent.md .sdlc/work/343-idle-and-rest-causes/spec.md && cat .sdlc/work/343-idle-and-rest-causes/plan.md; git status --short; git log --oneline -3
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
    ?? .sdlc/work/343-idle-and-rest-causes/
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module

### Call 2

Command:
    wc -l scripts/metrics.py scripts/closing.py scripts/factory_records.py scripts/retro.py && grep -n "READY_CAUSES\|def ready_split\|def lead_time\|def lead_trailer\|LEAD_PARTS\|wait_\|idle" scripts/metrics.py | head -80
Exit: 0
Output:
    1153:    landed (None while it hasn't): an idle gap before then is blocked, not away."""
    1154:    idle = cfg["idle_minutes"] * 60
    1176:        if gap <= idle:
    1724:LEAD_PARTS = ("queued", "agents", "idle", "ready_wait", "landing")
    1727:def lead_time(
    1736:    (`LEAD_PARTS`): any of `first`, `ready` and `landing` may be None, and a part that needs one
    1760:        out["idle"] = (ready - first).total_seconds() - agents
    1771:READY_CAUSES = ("checks", "asked", "train", "slot", "rest")
    1774:def ready_split(
    1780:    """`ready_wait`, `ready` to `end`, in seconds by cause (`READY_CAUSES`): each of `timed`'s
    1797:    out = dict.fromkeys(READY_CAUSES, 0.0)
    1799:    for cause in READY_CAUSES[:3]:
    1807:    left = window - sum(out[c] for c in READY_CAUSES[:3])
    1813:def lead_trailer(lead: dict, source: str, split: dict | None = None) -> str:
    1815:    `ready_split()`'s `split` and a `ready_wait`, its five `wait_<cause>` fields follow
    1816:    `ready_wait=`, `wait_rest` the minutes the other four leave, so they add up to it."""
    1817:    fields = {k: _minutes(lead[k]) for k in ("lead", *LEAD_PARTS) if k in lead}
    1822:        for c in READY_CAUSES[:-1]:
    1824:            waits[f"wait_{c}"] = _minutes(total) - before
    1826:        waits["wait_rest"] = max(0, fields["ready_wait"] - before)

### Call 3

Command:
    grep -n "_ready_split\|_lead_line\|_lead_marks\|ready_split\|lead_trailer\|idle\|factory_records\.\|def _supervised\|answer" scripts/closing.py | head -80
Exit: 0
Output:
    305:    on its branch (`factory_records.session_models()`)."""
    306:    return sdlc.factory_records.session_models(_branch_files(main, branch, folder)[0])
    319:def _lead_marks(
    345:            main, "show", f"{branch}:{folder}/{sdlc.factory_records.COSTS.as_posix()}"
    347:        timed = sdlc.factory_records.timed_rows(costs or "")
    373:def _ready_split(
    382:    """A factory change's `ready_wait`, `ready` to `end`, by cause (`metrics.ready_split()`, 308
    384:    (`factory_records.ready_waits()`); `asked`, each dialog naming the change, its `answer`
    395:        if e.get("kind") == "answer" and e.get("ts") is not None
    406:    return sdlc.metrics.ready_split(ready, end, timed, slot)
    409:def _lead_line(
    430:        first, ready, landing, intervals, source = _lead_marks(
    439:            split = _ready_split(main, branch, folder, events, ready, landing or closed, closed)
    440:        return sdlc.metrics.lead_trailer(parts, source, split), None
    472:        counts = sdlc.factory_records.spec_counts(show, listing)
    486:    exception text for the person running close (`_lead_line()`), shown in close's report and
    491:    decision = sdlc.factory_records.DECISION_FILE
    532:            lead, missing = _lead_line(main, branch, folder, text, way == "factory", events, errors)
    1005:    # Nowhere to mirror to is an answer; a target set up wrong is a refusal.
    1411:    refusal is the answer. It never asks: no terminal prompt for credentials and stdin closed, so a

### Call 4

Command:
    sed -n 120,160p scripts/metrics.py && sed -n 1700,1840p scripts/metrics.py
Exit: 0
Output:
            waits, total, before = {}, 0.0, 0
            for c in READY_CAUSES[:-1]:
                total += split.get(c) or 0
                waits[f"wait_{c}"] = _minutes(total) - before
                before = _minutes(total)
            waits["wait_rest"] = max(0, fields["ready_wait"] - before)
            keys = list(fields)
            at = keys.index("ready_wait") + 1
            fields = {k: fields[k] for k in keys[:at]} | waits | {k: fields[k] for k in keys[at:]}
        return f"Sdlc-Lead: {_pairs(fields)} source={_word(source)}"


    # The longest a value of `Sdlc-Runtime` may be: a version or a model's name, never a sentence.
    RUNTIME_CAP = 64


    def runtime_trailer(events: list[dict], role_models, plugin: str | None) -> str | None:
        """What the change ran on as the `Sdlc-Runtime` line: the Claude Code versions and models of
        its `runtime` events, the factory roles' models (`role_models`, from `runs/costs.jsonl`) and
        the plugin's version, each part sorted, deduplicated and a word; a part not known is left out,

### Call 5

Command:
    sed -n 20,50p scripts/closing.py && sed -n 225,560p scripts/closing.py
Exit: 0
Output:
                ran = sdlc.metrics.runtime_trailer(events, list(models), sdlc.plugin_version())
            except Exception:
                summary["coverage"] += " runtime=failed"
                ran = None
            spec = _spec_trailer(main, branch, folder, text, tier, summary)
            tail = [line for line in (lead, ran, spec) if line]
            return summary, sdlc.metrics.trailers(summary) + extra + tail

        def from_history(reason: str) -> tuple[dict, list[str]]:
            now = datetime.now(UTC)
            start = _day_start(created, now)
            summary = sdlc.metrics.history_summary(
                (now - start).total_seconds(), way, tier, settings, reason
            )
            return finish(summary, [])

        if not settings["transcripts"]:
            return from_history("metrics.transcripts is off")
        try:
            dirs = sdlc._project_dirs(main)

### Call 6

Command:
    grep -n "^def \|^[A-Z_]* = \|^[A-Z_]*: " scripts/factory_records.py | head -150
Exit: 0
Output:
    1061:def reconsider_section(text: str) -> str | None:
    1072:def reconsider_look(text: str) -> str | None:
    1085:def spec_counts(show, listing) -> dict | None:
    1151:def resolved_files(text: str) -> list[str]:
    1158:def pipeline_counts(show, listing) -> dict | None:
    1213:def session_roles(show, listing) -> dict[str, str]:
    1230:def session_models(show) -> dict[str, str]:
    1246:def gate_kind(name: str) -> str | None:
    1254:def gate_seconds(text: str) -> list[float]:
    1260:RUN_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
    1263:def _run_time(value: object) -> datetime | None:
    1270:def _json_rows(text: str) -> list[dict]:
    1282:def timed_rows(text: str) -> list[tuple[datetime, datetime, str]]:
    1294:def ejections(show) -> list[dict]:
    1301:def land_asks(listing) -> int:
    1307:def spend_rows(show, dropped: bool = False) -> dict:
    1350:def land_sinces(text: str) -> list[datetime]:
    1355:def landing_accepts(text: str) -> int:
    1365:def ready_waits(text: str) -> dict[str, list[tuple[datetime, datetime]]]:
    1376:def train_spans(text: str, closed: datetime) -> list[tuple[datetime, datetime]]:

### Call 7

Command:
    sed -n 1,47p scripts/factory_records.py && sed -n 1240,1400p scripts/factory_records.py && grep -n "def read_gate_attempts" -A40 scripts/factory_records.py && grep -n "HAND_GATE\|GATE_SECONDS\|WAITED" scripts/factory_records.py
Exit: 0
Output:
    1515-        elif attempts and (m := BUILD_RE.match(line)):
    1516-            attempts[-1]["build"] = m.group(1)
    1517-        elif attempts and line.startswith("Exit: "):
    1518-            attempts[-1]["exit"] = line[len("Exit: ") :].strip()
    1519-        elif attempts and (m := SECONDS_RE.match(line)):
    1520-            attempts[-1]["seconds"] = float(m.group(1))
    1521-        elif attempts and (m := WAITED_RE.match(line)):
    1522-            attempts[-1]["waited"] = float(m.group(1))
    1523-    return attempts
    1524-
    1525-
    1526-def _login() -> str | None:
    1527-    """The login name, as pytest names its temp folder by it; None when the platform can't say.
    1528-    A copy of `factory.py`'s `_login()`."""
    1529-    try:
    1415:WAITED_RE = re.compile(r"^Waited: (\d+(?:\.\d+)?)\s*$")
    1422:HAND_GATE = Path("build") / "gate.md"
    1433:    HAND_GATE.as_posix(),
    1434:    (HAND_GATE.parent / "round-1.md").as_posix(),
    1521:        elif attempts and (m := WAITED_RE.match(line)):

### Call 8

Command:
    grep -n "TASKS\b\|^TASKS\|\"decided\"\|\"direct\"\|\"reask\"" plugins/factory/scripts/factory.py | head -20; grep -n "def record_cost" -A40 plugins/factory/scripts/factory.py | grep -n "task\|role\|round\|started\|ended" | head; grep -n "ready_causes\|READY_CAUSES\|READY_NAMES\|def lead_view" scripts/retro.py
Exit: 0
Output:
    5974:             "rework": "rework", "approve": "approve", "direct": "direct"}  # fmt: skip
    5977:RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")
    2:6461-    folder: Path, session: str, role: str, model: str, figures: dict,
    3:6462-    started: str | None = None, ended: str | None = None, tagged: dict | None = None,
    5:6464-    """Add one run's figures to the change's `runs/costs.jsonl`, with its session, role and
    6:6465-    model, when it `started` and `ended` (`_utc_now()`'s form, taken around the `claude` call:
    8:6467-    `purpose`, `task`, and `round` or `land` (`cmd_agent()`). Numbers and names only, never a
    12:6471-    times = {k: v for k, v in (("started", started), ("ended", ended)) if v}
    13:6472-    row = {"session": session, "role": role, "model": model, **figures, **times, **(tagged or {})}
    21:6480-    last reported total summed (Claude Code's API-equivalent figure, not a bill), split `by_role`
    41:6500-    usd, by_role, by_model = 0.0, {}, {}
    1500:# What a ready change waited on (`metrics.READY_CAUSES`, 308), as the report names each.
    1501:READY_NAMES = {
    1512:def lead_view(changes: list[dict]) -> dict:
    1517:    `ready_causes`, each of `metrics.READY_CAUSES`' share of `ready_wait` over the changes whose
    1548:    keys = [f"wait_{c}" for c in sdlc.metrics.READY_CAUSES]
    1556:        for c in sdlc.metrics.READY_CAUSES
    1561:        "ways": ways, "shares": shares, "ready_causes": causes,
    1577:    causes = lead.get("ready_causes") or {}
    1580:        by = ", ".join(f"{READY_NAMES[k]} {round(v['share'] * 100)}%" for k, v in causes.items())

### Call 9

Command:
    sed -n 1490,1600p scripts/retro.py; sed -n 6455,6478p plugins/factory/scripts/factory.py; grep -n "round\b\|\"round\"" plugins/factory/scripts/factory.py | grep -n "tagged\|purpose" | head
Exit: 0
Output:
        folder: Path, session: str, role: str, model: str, figures: dict,
        started: str | None = None, ended: str | None = None, tagged: dict | None = None,
    ) -> None:  # fmt: skip
        """Add one run's figures to the change's `runs/costs.jsonl`, with its session, role and
        model, when it `started` and `ended` (`_utc_now()`'s form, taken around the `claude` call:
        what `sdlc`'s close times the change's lead from), and what `tagged` says it was for: its
        `purpose`, `task`, and `round` or `land` (`cmd_agent()`). Numbers and names only, never a
        prompt or a reply."""
        path = folder / COSTS
        path.parent.mkdir(parents=True, exist_ok=True)
        times = {k: v for k, v in (("started", started), ("ended", ended)) if v}
        row = {"session": session, "role": role, "model": model, **figures, **times, **(tagged or {})}
        line = json.dumps(row)
        with path.open("a", encoding="utf-8", newline="\n") as f:
            f.write(line + "\n")


    def run_cost(folder: Path) -> dict:
    335:5955:# Each task's purpose, but those `purpose_of()` reads from the round (`ROUND_PURPOSE`).
    370:6467:    `purpose`, `task`, and `round` or `land` (`cmd_agent()`). Numbers and names only, never a

### Call 10

Command:
    grep -n "tagged = \|tagged\[" -A4 plugins/factory/scripts/factory.py | head -30; grep -n "READY_CAUSES\|ready_split\|wait_slot\|wait_rest\|HAND_GATE\|def test_close_splits_a_factory\|def test_ready_split\|def test_lead_trailer\|def test_ready_causes\|def test_every_shared_name" tests/*.py | head -40
Exit: 0
Output:
    tests/test_metrics.py:2049:    assert sum(read[f"wait_{c}"] for c in metrics.READY_CAUSES) == read["ready_wait"] == 2, short
    tests/test_hand_gate.py:178:    return (_folder(root) / sdlc.factory_records.HAND_GATE).read_text(encoding="utf-8")
    tests/test_hand_gate.py:237:    assert not (_folder(repo) / sdlc.factory_records.HAND_GATE).exists()
    tests/test_hand_gate.py:239:        repo / ".sdlc" / "work" / "008-other-thing" / sdlc.factory_records.HAND_GATE
    tests/test_hand_gate.py:488:    raw = (_folder(repo) / sdlc.factory_records.HAND_GATE).read_bytes()
    tests/test_hand_gate.py:544:    _write(_folder(repo) / sdlc.factory_records.HAND_GATE, text)
    tests/test_hand_gate.py:777:    before = (_folder(repo) / sdlc.factory_records.HAND_GATE).read_bytes()
    tests/test_hand_gate.py:791:    assert (_folder(repo) / sdlc.factory_records.HAND_GATE).read_bytes() == before
    tests/test_hand_gate.py:885:        assert not (_folder(repo) / sdlc.factory_records.HAND_GATE).exists()
    tests/test_hand_gate.py:911:    assert factory.HAND_GATE == sdlc.factory_records.HAND_GATE
    tests/test_hand_gate.py:985:    record = _folder(repo) / sdlc.factory_records.HAND_GATE
    tests/test_hand_gate.py:998:    record = _folder(repo) / sdlc.factory_records.HAND_GATE
    tests/test_hand_gate.py:1015:    record = folder / sdlc.factory_records.HAND_GATE
    tests/test_hand_gate.py:1033:    record = _folder(repo) / sdlc.factory_records.HAND_GATE
    tests/test_hand_gate.py:1141:    assert not stamp.exists() and not (_folder(repo) / sdlc.factory_records.HAND_GATE).exists()
    tests/test_modules.py:1338:    "REVIEWERS", "OPEN_BOX", "NO_DECISION", "GARBLED_LEDGER", "HAND_GATE", "CLONE_MARK",
    tests/test_modules.py:1679:def test_every_shared_name_is_the_factorys() -> None:
    tests/test_retro.py:2901:def test_ready_causes_share_only_changes_with_the_split() -> None:
    tests/test_retro.py:2906:    split = {"wait_checks": 10, "wait_asked": 20, "wait_train": 0, "wait_slot": 5,
    tests/test_retro.py:2907:             "wait_rest": 25}  # fmt: skip

### Call 11

Command:
    sed -n 7340,7356p plugins/factory/scripts/factory.py; sed -n 1990,2060p tests/test_metrics.py; sed -n 2440,2640p tests/test_archive.py
Exit: 0
Output:
        """172 R7 (nit 2026-11-19-4): an `opened:` that reads as a time, but one after the close,
        gives no lead time: the coverage says `lead=bad-opened`, and every other line lands."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
        root = _repo(tmp_path)
        name = _lead_shipped(root, monkeypatch, "2026-10-01T14:00Z")
        intent = _git(root, "show", f"{name}:.sdlc/work/{name}/intent.md")
        assert sdlc.closing.opened_at(intent) > CLOSED_AT, "a time that parses, not a malformed one"
        code, out = _close(root, capsys, "001")
        assert code == 0 and not _on_main(root, name), out
        body = _git(root, "log", "-1", "--format=%B", "main")
        assert "Sdlc-Lead" not in body and "Sdlc-Totals:" in body and "Sdlc-Happy:" in body
        assert sdlc.metrics.parse_trailers(body)["coverage"].endswith(" lead=bad-opened")
        assert "errors" not in out["measure"], "a refused time is no error"


    def test_timing_that_fails_drops_only_its_own_line(tmp_path, gh, capsys, monkeypatch) -> None:
        """162 R11: a raising reader costs the `Sdlc-Lead` line alone."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        root = _repo(tmp_path)

### Call 12

Command:
    grep -n "^def _row\|^COSTS\|^LAND_TIMES\|^FACTORY_FILES\|^CLOSED_AT\|^class _Frozen\|^def _lead\b\|^def _lead(" tests/test_archive.py; sed -n "$(grep -n '^def _row' tests/test_archive.py | cut -d: -f1),+45p" tests/test_archive.py
Exit: 0
Output:
        intent = tree_folder / "intent.md"
        lines = [ln for ln in intent.read_text().splitlines(keepends=True)
                 if not ln.startswith(("opened:", "created:"))]  # fmt: skip
        at = next(i for i, ln in enumerate(lines) if ln.startswith("updated:"))
        lines[at:at] = ["created: 2026-10-01\n"] + ([f"opened: {opened}\n"] if opened else [])
        intent.write_text("".join(lines), encoding="utf-8", newline="\n")


    def _lead_shipped(root: Path, monkeypatch, opened: str | None, files: dict | None = None) -> str:
        """A change shipped at 12:00 on 2026-10-01 (its tip's author date), opened at `opened`:
        built by the factory when `files` holds a `decision.md`, else by hand; its name."""
        monkeypatch.setenv("GIT_AUTHOR_DATE", "2026-10-01T12:00:00Z")
        folder = _open(root)
        tree = sdlc.checkout_of(folder)
        _opened(folder, opened)
        for name, text in (files or {}).items():
            (folder / name).parent.mkdir(parents=True, exist_ok=True)
            (folder / name).write_text(text, encoding="utf-8")
        intent = folder / "intent.md"
        intent.write_text(intent.read_text().replace("impact:\n", "impact: none\n", 1))

### Call 13

Command:
    sed -n 1320,1350p tests/test_modules.py; sed -n 1679,1720p tests/test_modules.py; grep -n "^factory = \|^def _factory\|load_factory\|^import\|^from\|^sdlc = \|^records = " tests/test_modules.py | head -20
Exit: 0
Output:
        park = {"PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE",
                "ATTEMPTS_RE", "NOTE_RE", "CONTROL_RE"}  # fmt: skip
        assert park <= shared, f"no longer pinned: {sorted(park - shared)}"


    def test_the_hold_records_names_stay_pinned() -> None:
        """338 R4: the hold record's names stay among those `test_every_shared_name_is_the_factorys`
        compares, so none of `factory_records.py`'s copies drops out of its pin."""
        records = _load("factory_records_hold_pins", RECORDS_PY)
        factory = _load("factory_hold_pins_theirs", FACTORY_PY)
        shared = {
            name
            for name in set(vars(records)) & set(vars(factory))
    7:from __future__ import annotations
    9:import ast
    10:import importlib.util
    11:import json
    12:import re
    13:from pathlib import Path
    15:import pytest

### Call 14

Command:
    sed -n 1350,1380p tests/test_modules.py; grep -n "RECORD_NAMES" tests/test_modules.py; grep -n "ready_waits\|train_spans\|timed_rows" tests/test_modules.py | head
Exit: 0
Output:
        "OPTION_RE", "WHY_RE", "sub_lines", "open_ledger", "confirmed_defaults",
        # 262: a Reconsider section, filed as a look.
        "RECONSIDER_LOOK", "reconsider_look",
        # 287: a seed's private folder, for the board's seed cards.
        "SEEDS", "SEED_ENTRY", "SEED_OPENED", "ENTRY_RE", "DRAFT_TITLE_RE", "ENTRY_TITLE_RE",
        "seed_entries", "seed_draft", "seed_drafts",
        # 290: each mend's cause, for the retrospective.
        "MEND_CAUSES", "MEND_CAUSE_NAMES",
        # 291: a change held until what it waits on lands.
        "HELD", "HELD_RE", "held",
        # 307: autopilot's log of its calls in a change, for the overturned figure.
        "AUTOPILOT_NOTES", "AUTOPILOT_NOTE_RE",
        # 303: what an approving hold approves, until it is released.
        "APPROVES_RE", "RELEASED_RE", "held_approves",
    1328:RECORD_NAMES = {
    1542:    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    1544:        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
    1351:    "_terms", "placeholders", "timed_rows", "land_sinces", "autonomy_counts", "spend_rows",
    1382:    "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans", "PRECHECK_BY", "landing_accepts",
    1399:    "HAND_DEFUSE", "HAND_TERMS_FILE", "REVIEWER_ROLES", "_factory", "_reviewed", "_timed_rows",

### Call 15

Command:
    sed -n 1380,1400p tests/test_modules.py; sed -n 1530,1550p tests/test_modules.py; grep -n "def test_.*ready_waits\|def test_.*train_spans" -A25 tests/test_modules.py | head -50
Exit: 0
Output:
            assert "factory_records" in _reached(tree, "sdlc"), f"{path.name} reads no record"
        sdlc = _load("sdlc_records_bound_test", SDLC_PY)
        assert sdlc.factory_records is sdlc._load_board().sdlc.factory_records
        assert sdlc.factory_records is sdlc.closing.sdlc.factory_records
        assert sdlc.factory_records is sdlc.retro.sdlc.factory_records


    def test_the_record_readers_live_in_factory_records() -> None:
        """163 R3, R4: every copy is defined in the module and nowhere else, under no old name, and
        core's own rules over the records stay in `sdlc.py`."""
        defined = _defined(_tree(RECORDS_PY))
        assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
        for path in (SDLC_PY, CLOSING_PY, BOARD_PY, RETRO_PY):
            left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
            left -= {name for script, name in UNRELATED if script == path.name}
            assert not left, f"{path.name} still defines {sorted(left)}"
        script = _defined(_tree(SDLC_PY))
        assert not CONSUMER_NAMES - script, f"sdlc.py lacks {sorted(CONSUMER_NAMES - script)}"
        moved = CONSUMER_NAMES & defined
        assert not moved, f"the module took core's own rules: {sorted(moved)}"

### Call 16

Command:
    grep -n "wait_slot\|wait_rest\|ready_wait\|idle" docs/REFERENCE.md | head -20; sed -n 2895,2960p tests/test_retro.py; grep -n "def _load\|^retro = \|^sdlc = \|def _lead_changes\|lead_view(" tests/test_retro.py | head
Exit: 0
Output:
        alone = sdlc.retro.render_report(
            template, {"process": _views([_led("001-a", 1, "manual", {"lead": 30})])}
        )
        assert "| 1 | manual | 1 | 30m | 30m |" in alone and "Median elapsed" not in alone


    # ---------------------------------------------------------------- the Value band (168)


    def _filed(root: Path, text: str) -> None:
        """The register on the base branch, committed as `inbox-commit` would."""
        register = root / ".sdlc" / "work" / "inbox.md"
        register.parent.mkdir(parents=True, exist_ok=True)
        register.write_text(text, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "File seeds")


    27:def _load():
    34:sdlc = _load()

### Call 17

Command:
    sed -n 2024,2062p docs/REFERENCE.md
Exit: 0
Output:
    no line, and `Sdlc-Coverage` says ` lead=none` (` lead=bad-opened` for a value that doesn't fit,
    ` lead=failed` when timing it failed); a dropped change has none.

    A factory change whose close has its ready mark and its transcripts' events also splits
    `ready_wait` by what it waited on, as five fields right after it: `wait_checks` (its acceptance
    checks, run by the build's `precheck` before it was handed back, from its `runs/ready-waits.jsonl`),
    `wait_asked` (a question naming the change, the landing's included, while it waited for your
    answer), `wait_train` (any landing train under way, from the train log in the git common dir,
    `sdlc-factory-trains.jsonl`), `wait_slot` (the hand gate's wait for a slot, its `Waited:` lines) and
    `wait_rest`, the minutes the other four leave, so the five add up to `ready_wait`. A moment two of
    the timed ones share counts once, for the first in that order. A change built by hand, or one
    with no events, gets none of them, since its rest would hide your time; a `Close` commit without
    them is unsplit, never a wait of 0. The retrospective gives each cause's share of `ready_wait`
    over the changes whose line carries all five (`process.lead.ready_causes`).

    What the change ran on goes on the line after it, on every `Close` and `Drop` commit:
    `Sdlc-Runtime: claude=<v>[,<v>…] models=<m>[,<m>…] plugin=<v>`. `claude` is each Claude Code
    version the change's transcript entries carry (the main session's, each factory agent's session's
    and each sub-agent's), and `models` each model they ran (never the harness's `<synthetic>`), with
    the factory roles' models from `runs/costs.jsonl`. `plugin` is this plugin's version at close.

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_metrics.py")
    s = p.read_text()
    old_start = s.index("@pytest.mark.portable\ndef test_ready_split_parts_sum_to_ready_wait()")
    old_end = s.index("@pytest.mark.portable\ndef test_lead_trailer_writes_the_split_after_ready_wait()")
    new = '''@pytest.mark.portable
    def test_ready_split_parts_sum_to_ready_wait() -> None:
        """308 R1, 343 R7: ready 0, end 100. Checks 10 to 30 and the person asked 20 to 40 overlap:
        20 to 30 is the checks', counted once. A train from -50 to 15 is clipped to 0 to 15, of which
        10 to 15 is the checks'; one from 90 to 200 to 90 to 100. Of the 50 minutes left, the hand
        gate's 20 minutes running count first, then a slot wait of 80 counts the 30 left, and nothing
        is left for the rest."""
        timed = {
            "checks": [(_t(10), _t(30))],
            "asked": [(_t(20), _t(40))],
            "train": [(_t(-50), _t(15)), (_t(90), _t(200))],
        }
        got = metrics.ready_split(_t(0), _t(100), timed, 80 * 60, 20 * 60)
        assert metrics.READY_CAUSES == ("checks", "asked", "train", "gate", "slot", "rest")
        assert got == {"checks": 1200, "asked": 600, "train": 1200, "gate": 1200, "slot": 1800,
                       "rest": 0}  # fmt: skip
        assert sum(got.values()) == 6000
        small = metrics.ready_split(_t(0), _t(100), {"asked": [(_t(10), _t(20))]}, 300, 120)
        assert small == {"checks": 0, "asked": 600, "train": 0, "gate": 120, "slot": 300,
                         "rest": 4980}  # fmt: skip
        # The gate alone larger than what is left: capped, and the slot gets nothing.
        capped = metrics.ready_split(_t(0), _t(10), {"asked": [(_t(0), _t(5))]}, 60, 3600)
        assert capped == {"checks": 0, "asked": 300, "train": 0, "gate": 300, "slot": 0, "rest": 0}
        # Without a gate the split is 308's, `gate` 0.
        got = metrics.ready_split(_t(0), _t(100), {"asked": [(_t(10), _t(20))]}, 300)
        assert got["gate"] == 0 and got["rest"] == 5100
        # A train over both: 0 to 50 less the 30 minutes the checks and the person already hold.
        timed = {"checks": [(_t(10), _t(30))], "asked": [(_t(20), _t(40))], "train": [(_t(0), _t(50))]}
        got = metrics.ready_split(_t(0), _t(100), timed, 0)
        assert got == {"checks": 1200, "asked": 600, "train": 1200, "gate": 0, "slot": 0,
                       "rest": 3000}  # fmt: skip
        assert metrics.ready_split(_t(0), _t(0), {}, 60, 60) == dict.fromkeys(metrics.READY_CAUSES, 0)


    '''
    s = s[:old_start] + new + s[old_end:]
    s = s.replace('''    """308 R2: the five `wait_*` fields right after `ready_wait=`, whole minutes, `wait_rest`
        the minutes left so the five add up to `ready_wait`; read back under `lead`. Without a split
        the line is as it was, and `LEAD_PARTS` is unchanged."""''', '''    """308 R2, 343 R7: the six `wait_*` fields right after `ready_wait=`, `wait_gate` between
        `wait_train` and `wait_slot`, whole minutes, `wait_rest` the minutes left so the six add up to
        `ready_wait`; read back under `lead`. Without a split the line is as it was, and `LEAD_PARTS`
        is unchanged."""''')
    s = s.replace('''    split = {"checks": 290, "asked": 310, "train": 600, "slot": 0, "rest": 600}
        line = metrics.lead_trailer(parts, "runs", split)
        assert line == (
            "Sdlc-Lead: lead=150 queued=10 agents=60 idle=30 ready_wait=30 wait_checks=5 "
            "wait_asked=5 wait_train=10 wait_slot=0 wait_rest=10 landing=20 source=runs"
        )''', '''    split = {"checks": 290, "asked": 310, "train": 600, "gate": 120, "slot": 0, "rest": 480}
        line = metrics.lead_trailer(parts, "runs", split)
        assert line == (
            "Sdlc-Lead: lead=150 queued=10 agents=60 idle=30 ready_wait=30 wait_checks=5 "
            "wait_asked=5 wait_train=10 wait_gate=2 wait_slot=0 wait_rest=8 landing=20 source=runs"
        )''')
    s = s.replace('''        {"checks": 40, "asked": 40, "train": 40, "slot": 0, "rest": 0},''', '''        {"checks": 40, "asked": 40, "train": 40, "gate": 0, "slot": 0, "rest": 0},''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k "ready_split_parts or split_after_ready_wait" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_metrics.py:2045: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait - Type...
    FAILED tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait
    2 failed, 215 deselected in 0.47s

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py")
    s = p.read_text()
    a = s.index("# What a ready change waits on (308)")
    b = s.index("def lead_trailer(")
    new = '''# What a ready change waits on (308, 343), in the order an instant two of the timed ones hold is
    # given: its acceptance checks run before ready, the person asked, a train under way; then the
    # hand gate running and its slot wait (untimed); and the rest.
    READY_CAUSES = ("checks", "asked", "train", "gate", "slot", "rest")


    def _union(spans) -> list[list[datetime]]:
        """`spans` merged where they touch or overlap, in order; an empty span is dropped."""
        merged: list[list[datetime]] = []
        for s, e in sorted(spans):
            if merged and s <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], e)
            elif s < e:
                merged.append([s, e])
        return merged


    def _length(spans) -> float:
        return sum((e - s).total_seconds() for s, e in spans)


    def _claim(
        start: datetime,
        end: datetime,
        timed: dict[str, list[tuple[datetime, datetime]]],
        causes: tuple[str, ...],
        taken: list[list[datetime]],
    ) -> dict[str, float]:
        """Each of `causes`' `timed` intervals clipped to `start`..`end`, in seconds, an instant counted
        once, for the first cause that holds it; `taken` (merged spans no cause may claim) grows by
        what each cause takes."""
        out = {}
        for cause in causes:
            mine = _union(
                (max(s, start), min(e, end)) for s, e in timed.get(cause) or [] if s < end and e > start
            )
            both = _union([*taken, *mine])
            out[cause] = _length(both) - _length(taken)
            taken[:] = both
        return out


    def ready_split(
        ready: datetime,
        end: datetime,
        timed: dict[str, list[tuple[datetime, datetime]]],
        slot: float,
        gate: float = 0.0,
    ) -> dict[str, float]:
        """`ready_wait`, `ready` to `end`, in seconds by cause (`READY_CAUSES`): each of `timed`'s
        `checks`, `asked` and `train` intervals clipped to the window, an instant counted once, for
        the first cause that holds it; `gate` and then `slot`, untimed seconds, each capped at what is
        left; and `rest`, the remainder, so the six add up to `end - ready` exactly."""
        out = dict.fromkeys(READY_CAUSES, 0.0)
        out.update(_claim(ready, end, timed, READY_CAUSES[:3], []))
        left = max(0.0, (end - ready).total_seconds()) - sum(out[c] for c in READY_CAUSES[:3])
        for cause, seconds in (("gate", gate), ("slot", slot)):
            out[cause] = min(max(0.0, float(seconds)), left)
            left -= out[cause]
        out["rest"] = left
        return out


    '''
    s = s[:a] + new + s[b:]
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k "ready_split_parts or split_after_ready_wait" 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 215 deselected in 0.16s

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_archive.py")
    s = p.read_text()
    rep = [
    ('''# person's), and 4 minutes in a gate slot.''', '''# person's), 4 minutes in a gate slot and, 343, the hand gate's minute running.'''),
    ('''HAND_GATE = "# Gate\\n\\n## Attempt 1\\n\\nVerdict: PASS\\nBuild: abc\\nWaited: 240\\n"''',
     '''HAND_GATE = "# Gate\\n\\n## Attempt 1\\n\\nVerdict: PASS\\nBuild: abc\\nSeconds: 60\\nWaited: 240\\n"'''),
    ('''    """308 R3: a factory change with a ready mark and events gets the five `wait_*` fields, each
        cause from its record, adding up to `ready_wait`; every other field as it was."""''',
     '''    """308 R3, 343 R7: a factory change with a ready mark and events gets the six `wait_*`
        fields, each cause from its record, adding up to `ready_wait`; the hand gate's minute running
        is `wait_gate`, out of what was the rest; every other field as it was."""'''),
    ('''        "wait_checks": 5, "wait_asked": 2, "wait_train": 3, "wait_slot": 4, "wait_rest": 6,
        }  # fmt: skip''', '''        "wait_checks": 5, "wait_asked": 2, "wait_train": 3, "wait_gate": 1, "wait_slot": 4,
            "wait_rest": 5,
        }  # fmt: skip'''),
    ('''        "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_slot": 0, "wait_rest": 165,''',
     '''        "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
            "wait_rest": 165,'''),
    ]
    for a, b in rep:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    grep -n "wait_\|idle" tests/test_archive.py | grep -v "^25[0-9][0-9]\|^26" | head
Exit: 0
Output:
    2465:    assert _lead(lines) == {"lead": 240, "queued": 60, "agents": 85, "idle": 15,

### Call 21

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "splits_a_factory_changes_ready_wait or before_the_times_reads" 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait
    1 failed, 1 passed, 184 deselected in 12.18s

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    s = p.read_text()
    rep = [
    ('''    under way open until `closed`; and `slot`, the hand gate's `Waited:` seconds on the branch."""''',
     '''    under way open until `closed`; and, on the branch, `gate`, the hand gate's `Seconds:` (343
        R7), and `slot`, its `Waited:`."""'''),
    ('''    slot = sum(a["waited"] or 0 for a in records.read_gate_attempts(show(records.HAND_GATE)))
        return sdlc.metrics.ready_split(ready, end, timed, slot)''',
     '''    attempts = records.read_gate_attempts(show(records.HAND_GATE))
        slot = sum(a["waited"] or 0 for a in attempts)
        gate = sum(a["seconds"] or 0 for a in attempts)
        return sdlc.metrics.ready_split(ready, end, timed, slot, gate)'''),
    ]
    for a, b in rep:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k "splits_a_factory_changes_ready_wait or before_the_times_reads or no_split_without" 2>&1 | tail -2
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 183 deselected in 10.29s

### Call 23

Command:
    grep -n "^def _led\|^def _views" -A14 tests/test_retro.py | head -40; grep -n "ready_causes\|idle_causes" scripts/*.py templates/*.md docs/*.md | grep -v "^scripts/retro.py:15"
Exit: 0
Output:
    2417-        _rec("004-d", 1, "2026-10-13", None, None),
    2418-    ])  # fmt: skip
    2419-    assert out["window"] == {
    --
    2795:def _led(name: str, tier: int, mode: str, lead: dict | None, elapsed: int | None = None) -> dict:
    2796-    """A record with `Sdlc-Mode` and, when `lead` is set, an `Sdlc-Lead` line's fields."""
    2797-    rec = _rec(name, tier, "2026-10-05", "12:00", elapsed)
    2798-    metrics = rec["metrics"] or {}
    2799-    metrics["mode"] = mode
    2800-    if lead is not None:
    2801-        metrics["lead"] = {**lead, "source": "runs"}
    2802-    rec["metrics"] = metrics
    2803-    return rec
    2804-
    2805-
    2806-def test_lead_time_by_tier_and_way_with_unmeasured_counted_apart() -> None:
    2807-    """162 R13, R14: median and nearest-rank p85 per tier and way; a change without the line
    2808-    moves no figure and is counted as unmeasured; computed with no `elapsed` anywhere."""
    2809-    changes = [_led(f"0{i:02d}-a", 2, "factory", {"lead": 10 * i}) for i in range(1, 11)]
    docs/REFERENCE.md:2056:over the changes whose line carries all five (`process.lead.ready_causes`).

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    anchor = "def test_the_report_shows_lead_time_under_cycle_time() -> None:"
    new = '''def test_ready_causes_read_an_older_split_as_it_was() -> None:
        """343 R9: a line with 308's five `wait_*` fields is split whether or not it carries
        `wait_gate`; `gate`'s share is taken only over the lines that carry it, with its own count,
        and a missing field is never read as 0. Old lines alone give 308's causes, no `gate`."""
        old = {"wait_checks": 10, "wait_asked": 20, "wait_train": 0, "wait_slot": 5,
               "wait_rest": 25}  # fmt: skip
        new = {"wait_checks": 8, "wait_asked": 8, "wait_train": 8, "wait_gate": 6, "wait_slot": 8,
               "wait_rest": 2}  # fmt: skip
        changes = [
            _led("001-a", 2, "factory", {"lead": 100, "ready_wait": 60, **old}),
            _led("002-b", 2, "factory", {"lead": 100, "ready_wait": 40, **new}),
            _led("003-c", 2, "factory", {"lead": 100, "ready_wait": 100, "wait_gate": 30}),
        ]
        lead = _views(changes)["lead"]
        assert lead["ready_causes"] == {
            "checks": {"share": 0.18, "changes": 2}, "asked": {"share": 0.28, "changes": 2},
            "train": {"share": 0.08, "changes": 2}, "gate": {"share": 0.15, "changes": 1},
            "slot": {"share": 0.13, "changes": 2}, "rest": {"share": 0.27, "changes": 2},
        }  # fmt: skip
        older = _views(changes[:1] + changes[2:])["lead"]["ready_causes"]
        assert older == {
            "checks": {"share": 0.17, "changes": 1}, "asked": {"share": 0.33, "changes": 1},
            "train": {"share": 0.0, "changes": 1}, "slot": {"share": 0.08, "changes": 1},
            "rest": {"share": 0.42, "changes": 1},
        }  # fmt: skip
        template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
        text = sdlc.retro.render_report(template, {"process": _views(changes)})
        assert (
            "Ready and waiting by cause (of 2): its checks 18%, the person asked 28%, a train 8%, "
            "the gate running 15% (of 1), a gate slot 13%, the rest 27%." in text
        ), text


    '''
    s = s.replace(anchor, new + anchor, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "ready_causes" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split
    FAILED tests/test_retro.py::test_ready_causes_read_an_older_split_as_it_was
    2 failed, 308 deselected in 0.67s

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    rep = [
    ('''# What a ready change waited on (`metrics.READY_CAUSES`, 308), as the report names each.
    READY_NAMES = {
        "checks": "its checks", "asked": "the person asked", "train": "a train",
        "slot": "a gate slot", "rest": "the rest",
    }  # fmt: skip
    ''', '''# What a ready change waited on (`metrics.READY_CAUSES`, 308, 343), as the report names each.
    READY_NAMES = {
        "checks": "its checks", "asked": "the person asked", "train": "a train",
        "gate": "the gate running", "slot": "a gate slot", "rest": "the rest",
    }  # fmt: skip

    # The fields that make a line's `ready_wait` split (308's five): `wait_gate` (343) came later, so
    # a line without it is still split, and `gate`'s share is taken over the lines that carry it.
    READY_SPLIT = ("checks", "asked", "train", "slot", "rest")
    '''),
    ('''    `ready_causes`, each of `metrics.READY_CAUSES`' share of `ready_wait` over the changes whose
        line carries all five `wait_*` fields (308), {} with none; and how many changes have the line
        and how many don't, which move no figure."""''',
     '''    `ready_causes`, each of `metrics.READY_CAUSES`' share of `ready_wait` over the changes whose
        line carries 308's five `wait_*` fields (`READY_SPLIT`), `gate`'s over those of them that
        also carry `wait_gate` (343), left out with none, each with its own count, {} with none; and
        how many changes have the line and how many don't, which move no figure."""'''),
    ('''    # 308 R5: `ready_wait` by cause, over the changes whose line carries all five fields.
        keys = [f"wait_{c}" for c in sdlc.metrics.READY_CAUSES]
        split = [lead for _, lead in led
                 if isinstance(lead.get("ready_wait"), int)
                 and all(isinstance(lead.get(k), int) for k in keys)]  # fmt: skip
        waited = sum(lead["ready_wait"] for lead in split)
        causes = {
            c: {"share": round(sum(lead[f"wait_{c}"] for lead in split) / waited, 2),
                "changes": len(split)}
            for c in sdlc.metrics.READY_CAUSES
        } if waited else {}  # fmt: skip
    ''', '''    # 308 R5, 343 R9: `ready_wait` by cause, over the changes whose line is split, a cause added
        # later over the split lines that carry it.
        split = [lead for _, lead in led
                 if isinstance(lead.get("ready_wait"), int)
                 and all(isinstance(lead.get(f"wait_{c}"), int) for c in READY_SPLIT)]  # fmt: skip
        causes = (
            _cause_shares(split, "ready_wait", "wait_", sdlc.metrics.READY_CAUSES)
            if sum(lead["ready_wait"] for lead in split)
            else {}
        )
        # 343 R9: `idle` by cause, over the changes whose line carries all five `idle_*` fields.
        idled = [lead for _, lead in led
                 if isinstance(lead.get("idle"), int)
                 and all(isinstance(lead.get(f"idle_{c}"), int)
                         for c in sdlc.metrics.IDLE_CAUSES)]  # fmt: skip
        idle_causes = _cause_shares(idled, "idle", "idle_", sdlc.metrics.IDLE_CAUSES)
    '''),
    ('''        "ways": ways, "shares": shares, "ready_causes": causes,
    ''', '''        "ways": ways, "shares": shares, "ready_causes": causes, "idle_causes": idle_causes,
    '''),
    ('''def lead_view(changes: list[dict]) -> dict:''', '''def _cause_shares(lines: list[dict], part: str, prefix: str, causes) -> dict:
        """Each of `causes`' share of `part` over the `lines` that carry its `<prefix><cause>` field,
        against those lines' `part` sum, with how many they are; a cause no line carries, or whose
        lines sum no `part`, is left out, never 0."""
        out = {}
        for c in causes:
            had = [lead for lead in lines if isinstance(lead.get(f"{prefix}{c}"), int)]
            total = sum(lead[part] for lead in had)
            if total:
                share = round(sum(lead[f"{prefix}{c}"] for lead in had) / total, 2)
                out[c] = {"share": share, "changes": len(had)}
        return out


    def lead_view(changes: list[dict]) -> dict:'''),
    ('''    causes = lead.get("ready_causes") or {}
        if causes:
            n = next(iter(causes.values()))["changes"]
            by = ", ".join(f"{READY_NAMES[k]} {round(v['share'] * 100)}%" for k, v in causes.items())
            text += f" Ready and waiting by cause (of {n}): {by}."
    ''', '''    for title, key, names in (
            ("Ready and waiting by cause", "ready_causes", READY_NAMES),
            ("Idle by cause", "idle_causes", IDLE_NAMES),
        ):
            causes = lead.get(key) or {}
            if causes:
                # The count most causes share heads the sentence; a cause counted over fewer says so.
                n = Counter(v["changes"] for v in causes.values()).most_common(1)[0][0]
                by = ", ".join(
                    f"{names[k]} {round(v['share'] * 100)}%"
                    + (f" (of {v['changes']})" if v["changes"] != n else "")
                    for k, v in causes.items()
                )
                text += f" {title} (of {n}): {by}."
    '''),
    ]
    for a, b in rep:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    # IDLE_NAMES after READY_SPLIT
    a = '''READY_SPLIT = ("checks", "asked", "train", "slot", "rest")
    '''
    s = s.replace(a, a + '''
    # What a factory change's idle time went on (`metrics.IDLE_CAUSES`, 343), as the report names
    # each: a decision, never "the person", since under autopilot the answer is autopilot's.
    IDLE_NAMES = {
        "decide": "a decision", "asked": "the person asked", "gate": "the gate running",
        "slot": "a gate slot", "rest": "the rest",
    }  # fmt: skip
    ''', 1)
    p.write_text(s)
    EOF
    grep -n "^from collections\|^import" scripts/retro.py | head
Exit: 0
Output:
    25:import ast
    26:import importlib.util
    27:import json
    28:import math
    29:import re
    30:import statistics
    31:import subprocess
    32:import tomllib
    33:from collections import Counter

### Call 26

Command:
    grep -n "^def _minutes" -A6 scripts/metrics.py; grep -n "^def _t\b\|^def _t(" -A4 tests/test_metrics.py
Exit: 0
Output:
    1089:def _minutes(seconds: float) -> int:
    1090-    return int(round(seconds / 60))
    1091-
    1092-
    1093-def _blank_stage() -> dict:
    1094-    return {
    1095-        "segments": 0,
    1930:def _t(minutes: float) -> datetime:
    1931-    return T0 + timedelta(minutes=minutes)
    1932-
    1933-
    1934-@pytest.mark.portable

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_metrics.py")
    s = p.read_text()
    anchor = "# ---------------------------------------------------------------- what ran underneath (170)"
    new = '''@pytest.mark.portable
    def test_idle_split_parts_sum_to_idle() -> None:
        """343 R1: first 0, ready 100, agents 0 to 20 and 30 to 60, so idle is 20 to 30 and 60 to
        100. A wait asked 15 to 25 overlaps an agent (15 to 20 is the agent's); a decision 22 to 35
        overlaps it and an agent, and holds 22 to 30, first; the person asked keeps 20 to 22. Of the
        40 minutes left, the gate's 30 count, then 10 of a 20-minute slot wait, and no rest."""
        first, ready = _t(0), _t(100)
        intervals = [(_t(0), _t(20)), (_t(30), _t(60)), (_t(-30), _t(-10)), (_t(90), _t(130))]
        idle = metrics.lead_time(_t(-60), _t(200), first, ready, None, intervals)["idle"]
        timed = {"decide": [(_t(22), _t(35)), (_t(-20), _t(-5))], "asked": [(_t(15), _t(25))]}
        got = metrics.idle_split(first, ready, intervals, timed, 30 * 60, 20 * 60)
        assert metrics.IDLE_CAUSES == ("decide", "asked", "gate", "slot", "rest")
        assert got == {"decide": 480, "asked": 120, "gate": 1800, "slot": 0, "rest": 0}, got
        assert sum(got.values()) == idle
        # Smaller untimed seconds leave a rest; every part is non-negative and they sum to idle.
        got = metrics.idle_split(first, ready, intervals, timed, 300, 60)
        assert got == {"decide": 480, "asked": 120, "gate": 300, "slot": 60, "rest": 1440 - 360}
        assert sum(got.values()) == idle and min(got.values()) >= 0
        # Overlapping time counts once: two causes over the same idle span take it once between them.
        both = {"decide": [(_t(60), _t(100))], "asked": [(_t(60), _t(100))]}
        got = metrics.idle_split(first, ready, intervals, both, 0, 0)
        assert got == {"decide": 2400, "asked": 0, "gate": 0, "slot": 0, "rest": 600}
        # Idle of 0: five zeros that add up to it.
        full = [(_t(0), _t(100))]
        got = metrics.idle_split(first, ready, full, both, 600, 600)
        assert got == dict.fromkeys(metrics.IDLE_CAUSES, 0)


    @pytest.mark.portable
    def test_lead_trailer_writes_the_idle_split_after_idle() -> None:
        """343 R2: the five `idle_*` fields right after `idle=`, whole minutes rounded cumulatively,
        `idle_rest` the minutes the other four leave, so they read back adding up to `idle`; without
        `idle` the line is today's text."""
        parts = {"lead": 9000, "queued": 600, "agents": 3600, "idle": 1800,
                 "ready_wait": 1800, "landing": 1200}  # fmt: skip
        split = {"checks": 290, "asked": 310, "train": 600, "gate": 120, "slot": 0, "rest": 480}
        idle = {"decide": 600, "asked": 300, "gate": 240, "slot": 60, "rest": 600}
        line = metrics.lead_trailer(parts, "runs", split, idle)
        assert line == (
            "Sdlc-Lead: lead=150 queued=10 agents=60 idle=30 idle_decide=10 idle_asked=5 idle_gate=4 "
            "idle_slot=1 idle_rest=10 ready_wait=30 wait_checks=5 wait_asked=5 wait_train=10 "
            "wait_gate=2 wait_slot=0 wait_rest=8 landing=20 source=runs"
        )
        read = metrics.parse_trailers(line)["lead"]
        assert sum(read[f"idle_{c}"] for c in metrics.IDLE_CAUSES) == read["idle"]
        # Without `idle`, the line is today's text.
        assert metrics.lead_trailer(parts, "runs", split) == metrics.lead_trailer(parts, "runs", split, None)
        assert metrics.lead_trailer(parts, "runs") == (
            "Sdlc-Lead: lead=150 queued=10 agents=60 idle=30 ready_wait=30 landing=20 source=runs"
        )
        # 31 seconds four times in a 2-minute idle: each alone rounds up to 1, cumulatively 1, 0, 1, 0.
        short = metrics.lead_trailer(
            {"lead": 600, "idle": 124}, "runs", None,
            {"decide": 31, "asked": 31, "gate": 31, "slot": 31, "rest": 0},
        )  # fmt: skip
        read = metrics.parse_trailers(short)["lead"]
        assert sum(read[f"idle_{c}"] for c in metrics.IDLE_CAUSES) == read["idle"] == 2, short
        assert [read[f"idle_{c}"] for c in metrics.IDLE_CAUSES] == [1, 0, 1, 0, 0], short
        # No `idle` part, no idle fields.
        assert "idle_" not in metrics.lead_trailer({"lead": 600}, "runs", None, idle)


    '''
    s = s.replace(anchor, new + anchor, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k "idle_split_parts or idle_split_after" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_metrics.py::test_idle_split_parts_sum_to_idle - AttributeEr...
    FAILED tests/test_metrics.py::test_lead_trailer_writes_the_idle_split_after_idle
    2 failed, 217 deselected in 0.23s

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_metrics.py")
    s = p.read_text()
    for a, b in [('''    assert got == {"decide": 480, "asked": 120, "gate": 1800, "slot": 0, "rest": 0}, got''',
                  '''    assert got == {"decide": 480, "asked": 120, "gate": 1800, "slot": 600, "rest": 0}, got'''),
                 ('''"slot": 60, "rest": 1440 - 360}''', '''"slot": 60, "rest": 2040}''')]:
        assert s.count(a) == 1
        s = s.replace(a, b)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/metrics.py")
    s = p.read_text()
    a = '''def lead_trailer(lead: dict, source: str, split: dict | None = None) -> str:
        """`lead_time()`'s parts as the `Sdlc-Lead` line: whole minutes and a source word only. With
        `ready_split()`'s `split` and a `ready_wait`, its five `wait_<cause>` fields follow
        `ready_wait=`, `wait_rest` the minutes the other four leave, so they add up to it."""
        fields = {k: _minutes(lead[k]) for k in ("lead", *LEAD_PARTS) if k in lead}
        if split is not None and "ready_wait" in fields:
            # Rounded cumulatively, each field the minutes its running total adds, so rounding each
            # on its own can never make the five overrun `ready_wait`.
            waits, total, before = {}, 0.0, 0
            for c in READY_CAUSES[:-1]:
                total += split.get(c) or 0
                waits[f"wait_{c}"] = _minutes(total) - before
                before = _minutes(total)
            waits["wait_rest"] = max(0, fields["ready_wait"] - before)
            keys = list(fields)
            at = keys.index("ready_wait") + 1
            fields = {k: fields[k] for k in keys[:at]} | waits | {k: fields[k] for k in keys[at:]}
        return f"Sdlc-Lead: {_pairs(fields)} source={_word(source)}"
    '''
    b = '''# What a factory change's idle time went on (343), in the order an instant two of the timed ones
    # hold is given: the run waiting on an answer (a blocking decision, a direction, a reask's yes),
    # the person in a dialog; then a round's gate running and its slot wait (untimed); and the rest.
    IDLE_CAUSES = ("decide", "asked", "gate", "slot", "rest")


    def idle_split(
        first: datetime,
        ready: datetime,
        intervals: list[tuple[datetime, datetime]],
        timed: dict[str, list[tuple[datetime, datetime]]],
        gate: float,
        slot: float,
    ) -> dict[str, float]:
        """`lead_time()`'s `idle`, for the same `first`, `ready` and `intervals`, in seconds by cause
        (`IDLE_CAUSES`): `timed`'s `decide` and `asked` intervals clipped to `first`..`ready` with the
        agents' union taken out, an instant counted once, for the first cause that holds it; `gate`
        and then `slot`, untimed seconds, each capped at what is left; and `rest`, the remainder, so
        the five add up to `idle` exactly."""
        agents = _union((max(s, first), min(e, ready)) for s, e in intervals)
        out = dict.fromkeys(IDLE_CAUSES, 0.0)
        left = max(0.0, (ready - first).total_seconds() - _length(agents))
        out.update(_claim(first, ready, timed, IDLE_CAUSES[:2], agents))
        left -= sum(out[c] for c in IDLE_CAUSES[:2])
        for cause, seconds in (("gate", gate), ("slot", slot)):
            out[cause] = min(max(0.0, float(seconds)), left)
            left -= out[cause]
        out["rest"] = left
        return out


    def _cause_fields(total: int, split: dict, prefix: str, causes: tuple[str, ...]) -> dict:
        """`split`'s seconds as whole-minute fields `<prefix><cause>`, rounded cumulatively, each the
        minutes its running total adds, so rounding each on its own can never make them overrun
        `total`; the last cause gets the minutes the others leave, so they add up to `total`."""
        fields, running, before = {}, 0.0, 0
        for c in causes[:-1]:
            running += split.get(c) or 0
            fields[f"{prefix}{c}"] = _minutes(running) - before
            before = _minutes(running)
        fields[f"{prefix}{causes[-1]}"] = max(0, total - before)
        return fields


    def lead_trailer(
        lead: dict, source: str, split: dict | None = None, idle: dict | None = None
    ) -> str:
        """`lead_time()`'s parts as the `Sdlc-Lead` line: whole minutes and a source word only. With
        `idle_split()`'s `idle` and an `idle` part, its five `idle_<cause>` fields follow `idle=`
        (343); with `ready_split()`'s `split` and a `ready_wait`, its six `wait_<cause>` fields follow
        `ready_wait=`. In each, the last field is the minutes the others leave, so they add up to
        their part."""
        fields = {k: _minutes(lead[k]) for k in ("lead", *LEAD_PARTS) if k in lead}
        for part, given, prefix, causes in (
            ("idle", idle, "idle_", IDLE_CAUSES),
            ("ready_wait", split, "wait_", READY_CAUSES),
        ):
            if given is None or part not in fields:
                continue
            added = _cause_fields(fields[part], given, prefix, causes)
            keys = list(fields)
            at = keys.index(part) + 1
            fields = {k: fields[k] for k in keys[:at]} | added | {k: fields[k] for k in keys[at:]}
        return f"Sdlc-Lead: {_pairs(fields)} source={_word(source)}"
    '''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k "idle_split or split_after or ready_split or lead_trailer" 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_idle_split_parts_sum_to_idle - AssertionEr...
    1 failed, 3 passed, 215 deselected in 0.21s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "idle_split_parts" 2>&1 | grep -E "^E" | head
Exit: 0
Output:
    E       AssertionError: {'decide': 480.0, 'asked': 120.0, 'gate': 1800.0, 'slot': 0.0, ...}
    E       assert {'decide': 48...ot': 0.0, ...} == {'decide': 48...ot': 600, ...}
    E
    E         Omitting 4 identical items, use -vv to show
    E         Differing items:
    E         {'slot': 0.0} != {'slot': 600}
    E         Use -v to get more diff

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_metrics.py")
    s = p.read_text()
    for a, b in [
    ('''    """343 R1: first 0, ready 100, agents 0 to 20 and 30 to 60, so idle is 20 to 30 and 60 to
        100. A wait asked 15 to 25 overlaps an agent (15 to 20 is the agent's); a decision 22 to 35
        overlaps it and an agent, and holds 22 to 30, first; the person asked keeps 20 to 22. Of the
        40 minutes left, the gate's 30 count, then 10 of a 20-minute slot wait, and no rest."""''',
    '''    """343 R1: first 0, ready 100, agents 0 to 20, 30 to 60 and 90 to 130 (clipped to 100), and
        one before first, so idle is 20 to 30 and 60 to 90. A wait asked 15 to 25 overlaps an agent
        (15 to 20 is the agent's); a decision 22 to 35 overlaps it and an agent, and holds 22 to 30,
        first; the person asked keeps 20 to 22. The 30 minutes left are the gate's 30, which leaves
        nothing of a 20-minute slot wait, and no rest."""'''),
    ('''{"decide": 480, "asked": 120, "gate": 1800, "slot": 600, "rest": 0}, got''', '''{"decide": 480, "asked": 120, "gate": 1800, "slot": 0, "rest": 0}, got'''),
    ('''"slot": 60, "rest": 2040}''', '''"slot": 60, "rest": 1440}'''),
    ('''    assert got == {"decide": 2400, "asked": 0, "gate": 0, "slot": 0, "rest": 600}''',
     '''    assert got == {"decide": 1800, "asked": 0, "gate": 0, "slot": 0, "rest": 600}'''),
    ]:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    s = s.replace('''    both = {"decide": [(_t(60), _t(100))], "asked": [(_t(60), _t(100))]}''','''    both = {"decide": [(_t(60), _t(100))], "asked": [(_t(60), _t(100))]}  # 90 to 100 an agent's''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k "idle_split or split_after or ready_split or lead_trailer" 2>&1 | tail -2
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 215 deselected in 0.17s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "ready_causes or lead" 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_without_a_lead_line_every_other_figure_is_as_it_was
    1 failed, 6 passed, 303 deselected in 5.34s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "without_a_lead_line_every" 2>&1 | grep -E "^E" | head -5; sed -n 2870,2900p tests/test_retro.py
Exit: 0
Output:
        week = _retro(root)["process"]["throughput"][0]
        assert week["classes"]["fix"] == 1 and week["ways"]["manual"] == 1


    def test_without_a_lead_line_every_other_figure_is_as_it_was() -> None:
        """162 R14: the existing views don't see the new line."""
        plain = [
            _rec("001-a", 1, "2026-10-05", "12:00", 120),
            _rec("002-b", 2, "2026-10-05", "11:00", 60),
        ]
        led = [dict(r, metrics={**r["metrics"], "lead": {"lead": 999, "source": "git"}}) for r in plain]
        a, b = _views(plain), _views(led)
        for key in ("window", "cycle", "time", "wip", "capacity"):
            assert a[key] == b[key], key
        assert a["lead"] == {
            "measured": 0, "unmeasured": 2, "groups": [], "shares": {}, "ready_causes": {},
            "ways": {w: {"n": 0, "median": None, "p85": None} for w in WAYS},
            "coverage": {"measured": 0, "of": 2, "greyed": True},
            "missing_because": {"closed before lead time was recorded": 2},
        }  # fmt: skip

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    a = '''        "measured": 0, "unmeasured": 2, "groups": [], "shares": {}, "ready_causes": {},
            "ways"'''
    assert s.count(a) == 1
    s = s.replace(a, '''        "measured": 0, "unmeasured": 2, "groups": [], "shares": {}, "ready_causes": {},
            "idle_causes": {}, "ways"''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "ready_causes or lead" 2>&1 | tail -1
Exit: 0
Output:
    7 passed, 303 deselected in 5.66s

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    anchor = "def test_the_report_shows_lead_time_under_cycle_time() -> None:"
    new = '''# 343: a factory change's idle by cause, two lines with all five fields, one with none, one with
    # a part of them.
    IDLED = [
        {"lead": 100, "idle": 30, "idle_decide": 10, "idle_asked": 5, "idle_gate": 4, "idle_slot": 1,
         "idle_rest": 10},
        {"lead": 100, "idle": 20, "idle_decide": 4, "idle_asked": 4, "idle_gate": 4, "idle_slot": 4,
         "idle_rest": 4, "ready_wait": 40, "wait_checks": 8, "wait_asked": 8, "wait_train": 8,
         "wait_gate": 6, "wait_slot": 8, "wait_rest": 2},
        {"lead": 100, "idle": 50},
        {"lead": 100, "idle": 10, "idle_decide": 10},
    ]  # fmt: skip


    def _without_causes(changes: list[dict]) -> list[dict]:
        """`changes` with every `idle_*` and `wait_gate` field taken off their lead line."""
        return [dict(c, metrics={**c["metrics"], "lead": {
            k: v for k, v in c["metrics"]["lead"].items()
            if not k.startswith("idle_") and k != "wait_gate"}}) for c in changes]  # fmt: skip


    def test_lead_shares_ignore_the_cause_fields() -> None:
        """343 R8: `LEAD_PARTS` holds no cause field, so the lead shares are the same with or without
        the `idle_*` and `wait_gate` fields."""
        changes = [_led(f"00{i}-a", 2, "factory", lead) for i, lead in enumerate(IDLED, 1)]
        assert sdlc.metrics.LEAD_PARTS == ("queued", "agents", "idle", "ready_wait", "landing")
        with_them = _views(changes)["lead"]["shares"]
        assert with_them and with_them == _views(_without_causes(changes))["lead"]["shares"]


    def test_idle_causes_share_only_changes_with_the_split() -> None:
        """343 R9: each idle cause's share is its `idle_<cause>` sum over the lines carrying all five,
        against those lines' `idle` sum, with how many; a line with none or a part moves none of it,
        and with no such line it is {}."""
        changes = [_led(f"00{i}-a", 2, "factory", lead) for i, lead in enumerate(IDLED, 1)]
        assert _views(changes)["lead"]["idle_causes"] == {
            "decide": {"share": 0.28, "changes": 2}, "asked": {"share": 0.18, "changes": 2},
            "gate": {"share": 0.16, "changes": 2}, "slot": {"share": 0.1, "changes": 2},
            "rest": {"share": 0.28, "changes": 2},
        }  # fmt: skip
        assert _views(_without_causes(changes))["lead"]["idle_causes"] == {}


    def test_the_report_shows_idle_by_cause() -> None:
        """343 R10: the lead block's idle sentence follows the ready-wait one, each cause by its
        report name; with no idle split the block is the text it was."""
        changes = [_led(f"00{i}-a", 2, "factory", lead) for i, lead in enumerate(IDLED, 1)]
        template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
        text = sdlc.retro.render_report(template, {"process": _views(changes)})
        ready = "Ready and waiting by cause (of 1): its checks 20%, the person asked 20%, a train 20%,"
        idle = (
            " Idle by cause (of 2): a decision 28%, the person asked 18%, the gate running 16%, "
            "a gate slot 10%, the rest 28%."
        )
        assert ready in text and idle in text and text.index(ready) < text.index(idle), text
        plain = _views(_without_causes(changes))["lead"]
        assert plain["idle_causes"] == {}
        before = {k: v for k, v in plain.items() if k != "idle_causes"}
        assert sdlc.retro._lead_text(plain) == sdlc.retro._lead_text(before)
        assert "Idle by cause" not in sdlc.retro._lead_text(plain)


    '''
    s = s.replace(anchor, new + anchor, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "idle or cause_fields" 2>&1 | tail -3
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 310 deselected in 0.49s

### Call 36

Command:
    cp scripts/retro.py /tmp/343-retro.py && git show HEAD:scripts/retro.py > scripts/retro.py && uv run --group dev pytest -q tests/test_retro.py -k "idle or cause_fields or older_split" 2>&1 | tail -5; cp /tmp/343-retro.py scripts/retro.py && git diff --stat scripts/retro.py
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_ready_causes_read_an_older_split_as_it_was
    FAILED tests/test_retro.py::test_idle_causes_share_only_changes_with_the_split
    FAILED tests/test_retro.py::test_the_report_shows_idle_by_cause - KeyError: '...
    3 failed, 1 passed, 309 deselected in 0.46s
     scripts/retro.py | 76 ++++++++++++++++++++++++++++++++++++++++++--------------
     1 file changed, 58 insertions(+), 18 deletions(-)

### Call 37

Command:
    grep -n "^def _load\|^FACTORY_PY\|^from datetime\|^import datetime" -A3 tests/test_modules.py | head; tail -30 tests/test_modules.py
Exit: 0
Output:
        assert [d["id"] for d in records.reading(folder)["assumed"]] == ["D1"]


    def test_factory_records_reads_file_or_empty_through_one_helper() -> None:
        """315: each `<path>.read_text(…) if <path>.is_file() else …` goes through `_text_or_empty()`,
        so the file-or-empty reads are UTF-8 with `errors="replace"` in one place; only the strict
        readers named here keep their own read, each saying why beside it."""
        kept_apart = {"open_ledger", "_terms"}
        tree = _tree(RECORDS_PY)
        found = [
            (fn.name, n.lineno)
            for fn in tree.body
            if isinstance(fn, ast.FunctionDef) and fn.name not in kept_apart | {"_text_or_empty"}
            for n in ast.walk(fn)
            if isinstance(n, ast.IfExp)
            and "read_text" in ast.unparse(n.body)
            and "is_file" in ast.unparse(n.test)
        ]
        assert not found, f"a file-or-empty read outside `_text_or_empty()`: {found}"
        assert "_text_or_empty" in _named(tree)

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    a = '''    # 316: the lines of an accept attempt a loop ran unasked, which no stop counts.
        "TRAIN_BY", "AUTOPILOT_BY",
    }  # fmt: skip'''
    assert s.count(a) == 1
    s = s.replace(a, '''    # 316: the lines of an accept attempt a loop ran unasked, which no stop counts.
        "TRAIN_BY", "AUTOPILOT_BY",
        # 343: what a factory change's idle time waited on, for close's split of `idle`.
        "ANSWER_TASKS", "idle_waits",
    }  # fmt: skip''')
    s += '''

    # ---------------------------------------------------------------- 343: what idle time waited on


    def _cost(task: str, role: str, started: str | None, ended: str | None, rnd=None) -> str:
        """One `runs/costs.jsonl` row, its times on 2026-10-01."""
        row = {"session": "s", "role": role, "model": "m", "task": task, "round": rnd}
        if started:
            row.update(started=f"2026-10-01T{started}:00Z", ended=f"2026-10-01T{ended}:00Z")
        return json.dumps(row) + "\\n"


    def _at(hm: str):
        from datetime import UTC, datetime

        return datetime.fromisoformat(f"2026-10-01T{hm}:00").replace(tzinfo=UTC)


    def _branch(files: dict):
        """`show` and `listing` over a change folder's `files`, as close's `_branch_files()` gives."""

        def show(rel: str) -> str | None:
            return files.get(rel)

        def listing(rel: str) -> str:
            return "\\n".join(k for k in sorted(files) if k.startswith(f"{rel}/"))

        return show, listing


    def test_decide_waits_are_the_gaps_before_an_answered_run() -> None:
        """343 R3: each `decided`, `direct` or `reask` row's wait runs from the latest `ended` among the
        rows that started before it to its own `started`; the first row, one whose wait has no length,
        and one with no times give nothing, and no other task gives a wait."""
        records = _load("factory_records_decide", RECORDS_PY)
        costs = "".join([
            _cost("reask", "builder", "09:00", "09:05", 1),      # the first row: nothing before it
            _cost("build", "builder", "10:00", "10:20", 1),
            _cost("review", "code", "10:25", "10:40", 1),
            _cost("approve", "approver", "10:30", "10:35", 1),   # ends before the reviewer
            _cost("decided", "builder", "11:00", "11:10", 1),    # waits 10:40 to 11:00
            _cost("review", "code", "11:10", "11:20", 2),
            _cost("direct", "builder", "11:20", "11:30", 2),     # starts as the reviewer ends
            _cost("rework", "builder", "11:50", "12:00", 2),     # not an answer's run
            _cost("reask", "approver", "12:30", "12:35", 2),     # waits 12:00 to 12:30
            _cost("decided", "builder", None, None, 2),          # no times
        ])  # fmt: skip
        show, listing = _branch({"runs/costs.jsonl": costs})
        got = records.idle_waits(show, listing, _at("12:40"))
        assert got["decide"] == [(_at("10:40"), _at("11:00")), (_at("12:00"), _at("12:30"))]
        assert (got["gate"], got["slot"]) == (0.0, 0.0)
        empty = records.idle_waits(*_branch({}), _at("12:40"))
        assert empty == {"decide": [], "gate": 0.0, "slot": 0.0}


    def test_round_gates_count_only_rounds_up_to_ready() -> None:
        """343 R3: `gate` and `slot` sum every attempt's `Seconds:` and `Waited:` in the round gate
        files of rounds up to the highest `round` of an approver row ended by `ready`; a later round,
        a landing's gate and the hand gate count nothing, nor does an attempt without the line."""
        records = _load("factory_records_round_gates", RECORDS_PY)
        costs = "".join([
            _cost("approve", "approver", "10:30", "10:35", 1),
            _cost("approve", "approver", "11:30", "11:40", 2),
            _cost("approve", "approver", "12:20", "12:30", 3),   # after ready
            _cost("build", "builder", "11:00", "11:20", 5),      # not an approver's
            _cost("land", "approver", "12:40", "12:45", None),   # a landing's, no round
        ])  # fmt: skip

        def gate(*attempts: str) -> str:
            return "# Gate\\n" + "".join(
                f"\\n## Attempt {i}\\n\\nVerdict: PASS\\n{a}" for i, a in enumerate(attempts, 1)
            )

        files = {
            "runs/costs.jsonl": costs,
            "build/round-1.gate.md": gate("Seconds: 120\\nWaited: 60\\n", "Seconds: 30\\n"),
            "build/round-2.gate.md": gate("Seconds: 60\\n", "Exit: 1\\n"),
            "build/round-3.gate.md": gate("Seconds: 600\\nWaited: 600\\n"),
            "build/round-5.gate.md": gate("Seconds: 700\\n"),
            "build/land-1.gate.md": gate("Seconds: 999\\nWaited: 999\\n"),
            "build/gate.md": gate("Seconds: 50\\nWaited: 50\\n"),
            "build/round-2.md": "Seconds: 400\\n",
        }
        got = records.idle_waits(*_branch(files), _at("11:40"))
        assert (got["gate"], got["slot"]) == (210.0, 60.0)
        # Ready before any approver row ended: no round, no gate.
        got = records.idle_waits(*_branch(files), _at("10:00"))
        assert (got["gate"], got["slot"]) == (0.0, 0.0)


    def test_answer_tasks_are_the_factorys() -> None:
        """343 R3: every task core reads as a run started by an answer is one of `factory.py`'s."""
        records = _load("factory_records_answer_tasks", RECORDS_PY)
        factory = _load("factory_answer_tasks_theirs", FACTORY_PY)
        assert records.ANSWER_TASKS == ("decided", "direct", "reask")
        assert set(records.ANSWER_TASKS) <= set(factory.TASKS), factory.TASKS
    '''
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "decide_waits or round_gates_count or answer_tasks or record_readers_live" 2>&1 | tail -6
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_record_readers_live_in_factory_records
    FAILED tests/test_modules.py::test_decide_waits_are_the_gaps_before_an_answered_run
    FAILED tests/test_modules.py::test_round_gates_count_only_rounds_up_to_ready
    FAILED tests/test_modules.py::test_answer_tasks_are_the_factorys - AttributeE...
    4 failed, 139 deselected in 0.41s

### Call 39

Command:
    grep -n "^SECONDS_RE\|^ROUND_GATE\|round-(\\\\d" scripts/factory_records.py | head; python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory_records.py")
    s = p.read_text()
    a = '''def train_spans(text: str, closed: datetime) -> list[tuple[datetime, datetime]]:'''
    assert s.count(a) == 1
    new = '''# The tasks whose run starts only on an answer (343): a blocking decision answered, a direction
    # given, a reask's yes (`factory.py`'s `TASKS`, which `test_answer_tasks_are_the_factorys` pins).
    # Core's own grouping of the factory's names, so no copy of a value `factory.py` holds.
    ANSWER_TASKS = ("decided", "direct", "reask")


    def idle_waits(show, listing, ready: datetime) -> dict:
        """What a factory change's idle time waited on, from its branch through `show` and `listing`
        (343): `decide`, one span for each `runs/costs.jsonl` row whose `task` is in `ANSWER_TASKS`,
        from the latest `ended` among the rows that started before it to its own `started` (none for a
        row with nothing before it, or a span with no length); and `gate` and `slot`, every attempt's
        `Seconds:` and `Waited:` summed over the round gate files (`gate_kind()`'s `round`) of the
        rounds up to the highest `round` of an approver row that ended by `ready`, a round after it
        never idle time. A row without times, and an attempt without the line, add nothing."""
        rows = []
        for row in _json_rows(show(COSTS.as_posix()) or ""):
            start, end = _run_time(row.get("started")), _run_time(row.get("ended"))
            if start and end and start <= end:
                rows.append((start, end, row))
        decide = []
        for start, _, row in rows:
            if row.get("task") not in ANSWER_TASKS:
                continue
            before = [e for s, e, _ in rows if s < start]
            if before and max(before) < start:
                decide.append((max(before), start))
        rounds = [
            r["round"]
            for _, e, r in rows
            if r.get("role") == "approver" and e <= ready
            and isinstance(r.get("round"), int) and not isinstance(r.get("round"), bool)
        ]  # fmt: skip
        gate = slot = 0.0
        last = max(rounds, default=0)
        for path in (listing("build") or "").splitlines():
            name = path.rpartition("/")[2]
            number = name[len("round-") : -len(".gate.md")]
            if gate_kind(name) != "round" or not number.isdigit() or int(number) > last:
                continue
            for attempt in read_gate_attempts(show(path) or ""):
                gate += attempt["seconds"] or 0
                slot += attempt["waited"] or 0
        return {"decide": sorted(decide), "gate": gate, "slot": slot}


    '''
    s = s.replace(a, new + a)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "decide_waits or round_gates_count or answer_tasks or record_readers_live or shared_name" 2>&1 | tail -3
Exit: 0
Output:
    175:UPGRADED_FILE_RE = re.compile(r"^round-(\d+)\.upgraded\.md$")
    1413:SECONDS_RE = re.compile(r"^Seconds: (\d+(?:\.\d+)?)\s*$")
    .....                                                                    [100%]
    5 passed, 138 deselected in 0.41s

### Call 40

Command:
    grep -n "^def _measure" -A8 tests/test_archive.py; grep -n "^def test_a_hand_built_change_without_transcripts" tests/test_archive.py
Exit: 0
Output:
    2432:def _measure(root: Path, name: str) -> tuple[dict, list[str]]:
    2433-    return sdlc.closing.measure_change(root, name, sdlc.load_config(root)[0])
    2434-
    2435-
    2436-def test_new_writes_opened_under_github_numbering(tmp_path, gh) -> None:
    2437-    """162 R1: numbered by the change's issue, the intent has its `opened:` all the same."""
    2438-    root = _repo(tmp_path)
    2439-    text = (_open(root) / "intent.md").read_text(encoding="utf-8")
    2440-    [stamp] = sdlc.frontmatter_list(text, "opened")
    2553:def test_a_hand_built_change_without_transcripts_records_lead_and_its_wait(

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_archive.py")
    s = p.read_text()
    anchor = "def test_a_hand_built_change_without_transcripts_records_lead_and_its_wait("
    new = '''def _tasked(role: str, task: str, rnd, started: str | None, ended: str | None) -> str:
        row = json.loads(_row(role, started, ended))
        return json.dumps({**row, "task": task, "round": rnd}) + "\\n"


    # 343: COSTS's run with its tasks: round 1's approver escalates, the builder's `decided` run
    # starts at 11:10, so 11:05 to 11:10 waits on the decision; idle is 10:20 to 10:30 and that.
    IDLE_COSTS = "".join([
        _tasked("builder", "build", 1, "10:00", "10:20"), _tasked("code", "review", 1, "10:30", "10:50"),
        _tasked("test", "review", 1, "10:40", "11:00"), _tasked("approver", "approve", 1, "11:00", "11:05"),
        _tasked("builder", "decided", 1, "11:10", "11:20"), _tasked("code", "review", 2, "11:20", "11:30"),
        _tasked("approver", "approve", 2, "11:30", "11:40"), _tasked("code", "review", None, "12:10", "12:20"),
        _tasked("approver", "approve", None, "12:30", "12:35"), _tasked("builder", "build", 1, None, None),
    ])  # fmt: skip
    # Round 1's gate ran 2 minutes after a minute's slot wait; round 3's ran after ready.
    ROUND_GATES = {
        "build/round-1.gate.md": "# Gate\\n\\n## Attempt 1\\n\\nVerdict: PASS\\nSeconds: 120\\nWaited: 60\\n",
        "build/round-3.gate.md": "# Gate\\n\\n## Attempt 1\\n\\nVerdict: PASS\\nSeconds: 600\\nWaited: 600\\n",
    }
    # The person asked from 10:22 to 10:25, inside idle.
    IDLE_ASKED = {"ts": datetime(2026, 10, 1, 10, 25, tzinfo=UTC), "kind": "answer", "reply": "yes",
                  "waited": 180.0}  # fmt: skip


    def _idle_shipped(root: Path, monkeypatch) -> tuple[str, str, str]:
        """A factory change with every record its idle split reads."""
        files = {**FACTORY_FILES, "runs/costs.jsonl": IDLE_COSTS, "runs/land-times.jsonl": LAND_TIMES,
                 **ROUND_GATES}  # fmt: skip
        name = _lead_shipped(root, monkeypatch, "2026-10-01T09:00Z", files)
        folder = f".sdlc/work/{name}"
        return name, folder, _git(root, "show", f"{name}:{folder}/intent.md")


    def _idle_fields(lead: dict) -> dict:
        return {k: v for k, v in lead.items() if k.startswith("idle_")}


    def test_close_splits_a_factory_changes_idle(tmp_path, gh, monkeypatch) -> None:
        """343 R4: the five `idle_*` fields, each from its record: the decision 11:05 to 11:10, the
        person asked 10:22 to 10:25, round 1's gate and slot (never round 3's, after ready), the rest
        what is left; they add up to `idle`, and every other field is as it was."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
        root = _repo(tmp_path)
        name, folder, text = _idle_shipped(root, monkeypatch)
        line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED, ASKED])
        assert missing is None
        lead = _lead([line])
        assert _idle_fields(lead) == {
            "idle_decide": 5, "idle_asked": 3, "idle_gate": 2, "idle_slot": 1, "idle_rest": 4,
        }  # fmt: skip
        assert sum(_idle_fields(lead).values()) == lead["idle"]
        assert {k: v for k, v in lead.items() if not k.startswith("idle_")} == {
            "lead": 240, "queued": 60, "agents": 85, "idle": 15, "ready_wait": 20, "landing": 60,
            "wait_checks": 0, "wait_asked": 2, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
            "wait_rest": 18, "source": "runs",
        }  # fmt: skip
        assert line.index("idle=") < line.index("idle_decide=") < line.index("ready_wait=")


    def test_no_idle_split_without_run_times_events_or_by_hand(tmp_path, gh, monkeypatch) -> None:
        """343 R5: a change built by hand, a factory change with no events, and one whose marks come
        from transcripts or git write no `idle_*` field; the rest of the line is as before."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
        root = _repo(tmp_path)
        name, folder, text = _idle_shipped(root, monkeypatch)
        line, _ = sdlc.closing._lead_line(root, name, folder, text, True, [])
        assert "idle_" not in line and _lead([line])["idle"] == 15
        line, _ = sdlc.closing._lead_line(root, name, folder, text, False, [IDLE_ASKED])
        assert "idle_" not in line and "ready_wait=" in line
        marks = sdlc.closing._lead_marks(root, name, folder, True, [])
        for source in ("transcripts", "git"):
            monkeypatch.setattr(sdlc.closing, "_lead_marks", lambda *_, s=source: (*marks[:4], s))
            line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED])
            assert missing is None and "idle_" not in line and f"source={source}" in line, line
            assert _lead([line])["idle"] == 15 and "wait_rest=" in line


    def test_a_failed_idle_split_keeps_the_lead_line(tmp_path, gh, monkeypatch) -> None:
        """343 R6: a raising reader drops only the `idle_*` fields: the line is as it would be without
        them, the coverage word is `idle_split=failed`, the error is kept, and close measures on."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
        root = _repo(tmp_path)
        name, folder, text = _idle_shipped(root, monkeypatch)
        events = [IDLE_ASKED, ASKED]
        good, _ = sdlc.closing._lead_line(root, name, folder, text, True, events)

        def boom(*_):
            raise RuntimeError("no records")

        monkeypatch.setattr(sdlc.factory_records, "idle_waits", boom)
        errors: list[str] = []
        line, missing = sdlc.closing._lead_line(root, name, folder, text, True, events, errors)
        assert missing == "idle_split=failed" and errors == ["lead: RuntimeError: no records"]
        assert line == " ".join(w for w in good.split(" ") if not w.startswith("idle_")), line
        line, missing = sdlc.closing._lead_line(root, name, folder, text, True, events)
        assert missing == "idle_split=failed" and line.startswith("Sdlc-Lead:")


    '''
    s = s.replace(anchor, new + anchor, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k "idle" 2>&1 | tail -5
Exit: 0
Output:
      staged .sdlc/work/001-thing/runs/land-times.jsonl
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_close_splits_a_factory_changes_idle - Asse...
    FAILED tests/test_archive.py::test_a_failed_idle_split_keeps_the_lead_line - ...
    2 failed, 1 passed, 186 deselected in 6.49s

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    s = p.read_text()
    rep = [
    ('''    asked = [
            (e["ts"] - timedelta(seconds=e.get("waited") or 0), e["ts"])
            for e in events
            if e.get("kind") == "answer" and e.get("ts") is not None
        ]
        where = sdlc._ledger_dir(main)''', '''    asked = _asked(events)
        where = sdlc._ledger_dir(main)'''),
    ('''def _ready_split(
        main: Path,''', '''def _asked(events: list[dict]) -> list[tuple[datetime, datetime]]:
        """Each dialog naming the change, as the span its `answer` event waited for the person."""
        return [
            (e["ts"] - timedelta(seconds=e.get("waited") or 0), e["ts"])
            for e in events
            if e.get("kind") == "answer" and e.get("ts") is not None
        ]


    def _ready_split(
        main: Path,'''),
    ('''def _lead_line(
        main: Path,''', '''def _idle_split(
        main: Path,
        branch: str,
        folder: str,
        events: list[dict],
        first: datetime,
        ready: datetime,
        intervals: list,
    ) -> dict:
        """A factory change's `idle`, `first` to `ready` less the agents' `intervals`, by cause
        (`metrics.idle_split()`, 343 R4), each from its record: `decide`, `gate` and `slot` from its
        branch (`factory_records.idle_waits()`), and `asked`, each dialog naming the change, as
        `_ready_split()` reads it."""
        waits = sdlc.factory_records.idle_waits(*_branch_files(main, branch, folder), ready)
        timed = {"decide": waits["decide"], "asked": _asked(events)}
        return sdlc.metrics.idle_split(first, ready, intervals, timed, waits["gate"], waits["slot"])


    def _lead_line(
        main: Path,'''),
    ('''    instead (`lead=none`, `lead=bad-opened`, `lead=failed`). Never raises: what made it fail is''',
     '''    instead (`lead=none`, `lead=bad-opened`, `lead=failed`), or the line and `idle_split=failed`
        when only its idle split failed (343 R6), which drops the `idle_*` fields alone. Never raises:
        what made it fail is'''),
    ('''            split = _ready_split(main, branch, folder, events, ready, landing or closed, closed)
            return sdlc.metrics.lead_trailer(parts, source, split), None''',
     '''            split = _ready_split(main, branch, folder, events, ready, landing or closed, closed)
            # 343 R4: `idle` by cause, only from the run's own times, with events for the person's.
            idle, word = None, None
            if factory and events and source == "runs" and "idle" in parts:
                try:
                    # `lead_time()` starts the clock at `opened` when the first run began before it.
                    start = max(first, opened)
                    idle = _idle_split(main, branch, folder, events, start, ready, intervals)
                except Exception as e:
                    if errors is not None:
                        errors.append(f"lead: {type(e).__name__}: {str(e)[:200]}")
                    word = "idle_split=failed"
            return sdlc.metrics.lead_trailer(parts, source, split, idle), word'''),
    ]
    for a, b in rep:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    sed -n "$(grep -n '^def _lead_line' scripts/closing.py | cut -d: -f1),+15p" scripts/closing.py
Exit: 0
Output:
    def _lead_line(
        main: Path,
        branch: str,
        folder: str,
        text: str,
        factory: bool,
        events: list[dict],
        errors: list[str] | None = None,
    ) -> tuple[str | None, str | None]:
        """The `Sdlc-Lead` line for a landing change, or None and the word `Sdlc-Coverage` gains
        instead (`lead=none`, `lead=bad-opened`, `lead=failed`), or the line and `idle_split=failed`
        when only its idle split failed (343 R6), which drops the `idle_*` fields alone. Never raises:
        what made it fail is
        added to `errors`, as `lead: <type>: <message>`, so a programming error is seen in close's
        report rather than hidden behind `lead=failed`. That message is the exception's raw text, for
        the person running close: it must never become a trailer, which holds numbers and names

### Call 43

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "idle or lead or split" 2>&1 | tail -4
Exit: 0
Output:
      staged .sdlc/work/001-thing/runs/ready-waits.jsonl
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait
    1 failed, 10 passed, 178 deselected in 23.94s

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_archive.py")
    s = p.read_text()
    a = '''        "wait_rest": 5,
        }  # fmt: skip
        assert {k: v for k, v in lead.items() if not k.startswith("wait_")} == {
            "lead": 240, "queued": 60, "agents": 85, "idle": 15, "ready_wait": 20, "landing": 60,
            "source": "runs",
        }  # fmt: skip'''
    assert s.count(a) == 1
    s = s.replace(a, '''        "wait_rest": 5,
        }  # fmt: skip
        assert {k: v for k, v in lead.items() if not k.startswith("wait_")} == {
            "lead": 240, "queued": 60, "agents": 85, "idle": 15, "ready_wait": 20, "landing": 60,
            "source": "runs",
            # 343 R4: no answered run, round gate or dialog inside idle, so it is all the rest.
            "idle_decide": 0, "idle_asked": 0, "idle_gate": 0, "idle_slot": 0, "idle_rest": 15,
        }  # fmt: skip''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k "idle or lead or split or timing" 2>&1 | tail -2
Exit: 0
Output:
    ............                                                             [100%]
    12 passed, 177 deselected in 27.18s

### Call 45

Command:
    cp scripts/closing.py /tmp/343-closing.py && python3 -c "
    from pathlib import Path
    p=Path('scripts/closing.py'); s=p.read_text(); a='if factory and events and source == \"runs\" and \"idle\" in parts:'
    assert s.count(a)==1; p.write_text(s.replace(a,'if factory and events and \"idle\" in parts:'))" && uv run --group dev pytest -q tests/test_archive.py -k "no_idle_split_without" 2>&1 | tail -1; cp /tmp/343-closing.py scripts/closing.py && grep -c 'source == "runs"' scripts/closing.py
Exit: 0
Output:
    1 failed, 188 deselected in 1.73s
    1

### Call 46

Command:
    grep -n "^ROOT\|^from pathlib\|^import" tests/test_metrics.py | head; python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_metrics.py")
    s = p.read_text()
    anchor = "# ---------------------------------------------------------------- what ran underneath (170)"
    new = '''@pytest.mark.portable
    def test_every_lead_cause_field_is_documented() -> None:
        """343 R11: REFERENCE.md's *Metrics* and the module's contract name every `idle_<cause>` and
        `wait_<cause>` field, and the coverage word a failed idle split leaves."""
        reference = (Path(__file__).resolve().parents[1] / "docs" / "REFERENCE.md").read_text(
            encoding="utf-8"
        )
        fields = [f"idle_{c}" for c in metrics.IDLE_CAUSES] + [f"wait_{c}" for c in metrics.READY_CAUSES]
        for name, text in (("REFERENCE.md", reference), ("metrics.py", metrics.__doc__)):
            missing = [f for f in [*fields, "idle_split=failed"] if f"`{f}`" not in text]
            assert not missing, f"{name} doesn't name {missing}"


    '''
    s = s.replace(anchor, new + anchor, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k "documented" 2>&1 | grep -E "^E  .*doesn't" | head
Exit: 0
Output:
    10:import importlib.util
    11:import json
    12:import re
    13:import subprocess
    15:from pathlib import Path
    17:import pytest
    19:ROOT = Path(__file__).resolve().parents[1]
    E           AssertionError: REFERENCE.md doesn't name ['idle_decide', 'idle_asked', 'idle_gate', 'idle_slot', 'idle_rest', 'wait_gate', 'idle_split=failed']

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_metrics.py")
    s = p.read_text()
    a = '''    reference = (Path(__file__).resolve().parents[1] / "docs" / "REFERENCE.md").read_text(
            encoding="utf-8"
        )'''
    s = s.replace(a, '''    reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")''')
    p.write_text(s)

    p = Path("scripts/metrics.py")
    s = p.read_text()
    rep = [
    ('''    lead_time(opened, closed, first, ready, landing, intervals) -> dict   seconds by part
        ready_split(ready, end, timed, slot)          -> dict      `ready_wait`'s seconds by cause
        lead_trailer(lead, source, split=None)        -> line      `Sdlc-Lead`''',
    '''    lead_time(opened, closed, first, ready, landing, intervals) -> dict   seconds by part
        ready_split(ready, end, timed, slot, gate=0)  -> dict      `ready_wait`'s seconds by cause
        idle_split(first, ready, intervals, timed, gate, slot) -> dict   `idle`'s seconds by cause
        lead_trailer(lead, source, split=None, idle=None) -> line  `Sdlc-Lead`'''),
    ('''A factory change with a ready mark and events also splits `ready_wait` by cause (308,
    `READY_CAUSES`), as five fields right after it: `wait_checks` (its acceptance checks run before
    ready, `factory.py precheck`), `wait_asked` (a dialog naming the change), `wait_train` (a train
    under way), `wait_slot` (the hand gate's slot wait) and `wait_rest`, the minutes the other four
    leave, so the five add up to `ready_wait`. Close writes all five or none: a `Close` commit without
    them is unsplit, never a wait of 0, and `LEAD_PARTS` never holds them, so the shares count
    `ready_wait` once.''',
    '''A factory change with a ready mark and events also splits `ready_wait` by cause (308,
    `READY_CAUSES`), as six fields right after it: `wait_checks` (its acceptance checks run before
    ready, `factory.py precheck`), `wait_asked` (a dialog naming the change), `wait_train` (a train
    under way), `wait_gate` (the hand gate running, its `Seconds:`, from 343), `wait_slot` (the hand
    gate's slot wait) and `wait_rest`, the minutes the others leave, so they add up to `ready_wait`.
    Close writes all of them or none: a `Close` commit without them is unsplit, never a wait of 0. One
    from before 343 carries the five but `wait_gate`, and is still split; `gate`'s share is read only
    from the lines that carry it.

    A factory change whose marks are its run files (`source=runs`), with events, also splits `idle`
    by cause (343, `IDLE_CAUSES`), as five fields right after `idle=`: `idle_decide` (a `decided`,
    `direct` or `reask` run waiting on its answer, from the latest earlier run's end to its start),
    `idle_asked` (a dialog naming the change), `idle_gate` (the round gates' `Seconds:` up to the
    round that made it ready), `idle_slot` (their `Waited:`) and `idle_rest`, the minutes the others
    leave, so the five add up to `idle`. Close writes all five or none; a `Close` commit without them
    is unsplit, never an idle of 0. When reading the records for it fails, the line is written without
    them and `Sdlc-Coverage` gains `idle_split=failed`. Rounded cumulatively, each field the minutes
    its running total adds. `LEAD_PARTS` never holds a cause field, so the shares count `idle` and
    `ready_wait` once.'''),
    ]
    for a, b in rep:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)

    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    a = '''A factory change whose close has its ready mark and its transcripts' events also splits
    `ready_wait` by what it waited on, as five fields right after it: `wait_checks` (its acceptance
    checks, run by the build's `precheck` before it was handed back, from its `runs/ready-waits.jsonl`),
    `wait_asked` (a question naming the change, the landing's included, while it waited for your
    answer), `wait_train` (any landing train under way, from the train log in the git common dir,
    `sdlc-factory-trains.jsonl`), `wait_slot` (the hand gate's wait for a slot, its `Waited:` lines) and
    `wait_rest`, the minutes the other four leave, so the five add up to `ready_wait`. A moment two of
    the timed ones share counts once, for the first in that order. A change built by hand, or one
    with no events, gets none of them, since its rest would hide your time; a `Close` commit without
    them is unsplit, never a wait of 0. The retrospective gives each cause's share of `ready_wait`
    over the changes whose line carries all five (`process.lead.ready_causes`).'''
    b = '''A factory change whose close has its ready mark and its transcripts' events also splits
    `ready_wait` by what it waited on, as six fields right after it: `wait_checks` (its acceptance
    checks, run by the build's `precheck` before it was handed back, from its `runs/ready-waits.jsonl`),
    `wait_asked` (a question naming the change, the landing's included, while it waited for your
    answer), `wait_train` (any landing train under way, from the train log in the git common dir,
    `sdlc-factory-trains.jsonl`), `wait_gate` (the hand gate running, its `Seconds:` lines),
    `wait_slot` (the hand gate's wait for a slot, its `Waited:` lines) and `wait_rest`, the minutes
    the others leave, so the six add up to `ready_wait`. A moment two of the timed ones share counts
    once, for the first in that order. A change built by hand, or one with no events, gets none of
    them, since its rest would hide your time; a `Close` commit without them is unsplit, never a wait
    of 0. The retrospective gives each cause's share of `ready_wait` over the changes whose line
    carries the five fields every split has had (`process.lead.ready_causes`); `wait_gate` came
    later, so its share is taken only over the lines that carry it, with its own count.

    When the factory change's times come from its run files (`source=runs`) and it has events, close
    splits `idle` the same way, as five fields right after `idle=`: `idle_decide` (a run that starts
    only on an answer, a `decided`, `direct` or `reask` run, waiting from the end of the latest run
    before it to its own start: a blocking decision, a direction or a reask, yours or autopilot's),
    `idle_asked` (a question naming the change, while it waited for your answer), `idle_gate` (the
    round gates running, the `Seconds:` lines of `build/round-<N>.gate.md` for the rounds up to the
    one that made it ready), `idle_slot` (their `Waited:` lines) and `idle_rest`, the minutes the
    others leave, so the five add up to `idle`. The rest is time between steps, a park, and nights:
    nothing is guessed from the clock. A change built by hand, one with no events, or one timed from
    transcripts or git gets none of them, and a `Close` commit without them is unsplit, never an idle
    of 0. When reading the records for it fails, the line is still written without them, and
    `Sdlc-Coverage` gains `idle_split=failed`. The retrospective gives each cause's share of `idle`
    over the changes whose line carries all five (`process.lead.idle_causes`), and the report names
    them after the ready wait's.'''
    assert s.count(a) == 1
    s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k "documented" 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 219 deselected in 0.17s

### Call 48

Command:
    uv run --group dev ruff format scripts/metrics.py scripts/closing.py scripts/factory_records.py scripts/retro.py tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py && git diff --stat
Exit: 0
Output:
    1 file reformatted, 7 files left unchanged
     docs/REFERENCE.md          |  31 ++++++--
     scripts/closing.py         |  63 ++++++++++++----
     scripts/factory_records.py |  45 ++++++++++++
     scripts/metrics.py         | 175 ++++++++++++++++++++++++++++++++-------------
     scripts/retro.py           |  76 +++++++++++++++-----
     tests/test_archive.py      | 118 ++++++++++++++++++++++++++++--
     tests/test_metrics.py      | 123 ++++++++++++++++++++++++++-----
     tests/test_modules.py      |  99 +++++++++++++++++++++++++
     tests/test_retro.py        |  96 ++++++++++++++++++++++++-
     9 files changed, 716 insertions(+), 110 deletions(-)
    [This command modified 1 file you've previously read: tests/test_metrics.py. Call Read before editing.]

### Call 49

Command:
    uv run --group dev ruff check scripts/metrics.py scripts/closing.py scripts/factory_records.py scripts/retro.py tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py
Exit: 1
Output:
    2564 |     _tasked("test", "review", 1, "10:40", "11:00"), _tasked("approver", "approve", 1, "11:00", "11:05"),
    2565 |     _tasked("builder", "decided", 1, "11:10", "11:20"), _tasked("code", "review", 2, "11:20", "11:30"),
    2566 |     _tasked("approver", "approve", 2, "11:30", "11:40"), _tasked("code", "review", None, "12:10", "12:20"),
         |                                                                                                     ^^^^^^^
    2567 |     _tasked("approver", "approve", None, "12:30", "12:35"), _tasked("builder", "build", 1, None, None),
    2568 | ])  # fmt: skip
         |

    E501 Line too long (103 > 100)
        --> tests/test_archive.py:2567:101
         |
    2565 |     _tasked("builder", "decided", 1, "11:10", "11:20"), _tasked("code", "review", 2, "11:20", "11:30"),
    2566 |     _tasked("approver", "approve", 2, "11:30", "11:40"), _tasked("code", "review", None, "12:10", "12:20"),
    2567 |     _tasked("approver", "approve", None, "12:30", "12:35"), _tasked("builder", "build", 1, None, None),
         |                                                                                                     ^^^
    2568 | ])  # fmt: skip
    2569 | # Round 1's gate ran 2 minutes after a minute's slot wait; round 3's ran after ready.
         |

    Found 5 errors.

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path("tests/test_archive.py")
    s = p.read_text()
    a = s.index('IDLE_COSTS = "".join([')
    b = s.index('])  # fmt: skip', a)
    block = s[a:b]
    calls = re.findall(r'_tasked\([^)]*\)', block)
    new = 'IDLE_COSTS = "".join([\n' + "".join(f"    {c},\n" for c in calls)
    s = s[:a] + new + s[b:]
    s = s.replace(new + '])  # fmt: skip', new + '])')
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests/test_archive.py && uv run --group dev ruff check scripts/ tests/ && sed -n 2560,2576p tests/test_archive.py
Exit: 0
Output:
    1 file reformatted
    All checks passed!
    # 343: COSTS's run with its tasks: round 1's approver escalates, the builder's `decided` run
    # starts at 11:10, so 11:05 to 11:10 waits on the decision; idle is 10:20 to 10:30 and that.
    IDLE_COSTS = "".join(
        [
            _tasked("builder", "build", 1, "10:00", "10:20"),
            _tasked("code", "review", 1, "10:30", "10:50"),
            _tasked("test", "review", 1, "10:40", "11:00"),
            _tasked("approver", "approve", 1, "11:00", "11:05"),
            _tasked("builder", "decided", 1, "11:10", "11:20"),
            _tasked("code", "review", 2, "11:20", "11:30"),
            _tasked("approver", "approve", 2, "11:30", "11:40"),
            _tasked("code", "review", None, "12:10", "12:20"),
            _tasked("approver", "approve", None, "12:30", "12:35"),
            _tasked("builder", "build", 1, None, None),
        ]
    )
    # Round 1's gate ran 2 minutes after a minute's slot wait; round 3's ran after ready.
    [This command modified 1 file you've previously read: tests/test_archive.py. Call Read before editing.]

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/343-idle-and-rest-causes/plan.md")
    s = p.read_text()
    rep = [
    ('''  `gate=0.0` and caps `gate`, then `slot`, at what is left (the timed causes stay
      `READY_CAUSES[:3]`); new `IDLE_CAUSES` and `idle_split()`, which reuses the same clip-and-union
      as `ready_split()` (the inner `union`/`length` lifted to module helpers so both share them) and
      removes the agents' union first; `lead_trailer()` gains `idle=` and writes five `idle_*` fields
      after `idle=`, rounded cumulatively as `wait_*` already are; the docstring's contract names the
      new fields and `idle_split=failed`.''',
    '''  `gate=0.0` and caps `gate`, then `slot`, at what is left (the timed causes stay
      `READY_CAUSES[:3]`); new `IDLE_CAUSES` and `idle_split()`, which reuses the same clip-and-union
      as `ready_split()` (its inner `union`/`length` lifted to `_union()`/`_length()`, and the
      per-cause claim to `_claim()`, so both share them), with the agents' union taken first;
      `lead_trailer()` gains `idle=` and writes five `idle_*` fields after `idle=`, rounded
      cumulatively by one helper both splits share (`_cause_fields()`); the docstring's contract
      names the new fields and `idle_split=failed`.'''),
    ('''  on failure keeps the line and returns `idle_split=failed`, adding `lead: <type>: <message>` to
      `errors`.''', '''  on failure keeps the line and returns `idle_split=failed`, adding `lead: <type>: <message>` to
      `errors`. It passes `max(first, opened)` as the split's first, since `lead_time()` starts the
      clock at `opened` when the first run began before it, so the parts sum to that `idle`.'''),
    ('''  only over lines carrying `wait_gate`); `_lead_text()` adds the idle sentence, and both sentences
      say `(of <n>)` beside a cause whose count differs from the others'.''',
    '''  only over lines carrying `wait_gate`), both through one `_cause_shares()`; `_lead_text()` adds
      the idle sentence, and both sentences head with the count most causes share and say `(of <n>)`
      beside a cause whose count differs (so the ready sentence's `gate` says its smaller count; with
      only older lines, the ready sentence is today's text).'''),
    ('''`git revert` of the change's commit covers the code. It does not undo the `Close` commits closed
    while it was in: they keep their `idle_*` and `wait_gate` fields. Those stay harmless after a
    revert, since `parse_trailers()` reads any `k=v` and the reverted `lead_view()` neither reads the
    `idle_*` fields nor requires `wait_gate` (it keys on 308's five), so nothing needs undoing.''',
    '''`git revert` of the change's commit covers the code. It does not undo the `Close` commits closed
    while it was in: they keep their `idle_*` and `wait_gate` fields, and history can't be rewritten
    for them. They stay readable after a revert, since `parse_trailers()` reads any `k=v` and the
    reverted `lead_view()` ignores the `idle_*` fields; it would read those lines' ready split from
    308's five fields alone, so their `wait_gate` minutes would fall out of its shares (each `wait_rest`
    smaller by them). Nothing needs a command to undo.'''),
    ]
    for a, b in rep:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 52

Command:
    uv run --group dev pytest -q tests/test_metrics.py tests/test_modules.py tests/test_retro.py -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 21%]
    ........................................................................ [ 31%]
    ........................................................................ [ 42%]
    ........................................................................ [ 53%]
    ........................................................................ [ 63%]
    ........................................................................ [ 74%]
    ........................................................................ [ 85%]
    ........................................................................ [ 95%]
    ............................                                             [100%]
    676 passed in 452.07s (0:07:32)

### Call 53

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "idle or lead or split or timing or opened" -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............                                                           [100%]
    14 passed in 24.46s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py -n 4
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................                                                       [100%]
    18 passed in 1.29s

### Call 55

Command:
    uv run --group dev ruff format --check . && uv run --group dev ruff check .
Exit: 0
Output:
    396 files already formatted
    All checks passed!

## Run 2

Session: 16347aae-84f7-41c1-9c02-3dcacd303fb2
Task: fix

### Call 1

Command:
    tail -60 .sdlc/work/343-idle-and-rest-causes/build/round-1.gate.md
Exit: 0
Output:
        E             "coverage": "none: no transcripts for this repo",
        E             "trailers": [
        E               "Sdlc-Mode: manual",
        E               "Sdlc-Coverage: none: no transcripts for this repo",
        E               "Sdlc-Totals: elapsed=603 required=3 target=4 allowance=1",
        E               "Sdlc-Rework: final=0",
        E               "Sdlc-Happy: intent=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0",
        E               "Sdlc-Lead: lead=1 ready_wait=0 source=git",
        E               "Sdlc-Runtime: plugin=1.14.1"
        E             ]
        E           }
        E         }
        E
        E       assert 1 == 0
        E        +  where 1 = CompletedProcess(args=['uv', 'run', '--quiet', '--script', '<path-to-clone>/.claude/worktrees/...\n      "Sdlc-Lead: lead=1 ready_wait=0 source=git",\n      "Sdlc-Runtime: plugin=1.14.1"\n    ]\n  }\n}\n', stderr='

        tests/test_adoption.py:454: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist
        1 failed, 5004 passed, 61 skipped in 1288.25s (0:21:28)

### Call 2

Command:
    head -20 .sdlc/work/343-idle-and-rest-causes/build/round-1.gate.md; grep -n "def test_with_no_tracker_a_change_runs_where_gh_doesnt_exist" -A40 tests/test_adoption.py | grep -n "PATH\|GIT_CONFIG\|gpg\|env" ; git config --global --get commit.gpgsign; git config --global --get gpg.program; git config --global --get gpg.format
Exit: 1
Output:
    Command: ./round-check.sh
    Scope: round
    Build: 5cf7b8a6c6df9f17
    Exit: 1
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 1295.5
    Waited: 2873.4
    Tree: unchanged

    Last 80 lines of its output:

                _git(root, "init", "-q", "-b", "main")
                _git(root, "add", "-A")
                _git(root, "commit", "-q", "-m", "init")

    2:424-    """A tracker is optional: with `target = "none"` and no `gh` anywhere on PATH, a change still
    38:460-    """332 R8: started as the skills start it, `uv run --script`, which puts its own environment's
    39:461-    `bin` first on `PATH`, the script runs a host's check calling a bare `python` with the
    40:462-    person's `PATH`: the person's `python` answers, never the plugin's."""
    false

### Call 3

Command:
    sed -n 380,458p tests/test_adoption.py; grep -rn "gpgsign\|gpg" tests/test_adoption.py tests/conftest.py | head
Exit: 0
Output:
        made = _run(root, "new", "plain", "--worktree", path=path)
        assert made.returncode == 0, made.stderr
        tree = root / ".claude" / "worktrees" / "001-plain"
        intent = tree / ".sdlc" / "work" / "001-plain" / "intent.md"
        intent.write_text(
            intent.read_text(encoding="utf-8").replace("impact:\n", "impact: none\n", 1),
            encoding="utf-8",
        )
        synced = _run(tree, "sync", path=path)
        assert synced.returncode == 0, synced.stderr
        assert json.loads(synced.stdout)["nothing to sync"] == "archive.target is none"
        assert _run(tree, "ship", "001", path=path).returncode == 0
        _git(tree, "add", ".sdlc")
        _git(tree, "commit", "-q", "-m", "ship 001")
        closed = _run(root, "close", "001", path=path)
        assert closed.returncode == 0, closed.stdout + closed.stderr
        assert json.loads(closed.stdout)["archive"]["kept_because"] == "archive.target is none"


    @pytest.mark.skipif(os.name == "nt", reason="the fake python is a shebang script")

### Call 4

Command:
    cd /tmp && git config --list --show-origin 2>/dev/null | grep -i "sign\|gpg"; env | grep -i "^GIT_" | sed 's/=.*/=…/'
Exit: 0
Output:
    file:<home>/.gitconfig	user.signingkey=0C009166AE9AD6A8
    file:<home>/.gitconfig	commit.gpgsign=false
    GIT_EDITOR=…
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/343-idle-and-rest-causes

### Call 5

Command:
    uv run --group dev pytest -q tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 6.31s

### Call 6

Command:
    git diff -U0 scripts/closing.py | grep "^[+-]" | grep -i "_git\|commit\|gpg\|sign" ; git log -1 --format=%cI -g 2>/dev/null | head -1; stat -f "%Sm" ~/.gitconfig
Exit: 0
Output:
    2026-12-12T08:07:07+08:00
    Dec 12 14:17:31 2026

### Call 7

Command:
    ls .sdlc/work/343-idle-and-rest-causes/notes.md 2>/dev/null; cat >> .sdlc/work/343-idle-and-rest-causes/notes.md <<'EOF'
    # Notes

    - [ ] `tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the
      person's global git config: with `commit.gpgsign=true` there, close's commit runs `gpg`, which
      the test's narrowed `PATH` (git, uv, python3 alone) can't find, and the test fails (round 1's
      gate). Isolate it from the global config (`GIT_CONFIG_GLOBAL` pointed at an empty file, or
      `commit.gpgsign=false` in the scratch repo). Not this change's code, so left out of it.
    EOF
Exit: 0
Output:
    (Bash completed with no output)

