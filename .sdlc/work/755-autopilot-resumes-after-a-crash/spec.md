---
id: 755
slug: autopilot-resumes-after-a-crash
kind: spec
created: 2026-12-31
updated: 2026-12-31
---

# 755 — An interrupted autopilot run picks itself back up · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

These are the facts taken as given. Each one was checked in this checkout.

- A run's state, its run lock (`run_records.AUTOPILOT_RUN_LOCK`) and its cancel file (`AUTOPILOT_CANCEL`) live in the git common dir.
- `--run` refuses a second loop (`UNDER_WAY`), refuses a run with no state, and refuses an ended run (`ENDED_RUN`, 729 D5). Each of these exits 1.
- `--cancel` ends a run whose lock no process holds (`end_stopped()`).
- `_busy()` gives each step in `BUSY_STEPS` (`agent`, `gate`, `check`, `precheck`) a lock file and token of its own. It excludes no second holder. `busy_live()` probes those locks read-only.
- `_run_loop()` deletes any cancel file it finds as it starts, without reading it.
- The loop's first pass ends the run if the code's digests differ from `--begin`'s (`code_changed()`). It also ends the run if the hours or the dollars are spent (`hard_stops()`).

1. R1. `factory.py autopilot --resume` is a sixth mode in the `autopilot` command's exclusive group. With no run state it prints `state: "none"` and a one-line `said`. It starts nothing, writes nothing and exits 0. Test: `test_resume_with_no_run_says_so_and_exits_0`.
2. R2. On a run that has ended, a cancelled one included, `--resume` prints `state: "ended"`. Its `said` names the run's id and end reason. It starts nothing, leaves the state's bytes as they were and exits 0. Test: `test_resume_never_reopens_an_ended_run`.
3. R3. While another process holds the run lock, `--resume` prints `state: "running"`. It starts nothing and exits 0. Test: `test_resume_beside_a_running_loop_starts_nothing`.
4. R4. Take a run with no end whose state names a change that is neither `landed` nor `held`, while another process holds a live busy lock on that change. `--run` refuses: it exits 1, names each such change, and runs no step. `--resume` prints `state: "working"`, names them, starts nothing and exits 0. A busy file no process holds, as a killed process leaves it, stops neither. Test: `test_no_loop_starts_while_a_step_of_the_stopped_one_still_works`. It holds `factory._busy(root, "<num>")` in process, then repeats with a dead busy file. It fails if a stood-in `run_step` is called, or if `--resume` starts a loop.
5. R5. When none of R1–R4 applies, `--resume` starts `factory.py autopilot --run` as a process of its own and returns without waiting for it.
   - The process starts in the main checkout, with stdin from the null device.
   - On POSIX it starts in a new session (`start_new_session=True`). On Windows it starts with `DETACHED_PROCESS | CREATE_NEW_PROCESS_GROUP`, each constant read with `getattr`.
   - Its environment holds neither `AUTOPILOT_RUN_ENV` nor `train.TRAIN_RUN_ENV`, even when this process was given one.
   - `--resume` prints `state: "resumed"`, the run's `id` and the log's path, then exits 0. If the start raises `OSError`, it exits 1 with a refusal naming the error.
   - Tests: `test_resume_starts_the_loop_detached_and_returns`, with `subprocess.Popen` stood in. It asserts the argv, cwd, flags and env, and that nothing waits on the process. The flag helper also gets `test_the_detach_flags_by_platform`, marked `portable`.
6. R6. The resumed loop writes its stdout and stderr to `loop.log` in the run's folder, `run_path()`'s `.sdlc/reports/autopilot/<id>/`. That folder is in the main checkout and git ignores it. Each resume first appends one line, `- <UTC stamp> resumed by autopilot --resume`, and keeps what the file already holds. Test: `test_each_resume_appends_to_the_runs_loop_log`. It runs two resumes, then checks for two lines, the first one's content kept, and `git status --porcelain` empty.
7. R7. `--resume` never writes the run's state. The loop it starts reads the state as `--begin` fixed it and the last loop left it, so a resumed run keeps the same values as before. Those are `started`, `bounds` (cap, hours, level, seeds, themes), `config` (budgets, weights, guards, `land_batch`), `goal`, `ranking` and `code`. Test: `test_resume_keeps_the_approved_bounds`. It compares the state file's bytes before and after `--resume`, with the loop stood in.
8. R8. A cancel file present when a loop starts ends the run as cancelled, writes the summary and starts no step. Today `_run_loop()` deletes that file unread. `--begin` deletes any cancel file before it writes a new run's state, so a stale file never cancels a new run. Together these make a `--cancel` sent while a resume is starting stop the run, and every later `--resume` then prints `ended`.
   - Test: `test_a_cancel_waiting_when_a_loop_starts_ends_the_run`. It writes the cancel file, runs `--run`, and expects the run ended `cancelled`, no `run_step` call and a summary; then `--resume` prints `ended`.
   - Test: `test_begin_clears_a_cancel_left_from_before`. A cancel file left before `--begin` doesn't stop the new run's first step.
