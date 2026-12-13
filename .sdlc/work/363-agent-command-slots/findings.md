# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

## F1. [important] [correctness] `_agent_shell()` runs every agent command with `$SHELL`, but Claude Code's Bash tool only uses bash or zsh.

plugins/factory/scripts/factory.py:7036: `_agent_shell()` runs every agent command with `$SHELL`, but Claude Code's Bash tool only uses bash or zsh. With `SHELL=fish` or `tcsh`, commands the agent wrote for bash, including `…; echo "exit: $?"`, fail or mean something else. Use `CLAUDE_CODE_SHELL` or `SHELL` only when its basename is `bash` or `zsh`, else `bash`. Add a test with `SHELL=/usr/bin/fish`.

Evidence: plugins/factory/scripts/factory.py:7036
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] `hook_answer()` caps every rewritten `timeout` at a hard-coded 600000 ms.

plugins/factory/scripts/factory.py:7195: `hook_answer()` caps every rewritten `timeout` at a hard-coded 600000 ms. A host that raised `BASH_MAX_TIMEOUT_MS`, or a `run_in_background` call given a longer timeout, now has its command killed sooner than without the hook. A background call with no timeout also gets 420000 ms in place of the background default. Read `BASH_DEFAULT_TIMEOUT_MS` and `BASH_MAX_TIMEOUT_MS`, never return less than the call's own timeout, and leave a background call's absent timeout absent. Add tests for these.

Evidence: plugins/factory/scripts/factory.py:7195
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] a Bash call with a blank `command` is never logged, so the audit counts it as unheld and turns per-command holds off for that `claude` version; log every Bash `tool_use_id` or skip blank ones in `shell_call_ids()`

plugins/factory/scripts/factory.py:7223: a Bash call with a blank `command` is never logged, so the audit counts it as unheld and turns per-command holds off for that `claude` version; log every Bash `tool_use_id` or skip blank ones in `shell_call_ids()`

Evidence: plugins/factory/scripts/factory.py:7223
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F4. [important] [correctness] R3/R4: no test runs `command-hook` through the real script, so its `@command` registration and `cli_command_hook` can break with every test passing.

tests/test_machine.py: R3/R4: no test runs `command-hook` through the real script, so its `@command` registration and `cli_command_hook` can break with every test passing. The R4 tests call `cmd_command_hook` directly, and the R3 test only splits the hook string into words. A parser mismatch exits 2, which on a `PreToolUse` hook would block every Bash call. Add a test that takes the hook's command from `command_settings()`, runs it with `bash -c` and `_hook_input()` on stdin, and asserts exit 0, the `updatedInput` rewrite and the id in that session's log.

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: fixed
By: test

## F5. [important] [correctness] R5: no test fails if `_agent_shell()` ignores `SHELL` and runs `sh -c`.

tests/test_machine.py: R5: no test fails if `_agent_shell()` ignores `SHELL` and runs `sh -c`. The test commands are all plain `sh`, and the R9 stand-in matches against `_agent_shell()` itself. Add a test asserting `_agent_shell("x") == [<SHELL>, "-c", "x"]` with `SHELL` set, and `["bash", "-c", "x"]` with it unset.

Evidence: tests/test_machine.py
Class: test review, round 1
Disposition: fixed
By: test

## F6. [nit] [correctness] R1's "at least `COMMAND_SLOTS_FROM`" is tested only at 2.1.325 and 2.1.346, so changing `<` to `<=` in `command_slots()` passes; add a case at exactly `COMMAND_SLOTS_FROM` that keeps per-command holds on

tests/test_machine.py:1819: R1's "at least `COMMAND_SLOTS_FROM`" is tested only at 2.1.325 and 2.1.346, so changing `<` to `<=` in `command_slots()` passes; add a case at exactly `COMMAND_SLOTS_FROM` that keeps per-command holds on

Evidence: tests/test_machine.py:1819
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F7. [nit] [correctness] the audit's `note` in the output of `cmd_autopilot_agent()` and `cmd_seed_spec()` has no test; only `cmd_agent()`'s is asserted

