# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a777c86a-4c28-46c5-851c-29f47f6415b9
Task: build

### Call 1

Command:
    ls .sdlc/work/308-ready-wait-cleared && cat .sdlc/work/308-ready-wait-cleared/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Logging trains into every ready change's folder.** That would keep the record in history, but a landing's yes would then write into changes it never named.
    - **`accept` granted in the build skill, or `accept --ready`.** A rule for `accept` would let the supervisor run a stage-test change's checks with no prompt and no read-only guard. A flag can't be told apart by a `Bash(...)` rule.
    - **The stricter bar: read-only list plus the approver's judgement** (a `land-checks`-like session at build). It is safer against a harmless-looking command, but adds a paid session per change and a new step for autopilot too. It is the per
    - **Sending a failed `precheck` back to the builder.** The intent asks that a failing change land as today, and the landing's review already handles a failure as stacked.
    - **Folding the causes into `LEAD_PARTS`.** The shares would then count `ready_wait` twice.

    ## Verification

    - `./check.sh` is green: ruff, formatting, pytest across cores, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_factory_loop.py tests/test_modules.py tests/test_feature_map.py tests/
    - `uv run --group dev pytest -q -m portable` passes, as CI's Windows job runs it.

    The person's, after landing:
    - The next factory change with acceptance checks reports them passed in the build's Step 4. Its landing question reads `its acceptance checks passed as shown, and run again as stacked`, and its `Close` commit's `Sdlc-Lead` carries the five
    - The next retrospective names each cause's share of "ready and waiting". It also compares Tier 1's median lead with Tier 2's again (2026-11-22-43's last question), which is for the person to read, not a check.

    ?? .sdlc/work/308-ready-wait-cleared/
    57d2a31f Update 2026-11-22-26
    cc1d17bc Retire 2026-11-21-7, 2026-12-04-61
    6b28d3ba Close 301-missing-verdict-mends

### Call 2

