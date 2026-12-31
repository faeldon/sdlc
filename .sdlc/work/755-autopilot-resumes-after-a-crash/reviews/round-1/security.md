VERDICT: PASS

## Notes

I found nothing Critical or High. `--resume` adds no new way in and loosens no control. It starts only `factory.py autopilot --run`, with an argv fixed in the code. It never writes the run's state, and the loop it starts goes back through `--run`'s own checks under the lock: the `UNDER_WAY` refusal, the ended-run refusal (729 D5) and the new `still_working()` guard.

**Trust boundaries I looked at (STRIDE):**
- **The state file, run lock and cancel file.** They live in the git common dir and belong to the same user, as before. `run_dir()` builds the log's path from `state["id"]`, which `--begin` writes, so a path built from the state is no new exposure.
- **The scheduled task's session.** This is the one new consumer of output. It reads only the `said` line. Every `said` text is a fixed constant filled with the run id, an `end_reason()` value, `NNN-slug` change names (slug characters only) and a repo-relative log path. No free text from an issue or a model reaches it, so there is no prompt-injection path into a session that may run with wide permissions.
- **Elevation of privilege.** `--resume` strips `AUTOPILOT_RUN_ENV` and `TRAIN_RUN_ENV` from the child's environment, so the child can't pass itself off as a loop's child. It takes the run lock itself, so its own children get the marker exactly as before. `AGENT_SESSION_ENV` passes through, but `--run` never refused an agent's session, and any agent with Bash could already run `--run` in the background. Nothing is bypassed.
- **Denial of wallet.** `run_usd()` reads costs from `costs.jsonl` on disk, not from the loop's memory. So a loop that dies, and a step it orphaned, still count against the dollar cap. `hard_stops()` ends a run whose hours from `started` are spent on its first pass, so ticking every hour can't stretch a run past its approved time.
- **Repudiation.** Each resume appends a stamped line to `loop.log`, in the ignored reports folder.
- **The cancel file (R8).** Every way a stale file could appear is closed:
  - `--cancel` writes one only while some process holds the lock.
  - `end_run()` removes it.
  - `--begin` now removes it too, after its yes and before it writes the state.

  The worst case is a cancel written while `--resume` holds the lock to check it, where the resume then starts nothing. The next loop honours that cancel, which is what the person asked for. The old code silently dropped such a cancel, so this change makes the off switch stronger.
- **Grants.** `test_no_skill_or_allow_rule_grants_resume` pins that no skill's `allowed-tools`, no bash block and no `ALLOW_RULES` entry names `--resume`. The skill shows the command as text only.

**Medium and Low findings:**
- **Medium (integrity, not exploitable).** `still_working()` relies on busy locks held by `factory.py`'s own file descriptor. A gate's host command is started in a session of its own (`_own_group()`, `factory.py:8078`), so it can outlive a killed `factory.py gate`. If it does, its busy lock is released and the guard reads the change as free. A resume could then run a second check in that worktree while the orphan is still running. Claude sessions start without a new session (`_session()`), so they normally die with their parent, and the builder case R4 targets is covered. This gap was there before the change and only narrows the guard. Making it airtight would need the busy lock's descriptor inherited by the child, or the group's pid recorded.
- **Low (the person's setting).** R11's lines let the person grant the task through "the task's permission mode or an allow rule of their own". A broad permission mode leaves `RESUME_PROMPT` as the only boundary on an unattended session. The output it reads is fixed-shape today, so this is safe for now, but an exact allow rule would be the safer recommendation.
- NIT: plugins/factory/skills/autopilot/SKILL.md:218: suggest an allow rule naming `resume.command` exactly over a broad permission mode, so the unattended task's prompt is never its only boundary {robustness S med}

**Done well:**
- `--resume` checks for no run before it touches the lock file, so the `none` answer writes nothing.
- The guard is checked again under the lock, in the child's `--run`, so two resumes at once start at most one loop.
- The command `--begin` prints is quoted with `shlex.quote`.
- The Windows detach flags are read with `getattr`, and no `shell=True` is used.
- `start_loop` was added to `OWN_ENV`, with its reason given.

**What I checked and ran:**
- I read `intent.md`, `spec.md` and the diff for `autopilot.py`, `factory.py`, the skill, the README and `test_modules.py`.
- I traced `busy_live()` and `_ticket_alive()` (both only open and try existing locks, never create or remove them), plus `autopilot_lock()`, `take_markers()`, `loop_env()`, `autopilot_running()`, `end_run()`, `--cancel`, `run_usd()` and `hard_stops()`.
- The gate record `build/round-1.gate.md` shows PASS (`./check.sh --round --remote`, scope: round).
- I ran the change's named tests in the foreground with one worker: `pytest tests/test_autopilot.py -k "resume or cancel_waiting or begin_clears or still_works or grants_resume or detach"`, and all 16 passed.
- There is no `decisions.md` to check against.
