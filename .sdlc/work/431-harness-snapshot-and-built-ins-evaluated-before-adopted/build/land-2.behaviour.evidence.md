# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0122346e-74df-4c37-8a5c-86f9ad7873c5
Task: land-review

### Call 1

Command:
    git diff --stat c2b376a84c1ce961a20b71312bc751fcf51f670c...HEAD && ls .sdlc/work/431-*/ .sdlc/work/431-*/build | head -50
Exit: 0
Output:
    runs
    spec.md

    .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/build:
    land-1.evidence.md
    land-1.gate.md
    land-1.md
    land-2.ask.md
    land-2.evidence.md
    land-2.fixed
    land-2.gate.md
    land-2.md
    land-2.untracked
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.directed.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    grep -n "def _names\|def _kind_names\|_names(\|_kind_names(" scripts/retro.py; git diff c2b376a84c1ce961a20b71312bc751fcf51f670c...HEAD -- .sdlc/setup.json; head -30 .sdlc/work/431-*/build/land-2.gate.md
Exit: 0
Output:
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs

### Call 3

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | tail -5
Exit: 0
Output:
            ]
          }
        }
      }
    }

### Call 4

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_bugs.py tests/test_retro.py tests/test_harness.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 59%]
    ........................................................................ [ 74%]
    ........................................................................ [ 89%]
    ..................................................                       [100%]
    482 passed in 295.62s (0:04:55)

### Call 5

Command:
    cat .sdlc/work/431-*/checks.md; uv run --quiet --script scripts/sdlc.py drift 2>&1 | grep -i -E "pending|drift|breaking" | head
Exit: 0
Output:
    f=guide/process.md && tr -s '[:space:]' ' ' < "$f" | grep -qF '**What Claude Code adds.**' && tr -s '[:space:]' ' ' < "$f" | grep -qF '**Adopt** when the built-in passes' && tr -s '[:space:]' ' ' < "$f" | grep -qF '**Wrap** when it passes b
    ```

    ## The docs name harness

    REFERENCE's *Retrospectives* paragraphs on `harness` and the two feature-map entries are prose;
    only a revert would remove them (R17).

    ```sh
    r=docs/REFERENCE.md && tr -s '[:space:]' ' ' < "$r" | grep -qF "**What Claude Code offers: \`sdlc.py harness\`.**" && tr -s '[:space:]' ' ' < "$r" | grep -qF 'sdlc.py harness --probe' && tr -s '[:space:]' ' ' < "$r" | grep -qF '.sdlc/report
    ```

    ## The first overlaps are marked

    The first markers sit on the features' own lines; only a revert would take one off (R18).

    ```sh
    f=docs/FEATURES.md && grep -F -- '- **`/sdlc:ship`**:' "$f" | grep -qF 'Overlaps: `command:code-review` (unevaluated), `command:ship` (unevaluated), `command:steward` (unevaluated). Specified:' && grep -F -- '- **`ship-security`**:' "$f" |
    ```
      "breaking": [],

