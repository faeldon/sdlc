---
id: 524
slug: status-gives-the-orientation
kind: spec
created: 2026-12-22
updated: 2026-12-22
---

# 524 — /sdlc:status gives the orientation report, with more when the factory is enabled · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-22-8

**What `sdlc.py status` shows**

R1. `sdlc.py status` prints `■ Factory: enabled`, a line of its own right after its first line, when `factory_enabled()` says the factory is enabled for the repo, and nothing about it otherwise. A test in `tests/test_status.py` with a settings file enabling it, one disabling it and none fails if the line is missing in the first or present in the others.

R2. With the factory not enabled, no `runs/` folder, no supervisor ledger and no train state, the whole of `status`'s output holds no "factory", in any case. A test over a scratch repo with one open change and one register entry fails if the word appears.

R3. A factory change at `stage: build` with no owed record that reads, nothing holding its busy lock, no recorded stop or park, and nothing touched for more than `STALL_MINUTES` is stalled: `stalled_of()` gives its step from `runs/step.md`, else `build`, with `since` the time it was last touched, and `status` lists it under `■ Stalled` with `/sdlc-factory:build NNN`. Tests in `tests/test_stalled.py` fail if it is left under Building, and fail if it is called stalled in any of these cases: inside the minutes, with its lock held, with liveness or the last touch unknown, or while autopilot's loop runs a change autopilot opened.

R4. `status`, `status --json`'s `changes` and the board agree on R3's change. A test in `tests/test_stalled.py` fails if one calls it stalled and another doesn't, or if the board's card words name no step.

R5. With a train under way, `status` prints a `■ Train: <n>` section after the board's states. It lists each change in the train's order as landed, put back, or at its landing step (with what it waits on, when its record says). It then says that the train's loop is running, or that none is, with `/sdlc-factory:land NNN` for the first live change. With no train state, or one that won't read, the section is left out. Tests in `tests/test_status.py` fail on a wrong order, state, step or loop line, and on a section printed with no train.

R6. `status --json` carries the same reading as `train`, null with none. A test in `tests/test_status.py` fails if the two differ.

R7. The train is read by one new pure function in `scripts/run_records.py`, which accepts exactly the texts `factory.py`'s `read_train()` accepts and gives each change the state `member_state()` gives. A test over a shared table of texts, good and garbled, fails if they part, and `tests/test_train_lifecycle.py` has a cell for each new reader in every state.

R8. Reading R3's change and R5's train writes, creates and removes nothing in the checkout or the git common dir, and starts no `factory.py`. A test compares both trees before and after, as `test_status_reading_writes_nothing` does.

**What the skill reports**

R9. The skill's Step 3 defines one layout of three parts, in this order: the ranked instructions, left out when there are none; **WHERE THINGS STAND**; and **NEXT FOR YOU**, numbered steps that each lead with the exact command. Each part opens with its name as a bold line in capitals, with a rule between parts. Check: the `checks.md` section *The report's layout*.

R10. Without the factory line, the groups under WHERE THINGS STAND are the board's columns as `status` printed them, empty ones left out, then the register's next up. Check: the `checks.md` section *The report's layout*.

R11. The numbered steps follow Step 3's order of picks, its nine places unchanged in order, and every pick that applies gives its step, not only the first. Checks: `test_status_reads_next_up_s_two_groups`, which pins the ninth, and the `checks.md` section *The order of picks*, which finds the nine in order.

R12. Everything under `■ Needs you` and `■ Stalled` gives a step, though the change was touched a moment ago. Check: the `checks.md` section *The order of picks*.

R13. A put-back change's Landing line is described as the wait it is while its patch round runs (`→ the factory is patching it, in patch round <k>: wait for it …`), and is never a pick or a numbered step then. Check: the `checks.md` section *A patch round is a wait* (nit 2026-12-22-8).

**The side file**

R14. The factory's judgment for the report is in `skills/status/factory.md`, which `SKILL.md` names and reads only when `status` printed `■ Factory: enabled`. `test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate` fails if it is unnamed or holds a gate; the `checks.md` section *The side file* finds the condition beside the name.

R15. The side file says how to weigh landing now or waiting, when two changes overlap, how to check a ranked instruction against its how-to-check words, and how the columns fold into **In progress**, **Ready** and **Blocked**. Check: the `checks.md` section *The side file*.

R16. The skill and its side file run no `factory.py` and add no command to the skill's `allowed-tools`. `test_skills_run_the_script_through_uv` fails on the first; the `checks.md` section *Still one call* finds the same `Bash(...)` rules and the one `status` call.

**One layout, and the docs**

