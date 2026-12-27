---
id: 596
slug: marshal-plans-the-train
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 596 — A marshal agent plans the landing train and rules on its patch rounds · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-26-27, 2026-12-26-33

Each test named here is new unless it says it already exists. "A fake marshal" is the suite's fake
`claude` (`tests/conftest.py`'s `FAKE_CLAUDE`, driven through `tests/train_driver.py`) replying with
a `RULING:` line.

**The role**

1. **The role and its model.** `marshal` is a factory role. It has its own
   `plugins/factory/agents/marshal.md`, whose tools are exactly `Read, Grep, Glob`, and it is in
   `ROLES`. `FIXED_MODELS` gives it `opus`, and the base branch's `[models] marshal` overrides that.
   `test_agents_have_their_tools_and_nothing_more` (existing; `AGENT_TOOLS` gains `marshal`) fails
   on any other tool. `test_the_marshal_runs_on_opus_unless_models_says` (`tests/test_train.py`)
   fails if the default is lost or the override is ignored.
2. **Its goal.** `agents/marshal.md` states the goal and the limits:
   - Land every change the yes covers that can land on its terms. Put back, with why, what can't.
     Stop for the person when the call is theirs. Never land the batch at any cost.
   - It never edits, commits or runs a step: it returns a ruling, and the script checks it and acts
     on it.

   Check: the `checks.md` section `marshal-goal`.
3. **A fresh, vouched session.** `factory.py agent <NNN> --task marshal` runs the marshal in a
   fresh session every time (`--session-id`, never `--resume`).
   - It is refused, writing nothing, in four cases: no train is under way; the train's state names
     no call on that change waiting for a reply; that call already has a reply; or `--role` names
     anything but `marshal`.
   - It files the reply at `runs/marshal-<k>.md` in that change's folder, vouched in the records
     ledger before it is written. `k` is the next free number in that folder.
   - It records the session in `runs/marshal.sessions` and its figures in `runs/costs.jsonl`, with
     purpose `land`.

   Checks: `test_the_marshal_runs_fresh_and_files_a_vouched_reply` and
   `test_the_marshal_task_is_refused_unless_the_train_named_it` (`tests/test_train.py`).
4. **The records are in its prompt.** The prompt is built from `prompts/marshal.md` (its parts in
   `PROMPT_PARTS`) and holds:
   - why it is called, and the change the call is about;
   - the train's order and each change's place in it (live, landed, proposed or ejected);
   - for each live change: its title, its lines added and removed outside the change folders since
     its merge base, its changed paths, which other live changes it overlaps, its `depends_on:`
     among them, and the paths it touches that the base branch's `[review] sensitive` names;
   - every earlier call in this train, with its ruling and outcome;
   - every failure the train recorded, with who broke whom (R9);
   - the open instruction lines, as `instruct --list` gives them.

   `test_the_marshal_prompt_carries_the_trains_records` fails if any of these parts is missing
   from the prompt the fake `claude` received.
5. **Only with two or more live changes.** The marshal is called only while two or more changes
   are live. In a train of one, or once only one change is live, no call is made and every step is
   today's. `test_a_train_of_one_never_calls_the_marshal` fails if the fake `claude` log shows a
   marshal session.

**The plan**

6. **It plans the order first.** The first reading of a train with two or more live changes names
   the step `marshal` (`why: plan`) for the first live change, before any `commit` or `stack`.
   - An `ORDER` that passes R7 becomes the train's order, and the changes stack in it.
   - `CONTINUE` keeps `land-check`'s order.
   - `test_the_marshals_plan_sets_the_stack_order` fails if the stack ignores a valid `ORDER`.
7. **An order's checks.** The script refuses an `ORDER`, at the plan or at a later call, unless all
   of these hold:
   - it names exactly the live changes, each once: a change outside the batch the yes covered, a
     missing live change, or a repeated one is refused;
   - every change comes after each live change its `depends_on:` names;
   - it holds no more changes than `[land] batch`;
   - no live change has a train patch round running, or done but not yet amended in.

   A plan that fails a check keeps `land-check`'s order. The reason goes in the reading's `marshal`
   field, in the loop's exit JSON and in the call's checked record (R14), and the train goes on.
   Checks: `test_a_plan_that_breaks_a_dependency_is_refused`,
   `test_a_plan_that_adds_or_drops_a_change_is_refused` and
   `test_a_plan_past_the_batch_limit_is_refused` (`tests/test_train.py`).

**Rulings**

8. **When it rules.** Past the plan, the marshal is called in four cases:
   - **(a) Another patch round.** Before the train opens a patch round on a change that already
     had one in this train. This comes only after 581's halts (`_patch_halt()`: the fourth round, a
     failure an earlier round fixed, a finding kept again) find none, and those halts are left as
     they are.
   - **(b) A loop.** On a failure whose pair (the change whose patch round came before it, the
     change it hit) was recorded before in this train, the two changes being different.
   - **(c) A second resolution.** Before the resolver runs on a stack conflict of a change the
     resolver already ran on in this train. A replayed or retried resolution doesn't count.
   - **(d) A red tip.** Before any bisect, on a red tip's attempt, as R24 says.

   A failure gets one call at most, and (d) comes before (b), which comes before (c), which comes
   before (a).
   - `tests/test_patch_round.py::test_a_second_train_round_asks_the_marshal_first` (a);
   - `test_a_repeated_patcher_and_broken_pair_calls_the_marshal` (b, with A's patch breaking B and
     B's breaking A);
   - `test_a_second_resolution_calls_the_marshal` (c) (`tests/test_train.py`).
9. **Who broke whom.** Each failure is recorded once in the train's state, keyed so a rereading
   never records it twice. A failure is a red gate whose fault the bisect, or an accepted `FAULT`
   ruling (R24), puts on a change, a landing round that stops with kept lines, or a stack conflict the resolver must resolve. Each
   row holds its cause (`gate`, `review` or `conflict`), the change it hit, and the train patch
   round amended most recently before it (`after`; none before any). A replayed conflict is never a
   failure. `test_each_failure_records_who_broke_whom` fails on a missing row, a wrong `after` or a
   duplicate.
10. **Acting on a ruling.** A ruling that passes R11 is acted on with no question:
    - `CONTINUE` takes the step the rule names.
    - `PUT BACK <change>` ejects that live change with `cause` `marshal`, its reason the marshal's
      `WHY`. The loop makes that ejection itself, and the rest re-stack and are gated again before
      any close.
    - `STOP` stops the train for the person, its reason the marshal's `WHY`.
    - `ORDER` replaces the live part of the order. The step the rule named is dropped, and the
      changes re-stack and are gated again before any close.

    One test for each, with a fake marshal: `test_a_continue_ruling_takes_the_rules_step`,
    `test_a_put_back_lands_the_rest_without_it`, `test_a_stop_ruling_stops_for_the_person` and
    `test_an_order_ruling_restacks_and_gates_again` (`tests/test_train.py`).
11. **A ruling's checks.** The reply's last `RULING:` line outside a fence is the ruling.
    - It must read as one of `CONTINUE`, `PUT BACK <change>`, `STOP` or `ORDER <change>, …`.
    - `PUT BACK` must name a live change, by number or folder name (`names_change()`), and give a
      `WHY:`.
    - `STOP` must give a `WHY:`.
    - `ORDER` must pass R7.
    - `FAULT <change>` must name a live change and give a `WHY:` and at least one `EVIDENCE:`
      line, and pass R24's checks.
    - At the plan, only `ORDER` and `CONTINUE` are allowed. `FAULT` is allowed only on a `fault`
      call, where only `FAULT` and `CONTINUE` are.

    A ruling that fails any of these is never acted on: the train takes the step the rule names, and
    records why (R14). The reader accepts the shapes agents write: a line in backticks or bold,
    indented, a lowercase keyword, numbers or folder names, a trailing period.
    `test_a_ruling_reads_in_the_shapes_agents_write` fails on any of six shapes that should read,
    and on any of four that shouldn't.
12. **No reply.** When the marshal's session fails or times out, or its reply has no ruling that
    reads, the train goes on as it does today:
    - the loop doesn't stop on that step's failure;
    - the next reading records the call as answered by nobody and takes the rule's step.

    `test_with_no_marshal_reply_the_train_lands_as_today` (the fake `claude` exiting 1) fails if
    the train stops, or lands a different order or set than a train with no marshal.
13. **An unvouched reply stops the train.** A reply file that the ledger doesn't vouch for is never
    acted on: the train stops, naming the file. `test_an_unvouched_ruling_stops_the_train` fails
    if it is read or ignored.
14. **Every call and outcome recorded.** When the script reads a call's reply, it writes a vouched
    `runs/marshal-<k>.checked.md` beside the reply. The record holds the call (why and on what
    failure), the ruling as read, and either `acted` or `fell back: <why>`.
    - Both record names are `run_records.py` constants.
    - The factory README's tree under *What it leaves in the change's folder* names both. The
      existing `test_the_readme_names_every_run_record` fails without them.
    - `test_a_put_back_lands_the_rest_without_it` asserts the checked record.
15. **A put-back goes back to the person.** A change the marshal puts back is recorded like every
    other ejection: an `eject` in its `runs/land-step.md`, whose reason names `/sdlc-factory:build
    <NNN>` and then `/sdlc-factory:land <NNN>`, and a `runs/ejections.jsonl` row with `cause`
    `marshal`.
    - `sdlc.py status` lists it under Needs you.
    - `retro.py`'s `EJECT_CAUSES` counts `marshal`.

    Checks: `test_a_put_back_lands_the_rest_without_it` (the record and Needs you) and
    `tests/test_retro.py::test_a_marshal_put_back_counts_as_its_own_cause`.
16. **Measured as a role.** A closed change whose folder holds `runs/marshal.sessions` and its
    `costs.jsonl` row gets an `Sdlc-Role: marshal …` trailer with its runs, time, tokens and model.
    `test_a_marshal_session_gets_its_own_role_line` (`tests/test_metrics.py`) fails if it is counted
    under another role or not at all.
17. **The landing question says so.** For a batch of two or more changes, both forms of the
    question say that the marshal may change the order (dependencies kept), put back a change that
    can't land on these terms, and stop the train for you. The long form is `land_question()`, the
    short form `land_short()`. A batch of one reads exactly as today.
    `test_the_landing_question_names_the_marshal_for_two_or_more` (`tests/test_land.py`) fails on
    either form, or if a batch of one changes.
18. **A step of the loop.**
    - `marshal` is in `TRAIN_STEPS`.
    - `RUN_STEPS["marshal"]` is `agent {change} --task marshal` and nothing else.
    - `marshal` is in `RUN_EJECTS`.

    `train --cancel` during the marshal's step exits after it, leaving the ruling unread, and the
    rerun reads it and acts on it.
    Checks: the existing `TRAIN_STEPS` and `RUN_STEPS` coverage tests in `tests/test_train.py` and
    `tests/test_land.py`, and `test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun`.
19. **Older train states.** A train state written before this change, with no marshal or failure
    keys, reads as nothing pending: no call is made, and it lands as before.
    `test_a_train_from_before_the_marshal_lands_as_before` fails otherwise.
20. **Autopilot's trains.** In a train `--by autopilot`, the plan, (c) and (d) are called and
    checked by the same rules; an accepted fault there ejects. No ruling there opens a patch round:
    autopilot runs none, so (a) and (b) never arise. `test_autopilots_train_meets_the_marshals_checks` (`tests/test_train.py`) fails if
    an unchecked plan is used, or if a patch round opens.

**Docs**

21. **Docs name it.**
    - The factory README's agents table has a `marshal` row.
    - Its models paragraph says the marshal runs on opus, and why.
    - Its landing paragraph says when the marshal is called and what it may answer.
    - *Mechanism* names `agent --task marshal` and the step `marshal`.
    - The land skill (`SKILL.md` Step 3 and Step 4, and `resume.md`) names the `marshal` step and
      the `cause` `marshal`, which the loop ejects itself.

    `SKILL.md` stays within its 33,000-byte budget. Checks: the `checks.md` section `marshal-docs`,
    and the existing `FACTORY_BUDGETS` test in `tests/test_skills.py`.

**Nits taken in**

22. **Nit 2026-12-26-27.** `_round_diffs()`'s docstring in `train.py` says the put-back carries each
    done round's own diff by 581's D1, in place of R15's diff "from the first train round's
    `BASE-TREE` to the stacked tip", and why: so a change below it, or a move of the base, isn't
    carried. It no longer cites R15 for the own-diff rule. Check: the `checks.md` section
    `round-diffs-cite-d1`.
23. **Nit 2026-12-26-33.** `tests/test_patch_round.py::test_a_patch_gate_may_run_round_remote`
    pins two things: a patch round's gate on `round_check` runs the base branch's `round_remote`
    first, as a build round's gate does (571); and a patch gate on `check` never runs
    `round_remote`. It fails if either changes.

**The fault on a red tip**

24. **The marshal may name the fault on a red tip.** When the tip's gate is red and two or more
    changes are live, before any bisect, the marshal is called (`why: fault`) on the red attempt.
    It may answer `FAULT <change>` with a `WHY:` and one or more `EVIDENCE:` lines, each a line
    quoted from the red attempt's output, or `CONTINUE`. The script accepts a `FAULT` only when
    every `EVIDENCE:` line appears word for word in the red attempt's output, and each one either:
    - appears word for word in a red attempt of a vouched gate record in that change's own folder,
      from this train or an earlier one; or
    - names a path that change edits and no other live change edits.

    An accepted fault takes the step a bisected fault would (a train patch round where one may
    open, else the eject) and is recorded as R9's failure, with no bisect gate. Anything else
    bisects as today: `CONTINUE`, a ruling that fails a check, or no reply. So does a red after the
    fault's round that still holds any line already given as evidence for that fault: such a red
    gets no second `FAULT` call. The tip is gated again before any close, as now.
    - `test_a_quoted_fault_skips_the_bisect`
    - `test_a_fault_quoting_a_line_not_in_the_red_still_bisects`
    - `test_a_fault_on_a_path_another_live_change_edits_still_bisects`
    - `test_the_same_evidence_red_after_the_round_bisects` (`tests/test_train.py`)

## Design

**Facts checked in the code.**
- 581 has landed: `patch_round.py` has `train_rounds()`, `open_train_round()` and
  `stop_train_round()`, and `train.py` has `_round_step()`, `_patch_halt()` and `TRAIN_PATCHERS`.
- A train's order comes from `parking.ready()`: by id, each change after what it `depends_on:`.
  This is `land-check`'s order too.
- The step list the intent calls `STEPS` is the build loop's, in `factory.py`. The train's steps
  are `TRAIN_STEPS` and `RUN_STEPS` in `train.py`, and that is where `marshal` goes. `STEPS` is
  untouched.
- `factory.py agent` is the one place the factory runs `claude`. Measuring tells each role apart by
  `runs/<role>.sessions` in a change's folder (`run_records.session_roles()`), so any new role is
  measured once its sessions are filed in a change folder.

**The role.**
- New files:
  - `plugins/factory/agents/marshal.md`: Read, Grep and Glob only, model `opus`. It holds the goal
    in R2, the answers, the reply's shape and what each answer makes the train do.
  - `plugins/factory/prompts/marshal.md`: the parts `plan`, `ruling` and `records`, declared in
    `PROMPT_PARTS`.
- In `factory.py`, `marshal` joins:
  - `ROLES`, so `[models]` and `[effort]` accept the key;
  - `FIXED_MODELS` (`opus`);
  - `TASKS`, `TASK_ROLE`, `TASK_PURPOSE` (`land`) and `TASK_PROMPTS`.
- Its effort is the default `medium`, which `[effort] marshal` can change.
- It holds an agent slot at the landing's level. It records no landing step of its own, so the
  board shows the change at the step it was at.

The reply's shape:

```
RULING: PUT BACK 102-b
WHY: 102's patch broke 101's test twice, and 101's patch broke 102 in between
```

**The train's state.** `train --begin` adds three things to the state it writes:
- each change's `depends_on:`, as `parking.ready()` read it;
- `marshal`: the plan's status (`due` for two or more live changes, else none), and the list of
  calls, each with its why, its change, the failure it is for, the reply's path, the ruling as read
  and the outcome;
- `failures`: the rows of R9.

The reading also keeps `last_patch`, the train round amended most recently. It is set where
`_round_step()` first sees a done round amended (`mine["patched"] = k`). A state missing these keys
reads as having none of them (R19).

**The reading (`_train_reading()`).**
- **The plan.** After step 0 (proposed changes waiting) and before step 0b (train rounds): if the
  plan is `due` and two or more changes are live, a call is added and the reading names `marshal`
  for the first live change. At the next reading, the reply is read, checked and recorded, and the
  plan is settled either way.
- **Failures.** Each one is recorded as the reading meets it:
  - in step 3, where the gate names an eject;
  - in step 4, where a landing round stops with kept lines;
  - in step 2, where a rebase stops on a conflict that isn't replayed or retried.

  Its key is the gate file and attempt, or the change and landing round, so a rereading adds
  nothing.
- **Calls.** At each place a call can arise, the trigger in R8 is evaluated after the rule's own
  checks:
  - `patching()` after `_patch_halt()`;
  - the gate's eject;
  - the landing round's stop;
  - the conflict's `resolve`.

  When a call is due and no call for that failure or round exists yet, the reading adds one and
  names `marshal` with `why` (`plan`, `round`, `loop` or `resolution`). Otherwise it goes on to
  the ruling's outcome or the rule's step.
- **Reading a reply.** A call named once and still unanswered is read at the next reading:
  - No reply file means no reply: fall back (R12).
  - A file the ledger doesn't vouch for stops the train (R13).
  - A vouched reply is parsed by `run_records.read_ruling()` (R11), checked by
    `train.marshal_check()` (R7, R11), recorded in `runs/marshal-<k>.checked.md`, and acted on (R10)
    or fallen back from.
  - The outcome is settled in the state, so the same call is never asked or acted on twice.
- **A settled `STOP`** keeps the reading naming `stop` until the person runs `train --stop`, as
  any stop does.
- **A `PUT BACK`** sets the change's `fault` and `fault_cause` to `marshal`. The existing
  `train --eject` then does the put-back: `_put_back()`, which stops a running round and carries
  done rounds' code. The resolution isn't kept, as for any cause but `gate`.
- **(d) A red tip** (R24). In `_named_gate()`, when the tip's newest attempt is red, two or more
  changes are live, and no call exists yet for that attempt, a call `why: fault` is added before
  any bisect step is named. The marshal's prompt gets the red attempt's output tail, and each live
  change's earlier red gate records with their output tails. `train.marshal_check()` checks each
  `EVIDENCE:` line against the red tail and those records (vouched only, `vouched()`), and against
  each live change's diff paths from its merge base. An accepted fault sets the change's `fault`
  and `fault_cause` to `gate`, so `patching()` and the eject act as on a bisected fault; the
  call's checked record says `bisect skipped`.

**The loop.**
- `RUN_STEPS["marshal"]` runs the agent in the change's worktree.
- In `_run_steps()`, a failed result for the step `marshal` is printed and the loop reads again,
  instead of stopping. A failure on git's lock is still retried first. The next reading falls back,
  so the "same step twice" guard is never met.
- `RUN_EJECTS` gains `marshal`, so the loop ejects a marshal's put-back itself, as it does a gate's
  fault in autopilot's train.
- The exit JSON gains `marshal`: each call this loop read, with its why, change, ruling and
  outcome.

**The agent task.** `_land_task()` gains the `marshal` branch:
- It reads the train's state (as `train-resolve` does) and refuses unless a call names this change
  and has no reply.
- It builds the prompt (R4). Each change's lines come from `git diff --numstat` from its merge base,
  outside the change folders. Its sensitive paths are matched against the base branch's `[review]
  sensitive`, as `patch_review_due()` matches them. The instructions come from
  `open_instructions()`.
- It files the reply at `runs/marshal-<k>.md`. Both marshal record globs join `RECORD_GLOBS`, and
  the reply is vouched before it is written.
- `runs/` is left out of `_worktree_print()`, so a ruling filed in a change's folder never looks
  like the person fixing a refusal.

**The question.** `landing.py` gains a `MARSHAL_SAID` clause (long form) and a short-form sentence,
added only when the batch holds two or more changes (R17). Changing the question's text makes
`shown_changes()` report it as changed at the next showing, which is right: what the yes approves
has changed.

**Retro.** `scripts/retro.py`'s `EJECT_CAUSES` gains `marshal`. `run_records` already reads any
cause from `ejections.jsonl`.

**The nits.**
- 581 has closed, so its spec can't be amended. What's left of 2026-12-26-27 is the code's own
  account (R22).
- 2026-12-26-33 pins today's behaviour (R23). A patch round's tree is uncommitted, like a build
  round's, and `round_remote` already gates build rounds on such trees, so trying it first on a
  patch round is consistent.

**Edge cases.**
- A ruling that names a proposed or landed change fails R11.
- An `ORDER` equal to the current order acts as `CONTINUE`.
- A `PUT BACK` that `_put_back()` refuses (a round's diff won't apply) is a refused step. The loop
  stops naming it, as for any refused `--eject` today.
- `train --stop` while a call is pending removes the state. The filed reply and its checked record
  stay in the folders.
- A rerun after a crash mid-session reads the call as unanswered and falls back.

### Boundaries

- **Always:** every ruling is checked before it is acted on. Every call and its outcome are
  recorded and vouched. The script takes every step. The tip is gated again after any `ORDER` or
  `PUT BACK`, before any close.
- **Asks first:** nothing new. A `STOP` hands the call to the person, as any stop does.
- **Never:**
  - The marshal adds a change. Adding ready changes mid-train is 2026-12-26-8's.
  - It approves a signal, skips a gate, opens a patch round under autopilot, overrides 581's
    per-change halts, edits, commits, or runs a command.

## Contracts touched

- **Agents that judge have no Write, and no agent commits** (AGENTS.md, *The factory*;
  `test_agents_have_their_tools_and_nothing_more`). The marshal has Read, Grep and Glob only. The
  script files its reply, and the existing train commands take its steps.
- **`factory.py agent` is the one place it runs `claude`.** The marshal runs only through `agent`,
  as a step of `train --run`. `train --begin` starts no session (see the questions).
- **A record is a verdict only while the records ledger vouches for it** (`vouched()`). Replies and
  checked records are vouched before they are written. An unvouched reply stops the train (R13),
  as an unvouched gate record does today.
- **`train.py` and `landing.py` are `[review] sensitive`.** This change edits both, so it is
  reviewed at full depth. The marshal's code stays in `train.py` (only the train's reading calls
  it) rather than a new module that `sensitive` doesn't list.
- **`train --cancel` stops the loop between steps.** `marshal` is one step, read and acted on at
  the next reading (R18).
- **Autopilot's landings follow the same checks** (R20).
  - Autopilot never runs a patch round: no ruling opens one, and `TRAIN_PATCHERS` is unchanged.
  - It never reasks an agent, and the marshal is never reasked: an unread reply is a fallback.
  - A put-back reaches autopilot as an ejection, which `train_ran()` already holds.
- **A skill's WAIT step: what it approves.** This is the policy doc's Tier 2 trigger, and the one
  contract the design moves. The landing question says "in this order"; with the marshal, a yes to
  a batch of two or more also covers the marshal reordering it (dependencies kept), putting back a
  change, or stopping. R17 makes the question say so. It narrows what lands, never widens it, but
  it is a change to the words a person approves, and it is theirs to accept.
- **The lifecycle tables.** A marshal's put-back is a `live → ejected` move by `train --eject`,
  already in `MEMBER_LIFECYCLE`. `TRAIN_LIFECYCLE` is unchanged.
- **Metrics' trailer contract: extend, never redefine.** `Sdlc-Role: marshal` is a new value on an
  existing line. `marshal` is a new ejection cause, counted beside the old ones.
- **The scripts run on Windows.** New records are written with `newline="\n"`, and paths are
  compared as `as_posix()`.
- **Prompts are the plugin's own** (`PROMPT_PARTS`, `_prompt_file()`). The new prompt file is held
  to its parts.
- **The plugin knows nothing about a host's test runner.** R24's check compares lines and paths
  only, never test ids, which are a host's own (this repo's `tests/failed_gate.py`).
- **A bisect's pass settles only which change is at fault, and never lands one.** An accepted
  `FAULT` settles the same on quoted, checked evidence. The tip is still gated by `check` (or
  `land_remote`) before any close, so a wrong fault costs at most one patch round and lands
  nothing.
- **The land skill's byte budget** (`FACTORY_BUDGETS`). Its Step 3 and Step 4 gain only short
  mentions, and `resume.md` takes the rest.
- **Design rule: a prescription says why.** The marshal's prompt is a prescription. The intent's
  *Adds or removes* says why no fact or tool would do: the calls it takes over are judgements over
  several changes' records, which today fall to a loop limit or a stop.
- **The review doc's failure classes** this design is built against:
  - "a reader of what an agent writes, built for one shape" (R11's shapes);
  - "a state an off-path end leaves that no step clears" (a put-back's Needs you, a pending call
    removed by `--stop`);
  - "a new rule blind to a kind already there" (R9 covers gate, review and conflict, a replayed
    conflict, autopilot's train, a proposed change and a pre-596 state).

## Alternatives rejected

- **Reusing the approver** (`land-checks` does). The approver recommends only, while the marshal's
  rulings are acted on with no question. The approver runs on sonnet by a measured trial, while
  this rarer call wants opus, and models are set per role. A role of its own also gets its own
  `Sdlc-Role` line.
- **Letting the marshal take the steps.** This is the coordinator shape, where it owns the landing
  and its session's context. A landing would stop being recorded, resumable and testable step by
  step, and a judge would need tools to act. The judge-only shape keeps every step the script's.
- **Resuming its session between calls.** The notes allow it as a speed-up. It isn't built: a
  resumed session carries reasoning the records don't show, the plan wants proof that the records
  are enough, and it adds a second path to test. It can come later if the fresh session proves slow
  (see the questions).
- **Planning inside `train --begin`.** Begin would start a paid session before the loop, outside
  `RUN_STEPS` and the run lock, and a cancel couldn't reach it. As the loop's first step, the plan
  runs before anything is stacked, under the same lock and cancel as every step.
- **Stopping the train on any ruling that fails a check.** A broken or confused marshal would then
  stop more trains than today, the opposite of O3. Falling back to today's rule keeps the worst
  case where it is now. A forged reply still stops the train, as a forged gate record does.
- **Counting "any change failing three times" as a loop.** It overlaps 581's per-change cap and
  misses the case this change is for: two changes breaking each other. Only the cross-change
  (patcher, hit) pair counts.
- **Calling the marshal before 581's per-change halts, so it could put a change back instead of
  stopping.** The intent keeps the per-change limits as they are. A follow-up can weigh it once the
  marshal's rulings have been measured.
- **The subtraction: raising or removing the per-change limits.** That does nothing about loops
  across changes, and lets a single change's loop run longer.
- **A module of its own (`marshal.py`).** Only the train's reading calls this code, which the
  module rule puts in `train.py`. A new module would also need its own `[review] sensitive` entry.
- **The script attributing a red by failing test ids, with no marshal.** It is mechanical, but it
  needs the host's test ids, and the plugin reads no test runner: it would take a new host
  contract, a failed-ids line every host's check prints.
- **A board column or label for the marshal.** It isn't needed to land, and it would touch core's
  board. The change shows the step it was at, and the loop's output names the call.

## Verification

- `./check.sh`: ruff reports no errors, the formatter check passes, pytest ends `N passed` with no
  failures, and `claude plugin validate --strict` passes. Exit 0.
- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_train.py tests/test_patch_round.py tests/test_land.py`:
  all pass, the new marshal tests among them (`-k marshal` lists at least the tests R3–R20 name).
- `uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_factory_docs.py tests/test_retro.py tests/test_metrics.py tests/test_prompts.py`:
  all pass. `test_agents_have_their_tools_and_nothing_more` and
  `test_the_readme_names_every_run_record` hold the new role and records.
- `uv run --quiet --script scripts/sdlc.py accept 596`: the sections `marshal-goal`,
  `marshal-docs` and `round-diffs-cite-d1` each pass.
- The person's alone, since each is a paid run: land a real batch of two or more ready changes with
  `/sdlc-factory:land`, so the marshal runs on opus.
  - Healthy: the loop's exit JSON lists each `marshal` call, with its ruling and `acted` or
    `fell back: <why>`.
  - A put-back change shows under Needs you, naming `/sdlc-factory:build <NNN>`.
  - The landed changes' `Close` commits carry an `Sdlc-Role: marshal` line.
  - Any remote gate run against the real mirror during that landing is the person's too, as the
    process doc's *Checks only a person runs* says.

