# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6fe5fa09-5911-4f2b-983a-f2b93f7b4a30
Task: review

### Call 1

Command:
    ls -R .sdlc/work/345-surface-supervised-calls && git log --oneline -8 && git status --short
Exit: 0
Output:
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    b4d62d2a Close 344-rework-spend-by-cause
    dea56d19 A factory change's rework spend is split by what sent the build back
    df058679 Close 343-idle-and-rest-causes
    f456e88c A factory change's idle time and ready wait are split by named cause
    a84193ed Close 342-cost-by-plugin-version
    719810f9 The retrospective shows each tier's cost per change by plugin version
    9f20a037 Close 341-retro-intent-titles
    328b87d1 A retrospective's proposed intent titles are recorded and followed through
     M docs/REFERENCE.md
     M scripts/retro.py
     M tests/test_surface.py
    ?? .sdlc/work/345-surface-supervised-calls/

### Call 2

Command:
    cat .sdlc/work/345-surface-supervised-calls/intent.md .sdlc/work/345-surface-supervised-calls/spec.md .sdlc/work/345-surface-supervised-calls/decisions.md .sdlc/work/345-surface-supervised-calls/build/round-1.gate.md; ls .sdlc/work/345-surface-supervised-calls/checks.md
Exit: 1
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/345-surface-supervised-calls/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    ls: .sdlc/work/345-surface-supervised-calls/checks.md: No such file or directory

### Call 3

Command:
    git diff
Exit: 0
Output:
    +        assert f"`{why}`" in text, why
    +
    +
    +def test_an_idle_window_is_passed_over_in_the_retire_walk(tmp_path: Path) -> None:
    +    """345 R5: a window where no recorded caller of a command ran neither counts toward its run
    +    nor breaks it; a command whose recorded callers never ran is never named, its skill is."""
    +    root = _repo(tmp_path / "a")
    +    # Oldest first: `/sdlc:spec` ran twice, then didn't, then ran; `mark-spec` never called.
    +    _windows(root, (SKILLS, TOOLS), (SKILLS, TOOLS), (SHIP_RAN, TOOLS), (SKILLS, TOOLS))
    +    names, windows = _retire(root)
    +    assert "sdlc.py:mark-spec" in names and windows == 4
    +    root = _repo(tmp_path / "b")
    +    _windows(root, (SHIP_RAN, TOOLS), (SHIP_RAN, TOOLS), (SHIP_RAN, TOOLS))
    +    names, _ = _retire(root)
    +    assert "sdlc.py:mark-spec" not in names and "sdlc:spec" in names
    +
    +
     def test_retire_with_too_few_windows_names_nothing(tmp_path: Path) -> None:
         root = _repo(tmp_path)
         _close(root, "001-reopen-drafts", SKILLS, TOOLS)

### Call 4

Command:
    grep -n "retro" scripts/sdlc.py | head -40; grep -n "def cmd_retro\b\|add_argument.*--\(since\|insights\|report\|json\)\|def retro(\|def surface\|def _surface\|def cmd_retro" scripts/retro.py scripts/sdlc.py; ls .sdlc/reports 2>/dev/null; grep -n "_surface\b\|def _surface\|def _retire" -A8 tests/test_surface.py | head -30
Exit: 0
Output:
    101:def _surface(root: Path) -> dict:
    102-    """The surface as `retro()` computes it, without the rest of the retrospective."""
    103-    cfg = sdlc.load_config(root)[0]
    104-    since = sdlc.last_retrospective(root, cfg["git"]["base"])
    105-    changes = sdlc.closed_changes(root, since["sha"] if since else None, cfg["git"]["base"])
    106-    return sdlc.retro.surface(root, cfg, changes, since)
    107-
    108-
    109-def _item(surface: dict, kind: str, name: str) -> dict:
    --
    130:    names = {(i["kind"], i["name"]) for i in _surface(_repo(tmp_path))["items"]}
    131-    skills = {p.parent.name for p in (plugin / "skills").glob("*/SKILL.md")}
    132-    assert {("skill", f"sdlc:{s}") for s in skills} <= names and ("skill", "sdlc:made-up") in names
    133-    own = {("command", f"sdlc.py:{c}") for c in sdlc.retro.OWN_REPO_COMMANDS}
    134-    assert {("command", f"sdlc.py:{c}") for c in sdlc.COMMANDS} - own <= names
    135-    assert ("command", "sdlc.py:made-up") in names and ("key", "made.up") in names
    136-    keys = {f"{s}.{k}" for s, ks in sdlc.CONFIG_KEYS.items() for k in ks}
    137-    assert {n for k, n in names if k == "key"} == keys
    138-
    --

