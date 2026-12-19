---
id: 468
slug: park-under-outside-memory-pressure
kind: spec
created: 2026-12-19
updated: 2026-12-19
---

# 468 — Under memory pressure the factory didn't cause, it parks the change and names the cause instead of starting sessions that time out · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-19-23

R1. `processes_of(text)`, pure, reads the output of `ps -A -o pid=,ppid=,rss=,comm=`. For each line it gives `pid`, `ppid`, `bytes` (rss KiB × 1024) and `name`. The name is the last path part of `comm`, which may hold spaces, with every C0 and C1 control character dropped and cut to `PROCESS_NAME_CUT` (64). A line that won't parse is skipped. Text where no line parses gives None. Tests in `tests/test_machine.py` cover a macOS-shaped text (full executable paths, one with spaces), a Linux-shaped text (short names) and text that won't parse. Each fails if a field is misread or a bad line raises.

R2. `memory_split(processes, roots)`, pure, gives the factory's own share and the largest process outside it. `own` is the summed bytes of every root pid and every process that descends from one through `ppid`. `outside` is `{name, bytes}` of the process with the most bytes that is not own and is not pid 0, lowest pid on a tie, or None. A root missing from the list adds nothing, and a `ppid` cycle still ends. A test fails if a grandchild of a root is counted as outside, if pid 0 is named, or if a cycle hangs.

R3. The roots are the pids of the factory's live steps, each read only while its lock is held (`_ticket_alive()`). One source is each live hold's token (`<pid>-<hex>`), which both `factory.py`'s and `sdlc.py`'s `_take_hold()` already write. The other is each live busy lock (`BUSY_GLOB`), into which `_busy()` now writes its own pid once it holds the lock. A failed write leaves the busy lock held and unchanged. A dead hold or busy file adds no root. Tests in `tests/test_machine.py` fail if a live hold's or busy lock's pid is left out, or if a dead one's is kept. A test pins the token shape of both `_take_hold()`s.

R4. `_read_memory()` adds `mem_own` and `mem_outside` to `MACHINE_READING` only when the pressure reading is True and the process list reads. `process_list()` runs `ps` only on macOS and Linux, with no shell and no stdin, in `FIGURES_TIMEOUT`. It gives None without running anything on Windows and while `NO_MEMORY_READING` is `1`, and gives None on any failure, never raising. Tests with stand-ins fail in three cases: if `ps` runs while the pressure reading is False; if the fields are missing under pressure with a stand-in list; or if a failing `ps`, or `win32`, changes anything else in the reading or makes the step fail.

R5. `outside_pressure(reading)`, pure, is True only when all of these hold: `pressure` is True; `mem_wanted`, `mem_has`, `mem_own` and `mem_outside` all read; `mem_wanted − mem_own > mem_has` (freeing everything the factory holds would still leave more wanted than the machine has); and `mem_outside`'s bytes exceed `mem_own`. Otherwise it is False. This is the one rule by which the reading decides anything, and `machine_slots()`' admission doesn't read it. A table test in `tests/test_machine.py` fails if any of these reads as outside: the factory's own gates holding most of the memory, any field missing, or Linux PSI pressure with `mem_wanted` under `mem_has`. It also fails if an 8 GB outside process with 1 GB of the factory's own over a full machine doesn't read as outside.

R6. `agent` for a task `TASK_STEP` names (`build`, `fix`, `review`, `arbitrate`, `rework`, `approve`, `direct`) reads memory once, after its refusals and before it takes any hold. If `outside_pressure()` is true, it starts no session and parks the change. It writes no session id, cost row, `runs/mended` line, reply or `closes:` record. The park goes in `runs/parked.md` as `PARKED: agent`, with `ROUND:` the round `verdicts` named and resource and holder `OUTSIDE_BUSY` (`memory`, `a process outside the factory`). Retry and deadline come from `parking.park_fields()` and the base branch's `[park]`, and an earlier agent park of the same round keeps its `SINCE` and deadline. The park is vouched to the records ledger before it is written, and written atomically. `agent` then prints `parked` with the park's fields and exits 0. Tests in `tests/test_factory_park.py` fail if a stand-in `_claude()` is called, if the record is unvouched or names another step, or if a re-park moves the deadline.

