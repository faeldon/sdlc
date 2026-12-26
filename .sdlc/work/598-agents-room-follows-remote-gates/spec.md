---
id: 598
slug: agents-room-follows-remote-gates
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 598 — The agents' room follows how gates run, and status shows it · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Terms used below:
- **The agents' room** is today's `slot_range("agent", slots)`: the top `slots - gate_weight + 1` slots. On 18 slots that is slots 12–17.
- **The wide room** is every slot except the gates' turn. It is never narrower than the agents' room. On 18 slots that is slots 1–17.
- **Remote-first** means the base branch's `.sdlc/config.toml` names both `[commands] round_check` and `round_remote` (`factory._round_remote()`).

R1. `run_records.slot_range("agent", slots, wide=True)` is `range(min(1, gate_weight - 1), slots)`. `wide=False` (the default) stays `range(gate_weight - 1, slots)`, and a gate's or an accept's range is unchanged. With 18 slots, the wide room holds 17 slots and the agents' room 6. With 1 or 2 slots the two are equal. Check: a new portable test, `test_the_wide_room_is_every_slot_but_the_turn`, run over 1, 2, 4, 10, 18 and 64 slots. It fails if the wide room ever includes slot 0 on a pool of 3 or more, is ever narrower than the agents' room, or if `wide=False` changes. `test_the_slot_ranges_keep_room_for_a_check` passes unchanged.

