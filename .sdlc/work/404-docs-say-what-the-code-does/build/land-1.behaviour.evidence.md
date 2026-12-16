# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a6735bde-9b4f-46da-9c5f-149736e178bd
Task: land-review

### Call 1

Command:
    ls .sdlc/work/404-docs-say-what-the-code-does .sdlc/work/404-docs-say-what-the-code-does/build; git diff --stat 5680b8f195d8f6bf3a26025fa8f56b2ba4165ea7...HEAD | tail -30
Exit: 75
Output:
    404-docs-say-what-the-code-does: the machine's slots stayed short for 300.5s, so the command didn't run

### Call 2

Command:
    git diff 5680b8f195d8f6bf3a26025fa8f56b2ba4165ea7...HEAD -- . ':!.sdlc/work'
Exit: 0
Output:
    +> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    +> it commits. A factory landing runs the ones its build's `precheck` already passed only as
    +> stacked in its train, and the rest through `factory.py accept` before the commit and again as
    +> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    +> it. `sdlc.py` reads each section's name and that block, nothing else.

     ## <What the check proves, as its name>

    diff --git a/tests/test_guard.py b/tests/test_guard.py
    index 3a19171d..75d4e0f4 100644
    --- a/tests/test_guard.py
    +++ b/tests/test_guard.py
    @@ -155,6 +155,7 @@ def test_a_step_outside_its_skill_is_denied(tmp_path: Path, capsys, entries) ->
         reason = got["permissionDecisionReason"]
         assert "`sdlc.py new`" in reason and "/sdlc:intent" in reason
         assert "ask the person" in reason.lower()
    +    assert "only mentions" in reason and "command position" in reason


     def test_a_deny_names_every_skill_granting_the_step(tmp_path: Path, capsys) -> None:

### Call 3

Command:
    grep -n '`check`' docs/REFERENCE.md | head -30; grep -n 'sdlc.py check' -r docs README.md plugins skills scripts templates | head
Exit: 75
Output:
    404-docs-say-what-the-code-does: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 4

Command:
    uv run --group dev pytest tests/test_guard.py tests/test_defaults.py -q -n 1 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 29%]
    ........................................................................ [ 59%]
    ........................................................................ [ 88%]
    ...........................                                              [100%]
    243 passed in 34.94s

### Call 5

Command:
    grep -n '`check`' docs/REFERENCE.md | head -30
Exit: 0
Output:
    444:is it correct, pass or fail. `commands.round_check`, when you set it beside `check`, is the factory
    445:build round's gate in `check`'s place: a narrower check of what the round changed, run with the
    447:back to `check` when a path holds a newline, the list passes 16 KB, or there is no merge base. It
    449:`factory.py check` still run `check`, so nothing lands less checked. `commands.build` is the slow
    644:setup proposes it on its next run. The old `check` rule allows nothing that exists, and setup
    2214:before its review, and `check` on every change a landing gates, absent for a run with no gate
    2295:cpu=<s> share=<core-s> slots=<slot-s> peak_mb=<n>`, one line a step (`gate`, `build`, `check`,
    2297:Each heavy step with a change folder (a round's or a landing's gate, a landing's build, `check`,
    2312:change with no `runs/` folder gets none (a `check` on a change built by hand leaves it as it was), and where the

### Call 6

Command:
    ls .sdlc/work/404-docs-say-what-the-code-does; git diff 5680b8f195d8f6bf3a26025fa8f56b2ba4165ea7...HEAD --stat -- .sdlc/work | tail -5
Exit: 0
Output:
    build
    checks.md
    decision.md
    entries.md
    findings.md
    intent.md
    plan.md
    reviews
    runs
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../404-docs-say-what-the-code-does/runs/step.md   |   6 +
     26 files changed, 1184 insertions(+)

### Call 7

Command:
    grep -n '^```toml' plugins/factory/README.md | head -3; grep -n '^\[light\]\|^mode = "auto"' plugins/factory/README.md
Exit: 0
Output:
    918:```toml
    921:mode = "auto"                              # the permission mode agent sessions run in, read from
    929:[light]                                    # the depth a diff touching no sensitive path gets

