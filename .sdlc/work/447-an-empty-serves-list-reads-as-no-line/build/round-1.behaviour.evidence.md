# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 40b9e243-29fd-4442-8484-a28e313e905b
Task: review

### Call 1

Command:
    cd .sdlc/work/447-an-empty-serves-list-reads-as-no-line && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -80 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/447-an-empty-serves-list-reads-as-no-line && git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1) | tail -8; S=$PWD/scripts/sdlc.py; T=$(mktemp -d); cd $T && git init -q && git commit -q --allow-empty -m i && mkdir -p .sdlc/work/001-x docs && printf -- '---\nid: 001\nslug: x\ntier: 1\nstage: build\nserves: []\norigin: host\n---\n\n# 001 — x\n\n## Problem\n\nreal problem.\n\n## Outcome\n\nreal outcome.\n\n## Approach\n\nreal approach.\n' > .sdlc/work/001-x/intent.md && uv run --quiet --script $S vet 2>&1 | tail -8; echo ---; sed -i '' 's/serves: \[\]/serves:/' .sdlc/work/001-x/intent.md; uv run --quiet --script $S vet 2>&1 | tail -8; echo $T
Exit: 0
Output:
     .sdlc/work/inbox.md         | 17 +++++++++++++++++
     docs/REFERENCE.md           |  3 ++-
     scripts/sdlc.py             | 25 +++++++++++++++----------
     tests/test_factory_seed.py  |  1 +
     tests/test_output_checks.py | 13 +++++++++++++
     tests/test_retro.py         | 10 ++++++++++
     tests/test_sdlc.py          | 25 ++++++++++++++++++++++++-
     7 files changed, 82 insertions(+), 12 deletions(-)
    ■ Problems: 2
        ⚠  .sdlc/work/001-x: missing created:
        ⚠  .sdlc/work/001-x: missing updated:
    ---
    ■ Problems: 2
        ⚠  .sdlc/work/001-x: missing created:
        ⚠  .sdlc/work/001-x: missing updated:
    <tmp>/tmp.iKUEcZKFVM
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/447-an-empty-serves-list-reads-as-no-line

### Call 3

Command:
    uv run --group dev pytest -q -n 1 tests/test_output_checks.py tests/test_retro.py tests/test_sdlc.py -k "serves" 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...............................                                          [100%]
    31 passed in 4.43s

## Run 2

Session: 008dc129-5a55-403f-9861-9225ed4b272e
Task: mend
Replaced: 7254d6bca16c1f6d

### Call 1

Command:
    ls .sdlc/work/447-an-empty-serves-list-reads-as-no-line .sdlc/work/447-an-empty-serves-list-reads-as-no-line/build; cat .sdlc/work/447-an-empty-serves-list-reads-as-no-line/intent.md; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo main)..HEAD
Exit: 0
Output:
      must never be counted as `none`.
    - Ship, sync and close still refuse an intent with no real `serves:` answer when the repo has a
      product doc.

    ## Open questions

    - None.

    ## Approach

    Read `serves:` once, through one helper (`serves_of(text)`, say) that returns None for a missing
    line, an empty list or a bare key, and the values otherwise. Use it wherever `sdlc.py` reads the
    line today: the change record's `rec["serves"]` (both readers) and `artifact_gaps()`. Then
    `serves_errors()` and the gap's `serves is None` check need no case of their own, and
    `serves_errors()` loses its `if not serves` branch. Make `retro.py` read the line the same way,
    if it doesn't already through the record. Add the tests the Outcome names next to the existing
    `serves:` tests, and check that the factory's `serving_clause()` still words `[]` as `serving no
    outcome`.
     .sdlc/work/inbox.md | 17 +++++++++++++++++
     1 file changed, 17 insertions(+)

### Call 2

Command:
    git status --short | head; git log --oneline -3; git diff main --stat 2>&1 | tail -8; cat .sdlc/work/447-an-empty-serves-list-reads-as-no-line/build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 0545b3af956ac755
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 429.4
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish

### Call 3

Command:
    S="$PWD/scripts/sdlc.py"; T=$(mktemp -d); cd "$T" && git init -q && git -c user.email=a@b -c user.name=a commit -q --allow-empty -m i && mkdir -p .sdlc/work/001-x docs && printf -- '---\nid: 001\nslug: x\ntier: 1\nstage: build\nserves: []\norigin: host\n---\n\n# 001 — x\n\n## Problem\n\nreal problem.\n\n## Outcome\n\nreal outcome.\n\n## Approach\n\nreal approach.\n' > .sdlc/work/001-x/intent.md && echo "$T"
Exit: 0
Output:
    <tmp>/tmp.nglvNtHqSq
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/447-an-empty-serves-list-reads-as-no-line

### Call 4

Command:
    cd <tmp>/tmp.nglvNtHqSq && uv run --quiet --script <path-to-clone>/.claude/worktrees/447-an-empty-serves-list-reads-as-no-line/scripts/sdlc.py vet
Exit: 0
Output:
    ■ Problems: 2
        ⚠  .sdlc/work/001-x: missing created:
        ⚠  .sdlc/work/001-x: missing updated:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/447-an-empty-serves-list-reads-as-no-line

### Call 5

Command:
    cd <tmp>/tmp.nglvNtHqSq && sed -i '' 's/serves: \[\]/serves:/' .sdlc/work/001-x/intent.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/447-an-empty-serves-list-reads-as-no-line/scripts/sdlc.py vet
Exit: 0
Output:
    ■ Problems: 2
        ⚠  .sdlc/work/001-x: missing created:
        ⚠  .sdlc/work/001-x: missing updated:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/447-an-empty-serves-list-reads-as-no-line

### Call 6

Command:
    git diff main -U0 -- tests | grep -E '^\+def test_' 
Exit: 0
Output:
    +def test_an_empty_serves_line_is_the_missing_lines_gap(tmp_path: Path, empty: str) -> None:
    +def test_an_empty_serves_line_counts_as_unlinked(tmp_path: Path) -> None:
    +def test_an_empty_serves_line_is_no_line_at_build(tmp_path: Path, serves: str) -> None:
    +def test_an_empty_serves_line_with_no_product_doc_is_no_error(tmp_path: Path, serves: str) -> None:

### Call 7

Command:
    uv run --group dev pytest -q -n 2 tests/test_output_checks.py tests/test_retro.py tests/test_sdlc.py -k "empty_serves"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 5.04s