R7. Under these conditions `agent` starts its session exactly as today and writes no park: pressure `outside_pressure()` reads as not outside, no pressure, no reading, outside a git repo, or a task outside `TASK_STEP` (`spec`, `decided`, `mend`, `reask`, every landing task, every patch task). A test for each fails if `runs/parked.md` appears or the stand-in `_claude()` isn't called.

R8. A parked agent step holds the run until its retry. When `verdicts` names, for the same round, a step an agent park stands in front of (any `TASK_STEP` step), it names `parked` until the park's retry. From the retry on it names the step itself, whose `agent` reads memory again. Past the deadline the reading is a `stop` whose `way` is `parked` (`park_problem()`). An agent park for another round, or in front of a step that starts no session, is stale and passed over, and `verdicts --record` removes it. Gate parks read exactly as before. Tests in `tests/test_factory_park.py` fail on each of these readings, run with the clock as a stand-in.

R9. `agent` removes an `agent` park when it starts a session, and never removes a `gate` park. A test fails if a session that started leaves its agent park, or if it removes a gate's.

R10. `PARKED_RE` reads `gate` and `agent` in both `factory.py` and `factory_records.py`, and `OUTSIDE_BUSY` is copied in `factory_records.py`. Both copies are pinned by `tests/test_modules.py`, as today. For an agent park, `park_line()` gives `memory held outside the factory; retry <t>, deadline <t>` on both the board's card and in `status`. A test fails if an agent park's card or status line is missing, or if it reads as the host's resource or as a gate's wait.

R11. `command-run` names outside pressure in its give-up line. When a command's memory wait runs out and the last reading the wait took is `outside_pressure()`, `ROOM_LINE`'s `what` is `ROOM_WHAT`'s new third value, `memory held outside the factory`. `ROOM_RE` reads all three values, and the exit stays `COMMAND_BUSY_EXIT`. Tests in `tests/test_unrun.py` fail if the line doesn't name it, or if `_refused_for_room()` stops reading the older two.

R12. `unrun_reply()` gives `<k> of <n> commands refused for room, memory held outside the factory` (`OUTSIDE_MARK`) when the session is unrun under today's rule and every call refused for room carries the outside line. Otherwise it gives exactly today's reason. Tests built from stream-shaped calls cover all calls outside, outside mixed with slots, outside mixed with plain memory, and a 75 with no line. They fail if the mark is given to any but the first.

R13. A reviewer reply that came back UNRUN because of outside pressure doesn't use up that reviewer's one mend; it gets one fresh rerun instead. The case is a last-round reply that `runs/unrun` marks with `OUTSIDE_MARK`, whose role and round `runs/mended` has no `<role> <round> outside` line for. `verdicts` gives no mendable problem for it. It names `review` for that round with the role in `missing`. `agent --task review` for it appends `<role> <round> outside` to `runs/mended` as its session starts, removes the line again if the session fails, and writes its reply over the unrun one. A second outside-unrun reply for the same role and round is today's unrun mend. `mended()`, `reasked()` and `factory_records.autonomy_counts()` never count an `outside` line. Tests in `tests/test_unrun.py` and `tests/test_metrics.py` fail if the first outside-unrun reply is named a mend, if the second isn't, or if the line counts as a mend or a reask.