Command:
    ls -R .sdlc/work/308-ready-wait-cleared/runs && head -c 3000 .sdlc/work/308-ready-wait-cleared/runs/* ; ls plugins/factory/scripts scripts tests; wc -l scripts/metrics.py scripts/closing.py scripts/factory_records.py plugins/factory/scripts/*.py
Exit: 0
Output:
    test_skills.py
    test_suite_shape.py
    test_surface.py
    test_train.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py
        1957 scripts/metrics.py
        1386 scripts/closing.py
        1653 scripts/factory_records.py
        1938 plugins/factory/scripts/autopilot.py
         781 plugins/factory/scripts/evidence.py
        9512 plugins/factory/scripts/factory.py
        3877 plugins/factory/scripts/landing.py
         354 plugins/factory/scripts/parking.py
         501 plugins/factory/scripts/run_state.py
       21959 total

### Call 3

Command:
    grep -n "LEAD_PARTS\|def lead_trailer\|def lead_time\|ready_wait\|def parse_trailers\|Sdlc-Lead\|def _supervised\|waited" scripts/metrics.py | head -80
Exit: 0
Output:
    81:a typed reply, with the seconds the dialog waited: theirs, never the agent's. Every gate asks in a
    127:    lead_trailer(lead, source)                    -> line      `Sdlc-Lead`
    129:`Sdlc-Lead: lead=<m> queued=<m> agents=<m> idle=<m> ready_wait=<m> landing=<m> source=<word>`, in
    132:that span, `ready_wait` from ready to the landing (to the close with no landing) and `landing` from
    471:def _supervised(entries: list[dict], branch: str, ident: str, keep: list[bool]) -> None:
    984:                                        "waited": max(0.0, (ts - asked_at).total_seconds()),
    1157:        waited = stages[stage]
    1159:            waited["response"].append(gap)
    1167:        waited["blocked"] += blocked
    1168:        waited["away"] += gap - blocked
    1258:            start = event["ts"] - timedelta(seconds=event["waited"])
    1706:LEAD_PARTS = ("queued", "agents", "idle", "ready_wait", "landing")
    1709:def lead_time(
    1718:    (`LEAD_PARTS`): any of `first`, `ready` and `landing` may be None, and a part that needs one
    1744:        out["ready_wait"] = ((landing or closed) - ready).total_seconds()
    1750:def lead_trailer(lead: dict, source: str) -> str:
    1751:    """`lead_time()`'s parts as the `Sdlc-Lead` line: whole minutes and a source word only."""
    1752:    fields = {k: _minutes(lead[k]) for k in ("lead", *LEAD_PARTS) if k in lead}
    1753:    return f"Sdlc-Lead: {_pairs(fields)} source={_word(source)}"
    1912:def parse_trailers(body: str | None) -> dict | None:

### Call 4

Command:
    sed -n 100,145p scripts/metrics.py && sed -n 1690,1760p scripts/metrics.py && sed -n 1900,1957p scripts/metrics.py && grep -n "def _minutes\|def _pairs\|def _word" -A8 scripts/metrics.py
Exit: 0
Output:
    --
    1642:def _pairs(values: dict) -> str:
    1643-    return " ".join(f"{k}={v}" for k, v in values.items())
    1644-
    1645-
    1646-def trailers(summary: dict) -> list[str]:
    1647-    """The summary as `Sdlc-*` trailer lines: minutes and token counts as whole numbers."""
    1648-    clocks = ("elapsed", "agent", "response", "away", "blocked")
    1649-    head = {k: _minutes(v) if k in clocks else v for k, v in summary["totals"].items()}
    1650-    lines = [
    --
    1897:def _word_text(value: str) -> str:
    1898-    """Coverage is a short phrase: kept readable, but never a path."""
    1899-    return re.sub(r"[/~\\]", "-", value)
    1900-
    1901-
    1902-def _value(raw: str) -> object:
    1903-    if raw.isdigit():
    1904-        return int(raw)
    1905-    if raw == "-":

### Call 5

Command:
    grep -n "_lead_marks\|_lead_line\|lead_trailer\|lead_time" scripts/*.py plugins/factory/scripts/*.py
Exit: 0
Output:
    scripts/metrics.py:126:    lead_time(opened, closed, first, ready, landing, intervals) -> dict   seconds by part
    scripts/metrics.py:127:    lead_trailer(lead, source)                    -> line      `Sdlc-Lead`
    scripts/metrics.py:1709:def lead_time(
    scripts/metrics.py:1750:def lead_trailer(lead: dict, source: str) -> str:
    scripts/metrics.py:1751:    """`lead_time()`'s parts as the `Sdlc-Lead` line: whole minutes and a source word only."""
    scripts/closing.py:315:def _lead_marks(
    scripts/closing.py:318:    """`(first, ready, landing, intervals, source)` for `metrics.lead_time()`, from the first
    scripts/closing.py:369:def _lead_line(
    scripts/closing.py:390:        first, ready, landing, intervals, source = _lead_marks(
    scripts/closing.py:393:        parts = sdlc.metrics.lead_time(opened, datetime.now(UTC), first, ready, landing, intervals)
    scripts/closing.py:396:        return sdlc.metrics.lead_trailer(parts, source), None
    scripts/closing.py:439:    exception text for the person running close (`_lead_line()`), shown in close's report and
    scripts/closing.py:485:            lead, missing = _lead_line(main, branch, folder, text, way == "factory", events, errors)

### Call 6

Command:
    sed -n 280,500p scripts/closing.py
Exit: 0
Output:
            # Lead time, only for a change that lands: a dropped one never did.
            lead = None
            if sdlc.frontmatter_list(text, "stage") != ["dropped"]:
                errors: list[str] = []
                lead, missing = _lead_line(main, branch, folder, text, way == "factory", events, errors)
                if missing:
                    summary["coverage"] += f" {missing}"
                if errors:
                    summary["errors"] = errors
            # What ran underneath: Claude Code's versions and the models, from the events and the
            # factory roles' rows, and this plugin's version. A failure drops only this line.
            try:
                models = _agent_models(main, branch, folder).values()
                ran = sdlc.metrics.runtime_trailer(events, list(models), sdlc.plugin_version())
            except Exception:
                summary["coverage"] += " runtime=failed"
                ran = None
            spec = _spec_trailer(main, branch, folder, text, tier, summary)
            tail = [line for line in (lead, ran, spec) if line]
            return summary, sdlc.metrics.trailers(summary) + extra + tail

### Call 7

Command:
    sed -n 1,80p scripts/factory_records.py && grep -n "^def \|^[A-Z_]* = \|Waited" scripts/factory_records.py
Exit: 0
Output:
    1439:AUTOPILOT_STATE = "sdlc-factory-autopilot.json"
    1440:REPORTS = Path(".sdlc") / "reports"
    1442:AUTOPILOT_FILES = ("escalations", "summary")
    1444:RISK_OTHER = 1
    1445:AUTOPILOT_TIME = "%Y-%m-%dT%H:%M:%SZ"
    1448:def review_debt(state: dict) -> dict:
    1462:def change_risk(state: dict) -> dict:
    1487:def _stamp_ok(value: object) -> bool:
    1497:def autopilot_state(text: str) -> tuple[dict | None, str | None]:
    1551:SEEDS = REPORTS / "seeds"
    1552:SEED_ENTRY = "entry.md"
    1553:SEED_OPENED = "opened"
    1554:ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[[^\]]+\]")
    1555:DRAFT_TITLE_RE = re.compile(r"^# NNN — (.+?)\s*$", re.M)
    1556:ENTRY_TITLE_RE = re.compile(r"^##\s*\[[^\]]+\]\s*\[[^\]]+\]\s*(.*?)\s*$", re.M)
    1557:SEED_STATES = ("intent", "specifying", "waits", "undrafted")
    1560:def seed_entries(text: str) -> list[tuple[str, str]]:
    1572:def _draft_tier(text: str) -> str | None:
    1587:def seed_draft(folder: Path, now: float) -> dict | None:
    1646:def seed_drafts(home: Path, now: float) -> list[dict]:

### Call 8

Command:
    sed -n 1,140p tests/test_modules.py && grep -n "factory_records\|LAND_TIMES\|land_sinces" tests/test_modules.py
Exit: 0
Output:
    1040:    records = _load("factory_records_seeds", RECORDS_PY)
    1083:    records = _load("factory_records_pins", RECORDS_PY)
    1084:    factory = _load("factory_records_theirs", FACTORY_PY)
    1101:    compares, so none of `factory_records.py`'s copies drops out of the pin."""
    1102:    records = _load("factory_records_park_pins", RECORDS_PY)
    1138:    records = _load("factory_records_sub_lines", RECORDS_PY)
    1146:    records = _load("factory_records_reconsider", RECORDS_PY)
    1182:    records = _load("factory_records_park", RECORDS_PY)
    1189:    records = _load("factory_records_park_back", RECORDS_PY)
    1201:    records = _load("factory_records_cap", RECORDS_PY)
    1218:    records = _load("factory_records_gate", RECORDS_PY)
    1219:    factory = _load("factory_records_gate_theirs", FACTORY_PY)
    1232:    records = _load("factory_records_ask", RECORDS_PY)
    1233:    factory = _load("factory_records_ask_theirs", FACTORY_PY)
    1243:    records = _load("factory_records_spec", RECORDS_PY)
    1244:    factory = _load("factory_records_spec_theirs", FACTORY_PY)
    1253:    records = _load("factory_records_look", RECORDS_PY)
    1336:    """245 R13: the board's budgets and dollars are autopilot's own: `factory_records`' copies of
    1339:    records = _load("factory_records_band", RECORDS_PY)
    1398:    records = _load("factory_records_held", RECORDS_PY)

### Call 9

Command:
    sed -n 730,1100p tests/test_modules.py
Exit: 0
Output:
        """163 R6: each constant, regex and path the module shares with `factory.py` by name has the
        factory's value, so a copy added later under the factory's name is pinned with no new test."""
        records = _load("factory_records_pins", RECORDS_PY)
        factory = _load("factory_records_theirs", FACTORY_PY)
        shared = {
            name
            for name in set(vars(records)) & set(vars(factory))
            if not name.startswith("__") and _comparable(getattr(records, name))
        }
        assert {"LEDGER_RE", "STOPPED", "LAND_STEPS", "NO_DECISION", "REVIEWERS", "RENAMED",
                "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES"} <= shared, shared  # fmt: skip
        assert _shape(re.compile("a")) != _shape(re.compile("a", re.I)), "flags count"
        drift = sorted(
            name for name in shared if _shape(getattr(records, name)) != _shape(getattr(factory, name))
        )
        assert not drift, f"these differ from factory.py's: {drift}"


    def test_the_park_records_names_stay_pinned() -> None:
        """293 R4: the park record's names stay among those `test_every_shared_name_is_the_factorys`

### Call 10

Command:
    grep -n "def accept_build\|def cmd_accept\|def _record_land\|LAND_TIMES\|LAND_ACCEPT\|^STEPS\|TRAIN_STATE =\|def _vouch\|def vouched\|RECORDS_LEDGER =\|def read_only_command\|def _accept_state\|def _land_readiness\|def land_parts\|def land_shown\|def land_question\|def build_question\|def seed_question\|def _train_begin\|def _train_stop\|def _sdlc\b\|def _sdlc(" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2173:TRAIN_STATE = "sdlc-factory-train.json"
    plugins/factory/scripts/landing.py:2430:def _train_begin(
    plugins/factory/scripts/landing.py:2942:def _train_stop(main: Path, state: dict) -> int:
    plugins/factory/scripts/factory.py:1484:def build_question(start: dict, check: str | None, sensitive: list[str]) -> str:
    plugins/factory/scripts/factory.py:3474:def _record_land(
    plugins/factory/scripts/factory.py:3515:        with (folder / LAND_TIMES).open("a", encoding="utf-8", newline="\n") as f:
    plugins/factory/scripts/factory.py:3987:RECORDS_LEDGER = "sdlc-factory-records.jsonl"
    plugins/factory/scripts/factory.py:4018:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    plugins/factory/scripts/factory.py:4046:def vouched(root: Path, folder: Path, path: Path) -> bool:
    plugins/factory/scripts/factory.py:4057:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    plugins/factory/scripts/factory.py:5404:LAND_ACCEPT = Path("build") / "land-accept.md"
    plugins/factory/scripts/factory.py:5443:LAND_TIMES = Path("runs") / "land-times.jsonl"
    plugins/factory/scripts/factory.py:5510:STEPS = (
    plugins/factory/scripts/factory.py:7217:def _sdlc(args: list[str], cwd: Path, *, pinned: bool = False) -> tuple[int, dict | None, str]:
    plugins/factory/scripts/factory.py:7442:    return folder / LAND_ACCEPT
    plugins/factory/scripts/factory.py:7445:def accept_build(root: Path, folder: Path) -> str:
    plugins/factory/scripts/factory.py:7461:def cmd_accept(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:7733:# cost line, its step and the time of the step it left, `_record_land()`'s `LAND_TIMES`, a fresh
    plugins/factory/scripts/factory.py:7737:    COSTS, LAND_STEP, LAND_TIMES, Path("runs") / "builder.sessions",
    plugins/factory/scripts/factory.py:8405:def seed_question(

### Call 11

Command:
    sed -n 7380,7600p plugins/factory/scripts/factory.py
Exit: 0
Output:
        elif isinstance(found.get("note"), str) and CASES_RE.match(found["note"]):
            note = found["note"]
        else:
            why = "sdlc.py run-cases printed no note to write"
            return emit({**out, "note": None, "refusals": [why]}, 1)
        _note_line(folder, CASES_RE, note)
        return emit({**out, "note": note}, 1 if code else 0)


    @command(
        "cases",
        "run a change's skills' cases through sdlc.py run-cases; paid, never allowed",
        arg("id"),
        arg("--skip", metavar="WHY", help="the person declined the paid run: write why, run nothing"),
    )
    def cli_cases(root: Path, args) -> int:
        return cmd_cases(root, args.id, args.skip)


    def land_round(folder: Path) -> int:

### Call 12

Command:
    sed -n 1280,1330p plugins/factory/scripts/landing.py && sed -n 1494,1580p plugins/factory/scripts/landing.py && grep -n "def _tree_hashes" -A30 plugins/factory/scripts/factory.py
Exit: 0
Output:
    3888-    """Write `build/round-<N>.files`: a hash of every path the change touches as round `n`'s build
    3889-    left it, so the next round's reviewers read what the rework changed. A file in the change's
    3890-    folder, never a commit, a stash or anything under `.git/`."""
    3891-    folder, refusal = find_change(root, ident)
    3892-    if refusal:
    3893-        return emit({"refusals": [refusal]}, 1)
    3894-    if n < 1:
    3895-        return emit({"refusals": ["a round is 1 or more"]}, 1)
    3896-    base = _base(root)
    3897-    if base is None:
    3898-        return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
    3899-    lines = [f"{digest}  {p}\n" for p, digest in _tree_hashes(root, base).items()]
    3900-    path = snapshot_path(folder, n)
    3901-    path.parent.mkdir(parents=True, exist_ok=True)
    3902-    path.write_text("".join(lines), encoding="utf-8", newline="\n")
    3903-    rel = path.relative_to(root).as_posix()
    3904-    return emit({"change": folder.name, "snapshot": rel, "paths": len(lines)})
    3905-
    3906-
    3907-@command(

### Call 13

Command:
    grep -n "def _changed_paths" -A20 plugins/factory/scripts/factory.py | head -30 && sed -n 495,640p plugins/factory/scripts/landing.py
Exit: 0
Output:
            lines.append(
                f"  Impact: {impact} (its approver's)" if impact else "  Impact: none proposed"
            )
            lines += listed("Acceptance checks", [f"{k['name']}: {k['command']}" for k in c["checks"]])
            lines += listed("Person's steps", c.get("person") or [])
            if c["cases"]:
                scope = ", ".join(c["cases"]["scope"])
                lines.append(f"  Skills' cases (at most ${c['cases']['cap_usd']}): {scope}")
                lines += _cases_shown(c["cases"])
            disposed = [
                f"{u['text']} → {u['shown']}" if "bug" in u
                else f"{u['text']} → seed: {u['seed']}" if "seed" in u
                else f"{u['text']} → dropped: {u['dropped']}"
                for u in c["undone"]
            ]  # fmt: skip
            lines += listed("Undone notes", disposed)
            lines += listed("Assumed decisions to confirm", [_assumed_shown(d) for d in c["assumed"]])
            lines += listed("Settled by the approver",
                            [f"{d['id']}: {d['text']} ({d['reason']})"
                             for d in c.get("settled") or []])  # fmt: skip

### Call 14

Command:
    sed -n 640,700p plugins/factory/scripts/landing.py && sed -n 856,960p plugins/factory/scripts/landing.py
Exit: 0
Output:
        """The batch: the ready changes in `ready`'s order (or those named), at most `land.batch`, each
        with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
        whether it calls for the base branch's build (`build`, `build_due()`) and why any is left
        out, the question to ask (`land_question()`), the text the dialog shows beside it
        (`land_shown()`), and `clear`: true when no change in it has a signal, so
        the gate passes itself. Read-only."""
        cfg, warnings = factory.load_config(root)
        picked = [
            r
            for r in factory.parking.ready(root)
            if not idents or any(factory.names_change(r["change"], i) for i in idents)
        ]
        batch, left_out, over = [], [], []
        for r in picked:
            worktree = Path(r["worktree"])
            folder = worktree / factory.work_rel(worktree) / r["change"]
            pre, said = _preflight(folder, worktree)
            unreviewed = _unreviewed_at_test(worktree, folder, cfg)
            base = factory._base(worktree)
            kinds: list[str] = []

### Call 15

Command:
    sed -n 1,80p plugins/factory/scripts/run_state.py && grep -n "handback" plugins/factory/scripts/run_state.py
Exit: 0
Output:
                out += [f"{k['role']}: {k['change']}" for k in v["kept"] if k["change"] not in asked]
        return list(dict.fromkeys(out))


    def decision_preamble(folder: Path) -> bool:
        """Whether `decision.md` holds `DECISION:` lines that disagree, none of them first:
        `preamble()`'s rule for the approver's reply, which the run may mend once by asking again."""
        return factory._disagrees(folder / "decision.md", factory.DECISION_RE)


    def uncarried_text(ident: str, why: str) -> str:
        """The problem `loop_state()` gives for default `ident` a READY can't carry, and why."""
        return f"{factory.UNCARRIED}: {ident}: {why}"


    def uncarried(
        folder: Path, ledger: list[dict], decision: str | None, sensitive: list[str], closes: str | None
    ) -> list[tuple[str, str]]:
    302:        # `stage` writes it, so a change still at `build` reads `handback` until it has run.
    303:        out["next"] = "handback"

### Call 16

Command:
    sed -n 230,330p plugins/factory/scripts/run_state.py && sed -n 5500,5560p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # The landing's tasks: the builder resolving a rebase's conflicts or making a fix the person asked
    # for, the resolver resolving a train's, the review of the change as it now stands on the base
    # branch, and the mend and the reask of a landing reply `land-verdicts` names. Never steps of the
    # build's loop, so `verdicts` names none.
    LAND_TASKS = (
        "resolve", "train-resolve", "land-fix", "land-review", "land-arbitrate", "land-mend",
        "land-checks", "land-reask",
    )  # fmt: skip
    # The step `verdicts` must name for a task to run, so no step is taken out of turn.
    TASK_STEP = {"build": "build", "fix": "fix", "review": "review", "arbitrate": "arbitrate",
                 "rework": "rework", "approve": "approve", "direct": "direct"}  # fmt: skip
    # What the builder resumes on when a task carries on its own session. Never `train-resolve`: the
    # resolver is a session of its own, with every change in the train, not one change's builder.
    RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "land-fix")
    # The mends `agent` has filed, `<role> <round>` a line: the record that holds each to once a round;
    # and its reasks (264), `<role> <round> reask` (`<role> land-<n> reask` at landing), once a round
    # too, which the mends' readers skip.
    MENDED = Path("runs") / "mended"
    REASK = "reask"
    # Each mend's and reask's cause (290), its `runs/mended` line then the causes, `,`-joined in

### Call 17

Command:
    ls plugins/factory/skills/build/ && grep -n "handback\|allowed-tools\|Bash(uv run --quiet --script \"\${CLAUDE_PLUGIN_ROOT}\"/scripts/factory.py stage\|Step 4\|^#" plugins/factory/skills/build/*.md | head -60
Exit: 0
Output:
    SKILL.md
    5:allowed-tools:
    33:# Factory build — the supervisor runs a change's agents
    82:## Step 0 — The change and the run (mechanical, no confirmation needed)
    184:## Step 1 — Show it
    255:## A seed — opened and built behind the one question
    363:## Step 2 — WAIT for explicit approval
    424:## Step 3 — Run it
    709:   - **`handback`**: the decision is in and readable, and the change is still at `stage: build`.
    717:   - **`done`**: the change is handed back, at `stage: test`. Go to Step 4.
    756:### Words for a running change
    771:## Step 4 — Report it ready to land
    805:## Out of scope

### Call 18

Command:
    sed -n 1,32p plugins/factory/skills/build/SKILL.md && sed -n 424,470p plugins/factory/skills/build/SKILL.md && sed -n 690,805p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    nothing is committed, and end by naming the next step: `/sdlc-factory:land <NNN>`, from the main
    checkout, an ESCALATE included, whose signals its one question shows; `/sdlc:ship <NNN>`, from the
    change's worktree, only for a change land refuses (an irreversible path with no `- RECOVER:` line
    in `decision.md`). Then go on with the other changes: this stops nothing.

    When the person asks what's ready, read it:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ready
    ```

    Show each change in its order, a change after what it `depends_on`, with its decision, its
    `cost`'s `usd` (the same API-equivalent figure) and the others it `overlaps` (changes touching
    the same paths, which ship more easily one after the other), and how to land them:
    `/sdlc-factory:land`, from the main checkout, takes them as one batch in
    this order; only a change it refuses (its `excluded`, such as an irreversible path with no
    `- RECOVER:` line) is shipped by hand, `cd <worktree> && claude`, then `/sdlc:ship NNN`. Never
    start either yourself.

    ## Out of scope

### Call 19

Command:
    grep -n "AUTOPILOT_STEPS\|def build_step\|def land_batch\|\"accept\"\|handback" plugins/factory/scripts/autopilot.py | head -30
Exit: 0
Output:
    13:only the commands `AUTOPILOT_STEPS` names, through `run_step()`, which the tests stand in for. It
    87:AUTOPILOT_STEPS = {
    105:    "accept": (("accept", "{num}"),),
    680:    """`AUTOPILOT_STEPS[step]` filled, one argv a template; a `{role}` template once a role."""
    682:    for template in AUTOPILOT_STEPS[step]:
    693:    if result["argv"][0] in ("gate", "accept") and not out.get("refusals"):
    737:def build_step(main: Path, name: str, mine: dict, tree: Path, num: str) -> dict:
    739:    names in `AUTOPILOT_STEPS`; a `decide` answered as autopilot (R17), a `handback` or `done`
    766:    if nxt in ("handback", "done"):
    772:    if nxt not in AUTOPILOT_STEPS:
    1255:def land_batch(main: Path, state: dict, names: list[str]) -> dict:
    1267:            result = run_step(main, commands("accept", num=name.split("-")[0])[0], tree)
    1416:        if reading.get("next") not in ("decide", "handback", "done", "parked") and key == mine.get(

### Call 20

Command:
    sed -n 80,125p plugins/factory/scripts/autopilot.py && sed -n 675,800p plugins/factory/scripts/autopilot.py && sed -n 1250,1300p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        for entry in out.get("batch") or []:
            pairs = list(zip(entry.get("signal_kinds") or [], entry.get("signals") or [], strict=False))
            kinds[entry["change"]] = pairs
            if any(k == "cases" for k, _ in pairs):
                held[entry["change"]] = "skills' cases are in its scope: they never run unattended"
            elif any(k == "person" for k, _ in pairs):
                held[entry["change"]] = "a person's step is in it: only the person runs or confirms it"
            elif entry["change"] in left:
                batch.append(entry["change"])
        if not batch:
            return {"held": held, "landed": [], "results": results, "kinds": kinds}
        begin = run_step(main, ["train", "--begin", *[n.split("-")[0] for n in batch], "--by",
                                "autopilot"], main)  # fmt: skip
        results.append(begin)
        if why := _failed(begin):
            return {"held": {**held, **dict.fromkeys(batch, f"train --begin: {why}")},
                    "landed": [], "results": results, "kinds": kinds}  # fmt: skip
        ran = run_step(main, list(TRAIN_COMMANDS["run"]), main)
        results.append(ran)
        run_out = ran["out"] or {}

### Call 21

Command:
    grep -n "TRAIN_STATE\|def train_path\|\.unlink\|\"began\"\|'began'\|began" plugins/factory/scripts/landing.py | head -50
Exit: 0
Output:
    5:(`cmd_train()`, its state `TRAIN_STATE` in the git common dir, and `train --run`'s loop under
    2167:# state, `TRAIN_STATE` in the git common dir, never in a tree: each reading names the next step and
    2173:TRAIN_STATE = "sdlc-factory-train.json"
    2176:def train_path(root: Path) -> Path | None:
    2178:    return where / TRAIN_STATE if where else None
    2187:        path.unlink(missing_ok=True)
    2369:            marker.unlink()  # the resolution it names went with the stacked commit
    2493:        "began": factory._utc_now(),
    2886:    train, by its `began` (180 R4), the new key last. The retrospective reads it to count the
    2927:            (folder / LAND_RESOLUTION).unlink(missing_ok=True)
    2929:        if problem := _record_ejection(folder, cause, state.get("began")):
    2958:            if problem := _record_ejection(folder, "stop", state.get("began")):
    3284:        cancel.unlink(missing_ok=True)  # one no loop read: the loop it was for is gone
    3290:            cancel.unlink(missing_ok=True)

### Call 22

Command:
    sed -n 2160,2200p plugins/factory/scripts/landing.py && sed -n 2480,2520p plugins/factory/scripts/landing.py && grep -n "train_record(\|def train_record" -n plugins/factory/scripts/landing.py && sed -n 2940,2975p plugins/factory/scripts/landing.py
Exit: 0
Output:
            if mine.get("pre"):
                factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
                if problem := _record_ejection(folder, "stop", state.get("began")):
                    problems.append(f"{name}: {problem}")
                _amend_record(tree, folder)
            put_back.append({"change": name, "undo": undo,
                             "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]})  # fmt: skip
        write_train(main, None)
        return factory.emit(
            {"state": "stopped", "reason": reason, "put_back": put_back, "problems": problems}
        )


    # ---------------------------------------------------------------- the loop: train --run
    #
    # `train --run` takes the steps `train` names, each through the command the land skill ran, until
    # `done` or the first stop that is the person's (147). The loop is this script, never an agent:
    # it commits nothing itself, and each step is a subprocess of this script, so the step is the
    # command the tests pin, several agents run at once without sharing stdout, and the next reading
    # alone decides. It holds `TRAIN_RUN_LOCK` for its whole life, on an open descriptor, so the OS

### Call 23

Command:
    grep -n "write_train(.*None)" plugins/factory/scripts/*.py && grep -n "_slot_dir\b" plugins/factory/scripts/factory.py | head -3 && grep -n "def _utc_now" -A5 plugins/factory/scripts/factory.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2181:def write_train(root: Path, state: dict | None) -> None:
    plugins/factory/scripts/landing.py:2963:    write_train(main, None)
    4027:    where = _slot_dir(root)
    4060:    where = _slot_dir(root)
    4196:    where = _slot_dir(folder)
    3314:def _utc_now() -> str:
    3315-    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    3316-
    3317-
    3318-def read_step(text: str) -> dict | None:
    3319-    """`runs/step.md`'s fields, or None when it doesn't open with a `STEP:` line."""

### Call 24

Command:
    grep -n "write_train(" plugins/factory/scripts/*.py && grep -n "\"done\"" plugins/factory/scripts/landing.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/landing.py:2591:        write_train(main, None if step == "done" else state)
    plugins/factory/scripts/landing.py:2655:    write_train(main, state)  # the gates read, for `_land_gate_state()` under `land_verdict()`
    plugins/factory/scripts/landing.py:2937:    write_train(main, state)
    plugins/factory/scripts/landing.py:2963:    write_train(main, None)
    plugins/factory/scripts/landing.py:3553:            write_train(root, state)
    plugins/factory/scripts/landing.py:3559:        write_train(root, state)
    plugins/factory/scripts/landing.py:3564:            write_train(root, state)
    plugins/factory/scripts/landing.py:3575:            write_train(root, state)
    plugins/factory/scripts/landing.py:3721:            write_train(root, named[0])
    plugins/factory/scripts/landing.py:3731:        write_train(root, named[0])
    1993:        elif code and not (closed or {}).get("done") and tip != state["expected"]:
    2001:    if code and not (closed or {}).get("done") and folder.is_dir():
    2155:        fix["done"] = True
    2526:        stored[at["change"]] = {"ask": ask, "round": None, "done": False}
    2591:        write_train(main, None if step == "done" else state)
    2607:        return done("done")
    2650:        if fix and not fix.get("done"):
    2995:    "arbitrate", "mend", "reask", "fix", "close", "stop", "done",
    3236:        return factory.emit({**out, "done": True})
    3305:        if nxt == "done":

### Call 25

Command:
    sed -n 2570,2612p plugins/factory/scripts/landing.py
Exit: 0
Output:
        def stopping(why: str) -> int:
            state["stop_reason"] = why
            out["problems"].append(why)
            return done("stop", reason=why)

        def ejecting(name: str, why: str, cause: str) -> int:
            """The change at fault, and why (R16): `gate`, the first red prefix's last change;
            `review`, a landing round that stops; `refusal`, a landing command's own."""
            state["changes"][name].update(fault=why, fault_cause=cause)
            return done("eject", name, reason=why, cause=cause)

        live = train_live(state)
        if not live:
            return done("done")
        if state["moves"] > cfg["land"]["moves"]:
            return stopping(
                f"{base} moved {state['moves']} times while the train landed, past [land] moves = "
                f"{cfg['land']['moves']}: run /sdlc-factory:land again"
            )

### Call 26

Command:
    grep -n "shares\|ready_wait\|LEAD_PARTS" scripts/retro.py | head -40
Exit: 0
Output:
    4:its own names right after: every helper this code shares with the rest of the process (`_git`,
    481:    no rule classes, the count and share of each class against `n` (shares None at 0), and
    496:        "shares": {c: round(counts[c] / n, 2) for c in WORK_CLASSES} if n else None,
    1458:# The parts of a change's lead time (`metrics.LEAD_PARTS`), as the report names them.
    1461:    "ready_wait": "ready and waiting", "landing": "landing",
    1496:    shares = {}
    1502:            shares[part] = {"share": share, "changes": len(had)}
    1506:        "ways": ways, "shares": shares,
    1512:    """The report's lead-time block: its table, then the shares and what isn't measured."""
    1519:        for k, v in lead["shares"].items()
    1521:    text = f"\n\nLead time's shares: {', '.join(said)}." if said else ""
    1954:    shown = ", ".join(f"{c} {mix['classes'][c]} ({_pct(mix['shares'][c])})" for c in classed)

### Call 27

Command:
    sed -n 1450,1540p scripts/retro.py && grep -n "lead_view\|def test.*share\|def test.*lead" tests/test_retro.py | head -20
Exit: 0
Output:
    # What ran underneath a change, as its `Sdlc-Runtime` names each (`underneath()`).
    UNDERNEATH = ("claude", "models", "plugin")


    def _underneath_side(changes: list[dict]) -> dict:
        """One window's `Sdlc-Runtime` values, each with the changes that ran on it, and how many
        changes recorded the line. A change closed before it gives its models from its `Sdlc-Role`
        `model=`, and counts as unrecorded for the rest."""
        found = {k: Counter() for k in UNDERNEATH}
        recorded = 0
        for c in changes:
            m = c.get("metrics") or {}
            ran = m.get("runtime") if isinstance(m.get("runtime"), dict) else None
    2741:def test_lead_time_by_tier_and_way_with_unmeasured_counted_apart() -> None:
    2764:def test_lead_time_is_given_by_way_across_tiers() -> None:
    2818:def test_without_a_lead_line_every_other_figure_is_as_it_was() -> None:
    2836:def test_the_report_shows_lead_time_under_cycle_time() -> None:
    2918:def test_work_mix_shares_are_null_with_nothing_classed(tmp_path: Path) -> None:
    4413:def test_pipeline_depth_share(tmp_path: Path) -> None:
    4785:def test_a_greyed_lead_time_is_marked_a_hint(tmp_path: Path) -> None:

### Call 28

Command:
    grep -n "Sdlc-Lead\|_lead_line\|_lead_marks\|def test.*lead" tests/test_archive.py | head -30
Exit: 0
Output:
    2421:    found = [ln for ln in lines if ln.startswith("Sdlc-Lead:")]
    2450:    first, ready, landing, intervals, source = sdlc.closing._lead_marks(
    2461:    assert lines[-2].startswith("Sdlc-Lead:") and "lead=" not in summary["coverage"]
    2463:    real = sdlc.closing._lead_line
    2464:    monkeypatch.setattr(sdlc.closing, "_lead_line", lambda *_: (None, None))
    2466:    monkeypatch.setattr(sdlc.closing, "_lead_line", real)
    2485:def test_a_hand_built_change_without_transcripts_records_lead_and_its_wait(
    2545:    assert "Sdlc-Lead" not in body and "Sdlc-Totals:" in body
    2561:    assert "Sdlc-Lead" not in body and "Sdlc-Totals:" in body and "Sdlc-Happy:" in body
    2567:    """162 R11: a raising reader costs the `Sdlc-Lead` line alone."""
    2579:    assert "Sdlc-Lead" not in body and "Sdlc-Totals:" in body and "Sdlc-Happy:" in body
    2595:    monkeypatch.setattr(sdlc.closing, "_lead_marks", broken)
    2601:def test_a_dropped_change_records_no_lead(tmp_path, gh, capsys) -> None:
    2608:    assert body.startswith("Drop ") and "Sdlc-Coverage:" in body and "Sdlc-Lead" not in body
    2688:    assert lines[at - 1].startswith("Sdlc-Lead: "), "after the lines close already writes"
    2754:    every release moves, and the clock's numbers in `Sdlc-Totals` and `Sdlc-Lead`."""

### Call 29

Command:
    sed -n 2360,2500p tests/test_archive.py
Exit: 0
Output:
        lead = _lead(_measure(root, name)[1])
        assert (lead["ready_wait"], lead["landing"], lead["source"]) == (20, 60, "runs")


    def test_a_hand_built_change_without_transcripts_records_lead_and_its_wait(
        tmp_path, gh, monkeypatch
    ) -> None:
        """162 R10: ready is ship's commit, the close is its landing; no split is invented."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
        root = _repo(tmp_path)
        name = _lead_shipped(root, monkeypatch, "2026-10-01T08:50Z")
        assert _lead(_measure(root, name)[1]) == {"lead": 250, "ready_wait": 60, "source": "git"}


    def test_a_hand_built_change_with_transcripts_splits_its_time(tmp_path, gh, monkeypatch):
        """162 R10: first the change's first event, agents its turns, from the transcripts."""
        home = tmp_path / "home"
        monkeypatch.setenv("HOME", str(home))
        monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)

### Call 30

Command:
    grep -n "def _common_dir\|def common_dir\|def _git_common\|--git-common-dir" scripts/sdlc.py | head; grep -n "def _slot_dir" -A10 plugins/factory/scripts/factory.py
Exit: 0
Output:
    824:    parent of `--git-common-dir` is the same answer from the main checkout and from every
    830:    out = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    3460:    common = _git(home, "rev-parse", "--path-format=absolute", "--git-common-dir")
    3507:    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    4477:def _slot_dir(root: Path) -> Path | None:
    4478-    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    4479-    return Path(common) if common else None
    4480-
    4481-
    4482-def _try_lock(fd: int) -> bool:
    4483-    """Take an exclusive lock on `fd` without waiting: True when taken, False when another holds
    4484-    it. Each platform's module is imported here only, never at the top: neither exists on both."""
    4485-    if os.name == "nt":
    4486-        import errno
    4487-        import msvcrt

### Call 31

Command:
    sed -n 1440,1560p plugins/factory/scripts/factory.py
Exit: 0
Output:
                DOCS_ROUND_CLAUSE + " when the last keeps only doc changes,"
                if _docs_round_can(start)
                else ""
            )
            review += (
                f" (or {_listed(light['reviewers'])} in up to {n} round{'s' if n != 1 else ''}{docs} "
                "when the diff touches no sensitive path)"
            )
        ui = start["ui"]
        if ui.get("serve") and ui.get("shoot") and ui.get("paths"):
            review += (
                f", and, on a diff touching {', '.join(ui['paths'])}, the ui and ux reviewers, "
                f"which start {ui['serve']}"
            )
        again = " again" if restart else ""
        runs = f"at most {start['max_runs']}{' more' if upgraded else ''} agent runs"
        tail = (
            f", an arbiter weighs each round's findings, the approver decides{again}, {runs}, agents "
            f"in {start['mode']}, all left uncommitted at stage: test?"
        )

### Call 32

Command:
    sed -n 1560,1575p plugins/factory/scripts/factory.py && grep -rn "all left uncommitted at stage: test" --include=*.py --include=*.md . | grep -v "^./.sdlc/work" | head -20
Exit: 0
Output:
        )
        return f"{gate}{review}{tail}"


    def wait_lines(waits: list[dict] | None) -> list[str]:
        """A held question's preview opens with one `Waits on:` line for each change it waits on."""
        return [f"Waits on: {w['change']} ({w['why']})" for w in waits or []]


    def held_question(
        question: str, waits: list[dict], who: str, seed: bool, spec_on_release: bool = False
    ) -> tuple[str, dict]:
        """`question` with the hold put first (291 R3), and the `hold` its yes runs: `on`, the numbers
        it waits on, in order; `answer`, `yes, hold until <on> land`; and `typed`, each answer the cut
        to four leaves out, still taken when typed. The question opens by naming each wait and its
        `why`, saying the hold sets `depends_on:` and starts no agent (and, for a seed, still opens the
    (eval):1: no matches found: --include=*.py

### Call 33

Command:
    grep -rln "uncommitted at stage: test" . --exclude-dir=.git --exclude-dir=work | head -20
Exit: 0
Output:
    plugins/factory/scripts/factory.py
    plugins/factory/skills/build/SKILL.md
    tests/test_factory_depth.py

### Call 34

Command:
    grep -n "uncommitted at stage: test" plugins/factory/skills/build/SKILL.md tests/test_factory_depth.py evals -r 2>/dev/null | head
Exit: 0
Output:
    tests/test_factory_depth.py:370:    "in auto, all left uncommitted at stage: test?"
    tests/test_factory_depth.py:457:        "uncommitted at stage: test? (yes / revise a requirement / change the reviewers or "
    plugins/factory/skills/build/SKILL.md:371:> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to <ro

### Call 35

Command:
    grep -n "handback" plugins/factory/README.md docs/*.md AGENTS.md tests/test_factory_park.py tests/test_feature_map.py | head -20; grep -n "accept" plugins/factory/skills/land/SKILL.md | head -30
Exit: 0
Output:
    35:the person's. What ship asks a person for beyond its review (the acceptance checks, the skills'
    66:acceptance check's `name` and `command`), `person` (each person's step its builder reports
    81:(each change by its title, then its acceptance checks, `Person's steps`, cases, undone notes with their dispositions, assumed
    90:Under each change, what the yes approves for it, each part only when it has one: each acceptance check's name and its command, as written; each person's step, as written,
    125:made while landing, acceptance checks, a person's step (`person`, which autopilot never lands),
    141:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as show
    170:- for a change with `checks`, its acceptance checks, through `sdlc.py accept`, the attempt
    171:  recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
    172:  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`
    180:change's acceptance checks itself while its `checks.md` is the file this yes covered
    183:harmless, and otherwise stops at `accept` for you.
    256:- Each of these records, `build/land-accept.md` too, is vouched for by the script in its records
    270:- **`accept`**: the change's acceptance checks again on its commit as stacked (`accept <NNN>`),
    276:  of the file it judged; `CHECKS: HARMLESS` clears them, anything else stops at `accept`.
    295:mend, acceptance checks failing as stacked; `refusal`: a landing command's own), a train `stop`
    297:gone, a red build at the tip), `accept` when its acceptance checks aren't cleared (`checks.md` changed since
    343:- `accept` (checks not cleared: show the person the stop's reason, which names each command), or
    344:  a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
    358:excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
    367:  `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of

### Call 36

Command:
    sed -n 60,100p plugins/factory/skills/land/SKILL.md && sed -n 160,185p plugins/factory/skills/land/SKILL.md && sed -n 395,420p plugins/factory/README.md
Exit: 0
Output:
    | `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop` | `AGENT_TIMEOUT`, twice a round |
    | `review` | `build` | every reviewer's reply for the round | `AGENT_TIMEOUT`, the reviewers together |
    | `arbitrate` | `build` | the arbiter's `verified.md` | `AGENT_TIMEOUT` |
    | `rework` | `build` | the builder's report for the next round | `AGENT_TIMEOUT`, and the round limit |
    | `approve` | `build` | the approver's `decision.md` | `AGENT_TIMEOUT` |
    | `decide` | `build` | your answer to a blocking decision, in `decisions.md` | you |
    | `move` | `build` | `factory.py move`, run on your `move R<n> to Verification` answer | you |
    | `upgrade` | `build` | `factory.py upgrade`, run on your `upgrade to Tier 2` answer | you |
    | `spec` | `plan` or `design` | your yes to the upgraded change's spec | you |
    | `parked` | `build` | its retry, when the gate runs again; its deadline, a `stop` | `[park] deadline` (60 minutes, at most a day) |
    | `direct` | `build` | the builder's report on your direction, or on an answer it asked again, filed where a `decided` one goes and gated again | `AGENT_TIMEOUT` |
    | `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in | the next step taken: the loop names it until it runs |
    | `done` | `test` | nothing: the run has handed the change back | terminal |
    | `stop` | `build` | its way: `ship` after an agent's commit, read it and ship it by hand; `mend`, the run's own `agent --task mend`, shown as `mending` and kept off Needs you until it replies; `reask` once that mend is used, your rerun, wh

    ## Decisions that are yours

    An agent that reaches a call that is yours (a trade-off the spec leaves open, a policy, scope)
    raises it instead of guessing: `- DECISION: [blocking] ...` or `- DECISION: [default] ...`, with the
    options and its recommendation, each option under its line with its pros and cons and why the

### Call 37

Command:
    grep -n "def _checks_now" -A30 plugins/factory/scripts/landing.py && sed -n 1144,1175p plugins/factory/scripts/landing.py
Exit: 0
Output:
        anything, and never judges intent: `cat .env` passes, which is why the approver reads it
        too."""
        parts, why = _simple_commands(text)
        if why:
            return why
        for part in parts:
            try:
                words = shlex.split(part, posix=True)
            except ValueError as e:
                return f"`{part.strip()}` can't be read: {e}"
            if not words:
                return "an empty command between separators"
            program = words[0]
            if program not in READ_ONLY_PROGRAMS:
                return f"`{program}` isn't a read-only program the list names"
            if program == "git" and (len(words) < 2 or words[1] not in READ_ONLY_GIT):
                said = " ".join(words[:2])
                return f"`{said}`: git runs unattended only as git log, git show or git diff"
            for word in words[1:]:
                if program == "git" and word.startswith(READ_ONLY_GIT_REFUSED):

### Call 38

Command:
    grep -n "def read_gate_file" -A45 plugins/factory/scripts/factory.py && sed -n 1316,1360p scripts/factory_records.py
Exit: 0
Output:
                attempts[-1]["tail"].append(line[4:])
            elif attempts and line.startswith("Command: "):
                attempts[-1]["command"] = line[len("Command: ") :].strip()
            elif attempts and TAIL_RE.match(line):
                in_tail = True
            elif attempts and (m := ATTEMPT_VERDICT_RE.match(line)):
                attempts[-1]["verdict"] = m.group(1)
            elif attempts and (m := BUILD_RE.match(line)):
                attempts[-1]["build"] = m.group(1)
            elif attempts and line.startswith("Exit: "):
                attempts[-1]["exit"] = line[len("Exit: ") :].strip()
            elif attempts and (m := SECONDS_RE.match(line)):
                attempts[-1]["seconds"] = float(m.group(1))
            elif attempts and (m := WAITED_RE.match(line)):
                attempts[-1]["waited"] = float(m.group(1))
        return attempts


    def _login() -> str | None:
        """The login name, as pytest names its temp folder by it; None when the platform can't say.

### Call 39

Command:
    sed -n 686,700p scripts/factory_records.py && grep -rn "ACCEPT_RE\|\"ACCEPT: \|accept_verdict" scripts plugins --include=*.py | head
Exit: 0
Output:
            "ledger_lines": ledger_lines, "reasons": read["reasons"], "looks": read["looks"],
            "accept": accept_verdict(folder), "specifying": read["specifying"],
        }  # fmt: skip


    def accept_verdict(folder: Path) -> str | None:
        """The verdict of the last attempt in the landing's acceptance record (`LAND_ACCEPT`), `PASS`
        or `FAIL`; None before one ran, or when its last attempt has no verdict line."""
        try:
            attempts = gate_attempts(folder / LAND_ACCEPT)
        except OSError:
            return None
        return attempts[-1]["verdict"] if attempts else None


    (eval):1: no matches found: --include=*.py

### Call 40

Command:
    grep -n '"checks"' plugins/factory/scripts/landing.py | head -20 && grep -n "def _unvouched_refusal" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    2479:                                 "checks": _checks_now(folder, tree)[0] if sha else []}  # fmt: skip
    2994:    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    3011:    "checks": (("agent", "{change}", "--task", "land-checks"),),
    3160:        said, now = reading.get("checks") or {}, _clearance_now(main, reading)
    4220:def _unvouched_refusal(root: Path, folder: Path, path: Path) -> str | None:
    4221-    """Why a writer won't append to the record at `path`: it exists and isn't `vouched()`, so a
    4222-    genuine attempt written after a forged one would vouch for both. None to go ahead."""
    4223-    if not path.is_file() or vouched(root, folder, path):
    4224-        return None
    4225-    rel = path.relative_to(folder).as_posix()
    4226-    return (f"{rel} isn't a record the script wrote: remove it, then run this again; nothing "
    4227-            "was run")  # fmt: skip
    4228-
    4229-
    4230-def landed_build(root: Path) -> str:
    4231-    """The change as a landing gates it: its commit, rebased onto the base branch."""
    4232-    return (_git(root, "rev-parse", "HEAD") or "")[:16]
    4233-
    4234-
    4235-# The gate a person runs by hand, `sdlc.py gate NNN`, and its record `build/gate.md`: on a factory

### Call 41

Command:
    grep -n "lead_trailer\|lead_time\|^from\|^import\|^def _load\|^metrics\|^sdlc =" tests/test_metrics.py | head -20
Exit: 0
Output:
    8:from __future__ import annotations
    10:import importlib.util
    11:import json
    12:import re
    13:import subprocess
    14:from datetime import UTC, datetime, timedelta
    15:from pathlib import Path
    17:import pytest
    21:metrics = importlib.util.module_from_spec(_spec)
    1895:def test_lead_time_parts_sum_to_lead_and_overlapping_agents_count_once() -> None:
    1900:    got = metrics.lead_time(_t(0), _t(150), _t(10), _t(100), _t(130), intervals)
    1908:    got = metrics.lead_time(_t(0), _t(60), _t(5), _t(20), None, [(_t(5), _t(15))])
    1924:def test_lead_time_leaves_out_what_it_cant_know(marks, kept) -> None:
    1927:    got = metrics.lead_time(_t(0), _t(60), first, ready, landing, [(_t(5), _t(10))])
    1932:def test_lead_time_with_opened_after_closed_is_nothing() -> None:
    1933:    assert metrics.lead_time(_t(10), _t(5), None, None, None, []) == {}
    1939:    got = metrics.lead_time(_t(10), _t(60), _t(0), _t(30), None, [(_t(0), _t(20))])
    1948:    line = metrics.lead_trailer(parts, "runs")
    1956:    short = metrics.lead_trailer({"lead": 600, "ready_wait": 120}, "git")
    1958:    assert "Sdlc-Lead" in metrics.__doc__ and "lead_time(" in metrics.__doc__

### Call 42

Command:
    sed -n 1880,1965p tests/test_metrics.py
Exit: 0
Output:
        parts = {"lead": 9000, "queued": 600, "agents": 3610, "idle": 1790,
                 "ready_wait": 1800, "landing": 1200}  # fmt: skip
        line = metrics.lead_trailer(parts, "runs")
        assert line == (
            "Sdlc-Lead: lead=150 queued=10 agents=60 idle=30 ready_wait=30 landing=20 source=runs"
        )
        assert metrics.parse_trailers(line)["lead"] == {
            "lead": 150, "queued": 10, "agents": 60, "idle": 30, "ready_wait": 30, "landing": 20,
            "source": "runs",
        }  # fmt: skip
        short = metrics.lead_trailer({"lead": 600, "ready_wait": 120}, "git")
        assert short == "Sdlc-Lead: lead=10 ready_wait=2 source=git"
        assert "Sdlc-Lead" in metrics.__doc__ and "lead_time(" in metrics.__doc__


    # ---------------------------------------------------------------- what ran underneath (170)


    def _ran(entry: dict, version: str | None, model: str | None = None) -> dict:
        """An entry as Claude Code writes it: `version` on every entry, `message.model` on an

### Call 43

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "ready_split or writes_the_split" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_metrics.py:1989: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait - Attr...
    FAILED tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait
    2 failed, 214 deselected in 0.28s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "ready_split or writes_the_split or lead" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed, 205 deselected in 0.04s

### Call 45

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "ready_split" 2>&1 | grep -E "assert|passed|failed" | head -5
Exit: 0
Output:
            assert metrics.READY_CAUSES == ("checks", "asked", "train", "slot", "rest")
            assert got == {"checks": 1200, "asked": 600, "train": 1200, "slot": 3000, "rest": 0}
            assert sum(got.values()) == 6000
            assert small == {"checks": 0, "asked": 600, "train": 0, "slot": 300, "rest": 5100}
    >       assert got == {"checks": 1200, "asked": 600, "train": 1200, "slot": 0, "rest": 3000}

### Call 46

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "ready_split or writes_the_split or lead" 2>&1 | tail -2
Exit: 0
Output:
    ...........                                                              [100%]
    11 passed, 205 deselected in 0.05s

### Call 47

Command:
    sed -n 1,80p tests/test_train.py && grep -n "^def test.*stop\|^def test.*done\|^def test.*begin" tests/test_train.py | head -20
Exit: 0
Output:
    574:def test_train_begin_stores_the_persons_impact(tmp_path, capsys) -> None:
    596:def test_train_begin_refuses_an_impact_not_by_person(tmp_path, capsys, monkeypatch, by) -> None:
    618:def test_train_begin_refuses_an_impact_outside_the_batch_or_the_values(
    646:def test_a_stopped_train_puts_every_unlanded_change_back(tmp_path, capsys) -> None:
    1041:def test_a_stopped_train_keeps_its_resolution(tmp_path, capsys) -> None:
    1715:def test_a_train_stop_has_a_plain_line_over_its_raw_text(tmp_path, capsys) -> None:
    2077:def test_train_run_stops_on_a_hand_written_record(tmp_path, capsys, monkeypatch, record, n) -> None:
    2204:def test_a_train_stops_at_a_reask_and_never_ejects_for_it(tmp_path, capsys, monkeypatch) -> None:
    2223:def test_train_run_stops_at_a_failed_step(tmp_path, capsys, monkeypatch) -> None:
    2270:def test_train_run_stops_naming_the_lock_once_its_tries_are_spent(
    2327:def test_train_run_stops_at_an_agents_problem(tmp_path, capsys, monkeypatch) -> None:
    2337:def test_train_run_stops_at_a_resolve_with_no_conflict(tmp_path, capsys, monkeypatch) -> None:
    2348:def test_train_run_stops_at_the_trains_stop(tmp_path, capsys, monkeypatch) -> None:
    2378:def test_train_run_stops_at_a_kept_change_and_resumes(tmp_path, capsys, monkeypatch) -> None:
    2419:def test_train_run_stops_at_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    2455:def test_train_run_stops_at_a_refused_push(tmp_path, capsys, monkeypatch) -> None:
    2475:def test_train_run_stops_when_nothing_moves(tmp_path, capsys, monkeypatch) -> None:
    2783:def test_train_begin_refuses_a_bad_fix(tmp_path, capsys, by, fixes, says) -> None:
    3056:def test_a_stopped_trains_rows_name_it(tmp_path, capsys) -> None:
    3091:def test_a_stop_that_cant_be_recorded_still_stops(tmp_path, capsys) -> None:

### Call 48

Command:
    sed -n 560,700p tests/test_train.py
Exit: 0
Output:
    def _gate_attempts(root: Path, rev: str, name: str) -> list[dict]:
        """Every gate attempt in change `name`'s `build/land-*.gate.md` files as commit `rev` holds
        them, oldest file first."""
        rel = f".sdlc/work/{name}/build"
        listed = _git(root, "ls-tree", "--name-only", rev, "--", rel + "/") or ""
        found: list[dict] = []
        for path in sorted(p for p in listed.splitlines() if p.endswith(".gate.md") and "land-" in p):
            text = _git(root, "show", f"{rev}:{path}")
            attempts: list[dict] = []
            for line in text.splitlines():
                if line.startswith("## Attempt "):
                    attempts.append({"file": path})
                elif attempts and line.startswith("Verdict: "):
                    attempts[-1]["verdict"] = line[len("Verdict: ") :]
                elif attempts and line.startswith("Build: "):
                    attempts[-1]["build"] = line[len("Build: ") :]
            found += attempts
        return found

### Call 49

Command:
    grep -n "^def _begin\|^def _three\|^def _state_file\|^needs_uv" -A12 tests/test_train.py | head -70
Exit: 0
Output:
    476-    return root, trees
    477-
    478-
    479-def _first_parent(root: Path) -> list[str]:
    480-    return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()
    481-
    482-
    483:def _state_file(root: Path) -> Path:
    484-    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    485-    return Path(common) / factory.landing.TRAIN_STATE
    486-
    487-
    488-# ---------------------------------------------------------- stacking and closing (R1, R9, R11, R19)
    489-
    490-
    491-@needs_uv
    492-def test_a_train_stacks_each_change_on_the_one_before(tmp_path, capsys) -> None:
    493-    """R1: change 1 goes onto the base branch's tip and change k onto stacked commit k−1, each
    494-    rebased in its own worktree; `<trunk>..<k>` holds exactly changes 1..k's commits."""
    495-    root, trees = _three(tmp_path)

### Call 50

Command:
    uv run --group dev pytest -q tests/test_train.py::test_train_begin_and_end_are_logged 2>&1 | tail -4
Exit: 0
Output:
    tests/test_train.py:687: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_train_begin_and_end_are_logged - AttributeEr...
    1 failed in 2.64s

### Call 51

Command:
    sed -n 5395,5450p plugins/factory/scripts/factory.py && sed -n 3474,3530p plugins/factory/scripts/factory.py
Exit: 0
Output:
            fmt = "%Y-%m-%dT%H:%M:%SZ"
            took = datetime.strptime(now, fmt) - datetime.strptime(old["since"], fmt)
            row = {"step": old["step"], "round": old["round"],
                   "seconds": max(0.0, took.total_seconds()), "since": old["since"]}  # fmt: skip
            with (folder / LAND_TIMES).open("a", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(row) + "\n")
        problems = [_placeholders(p, root) for p in problems]
        path.write_text(land_step_text(out, since, after, problems), encoding="utf-8", newline="\n")


    # A stopped run's record (`STOPPED_RE` reads its line): here, above `verdicts`, whose help names it.
    STOPPED = Path("runs") / "stopped.md"


    def cmd_verdicts(
        root: Path, ident: str, head: str | None, record: bool = False, now: datetime | None = None
    ) -> int:
        """The review rounds and the decision so far, and the step the loop takes next:

        - `build`: no builder report yet: run the builder (`build/round-1.md`).

### Call 52

Command:
    sed -n 7728,7745p plugins/factory/scripts/factory.py
Exit: 0
Output:
                          "commit": commit or None, "moved": moved})  # fmt: skip
        return found


    # The change's own records a resolve run writes mid-rebase, the builder's or the resolver's (its
    # cost line, its step and the time of the step it left, `_record_land()`'s `LAND_TIMES`, a fresh
    # session's id): staged by `--continue`, so they go into the rebased commit and the rebase never
    # refuses on them.
    RESOLVE_RECORDS = (
        COSTS, LAND_STEP, LAND_TIMES, Path("runs") / "builder.sessions",
        Path("runs") / "resolver.sessions",
    )  # fmt: skip


    COUNTER = ".sdlc/last-id"
    # The most commits `resolve` carries past a conflict in the counter alone, so it never spins.
    RESOLVE_STEPS = 20

### Call 53

Command:
    sed -n 1163,1200p scripts/factory_records.py && sed -n 1252,1266p scripts/factory_records.py
Exit: 0
Output:
        return out


    def ejections(show) -> list[dict]:
        """`runs/ejections.jsonl`'s rows, read through `show`, in order: each time a train put the
        return {"rows": rows, "unknown": unknown, "untagged": untagged}


    def land_sinces(text: str) -> list[datetime]:
        """When each landing step in `runs/land-times.jsonl` began (`_record_land()`'s `since`)."""
        return [t for t in (_run_time(r.get("since")) for r in _json_rows(text)) if t]


    # ---------------------------------------------------------------- the gate record
    #
    # `sdlc.py gate` records a hand gate's attempt in the change's `build/gate.md`, in the shape
    # `factory.py gate` writes `build/round-<N>.gate.md`, so the board and status read both alike.
    CLONE_MARK = "<path-to-clone>"
    HOME_MARK = "<home>"
    TMP_MARK = "<tmp>"

### Call 54

Command:
    uv run --group dev pytest -q tests/test_train.py::test_train_begin_and_end_are_logged 2>&1 | tail -4
Exit: 0
Output:
    tests/test_train.py:704: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_train_begin_and_end_are_logged - AssertionEr...
    1 failed in 3.52s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_train.py::test_train_begin_and_end_are_logged 2>&1 | grep -B5 "AssertionError" | head -20
Exit: 0
Output:
            assert len(log.read_text(encoding="utf-8").splitlines()) == 4
            text = log.read_text(encoding="utf-8")
            closed = datetime.now(UTC)
            spans = sdlc.factory_records.train_spans(text + '{"began": "2026-10-01T10:00:00Z"}\n', closed)
    >       assert len(spans) == 3 and spans[-1][1] == closed, "an open begin runs to the close"
    E       AssertionError: an open begin runs to the close
    E       assert (2 == 3)
    E        +  where 2 = len([(datetime.datetime(2026, 12, 7, 14, 3, 16, tzinfo=datetime.timezone.utc), datetime.datetime(2026, 12, 7, 14, 3, 16, t...10, 0, tzinfo=datetime.timezone.utc), datetime.datetime(2026, 12, 7, 14, 3, 16, 944245, tzinf

    tests/test_train.py:704: AssertionError

### Call 56

Command:
    uv run --group dev pytest -q tests/test_train.py::test_train_begin_and_end_are_logged 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 3.19s

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    t = p.read_text()
    t = t.replace('''    # 291: a change held until what it waits on lands.
        "HELD", "HELD_RE", "held",
    }  # fmt: skip''', '''    # 291: a change held until what it waits on lands.
        "HELD", "HELD_RE", "held",
        # 308: what a ready change waited on, for close's split of `ready_wait`.
        "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans",
    }  # fmt: skip''', 1)
    t = t.replace('''    "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot", "held.md",
    )  # fmt: skip''', '''    "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot", "held.md",
        "ready-waits.jsonl", "sdlc-factory-trains",
    )  # fmt: skip''', 1)
    p.write_text(t)
    EOF
    grep -n "308" tests/test_modules.py
Exit: 0
Output:
    787:    # 308: what a ready change waited on, for close's split of `ready_wait`.

### Call 58

Command:
    grep -n "ready-waits.jsonl" tests/test_modules.py; grep -n "def test_the_park_records_names_stay_pinned" -A14 tests/test_modules.py
Exit: 0
Output:
    827:    "ready-waits.jsonl", "sdlc-factory-trains",
    1102:def test_the_park_records_names_stay_pinned() -> None:
    1103-    """293 R4: the park record's names stay among those `test_every_shared_name_is_the_factorys`
    1104-    compares, so none of `factory_records.py`'s copies drops out of the pin."""
    1105-    records = _load("factory_records_park_pins", RECORDS_PY)
    1106-    factory = _load("factory_park_pins_theirs", FACTORY_PY)
    1107-    shared = {
    1108-        name
    1109-        for name in set(vars(records)) & set(vars(factory))
    1110-        if not name.startswith("__") and _comparable(getattr(records, name))
    1111-    }
    1112-    park = {"PARKED", "PARKED_RE", "RESOURCE_RE", "HOLDER_RE", "RETRY_RE", "DEADLINE_RE",
    1113-            "ATTEMPTS_RE", "NOTE_RE"}  # fmt: skip
    1114-    assert park <= shared, f"no longer pinned: {sorted(park - shared)}"
    1115-
    1116-

### Call 59

Command:
    uv run --group dev pytest -q tests/test_modules.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 75%]
    .......................                                                  [100%]
    95 passed in 14.20s

### Call 60

Command:
    grep -n "^FACTORY_FILES" -A8 tests/test_archive.py && grep -n "^CLOSED_AT" tests/test_archive.py && grep -n "\"answer\"" scripts/metrics.py | head -5 && sed -n 975,990p scripts/metrics.py
Exit: 0
Output:
    2356:CLOSED_AT = datetime(2026, 10, 1, 13, 0, tzinfo=UTC)
    992:                                        "ts": ts, "kind": "answer", "reply": _reply(chosen[0]),
    1265:        elif kind == "answer":
    1485:    return (typed or event["kind"] == "answer") and event["reply"] == "revise"
                            for block in content:
                                if not isinstance(block, dict) or block.get("type") != "tool_result":
                                    continue
                                use = block.get("tool_use_id")
                                if use in checks:
                                    ok = not block.get("is_error")
                                    events.append({"ts": ts, "kind": "check", "ok": ok})
                                elif use in pending:
                                    skill, called = pending.pop(use)
                                    if not block.get("is_error"):  # a refused call ran nothing
                                        _started(events, called, skill, last_human, skill_since)
                                        skill_since = True
                                elif use in dialogs:
                                    asked_at = dialogs.pop(use)
                                    chosen = [] if block.get("is_error") else _answers(entry)
                                    if chosen:  # dismissed, empty or refused: no answer, no stop

### Call 61

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "splits_a_factory or no_split_without" 2>&1 | tail -4
Exit: 0
Output:
      staged .sdlc/work/001-thing/runs/ready-waits.jsonl
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait
    1 failed, 1 passed, 178 deselected in 2.99s

### Call 62

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "lead or split" 2>&1 | tail -4
Exit: 0
Output:
      staged .sdlc/work/001-thing/runs/ready-waits.jsonl
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait
    1 failed, 7 passed, 172 deselected in 14.35s

### Call 63

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "splits_a_factory" 2>&1 | grep -E "^E " | head -10
Exit: 0
Output:
    E       AssertionError: assert 'lead=failed' is None

### Call 64

Command:
    grep -n "^from\|^import\|timedelta" scripts/closing.py | head; grep -n "def _slot_dir" scripts/sdlc.py
Exit: 0
Output:
    36:from __future__ import annotations
    38:import json
    39:import os
    40:import re
    41:import subprocess
    42:import threading
    43:from collections.abc import Iterator
    44:from contextlib import ExitStack, contextmanager
    45:from datetime import UTC, date, datetime, timedelta
    46:from datetime import time as dtime

### Call 65

Command:
    sed -n 815,835p scripts/sdlc.py; sed -n 3500,3512p scripts/sdlc.py
Exit: 0
Output:
            return _MAIN_ROOTS[key]
        out = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        if not out:
            return root
        _MAIN_ROOTS[key] = Path(out).parent
        return _MAIN_ROOTS[key]

    def _refused(why: str) -> int:
        print(json.dumps({"refusals": [why]}, indent=2, ensure_ascii=False))
        return 1


    def _ledger_dir(root: Path) -> Path | None:
        """The git common dir, where the factory's records ledger lives; None outside a repo."""
        common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        return Path(common) if common else None


    def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
        """Append the factory's records ledger line for `text`, about to be written to the hand

### Call 66

Command:
    grep -n "^def _slot_dir\|^def _ledger_dir\|def train_run_held" -A8 scripts/sdlc.py | head -30
Exit: 0
Output:
    3505:def _ledger_dir(root: Path) -> Path | None:
    3506-    """The git common dir, where the factory's records ledger lives; None outside a repo."""
    3507-    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    3508-    return Path(common) if common else None
    3509-
    3510-
    3511-def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    3512-    """Append the factory's records ledger line for `text`, about to be written to the hand
    3513-    gate's `path` in change `folder`, under the ledger's lock, as `factory.py`'s `_vouch()` does

### Call 67

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "lead or split" 2>&1 | tail -2
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 172 deselected in 13.95s

### Call 68

Command:
    sed -n 2725,2860p tests/test_retro.py
Exit: 0
Output:
        text = sdlc.retro.render_report(template, {"process": _views(both)})
        assert "| Tier | Changes | Median elapsed |" in text
        assert "| Tier | Way | Changes | Median lead | 85th percentile |" in text
        assert "| 2 | factory | 1 | 4h 10m | 4h 10m |" in text
        assert "ready and waiting 40% (of 1)" in text and "1 change has no lead time" in text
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

### Call 69

Command:
    grep -rn "ready_wait\|ready and waiting" docs/ README.md plugins/factory/README.md skills/ templates/ guide/ 2>/dev/null | head -20
Exit: 0
Output:
    docs/RETRO-SCORECARD.md:126:- **Status:** captured: `Sdlc-Lead`'s parts, and `process.lead`'s `shares` (`ready_wait`,
    docs/REFERENCE.md:1881:queued=<m> agents=<m> idle=<m> ready_wait=<m> landing=<m> source=<runs|transcripts|git>`, in
    docs/REFERENCE.md:1886:once), `idle` the rest of that span, `ready_wait` the time from ready to the landing, and
    docs/REFERENCE.md:1893:and `ready_wait` alone for a change built by hand, and `lead` and `landing` for a factory change,

### Call 70

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "ready_causes" 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split
    1 failed, 299 deselected in 0.83s

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    t = p.read_text()
    old = '''            shares[part] = {"share": share, "changes": len(had)}
        measured = {id(c) for c, _ in led}
        return {
            "measured": len(led), "unmeasured": len(changes) - len(led), "groups": rows,
            "ways": ways, "shares": shares,'''
    new = '''            shares[part] = {"share": share, "changes": len(had)}
        # 308 R5: `ready_wait` by cause, over the changes whose line carries all five fields.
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
        measured = {id(c) for c, _ in led}
        return {
            "measured": len(led), "unmeasured": len(changes) - len(led), "groups": rows,
            "ways": ways, "shares": shares, "ready_causes": causes,'''
    assert old in t
    t = t.replace(old, new, 1)
    old2 = '''    text = f"\\n\\nLead time's shares: {', '.join(said)}." if said else ""
        n = lead["unmeasured"]'''
    new2 = '''    text = f"\\n\\nLead time's shares: {', '.join(said)}." if said else ""
        causes = lead.get("ready_causes") or {}
        if causes:
            n = next(iter(causes.values()))["changes"]
            by = ", ".join(f"{READY_NAMES[k]} {round(v['share'] * 100)}%" for k, v in causes.items())
            text += f" Ready and waiting by cause (of {n}): {by}."
        n = lead["unmeasured"]'''
    assert old2 in t
    t = t.replace(old2, new2, 1)
    old3 = '''def _p85(ordered: list):'''
    new3 = '''# What a ready change waited on (`metrics.READY_CAUSES`, 308), as the report names each.
    READY_NAMES = {
        "checks": "its checks", "asked": "the person asked", "train": "a train",
        "slot": "a gate slot", "rest": "the rest",
    }  # fmt: skip


    def _p85(ordered: list):'''
    t = t.replace(old3, new3, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "ready_causes or lead" 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_without_a_lead_line_every_other_figure_is_as_it_was
    1 failed, 5 passed, 294 deselected in 4.00s

### Call 72

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "ready_causes or lead" 2>&1 | tail -2
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 294 deselected in 4.25s

### Call 73

Command:
    grep -n "cmd_accept\|def _ready\|def _repo\|def _change\|def _stage\|^def _" tests/test_land.py | head -50
Exit: 0
Output:
    2088:def _a_failed_run(root: Path, name: str = "cases-2026-11-18-1") -> str:
    2167:    code, out = _run(capsys, factory.cmd_accept, tree, "001")
    2181:    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    2206:    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    2209:    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    2588:def _nit(folder: Path, role: str, *nits: str) -> None:
    2716:    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    2727:    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
    2732:    assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 1
    2737:def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
    2745:def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    2838:def _resolving(tmp_path: Path, capsys, edit: tuple[str, str]) -> tuple[Path, Path]:
    2965:def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:
    2981:def _replies(
    3274:def _move(root: Path, n: int) -> None:
    3281:def _bound(root: Path, moves: int) -> None:
    3288:def _behind_by(root: Path, n: int, start: int = 0) -> None:
    3299:def _behind_entry(root: Path, capsys) -> dict:
    3374:    code = sdlc.cmd_accept(tree, "001")
    3381:def _pass_behaviour(folder: Path, n: int) -> None:

### Call 74

Command:
    sed -n 176,260p tests/test_land.py && sed -n 1875,1980p tests/test_land.py
Exit: 0
Output:
        tree = _ready(root, "rewritten", "rewritten's one")
        folder = _folder(tree)
        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
        record = folder / "build" / "land-accept.md"
        rows = _ledger_rows(tree)
        forged = "ACCEPT: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\n"
        source = tmp_path / "forged.md"
        source.write_text(forged, encoding="utf-8", newline="\n")
        (folder / "checks.md").write_text(CHECKS.replace("true", f"cp {source} {record}"), "utf-8")
        code, out = _run(capsys, factory.cmd_accept, tree, "001")
        assert (
            code == 1 and "build/land-accept.md isn't a record the script wrote" in (out["refusals"][0])
        ), out
        assert "this attempt was not recorded" in out["refusals"][0]
        assert record.read_text(encoding="utf-8") == forged, "never appended to"
        assert _ledger_rows(tree) == rows, "nothing vouched"


    def _forge(path: Path, head: str, build: str) -> None:

### Call 75

Command:
    grep -n "^CHECKS\b\|^CHECKS =" -A12 tests/test_land.py | head -20 && sed -n 440,475p tests/test_land.py
Exit: 0
Output:
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(_folder(tree), 1).write_text(
            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
        )


    def _held(tree: Path) -> Path:
        """134: a root whose register is the change's `entries.md`, so `sdlc.py`'s own readers read
        what the landing holds for close to file."""
        held = tree.parent / f"{tree.name}-held"
        (held / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
        source = _folder(tree) / factory.landing.ENTRIES
        text = source.read_text(encoding="utf-8") if source.is_file() else ""
        (held / ".sdlc" / "work" / "inbox.md").write_text(text, encoding="utf-8")
        return held


    def _config(root: Path, text: str) -> None:
        """The base branch's `.sdlc/config.toml`, committed on main before any change is made."""
        (root / ".sdlc").mkdir(exist_ok=True)

### Call 76

Command:
    sed -n 712,760p tests/test_land.py && grep -n "READ_ONLY_PROGRAMS = " -A8 plugins/factory/scripts/landing.py && grep -n "def _preflight" -A12 plugins/factory/scripts/landing.py
Exit: 0
Output:
    1075-READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    1076-READ_ONLY_GIT_REFUSED = ("--output", "--ext-diff", "--textconv")
    1077-# grep's flags that follow a symlink while recursing (GNU `-R`, BSD `-S` and `-O`, ugrep `-R` and
    1078-# `-S`), which the path rule can't see: a link inside the checkout read through to a file outside.
    1079-GREP_FOLLOWS = frozenset("RSO")
    1080-# GNU grep takes any unambiguous prefix of a long option, so every name with three or more
    1081-# characters after its `--` (`GREP_FOLLOWS_MIN`) that begins one of these is refused (`--der` on,
    307:def _preflight(folder: Path, worktree: Path) -> tuple[dict | None, str]:
    308-    """`sdlc.py preflight` on the change, from its worktree: its JSON, or None and what it said."""
    309-    _, pre, out = factory._sdlc(["preflight", folder.name], worktree, pinned=True)
    310-    return pre, out
    311-
    312-
    313-def read_proposals(folder: Path) -> tuple[dict[str, tuple], list[tuple[str, str]]]:
    314-    """What the approver proposed in `decision.md`: each undone item's disposition by its exact
    315-    text, as (`seed`, title), (`dropped`, reason) or (`bug`, severity, paths, title), a bug line
    316-    that doesn't read as one with no severity and no paths, and each `- RECOVER:` item as (the
    317-    path or group it covers, the way back with the lines under it, `read_recover()`)."""
    318-    path = folder / "decision.md"
    319-    undone = {}

### Call 77

Command:
    grep -rn "ACCEPT:" scripts plugins/factory/scripts | grep -v "^.*#" | head
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7511:    text = f"ACCEPT: {verdict}\n{earlier}\n{section}"

### Call 78

Command:
    sed -n 1,50p tests/test_land.py | grep -n "import\|^sdlc\|^factory\|needs_uv"
Exit: 0
Output:
    9:from __future__ import annotations
    11:import contextlib
    12:import importlib.util
    13:import io
    14:import json
    15:import re
    16:import shutil
    17:import subprocess
    18:import sys
    19:from pathlib import Path
    21:import pytest
    22:from factory_helpers import _recorded, said_calls
    23:from train_driver import drive_train
    29:    spec = importlib.util.spec_from_file_location(name, path)
    30:    mod = importlib.util.module_from_spec(spec)
    35:factory = _load("factory_landing", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    36:sdlc = _load("sdlc_for_landing", ROOT / "scripts" / "sdlc.py")
    41:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")

### Call 79

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()

    old_build = '''def accept_build(root: Path, folder: Path) -> str:
        """The build an accept attempt ran on: before the landing commits the change (`stage: test`),
        a digest of every path it touches outside its folder and of its `checks.md`, so the record,
        in the folder, never changes the identity it records; after, its commit (`landed_build()`)."""
        meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        if meta.get("stage") != "test":
            return landed_build(root)'''
    new_build = '''def accept_build(root: Path, folder: Path) -> str:
        """The build an accept attempt ran on: before the landing commits the change (`stage: build`,
        where `precheck` runs, and `stage: test`, the same digest at both, 308 R6), a digest of every
        path it touches outside its folder and of its `checks.md`, so the record, in the folder, never
        changes the identity it records; after, its commit (`landed_build()`)."""
        meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        if meta.get("stage") not in ("build", "test"):
            return landed_build(root)'''
    assert old_build in t
    t = t.replace(old_build, new_build, 1)

    old_accept = '''    build = accept_build(root, folder)
        _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
        code, found, said = _sdlc(["accept", folder.name], root)
        if found is None:
            why = f"sdlc.py accept: {said.strip()[-500:]}"
            return emit({"change": folder.name, "refusals": [why]}, 1)
        verdict = "PASS" if code == 0 and found.get("passed") else "FAIL"
        # Checked again after the checks ran, before the earlier record is read, as `cmd_gate()` does:
        # one rewritten meanwhile would be vouched along with this attempt.
        if why := _unvouched_refusal(root, folder, path):
            why = why.replace("nothing was run", "this attempt was not recorded")
            return emit({"change": folder.name, "refusals": [why]}, 1)
        attempt = len((read_gate_file(path) or {"attempts": []})["attempts"]) + 1
        lines = []
        for check in found.get("checks") or []:
            mark = "passed" if check.get("passed") else "failed"
            left = f", left {', '.join(check['left'])}" if check.get("left") else ""
            lines.append(f"- {check.get('name')}: exit {check.get('exit')}, {mark}{left}\\n")
            output = _placeholders(str(check.get("output") or ""), root).rstrip().splitlines()
            lines += [f"    {line}\\n" for line in output[-GATE_TAIL:]] or ["    (no output)\\n"]
        lines += [f"- problem: {_placeholders(str(w), root)}\\n" for w in found.get("problems") or []]
        section = f"## Attempt {attempt}\\n\\nVerdict: {verdict}\\nBuild: {build}\\n\\n" + (
            "".join(lines) or "- no checks\\n"
        )
        # The first line is the latest verdict; the attempts before it stay as they were.
        earlier = path.read_text(encoding="utf-8").partition("\\n")[2] if path.is_file() else ""
        earlier = earlier.rstrip("\\n") + "\\n" if earlier.strip() else ""
        path.parent.mkdir(parents=True, exist_ok=True)
        text = f"ACCEPT: {verdict}\\n{earlier}\\n{section}"
        try:
            _vouch(root, folder, path, text)
        except OSError as e:
            why = f"couldn't vouch for {path.relative_to(folder).as_posix()}, so wrote nothing: {e}"
            return emit({"change": folder.name, "refusals": [why]}, 1)
        path.write_text(text, encoding="utf-8", newline="\\n")
        out = {**found, "verdict": verdict, "attempt": attempt, "to": path.relative_to(root).as_posix()}
        return emit(out, 0 if verdict == "PASS" else 1)
    '''
    new_accept = '''    build = accept_build(root, folder)
        _record_land(root, folder, "checks" if _before_commit(folder) else "recheck")
        out, why = _accept_attempt(root, folder, build)
        if why:
            return emit({"change": folder.name, "refusals": [why]}, 1)
        return emit(out, 0 if out["verdict"] == "PASS" else 1)


    def _accept_attempt(root: Path, folder: Path, build: str) -> tuple[dict, str | None]:
        """Run change `folder`'s acceptance checks through `sdlc.py accept` and add the attempt on
        `build` to `build/land-accept.md`, vouched: what `cmd_accept()` and `cmd_precheck()` both run.
        `sdlc.py accept`'s JSON with the `verdict`, `attempt` and `to`; or why nothing was recorded."""
        path = accept_path(folder)
        code, found, said = _sdlc(["accept", folder.name], root)
        if found is None:
            return {}, f"sdlc.py accept: {said.strip()[-500:]}"
        verdict = "PASS" if code == 0 and found.get("passed") else "FAIL"
        # Checked again after the checks ran, before the earlier record is read, as `cmd_gate()` does:
        # one rewritten meanwhile would be vouched along with this attempt.
        if why := _unvouched_refusal(root, folder, path):
            return {}, why.replace("nothing was run", "this attempt was not recorded")
        lines = []
        for check in found.get("checks") or []:
            mark = "passed" if check.get("passed") else "failed"
            left = f", left {', '.join(check['left'])}" if check.get("left") else ""
            lines.append(f"- {check.get('name')}: exit {check.get('exit')}, {mark}{left}\\n")
            output = _placeholders(str(check.get("output") or ""), root).rstrip().splitlines()
            lines += [f"    {line}\\n" for line in output[-GATE_TAIL:]] or ["    (no output)\\n"]
        lines += [f"- problem: {_placeholders(str(w), root)}\\n" for w in found.get("problems") or []]
        attempt, why = _write_accept(root, folder, verdict, f"Verdict: {verdict}", build, lines)
        if why:
            return {}, why
        return {**found, "verdict": verdict, "attempt": attempt,
                "to": path.relative_to(root).as_posix()}, None  # fmt: skip


    def _write_accept(
        root: Path, folder: Path, head: str, mark: str, build: str, lines: list[str]
    ) -> tuple[int, str | None]:
        """Add an attempt to `build/land-accept.md`, vouched before it is written: `ACCEPT: <head>`
        first, the latest, the attempts before it as they were, then `## Attempt <n>` with its `mark`
        line (`Verdict: PASS`, `Verdict: FAIL`, or a held attempt's `Held: <why>`, which no reader
        takes for a verdict), its `Build:` and `lines`. The attempt's number, or why nothing was
        written."""
        path = accept_path(folder)
        attempt = len((read_gate_file(path) or {"attempts": []})["attempts"]) + 1
        section = f"## Attempt {attempt}\\n\\n{mark}\\nBuild: {build}\\n\\n" + (
            "".join(lines) or "- no checks\\n"
        )
        earlier = path.read_text(encoding="utf-8").partition("\\n")[2] if path.is_file() else ""
        earlier = earlier.rstrip("\\n") + "\\n" if earlier.strip() else ""
        path.parent.mkdir(parents=True, exist_ok=True)
        text = f"ACCEPT: {head}\\n{earlier}\\n{section}"
        try:
            _vouch(root, folder, path, text)
        except OSError as e:
            return 0, f"couldn't vouch for {path.relative_to(folder).as_posix()}, so wrote nothing: {e}"
        path.write_text(text, encoding="utf-8", newline="\\n")
        return attempt, None


    def cmd_precheck(root: Path, ident: str) -> int:
        """Clear change `ident`'s acceptance checks before it reaches `stage: test` (308 R7): at
        `stage: build`, its decision in, with a `checks.md` and its accept record vouched. When every
        check passes `landing.read_only_command()`, run them through `sdlc.py accept`, as
        `cmd_accept()` does, and record the `PASS` or `FAIL` attempt on `accept_build()`, adding the
        run's `since` and `until` to `runs/ready-waits.jsonl` (`READY_WAITS`, the `checks` cause close
        splits `ready_wait` by). Otherwise run nothing, and record a held attempt on the build as it
        stands with why. Never a landing step: no `runs/land-step.md`, no landing time. Exit 0 for
        any attempt recorded, 1 for a refusal, nothing written."""
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        out: dict = {"change": folder.name}
        meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
        path = accept_path(folder)
        if meta.get("stage") != "build":
            why = f"{folder.name} is at stage: {meta.get('stage')}: precheck runs only at stage: build"
        elif read_decision(folder)[0] is None:
            why = f"{folder.name} has no decision the script reads yet"
        elif not (folder / "checks.md").is_file():
            why = f"{folder.name} has no checks.md: nothing to run"
        else:
            why = _unvouched_refusal(root, folder, path)
        if why:
            return emit({**out, "refusals": [why]}, 1)
        checks, unread = landing._checks_now(folder, root)
        held = unread
        for check in checks if not held else []:
            if off := landing.read_only_command(check["command"], root):
                held = f"{check['name']}: `{check['command']}` isn't read-only: {off}"
                break
        build = accept_build(root, folder)
        if held:
            held = _placeholders(" ".join(held.split()), root)
            attempt, why = _write_accept(root, folder, "HELD", f"Held: {held}", build,
                                         [f"- held: {held}\\n"])  # fmt: skip
            if why:
                return emit({**out, "refusals": [why]}, 1)
            to = path.relative_to(root).as_posix()
            return emit({**out, "ran": False, "verdict": None, "held": held, "attempt": attempt,
                         "to": to})  # fmt: skip
        since = _utc_now()
        found, why = _accept_attempt(root, folder, build)
        if why:
            return emit({**out, "refusals": [why]}, 1)
        row = {"cause": "checks", "since": since, "until": _utc_now()}
        with (folder / READY_WAITS).open("a", encoding="utf-8", newline="\\n") as f:
            f.write(json.dumps(row) + "\\n")
        return emit({**found, **out, "ran": True, "held": None})


    @command(
        "precheck",
        "run a change's read-only acceptance checks before stage test, or hold them; at stage build",
        arg("id"),
    )
    def cli_precheck(root: Path, args) -> int:
        return cmd_precheck(root, args.id)
    '''
    assert old_accept in t, "accept body"
    t = t.replace(old_accept, new_accept, 1)
    p.write_text(t)
    EOF
    grep -n "def read_decision\|^import json\|runs/ready" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    112:import json
    2294:def read_decision(folder: Path, exhausted: bool = False) -> tuple[str | None, str | None]:
    7550:    run's `since` and `until` to `runs/ready-waits.jsonl` (`READY_WAITS`, the `checks` cause close

### Call 80

Command:
    uv run --group dev pytest -q tests/test_land.py -k "precheck or pass_recorded_at_build or checks_passed or accept" -n 4 2>&1 | tail -12
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-2988/popen-gw2/test_a_failed_held_or_stale_pr1/host/.claude/worktrees/001-edited/.sdlc/work

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test
    FAILED tests/test_land.py::test_precheck_runs_read_only_checks_and_marks_no_landing
    FAILED tests/test_land.py::test_land_question_says_checks_passed - FileNotFou...
    FAILED tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today[failed]
    FAILED tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today[held]
    FAILED tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today[stale]
    FAILED tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today[edited]
    7 failed, 10 passed in 19.38s

### Call 81

Command:
    uv run --group dev pytest -q tests/test_land.py -k "precheck or pass_recorded_at_build or checks_passed or accept" -n 4 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -24
Exit: 0
Output:
    E         Use -v to get more diff
    ____________________ test_land_question_says_checks_passed _____________________
        def test_land_question_says_checks_passed(tmp_path, capsys) -> None:
            """308 R11: a change whose checks passed on the build as it stands has each check `passed`,
            shown so under them; with every checked change passed the question says they passed and run
            tree, folder = _at_build(root, "passed")
    >       assert parts["checks"] == [{"name": "It runs", "command": "true", "passed": True}]
    E       AssertionError: assert [{'name': 'It...and': 'true'}] == [{'name': 'It...assed': True}]
    E
    E         At index 0 diff: {'name': 'It runs', 'command': 'true'} != {'name': 'It runs', 'command': 'true', 'passed': True}
    E         Use -v to get more diff
    _________ test_a_failed_held_or_stale_precheck_lands_as_today[failed] __________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-2989/popen-gw3/test_a_failed_held_or_stale_pr0')
    capsys = <_pytest.capture.CaptureFixture object at 0x106d5e960>, how = 'failed'
        @pytest.mark.parametrize("how", ["failed", "held", "stale", "edited"])
        def test_a_failed_held_or_stale_precheck_lands_as_today(tmp_path, capsys, how) -> None:
            since: the checks show unpassed, the question asks today's clause, and `land` must run
            checks = {"failed": CHECKS.replace("true", "false"),
    >       assert parts["checks"] and not any(c["passed"] for c in parts["checks"])
    >   assert parts["checks"] and not any(c["passed"] for c in parts["checks"])

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    t = t.replace('''CHECKS.replace("true", "grep -q one README.md"))
        code, out = _run(capsys, factory.cmd_precheck, tree, "001")
        assert (code, out["verdict"], out["ran"]) == (0, "FAIL", True), "README's first line changed"
        (folder / "checks.md").write_text(CHECKS.replace("true", "grep -q two README.md"), "utf-8")''',
    '''CHECKS.replace("true", "grep -q four README.md"))
        code, out = _run(capsys, factory.cmd_precheck, tree, "001")
        assert (code, out["verdict"], out["ran"]) == (0, "FAIL", True), "README has no four"
        (folder / "checks.md").write_text(CHECKS.replace("true", "grep -q three README.md"), "utf-8")''', 1)
    p.write_text(t)
    EOF
    grep -n "grep -q four" tests/test_land.py
Exit: 0
Output:
    1968:    tree, folder = _at_build(root, "prechecked", CHECKS.replace("true", "grep -q four README.md"))

### Call 83

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    old = '''    ledger = factory.read_ledger(folder)
        confirms = factory.approver_weighing(folder)[2]
        return {
            "checks": [{"name": c["name"], "command": c["command"]}
                       for c in (pre.get("checks") or {}).get("checks") or []],'''
    new = '''    ledger = factory.read_ledger(folder)
        confirms = factory.approver_weighing(folder)[2]
        checks = (pre.get("checks") or {}).get("checks") or []
        # Passed when its accept record is a current `PASS` (308 R11): `precheck`'s during the build,
        # or `accept`'s since, on the build and `checks.md` as they stand.
        passed = bool(checks) and _accept_state(root or folder.parents[2], folder) == "PASS"
        return {
            "checks": [{"name": c["name"], "command": c["command"], "passed": passed}
                       for c in checks],'''
    assert old in t
    t = t.replace(old, new, 1)

    old = '''        lines += listed("Acceptance checks", [f"{k['name']}: {k['command']}" for k in c["checks"]])'''
    new = '''        lines += listed("Acceptance checks", [
                f"{k['name']}: {k['command']}"
                + (" (passed on the build as it stands)" if k.get("passed") else "")
                for k in c["checks"]
            ])  # fmt: skip'''
    assert old in t
    t = t.replace(old, new, 1)

    old = '''    if any(c["checks"] for c in batch):
            # Again as stacked, by the loop itself while `checks.md` is the file this yes covers.
            parts.append("its acceptance checks run as shown, and again as stacked")'''
    new = '''    checked = [c for c in batch if c["checks"]]
        if checked and all(k.get("passed") for c in checked for k in c["checks"]):
            # Passed before the landing (308 R11), and run again as stacked by the loop itself.
            parts.append("its acceptance checks passed as shown, and run again as stacked")
        elif checked:
            # Again as stacked, by the loop itself while `checks.md` is the file this yes covers.
            parts.append("its acceptance checks run as shown, and again as stacked")'''
    assert old in t
    t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "precheck or pass_recorded_at_build or checks_passed or accept or landing_question" -n 4 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -24
Exit: 0
Output:
    19 passed in 12.48s

### Call 84

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    reps = [
    ('''    """What the batch's yes approves for change `folder`, each part empty when it has none: its
        acceptance checks, its person's steps''',
    '''    """What the batch's yes approves for change `folder`, each part empty when it has none: its
        acceptance checks, each `passed` when its accept record is a current `PASS` (`_accept_state()`,
        308 R11), its person's steps'''),
    ('''    has: its checks, its person's steps, its cases and their cap,''',
    '''    has: its checks (each passed one saying so), its person's steps, its cases and their cap,'''),
    ('''    with its approver's impact or the one the person gives; a clause for the checks
        (run as shown, and again as stacked), the person's steps''',
    '''    with its approver's impact or the one the person gives; a clause for the checks
        (passed as shown, and run again as stacked, when every change with checks has them `passed`,
        308 R11; else run as shown, and again as stacked), the person's steps'''),
    ]
    for a, b in reps:
        assert a in t, a
        t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py -n 6 2>&1 | tail -4
Exit: 0
Output:
    tests/test_land.py:553: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_land_check_shows_each_changes_checks_cases_notes_decisions_and_recovery
    1 failed, 146 passed in 78.52s (0:01:18)

### Call 85

Command:
    sed -n 545,560p tests/test_land.py
Exit: 0
Output:
            "DECISION: READY\n\nFine.\n\n- IMPACT: minor — a test change\n"
            "- UNDONE: Rename the flag → dropped: the flag went away in round 2\n"
            "- RECOVER: deploy/: fix forward: a release without deploy/run.sh\n",
            encoding="utf-8",
        )
        _with_cases(monkeypatch, ["ship-basic"])
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        by = {c["change"]: c for c in batch["batch"]}
        assert by[full.name]["checks"] == [{"name": "It runs", "command": "true"}]
        assert by[full.name]["cases"] == {"scope": ["ship-basic"], "cap_usd": 5, "noted": False,
                                          "failed": [], "environment": [], "skipped": None,
                                          "run": None}  # fmt: skip
        assert by[full.name]["undone"] == [
            {"line": 3, "text": "Page the list", "seed": "Page the list"},
            {"line": 5, "text": "Rename the flag", "dropped": "the flag went away in round 2"},
        ]

### Call 86

Command:
    uv run --group dev pytest -q "tests/test_land.py::test_land_check_shows_each_changes_checks_cases_notes_decisions_and_recovery" 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 23.12s

### Call 87

Command:
    grep -n "handback" tests/*.py | head -20
Exit: 0
Output:
    tests/test_autopilot.py:1136:def test_a_handback_is_finished_as_done_is(tmp_path, capsys, monkeypatch) -> None:
    tests/test_autopilot.py:1137:    """272: `handback`, a decision in at `stage: build`, is taken as `done` is: `finish()` holds or
    tests/test_autopilot.py:1146:            "handback",
    tests/test_board.py:911:def test_a_handback_step_fills_the_track(repo) -> None:
    tests/test_board.py:912:    """272: a reading that named `handback` (the decision in, the change still at `stage: build`)
    tests/test_board.py:914:    _run_at(repo, "handback", None)  # no decision.md: the step record alone fills the track
    tests/test_factory_loop.py:244:    """272: a readable decision at `stage: build` reads `handback`, the move to `stage: test` a
    tests/test_factory_loop.py:251:    assert (out["next"], out["decision"], out["round"]) == ("handback", "READY", None), out
    tests/test_skills.py:2369:    handback = skill.split("- **`handback`**", 1)[1].split("- **`", 1)[0]
    tests/test_skills.py:2370:    assert "scripts/factory.py stage <NNN> test" in handback, handback

### Call 88

Command:
    sed -n 200,265p tests/test_factory_loop.py && sed -n 2355,2375p tests/test_skills.py
Exit: 0
Output:
    def test_the_build_skill_handles_every_step_verdicts_names() -> None:
        """112 R14: every step `loop_state()` (in `run_state.py`, 171) can name has a bullet in the
        build skill's loop, saying what the supervisor does there: a step with none is one it has no
        move for, which is how a hand step creeps in."""
        source = (FACTORY / "scripts" / "run_state.py").read_text(encoding="utf-8")
        body = source.split("def loop_state(", 1)[1].split("\ndef ", 1)[0]
        steps = set(re.findall(r'out\["next"\](?:, [^=]+)? = "([a-z]+)"', body))
        assert {"build", "decide", "upgrade", "spec", "stop", "done"} <= steps, steps
        skill = (FACTORY / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")
        missing = sorted(s for s in steps if f"- **`{s}`**" not in skill)
        assert missing == [], f"steps verdicts names with no bullet in the build skill: {missing}"
        # 272: the hand-back is a step the loop names, its one command the move to `stage: test`.
        handback = skill.split("- **`handback`**", 1)[1].split("- **`", 1)[0]
        assert "scripts/factory.py stage <NNN> test" in handback, handback
        assert "3. **Hand it back.**" not in skill, "the hand-back is the loop's step, not a line"


    def test_every_place_that_takes_a_nit_in_names_the_marker() -> None:
        """181 R4: a landing retires only the nits on a `Nits taken in:` line, so every word that

### Call 89

Command:
    grep -n "^def loop_state" -A30 plugins/factory/scripts/run_state.py | head -40 && grep -n "^def _change\|^def _verdicts\|^def _round" -A12 tests/test_factory_loop.py | head -50
Exit: 0
Output:
    138-    rounds, problems, run = factory._rounds_at_depth(root, folder, cfg)
    139-    last = rounds[-1] if rounds else None
    140-    changes = last and any(v["verdict"] == "CHANGES" for v in last["reviews"].values())
    141-    kept = bool(last and last["verified"] and last["verified"]["kept"])
    142-    # A restarted or upgraded run's rounds count from its restart or its upgrade, the newer: round
    143-    # R or P is its first.
    144-    restart, upgrade = run["restart"], run["upgrade"]
    145-    first = max(restart["round"] if restart else 1, upgrade["round"] if upgrade else 1)
    146-    exhausted = bool(last and last["complete"] and changes and kept)
    147-    exhausted = exhausted and last["round"] - first + 1 >= run["rounds"]
    148-    # A light run's docs round (271): due once its last light round keeps doc changes alone,
    149-    # which then don't exhaust it; counted in its limit from then on.
    150-    docs = run["docs_round"]
    151-    due = bool(docs and last and not docs["built"] and docs["round"] == last["round"] + 1)
    152-    exhausted = exhausted and not due
    153-    stuck, untestable = early_stop(folder, rounds, first)
    154-    exhausted = exhausted or bool(stuck or untestable)
    155-    decision, problem = factory.read_decision(folder, exhausted)
    156-    problems += [problem] if problem else []
    157-    tip = factory._git(root, "rev-parse", "--short", "HEAD")

### Call 90

Command:
    sed -n 1,120p tests/test_factory_loop.py | grep -n "def \|NAME\|stage" | head -30
Exit: 0
Output:
    1:"""`factory.py`'s loop: its config, `start` and `stage`, which step `verdicts` reads next, the
    20:    NAME,
    55:def test_config_defaults_and_its_warnings(tmp_path: Path) -> None:
    84:def test_light_is_a_table_checked_like_the_top_level(tmp_path: Path) -> None:
    102:def test_max_runs_is_shown_before_the_cost_is_approved() -> None:
    114:    "tier, stage, purpose, ok",

### Call 91

Command:
    sed -n 10,50p tests/test_factory_loop.py && grep -n "^def _change\|^NAME" -A20 tests/factory_helpers.py | head -50
Exit: 0
Output:
    58-    tmp_path: Path,
    59-    tier: int = 2,
    60-    stage: str = "design",
    61-    branch: str = NAME,
    62-    config: str | None = None,
    63-) -> Path:
    64-    root = tmp_path / "repo"
    65-    root.mkdir(parents=True)
    66-    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    67-    if config is not None:
    68-        (root / ".sdlc").mkdir()
    69-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    70-    _git(root, "init", "-q", "-b", "main")
    71-    _git(root, "add", "-A")
    72-    _git(root, "commit", "-q", "-m", "init")
    73-    _git(root, "checkout", "-q", "-b", branch)
    74-    folder = root / ".sdlc" / "work" / NAME
    75-    folder.mkdir(parents=True)
    76-    (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
    77-    for artifact in ("spec.md", "plan.md"):

### Call 92

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "precheck_before_handback" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'PASS', 'chan..., 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': True, ...}], 'decision': 'READY',
    E       assert ('handback', 'READY', None) == ('precheck', 'READY', None)
    E
    E         At index 0 diff: 'handback' != 'precheck'
    E         Use -v to get more diff

### Call 93

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/run_state.py")
    t = p.read_text()
    old = '''    elif decision and stage == "build":
            # The move to `stage: test` is a step the loop names (272), never one to remember; only
            # `stage` writes it, so a change still at `build` reads `handback` until it has run.
            out["next"] = "handback"'''
    new = '''    elif decision and stage == "build" and not prechecked(root, folder):
            # Its acceptance checks cleared before ready (308 R8): `precheck` runs them, or holds
            # them, and records an attempt on the build as it stands, after which this reads on.
            out["next"] = "precheck"
        elif decision and stage == "build":
            # The move to `stage: test` is a step the loop names (272), never one to remember; only
            # `stage` writes it, so a change still at `build` reads `handback` until it has run.
            out["next"] = "handback"'''
    assert old in t
    t = t.replace(old, new, 1)
    old = '''def loop_state('''
    new = '''def prechecked(root: Path, folder: Path) -> bool:
        """Whether change `folder` needs no `precheck` (308 R8): it has no `checks.md`, or its
        vouched `build/land-accept.md` holds an attempt (a pass, a failure or a held one) on the build
        as it stands (`factory.accept_build()`). Read from files and git alone, running nothing."""
        if not (folder / "checks.md").is_file():
            return True
        path = factory.accept_path(folder)
        if not path.is_file() or not factory.vouched(root, folder, path):
            return False
        build = factory.accept_build(root, folder)
        return any(a["build"] == build for a in (factory.read_gate_file(path) or {"attempts": []})[
            "attempts"])


    def loop_state('''
    t = t.replace(old, new, 1)
    old = '''reading no state file but `runs/mended`, the vouched `runs/parked.md`, the vouched
    `runs/edited.md` (an agent's edit of `decisions.md` or
    `spec.md`, a stop), the vouched answered records'''
    new = '''reading no state file but `runs/mended`, the vouched `runs/parked.md`, the vouched
    `runs/edited.md` (an agent's edit of `decisions.md` or
    `spec.md`, a stop), the vouched `build/land-accept.md` and whether `checks.md` exists (whether
    `precheck` has recorded an attempt on the build as it stands, `prechecked()`, 308), the vouched
    answered records'''
    assert old in t
    t = t.replace(old, new, 1)
    p.write_text(t)

    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''    "upgrade", "spec", "parked", "direct", "handback", "done", "stop",
    )  # fmt: skip'''
    new = '''    "upgrade", "spec", "parked", "direct", "precheck", "handback", "done", "stop",
    )  # fmt: skip'''
    assert old in t
    t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_loop.py tests/test_modules.py tests/test_factory_park.py -n 4 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    FAILED tests/test_factory_park.py::test_every_step_has_a_row_and_a_bound - As...
    2 failed, 269 passed in 28.69s

### Call 94

Command:
    uv run --group dev pytest -q "tests/test_modules.py::test_the_line_between_script_and_module_holds" 2>&1 | grep -E "^E  " | head -8
Exit: 0
Output:
    E       AssertionError: factory.py calls these in landing.py; they should stay: ['_checks_now', 'read_only_command']
    E       assert not ['_checks_now', 'read_only_command']

### Call 95

Command:
    grep -n "landing.cmd_land_check\|\"land-check\"" -B2 -A6 plugins/factory/scripts/factory.py | head -20; grep -n "LANDING_NAMES\|def test_the_line_between_script_and_module_holds" -A25 tests/test_modules.py | sed -n 1,60p | grep -n "landing\|LANDING" 
Exit: 0
Output:
    230-
    231-# The change-folder names `sdlc.py` gives: three digits at least, then the slug.
    232-DIR_RE = re.compile(r"^(\d{3,})-([a-z0-9][a-z0-9-]*)$")
    --
    9487-
    9488-@command(
    9489:    "land-check",
    9490-    "the batch to land, its signals, and whether clear",
    9491-    arg("ids", nargs="*"),
    9492-)
    9493-def cli_land_check(root: Path, args) -> int:
    9494:    return landing.cmd_land_check(root, args.ids)
    9495-
    9496-
    1:75:LANDING_NAMES = {
    28:212:        LANDING_NAMES,
    30:214-        id="landing",
    38:222-        [LANDING_PY, EVIDENCE_PY, PARKING_PY],
    47:231-        [LANDING_PY, RUN_STATE_PY, EVIDENCE_PY, PARKING_PY],
    55:312:        pytest.param(FACTORY_PY, LANDING_PY, LANDING_NAMES, id="landing"),

### Call 96

Command:
    sed -n 205,228p plugins/factory/scripts/factory.py
Exit: 0
Output:
        for name in [*HELP_ORDER, *(n for n in COMMANDS if n not in HELP_ORDER)]:
            entry = COMMANDS[name]
            p = sub.add_parser(name, help=entry.about)
            for spec in entry.specs:
                if spec[0] == "group":
                    group = p.add_mutually_exclusive_group(required=spec[1])
                    for _, names, kwargs in spec[2]:
                        group.add_argument(*names, **kwargs)
                else:
                    p.add_argument(*spec[1], **spec[2])
        return ap


    HELP_ORDER = (
        "config", "start", "seed", "open-seed", "fresh", "verdicts", "decisions", "ask", "carry",
        "defuse", "snapshot", "gate", "check", "park", "shots", "write-spec", "stage", "hold",
        "restart", "upgrade", "move",
        "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
        "cases", "land-fix", "ready", "escapes", "report-dir", "score", "slice", "answer", "autopilot",
    )  # fmt: skip

### Call 97

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    f = Path("plugins/factory/scripts/factory.py")
    t = f.read_text()
    start = t.index("def cmd_precheck(root: Path, ident: str) -> int:")
    end = t.index('@command(\n    "precheck",')
    body = t[start:end]
    t = t[:start] + t[end:]
    t = t.replace('''def cli_precheck(root: Path, args) -> int:
        return cmd_precheck(root, args.id)''', '''def cli_precheck(root: Path, args) -> int:
        return landing.cmd_precheck(root, args.id)''', 1)
    t = t.replace('''    "restart", "upgrade", "move",
        "agent",''', '''    "restart", "upgrade", "move", "precheck",
        "agent",''', 1)
    f.write_text(t)

    # Rewrite factory names to factory.<name> for landing.py.
    names = ["find_change", "emit", "frontmatter", "accept_path", "read_decision", "_unvouched_refusal",
             "accept_build", "_placeholders", "_write_accept", "_utc_now", "_accept_attempt", "READY_WAITS"]
    for n in names:
        body = re.sub(rf"(?<![\w.]){re.escape(n)}\(" if n != "READY_WAITS" else rf"(?<![\w.]){n}\b",
                      f"factory.{n}(" if n != "READY_WAITS" else f"factory.{n}", body)
    body = body.replace("landing._checks_now", "_checks_now").replace("landing.read_only_command", "read_only_command")
    body = body.replace("`landing.read_only_command()`", "`read_only_command()`")
    l = Path("plugins/factory/scripts/landing.py")
    lt = l.read_text()
    anchor = "def _note_says(folder: Path, line_re: re.Pattern) -> bool:"
    assert anchor in lt
    lt = lt.replace(anchor, body.rstrip() + "\n\n\n" + anchor, 1)
    l.write_text(lt)
    EOF
    grep -n "def cmd_precheck" -A60 plugins/factory/scripts/landing.py | head -70
Exit: 0
Output:
    1360-    since = factory._utc_now()
    1361-    found, why = factory._accept_attempt(root, folder, build)
    1362-    if why:
    1363-        return factory.emit({**out, "refusals": [why]}, 1)
    1364-    row = {"cause": "checks", "since": since, "until": factory._utc_now()}
    1365-    (folder / factory.READY_WAITS).parent.mkdir(parents=True, exist_ok=True)
    1366-    with (folder / factory.READY_WAITS).open("a", encoding="utf-8", newline="\n") as f:
    1367-        f.write(json.dumps(row) + "\n")
    1368-    return factory.emit({**found, **out, "ran": True, "held": None})
    1369-
    1370-
    1371-def _note_says(folder: Path, line_re: re.Pattern) -> bool:
    1372-    """Whether `findings.md`'s note, before its first finding, holds a line `line_re` reads."""
    1373-    path = folder / "findings.md"
    1374-    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
    1375-        if line.startswith("## "):
    1376-            break
    1377-        if line_re.match(line.strip()):
    1378-            return True
    1379-    return False

### Call 98

Command:
    python3 - <<'EOF'
    from pathlib import Path
    l = Path("plugins/factory/scripts/landing.py")
    t = l.read_text()
    old = t[t.index('    """Clear change `ident`\'s acceptance checks before'):t.index('any attempt recorded, 1 for a refusal, nothing written."""')+len('any attempt recorded, 1 for a refusal, nothing written."""')]
    new = '''    """Clear change `ident`'s acceptance checks before it reaches `stage: test` (308 R7): at
        `stage: build`, its decision in, with a `checks.md` and its accept record vouched. When every
        check passes `read_only_command()`, run them through `sdlc.py accept`, as `factory.py
        accept` does (`factory._accept_attempt()`), and record the `PASS` or `FAIL` attempt on
        `factory.accept_build()`, adding the run's `since` and `until` to `runs/ready-waits.jsonl`
        (`factory.READY_WAITS`, the `checks` cause close splits `ready_wait` by). Otherwise run
        nothing, and record a held attempt on the build as it stands, with why. The landing's checks
        cleared early, so it lives here, beside `_accept_state()`, which reads what it records. Never
        a landing step: no `runs/land-step.md`, no landing time. Exit 0 for any attempt recorded, 1
        for a refusal, nothing written."""'''
    t = t.replace(old, new, 1)
    l.write_text(t)
    for name in ("tests/test_land.py",):
        p = Path(name)
        s = p.read_text().replace("factory.cmd_precheck", "factory.landing.cmd_precheck")
        p.write_text(s)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py scripts/ tests/ >/dev/null; uv run --group dev ruff check scripts plugins tests 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    869 |     with its approver's impact or the one the person gives; a clause for the checks
    870 |     (passed as shown, and run again as stacked, when every change with checks has them `passed`,
    871 |     308 R11; else run as shown, and again as stacked), the person's steps (run or confirmed by the person),
        |                                                                                                     ^^^^^^^
    872 |     the cases, the base branch's build at the tip (a change
    873 |     whose `build` is true, `build_due()`), for failed or skipped cases approved as shown, for the
        |

    E501 Line too long (102 > 100)
        --> tests/test_land.py:1923:101
         |
    1923 | # ------------------------------------------------- checks cleared before ready (308 R6, R7, R11, R12)
         |                                                                                                     ^^

    Found 3 errors.
    [This command modified 6 files you've previously read: tests/test_archive.py, tests/test_factory_loop.py, plugins/factory/scripts/landing.py, tests/test_land.py, scripts/metrics.py and 1 more. Call Read before editing.]

### Call 99

Command:
    git status --short && uv run --group dev ruff check scripts plugins tests 2>&1 | grep -E "^\s+--> " 
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/
       --> plugins/factory/scripts/landing.py:612:101
       --> plugins/factory/scripts/landing.py:871:101
        --> tests/test_land.py:1923:101

### Call 100

Command:
    sed -n 608,615p plugins/factory/scripts/landing.py && sed -n 866,876p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def land_shown(batch: list[dict]) -> str:
        """What the batch's question calls `as shown`, for the dialog to show beside its yes: each
        change by its name and intent's title, its approver's impact (or none proposed) right under
        it (275 R1), then each part `land_parts()` gives it, only those it
        has: its checks (each passed one saying so), its person's steps, its cases and their cap, each undone note with its
        disposition, each assumed decision with what the build assumed and the approver's reason
        (`_assumed_shown()`), each
        default the approver settled with its reason, its `How to recover:` lines, the agents' nits
        batch: list[dict], base: str, moves: int | None = None, gated: bool = True
    ) -> str:
        """The batch's question, worded here so the skill never words its own: each change shipped
        with its approver's impact or the one the person gives; a clause for the checks
        (passed as shown, and run again as stacked, when every change with checks has them `passed`,
        308 R11; else run as shown, and again as stacked), the person's steps (run or confirmed by the person),
        the cases, the base branch's build at the tip (a change
        whose `build` is true, `build_due()`), for failed or skipped cases approved as shown, for the
        dispositions and confirmations, for the agents' nits to file, and for `How to recover:`, each
        only when some change in the batch has one, and the cases' total ceiling, the cap per change
        with any; what the train does (stacked in this order, gated once at the

### Call 101

Command:
    python3 - <<'EOF'
    from pathlib import Path
    l = Path("plugins/factory/scripts/landing.py")
    t = l.read_text()
    t = t.replace('''    has: its checks (each passed one saying so), its person's steps, its cases and their cap, each undone note with its
        disposition,''', '''    has: its checks (each passed one saying so), its person's steps, its cases and their cap,
        each undone note with its disposition,''', 1)
    t = t.replace('''    308 R11; else run as shown, and again as stacked), the person's steps (run or confirmed by the person),
        the cases,''', '''    308 R11; else run as shown, and again as stacked), the person's steps (run or confirmed by
        the person), the cases,''', 1)
    l.write_text(t)
    p = Path("tests/test_land.py")
    s = p.read_text().replace("# ------------------------------------------------- checks cleared before ready (308 R6, R7, R11, R12)",
                              "# ------------------------------------------ checks cleared before ready (308 R6, R7, R11, R12)")
    p.write_text(s)
    EOF
    uv run --group dev ruff check scripts plugins tests 2>&1 | tail -1 && uv run --group dev pytest -q tests/test_modules.py tests/test_factory_loop.py tests/test_land.py -k "precheck or pass_recorded or checks_passed or line_between or every_step" -n 4 2>&1 | tail -3
Exit: 0
Output:
    Found 1 error.
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    1 failed, 15 passed in 6.27s

### Call 102

Command:
    uv run --group dev ruff check scripts plugins tests 2>&1 | grep -B3 -A6 "^E\|-->" | head -12; uv run --group dev pytest -q "tests/test_modules.py::test_the_line_between_script_and_module_holds" 2>&1 | grep -E "^E  " | head -4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (118 > 100)
       --> plugins/factory/scripts/landing.py:613:101
        |
    611 |     it (275 R1), then each part `land_parts()` gives it, only those it
    612 |     has: its checks (each passed one saying so), its person's steps, its cases and their cap,
    613 |     each undone note with its disposition, each assumed decision with what the build assumed and the approver's reason
        |                                                                                                     ^^^^^^^^^^^^^^^^^^
    614 |     (`_assumed_shown()`), each
    E       AssertionError: factory.py calls these in landing.py; they should stay: ['cmd_precheck']
    E       assert not ['cmd_precheck']

### Call 103

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    t = p.read_text()
    old = '''    "checks_clearance",
        "checks_sha",
    }'''
    new = '''    "checks_clearance",
        "checks_sha",
        # 308 R7: the landing's acceptance checks cleared before ready, beside `_accept_state()`.
        "cmd_precheck",
    }'''
    assert old in t
    p.write_text(t.replace(old, new, 1))
    l = Path("plugins/factory/scripts/landing.py")
    t = l.read_text()
    t = t.replace('''    has: its checks (each passed one saying so), its person's steps, its cases and their cap,
        each undone note with its disposition, each assumed decision with what the build assumed and the approver's reason
        (`_assumed_shown()`), each''', '''    has: its checks (each passed one saying so), its person's steps, its cases and their cap,
        each undone note with its disposition, each assumed decision with what the build assumed and
        the approver's reason (`_assumed_shown()`), each''', 1)
    l.write_text(t)
    EOF
    uv run --group dev ruff check scripts plugins tests 2>&1 | tail -1 && uv run --group dev pytest -q tests/test_modules.py tests/test_factory_loop.py tests/test_factory_park.py -n 4 2>&1 | tail -3
Exit: 0
Output:
    All checks passed!
    =========================== short test summary info ============================
    FAILED tests/test_factory_park.py::test_every_step_has_a_row_and_a_bound - As...
    1 failed, 270 passed in 30.20s

### Call 104

Command:
    uv run --group dev pytest -q tests/test_factory_park.py tests/test_factory_docs.py tests/test_feature_map.py -n 4 2>&1 | tail -6
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .......................................................................  [100%]
    71 passed in 6.29s

### Call 105

Command:
    grep -n "accept\|land-check" docs/FEATURES.md | head; grep -n "factory.py accept\|\`accept\`" plugins/factory/README.md | head
Exit: 0
Output:
    54:- **`acceptance checks`**: the commands a change's `checks.md` holds, each proving what only a revert could break, run by `sdlc.py accept` at ship and at a landing; called "acceptance" after a doc's first use and on labels. Never a perso
    57:- **`verification`**: the umbrella for did we build it right: the gates, the reviews, the arbiter and the acceptance checks together. Specified: `guide/review.md`. Depends on: `gate`, `acceptance checks`, `arbiter`, `finding`.
    108:- **`stage: test`**: built; the gate and the acceptance checks are run, and a factory run waits here for its landing. Specified: `guide/process.md`. Depends on: `gate`.
    165:- **`checks.md`**: a change's acceptance checks, each a block ship reruns before it commits. Specified: `templates/checks.md`. Depends on: `change`.
    172:  and command, run then through `factory.py accept` behind the harness's own prompt (a failure
    242:  on it, the train stops before copying from it, a hand gate clears nothing, and `gate` and `accept`
    339:  batch never passes itself over it, autopilot holds the change for you, and no agent, `accept` or
    894:checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved, each recording
    895:its step before the commit; the loop runs `accept` itself only as stacked and cleared, and the

### Call 106

Command:
    sed -n 860,905p plugins/factory/README.md && grep -n "factory" docs/FEATURES.md | head -20 && grep -n "def test" tests/test_feature_map.py | head -30
Exit: 0
Output:
    96:- **`/sdlc-factory:decide`**: walks the person through a change's open decisions and records their answers. Specified: `plugins/factory/skills/decide/SKILL.md`. Depends on: `decisions.md`.
    97:- **`/sdlc-factory:land`**: lands a batch of ready changes as one train: each shipped and closed in order, the gate run at the tip. Specified: `plugins/factory/skills/land/SKILL.md`. Depends on: `/sdlc:ship`, `/sdlc:close`, `Sdlc-Landed`
    98:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans the register's se
    99:- **`/sdlc-factory:eval`**: replays the factory's reviewers on the diffs that let real bugs through, and scores which would have caught each. Specified: `plugins/factory/skills/eval/SKILL.md`. Depends on: `seed`, `factory`.
    100:- **`/sdlc-factory:review`**: reviews code no change touches and proposes what it finds as bugs. Specified: `plugins/factory/skills/review/SKILL.md`. Depends on: `seed`, `factory`.
    108:- **`stage: test`**: built; the gate and the acceptance checks are run, and a factory run waits here for its landing. Specified: `guide/process.md`. Depends on: `gate`.
    150:- **`Building`**: code, by hand or in a factory's rounds. Specified: `scripts/board.html`. Depends on: `stage: build`.
    155:- **`step track`**: a factory run's round as a row of its steps, the current one timed. Specified: `scripts/board.html`. Depends on: `factory`.
    166:- **`decisions.md`**: a factory change's ledger of decisions, blocking and assumed, and the person's answers. Specified: `plugins/factory/README.md`. Depends on: `factory`.
    175:- **`Sdlc-Mode`**: how the change was run: by hand or by the factory. Specified: `scripts/metrics.py`. Depends on: `change`.
    179:- **`Sdlc-Role`**: each agent role's runs, time, tokens, model and behaviour counts. Specified: `scripts/metrics.py`. Depends on: `factory`.
    79:def test_every_fixed_term_has_an_entry() -> None:
    89:def test_the_feature_map_points_at_real_things() -> None:
    110:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    126:def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
    141:def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    150:def test_every_vocabulary_term_has_an_entry() -> None:
    279:def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    313:def test_no_file_names_a_retired_name(tmp_path: Path) -> None:
    334:def test_agents_md_fits_100_columns() -> None:

### Call 107

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    t = p.read_text()
    old = "`gate`, `fix`, `review`, `arbitrate`, `rework`, `decide`, `upgrade`, `spec`, `approve`, `parked`,\n`handback`, `done` or `stop`, each a row of *The loop's states*)"
    new = "`gate`, `fix`, `review`, `arbitrate`, `rework`, `decide`, `upgrade`, `spec`, `approve`, `parked`,\n`precheck`, `handback`, `done` or `stop`, each a row of *The loop's states*)"
    assert old in t
    t = t.replace(old, new, 1)
    old = "its step before the commit; the loop runs `accept` itself only as stacked and cleared, and the\napprover's judgement of changed checks, `agent --task land-checks`);"
    new = ("its step before the commit; the loop runs `accept` itself only as stacked and cleared, and the\n"
           "approver's judgement of changed checks, `agent --task land-checks`), and the same checks cleared\n"
           "before a change leaves its build (`precheck`, run only when every command is on the read-only\n"
           "list, else held, an attempt recorded either way and never a landing step, so the landing's\n"
           "question shows them passed and runs them only again as stacked);")
    assert old in t
    t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 108

Command:
    sed -n 340,380p tests/test_factory_depth.py && sed -n 445,465p tests/test_factory_depth.py && grep -n "def seed_question" -A30 plugins/factory/scripts/factory.py | grep -n "run_clauses"
Exit: 0
Output:
    def test_the_build_question_carries_on_an_upgraded_run(tmp_path, capsys) -> None:
        root, folder = _tier1_run(tmp_path, config='[review]\nsensitive = ["src/auth/"]\n')
        _upgraded(root, folder)
        assert _question(root, capsys) == (
            f"Write this spec and carry on {NAME}'s factory run as Tier 2: the builder, resumed, "
            "rewrites plan.md against it and builds round 2, with no gate configured, code, security, "
            "test and behaviour review it in up to 3 more rounds (or code, test and behaviour in up "
            "to 2 rounds, plus one docs-only round when the last keeps only doc changes, when the "
            "diff touches no sensitive path), an arbiter weighs each round's "
            "findings, the approver decides, at most 29 more agent runs, agents in auto, all left "
            "uncommitted at stage: test? (yes / revise a requirement / change the reviewers or "
            "rounds / no)"
        )


    def test_no_build_question_for_a_refusal_or_a_tier_1_spec(tmp_path, capsys) -> None:
        root = _change(tmp_path, 2, "test")
        assert _question(root, capsys) is None, "a test change with no decision is refused"
        _, out = _run(capsys, factory.cmd_start, _change(tmp_path / "b", 1, "plan"), "008", "spec")
    28:8471-    question += run_clauses(start, check, sensitive)

### Call 109

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    t = p.read_text()
    old = '''TAIL = (
        "an arbiter weighs each round's findings, the approver decides, at most 29 agent runs, agents "
        "in auto, all left uncommitted at stage: test?"
    )
    '''
    new = '''TAIL = (
        "an arbiter weighs each round's findings, the approver decides, its acceptance checks run "
        "before stage: test when every command is on the read-only list, at most 29 agent runs, "
        "agents in auto, all left uncommitted at stage: test?"
    )


    def test_build_question_names_the_precheck(tmp_path, capsys) -> None:
        """308 R9: the build's yes names the `precheck` step its run takes, in the run clauses
        `build_question()` and `seed_question()` share."""
        said = "its acceptance checks run before stage: test when every command is on the read-only list"
        assert said in _question(_change(tmp_path, 2, "design"), capsys)
        start = {"reviewers": ["code"], "rounds": 3, "ui": {}, "max_runs": 9, "mode": "auto"}
        assert said in factory.run_clauses(start, None, [])
    '''
    assert old in t
    t = t.replace(old, new, 1)
    old = '''        "findings, the approver decides, at most 29 more agent runs, agents in auto, all left "
            "uncommitted at stage: test? (yes / revise a requirement / change the reviewers or "
            "rounds / no)"'''
    new = '''        "findings, the approver decides, its acceptance checks run before stage: test when "
            "every command is on the read-only list, at most 29 more agent runs, agents in auto, all "
            "left uncommitted at stage: test? (yes / revise a requirement / change the reviewers or "
            "rounds / no)"'''
    assert old in t
    t = t.replace(old, new, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py -n 4 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_factory_depth.py::test_the_build_question_asks_to_write_a_spec_draft
    FAILED tests/test_factory_depth.py::test_the_build_question_carries_on_an_upgraded_run
    5 failed, 61 passed in 11.13s

### Call 110

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''    tail = (
            f", an arbiter weighs each round's findings, the approver decides{again}, {runs}, agents "
            f"in {start['mode']}, all left uncommitted at stage: test?"
        )'''
    new = '''    # 308 R9: `precheck`, the step the run takes once the decision is in.
        tail = (
            f", an arbiter weighs each round's findings, the approver decides{again}, its acceptance "
            "checks run before stage: test when every command is on the read-only list, "
            f"{runs}, agents in {start['mode']}, all left uncommitted at stage: test?"
        )'''
    assert old in t
    p.write_text(t.replace(old, new, 1))
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py tests/test_factory_seed.py -n 4 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_the_build_question_sends_an_escalated_change_back
    1 failed, 127 passed in 31.63s

### Call 111

Command:
    grep -n "def test_the_build_question_sends_an_escalated_change_back" -A22 tests/test_factory_depth.py
Exit: 0
Output:
    448-    assert _question(root, capsys) == (
    449-        f"Send {NAME} back to the factory: decision.md kept as decision-1.md, the builder rebuilds "
    450-        "from round 4 with the approver's reasons, with no gate configured, code, security, test "
    451-        "and behaviour review it in up to 3 more rounds, an arbiter weighs each round's findings, "
    452-        "the approver decides again, at most 29 agent runs, agents in auto, all left uncommitted "
    453-        "at stage: test? (yes / change the reviewers or rounds / no)"
    454-    )
    455-
    456-
    457-def test_the_build_question_carries_on_an_upgraded_run(tmp_path, capsys) -> None:
    458-    root, folder = _tier1_run(tmp_path, config='[review]\nsensitive = ["src/auth/"]\n')
    459-    _upgraded(root, folder)
    460-    assert _question(root, capsys) == (
    461-        f"Write this spec and carry on {NAME}'s factory run as Tier 2: the builder, resumed, "
    462-        "rewrites plan.md against it and builds round 2, with no gate configured, code, security, "
    463-        "test and behaviour review it in up to 3 more rounds (or code, test and behaviour in up "
    464-        "to 2 rounds, plus one docs-only round when the last keeps only doc changes, when the "
    465-        "diff touches no sensitive path), an arbiter weighs each round's "
    466-        "findings, the approver decides, its acceptance checks run before stage: test when "
    467-        "every command is on the read-only list, at most 29 more agent runs, agents in auto, all "

### Call 112

Command:
    grep -n "approver decides" plugins/factory/skills/build/SKILL.md plugins/factory/skills/*/SKILL.md evals -r 2>/dev/null | head
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:371:> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to <ro
    plugins/factory/skills/build/SKILL.md:371:> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to <ro

