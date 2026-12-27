---
id: 629
slug: stop-one-agent-session
kind: spec
created: 2026-12-27
updated: 2026-12-27
---

# 629 — Stop one running agent session · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

R1. `factory.py stop <NNN> [--role <role>]` ends the one live agent session it names on that change. It writes a stop request for that session. The running `factory.py agent` checks for that request at least once every `STOP_POLL` (1 s) and ends its `claude` child within `STOP_GRACE` (10 s) after seeing it. `stop` waits up to `STOP_WAIT` (30 s) for the session's busy lock to go free and prints `ended: true`, or `ended: false` with a line saying the request stands. Test: a real `factory.py agent` runs under a fake `claude` that streams one assistant event and then sleeps. `stop` must end it with `ended: true`, and the test fails if the agent is still running after `STOP_WAIT`.

R2. The stopped `agent` exits 1. Its JSON names the change, task, role and session, and its `problem` begins with `stopped by the person` (`PERSON_STOPPED`). On exit its machine hold, its busy lock, its session record and its stop request are all gone. Test: after R1's stop, the change's busy glob, session-record glob and stop-request glob are empty, and the problem starts with that phrase.

R3. A stopped session always adds one row to `runs/costs.jsonl`, marked `"stopped": true`, with its session, role, model, `started`, `ended` and the run's `purpose`/`task`/`round`. If the stream holds `result` events, the figures come from them (`_figures()`). If not, the token counts are summed from the `assistant` events' `message.usage`, counting each `message.id` once, and `cost_usd` is null, so `run_cost()` counts the session as `unknown` rather than free. Test: built from the shape of a real stream (`tests/fixtures/stream-two-replies.jsonl`'s events), cut before its `result` and then left whole. It fails if the cut stream records no row, counts a message's usage twice, or gives a cost.

R4. When the stopped session's change is at `stage: build` and its task is a build-loop task (not in `LAND_TASKS` or `PATCH_TASKS`), `agent` writes `runs/stopped-by-person.md` (`run_records.PERSON_STOP`) before it exits. The record holds `ROLE:`, `TASK:`, `ROUND:`, `SESSION:` and `AT:`, and the records ledger vouches for it before it is written. A first spec draft (`stage: plan`) gets no record: only the person's own `/sdlc-factory:build` drafts it again. Test: the record's lines and its vouching after a stopped `build`, and no record after a stopped `spec` at `stage: plan`.

R5. `verdicts` reads an unspent, vouched `runs/stopped-by-person.md` as `next: stop`, `way: rerun`. Its one problem names the role, the task, the round and `stopped by the person`. A record the ledger doesn't vouch for is also a stop, and its problem says the script didn't write it. A spent record (R7) reads as nothing. Once `verdicts --record` has written `runs/stopped.md`, `runs/owed.md` reads `OWED: person`, and `sweep` never lists the change `stalled`. Test: each of the three record states, plus the owed and sweep reading after `--record`.

R6. For a change with an unspent record, `start <NNN> --for build` gives `stopped` (`role`, `task`, `round`, `at`). The question's opening says the yes runs that step again, the one the person stopped at `at`. Test: `start`'s JSON and the question's opening, and no `stopped` once the record is spent.

R7. `factory.py rerun <NNN>` spends the record. It appends `RERUN: <UTC stamp>`, vouched before it is written, and after that `verdicts` names the step the loop would have named without the record. It is refused, writing nothing, in an agent's session (`_agent_refusal()`), as autopilot's child (`autopilot_running()`), with no record, with a record already spent, and with a record the ledger doesn't vouch for. Test: the spend, each refusal, and the `verdicts` reading before and after.

R8. `stop` refuses, writing nothing and ending nothing, in each of these cases, with a line saying why:
- in an agent's session, or as autopilot's child;
- for an id that names no change;
- with no live session on the change (`no agent session is running on <NNN-slug>`);
- with a `--role` that names no live session;
- with two or more live sessions and no `--role` (it lists their roles);
- for a session whose task is a landing or patch task (it names `train --cancel` for a landing's loop).

A session counts as live only while its busy lock, the one with the same token, is held (`_ticket_alive()`). A session record whose lock is free never counts. Test: one case each, including a record whose lock is free with a request never written for it.

R9. Nothing else is stopped. A `gate`, `check` or `precheck` holding the change's busy lock has no session record, so `stop` refuses and the step runs on. Another change's session runs on. With two reviewers running, `stop --role <one>` ends that one and the other files its reply. Test: the three cases, with fake commands under real busy locks.

R10. `stop` signals no process. It runs no subprocess, calls no `os.kill`, `killpg` or `claude stop`, and reads no pid. Only the `agent` that started the `claude` child ends it. Test: a source scan of `cmd_stop()` and what it calls in `factory.py`, which fails on any of those names.

R11. The agent ends its child the same way on every platform. On POSIX it sends `SIGINT` to the `claude` child, waits `STOP_GRACE`, then calls `kill()`. On Windows it calls `terminate()`. Either way it reads the stream written so far. `signal` is imported only inside the function that sends it, and the `Popen` names `encoding="utf-8", errors="replace"`. Test (marked `portable`): `_claude()` run on `sys.executable -c` with a child that prints one stream line and sleeps, with a stop request already in place. It returns `STOPPED_EXIT` and the problem, plus the line read. `tests/test_windows.py`'s existing scans cover the import and the encoding.

R12. The three-hour timeout behaves as before, now checked inside the same poll: past `run_records.AGENT_TIMEOUT` the child is killed and `_claude()` returns exit 124 with the same problem text and no figures. Test: `AGENT_TIMEOUT` patched to a second, against R11's sleeping child.

R13. No skill grants the stop. No skill's `allowed-tools` holds a rule matching `factory.py stop`. The build skill's allowed-tools hold `factory.py rerun *`, which `rerun.md` uses. Test: in `tests/test_skills.py`, on the shape of `test_setup_commit_is_never_allowed_unasked`.

R14. When `_busy()` sweeps a change's dead locks older than `BUSY_STALE`, it also removes session records and stop requests whose token's lock is gone, and never one whose lock is held. Test: a dead and a held token side by side.

R15. The build skill says how the person's stop is run and spent: `checks.md` section `## The build skill runs the person's stop on their word`. It checks four things:
- `words.md` has a section for the person's words to stop a change's agent. It names `factory.py stop <NNN> [--role <role>]` in prose, never in a bash block, and says no rule grants it, so the harness asks them first. It says the supervisor never runs it on its own reading, and after the stopped `agent` exits, it reads the script once (step 2) so the stop is recorded as the person's.
- `SKILL.md`'s pointer to `rerun.md` names `stopped`.
- `rerun.md`'s Step 3 runs `factory.py rerun <NNN>` after a yes on a `start` that gave `stopped`, before step 2.
- `words.md` says a direction told before the rerun reaches the stopped role at its next step.

R16. The factory README covers the stop: `checks.md` section `## The factory README names the stop`. *Mechanism* names `stop` and `rerun`, the session record and stop request in the git common dir, and `runs/stopped-by-person.md`. *Autopilot* says autopilot never spends a person's stop.

## Design

**How the stop reaches the session: a request file the agent reads, never a signal from outside.** This follows `train --cancel`, which writes `TRAIN_CANCEL` for a running loop to read between steps. Here the reader is `_claude()`'s own wait. Nothing outside the `agent` process ever ends a process, so no pid is ever read from a file and no signal is sent across processes. That is how the intent's constraints on pid reuse and Windows are met.

**The busy token.** `_busy()` already makes a lock named `BUSY_NAME.format(change, token)` and holds it for the life of every `agent` about a change (435). Once it holds the lock, it also publishes the token in a module global, `BUSY_HELD = {"change", "token"}`, and clears it on the way out. The lock file's content stays the pid alone, as 468 R3 and `machine_pool._factory_roots()` read it (`text.isdigit()`).

**The session record.** Just before `_claude()` runs, `cmd_agent()` writes `sdlc-factory-session-<change>.<token>.json` into `_slot_dir(root)`, the git common dir. It holds `role`, `task`, `round`, `session` and `started`, and `cmd_agent()` removes it in a `finally` once the session ends. The record is written only while `BUSY_HELD` names this change, so an in-process call with no lock, or a lock `_busy()` couldn't take, has no record and can't be stopped (R8).

**`cmd_stop(root, ident, role)`.** It runs the refusals (R8) first. It then globs the change's session records and keeps those whose same-token busy lock `_ticket_alive()` reports held. It narrows by `--role` and refuses landing and patch tasks. It writes `sdlc-factory-stop-<change>.<token>.json` (`{"at": <stamp>}`) atomically (`_write_atomic()`), then polls `_ticket_alive()` on that lock every 0.2 s for up to `STOP_WAIT`. It isn't in `BUSY_STEPS`, so it takes no busy lock itself, and it isn't in `OWED_WRITERS`: the stopped `agent`'s own `_record_owed()` runs as that `agent` ends.

**`_claude()`.** `subprocess.run(..., timeout=AGENT_TIMEOUT)` becomes `subprocess.Popen` with the same arguments, followed by a loop of `proc.communicate(timeout=STOP_POLL)`. Python keeps the output read so far across each `TimeoutExpired`. After each timeout the loop checks two things:
- The stop request: `SESSION_STOP["request"]`, a module global `cmd_agent()` sets, so a test's stand-in for `_claude()` keeps its two-argument signature. If the request is there, the agent ends the child as R11 says, collects the rest of its output, and returns `STOPPED_EXIT` (130) with `PERSON_STOPPED` as the problem, the figures R3 says, and the calls `evidence.session_calls()` reads from the partial stream.
- The clock: past `AGENT_TIMEOUT`, it does exactly what the timeout path does today (R12).

Any other exception kills the child and re-raises, as `subprocess.run` did. The child stays in the agent's own process group, as now (see *Alternatives rejected*). The per-command wrapper, hook and stage file are cleaned up in the existing `finally`, unchanged.

**`cmd_agent()` on a stop.** On a stop it takes the existing `problem` path: `_unrecord_mend()`, the outside-rerun line dropped, and the problem emitted. Before emitting, it records the cost row unconditionally for a stop (`record_cost(..., tagged | {"stopped": True})`). It then writes the R4 record through `_vouch()` when the change is at `stage: build` and the task is a build-loop task, and removes the stop request. A `PERSON_STOP` that can't be vouched or written adds `; couldn't record the stop: <error>` to the problem. Without the record, a later `sweep` could hand the step back to the supervisor, so the person has to know.

**The record and the loop.** `run_records.PERSON_STOP = Path("runs") / "stopped-by-person.md"`, with its key regexes in `run_records.py`, as every record's are; `tests/test_modules.py`'s name list gains them. `run_state.loop_state()` adds `person_stop_problems(root, folder)` to `problems`. That reader is `factory.py`'s, because `start` reads it too, and its shape follows `edit_problems()`: an unvouched record is a stop, a record with `RERUN:` is nothing, and anything else gives one problem. Because none of its problems is a reply's or a park's, the existing way rule reads `rerun`, and `WAYS["rerun"]` already words it. `owed_by()` already makes a recorded `rerun` stop the person's, so `sweep`, `status` and the board need no change: they show the stop through `runs/stopped.md` as they do any other. `run_state`'s docstring list of the state files it reads gains this one.

**The rerun.** `start --for build` adds `stopped` alongside `reask` (`start_reask()`'s neighbour, `start_stopped()`), and `gate_question()`'s opening names it. After the yes, `rerun.md` runs `factory.py rerun <NNN>`, the post-yes write, as `fable` and a reask's sessions are. Then step 2's `verdicts` names the stopped step again. The step runs as its task always does: a `build` is a fresh session, and a `rework`, `fix`, `decided` or `mend` resumes the builder's newest session (`RESUMES`), which is the stopped one. A spent record stays in `runs/` as history and is committed with the folder.

**What the stop never touches.** It leaves the worktree as the session left it. It doesn't change `stage:`, files no reply, and touches no other change's lock. A `gate`, `check` or `precheck` holds a busy lock but has no session record, so it is invisible to `stop`.

## Contracts touched

- **The busy lock (435; 468 R3: its file holds the holder's pid, a root of the factory's own memory).** Unchanged: the file still holds the pid alone, and `_factory_roots()` reads it as before. The new files sit beside it under the same name scheme (`<change>.<token>`, the dot keeping one change's glob off another's longer slug). They are proved live only through that lock, and the stale sweep (R14) removes them by the same rule.
- **`factory.py agent` is the one place `claude` runs.** Still true. The `Popen` replaces `subprocess.run` inside `_claude()`, and `stop` runs nothing.
- **No agent edits or stops another's work; `tell` and `instruct` are refused in an agent's session.** `stop` and `rerun` get the same refusal through `_agent_refusal()`, plus `autopilot_running()`. This is a guard against accidents, as AGENTS.md says of the marker, not a boundary against a same-user process.
- **The scripts run on Windows (`tests/test_windows.py`).** `signal` is imported inside the one function that sends it. The new `Popen` names `encoding="utf-8", errors="replace"` and no `shell=`. Windows ends the child with `terminate()`. Every `write_text` passes `newline="\n"`. R11's test is `portable`.
- **Narrow `allowed-tools`; no command that kills a process is in `ALLOW_RULES` or a skill's `allowed-tools`.** `ALLOW_RULES` is `sdlc.py`'s alone and gains nothing. No skill gets a `stop` rule (R13), so even the supervisor, acting on the person's word, goes through the harness's prompt. `rerun` only spends a record behind the build question's yes, so it gets a rule.
- **Writing skills: one WAIT, nothing written before it.** `rerun` runs after the yes, as `fable` does. `stop` is a command, not a skill step behind a question. The supervisor runs it only on the person's words, as it runs `tell`, which AGENTS.md's *Output checks* covers: a plain request is consent to the step it names. Its request file is state in the git common dir, like the busy lock, and never an artifact, so AGENTS.md's list of writes made with no WAIT is unchanged.
- **Records are verdicts only while the ledger vouches for them (`vouched()`).** `runs/stopped-by-person.md` and its `RERUN:` line are vouched before they are written. An unvouched one stops the run rather than being trusted.
- **Autopilot never…** It never spends a person's stop (`rerun` refuses as its child), so a stopped change in an autopilot run stays stopped for the person. Autopilot's docstring and the README's *Autopilot* gain the line.
- **A state an off-path end leaves that no step clears (`.sdlc/REVIEW.md`).** There are three ways out. The rerun's yes spends the record through `rerun`. A ship by hand commits the record as history, and `/sdlc:ship` doesn't read it. A drop removes the folder.

No invariant needs to change.

## Alternatives rejected

- **A signal from `stop` to the pid in the busy lock.** The lock is held by any `BUSY_STEPS` command, not only `agent`, and doesn't say which role or task holds it. A signal to `factory.py agent` would also need a handler that turns it into an exception inside `subprocess.run`, and Windows has no `SIGTERM` handler: `os.kill` there is `TerminateProcess`, which would leave `claude` running with no parent. The request file avoids all of that and works the same on every platform.
- **The child's own pid written beside the lock, for `stop` to kill.** That is the "pid read from a file" the intent forbids. A file outliving its process can name a reused pid, and it would make `stop` a second place that ends a factory process.
- **`claude stop <id>`.** It stops background sessions only, and the factory's are `claude -p` children (intent, *Adds or removes*).
- **Starting `claude` in a process group of its own (`_own_group()`, ended by `_kill_group()`, as a host's gate is, 458).** It would end the session's Bash commands along with it. But killing the supervisor's background task, which today stops a session by taking the whole group, would then leave `claude` running unsupervised, and that is the very way out the intent relies on. The stop keeps the group and asks `claude` to stop with `SIGINT` first, so it can end its own tools.
- **A stopped step reading as a failed session, as today.** `runs/owed.md` would name the step the supervisor's, and after `STALL_MINUTES` `sweep` would hand it back to the supervisor, which would start the stopped session again unasked. A person's stop has to be the person's until they say otherwise.
- **The person removing the record by hand, as `runs/edited.md` asks.** The intent's outcome is that the rerun's yes approves the rerun, so the yes spends the record. The supervisor removing a file by hand would also be a write no question showed.
- **The subtraction: lowering `AGENT_TIMEOUT` instead.** A shorter timeout ends healthy long builds too, and still can't stop one gone wrong in its first minutes. The timeout stays as the backstop for a hung session.
- **A stop button on the board, or a stop offered by `sweep`.** The board writes nothing and starts no process, and `sweep` is read-only (AGENTS.md, *The board*). The command is enough, and the board already shows the resulting stop.
- **Stopping landing and patch sessions too.** Their stops are read by `land-verdicts` and `patch-verdicts` and by a train's loop, which this change doesn't touch. A landing's loop already has `train --cancel`. Left out rather than half-done, and named as a question.
- **Recording partial figures on a timeout as well.** The intent asks for the stop only. The timeout's return stays as it is (R12).

## Verification

- `./check.sh`: ruff, the format check, the whole suite and `claude plugin validate --strict` all pass, with the new tests collected (none of them skipped on macOS or Linux).
- `uv run --group dev pytest -q tests/test_factory_stop.py` (the new tests for R1–R12 and R14), `uv run --group dev pytest -q tests/test_skills.py -k stop` (R13) and `uv run --group dev pytest -q -m portable -k stop` (R11): all pass.
- `uv run --quiet --script plugins/factory/scripts/factory.py accept <NNN>` from the change's checkout runs `checks.md`'s two sections (R15, R16), each exiting 0.
- **The person's, a paid run:** start a real build on a scratch change and stop its builder with `factory.py stop <NNN>` mid-session. Healthy looks like this:
  - `ended: true` within about 15 s;
  - `ps` shows no `claude` or Bash-tool child of that session left;
  - `runs/costs.jsonl` holds a `"stopped": true` row;
  - `verdicts <NNN>` reads `stop`, `way: rerun`;
  - `/sdlc-factory:build <NNN>` asks to run the builder again, and after the yes the build carries on.

  Also note whether `claude -p` wrote a `result` event after `SIGINT`. If it did, the row has a cost. If not, the row has tokens only, and R3's fallback is the one in use.
- **Boundaries.** It always records a stop it carried out and leaves the worktree as it is. It asks first: the harness prompts before `stop` runs, since no rule grants it. It never signals a process from outside the `agent` that started it, never stops a gate, check, train loop or another change's session, and never runs a stopped step again without the rerun's yes.

