# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8da17d93-059b-41bb-a2b0-84769a28d677
Task: review

### Call 1

Command:
    cd .sdlc/work/441-*/ && ls && cat intent.md && ls build reviews 2>/dev/null; cat spec.md 2>/dev/null | head -80
Exit: 0
Output:
    Add the tests above beside `test_a_cd_home_after_a_trip_elsewhere`, using `_in_tree()` and
    `_call()`. Cover these cases:
    - 436's shape is satisfied, as a whole match;
    - the same rest cited as a part of a longer call is still refused;
    - a call after one that moved with no reset line is still refused;
    - a `!`-led citation of a whole home call that moves still expects its non-zero exit.

    Update the factory README's or `evidence.py`'s module docstring line on leading `cd` citations if
    it states the all-moves-home rule.

    ## Open questions

    - None the build can't settle: the rule for where the session is after a call stays as 322 and 337
      set it.
    build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/441-a-home-cd-citation-matches-a-call-that-moves-later && git status --short && git diff HEAD --stat; git log --oneline -3; tail -30 .sdlc/work/441-*/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/441-a-home-cd-citation-matches-a-call-that-moves-later/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    git diff HEAD -- plugins tests
Exit: 0
Output:
         )
    -    assert "later" not in prompt, "an M nit is filed, never handed on"
    +    assert "src/b.py:2: later" not in prompt, "an M nit is filed, never handed on"
         _build_report(root, 2)
         state, _ = factory.run_state.loop_state(root, "008", None)
         assert (state["next"], state["round"]) == ("review", 2)
    diff --git a/tests/test_modules.py b/tests/test_modules.py
    index a0e2c872..51e1bc70 100644
    --- a/tests/test_modules.py
    +++ b/tests/test_modules.py
    @@ -223,7 +223,8 @@ EVIDENCE_NAMES = {
         "evidence_record", "_indented", "evidence_run_text", "read_evidence_record",
         "write_evidence_record", "REPLACED", "RUN_FIELD_RE", "record_runs", "citations_digest",
         "_command_key", "BARE_CLONE", "BARE_CLONE_RE", "_cloned", "LEADING_CD_RE", "CD_MOVES_RE",
    -    "_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "HEREDOC_RE", "_still_open",
    +    "_home", "_own_checkout", "_home_cd", "CWD_RESET", "_home_calls", "_home_walk",
    +    "_home_run", "HEREDOC_RE", "_still_open",
         "cited_commands",
         "_heredoc_end", "command_parts",
         "_pipefail", "_piped", "_part_exit", "_part_run", "NEGATED", "_expected_run", "_flipped",

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_evidence_record.py -k "a_cd_" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 2.98s

### Call 5

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py::test_rework_hands_the_builder_its_cheap_nits tests/test_modules.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 46%]
    ........................................................................ [ 93%]
    ..........                                                               [100%]
    154 passed in 22.05s

