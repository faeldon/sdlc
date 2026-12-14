# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 805a6292-87ab-4a67-996d-1c76dcc44ec9
Task: review

### Call 1

Command:
    ls -R .sdlc/work/376-bash-rules-keep-holds && git log --oneline -6 && git status --short && git diff --stat $(git merge-base main HEAD)..HEAD && echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    3cbb8aa1 Close 374-machine-holds-by-default
    fff6b36f Hold machine slots per command by default, and close the gaps the trial would have found
    f74603be File 2026-12-14-25
    5ac910c2 File 2026-12-14-24
    4b8ad63d Close 372-record-the-machine
    c3b5c6e2 Record the machine each change ran on, so the retrospective compares durations like with like
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M tests/test_machine.py
    ?? .sdlc/work/376-bash-rules-keep-holds/
    ?? tests/fixtures/shell-prefix/permissions.json
    cpus=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds/.sdlc/work/376-bash-rules-keep-holds && cat intent.md spec.md checks.md
Exit: 0
Output:
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The docs state the recorded finding

    The comment above `RULES_MATCH`, `bash_rules()`'s and `command_slots()`'s docstrings, the factory
    README and REFERENCE.md state the recorded finding with its version and that a Bash `deny` or
    `ask` rule still falls back (D1), and none says the opposite or the old claim; only a revert of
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

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds/.sdlc/work/376-bash-rules-keep-holds && cat decisions.md notes.md build/round-1.md build/round-1.gate.md build/round-1.directed.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    DIRECTED: R1

### Call 4

Command:
    git diff HEAD -- plugins/factory/scripts/factory.py docs plugins/factory/README.md; cat tests/fixtures/shell-prefix/permissions.json
Exit: 0
Output:
        "bypassPermissions": {
          "allowed": {
            "ran": true,
            "refused": false
          },
          "denied": {
            "ran": false,
            "refused": true
          },
          "asked": {
            "ran": false,
            "refused": true
          },
          "plain": {
            "ran": true,
            "refused": false
          }
        }
      }
    }

### Call 5

Command:
    git diff HEAD -- tests/test_machine.py
