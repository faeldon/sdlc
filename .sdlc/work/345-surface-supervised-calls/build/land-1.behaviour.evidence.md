# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1b5dd5b0-6760-417c-bb70-00ad874f7e67
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/345-surface-supervised-calls/.sdlc/work/345-surface-supervised-calls && ls -R . && cat intent.md spec.md decisions.md
Exit: 0
Output:
    uv run --group dev pytest tests/test_surface.py -q     # R1–R9: every test passes, the new ones included
    ./check.sh                                             # R10: ruff, format, the full pytest run, plugin validate; exits 0
    ```

    A healthy run shows `test_surface.py` all passed. `check.sh` ends with no failures and `claude plugin validate --strict` reports the plugin valid.

    For the person, on this repo's real history: `uv run --quiet --script scripts/sdlc.py retro` (read-only JSON). Read `surface.retire.items`:
    - `sdlc.py:groups` and `factory.py:write-spec` are absent.
    - `sdlc.py:mark-spec` is absent unless `/sdlc:spec` ran, recorded, in each counted window.
    - `sdlc.py:lookup` is absent unless `/sdlc:spec` or a by-hand `/sdlc:intent` ran recorded in three measured windows.
    - `sdlc:spec`, `sdlc-factory:spec`, `sdlc.py:findings` and `sdlc.py:next` remain if still unused.

    In `surface.items`, each of the five carries its `state` and, when `unmeasured`, its `why`. `surface.share.commands` may rise, because idle commands leave the denominator. That is the intended change in what counts as unused, not in the for

    # Decisions

    - [x] D1 (builder round 1, default): Keep `sdlc.py:lookup` on the retire list while a by-hand `/sdlc:intent` runs recorded, as the spec's Design says. Going ahead unless told otherwise. → decided: the assumed default, confirmed when landing
      - OPTION: keep it, per the spec — the rule stays "a recorded caller ran"; but `/sdlc:intent` calls `lookup` only when `docs.project.fields` names fields, and this repo names none, so here the call could never have happened
      - OPTION: also count the caller as idle when its call depends on config that's off — `lookup` would leave the list here, but it needs a per-call-site condition, which the spec rejected as an alternative
      - WHY: R1–R7 settle the rule, and the Design names this exact outcome for `lookup` as the person's call

### Call 2

Command:
    cat build/round-2.gate.md reviews/round-1/behaviour.md reviews/round-2/behaviour.md findings.md decision.md; cat checks.md 2>/dev/null; ls build ../345-surface-supervised-calls/build reviews/land-1
Exit: 0
Output:
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    reviews/land-1:

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/345-surface-supervised-calls && git status --short && git log --oneline 770474179798e07a00427a28a1d8fe8d6414388a..HEAD && git diff --stat 770474179798e07a00427a28a1d8fe8d6414388a...HEAD && git diff 770474179798e07a00427a28a1d8fe8d6414388a...HEAD -- scripts docs tests AGENTS.md skills plugins
Exit: 0
Output:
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
    +    # Idle in the newest window: a window's why, never one that keeps it off the list for good.
    +    root = _repo(tmp_path / "c")
    +    _windows(root, (SKILLS, TOOLS), (SKILLS, TOOLS), (SKILLS, TOOLS), (SHIP_RAN, TOOLS))
    +    names, windows = _retire(root)
    +    assert "sdlc.py:mark-spec" in names and windows == 4
    +
    +
     def test_retire_with_too_few_windows_names_nothing(tmp_path: Path) -> None:
         root = _repo(tmp_path)
         _close(root, "001-reopen-drafts", SKILLS, TOOLS)

### Call 4

Command:
    grep -n "def surface\b\|def surface(\|def _surface\|retro\.surface\|\.surface(\|def _tracked\|_why\b\|_WHY = " scripts/retro.py scripts/sdlc.py | head -50; grep -n "def _surface" -A30 tests/test_surface.py; git log --oneline -12 770474179798e07a00427a28a1d8fe8d6414388a; grep -rn "WHY = " scripts/retro.py
Exit: 0
Output:
    131-    skills = {p.parent.name for p in (plugin / "skills").glob("*/SKILL.md")}
    77047417 Close 349-train-tests-in-process
    7589aa36 The train and landing tests run their steps in-process
    e5853e5d File 2026-12-13-2
    45a12c25 Close 348-round-gate-narrower
    41c3fca2 The round gate runs only the tests a change can reach
    b4d62d2a Close 344-rework-spend-by-cause
    dea56d19 A factory change's rework spend is split by what sent the build back
    df058679 Close 343-idle-and-rest-causes
    f456e88c A factory change's idle time and ready wait are split by named cause
    a84193ed Close 342-cost-by-plugin-version
    719810f9 The retrospective shows each tier's cost per change by plugin version
    9f20a037 Close 341-retro-intent-titles
    scripts/retro.py:3210:OUTSIDE_WHY = "runs outside a change's sessions"
    scripts/retro.py:3211:NO_CALLER_WHY = "no skill runs it"
    scripts/retro.py:3212:UNRECORDED_WHY = "no change recorded it"
    scripts/retro.py:3214:UNSEEN_READ_WHY = "read only where no record shows it"
    scripts/retro.py:3217:IDLE_CALLER_WHY = "no skill that records its calls ran"
    scripts/retro.py:4810:OWN_ONLY_WHY = "read only in the plugin's own repo"
    scripts/retro.py:4811:NO_LIST_WHY = "no host list"

### Call 5

Command:
    S=$(mktemp -d) && mkdir "$S/base" && git archive 770474179798e07a00427a28a1d8fe8d6414388a scripts skills plugins .claude-plugin templates defaults guide | tar -x -C "$S/base" && { sed -n '/^# \/\/\/ script/,/^# \/\/\/$/p' scripts/sdlc.py; cat <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    code, home = Path(sys.argv[1]), Path(sys.argv[2])
    spec = importlib.util.spec_from_file_location("sdlc", code / "scripts" / "sdlc.py")
    sdlc = importlib.util.module_from_spec(spec)
    sys.modules["sdlc"] = sdlc
    spec.loader.exec_module(sdlc)
    cfg = sdlc.load_config(home)[0]
    base = cfg["git"]["base"] or "main"
    since = sdlc.last_retrospective(home, base)
    changes = sdlc.closed_changes(home, since["sha"] if since else None, base)
    s = sdlc.retro.surface(home, cfg, changes, since)
    want = ["groups", "lookup", "mark-spec", "write-spec", "spec", "findings", "next"]
    print("changes", len(changes))
    for i in s["items"]:
        if i["kind"] != "key" and i["name"].split(":")[-1] in want:
            print(i["kind"], i["name"], i["state"], i.get("why"), i["uses"])
    print("share", {k: v for k, v in s["share"].items()})
    print("retire", s["retire"])
    EOF
    } > "$S/surf.py" && echo "$S"
Exit: 0
Output:
    <tmp>/tmp.7bQCSKdXxP

### Call 6

Command:
    uv run --quiet --script <tmp>/tmp.7bQCSKdXxP/surf.py "$PWD" "$PWD"
Exit: 0
Output:
    changes 11
    skill sdlc:spec unused None 0
    skill sdlc-factory:spec unused None 0
    command sdlc.py:findings unused None 0
    command sdlc.py:groups unmeasured runs outside a change's sessions 0
    command sdlc.py:lookup unused None 0
    command sdlc.py:mark-spec unmeasured no skill that records its calls ran 0
    command sdlc.py:next unused None 0
    command factory.py:write-spec unmeasured no skill that records its calls ran 0
    share {'skills': 0.82, 'commands': 0.73, 'keys': 1.0, 'overall': 0.88}
    retire {'after': 3, 'windows': 7, 'items': [{'kind': 'skill', 'name': 'sdlc:spec', 'plugin': 'sdlc', 'windows': 3}, {'kind': 'skill', 'name': 'sdlc-factory:spec', 'plugin': 'sdlc-factory', 'windows': 3}, {'kind': 'command', 'name': 'sdlc.py

### Call 7

Command:
    uv run --quiet --script <tmp>/tmp.7bQCSKdXxP/surf.py <tmp>/tmp.7bQCSKdXxP/base "$PWD"
Exit: 0
Output:
    changes 11
    skill sdlc:spec unused None 0
    skill sdlc-factory:spec unused None 0
    command sdlc.py:findings unused None 0
    command sdlc.py:groups unused None 0
    command sdlc.py:lookup unused None 0
    command sdlc.py:mark-spec unused None 0
    command sdlc.py:next unused None 0
    command factory.py:write-spec unused None 0
    share {'skills': 0.82, 'commands': 0.67, 'keys': 1.0, 'overall': 0.85}
    retire {'after': 3, 'windows': 3, 'items': [{'kind': 'skill', 'name': 'sdlc:spec', 'plugin': 'sdlc', 'windows': 3}, {'kind': 'skill', 'name': 'sdlc-factory:spec', 'plugin': 'sdlc-factory', 'windows': 3}, {'kind': 'command', 'name': 'sdlc.py

### Call 8

Command:
    uv run --group dev pytest tests/test_surface.py -q
Exit: 0
Output:
    ....................................                                     [100%]
    36 passed in 15.36s

