# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b2b957d6-c803-49d7-88b9-fc71b389745b
Task: review

### Call 1

Command:
    cd .sdlc/work/631-tunes-point-to-each-other && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -100 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: c3178daaa2ff490aea5040d2ee9956f857b95079
    Changed: d1fba8229161db0be404b1d55f33544c85dd98ada17c59f94b5072a03fa503d8
    Build: c34e967aa7a2cf56
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 432.0s, ended 2026-12-27T09:41:05Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    d954173f The factory README says what a background session was measured to do
    99c32b10 File 2026-12-27-20
    bbe95352 Close 614-train-patches-faults-together
    54461f63 A train patches independent faults together, mends an unreadable arbiter reply, and a handback says when to land
    8efcfebd Close 625-tunes-are-pointed-to

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/631-tunes-point-to-each-other && git diff --stat $(git merge-base HEAD main)..HEAD | tail; git status --short | head; grep -n "core" plugins/factory/scripts/tuning.py | head -40; uv run --quiet --script plugins/factory/scripts/factory.py tune 2>&1 | head -60
Exit: 0
Output:
    {"key": "land.behind", "value": 20, "default": 20, "set": false, "guards_review": true, "figures": []},
    {"key": "land.probe", "value": null, "default": null, "set": false, "guards_review": true, "figures": []},
    {"key": "ui.serve", "value": "sh tests/fixtures/board/serve.sh {fixture} {port}", "default": null, "set": true, "guards_review": true, "figures": []},
    {"key": "ui.url", "value": "http://127.0.0.1:{port}", "default": "http://127.0.0.1:{port}", "set": false, "guards_review": false, "figures": []},
    {"key": "ui.pages", "value": ["/"], "default": ["/"], "set": false, "guards_review": true, "figures": []},
    {"key": "ui.paths", "value": ["scripts/board.html", "scripts/board.py", "tests/fixtures/board/"], "default": [], "set": true, "guards_review": true, "figures": []},
    {"key": "ui.shoot", "value": "uvx --from playwright playwright screenshot --wait-for-selector '.col' --viewport-size '{width}, {height}' {url} {out}", "default": null, "set": true, "guards_review": true, "figures": []},
    {"key": "ui.widths", "value": [[1280, 800], [390, 844]], "default": [[1280, 800], [390, 844]], "set": false, "guards_review": true, "figures": []},
    {"key": "ui.timeout", "value": 60, "default": 60, "set": false, "guards_review": false, "figures": []},
    {"key": "ui.fixture", "value": "tests/fixtures/board/changes", "default": null, "set": true, "guards_review": false, "figures": []},
    {"key": "autopilot.enabled", "value": true, "default": false, "set": true, "guards_review": true, "figures": []},
    {"key": "autopilot.parallel", "value": 3, "default": 3, "set": false, "guards_review": false, "figures": []},
    {"key": "autopilot.wait", "value": 30, "default": 30, "set": false, "guards_review": false, "figures": []},
    {"key": "autopilot.debt", "value": 40, "default": 40, "set": false, "guards_review": true, "figures": [{"figure": "autopilot's calls, by whether the person overturned", "value": null, "n": 0, "unmeasured": "autopilot made no call in the win
    {"key": "autopilot.risk", "value": 30, "default": 30, "set": false, "guards_review": true, "figures": []},
    {"key": "autopilot.guards", "value": ["AGENTS.md", ".sdlc/REVIEW.md", "defaults/", "templates/", ".claude-plugin/", ".claude/settings.json", "scripts/trackers/", "check.sh", ".github/workflows/", "tests/remote_gate.py", "scripts/closing.py"
    {"key": "autopilot.debt_weights.default", "value": 1, "default": 1, "set": false, "guards_review": true, "figures": []},
    {"key": "autopilot.debt_weights.look", "value": 2, "default": 2, "set": false, "guards_review": true, "figures": []},
    {"key": "autopilot.debt_weights.blocking", "value": 3, "default": 3, "set": false, "guards_review": true, "figures": []},
    {"key": "autopilot.debt_weights.spec", "value": 2, "default": 2, "set": false, "guards_review": true, "figures": []},

### Call 3

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py tune 2>&1 | python3 -c "
    import sys,json
    t=sys.stdin.read()
    i=t.find('\"core\"')
    print(t[i-5:i+1500]); print('...'); print(t[-600:])"; git diff plugins/factory/skills/tune/SKILL.md skills/retro/SKILL.md
Exit: 0
Output:
    -  value and the figure, and named in Step 7's end line for `/sdlc:setup tune` to propose a value
    -  behind its own question. It writes nothing here.
    +  value and the figure, and named in Step 7's end line for its tune to propose a value behind its
    +  own question: `/sdlc:setup tune` for a `.sdlc/config.toml` key, `/sdlc-factory:tune` for a
    +  `.sdlc/factory.toml` key. It writes nothing here.

     A finding that duplicates an open change (in `open`) or an existing seed is dropped, naming which.

    @@ -605,8 +610,10 @@ in your host list: run sdlc.py hosts in a terminal to see them and add or exclud
     `harness.state` is `unmeasured`, end with: `No Claude Code snapshot: run sdlc.py harness in a
     terminal (free), or sdlc.py harness --probe (one paid call) to record its built-ins too.` When
     the process pass found a setting the figures argue against, end with: `<n> setting(s) the figures
    -argue against: run /sdlc:setup tune to see their figures and propose values.`; with none, leave it
    -out. Then stop.
    +argue against: run <tunes> to see their figures and propose values.`, `<tunes>` naming
    +`/sdlc:setup tune` for a `.sdlc/config.toml` key, `/sdlc-factory:tune` for a `.sdlc/factory.toml`
    +key, or both, joined by `and`, by the files the findings' keys live in; with none, leave it out.
    +Then stop.

     ## Out of scope

### Call 4

Command:
    sed -n 90,100p plugins/factory/scripts/tuning.py; sed -n 140,175p plugins/factory/scripts/tuning.py; uv run --quiet --script plugins/factory/scripts/factory.py tune 2>&1 | python3 -c "
    import sys,json
    t=json.loads(sys.stdin.read())
    print([(c['key'],c['measured']) for c in t['core']])"; uv run --group dev pytest -q tests/test_factory_tune.py -k core 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
            figures = by.get(key, {}).get("figures")
            if not isinstance(figures, list):
                return None, f"sdlc.py tune names no {key} with its figures"
            measured = any(
                isinstance(f, dict) and f.get("value") is not None and not f.get("few")
                and "unmeasured" not in f
                for f in figures
            )  # fmt: skip
            core.append({"key": key, "figures": figures, "measured": measured})
        return core, None


    def _settings(cfg: dict, auto: dict) -> list[tuple[str, object, object]]:
        """Every key `factory.toml` takes, in order, with its value now and its default."""
        ap = factory.autopilot
        out: list[tuple[str, object, object]] = []
        for top, default in factory.DEFAULTS.items():
    [('commands.check', True), ('commands.round_check', True), ('commands.land_rest', True), ('review.sensitive', True)]
    .......                                                                  [100%]
    7 passed, 18 deselected in 3.63s

