# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9229b07a-7b39-4b93-981a-a0ba38811527
Task: review

### Call 1

Command:
    cd .sdlc/work/575-remote-runs-when-it-pays && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30; cat checks.md; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    > reads each section's name, that line and that block, nothing else.

    ## No new switch

    R11: the rule adds no key, threshold or factor; `REMOTE_PAIRS` keeps its three remote keys, and
    `sdlc.py`'s `DEFAULTS` (where every `[commands]` key is declared) and `defaults/` are as they were,
    which only a deliberate edit could change.

    ```sh
    test "$(sed -n '/^REMOTE_PAIRS = {/,/^}/p' plugins/factory/scripts/factory.py | grep -c '_remote", ')" = 3 && git diff --quiet "$SDLC_BASE" -- scripts/sdlc.py defaults && ! git grep -nqE '(accept_remote|remote_factor|remote_threshold|remote
    ```

    ## The docs say when a remote pays

    R12: each doc that said a remote runs first says it runs first only when it pays, and REFERENCE.md
    states the host's `SDLC-REMOTE-CHECK:` contract; only a deliberate rewording could drop one.

    ```sh
    test "$(grep -c 'first when it pays; exit 75' docs/REFERENCE.md)" = 3 && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'runs first wherever `round_check` would when it pays' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Ea
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/575-remote-runs-when-it-pays && git status --short | head; SDLC_CPUS=${SDLC_CPUS:-2}; uv run --group dev pytest -q -n 2 tests/test_factory_gate.py tests/test_remote_gate.py tests/test_machine.py -k "weighed or pays or short_step or long_step or too_few or local_figure or overhead or check_time or kept_here or nothing_is_weighed or check_runs_here or records_its_seconds or ignores_the_new" 2>&1 | tail -15
Exit: 0
Output:
     M .sdlc/SDLC.md
     M .sdlc/config.toml
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/machine_pool.py
     M tests/remote_gate.py
     M tests/test_factory_gate.py
     M tests/test_machine.py
    bringing up nodes...
    bringing up nodes...

    .............................................                            [100%]
    45 passed in 9.43s

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/575-remote-runs-when-it-pays && grep -n 'first when it pays; exit 75' docs/REFERENCE.md | wc -l; grep -n '^REMOTE_PAYS' plugins/factory/scripts/factory.py; sed -n '/^REMOTE_PAIRS = {/,/^}/p' plugins/factory/scripts/factory.py; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) -- scripts/sdlc.py defaults | tail -2
    for p in 'runs first wherever `round_check` would when it pays' 'Each remote runs first only when it pays' 'without it the remote has no overhead figure and always runs first'; do tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF "$p"; done
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'A remote runs first only when it pays (575)'
    tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -cF 'Each remote runs first only when it pays (575)'
    tr -s '[:space:]' ' ' < .sdlc/SDLC.md | grep -cF 'Each remote runs first only when it pays (575)'
    grep -cF 'tried first when it pays' .sdlc/config.toml
    tr -s '[:space:]' ' ' < tests/remote_gate.py | grep -cF 'it prints `SDLC-REMOTE-CHECK: <seconds>` once'
    tr -s '[:space:]' ' ' < tests/remote_gate.py | grep -cF 'runs each remote first only when it pays'
Exit: 0
Output:
           3
    7062:REMOTE_PAYS = 2
    REMOTE_PAIRS = {
        "round": ("round_remote", "round_check"),
        "land": ("land_remote", "check"),
        "bisect": ("bisect_remote", "bisect_check"),
    }
    1
    1
    1
    1
    1
    1
    1
    1
    1

