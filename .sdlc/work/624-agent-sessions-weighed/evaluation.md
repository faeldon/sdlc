# Evaluation: `factory.py agent` against Claude Code's background sessions

> Read on 2026-12-27, Claude Code 2.1.352, from the snapshot `.sdlc/reports/harness-2026-12-27.json`
> and each command's own `--help`. No session was started with a background flag, and nothing
> paid was run. What the help leaves unsaid is written as unknown.

## What was read

- **The built-ins, on this install.** `claude --help` (`--bg, --background`, `-n, --name`,
  `--resume`, `--session-id`, `--output-format`), `claude agents --help`, `claude attach --help`,
  `claude logs --help`, `claude stop --help`, `claude respawn --help`, `claude rm --help`, and
  `claude agents --json --all`, which lists sessions and starts none. The snapshot's `session`
  part lists `SendMessage`, `ListAgents`, `TaskStop` and `Monitor` among a session's tools by name
  only; no help for them can be read outside a session, so what they do beyond their names is
  unknown here.
- **The factory.** `cmd_agent()`, `_claude()`, `_stream()`, `_figures()`, `record_cost()`,
  `vouched()`, `watched_texts()` and `session_edits()`, `child_env()`, `agent_hold()` and
  `machine_pool.py`, `_busy()` and `busy_live()`, `command_audit()` (all in
  `plugins/factory/scripts/factory.py` but `machine_pool.py`), and the `HEAD` check in
  `run_state.py` (`head_moved`, read by `verdicts`).

What the help says, in short:

- `--bg`: "Start the session in the background and return immediately. Prints the id that
  `claude attach`, `logs`, `stop` and `rm` take; `claude agents` lists them. With --resume
  <session-id>, continues that session in the background under the same ID, or starts a copy and
  says so when the session is already running."
- `claude agents --json`: "Print active sessions (interactive and background) as a JSON array and
  exit". On this install each row holds `cwd`, `id`, `kind`, `name`, `pid`, `sessionId`,
  `startedAt` and `state` (`done`, `blocked`) or `status` (`idle`, `busy`): no exit code, no cost,
  no reply.
- `claude logs <id>`: "Print the background session's recent terminal output": a terminal's
  output, not the `stream-json` events.
- `claude stop <id>`: stops one, its conversation kept. `respawn`: restarts one on the current
  binary. `rm`: removes one from the list "and delete[s] its worktree".
- `--output-format`: "only works with --print". Whether `--bg` can be given with `--print` and
  `--output-format stream-json` the help doesn't say: **unknown**.

## Part by part

| Part | How the factory does it | Built-in that might | Covers? | What moving it would lose |
|---|---|---|---|---|
| Start one session for one step, on its agent, model, effort and permission mode | `cmd_agent()` builds the argv, `_claude()` runs it with `subprocess.run` | `claude --bg` with the same flags | **partly**: `--bg` starts a session and returns; whether it takes `-p` with `stream-json` is unknown | the reply and stream the run waits for (below); the run's exit |
| The reply, filed where `verdicts` reads it | `_stream()` reads the replies; `cmd_agent()` picks the one that `holds()` the role's answer, scrubs it (`_placeholders()`, `_own_folder()`, `_host_redacted()`) and writes it to the round's file | none: `claude logs` prints "recent terminal output" | **no** | the reply as text, chosen past a background notice's late reply, redacted before it is committed |
| The evidence record, verdict and decision lines | `evidence.session_calls()` from the stream, `evidence.staged_calls()` with the wrapper's stage exits, `_record_evidence()` | none | **no**: needs the `stream-json` events | every `## Evidence` citation's exit, so every builder and resolver report |
| The worktree | the session runs with `cwd` at the change's worktree, made by `sdlc.py new` | `--bg` runs in a worktree of its own, which `rm` deletes; `--worktree` exists apart | **no**: the factory's worktree is the change's, kept across every role and round; one per session would split it | the change's one tree, and its uncommitted state between rounds |
| The session resumed per role | `--session-id` new or `--resume` the role's last, kept in `runs/<agent>.sessions` | `--bg --resume <id>` "continues that session in the background under the same ID" | **partly**: resume is kept; the per-role record of which id to resume is still the factory's | nothing, if `--bg` took the rest; the role's ledger stays either way |
| The cost, read from the stream | `_figures()` sums each `result` event's `usage`, `duration_ms`, `num_turns`, takes the last `total_cost_usd`; `record_cost()` writes `runs/costs.jsonl` | none: `claude agents --json` carries no cost | **no** | every figure `run_cost()`, close's `measure` and the retrospective read |
| The exit the supervisor wakes on | `factory.py agent` exits when the session does; the build skill runs it with `run_in_background` and is woken on that exit | `--bg` returns at once; `claude agents` shows `state: done`; the `Monitor` tool, by name | **partly**: a `done` state is shown, but no exit code or failure; whether `Monitor` can wait on a session is unknown | the failure a non-zero exit, no `result` event or an error result says (`_claude()`) |
| The records ledger vouching for a reply | `vouched()` and `_vouch()`: a line naming the change, the path and the file's hash | none | **no** | the rule that a reply is a verdict only once the script wrote it |
| The stop when `HEAD` moves | `run_state.py` compares `HEAD` with `fresh`'s `head` (`head_moved`) at every `verdicts` | none | **no** | the stop on an agent's commit |
| The machine's slots | `agent_hold()`, per-command holds through `CLAUDE_CODE_SHELL_PREFIX` and `command-run` (`machine_pool.py`) | none; `--bg` sessions run as many as are started | **no** | the bound on load that lets several builds share one machine |
| The busy lock `sweep` reads | `_busy()` holds it, `busy_live()` reads it | `claude agents --json` lists live sessions with their `cwd` | **partly**: it shows a session running under a worktree, not which change's step or that a step is held | `sweep`'s step owed per change, and a lock the OS frees however the step ends |
| The person's writes watched across an editing session | `watched_texts()` before, `session_edits()` after | none | **no** | the stop on an agent that changed `decisions.md` or another `WATCHED` file |
| The audit of the session's commands | `command_audit()`: the stream's shell calls against `command-run`'s log | none | **no**: needs the stream | the fallback to whole-session holds when a call ran outside its wrapper |
| The child environment | `child_env()` on `host_env()`, with `SDLC_CPUS`, without the loops' markers | none: a `--bg` session's environment is not settable from its help, beyond `--settings` | **unknown** | the guard that no session is one of a loop's own children |
| Stopping a session | `run_records.AGENT_TIMEOUT` (three hours) on the `subprocess.run`; a train's `--cancel` | `claude stop <id>`, the `TaskStop` tool by name | **partly**: a stop by hand, never a time limit | nothing the factory needs; a stop by hand is a gain the factory doesn't offer |
| Messaging a running session | none: a session gets one prompt and runs to its end | the `SendMessage` tool, by name | **no overlap in use**: the factory never talks to a session mid-run; the person's direction waits for the next round | nothing |
| Watching a running session | none: the stream is read once the session ends | `claude logs <id>`, `claude attach <id>` | **no overlap in use** | nothing; a view the factory lacks |

