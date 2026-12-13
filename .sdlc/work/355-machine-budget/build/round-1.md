The machine budget is built and the full gate passes through `factory.py check 355`: 5685 passed, 61 skipped, lint and both plugin validations clean. Nothing is committed. Several tests went green on their first run because I wrote the code before them; I note which below.

**Slices built**
1. **Config and weights.** `[machine] slots` is read from the base branch only. Unset, the pool is the usable cores. A bad value or unknown key gives a warning; a different value in the checkout gives the "applies once it lands" warning. `gate_jobs` is still read, warns that it is deprecated, and has a `gate-jobs` entry in `.sdlc/deprecations.toml`. `step_weight()`: a gate or accept takes ¾ of the pool divided by `gate_jobs`, an agent 1, a UI agent 2, each kept between 1 and the pool size.
2. **The pool.** Tickets carry `kind` and `weight`; an old ticket reads as one gate slot. `take_plan()` decides which free slots a step takes: each ticket ahead claims what it may take, up to its weight, and one that can take nothing claims nothing. Gates may only use the first `gate_jobs` × gate-weight slots, so one gate too many always waits. Agents may only use the top `slots − gate_weight + 1`. `machine_slots()` replaces `gate_slot()`, keeps the memory wait for every kind, and `gate` and `check` use it. Each step's `SDLC_CPUS` is cores × weight ÷ slots.
3. **Agents.** `cmd_agent()` holds its weight from before the screenshots until the session ends; the "no session to resume" refusal now comes before the hold. Autopilot's sessions and the seed spec-writer hold the same way. Past the wait, the agent reports a problem and writes nothing. The session is told `SDLC_MACHINE_HELD`, `check` subtracts it, and `child_env()` strips it from every host command.
4. **Accept and precheck.** Both hold an accept's weight before anything is recorded (accept at `land`, precheck at `normal`). Precheck's `since` is stamped after the hold, and `_sdlc()` passes the share on to the acceptance checks.
5. **Core.** `sdlc.py`: `_machine_at()`, the hand gate taking a gate's weight, `gate_queue()` showing kind and weight, a kind and weight on each status row, and the kind on the board strip.
6. **Words and docs.** Every agent with `Bash` is asked in plain words to stay within `SDLC_CPUS` and to run the whole check only through its `check` command. The factory README, REFERENCE, CONTRIBUTING, AGENTS.md and the build skill are updated, `.sdlc/factory.toml` drops `gate_jobs = 1`, and `checks.md` holds the docs check.

**Tests**
- New file `tests/test_machine.py`. Seen red before their code: R1–R3 config and weights, R13 tickets, the R5 plan tests, and R12 agent wording.
- Green on their first run, because the code was already written: R2's bound, R6, R7, R4 across all seven step kinds, R8, R9, R10 and R11. I checked by reasoning (not by a red run) that each would fail without its code. For example, without the gate range, a pool of 10 with `gate_jobs = 3` leaves room for a fourth gate.
- R14 and R15 are new tests in `test_hand_gate.py`, `test_board.py` and `test_gate_queue.py`.
- About 15 existing test files moved to the new names: `machine_slots`, `machine_share`, and `cpus` passed to the `_sdlc` stand-ins.
- `test_train_run_starts_a_rounds_reviewers_together` now sets a pool of 24, because five reviewers no longer fit the default agents' room on 10 cores.
- The `_resolve_trunk` round-selection cap goes from 38 to 39, because the new test file is picked by a name collision.

**Changes to `plan.md`:** an "As built" section was added:
- `_claude()` keeps its `(argv, cwd)` signature. 36 test stand-ins depend on it, so the held weight is passed through `AGENT_HOLD` instead.
- `cpu_share()` is replaced by `usable_cores()` and `machine_share()`.
- In `cmd_agent()`, the resume refusal moved ahead of the hold.
- The test adjustments above.

**Left in `notes.md`:** a stale comment in `test_modules.py`, and the question of whether whole-session agent holds leave the pool idle.

- DECISION: [default] A gate (and accept) weighs ¾ of the pool, so one gate runs beside a few agents. Going ahead with ¾.
  - OPTION: ¾ — one gate at a time beside agents; a gate gets 7 of 10 cores
  - OPTION: all of the pool — fastest gates; every agent stalls during each one
  - OPTION: ½ — two gates at once; this repo's own history says that filled swap
  - WHY: the spec's R2, and the `.sdlc/factory.toml` record of two gates filling swap
- DECISION: [default] An agent holds its slot for its whole session. Going ahead with that; on 10 cores the default room is 4 agents at once, so a landing's five reviewers start in turn.
  - OPTION: whole session — simple, enforced by the script; can leave cores idle while sessions wait on the model
  - OPTION: only around commands — fuller use of the pool; relies on the agent's own promise, since the script can't see its commands
  - WHY: the spec's R4 and R6, and the nested check covers the heavy part
- DECISION: [default] `gate_jobs` keeps its meaning (the most gates at once inside the pool) instead of becoming a plain alias of `slots`. Going ahead with that.
  - OPTION: keep its meaning — no host config breaks; this repo's `gate_jobs = 1` doesn't shrink the pool to one
  - OPTION: alias of `slots` — closer to the intent's word; `gate_jobs = 1` would run every agent alone
  - WHY: the spec's "Contracts touched" says the alias would hold every agent behind one slot
- DECISION: [default] The `gate-jobs` shim's `remove_in` is 2.0.0. Going ahead unless told otherwise.
  - OPTION: 2.0.0 — the next major, where a config key may go
  - OPTION: a later minor — sooner cleanup; breaks hosts that still set it
  - WHY: removing a key hosts set is a breaking change
- DECISION: [default] A `check` run from inside an agent's session counts only the tickets ahead that could start in full right now. Going ahead with that; without it, a gate waiting at the head of the queue can deadlock agents whose checks wait behind it until `SLOT_WAIT`.
  - OPTION: whole-fit only for nested checks — no deadlock; a waiting gate is delayed by at most the checks the running agents start
  - OPTION: the same rule for every step — simpler; deadlocks until the one-hour wait expires
  - WHY: R6's promise that an agent's own check can always start
- DECISION: [default] Raise `test_the_selection_on_this_repo_is_bounded`'s `_resolve_trunk` cap from 38 to 39. Going ahead with that.
  - OPTION: 39 — the measured count with the new test file, picked only by a name collision
  - OPTION: keep 38 — would mean renaming or moving the new tests to dodge the selector
  - WHY: the cap is a measured count, and the new file legitimately joins it

- UNTESTABLE: none
- PERSON: run three builds and a landing in parallel on one machine, and check that the load average stays near the core count and that `status` and the board list agents and gates with their kinds; the maintainer

## Evidence

$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 355
$ uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_machine.py -n auto
$ uv run --group dev pytest -q tests/test_feature_map.py::test_agents_md_fits_100_columns tests/test_train.py::test_train_run_starts_a_rounds_reviewers_together tests/test_round_tests.py::test_the_selection_on_this_repo_is_bounded
$ grep -qF '[machine] slots' plugins/factory/README.md && grep -qF '[machine] slots' docs/REFERENCE.md && ! grep -q '^gate_jobs' .sdlc/factory.toml
