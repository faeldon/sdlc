---
id: 786
slug: autopilot-cancel-and-resume-say-what-happened
tier: 1
impact: patch
stage: shipped
created: 2026-12-31
opened: 2026-12-31T03:50Z
updated: 2026-12-31
shipped: 2026-12-31
idea: [2026-12-31-43, 2026-12-31-42, 2026-12-31-44]
depends_on:
serves: [O6]  # proposed from 2026-12-31-43: O6 (Trusted autonomy)
origin: self  # proposed from 2026-12-31-43
---

# 786 — An autopilot cancel always ends the run, and a resume says what happened

## Problem

755 let an interrupted autopilot run pick itself back up. It left six loose ends, all in how a run is
cancelled or resumed.

- **A cancel can be acknowledged and never happen** (`2026-12-31-43`). `--resume` and `--run` hold the
  run lock for a moment while they check whether an old step still works. A `--cancel` in that moment
  finds the lock taken, takes it for a running loop, writes the cancel file and answers `cancelling`.
  If no loop then starts, nothing ends the run. A person who deletes their timer after cancelling, as
  the skill suggests, leaves it open for good.
- **`--resume` can say `resumed` for a run that has ended** (nit `2026-12-31-46`). `resume()` reads the
  run's state before it takes the lock and decides from that copy. A loop that ends the run in between
  goes unseen.
- **A loop that never started is logged as resumed** (nit `2026-12-31-45`). `start_loop()` writes its
  line to `loop.log` before it starts the process, and says nothing there when the start fails.
- **On Windows the resumed loop may die with the task that started it** (`2026-12-31-44`). A process
  started with `DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP` stays in its parent's job object. If
  whatever runs the scheduled task closes a job that ends its processes, each tick reports `resumed`
  and the run never carries on. Whether it does so isn't known.
- **The skill offers only `--cancel` for a stopped run** (`2026-12-31-42`). Its Step 0 doesn't say the
  run can be carried on with `--resume`, or by the person's own scheduled task.
- **The skill puts a broad permission mode first** (nit `2026-12-31-47`). For the scheduled task it
  names the task's permission mode, or an allow rule. A rule naming the one command exactly is safer.

## Outcome

- After `--cancel` answers, either the run has ended as cancelled, or a running loop holds it and ends
  it after its steps in flight. No other process holding the lock for a moment can lose the cancel.
- `--resume` and `--run` end a run whose cancel file is waiting, even while an old step still works.
- `--resume` decides from the state as it is under the lock: it never says `resumed` for a run that had
  ended by then.
- A start that fails is said in `loop.log` as well as in the refusal.
- On Windows the loop is started outside its parent's job where the job allows it. Where it doesn't, it
  is started as today, and `--resume` says the loop may end with the task.
- Step 0 names both ways on for a stopped run, `--cancel` and `--resume`. The skill recommends an allow
  rule naming `resume.command` exactly, over a broad permission mode.
- **Moves O6:** a run the person cancelled is over, and one reported resumed is running.

## Adds or removes

It adds a short wait to `--cancel`, a check for a waiting cancel, one Windows flag with its fallback, a
log line and three sentences of the skill. Removing the momentary lock instead would let two loops
start at once, which is what it prevents.

## Affected

- **Area:** the factory's autopilot
- **Files & components:** `plugins/factory/scripts/autopilot.py`,
  `plugins/factory/skills/autopilot/SKILL.md`, `plugins/factory/README.md`, `docs/FEATURES.md` where it
  describes the resume, and the autopilot tests
- **Downstream:** a person's scheduled task, which reads `--resume`'s JSON and exit
- **Contracts:** autopilot starts nothing the person didn't approve, and an ended run never runs again

## Constraints

- No key or `state` value that `--resume`, `--run` or `--cancel` prints today changes meaning.
- `--resume` still exits 0 with nothing to carry on, and `none` still writes nothing.
- The skill's WAIT and its `allowed-tools` stay as they are. The skill only names `--resume`: this
  session never runs it.
- No agent, change worktree or train is touched by a cancel of a run no loop holds, as today.
- Tests wait on no real clock: the wait's length is a constant they can set.

## Open questions

- ~~Must someone confirm the Windows job question first?~~ Resolved: no. The flag with its fallback is
  right either way, and trying it on a Windows machine stays a step for the person.

## Approach

Nits taken in: 2026-12-31-45, 2026-12-31-46, 2026-12-31-47.

**Cancel.** `--cancel` first tries the lock, as now: free, it ends the run through `end_stopped()`.
Taken, it writes the cancel file, then tries the lock again for at most a second or two (a named
constant). If it gets it, no loop was running: it reads the state again and ends the run, or, if the
run ended meanwhile, removes the file and says so. If it never gets it, a loop holds the run and reads
the file between steps, so it answers `cancelling`. Writing before trying again is what closes the gap.

**Resume and run.** `resume()` keeps its first read for `none` alone and reads the state again under the
lock. There, and in `--run`, a run not yet ended whose cancel file is waiting is ended through
`end_stopped()`, before `still_working()` is asked.

**Starting the loop.** `start_loop()` appends one stamped line saying the start failed, then raises as
now. On Windows `_detached()` adds `CREATE_BREAKAWAY_FROM_JOB` (`0x01000000`), and a start refused with
it is tried once more without it, with the answer's `said` adding that the loop may end with the task.
Other systems are unchanged.

**The skill and docs.** Step 0's stopped-run paragraph names `--resume` as the other way on. The lines
after Step 3 recommend the exact allow rule. README and FEATURES are corrected only where this makes
them false.

**Tests.** The lost cancel, with the lock held by a probe that then lets go. A cancel while a real loop
holds it. A waiting cancel found by `--resume` and by `--run` with an old step working. A run ended
between the two reads. A failed start's log line. The Windows flags and their fallback with `Popen`
stood in, and one `portable` test that starts a real child.
