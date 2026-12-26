# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c3249e7a-2735-4d3e-aef0-94fa73e762fe
Task: land-review

### Call 1

Command:
    ls .sdlc/work/579-agents-md-map-of-pointers .sdlc/work/579-agents-md-map-of-pointers/build; git diff --stat 59a11c2a4cae116403107c20a7e020610c4e3a44...HEAD; cat .sdlc/work/579-agents-md-map-of-pointers/intent.md; cat .sdlc/work/579-agents-md-map-of-pointers/checks.md
Exit: 0
Output:
    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The Architecture section runs to about 300 lines, no block over 20

    The suite's own cap stays at 400 lines and 30 a block, so only putting the cut detail back could
    fail this.

    ```sh
    arch() { awk '/^## Architecture$/{f=1} /^## Invariants the tests enforce$/{f=0} f' "$1"; }
    lines=$(arch AGENTS.md | wc -l)
    longest=$(arch AGENTS.md | awk 'BEGIN{RS="";FS="\n"} {if (NF > m) m = NF} END {print m}')
    test "$lines" -le 310 && test "$longest" -le 20
    ```

### Call 2

Command:
    arch() { awk '/^## Architecture$/{f=1} /^## Invariants the tests enforce$/{f=0} f' "$1"; }; arch AGENTS.md | wc -l; arch AGENTS.md | awk 'BEGIN{RS="";FS="\n"} {if (NF > m) m = NF} END {print m}'; git diff 59a11c2a4cae...HEAD -- scripts plugins | head -250; cat .sdlc/work/579-agents-md-map-of-pointers/build/round-1.gate.md | head -30
Exit: 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 479.6s, ended 2026-12-26T00:47:01Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: e5cb8fc742bf83534e7baec6704540393f52fcb2
    Changed: cae55610adfeb355db3fd6fc8041d6c4181783b5715c3fd0cd1cbca8f33ed17d
    Remote: round_remote
    Build: 31d9ec718f0c65d9
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python

### Call 3

Command:
    head -12 .sdlc/work/579-agents-md-map-of-pointers/build/land-1.gate.md; uv run --group dev pytest -q -n 2 tests/test_feature_map.py tests/test_modules.py tests/test_host_cases.py tests/test_factory_docs.py -k "agents or map or modules or cases or docs" 2>&1 | tail -5
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --remote
    Remote: land_remote
    Build: 0baf3cd08124ec41
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 476.6
    Waited: 0.0
    ........................................................................ [ 43%]
    ........................................................................ [ 65%]
    ........................................................................ [ 87%]
    ..........................................                               [100%]
    330 passed in 25.12s

