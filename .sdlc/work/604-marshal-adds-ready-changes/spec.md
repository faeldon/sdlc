---
id: 604
slug: marshal-adds-ready-changes
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 604 — The marshal adds ready changes with no signal to a train under way · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Taken as given, each checked in the code: 596 has landed here (`train.py` has `marshal_check()`,
`_settle_call()`, `_act()`, `read_ruling()` in `scripts/run_records.py`, and the `marshal` step).
The marshal is called only while two or more changes are live (`_marshal_due()`). `land-check`'s
"clear" means no change has an exclusion or a signal (`cmd_land_check()`, `land_signals()`), and
`land_signals()` already adds an `auto_off` signal when `[land] auto` is off on the base branch.
`land --by auto` checks the signals again, with the host's probe, before it commits
(`_land_readiness()`). Open instruction lines are only words, and the script never acts on them
(`open_instructions()`, `instructions_naming()`).

Nits taken in: 2026-12-27-2

R1. **A reply may add.** `read_ruling()` reads every `ADD:` line outside a fence into a new
`adds` list, in order and without repeats, next to the ruling. It accepts the same shapes the
ruling line does: in backticks or bold, indented, after a list dash, the keyword in lowercase, a
trailing period, and several changes on one line split by commas or spaces. An `ADD:` line naming
something that isn't a change number or folder name goes into `adds` as unreadable, with its text,
and the ruling is still read. A reply with no readable `RULING:` line is still no reply, and none
of its `ADD:` lines is taken. Test: `test_read_ruling_reads_add_lines_in_every_shape`
(`tests/test_train.py`). It fails if a backticked, dashed or comma-split `ADD:` line is lost, or if
an unreadable one voids the ruling.

R2. **Who may join.** An addition is checked only if every one of these holds, and is otherwise
refused with the first that fails:
- `parking.ready()` lists it now;
- it was not in `ready()`'s list when `train --begin` ran (a new `ready_at_begin` list of names,
  written by begin);
- the train has no entry for it in any member state (live, proposed, landed or ejected);
- its branch tip is not a landing commit (`_landing_commit()` is None) and its intent says
  `stage: test`;
- no open instruction line names it (`instructions_naming()`).

Test: `test_an_addition_outside_the_newly_ready_is_refused`. It drives each case through a fake
marshal: one the person's batch left out at begin, one ejected earlier in the same train, one
`shipped` with a landing commit, one named by an open instruction, and one not ready. Each is
refused with its own reason, and the train lands its batch unchanged.

R3. **Only a clear change joins.** A change that passes R2 is read for signals by the same
per-change reading `cmd_land_check()` builds each batch entry from. That reading is moved into one
function in `landing.py`, which both callers use. The probe is left to the change's commit (R10).
An exclusion, or any signal, means the change doesn't join and is recorded as proposed for the next
landing, with its signals as the reason. Test:
`test_an_addition_with_a_signal_is_proposed_for_the_next_landing`, whose candidate touches a path
on the base branch's `[review] sensitive`. It fails if that change joins, or if it isn't listed
under `next` with the sensitive-path signal.

R4. **With `land.auto` off, nothing joins.** This falls out of R3 through the `auto_off` signal,
and is pinned on its own because it is a constraint: every `ADD:` is recorded as proposed for the
next landing, and the train's order never grows. Test: `test_with_land_auto_off_nothing_joins`.

R5. **Dependencies.** Each change the candidate's `depends_on:` names must be in this train and
not ejected (live, proposed or landed), or have a `Close` commit on the base branch
(`factory.closes()`). It is matched by `names_change()`. Otherwise the addition is refused,
naming the dependency. Test: `test_an_addition_whose_dependency_is_still_open_is_refused`.

R6. **The batch limit holds across additions.** The train's live, proposed and landed changes,
plus the changes this call has already added, may never exceed `[land] batch`. An addition past
that is refused with `past [land] batch = N`. Test: `test_an_addition_past_the_batch_limit_is_refused`,
using `batch = 2`, a train of two, and one candidate.