9. R9. `--begin`'s output carries `resume`, built by the script and never by the skill. It holds four fields:
   - `command`: `uv run --quiet --script <FACTORY_SCRIPT, shell-quoted, POSIX form> autopilot --resume`
   - `folder`: the main checkout
   - `every`: `"hour"`
   - `prompt`: a fixed text (`RESUME_PROMPT`) holding `command`. It asks the session to run that one command and nothing else, then report its `said` line.
   - Test: `test_begin_gives_the_command_a_timer_runs`. It asserts `shlex.split(command)` is exactly `["uv", "run", "--quiet", "--script", str(FACTORY_SCRIPT), "autopilot", "--resume"]`, that `prompt` contains `command`, and that `folder` is the main checkout.
10. R10. Nothing grants `--resume`. No skill's `allowed-tools` rule names `autopilot --resume`, the factory's skills and `sdlc`'s alike. No bash block in any skill or side file runs it, and no entry of `sdlc.py`'s `ALLOW_RULES` names it. Test: `test_no_skill_or_allow_rule_grants_resume`. It stops a later edit from running `--resume` in the skill, which `test_skills.py` would then require a rule for.
11. R11. After its Step 3 starts the loop, `/sdlc-factory:autopilot` tells the person how to have the run resume by itself. It does this in a few lines, built from `--begin`'s `resume`:
   - a local scheduled task in Claude Desktop, run every `resume.every`, in `resume.folder`, with `resume.prompt` pasted as printed;
   - what the task needs: the app running, the computer awake, and permission to run that one command, granted by the task's permission mode or an allow rule of the person's own (the plugin proposes none);
   - that a missed run is made up once, and a tick with nothing to resume changes nothing;
   - that `--cancel` stops the run for good;
   - that the task can be deleted once the run ends.
   - The WAIT, its question and its preview are unchanged. Check: the `checks.md` section *The skill tells the person how to resume*.
12. R12. The docs say what changed:
   - The factory README's *Autopilot* names `--resume`, its five answers, the still-working guard, `loop.log` and the cancel read at start.
   - Its paragraph *Why autopilot runs here, not on a schedule* says a local timer now resumes a begun run through `--resume`, and no longer says only that one could.
   - One sentence there says the machine's own scheduler can run the same command where the app isn't installed. The plugin installs none.
   - `docs/FEATURES.md`'s `/sdlc-factory:autopilot` entry adds the resume.
   - `autopilot.py`'s docstring names `--resume`.
   - Check: the `checks.md` section *The docs name the resume*.

## Design

**The guard, `still_working(main, state) -> list[str]`** (in `autopilot.py`). It returns the run's changes, from `state["changes"]`, whose place is neither `landed` nor `held` and for which `factory.busy_live(main, name)` is true. `busy_live()` probes each busy lock of the change read-only through `_ticket_alive()`. It never creates or removes one, so a dead file reads as free. A killed loop's orphaned `agent --task build` holds its lock until it ends, so the guard sees it. Two places call the guard:

- **`--run`.** The guard runs under the run lock, after the ended-run check and before `run_loop()`. This is "one check before a loop starts", and it covers the person's own `--run` and every resume.
- **`resume()`.** It runs the guard first, so it can answer `working` and exit 0 without starting anything.

A held or landed change is excluded because the loop never steps it. A person working one by hand must not block the run.

**`resume(main)`.** Under an `autopilot_lock()` probe it reads the state and answers in this order:

- `running`: the lock isn't free.
- `none`: no state.
- `ended`: the state has `ended`.
- `working`: the guard names a change.

Each answer is `factory.emit({"state", "said", ...})`, exit 0, with its `said` held in a constant so the tests and the skill share the words. Otherwise it lets the lock go and calls `start_loop()`. The lock can't be handed to a child process portably, so the child takes it itself in `--run`'s path and runs the guard again there, under the lock. Two resumes racing therefore start at most one loop. The second child is refused `UNDER_WAY`, and that refusal lands in the log.

