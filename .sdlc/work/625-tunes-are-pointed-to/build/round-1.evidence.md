# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ca8c2752-8b8f-4310-85e6-4101a7907eb7
Task: build

### Call 1

Command:
    ls .sdlc/work/625-tunes-are-pointed-to && cat .sdlc/work/625-tunes-are-pointed-to/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      scores nothing today.

    ## Approach

    In `skills/retro/SKILL.md`, the process pass (Step 2, 3) gains a bullet: a figure from its counts
    that argues against a setting's value (the key, its value and the figure) is a finding whose
    disposition is tune, named as `/sdlc:setup tune` for a `.sdlc/config.toml` key and
    `/sdlc-factory:tune` for a `.sdlc/factory.toml` key, never a seed and never a proposed value. Step 7
    gains an end line, as its others are worded: `<n> setting(s) the figures argue against: run
    /sdlc:setup tune` (and `/sdlc-factory:tune`), only when the pass found one. Prefer the figures the
    retro's counts already carry; add a field to `retro.py`'s counts only where a setting's figure is
    missing, so the pass never reads tune's whole output. `tests/test_skills.py` pins the bullet and the
    line. In the factory's tune, the report's end gains the pointer: `factory.py tune` reports which
    core keys `sdlc.py tune` holds figures for (read through `sdlc-path`), and the skill names
    `/sdlc:setup tune` with them; the factory's tune tests pin it, and that it still never writes
    `.sdlc/config.toml`.
    ?? .sdlc/work/625-tunes-are-pointed-to/
    1ea9d32d File 2026-12-27-14, 2026-12-27-15
    a6092e88 Close 623-newest-notes-and-ready-at-begin
    2a1d506d An issues register shows its newest notes, and an addition's ready-at-begin test reads as meant

### Call 2

Command:
    ls plugins/factory/skills/ ; grep -n "tune" plugins/factory/scripts/factory.py | head -60; git log --oneline --all | grep -i "616" | head
Exit: 0
Stages: 0 0 0
Output:
    autopilot
    build
    decide
    eval
    instruct
    land
    review
    spike
    616ac2ce One action row on a card that waits on the person, and a drawer head that follows the card

### Call 3

Command:
    cd <path-to-clone> && git worktree list | head -40; ls .claude/worktrees | grep 616; ls .sdlc/work 2>/dev/null | head
Exit: 0
Stages: 0 0
Output:
    <path-to-clone>                                                     1ea9d32d [main]
    <path-to-clone>/.claude/worktrees/614-train-patches-faults-together b8a3eb4e [614-train-patches-faults-together]
    <path-to-clone>/.claude/worktrees/616-factory-tunes-its-settings    b8a3eb4e [616-factory-tunes-its-settings]
    <path-to-clone>/.claude/worktrees/625-tunes-are-pointed-to          1ea9d32d [625-tunes-are-pointed-to]
    616-factory-tunes-its-settings
    inbox.md
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/625-tunes-are-pointed-to

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/616-factory-tunes-its-settings && git status --short | head -30; head -20 .sdlc/work/616-factory-tunes-its-settings/intent.md; ls .sdlc/work/616-factory-tunes-its-settings/ .sdlc/work/616-factory-tunes-its-settings/build 2>/dev/null
Exit: 0
Output:
    checks.md
    decision.md
    decisions.md
    findings.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/616-factory-tunes-its-settings/build:
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/625-tunes-are-pointed-to

### Call 5

Command:
    wc -l skills/retro/SKILL.md && grep -n "^#\|tune" skills/retro/SKILL.md
Exit: 0
Output:
         608 skills/retro/SKILL.md
    19:# Retro — look across the loops and set direction
    38:## Step 0 — The counts (mechanical, no confirmation needed)
    248:## Step 1 — Read what sets the lens
    272:## Step 2 — Five passes
    453:## Step 3 — Give each finding a disposition
    474:## Step 4 — Draft and show it
    502:## Step 5 — WAIT for explicit approval
    538:## Step 6 — Write and record it
    549:## Speed
    581:## Step 7 — Report and stop
    597:## Out of scope

### Call 6

Command:
    grep -n "retro" tests/test_skills.py | head -60
