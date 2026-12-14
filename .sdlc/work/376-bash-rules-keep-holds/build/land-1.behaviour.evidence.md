# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0ebc69d0-d34f-4259-b14f-8c1d4a49ddd6
Task: land-review

### Call 1

Command:
    ls .sdlc/work/376-bash-rules-keep-holds .sdlc/work/376-bash-rules-keep-holds/* && git diff --stat 470cfa14f3e82bdfa6e04e9db093cb40619bb5b4...HEAD && echo "CPUS=$SDLC_CPUS"
Exit: 0
Output:
     .../376-bash-rules-keep-holds/runs/land-step.md    |    6 +
     .../runs/land-times.jsonl                          |    1 +
     .../runs/machine-use.jsonl                         |   10 +
     .../runs/machine-waits.jsonl                       |    2 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../376-bash-rules-keep-holds/runs/spec-draft.md   |  142 ++
     .../runs/spec-questions.md                         |   10 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/376-bash-rules-keep-holds/runs/step.md  |    6 +
     .sdlc/work/376-bash-rules-keep-holds/spec.md       |  142 ++
     docs/REFERENCE.md                                  |   11 +-
     plugins/factory/README.md                          |   22 +-
     plugins/factory/scripts/factory.py                 |  116 +-
     tests/fixtures/shell-prefix/permissions.json       |   43 +
     tests/test_machine.py                              |  220 ++-
     40 files changed, 3223 insertions(+), 59 deletions(-)
    CPUS=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds/.sdlc/work/376-bash-rules-keep-holds && cat intent.md spec.md checks.md decisions.md
Exit: 0
Output:
    the prose could fail it.

    ```sh
    said="Bash permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346"
    flat() { sed 's/^[[:space:]]*#[[:space:]]*//' "$1" | tr -s '[:space:]' ' '; }
    test "$(flat plugins/factory/scripts/factory.py | grep -oF "$said" | wc -l)" -ge 3 &&
    flat plugins/factory/README.md | grep -qF "$said" &&
    flat docs/REFERENCE.md | grep -qF "$said" &&
    flat plugins/factory/README.md | grep -qF 'a Bash `deny` or `ask` rule' &&
    flat docs/REFERENCE.md | grep -qF 'a Bash `deny` or `ask` rule, whatever the finding' &&
    grep -q '^RULES_MATCH = "command"$' plugins/factory/scripts/factory.py &&
    ! cat plugins/factory/scripts/factory.py plugins/factory/README.md docs/REFERENCE.md | tr -s '[:space:]' ' ' | grep -qiE "still match the (model|agent)'s own command|rules match the wrapper"
    ```
    # Decisions

    - [x] R1 (person, direction): keep deny and ask rules falling back whatever the finding, and lift only allow rules
    - [x] D1 (builder round 1, blocking): Follow the direction R1 (deny and ask rules fall back whatever the finding; only allow rules are lifted) over spec R5 (any Bash rule keeps holds on under the `command` finding)? Recommend following R1 o
      - OPTION: follow R1 over R5 — `deny` and `ask` keep binding even if a later `claude` changes how it matches; a host with a `deny` or `ask` Bash rule keeps the whole-session hold
      - OPTION: keep R5 — such hosts also get per-command holds; a later matcher change could unbind their `deny` rules until someone reruns the capture
      - WHY: it is the safer of the two for a host's `deny` rules, and only a few hosts lose per-command holds, since `/sdlc:setup` writes only `allow` rules

### Call 3

Command:
    git diff 470cfa14f3e82bdfa6e04e9db093cb40619bb5b4...HEAD -- docs plugins tests; cat .sdlc/work/376-bash-rules-keep-holds/build/land-1.gate.md
Exit: 0
Output:
     deprecated), an agent one slot, a UI reviewer two. Agents hold per command by default: an
     agent's slot is taken by each Bash call its session runs, for as long as that call runs, never by
    -the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`, so permission rules
    -still match the agent's own command; a UI reviewer's two slots cover only its screenshots. A
    +the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`. Bash permission
    +rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346, so a host's
    +Bash `allow` rules leave holds per command; a UI reviewer's two slots cover only its screenshots. A
     call's own timeout is raised by the wait for its slot, by a `PreToolUse` hook the session is
     given. Wherever per-command holds can't be relied on (Windows, a `CLAUDE_CODE_SHELL_PREFIX` of
     the host's own, in the environment or a settings file's `env`, a `mode` neither
    -`bypassPermissions` nor `auto`, a Bash permission rule in any settings file the session reads,
    -the main checkout's included, a `claude` older than 2.1.346, or one a session's audit found a
    +`bypassPermissions` nor `auto`, a settings file the session reads, the main checkout's included,
    +holding a Bash `deny` or `ask` rule, whatever the finding, or whose rules can't be known, a
    +`claude` older than 2.1.346, with a Bash `allow` rule falling back too below that version, which
    +no finding covers, or one a session's audit found a
     call running without its slot under), the session holds its slot whole, as before
     (`plugins/factory/README.md`, *Per-command slots*). A gate run by hand (`sdlc.py gate`) keeps a
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds && git diff 470cfa14f3e82bdfa6e04e9db093cb40619bb5b4...HEAD -- plugins tests/fixtures plugins/factory/README.md
Exit: 0
Output:
    +    "bypassPermissions": {
    +      "allowed": {
    +        "ran": true,
    +        "refused": false
    +      },
    +      "denied": {
    +        "ran": false,
    +        "refused": true
    +      },
    +      "asked": {
    +        "ran": false,
    +        "refused": true
    +      },
    +      "plain": {
    +        "ran": true,
    +        "refused": false
    +      }
    +    }
    +  }
    +}

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds && git diff 470cfa14f3e82bdfa6e04e9db093cb40619bb5b4...HEAD -- tests/test_machine.py; cat .sdlc/work/376-bash-rules-keep-holds/build/land-1.gate.md | head -60; tail -30 .sdlc/work/376-bash-rules-keep-holds/build/land-1.gate.md; grep -n "376\|376-bash" .sdlc/work/376-bash-rules-keep-holds/findings.md | head; cat .sdlc/work/376-bash-rules-keep-holds/reviews/round-1/behaviour.md
Exit: 0
Output:
    The end-to-end path does what the spec says, as directed by D1. In this worktree, with `claude` 2.1.346 in `auto` mode, `command_slots()` returned a per-command plan although both the worktree's and the main checkout's settings hold narrow

    ## Notes

    - **`checks.md`, `## The docs state the recorded finding`:** I expect exit 0, from reading it against the diff; I didn't run it.
      - The finding's sentence with `2.1.346` appears three times in `factory.py`: the comment above `RULES_MATCH` and the docstrings of `bash_rules()` and `command_slots()`. It also appears once each in the factory README and `docs/REFERENCE.m
      - The README and REFERENCE both carry the `deny` or `ask` wording it looks for.
      - `RULES_MATCH = "command"` is on a line of its own.
      - The diff removes the old opposite claim, and I saw no new one in it.
      - The block only reads, so it leaves the tree as it found it.
    - **Gate:** `build/round-1.gate.md` records PASS with `Scope: round`. I didn't run it again.
    - **Named tests:** the capture, finding, rules and fallback tests I selected in `tests/test_machine.py` passed (82 tests).
    - **What the end-to-end run covers:** it calls `command_slots()` directly on this worktree, with the real `claude --version` and real settings. I started no factory agent session and no paid `claude -p` run, so the fixture's recorded runs w
    - **Wording, not a behaviour failure:** the README says that with a `claude` older than 2.1.346 "a Bash `allow` rule would fall back there too", and REFERENCE has a similar clause. A `claude` that old holds the whole session with or without

    ## Evidence

    $ PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.xlKgxeJOom/plan.py <tmp>/tmp.xlKgxeJOom/cfg2
    $ uv run --group dev pytest -q -p no:xdist -p no:cacheprovider tests/test_machine.py -k "capture or keep_holds or could_change or own_rules or fall_back_to_the_whole or main_checkouts or read_for_bash_rules or every_settings_source or setti

