---
id: 567
slug: remote-gate-holds-one-core
kind: spec
created: 2026-12-25
updated: 2026-12-25
---

# 567 — A round gate that runs on GitHub holds one core, not a gate's share · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-25-14

1. **R1. `[commands] round_remote` is a commands key.** It sits in `sdlc.py`'s
   `CONFIG_KEYS["commands"]`. It is null by default, holds its string when set, and is never a
   warning. `.sdlc/setup.json` records it (`sdlc.py record`). Checks:
   `test_round_remote_is_a_commands_key` in `tests/test_config_resolution.py`. The gate's drift
   check fails while `sdlc.py drift` reports the key as `new`. `tests/test_surface.py`'s
   every-key-has-a-reader test fails if nothing reads it.
2. **R2. The remote attempt holds one agent slot.** This applies where a build round's gate
   (`_round_command()`) or a patch round's (`_patch_command()`) would run `round_check` at
   `Scope: round` and the base branch also sets `round_remote`. There, `factory.py gate` first
   runs `round_remote` through `_run_check()`, in the change's worktree, told the same
   `ROUND_ENV`. While it runs, the gate holds `machine_slots()` of kind `agent` (weight 1) at the
   gate's level, with `step="remote-gate"`. `SDLC_CPUS` is an agent's share
   (`machine_share(1, slots)`). Check: `test_a_remote_round_gate_holds_one_agent_slot` in
   `tests/test_factory_gate.py`. A stand-in `round_remote` reads the live holds while it runs, and
   the test fails if any hold is of kind `gate`, weighs more than 1, or if `SDLC_CPUS` is the
   gate's share.
3. **R3. Any exit but 75 decides the attempt.** On exit 0, 1 or anything else but 75,
   `round_check` never runs. The one attempt reads as a round attempt does today: `Command:` the
   `round_remote` command, `Exit:` its exit, `Scope: round`, and `Worktree:`, `Changed:` and
   `Untracked:` as now. It is PASS only on exit 0 with the tree as it found it. Check:
   `test_a_remote_round_gate_decides_on_its_own_exit`, parametrised on 0, 1 and 3. It fails if
   the stand-in `round_check` leaves its marker, or if the verdict isn't the exit's.
4. **R4. On exit 75 the round check runs here on a gate's share.** When `round_remote` exits 75
   within `GATE_TIMEOUT`, with the tree unchanged, its agent slot is let go first. Then, in the
   same `gate` call, `round_check` runs: told the same `ROUND_ENV`, with the gate's share in
   `SDLC_CPUS`, within a `GATE_TIMEOUT` of its own. It holds `machine_slots()` of kind `gate`,
   `step="gate"`, at the same level, waiting its turn in the queue and admitted as any gate is
   (its fixed weight and the gate turn, or its fit from the gates' history). Check:
   `test_a_remote_fallback_runs_the_round_check_on_a_gates_share`. A stand-in `round_check` reads
   the live holds and `SDLC_CPUS`, and the test fails if a `remote-gate` hold is still live, if the
   gate's hold weighs less than its fixed weight with no history, or if `SDLC_CPUS` is an
   agent's.
5. **R5. A fallback is one attempt.** It is recorded as one attempt in the round's (or patch
   round's) gate record. `Command:` is the `round_check` command, `Exit:` its exit, and
   `Scope: round`, `Worktree:`, `Changed:` and `Untracked:` are as for any round attempt.
   `Seconds:` adds the two runs and `Waited:` the two waits. The tail is `round_remote`'s output
   followed by `round_check`'s. The gate's JSON `why` says that `round_remote` couldn't run (exit
   75) and that `round_check` ran here. No line is added to or removed from the attempt's shape.
   Check: `test_a_remote_fallback_is_one_attempt`. It fails on a second `## Attempt` heading, a
   missing or extra line, or a `Seconds:` or `Waited:` that leaves out a part.
6. **R6. `round_remote`'s 75 is never a busy answer.** Even with the base branch's `[park] exit`
   at 75, a 75 from `round_remote` falls back (R4) and never parks. `round_check`'s own exit is
   then read for busy as today. Check: `test_a_remote_75_falls_back_even_where_75_is_busy`. It
   fails if `runs/parked.md` appears after the remote's 75, or doesn't appear after
   `round_check`'s.
