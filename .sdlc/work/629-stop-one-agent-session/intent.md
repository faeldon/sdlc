---
id: 629
slug: stop-one-agent-session
tier: 2
impact: minor
stage: shipped
created: 2026-12-27
opened: 2026-12-27T05:46Z
updated: 2026-12-27
shipped: 2026-12-27
idea: 2026-12-27-13
depends_on: [614, 625]
serves: [O3]
origin: self
---

# 629 — Stop one running agent session

## Problem

Once `factory.py agent` starts a session, nothing ends it early but two blunt tools. The three-hour
`AGENT_TIMEOUT` on its `subprocess.run` ends a session that has hung, three hours later. A train's
`--cancel` stops the landing loop between steps, never a session inside a step, and a build has
nothing like it. So a builder that has gone wrong (rewriting files it was never asked to touch,
looping on a failing check, burning tokens on a misread spec) runs on until it finishes or times
out, while the person watches the cost grow. The only stop today is killing the background task or
the process by hand, which leaves no record of why the step ended: the supervisor then reads a
session that failed, not one the person stopped, and the next reading can't say what to do. 624
noted that `claude stop` does this for a background session, which the factory's sessions are not.

## Outcome

- The person can stop one change's running agent session with one command, naming the change
  (and the role, when more than one of the change's sessions is running, as reviewers are), and it
  ends within seconds.
- The stopped step ends as `stopped by the person`: `factory.py agent` exits with that problem, its
  cost so far is recorded in `runs/costs.jsonl` as for any session, the busy lock is freed, and
  `verdicts` names the way on (rerun the step, which a rerun's yes approves) rather than reading a
  failed session.
- Nothing else is stopped: another change's session, a gate, a check or a train's loop, and a
  change with no session running is refused with a line saying so.
- The command is never run by an agent and is in no skill's `allowed-tools`: it kills a process, so
  it is the person's, or the supervisor's on the person's word.

## Adds or removes

It adds one command. A built-in does it only for background sessions (`claude stop <id>`), and the
factory's are `claude -p` children of `factory.py agent`, so the stop has to reach that process.
Killing the background task by hand already stops one, so this adds the record and the clean end
rather than the ability; what it would remove is the need to find the right process and to explain
afterwards why a step failed.

## Affected

- **Area:** the factory's agent runs.
- **Files & components:** `plugins/factory/scripts/factory.py` (`_claude()`'s run of the session,
  `_busy()` and its lock file, which holds `factory.py`'s pid, a new `stop` command),
  `scripts/run_records.py` if a stopped step needs its own reading in `loop_state()` or
  `STAGE_LIFECYCLE`, `plugins/factory/skills/build/SKILL.md` and `words.md` for the person's "stop
  it", the factory's README, and tests, `tests/test_windows.py`'s rules included.
- **Downstream:** `sweep`, `status` and the board, which read a step's state through
  `run_records.py`.
- **Contracts:** the busy lock (435, 468 R3: its file holds the holder's pid, a root of the factory's
  own memory); `factory.py agent` as the one place `claude` runs; no agent edits or stops another's
  work; the scripts run on Windows, where signals differ; no command that kills a process is in
  `ALLOW_RULES` or a skill's `allowed-tools`.

## Constraints

- Stop only a process the factory started for that change's step, proven by its busy lock, never a
  pid read from a file alone: a stale file can name a pid the OS has given to another process.
- Never `claude stop` on a session that isn't a background one, and never a stop of the person's
  own interactive session.
- No uncommitted work is touched: the stop ends the session and leaves the worktree as it is; what
  the session wrote stays for the next round's reviewers, or the person, to see.
- Works on Windows, or refuses there with a line, never imports `signal`-only APIs at the top.

## Open questions

- ~~How does the stop reach the session: a signal to `factory.py agent`, which ends its `claude`
  child and records the stop, a stop file it polls while the session runs, or the child's own pid
  written beside the busy lock?~~ Resolved: a stop request the running `agent` polls, keyed by the
  busy lock's token; no signal from outside and no pid read (spec R1, R10, R11).
- Does a stopped step count against `factory.max_runs` and the round's limits, and does its rerun
  resume the stopped session (`--resume`) or start a fresh one?
- ~~Should `sweep` and the board offer the stop on a change they read as stalled, or is the
  command alone enough?~~ Resolved: the command alone; both already show the resulting stop
  (spec, *Alternatives rejected*).
