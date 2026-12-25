# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5bcfb9a9-706e-4793-b372-1ad25a363a89
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/577-remote-check-books-remote-cores/.sdlc/work/577-remote-check-books-remote-cores && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -10
Exit: 0
Output:
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 9f2a4a28bef1d588b3851f439c3f744b7c3a8a33
    Changed: e4bcf01d2ab2ad238571a132b1e4b983516138f401f5f571ce7376845e61e418
    Remote: round_remote
    Build: cb480c91e3e57b20
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    e142f00b Close 574-short-runs-teach-history
    16562ca5 A short run that ran teaches the machine history
    b9458e17 Close 572-landing-gate-runs-remote

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/577-remote-check-books-remote-cores && git status --short | head; git diff HEAD --stat | tail -8; git diff HEAD -- plugins/factory/scripts | head -300
Exit: 0
Output:
    -                        root, machine, change, level, record, size=command_kind(command)
    +                        root, machine, change, level, record, size=size
                         ))  # fmt: skip
                     finally:
                         sink.close()
    diff --git a/plugins/factory/scripts/machine_pool.py b/plugins/factory/scripts/machine_pool.py
    index 9ef0d9a0..1cedc85e 100644
    --- a/plugins/factory/scripts/machine_pool.py
    +++ b/plugins/factory/scripts/machine_pool.py
    @@ -841,7 +841,9 @@ def measured_cores(rows: list, step: str, level: str, size: str | None = None) -
         whose cores read (`_row_cores()`), the last `HISTORY_ROWS`, and their `HISTORY_PERCENTILE`th
         percentile by nearest rank; None with fewer than `HISTORY_MIN`. Pure. An agent's command of a
         `size` (566) reads only rows of that size, but a `suite` also reads the rows with none, the
    -    ones written before commands had sizes, so it keeps their conservative measure."""
    +    ones written before commands had sizes, so it keeps their conservative measure. No other
    +    size's rows enter a `suite`'s: a `remote` one's (577), a check run off this machine, never
    +    pull the local suite's measure down."""
         sizes = {size, None} if size in (None, "suite") else {size}
         found = []
         for row in rows:

### Call 3

Command:
    git diff HEAD -- tests | grep '^+def test'; grep -n "round_remote" plugins/factory/scripts/factory.py | head -20; uv run --group dev pytest -q -n 2 tests/test_machine.py tests/test_factory_gate.py -k "remote or kind or measured or fallback" 2>&1 | tail -8
    python3 - <<'E'
    import importlib.util,sys
    sys.path.insert(0,'plugins/factory/scripts')
    E
Exit: 0
Output:
    5850:    check` as it is now (its `round_remote`, for a row of scope `round`, 571), with no round gate
    5862:    # 571: a check run off this machine first stands only on the base branch's `round_remote`.
    5863:    key = "round_remote" if row.get("scope") == "round" else "check"
    5892:    `Changed:` digest for a row `round_remote` decided (571), with a `From: check` line in
    6846:    the base branch names one, `[commands] round_remote` (567), as `land_remote` before a landing's
    6904:    """`check`'s first try where the base branch names `round_remote` beside `round_check` (571):
    6925:        print(f"{folder.name}: [commands] round_remote couldn't run (exit {REMOTE_FALLBACK_EXIT}), "
    6954:    round gate would run `round_check` and the base branch names `round_remote`, that runs first
    6972:    remote = _base_command(root, base, "round_remote") if scope == "round" else None
    7044:    "round": ("round_remote", "round_check"),
    7312:    `check`). Where the base branch also names `[commands] round_remote`, the round check run off
    7326:    `round_remote` (`REMOTE_PAIRS`, 572), the 75 falling back to the local key's command; an
    9707:    `remote`, the base branch naming `round_remote`, is set; else `small`. Pure."""
    9769:        size = command_kind(command, remote=_round_remote(root))
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 54%]
    ............................................................             [100%]
    132 passed in 14.89s

### Call 4

Command:
    sed -n 6950,6985p plugins/factory/scripts/factory.py; grep -n "_round_scope\|def _check_scope" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
        cfg = load_config(root)[0]
        catch = cfg["park"]["exit"] is not None
        machine = cfg["machine"]
        cpus = machine_pool.machine_share(machine["gate_weight"], machine["slots"])
        # 571: where a round gate would run `round_check` off this machine first, so does `check`.
        _, scope, _, extra = _round_command(root, base, command)
        remote = _base_command(root, base, "round_remote") if scope == "round" else None
        if remote is not None:
            decided = _remote_check(root, folder, base, remote, extra, cfg)
            if decided is not None:
                return decided
        try:
            with machine_pool.machine_slots(
                root,
                machine,
                folder.name,
                "gate",
                "normal",
                machine_pool.held_weight(),
                step="check",

