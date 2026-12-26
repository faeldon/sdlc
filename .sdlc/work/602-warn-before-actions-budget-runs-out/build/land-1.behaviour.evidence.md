# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 67b94b3a-fc79-49dc-8eb2-9a1f7da6144a
Task: land-review

### Call 1

Command:
    D=.sdlc/work/602-warn-before-actions-budget-runs-out; ls $D $D/build; cat $D/intent.md; cat $D/spec.md 2>/dev/null | head -80; cat $D/checks.md; git diff --stat 1e93c1729146a19d499652f667630ac86d60545b...HEAD
Exit: 0
Output:
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    9 +
     .../runs/spec-draft.md                             |  188 ++
     .../runs/spec-questions.md                         |   22 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../spec.md                                        |  188 ++
     docs/CONTRIBUTING.md                               |   16 +
     docs/REFERENCE.md                                  |    8 +
     plugins/factory/README.md                          |    9 +-
     plugins/factory/scripts/factory.py                 |   86 +-
     scripts/run_records.py                             |   32 +
     scripts/sdlc.py                                    |   16 +-
     tests/remote_gate.py                               |  385 ++-
     tests/test_factory_gate.py                         |  114 +
     tests/test_factory_spike.py                        |   29 +
     tests/test_gate_queue.py                           |   67 +
     tests/test_modules.py                              |    3 +-
     tests/test_remote_gate.py                          |  432 +++-
     60 files changed, 5405 insertions(+), 20 deletions(-)

### Call 2

Command:
    D=.sdlc/work/602-warn-before-actions-budget-runs-out; sed -n 80,188p $D/spec.md; cat $D/build/land-1.md; cat $D/build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 432.4s, ended 2026-12-26T12:32:20Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 34d904f1a2ef05c1673f41efdf504d83b5d27df0
    Changed: 500726a4eca95dc0c37c0a921ae713bcda47ba33804864c0c43f5b0810c0abb0
    Remote: round_remote
    Build: a8a63bdd2a258e5c
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python

### Call 3

Command:
    export SDLC_CPUS=${SDLC_CPUS:-2}; uv run --quiet --group dev pytest -q -n $SDLC_CPUS tests/test_remote_gate.py tests/test_factory_gate.py tests/test_factory_spike.py tests/test_modules.py 2>&1 | tail -8; uv run --quiet --group dev pytest -q -n $SDLC_CPUS -k "remote_warning or forecast or billing or billed or budget or spike_names" tests 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 35%]
    ........................................................................ [ 47%]
    ........................................................................ [ 59%]
    ........................................................................ [ 71%]
    ........................................................................ [ 82%]
    ........................................................................ [ 94%]
    ................................                                         [100%]
    608 passed in 162.06s (0:02:42)
    bringing up nodes...

    ........................................................................ [ 97%]
    ..                                                                       [100%]
    74 passed in 27.27s

### Call 4

Command:
    S=$(mktemp -d) && mkdir $S/bin $S/repo && cat > $S/bin/gh <<'EOF'
    #!/bin/sh
    echo "$@" >> "$FAKE_LOG"
    case "$*" in
    *budgets*) echo '{"budgets":[{"budget_scope":"organization","budget_type":"ProductPricing","budget_product_sku":"actions_linux","budget_amount":30,"prevent_further_usage":true}]}';;
    *usage*) echo '{"usageItems":[{"date":"2026-12-24T00:00:00Z","product":"Actions","grossAmount":10,"netAmount":6},{"date":"2026-12-25T00:00:00Z","product":"Actions","grossAmount":10,"netAmount":6},{"date":"2026-12-26T00:00:00Z","product":"Actions","grossAmount":1,"netAmount":1}]}';;
    *) exit 1;;
    esac
    EOF
    chmod +x $S/bin/gh; cd $S/repo && git init -q && git config gate.mirror acme/mirror1 && export FAKE_LOG=$S/log PATH=$S/bin:$PATH && uv run --quiet --script <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out/tests/remote_gate.py budget --fresh 2>&1 | head -20; echo exit=$?; cat $S/log
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is un)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 5

Command:
    S=$(mktemp -d) && mkdir $S/bin $S/repo && cat > $S/bin/gh <<'EOF'
    #!/bin/sh
    echo "$@" >> "$FAKE_LOG"
    case "$*" in
    *budgets*) echo '{"budgets":[{"budget_scope":"organization","budget_type":"ProductPricing","budget_product_sku":"actions_linux","budget_amount":30,"prevent_further_usage":true}]}';;
    *usage*) echo '{"usageItems":[{"date":"2026-12-24T00:00:00Z","product":"Actions","grossAmount":10,"netAmount":6},{"date":"2026-12-25T00:00:00Z","product":"Actions","grossAmount":10,"netAmount":6},{"date":"2026-12-26T00:00:00Z","product":"Actions","grossAmount":1,"netAmount":1}]}';;
    *) exit 1;;
    esac
    EOF
    chmod +x $S/bin/gh; cd $S/repo && git init -q && git config gate.mirror acme/mirror1 && export FAKE_LOG=$S/log PATH=$S/bin:$PATH && uv run --quiet --script <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out/tests/remote_gate.py budget --fresh 2>&1 | head -20; echo exit=$?; cat $S/log
