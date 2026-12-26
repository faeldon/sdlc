# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: da84fdd8-cd7e-4bef-aef0-e655305c5474
Task: build

### Call 1

Command:
    ls .sdlc/work/569-builder-lays-out-light-review/ && cat .sdlc/work/569-builder-lays-out-light-review/*.md && git status && git log --oneline -3
Exit: 0
Output:
    uv run --group dev pytest -q tests/test_run_records.py tests/test_factory_depth.py tests/test_factory_loop.py tests/test_board.py tests/test_retro.py tests/test_skills.py tests/test_modules.py -n auto --dist worksteal
    uv run --quiet --script scripts/sdlc.py accept NNN
    ```

    Healthy: every test passes. `accept` passes each `checks.md` section. `claude plugin validate --strict` passes inside `./check.sh`.

    The person's, after landing:

    - On the next light factory run here, open the board while the run reviews and see `reviews 1/1, builder skipped …`. Check that the landing question names the skips and their reasons. This is a UI look, which only a person runs here.
    - At the next retrospective, read the `by_panel` rows. Compare `chosen` against `light` and against the 2026-12-24 window's 0.12 escapes per change. A rise is the person's call to set `[light] reviewers` (which makes nothing skippable) or t

    On branch 569-builder-lays-out-light-review
    Untracked files:
      (use "git add <file>..." to include in what will be committed)
    	.sdlc/work/569-builder-lays-out-light-review/

    nothing added to commit but untracked files present (use "git add" to track)
    2dfe62a8 Close 567-remote-gate-holds-one-core
    50692b26 A round gate that runs on GitHub holds one core, not a gate's share
    9981ac1f Close 559-builder-check-counts-as-round-gate

### Call 2

Command:
    wc -l plugins/factory/scripts/*.py scripts/*.py plugins/factory/agents/builder.md && ls tests | head -100 && ls .sdlc/work/569-builder-lays-out-light-review/runs; echo $SDLC_CPUS
Exit: 0
Output:
    test_registry.py
    test_release_lifecycle.py
    test_release_pull_request.py
    test_release_units.py
    test_release.py
    test_remote_gate.py
    test_resolve.py
    test_retro_hosts.py
    test_retro.py
    test_risk.py
    test_round_gate.py
    test_sdlc.py
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    1

### Call 3

Command:
    grep -n "def light_reviewers\|def depth\|def _rounds_at_depth\|def _judge_rounds\|def answer_round\|def docs_round\|def docs_review\|def ui_review\|def step_text\|def read_step\|def _record_mend\|def run_clauses\|RUN_KEYS\|def build_preview\|def _vouch\|def vouched\|def cmd_agent\|def cmd_verdicts\|def _run_fields\|def cmd_start\|JOINING\b" plugins/factory/scripts/factory.py | head -80
Exit: 0
Output:
    1946:def answer_round(
    2013:def docs_round(
    2129:RUN_KEYS = (
    2139:    `start`'s `RUN_KEYS`, the gate `check` and the `sensitive` list, and the build rounds' gate
    2142:    row = {k: start.get(k) for k in RUN_KEYS} | {"check": check, "sensitive": list(sensitive)}
    2149:def _run_fields(
    2152:    """The run's `RUN_KEYS` for a change of `tier`, from the base branch's `factory.toml` alone,
    2223:def run_clauses(start: dict, check: str | None, sensitive: list[str]) -> str:
    2271:def build_preview(
    2549:def cmd_start(root: Path, ident: str, purpose: str, model: str | None = None) -> int:
    3068:def ui_review(cfg: dict, rounds: list[dict], changed: list[str]) -> bool:
    3078:def _rounds_at_depth(root: Path, folder: Path, cfg: dict) -> tuple[list[dict], list[str], dict]:
    3127:def _judge_rounds(
    4688:def step_text(out: dict, since: str, after: str | None = None) -> str:
    4726:def _record_mend(folder: Path, rnd: int, role: str) -> str | None:
    4888:def cmd_verdicts(
    5430:def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    5461:def vouched(root: Path, folder: Path, path: Path) -> bool:
    5472:def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
    10650:def cmd_agent(

### Call 4

Command:
    sed -n 290,330p plugins/factory/scripts/factory.py && sed -n 1400,1480p plugins/factory/scripts/factory.py && sed -n 1700,1800p plugins/factory/scripts/factory.py
Exit: 0
Output:
        elif strayed:
            level, why = "full", f"round {strayed}, the docs round, changed more than the docs"
        else:
            level, why = "light", "the diff touches no sensitive path"
        chosen = cfg if level == "full" else light
        return {"depth": level, "sensitive": hit, "why": why, "changed": changed,
                "reviewers": list(chosen["reviewers"]), "rounds": chosen["rounds"]}  # fmt: skip


    def snapshot_path(folder: Path, n: int) -> Path:
        return folder / "build" / f"round-{n}.files"


    def read_snapshot(folder: Path, n: int) -> dict[str, str] | None:
        """`build/round-<N>.files` as path → hash, or None when there is none."""
        return read_snapshot_file(snapshot_path(folder, n))


    def read_snapshot_file(path: Path) -> dict[str, str] | None:
        """A snapshot file as path → hash, or None when there is none."""

### Call 5

Command:
    sed -n 3060,3260p plugins/factory/scripts/factory.py
Exit: 0
Output:
        options = [{"option": option, "notes": notes} for option, notes in BEFORE_BUILD_OPTIONS]
        found = []
        for n, step, before in person_lines(folder):
            if before:
                text = run_records.BEFORE_BUILD_TEXT + step
                why = f"the builder marked `{step}` as needed before the slow gate runs"
                found.append((f"builder round {n}", "blocking", text, options, why, text, None))
        return found


    def read_decision(folder: Path, exhausted: bool = False) -> tuple[str | None, str | None]:
        """The approver's decision, or what's wrong with it. After a run whose rounds ran out with
        changes still kept, or that stopped early (`early_stop()`), only an ESCALATE that asks the
        person to reconsider the approach will do."""
        path = folder / "decision.md"
        if not path.is_file():
            return None, None
        text = path.read_text(encoding="utf-8")
        lines = text.splitlines()
        found = run_records.opening(lines, run_records.DECISION_RE)

### Call 6

Command:
    sed -n 1940,2130p plugins/factory/scripts/factory.py
Exit: 0
Output:
        choice, read by nothing here, and `claude` is never run to learn it (330 R8)."""
        return SHELL_UNKNOWN if platform == "win32" else None


    # What the build question and its preview add after the light depth's rounds where a light run
    # can take its docs round (271).
    DOCS_ROUND_CLAUSE = ", plus one docs-only round"


    def _docs_round_can(start: dict) -> bool:
        """Whether a light run can take its docs round (`docs_round()`): `[light] rounds` below
        `rounds`, as `start` reads them."""
        return start["light"]["rounds"] < start["rounds"]


    # The fields of a run a build's yes approves, as its question and preview name them (303 R2): with
    # the base branch's `[commands] check` (and `round_check`, when set) and `[review] sensitive`,
    # `run_digest()` hashes them.
    RUN_KEYS = (
        "tier", "reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui", "efforts_at",

### Call 7

Command:
    sed -n 2130,2330p plugins/factory/scripts/factory.py
Exit: 0
Output:
            ]
        if upgraded := start.get("upgraded"):
            lines.append(
                f"Upgraded: before round {upgraded['round']}, on {upgraded['decision']}: "
                f"{upgraded['answer']}"
            )
            lines += (spec or "").splitlines()
        cut = _preview_cut("\n".join(lines), None)
        return f"{cut}\n{note}" if note else cut


    def on_fable(start: dict) -> list[str]:
        """Each role the run puts on Fable at the full depth (454 R9), by the person's word or the
        base branch's `[models]`."""
        full = (start.get("models_at") or {}).get("full") or {}
        return [r for r, m in full.items() if is_fable(m)]


    def role_name(role: str) -> str:
        """A role as a question names it: `the code reviewer`, `the builder`."""

### Call 8

Command:
    grep -n '"chosen"\|\["chosen"\]' plugins/factory/scripts/factory.py | head -30 && grep -n "light_reviewers\|_rounds_at_depth(" plugins/factory/scripts/*.py scripts/*.py | grep -v "def "
Exit: 0
Output:
    1026:            "chosen": False,
    1071:        cfg["light"]["chosen"] = _depth_keys(table, cfg["light"], "light.", warnings)
    1462:    if light.get("chosen"):
    2164:    offer = {"chosen": True, "round": first, "roles": list(FABLE_ROLES)} if chosen else None
    2742:            if offer["chosen"]:
    6075:    return {"chosen": chosen, "round": rnd, "roles": list(FABLE_ROLES), "offered": offered,
    plugins/factory/scripts/factory.py:1022:        # a host's own list (`light_reviewers()`).
    plugins/factory/scripts/factory.py:1754:    which reviewers the light depth expects (`light_reviewers()`), never which depth runs, so a
    plugins/factory/scripts/factory.py:1767:    light = {"reviewers": light_reviewers(cfg, tier), "rounds": cfg["light"]["rounds"]}
    plugins/factory/scripts/factory.py:2167:        "light": {**cfg["light"], "reviewers": light_reviewers(cfg, tier)},
    plugins/factory/scripts/factory.py:2648:    out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
    plugins/factory/scripts/factory.py:3196:    and the upgrade's, as `_rounds_at_depth()` reads them) to the newest; an earlier run's were
    plugins/factory/scripts/factory.py:5016:    rounds, _, _ = _rounds_at_depth(root, folder, cfg)
    plugins/factory/scripts/factory.py:13173:    out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
    plugins/factory/scripts/landing.py:318:        rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
    plugins/factory/scripts/landing.py:603:    return factory.agent_findings(factory._rounds_at_depth(root, folder, cfg)[0])
    plugins/factory/scripts/landing.py:1160:    rounds, _, _ = factory._rounds_at_depth(root, folder, cfg)
    plugins/factory/scripts/landing.py:3284:        factory.write_findings(folder, factory._rounds_at_depth(root, folder, cfg)[0] + landing)
    plugins/factory/scripts/landing.py:3678:    rounds, _, run = factory._rounds_at_depth(root, folder, cfg)
    plugins/factory/scripts/run_state.py:204:    rounds, problems, run = factory._rounds_at_depth(root, folder, cfg)

### Call 9

Command:
    sed -n 1010,1075p plugins/factory/scripts/factory.py && sed -n 2630,2660p plugins/factory/scripts/factory.py && sed -n 13160,13180p plugins/factory/scripts/factory.py
Exit: 0
Output:
        # diffs touch a path the drafts name. A seed is no change yet, so nothing waits on it.
        spec = spec_draft.read_text(encoding="utf-8") if tier == 2 and spec_draft.is_file() else None
        texts = [text, spec] if spec is not None else [text]
        waits, warned = [], []
        if not refusals:
            waits, warned = holding.waits_on(main, out["base"], depends_ids(text), None, texts)
        hold_only = tier == 2 and spec is None
        if hold_only and not refusals and not any("depends_on" in w["why"].split("; ") for w in waits):
            refusals.append(no_spec)
        out["hold_only"] = hold_only
        if refusals:
            return emit(out, 1)
        out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
        out["models_at"], out["efforts_at"] = run_models(main, folder, cfg, tier, fable)
        out["fable"] = fable_offer(True, 1) if fable else None
        base = out["base"]
        check = _base_check(main, base)
        serving = serving_clause(meta.get("serves") or "", _outcome_names(config, open_ids))
        ids_from = (config.get("archive") or {}).get("ids_from")
        setup = out["worktree_setup"] = _base_setup(main)

### Call 10

Command:
    sed -n 10650,10700p plugins/factory/scripts/factory.py && grep -n '"build"' plugins/factory/scripts/factory.py | sed -n 1,200p | awk -F: '$1>10000' | head -60
Exit: 0
Output:
    10048:        return prompt, folder / "build" / f"round-{rnd}.md", False
    10049:    if task == "build":
    10050:        return head + prompt_part("build", "first"), folder / "build" / "round-1.md", False
    10055:            folder / "build" / f"round-{rnd}.md",
    10151:        return prompt, folder / "build" / f"round-{rnd + 1}.md", False
    10210:            upgrade and state["next"] == "build" and rnd == upgrade["round"]
    10227:        target = folder / "build" / f"round-{reviewed + 1}.md"
    10232:        target = folder / "build" / f"round-{reviewed + 1}.md"
    10436:            folder / "build" / f"land-{n}.md",
    10484:            folder / "build" / f"land-{n}.md",
    10780:    at_p = bool(upgrade) and state["next"] == "build" and state["round"] == upgrade["round"]
    10781:    resumed = resumed or (task == "build" and at_p)
    10794:            first = {"builder": "build", "spec-writer": "spec", "approver": "approve",
    11215:            != "build"
    11435:        for p in (folder / "build").glob("round-*.upgraded.md")
    11443:    if stage == "build":
    11462:    elif (tier, stage) not in STARTS["build"]:
    11463:        allowed = " or ".join(f"tier {t} at stage: {s}" for t, s in sorted(STARTS["build"]))
    11504:    return folder / "build" / f"land-{n}.ask.md"
    11621:    if stage not in ("build", "test") and not uncommitted:

### Call 11

Command:
    sed -n 9990,10060p plugins/factory/scripts/factory.py && sed -n 10700,10990p plugins/factory/scripts/factory.py
Exit: 0
Output:
        # this machine's paths, only the marks (`_placeholders()`), cites its own change's folder by
        # its full name (`_own_folder()`), and holds no shape the repo's scan refuses (`_defused()`),
        # nor one the host's `[evidence] redact` names, as its record writes it (`_host_redacted()`).
        reply = _host_redacted(_placeholders(_own_folder(reply, folder.name), root), root)
        if task == "spec":
            return emit({**out, **_file_draft(root, folder, reply)})
        text = reply if reply.endswith("\n") else reply + "\n"
        if judged:
            text = f"Judged: {judged}\n\n{text}"
        before = target.read_text(encoding="utf-8") if append else None
        if before is not None:
            text = before + ("" if before.endswith("\n") else "\n") + "\n" + text
        target.write_text(text, encoding="utf-8", newline="\n")
        # A round only answers wrote is recorded, so its review reads what they changed (257).
        if task == "decided":
            out["answered"] = record_answer(root, folder, target, decided, before)
        # The directions and answers the prompt carried, recorded for the round the reply went to,
        # so the session is never sent them again (273 R3); words written mid-session wait.
        sent = state.get("directing") or []
        m = re.fullmatch(r"round-(\d+)\.md", target.name) if sent and _builds(task, role) else None

### Call 12

Command:
    sed -n 10990,11100p plugins/factory/scripts/factory.py; ls plugins/factory/prompts/; 
Exit: 0
Output:
    approve.md
    arbitrate.md
    autopilot.md
    build.md
    common.md
    decided.md
    fix.md
    land-arbitrate.md
    land-checks.md
    land-review.md
    mend.md
    orienting.md
    patch-review.md
    patch.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md

### Call 13

Command:
    cat plugins/factory/prompts/build.md && grep -n "def prompt_part" -A30 plugins/factory/scripts/factory.py | head -45 && sed -n 5425,5490p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def vouched_text(root: Path, folder: Path, record: str, text: str) -> bool:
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

### Call 14

Command:
    sed -n 4660,4780p plugins/factory/scripts/factory.py && grep -n "def read_step" -A60 scripts/run_records.py plugins/factory/scripts/factory.py | head -150
Exit: 0
Output:
    scripts/run_records.py-2119-        "since": field(SINCE_RE), "after": field(AFTER_RE),
    scripts/run_records.py-2120-        "problems": [m.group(1) for m in map(PROBLEM_RE.match, lines) if m],
    scripts/run_records.py-2121-        "train": {"k": int(train.group(1)), "n": int(train.group(2))} if train else None,
    scripts/run_records.py-2122-        "waits": field(WAITS_RE),
    scripts/run_records.py-2123-    }  # fmt: skip
    scripts/run_records.py-2124-
    scripts/run_records.py-2125-
    scripts/run_records.py-2126-def read_land_times(text: str) -> list[dict]:
    scripts/run_records.py-2127-    """`runs/land-times.jsonl`'s rows, as `factory.py`'s `read_land_times()` reads them (a test
    scripts/run_records.py-2128-    pins the two over a shared table): each `{"step", "round", "seconds"}`, a row that won't read
    scripts/run_records.py-2129-    passed over."""
    scripts/run_records.py-2130-    rows = []
    scripts/run_records.py-2131-    for line in text.splitlines():
    scripts/run_records.py-2132-        try:
    scripts/run_records.py-2133-            row = json.loads(line)
    scripts/run_records.py-2134-        except ValueError:
    scripts/run_records.py-2135-            continue
    scripts/run_records.py-2136-        if not isinstance(row, dict) or not isinstance(row.get("step"), str):
    scripts/run_records.py-2137-            continue
    scripts/run_records.py-2138-        rnd, seconds = row.get("round"), row.get("seconds")

### Call 15

Command:
    grep -rn "read_step\|step_text" tests/*.py | head -30; grep -n "STEP_RE\|ROLE_RE =\|DEPTH_RE =" scripts/run_records.py | head
Exit: 0
Output:
    tests/test_board.py:3268:        text = factory.land_step_text(out, "2026-11-18T10:00:00Z", after, problems)
    tests/test_board.py:3282:        folder / factory.run_records.LAND_STEP, factory.land_step_text(out, "2000-01-01T00:00:00Z")
    tests/test_board.py:3291:           factory.land_step_text(out, "2000-01-01T00:00:00Z", "gate", [why]))  # fmt: skip
    tests/test_board.py:3361:           factory.land_step_text(out, "2000-01-01T00:00:00Z", after, why))  # fmt: skip
    tests/test_board.py:3483:        folder / factory.run_records.LAND_STEP, factory.land_step_text(out, "2000-01-01T00:00:00Z")
    tests/test_board.py:3501:           factory.land_step_text(out, "2000-01-01T00:00:00Z", "gate", ["red"]))  # fmt: skip
    tests/test_board.py:3566:    _write(folder / factory.run_records.LAND_STEP, factory.land_step_text(out, "", "ship", [why]))
    tests/test_board.py:3632:        folder / factory.run_records.LAND_STEP, factory.land_step_text(out, "2026-11-18T10:00:00Z")
    tests/test_board.py:3965:            factory.land_step_text(out, "2000-01-01T00:00:00Z"),
    tests/test_board.py:3986:        folder / factory.run_records.LAND_STEP, factory.land_step_text(out, "2000-01-01T00:00:00Z")
    tests/test_board.py:4007:            factory.land_step_text(out, "2000-01-01T00:00:00Z"),
    205:STEP_RE = re.compile(r"^STEP: ([a-z]+)\s*$")
    218:DEPTH_RE = re.compile(r"^DEPTH: (full|light)\s*$")
    222:ROLE_RE = re.compile(r"^ROLE: ([a-z-]+)\s*$")
    672:    step = STEP_RE.match(lines[0]) if lines else None
    696:    step = STEP_RE.match(lines[0]) if lines else None
    806:    first = STEP_RE.match(lines[0]) if lines else None
    844:    first = STEP_RE.match(lines[0]) if lines else None
    2082:    step = STEP_RE.match(lines[0]) if lines else None
    2106:    step = STEP_RE.match(lines[0]) if lines else None

### Call 16

Command:
    sed -n 1195,1245p tests/test_board.py && sed -n 200,230p scripts/run_records.py && grep -n "reviews \|def _step_label\|REVIEWERS\b\|\"reviewers\"" scripts/board.py | head -30
Exit: 0
Output:
    # record's is its deepest; a record without the line has none, never `light`.
    DEPTH_RE = re.compile(r"^DEPTH: (full|light)\s*$")
    SINCE_RE = re.compile(r"^SINCE: (\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z)\s*$")
    AFTER_RE = re.compile(r"^AFTER: ([a-z]+)\s*$")
    # The role a `mend` step answers for, which `factory.py agent --task mend` writes as it starts.
    ROLE_RE = re.compile(r"^ROLE: ([a-z-]+)\s*$")
    AGENT_TIMEOUT = 3 * 3600
    # A change parked on a host resource (222): `runs/parked.md`, written only by `gate` (vouched
    # first, as a gate record is), on a build round's busy answer or a slot wait past `SLOT_WAIT`, and
    # removed by the next attempt that isn't busy, by `verdicts --record` once it is stale, and by
    # `park --clear` once past its deadline. Key lines, then `- NOTE:` lines, as `runs/stopped.md`;
    # The park's rules are `parking.py`'s docstring.
    PARKED = Path("runs") / "parked.md"
    # The step a park stands in front of: a gate's, or an agent session's under memory pressure from
    983:    blank = {"round": None, "limit": None, "reviewers": [], "since": None, "stuck": [],
    1026:        if name == "review" and rnd and rec["reviewers"]:
    1027:            label = f"reviews {sdlc.run_records.reviewed(folder, rnd)}/{len(rec['reviewers'])}"
    1295:        if role in sdlc.run_records.REVIEWERS:
    1321:    labelled `fixing`; a green one `review` labelled `reviews <n>`), as `{round, steps, step,
    1337:        step, label = "review", f"reviews {len(row['reviews'])}"

### Call 17

Command:
    sed -n 970,1070p scripts/board.py && grep -n "title\|label" scripts/board.html | head -40
Exit: 0
Output:
    678:    // checkbox's label, so a screen reader names the box by it.
    680:    if (tight) blocks.splice(0, 1, ...(box ? [h("label", {}, box, [...blocks[0].childNodes])] : blocks[0].childNodes));
    698:      out.push(h("pre", { class: "md-code", tabindex: 0, role: "region", "aria-label": "code" },
    705:      // The drawer's title is an h3, so the file's # is an h4.
    722:      out.push(h("div", { class: "md-table", tabindex: 0, role: "region", "aria-label": "table" }, h("table", {},
    755:  { key: "planned", label: "Planned", who: "intent, nothing built" },
    756:  { key: "designing", label: "Designing", who: "a Tier 2's spec" },
    757:  { key: "building", label: "Building", who: "code, by hand or in rounds" },
    758:  { key: "ready", label: "Ready", who: "built and checked, not committed" },
    759:  { key: "landing", label: "Landing", who: "being shipped, or committed" },
    760:  { key: "stalled", label: "Stalled", who: "a factory step its supervisor owes, with nothing running" },
    761:  { key: "needs-you", label: "Needs you", who: "what each card says it needs" },
    797:// An icon by name, labelled for assistive tech: every icon the page draws comes from here.
    798:function icon(name, label) {
    799:  return svgEl("svg", { class: `icon i-${name}`, viewBox: "0 0 16 16", role: "img", "aria-label": label,
    809:// What a run cost (455 R17): `$<usd>`, and as its title the API-equivalent words and the minutes.
    847:// One step's cell in a round's row: its state in words, then its label.
    848:function stepCell(state, label, title) {
    849:  return h("span", { class: `step ${state}`, title: title || null }, `${STEP_WORDS[state] || ""}${label}`);
    852:// A round's reviews, each reviewer's verdict, as the reviews cell's title.

### Call 18

Command:
    sed -n 840,960p scripts/board.html | grep -n "" | head -130
Exit: 0
Output:
    102:    parts.push(h("div", { class: "now-line" }, `→ now: ${land ? `landing${p.round ? ` L${p.round}` : ""} · ` : ""}${said}`));
    103:    parts.push(...progressNotes(p));
    104:  }
    105:  return parts.length ? h("div", { class: "progress" }, parts) : null;
    106:}
    107:
    108:// What follows the `→ now:` line: the step's time, the plan, a landing's place, wait and moves,
    109:// and why a run stopped early.
    110:function progressNotes(p) {
    111:  const land = p.kind === "land";
    112:  const parts = [];
    113:  if (p.fraction !== null && p.fraction !== undefined) {
    114:    // Inside the card's button a role would be dropped: the line under it says the same in text.
    115:    parts.push(h("div", { class: "bar", "aria-hidden": "true" },
    116:      h("div", { class: "fill", style: `width: ${Math.round(p.fraction * 100)}%` })));
    117:    parts.push(h("div", { class: "meta", title: basisWords(p.basis) },
    118:      `${dur(p.elapsed)} · ~${dur(p.typical)} typical`));
    119:  } else if (p.elapsed !== null && p.elapsed !== undefined) {
    120:    // No typical time to draw against (an open-ended step, or none in history): no bar, never a guess.
    121:    parts.push(h("div", { class: "meta" }, `${dur(p.elapsed)} so far${p.running ? " · running" : ""}`));

### Call 19

Command:
    grep -n '"label": "reviews' tests/*.py | head; grep -n "by_approval\|APPROVALS" scripts/*.py plugins/factory/scripts/*.py | head -40
Exit: 0
Output:
    scripts/retro.py:2048:APPROVALS = ("person", "auto", "autopilot", "shipped", "unrecorded")
    scripts/retro.py:2052:    """A closed change's `APPROVALS` class, from its `landed` record alone, never guessed."""
    scripts/retro.py:2288:    `by_approval`, the window's links (`rework`) under the reworked change's `_approval()` class
    scripts/retro.py:2295:    by_approval = {}
    scripts/retro.py:2296:    for a in APPROVALS:
    scripts/retro.py:2298:        by_approval[a] = {"links": counts[a], "changes": closed,
    scripts/retro.py:2303:    return {"by_approval": by_approval, "by_version": by_version}
    scripts/retro.py:2590:    `APPROVALS`; nothing before the split existed."""
    scripts/retro.py:2591:    rate = ((bugs or {}).get("rate") or {}).get("window", {}).get("by_approval")
    scripts/retro.py:2595:            for a in APPROVALS]  # fmt: skip
    scripts/retro.py:2605:    if approval := rework.get("by_approval"):
    scripts/retro.py:2609:             for a in APPROVALS],
    scripts/retro.py:5695:    now["by_approval"] = {
    scripts/retro.py:5697:        for a in APPROVALS

### Call 20

Command:
    sed -n 2040,2070p scripts/retro.py && sed -n 2270,2310p scripts/retro.py && sed -n 2580,2620p scripts/retro.py && sed -n 5650,5720p scripts/retro.py
Exit: 0
Output:
        before_names: set[str] | None = None
        if len(bounds) >= 2:
            newer, older = bounds[0], bounds[1]
            span = (sdlc.window_start(older), sdlc.window_start(newer))
            closed = sdlc.closed_changes(home, *span, read=False)
            before_names = {c["name"] for c in closed}
            before = window_rate(older["date"], newer["date"], len(closed))
        trend = "unknown"
        if before and min(now["changes"], before["changes"]) >= RATE_MIN_CHANGES:
            a, b = now["rate"], before["rate"]
            trend = "up" if a > b else "down" if a < b else "flat"

        # The same bugs by the window their introducing change closed in (429 R1), whenever they
        # were reported: a window's changes are the ones it closed, so its bugs are theirs alone.
        # Beside it, the reported-window rate's escapes from changes closed before its window
        # (`older`), and those whose introducer is no closed change (`unplaced`, R2).
        now_names = {c["name"] for c in changes}

        def close_rate(names: set[str]) -> dict:
            n = sum(introducer(by) in names for _, by in attributed)

### Call 21

Command:
    grep -n "def pipeline_counts" -A120 scripts/run_records.py | head -170; grep -n '"landed"\]\|\["pipeline"\]\|"pipeline"' scripts/sdlc.py scripts/retro.py | head -20
Exit: 0
Output:
    2660-            effort = found[-1].get("effort")
    2661-            return {"model": found[-1]["model"],
    2662-                    "effort": effort if isinstance(effort, str) else None}  # fmt: skip
    2663-    return None
    2664-
    2665-
    2666-def gate_kind(name: str) -> str | None:
    2667-    """Which gate a file in `build/` records: `round` for a round's script gate
    2668-    (`round-<N>.gate.md`), `land` for a landing's (`land-<N>.gate.md`), else None."""
    2669-    if not name.endswith(".gate.md"):
    scripts/sdlc.py:9820:            rec["metrics"] = rec["findings"] = rec["landed"] = None
    scripts/sdlc.py:9830:                    rec["landed"] = {**landed, **now}
    scripts/retro.py:1745:    landed = [c for c in window if c["counts"] is not None and c["counts"]["landed"]]
    scripts/retro.py:1806:        return c["counts"] is not None and c["counts"]["landed"]
    scripts/retro.py:1834:    said = [c["rec"]["landed"]["unreviewed"] for c in landings if recorded(c)]
    scripts/retro.py:1914:                "landed": c["counts"]["landed"],
    scripts/retro.py:3599:    ways, autonomy, pipeline = (figures.get(k) for k in ("by_way", "autonomy", "pipeline"))
    scripts/retro.py:4006:        "pipeline": pipeline, "workarounds": workarounds, "subtraction": subtraction,
    scripts/retro.py:5240:        "pipeline": f["pipeline"],
    scripts/retro.py:7161:        out["pipeline"] = {k: v for k, v in out["pipeline"].items() if k != "changes"}

### Call 22

Command:
    grep -n "pipeline_counts\|def _way\b\|def _way(" scripts/*.py | head; grep -n "def read_restarts\|def read_upgrade\|RESTARTS\b\|UPGRADE\b" scripts/run_records.py plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    scripts/retro.py:1633:    (`pipeline_counts()`' `machine_waits`): `steps`, per step that waited, its waits and the
    scripts/retro.py:1691:    committed (`pipeline_counts()`' `machine_use`), summed by `run_records.use_by_step()`:
    scripts/retro.py:1777:    left in its change's commit (`run_records.pipeline_counts()`) and its `Sdlc-Landed`: the
    scripts/retro.py:1792:    counts = sdlc.run_records.pipeline_counts
    scripts/retro.py:2080:def _way(c: dict) -> str:
    scripts/run_records.py:2545:    `sdlc.py`'s `conflicts_resolved()` and `pipeline_counts()` both read it by."""
    scripts/run_records.py:2549:def pipeline_counts(show, listing) -> dict | None:
    plugins/factory/scripts/factory.py:3287:def read_restarts(folder: Path) -> tuple[list[dict], list[str]]:
    plugins/factory/scripts/factory.py:3550:def read_upgrade(folder: Path) -> tuple[dict | None, list[str]]:

### Call 23

Command:
    sed -n 1770,1830p scripts/retro.py && sed -n 2075,2100p scripts/retro.py && sed -n 3280,3330p plugins/factory/scripts/factory.py && sed -n 3545,3580p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return None, []
        found.sort()
        problems = []
        if len(found) > 1:
            names = ", ".join(f"build/{p.name}" for _, p in found)
            problems.append(f"{names}: a change is upgraded once, and these are {len(found)} records")
        n, path = found[0]
        where = f"build/{path.name}"
        lines = path.read_text(encoding="utf-8").splitlines()
        m = UPGRADED_RE.match(lines[0]) if lines else None
        if not m:
            return None, [*problems, f"{where} doesn't open with UPGRADED: D<n>"]
        entry = next((d for d in read_ledger(folder) if d["id"] == m.group(1)), None)
        if entry is None or upgrade_answer([entry]) is None:
            return None, [*problems, (
                f"{where} names {m.group(1)}, which isn't a decided blocking line in decisions.md "
                "answered `upgrade to Tier 2`"
            )]  # fmt: skip
        return {
            "round": n, "decision": entry["id"], "question": entry["text"], "answer": entry["answer"],

### Call 24

Command:
    grep -n "def _records_at" -A25 scripts/retro.py && awk 'NR>=5560 && NR<=5650' scripts/retro.py
Exit: 0
Output:
                 "severity": source.get("severity"), "paths": _bug_paths(source.get("paths"))}
            )  # fmt: skip
            texts.setdefault(name, []).append((source.get("id"), text_of(source)))
        for name, row in escapes.items():
            known = [p for b in row["escaped"] for p in b["paths"] or []]
            paths = known if any(b["paths"] is not None for b in row["escaped"]) else None
            seen = review(name)
            marked = []
            for f in seen["findings"]:
                # Named by any of the change's escaped bugs; unknown while one couldn't be read.
                said = [_names(f, text, bug_id, name) for bug_id, text in texts[name]]
                names = True if True in said else None if None in said else False
                marked.append({**f, "on_paths": _on_paths(f["evidence"], paths), "names": names})
            row["review"] = {**seen, "findings": marked}
            row["named"] = sum(f["names"] is True for f in marked)

        # The escape rate, this window's against the one before: bugs reported in a window and tied
        # to a change, over the changes closed in it, whenever they're fixed. Retired ones never.
        ever_fixed = [
            f

### Call 25

Command:
    grep -n "_approval_text(\|by_approval" scripts/retro.py tests/test_retro.py | head -20
Exit: 75
Output:
    569-builder-lays-out-light-review: the machine's slots stayed short for 303.4s, so the command didn't run

### Call 26

Command:
    grep -n "_approval_text(\|by_approval" scripts/retro.py tests/test_retro.py | head -20
Exit: 0
Output:
    scripts/retro.py:2288:    `by_approval`, the window's links (`rework`) under the reworked change's `_approval()` class
    scripts/retro.py:2295:    by_approval = {}
    scripts/retro.py:2298:        by_approval[a] = {"links": counts[a], "changes": closed,
    scripts/retro.py:2303:    return {"by_approval": by_approval, "by_version": by_version}
    scripts/retro.py:2588:def _approval_text(bugs: dict | None) -> str:
    scripts/retro.py:2591:    rate = ((bugs or {}).get("rate") or {}).get("window", {}).get("by_approval")
    scripts/retro.py:2605:    if approval := rework.get("by_approval"):
    scripts/retro.py:3632:        + _approval_text(figures.get("bugs")),  # fmt: skip
    scripts/retro.py:5695:    now["by_approval"] = {
    tests/test_retro.py:654:    assert window["by_approval"] == {
    tests/test_retro.py:661:    assert sum(a["escapes"] for a in window["by_approval"].values()) == window["escapes"] == 5
    tests/test_retro.py:673:    assert rework["by_approval"] == {

### Call 27

Command:
    sed -n 560,700p tests/test_retro.py && sed -n 3620,3640p scripts/retro.py
Exit: 0
Output:
                [[process["rework"][k] for k in ("links", "reworked", "per_change", "questions")]],
            ) + _rework_splits_text(process["rework"]),
            "escapes": _table(
                ["Reported", "Fixed", "Median days to fix", "Rate by report date",
                 "Previous rate by report date", "Trend"],
                [[process["escapes"][k]
                  for k in ("reported", "fixed", "days_to_fix", "rate", "previous", "trend")]],
            ) + _readings_text((figures.get("bugs") or {}).get("rate") or {})
            + _sources_text(process.get("review_sources") or {},
                              process.get("landing_catches"), w)
            + _by_hand_text(process.get("by_hand"), figures.get("bugs"))
            + _approval_text(figures.get("bugs")),  # fmt: skip

            "cycle": unmeasured, "time": unmeasured, "capacity": unmeasured,
            "spend": _spend_text(spend, w["closed"]),
            "indicators": _indicators_text(indicators),
            "insights": _insights_text(insights),
            "experience": _experience_text(experience, figures.get("experience_last")),
            "hosts": _hosts_text(figures.get("hosts")),
        }  # fmt: skip

### Call 28

Command:
    grep -n "^def _close" -A60 tests/test_retro.py | head -90; grep -n "decision.md\|runs/step.md\|STEP" tests/test_retro.py | head -20
Exit: 0
Output:
    4106:    counts = sdlc.run_records.autonomy_counts(*_run({**hand, "decision.md": READY}))
    4112:    files = {"decision.md": READY, "decision-1.md": ESCALATE, "decision-2.md": ESCALATE,
    4116:    alone = sdlc.run_records.autonomy_counts(*_run({"decision.md": ESCALATE}))
    4151:    counts = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": ledger}))
    4200:    files = {"decision.md": READY, "decisions.md": AUTOPILOT_LEDGER,
    4205:    plain = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": AUTOPILOT_LEDGER}))
    4213:    files = {"decision.md": READY, "runs/mended": mended}
    4215:    plain = sdlc.run_records.autonomy_counts(*_run({"decision.md": READY}))
    4225:    before = {"decision.md": READY, "runs/mended": "builder 1\nverifier 1\ncode land-1\n"}
    4230:        "decision.md": READY,
    4242:    plain = fr.autonomy_counts(*_run({"decision.md": READY}))
    4263:        "decision.md": READY,
    4286:    plain = fr.autonomy_counts(*_run({"decision.md": READY}))
    4297:        "decision.md": READY, "runs/mended": "builder 1\nbehaviour 1\n",
    4302:        "decision.md": READY, "runs/mended": "behaviour 1\nbehaviour 2\n",
    4405:    counts = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": SPLIT_LEDGER}))
    4442:    counts = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": LOOK_MARKS_LEDGER}))
    4465:        counts = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": ledger}))
    4468:    old = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": LEDGER}))
    4469:    new = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": LEDGER.replace(

### Call 29

Command:
    grep -n "def land_verdict" -A60 plugins/factory/scripts/landing.py | grep -n "reviewers\|resolved\|behaviour" ; grep -n "def shown_text\|def land_shown\|def _shown\|shown\b" plugins/factory/scripts/landing.py | head -30
Exit: 0
Output:
    843:def land_shown(batch: list[dict]) -> str:
    844:    """What the batch's question calls `as shown`, each change's block of `land_blocks()` one blank
    850:    """Each change's block of what the batch's question calls `as shown`, for the dialog to show
    859:    (`_assumed_shown()`), each default the approver settled with its reason, its `How to
    860:    recover:` lines, the agents' nits to file, by their `shown` line, the approver's notes
    887:            lines += _cases_shown(c["cases"])
    898:            f"{u['text']} → {u['shown']}" if "shown" in u
    904:        lines += listed("Assumed decisions to confirm", [_assumed_shown(d) for d in c["assumed"]])
    909:        lines += listed("Agents' nits to file", [n["shown"] for n in c.get("nits") or []])
    912:        lines += listed("Shown at landing", c.get("shown") or [])
    917:        lines += listed("Looks filed", [f["shown"] for f in c.get("filed") or []])
    925:# --asking` (`write_shown()`), never committed. A way to read the terms, never the terms.
    926:LAND_SHOWN = "sdlc-factory-land-shown.json"
    927:LAND_SHOWN_TEXT = "sdlc-factory-land-shown.md"
    961:def read_shown(root: Path) -> tuple[dict | None, str | None]:
    1021:            out.append(f"- {name}: new to the batch, shown for the first time")
    1027:        out.append(f"- {name} (shown {entry['asked']}): {joined}{moved}")
    1033:def write_shown(
    1084:def _assumed_shown(d: dict) -> str:
    1095:def _cases_shown(cases: dict) -> list[str]:

### Call 30

Command:
    sed -n 690,725p plugins/factory/scripts/landing.py && sed -n 843,925p plugins/factory/scripts/landing.py && sed -n 3660,3700p plugins/factory/scripts/landing.py && grep -n "def change_report\|\"shown\": decision_shown" plugins/factory/scripts/landing.py
Exit: 0
Output:
        # missing `## Evidence`, no verdict read (lines that disagree, or none at all, 301), the
        # arbiter's unread answers.
        mendable: dict[str, list[str]] = {}
        reviews = land_reviews(path, wanted)
        unrun, forged = factory.unrun_replies(root, folder)
        for role in wanted:
            file = path / f"{role}.md"
            if not file.is_file():
                continue
            # A reply whose session couldn't run its commands for the machine's room is never counted
            # (419 R12): left out of `reviews`, its role's to give again.
            rel = f"reviews/land-{n}/{role}.md"
            if rel in unrun:
                reviews.pop(role, None)
                problem = factory.unrun_problem(rel, unrun[rel])
                problems.append(problem)
                mendable.setdefault(role, []).append(problem)
                continue
            if role not in reviews:
    713:        "shown": decision_shown(folder),

### Call 31

Command:
    sed -n 618,690p plugins/factory/scripts/landing.py; grep -n "land_parts(" plugins/factory/scripts/*.py | head
Exit: 0
Output:
        ledger = factory.read_ledger(folder)
        confirms = factory.approver_weighing(folder)[2]
        checks = (pre.get("checks") or {}).get("checks") or []
        # Passed when its accept record is a vouched, current `PASS` (308 R11): `precheck`'s during
        # the build, or `accept`'s since, on the build and `checks.md` as they stand: one verdict for
        # the change's checks together, never each its own. A change shipped whose commit failed is
        # matched on the same digest (`factory.accept_build()`, 308 D3, R12).
        where = root or folder.parents[2]
        passed = (
            bool(checks)
    plugins/factory/scripts/landing.py:629:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    plugins/factory/scripts/landing.py:852:    proposed) right under it (275 R1), then each part `land_parts()` gives it, only those it
    plugins/factory/scripts/landing.py:1086:    approver: <reason>)`, each of the last two only when `land_parts()` has it."""
    plugins/factory/scripts/landing.py:1593:    checks only when they haven't passed on the build as it stands (`land_parts()`, 308 D3) or
    plugins/factory/scripts/landing.py:1648:    parts = land_parts(folder, pre, worktree, cfg)
    plugins/factory/scripts/landing.py:1927:    with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
    plugins/factory/scripts/landing.py:1977:            "intent": intent_parts(folder), **land_parts(folder, pre or {}, worktree, cfg),
    plugins/factory/scripts/landing.py:2598:    (`land_parts()`'s `nits`) as a `[nit]` with its
    plugins/factory/scripts/landing.py:2600:    `file as …` (`land_parts()`'s `filed`, 465 R7) as an `[idea]` or a `[bug]`, opening with
    plugins/factory/scripts/landing.py:2608:    parts = land_parts(folder, pre, root, cfg)

### Call 32

Command:
    sed -n 195,300p plugins/factory/scripts/run_state.py; grep -n '"depth"\|"reviewers"' plugins/factory/scripts/run_state.py
Exit: 0
Output:
        if gate and unreviewed and gate["current"] == "FAIL" and gate["fails"] > factory.GATE_FIXES:
            problems.append(
                f"the gate failed {gate['fails']} times in round {built}: exit {gate['exit']}"
            )
        # A park stands only in front of a gate still to run on this round's build (222 R6, R8).
        waiting = bool(unreviewed and gate and gate["current"] is None)
        park, park_why, out["park_stale"] = _park_state(root, folder, cfg, built, waiting, now)
        out["parked"] = park
        parks = {park_why} if park and park_why else set()
        problems += [park_why] if park_why else []
        out["reworked"] = factory.reworked(folder, built) if built else None
        out["settled"] = settled(rounds, last["round"] if last else 0)
        asked = [
            f"{role}: {c}"
            for role, r in (last["reviews"].items() if last else ())
            if r["verdict"] == "CHANGES"
            for c in r["changes"]
    232:    out.update({k: run[k] for k in ("depth", "sensitive", "why", "reviewers")})
    446:        expected = (_docs_at(docs, built) or run["answered"].get(built) or run)["reviewers"]
    451:        expected = (reading or run)["reviewers"]

### Call 33

Command:
    grep -n "built for one shape" -A12 .sdlc/REVIEW.md guide/review.md | head -40; grep -n "def outside_fences\|def unfenced\|fence" scripts/run_records.py | head -20; grep -n "^REVIEWERS" scripts/run_records.py
Exit: 0
Output:
    .sdlc/REVIEW.md-75-  an item with indented steps, a fence inside notes. The reply is refused, so the run spends its
    .sdlc/REVIEW.md-76-  one mend and stops, or the part is dropped without a word. Look for tests built from real replies
    .sdlc/REVIEW.md-77-  in several shapes, not one, and for each refusal saying how to fix the reply in one try. A fault
    .sdlc/REVIEW.md-78-  the mend can't fix stops the run: raise it as a CHANGE, never as a nit. The most frequent escape
    .sdlc/REVIEW.md-79-  of 2026-11-22 to 2026-12-07: nine, from `244-evidence-from-transcript`,
    .sdlc/REVIEW.md-80-  `249-cited-part-of-a-command` and three earlier factory changes.
    .sdlc/REVIEW.md-81-- **A state an off-path end leaves that no step clears.** A run that ends off its main path (held
    1149:# A fence's opening or closing line, as CommonMark reads one: its character and its length.
    1176:def unfenced_lines(text: str) -> Iterator[str]:
    1177:    """Each line of `text` outside a fenced code block."""
    1178:    fence = None
    1181:        if fence:
    1184:                and m.group(1)[0] == fence[0]
    1185:                and len(m.group(1)) >= len(fence)
    1188:                fence = None
    1190:            fence = m.group(1)
    1252:        for line in unfenced_lines(body):
    1327:    for line in unfenced_lines(text):
    192:REVIEWERS = ("code", "security", "test", "behaviour", "ui", "ux", "docs")
    215:REVIEWERS_RE = re.compile(r"^REVIEWERS: ?(.*?)\s*$")

### Call 34

Command:
    grep -n "UNTESTABLE\|PERSON:\|^## \|^\*\*" plugins/factory/agents/builder.md | head -40; grep -n "^## \|^### \|Why these defaults\|\[light\]\|round-<N>\|Rounds that converge" plugins/factory/README.md | head -80
Exit: 0
Output:
    1158:## What it leaves in the change's folder
    1162:  build/round-<N>.md            the builder's reports, each ending with its ## Evidence
    1163:  build/round-<N>.evidence.md   what each builder session ran, from its own stream: a ## Run
    1165:                                build/round-<N>.behaviour.evidence.md and build/land-<n>…
    1168:  build/round-<N>.files         what each round's build left, hashed by path
    1169:  build/round-<N>.answered.md   ANSWERED: lines and the report's REPORT: hash, for a round only
    1171:  build/round-<N>.directed.md   DIRECTED: lines, each direction (R<k>) or answer asked again
    1174:  build/round-<N>.gate.md       opens GATE: PASS or GATE: FAIL, then each attempt of the gate;
    1238:  reviews/round-<N>/<role>.md   each opens VERDICT: PASS or VERDICT: CHANGES, then - CHANGE: lines
    1239:  reviews/round-<N>/verified.md - KEPT: and - DROPPED: lines, one per change asked for, by its id
    1243:  build/round-<N>.restart.md    RESTART: decision-<n>.md, and WORDS: R<k> with your words: round N
    1245:  build/round-<N>.upgraded.md   UPGRADED: D<k>, the decision your answer upgraded to Tier 2 by:
    1376:## Configuration: `.sdlc/factory.toml`
    1387:[light]                                    # the depth a diff touching no sensitive path gets
    1515:## Autopilot
    1645:### Why these defaults
    1666:- **`[light] rounds` stays 2 and `rounds` 3**: each miss came from rounds that passed, not rounds
    1672:## Mechanism
    1807:### What sdlc reads and writes of the factory's
    1867:## License

### Call 35

Command:
    sed -n 775,796p plugins/factory/README.md; sed -n 1160,1180p plugins/factory/README.md; sed -n 1376,1400p plugins/factory/README.md; sed -n 1645,1672p plugins/factory/README.md; sed -n 349,360p plugins/factory/README.md
Exit: 0
Output:
      against.
    - **`[light] rounds` stays 2 and `rounds` 3**: each miss came from rounds that passed, not rounds
      that ran out.

    `/sdlc:retro` counts how often this holds, as `Landing catches: k of n factory-reviewed changes`,
    so the next change to these defaults can be decided from a window of runs.

    ## Mechanism
    ## Rounds that converge

    - **Built on current code.** Before its spec-writer or its question, `/sdlc-factory:build NNN`
      runs `factory.py fresh`, which brings the change's branch up to the base branch through `sdlc`'s
      own `base` (and its `resolve` when the base changed what the change's uncommitted work changes),
      and shows what moved and the undo, or, for a run it holds, how far behind the base it is. Only the
      change's own branch moves; never a stash, a merge of the base or a force. A
      real conflict is aborted and left for you (`/sdlc:ship` resolves it), and a run that stopped part
      way at `stage: build` is held where it was: its rounds were reviewed on that base, and landing
      rebases and gates it again.
    - **Gated by the script, before any reviewer.** After each builder report, `factory.py gate` runs
      the base branch's `[commands] check` in the change's worktree, never the change's own config, and

### Call 36

Command:
    grep -n "when the diff touches no sensitive path" plugins/factory/skills/build/*.md tests/*.py plugins/factory/README.md docs/*.md | head -30
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:208:> last keeps only doc changes, when the diff touches no sensitive path), and, on a diff touching <ui

### Call 37

Command:
    sed -n 195,235p plugins/factory/skills/build/SKILL.md; grep -n "sensitive path" tests/test_factory_depth.py tests/test_skills.py | head -20
Exit: 0
Output:
    > worktree and branch off <base>, set up by running <command> from the main checkout, write this
    > spec (the spec-writer's draft run already spent), and run the factory on it: the builder plans and
    > builds it, <the run, as above>`

    A Tier 1 seed's dialog is `(yes / show the details / edit the intent / change the tier)`, its
    `no` typed; a Tier 2's `(yes / show the details / edit the intent / revise a requirement)`, its
    `change the tier` typed, and its no a dismissed dialog or a typed no. Its answers are *The seed's
    answers*, in `seed.md`.

    **`show the details`**, chosen or typed (in Other or in the text fallback), prints `start`'s
    `details` whole, exactly as printed, then asks the same dialog again from the same `start`
    output, never running `start` again. It writes nothing and approves nothing. An answer in `typed`
    (the answers past the dialog's four, a hold's typed answers among them), typed, is taken as that
    tests/test_factory_depth.py:141:    """A change at `tier` whose first build touches no sensitive path, with no review yet."""
    tests/test_factory_depth.py:438:        "diff touches no sensitive path), " + TAIL
    tests/test_factory_depth.py:496:        "diff touches no sensitive path), an arbiter weighs each round's "
    tests/test_factory_depth.py:723:    why, reviewers, sensitive paths, limit and first: only the round's list narrows."""
    tests/test_skills.py:2261:    branch lists no sensitive paths."""
    tests/test_skills.py:2273:        "diff touches no sensitive path), and, on a diff touching "
    tests/test_skills.py:2752:    assert "a sensitive path" in flat and "`closes:`" in flat, "where CONFIRM is barred"

### Call 38

Command:
    sed -n 1,200p tests/test_factory_depth.py
Exit: 0
Output:
    def test_a_set_light_list_is_kept_at_either_tier(tmp_path, capsys) -> None:
        """R4, R5: a host's own `[light] reviewers` is used as set, and the Tier 2 default adds
        `test` only when the full depth runs it."""
        root = _light_round(tmp_path / "set", 2, '[light]\nreviewers = ["code"]\n')
        assert _verdicts(root, capsys)["missing"] == ["code", "docs"], "a list set by hand is kept"
        cfg = factory.load_config(root)[0]
        assert cfg["light"]["chosen"] is True
        assert factory.light_reviewers(cfg, 2) == factory.light_reviewers(cfg, 1) == ["code"]
        root = _light_round(tmp_path / "no-test", 2, 'reviewers = ["code", "security"]\n')
        assert _verdicts(root, capsys)["missing"] == ["code", "docs"], "never one the full depth lacks"


    def test_a_light_round_includes_the_behaviour_reviewer(tmp_path, capsys) -> None:
        """136 R1: unset, `[light]` runs `behaviour` beside `code` at either tier, as the landing's
        own first check does, so a Tier 1 light round isn't complete without it."""
        root = _light_round(tmp_path, 1)
        cfg = factory.load_config(root)[0]
        assert factory.light_reviewers(cfg, 1) == ["code", "behaviour"]
        assert factory.light_reviewers(cfg, 2) == ["code", "test", "behaviour"], "REVIEWERS order"

### Call 39

Command:
    sed -n 1582,1620p plugins/factory/scripts/factory.py; grep -n "^def _build_report\|^def _change\b\|^def _change(\|^def _verdicts\|^def _touch\|^LISTED\|^FULL\|^def _run\b\|^def _run(\|^def _recorded\|^def _report" -A12 tests/factory_helpers.py | head -150
Exit: 0
Output:
    251-
    252-
    253:def _touch(root: Path, path: str) -> None:
    254-    (root / path).parent.mkdir(parents=True, exist_ok=True)
    255-    (root / path).write_text("x\n")
    256-
    257-
    258:def _report(root: Path, n: int, text: str) -> None:
    259-    """A builder report written as-is, evidence or not."""
    260-    folder = root / ".sdlc" / "work" / NAME / "build"
    261-    folder.mkdir(parents=True, exist_ok=True)
    262-    (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
    263-
    264-
    265-# ---------------------------------------------------------------- the supervisor
    266-
    267-
    268-def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    269-    """A main checkout on `main`, and change 008's own worktree beside it, its folder committed on
    270-    its branch: where the supervisor, a session in the main checkout, finds it."""

### Call 40

Command:
    grep -n "def _fake_claude\|def _claude_says\|monkeypatch.setattr(factory, \"_claude\"" tests/factory_helpers.py tests/test_factory_agent.py | head -10; grep -n "task.*\"build\"" tests/test_factory_agent.py | head -10
Exit: 0
Output:
    tests/factory_helpers.py:482:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_agent.py:1118:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_agent.py:1146:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    tests/test_factory_agent.py:1666:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered it."], None, None))
    tests/test_factory_agent.py:1918:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    tests/test_factory_agent.py:1933:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_agent.py:1962:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: calls.append(argv) or (0, ["x"]))
    tests/test_factory_agent.py:2054:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_agent.py:2320:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    tests/test_factory_agent.py:2325:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [again], None, None, []))
    519:        "cache_read": 1000, "purpose": "build", "task": "build", "round": 1,
    1554:    assert [r["task"] for r in rows] == ["build"], "no figures, no row"
    1560:    assert [(r["task"], r["purpose"]) for r in rows] == [("build", "build"), ("review", "build")]

### Call 41

Command:
    sed -n 460,500p tests/factory_helpers.py; sed -n 1530,1565p tests/test_factory_agent.py; sed -n 1,60p tests/test_factory_agent.py | grep -n "import\|from" 
Exit: 0
Output:
        rows = [json.loads(x) for x in (folder / "runs" / "costs.jsonl").read_text().splitlines()]
        assert [(r["task"], r["purpose"]) for r in rows] == [("build", "build"), ("review", "build")]


    @pytest.mark.parametrize(
        "argv", [["--task", "review", "--role", "verifier"], ["--task", "verify"],
                 ["--task", "land-verify"]], ids=["role", "task", "land-task"],
    8:from __future__ import annotations
    10:import json
    11:import os
    12:import re
    13:import subprocess
    14:import sys
    15:from datetime import datetime
    16:from pathlib import Path
    18:import pytest
    19:from factory_helpers import (
    30:    _from_main,
    51:def test_a_change_is_found_in_its_worktree_from_the_main_checkout(tmp_path, capsys) -> None:
    52:    root, tree = _from_main(tmp_path)

### Call 42

Command:
    sed -n 410,500p tests/test_factory_depth.py; sed -n 2255,2285p tests/test_skills.py; grep -n "^PROMPT_PARTS\|def _prompt_parts\|PROMPT_PARTS =" -A10 plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
        )
        assert "Ask `start`'s `question` literally, as printed; never word your own." in question
        builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")
        assert "build/round-N.gate.md" in builder and "## A red gate" in builder
        assert "- KEPT:" in builder and "`- DROPPED:` line is not yours" in builder
        for role in ("code", "security", "test", "ui", "ux"):
            text = (FACTORY / "agents" / f"reviewer-{role}.md").read_text(encoding="utf-8")
            assert "- PREEXISTING:" in text and "never raise a settled point again" in text, role
        approver = (FACTORY / "agents" / "approver.md").read_text(encoding="utf-8")
    8470:PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
    8471-    name: {key: frozenset(names.split()) for key, names in parts.items()}
    8472-    for name, parts in {
    8473-        "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
    8474-                   "direction": "ids words",
    8475-                   "weigh": "ids", "weigh-no-confirm": "ids why", "weigh-bare": "ids",
    8476-                   "versions": "versions"},
    8477-        "spec": {"draft": "", "upgraded": "round decision question answer before",
    8478-                 "revise": "words", "recheck": "", "autopilot": "policy", "seed": "",
    8479-                 "nits": "nits", "notes": "path"},
    8480-        "build": {"first": "", "restart": "before rel archive round", "restart-words": "words",

### Call 43

Command:
    sed -n 1,40p tests/test_run_records.py; sed -n 1149,1195p scripts/run_records.py
Exit: 0
Output:
    def unfenced_lines(text: str) -> Iterator[str]:
        """Each line of `text` outside a fenced code block."""
        fence = None
        for line in text.splitlines():
            m = FENCE_MARK_RE.match(line)
            if fence:
                if (
                    m
                    and m.group(1)[0] == fence[0]
                    and len(m.group(1)) >= len(fence)
                    and not m.group(2).strip()
                ):
                    fence = None
            elif m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
                fence = m.group(1)
            else:
                yield line


    def _vouched_record(folder: Path, rel: str, ledger: Path | None) -> str | None:

### Call 44

Command:
    ls tests | grep -i "record\|run_rec"; grep -ln "run_records\." tests/*.py | head -20; grep -n "^import\|^from\|^ROOT\|^RR\|run_records = \|_load" tests/test_records_ledger.py | head
Exit: 75
Output:
    569-builder-lays-out-light-review: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 45

Command:
    ls tests | grep -i "record\|run_rec"; grep -n "^import\|^from\|^ROOT\|run_records = \|spec_from" tests/test_records_ledger.py | head
Exit: 0
Output:
    test_evidence_record.py
    test_record_lifecycle.py
    test_record_pull_request.py
    test_records_ledger.py
    12:from __future__ import annotations
    14:import json
    15:import subprocess
    16:import sys
    17:from pathlib import Path
    19:import pytest
    20:from factory_helpers import (
    203:import importlib.util, sys
    204:from pathlib import Path
    205:spec = importlib.util.spec_from_file_location("f", sys.argv[1])

### Call 46

Command:
    uv run --group dev pytest -q tests/test_run_records.py 2>&1 | tail -8
Exit: 0
Output:
    FAILED tests/test_run_records.py::test_a_report_s_skip_lines_are_read_in_every_shape_a_model_writes
    FAILED tests/test_run_records.py::test_a_fenced_skip_line_is_an_example_never_read
    FAILED tests/test_run_records.py::test_a_bad_skip_line_leaves_the_whole_list_unread[no-reason]
    FAILED tests/test_run_records.py::test_a_bad_skip_line_leaves_the_whole_list_unread[blank-reason]
    FAILED tests/test_run_records.py::test_a_bad_skip_line_leaves_the_whole_list_unread[unknown]
    FAILED tests/test_run_records.py::test_a_bad_skip_line_leaves_the_whole_list_unread[twice]
    FAILED tests/test_run_records.py::test_no_factory_script_keeps_its_own_skip_parser
    7 failed in 5.32s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_run_records.py 2>&1 | tail -8
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed in 0.70s

### Call 48

Command:
    uv run --group dev pytest -q tests/test_run_records.py 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: assert ([('behaviour...mple')], None) == ([], None)
    E
    E         At index 0 diff: [('behaviour', 'an example')] != []
    E         Use -v to get more diff
    1 failed, 6 passed in 0.63s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_run_records.py 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: None
    E       assert ([('code', 'fi...st', 'again')] == []
    E
    E         Left contains 3 more items, first extra item: ('code', 'fine')

### Call 50

Command:
    uv run --group dev pytest -q tests/test_run_records.py 2>&1 | tail -1
Exit: 0
Output:
    7 passed in 0.41s

### Call 51

Command:
    grep -n "def claude" -A30 tests/conftest.py | head -45; grep -n '"rework", None' tests/test_factory_agent.py | head -5
Exit: 0
Output:
    716:def claude(tmp_path: Path, monkeypatch):
    717-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    718-    bin_dir = tmp_path / "claude-bin"
    719-    bin_dir.mkdir()
    720-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    721-    (bin_dir / "claude").chmod(0o755)
    722-    log = tmp_path / "claude.jsonl"
    723-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    724-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    725-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    726-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    727-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    728-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    729-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []
    1159:    code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
    2075:    code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
    2080:    code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
    2110:    _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
    2133:    code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)

### Call 52

Command:
    sed -n 1125,1170p tests/test_factory_agent.py; sed -n 19,50p tests/test_factory_agent.py
Exit: 0
Output:
        _fixed,
        _from_main,
        _gate,
        _gate_config,
        _git,
        _on_main,
        _recorded,
        _report,
        _restart,
        _review,
        _round,
        _run,
        _verdicts,
        _verified,
        factory,
        said_calls,
        sdlc,
    )

    # ---------------------------------------------------------------- the supervisor

### Call 53

Command:
    sed -n 2040,2090p tests/test_factory_agent.py; grep -n "^def _round\b\|^def _round(\|^def _gate(\|^def _verified(" -A15 tests/factory_helpers.py | head -50
Exit: 0
Output:
    219-def _main_moves(root: Path, *names: str) -> None:
    220-    """A commit on `main` for each name, adding that file, then back on the change's branch."""
    221-    _git(root, "checkout", "-q", "main")
    --
    308:def _gate(root, capsys) -> tuple[int, dict]:
    309-    return _run(capsys, factory.cmd_gate, root, "008")
    310-
    311-
    312-def _fixed(root: Path, n: int = 1) -> None:
    313-    """What a fix does to the round's report: added to, so `build_hash()`, over the report and the
    314-    snapshot together, reads the build as a new one."""
    315-    report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
    316-    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    317-
    318-
    319-# ---------------------------------------------------------------- the step record (088)
    320-
    321-
    322-def _step(root: Path) -> Path:
    323-    return root / ".sdlc" / "work" / NAME / factory.run_records.STEP

### Call 54

Command:
    cat >> tests/test_factory_agent.py <<'EOF'


    # ---------------------------------------------------------------- the builder's panel (569)

    SKIPS = (
        "Built it.\n\n- SKIP REVIEW: behaviour: only README prose changed\n"
        "- SKIP REVIEW: `test` — no requirement's test changed\n"
    )


    @pytest.mark.portable
    def test_the_build_task_records_its_report_s_skips_vouched(tmp_path, capsys, monkeypatch):
        """569 R2: `agent --task build` writes `build/round-1.panel.md` beside the report it files,
        vouched, holding the skips as `skipped_reviews()` read them; a report with none records
        `SKIP: none`, and one that doesn't read records `UNREAD:`."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _prompts(monkeypatch, SKIPS)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        record = folder / "build" / "round-1.panel.md"
        assert record.read_text(encoding="utf-8") == (
            "SKIP: behaviour: only README prose changed\nSKIP: test: no requirement's test changed\n"
        )
        assert factory.vouched(root, folder, record), "the record is the script's, vouched"
        for reply, want in (
            ("Built it.\n", "SKIP: none\n"),
            ("Built it.\n- SKIP REVIEW: behaviour\n", "UNREAD: `- SKIP REVIEW: behaviour`: no reason"),
        ):
            (folder / "build" / "round-1.md").unlink()
            _prompts(monkeypatch, reply)
            code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
            assert code == 0, out
            assert record.read_text(encoding="utf-8").startswith(want), reply
            assert factory.vouched(root, folder, record), reply


    @pytest.mark.portable
    def test_a_rework_s_skip_lines_write_no_panel_record(tmp_path, capsys, monkeypatch):
        """569 R2, R7: only the build task writes a panel record; a rework's report with skip lines
        leaves round 1's record as it was and writes none for round 2."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        _prompts(monkeypatch, "Built it.\n")
        assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
        first = (folder / "build" / "round-1.panel.md").read_text(encoding="utf-8")
        _kept(root, 1)
        _prompts(monkeypatch, SKIPS)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
        assert code == 0 and out["to"].endswith("build/round-2.md"), out
        assert not (folder / "build" / "round-2.panel.md").exists()
        assert (folder / "build" / "round-1.panel.md").read_text(encoding="utf-8") == first
    EOF
    uv run --group dev pytest -q tests/test_factory_agent.py -k "panel" 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-53/test_a_rework_s_skip_lines_wri0/repo/.sdlc/work/008-reopen-drafts/build/round-1.panel.md
    1 failed, 176 deselected in 1.50s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py -k "panel or skip_lines" 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Output:
    1 passed, 176 deselected in 1.72s

### Call 56

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py::test_the_build_task_records_its_report_s_skips_vouched tests/test_factory_agent.py::test_a_rework_s_skip_lines_write_no_panel_record 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Output:
    2 passed in 3.05s

### Call 57

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py::test_a_rework_s_skip_lines_write_no_panel_record 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert not True
    E        +  where True = exists()
    E        +    where exists = ((PosixPath('<tmp>/pytest-of-<user>/pytest-59/test_a_rework_s_skip_lines_wri0/repo/.sdlc/work/008-reopen-drafts') / 'build') / 'round-2.panel.md').exists
    1 failed in 1.78s

### Call 58

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py::test_the_build_task_records_its_report_s_skips_vouched 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    1 passed in 1.38s

### Call 59

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py::test_the_build_task_records_its_report_s_skips_vouched 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: the record is the script's, vouched
    E       assert False
    E        +  where False = <function vouched at 0x109220720>(PosixPath('<tmp>/pytest-of-<user>/pytest-65/test_the_build_task_records_it0/repo'), PosixPath('/private/var/folders/77/7hp7dyv
    E        +    where <function vouched at 0x109220720> = factory.vouched

### Call 60

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py::test_the_build_task_records_its_report_s_skips_vouched tests/test_factory_agent.py::test_a_rework_s_skip_lines_write_no_panel_record 2>&1 | tail -1
Exit: 0
Output:
    2 passed in 2.18s

### Call 61

Command:
    grep -n "^def _restart\|^def _escalated\|^def _tier1_run\|^def _upgraded" -A25 tests/factory_helpers.py | head -110
Exit: 0
Output:
    410-    spec = (ROOT / "templates" / "spec.md").read_text(encoding="utf-8")
    411-    (folder / "spec.md").write_text(spec, encoding="utf-8")
    412-    plan = (ROOT / "templates" / "plan.md").read_text(encoding="utf-8")
    413-    (folder / "plan.md").write_text(plan, encoding="utf-8")
    414-
    415-
    416-# The readings each platform gives, and what each says (237 R6): True for pressure, False for
    417-# none, None for no reading. `tests/test_factory_gate.py` reads the factory's from it,
    418-# `tests/test_hand_gate.py` holds sdlc's copy to it.
    419-PSI = "some avg10={} avg60=0.00 avg300=0.00 total=1\nfull avg10=0.00 avg60=0.00 total=0\n"
    420-MEMINFO = "MemTotal:       {} kB\nMemFree:          1000 kB\nMemAvailable:   {} kB\n"
    421-PRESSURE_SAMPLES = [
    422-    ("darwin", "1\n", False),
    423-    ("darwin", "2\n", True),
    424-    ("darwin", "4\n", True),
    425-    ("darwin", "0\n", False),
    426-    ("darwin", "", None),
    427-    ("darwin", "sysctl: unknown oid\n", None),
    428-    ("linux-psi", PSI.format("0.00"), False),
    429-    ("linux-psi", PSI.format("9.99"), False),

### Call 62

Command:
    sed -n 3172,3185p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _rounds_at_depth(root: Path, folder: Path, cfg: dict) -> tuple[list[dict], list[str], dict]:
        """The rounds, their problems and the run's depth, each round's `complete` judged against the
        reviewers that depth expects, the UI reviewers among them when they join (`ui_review()`) and
        the docs reviewer when it does (`docs_review()`), and
        its `start` whether a restart or the upgrade starts a run there; and the newest restart
        (`restart`, or None) and the upgrade (`upgrade`, or None), whose round starts the run, the
        newer of the two; and the docs round's reading (`docs_round`, or None, 271), a round complete
        once its docs reviewer replied and never beyond `[light]`; and the replies `runs/unrun` lists
        (`unrun`, 419), each left out of its round, an unvouched note a problem (`UNRUN_FORGED`,
        `UNRUN_CHANGED`)."""
        unrun, forged = unrun_replies(root, folder)
        rounds, problems = read_rounds(folder, cfg["reviewers"], unrun=unrun)
        problems += [forged] if forged else []
        restarts, wrong = read_restarts(folder)

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text(encoding="utf-8")
    old_doc = """    (`unrun`, 419), each left out of its round, an unvouched note a problem (`UNRUN_FORGED`,
        `UNRUN_CHANGED`).\"\"\"
        unrun, forged = unrun_replies(root, folder)"""
    new_doc = """    (`unrun`, 419), each left out of its round, an unvouched note a problem (`UNRUN_FORGED`,
        `UNRUN_CHANGED`); and at the light depth the panel its builder laid out (`panel`,
        `panel_reading()`, 569), its skipped reviewers out of `reviewers` before the joining ones
        are added, so every reader of the run's reviewers sees one panel.\"\"\"
        unrun, forged = unrun_replies(root, folder)"""
    assert s.count(old_doc) == 1
    s = s.replace(old_doc, new_doc)
    old = """    run = depth(root, cfg, rounds, starts, tier, excused=n)
        _judge_rounds(root, folder, cfg, run, rounds, first, listed, docs)
        reading = docs_round(folder, cfg, rounds, n, first, docs) if run["depth"] == "light" else None
        there = build_round(folder) >= n or any(r["round"] == n for r in rounds)
        if there and not (reading and reading["light"]):
            strayed = n if reading else None
            run = depth(root, cfg, rounds, starts, tier, strayed=strayed)
            _judge_rounds(root, folder, cfg, run, rounds, first, listed, docs)"""
    new = """    run = depth(root, cfg, rounds, starts, tier, excused=n)
        # The builder's panel (569), read once, only when a reading is light.
        panel = panel_reading(root, folder, cfg, first, tier) if run["depth"] == "light" else None
        _apply_panel(run, panel)
        _judge_rounds(root, folder, cfg, run, rounds, first, listed, docs)
        reading = docs_round(folder, cfg, rounds, n, first, docs) if run["depth"] == "light" else None
        there = build_round(folder) >= n or any(r["round"] == n for r in rounds)
        if there and not (reading and reading["light"]):
            strayed = n if reading else None
            run = depth(root, cfg, rounds, starts, tier, strayed=strayed)
            if run["depth"] == "light" and panel is None:
                panel = panel_reading(root, folder, cfg, first, tier)
            _apply_panel(run, panel)
            _judge_rounds(root, folder, cfg, run, rounds, first, listed, docs)"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    grep -n 'out.update({k: run\[k\] for k in ("depth", "sensitive", "why", "reviewers")})' plugins/factory/scripts/run_state.py
Exit: 0
Output:
    232:    out.update({k: run[k] for k in ("depth", "sensitive", "why", "reviewers")})

### Call 64

Command:
    grep -n "^RECONSIDERED\|^ESCALATE\b\|^READY" tests/factory_helpers.py; tail -5 tests/test_factory_depth.py
Exit: 0
Output:
    333:RECONSIDERED = (
        text = " ".join((ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").split())
        bullet = text.split("**Depth follows risk.**")[1].split("### ")[0]
        assert "one docs-only round" in bullet and "the docs reviewer alone" in bullet
        assert "`[light] rounds` is below `rounds`" in bullet
        assert "exhausts" in bullet and "a docs round that strays" in bullet.lower()

### Call 65

Command:
    cat >> tests/test_factory_depth.py <<'EOF'


    # ---------------------------------------------------------------- the builder's panel (569)

    SKIP_BEHAVIOUR = "- SKIP REVIEW: behaviour: only a test's fixture changed\n"
    SKIP_TEST = "- SKIP REVIEW: `test` — no requirement's test changed\n"


    def _panel_round(root: Path, n: int, *lines: str, record: bool = True) -> None:
        """Round `n`'s builder report holding `lines`, and, with `record`, its panel record as
        `agent --task build` writes it (`record_panel()`), vouched."""
        _build_report(root, n, *lines)
        folder = root / ".sdlc" / "work" / NAME
        if record:
            factory.record_panel(root, folder, folder / "build" / f"round-{n}.md")


    def _tests_only(tmp_path: Path, tier: int = 1, stage: str = "build") -> Path:
        """A light change whose diff is a test alone, so the docs reviewer never joins."""
        root = _change(tmp_path, tier, stage, config=LISTED)
        _touch(root, "tests/test_a.py")
        return root


    def test_a_first_report_s_skips_narrow_a_light_run_s_panel(tmp_path, capsys) -> None:
        """569 R3: at Tier 2 with the default config, round 1 skipping `behaviour` and `test` expects
        `code` alone, and the round is complete once it replied."""
        root = _tests_only(tmp_path, 2)
        _panel_round(root, 1, SKIP_BEHAVIOUR, SKIP_TEST)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"], out["reviewers"]) == ("light", ["code"], ["code"])
        assert [s["role"] for s in out["panel"]["skipped"]] == ["behaviour", "test"]
        assert out["panel"]["skipped"][0]["why"] == "only a test's fixture changed"
        _review(root, 1, "code", "VERDICT: PASS")
        out = _verdicts(root, capsys)
        assert out["rounds"][0]["complete"] and out["next"] == "approve", out["next"]


    def test_a_skip_of_the_floor_or_a_joining_reviewer_is_refused(tmp_path, capsys) -> None:
        """569 R4: a skip of `code`, the floor, or of `docs`, which joins by its own rule, is refused
        with its fixed why and that reviewer stays; the skip of `behaviour` still stands."""
        root = _tests_only(tmp_path)
        _panel_round(
            root, 1, "- SKIP REVIEW: code: a one-line change\n", SKIP_BEHAVIOUR,
            "- SKIP REVIEW: docs: no doc changed\n",
        )  # fmt: skip
        out = _verdicts(root, capsys)
        assert out["missing"] == ["code"]
        assert out["panel"]["refused"] == [
            {"role": "code", "why": "in [light] reviewers"},
            {"role": "docs", "why": "joins by its own rule"},
        ]
        assert [s["role"] for s in out["panel"]["skipped"]] == ["behaviour"]


    def test_a_host_s_light_list_is_its_whole_panel(tmp_path, capsys) -> None:
        """569 R4: with the base branch's `[light] reviewers = ["code", "behaviour"]`, the host's list
        is the floor, so a skip of `behaviour` is refused and the panel is the host's."""
        root = _tests_only(tmp_path)
        _on_base(root, '[light]\nreviewers = ["code", "behaviour"]\n')
        _panel_round(root, 1, SKIP_BEHAVIOUR)
        out = _verdicts(root, capsys)
        assert out["missing"] == ["code", "behaviour"]
        assert out["panel"]["refused"] == [{"role": "behaviour", "why": "in [light] reviewers"}]
        assert out["panel"]["skipped"] == [] and "nothing" in out["panel"]["why"]


    @pytest.mark.parametrize("case", ["no record", "unvouched", "unread", "nothing skippable"])
    def test_a_panel_that_can_t_be_read_runs_today_s(tmp_path, capsys, case) -> None:
        """569 R5: no record, an unvouched one, an `UNREAD:` one, or nothing skippable: the run's
        reviewers are today's light panel, and `panel.why` names which held."""
        root = _tests_only(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        record = folder / "build" / "round-1.panel.md"
        if case == "no record":
            _panel_round(root, 1, SKIP_BEHAVIOUR, record=False)
        elif case == "unvouched":
            _panel_round(root, 1, SKIP_BEHAVIOUR, record=False)
            record.write_text("SKIP: behaviour: written by hand\n", encoding="utf-8")
        elif case == "unread":
            _panel_round(root, 1, SKIP_BEHAVIOUR, "- SKIP REVIEW: behaviour\n")
            assert record.read_text(encoding="utf-8").startswith("UNREAD: ")
        else:
            _on_base(root, '[light]\nreviewers = ["code", "behaviour"]\n')
            _panel_round(root, 1)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"]) == ("light", ["code", "behaviour"]), case
        assert out["panel"]["skipped"] == [], case
        said = {"no record": "no build/round-1.panel.md", "unvouched": "isn't vouched",
                "unread": "didn't read", "nothing skippable": "nothing in this run's light panel"}
        assert said[case] in out["panel"]["why"], out["panel"]["why"]


    def test_a_full_run_never_reads_the_panel(tmp_path, capsys) -> None:
        """569 R6: a diff touching a `[review] sensitive` path runs every full reviewer, whatever
        round 1's report skips, and its panel is empty."""
        root = _change(tmp_path, 1, "build", config=LISTED)
        _touch(root, "src/secret/key.py")
        _panel_round(root, 1, SKIP_BEHAVIOUR)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"]) == ("full", [*FULL, "docs"])
        assert out["panel"] == {"skipped": [], "refused": [], "why": None}


    def _kept_light(root: Path, n: int, *roles: str) -> None:
        """Light round `n` reviewed by `roles`, `code` asking for a change the arbiter kept."""
        _review(root, n, "code", "VERDICT: CHANGES", f"tests/test_a.py:1: fix {n}")
        for role in roles:
            _review(root, n, role, "VERDICT: PASS")
        _verified(root, n, kept=[f"code: tests/test_a.py:1: fix {n}"])


    def test_a_later_report_s_skips_are_never_read(tmp_path, capsys) -> None:
        """569 R7: the panel is the run's first report's; round 2's skip of `test`, even with a
        vouched record beside it, leaves `test` expected."""
        root = _tests_only(tmp_path, 2)
        _panel_round(root, 1)
        _kept_light(root, 1, "test", "behaviour")
        _panel_round(root, 2, SKIP_TEST)
        out = _verdicts(root, capsys)
        assert (out["round"], out["missing"]) == (2, ["code", "test", "behaviour"]), out["missing"]


    def test_a_restart_reads_its_own_first_round_s_record(tmp_path, capsys) -> None:
        """569 R7: after a restart the restart round's record decides: round 1 skipped `behaviour`,
        the restart's round 3 skips nothing, so round 3 expects `behaviour`."""
        root = _tests_only(tmp_path, 1, "test")
        folder = root / ".sdlc" / "work" / NAME
        _panel_round(root, 1, SKIP_BEHAVIOUR)
        _kept_light(root, 1)
        _build_report(root, 2)
        _kept_light(root, 2)
        (folder / "decision.md").write_text(RECONSIDERED, encoding="utf-8")
        code, out = _run(capsys, factory.cmd_restart, root, "008", None)
        assert code == 0, out
        _panel_round(root, 3)
        out = _verdicts(root, capsys)
        assert (out["round"], out["missing"]) == (3, ["code", "behaviour"]), out
        assert "round 3's report skips no reviewer" in out["panel"]["why"]


    def test_a_skipped_panel_judges_beyond_against_the_panel_before_skips(tmp_path, capsys) -> None:
        """569 R8: round 1 skipped `behaviour`, which replied anyway: round 2 is still light, since
        `beyond` reads the panel before skips; a round that ran `security` makes the run full."""
        root = _tests_only(tmp_path)
        _panel_round(root, 1, SKIP_BEHAVIOUR)
        _kept_light(root, 1, "behaviour")
        _build_report(root, 2)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["round"], out["missing"]) == ("light", 2, ["code"]), out["why"]
        _review(root, 1, "security", "VERDICT: PASS")
        out = _verdicts(root, capsys)
        assert out["depth"] == "full" and "never lightens" in out["why"]
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    s = p.read_text()
    s = s.replace("    NAME,\n    ROOT,\n", "    NAME,\n    RECONSIDERED,\n    ROOT,\n", 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py -k "panel or skip or floor or host_s_light or later_report or restart_reads or beyond_against" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -30
Exit: 75
Output:
    569-builder-lays-out-light-review: the machine's slots stayed short for 303.8s, so the command didn't run

### Call 66

Command:
    grep -c "the builder's panel (569)" tests/test_factory_depth.py
Exit: 75
Output:
    569-builder-lays-out-light-review: the machine's slots stayed short for 303.9s, so the command didn't run

### Call 67

Command:
    grep -c "the builder's panel (569)" tests/test_factory_depth.py; grep -c "RECONSIDERED" tests/test_factory_depth.py
Exit: 0
Output:
    0
    0

### Call 68

Command:
    cat >> tests/test_factory_depth.py <<'EOF'


    # ---------------------------------------------------------------- the builder's panel (569)

    SKIP_BEHAVIOUR = "- SKIP REVIEW: behaviour: only a test's fixture changed\n"
    SKIP_TEST = "- SKIP REVIEW: `test` — no requirement's test changed\n"


    def _panel_round(root: Path, n: int, *lines: str, record: bool = True) -> None:
        """Round `n`'s builder report holding `lines`, and, with `record`, its panel record as
        `agent --task build` writes it (`record_panel()`), vouched."""
        _build_report(root, n, *lines)
        folder = root / ".sdlc" / "work" / NAME
        if record:
            factory.record_panel(root, folder, folder / "build" / f"round-{n}.md")


    def _tests_only(tmp_path: Path, tier: int = 1, stage: str = "build") -> Path:
        """A light change whose diff is a test alone, so the docs reviewer never joins."""
        root = _change(tmp_path, tier, stage, config=LISTED)
        _touch(root, "tests/test_a.py")
        return root


    def test_a_first_report_s_skips_narrow_a_light_run_s_panel(tmp_path, capsys) -> None:
        """569 R3: at Tier 2 with the default config, round 1 skipping `behaviour` and `test` expects
        `code` alone, and the round is complete once it replied."""
        root = _tests_only(tmp_path, 2)
        _panel_round(root, 1, SKIP_BEHAVIOUR, SKIP_TEST)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"], out["reviewers"]) == ("light", ["code"], ["code"])
        assert [s["role"] for s in out["panel"]["skipped"]] == ["behaviour", "test"]
        assert out["panel"]["skipped"][0]["why"] == "only a test's fixture changed"
        _review(root, 1, "code", "VERDICT: PASS")
        out = _verdicts(root, capsys)
        assert out["rounds"][0]["complete"] and out["next"] == "approve", out["next"]


    def test_a_skip_of_the_floor_or_a_joining_reviewer_is_refused(tmp_path, capsys) -> None:
        """569 R4: a skip of `code`, the floor, or of `docs`, which joins by its own rule, is refused
        with its fixed why and that reviewer stays; the skip of `behaviour` still stands."""
        root = _tests_only(tmp_path)
        _panel_round(
            root, 1, "- SKIP REVIEW: code: a one-line change\n", SKIP_BEHAVIOUR,
            "- SKIP REVIEW: docs: no doc changed\n",
        )  # fmt: skip
        out = _verdicts(root, capsys)
        assert out["missing"] == ["code"]
        assert out["panel"]["refused"] == [
            {"role": "code", "why": "in [light] reviewers"},
            {"role": "docs", "why": "joins by its own rule"},
        ]
        assert [s["role"] for s in out["panel"]["skipped"]] == ["behaviour"]


    def test_a_host_s_light_list_is_its_whole_panel(tmp_path, capsys) -> None:
        """569 R4: with the base branch's `[light] reviewers = ["code", "behaviour"]`, the host's list
        is the floor, so a skip of `behaviour` is refused and the panel is the host's."""
        root = _tests_only(tmp_path)
        _on_base(root, '[light]\nreviewers = ["code", "behaviour"]\n')
        _panel_round(root, 1, SKIP_BEHAVIOUR)
        out = _verdicts(root, capsys)
        assert out["missing"] == ["code", "behaviour"]
        assert out["panel"]["refused"] == [{"role": "behaviour", "why": "in [light] reviewers"}]
        assert out["panel"]["skipped"] == [] and "nothing" in out["panel"]["why"]


    @pytest.mark.parametrize("case", ["no record", "unvouched", "unread", "nothing skippable"])
    def test_a_panel_that_can_t_be_read_runs_today_s(tmp_path, capsys, case) -> None:
        """569 R5: no record, an unvouched one, an `UNREAD:` one, or nothing skippable: the run's
        reviewers are today's light panel, and `panel.why` names which held."""
        root = _tests_only(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        record = folder / "build" / "round-1.panel.md"
        if case == "no record":
            _panel_round(root, 1, SKIP_BEHAVIOUR, record=False)
        elif case == "unvouched":
            _panel_round(root, 1, SKIP_BEHAVIOUR, record=False)
            record.write_text("SKIP: behaviour: written by hand\n", encoding="utf-8")
        elif case == "unread":
            _panel_round(root, 1, SKIP_BEHAVIOUR, "- SKIP REVIEW: behaviour\n")
            assert record.read_text(encoding="utf-8").startswith("UNREAD: ")
        else:
            _on_base(root, '[light]\nreviewers = ["code", "behaviour"]\n')
            _panel_round(root, 1)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"]) == ("light", ["code", "behaviour"]), case
        assert out["panel"]["skipped"] == [], case
        said = {"no record": "no build/round-1.panel.md", "unvouched": "isn't vouched",
                "unread": "didn't read", "nothing skippable": "nothing in this run's light panel"}
        assert said[case] in out["panel"]["why"], out["panel"]["why"]


    def test_a_full_run_never_reads_the_panel(tmp_path, capsys) -> None:
        """569 R6: a diff touching a `[review] sensitive` path runs every full reviewer, whatever
        round 1's report skips, and its panel is empty."""
        root = _change(tmp_path, 1, "build", config=LISTED)
        _touch(root, "src/secret/key.py")
        _panel_round(root, 1, SKIP_BEHAVIOUR)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"]) == ("full", [*FULL, "docs"])
        assert out["panel"] == {"skipped": [], "refused": [], "why": None}


    def _kept_light(root: Path, n: int, *roles: str) -> None:
        """Light round `n` reviewed by `roles`, `code` asking for a change the arbiter kept."""
        _review(root, n, "code", "VERDICT: CHANGES", f"tests/test_a.py:1: fix {n}")
        for role in roles:
            _review(root, n, role, "VERDICT: PASS")
        _verified(root, n, kept=[f"code: tests/test_a.py:1: fix {n}"])


    def test_a_later_report_s_skips_are_never_read(tmp_path, capsys) -> None:
        """569 R7: the panel is the run's first report's; round 2's skip of `test`, even with a
        vouched record beside it, leaves `test` expected."""
        root = _tests_only(tmp_path, 2)
        _panel_round(root, 1)
        _kept_light(root, 1, "test", "behaviour")
        _panel_round(root, 2, SKIP_TEST)
        out = _verdicts(root, capsys)
        assert (out["round"], out["missing"]) == (2, ["code", "test", "behaviour"]), out["missing"]


    def test_a_restart_reads_its_own_first_round_s_record(tmp_path, capsys) -> None:
        """569 R7: after a restart the restart round's record decides: round 1 skipped `behaviour`,
        the restart's round 3 skips nothing, so round 3 expects `behaviour`."""
        root = _tests_only(tmp_path, 1, "test")
        folder = root / ".sdlc" / "work" / NAME
        _panel_round(root, 1, SKIP_BEHAVIOUR)
        _kept_light(root, 1)
        _build_report(root, 2)
        _kept_light(root, 2)
        (folder / "decision.md").write_text(RECONSIDERED, encoding="utf-8")
        code, out = _run(capsys, factory.cmd_restart, root, "008", None)
        assert code == 0, out
        _panel_round(root, 3)
        out = _verdicts(root, capsys)
        assert (out["round"], out["missing"]) == (3, ["code", "behaviour"]), out
        assert "round 3's report skips no reviewer" in out["panel"]["why"]


    def test_a_skipped_panel_judges_beyond_against_the_panel_before_skips(tmp_path, capsys) -> None:
        """569 R8: round 1 skipped `behaviour`, which replied anyway: round 2 is still light, since
        `beyond` reads the panel before skips; a round that ran `security` makes the run full."""
        root = _tests_only(tmp_path)
        _panel_round(root, 1, SKIP_BEHAVIOUR)
        _kept_light(root, 1, "behaviour")
        _build_report(root, 2)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["round"], out["missing"]) == ("light", 2, ["code"]), out["why"]
        _review(root, 1, "security", "VERDICT: PASS")
        out = _verdicts(root, capsys)
        assert out["depth"] == "full" and "never lightens" in out["why"]
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    s = p.read_text()
    s = s.replace("    NAME,\n    ROOT,\n", "    NAME,\n    RECONSIDERED,\n    ROOT,\n", 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py -k "panel or skip or floor or host_s_light or later_report or restart_reads or beyond_against" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -30
Exit: 0
Output:
    E       AssertionError: assert ['code', 'behaviour', 'docs'] == ['code', 'behaviour']
    E
    E         Left contains one more item: 'docs'
    E         Use -v to get more diff
    E       AssertionError: nothing skippable
    E       assert ('light', ['c...our', 'docs']) == ('light', ['c... 'behaviour'])
    E
    E         At index 1 diff: ['code', 'behaviour', 'docs'] != ['code', 'behaviour']
    E         Use -v to get more diff
    FAILED tests/test_factory_depth.py::test_a_host_s_light_list_is_its_whole_panel
    FAILED tests/test_factory_depth.py::test_a_panel_that_can_t_be_read_runs_today_s[nothing skippable]
    2 failed, 9 passed, 73 deselected in 69.53s (0:01:09)

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    s = p.read_text()
    old = """    _panel_round(root, 1, SKIP_BEHAVIOUR)
        out = _verdicts(root, capsys)
        assert out["missing"] == ["code", "behaviour"]
        assert out["panel"]["refused"]"""
    new = """    _panel_round(root, 1, SKIP_BEHAVIOUR)
        out = _verdicts(root, capsys)
        # The base's config left in the checkout is in the diff, so `docs` joins by its rule.
        assert out["missing"] == ["code", "behaviour", "docs"]
        assert out["panel"]["refused"]"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    old = """    out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"]) == ("light", ["code", "behaviour"]), case"""
    new = """    out = _verdicts(root, capsys)
        # The base's config left in the checkout is in the diff, so `docs` joins by its rule.
        today = ["code", "behaviour", *(["docs"] if case == "nothing skippable" else [])]
        assert (out["depth"], out["missing"]) == ("light", today), case"""
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_depth.py -k "host_s_light or can_t_be_read" 2>&1 | tail -1
Exit: 0
Output:
    5 passed, 79 deselected in 0.96s

### Call 70

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_a_first_report_s_skips_narrow_a_light_run_s_panel 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert ('light', ['c... 'behaviour']) == ('light', ['code'], ['code'])
    E
    E         At index 1 diff: ['code', 'test', 'behaviour'] != ['code']

### Call 71

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_a_skip_of_the_floor_or_a_joining_reviewer_is_refused tests/test_factory_depth.py::test_a_host_s_light_list_is_its_whole_panel 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: assert [] == ['code']
    E
    E         Right contains one more item: 'code'
    E         Use -v to get more diff
    E       AssertionError: assert ['code', 'docs'] == ['code', 'behaviour', 'docs']
    E

### Call 72

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py -k "can_t_be_read" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -12
Exit: 0
Output:
    E       AssertionError: unvouched
    E       assert ('light', ['code']) == ('light', ['c... 'behaviour'])
    E
    E         At index 1 diff: ['code'] != ['code', 'behaviour']
    E         Use -v to get more diff
    E       AssertionError: round 1's report skips no reviewer
    E       assert "didn't read" in "round 1's report skips no reviewer"
    FAILED tests/test_factory_depth.py::test_a_panel_that_can_t_be_read_runs_today_s[unvouched]
    FAILED tests/test_factory_depth.py::test_a_panel_that_can_t_be_read_runs_today_s[unread]
    2 failed, 2 passed, 80 deselected in 0.91s

### Call 73

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_a_full_run_never_reads_the_panel tests/test_factory_depth.py::test_a_later_report_s_skips_are_never_read 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -12
Exit: 0
Output:
    E       AssertionError: assert ('full', ['co...est', 'docs']) == ('full', ['co...our', 'docs'])
    E
    E         At index 1 diff: ['code', 'security', 'test', 'docs'] != ['code', 'security', 'test', 'behaviour', 'docs']
    E         Use -v to get more diff
    E       AssertionError: ['code', 'behaviour']
    E       assert (2, ['code', 'behaviour']) == (2, ['code', ... 'behaviour'])
    E
    E         At index 1 diff: ['code', 'behaviour'] != ['code', 'test', 'behaviour']
    E         Use -v to get more diff
    FAILED tests/test_factory_depth.py::test_a_full_run_never_reads_the_panel - A...
    FAILED tests/test_factory_depth.py::test_a_later_report_s_skips_are_never_read
    2 failed in 0.47s

### Call 74

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_a_restart_reads_its_own_first_round_s_record 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 75
Output:
    569-builder-lays-out-light-review: the machine's slots stayed short for 303.3s, so the command didn't run

### Call 75

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_a_restart_reads_its_own_first_round_s_record 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 75
Output:
    569-builder-lays-out-light-review: the machine's slots stayed short for 303.3s, so the command didn't run

### Call 76

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_a_restart_reads_its_own_first_round_s_record 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'CHANGES', 'c...st_a.py:1: fix 2'], 'preexisting': [], 'nits': []}}, 'complete': True, ...}], 'decision': None,
    E       assert (3, ['code']) == (3, ['code', 'behaviour'])
    E
    E         At index 1 diff: ['code'] != ['code', 'behaviour']
    E         Use -v to get more diff
    FAILED tests/test_factory_depth.py::test_a_restart_reads_its_own_first_round_s_record

### Call 77

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_a_skipped_panel_judges_beyond_against_the_panel_before_skips 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -6
Exit: 0
Output:
    E       AssertionError: an earlier round ran at the full depth, and a run never lightens
    E       assert ('full', 2, [... 'behaviour']) == ('light', 2, ['code'])
    E
    E         At index 0 diff: 'full' != 'light'
    E         Use -v to get more diff
    FAILED tests/test_factory_depth.py::test_a_skipped_panel_judges_beyond_against_the_panel_before_skips

### Call 78

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_depth.py -k "panel or skip or floor or host_s_light or later_report or restart_reads or beyond_against" tests/test_run_records.py 2>&1 | tail -2
Exit: 75
Output:
    569-builder-lays-out-light-review: the machine's slots stayed short for 303s, so the command didn't run

### Call 79

Command:
    sed -n 700,760p tests/test_factory_depth.py; grep -n "^def test.*docs_round\|^def _docs_run\|^def test_a_light_run.*docs" tests/test_factory_depth.py | head
Exit: 0
Output:
            if role == "code" and kept:
                _review(root, n, role, "VERDICT: CHANGES", *kept)
            else:
                _review(root, n, role, "VERDICT: PASS")
        if kept:
            _verified(root, n, kept=[f"code: {c}" for c in kept])


    def _docs_run(
        tmp_path: Path, capsys, last: list[str], rounds: int = 2, config: str = DOCS_LISTED
    759:def _docs_run(
    815:def test_a_full_run_s_last_round_never_gets_a_docs_round(tmp_path, capsys) -> None:
    824:def test_no_docs_round_when_light_rounds_equal_full_rounds(tmp_path, capsys) -> None:
    832:def test_the_docs_round_is_reviewed_by_the_docs_reviewer_alone(tmp_path, capsys) -> None:
    846:def test_the_docs_round_s_own_kept_change_exhausts(tmp_path, capsys) -> None:
    857:def test_a_docs_round_that_strays_from_the_docs_turns_the_run_full(tmp_path, capsys, snap):
    867:def test_the_docs_round_is_gated(tmp_path, capsys) -> None:
    883:def test_the_docs_round_raises_the_limit_by_one(tmp_path, capsys) -> None:
    896:def test_a_light_run_with_its_docs_round_stays_within_max_runs(tmp_path) -> None:
    909:def test_the_docs_round_rework_prompt_names_only_doc_paths(tmp_path, capsys) -> None:

### Call 80

Command:
    sed -n 759,846p tests/test_factory_depth.py; grep -n "land-resolved" tests/*.py | head -5
Exit: 0
Output:
    def test_the_docs_round_is_reviewed_by_the_docs_reviewer_alone(tmp_path, capsys) -> None:
        """271 R6: the docs round's build, its delta all docs, is reviewed by `docs` alone, and the
        run stays light; once `docs` passes it, the run goes to the approver, not exhausted."""
        root = _docs_run(tmp_path, capsys, [README_KEPT])
        _docs_rework(root, capsys, "README.md")
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["missing"]) == ("review", 3, ["docs"]), out
        assert out["depth"] == "light" and out["handed"] == []
        _review(root, 3, "docs", "VERDICT: PASS")
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["exhausted"]) == ("approve", 3, False), out
        assert out["depth"] == "light", out["why"]


    def test_the_docs_round_s_own_kept_change_exhausts(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:286:    (folder / "runs" / "land-resolved").write_text("", encoding="utf-8")
    tests/test_land.py:521:    marker = (folder / "runs" / "land-resolved").read_text(encoding="utf-8").splitlines()
    tests/test_land.py:2717:    marker = folder / "runs" / "land-resolved"
    tests/test_land.py:2804:    (folder / "runs" / "land-resolved").write_text("land-1\nREADME.md\n", encoding="utf-8")
    tests/test_land.py:6724:    of reviewers is wanted only with `runs/land-resolved`, never for an old fix's ask file."""

### Call 81

Command:
    sed -n 265,300p tests/test_factory_depth.py
Exit: 0
Output:
        """R8: after a resolved conflict, the landing review asks for the same tier's reviewers."""
        root = _light_round(tmp_path, 2)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "reviews" / "land-1").mkdir(parents=True)
        (folder / "runs").mkdir()
        (folder / "runs" / "land-resolved").write_text("", encoding="utf-8")
        _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
        assert out["missing"] == ["code", "test", "behaviour", "docs"], out


    def test_a_builder_report_without_its_record_stops_the_run(tmp_path, capsys) -> None:
        """280: a builder report with no evidence record stops the run naming the record, whatever
        exits it types."""
        root = _change(tmp_path)
        _report(root, 1, "Built.\n\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n")
        out = _verdicts(root, capsys)
        assert out["next"] == "stop"
        assert (
            "build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it "
            "cites can be checked" in out["problems"]

### Call 82

Command:
    cat >> tests/test_factory_depth.py <<'EOF'


    def _skip_record(root: Path, n: int, text: str) -> None:
        """Round `n`'s panel record holding `text`, vouched, as `record_panel()` would write it."""
        folder = root / ".sdlc" / "work" / NAME
        path = factory.panel_path(folder, n)
        factory._vouch(root, folder, path, text)
        path.write_text(text, encoding="utf-8", newline="\n")


    def test_an_answered_round_narrows_from_the_skipped_panel(tmp_path, capsys, monkeypatch):
        """569 R9: a round only answers wrote narrows from the panel the builder laid out, so a
        reviewer round 1 skipped is never brought back by the answer's round."""
        root = _change(tmp_path, config=LISTED)
        _skip_record(root, 1, "SKIP: behaviour: only a fixture changed\n")
        _answered_round(root, capsys, monkeypatch, "src/b.py")
        out = _verdicts(root, capsys)
        assert out["depth"] == "light" and out["answered"]["narrowed"] is True, out["why"]
        assert out["round"] == 2 and "code" in out["missing"] and "test" in out["missing"]
        assert "behaviour" not in out["missing"], out["missing"]


    def test_a_docs_round_stays_the_docs_reviewer_alone(tmp_path, capsys) -> None:
        """569 R9: a light run's docs round is reviewed by `docs` alone, whatever its first report
        skipped."""
        root = _docs_run(tmp_path, capsys, [README_KEPT])
        _skip_record(root, 1, "SKIP: behaviour: only prose changed\n")
        _docs_rework(root, capsys, "README.md")
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["missing"]) == ("review", 3, ["docs"]), out
        assert out["depth"] == "light", out["why"]


    def test_a_resolved_conflict_s_landing_runs_the_panel_before_skips(tmp_path, capsys) -> None:
        """569 R9: the build rounds ran `code` alone, but after a resolved conflict the landing round
        expects the panel before the builder's skips, whose reasons never read the resolver's code."""
        root = _tests_only(tmp_path, 2)
        folder = root / ".sdlc" / "work" / NAME
        _panel_round(root, 1, SKIP_BEHAVIOUR, SKIP_TEST)
        assert _verdicts(root, capsys)["missing"] == ["code"]
        (folder / "reviews" / "land-1").mkdir(parents=True)
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "land-resolved").write_text("", encoding="utf-8")
        _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
        assert out["missing"] == ["code", "test", "behaviour"], out
    EOF
    uv run --group dev pytest -q -n 1 tests/test_factory_depth.py -k "panel or skip or floor or host_s_light or later_report or restart_reads or beyond_against or stays_the_docs or narrows_from" tests/test_run_records.py 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -20
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-133/popen-gw0/test_an_answered_round_narrows0/repo/.sdlc/work/008-reopen-drafts/build/round
    FAILED tests/test_factory_depth.py::test_an_answered_round_narrows_from_the_skipped_panel
    1 failed, 20 passed in 3.89s

### Call 83

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    s = p.read_text()
    old = """    path = factory.panel_path(folder, n)
        factory._vouch(root, folder, path, text)"""
    new = """    path = factory.panel_path(folder, n)
        path.parent.mkdir(parents=True, exist_ok=True)
        factory._vouch(root, folder, path, text)"""
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_factory_depth.py -k "stays_the_docs or narrows_from or resolved_conflict_s" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -20
Exit: 0
Output:
    3 passed in 1.45s

### Call 84

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_depth.py -k "stays_the_docs or narrows_from or resolved_conflict_s" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -20
Exit: 0
Output:
    E       AssertionError: ['code', 'test', 'behaviour', 'docs']
    E       assert 'behaviour' not in ['code', 'test', 'behaviour', 'docs']
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'CHANGES', 'c...SS', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': True, ...}], 'decision': None,
    E       assert ('review', 3,... 'behaviour']) == ('review', 3, ['docs'])
    E
    E         At index 2 diff: ['docs', 'behaviour'] != ['docs']
    E         Use -v to get more diff
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'reviews': {}, 'missing': ['code'], ...}
    E       assert ['code'] == ['code', 'test', 'behaviour']
    E
    E         Right contains 2 more items, first extra item: 'test'
    E         Use -v to get more diff
    FAILED tests/test_factory_depth.py::test_an_answered_round_narrows_from_the_skipped_panel
    FAILED tests/test_factory_depth.py::test_a_docs_round_stays_the_docs_reviewer_alone
    FAILED tests/test_factory_depth.py::test_a_resolved_conflict_s_landing_runs_the_panel_before_skips
    3 failed in 1.15s

### Call 85

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_depth.py -k "panel or skip or floor or host_s_light or later_report or restart_reads or beyond_against or stays_the_docs or narrows_from or resolved_conflict_s" tests/test_run_records.py 2>&1 | tail -1
Exit: 0
Output:
    21 passed in 3.33s

### Call 86

Command:
    grep -n '\["steps"\] ==\|"steps": \[{' tests/test_board.py | head; grep -n "s.label\|\.label" scripts/board.html | head
Exit: 75
Output:
    569-builder-lays-out-light-review: the machine's slots stayed short for 303s, so the command didn't run

### Call 87

Command:
    grep -n '\["steps"\] ==\|"steps": \[{' tests/test_board.py | head; grep -n "s.label\|\.label" scripts/board.html | head
Exit: 0
Output:
    1112:    assert running["steps"] == [{"name": "spec", "state": "current", "label": "spec"}]
    1119:    assert waits["steps"] == [{"name": "spec", "state": "paused", "label": "spec draft"}]
    8038:                           "steps": [{"name": "gate", "state": "stopped", "label": "gate"}],
    678:    // checkbox's label, so a screen reader names the box by it.
    847:// One step's cell in a round's row: its state in words, then its label.
    876:    cells.map(([key, cell]) => (live && live.name === key ? stepCell(live.state, live.label) : cell)));
    900:      return step ? stepCell("current", step.label) : cell;
    922:      build.steps.filter((s) => s.name !== "approve").map((s) => stepCell(s.state, s.label,
    938:    parts.push(h("div", { class: "now-line" }, `→ now: patching · ${c.patching.label}`));
    940:    const said = live ? `${live.state === "current" ? "" : STEP_WORDS[live.state] || ""}${live.label}` : p.step;
    1022:// A card's size (455 R15): four icons, each its figure and, spelled out, its label and title;
    1099:      col ? h("span", { class: "d-pill" }, col.label.toLowerCase()) : null].filter(Boolean),
    1140:  const pill = c.patching ? h("span", { class: "pill" }, `patching · ${c.patching.label}`)

### Call 88

Command:
    sed -n 935,985p tests/test_board.py
Exit: 0
Output:
        p = {"kind": "build", "fraction": None, "elapsed": None, "steps": []}
        both = {**p, "early": {"stuck": [stuck], "untestable": [line]}}
        got = _run_cards("[...input.slice(0, 3).map(progressNotes), card(input[3])]", [
            {**p, "early": {"stuck": [stuck], "untestable": []}},
            {**p, "early": {"stuck": [], "untestable": [line]}},
            both,
            {**CARD, "mode": "factory", "progress": {**both, "step": "approve"}},
        ])  # fmt: skip
        said = [[(n["attrs"]["class"], _text(n)) for n in notes] for notes in got[:3]]
        assert said == [
            [("state", f"stopped early: kept two rounds running: {stuck}")],
            [("state", f"stopped early: no test can show {line}")],
            [("state", "stopped early, for the approver: 2 reasons")],
        ], said
        [fold] = _nodes(got[3], "details")
        assert _text(_nodes(fold, "summary")) == "2 reasons it stopped early"
        assert [_text(li) for li in _nodes(fold, "li")] == [
            f"kept two rounds running: {stuck}", f"no test can show {line}"
        ]  # fmt: skip
        assert not [n for t in got[:3] for n in t if "flag" in n["attrs"]["class"]], "never red"

### Call 89

Command:
    grep -n "^def _run_at" -A25 tests/test_board.py | head -30
Exit: 0
Output:
    875-    since: str = "2026-11-17T10:00:00Z",
    876-    after: str | None = None,
    877-) -> Path:
    878-    """A factory run at `stage: build` whose supervisor's last reading named `step`, the record
    879-    written by `factory.py`'s own writer; `None` leaves no record."""
    880-    folder = _change(root, name, tier, "build", "Draft tags")
    881-    _write(folder / "runs" / "builder.sessions", "s-1\n")
    882-    if step is not None:
    883-        out = {"next": step, "round": rnd, "limit": 3, "reviewers": FULL}
    884-        _write(folder / factory.run_records.STEP, factory.step_text(out, since, after))
    885-    return folder
    886-
    887-
    888-def _states(card: dict) -> list[str]:
    889-    return [s["state"] for s in card["progress"]["steps"]]
    890-
    891-
    892-TRACKS = {
    893-    "build": ["current", "todo", "todo", "todo", "todo", "todo"],
    894-    "gate": ["done", "current", "todo", "todo", "todo", "todo"],

### Call 90

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    anchor = '''@needs_node
    def test_an_early_stop_is_a_state_line_never_a_flag() -> None:'''
    assert s.count(anchor) == 1
    new = '''def test_the_review_step_names_the_reviewers_the_builder_skipped(repo) -> None:
        """569 R11: a run whose builder skipped reviewers labels its review step `reviews k/n,
        builder skipped <roles>`, the reasons its title; without skips the label is today's."""
        folder = _run_at(repo, "review", rnd=1)
        step = next(s for s in _cards(repo)["016-draft-tags"]["progress"]["steps"]
                    if s["name"] == "review")  # fmt: skip
        assert step["label"] == "reviews 0/4" and "title" not in step
        skipped = [{"role": "behaviour", "why": "only README prose changed"},
                   {"role": "test", "why": "no requirement's test changed"}]  # fmt: skip
        out = {"next": "review", "round": 1, "limit": 2, "reviewers": ["code"], "depth": "light",
               "panel": {"skipped": skipped}}  # fmt: skip
        _write(folder / factory.run_records.STEP, factory.step_text(out, "2026-11-17T10:00:00Z"))
        step = next(s for s in _cards(repo)["016-draft-tags"]["progress"]["steps"]
                    if s["name"] == "review")  # fmt: skip
        assert step["label"] == "reviews 0/1, builder skipped behaviour, test"
        assert step["title"] == (
            "behaviour: only README prose changed; test: no requirement's test changed"
        )


    @needs_node
    def test_an_early_stop_is_a_state_line_never_a_flag() -> None:'''
    s = s.replace(anchor, new)
    old = '''        text = factory.step_text(out, "2026-11-17T10:00:00Z", "rework")
            assert sdlc.run_records.read_step(text)["role"] == out.get("role")'''
    new2 = '''        text = factory.step_text(out, "2026-11-17T10:00:00Z", "rework")
            skipped = (out.get("panel") or {}).get("skipped") or []
            assert sdlc.run_records.read_step(text)["skipped"] == skipped, "569 R10"
            assert sdlc.run_records.read_step(text)["role"] == out.get("role")'''
    assert s.count(old) == 1
    s = s.replace(old, new2)
    old = '''        {"next": "decide", "round": None, "limit": 2, "reviewers": ["code"], "depth": "light"},'''
    new3 = '''        {"next": "decide", "round": None, "limit": 2, "reviewers": ["code"], "depth": "light"},
            {"next": "review", "round": 1, "limit": 2, "reviewers": ["code"], "depth": "light",
             "panel": {"skipped": [{"role": "behaviour", "why": "only prose: no command changed"}]}},'''
    assert s.count(old) == 1
    s = s.replace(old, new3)
    p.write_text(s)
    EOF
    grep -n "^def test_a_mend_step_reads_with_its_deadline" tests/test_board.py
Exit: 0
Output:
    1252:def test_a_mend_step_reads_with_its_deadline(tmp_path) -> None:

### Call 91

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_board.py")
    s = p.read_text()
    anchor = '''@pytest.mark.portable
    def test_a_mend_step_reads_with_its_deadline(tmp_path) -> None:'''
    assert s.count(anchor) == 1
    new = '''@pytest.mark.portable
    def test_a_mend_keeps_the_skipped_reviewers_of_the_last_reading(tmp_path) -> None:
        """569 R10: `_record_mend()` writes the step as a mend keeping the last reading's `SKIPPED:`
        lines, so the board still names the builder's skips while a reviewer is mended."""
        path = tmp_path / factory.run_records.STEP
        skipped = [{"role": "behaviour", "why": "only README prose changed"}]
        out = {"next": "stop", "round": 1, "limit": 2, "reviewers": ["code"], "depth": "light",
               "panel": {"skipped": skipped}}  # fmt: skip
        _write(path, factory.step_text(out, "2026-11-22T14:02:00Z"))
        factory._record_mend(tmp_path, 1, "code")
        rec = sdlc.run_records.read_step(path.read_text(encoding="utf-8"))
        assert (rec["step"], rec["role"], rec["skipped"]) == ("mend", "code", skipped)


    ''' + anchor
    s = s.replace(anchor, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_board.py -k "pinned_copy or keeps_the_skipped or builder_skipped" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -20
Exit: 0
Output:
    7 passed in 1.39s

### Call 92

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py::test_a_mend_keeps_the_skipped_reviewers_of_the_last_reading tests/test_board.py::test_the_review_step_names_the_reviewers_the_builder_skipped 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -20
Exit: 0
Output:
    E       AssertionError: assert ('mend', 'code', []) == ('mend', 'cod...se changed'}])
    E
    E         At index 2 diff: [] != [{'role': 'behaviour', 'why': 'only README prose changed'}]
    E         Use -v to get more diff
    E       AssertionError: assert 'reviews 0/1' == 'reviews 0/1,...haviour, test'
    E
    E         - reviews 0/1, builder skipped behaviour, test
    E         + reviews 0/1
    FAILED tests/test_board.py::test_a_mend_keeps_the_skipped_reviewers_of_the_last_reading
    FAILED tests/test_board.py::test_the_review_step_names_the_reviewers_the_builder_skipped
    2 failed in 1.42s

### Call 93

Command:
    uv run --group dev pytest -q -n 1 tests/test_board.py -k "pinned_copy or keeps_the_skipped or builder_skipped" 2>&1 | tail -1
Exit: 0
Output:
    7 passed in 0.73s

### Call 94

Command:
    grep -n "Impact: none proposed\|\[\"clear\"\]" tests/test_land.py | head -12
Exit: 0
Output:
    493:    assert batch["clear"] is True, batch
    660:    assert batch["clear"] is False and "proposes no `- IMPACT:`" in batch["batch"][0]["signals"][0]
    792:    assert batch["clear"] is False
    958:    assert batch["clear"] is False
    999:    assert batch["clear"] is False, batch
    1105:    assert batch["clear"] is False, batch
    1544:    assert batch["clear"] is False
    1682:        "  Impact: none proposed\n"
    1708:        "  Impact: none proposed"
    1736:        "  Impact: none proposed\n"
    1752:        "  Impact: none proposed"
    1830:    assert batch["clear"] is False

### Call 95

Command:
    sed -n 455,500p tests/test_land.py; grep -n "^def _land_check\|^def _ready\b\|^def _ready(\|^def _approved" -A20 tests/test_land.py | head -60
Exit: 0
Output:
    447-    root: Path, slug: str, first_line: str, impact: str = "minor", reviewed: bool = True
    448-) -> Path:
    449-    """A change made by `sdlc.py new`, built (its README's first line), at `stage: test` with the
    450-    approver's READY and its proposed impact, as a factory run leaves one: with `reviewed`, one
    451-    build round, snapshotted, that every reviewer at the full depth passed."""
    452-    code, _, said = factory._sdlc(["new", slug, "--tier", "1", "--worktree"], root)
    453-    assert code == 0, said
    454-    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    455-    folder = tree / ".sdlc" / "work" / tree.name
    456-    intent = intents.write(folder / "intent.md")
    457-    intent.write_text(
    458-        intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test"), encoding="utf-8"
    459-    )
    460-    (folder / "decision.md").write_text(
    461-        f"DECISION: READY\n\nIt does what it says.\n\n- IMPACT: {impact} — a test change\n",
    462-        encoding="utf-8",
    463-    )
    464-    (tree / "README.md").write_text(f"{first_line}\ntwo\nthree\n", encoding="utf-8")
    465-    if reviewed:
    466-        (folder / "build").mkdir()

### Call 96

Command:
    grep -n "^def _repo" -A30 tests/test_land.py | head -40; grep -n "^REVIEWED" -A3 tests/test_land.py
Exit: 0
Output:
    450-    approver's READY and its proposed impact, as a factory run leaves one: with `reviewed`, one
    451-    build round, snapshotted, that every reviewer at the full depth passed."""
    452-    code, _, said = factory._sdlc(["new", slug, "--tier", "1", "--worktree"], root)
    453-    assert code == 0, said
    454-    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    455-    folder = tree / ".sdlc" / "work" / tree.name
    456-    intent = intents.write(folder / "intent.md")
    457-    intent.write_text(
    458-        intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test"), encoding="utf-8"
    459-    )
    460-    (folder / "decision.md").write_text(
    461-        f"DECISION: READY\n\nIt does what it says.\n\n- IMPACT: {impact} — a test change\n",
    462-        encoding="utf-8",
    463-    )
    464-    (tree / "README.md").write_text(f"{first_line}\ntwo\nthree\n", encoding="utf-8")
    465-    if reviewed:
    44:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    45-
    46-
    47-@pytest.fixture(autouse=True)

### Call 97

Command:
    sed -n 848,866p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def land_shown(batch: list[dict]) -> str:
        """What the batch's question calls `as shown`, each change's block of `land_blocks()` one blank
        line apart."""
        return "\n\n".join(land_blocks(batch))


    def land_blocks(batch: list[dict]) -> list[str]:
        """Each change's block of what the batch's question calls `as shown`, for the dialog to show
        beside its yes: each change by its name and intent's title, its approver's impact (or none
        proposed) right under it (275 R1), then each part `land_parts()` gives it, only those it
        has: its checks (one that sets its own limit saying it, 529 R16, each passed one saying so,
        and a check's `warning` on the line after its command, 511 R7), its person's steps, its cases
        and their cap, the host's probe's signal (`Host's probe:`, 365 R9), its deploy and the base's
        cleanup (448 R12, 452 R8), each close key its own config sets (`What a close runs, as it
        sets it:`, 452 R6), each undone note with its disposition,
        each assumed decision with what the build assumed and the approver's reason
        (`_assumed_shown()`), each default the approver settled with its reason, its `How to
        recover:` lines, the agents' nits to file, by their `shown` line, the approver's notes
        `Shown at landing:`, the agents' unread findings `Findings to read:` (479 R6) and the `Looks

### Call 98

Command:
    sed -n 1660,1700p tests/test_land.py
Exit: 0
Output:
            "007-a\n"
            "  Impact: none proposed\n"
            "  Skills' cases (at most $5): ship-basic, ship-risky\n"
            "  - failed: ship-basic (asks-the-question), trace in .sdlc/reports/cases-1/traces\n"
            "  - hit the environment: ship-risky"
        )
        skipped = {**cases, "failed": [], "environment": [], "skipped": "declined", "run": None}
        assert factory.landing.land_shown([_entry("007-a", cases=skipped)]).endswith(
            "\n  - skipped: declined"
        )


    def test_land_shown_names_each_changes_impact() -> None:
        """275 R1: each change's impact, right under its title: the approver's part, or none proposed,
        so the yes approves an impact the dialog shows."""
        title = {"title": "Drafts are paged", "problem": "p", "outcome": "o"}
        check = {"name": "It runs", "command": "true"}
        shown = factory.landing.land_shown(
            [_entry("007-a", intent=title, impact="breaking", checks=[check]), _entry("008-b")]
        )

### Call 99

Command:
    grep -n "^def _entry" -A12 tests/test_land.py; grep -n '"shown"\|"preview"' plugins/factory/scripts/landing.py | sed -n 1,20p | grep -n "out\[" 
Exit: 0
Output:
    1401:def _entry(name: str, **parts) -> dict:
    1402-    empty = {"checks": [], "cases": {}, "undone": [], "assumed": [], "recover": [], "nits": []}
    1403-    return {"change": name, **empty, **parts}
    1404-
    1405-
    1406-def test_the_landing_question_names_only_what_the_batch_holds() -> None:
    1407-    """103 R3: the script words the question, a clause for each thing some change holds."""
    1408-    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main")
    1409-    assert plain == (
    1410-        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
    1411-        "shown, or the one you give, "
    1412-        "committed, stacked in this order on main, gated once at the tip (a change alone on the "
    1413-        "base reusing its round gate where that passed on the tree that lands, running only "

### Call 100

Command:
    cat >> tests/test_land.py <<'EOF'


    # ---------------------------------------------------------------- the builder's panel (569)


    def test_the_shown_text_names_the_reviewers_the_builder_skipped() -> None:
        """569 R12: a change whose build rounds ran a skipped panel has one `Review:` line under its
        impact, each skip with its reason; a change without skips has none."""
        skipped = [{"role": "behaviour", "why": "only README prose changed"},
                   {"role": "test", "why": "no requirement's test changed"}]  # fmt: skip
        assert factory.landing.land_shown([_entry("007-a", skipped=skipped), _entry("008-b")]) == (
            "007-a\n"
            "  Impact: none proposed\n"
            "  Review: the builder skipped behaviour (only README prose changed), test (no "
            "requirement's test changed)\n\n"
            "008-b\n"
            "  Impact: none proposed"
        )


    def _light_ready(root: Path, slug: str, skip: bool) -> Path:
        """A ready Tier 1 change at the light depth (the base lists `src/secret/`), its one build
        round reviewed by `code` and `docs`, and by `behaviour` too unless its builder's first
        report skipped it, its panel record vouched."""
        tree = _ready(root, slug, f"{slug}'s one", reviewed=False)
        folder = tree / ".sdlc" / "work" / tree.name
        (folder / "build").mkdir()
        line = "- SKIP REVIEW: behaviour: only README prose changed\n" if skip else ""
        (folder / "build" / "round-1.md").write_text(f"Built.\n{line}", encoding="utf-8")
        factory.record_panel(tree, folder, folder / "build" / "round-1.md")
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(folder, 1).write_text(
            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
        )
        (folder / "reviews" / "round-1").mkdir(parents=True)
        for role in ("code", "docs", *(() if skip else ("behaviour",))):
            reply = folder / "reviews" / "round-1" / f"{role}.md"
            reply.write_text(_verdict(role), encoding="utf-8")
            _recorded(reply)
        return tree


    @needs_uv
    def test_a_skipped_panel_is_shown_at_the_landing_and_never_a_signal(tmp_path, capsys) -> None:
        """569 R12: `land-check` shows the skip under the change and names no new risk signal: a
        change whose builder skipped `behaviour` is `clear` exactly as the same change reviewed by
        the whole light panel is."""
        clears = {}
        for skip in (False, True):
            root = _repo(tmp_path / f"skip-{skip}")
            (root / ".sdlc").mkdir()
            (root / ".sdlc" / "config.toml").write_text(
                '[review]\nsensitive = ["src/secret/"]\n', encoding="utf-8"
            )
            _git(root, "add", "-A")
            _git(root, "commit", "-q", "-m", "sensitive")
            tree = _light_ready(root, "first", skip)
            code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
            assert code == 0, batch
            [entry] = batch["batch"]
            clears[skip] = (batch["clear"], entry["signals"])
            said = "  Review: the builder skipped behaviour (only README prose changed)"
            assert (said in factory.landing.land_shown(batch["batch"])) is skip, tree.name
        assert clears[True] == clears[False], clears
    EOF
    uv run --group dev pytest -q -n 1 tests/test_land.py -k "builder_skipped or never_a_signal" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -20
Exit: 0
Output:
    E           FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-165/popen-gw0/test_a_skipped_panel_is_shown_0/skip-False/host'
    FAILED tests/test_land.py::test_a_skipped_panel_is_shown_at_the_landing_and_never_a_signal
    1 failed, 1 passed in 0.81s

### Call 101

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    old = """        root = _repo(tmp_path / f"skip-{skip}")"""
    new = """        (tmp_path / f"skip-{skip}").mkdir()
            root = _repo(tmp_path / f"skip-{skip}")"""
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_land.py -k "builder_skipped or never_a_signal" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -20
Exit: 0
Output:
    2 passed in 1.80s

### Call 102

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    old = """    assert clears[True] == clears[False], clears
    EOF"""
    s = s.replace("    assert clears[True] == clears[False], clears\n", "    assert clears[True] == clears[False], clears\n    print('CLEARS', clears)\n")
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 1 -s tests/test_land.py -k "never_a_signal" 2>&1 | grep -E "CLEARS|passed|failed" | head
Exit: 0
Output:
    1 passed in 1.55s

### Call 103

Command:
    grep -n "print('CLEARS'" tests/test_land.py; uv run --group dev pytest -q -p no:xdist -s tests/test_land.py -k "never_a_signal" 2>&1 | grep -E "CLEARS|passed|failed" | head
Exit: 0
Output:
    8407:    print('CLEARS', clears)
    CLEARS {False: (True, []), True: (True, [])}
    1 passed, 335 deselected in 1.14s

### Call 104

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py -k "builder_skipped or never_a_signal" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Output:
    E       AssertionError: assert '007-a\n  Imp...none proposed' == '007-a\n  Imp...none proposed'
    E
    E           007-a
    E             Impact: none proposed
    E         -   Review: the builder skipped behaviour (only README prose changed), test (no requirement's test changed)
    E
    E           008-b
    E             Impact: none proposed

### Call 105

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py -k "builder_skipped or never_a_signal" 2>&1 | tail -1
Exit: 0
Output:
    2 passed in 1.17s

### Call 106

Command:
    grep -n 'out\["light"\] = {\*\*cfg\["light"\]\|"light": {\*\*cfg\["light"\]' plugins/factory/scripts/factory.py; awk 'NR>=2600 && NR<=2700 && /cfg[ ,]*=|cfg, _ =|_run_fields|run_digest/ {print NR": "$0}' plugins/factory/scripts/factory.py; awk 'NR>=13150 && NR<=13240 && /cfg[ ,]*=|cfg, _ =|_run_fields|run_digest/ {print NR": "$0}' plugins/factory/scripts/factory.py
Exit: 0
Output:
    2193:        "light": {**cfg["light"], "reviewers": light_reviewers(cfg, tier)},
    2674:    out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
    13325:    out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}

### Call 107

Command:
    awk 'NR>=2575 && NR<=2800 && /cfg|_run_fields|run_digest/ {print NR": "$0}' plugins/factory/scripts/factory.py | head -30; awk 'NR>=13230 && NR<=13400 && /cfg|_run_fields|run_digest/ {print NR": "$0}' plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    2636:     cfg, warnings = load_config(root)
    2638:     out.update(head=_git(root, "rev-parse", "--short", "HEAD"), **cfg, max_runs=max_runs(cfg))
    2674:     out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
    2677:     out["parked"] = parking.park_now(root, folder, cfg, _clock()) if purpose == "build" else None
    2711:     out["models_at"], out["efforts_at"] = run_models(root, folder, cfg, tier, chosen)
    2717:         offered = not chosen and not is_fable(model_for("builder", cfg, tier, "full"))
    2749:             run = run_digest(
    2750:                 _run_fields(root, tier, folder, fable), check, _sensitive(root, base),
    2771:                 models, efforts = run_models(root, folder, cfg, tier, True)
    13258:     cfg, warnings = load_config(main)
    13264:     out.update(**cfg, max_runs=max_runs(cfg), base=_base(main), warnings=warnings)
    13325:     out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
    13326:     out["models_at"], out["efforts_at"] = run_models(main, folder, cfg, tier, fable)
    13342:         run = run_digest(_run_fields(main, tier, folder, fable), check, sensitive,

### Call 108

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text(encoding="utf-8")
    a = '        "light": {**cfg["light"], "reviewers": light_reviewers(cfg, tier)},'
    assert s.count(a) == 1
    s = s.replace(a, '        "light": light_fields(cfg, tier),')
    b = '    out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}'
    assert s.count(b) == 2
    s = s.replace(b, '    out["light"] = light_fields(cfg, tier)')
    c = '''    base = _base(root)
        text = (_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") if base else None) or ""
        cfg, _ = load_config(root, text=text)
        first = next_first(folder)'''
    assert s.count(c) == 1
    s = s.replace(c, '''    cfg = base_config(root)
        first = next_first(folder)''')
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    grep -n "# The light depth's reviewers for this change's tier" plugins/factory/scripts/factory.py
Exit: 0
Output:
    2671:    # The light depth's reviewers for this change's tier, as `depth()` will expect them.

### Call 109

Command:
    sed -n '/^PROMPT_PARTS: dict/,/^}/p' plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
        name: {key: frozenset(names.split()) for key, names in parts.items()}
        for name, parts in {
            "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
                       "direction": "ids words",
                       "weigh": "ids", "weigh-no-confirm": "ids why", "weigh-bare": "ids",
                       "versions": "versions"},
            "spec": {"draft": "", "upgraded": "round decision question answer before",
                     "revise": "words", "recheck": "", "autopilot": "policy", "seed": "",
                     "nits": "nits", "notes": "path"},
            "build": {"first": "", "restart": "before rel archive round", "restart-words": "words",
                      "upgraded": "decision answer round rel", "autopilot": "policy"},
            "fix": {"main": "round rel"},
            "review": {"main": "round", "upgraded": "decision", "reworked": "reworked kept settled",
                       "directed": "directions",
                       "raise-again": "", "handed": "handed", "earlier": "before nits",
                       "answered": "round before answers delta settled",
                       "versions": "mismatches"},
            "arbitrate": {"main": "round", "counts": "untouched repeats settled",
                          "directed": "directions"},

### Call 110

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text(encoding="utf-8")
    a = '''                  "upgraded": "decision answer round rel", "autopilot": "policy"},
            "fix": {"main": "round rel"},'''
    assert s.count(a) == 1
    s = s.replace(a, '''                  "upgraded": "decision answer round rel", "autopilot": "policy",
                      "skip": "skippable"},
            "fix": {"main": "round rel"},''')
    old1 = '''        if restart["words"]:
                words = read_restart_words(folder, restart["words"])
                prompt += "\\n\\n" + prompt_part("build", "restart-words", words=words)
            return prompt, folder / "build" / f"round-{rnd}.md", False'''
    assert s.count(old1) == 1, s.count(old1)
    s = s.replace(old1, '''        if restart["words"]:
                words = read_restart_words(folder, restart["words"])
                prompt += "\\n\\n" + prompt_part("build", "restart-words", words=words)
            return prompt + skip_part(root, folder), folder / "build" / f"round-{rnd}.md", False''')
    old2 = '''            round=rnd, rel=rel,
            )  # fmt: skip
            return prompt, folder / "build" / f"round-{rnd}.md", False
        if task == "build":
            return head + prompt_part("build", "first"), folder / "build" / "round-1.md", False'''
    assert s.count(old2) == 1
    s = s.replace(old2, '''            round=rnd, rel=rel,
            )  # fmt: skip
            return prompt + skip_part(root, folder), folder / "build" / f"round-{rnd}.md", False
        if task == "build":
            prompt = head + prompt_part("build", "first") + skip_part(root, folder)
            return prompt, folder / "build" / "round-1.md", False''')
    anchor = "def prompt_part(name: str, key: str, /, **values: object) -> str:"
    assert s.count(anchor) == 1
    s = s.replace(anchor, '''def skip_part(root: Path, folder: Path) -> str:
        """The build prompt's `skip` part for a run's first report (569 R14): the reviewers its builder
        may leave out of the light panel and the line's shape, from the base branch's config, only
        where the base branch lists sensitive paths, without which every run is full, and anything
        is skippable; else nothing."""
        base = _base(root)
        skippable = skippable_reviewers(base_config(root), change_tier(folder))
        if not skippable or not (base and _sensitive(root, base)):
            return ""
        return "\\n\\n" + prompt_part("build", "skip", skippable=_listed(skippable))


    ''' + anchor)
    p.write_text(s, encoding="utf-8", newline="\n")
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 111

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_depth.py tests/test_short_questions.py tests/test_prompts.py tests/test_prompt_paths.py tests/test_factory_seed.py 2>&1 | grep -E "^FAILED|passed|failed" | head -30
Exit: 0
Output:
    FAILED tests/test_factory_depth.py::test_a_host_s_own_depth_and_models_are_kept
    FAILED tests/test_factory_depth.py::test_the_build_question_names_the_base_branch_s_gate_and_light_depth
    FAILED tests/test_factory_depth.py::test_the_build_question_carries_on_an_upgraded_run
    FAILED tests/test_factory_depth.py::test_start_build_previews_the_run - Asser...
    FAILED tests/test_factory_depth.py::test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build-autopilot]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build-restart]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build-restart-reconsider]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build-restart-reconsider-words]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build-restart-words]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build-upgraded]
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - StopIteration
    FAILED tests/test_prompts.py::test_a_crlf_prompt_file_gives_the_same_prompt
    FAILED tests/test_prompts.py::test_prompts_are_read_from_the_plugin_alone - S...
    FAILED tests/test_prompts.py::test_every_builder_prompt_names_the_approved_versions
    FAILED tests/test_prompts.py::test_a_ledger_with_no_version_sends_todays_prompt
    17 failed, 374 passed in 126.55s (0:02:06)

### Call 112

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build]" tests/test_prompts.py::test_a_crlf_prompt_file_gives_the_same_prompt 2>&1 | grep -E "^E  " | head -20; sed -n 1,60p tests/test_prompts.py | head -70
Exit: 0
Output:
        spec.loader.exec_module(mod)
        return mod


    factory = _load("factory_prompts_under_test", SCRIPT)

    INTENT = """\
    ---
    id: 008
    slug: reopen-drafts
    tier: 2
    stage: build
    idea: 2026-11-01-3
    fixes: [2026-11-02-1]
    ---

    # 008 — Reopen saved drafts
    """

    UPGRADE = {

### Call 113

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build]" 2>&1 | grep -B30 "StopIteration" | grep -E "^tests|^plugins|\.py:[0-9]+" | head; grep -n "_base\b\|monkeypatch.setattr(factory, \"_base\"\|_sensitive\|_git\"" tests/test_prompts.py | head
Exit: 0
Output:
    tests/test_prompts.py:143: in task
    plugins/factory/scripts/factory.py:10135: in _task
    plugins/factory/scripts/factory.py:10221: in _task_prompt
    plugins/factory/scripts/factory.py:8764: in skip_part
    plugins/factory/scripts/factory.py:1490: in base_config
    tests/test_prompts.py:126: StopIteration
    99:        mp.setattr(factory, "_base", lambda root: "main")
    103:        mp.setattr(factory, "_git", self._git)
    236:def _approve_checks_base(c: Case, code: int = 0, warnings: tuple[str, ...] = (MERGE_BASE_WARNING,),
    546:    "approve-checks-base": _approve_checks_base,
    988:    warned = told("warned", _approve_checks_base)
    994:        assert told(name, _approve_checks_base, **over) == plain, name

### Call 114

Command:
    sed -n 90,135p tests/test_prompts.py
Exit: 0
Output:
            mp.setattr(factory, "offered_nits", lambda *a: (self.offered, None), raising=False)
            mp.setattr(factory, "autopilot_running", lambda root: False)

        def _git(self, root: Path, *args: str) -> str:
            if args[0] == "merge-base":
                return "f0f0f0f"
            if args[0] == "worktree":
                return ""  # 371: `main_checkout()` for the spec's offer, the root itself.
            if args[0] == "show":
                pre, _, path = args[1].partition(":")
                name = next(n for n, sha in SHAS.items() if sha == pre)
                tier = "1" if name.startswith("009") else "2"
                title = {"007-keep-tabs": "Keep tabs", NAME: "Reopen saved drafts"}.get(name, "Trim")
                return TRAIN_INTENT.format(n=name[:3], tier=tier, title=title)
            raise AssertionError(args)

        def _train_names(self, root: Path, folder: Path):
            changes = {n: {"pre": sha} for n, sha in SHAS.items()}
            changes["010-gone"] = {"pre": "1010101", "ejected": True}
            return {"order": [*SHAS, "010-gone"], "changes": changes}, changes[folder.name]

### Call 115

Command:
    grep -n '"build"\|"build-upgraded"\|def _build\b\|def _build(\|def _build_upgraded\|def task' tests/test_prompts.py | head; grep -n "def _sensitive" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    142:    def task(self, state: dict, task: str, role: str, decided: str | None = None, **kw) -> str:
    156:        "next": "build", "round": 1, "missing": [], "rounds": [], "reworked": None,
    184:    return c.task(_state(round=3, restart=restart), "build", "builder")
    501:    "build": lambda c: c.task(_state(), "build", "builder"),
    506:    "build-upgraded": lambda c: c.task(_state(round=2, upgraded=UPGRADE), "build", "builder"),
    601:    "build-autopilot": lambda c: _autopilot(c, "build", _state(), "builder"),
    775:        ("build", "## upgraded\n", "## upgrade\n", "part upgrade"),
    776:        ("build", "## first\n", "## first\n\nx\n\n## extra\n", "part extra"),
    777:        ("build", "build round ${round} to the spec", "build round ${rounds} to", "${rounds}"),
    779:        ("build", "Build it: plan.md", "Build it: $5 plan.md", "$"),
    1658:def _sensitive(root: Path, base: str) -> list[str]:
    1659-    return _review_list(root, base, "sensitive")
    1660-
    1661-
    1662-def _irreversible(root: Path, base: str) -> list[str]:
    1663-    return _review_list(root, base, "irreversible")
    1664-
    1665-
    1666-def _base_command(root: Path, base: str, key: str) -> str | None:

### Call 116

Command:
    grep -n "^def _build_plain\|^def _build_autopilot" -A12 tests/test_prompts.py | head -30; sed -n 136,160p tests/test_prompts.py; grep -n "def test_every_prompt_part_is_rendered" -A25 tests/test_prompts.py | head -30
Exit: 0
Output:
    716-
    717-    def spy(name: str, key: str, /, **values) -> str:
    718-        seen.add((name, key))
    719-        return real(name, key, **values)
    720-
    721-    monkeypatch.setattr(factory, "prompt_part", spy)
    722-    for name in CASES:
    723-        _render(name, tmp_path, monkeypatch)
    724-    declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
    725-    assert declared - seen == set()
    726-    stems = sorted([*factory.PROMPT_PARTS, *factory.SESSION_PROMPTS])
    727-    assert sorted(p.stem for p in PROMPTS.glob("*.md")) == stems
    728-    assert "orienting" in factory.SESSION_PROMPTS
    729-    assert not set(factory.SESSION_PROMPTS) & set(factory.PROMPT_PARTS)
    730-    for name in factory.PROMPT_PARTS:
    731-        assert not isinstance(factory._prompt_file(name), str), name
    732-
    733-
    734-def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:
    735-    """A copy of the prompts folder with `old` in `name`'s file replaced by `new`, read in place

### Call 117

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    s = p.read_text()
    a = '''        mp.setattr(factory, "autopilot_running", lambda root: False)
    '''
    assert s.count(a) == 1
    s = s.replace(a, a + '''        # 569 R14: no sensitive list, so no build prompt offers its light panel's skips.
            mp.setattr(factory, "_sensitive", lambda root, base: [])
    ''', 1)
    b = '''    "build-upgraded": lambda c: c.task(_state(round=2, upgraded=UPGRADE), "build", "builder"),'''
    assert s.count(b) == 1
    s = s.replace(b, b + '''
        "build-skip": _build_skip,''')
    anchor = "def _state(**over) -> dict:"
    s = s.replace(anchor, '''def _build_skip(c: Case) -> str:
        """569 R14: a run's first build where the base branch lists sensitive paths and the default
        light panel has reviewers to skip: the prompt ends with the `skip` part naming them."""
        c.mp.setattr(factory, "_sensitive", lambda root, base: ["src/secret/"])
        light = {"reviewers": ["code"], "rounds": 2, "chosen": False}
        cfg = {"reviewers": ["code", "security", "test", "behaviour"], "light": light}
        c.mp.setattr(factory, "base_config", lambda root: cfg, raising=False)
        return c.task(_state(), "build", "builder")


    ''' + anchor, 1)
    p.write_text(s)
    EOF
    grep -n "class Case\|^class " tests/test_prompts.py | head -3
Exit: 0
Output:
    86:class Case:

### Call 118

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:xdist "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[build-skip]" 2>&1 | tail -1; ls tests/prompts | grep build-skip; cat tests/prompts/build-skip*
Exit: 0
Output:
    1 failed in 0.26s
    build-skip.txt
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Build it: plan.md first (Tier 2), then the code, test first.

    This is the run's first report, so it may lay out the light review: while the diff touches no sensitive path, any of test and behaviour whose review it doesn't need can be left out, one line each, `- SKIP REVIEW: <reviewer>: <why>`, the why

    A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.

### Call 119

Command:
    uv run --group dev pytest -q -n 1 tests/test_prompts.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -10
Exit: 0
Output:
    107 passed in 1.09s

### Call 120

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py -k "host_s_own_depth or names_the_base_branch_s_gate or carries_on_an_upgraded or previews_the_run or omits_the_docs_round" 2>&1 | grep -E "^E   |^FAILED" | head -40
Exit: 0
Output:
    E         ...Full output truncated (2 lines hidden), use '-vv' to show
    E       AssertionError: assert 'Write this s... stage: test?' == 'Write this s... stage: test?'
    E
    E         Skipping 273 identical leading characters in diff, use -v to show
    E         - 2 rounds, plus one docs-only round when the last keeps only doc changes, when the diff touches no sensitive path), an arbiter weighs each round's findings, the approver decides, its acceptance checks run before stage: test when
    E         ?           ^^^^^^^^
    E         + 2 rounds, less any of test and behaviour its builder's first report skips with a reason, plus one docs-only round when the last keeps only ...
    E
    E         ...Full output truncated (2 lines hidden), use '-vv' to show
    E       AssertionError: assert 'Rounds: full...29 agent runs' == 'Rounds: full...29 agent runs'
    E
    E         Skipping 84 identical leading characters in diff, use -v to show
    E         -  behaviour), plus one docs-only round; at most 29 agent runs
    E         +  behaviour, less any of behaviour its builder skips), plus one docs-only round; at most 29 agent runs
    E       assert '(or code and behaviour in up to 2 rounds when the diff touches no' in "Run the factory on 008-reopen-drafts: the builder plans and builds it, the base branch's gate ./check.sh runs on each...en every command is on the read-o
    FAILED tests/test_factory_depth.py::test_a_host_s_own_depth_and_models_are_kept
    FAILED tests/test_factory_depth.py::test_the_build_question_names_the_base_branch_s_gate_and_light_depth
    FAILED tests/test_factory_depth.py::test_the_build_question_carries_on_an_upgraded_run
    FAILED tests/test_factory_depth.py::test_start_build_previews_the_run - Asser...
    FAILED tests/test_factory_depth.py::test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full

### Call 121

Command:
    grep -n "behaviour), plus one docs-only round; at most 29\|(or code and behaviour in up to 2 rounds when the diff touches no" tests/test_factory_depth.py
Exit: 0
Output:
    540:        "(code and behaviour), plus one docs-only round; at most 29 agent runs"
    935:    assert "(or code and behaviour in up to 2 rounds when the diff touches no" in out["details"]

### Call 122

Command:
    sed -n 925,940p tests/test_factory_depth.py; sed -n 530,545p tests/test_factory_depth.py
Exit: 0
Output:
        # With no sensitive list, at the defaults' `[light] rounds` below `rounds`: only that rule
        # keeps the docs round out of both.
        out = _preview(_change(tmp_path / "unlisted", 1, "plan"), capsys)
        assert factory._docs_round_can(out), "a light run could take its docs round here"

    def test_start_build_previews_the_run(tmp_path, capsys) -> None:
        """210 R6: the run the yes approves, from the same `start` output and base-branch check as
        the question: the gate, every role's model at each depth, each depth's rounds, `max_runs`."""
        config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
        out = _preview(_change(tmp_path, 1, "plan", config=config), capsys)
        lines = out["preview"].splitlines()
        assert lines[0] == "Gate: ./check.sh, on each build before any reviewer (up to 2 fixes a round)"
        assert lines[1] == (
            "Rounds: full, up to 3 (code, security, test and behaviour); light, up to 2 "
            "(code and behaviour), plus one docs-only round; at most 29 agent runs"
        )
        for at, level in ((2, "full"), (3, "light")):
            assert lines[at] == _models_line(level, out)
        assert set(out["models_at"]["full"]) == set(factory.ROLES)
        assert len(lines) == 4

### Call 123

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    s = p.read_text()
    reps = [
     ('''        "(code and behaviour), plus one docs-only round; at most 29 agent runs"''',
      '''        "(code and behaviour, less any of behaviour its builder skips), plus one docs-only "
            "round; at most 29 agent runs"'''),
     ('''    assert "(or code and behaviour in up to 2 rounds when the diff touches no" in out["details"]''',
      '''    assert (
            "(or code and behaviour in up to 2 rounds, less any of behaviour its builder's first "
            "report skips with a reason when the diff touches no" in out["details"]
        )'''),
     ('''        "security, test and behaviour review it in up to 3 rounds (or code and behaviour in up "
            "to 2 rounds, plus one docs-only round when the last keeps only doc changes, when the "
            "diff touches no sensitive path), " + TAIL''',
      '''        "security, test and behaviour review it in up to 3 rounds (or code and behaviour in up "
            "to 2 rounds, less any of behaviour its builder's first report skips with a reason, plus "
            "one docs-only round when the last keeps only doc changes, when the diff touches no "
            "sensitive path), " + TAIL'''),
     ('''        "test and behaviour review it in up to 3 more rounds (or code, test and behaviour in up "
            "to 2 rounds, plus one docs-only round when the last keeps only doc changes, when the "
            "diff touches no sensitive path), an arbiter weighs each round's "''',
      '''        "test and behaviour review it in up to 3 more rounds (or code, test and behaviour in up "
            "to 2 rounds, less any of test and behaviour its builder's first report skips with a "
            "reason, plus one docs-only round when the last keeps only doc changes, when the "
            "diff touches no sensitive path), an arbiter weighs each round's "'''),
     ('''        assert out["light"] == {"reviewers": ["code"], "rounds": 1, "chosen": True}, tier''',
      '''        assert out["light"] == {
                "reviewers": ["code"], "rounds": 1, "chosen": True, "skippable": []
            }, tier  # fmt: skip'''),
    ]
    for a, b in reps:
        assert s.count(a) == 1, a
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py -k "host_s_own_depth or names_the_base_branch_s_gate or carries_on_an_upgraded or previews_the_run or omits_the_docs_round" 2>&1 | grep -E "^E   |^FAILED|passed|failed" | head -10
Exit: 0
Output:
    5 passed, 82 deselected in 1.08s

### Call 124

Command:
    cat >> tests/test_factory_depth.py <<'EOF'


    def test_the_build_question_names_what_the_builder_may_skip(tmp_path, capsys) -> None:
        """569 R13: with a sensitive list and the default `[light]`, the light parenthesis names the
        reviewers the builder's first report may skip; with a host's own `[light] reviewers` nothing
        is skippable, and it reads as before."""
        config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
        root = _change(tmp_path / "default", 1, "plan", config=config)
        assert (
            "(or code and behaviour in up to 2 rounds, less any of behaviour its builder's first "
            "report skips with a reason, plus one docs-only round" in _question(root, capsys)
        )
        root = _change(tmp_path / "host", 1, "plan", config=config)
        _on_base(root, '[light]\nreviewers = ["code", "behaviour"]\n')
        said = _question(root, capsys)
        assert "(or code and behaviour in up to 2 rounds, plus one docs-only round" in said, said
        assert "less any of" not in said and "less any of" not in _preview(root, capsys)["preview"]


    def test_the_run_digest_holds_what_the_builder_may_skip(tmp_path) -> None:
        """569 R13: `start`'s `light` carries `skippable`, which the run's digest hashes, so a run
        approved before this change reads as changed and is asked again."""
        root = _change(tmp_path, 1, "plan", config=LISTED)
        fields = factory._run_fields(root, 1)
        assert "light" in factory.RUN_KEYS and fields["light"]["skippable"] == ["behaviour"]
        before = {**fields, "light": {k: v for k, v in fields["light"].items() if k != "skippable"}}
        assert factory.run_digest(fields, None, ["src/secret/"]) != factory.run_digest(
            before, None, ["src/secret/"]
        )


    def _first_prompt(root: Path, capsys, monkeypatch) -> str:
        """The prompt `agent --task build` sends a stand-in builder session."""
        seen: list[str] = []

        def session(argv, cwd):
            seen.append(argv[argv.index("-p") + 1])
            return 0, ["Built it.\n" + EVIDENCE], None, None, said_calls("Built it.\n" + EVIDENCE)

        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        return seen[-1]


    def test_the_first_build_prompt_names_what_may_be_skipped(tmp_path, capsys, monkeypatch):
        """569 R14: the run's first build prompt names the skippable reviewers and the line's shape
        when there are any, and says nothing about skipping when there are none: a host's own
        `[light] reviewers`, or no sensitive list."""
        root = _change(tmp_path / "default", 1, "plan", config=LISTED)
        prompt = _first_prompt(root, capsys, monkeypatch)
        assert "any of behaviour whose review" in prompt and "`- SKIP REVIEW: <reviewer>: <why>`" in prompt
        root = _change(tmp_path / "host", 1, "plan", config=LISTED)
        _on_base(root, '[light]\nreviewers = ["code", "behaviour"]\n')
        assert "SKIP REVIEW" not in _first_prompt(root, capsys, monkeypatch)
        root = _change(tmp_path / "unlisted", 1, "plan")
        assert "SKIP REVIEW" not in _first_prompt(root, capsys, monkeypatch)
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    s = p.read_text()
    s = s.replace("from factory_helpers import (\n    FULL,", "from factory_helpers import (\n    EVIDENCE,\n    FULL,", 1)
    s = s.replace("    factory,\n    sdlc,\n)", "    factory,\n    said_calls,\n    sdlc,\n)", 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py -k "may_skip or digest_holds or may_be_skipped or omits_the_docs" 2>&1 | grep -E "^E   |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    4 passed, 86 deselected in 1.23s

### Call 125

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py -k "may_skip or digest_holds or may_be_skipped" 2>&1 | grep -E "^E   |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    E       assert "(or code and behaviour in up to 2 rounds, less any of behaviour its builder's first report skips with a reason, plus one docs-only round" in "Run the factory on 008-reopen-drafts: the builder plans and builds it, the base br
    E        +  where "Run the factory on 008-reopen-drafts: the builder plans and builds it, the base branch's gate ./check.sh runs on each...en every command is on the read-only list, at most 29 agent runs, agents in auto, all left uncommitte
    E       KeyError: 'skippable'
    E       AssertionError: assert ('any of behaviour whose review' in 'Change folder: .sdlc/work/008-reopen-drafts. Worktree: <tmp>/pytes...e/worktrees/569-builder-lays-out-light-review/plugin
    FAILED tests/test_factory_depth.py::test_the_build_question_names_what_the_builder_may_skip
    FAILED tests/test_factory_depth.py::test_the_run_digest_holds_what_the_builder_may_skip
    FAILED tests/test_factory_depth.py::test_the_first_build_prompt_names_what_may_be_skipped
    3 failed, 87 deselected in 0.57s

### Call 126

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_depth.py tests/test_prompts.py tests/test_short_questions.py tests/test_factory_seed.py 2>&1 | grep -E "^FAILED|passed|failed" | head -10
Exit: 0
Output:
    392 passed in 135.65s (0:02:15)

### Call 127

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    s = p.read_text()
    old = '''        "<reviewers> review it in up to <rounds> rounds (or <light reviewers> in up to "
            "<light rounds>, plus one docs-only round when the last keeps only doc changes, when the "
            "diff touches no sensitive path), and, on a diff touching "'''
    new = '''        "<reviewers> review it in up to <rounds> rounds (or <light reviewers> in up to "
            "<light rounds>, less any of <skippable> its builder's first report skips with a reason, "
            "plus one docs-only round when the last keeps only doc changes, when the "
            "diff touches no sensitive path), and, on a diff touching "'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_skills.py -k "states_its_depths" 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 639 deselected in 1.11s

### Call 128

Command:
    grep -n "^READY\b\|^READY =" tests/test_retro.py; grep -n "^def _retro" -A6 tests/test_retro.py
Exit: 0
Output:
    936-    path.write_text(text, encoding="utf-8", newline="\n")
    937-    capsys.readouterr()
    938-    code = sdlc.retro.cmd_retro_commit(root, RETRO_DAY, path)
    939-    return code, json.loads(capsys.readouterr().out)
    --
    2535:def _retro_report_at(root: Path, day: str, report: str) -> None:
    2536-    """A `Retrospective` commit holding `report` as that day's report."""
    2537-    path = root / ".sdlc" / "retros" / f"{day}.md"
    2538-    path.parent.mkdir(parents=True, exist_ok=True)
    2539-    path.write_text(report, encoding="utf-8", newline="\n")
    2540-    _git(root, "add", "-A")
    2541-    _git(root, "commit", "-q", "-m", f"Retrospective {day}")
    --
    3646:def _retrospective(root: Path, day: str, direction: str, register: str | None = None) -> None:
    3647-    """A `Retrospective` commit holding the direction doc and, when given, the register, as
    3648-    `retro-commit` writes them."""
    3649-    (root / ".sdlc").mkdir(exist_ok=True)
    3650-    (root / ".sdlc" / "DIRECTION.md").write_text(direction, encoding="utf-8")
    3651-    if register is not None:
    3652-        (root / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)

### Call 129

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    anchor = '''def test_rework_links_are_split_by_the_reworked_change_s_approval(tmp_path: Path) -> None:'''
    assert s.count(anchor) == 1
    new = '''def test_escapes_are_split_by_the_introducing_change_s_review_panel(tmp_path: Path) -> None:
        """569 R15: the window's escape rate by the panel the introducing change ran under, from its
        own commit's records: `chosen` (a light run whose builder's skip stood), `light`, `full`,
        `by hand` (no factory run) and `unrecorded` (a factory run with no depth, or a change history
        doesn't hold), each over that class's changes, none folded into another."""
        root = _repo(tmp_path)

        def run(name: str, step: str | None, panel: str | None) -> dict[str, str]:
            folder = f".sdlc/work/{name}"
            texts = {f"{folder}/decision.md": "DECISION: READY\\n\\nThe build holds.\\n"}
            if step is not None:
                texts[f"{folder}/runs/step.md"] = step
            if panel is not None:
                texts[f"{folder}/build/round-1.panel.md"] = panel
            return texts

        def fix(bug: str, by: str) -> str:
            return f"Sdlc-Fixes: {bug} severity=high reported={bug[:10]} introduced_by={by}"

        skipped = "STEP: done\\nDEPTH: light\\nSKIPPED: behaviour: only README prose changed\\n"
        _close(root, "001-reopen-drafts", texts=run(
            "001-reopen-drafts", skipped, "SKIP: behaviour: only README prose changed\\n"))
        _close(root, "002-draft-titles", texts=run(
            "002-draft-titles", "STEP: done\\nDEPTH: light\\n", "SKIP: none\\n"))
        _close(root, "003-keep-one-draft", texts=run(
            "003-keep-one-draft", "STEP: done\\nDEPTH: full\\n", None))
        _close(root, "004-list-drafts")
        _close(root, "005-share-drafts", texts=run("005-share-drafts", None, None))
        _close(root, "006-tag-drafts", closed="2026-10-20", trailers=(
            fix("2026-10-18-1", "001"), fix("2026-10-18-2", "002"), fix("2026-10-18-3", "003"),
            fix("2026-10-18-4", "004"), fix("2026-10-18-5", "005"), fix("2026-10-18-6", "099"),
        ))  # fmt: skip
        out = _retro(root)
        window = out["bugs"]["rate"]["window"]
        assert sdlc.retro.PANELS == ("chosen", "light", "full", "by hand", "unrecorded")
        assert window["by_panel"] == {
            "chosen": {"escapes": 1, "changes": 1, "rate": 1.0},
            "light": {"escapes": 1, "changes": 1, "rate": 1.0},
            "full": {"escapes": 1, "changes": 1, "rate": 1.0},
            "by hand": {"escapes": 1, "changes": 2, "rate": 0.5},
            "unrecorded": {"escapes": 2, "changes": 1, "rate": 2.0},
        }
        assert sum(p["escapes"] for p in window["by_panel"].values()) == window["escapes"] == 6
        text = sdlc.retro._panel_text(out["bugs"])
        assert "Introduced by a change reviewed by" in text
        for name in sdlc.retro.PANELS:
            assert f"| {name} |" in text, name


    ''' + anchor
    s = s.replace(anchor, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_retro.py -k "review_panel" 2>&1 | grep -E "^E   |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    1 passed, 431 deselected in 2.40s

### Call 130

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_retro.py -k "review_panel" 2>&1 | grep -E "^E   |^FAILED|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: assert {'chosen': {'...e': 0.5}, ...} == {'chosen': {'...e': 0.5}, ...}
    E
    E         Omitting 3 identical items, use -vv to show
    E         Differing items:
    E         {'light': {'escapes': 2, 'changes': 2, 'rate': 1.0}} != {'light': {'escapes': 1, 'changes': 1, 'rate': 1.0}}
    E         {'chosen': {'escapes': 0, 'changes': 0, 'rate': None}} != {'chosen': {'escapes': 1, 'changes': 1, 'rate': 1.0}}
    E         Use -v to get more diff
    FAILED tests/test_retro.py::test_escapes_are_split_by_the_introducing_change_s_review_panel

### Call 131

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_retro.py tests/test_retro_hosts.py tests/test_metrics.py 2>&1 | grep -E "^FAILED|passed|failed" | head -10
Exit: 0
Output:
    738 passed in 218.39s (0:03:38)

### Call 132

Command:
    git grep -n "by_approval\|Introduced by a change approved by\|DEPTH: \|ROLE: \|round-<N>.answered.md\|UNTESTABLE: R<n>\|- PERSON: \[before build\]" -- README.md docs plugins/factory/README.md plugins/factory/agents guide | head -30
Exit: 0
Output:
    docs/REFERENCE.md:2264:`process.rework` splits the links by the reworked change, `by_approval` over each approval class's
    docs/REFERENCE.md:2288:`window.by_approval`, the same for who approved the introducing change's landing, from its
    docs/REFERENCE.md:2702:time it saved, and whether changes landed alone sooner. `depth`: the runs whose last `runs/step.md` says `DEPTH: full` or `light`, with
    plugins/factory/README.md:692:  round's report itself, it records `build/round-<N>.answered.md` (each answer's id and the
    plugins/factory/README.md:707:  report says a requirement can't be tested (`- UNTESTABLE: R<n>: <why>`, `untestable`; `none` or
    plugins/factory/README.md:727:  is marked `- PERSON: [before build] <step>`: `decisions` files it as a blocking line,
    plugins/factory/README.md:1169:  build/round-<N>.answered.md   ANSWERED: lines and the report's REPORT: hash, for a round only
    plugins/factory/README.md:1308:                                track, the depth it reviews at (DEPTH: full or light), and
    plugins/factory/README.md:1310:                                STEP: mend and its ROLE: while agent --task mend runs
    plugins/factory/agents/builder.md:293:service the repo can't start) gets one line, `- UNTESTABLE: R<n>: <why>`. Once its round is
    plugins/factory/agents/builder.md:310:mark it right after `- PERSON:`: `- PERSON: [before build] <what, who runs it>`. That one stops
    plugins/factory/agents/builder.md:322:`- UNTESTABLE: R<n>: <why>` line above.

### Call 133

Command:
    sed -n 2280,2296p docs/REFERENCE.md; sed -n 1300,1314p plugins/factory/README.md; sed -n 700,712p plugins/factory/README.md
Exit: 0
Output:
                                    track, the depth it reviews at (DEPTH: full or light), and
                                    - STUCK: and - UNTESTABLE: lines when the run stopped early;
                                    STEP: mend and its ROLE: while agent --task mend runs
      runs/owed.md                  what the supervisor owes the change at stage: build: NEXT: the
                                    step, ROUND:, OWED: supervisor, person or wait, BY: the command
                                    that wrote it and AT: when, from a fresh reading written by each
                                    agent, gate, check, precheck, tell, move, amend, rewrite,
      path, it changes more than `ANSWER_DELTA_PATHS` (5) paths, or no reviewer is left. A restart's
      round, a fresh build, is always reviewed in full. The run's depth and rounds never change.
    - **At the cap, step back.** When the rounds run out with changes still kept, the approver must
      ESCALATE and say, under `## Reconsider the approach`, what kept coming back.
    - **Stop early when a round can't help.** A run goes to the approver with rounds still left when
      the arbiter keeps the same change, word for word, two rounds running (`stuck`; reviewers raise
      an undone kept change again in its own words so the script can tell), or when the builder's
      report says a requirement can't be tested (`- UNTESTABLE: R<n>: <why>`, `untestable`; `none` or
      `n/a` there is no requirement), once its round is reviewed. The approver is told which, and must
      ESCALATE, naming under `## Reconsider the approach` the next step it would take: a requirement to
      rewrite, a model to try, or an approach to change. A restart or an upgrade starts the count
      afresh. A Tier 2 requirement the builder finds untestable in the round it was started for
      escalates nothing yet: it asks you first (the next bullet).

### Call 134

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 569 2>&1 | tail -30
Exit: 0
Output:
        },
        {
          "name": "The build skill quotes the question's skip clause",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | tr -d '>' | tr -s ' ' | grep -qF \"less any of <skippable> its builder's first report skips with a reason\"",
          "exit": 1,
          "passed": false,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "timed_out": false,
      "base": "2dfe62a80f3a61c7df5c7b6841ff0a79481f8abe",
      "problems": [],
      "warnings": []
    }

### Call 135

Command:
    uv run --quiet --script scripts/sdlc.py accept 569 2>&1 | grep -E '"passed"|"name"' | head -20
Exit: 0
Output:
          "name": "The builder's prompt says the skip line and its limits",
          "passed": true,
          "name": "The factory README's [light] comment names the skips",
          "passed": true,
          "name": "The factory README's round rules lay out the panel",
          "passed": true,
          "name": "The factory README lists the panel record",
          "passed": true,
          "name": "The factory README's defaults say why the builder may skip",
          "passed": true,
          "name": "The build skill quotes the question's skip clause",
          "passed": true,
      "passed": true,

### Call 136

Command:
    uv run --group dev ruff format . 2>&1 | tail -2 && uv run --group dev ruff check . 2>&1 | tail -15
Exit: 0
Output:
    3 files reformatted, 476 files left unchanged
    All checks passed!
    [This command modified 3 files you've previously read: tests/test_retro.py, tests/test_board.py, tests/test_factory_depth.py. Call Read before editing.]

### Call 137

Command:
    git grep -n "reviews k/n\|reviews <k>/<n>\|reviews <n>/\|labelled \`reviews\|light_reviewers\|\[light\] reviewers" -- README.md docs plugins/factory/README.md plugins/factory/skills | grep -v "^plugins/factory/README.md:7[89][0-9]\|^plugins/factory/README.md:139" | head -20
Exit: 0
Output:
    docs/REFERENCE.md:1541:`L<n>`, a row's cells its build, gate, `reviews <k>/<n>` (each reviewer's verdict on hover),
    plugins/factory/README.md:1691:  `[light] reviewers`, which makes nothing skippable.
    plugins/factory/skills/build/SKILL.md:204:an unset `[light] reviewers`, which leaves reviewers the builder may skip):

### Call 138

Command:
    sed -n 1536,1548p docs/REFERENCE.md
Exit: 0
Output:
    clock (`run 2h 14m`: from its first agent session to the approver's decision before its landing,
    or to now while it runs) and what its agents cost (`$4.12`, the API-equivalent figure and the
    minutes on hover), then `quiet 2d` once nothing has touched it for as long as `/sdlc:status` calls
    a change quiet (`quiet` alone if nothing ever has). A change the factory ran on (its folder holds
    `runs/`) adds its rounds as one block of rows, each build round `B<n>` and each landing round
    `L<n>`, a row's cells its build, gate, `reviews <k>/<n>` (each reviewer's verdict on hover),
    arbitrate and rework, each said `✓`, `now:` or nothing, and a `→ now: <step>` line under them.
    Each patch round adds a `P<k>` row between them, its cells build, gate, `reviews <n>` (`no
    review` for a done round with none) and its end (`done`, or `stopped` with its why on hover).
    While the newest one runs, at `test` or on a change a train put back, its step under way is read
    from its own records alone (no report: build; no gate yet: gate; a red gate: `fixing`; a green
    one: `reviews <n>`), the line reads `→ now: patching · <step>`, and one more line names what it
    builds, by id alone (`P1 builds: D6, R1, land-1 code`);

### Call 139

Command:
    awk '/^### What sdlc reads and writes of the factory/,/^## License/' plugins/factory/README.md | grep -n "step.md\|DEPTH\|retro\|pipeline" | head
Exit: 0
Output:
    35:  before its first, reads `runs/step.md` for the step it was at (`_stall_reading()`, 524).
    41:  (`run_records.train_members()`), a live one's step read from its `runs/land-step.md`
    59:  retrospective's `surface` (`COMMAND_RE`).

### Call 140

Command:
    awk '/^### What sdlc reads and writes of the factory/,/^## License/' plugins/factory/README.md | sed -n 1,34p
Exit: 0
Output:
      `[machine] slots` (never `gate_jobs`, which is no longer read: `[machine] slots` replaces it) and
      the machine slots' lock files (`_machine_at()`, `_hand_slot()`).
    - **The base branch's `factory.toml`**, for setup's drift of the keys the factory is dropping or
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
      removing one but the hand gate's own. A missing owed record at `stage: build`, a run that ended

### Call 141

Command:
    ls templates/ | grep -i note; cat templates/notes.md 2>/dev/null | head -20
Exit: 75
Output:
    569-builder-lays-out-light-review: the machine's slots stayed short for 302s, so the command didn't run

### Call 142

Command:
    ls templates/ | grep -i note; cat templates/notes.md 2>/dev/null | head -20
Exit: 0
Output:
    notes.md
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 143

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 569 2>&1 | tail -40
Exit: 0
Output:
                assert any(r.get("next") == "eject" for r in readings), "the train ejects bb"
                runs[name] = seen
    >       assert len(calls) <= TRAIN_GIT_BOUND, f"{len(calls)} git processes"
    E       AssertionError: 527 git processes
    E       assert 527 <= 515
    E        +  where 527 = len([('-C', '<tmp>/pytest-of-<user>/pytest-246/popen-gw12/test_the_s...the_step_memos_change_no_0/on/host/.claude/worktrees/001-aa', 'ls-files', '-z', '--others',

    tests/test_train.py:6328: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    FAILED tests/test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review
    FAILED tests/test_bugs.py::test_retro_counts_no_bugs_as_nothing - AssertionEr...
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[5-5-1-3-up]
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[5-5-3-1-down]
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[5-5-2-2-flat]
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[4-5-1-3-unknown]
    FAILED tests/test_bugs.py::test_the_escape_rate_moves_against_the_window_before[5-4-1-3-unknown]
    FAILED tests/test_train.py::test_the_step_memos_change_no_step - AssertionErr...
    10 failed, 9929 passed, 89 skipped in 455.68s (0:07:35)

### Call 144

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets "tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]" tests/test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review 2>&1 | grep -E "^E   " | head -30
Exit: 0
Output:
    E           AssertionError: sdlc-factory:build's SKILL.md is 31649 bytes, past its 31500
    E           assert 31649 <= 31500
    E       AssertionError: only landing.py calls these; they should move: ['unskipped']
    E       assert not ['unskipped']
    E       KeyError: 'panel'

### Call 145

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review 2>&1 | grep -B15 "KeyError" | grep -E "\.py:[0-9]+|run\[|monkeypatch" | head; grep -n "def test_a_kept_landing_names_the_patch_round_and_only" -A30 tests/test_land.py | grep -n "_rounds_at_depth\|setattr" 
Exit: 0
Output:
    (Bash completed with no output)

### Call 146

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review 2>&1 | grep -E "^(tests|plugins|scripts)/.*:[0-9]+|^E " | head -12
Exit: 0
Output:
    tests/test_land.py:6745:
    E       AttributeError: '_Names' object has no attribute 'unskipped'
    plugins/factory/scripts/landing.py:3689: AttributeError

### Call 147

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review "tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]" tests/test_factory_depth.py::test_a_resolved_conflict_s_landing_runs_the_panel_before_skips 2>&1 | grep -E "^(tests|plugins|scripts)/.*:[0-9]+|^E |passed|failed" | head -12; sed -n 6735,6750p tests/test_land.py
Exit: 0
Output:
    E         At index 0 diff: 'code' != 'behaviour'
    E         Use -v to get more diff
    tests/test_land.py:6745: AssertionError
    1 failed, 2 passed in 0.97s
        _land_round(folder, 2, (KEPT_ONE,), kept=(f"behaviour: {KEPT_ONE}",), ask="say more")
        out = L.land_verdict(tmp_path, folder, {}, 2)
        assert out["next"] == "stop" and out["problems"] == [said.format(1)], out
        fresh = tmp_path / "008-fresh"
        (fresh / "reviews" / "land-1").mkdir(parents=True)
        factory.land_ask_path(fresh, 1).parent.mkdir(parents=True)
        factory.land_ask_path(fresh, 1).write_text("say more\n", encoding="utf-8")
        assert L.land_verdict(tmp_path, fresh, {}, 1)["missing"] == ["behaviour"], "an old ask: none"
        (fresh / "runs").mkdir()
        (fresh / "runs" / "land-resolved").write_text("land-1\n", encoding="utf-8")
        assert L.land_verdict(tmp_path, fresh, {}, 1)["missing"] == ["behaviour", "code"]


    def _checked_alone(tmp_path: Path, monkeypatch) -> tuple[Path, Path]:
        """A ready change `001-kept` in a bare folder, which `land-check` reads with nothing else to
        signal: its preflight empty, its parts none, its conflicts none, its impact minor."""

### Call 148

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review "tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]" tests/test_factory_depth.py::test_a_resolved_conflict_s_landing_runs_the_panel_before_skips 2>&1 | tail -1; uv run --group dev pytest -q -p no:xdist "tests/test_bugs.py::test_retro_counts_no_bugs_as_nothing" 2>&1 | grep -E "^E  " | head -12
Exit: 0
Output:
    3 passed in 0.94s
    E       AssertionError: assert {'reported': ...ged': {}, ...} == {'reported': ...ged': {}, ...}
    E
    E         Omitting 13 identical items, use -vv to show
    E         Differing items:
    E         {'rate': {'window': {'escapes': 0, 'changes': 0, 'rate': None, 'by_way': {'factory': {'escapes': 0, 'changes': 0, 'rat...: None, 'trend': 'unknown', 'by_close': {'window': {'escapes': 0, 'changes': 0, 'rate': None}, 'previous': No
    E         Use -v to get more diff

### Call 149

Command:
    grep -n "by_approval" tests/test_bugs.py | head
Exit: 0
Output:
    827:                "by_approval": {
    1090:    new = ("by_way", "by_hand", "by_approval", "older", "unplaced")

### Call 150

Command:
    sed -n 805,845p tests/test_bugs.py; sed -n 1080,1100p tests/test_bugs.py
Exit: 0
Output:
        ],
    )
    def test_the_escape_rate_moves_against_the_window_before(
        tmp_path: Path, before: int, now: int, prev_bugs: int, now_bugs: int, trend: str
    ) -> None:
        root = _repo(tmp_path)
        _windows(root, before, now, prev_bugs, now_bugs)
        rate = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 25))["bugs"]["rate"]
        # The readings beside it, pinned on their own.
        new = ("by_way", "by_hand", "by_approval", "older", "unplaced")
        assert {k: v for k, v in rate["window"].items() if k not in new} == {
            "escapes": now_bugs, "changes": now, "rate": round(now_bugs / now, 2)}  # fmt: skip
        assert rate["previous"] == {"escapes": prev_bugs, "changes": before,
                                    "rate": round(prev_bugs / before, 2)}  # fmt: skip
        assert rate["trend"] == trend, "under five changes in either window says nothing"


    def test_a_bug_fixed_anywhere_in_history_counts_in_the_window_it_was_reported(
        tmp_path: Path,
    ) -> None:

### Call 151

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_bugs.py")
    s = p.read_text()
    a = '''                    for w in ("person", "auto", "autopilot", "shipped", "unrecorded")
                    },
                    "older": 0,'''
    assert s.count(a) == 1
    s = s.replace(a, '''                    for w in ("person", "auto", "autopilot", "shipped", "unrecorded")
                    },
                    "by_panel": {
                        w: {"escapes": 0, "changes": 0, "rate": None}
                        for w in ("chosen", "light", "full", "by hand", "unrecorded")
                    },
                    "older": 0,''')
    b = '''    new = ("by_way", "by_hand", "by_approval", "older", "unplaced")'''
    assert s.count(b) == 1
    s = s.replace(b, '''    new = ("by_way", "by_hand", "by_approval", "by_panel", "older", "unplaced")''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_bugs.py 2>&1 | tail -1
Exit: 0
Output:
    114 passed in 25.16s

### Call 152

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    old = '''        tree = _light_ready(root, "first", skip)
            code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])'''
    new = '''        tree = _light_ready(root, "first", skip)
            # The run's last reading, recorded as the loop records each (`runs/step.md`).
            _run(capsys, factory.cmd_verdicts, tree, tree.name[:3], None, True)
            step = (tree / ".sdlc" / "work" / tree.name / factory.run_records.STEP).read_text()
            assert ("SKIPPED: behaviour:" in step) is skip, step
            code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])'''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''    """A ready Tier 1 change at the light depth (the base lists `src/secret/`), its one build
        round reviewed by `code` and `docs`, and by `behaviour` too unless its builder's first
        report skipped it, its panel record vouched."""'''
    assert s.count(old2) == 1
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_land.py -k "builder_skipped or never_a_signal" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-264/test_a_skipped_panel_is_shown_0/skip-False/host/.claude/worktrees/001-first/.sdlc/work/
    1 failed, 1 passed, 334 deselected in 2.60s

### Call 153

Command:
    cat > /tmp/569_probe.py <<'EOF'
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    old = '''        _run(capsys, factory.cmd_verdicts, tree, tree.name[:3], None, True)
            step ='''
    new = '''        said_code, said = _run(capsys, factory.cmd_verdicts, tree, tree.name[:3], None, True)
            print("VERDICTS", said_code, said.get("next"), said.get("problems"), said.get("panel"))
            step ='''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist -s tests/test_land.py -k "never_a_signal" 2>&1 | grep -E "VERDICTS" | head -4; rm -f /tmp/569_probe.py
Exit: 0
Output:
    VERDICTS 1 None None None
                print("VERDICTS", said_code, said.get("next"), said.get("problems"), said.get("panel"))

### Call 154

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    s = s.replace('''        print("VERDICTS", said_code, said.get("next"), said.get("problems"), said.get("panel"))''',
                  '''        print("VERDICTS", said_code, said)''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist -s tests/test_land.py -k "never_a_signal" 2>&1 | grep -E "^VERDICTS" | head -2 | cut -c1-600
Exit: 0
Output:
    VERDICTS 1 {'refusals': ['--record needs --head: without it a stop for HEAD moving would be removed']}

### Call 155

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    old = '''        said_code, said = _run(capsys, factory.cmd_verdicts, tree, tree.name[:3], None, True)
            print("VERDICTS", said_code, said)
    '''
    new = '''        head = _git(tree, "rev-parse", "--short", "HEAD")
            _run(capsys, factory.cmd_verdicts, tree, tree.name[:3], head, True)
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:xdist tests/test_land.py -k "builder_skipped or never_a_signal" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
    2 passed, 334 deselected in 3.12s

### Call 156

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_land.py::test_a_skipped_panel_is_shown_at_the_landing_and_never_a_signal 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: 001-first
    E           assert ('  Review: the builder skipped behaviour (only README prose changed)' in "001-first — first\n  Impact: minor (its approver's)") is True
    E            +  where "001-first — first\n  Impact: minor (its approver's)" = <function land_shown at 0x10c1b9080>([{'change': '001-first', 'worktree': '<tmp>/pytest-of-<user>/pyt...t_a_
    E            +    where <function land_shown at 0x10c1b9080> = <module 'factory_landing' from '<path-to-clone>/.claude/worktrees/569-builder-lays-out-light-review/plugins/factory/scripts/landing.py'>.land_shown

### Call 157

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_land.py -k "builder_skipped or never_a_signal" tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 75
Output:
    569-builder-lays-out-light-review: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 158

Command:
    wc -c plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
       31567 plugins/factory/skills/build/SKILL.md

### Call 159

Command:
    wc -c plugins/factory/skills/build/SKILL.md; git diff --stat -- plugins/factory/skills/build/SKILL.md; grep -n "SKILL.md is\|31500\|BUDGET" tests/test_skills.py | head -5
Exit: 0
Output:
       31537 plugins/factory/skills/build/SKILL.md
     plugins/factory/skills/build/SKILL.md | 18 +++++++++---------
     1 file changed, 9 insertions(+), 9 deletions(-)
    1586:    assert lines <= 150, f"setup's SKILL.md is {lines} lines"
    1743:    assert lines <= 488, f"ship's SKILL.md is {lines} lines"
    1748:FACTORY_BUDGETS = {"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}
    1756:    for name, ceiling in FACTORY_BUDGETS.items():
    1758:        assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"

### Call 160

Command:
    sed -n 1745,1760p tests/test_skills.py
Exit: 0
Output:
    # 508 R8: each ceiling in bytes, the size the split left rounded up to the next 500.
    # 552 R3: build's came down from 51,000 when its prose was cut to 31,466 bytes.
    FACTORY_BUDGETS = {"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}


    def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
        """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
        supervisor runs them many times a session, so what only some runs need goes in a side file
        and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
        38,696; the split left 50,565 and 32,892."""
        for name, ceiling in FACTORY_BUDGETS.items():
            size = BY_ID[name].stat().st_size
            assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"

### Call 161

Command:
    grep -n "exactly as printed\|as printed\|word for word\|literally" plugins/factory/skills/build/SKILL.md | head -12
Exit: 0
Output:
    187:Ask `start`'s `question` literally, as printed; never word your own. The script words it in the
    233:`details` whole, exactly as printed, then asks the same dialog again from the same `start`
    258:overlaps alone, its answers are the question's as printed, `yes` first: `hold.answer` is no
    272:(whose own holds the intent and the spec's Requirements), each exactly as printed, as the

### Call 162

Command:
    git show HEAD:plugins/factory/skills/build/SKILL.md | wc -c; git diff -- plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    +only when the base branch's config names what it says (a `[commands] check`, `[review] sensitive`
    +paths, a `[ui]` with `serve`, `shoot` and `paths`):

     > `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command>
     > runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to
    -> <rounds> rounds (or <light reviewers> in up to <light rounds>, plus one docs-only round when the
    -> last keeps only doc changes, when the diff touches no sensitive path), and, on a diff touching <ui
    -> paths>, the ui and ux reviewers, which start <serve>, an arbiter weighs each round's findings, the
    -> approver decides, its acceptance checks run before stage: test when every command is on the
    -> read-only list, at most <max_runs> agent runs, agents in <mode>, all left uncommitted at stage:
    -> test?`
    +> <rounds> rounds (or <light reviewers> in up to <light rounds>, less any of <skippable> its
    +> builder's first report skips with a reason, plus one docs-only round when the last keeps only doc
    +> changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>, the ui and
    +> ux reviewers, which start <serve>, an arbiter weighs each round's findings, the approver decides,
    +> its acceptance checks run before stage: test when every command is on the read-only list, at most
    +> <max_runs> agent runs, agents in <mode>, all left uncommitted at stage: test?`

     With a spec draft, or `upgraded`, it opens by asking to write the spec and offers `revise a
     requirement` too; with a `restart`, it sends the change back and names the archive and the round.

### Call 163

Command:
    grep -rn "whether or not the person opens\|names what it says\|the long question" tests/ .sdlc/work/569-builder-lays-out-light-review/checks.md evals 2>/dev/null | head
Exit: 0
Output:
    tests/test_short_questions.py:54:    """The fields `start` gives a change's build: the long question, held when `waits`, and the

### Call 164

Command:
    wc -c plugins/factory/skills/build/SKILL.md && uv run --group dev pytest -q -p no:xdist tests/test_skills.py -k "budgets or states_its_depths" tests/test_land.py -k "builder_skipped or never_a_signal or budgets or states_its_depths" 2>&1 | tail -1
Exit: 0
Output:
       31499 plugins/factory/skills/build/SKILL.md
    5 passed, 971 deselected in 1.18s

### Call 165

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_train.py::test_the_step_memos_change_no_step 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    1 passed in 7.01s

### Call 166

Command:
    uv run --group dev ruff format . 2>&1 | tail -1 && uv run --group dev ruff check . 2>&1 | tail -3 && git status --short
Exit: 0
Output:
     M plugins/factory/prompts/build.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.html
     M scripts/board.py
     M scripts/retro.py
     M scripts/run_records.py
     M tests/test_board.py
     M tests/test_bugs.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_land.py
     M tests/test_prompts.py
     M tests/test_retro.py
     M tests/test_skills.py
    ?? .sdlc/work/569-builder-lays-out-light-review/
    ?? tests/prompts/build-skip.txt
    ?? tests/test_run_records.py

### Call 167

Command:
    git grep -n "by_panel" -- docs README.md plugins/factory/README.md
Exit: 0
Output:
    docs/REFERENCE.md:2293:`window.by_panel`, the same for the review panel the introducing change ran under, from its

### Call 168

Command:
    git grep -n "SKIPPED:\|round-<N>.panel.md\|builder skipped" -- docs README.md plugins/factory/README.md
Exit: 0
Output:
    docs/REFERENCE.md:1542:`reviews <k>/<n>, builder skipped <reviewers>` on the round under way when the run's builder left
    docs/REFERENCE.md:2294:commit's factory records: `chosen` for a light run whose builder skipped a reviewer and the skip
    plugins/factory/README.md:793:  `build/round-<N>.panel.md` and reads that record alone, once a run, at the light depth alone:
    plugins/factory/README.md:1181:  build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines, SKIP: none or UNREAD: <why>: the
    plugins/factory/README.md:1323:                                SKIPPED: line for each reviewer the builder's panel left out,

### Call 169

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 569 2>&1 | tail -15
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/569-builder-lays-out-light-review/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 170

Command:
    uv run --group dev pytest -q -n 1 tests/test_run_records.py tests/test_factory_depth.py tests/test_prompts.py tests/test_bugs.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 22%]
    ........................................................................ [ 45%]
    ........................................................................ [ 67%]
    ........................................................................ [ 90%]
    ..............................                                           [100%]
    318 passed in 50.70s

### Call 171

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_agent.py::test_the_build_task_records_its_report_s_skips_vouched tests/test_factory_agent.py::test_a_rework_s_skip_lines_write_no_panel_record tests/test_board.py::test_the_review_step_names_the_reviewers_the_builder_skipped tests/test_board.py::test_a_mend_keeps_the_skipped_reviewers_of_the_last_reading tests/test_board.py::test_the_step_record_is_a_pinned_copy tests/test_land.py::test_the_shown_text_names_the_reviewers_the_builder_skipped tests/test_land.py::test_a_skipped_panel_is_shown_at_the_landing_and_never_a_signal tests/test_land.py::test_a_kept_landing_names_the_patch_round_and_only_a_resolution_gets_a_full_review tests/test_retro.py::test_escapes_are_split_by_the_introducing_change_s_review_panel tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets "tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]" tests/test_train.py::test_the_step_memos_change_no_step
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 11.56s

## Run 2

Session: da84fdd8-cd7e-4bef-aef0-e655305c5474
Task: mend
Replaced: cc350de0f7e8eaa1

### Call 1

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 2

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    487 files already formatted

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py accept 569
Exit: 0
Output:
        },
        {
          "name": "The build skill quotes the question's skip clause",
          "command": "f=plugins/factory/skills/build/SKILL.md && grep -qF 'less any of <skippable> its' \"$f\" && grep -qF \"builder's first report skips with a reason, plus one docs-only round\" \"$f\"",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "2dfe62a80f3a61c7df5c7b6841ff0a79481f8abe",
      "problems": [],
      "warnings": []
    }

### Call 4

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 569
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/569-builder-lays-out-light-review/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