R7. **Trains that take no addition.** No addition is taken in a train begun `--by autopilot`
(refused: `autopilot's train takes no addition`), or in a state written before this change, which
has no `ready_at_begin` (refused: `a train begun before 604 takes no addition`). Tests:
`test_autopilots_train_takes_no_addition`, and an extension of
`test_a_train_from_before_the_marshal_lands_as_before`.

R8. **When additions are settled.** `_settle_call()` reads a reply's additions after its ruling
has been acted on or fallen back from. It reads them only from a reply the records ledger vouches
for and whose ruling reads. It never reads them when the call ends in a stop (a `STOP` ruling or an
unvouched reply). Additions are checked in the reply's order, each against the state the earlier
ones left. This works the same at every kind of call: `plan`, `round`, `loop`, `resolution` and
`fault`. Tests: `test_a_stop_takes_no_addition`, and
`test_an_addition_rides_on_a_fault_call`, where a red tip's `FAULT` and an `ADD:` are both acted on.

R9. **Joining adds on top and moves nothing below.** A change that joins is added to the end of
the train's `order`. Its entry is the one `train --begin` writes, built by one shared function
(`worktree`, `rounds_before`, `checks_sha` and `checks`, `findings: []`, `depends_on`,
`relanded: false`). It also gets `by: auto` and a `joined` record naming the call (change and
number). The next readings then:
- commit it with `land <NNN> --by auto`, the reading naming `by: auto` for that step whatever the
  train's own `by` is;
- stack it on the current tip;
- gate the new tip.

No change below it is stacked again, and the old tip's gate stays as that prefix's verdict. Test:
`test_the_marshal_adds_a_change_that_became_ready`. A `--by person` train of two begins, then a
third change becomes ready, and the plan's reply says `ADD: 003`. The test checks:
- the next reading names `commit` for 003 with `by: auto`;
- 001 and 002 never stack again;
- the tip is gated again with 003 on it;
- all three land in order;
- 001's and 002's commits say `by=person`.

R10. **A joined change refused at its commit leaves the train.** This covers a signal that
appeared after the check, or the host's probe refusing. Its `land --by auto` readiness check
refuses before any commit is made. Instead of an `eject` stop, the reading takes the change out of
`order` and `changes` (nothing of it was committed or moved), records it as proposed for the next
landing with the refusal as the reason, and the train goes on. A joined change refused after its
commit is ejected as any member is. Test: `test_a_joined_change_refused_at_its_commit_leaves_the_train`,
where a sensitive path is added to the candidate between its join and its commit.

R11. **Its commit says it joined, and never `by=person`.** A joined change's commit carries
`Sdlc-Landed: by=auto joined=mid-train`. `joined=` comes right after `by=` and before any
`impact=`, `proposed=` or `unreviewed=`, and `gate=` stays last. `_relanded_by_person()` never
rewrites a joined change's line. Tests: R9's test reads 003's commit message, and
`test_land_message_says_a_change_joined_mid_train` (`tests/test_land.py`) checks the field's
place in the line.

R12. **Records and the report.** The call's checked record (`runs/marshal-<k>.checked.md`) gains
one line per addition, `ADD: <change>: <outcome>`. The outcome is `joined`, `proposed for the next
landing: <signals>` or `refused: <why>`. The reading's `marshal` entry carries `adds`, a list of
change and outcome. The loop prints one line per addition. `train --run`'s exit JSON carries
`joined` (names, in order) and `next` (each change and why). The state keeps `next`, one entry per
change, the newest reason winning. Tests: R9's and R3's tests read the checked record, the
reading's `adds` and the exit JSON's `joined` and `next`.

R13. **`status` says so.** `run_records.train_members()` gives a joined member `joined: true`. A
new `run_records.train_next()` reads the state's `next` the same way: None for a text
`read_train()` wouldn't accept, and an entry that doesn't read is passed over, never raised on.
`sdlc.py`'s `_train_lines()` puts `(joined mid-train)` after a joined change's line, then adds one
line, `proposed for the next landing: <change> (<why>)`, per entry. Tests:
`test_status_names_a_joined_change_and_the_next_landing` (`tests/test_status.py`), and a garbled
`next` case in `test_train_members_never_raises_on_a_garbled_entry`'s file
(`tests/test_train_lifecycle.py`).

