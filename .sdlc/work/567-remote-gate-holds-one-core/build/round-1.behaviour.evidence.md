# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f2bb89b7-cc96-4fff-85d6-ee57fbb06c46
Task: review

### Call 1

Command:
    cd .sdlc/work/567-remote-gate-holds-one-core && ls -R . | head -50 && cat intent.md && cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:intent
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
    c87d4217 File 2026-12-25-15
    10420a6b Close 565-remote-round-gate
    97f27ac7 Run the build-round gate on GitHub Actions, off this machine
    72dc50e2 Close 566-size-commands-by-kind
    41bcfed1 Size each agent command by its own kind, not one shared estimate

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/567-remote-gate-holds-one-core && git status --short | head -30; sed -n 1,400p .sdlc/work/567-remote-gate-holds-one-core/spec.md | head -150; cat .sdlc/work/567-remote-gate-holds-one-core/decisions.md | head -30
Exit: 0
Output:
    - `tests/remote_gate.py run` already speaks the needed contract: 0 green, 1 red, 75 couldn't run.
      Today `check.sh` turns its 75 into a local `--round` run inside the same reservation.
    - An agent-kind step locks only the top `slots - gate_weight + 1` slots (`slot_range()`), takes no
      gate turn, and weighs 1.

    **The key.** `[commands] round_remote` is the round gate run somewhere else. Its contract, said
    in REFERENCE.md: it checks what `round_check` checks, exits 0 or non-zero as a verdict, and exits
    75 when it couldn't run, after which the factory runs `round_check` on this machine. It is read
    only where `round_check` would run, so on its own it does nothing. 75 is fixed, as
    `COMMAND_BUSY_EXIT` is, and is not a key.

    **The gate step.** In `_gate_step()`, once `_round_command()` or `_patch_command()` has returned
    scope `round`, the step looks up `remote = _base_command(root, base, "round_remote")`. With none,
    everything runs as now. With one:

    1. Enter `machine_slots(root, machine, change, "agent", level, step="remote-gate",
    # Decisions

    - [ ] D1 (builder round 1, finding): This change's own round gates still read the base branch's config, `round_check = "./check.sh --round --remote"` with no `round_remote`, but run this worktree's `check.sh`, which now hands 75 back. So if
    - [ ] D2 (builder round 1, finding): Until this change lands, its own round gates will fail outright if the mirror can't run. They read the base branch's config, which still says `round_check = "./check.sh --round --remote"` and has no `rou

### Call 3

Command:
    echo "cpus=$SDLC_CPUS"; uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_factory_gate.py tests/test_remote_gate.py tests/test_round_gate.py -k "remote or fallback" 2>&1 | tail -15; uv run --group dev pytest -q tests/test_train.py::test_a_remote_round_pass_is_reusable tests/test_config_resolution.py::test_round_remote_is_a_commands_key 2>&1 | tail -5
    grep -n 'round_check\|round_remote' .sdlc/config.toml; grep -c . .sdlc/config.toml
Exit: 0
Output:
    cpus=1
    bringing up nodes...
    bringing up nodes...

    ...........................................................              [100%]
    59 passed in 69.98s (0:01:09)
    ..                                                                       [100%]
    2 passed in 6.53s
    10:# (tests/round_gate.py). `round_remote` runs first, on GitHub Actions on the private gate mirror
    14:# `round_check` here, on a gate's share. No `land_rest`: a round attempt may have run most of the
    16:round_check = "./check.sh --round"
    17:round_remote = "./check.sh --round --remote"
    89

### Call 4

Command:
    grep -qx 'round_check = "./check.sh --round"' .sdlc/config.toml && grep -qF "# \`round_check\` here, on a gate's share" .sdlc/config.toml && echo c15ok; grep -n "^round_remote = " docs/REFERENCE.md; for f in docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md .sdlc/SDLC.md; do for t in round_remote 75 "gate's share"; do tr -s '[:space:]' ' ' < $f | grep -qF "$t" || echo "$f lacks $t"; done; done; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "round's \`[commands] round_remote\` with an agent's share" && echo c16tail; grep -n "remote" check.sh | head -20
Exit: 75
Output:
    567-remote-gate-holds-one-core: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 5

Command:
    grep -qx 'round_check = "./check.sh --round"' .sdlc/config.toml && grep -qF "# \`round_check\` here, on a gate's share" .sdlc/config.toml && echo c15ok; grep -n "^round_remote = " docs/REFERENCE.md; for f in docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md .sdlc/SDLC.md; do for t in round_remote 75 "gate's share"; do tr -s '[:space:]' ' ' < $f | grep -qF "$t" || echo "$f lacks $t"; done; done; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "round's \`[commands] round_remote\` with an agent's share" && echo c16tail; grep -n "remote" check.sh | head -20
Exit: 0
Output:
    c15ok
    32:round_remote = "make quick-remote"          # round_check run elsewhere, tried first; exit 75 runs round_check here
    c16tail
    8:# runs here or, with `--remote` below, on GitHub Actions: the same
    20:# `--round --remote` is the round gate run on GitHub Actions on the private gate mirror (565),
    21:# this repo's `[commands] round_remote` (567): `tests/remote_gate.py run` runs the lint, the
    23:# other exit is this one's, run nothing after it: 75 (the remote couldn't run) hands the round
    30:remote=false
    36:  2:--round:--remote) round=(--round); remote=true ;;
    37:  *) echo "usage: ./check.sh [--round [--remote] | --rest | --failed]" >&2; exit 2 ;;
    65:if [ "$remote" = true ]; then
    67:  uv run --quiet --group dev python tests/remote_gate.py run || status=$?
    70:    # The remote couldn't run: handed back, so the local round gate never runs inside the one
    71:    # slot the remote held (567). The factory then runs `round_check`, `./check.sh --round`.