### Call 113

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    t = p.read_text()
    reps = [
    ("""  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage *)'
    """, """  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py precheck *)'
    """),
    ("the approver decides, at most <max_runs> agent runs,",
     "the approver decides, its acceptance checks run before stage: test when every command is on the read-only list, at most <max_runs> agent runs,"),
    ("""   - **`handback`**: the decision is in and readable, and the change is still at `stage: build`.""",
    """   - **`precheck`**: the decision is in, the change is still at `stage: build`, and it has a
         `checks.md` with no attempt recorded on the build as it stands. Clear its acceptance checks
         before it reaches ready, as the yes said, then ask the script again (step 2):

         ```bash
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py precheck <NNN>
         ```

         The checks can take minutes, so run it with `run_in_background`, and read its JSON when it
         exits. It runs them through `sdlc.py accept` only when every command is on the script's
         read-only list, recording `verdict` `PASS` or `FAIL` in `build/land-accept.md`; otherwise it
         runs nothing and records a held attempt with why (`held`). Either way it exits 0, and the
         landing runs any check not passed, as it always has. A refusal (exit 1, `refusals`) is a stop
         for the change, reported; it stays at `stage: build`. Never run `factory.py accept` here: it
         is the landing's, and no rule of this skill grants it.
       - **`handback`**: the decision is in and readable, and the change is still at `stage: build`."""),
    ("""many changes the arbiter kept and dropped, the decision and its first reason, the decisions""",
    """many changes the arbiter kept and dropped, the decision and its first reason, its acceptance
    checks as `precheck` left them (passed, failed, or held and why, or that it has none), the decisions"""),
    ]
    for a, b in reps:
        assert a in t, a[:60]
        t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_skills.py tests/test_factory_loop.py tests/test_factory_depth.py -n 4 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths
    1 failed, 723 passed in 40.05s