R14. `factory_records.read_reading()` keeps `mem_own` (a whole number, 0 or more) and `mem_outside` (`name` a non-empty string with C0 and C1 control characters dropped, cut to 64; `bytes` a whole number, 0 or more). Anything else in them is None. While the last reading's `pressure` is True and it names `mem_outside`, `status` prints its `■ Machine` section even with no slot held. Under it goes the line `    memory held by <name>, <x> GB; the factory's own steps hold <y> GB` (`_gb()`). Tests in `tests/test_sdlc.py` fail if the line is missing under pressure, shows without it, or prints a control character from a stand-in name.

R15. Under the same condition, the board's Machine strip shows the same words in an `m-culprit` span after the memory figure, fresh or stale (a stale strip already says its age), built with `h()` and `textContent`. A test in `tests/test_board.py` fails if `machineLine()` leaves the span out under pressure, shows it without pressure, or builds it from a string of HTML.

R16. Process names stay out of anything committed. A test runs an agent park and an outside-unrun record with a stand-in process named `examplecached`, then the change's `measure`. It fails if that name appears in any file under the change folder or in a trailer `metrics.py` writes.

R17. An agent that parked is no failed step. Autopilot's `_failed()` gives None for an `agent` result that exited 0 with `parked`, so autopilot reads the next `verdicts` (`parked`) and waits out the retry, with `autopilot.py` unchanged. The factory's build `SKILL.md` says, beside `gate`'s busy line, that an `agent` printing `parked` started no session and the supervisor goes back to step 2. A test in `tests/test_autopilot.py` fails if such a result holds the change.

R18. The docs say what the change does: `parking.py`'s and `run_state.py`'s docstrings, `factory.py`'s comments on `MACHINE_READING`, `MEMORY_BUSY` and `ROOM_LINE`, `plugins/factory/README.md`'s park, and `AGENTS.md`'s factory paragraph where it states what parks a change. The check is `checks.md`'s section *The agent park is in the docs*, which greps each file for `PARKED: agent` or `outside the factory`.

R19. Nit 2026-12-19-23: `board.html` has no `.flag` rule left. The register's `register: can't read` line (`seedsView()`) carries `reg-problem`. The deploy's failed line, the rule's other user, carries `deploy-failed`. Both share the one rule the old `.flag` held. The check is `checks.md`'s section *The board's .flag rule is retired*: `.flag` and `class: "flag"` are gone from `scripts/board.html`, and both new names are there.

## Design

**What this takes as given, checked in the code.** Memory pressure is `memory_pressure()`'s kernel level, and 464's figures are `memory_figures()`'s, both kept by `_read_memory()` in `MACHINE_READING` in the git common dir, which is never committed. Only `sdlc.py`'s `machine_use()` reads that file, for `status` and the board. Each hold's token is `<pid>-<hex>` in both writers, and its pid is the `factory.py` (or hand-gate `sdlc.py`) process holding the slots. Each `agent`, `gate`, `check` and `precheck` holds a busy lock for its whole life (`_busy()`). With per-command holds, a session takes no slots itself (`agent_hold()` with `held` equal to its weight), so a hold's pid alone misses the session's `claude` process. Its commands' memory waits run out after `COMMAND_WAIT` and exit 75 (`cmd_command_run()`). A reviewer whose started calls were all refused this way is UNRUN (`unrun_reply()`), noted in the vouched `runs/unrun`, and today that is a mendable problem that spends the role's one mend (`run_state.loop_state()`). A park is `runs/parked.md`, read only as `PARKED: gate` (`PARKED_RE`), and it stands only in front of a gate (`_park_state()`).

**The reading.** Under pressure, and only then, `_read_memory()` calls `process_list()` (one `ps`) and `memory_split()`, with roots from the live holds and busy locks (R1–R4). It keeps `mem_own` and `mem_outside` beside 464's figures, and keeps the dict it wrote for the caller. `outside_pressure()` (R5) applies the change's one rule to that dict. The rule asks whether the factory could free the pressure by finishing, measured by rss on both sides. It reads as outside only when even freeing everything the factory holds leaves more wanted than the machine has, and one process outside holds more than the whole factory. Whenever a figure is missing it reads as not outside, so everything it can't tell keeps today's behaviour.

