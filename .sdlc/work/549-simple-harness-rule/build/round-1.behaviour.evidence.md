# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 06bb5012-08d9-45bf-bee3-3b0bdcdf1e2c
Task: review

### Call 1

Command:
    cd .sdlc/work/549-simple-harness-rule; ls -R . ; cat intent.md spec.md checks.md decisions.md build/round-1.gate.md
Exit: 75
Output:
    549-simple-harness-rule: the machine's slots stayed short for 303.4s, so the command didn't run

### Call 2

Command:
    git log --oneline -6; git diff main...HEAD --stat; git status --short
Exit: 75
Output:
    549-simple-harness-rule: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 3

Command:
    ls -R .sdlc/work/549-simple-harness-rule
Exit: 75
Output:
    549-simple-harness-rule: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 4

Command:
    git diff main...HEAD -- AGENTS.md .sdlc/PRODUCT.md .sdlc/REVIEW.md
Exit: 75
Output:
    549-simple-harness-rule: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 5

Command:
    uv run --group dev pytest -q tests/test_defaults.py tests/test_feature_map.py
Exit: 75
Output:
    549-simple-harness-rule: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 6

Command:
    git diff main...HEAD --stat
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    git status --short; git diff HEAD --stat
Exit: 0
Output:
     M .sdlc/PRODUCT.md
     M .sdlc/REVIEW.md
     M AGENTS.md
    ?? .sdlc/work/549-simple-harness-rule/
     .sdlc/PRODUCT.md | 17 +++++++++++++++++
     .sdlc/REVIEW.md  |  8 ++++++++
     AGENTS.md        |  6 ++++++
     3 files changed, 31 insertions(+)

### Call 8

Command:
    uv run --group dev pytest -q tests/test_defaults.py tests/test_feature_map.py tests/test_skills.py::test_agents_md_architecture_stays_a_map tests/test_nothing_local.py
Exit: 75
Output:
    549-simple-harness-rule: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 9

Command:
    uv run --group dev pytest -q tests/test_defaults.py tests/test_feature_map.py tests/test_skills.py::test_agents_md_architecture_stays_a_map tests/test_nothing_local.py
Exit: 4
Output:
    ERROR: not found: <path-to-clone>/.claude/worktrees/549-simple-harness-rule/tests/test_skills.py::test_agents_md_architecture_stays_a_map
    (no match in any of [<Module test_skills.py>])


    no tests ran in 0.11s

### Call 10

Command:
    grep -rn "def test_agents_md_architecture_stays_a_map" tests
Exit: 0
Output:
    tests/test_feature_map.py:374:def test_agents_md_architecture_stays_a_map() -> None:

### Call 11

Command:
    uv run --group dev pytest -q tests/test_defaults.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [ 47%]
    ........................................................................ [ 94%]
    ........                                                                 [100%]
    152 passed in 94.75s (0:01:34)

### Call 12

Command:
    git diff HEAD -- .sdlc/PRODUCT.md .sdlc/REVIEW.md AGENTS.md
Exit: 0
Output:
    +  what a script could print, a side file restating a docstring, or a script doing what Claude Code
    +  already does and guarding nothing. Ask what would do instead, unless the change's intent or spec
    +  says why none would.
    diff --git a/AGENTS.md b/AGENTS.md
    index c9595cc3..824b5c1f 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -43,6 +43,12 @@ session with no reinstall. A marketplace registered from GitHub is a copy in
     `plugin.json` is bumped and `claude plugin update` runs. `pyproject.toml` is not a package
     (`package = false`); it only gives the tests an environment.

    +## Design rule
    +
    +Apply the *Principles* in `.sdlc/PRODUCT.md` to every change; they are said there alone. A change
    +that adds a prescription (prose telling the model what to do, a fixed step, a script doing a
    +built-in's job) says in its intent or spec why a fact, a tool or a built-in wouldn't do.
    +
     ## Architecture

     This is the map: the boundaries, and the rules no one function shows. Each rule's detail is said

