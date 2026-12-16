# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d5089052-8b4c-477a-8cf6-2b9f349d48eb
Task: review

### Call 1

Command:
    cd .sdlc/work/404-docs-say-what-the-code-does && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150
Exit: 75
Output:
    404-docs-say-what-the-code-does: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 2

Command:
    git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) --stat | tail -15; grep -nE '`check` reports|never a `check` problem|^`check`\), that print' docs/REFERENCE.md; grep -n 'never a `vet` problem' docs/REFERENCE.md | head -2
Exit: 0
Output:
     docs/REFERENCE.md                     | 23 ++++++++++++-----------
     plugins/factory/README.md             | 17 +++++++++--------
     plugins/factory/agents/builder.md     |  9 +++++----
     plugins/factory/agents/spec-writer.md |  4 ++--
     scripts/guard.py                      |  8 ++++++--
     templates/checks.md                   |  9 +++++----
     tests/test_guard.py                   |  1 +
     7 files changed, 40 insertions(+), 31 deletions(-)
    880:other) is a `⚠`, never a `vet` problem.

### Call 3

Command:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'passed on the build as it stands, a person'"'"'s step, a change at least `[land] behind` commits behind the base branch'; awk '/^```toml/{n++} n==1 && /^\[light\]/{l=NR} n==1 && /^mode = "auto"/{m=NR} END{print m, l}' plugins/factory/README.md; tr -s '[:space:]>' ' ' < templates/checks.md | grep -cF 'already passed only as stacked in its train'; grep -cF 'naming the test or check that would fail without it' plugins/factory/agents/spec-writer.md; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF 'reword it so the step'"'"'s name isn'"'"'t in command position'; git diff HEAD~1 -- scripts/guard.py tests/test_guard.py plugins/factory/agents/builder.md
Exit: 0
Output:
             f"{parts}, a skill only the person starts. Ask the person to start {starts} themselves; "
    -        "never run a skill's steps by hand.",
    +        "never run a skill's steps by hand. If the call only mentions the step (a message, a "
    +        "search pattern) rather than running it, reword it so the step's name isn't in command "
    +        "position.",
         )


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

### Call 4

Command:
    uv run --group dev pytest tests/test_guard.py -q -n 0 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 63%]
    ..........................................                               [100%]
    114 passed in 0.85s