plugins/factory/scripts/factory.py:8452: the audit's `note` in the output of `cmd_autopilot_agent()` and `cmd_seed_spec()` has no test; only `cmd_agent()`'s is asserted

Evidence: plugins/factory/scripts/factory.py:8452
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: test

## F8. [important] [correctness] a host's `permissions.deny` rule no longer blocks a factory agent's command; with `deny: Bash(touch:*)`, `touch marker` is denied without the hook and runs with it, because the rules are matched against `uv run … command-run … -- 'touch marker'`

plugins/factory/scripts/factory.py:7227: a host's `permissions.deny` rule no longer blocks a factory agent's command; with `deny: Bash(touch:*)`, `touch marker` is denied without the hook and runs with it, because the rules are matched against `uv run … command-run … -- 'touch marker'`

Evidence: plugins/factory/scripts/factory.py:7227
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F9. [important] [correctness] a host's `permissions.allow` rule no longer matches a factory agent's command; in `dontAsk`, `allow: Bash(touch:*)` lets `touch marker` run without the hook and refuses it with the hook, against the spec's Verification 1 (no permission refusal on a wrapped command under the base branch's `mode`)

plugins/factory/scripts/factory.py:7227: a host's `permissions.allow` rule no longer matches a factory agent's command; in `dontAsk`, `allow: Bash(touch:*)` lets `touch marker` run without the hook and refuses it with the hook, against the spec's Verification 1 (no permission refusal on a wrapped command under the base branch's `mode`)

Evidence: plugins/factory/scripts/factory.py:7227
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F10. [important] [context] it says "A full pool never fails a step: it waits its turn, printing …", that a step waits up to `SLOT_WAIT` (an hour), and that past it "an agent reports a problem".

plugins/factory/README.md:315-323: it says "A full pool never fails a step: it waits its turn, printing …", that a step waits up to `SLOT_WAIT` (an hour), and that past it "an agent reports a problem". This contradicts the new lines 303-305. With per-command holds, a command prints nothing while it waits, gives up after 5 minutes (`COMMAND_WAIT`) and exits 75 without running. Edit: say the printing, the hour and the agent's `problem` apply to every step except an agent's command, which follows the rule above. Only a fallback session, or a UI review's screenshots, prints the agent's waiting line or reports the problem.

Evidence: plugins/factory/README.md:315-323
Class: docs review, round 1
Disposition: fixed
By: docs

## F11. [important] [context] plugins/factory/README.md:333 (also 357 and 375): the lists of waiting steps and of steps that add a `machine-waits.jsonl` row name "an agent session", and line 375 says `urgent` moves "its gates and agent sessions" ahead.

plugins/factory/README.md:333 (also 357 and 375): the lists of waiting steps and of steps that add a `machine-waits.jsonl` row name "an agent session", and line 375 says `urgent` moves "its gates and agent sessions" ahead. With per-command holds a session never waits. Its commands queue, leave tickets and add wait rows, as a UI review's screenshots do. Edit: in all three places write "an agent's command (under the fallback, its session)", and name the screenshots in the two lists.

Evidence: reviews/round-1/docs.md
Class: docs review, round 1
Disposition: fixed
By: docs

## F12. [important] [context] `check` holds "a gate's weight in the machine's pool less what the agent's own session holds".

plugins/factory/README.md:404-405: `check` holds "a gate's weight in the machine's pool less what the agent's own session holds". With per-command holds the session holds nothing; the slot subtracted is the one held by the command running `check`. Edit: "less what the command that runs it (under the fallback, the agent's session) already holds". Line 314-315 already words it this way.

Evidence: plugins/factory/README.md:404-405
Class: docs review, round 1
Disposition: fixed
By: docs

## F13. [important] [context] `SDLC_CPUS` is set "for the check, the build and `claude` alone", and an agent's `SDLC_MACHINE_HELD` is left out.