### Call 5

Command:
    sed -n 5495,5548p scripts/retro.py; sed -n 3645,3830p scripts/retro.py; cat .sdlc/config.toml; ls .sdlc/hosts.local 2>&1
Exit: 1
Output:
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
    # Per-test run times for the pruning pass: the suite run once, its JUnit report printed alone on
    # stdout. The report goes to a temp file, so the tree stays clean for `retro-commit`; pytest's own
    # output goes to /dev/null, and `;` lets a red suite still print its times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]
    ls: .sdlc/hosts.local: No such file or directory

### Call 6

Command:
    grep -n "_evidence(\|test_times\|def _evidence\|def retro(\|def retro_insights\|def retro_report" scripts/retro.py | head -40; sed -n 4147,4175p scripts/retro.py; grep -n "surface(" scripts/retro.py
Exit: 0
Output:
                problems.append(
                    f"{name}: no commit holds {work}/{name}/intent.md, so its size is unknown"
                )
            lines = sum((added or 0) + (deleted or 0) for _, added, deleted in rows)
            size = indicators.change_size(rows, kind)
            rec.update(
                files=len(rows) if base else None,
                lines=lines if base else None,
                added=size["added"] if base else None,
                deleted=size["deleted"] if base else None,
                by_kind=size["by_kind"] if base else None,
            )
        for rec in dropped:
            problems += rec.pop("problems")
            # What the dropped branch touched: its tip against where it left the base.
            fork = sdlc._git(home, "merge-base", f"{rec['drop_sha']}^1", f"{rec['drop_sha']}^2")
    3125:    shown = _surface(home, cfg, changes, since) if surface else None
    3649:def surface(home: Path, cfg: dict, changes: list[dict], since: dict | None) -> dict:
    5034:def _host_surface(hosts: list[dict]) -> dict:
    5187:        "surface": _host_surface(hosts),

### Call 7

Command:
    sed -n 280,352p scripts/retro.py; sed -n 3110,3130p scripts/retro.py; sed -n 5300,5330p scripts/retro.py
Exit: 0
Output:
        for key, block in sdlc.doc_units(text):
            if key == "#":
                continue
            first, _, rest = block.partition("\n")
            m = sdlc.HEADING_RE.match(first)
            if not m:  # a bullet's block, which belongs to the heading above it
                if out:
                    out[-1][3] += "\n" + block
                continue
            level, title = len(m.group(1)), first[m.end() :].strip()
            if level == 2:
                top = title
            out.append([None if level == 2 else top, level, title, rest])
        return [(a, b, c, d.strip()) for a, b, c, d in out]


    def insight_questions(home: Path, cfg: dict) -> tuple[list[dict], list[str]]:
        """The synthesis questions this retrospective asks (189 R2), each with its `title`, `pillar`
        and `question`, in the guide's pillar order, and what is wrong with the repo's doc. The guide's
        `##` per pillar comes first; then the repo's `[docs] insights`, block by block: a pillar's

### Call 8

Command:
    sed -n 1,20p scripts/sdlc.py; git -C "$(git rev-parse --git-common-dir)/.." log --oneline -1; git -C "$(git rev-parse --git-common-dir)/.." status --short | head
Exit: 0
Output:
    # /// script
    # requires-python = ">=3.11"
    # dependencies = ["python-frontmatter>=1.1", "PyYAML>=6.0"]
    # ///
    """sdlc — the mechanical half of the change process in the host repo's process doc.

    Every non-trivial change to a repo using this plugin gets a numbered folder under `.sdlc/work/`
    holding its artifacts: `intent.md` always, plus `spec.md` and `plan.md` when the change is Tier 2.
    That convention is only worth having if something checks it, because the failure mode is silent —
    an intent stuck at `stage: build` for three weeks, or a Tier 2 change that quietly never got a
    spec, looks exactly like a repo with nothing open.

    `.sdlc/work/` is committed. A change's folder lives on its own branch, in its own worktree
    (`.claude/worktrees/NNN-slug`), so a session there writes its artifacts where it works and the
    review reads them in the diff. Close lands the branch, mirrors the folder to the tracker, and
    removes it from `main` in a commit of its own: history is the copy. The folders this tool reads are
    the checkout's own `.sdlc/work/` and each change worktree's folder (`change_dirs`).

    So this tool answers the questions that are queries rather than decisions, and does the
    b4d62d2a Close 344-rework-spend-by-cause