7. **R7. Each run is held to the tree it found.** A `round_remote` that changes the change's files
   fails the attempt, whatever its exit, and `round_check` doesn't run. A `round_check` that
   changes them fails it, as today. The before and after hashes (`_landing_hashes()`) are taken
   around each run alone, so a base that moves while the fallback waits for its share isn't read
   as an edit. Check: `test_a_remote_round_gate_that_edits_the_tree_fails`. A stand-in that writes
   a file and exits 75 gives `FAIL` with `Tree: changed: …`, and `round_check`'s marker is absent.
8. **R8. A wait past `SLOT_WAIT` parks as today.** If either reservation waits past `SLOT_WAIT`
   (for slots or for memory), the change parks on `SLOT_BUSY` or `MEMORY_BUSY`, recording no
   attempt, as a gate that never got its slots does now. Check:
   `test_a_remote_fallback_that_waits_past_the_slot_wait_parks`. `SLOT_WAIT` is stood in small,
   and the gate turn is held by another process.
9. **R9. A remote run never teaches the gates' history.** The remote run's `MACHINE_USE` row and
   its `MACHINE_HISTORY` row name `step: remote-gate`, never `gate`, so
   `measured_cores(rows, "gate", …)` never reads one. A fallback's local run writes its rows as a
   `gate`'s. Check: `test_a_remote_round_gate_never_teaches_the_gate_history`, with
   `HISTORY_MIN_WALL` stood in at 0. It fails if a remote attempt adds a `gate` row, or a fallback
   adds none.
10. **R10. Every other gate runs as today.** With no `round_remote`, a round gate takes one
    reservation as now. With `round_remote` set, it never runs where `round_check` wouldn't:
    `gate --land` (and its `land_rest` and `bisect_check`), a round sent back to `check` by
    `_round_command()`'s or `_patch_command()`'s rules, `factory.py check`, and `sdlc.py gate`.
    Checks: the existing round-gate tests in `tests/test_factory_gate.py` pass unedited. A new
    test, `test_round_remote_never_runs_outside_a_round_check`, is parametrised on a landing and
    on a round whose changed paths pass `CHANGED_MAX`. It fails if the stand-in `round_remote`
    leaves its marker.
11. **R11. A remote pass can still be reused at landing.** `train.reusable_gate()` takes a
    `Scope: round` attempt whose `Command:` is either the base branch's current `round_check` or
    its current `round_remote`. Check: `test_a_remote_round_pass_is_reusable` in
    `tests/test_train.py`, with `land_rest` set. It fails if the remote pass is passed over while
    the same attempt naming `round_check` is reused.
12. **R12. `./check.sh --round --remote` hands 75 back.** Helper exit 0 runs the two validates
    alone. Exit 75 makes `check.sh` exit 75 with no other step run. Any other exit fails with
    nothing after it. `tests/remote_gate.py run`'s couldn't-run line names `./check.sh --round` as
    the gate to run here, and no longer says that it runs. Checks in `tests/test_round_gate.py`:
    `test_check_remote_hands_75_back` replaces `test_check_remote_falls_back_to_the_round` and
    `test_check_remote_fallback_still_stops_at_a_red_step`. It fails if any step follows the
    helper on 75, or if the exit isn't 75. `test_remote_gate.py` asserts the line's words.
13. **R13. The remote's budget fits the gate timeout on its own.** `remote_gate.BUDGET` plus five
    minutes for the validates fits in `GATE_TIMEOUT`, and no job of `gate.yml` runs longer than
    `BUDGET`. Check: `test_the_budget_fits_the_gate_timeout` replaces
    `test_the_budget_leaves_room_for_the_local_gate` in `tests/test_remote_gate.py`.
14. **R14. Every `gh` call goes to github.com** (nit 2026-12-25-14), the host the push always
    reaches. Each `gh api` call in `tests/remote_gate.py` ends with `--hostname github.com`. The
    helper's env (`Gate.env`) sets `GH_HOST=github.com` over the caller's, for the `--repo`
    calls. Check: `test_every_gh_call_names_github_com` in `tests/test_remote_gate.py`. The
    world's env holds `GH_HOST=ghe.example.invalid`, and the stand-in `gh` logs the `GH_HOST` it
    was given. The test fails if any `api` call lacks the flag or any call saw another host.