plugins/factory/README.md:1096-1097: `SDLC_CPUS` is set "for the check, the build and `claude` alone", and an agent's `SDLC_MACHINE_HELD` is left out. `command-run` now gives each agent command `child_env()` with both `SDLC_CPUS` and `SDLC_MACHINE_HELD` set (`cmd_command_run()`). Edit: add "and for each command `command-run` runs, which is also told the weight it holds in `SDLC_MACHINE_HELD`".

Evidence: plugins/factory/README.md:1096-1097
Class: docs review, round 1
Disposition: fixed
By: docs

## F14. [important] [context] the list of steps that add a `machine-use.jsonl` row ends at "an agent session", and nothing says what that row now holds.

docs/REFERENCE.md:2175-2182: the list of steps that add a `machine-use.jsonl` row ends at "an agent session", and nothing says what that row now holds. With per-command holds, each command adds its own `command` row (so a `Sdlc-Use: command` line), and a UI review's screenshots add a `shots` row. The session's `agent` row records `weight` 0, so its `slots=` is 0, yet its `nested` is the agent's weight although no caller held anything (`agent_hold()` passes `held=weight`). A person sizing `[machine] slots` from the `agent` line would read it wrong. Edit: add the two steps to the list. Say that a per-command session's row has `weight` 0, with `nested` carrying the weight its commands take, and that its CPU includes its commands', which their `command` rows count again.

Evidence: docs/REFERENCE.md:2175-2182
Class: docs review, round 1
Disposition: fixed
By: docs

## F15. [important] [context] "Every heavy step from every worktree, gates and agent sessions alike, takes its weight from the base branch's pool".

plugins/factory/skills/build/SKILL.md:127: "Every heavy step from every worktree, gates and agent sessions alike, takes its weight from the base branch's pool". An agent session no longer does; each of its commands does, except under the fallback. Edit: "gates and agents' commands alike".

Evidence: plugins/factory/skills/build/SKILL.md:127
Class: docs review, round 1
Disposition: fixed
By: docs

## F16. [nit] [context] "no pool" is listed among the cases where "the session holds its slot", but with no pool there is no slot and nothing is held; README.md:307 has the same wording

docs/REFERENCE.md:306: "no pool" is listed among the cases where "the session holds its slot", but with no pool there is no slot and nothing is held; README.md:307 has the same wording

Evidence: docs/REFERENCE.md:306
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F17. [nit] [context] it doesn't say that each wrapped command runs in a child shell, so a `cd` no longer carries to the agent's next call, and shell aliases and functions aren't seen.

plugins/factory/README.md:302: it doesn't say that each wrapped command runs in a child shell, so a `cd` no longer carries to the agent's next call, and shell aliases and functions aren't seen. Only the spec says so

Evidence: plugins/factory/README.md:302
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F18. [nit] [context] "never `shell=True`, but `_sh()`" reads as if `_sh()` were the only shell launcher.

AGENTS.md:514: "never `shell=True`, but `_sh()`" reads as if `_sh()` were the only shell launcher. `_agent_shell()` is now a second one, for an agent's own command only, as its docstring says

Evidence: AGENTS.md:514
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F19. [nit] [context] `SDLC_NO_MEMORY_READING` is named here as the suite's own switch; `SDLC_NO_COMMAND_SLOTS` is its new twin, so far explained only in `conftest.py` and `factory.py`

docs/CONTRIBUTING.md:95: `SDLC_NO_MEMORY_READING` is named here as the suite's own switch; `SDLC_NO_COMMAND_SLOTS` is its new twin, so far explained only in `conftest.py` and `factory.py`

Evidence: docs/CONTRIBUTING.md:95
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F20. [important] [correctness] `BASH_TOOL_RE` requires `< /dev/null && pwd -P >|`, but Claude Code 2.1.346 leaves out `< /dev/null` for a command with a heredoc or its own `<` redirect.