## Cost

The figures are the 792 agent runs in `runs/costs.jsonl` of the 60 latest changes that landed with
one, read from each `Close` commit's first parent. Each run's median cost and minutes, by role:
builder 143 runs, $4.63, 13.8 min; spec-writer 31, $3.08, 6.9; security 70, $0.55, 1.0; every other
reviewer, the arbiter, approver, resolver and marshal $0.12 to $0.20 and under a minute. A resumed
session's `total_cost_usd` includes its earlier runs (`_figures()`), so the builder's median is high
by its resumes. Starting the factory's own `claude -p` costs nothing beyond the model's tokens.

A background session's own cost is **unmeasured**: its help names no cost, and `claude agents
--json` reports none. The model tokens would be the same for the same prompt; what a background
session adds (its own process, its view in `claude agents`) is unknown. Settling it needs paid runs
on both sides, which is **the person's to run**, not an agent's:

```sh
claude --bg -n cost-probe -p "<a reviewer's prompt>" --agent sdlc-factory:reviewer-code \
  --model sonnet --output-format stream-json --verbose --session-id <uuid>
```

beside the same `factory.py agent <id> --task review --role code` on the same build, comparing the
session's transcript usage with the factory's `runs/costs.jsonl` row. It settles whether `--bg`
takes `-p` with `stream-json` at all, and whether its cost differs. Until then the cost side argues
for neither.

## Behaviour

Of what the factory relies on, a background session keeps one, the session resumed under the same
id, and shows one more in part, that a session is running and when it is `done`. It loses the rest
as far as this install shows: the reply as text, the stream the evidence, the cost and the command
audit are read from, and the exit code and failure the supervisor wakes on. Its worktree is its own,
deleted by `rm`, where the factory's every role works in the change's one worktree. The guards
around the call (the ledger, the `HEAD` stop, the slots, the busy lock, the watched writes, the
child environment) have no built-in counterpart; they sit around whatever starts the session and
would stay the factory's either way.

## Availability

`--bg`, `claude agents`, `attach`, `logs`, `stop`, `respawn` and `rm` are present on 2.1.352, the
only snapshot taken; the earliest version that carries them is **unknown**, with no earlier snapshot
to compare. The factory's own call needs 2.1.346 for per-command holds (`COMMAND_SLOTS_FROM`) and
runs on any `claude` with `-p` and `stream-json` before that. Whether background sessions are
offered on every plan, or through every provider (Bedrock, Vertex, a gateway), the help doesn't
say: **unknown**. `--cloud` and `--remote-control` sit beside them, so some of what they do may
lean on the hosted service; that too is unknown here.

## Verdict

**Keep.** `factory.py agent` keeps its own headless `claude -p` call. A background session covers
starting a session and resuming it, which the factory already does in one flag, and misses what the
factory's call exists for: the reply, the stream and the exit, from which every record and stop is
made. A wrap would put `--bg` under the same records while losing the stream they are read from, and
its worktree per session would split the change's one tree. Nothing here is swapped. The parts a
built-in could take over later are proposed as seeds in `notes.md`.

Markers set in `docs/FEATURES.md`'s `factory` entry, each `keep`: `cli:agents`, `cli:stop`,
`flag:--bg`, `tool:SendMessage`, `tool:ListAgents`, `tool:TaskStop`, `tool:Monitor`.
