# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 83e9a7ae-33b3-4f96-a735-68ff8eba1f62
Task: review

### Call 1

Command:
    ls .sdlc/work/579-agents-md-map-of-pointers .sdlc/work/579-agents-md-map-of-pointers/build; cat .sdlc/work/579-agents-md-map-of-pointers/intent.md; cat .sdlc/work/579-agents-md-map-of-pointers/checks.md; cat .sdlc/work/579-agents-md-map-of-pointers/build/round-1.gate.md | head -30; git status --short; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
    Remote: round_remote
    Build: 31d9ec718f0c65d9
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
     M AGENTS.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/machine_pool.py
     M scripts/board.py
     M scripts/closing.py
     M scripts/retro.py
     M scripts/sdlc.py
    ?? .sdlc/work/579-agents-md-map-of-pointers/
     AGENTS.md                               | 384 ++++++++++++--------------------
     plugins/factory/scripts/factory.py      |  13 +-
     plugins/factory/scripts/machine_pool.py |   4 +-
     scripts/board.py                        |  11 +-
     scripts/closing.py                      |  17 +-
     scripts/retro.py                        |   3 +-
     scripts/sdlc.py                         |  18 +-
     7 files changed, 186 insertions(+), 264 deletions(-)

### Call 2

Command:
    arch() { awk '/^## Architecture$/{f=1} /^## Invariants the tests enforce$/{f=0} f' "$1"; }
    lines=$(arch AGENTS.md | wc -l); longest=$(arch AGENTS.md | awk 'BEGIN{RS="";FS="\n"} {if (NF > m) m = NF} END {print m}'); echo $lines $longest; test "$lines" -le 310 && test "$longest" -le 20; echo exit $?
    cat .sdlc/work/579-agents-md-map-of-pointers/build/round-1.gate.md | grep -E "Verdict|Scope"
    git diff scripts plugins | grep '^[+-]' | grep -vE '^(\+\+\+|---)' | head -120
    uv run --group dev pytest tests/test_feature_map.py tests/test_modules.py tests/test_host_cases.py tests/test_factory_docs.py -q -n 2 2>&1 | tail -5
Exit: 0
Output:
    +    the hand gate and `status`'s `■ Factory: enabled` (its skill's `factory.md`)."""
    -    refused too, unless it waits on a pull request that never merged (`_undroppable()`). Before the
    +    refused too, unless it waits on a pull request that never merged (`_undroppable()`), and so
    +    is one whose `entries.md` holds an entry, which a drop would never file. Before the
    -    command that takes them when `sdlc-factory` is enabled. Writes nothing."""
    +    command that takes them when `sdlc-factory` is enabled. None applies on a factory run, whose
    +    own reviewers ran. Writes nothing."""
    -    rule `setup_nudge()` shares), and setup then stops before its drafts."""
    +    rule `setup_nudge()` shares), and setup then stops before its drafts, having read its
    +    `SKILL.md` alone."""
    +    It holds `_main_lock()`, stages by literal pathspec, never the tree whole, only the paths
    +    `setup_writable()` allows, and never pushes the base branch.
    -    untracked file whole), so setup's question shows every byte its yes commits.
    +    untracked file whole), so setup's question shows every byte its yes commits; run before that
    +    question, it is no write before a WAIT.
    ........................................................................ [ 43%]
    ........................................................................ [ 65%]
    ........................................................................ [ 87%]
    ..........................................                               [100%]
    330 passed in 26.98s

