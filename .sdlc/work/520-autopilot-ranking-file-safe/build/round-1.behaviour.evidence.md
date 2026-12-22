# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2e997d37-29c4-4dab-a429-5c1540d3cd8e
Task: review

### Call 1

Command:
    ls .sdlc/work/520-autopilot-ranking-file-safe .sdlc/work/520-autopilot-ranking-file-safe/build .sdlc/work/520-autopilot-ranking-file-safe/reviews; git log --oneline -5; git status --short; echo $SDLC_CPUS
Exit: 0
Output:
    plan.md
    runs

    .sdlc/work/520-autopilot-ranking-file-safe/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    59484b03 File 2026-12-22-7
    353608c3 Close 518-ready-wait-has-a-cause
    e9b09bf6 A ready change's wait before its landing starts gets a timed cause of its own
    9ecec81d Close 516-cards-say-whats-happening
    fab31461 The board's cards say what is really happening: a patch round in progress, and a deploy handed to the person
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/skills/autopilot/SKILL.md
     M tests/test_autopilot.py
    ?? .sdlc/work/520-autopilot-ranking-file-safe/
    1

### Call 2

Command:
    W=.sdlc/work/520-autopilot-ranking-file-safe; cat $W/intent.md $W/decisions.md $W/build/round-1.gate.md $W/build/round-1.md $W/plan.md; ls $W/runs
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
    session-start.jsonl
    step.md

### Call 3

Command:
    git diff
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
    grep -n -A16 "^def _reports" plugins/factory/scripts/factory.py; sed -n 2040,2215p plugins/factory/scripts/autopilot.py; grep -n -B3 -A30 "^def _change\b\|^ENABLED\|^def _on_main\|^def fake_sdlc\|^ITEMS\|^DOCS\|^RANKING_TEXT" tests/test_autopilot.py | head -150; grep -n "autopilot" plugins/factory/scripts/factory.py | grep add_argument
