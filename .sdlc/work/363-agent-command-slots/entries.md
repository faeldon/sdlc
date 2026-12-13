# 363-agent-command-slots — entries

## [2026-12-14-7] [idea] Turn per-command holds on by default after a green trial

Left undone by 363-agent-command-slots, carried forward when it landed: Once the person's trial run (Verification 1) is green, flip per-command holds on by default in a change of its own: drop `COMMAND_SLOTS_TRIAL` and its fallback, and say so in the docs.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-8] [idea] Test BASH_TOOL_RE against a real captured prefix script

Left undone by 363-agent-command-slots, carried forward when it landed: Save one real script Claude Code hands `CLAUDE_CODE_SHELL_PREFIX` from that run as a test fixture (Verification 2), so `BASH_TOOL_RE` and `_tool()` in `tests/test_machine.py` read the harness's real shape, not the one seen on 2.1.346 in a scratch session.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-9] [idea] A held command's own timeout includes its slot wait

Left undone by 363-agent-command-slots, carried forward when it landed: A Bash call whose own `timeout` the model sets still counts a slot's wait against it. The session's `BASH_*_TIMEOUT_MS` are raised by `COMMAND_WAIT`, but an explicit per-call timeout can't be. Watch the trial for a held command cut short this way.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-10] [idea] Hold a slot for heredoc and stdin-redirect Bash calls

Left undone by 363-agent-command-slots, carried forward when it landed: code: [correctness] plugins/factory/scripts/factory.py:6988: `BASH_TOOL_RE` requires `< /dev/null && pwd -P >|`, but Claude Code 2.1.346 leaves out `< /dev/null` for a command with a heredoc or its own `<` redirect. It sends `eval '…' && pwd -P >| /tmp/claude-xxxx-cwd`. Such a command goes to `_run_unheld()`, so it runs with no slot (the session holds none either) and isn't logged, and the audit then turns per-command holds off for that version. Make the redirect optional (`\beval .* && pwd -P >\| \S+\s*$`). Add `command-run` tests with both captured shapes (heredoc and `< file`) that assert the hold and the log line, since `_tool()` in `tests/test_machine.py` always adds the redirect.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-11] [idea] Read the main checkout's settings for Bash rules

Left undone by 363-agent-command-slots, carried forward when it landed: code: [correctness] plugins/factory/scripts/factory.py:7036: `settings_sources()` reads `.claude/settings.json` and `settings.local.json` under the session's worktree only. The harness changelog says worktrees share the main checkout's project config, and "always allow" rules are saved at the repository root. `settings.local.json` is gitignored, so the worktree has no copy, and a `Bash` allow or deny rule there doesn't trigger D6's decided fallback. Add the main checkout's `.claude/settings.local.json` (and `settings.json`) to the sources, with a test that runs from a linked worktree. I did not confirm the sharing in a live session.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-12] [idea] Test every settings source bash_rules reads

Left undone by 363-agent-command-slots, carried forward when it landed: test: tests/test_machine.py:1780: D6's "every settings source the session reads" is only partly tested: dropping the project's `.claude/settings.json` (where a repo commits its `deny` rules), the user's `settings.local.json` or the managed `managed-settings.json` from `settings_sources()` would fail no test, and neither would losing the `~/.claude` default. The fallback cases cover only the user's `settings.json`, the project's `settings.local.json` and a `managed-settings.d` file. Add a test parametrized over all of those sources that puts a Bash rule in each and asserts `bash_rules()` names it, plus one case with `CLAUDE_CONFIG_DIR` unset and `Path.home` pointed at `tmp_path`.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-13] [idea] Fall back when a settings env sets a shell prefix

Left undone by 363-agent-command-slots, carried forward when it landed: behaviour: plugins/factory/scripts/factory.py:7078: a host that sets `CLAUDE_CODE_SHELL_PREFIX` in a settings file's `env` doesn't get the fallback (D11, R1), because only `os.environ` is checked. The session takes per-command holds, the host's prefix replaces the factory's, the command runs unheld, and the audit turns holds off only afterwards.
See .sdlc/work/363-agent-command-slots/notes.md in its commit.
Raised 2026-12-14.

## [2026-12-14-14] [nit] [code] a `permissions.allow`, `deny` or `ask` that isn't a list is misread: a string is iterated by character and not named, and a number raises `TypeError`, though D6 counts rules that can't be known as a rule; name the file for any non-list and add both shapes to `test_a_settings_file_is_read_for_bash_rules`

Raised by the test review of 363-agent-command-slots, round 2: plugins/factory/scripts/factory.py:7061: [code] a `permissions.allow`, `deny` or `ask` that isn't a list is misread: a string is iterated by character and not named, and a number raises `TypeError`, though D6 counts rules that can't be known as a rule; name the file for any non-list and add both shapes to `test_a_settings_file_is_read_for_bash_rules`

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 363-agent-command-slots (correctness)