plugins/factory/scripts/factory.py:6988: `BASH_TOOL_RE` requires `< /dev/null && pwd -P >|`, but Claude Code 2.1.346 leaves out `< /dev/null` for a command with a heredoc or its own `<` redirect. It sends `eval '…' && pwd -P >| /tmp/claude-xxxx-cwd`. Such a command goes to `_run_unheld()`, so it runs with no slot (the session holds none either) and isn't logged, and the audit then turns per-command holds off for that version. Make the redirect optional (`\beval .* && pwd -P >\| \S+\s*$`). Add `command-run` tests with both captured shapes (heredoc and `< file`) that assert the hold and the log line, since `_tool()` in `tests/test_machine.py` always adds the redirect.

Evidence: plugins/factory/scripts/factory.py:6988
Class: code review, round 2
Disposition: recorded
By: code

## F21. [important] [correctness] `settings_sources()` reads `.claude/settings.json` and `settings.local.json` under the session's worktree only.

plugins/factory/scripts/factory.py:7036: `settings_sources()` reads `.claude/settings.json` and `settings.local.json` under the session's worktree only. The harness changelog says worktrees share the main checkout's project config, and "always allow" rules are saved at the repository root. `settings.local.json` is gitignored, so the worktree has no copy, and a `Bash` allow or deny rule there doesn't trigger D6's decided fallback. Add the main checkout's `.claude/settings.local.json` (and `settings.json`) to the sources, with a test that runs from a linked worktree. I did not confirm the sharing in a live session.

Evidence: plugins/factory/scripts/factory.py:7036
Class: code review, round 2
Disposition: recorded
By: code

## F22. [nit] [correctness] `settings_sources()` misses server-managed settings (the cached `remote-settings.json` in the user's config folder) and MDM policy, though D6's option says managed ones are included