15. **R15. This repo is set up this way.** `.sdlc/config.toml` sets
    `round_check = "./check.sh --round"` and `round_remote = "./check.sh --round --remote"`, and
    its comment says which runs where. Check: `checks.md`, *This repo's round gate runs remote
    first*.
16. **R16. The docs say it.** These places name `round_remote`, its exit 75, and that the
    fallback holds a gate's share:
    - `docs/REFERENCE.md`: the `[commands]` example, the paragraph on the three commands, and the
      list of steps told `SDLC_CPUS`.
    - `plugins/factory/README.md`: the gate step.
    - `docs/CONTRIBUTING.md`: *The round gate off this machine*.
    - `.sdlc/SDLC.md`: *The gate and the slow gate*.

    Check: `checks.md`, *The docs name round_remote*.

## Design

**Assumptions, each checked in the code.**
- A gate's reservation is taken before its command runs (`_gate_step()` wraps `_run_check()` in
  `machine_slots()`), and only the command finds out whether the remote answered. So the factory
  must know that a command runs elsewhere before running it. Reading the exit afterwards is not
  enough: that would be the same `with` block, already holding a gate's share.
- `factory.py` reads `[commands]` from the base branch alone (`_base_command()`), so a change
  can't move its own gate off the machine.
- `tests/remote_gate.py run` already speaks the needed contract: 0 green, 1 red, 75 couldn't run.
  Today `check.sh` turns its 75 into a local `--round` run inside the same reservation.
- An agent-kind step locks only the top `slots - gate_weight + 1` slots (`slot_range()`), takes no
  gate turn, and weighs 1.

**The key.** `[commands] round_remote` is the round gate run somewhere else. Its contract, said
in REFERENCE.md: it checks what `round_check` checks, exits 0 or non-zero as a verdict, and exits
75 when it couldn't run, after which the factory runs `round_check` on this machine. It is read
only where `round_check` would run, so on its own it does nothing. 75 is fixed, as
`COMMAND_BUSY_EXIT` is, and is not a key.

**The gate step.** In `_gate_step()`, once `_round_command()` or `_patch_command()` has returned
scope `round`, the step looks up `remote = _base_command(root, base, "round_remote")`. With none,
everything runs as now. With one:

1. Enter `machine_slots(root, machine, change, "agent", level, step="remote-gate",
   record=folder)`. Inside, run `_git_forget()` and take `ran_on`, `unseen` and the first
   `before`. Then run `_run_check(root, remote, True, machine_share(1, slots), extra)` and take
   the first `after`.
2. Leave the block. If the exit was 75, no timeout or `OSError` happened, and the first
   before/after match, enter `machine_slots(root, machine, change, "gate", level, step="gate",
   record=folder)`, exactly the call a round gate makes today. Inside, run `_git_forget()`, take
   the second `before`, run `round_check` with the gate's `cpus` and the same `extra`, and take
   the second `after`.
3. `changed` is the union of each run's own changed paths. `code` and `exit_text` come from the
   run that decided. `output` is both outputs, in order. `seconds` adds the two run times,
   `waited` the two waits, and `slot` is the deciding run's. `busy_of()` reads only a deciding
   run that isn't a remote 75.
4. A `SlotWaitExpired` or `MemoryWaitExpired` from either block goes through today's busy path,
   which parks and records nothing. The park's retry runs the whole gate again, remote first.

The attempt is then written, vouched and emitted by today's code, unchanged. `Command:` names the
deciding run's command: `round_remote`, or `round_check` after a fallback. The `fallback` variable
that feeds the JSON `why` gets the fallback's words.

**Reuse.** `train.reusable_gate()`'s command test for scope `round` accepts the base branch's
`round_remote` as well as its `round_check`. Without this, a pass on the remote would never be
reused by a host that sets `land_rest`.

