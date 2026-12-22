# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 36277f5b-a52c-4c0e-bdc1-ca736ba7ca23
Task: land-review

### Call 1

Command:
    git diff a92739312bbf46a38c5f60af084620da482ee8b5...HEAD --stat && ls .sdlc/work/526-ranking-cut-says-judged .sdlc/work/526-ranking-cut-says-judged/build .sdlc/work/526-ranking-cut-says-judged/reviews/* && echo $SDLC_CPUS
Exit: 0
Output:
    reviews
    runs

    .sdlc/work/526-ranking-cut-says-judged/build:
    land-1.gate.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/526-ranking-cut-says-judged/reviews/land-1:

    .sdlc/work/526-ranking-cut-says-judged/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    1

### Call 2

Command:
    W=.sdlc/work/526-ranking-cut-says-judged; cat $W/intent.md $W/decision.md $W/build/land-1.gate.md $W/reviews/round-1/behaviour.md; ls $W/checks.md $W/spec.md; git diff a92739312bbf46a38c5f60af084620da482ee8b5...HEAD -- plugins tests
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

### Call 3

Command:
    ls /tmp/behav526.txfNqk; cat /tmp/behav526.txfNqk/run.sh; grep -n "def _ranking\b" -A15 tests/test_autopilot.py; sed -n 890,960p tests/test_autopilot.py; grep -n "RANKED_BY\|RANK_HEAD =\|RANKING_SHOWN =\|def read_ranking" -A3 plugins/factory/scripts/autopilot.py | head -60
Exit: 0
Output:
    412-
    413:def read_ranking(main: Path, found: list[dict]) -> tuple[list[dict], list[str], str | None]:
    414-    """`RANKING_FILE`'s lines (513 R5), each `{"seed", "place", "priority", "by", "why"}` in its
    415-    place's order, its problems against the candidates `found` (R6), each saying how to fix it,
    416-    and the sha256 of its bytes. A ranking line is `<n>. <seed> — <high|normal|low> —
    --
    446:        elif by.lower() not in RANKED_BY:
    447-            problems.append(
    448-                f'{seed}\'s source "{by}" is neither named nor judged: write named '
    449-                "when the person named it, judged when you judged it in scope"
    --
    540:    return [f"{r['place']}. {r['seed']} {r['priority']}, {RANKED_BY.get(r['by'], r['by'])}: "
    541-            f"{r['why']}" for r in lines]  # fmt: skip
    542-
    543-
    --
    553:    said = f" ({judged} {RANKED_BY['judged']})" if judged else ""
    554-    return [RANK_HEAD, *lines[:RANKING_SHOWN],
    555-            *([f"- … {more} more{said} in {ranking['path']}"] if more > 0 else [])]  # fmt: skip
    556-

### Call 4

Command:
    sed -n 428,536p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
                return None, [
                    f"{', '.join(need)} nobody ranked in the register, and no --ranking: "
                    f"write the ranking to {path}, run --preview again and ask again"
                ]
            if now:
                return None, [
                    f"{path} holds a ranking, and no --ranking: pass the hash --preview "
                    "printed, or write the file empty, run --preview again and ask again"
                ]
            return None, []
        if not SHA_RE.match(sha):
            return None, ["--ranking is the sha256 --preview printed as ranking.hash"]
        if now is None:
            return None, [f"--ranking names a ranking, and {path} holds no ranking: run --preview "
                          "again and ask again"]  # fmt: skip
        if now != sha:
            return None, [RANKING_CHANGED]
        if problems:
            return None, [f"the ranking in {path}, against the candidates now: {p}" for p in problems]
        return lines, []

### Call 5

Command:
    S=$(mktemp -d /tmp/behav526l.XXXXXX) && cat > "$S/run.sh" <<'EOF'
    set -e
    S="$1"; W="$2"
    git init -q -b main "$S/repo"; cd "$S/repo"
    git config user.email t@example.com; git config user.name t
    mkdir -p .sdlc/work .sdlc/reports
    printf '[autopilot]\nenabled = true\nguards = []\n' > .sdlc/config.toml
    { printf '# Inbox\n\n> The register.\n\n'; for n in $(seq 1 30); do printf '## [2026-11-22-%s] [idea] Seed %s\n\nIt.\n\n' $n $n; done; } > .sdlc/work/inbox.md
    printf '*\n' > .sdlc/reports/.gitignore
    git add -A; git commit -qm init
    for variant in judged capital none all short; do
      : > .sdlc/reports/autopilot-ranking.md
      total=30; [ $variant = short ] && total=20
      ids=""
      for n in $(seq 1 $total); do
        by=named
        case $variant in
          judged) case $n in 1|2|3|21|24|27|30) by=judged;; esac;;
          capital) case $n in 21|30) by=Judged;; esac;;
          all) by=judged;;
          none|short) [ $n -le 20 ] && by=judged;;
        esac
        echo "$n. 2026-11-22-$n — normal — $by — why $n" >> .sdlc/reports/autopilot-ranking.md
        ids="$ids 2026-11-22-$n"
      done
      echo "== $variant"
      uv run --quiet --script "$W/plugins/factory/scripts/factory.py" autopilot --preview --seeds $ids --goal "Keep drafts" --usd 20 > ../out.json || echo "exit $?"
      python3 -I -c 'import json; d=json.load(open("../out.json")); r=d.get("ranking") or {}; print("problems", r.get("problems"), "lines", len(r.get("lines",[]))); print("question", bool(d.get("question"))); [print(l) for l in (d.get("shown") or "").splitlines() if l.startswith("- … ") or l.startswith("20. ")]'
    done
    EOF
    bash "$S/run.sh" "$S" "$PWD"
Exit: 0
Output:
    - … 10 more (4 judged in scope by the supervisor) in .sdlc/reports/autopilot-ranking.md
    == capital
    problems [] lines 30
    question True
    20. 2026-11-22-20 normal, named by you: why 20
    - … 10 more (2 judged in scope by the supervisor) in .sdlc/reports/autopilot-ranking.md
    == none
    problems [] lines 30
    question True
    20. 2026-11-22-20 normal, judged in scope by the supervisor: why 20
    - … 10 more in .sdlc/reports/autopilot-ranking.md
    == all
    problems [] lines 30
    question True
    20. 2026-11-22-20 normal, judged in scope by the supervisor: why 20
    - … 10 more (10 judged in scope by the supervisor) in .sdlc/reports/autopilot-ranking.md
    == short
    problems [] lines 20
    question True
    20. 2026-11-22-20 normal, judged in scope by the supervisor: why 20

### Call 6

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_a_cut_ranking_says_how_many_it_hides_were_judged tests/test_autopilot.py::test_a_long_ranking_never_hides_the_bounds
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 34.74s

## Run 2

Session: 85906e98-8ff9-4432-bc70-8222c2de806b
Task: land-mend
Replaced: 6a289ad6aedb96fe

### Call 1

Command:
    mktemp -d /tmp/behav526l.XXXXXX
Exit: 0
Output:
    /tmp/behav526l.C7g0tJ

### Call 2

Command:
    git diff a92739312bbf46a38c5f60af084620da482ee8b5...HEAD --stat; ls .sdlc/work/526-ranking-cut-says-judged .sdlc/work/526-ranking-cut-says-judged/build .sdlc/work/526-ranking-cut-says-judged/reviews/*
Exit: 0
Output:
    runs

    .sdlc/work/526-ranking-cut-says-judged/build:
    land-1.behaviour.evidence.md
    land-1.gate.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/526-ranking-cut-says-judged/reviews/land-1:
    behaviour.md

    .sdlc/work/526-ranking-cut-says-judged/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md

### Call 3

Command:
    git diff a92739312bbf46a38c5f60af084620da482ee8b5...HEAD -- plugins tests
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

### Call 4

Command:
    cat > /tmp/behav526l.C7g0tJ/run.sh <<'EOF'
    set -e
    S="$1"; W="$2"
    git init -q -b main "$S/repo"; cd "$S/repo"
    git config user.email t@example.com; git config user.name t
    mkdir -p .sdlc/work .sdlc/reports
    printf '[autopilot]\nenabled = true\nguards = []\n' > .sdlc/config.toml
    { printf '# Inbox\n\n> The register.\n\n'; for n in $(seq 1 30); do printf '## [2026-11-22-%s] [idea] Seed %s\n\nIt.\n\n' $n $n; done; } > .sdlc/work/inbox.md
    printf '*\n' > .sdlc/reports/.gitignore
    git add -A; git commit -qm init
    for variant in judged capital none all short; do
      : > .sdlc/reports/autopilot-ranking.md
      total=30; [ $variant = short ] && total=20
      ids=""
      for n in $(seq 1 $total); do
        by=named
        case $variant in
          judged) case $n in 1|2|3|21|24|27|30) by=judged;; esac;;
          capital) case $n in 21|30) by=Judged;; esac;;
          all) by=judged;;
          none|short) [ $n -le 20 ] && by=judged;;
        esac
        echo "$n. 2026-11-22-$n — normal — $by — why $n" >> .sdlc/reports/autopilot-ranking.md
        ids="$ids 2026-11-22-$n"
      done
      echo "== $variant"
      uv run --quiet --script "$W/plugins/factory/scripts/factory.py" autopilot --preview --seeds $ids --goal "Keep drafts" --usd 20 > ../out.json || echo "exit $?"
      python3 -I -c 'import json; d=json.load(open("../out.json")); r=d.get("ranking") or {}; print("problems", r.get("problems"), "lines", len(r.get("lines",[]))); print("question", bool(d.get("question"))); [print(l) for l in (d.get("shown") or "").splitlines() if l.startswith("- … ") or l.startswith("20. ")]'
    done
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    bash /tmp/behav526l.C7g0tJ/run.sh /tmp/behav526l.C7g0tJ "$PWD"
Exit: 0
Output:
    - … 10 more (4 judged in scope by the supervisor) in .sdlc/reports/autopilot-ranking.md
    == capital
    problems [] lines 30
    question True
    20. 2026-11-22-20 normal, named by you: why 20
    - … 10 more (2 judged in scope by the supervisor) in .sdlc/reports/autopilot-ranking.md
    == none
    problems [] lines 30
    question True
    20. 2026-11-22-20 normal, judged in scope by the supervisor: why 20
    - … 10 more in .sdlc/reports/autopilot-ranking.md
    == all
    problems [] lines 30
    question True
    20. 2026-11-22-20 normal, judged in scope by the supervisor: why 20
    - … 10 more (10 judged in scope by the supervisor) in .sdlc/reports/autopilot-ranking.md
    == short
    problems [] lines 20
    question True
    20. 2026-11-22-20 normal, judged in scope by the supervisor: why 20

### Call 6

Command:
    uv run --group dev pytest tests/test_autopilot.py::test_a_cut_ranking_says_how_many_it_hides_were_judged tests/test_autopilot.py::test_a_long_ranking_never_hides_the_bounds -q
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 5.73s

