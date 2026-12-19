# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 01f9b9aa-f8e6-45a9-82dd-c083d95d22c2
Task: rework

### Call 1

Command:
    sed -n 1024,1032p docs/REFERENCE.md; echo ----; sed -n 2440,2448p docs/REFERENCE.md; echo ----; sed -n 857,865p plugins/factory/README.md
Exit: 0
Output:
    ----
      `instructions`), the board in a band, each read through core's copies in
      `scripts/factory_records.py` and never written; a `lands:` line whose change was dropped is
      `stale`. The ledger records and never acts. `instruct` refuses inside an agent's session, as
      `tell` does.
    - **Findings.** What an agent tells the person at once, asking nothing, is a `- FINDING: <text>`
      line in its reply. Any of the builder, a reviewer, the behaviour check or the arbiter may write
      one, and `decisions` files each once by its text as `- [ ] D<n> (<source>, finding): <text>`,
      a fourth kind beside `blocking`, `default` and `look`. It stops nothing and is never pending,
      assumed or a reason. `verdicts` lists the open ones in `findings`, the supervisor reports each
    ----
    requirement's words stays a blocking decision, then a restart or a new spec by hand.

    **A finding reaches you at once.** Something an agent thinks you should know now, but that stops
    nothing and asks nothing (the scope is wrong, a premise of the spec doesn't hold), is a
    `- FINDING: <what, and why it matters>` line in any reply `decisions` reads: the builder's report,
    a reviewer's or the behaviour check's reply, `verified.md`. A finding is read with its continued
    lines, indented or in one pair of backticks, as a decision is. `decisions` files each once, by its
    text, as `- [ ] D<n> (<source>, finding): <text>`, never as a raise asked again. It is never
    pending or assumed and never a reason, so it stops nothing and names no `decide`. `verdicts` lists

### Call 2

Command:
    grep -l "REFERENCE.md\|factory/README\|\"README.md\"" tests/*.py | tr '\n' ' '
Exit: 0
Output:
    tests/factory_helpers.py tests/test_acceptance.py tests/test_adoption.py tests/test_archive.py tests/test_autopilot.py tests/test_board.py tests/test_bugs.py tests/test_config_resolution.py tests/test_decision_alternatives.py tests/test_def

### Call 3

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 471
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/471-answered-escalation-reads-ready/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