**`check.sh` and the helper.** `--round --remote` keeps its 0 and its other-exit branches. On 75 it
now runs `exit 75` where it used to set `local_tests=true`, so nothing local runs inside the
remote's one slot. `remote_gate.py`'s docstring and its couldn't-run message
(`"… The round gate runs here instead."`) now say that 75 hands the round gate back to its
caller: the factory runs `round_check`, and a person runs `./check.sh --round`. For the nit,
`Gate.__init__` adds `GH_HOST=github.com` to `self.env`, and the three `gh api` calls add
`--hostname github.com` at the end of their arguments, so the stand-in's matching on `args[:2]`
still holds. The stand-in `gh` in `tests/test_remote_gate.py` also logs its `GH_HOST`.

**What isn't edited.** `machine_pool.py` and `run_records.py` (`step_weight()`, the queue, the
history readers) stay as they are. The remote attempt is an agent-kind step under every rule an
agent's step already obeys. The fallback is a gate under every rule a gate obeys. `step` is
already a free name in the use and history rows (`_use_end()`, `measured_cores()`), so
`remote-gate` keeps the remote's rows apart with no change to their readers.

**Edge cases.**
- A host's `[park] exit = 75`: the remote's 75 is read as the fallback before busy is read (R6).
- A remote that times out (`GATE_TIMEOUT`) or doesn't start (`OSError`) is a FAIL with no
  fallback, as a round check that timed out is today. Its budget (15 minutes) leaves the timeout
  unreached in practice (R13).
- A fallback waits its turn from the back of the queue, with a fresh `since`. It doesn't keep the
  place its agent ticket had.
- While the remote waits, `status` and the board show its ticket as waiting for an agent slot, and
  the band counts its one slot under `agent`. Its hold's `step` says `remote-gate`.
- A worktree branched before this lands still holds the old `check.sh`, whose `--remote` falls
  back by itself. Once the base branch names `round_remote = "./check.sh --round --remote"`, a
  round gate in such a worktree whose remote can't run would run the local round gate inside the
  one agent slot, until the change takes the base in (`fresh`, or its landing's rebase). See the
  questions.

**Boundaries.**
- Always: the remote attempt holds one agent slot, and a local round gate runs only on a gate's
  reservation.
- Asks first: nothing new. The build's yes covers the gate as today.
- Never:
  - parses a command's text to guess where it runs;
  - adds a ticket kind;
  - changes `[machine] slots`, `GATE_SHARE`, the gate turn or the queue's order;
  - touches the landing gate's reservation;
  - lets the queue fill idle cores (a separate idea).

## Contracts touched

- **`_run_check()` is the one place the factory runs a host's command** (AGENTS.md, *The
  factory*). `round_remote` and the fallback's `round_check` both run through it, with
  `child_env()` and `ROUND_ENV`, in a process group of their own.
- **The machine pool: `[machine] slots`, `GATE_SHARE`, one gate turn, and no step overtaking one
  waiting for cores** (`machine_pool.py`'s docstring). None changes. The remote attempt is an agent
  step, so it sits in the agents' room. A check inside an agent's session still finds the
  `gate_weight - 1` slots below that room, because the remote's slot comes from the room. The
  fallback is a gate admitted as every gate is.
- **The gate record is the one proof of a build, and it is vouched.** The attempt keeps its shape:
  the same lines, one attempt per gate call, vouched before it is written by the same `_vouch()`.
  `sdlc.py`'s hand-gate copies of the record shape (`tests/test_hand_gate.py`) stay as pinned.
  One meaning moves: on a fallback, `Command:` names `round_check`, the command whose exit
  `Exit:` holds, where today it names the one command `check.sh` ran. See the questions.
- **The base branch decides the gate** (`_base_command()`). `round_remote` is read there alone.
- **`[review] sensitive`: `check.sh` and `tests/remote_gate.py`.** Both are edited, so the change
  gets the deep review. The helper still pushes only to the private mirror's `refs/gates/<login>/`,
  and with R14 every `gh` call it makes goes to the host it pushes to.
- **Nothing the helper prints names the mirror.** The new couldn't-run line and the factory's
  `why` name commands only.
- **Metrics trailers are extended, never redefined** (`scripts/metrics.py`). Close's `Sdlc-Use`
  gains a `remote-gate` line, sorted after `USE_STEPS` as any unnamed step is. `gate`'s line no
  longer counts remote waits.
- **A new config key whose default keeps today's behaviour is additive** (`.sdlc/SDLC.md`, *Always
  Tier 2*). No `RETIRED_KEYS` or `TEMPLATE_READS` entry is needed. `sdlc.py record` is rerun so
  `drift` reports nothing.