R14. **The lifecycle table says the new moves.** `MEMBER_LIFECYCLE` gains `(None, "live",
"train")` for a change that joins, and `("live", None, "train")` for one that leaves at its commit
(R10). `test_each_command_makes_a_changes_declared_moves_and_no_other` passes with both moves
driven, and fails if the reading makes either while the table lacks it.

R15. **The marshal's prompt shows who may join.** The `records` part of
`plugins/factory/prompts/marshal.md` gains `${candidates}`. It lists each change that would pass
R2 (ready now, not ready at begin, not in the train, no landing commit, named by no instruction)
on a line like a live change's: title, paths, overlaps with the live changes, dependencies and
sensitive paths. Where R7 applies or there are none, it says `none` and why. The `plan` and
`ruling` parts say that `ADD: <change>` lines may come after the ruling, and that the script adds
only a change `land-check` reads as clear and proposes the rest for the next landing. Tests: the
snapshots `tests/prompts/marshal-plan.txt` and `marshal-fault.txt`, re-recorded
(`tests/test_prompts.py`), and `test_the_marshal_prompt_lists_the_changes_that_may_join`.

R16. **The landing question says the yes covers it.** Where the base branch's `[land] auto` is on,
`MARSHAL_SAID` and `MARSHAL_SHORT` (two or more changes, as today) add that the marshal may add a
change that became ready since, only one with no signal, which lands `by=auto`. With `[land] auto`
off, the words stay as they are. `land_question()` and `land_short()` take that as a parameter
from `cmd_land_check()`'s config. Test: an extension of
`test_the_landing_question_names_the_marshal_for_two_or_more` (`tests/test_land.py`) covering
both cases.

R17. **The docs say what changed.** All of these say it:
- the marshal agent (`plugins/factory/agents/marshal.md`): its limits now allow a clear, newly
  ready change, and its answer section shows `ADD:`;
- the factory README: the train paragraph, the `runs/marshal-<k>.checked.md` listing, and *What
  sdlc reads and writes of the factory's* (the train state's `joined` and `next`);
- `plugins/factory/skills/land/resume.md`'s *The marshal* paragraph: report each addition from the
  exit JSON's `joined` and `next`;
- `docs/REFERENCE.md`'s `Sdlc-Landed` paragraph and `scripts/metrics.py`'s docstring:
  `joined=mid-train`, an extension, with `by=` still taking only its three values.

The land skill's `SKILL.md` is not edited (it is 8 bytes under its budget). Check: the
`checks.md` section `## The docs name joining mid-train`, one `sh` block that greps each file for
its new words. It is an acceptance check, since only a deliberate revert could break it.

R18. **Nit 2026-12-27-2 is retired; its fault is already gone.** `_fault_refusal()` compares each
stripped `EVIDENCE:` line against the red output's stripped whole lines, a set and not a substring
test, and refuses any line shorter than `EVIDENCE_MIN` (12). That was 596's D3, made after the
review round that raised the nit. This change makes no edit there. Check:
`test_fault_evidence_is_a_whole_line_of_its_length` (`tests/test_train.py`), which fails if a
line is matched as part of a longer one or a line as short as `FAIL` is accepted.

R19. `./check.sh` passes.

## Design

**The grammar.** No new `RULING:` kind. An addition is an `ADD:` line next to whatever the call
takes, so a `round` call can answer `CONTINUE` and still add, and the call's own answer keeps its
meaning. `run_records.py` gets `RULING_ADD_RE`, and `read_ruling()` returns `adds`, each a
change name or `{"unread": text}`. The marshal agent's answer section shows the line.

**Candidates and the check.** Both are in `train.py`:
- `_candidates(main, state, trees)` gives the changes that pass R2, for the prompt.
- `addition_refusal(main, cfg, state, ident, adding)` runs the order R2, R7, R5, R6, then the
  signals (R3). It returns None, `("refused", why)` or `("next", signals)`.

