# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 47dc5639-b6e3-4a5a-9d33-0ffbfa005f8f
Task: review

### Call 1

Command:
    D=.sdlc/work/375-checks-count-and-quiet-history && ls $D $D/build $D/reviews $D/reviews/* && cat $D/intent.md $D/spec.md $D/checks.md $D/decisions.md $D/build/round-2.gate.md; git log --oneline -6; echo $SDLC_CPUS
Exit: 0
Output:
        Plugin directory checks for <path-to-clone>/.claude/worktrees/375-checks-count-and-quiet-history/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    3cbb8aa1 Close 374-machine-holds-by-default
    fff6b36f Hold machine slots per command by default, and close the gaps the trial would have found
    f74603be File 2026-12-14-25
    5ac910c2 File 2026-12-14-24
    4b8ad63d Close 372-record-the-machine
    c3b5c6e2 Record the machine each change ran on, so the retrospective compares durations like with like
    1

### Call 2

Command:
    cat .sdlc/work/375-checks-count-and-quiet-history/reviews/round-1/{behaviour,verified}.md .sdlc/work/375-checks-count-and-quiet-history/build/round-2.md; git status --short; git diff --stat HEAD; git diff HEAD -- . ':!.sdlc'
Exit: 0
Output:
    --- a/tests/test_skills.py
    +++ b/tests/test_skills.py
    @@ -1787,6 +1787,7 @@ def test_the_agents_that_wait_never_sleep() -> None:
     NEVER_RUNS_CHECKS = {
         "reviewer-behaviour": "**Never run them yourself**",
         "reviewer-test": "**Never run a check yourself**",
    +    "reviewer-code": "**never run a `checks.md` section yourself**",
         "arbiter": "but never a `checks.md` section's commands",
         "resolver": "**Never run a `checks.md` section**",
     }
    @@ -2116,7 +2117,9 @@ def test_the_approver_raises_a_look_only_for_what_no_one_approved() -> None:
         assert "no ledger line and no ESCALATE on that ground alone" in flat
         assert (
             "A Critical or High finding still open, a disagreement, a departure from the spec, a "
    -        "requirement with no test, a destructive operation and a secret stay looks" in flat
    +        "requirement with neither a test that would fail without it nor a `checks.md` check that "
    +        "proves it (only a revert could fail it), a destructive operation and a secret stay looks"
    +        in flat
         )
         assert "`- ESCALATED: look: <what to look at> — <why>`" in flat

### Call 3

Command:
    grep -n "measured block" docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/README.md:339:  can be. Every measured block appends the cores it used (its CPU seconds over its wall seconds) to
    docs/REFERENCE.md:319:**measured fit**: every measured block that held 2 seconds or more adds the cores it used to

### Call 4

Command:
    SDLC_CPUS=1 uv run --group dev pytest -q tests/test_machine.py -k "under_the_floor or instant_blocks or cannot_be_written or adds_to_the_machine_history or trim_keeps or measured_cores"
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 328 deselected in 25.40s

### Call 5

Command:
    grep -n "no code or no test" plugins/factory/agents/arbiter.md
Exit: 0
Output:
    56:it names really has no code or no test. You may run a named test, in the foreground, to settle a

