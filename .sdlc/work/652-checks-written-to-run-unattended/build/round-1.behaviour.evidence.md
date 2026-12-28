# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d003aae6-c2b7-4a2c-bea5-7f5dbe88f97b
Task: review

### Call 1

Command:
    cd .sdlc/work/652-checks-written-to-run-unattended && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat checks.md; cat decisions.md 2>/dev/null; cat build/round-1.gate.md | head -40; git status --short | head; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
    read-only list (`read_only_command()`, `plugins/factory/scripts/landing.py`); otherwise the precheck
    holds them and the person runs them, behind a harness prompt, before the train commits. In 556-644,
    43 changes had checks: the precheck held 40 and passed 2, and all 95 accept runs passed (56 by the
    person, 37 by the train). Today's list passes 6 of those 112 checks. The first refusal was `$` 18
    times, `<` 13, a program off the list 6 (`!` 5, `tr` 1), `\` 2 and `(` 1.

    Much of it is the plugin's own advice: `templates/checks.md:17` and
    `plugins/factory/agents/builder.md:138` tell a check pinning prose to join lines first,
    `tr -s '[:space:]' ' ' < <file> | grep -qF '…'`, a shape the list refuses twice over. Nothing tells
    the builder its check will be held, so it finds out only when the person is asked. The cost is a
    harness prompt per change (56) and the odd stop at accept (642's 11 minutes), and autopilot holds
    every change with an off-list check (`hold_causes()`, `plugins/factory/scripts/autopilot.py`), 41
    of the 43.

    ## Outcome

    - The checks template and the builder's checks guidance prescribe only shapes the read-only list
      passes, each tried on BSD and GNU grep: a short token, `grep -qF 'token' <file>`; a phrase across
    ...
    </persisted-output>

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/652-checks-written-to-run-unattended; cd .sdlc/work/652-checks-written-to-run-unattended; sed -n 20,80p intent.md; echo ====SPEC; cat spec.md; echo ===CHECKS; cat checks.md; echo ===DEC; cat decisions.md; echo ===GATE; head -30 build/round-1.gate.md
Exit: 0
Output:
    ===GATE
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 1016327b0854a1e2dd4076a25765fc6d04c1c177
    Untracked: 1
    Changed: 87e17e6af7241f87f1458c4dd6cd2fdf0d4deb5e037ba8dee7497bdc4c2d30d8
    Build: 519c9e94f35808ef
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 564.6s, ended 2026-12-28T03:44:00Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/652-checks-written-to-run-unattended; git diff --stat main...HEAD 2>/dev/null | tail -25; export SDLC_CPUS=${SDLC_CPUS:-2}
    uv run --group dev pytest -q -n 2 tests/test_factory_loop.py -k "off_list or checks_told or snapshot" 2>&1 | tail -5
    uv run --group dev pytest -q tests/test_land.py -k precheck 2>&1 | tail -3
    uv run --group dev pytest -q tests/test_train.py -k read_only_command 2>&1 | tail -3
    uv run --group dev pytest -q tests/test_acceptance.py -k phrase 2>&1 | tail -3
    uv run --group dev pytest -q tests/test_defaults.py -k "checks or template" 2>&1 | tail -3
    uv run --group dev pytest -q tests -k "prescribed or templates_shapes or builder_is_told" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 3.66s
    .............                                                            [100%]
    13 passed, 337 deselected in 13.52s
    ........................................................................ [ 62%]
    ...........................................                              [100%]
    115 passed, 385 deselected in 0.41s
    .................                                                        [100%]
    17 passed, 51 deselected in 1.05s
    ..............................................................           [100%]
    62 passed, 69 deselected in 0.17s
    ....                                                                     [100%]
    4 passed, 11135 deselected in 8.35s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/652-checks-written-to-run-unattended
    grep -n -i -B1 -A6 'read-only list' plugins/factory/agents/builder.md | head -50
    echo ---REF; grep -n -i 'a\[\[:space' docs/REFERENCE.md; grep -n 'tr -s' docs/REFERENCE.md; grep -n -i 'back to its builder' docs/REFERENCE.md
    echo ---README; grep -n -i -E "round.s checks off|also records the acceptance|off-list.md|checks-told|told to the builder first" plugins/factory/README.md
    echo ---SKILL; grep -n -i 'off-list' plugins/factory/skills/build/SKILL.md
    git status --short | head
Exit: 0
Stages: 0 0
Output:
    2058:whitespace a class, `grep -qzE 'a[[:space:]]+b' <file>`. `/sdlc:ship` lists them after the gate, shows each
    2063:off the list, but one naming `"$SDLC_BASE"`, is first sent back to its builder in the round, to
    ---README
    861:  `build/round-<N>.off-list.md`. The loop's `fix` sends them to the builder once a check, before
    1007:| `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop`; it also answers the round's checks off the read-only list, before the gate, once a check | `AGENT_TIMEOUT`, twice a round |
    1406:  build/round-<N>.off-list.md   one JSON line a check the read-only list refuses, its name,
    1414:  runs/checks-told              TOLD: <round> <digest> lines, each off-list check a fix told
    2051:read-only list, else held, though most such checks are told to the builder first, `fix`, and
    ---SKILL
    366:     or the off-list checks.
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/prompts/fix.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M templates/checks.md
     M tests/test_acceptance.py

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/652-checks-written-to-run-unattended
    sed -n 858,862p plugins/factory/README.md; sed -n 2050,2053p plugins/factory/README.md; sed -n 363,366p plugins/factory/skills/build/SKILL.md; grep -c -z -E 'tr[[:space:]]+-s' docs/REFERENCE.md
    grep -qzE 'snapshot`[[:space:]]+also[[:space:]]+records[[:space:]]+the[[:space:]]+acceptance[[:space:]]+checks' plugins/factory/README.md; echo $?
    grep -qzE 'sent[[:space:]]+its[[:space:]]+record[[:space:]]+or[[:space:]]+the[[:space:]]+off-list[[:space:]]+checks' plugins/factory/skills/build/SKILL.md; echo $?
    grep -qzE 'most[[:space:]]+such[[:space:]]+checks[[:space:]]+are[[:space:]]+told[[:space:]]+to[[:space:]]+the[[:space:]]+builder[[:space:]]+first' plugins/factory/README.md; echo $?
Exit: 0
Output:
      it keeps; `/sdlc:ship` shows what it dropped.
    - **Checks written to run unattended.** After every builder report, `factory.py snapshot` also
      records the acceptance checks the read-only list refuses, but one naming `"$SDLC_BASE"`, in
      `build/round-<N>.off-list.md`. The loop's `fix` sends them to the builder once a check, before
      the gate, to rewrite in a shape the list passes or say in its report why none can; a check still
    checks cleared before a change leaves its build (`precheck`, run only when every command is on the
    read-only list, else held, though most such checks are told to the builder first, `fix`, and
    rewritten onto it; an attempt recorded either way and never a landing step, so the
    landing's question shows them passed, carries no risk signal for them, and runs them only again as

       - **`parked`**: the change is parked: start no agent and run no gate; `park.md` says the rest.
       - **`fix`**: a red gate, or checks off the read-only list; the builder is sent its record
         or the off-list checks.
    0
    0
    0
    0

