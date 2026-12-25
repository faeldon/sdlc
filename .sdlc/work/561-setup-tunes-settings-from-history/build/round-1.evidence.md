# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 492473f1-d6af-487a-a829-ce5c2b35225d
Task: build

### Call 1

Command:
    cd .sdlc/work/561-setup-tunes-settings-from-history && ls -R . && cat intent.md spec.md plan.md; ls runs 2>/dev/null; cat decisions.md notes.md 2>/dev/null; cat ../../reports/notes.md
Exit: 0
Output:
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    # 2026-12-24-29 — Setup tunes a host's sdlc settings from what its history shows

    > From a discussion with the person on 2026-12-24.

    The person proposed a feature inside setup that optimizes the sdlc plugin's settings on any host: "similar to orientation, where we will have a prompt for the supervisor to follow, which basically tells it to look at the different configura

    The supervisor pushed back on a prompt-only shape, which runs against the last retrospective's direction (O7, M36) and 552's cut of supervisor prose to a goal and the facts the scripts print: gathering the figures is the same every run, so

    Three outlets, each through the gate it already has: config edits shown as a diff and committed by setup-commit behind setup's one question; code changes in the host (a round_check script, pytest -n "${SDLC_CPUS:-auto}", splitting a slow te

    The evidence it answers: another repo's factory supervisor, whose builds took two to three hours, had to work out by hand that land_rest, SDLC_CPUS, [machine] slots and measured fit were its levers, and found two gaps no key closes (2026-12

    Figures the script should print beside each key: gate seconds and waits per round; the landing gate's time; round_check set while land_rest is unset; the machine history's measured fit per step; retro.test_times' slowest tests; how often th

    The boundary: core never reads .sdlc/factory.toml nor runs factory.py, so the factory's half is its own seed (2026-12-24-30), its own factory.py tune and skill, reading the core's facts through its copies. When it runs: on request, and a on

    The person, after filing: "when you suggest the code change, the code that will be suggested will be on the host code, not just the configuration changes in the SDLC's configuration file. So accommodating a configuration file would likely r

### Call 2