- **The scripts run on Windows.** No new import, and no new subprocess shape.

## Alternatives rejected

- **The factory reads `--remote` in `round_check`'s text.** That is one host's spelling put into
  the mechanism, which knows nothing of what a host runs (AGENTS.md, *Mechanism vs. policy*).
- **The command asks the pool for the rest of its share before it falls back.** `check.sh` would
  have to call `factory.py`, a host command running the plugin's script, and the pool would need
  a way to grow a hold that another process took on an open descriptor. That means more
  mechanism, a coupling no other host command has, and a second place that takes slots.
- **The factory reads exit 75 from `round_check` and reruns something.** It still doesn't know,
  before the run, that a given round check runs elsewhere, so every host's local `round_check`
  would be held on one slot. It also has nothing named to rerun.
- **A new ticket kind that holds no slot and no cores.** `TICKET_KINDS`, `read_ticket()` and
  `read_hold()` are shared with `sdlc.py`'s hand gate, `status` and the board. An agent slot
  already gives about one core, no turn, and a room that keeps the check-inside-an-agent rule.
- **Remote first as a fit-admitted gate on its own history.** Until five remote runs were
  measured, it would fall back to a gate's fixed weight and turn: the bug again, for every new
  host.
- **The fallback always on its fixed weight, never by fit.** With remote runs recorded as
  `remote-gate` (R9), the gates' history holds only runs made here. The remote runs already
  recorded as `gate` are few, and the 90th percentile reads the high end, so they can't shrink a
  gate's fit. "Like any gate" is the simpler rule, and it adds no switch to `machine_slots()`.
- **Keeping `check.sh --round --remote`'s inline fallback by hand and giving the factory a second
  form** (a new flag, or an env var telling it to hand 75 back). That means two meanings to keep
  for one helper. The inline fallback existed only because the factory had no way to run the
  local gate itself. Removing it is the subtraction the intent asked to be weighed. A person
  running it by hand gets the helper's reason and the command to run.
- **Adding `round_remote` to `run_digest()`.** The digest covers what a run is gated by.
  `round_remote`'s contract is to check what `round_check` checks, so where it runs doesn't change
  what a yes approved. Adding it would also touch four callers (`start`, `seed` and the two hold
  readers in `holding.py`). See the questions.
- **Letting a step that holds nothing fill cores the head of the queue can't use yet.** It touches
  the no-overtaking rule for every step. The notes call it a separate idea, and the intent keeps
  it as a question.

## Verification

- `./check.sh`: ruff, the format check, pytest and both validates pass. The summary's
  skipped count is as before.
- `uv run --group dev pytest -q tests/test_factory_gate.py tests/test_round_gate.py tests/test_remote_gate.py tests/test_config_resolution.py tests/test_train.py tests/test_surface.py`:
  every R1–R14 test passes, and no test of these files is skipped that wasn't before.
- `uv run --quiet --script scripts/sdlc.py drift`: reports nothing (`commands.round_remote` is
  recorded).
- `uv run --quiet --script scripts/sdlc.py config`: `commands.round_check` is
  `./check.sh --round` and `commands.round_remote` is `./check.sh --round --remote`.
- `checks.md`, run through `factory.py accept` at landing: *This repo's round gate runs remote
  first* and *The docs name round_remote* exit 0.
- The person's, since each spends the mirror's runner minutes (`.sdlc/SDLC.md`, *Checks only a
  person runs*):
  1. With `gate.mirror` set, start a factory round on a change. While its gate waits on the
     mirror, `sdlc.py status` (or the board's band) shows that change holding one agent slot, and
     a second change's gate starts beside it without `waiting for cores`.
  2. With `gate.mirror` unset (`git config --unset gate.mirror`, then set it again), a round
     gate's record shows the helper's couldn't-run line followed by the local `--round` run's
     output. Its `Command:` is `./check.sh --round`, and while it ran the band showed a gate's
     share.

