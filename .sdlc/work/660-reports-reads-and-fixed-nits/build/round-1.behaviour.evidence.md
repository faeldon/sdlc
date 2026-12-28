# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7f206315-c518-43a7-abc7-30cd673a2a1f
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/660-reports-reads-and-fixed-nits/.sdlc/work/660-reports-reads-and-fixed-nits && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 3e97c54d11154c540e8b1739edb83295a2e5a7b0
    Untracked: 1
    Changed: e56adcf6b63100917edb07a804226a0479f746fa10ede276f95a933e49163220
    Build: d079ee8288a8404a
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 464.6s, ended 2026-12-28T10:22:46Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/660-reports-reads-and-fixed-nits && uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_factory_agent.py::test_a_builder_s_own_report_is_never_filed_over tests/test_factory_agent.py::test_an_appended_report_the_builder_wrote_is_filed_once tests/test_factory_agent.py::test_the_session_s_write_is_kept_only_when_no_reply_holds_evidence tests/test_factory_agent.py::test_a_kept_report_is_redacted_as_a_reply_is tests/test_patch_round.py::test_a_patch_report_without_its_built_lines_never_reaches_done tests/test_patch_round.py::test_the_built_mend_names_the_missing_answers tests/test_machine.py::test_a_read_of_a_regular_file_outside_the_checkout_is_slot_free tests/test_machine.py::test_a_read_of_anything_but_a_regular_file_holds_its_slot tests/test_machine.py::test_the_acceptance_list_still_refuses_a_path_outside_the_checkout tests/test_land.py::test_a_nit_a_done_patch_round_fixed_is_not_filed tests/test_factory_loop.py::test_only_a_done_patch_round_s_words_mark_a_nit_fixed tests/test_land.py::test_the_landing_s_findings_say_a_patched_nit_is_fixed tests/test_factory_ui.py::test_a_planted_png_never_stands_in_for_a_shot 2>&1 | tail -8
    grep -n "BUILT" plugins/factory/prompts/patch.md | head; grep -n "^## " plugins/factory/prompts/patch.md
    grep -n "outside" plugins/factory/README.md plugins/factory/MACHINE.md docs/REFERENCE.md | grep -i -E "regular|slot" | head
Exit: 0
Stages: 0 0 0
Output:
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 8.91s
    14:The person answered these in decisions.md, and the build doesn't follow them yet:${answers}Build each as answered, and give your report one `- BUILT: D<n>: <what you built>` line for each answer the code now follows, never inside a code
    8:## main
    12:## answers
    16:## kept
    20:## direction
    24:## fix
    28:## train
    32:## gate
    36:## paired
    40:## decide
    plugins/factory/README.md:675:  regular file (`_outside_file()`): `cat /tmp/<log> | tail -5` is free, while a path under `/dev`,
    plugins/factory/README.md:738:  that ran outside the wrapper (a slot-free read goes through it, and is counted). That audit writes `sdlc-factory-command-slots-off.json` in the git common dir, naming the
    plugins/factory/MACHINE.md:29:the checkout, or a regular file outside it, with `grep`, `cat`, `sed -n`, `ls`, `git diff` and the
    plugins/factory/MACHINE.md:31:directory outside the checkout still books its slot. While the session is thinking (waiting on the
    docs/REFERENCE.md:664:`ls`, inside the checkout or a regular file outside it, takes no slot and never waits; one naming
    docs/REFERENCE.md:674:call running outside its wrapper under), the session holds its slot whole, as before

### Call 3

Command:
    sed -n 672,678p plugins/factory/README.md; sed -n 27,32p plugins/factory/MACHINE.md; sed -n 662,667p docs/REFERENCE.md; sed -n 10,14p plugins/factory/prompts/patch.md
Exit: 0
Output:
      `/proc` or `/sys`, a FIFO, a socket, a directory, a path that doesn't exist or one starting `~`
      outside it holds, and the acceptance checks' list itself stays as strict. One command off the
      list, a redirect, a substitution, an unquoted glob, or a word starting `#`, and the whole call
    call the session runs books the slot for as long as that call runs, and lets it go when the
    call returns. A **slot-free read** books nothing and never waits: a call that only reads files in
    the checkout, or a regular file outside it, with `grep`, `cat`, `sed -n`, `ls`, `git diff` and the
    like, uses too little of the machine to be worth queueing for; one naming `/dev`, a FIFO or a
    directory outside the checkout still books its slot. While the session is thinking (waiting on the
    model), it holds nothing. So a long agent session doesn't sit on a slot, and a gate waits only behind commands that are actually
    the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`. A slot-free read, a
    call that only reads with the commands a landing may run unattended, `sed -n` by line number or
    `ls`, inside the checkout or a regular file outside it, takes no slot and never waits; one naming
    anything under `/dev`, a FIFO or a directory outside the checkout still takes one. Bash permission
    rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346, so a host's
    Bash `allow` rules leave holds per command; a UI reviewer's two slots cover only its screenshots. A
    This change is at stage: test, its decision made, and the person opened patch round ${round} on it: build what follows, editing only what it needs, and run no git command. The decision, spec.md and decisions.md stay as they are. Report what

    ## answers

    The person answered these in decisions.md, and the build doesn't follow them yet:${answers}Build each as answered, and give your report one `- BUILT: D<n>: <what you built>` line for each answer the code now follows, never inside a code fen