### Call 114

Command:
    uv run --group dev pytest -q "tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths" 2>&1 | grep -E "^E  |^>" | head -6
Exit: 0
Output:
    >       assert (
    E       assert "<reviewers> review it in up to <rounds> rounds (or <light reviewers> in up to <light rounds>, plus one docs-only roun...ers, which start <serve>, an arbiter weighs each round's findings, the approver decides, at most <max_ru

### Call 115

Command:
    grep -n "the approver decides, at most <max_runs> agent runs" -B8 -A3 tests/test_skills.py
Exit: 0
Output:
    1609-    assert "## Reconsider the approach" in step3
    1610-    wait = build.split("## Step 2")[1].split("## Step 3")[0]
    1611-    question = " ".join(wait.split())
    1612-    assert (
    1613-        "<reviewers> review it in up to <rounds> rounds (or <light reviewers> in up to "
    1614-        "<light rounds>, plus one docs-only round when the last keeps only doc changes, when the "
    1615-        "diff touches no sensitive path), and, on a diff touching "
    1616-        "<ui paths>, the ui and ux reviewers, which start <serve>, an arbiter weighs each "
    1617:        "round's findings, the approver decides, at most <max_runs> agent runs" in question
    1618-    )
    1619-    assert "Ask `start`'s `question` literally, as printed; never word your own." in question
    1620-    builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")

### Call 116

Command:
    uv run --group dev pytest -q tests/test_skills.py -n 4 2>&1 | tail -2
Exit: 0
Output:
    .........                                                                [100%]
    513 passed in 2.03s

### Call 117

Command:
    sed -n 1100,1175p tests/test_autopilot.py && grep -n "land_batch" tests/test_autopilot.py | head
Exit: 0
Output:
        changes = {f"00{i}-r": {"place": "ready"} for i in range(1, ready + 1)}
        if near_for is not None:
            since = ap._stamp(ap._now() - __import__("datetime").timedelta(seconds=near_for))
            changes["009-b"] = {
                "place": "building",
                "reading": {"next": "approve"},
                "near_since": since,
            }
        return {"changes": changes, "config": {**ap.CONFIG, "wait": wait}}


    def test_landing_waits_for_a_nearly_ready_change() -> None:
        """R15: a batch doesn't begin while a change still building sits at `approve` inside the
        wait, unless the ready ones already fill `land.batch`; with nothing nearly ready it begins."""
        assert ap.landing_due(_landing_state(60), 5) == [], "waits for 009"
        assert ap.landing_due(_landing_state(None), 5) == ["001-r"]
        assert ap.landing_due(_landing_state(60, ready=2), 2) == ["001-r", "002-r"], "a full batch"
        far = _landing_state(None)
    347:    got = ap.land_batch(tmp_path, state, [stepped, plain])
    591:    assert state["config"]["land_batch"] == 5, "land.batch fixed at --begin"

### Call 118

Command:
    sed -n 300,370p tests/test_autopilot.py
Exit: 0
Output:
        begun = next(c for c in calls if c[:2] == ["train", "--begin"])
        assert "008" not in begun and "009" in begun, begun
        assert got["landed"] == [plain]


    def test_change_risk_weighs_pushed_and_stacked() -> None:
        """R26: each landed change's kinds at their weights, each kind once, `impact` at 3 only for a
        major, times `pushed` when pushed and `stacked` when stacked; a change not landed adds none."""
        signals = [
            ["sensitive", "touches sensitive paths: a"],
            ["cases", "c1"],
            ["cases", "c2"],
            ["impact", "decision.md proposes no `- IMPACT:`"],
        ]
        changes = {
            "008-a": {"place": "landed", "signals": signals},
            "009-b": {"place": "landed", "signals": signals, "pushed": True},
            "010-c": {"place": "landed", "signals": signals, "stacked": True},
            "011-d": {
                "place": "landed",

### Call 119

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "takes_precheck or skips_a_current_pass" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
            passed, plain = "008-passed", "009-plain"
            state = {"changes": {n: {"worktree": str(tmp_path)} for n in (passed, plain)}}
                lambda root, folder, settled=False: "PASS" if folder.name == passed else None,
            batch = [{"change": n, "signal_kinds": [], "signals": []} for n in (passed, plain)]
            outs = {"land-check": {"batch": batch}, "train": {"landed": [passed, plain]},
            got = ap.land_batch(tmp_path, state, [passed, plain])
    E       AssertionError: [['accept', '008'], ['accept', '009'], ['land-check', '008', '009'], ['train', '--begin', '008', '009', '--by', 'autopilot'], ['train', '--run']]
    E       assert [['accept', '...cept', '009']] == [['accept', '009']]

### Call 120

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "takes_precheck" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       KeyError: 'precheck'
    1 failed, 107 deselected in 0.43s

### Call 121

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    t = p.read_text()
    reps = [
    ('''    "finish": (("stage", "{num}", "test"),),
        "accept": (("accept", "{num}"),),''',
    '''    "finish": (("stage", "{num}", "test"),),
        "precheck": (("precheck", "{num}"),),
        "accept": (("accept", "{num}"),),'''),
    ('''        if factory.landing._checks_now(folder, tree)[0]:
                result = run_step(main, commands("accept", num=name.split("-")[0])[0], tree)''',
    '''        # A current `PASS`, `precheck`'s during the build (308 R10), needs no run before the
            # train, which runs the checks again as stacked.
            if (
                factory.landing._checks_now(folder, tree)[0]
                and factory.landing._accept_state(tree, folder) != "PASS"
            ):
                result = run_step(main, commands("accept", num=name.split("-")[0])[0], tree)'''),
    ('''    """Land `names` as a train by autopilot: each one's read-only checks run first (`accept`), then''',
    '''    """Land `names` as a train by autopilot: each one's read-only checks run first (`accept`),
        unless its accept record is already a current `PASS` (`precheck`'s, 308), then'''),
    ]
    for a, b in reps:
        assert a in t, a[:70]
        t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/autopilot.py >/dev/null; uv run --group dev pytest -q tests/test_autopilot.py -n 4 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 66%]
    ....................................                                     [100%]
    108 passed in 56.19s
    [This command modified 1 file you've previously read: plugins/factory/scripts/autopilot.py. Call Read before editing.]

### Call 122

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md")
    t = p.read_text()
    reps = [
    ("""the others it `overlaps`, its `signals`, and what the yes approves for it: `checks` (each
    acceptance check's `name` and `command`),""",
    """the others it `overlaps`, its `signals`, and what the yes approves for it: `checks` (each
    acceptance check's `name` and `command`, and `passed`, true when its checks already passed on the
    build as it stands, cleared by the build's `precheck`),"""),
    ("""Under each change, what the yes approves for it, each part only when it has one: each acceptance check's name and its command, as written;""",
    """Under each change, what the yes approves for it, each part only when it has one: each acceptance check's name and its command, as written, and that it passed on the build as it stands when `passed`;"""),
    ("""- for a change with `checks`, its acceptance checks, through `sdlc.py accept`, the attempt
      recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:""",
    """- for a change with `checks` not `passed` (a change whose checks passed before the yes needs no
      run here: the train runs them again as stacked), its acceptance checks, through `sdlc.py
      accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:"""),
    ("""each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked,""",
    """each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when every change with checks has them passed),"""),
    ]
    for a, b in reps:
        assert a in t, a[:70]
        t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_skills.py tests/test_land.py -k "skill or question or land_check" -n 4 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 95%]
    ......................                                                   [100%]
    526 passed in 13.13s

### Call 123

Command:
    sed -n 1876,1900p docs/REFERENCE.md
Exit: 0
Output:
    queued=<m> agents=<m> idle=<m> ready_wait=<m> landing=<m> source=<runs|transcripts|git>`, in
    minutes. Lead time runs from when `new` opened the change, the `opened:` line it writes into
    `intent.md` (UTC, to the minute, under either numbering), to the close; it starts at `new` even
    for a change opened from an issue someone filed earlier. `queued` is the time before the first
    agent or edit, `agents` the time agents were working up to ready (reviewers running together count
    once), `idle` the rest of that span, `ready_wait` the time from ready to the landing, and
    `landing` the landing itself. A factory change is ready when its last approver run before the
    landing ended, and its landing begins at its first landing step: both read from the run files its
    commit holds (`runs/costs.jsonl`'s `started` and `ended`, `runs/land-times.jsonl`'s `since`), so
    a close on another machine still records them (`source=runs`). A change built by hand is ready
    at ship's commit, and its close is its landing, so it has no `landing`. Without run times, the
    transcripts give the agents' runs (`source=transcripts`); without those, the line holds `lead`
    and `ready_wait` alone for a change built by hand, and `lead` and `landing` for a factory change,
    where with no approver run nothing says when it was ready (`source=git`). A part that can't be
    known is left out, never 0. A change with no `opened:` (one opened before it was written) gets
    no line, and `Sdlc-Coverage` says ` lead=none` (` lead=bad-opened` for a value that doesn't fit,
    ` lead=failed` when timing it failed); a dropped change has none.

    What the change ran on goes on the line after it, on every `Close` and `Drop` commit:
    `Sdlc-Runtime: claude=<v>[,<v>…] models=<m>[,<m>…] plugin=<v>`. `claude` is each Claude Code

### Call 124

Command:
    grep -n "reads no state file but\|the vouched answered and directed\|land-checks\|autopilot runs a check\|runs a check the read-only list refuses\|checks.md. (\|No agent but the builder runs" AGENTS.md
Exit: 0
Output:
    371:`verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    396:`hand`, shipped by hand. No agent but the builder runs `checks.md`

### Call 125

Command:
    sed -n 300,312p AGENTS.md && sed -n 368,378p AGENTS.md && sed -n 394,398p AGENTS.md && grep -n "train's run lock, for the board\|reads the train's run lock" AGENTS.md
Exit: 0
Output:
    (`COMMAND_RE`), never running `factory.py`: each reads the other's files with copies of its parsing
    (`risk_paths()` and the regexes included), pinned by tests; core's copies of a run's records live in
    `scripts/factory_records.py` alone, under `factory.py`'s names, and no other core file names a
    line only when `--seeds` names it, opened with its `closes:`. Its budgets, its limits
    and `enabled` are the base branch's `[autopilot]`, fixed at `--begin`; it runs `sdlc.py`'s own
    `new`, `status --json` and `config` beside `fresh`, `upgrade` and the landing.
    `verdicts` decides from the rounds alone and reads no state file but `runs/mended`, the vouched
    `runs/parked.md`, the vouched `runs/edited.md`, which `agent` writes when a builder or resolver
    session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the vouched answered
    and directed round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the
    clock only for a park (`now`, which its caller may give): a host's check exiting the base branch's
    `[park] exit` parks the change on the resource it names until a retry,
    with a deadline from the base branch alone, past which it stops, by the rules
    `plugins/factory/scripts/parking.py`'s docstring states, loaded and bound as `landing.py` is, with
    stop, one fresh session of that role a round, the landing's counted apart, run only behind the
    person's yes (`--task reask` or `--task land-reask`, recorded there too, `reasked()`), and after it
    `hand`, shipped by hand. No agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`). Only the current `decision.md` is ever a run's
    decision: an ESCALATE sent back for another build (`restart_state()`, `cmd_restart()`) is kept as
    302:reads the train's run lock, for the board

### Call 126

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    t = p.read_text()
    reps = [
    ("""reads the train's run lock, for the board
    (`train_run_held()`), autopilot's state""",
    """reads the train's run lock, for the board
    (`train_run_held()`), the train log in the git common dir (`TRAIN_LOG`), for close's split of
    `ready_wait` by cause (`_ready_split()`, 308), autopilot's state"""),
    ("""session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), and the vouched answered
    and directed round records""",
    """session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), the vouched
    `build/land-accept.md` and whether `checks.md` exists (`prechecked()`, so it names `precheck`
    before `handback`), and the vouched answered and directed round records"""),
    ("""`hand`, shipped by hand. No agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`).""",
    """`hand`, shipped by hand. No agent but the builder runs `checks.md`
    (`test_no_agent_but_the_builder_runs_checks`); the build's own `precheck` step runs them under the
    build's yes, before `stage: test`, only when every command passes the read-only list (autopilot's
    bar), else records a held attempt, and never a landing step (`cmd_precheck()`, in `landing.py`), so
    the landing's question shows them passed; `accept` stays never pre-approved."""),
    ]
    for a, b in reps:
        assert a in t, a[:60]
        t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    awk 'length > 100 {print FILENAME": "FNR": "length}' AGENTS.md
