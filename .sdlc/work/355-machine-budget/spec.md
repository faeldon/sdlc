---
id: 355
slug: machine-budget
kind: spec
created: 2026-12-13
updated: 2026-12-13
---

# 355 — One machine budget for the factory instead of separate contention knobs · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Facts taken as given, each checked in this checkout:

- Today's pool is `gate_jobs` lock files, `sdlc-factory-gate-<k>.lock`, in the git common dir. `gate_slot()` takes one of them, as does `sdlc.py`'s copy `_hand_slot()`.
- The queue is the ticket files beside those locks, ordered by `queue_order()`. Its copies live in `factory_records.py`, pinned by `tests/test_gate_queue.py`.
- `SDLC_CPUS` is `cpu_share(gate_jobs)`, the usable cores divided by `gate_jobs`. `child_env(jobs)` gives it to the check, the landing build and every agent session (`_claude()` passes `cfg["gate_jobs"]`).
- `sdlc.py accept`, and so `precheck` and `accept`, run with no slot and no `SDLC_CPUS` of their own.
- A UI reviewer's `shots()` runs inside `cmd_agent()`, before its session.
- The hand gate already takes a factory slot while the factory is enabled (`cmd_gate()` in `sdlc.py`).

R1. `[machine] slots`, in the base branch's `.sdlc/factory.toml`, sets the pool. It is read from the base branch alone, as `gate_jobs` is now. Unset, the pool is the usable cores, the count `cpu_share()` reads today, and never below 1. A value that isn't a whole number of 1 or more leaves the default and gives a `config` warning. A checkout whose own value differs gets the "applies once it lands" warning. An unknown `machine.*` key gets an `unknown key` warning. Tests that fail without it: `test_machine_slots_default_to_the_usable_cores`, `test_machine_slots_are_read_from_the_base_branch`, `test_a_bad_machine_slots_warns_and_keeps_the_default`.

R2. `gate_jobs` keeps working, with the same meaning: the most gates at once. A gate's weight becomes `max(1, (slots * 3 // 4) // gate_jobs)`, so `gate_jobs = N` gates still fit side by side. When `gate_jobs` is set, `config` warns that it is deprecated and names `[machine] slots`. `.sdlc/deprecations.toml` gets a `[[shim]]` entry for it (`name = "gate-jobs"`, a `remove_in`, `where` and `test`). Tests: `test_gate_jobs_still_bounds_the_gates_at_once` and `test_gate_jobs_has_a_deprecation_entry`.

R3. A step's weight comes from one pure function, `step_weight(kind, slots, gate_jobs)`, in `factory.py`:
- `gate` and `accept` weigh the gate weight from R2.
- `agent` weighs 1.
- `ui-agent` (a UI reviewer, whose hold covers its screenshot run) weighs 2.
- Every weight is clamped to between 1 and `slots`.

No host key sets a weight. Test: `test_step_weights_are_the_plugins`, a table over pool sizes 1, 2, 10 and 64.

R4. Every heavy step the factory starts takes its weight from the pool before it starts, through the existing queue:
- a gate: `gate`, round or `--land`, with or without `--build`;
- `factory.py check`;
- `precheck` and `accept`, around their `sdlc.py accept` call;
- each `agent` session, held from before its screenshots, for UI roles, until its session ends.

With the pool full, none of them starts its command or session until enough slots come free. Test: `test_each_kind_of_step_waits_for_its_weight`, which stands in for the command and for `_claude()` and is parametrized over the kinds.

R5. A step starts only when the free slots it may take cover its own need plus the needs of every live ticket ahead of it in `queue_order()` that could start on what is free. So light steps never starve a heavy one, and no step waits behind one that couldn't start anyway. `queue_order()`'s keys are unchanged: land, then urgent, then dependents, then the longest wait. Tests: `test_a_heavy_step_is_not_starved_by_light_ones`, `test_a_step_does_not_wait_behind_one_that_cannot_start`, and the existing `test_a_freed_slot_goes_to_the_landing_first` still passing.

R6. Agent sessions together hold at most `slots - gate_weight + 1` slots. So once no gate holds the pool, a check an agent runs from inside its session can always start: it is never deadlocked behind the sessions that started it. Test: `test_agents_never_fill_the_room_a_check_needs`.