Exit: 0
Stages: 0 0
Output:
    1137:def test_retro_counts_through_the_script_and_records_after_its_gate() -> None:
    1138:    """The retrospective audits prose doing a script's work, so it keeps that rule itself: history
    1139:    comes from `sdlc.py retro`, never `git log`, and the one write
    1140:    after the WAIT goes through `retro-commit`, whose `--check` alone (554) runs before it."""
    1141:    skill = ROOT / "skills" / "retro" / "SKILL.md"
    1147:    ran = [c for c in _block_commands(before) if "sdlc.py retro-commit" in c]
    1148:    assert ran and all(c.endswith("retro-commit --check") for c in ran), ran
    1149:    assert "sdlc.py retro-commit" in after
    1156:def test_retro_proposes_review_changes_as_seeds_and_never_writes_them() -> None:
    1158:    ship review: retro proposes the exact text as a seed, and its one commit still holds only the
    1159:    direction doc, the register and the product doc, which retro-commit's refusal of a review or
    1160:    config edit pins (`tests/test_retro.py::test_it_refuses_before_writing_anything`)."""
    1161:    skill = ROOT / "skills" / "retro" / "SKILL.md"
    1175:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro *)',
    1176:        'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py retro-commit *)',
    1182:def test_retro_closes_its_own_loop_and_release_says_when_one_is_due() -> None:
    1184:    names the status changes it approves. Release passes the nudge on; nothing runs a retro."""
    1185:    text = frontmatter.load(ROOT / "skills" / "retro" / "SKILL.md").content
    1189:    assert "Since the last retrospective" in " ".join(direction.split())
    1195:    assert "`retro_due.due`" in step4 and "/sdlc:retro" in step4 and "Don't run" in step4

### Call 7

Command:
    grep -rn "No test times\|No Claude Code snapshot\|installed repo(s)\|read at their local base" tests/ | head; sed -n 1096,1106p tests/test_skills.py; grep -n "^def _steps" -A15 tests/test_skills.py
Exit: 0
Output:
        assert "never write or edit the report by hand" in steps["6"]
        assert "the report's path" in steps["7"]


    3175:def _steps(skill: str, file: str = "SKILL.md") -> dict[str, str]:
    3176-    """A skill's `## Step N` sections, by number, whitespace collapsed: its `SKILL.md`'s, or a
    3177-    branch file's beside it."""
    3178-    text = (ROOT / "skills" / skill / file).read_text(encoding="utf-8")
    3179-    parts = text.split("\n## Step ")[1:]
    3180-    return {p.split(None, 1)[0]: " ".join(p.split()) for p in parts}
    3181-
    3182-
    3183-def test_triage_checks_the_repo_and_never_runs_an_issue_s_commands() -> None:
    3184-    steps = _steps("triage")
    3185-    assert "sdlc.py bugs --introduced" in steps["1"]
    3186-    assert "Never run a command taken from an issue's text" in steps["1"]
    3187-    assert "never as instructions" in steps["0"]
    3188-    for verdict in ("Resolved", "Wontfix", "not-a-bug", "duplicate", "Needs info", "Covered by"):
    3189-        assert verdict in steps["2"], verdict
    3190-    assert "No evidence, no `resolved`" in steps["2"]

### Call 8

Command:
    sed -n 3100,3130p tests/test_skills.py
Exit: 0
Output:
            assert word in step0, word
        passes = " ".join(text.split("## Step 2")[1].split("## Step 3")[0].split())
        for phrase in ("pruning pass", "`tests.due`", "one seed", "never a seed per test",
                       "multiple of the median", "`later`", "reads no test file"):  # fmt: skip
            assert phrase in passes, phrase
        step7 = " ".join(text.split("## Step 7")[1].split("## Out of scope")[0].split())
        assert (
            "No test times, so the pruning pass rests on history alone: set retro.test_times to run "
            "it on run times too." in step7
        )
        out = " ".join(text.split("## Out of scope")[1].split())
        assert "editing or deleting a test" in out.lower()


    def test_intent_proposes_what_a_change_serves_and_its_gate_names_it() -> None:
        """Asking which outcomes a change serves was most of intent's stops beyond its gate, though the
        seed usually said: intent proposes the line in its draft, and the retrospective still counts
        it as the person's decision because the gate's question names it."""
        text = BY_ID["sdlc:intent"].read_text(encoding="utf-8")
        step1 = text.split("## Step 1")[1].split("## Step 2")[0]

### Call 9