Exit: 0
Output:
    AGENTS.md: 12: 103
    AGENTS.md: 304: 119
    AGENTS.md: 376: 143
    AGENTS.md: 402: 123

### Call 127

Command:
    python3 -c "
    for i,l in enumerate(open('AGENTS.md',encoding='utf-8'),1):
        if len(l.rstrip('\n'))>100: print(i,len(l.rstrip()))
    "
Exit: 0
Output:
    304 119
    376 143
    402 123

### Call 128

Command:
    sed -n 302,306p AGENTS.md; sed -n 374,378p AGENTS.md; sed -n 399,404p AGENTS.md
Exit: 0
Output:
    reads the train's run lock, for the board
    (`train_run_held()`), the train log in the git common dir (`TRAIN_LOG`), for close's split of
    `ready_wait` by cause (`_ready_split()`, 308), autopilot's state and run lock in the git common dir (`AUTOPILOT_STATE`,
    `AUTOPILOT_RUN_LOCK`) and its run's report folder, `.sdlc/reports/autopilot/<id>/` (its costs,
    `escalations.md` and `summary.md`), for the board's band (`autopilot_band()`), a seed group's
    session changed `decisions.md` or `spec.md`, a stop (`session_edits()`), the vouched
    `build/land-accept.md` and whether `checks.md` exists (`prechecked()`, so it names `precheck`
    before `handback`), and the vouched answered and directed round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the
    clock only for a park (`now`, which its caller may give): a host's check exiting the base branch's
    `[park] exit` parks the change on the resource it names until a retry,
    (`test_no_agent_but_the_builder_runs_checks`); the build's own `precheck` step runs them under the
    build's yes, before `stage: test`, only when every command passes the read-only list (autopilot's
    bar), else records a held attempt, and never a landing step (`cmd_precheck()`, in `landing.py`), so
    the landing's question shows them passed; `accept` stays never pre-approved. Only the current `decision.md` is ever a run's
    decision: an ESCALATE sent back for another build (`restart_state()`, `cmd_restart()`) is kept as
    `decision-<n>.md`, never written over, and its new run counts its rounds from the round its