**Parking the step.** `cmd_agent()` reads memory before `agent_hold()`, for `TASK_STEP`'s tasks alone (R6, R7). Outside pressure goes to `parking._agent_busy()`, the twin of `_gate_busy()`, which writes the park on `OUTSIDE_BUSY` through `park_fields()` and `park_text()` and vouches it first. `agent` exits 0 with `parked`, so neither autopilot's `_failed()` nor the build skill reads it as a failure (R17). `_park_state()` learns the second step. An agent park stands in front of whichever `TASK_STEP` step `loop_state()` names for its round, and turns it into `parked` until its retry. The deadline, the stale rule and `park --wait` stay exactly the gate park's (R8). The owed record follows the reading (`parked` is a `WAIT_STEPS` step), so `status` never calls a parked change stalled. When reviewers start together and race, each one's write is atomic and vouched, so the last write stands and every version is vouched. Two such writes can undercount `ATTEMPTS`, which decides nothing.

**A session already running.** It finishes its round as today. The one difference is that a command it can't run names the outside cause (R11). That lets `unrun_reply()` mark the reply (R12), and `loop_state()` then gives that reviewer one fresh `review` instead of a mend. The fresh review is recorded as an `outside` line in `runs/mended`, which every reader of that file already skips (R13). That review is a `TASK_STEP` task, so it parks first if the pressure still holds. One such rerun per role per round bounds the paid sessions. A second falls back to today's mend, held whole-session.

**Showing the cause.** `read_reading()` keeps the two new fields, cleaned. `status` and the board name the process and the factory's own share while the last reading says pressure (R14, R15). The park record itself names only `OUTSIDE_BUSY`'s fixed words, since `runs/` reaches history with the change (R16). The intent's "holder the largest process outside the factory" is kept by showing the name beside the park, never inside it.

**Boundaries.** It always keeps today's waits and admission for pressure the factory can account for, and for every platform or moment it can't read. It asks first about nothing new: the park runs under the build's yes, as a gate's busy park does. It never names a process in a committed file, a trailer, a metric, an issue or a retrospective figure. It never parks a landing, a patch round, a spec draft, a mend, a reask or `decided`. It never starts an agent to diagnose the machine, never stops or signals another process, and never changes a gate's `MEMORY_BUSY` park.

## Contracts touched

- **Mechanism vs policy.** The rule names no process and no remedy. `fseventsd` and the scratch volume (2026-12-19-25) are one machine's facts, so the nudge gives the name and size alone.
- **The factory and core read each other's files through pinned copies.** `PARKED_RE`, `OUTSIDE_BUSY` and `read_reading()`'s new fields are copied in `factory_records.py` and pinned by `tests/test_modules.py`. `factory.py` still never imports `sdlc.py`. Core's busy-lock readers (`busy_held()`) only try the lock and never read its content, so the pid written into it changes nothing for them, and `BUSY_NAME` and `BUSY_GLOB` are unchanged.
- **`verdicts` decides from the rounds alone, reading no state file but its list.** It reads only files already on that list (the vouched `runs/parked.md` and `runs/unrun`, and `runs/mended`), and the clock only for a park. It never reads `MACHINE_READING`: the outside cause reaches it only through records `agent` writes from what it read as it started or as its session ended.
- **A park is vouched before it is written, and capped by the base branch's `[park] deadline`.** `_agent_busy()` reuses `park_fields()`, and every read goes through `capped_park()`, as a gate park's does.
- **The machine's reading is a record, never an input to admission.** `machine_slots()`' admission is unchanged. `outside_pressure()` is the one rule the intent allows, read only by `agent`'s start and `command-run`'s give-up line, and the docstrings say so (R18).
- **Writes before a WAIT.** None is added: the park and the `outside` line are written during a run the build's yes already approved, as a gate's park is.
- **`factory.py agent` is the one place the factory runs `claude`; host commands run only where listed.** No session or host command is added. `ps` is the plugin's own system read, like `sysctl` and `vm_stat`.
- **The scripts run on Windows.** `process_list()` runs nothing there. Its subprocess passes `encoding="utf-8"` and `errors="replace"` with no shell, and the atomic park write keeps `newline="\n"`.
- **Nothing local.** Test data names `examplecached`, never this machine's processes, and R16 pins that no name is committed.
- **`[review] sensitive`.** `autopilot.py` and `landing.py` are left unchanged: autopilot's behaviour holds through `_failed()`'s existing rule (R17), and landing tasks never park.

