# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b8e3ff8d-e9c5-4492-aa0a-88dbcac94ac7
Task: rework

### Call 1

Command:
    sed -n 180,200p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    ## Step 2 — WAIT for explicit approval

    Only when the batch isn't clear. First run `land-check` over the batch once more, with
    `--asking`: this run's output is the question asked, and it records what the question shows (in
    the git common dir, never a checkout) so the next landing question can say what changed since:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py land-check <NNN…> --asking
    ```

    Ask from that run's output alone: its `question`, `details`, `typed`, `clear` and `preview`. When it
    reads `clear` true, the WAIT approves itself, as Step 1 says. A refusal is a stop: say it, and
    stop. Ask its `question` literally, as printed; never word your own. It is the short form: one line saying what the yes does, a `⚠ ` line for each fact on
    this batch that needs the person's eye (each change's signals, led by its name, `not gated` and
    why, the skills' cases' total ceiling), an `Also, typed:` line naming the answers in `typed`, then
    the ask and the dialog's answers:

    > `Yes lands <n> changes in this order, <NNN-slug, NNN-slug>: each committed, stacked on <base>, gated once at the tip, and closed in order.`
    > `⚠ <NNN-slug>: <signal>; <signal>.`
    > `Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)`

### Call 2

Command:
    git diff -U0 plugins/factory/skills/land/SKILL.md | grep '^+' | grep -v '^+++' | awk 'length($0) > 101 && $0 !~ /^\+> / {print length($0)": "$0}'
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 37%]
    ........................................................................ [ 50%]
    ........................................................................ [ 62%]
    ........................................................................ [ 75%]
    ........................................................................ [ 87%]
    ......................................................................   [100%]
    574 passed in 30.20s

