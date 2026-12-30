# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 13bb9c6d-1d72-4aae-b2c0-b0eec230b7f7
Task: build

### Call 1

Command:
    ls .sdlc/work/692-idle-names-holds-and-stalls && cat .sdlc/work/692-idle-names-holds-and-stalls/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      one, runs to the start of the next recorded run. No file, or no readable `SINCE:`, gives no field.
    - **`stall`:** each gap between recorded runs, up to ready, that is still longer than
      `STALL_MINUTES` (ten minutes, what the board and `status` already call stalled) once the holds,
      the other timed causes and the gate and check spans in `runs/machine-use.jsonl` are taken out.
      A gap that passes counts whole, less those spans. A shorter one stays in `rest`: it is the
      ordinary handoff from one step to the next. With no readable run times there is no field.
    - `hold` comes before `stall`, so a held change is never also a stalled one, and `rest` stays last.
    - `retro.py` names them "held on another change" and "a step nothing took". `IDLE_SPLIT` doesn't
      change, so older lines are still read as split, and each new share is taken over the lines that
      carry it.
    - Tests cover a released hold, a plain one, a hold with no `SINCE:`, a gap on each side of ten
      minutes, a gap filled by a gate, a hold and a stall in one change, unreadable records, and that a
      fixture's existing causes keep their seconds. Name in REFERENCE.md what a stall can't say: whether
      the session was closed, asleep or out of its usage limit.
    - The 135-change figure in the Outcome is checked once by the builder over this repo's history and
      reported, not kept as a test.
    ?? .sdlc/work/
    ed5c7fc5 Close 698-workflow-tool-weighed
    3da16305 Claude Code's Workflow tool is weighed against the factory and its spike
    4bb6f11d Close 714-pr-landings-run-the-suite-once

### Call 2

Command:
    grep -n "IDLE\|idle\|READY_LATE\|ready_wait\|STALL" scripts/metrics.py | head -80; echo ---; grep -n "idle\|IDLE\|READY_LATE\|STALL\|def held\|held.md\|RELEASED\|SINCE" scripts/run_records.py | head -60; echo ---; grep -n "idle\|IDLE" scripts/closing.py scripts/retro.py | head -50