The signal reading comes from a function moved out of `cmd_land_check()`'s loop body, in
`landing.py` (say `change_entry(root, r, cfg, probe)`). It returns the batch entry with its
`signals`, `signal_kinds` and `excluded`, and `cmd_land_check()` calls it per change, so "clear" is
decided in one place. The train calls it with `probe=False`. `land --by auto` already runs the
probe before the commit, and a refusal there is R10's leaving. So the train's reading runs no new
host command, and the full `land-check` reading, probe included, still happens before anything of
the change is committed.

**Settling.** `_settle_call()` acts on the ruling as today, then, under R8's conditions, calls a
new `_take_adds(main, cfg, state, trees, call, adds)`. For each one it either:
- adds the change through `_join()`: the shared member entry, `by: auto` and
  `joined: {"call": k, "on": change}`, added to `order` and `changes`; or
- records the outcome in `state["next"]` (by change, newest reason wins).

It returns the outcomes for the checked record and the reading's `adds`. `_write_checked()` writes
`ADD:` lines after `EVIDENCE:` and before `OUTCOME:`. The member entry is factored out of
`_train_begin()` as `_member_entry(r, before, approved)`, so a joined change and a begun one can't
drift apart. `_train_begin()` also writes `ready_at_begin`, the names of every change `ready()`
listed, including the ones the person left out.

**The readings after.** Step 1 of `_train_reading()` reads `mine.get("by") or state["by"]` for
`_land_readiness()` and names `commit` with that `by`. `_run_plan()` already fills `{by}` from the
reading, so the loop runs `land <NNN> --by auto`. A readiness refusal on a member with `joined`,
and with no landing commit, goes to `_unjoin()` (R10) and not to `ejecting()`. `_unjoin()` removes
it from `order` and `changes`, adds it to `next`, and the reading carries on with the next live
change in the same pass. Step 2 stacks the change on the tip as `train_onto()` already gives it,
and step 3's `_named_gate()` sees `m` grow by one with no verdict at the new tip, so it names `gate`
there. Patch rounds, landing reviews, ejection, `--stop`'s put-back and `land="pr"` proposals treat
a joined member like any other: `_put_back()` returns it to `pre`, which step 1 sets once it is
committed.

**The commit.** `land_message()` takes `joined: bool`, true when the train entry has `joined`, and
writes `joined=mid-train` after `by=`. `_relanded_by_person()` returns None for a joined member,
which R2's no-landing-commit rule already ensures. This is a second guard on the promise.

**Status.** `run_records.train_members()` adds `joined`. `run_records.train_next()` reads `next`,
both through `_train_table()`. `sdlc.py`'s `train_of()` carries `next`, and `_train_lines()` prints
R13's words. The board is not changed.

**The question.** `land_question()` and `land_short()` take `joins: bool`, which `cmd_land_check()`
passes as `cfg["land"]["auto"]`, and add one clause to the marshal's words.

**Edge cases.** A reply adding the same change twice adds it once (R1). Two additions where the
limit leaves room for one: the first in reply order joins (R6). An addition on a train whose tip is
red: it goes on top and waits above the bisect, and the tip is gated with it once the red is
settled. An addition at a `resolution` call while a lower change is mid-rebase: it stacks after
that change finishes. A candidate whose worktree is gone by the next reading: step 1's existing
`worktree is gone` stop applies.

## Contracts touched

- **The landing's yes approves a specific batch on terms the person saw** (the plugin's main
  promise; a WAIT's meaning is always Tier 2 in `.sdlc/SDLC.md`). **This change moves that line,
  as the person asked:** a person's yes now also covers adding a change that became ready since,
  with no signal, under `[land] auto`. It stays inside the promise only by saying so in the
  question the yes answers (R16). With `land.auto` off nothing is added (R4), a change the person
  saw and left out at begin is never added (R2), and an added change is recorded as `by=auto`,
  never as the person's (R11).
