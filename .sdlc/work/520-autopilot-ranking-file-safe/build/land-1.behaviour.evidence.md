# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7599a2a0-5517-45dc-bcf9-c27dbc1cf605
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe; ls .sdlc/work/520-autopilot-ranking-file-safe .sdlc/work/520-autopilot-ranking-file-safe/build .sdlc/work/520-autopilot-ranking-file-safe/reviews/*; git diff --stat 908441f34c5c098f3a8065d0cfe7d332dd9ab8df...HEAD; echo cpus=$SDLC_CPUS
Exit: 0
Output:
     .../runs/costs.jsonl                               |   7 +
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  67 ++
     .../runs/machine-waits.jsonl                       |  34 +
     .../520-autopilot-ranking-file-safe/runs/owed.md   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../520-autopilot-ranking-file-safe/runs/step.md   |   6 +
     AGENTS.md                                          |   3 +-
     plugins/factory/README.md                          |  35 +-
     plugins/factory/scripts/autopilot.py               |  47 +-
     plugins/factory/skills/autopilot/SKILL.md          |  13 +-
     tests/test_autopilot.py                            |  93 +-
     36 files changed, 2071 insertions(+), 41 deletions(-)
    cpus=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe/.sdlc/work/520-autopilot-ranking-file-safe; cat intent.md plan.md decisions.md decision.md reviews/round-1/behaviour.md build/land-1.gate.md; ls checks.md
Exit: 1
Output:
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (6)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    ls: checks.md: No such file or directory

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe; git diff 908441f34c5c098f3a8065d0cfe7d332dd9ab8df...HEAD -- AGENTS.md plugins tests
Exit: 0
Output:
    +    for said in ("Bounds:", "- seeds: ", "- dollar cap: ", "Budgets ", "- review debt limit ",
    +                 "- change risk limit ", "- guards: ", ap.own_line(root)):  # fmt: skip
    +        at = next(n for n, ln in enumerate(shown) if ln.startswith(said))
    +        assert at < min(40, head), (said, at, head)
    +    assert shown[head + 20].startswith(f"20. {ids[19]} "), shown[head + 20]
    +    assert shown[head + 21] == "- … 10 more in .sdlc/reports/autopilot-ranking.md"
    +    assert len(shown) <= 40, "the whole text fits the dialog"
    +    assert out["ranking"]["hash"] == hashlib.sha256(path.read_bytes()).hexdigest()
    +    assert [r["seed"] for r in out["ranking"]["lines"]] == ids
    +    assert RANK_CLAUSE in out["question"]
    +    code, begun = _run(capsys, ap.cmd_autopilot, root, "begin", ids, None, 20.0, 6.0, None,
    +                       "Keep drafts", out["ranking"]["hash"])  # fmt: skip
    +    assert code == 0 and [r["seed"] for r in begun["ranking"]] == ids, begun
    +    _ranking(root, "\n".join(lines[:20]) + "\n")
    +    assert "- … " not in previewed(ids[:20])["shown"], "20 seeds are shown whole"
    +
    +
     def test_the_preview_asks_nothing_without_a_needed_ranking(
         tmp_path, capsys, fake_sdlc, no_env
     ) -> None:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe/.sdlc/work/520-autopilot-ranking-file-safe; sed -n '/^## Approach/,$p' intent.md; cat decisions.md; cat reviews/round-1/behaviour.md; head -5 build/land-1.gate.md
Exit: 0
Output:
    - The question asked for the ranking's order and offered `change the ranking`.
    - `--begin` took the preview's ranking hash, fixed all 30 seeds and removed the ranking file.

    **Line count and wrapping.** The 40-line limit holds by line count. The `seeds:`, budget and guard lines are long and would wrap in a narrow dialog. They still sit above the ranking, so this changes nothing in the verdict.

    **Checks.** The change folder has no `checks.md`, so there was nothing to read or predict.

    **Suite.** The gate record `build/round-1.gate.md` is green (`./check.sh --round`, exit 0), and I did not run the gate again. My first run of the targeted autopilot tests exited 75 because the machine's slots stayed short. The retry passed

    ## Evidence

    ```
    $ sh <tmp>/tmp.glTn4fSWZt/e2e.sh
    $ cd <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe && uv run --group dev pytest -q tests/test_autopilot.py -k "preview or ranking or long_ranking"
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe; grep -n "def _reports" -A18 plugins/factory/scripts/factory.py; grep -n "def _change\b\|def _ranking\|def fake_sdlc\|def no_env" -A20 tests/test_autopilot.py | head -60; cat .sdlc/work/520-autopilot-ranking-file-safe/build/round-1.behaviour.evidence.md | head -60
Exit: 0
Output:
    Exit: 0
    Output:
        - Bounds before the ranking, capped: `test_the_preview_shows_the_ranking`,
          `test_a_long_ranking_never_hides_the_bounds`, which also pins that the hash, the `lines`, the
          question and what `--begin` fixes hold all 30.

        ## Rollback

        `git revert` undoes it all. A `.sdlc/reports/.gitignore` a preview left in a host is ignored by
        itself and is the one any factory step writes; it can stay.
        builder.sessions
        costs.jsonl
        machine-use.jsonl
        machine-waits.jsonl
        owed.md
        reviewer-behaviour.sessions
        reviewer-code.sessions
        reviewer-docs.sessions
        reviewer-security.sessions
        reviewer-test.sessions

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe; grep -n "^def _change\|^from\|^import\|^ENABLED\|^DOCS\|^ITEMS\|_change,\|_repo" tests/test_autopilot.py | head -20; grep -n -A12 "^ENABLED\|^DOCS = " tests/test_autopilot.py; grep -n "add_argument(\"--\(preview\|begin\|seeds\|goal\|budget\|hours\|ranking\)\"" plugins/factory/scripts/factory.py; grep -n "def sdlc_path" -A25 plugins/factory/scripts/factory.py; grep -n -A20 "^## Ready\|^## Ideas\|^### " .sdlc/work/inbox.md | head -40; grep -n -B3 -A15 "M9\|\"goals\"\|Objectives" tests/test_autopilot.py | head -50
Exit: 0
Output:
    839-    assert _tree_state(root) == {**before, ignore.as_posix(): b"*\n"}
    840-
    841-
    842-def test_the_ranking_file_is_ignored_before_it_is_written(
    843-    tmp_path, capsys, fake_sdlc, no_env
    844-) -> None:
    845-    """520: where no factory step has run, the preview leaves the ignored folder, so the ranking
    846-    the skill writes next never shows in the main checkout's `git status`."""
    847-    root = _change(tmp_path)
    --
    2943-    code, data, said = factory._sdlc(["status", "--json"], root)
    2944-    assert code == 0, said
    2945-    # 341 R2: the open proposed intents apart, under `intents`, never among the goals.
    2946:    assert data["direction"] == {"goals": [], "milestones": [], "intents": [], "problems": []}
    2947-    (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION, encoding="utf-8")
    2948-    _git(root, "add", "-A")
    2949-    _git(root, "commit", "-qm", "direction")
    2950-    code, data, said = factory._sdlc(["status", "--json"], root)
    2951-    assert code == 0, said
    2952-    direction = data["direction"]

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe; cat .sdlc/work/inbox.md | head -40; grep -n -A30 "^def cmd_autopilot" plugins/factory/scripts/autopilot.py | head -60; grep -n "def propose_goal\|def autopilot_config" -A30 plugins/factory/scripts/autopilot.py | head -70
Exit: 0
Output:
    652-        goal, _ = resolve_goal(item["id"], direction, items)
    653-        if goal and (n := len(candidates(items, bounds, None, goal))):
    654-            ranked.append({**goal, "count": n})
    655-    themes: dict[str, list[int]] = {}
    656-    for at, item in enumerate(found):
    657-        if item.get("theme"):
    658-            themes.setdefault(item["theme"], []).append(at)
    659-    for theme in sorted(themes, key=lambda t: (-len(themes[t]), themes[t][0])):
    660-        goal, _ = resolve_goal(THEME_GOAL + theme, direction, items)
    661-        ranked.append({**goal, "count": len(themes[theme])})
    662-    pick = next((g for g in ranked if g["arg"].startswith("M")), None)
    663-    pick = pick or next((g for g in ranked if g["source"] == "register"), None)
    664-    if pick is None:
    665-        return None, []
    666-    return {k: v for k, v in pick.items() if k != "count"}, alternatives(ranked, pick["arg"])
    667-
    668-
    669-GOAL_NEEDED = "the bounds need a goal (--goal), the one --preview named"
    670-
    671-

### Call 8

Command:
    S=$(mktemp -d); echo $S; cat > $S/e2e.sh <<'EOF'
    set -e
    F=<path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe/plugins/factory/scripts/factory.py
    R=$(mktemp -d)
    cd "$R"
    git init -q -b main .
    git config user.email t@example.com
    git config user.name t
    mkdir -p .sdlc/work
    printf '[commands]\ncheck = "true"\n' > .sdlc/config.toml
    printf '[autopilot]\nenabled = true\ndebt = 12\n' > .sdlc/factory.toml
    {
      printf '# Ideas\n\nSeeds, not a backlog.\n'
      for n in $(seq 30); do
        printf '\n## [2026-11-22-%s] [idea] Reopen drafts number %s\n\nDrafts should reopen.\nTheme: drafts\nRaised 2026-11-22.\n' $n $n
      done
    } > .sdlc/work/inbox.md
    git add -A
    git commit -qm init
    IDS=$(seq -f '2026-11-22-%g' 30 | tr '\n' ' ')
    af() { uv run --quiet --script "$F" autopilot "$@"; }
    echo "== preview 1"
    af --preview --goal theme:drafts --seeds $IDS > ../p1.$$.json || echo "exit $?"
    python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d.get("question"), d["ranking"]["needed"], d["ranking"]["path"], d.get("refusals"))' ../p1.$$.json
    echo "status: [$(git status --porcelain --untracked-files=all)]"
    ls -A .sdlc/reports; cat .sdlc/reports/.gitignore
    n=0; for i in $IDS; do n=$((n+1)); echo "$n. $i — normal — named — why $n"; done > .sdlc/reports/autopilot-ranking.md
    echo "status after write: [$(git status --porcelain --untracked-files=all)]"
    echo "== preview 2"
    af --preview --goal theme:drafts --seeds $IDS > ../p2.$$.json || echo "exit $?"
    python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d["question"]); print(d["ranking"]["hash"], len(d["ranking"]["lines"]), d["ranking"]["problems"]); [print(n,l) for n,l in enumerate(d["shown"].splitlines(),1)]; open(sys.argv[2],"w").write(d["ranking"]["hash"])' ../p2.$$.json ../h.$$
    echo "== begin"
    af --begin --goal theme:drafts --seeds $IDS --ranking $(cat ../h.$$) > ../b.$$.json || echo "exit $?"
    python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d.get("refusals"), len(d.get("ranking") or []))' ../b.$$.json
    ls -A .sdlc/reports
    echo "status end: [$(git status --porcelain --untracked-files=all)]"
    rm -f ../p1.$$.json ../p2.$$.json ../h.$$ ../b.$$.json
    EOF
    echo ok
Exit: 0
Output:
    <tmp>/tmp.1rVDt9GVwj
    ok

### Call 9

Command:
    sh <tmp>/tmp.1rVDt9GVwj/e2e.sh
Exit: 0
Output:
    21 9. 2026-11-22-9 normal, named by you: why 9
    22 10. 2026-11-22-10 normal, named by you: why 10
    23 11. 2026-11-22-11 normal, named by you: why 11
    24 12. 2026-11-22-12 normal, named by you: why 12
    25 13. 2026-11-22-13 normal, named by you: why 13
    26 14. 2026-11-22-14 normal, named by you: why 14
    27 15. 2026-11-22-15 normal, named by you: why 15
    28 16. 2026-11-22-16 normal, named by you: why 16
    29 17. 2026-11-22-17 normal, named by you: why 17
    30 18. 2026-11-22-18 normal, named by you: why 18
    31 19. 2026-11-22-19 normal, named by you: why 19
    32 20. 2026-11-22-20 normal, named by you: why 20
    33 - … 10 more in .sdlc/reports/autopilot-ranking.md
    34 Every call autopilot makes is recorded as autopilot's (by=autopilot, → decided by autopilot:), never as yours, in each change's runs/autopilot.md and the run's escalations.md, with a summary at the end.
    == begin
    exit 1
    ['the bounds need a dollar cap (--usd)', 'the bounds need hours (--hours)'] 0
    .gitignore
    autopilot-ranking.md
    status end: []

### Call 10

Command:
    cd <tmp>/tmp.1rVDt9GVwj && sed 's/autopilot "\$@"; }/autopilot "$@" --usd 20 --hours 6; }/' e2e.sh > e2e2.sh && grep -c -- '--usd 20' e2e2.sh
Exit: 0
Output:
    1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe

### Call 11

Command:
    sh <tmp>/tmp.1rVDt9GVwj/e2e2.sh
Exit: 0
Output:
    19 7. 2026-11-22-7 normal, named by you: why 7
    20 8. 2026-11-22-8 normal, named by you: why 8
    21 9. 2026-11-22-9 normal, named by you: why 9
    22 10. 2026-11-22-10 normal, named by you: why 10
    23 11. 2026-11-22-11 normal, named by you: why 11
    24 12. 2026-11-22-12 normal, named by you: why 12
    25 13. 2026-11-22-13 normal, named by you: why 13
    26 14. 2026-11-22-14 normal, named by you: why 14
    27 15. 2026-11-22-15 normal, named by you: why 15
    28 16. 2026-11-22-16 normal, named by you: why 16
    29 17. 2026-11-22-17 normal, named by you: why 17
    30 18. 2026-11-22-18 normal, named by you: why 18
    31 19. 2026-11-22-19 normal, named by you: why 19
    32 20. 2026-11-22-20 normal, named by you: why 20
    33 - … 10 more in .sdlc/reports/autopilot-ranking.md
    34 Every call autopilot makes is recorded as autopilot's (by=autopilot, → decided by autopilot:), never as yours, in each change's runs/autopilot.md and the run's escalations.md, with a summary at the end.
    == begin
    None 30
    .gitignore
    status end: []

### Call 12

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "preview or ranking or long_ranking"
Exit: 0
Output:
    .........................................                                [100%]
    41 passed, 141 deselected in 37.01s

