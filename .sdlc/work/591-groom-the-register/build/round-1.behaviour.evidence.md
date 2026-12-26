# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cad36130-1707-4175-81c2-e715eaa458c1
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/591-groom-the-register/.sdlc/work/591-groom-the-register && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    A seed is written against the code as it was the day it was filed, and the register never looks at
    it again. As changes land, a seed's lines and function names move, a landed change does part of it
    or all of it, another seed comes to say the same thing, and its kind turns out wrong; and nothing
    says which seeds should be built together. On 2026-12-26 the supervisor checked the register against
    the code by hand: it retired 2026-12-26-3 and 2026-12-23-15, reworded seven seeds (commit
    `2412ab47`), retagged 2026-12-24-10 as a bug, and proposed the bundles that became 586, 587 and 588.
    That took a long session of reading, which no skill asks for and nothing prompts. In the person's
    words, a pass to "look at the ideas and try to update them based on a lot of the changes that has
    happened over the code base", useful "especially if there's been a lot of code changes and the seed
    is already old", with a nudge "if grooming is needed, especially if there are many changes have
    passed".

    ...
    </persisted-output>

### Call 2

Command:
    sed -n 1,400p spec.md | head -200; echo ======; cat checks.md; echo =====; head -30 build/round-1.gate.md; cat decisions.md | head -20
Exit: 0
Output:
    kind: spec
    created: 2026-12-26
    updated: 2026-12-26
    ---

    # 591 — Groom the register against the code as it is now · spec

    > Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
    > list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    Tests named `tests/test_groom.py` are new. "The groom fixture" is a scratch repo built there. It has a register holding ideas, a bug and a nit. Their cited paths and names are touched, untouched or deleted by `Close` commits after each seed

    1. **R1. The config key.** `[register] groom_after_changes` defaults to `10`, and `0` turns the nudge off. It is read from the base branch's config, as `backend` is (`base_config()`), and `config` prints it under `register`. A value that is
    2. **R2. What a seed cites.** `cited_code(entry)` returns `paths` and `names`, each with no duplicates. A path is each value on the entry's `Paths:` line, plus each backticked token with no space and no `://` that holds a `/` or ends in a `
    ...
    </persisted-output>

### Call 3

Command:
    sed -n 14,60p spec.md | cut -c1-1500; echo ======; cat checks.md | cut -c1-800; echo =====; head -20 build/round-1.gate.md
Exit: 0
Output:
    =====
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 3e58c42fd67ec8068f5e434ef18b205556085ae7
    Untracked: 20
    Changed: 72140f8e1ca930f1d3f7d6ed73edd7b78d53aee0cc385935c26c329b0c6eace6
    Build: 34d0728223424be1
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 494.6s, ended 2026-12-26T12:42:22Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/591-groom-the-register && uv run --quiet --script scripts/sdlc.py groom > /tmp/g591.json 2>/tmp/g591.err; echo exit $?; head -c 1500 /tmp/g591.json; head -5 /tmp/g591.err; git status --short | head -5
    uv run --quiet --script scripts/sdlc.py groom --group "zzz" ; echo exit $?
    uv run --quiet --script scripts/sdlc.py status 2>&1 | grep -i -B1 -A1 groom
    ls skills/idea; grep -c . skills/idea/groom.md
    t=$(tr -s '[:space:]' ' ' < skills/idea/groom.md); for s in 'scripts/sdlc.py groom' 'Run `groom` first, before any agent' 'Only the seeds whose `moved` is true' 'Explore agent' 'sent in one message' '**keep**' '**reword**, an idea alone' '**retire**, with its kind' '**retag**' '/sdlc:bug --retag <id> <tag>' 'whose `taken_by` names an open change is named and left' 'groom --group "<id> <id>"' 'as an `After: <id>` line'; do printf '%s' "$t" | grep -qF -- "$s" || echo "MISSING: $s"; done
    t=$(tr -s '[:space:]' ' ' < skills/status/SKILL.md); for s in 'step for each item under picks 1 to 9,' 'nothing left in its groups. 9. `Groom due` — `/sdlc:idea --groom`' '10. The first `Ready to build` line'; do printf '%s' "$t" | grep -qF -- "$s" || echo "MISSING status: $s"; done
    r=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md); for s in 'groom_after_changes = 10' 'sdlc.py groom' '■ Groom due: <why> /sdlc:idea --groom' '`GROOM_RECORD`, `sdlc-groomed.json` in the git common dir' 'on its `Retire` commit. A groom of the register gets `Sdlc-Groomed: open=<entries before> updated=<n> retired=<n>`'; do printf '%s' "$r" | grep -qF -- "$s" || echo "MISSING ref: $s"; done
    tr -s '[:space:]' ' ' < docs/PROCESS.md | grep -qF '/sdlc:idea --groom<br/>calls: groom' || echo MISSING process
    tr -s '[:space:]' ' ' < README.md | grep -qF '`/sdlc:status` says **Groom due**: `/sdlc:idea --groom`' || echo MISSING readme
Exit: 0
Output:
     M README.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
    ⚠  the register has no entry zzz
    exit 1
    <path-to-clone>/.claude/worktrees/591-groom-the-register/.sdlc/work — 11 open, 12 total   today: 2026-12-26
    ■ Factory: enabled
    --
                                  589 — Move a repo's register to GitHub issues in one approved step
        591  T2 build      0d  groom-the-register           checks decisions intent plan spec  · behind main by 3: /sdlc:ship brings it up to date  · touched 0m ago
                                  591 — Groom the register against the code as it is now
        596  T2 build      0d  marshal-plans-the-train      intent plan spec  · touched 0m ago
    --

    ■ Groom due: 66 changes landed since 2026-12-23, with none yet, and 14 open seeds cite code that moved  /sdlc:idea --groom

    grill.md
    groom.md
    SKILL.md
    69

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py groom --group "2026-12-23-21 2026-12-24-4" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d['groups']);m={s['id'] for s in d['seeds'] if s['moved']};print(set(d['due']['moved'])<=m,len(m))"; echo $?
Exit: 0
Output:
    [{'ids': ['2026-12-23-21', '2026-12-24-4'], 'command': '/sdlc-factory:build 2026-12-23-21 2026-12-24-4'}]
    True 23
    0