**`start_loop(main, state) -> Path`.** It appends R6's line to `run_dir(main, state) / "loop.log"`, written as text with `newline="\n"`. It opens the log in binary append mode and calls `subprocess.Popen([sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", "--run"], cwd=main, stdin=DEVNULL, stdout=log, stderr=STDOUT, env=…, **_detached())`. The env is `os.environ` with both loop markers taken out. It closes its own handle and returns. `run_step()` already runs the factory as `sys.executable` plus `FACTORY_SCRIPT`. `_detached()` sits beside the existing `_own_group()` copies but is a different thing: `DETACHED_PROCESS` takes the loop off its parent's console on Windows, and a new session takes it out of the terminal's process group on POSIX. The process outlives whatever called `--resume`, because the docs don't say how long a scheduled task's session lives once its prompt is answered. `start_loop()` and `_detached()` are called only from here, so they live in `autopilot.py`. `tests/test_modules.py`'s placement table gets their names if it lists the module's functions.

**What the resumed loop does.** It is a plain `--run`, so the existing crash handling applies as it does to a hand rerun:

- `landed_meanwhile()` counts changes that landed while no loop read the state.
- `resume_train()` reruns the run's own train if it is standing still.
- A train some other process is moving is waited out like a park.
- `code_changed()` ends the run on the first pass if the plugin's code changed since `--begin`. That covers an update or a landing by hand, so a resumed run never mixes versions (REVIEW.md, *Two versions of the plugin's code in one run*).
- `hard_stops()` ends a run whose hours or dollars are spent, so a tick after the hours are up writes the summary rather than leaving the run open.

**The cancel read at start (R8).** `_run_loop()` stops deleting the cancel file. Its first pass already reads `cancelled(main)` and ends the run. Each way a cancel file can be written leaves it for the current run only:

- `--cancel` writes the file only while some process holds the lock.
- `end_run()` deletes it.
- `--begin` refuses while a run is open, and now deletes it too.

So a cancel the loop never read is always meant for the run in the state. The old deletion would lose a cancel written in the moment a resume holds its probe, or while a loop is taking the lock. A timer makes those moments frequent.

**`--begin`'s `resume` (R9)** is built by `resume_hint(main)`. The command uses `shlex.quote(FACTORY_SCRIPT.as_posix())`, which is what the scheduled task's Bash tool runs. The skill can't build it, because it never sees what `${CLAUDE_PLUGIN_ROOT}` expands to. That is why the script prints it: per the design rule, a fact from the script and not prose telling the model to work it out. The skill adds only the person-facing lines R11 lists.

**Edge cases.**

- `--resume` from a worktree works on the main checkout, through `_main()`.
- Outside git there's no common dir, so `--resume` answers `none`.
- The `said` lines name only the run's id, its reason, change names and the log's repo-relative path, never a machine path.
- The CLI gets `arg("--resume", dest="mode", action="store_const", const="resume")`. `cmd_autopilot` sends `"resume"` to `resume(main)`.

## Contracts touched

