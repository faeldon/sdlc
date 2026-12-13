VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/factory.py:7036: `_agent_shell()` runs every agent command with `$SHELL`, but Claude Code's Bash tool only uses bash or zsh. With `SHELL=fish` or `tcsh`, commands the agent wrote for bash, including `…; echo "exit: $?"`, fail or mean something else. Use `CLAUDE_CODE_SHELL` or `SHELL` only when its basename is `bash` or `zsh`, else `bash`. Add a test with `SHELL=/usr/bin/fish`.
- CHANGE: [correctness] plugins/factory/scripts/factory.py:7195: `hook_answer()` caps every rewritten `timeout` at a hard-coded 600000 ms. A host that raised `BASH_MAX_TIMEOUT_MS`, or a `run_in_background` call given a longer timeout, now has its command killed sooner than without the hook. A background call with no timeout also gets 420000 ms in place of the background default. Read `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`, never return less than the call's own timeout, and leave a background call's absent timeout absent. Add tests for these.

- DECISION: [blocking] The hook rewrites each Bash call to `uv run … factory.py command-run … -- '<cmd>'`, and permission rules are then matched against that rewritten text. How should per-command holds keep the host's rules working?
  - A host's `deny` or `ask` rule such as `Bash(git push:*)` would no longer match, in any mode.
  - Under `acceptEdits`, `manual` or `dontAsk`, a command an `allow` rule used to permit would be refused, so a builder could not run its tests.
  - The spec's "the session's permission mode still judges the call" does not cover rules.
  - I did not verify this in a live session. The harness changelog says a hook's `updatedInput` is re-checked against `permissions.deny`. One session with a `deny` rule and a wrapped command would settle it.
  - OPTION: wrap at execution with `CLAUDE_CODE_SHELL_PREFIX`, keeping the whole-session hold until a real run confirms it — rules see the model's own command; it also wraps hooks and MCP servers, and the hook and audit (R3, R4, R11) need redesign
  - OPTION: keep the hook but fall back to the whole-session hold when any settings file holds a Bash rule or the mode isn't `bypassPermissions` — small and fails closed; most hosts, this repo included, would never get per-command holds
  - OPTION: ship as is and document it — no more work; it silently removes the host's `deny` rules from factory agents
  - WHY: only the first keeps both the rules and the feature, and nothing that weakens a `deny` rule should land

## Notes

- NIT: plugins/factory/scripts/factory.py:7223: a Bash call with a blank `command` is never logged, so the audit counts it as unheld and turns per-command holds off for that `claude` version; log every Bash `tool_use_id` or skip blank ones in `shell_call_ids()` {robustness S low}
- Optional: the audit proves only that the hook ran, not that `command-run` did. If another `PreToolUse` hook on the host also rewrites commands and wins, the command runs unheld and no marker is written. A real run with such a hook would show whether this can happen.
- Done well: the requirements I traced have code and focused tests. These include the fallback parametrized over each cause, output compared byte for byte, a `check` inside a held command, and the audit counting sub-agents' calls. `command-run` and the hook run from the launcher's own file, so one code version is in play.
- Tests run: `uv run --group dev pytest -q tests/test_machine.py -k "command_hook_leaves or unheld_command or command_run_passes or claude_version"` passed, 16 tests. I read the gate record (`round-check.sh`, round scope, PASS) and did not run the gate.