Exit: 0
Output:
    660-    return path
    661-
    662-
    663-@pytest.mark.parametrize(
    664-    "shape",
    665-    [
    666-        "as written",
    667-        "double dashes",
    668-        "backticks",
    669-        "parenthesis",
    670-        "any case",
    671-        "extra spaces",
    672-        "with a fence",
    673-    ],
    674-)
    675-def test_the_ranking_reads_in_several_shapes(tmp_path, shape) -> None:
    676-    """513 R5: each shape reads as the same lines, skipping headings, prose and fenced blocks;
    677-    a missing file, or one holding no ranking line, is no ranking."""
    678-    found = [{"id": "2026-11-21-1"}, {"id": "2026-11-21-3"}]
    679-    text = {

### Call 5

Command:
    head -40 .sdlc/work/inbox.md; cat .sdlc/config.toml | head -40; grep -n "add_argument" plugins/factory/scripts/factory.py | grep -iE "goal|seeds|ranking|preview|--begin|hours|usd"
Exit: 0
Output:
    # user does), docs/REFERENCE.md (every key and default) and docs/CONTRIBUTING.md (how it's built).
    context = ["AGENTS.md", "README.md", "docs/REFERENCE.md", "docs/CONTRIBUTING.md"]

    [archive]
    # Numbered by GitHub issues on faeldon/sdlc, and archived to them.
    target = "github"

    [git]
    # Nothing public names the agent (AGENTS.md): .claude/settings.json hides the harness's lines.
    attribution = false

    [review]
    # Changes here get the deep review. The manifests decide what installs. The shared settings hold
    # the permissions and attribution. The trackers touch a host's GitHub. check.sh and the workflows
    # are the gates themselves, local and CI. Close, the push, the main lock and the factory's landing
    # are where a mistake costs a host's work or history.
    sensitive = [
      ".claude-plugin/",
      ".claude/settings.json",
      "scripts/trackers/",

### Call 6

Command:
    grep -n -B2 -A14 'add_parser("autopilot"' plugins/factory/scripts/factory.py; grep -n -A14 "def resolve_goal\|def preview_ranking" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    486-    if ranking["problems"]:
    487-        return [f"the ranking in {path}: {p}" for p in ranking["problems"]]
    488-    if ranking["needed"] and not ranking["lines"]:
    489-        return [f"a ranking is needed: {', '.join(unranked(found))} nobody ranked in the "
    --
    613:def resolve_goal(
    614-    arg: str | None, direction: dict, items: list[dict]
    615-) -> tuple[dict | None, str | None]:
    616-    """Goal `arg` read by its form (R2): `G<n>` or `M<n>` an open item of the direction doc
    617-    (`direction`), `theme:<name>` a register theme, any other text the person's own; with its
    618-    `source`, `arg`, `title`, `serves` and `scope`. (None, None) for no goal, (None, why) for an
    619-    id the doc doesn't hold open."""
    620-    arg = (arg or "").strip()
    621-    if not arg:
    622-        return None, None
    623-    if GOAL_ID_RE.match(arg):
    624-        found = next((i for i in [*direction["goals"], *direction["milestones"]]
    625-                      if i["id"] == arg), None)  # fmt: skip
    626-        if found is None:
    627-            return None, f"{arg} {NOT_OPEN}"

### Call 7

Command:
    grep -n '"autopilot"\|"--preview"\|"--begin"\|"--seeds"\|"--ranking"' plugins/factory/scripts/factory.py
Exit: 0
Output:
    7109:    arg("--by", choices=("autopilot",), help="autopilot's run, under its lock: no other value"),
    7173:    robot = [d["id"] for d in move_answers(read_ledger(folder), "autopilot")]
    7216:    robot = [d["id"] for d in amend_answers(read_ledger(folder), "autopilot")]
    7261:    robot = [d["id"] for d in rewrite_answers(read_ledger(folder), "autopilot")]
    8116:                 "revise": "words", "recheck": "", "autopilot": "policy", "seed": "",
    8119:                  "upgraded": "decision answer round rel", "autopilot": "policy"},
    8132:                    "undone": "", "irreversible": "base touched", "autopilot": "policy",
    8152:        "autopilot": {"wave": "brief", "intent": "brief seed template"},
    8171:    "wave": ("autopilot",), "intent": ("autopilot",),
    10554:    return prompt_part(task, "autopilot", policy=policy)
    10560:        return prompt_part("autopilot", "wave", brief=brief)
    10561:    return prompt_part("autopilot", "intent", brief=brief, seed=seed, template=template)
    10592:    run = main / run_records.REPORTS / "autopilot" / state["id"]
    10637:                    {"purpose": "autopilot", "task": task}, effort=effort)  # fmt: skip
    13528:    "autopilot",
    13531:        arg("--preview", dest="mode", action="store_const", const="preview"),
    13532:        arg("--begin", dest="mode", action="store_const", const="begin"),
    13538:    arg("--seeds", nargs="+", metavar="ID", help="only these seeds"),
    13544:    arg("--ranking", metavar="SHA", help="--begin: the hash of the ranking --preview showed"),
    13595:    arg("--begin", nargs="+", metavar="NNN", help="start one over these changes"),

### Call 8

Command:
    S=$(mktemp -d); echo "$S"; cat > "$S/mk.sh" <<'EOF'
    set -e
    R="$1"; mkdir -p "$R/.sdlc/work"; cd "$R"
    git init -q -b main; git config user.email t@example.com; git config user.name t
    : > .sdlc/config.toml
    printf '[autopilot]\nenabled = true\ndebt = 12\n\n[land]\nauto = true\n' > .sdlc/factory.toml
    { printf '# Ideas\n\nSeeds.\n'; for n in $(seq 30); do printf '\n## [2026-11-22-%s] [idea] Keep drafts number %s\n\nKeep draft %s after a reload.\nTheme: drafts\nRaised 2026-11-22.\n' $n $n $n; done; } > .sdlc/work/inbox.md
    git add -A; git commit -qm init
    EOF
    sh "$S/mk.sh" "$S/repo" && ls -A "$S/repo/.sdlc"
Exit: 0
Output:
    <tmp>/tmp.glTn4fSWZt
    config.toml
    factory.toml
    work

### Call 9

Command:
    S=<tmp>/tmp.glTn4fSWZt; W=<path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe; cd "$S/repo" && uv run --quiet --script $W/plugins/factory/scripts/factory.py autopilot --preview --goal 'Keep drafts' --seeds $(for n in $(seq 30); do echo 2026-11-22-$n; done); echo "--- status"; git status --porcelain --untracked-files=all; ls -A .sdlc/reports
Exit: 0
Output:
          "group": "decide"
        }
      ],
      "ranking": {
        "path": ".sdlc/reports/autopilot-ranking.md",
        "needed": true,
        "hash": null,
        "lines": [],
        "problems": []
      },
      "question": null,
      "shown": "Goal:\n- Keep drafts \"Keep drafts\", stated in the bounds: 30 candidates within the bounds\n- or theme:drafts \"the drafts theme\" (register, 30 candidates)\n- another goal is a new --preview with --goal <it>, and this question
      "warnings": [
        "a ranking is needed: 2026-11-22-1, 2026-11-22-2, 2026-11-22-3, 2026-11-22-4, 2026-11-22-5, 2026-11-22-6, 2026-11-22-7, 2026-11-22-8, 2026-11-22-9, 2026-11-22-10, 2026-11-22-11, 2026-11-22-12, 2026-11-22-13, 2026-11-22-14, 2026-11-22-15
      ],
      "land_auto": true
    }
    --- status
    .gitignore
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe

