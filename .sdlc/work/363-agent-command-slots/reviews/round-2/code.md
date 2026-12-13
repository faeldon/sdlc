VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/factory.py:6988: `BASH_TOOL_RE` requires `< /dev/null && pwd -P >|`, but Claude Code 2.1.346 leaves out `< /dev/null` for a command with a heredoc or its own `<` redirect. It sends `eval '…' && pwd -P >| /tmp/claude-xxxx-cwd`. Such a command goes to `_run_unheld()`, so it runs with no slot (the session holds none either) and isn't logged, and the audit then turns per-command holds off for that version. Make the redirect optional (`\beval .* && pwd -P >\| \S+\s*$`). Add `command-run` tests with both captured shapes (heredoc and `< file`) that assert the hold and the log line, since `_tool()` in `tests/test_machine.py` always adds the redirect.
- CHANGE: [correctness] plugins/factory/scripts/factory.py:7036: `settings_sources()` reads `.claude/settings.json` and `settings.local.json` under the session's worktree only. The harness changelog says worktrees share the main checkout's project config, and "always allow" rules are saved at the repository root. `settings.local.json` is gitignored, so the worktree has no copy, and a `Bash` allow or deny rule there doesn't trigger D6's decided fallback. Add the main checkout's `.claude/settings.local.json` (and `settings.json`) to the sources, with a test that runs from a linked worktree. I did not confirm the sharing in a live session.

## Notes

- NIT: plugins/factory/scripts/factory.py:7030: `settings_sources()` misses server-managed settings (the cached `remote-settings.json` in the user's config folder) and MDM policy, though D6's option says managed ones are included {robustness S low}
- NIT: plugins/factory/scripts/factory.py:7155: a held call that timed out or was interrupted is logged but not counted as ran, so its spare log line can hide one unheld call in the same session; log an id or a finished marker the audit can match {robustness M low}
- NIT: plugins/factory/scripts/factory.py:7110: `bash_timeouts()` reads only the factory's process environment, so a `BASH_DEFAULT_TIMEOUT_MS` set in a settings file's `env` would probably override the raised value; I haven't verified the harness's precedence {robustness S low}
- **Round 1:** both earlier CHANGEs are dealt with. The shell is limited to bash or zsh and tested with fish, and the timeout cap went away with the hook. The blank-command nit no longer applies, because the hook and its id log are gone.
- **Done well:** every case the switch can't rely on keeps the whole-session hold, the trial is opt-in, and the wrapper runs the launcher's own `factory.py`.
- **What I ran:**
  - `uv run --group dev pytest -q tests/test_machine.py -k "unheld or fish or held_command or bash_rule or fall_back"`: 24 passed.
  - A check of `BASH_TOOL_RE` against the heredoc and plain shapes: heredoc `False`, plain `True`.
  - `ps -ww -o command= -p $$` from a heredoc command and from a command with its own `<`, to see how my own 2.1.346 harness wraps them. Neither had the trailing `< /dev/null`.
  - I read the round-2 gate record (round scope, PASS) and did not run the gate.
- **A slip on my side:** one search of the Claude Code binary went past the tool's time limit and was moved to the background. I stopped it, and it wrote nothing to the repo.
