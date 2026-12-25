# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 10410d6d-d48d-42ce-8ae6-5ea2a7b47e98
Task: land-review

### Call 1

Command:
    git diff --stat 72dc50e29df626c1415e7516f33cf21781fc1f6f...HEAD && cat .sdlc/work/565-remote-round-gate/intent.md && ls .sdlc/work/565-remote-round-gate .sdlc/work/565-remote-round-gate/build; cat .sdlc/work/565-remote-round-gate/checks.md
Exit: 0
Output:
    ```sh
    sed -n '/^## Design philosophy/,/^## Layout/p' docs/CONTRIBUTING.md | head -4 | tr -s '[:space:]' ' ' | grep -q 'Principles.*\.sdlc/PRODUCT\.md'
    ```

    ## Nothing in the plugin changes

    R21: the change's diff from where it began touches none of the plugin's code or shipped docs.

    ```sh
    test -z "$(git diff --name-only "$SDLC_BASE" -- scripts skills agents hooks plugins guide defaults templates .github/workflows/check.yml)" && test -z "$(git ls-files --others --exclude-standard -- scripts skills agents hooks plugins guide d
    ```

    ## The remote gate's helper gets the deep review

    D1: a path in `[review] sensitive`, which only an edit back could remove.

    ```sh
    uv run --quiet --group dev python -c 'import sys, tomllib; listed = tomllib.load(open(".sdlc/config.toml", "rb"))["review"]["sensitive"]; sys.exit(0 if "tests/remote_gate.py" in listed else 1)'
    ```

### Call 2

Command:
    head -30 .sdlc/work/565-remote-round-gate/build/round-2.gate.md; cat .sdlc/work/565-remote-round-gate/build/land-2.gate.md | head -20; git config --get gate.mirror; grep -n round_check -B2 -A3 .sdlc/config.toml; grep -n land_rest .sdlc/config.toml; SDLC_CPUS=2 timeout 600 uv run --group dev pytest tests/test_remote_gate.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
    13-# runs here instead (tests/remote_gate.py). No `land_rest`: a round attempt ran most of the suite
    14-# on Linux alone, so every landing runs `check` in full on this machine.
    15:round_check = "./check.sh --round --remote"
    16-# A bisected prefix of a landing train whose tip's `check` was red: the tests that failed there,
    17-# when the red record names them, else the whole check (tests/failed_gate.py). Its pass only
    18-# settles the bisect: the tip, and whatever lands, is still gated by `check`.
    13:# runs here instead (tests/remote_gate.py). No `land_rest`: a round attempt ran most of the suite
    bringing up nodes...
    bringing up nodes...

    ....................................                                     [100%]
    36 passed in 12.90s

### Call 3

Command:
    grep -c 'gate.mirror' docs/CONTRIBUTING.md .sdlc/SDLC.md; grep -n '^### The round gate off\|Protect the mirror\|never skips\|round --remote ' docs/CONTRIBUTING.md | head; grep -n '^#### Checks only' .sdlc/SDLC.md; sed -n '/^## Design philosophy/,/^## Layout/p' docs/CONTRIBUTING.md | head -4; grep -n 'remote_gate' .sdlc/config.toml; git diff --name-only 72dc50e...HEAD -- scripts skills agents hooks plugins guide defaults templates .github/workflows/check.yml
Exit: 0
Output:
    docs/CONTRIBUTING.md:4
    .sdlc/SDLC.md:3
    81:./check.sh --round --remote                   # this repo's round_check: that gate on GitHub Actions, the validates here
    168:### The round gate off this machine
    201:2. **Protect the mirror's `main`:** a branch rule that refuses force pushes and deletions, so the
    81:#### Checks only a person runs
    ## Design philosophy

    The *Principles* in [`.sdlc/PRODUCT.md`](../.sdlc/PRODUCT.md) are the rules every change here is
    held to, and they are said there alone. What follows is how this repo's code keeps them.
    13:# runs here instead (tests/remote_gate.py). No `land_rest`: a round attempt ran most of the suite
    50:  "tests/remote_gate.py",

### Call 4

Command:
    tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -c 'never skips'; sed -n '/^#### Checks only a person runs/,/^### /p' .sdlc/SDLC.md | grep -c 'gate.mirror'; grep -c -- '--remote' docs/CONTRIBUTING.md .sdlc/SDLC.md; git config --get gate.mirror || echo unset
Exit: 0
Output:
    1
    2
    docs/CONTRIBUTING.md:4
    .sdlc/SDLC.md:2
    unset