R7. An agent session's environment carries `SDLC_MACHINE_HELD`, the weight it holds. A `factory.py check` started with that variable waits only for the gate weight minus what it names (at least 0). `child_env()` strips the variable from every host command: the check, the build, the worktree setup, and `[ui] serve` and `shoot`. Tests: `test_a_check_inside_an_agent_counts_the_agents_hold` and `test_no_host_command_sees_the_agents_hold`.

R8. A full pool never fails or refuses a step: it waits. Slots and memory share one clock, bounded by `SLOT_WAIT` as today. What happens past it depends on the step:
- **A gate** parks the change on `gate slot` or `memory`, as now.
- **`check`** exits 1, as now.
- **`agent`** reports a `problem` naming the machine's slots, or memory, and leaves the change's folder as it found it: no `runs/<agent>.sessions` line, no landing step, no mend record and no `runs/costs.jsonl` row.
- **`precheck` and `accept`** refuse with nothing recorded.

Tests: `test_an_agent_past_the_wait_leaves_the_folder_as_it_was` and `test_an_accept_past_the_wait_records_nothing`, plus the existing park tests still passing.

R9. The wait is never counted in a step's own time:
- A gate's `Seconds:` still excludes it, and `Waited:` still records it.
- An agent's cost row starts its clock (`started`) after its hold is taken.
- `precheck`'s `runs/ready-waits.jsonl` row starts its `since` after the hold.

Tests: `test_an_agents_wait_is_not_in_its_time` and `test_a_prechecks_wait_is_not_in_its_ready_wait`.

R10. Memory pressure holds every kind of step under the same rule a gate follows now. A step that finds its weight free lets it go, and reads memory again every `MEMORY_POLL`. That holds at the head of the line and behind it. With nothing free, memory is not read. Test: `test_memory_pressure_holds_every_kind`, parametrized over the kinds.

R11. Each step is told its share, `SDLC_CPUS = max(1, cores * weight // slots)`, set over any value already there:
- a gate's check and build;
- `check`;
- the acceptance checks of `precheck` and `accept`, through the environment `_sdlc()` gives `sdlc.py accept`;
- every agent session.

`open-seed`'s worktree setup and `shots()`'s `[ui] serve` and `shoot` keep what they see today. Tests: `test_each_step_is_told_its_share` and `test_the_share_copies_are_the_factorys` (extended).

R12. Every agent in `plugins/factory/agents/` whose tools include `Bash` is asked, in plain words, to keep what it runs within `SDLC_CPUS`, and to run the whole check only through the `check` command its prompt names. None of them is given a test runner's flag for it. Test: `test_agents_that_run_commands_are_asked_to_keep_their_share`, which builds the list from each file's frontmatter and fails on a missing mention, or on a `-n "${SDLC_CPUS` in an agent's text.

R13. A ticket gains two fields: `kind` (`gate`, `accept` or `agent`) and `weight` (the slots it waits to take). `factory.py`'s `read_ticket()` and `factory_records.py`'s copy both read a ticket without them as `kind: gate` with `weight: 1`, which is what an older writer holds. Both keep refusing a bad value. The lock file names, `TICKET_NAME` and the levels don't change, so a run of the older version and the new one share one pool. Tests: `test_a_ticket_without_a_weight_reads_as_one_gate_slot`, `test_a_ticket_with_a_bad_weight_is_refused`, and `test_the_queue_copies_are_the_factorys` (extended).

R14. While the factory is enabled, the hand gate (`sdlc.py gate`) takes a gate's weight from the same pool. It reads `[machine] slots` and `gate_jobs` from the base branch through copies pinned to `factory.py`'s `step_weight()` and config reading, and its check is told its share. Without the factory it takes no slot and every core, as now. Tests: `test_the_hand_gate_takes_a_gates_weight`, `test_the_hand_gate_reads_the_machine_as_the_factory_does` (which replaces `test_the_hand_gate_reads_gate_jobs_as_the_factory_does`), and `test_the_machine_copies_are_the_factorys`.

R15. `gate_queue()` gives each waiting step's `kind` and `weight`. `status`'s `Gate queue` section names each row's kind, and the board's strip shows it, each node built with `textContent`. Tests: `test_status_shows_each_kind_waiting` (an extension of `test_status_shows_the_gate_queue`) and `test_the_board_strip_names_each_kind`, which asserts that `gate_queue()` carries `kind` and that `board.html`'s `gateQueue()` renders it.

