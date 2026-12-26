# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: daabbc1e-c188-4134-b8fe-cb911692b554
Task: build

### Call 1

Command:
    ls .sdlc/work/584-spike-on-a-seed/ && cat .sdlc/work/584-spike-on-a-seed/*.md && git status && git log --oneline -3 && echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    Some open questions about a seed can only be settled by trying: whether something is possible at
    all, which of two approaches holds up, how a Claude Code built-in behaves in a headless session.
    Nothing in the factory tries anything before a spec. Grilling (`skills/idea/grill.md`) sends
    Explore agents for facts and files what nobody could settle under "Still open" as a
    recommendation. The spec-writer only reads code. So a question that needs an experiment reaches
    the spec as a guess, and comes back to the person as an open question or a decision mid-build.

    `stage: spike` exists (`guide/process.md`, "trying something to throw away", its cost kept apart as
    `Sdlc-Spike`), but only on an open change, set and left by hand, and no `Sdlc-Spike` trailer is in
    history yet. In practice spikes happen in the supervisor's session, unrecorded: on 2026-12-26 the
    supervisor read the evidence code, eight builder transcripts and Claude Code's docs to settle
    whether builders should run with ultracode on. Its findings lived only in that conversation until
    they were filed as this seed's notes, and that work filled the context the supervisor needs to track
    its changes.

    A spike's questions suit ultracode's multi-agent workflows: approaches judged side by side,
    research from several angles, claims checked adversarially. The builder is the wrong home for
    them. Its evidence check reads each cited command from the builder's own session, its checks hold
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/584-spike-on-a-seed/intent.md; ls -R .sdlc/work/584-spike-on-a-seed/runs | head -30; git status; git log --oneline -3; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
      `sdlc-spike/<id>`, which `DIR_RE` never matches (spec R5, R6).
    - ~~Is a spike on an open change in scope?~~ Resolved: no; `--begin` refuses it and names `stage:
      spike` (spec R4).
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    On branch 584-spike-on-a-seed
    Untracked files:
      (use "git add <file>..." to include in what will be committed)
    	.sdlc/work/584-spike-on-a-seed/

    nothing added to commit but untracked files present (use "git add" to track)
    492d2e56 File 2026-12-26-10, 2026-12-26-11
    f24b0679 Close 582-cite-only-unpiped-runs
    05f0cc95 The builder cites only commands whose last run was unpiped
    SDLC_CPUS=1

### Call 3

Command:
    cat .sdlc/work/584-spike-on-a-seed/spec.md; echo ======; cat .sdlc/work/584-spike-on-a-seed/plan.md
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

### Call 4

Command:
    wc -l plugins/factory/scripts/*.py scripts/*.py && ls plugins/factory/skills tests | head -100 && grep -n "^def \|^    p = sub\|add_parser(" plugins/factory/scripts/factory.py | grep -n "seed\|check\|add_parser\|def main\|sweep\|location_ref\|autopilot_running\|filed_notes\|entry_text\|_seed_items\|seed_folder\|joined_notes" | head -150
Exit: 0
Output:
    545:12778:def seed_ids(folder: Path) -> list[str] | None:
    548:12806:def _seed_nits(main: Path, read=None) -> tuple[list[str], str | None]:
    553:12913:def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
    554:13043:def cli_seed(root: Path, args) -> int:
    555:13047:def _seed_draft(folder: Path) -> tuple[str | None, dict, str | None]:
    556:13059:def seed_scaffold(main: Path, slug: str, title: str) -> str | None:
    557:13070:def seed_spec_prompt(main: Path, folder: Path, words: str | None, recheck: bool) -> str:
    558:13091:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    560:13207:def seed_question(
    561:13248:def seed_short(
    563:13281:def seed_preview(
    570:13392:def missing_waits(folder: Path, seeds: dict) -> list[str]:
    571:13404:def cmd_seed_start(root: Path, seed: str, purpose: str, model: str | None = None) -> int:
    574:13546:def seeded_intent(scaffold: str, draft: str, values: dict[str, str], number: str) -> str:
    575:13567:def seeded_spec(scaffold: str, draft: str, number: str) -> str:
    576:13577:def _shown_refusals(main: Path, folder: Path, seed: str, tier: str | None) -> list[str]:
    582:13687:def cmd_open_seed(root: Path, seed: str) -> int:
    583:13823:def cli_open_seed(root: Path, args) -> int:
    615:14466:def cli_land_check(root: Path, args) -> int:
    620:14540:def main() -> int:

### Call 5

Command:
    grep -n "^def \|^@contextmanager\|record\b\|record=" plugins/factory/scripts/machine_pool.py | head -80
Exit: 0
Output:
    738:def _read_cpu() -> dict | None:
    755:def _reserved_cores(where: Path, slots: int) -> float | None:
    783:def _waiting_cores(where: Path, ahead: list[dict]) -> float:
    803:def usable_cores() -> int:
    813:def machine_share(weight: int, slots: int) -> int:
    819:def held_weight() -> int:
    826:def _row_cores(row: object) -> float | None:
    844:def measured_cores(rows: list, step: str, level: str, size: str | None = None) -> float | None:
    868:def fit_weight(cores: float, slots: int, fixed: int) -> int:
    876:def pressure_of(system: str, text: str) -> bool | None:
    907:def memory_pressure() -> bool | None:
    948:def figures_of(system: str, *texts: str) -> dict | None:
    1004:def memory_figures() -> dict | None:
    1047:def processes_of(text: str) -> list[dict] | None:
    1067:def memory_split(processes: list[dict], roots: set[int]) -> dict:
    1089:def outside_pressure(reading: dict | None) -> bool:
    1106:def process_list() -> list[dict] | None:
    1124:def _factory_roots(where: Path) -> set[int]:
    1150:def cpu_of(text: str) -> bool | None:
    1163:def cpu_reading() -> dict | None:

### Call 6

Command:
    grep -n "Gate queue\|def gate_queue\|def _machine_line\|Machine:\|def machine_line\|def _gate_queue" scripts/sdlc.py scripts/run_records.py | head -20; grep -n "STEP_KINDS\|^def step_weight" scripts/run_records.py | head
Exit: 0
Output:
    scripts/sdlc.py:5072:def gate_queue(home: Path) -> list[dict]:
    scripts/sdlc.py:16017:        print(f"\n■ Gate queue: {len(queue)}")
    scripts/sdlc.py:16051:            f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
    3284:STEP_KINDS = ("gate", "accept", "agent", "ui-agent")
    3324:def step_weight(kind: str, slots: int) -> int:
    3338:        raise ValueError(f"no weight for a step of kind {kind!r}: one of {', '.join(STEP_KINDS)}")

### Call 7

Command:
    sed -n 5060,5180p scripts/sdlc.py; sed -n 16000,16070p scripts/sdlc.py
Exit: 0
Output:
                f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
                f"slots by measured fit {by['fit']}, by fixed weight {by['weight']}{cpu}"
                if m["used"]
                else f"\n■ Machine{cpu}"
            )
            if culprit:
                print(f"    {culprit}")
            if m.get("rules"):
                print(f"    ⚠  {m['rules']}")

        # Left out where releasing isn't set up and nothing has landed: most repos, most of the time.
        rel = a.get("release")
        shims = rel.get("deprecations", {}) if rel else {}
        said = a.get("release_said")
        if rel and (rel["changes"] or not rel["configure"] or any(shims.values()) or said):
            # A release merged and not finished has no tag yet, so what is counted and listed since
            # the last one would be every change that ever landed.
            untagged = said and any(
                u["missing"] for u in rel.get("units", [rel]) if u.get("name") in said["units"]
            )

### Call 8

Command:
    grep -n "^def \|^[A-Z_]* = " scripts/metrics.py | head -150
Exit: 0
Output:
    2036:def ready_split(
    2068:IDLE_CAUSES = ("decide", "asked", "pool", "memory", "gate", "slot", "rest")
    2069:IDLE_TIMED = ("decide", "asked", "pool", "memory")
    2072:def idle_split(
    2097:def _cause_fields(total: int, split: dict, prefix: str, causes: tuple[str, ...]) -> dict:
    2114:def lead_trailer(
    2137:RUNTIME_CAP = 64
    2140:def runtime_trailer(events: list[dict], role_models, plugin: str | None) -> str | None:
    2165:REQ_ITEM_RE = re.compile(r"^\s*(?:[-*+]\s+)?(?:\*\*)?R(\d+)[.:)]")
    2166:REQ_PLAIN_RE = re.compile(r"^(\d+)\.\s")
    2168:REQ_WRAPPED_RE = re.compile(r"^\s+(?:\*\*)?R\d+[.:)]")
    2170:REQ_WORD_RE = re.compile(r"(?<![\w-])R\d+(?![\w-])")
    2173:def requirements(text: str) -> dict[str, str]:
    2211:def _drift(draft: str, spec: str) -> int:
    2217:def spec_line(spec: str | None, counts: dict | None, tier: int) -> str | None:
    2260:def landed_unreviewed(summary: dict, tip: dict | None) -> None:
    2272:def in_change_trailers(done: dict, first_time: dict, spiked: dict | None) -> list[str]:
    2285:def _word_text(value: str) -> str:
    2290:def _value(raw: str) -> object:
    2300:def parse_trailers(body: str | None) -> dict | None:

### Call 9

Command:
    sed -n 1,280p scripts/metrics.py | grep -n -i "spike\|pure\|transcripts" ; sed -n 392,470p scripts/metrics.py; sed -n 537,670p scripts/metrics.py; sed -n 1775,1800p scripts/metrics.py; sed -n 2265,2290p scripts/metrics.py
Exit: 0
Output:
    def in_change_trailers(done: dict, first_time: dict, spiked: dict | None) -> list[str]:
        """`rework()`, `happy()` and `spike()` as their own `Sdlc-*` lines, after `trailers()`' and
        apart from them, so those stay exactly as they were."""
        fields = {k: v for k, v in done.items() if k != "reviews"}
        lines = [f"Sdlc-Rework: {_pairs(fields)}"] if fields else []
        for role, r in sorted((done.get("reviews") or {}).items()):
            lines.append(f"Sdlc-Review: {_word(role)} {_pairs(r)}")
        lines.append(f"Sdlc-Happy: {_pairs(first_time)}")
        if spiked:
            lines.append(f"Sdlc-Spike: {_pairs(spiked)}")
        return lines


    def _word_text(value: str) -> str:
        """Coverage is a short phrase: kept readable, but never a path."""
        return re.sub(r"[/~\\]", "-", value)


    def _value(raw: str) -> object:

### Call 10

Command:
    grep -rn "\.spike(\|in_change_trailers(\|metrics\.rework(\|history_summary(" scripts/*.py | grep -v "^scripts/metrics.py:.*def " ; grep -n "spike" tests/test_metrics.py | head -40
Exit: 0
Output:
    scripts/metrics.py:19:    in_change_trailers(done, first_time, spiked)  -> [line]
    scripts/closing.py:724:            done = sdlc.metrics.rework(events, summary, factory, _change_diff(main, branch), tier)
    scripts/closing.py:730:            extra = sdlc.metrics.in_change_trailers(
    scripts/closing.py:731:                done, first_time, sdlc.metrics.spike(events, summary)
    scripts/closing.py:762:        summary = sdlc.metrics.history_summary(
    1249:    [["build", "spike", "build"], ["plan", "spike", "design"], ["design", "spike", "plan"]],
    1251:def test_a_spike_and_the_way_back_are_never_rework(path: list[str]) -> None:
    1257:    assert done["written"] == 5, "a spike's edits aren't written lines"
    1258:    spiked = metrics.spike(events, s)
    1259:    assert spiked["segments"] == 1 and spiked["elapsed"] == 20
    1260:    assert (spiked["edits"], spiked["lines"]) == (1, 90)
    1263:def test_a_change_without_a_spike_reports_none() -> None:
    1264:    assert metrics.spike(CLEAN, _summary(CLEAN)) is None
    1308:    events = [*CLEAN, stage(18, "spike"), stage(19, "test")]
    1317:    events = [*CLEAN, stage(18, "spike"), edit(19, "code", 2)]
    1323:    extra = metrics.in_change_trailers(done, first, metrics.spike(events, s))
    1334:    assert back["spike"]["edits"] == 1 and back["stages"]["design"]["segments"] == 1

### Call 11

Command:
    sed -n 640,800p scripts/closing.py
Exit: 0
Output:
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
        on the branch that still had the entry; `unknown` where none did. Never raises on a git or
        read failure: a fix that can't be described is still recorded. A coding error raises."""
        try:
            rel = sdlc.work_rel(main)

### Call 12

Command:
    grep -n "def _factory_files\|def _use_lines" -A 30 scripts/closing.py | head -80; sed -n 1579,1608p scripts/metrics.py
Exit: 0
Output:
        return {
            "mode": way,
            "coverage": f"none: {reason}",
            "totals": totals,
            "stages": {},
            "roles": {},
            "prompts": {},
            "tools": {},
            "blocked": {},
            "stops": [],
            "segments": [],
            "required": list(required),
        }


    # ---------------------------------------------------------------- rework within a change

    # Not retro's `rework` (a later change fixing this one): the trial and error inside one change, the
    # happy path it measures against, and spikes, deliberate trial and error reported apart.
    HAPPY_STAGES = ("intent", "design", "build", "test", "ship", "close")

### Call 13

Command:
    grep -n "FILED_NOTES\|^SEEDS\|^def joined_notes\|^CHANGE_NOTES\|^SEED_\|^SPEC_DRAFT\|^MACHINE_USE\b\|^MACHINE_USE =\|^def machine_use\|^def run_counts\|^def session_roles" scripts/run_records.py; grep -rn "test_nothing_else_names_the_notes" tests/ | head; 
Exit: 0
Output:
    95:SPEC_DRAFT = Path("runs") / "spec-draft.md"
    2207:def run_counts(show, listing) -> dict | None:
    2628:def session_roles(show, listing) -> dict[str, str]:
    3458:MACHINE_USE = Path("runs") / "machine-use.jsonl"
    3652:def machine_use(text: str) -> list[dict]:
    3731:FILED_NOTES = REPORTS / "notes"
    3732:CHANGE_NOTES = REPORTS / "notes.md"
    3740:def joined_notes(texts: list[str]) -> str:
    3859:SEEDS = REPORTS / "seeds"
    3860:SEED_ENTRY = "entry.md"
    3861:SEED_OPENED = "opened"
    3867:SEED_STATES = ("intent", "specifying", "waits", "undrafted")
    tests/test_factory_seed.py:2483:def test_nothing_else_names_the_notes() -> None:

### Call 14

Command:
    sed -n 3700,3880p scripts/run_records.py; sed -n 2460,2530p tests/test_factory_seed.py
Exit: 0
Output:
    Read from the issues.

    ## [{BUG}] [bug] The drafts list crashes on GitHub

    Severity: high

    It crashes.

    ## [{NIT_2}] [nit] A draft's title isn't trimmed

    Theme: drafts
    Paths: src/
    Cost: S
    Value: low
    Raised by: 007-keep-drafts (correctness)
    """


    def _sdlc_on_issues(monkeypatch, backend: str = "issues") -> list[list[str]]:

### Call 15

Command:
    sed -n 2430,2465p tests/test_factory_seed.py; sed -n 1,140p tests/test_factory_seed.py
Exit: 0
Output:
            "head": _git(root, "rev-parse", "HEAD"),
        }


    SEEDS = ".sdlc/reports/seeds"
    # The one file outside a seed folder the seed path may write: `_reports()`'s `.gitignore`, which
    # keeps everything under `.sdlc/reports/` out of git.
    REPORTS_IGNORE = ".sdlc/reports/.gitignore"


    def _outside(before: dict, after: dict, seed: str) -> dict:
        """The files written, changed or removed outside the seed's folder."""
        inside = f"{SEEDS}/{seed}/"
        keys = (before.keys() | after.keys()) - {REPORTS_IGNORE}
        return {
            k: k in after for k in keys if not k.startswith(inside) and before.get(k) != after.get(k)
        }


    # ---------------------------------------------------------------- R1, R2, R12: seed

### Call 16

Command:
    grep -n "^def test_\|needs_uv\|monkeypatch.chdir\|def _seed\b\|^def _" tests/test_factory_seed.py | head -60; grep -n "def _sdlc\b" -A 25 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    11601-    `pinned` stops `sdlc.py` handing the command to a change's own `scripts/` (`OWN_SCRIPT_ENV`),
    11602-    so this version answers it too; `cpus`, a step's share of the machine, is set as `SDLC_CPUS`
    11603-    over any value already there, for the acceptance checks `accept` runs (355 R11); `timeout`,
    11604-    the seconds it may take, `SDLC_TIMEOUT` without one."""
    11605-    path, why = sdlc_path()
    11606-    if path is None:
    11607-        return 1, None, why or ""
    11608-    _git_forget()  # what it runs may move a ref the open memo kept (310)
    11609-    uv = shutil.which("uv")
    11610-    argv = [uv, "run", "--quiet", "--script"] if uv else [sys.executable]
    11611-    env = {k: v for k, v in host_env().items() if k not in UNSET_FOR_SDLC}
    11612-    if pinned:
    11613-        env[OWN_SCRIPT_ENV] = "factory"
    11614-    if cpus is not None:
    11615-        env[SDLC_CPUS] = str(cpus)
    11616-    try:
    11617-        done = subprocess.run(
    11618-            [*argv, str(path), *args], cwd=cwd, capture_output=True, encoding="utf-8",
    11619-            errors="replace", stdin=subprocess.DEVNULL, env=env, timeout=timeout or SDLC_TIMEOUT,
    11620-        )  # fmt: skip

### Call 17

Command:
    grep -n "^READ_ONLY\|^ALLOW_RULES\|^HELP_ORDER" -A 25 scripts/sdlc.py | head -90
Exit: 0
Output:
    14230-# Each person's own settings, which override the shared ones: read, never written.
    14231-LOCAL_SETTINGS = ".claude/settings.local.json"
    14232-# What `git.attribution = false` has setup write into the shared settings: the object form, an
    14233-# empty string hiding each line. Never `"attribution": false`, which Claude Code before v2.1.281
    14234-# rejects, skipping the whole file, allow rules and all.
    14235-ATTRIBUTION_OFF = {"commit": "", "pr": "", "sessionUrl": False}
    14236-
    14237-
    14238-def _allowed(root: Path, key: str = "allow") -> list[str]:
    14239-    """The rules the shared settings' `permissions.<key>` holds: `allow`, or `ask`."""
    14240-    try:
    14241-        allow = json.loads((root / SETTINGS).read_text(encoding="utf-8"))["permissions"][key]
    14242-        return [a for a in allow if isinstance(a, str)]
    14243-    except (OSError, ValueError, KeyError, TypeError):
    14244-        return []
    14245-
    14246-
    14247-def _settings_attribution(root: Path, rel: str) -> object | None:
    14248-    """The `attribution` a settings file holds, or None when it holds none or can't be read."""
    14249-    try:

### Call 18

Command:
    sed -n 1,200p tests/test_feature_map.py
Exit: 0
Output:
            assert "approval" in entries[term], term


    # A phrasing that no longer means what it once did, and the word to write instead. Matched in
    # prose only, inline code and fenced blocks stripped, case-insensitively.
    RETIRED_PHRASINGS = (
        (r"\bverifier\b", "arbiter"),
        (r"\bhuman gates?\b", "approval"),
        (r"\bWAIT gates?\b", "approval"),
        (r"\bapproval gates?\b", "approval"),
        (r"\bgates? at (a|the|every|each) (WAIT|stage)\b", "approval"),
        (r"\bgated (skill|span)s?\b", "a skill with a WAIT, the WAIT's span"),
        (r"\bslower (check|gate)\b", "slow gate"),
        (r"\baccepted as shown\b", "approved"),
        (r"\byes accepts\b", "approved"),
        (r"\b(the|its|a change's|the change's|own) checks\b", "acceptance checks, or acceptance"),
    )
    # A name the code no longer answers to, matched in code and prose alike.
    RETIRED_NAMES = (
        r"sdlc\.py['\"]?\s+check\b",

### Call 19

Command:
    grep -n "WRITES\|WRITING\|FACTORY_SKILLS\|ALL_SKILLS\|\"instruct\"\|'instruct'" tests/test_skills.py | head -30; ls plugins/factory/skills/*/; wc -l plugins/factory/skills/*/SKILL.md
Exit: 0
Output:
    plugins/factory/skills/instruct/:
    SKILL.md

    plugins/factory/skills/land/:
    cases.md
    pr.md
    resume.md
    SKILL.md

    plugins/factory/skills/review/:
    SKILL.md
         219 plugins/factory/skills/autopilot/SKILL.md
         504 plugins/factory/skills/build/SKILL.md
         190 plugins/factory/skills/decide/SKILL.md
          96 plugins/factory/skills/eval/SKILL.md
         182 plugins/factory/skills/instruct/SKILL.md
         394 plugins/factory/skills/land/SKILL.md
         103 plugins/factory/skills/review/SKILL.md
        1688 total

### Call 20

Command:
    grep -n "\"decide\"\|'decide'\|\"eval\"" tests/test_skills.py | head -20
Exit: 0
Output:
    2824:    decide = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
    2891:    flat = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
    2903:    flat = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
    3214:    assert {"build", "decide", "upgrade", "spec", "stop", "done"} <= steps, steps

### Call 21

Command:
    grep -n "^[A-Z_]* = \|^[A-Z_]*: .* = " tests/test_skills.py | head -50; grep -n "instruct" tests/test_skills.py | head
Exit: 0
Output:
    2083:INSTRUCT_HOOK = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --hook'
    2123:SHELLS = {"Bash", "PowerShell"}
    2124:AGENT_TOOLS = {
    2149:ADAPTED = {"spec-writer", "builder", "reviewer-code", "reviewer-security", "reviewer-test"}
    2180:SHELL_AGENTS = {n for n, tools in AGENT_TOOLS.items() if "Bash" in tools}
    2181:SHELL_PARAGRAPH = "**Your shell.**"
    2228:CORE_ADAPTED = {"security"}
    2245:SHIP_AGENTS = {"security": "ship-security", "ui": "ship-ui", "ux": "ship-ux", "docs": "ship-docs"}
    2463:NEVER_RUNS_CHECKS = {
    2808:DEFAULT_DOCS = (
    112:    "sdlc-factory:instruct",
    232:    "sdlc-factory:instruct": [],
    243:        "sdlc-factory:decide", "sdlc-factory:autopilot", "sdlc-factory:instruct",
    356:    "sdlc-factory:instruct": ["the line exactly as it will be recorded"],
    512:    none of the pull request's text, whose words are never instructions."""
    517:    assert "never instructions" in text and "Nothing of this session's reasoning" in text
    1986:    "instruct --list",
    2083:INSTRUCT_HOOK = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --hook'
    2088:    after a context summary (`compact`), running `instruct --hook`, which prints
    2089:    `prompts/orienting.md` whole, then the open instructions (508); no hook before a shell call,

### Call 22

Command:
    sed -n 19,400p tests/test_skills.py
Exit: 0
Output:
        assert not _names("the paths shown", "path")
        assert not _names("an xpath here", "path")
        assert not _names("the stage", "tag")
        assert _names("each path, then the tag.", "path") and _names("each path, then the tag.", "tag")
        assert _names("its `Issue:` line", "`Issue:`")


    # 238: each skill's own reasons for `--retire`, and the reasons that are another kind's alone.
    RETIRE_REASONS = {
        "sdlc:idea": (
            ["duplicate", "superseded", "declined", "stale", "wontfix"],
            ["not-a-bug", "cant-reproduce"],
        ),
        "sdlc:bug": (
            ["duplicate", "not-a-bug", "wontfix", "cant-reproduce"],
            ["superseded", "declined", "stale"],
        ),
    }
    RETIRE_FLAG = "--retire <id> <reason> [why]"
    RETIRE_WORDS = f"`{RETIRE_FLAG}` retires that entry straight away"

### Call 23

Command:
    cat plugins/factory/skills/instruct/SKILL.md
Exit: 0
Output:
    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n> --clear <part>
    ```

    **For a close**, there is no file to write:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --close <S<n>>
    ```

    Say back exactly what the script reports: a new line's `id`, which it gives only now, with its
    `name`, `words`, `rank`, `names`, `check` and `clarified_from`; or what it set or closed. A refusal
    is reported as printed, nothing is written to the ledger, and nothing is retried.

    ## Out of scope

    - Holding, starting, stopping or directing a run: the ledger never acts, and nor does this.
    - Proposing a rank unasked, or closing a line the person didn't say is done.
    - Filing, editing or ranking a seed: `/sdlc:idea` and `/sdlc:bug`.

### Call 24

Command:
    grep -rn "HELP_ORDER\|factory.COMMANDS\|sdlc.COMMANDS" tests/*.py | head -20
Exit: 0
Output:
    tests/test_checkout.py:876:    assert "checkout" in sdlc.COMMANDS and "checkout" not in sdlc.READ_ONLY
    tests/test_bugs.py:1648:    assert "take-notes" in sdlc.COMMANDS and "take-notes" not in sdlc.READ_ONLY
    tests/test_deploy.py:370:    about = sdlc.COMMANDS["deployed"].about
    tests/test_deploy.py:925:    assert "deployed" in sdlc.COMMANDS
    tests/test_harness.py:290:    assert "harness" in sdlc.COMMANDS
    tests/test_patch_lifecycle.py:103:        _run(capsys, factory.COMMANDS[name].run, root, args)
    tests/test_pull_request.py:2854:    assert "pr-check" in sdlc.COMMANDS and "pr-check" not in sdlc.READ_ONLY
    tests/test_modules.py:867:    patch, verdicts = factory.COMMANDS["patch"], factory.COMMANDS["patch-verdicts"]
    tests/test_modules.py:1131:    park, ready = factory.COMMANDS["park"], factory.COMMANDS["ready"]
    tests/test_modules.py:1199:    hold = factory.COMMANDS["hold"]
    tests/test_registry.py:143:    unknown = sorted(set(named) - set(sdlc.COMMANDS))
    tests/test_registry.py:168:    """R11: `HELP_ORDER` names each command at most once and only registered ones; a command it
    tests/test_registry.py:171:    order = list(mod.HELP_ORDER)
    tests/test_registry.py:172:    assert len(order) == len(set(order)), "HELP_ORDER names a command twice"
    tests/test_registry.py:174:    assert not unknown, f"HELP_ORDER names unregistered commands: {unknown}"
    tests/test_readiness.py:182:    others = set(sdlc.COMMANDS) - readers
    tests/test_skills.py:506:    assert "review-pr" in sdlc.COMMANDS and "review-pr" not in sdlc.READ_ONLY
    tests/test_skills.py:1613:    assert "setup-commit" in sdlc.COMMANDS and "setup-commit" not in sdlc.READ_ONLY
    tests/test_skills.py:2572:    assert "harness" in sdlc.COMMANDS and "harness" not in sdlc.READ_ONLY
    tests/test_retro_hosts.py:732:    assert "hosts" in sdlc.COMMANDS

### Call 25

Command:
    sed -n 120,166p tests/test_registry.py; sed -n 170,200p tests/test_readiness.py
Exit: 0
Output:
        assert allowed == readers, allowed ^ readers
        others = set(sdlc.COMMANDS) - readers
        assert {"new", "ship", "close", "release", "publish", "retro-commit", "accept"} <= others
        for writer in others:
            assert not any(f"sdlc.py {writer} " in r for r in sdlc.ALLOW_RULES), writer
        # `retro` writes nothing, but it runs the host's `retro.evidence`: outside the skill, it asks.
        assert not any("sdlc.py retro" in r for r in sdlc.ALLOW_RULES)


    def test_the_defaults_setup_copies_from_exist(tmp_path: Path, capsys) -> None:
        out = _readiness(_repo(tmp_path), capsys)
        assert Path(out["defaults"]["process"]).is_file() and Path(out["defaults"]["review"]).is_file()


    def test_the_project_doc_is_off_until_it_exists_and_warned_when_it_wont_read(
        tmp_path: Path, capsys
    ) -> None:
        root = _repo(tmp_path)
        item = next(i for i in _readiness(root, capsys)["items"] if i["name"] == "docs.project")
        assert item["status"] == "ok" and item["detail"].startswith("off:")

### Call 26

Command:
    grep -n "^def _number\|^def _worktree_highest\|^def change_dirs\|^def ready_to_close\|^def _change_trees" -A 14 scripts/sdlc.py | head -100
Exit: 0
Output:
    7925-            continue
    7926-        kind = _stage(work_dir(tree) / branch)
    7927-        if kind in ("shipped", "dropped"):
    7928-            out.append(
    --
    8204:def _change_trees(root: Path) -> list[tuple[Path, str]]:
    8205-    """(worktree, branch) for each change's checkout, one stopped mid-rebase included: read from
    8206-    one `worktree list` (385 R8), a rebase probed for only where no branch is out, since a
    8207-    checkout with one is never mid-rebase. Those on a branch first, as git lists them."""
    8208-    listed = _checkouts(root)
    8209-    found = [(t, b) for t, b in listed if b and DIR_RE.match(b)]
    8210-    for tree, branch in listed:
    8211-        rebasing = _rebase_branch(tree) if branch is None else None
    8212-        if rebasing and DIR_RE.match(rebasing):
    8213-            found.append((tree, rebasing))
    8214-    return found
    8215-
    8216-
    8217-def _unmerged(tree: Path) -> list[str]:
    8218-    """The files a rebase left unmerged in `tree`, each as it is named (`-z`): never git's quoted

### Call 27

Command:
    sed -n 11440,11510p plugins/factory/scripts/factory.py; grep -n "^def worktrees\|^def emit\|^def _reports\|^def register_on_issues\|^def register_text\|^AGENT_SESSION_ENV\|^def _utc_now\|^def memo_call\|^ENTRY_ID_RE\|^ENTRY_END_RE\|^def _git\b\|^def _git(\|^def current_branch\|^def _base(\|^def _slot_dir\|^def _write_atomic\|^def find_change\|^def session_marker\|^def _listed" plugins/factory/scripts/factory.py
Exit: 0
Output:
    # The two plugins always release as one version, so the `sdlc.py` this runs is the one of
    673:def memo_call(fn):
    838:def _git(root: Path, *args: str) -> str | None:
    945:def worktrees(root: Path) -> list[tuple[Path, str]]:
    969:def current_branch(root: Path) -> str:
    1477:def find_change(root: Path, ident: str) -> tuple[Path | None, str | None]:
    1514:def _base(root: Path) -> str | None:
    2059:def emit(out: dict, code: int = 0) -> int:
    2086:def _listed(names: list[str]) -> str:
    4696:def _utc_now() -> str:
    5553:AGENT_SESSION_ENV = "SDLC_FACTORY_AGENT_SESSION"
    5560:def session_marker() -> dict[str, str]:
    6414:def _slot_dir(root: Path) -> Path | None:
    6471:def _write_atomic(path: Path, text: str) -> None:
    11838:ENTRY_END_RE = re.compile(r"^#{1,2}(?!#)")
    11839:ENTRY_ID_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-\d+$")
    12330:def register_on_issues(root: Path) -> bool:
    12343:def register_text(root: Path) -> str:
    12503:def _reports(root: Path) -> Path:
    13681:def _listed_value(ids: list[str]) -> str:

### Call 28

Command:
    sed -n 5545,5580p plugins/factory/scripts/factory.py; grep -n "AGENT_SESSION_ENV" plugins/factory/scripts/factory.py | head -20; sed -n 12330,12360p plugins/factory/scripts/factory.py; sed -n 12500,12520p plugins/factory/scripts/factory.py; sed -n 838,870p plugins/factory/scripts/factory.py; sed -n 945,975p plugins/factory/scripts/factory.py; sed -n 2059,2090p plugins/factory/scripts/factory.py
Exit: 0
Output:
        "config",
        f"{CONFIG_FILE} over the defaults, as JSON",
    )
    def cli_config(root: Path, args) -> int:
        return cmd_config(root)


    def behind_base(root: Path) -> dict:
        """`base`, the branch the change lands on, and `behind`, how many of its commits `HEAD`
        lacks: both None when there is no base branch. Reads only."""
        base = _base(root)
        count = _git(root, "rev-list", "--count", f"HEAD..{base}") if base else None
        return {"base": base, "behind": int(count) if count and count.isdigit() else None}


    def _listed(names: list[str]) -> str:
        """`a`, `a and b`, `a, b and c`; `no reviewer` for none, which the config allows."""
        if not names:
            return "no reviewer"
        return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"

### Call 29

Command:
    grep -n '"state": "\(ready\|waiting\|building\)"\|"waiting"\|state = "' scripts/sdlc.py | head -20
Exit: 0
Output:
    5728:    if entry.get("state") == "waiting":
    11974:        return "waiting"
    12186:    pending = [e for e in ideas if states[e["title"]] == "waiting"]
    12209:    waiting = {e["title"]: e["after"] for e in ideas if states[e["title"]] == "waiting"}
    12214:        1 for e in ideas if states[e["title"]] in ("ready", "waiting") and not entry_theme(e)
    12224:            "waiting": len(waiting), "building": being_built, "themeless": themeless,
    12326:        grouped.append({"theme": t["theme"], "items": rows, "command": group, "waiting": held})
    16159:        if nxt["waiting"]:

### Call 30

Command:
    sed -n 11955,11985p scripts/sdlc.py; sed -n 12226,12260p scripts/sdlc.py
Exit: 0
Output:
                continue
            after = []
            for t in e["after"]:
                seed = by_title.get(t)
                after.append({"id": seed["id"] if seed else None, "title": t,
                              "open": seed is not None, "change": taker.get(t)})  # fmt: skip
            numbers = {a["change"].split("-", 1)[0] for a in after if a["change"]}
            out[e["id"]] = {
                "state": states[e["title"]],
                "change": holder[e["title"]],
                "after": after,
                "depends_on": sorted(numbers, key=int),
            }
        return out


    def _next_themes(
        items: list[dict],
        seeds: list[dict],
        nits: list[dict],

### Call 31

Command:
    grep -n "^def " scripts/board.py | head -60; grep -n "board.state\|_state(root\|board_state(" tests/test_board.py | head -5
Exit: 0
Output:
    1130:def _mend_progress(entry: dict, mend: dict, now: float) -> dict:
    1154:def _land_progress(
    1216:def typical_times(home: Path, trunk: str | None) -> dict:
    1252:def history_samples(
    1297:def step_samples(
    1351:def _patching(entry: dict) -> dict | None:
    1382:def next_action(entry: dict) -> str:
    1556:def file_at(root: Path, change: str, rel: str) -> Path | None:
    1574:def route(root: Path, path: str, notice: str | None = None) -> tuple[int, bytes, str]:
    1599:def _signature() -> tuple | None:
    1608:def _load_pair():
    1665:def _handler(root: Path, port: int) -> type[BaseHTTPRequestHandler]:
    1705:def serve(root: Path, port: int) -> ThreadingHTTPServer:
    1714:def _board_on(port: int) -> dict | None:
    1725:def cmd_board(root: Path, port: int) -> int:
    138:    return {c["change"]: c for c in board.state(root)["changes"]}
    768:    main_st, tree_st, other_st = board.state(repo), board.state(tree), board.state(other)
    1350:    board.state(repo)
    1351:    board.state(repo)
    1354:    board.state(repo)

### Call 32

Command:
    sed -n 1,60p tests/test_board.py | grep -n "import\|board =\|sdlc =\|def _load"; sed -n 190,232p scripts/board.py
Exit: 0
Output:
        _mark_machine_waits(changes, queue)
        # Teammates' changes (536 R16): never among `changes`, so in no column, count or need.
        listing = pulls.get(sdlc.pr_reading.LISTING)
        remote_changes, remote_note = sdlc.remote_proposals(root, cfg, listing)
        return {
            "board": MARKER, "repo": home.name, "repo_id": _repo_id(home), "trunk": trunk, "at": now,
            "changes": changes, "autopilot": autopilot_band(home, now),
            "register": register(root, home, cfg),
            "seed_drafts": sdlc.run_records.seed_drafts(home, now),
            "gate_queue": queue, "machine": sdlc.machine_use(home, trunk),
            # The person's open instructions about the queue (434 R9), as `status` reads them.
            "instructions": sdlc.instructions(home, trunk, _open_names(changes))[0],
            # Each landed change's open deploy (448 R11), as `status` lists them: a card under Needs
            # you, never a change, so it enters neither `column()` nor `needs_of()`.
            "deploys": sdlc.deploys_of(home),
            "remote_changes": remote_changes, "remote_note": remote_note,
        }  # fmt: skip


    def pull_readings(home: Path, cfg: dict, names: list[str]) -> dict[str, dict | None]:

### Call 33

Command:
    grep -n "EnterWorktree\|ExitWorktree" -r skills/ plugins/factory/skills tests/test_skills.py | head -20
Exit: 0
Output:
    skills/close/pull-request.md:71:`ExitWorktree` first only when `skipped` lists `remove worktree`: a change that is only proposed
    skills/close/SKILL.md:8:  - ExitWorktree
    skills/close/SKILL.md:166:   `ExitWorktree` with `action: "keep"` first, so the session is back in the main checkout before
    skills/close/SKILL.md:168:   answers `No-op: there is no active EnterWorktree session`, the session came in by `cd` or
    skills/close/SKILL.md:181:     inside it (a session that came in by `cd`, which `ExitWorktree` can't bring back). Say so;
    skills/close/SKILL.md:247:- `--force`, `git branch -D`, `ExitWorktree` with `remove`.
    skills/drop/SKILL.md:9:  - ExitWorktree
    skills/drop/SKILL.md:114:3. If this session is in the change's worktree, call `ExitWorktree` with `action: "keep"`, so the
    skills/drop/SKILL.md:117:   EnterWorktree session`, the session came in by `cd` or started there: go on to 4, where exit 3
    skills/drop/SKILL.md:145:- `git push`, `--force`, `git branch -D`, `ExitWorktree` with `remove`.
    skills/intent/batch.md:74:Never `EnterWorktree`. **A refusal from `new` stops the run there:** the changes made so far are
    skills/intent/SKILL.md:12:  - EnterWorktree
    skills/intent/SKILL.md:327:worktree before `EnterWorktree` does, which would leave close nothing to exit. With none
    skills/intent/SKILL.md:333:always does, never to a path `config` named from here. Otherwise, `EnterWorktree` with `path` set to the worktree path `new` printed. If
    skills/intent/SKILL.md:394:worktree, so the next action happens here. Only if `EnterWorktree` didn't move it, the next action
    tests/test_skills.py:646:    assert "`EnterWorktree` with" in step5
    tests/test_skills.py:656:    enter = step5.split("`EnterWorktree` with", 1)[0].rsplit("Then move", 1)[1]
    tests/test_skills.py:668:    assert "EnterWorktree" in intent["allowed-tools"] and "EnterWorktree" in intent.content
    tests/test_skills.py:669:    assert "ExitWorktree" in close["allowed-tools"]
    tests/test_skills.py:674:    assert step5.index("worktree_setup") < step5.index("`EnterWorktree` with")

### Call 34

Command:
    sed -n 720,792p scripts/metrics.py; sed -n 1055,1240p scripts/metrics.py
Exit: 0
Output:
                                if (check and line.startswith(check)) or ran:
                                    checks[str(block.get("id"))] = ts
                            elif name == "Agent":
                                agents.add(str(block.get("id")))
                if last is not None:
                    events.append({"ts": last, "kind": "mode", "modes": sorted(modes)})
                events.extend(_runtime([e for e, k in zip(entries, keep, strict=True) if k]))
                for sub in sorted((folder / path.stem / "subagents").glob("agent-*.jsonl")):
                    found = _subagent(sub, branch, check or None)
                    if found and found["parent"] in agents:
                        events.extend(found["events"])
        events.sort(key=lambda e: e["ts"])
        return events


    # ---------------------------------------------------------------- what they add up to


    def _minutes(seconds: float) -> int:
        return int(round(seconds / 60))

### Call 35

Command:
    sed -n 1243,1300p scripts/metrics.py; sed -n 1300,1420p scripts/metrics.py | grep -n "elapsed\|agent\|turn\|subagent" 
Exit: 0
Output:
        events: list[dict],
        dep_closes: dict[str, datetime | None],
        cfg: dict,
        way: str,
        tier: int,
        landed: str | None = None,
    ) -> dict:
    17:    turn_end: datetime | None = None
    18:    turn_stage = "intent"
    19:    turns: list[tuple[datetime, float, str]] = []  # (end, seconds, stage at its end)
    29:            return
    41:            return
    92:        elif kind == "turn":
    93:            turns.append((event["ts"], event["ms"] / 1000, current or "intent"))
    94:            turn_end, turn_stage = event["ts"], current or "intent"
    99:            if turn_end is not None:
    100:                wait(turn_stage, turn_end, event["ts"])
    102:                    stages[turn_stage]["command"] += 1
    110:                        "stage": turn_stage, "kind": "extra", "reply": event["reply"], "why": why,
    116:            turn_end = None

### Call 36

Command:
    sed -n 1300,1580p scripts/metrics.py | grep -n "\"elapsed\"\]\|\[\"agent\"\]\|elapsed\b" | head -20
Exit: 0
Output:
    157:            role["agent"] += event["ms"] / 1000
    188:        stages[seg["stage"]]["elapsed"] += (seg["end"] - seg["start"]).total_seconds()
    198:                stages[seg["stage"]]["agent"] += hi - lo
    200:        stages[last]["agent"] += max(0.0, seconds - placed)
    227:        "elapsed": sum(s["elapsed"] for s in stages.values()),
    228:        "agent": sum(s["agent"] for s in stages.values()) + sum(r["agent"] for r in roles.values()),
    281:    """What history alone gives when the transcripts can't be read: elapsed time, the way of

### Call 37

Command:
    cd ~/.claude/projects/-Users-<term>-<term>-sdlc 2>/dev/null && ls -d */subagents 2>/dev/null | head -3; f=$(ls -d */subagents 2>/dev/null | head -1); ls $f | head -4; cat $f/$(ls $f | grep meta | head -1); echo; head -c 600 $f/$(ls $f | grep -v meta | head -1)
