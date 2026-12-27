# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4af92613-580d-4a60-85a9-b1f3e6db0878
Task: rework

### Call 1

Command:
    sed -n 100,112p docs/CONTRIBUTING.md
Exit: 0
Output:
    and sets `SDLC_NO_MEMORY_READING=1`, which turns the reading off in any gate a test starts as a
    child process, unless the test is marked `real_memory`. It sets `SDLC_NO_CPU_READING=1` the
    same way, so no step a test starts reads this machine's CPU and each admits by its fixed weight,
    unless the test stands a reading in or is marked `real_cpu`. That variable is the suite's own switch,
    not a host's: a real gate never has it set. Agents hold per command by default (363, 374), so
    `conftest.py` also stands in `_claude_version()` giving no version for every loaded copy of
    `factory.py`: no test runs `claude --version`, and every session a test starts falls back to its
    whole-session hold; a test of per-command slots stands in a version of its own (`slots_on`).
    On macOS, `conftest.py` also starts the git a test process runs by `posix_spawn`, not fork and
    exec, which is most of the gate's time there (396): it wraps `subprocess.Popen.__init__` so a
    bare `git` call with none of the arguments that rule the spawn path out gets the `git` its own
    `PATH` finds and `close_fds=False`, and every other call goes through as given
    (`tests/test_spawn_git.py` pins both). `SDLC_TESTS_FORK_GIT=1`, the suite's own switch, turns it

### Call 2

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 627
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/627-sweep-sees-live-sessions/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    627-sweep-sees-live-sessions: the remote gate warns: the gate mirror's Actions budget runs out in about 0.4 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