- **The landing approves itself only when no change carries a risk signal (`Sdlc-Landed:
  by=auto`).** A joined change is read clear twice: by `land-check`'s own per-change reading when
  it joins (R3), and by `land --by auto`'s readiness check, probe included, before its commit
  (R10). A refusal at either keeps it out.
- **`train.py` and `landing.py` are `[review] sensitive`.** Both are edited, so the change gets
  the deep review. The *Ways this repo's code fails* entries it comes near: a reader of an agent's
  reply built for one shape (R1 reads every shape `read_ruling()` reads); a new rule blind to a
  kind already there (R8 covers all five call kinds, and R7 covers autopilot's trains and
  pre-604 states); and a state an off-path end leaves that no step clears (R10 clears the joined
  entry on its way out, and `next` dies with the train's state file).
- **One train and one loop at a time; every step is the script's, recorded and resumable.** An
  addition starts no train and no loop. It is written into the state in the same `write_train()`
  as the call's settlement, so a rerun after a cancel sees it (as
  `test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun` shows for a ruling).
- **Agents that judge have no Write; the script takes every step.** The marshal still only writes
  its reply. It names changes, and `train.py` checks and acts.
- **Lifecycle tables declare every move** (`run_records.py`). R14 adds the two moves to
  `MEMBER_LIFECYCLE`, and its test pins them.
- **What `sdlc` reads of the factory's is listed in the factory README.** The train state's
  `joined` and `next` are added there, read only through `run_records.py` (R13, R17).
- **The metrics trailers are a contract: extend, never redefine.** `joined=` is a new field on
  `Sdlc-Landed`. `by=` keeps exactly `person`, `auto` and `autopilot`, and a joined landing is
  counted as `auto=1` like any self-passed one.
- **Autopilot never widens its run.** Its trains take no addition (R7).
- **The land skill's budget** (`test_the_factory_build_and_land_skills_stay_under_their_budgets`):
  `SKILL.md` is untouched. The report wording goes in `resume.md`, a side file.

## Alternatives rejected

- **A new `join` call whenever a change becomes ready.** It would let a train with no failures take
  a newcomer, which this design can't: the marshal is called only for the plan and on failures.
  But it is a paid session for each newcomer, and the intent keeps this a second step "because…
  the first step shows whether the marshal's calls are good". Left to the person (see the
  questions).
- **The script adding every clear newcomer itself, with no marshal.** The signals are the script's
  to read, but whether a troubled train should grow (a loop, a red tip, overlaps with what is
  live) is a judgment, and the person asked for the marshal to make it.
- **`ADD` as a new `RULING:` kind.** A call takes one ruling, so an addition would replace the
  call's own answer (`CONTINUE` before a patch round, `FAULT` on a red tip). As a separate line it
  sits next to any answer.
- **A `NEXT:` line for the marshal to propose a change for the next landing.** A change that is
  ready is already in the next `land-check`, so the line would add grammar and do nothing. A
  proposal is what the script records when an `ADD:` it checks has a signal.
- **Admitting changes that were ready at `train --begin`.** The person saw them and left them out
  (by `leave one out`, the limit or by naming the batch). Adding them would undo the person's
  choice.
- **Reading instruction lines for "held" words.** The script never acts on an instruction's words.
  Any open line naming the change keeps it out, which errs toward the person.
- **Running the host's probe in the train's reading.** It would add a host command to a step that
  runs none today. `land --by auto` already runs it before the commit, and R10 handles its refusal.
- **Inserting a newcomer by dependency or overlap order mid-stack.** That restacks and regates
  everything above it, throws away verdicts and risks a conflict under changes already reviewed.
  Adding it on top moves nothing below, and an `ORDER` at a later call can still reorder it.
- **The subtraction: dropping the fixed batch, so the train re-reads `land-check` at every
  reading.** The batch is fixed so the yes means what it showed. Removing that removes the promise
  rather than widening it within its terms.
- **Recording a proposal in the candidate's `runs/land-step.md`.** `needs_of()` and the board would
  read it as a stop under Needs you, though nothing about the change is stopped.