### Call 129

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    t = p.read_text()
    reps = [
    ("""`ready_wait` by cause (`_ready_split()`, 308), autopilot's state and run lock in the git common dir (`AUTOPILOT_STATE`,
    `AUTOPILOT_RUN_LOCK`)""",
    """`ready_wait` by cause (`_ready_split()`, 308), autopilot's state and run lock in the git common
    dir (`AUTOPILOT_STATE`, `AUTOPILOT_RUN_LOCK`)"""),
    ("""before `handback`), and the vouched answered and directed round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the
    clock only""",
    """before `handback`), and the vouched answered and directed round records
    (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the clock only"""),
    ("""the landing's question shows them passed; `accept` stays never pre-approved. Only the current `decision.md` is ever a run's
    decision:""",
    """the landing's question shows them passed; `accept` stays never pre-approved. Only the current
    `decision.md` is ever a run's decision:"""),
    ]
    for a, b in reps:
        assert a in t, a[:50]
        t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    python3 -c "
    for i,l in enumerate(open('AGENTS.md',encoding='utf-8'),1):
        if len(l.rstrip('\n'))>100: print(i,len(l.rstrip()))
    "; sed -n 300,312p AGENTS.md | head -3
Exit: 0
Output:
    305 118
    377 170
    403 127
    pinned), the one file core writes for the factory to read, and, at ship's yes alone, ticks a run's
    open defaults in `decisions.md` in the landing's own form (`cmd_ship()`'s `--confirmed`, 254), and
    reads the train's run lock, for the board