R17. `prompts/orienting.md`'s *The update* names `/sdlc:status`'s report as the layout, says where to read it, and no longer describes headings, rules, groups or numbering itself. The hook is unchanged. Checks: the `checks.md` section *One layout*, `test_the_factory_has_one_hook_after_a_summary` and `test_the_hook_prints_orienting_and_is_silent_in_an_agents_session`.

R18. The docs tell the truth after the change. The factory README's *What sdlc reads and writes of the factory's* names the train state for the Train section, a missing owed record, and `runs/step.md` and `runs/land-step.md` for `status`; `docs/REFERENCE.md` describes the factory line, the Train section and the wider Stalled rule; and the README's and `docs/FEATURES.md`'s lines on `/sdlc:status` no longer say it gives one next action. Checks: `test_the_readme_names_cores_reads_of_the_factory` and the `checks.md` section *The docs*.

R19. `./check.sh` passes.

## Design

**What `status` lacks today**, checked in the code against the three commands the orientation reads:

| The orientation reads | In `status` today | This change |
|---|---|---|
| `instruct --list`: words, rank, how-to-check words, name | All of it: `instruction_line()` prints `how to check:`, and `instructions()` returns the same keys as the factory's `open_instructions()` | Nothing |
| `sweep`: what stalled | `■ Stalled`, from `runs/owed.md` and the busy locks | Nothing |
| `sweep`: a change with no owed record and nothing running | Shown under Building, with no sign of it | R3 |
| `train`: under way, order, step | Only a change whose landing is in flight with no loop, under Needs you | R5 |

**The missing owed record (R3, R4).** Every step that can stall writes `runs/owed.md` as it ends, before it lets its busy lock go. A process killed later in a run is therefore already caught by the older record. The gap is a run killed before its first record. `_stall_reading()` returns early today without a record; it will try the busy lock then too, and give the step `run_records.read_step()` reads. `stalled_of()` stays pure, and reads `touched_ago`, which `cli_status()` and the board already put on each record from `last_touched()`. `_stalled_changes()`, behind `--json`, adds it only for a factory change at `build` with no record. The ten minutes cover the gap between `start` and the first `agent`. This is the same `stalled` object with the same keys, so the column, the board's words and `--json` need no new shape.

This never reads `loop_state()`. `sweep` keeps a fresh reading of the run's next step, which core can't have without the factory's logic; `status` names the last step recorded, and `/sdlc-factory:build NNN` works out the real one.

**The train (R5–R8).** `run_records.py` gets one pure function beside `train_order()`, taking the state file's text and giving the order with each change's `member_state()`. `sdlc.py` reads the file as `_train_order()` does, tries the run lock with `train_run_held()`, and adds each live change's step from its own `runs/land-step.md` with `read_land_step()`. `print_status()` prints it beside the gate queue, a section left out most of the time. The two comments that say core reads only the train's `order` are corrected.

**The factory line (R1, R14).** `cli_status()` calls `factory_enabled()`, the function `config`'s `factory.enabled` comes from, and prints the line. The script decides whether the side file applies and the skill reads it when told, as ship's branch files work through `preflight`. The skill therefore needs no `config` call, which keeps the intent's "one `sdlc.py status` call" and O5's promise to a host without the factory.

**The report (R9–R13).** Step 3 is rewritten in place; Steps 1, 2 and 4 keep their jobs.

- *Ranked instructions* open under **FOCUS PRIORITIES**, one line each: id, name (else the first line of its words) and rank.
- *WHERE THINGS STAND* has a nested bullet for each item: what it is, and where it is or what it waits on. A long group names the items that bear on a step and counts the rest. `vet --strict` problems lead the part when there are any. The flags in Step 2 (age, open questions, stubs) go in the item's own words.
- *NEXT FOR YOU* takes picks 1 to 8 wherever they apply, one step for each item, a change appearing once. Pick 9 gives its first line and at most two more, today's runners-up. Each step leads with the command `status` printed. Where it printed none, it leads with Step 2's action, or the answer asked for. A few words of why follow.
- With nothing to do, the one step is `/sdlc:intent`. The `■ Setup` line stays last, as printed.

The order of picks keeps its nine places. Two gain items they lacked. Pick 2, landing, takes a stopped or waiting deploy first, since close refuses every other change while one is open. Pick 3, finishing what's started, takes every change under Needs you or Stalled. Today a change that asked a question ten minutes ago counts as in flight and is never picked, which is the step O6 says the person must see.

**The side file.** `skills/status/factory.md` holds only what the report needs, from facts `status` printed:

- *Groups.* **In progress** is Planned, Designing, Building and Landing; **Ready** is Ready; **Blocked** is Stalled, Needs you and any change that waits on another. This is a fold of the printed columns, never a second classification.
- *Instructions.* Each ranked line gains how far along it is, a count where its parts can be counted. The skill reads a file the how-to-check words name, with `Read`, `Grep` or `Glob`. It never runs a command they name, giving it instead as `to check: <command>`, and never opens a change's folder. A standing instruction is named only when it changes a step.
- *Landing.* A change at `test` under Ready lands with `/sdlc-factory:land`, several in one step. The step says now or wait and why, weighing what waits on it, what is in flight, an open deploy, a train and the machine's load. It is a recommendation; the landing's own question decides.
- *Overlaps.* Two changes overlap when one would change what the other builds on. A shared file alone is not an overlap, and file overlaps are the landing question's to show.
- *A train with no loop* is a step in pick 2.

**The orientation prompt (R17).** *Reading and judging* stays whole: the hook prints it after a summary, and the build and land skills name it. *The update* keeps what is the supervisor's alone: when to give it, background steps, dropping a step once done, the `!` prefix, and the line saying when counts were read. For the shape it names the three parts in order and points to Step 3 of `skills/status/SKILL.md` and its `factory.md`, in the `sdlc` that `factory.py sdlc-path` finds. The supervisor reads those once a session and again after a summary.

**Boundaries.**

- *Always:* the skill reads only, from one `status` call and `vet --strict`.
- *Asks first:* any change to the order of the nine picks.
- *Never:* `status` running `factory.py`, a judgment such as land-or-wait in `sdlc.py`, a new command or skill, or an edit to `sweep`, `train` or `instruct`.

## Contracts touched

- **sdlc never runs `factory.py`, and reads a run's records only in `run_records.py`.** Kept: the train's parsing goes there, pinned to `read_train()` (R7), and the README lists each read (R18).
- **Mechanism against judgment.** Kept: the script gives facts (a stall, a train's state, whether the factory is enabled). Weighing stays in the side file.
- **Skill side files.** `factory.md` has no frontmatter, WAIT, commit or `ship`, and `SKILL.md` names it.
- **`READS_CONFIG`: a skill that reads a config key runs `config`.** The skill reads no key, since `status` resolves it. `sdlc:status` stays out of the table.
- **The board and `status` can't disagree.** Kept: both use `stalled_of()` and `column()`. The board therefore also moves R3's change from Building to Stalled.
- **AGENTS.md, *The factory*,** says what core uses `factory_enabled()` for. It gains the status report, a wording edit and not a change of rule.
- **Windows.** The new lock tries reuse `_ticket_alive()`, and paths and encodings follow the existing readers.

No invariant needs to change.

## Alternatives rejected

- **A new orientation skill.** A second command to remember, which the person turned down.
- **`status` running `factory.py sweep` or `train`.** Breaks the plugin boundary, for facts already in files core can read.
- **Land now or wait decided in `sdlc.py`.** It is weighing, which belongs in skills.
- **The skill running `sdlc.py config` for `factory.enabled`.** A second call and a long JSON answer in every host, only to learn one flag `status` can print.
- **Removing instead of adding: dropping the orientation's update and leaving `/sdlc:status` as it is.** It would leave one layout, but the less useful one.
- **Moving the orientation's whole *Reading and judging* into the side file.** The supervisor needs it whole after a summary, and the hook can only print the factory's own file. Most of it (one change or several, conversations, when to update) has no place in a status report.
- **The layout in a file of its own.** Every host's status run would pay another read to save the supervisor one.
- **Showing a run with no record on its Building line only.** It would be a stalled run outside Stalled, and the board and `status` would each need new words.
- **Dropping `sweep`, `train` and `instruct --list` from the orientation's reads.** `sweep` still gives a fresh next step, and the build and land skills act on all three. A later change can cut them if the report proves enough.
- **Running the commands how-to-check words name.** `/sdlc:status` is read-only and a budget; the supervisor's session still runs them.

## Verification

Run unattended:

- `uv run --group dev pytest -q tests/test_status.py tests/test_stalled.py tests/test_train_lifecycle.py tests/test_modules.py tests/test_skills.py tests/test_supervisor.py`: all pass.
- `uv run --quiet --script scripts/sdlc.py accept 524`: every section of `checks.md` exits 0.
- `./check.sh`: ends green, `claude plugin validate --strict` included.

The person's, since each needs a session with a model:

- With the factory enabled, start `claude --plugin-dir .claude/worktrees/524-status-gives-the-orientation` and run `/sdlc:status`. The three parts come in order, everything under Needs you has a numbered step with its command, and a ready change says land now or wait and why.
- The same in a repo without the factory. The groups are the board's columns, nothing names the factory, and the session never read `factory.md`.
- After a context summary in a supervisor session, the next update has the same layout as `/sdlc:status`.