### Call 6

Command:
    grep -n "def _slot_dir\|def command_slots\|def settings_sources\|def _claude_version\|def load_config\|def _windows" -A22 plugins/factory/scripts/factory.py | head -150; sed -n 1,30p plugins/factory/scripts/factory.py | head -20; grep -n "^# dependencies\|^# ///" -A4 plugins/factory/scripts/factory.py | head; env | grep -c CLAUDE_CODE_SHELL_PREFIX; claude --version
Exit: 0
Output:
    what verdict each review file holds (`opening()`), which step the loop takes next, and the one
    frontmatter line a step moves.

    It never imports `sdlc.py`. Installed from the marketplace, each plugin is cached on its own, so
    it reads the change folder itself, the same way: frontmatter by line, edited by line, never
    round-tripped (`sdlc.py`'s `stamp_shipped` rule). For `fresh`, `upgrade` and landing alone it runs
    the `sdlc.py` of its own version, beside it (`sdlc_path()`), so ship, base, resolve, upgrade and
    close keep one implementation.

        uv run --script factory.py config
    2:# /// script
    3-# requires-python = ">=3.11"
    4:# dependencies = []
    5:# ///
    6-"""factory — the mechanical half of the optional sdlc-factory layer.
    7-
    8-The factory's skills hand a change's spec, plan, build and review to agents, inside the change
    9-loop the `sdlc` plugin runs. This script does what must not be left to a model's reading: which
    0
    2.1.346 (Claude Code)

### Call 7

Command:
    S=$(mktemp -d) && echo "$S" && mkdir "$S/none" "$S/allow" "$S/deny" "$S/ask" "$S/bad" && echo '{"permissions":{"allow":["Bash(ls:*)"]}}' > "$S/allow/settings.json" && echo '{"permissions":{"deny":["Bash(git push:*)"]}}' > "$S/deny/settings.json" && echo '{"permissions":{"ask":["Bash(rm:*)"]}}' > "$S/ask/settings.json" && echo '{"permissions":{"allow":"Bash"}}' > "$S/bad/settings.json" && cat > "$S/plan.py" <<'EOF'
    import importlib.util, os, sys
    from pathlib import Path

    scratch = Path(sys.argv[1])
    root = Path.cwd()
    spec = importlib.util.spec_from_file_location("factory", root / "plugins/factory/scripts/factory.py")
    factory = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = factory
    spec.loader.exec_module(factory)
    os.environ.pop("CLAUDE_CODE_SHELL_PREFIX", None)
    print("claude", factory._claude_version(), "mode", factory.load_config(root)[0]["mode"])
    print("finding", factory.RULES_MATCH, factory.RULES_MATCH_FROM)
    for case in ["real", "none", "allow", "deny", "ask", "bad"]:
        if case != "real":
            os.environ["CLAUDE_CONFIG_DIR"] = str(scratch / case)
        plan = factory.command_slots(root, "376-bash-rules-keep-holds", "normal", None)
        rules = [(Path(p).parent.name, sorted(k)) for p, k in factory.bash_rules(root)]
        print(case, "per-command" if plan else "whole-session", rules)
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "$S/plan.py" "$S"
Exit: 0
Output:
    <tmp>/tmp.abzhUKxiUz
    claude (2, 1, 346) mode auto
    finding command (2, 1, 346)
    real per-command [('.claude', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow'])]
    none per-command [('.claude', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow'])]
    allow per-command [('allow', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow'])]
    deny whole-session [('deny', ['deny']), ('.claude', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow'])]
    ask whole-session [('ask', ['ask']), ('.claude', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow'])]
    bad whole-session [('bad', ['unknown']), ('.claude', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow'])]

### Call 8

Command:
    uv run --group dev pytest -q -p no:xdist -p no:cacheprovider tests/test_machine.py -k "capture or keep_holds or could_change or own_rules or fall_back_to_the_whole or main_checkouts or read_for_bash_rules or every_settings_source or settings_env_prefix"
Exit: 0
Output:
    ........................................................................ [ 87%]
    ..........                                                               [100%]
    82 passed, 293 deselected in 11.15s

### Call 9

Command:
    for f in plugins/factory/scripts/factory.py plugins/factory/README.md docs/REFERENCE.md; do echo "== $f"; sed 's/^[[:space:]]*#[[:space:]]*//' $f | tr -s '[:space:]' ' ' | grep -oiE "Bash permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346|a Bash .deny. or .ask. rule(, whatever the finding)?|still match the (model|agent)'s own command|rules match the wrapper"; done; grep -n '^RULES_MATCH = ' plugins/factory/scripts/factory.py; grep -rn "bash_rules(" plugins scripts | grep -v "def "; git status --porcelain | head
Exit: 0
Output:
    == plugins/factory/scripts/factory.py
    Bash permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346
    Bash permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346
    Bash permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346
    == plugins/factory/README.md
    Bash permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346
    a Bash `deny` or `ask` rule
    == docs/REFERENCE.md
    Bash permission rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346
    a Bash `deny` or `ask` rule, whatever the finding
    7377:RULES_MATCH = "command"
    plugins/factory/scripts/factory.py:7548:    """The settings files, of `bash_rules()`'s `found`, whose Bash rules a prefix could change the
    plugins/factory/scripts/factory.py:7586:    prefix could change the answer to (`bash_rules()`, `rules_fall_back()`, D6, 376): Bash
    plugins/factory/scripts/factory.py:7604:    if rules_fall_back(bash_rules(root), finding, mode):
     M .sdlc/work/376-bash-rules-keep-holds/build/land-accept.md
     M .sdlc/work/376-bash-rules-keep-holds/runs/land-step.md
     M .sdlc/work/376-bash-rules-keep-holds/runs/land-times.jsonl
     M .sdlc/work/376-bash-rules-keep-holds/runs/machine-use.jsonl
     M .sdlc/work/376-bash-rules-keep-holds/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/376-bash-rules-keep-holds/build/land-1.gate.md

### Call 10

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.abzhUKxiUz/plan.py <tmp>/tmp.abzhUKxiUz
Exit: 0
Output:
    claude (2, 1, 346) mode auto
    finding command (2, 1, 346)
    real per-command [('.claude', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow'])]
    none per-command [('.claude', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow'])]
    allow per-command [('allow', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow'])]
    deny whole-session [('deny', ['deny']), ('.claude', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow'])]
    ask whole-session [('ask', ['ask']), ('.claude', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow'])]
    bad whole-session [('bad', ['unknown']), ('.claude', ['allow', 'allow-narrow']), ('.claude', ['allow', 'allow-narrow'])]

