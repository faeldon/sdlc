# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 83e76662-733e-4973-881f-658939d5db2d
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out/.sdlc/work/602-warn-before-actions-budget-runs-out && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    When the private gate mirror's GitHub Actions budget is spent, GitHub refuses every remote gate
    (`tests/remote_gate.py run`), and each one falls back, by its exit 75, to a full local gate until
    the month resets. Nothing warns before that cliff: on 2026-12-26 it was found only because a local
    gate was seen running, and at about 90 round gates a day, 25–28 billed minutes each, this month's
    included compute and $25 budget run out around Dec 28. The person wants to be asked, before then,
    whether to raise the budget: "check first if it's already near the budget and preemptively ask me
    if we can increase the budget". The fallback itself stays as it is: a billing refusal is one of
    many reasons a remote can't run, and the exit-75 path already covers them all.

    ## Outcome

    Within a few days of the budget running out, a gate the factory runs carries a fixed warning that
    says when the budget is forecast to run out and how much would carry it to the month's end, and
    ...
    </persisted-output>

### Call 2

Command:
    cat spec.md; echo ======; cat checks.md; echo =====; head -30 build/round-1.gate.md; cat build/round-1.files; cat decisions.md | head -20
Exit: 0
Output:
    fb322bfbc7477b9decc38f70f64164f96dd1f6e55e9cea454035bb17dfe3ba76  tests/remote_gate.py
    f72327ca49f196df41aebf0c96aceb87ab01b1766bfe4fc8b21b1ec3398252ec  tests/test_factory_gate.py
    941388cd5a90be6d3320b56624b95f05bab978b6bb0d97a9a0af3c327b6bfc5b  tests/test_factory_spike.py
    7630c947677502d31ea471d05f449f5dffcfd6eff5ebd695476f335221699bc6  tests/test_gate_queue.py
    e5e4eacdd28b45278f97291279e355e8b57638b1c9f4d980cfae182b00fb598c  tests/test_modules.py
    8a47e953a095e7ddcefc9ec9ed04ce8ba30f3bbee36f6782e00bde1010e32799  tests/test_remote_gate.py
    # Decisions

    - [ ] D1 (builder round 1, default): A spent budget with nothing burning still warns, with a raise of at least $1. Going ahead with that unless told otherwise.
      - OPTION: spent wins — the warning stays up all the time gates fall back; the amount is a floor, not a forecast
      - OPTION: a rate of 0 wins — matches R1's list literally; the warning disappears a day after the budget is spent, while every gate still falls back
      - WHY: R1 names both cases, and they meet once a spent budget stops every run and the report's newest day reads 0
      - REASON: spec
    - [ ] D2 (builder round 1, default): A malformed entry that the readers would count, or can't tell the product of, fails the whole read (no warning). An entry for another product is skipped, whatever its shape. Going ahead with that unless
      - OPTION: fail the read — a guess never under-counts spend; a GitHub shape change silences the warning until the readers are fixed
      - OPTION: skip the entry — the warning survives one odd entry; the spend it misses makes the forecast late
      - WHY: the intent says a failed read gives no warning, and a late forecast is the failure this change exists to prevent
      - REASON: spec
    - [ ] D3 (builder round 1, finding): Verification step 1 (capturing a real reply before the build) hadn't been done, so the builder did it on this clone: two read-only `gh api` GETs, whose token has `admin:org`. Only the reply's shape went
    - [ ] D4 (builder round 1, finding): the forecast already warns on this clone. `remote_gate.py budget` says the Actions budget runs out in about 1.3 days, before the month resets, so the remote gates may fall back here from around Dec 27 un

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out && uv run --group dev pytest -q -n 2 tests/test_remote_gate.py tests/test_factory_spike.py -k "forecast or billing or billed or budget or spike or warning" 2>&1 | tail -8; uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k "warning or remote_warn" 2>&1 | tail -4; uv run --group dev pytest -q tests/test_sdlc.py -k "remote_warning" 2>&1 | tail -4
    for f in docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md; do grep -c 'SDLC-REMOTE-WARN:' $f; done; tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -cF 'admin:org'; tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -cF 'budget --fresh'; grep -c REMOTE_WARNING plugins/factory/README.md
    git status --short | head
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 2.09s

    368 deselected in 0.24s
    1
    2
    1
    1
    1
    2
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/remote_gate.py
     M tests/test_factory_gate.py
     M tests/test_factory_spike.py
     M tests/test_gate_queue.py

### Call 4

Command:
    S=$(mktemp -d) && mkdir $S/bin $S/repo && cat > $S/bin/gh <<'EOF'
    #!/bin/sh
    echo "$@" >> "$FAKE_LOG"
    case "$*" in
    *budgets*) echo '{"budgets":[{"budget_scope":"organization","budget_type":"SkuPricing","budget_product_sku":"actions_linux","budget_amount":30,"prevent_further_usage":true}]}';;
    *usage*) echo '{"usageItems":[{"date":"2026-12-25T00:00:00Z","product":"Actions","netAmount":20,"grossAmount":10},{"date":"2026-12-26T00:00:00Z","product":"Actions","netAmount":5,"grossAmount":6}]}';;
    *) exit 1;;
    esac
    EOF
    chmod +x $S/bin/gh; cd $S/repo && git init -q && git config gate.mirror acme-org/secretmirror && export FAKE_LOG=$S/log && PATH=$S/bin:$PATH uv run --quiet --project <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out python <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out/tests/remote_gate.py budget --fresh; echo exit $?; cat $S/log; PATH=$S/bin:$PATH uv run --quiet --project <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out python <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out/tests/remote_gate.py budget | grep -ci acme
Exit: 0
Output:
    No budget figures: no gate mirror is set, no Actions budget stops usage, or the billing read failed (it needs `gh auth refresh -s admin:org`)
    exit 75
    api organizations/acme-org/settings/billing/budgets --hostname github.com
    api organizations/acme-org/settings/billing/usage?year=2026&month=12 --hostname github.com
    No budget figures: no gate mirror is set, no Actions budget stops usage, or the billing read failed (it needs `gh auth refresh -s admin:org`)
    0

### Call 5

Command:
    grep -n "def budget_of" -A45 tests/remote_gate.py | head -90; grep -n "def usage_of" -A40 tests/remote_gate.py | head -60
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

### Call 6

Command:
    S=$(ls -dt /var/folders/*/*/T/tmp.* 2>/dev/null | head -1); echo $S; W=<path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out; sed -i '' 's/actions_linux/Actions/' $S/bin/gh && cd $S/repo && export FAKE_LOG=$S/log && PATH=$S/bin:$PATH uv run --quiet --project $W python $W/tests/remote_gate.py budget --fresh; echo exit $?; PATH=$S/bin:$PATH uv run --quiet --project $W python $W/tests/remote_gate.py budget | grep -ci acme
Exit: 0
Output:
    <tmp>/tmp.6LvgouOwjC
    left: $5.00
    rate a day: $10.00
    runs out: 2026-12-27
    resets: 2027-01-01
    warn: yes
    SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 0.5 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $50 would carry it there
    exit 0
    0