### Call 10

Command:
    S=<tmp>/tmp.glTn4fSWZt; for n in $(seq 30); do echo "$n. 2026-11-22-$n — normal — named — why $n"; done > "$S/repo/.sdlc/reports/autopilot-ranking.md"; cat > "$S/show.py" <<'EOF'
    import json, sys
    d = json.load(sys.stdin)
    for n, line in enumerate(d["shown"].splitlines(), 1):
        print(n, line[:110])
    print("question:", d["question"])
    print("hash:", d["ranking"]["hash"], "lines:", len(d["ranking"]["lines"]), "warnings:", d["warnings"])
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 11

Command:
    S=<tmp>/tmp.glTn4fSWZt; W=<path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe; cd "$S/repo" && git status --porcelain --untracked-files=all && uv run --quiet --script $W/plugins/factory/scripts/factory.py autopilot --preview --goal 'Keep drafts' --usd 20 --hours 6 --seeds $(for n in $(seq 30); do echo 2026-11-22-$n; done) | python3 -I "$S/show.py"; shasum -a 256 .sdlc/reports/autopilot-ranking.md
Exit: 0
Output:
    20 7. 2026-11-22-7 normal, named by you: why 7
    21 8. 2026-11-22-8 normal, named by you: why 8
    22 9. 2026-11-22-9 normal, named by you: why 9
    23 10. 2026-11-22-10 normal, named by you: why 10
    24 11. 2026-11-22-11 normal, named by you: why 11
    25 12. 2026-11-22-12 normal, named by you: why 12
    26 13. 2026-11-22-13 normal, named by you: why 13
    27 14. 2026-11-22-14 normal, named by you: why 14
    28 15. 2026-11-22-15 normal, named by you: why 15
    29 16. 2026-11-22-16 normal, named by you: why 16
    30 17. 2026-11-22-17 normal, named by you: why 17
    31 18. 2026-11-22-18 normal, named by you: why 18
    32 19. 2026-11-22-19 normal, named by you: why 19
    33 20. 2026-11-22-20 normal, named by you: why 20
    34 - … 10 more in .sdlc/reports/autopilot-ranking.md
    35 Every call autopilot makes is recorded as autopilot's (by=autopilot, → decided by autopilot:), never as yours,
    question: Run autopilot toward Keep drafts "Keep drafts" (stated) until $20.0 or 6.0 hours are spent, review debt reaches 12 or change risk 30, or you turn it off: it plans seeds from the register toward that goal within these bounds, in th
    hash: 030217be7fe21de74aaf2163865b8ab54742df1a68536ab7c12805b15174bce4 lines: 30 warnings: []
    030217be7fe21de74aaf2163865b8ab54742df1a68536ab7c12805b15174bce4  .sdlc/reports/autopilot-ranking.md
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe

### Call 12

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "preview or ranking or long_ranking"
Exit: 75
Output:
    520-autopilot-ranking-file-safe: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 13

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "preview or ranking or long_ranking"
Exit: 0
Output:
    .........................................                                [100%]
    41 passed, 141 deselected in 2.80s

### Call 14

Command:
    S=<tmp>/tmp.glTn4fSWZt; W=<path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe; cd "$S/repo" && uv run --quiet --script $W/plugins/factory/scripts/factory.py autopilot --begin --goal 'Keep drafts' --usd 20 --hours 6 --ranking 030217be7fe21de74aaf2163865b8ab54742df1a68536ab7c12805b15174bce4 --seeds $(for n in $(seq 30); do echo 2026-11-22-$n; done) | python3 -I -c 'import json,sys; d=json.load(sys.stdin); print(sorted(d), len(d.get("ranking") or []), d.get("refusals"))'; git status --porcelain --untracked-files=all; ls -A .sdlc/reports
Exit: 0
Output:
    ['bounds', 'goal', 'id', 'ranking', 'state'] 30 None
    .gitignore
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe

### Call 15

Command:
    S=<tmp>/tmp.glTn4fSWZt; cat > "$S/e2e.sh" <<'EOF'
    set -e
    S=$(dirname "$0"); W=<path-to-clone>/.claude/worktrees/520-autopilot-ranking-file-safe
    F="$W/plugins/factory/scripts/factory.py"
    sh "$S/mk.sh" "$S/e2e"
    cd "$S/e2e"
    IDS=$(for n in $(seq 30); do echo 2026-11-22-$n; done)
    run() { uv run --quiet --script "$F" autopilot "$@" --goal 'Keep drafts' --usd 20 --hours 6 --seeds $IDS; }
    echo "reports before: $(ls -A .sdlc/reports 2>/dev/null || echo absent)"
    run --preview > "$S/first.json"
    echo "after first preview: $(ls -A .sdlc/reports); status=[$(git status --porcelain --untracked-files=all)]"
    for n in $(seq 30); do echo "$n. 2026-11-22-$n — normal — named — why $n"; done > .sdlc/reports/autopilot-ranking.md
    echo "after ranking written: status=[$(git status --porcelain --untracked-files=all)]"
    run --preview > "$S/second.json"
    python3 -I "$S/show.py" < "$S/second.json" | cut -c1-90
    H=$(shasum -a 256 .sdlc/reports/autopilot-ranking.md | cut -d' ' -f1)
    run --begin --ranking "$H" > "$S/begin.json"
    python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print("begun ranking seeds:", len(d["ranking"]))' "$S/begin.json"
    echo "after begin: $(ls -A .sdlc/reports); status=[$(git status --porcelain --untracked-files=all)]"
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 16

Command:
    sh <tmp>/tmp.glTn4fSWZt/e2e.sh
Exit: 0
Output:
    20 7. 2026-11-22-7 normal, named by you: why 7
    21 8. 2026-11-22-8 normal, named by you: why 8
    22 9. 2026-11-22-9 normal, named by you: why 9
    23 10. 2026-11-22-10 normal, named by you: why 10
    24 11. 2026-11-22-11 normal, named by you: why 11
    25 12. 2026-11-22-12 normal, named by you: why 12
    26 13. 2026-11-22-13 normal, named by you: why 13
    27 14. 2026-11-22-14 normal, named by you: why 14
    28 15. 2026-11-22-15 normal, named by you: why 15
    29 16. 2026-11-22-16 normal, named by you: why 16
    30 17. 2026-11-22-17 normal, named by you: why 17
    31 18. 2026-11-22-18 normal, named by you: why 18
    32 19. 2026-11-22-19 normal, named by you: why 19
    33 20. 2026-11-22-20 normal, named by you: why 20
    34 - … 10 more in .sdlc/reports/autopilot-ranking.md
    35 Every call autopilot makes is recorded as autopilot's (by=autopilot, → decided by autop
    question: Run autopilot toward Keep drafts "Keep drafts" (stated) until $20.0 or 6.0 hours
    hash: 030217be7fe21de74aaf2163865b8ab54742df1a68536ab7c12805b15174bce4 lines: 30 warnings:
    begun ranking seeds: 30
    after begin: .gitignore; status=[]