Exit: 0
Stages: 0 0
Output:
    scripts/retro.py:2650:    "queued": "queued", "agents": "agents working", "idle": "idle",
    scripts/retro.py:2668:# What a factory change's idle time went on (`metrics.IDLE_CAUSES`, 343), as the report names
    scripts/retro.py:2670:IDLE_NAMES = {
    scripts/retro.py:2675:# The fields that make a line's `idle` split (343's five): `idle_pool` and `idle_memory` (359)
    scripts/retro.py:2678:IDLE_SPLIT = ("decide", "asked", "gate", "slot", "rest")
    scripts/retro.py:2747:    # 343 R9, 359 R14: `idle` by cause, over the changes whose line carries 343's five `idle_*`
    scripts/retro.py:2749:    idled = [lead for _, lead in led
    scripts/retro.py:2750:             if isinstance(lead.get("idle"), int)
    scripts/retro.py:2751:             and all(isinstance(lead.get(f"idle_{c}"), int) for c in IDLE_SPLIT)]  # fmt: skip
    scripts/retro.py:2752:    idle_causes = _cause_shares(idled, "idle", "idle_", sdlc.metrics.IDLE_CAUSES)
    scripts/retro.py:2756:        "ways": ways, "shares": shares, "ready_causes": causes, "idle_causes": idle_causes,
    scripts/retro.py:2774:        ("Idle by cause", "idle_causes", IDLE_NAMES),
    scripts/retro.py:4890:IDLE_CALLER_WHY = "no skill that records its calls ran"
    scripts/retro.py:5253:    be known (`UNRECORDED_WHY`), and with none of them run it is `IDLE_CALLER_WHY`.
    scripts/retro.py:5256:    `no change recorded it` when that is a reader's why, else `IDLE_CALLER_WHY` when that is,
    scripts/retro.py:5273:            why = IDLE_CALLER_WHY
    scripts/retro.py:5290:                window = (UNRECORDED_WHY, IDLE_CALLER_WHY)
    scripts/retro.py:5378:    nor breaking its run (`UNRECORDED_WHY`, and `IDLE_CALLER_WHY`, a command whose recorded
    scripts/retro.py:8295:    and each part's share of it, then each cause's of the idle time and of a ready change's wait."""
    scripts/retro.py:8304:        ("share of idle time", IDLE_NAMES, lead["idle_causes"]),

### Call 3

Command:
    sed -n 140,200p scripts/metrics.py; echo ----; sed -n 2030,2260p scripts/metrics.py
Exit: 0
Output:
    def runtime_trailer(events: list[dict], role_models, plugin: str | None) -> str | None:
        """What the change ran on as the `Sdlc-Runtime` line: the Claude Code versions and models of
        its `runtime` events, the factory roles' models (`role_models`, from `runs/costs.jsonl`) and
        the plugin's version, each part sorted, deduplicated and a word; a part not known is left out,
        and None when none is. Every value is `_model_word()`: a `,` would split it, a `:` make it a
        pair; and each is cut at `RUNTIME_CAP` characters, so an odd transcript value makes no very
        long line."""

        def words(values) -> str:
            found = {_model_word(v.strip())[:RUNTIME_CAP] for v in values if str(v).strip()}
            return ",".join(sorted(found))

        ran = [e for e in events if e.get("kind") == "runtime"]
        parts = {
            "claude": words(str(e["claude"]) for e in ran if "claude" in e),
            "models": words([*(str(e["model"]) for e in ran if "model" in e),
                             *(str(m) for m in role_models or () if m)]),
            "plugin": words([str(plugin)] if plugin else []),
        }  # fmt: skip

### Call 4

Command:
    sed -n 215,270p scripts/run_records.py; sed -n 300,350p scripts/run_records.py; sed -n 485,560p scripts/run_records.py; echo ----; sed -n 3290,3420p scripts/run_records.py
Exit: 0
Output:
    SCOPE_RE = re.compile(r"^Scope: (round|land_rest|bisect|pr_rest|pr)\s*$")
    # Where an attempt ran when a remote decided it (572 R7): the last line before `Build:`. `Scope:`
    # still says what part of the check ran; an attempt without this line ran here, a remote's 75
    # fallback included.
    REMOTE_RE = re.compile(r"^Remote: (round_remote|land_remote|bisect_remote)\s*$")
    # An accept attempt's checks that ran out of time, `<name> (<n>s)` each, in one that failed for
    # nothing else (529): the `Verdict: FAIL` above it stands, so a reader of verdicts alone still
    # reads checks that haven't passed.
    TIMED_OUT_RE = re.compile(r"^Timed out: (.+?)\s*$")
    # A round's attempt taken from a `factory.py check` run on the same tree (559), where a gate's
    # `Seconds:` and `Waited:` stand: how long that run took and when it ended. Those two lines are
    # left out, since its time is already the builder's own and its wait `MACHINE_WAITS`' row.
    FROM_CHECK_RE = re.compile(r"^From: (check), \d+(?:\.\d+)?s, ended \S+\s*$")
    # The record, in the change's folder: beside the factory's round files, and matched by none of
    # their readers (`round-*`, `*.gate.md`).
    HAND_GATE = Path("build") / "gate.md"
    # A run's records by the paths a host's ignore rule could catch (335): `sdlc.py`'s `PROBE_PATHS`
    # asks git about each, so a rule on `runs/`, `build/`, `reviews/` or one record is named before
    # a change opens, and ship refuses a folder that would land without it. Relative to the change's
    # folder, `/`-separated; a round's files by round 1's names, which every run writes first.

### Call 5

Command:
    sed -n 440,570p scripts/closing.py; echo ----; sed -n 2640,2790p scripts/retro.py
Exit: 0
Output:
        ]
        text = f"\n\nLead time's shares: {', '.join(said)}." if said else ""
        for title, key, names in (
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
        n = lead["unmeasured"]
        if n:
            text += f" {n} change{' has' if n == 1 else 's have'} no lead time recorded."
        return table + text

### Call 6

Command:
    grep -n "def _branch_files" -A25 scripts/closing.py; grep -n "idle_\|IDLE_CAUSES" scripts/metrics.py scripts/sdlc.py scripts/retro.py scripts/tuning.py plugins/factory/scripts/*.py 2>/dev/null | grep -v "^scripts/metrics.py:1[5-9][0-9]:" | head -30; grep -n "machine-use\|MACHINE_USE" scripts/run_records.py | head
Exit: 0
Stages: 0 0
Output:
    scripts/metrics.py:2226:        ("idle", idle, "idle_", IDLE_CAUSES),
    scripts/sdlc.py:408:        "idle_minutes": 30,  # a wait longer than this is the person away, not answering
    scripts/sdlc.py:517:    "after_releases", "due_after_changes", "due_after_days", "idle_minutes", "stop_allowance",
    scripts/sdlc.py:520:INT_MIN = {"idle_minutes": 1, "timeout": 1}
    scripts/sdlc.py:8556:def idle_for(since: str | None, now: str | None) -> str:
    scripts/sdlc.py:18100:                f"{indent}stalled at {st['step']} for {idle_for(st['since'], a.get('now'))}: "
    scripts/retro.py:2668:# What a factory change's idle time went on (`metrics.IDLE_CAUSES`, 343), as the report names
    scripts/retro.py:2675:# The fields that make a line's `idle` split (343's five): `idle_pool` and `idle_memory` (359)
    scripts/retro.py:2747:    # 343 R9, 359 R14: `idle` by cause, over the changes whose line carries 343's five `idle_*`
    scripts/retro.py:2751:             and all(isinstance(lead.get(f"idle_{c}"), int) for c in IDLE_SPLIT)]  # fmt: skip
    scripts/retro.py:2752:    idle_causes = _cause_shares(idled, "idle", "idle_", sdlc.metrics.IDLE_CAUSES)
    scripts/retro.py:2756:        "ways": ways, "shares": shares, "ready_causes": causes, "idle_causes": idle_causes,
    scripts/retro.py:2774:        ("Idle by cause", "idle_causes", IDLE_NAMES),
    scripts/retro.py:8304:        ("share of idle time", IDLE_NAMES, lead["idle_causes"]),
    plugins/factory/scripts/factory.py:13009:    `--head`, `owed` (`owed_by()`), `live` (`busy_live()`), `idle_since` (the owed record's
    plugins/factory/scripts/factory.py:13043:            "live": live, "idle_since": since, "stalled": stalled(owed, live, since, now),
    2990:        "machine_use": machine_use(show(MACHINE_USE.as_posix()) or ""),
    4186:# `MACHINE_WAITS` (R10), and, once it held its block, what it used in `MACHINE_USE` (360 R1).
    4193:MACHINE_USE = Path("runs") / "machine-use.jsonl"
    4423:    """`MACHINE_USE`'s rows, in order (360 R9): each with its `step` (`unknown` when it names

### Call 7

Command:
    sed -n 4180,4200p scripts/run_records.py; sed -n 4415,4470p scripts/run_records.py; grep -n "def machine_spans\|def machine_waits\|def _run_time\|def _json_rows" -A12 scripts/run_records.py | head -80
Exit: 0
Stages: 0 0
Output:
    4395-    for row in _json_rows(text):
    4396-        since, until = _run_time(row.get("since")), _run_time(row.get("until"))
    4397-        if not (since and until and since <= until):
    4398-            continue
    4399-        pool, memory = _seconds_of(row.get("pool")), _seconds_of(row.get("memory"))
    4400-        span = (until - since).total_seconds()
    --
    4467:def machine_spans(rows: list[dict]) -> dict[str, list[tuple[datetime, datetime]]]:
    4468-    """`machine_waits()`' rows as spans by cause, for close's splits: each row's span laid out as
    4469-    `pool` first, then `memory`, each its share of the span by its seconds. A row with neither is
    4470-    no span: its time is no cause's."""
    4471-    out: dict[str, list[tuple[datetime, datetime]]] = {"pool": [], "memory": []}
    4472-    for row in rows:
    4473-        total = row["pool"] + row["memory"]
    4474-        if not total:
    4475-            continue
    4476-        cut = row["since"] + (row["until"] - row["since"]) * (row["pool"] / total)
    4477-        if row["pool"]:
    4478-            out["pool"].append((row["since"], cut))
    4479-        if row["memory"]:

### Call 8

Command:
    grep -rn "idle_split\|idle_waits\|IDLE_NAMES\|IDLE_CAUSES" tests/ | head -40; git log --all --format=%H -1 -- '.sdlc/work/*/runs/held.md' | head -1
Exit: 0
Stages: 0 0
Output:
    tests/test_metrics.py:2831:    split = metrics.idle_split(at, ready, [], timed, new["gate"], new["slot"])
    tests/test_metrics.py:3127:    `metrics.IDLE_CAUSES` and no other, and each one's retrospective share names the fields every
    tests/test_metrics.py:3133:    assert set(_fields(idle, "idle_")) == set(metrics.IDLE_CAUSES), idle
    tests/test_retro.py:8262:    assert sdlc.retro.READY_NAMES["pool"] == sdlc.retro.IDLE_NAMES["pool"] == "the machine's slots"
    tests/test_retro.py:8263:    assert sdlc.retro.READY_NAMES["memory"] == sdlc.retro.IDLE_NAMES["memory"] == "memory"
    tests/test_tune.py:355:        **{f"share of idle time, {names.IDLE_NAMES[c]}": (s["share"], s["changes"], "changes")
    tests/test_archive.py:3021:def test_no_idle_split_without_run_times_events_or_by_hand(tmp_path, gh, monkeypatch) -> None:
    tests/test_archive.py:3040:def test_a_failed_idle_split_keeps_the_lead_line(tmp_path, gh, monkeypatch) -> None:
    tests/test_archive.py:3042:    them, the coverage word is `idle_split=failed`, the error is kept, and close measures on."""
    tests/test_archive.py:3053:    monkeypatch.setattr(sdlc.run_records, "idle_waits", boom)
    tests/test_archive.py:3056:    assert missing == "idle_split=failed" and errors == ["lead: RuntimeError: no records"]
    tests/test_archive.py:3059:    assert missing == "idle_split=failed" and line.startswith("Sdlc-Lead:")
    tests/test_modules.py:2198:    "ANSWER_TASKS", "idle_waits",
    tests/test_modules.py:3395:    got = records.idle_waits(show, listing, _at("12:40"))
    tests/test_modules.py:3398:    empty = records.idle_waits(*_branch({}), _at("12:40"))
    tests/test_modules.py:3430:    got = records.idle_waits(*_branch(files), _at("11:40"))
    tests/test_modules.py:3433:    got = records.idle_waits(*_branch(files), _at("10:00"))
    tests/test_modules.py:3439:    `idle_waits()` adds none of it, while the gate attempt beside it still counts."""
    tests/test_modules.py:3450:        got = records.idle_waits(*_branch(files), _at("11:00"))
    d96809dfaa5597736b6c9768b57eaaa03650ea2d

### Call 9

Command:
    sed -n 2260,2380p tests/test_metrics.py; sed -n 2610,2665p tests/test_metrics.py; sed -n 2790,2840p tests/test_metrics.py; sed -n 3115,3140p tests/test_metrics.py
Exit: 0
Output:
    def _fields(text: str, prefix: str) -> list[str]:
        """Each `` `<prefix><cause>` `` span in `text`, in order, as its cause."""
        return re.findall(rf"`{prefix}([a-z]+)`", text)


    def test_reference_names_every_wait_and_idle_cause() -> None:
        """507 R7: REFERENCE.md's paragraph splitting `ready_wait` names `wait_<cause>` for each of
        `metrics.READY_CAUSES` and no other, its splitting of `idle` `idle_<cause>` for each of
        `metrics.IDLE_CAUSES` and no other, and each one's retrospective share names the fields every
        split has had, `retro.READY_SPLIT` and `retro.IDLE_SPLIT`, in order."""
        retro = _sdlc_module("sdlc_split_fields").retro
        ready = _reference_paragraph("splits `ready_wait` by what it waited on")
        assert set(_fields(ready, "wait_")) == set(metrics.READY_CAUSES), ready
        idle = _reference_paragraph("splits `idle` the same way")
        assert set(_fields(idle, "idle_")) == set(metrics.IDLE_CAUSES), idle
        for para, prefix, split, key in ((ready, "wait_", retro.READY_SPLIT, "ready_causes"),
                                         (idle, "idle_", retro.IDLE_SPLIT, "idle_causes")):  # fmt: skip
            share = para.split("over the changes whose line carries", 1)[1]
            share = share.split(f"(`process.lead.{key}`)", 1)[0]
            assert _fields(share, prefix) == list(split), share

### Call 10

Command:
    sed -n 3360,3460p tests/test_modules.py; sed -n 2190,2200p tests/test_modules.py; sed -n 3000,3065p tests/test_archive.py; git show d96809df --stat | head; 
Exit: 0
Stages: 0 0
Output:
        assert missing == "idle_split=failed" and errors == ["lead: RuntimeError: no records"]
        assert line == " ".join(w for w in good.split(" ") if not w.startswith("idle_")), line
        line, missing = sdlc.closing._lead_line(root, name, folder, text, True, events)
        assert missing == "idle_split=failed" and line.startswith("Sdlc-Lead:")


    def test_a_hand_built_change_without_transcripts_records_lead_and_its_wait(
        tmp_path, gh, monkeypatch
    ) -> None:
        """162 R10: ready is ship's commit, the close is its landing; no split is invented."""
    commit d96809dfaa5597736b6c9768b57eaaa03650ea2d
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Wed Dec 30 07:48:12 2026 +0800

        Close 676-survey-of-tests-and-structure

        Its artifacts are in 4d9528b5, and archived to https://github.com/faeldon/sdlc/issues/676.
        Closes #676

        Sdlc-Mode: factory

### Call 11

Command:
    grep -n "RELEASED\|SINCE" plugins/factory/scripts/holding.py | head -20; git show 4d9528b5 --stat | grep held; git log --all --diff-filter=A --format=%h -3 -- '.sdlc/work/*/runs/held.md'
Exit: 0
Output:
    16:`runs/held.md`, its lines `HELD:` (the ids), `SINCE:` (a UTC stamp), `KINDS:` (each id's kind,
    24:`hold --release` spends an approving hold on the one run it approved, adding `RELEASED:`, vouched
    276:    for key, regex in (("since", factory.run_records.SINCE_RE),
    278:                       ("released", factory.run_records.RELEASED_RE)):  # fmt: skip
    657:    `RELEASED:`), every id it waits on reads `closed`, no wait that holds (`depends_on`, or an
    734:    """Spend the approving hold in `folder`: `RELEASED: <UTC stamp>` added to `runs/held.md`,
    740:    text = (text if text.endswith("\n") else text + "\n") + f"RELEASED: {stamp}\n"
    749:    `RELEASED: <UTC stamp>`, vouched before it is written, only when `release_state()` says it
    840:    hold whose `release_state()` says it starts, adding `RELEASED:`, vouched, and refuses
    935:        body = f"HELD: {', '.join(ids)}\nSINCE: {factory._stamp_of(factory._clock())}\n"
     .../676-survey-of-tests-and-structure/runs/held.md |    7 +
    4d9528b5
    fb2d4102
    168fd0b7

### Call 12

Command:
    git show 4d9528b5:.sdlc/work/676-survey-of-tests-and-structure/runs/held.md; sed -n 10,40p plugins/factory/scripts/holding.py; grep -n "RUN_TIME_FORMAT =" scripts/run_records.py; git show 4d9528b5:.sdlc/work/676-survey-of-tests-and-structure/runs/costs.jsonl | head -3; git show 4d9528b5:.sdlc/work/676-survey-of-tests-and-structure/runs/machine-use.jsonl | head -3
Exit: 0
Stages: 0 0
Output:
    restart, upgrade or reask; a new overlap is shown and stops nothing. `hold --wait` writes
    nothing: it reads what the hold waits on every `HOLD_POLL` seconds, for at most `HOLD_WAIT`
    seconds, then prints `start`'s reading of the release. `start` spends the yes of an approving hold
    that doesn't start before the question a stop asks, so the answer to that question wins, but never
    for a hold whose only reason is that it still waits on its changes, the hold's own condition,
    whose yes still stands (`factory.only_waiting()`, 421). A change being landed still holds:
    `dep_states()` reads it waiting while its worktree is mid-rebase, or while the train under way
    holds it (599).

    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is one of the hold's named entries or only code here calls it; anything `factory.py`
    or another of its modules also calls stays there. So `factory.py` keeps every constant, regex and
    path this code reads but the hold record's own names and readers, which are `run_records.py`'s
    3084:RUN_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
    {"session": "eccc8a73-d540-4b9d-9de6-eb716b7d5a2a", "role": "spec-writer", "model": "opus", "effort": "high", "model_from": "config", "cost_usd": 3.036133, "duration_ms": 433604, "turns": 70, "in": 82, "out": 48383, "cache_create": 158186,
    {"session": "ebef8bba-4c57-4548-9064-09c0240a3fca", "role": "builder", "model": "opus", "effort": "high", "model_from": "config", "cost_usd": 9.425345600000004, "duration_ms": 1361233, "turns": 222, "in": 236, "out": 110143, "cache_create":
    {"session": "ff436a2e-0b5d-4dc5-a3bd-717367cb4686", "role": "docs", "model": "sonnet", "effort": "medium", "model_from": "config", "cost_usd": 0.1717547, "duration_ms": 18400, "turns": 5, "in": 10, "out": 1724, "cache_create": 35215, "cache
    {"step": "agent", "kind": "agent", "level": "normal", "share": 1, "weight": 0, "nested": 1, "pool": 18, "admitted": "weight", "since": "2026-12-29T22:46:53Z", "until": "2026-12-29T22:54:09Z", "wall": 436.258, "cpu": 4.342, "peak_kb": 222176
    {"step": "shots", "kind": "agent", "level": "normal", "share": 2, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-29T22:57:43Z", "until": "2026-12-29T22:57:47Z", "wall": 4.74, "cpu": 2.337, "peak_kb": 135920}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-29T22:57:53Z", "until": "2026-12-29T22:57:53Z", "wall": 0.045, "cpu": 0.038, "peak_kb": 9200}

### Call 13

Command:
    git log --since=2026-12-24 --format=%h --grep='^Close ' | head -200 | while read c; do git show $c^2 --name-only --format= 2>/dev/null; done | grep machine-use | head -0; for c in $(git log --since=2026-12-24 --format=%h --grep='^Close ' | head -40); do p=$(git show --format= --name-only $c^1..$c 2>/dev/null | grep machine-use.jsonl | head -1); done; git ls-tree -r --name-only 4d9528b5 | grep machine-use | head -2; git show 4d9528b5:.sdlc/work/676-survey-of-tests-and-structure/runs/machine-use.jsonl | python3 -c "import sys,json,collections;print(collections.Counter((json.loads(l)['step'],json.loads(l).get('kind')) for l in sys.stdin))"; grep -n "def _lead_marks" -A40 scripts/closing.py | head -60
Exit: 0
Output:
    381-        done = [r for r in rows if r[2] == role and (landing is None or r[0] < landing)]
    382-        return max(done)[1] if done else None
    383-
    384-    if factory:
    385-        costs = sdlc._git(main, "show", f"{branch}:{folder}/{sdlc.run_records.COSTS.as_posix()}")
    386-        timed = sdlc.run_records.timed_rows(costs or "")
    387-        source = "runs"
    388-        if not timed:
    389-            timed = [
    390-                (e["ts"], e["ts"] + timedelta(milliseconds=e["ms"]), e["role"])
    391-                for e in events
    392-                if e["kind"] == "subagent"
    393-            ]
    394-            source = "transcripts"
    395-        if timed:
    396-            first = min(r[0] for r in timed)
    397-            return first, before_landing("approver", timed), landing, [r[:2] for r in timed], source
    398-        return None, None, landing, [], "git"
    399-    if not events:
    400-        return None, ready, None, [], "git"

### Call 14

Command:
    grep -n "MACHINE_USE\|_record_use\|def _use_row\|step=\"" plugins/factory/scripts/machine_pool.py plugins/factory/scripts/factory.py | head -30; grep -n "USE_STEPS\|STEP_KINDS\|\"remote-gate\"" -r plugins/factory/scripts/*.py scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/machine_pool.py:348:    keep = record is not None and (record / factory.run_records.MACHINE_USE).parent.is_dir()
    plugins/factory/scripts/machine_pool.py:372:            record / factory.run_records.MACHINE_USE, json.dumps(row) + "\n", append=True
    plugins/factory/scripts/factory.py:7849:            step="check",
    plugins/factory/scripts/factory.py:10891:        root, machine, change, kind, level, held, step="agent", record=record, task=task
    plugins/factory/scripts/factory.py:10951:        root, machine, change, "agent", level, step="command", record=record,
    plugins/factory/scripts/factory.py:12510:                    step="shots",
    plugins/factory/scripts/factory.py:12532:                        step="shots",
    plugins/factory/scripts/factory.py:13497:            root, machine, folder.name, "accept", "land", step="accept", record=folder, done=done
    plugins/factory/scripts/factory.py:13881:    Path("runs") / "marshal.sessions", run_records.MACHINE_WAITS, run_records.MACHINE_USE,
    plugins/factory/scripts/factory.py:15748:            main, machine, name, "gate", "normal", machine_pool.held_weight(), step="check"
    plugins/factory/scripts/factory.py:7721:            "level": "normal", "held": machine_pool.held_weight(), "step": "remote-gate",
    plugins/factory/scripts/factory.py:8012:        if isinstance(row, dict) and row.get("step") == "remote-gate"
    plugins/factory/scripts/factory.py:8263:                held = {**pool, "kind": "agent", "step": "remote-gate"}
    plugins/factory/scripts/machine_pool.py:52:reading names, `GATE_SHARE`, `STEP_KINDS` …, read as `factory.run_records.<name>` from
    scripts/metrics.py:252:`USE_STEPS` order then any other by name, read back as `use: {step: {field: int}}`: `wall` and
    scripts/metrics.py:1917:USE_STEPS = ("gate", "build", "check", "precheck", "accept", "agent")
    scripts/metrics.py:1922:    `USE_STEPS` order then the rest by name, whole numbers, `peak_mb` only when known."""
    scripts/metrics.py:1923:    order = [*(s for s in USE_STEPS if s in by_step), *sorted(set(by_step) - set(USE_STEPS))]
    scripts/run_records.py:3676:STEP_KINDS = ("gate", "accept", "agent", "ui-agent")
    scripts/run_records.py:3876:    if step == "remote-gate":

### Call 15

Command:
    grep -n "^IDLE_COSTS\|^ROUND_GATES\|^MACHINE_WAITS\|^IDLE_ASKED\|^def _idle_shipped\|^def _idle_fields\|^def test_the_idle_split_is_written\|^FACTORY_FILES\|^LAND_TIMES" tests/test_archive.py; grep -n "def test.*idle" tests/test_archive.py
Exit: 0
Output:
    863:FACTORY_FILES = {
    2638:LAND_TIMES = (
    2908:IDLE_COSTS = "".join(
    2923:ROUND_GATES = {
    2928:IDLE_ASKED = {"ts": datetime(2026, 10, 1, 10, 25, tzinfo=UTC), "kind": "answer", "reply": "yes",
    2932:def _idle_shipped(
    2943:def _idle_fields(lead: dict) -> dict:
    2987:MACHINE_WAITS = (
    2947:def test_close_splits_a_factory_changes_idle(tmp_path, gh, monkeypatch) -> None:
    3021:def test_no_idle_split_without_run_times_events_or_by_hand(tmp_path, gh, monkeypatch) -> None:
    3040:def test_a_failed_idle_split_keeps_the_lead_line(tmp_path, gh, monkeypatch) -> None:

### Call 16

Command:
    sed -n 2630,2660p tests/test_archive.py; sed -n 2895,3000p tests/test_archive.py
Exit: 0
Output:
            "idle_pool": 0, "idle_memory": 0,
        }, line  # fmt: skip


    # 359: a gate's wait inside idle, 10:26 to 10:30, two minutes for slots then two for memory, and
    # an accept's inside the ready wait, 11:41 to 11:47, three and three.
    MACHINE_WAITS = (
        '{"step": "gate", "kind": "gate", "since": "2026-10-01T10:26:00Z", '
        '"until": "2026-10-01T10:30:00Z", "pool": 120, "memory": 120, "took": true}\n'
        '{"step": "accept", "kind": "accept", "since": "2026-10-01T11:41:00Z", '
        '"until": "2026-10-01T11:47:00Z", "pool": 180, "memory": 180, "took": true}\n'
    )


    def test_close_splits_the_machines_waits_from_the_branch(tmp_path, gh, monkeypatch) -> None:
        """359 R12, R13: close reads the branch's `runs/machine-waits.jsonl` into both splits: the
        row inside idle as `idle_pool` and `idle_memory`, the row inside the ready wait as `wait_pool`
        and `wait_memory`; round 1's gate `Waited:` minute is the rows', so `idle_slot` is 0; and
        each split still adds up to its part."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))

### Call 17

Command:
    grep -n "^def _t\b\|^def _t(" -A4 tests/test_metrics.py; grep -n "^# ------.*518" -A3 tests/test_metrics.py; grep -n "def _cost\|^RECORDS_PY\|^def _load" -A8 tests/test_modules.py | head -40
Exit: 0
Stages: 0 0
Output:
    2121:RECORDS_PY = ROOT / "scripts" / "run_records.py"
    2122-BOARD_PY = ROOT / "scripts" / "board.py"
    2123-RETRO_PY = ROOT / "scripts" / "retro.py"
    2124-
    2125-# R3: every copy of the factory's record parsing, in the module.
    2126-RECORD_NAMES = {
    2127-    # regexes
    2128-    "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
    2129-    "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
    --
    2253:def _loads_of(tree: ast.AST, name: str) -> list[int]:
    2254-    """The lines of every `spec_from_file_location` call naming `name` in a constant."""
    2255-    return [
    2256-        node.lineno
    2257-        for node in ast.walk(tree)
    2258-        if isinstance(node, ast.Call)
    2259-        and isinstance(node.func, ast.Attribute)
    2260-        and node.func.attr == "spec_from_file_location"
    2261-        and any(
    --

### Call 18

Command:
    sed -n 2125,2140p tests/test_modules.py; sed -n 2200,2252p tests/test_modules.py; grep -n "^def _cost" -A10 tests/test_modules.py; grep -n "^def _branch_of" -A10 tests/test_metrics.py
Exit: 0
Output:
    3353-    row = {"session": "s", "role": role, "model": "m", "task": task, "round": rnd}
    3354-    if started:
    3355-        row.update(started=f"2026-10-01T{started}:00Z", ended=f"2026-10-01T{ended}:00Z")
    3356-    return json.dumps(row) + "\n"
    3357-
    3358-
    3359-def _at(hm: str):
    3360-    from datetime import UTC, datetime
    3361-
    2780:def _branch_of(files: dict):
    2781-    def show(rel: str) -> str | None:
    2782-        return files.get(rel)
    2783-
    2784-    def listing(rel: str) -> str:
    2785-        return "\n".join(k for k in sorted(files) if k.startswith(f"{rel}/"))
    2786-
    2787-    return show, listing
    2788-
    2789-
    2790-@pytest.mark.portable

### Call 19

Command:
    grep -n "^# ---.*360: what each step used" tests/test_metrics.py
Exit: 0
Output:
    2835:# ---------------------------------------------------------------- 360: what each step used

### Call 20

Command:
    python3 - <<'EOF'
    p='tests/test_metrics.py'
    s=open(p).read()
    s=s.replace("""    # Without the gate's span the third gap is 5 minutes after the gate's untimed 55 too, but its
        # whole 60 passes the threshold: a stall, capped at what the gate left.
        got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, STALL_TIMED, 55 * 60, 0, 600, [])
        assert (got["stall"], got["rest"]) == (1500, 300), got""","""    # Without the gate's span the third gap's whole 60 minutes pass the threshold: a stall,
        # capped at the 30 the gate's untimed 55 and the hold leave.
        got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, STALL_TIMED, 55 * 60, 0, 600, [])
        assert (got["stall"], got["rest"]) == (1800, 0), got""")
    s=s.replace("""    # A hold and a stall in one gap: the hold's instants are never also the stall's.
        got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, {"hold": [(_t(70), _t(110))]}, 0, 0,
                                 600, [(_t(130), _t(190))])  # fmt: skip
        assert (got["hold"], got["stall"]) == (2400, 1200), got""","""    # A hold and a stall in one gap: the hold's instants are never also the stall's, so 60 to 70
        # and 110 to 120 are, with the first gap's 20; the third, a gate's throughout, is no stall.
        got = metrics.idle_split(_t(0), _t(200), STALL_AGENTS, {"hold": [(_t(70), _t(110))]}, 0, 0,
                                 600, [(_t(130), _t(190))])  # fmt: skip
        assert (got["hold"], got["stall"], got["rest"]) == (2400, 2400, 3600), got""")
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py -k "hold or stall" 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    E       TypeError: idle_split() takes 6 positional arguments but 8 were given

    tests/test_metrics.py:2896: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_idle_split_names_holds_and_stalls - Assert...
    FAILED tests/test_metrics.py::test_a_stall_is_a_gap_longer_than_ten_minutes
    FAILED tests/test_metrics.py::test_lead_trailer_writes_hold_and_stall_before_rest
    3 failed, 5 passed, 285 deselected in 10.65s

### Call 21

Command:
    python3 - <<'EOF'
    p='scripts/metrics.py'
    s=open(p).read()
    s=s.replace("""    out = dict.fromkeys(
            c for c in IDLE_CAUSES if c not in ("hold", "stall") or c in late or (c == "stall" and stalls)
        )
        out = dict.fromkeys(out, 0.0)
    ""","""    kept = (*late, *(("stall",) if stalls else ()))
        out = dict.fromkeys((c for c in IDLE_CAUSES if c not in ("hold", "stall") or c in kept), 0.0)
    """)
    s=s.replace("""    left = []
        for s, e in _union(spans):
            for cs, ce in _union(out):""","""    left = []
        cut = _union((a, b) for a, b in out)
        for s, e in _union((a, b) for a, b in spans):
            for cs, ce in cut:""")
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    tests/test_metrics.py:3205: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_idle_split_parts_sum_to_idle - AssertionEr...
    FAILED tests/test_metrics.py::test_every_lead_cause_field_is_documented - Ass...
    FAILED tests/test_metrics.py::test_machine_waits_split_ready_wait_and_idle - ...
    FAILED tests/test_metrics.py::test_the_causes_still_add_up_with_machine_waits
    FAILED tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause
    5 failed, 288 passed in 2.84s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "sum_to_idle or still_add_up or machine_waits_split" 2>&1 | grep -E "^E" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('decide', 'a..., 'slot', ...) == ('decide', 'a..., 'slot', ...)
    E
    E         At index 6 diff: 'hold' != 'rest'
    E         Left contains 2 more items, first extra item: 'stall'
    E         Use -v to get more diff
    E       AssertionError: assert ('decide', 'a..., 'slot', ...) == ('decide', 'a..., 'slot', ...)
    E
    E         At index 6 diff: 'hold' != 'rest'
    E         Left contains 2 more items, first extra item: 'stall'
    E         Use -v to get more diff
    E   KeyError: 'idle_hold'

### Call 23

Command:
    python3 - <<'EOF'
    p='tests/test_metrics.py'
    s=open(p).read()
    old='    assert metrics.IDLE_CAUSES == ("decide", "asked", "pool", "memory", "gate", "slot", "rest")\n'
    print(s.count(old))
    s=s.replace(old,'    assert metrics.IDLE_CAUSES == ("decide", "asked", "pool", "memory", "gate", "slot", "hold",\n                                   "stall", "rest")  # fmt: skip\n')
    s=s.replace("""    got = metrics.idle_split(first, ready, full, both, 600, 600)
        assert got == dict.fromkeys(metrics.IDLE_CAUSES, 0)""","""    got = metrics.idle_split(first, ready, full, both, 600, 600)
        assert got == dict.fromkeys((c for c in metrics.IDLE_CAUSES if c not in ("hold", "stall")), 0)""")
    s=s.replace("""    assert sum(read[f"idle_{c}"] for c in metrics.IDLE_CAUSES) == read["idle"]
        plain""","""    assert sum(read.get(f"idle_{c}", 0) for c in metrics.IDLE_CAUSES) == read["idle"]
        plain""")
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    2
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_every_lead_cause_field_is_documented - Ass...
    FAILED tests/test_metrics.py::test_reference_names_every_wait_and_idle_cause
    2 failed, 291 passed in 1.98s

### Call 24

Command:
    sed -n 2170,2185p tests/test_modules.py; grep -n "RECORD_NAMES\b" tests/test_modules.py | head
Exit: 0
Stages: 0 0
Output:
        # 246: a reason line in backticks.
        "WRAPPED_RE", "unwrapped",
        # 254: ship's reader of a run's open ledger lines, with each default's alternatives.
        "OPTION_RE", "WHY_RE", "sub_lines", "open_ledger", "confirmed_defaults",
        # 262: a Reconsider section, filed as a look.
        "RECONSIDER_LOOK", "reconsider_look",
        # 465: a look's risk and answers, the approver's notes shown at landing, the reconsider line.
        "RISK_RE", "RISK_WORDS", "SHOWN_RE", "LOOK_ACCEPTED", "LOOK_FILE_RE", "LOOK_FIX_RE",
        "RECONSIDER_KEEP", "look_risk", "question_lines", "shown_items", "approver_line",
        "LOOK_ASKED", "look_mark",
        # 287: a seed's private folder, for the board's seed cards.
        "SEEDS", "SEED_ENTRY", "SEED_OPENED", "ENTRY_RE", "DRAFT_TITLE_RE", "ENTRY_TITLE_RE",
        "seed_entries", "seed_draft", "seed_drafts",
        # 290: each mend's cause, for the retrospective.
        "MEND_CAUSES", "MEND_CAUSE_NAMES",
        # 490: each citation a mend refused as never ran, and its shapes, for the retrospective.
    2126:RECORD_NAMES = {
    2579:    assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
    2581:        left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))

### Call 25

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "idle_waits_read" 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_idle_waits_read_a_holds_span - KeyError: '...
    FAILED tests/test_modules.py::test_idle_waits_read_the_gates_and_checks_spans
    2 failed, 214 deselected in 0.22s

### Call 26

Command:
    python3 - <<'EOF'
    p='scripts/run_records.py'
    s=open(p).read()
    s=s.replace("""            rows.append((start, end, row))
        decide = []""","""            rows.append((start, end, row))
        starts = [s for s, _, _ in rows]
        decide = []""",1)
    s=s.replace("held = hold_spans(show(HELD.as_posix()), [s for s, _, _ in rows_timed])","held = hold_spans(show(HELD.as_posix()), starts)")
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "idle_waits or decide_waits or round_gates or gate_from_a_check" 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    tests/test_modules.py:3399: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_decide_waits_are_the_gaps_before_an_answered_run
    1 failed, 4 passed, 211 deselected in 0.16s

### Call 27

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    s=s.replace('''    assert empty == {"decide": [], "gate": 0.0, "slot": 0.0, "pool": [], "memory": []}''','''    assert empty == {"decide": [], "gate": 0.0, "slot": 0.0, "pool": [], "memory": [], "busy": []}''')
    open(p,'w').write(s)
    p='scripts/run_records.py'
    s=open(p).read()
    old='''    R13): with that file on the branch, the round gates' `Waited:` is the rows' and never `slot`,
        so no wait counts twice."""'''
    assert old in s
    s=s.replace(old,'''    R13): with that file on the branch, the round gates' `Waited:` is the rows' and never `slot`,
        so no wait counts twice. And for a stall (692), `busy`, the spans of the branch's
        `MACHINE_USE` rows that ran a gate or a check (`GATE_USE_STEPS`), and `hold`, the change's
        hold (`hold_spans()`), only with a readable one."""''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 66%]
    ........................................................................ [100%]
    216 passed in 7.90s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "idle or holds_and_stalls or machines_waits" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: Sdlc-Lead: lead=240 queued=60 agents=85 idle=15 idle_decide=5 idle_asked=3 idle_pool=0 idle_memory=0 idle_gate=2 idle_slot=1 idle_rest=4 ready_wait=20 wait_checks=0 wait_asked=0 wait_train=0 wait_pool=0 wait_memory=0
    E       assert {'idle_decide...mory': 0, ...} == {'idle_decide...mory': 0, ...}
    E
    E         Omitting 6 identical items, use -vv to show
    E         Differing items:
    E         {'idle_rest': 4} != {'idle_rest': 2}
    E         Right contains 2 more items:
    E         {'idle_hold': 2, 'idle_stall': 0}
    E         Use -v to get more diff
    1 failed, 4 passed, 233 deselected in 1.75s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "idle or holds_and_stalls or machines_waits" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'idle_decide...mory': 0, ...} == {'idle_decide...slot': 1, ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'idle_stall': 0}
    E         Use -v to get more diff
    E       AssertionError: Sdlc-Lead: lead=240 queued=60 agents=85 idle=15 idle_decide=5 idle_asked=3 idle_pool=2 idle_memory=2 idle_gate=2 idle_slot=0 idle_stall=0 idle_rest=1 ready_wait=20 wait_checks=0 wait_asked=0 wait_train=0 wait_pool=3
    E       assert {'idle_decide...mory': 2, ...} == {'idle_decide...mory': 2, ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'idle_stall': 0}
    E         Use -v to get more diff
    2 failed, 3 passed, 233 deselected in 1.74s

### Call 30

Command:
    python3 - <<'EOF'
    p='tests/test_archive.py'
    s=open(p).read()
    reps=[('''        "idle_decide": 5, "idle_asked": 3, "idle_gate": 2, "idle_slot": 1, "idle_rest": 4,
            "idle_pool": 0, "idle_memory": 0,
        }  # fmt: skip''','''        "idle_decide": 5, "idle_asked": 3, "idle_gate": 2, "idle_slot": 1, "idle_rest": 4,
            "idle_pool": 0, "idle_memory": 0, "idle_stall": 0,  # 692: no hold, no gap past ten minutes
        }  # fmt: skip'''),
    ('''        "idle_decide": 5, "idle_asked": 0, "idle_gate": 2, "idle_slot": 1, "idle_rest": 2,
            "idle_pool": 0, "idle_memory": 0,
        }, line  # fmt: skip''','''        "idle_decide": 5, "idle_asked": 0, "idle_gate": 2, "idle_slot": 1, "idle_rest": 2,
            "idle_pool": 0, "idle_memory": 0, "idle_stall": 0,
        }, line  # fmt: skip'''),
    ('''        "idle_decide": 5, "idle_asked": 3, "idle_pool": 2, "idle_memory": 2, "idle_gate": 2,
            "idle_slot": 0, "idle_rest": 1,
        }, line  # fmt: skip''','''        "idle_decide": 5, "idle_asked": 3, "idle_pool": 2, "idle_memory": 2, "idle_gate": 2,
            "idle_slot": 0, "idle_stall": 0, "idle_rest": 1,
        }, line  # fmt: skip''')]
    for a,b in reps:
        assert s.count(a)==1,a
        s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k "idle or holds_and_stalls or machines_waits or lead" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .........                                                                [100%]
    9 passed, 229 deselected in 3.52s

### Call 31

Command:
    grep -n "idle_causes\|Idle by cause" tests/test_retro.py | head -20
Exit: 0
Stages: 0 0
Output:
    3486:        "idle_causes": {}, "ways": {w: {"n": 0, "median": None, "p85": None} for w in WAYS},
    3622:def test_idle_causes_share_only_changes_with_the_split() -> None:
    3627:    assert _views(changes)["lead"]["idle_causes"] == {
    3632:    assert _views(_without_causes(changes))["lead"]["idle_causes"] == {}
    3643:        " Idle by cause (of 2): a decision 28%, the person asked 18%, the gate running 16%, "
    3648:    assert plain["idle_causes"] == {}
    3649:    before = {k: v for k, v in plain.items() if k != "idle_causes"}
    3651:    assert "Idle by cause" not in sdlc.retro._lead_text(plain)
    8255:    assert lead["idle_causes"]["decide"] == {"share": 0.24, "changes": 2}
    8256:    assert lead["idle_causes"]["pool"] == {"share": 0.3, "changes": 1}
    8257:    assert lead["idle_causes"]["memory"] == {"share": 0.2, "changes": 1}
    8261:    assert "pool" not in alone["idle_causes"] and alone["idle_causes"]["decide"]["changes"] == 1

### Call 32

Command:
    sed -n 3600,3655p tests/test_retro.py; sed -n 8230,8268p tests/test_retro.py
Exit: 0
Output:
               "idle_slot": 1, "idle_rest": 10, "ready_wait": 40, "wait_checks": 10, "wait_asked": 10,
               "wait_train": 0, "wait_slot": 10, "wait_rest": 10}  # fmt: skip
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

### Call 33

Command:
    cat >> tests/test_retro.py <<'EOF'


    # ---------------------------------------------------------------- 692: holds and stalls


    def test_holds_and_stalls_are_shared_over_the_lines_that_carry_them() -> None:
        """692: a line from before 692 is still split; `hold` and `stall` are each shared over the
        lines that carry them, by their report names, in the sentence and the table of shares, each
        with its count of changes."""
        old = {"lead": 100, "idle": 30, "idle_decide": 10, "idle_asked": 5, "idle_gate": 4,
               "idle_slot": 1, "idle_rest": 10}  # fmt: skip
        held = {"lead": 100, "idle": 40, "idle_decide": 2, "idle_asked": 2, "idle_pool": 0,
                "idle_memory": 0, "idle_gate": 2, "idle_slot": 0, "idle_hold": 20, "idle_stall": 10,
                "idle_rest": 4}  # fmt: skip
        stalled = {"lead": 100, "idle": 20, "idle_decide": 0, "idle_asked": 0, "idle_pool": 0,
                   "idle_memory": 0, "idle_gate": 0, "idle_slot": 0, "idle_stall": 15,
                   "idle_rest": 5}  # fmt: skip
        changes = [_led("001-a", 2, "factory", old), _led("002-b", 2, "factory", held),
                   _led("003-c", 2, "factory", stalled)]  # fmt: skip
        lead = _views(changes)["lead"]
        assert lead["idle_causes"]["hold"] == {"share": 0.5, "changes": 1}
        assert lead["idle_causes"]["stall"] == {"share": 0.42, "changes": 2}
        assert lead["idle_causes"]["decide"]["changes"] == 3
        assert sdlc.retro.IDLE_NAMES["hold"] == "held on another change"
        assert sdlc.retro.IDLE_NAMES["stall"] == "a step nothing took"
        template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
        text = sdlc.retro.render_report(template, {"process": _views(changes)})
        assert "held on another change 50% (of 1), a step nothing took 42% (of 2)" in text, text
        assert set(sdlc.retro.IDLE_NAMES) == set(sdlc.metrics.IDLE_CAUSES)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "holds_and_stalls" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'hold'
    1 failed, 487 deselected in 0.65s

### Call 34

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''# What a factory change's idle time went on (`metrics.IDLE_CAUSES`, 343), as the report names
    # each: a decision, never "the person", since under autopilot the answer is autopilot's.
    IDLE_NAMES = {
        "decide": "a decision", "asked": "the person asked", "pool": "the machine's slots",
        "memory": "memory", "gate": "the gate running", "slot": "a gate slot", "rest": "the rest",
    }  # fmt: skip'''
    assert old in s
    s=s.replace(old,'''# What a factory change's idle time went on (`metrics.IDLE_CAUSES`, 343, 692), as the report
    # names each: a decision, never "the person", since under autopilot the answer is autopilot's.
    IDLE_NAMES = {
        "decide": "a decision", "asked": "the person asked", "pool": "the machine's slots",
        "memory": "memory", "gate": "the gate running", "slot": "a gate slot",
        "hold": "held on another change", "stall": "a step nothing took", "rest": "the rest",
    }  # fmt: skip''')
    s=s.replace('''# The fields that make a line's `idle` split (343's five): `idle_pool` and `idle_memory` (359)
    # came later, so a line without them is still split, and their shares are taken over the lines
    # that carry them.''','''# The fields that make a line's `idle` split (343's five): `idle_pool` and `idle_memory` (359),
    # and `idle_hold` and `idle_stall` (692), came later, so a line without them is still split, and
    # their shares are taken over the lines that carry them.''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py tests/test_tune.py 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_every_path_a_record_reader_shows_is_in_the_batch
    1 failed, 500 passed in 154.64s (0:02:34)

### Call 35

Command:
    uv run --group dev pytest -q tests/test_retro.py -k test_every_path_a_record_reader_shows_is_in_the_batch 2>&1 | grep -E "^E" | head; grep -n "def test_every_path_a_record_reader_shows_is_in_the_batch" -A30 tests/test_retro.py | head -45
Exit: 0
Stages: 0 0
Output:
    9031-            if isinstance(arg, ast.Call) and isinstance(arg.func, ast.Attribute):
    9032-                arg = arg.func.value  # `NAME.as_posix()`
    9033-            if isinstance(arg, ast.Name) and arg.id.isupper():
    9034-                named.add(arg.id)
    9035-    assert len(named) >= 10, named
    9036-    assert named - set(sdlc.retro.RECORD_NAMES) == {"NEVER_RAN"}
    9037-    paths = sdlc.retro._record_paths()
    9038-    assert sdlc.FINDINGS in paths and len(paths) == len(set(paths))
    9039-
    9040-
    9041-def test_the_rules_are_read_in_one_batch(tmp_path: Path, monkeypatch) -> None:
    9042-    """672 R9: `_rules()` reads every kind's paths at the base branch and at the start in one
    9043-    `cat-file --batch`, and runs no `git show`."""
    9044-    root = _repo(tmp_path)
    9045-    (root / ".sdlc").mkdir(exist_ok=True)
    9046-    (root / ".sdlc" / "REVIEW.md").write_text("# Review\n\n## Checks\n\n- **One.** a.\n", "utf-8")
    9047-    _git(root, "add", "-A")
    9048-    _git(root, "commit", "-q", "-m", "review")
    9049-    start = _git(root, "rev-parse", "HEAD")
    9050-    cfg = sdlc.load_config(root)[0]

### Call 36

Command:
    grep -n "^RECORD_NAMES" -A12 scripts/retro.py; grep -n "idle_waits" scripts/retro.py | head
Exit: 0
Stages: 1 0
Output:
    1442:RECORD_NAMES = (
    1443-    "DECISION_FILE", "LEDGER_FILE", "CONFLICTS", "COSTS", "EJECTIONS", "MEND_CAUSES", "MENDED",
    1444-    "AUTOPILOT_NOTES", "LAND_STEP", "LAND_TRAIN", "STEP", "LAND_ACCEPT",
    1445-    "LAND_TIMES", "MACHINE_WAITS", "MACHINE_USE", "SPEC_DRAFT", "SPEC_SESSIONS", "HAND_GATE",
    1446-)  # fmt: skip
    1447-
    1448-
    1449-def _record_paths() -> list[str]:
    1450-    """`RECORD_NAMES`' paths relative to a change's folder, with `findings.md`."""
    1451-    named = [getattr(sdlc.run_records, n) for n in RECORD_NAMES]
    1452-    return [*(p if isinstance(p, str) else p.as_posix() for p in named), sdlc.FINDINGS]
    1453-
    1454-

### Call 37

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''    "LAND_TIMES", "MACHINE_WAITS", "MACHINE_USE", "SPEC_DRAFT", "SPEC_SESSIONS", "HAND_GATE",
    )  # fmt: skip'''
    s=s.replace(old,'''    "LAND_TIMES", "MACHINE_WAITS", "MACHINE_USE", "SPEC_DRAFT", "SPEC_SESSIONS", "HAND_GATE",
        "HELD",
    )  # fmt: skip''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "record_reader or batch or holds_and_stalls" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ...........                                                              [100%]
    11 passed, 477 deselected in 10.99s

### Call 38

Command:
    grep -n "splits \`idle\` the same way" docs/REFERENCE.md; n=$(grep -n "splits \`idle\` the same way" docs/REFERENCE.md | cut -d: -f1); sed -n "$((n-2)),$((n+22))p" docs/REFERENCE.md
Exit: 0
Output:
    `idle_asked` (a question naming the change, while it waited for your answer), `idle_pool` and
    `idle_memory` (a step waiting for the machine's slots, or for cores when admitted by measured fit,
    or for memory, from the branch's
    `runs/machine-waits.jsonl`), `idle_gate` (the round gates running, the `Seconds:` lines of
    `build/round-<N>.gate.md` for the rounds up to the one that made it ready), `idle_slot` (their
    `Waited:` lines, for a change whose branch has no `runs/machine-waits.jsonl`: with it, those waits
    are the rows', so none counts twice) and `idle_rest`, the minutes the others leave, so they add up
    to `idle`. The rest is time between steps, a park, and nights:
    nothing is guessed from the clock. A change built by hand, one with no events, or one timed from
    transcripts or git gets none of them, and a `Close` commit without them is unsplit, never an idle
    of 0. When reading the records for it fails, the line is still written without them, and
    `Sdlc-Coverage` gains `idle_split=failed`. The retrospective gives each cause's share of `idle`
    over the changes whose line carries the fields every idle split has had, `idle_decide`,
    `idle_asked`, `idle_gate`, `idle_slot` and `idle_rest` (`process.lead.idle_causes`), `idle_pool`'s
    and `idle_memory`'s over the lines that carry them, and the report names them after the ready
    wait's. A row of `runs/machine-waits.jsonl` holds the seconds its step waited under each
    cause, not when: close lays its span out as the slots' wait first, then memory's, in proportion.
    The retrospective's pipeline also reads those rows as recorded (`pipeline.machine`): each step's
    waits and the spread of their seconds, the seconds by cause, whether the slots or memory dominate,
    and the seconds per factory change, the evidence for sizing `[machine] slots`.

### Call 39

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''are the rows', so none counts twice) and `idle_rest`, the minutes the others leave, so they add up
    to `idle`. The rest is time between steps, a park, and nights:
    nothing is guessed from the clock.'''
    assert old in s
    s=s.replace(old,'''are the rows', so none counts twice), `idle_hold` (the change held on another, from
    `runs/held.md`'s `SINCE:` to its `RELEASED:`, or, a plain hold, to the next run's start; left out
    with no readable `SINCE:`), `idle_stall` (a step owed that nothing took: each gap between runs
    still longer than ten minutes, what `status` and the board call stalled, once the causes before it
    and the gates' and checks' runs in `runs/machine-use.jsonl` are out, counted whole less them) and
    `idle_rest`, the minutes the others leave, so they add up to `idle`. The two late ones claim only
    what the causes before them leave, the hold before the stall, so every older cause keeps its
    minutes. A stall can't say why nothing took the step: whether the session was closed, asleep or out
    of its usage limit. The rest is the ordinary handoff between steps, ten minutes or less, and a
    park: nothing is guessed from the clock.''')
    old2='''`idle_asked`, `idle_gate`, `idle_slot` and `idle_rest` (`process.lead.idle_causes`), `idle_pool`'s
    and `idle_memory`'s over the lines that carry them,'''
    assert old2 in s
    s=s.replace(old2,'''`idle_asked`, `idle_gate`, `idle_slot` and `idle_rest` (`process.lead.idle_causes`), `idle_pool`'s,
    `idle_memory`'s, `idle_hold`'s and `idle_stall`'s over the lines that carry them, each with its count,''')
    open(p,'w').write(s)

    p='scripts/metrics.py'
    s=open(p).read()
    old='''hold those waits) and `idle_rest`, the minutes the others leave, so they add up to `idle`. Close
    writes all of them or none; a `Close` commit without them is unsplit, never an idle of 0, and one
    from before 359 carries the five but `idle_pool` and `idle_memory`.'''
    assert old in s
    s=s.replace(old,'''hold those waits), `idle_hold` (held on another change, `runs/held.md`'s `SINCE:` to its
    `RELEASED:` or a plain hold's next run, from 692; left out with no readable `SINCE:`),
    `idle_stall` (a gap between runs still longer than `STALL_MINUTES` once the causes before it and
    the gates' and checks' runs are out, from 692; left out with no run times), each of the two
    claiming only what the causes before them leave, and `idle_rest`, the minutes the others leave, so
    they add up to `idle`. Close writes all of them or none; a `Close` commit without them is unsplit,
    never an idle of 0, one from before 359 carries the five but `idle_pool` and `idle_memory`, and one
    from before 692 neither `idle_hold` nor `idle_stall`.''')
    s=s.replace('''    idle_split(first, ready, intervals, timed, gate, slot) -> dict   `idle`'s seconds by cause''','''    idle_split(first, ready, intervals, timed, gate, slot, stall_after=None, busy=())
                                                      -> dict   `idle`'s seconds by cause''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_metrics.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 98%]
    .....                                                                    [100%]
    293 passed in 3.71s

### Call 40

Command:
    sed -i '' 's/`idle_stall` (a gap between runs still longer than `STALL_MINUTES` once/`idle_stall` (a gap between runs still longer than `run_records.STALL_MINUTES` once/' scripts/metrics.py 2>/dev/null; grep -n "run_records.STALL_MINUTES" scripts/metrics.py; git grep -n "idle_memory\|idle_rest\|idle_slot" -- docs README.md plugins/factory/README.md guide scripts/*.py plugins/factory/scripts | grep -v "^scripts/metrics.py\|^docs/REFERENCE.md:38[34]"
Exit: 0
Stages: 0 0
Output:
    189:`idle_stall` (a gap between runs still longer than `run_records.STALL_MINUTES` once the causes before it and
    docs/REFERENCE.md:3851:`idle_rest`, the minutes the others leave, so they add up to `idle`. The two late ones claim only
    docs/REFERENCE.md:3860:`idle_asked`, `idle_gate`, `idle_slot` and `idle_rest` (`process.lead.idle_causes`), `idle_pool`'s,
    docs/REFERENCE.md:3861:`idle_memory`'s, `idle_hold`'s and `idle_stall`'s over the lines that carry them, each with its count, and the report names them after the ready
    plugins/factory/README.md:818:  `idle_pool` and `idle_memory`, and the retrospective reports them by step and by cause. None of
    scripts/retro.py:2677:# The fields that make a line's `idle` split (343's five): `idle_pool` and `idle_memory` (359),
    [This command modified 1 file you've previously read: scripts/metrics.py. Call Read before editing.]

### Call 41

Command:
    ls scripts/metrics.py*; sed -n 183,196p scripts/metrics.py; sed -n 3856,3864p docs/REFERENCE.md; sed -n 810,822p plugins/factory/README.md
Exit: 0
Output:
    `Sdlc-Coverage` gains `idle_split=failed`. The retrospective gives each cause's share of `idle`
    over the changes whose line carries the fields every idle split has had, `idle_decide`,
    `idle_asked`, `idle_gate`, `idle_slot` and `idle_rest` (`process.lead.idle_causes`), `idle_pool`'s,
    `idle_memory`'s, `idle_hold`'s and `idle_stall`'s over the lines that carry them, each with its count, and the report names them after the ready
    wait's. A row of `runs/machine-waits.jsonl` holds the seconds its step waited under each
    cause, not when: close lays its span out as the slots' wait first, then memory's, in proportion.
    The retrospective's pipeline also reads those rows as recorded (`pipeline.machine`): each step's
      an approving yes, `paused · asks when they land` for any other hold, `lands after` for a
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

### Call 42

Command:
    sed -n 822,835p plugins/factory/README.md; grep -n "held.md" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
      their peak memory over its wall time, from the operating system's own accounting
      (`getrusage(RUSAGE_CHILDREN)`), beside the share it was given (`SDLC_CPUS`), the weight it took
      and the weight its caller held. A landing's build is its own step, `build`. The CPU is a lower
      bound (a process orphaned by a timeout, or left in the background, isn't counted), the peak is
      the largest single process's, never a sum across workers, and an agent session's row covers the
      commands it ran. Per command, each Bash call but a slot-free read or a remote check adds a `command` row
      and a UI review's screenshots a
      `shots` row, a remote gate (`round_remote`, `land_remote`, `bisect_remote`) a `remote-gate`
      row (never a `gate` one, so it never
      sizes a gate that runs here), and the session's own `agent` row records weight 0, with the weight its commands
      take as the weight its caller held; its CPU still includes its commands', which their rows count
      again. Where the platform has no such accounting (Windows) no row is written, nor in
      a change with no `runs/` folder: a `check` on a change built by hand leaves it as it was. Close
      sums the rows by step into `Sdlc-Use` lines, and the retrospective reports, by step, the cores
    87:--approves build --run <digest>`, which sets `depends_on:` in place and writes `runs/held.md`
    1501:  runs/held.md                  HELD: the changes a hold waits on, then SINCE: when, and KINDS:
    2189:overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live

### Call 43

Command:
    sed -n 835,840p plugins/factory/README.md; sed -n 1498,1506p plugins/factory/README.md
Exit: 0
Output:
      sums the rows by step into `Sdlc-Use` lines, and the retrospective reports, by step, the cores
      used against the share given and the slots held: the evidence for sizing `[machine] slots`.
      To put a change's waiting steps (its gates and agent sessions, or per command its agents'
      commands) ahead of other changes' `normal`
      ones, run this from a terminal in the repo (its main checkout or the change's worktree), and the
      same with `--clear` added to take the mark away:
                                    record is, removed by the next attempt that isn't busy; or
                                    PARKED: agent, an agent step's under memory held outside the
                                    factory, removed as its session starts
      runs/held.md                  HELD: the changes a hold waits on, then SINCE: when, and KINDS:
                                    each one's kind, dependency or overlap (none before 650); for
                                    a hold whose yes approved the run, APPROVES: build or spec, RUN: its
                                    digest and SEEN: every overlap the yes was told the train
                                    absorbs, the same code included (a new overlap stops nothing:
                                    a release reads only a new depends_on: wait), vouched, and

### Call 44

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    old='''  sums the rows by step into `Sdlc-Use` lines, and the retrospective reports, by step, the cores
      used against the share given and the slots held: the evidence for sizing `[machine] slots`.'''
    assert old in s
    s=s.replace(old,'''  sums the rows by step into `Sdlc-Use` lines, and the retrospective reports, by step, the cores
      used against the share given and the slots held: the evidence for sizing `[machine] slots`.
      Close also leaves the spans of its `gate`, `check` and `remote-gate` rows out of `idle_stall`,
      and reads `runs/held.md`'s `SINCE:` and `RELEASED:` into `idle_hold`.''')
    open(p,'w').write(s)

    p='scripts/metrics.py'
    s=open(p).read()
    old='''hold those waits), `idle_hold` (held on another change, `runs/held.md`'s `SINCE:` to its
    `RELEASED:` or a plain hold's next run, from 692; left out with no readable `SINCE:`),
    `idle_stall` (a gap between runs still longer than `run_records.STALL_MINUTES` once the causes before it and
    the gates' and checks' runs are out, from 692; left out with no run times), each of the two
    claiming only what the causes before them leave, and `idle_rest`, the minutes the others leave, so
    they add up to `idle`. Close writes all of them or none; a `Close` commit without them is unsplit,
    never an idle of 0, one from before 359 carries the five but `idle_pool` and `idle_memory`, and one
    from before 692 neither `idle_hold` nor `idle_stall`. When reading the records for
    it fails,'''
    assert old in s
    s=s.replace(old,'''hold those waits), `idle_hold` (held on another change, `runs/held.md`'s `SINCE:` to its
    `RELEASED:` or a plain hold's next run, from 692; left out with no readable `SINCE:`),
    `idle_stall` (a gap between runs still longer than `run_records.STALL_MINUTES` once the causes
    before it and the gates' and checks' runs are out, from 692; left out with no run times), each of
    the two claiming only what the causes before them leave, and `idle_rest`, the minutes the others
    leave, so they add up to `idle`. Close writes all of them or none; a `Close` commit without them is
    unsplit, never an idle of 0, one from before 359 carries the five but `idle_pool` and
    `idle_memory`, and one from before 692 neither `idle_hold` nor `idle_stall`. When reading the
    records for it fails,''')
    open(p,'w').write(s)

    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''`idle_asked`, `idle_gate`, `idle_slot` and `idle_rest` (`process.lead.idle_causes`), `idle_pool`'s,
    `idle_memory`'s, `idle_hold`'s and `idle_stall`'s over the lines that carry them, each with its count, and the report names them after the ready
    wait's.'''
    assert old in s
    s=s.replace(old,'''`idle_asked`, `idle_gate`, `idle_slot` and `idle_rest` (`process.lead.idle_causes`),
    `idle_pool`'s, `idle_memory`'s, `idle_hold`'s and `idle_stall`'s over the lines that carry them,
    each with its count, and the report names them after the ready wait's.''')
    open(p,'w').write(s)
    EOF
    git grep -n "seven causes\|IDLE_CAUSES\|idle by cause\|Idle by cause" -- docs README.md plugins guide skills | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 45

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests; uv run --group dev pytest -q tests/test_metrics.py tests/test_modules.py -k "idle or hold or stall or reference or documented or pure" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    195 | records for it fails, the line is written without them and `Sdlc-Coverage` gains `idle_split=failed`. Rounded
        |                                                                                                     ^^^^^^^^^
    196 | cumulatively, each field the minutes its running total adds. `LEAD_PARTS` never holds a cause
    197 | field, so the shares count `idle` and `ready_wait` once.
        |

    E501 Line too long (104 > 100)
        --> tests/test_modules.py:3471:101
         |
    3469 |     def use(step: str, kind: str, since: str, until: str) -> str:
    3470 |         return json.dumps({"step": step, "kind": kind, "since": f"2026-10-01T{since}:00Z",
    3471 |                            "until": f"2026-10-01T{until}:00Z", "wall": 1, "cpu": 1}) + "\n"  # fmt: skip
         |                                                                                                     ^^^^
    3472 |
    3473 |     rows = "".join([
         |

    Found 3 errors.
    ......................................................................   [100%]
    70 passed, 439 deselected in 2.43s

### Call 46

Command:
    python3 - <<'EOF'
    import re
    p='scripts/closing.py'
    s=open(p).read()
    s=s.replace('''    timed = {"decide": waits["decide"], "asked": _asked(events), "pool": waits["pool"],
                 "memory": waits["memory"], **({"hold": waits["hold"]} if "hold" in waits else {})}  # fmt: skip''','''    timed = {"decide": waits["decide"], "asked": _asked(events), "pool": waits["pool"],
                 "memory": waits["memory"]}  # fmt: skip
        if "hold" in waits:
            timed["hold"] = waits["hold"]''')
    open(p,'w').write(s)
    p='scripts/metrics.py'
    s=open(p).read()
    s=s.replace('''`idle_memory`, and one from before 692 neither `idle_hold` nor `idle_stall`. When reading the
    records for it fails, the line is written without them and `Sdlc-Coverage` gains `idle_split=failed`. Rounded
    cumulatively, each field the minutes its running total adds.''','''`idle_memory`, and one from before 692 neither `idle_hold` nor `idle_stall`. When reading the
    records for it fails, the line is written without them and `Sdlc-Coverage` gains
    `idle_split=failed`. Rounded cumulatively, each field the minutes its running total adds.''')
    open(p,'w').write(s)
    p='tests/test_modules.py'
    s=open(p).read()
    s=s.replace('''        return json.dumps({"step": step, "kind": kind, "since": f"2026-10-01T{since}:00Z",
                               "until": f"2026-10-01T{until}:00Z", "wall": 1, "cpu": 1}) + "\\n"  # fmt: skip''','''        row = {"step": step, "kind": kind, "since": f"2026-10-01T{since}:00Z",
                   "until": f"2026-10-01T{until}:00Z", "wall": 1, "cpu": 1}  # fmt: skip
            return json.dumps(row) + "\\n"''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 1
Output:
    E501 Line too long (122 > 100)
       --> scripts/metrics.py:196:101
        |
    194 | `idle_memory`, and one from before 692 neither `idle_hold` nor `idle_stall`. When reading the
    195 | records for it fails, the line is written without them and `Sdlc-Coverage` gains
    196 | `idle_split=failed`. Rounded cumulatively, each field the minutes its running total adds. `LEAD_PARTS` never holds a cause
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^
    197 | field, so the shares count `idle` and `ready_wait` once.
        |

    Found 1 error.

### Call 47

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    242 files already formatted

### Call 48

Command:
    uv run --group dev ruff check -q scripts/run_records.py >/dev/null; uv run --group dev pytest -q tests/test_modules.py::test_idle_waits_read_a_holds_span 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: HELD: 674
    E             SINCE: 2026-10-01T10:00:00Z
    E             KINDS: 674 dependency
    E             APPROVES: build

### Call 49

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_idle_waits_read_a_holds_span tests/test_modules.py::test_idle_waits_read_the_gates_and_checks_spans 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
            its times is passed over."""
    E       AssertionError: {'decide': [], 'gate': 0.0, 'slot': 0.0, 'pool': [], ...}
    E       assert [(datetime.da...imezone.utc))] == [(datetime.da...imezone.utc))]
    E

### Call 50

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_idle_waits_read_the_gates_and_checks_spans tests/test_metrics.py::test_a_stall_is_a_gap_longer_than_ten_minutes 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'decide': 0.0, 'asked': 0.0, 'pool': 0.0, 'memory': 0.0, ...}
    E       assert ('hold' not in {'decide': 0.0, 'asked': 0.0, 'pool': 0.0, 'memory': 0.0, ...} and (1260.0, 0.0) == (660, 600)
    E
    E         At index 0 diff: 1260.0 != 660

### Call 51

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_a_stall_is_a_gap_longer_than_ten_minutes tests/test_metrics.py::test_idle_split_names_holds_and_stalls 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'decide': 0.0, 'asked': 0.0, 'pool': 0.0, 'memory': 0.0, ...}
    E       assert (2400.0, 6000.0, 0.0) == (2400, 2400, 3600)
    E
    E         At index 1 diff: 6000.0 != 2400

### Call 52

Command:
    uv run --group dev pytest -q tests/test_metrics.py::test_a_stall_is_a_gap_longer_than_ten_minutes tests/test_metrics.py::test_idle_split_names_holds_and_stalls 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_metrics.py::test_a_stall_is_a_gap_longer_than_ten_minutes
    FAILED tests/test_metrics.py::test_idle_split_names_holds_and_stalls - Assert...
    2 failed in 0.09s

### Call 53

Command:
    sed -n 2212,2232p scripts/metrics.py
Exit: 0
Output:
        longer than `stall_after` once every claimed instant and `busy`'s spans (the gates' and
        checks' runs) are out, counted whole less them and capped at what is left, and left out
        without either; and `rest`, the remainder, so they add up to `idle` exactly."""
        agents = _union((max(s, first), min(e, ready)) for s, e in intervals)
        late = ("hold",) if "hold" in timed else ()
        stalls = stall_after is not None and bool(agents)
        kept = (*late, *(("stall",) if stalls else ()))
        out = dict.fromkeys((c for c in IDLE_CAUSES if c not in ("hold", "stall") or c in kept), 0.0)
        gaps = _without([(first, ready)], agents)
        left = max(0.0, (ready - first).total_seconds() - _length(agents))
        taken = [list(s) for s in agents]
        out.update(_claim(first, ready, timed, IDLE_TIMED, taken))
        left -= sum(out[c] for c in IDLE_TIMED)
        for cause, seconds in (("gate", gate), ("slot", slot)):
            out[cause] = min(max(0.0, float(seconds)), left)
            left -= out[cause]
        for cause, seconds in _claim(first, ready, timed, late, taken).items():
            out[cause] = min(seconds, max(0.0, left))
            left -= out[cause]
        if stalls:

### Call 54

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "hold or stall" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'decide': 900.0, 'asked': 0.0, 'pool': 0.0, 'memory': 0.0, ...}
    E       assert (2400.0, 0.0, 0.0) == (0, 0, 0)
    E
    E         At index 0 diff: 2400.0 != 0
    E         Use -v to get more diff
    1 failed, 7 passed, 285 deselected in 0.49s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "hold or stall" 2>&1 | tail -1; uv run --group dev pytest -q tests/test_archive.py::test_close_splits_holds_and_stalls_from_the_branch 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    8 passed, 285 deselected in 0.05s
    E       AssertionError: Sdlc-Lead: lead=240 queued=60 agents=85 idle=15 idle_decide=5 idle_asked=3 idle_pool=0 idle_memory=0 idle_gate=2 idle_slot=1 idle_stall=0 idle_rest=4 ready_wait=20 wait_checks=0 wait_asked=0 wait_train=0 wait_pool=0
    E       assert {'idle_decide...mory': 0, ...} == {'idle_decide...mory': 0, ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Differing items:

### Call 56

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_close_splits_holds_and_stalls_from_the_branch 2>&1 | tail -1; uv run --group dev pytest -q tests/test_retro.py::test_holds_and_stalls_are_shared_over_the_lines_that_carry_them 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    1 passed in 0.62s
    E       AssertionError: assert 'a stall' == 'a step nothing took'
    E
    E         - a step nothing took

### Call 57

Command:
    git diff --stat; uv run --group dev pytest -q tests/test_retro.py::test_holds_and_stalls_are_shared_over_the_lines_that_carry_them tests/test_modules.py -k "hold or busy or gates_and_checks or idle" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
     docs/REFERENCE.md         | 19 +++++++----
     plugins/factory/README.md |  2 ++
     scripts/closing.py        | 12 +++++--
     scripts/metrics.py        | 74 +++++++++++++++++++++++++++++++++---------
     scripts/retro.py          | 14 ++++----
     scripts/run_records.py    | 32 ++++++++++++++++--
     tests/test_archive.py     | 54 +++++++++++++++++++++++++++++--
     tests/test_metrics.py     | 82 ++++++++++++++++++++++++++++++++++++++++++++---
     tests/test_modules.py     | 50 ++++++++++++++++++++++++++++-
     tests/test_retro.py       | 29 +++++++++++++++++
     10 files changed, 327 insertions(+), 41 deletions(-)
    56 passed, 161 deselected in 2.11s

### Call 58

Command:
    mkdir -p /tmp/692-measure && cat > /tmp/692-measure/measure.py <<'EOF'
    import importlib.util, subprocess, sys
    from datetime import timedelta
    root = sys.argv[1]
    def load(n):
        s = importlib.util.spec_from_file_location(n, f"{root}/scripts/{n}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
    metrics, rr = load("metrics"), load("run_records")
    def git(*a):
        r = subprocess.run(["git", "-C", root, *a], capture_output=True, text=True, encoding="utf-8")
        return r.stdout if r.returncode == 0 else None
    commits = git("log", "--first-parent", "--since=2026-12-24", "--format=%H %s", "HEAD").splitlines()
    old_rest = new_rest = hold = stall = 0.0; n = 0; held_n = stall_n = 0; recorded = 0
    for line in commits:
        sha, subj = line.split(" ", 1)
        if not subj.startswith("Close "): continue
        name = subj.split()[1]; parent = f"{sha}^1"; folder = f".sdlc/work/{name}"
        show = lambda rel: git("show", f"{parent}:{folder}/{rel}")
        def listing(rel):
            out = git("ls-tree", "-r", "--name-only", parent, f"{folder}/{rel}") or ""
            return "\n".join(p[len(folder)+1:] for p in out.splitlines())
        timed_rows = rr.timed_rows(show(rr.COSTS.as_posix()) or "")
        if not timed_rows: continue
        sinces = rr.land_sinces(show(rr.LAND_TIMES.as_posix()) or "")
        landing = min(sinces) if sinces else None
        done = [r for r in timed_rows if r[2] == "approver" and (landing is None or r[0] < landing)]
        if not done: continue
        first, ready = min(r[0] for r in timed_rows), max(done)[1]
        intervals = [r[:2] for r in timed_rows]
        w = rr.idle_waits(show, listing, ready)
        t = {k: w[k] for k in ("decide", "pool", "memory")}
        old = metrics.idle_split(first, ready, intervals, t, w["gate"], w["slot"])
        t2 = {**t, **({"hold": w["hold"]} if "hold" in w else {})}
        new = metrics.idle_split(first, ready, intervals, t2, w["gate"], w["slot"], rr.STALL_MINUTES * 60, w["busy"])
        msg = git("show", "-s", "--format=%B", sha)
        if "idle_rest=" in msg: recorded += 1
        n += 1; old_rest += old["rest"]; new_rest += new["rest"]
        hold += new.get("hold", 0); stall += new.get("stall", 0)
        held_n += bool(new.get("hold")); stall_n += bool(new.get("stall"))
    print(f"changes {n} (lines with idle_rest recorded: {recorded})")
    print(f"old rest {old_rest/60:.0f} min; new rest {new_rest/60:.0f} min ({new_rest/old_rest:.0%} of old)")
    print(f"hold {hold/60:.0f} min over {held_n}; stall {stall/60:.0f} min over {stall_n}")
    EOF
    cd <path-to-clone>/.claude/worktrees/692-idle-names-holds-and-stalls && uv run --quiet --with python-frontmatter python3 -I /tmp/692-measure/measure.py "$PWD" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    changes 135 (lines with idle_rest recorded: 135)
    old rest 9252 min; new rest 394 min (4% of old)
    hold 3209 min over 12; stall 5648 min over 33

### Call 59

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 692 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 90.596 tests/test_release_pull_request.py
    remote-gate-time 17.853 tests/test_retro_hosts.py
    remote-gate-time 0.387 tests/test_risk.py
    remote-gate-time 3.277 tests/test_ship_marker.py
    remote-gate-time 3.721 tests/test_ship_rounds.py
    remote-gate-time 22.925 tests/test_stage_lifecycle.py
    remote-gate-time 6.994 tests/test_static_gate.py
    remote-gate-time 17.837 tests/test_train_lifecycle.py
    remote-gate-time 3.076 tests/test_tune.py
    remote-gate-time 4.698 tests/test_unrun.py
    remote-gate-time 3.484 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait - AssertionError: assert {'lead': 240,...dle': 15, ...} == {'lead': 240,...dle': 15, ...}
    Remote gate red (red at gate (3): pytest): run 52755625255

### Call 60

Command:
    uv run --group dev pytest -q tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait 2>&1 | grep -E "^E" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'lead': 240,...dle': 15, ...} == {'lead': 240,...dle': 15, ...}
    E
    E         Omitting 14 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'idle_stall': 0}
    E         Use -v to get more diff

### Call 61

Command:
    grep -n "def test_close_splits_a_factory_changes_ready_wait" -A40 tests/test_archive.py | grep -n "idle_" 
Exit: 0
Stages: 0 0
Output:
    24:2792-        "idle_decide": 0, "idle_asked": 0, "idle_gate": 0, "idle_slot": 0, "idle_rest": 15,
    25:2793-        "idle_pool": 0, "idle_memory": 0,

### Call 62

Command:
    sed -n 2790,2795p tests/test_archive.py
Exit: 0
Output:
            "source": "runs",
            # 343 R4: no answered run, round gate or dialog inside idle, so it is all the rest.
            "idle_decide": 0, "idle_asked": 0, "idle_gate": 0, "idle_slot": 0, "idle_rest": 15,
            "idle_pool": 0, "idle_memory": 0,
        }  # fmt: skip

### Call 63

Command:
    git grep -ln "idle_memory\": 0\|idle_rest\"" -- tests | head; uv run --group dev pytest -q tests/test_archive.py -n 4 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    tests/test_archive.py
    tests/test_retro.py
    238 passed in 25.94s

### Call 64

Command:
    uv run --group dev ruff format --check tests/test_archive.py && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 692 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    1 file already formatted

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 65

Command:
    git status --short; ls .sdlc/work/692-idle-names-holds-and-stalls/build 2>/dev/null
Exit: 1
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M scripts/closing.py
     M scripts/metrics.py
     M scripts/retro.py
     M scripts/run_records.py
     M tests/test_archive.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/

### Call 66

Command:
    git grep -n "idle_\|Idle by cause\|by cause" -- docs/FEATURES.md docs/PROCESS.md docs/CONTRIBUTING.md README.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

