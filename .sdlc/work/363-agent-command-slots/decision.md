Both review rounds' findings and the open defaults are checked against the code; I'm writing the recommendation now.

DECISION: ESCALATE

**Why**
- The rounds ran out with five arbiter-kept changes still open (C1 to C5). The main one is that heredoc and `< file` Bash calls run with no slot and then turn per-command holds off; I confirmed that `BASH_TOOL_RE` (`factory.py:6988`) still requires `< /dev/null`.
- All five bite only with the trial switch `SDLC_FACTORY_COMMAND_SLOTS=1`. Without it, `command_slots()` returns None and sessions hold their slot whole, as before.
- The trial run the person is asked to make would fail as built, because Verification 1 says no off-marker appears. D8 also needs their call.

**Open items** (unresolved CHANGEs)
- code (C1) and behaviour (C4): `plugins/factory/scripts/factory.py:6988`: `BASH_TOOL_RE` misses heredoc and stdin-redirect calls, so they run unheld and end per-command holds. One fix covers both.
- code (C2): `factory.py:7030` `settings_sources()` misses the main checkout's `.claude/settings.json` and `settings.local.json` from a linked worktree, so D6's fallback can be skipped. The harness's sharing of these files was not confirmed in a live session.
- test (C3): `tests/test_machine.py`: no test fails if the project `settings.json`, user `settings.local.json`, `managed-settings.json` or the `~/.claude` default is dropped from those sources.
- behaviour (C5): `factory.py:7078`: a `CLAUDE_CODE_SHELL_PREFIX` set in a settings file's `env` doesn't trigger D11's fallback.

**Decisions to confirm**
- CONFIRM: D2: the build keeps one `agent` use row per session (weight 0) and adds a `command` row for each command. Spec R5 already requires the command's hold to be recorded, and `docs/REFERENCE.md` says how to read the two without counting CPU twice. It applies only in the trial, so your yes at the landing is enough.
- SETTLED: D4: `tests/test_feature_map.py` reads no factory command, only the factory's skill folders. The `checks.md` check greps the `command-run` entry that is in `docs/FEATURES.md`, and the round 2 test review covers R13 that way.
- CONFIRM: D5: the build names each session's log by a fresh random key, not the session id. The log only has to be unique to one run, and `_claude()` creates and removes it itself.
- ESCALATED: D8: whether this ships dormant behind a new `SDLC_FACTORY_COMMAND_SLOTS=1` switch is a scope and interface call. The intent's outcome isn't delivered by default until a later change.
- CONFIRM: D9: the floor is Claude Code 2.1.346, the version the reviewers ran the prefix on. An older `claude` keeps the whole-session hold, so your yes is enough.
- ESCALATED: D10: letting a host's hooks and MCP servers run without a slot is a policy call about the machine budget. The intent says nothing bounded today should run unbounded.
- CONFIRM: D11: when the host already sets its own `CLAUDE_CODE_SHELL_PREFIX`, the session falls back to the whole-session hold, which is the old behaviour. C5 shows this only checks the process environment, so your yes covers the intent, not that gap.

**Other reasons to look**
- ESCALATED: look: `plugins/factory/scripts/factory.py:6988 BASH_TOOL_RE` — heredoc and `< file` calls run with no slot and write the off-marker, against spec R5 and Verification 1.
- ESCALATED: look: `plugins/factory/scripts/factory.py settings_sources() and command_slots()` — D6's and D11's fallbacks miss the main checkout's settings and a settings-file `env` prefix, so a host's Bash rule or wrapper may not be honoured as you decided.
- ESCALATED: look: the person's trial steps in `build/round-2.md` — capturing a real prefix script stands partly in for a test the repo can run now. The reviewers already saw both script shapes with real `claude` 2.1.346, the heredoc one against a fake local model, so C1's two-shape tests shouldn't wait for your paid run.

## Reconsider the approach
Fix the plan's reliance on recognising the Bash tool's script from its text, and get real captured script shapes into the tests, before spending another round or a paid trial run.

**What kept coming back**
- **Round 1:** the `PreToolUse` hook rewrite broke the host's permission rules. D6 and D7 replaced it with the shell prefix.
- **Round 2:** the replacement's faults are again assumptions about the harness that no test reads from the harness. These are the script's shape (C1 and C4), which settings files are read (C2) and where a prefix can be set (C5). The tests passed because `_tool()` in `tests/test_machine.py` imitates one shape only.

**What should change**
- The spec is out of date: R3, R4 and R11 still describe the hook. Rewrite them for the prefix.
- Keep the prefix design; I see no reason to drop it, since the reviewers found plain and piped calls held correctly.
- In the plan, first capture real scripts as fixtures (plain, pipe, heredoc, `< file`, background, a hook launch, an MCP launch) with the fake-model setup, then match against those.
- Make the audit and fallback tests run from a linked worktree with each settings source.
- The next step I'd take is one directed round limited to C1 to C5, then the trial.