- **Counting ejected changes toward the batch limit.** The limit bounds what one train lands. An
  ejected change lands nothing in it. (The person may choose the stricter count; see the
  questions.)

## Verification

- `./check.sh`: ruff, the format check, pytest (all of it, including `tests/test_train.py`'s
  scratch-repo trains) and `claude plugin validate --strict`, all green, with no collection error.
- `uv run --group dev pytest tests/test_train.py -q -n auto --dist worksteal -k "addition or
  joined or join or read_ruling or fault_evidence"`: the R1–R10 and R18 tests pass.
- `uv run --group dev pytest tests/test_land.py tests/test_status.py tests/test_train_lifecycle.py
  tests/test_prompts.py -q`: R11, R13, R14, R15 and R16 pass. A prompt snapshot changed by R15 is
  re-recorded once with `SDLC_RECORD_PROMPTS=1` and reviewed in the diff.
- `factory.py accept 604` runs `checks.md`'s `## The docs name joining mid-train` and exits 0.
- The person's: a remote gate run (`./check.sh --remote` with `gate.mirror` set) spends runner
  minutes. Seeing one live train on this repo take in a change that became ready while it ran, and
  reading its `Close` and `Sdlc-Landed: by=auto joined=mid-train` lines, is the person's to watch,
  not a requirement's check.

Questions resolved:

- **With `land.auto` off, does the marshal still propose additions for the next landing?** Yes,
  only as proposals. An `ADD:` with `land.auto` off meets `land_signals()`'s `auto_off` signal and
  is recorded as `proposed for the next landing` (R3, R4). This matches the intent's recommendation.
- **Does an added change wait for the current tip's gate, or join at the next restack?** It joins
  at the reading that settles the call and goes on top. Its commit and stack are the next readings'
  steps, and nothing below it restacks (R9). No gate is ever in flight then: the loop takes one
  step at a time, and a marshal call is a step of its own. The old tip's gate stays as its prefix's
  verdict, and the new tip is gated. So the recommendation's aim, never throwing away a gate, holds.
  Waiting for an unrelated restack would mean a smooth train never takes it.
- **Which changes may the marshal consider?** Those `ready` lists now, less any it listed at begin,
  any the train holds, any with a landing commit, and any an open instruction line names (R2). This
  differs from the recommendation in one way: the script can't read whether a line holds a change
  back, so any line naming it keeps it out.
- **Nits:** took 2026-12-27-2 (S, robustness, `train.py`, which this design edits). Its fault was
  already fixed by 596's D3 (`_whole_lines()` and `EVIDENCE_MIN`) and is pinned by
  `test_fault_evidence_is_a_whole_line_of_its_length`. Taking it in retires a register entry that
  is out of date (R18). No other nit was offered.
- **Design notes:** the one section (a discussion with the person) agrees with the intent. Its
  decisions became R3 and R4 (no-signal only; a signalled change is proposed, never added), R5, R6
  and R3 (dependencies, limit, signals checked by `train --run`), and the `depends_on: [596]`
  ordering, which 596's landing has met. No disagreement, and no image or file named that I
  couldn't read.

Left for the person:

- **Should the train also call the marshal when a change becomes ready (a `join` call)?** With this
  spec, additions happen only at calls already made: the plan, and the four failure calls. A train
  where nothing goes wrong takes no newcomer. A `join` call fixes that, at the cost of one paid opus
  session per newcomer. Recommended: not in this change. See how often additions happen first.
- **What counts toward `[land] batch`?** This spec counts live, proposed and landed changes (R6).
  Counting ejected ones too would cap everything a train ever touches, and would refuse more
  additions after an ejection.
- **The new field's name, `joined=mid-train`.** Retro and any later reader key on it. Another name
  costs nothing now and something once history holds it.
- **Autopilot's trains take no addition (R7).** This follows autopilot's bounded run (a seed comes
  in only when `--seeds` names it). If you want autopilot's trains to take clear newcomers too, its
  approval would need to say so.