R16. The docs say what this change makes true, and this repo's own config follows:
- `plugins/factory/README.md`, its *Configuration* block and its gate and gate-queue bullets;
- `docs/REFERENCE.md`, *The machine's share*, and the hand-gate paragraph;
- `docs/CONTRIBUTING.md`'s line on `SDLC_CPUS`;
- `AGENTS.md`'s two `gate_jobs` mentions in the factory map.

`.sdlc/factory.toml` drops `gate_jobs = 1`, now the default's meaning, and updates its comment. Check: a `checks.md` section, *The docs name the machine budget*. It greps for `[machine] slots` in the README and REFERENCE, and runs `! grep -q '^gate_jobs' .sdlc/factory.toml`.

## Design

**The pool.** It stays a set of slot locks in the git common dir, `sdlc-factory-gate-<k>.lock` for `k` in `range(slots)`. The names are kept so a process still running the older version shares the pool during an upgrade (REVIEW.md, *Two versions of the plugin's code in one run*). A lock is held on an open descriptor, so a step that dies frees its slots. One slot stands for one core's worth when `slots` is the default, so a step's `SDLC_CPUS` equals its weight there. A host that sets `slots` scales every share through `cores * weight // slots`.

**One acquire function.** `gate_slot()` becomes `machine_slots(root, change, kind, level, held=0)`. It reuses the ticket, the grace window, the shared clock and the place lines, but takes the step's net need (`step_weight(...) - held`) instead of one slot. `_take_place()` generalizes to taking `need` slots. It locks free slots in turn until it has enough for the needs ahead of it plus its own. Then it keeps its own and lets the rest go, as it does now with one. A need of 0 (a nested check whose agent already holds the gate's weight) takes nothing and doesn't wait.

R6's agents' room is kept by the lock range. An `agent` ticket may lock only slots in the top `slots - gate_weight + 1` indexes. A `gate` or `accept` ticket may lock any slot. So no count is kept in a file, and a crash leaves nothing to clean.

For R5's count, a ticket ahead that could not start on the free slots it may take is left out. That covers an agent whose room is full and a step whose need is more than is free. The rule stays "the needs ahead that could start", not "every ticket ahead".

**Call sites.**
- `cmd_gate`/`_gate_step()` and `cmd_check()` call it with `kind="gate"`. A landing is `level="land"`. In `cmd_check()`, `held` comes from `SDLC_MACHINE_HELD`.
- `_accept_attempt()` wraps its `_sdlc(["accept", …])` call with `kind="accept"`. The level is `land` when `cmd_accept()` runs in a landing, and `normal` for `precheck`. `_sdlc()` takes an optional `SDLC_CPUS` over its `host_env()`.
- `cmd_agent()` takes `kind="agent"` (or the `ui-agent` weight for `UI_REVIEWERS` reviewing) after its last refusal that needs no hold, and before `shots()` and before `record_closes()`. A task in `LAND_TASKS` waits at `level="land"`. `_claude()` gets `child_env(weight)` plus `SDLC_MACHINE_HELD`, instead of reading `gate_jobs` itself.
- The landing train runs its gates and builds as `factory.py gate --land` subprocesses, so `landing.py` changes only where `cmd_precheck()` stamps `since`.

**Config.** `DEFAULTS` gains `"machine": {"slots": None}`. `_machine(root)` reads the base branch's table and returns `{"slots", "gate_jobs", "gate_weight"}` with its warnings. `_gate_jobs()` stays as the reader of the alias. `load_config()` puts `cfg["machine"]` beside `cfg["gate_jobs"]`. Every caller of `cfg["gate_jobs"]` moves to `cfg["machine"]`.

**`sdlc.py` copies.** `_gate_jobs_at()` becomes `_machine_at(home, trunk)`, returning slots and the gate weight. `cpu_share()` takes `(weight, slots)`. `_hand_slot()` takes `need` slots with the same generalized `_take_place()`, and writes `kind: gate` and `weight` on its ticket. `gate_queue()` adds `kind` and `weight` to each row. Every copy is pinned to `factory.py`'s by `tests/test_hand_gate.py` and `tests/test_gate_queue.py`, as now.

**Edge cases.**
- `slots = 1`: every weight is 1, the agents' room is 1, and a nested check's need is 0. One step runs at a time and nothing deadlocks.
- Outside a git repo there is no pool: `(None, 0.0)`, unlimited, as now.
- A dead ticket ahead is skipped and cleared, as now.
- A step whose weight is more than the pool is clamped by R3, so it can always start once the pool drains.

## Contracts touched