Exit: 0
Output:
    0659b61c-0d4b-4ee2-8897-0fb03b70160f/subagents
    5a12ee18-9094-4ef2-a25c-8e0943740f40/subagents
    752843da-508a-49b9-a2e2-f4622b7a3b2a/subagents
    agent-a10a899771c47731a.jsonl
    agent-a10a899771c47731a.meta.json
    agent-a2b2be7b2515e0bc7.jsonl
    agent-a2b2be7b2515e0bc7.meta.json
    {"agentType":"sdlc:reviewer","isBuiltIn":false,"launchedWithDefaults":true,"description":"Fresh review of 327's diff","toolUseId":"toolu_018jACG1awQR4Z7Zg9W1wiAs","spawnDepth":1,"requestShape":"background","requestNonInteractive":true,"mode
    {"parentUuid":null,"isSidechain":true,"promptId":"c9d88364-6364-4f2f-854d-4b327b3ce395","agentId":"a10a899771c47731a","type":"user","message":{"role":"user","content":"Review change 327-round-selector-runs-script in the worktree /Users/jafa
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/584-spike-on-a-seed

### Call 38

Command:
    grep -n "\"spike\"\|'spike'" scripts/retro.py scripts/metrics.py | head -20; sed -n 1810,1816p scripts/metrics.py
Exit: 0
Output:
    scripts/retro.py:2003:    spikes = [m["spike"] for m in ms if m.get("spike")]
    scripts/retro.py:2015:        "spike": {
    scripts/metrics.py:345:STAGES = ("intent", "spike", "design", "build", "test", "ship", "close")
    scripts/metrics.py:359:    "spike": "spike",
    scripts/metrics.py:1635:        if order < furthest and "spike" not in (seg["stage"], prev):
    scripts/metrics.py:1660:        walked = [w for w in _walk(events) if w[1] != "spike"]
    scripts/metrics.py:1735:    walked = [w for w in _walk(events) if w[1] != "spike"]
    scripts/metrics.py:1782:    s = summary["stages"].get("spike")
    scripts/metrics.py:1785:    edits = [e for e, stage, _ in _walk(events) if stage == "spike" and e["kind"] == "edit"]
    def _pairs(values: dict) -> str:
        return " ".join(f"{k}={v}" for k, v in values.items())


    # The steps `Sdlc-Use` names first, in this order: a copy of `retro.WAIT_STEPS`, pinned.
    USE_STEPS = ("gate", "build", "check", "precheck", "accept", "agent")

### Call 39

Command:
    sed -n 1998,2025p scripts/retro.py; grep -n "def parse_trailers" -A 40 scripts/metrics.py | grep -n -i "spike" 
Exit: 0
Output:
        return {
            "first_time": first_time,
            "ship_fixed": round(ships.count("fixed") / len(ships), 2) if ships else None,
            "all_first": (
                round(sum(1 for h in judged if h["first"] == h["of"]) / len(judged), 2)
                if judged
                else None
            ),
            "rework": {
                k: median([d.get(k) for d in done]) for k in sorted({k for d in done for k in d})
            },
            "spike": {
                "changes": len(spikes),
                **{k: sum(s.get(k) or 0 for s in spikes) for k in ("segments", "agent", "edits")},
            },
        }


    # What a dropped change's trailers add up to: the time and tokens spent on work that didn't ship.
    DROPPED_COST = ("elapsed", "agent", "in", "cache_read", "out")

### Call 40

Command:
    grep -rn "Writes before a WAIT\|\"Ten,\|Ten, each" tests/ docs/ plugins/factory/README.md | head; grep -n "stage: spike\|Sdlc-Spike" guide/process.md docs/REFERENCE.md docs/FEATURES.md docs/PROCESS.md plugins/factory/README.md | head -20
Exit: 0
Output:
    guide/process.md:179:**`stage: spike`: trying something to throw away.** Set it from any stage to explore (a library, a
    guide/process.md:181:owes no artifact, and `/sdlc:close` reports its cost apart (`Sdlc-Spike`), never as rework: a
    docs/REFERENCE.md:3340:away goes under `stage: spike`, which owes no artifact; its cost is reported apart as
    docs/REFERENCE.md:3341:`Sdlc-Spike`, never as rework.
    docs/FEATURES.md:130:- **`stage: spike`**: exploration meant to be thrown away, entered from any stage and left by setting the stage it left; owes nothing. Specified: `scripts/sdlc.py`. Depends on: `change`.
    docs/FEATURES.md:223:- **`Sdlc-Spike`**: a spike's time, kept apart from rework. Specified: `scripts/metrics.py`. Depends on: `stage: spike`.
    docs/PROCESS.md:39:  build -.->|any stage| spike["stage: spike<br/>thrown away; back to the stage it left"]

### Call 41

Command:
    sed -n 1,80p tests/test_metrics.py; grep -n "subagents\|meta.json\|def _write\|def _session\|def _entry\|def _asst\|def _user" tests/test_metrics.py | head -30; sed -n 1240,1340p tests/test_metrics.py
Exit: 0
Output:
        done = metrics.rework(events, s, FACTORY, 400, 2)
        first = metrics.happy(events, s, FACTORY, 2, done)
        extra = metrics.in_change_trailers(done, first, metrics.spike(events, s))
        assert metrics.trailers(s) == before, "012's trailers are untouched"
        assert [ln.split(":")[0] for ln in extra] == [
            "Sdlc-Rework", "Sdlc-Review", "Sdlc-Review", "Sdlc-Happy", "Sdlc-Spike"]  # fmt: skip
        body = "\n".join(before + extra)
        assert "/" not in body and "~" not in body and SENTINEL not in body
        back = metrics.parse_trailers(body)
        assert back["rework"]["rewrite"] == 100 and back["rework"]["rounds"] == 2
        assert back["reviews"] == {"code": {"changes": 1, "requests": 3},
                                   "test": {"changes": 0, "requests": 0}}  # fmt: skip
        assert back["happy"]["build"] == "no" and back["happy"]["first"] == 5
        assert back["spike"]["edits"] == 1 and back["stages"]["design"]["segments"] == 1


    SUPERSEDED_LEDGER = """\
    # Decisions

    - [ ] D1 (builder round 1, blocking): Keep drafts 30 days or forever?

### Call 42

Command:
    grep -n "^def stage\|^def edit\|^def _summary\|^CLEAN\b\|^CLEAN =" tests/test_metrics.py; uv run --group dev pytest -q tests/test_metrics.py -k "branch_figures or seed_rows or seeds_spikes" 2>&1 | tail -8
Exit: 0
Output:
    83:def _summary(events: list, deps: dict | None = None, way: str = "manual", tier: int = 2):
    1003:def stage(t: float, to: str) -> dict:
    1007:def edit(t: float, artifact: str, added: int = 10, removed: int = 0, **kw) -> dict:
    1025:CLEAN = [
    =========================== short test summary info ============================
    FAILED tests/test_metrics.py::test_branch_figures_count_a_session_from_where_it_moves_onto_the_branch
    FAILED tests/test_metrics.py::test_branch_figures_count_a_sub_agent_of_a_counted_session
    FAILED tests/test_metrics.py::test_branch_figures_leave_out_an_earlier_spike_on_the_same_branch
    FAILED tests/test_metrics.py::test_a_seeds_spikes_alone_give_the_seed_keys_from_history
    FAILED tests/test_metrics.py::test_a_seeds_spikes_follow_the_changes_own_spike_keys
    FAILED tests/test_metrics.py::test_no_seed_rows_change_nothing - TypeError: s...
    6 failed, 279 deselected in 0.35s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "branch_figures or seeds_spikes or no_seed_rows or without_a_spike" 2>&1 | tail -15
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 278 deselected in 0.05s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "branch_figures" 2>&1 | grep -E "assert|passed|failed" | head -8
Exit: 0
Output:
    >       assert figures == SPIKE_FIGURES
    E       AssertionError: assert {'sessions': ... 'in': 4, ...} == {'sessions': ... 'in': 3, ...}
    >       assert (figures["agent"], figures["out"]) == (6 + 2, 10 + 20 + 5)
    E       assert (13, 134) == (8, 35)
    >       assert figures["sessions"] == 1 and figures["cache_create"] == 35
    E       assert (2 == 1)
    3 failed, 282 deselected in 0.12s

### Call 45

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "branch_figures or seeds_spikes or no_seed_rows" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: assert {} == {'seed': 2, '...gent': 8, ...}
    E
    E         Right contains 8 more items:
    E         {'seed': 2,
    E          'seed_agent': 8,
    E          'seed_cache_create': 35,
    E          'seed_cache_read': 3500,
    E          'seed_elapsed': 12,...

### Call 46

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "branch_figures or seeds_spikes or no_seed_rows or spike" 2>&1 | tail -2
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed, 275 deselected in 0.06s

### Call 47

Command:
    grep -rn "measure_change(" tests/*.py | head -10
Exit: 0
Output:
    tests/test_archive.py:855:    _, lines = sdlc.closing.measure_change(root, name, sdlc.load_config(root)[0])
    tests/test_archive.py:2543:    return sdlc.closing.measure_change(root, name, sdlc.load_config(root)[0])
    tests/test_archive.py:3032:    trailer line `measure_change()` returns carries it."""
    tests/test_nits.py:305:    sdlc.closing.measure_change(root, "001-reopen-drafts", cfg)
    tests/test_metrics.py:2983:        return sdlc.closing.measure_change(root, name, cfg)[1]
    tests/test_metrics.py:3279:    lines = sdlc.closing.measure_change(root, NAME, cfg)[1]
    tests/test_retro.py:4544:    _, lines = sdlc.closing.measure_change(root, "001-keep-one-draft", sdlc.load_config(root)[0])

### Call 48

Command:
    sed -n 2525,2560p tests/test_archive.py; sed -n 2950,3000p tests/test_metrics.py
Exit: 0
Output:
            cfg = sdlc.load_config(root)[0]
            cfg["metrics"]["transcripts"] = False
            return sdlc.closing.measure_change(root, name, cfg)[1]

        built = {"intent.md": INTENT.format(stage="test"), "decision.md": "DECISION: READY\n"}
        lines = measured("factory", {**built, "runs/machine-use.jsonl": USE_ROWS})
        use = [ln for ln in lines if ln.startswith("Sdlc-Use:")]
        assert use == [
            "Sdlc-Use: gate runs=1 wall=100 cpu=600 share=1200 slots=400 peak_mb=2",
            "Sdlc-Use: agent runs=1 wall=600 cpu=120 share=1800 slots=600",
        ], lines
        assert not [ln for ln in measured("no-rows", built) if ln.startswith("Sdlc-Use:")]
        by_hand = {"intent.md": INTENT.format(stage="test"), "runs/machine-use.jsonl": USE_ROWS}
        assert not [ln for ln in measured("by-hand", by_hand) if ln.startswith("Sdlc-Use:")]
        dropped = {**built, "intent.md": INTENT.format(stage="dropped"),
                   "runs/machine-use.jsonl": USE_ROWS}  # fmt: skip
        assert not [ln for ln in measured("dropped", dropped) if ln.startswith("Sdlc-Use:")]

        def raising(rows):
            raise RuntimeError("a bad sum")

### Call 49

Command:
    sed -n 3000,3020p tests/test_metrics.py
Exit: 0
Output:
        monkeypatch.setattr(sdlc.run_records, "use_by_step", raising)
        failed = measured("failed", {**built, "runs/machine-use.jsonl": USE_ROWS})
        assert not [ln for ln in failed if ln.startswith("Sdlc-Use:")]
        [coverage] = [ln for ln in failed if ln.startswith("Sdlc-Coverage:")]
        assert coverage.endswith(" use=failed"), coverage
        [before] = [ln for ln in lines if ln.startswith("Sdlc-Coverage:")]
        assert coverage == before + " use=failed"
        rest = [ln for ln in lines if not ln.startswith(("Sdlc-Use:", "Sdlc-Coverage:"))]
        assert [ln for ln in failed if not ln.startswith("Sdlc-Coverage:")] == rest


    @pytest.mark.portable
    def test_docs_name_the_use_record() -> None:
        """360 R14: REFERENCE.md names `runs/machine-use.jsonl` and `Sdlc-Use`, and the factory's
        README names the record beside the machine's waits."""
        reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
        assert "runs/machine-use.jsonl" in reference and "Sdlc-Use" in reference
        assert "runs/machine-use.jsonl" in readme

### Call 50

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "seeds_spikes_from_the_branch" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: assert [] == ['Sdlc-Spike:... seed_out=35']
    E
    E         Right contains one more item: 'Sdlc-Spike: seed=2 seed_kept=1 seed_elapsed=12 seed_agent=8 seed_in=3 seed_cache_create=35 seed_cache_read=3500 seed_out=35'
    E         Use -v to get more diff
    1 failed, 285 deselected in 0.85s

### Call 51

Command:
    grep -n "^import json\|^import" scripts/run_records.py | head; uv run --group dev pytest -q tests/test_metrics.py -k "seeds_spikes_from_the_branch or use_lines" 2>&1 | tail -2
Exit: 0
Output:
    4:imports `sdlc.py`. Both read a run's records (its decision, ledger, rounds, gate records, step and
    52:import getpass
    53:import hashlib
    54:import json
    55:import re
    56:import tempfile
    57:import time
    ..                                                                       [100%]
    2 passed, 284 deselected in 1.42s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "seeds_spikes_from_the_branch" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert [] == ['Sdlc-Spike:... seed_out=35']
    E
    E         Right contains one more item: 'Sdlc-Spike: seed=2 seed_kept=1 seed_elapsed=12 seed_agent=8 seed_in=3 seed_cache_create=35 seed_cache_read=3500 seed_out=35'

### Call 53

Command:
    grep -n "_project_dirs\|^def cmd_tune\|^@command(\"tune\"\|\"tune\",$" scripts/sdlc.py | head; grep -n '^    "tune",' -B2 -A12 scripts/sdlc.py | head -30
Exit: 0
Output:
    11492-@command(
    11493-    "hosts",
    11494-    "the host repos the retrospective reads, from the plugin's own repo's host list, with their "
    11495-    "paths and where each was read, and the installed repos the list doesn't name; writes nothing "
    11496-    "but, with --fetch, each host's remote-tracking base",
    --
    14220-    "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
    14221-    "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
    14222:    "tune",
    14223-)  # fmt: skip
    14224-ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    14225-# The one Claude Code `ask` rule setup offers (428): `new` opens a change, and a public issue with
    14226-# it on a tracker, so a host that says yes is asked before each, even inside `/sdlc:intent`, whose
    14227-# grant an `ask` rule outlasts. Only on the host's yes, into `permissions.ask`; never an allow rule.
    14228-ASK_RULES = ["Bash(uv run --quiet --script */scripts/sdlc.py new *)"]
    14229-SETTINGS = ".claude/settings.json"  # as git prints it, on every platform
    14230-# Each person's own settings, which override the shared ones: read, never written.
    14231-LOCAL_SETTINGS = ".claude/settings.local.json"
    14232-# What `git.attribution = false` has setup write into the shared settings: the object form, an
    14233-# empty string hiding each line. Never `"attribution": false`, which Claude Code before v2.1.281

### Call 54

Command:
    sed -n 11200,11225p scripts/sdlc.py; grep -n "^def emit\|^def _emit\|^def main_root" scripts/sdlc.py; grep -n "def cli_checks\b\|\"checks\",$" -A 12 scripts/sdlc.py | head -30
Exit: 0
Output:
        """`scripts/retro.py`, the retrospective's readers, by path like `metrics.py`. Unlike it,
        retro reads this module's names as `sdlc.<name>`, through a live view of its globals."""
    1362:def main_root(root: Path) -> Path:
    4346:    "checks",
    4347-    "a change's acceptance checks in checks.md, as JSON; runs nothing",
    4348-    arg("id", help="the 3-digit id, e.g. 025"),
    4349-)
    4350:def cli_checks(root: Path, home: Path, args) -> int:
    4351-    return cmd_checks(root, args.id)
    4352-
    4353-
    4354-def _checks_report(root: Path, path: Path) -> dict:
    4355-    """A change's acceptance checks, each with its limit, for `checks` and `preflight`."""
    4356-    return {"change": path.name, **_limited(root, path)}
    4357-
    4358-
    4359-def _findings_report(path: Path) -> dict:
    4360-    """A change's review findings, for `findings` and `preflight`: the entries, the ones still
    4361-    `open`, the count by rank of ship's own (`ship_findings()`), how many the factory's agents
    4362-    left (`agents`), and the `Sdlc-Findings` line ship's commit carries."""

### Call 55

Command:
    grep -n "^def cmd_checks" -A 16 scripts/sdlc.py; grep -n "def _sdlc_module\|def test_.*tune" tests/test_metrics.py tests/test_retro.py | head -4
Exit: 0
Output:
    4334:def cmd_checks(root: Path, ident: str) -> int:
    4335-    """A change's acceptance checks as JSON, for /sdlc:ship to show before it runs them. Runs
    4336-    nothing and writes nothing, so it is allowed without a prompt; `accept` is not."""
    4337-    path = _one_change(root, ident)
    4338-    if path is None:
    4339-        return 1
    4340-    found = _checks_report(root, path)
    4341-    print(json.dumps(found, indent=2, ensure_ascii=False))
    4342-    return 1 if found["problems"] else 0
    4343-
    4344-
    4345-@command(
    4346-    "checks",
    4347-    "a change's acceptance checks in checks.md, as JSON; runs nothing",
    4348-    arg("id", help="the 3-digit id, e.g. 025"),
    4349-)
    4350-def cli_checks(root: Path, home: Path, args) -> int:
    tests/test_metrics.py:2921:def _sdlc_module(name: str):

### Call 56

Command:
    sed -n 2915,2950p tests/test_metrics.py
Exit: 0
Output:
        _use("agent", "11:00:00", "11:10:00", wall=600, cpu=120, share=3, weight=1, nested=0),
    ]) + "\n"  # fmt: skip


    def _factory_branch(root: Path, name: str, files: dict) -> None:
        """A repo whose branch `name` holds a change folder with `files`, committed."""

        def git(*args: str) -> None:
            subprocess.run(["git", "-C", str(root), "-c", "user.name=t", "-c",
                            "user.email=t@example.com", *args], check=True,
                           capture_output=True)  # fmt: skip

        root.mkdir(parents=True, exist_ok=True)
        git("init", "-q", "-b", "main")
        (root / "README.md").write_text("a repo\n", encoding="utf-8")
        git("add", "-A")
        git("commit", "-q", "-m", "init")
        git("checkout", "-q", "-b", name)
        folder = root / ".sdlc" / "work" / name
        for rel, text in files.items():

### Call 57

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "branch_figures_command" 2>&1 | grep -E "^E  |passed|failed|error" | head -5
Exit: 0
Output:
    self = ArgumentParser(prog='sdlc.py', usage=None, description="Track the change artifacts under .sdlc/work/ (see the repo's process doc).", formatter_class=<class 'argparse.HelpFormatter'>, conflict_handler='error', add_help=True)
            # parse the arguments and exit if there are any errors
            if self.exit_on_error:
    self = ArgumentParser(prog='sdlc.py', usage=None, description="Track the change artifacts under .sdlc/work/ (see the repo's process doc).", formatter_class=<class 'argparse.HelpFormatter'>, conflict_handler='error', add_help=True)
    action = _SubParsersAction(option_strings=[], dest='cmd', nargs='A...', const=None, default=None, type=None, choices={'status':...s=<class 'argparse.HelpFormatter'>, conflict_handler='error', add_help=True)}, required=False, help=None, meta

### Call 58

Command:
    grep -n "^from datetime\|^import datetime" scripts/sdlc.py; uv run --group dev pytest -q tests/test_metrics.py tests/test_registry.py tests/test_readiness.py -k "branch_figures or registry or allowlist or permission" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    70:from datetime import UTC, date, datetime, timedelta
    23 passed, 313 deselected in 2.68s

### Call 59

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "branch_figures_command" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'branch': 'sdlc-spike/2026-12-26-10', 'since': '2026-10-01T09:30:00Z', 'figures': {'sessions': 1, 'elapsed': 12, 'agent': 8, 'in': 3, ...}, 'why': None}
    E       assert (0 == 0 and {'sessions': 1, 'elapsed': 12, 'agent': 8, 'in': 3, ...} is None)
    1 failed, 286 deselected in 0.27s

### Call 60

Command:
    uv run --group dev pytest -q tests/test_metrics.py -k "branch_figures_command" 2>&1 | tail -1; sed -n 1,140p tests/factory_helpers.py | grep -n "^def \|^[a-z_]* = \|^[A-Z_]* = " 
Exit: 0
Output:
    1 passed, 286 deselected in 0.26s
    18:ROOT = Path(__file__).resolve().parents[1]
    21:def _load(name: str, path: Path):
    28:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    29:sdlc = _load("sdlc_for_factory", ROOT / "scripts" / "sdlc.py")
    31:NAME = "008-reopen-drafts"
    32:INTENT = """\
    61:def _git(root: Path, *args: str) -> str:
    68:def slug_holding(monkeypatch, *words: str) -> Path:
    78:def unpathed(prompt: str) -> str:
    84:def git_calls(monkeypatch, children: bool = False) -> list[tuple[str, ...]]:
    104:def _change(
    132:def _run(capsys, fn, *args) -> tuple[int, dict]:
    137:def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:

### Call 61

Command:
    sed -n 379,420p tests/test_factory_seed.py; sed -n 840,1010p tests/test_factory_seed.py; sed -n 84,140p tests/factory_helpers.py
Exit: 0
Output:
        folder = root / ".sdlc" / "work" / NAME
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
        # Each as its writer leaves it, so the output checks (428) pass: a spec holds a requirement.
        (folder / "spec.md").write_text(
            "# 008 — spec.md\n\nWritten.\n\n## Requirements\n\nR1. It holds.\n", encoding="utf-8"
        )
        (folder / "plan.md").write_text("# 008 — plan.md\n\nWritten.\n", encoding="utf-8")
        return root


    def _run(capsys, fn, *args) -> tuple[int, dict]:
        code = fn(*args)
        return code, json.loads(capsys.readouterr().out)


    def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
        folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
        folder.mkdir(parents=True, exist_ok=True)
        body = "".join(f"- CHANGE: {c}\n" for c in changes)

### Call 62

Command:
    grep -n "^def _git_call" -A 40 plugins/factory/scripts/factory.py | grep -n "subprocess\|argv\|\[\"git\"" | head; grep -n "^def memo_call" -A 25 plugins/factory/scripts/factory.py | head -30; grep -n "def needs_uv\|^needs_uv" -A3 tests/factory_helpers.py tests/conftest.py | head
Exit: 0
Output:
    683-        with globals()["git_memo"]():
    684-            return fn(*args, **kwargs)
    685-
    686-    call._memo_call = True
    687-    return call
    688-
    689-
    690-def _memo_commands(mod) -> None:
    691-    """Every `cmd_*` of a module loaded by path wrapped with `memo_call` in place, as it is bound:
    692-    it can't name `factory` while it is defined. Its own calls by bare name reach the wrapped one,
    693-    and nest into the same memo."""
    694-    for name, fn in list(vars(mod).items()):
    695-        if name.startswith("cmd_") and callable(fn) and not getattr(fn, "_memo_call", False):
    696-            setattr(mod, name, memo_call(fn))
    697-
    698-
    tests/factory_helpers.py:357:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    tests/factory_helpers.py-358-
    tests/factory_helpers.py-359-
    tests/factory_helpers.py-360-def _commit_on_main(root: Path, name: str, text: str) -> None:

### Call 63

Command:
    grep -n "^def git_memo\|^def _git_forget\|^MEMO_READS\|^_MEMO\|^def _memo_key\|READS_MEMO\|^def _memoable" -A 14 plugins/factory/scripts/factory.py | head -70
Exit: 0
Output:
    714-    finally:
    715-        if outer is not None:
    716-            outer.clear()
    717-        _GIT_MEMO = outer
    --
    798:def _git_forget() -> None:
    799-    """Empty the open memo, if one is: a command it can't see into may have moved a ref. Called
    800-    by `_git_call()` before a write, `_sdlc()`, `_run_check()` before a host's command,
    801-    `cmd_gate()` once its slot is taken, and `landing._git_run()` before a write (326); and
    802-    (385) before every child process the scripts start, again once a `Popen` child has ended,
    803-    by `_try_lock()` on each lock it takes, and after every sleep, so another process's move
    804-    made meanwhile is read anew. `tests/test_git_reads.py` holds every call site to that."""
    805-    if _GIT_MEMO is not None:
    806-        _GIT_MEMO.clear()
    807-
    808-
    809-def _git_call(root: Path, args: tuple[str, ...] | list[str], kind: str) -> tuple[int, str]:
    810-    """Every git command the factory reads through: its exit and stdout, run in `root`, UTF-8,
    811-    no shell; -1 and nothing when git is absent. While `git_memo()` is open, a `keep` command's
    812-    answer is kept under `(root, kind, args)` (`kind` is `text` for `_git()`, `z` for `_git_z()`,

### Call 64

Command:
    grep -n "^def write_notes" -A 30 scripts/sdlc.py | head -45; grep -n "^def _utc_now" -A4 plugins/factory/scripts/factory.py
Exit: 0
Output:
    12489-    return [i for i in dict.fromkeys(named) if ENTRY_ID_RE.match(i)]
    12490-
    12491-
    12492-def notes_unignored(checkout: Path, rel: Path) -> str | None:
    12493-    """Why notes can't go at `rel` in `checkout`: git doesn't ignore it, so a commit could take
    12494-    them. None when it does. `.sdlc/reports/` is made to ignore itself first (`_reports_dir()`)."""
    12495-    _reports_dir(checkout)
    12496-    if _git(checkout, "check-ignore", "-q", rel.as_posix()) is not None:
    12497-        return None
    12498-    return (
    12499-        f"git doesn't ignore {rel.as_posix()} in {checkout}, so a commit could take the notes: "
    12500-        f"make {REPORTS}/.gitignore hold `*`, and `git rm --cached` the file if it is tracked"
    12501-    )
    12502-
    12503-
    4696:def _utc_now() -> str:
    4697-    return datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    4698-
    4699-
    4700-def step_text(out: dict, since: str, after: str | None = None) -> str:

### Call 65

Command:
    sed -n 1,60p tests/factory_helpers.py; uv run --quiet --script scripts/sdlc.py status --json 2>/dev/null | python3 -c "import json,sys; d=json.load(sys.stdin); print(list(d.keys()))"
Exit: 0
Output:
    origin: self
    ---

    # 008 — Reopen saved drafts

    ## Problem

    Real prose, not a template.

    ## Outcome

    A reopened draft is there.

    ## Approach

    Keep it.
    """


    ['next_up', 'direction', 'outcomes', 'instructions', 'changes', 'train', 'deploys']

### Call 66

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -x 2>&1 | tail -5
Exit: 0
Output:
    tests/test_factory_spike.py:91: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_spike.py::test_spike_state_reads_none_open_and_ending
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed in 1.58s

### Call 67

Command:
    grep -n '"open-seed", "fresh"' plugins/factory/scripts/factory.py; grep -n "^FENCE_RE\|^def _write_atomic" -A6 plugins/factory/scripts/factory.py | head -12
Exit: 0
Output:
    289:    "config", "start", "seed", "open-seed", "fresh", "verdicts", "decisions", "ask", "carry",
    6471:def _write_atomic(path: Path, text: str) -> None:
    6472-    """Write `text` to `path` through a temp file in its directory and `os.replace()`, so a reader
    6473-    never meets it half written."""
    6474-    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".sdlc-factory-tmp-")
    6475-    os.close(fd)
    6476-    try:
    6477-        Path(tmp).write_text(text, encoding="utf-8", newline="\n")
    --
    12357:FENCE_RE = re.compile(r"^\s*(```|~~~)")
    12358-TRAILER_RE = re.compile(r"^Sdlc-(Fixes|Base):\s*(.*)$")
    12359-CLOSE_PREFIX = "Close "
    12360-# The two kinds of run that write under `run_records.REPORTS`, uncommitted: the eval and the

### Call 68

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -n 1 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -40
Exit: 0
Output:
    E       AssertionError: ["a spike is the person's, in a session of their own: SDLC_FACTORY_AGENT_SESSION is set"]
    E       assert False
    E        +  where False = any(<generator object test_spike_begin_refuses_each_case_writing_nothing.<locals>.<genexpr> at 0x1098c5490>)
    E       AssertionError: {'seed': '2026-12-04-34', 'refusals': ["a spike is the person's, in a session of their own: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    E       AssertionError: {'seed': '2026-12-04-34', 'refusals': ["a spike is the person's, in a session of their own: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    E       AssertionError: {'seed': '2026-12-04-34', 'refusals': ["a spike is the person's, in a session of their own: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    E       AssertionError: {'seed': '2026-12-04-34', 'refusals': ["a spike is the person's, in a session of their own: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    E       AssertionError: {'seed': '2026-12-04-34', 'refusals': ["a spike is the person's, in a session of their own: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 1 and 'no spike' in "a spike is the person's, in a session of their own: SDLC_FACTORY_AGENT_SESSION is set")
    E       AssertionError: {'seed': '2026-12-04-34', 'refusals': ["a spike is the person's, in a session of their own: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    E       AssertionError: {'seed': '2026-12-04-34', 'refusals': ["a spike is the person's, in a session of their own: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    E       AssertionError: {'seed': '2026-12-04-34', 'refusals': ["a spike is the person's, in a session of their own: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert (1 == 0)
    E       AssertionError: {'seed': '2026-12-04-34', 'refusals': ["a spike is the person's, in a session of their own: SDLC_FACTORY_AGENT_SESSION is set"]}

### Call 69

Command:
    grep -rn "AGENT_SESSION" tests/conftest.py tests/*.py | head -10
Exit: 0
Output:
    tests/conftest.py:268:    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    tests/conftest.py:271:    monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)
    tests/conftest.py:268:    `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
    tests/conftest.py:271:    monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)
    tests/test_autopilot.py:3938:    """378 R4: no host command the factory starts is given `AGENT_SESSION_ENV`, even while it is
    tests/test_autopilot.py:3940:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_autopilot.py:3941:    assert factory.AGENT_SESSION_ENV not in factory.child_env()
    tests/test_autopilot.py:3942:    assert factory.AGENT_SESSION_ENV not in factory.child_env(2)
    tests/test_autopilot.py:3943:    assert factory.os.environ[factory.AGENT_SESSION_ENV] == "1", "it never edits this environment"
    tests/test_factory_agent.py:415:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")

### Call 70

Command:
    sed -n 255,280p tests/conftest.py
Exit: 0
Output:
        needs it sets it itself."""
        monkeypatch.delenv("SDLC_MACHINE_HELD", raising=False)


    @pytest.fixture
    def as_the_person(monkeypatch) -> None:
        """A test that runs `tell` as the person, never an agent (426): a factory agent's session sets
        `SDLC_FACTORY_AGENT_SESSION` (`AGENT_SESSION_ENV`), under which `tell` refuses, so a builder
        running the suite would see the person's write refused. Named, never autouse: a test of that
        refusal sets the variable itself and still sees it."""
        monkeypatch.delenv("SDLC_FACTORY_AGENT_SESSION", raising=False)


    def _factory_scripts() -> list[ModuleType]:
        """Every copy of `factory.py` the test modules loaded by path: those with a
        `COMMAND_SLOTS_FROM`, found as `_scripts_that_read_memory()` finds them."""
        return [s for s in _scripts_that_read_memory() if hasattr(s, "COMMAND_SLOTS_FROM")]


    @pytest.fixture(autouse=True)

### Call 71

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -n 1 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -40
Exit: 0
Output:
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-182/popen-gw0/test_spike_check_holds_the_poo0/host', 'commit', '-q', '-m', 'a check']
    E           FileNotFoundError: [Errno 2] No such file or directory: '<path-to-clone>/.claude/worktrees/584-spike-on-a-seed/plugins/factory/skills/spike/SKILL.md'
    FAILED tests/test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record
    FAILED tests/test_factory_spike.py::test_the_spike_starts_no_session - FileNo...
    2 failed, 35 passed in 18.21s

### Call 72

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k check_holds 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -20
Exit: 0
Output:
    1 passed, 36 deselected in 0.74s

### Call 73

Command:
    grep -n "^def test_open_seed_rerun_never_runs_new_twice" -A 40 tests/test_factory_seed.py | head -50
Exit: 0
Output:
    1027-    assert code == 1, "an opened seed is never discarded"
    1028-    monkeypatch.setattr(factory, "seeded_intent", real_seeded)
    1029-    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    1030-    assert code == 0 and out["change"] == name, out
    1031-    assert news == ["new"], "new ran once"
    1032-    _, change = _change_of(root, name)
    1033-    assert "# NNN" not in (change / "intent.md").read_text(encoding="utf-8")
    1034-    assert (change / "runs" / "spec-draft.md").is_file() and not folder.exists()
    1035-
    1036-
    1037-def _group_opened(tmp_path: Path, capsys, ids: list[str], config: str = "") -> tuple[Path, Path]:
    1038-    """A host with the group `ids` prepared, a Tier 1 draft taking in its nits, shown by `start`."""
    1039-    root = _host(tmp_path, config)
    1040-    code, out = _run(capsys, factory.cmd_seed, root, ids)
    1041-    assert code == 0, out
    1042-    folder = root / SEEDS / ids[0]
    1043-    nits = ", ".join(out["nits"])
    1044-    draft = _draft(1).replace("Keep them.", f"Keep them.\n\nNits taken in: {nits or 'none'}.")
    1045-    (folder / "intent.md").write_text(draft, encoding="utf-8", newline="\n")
    1046-    code, out = _run(capsys, factory.cmd_seed_start, root, ids[0], "build")

### Call 74

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k "spike" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -10
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-35', 'folder': '.sdlc/reports/seeds/2026-12-04-35', 'refusals': [], 'ids': ['2026-12-04-35', '2026-12-04-34'], ...}
    E       assert (0 == 1)
    E       AttributeError: module 'factory_under_test' has no attribute 'carry_spike_rows'
    FAILED tests/test_factory_seed.py::test_seed_refuses_a_seed_with_a_spike - As...
    FAILED tests/test_factory_seed.py::test_open_seed_carries_a_seeds_spike_rows_once
    2 failed, 105 deselected in 1.45s

### Call 75

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -n 1 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -10
Exit: 0
Output:
    E           AssertionError: ('factory.py', {'_spike_append', '_spike_brief', '_spike_question'})
    E           assert ({'SEED_NOTES', '_shown_refusals', '_spike_append', '_spike_brief', '_spike_question', '_task_prompt', ...} and {'SEED_NOTES'..._prompt', ...} <= {'SEED_NOTES'...d_agent', ...}
    E
    E             Extra items in the left set:
    E             '_spike_append'
    E             '_spike_question'
    E             '_spike_brief')
    FAILED tests/test_factory_seed.py::test_nothing_else_names_the_notes - Assert...
    1 failed, 106 passed in 94.63s (0:01:34)

### Call 76

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k "notes or spike" 2>&1 | tail -1
Exit: 0
Output:
    28 passed, 79 deselected in 23.51s

### Call 77

Command:
    grep -n "GATE_QUESTION_RE" -B3 -A25 tests/test_skills.py | sed -n 30,120p
Exit: 0
Output:
    544-def test_skills_read_host_specifics_from_config(name: str) -> None:
    545-    text = BY_ID[name].read_text(encoding="utf-8")
    546-    script = SCRIPTS[name.split(":")[0]]
    547-    assert f"{script} config" in text, f"{name}: run `{script} config` in Step 0"
    --
    3636-def test_instruct_asks_four_questions_and_no_other() -> None:
    3637-    """531 R5: each write has its own question, word for word, and `edit it` asks again."""
    3638-    text = frontmatter.load(BY_ID[INSTRUCT]).content
    3639:    assert GATE_QUESTION_RE.findall(text) == INSTRUCT_QUESTIONS
    3640:    assert GATE_QUESTION_RE.findall(_wait_section(INSTRUCT)) == INSTRUCT_QUESTIONS
    3641-    said = "`edit it` changes any part and asks again"
    3642-    assert said in " ".join(_wait_section(INSTRUCT).split())
    3643-
    3644-
    3645-def test_instruct_writes_every_file_the_command_reads() -> None:
    3646-    """531 R6: a file an earlier run left would be recorded unseen, so the step after the yes
    3647-    writes all four, each the preview showed as `none` left empty; a change writes its two."""
    3648-    _, after = _instruct_around_the_wait()
    3649-    step = " ".join(re.split(r"(?m)^## ", after)[1].split())
    3650-    assert [f for f in INSTRUCTION_FILES if f"`{f}`" not in step] == []

### Call 78

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_factory_spike.py -n 1 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Output:
    E               AssertionError: sdlc-factory:spike
    E               assert 'ExitWorktree' not in '---\nname: ...d appends.\n'
    E
    E                 'ExitWorktree' is contained here:
    E                   ktree
    E                     - ExitWorktree
    E                     - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
    E                     - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py spike *)'
    E                   disable-model-invocation: true...
    E
    E                 ...Full output truncated (145 lines hidden), use '-vv' to show
    E   yaml.scanner.ScannerError: mapping values are not allowed in this context
    E     in "<unicode string>", line 3, column 365
    E   yaml.scanner.ScannerError: mapping values are not allowed in this context
    E     in "<unicode string>", line 3, column 365
    E   yaml.scanner.ScannerError: mapping values are not allowed in this context
    E     in "<unicode string>", line 3, column 365
    E   yaml.scanner.ScannerError: mapping values are not allowed in this context
    E     in "<unicode string>", line 3, column 365
    E   yaml.scanner.ScannerError: mapping values are not allowed in this context

### Call 79

Command:
    grep -n "ExitWorktree\|EnterWorktree" tests/*.py | grep -v "^tests/test_skills.py:6[4-7]" | head
Exit: 0
Output:
    tests/test_harness.py:191:    assert {"Bash", "Workflow", "EnterWorktree"} <= set(session["tools"])
    tests/test_skills.py:683:        assert "No-op: there is no active EnterWorktree session" in " ".join(text.split())
    tests/test_skills.py:1485:            assert "ExitWorktree" not in _skill_text(skill), _id(skill)
    tests/test_skills.py:1492:    assert "Edit" in post["allowed-tools"] and "ExitWorktree" in post["allowed-tools"]
    tests/test_skills.py:1501:        < land.index("ExitWorktree")

### Call 80

Command:
    sed -n 1465,1505p tests/test_skills.py
Exit: 0
Output:
    def test_drop_writes_the_reason_then_lands_through_the_script() -> None:
        """The reason is prose, so the skill writes it; the stamp, the commits and the removals are
        the script's, behind the one WAIT."""
        post = frontmatter.load(ROOT / "skills" / "drop" / "SKILL.md")
        assert "Edit" in post["allowed-tools"] and "ExitWorktree" in post["allowed-tools"]
        # Both checks refuse until Step 4 writes the reason, so `&&` would skip `config`.
        step0 = post.content.split("## Step 0")[1].split("## Step 1")[0]
        assert "--check ;" in step0 and "&&" not in step0.split("```bash")[1].split("```")[0]
        wait = post.content.split("## Step 3")[1].split("## Step 4")[0]
        assert '"Drop NNN-slug"' in wait and "not planned" in wait
        land = post.content.split("## Step 4")[1].split("## Step 5")[0]
        assert (
            land.index("sdlc.py drop <NNN>")
            < land.index("ExitWorktree")
            < land.index("sdlc.py close <NNN>")
        )
        assert '"keep"' in land and "-D" not in post.content.split("## Out of scope")[0]
        close = (ROOT / "skills" / "close" / "SKILL.md").read_text(encoding="utf-8")

### Call 81

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_factory_spike.py -n 1 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -30
Exit: 0
Output:
    698 passed in 28.58s

### Call 82

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "state_reads" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-34', 'state': 'open', 'refusals': [], 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136t8...00gn/T/pytest-of-<term>/pytest-220/test_spike_state_reads_none_op0/host/.claude/worktrees/sp
    E       assert (0 == 0 and ('open', 'keep') == ('ending', 'keep')
    E

### Call 83

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "state_reads or begin_refuses" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-34', 'state': 'open', 'resumed': False, 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136...00gn/T/pytest-of-<term>/pytest-222/test_spike_begin_refuses_each_4/host/.claude/worktrees/sp
    E       assert (0 == 1)
    1 failed, 9 passed, 27 deselected in 1.84s

### Call 84

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "begin_refuses or base_tip" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-34', 'state': 'open', 'resumed': False, 'worktree': '/private/var/folders/77/7hp7dyv131s3j_278136...00gn/T/pytest-of-<term>/pytest-224/test_spike_begin_makes_the_wor0/host/.claude/worktrees/sp
    E       assert (0 == 0 and False is True)
    1 failed, 9 passed, 27 deselected in 1.71s

### Call 85

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "base_tip or never_a_change" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert (PosixPath('<tmp>/pytest-of-<user>/pytest-226/test_spike_begin_makes_the_wor0/host/.claude/worktrees/2026-12-04-34-spike') == PosixPath('/private/var/folde
    E        +  where PosixPath('<tmp>/pytest-of-<user>/pytest-226/test_spike_begin_makes_the_wor0/host/.claude/worktrees/2026-12-04-34-spike') = resolve()
    E        +    where resolve = PosixPath('<tmp>/pytest-of-<user>/pytest-226/test_spike_begin_makes_the_wor0/host/.claude/worktrees/2026-12-04-34-spike').resolve
    E        +      where PosixPath('<tmp>/pytest-of-<user>/pytest-226/test_spike_begin_makes_the_wor0/host/.claude/worktrees/2026-12-04-34-spike') = Path('/private/var/folders/77/7hp7dyv131

### Call 86

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "never_a_change" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert '2027' == '001'
    E
    E         - 001
    E         + 2027

### Call 87

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "never_a_change or check_holds" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       TypeError: tuple indices must be integers or slices, not str
    1 failed, 1 passed, 35 deselected in 1.35s

### Call 88

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "check_holds" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: the check ran before the pool was asked: [('ran', PosixPath('<tmp>/pytest-of-<user>/pytest-231/test_spike_check_holds_the_poo0/host/.claude/worktrees/spike-2026-1
    E       assert False
    E        +  where False = isinstance(('ran', PosixPath('<tmp>/pytest-of-<user>/pytest-231/test_spike_check_holds_the_poo0/host/.claude/worktrees/spike-2026-12-04-34')), dict)

### Call 89

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "check_holds or previews_the_section" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-34', 'refusals': [".sdlc/reports/spikes/2026-12-04-34/findings.md line 6 is a heading at level one or two, outside a code fence, which would end the spike's section in the notes: make it ###, the
    E       assert (1 == 0)
    1 failed, 1 passed, 35 deselected in 1.02s

### Call 90

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "previews_the_section or finishes_once" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -6
Exit: 0
Output:
    E       assert 2 == 1
    E        +  where 2 = <built-in method count of str object at 0x7c6c427700>("## From a spike, 2026-12-26\n\n> From a spike session on 2026-12-26, in a throwaway checkout of the base branch at b0...owed, never the person's decision.\n\n### T
    E        +    where <built-in method count of str object at 0x7c6c427700> = "# 2026-12-04-34 — Keep reopened drafts\n\n## From a spike, 2026-12-26\n\n> From a spike session on 2026-12-26, in a t...owed, never the person's decision.\n\n### T
    E       assert 2 == 1
    E        +  where 2 = <built-in method count of str object at 0x7c6c434500>("## From a spike, 2026-12-26\n\n> From a spike session on 2026-12-26, in a throwaway checkout of the base branch at 55...owed, never the person's decision.\n\n### T
    E        +    where <built-in method count of str object at 0x7c6c434500> = "# 2026-12-04-34 — Keep reopened drafts\n\n## From a spike, 2026-12-26\n\n> From a spike session on 2026-12-26, in a t...owed, never the person's decision.\n\n### T

### Call 91

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "finishes_once or discard_leaves" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: assert not True
    E            +  where True = exists()
    E            +    where exists = (PosixPath('<tmp>/pytest-of-<user>/pytest-237/test_spike_discard_leaves_the_0/host') / '.sdlc/reports/notes/2026-12-04-34.md').exists
    E           assert '# Keep reope..., kept\n```\n' == "# Keep reope...pervisor's.\n"

### Call 92

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "discard_leaves or branch_with_a_commit" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-34', 'answer': 'keep', 'appended': True, 'row': {'seed': '2026-12-04-34', 'started': '2026-12-26T02:07:10Z', 'ended': '2026-12-26T02:07:10Z', 'kept': True, ...}, ...}
    E       assert 0 == 1
    1 failed, 2 passed, 34 deselected in 2.10s

### Call 93

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "branch_with_a_commit or names_and_numbers" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert (2 == 1)
    E        +  where 2 = len([{'seed': '2026-12-04-34', 'started': '2026-12-26T02:07:16Z', 'ended': '2026-12-26T02:07:17Z', 'kept': True, ...}, {'seed': '2026-12-04-34', 'started': '2026-12-26T02:07:16Z', 'ended': '2026-12-26T02:07:17Z', 'kept
    E        +    where [{'seed': '2026-12-04-34', 'started': '2026-12-26T02:07:16Z', 'ended': '2026-12-26T02:07:17Z', 'kept': True, ...}, {'seed': '2026-12-04-34', 'started': '2026-12-26T02:07:16Z', 'ended': '2026-12-26T02:07:17Z', 'kept': Tru
    E       AssertionError: assert {'base', 'end...started', ...} == {'base', 'end...started', ...}

### Call 94

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py tests/test_factory_seed.py -k "branch_with_a_commit or names_and_numbers or a_seed_with_a_spike or spike_rows_once" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-35', 'folder': '.sdlc/reports/seeds/2026-12-04-35', 'refusals': [], 'ids': ['2026-12-04-35', '2026-12-04-34'], ...}
    E       assert (0 == 1)
    E       assert '{"seed": "20...ts is off"}\n' == '{"seed": "20...ts is off"}\n'
    E
    E         Skipping 354 identical leading characters in diff, use -v to show
    E           s is off"}
    E         + {"seed": "2026-12-04-34", "started": "2026-12-04T01:00:00Z", "ended": "2026-12-04T02:00:00Z", "kept": true, "base": "1a2b3c4d", "figures": null, "why": "metrics.transcripts is off"}
    E         + {"seed": "2026-12-04-34", "started": "2026-12-04T03:00:00Z", "ended": "2026-12-04T04:00:00Z", "kept": false, "base": "1a2b3c4d", "figures": null, "why": "metrics.transcripts is off"}

### Call 95

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py tests/test_factory_seed.py tests/test_skills.py -k "a_seed_with_a_spike or spike_rows_once or only_git_and_sdlc or (dialog and spike)" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -8
Exit: 0
Output:
    E           AssertionError: ('question', ['true'])
    E           assert ('question' == 'check'
    E
    E             - check
    E             + question)
    E       AssertionError: sdlc-factory:spike
    E       assert 'AskUserQuestion' in ['Read', 'Write', 'EnterWorktree', 'ExitWorktree', 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)', 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factor
    FAILED tests/test_factory_spike.py::test_spike_runs_only_git_and_sdlc - Asser...

### Call 96

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py tests/test_factory_seed.py tests/test_skills.py tests/test_metrics.py -n 1 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -8; git diff --stat
Exit: 0
Output:
    E       AssertionError: assert {'base', 'end...started', ...} == {'base', 'end...d', 'started'}
    E
    E         Extra items in the left set:
    E         'why'
    E         Use -v to get more diff
    FAILED tests/test_factory_spike.py::test_a_spike_row_holds_only_names_and_numbers
    1 failed, 1091 passed in 119.99s (0:01:59)
     plugins/factory/scripts/factory.py | 498 ++++++++++++++++++++++++++++++++++++-
     scripts/closing.py                 |   6 +-
     scripts/metrics.py                 | 119 ++++++++-
     scripts/run_records.py             |  31 +++
     scripts/sdlc.py                    |  34 +++
     tests/test_factory_seed.py         |  60 +++++
     tests/test_metrics.py              | 160 ++++++++++++
     tests/test_skills.py               |   9 +-
     8 files changed, 900 insertions(+), 17 deletions(-)

### Call 97

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -n 1 2>&1 | tail -1
Exit: 0
Output:
    37 passed in 16.72s

### Call 98

Command:
    grep -n "sdlc-factory:instruct\|sdlc-factory:decide\|Sdlc-Spike\|stage: spike\|^## \|branch-figures" docs/FEATURES.md | head -40; grep -n "instruct\|spike\|WAIT: /sdlc-factory" docs/PROCESS.md | head -30
Exit: 0
Output:
    36:  fbuild --> wfbuild["WAIT: /sdlc-factory:build"]
    37:  instruct["/sdlc-factory:instruct, at any time<br/>calls: config, instruct<br/>writes: a line of the supervisor ledger"] --> winstruct["WAIT: /sdlc-factory:instruct"]
    38:  winstruct -.->|what the supervisor picks next| fbuild
    39:  build -.->|any stage| spike["stage: spike<br/>thrown away; back to the stage it left"]
    43:  decide --> wdecide["WAIT: /sdlc-factory:decide"]
    47:  test -->|factory batch| land["/sdlc-factory:land<br/>calls: config, train, land-check, accept, cases, sdlc-path, instruct<br/>ships and closes each change in a train, the gate at its tip"]
    48:  land --> wland["WAIT: /sdlc-factory:land"]
    53:  autopilot --> wautopilot["WAIT: /sdlc-factory:autopilot"]
    102:  feval["/sdlc-factory:eval<br/>calls: config, escapes, score, report-dir<br/>replays reviewers on escaped bugs"] --> wfeval["WAIT: /sdlc-factory:eval"]
    103:  freview["/sdlc-factory:review<br/>calls: config, slice, report-dir<br/>reviews code no change touched"] --> wfreview["WAIT: /sdlc-factory:review"]
    127:`ship` one a person marks as being shipped. `spike` is a throwaway, set and left by hand, and
    137:    spike
    144:    state "plan, design or spike" as any_1
    146:    state "plan, spike, design, build, test or ship" as any_3
    147:    state "plan, spike, design, build, test, ship or shipped" as any_4
    150:    spike --> design: stage, by hand
    153:    spike --> test: stage, by hand
    154:    spike --> plan: stage, by hand
    156:    spike --> ship: by hand
    157:    any_2 --> spike: by hand

### Call 99

Command:
    sed -n 20,60p docs/PROCESS.md
Exit: 0
Output:
      wfbuild --> test
      test -->|factory decisions| decide["/sdlc-factory:decide<br/>calls: config, ask<br/>writes: decisions.md"]
      decide --> wdecide["WAIT: /sdlc-factory:decide"]
      test --> ship["/sdlc:ship, stage: ship<br/>calls: config, preflight, vet, findings, base, resolve, ship, next-entry, sync<br/>checks: the gate, acceptance checks, review passes"]
      ship --> wship["WAIT: /sdlc:ship"]
      wship --> shipped["stage: shipped<br/>writes: findings.md, the change's commit"]
      test -->|factory batch| land["/sdlc-factory:land<br/>calls: config, train, land-check, accept, cases, sdlc-path, instruct<br/>ships and closes each change in a train, the gate at its tip"]
      land --> wland["WAIT: /sdlc-factory:land"]
      shipped --> close["/sdlc:close<br/>calls: config, close<br/>writes: the Close commit and its Sdlc trailers; mirrors to the tracker"]
      close --> wclose["WAIT: /sdlc:close"]
      wland --> landed["landed on the base branch"]
      intent -.->|away| autopilot["/sdlc-factory:autopilot<br/>calls: config, autopilot<br/>opens seeds, builds and lands them unattended, its calls its own"]
      autopilot --> wautopilot["WAIT: /sdlc-factory:autopilot"]
      wautopilot --> landed
      wclose --> landed
      wclose -.->|git.land is pr| proposed["a pull request, waiting on review<br/>GitHub merges it by rebase; a later close finishes the change"]
      proposed --> landed
      plan -.->|won't ship| drop["/sdlc:drop<br/>calls: config, drop, close<br/>writes: stage: dropped, the Drop commit<br/>(git.land is pr: none, its closed issue)"]
      drop --> wdrop["WAIT: /sdlc:drop"]
      status["/sdlc:status and /sdlc:dashboard<br/>calls: status, vet, board<br/>read-only"]

### Call 100

Command:
    sed -n 120,136p docs/PROCESS.md; sed -n 215,226p docs/FEATURES.md; sed -n 94,100p docs/FEATURES.md
Exit: 0
Output:
    - **`Sdlc-Lead`**: lead time from opened to close, and where it went, a factory change's ready-and-waiting split by what it waited on. Specified: `scripts/metrics.py`. Depends on: `change`.
    - **`Sdlc-Runtime`**: the Claude Code versions, models and plugin version the change ran on. Specified: `scripts/metrics.py`. Depends on: `change`.
    - **`Sdlc-Spec`**: where a Tier 2 spec failed: its requirement count, the spec-writer's model, revisions before the yes, drift after it, and the untestable requirements, escalations and restarts that cite one. Specified: `scripts/metrics.py
    - **`Sdlc-Use`**: what each kind of heavy factory step used of the machine: its runs, wall and CPU seconds, the share it was given, the slots it held and its peak memory. Specified: `scripts/metrics.py`. Depends on: `factory`.
    - **`Sdlc-Machine`**: the machine close ran on, standing for the change's: its cores, memory and architecture, and a class hashed from them, never its name, user or path; the retrospective splits its durations by class. Specified: `scripts/
    - **`Sdlc-Rework`**: rework within the change: stages re-entered, revises, failed checks, a factory run's rounds and decisions. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Stage`.
    - **`Sdlc-Review`**: what each review round found and how it was dealt with. Specified: `scripts/metrics.py`. Depends on: `finding`.
    - **`Sdlc-Happy`**: which stages the change passed straight through. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Stage`.
    - **`Sdlc-Spike`**: a spike's time, kept apart from rework. Specified: `scripts/metrics.py`. Depends on: `stage: spike`.
    - **`Sdlc-Base`**: where the change's branch started, so its size is all of its commits. Specified: `scripts/sdlc.py`. Depends on: `change`.
    - **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed; none on a local close. Specified: `docs
    - **`Sdlc-Counted`**: on a retrospective proposed through a pull request, the base commit its figures were counted to, which the next retrospective's window starts from, so what landed while it waited is counted next time; none on a local o
    ## Skills

    - **`/sdlc:intent`**: opens a change: interviews the person, drafts `intent.md`, and creates the change's number, branch and worktree after its WAIT. Specified: `skills/intent/SKILL.md`. Depends on: `intent.md`, `seed`.
    - **`/sdlc:spec`**: turns a Tier 2 intent into `spec.md`'s numbered requirements and design. Specified: `skills/spec/SKILL.md`. Depends on: `intent.md`, `spec.md`.
    - **`/sdlc:ship`**: runs the gate, reviews the diff in its passes, writes `findings.md`, and commits the change with its folder. Overlaps: `command:code-review` (unevaluated), `command:ship` (unevaluated), `command:steward` (unevaluated). S
    - **`/sdlc:close`**: lands a shipped change on the base branch, mirrors it to the tracker, removes its folder in a `Close` commit with its measured trailers, and cleans up. Overlaps: `command:ship` (unevaluated), `command:steward` (unevalua
    - **`/sdlc:drop`**: records why a change won't ship and closes it as a `Drop` commit that keeps the base branch's files, or, where `[git] land = "pr"`, with no commit: its closed issue is the record, and `refs/sdlc/dropped/<NNN-slug>` keeps

### Call 101

Command:
    grep -n "^- \*\*\`seed\`\*\*\|^- \*\*\`factory\`\*\*\|^- \*\*\`design notes\`\|notes\`\*\*" docs/FEATURES.md | head
Exit: 0
Output:
    55:- **`seed`**: an entry in the register, tagged `[idea]`, `[bug]` or `[nit]`: a change request no change has taken up yet. Specified: `docs/REFERENCE.md`. Depends on: `inbox.md`.
    75:- **`filed notes`**: the design notes of an idea or bug with more to it than its entry says, drafted by `/sdlc:idea` or `/sdlc:bug` when it is filed, shown in the filing question, and kept in `.sdlc/reports/notes/<id>.md` in the main che
    83:- **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (unevaluated). Specified: `plugins/factory/README.md`. Depends on: `chan

### Call 102

Command:
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -10
Exit: 0
Output:
    15 passed in 1.47s

### Call 103

Command:
    grep -n "^#\|sdlc-factory:instruct\|reports/seeds\|machine-use.jsonl\|runs/costs" plugins/factory/README.md | head -80
Exit: 0
Output:
    1451:# exit = 75                                # the check's exit code meaning busy: unset, nothing
    1465:# redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
    1472:# code = "haiku"
    1476:# builder = "high"                         # keys: every role, autopilot-planner, intent-writer,
    1477:# sensitive-builder = "xhigh"              # sensitive-builder (a Tier 2 on [review] sensitive)
    1478:# fable = "high"                           # and fable (any session on Fable)
    1486:# probe = "sh scripts/can-land.sh {checkout} {base}"  # your check of each change before the
    1491:# enabled = true                           # off until set: autopilot refuses to begin
    1496:# guards = [".sdlc/SDLC.md"]               # paths it never lands a change touching; unset, the
    1522:# serve = "npm run dev -- --port {port}"   # the dev server, on the port shots picks
    1525:# paths = ["web/", "src/components/"]      # the paths that count as UI
    1526:# shoot = "npx playwright screenshot --viewport-size '{width}, {height}' {url} {out}"
    1529:# fixture = "fixtures/demo"                # data in the checkout serve is given, as {fixture}
    1567:## Autopilot
    1702:### Why these defaults
    1706:`runs/costs.jsonl` for the models, its `reviews/` for what each round and each landing round kept):
    1729:## Mechanism
    1867:### What sdlc reads and writes of the factory's
    1915:- **A seed group's private folder**, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards
    1929:## License

### Call 104

Command:
    sed -n 160,185p plugins/factory/README.md; sed -n 1310,1335p plugins/factory/README.md; sed -n 1375,1428p plugins/factory/README.md; sed -n 1867,1930p plugins/factory/README.md
Exit: 0
Output:
    - **The supervisor ledger in the git common dir** (`SUPERVISOR_LEDGER`), for `status`'s and the
      board's *Your instructions* (`instructions()`, 434).
    - **Autopilot's state and run lock in the git common dir** (`AUTOPILOT_STATE`,
      `AUTOPILOT_RUN_LOCK`) and its run's report folder, `.sdlc/reports/autopilot/<id>/` (its costs,
      `escalations.md` and `summary.md`), for the board's band (`autopilot_band()`).
    - **A seed group's private folder**, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards
      (`seed_drafts()`).
    - **The design notes**, at `run_records.py`'s two paths. The ones kept when a seed is filed,
      `.sdlc/reports/notes/<id>.md` in the main checkout, are core's: the factory's `seed` reads them
      and its `open-seed` removes them. With the register on GitHub issues they are a comment on the
      seed's issue instead, which `seed` reads through `sdlc.py entries --notes` and nothing removes.
      A change's, `.sdlc/reports/notes.md` in its worktree, are written by `open-seed` or by core's
      `take-notes`, read by the spec-writer, and put back by core's `drop` for each seed the register
      still holds (on GitHub issues, its issue still holds them, so none is put back).
    - **The base branch's `[ui]` and the screenshot sets** under `.sdlc/reports/shots/<change>/`, for
      ship's UI review (`_ui_at()`, `_current_shots()`).
    - **Its skill folders' names and `factory.py`'s `@command` names**, as text, for the
      retrospective's `surface` (`COMMAND_RE`).

    ## License

### Call 105

Command:
    grep -n "Sdlc-Spike\|^### \|^## \|branch-figures\|\.claude/worktrees/NNN\|worktrees/NNN-slug" docs/REFERENCE.md | sed -n 1,200p | grep -n -i "spike\|worktree\|metrics\|trailer\|branch-figures" | head -20
Exit: 0
Output:
    15:1125:## `.sdlc/work/` and worktrees
    16:1137:its own worktree (`.claude/worktrees/NNN-slug`), so the session working on it writes its artifacts
    20:2011:is named for, and makes the worktree at `.claude/worktrees/NNN-slug`, where every later step finds
    27:3095:## Metrics
    28:3341:`Sdlc-Spike`, never as rework.

### Call 106

Command:
    sed -n 1134,1142p docs/REFERENCE.md; sed -n 3330,3345p docs/REFERENCE.md; grep -n "metrics.transcripts\|Sdlc-Use" docs/REFERENCE.md | head -5
Exit: 0
Output:
    `gate_fail`, the red attempts of the factory's script gate, which runs `[commands] check` (on a
    build round, `round_check` when set, `round_remote` first when set too and it pays) from the base
    branch's `.sdlc/config.toml` on each build
    before its review, and `check` on every change a landing gates (`land_remote` first when set and
    it pays),
    absent for a run with no gate
    file and read as unknown). The spec edits are read from the session transcripts, so a spec that a
    factory agent or a landing from before the patch round fixed counts none there; `Sdlc-Spec` measures that from git. Exploration
    you mean to throw
    away goes under `stage: spike`, which owes no artifact; its cost is reported apart as
    `Sdlc-Spike`, never as rework.

    The bugs a change fixes are recorded too, one `Sdlc-Fixes: <id> severity=<w> reported=<date>
    introduced_by=<NNN-slug|unknown> paths=<p1>,<p2>|unknown` line each, from its intent's `fixes:`
    and the entry as the branch last held it (a line from before `paths=` reads as paths unknown); a bug
    2540:  (`no transcripts for this repo`, `metrics.transcripts is off`). `process.response` gives the
    2696:`metrics.transcripts` off) is `recorded: false`, counted in `unrecorded` with its reason in `why`,
    3101:(`metrics.transcripts = false` turns it off). Per stage it records four clocks:
    3426:commit (never a dropped one's or one built by hand): `Sdlc-Use: <step> runs=<n> wall=<s>
    3440:slot-free read adds a `command` row (`Sdlc-Use: command`) and a UI review's screenshots a `shots` row, a round gate's

### Call 107

Command:
    sed -n 175,186p guide/process.md
Exit: 0
Output:
    depends_on:        # optional: the open changes this one waits on, by id, e.g. [003]
    dropped_at:        # stamped by /sdlc:drop: the stage a dropped change reached
    ```

    **`stage: spike`: trying something to throw away.** Set it from any stage to explore (a library, a
    shape, whether something is possible at all), and set the stage you left when you're done. A spike
    owes no artifact, and `/sdlc:close` reports its cost apart (`Sdlc-Spike`), never as rework: a
    change that chose to learn first shouldn't look worse than one that guessed.

    **`intent.md`: why.** Problem · Outcome · Affected · Constraints · Open questions (+ **Approach**
    for Tier 1). Write the problem as a problem, not a solution in disguise: *"the report page takes
    forty seconds to load"*, not *"add a cache"*. An intent with unresolved open questions is

### Call 108

Command:
    git diff --stat .sdlc/setup.json; uv run --quiet --script scripts/sdlc.py drift 2>&1 | tail -15
Exit: 0
Output:
              "## Outcomes",
              "## Bets",
              "## Horizon"
            ],
            "own": [
              "## Principles",
              "## Principles > - **The saddle, not the steering.**",
              "## Principles > - **Facts and tools over instructions.**",
              "## Principles > - **Claude Code's own first.**",
              "## Principles > - **Delete before adding.**"
            ]
          }
        }
      }
    }

### Call 109

Command:
    git stash list | head -0; uv run --quiet --script scripts/sdlc.py drift > /tmp/drift-before.json 2>&1; python3 -c "
    import json; d=json.load(open('/tmp/drift-before.json'))
    def walk(x,p=''):
        if isinstance(x,dict):
            for k,v in x.items(): walk(v,p+'/'+k)
        elif isinstance(x,list) and x and p.split('/')[-1] in ('pending','changed','proposed','drift'): print(p, x[:3])
    walk(d)
    print(list(d.keys()))
    "
Exit: 0
Output:
    head: illegal line count -- 0
    ['base', 'version', 'breaking', 'refresh', 'report', 'docs']

### Call 110

Command:
    cat check.sh | head -40; grep -rn "def test.*drift" tests/test_defaults.py | head -5
Exit: 0
Output:
    # format check and pytest there; its 0 leaves only the validates to run here, and any other exit
    # is this one's, run nothing after it: 75 (the remote couldn't run) hands the gate back, which
    # the factory then runs here as the local command on a gate's share, and a person by hand. The
    # factory's gate record names the remote that decided an attempt on its `Remote:` line.
    # `--round --remote` is this repo's `[commands] round_remote` (567), `tests/remote_gate.py run`,
    # `pytest --round` there, handed back to `round_check`, `./check.sh --round`. `--remote` alone is
    # its `land_remote` (572), `run --full`, the whole of pytest across the runners' shards, handed
    # back to `check`, `./check.sh`. `--failed --remote` is its `bisect_remote` (572): it asks
    # `tests/failed_gate.py` first, as `--failed` does; with ids it runs `run --failed`, those ids
    # alone on the runners, and returns its exit with no other step; with none, every step a plain
    # `--remote` runs; 75 is handed back to `bisect_check`, `./check.sh --failed`. With the round
    # gates and the landing's remote, nothing runs the whole suite on macOS before a change lands
    # unless a remote can't run. Any other argument is refused before a step runs.
    round=()
    rest=false
    failed=false
    remote=false
    case "$#:${1-}:${2-}" in
      0::) ;;
    tests/test_defaults.py:375:def test_drift_lines_name_each_fix() -> None:

### Call 111

Command:
    grep -rn "drift" tests/test_defaults.py | grep "def test" | head; grep -n "setup.json\|guide_hash\|record\b" tests/test_defaults.py | head -10
Exit: 0
Output:
    tests/test_defaults.py:375:def test_drift_lines_name_each_fix() -> None:
    331:# What `sdlc.py record` clears, by drift class: it makes each default block the new base, re-lists
    338:RECORD = "`uv run --quiet --script scripts/sdlc.py record`"
    342:    """A line per entry `drift` reports, each with what fixes it, and whether any needs `record`."""
    344:    lines, needs_record = [], False
    350:            fix, needs_record = "record", True
    354:    return lines, needs_record
    358:    """`.sdlc/setup.json` holds the defaults this repo was last set up from. A change that edits
    359:    `defaults/` and doesn't rerun `record` leaves drift for a later change to trip over at close;
    360:    after a fresh record, `drift` reports nothing at all."""
    362:    assert found["base"] == "manifest", f".sdlc/setup.json is missing or won't parse: run {RECORD}"

### Call 112

Command:
    sed -n 356,375p tests/test_defaults.py; uv run --group dev pytest -q tests/test_defaults.py -k "record or drift" 2>&1 | tail -3
Exit: 0
Output:
        `defaults/` and doesn't rerun `record` leaves drift for a later change to trip over at close;
        after a fresh record, `drift` reports nothing at all."""
        found = sdlc.drift(ROOT)
        assert found["base"] == "manifest", f".sdlc/setup.json is missing or won't parse: run {RECORD}"
        lines, needs_record = _drift_lines(found)
        advice = (
            f"; for each `record` line, bring .sdlc/ in step with defaults/, then run {RECORD} from "
            "this checkout"
            if needs_record
            else ""
        )
        assert not lines, (
            "this repo's setup has drifted from defaults/" + advice + "\n  " + "\n  ".join(lines)
        )


    def test_drift_lines_name_each_fix() -> None:
    =========================== short test summary info ============================
    FAILED tests/test_defaults.py::test_this_repos_setup_record_is_current - Asse...
    1 failed, 1 passed, 127 deselected in 0.07s

### Call 113

Command:
    uv run --quiet --script scripts/sdlc.py record 2>&1 | tail -3; git status --short; uv run --group dev pytest -q tests/test_defaults.py 2>&1 | tail -1
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 2.2.0, 3 doc(s))
     M .sdlc/setup.json
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M guide/process.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/closing.py
     M scripts/metrics.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_factory_seed.py
     M tests/test_metrics.py
     M tests/test_skills.py
    ?? .sdlc/work/584-spike-on-a-seed/
    ?? plugins/factory/skills/spike/
    ?? tests/test_factory_spike.py
    129 passed in 0.38s

### Call 114

Command:
    git grep -n -i "the ten\b\|Ten, each\|ten named\|outside the ten\|ten exceptions\|ten writes" -- AGENTS.md docs README.md plugins guide .sdlc/*.md | head; git grep -n "\`decide\` and \`instruct\`\|decide and instruct\|\`decide\`, \`instruct\`" -- AGENTS.md docs README.md plugins guide | head
Exit: 0
Output:
    AGENTS.md:128:**Writes before a WAIT.** Ten, each a named exception to confirm-before-writing whose docstring
    AGENTS.md:263:(`REGISTER_CACHE`, 558) are the five writes made with no WAIT outside the ten above, since each is
    README.md:135:an `After: <id>` line to make it wait for another, and status's **Next up** puts forward the ten to
    docs/REFERENCE.md:2633:`hotspots` (the ten files the most changes touched, with the lines changed and the file's size)
    docs/REFERENCE.md:2636:one window is too few to show structure. `largest` is the ten largest text files and `totals` each
    docs/REFERENCE.md:2670:counts, the total `seconds`, the `median`, the ten `slowest` with each one's share of the total,
    plugins/factory/scripts/evidence.py:15:appended, never rewritten, each call's command, its real exit (`Exit: none (<why>)` when it has
    plugins/factory/scripts/evidence.py:175:# appended, never rewritten, each version vouched for in the records ledger before it is written.
    AGENTS.md:357:  the factory's `build`, `eval`, `review`, `land`, `decide` and `instruct`) have exactly one heading

### Call 115

Command:
    sed -n 128,140p AGENTS.md; sed -n 258,266p AGENTS.md; sed -n 353,360p AGENTS.md; git grep -n "Writes before a WAIT\|writes before a WAIT\|before a WAIT" -- docs .sdlc/*.md plugins/factory/README.md | head
Exit: 0
Output:
    `main` into the branch, which close would put on `main`'s first-parent line, where
    `closed_changes()` walks.

    `startup`, which only advises, never updates, and reaches the network at most once a day
    (`scripts/updates.py`'s docstring). Its cache (`UPDATE_CACHE`), the base branch's CI reading
    (`CI_CACHE`, `scripts/ci_reading.py`), each proposed change's pull request as GitHub has it
    (`PR_CACHE`, `scripts/pr_reading.py`), ship's marker of the step a ship by hand is at, holding its
    review rounds (`SHIP_MARKER`, `shipping_of()`), and the issues register's reading
    (`REGISTER_CACHE`, 558) are the five writes made with no WAIT outside the ten above, since each is
    state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
    keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. The
    factory makes one more, `land-check --asking`'s record of what the landing question shows
    - **Skills** (`tests/test_skills.py`): `name` in frontmatter equals the directory name; the
      description is >80 chars and says when *not* to use it; `disable-model-invocation: true` and
      `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
      `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, `review-pr`, and
      the factory's `build`, `eval`, `review`, `land`, `decide` and `instruct`) have exactly one heading
      containing
      `WAIT`, in `SKILL.md`, which asks its literal question in an `AskUserQuestion` dialog (2–4
      answers, publish's and review-pr's `no` first, only a chosen yes approves), its yes options

### Call 116

Command:
    sed -n 136,141p AGENTS.md; sed -n 264,266p AGENTS.md; sed -n 358,360p AGENTS.md; awk 'length > 100 {print FILENAME": "FNR": "length}' AGENTS.md
Exit: 0
Output:
    (`cmd_start()`, `spend_hold()`); autopilot's ranking, `RANKING_FILE` (`preview()`,
    `begin_ranking()`); and `/sdlc-factory:spike`'s throwaway checkout of the base branch, its branch
    and its ignored state in `.sdlc/reports/spikes/<id>/`, removed on every way out, a no included,
    while the notes its question approves wait for the yes (`cmd_spike()`). Never a stash (the stack is shared across worktrees), and never a merge of
    `main` into the branch, which close would put on `main`'s first-parent line, where
    `closed_changes()` walks.
    review rounds (`SHIP_MARKER`, `shipping_of()`), and the issues register's reading
    (`REGISTER_CACHE`, 558) are the five writes made with no WAIT outside the eleven above, since each is
    state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
      `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, `review-pr`, and
      the factory's `build`, `eval`, `review`, `land`, `decide`, `instruct` and `spike`) have exactly one heading
      containing
    AGENTS.md: 12: 103
    AGENTS.md: 139: 146
    AGENTS.md: 265: 101
    AGENTS.md: 359: 109

### Call 117

Command:
    sed -n 355,372p AGENTS.md; git diff --stat; git show HEAD:AGENTS.md | sed -n 355,370p
Exit: 0
Output:
     tests/test_factory_seed.py         |  60 +++++
     tests/test_metrics.py              | 160 ++++++++++++
     tests/test_skills.py               |   9 +-
     15 files changed, 976 insertions(+), 34 deletions(-)
      `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
      `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, `review-pr`, and
      the factory's `build`, `eval`, `review`, `land`, `decide` and `instruct`) have exactly one heading
      containing
      `WAIT`, in `SKILL.md`, which asks its literal question in an `AskUserQuestion` dialog (2–4
      answers, publish's and review-pr's `no` first, only a chosen yes approves), its yes options
      carrying what the yes writes as their `preview` (cut past 40 lines to its approving part, naming
      where the rest is;
      the script's own text where a script renders it, as `preflight --preview`, `start`'s and
      `agent`'s `preview` and `land-check`'s `preview`), and as text, right after the preview's text,
      where none can be shown (`test_every_wait_asks_in_a_dialog`,
      `test_every_wait_names_its_preview`); where the script gives `details` beside its `question`,
      the dialog offers `show the details`, which prints them and asks again, approving nothing;
      metrics read a dialog's answer in the WAIT's span as the approval. A skill's side files (any
      other `*.md` in its folder) are part of it: `SKILL.md` names each, none holds frontmatter, a
      WAIT, a commit or `sdlc.py ship`, and the rules below cover their commands too. Every call to a

### Call 118

Command:
    sed -n 363,376p AGENTS.md
Exit: 0
Output:
      its approving part, naming where the rest is; the script's own text where a script renders it, as `preflight --preview`, `start`'s and
      `agent`'s `preview` and `land-check`'s `preview`), and as text, right after the preview's text,
      where none can be shown (`test_every_wait_asks_in_a_dialog`,
      `test_every_wait_names_its_preview`); where the script gives `details` beside its `question`,
      the dialog offers `show the details`, which prints them and asks again, approving nothing;
      metrics read a dialog's answer in the WAIT's span as the approval. A skill's side files (any
      other `*.md` in its folder) are part of it: `SKILL.md` names each, none holds frontmatter, a
      WAIT, a commit or `sdlc.py ship`, and the rules below cover their commands too. Every call to a
      script is literally
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/<script>`, never a host interpreter,
      where `<script>` is the plugin's own: `sdlc.py`, or `factory.py` for `sdlc-factory`. Each skill
      must run its script's `config` and name the config keys listed in `READS_CONFIG`.
    - **Only the named steps push** (`tests/test_skills.py::test_only_the_named_steps_push`): no
      skill has a `push` rule or runs `git push`; the core's two git pushes are in `closing.py`.

### Call 119

Command:
    grep -n "sdlc-factory:spike\|reports/spikes\|runs/spike.jsonl\|branch-figures" plugins/factory/README.md docs/REFERENCE.md guide/process.md AGENTS.md | cut -c1-160; grep -n "seed_kept" docs/REFERENCE.md docs/FEATURES.md | cut -c1-120
Exit: 0
Output:
    plugins/factory/README.md:178:- **`/sdlc-factory:spike <register id> [question]`**, from the main checkout, in a session of its
    plugins/factory/README.md:189:  minutes from the transcripts on its branch (`sdlc.py branch-figures`) and removes the checkout
    plugins/factory/README.md:1346:  runs/spike.jsonl              each spike run on the change's seeds before it existed, a row
    plugins/factory/README.md:1347:                                open-seed carried from .sdlc/reports/spikes/<id>/: seed, started,
    plugins/factory/README.md:1425:A spike on a seed (`/sdlc-factory:spike`) keeps its state beside them, ignored too, and only its
    plugins/factory/README.md:1426:record outlives its end, until `open-seed` carries it into the change's `runs/spike.jsonl`:
    plugins/factory/README.md:1429:.sdlc/reports/spikes/<id>/
    plugins/factory/README.md:1962:- **A change's spike rows**, `runs/spike.jsonl` on its branch, which close reads through
    plugins/factory/README.md:1963:  `run_records.spike_rows()` into `Sdlc-Spike`'s seed keys (584); and `sdlc.py branch-figures`,
    docs/REFERENCE.md:3344:(`/sdlc-factory:spike`) is costed at its end by `sdlc.py branch-figures <branch> --since <time>`,
    docs/REFERENCE.md:3347:the branch). The factory carries each row into the change's `runs/spike.jsonl`, and close adds to
    guide/process.md:183:taken yet gets its spike with the factory's `/sdlc-factory:spike`, which appends what it showed to
    AGENTS.md:137:`begin_ranking()`); and `/sdlc-factory:spike`'s throwaway checkout of the base branch, its branch
    AGENTS.md:138:and its ignored state in `.sdlc/reports/spikes/<id>/`, removed on every way out, a no included,
    docs/REFERENCE.md:3348:`Sdlc-Spike`, after the change's own keys, `seed=<rows> seed_kept=<rows kept>` and, summed over t
    docs/FEATURES.md:224:- **`Sdlc-Spike`**: a spike's time, kept apart from rework: the change's own `stage: spike`, and af

### Call 120

Command:
    cat .sdlc/work/584-spike-on-a-seed/spec.md | grep -n "R17\|documented" | cut -c1-400; ls .sdlc/work/584-spike-on-a-seed/
Exit: 0
Output:
    177:R17. The docs say it, each in the change. `docs/FEATURES.md` and `docs/PROCESS.md` name the skill
    179:rest is checked by the `checks.md` section *The spike is documented*:
    304:  `--agent` sessions keep the Workflow tool isn't documented. An interactive session the person
    343:uv run --group dev pytest tests/test_skills.py tests/test_feature_map.py -q        # R1, R17
    intent.md
    plan.md
    runs
    spec.md

### Call 121

Command:
    sed -n 175,200p .sdlc/work/584-spike-on-a-seed/spec.md
Exit: 0
Output:
      `runs/spike.jsonl` in the change folder's listing, and *What sdlc reads and writes of the
      factory's*;
    - `docs/REFERENCE.md`: `Sdlc-Spike`'s keys and `sdlc.py branch-figures`;
    - `guide/process.md`'s `stage: spike` paragraph, one sentence naming the seed's spike, with
      `sdlc.py record` run so `drift` stays clean;
    - `AGENTS.md`'s *Writes before a WAIT* (the new exception, the count one more) and its list of
      factory skills that write.

    ## Design

    **One session, end to end.** The person opens a session of its own in the main checkout. They
    start it with `claude --effort ultracode` when they want workflows; that is their opt-in, and
    nothing in the plugin sets it. Then they type `/sdlc-factory:spike <id> [question]`. The skill's
    steps:

    0. `factory.py config`, then `factory.py spike <id>` (R3). A refusal is said as printed. `ending`
       goes straight to step 4 with the answer it holds, asking nothing, as a close resumes.
    1. `factory.py spike <id> --begin` (R4, R5). This is the named write before the WAIT: a throwaway
       checkout of the base as it is, ignored, removed on every way out. It decides nothing the yes
       hasn't seen. Then `EnterWorktree` with `path` set to the printed worktree, as `/sdlc:intent`

### Call 122

Command:
    grep -n "^\*\*Writes before a WAIT" -A1 AGENTS.md; grep -n "def cmd_drift" -A30 scripts/sdlc.py | grep -n "exit\|return" | head
Exit: 0
Output:
    128:**Writes before a WAIT.** Eleven, each a named exception to confirm-before-writing whose docstring
    129-says why it decides nothing the yes hasn't seen: ship's `base` and `resolve`, which move only the
    3:15297-    return 0
    8:15302-    return cmd_drift(root)
    15:15309-    return bool(found["breaking"] or found["refresh"] or found["report"])
    23:15317-        return None
    24:15318-    return record_said(home, load_config(home)[0]["git"]["base"], "setup")

### Call 123

Command:
    uv run --quiet --script scripts/sdlc.py accept 584 2>&1 | tail -20; git status --short | head -30
Exit: 0
Output:
      "warnings": []
    }
     M .sdlc/setup.json
     M AGENTS.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M guide/process.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/closing.py
     M scripts/metrics.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_factory_seed.py
     M tests/test_metrics.py
     M tests/test_skills.py
    ?? .sdlc/work/584-spike-on-a-seed/
    ?? plugins/factory/skills/spike/
    ?? tests/test_factory_spike.py

### Call 124

Command:
    sed -n 15270,15303p scripts/sdlc.py
Exit: 0
Output:
        out["breaking"] += [
            {
                "what": "doc",
                "where": f"docs.product ({cfg['docs']['product']})",
                "detail": problem,
                "fix": "fix the outcome lines",
            }
            for problem in (product or {"problems": []})["problems"]
        ]
        return out


    def cmd_drift(root: Path) -> int:
        print(json.dumps(drift(root), indent=2, ensure_ascii=False))
        return 0


    @command("drift", "what changed under this repo's setup since it ran, as JSON; writes nothing")
    def cli_drift(root: Path, home: Path, args) -> int:
        return cmd_drift(root)

### Call 125

Command:
    grep -n "" .sdlc/work/584-spike-on-a-seed/plan.md | grep -n "test_factory_spike\|test_factory_seed\|R14\|R15\|R17\|PROCESS\|setup.json\|^[0-9]*:## \|test_skills\|checks.md" | cut -c1-200
Exit: 0
Output:
    15:15:## Files to change
    31:31:  `run_records.joined_notes()`. `cmd_seed()` refuses an id with a spike (R14); `cmd_open_seed()`
    32:32:  carries the rows (R15). Module docstring names `spike`'s writes.
    34:34:- `tests/test_factory_spike.py` (new): R2–R12, R14, R15.
    36:36:- `tests/test_factory_seed.py`: R14; `NOTES_CODE` gains the spike's notes functions.
    37:37:- `tests/test_skills.py`: `GATED`, `READS_CONFIG`, `PREVIEW_NAMES`, `test_skills_were_found`.
    38:38:- `docs/FEATURES.md`, `docs/PROCESS.md`: the skill and the `Sdlc-Spike` seed keys (R17).
    40:40:  `AGENTS.md`: R17's prose; `.sdlc/work/584-spike-on-a-seed/checks.md` (new): *The spike is
    43:43:## Work order
    54:54:7. **Seed and open-seed** (R14, R15).
    56:56:9. **Docs** (R17): feature map, process map, README, REFERENCE, guide (+ record), AGENTS.md,
    57:57:   `checks.md`.
    59:59:## Tests
    61:61:- R1: `tests/test_skills.py` (`GATED`, `PREVIEW_NAMES`, `READS_CONFIG`, found set) over the new
    77:77:- R14: `tests/test_factory_seed.py::test_seed_refuses_a_seed_with_a_spike`.
    78:78:- R15: `test_open_seed_carries_spike_rows_once`.
    81:81:- R17: `tests/test_feature_map.py`; `checks.md` *The spike is documented*.
    83:83:## Rollback

### Call 126

Command:
    sed -n 28,42p .sdlc/work/584-spike-on-a-seed/plan.md; sed -n 59,90p .sdlc/work/584-spike-on-a-seed/plan.md
Exit: 0
Output:
    - R9: `test_spike_end_appends_once_however_it_stops` (stopped after each step in turn), and the
      findings-changed refusal.
    - R10: `test_spike_discard_leaves_the_notes`.
    - R11: `test_spike_end_keeps_a_branch_with_a_commit`, `test_spike_end_on_a_closed_seed`.
    - R12: `test_a_spike_row_holds_only_names_and_numbers`.
    - R13: `tests/test_metrics.py::test_branch_figures_*` (mid-session move, sub-agent, earlier spike).
    - R14: `tests/test_factory_seed.py::test_seed_refuses_a_seed_with_a_spike`.
    - R15: `test_open_seed_carries_spike_rows_once`.
    - R16: `tests/test_metrics.py::test_spike_seed_keys_*`; `test_a_change_without_a_spike_reports_none`
      kept; a closing test over a branch's rows.
    - R17: `tests/test_feature_map.py`; `checks.md` *The spike is documented*.

    ## Rollback

    `git revert` undoes the code and docs. Not covered: a spike's worktree, branch and
    `.sdlc/reports/spikes/<id>/` left standing on a host when the revert lands (remove with
    `git worktree remove --force .claude/worktrees/spike-<id>`, `git branch -d sdlc-spike/<id>` and
    `rm -r .sdlc/reports/spikes/<id>`); `From a spike` sections already appended to a seed's filed
    notes stay (they are prose a person may delete by hand); `Sdlc-Spike` `seed*` keys already on
    `Close` commits stay in history, read by nothing after the revert.

### Call 127

Command:
    grep -n "^def test_" tests/test_factory_spike.py | cut -d'(' -f1; git diff tests/test_metrics.py tests/test_factory_seed.py tests/test_skills.py | grep "^+def test_"
Exit: 0
Output:
    434:def test_spike_end_appends_the_section_and_cleans_up
    457:def test_spike_end_finishes_once_however_it_stopped
    483:def test_spike_end_refuses_findings_changed_since_the_question
    496:def test_spike_discard_leaves_the_notes
    509:def test_spike_end_keeps_a_branch_with_a_commit
    534:def test_spike_end_on_a_seed_no_longer_open
    548:def test_a_spike_row_holds_only_names_and_numbers
    584:def test_the_spike_starts_no_session
    596:def test_spike_runs_only_git_and_sdlc
    629:def test_spike_runs_through_the_cli
    +def test_seed_refuses_a_seed_with_a_spike(tmp_path, capsys) -> None:
    +def test_open_seed_carries_a_seeds_spike_rows_once(tmp_path, capsys, monkeypatch) -> None:
    +def test_branch_figures_count_a_session_from_where_it_moves_onto_the_branch(tmp_path) -> None:
    +def test_branch_figures_count_a_sub_agent_of_a_counted_session(tmp_path) -> None:
    +def test_branch_figures_leave_out_an_earlier_spike_on_the_same_branch(tmp_path) -> None:
    +def test_a_seeds_spikes_alone_give_the_seed_keys_from_history() -> None:
    +def test_a_seeds_spikes_follow_the_changes_own_spike_keys() -> None:
    +def test_no_seed_rows_change_nothing() -> None:
    +def test_close_reports_a_seeds_spikes_from_the_branch(tmp_path: Path, monkeypatch) -> None:
    +def test_branch_figures_command_reads_this_repos_transcripts(

### Call 128

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/584-spike-on-a-seed/plan.md")
    t = p.read_text()
    old_files = t[t.index("- `tests/test_factory_spike.py` (new): R2–R12, R14, R15."):t.index("## Work order")]
    new_files = """- `tests/test_factory_spike.py` (new): R2–R12.
    - `tests/test_metrics.py`: R13 (`branch_figures`, the `branch-figures` command), R16
      (`spike(seeded=)`, close's reading of the branch's rows).
    - `tests/test_factory_seed.py`: R14, R15 (beside the open-seed helpers they reuse, rather than in
      the spike's file as first planned); `NOTES_CODE` gains `_spike_brief`, `_spike_question` and
      `_spike_append`, the spike's readers and writer of the notes.
    - `tests/test_skills.py`: `GATED`, `READS_CONFIG`, `PREVIEW_NAMES`, `test_skills_were_found`, and
      `test_only_close_and_drop_leave_the_worktree` lets the spike leave its own throwaway checkout
      (R1 has it exit its worktree).
    - `docs/FEATURES.md`, `docs/PROCESS.md`: the skill and the `Sdlc-Spike` seed keys (R17).
    - `plugins/factory/README.md`, `docs/REFERENCE.md`, `guide/process.md` (+ `sdlc.py record`, which
      rewrites `.sdlc/setup.json`), `AGENTS.md`: R17's prose; `.sdlc/work/584-spike-on-a-seed/checks.md`
      (new): *The spike is documented*.

    """
    t = t.replace(old_files, new_files)
    old_tests = t[t.index("- R3: `test_spike_state"):t.index("## Rollback")]
    new_tests = """- R3: `test_spike_state_reads_none_open_and_ending`.
    - R4: `test_spike_begin_refuses_each_case_writing_nothing` (parametrised).
    - R5: `test_spike_begin_makes_the_worktree_on_the_base_tip_and_resumes`.
    - R6: `test_a_standing_spike_is_never_a_change`, `test_status_shows_a_spikes_ticket`.
    - R7: `test_spike_check_holds_the_pool_and_writes_no_record`,
      `test_spike_check_refuses_without_a_spike_or_a_check`.
    - R8: `test_spike_question_previews_the_section_as_appended`,
      `test_spike_question_with_empty_findings_offers_only_an_end`,
      `test_spike_question_refuses_a_heading_outside_a_fence`,
      `test_spike_question_refuses_with_no_open_spike`.
    - R9: `test_spike_end_appends_the_section_and_cleans_up`,
      `test_spike_end_finishes_once_however_it_stopped` (stopped after each step in turn), and
      `test_spike_end_refuses_findings_changed_since_the_question`.
    - R10: `test_spike_discard_leaves_the_notes`.
    - R11: `test_spike_end_keeps_a_branch_with_a_commit`, `test_spike_end_on_a_seed_no_longer_open`.
    - R12: `test_a_spike_row_holds_only_names_and_numbers`.
    - R13: `tests/test_metrics.py::test_branch_figures_*` (mid-session move, sub-agent, earlier spike,
      and the command over this repo's transcripts).
    - R14: `tests/test_factory_seed.py::test_seed_refuses_a_seed_with_a_spike`.
    - R15: `tests/test_factory_seed.py::test_open_seed_carries_a_seeds_spike_rows_once`.
    - R16: `tests/test_metrics.py::test_a_seeds_spikes_*`, `test_no_seed_rows_change_nothing`,
      `test_close_reports_a_seeds_spikes_from_the_branch`; `test_a_change_without_a_spike_reports_none`
      kept.
    - R17: `tests/test_feature_map.py`; `checks.md` *The spike is documented*.
    - The CLI: `test_spike_runs_through_the_cli` (the exclusive modes, `--discard` only with `--end`).

    """
    t = t.replace(old_tests, new_tests)
    p.write_text(t, newline="\n")
    EOF
    grep -n "R2:" -A2 .sdlc/work/584-spike-on-a-seed/plan.md
Exit: 0
Output:
    68:- R2: `test_the_spike_starts_no_session` (skill text, rules) and
    69-  `test_spike_runs_only_git_and_sdlc` (every subprocess argv through begin, question, end, check).
    70-- R3: `test_spike_state_reads_none_open_and_ending`.

### Call 129

Command:
    awk 'NR<200' plugins/factory/scripts/factory.py | grep -n "spike\|open-seed\|writes only" | head; git grep -n "instruct" -- README.md docs plugins/factory/README.md .sdlc/PRODUCT.md docs/CONTRIBUTING.md | grep -v "spike" | grep -i "decide\|skills\|eight\|seven\|nine" | cut -c1-200
Exit: 0
Output:
    27:    uv run --script factory.py open-seed 2026-12-04-34
    50:Every command prints JSON and writes only where its name says: `decisions` to `decisions.md`,
    65:it showed, `shown`; after the yes, `open-seed` runs `sdlc.py new` and `sync`, writes the change's
    docs/FEATURES.md:87:- **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: its goal, the reads that start ea
    docs/FEATURES.md:101:- **`/sdlc:status`**: reports the person's ranked instructions, where every open change stands and their next steps, numbered, each with its command; with the factory enabled, its
    docs/FEATURES.md:122:- **`/sdlc-factory:instruct`**: records what the person says about the factory's queue as one line of the supervisor ledger, or renames, re-ranks, re-checks or closes a line, each
    docs/REFERENCE.md:574:  decides, never the pull request's, and what the pull request says is never an instruction. The UI,

### Call 130

Command:
    sed -n 48,80p plugins/factory/scripts/factory.py
Exit: 0
Output:
    questions to `runs/spec-questions.md`, never to `spec.md`), and its id and figures under `runs/`.
    A seed's commands write only its private folder, `.sdlc/reports/seeds/<id>/`, before the yes:
    `seed` its `entry.md` (`--discard` removes the folder), `agent <id> --task spec` the scaffold
    `spec.md` and the spec-writer's run under `runs/`, and `start <id> --for build` the hashes of what
    it showed, `shown`; after the yes, `open-seed` runs `sdlc.py new` and `sync`, writes the change's
    `intent.md` and `runs/spec-draft.md`, moves the run's records into its folder and removes the
    seed's (261).
    The landing's commands (`land`, `land --close`, `resolve`, `gate --land`, `agent` on a landing
    task, `train --eject` and `--stop`, and `land-verdicts --record` on a stop) each write the step
    they take to `runs/land-step.md` (`_record_land()`), for the board's landing track; `land --close`
    and `--eject` write the change's place in its train to `runs/land-train.md`.
    Nothing is written outside the change's folder, and nothing under `.git/`, but by the landing and
    `fresh`: `land` commits the change's own branch, the train (`train`, `resolve --onto`, `land
    --close`) rebases it, puts it back (`--eject`, `--stop`) and keeps its state in
    `sdlc-factory-train.json` in the git common dir, and `sdlc.py close` lands it; `train --run`
    takes the train's steps itself through those same commands, holding a lock on
    `sdlc-factory-train-run.lock` in the git common dir while it runs, and `train --cancel` writes
    `sdlc-factory-train.cancel` beside it, which the loop removes; `fresh`, before a
    run, moves the change's own branch onto the base through `sdlc.py base` and `resolve`, and
    commits nothing that stays. `gate` also holds a lock on a slot file,

### Call 131

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    245 |     assert Path(out["worktree"]).resolve() == tree.resolve() and tree.is_dir()
    246 |     assert (out["branch"], out["base"], out["resumed"]) == (BRANCH, tip, False)
    247 |     assert _git(tree, "rev-parse", "HEAD") == tip and _git(tree, "branch", "--show-current") == BRANCH
        |                                                                                                     ^^
    248 |     assert out["entry"].startswith(f"## [{IDEA}] [idea] Keep reopened drafts\n")
    249 |     assert out["notes"] == {"path": NOTES, "exists": False}
        |

    E501 Line too long (105 > 100)
       --> tests/test_factory_spike.py:379:101
        |
    377 |     for word in (NOTES, f".claude/worktrees/spike-{IDEA}", BRANCH, "2 uncommitted paths"):
    378 |         assert word in out["preview"], word
    379 |     assert out["question"] == f"Append these findings to {IDEA}'s notes and remove the spike's checkout?"
        |                                                                                                     ^^^^^
    380 |     assert out["answers"] == ["yes, append and clean up", "edit the findings",
    381 |                               "not yet, keep working", "no, throw them away"]  # fmt: skip
        |

    Found 5 errors.

### Call 132

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_factory_spike.py tests/test_factory_seed.py tests/test_metrics.py tests/test_skills.py scripts/ && uv run --group dev ruff check . ; git diff --stat
Exit: 0
Output:
          |

    Found 1 error.
     .sdlc/setup.json                   |   2 +-
     AGENTS.md                          |  44 ++--
     docs/FEATURES.md                   |   3 +-
     docs/PROCESS.md                    |   3 +
     docs/REFERENCE.md                  |  15 +-
     guide/process.md                   |   4 +-
     plugins/factory/README.md          |  43 ++-
     plugins/factory/scripts/factory.py | 519 ++++++++++++++++++++++++++++++++++++-
     scripts/closing.py                 |   6 +-
     scripts/metrics.py                 | 119 ++++++++-
     scripts/run_records.py             |  31 +++
     scripts/sdlc.py                    |  34 +++
     tests/test_factory_seed.py         |  60 +++++
     tests/test_metrics.py              | 161 ++++++++++++
     tests/test_skills.py               |   9 +-
     15 files changed, 1002 insertions(+), 51 deletions(-)
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 133

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    495 files already formatted

### Call 134

Command:
    ls tests | grep -E "modules|git_reads|registry|windows|nothing_local|factory_docs|retro|lifecycle|feature_map|defaults|output" 
Exit: 0
Output:
    test_defaults.py
    test_deploy_lifecycle.py
    test_factory_docs.py
    test_feature_map.py
    test_git_reads.py
    test_lifecycles.py
    test_modules.py
    test_nothing_local.py
    test_output_checks.py
    test_patch_lifecycle.py
    test_proposal_lifecycle.py
    test_record_lifecycle.py
    test_registry.py
    test_release_lifecycle.py
    test_retro_hosts.py
    test_retro.py
    test_setup_lifecycle.py
    test_stage_lifecycle.py
    test_train_lifecycle.py
    test_windows.py

### Call 135

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_git_reads.py tests/test_registry.py tests/test_windows.py tests/test_nothing_local.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_defaults.py tests/test_lifecycles.py tests/test_output_checks.py tests/test_retro.py
Exit: 1
Output:
                    node.func.id
                    for node in ast.walk(adapter)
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
    E       AssertionError: factory.py: adapters not beside their handler: [('spike', 'cmd_spike', 'carry_spike_rows')]
    E       assert not [('spike', 'cmd_spike', 'carry_spike_rows')]

    tests/test_registry.py:112: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_close_is_a_sequence_of_named_steps - Asser...
    FAILED tests/test_registry.py::test_each_command_sits_beside_its_handler[factory]
    2 failed, 1312 passed in 206.75s (0:03:26)

### Call 136

Command:
    git diff scripts/closing.py; grep -n "^def measure_change" scripts/closing.py
Exit: 0
Output:
         landed = (tip.get("landed") or {}).get("by") if isinstance(tip.get("landed"), dict) else None
         landed = landed if landed in ("auto", "person", "autopilot") else None
    +    spike_rel = sdlc.run_records.SPIKE_ROWS.as_posix()

         def finish(summary: dict, events: list[dict]) -> tuple[dict, list[str]]:
             # Rework within the change, on lines of its own. A failure here drops only those lines.
    @@ -727,8 +728,11 @@ def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]
                     e["disposition"] == "fixed" for e in sdlc._findings_from_text(review or "")[0]
                 )
                 first_time = sdlc.metrics.happy(events, summary, factory, tier, done, fixed, landed)
    +            # The spikes run on its seed before it existed (584 R16), from its branch's rows.
    +            rows = sdlc._git(main, "show", f"{branch}:{folder}/{spike_rel}")
    +            seeded = sdlc.run_records.spike_rows(rows or "")
                 extra = sdlc.metrics.in_change_trailers(
    -                done, first_time, sdlc.metrics.spike(events, summary)
    +                done, first_time, sdlc.metrics.spike(events, summary, seeded=seeded)
                 )
             except Exception:
                 summary["coverage"] += " rework=failed"
    692:def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]:

### Call 137

Command:
    sed -n 680,692p scripts/closing.py
Exit: 0
Output:
            summary["coverage"] += " machine=partial"
        return [line]


    def _last_lines(main: Path, branch: str, folder: str, way: str, summary: dict) -> list[str]:
        """The lines measuring writes last: `Sdlc-Use` (`_use_lines()`), then `Sdlc-Machine`
        (`_machine_line()`), the last of all, so no line before it moves (372 R6)."""
        return _use_lines(main, branch, folder, way, summary) + _machine_line(
            main, branch, folder, summary
        )


    def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]:

### Call 138

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text()
    t = t.replace('''    spike_rel = sdlc.run_records.SPIKE_ROWS.as_posix()

        def finish(''', '''
        def finish(''', 1)
    t = t.replace('''            # The spikes run on its seed before it existed (584 R16), from its branch's rows.
                rows = sdlc._git(main, "show", f"{branch}:{folder}/{spike_rel}")
                seeded = sdlc.run_records.spike_rows(rows or "")
                extra = sdlc.metrics.in_change_trailers(
                    done, first_time, sdlc.metrics.spike(events, summary, seeded=seeded)
                )''', '''            extra = sdlc.metrics.in_change_trailers(
                    done, first_time, _spike_keys(main, f"{branch}:{folder}", events, summary)
                )''', 1)
    t = t.replace('''def measure_change(main: Path, branch: str, cfg: dict)''', '''def _spike_keys(main: Path, at: str, events: list[dict], summary: dict) -> dict | None:
        """`Sdlc-Spike`'s keys: the change's own `stage: spike`, and the spikes run on its seeds before
        it existed (584 R16), read from the rows `open-seed` carried into its folder at `at`
        (`<branch>:<folder>`)."""
        rows = sdlc._git(main, "show", f"{at}/{sdlc.run_records.SPIKE_ROWS.as_posix()}")
        seeded = sdlc.run_records.spike_rows(rows or "")
        return sdlc.metrics.spike(events, summary, seeded=seeded)


    def measure_change(main: Path, branch: str, cfg: dict)''', 1)
    p.write_text(t, newline="\\n" if False else "\n")
    EOF
    git diff scripts/closing.py | head -50
Exit: 0
Output:
    +    """`Sdlc-Spike`'s keys: the change's own `stage: spike`, and the spikes run on its seeds before
    +    it existed (584 R16), read from the rows `open-seed` carried into its folder at `at`
    +    (`<branch>:<folder>`)."""
    +    rows = sdlc._git(main, "show", f"{at}/{sdlc.run_records.SPIKE_ROWS.as_posix()}")
    +    seeded = sdlc.run_records.spike_rows(rows or "")
    +    return sdlc.metrics.spike(events, summary, seeded=seeded)
    +
    +
     def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]:
         """What a change cost, as a summary and its `Sdlc-*` trailer lines: from this repo's
         transcripts when `metrics.transcripts` allows and they hold the change, else what history gives
    @@ -728,7 +737,7 @@ def measure_change(main: Path, branch: str, cfg: dict) -> tuple[dict, list[str]]
                 )
                 first_time = sdlc.metrics.happy(events, summary, factory, tier, done, fixed, landed)
                 extra = sdlc.metrics.in_change_trailers(
    -                done, first_time, sdlc.metrics.spike(events, summary)
    +                done, first_time, _spike_keys(main, f"{branch}:{folder}", events, summary)
                 )
             except Exception:
                 summary["coverage"] += " rework=failed"

### Call 139

Command:
    grep -n "^def cmd_spike\|^@memo_call\|^def carry_spike_rows\|^def remove_spike_folders\|^@command(\"spike\"\|^def cli_spike\|^def _spike_end" plugins/factory/scripts/factory.py | grep -A20 "_spike_end"
Exit: 0
Output:
    14194:def _spike_end(root: Path, main: Path, seed: str, discard: bool) -> int:
    14242:@memo_call
    14243:def cmd_spike(root: Path, seed: str, mode: str | None, discard: bool = False) -> int:
    14286:def carry_spike_rows(main: Path, change: Path, ids: list[str]) -> int:
    14308:def remove_spike_folders(main: Path, ids: list[str]) -> None:
    14330:def cli_spike(root: Path, args) -> int:
    14621:@memo_call
    14646:@memo_call
    14674:@memo_call
    14754:@memo_call

### Call 140

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    lines = p.read_text().split("\n")
    # 1-based: cmd_spike block 14242..14285, helpers 14286..(before @command spike)
    cmd_start = 14242 - 1
    helpers_start = 14286 - 1
    cmd_line = next(i for i in range(helpers_start, len(lines)) if lines[i].startswith('@command("spike"'))
    cmd_block = lines[cmd_start:helpers_start]
    helpers = lines[helpers_start:cmd_line]
    print(cmd_block[0], cmd_block[-3:], helpers[0], helpers[-3:], lines[cmd_line], sep="\n")
    new = lines[:cmd_start] + helpers + cmd_block + lines[cmd_line:]
    p.write_text("\n".join(new), newline="\n")
    EOF
    uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/closing.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/closing.py
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 7, in <module>
    StopIteration
    2 files already formatted
    All checks passed!

### Call 141

Command:
    sed -n 14280,14332p plugins/factory/scripts/factory.py
Exit: 0
Output:
            if folder.is_dir() and not (folder / SPIKE_STATE).is_file():
                shutil.rmtree(folder)


    @command(
        "spike",
        "a spike on an open seed in a throwaway checkout of the base branch: its state, or --begin, "
        "--check, --question, --end",
        arg("id", help="the register id, YYYY-MM-DD-N"),
        exclusive(
            arg("--begin", action="store_true", help="make the spike's checkout and print the brief"),
            arg("--check", action="store_true", help="run the base branch's check there, in the pool"),
            arg("--question", action="store_true", help="the end's question and preview"),
            arg("--end", action="store_true", help="after the yes: append the findings, clean up"),
        ),
        arg("--discard", action="store_true", help="with --end: append nothing, and clean up"),
    )
    def cli_spike(root: Path, args) -> int:
        mode = next((m for m in ("begin", "check", "question", "end") if getattr(args, m)), None)
        if args.discard and mode != "end":

### Call 142

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    lines = p.read_text().split("\n")
    cmd_start = 14242 - 1
    helpers_start = 14286 - 1
    assert lines[cmd_start] == "@memo_call" and lines[cmd_start+1].startswith("def cmd_spike")
    assert lines[helpers_start].startswith("def carry_spike_rows")
    cmd_line = next(i for i in range(helpers_start, len(lines)) if lines[i] == "@command(")
    assert lines[cmd_line+1].strip() == '"spike",'
    new = lines[:cmd_start] + lines[helpers_start:cmd_line] + lines[cmd_start:helpers_start] + lines[cmd_line:]
    p.write_text("\n".join(new), newline="\n")
    EOF
    uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/closing.py && uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/closing.py && grep -n "^def carry_spike_rows\|^def remove_spike\|^def cmd_spike\|^def cli_spike" plugins/factory/scripts/factory.py
Exit: 0
Output:
    2 files already formatted
    All checks passed!
    14242:def carry_spike_rows(main: Path, change: Path, ids: list[str]) -> int:
    14264:def remove_spike_folders(main: Path, ids: list[str]) -> None:
    14274:def cmd_spike(root: Path, seed: str, mode: str | None, discard: bool = False) -> int:
    14330:def cli_spike(root: Path, args) -> int:
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 143

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_registry.py tests/test_factory_spike.py tests/test_factory_seed.py tests/test_metrics.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 22%]
    ........................................................................ [ 33%]
    ........................................................................ [ 44%]
    ........................................................................ [ 55%]
    ........................................................................ [ 66%]
    ........................................................................ [ 77%]
    ........................................................................ [ 88%]
    ........................................................................ [ 99%]
    ....                                                                     [100%]
    652 passed in 143.39s (0:02:23)

### Call 144

Command:
    git grep -n -i "ten named\|the ten \|ten writes\|ten exceptions\|outside the ten" -- '*.md' scripts plugins; git grep -n "sdlc-factory:instruct" -- README.md docs plugins/factory/README.md | cut -c1-140
Exit: 0
Output:
    .sdlc/retros/2026-12-07.md:65:- Disposition: intent: Decide the ten carried retrospective seeds
    README.md:135:an `After: <id>` line to make it wait for another, and status's **Next up** puts forward the ten to
    docs/REFERENCE.md:2633:`hotspots` (the ten files the most changes touched, with the lines changed and the file's size)
    docs/REFERENCE.md:2636:one window is too few to show structure. `largest` is the ten largest text files and `totals` each
    docs/REFERENCE.md:2670:counts, the total `seconds`, the `median`, the ten `slowest` with each one's share of the total,
    skills/retro/SKILL.md:194:  (`tests`, `skipped`, `untimed`), the total `seconds`, the `median`, the ten `slowest` (each with
    docs/FEATURES.md:86:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 4
    docs/FEATURES.md:122:- **`/sdlc-factory:instruct`**: records what the person says about the factory's queue as one line of the supervisor le
    docs/PROCESS.md:40:  instruct["/sdlc-factory:instruct, at any time<br/>calls: config, instruct<br/>writes: a line of the supervisor ledger"]
    docs/REFERENCE.md:3190:  state and the records ledger, never in a tree. `/sdlc-factory:instruct <words>` records one,
    plugins/factory/README.md:174:- **`/sdlc-factory:instruct [words]`**: records what you want of the queue (*land 430 alone first*)
    plugins/factory/README.md:1049:context. `/sdlc-factory:instruct <words>` records one. It drafts a short name (*Build the newer

### Call 145

Command:
    git grep -n "open-seed" -- README.md docs/CONTRIBUTING.md docs/REFERENCE.md | cut -c1-140 | head; git grep -n "sdlc.py tune\|\`tune\`" -- docs/REFERENCE.md | head -5
Exit: 0
Output:
    docs/REFERENCE.md:681:(`open-seed`'s `[commands] worktree_setup`, and `shots`' `[ui] serve` and `[ui] shoot`, which see
    docs/REFERENCE.md:1292:`open-seed`) passes `new --seed <id>`, so an idea's or a bug's own issue becomes the change's,
    docs/REFERENCE.md:1326:| `/sdlc-factory:build <id>` takes it | copied into the seed folder's `notes.md`, added to there, and moved to the sa
    docs/REFERENCE.md:1777:spec draft yet; it opens nothing, and it goes once `open-seed` opens the change, whose own card
    docs/REFERENCE.md:1089:depth) help only where your changes spend their time. **`sdlc.py tune`** (read-only, JSON) sets each
    docs/REFERENCE.md:1110:in a retrospective: `tune` shows the indicator rows its last report holds, each
    docs/REFERENCE.md:1114:With a config that won't parse, `tune` says why and exits 1.

### Call 146

Command:
    sed -n 1312,1336p docs/REFERENCE.md
Exit: 0
Output:
    issues they are posted instead, as a comment on the entry's issue that everyone who can read the
    repo sees, and read from there; `sdlc.py entries --notes <id>` prints a seed's notes wherever they
    are kept.

    | When | The notes |
    |---|---|
    | Filing: `inbox-commit --notes <id>`, once for each entry with notes | after its commit, moves each from beside the edit file to its filed path, or posts it on the issue, and reports under `notes` its `path` (or `url`); a null one with its
    | Retiring an entry | removed once the `Retire` commit is made, named in `notes_removed`, or in `notes_failed` when the file couldn't be removed |
    | `/sdlc:intent` takes the seed: `sdlc.py take-notes <NNN>` | the notes of every id on the change's `idea:` and `fixes:` lines move to `.sdlc/reports/notes.md` in the change's worktree, joined, after any already there; `/sdlc:spec` reads th
    | `/sdlc-factory:build <id>` takes it | copied into the seed folder's `notes.md`, added to there, and moved to the same place in the worktree by `open-seed`, which removes the filed ones; a no leaves them |
    | The change is dropped | put back for each of its seeds the register still holds, which `drop --check` and `drop` name in `notes` |
    | The change lands | any still filed for an entry its `Close` took out of the register are removed: `notes_removed`, `notes_failed`, never a failed close |

    An edit or a retag leaves them as they are. `take-notes` refuses an id that names no single open
    change, a shipped or dropped change and a checkout whose git doesn't ignore the path; rerun, it
    changes no text.

    **Where a change came from.** An intent may say on an `origin:` line where its finding came
    from: `origin: host`, found using what the repo makes in another repo, or `origin: self`, found
    working on this one, a retrospective, a review finding or a nit included. The line names a class,

### Call 147

Command:
    grep -n "^def _spike_append" -A22 plugins/factory/scripts/factory.py
Exit: 0
Output:
    14121-    was appended: a rerun finds the section already held (`run_records.joined_notes()`)."""
    14122-    path = filed_notes(main, seed)
    14123-    if path.is_file():
    14124-        was = path.read_bytes().decode("utf-8", errors="surrogateescape")
    14125-    else:
    14126-        was = f"# {seed} — {_spike_title(main, seed)}\n"
    14127-    if path.is_file() and run_records.joined_notes([was, section]) == was:
    14128-        return False
    14129-    gap = "" if not was or was.endswith("\n\n") else "\n" if was.endswith("\n") else "\n\n"
    14130-    _reports(main)
    14131-    path.parent.mkdir(parents=True, exist_ok=True)
    14132-    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    14133-    try:
    14134-        tmp.write_text(was + gap + section, encoding="utf-8", errors="surrogateescape",
    14135-                       newline="\n")  # fmt: skip
    14136-        os.replace(tmp, path)
    14137-    finally:
    14138-        tmp.unlink(missing_ok=True)
    14139-    return True
    14140-

### Call 148

Command:
    git grep -n "take-notes" -- README.md docs/CONTRIBUTING.md docs/FEATURES.md docs/PROCESS.md plugins/factory/README.md | cut -c1-140; git grep -n "branch-figures" -- '*.md' '*.py' | cut -c1-120
Exit: 0
Output:
    docs/FEATURES.md:75:- **`filed notes`**: the design notes of an idea or bug with more to it than its entry says, drafted by `/sdlc:idea` or
    docs/PROCESS.md:29:  intent["/sdlc:intent<br/>calls: config, status, entries, next, lookup, groups, nits, new, take-notes, sync"]
    plugins/factory/README.md:1959:  `take-notes`, read by the spec-writer, and put back by core's `drop` for each seed the register
    docs/FEATURES.md:121:- **`/sdlc-factory:spike`**: settles an open seed's question by trying, just before its spec, in a
    docs/REFERENCE.md:3345:(`/sdlc-factory:spike`) is costed at its end by `sdlc.py branch-figures <branch> --since <time>`,
    plugins/factory/README.md:189:  minutes from the transcripts on its branch (`sdlc.py branch-figures`) and removes the ch
    plugins/factory/README.md:1963:  `run_records.spike_rows()` into `Sdlc-Spike`'s seed keys (584); and `sdlc.py branch-fig
    plugins/factory/scripts/factory.py:14144:    `sdlc.py branch-figures` (R13), or with none, `why`. None when a row for th
    plugins/factory/scripts/factory.py:14151:    _, said, text = _sdlc(["branch-figures", state["branch"], "--since", state[
    plugins/factory/scripts/factory.py:14157:        row["why"] = (said or {}).get("why") or f"sdlc.py branch-figures failed
    scripts/sdlc.py:11516:    "branch-figures",
    tests/test_metrics.py:3045:    """584 R13: `sdlc.py branch-figures` gives `branch_figures()` over the repo's transcript
    tests/test_metrics.py:3054:        monkeypatch.setattr("sys.argv", ["sdlc.py", "branch-figures", *argv])

### Call 149

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 584
Exit: 1
Output:
    remote-gate-time 0.077 tests/test_git_harness.py
    remote-gate-time 0.092 tests/test_git_template.py
    remote-gate-time 83.461 tests/test_land_pr.py
    remote-gate-time 4.481 tests/test_nits.py
    remote-gate-time 0.763 tests/test_nothing_local.py
    remote-gate-time 73.780 tests/test_pr_reading.py
    remote-gate-time 4.803 tests/test_push.py
    remote-gate-time 1.034 tests/test_records_ledger.py
    remote-gate-time 4.825 tests/test_register_edits.py
    remote-gate-time 84.902 tests/test_register_github.py
    remote-gate-time 10.392 tests/test_release.py
    remote-gate-time 18.500 tests/test_retro_hosts.py
    remote-gate-time 0.359 tests/test_risk.py
    remote-gate-time 5.579 tests/test_setup_lifecycle.py
    remote-gate-time 3.902 tests/test_status.py
    remote-gate-time 20.652 tests/test_surface.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_surface.py::test_every_skill_says_where_it_runs - AssertionError: assert {'sdlc-factory:spike'} == set()
    Remote gate red (red at gate (3): pytest): run 51883324701

### Call 150

Command:
    grep -n "SKILL_RUNS" -A30 scripts/retro.py | head -60; grep -n "SKILL_STAGE" -A25 scripts/metrics.py | head -35
Exit: 0
Output:
    360-    "sdlc-factory:spec": "design",
    361-    "sdlc-factory:build": "build",
    362-    "sdlc:ship": "ship",
    363-    "sdlc:close": "close",
    364-    # The factory's landing ships and closes a batch behind one gate: its stage is ship's.
    365-    "sdlc-factory:land": "ship",
    366-}
    367-STAGE_EDIT = {
    368-    "plan": "intent",
    369-    "spike": "spike",
    370-    "design": "design",
    371-    "build": "build",
    372-    "test": "test",
    373-    "ship": "ship",
    374-    "shipped": "ship",
    375-}
    376-# Where each gated skill's WAIT falls among its stops: last, after an interview or a draft, or
    377-# first_approval, for the factory's build, whose yes comes before an unattended run: a revise of
    378-# the spec draft shown before it is a question, never the gate.
    379-GATES = {

### Call 151

Command:
    sed -n 379,410p scripts/metrics.py
Exit: 0
Output:
    REQUIRED = {
        ("manual", 2): ("intent", "spec", "plan", "ship", "close"),
        ("manual", 1): ("intent", "ship", "close"),
        ("factory", 1): ("intent", "run", "ship", "close"),
        ("factory", 2): ("intent", "run", "ship", "close"),
    }


    # ---------------------------------------------------------------- the transcripts


    def _project_dirs(main: Path) -> list[Path]:
        """Claude Code's transcript folders for this repo: the main checkout's and its change
        worktrees', exactly. A folder name is the checkout's path with every other character a `-`, so
        a sibling repo whose name only starts with this one's is never matched."""
        base = Path.home() / ".claude" / "projects"
        names = {re.sub(r"[^A-Za-z0-9]", "-", str(p)) for p in (main, main.resolve())}
        try:
            found = [p for p in base.iterdir() if p.is_dir()]
        except OSError:

### Call 152

Command:
    git grep -n "sdlc-factory:review\b\|SKILL_RUNS" -- '*.md' | grep -iv "^docs/FEATURES" | cut -c1-160; uv run --group dev pytest -q -n 1 tests/test_surface.py
Exit: 0
Output:
    docs/PROCESS.md:106:  freview["/sdlc-factory:review<br/>calls: config, slice, report-dir<br/>reviews code no change touched"] --> wfreview["WAIT: /sdlc-factory:
    docs/REFERENCE.md:1195:given the path of a report `/sdlc-factory:review` wrote, files the proposed bugs the person picks
    plugins/factory/README.md:371:- **`/sdlc-factory:review [paths…]`**: has the code and security reviewers look at code no change
    plugins/factory/README.md:375:  put `/sdlc-factory:review` on a `/schedule` routine: it still stops at its approval.
    plugins/factory/skills/eval/SKILL.md:3:description: Replay the factory's reviewers on the diffs that let real bugs through — every escaped bug the register and
    plugins/factory/skills/review/SKILL.md:96:**To run it on a schedule,** a `/schedule` routine can invoke `/sdlc-factory:review`: it still
    skills/bug/SKILL.md:3:description: File a bug in .sdlc/work/inbox.md, or retire or retag one — interviews for what broke and how to reproduce it, takes an id an
    skills/bug/SKILL.md:104:**From a report.** When the argument is a path to a report `/sdlc-factory:review` wrote (under
    skills/review-pr/SKILL.md:3:description: Review a teammate's pull request — reads it by number or link through the tracker, runs ship's own reviewers on its dif
    bringing up nodes...
    bringing up nodes...

    ....................................                                     [100%]
    36 passed in 9.79s

### Call 153

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 584
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/584-spike-on-a-seed/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 154

Command:
    git grep -n -e "sdlc-factory:spike" -e "branch-figures" -e "Eleven, each" -- README.md docs guide AGENTS.md plugins/factory/README.md
Exit: 0
Output:
    AGENTS.md:128:**Writes before a WAIT.** Eleven, each a named exception to confirm-before-writing whose docstring
    AGENTS.md:137:`begin_ranking()`); and `/sdlc-factory:spike`'s throwaway checkout of the base branch, its branch
    docs/FEATURES.md:121:- **`/sdlc-factory:spike`**: settles an open seed's question by trying, just before its spec, in a session the person starts (with ultracode on if they choose), moved into a throwaway checkout of the base branch, `.clau
    docs/FEATURES.md:224:- **`Sdlc-Spike`**: a spike's time, kept apart from rework: the change's own `stage: spike`, and after its keys the spikes run on its seed before it existed, `seed=` (how many) and `seed_kept=` (how many appended their
    docs/PROCESS.md:26:  seeds -.->|before its spec| fspike["/sdlc-factory:spike, in a session of its own<br/>calls: config, spike<br/>tries it in a throwaway checkout of the base branch"]
    docs/PROCESS.md:27:  fspike --> wfspike["WAIT: /sdlc-factory:spike"]
    docs/REFERENCE.md:1325:| `/sdlc-factory:spike <id>` ends with a yes | its findings appended as one `## From a spike, <day>` section, made into the ignored file when there was none; with the register on GitHub issues the spike is refused |
    docs/REFERENCE.md:3345:(`/sdlc-factory:spike`) is costed at its end by `sdlc.py branch-figures <branch> --since <time>`,
    guide/process.md:183:taken yet gets its spike with the factory's `/sdlc-factory:spike`, which appends what it showed to
    plugins/factory/README.md:178:- **`/sdlc-factory:spike <register id> [question]`**, from the main checkout, in a session of its
    plugins/factory/README.md:189:  minutes from the transcripts on its branch (`sdlc.py branch-figures`) and removes the checkout
    plugins/factory/README.md:1425:A spike on a seed (`/sdlc-factory:spike`) keeps its state beside them, ignored too, and only its
    plugins/factory/README.md:1963:  `run_records.spike_rows()` into `Sdlc-Spike`'s seed keys (584); and `sdlc.py branch-figures`,

### Call 155

Command:
    uv run --quiet --script scripts/sdlc.py accept 584
Exit: 0
Output:
      "checks": [
        {
          "name": "The spike is documented",
          "command": "set -e\nreadme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)\nreference=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md)\nguide=$(tr -s '[:space:]' ' ' < guide/process.md)\nagents=$(tr -s '[:space:]' ' ' < AGENTS.md)\np
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "492d2e56218f03d45e90ee4a91fe9d60f6df5a1d",
      "problems": [],
      "warnings": []
    }