### Call 130

Command:
    python3 - <<'EOF'
    import textwrap
    from pathlib import Path
    p = Path("AGENTS.md")
    out = []
    for line in p.read_text(encoding="utf-8").split("\n"):
        if len(line) > 100:
            out += textwrap.wrap(line, 100, break_long_words=False, break_on_hyphens=False)
        else:
            out.append(line)
    p.write_text("\n".join(out), encoding="utf-8")
    EOF
    python3 -c "
    for i,l in enumerate(open('AGENTS.md',encoding='utf-8'),1):
        if len(l.rstrip('\n'))>100: print(i,len(l.rstrip()))
    "; git diff --stat AGENTS.md
Exit: 0
Output:
     AGENTS.md | 22 +++++++++++++++-------
     1 file changed, 15 insertions(+), 7 deletions(-)

### Call 131

Command:
    grep -n "^## \|^- \*\*\`factory.py\|land-check\|train --run" docs/FEATURES.md | head -40; sed -n 79,110p tests/test_feature_map.py
Exit: 0
Output:
        and the graph's nodes are the `##` sections, one each."""
        entries = _entries()
        for term, rest in entries.items():
            spec = SPECIFIED_RE.search(rest)
            assert spec, f"{term}: no Specified: path"
            assert (ROOT / spec[1]).exists(), f"{term}: {spec[1]} doesn't exist"
            depends = DEPENDS_RE.search(rest)
            assert depends, f"{term}: no Depends on:"
            if depends[1] != "nothing":
                named = re.findall(r"`([^`]+)`", depends[1])
                assert named, f"{term}: Depends on: names no term"
                assert set(named) <= set(entries) - {term}, f"{term}: {set(named) - set(entries)}"
        text = _text(FEATURES)
        graph = re.search(r"```mermaid\n(graph [A-Z]{2}\n.*?)```", text, re.S)
        assert graph, "one Mermaid graph"
        sections = re.findall(r"^## (.+)$", text, re.M)
        assert sorted(NODE_RE.findall(graph[1])) == sorted(sections)


    def test_the_process_map_holds_every_stage_skill_and_wait() -> None:

### Call 132

Command:
    grep -n "Sdlc-Lead\|lead time" docs/FEATURES.md
Exit: 0
Output:
    187:- **`Sdlc-Lead`**: lead time from opened to close, and where it went. Specified: `scripts/metrics.py`. Depends on: `change`.
    212:- **`lead time`**: how long changes took from opened to close, by part. Specified: `docs/REFERENCE.md`. Depends on: `Sdlc-Lead`.

### Call 133

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/FEATURES.md")
    t = p.read_text()
    reps = [
    ("""- **`acceptance checks`**: the commands a change's `checks.md` holds, each proving what only a revert could break, run by `sdlc.py accept` at ship and at a landing; called "acceptance" after a doc's first use and on labels. Never a person's yes, and never the gate. Specified: `docs/REFERENCE.md`. Depends on: `change`.
    """,
    """- **`acceptance checks`**: the commands a change's `checks.md` holds, each proving what only a revert could break, run by `sdlc.py accept` at ship and at a landing; called "acceptance" after a doc's first use and on labels. Never a person's yes, and never the gate. Specified: `docs/REFERENCE.md`. Depends on: `change`.
    - **`precheck`**: the factory build's step that clears a change's acceptance checks before it is handed back to `stage: test`, running them only when every command is on the read-only list and holding them otherwise, so the landing's question shows them passed and the train runs them only again as stacked. Never a landing step, and never `accept`, which stays the landing's. Specified: `plugins/factory/README.md`. Depends on: `acceptance checks`, `factory`.
    """),
    ("""- **`Sdlc-Lead`**: lead time from opened to close, and where it went. Specified:""",
    """- **`Sdlc-Lead`**: lead time from opened to close, and where it went, a factory change's ready-and-waiting split by what it waited on. Specified:"""),
    ]
    for a, b in reps:
        assert a in t, a[:50]
        t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_factory_docs.py tests/test_nothing_local.py -n 4 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing - asser...
    1 failed, 47 passed in 4.80s

### Call 134

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing 2>&1 | grep -E "^E  " | head -5
Exit: 0
Output:
    E       assert ['plugins/fac...r acceptance'] == []
    E
    E         Left contains 2 more items, first extra item: "plugins/factory/skills/build/SKILL.md:718: 'The checks', write acceptance checks, or acceptance"
    E         Use -v to get more diff

### Call 135

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing -vv 2>&1 | grep -E "SKILL.md:|README.md:|\.md:[0-9]" | head -5
Exit: 0
Output:
    E         Left contains 2 more items, first extra item: "plugins/factory/skills/build/SKILL.md:718: 'The checks', write acceptance checks, or acceptance"
    E         +     "plugins/factory/skills/build/SKILL.md:718: 'The checks', write acceptance "...

### Call 136

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing -vv 2>&1 | grep -oE "'[^']*\.md:[0-9]+[^\"]*" | sort -u | head; sed -n 716,720p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
         ```

         The checks can take minutes, so run it with `run_in_background`, and read its JSON when it
         exits. It runs them through `sdlc.py accept` only when every command is on the script's
         read-only list, recording `verdict` `PASS` or `FAIL` in `build/land-accept.md`; otherwise it

### Call 137

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    t = p.read_text()
    a = "     The checks can take minutes, so run it with `run_in_background`, and read its JSON when it\n     exits."
    assert a in t
    t = t.replace(a, "     Its acceptance checks can take minutes, so run it with `run_in_background`, and read its\n     JSON when it exits.", 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing -vv 2>&1 | grep -E "md:[0-9]+" | head -4; uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | tail -1
Exit: 0
Output:
    E         Left contains one more item: "plugins/factory/skills/land/SKILL.md:66: 'its checks', write acceptance checks, or acceptance"
    E         +     "plugins/factory/skills/land/SKILL.md:66: 'its checks', write acceptance "
    1 failed, 9 passed in 1.47s

### Call 138

Command:
    sed -n 64,68p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    `outcome`, quoted from its `intent.md`), its decision, the impact its approver proposed,
    the others it `overlaps`, its `signals`, and what the yes approves for it: `checks` (each
    acceptance check's `name` and `command`, and `passed`, true when its checks already passed on the
    build as it stands, cleared by the build's `precheck`), `person` (each person's step its builder reports
    name, `- PERSON:`, for the person to run or confirm, never a check and never run by the loop),

### Call 139

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md")
    t = p.read_text()
    a = "true when its checks already passed on the\nbuild as it stands,"
    assert a in t
    t = t.replace(a, "true when its acceptance checks already\npassed on the build as it stands,", 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_skills.py -n 4 2>&1 | tail -1
Exit: 0
Output:
    523 passed in 6.66s

### Call 140

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/308-ready-wait-cleared/plan.md")
    t = p.read_text()
    reps = [
    ("""  (branch's `ready-waits.jsonl` via `_git show`, `answer` events, the train log in
      `sdlc._slot_dir(main)`, `read_gate_attempts()` of the branch's `build/gate.md`), and""",
    """  (branch's `ready-waits.jsonl` via `_git show`, `answer` events, the train log in the git
      common dir from core's `sdlc._ledger_dir(main)`, `read_gate_attempts()` of the branch's
      `build/gate.md`), and"""),
    ("""- `plugins/factory/scripts/factory.py`: `TRAIN_LOG`, `READY_WAITS`; `accept_build()` hashes at
      `stage: build` too; `cmd_accept()`'s run-and-record body moved into `_accept_attempt()`, shared
      with the new `cmd_precheck()` / `precheck` command; `STEPS` gains `precheck`;
      `run_clauses()` gains the precheck clause.""",
    """- `plugins/factory/scripts/factory.py`: `TRAIN_LOG`, `READY_WAITS`; `accept_build()` hashes at
      `stage: build` too; `cmd_accept()`'s run-and-record body moved into `_accept_attempt()` and
      `_write_accept()` (which also writes a held attempt, `Held: <why>`), shared with `precheck`;
      the `precheck` CLI entry, calling `landing.cmd_precheck()`; `STEPS` and `HELP_ORDER` gain
      `precheck`; `run_clauses()` gains the precheck clause.
    - `plugins/factory/scripts/landing.py` also holds `cmd_precheck()` itself: it calls
      `_checks_now()` and `read_only_command()`, which `tests/test_modules.py` keeps in the landing's
      module, so it sits beside `_accept_state()` and joins `LANDING_NAMES`."""),
    ("""- `plugins/factory/scripts/run_state.py`: `loop_state()` names `precheck` before `handback`;
      docstring's "reads no state file but…".""",
    """- `plugins/factory/scripts/run_state.py`: `prechecked()` (git and files only) and
      `loop_state()` naming `precheck` before `handback`; docstring's "reads no state file but…"."""),
    ("""- `plugins/factory/README.md`: the loop's states table row for `precheck`; the command list.""",
    """- `plugins/factory/README.md`: the loop's states table row for `precheck`; *Mechanism*'s step
      list and its checks sentence."""),
    ("""  `tests/test_factory_loop.py`, `tests/test_modules.py`, `tests/test_factory_depth.py` (the
      question it quotes).""",
    """  `tests/test_factory_loop.py`, `tests/test_modules.py`, `tests/test_factory_depth.py` and
      `tests/test_skills.py` (the question they quote)."""),
    ]
    for a, b in reps:
        assert a in t, a[:50]
        t = t.replace(a, b, 1)
    p.write_text(t)
    EOF
    echo done
Exit: 0
Output:
    done

### Call 141

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 308
Exit: 1
Output:
    308-ready-wait-cleared: waiting for a gate slot (1 of 1 in use)
    E501 Line too long (101 > 100)
       --> tests/test_factory_depth.py:378:101
        |
    376 |     """308 R9: the build's yes names the `precheck` step its run takes, in the run clauses
    377 |     `build_question()` and `seed_question()` share."""
    378 |     said = "its acceptance checks run before stage: test when every command is on the read-only list"
        |                                                                                                     ^
    379 |     assert said in _question(_change(tmp_path, 2, "design"), capsys)
    380 |     start = {"reviewers": ["code"], "rounds": 3, "ui": {}, "max_runs": 9, "mode": "auto"}
        |

    Found 1 error.

### Call 142

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    t = p.read_text()
    a = '''    said = "its acceptance checks run before stage: test when every command is on the read-only list"'''
    assert a in t
    t = t.replace(a, '''    said = (
            "its acceptance checks run before stage: test when every command is on the read-only list"
        )''', 1)
    p.write_text(t)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -2
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    379 files already formatted
    [This command modified 1 file you've previously read: tests/test_factory_depth.py. Call Read before editing.]

### Call 143

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 308 2>&1 | tail -30
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: b8lyh9w3e). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-308-ready-wait-cleared/a777c86a-

### Call 144

Command:
    cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-308-ready-wait-cleared/a777c86a-4c28-46c5-851c-29f47f6415b9/tasks/b8lyh9w3e.output
Exit: 0
Output:
                    if isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Name)
                    and node.func.id.startswith("cmd_")
                    and node.func.id in defined
                }
                if len(called) == 1:
                    (handler,) = called
                    if after.get(handler) != adapter.name:
                        misplaced.append((name, handler, after.get(handler)))
    >       assert not misplaced, f"{path.name}: adapters not beside their handler: {misplaced}"
    E       AssertionError: factory.py: adapters not beside their handler: [('accept', 'cmd_accept', '_accept_attempt')]
    E       assert not [('accept', 'cmd_accept', '_accept_attempt')]

    tests/test_registry.py:112: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_archive.py::test_a_factory_change_from_before_the_times_reads_its_sessions
    FAILED tests/test_registry.py::test_each_command_sits_beside_its_handler[factory]
    2 failed, 4890 passed, 30 skipped in 418.52s (0:06:58)

    [exited with code 0]

### Call 145

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    start = t.index("def _accept_attempt(root: Path, folder: Path, build: str)")
    adapter = '''@command(
        "accept",
        "run a change's acceptance checks through sdlc.py accept; never pre-approved",
        arg("id"),
    )
    def cli_accept(root: Path, args) -> int:
        return cmd_accept(root, args.id)


    '''
    assert adapter in t
    helpers_end = t.index(adapter)
    helpers = t[start:helpers_end]
    t = t[:start] + adapter + helpers + t[helpers_end + len(adapter):]
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py >/dev/null; grep -n "^def cmd_accept\|^def cli_accept\|^def _accept_attempt\|^def _write_accept\|^def cli_precheck\|^def _before_commit" plugins/factory/scripts/factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    7471:def cmd_accept(root: Path, ident: str) -> int:
    7499:def cli_accept(root: Path, args) -> int:
    7503:def _accept_attempt(root: Path, folder: Path, build: str) -> tuple[dict, str | None]:
    7531:def _write_accept(
    7561:def cli_precheck(root: Path, args) -> int:
    7565:def _before_commit(folder: Path) -> bool:
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 146

Command:
    uv run --group dev pytest -q "tests/test_archive.py::test_a_factory_change_from_before_the_times_reads_its_sessions" 2>&1 | grep -E "^E  |^>" | head -10
Exit: 0
Output:
    >       assert _lead(_measure(root, name)[1]) == {
    E       AssertionError: assert {'lead': 250,...idle': 9, ...} == {'lead': 250,...idle': 9, ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Left contains 5 more items:
    E         {'wait_asked': 0,
    E          'wait_checks': 0,
    E          'wait_rest': 165,
    E          'wait_slot': 0,
    E          'wait_train': 0}

### Call 147

Command:
    grep -n "def test_a_factory_change_from_before_the_times_reads_its_sessions" -A40 tests/test_archive.py
Exit: 0
Output:
    2590-
    2591-@pytest.mark.parametrize(
    2592-    "opened, word", [(None, "lead=none"), ("yesterday", "lead=bad-opened")]
    2593-)  # fmt: skip
    2594-def test_a_change_without_a_usable_opened_says_so(
    2595-    tmp_path, gh, capsys, monkeypatch, opened, word
    2596-) -> None:
    2597-    """162 R11: no line, the coverage says why, every other trailer is written, close lands."""
    2598-    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    2599-    root = _repo(tmp_path)
    2600-    name = _lead_shipped(root, monkeypatch, opened)
    2601-    code, out = _close(root, capsys, "001")
    2602-    assert code == 0 and not _on_main(root, name), out
    2603-    body = _git(root, "log", "-1", "--format=%B", "main")
    2604-    assert "Sdlc-Lead" not in body and "Sdlc-Totals:" in body
    2605-    assert sdlc.metrics.parse_trailers(body)["coverage"].endswith(f" {word}")
    2606-
    2607-
    2608-def test_a_change_opened_after_its_close_says_bad_opened(tmp_path, gh, capsys, monkeypatch):
    2609-    """172 R7 (nit 2026-11-19-4): an `opened:` that reads as a time, but one after the close,

### Call 148

Command:
    uv run --group dev pytest -q tests/test_archive.py tests/test_registry.py tests/test_land.py -k "before_the_times or beside_its_handler or precheck or accept or checks_passed or pass_recorded" -n 4 2>&1 | tail -2
Exit: 0
Output:
    ....................                                                     [100%]
    20 passed in 6.48s

### Call 149

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 308
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b5qnub2pp. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-308-ready-wait-cleared/a777c86a-4c28-46c5-851c-29f47f6415b9/tasks/b5qnub2pp.outp

### Call 150

Command:
    uv run --group dev pytest -q -n 4 tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py tests/test_factory_loop.py tests/test_factory_depth.py tests/test_factory_park.py tests/test_feature_map.py tests/test_factory_docs.py tests/test_skills.py tests/test_registry.py
Exit: 0
Output:
    ........................................................................ [ 22%]
    ........................................................................ [ 26%]
    ........................................................................ [ 31%]
    ........................................................................ [ 35%]
    ........................................................................ [ 40%]
    ........................................................................ [ 44%]
    ........................................................................ [ 49%]
    ........................................................................ [ 53%]
    ........................................................................ [ 58%]
    ........................................................................ [ 62%]
    ........................................................................ [ 67%]
    ........................................................................ [ 71%]
    ........................................................................ [ 76%]
    ........................................................................ [ 80%]
    ........................................................................ [ 85%]
    ........................................................................ [ 89%]
    ........................................................................ [ 94%]
    ........................................................................ [ 98%]
    ..................                                                       [100%]
    1602 passed in 322.18s (0:05:22)

### Call 151

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py::test_train_begin_and_end_are_logged tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 28%]
    ........................................................................ [ 56%]
    ........................................................................ [ 84%]
    ........................................                                 [100%]
    256 passed in 160.30s (0:02:40)

### Call 152

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    379 files already formatted

### Call 153

Command:
    tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-308-ready-wait-cleared/a777c86a-4c28-46c5-851c-29f47f6415b9/tasks/b5qnub2pp.output
Exit: 0
Output:
    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

    [exited with code 0]

### Call 154

Command:
    grep -E "passed|failed" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-308-ready-wait-cleared/a777c86a-4c28-46c5-851c-29f47f6415b9/tasks/b5qnub2pp.output | tail -3; cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared && git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/
    57d2a31f Update 2026-11-22-26

## Run 2

Session: a777c86a-4c28-46c5-851c-29f47f6415b9
Task: mend

### Call 1

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 308
Exit: 0
Output:
    308-ready-wait-cleared: waiting for a gate slot (1 of 1 in use)
    Command did not complete within its 600s timeout and was moved to the background (ID: bm9365pp1). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-308-ready-wait-cleared/a777c86a-