- **The `SDLC_CPUS` value changes. This needs a person's decision.** The format and the variable stay. But under the default, a gate is told about three quarters of the cores, where `gate_jobs = 1` told it all of them. An agent session is told 1, where it was told every core. A host's check that reads it runs fewer workers, and an agent's own test runs get a small share. That is the point of the change, but it is a visible change to a contract hosts read, so REFERENCE.md says so and the release notes should too.
- **`gate_jobs` keeps its meaning,** the most gates at once, with its value now read inside the pool. It is not read as an alias of `[machine] slots`: under this repo's own `gate_jobs = 1`, that would hold every agent session behind one slot. This departs from the intent's word "alias" and needs the person's yes.
- **Config is read from the base branch alone** (AGENTS.md, the factory). `[machine]` joins `mode`, `gate_jobs`, `[park]`, `[models]` and `[ui]` there, with the same warning for a checkout's own value, so a change can't give its own steps more room.
- **`factory.py` never imports `sdlc.py`; core reads the factory's files through pinned copies.** The new reader, the weight function and the extended ticket parser each get a copy in `sdlc.py` or `factory_records.py`, pinned by tests. `factory_records.py` stays pure: no lock is opened and no process is run there.
- **The gate queue's ticket format is a shared contract.** The change is additive. Older readers keep only the keys they know, and newer readers treat a ticket without the new keys as one gate slot.
- **Writes before a WAIT.** No new write. Slot locks and tickets are existing state in the git common dir, which dirties no checkout.
- **The scripts run on Windows.** `fcntl` and `msvcrt` stay imported inside `_try_lock()` and `_unlock()`. New text writes pass `newline="\n"`.
- **Autopilot.** Its `parallel` still bounds changes in flight, and the pool bounds the machine beneath it. Its steps take weight like any other. It never marks a ticket urgent.
- **The loops' markers.** `SDLC_MACHINE_HELD` is a scheduling hint, not a boundary. An agent could forge it and only jump its own check's wait, like the urgent mark's limits in the same spirit. `child_env()` strips it from every host command, so no host tool inherits it.
- **AGENTS.md's map.** Its `gate_jobs` sentences are updated to stay true. No invariant moves.

## Alternatives rejected

- **`gate_jobs` as a plain alias of `slots`.** `gate_jobs = 1` would become a pool of one, and every agent session would run alone.
- **OS-level limits** (cgroups, `nice`, killing a process that runs over). Ruled out by the intent. They also don't exist alike on macOS, Linux and Windows.
- **Separate pools for agents and gates.** That brings back two knobs. The agents' room inside one pool (R6) gives the same protection with one key.
- **Weights a host can set.** That would be a knob per kind. The intent asks for one key and plugin-defined weights.
- **Holding an agent's slot only while it runs commands.** The script sees an agent's commands only when they go through `factory.py check`, so the hold would have to be the agent's own promise. The nested check (R7) covers the heavy part.
- **A count kept in a file instead of a lock per slot.** A crashed step would leave its count taken. A lock per slot is freed by the OS.
- **A pytest flag in the agents' prompts.** It holds only for this repo's tooling. Plain words hold for any host's.
- **New lock file names for the pool.** A run of the older version mid-upgrade would see an empty pool and double the load.

## Verification

- `./check.sh` passes: ruff, the format check, the suite and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto` passes. Every test named in R1 to R15 is in its output.
- `uv run --group dev pytest -q -m portable` passes, as CI's Windows job runs it.
- `uv run --quiet --script plugins/factory/scripts/factory.py config` in this checkout prints `machine` with `slots` equal to the machine's usable cores, and no warning about `gate_jobs` once `.sdlc/factory.toml` drops it.
- `uv run --quiet --script scripts/sdlc.py vet --strict` reports no problem, and `sdlc.py release`'s dry reading lists the `gate-jobs` shim as due only at its `remove_in`.
- The `checks.md` section *The docs name the machine budget* exits 0.
- The person's, not a requirement's check: run three builds and a landing in parallel on one machine. Watch that the load average stays near the core count and not several times over it, that `status` lists agents and gates waiting under `Gate queue` with their kinds, and that the board's strip shows the same.

Boundaries:
- **Always:** take weight before any heavy step starts, wait and never fail for want of slots, and read `[machine]` and `gate_jobs` from the base branch.
- **Ask first:** the default share (three quarters of the pool for a gate), and holding an agent's slot for its whole session.
- **Never:** OS-level limits, a host key per weight, a new lock name, or any change to `[park]`.