- **Autopilot's one WAIT approves one bounded run** (AGENTS.md, *Autopilot*; the skill's Step 2). The WAIT, its question and its preview don't change. `--resume` never writes the state (R7), never begins a run (R1) and never reopens one that has ended (R2), so a resume only carries on what the yes approved, within its `started`, cap and budgets. The skill's text is added after the WAIT and approves nothing.
- **Narrow `allowed-tools`** (AGENTS.md, *Invariants*; SDLC.md, *Always Tier 2*: "An `allowed-tools` rule that lets a command that writes run without asking"). No rule is added, and R10 pins that. The skill shows the command as text from `--begin`'s output, never in a bash block, so `test_skills.py`'s rule-for-every-command check doesn't apply to it. Whether the scheduled task may run it unasked is the person's own setting.
- **The run lock and `--by autopilot`** (`autopilot_running()`). `--resume` takes the lock only as a probe and starts the loop with no marker. The loop takes the lock itself, so its children are told about it exactly as before.
- **The busy lock** (435, 629). It is read through `busy_live()` and never created, removed or made exclusive, so steps sharing a change (reviewers in parallel) still run as before.
- **Writes with no WAIT / before a WAIT** (`tests/test_modules.py`'s lists). Nothing is added to either list. `loop.log` is a record of the approved run, in its ignored reports folder beside `summary.md` and `escalations.md`. The cancel-file deletion is `--begin`'s, after the yes.
- **The scripts run on Windows.** `subprocess` constants come through `getattr`, with no platform-only module imported at the top. The text line is written with `newline="\n"`, the log handle is binary, and no `shell=True` is used. The flag test is `portable`.
- **Nothing public names a machine** (`tests/test_nothing_local.py`). `resume.command` holds this machine's path only at run time, in output to the person. No committed file holds one, and the spec and docs write `<path-to-clone>`-style placeholders.
- **The factory's process rules** (AGENTS.md, *The factory*). `--resume` starts no `claude` session and runs no host command, only `factory.py` itself. `_claude()` and `_run_check()` stay the only paths for those.
- **`[review] sensitive`** lists `plugins/factory/scripts/autopilot.py`, so this change gets the deep review.
- **No new config key, and no change to what the state holds** (the intent's Constraints). There are none. The cancel file still means "cancel this run". Only the loop's handling of a file it finds at start changes, from discarding it to honouring it.

## Alternatives rejected

- **`/schedule`.** It runs in the cloud from a fresh clone, which holds none of the run's state, lock, worktrees or ledger (README, *Why autopilot runs here*).
- **`/loop`.** It fires only while its session is open and idle, and ends with the session, which is the very case to recover from.
- **A scheduler of the plugin's own** (a daemon, or writing a launchd plist or cron entry). The intent rules out writing outside the repo and creating a scheduled task. The machine's scheduler gets one sentence in the README (R12), as a choice the person makes.
- **Making `--run` exit 0 when it has nothing to do.** That would change what a refusal means to the skill and the person, and `--run`'s exit 1 is read as a stop. A separate mode keeps `--run`'s meaning.
- **Making a change's busy lock exclusive** (the subtraction: changing what's underneath). `_busy()` lets reviewers of one round, each holding its own lock, run on a change together, so an exclusive lock would serialise them. It would also refuse the supervisor's and the train's legitimate overlaps. The guard is needed only where a loop starts.
- **Skipping a busy change on every pass instead of refusing the whole start.** It would let a resume go ahead beside an orphan. The intent asks for one check before a loop starts. Guarding every pass against a person's own session mid-run is a different change.
- **Starting Step 3's loop detached as well** (running `--resume` instead of `--run` in the background). That needs `--resume` in `allowed-tools`, which the intent forbids. See the questions.
- **Handing the lock from `--resume` to its child.** There's no portable way to pass a `flock` or `msvcrt` lock to a new process. The child takes it, and the guard runs again under it.
- **Counting resumes in the state, or capping them.** That would be a new state key, and the cap and hours already bound a loop that keeps dying. Each resume's line in `loop.log` is the count. See the questions.

## Verification

- `./check.sh`: ruff, the format check, the full suite and both validates all pass, with no test collecting zero.
- `uv run --group dev pytest tests/test_autopilot.py -q -n auto --dist worksteal -k "resume or cancel_waiting or begin_clears or still_works or grants_resume"`: every test named in R1–R10 is collected and passes.
- `uv run --group dev pytest -q -m portable tests/test_autopilot.py`: the flag test passes. This is what CI's Windows job runs.
- `uv run --quiet --script plugins/factory/scripts/factory.py autopilot --resume`, run in a scratch clone with no run: prints `"state": "none"` and exits 0.
- The `checks.md` sections *The skill tells the person how to resume* and *The docs name the resume* exit 0 through `factory.py accept`.

The person's own checks, which nothing unattended can run (a paid run and the desktop app):

- Begin a small real run here (a low `--usd` and `--hours`).
- Set the Desktop scheduled task from the skill's lines.
- End the loop's process by hand and see the next tick append a line to `loop.log`, with `--summary` showing `running: true`.
- Close the session that started the loop and see it keep running.
- `--cancel`, and see the next tick answer `ended`.
- On a Windows machine, the same detached start.

**Boundaries.**

- **Always:** `--resume` answers in one `said` line and exits 0 whenever it has nothing to do. It reads the state, the run lock and the busy locks without changing them. The only process it starts is `factory.py autopilot --run`.
- **Asks first:** nothing. `--resume` has no WAIT of its own, because the run's yes already covers what it carries on, and only the person's own scheduled task or hand runs it.
- **Never:** begins a run, reopens one that has ended, writes the run's state, starts a loop while a step of the stopped one still works, creates or edits a scheduled task, proposes an allow rule, or writes outside the repo and its git common dir. The off switch is `--cancel`. Turning `[autopilot] enabled` off on the base branch doesn't stop a begun run, as today.