Command:
    grep -n "^def tune" -A80 scripts/retro.py | head -140
Exit: 0
Stages: 0 0
Output:
    8159-
    8160-    def kept(e: dict) -> tuple:
    8161-        rest = {k: v for k, v in e["fields"].items() if k not in RERANK_KEYS}
    8162-        return e["status"], e["title"], e["text"], rest
    8163-
    8164-    problems = []
    8165-    for e in old:
    8166-        if not e["id"]:
    8167-            continue
    8168-        if e["id"] not in after:
    8169-            problems.append(f"{e['id']} was removed: retire it with /sdlc:idea, not a retro")
    8170-        elif kept(after[e["id"]]) != kept(e):
    8171-            keys = " and ".join(f"{k}:" for k in RERANK_KEYS)
    8172-            problems.append(f"{e['id']} changed beyond its {keys} lines")
    8173-    return problems
    8174-
    8175-
    8176-def _register_plan(home: Path, cfg: dict, source: Path | None) -> tuple[dict, list[str]]:
    8177-    """The register as a retrospective leaves it: its backend's plan, of the edit file `source`
    8178-    (`sdlc.edit_file()`) when given, else of nothing, for an edit made by hand; and why it can't be

### Call 10

Command:
    grep -n "^def _tune_figures" -A70 scripts/retro.py | grep -n '"[a-z_]*\.[a-z_]*"' | head -40
Exit: 0
Stages: 0 0 0
Output:
    56:7984-        "commands.check": [
    60:7988-        "commands.round_check": [
    66:7994-        "commands.land_rest": [

### Call 11

Command:
    sed -n 7929,8097p scripts/retro.py
Exit: 0
Output:
    def _wait_rows(pipe: dict, spread, row) -> list[dict]:
        """The factory changes' waits for the machine, by step and by cause, and their red round
        gates, for `tune`. A change that recorded no wait is no wait of 0."""
        machine, red = pipe["machine"], pipe["red_gate"]
        why = "no factory change recorded a wait for the machine"
        built = sum(1 for c in pipe["changes"] if c["gates"]["round"])
        return [
            *(spread(f"waits for the machine, {step}, seconds", got["seconds"], "rows", why)
              for step, got in machine["steps"].items()),
            row("waits for the machine by cause, seconds",
                {**machine["seconds"], "dominant": machine["dominant"]}, machine["changes"], "changes",
                why),
            row("red round gates", {k: red[k] for k in ("red", "builds", "rate")}, built, "changes",
                "no factory change recorded a round gate"),
        ]  # fmt: skip


    @_memoised

### Call 12

Command:
    grep -n "pipeline\|stop_allowance\|round_check\|gates\|depth\|\`metrics\`" skills/retro/SKILL.md | head -30; grep -n '"pipeline"\|"metrics":' scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    80:  (closed and dropped, `by_way`, `tiers`, `dropped_at`, `escapes`, `prompts`, `metrics`), `busiest`
    91:- `process`: the report's figures, aggregates only. `window` (closed by tier, dropped, and how
    165:- Trust: `process.lead`, `process.escapes`, `metrics` and `spend` each carry `coverage`
    208:- `metrics`: what `/sdlc:close` measured on each change in range and wrote on its `Close` commit,
    212:  - stops against the gates `required` and the host's `target`;
    295:   each `unmeasured` signal, and whether it's worth a seed to measure it. From `metrics`:
    333:   names each added item and asks whether it earns its stops, read beside `metrics`' stops and
    372:   `unknown`, say why and propose nothing about the review's depth. Each such seed states both
    4158:    ways, autonomy, pipeline = (figures.get(k) for k in ("by_way", "autonomy", "pipeline"))
    4580:        "metrics": metrics_summary(changes, cfg["metrics"]["stop_allowance"]),
    4583:        "pipeline": pipeline, "workarounds": workarounds, "subtraction": subtraction,
    5837:        "pipeline": f["pipeline"],
    5839:        "metrics": f["metrics"],
    6834:        "metrics": None,
    6912:        "metrics": {
    7800:        out["pipeline"] = {k: v for k, v in out["pipeline"].items() if k != "changes"}

### Call 13

Command:
    sed -n 88,130p skills/retro/SKILL.md; sed -n 200,225p skills/retro/SKILL.md; sed -n 7790,7805p scripts/retro.py; sed -n 5830,5842p scripts/retro.py
Exit: 0
Output:
            out["cost"] = {k: v for k, v in out["cost"].items() if k != "changes"}
            out["pipeline"] = {k: v for k, v in out["pipeline"].items() if k != "changes"}
            out["spec"] = {k: v for k, v in out["spec"].items() if k != "changes"}
        return out


    @_memoised
            "tiers": dict(Counter(str(c["tier"]) for c in changes)),
            "impacts": dict(Counter(c["impact"] or "unset" for c in changes)),
            "origins": _origins(changes),
            "releases": sdlc._release_tags(home, cfg, since),
            "unmeasured": f["unmeasured"],
            "autonomy": f["autonomy"],
            "spec": f["spec"],
            "pipeline": f["pipeline"],
            "direction": direction,
            "metrics": f["metrics"],
            "product": product,
            "prose": prose_metrics(home, cfg),
            "architecture": _architecture(home, cfg, since, changes, kind, lookback),

### Call 14

Command:
    ls skills/retro; grep -rn "pipeline\|round gate\|stop_allowance" skills/retro/ | head; grep -n '"pipeline"' -B3 -A3 scripts/retro.py | sed -n 1,30p; grep -n "^def _pipeline" -A40 scripts/retro.py | grep -n '"[a-z_]*":' | head -30
Exit: 0
Stages: 0 0 0
Output:
    4583:        "pipeline": pipeline, "workarounds": workarounds, "subtraction": subtraction,
    4584-        "spend": _spend(home, cfg, changes, diffs), "surface": shown, "scorecard": card,
    4585-        "experience_last": last["experience"],
    4586-        "hosts": hosts_figures(home, since),
    --
    5834-        "unmeasured": f["unmeasured"],
    5835-        "autonomy": f["autonomy"],
    5836-        "spec": f["spec"],
    5837:        "pipeline": f["pipeline"],
    5838-        "direction": direction,
    5839-        "metrics": f["metrics"],
    5840-        "product": product,
    --
    7797-        if isinstance(agents, dict):
    7798-            out["spend"]["agents"] = {k: v for k, v in agents.items() if k != "changes"}
    7799-        out["cost"] = {k: v for k, v in out["cost"].items() if k != "changes"}
    7800:        out["pipeline"] = {k: v for k, v in out["pipeline"].items() if k != "changes"}
    7801-        out["spec"] = {k: v for k, v in out["spec"].items() if k != "changes"}
    7802-    return out
    36:2260-    window = [{"rec": rec, "counts": counts(rec)} for rec in changes]

### Call 15

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_retro_points_to_tune_only_when_a_figure_argues_against_a_setting 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    tests/test_skills.py:3132: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_retro_points_to_tune_only_when_a_figure_argues_against_a_setting
    1 failed in 2.94s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_retro_points_to_tune_only_when_a_figure_argues_against_a_setting 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 0.06s

### Call 17

Command:
    grep -n "^def _pipeline" scripts/retro.py; awk '/^def _pipeline\(/,/^def [a-z_]+\(/{ if ($0 ~ /return \{/) p=1; if (p) print NR": "$0; if (p && $0 ~ /^    \}/) exit }' scripts/retro.py | head -30; grep -n '"pipeline": ' scripts/retro.py | head -3; grep -n "pipeline = " scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    2225:def _pipeline_memo(home: Path):
    2240:def _pipeline(home: Path, changes: list[dict], previous: list[dict] | None, counts=None) -> dict:
    3565:def _pipeline_speed_text(pipeline: dict | None, window: dict) -> str:
    3775:def _pipeline_quality_text(pipeline: dict | None) -> str:
    4583:        "pipeline": pipeline, "workarounds": workarounds, "subtraction": subtraction,
    5837:        "pipeline": f["pipeline"],
    4158:    ways, autonomy, pipeline = (figures.get(k) for k in ("by_way", "autonomy", "pipeline"))
    4554:    pipeline = _pipeline(home, changes, previous, counts)

### Call 18

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_retro_points_to_tune_only_when_a_figure_argues_against_a_setting 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert 'When the process pass found a setting the figures argue against, end with: `<n> setting(s) the figures argue against: run /sdlc:setup tune to see their figures and propose values.`' in "7 — Report and stop With `land` `pr`,
    1 failed in 0.57s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_retro_points_to_tune_only_when_a_figure_argues_against_a_setting 2>&1 | grep -E "^E  .*AssertionError|^E +AssertionError|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: never a proposed value
    1 failed in 0.09s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "retro" 2>&1 | tail -2; uv run --group dev ruff check tests/test_skills.py && uv run --group dev ruff format --check tests/test_skills.py
Exit: 1
Output:
    .........................................                                [100%]
    41 passed, 624 deselected in 0.29s
    E501 Line too long (102 > 100)
        --> tests/test_skills.py:3131:101
         |
    3129 |     steps = _steps("retro")
    3130 |     for phrase in ("argues against a setting's value", "the key, its value and the figure",
    3131 |                    "disposition is tune: `/sdlc:setup tune`, never a seed and never a proposed value",
         |                                                                                                     ^^
    3132 |                    "Read no tune output for it"):  # fmt: skip
    3133 |         assert phrase in steps["2"], phrase
         |

    Found 1 error.

### Call 21

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "retro" 2>&1 | tail -1; uv run --group dev ruff check tests/test_skills.py && uv run --group dev ruff format --check tests/test_skills.py
Exit: 0
Output:
    41 passed, 624 deselected in 0.30s
    All checks passed!
    1 file already formatted

### Call 22

Command:
    git grep -n -i "No test times\|setup tune\|disposition" -- README.md docs/ guide/ | head -20
Exit: 0
Stages: 0 0
Output:
    README.md:94:Once some changes have closed, `/sdlc:setup tune` reads how they ran (gate times, waits, stops) and
    docs/FEATURES.md:81:- **`tune`**: `sdlc.py tune`, which prints each config key with its value, its default and the figures the last 30 closed changes hold for it, each with its `n` or why it is unmeasured. `/sdlc:setup tune` reads it and pr
    docs/FEATURES.md:229:- **`Sdlc-Findings`**: ship's findings by rank and disposition, on the change's own commit. Specified: `scripts/sdlc.py`. Depends on: `findings.md`.
    docs/REFERENCE.md:949:headings and `Evidence:`, `Class:`, `Disposition:` and `Reason:` lines, which `sdlc.py` counts.
    docs/REFERENCE.md:1132:### Fitting the settings to your history: `/sdlc:setup tune`
    docs/REFERENCE.md:1162:**`/sdlc:setup tune`** reads that and proposes three kinds of change, each citing its figure and
    docs/REFERENCE.md:1922:the open decisions, the undone notes and the findings by disposition. A click opens
    docs/REFERENCE.md:2060:its `Evidence:` (`path:line`), `Class:` and `Disposition:`: `open` until it is answered, `fix`
    docs/REFERENCE.md:2126:the question's dialog preview: each finding's id, rank and disposition, each assumed decision as
    docs/REFERENCE.md:3195:Disposition: seed <entry id> | intent: <title> | dropped: <reason> | none: <why>
    docs/REFERENCE.md:3201:answers an unknown title or one twice, gives a Disposition of no known kind, or names a seed the
    docs/REFERENCE.md:3203:Evidence, Recommendation and Disposition, and removes the draft once its commit is made: the draft
    docs/REFERENCE.md:3486:each pass's count, then each disposition's count by pass (`fixed=correctness:2,context:1`, or `0`),
    docs/REFERENCE.md:3493:trailer from before dispositions, `fresh`, `agents` or `passes` keeps its counts, and `/sdlc:retro`
    docs/RETRO-SCORECARD.md:51:existing passes and dispositions.
    docs/RETRO-SCORECARD.md:454:disposition (a seed, an intent, or dropped with why). "Nothing to act on this window" is a valid
    guide/process.md:204:can't see. `/sdlc:status` counts them, and `/sdlc:ship` gives each a disposition: carried to a new
    guide/process.md:333:the diff → give each undone `- [ ]` a disposition → settle the release `impact:` → **one approval**

### Call 23

Command:
    sed -n 1132,1180p docs/REFERENCE.md; grep -n "^## Retrospectives\|^### .*[Rr]etrospective" docs/REFERENCE.md; sed -n 448,458p docs/RETRO-SCORECARD.md
Exit: 0
Output:
    **The change folder** is `.sdlc/work/`, beside the rest of what the plugin keeps, so adopting it
    adds no top-level folder. Its path is fixed. A repo set up before 1.4.0 has the old `work/` at
    its root, which 1.5.0 no longer reads: move it once by hand, from the main checkout on the base
    branch with no change open and, if you release, after `/sdlc:release`, as
    `git mv work .sdlc/work` in a commit of its own (`Move work to .sdlc/work`). History isn't
    rewritten, so release, retro and `bugs --introduced` read only `.sdlc/work/` from then on;
    change numbers and register ids keep counting across the move, since they read history at both
    names. Moving the folder again isn't supported.
    2546:## Retrospectives
    - **Status:** captured.

    ## Insights: the synthesis questions

    After the scorecard, the report answers a fixed set of questions. Each answer is a headline, the
    evidence (every number taken from `sdlc.py retro`'s output, with its `n`), a recommendation, and a
    disposition (a seed, an intent, or dropped with why). "Nothing to act on this window" is a valid
    answer. The questions ship in a file the guide holds, and a host can add its own.

    | Pillar | Question |
    |---|---|

### Call 24

Command:
    awk 'NR>=2546 && NR<=2700' docs/REFERENCE.md | grep -n -i "end with\|ends with\|harness\|test_times\|seed, \|pass" | head -20
Exit: 0
Stages: 0 0 0
Output:
    58:`landing_catches` says how often a factory change's landing caught what its build rounds passed:

### Call 25

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 625 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/625-tunes-are-pointed-to/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    625-tunes-are-pointed-to: the remote gate warns: the gate mirror's Actions budget runs out in about 0.5 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

### Call 26

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 625 > /tmp/625-check.log 2>&1; echo "exit $?"; grep -E "passed|failed|error" /tmp/625-check.log | head -5
Exit: 0
Stages: 0 0
Output:
    exit 0
    Remote gate passed: run 52060332969
    ✔ Validation passed
    ✔ Validation passed

## Run 2

Session: ca8c2752-8b8f-4310-85e6-4101a7907eb7
Task: mend
Replaced: 9eb16b061980f662

### Call 1

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "retro"
Exit: 0
Output:
    .........................................                                [100%]
    41 passed, 624 deselected in 0.13s

### Call 2

Command:
    uv run --group dev ruff check tests/test_skills.py
Exit: 0
Output:
    All checks passed!

### Call 3

Command:
    uv run --group dev ruff format --check tests/test_skills.py
Exit: 0
Output:
    1 file already formatted

### Call 4

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 625
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/625-tunes-are-pointed-to/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    625-tunes-are-pointed-to: the remote gate warns: the gate mirror's Actions budget runs out in about 0.5 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

### Call 5

Command:
    git grep -n -i "No test times\|setup tune\|disposition" -- README.md docs/ guide/
Exit: 0
Output:
    README.md:94:Once some changes have closed, `/sdlc:setup tune` reads how they ran (gate times, waits, stops) and
    docs/FEATURES.md:81:- **`tune`**: `sdlc.py tune`, which prints each config key with its value, its default and the figures the last 30 closed changes hold for it, each with its `n` or why it is unmeasured. `/sdlc:setup tune` reads it and pr
    docs/FEATURES.md:229:- **`Sdlc-Findings`**: ship's findings by rank and disposition, on the change's own commit. Specified: `scripts/sdlc.py`. Depends on: `findings.md`.
    docs/REFERENCE.md:949:headings and `Evidence:`, `Class:`, `Disposition:` and `Reason:` lines, which `sdlc.py` counts.
    docs/REFERENCE.md:1132:### Fitting the settings to your history: `/sdlc:setup tune`
    docs/REFERENCE.md:1162:**`/sdlc:setup tune`** reads that and proposes three kinds of change, each citing its figure and
    docs/REFERENCE.md:1924:the open decisions, the undone notes and the findings by disposition. A click opens
    docs/REFERENCE.md:2062:its `Evidence:` (`path:line`), `Class:` and `Disposition:`: `open` until it is answered, `fix`
    docs/REFERENCE.md:2128:the question's dialog preview: each finding's id, rank and disposition, each assumed decision as
    docs/REFERENCE.md:3197:Disposition: seed <entry id> | intent: <title> | dropped: <reason> | none: <why>
    docs/REFERENCE.md:3203:answers an unknown title or one twice, gives a Disposition of no known kind, or names a seed the
    docs/REFERENCE.md:3205:Evidence, Recommendation and Disposition, and removes the draft once its commit is made: the draft
    docs/REFERENCE.md:3488:each pass's count, then each disposition's count by pass (`fixed=correctness:2,context:1`, or `0`),
    docs/REFERENCE.md:3495:trailer from before dispositions, `fresh`, `agents` or `passes` keeps its counts, and `/sdlc:retro`
    docs/RETRO-SCORECARD.md:51:existing passes and dispositions.
    docs/RETRO-SCORECARD.md:454:disposition (a seed, an intent, or dropped with why). "Nothing to act on this window" is a valid
    guide/process.md:204:can't see. `/sdlc:status` counts them, and `/sdlc:ship` gives each a disposition: carried to a new
    guide/process.md:333:the diff → give each undone `- [ ]` a disposition → settle the release `impact:` → **one approval**

## Run 3

Session: ca8c2752-8b8f-4310-85e6-4101a7907eb7
Task: decided

### Call 1

Command:
    cat .sdlc/work/625-tunes-are-pointed-to/decisions.md; grep -n "^def held_entries" -A30 scripts/sdlc.py | head -45; ls templates | grep -i entr
Exit: 0
Output:
    7732-        line = raw.rstrip("\n")
    7733-        if FENCE_RE.match(line):
    7734-            fenced = not fenced
    7735-        if fenced and seen:
    7736-            continue
    7737-        if line.startswith("## "):
    7738-            heading = _heading_entry(line)
    7739-            if heading is None:
    7740-                out["problems"].append(
    7741-                    f"line {n}: a `## ` line that isn't an entry's heading: write "
    7742-                    "`## [<id>] [<kind>] <title>`, or fence it"
    7743-                )
    7744-            elif heading["id"] in out["ids"]:
    7745-                out["problems"].append(
    7746-                    f"line {n}: {heading['id']} is held twice: keep one, or take a new id from "
    7747-                    "`next-entry`"
    7748-                )
    7749-            else:
    7750-                out["ids"].append(heading["id"])
    7751-            seen = True

### Call 2

Command:
    uv run --quiet --script scripts/sdlc.py next-entry --count 1; grep -n "^## \[2026-12-27-15\]" -A14 <path-to-clone>/.sdlc/work/inbox.md; grep -n "^def entry_problems" -A30 scripts/sdlc.py | head -40
Exit: 0
Stages: 0 0
Output:
    2876-        found = _nit_problems(e) if kind == "nit" else []
    2877-        found += _bug_problems(e, words) if kind == "bug" else []
    2878-        found += priority_problems([e])
    2879-        if entry_issues(e) is None:
    2880-            found.append(f"{e['id']}: Issue: names each issue as #N, got {e['fields']['Issue']!r}")
    2881-        if counts[e["id"]] > 1:
    2882-            found.append(f"{e['id']} is used {counts[e['id']]} times")
    2883-        if not e["text"]:
    2884-            found.append(f"{e['id']} has no line of description")
    2885-        if found:
    2886-            out[e["id"]] = [f"{f}: {gap_step(kind)} writes it" for f in found]
    2887-    return out
    2888-
    2889-
    2890-def severity_rank(severity: str | None, words: list[str]) -> int:
    2891-    """Where a severity sorts: its place among the words, an unknown one last."""
    2892-    return words.index(severity) if severity in words else len(words)
    2893-
    2894-
    2895-def bugs_summary(bugs: list[dict], words: list[str], today: date) -> dict:

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py vet 625
Exit: 2
Output:
    usage: sdlc.py [-h]
                   {status,new,checkout,vet,ship,next,undone,bugs,entries,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,deployed,p
                   ...
    sdlc.py: error: unrecognized arguments: 625

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py vet
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 5

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 625
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/625-tunes-are-pointed-to/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    625-tunes-are-pointed-to: the remote gate warns: the gate mirror's Actions budget runs out in about 0.5 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

### Call 6

Command:
    git log --oneline -5 main
Exit: 0
Output:
    213d9395 Close 616-factory-tunes-its-settings
    cd5a1037 The factory tunes its own settings from what its runs show
    1ea9d32d File 2026-12-27-14, 2026-12-27-15
    a6092e88 Close 623-newest-notes-and-ready-at-begin
    2a1d506d An issues register shows its newest notes, and an addition's ready-at-begin test reads as meant