No invariant needs to change.

## Alternatives rejected

- **Only the holds' pids as the factory's own, as the intent words it.** With per-command holds a session's `claude` holds no slots, so every running session would count as outside, against the constraint never to stop for pressure the factory causes. The busy locks add exactly those processes.
- **Finding the factory's processes by command line** (`ps -o args`, matching `factory.py`'s path). That reads every `claude -p` prompt into the reading process, and it breaks when a change runs another version's `factory.py` from another path.
- **A fixed share of wanted as the line** (say, outside when the factory holds under 20%). That is a number with no meaning on any platform's scale. The counterfactual says what the intent asks: whether finishing would free it.
- **Parking a running session at its next command.** A `claude` turn can't be paused from outside without killing it. Making `command-run` give up at once under outside pressure would turn a builder's waits into failed commands its report has no UNRUN path for. The session keeps today's wait, and only a reviewer's reply is spared the mend.
- **Not counting the mend at all for an outside-unrun reply.** Each mend is a paid session, so pressure that keeps coming back would mean unbounded sessions. One rerun per role per round is the bound.
- **The subtraction: dropping `COMMAND_WAIT`, or the memory wait altogether.** That loses the common case the intent keeps, pressure the factory's own gates cause that clears as they finish.
- **Parking a gate at once on outside pressure.** The intent doesn't ask for it, and a gate already parks on `MEMORY_BUSY` after its wait.
- **Parking `mend`, `decided`, `reask`, landing and patch tasks.** `verdicts` doesn't name `mend` or `decided` as a `TASK_STEP` step, so a park couldn't stand in front of them and the supervisor would loop on the refusal. A reask follows the person's own yes. A landing stops the train rather than parking. A patch round never parks.
- **Naming the process in `HOLDER:`.** `runs/parked.md` reaches history with the change.
- **Windows through `tasklist`.** It gives no parent pid, so the factory's own share can't be read, and `wmic` is retired. PowerShell's process query takes seconds a reading. Windows keeps today's behaviour, and the per-command holds that cause UNRUN are already off there.
- **macOS's physical footprint (`top`, `footprint`) instead of rss.** One is slow and the other needs privileges. rss on both sides of the comparison undercounts both alike.
- **Leaving `.flag` on the deploy's failed line while renaming the register's.** The misleading name the nit retires would then live on in the other use.

## Verification

Run `./check.sh`. It is healthy when ruff, the formatter check and `claude plugin validate --strict` are clean and pytest is green with no test collected as zero.

Run `uv run --group dev pytest -q tests/test_machine.py tests/test_factory_park.py tests/test_unrun.py tests/test_board.py tests/test_modules.py tests/test_autopilot.py tests/test_metrics.py tests/test_sdlc.py -n auto --dist worksteal`. It is healthy when every test named in R1–R17 passes.

Run `uv run --group dev pytest -q -m portable`. The pure readers (R1, R2, R5, R12) and the Windows `process_list()` case are marked `portable` and pass.

The `checks.md` sections *The agent park is in the docs* and *The board's .flag rule is retired* exit 0, through `factory.py precheck` and `accept`.

The person's check, on a real machine (no paid run): hold memory from outside the factory (a large `bytearray` in a separate `python`) until `sysctl kern.memorystatus_vm_pressure_level` reads 2 or more. Then run a factory build to a review step. Healthy is: `/sdlc:status`'s Machine section reads `memory held by python…, <x> GB; the factory's own steps hold <y> GB`; the change is parked on `memory held outside the factory`; no reviewer session starts until the hog is ended; and after the next retry the review runs. The board's strip shows the same words.

