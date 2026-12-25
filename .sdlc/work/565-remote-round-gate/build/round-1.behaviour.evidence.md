# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 12a4a3d9-e19f-4074-bfcd-3f0e55d3d25d
Task: review

### Call 1

Command:
    cd .sdlc/work/565-remote-round-gate && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md; cat build/round-1.gate.md | head -40
Exit: 0
Output:
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
          ❯ agents: sdlc:ux

        Hosts not read for: hooks (1), skills (18)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/565-remote-round-gate && sed -n 150,400p .sdlc/work/565-remote-round-gate/spec.md; git status --short | head -30; cat .sdlc/work/565-remote-round-gate/build/round-1.md | head -60
Exit: 0
Output:
    Every break was put back with Edit and its test rerun green.

    **Tests run:**
    - The named files (`test_remote_gate`, `test_round_gate`, `test_ci`, `test_windows`, `test_nothing_local`, `test_defaults`): 554 passed.
    - The portable subset of the new tests and `test_ci`: 10 passed.
    - `test_round_gate` alone: 39 passed.
    - Lint, the format check and the four acceptance checks passed.

    **Docs searches:**
    - The search for places that restate the gate's forms finds only `docs/CONTRIBUTING.md`, `.sdlc/SDLC.md` and AGENTS.md's mention of CI's Windows job, which needs no change.
    - Every place that mentions `land_rest` now says this repo no longer sets it.

    ## Changes to `plan.md`
    `plan.md` now lists where the build departs from the spec's Design:
    - **Ruff steps:** they run on every shard and do their work behind a shard-1 shell guard. A step-level `if:` would leave them `skipped`, and R11 passes a run only when every step succeeded.
    - **`verdict()`:** it also requires each job to have run its `pytest` step.
    - **The `changed` input:** each trigger path is kept once.
    - **Redaction:** it also replaces `<name>/<name>`, the tail of the runner's checkout path. I couldn't write the full `/home/<name>/...` path, because the repo's no-local-paths scan reads it as a home directory.
    - **Unexpected errors:** a helper exception it doesn't expect exits 75, not red.

### Call 3

Command:
    git config --get gate.mirror; before=$(git status --porcelain=v1 -uall | md5); uv run --quiet --group dev python tests/remote_gate.py run; echo exit=$?; after=$(git status --porcelain=v1 -uall | md5); [ "$before" = "$after" ] && echo tree-same; for a in --remote "--rest --remote" "--remote --round"; do ./check.sh $a; echo "$a exit=$?"; done; cat .github/workflows/gate.yml | head -80; git diff .sdlc/config.toml
Exit: 0
Output:
    --- a/.sdlc/config.toml
    +++ b/.sdlc/config.toml
    @@ -7,11 +7,12 @@
     check = "./check.sh"
     # A factory build round's gate: the same steps, leaving out the slow scratch-repo tests of
     # test_train.py, test_land.py and test_retro.py unless the round touches their code
    -# (tests/round_gate.py). A landing runs `check`, or, for a change alone on the base whose round
    -# gate passed on the tree that lands, `land_rest`, the tests that round left out, so nothing lands
    -# without `check` in all on its tree.
    -round_check = "./check.sh --round"
    -land_rest = "./check.sh --rest"
    +# (tests/round_gate.py), run on GitHub Actions on the private gate mirror the clone's
    +# `git config gate.mirror` names: the lint, the format check and pytest there, across four
    +# shards, and the validates here. With no mirror set, or a remote that can't run, the round gate
    +# runs here instead (tests/remote_gate.py). No `land_rest`: a round attempt ran most of the suite
    +# on Linux alone, so every landing runs `check` in full on this machine.
    +round_check = "./check.sh --round --remote"

     [docs]
     # The invariants live in AGENTS.md under "Invariants the tests enforce". The root CLAUDE.md only

### Call 4

Command:
    SDLC_CPUS=${SDLC_CPUS:-2} uv run --quiet --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_remote_gate.py 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................................                                        [100%]
    33 passed in 136.80s (0:02:16)

### Call 5

Command:
    for f in docs/CONTRIBUTING.md .sdlc/SDLC.md; do echo $f; grep -cF 'gate.mirror' $f; grep -cF -- '--remote' $f; done; grep -nF '### The round gate off this machine' docs/CONTRIBUTING.md; grep -nF './check.sh --round --remote ' docs/CONTRIBUTING.md; tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -oF "Protect the mirror's"; tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -oF 'never skips'; sed -n '/^#### Checks only a person runs/,/^### /p' .sdlc/SDLC.md | grep -cF gate.mirror; sed -n '/^## Design philosophy/,/^## Layout/p' docs/CONTRIBUTING.md | head -4; git diff --name-only HEAD -- scripts skills agents hooks plugins guide defaults templates .github/workflows/check.yml
Exit: 75
Output:
    565-remote-round-gate: the machine's slots stayed short for 303s, so the command didn't run

### Call 6

Command:
    for f in docs/CONTRIBUTING.md .sdlc/SDLC.md; do echo $f; grep -cF 'gate.mirror' $f; grep -cF -- '--remote' $f; done; grep -nF '### The round gate off this machine' docs/CONTRIBUTING.md; grep -nF './check.sh --round --remote ' docs/CONTRIBUTING.md; tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -oF "Protect the mirror's"; tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -oF 'never skips'; sed -n '/^#### Checks only a person runs/,/^### /p' .sdlc/SDLC.md | grep -cF gate.mirror; sed -n '/^## Design philosophy/,/^## Layout/p' docs/CONTRIBUTING.md | head -4; git diff --name-only HEAD -- scripts skills agents hooks plugins guide defaults templates .github/workflows/check.yml
Exit: 0
Output:
    docs/CONTRIBUTING.md
    3
    4
    .sdlc/SDLC.md
    3
    2
    163:### The round gate off this machine
    81:./check.sh --round --remote                   # this repo's round_check: that gate on GitHub Actions, the validates here
    Protect the mirror's
    never skips
    2
    ## Design philosophy

    The *Principles* in [`.sdlc/PRODUCT.md`](../.sdlc/PRODUCT.md) are the rules every change here is
    held to, and they are said there alone. What follows is how this repo's code keeps them.