plugins/factory/scripts/factory.py:7030: `settings_sources()` misses server-managed settings (the cached `remote-settings.json` in the user's config folder) and MDM policy, though D6's option says managed ones are included

Evidence: plugins/factory/scripts/factory.py:7030
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F23. [nit] [correctness] a held call that timed out or was interrupted is logged but not counted as ran, so its spare log line can hide one unheld call in the same session; log an id or a finished marker the audit can match

plugins/factory/scripts/factory.py:7155: a held call that timed out or was interrupted is logged but not counted as ran, so its spare log line can hide one unheld call in the same session; log an id or a finished marker the audit can match

Evidence: plugins/factory/scripts/factory.py:7155
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F24. [nit] [correctness] `bash_timeouts()` reads only the factory's process environment, so a `BASH_DEFAULT_TIMEOUT_MS` set in a settings file's `env` would probably override the raised value; I haven't verified the harness's precedence

plugins/factory/scripts/factory.py:7110: `bash_timeouts()` reads only the factory's process environment, so a `BASH_DEFAULT_TIMEOUT_MS` set in a settings file's `env` would probably override the raised value; I haven't verified the harness's precedence

Evidence: plugins/factory/scripts/factory.py:7110
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F25. [important] [correctness] D6's "every settings source the session reads" is only partly tested: dropping the project's `.claude/settings.json` (where a repo commits its `deny` rules), the user's `settings.local.json` or the managed `managed-settings.json` from `settings_sources()` would fail no test, and neither would losing the `~/.claude` default.

tests/test_machine.py:1780: D6's "every settings source the session reads" is only partly tested: dropping the project's `.claude/settings.json` (where a repo commits its `deny` rules), the user's `settings.local.json` or the managed `managed-settings.json` from `settings_sources()` would fail no test, and neither would losing the `~/.claude` default. The fallback cases cover only the user's `settings.json`, the project's `settings.local.json` and a `managed-settings.d` file. Add a test parametrized over all of those sources that puts a Bash rule in each and asserts `bash_rules()` names it, plus one case with `CLAUDE_CONFIG_DIR` unset and `Path.home` pointed at `tmp_path`.

Evidence: tests/test_machine.py:1780
Class: test review, round 2
Disposition: recorded
By: test

## F26. [nit] [correctness] [code] a `permissions.allow`, `deny` or `ask` that isn't a list is misread: a string is iterated by character and not named, and a number raises `TypeError`, though D6 counts rules that can't be known as a rule; name the file for any non-list and add both shapes to `test_a_settings_file_is_read_for_bash_rules`

plugins/factory/scripts/factory.py:7061: [code] a `permissions.allow`, `deny` or `ask` that isn't a list is misread: a string is iterated by character and not named, and a number raises `TypeError`, though D6 counts rules that can't be known as a rule; name the file for any non-list and add both shapes to `test_a_settings_file_is_read_for_bash_rules`

Evidence: plugins/factory/scripts/factory.py:7061
Class: test review, round 2
Disposition: recorded
Theme: robustness
Cost: S
Value: med
By: test

## F27. [nit] [correctness] the wrapper for a session with no change folder (autopilot's planner, a seed's spec-writer) is never built in a test, so passing `--record None` there would fail nothing; assert `command_prefix()` omits `--record` when the plan's `record` is None

plugins/factory/scripts/factory.py:7101: the wrapper for a session with no change folder (autopilot's planner, a seed's spec-writer) is never built in a test, so passing `--record None` there would fail nothing; assert `command_prefix()` omits `--record` when the plan's `record` is None

Evidence: plugins/factory/scripts/factory.py:7101
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F28. [nit] [correctness] the plan's use row at weight 0 for a per-command session is asserted by no test; read `MACHINE_USE` after that session and assert one `agent` row of weight 0

tests/test_machine.py:1925: the plan's use row at weight 0 for a per-command session is asserted by no test; read `MACHINE_USE` after that session and assert one `agent` row of weight 0

Evidence: tests/test_machine.py:1925
Class: test review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F29. [important] [correctness] a Bash call with a heredoc (`cat <<X … X`) or a stdin redirect (`cat < /etc/shells`) runs with no slot, so the audit writes the off-marker and per-command holds end for that `claude` version.

plugins/factory/scripts/factory.py:6988: a Bash call with a heredoc (`cat <<X … X`) or a stdin redirect (`cat < /etc/shells`) runs with no slot, so the audit writes the off-marker and per-command holds end for that `claude` version. Claude Code hands these as `eval '…' && pwd -P >| <file>`, with no `< /dev/null`, so `BASH_TOOL_RE` takes them for a hook or MCP launch and `_run_unheld()` runs them. R5 says each command holds its weight, and Verification 1 says no off-marker appears.

Evidence: plugins/factory/scripts/factory.py:6988
Class: behaviour review, round 2
Disposition: recorded
By: behaviour

## F30. [important] [correctness] a host that sets `CLAUDE_CODE_SHELL_PREFIX` in a settings file's `env` doesn't get the fallback (D11, R1), because only `os.environ` is checked.

plugins/factory/scripts/factory.py:7078: a host that sets `CLAUDE_CODE_SHELL_PREFIX` in a settings file's `env` doesn't get the fallback (D11, R1), because only `os.environ` is checked. The session takes per-command holds, the host's prefix replaces the factory's, the command runs unheld, and the audit turns holds off only afterwards.

Evidence: plugins/factory/scripts/factory.py:7078
Class: behaviour review, round 2
Disposition: recorded
By: behaviour

## F31. [nit] [context] the new `_agent_shell()` clause now comes before "`trackers/command.py`'s copy is pinned to it", so "it" reads as `_agent_shell()` rather than `_sh()`; put the `_agent_shell()` sentence after the two pinned copies, or write "pinned to `_sh()`"

AGENTS.md:517: the new `_agent_shell()` clause now comes before "`trackers/command.py`'s copy is pinned to it", so "it" reads as `_agent_shell()` rather than `_sh()`; put the `_agent_shell()` sentence after the two pinned copies, or write "pinned to `_sh()`"

Evidence: AGENTS.md:517
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F32. [nit] [context] "It also unsets" follows two sentences about the variable and a real gate, so "It" no longer clearly means `conftest.py`; name it

docs/CONTRIBUTING.md:95: "It also unsets" follows two sentences about the variable and a real gate, so "It" no longer clearly means `conftest.py`; name it

Evidence: docs/CONTRIBUTING.md:95
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