Exit: 0
Output:
    +    own = root / ".claude" / "settings.json"
    +    own.parent.mkdir(parents=True, exist_ok=True)
    +    own.write_bytes((ROOT / ".claude" / "settings.json").read_bytes())
    +    assert factory.bash_rules(root), "the repo's settings hold Bash rules"
    +    on = finding == "command" or (finding == "wrapper" and mode == "bypassPermissions")
    +    assert (factory.command_slots(root, NAME, "normal", None) is not None) is on
    +
    +
     SOURCES = ["user", "user local", "project", "project local", "main", "main local", "managed",
                "managed folder", "home"]  # fmt: skip

    @@ -2039,7 +2205,7 @@ def test_every_settings_source_is_read_for_bash_rules(
             monkeypatch.setattr(factory.Path, "home", classmethod(lambda cls: home))
         assert factory.bash_rules(linked) == []
         _settings(path, {"allow": ["Bash(npm test)"]})
    -    assert factory.bash_rules(linked) == [path.as_posix()]
    +    assert factory.bash_rules(linked) == [(path.as_posix(), NARROW)]


     @pytest.mark.parametrize("source", ["user", "project", "managed", "not an object"])

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/376-bash-rules-keep-holds && grep -nE "bash_rules|rules_fall_back|command_slots\(|^def _slot_dir|^def _claude_version|^def settings_sources|^BASH_RULE_RE|^def _settings_files|^def load_config" plugins/factory/scripts/factory.py; grep -n -A22 -E "^def (_slot_dir|_claude_version|settings_sources)\(" plugins/factory/scripts/factory.py; grep -n -B1 -A1 "wrapper" docs/REFERENCE.md plugins/factory/README.md; claude --version
Exit: 0
Output:
    7485-        try:
    docs/REFERENCE.md-306-the session while it waits on the model, through `CLAUDE_CODE_SHELL_PREFIX`. Bash permission
    docs/REFERENCE.md:307:rules match the agent's own command, not the wrapper, as seen on Claude Code 2.1.346, so a host's
    docs/REFERENCE.md-308-Bash `allow` rules leave holds per command; a UI reviewer's two slots cover only its screenshots. A
    plugins/factory/README.md-361-- **Per-command slots.** Agents hold per command by default: `factory.py agent` starts each
    plugins/factory/README.md:362:  session with `CLAUDE_CODE_SHELL_PREFIX` naming a wrapper of its own in the git common dir
    plugins/factory/README.md-363-  (`sdlc-factory-command-run-<key>.sh`), so Claude Code hands every shell command the session runs
    --
    plugins/factory/README.md-368-  nothing while it thinks. So a gate waits only behind commands that are running, never behind a
    plugins/factory/README.md:369:  session thinking. Bash permission rules match the agent's own command, not the wrapper, as seen on
    plugins/factory/README.md-370-  Claude Code 2.1.346: a recorded capture (`tests/fixtures/shell-prefix/permissions.json`) shows
    --
    plugins/factory/README.md-373-  and `ask` Bash rules still hold the session whole, whatever the finding, so a later `claude`
    plugins/factory/README.md:374:  that matched the wrapper could never unbind one. A Bash call with a heredoc or a `<` of its own
    plugins/factory/README.md-375-  is held as any other. A command whose slot doesn't come free in 5 minutes never runs: it
    --
    plugins/factory/README.md-379-  timeout, which the model sets on the call, is raised by the wait too: the session is started
    plugins/factory/README.md:380:  with `--settings` holding one `PreToolUse` hook, matcher `Bash`, naming a second wrapper of its
    plugins/factory/README.md-381-  own (`sdlc-factory-command-timeout-<key>.sh`), which runs `factory.py command-timeout`; it
    2.1.346 (Claude Code)

### Call 7

Command:
    S=$(mktemp -d) && echo "$S" && mkdir "$S/cfg" && cat > "$S/plan.py" <<'EOF'
    import importlib.util, os, sys
    from pathlib import Path
    root = Path(os.getcwd())
    os.environ.pop("CLAUDE_CODE_SHELL_PREFIX", None)
    spec = importlib.util.spec_from_file_location("factory", root / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    def show(label):
        plan = f.command_slots(root, "376-bash-rules-keep-holds", "normal", None)
        print(label, "| claude", f._claude_version(), "| mode", f.load_config(root)[0]["mode"])
        print("  bash_rules:", [(Path(p).parent.name + "/" + Path(p).name, sorted(k)) for p, k in f.bash_rules(root)])
        print("  per-command holds:", plan is not None)
    show("real user settings")
    os.environ["CLAUDE_CONFIG_DIR"] = sys.argv[1]
    show("empty user config")
    for name, text in [("allow", '{"permissions":{"allow":["Bash(ls:*)"]}}'),
                       ("deny", '{"permissions":{"deny":["Bash(git push:*)"]}}'),
                       ("ask", '{"permissions":{"ask":["Bash(rm:*)"]}}'),
                       ("unreadable", '{not json')]:
        Path(sys.argv[1], "settings.json").write_text(text)
        show("user config with " + name)
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "$S/plan.py" "$S/cfg"
Exit: 0
Output:
    <tmp>/tmp.xlKgxeJOom
    real user settings | claude (2, 1, 346) | mode auto
      bash_rules: [('.claude/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow'])]
      per-command holds: True
    empty user config | claude (2, 1, 346) | mode auto
      bash_rules: [('.claude/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow'])]
      per-command holds: True
    user config with allow | claude (2, 1, 346) | mode auto
      bash_rules: [('cfg/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow'])]
      per-command holds: True
    user config with deny | claude (2, 1, 346) | mode auto
      bash_rules: [('cfg/settings.json', ['deny']), ('.claude/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow'])]
      per-command holds: False
    user config with ask | claude (2, 1, 346) | mode auto
      bash_rules: [('cfg/settings.json', ['ask']), ('.claude/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow'])]
      per-command holds: False
    user config with unreadable | claude (2, 1, 346) | mode auto
      bash_rules: [('cfg/settings.json', ['unknown']), ('.claude/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow'])]
      per-command holds: False

### Call 8

Command:
    uv run --group dev pytest -q -p no:xdist -p no:cacheprovider tests/test_machine.py -k "capture or keep_holds or could_change or own_rules or fall_back_to_the_whole or main_checkouts or read_for_bash_rules or every_settings_source or settings_env_prefix"
Exit: 0
Output:
    ........................................................................ [ 87%]
    ..........                                                               [100%]
    82 passed, 293 deselected in 53.53s

### Call 9

Command:
    mkdir <tmp>/tmp.xlKgxeJOom/cfg2
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.xlKgxeJOom/plan.py <tmp>/tmp.xlKgxeJOom/cfg2
Exit: 0
Output:
    real user settings | claude (2, 1, 346) | mode auto
      bash_rules: [('.claude/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow'])]
      per-command holds: True
    empty user config | claude (2, 1, 346) | mode auto
      bash_rules: [('.claude/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow'])]
      per-command holds: True
    user config with allow | claude (2, 1, 346) | mode auto
      bash_rules: [('cfg2/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow'])]
      per-command holds: True
    user config with deny | claude (2, 1, 346) | mode auto
      bash_rules: [('cfg2/settings.json', ['deny']), ('.claude/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow'])]
      per-command holds: False
    user config with ask | claude (2, 1, 346) | mode auto
      bash_rules: [('cfg2/settings.json', ['ask']), ('.claude/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow'])]
      per-command holds: False
    user config with unreadable | claude (2, 1, 346) | mode auto
      bash_rules: [('cfg2/settings.json', ['unknown']), ('.claude/settings.json', ['allow', 'allow-narrow']), ('.claude/settings.json', ['allow', 'allow-narrow'])]
      per-command holds: False

