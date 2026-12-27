# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cdf7b5de-b3c1-4c96-b254-44f4508bd94c
Task: patch

### Call 1

Command:
    sed -n 332,337p AGENTS.md; sed -n 1982,1986p plugins/factory/README.md; sed -n 17,21p plugins/factory/scripts/landing.py
Exit: 0
Output:
    Write; only the builder and the resolver edit, no agent commits, and no agent but the builder runs
    `checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent` is the one place it
    runs a `claude` session, a change's, a seed's spec draft's (`cmd_seed_spec()`) or autopilot's
    (`cmd_autopilot_agent()`), each through `_claude()`; the only other runs the read-only
    `claude --version` and `sweep`'s `claude agents --json` (`live_sessions()`), and `_run_check()`
    the one place it runs a host's command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]`
    change opened from it after (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    (`agent`, the one place it runs `claude` for a session, a seed's spec draft and autopilot's
    included, each through `_claude()`); an approved spec draft copied into `spec.md` byte for
    byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    also calls stays there, and one only `train.py` or `patch_round.py` calls goes there. So
    `factory.py` keeps `agent` (the landing tasks included, the one place the factory runs `claude`, a
    seed's spec draft, `cmd_seed_spec()`, and autopilot's, `cmd_autopilot_agent()`, among them, each
    through `_claude()`), `gate` and `check` (`_run_check()`, the one function that runs a host's check
    and build; the host's other commands are `open-seed`'s worktree setup, `_run_setup()`, and

### Call 2

Command:
    sed -n 1983,1987p plugins/factory/README.md; git grep -n "one place.*runs .claude\|one place it runs .claude\|one place the factory runs" -- AGENTS.md docs README.md plugins
Exit: 0
Output:
    session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    (`agent`: a session runs only through `_claude()`, reached from `agent`, which calls
    `cmd_seed_spec()` for a seed's spec draft and `cmd_autopilot_agent()` for autopilot's sessions); an approved spec draft copied into `spec.md` byte for
    byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    `agent` runs first); the changes ready to land and their order (`ready`); each change at `stage:

### Call 3

Command:
    sed -n 17,25p plugins/factory/scripts/landing.py; sed -n 1983,1988p plugins/factory/README.md; sed -n 333,336p AGENTS.md
Exit: 0
Output:
    also calls stays there, and one only `train.py` or `patch_round.py` calls goes there. So
    `factory.py` keeps `agent` (the landing tasks included: the factory runs a `claude` session only
    through `_claude()`, reached from `agent`, which calls `cmd_seed_spec()` for a seed's spec draft
    and `cmd_autopilot_agent()` for autopilot's sessions), `gate` and `check` (`_run_check()`, the one
    function that runs a host's check and build; the host's other commands are `open-seed`'s worktree setup, `_run_setup()`, and
    `shots()`'s `[ui] serve` and `[ui] shoot`), the landing-step record (`_record_land()`,
    `read_land_step()`, which the board's copies follow) and the review's depth. A constant moves only
    when it is named or its whole commented block moves.

    session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    (`agent`: a session runs only through `_claude()`, reached from `agent`, which calls
    `cmd_seed_spec()` for a seed's spec draft and `cmd_autopilot_agent()` for autopilot's sessions);
    an approved spec draft copied into `spec.md` byte for byte (`write-spec`); the screenshots a UI review reads, from `[ui]`'s own commands (`shots`, which
    `agent` runs first); the changes ready to land and their order (`ready`); each change at `stage:
    build`, the step its supervisor owes it, whether anything runs on it and whether it is stalled
    `checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py` runs a `claude` session
    only through `_claude()`, reached from `agent`, which calls `cmd_seed_spec()` for a seed's spec
    draft and `cmd_autopilot_agent()` for autopilot's sessions; the only other runs the read-only
    `claude --version` and `sweep`'s `claude agents --json` (`live_sessions()`), and `_run_check()`

### Call 4

Command:
    awk 'length>100{print FILENAME": "FNR}' plugins/factory/scripts/landing.py | head -3; awk 'NR>=1980 && NR<=1992 && length>100{print FNR}' plugins/factory/README.md; sed -n 20,25p plugins/factory/scripts/landing.py; sed -n 1985,1989p plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/scripts/landing.py: 22
    plugins/factory/scripts/landing.py: 531
    plugins/factory/scripts/landing.py: 4184
    1980
    1987
    and `cmd_autopilot_agent()` for autopilot's sessions), `gate` and `check` (`_run_check()`, the one
    function that runs a host's check and build; the host's other commands are `open-seed`'s
    worktree setup, `_run_setup()`, and `shots()`'s `[ui] serve` and `[ui] shoot`), the landing-step record (`_record_land()`,
    `read_land_step()`, which the board's copies follow) and the review's depth. A constant moves only
    when it is named or its whole commented block moves.

    `cmd_seed_spec()` for a seed's spec draft and `cmd_autopilot_agent()` for autopilot's sessions);
    an approved spec draft copied into `spec.md` byte for byte (`write-spec`); the screenshots a UI
    review reads, from `[ui]`'s own commands (`shots`, which `agent` runs first); the changes ready to land and their order (`ready`); each change at `stage:
    build`, the step its supervisor owes it, whether anything runs on it and whether it is stalled
    (`sweep`, read-only, from `runs/owed.md` and the busy locks, which the build skill reads after a

### Call 5

Command:
    sed -n 1980,1990p plugins/factory/README.md | awk '{print length": "$0}'; sed -n 15,25p plugins/factory/scripts/landing.py
Exit: 0
Output:
    96: `resolve`); a seed's private draft folder before its yes (`seed`, and `seed --discard`), and the
    92: change opened from it after (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    99: session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    84: (`agent`: a session runs only through `_claude()`, reached from `agent`, which calls
    96: `cmd_seed_spec()` for a seed's spec draft and `cmd_autopilot_agent()` for autopilot's sessions);
    95: an approved spec draft copied into `spec.md` byte for byte (`write-spec`); the screenshots a UI
    95: review reads, from `[ui]`'s own commands (`shots`, which `agent` runs first); the changes ready
    152: to land and their order (`ready`); each change at `stage: build`, the step its supervisor owes it, whether anything runs on it and whether it is stalled
    96: (`sweep`, read-only, from `runs/owed.md` and the busy locks, which the build skill reads after a
    95: context summary), and beside them each change's live agent session, its `runs/<agent>.sessions`
    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is one of those commands, or when only code here calls it; anything `factory.py`
    also calls stays there, and one only `train.py` or `patch_round.py` calls goes there. So
    `factory.py` keeps `agent` (the landing tasks included: the factory runs a `claude` session only
    through `_claude()`, reached from `agent`, which calls `cmd_seed_spec()` for a seed's spec draft
    and `cmd_autopilot_agent()` for autopilot's sessions), `gate` and `check` (`_run_check()`, the one
    function that runs a host's check and build; the host's other commands are `open-seed`'s
    worktree setup, `_run_setup()`, and `shots()`'s `[ui] serve` and `[ui] shoot`), the landing-step
    record (`_record_land()`, `read_land_step()`, which the board's copies follow) and the review's
    depth. A constant moves only when it is named or its whole commented block moves.

### Call 6

Command:
    sed -n 1987,1990p plugins/factory/README.md | awk '{print length}'; git grep -n "one place it runs .claude\|one place the factory runs .claude\|agent. is the one place" -- AGENTS.md docs README.md plugins
Exit: 0
Output:
    95
    94
    154
    95

### Call 7

Command:
    sed -n 1983,1992p plugins/factory/README.md
Exit: 0
Output:
    session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    (`agent`: a session runs only through `_claude()`, reached from `agent`, which calls
    `cmd_seed_spec()` for a seed's spec draft and `cmd_autopilot_agent()` for autopilot's sessions);
    an approved spec draft copied into `spec.md` byte for byte (`write-spec`); the screenshots a UI
    review reads, from `[ui]`'s own commands (`shots`, which `agent` runs first); the changes ready
    to land and their order (`ready`); each change at `stage: build`, the step its supervisor owes
    it, whether anything runs on it and whether it is stalled (`sweep`, read-only, from
    `runs/owed.md` and the busy locks, which the build skill reads after a context summary), and beside them each change's live agent session, its `runs/<agent>.sessions`
    newest id matched in one `claude agents --json` a sweep, and a `disagree` line where the lock and
    the session differ, shown and never a vote; the landing's batch, its

### Call 8

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py
Exit: 0
Output:
    All checks passed!

### Call 9

Command:
    ! git grep -n "the one place it runs .claude\|the one place the factory runs .claude" -- AGENTS.md plugins/factory/README.md plugins/factory/scripts/landing.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 636
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/636-unseen-cases-under-their-head/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    636-unseen-cases-under-their-head: the remote gate warns: the gate mirror's Actions budget runs out in about 0.1 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