### Call 9

Command:
    S=$(mktemp -d) && echo $S && cat > $S/surf.py <<'EOF'
    # /// script
    # requires-python = ">=3.11"
    # dependencies = ["python-frontmatter>=1.1", "PyYAML>=6.0"]
    # ///
    import importlib.util, sys
    from pathlib import Path
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("s", Path(sys.argv[1]) / "scripts" / "sdlc.py")
    m = importlib.util.module_from_spec(spec); sys.modules["s"] = m; spec.loader.exec_module(m)
    home = m.main_root(Path(sys.argv[2]))
    cfg = m.load_config(home)[0]
    since = m.last_retrospective(home, cfg["git"]["base"])
    changes = m.closed_changes(home, since["sha"] if since else None, cfg["git"]["base"])
    s = m.retro.surface(home, cfg, changes, since)
    print("since", since and since.get("date"), "changes", len(changes))
    want = ["sdlc.py:groups", "sdlc.py:lookup", "sdlc.py:mark-spec", "factory.py:write-spec", "sdlc-factory:spec", "sdlc:spec", "sdlc.py:findings", "sdlc.py:next"]
    for i in s["items"]:
        if i["name"] in want:
            print(i["kind"], i["name"], i["uses"], i["state"], i["why"] if "why" in i else None)
    print("share", s["share"])
    print("retire windows", s["retire"]["windows"])
    for r in s["retire"]["items"]:
        print("  retire", r if not isinstance(r, dict) else (r.get("kind"), r.get("name")))
    whys = {}
    for i in s["items"]:
        if i.get("why"): whys.setdefault(i["why"], []).append(i["name"])
    for k, v in whys.items():
        if k == "no skill that records its calls ran": print(k, v)
    EOF
Exit: 0
Output:
    <tmp>/tmp.kD3Cl5bIlg

### Call 10

Command:
    uv run --quiet --script <tmp>/tmp.kD3Cl5bIlg/surf.py "$PWD" "$PWD"
Exit: 0
Output:
    since 2026-12-11 changes 9
    skill sdlc:spec 0 unused None
    skill sdlc-factory:spec 0 unused None
    command sdlc.py:findings 0 unused None
    command sdlc.py:groups 0 unmeasured runs outside a change's sessions
    command sdlc.py:lookup 0 unused None
    command sdlc.py:mark-spec 0 unmeasured no skill that records its calls ran
    command sdlc.py:next 0 unused None
    command factory.py:write-spec 0 unmeasured no skill that records its calls ran
    share {'skills': 0.82, 'commands': 0.73, 'keys': 1.0, 'overall': 0.88}
    retire windows 7
      retire ('skill', 'sdlc:spec')
      retire ('skill', 'sdlc-factory:spec')
      retire ('command', 'sdlc.py:findings')
      retire ('command', 'sdlc.py:lookup')
      retire ('command', 'sdlc.py:next')
    no skill that records its calls ran ['sdlc.py:mark-spec', 'factory.py:write-spec']

### Call 11

Command:
    uv run --quiet --script <tmp>/tmp.kD3Cl5bIlg/surf.py "$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")" "$PWD"
Exit: 0
Output:
    since 2026-12-11 changes 9
    skill sdlc:spec 0 unused None
    skill sdlc-factory:spec 0 unused None
    command sdlc.py:findings 0 unused None
    command sdlc.py:groups 0 unused None
    command sdlc.py:lookup 0 unused None
    command sdlc.py:mark-spec 0 unused None
    command sdlc.py:next 0 unused None
    command factory.py:write-spec 0 unused None
    share {'skills': 0.82, 'commands': 0.67, 'keys': 1.0, 'overall': 0.85}
    retire windows 3
      retire ('skill', 'sdlc:spec')
      retire ('skill', 'sdlc-factory:spec')
      retire ('command', 'sdlc.py:findings')
      retire ('command', 'sdlc.py:groups')
      retire ('command', 'sdlc.py:lookup')
      retire ('command', 'sdlc.py:mark-spec')
      retire ('command', 'sdlc.py:next')
      retire ('command', 'factory.py:write-spec')

### Call 12

Command:
    uv run --group dev pytest tests/test_surface.py -q
Exit: 0
Output:
    ....................................                                     [100%]
    36 passed in 17.71s