R2. On a remote-first base branch, only one kind of hold takes the wide room: a `command-run` hold whose `command_kind()` is `small`. Every other agent hold keeps the agents' room:
- a whole-session hold (the fallback, and 419's `whole`);
- a `suite` or `remote` command;
- a remote gate (`step: remote-gate`);
- a UI reviewer's screenshots.

Check: a new test, `test_only_a_small_command_takes_the_wide_room`. It uses a remote-first base branch and 18 slots, with six agent holds filling the agents' room. Eleven `small` commands taken through `command_hold()` must all start with no wait: this is the 2026-12-26 load. A `suite` command must give up at a short `SLOT_WAIT`. The test fails if any hold other than a `small` command takes a slot below the agents' room.

R3. Where the base branch is not remote-first, nothing changes, and a `small` command waits once the agents' room is full, as it does today. That covers a base branch with neither key, one with `round_remote` but no `round_check`, and a change whose own checkout names both keys while the base branch doesn't. Check: a new test, `test_a_host_without_a_remote_round_gate_keeps_the_agents_room`, which covers all three cases. The last case is how the test catches a change widening its own room.

R4. A ticket waiting in the wide room says `"wide": true`. `read_ticket()` gives `wide` as True only for the JSON boolean `true`, and False otherwise. So an older writer's ticket and the hand gate's keep the agents' room. Check: cases added to the `read_ticket()` tests: absent, `true`, `false`, `"yes"` and `1`. Only `true` reads as wide.

R5. While any `gate` or `accept` ticket waits in the queue, wherever it stands, `take_plan()` gives a wide ticket only slots inside the agents' room. A running command is never held back. Check: a new pure test, `test_a_waiting_gate_keeps_small_commands_in_the_agents_room`, using queues where a slot below the agents' room is free:
- With no gate ticket in the queue, the wide ticket is given that slot.
- With a gate ticket ahead of it, the wide ticket isn't given that slot.
- With a gate ticket behind it, the wide ticket isn't given that slot either.

R6. The 355 R6 guarantee holds with the wide room in force. Only the holds R2 keeps in the agents' room can wait on a check inside an agent's session, so those waiters never number more than the agents' room. A check inside a session (`gate`, `held=1`) that finds `small` commands below the agents' room starts once those commands end. While it waits, no new `small` command takes a slot there. Check: a new test, `test_a_check_inside_a_session_starts_once_the_small_commands_end`. With the agents' room full of `suite` commands and every other slot but the turn held by `small` commands, it starts the check and confirms the check waits. It then confirms a new `small` command can't take a freed slot below the room, releases the `small` commands, and asserts the check then starts. `test_agents_never_fill_the_room_a_check_needs` passes unchanged.

R7. Both scripts read the room the same way. `machine_pool._machine()` and `sdlc.py`'s `_machine_at()` each return whether the wide room is in force, read from the base branch's config and never from the checkout. Check: the test in `tests/test_hand_gate.py` that already pins `_machine_at()` to `_machine()` is extended to the new field. It covers a remote-first base branch, one that isn't, and one where only the checkout names the keys.

R8. `status`'s machine line names the agents' room after the slots by kind, still on one line:
- not remote-first: `■ Machine: 6 of 18 slots in use (agent 6); agents 6 of 6; slots by measured fit 0, by fixed weight 6`;
- remote-first: `■ Machine: 9 of 18 slots in use (agent 9); agents 6 of 6, small commands 9 of 17; slots by measured fit 0, by fixed weight 9`.

The first figure after `agents` counts the slots agent holds take inside the agents' room. The first figure after `small commands` counts every slot agent holds take. Both come from each live hold's `slots`. Check: `test_status_says_how_each_held_step_was_admitted` is updated to the new wording, and a new remote-first test, `test_status_names_the_agents_room`, asserts both lines exactly.

R9. `machine_use()` returns the same figures, and the board's Machine strip shows them in its legend, worded as `status` words them and built with `h()`. Check: a new test, `test_the_board_names_the_agents_room`, built like `test_the_board_counts_holds_by_admission`. It runs `machineLine` under node over a `machine_use()` reading and asserts the legend's text in both cases.

R10. The docs that state the room are updated, and no doc still says agents never hold more than the pool less a gate's weight plus one without naming the exception. The README's *One machine budget* and *Per-command slots* name the wide room, who takes it, and that a waiting gate keeps it closed; so do `plugins/factory/MACHINE.md` and its quoted `status` line, `docs/REFERENCE.md`'s `Machine:` line, and the docstrings of `machine_pool.py` and `slot_range()`. Check: the `checks.md` section `## The docs name the wide room`. Its `sh` block uses `grep` to confirm the README, `MACHINE.md` and REFERENCE each name the wide room and the `agents <n> of <n>` figure. MACHINE.md's quoted line is also pinned by `test_the_machine_doc_quotes_what_the_code_prints`.

R11. `./check.sh` passes.

## Design

**What the room protects.** The agents' room keeps a check run inside an agent's session from waiting forever. Such a check is a `factory.py check` that holds a gate's weight less what its session or command already holds (`MACHINE_HELD`, 355 R7). It waits for that weight while still holding its agent slot. If every agent slot were held by such waiters, none could start: that is hold-and-wait. Limiting agents to the top `slots - gate_weight + 1` slots means that even with every agent slot held, the gate's weight less one is still free.

Only `factory.py check` nests this way, and `command_kind()` never calls it `small`: it is a `suite` on a host that isn't remote-first and a `remote` on one that is. The same holds for a whole-session hold, which the check runs inside. So any hold that might wait on a nested check stays in the agents' room. The wide room is only for commands that never wait on the pool while holding a slot. This is how R6 survives the wider room.

**Why remote-first.** On this repo's base branch, round and landing gates run on GitHub first, each holding one agent slot for its whole run (`step: remote-gate`). The slots below the agents' room are kept for a local gate that now runs only on a fallback (exit 75), when `remote_pays()` says a local run is cheaper, or for an `accept`, `precheck` or hand gate. On 2026-12-26 the agents' room was full while CPU sat at 0.2×. The reviewers' waits in 581's `machine-waits.jsonl` are all `step: command`, so they were per-command holds. Where round gates run locally (not remote-first), those slots are in use, so nothing changes there (R3).

**The pure rules, in `scripts/run_records.py`:**
- `slot_range(kind, slots, wide=False)` gives the wide or the agents' range for an agent (R1).
- `slot_pick(..., wide=False)` passes it through. An agent still picks the highest slot first, so `small` commands fill the agents' room before going lower, and they reach the slots below it only when more than `slots - gate_weight + 1` agent holds are live.
- `take_plan()` reads each ticket's `wide`, defaulting to False. First it works out whether any `gate` or `accept` ticket is in the queue; if one is, every ticket is treated as narrow for this plan (R5). Every reader works from the same queue, so the factory's pool, the hand gate and `status` agree on each plan.
- `read_ticket()` keeps `wide` the way it keeps `turn` (R4).

All of these stay pure.

**The budget.** `machine_of(slots, wide=False)` adds `"wide"` to the dict every step reads. `_machine(root)` sets it from `factory._round_remote(root)`, which reads the base branch the way `_base_command()` does. `sdlc.py`'s `_machine_at(home, trunk)` sets it from the base branch's `.sdlc/config.toml` at `trunk`, using the reading `_config_at()` already does (R7). No new config key: `[machine]` keeps `slots` alone.

**Admission, in `machine_pool.py`.** `machine_slots()` takes `wide: bool = False` and uses it in three places:
- `_take_ticket()` writes it into the ticket;
- the `slot_pick()` call that decides whether to read memory uses it;
- `_use_text()` names the room the step itself waits in.

`command_hold()` passes `wide=machine["wide"] and size == "small"`. `cmd_command_run()` already works out `size` before it holds (R2). No other caller passes `wide`, so these all stay as they are:
- `agent_hold()`'s whole-session hold;
- `_remote_check()` and `_held_run()`'s remote gate;
- the landing's remote path;
- the UI screenshots;
- every gate, `check`, `accept` and `precheck`.

**Reporting.**
- `sdlc.py`'s `machine_use()` adds the two figures (R9). For the agents' room, `used` is the slots of live agent holds inside `slot_range("agent", slots)` and `size` is that range's length. On a remote-first base branch, the small commands' figure counts every slot live agent holds take, out of the wide range's length. Both come from each hold's `slots`, which `read_hold()` already reads.
- `status`'s line inserts them after the kinds (R8).
- `board.html`'s `machineLine` adds one legend item with the same text, built with `h()`.

`CAUSE_WORDS` is unchanged in both files.

**Edge cases:**
- With 1 or 2 slots, the wide room equals the agents' room, so nothing changes.
- With no pool (outside a git repo), nothing is held, as today.
- On Windows, and on any host where per-command holds can't be relied on, sessions hold whole, so they stay in the agents' room.
- A reviewer's mend or reask under 419's `whole` stays in the agents' room.
- A ticket written before this change reads as narrow.
- If the base branch's config changes while steps wait, each command reads `_machine()` as it enters. A ticket already waiting keeps the room it was written with until it starts. That can only make one command's room narrower or wider once, never let two steps hold one slot, because the slot locks decide who holds.
- A local gate on a remote-first host waits at most for the `small` commands already holding slots below the agents' room. While it waits, none starts there (R5). Each `small` command ends within its Bash call's timeout.

**The numbers here.** 18 slots, gate weight 13:
- the agents' room is 6 slots (12–17), and the wide room 17 (1–17);
- with the agents' room full of remote gates or `suite` commands, eleven `small` commands fit beside them (R2's test);
- slot 0, the gates' turn, is never taken by an agent, so a gate on its fixed weight never waits for its turn behind a command.