Exit: 0
Output:
    No budget figures: no gate mirror is set, no Actions budget stops usage, or the billing read failed (it needs `gh auth refresh -s admin:org`)
    exit=0
    api organizations/acme/settings/billing/budgets --hostname github.com
    api organizations/acme/settings/billing/usage?year=2026&month=12 --hostname github.com
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out

### Call 6

Command:
    grep -n "def budget_of" -A40 tests/remote_gate.py | head -80; grep -n "def usage_of" -A40 tests/remote_gate.py | head -60
Exit: 0
Stages: 0 0
Output:
    686-
    687-def parse_billing(budgets: object, usage: object) -> dict | None:
    688-    """`{budget, net, through, day_gross}` from the two replies, or None when either can't be read
    689-    or no Actions budget stops usage. Pure."""
    690-    try:
    691-        budget = budget_of(budgets)
    692-        if budget is None:
    693-            return None
    694-        net, through, day_gross = usage_of(usage)
    695-    except (ValueError, TypeError):
    696-        return None
    697-    return {"budget": budget, "net": net, "through": through, "day_gross": day_gross}
    698-
    699-
    700-def _gh_env(env: dict[str, str]) -> dict[str, str]:
    701-    return {**env, "GH_PROMPT_DISABLED": "1", "GH_HOST": GH_HOST}
    702-
    703-
    704-def read_billing(owner: str, env: dict[str, str], at: dt.datetime) -> dict | None:
    705-    """`owner`'s budgets and its usage for `at`'s UTC year and month, read with two `gh api` GETs

### Call 7

Command:
    S=$(mktemp -d) && mkdir $S/bin $S/repo && cat > $S/bin/gh <<'EOF'
    #!/bin/sh
    echo "$@" >> "$FAKE_LOG"
    case "$*" in
    *budgets*) echo '{"budgets":[{"budget_scope":"organization","budget_product_sku":"actions","budget_amount":30,"prevent_further_usage":true}]}';;
    *usage*) echo '{"usageItems":[{"date":"2026-12-24T00:00:00Z","product":"Actions","grossAmount":10,"netAmount":6},{"date":"2026-12-25T00:00:00Z","product":"Actions","grossAmount":10,"netAmount":6},{"date":"2026-12-26T00:00:00Z","product":"Actions","grossAmount":1,"netAmount":1}]}';;
    *) exit 1;;
    esac
    EOF
    chmod +x $S/bin/gh; cd $S/repo && git init -q && git config gate.mirror acme/mirror1 && export FAKE_LOG=$S/log PATH=$S/bin:$PATH && R=<path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out/tests/remote_gate.py; uv run --quiet --script $R budget --fresh; echo exit=$?; uv run --quiet --script $R budget; echo exit=$?; wc -l < $S/log; uv run --quiet --script $R bogus 2>&1 | head -3
Exit: 0
Output:
    left: $17.00
    rate a day: $10.00
    runs out: 2026-12-28
    resets: 2027-01-01
    warn: yes
    SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 1.7 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $37 would carry it there
    exit=0
    left: $17.00
    rate a day: $10.00
    runs out: 2026-12-28
    resets: 2027-01-01
    warn: yes
    SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 1.7 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $37 would carry it there
    exit=0
           2
    usage: remote_gate.py run [--full | --failed] | budget [--fresh] | shard <i> <n>
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out

### Call 8

Command:
    for f in docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md; do grep -q 'SDLC-REMOTE-WARN:' "$f" || echo MISSING $f; done; tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'admin:org' && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'budget --fresh' && grep -q 'REMOTE_WARNING' plugins/factory/README.md && echo checkpass; git status --short | head
Exit: 0
Output:
    checkpass
     M .sdlc/work/602-warn-before-actions-budget-runs-out/build/land-accept.md
     M .sdlc/work/602-warn-before-actions-budget-runs-out/runs/costs.jsonl
     M .sdlc/work/602-warn-before-actions-budget-runs-out/runs/land-step.md
     M .sdlc/work/602-warn-before-actions-budget-runs-out/runs/land-times.jsonl
     M .sdlc/work/602-warn-before-actions-budget-runs-out/runs/machine-use.jsonl
     M .sdlc/work/602-warn-before-actions-budget-runs-out/runs/reviewer-behaviour.sessions
     M .sdlc/work/602-warn-before-actions-budget-runs-out/runs/reviewer-code.sessions
     M .sdlc/work/602-warn-before-actions-budget-runs-out/runs/reviewer-docs.sessions
     M .sdlc/work/602-warn-before-actions-budget-runs-out/runs/reviewer-security.sessions
     M .sdlc/work/602-warn-before-actions-budget-runs-out/runs/reviewer-test.sessions

