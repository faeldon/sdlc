# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 66e2193c-e021-4b13-9272-6d4b237b9617
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/526-ranking-cut-says-judged; ls .sdlc/work/526-ranking-cut-says-judged .sdlc/work/526-ranking-cut-says-judged/build .sdlc/work/526-ranking-cut-says-judged/reviews/*; git status --short; git log --oneline main..HEAD; git diff --stat main...HEAD; echo $SDLC_CPUS
Exit: 75
Output:
    526-ranking-cut-says-judged: the machine's slots stayed short for 303s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/526-ranking-cut-says-judged; ls -R .sdlc/work/526-ranking-cut-says-judged
Exit: 0
Output:
    .sdlc/work/526-ranking-cut-says-judged/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/526-ranking-cut-says-judged/runs:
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
    cd <path-to-clone>/.claude/worktrees/526-ranking-cut-says-judged; git log --oneline main..HEAD; git diff --stat main...HEAD; git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/skills/autopilot/SKILL.md
     M tests/test_autopilot.py
    ?? .sdlc/work/526-ranking-cut-says-judged/

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/526-ranking-cut-says-judged; git diff HEAD
Exit: 0
Output:
    @@ -957,6 +959,19 @@ def test_a_long_ranking_never_hides_the_bounds(
         assert "- … " not in previewed(ids[:20])["shown"], "20 seeds are shown whole"


    +def test_a_cut_ranking_says_how_many_it_hides_were_judged() -> None:
    +    """526: past the cut, the last line counts the seeds the supervisor judged in scope among the
    +    cut ones alone, never those shown above it."""
    +    judged = {1, 2, 3, 21, 24, 27, 30}
    +    lines = [{"seed": f"2026-11-22-{n}", "place": n, "priority": "normal",
    +              "by": "judged" if n in judged else "named", "why": f"why {n}"}
    +             for n in range(1, 31)]  # fmt: skip
    +    ranking = {"path": ".sdlc/reports/autopilot-ranking.md", "lines": lines}
    +    assert ap.ranking_block(ranking)[-1] == (
    +        "- … 10 more (4 judged in scope by the supervisor) in .sdlc/reports/autopilot-ranking.md"
    +    )
    +
    +
     def test_the_preview_asks_nothing_without_a_needed_ranking(
         tmp_path, capsys, fake_sdlc, no_env
     ) -> None:

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/526-ranking-cut-says-judged; grep -n "RANKING_SHOWN\|RANKED_BY\|RANK_HEAD\|ranking_block\|def read_ranking\|def preview\|def candidates\|RANKING_FILE\|enabled\|goal" plugins/factory/scripts/autopilot.py | head -80; sed -n 940,975p tests/test_autopilot.py; grep -n "def _ranking\|def _enable\|def autopilot_repo\|def _register\|def _config" -A20 tests/test_autopilot.py | head -90
Exit: 0
Output:
    3421-    (root / ".sdlc" / "work" / "inbox.md").write_text(
    3422-        "# Inbox\n\n> The register.\n\n"
    3423-        + "".join(f"## [{i}] [idea] Seed {i}\n\nIt.\n\n" for i in ids),
    3424-        encoding="utf-8",
    3425-    )
    3426-
    3427-
    3428-def test_the_summary_says_whether_the_register_grew(tmp_path) -> None:
    3429-    """R11: the summary counts the register's ids at the start and the end, `filed` (new at the
    3430-    end) and `drained` (gone), says the register grew faster than the run drained it only when
    3431-    more were filed, and gives the goal and each plan as data and in its sections."""
    3432-    root = _repo(tmp_path)
    3433-    a, b, c, d, e = (f"2026-11-21-{n}" for n in range(11, 16))
    3434-    goal = ap.resolve_goal("M1", GOAL_DIRECTION, GOAL_ITEMS)[0]
    3435-    plan = {
    3436-        "groups": [
    3437-            {
    3438-                "risk": "Drafts get lost",
    3439-                "wave": [{"seed": a, "tier": 1, "why": "first", "group": "Drafts get lost"}],
    3440-                "waits": [{"seed": b, "why": "after a", "group": "Drafts get lost"}],

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/526-ranking-cut-says-judged; uv run --quiet --script plugins/factory/scripts/factory.py autopilot --help; grep -n "autopilot --preview\|autopilot\" *--preview\|factory.py autopilot" plugins/factory/skills/autopilot/SKILL.md | head; sed -n 436,462p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
            if priority.lower() not in PRIORITIES:
                problems.append(f'{seed}\'s priority "{priority}" is none of high, normal or low: '
                                "write one of them")  # fmt: skip
            elif by.lower() not in RANKED_BY:
                problems.append(
                    f'{seed}\'s source "{by}" is neither named nor judged: write named '
                    "when the person named it, judged when you judged it in scope"
                )
            elif not why:
                problems.append(f"{seed} gives no why: end its line with one on why it sits there")
            else:
                lines.append({"seed": seed, "place": places[-1], "priority": priority.lower(),
                              "by": by.lower(), "why": why})  # fmt: skip
        if not placed:
            return [], [], None
        if sorted(places) != list(range(1, len(places) + 1)):
            problems.append(f"the places run {', '.join(map(str, places))}: number the lines 1 to "
                            f"{len(places)}, each once")  # fmt: skip
        ids = [i["id"] for i in found]
        problems += [f"{s} is placed twice: keep one line for it"

### Call 7

Command:
    S=$(mktemp -d /tmp/behav526.XXXXXX); echo $S; cat > $S/run.sh <<'EOF'
    set -e
    S="$1"; W="$2"
    rm -rf "$S/repo"; git init -q -b main "$S/repo"; cd "$S/repo"
    git config user.email t@example.com; git config user.name t
    mkdir -p .sdlc/work .sdlc/reports
    printf '[autopilot]\nenabled = true\nguards = []\n' > .sdlc/config.toml
    { printf '# Inbox\n\n> The register.\n\n'; for n in $(seq 1 30); do printf '## [2026-11-22-%s] [idea] Seed %s\n\nIt.\n\n' $n $n; done; } > .sdlc/work/inbox.md
    printf '*\n' > .sdlc/reports/.gitignore
    git add -A; git commit -qm init
    for variant in judged none short; do
      : > .sdlc/reports/autopilot-ranking.md
      total=30; [ $variant = short ] && total=20
      ids=""
      for n in $(seq 1 $total); do
        by=named
        case $variant in
          judged) case $n in 1|2|3|21|24|27|30) by=judged;; esac;;
          none|short) [ $n -le 20 ] && by=judged;;
        esac
        echo "$n. 2026-11-22-$n — normal — $by — why $n" >> .sdlc/reports/autopilot-ranking.md
        ids="$ids 2026-11-22-$n"
      done
      echo "== $variant"
      uv run --quiet --script "$W/plugins/factory/scripts/factory.py" autopilot --preview --seeds $ids --goal "Keep drafts" --usd 20 > ../out.json || echo "exit $?"
      python3 -I -c 'import json,sys; d=json.load(open("../out.json")); r=d.get("ranking") or {}; print("problems", r.get("problems"), "lines", len(r.get("lines",[]))); print("question", bool(d.get("question"))); s=(d.get("shown") or "").splitlines(); print("shown lines", len(s)); [print(l) for l in s if l.startswith("- … ") or l.startswith("20. ")]; print({k:d[k] for k in d if k in ("error","why")})'
    done
    EOF
    bash $S/run.sh $S "$PWD"
Exit: 0
Output:
    == judged
    problems [] lines 30
    question True
    shown lines 34
    20. 2026-11-22-20 normal, named by you: why 20
    - … 10 more (4 judged in scope by the supervisor) in .sdlc/reports/autopilot-ranking.md
    {}
    == none
    problems [] lines 30
    question True
    shown lines 34
    20. 2026-11-22-20 normal, judged in scope by the supervisor: why 20
    - … 10 more in .sdlc/reports/autopilot-ranking.md
    {}
    == short
    problems [] lines 20
    question True
    shown lines 33
    20. 2026-11-22-20 normal, judged in scope by the supervisor: why 20
    {}

### Call 8

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_a_cut_ranking_says_how_many_it_hides_were_judged tests/test_autopilot.py::test_a_long_ranking_never_hides_the_bounds
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.22s

### Call 9

Command:
    bash /tmp/behav526.txfNqk/run.sh /tmp/behav526.txfNqk "$PWD"
Exit: 0
Output:
    == judged
    problems [] lines 30
    question True
    shown lines 34
    20. 2026-11-22-20 normal, named by you: why 20
    - … 10 more (4 judged in scope by the supervisor) in .sdlc/reports/autopilot-ranking.md
    {}
    == none
    problems [] lines 30
    question True
    shown lines 34
    20. 2026-11-22-20 normal, judged in scope by the supervisor: why 20
    - … 10 more in .sdlc/reports/autopilot-ranking.md
    {}
    == short
    problems [] lines 20
    question True
    shown lines 33
    20. 2026-11-22-20 normal, judged in scope by the supervisor: why 20
    {}

