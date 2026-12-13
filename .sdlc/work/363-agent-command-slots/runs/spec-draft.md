---
id: 363
slug: agent-command-slots
kind: spec
created: 2026-12-13
updated: 2026-12-13
---

# 363 — Charge machine slots for an agent's commands, not its whole session · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

What this design takes as given, each checked in the code unless marked *(harness)*:

- All three places a factory session starts (`cmd_agent()`, `cmd_autopilot_agent()`, `cmd_seed_spec()`) take their hold through `agent_hold()` and run `claude` through `_claude()`. So one switch in those two covers every session.
- A hold's `step` is free text (`factory_records.read_hold()` checks only that it is a string). Its `kind` is one of `TICKET_KINDS = ("gate", "accept", "agent")`. So a command held as kind `agent` with step `command` is read by `machine_use()`, `gate_queue()` and the board with no new kind and no change to any pinned copy.
- `evidence.session_calls()` reads each shell call from the `tool_use` block of the session's **assistant** message, which is what the model wrote. *(harness)* A `PreToolUse` hook's `updatedInput` changes what the tool runs, not that message.
- *(harness)* `claude --settings <json>` adds a session's hooks. A `PreToolUse` hook gets `tool_name`, `tool_input` and `tool_use_id` on stdin. It can return `hookSpecificOutput.updatedInput` without a `permissionDecision`, and the session's permission mode still judges the call. The hook also fires for a sub-agent's tool calls.

R1. **When per-command holds apply.** A session takes per-command holds only when all of these are true. Otherwise it takes today's whole-session hold, exactly as `agent_hold()` takes it now.
   - Its repo has a pool (`_slot_dir()` is not None).
   - It is not on Windows.
   - `claude --version` parses and is at least `COMMAND_SLOTS_FROM`.
   - No `COMMAND_SLOTS_OFF` marker in the git common dir names that same version.

   The check: `test_command_slots_fall_back_to_the_whole_session_hold`, parametrized over each of those failing. In each case it asserts the session's hold is in place while `_claude()` runs and weighs `step_weight()`'s weight. A marker naming another version leaves per-command holds on.

R2. **A session waits for nothing.** With per-command holds on, `agent_hold()` takes no slots, and the session starts while every slot is held. Also, no hold file names the session while it runs. The check: `test_a_session_with_command_slots_waits_for_nothing` fills the pool and runs `cmd_agent` with a stand-in `_claude()`. It fails if `cmd_agent` waits or reports `the machine's slots`.

R3. **One hook, on the argv.** With per-command holds on, the session's argv carries one `--settings` value. Its JSON holds exactly one hook: `PreToolUse`, matcher `Bash`. That hook runs the **running** `factory.py` (its own absolute path) as `command-hook`, naming the change, the queue level (`land` for `LAND_TASKS`, else `normal`), the change folder when there is one, and the session id. The fallback argv has no `--settings`. The check: `test_a_session_is_given_its_command_hook_on_its_argv` and `test_a_fallback_session_has_no_hook`.

