# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ee2fd0bf-4fef-4048-94fa-abf39a8b4be7
Task: build

### Call 1

Command:
    ls .sdlc/work/518-ready-wait-has-a-cause/ && cat .sdlc/work/518-ready-wait-has-a-cause/*.md && git log --oneline -3 && git status --short
Exit: 75
Output:
    518-ready-wait-has-a-cause: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/518-ready-wait-has-a-cause/ && cat .sdlc/work/518-ready-wait-has-a-cause/*.md && git log --oneline -3 && git status --short
Exit: 0
Output:
    - **The supervisor ledger's instruction lines naming the change.** The ledger records and reminds, and never acts. A line naming a change (`land A alone first`) isn't a wait on it.
    - **Autopilot run spans.** `AUTOPILOT_STATE` holds only the latest run, with no log, so there is no record to read across changes.
    - **Claiming the late causes before `gate` and `slot`.** That would move those two fields' seconds on the same records, which redefines them.
    - **A dependency with no `Close` commit counted as open, as `summarize()` does.** At close, that dependency was dropped or never existed. It would claim the whole window with nothing behind it.
    - **A new file for the mark.** One more kind of row in the file close already reads is a smaller surface for `sdlc` to read of the factory's, and the existing reader already passes over it.
    - **The subtraction: move `ready` to the handback, or drop `rest`.** Moving `ready` would redefine `idle` and `ready_wait` on every line from now on, against 117 recorded lines that couldn't be compared. `rest` is what keeps the parts summi

    ## Verification

    - `./check.sh`: ruff, the format check and pytest all green, and `claude plugin validate --strict` passes. The new tests above are in the pytest output, and `test_reference_names_every_wait_and_idle_cause` passes.
    - `uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_factory_loop.py -n auto --dist worksteal`: all pass.
    - The `checks.md` section *The handback mark is documented* passes through `sdlc.py accept`.
    - The person's, after it lands:
      - The next factory change's `Close` commit (`git log -1 --format=%B` on the base branch) carries `wait_depends=` and `wait_handed=` between `wait_slot=` and `wait_rest=`, and its `wait_*` fields sum to `ready_wait=`.
      - The next retrospective's *Ready and waiting by cause* names "a change it depends on" and "handed back, no landing started", each with its own `(of n)`. Whether `handed` takes most of what was `rest` is read there, and it says whose wait

    aab61523 Close 512-product-doc-horizon
    86dd32d8 A Horizon section in the product doc for long-term ideas
    eef812fe Close 511-checks-know-their-base
    ?? .sdlc/work/518-ready-wait-has-a-cause/

### Call 3

Command:
    grep -n "READY_\|def ready_split\|def _claim\|def _union\|def _cause_fields\|def lead_trailer\|wait_" scripts/metrics.py | head -80
Exit: 0
Output:
    155:ready, `factory.py precheck`), `wait_asked` (a dialog naming the change), `wait_train` (a train
    156:under way), `wait_pool` and `wait_memory` (a factory step waiting for the machine's slots, or for
    157:memory, from its `runs/machine-waits.jsonl`, from 359), `wait_gate` (the hand gate running, its
    158:`Seconds:`, from 343), `wait_slot` (the hand gate's slot wait) and `wait_rest`, the minutes the
    160:without them is unsplit, never a wait of 0. One from before 343 carries the five but `wait_gate`,
    161:and one from before 359 none of `wait_pool` and `wait_memory`, and each is still split; a later
    1975:READY_CAUSES = ("checks", "asked", "train", "pool", "memory", "gate", "slot", "rest")
    1976:READY_TIMED = ("checks", "asked", "train", "pool", "memory")
    1979:def _union(spans) -> list[list[datetime]]:
    1994:def _claim(
    2015:def ready_split(
    2022:    """`ready_wait`, `ready` to `end`, in seconds by cause (`READY_CAUSES`): each of `timed`'s
    2023:    `READY_TIMED` intervals clipped to the window, an instant counted once, for the first cause
    2026:    out = dict.fromkeys(READY_CAUSES, 0.0)
    2027:    out.update(_claim(ready, end, timed, READY_TIMED, []))
    2028:    left = max(0.0, (end - ready).total_seconds()) - sum(out[c] for c in READY_TIMED)
    2069:def _cause_fields(total: int, split: dict, prefix: str, causes: tuple[str, ...]) -> dict:
    2086:def lead_trailer(
    2091:    359); with `ready_split()`'s `split` and a `ready_wait`, its `wait_<cause>` fields follow
    2097:        ("ready_wait", split, "wait_", READY_CAUSES),

### Call 4

Command:
    grep -n "_ready_split\|_lead_marks\|_close_times\|_lead_line\|ready_waits\|READY_WAITS\|names_change\|depends_on" scripts/closing.py | head -60
Exit: 0
Output:
    285:def _close_times(main: Path, trunk: str) -> dict[str, datetime]:
    356:def _lead_marks(
    417:def _ready_split(
    428:    (`run_records.ready_waits()`); `asked`, each dialog naming the change, its `answer`
    443:        "checks": records.ready_waits(show(records.READY_WAITS)).get("checks", []),
    466:    `asked`, each dialog naming the change, as `_ready_split()` reads it."""
    473:def _lead_line(
    496:        first, ready, landing, intervals, source = _lead_marks(
    505:            split = _ready_split(main, branch, folder, events, ready, landing or closed, closed)
    661:    close (`_lead_line()`), shown in its report and never turned into a trailer line."""
    706:            lead, missing = _lead_line(main, branch, folder, text, way == "factory", events, errors)
    745:        closes = _close_times(main, cfg["git"]["base"])
    747:        for ident in sdlc.depends_on(text):
    748:            name = next((n for n in closes if sdlc.names_change(n, ident)), ident)
    1283:    found = [(t, b) for t, b in trees if sdlc.names_change(b, ident)] if ident else []

### Call 5

Command:
    sed -n 140,175p scripts/metrics.py; echo ----; sed -n 1960,2110p scripts/metrics.py
Exit: 0
Output:
        `idle_split()`'s `idle` and an `idle` part, its `idle_<cause>` fields follow `idle=` (343,
        359); with `ready_split()`'s `split` and a `ready_wait`, its `wait_<cause>` fields follow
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


    # The longest a value of `Sdlc-Runtime` may be: a version or a model's name, never a sentence.
    RUNTIME_CAP = 64

### Call 6

Command:
    sed -n 270,300p scripts/closing.py; echo ----; sed -n 350,520p scripts/closing.py; echo ----; sed -n 690,760p scripts/closing.py
Exit: 0
Output:
                dirs, branch, branch, cfg["commands"]["check"], roles, models
            )
            if not events:
                return from_history("no transcripts for this change")
            closes = _close_times(main, cfg["git"]["base"])
            dep_closes = {}
            for ident in sdlc.depends_on(text):
                name = next((n for n in closes if sdlc.names_change(n, ident)), ident)
                dep_closes[name] = closes.get(name)
            summary = sdlc.metrics.summarize(events, dep_closes, settings, way, tier, landed)
            summary["coverage"] = f"transcripts={files} {summary['coverage']}"
            summary["by_hand"] = sdlc.metrics.by_hand(events)  # Stages run by hand, `Sdlc-ByHand`.
            return finish(summary, events)
        except Exception as e:
            return from_history(f"capture failed: {type(e).__name__}")


    def fix_trailers(main: Path, branch: str) -> list[str]:
        """An `Sdlc-Fixes:` line for each bug the change's intent names on `fixes:`, with its
        severity, reported date and introducing change as the register held them in the newest commit

### Call 7

Command:
    sed -n 640,690p scripts/closing.py; grep -n "_lead_line\|_ready_split\|_close_times" tests/*.py | head -40
Exit: 0
Output:
    tests/test_archive.py:2539:def test_close_times_a_factory_change_from_its_run_files(tmp_path, gh, capsys, monkeypatch):
    tests/test_archive.py:2565:    real = sdlc.closing._lead_line
    tests/test_archive.py:2566:    monkeypatch.setattr(sdlc.closing, "_lead_line", lambda *_: (None, None))
    tests/test_archive.py:2569:    monkeypatch.setattr(sdlc.closing, "_lead_line", real)
    tests/test_archive.py:2623:    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [ASKED])
    tests/test_archive.py:2648:    line, _ = sdlc.closing._lead_line(root, name, folder, text, True, [])
    tests/test_archive.py:2650:    line, _ = sdlc.closing._lead_line(root, name, folder, text, False, [ASKED])
    tests/test_archive.py:2710:    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED, ASKED])
    tests/test_archive.py:2728:    line, missing = sdlc.closing._lead_line(late, name, folder, text, True, [IDLE_ASKED])
    tests/test_archive.py:2760:    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED])
    tests/test_archive.py:2780:    line, _ = sdlc.closing._lead_line(root, name, folder, text, True, [])
    tests/test_archive.py:2782:    line, _ = sdlc.closing._lead_line(root, name, folder, text, False, [IDLE_ASKED])
    tests/test_archive.py:2787:        line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED])
    tests/test_archive.py:2792:def test_a_failed_idle_split_keeps_the_lead_line(tmp_path, gh, monkeypatch) -> None:
    tests/test_archive.py:2800:    good, _ = sdlc.closing._lead_line(root, name, folder, text, True, events)
    tests/test_archive.py:2807:    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, events, errors)
    tests/test_archive.py:2810:    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, events)
    tests/test_metrics.py:2055:def test_the_lead_line_round_trips_with_minutes_and_a_source_word() -> None:
    tests/test_metrics.py:2073:def test_ready_split_parts_sum_to_ready_wait() -> None:
    tests/test_retro.py:3107:def test_without_a_lead_line_every_other_figure_is_as_it_was() -> None:

### Call 8

Command:
    sed -n 2040,2200p tests/test_metrics.py; grep -n "READY_CAUSES\|wait_rest\|ready_split\|wait_slot" tests/*.py | head -50
Exit: 0
Output:
    tests/test_metrics.py:2141:    assert sum(read.get(f"wait_{c}", 0) for c in metrics.READY_CAUSES) == read["ready_wait"] == 2, (
    tests/test_metrics.py:2216:        "wait_gate=2 wait_slot=0 wait_rest=8 landing=20 source=runs"
    tests/test_metrics.py:2251:        f"wait_{c}" for c in metrics.READY_CAUSES
    tests/test_metrics.py:2475:    assert metrics.READY_CAUSES == ("checks", "asked", "train", "pool", "memory", "gate", "slot",
    tests/test_metrics.py:2481:    got = metrics.ready_split(_t(0), _t(100), timed, 0, 5 * 60)
    tests/test_metrics.py:2491:    line = metrics.lead_trailer(parts, "runs", metrics.ready_split(
    tests/test_metrics.py:2503:    split = metrics.ready_split(_t(0), _t(97), timed, 600, 120)
    tests/test_metrics.py:2512:    assert sum(read[f"wait_{c}"] for c in metrics.READY_CAUSES) == read["ready_wait"]
    tests/test_metrics.py:2515:                                 metrics.ready_split(_t(0), _t(1), {}, 0))  # fmt: skip
    tests/test_metrics.py:2807:    `metrics.READY_CAUSES` and no other, its splitting of `idle` `idle_<cause>` for each of
    tests/test_metrics.py:2812:    assert set(_fields(ready, "wait_")) == set(metrics.READY_CAUSES), ready
    tests/test_retro.py:3130:    split = {"wait_checks": 10, "wait_asked": 20, "wait_train": 0, "wait_slot": 5,
    tests/test_retro.py:3131:             "wait_rest": 25}  # fmt: skip
    tests/test_retro.py:3161:    old = {"wait_checks": 10, "wait_asked": 20, "wait_train": 0, "wait_slot": 5,
    tests/test_retro.py:3162:           "wait_rest": 25}  # fmt: skip
    tests/test_retro.py:3163:    new = {"wait_checks": 8, "wait_asked": 8, "wait_train": 8, "wait_gate": 6, "wait_slot": 8,
    tests/test_retro.py:3164:           "wait_rest": 2}  # fmt: skip
    tests/test_retro.py:3197:     "wait_gate": 6, "wait_slot": 8, "wait_rest": 2},
    tests/test_retro.py:7391:           "wait_train": 0, "wait_slot": 10, "wait_rest": 10}  # fmt: skip
    tests/test_retro.py:7395:           "wait_gate": 0, "wait_slot": 0, "wait_rest": 5}  # fmt: skip

### Call 9

Command:
    sed -n 2200,2260p tests/test_metrics.py; echo -----; sed -n 2465,2520p tests/test_metrics.py; echo ----; sed -n 2790,2830p tests/test_metrics.py
Exit: 0
Output:
        ready = _reference_paragraph("splits `ready_wait` by what it waited on")
        assert set(_fields(ready, "wait_")) == set(metrics.READY_CAUSES), ready
        idle = _reference_paragraph("splits `idle` the same way")
        assert set(_fields(idle, "idle_")) == set(metrics.IDLE_CAUSES), idle
        for para, prefix, split, key in ((ready, "wait_", retro.READY_SPLIT, "ready_causes"),
                                         (idle, "idle_", retro.IDLE_SPLIT, "idle_causes")):  # fmt: skip
            share = para.split("over the changes whose line carries", 1)[1]
            share = share.split(f"(`process.lead.{key}`)", 1)[0]
            assert _fields(share, prefix) == list(split), share


    def test_reference_lists_the_use_steps_gate_kinds_and_lead_parts() -> None:
        """507 R8: REFERENCE.md names `Sdlc-Use`'s steps (`metrics.USE_STEPS`), `Sdlc-Landed`'s
        `gate=` kinds (`metrics.LANDED_GATES`) and `Sdlc-Lead`'s parts between `lead=` and `source=`
        (`metrics.LEAD_PARTS`), each in the constant's order."""
        use = _reference_paragraph("What each kind of heavy step used goes on lines of their own")
        steps = use.split("one line a step (", 1)[1].split(", then any other)", 1)[0]
        assert re.findall(r"`([a-z]+)`", steps) == list(metrics.USE_STEPS), steps
        landed = _reference_paragraph("says how the landing was gated, `gate=<kind>`")
        kinds = landed.split("`gate=<kind>`", 1)[1].split("a line without it", 1)[0]

### Call 10

Command:
    grep -n "READY_NAMES\|READY_SPLIT\|def _cause_shares\|def lead_view\|def _lead_text\|ready_causes" scripts/retro.py | head -30
Exit: 0
Output:
    2066:READY_NAMES = {
    2074:READY_SPLIT = ("checks", "asked", "train", "slot", "rest")
    2094:def _cause_shares(lines: list[dict], part: str, prefix: str, causes) -> dict:
    2108:def lead_view(changes: list[dict]) -> dict:
    2113:    `ready_causes`, each of `metrics.READY_CAUSES`' share of `ready_wait` over the changes whose
    2114:    line carries 308's five `wait_*` fields (`READY_SPLIT`), `gate`'s over those of them that
    2148:             and all(isinstance(lead.get(f"wait_{c}"), int) for c in READY_SPLIT)]  # fmt: skip
    2163:        "ways": ways, "shares": shares, "ready_causes": causes, "idle_causes": idle_causes,
    2168:def _lead_text(lead: dict) -> str:
    2180:        ("Ready and waiting by cause", "ready_causes", READY_NAMES),

### Call 11

Command:
    sed -n 2060,2200p scripts/retro.py
Exit: 0
Output:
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
        n = lead["unmeasured"]
        if n:
            text += f" {n} change{' has' if n == 1 else 's have'} no lead time recorded."
        return table + text


    # What ran underneath a change, as its `Sdlc-Runtime` names each (`underneath()`).
    UNDERNEATH = ("claude", "models", "plugin")

### Call 12

Command:
    grep -n "READY_WAITS\|def ready_waits\|def _run_time\|def _json_rows\|def land_sinces\|^def \|^[A-Z_]* = " scripts/run_records.py | head -80
Exit: 0
Output:
    207:STUCK_RE = re.compile(r"^- STUCK: (.+?)\s*$")
    211:UNTESTABLE_RE = re.compile(r"^\s*- UNTESTABLE:\s*(?!\s*(?i:none|n/?a)\.?\s*$)(.+?)\s*$")
    212:ROUND_RE = re.compile(r"^ROUND: ?(\d*)\s*$")
    213:LIMIT_RE = re.compile(r"^LIMIT: ?(\d*)\s*$")
    214:REVIEWERS_RE = re.compile(r"^REVIEWERS: ?(.*?)\s*$")
    217:DEPTH_RE = re.compile(r"^DEPTH: (full|light)\s*$")
    218:SINCE_RE = re.compile(r"^SINCE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    219:AFTER_RE = re.compile(r"^AFTER: ([a-z]+)\s*$")
    221:ROLE_RE = re.compile(r"^ROLE: ([a-z-]+)\s*$")
    222:AGENT_TIMEOUT = 3 * 3600
    228:PARKED = Path("runs") / "parked.md"
    231:PARKED_RE = re.compile(r"^PARKED: (gate|agent)\s*$")
    232:RESOURCE_RE = re.compile(r"^RESOURCE: (.+?)\s*$")
    233:HOLDER_RE = re.compile(r"^HOLDER: (.+?)\s*$")
    234:RETRY_RE = re.compile(r"^RETRY: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    235:DEADLINE_RE = re.compile(r"^DEADLINE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    236:ATTEMPTS_RE = re.compile(r"^ATTEMPTS: (\d+)\s*$")
    237:NOTE_RE = re.compile(r"^- NOTE: (.+?)\s*$")
    239:CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f]")
    241:HELD = Path("runs") / "held.md"

### Call 13

Command:
    grep -n "READY_WAITS\|def ready_waits\|def _run_time\|def _json_rows\|def land_sinces\|def machine_waits\|def machine_spans\|def train_spans" scripts/run_records.py; sed -n 1,64p scripts/run_records.py
Exit: 0
Output:
    records can't say is `unattributed`, never dropped or folded into a cause, and every share is in
    whole units with leftovers by largest remainder, so a run's shares sum to it exactly.
    """

    from __future__ import annotations

    import getpass
    import hashlib
    import json
    import re
    import tempfile
    import time
    from collections import Counter
    from collections.abc import Iterator
    from datetime import UTC, datetime, timedelta
    from fractions import Fraction
    from pathlib import Path

    # ---------------------------------------------------------------- the run's records
    #

### Call 14

Command:
    sed -n 318,330p scripts/run_records.py; sed -n 2290,2315p scripts/run_records.py; sed -n 2470,2510p scripts/run_records.py
Exit: 0
Output:
        `cause`; a row without both times, or out of order, is passed over."""
        out: dict[str, list[tuple[datetime, datetime]]] = {}
        for row in _json_rows(text):
            since, until = _run_time(row.get("since")), _run_time(row.get("until"))
            if since and until and since <= until and isinstance(row.get("cause"), str):
                out.setdefault(row["cause"], []).append((since, until))
        return out


    # The tasks whose run starts only on an answer (343): a blocking decision answered, a direction
    # given, a reask's yes (`factory.py`'s `TASKS`, which `test_answer_tasks_are_the_factorys` pins).
    # Core's own grouping of the factory's names, so no copy of a value `factory.py` holds.
    ANSWER_TASKS = ("decided", "direct", "reask")


    def idle_waits(show, listing, ready: datetime) -> dict:
        """What a factory change's idle time waited on, from its branch through `show` and `listing`
        (343): `decide`, one span for each `runs/costs.jsonl` row whose `task` is in `ANSWER_TASKS`,
        from the latest `ended` among the rows that started before it to its own `started` (none for a
        row with nothing before it, or a span with no length); and `gate` and `slot`, every attempt's

### Call 15

Command:
    cd plugins/factory/scripts && grep -n "def cmd_stage\|READY_WAITS\|def _utc_now\|def set_stage" factory.py *.py | head; grep -n "ready-waits" ../README.md
Exit: 0
Output:
    factory.py:4539:def _utc_now() -> str:
    factory.py:6891:def set_stage(text: str, stage: str, today: str) -> tuple[str, list[str]]:
    factory.py:6912:def cmd_stage(root: Path, ident: str, stage: str) -> int:
    factory.py:4539:def _utc_now() -> str:
    factory.py:6891:def set_stage(text: str, stage: str, today: str) -> tuple[str, list[str]]:
    factory.py:6912:def cmd_stage(root: Path, ident: str, stage: str) -> int:
    landing.py:2099:    (`run_records.READY_WAITS`, the `checks` cause close splits `ready_wait` by). Otherwise run
    landing.py:2155:    (folder / factory.run_records.READY_WAITS).parent.mkdir(parents=True, exist_ok=True)
    landing.py:2156:    with (folder / factory.run_records.READY_WAITS).open("a", encoding="utf-8", newline="\n") as f:
    1163:  runs/ready-waits.jsonl        what the change waited on once ready, precheck's rows, for

### Call 16

Command:
    cd <path-to-clone>/.claude/worktrees/518-ready-wait-has-a-cause && sed -n 6885,6950p plugins/factory/scripts/factory.py; sed -n 2145,2162p plugins/factory/scripts/landing.py; sed -n 1155,1170p plugins/factory/README.md; grep -n "What sdlc reads and writes of the factory" plugins/factory/README.md
Exit: 0
Output:
    def _note_says(folder: Path, line_re: re.Pattern) -> bool:
        """Whether `findings.md`'s note, before its first finding, holds a line `line_re` reads."""
                                    on Fable
      runs/autopilot.md             autopilot's log of what it did in the change, each line it
                                    answered as - <stamp> decided by autopilot: D<n> (<kind>): <answer>
      runs/costs.jsonl              each agent run's reported cost, duration and tokens, with its role
                                    and model, its effort (null with no flag), model_from (person for
                                    Fable on your word, else config), its task, its round (or landing
                                    round, land), and its purpose: spec, build, rework, gate-fix,
                                    mend, rerun or land
      runs/ready-waits.jsonl        what the change waited on once ready, precheck's rows, for
                                    close's split of ready_wait
      runs/machine-waits.jsonl      each wait a heavy step made for the machine's slots or memory, by
                                    cause, for close's splits and the retrospective
      runs/machine-use.jsonl        what each heavy step used once it held its slots, a row as it let
                                    them go, which close reads into its Sdlc-Use lines
      runs/ejections.jsonl          each time a landing train put the change back: when (at), its
                                    landing round (land), why (cause: gate, review, refusal or
    1667:### What sdlc reads and writes of the factory's

### Call 17

Command:
    sed -n 1667,1720p plugins/factory/README.md | grep -n "ready-waits\|READY_WAITS\|precheck" ; grep -n "def memo_call" -A15 plugins/factory/scripts/factory.py | head -25; grep -n '"stage"' tests/test_factory_loop.py | head
Exit: 0
Output:
    632:def memo_call(fn):
    633-    """`fn` run under `git_memo()` for each call (388 R1): every command function carries it,
    634-    `factory.py`'s as a decorator and each loaded module's by `_memo_commands()` as it is bound,
    635-    so a call made without `main()` asks each read once, and inside `main()`'s memo it is the
    636-    same one. `git_memo` is this module's global, read as the call starts, so a test's stand-in
    637-    reaches it. The wrapper is marked `_memo_call`, which `tests/test_git_reads.py` checks every
    638-    command function for."""
    639-
    640-    @functools.wraps(fn)
    641-    def call(*args, **kwargs):
    642-        with globals()["git_memo"]():
    643-            return fn(*args, **kwargs)
    644-
    645-    call._memo_call = True
    646-    return call
    647-
    205:    assert code == 0 and out["stage"] == "build"
    209:    assert [a.split(":")[0] for a, _ in changed] == ["stage", "updated"]
    306:@pytest.mark.parametrize("stage", ["build", "test"])
    673:    assert (rec["id"], rec["tier"], rec["stage"], rec["impact"]) == ("008", 2, "test", "minor")

### Call 18

Command:
    sed -n 1,60p tests/test_factory_loop.py; sed -n 180,240p tests/test_factory_loop.py; sed -n 1667,1700p plugins/factory/README.md
Exit: 0
Output:
      has dropped (`FACTORY_KEYS`, `_factory_drift()`, pinned to its `REMOVED_KEYS`, and its copy of
      `key_line()`, pinned).
    - **The three files core writes**, their names and readers `run_records.py`'s: the hand gate's
      line in the factory's records ledger in the git common dir (`_vouch()`, its line
      `run_records.ledger_line()`, the factory's own); the hand gate's ticket in the gate queue there
      while it waits, its cause noted (`_note_cause()`); and the hand gate's hold there while it holds
      its slots (`_take_hold()`, `_hand_slot()`, 309, 374).
    - **The gate queue's tickets and the person's urgent marks**, for the hand gate, `status` and the
      board (`gate_queue()`), and the holds of the steps holding slots and the last memory reading
      (`HOLD_NAME`, `MACHINE_READING`), for the board's strip and `status`'s `Machine` line
      (`machine_use()`, 359, 366).
    - **The `claude` version the newest per-command session ran under** (`CLAUDE_SEEN`), for
      `status`'s newer-`claude` note (425).
    - **The owed record each factory command leaves as it ends** (`runs/owed.md`) and the busy locks
      each `agent`, `gate`, `check` and `precheck` holds there for its life (`BUSY_GLOB`, tried
      read-only), for `status`'s and the board's Stalled (`stalled_of()`, `busy_held()`, 435), never
      removing one but the hand gate's own.
    - **A run's open defaults in `decisions.md`**, which, at ship's yes alone, it ticks in the
      landing's own form (`cmd_ship()`'s `--confirmed`, 254).
    - **The train's run lock**, for the board and `status` (`train_run_held()`); the train state

### Call 19

Command:
    sed -n 2575,2665p tests/test_archive.py
Exit: 0
Output:
        root = _repo(tmp_path)
        name, folder, text = _split_shipped(root, monkeypatch)
        line, _ = sdlc.closing._lead_line(root, name, folder, text, True, [])
        assert "wait_" not in line and _lead([line])["ready_wait"] == 20
        line, _ = sdlc.closing._lead_line(root, name, folder, text, False, [ASKED])
        assert "wait_" not in line and "ready_wait=" in line


    def _tasked(role: str, task: str, rnd, started: str | None, ended: str | None) -> str:
        row = json.loads(_row(role, started, ended))
        return json.dumps({**row, "task": task, "round": rnd}) + "\n"


    # 343: COSTS's run with its tasks: round 1's approver escalates, the builder's `decided` run
    # starts at 11:10, so 11:05 to 11:10 waits on the decision; idle is 10:20 to 10:30 and that.
    IDLE_COSTS = "".join(
        [
            _tasked("builder", "build", 1, "10:00", "10:20"),
            _tasked("code", "review", 1, "10:30", "10:50"),
            _tasked("test", "review", 1, "10:40", "11:00"),

### Call 20

Command:
    grep -n "def _lead_shipped\|^class _Frozen\|^def _repo\|^def _measure\|^def _lead\b\|^def _lead(\|^FACTORY_FILES\|^COSTS\|^LAND_TIMES" tests/test_archive.py
Exit: 0
Output:
    58:def _repo(tmp_path: Path, github: bool = True, trunk: str = "main") -> Path:
    776:FACTORY_FILES = {
    2460:class _Frozen(datetime):
    2478:COSTS = "".join([
    2485:LAND_TIMES = (
    2502:def _lead_shipped(root: Path, monkeypatch, opened: str | None, files: dict | None = None) -> str:
    2521:def _lead(lines: list[str]) -> dict | None:
    2527:def _measure(root: Path, name: str) -> tuple[dict, list[str]]:
    3134:class _Frozen17(datetime):

### Call 21

Command:
    sed -n 2455,2540p tests/test_archive.py; sed -n 58,100p tests/test_archive.py; grep -n "Close 0\|CLOSE_PREFIX\|\"Close \|f\"Close" tests/test_archive.py | head -10
Exit: 0
Output:
        """A change opened in its own worktree; its folder there."""
        assert sdlc.cmd_new(root, slug, 1, f"The {slug}", worktree=True) == 0
        folder = next((root / ".claude" / "worktrees").glob(f"*-{slug}/.sdlc/work/*-{slug}"))
        intents.write(folder / "intent.md")
        return folder


    def _ship_all(root: Path, ident: str) -> int:
        """`sdlc.cmd_ship()` with every untracked file outside the change's folder named by `--add`
        (246), and a factory run's open defaults confirmed as ship's yes confirms them (254): these
        tests are about close, and each such file is the change's own."""
        folder = sdlc._one_change(root, ident)
        tree = Path(sdlc._git(folder, "rev-parse", "--show-toplevel"))
        confirmed = [d["id"] for d in sdlc.run_records.open_ledger(folder)["assumed"]]
        return sdlc.cmd_ship(root, ident, add=sdlc._own_untracked(tree, folder)[1], confirmed=confirmed)
    313:    assert closes == [f"Close {name}"], "one Close commit, so one set of trailers"
    946:    """Close archives the change, then its Close commit fails to a hook; the hook, to remove."""
    1096:    assert message.startswith("Close ") and "Sdlc-Origin: host" in message
    1179:    """Close files what `entries.md` holds into the register: a bug there with no `Severity:` is
    1468:    for subject in ("Close 003-old", "Drop 012-gone", "Close 9-not-a-change"):

### Call 22

Command:
    grep -n "ready_waits\|land_sinces" tests/test_modules.py tests/*.py | head -20
Exit: 0
Output:
    tests/test_modules.py:1786:    "_terms", "placeholders", "timed_rows", "land_sinces", "autonomy_counts", "spend_rows",
    tests/test_modules.py:1828:    "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans", "PRECHECK_BY", "landing_accepts",
    tests/test_modules.py:1857:    "_land_sinces",
    tests/test_archive.py:3058:    """162 R9: the readers close calls, `run_records.timed_rows()` and `land_sinces()`, are
    tests/test_archive.py:3080:    assert sdlc.run_records.land_sinces(times) == [at("12:00:00")]
    tests/test_metrics.py:2018:def test_without_a_landing_ready_waits_until_close() -> None:
    tests/test_modules.py:1786:    "_terms", "placeholders", "timed_rows", "land_sinces", "autonomy_counts", "spend_rows",
    tests/test_modules.py:1828:    "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans", "PRECHECK_BY", "landing_accepts",
    tests/test_modules.py:1857:    "_land_sinces",

### Call 23

Command:
    sed -n 1770,1880p tests/test_modules.py; sed -n 3050,3090p tests/test_archive.py
Exit: 0
Output:
        factory.record_cost(folder, "s-2", "builder", "m", {"duration_ms": 5})
        at = lambda t: datetime.fromisoformat(f"2026-10-01T{t}+00:00")  # noqa: E731
        costs = (folder / factory.run_records.COSTS).read_text(encoding="utf-8")
        assert sdlc.run_records.timed_rows(costs) == [(at("11:30:00"), at("11:40:00"), "approver")]
        clock = iter(["2026-10-01T12:00:00Z", "2026-10-01T12:05:00Z"])
        monkeypatch.setattr(factory, "_utc_now", lambda: next(clock))
        factory._record_land(root, folder, "checks")
        factory._record_land(root, folder, "ship")
        times = (folder / factory.run_records.LAND_TIMES).read_text(encoding="utf-8")
        assert sdlc.run_records.land_sinces(times) == [at("12:00:00")]


    # ---------------------------------------------------------------- close's output, pinned (172)

    CLOSE_OUTPUT = ROOT / "tests" / "fixtures" / "close-output.json"


    def _normal(text: str, tmp_path: Path) -> str:
        """`text` with what differs run to run replaced: temp paths, shas, the plugin's version, which
        every release moves, the clock's numbers in `Sdlc-Totals` and `Sdlc-Lead`, and the machine

### Call 24

Command:
    grep -n "run_records" tests/test_metrics.py | head -5; grep -n "^def _sdlc_module\|^import\|^from\|^metrics\|^ROOT" tests/test_metrics.py | head; grep -n "READY_NAMES\|def test_ready_causes\|ready_causes" tests/test_retro.py | head; grep -n "splits \`ready_wait\` by what it waited on" docs/REFERENCE.md
Exit: 0
Output:
    8:from __future__ import annotations
    10:import hashlib
    11:import importlib.util
    12:import json
    13:import re
    14:import subprocess
    15:from datetime import UTC, datetime, timedelta
    16:from pathlib import Path
    18:import pytest
    20:ROOT = Path(__file__).resolve().parents[1]
    3118:        "measured": 0, "unmeasured": 2, "groups": [], "shares": {}, "ready_causes": {},
    3125:def test_ready_causes_share_only_changes_with_the_split() -> None:
    3139:    assert lead["ready_causes"] == {
    3148:    assert _views(plain)["lead"]["ready_causes"] == {}
    3157:def test_ready_causes_read_an_older_split_as_it_was() -> None:
    3171:    assert lead["ready_causes"] == {
    3176:    older = _views(changes[:1] + changes[2:])["lead"]["ready_causes"]
    7401:    assert lead["ready_causes"]["pool"] == {"share": 0.5, "changes": 1}
    7402:    assert lead["ready_causes"]["checks"] == {"share": 0.2, "changes": 2}
    7405:    assert sdlc.retro.READY_NAMES["pool"] == sdlc.retro.IDLE_NAMES["pool"] == "the machine's slots"

### Call 25

Command:
    sed -n 3090,3210p tests/test_retro.py; sed -n 7380,7410p tests/test_retro.py; grep -n "ready_wait. by what it waited on\|by what it waited on" docs/REFERENCE.md
Exit: 0
Output:
        new = {"lead": 100, "idle": 20, "idle_decide": 2, "idle_asked": 2, "idle_pool": 6,
               "idle_memory": 4, "idle_gate": 2, "idle_slot": 0, "idle_rest": 4, "ready_wait": 10,
               "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_pool": 5, "wait_memory": 0,
               "wait_gate": 0, "wait_slot": 0, "wait_rest": 5}  # fmt: skip
        changes = [_led("001-a", 2, "factory", old), _led("002-b", 2, "factory", new)]
        lead = _views(changes)["lead"]
        assert lead["idle_causes"]["decide"] == {"share": 0.24, "changes": 2}
        assert lead["idle_causes"]["pool"] == {"share": 0.3, "changes": 1}
        assert lead["idle_causes"]["memory"] == {"share": 0.2, "changes": 1}
        assert lead["ready_causes"]["pool"] == {"share": 0.5, "changes": 1}
        assert lead["ready_causes"]["checks"] == {"share": 0.2, "changes": 2}
        alone = _views(changes[:1])["lead"]
        assert "pool" not in alone["idle_causes"] and alone["idle_causes"]["decide"]["changes"] == 1
        assert sdlc.retro.READY_NAMES["pool"] == sdlc.retro.IDLE_NAMES["pool"] == "the machine's slots"
        assert sdlc.retro.READY_NAMES["memory"] == sdlc.retro.IDLE_NAMES["memory"] == "memory"
        template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
        text = sdlc.retro.render_report(template, {"process": _views(changes)})
        assert "the machine's slots 30% (of 1), memory 20% (of 1)" in text, text

    2717:`ready_wait` by what it waited on, as fields right after it: `wait_checks` (its acceptance

### Call 26

Command:
    sed -n 2705,2745p docs/REFERENCE.md
Exit: 0
Output:
    them, since its rest would hide your time; a `Close` commit without them is unsplit, never a wait
    of 0. The retrospective gives each cause's share of `ready_wait` over the changes whose line
    carries the fields every split has had, `wait_checks`, `wait_asked`, `wait_train`, `wait_slot` and
    `wait_rest` (`process.lead.ready_causes`); `wait_gate` came
    later, and `wait_pool` and `wait_memory` later still, so each of their shares is taken only over
    the lines that carry it, with its own count.

    When the factory change's times come from its run files (`source=runs`) and it has events, close
    splits `idle` the same way, as fields right after `idle=`: `idle_decide` (a run that starts
    only on an answer, a `decided`, `direct` or `reask` run, waiting from the end of the latest run
    before it to its own start: a blocking decision, a direction or a reask, yours or autopilot's),
    `idle_asked` (a question naming the change, while it waited for your answer), `idle_pool` and
    `idle_memory` (a step waiting for the machine's slots, or for cores when admitted by measured fit,
    or for memory, from the branch's
    `runs/machine-waits.jsonl`), `idle_gate` (the round gates running, the `Seconds:` lines of
    `build/round-<N>.gate.md` for the rounds up to the one that made it ready), `idle_slot` (their
    `Waited:` lines, for a change whose branch has no `runs/machine-waits.jsonl`: with it, those waits
    are the rows', so none counts twice) and `idle_rest`, the minutes the others leave, so they add up
    to `idle`. The rest is time between steps, a park, and nights:
    nothing is guessed from the clock. A change built by hand, one with no events, or one timed from

### Call 27

Command:
    grep -n "^def _t\b\|^def _t(" -A3 tests/test_metrics.py; sed -n 2516,2520p tests/test_metrics.py
Exit: 0
Output:
    2001:def _t(minutes: float) -> datetime:
    2002-    return T0 + timedelta(minutes=minutes)
    2003-
    2004-
        assert "wait_pool=0 wait_memory=0" in plain, plain


    def _branch_of(files: dict):
        def show(rel: str) -> str | None:

### Call 28

Command:
    grep -n '"rest")  # fmt: skip\|dict.fromkeys(metrics.READY_CAUSES, 0)\|read\[f"wait_{c}"\] for c in metrics.READY_CAUSES' tests/test_metrics.py
Exit: 0
Output:
    2086:                                    "rest")  # fmt: skip
    2113:    assert metrics.ready_split(_t(0), _t(0), {}, 60, 60) == dict.fromkeys(metrics.READY_CAUSES, 0)
    2476:                                    "rest")  # fmt: skip
    2512:    assert sum(read[f"wait_{c}"] for c in metrics.READY_CAUSES) == read["ready_wait"]
    2538:                                    "depends", "handed", "rest")  # fmt: skip
    2582:    assert metrics.ready_split(_t(0), _t(0), LATE, 60, 60) == dict.fromkeys(metrics.READY_CAUSES, 0)
    2599:    assert sum(read[f"wait_{c}"] for c in metrics.READY_CAUSES) == read["ready_wait"] == 100

### Call 29

Command:
    sed -n 2084,2087p tests/test_metrics.py; sed -n 2474,2477p tests/test_metrics.py
Exit: 0
Output:
        got = metrics.ready_split(_t(0), _t(100), timed, 80 * 60, 20 * 60)
        assert metrics.READY_CAUSES == ("checks", "asked", "train", "pool", "memory", "gate", "slot",
                                        "rest")  # fmt: skip
        assert got == {"checks": 1200, "asked": 600, "train": 1200, "pool": 0, "memory": 0,
        `wait_memory`, `idle_pool` and `idle_memory` in that order."""
        assert metrics.READY_CAUSES == ("checks", "asked", "train", "pool", "memory", "gate", "slot",
                                        "rest")  # fmt: skip
        assert metrics.IDLE_CAUSES == ("decide", "asked", "pool", "memory", "gate", "slot", "rest")

### Call 30

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "late_cause or late_causes or ready_split_parts or machine_waits_split or causes_still_add_up" -p no:randomly 2>&1 | tail -15
Exit: 0
Output:
            assert re.findall(r"wait_([a-z]+)=", line) == list(metrics.READY_CAUSES), line
            read, was = metrics.parse_trailers(line)["lead"], metrics.parse_trailers(plain)["lead"]
            assert all(read[k] == v for k, v in was.items() if k != "wait_rest"), (line, plain)
    >       assert (read["wait_depends"], read["wait_handed"], read["wait_rest"]) == (20, 20, 7), line
                    ^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'wait_depends'

    tests/test_metrics.py:2600: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait - Asse...
    FAILED tests/test_metrics.py::test_machine_waits_split_ready_wait_and_idle - ...
    FAILED tests/test_metrics.py::test_late_causes_take_only_from_the_rest - Asse...
    FAILED tests/test_metrics.py::test_a_late_cause_not_given_is_left_out - KeyEr...
    FAILED tests/test_metrics.py::test_the_trailer_adds_the_late_causes_before_the_rest
    5 failed, 1 passed, 269 deselected in 0.48s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "late_cause or late_causes or ready_split_parts or machine_waits_split or causes_still_add_up or lead_trailer_writes" 2>&1 | tail -15
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 267 deselected in 0.08s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_late_causes_take_only_from_the_rest 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: {'checks': 1200.0, 'asked': 600.0, 'train': 600.0, 'pool': 600.0, ...}
    E       assert {'checks': 12...': 600.0, ...} == {'checks': 12...ol': 600, ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Differing items:

### Call 33

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_late_causes_take_only_from_the_rest 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E           AssertionError: {'depends': [(datetime.datetime(2026, 10, 1, 9, 0, tzinfo=datetime.timezone.utc), datetime.datetime(2026, 10, 1, 10, 4...26, 10, 1, 9, 0, tzinfo=datetime.timezone.utc), datetime.datetime(2026, 10, 1, 10, 40, tzin
    E           assert {'checks': 12...': 600.0, ...} == {'checks': 12...': 600.0, ...}
    E
    E             Omitting 5 identical items, use -vv to show
    E             Differing items:

### Call 34

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_a_late_cause_not_given_is_left_out 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'checks': 1200.0, 'asked': 600.0, 'train': 600.0, 'pool': 600.0, ...}
    E       assert ('depends' not in {'checks': 1200.0, 'asked': 600.0, 'train': 600.0, 'pool': 600.0, ...})
    1 failed in 0.11s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_the_trailer_adds_the_late_causes_before_the_rest 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: Sdlc-Lead: lead=150 ready_wait=100 wait_checks=20 wait_asked=10 wait_train=10 wait_pool=10 wait_memory=0 wait_depends=20 wait_handed=20 wait_gate=1 wait_slot=2 wait_rest=7 source=runs
    E       assert ['checks', 'a...depends', ...] == ['checks', 'a..., 'gate', ...]
    E
    E         At index 5 diff: 'depends' != 'gate'

### Call 36

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "late_cause or late_causes or ready_split_parts or machine_waits_split or causes_still_add_up or lead_trailer_writes or trailer_adds_the_late" 2>&1 | tail -3
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 267 deselected in 0.08s

### Call 37

Command:
    sed -n 18,60p tests/test_metrics.py | grep -n "sdlc\|run_records\|spec_from" ; sed -n 2530,2545p tests/test_metrics.py; sed -n 2015,2035p tests/test_metrics.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_without_a_landing_ready_waits_until_close() -> None:
        got = metrics.lead_time(_t(0), _t(60), _t(5), _t(20), None, [(_t(5), _t(15))])
        assert got == {"lead": 3600, "queued": 300, "agents": 600, "idle": 300, "ready_wait": 2400}


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "marks, kept",
        [
            ((None, _t(20), None), {"lead", "ready_wait"}),  # no first: no queued, agents or idle
            ((_t(5), None, _t(50)), {"lead", "landing"}),  # no ready
            ((_t(30), _t(20), None), {"lead"}),  # ready before first
            ((_t(5), _t(20), _t(70)), {"lead"}),  # landing after closed
            ((_t(5), _t(70), None), {"lead"}),  # ready after closed
            ((_t(5), _t(40), _t(30)), {"lead"}),  # landing before ready
        ],
    )
    def test_lead_time_leaves_out_what_it_cant_know(marks, kept) -> None:

### Call 38

Command:
    grep -n "run_records_twice\|run_records_use" -B3 -A8 tests/test_metrics.py | head -40; grep -n "^sdlc\b\|^sdlc =\|_sdlc_module" tests/test_metrics.py | head -5
Exit: 0
Output:
    2632-            "task": "approve",
    2633-            "round": 1,
    --
    2664-# ---------------------------------------------------------------- 360: what each step used
    2665-
    2666-_records_spec = importlib.util.spec_from_file_location(
    2667:    "run_records_use", ROOT / "scripts" / "run_records.py"
    2668-)
    2669-records = importlib.util.module_from_spec(_records_spec)
    2670-_records_spec.loader.exec_module(records)
    2671-
    2672-
    2673-def _use(step: str, since: str, until: str, **fields) -> str:
    2674-    return json.dumps({"step": step, "kind": fields.pop("kind", step), "level": "normal",
    2675-                       "since": f"2026-12-13T{since}Z", "until": f"2026-12-13T{until}Z",
    2765:    sdlc = _sdlc_module("sdlc_use_order")
    2780:def _sdlc_module(name: str):
    2832:    sdlc = _sdlc_module("sdlc_use_close")
    2900:    retro = _sdlc_module("sdlc_split_fields").retro
    3085:    sdlc = _sdlc_module("sdlc_outside_counts")

### Call 39

Command:
    grep -n "^def _run\b\|^def _run(" -A8 tests/factory_helpers.py
Exit: 0
Output:
    132:def _run(capsys, fn, *args) -> tuple[int, dict]:
    133-    code = fn(*args)
    134-    return code, json.loads(capsys.readouterr().out)
    135-
    136-
    137-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    138-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    139-    folder.mkdir(parents=True, exist_ok=True)
    140-    body = "".join(f"- CHANGE: {c}\n" for c in changes)

### Call 40

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_handback_marks_its_time tests/test_metrics.py::test_handbacks_read_only_their_rows 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    E       assert b'{"cause": "...09:05:00Z"}\n' == b'{"cause": "...11:00:00Z"}\n'
    E
    E         Use -v to get more diff
    E       AttributeError: module 'run_records_use' has no attribute 'HANDBACK'
    2 failed in 1.43s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_handback_marks_its_time tests/test_metrics.py::test_handbacks_read_only_their_rows tests/test_factory_loop.py::test_stage_edits_only_the_two_lines 2>&1 | tail -3
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.32s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_handback_marks_its_time 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       assert b'{"cause": "...09:05:00Z"}\n' == b'{"cause": "...11:00:00Z"}\n'
    E
    E         Use -v to get more diff

### Call 43

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_handbacks_read_only_their_rows 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       assert [datetime.dat...timezone.utc)] == [datetime.dat...timezone.utc)]
    E
    E         At index 1 diff: datetime.datetime(2026, 12, 21, 10, 7, tzinfo=datetime.timezone.utc) != datetime.datetime(2026, 12, 21, 11, 0, tzinfo=datetime.timezone.utc)

### Call 44

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_handback_marks_its_time tests/test_metrics.py::test_handbacks_read_only_their_rows tests/test_modules.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 77%]
    .........................................                                [100%]
    185 passed in 26.58s

### Call 45

Command:
    grep -n "^def depends_on" -A12 scripts/sdlc.py; grep -n "^def load_config" -A3 scripts/sdlc.py; grep -n "depends_on" templates/intent.md
Exit: 0
Output:
    1827:def depends_on(text: str) -> list[str]:
    1828-    """The ids on an intent's `depends_on:` line: `[003, 012]`, `003`, or a block list."""
    1829-    return frontmatter_list(text, "depends_on") or []
    1830-
    1831-
    1832-def reworks(text: str) -> list[str]:
    1833-    """The ids on an intent's `reworks:` line, the earlier changes it fixes, read as
    1834-    `depends_on:` is."""
    1835-    return frontmatter_list(text, "reworks") or []
    1836-
    1837-
    1838-def open_questions(body: str) -> int:
    1839-    """Bullets under `## Open questions` that aren't struck through. Closing a question means
    606:def load_config(root: Path) -> tuple[dict, list[str], bool]:
    607-    """The host's settings over the defaults, the warnings, and whether the file parsed.
    608-
    609-    An unknown key is a warning rather than ignored: `buld = ...` would otherwise leave a host
    10:depends_on:

### Call 46

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "handed_back_wait or dependency_wait or cannot_be_read or splits_a_factory_changes_ready_wait" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: assert {'wait_checks...pool': 0, ...} == {'wait_checks...gate': 1, ...}
    E
    E         Omitting 8 identical items, use -vv to show
    E         Right contains 1 more item:
    E         {'wait_depends': 0}
    E         Use -v to get more diff
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-3735/test_close_times_a_handed_back0/0/repo'
    E       TypeError: _lead_line() takes from 6 to 7 positional arguments but 8 were given
            without them, and says why in close's errors, never `lead=failed`."""
    E       AssertionError: []
    E       assert [] == ['lead: Value...adable marks']
    E

### Call 47

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_close_times_a_handed_back_wait 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E           AssertionError: ('{"mark": "handback", "at": "2026-10-01T11:56:00Z"}
    E             ', 'Sdlc-Lead: lead=240 queued=60 agents=85 idle=15 idle_decide=...ecks=5 wait_asked=2 wait_train=3 wait_pool=0 wait_memory=0 wait_gate=1 wait_slot=4 wait_rest=5 landing=60 source=runs')
    E           assert {'wait_checks...pool': 0, ...} == {'wait_checks...pool': 0, ...}
    E
    E             Omitting 7 identical items, use -vv to show
    E             Differing items:

### Call 48

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "handed_back_wait or dependency_wait or cannot_be_read or splits_a_factory_changes_ready_wait or no_split_without or idle_split or lead" 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    11 passed, 188 deselected in 9.82s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_close_times_a_handed_back_wait 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: ('{"mark": "handback", "at": "2026-10-01T11:30:00Z"}
    E             {"mark": "handback", "at": "2026-10-01T11:56:00Z"}
    E             {"mark": "ha...n=3 wait_pool=0 wait_memory=0 wait_gate=1 wait_slot=4 wait_depends=0 wait_handed=5 wait_rest=0 landing=60 source=runs')
    E           assert {'wait_checks...pool': 0, ...} == {'wait_checks...pool': 0, ...}

### Call 50

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_close_times_a_dependency_wait 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: Sdlc-Lead: lead=240 queued=60 agents=85 idle=15 idle_decide=0 idle_asked=0 idle_pool=0 idle_memory=0 idle_gate=0 idle_slot=0 idle_rest=15 ready_wait=20 wait_checks=5 wait_asked=2 wait_train=3 wait_pool=0 wait_memory=
    E       assert {'wait_checks...pool': 0, ...} == {'wait_checks...pool': 0, ...}
    E
    E         Omitting 8 identical items, use -vv to show

### Call 51

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_a_late_cause_that_cannot_be_read_is_left_out 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
            without them, and says why in close's errors, never `lead=failed`."""
    E       AssertionError: None
    E       assert ('lead=failed' is None)
    1 failed in 0.95s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_archive.py -n 4 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_close_splits_a_factory_changes_idle - Asse...
    FAILED tests/test_archive.py::test_a_factory_change_from_before_the_times_reads_its_sessions
    2 failed, 197 passed in 40.75s

### Call 53

Command:
    echo $SDLC_CPUS; uv run --group dev pytest -q tests/test_archive.py::test_close_splits_a_factory_changes_idle tests/test_archive.py::test_a_factory_change_from_before_the_times_reads_its_sessions 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 75
Output:
    518-ready-wait-has-a-cause: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 54

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_close_splits_a_factory_changes_idle tests/test_archive.py::test_a_factory_change_from_before_the_times_reads_its_sessions 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    E       AssertionError: assert {'lead': 240,...dle': 15, ...} == {'lead': 240,...dle': 15, ...}
    E
    E         Omitting 15 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'wait_depends': 0}
    E         Use -v to get more diff
    E       AssertionError: assert {'wait_checks...pool': 0, ...} == {'wait_checks...gate': 0, ...}
    E
    E         Omitting 8 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'wait_depends': 0}
    E         Use -v to get more diff

### Call 55

Command:
    grep -n '"wait_rest": 18, "wait_pool": 0, "wait_memory": 0, "source": "runs",\|"wait_rest": 165, "wait_pool": 0, "wait_memory": 0,' tests/test_archive.py
Exit: 0
Output:
    2813:        "wait_rest": 18, "wait_pool": 0, "wait_memory": 0, "source": "runs",
    2955:        "wait_rest": 165, "wait_pool": 0, "wait_memory": 0,

### Call 56

Command:
    sed -n 2808,2816p tests/test_archive.py; sed -n 2950,2958p tests/test_archive.py
Exit: 0
Output:
        }  # fmt: skip
        assert sum(_idle_fields(lead).values()) == lead["idle"]
        assert {k: v for k, v in lead.items() if not k.startswith("idle_")} == {
            "lead": 240, "queued": 60, "agents": 85, "idle": 15, "ready_wait": 20, "landing": 60,
            "wait_checks": 0, "wait_asked": 2, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
            "wait_rest": 18, "wait_pool": 0, "wait_memory": 0, "source": "runs",
        }  # fmt: skip
        assert line.index("idle=") < line.index("idle_decide=") < line.index("ready_wait=")

            "source": "transcripts",
        }  # fmt: skip
        # 308 R3: with events and a ready mark, the wait is split too, all of it the rest here.
        assert {k: v for k, v in lead.items() if k.startswith("wait_")} == {
            "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
            "wait_rest": 165, "wait_pool": 0, "wait_memory": 0,
        }  # fmt: skip

### Call 57

Command:
    grep -rln "wait_rest\|wait_slot" tests/ evals/ 2>/dev/null; grep -c "wait_" tests/fixtures/close-output.json
Exit: 0
Output:
    tests/test_metrics.py
    tests/test_retro.py
    tests/test_archive.py
    0

### Call 58

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_the_late_causes_share_over_their_own_lines 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E   KeyError: 'depends'
    1 failed in 0.91s

### Call 59

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "ready_causes or late_causes or machine_fields or lead" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    10 passed, 401 deselected in 1.72s

### Call 60

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_the_late_causes_share_over_their_own_lines 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: # Retrospective report
    E
    E         > How the process ran from 2026-10-01 to 2026-10-24, from the numbers `/sdlc:close` recorded on each

### Call 61

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_the_late_causes_share_over_their_own_lines 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.19s

### Call 62

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause tests/test_metrics.py::test_every_lead_cause_field_is_documented 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: A factory change whose close has its ready mark and its transcripts' events also splits `ready_wait` by what it waited on, as fields right after it: `wait_checks` (its acceptance checks, run by the build's `precheck`
    E       assert {'asked', 'ch..., 'rest', ...} == {'asked', 'ch...'memory', ...}
    E
    E         Extra items in the right set:
    E         'depends'
    E         'handed'

### Call 63

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause tests/test_metrics.py::test_every_lead_cause_field_is_documented 2>&1 | tail -2
Exit: 75
Output:
    518-ready-wait-has-a-cause: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 64

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause tests/test_metrics.py::test_every_lead_cause_field_is_documented 2>&1 | tail -2
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.11s

### Call 65

Command:
    git grep -n "factory.py stage\|\`stage <NNN>\|stage <NNN> test\|\`stage\` *|" -- plugins/factory/README.md docs README.md plugins/factory/skills | head -20
Exit: 0
Output:
    docs/REFERENCE.md:2726:commit, which was dropped), `wait_handed` (handed back, `factory.py stage <NNN> test`, and no
    plugins/factory/README.md:754:| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in | the next step taken: the loop names it until it runs |
    plugins/factory/README.md:1165:                                stage <NNN> test hands it back, for close's split of ready_wait
    plugins/factory/skills/build/SKILL.md:23:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage *)'
    plugins/factory/skills/build/SKILL.md:434:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> design && \
    plugins/factory/skills/build/SKILL.md:435:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> build
    plugins/factory/skills/build/SKILL.md:642:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
    plugins/factory/skills/build/SKILL.md:698:what the run cost: the `cost` that `stage <NNN> test` printed, its `usd` total and the split
    plugins/factory/skills/build/hold.md:41:yes without a spec draft: `stage <NNN> build`, then the run. **With `released.starts` false and
    plugins/factory/skills/build/hold.md:54:draft, run `write-spec` and `stage <NNN> design`, as `SKILL.md`'s Step 3 says, and never `stage
    plugins/factory/skills/spec/SKILL.md:15:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage *)'
    plugins/factory/skills/spec/SKILL.md:139:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> design

### Call 66

Command:
    git grep -n "set the intent's stage" ; git grep -n "ready-waits" -- docs README.md plugins/factory/README.md scripts/*.py plugins/factory/scripts/*.py | grep -v "^scripts/run_records.py:3[0-9][0-9]"
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6936:    "set the intent's stage: line, in place",
    docs/REFERENCE.md:2718:checks, run by the build's `precheck` before it was handed back, from its `runs/ready-waits.jsonl`),
    docs/REFERENCE.md:2727:landing started, from the latest handback row in its `runs/ready-waits.jsonl` before the landing;
    plugins/factory/README.md:1163:  runs/ready-waits.jsonl        what the change waited on once ready, precheck's rows, and a
    plugins/factory/README.md:1678:- **The files a run leaves in a change's folder**, among them `runs/ready-waits.jsonl`'s
    plugins/factory/scripts/landing.py:2098:    (355), adding the run's `since` and `until` to `runs/ready-waits.jsonl`
    scripts/metrics.py:160:handback row in its `runs/ready-waits.jsonl`, `factory.py stage <NNN> test`, with no landing
    scripts/run_records.py:2493:    """`runs/ready-waits.jsonl`'s rows (`READY_WAITS`, `precheck`'s) as `since` to `until` by
    scripts/run_records.py:2504:    """When each handback row in `runs/ready-waits.jsonl`'s `text` says the change was handed

### Call 67

Command:
    uv run --quiet --script scripts/sdlc.py accept 518
Exit: 0
Output:
    {
      "change": "518-ready-wait-has-a-cause",
      "checks": [
        {
          "name": "The handback mark is documented",
          "command": "grep -qF '`wait_depends`' scripts/metrics.py && grep -qF '`wait_handed`' scripts/metrics.py && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'rows, and a handback row, {\"mark\": \"handback\"' && tr -s '[:sp
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "aab61523a9867ee139726d9a36cf616879f76683",
      "problems": [],
      "warnings": []
    }

### Call 68

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 1
Output:
    E501 Line too long (101 > 100)
       --> scripts/closing.py:523:101
        |
    521 |     when only its idle split failed (343 R6), which drops the `idle_*` fields alone; or the line
    522 |     without `wait_depends` and `wait_handed` when only reading those failed (518 R8), which adds
    523 |     no coverage word. `trunk` is the base branch whose `Close` commits `depends` reads. Never raises:
        |                                                                                                     ^
    524 |     what made it fail is added to `errors`, as `lead: <type>: <message>`, so a programming error
    525 |     is seen in close's report rather than hidden behind `lead=failed`. That message is the
        |

    Found 1 error.

### Call 69

Command:
    sed -n 518,532p scripts/closing.py
Exit: 0
Output:
    ) -> tuple[str | None, str | None]:
        """The `Sdlc-Lead` line for a landing change, or None and the word `Sdlc-Coverage` gains
        instead (`lead=none`, `lead=bad-opened`, `lead=failed`), or the line and `idle_split=failed`
        when only its idle split failed (343 R6), which drops the `idle_*` fields alone; or the line
        without `wait_depends` and `wait_handed` when only reading those failed (518 R8), which adds
        no coverage word. `trunk` is the base branch whose `Close` commits `depends` reads. Never
        raises: what made it fail is added to `errors`, as `lead: <type>: <message>`, so a programming
        error
        is seen in close's report rather than hidden behind `lead=failed`. That message is the
        exception's raw text, for
        the person running close: it must never become a trailer, which holds numbers and names
        only."""
        if sdlc.frontmatter_list(text, "opened") is None:
            return None, "lead=none"
        opened = sdlc.opened_at(text)

### Call 70

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_metrics.py:2630:12
         |
    2629 |     assert records.handbacks(checks) == records.handbacks("") == []
         -     assert records.ready_waits(checks + marks) == records.ready_waits(checks) == {
         -         "checks": [(at(10, 0), at(10, 5))]
         -     }
    2630 +     assert (
    2631 +         records.ready_waits(checks + marks)
    2632 +         == records.ready_waits(checks)
    2633 +         == {"checks": [(at(10, 0), at(10, 5))]}
    2634 +     )
    2635 |
         |

    1 file would be reformatted, 253 files already formatted

### Call 71

Command:
    uv run --group dev ruff format tests/test_metrics.py && uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    1 file reformatted
    254 files already formatted
    [This command modified 1 file you've previously read: tests/test_metrics.py. Call Read before editing.]

### Call 72

Command:
    git grep -n "wait_slot\|wait_rest\|ready_causes\|wait_memory" -- docs README.md plugins/factory/README.md templates guide defaults .sdlc/PRODUCT.md AGENTS.md | grep -v "^docs/REFERENCE.md:27[12]"
Exit: 0
Output:
    docs/REFERENCE.md:2736:had, `wait_checks`, `wait_asked`, `wait_train`, `wait_slot` and `wait_rest`
    docs/REFERENCE.md:2737:(`process.lead.ready_causes`); `wait_gate` came later, `wait_pool` and `wait_memory` later still,
    plugins/factory/README.md:542:  wait that ran out). Close reads the rows into `Sdlc-Lead`'s `wait_pool`, `wait_memory`,

### Call 73

Command:
    sed -n 536,548p plugins/factory/README.md; git grep -n "Ready and waiting\|ready and waiting by cause\|what it waited on" -- docs README.md plugins/factory/README.md templates | head
Exit: 0
Output:
      `depends_on:` alone). Only the
      factory removes a dead hold. A step that waited (a gate, a `check`, a `precheck`, an `accept`,
      an agent session or, per command, an agent's command, a UI review's screenshots), in a change
      whose folder has `runs/`, adds a row to the change's `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
      slots or, admitted by measured fit, for cores (`pool`, the two together) and for memory
      (`memory`), and whether it took its slots (`took`, `false` for a
      wait that ran out). Close reads the rows into `Sdlc-Lead`'s `wait_pool`, `wait_memory`,
      `idle_pool` and `idle_memory`, and the retrospective reports them by step and by cause. None of
      this changes when a step starts: a record that can't be written is left unwritten.
      Every step with a change folder, whether it waited or not, also adds a row to the change's
      `runs/machine-use.jsonl` as it lets its slots go, failed or timed out included: what it used, its children's CPU seconds and
      their peak memory over its wall time, from the operating system's own accounting
      (`getrusage(RUSAGE_CHILDREN)`), beside the share it was given (`SDLC_CPUS`), the weight it took
    docs/FEATURES.md:208:- **`Sdlc-Lead`**: lead time from opened to close, and where it went, a factory change's ready-and-waiting split by what it waited on. Specified: `scripts/metrics.py`. Depends on: `change`.
    docs/REFERENCE.md:2717:`ready_wait` by what it waited on, as fields right after it: `wait_checks` (its acceptance

### Call 74

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 518
Exit: 1
Output:
            functions = _functions(_tree(CLOSING_PY))
            close = functions["cmd_close"]
            nested = [n.name for n in ast.walk(close) if n is not close and isinstance(n, ast.FunctionDef)]
            assert not nested, f"cmd_close defines {nested}: make each a top-level step"
            body = close.body[1:] if ast.get_docstring(close) else close.body
            lines = body[-1].end_lineno - body[0].lineno + 1
            assert lines <= 40, f"cmd_close's body is {lines} lines, over 40"
            long = {
                name: node.end_lineno - node.lineno + 1
                for name, node in functions.items()
                if node.end_lineno - node.lineno + 1 > 100
            }
    >       assert not long, f"over 100 lines: {long}"
    E       AssertionError: over 100 lines: {'measure_change': 101}
    E       assert not {'measure_change': 101}

    tests/test_modules.py:617: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_close_is_a_sequence_of_named_steps - Asser...
    1 failed, 7615 passed, 69 skipped in 437.26s (0:07:17)

### Call 75

Command:
    grep -n "measure_change(" scripts/*.py plugins/factory/scripts/*.py | grep -v "def measure_change"
Exit: 0
Output:
    scripts/closing.py:1595:        summary, lines = measure_change(c.main, c.branch, c.cfg)

### Call 76

Command:
    grep -n "cfg=\|\.cfg = \|cfg: dict" scripts/closing.py | head; grep -n "_close_times(main, cfg" scripts/closing.py
Exit: 0
Output:
    695:def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]:
    1102:def _cleanup_plan(cfg: dict | None, fallback: dict, number: str) -> dict | None:
    1147:def _deploy_plan(cfg: dict | None, fallback: dict, number: str) -> dict | None:
    1205:        cfg: dict,
    1209:        self.main, self.report, self.check_only, self.cfg = main, report, check_only, cfg
    1941:def _push_plan(home: Path, cfg: dict, point: str) -> dict:
    785:        closes = _close_times(main, cfg["git"]["base"])

### Call 77

Command:
    sed -n 780,792p scripts/closing.py | head -3; grep -n 'errors: list\[str\] = \[\]' -A4 scripts/closing.py
Exit: 0
Output:
            events = sdlc.metrics.read_events(
                dirs, branch, branch, cfg["commands"]["check"], roles, models
            )
    744:            errors: list[str] = []
    745-            lead, missing = _lead_line(main, branch, folder, text, way == "factory", events, errors,
    746-                                       cfg["git"]["base"])  # fmt: skip
    747-            if missing:
    748-                summary["coverage"] += f" {missing}"

### Call 78

Command:
    uv run --group dev ruff check scripts/closing.py && uv run --group dev ruff format --check scripts/closing.py && uv run --group dev pytest -q tests/test_modules.py::test_close_is_a_sequence_of_named_steps tests/test_archive.py -n 4
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 36%]
    ........................................................................ [ 72%]
    ........................................................                 [100%]
    200 passed in 39.91s

### Call 79

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_close_times_a_dependency_wait tests/test_archive.py::test_close_times_a_handed_back_wait tests/test_archive.py::test_a_late_cause_that_cannot_be_read_is_left_out tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 5.55s

### Call 80

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    444 files already formatted

### Call 81

Command:
    uv run --group dev pytest -q -n 4 --dist worksteal tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_factory_loop.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 17%]
    ........................................................................ [ 22%]
    ........................................................................ [ 28%]
    ........................................................................ [ 34%]
    ........................................................................ [ 40%]
    ........................................................................ [ 45%]
    ........................................................................ [ 51%]
    ........................................................................ [ 57%]
    ........................................................................ [ 63%]
    ........................................................................ [ 68%]
    ........................................................................ [ 74%]
    ........................................................................ [ 80%]
    ........................................................................ [ 86%]
    ........................................................................ [ 91%]
    ........................................................................ [ 97%]
    ...............................                                          [100%]
    1255 passed in 119.32s (0:01:59)

### Call 82

Command:
    git grep -n "wait_depends" -- docs/REFERENCE.md scripts/metrics.py
Exit: 0
Output:
    docs/REFERENCE.md:2724:`wait_depends` (a change on its `depends_on:` line not yet closed, from ready to that change's
    docs/REFERENCE.md:2730:counts once, for the first in that order; `wait_depends` and `wait_handed` take only what the
    docs/REFERENCE.md:2738:and `wait_depends` and `wait_handed` last, so a line from before them has neither, and each of
    scripts/metrics.py:158:`Seconds:`, from 343), `wait_slot` (the hand gate's slot wait), `wait_depends` (a `depends_on:`
    scripts/metrics.py:165:`wait_pool` and `wait_memory`, and one from before 518 neither `wait_depends` nor `wait_handed`,

### Call 83

Command:
    git grep -n "handback row" -- plugins/factory/README.md docs/REFERENCE.md
Exit: 0
Output:
    docs/REFERENCE.md:2727:landing started, from the latest handback row in its `runs/ready-waits.jsonl` before the landing;
    plugins/factory/README.md:1164:                                handback row, {"mark": "handback", "at": <stamp>}, each time
    plugins/factory/README.md:1679:  `precheck` rows and its handback row, which close reads from the branch for `wait_handed`

### Call 84

Command:
    ! git grep -n "the six \`wait_\|seven \`wait_\|eight \`wait_" -- docs README.md plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 85

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/closing.py
     M scripts/metrics.py
     M scripts/retro.py
     M scripts/run_records.py
     M tests/test_archive.py
     M tests/test_factory_loop.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/518-ready-wait-has-a-cause/
    aab61523 Close 512-product-doc-horizon