### Boundaries

- **Always:**
  - read whether gates run remotely from the base branch's config;
  - keep every hold that may wait on a check inside a session in the agents' room;
  - keep slot 0 out of every agent's reach on a pool of 3 or more.
- **Ask first:** any change to `GATE_SHARE`, a step's weight, a remote gate's hold, or a new `[machine]` key. Each is its own decision.
- **Never:**
  - pre-empt a running step;
  - change a host that isn't remote-first;
  - change `CAUSE_WORDS`;
  - read the room from the checkout's config;
  - let the room depend on the history.

## Contracts touched

- **`scripts/run_records.py` stays pure** (AGENTS.md, *Modules loaded by path*). `slot_range()`, `slot_pick()`, `take_plan()` and `read_ticket()` take the room as an argument or a ticket field. They run no subprocess, import nothing from `sdlc.py`, and read no file or config.
- **Policy from the base branch** (*Mechanism vs. policy*; the intent's constraint). Whether the room widens is read from the base branch's `.sdlc/config.toml`, as `_base_command()` and `_config_at()` read it, never from the change's checkout. R3 and R7 test the checkout-only case, so a change can't widen its own agents' room.
- **The factory never imports `sdlc.py`** (*The factory*). Each script computes the flag with its own reading. Both apply it through `run_records`' shared pure rules, and `tests/test_hand_gate.py`'s existing pin between `_machine_at()` and `_machine()` is extended to cover it (R7).
- **Loaded by path.** `machine_pool.py` calls `factory._round_remote` through its live view of `factory`, never through an import. `tests/test_modules.py`'s placement rule holds: the pure rules stay in `run_records.py`, and admission stays in `machine_pool.py`.
- **The board writes nothing and builds every node with `textContent`** (*The board*). The new legend item goes through `h()`.
- **`CAUSE_WORDS` is the same in `sdlc.py` and `board.html`.** It is unchanged.
- **The scripts run on Windows.** No new subprocess or platform module is added. Windows sessions hold whole, so they stay in the agents' room.
- **What a host already has.** The ticket gains an optional field, and an older ticket reads as before. No config key, frontmatter key or trailer changes. Nothing in `defaults/`, `guide/` or `templates/` changes, so `sdlc.py record` isn't needed. The `status` line gains words; it doesn't change what any existing word means.
- **355 R6** isn't loosened. Its guarantee now rests on a narrower statement: what may wait on a nested check is kept in the agents' room (Design, *What the room protects*). The README sentence stating it is rewritten to say so (R10).

## Alternatives rejected

- **Size the reservation by a fallback's measured fit weight (the intent's recommendation for its first question).** The machine history (`MACHINE_HISTORY` in the git common dir) puts the 90th percentile of this repo's last 20 local `check` and `gate` runs at about 11 cores. On 18 usable cores, `fit_weight()` gives 12 slots, so the agents' room would grow from 6 to 7. That doesn't meet the Outcome's eleven agent steps. The room would also follow the history, so two readers could disagree, and `status` would need a reader for the history it doesn't have today. And a fit-admitted check falls back to its fixed weight when there is no CPU reading (always on Windows), so a reservation sized by fit would break R6 exactly there.
- **Remove the reservation outright (the intent's own subtraction).** On 18 slots, seven checks inside sessions, each waiting while holding its own slot, block one another until `SLOT_WAIT`. That is most likely during a billing stop or an outage, when every round check falls back at once.
- **Widen every agent hold on a remote-first host.** A whole-session hold or a remote gate sits for minutes. Below the agents' room it would keep a local gate or an `accept` waiting for minutes. Whole sessions can also nest a check, which would bring back the hold-and-wait above.
- **Remote gates hold no slot.** Their local CPU use is small, but 567 chose one agent slot so they show on the board and bound what runs at once. Undoing that is a separate decision, and on its own it still leaves agents with 6 slots.
- **Run `factory.py check` unheld in `command-run`, so it never nests.** That changes the hold on every host, including ones that aren't remote-first. Keeping `suite` and `remote` commands in the agents' room gets the same guarantee with no change to them.
- **Follow recent fallbacks as well as the config (the intent's third question).** `remote_pays()` reads overhead from runs that decided, never from fallbacks, so this would be a new reading of history. With nesting holds kept in the agents' room, a stretch of fallbacks costs a local gate only the wait for running `small` commands.
- **A fourth cause, `turn`, worded "waiting its turn" (the design notes' first reading).** The notes' own correction withdrew it: the waits were real, because the agents' room was full, not because steps were queued behind the head.
- **New wait words, `agent slots full` or `gate turn busy` (the intent's fourth question).** `status`'s queue line and the board card already name the ticket's kind beside `slots full`. With the room figures on the machine line, a `slots full` agent wait can be checked against `agents 6 of 6`. A `gate turn busy` cause would be a new ticket cause and a change to the shared `CAUSE_WORDS`, for a case the machine line already shows: a gate holding slot 0.
- **A `[machine]` key for the room.** The intent adds none unless one is needed, and none is: the room follows `round_remote`, which the host already sets.
- **Let `land_remote` widen the room too.** A landing's gates aren't checks inside a session; they rank `land`, ahead of every agent command, and a host with `land_remote` but no `round_remote` still runs its round gates here, where the reserved slots are in use.

## Verification

- `uv run --group dev pytest tests/test_machine.py tests/test_gate_queue.py tests/test_hand_gate.py -q -n auto --dist worksteal`: all pass, including the new tests named in R1–R9.
- `uv run --group dev pytest -q -m portable`: passes. R1's and R5's pure tests are marked `portable`.
- `./check.sh`: ruff, the format check, the suite and `claude plugin validate --strict` all pass (R11).
- The change's `checks.md`, run through `sdlc.py accept` at ship: `## The docs name the wide room` exits 0 (R10).
- The person's own checks, which spend real runs:
  - During a factory run with remote round gates and several reviewers starting together, `sdlc.py status` shows `agents 6 of 6, small commands <n> of 17` while reviewers' commands run.
  - Each change's `runs/machine-waits.jsonl` afterwards shows no `step: command` row with seconds on the pool while `small commands` was under 17.
  - During a fallback (no `gate.mirror`, so `round_remote` exits 75), a round's local `check` starts once the commands then running end, and its `Waited:` is close to what it was before this change.