**For the person at ship**
- Look first at `BASH_TOOL_RE`, `command_slots()`, `settings_sources()` and `command_audit()` in `plugins/factory/scripts/factory.py`.
- `_agent_shell()` is a second shell launcher beside `_sh()`. The approved spec names it under *Contracts touched*.
- The `PreToolUse` hook on the session's argv, which the spec approved, is gone. You replaced it with `CLAUDE_CODE_SHELL_PREFIX` in D7.
- The first list of person steps (2.1.326 and saving a `PreToolUse` hook input) is out of date. Use the second list, with 2.1.346.
- `README.md` says a `cd` carries to the agent's next call, while `build/round-2.md` says it doesn't carry. Check this in the trial.

- IMPACT: patch — with the switch unset, factory runs behave as before; per-command holds are an opt-in trial.

**Undone items**
- UNDONE: Once the person's trial run (Verification 1) is green, flip per-command holds on by default → seed: Turn per-command holds on by default after a green trial
- UNDONE: Save one real script Claude Code hands `CLAUDE_CODE_SHELL_PREFIX` from that run as a test → seed: Test BASH_TOOL_RE against a real captured prefix script
- UNDONE: A Bash call whose own `timeout` the model sets still counts a slot's wait against it. The → seed: A held command's own timeout includes its slot wait
- UNDONE: The code review's timeout CHANGE was about the hook's per-call rewrite, which D7 removed. → dropped: covered by the per-call timeout item above
- UNDONE: code: [correctness] plugins/factory/scripts/factory.py:6988: `BASH_TOOL_RE` requires `< /dev/null && pwd -P >|`, but Claude Code 2.1.346 leaves out `< /dev/null` for a command with a heredoc or its own `<` redirect. It sends `eval '…' && pwd -P >| /tmp/claude-xxxx-cwd`. Such a command goes to `_run_unheld()`, so it runs with no slot (the session holds none either) and isn't logged, and the audit then turns per-command holds off for that version. Make the redirect optional (`\beval .* && pwd -P >\| \S+\s*$`). Add `command-run` tests with both captured shapes (heredoc and `< file`) that assert the hold and the log line, since `_tool()` in `tests/test_machine.py` always adds the redirect. → seed: Hold a slot for heredoc and stdin-redirect Bash calls
- UNDONE: code: [correctness] plugins/factory/scripts/factory.py:7036: `settings_sources()` reads `.claude/settings.json` and `settings.local.json` under the session's worktree only. The harness changelog says worktrees share the main checkout's project config, and "always allow" rules are saved at the repository root. `settings.local.json` is gitignored, so the worktree has no copy, and a `Bash` allow or deny rule there doesn't trigger D6's decided fallback. Add the main checkout's `.claude/settings.local.json` (and `settings.json`) to the sources, with a test that runs from a linked worktree. I did not confirm the sharing in a live session. → seed: Read the main checkout's settings for Bash rules
- UNDONE: test: tests/test_machine.py:1780: D6's "every settings source the session reads" is only partly tested: dropping the project's `.claude/settings.json` (where a repo commits its `deny` rules), the user's `settings.local.json` or the managed `managed-settings.json` from `settings_sources()` would fail no test, and neither would losing the `~/.claude` default. The fallback cases cover only the user's `settings.json`, the project's `settings.local.json` and a `managed-settings.d` file. Add a test parametrized over all of those sources that puts a Bash rule in each and asserts `bash_rules()` names it, plus one case with `CLAUDE_CONFIG_DIR` unset and `Path.home` pointed at `tmp_path`. → seed: Test every settings source bash_rules reads
- UNDONE: behaviour: plugins/factory/scripts/factory.py:6988: a Bash call with a heredoc (`cat <<X … X`) or a stdin redirect (`cat < /etc/shells`) runs with no slot, so the audit writes the off-marker and per-command holds end for that `claude` version. Claude Code hands these as `eval '…' && pwd -P >| <file>`, with no `< /dev/null`, so `BASH_TOOL_RE` takes them for a hook or MCP launch and `_run_unheld()` runs them. R5 says each command holds its weight, and Verification 1 says no off-marker appears. → dropped: the same defect as the code item on line 6988, carried by its seed
- UNDONE: behaviour: plugins/factory/scripts/factory.py:7078: a host that sets `CLAUDE_CODE_SHELL_PREFIX` in a settings file's `env` doesn't get the fallback (D11, R1), because only `os.environ` is checked. The session takes per-command holds, the host's prefix replaces the factory's, the command runs unheld, and the audit turns holds off only afterwards. → seed: Fall back when a settings env sets a shell prefix
