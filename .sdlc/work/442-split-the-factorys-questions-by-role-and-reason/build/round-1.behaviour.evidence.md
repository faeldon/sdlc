# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d04551d5-d2ec-4c1a-866b-cc576e88672f
Task: review

### Call 1

Command:
    cd .sdlc/work/442-*/ && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150
Exit: 0
Output:
    `read_ledger()` doesn't read the reason. No code in `factory.py` but the writer names `QUESTION_REASON_RE`, which is R6.

    **Core's reading.** `scripts/factory_records.py` gets copies of `QUESTION_REASON_RE` and `QUESTION_REASONS`, pinned (R11). It also gets one helper of its own, `ledger_reasons(lines) -> dict[str, str]`. For each `LEDGER_RE` line, the helper

    `autonomy_counts()` builds three `dict[str, int]`s (`asked_roles`, `asked_rounds`, `asked_reasons`) in the same loop that sorts lines into `blocking`, `defaults` and `looks`. Only these branches add to them:
    - `blocking["answered"]`;
    - `defaults["kept"]` and `defaults["changed"]`;
    - `looks["seen"]` and `looks["checked"]`.

    That is the same set retro's `asked` sums, so each split sums to it. The role is parsed with `re.fullmatch(r"(\S+) round (\d+)", source)` and `RENAMED`. A look's reason is `look`: the approver files a look from its own `- ESCALATED:` line,

    **The retro.** `_autonomy()` sums the three counts across `found` into `Counter`s and adds them under `asked` as `by_role`, `by_round` and `by_reason`, each through `_stop_order()`. `by_reason` uses the names `QUESTION_REASONS + ("other", "

    The `Autonomy` insight bundle already carries `autonomy` whole (`INSIGHT_PILLARS` paths), so the `sdlc:insight` agent sees the splits with no change. The scorecard's headline (`Questions answered per factory change`) is unchanged.

    **The nit.** In both copies of `read_instructions()`, a `line` row passes only if all of these hold:
    - `isinstance(row["words"], str)`;
    - `names` and `points` are lists;
    - every item of `names` and `points` is a `str`.

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/442-*/ && cat .sdlc/work/442-*/checks.md; cat .sdlc/work/442-*/build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: a59d7fe31dc64498
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 443.1
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish

### Call 3

Command:
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_retro.py tests/test_factory_decisions.py tests/test_supervisor.py tests/test_modules.py -k "reason or autonomy or ledger or instruction or row_of or pin or questions" 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 86%]
    ...........                                                              [100%]
    83 passed in 18.25s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/442-*/ && for f in builder reviewer-code reviewer-security reviewer-test reviewer-behaviour reviewer-ui reviewer-ux reviewer-docs; do t=$(tr -s '[:space:]' ' ' < "plugins/factory/agents/$f.md"); for s in '[blocking: spec]' '`policy`' '`scope`' '`version`' '`spec`' '- REASON:' 'decides nothing'; do printf '%s' "$t" | grep -qF -- "$s" || echo "$f lacks $s"; done; done; t=$(tr -s '[:space:]' ' ' < plugins/factory/README.md); for s in '[blocking: spec]' '- REASON: <word>' 'decides nothing'; do printf '%s' "$t" | grep -qF -- "$s" || echo "README lacks $s"; done; t=$(tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py); printf '%s' "$t" | grep -qF -- 'indented `- REASON:` line after the alternatives' || echo doc lacks; t=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md); for s in '`questions`' '`by_role`' '`by_round`' '`by_reason`' 'filed before reasons were kept'; do printf '%s' "$t" | grep -qF -- "$s" || echo "REF lacks $s"; done; echo done
Exit: 0
Output:
    done