R4. **What `command-hook` does.** It reads the hook's JSON from stdin.
   - **A `Bash` call with a string `command` and a `tool_use_id`:**
     - It appends the id to the session's `COMMAND_LOG`, in the git common dir.
     - It prints `{"hookSpecificOutput": {"hookEventName": "PreToolUse", "updatedInput": …}}`. `updatedInput` is the call's input with two changes:
       - `command` becomes the `command-run` call, with the original as one `shlex.quote`d argument.
       - `timeout` is the call's own (or `BASH_DEFAULT_TIMEOUT` when it has none) plus `COMMAND_WAIT`, capped at `BASH_MAX_TIMEOUT`.
   - **Anything else** (another tool, a missing field, JSON that won't read, or a command that already starts with the `command-run` call): it prints nothing and logs nothing.
   - **Every case:** it exits 0. It never prints `permissionDecision` or `decision`.

   The check: `test_the_command_hook_rewrites_only_a_bash_call`, parametrized over those inputs, and `test_the_command_hook_never_decides_a_permission`.

R5. **`command-run` holds the command's weight while the command runs.**
   - It holds `step_weight("agent", …)` slots as kind `agent`, step `command`, at the session's level, through `machine_slots()`. So it goes through the same queue, memory wait and agents' room (`slot_range()`), and records its wait in `runs/machine-waits.jsonl` when it has a change folder.
   - It runs the command as `[SHELL or "bash", "-c", command]` in its own working directory. Its environment is `child_env()`, with `SDLC_CPUS` set to `machine_share(weight, slots)` and `MACHINE_HELD` set to its weight.
   - It lets the slots go when the command ends and exits with the command's exit code (`128 + n` for a signal).

   The checks:
   - `test_a_command_holds_its_slot_while_it_runs`: a hold for the change with step `command` exists while the command runs, and none after.
   - `test_a_command_run_passes_its_exit_through`: exits 0 and 3.
   - `test_a_command_is_told_its_share`.

R6. **The output is the command's alone.** `command-run` writes nothing of its own to stdout or stderr when it takes its slots, after a wait included: `machine_slots()`'s waiting and place lines are silenced. The check: `test_a_held_command_prints_what_the_bare_command_prints`. It holds the pool, frees it during the wait, and compares the output with the same command run directly.

R7. **A full pool is a refusal, not a run.** Past `COMMAND_WAIT`, the command never runs. `command-run` exits `COMMAND_BUSY_EXIT` and prints one line on stderr saying the machine's slots (or memory) stayed short for that long. The check: `test_a_command_past_its_wait_never_runs`, with a command that would create a file.

R8. **A gate waits only behind running commands.** With a per-command session under way and no command of it running, a gate of full weight takes its slots without waiting. The check: `test_a_gate_never_waits_behind_a_thinking_session`.

R9. **A `factory.py check` run through `command-run` counts the command's hold** as it counts a session's hold today: it waits for the gate's weight less 1, with the strict plan. The check: `test_a_check_inside_a_held_command_counts_its_hold`, built on `test_a_check_inside_an_agent_counts_the_agents_hold`, which must still pass.

R10. **A UI reviewer's 2 slots cover only its screenshots.** With per-command holds on, it holds `step_weight("ui-agent", …)` slots around `shots()` alone, step `shots`, and lets them go before `claude` starts. Under the fallback, `test_a_ui_review_holds_two_slots_before_its_screenshots` still passes unchanged. The check for the new path: `test_a_ui_reviews_hold_covers_only_its_screenshots`.

R11. **A command that ran unheld turns per-command holds off.** After a per-command session that left a stream, every shell `tool_use` id in the stream (a sub-agent's included) is looked for in its `COMMAND_LOG`. If any is missing:
   - `COMMAND_SLOTS_OFF` is written with the `claude` version and how many were missed.
   - `cmd_agent`'s output carries a `note` saying so. It is never a `problem`, and the reply is filed as usual.

   The session's log is removed either way. The check: `test_an_unheld_command_turns_command_slots_off`, built from `tests/fixtures/stream-bash-calls.jsonl`, with one id left out of the log. It also asserts that the next session falls back (R1).

R12. **Core's readers show a command's hold unchanged.** `sdlc.py`'s `machine_use()` counts a command's hold under `by_kind["agent"]`, and `gate_queue()` lists a waiting command's ticket as kind `agent`, weight 1. The check: `test_the_board_counts_a_commands_hold` in `tests/test_gate_queue.py`.

R13. **The docs say what the code does.**
   - `docs/FEATURES.md` lists `command-hook` and `command-run`. `tests/test_feature_map.py` fails without them.
   - `AGENTS.md`'s factory paragraph, `plugins/factory/README.md`'s machine section and `docs/REFERENCE.md`'s *The machine's share: `SDLC_CPUS`* say that a session's commands take its weight, not the whole session, and name the fallback.
   - `step_weight()`, `agent_hold()` and `_claude()` docstrings say the same.

   The check: `test_feature_map.py`, plus the review's *A doc's claim the change made false* pass.

R14. **The new code runs on Windows' terms.** No top-level `fcntl`. Every text-mode `subprocess.run` names `encoding="utf-8"`. Every write passes `newline="\n"`. The check: `tests/test_windows.py`, which stays green.

## Design

**The switch: `command_slots(root)`.** A new function beside `agent_hold()` returns the per-command plan, or None for the fallback, by R1's four conditions.
- **Version:** read once per `agent_hold()` by `_claude_version()`, beside `_claude()`. It is `claude --version`, text mode in UTF-8, stdin closed, with a short timeout, and is parsed as dotted numbers. Unreadable means the fallback.
- **`COMMAND_SLOTS_FROM`:** a tuple constant, the first Claude Code release where a `PreToolUse` hook's `updatedInput` applies without a permission decision. The plan fixes its value from the harness's changelog, and the person's paid run (Verification) confirms it.
- **`COMMAND_SLOTS_OFF`:** `sdlc-factory-command-slots-off.json` in the git common dir, holding `{version, missed, at}`. It is written only by R11's audit. A newer `claude` tries again on its own, and a person may delete the file.

**`agent_hold()`** keeps its signature. With a plan, it takes no slots. It sets `AGENT_HOLD = {"weight": 0, "commands": {change, level, record, slots}}` for the block, so `_claude()` knows to add the hook. Without a plan it is unchanged. `cmd_agent()`'s UI path wraps `shots()` in its own `machine_slots(..., "ui-agent", step="shots", record=folder)` when there is a plan. Under the fallback the session's hold already covers `shots()`, as today. The cost row's `started` stays after any hold is taken, so `test_an_agents_wait_is_not_in_its_time` holds either way.

**`_claude()`**, with `AGENT_HOLD["commands"]` set:
- It appends `--settings <json>`, built by `command_settings()`, a pure function so the tests can pin its output.
- The hook's command is `uv run --quiet --script '<abs path of this factory.py>' command-hook --change … --level … [--record …] --session <id>`. The session id is passed in by the three callers. `cmd_agent()` already knows it before launch, and the autopilot and seed sessions generate theirs before `_claude()`.
- Using `Path(__file__)` means the hook and `command-run` are always the same code as the session's launcher, which keeps it out of the review's *two versions of the plugin's code in one run*.
- The session's own environment is `child_env(machine_share(1, slots))` with no `MACHINE_HELD`, because the session holds nothing.

**`command-hook`** (new `@command`, R4):
- It reads at most a bounded size from stdin and decides from the JSON alone. It loads no config and opens no slot, so a call costs one `uv run` start and a file append.
- The rewritten command is `uv run --quiet --script '<factory.py>' command-run --change … --level … [--record …] -- '<original>'`.
- `timeout` is raised so the wait fits inside the tool's limit. `BASH_DEFAULT_TIMEOUT` (120 000 ms), `BASH_MAX_TIMEOUT` (600 000 ms) and `COMMAND_WAIT` are constants, and `COMMAND_WAIT` sits well below the maximum.
- A hook that errors or prints nothing leaves the call as the model wrote it. R11 then sees it unheld.

**`command-run`** (new `@command`, R5–R7):
- It loads the config from the change's root (the base branch's `[machine]`, through `_machine()`). Then it enters `machine_slots(root, machine, change, "agent", level, step="command", record=record)` with `sys.stderr` swapped for a null sink during the wait only.
- It runs the command with stdin, stdout and stderr inherited (no capture), so output streams through unchanged. It returns the exit code.
- On `SlotWaitExpired` it prints its one line and exits `COMMAND_BUSY_EXIT` (75). The wait clock is `COMMAND_WAIT`, not `SLOT_WAIT`, by a `wait` parameter `machine_slots()` gains, defaulting to `SLOT_WAIT`, so every other caller is unchanged.
- A `run_in_background` call is held for as long as its process lives, because the hold lives in the process that runs it.

**The audit** (R11) sits after `_claude()` returns, in the same three callers, through one function, `command_audit()`.
- It reads the stream's shell `tool_use` ids with its own reader, `shell_call_ids()`. It counts sub-agents' calls, which `session_calls()` deliberately skips, and leaves `evidence.py` untouched.
- It compares them with `COMMAND_LOG` (`sdlc-factory-command-log-<session>.txt` in the git common dir), then removes the log.

**What stays the same:**
- **The weight.** A command weighs what a session weighed, 1, and only from the agents' room. So no host is charged more at any moment than today, and a check inside always finds the gate's rest (`slot_range()`).
- **The readers.** The queue, the holds, `machine_use()` and the board need no change (R12).
- **The weight is the plugin's.** No host key sets it and no key is added.

**Edge cases:**
- **No pool:** both paths run unlimited, as today.
- **A session that fails:** the audit runs if there is a stream, and the log is removed either way.
- **An agent that runs `command-run` itself:** it only queues for a slot it would have been charged anyway.
- **An agent that wants to skip:** it can't, because the hook comes from argv, outside its tools, and an edit to the worktree's settings mid-session doesn't change the hooks the session started with *(harness)*. If it does manage to skip, R11 turns the feature off.

**What an agent's command now behaves like.** It runs in a child shell (`SHELL` or `bash`), not the tool's own shell. Two things change for agents:
- A `cd` inside one call no longer carries to the next.
- Aliases and functions from the person's shell snapshot aren't seen.

The commands' text, output and exit are unchanged.

## Contracts touched

- **`factory.py agent` is the one place the factory runs `claude`.** `_claude_version()` runs only on the `agent` command's path (inside `agent_hold()`), beside `_claude()`. `command-hook` and `command-run` never run `claude`.
- **The host commands `_run_check()` runs.** The agent's own commands aren't host commands: today they run in the session's Bash, and `command-run` runs them in the same place. `command-run` is not a new place the factory runs a host's `[commands]`.
- **`child_env()` and `take_markers()`.** `command-run`'s child gets `child_env()`, so no loop marker or `ROUND_ENV` reaches it. Only `SDLC_CPUS` and `MACHINE_HELD` are set over it, and `MACHINE_HELD` is set for the agent's own command, as the session got it before.
- **Core's one hook (`test_sdlc_loads_nothing_from_plugins`).** Untouched. The hook is given per session on argv. Neither `hooks/hooks.json` nor a hooks file in `plugins/factory/` is added.
- **The evidence record (`evidence_problems()`, `session_calls()`).**
  - The record reads the model's `tool_use` input and the tool's result.
  - The command text in the assistant message stays the model's *(harness)*.
  - The output is the command's, byte for byte (R6), and so is the exit (R5).
  - `ECHO_EXIT_RE`'s `; echo "exit: $?"` runs inside the same child shell, so its last `exit:` line still means what it meant.
  - The one new exit, `COMMAND_BUSY_EXIT`, is a call that truly didn't run.
- **`[machine]` keys' meaning.** `slots` still bounds every step. `gate_jobs` is unchanged. No key is added.
- **The scripts run on Windows.** Per-command holds are off on Windows (R1). The new code still loads and passes `test_windows.py` (R14).
- **Never `shell=True`, only `_sh()`.** `command-run` runs `[SHELL or bash, "-c", command]` as an argv list, not `shell=True`, and not `_sh()`'s `sh -c`. `sh` would break a command the agent wrote for its own bash or zsh. **This is a second shell launcher beside `_sh()`.** It runs only the agent's own command, never a host's. The plan should check that `test_windows.py`'s `_sh()` pin reads it as such, or extend that pin to name it, rather than bend it quietly.
- **Agents that judge have no Write, and an agent can't widen its permission mode.** The hook never returns a permission decision (R4), so the base branch's `mode` still judges every call.
- **Policy text that changes.** AGENTS.md's factory paragraph says every heavy step, "an agent session" included, holds its weight. It changes to say a session's **commands** do, with the fallback (R13). This states the new mechanism. It is not a relaxed invariant.

## Alternatives rejected

- **Take slots in `PreToolUse`, free them in `PostToolUse`.** A lock dies with the hook's process. Keeping it means a detached holder that outlives the hook. Such a holder is orphaned when `PostToolUse` never fires (an interrupted call, a crashed session). It frees a background command's slots as soon as the command starts. Windows can't hand the lock over. The wrapper holds the lock in the one process whose life is the command's.
- **Hooks in `plugins/factory/hooks/hooks.json` or the agents' frontmatter.** These would fire in the person's own sessions too, wherever the factory is enabled or an agent is used. Passing the hook on argv keeps it to sessions `factory.py agent` starts.
- **Weighing commands by kind (a test runner at the gate's weight, `git` and `ls` at 0).** A command's name says nothing about its load: `git commit` runs hooks, `make` runs anything. And the per-kind figures 360 would measure aren't on the base branch. One slot a call charges no more than today's session at any moment. Weights by kind can follow once measured.
- **Keeping the session's hold and adding the commands'.** That charges the same work twice and keeps the idle hold the intent removes.
- **Detecting support only by the audit, with no version gate.** Then the first session on an unsupported harness runs its commands unbounded where they are bounded now, which the intent's constraints refuse. The version gate stops that. The audit catches what the version can't show: a host's `disableAllHooks`, or a hook that fails.
- **Running the command in the tool's own shell, behind a holder started by a prefix.** This would keep `cd` and aliases. But the lock would have to outlive the process that took it, which is the first alternative's problem again.
- **A host key to turn it off or set a weight.** The intent says the weight is the plugin's, and the fallback is automatic.

## Verification

Run unattended, by the gate:

- `./check.sh`: ruff, the format check, the whole suite and `claude plugin validate --strict` all pass.
- `uv run --group dev pytest -q tests/test_machine.py tests/test_gate_queue.py tests/test_factory_agent.py tests/test_feature_map.py tests/test_windows.py`: every test R1–R14 names passes, and every test already in those files passes unchanged. That includes `test_a_ui_review_holds_two_slots_before_its_screenshots`, `test_a_check_inside_an_agent_counts_the_agents_hold` and `test_an_agents_wait_is_not_in_its_time`, which run under the fallback.

The person's (paid, or needing a real harness), before landing:

1. **Run one real factory build on a `[machine] slots` pool**, with Claude Code at or past `COMMAND_SLOTS_FROM`. Healthy looks like this:
   - The board's strip shows `agent` slots in use only while a builder's or reviewer's command runs, and none while they think.
   - No `sdlc-factory-command-slots-off.json` appears in the git common dir.
   - The build's `build/*.evidence.md` cite the commands as the agent wrote them, with their real exits.
   - The session hits no permission refusal on a wrapped command under the base branch's `mode`.
2. **Save one real `PreToolUse` hook input from that run as a test fixture**, so R4's test reads the harness's real shape, not the spec's (the review's *A transcript's shape assumed, not read*).
3. **Compare a run of several builds and a landing with the intent's run.** Load should stay near the core count, and gates should wait less: `runs/machine-waits.jsonl`'s `pool` seconds for `gate` rows go down.
4. **Time a builder's round before and after.** Every Bash call now costs two `uv run` starts. If a round's wall time goes up by more than its gates' wait went down, say so before landing.