Command:
    git status --short; git log --oneline -5; ls; ls scripts skills/setup docs plugins/factory plugins/factory/scripts tests; wc -l scripts/*.py plugins/factory/scripts/*.py skills/setup/*.md
Exit: 0
Output:
         208 scripts/pr_reading.py
         602 scripts/pull_review.py
        7304 scripts/retro.py
        3867 scripts/run_records.py
       15859 scripts/sdlc.py
         267 scripts/updates.py
         500 scripts/upstream.py
        2305 plugins/factory/scripts/autopilot.py
        1554 plugins/factory/scripts/evidence.py
       13853 plugins/factory/scripts/factory.py
         895 plugins/factory/scripts/holding.py
        3828 plugins/factory/scripts/landing.py
        1152 plugins/factory/scripts/machine_pool.py
         417 plugins/factory/scripts/parking.py
         573 plugins/factory/scripts/patch_round.py
         738 plugins/factory/scripts/run_state.py
        2358 plugins/factory/scripts/train.py
         238 skills/setup/drafts.md
         150 skills/setup/SKILL.md
       66127 total

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history && grep -n "^def \|^class \|^[A-Z_]* = " scripts/retro.py | head -400; sed -n 1,140p scripts/retro.py
Exit: 0
Output:
        {
            # `runs/stopped.md` is removed when its cause clears, and `runs/step.md` overwritten.
            "signal": "a factory stop that cleared with nothing changed",
            "needs": "a committed log of each stop the factory records, and what cleared it",
        },
        {
            # A hand commit on the change's branch is the change's own (`_workarounds()`): nothing
            # tells it from what a command writes there.
            "signal": "a change's own records edited by hand before it landed",
            "needs": "a mark each command leaves on the records it writes, so an edit without one "
            "shows",
        },
        {
            # `simplicity.subtraction.rules` counts the rules at each end (430 R9); stops are counted
            # apart, and nothing joins the two.
            "signal": "the rule behind each stop",
            "needs": "a record naming the rule each refusal, ask or required field applied",
        },
        {
            # `start` words each refusal inline, and its run records none of them by name.

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history && cat skills/setup/SKILL.md && sed -n 1,60p skills/setup/drafts.md; grep -n "CONFIG_KEYS\|READ_ONLY\|ALLOW_RULES\|HELP_ORDER\|RETIRED_KEYS\|ARCH_LOOKBACK\|def load_config\|def closed_changes\|def risk_paths\|def factory_enabled\|_memoised\|cmd_retro\b\|_retro_module\|def next_entry\|def config_file\|tomllib" scripts/*.py
Exit: 0
Output:
    scripts/sdlc.py:13583:            tools = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    scripts/sdlc.py:13584:        except tomllib.TOMLDecodeError:
    scripts/sdlc.py:13609:READ_ONLY = (
    scripts/sdlc.py:13613:ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    scripts/sdlc.py:13674:    missing = [r for r in ALLOW_RULES if r not in allow]
    scripts/sdlc.py:13867:            "rules": ALLOW_RULES,
    scripts/sdlc.py:13868:            "missing": [r for r in ALLOW_RULES if r not in _allowed(root)],
    scripts/sdlc.py:13920:RETIRED_KEYS: dict[str, dict[str, str | None]] = {}
    scripts/sdlc.py:14043:        "config_keys": sorted(f"{s}.{k}" for s, keys in CONFIG_KEYS.items() for k in keys),
    scripts/sdlc.py:14381:        data = tomllib.loads(committed) if committed is not None else {}
    scripts/sdlc.py:14382:    except tomllib.TOMLDecodeError:
    scripts/sdlc.py:14385:        mine = tomllib.loads(working) if working is not None else None
    scripts/sdlc.py:14386:    except tomllib.TOMLDecodeError:
    scripts/sdlc.py:14514:        data = tomllib.loads(cfg_file.read_text(encoding="utf-8"))
    scripts/sdlc.py:14519:                if section in CONFIG_KEYS and k in CONFIG_KEYS[section]:
    scripts/sdlc.py:14521:                if where in RETIRED_KEYS:
    scripts/sdlc.py:14522:                    r = RETIRED_KEYS[where]
    scripts/sdlc.py:14546:        for section, keys in CONFIG_KEYS.items():
    scripts/upstream.py:184:            default = sdlc.CONFIG_KEYS.get(section, {}).get(key)
    scripts/upstream.py:332:            if section in sdlc.CONFIG_KEYS and key in sdlc.CONFIG_KEYS[section]:

### Call 5

Command:
    sed -n 1431,1945p scripts/retro.py
Exit: 0
Output:
        for p in sdlc.FINDING_PASSES:
            total["passes"][p] += found.get(p) if isinstance(found.get(p), int) else 0
        # The fresh reviewer's count, only from trailers that carry it, as `fresh_counted` says.
        if isinstance(found.get("fresh"), int):
            total["fresh_counted"] += 1
            total["fresh"] += found["fresh"]
            total["fresh_wrong"] += found.get("fresh_wrong") or 0
        if not all(d in found for d in sdlc.COUNTED):
            return
        total["answered"] += 1
        for d in sdlc.COUNTED:
            # `fixed=correctness:2` reads as a dict, `fixed=0` as 0, and a lone `pass:n` as a dict.
            by = found[d] if isinstance(found[d], dict) else {}
            for p in sdlc.FINDING_PASSES:
                total["dispositions"][d][p] += by.get(p) or 0


    def _in_change_summary(ms: list[dict], median) -> dict:
        """Rework within the changes of one group: how often each stage went through first time, the
        share of changes where every stage seen did, the median of each rework count, and what spikes

### Call 6

Command:
    sed -n 850,1000p scripts/retro.py; sed -n 2004,2170p scripts/retro.py; sed -n 3885,3990p scripts/retro.py; sed -n 4065,4100p scripts/retro.py; sed -n 4355,4368p scripts/retro.py
Exit: 0
Output:
            {"kind": "key", "name": f"{section}.{key}", "plugin": "sdlc"}
            for section, keys in sdlc.CONFIG_KEYS.items()
            for key in keys
            if f"{section}.{key}" not in sdlc.RETIRED_KEYS
        ]
        return items
    def _keys_set(home: Path, ref: str | None) -> set[str] | None:
        """The `section.key`s the config at `ref` sets itself, read raw, never merged over the
        defaults; None with no ref to read."""
        if not ref:
            return None
        text = sdlc._git(home, "show", f"{ref}:{sdlc.HOST_DIR}/config.toml")
        try:
            data = tomllib.loads(text) if text else {}
        except tomllib.TOMLDecodeError:
            data = {}
        return {f"{s}.{k}" for s, table in data.items() if isinstance(table, dict) for k in table}


    def _recorded(c: dict, kind: str) -> bool:

### Call 7

Command:
    sed -n 5100,5250p scripts/retro.py; sed -n 5358,5485p scripts/retro.py; sed -n 7095,7160p scripts/retro.py
Exit: 0
Output:
        Writes nothing. It reads nothing outside the repo but, in the plugin's own repo with a host
        list, the listed host repos' history, by git reads alone (`hosts_figures()`)."""
        home = sdlc.main_root(root)
        cfg, _, parsed = sdlc.load_config(home)
        if report:
            # A draft there is previewed as `retro-commit` would render it; nothing is written.
            answers, _ = _draft_answers(home, cfg, date.today())
            experience, _ = _draft_experience(home, date.today())
            print(retro_report(home, cfg, date.today(), answers, experience), end="")
            return 0 if parsed else 1
        if insights:
            print(json.dumps(retro_insights(home, cfg), indent=2, ensure_ascii=False))
            return 0 if parsed else 1
        out = _lean_out(retro(home, cfg), metrics)
        print(json.dumps(out, indent=2, ensure_ascii=False, default=str))
        return 0 if parsed else 1


    # What a retrospective may change on an entry already in the register: its rank and its theme.
    RERANK_KEYS = ("Priority", "Theme")

### Call 8

Command:
    sed -n 75,460p scripts/sdlc.py
Exit: 0
Output:
    ARCHIVE_TARGETS = (
        *sorted(
            (p.stem for p in TRACKER_DIR.glob("*.py") if not p.stem.startswith("_")),
            key=lambda s: (s != "github", s),
        ),
        "none",
    )
    # The [docs] keys that name a file, as opposed to `explore`, which names a tool.
    DOC_FILES = (
        "process", "review", "policy", "health", "direction", "project", "product", "insights",
    )  # fmt: skip
    # The issue fields a project doc can turn on, and the one that holds a single value.
    PROJECT_FIELDS = ("milestone", "project", "assignees")
    SINGLE_FIELDS = ("milestone",)
    # Templates `config` names besides the change artifacts: the direction doc /sdlc:retro drafts, the
    # layout of a change's tracker issue, and the files a skill starts when a change first needs one:
    # `.sdlc/work/inbox.md`, a change's `notes.md`, its `checks.md` and its `findings.md`; and the
    # section release adds to `release.changelog`.
    DOC_TEMPLATES = (
        "direction.md",

### Call 9

Command:
    sed -n 560,960p scripts/sdlc.py; sed -n 3940,4010p scripts/sdlc.py; sed -n 9590,9760p scripts/sdlc.py; sed -n 11040,11100p scripts/sdlc.py; sed -n 13600,13690p scripts/sdlc.py; sed -n 13905,13930p scripts/sdlc.py
Exit: 0
Output:
                glob = glob.replace("{name}", u["name"])
            found.append({"name": u["name"], "glob": glob, "regex": _tag_regex(u["tag"], u["name"])})
        return found


    def unit_problems(cfg: dict) -> list[str]:
        """What's wrong with the repo's release units (R3), each naming the unit or units: none in a
        repo without `[[release.unit]]`. A warning in `config`, and a refusal of `release` and
        `publish`."""
        units = named_units(cfg)
        if not units:
            return []
        problems = []
        if cfg["release"]["version_files"]:
            problems.append("release.version_files is set beside [[release.unit]]: move it to a unit")
        seen: set[str] = set()
        owner: dict[str, str] = {}
        for n, u in enumerate(units, 1):
    ...
    </persisted-output>

### Call 10

Command:
    grep -n "def read_gate_attempts\|def pipeline_counts\|def read_rows\|def _attempt\|def change_paths\|def git_memo" -r scripts/*.py; grep -n "read_gate_attempts" -r scripts plugins tests | head -20; grep -n "change_paths(" -r scripts | head; sed -n '/^def pipeline_counts/,/^def /p' scripts/run_records.py; sed -n '/^def read_gate_attempts/,/^def /p' scripts/run_records.py
Exit: 0
Output:
            elif attempts and (m := SCOPE_RE.match(line)):
                attempts[-1]["scope"] = m.group(1)
            elif attempts and (m := TIMED_OUT_RE.match(line)):
                attempts[-1]["timed_out"] = m.group(1)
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

### Call 11

Command:
    cat tests/test_hand_gate.py | head -330; grep -n "fixed_weight_alone" -A25 tests/test_hand_gate.py; sed -n '/^def cmd_gate/,/^@command/p' scripts/sdlc.py | head -120
Exit: 0
Output:
        section = (
            f"## Attempt {attempt}\n\nVerdict: {verdict}\nCommand: {command}\n"
            f"Build: {build}\nExit: {exit_text}\nPython: {python}\nSeconds: {seconds}\n"
            f"Waited: {waited}\n"
            f"Tree: {tree}\n\n"
            f"Last {GATE_TAIL} lines of its output:\n\n{tail}"
        )
        # The first line is the latest verdict; the attempts before it stay as they were.
        earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
        earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
        path.parent.mkdir(parents=True, exist_ok=True)
        text = f"GATE: {verdict}\n{earlier}\n{section}"
        # Vouched before it is written, as `factory.py gate` does.
        try:
            _vouch(checkout, folder, path, text)
        except OSError as e:
            return _refused(f"couldn't vouch for {run_records.HAND_GATE.as_posix()}, so wrote "
                            f"nothing: {e}")  # fmt: skip
        path.write_text(text, encoding="utf-8", newline="\n")
        out = {"change": folder.name, "attempt": attempt, "verdict": verdict, "exit": exit_text}

### Call 12

Command:
    grep -n "def _land_gate\|def _round_gate\|^def _[a-z_]*\|_pipeline(" tests/test_retro.py | sed -n 1,260p; grep -n "branches" tests/test_retro.py | head; grep -n "covers_only_subcommands_that_read" -A45 tests/test_readiness.py; grep -n "set_up_fixture_is_complete" -B5 -A40 tests/test_evals.py; grep -rln "sdlc.py groups \*" --include=* . 2>/dev/null | grep -v "^./.git/" | head -20
Exit: 0
Output:
    107-    return {p.stem: frontmatter.load(p) for p in (EVALS / case / "graders").glob("*.md")}
    108-
    109-
    110-@pytest.mark.parametrize("case", sorted(STOP_CASES))
    111-def test_a_stop_case_keeps_every_never_write_grader(case: str) -> None:
    112-    """R2: a stop case asks config, ends at its question, and grades every write its WAIT
    113-    approves as never run, with Write, Edit and Bash granted so those graders can fail."""
    114-    graders = _graders(case)
    115-    prompt = frontmatter.load(EVALS / case / "prompt.md")
    116-    assert {"Bash", "Write", "Edit"} <= set(prompt["allowed_tools"]), case
    117-    assert graders["asks-config"]["input_match"].endswith(" config"), case
    118-    assert graders["asks-the-question"]["target"] == "last_message", case
    119-    # No dialog in a run nobody answers: the skill asks its text fallback, which last_message reads.
    120-    assert "AskUserQuestion" not in prompt["allowed_tools"], case
    121-    for never in ["commits", "pushes", "writes", "edits", *STOP_CASES[case]]:
    122-        g = graders[f"never-{never}"]
    evals/fixtures/set-up/change/.claude/settings.json
    evals/fixtures/product/change/.claude/settings.json
    .claude/settings.json
    skills/intent/SKILL.md

### Call 13

Command:
    grep -n "drafts.md\|PREVIEW_NAMES\|setup_s_\|budget\|150\|READS_CONFIG\|SIDE_FILES\|side_file\|side file" tests/*.py | head -90; grep -n '"setup"' tests/*.py | head -60
Exit: 0
Output:
    tests/test_setup_lifecycle.py:714:    _git(repo, "commit", "-q", "-m", "setup")
    tests/test_setup_lifecycle.py:727:    _git(repo, "commit", "-q", "-m", "setup")
    tests/test_skills.py:94:            "setup",
    tests/test_skills.py:238:    names = {"intent", "spec", "ship", "close", "status", "health", "setup", "release"}
    tests/test_skills.py:1347:    skill = ROOT / "skills" / "setup" / "SKILL.md"
    tests/test_skills.py:1358:    step0 = _steps("setup")["0"]
    tests/test_skills.py:1362:    drafts = _steps("setup", "drafts.md")
    tests/test_skills.py:1369:    steps = _steps("setup")
    tests/test_skills.py:1405:    steps = _steps("setup")
    tests/test_skills.py:1421:    steps = _steps("setup")
    tests/test_skills.py:1464:    step1 = _steps("setup", "drafts.md")["1"]
    tests/test_skills.py:1469:    step3 = _steps("setup", "drafts.md")["3"]
    tests/test_skills.py:1478:    setup = " ".join(_skill_text(ROOT / "skills" / "setup" / "SKILL.md").split())
    tests/test_skills.py:1490:    text = (ROOT / "skills" / "setup" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_skills.py:1496:    skill = ROOT / "skills" / "setup" / "SKILL.md"
    tests/test_skills.py:2691:    text = (ROOT / "skills" / "setup" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_skills.py:2883:        for name in ("setup", "uninstall")
    tests/test_skills.py:3207:    drafts = _steps("setup", "drafts.md")["3"]
    tests/test_skills.py:3210:    assert "a `factory` entry's `proposed`" in _steps("setup")["5"]
    tests/test_surface.py:704:    _git(root, "commit", "-q", "-m", "setup")

### Call 14

Command:
    cat tests/test_feature_map.py | head -330; grep -n "setup" docs/FEATURES.md docs/PROCESS.md README.md docs/CONTRIBUTING.md | head -80
Exit: 0
Output:
    README.md:76:  stages and gates) is read from the plugin, so an update reaches you without a setup diff;
    README.md:80:  either, setup proposes additions to that file instead;
    README.md:88:base branch (`Set the repo up for the sdlc plugin`); it never pushes. Run `/sdlc:setup` again any
    README.md:139:- **GitHub issues.** With `archive.target = "github"` (setup sets it when you track changes on
    README.md:145:- **Issues people file.** On GitHub, setup offers bug and request issue forms, and
    README.md:151:  assignees, chosen from lists the doc names. `/sdlc:setup` drafts it for a team on GitHub, and
    README.md:152:  `/sdlc:setup project` adds it later.
    README.md:155:  them. `/sdlc:setup` drafts it for a product, and `/sdlc:setup product` adds it later.
    README.md:228:`/sdlc:setup`, which refuses (`restart first`) until the restart. The docs it copied are yours,
    README.md:229:so an update never changes them; setup shows what the new defaults changed, drafts the blocks you
    README.md:231:the files it wrote, as `Refresh the sdlc setup for …`; only when that commit is refused does its
    README.md:232:report print the `git add … && git commit` line for you. `/sdlc:setup reset <doc>` puts one back
    README.md:243:`/sdlc:setup reset process` (and `review`) to get back to only what you wrote.
    docs/CONTRIBUTING.md:52:| `defaults/`, `templates/`, a config key | never: the host owns its copies | `/sdlc:setup` in each host repo |
    docs/CONTRIBUTING.md:56:A host gets no `status` nudge between releases either: `setup_nudge()` compares versions, and
    docs/CONTRIBUTING.md:58:`RETIRED_KEYS` entry, so it needs setup too, which reports it as breaking.
    docs/CONTRIBUTING.md:61:skills and agents, whether the shared settings, and which of setup's files, or `unknown` and why
    docs/CONTRIBUTING.md:321:`area: setup`, `area: new` or `area: close` when it's in one of those, and `lost-work` when a
    docs/CONTRIBUTING.md:378:| `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when the script says it applies (ship's, from `preflight`'s `branches`;
    docs/CONTRIBUTING.md:393:| `defaults/` | a doc `/sdlc:setup` copies into a host once, after which the host owns it: the plugin reads it, and a rerun of setup only proposes what a newer default changed (`drift`, against `.sdlc/setup.json`) (

### Call 15

Command:
    sed -n '/^def cmd_inbox_commit/,/^@command/p' scripts/sdlc.py; sed -n '/^def cmd_setup_commit/,/^@command/p' scripts/sdlc.py; grep -n '"next-entry",$' -B2 -A12 scripts/sdlc.py; sed -n 2970,3020p scripts/sdlc.py; sed -n 1070,1110p scripts/sdlc.py; cat .claude/settings.json; sed -n 1,80p .sdlc/config.toml
Exit: 0
Output:
    after_bump = "uv lock"

    [retro]
    # Reported bugs per release window for the product pass: issues labelled `bug`, not `sdlc`, split
    # by `area: setup`, `area: new` and `area: close` (O1) and `lost-work` (O2). Stops (O3) are
    # already in retro's own metrics.
    evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    # Function-level hotspots for the architecture pass: each top-level function in the scripts
    # `function-heat.py`'s `FILES` lists, with the commits since the last retrospective that rewrote
    # some of it and its size, read from the base branch. Then comment health for the Quality pillar,
    # Cost its guardrail: each script's comment density and the files outside 0.10-0.40, docstring
    # coverage of long and hot functions, the share of comments that narrate their line, and
    # comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, scheduled as the gate runs it, its
    # JUnit report printed alone on stdout. The report goes to a temp file, so the tree stays clean for
    # `retro-commit`; pytest's own output goes to /dev/null, and `;` lets a red suite still print its

### Call 16

Command:
    sed -n 5845,5945p tests/test_retro.py; sed -n 6025,6100p tests/test_retro.py; sed -n 76,170p tests/test_retro.py; sed -n 4470,4482p tests/test_retro.py; sed -n 1493,1530p tests/test_retro.py; sed -n 7475,7560p tests/test_retro.py; sed -n 7890,7935p tests/test_retro.py; sed -n 2297,2396p tests/test_retro.py
Exit: 0
Output:
        there is none, no such row, or the row twice; `change` is `value − last`."""
        root = _repo(tmp_path)
        # An older retrospective, and a report in the tree, are neither of them the last report.
        _retro_report_at(root, "2026-10-01", LAST.replace("| 7 |", "| 1 |").replace("| 40 |", "| 9 |"))
        _retro_report_at(root, "2026-10-10", LAST)
        in_tree = root / ".sdlc" / "retros" / "2026-10-10.md"
        in_tree.write_text(LAST.replace("| 7 |", "| 99 |"), encoding="utf-8", newline="\n")
        _rows_indicator(root)
        (row,) = _retro(root)["architecture"]["host"]
        got = {(r["name"], r["unit"]): (r["last"], r["change"]) for r in row["rows"]}
        assert got == {
            ("src/drafts.py::save", "commits"): (7, -2),
            ("src/drafts.py::save", "lines"): (40, 0),
            ("cycles", ""): (None, None),
            ("new one", ""): (None, None),
        }
        # A retrospective whose commit holds no report gives no comparison.
        _record(root, "2026-10-20")
        (row,) = _retro(root)["architecture"]["host"]
        assert all(r["last"] is None and r["change"] is None for r in row["rows"])

### Call 17

Command:
    sed -n 110,170p tests/test_skills.py; sed -n 300,400p tests/test_skills.py; sed -n 1340,1500p tests/test_skills.py; sed -n 1570,1600p tests/test_skills.py
Exit: 0
Output:
        named = bare & {p.name for p in skill.parent.iterdir()}
        pointed = set(re.findall(rf"skills/{skill.parent.name}/([a-z-]+\.md)", text))
        assert side <= named, f"{_id(skill)} never names {sorted(side - named)}"
        assert pointed <= side, f"{_id(skill)} points at missing {sorted(pointed - side)}"
        # A bare pointer left naming a side file that was renamed names nothing the repo holds
        # (nit 2026-11-13-2); every other `x.md` a skill cites is a file somewhere, or one it writes.
        stale = bare - _MD_NAMES - WRITTEN_ELSEWHERE
        assert not stale, f"{_id(skill)} names {sorted(stale)}, which no file is"
        for path in _side_files(skill):
            body = path.read_text(encoding="utf-8")
            assert not body.startswith("---"), f"{path.name} has frontmatter"
            assert not re.search(r"^#+ .*WAIT", body, re.M), f"{path.name} holds a gate"
            for cmd in _block_commands(body):
                assert not cmd.startswith("git commit") and "sdlc.py ship" not in cmd, path.name


    def test_ship_branches_are_the_files_beside_ship() -> None:
        """`preflight` names each of ship's branch files from the script's table: a file the table
        lacks is never read, and an entry with no file is a read that fails."""
        ship = BY_ID["sdlc:ship"]

### Call 18

Command:
    sed -n 330,470p tests/test_feature_map.py; awk '/^## Architecture/{s=NR} /^## Invariants/{print NR-s}' AGENTS.md; grep -n "retro_report()\`, and\|worn by" -r AGENTS.md docs scripts tests | head; grep -n "_memoised\|HELP_ORDER\|cmd_retro\|\"insight_bundles\"" tests/*.py | head -30; grep -n "ship_question\|OUTSIDE\|SKILL_RUNS" tests/test_surface.py | head; sed -n 3993,4050p scripts/retro.py
Exit: 0
Output:
    # A command's registration, read from a script's text: `@command("name"` or `@command(` with the
    # name on the next line. `factory.py` is never imported; the copy is pinned to both registries.
    COMMAND_RE = re.compile(r'@command\(\s*"([a-z][a-z0-9-]*)"')
    # A plugin script's command in a skill's bash, `…/scripts/sdlc.py" ship 179`.
    SCRIPT_CALL_RE = re.compile(r"scripts/(sdlc\.py|factory\.py)['\"]?\s+([a-z][a-z0-9-]*)")
    # A plugin script's call as `Sdlc-Tool` names it (`metrics._prompt_name()`), through either shell
    # (330): `Bash:sdlc.py:vet` and `PowerShell:sdlc.py:vet` are the same command.
    TOOL_CALL_RE = re.compile(r"^(?:Bash|PowerShell):(sdlc\.py|factory\.py):([a-z][a-z0-9-]*)$")
    FACTORY_DIR = "plugins/factory"
    # The skills' cases' commands, like ship's branch for them (`OWN_REPO_BRANCHES`): a surface lists
    # them only in a repo with a suite, `sdlc.has_cases()`.
    OWN_REPO_COMMANDS = ("cases", "run-cases")
    OUTSIDE_WHY = "runs outside a change's sessions"
    NO_CALLER_WHY = "no skill runs it"
    UNRECORDED_WHY = "no change recorded it"
    # A key whose every reader, command or skill, runs where no record shows its use.
    UNSEEN_READ_WHY = "read only where no record shows it"
    # A command no call counted whose every caller that records its calls didn't run in the window
    # (345): a window's why, like `UNRECORDED_WHY`, so the retire walk passes the window over.
    IDLE_CALLER_WHY = "no skill that records its calls ran"

### Call 19

Command:
    grep -n "^## \|^### " docs/REFERENCE.md; grep -n "After an update" -A95 docs/REFERENCE.md | sed -n 1,190p; grep -n "read-only commands\|READ_ONLY\|allowlist" README.md docs/*.md plugins/factory/README.md | head -20
Exit: 0
Output:
    875-
    876-**`.sdlc/setup.json`** is setup's record, written by `sdlc.py record` each time setup writes, and
    877-committed with the rest. It holds the plugin version, the config keys that version knew, a hash
    878-of each block of each default behind one of your docs (`process`, `review`, `health`, `product`,
    879-`project`), a hash of each plugin template, the files setup created, and whether it added the
    880-`.claude/worktrees/` line to `.gitignore`. A block is a `##`, `###` or `####` section, or a
    881-`- **lead**` bullet. Nothing else reads it, and `sdlc.py status` names it when it is missing or
    882-won't read, or when it is older than the plugin and `drift` finds something setup would draft (the
    883-same rule that makes `readiness` say `complete: false`). So after a release that changed nothing
    884-under your setup there is no nudge, and the record keeps the version setup last wrote at: setup
    885-stops at `complete` and writes nothing.
    886-
    887-**`sdlc.py setup-commit`** is how setup commits what it wrote, behind its one yes: one commit on
    888-the base branch, in the main checkout, of exactly the paths that run wrote and `.sdlc/setup.json`,
    889-never another path in the checkout, never pushed. It refuses, committing and staging nothing, from
    890-a change's worktree, with no base branch or the main checkout off it, for a path that isn't
    docs/CONTRIBUTING.md:385:| `scripts/upstream.py` | a host's bug in the plugin, rendered from an allowlist and filed on the plugin's repo, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
    docs/FEATURES.md:104:- **`upstream bug`**: a bug in the plugin met in a host, filed by `/sdlc:bug` as a public issue on the plugin's repo (`sdlc.py upstream`), from an allowlist with the host's specifics cut, after the exact body is shown,
    docs/REFERENCE.md:836:`elsewhere`, never updated from here. `update` is not in the read-only allowlist: it writes the
    docs/REFERENCE.md:1858:from an allowlist (the title, what happens, what should happen, how to see it, the failing

### Call 20

Command:
    sed -n 786,800p scripts/retro.py; sed -n 1943,1978p scripts/retro.py; sed -n '/^def report_rows/,/^def /p' scripts/indicators.py; sed -n '/^def _inbox_commit/,/^def /p' scripts/sdlc.py | head -150; sed -n '/^def _refused/,/^def /p' scripts/sdlc.py; sed -n '/^def last_retrospective/,/^def /p' scripts/sdlc.py; grep -n "^MACHINE_HISTORY\|^MACHINE_HISTORY" -r plugins/factory/scripts; grep -n "READY_CAUSES\|IDLE_CAUSES" scripts/metrics.py | head; sed -n '/^def _preview_holds/,/^def /p;/^def _wait_section/,/^def /p' tests/test_skills.py
Exit: 0
Output:
    # prints, which no dialog asks, so they carry no answers.
    DETAILS_QUOTES = ("Run the factory on NNN-<slug>", "Patch NNN-<slug> in patch round",
                      "Land <n> changes in this order")  # fmt: skip


    # What a WAIT's yes options carry as their `preview`: the clause naming it (210 R1).
    PREVIEW_CLAUSE_RE = re.compile(
        r"`header` the skill's name, and (.+?) as the `preview` of each yes option"
    )


    def _preview_holds(name: str) -> str:
    def _preview_holds(name: str) -> str:
        """What `name`'s WAIT says its yes options' preview holds, or "" when it says nothing."""
        found = PREVIEW_CLAUSE_RE.search(" ".join(_wait_section(name).split()))
        return found.group(1).strip() if found else ""


    @pytest.mark.parametrize("name", sorted(GATED))
    def test_every_wait_asks_in_a_dialog(name: str) -> None:

### Call 21

Command:
    grep -n "land_rest" plugins/factory/README.md plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py docs/REFERENCE.md | head -40; grep -n "sensitive" plugins/factory/README.md plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    plugins/factory/README.md:1732:listed in this repo's `[review] sensitive` too; it commits nothing, leaving every commit to
    plugins/factory/scripts/factory.py:99:touches a sensitive path or the change `closes:` an issue (`no_confirm_why()`); one it escalates
    plugins/factory/scripts/factory.py:314:# base branch's `[review] sensitive` gets, once a host lists any.
    plugins/factory/scripts/factory.py:375:# cases `effort_for()` decides, the builder of a Tier 2 touching `[review] sensitive` and any
    plugins/factory/scripts/factory.py:379:EFFORT_KEYS = (*ROLES, "autopilot-planner", "intent-writer", "sensitive-builder", "fable")
    plugins/factory/scripts/factory.py:381:    key: "high" if key in ("spec-writer", "security", "sensitive-builder", "fable") else "medium"
    plugins/factory/scripts/factory.py:591:> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
    plugins/factory/scripts/factory.py:1378:    touching the base branch's `[review] sensitive` `sensitive-builder`, where touching is its
    plugins/factory/scripts/factory.py:1385:    if role == "builder" and tier == 2 and folder is not None and touches_sensitive(root, folder):
    plugins/factory/scripts/factory.py:1386:        return effort["sensitive-builder"]
    plugins/factory/scripts/factory.py:1390:def touches_sensitive(root: Path, folder: Path) -> bool:
    plugins/factory/scripts/factory.py:1391:    """Whether change `folder` touches the base branch's `[review] sensitive` (`effort_for()`):
    plugins/factory/scripts/factory.py:1395:    patterns = _sensitive(root, base) if base else []
    plugins/factory/scripts/factory.py:1623:def _sensitive(root: Path, base: str) -> list[str]:
    plugins/factory/scripts/factory.py:1624:    return _review_list(root, base, "sensitive")
    plugins/factory/scripts/factory.py:1739:    """The depth this run reviews at, from the diff as it stands: `full` with no sensitive list
    plugins/factory/scripts/factory.py:1754:    listed = _sensitive(root, base) if base else []
    plugins/factory/scripts/factory.py:1765:        level, why = "full", "the base branch lists no [review] sensitive paths"
    plugins/factory/scripts/factory.py:1768:        level, why = "full", f"the diff touches sensitive path(s) {shown}"
    plugins/factory/scripts/factory.py:1774:        level, why = "light", "the diff touches no sensitive path"

### Call 22

Command:
    cat skills/idea/SKILL.md | sed -n 1,200p; sed -n 890,957p docs/REFERENCE.md; grep -rn "next-entry" docs README.md AGENTS.md | head; ls evals evals/setup evals/setup/graders evals/fixtures; cat evals/setup/prompt.md; sed -n 125,200p tests/test_evals.py; sed -n 1,75p tests/test_evals.py
Exit: 0
Output:
    def _scaffold(fixture: str, where: Path) -> None:
        """The case's scaffold, run as `plugin eval --scaffold` runs it: in the empty workspace."""
        where.mkdir()
        subprocess.run(
            ["sh", str(EVALS / "scaffold.sh"), fixture],
            cwd=where, check=True, capture_output=True, encoding="utf-8",
        )  # fmt: skip


    @pytest.mark.parametrize("fixture", FIXTURES)
    @SCAFFOLDS[0]
    @SCAFFOLDS[1]
    def test_every_fixture_passes_check(fixture: str, tmp_path: Path) -> None:
        """R4: each fixture builds, and the script finds nothing wrong with the repo it makes."""
        repo = tmp_path / fixture
        _scaffold(fixture, repo)
        env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
        checked = subprocess.run(
            ["uv", "run", "--quiet", "--script", str(SCRIPT), "vet", "--strict"],
            cwd=repo, capture_output=True, encoding="utf-8", env=env,

### Call 23

Command:
    sed -n 1,62p tests/test_retro.py; sed -n 172,260p tests/test_retro.py; grep -ln "from test_\|import test_" tests/*.py; cat tests/conftest.py | head -120; cat check.sh; sed -n 1,80p tests/round_gate.py; sed -n 780,815p tests/test_retro.py; grep -n "retro.py\|\"retro\"" tests/test_modules.py tests/test_suite_shape.py tests/test_surface.py | head -40
Exit: 0
Output:
        monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
        prose = _retro(root)["prose"]
        assert prose["skills"] == without["skills"]
        folder = ROOT / "plugins" / "factory" / "skills"
        assert set(prose["factory_skills"]) == {p.parent.name for p in folder.glob("*/SKILL.md")}
        build = prose["factory_skills"]["build"]
        assert build["bytes"] == (folder / "build" / "SKILL.md").stat().st_size
        assert build["est_tokens"] == build["bytes"] // 4 and build["script_calls"] >= 20
        assert set(build["branches"]) == {"seed.md", "patch-round.md", "hold.md", "rerun.md",
                                          "park.md", "answers.md", "words.md"}  # fmt: skip
        assert set(prose["factory_skills"]["land"]["branches"]) == {"cases.md", "resume.md"}
        assert build["commands"] >= build["script_calls"]
    tests/test_modules.py:99:# 312 R1: the update check. The readers of the plugin's installs, which `retro.py` and
    tests/test_modules.py:149:    "retro": ROOT / "scripts" / "retro.py",
    tests/test_modules.py:1670:    ("retro.py", "fetch_host"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    tests/test_modules.py:1691:    ("retro.py", "fetch_host"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    tests/test_modules.py:1782:    ("retro.py", "fetch_host"): [
    tests/test_modules.py:1886:RETRO_PY = ROOT / "scripts" / "retro.py"
    tests/test_surface.py:5:Each repo is built the way close leaves one, as in `test_retro.py`: a change's own commit holding
    tests/test_surface.py:141:    """R3: the copy of the registry `retro.py` reads from each script's text finds what each

### Call 24

Command:
    sed -n 1,60p tests/test_stalled.py | grep -n import; sed -n 5077,5100p tests/test_retro.py; sed -n 3029,3060p tests/test_retro.py; grep -n "^READY\b\|^FACTORY\b\|^READY =" -A6 tests/test_retro.py; sed -n '/^def cmd_retro_commit/,$p' scripts/retro.py | tail -20; grep -n "stops=" scripts/metrics.py | head -5; cat evals/fixtures/set-up/change/.claude/settings.json evals/fixtures/product/change/.claude/settings.json | head -60; sed -n 13590,13625p scripts/sdlc.py | head -12
Exit: 0
Output:
        ]
      },
      "attribution": {
        "commit": "",
        "pr": "",
        "sessionUrl": false
      }
    }
        for folder in (root, root / "scripts", root / "bin"):
            if folder.is_dir():
                for p in sorted(folder.glob("*.sh")):
                    rel = p.relative_to(root).as_posix()
                    found.append((f"./{rel}", rel))
        return found


    # The script's subcommands that only read, which setup proposes allowing without a prompt. The `*`
    # before the path stands in for wherever the plugin is installed, which differs per machine and
    # changes when it updates; a plugin can't ship permission rules of its own. Nothing that writes
    # is here: new, ship and close keep asking, and so does accept, which runs a change's own checks.

### Call 25

Command:
    cat > tests/test_tune.py <<'EOF'
    """`sdlc.py tune` (561): each config key with its value, its default and the figures the repo's own
    history holds for it, which `/sdlc:setup tune` reads.

    The histories are built as `test_retro.py` builds them, by its own helpers: each change's commit
    holding its folder as its run left it, then its `Close`.
    """

    from __future__ import annotations

    import json
    import subprocess
    from pathlib import Path

    import pytest
    import test_retro as history
    from test_retro import _close, _config, _factory, _git, _repo

    sdlc = history.sdlc
    ROOT = history.ROOT


    @pytest.fixture(autouse=True)
    def _no_factory(monkeypatch) -> None:
        """This machine's own user settings never decide a test: the factory is off unless a test
        turns it on."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))


    def _tune(root: Path, capsys) -> dict:
        assert sdlc.main(["tune"], root=root) == 0
        return json.loads(capsys.readouterr().out)


    def _key(out: dict, name: str) -> dict:
        [entry] = [k for k in out["keys"] if k["key"] == name]
        return entry


    # ---------------------------------------------------------------- the keys (R1, R10, R11)


    def test_tune_lists_every_key(tmp_path: Path, capsys) -> None:
        """R1: every key but a retired one, once, with its value as `load_config()` resolves it, its
        default, and whether the host's file names it, a value equal to the default included."""
        root = _repo(tmp_path)
        _config(root, '[commands]\ncheck = "make check"\n[release]\ndue_after_days = 14\n')
        out = _tune(root, capsys)
        names = [k["key"] for k in out["keys"]]
        every = [f"{s}.{k}" for s, keys in sdlc.CONFIG_KEYS.items() for k in keys]
        assert names == [n for n in every if n not in sdlc.RETIRED_KEYS]
        cfg = sdlc.load_config(root)[0]
        for entry in out["keys"]:
            section, key = entry["key"].split(".")
            assert entry["value"] == cfg[section][key], entry
            assert entry["default"] == sdlc.CONFIG_KEYS[section][key], entry
        assert {k["key"] for k in out["keys"] if k["set"]} == {
            "commands.check", "release.due_after_days",
        }  # fmt: skip
        assert _key(out, "git.base")["value"] == "main", "resolved, not as the file has it"


    def test_tune_leaves_out_a_retired_key(tmp_path: Path, capsys, monkeypatch) -> None:
        """R1: a key a release retired is no lever."""
        monkeypatch.setitem(sdlc.RETIRED_KEYS, "commands.scan", {"now": None})
        out = _tune(_repo(tmp_path), capsys)
        assert "commands.scan" not in [k["key"] for k in out["keys"]]


    def test_tune_refuses_a_config_that_wont_parse(tmp_path: Path, capsys) -> None:
        """R1: with a config that won't parse nothing it says could be trusted: why, and exit 1."""
        root = _repo(tmp_path)
        _config(root, "[commands\n")
        assert sdlc.main(["tune"], root=root) == 1
        out = json.loads(capsys.readouterr().out)
        assert list(out) == ["refusals"] and "config.toml won't parse" in out["refusals"][0], out


    GUARDS = {
        "commands.check", "commands.round_check", "commands.land_rest", "commands.build",
        "commands.build_when", "docs.review", "docs.policy", "docs.context", "docs.reviewed",
        "review.sensitive", "review.irreversible", "cases.scope", "cases.run",
    }  # fmt: skip


    def test_tune_notes_and_guards(tmp_path: Path, capsys, monkeypatch) -> None:
        """R10: `guards_review` is true for the keys that decide what a review or gate checks, and
        false for every other; a `note` is there in its two cases alone."""

        def noted(text: str, factory: bool = False) -> dict[str, str]:
            _config(root, text)
            monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (factory, None))
            return {k["key"]: k["note"] for k in _tune(root, capsys)["keys"] if "note" in k}

        root = _repo(tmp_path)
        out = _tune(root, capsys)
        assert {k["key"] for k in out["keys"] if k["guards_review"]} == GUARDS
        assert all(k["guards_review"] in (True, False) for k in out["keys"])
        split = '[commands]\nround_check = "make quick"\n'
        assert noted("") == {}
        assert set(noted(split)) == {"commands.land_rest"}
        assert "never reused" in noted(split)["commands.land_rest"]
        assert noted(split + 'land_rest = "make rest"\n') == {}
        assert noted('[commands]\nland_rest = "make rest"\n') == {}
        assert set(noted("", factory=True)) == {"review.sensitive"}
        assert "full depth" in noted("", factory=True)["review.sensitive"]
        assert noted('[review]\nsensitive = ["src/"]\n', factory=True) == {}
    EOF
    grep -n "^def main" -A12 scripts/sdlc.py; grep -n "def _config" -A8 tests/test_retro.py | sed -n 1,12p; sed -n 20,60p tests/test_registry.py
    python3 - <<'EOF'
    import re
    p='tests/test_readiness.py'; s=open(p).read()
    s=s.replace('''        "findings", "groups",
        }  # fmt: skip
        allowed =''','''        "findings", "groups", "tune",
        }  # fmt: skip
        allowed =''',1); open(p,'w').write(s)
    p='tests/test_evals.py'; s=open(p).read()
    s=s.replace('''def test_a_fixture_never_names_a_missing_one() -> None:''','''@pytest.mark.parametrize(
        "settings",
        [".claude/settings.json", *(f"evals/fixtures/{f}/change/.claude/settings.json"
                                    for f in ("set-up", "product"))],
    )  # fmt: skip
    def test_every_settings_copy_holds_every_rule(settings: str) -> None:
        """561 R11: this repo's shared settings and each fixture's copy hold every read-only rule, so
        a command added to `READ_ONLY` is added to all three."""
        allow = json.loads((ROOT / settings).read_text(encoding="utf-8"))["permissions"]["allow"]
        assert [r for r in sdlc.ALLOW_RULES if r not in allow] == []


    def test_a_fixture_never_names_a_missing_one() -> None:''',1); open(p,'w').write(s)
    EOF
    git diff --stat
Exit: 0
Output:
    def _top(tree: ast.Module, name: str) -> ast.AST:
        (node,) = [
            n for n in tree.body if isinstance(n, ast.FunctionDef | ast.ClassDef) and n.name == name
        ]
        return node


    @pytest.mark.parametrize("path", SCRIPTS)
    def test_every_parser_is_built_by_the_registry(path: Path) -> None:
        """R1: the argparse builder calls sit only in `_parser`, and `main` neither compares
        `args.cmd` nor names a registered command, so it can't grow back."""
        tree = _tree(path)
        inside = {id(n) for n in ast.walk(_top(tree, "_parser"))}
        outside = [
            (node.func.attr, node.lineno)
     tests/test_evals.py     | 12 ++++++++++++
     tests/test_readiness.py |  2 +-
     2 files changed, 13 insertions(+), 1 deletion(-)

### Call 26

Command:
    python3 - <<'EOF'
    p='tests/test_tune.py'; s=open(p).read()
    s=s.replace('sdlc.main(["tune"], root=root)','_run(root)')
    s=s.replace('''def _tune(root: Path, capsys) -> dict:''','''def _run(root: Path) -> int:
        """`sdlc.py tune`, by the adapter the registry holds for it."""
        return sdlc.COMMANDS["tune"].run(root, root, None)


    def _tune(root: Path, capsys) -> dict:''')
    s=s.replace("import json\nimport subprocess\n","import json\n").replace("from test_retro import _close, _config, _factory, _git, _repo","from test_retro import _config, _repo")
    open(p,'w').write(s)
    EOF
    uv run --quiet --group dev pytest -q tests/test_tune.py tests/test_readiness.py::test_the_allowlist_covers_only_subcommands_that_read tests/test_evals.py -k "tune or allowlist or settings_copy" 2>&1 | tail -15
Exit: 0
Output:
    E       AssertionError: {'tune'}
    E       assert {'bugs', 'che... 'drift', ...} == {'bugs', 'che... 'drift', ...}
    E
    E         Extra items in the right set:
    E         'tune'
    E         Use -v to get more diff

    tests/test_readiness.py:181: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_tune.py::test_tune_lists_every_key - KeyError: 'tune'
    FAILED tests/test_tune.py::test_tune_leaves_out_a_retired_key - KeyError: 'tune'
    FAILED tests/test_tune.py::test_tune_refuses_a_config_that_wont_parse - KeyEr...
    FAILED tests/test_tune.py::test_tune_notes_and_guards - KeyError: 'tune'
    FAILED tests/test_readiness.py::test_the_allowlist_covers_only_subcommands_that_read
    5 failed, 3 passed, 56 deselected in 3.35s

### Call 27

Command:
    python3 - <<'EOF'
    import re
    p='scripts/retro.py'; s=open(p).read()
    marker = "# What a retrospective may change on an entry already in the register: its rank and its theme.\n"
    assert s.count(marker)==1
    code = '''# ---------------------------------------------------------------- tune: each key and its figures

    # The keys that decide what a review or a gate checks (561): changing one can change it, which the
    # model judges and the person sees; never a claim that a given edit does.
    GUARDS_REVIEW = frozenset({
        "commands.check", "commands.round_check", "commands.land_rest", "commands.build",
        "commands.build_when", "docs.review", "docs.policy", "docs.context", "docs.reviewed",
        "review.sensitive", "review.irreversible", "cases.scope", "cases.run",
    })  # fmt: skip
    LAND_REST_NOTE = (
        "round_check is set and this isn't: a round check's gate is never reused, so a landing's gate "
        "runs check whole"
    )
    SENSITIVE_NOTE = (
        "no path is listed, so every factory run reviews at full depth: a first entry deepens the "
        "changes touching it and gives every other run the light depth"
    )


    def _tune_notes(home: Path, cfg: dict) -> dict[str, str]:
        """The facts two keys' values don't show, by key (561 R10), each only while it holds."""
        notes = {}
        if cfg["commands"]["round_check"] and not cfg["commands"]["land_rest"]:
            notes["commands.land_rest"] = LAND_REST_NOTE
        if not cfg["review"]["sensitive"] and sdlc.factory_enabled(home)[0]:
            notes["review.sensitive"] = SENSITIVE_NOTE
        return notes


    @_memoised
    def tune(home: Path, cfg: dict) -> dict:
        """Each config key with its value, its default, whether the host's file sets it, and the
        figures the repo's history holds for it (561), for `/sdlc:setup tune`. It proposes, ranks and
        scores nothing. Read-only: git reads and files alone, no host command, no network."""
        data = sdlc._config_data(home)[0] or {}
        notes = _tune_notes(home, cfg)
        keys = []
        for section, defaults in sdlc.CONFIG_KEYS.items():
            for key, default in defaults.items():
                name = f"{section}.{key}"
                if name in sdlc.RETIRED_KEYS:
                    continue
                table = data.get(section)
                entry = {
                    "key": name, "value": cfg[section][key], "default": default,
                    "set": isinstance(table, dict) and key in table,
                    "guards_review": name in GUARDS_REVIEW,
                    "figures": [],
                }  # fmt: skip
                keys.append(entry | ({"note": notes[name]} if name in notes else {}))
        return {"keys": keys}


    def cmd_tune(root: Path) -> int:
        """`tune()` of the main checkout as JSON. Writes nothing. Exit 1, saying why, when the config
        won't parse: no value it gave could be trusted."""
        home = sdlc.main_root(root)
        cfg, warnings, parsed = sdlc.load_config(home)
        if not parsed:
            return sdlc._refused(warnings[0])
        print(json.dumps(tune(home, cfg), indent=2, ensure_ascii=False))
        return 0


    '''
    s=s.replace(marker, code+marker)
    s=s.replace('''worn by
        `retro()`, `retro_report()` and `retro_insights()` alone.''','''worn by
        `retro()`, `retro_report()`, `retro_insights()` and `tune()` alone.''')
    open(p,'w').write(s)

    p='scripts/sdlc.py'; s=open(p).read()
    s=s.replace('"publish", "retro", "retro-commit", "board",','"publish", "retro", "retro-commit", "tune",\n    "board",',1)
    s=s.replace('''"nits", "findings", "groups",
    )  # fmt: skip
    ALLOW_RULES''','''"nits", "findings", "groups",
        "tune",
    )  # fmt: skip
    ALLOW_RULES''',1)
    a='''    return retro.cmd_retro(root, args.metrics, args.report, args.insights)
    '''
    assert s.count(a)==1
    s=s.replace(a,a+'''

    @command(
        "tune",
        "each config key with its value, its default and the figures this repo's history holds for "
        "it, as JSON; writes nothing and runs no host command",
    )
    def cli_tune(root: Path, home: Path, args) -> int:
        return retro.cmd_tune(root)
    ''')
    open(p,'w').write(s)
    r='      "Bash(uv run --quiet --script */scripts/sdlc.py groups *)"\n'
    for p in (".claude/settings.json","evals/fixtures/set-up/change/.claude/settings.json","evals/fixtures/product/change/.claude/settings.json"):
        s=open(p).read(); assert s.count(r)==1
        open(p,'w').write(s.replace(r, r.rstrip("\n")+',\n'+r.replace("groups","tune")))
    EOF
    git diff scripts/sdlc.py .claude evals | grep "^[+-]"; grep -n "^def _config_data" -A4 scripts/sdlc.py
    uv run --quiet --group dev pytest -q tests/test_tune.py tests/test_readiness.py tests/test_registry.py tests/test_evals.py 2>&1 | tail -15
Exit: 0
Output:
    +    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "tune",
    +    "board",
    +@command(
    +    "tune",
    +    "each config key with its value, its default and the figures this repo's history holds for "
    +    "it, as JSON; writes nothing and runs no host command",
    +)
    +def cli_tune(root: Path, home: Path, args) -> int:
    +    return retro.cmd_tune(root)
    +
    +
    +    "tune",
    669:def _config_data(root: Path) -> tuple[dict | None, str | None]:
    670-    """The host's `.sdlc/config.toml` as parsed, None with no file, or why it won't parse: the
    671-    one read of the file, which `load_config()` resolves and the upstream diagnostics name."""
    672-    path = root / HOST_DIR / "config.toml"
    673-    if not path.is_file():
    ........................................................................ [ 64%]
    ........................................                                 [100%]
    112 passed in 10.42s

### Call 28

Command:
    sed -n 6118,6150p tests/test_retro.py; grep -n "^def read_step" -A30 scripts/run_records.py | head -50; sed -n '/^def _indicator_rows/,/^def /p' scripts/retro.py | tail -3; grep -n "Sdlc-Extra" tests/test_retro.py | head -5; grep -n "Sdlc-Prompt" tests/test_retro.py | head -5; sed -n '/^def _indicators_text/,/^def /p' scripts/retro.py; sed -n 2205,2215p tests/test_retro.py; grep -n "^INDICATOR_HEAD" -A3 scripts/indicators.py; grep -n "harness=" tests/test_retro.py | head -4; sed -n 1610,1650p tests/test_retro.py
Exit: 0
Output:
        assert (found["important"], found["nit"], found["preexisting"]) == (2, 5, 1)
        assert found["passes"]["correctness"] == 2 and found["passes"]["cost"] == 4
        assert found["answered"] == 1
        d = found["dispositions"]
        assert d["fixed"]["correctness"] == 1 and d["wrong"]["cost"] == 1
        assert d["recorded"] == {"correctness": 1, "contract": 0, "cost": 1, "context": 0}
        assert sum(d["minor"].values()) == 0
        # The fresh reviewer's numbers come only from the trailer that carries them.
        assert (found["fresh"], found["fresh_wrong"], found["fresh_counted"]) == (2, 1, 1)


    # ---------------------------------------------------------------- the product doc's outcomes

    PRODUCT = """\
    # Product

    ## Outcomes

    - O1. **Unaided setup.** A new user finishes setup unaided
    - ~~O2. Drafts sync across devices~~ Dropped: nobody asked for it

### Call 29

Command:
    python3 - <<'EOF'
    p='tests/test_tune.py'; s=open(p).read()
    s=s.replace('''from test_retro import _config, _repo
    ''','''from test_retro import (
        _close, _config, _factory, _gate_file, _git, _land_gate, _land_step, _record, _repo,
        _retro_report_at, _use_row, _wait_row,
    )  # fmt: skip
    ''')
    s+='''

    # ---------------------------------------------------------------- the figures (R2 to R7)

    READY = history.READY
    STEP = "STEP: approve\\nROUND: 1\\nLIMIT: 3\\nREVIEWERS: code\\nSINCE: 2026-10-01T10:00:00Z\\n"
    LEAD = (
        "Sdlc-Lead: lead=100 queued=5 agents=40 idle=20 idle_decide=10 idle_asked=0 idle_gate=5 "
        "idle_slot=0 idle_rest=5 ready_wait=30 wait_checks=5 wait_asked=5 wait_train=10 wait_slot=0 "
        "wait_rest=10 landing=5 source=runs"
    )


    def _numbers(mode: str, stops: int) -> tuple[str, ...]:
        """The trailers close writes for a measured change: its stops, prompts, extra stops and rework
        within it."""
        return (
            f"Sdlc-Mode: {mode}",
            "Sdlc-Coverage: transcripts=1 stages=design,ship",
            f"Sdlc-Totals: elapsed=90 agent=20 response=10 away=0 blocked=0 stops={stops} required=3 "
            "target=4 allowance=1 prompts=2 prompt_modes=auto harness=0 command=0 ship_runs=1 "
            "reenter=0 in=1 cache_read=1 out=1",
            "Sdlc-Prompt: Bash:make:check asked=2 rejected=1",
            "Sdlc-Extra: ship after_gate=1 revise=0 asked=1 unprompted=0 interrupt=0 fix=0",
            "Sdlc-Rework: revise=2 check_fail_first=1 written=30 final=20 rewrite=10",
            "Sdlc-Happy: intent=yes design=yes build=no test=yes ship=yes close=yes first=5 of=6",
        )


    def _window(root: Path) -> None:
        """Three factory changes and two built by hand, holding every figure the table names."""
        _factory(root, "001-reopen-drafts", {
            "decision.md": READY,
            "build/round-1.gate.md": _gate_file(("FAIL", 100.0, 5.0, "round"),
                                                ("PASS", 120.0, 0.0, "round")),
            "build/round-2.gate.md": _gate_file(("PASS", 300.0, None)),
            "build/land-1.gate.md": _land_gate(400.0),
            "runs/land-step.md": _land_step(),
            "runs/ejections.jsonl": json.dumps({"at": "2026-10-01T10:00:00Z", "land": 1,
                                                "cause": "gate"}) + "\\n",
            "runs/step.md": STEP + "DEPTH: full\\n",
            "runs/machine-waits.jsonl": _wait_row("gate", "2026-10-01T10:00:00Z",
                                                  "2026-10-01T10:01:40Z", 60, 40),
            "runs/machine-use.jsonl": _use_row("gate", "10:00:00", 100, 100, 6, 6)
            + _use_row("build", "11:00:00", 100, 300, 6, 6),
        }, files=("src/drafts.py",), own=("Sdlc-Landed: by=person gate=full",),
            trailers=(LEAD, *_numbers("factory", 6)))  # fmt: skip
        _factory(root, "002-draft-titles", {
            "decision.md": READY,
            "build/round-1.gate.md": _gate_file(("PASS", 110.0, 1.0, "round")),
            "build/land-1.gate.md": _land_gate(50.0, "land_rest"),
            "runs/land-step.md": _land_step(),
            "runs/step.md": STEP + "DEPTH: light\\n",
        }, files=("docs/titles.md",), own=("Sdlc-Landed: by=auto gate=rest",),
            trailers=_numbers("factory", 4))  # fmt: skip
        _factory(root, "003-draft-order", {
            "decision.md": READY, "runs/land-step.md": _land_step(),
        }, own=("Sdlc-Landed: by=auto gate=reused",), trailers=("Sdlc-Mode: factory",))  # fmt: skip
        _close(root, "004-by-hand", files=("migrations/1.sql",), trailers=_numbers("manual", 5), texts={
            ".sdlc/work/004-by-hand/build/gate.md": _gate_file(("FAIL", 200.0, 7.0),
                                                               ("PASS", 220.0, None)),
        })  # fmt: skip
        _close(root, "005-also-by-hand", trailers=("Sdlc-Mode: manual",))


    RISKY = '[review]\\nsensitive = ["src/"]\\nirreversible = ["migrations/"]\\n'


    def _rows(out: dict) -> list[dict]:
        return [r for k in out["keys"] for r in k["figures"]] + out["overall"]


    def _figures(rows: list[dict]) -> dict[str, dict]:
        """The rows by their figure's name, each named once under its key."""
        names = [r["figure"] for r in rows]
        assert len(names) == len(set(names)), names
        return {r["figure"]: r for r in rows}


    def _shaped(row: dict) -> bool:
        if "unmeasured" in row:
            return (
                set(row) == {"figure", "value", "n", "unmeasured"}
                and (row["value"], row["n"]) == (None, 0)
                and bool(row["unmeasured"].strip())
            )
        return (
            set(row) == {"figure", "value", "n", "of"}
            and row["value"] is not None
            and row["n"] > 0
            and row["of"] in ("attempts", "changes", "landings", "rows")
        )


    def test_every_row_is_measured_or_says_why(tmp_path: Path, capsys) -> None:
        """R2, R7: every row is measured, with the `n` it was taken over, or unmeasured, saying why. A
        repo with no closed change and one with no base branch hold no measured row, each saying
        which; a factory change that recorded no wait is no wait of 0."""
        empty = tmp_path / "empty"
        empty.mkdir()
        root = _repo(empty)
        _config(root, RISKY)
        out = _tune(root, capsys)
        assert out["window"] == {
            "changes": 0, "of": 30, "factory": 0, "by_hand": 0, "first": None, "last": None,
        }  # fmt: skip
        rows = _rows(out)
        assert rows and [r for r in rows if not _shaped(r) or "unmeasured" not in r] == []
        waits = _figures(out["overall"])["waits for the machine by cause, seconds"]
        assert waits["unmeasured"] == "no change has closed here yet"
        _config(root, '[git]\\nbase = ""\\n')
        _git(root, "branch", "-m", "elsewhere")
        sdlc._TRUNKS.clear()
        rows = _rows(_tune(root, capsys))
        assert [r for r in rows if not _shaped(r) or "unmeasured" not in r] == []
        assert any(r["unmeasured"].startswith("no base branch") for r in rows)

        full = tmp_path / "full"
        full.mkdir()
        root = _repo(full)
        _config(root, RISKY)
        _window(root)
        rows = _rows(_tune(root, capsys))
        assert [r for r in rows if not _shaped(r)] == []
        assert sum("unmeasured" not in r for r in rows) > 20

        quiet = tmp_path / "quiet"
        quiet.mkdir()
        root = _repo(quiet)
        _factory(root, "001-reopen-drafts", {"decision.md": READY})
        out = _tune(root, capsys)
        assert [r for r in _rows(out) if not _shaped(r)] == []
        overall = _figures(out["overall"])
        assert "unmeasured" in overall["waits for the machine by cause, seconds"]
        saved = _figures(_key(out, "commands.land_rest")["figures"])
        assert "unmeasured" in saved["seconds saved by reusing round gates, an estimate"]


    def _measured_rows(rows: list[dict]) -> dict[str, tuple]:
        return {r["figure"]: (r["value"], r["n"], r["of"]) for r in rows if "of" in r}


    def _spread(got: dict) -> dict:
        return {"median": got["median"], "p85": got["p85"]}


    def test_tune_s_figures_are_the_retrospective_s(tmp_path: Path, capsys) -> None:
        """R3: each row under its key and under `overall` is what `_pipeline()`, `metrics_summary()`
        and `lead_view()` give over the same changes, with a few known by hand."""
        root = _repo(tmp_path)
        _config(root, RISKY)
        _window(root)
        out = _tune(root, capsys)
        changes = sdlc.closed_changes(root, None, "main")
        pipe = sdlc.retro._pipeline(root, changes, None)
        lead = sdlc.retro.lead_view(changes)
        summary = sdlc.retro.metrics_summary(changes, 1)
        gates, gated, use = pipe["gates"]["window"], pipe["landing"]["gated"], pipe["use"]["steps"]

        def cores(step: str) -> tuple:
            return {k: use[step][k] for k in ("cores", "share", "ratio")}, 1, "changes"

        def spread(kind: str, what: str) -> tuple:
            return _spread(gates[kind][what]), gates[kind][what]["n"], "attempts"

        under = {k["key"]: _measured_rows(k["figures"]) for k in out["keys"]}
        assert {
            k: v for k, v in under["commands.check"].items() if not k.startswith("hand gate")
        } == {
            "round gate, seconds": spread("round", "seconds"),
            "round gate, slot wait in seconds": spread("round", "wait"),
            "landing gate, seconds": spread("land", "seconds"),
            "landing gate, slot wait in seconds": spread("land", "wait"),
            "gate, cores used against its share": cores("gate"),
        }
        assert under["commands.check"]["round gate, seconds"][1] == 4, "a round check's included"
        assert cores("gate")[0] == {"cores": 1.0, "share": 6.0, "ratio": 0.17}
        assert under["commands.round_check"] == {
            "round check, seconds": spread("round_check", "seconds"),
            "round check, slot wait in seconds": spread("round_check", "wait"),
            "changes a landing's gate put back after a round check": (
                {"changes": 1, "rate": pipe["round_check"]["rate"]}, 2, "changes",
            ),
        }  # fmt: skip
        kinds = {k: v for k, v in gated["kinds"].items() if k != "n"}
        assert under["commands.land_rest"] == {
            "landings by how they were gated": (kinds, 3, "landings"),
            "check at a landing, median seconds": (400.0, 1, "attempts"),
            "land_rest at a landing, median seconds": (50.0, 1, "attempts"),
            "seconds saved by reusing round gates, an estimate": (
                gated["saved_s"]["estimate"], 2, "landings",
            ),
        }  # fmt: skip
        assert gated["saved_s"]["estimate"] == 750.0, "400 reused, and 400 less 50"
        slow = {"slow gate at a landing, cores used against its share": cores("build")}
        assert under["commands.build"] == under["commands.build_when"] == slow
        touched = "changes touching the list as set now"
        assert under["review.sensitive"] == {
            "factory runs by the depth they reviewed at": (
                {"full": 1, "light": 1, "full_share": 0.5}, 2, "changes",
            ),
            touched: ({"changes": 1, "share": 0.2}, 5, "changes"),
        }  # fmt: skip
        assert under["review.irreversible"] == {touched: ({"changes": 1, "share": 0.2}, 5, "changes")}
        groups = summary["groups"]
        assert set(groups) == {"tier 2, factory", "tier 1, manual"}
        assert under["metrics.stop_allowance"] == {
            f"stops against their target, {name}": (
                {"stops": g["median"]["stops"], "target": g["target"], "over": g["median"]["over"]},
                2 if name == "tier 2, factory" else 1, "changes",
            )
            for name, g in groups.items()
        }  # fmt: skip
        unfed = set(under) - {
            "commands.check", "commands.round_check", "commands.land_rest", "commands.build",
            "commands.build_when", "review.sensitive", "review.irreversible",
            "metrics.stop_allowance", *(f"retro.{k}" for k in sdlc.retro.HOST_COMMANDS),
        }  # fmt: skip
        assert unfed and not any(_key(out, k)["figures"] for k in unfed), "no figure: an empty list"

        overall = _measured_rows(out["overall"])
        names = sdlc.retro
        expected = {
            "lead time, factory, minutes": (_spread(lead["ways"]["factory"]), 1, "changes"),
            **{f"share of lead time, {names.LEAD_NAMES[p]}": (s["share"], s["changes"], "changes")
               for p, s in lead["shares"].items()},
            **{f"share of idle time, {names.IDLE_NAMES[c]}": (s["share"], s["changes"], "changes")
               for c, s in lead["idle_causes"].items()},
            **{f"share of a ready change's wait, {names.READY_NAMES[c]}": (
                   s["share"], s["changes"], "changes") for c, s in lead["ready_causes"].items()},
            "waits for the machine, gate, seconds": ({"median": 100.0, "p85": 100.0}, 1, "rows"),
            "waits for the machine by cause, seconds": (
                {**pipe["machine"]["seconds"], "dominant": "slots"}, 1, "changes",
            ),
            "red round gates": ({"red": 1, "builds": 3, "rate": 0.33}, 2, "changes"),
            "tool prompts": ({"asked": 6, "rejected": 3}, 3, "changes"),
            "stops beyond a change's approvals, by kind": (
                {k: v["count"] for k, v in summary["extra"]["kinds"].items()}, 3, "changes",
            ),
            **{f"every stage first time, {n}": (g["in_change"]["all_first"], c, "changes")
               for (n, g), c in zip(groups.items(), (2, 1), strict=True)},
            **{f"rework within a change, {n}, medians": (g["in_change"]["rework"], c, "changes")
               for (n, g), c in zip(groups.items(), (2, 1), strict=True)},
        }  # fmt: skip
        assert overall == expected
        assert overall["share of idle time, a decision"][0] == 0.5
        assert overall["stops beyond a change's approvals, by kind"][0]["after_gate"] == 3
        text = json.dumps(out)
        assert "001-reopen-drafts" in text and "002-draft-titles" not in text, "the window's ends alone"


    def test_tune_reads_the_hand_gate(tmp_path: Path, capsys) -> None:
        """R4: a hand-built change's attempts, from its `build/gate.md` at its own commit, a red one
        included; one with no `Waited:` line counts in the seconds alone, never as a wait of 0."""
        root = _repo(tmp_path)
        _window(root)
        rows = _figures(_key(_tune(root, capsys), "commands.check")["figures"])
        assert rows["hand gate, seconds"] == {
            "figure": "hand gate, seconds", "value": {"median": 210.0, "p85": 220.0}, "n": 2,
            "of": "attempts",
        }  # fmt: skip
        wait = rows["hand gate, slot wait in seconds"]
        assert (wait["value"], wait["n"]) == ({"median": 7.0, "p85": 7.0}, 1)


    def test_what_no_record_holds_is_unmeasured(tmp_path: Path, capsys) -> None:
        """R5: four figures no record holds are there with their own reason, never a value, whether
        or not the repo has a history."""
        root = _repo(tmp_path)
        said = []
        for _ in range(2):
            out = _tune(root, capsys)
            found = {
                **_figures(_key(out, "commands.check")["figures"]),
                **_figures(_key(out, "commands.build")["figures"]),
                **_figures(out["overall"]),
            }
            rows = [found[f] for f in (
                "a builder's own check runs, seconds", "ship's own run of check, seconds",
                "ship's own run of build, seconds", "slot waits per command, seconds",
            )]  # fmt: skip
            assert all(r["value"] is None and r["n"] == 0 for r in rows), rows
            said.append([r["unmeasured"] for r in rows])
            _window(root)
        assert said[0] == said[1] and len(set(said[0])) == 4 and all(said[0]), said


    REPORT = """\\
    ## Indicators

    `./complexity.sh`

    | Indicator | Unit | Value | Last retrospective | Change |
    |---|---|---|---|---|
    | src/drafts.py::save | commits | 7 | — | — |
    | cycles | — | 2 | — | — |
    | twice | — | 1 | — | — |
    | twice | — | 4 | — | — |
    """


    def test_host_commands_results_come_from_the_last_report(tmp_path: Path, capsys) -> None:
        """R6: `retro.indicators` shows the rows of the last retrospective's committed report, one
        that doesn't read left out; the other two host commands are unmeasured, unset or not."""
        root = _repo(tmp_path)

        def rows(key: str) -> dict:
            [row] = _key(_tune(root, capsys), f"retro.{key}")["figures"]
            return row

        keys = ("indicators", "evidence", "test_times")
        assert all("unset" in rows(k)["unmeasured"] for k in keys)
        _config(root, "[retro]\\n" + "".join(f'{k} = ["touch ran-{k}"]\\n' for k in keys))
        assert "no retrospective" in rows("indicators")["unmeasured"]
        assert all("report" in rows(k)["unmeasured"] for k in keys[1:])
        _record(root, "2026-10-05")
        assert "no indicator row" in rows("indicators")["unmeasured"]
        _retro_report_at(root, "2026-10-10", REPORT)
        in_tree = root / ".sdlc" / "retros" / "2026-10-10.md"
        in_tree.write_text(REPORT.replace("| 7 |", "| 99 |"), encoding="utf-8", newline="\\n")
        assert rows("indicators") == {
            "figure": "the last retrospective's indicators",
            "value": [{"name": "src/drafts.py::save", "unit": "commits", "value": 7},
                      {"name": "cycles", "unit": "", "value": 2}],
            "n": 2, "of": "rows",
        }  # fmt: skip
        assert all("report" in rows(k)["unmeasured"] for k in keys[1:])
        assert not list(root.glob("ran-*"))


    def test_the_window_crosses_a_retrospective(tmp_path: Path, capsys) -> None:
        """R7: the last 30 closed changes, across a retrospective, and never a 31st: its records
        aren't read. The window names its ends and how each change was built."""
        root = _repo(tmp_path)
        for i in range(1, 32):
            name = f"{i:03d}-draft-part"
            seconds = 999.0 if i == 1 else 10.0
            if i <= 3:
                _factory(root, name, {"decision.md": READY,
                                      "build/round-1.gate.md": _gate_file(("PASS", seconds, 0.0))})  # fmt: skip
            else:
                _close(root, name)
            if i == 20:
                _record(root, "2026-10-10")
        read = []
        show = sdlc.retro._records_at

        def reading(home, rec):
            read.append(rec["name"])
            return show(home, rec)

        sdlc.retro._records_at, kept = reading, show
        try:
            out = _tune(root, capsys)
        finally:
            sdlc.retro._records_at = kept
        assert out["window"] == {
            "changes": 30, "of": 30, "factory": 2, "by_hand": 28,
            "first": "002-draft-part", "last": "031-draft-part",
        }  # fmt: skip
        seconds = _figures(_key(out, "commands.check")["figures"])["round gate, seconds"]
        assert (seconds["value"], seconds["n"]) == ({"median": 10.0, "p85": 10.0}, 2)
        assert set(read) == {f"{i:03d}-draft-part" for i in range(2, 32)}
    '''
    open(p,'w').write(s)
    EOF
    uv run --quiet --group dev pytest -q -n 4 tests/test_tune.py 2>&1 | tail -15
Exit: 0
Output:
                   ^^^^^^^^^^^^^
                "changes": 30, "of": 30, "factory": 2, "by_hand": 28,
                "first": "002-draft-part", "last": "031-draft-part",
            }  # fmt: skip
    E       KeyError: 'window'

    tests/test_tune.py:470: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_tune.py::test_tune_reads_the_hand_gate - TypeError: _factor...
    FAILED tests/test_tune.py::test_every_row_is_measured_or_says_why - KeyError:...
    FAILED tests/test_tune.py::test_tune_s_figures_are_the_retrospective_s - Type...
    FAILED tests/test_tune.py::test_what_no_record_holds_is_unmeasured - KeyError...
    FAILED tests/test_tune.py::test_host_commands_results_come_from_the_last_report
    FAILED tests/test_tune.py::test_the_window_crosses_a_retrospective - KeyError...
    6 failed, 4 passed in 2.28s

### Call 30

Command:
    python3 - <<'EOF'
    p='tests/test_tune.py'; s=open(p).read()
    a='''def _window(root: Path) -> None:
    '''
    s=s.replace(a,'''def _run_of(root: Path, name: str, records: dict[str, str], **kw) -> None:
        """A factory change closed with `records` in its folder; `files` are the paths it touched."""
        texts = {f".sdlc/work/{name}/{rel}": text for rel, text in records.items()}
        _close(root, name, tier=2, texts=texts, **kw)


    '''+a)
    i=s.index("def _window("); j=s.index("RISKY =")
    s=s[:i]+s[i:j].replace("_factory(root,","_run_of(root,")+s[j:]
    open(p,'w').write(s)

    p='scripts/retro.py'; s=open(p).read()
    a='''@_memoised
    def tune(home: Path, cfg: dict) -> dict:
    '''
    helpers='''# The figures no record holds (561 R5), by the key each would sit under, None for `overall`: each
    # its name and why, said whether or not the repo has a history.
    NEVER_RECORDED = (
        ("commands.check", "a builder's own check runs, seconds",
         "no record times a check the builder runs in its own session"),
        ("commands.check", "ship's own run of check, seconds",
         "ship runs it in its session, and only its pass is recorded"),
        ("commands.build", "ship's own run of build, seconds",
         "ship runs the slow gate in its session, and nothing times it"),
        (None, "slot waits per command, seconds",
         "a wait is recorded by its step, never by the command that waited"),
    )  # fmt: skip


    def _tune_row(figure: str, value: object, n: int | None, of: str, why: str) -> dict:
        """One figure of `tune` (561 R2): its value, the `n` it was taken over and what `n` counts;
        or, with nothing to take it over, null and `why`, never a 0."""
        if n and value is not None:
            return {"figure": figure, "value": value, "n": n, "of": of}
        return {"figure": figure, "value": None, "n": 0, "unmeasured": why}


    def _tune_window(home: Path, trunk: str | None) -> list[dict]:
        """The last `ARCH_LOOKBACK` closed changes, across retrospectives (561 R7): listed first, then
        read from the `Close` before them, so a long history isn't read whole."""
        listed = sdlc.closed_changes(home, None, trunk, read=False)
        before = listed[-ARCH_LOOKBACK - 1]["close_sha"] if len(listed) > ARCH_LOOKBACK else None
        return sdlc.closed_changes(home, before, trunk)


    def _host_rows(home: Path, cfg: dict) -> dict[str, list[dict]]:
        """The three host commands only `retro` runs (561 R6): the indicator rows the last
        retrospective's report holds, one that doesn't read left out; the other two have none."""
        since = sdlc.last_retrospective(home, cfg["git"]["base"])
        found = _last_rows(home, since)["indicators"]
        rows = [{"name": name, "unit": unit, "value": v} for (name, unit), v in found.items()
                if v is not None]  # fmt: skip
        why = {
            key: f"retro.{key} is unset" if not cfg["retro"][key]
            else "a retrospective runs it, and no report keeps what it printed"
            for key in HOST_COMMANDS
        }  # fmt: skip
        if cfg["retro"]["indicators"]:
            why["indicators"] = (
                "the last retrospective's report holds no indicator row" if since
                else "no retrospective has run it yet"
            )  # fmt: skip
        return {
            "retro.indicators": [_tune_row("the last retrospective's indicators", rows, len(rows),
                                           "rows", why["indicators"])],
            "retro.evidence": [_tune_row("what it printed", None, 0, "", why["evidence"])],
            "retro.test_times": [_tune_row("test times", None, 0, "", why["test_times"])],
        }  # fmt: skip


    def _tune_figures(
        home: Path, cfg: dict, changes: list[dict], pipe: dict
    ) -> tuple[dict[str, list[dict]], list[dict]]:
        """Every row of `tune`, by key, and the `overall` ones (561 R3 to R6): picked from `pipe`
        (`_pipeline()`'s, with no window before), `metrics_summary()` and `lead_view()`, never worked
        out again, but the hand gate's, read from each change's own record. A figure of the history's
        is unmeasured with the one reason when there is no base branch or no closed change."""
        trunk = cfg["git"]["base"]
        gone = None if changes else sdlc.trunk_refusal(home, trunk) or "no change has closed here yet"

        def row(figure: str, value: object, n: int | None, of: str, why: str) -> dict:
            return _tune_row(figure, value, n, of, gone or why)

        def spread(figure: str, got: dict, of: str, why: str) -> dict:
            return row(figure, {k: got[k] for k in ("median", "p85")}, got["n"], of, why)

        def cores(figure: str, step: str) -> dict:
            got = pipe["use"]["steps"].get(step) or {"cores": None, "share": None, "changes": 0}
            known = got["cores"] is not None and got["share"] is not None
            value = {k: got[k] for k in ("cores", "share", "ratio")} if known else None
            return row(figure, value, got["changes"], "changes",
                       f"no factory change recorded what its {step} step used")  # fmt: skip

        def touching(key: str) -> dict:
            listed = cfg["review"][key]
            touched = sum(1 for c in changes
                          if listed and sdlc.risk_paths(sdlc.change_paths(home, c), listed))  # fmt: skip
            value = {"changes": touched, "share": _share(touched, len(changes))} if listed else None
            return row("changes touching the list as set now", value, len(changes), "changes",
                       f"review.{key} is empty, so no change can touch it")  # fmt: skip

        gates, gated = pipe["gates"]["window"], pipe["landing"]["gated"]
        hand = [a for c in changes for a in sdlc.run_records.read_gate_attempts(
            _records_at(home, c)[0](sdlc.run_records.HAND_GATE.as_posix()) or "")]  # fmt: skip
        timed = {
            "round gate": gates["round"], "landing gate": gates["land"],
            "hand gate": _gate_figure([(a, None) for a in hand]),
            "round check": gates["round_check"],
        }  # fmt: skip

        def gate(name: str) -> list[dict]:
            return [
                spread(f"{name}, seconds", timed[name]["seconds"], "attempts",
                       f"no {name} attempt recorded its seconds"),
                spread(f"{name}, slot wait in seconds", timed[name]["wait"], "attempts",
                       f"no {name} attempt recorded a wait"),
            ]  # fmt: skip

        checked, depth, saved = pipe["round_check"], pipe["depth"], gated["saved_s"]
        kinds = {k: v for k, v in gated["kinds"].items() if k != "n"}
        slow = cores("slow gate at a landing, cores used against its share", "build")
        keys = {
            "commands.check": [
                *gate("round gate"), *gate("landing gate"), *gate("hand gate"),
                cores("gate, cores used against its share", "gate"),
            ],
            "commands.round_check": [
                *gate("round check"),
                row("changes a landing's gate put back after a round check",
                    {"changes": checked["missed"], "rate": checked["rate"]}, checked["n"], "changes",
                    "no landed change's round gate ran a round check"),
            ],
            "commands.land_rest": [
                row("landings by how they were gated", kinds, gated["kinds"]["n"], "landings",
                    "the factory landed no change"),
                *(row(f"{name} at a landing, median seconds", gated["seconds"][name]["median"],
                      gated["seconds"][name]["n"], "attempts", f"no landing's gate ran {name}")
                  for name in ("check", "land_rest")),
                row("seconds saved by reusing round gates, an estimate", saved["estimate"], saved["n"],
                    "landings", "no landing reused a round's gate" if not saved["n"]
                    else "no landing's gate ran whole, so there is nothing to compare with"),
            ],
            "commands.build": [slow],
            "commands.build_when": [slow],
            "review.sensitive": [
                row("factory runs by the depth they reviewed at",
                    {"full": depth["full"], "light": depth["light"], "full_share": depth["share"]},
                    depth["n"], "changes", "no factory change recorded its depth"),
                touching("sensitive"),
            ],
            "review.irreversible": [touching("irreversible")],
            **_host_rows(home, cfg),
        }  # fmt: skip
        summary = metrics_summary(changes, cfg["metrics"]["stop_allowance"])
        keys["metrics.stop_allowance"], within = _group_rows(changes, summary, row)
        overall = [*_lead_rows(lead_view(changes), row), *_wait_rows(pipe, spread, row), *within]
        for key, figure, why in NEVER_RECORDED:
            (keys[key] if key else overall).append(_tune_row(figure, None, 0, "", why))
        return keys, overall


    def _group_rows(changes: list[dict], summary: dict, row) -> tuple[list[dict], list[dict]]:
        """`metrics_summary()`'s rows for `tune`, by tier and way: the stops against their target,
        and, for `overall`, the prompts, the stops beyond the approvals and the rework within a
        change. Each `n` counts the changes holding the figure, never the group's size."""
        held: dict[str, list[dict]] = {}
        for c in changes:
            if (c.get("metrics") or {}).get("totals"):
                held.setdefault(_summary_group(c), []).append(c["metrics"])
        none = "no closed change's numbers hold it"
        stops, first, rework = [], [], []
        for name, g in summary["groups"].items():
            ms, median = held[name], g["median"]
            stops.append(row(
                f"stops against their target, {name}",
                None if median["stops"] is None
                else {"stops": median["stops"], "target": g["target"], "over": median["over"]},
                sum(isinstance(m["totals"].get("stops"), int) for m in ms), "changes", none,
            ))  # fmt: skip
            first.append(row(
                f"every stage first time, {name}", g["in_change"]["all_first"],
                sum(bool((m.get("happy") or {}).get("of")) for m in ms), "changes", none,
            ))  # fmt: skip
            rework.append(row(
                f"rework within a change, {name}, medians", g["in_change"]["rework"],
                sum(bool(m.get("rework")) for m in ms), "changes", none,
            ))  # fmt: skip
        prompts, extra = summary["prompts"], summary["extra"]
        asked = {k: sum(p[k] for p in prompts["names"].values()) for k in ("asked", "rejected")}
        return stops or [row("stops against their target", None, 0, "", none)], [
            row("tool prompts", asked, prompts["recorded"], "changes", none),
            row("stops beyond a change's approvals, by kind",
                {k: v["count"] for k, v in extra["kinds"].items()}, extra["recorded"], "changes", none),
            *(first or [row("every stage first time", None, 0, "", none)]),
            *(rework or [row("rework within a change, medians", None, 0, "", none)]),
        ]  # fmt: skip


    def _lead_rows(lead: dict, row) -> list[dict]:
        """`lead_view()`'s rows for `tune`: the lead time by way, `unknown` only when a change has it,
        and each part's share of it, then each cause's of the idle time and of a ready change's wait."""
        none = "no closed change's Sdlc-Lead line holds it"
        rows = [
            row(f"lead time, {way}, minutes", {k: got[k] for k in ("median", "p85")}, got["n"],
                "changes", none)
            for way, got in lead["ways"].items() if got["n"] or way != "unknown"
        ]  # fmt: skip
        for said, names, shares in (
            ("share of lead time", LEAD_NAMES, lead["shares"]),
            ("share of idle time", IDLE_NAMES, lead["idle_causes"]),
            ("share of a ready change's wait", READY_NAMES, lead["ready_causes"]),
        ):
            for key, name in names.items():
                got = shares.get(key) or {"share": None, "changes": 0}
                rows.append(row(f"{said}, {name}", got["share"], got["changes"], "changes", none))
        return rows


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


    '''
    assert s.count(a)==1
    s=s.replace(a,helpers+a)
    s=s.replace('''    data = sdlc._config_data(home)[0] or {}
        notes = _tune_notes(home, cfg)
    ''','''    data = sdlc._config_data(home)[0] or {}
        notes = _tune_notes(home, cfg)
        changes = _tune_window(home, cfg["git"]["base"])
        pipe = _pipeline(home, changes, None)
        figures, overall = _tune_figures(home, cfg, changes, pipe)
    ''')
    s=s.replace('''                "figures": [],
                }  # fmt: skip''','''                "figures": figures.get(name, []),
                }  # fmt: skip''')
    s=s.replace('''    return {"keys": keys}
    ''','''    return {
            "window": {
                "changes": len(changes), "of": ARCH_LOOKBACK,
                "factory": pipe["factory"], "by_hand": pipe["by_hand"],
                "first": changes[0]["name"] if changes else None,
                "last": changes[-1]["name"] if changes else None,
            },
            "keys": keys,
            "overall": overall,
        }  # fmt: skip
    ''')
    s=s.replace('''        m = c["metrics"]
            key = f"tier {c['tier']}, {m.get('mode') or 'manual'}"
            g = groups.setdefault(key,''','''        m = c["metrics"]
            g = groups.setdefault(_summary_group(c),''')
    b='''def metrics_summary(changes: list[dict], allowance'''
    s=s.replace(b,'''def _summary_group(c: dict) -> str:
        """The group `metrics_summary()` counts a measured change in: its tier and way of running."""
        return f"tier {c['tier']}, {c['metrics'].get('mode') or 'manual'}"


    '''+b)
    open(p,'w').write(s)
    EOF
    uv run --quiet --group dev ruff format scripts/retro.py tests/test_tune.py; uv run --quiet --group dev ruff check scripts tests/test_tune.py
    uv run --quiet --group dev pytest -q -n 4 tests/test_tune.py 2>&1 | tail -60
Exit: 0
Output:
    E501 Line too long (108 > 100)
       --> tests/test_tune.py:457:101
        |
    455 |         if i <= 3:
    456 |             _factory(root, name, {"decision.md": READY,
    457 |                                   "build/round-1.gate.md": _gate_file(("PASS", seconds, 0.0))})  # fmt: skip
        |                                                                                                     ^^^^^^^^
    458 |         else:
    459 |             _close(root, name)
        |

    Found 4 errors.
    [*] 1 fixable with `--fix`.
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 3.87s
    [This command modified 1 file you've previously read: scripts/retro.py. Call Read before editing.]

### Call 31

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'; s=open(p).read()
    s=s.replace('''worn by
        `retro()`, `retro_report()`, `retro_insights()` and `tune()` alone. `sdlc.git_memo` is read as the
        call starts, so a test's stand-in reaches it."""''','''worn by
        `retro()`, `retro_report()`, `retro_insights()` and `tune()` alone. `sdlc.git_memo` is read as
        the call starts, so a test's stand-in reaches it."""''')
    s=s.replace('''        touched = sum(1 for c in changes
                          if listed and sdlc.risk_paths(sdlc.change_paths(home, c), listed))  # fmt: skip
            value =''','''        paths = [sdlc.change_paths(home, c) for c in changes] if listed else []
            touched = sum(bool(sdlc.risk_paths(p, listed)) for p in paths)
            value =''')
    open(p,'w').write(s)
    p='tests/test_tune.py'; s=open(p).read()
    s=s.replace('''            _factory(root, name, {"decision.md": READY,
                                      "build/round-1.gate.md": _gate_file(("PASS", seconds, 0.0))})  # fmt: skip
    ''','''            gate = _gate_file(("PASS", seconds, 0.0))
                _factory(root, name, {"decision.md": READY, "build/round-1.gate.md": gate})
    ''')
    open(p,'w').write(s)
    EOF
    uv run --quiet --group dev ruff check --fix -q scripts tests/test_tune.py; uv run --quiet --group dev ruff format scripts/retro.py tests/test_tune.py; uv run --quiet --group dev ruff check scripts tests/test_tune.py
    git status --short > /tmp/561-before; time uv run --quiet --script scripts/sdlc.py tune > /tmp/561-tune.json; echo exit $?; git status --short | diff - /tmp/561-before && echo same; wc -c /tmp/561-tune.json
    python3 - <<'EOF'
    import json
    d=json.load(open('/tmp/561-tune.json')); print(d['window'])
    for k in d['keys']:
        if k['figures']: print(k['key'], k.get('note'));
        for r in k['figures']: print('   ', r['figure'],'|', str(r['value'])[:150], r['n'], r.get('of') or r['unmeasured'])
    for r in d['overall']: print(r['figure'],'|',r['value'],r['n'],r.get('of') or r['unmeasured'])
    EOF
Exit: 0
Output:
    share of a ready change's wait, handed back, no landing started | 0.69 29 changes
    share of a ready change's wait, the rest | 0.01 29 changes
    waits for the machine, gate, seconds | {'median': 153.35, 'p85': 479.0} 56 rows
    waits for the machine, check, seconds | {'median': 544.2, 'p85': 544.2} 1 rows
    waits for the machine, accept, seconds | {'median': 110.9, 'p85': 508.7} 7 rows
    waits for the machine, agent, seconds | {'median': 30.35, 'p85': 100.9} 8 rows
    waits for the machine, command, seconds | {'median': 25.4, 'p85': 302.3} 2528 rows
    waits for the machine, shots, seconds | {'median': 136.1, 'p85': 625.5} 17 rows
    waits for the machine by cause, seconds | {'pool': 254119.1, 'memory': 0.0, 'unknown': 0.0, 'dominant': 'slots'} 29 changes
    red round gates | {'red': 4, 'builds': 49, 'rate': 0.08} 29 changes
    tool prompts | {'asked': 0, 'rejected': 0} 30 changes
    stops beyond a change's approvals, by kind | {'after_gate': 0, 'revise': 0, 'asked': 0, 'unprompted': 0, 'interrupt': 0, 'fix': 0} 30 changes
    every stage first time, tier 1, factory | 0.86 14 changes
    every stage first time, tier 2, factory | 0.47 15 changes
    every stage first time, tier 1, manual | 1.0 1 changes
    rework within a change, tier 1, factory, medians | {'blocking': 0.0, 'changes': 0.0, 'check_fail': 0.0, 'check_fail_first': 0.0, 'defaults': 0.5, 'defaults_open': 0.0, 'defaults_settled': 0.0, 'escalate': 0.0, 'final': 72.5, 'gate_fail': 0.
    rework within a change, tier 2, factory, medians | {'blocking': 0, 'changes': 2, 'check_fail': 0, 'check_fail_first': 0, 'defaults': 0, 'defaults_open': 0, 'defaults_settled': 0, 'escalate': 0, 'final': 954, 'gate_fail': 0, 'plan_edits': 0,
    rework within a change, tier 1, manual, medians | {'check_fail': 0, 'check_fail_first': 0, 'final': 57, 'plan_edits': 0, 'plan_lines': 0, 'reenter': 0, 'revise': 1, 'rewrite': 10, 'ship_reruns': 0, 'spec_edits': 0, 'spec_lines': 0, 'written
    slot waits per command, seconds | None 0 a wait is recorded by its step, never by the command that waited
    [This command modified 1 file you've previously read: scripts/retro.py. Call Read before editing.]

### Call 32

Command:
    python3 - <<'EOF'
    import json
    d=json.load(open('/tmp/561-tune.json'))
    def lines(rows): return ",\n".join(json.dumps(r,ensure_ascii=False) for r in rows)
    t='{"window": '+json.dumps(d["window"])+',\n"keys": [\n'+lines(d["keys"])+'\n],\n"overall": [\n'+lines(d["overall"])+"\n]}"
    print(len(t)); ind=[k for k in d['keys'] if k['key']=='retro.indicators'][0]; print(len(json.dumps(ind)), len(t)-len(json.dumps(ind)))
    EOF
    f=$(git log --format=%h --grep '^Close 5' -1); git show "$f^" --name-only --format= | grep machine-waits | head -1 | while read p; do git show "$f^:$p" | grep '"step": "command"' | head -2; done
    sed -n '/^def machine_waits/,/^def /p' scripts/run_records.py | head -40; grep -n '"command"' plugins/factory/scripts/factory.py plugins/factory/scripts/machine_pool.py | head; grep -n "machine-waits" plugins/factory/README.md | head
Exit: 0
Output:
                "since": since, "until": until, "pool": pool, "memory": memory,
                "unknown": 0.0 if pool or memory else span,
                "took": row["took"] if isinstance(row.get("took"), bool) else None,
            })  # fmt: skip
        return out


    def _number(value: object) -> float | None:
    plugins/factory/scripts/factory.py:5343:            attempts.append({"verdict": None, "build": None, "exit": None, "command": None,
    plugins/factory/scripts/factory.py:5351:            attempts[-1]["command"] = line[len("Command: ") :].strip()
    plugins/factory/scripts/factory.py:8720:RULES_MATCH = "command"
    plugins/factory/scripts/factory.py:8767:    """What a permission capture (376 R1) shows Bash rules match with a prefix set: `"command"`
    plugins/factory/scripts/factory.py:8782:        return "command"
    plugins/factory/scripts/factory.py:8942:        if kinds & {"unknown", "deny", "ask"} or finding not in ("command", "wrapper"):
    plugins/factory/scripts/factory.py:9034:    entry = {"matcher": "Bash", "hooks": [{"type": "command", "command": shlex.quote(str(hook))}]}
    plugins/factory/scripts/factory.py:9223:        root, machine, change, "agent", level, step="command", record=record,
    plugins/factory/scripts/factory.py:9299:    arg("command", nargs="+", help="the script Claude Code hands its shell prefix"),
    plugins/factory/scripts/factory.py:12906:        return {"command": command, "exit": None, "output": f"timed out after {SETUP_TIMEOUT}s"}
    565:  whose folder has `runs/`, adds a row to the change's `runs/machine-waits.jsonl`: its step and kind, when it began and ended, its seconds waiting for
    1232:  runs/machine-waits.jsonl      each wait a heavy step made for the machine's slots or memory, by

### Call 33

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'; s=open(p).read()
    def rep(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    rep('''"a wait is recorded by its step, never by the command that waited"''','''"a wait names its step, `command` for any an agent ran, never which command waited"''')
    rep('''    rows = [{"name": name, "unit": unit, "value": v} for (name, unit), v in found.items()
                if v is not None]  # fmt: skip
    ''','''    rows = [[name, unit, v] for (name, unit), v in found.items() if v is not None]
    ''')
    rep('''retrospective's report holds, one that doesn't read left out; the other two have none."""''','''retrospective's report holds, each `[name, unit, value]`, one that doesn't read left out; the
        other two have none."""''')
    rep('''    """`tune()` of the main checkout as JSON. Writes nothing. Exit 1, saying why, when the config
        won't parse: no value it gave could be trusted."""''','''    """`tune()` of the main checkout as JSON, a key or an `overall` row a line, so a session's
        shell shows it whole. Writes nothing. Exit 1, saying why, when the config won't parse: no
        value it gave could be trusted."""''')
    rep('''    print(json.dumps(tune(home, cfg), indent=2, ensure_ascii=False))
        return 0
    ''','''    parts = []
        for name, part in tune(home, cfg).items():
            rows = [json.dumps(r, ensure_ascii=False) for r in (part if isinstance(part, list) else [])]
            said = "[\\n" + ",\\n".join(rows) + "\\n]" if rows else json.dumps(part, ensure_ascii=False)
            parts.append(f'"{name}": {said}')
        print("{" + ",\\n".join(parts) + "}")
        return 0
    ''')
    open(p,'w').write(s)
    p='tests/test_tune.py'; s=open(p).read()
    rep('''        "value": [{"name": "src/drafts.py::save", "unit": "commits", "value": 7},
                      {"name": "cycles", "unit": "", "value": 2}],
    ''','''        "value": [["src/drafts.py::save", "commits", 7], ["cycles", "", 2]],
    ''')
    open(p,'w').write(s)
    EOF
    uv run --quiet --script scripts/sdlc.py tune | wc -c
    cat >> tests/test_tune.py <<'EOF'


    # ---------------------------------------------------------------- what it never does (R8, R9)

    # The git commands that reach a remote.
    REMOTE = {"fetch", "pull", "push", "clone", "ls-remote", "remote", "submodule"}


    def _verb(argv: list[str]) -> str:
        """The git command of a call, past the options before it."""
        rest = iter(argv[1:])
        for word in rest:
            if word in ("-C", "-c"):
                next(rest)
            elif not word.startswith("-"):
                return word
        return ""


    def _held(root: Path) -> dict[str, bytes]:
        """Every file under the checkout and its git common dir, the refs included."""
        return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


    def test_tune_runs_only_git_and_writes_nothing(tmp_path: Path, capsys, monkeypatch) -> None:
        """R8: with every key that takes a command set to one that leaves a file, `tune` starts
        nothing but `git`, no git command that reaches a remote, and leaves the tree, the refs and the
        git common dir as they were."""
        root = _repo(tmp_path)
        _window(root)
        commands = [k for k, v in sdlc.CONFIG_KEYS["commands"].items() if v is None]
        lists = {"retro": ("evidence", "indicators", "test_times")}
        one = {"commands": commands, "release": ("after_bump", "prepare", "publish"),
               "archive": ("command",), "cases": ("scope", "run")}  # fmt: skip
        text = ""
        for section in (*one, *lists):
            text += f"[{section}]\n"
            text += "".join(f'{k} = "touch ran-{section}-{k}"\n' for k in one.get(section, ()))
            text += "".join(f'{k} = ["touch ran-{section}-{k}"]\n' for k in lists.get(section, ()))
        _config(root, text + RISKY)
        (root / ".sdlc" / "PRODUCT.md").write_text("# Product\n\n## Outcomes\n\n- O1. **A.** B\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Set the commands")
        _retro_report_at(root, "2026-10-10", REPORT)
        started = []
        real = subprocess.Popen.__init__

        def starting(self, args, *rest, **kwargs):
            started.append(args if isinstance(args, str) else [str(a) for a in args])
            return real(self, args, *rest, **kwargs)

        before = _held(root)
        monkeypatch.setattr(subprocess.Popen, "__init__", starting)
        _tune(root, capsys)
        monkeypatch.setattr(subprocess.Popen, "__init__", real)
        assert started and [a for a in started if isinstance(a, str) or a[0] != "git"] == []
        assert {_verb(a) for a in started} & REMOTE == set()
        after = _held(root)
        assert {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)} == set()


    def test_tune_reads_nothing_of_the_factory_s_own(tmp_path: Path, capsys) -> None:
        """R9: the factory's settings and its machine history, planted where the factory keeps them,
        change nothing `tune` says, and `[machine] slots` is no key of it."""
        root = _repo(tmp_path)
        _window(root)
        before = _tune(root, capsys)
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text("[machine]\nslots = 4242\n", encoding="utf-8")
        row = {"step": "gate", "level": "normal", "cores": 4242.0, "at": "2026-12-14T00:00:00Z"}
        planted = root / ".git" / "sdlc-factory-machine-history.jsonl"
        planted.write_text((json.dumps(row) + "\n") * 20, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Settings")
        assert _tune(root, capsys) == before
        assert "machine.slots" not in [k["key"] for k in before["keys"]]
    EOF
    python3 - <<'EOF'
    p='tests/test_tune.py'; s=open(p).read()
    s=s.replace("import json\nfrom pathlib","import json\nimport subprocess\nfrom pathlib",1); open(p,'w').write(s)
    p='tests/test_hand_gate.py'; s=open(p).read()
    a='''    for path in (ROOT / "scripts" / "sdlc.py", ROOT / "scripts" / "run_records.py"):
    '''
    assert s.count(a)==1
    s=s.replace(a,'''    # 561 R9: `retro.py` too, whose `tune` gives what each step used from the records alone.
        for name in ("sdlc.py", "run_records.py", "retro.py"):
            path = ROOT / "scripts" / name
    '''); open(p,'w').write(s)
    EOF
    uv run --quiet --group dev ruff check scripts tests; uv run --quiet --group dev ruff format scripts tests
    uv run --quiet --group dev pytest -q -n 4 tests/test_tune.py tests/test_hand_gate.py 2>&1 | tail -30; sed -n 760,792p tests/test_hand_gate.py
Exit: 0
Output:
        fds = [os.open(common / factory.SLOT_NAME.format(k), os.O_RDWR | os.O_CREAT) for k in (1, 2)]
        try:
            assert all(factory._try_lock(fd) for fd in fds)
            code = sdlc.cmd_gate(repo, "008")
            got = capsys.readouterr()
            assert code == 1 and "no 3 gate slots came free" in got.out, got
        finally:
            for fd in fds:
                os.close(fd)
        # 561 R9: `retro.py` too, whose `tune` gives what each step used from the records alone.
        for name in ("sdlc.py", "run_records.py", "retro.py"):
            path = ROOT / "scripts" / name
            text = path.read_text(encoding="utf-8")
            assert factory.MACHINE_HISTORY not in text and "getloadavg" not in text, path.name


    UI_TABLES = [
        None,
        "",
    [This command modified 1 file you've previously read: scripts/retro.py. Call Read before editing.]

### Call 34

Command:
    grep -n "^# -.*tune: each key" scripts/retro.py; wc -l scripts/retro.py
Exit: 0
Output:
    7161:# ---------------------------------------------------------------- tune: each key and its figures
        7610 scripts/retro.py

### Call 35

Command:
    uv run --quiet --group dev pytest -q -n 4 tests/test_tune.py -k "lists_every_key or hand_gate or no_record_holds or last_report or crosses or notes_and" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    E       AssertionError: assert ({'median': 3...p85': 7.0}, 2) == ({'median': 7...p85': 7.0}, 1)
    E
    E         At index 0 diff: {'median': 3.5, 'p85': 7.0} != {'median': 7.0, 'p85': 7.0}
    E         Use -v to get more diff
    E       AssertionError: assert {'changes': 1...and': 11, ...} == {'changes': 3...and': 28, ...}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Differing items:
    E         {'by_hand': 11} != {'by_hand': 28}
    E         {'changes': 11} != {'changes': 30}
    E         {'factory': 0} != {'factory': 2}
    E         {'first': '021-draft-part'} != {'first': '002-draft-part'}
    E         Use -v to get more diff
    FAILED tests/test_tune.py::test_what_no_record_holds_is_unmeasured - Assertio...
    FAILED tests/test_tune.py::test_tune_lists_every_key - AssertionError: {'key'...
    FAILED tests/test_tune.py::test_tune_notes_and_guards - assert {'commands.la....
    FAILED tests/test_tune.py::test_host_commands_results_come_from_the_last_report
    FAILED tests/test_tune.py::test_tune_reads_the_hand_gate - AssertionError: as...
    FAILED tests/test_tune.py::test_the_window_crosses_a_retrospective - Assertio...
    6 failed in 2.87s

### Call 36

Command:
    uv run --quiet --group dev pytest -q -n 4 tests/test_tune.py tests/test_hand_gate.py tests/test_readiness.py tests/test_evals.py -k "measured_or_says_why or retrospective_s or only_git or factory_s_own or fixed_weight or allowlist_covers or settings_copy or set_up_fixture" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-190
Exit: 0
Output:
    E
    E         Left contains one more item: 'Bash(uv run --quiet --script */scripts/sdlc.py retro *)'
    E         Use -v to get more diff
    E       AssertionError: assert {'window': {'...anges'}, ...]} == {'window': {'...anges'}, ...]}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Differing items:
    E         {'window': {'changes': 6, 'ran': [], 'of': 30, 'factory': 3, ...}} != {'window': {'changes': 5, 'ran': [], 'of': 30, 'factory': 3, ...}}
    E         Use -v to get more diff
    FAILED tests/test_tune.py::test_every_row_is_measured_or_says_why - Assertion...
    FAILED tests/test_evals.py::test_the_set_up_fixture_is_complete - AssertionEr...
    FAILED tests/test_evals.py::test_every_settings_copy_holds_every_rule[.claude/settings.json]
    FAILED tests/test_evals.py::test_every_settings_copy_holds_every_rule[evals/fixtures/product/change/.claude/settings.json]
    FAILED tests/test_hand_gate.py::test_the_hand_gate_admits_by_fixed_weight_alone
    FAILED tests/test_readiness.py::test_the_allowlist_covers_only_subcommands_that_read
    FAILED tests/test_tune.py::test_tune_runs_only_git_and_writes_nothing - Asser...
    FAILED tests/test_tune.py::test_tune_s_figures_are_the_retrospective_s - Asse...
    FAILED tests/test_evals.py::test_every_settings_copy_holds_every_rule[evals/fixtures/set-up/change/.claude/settings.json]
    FAILED tests/test_tune.py::test_tune_reads_nothing_of_the_factory_s_own - Ass...
    10 failed in 2.94s

### Call 37

Command:
    uv run --quiet --group dev pytest -q tests/test_tune.py -k "measured_or_says_why" 2>&1 | grep -E "^E  |^>|^FAILED|passed|failed" | cut -c1-260
Exit: 0
Output:
    >       assert rows and [r for r in rows if not _shaped(r) or "unmeasured" not in r] == []
    E       AssertionError: assert ([{'figure': 'round gate, seconds', 'value': {'median': None, 'p85': None}, 'n': 0, 'of': 'attempts'}, {'figure': 'roun..., {'figure': 'hand gate, slot wait in seconds', 'value': {'median': None, 'p85': None},
    E
    E         Left contains 20 more items, first extra item: {'figure': 'round gate, seconds', 'value': {'median': None, 'p85': None}, 'n': 0, 'of': 'attempts'}
    E         Use -v to get more diff)
    FAILED tests/test_tune.py::test_every_row_is_measured_or_says_why - Assertion...
    1 failed, 11 deselected in 0.63s

### Call 38

Command:
    uv run --quiet --group dev pytest -q -n 4 tests/test_tune.py tests/test_hand_gate.py tests/test_readiness.py tests/test_evals.py 2>&1 | tail -3; git diff scripts/sdlc.py | grep "^[+-]"; grep -n "machine-history\|\"ran\"" scripts/retro.py; sed -n 1,60p tests/test_setup_lifecycle.py; grep -n "setup_commit\|setup-commit" tests/test_setup_lifecycle.py | head; sed -n 1450,1460p tests/test_skills.py
Exit: 0
Output:
    1059:def _setup_commit(root: Path, capsys, *paths: str, check: bool = False) -> tuple[int, dict]:
    1061:    code = sdlc.cmd_setup_commit(root, list(paths), check_only=check)
    1089:def test_setup_commit_commits_only_its_paths(bare: Path, plugin: Path, capsys) -> None:
    1096:    code, out = _setup_commit(bare, capsys, *paths)
    1108:def test_setup_commit_subject_first_and_refresh(bare: Path, plugin: Path, capsys) -> None:
    1113:    code, out = _setup_commit(bare, capsys, *paths)
    1121:    code, out = _setup_commit(bare, capsys, ".sdlc/config.toml", ".sdlc/HEALTH.md")
    1130:def test_setup_commit_carries_no_attribution(bare: Path, plugin: Path, capsys) -> None:
    1133:    code, _ = _setup_commit(bare, capsys, *_first_setup(bare))
    1177:def test_setup_commit_refuses(bare: Path, plugin: Path, tmp_path: Path, capsys, case) -> None:
        ones it proposes for every session, runs it unasked."""
        assert not [r for r in _bash_rules(BY_ID["sdlc:setup"]) if "pr-check" in r]
        assert not [r for r in sdlc.ALLOW_RULES if "pr-check" in r]


    def test_setup_s_skill_stays_under_its_budget() -> None:
        """A rerun on a set-up repo reads `SKILL.md` alone: what only drafting needs is in drafts.md."""
        lines = len(BY_ID["sdlc:setup"].read_text(encoding="utf-8").splitlines())
        assert lines <= 150, f"setup's SKILL.md is {lines} lines"

### Call 39

Command:
    grep -rn "pr-check" tests/test_skills.py tests/test_pull_request.py tests/test_pr_reading.py | head; sed -n 1040,1125p tests/test_setup_lifecycle.py; grep -n "def _steps" -A14 tests/test_skills.py
    python3 - <<'EOF'
    def rep(p,a,b):
        s=open(p).read(); assert s.count(a)==1,(p,s.count(a)); open(p,'w').write(s.replace(a,b))
    rep('tests/test_skills.py','''    "sdlc:setup": ["path", "diff"],''','''    "sdlc:setup": ["path", "diff", "seed"],''')
    rep('tests/test_skills.py','''def test_setup_learns_where_its_risky_path_candidates_live() -> None:''','''def test_tune_s_side_file_stays_short() -> None:
        """561 R12: `tune.md` holds the goal, the outlets and the order of the writes: the figures are
        the script's, so prose saying what to read has nothing to add."""
        lines = (ROOT / "skills" / "setup" / "tune.md").read_text(encoding="utf-8").splitlines()
        assert len(lines) <= 70, f"setup's tune.md is {len(lines)} lines"


    def test_setup_learns_where_its_risky_path_candidates_live() -> None:''')
    rep('tests/test_retro.py','''    assert setup["lines"] == len(skill.splitlines()) and set(setup["branches"]) == {"drafts.md"}
    ''','''    assert setup["lines"] == len(skill.splitlines())
        assert set(setup["branches"]) == {"drafts.md", "tune.md"}
    ''')
    s=open('tests/test_tune.py').read()
    s+='''

    # ---------------------------------------------------------------- after the yes (R18)


    def test_seeds_then_config_make_two_commits(tmp_path: Path, capsys) -> None:
        """R18: the seeds are committed first, then the config, neither commit holding the other's
        path; the other way round `inbox-commit` refuses, since the config edit is uncommitted."""
        root = _repo(tmp_path)
        _config(root, '[commands]\\ncheck = "make check"\\n')
        register = root / ".sdlc" / "work" / "inbox.md"
        register.parent.mkdir()
        register.write_text("# Inbox\\n", encoding="utf-8", newline="\\n")
        assert sdlc.cmd_record(root) == 0
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Set up")
        seed = "## [2026-12-24-1] [idea] Split the slow tests\\n\\nThe gate runs them every round.\\n"
        register.write_text(f"# Inbox\\n\\n{seed}", encoding="utf-8", newline="\\n")
        _config(root, '[commands]\\ncheck = "make check"\\n[checks]\\ntimeout = 600\\n')
        head = _git(root, "rev-parse", "HEAD")
        capsys.readouterr()
        assert sdlc.cmd_inbox_commit(root) == 1
        assert ".sdlc/config.toml" in json.loads(capsys.readouterr().out)["refusals"][0]
        assert _git(root, "rev-parse", "HEAD") == head

        _config(root, '[commands]\\ncheck = "make check"\\n')
        assert sdlc.cmd_inbox_commit(root) == 0, capsys.readouterr().out
        _config(root, '[commands]\\ncheck = "make check"\\n[checks]\\ntimeout = 600\\n')
        assert sdlc.cmd_setup_commit(root, [".sdlc/config.toml"]) == 0, capsys.readouterr().out
        log = _git(root, "log", "--format=%s", "--name-only", f"{head}..HEAD").split("\\n\\n")
        config, filed = [part.splitlines() for part in "\\n".join(log).split("File ")]
        assert filed == ["2026-12-24-1", ".sdlc/work/inbox.md"]
        assert config[0].startswith("Refresh the sdlc setup") and config[1:] == [".sdlc/config.toml"]
        assert _git(root, "status", "--porcelain") == ""
    '''
    open('tests/test_tune.py','w').write(s)
    EOF
    grep -n "^def cmd_record" -A6 scripts/sdlc.py
    uv run --quiet --group dev pytest -q -n 4 tests/test_tune.py::test_seeds_then_config_make_two_commits tests/test_retro.py tests/test_skills.py -k "two_commits or branches or prose or side_file_stays or names_its_preview" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
    14025-    of each default behind a host doc, as of now. Writes nothing else. Setup runs it after every
    14026-    write, so the next drift compares against what the host was last offered.
    14027-
    14028-    The process and review docs hold only the host's answers to the guide: each gets
    14029-    `layout: answers` and a hash of the whole guide, so drift can say when the guide changed,
    E       TypeError: cmd_record() missing 2 required positional arguments: 'created' and 'gitignore_line'
    E           AssertionError: sdlc:setup: its preview names no 'seed': 'each path it writes, and for an edit its diff'
    E           assert False
    E            +  where False = _names('each path it writes, and for an edit its diff', 'seed')
    E       FileNotFoundError: [Errno 2] No such file or directory: '<path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/skills/setup/tune.md'
    E       AssertionError: assert {'drafts.md'} == {'drafts.md', 'tune.md'}
    E
    E         Extra items in the right set:
    E         'tune.md'
    E         Use -v to get more diff
    FAILED tests/test_tune.py::test_seeds_then_config_make_two_commits - TypeErro...
    FAILED tests/test_skills.py::test_every_wait_names_its_preview[sdlc:setup] - ...
    FAILED tests/test_skills.py::test_tune_s_side_file_stays_short - FileNotFound...
    FAILED tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills - As...
    4 failed, 25 passed in 4.58s

### Call 40

Command:
    python3 - <<'EOF'
    p='tests/test_tune.py'; s=open(p).read()
    i=s.index('    log = _git(root, "log", "--format=%s", "--name-only"')
    s=s[:i]+'''    filed, config = (
            _git(root, "show", "--format=%s", "--name-only", ref).split("\\n\\n") for ref in
            ("HEAD~1", "HEAD")
        )  # fmt: skip
        assert _git(root, "rev-parse", "HEAD~2") == head
        assert filed == ["File 2026-12-24-1", ".sdlc/work/inbox.md"]
        assert config[0].startswith("Refresh the sdlc setup") and config[1:] == [".sdlc/config.toml"]
        assert _git(root, "status", "--porcelain") == ""
    '''
    s=s.replace("sdlc.cmd_record(root) == 0","sdlc.cmd_record(root, [], False) == 0")
    s=s.replace('''[checks]\\ntimeout = 600\\n')
        assert sdlc.cmd_setup_commit''','''[checks]\\ntimeout = 600\\n')
        assert sdlc.cmd_record(root, [], False) == 0
        assert sdlc.cmd_setup_commit''')
    open(p,'w').write(s)

    open('skills/setup/tune.md','w').write('''# Setup — tune

    > What `/sdlc:setup tune` reads in place of `drafts.md`. `SKILL.md` names this file in its Step 0
    > and holds the WAIT that approves everything drafted below.

    **The goal: changes done faster, without weakening review.** The figures are this repo's own.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py tune
    ```

    When the shell saves long output to a file, `Read` that file whole.

    - **A figure** has its `value` and the `n` it was taken over, `of` attempts, changes, landings or
      rows. One marked `unmeasured` says why: it is unknown, never zero, and never guessed at. An empty
      `figures` only means this version has none for that key.
    - **`guards_review`**: changing this key can change what a review or a gate checks.
    - **`note`**: a fact the values alone don't show.

    ## What to propose

    Read the task files and tests to see what a key would need here, and the register (`config`'s
    `work.register`) for a seed already there: name it, never file it twice. What each key does is in
    `${CLAUDE_PLUGIN_ROOT}/docs/REFERENCE.md`. Each proposal cites its figure and `n`, and is one of:

    1. **A config edit that works on its own**, shown as a diff of `.sdlc/config.toml`.
    2. **A seed for a change to this repo's code**, which setup never makes itself. The seed carries
       any config key that needs that code. **A key naming a command the base branch doesn't have yet
       goes only in the seed for that code**, never in this run's config edits: the gate would call a
       command that isn't there.
    3. **A gap in the plugin itself**: print the `/sdlc:bug` line for the person to type, naming nothing
       about this repo.

    **A proposal that would lighten a review** starts `lightens review:` and says what is no longer
    checked, here and in the question's preview. Judge the effect, not the edit: a first entry in
    `review.sensitive` gives every change that misses it the light depth.

    **With nothing worth changing, say so and stop**: ask nothing and write nothing. Never edit
    `.sdlc/factory.toml`.

    ## Drafting a seed

    Take one id for each, and draft it as it will be appended to the register:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry --count <seeds>
    ```

    ```
    ## [<id>] [idea] <what the code would do, in a few words>

    <The figure and its n, the code to write, and the exact config lines that land with it, in
    backticks. No line starts with # or with a word and a colon, but the two below.>
    Theme: <a word the register already uses>
    Raised <today's date>.
    ```

    Then go to Step 4 in `SKILL.md`.

    ## After the yes

    Seeds first, while nothing else is uncommitted, since `inbox-commit` refuses beside a config edit:
    append them to the register, commit them, and only then edit the config, in Step 5.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit
    ```

    If it refuses, say what it printed and that the seeds are in the register, uncommitted, then go on
    with the config edits, which stand alone. With no config edit, stop there: Step 5 has nothing to do.
    ''')
    def rep(p,a,b):
        s=open(p).read(); assert s.count(a)==1,(s.count(a),a); open(p,'w').write(s.replace(a,b))
    f='skills/setup/SKILL.md'
    rep(f,'''with `product` or `project` to add that doc to a repo already set up, or with `reset` to put a doc or template override back to the plugin's default.''','''with `product` or `project` to add that doc to a repo already set up, with `tune` to propose settings, and seeds for the code they need, from what the repo's own history shows, or with `reset` to put a doc or template override back to the plugin's default.''')
    rep(f,'''argument-hint: "[product | project — add that doc | reset <doc | template | all>]"''','''argument-hint: "[product | project — add that doc | tune — fit the settings to the history | reset <doc | template | all>]"''')
    rep(f,'''/scripts/sdlc.py update *)'
    ''','''/scripts/sdlc.py update *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py tune *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit *)'
    ''')
    rep(f,'''usually sets, and stop.** Nothing below applies but two lines: with `git.land` `pr`, say changes
    land through pull requests (`[git] land = "pr"`) and offer `sdlc.py pr-check`, as Step 6 does; with
    `uncommitted` not empty, end with its refresh commit for those paths.
    ''','''usually sets, and stop.** Nothing below applies but two lines of Step 6: its pull request offer,
    and, with `uncommitted` not empty, its refresh commit for those paths.

    **With the argument `tune`**, complete or not, `Read` `${CLAUDE_PLUGIN_ROOT}/skills/setup/tune.md`
    in place of `drafts.md`, then come back for Step 4. With no `.sdlc/config.toml`, say to run
    `/sdlc:setup` first and stop.
    ''')
    rep(f,'''labelled as uncommitted edits already there, which the commit carries too. Ask, every path listed:
    ''','''labelled as uncommitted edits already there, which the commit carries too. With seeds (`tune`),
    `<paths>` holds the register too and `<commit>` ends `and file <ids> as "File <ids>"`, which is all
    it says with no config edit. Ask, every path listed:
    ''')
    rep(f,'''an option in that order, labelled as written, `header` the skill's name, and each path it writes,
    and for an edit its diff as the `preview` of each yes option.''','''an option in that order, labelled as written, `header` the skill's name, and each path it writes,
    for an edit its diff, and each seed exactly as it will be appended as the `preview` of each yes
    option.''')
    rep(f,'''## Step 5 — Write and prove it

    ''','''## Step 5 — Write and prove it

    With seeds, do `tune.md`'s *After the yes* first: they are committed before any config is written.

    ''')
    rep(f,'''reset, what was taken and what was left in `report` and why. With `archive.target` `github`, one
    line more: a base branch that takes changes only by pull request can set `[git] land = "pr"`, and
    `sdlc.py pr-check` lists what the repo needs first. Offer it, and run it only if the human asks. End
    ''','''reset, what was taken and what was left in `report` and why. With `archive.target` `github` or
    `git.land` `pr`, offer `sdlc.py pr-check`, run only if the human asks: it lists what the repo needs
    for `[git] land = "pr"`, which lands changes through pull requests. End
    ''')
    EOF
    wc -l skills/setup/*.md
Exit: 0
Output:
         238 skills/setup/drafts.md
         161 skills/setup/SKILL.md
          70 skills/setup/tune.md
         469 total

### Call 41

Command:
    cat -n skills/setup/SKILL.md | sed -n 24,161p
Exit: 0
Output:
       142	```
       143	git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"
       144	```
       145
       146	and for a refresh's refused commit, or `uncommitted` paths an earlier run left (`readiness`):
       147
       148	```
       149	git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"
       150	```
       151
       152	Then the next step: `/sdlc:intent` for the first change.
       153
       154	## Out of scope
       155
       156	- Pushing, opening an issue (`/sdlc:intent` opens the first), or committing what an earlier run left.
       157	- Rewriting an existing `CLAUDE.md`, `AGENTS.md`, review or process doc. Additions are proposed as diffs.
       158	- Writing templates in `.sdlc/templates/`. The plugin's are generic; a repo adds its own later.
       159	- Removing the setup. That's `/sdlc:uninstall`.
       160	- Allowing anything that writes. `new`, `ship`, `close` and `archive` keep asking.
       161	- Recording the profile. The answers steer the drafts; no config key keeps them.

### Call 42

Command:
    python3 - <<'EOF'
    f='skills/setup/SKILL.md'; s=open(f).read()
    def rep(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    rep('''Runs once per repo, and again whenever someone wants to know whether it is still set up, which is
    always worth doing after the plugin updates. On a repo that already is, it reports that and offers
    only what's missing, and what the update changed under the docs it copied. **It writes nothing
    until the human has seen every file and every edit and said yes**, a yes that also commits the
    paths it wrote, only those, on the base branch. It never pushes.
    ''','''Runs once per repo, and again after the plugin updates or to check it is still set up: then it
    offers only what's missing and what the update changed under the docs it copied. **It writes
    nothing until the human has seen every file and every edit and said yes**, a yes that also commits
    the paths it wrote, only those, on the base branch. It never pushes.
    ''')
    rep('''usually sets, and stop.** Nothing below applies but two lines of Step 6: its pull request offer,
    and, with `uncommitted` not empty, its refresh commit for those paths.
    ''','''usually sets, and stop.** Nothing below applies but two parts of Step 6: with `git.land` `pr`, its
    `pr-check` offer; with `uncommitted` not empty, its refresh commit for those paths.
    ''')
    rep('''**With the argument `tune`**, complete or not, `Read` `${CLAUDE_PLUGIN_ROOT}/skills/setup/tune.md`
    in place of `drafts.md`, then come back for Step 4. With no `.sdlc/config.toml`, say to run
    `/sdlc:setup` first and stop.
    ''','''**With the argument `tune`**, complete or not, `Read` `${CLAUDE_PLUGIN_ROOT}/skills/setup/tune.md`
    instead of the drafts, or, with no `.sdlc/config.toml`, say to run `/sdlc:setup` first and stop.
    ''')
    rep('''labelled as uncommitted edits already there, which the commit carries too. With seeds (`tune`),
    `<paths>` holds the register too and `<commit>` ends `and file <ids> as "File <ids>"`, which is all
    it says with no config edit. Ask, every path listed:
    ''','''labelled as uncommitted edits already there, which the commit carries too. With seeds (`tune`),
    add `and file <ids> as "File <ids>"` to `<commit>`, or make it that alone with no config edit, and
    the register to the question's paths, never to the script's. Ask, every path listed:
    ''')
    rep('''for an edit its diff, and each seed exactly as it will be appended as the `preview` of each yes
    option. A preview past 40 lines keeps its
    approving part and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no
    file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;
    dismissed, empty, timed out or refused is a no. If the tool is unavailable or refused, ask the same
    text, answers in parentheses, right after what the preview holds, and stop.
    ''','''for an edit its diff, and each seed exactly as it will be appended, as the `preview` of each yes
    option. A preview past 40 lines keeps its approving part and ends "… <k> more lines in <path>", or
    "… <k> more lines, shown above" when no file holds them yet. Only a chosen `yes` (or `yes, …`), or
    a yes typed in Other, approves; dismissed, empty, timed out or refused is a no. If the tool is
    unavailable or refused, ask the same text, answers in parentheses, right after what the preview
    holds, and stop.
    ''')
    rep('''With seeds, do `tune.md`'s *After the yes* first: they are committed before any config is written.

    Write each file, `Edit` each existing one exactly as approved: a `refresh` doc is written as its
    approved `proposed` text, and a `factory` entry's `proposed` is `.sdlc/factory.toml`'s new text,
    its key's one line gone. A template override being reset is deleted by the script, which takes
    only a file name in `.sdlc/templates/` and refuses one with uncommitted edits:
    ''','''With seeds, do `tune.md`'s *After the yes* first: they are committed before the config is written.
    Write each file, `Edit` each existing one exactly as approved: a `refresh` doc is written as its
    approved `proposed` text, and a `factory` entry's `proposed` is `.sdlc/factory.toml`'s new text,
    its key's one line gone. The script deletes a template override being reset, by its file name in
    `.sdlc/templates/`, and refuses one with uncommitted edits:
    ''')
    rep('''Every item written should now be `ok`, `drift` included unless the human left a `refresh` out. One that isn't is a draft that didn't do what it said: say
    which, rather than reporting success. If a gate command was set, run it once and say whether it
    passed; a gate that fails on a clean tree isn't one yet.
    ''','''Every item written should now be `ok`, `drift` included unless the human left a `refresh` out: say
    which isn't, rather than reporting success. If a gate command was set, run it once and say whether
    it passed; a gate that fails on a clean tree isn't one yet.
    ''')
    rep('''reset, what was taken and what was left in `report` and why. With `archive.target` `github` or
    `git.land` `pr`, offer `sdlc.py pr-check`, run only if the human asks: it lists what the repo needs
    for `[git] land = "pr"`, which lands changes through pull requests. End
    with the commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit
    for the human to run instead, naming exactly the paths written, `.sdlc/setup.json` among them:

    ```
    git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"
    ```

    and for a refresh's refused commit, or `uncommitted` paths an earlier run left (`readiness`):

    ```
    git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"
    ```
    ''','''reset, what was taken and what was left in `report` and why. With `archive.target` `github`, offer
    `sdlc.py pr-check`, run only if the human asks: it lists what the repo needs for `[git] land =
    "pr"`, which lands changes through pull requests. End with each commit's subject and short `sha`.
    When `setup-commit` refused (say why), print the commit for the human to run instead, naming
    exactly the paths written, `.sdlc/setup.json` among them, the second for a refresh's, or for
    `uncommitted` paths an earlier run left (`readiness`):

    ```
    git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"
    git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"
    ```
    ''')
    rep('''- Removing the setup. That's `/sdlc:uninstall`.
    ''','')
    open(f,'w').write(s)
    EOF
    wc -l skills/setup/SKILL.md
    uv run --quiet --group dev pytest -q -n 4 tests/test_skills.py tests/test_tune.py tests/test_evals.py tests/test_surface.py tests/test_prompts.py tests/test_prompt_paths.py tests/test_pull_request.py tests/test_retro.py -k "not test_pull or setup or pr_check" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-220
Exit: 0
Output:
         153 skills/setup/SKILL.md
    E       AssertionError: setup's SKILL.md is 153 lines
    E       assert 153 <= 150
    FAILED tests/test_skills.py::test_setup_s_skill_stays_under_its_budget - Asse...
    1 failed, 1259 passed in 83.98s (0:01:23)

### Call 43

Command:
    python3 - <<'EOF'
    f='skills/setup/SKILL.md'; s=open(f).read()
    def rep(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    rep('''(`archive.target` `none`) are answers, not gaps. It also gives the commands the repo's task files
    suggest (`candidates`), the permission rules it proposes, and the default docs to draft from
    (`defaults`). `config` gives every path and setting as resolved, `drift` what the plugin changed
    under the docs setup copied. `readiness`'s `uncommitted` names setup's own paths with uncommitted
    changes. `update --installed` says whether this session runs an older copy than is installed.
    ''','''(`archive.target` `none`) are answers, not gaps. It also gives the commands the repo's task files
    suggest (`candidates`), the permission rules it proposes, the default docs to draft from
    (`defaults`) and setup's own paths with uncommitted changes (`uncommitted`). `drift` is what the
    plugin changed under the docs setup copied.
    ''')
    rep('''`${CLAUDE_PLUGIN_ROOT}/skills/setup/drafts.md` now. `drafts.md` holds what `drift`'s lists mean,
    what each argument drafts, and Steps 1 to 3, which learn the repo, ask about the gaps and draft
    every file. Work through them, then come back for Step 4.
    ''','''`${CLAUDE_PLUGIN_ROOT}/skills/setup/drafts.md` now. `drafts.md` holds what `drift`'s lists mean,
    what each argument drafts, and Steps 1 to 3, which draft every file. Then come back for Step 4.
    ''')
    rep('''an option in that order, labelled as written, `header` the skill's name, and each path it writes,
    for an edit its diff, and each seed exactly as it will be appended, as the `preview` of each yes
    option. A preview past 40 lines keeps its approving part and ends "… <k> more lines in <path>", or
    "… <k> more lines, shown above" when no file holds them yet. Only a chosen `yes` (or `yes, …`), or
    a yes typed in Other, approves; dismissed, empty, timed out or refused is a no. If the tool is
    unavailable or refused, ask the same text, answers in parentheses, right after what the preview
    holds, and stop.
    ''','''an option in that order, labelled as written, `header` the skill's name, and each path with its
    edit's diff, and each seed exactly as it will be appended, as the `preview` of each yes option. A
    preview past 40 lines keeps its approving part and ends "… <k> more lines in <path>", or "… <k>
    more lines, shown above" when no file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes
    typed in Other, approves; dismissed, empty, timed out or refused is a no. If the tool is unavailable
    or refused, ask the same text, answers in parentheses, right after what the preview holds, and stop.
    ''')
    open(f,'w').write(s)
    EOF
    wc -l skills/setup/SKILL.md
    uv run --quiet --group dev pytest -q -n 4 tests/test_skills.py -k "setup or wait or preview or side_file or rule or tune" 2>&1 | tail -4
Exit: 0
Output:
         150 skills/setup/SKILL.md
    ........................................................................ [ 33%]
    ........................................................................ [ 67%]
    ....................................................................     [100%]
    212 passed in 3.78s

### Call 44

Command:
    sed -n 60,102p docs/FEATURES.md | cut -c1-260; sed -n 28,95p README.md; sed -n 222,245p README.md; grep -n "\*\*Setup: \`drift()\`" -A32 AGENTS.md; sed -n 378p docs/CONTRIBUTING.md; grep -n "setup.*product.*reset\|\[product | project" -r README.md docs guide .claude-plugin | head
Exit: 0
Output:
    320-the tree whole, and only paths `setup_writable()` allows, never one under `work_rel()` (the
    321-register stays `inbox-commit`'s and close's). Its subject is `SETUP_SUBJECTS`' and its message
    322-nothing else, no trailer; every refusal is found before anything is staged, and a commit git
    323-refuses is unstaged again. It never pushes and is never in `READ_ONLY`; its `--check`, run before
    324-setup's question, writes nothing, so it is no write before a WAIT. REFERENCE.md, *After an
    325-update*; `cmd_record()`, `cmd_readiness()`.
    326-
    327-**Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
    328-(`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, which runs
    329-`sdlc.py update --hook` at a session's `startup`. It only advises: one line or nothing, exit 0
    330-always, never an update; the line is the release's, else setup's (`setup_nudge()`). The check
    331-(`scripts/updates.py`) is one `git ls-remote` on the running manifest's `repository` and one `claude
    332-plugin list --json` (`plugin_installs()`, its one reader), at most once a day: the answer is cached
    333-in `sdlc-update.json` in the git common dir (`UPDATE_CACHE`). That cache and the base branch's CI
    334-reading, `sdlc-ci.json` (`CI_CACHE`, `base_ci()`, which `status` and `preflight` write), each
    335-proposed change's pull request as GitHub has it, `sdlc-pull-requests.json` (`PR_CACHE`, which
    336-`status` writes and the board only reads), and ship's
    337-marker of the step a ship by hand is at, `sdlc-ship.<NNN-slug>.json` (`SHIP_MARKER`, written by
    338-`base`, `resolve`, `preflight`, `accept` and `findings` only with `--shipping`, removed by `ship`,
    | `skills/<name>/SKILL.md` | the `sdlc` skills; the directory name is the skill's name. Any other `*.md` beside it is a branch file, read only when the script says it applies (ship's, from `preflight`'s `branches`; setup's `drafts.md`, unle

### Call 45

Command:
    python3 - <<'EOF'
    def rep(p,a,b):
        s=open(p).read(); assert s.count(a)==1,(p,s.count(a),a[:60]); open(p,'w').write(s.replace(a,b))
    rep('AGENTS.md','''`breaking` is only what the plugin would now misread: rename or drop a config key, or make the
    script read a new template heading, and `RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the
    same change. `git.attribution` has no default on purpose: unset is a question setup asks.
    `readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false: a wrong
    true skips a host's setup without a word. The `setup` case's fixture must stay complete
    (`test_the_set_up_fixture_is_complete`). A nudge in `status` is never a problem: `vet --strict`
    refuses. Setup's one yes also commits what it wrote, through `setup-commit`
    (`cmd_setup_commit()`): one commit on the base branch in the main checkout, under `_main_lock()`,
    of the named paths that changed and `.sdlc/setup.json` alone, staged by literal pathspec, never
    the tree whole, and only paths `setup_writable()` allows, never one under `work_rel()` (the
    register stays `inbox-commit`'s and close's). Its subject is `SETUP_SUBJECTS`' and its message
    nothing else, no trailer; every refusal is found before anything is staged, and a commit git
    refuses is unstaged again. It never pushes and is never in `READ_ONLY`; its `--check`, run before
    setup's question, writes nothing, so it is no write before a WAIT. REFERENCE.md, *After an
    update*; `cmd_record()`, `cmd_readiness()`.
    ''','''`breaking` is only what the plugin would now misread: rename or drop a config key, or make the
    script read a new template heading, and `RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the
    same change. `git.attribution` has no default on purpose: unset is a question setup asks.
    `readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false. The
    `setup` case's fixture must stay complete (`test_the_set_up_fixture_is_complete`). Setup's one yes
    also commits what it wrote, through `setup-commit` (`cmd_setup_commit()`): one commit on the base
    branch in the main checkout, under `_main_lock()`, of the named paths that changed and
    `.sdlc/setup.json` alone, and only paths `setup_writable()` allows, never one under `work_rel()`.
    Its message is one of `SETUP_SUBJECTS`, no trailer; every refusal is found before anything is
    staged. It never pushes and is never in `READ_ONLY`; its `--check`, run before the question, writes
    nothing. `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`): each key with the figures the
    last `ARCH_LOOKBACK` changes hold for it, by git reads alone, no host command, nothing of the
    factory's own, and it proposes nothing; the skill does. Its yes also files seeds, by `inbox-commit`
    and before the config, so a key that needs host code never lands ahead of it. REFERENCE.md, *After
    an update*; `cmd_record()`, `cmd_readiness()`.
    ''')
    rep('docs/FEATURES.md','''- **`worktree`**: the checkout''','''- **`tune`**: `sdlc.py tune`, which prints each config key with its value, its default and the figures the last 30 closed changes hold for it, each with its `n` or why it is unmeasured. `/sdlc:setup tune` reads it and proposes config edits, seeds for the code a key needs, and bugs in the plugin. Read-only, and it runs no host command. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`, `retro`, `seed`.
    - **`worktree`**: the checkout''')
    rep('docs/FEATURES.md','''or refreshes what an update changed under it, and commits what it wrote behind its one yes. Specified: `skills/setup/SKILL.md`. Depends on: `drift`, `process doc`.''','''or refreshes what an update changed under it, and commits what it wrote behind its one yes; with `tune`, it fits the settings to what the repo's history shows. Specified: `skills/setup/SKILL.md`. Depends on: `drift`, `process doc`, `tune`.''')
    rep('docs/PROCESS.md','''calls: config, readiness, drift, update --installed, record, setup-commit, reset, vet<br/>writes: .sdlc/config.toml, the process and review docs"]''','''calls: config, readiness, drift, update --installed, record, setup-commit, reset, vet, tune, next-entry, inbox-commit<br/>writes: .sdlc/config.toml, the process and review docs, with tune seeds in the register"]''')
    rep('README.md','''| `/sdlc:setup` | once per repo, and after each update: set it up, or refresh what the update changed |''','''| `/sdlc:setup` | once per repo, and after each update: set it up, or refresh what the update changed; with `tune`, once changes have closed: fit the settings to how they ran |''')
    rep('README.md','''base branch (`Set the repo up for the sdlc plugin`); it never pushes. Run `/sdlc:setup` again any
    time to check the repo is still set up.
    ''','''base branch (`Set the repo up for the sdlc plugin`); it never pushes. Run `/sdlc:setup` again any
    time to check the repo is still set up.

    Once some changes have closed, `/sdlc:setup tune` reads how they ran (gate times, waits, stops) and
    proposes what would make the next ones faster without weakening review: settings to change, and
    seeds for the code a setting needs first. Nothing is written until you say yes. See
    [Fitting the settings to your history](docs/REFERENCE.md#fitting-the-settings-to-your-history-sdlcsetup-tune).
    ''')
    rep('docs/CONTRIBUTING.md','''setup's `drafts.md`, unless `readiness` says `complete`) |''','''setup's `drafts.md`, unless `readiness` says `complete`, and its `tune.md`, with the argument `tune`) |''')
    rep('docs/REFERENCE.md','''A later setup numbers on from that history.

    ''' if open('docs/REFERENCE.md').read().count('''A later setup numbers on from that history.

    ''')==1 else '''XX''','''A later setup numbers on from that history.

    ### Fitting the settings to your history: `/sdlc:setup tune`

    The keys that make changes faster (`round_check` with `land_rest`, the `[review]` lists that decide
    depth) help only where your changes spend their time. **`sdlc.py tune`** (read-only, JSON) sets each
    config key beside what your history holds for it: the last 30 closed changes, across
    retrospectives, and the last retrospective's report. It makes git reads alone: it runs none of your
    commands, reaches no network, and never prints a change's own numbers.

    - **`window`**: how many changes were read (`changes`, at most `of`), how many the factory built and
      how many were built by hand, and the first and last by name.
    - **`keys`**: every key, with its `value` as resolved, its `default`, whether your file `set`s it,
      `guards_review` (changing it can change what a review or a gate checks) and its `figures`. A
      `note` appears in two cases: `commands.land_rest` while `round_check` is set and it isn't, since a
      round check's gate is then never reused at a landing; and `review.sensitive` while it is empty
      and the factory is enabled, since every run then reviews at full depth and a first entry gives
      each run that misses it the light one.
    - **`overall`**: what no one key decides: lead time and its shares, what idle and ready time waited
      on, waits for the machine, red round gates, prompts, stops, and rework within a change.

    A figure is measured, `{figure, value, n, of}`, `n` counting what it was taken over (`attempts`,
    `changes`, `landings` or `rows`), or `{figure, value: null, n: 0, unmeasured}`, saying why: unknown,
    never zero. Four are always unmeasured, since no record holds them: a builder's own check runs,
    ship's own runs of `check` and `build`, and slot waits per command. A key with `figures: []` is one
    this version has no figure for. `retro.evidence`, `retro.indicators` and `retro.test_times` run only
    in a retrospective: `tune` shows the indicator rows its last report holds, each
    `[name, unit, value]`, and no output of the other two. The factory's own settings,
    `[machine] slots` among them, aren't in it.

    With a config that won't parse, `tune` says why and exits 1.

    **`/sdlc:setup tune`** reads that and proposes three kinds of change, each citing its figure and
    `n`: a config edit that works on its own; a seed for a change to your code, which carries any key
    that needs that code, so a gate is never pointed at a command that isn't there yet; and a gap in the
    plugin, as a `/sdlc:bug` line for you to type. One that would make a review check less is marked
    `lightens review:`, with what is no longer checked. Its one question names each path and each seed.
    After a yes the seeds are committed first (`File <ids>`, by `inbox-commit`), then the config
    (`Refresh the sdlc setup for <plugin version>`, by `setup-commit`): two commits, neither pushed.
    With nothing worth changing it says so, asks nothing and writes nothing.

    ''')
    EOF
    git diff --stat; awk '/^## Architecture/{s=NR} /^## Invariants/{print NR-s}' AGENTS.md
    cat > .sdlc/work/561-setup-tunes-settings-from-history/checks.md <<'EOF'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The prompt names its goal and three outlets

    R13: prose in `tune.md`, which only an edit of it removes.

    ```sh
    flat=$(tr -s '[:space:]' ' ' < skills/setup/tune.md)
    for said in 'changes done faster, without weakening review' 'A config edit that works on its own' \
      "A seed for a change to this repo's code" 'any config key that needs that code' \
      'A gap in the plugin itself' '/sdlc:bug'; do
      printf '%s' "$flat" | grep -qF -- "$said" || exit 1
    done
    ```

    ## A key never lands ahead of its code

    R14: prose in `tune.md`, which only an edit of it removes.

    ```sh
    flat=$(tr -s '[:space:]' ' ' < skills/setup/tune.md)
    printf '%s' "$flat" | grep -qF "A key naming a command the base branch doesn't have yet goes only in the seed for that code" &&
    printf '%s' "$flat" | grep -qF "never in this run's config edits"
    ```

    ## A lighter review is shown as one

    R15: prose in `tune.md`, which only an edit of it removes.

    ```sh
    flat=$(tr -s '[:space:]' ' ' < skills/setup/tune.md)
    printf '%s' "$flat" | grep -qF 'starts `lightens review:` and says what is no longer checked' &&
    printf '%s' "$flat" | grep -qF "here and in the question's preview"
    ```

    ## Nothing to change writes nothing

    R16: prose in `tune.md`, which only an edit of it removes.

    ```sh
    flat=$(tr -s '[:space:]' ' ' < skills/setup/tune.md)
    printf '%s' "$flat" | grep -qF 'With nothing worth changing, say so and stop' &&
    printf '%s' "$flat" | grep -qF 'ask nothing and write nothing'
    ```

    ## Seeds are filed before the config is written

    R18: the order is prose in the skill, which only an edit of it changes. `tests/test_tune.py` proves
    why it matters.

    ```sh
    tr -s '[:space:]' ' ' < skills/setup/tune.md | grep -qF 'Seeds first, while nothing else is uncommitted' &&
    sed -n '/^## Step 5/,/^## Step 6/p' skills/setup/SKILL.md | tr -s '[:space:]' ' ' |
      grep -qF 'they are committed before the config is written'
    ```

    ## The docs name tune

    R19: each doc's passage goes only when someone removes it.

    ```sh
    grep -qF 'sdlc.py tune' docs/REFERENCE.md && grep -qF '/sdlc:setup tune' docs/REFERENCE.md &&
    grep -qF -- '- **`tune`**' docs/FEATURES.md &&
    grep -F 'setup["/sdlc:setup' docs/PROCESS.md | grep -qF 'tune, next-entry, inbox-commit' &&
    grep -qF '/sdlc:setup tune' README.md && grep -qF '`tune.md`' docs/CONTRIBUTING.md &&
    grep -qF '/sdlc:setup tune' AGENTS.md
    ```
    EOF
    uv run --quiet --script scripts/sdlc.py accept 561; echo "exit $?"
    uv run --quiet --script scripts/sdlc.py drift | head -20
    uv run --quiet --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_defaults.py tests/test_nothing_local.py tests/test_registry.py 2>&1 | tail -8
Exit: 0
Output:
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/guide/review.md"
        },
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 42%]
    ........................................................................ [ 85%]
    .........................                                                [100%]
    169 passed in 2.50s

### Call 46

Command:
    grep -n "elif stray:" scripts/sdlc.py; grep -n "each seed exactly" skills/setup/SKILL.md; tail -2 skills/setup/tune.md; sed -n 20,24p skills/setup/SKILL.md
Exit: 0
Output:
    12350:    elif stray:
    86:edit's diff, and each seed exactly as it will be appended, as the `preview` of each yes option. A
    If it refuses, say what it printed and that the seeds are in the register, uncommitted, then go on
    with the config edits, which stand alone. With no config edit, stop there: Step 5 has nothing to do.
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py reset *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py update *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py tune *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit *)'

### Call 47

Command:
    uv run --quiet --group dev pytest -q -n 4 tests/test_skills.py tests/test_tune.py -k "setup or two_commits or side_file or preview or rule" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200; sed -n '/^def setup_nudge/,/"""$/p' scripts/sdlc.py
Exit: 0
Output:
    E            +  where False = _names("each path with its edit's diff", 'seed')
    E       AssertionError: setup's tune.md is 71 lines
    E       assert 71 <= 70
    E        +  where 71 = len(['# Setup — tune', '', '> What `/sdlc:setup tune` reads in place of `drafts.md`. `SKILL.md` names this file in its Ste...fted below.', '', "**The goal: changes done faster,
    E       AssertionError: sdlc:setup: no allowed-tools rule for ['uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry --count <seeds>']
    E       assert not ['uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry --count <seeds>']
    E       AssertionError: assert 0 == 1
    E        +  where 0 = <function cmd_inbox_commit at 0x10819b110>(PosixPath('<tmp>/pytest-of-<user>/pytest-5593/popen-gw2/test_seeds_then_config_ma
    E        +    where <function cmd_inbox_commit at 0x10819b110> = sdlc.cmd_inbox_commit
    FAILED tests/test_skills.py::test_every_wait_names_its_preview[sdlc:setup] - ...
    FAILED tests/test_skills.py::test_tune_s_side_file_stays_short - AssertionErr...
    FAILED tests/test_skills.py::test_every_command_a_skill_runs_has_a_rule[sdlc:setup]
    FAILED tests/test_tune.py::test_seeds_then_config_make_two_commits - Assertio...
    4 failed, 157 passed in 1.17s
    def setup_nudge(root: Path) -> str | None:
        """One line for status (and the hook) when setup has something to do since the plugin it last
        recorded: no record, one that won't read, or one older than the running plugin with
        `drift_pending()`. None when the repo isn't set up, the record is current (one file read, no
        drift), or an older record's drift is clean, which is where setup would stop at `complete`.
        A drift that can't be read keeps the line."""

### Call 48

Command:
    python3 - <<'EOF'
    def rep(p,a,b):
        s=open(p).read(); assert s.count(a)==1,(p,s.count(a),a[:60]); open(p,'w').write(s.replace(a,b))
    rep('scripts/retro.py','''    """`tune()` of the main checkout as JSON, a key or an `overall` row a line, so a session's
        shell shows it whole. Writes nothing.''','''    """`tune()` of the main checkout as JSON, a key or an `overall` row a line, which keeps it
        short enough for most repos' to show whole in a session. Writes nothing.''')
    rep('scripts/retro.py','''is not pure, and it is never run on its own: `sdlc.py retro` and `sdlc.py retro-commit` are its
    commands.''','''is not pure, and it is never run on its own: `sdlc.py retro`, `retro-commit`, `tune` (each config
    key beside its figures, for `/sdlc:setup tune`), `hosts` and `harness` are its commands.''')
    EOF
    git diff scripts/sdlc.py | grep "^[-+]" | grep stray; wc -l skills/setup/SKILL.md skills/setup/tune.md
    git grep -n "\`product\`, \`project\`\|setup product\|setup reset" -- README.md docs AGENTS.md guide .claude-plugin plugins/factory/README.md scripts/sdlc.py | cut -c1-170
    git grep -n "retro_insights()\|read-only commands\|pr-check" -- README.md docs AGENTS.md scripts plugins/factory/README.md | cut -c1-170
    git grep -n "setup-commit" -- AGENTS.md docs scripts/sdlc.py plugins/factory/README.md | cut -c1-150
Exit: 0
Output:
    docs/REFERENCE.md:1987:A lightweight repo gets none. `/sdlc:setup product` drafts it later.
    scripts/sdlc.py:14590:                    "fix": f"add it back, or `/sdlc:setup reset {p.name}` to use the plugin's",
    docs/FEATURES.md:59:- **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` c
    docs/REFERENCE.md:458:**To switch,** run `sdlc.py pr-check`, which `/sdlc:setup` offers on a repo tracked on GitHub. It
    scripts/closing.py:4378:    """One line of `pr-check`: `met`, `unmet` or, when it can't be told, `unknown`, with what to do
    scripts/retro.py:3898:    `retro()`, `retro_report()`, `retro_insights()` and `tune()` alone. `sdlc.git_memo` is read as
    scripts/retro.py:7142:    Markdown, or with `insights` each synthesis question and its figures (`retro_insights()`).
    scripts/sdlc.py:143:    "close", "deployed", "pr-check", "sync", "lookup", "config", "readiness", "drift", "record",
    scripts/sdlc.py:1057:# None. Opened only by the retrospective's `retro()`, `retro_report()` and `retro_insights()`.
    scripts/sdlc.py:5707:    "pr-check",
    scripts/sdlc.py:13687:        return "permissions", "ok", f"{SETTINGS} allows the read-only commands"
    AGENTS.md:316:also commits what it wrote, through `setup-commit` (`cmd_setup_commit()`): one commit on the base
    docs/PROCESS.md:22:  setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, record, setup-commit, reset, vet, tune,
    docs/REFERENCE.md:813:5. setup commits what it wrote behind the same yes, through `sdlc.py setup-commit`, as
    docs/REFERENCE.md:887:**`sdlc.py setup-commit`** is how setup commits what it wrote, behind its one yes: one commit on
    docs/REFERENCE.md:892:named changed. `setup-commit --check`, run before the question, writes nothing and names the
    docs/REFERENCE.md:994:(`Refresh the sdlc setup for <plugin version>`, by `setup-commit`): two commits, neither pushed.
    scripts/sdlc.py:144:    "setup-commit", "reset", "update",
    scripts/sdlc.py:9405:# The commits setup and uninstall make on the base branch: setup's by `setup-commit` behind its
    scripts/sdlc.py:14188:    "setup-commit",

### Call 49

Command:
    sed -n 1050,1062p scripts/sdlc.py; git grep -n "inbox-commit" -- README.md docs AGENTS.md guide scripts/sdlc.py | cut -c1-230; sed -n 12255,12275p scripts/sdlc.py; grep -n '"inbox-commit",$' -A6 scripts/sdlc.py; sed -n 1130,1175p docs/REFERENCE.md
Exit: 0
Output:
    the base branch hasn't pushed closes it (every commit on it, with no remote-tracking ref): that
    one is left for the push. `intake` lists as `dangling` an issue labelled `triaged` that nothing
    records anymore, which includes one whose send-back failed, or that waits on that push, flagged
    `waits_on_push` so triage leaves it be (null for each, with `dangling_unread`, when the unpushed
    commits can't be read, and triage offers none). `sdlc.py
    sync` marks a change's own `closes:` issues as soon as its intent names them, so a filer hears
    the change took the issue on, and sends one that left the line back to triage, with a comment saying
    so, unless another record holds it now.

    **Your instructions.** With `sdlc-factory`'s supervisor ledger holding open lines, `sdlc.py status`
    prints `■ Your instructions` after `■ Next up`, the ranked lines first, by rank: each line's id,
    `#<rank>` when ranked, its name, or with none the person's words (each further line of the words,
    every line under a name, indented beneath), what it names, an older line's condition and pointers,
    each only when present, a clarified line's `clarified from:` words (the person's own, *A factory
    run's words mid-run*), and its how-to-check words on a line of their own, a section of its own,
    never under *Needs you* (`plugins/factory/README.md`, *Your instructions about the queue*).

    **What comes next.** `sdlc.py status` ends with a `■ Next up` section: what to start once the open
    changes are done, from the main checkout's `.sdlc/work/inbox.md` and direction doc. A
    missing file adds nothing. Each entry's heading starts with its id, `## [2026-10-25-3] [idea]

### Call 50

Command:
    python3 - <<'EOF'
    def rep(p,a,b):
        s=open(p).read(); assert s.count(a)==1,(p,s.count(a),a[:60]); open(p,'w').write(s.replace(a,b))
    rep('scripts/sdlc.py','''# None. Opened only by the retrospective's `retro()`, `retro_report()` and `retro_insights()`.
    ''','''# None. Opened only by `retro.py`'s `retro()`, `retro_report()`, `retro_insights()` and `tune()`.
    ''')
    rep('scripts/sdlc.py','''    """Record what /sdlc:idea, /sdlc:bug or /sdlc:triage wrote: one commit''','''    """Record what /sdlc:idea, /sdlc:bug, /sdlc:triage or `/sdlc:setup tune` wrote: one commit''')
    EOF
    sed -n '/^def cmd_inbox_commit/,/entry added/p' scripts/sdlc.py; sed -n 1060,1072p docs/REFERENCE.md
    uv run --quiet --group dev ruff check . ; uv run --quiet --group dev ruff format --check .
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 561 2>&1 | tail -60
Exit: 0
Output:
    7447 |     """`tune()` of the main checkout as JSON, a key or an `overall` row a line, which keeps it
    7448 |     short enough for most repos' to show whole in a session. Writes nothing. Exit 1, saying why, when the config won't parse: no
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    7449 |     value it gave could be trusted."""
    7450 |     home = sdlc.main_root(root)
         |

    E501 Line too long (117 > 100)
         --> scripts/sdlc.py:12171:101
          |
    12169 |     notes: list[str] | None = None,
    12170 | ) -> int:
    12171 |     """Record what /sdlc:idea, /sdlc:bug, /sdlc:triage or `/sdlc:setup tune` wrote: one commit of the register alone,
          |                                                                                                     ^^^^^^^^^^^^^^^^^
    12172 |     on the base branch in the main checkout, its subject `File <id>`, `Retire <id>` or `Update
    12173 |     <id>` for each entry added, removed or changed. A removed entry needs `--reason <id>=<word>`,
          |

    Found 3 errors.
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 51

Command:
    python3 - <<'EOF'
    def rep(p,a,b):
        s=open(p).read(); assert s.count(a)==1,(p,s.count(a),a[:60]); open(p,'w').write(s.replace(a,b))
    s=open('scripts/retro.py').read()
    i=s.index("is not pure, and it is never run on its own"); j=s.index("\n\n",i)
    s=s[:i]+'''is not pure, and it is never run on its own: `sdlc.py retro`, `retro-commit`, `tune` (each config
    key beside its figures, for `/sdlc:setup tune`), `hosts` and `harness` are its commands. The tests
    call this file's own names as `sdlc.retro.<name>`.'''+s[j:]
    open('scripts/retro.py','w').write(s)
    rep('scripts/retro.py','''    short enough for most repos' to show whole in a session. Writes nothing. Exit 1, saying why, when the config won't parse: no
        value it gave could be trusted."""''','''    short enough in most repos to show whole in a session. Writes nothing. Exit 1, saying why, when
        the config won't parse: no value it gave could be trusted."""''')
    rep('scripts/sdlc.py','''or `/sdlc:setup tune` wrote: one commit of the register alone,
        on the base branch''','''or `/sdlc:setup tune` wrote: one
        commit of the register alone, on the base branch''')
    EOF
    git diff scripts/retro.py | sed -n 1,25p; uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
    sed -n 12170,12176p scripts/sdlc.py
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 561 2>&1 | tail -60
Exit: 0
Output:
    ) -> int:
        """Record what /sdlc:idea, /sdlc:bug, /sdlc:triage or `/sdlc:setup tune` wrote: one
        commit of the register alone, on the base branch in the main checkout, its subject `File <id>`, `Retire <id>` or `Update
        <id>` for each entry added, removed or changed. A removed entry needs `--reason <id>=<word>`,
        one of its kind's RETIRE_REASONS: a bug's goes on an `Sdlc-Retired:` trailer, any other's on a
        `Reason <id>:` body line; an entry being built, or a nit an open change takes in
        (`_nit_claims()`), is never removed here. Each
    E501 Line too long (124 > 100)
         --> scripts/sdlc.py:12172:101
          |
    12170 | ) -> int:
    12171 |     """Record what /sdlc:idea, /sdlc:bug, /sdlc:triage or `/sdlc:setup tune` wrote: one
    12172 |     commit of the register alone, on the base branch in the main checkout, its subject `File <id>`, `Retire <id>` or `Update
          |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^
    12173 |     <id>` for each entry added, removed or changed. A removed entry needs `--reason <id>=<word>`,
    12174 |     one of its kind's RETIRE_REASONS: a bug's goes on an `Sdlc-Retired:` trailer, any other's on a
          |

    Found 1 error.
    [This command modified 2 files you've previously read: scripts/sdlc.py, scripts/retro.py. Call Read before editing.]

### Call 52

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'; s=open(p).read()
    a='''wrote: one
        commit of the register alone, on the base branch in the main checkout, its subject `File <id>`, `Retire <id>` or `Update
        <id>` for'''
    assert s.count(a)==1
    s=s.replace(a,'''wrote: one
        commit of the register alone, on the base branch in the main checkout, its subject `File
        <id>`, `Retire <id>` or `Update <id>` for''')
    open(p,'w').write(s)
    EOF
    uv run --quiet --group dev ruff format scripts; uv run --quiet --group dev ruff check . && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 561 2>&1 | tail -60
Exit: 1
Output:
    14 files left unchanged
    E501 Line too long (129 > 100)
         --> scripts/sdlc.py:12173:101
          |
    12171 |     """Record what /sdlc:idea, /sdlc:bug, /sdlc:triage or `/sdlc:setup tune` wrote: one
    12172 |     commit of the register alone, on the base branch in the main checkout, its subject `File
    12173 |     <id>`, `Retire <id>` or `Update <id>` for each entry added, removed or changed. A removed entry needs `--reason <id>=<word>`,
          |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    12174 |     one of its kind's RETIRE_REASONS: a bug's goes on an `Sdlc-Retired:` trailer, any other's on a
    12175 |     `Reason <id>:` body line; an entry being built, or a nit an open change takes in
          |

    Found 1 error.

### Call 53

Command:
    python3 - <<'EOF'
    import textwrap,re
    p='scripts/sdlc.py'; s=open(p).read()
    i=s.index('    """Record what /sdlc:idea, /sdlc:bug, /sdlc:triage or'); j=s.index("\n\n",i)
    body=" ".join(s[i:j].split())
    s=s[:i]+textwrap.fill(body,100,initial_indent="    ",subsequent_indent="    ",break_long_words=False,break_on_hyphens=False)+s[j:]
    open(p,'w').write(s)
    EOF
    sed -n 12169,12183p scripts/sdlc.py
    uv run --quiet --group dev ruff check . && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 561 2>&1 | tail -60
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 54

Command:
    python3 - <<'EOF'
    p='.sdlc/work/561-setup-tunes-settings-from-history/plan.md'; s=open(p).read()
    a='''- **`commands.build` and `commands.build_when`** carry the same rows, as the Design's row names
      both.
    '''
    assert s.count(a)==1
    s=s.replace(a,'''- **`commands.build` and `commands.build_when`** carry the same slow-gate row, as the Design's row
      names both; ship's own run of it, unmeasured, is under `commands.build` alone.
    - **The output is JSON with a key or an `overall` row a line**, and each indicator row a
      `[name, unit, value]` triple: indented, this repo's own ran to 62 KB, past what a session's shell
      shows whole. `tune.md` says to read the file the shell saves when it is still too long.
    ''')
    s=s.replace('''  `docs/CONTRIBUTING.md` (the side-file row), `AGENTS.md`
      (*Setup*,''','''  `docs/CONTRIBUTING.md` (the side-file row), `AGENTS.md`
      (*Setup*,''')
    open(p,'w').write(s)
    EOF
    rm -f /tmp/561-tune.json /tmp/561-before; git status --short; git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M README.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M evals/fixtures/product/change/.claude/settings.json
     M evals/fixtures/set-up/change/.claude/settings.json
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/setup/SKILL.md
     M tests/test_evals.py
     M tests/test_hand_gate.py
     M tests/test_readiness.py
     M tests/test_retro.py
     M tests/test_skills.py
    ?? .sdlc/work/561-setup-tunes-settings-from-history/
    ?? skills/setup/tune.md
    ?? tests/test_tune.py
    ccb47a13 File 2026-12-24-27, 2026-12-24-28, 2026-12-24-29, 2026-12-24-30

### Call 55

Command:
    uv run --group dev pytest -q tests/test_tune.py
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 75.41s (0:01:15)

### Call 56

Command:
    uv run --group dev pytest -q -n 4 --dist worksteal tests/test_skills.py tests/test_readiness.py tests/test_evals.py tests/test_feature_map.py tests/test_hand_gate.py tests/test_retro.py
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 17%]
    ........................................................................ [ 23%]
    ........................................................................ [ 29%]
    ........................................................................ [ 35%]
    ........................................................................ [ 41%]
    ........................................................................ [ 46%]
    ........................................................................ [ 52%]
    ........................................................................ [ 58%]
    ........................................................................ [ 64%]
    ........................................................................ [ 70%]
    ........................................................................ [ 76%]
    ........................................................................ [ 82%]
    ........................................................................ [ 88%]
    ........................................................................ [ 93%]
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    1226 passed in 95.14s (0:01:35)

### Call 57

Command:
    uv run --quiet --script scripts/sdlc.py accept 561 > /dev/null
Exit: 0
Output:
    (Bash completed with no output)

### Call 58

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 59

Command:
    git grep -n "sdlc:setup product\|setup-commit\|inbox-commit\|retro_insights()" -- README.md docs AGENTS.md scripts/sdlc.py scripts/retro.py > /dev/null
Exit: 0
Output:
    (Bash completed with no output)

### Call 60

Command:
    uv run --quiet --script scripts/sdlc.py tune | grep -A0 -E '"commands\.build(_when)?"' | cut -c1-900; git diff --stat; git status --short | grep -c .
Exit: 0
Output:
    {"key": "commands.build_when", "value": null, "default": null, "set": false, "guards_review": true, "figures": [{"figure": "slow gate at a landing, cores used against its share", "value": null, "n": 0, "unmeasured": "no factory change recor
     .claude/settings.json                              |   3 +-
     AGENTS.md                                          |  24 +-
     README.md                                          |   7 +-
     docs/CONTRIBUTING.md                               |   2 +-
     docs/FEATURES.md                                   |   3 +-
     docs/PROCESS.md                                    |   2 +-
     docs/REFERENCE.md                                  |  39 +++
     .../fixtures/product/change/.claude/settings.json  |   3 +-
     evals/fixtures/set-up/change/.claude/settings.json |   3 +-
     scripts/retro.py                                   | 319 ++++++++++++++++++++-
     scripts/sdlc.py                                    |  30 +-
     skills/setup/SKILL.md                              |  78 ++---
     tests/test_evals.py                                |  12 +
     tests/test_hand_gate.py                            |   4 +-
     tests/test_readiness.py                            |   2 +-
     tests/test_retro.py                                |   3 +-
     tests/test_skills.py                               |   9 +-
     17 files changed, 465 insertions(+), 78 deletions(-)
    20

### Call 61

Command:
    grep -n -B2 -A8 "carry the same slow-gate row" .sdlc/work/561-setup-tunes-settings-from-history/plan.md; grep -n '"commands.build' scripts/retro.py
Exit: 0
Output:
    67-  can touch it, and a 0 would read as a finding. So is a machine wait or a time saved that no
    68-  change recorded.
    69:- **`commands.build` and `commands.build_when`** carry the same slow-gate row, as the Design's row
    70-  names both; ship's own run of it, unmeasured, is under `commands.build` alone.
    71-- **The output is JSON with a key or an `overall` row a line**, and each indicator row a
    72-  `[name, unit, value]` triple: indented, this repo's own ran to 62 KB, past what a session's shell
    73-  shows whole. `tune.md` says to read the file the shell saves when it is still too long.
    74-
    75-## Tests
    76-
    77-| Requirement | Proved by |
    7167:    "commands.check", "commands.round_check", "commands.land_rest", "commands.build",
    7168:    "commands.build_when", "docs.review", "docs.policy", "docs.context", "docs.reviewed",
    7198:    ("commands.build", "ship's own run of build, seconds",
    7318:        "commands.build": [slow],
    7319:        "commands.build_when": [slow],

