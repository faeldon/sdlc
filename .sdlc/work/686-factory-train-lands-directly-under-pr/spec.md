---
id: 686
slug: factory-train-lands-directly-under-pr
kind: spec
created: 2026-12-30
updated: 2026-12-30
---

# 686 — A factory train may land directly under land = "pr" · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

The new tests live in `tests/test_land_direct_train.py`. They reuse `tests/test_land_pr.py`'s
fake `gh` and bare remote, as `tests/test_direct_landing.py` does, so no test reaches GitHub.

1. R1. `sdlc.py pr-check` reports a `direct` part: `{floor, role, offered, why}`, or null when
   `[git] direct` is unset. It is read by the same function close's `--check` uses for its own
   `direct`, so the two can never disagree. That function is `_direct_offer()`'s reading, split
   so it needs no change. The key comes from the base branch as close reads it, never from the
   main checkout's file. The part changes neither pr-check's prerequisites nor its exit code.
   Checks: `test_pr_check_and_close_check_read_direct_alike` fails if, for any of these cases,
   pr-check's `direct` differs from close `--check`'s (apart from `approves` and `preview`): key
   unset, role below the floor, role unread, role qualifying, and `land = "local"` on the base.
   `test_pr_check_reads_no_role_with_the_key_unset` fails if the fake `gh` records a permission
   call while the key is unset.
2. R2. A batch that isn't offered the direct answer gets today's question, byte for byte:
   `land-check`'s `question`, `details`, `typed` and `preview`. That covers the key unset, a role
   below the floor or unread, `land = "local"`, and a clear batch. Check:
   `test_the_question_is_today_s_unless_direct_is_offered` fails on any byte of difference from
   the output of the code before this change, recorded as the test's expected text.
3. R3. Where the base lands through pull requests and pr-check's `direct.offered` is true, the
   long question's answers become `yes / yes, with a change / yes, land directly / leave one
   out / no`. `factory.dialog_answers()` stays as it is, so the dialog shows `yes`, `yes, with a
   change`, `yes, land directly` and `show the details`, and `leave one out` moves to `typed` and
   onto the `Also, typed:` line. `land-check`'s output carries `direct` as pr-check gave it.
   Check: `test_a_qualifying_account_is_offered_the_direct_answer` fails if the dialog holds
   more than four answers, lacks the direct answer, or drops `leave one out` from `typed`.
4. R4. The direct answer's terms say what it does. The details end the proposal's terms with
   `? Or, on yes, land directly: …` (the `DIRECT_SAID` constant), which says:
   - each change closes in order with no pull request, through sdlc's own close;
   - close pushes the change's `Close` commit to the remote's base branch before anything here
     moves, whatever `git.push` says, and never forced;
   - the base is then fast-forwarded to it, the change archived, and its worktree and branch
     removed, with each deploy and cleanup the batch names;
   - where the marshal may add changes (`joins`), any change it adds is proposed as the plain
     `yes` would.

   The short form's opening gains one sentence saying the same in brief. Check:
   `test_the_direct_terms_name_the_push_and_no_pull_request` fails if `DIRECT_SAID` is missing
   from `details`, or the marshal's clause is missing with `joins` on.
5. R5. `land-check --asking` records whether the question it asked offered the direct answer, as
   `direct: true` in `LAND_SHOWN`. A record without the key still reads (`read_shown()`), and
   reads as no direct offer. Check: `test_the_shown_record_says_whether_direct_was_offered`
   fails if the key is missing after a direct-offering ask, present after any other, or if an
   older record fails to read.
6. R6. `factory.py train --begin <NNN…> --by person --way direct` is refused in each of these
   cases. The first three are refused before the base is pulled or a state file is written:
   - `--by` is `auto` or `autopilot`;
   - the base branch doesn't land through pull requests;
   - `LAND_SHOWN` doesn't show a question that offered the direct answer for every change named.

   The fourth is refused after begin's pull, as `pr_refusals()` refusals are, with the pull's
   entry: pr-check's `direct.offered` isn't true. Check: `test_way_direct_refuses_at_begin`,
   one case per refusal. It fails if any case begins a train, writes the state file, or (for
   the first three) runs `pull-base`.
7. R7. A train begun with `--way direct` writes `"way": "direct"` into its state. One begun
   without `--way` writes no `way` key, so its state has today's keys. Check:
   `test_only_a_direct_train_records_its_way` fails if either holds the wrong keys.
8. R8. In a direct train, every live change the marshal didn't add (no `joined`) closes through
   `sdlc.py close <NNN> --way direct --approved <key>`. `<key>` is `close --check`'s
   `direct.approves`, run straight after the train's own guards and rebase. It is passed only
   while `--check` asks with `direct.offered` true and names the deploy and cleanup the yes named
   (`close_plans`, as `_approved()` compares them). After close, the train records the change
   `landed` at its `Close` commit. That commit has one parent and carries `Sdlc-LandedVia:
   way=direct`. The next change closes in the same way with no `wait` step. Check:
   `test_a_direct_train_lands_each_change_with_no_pull_request` fails on any of these, for a
   two-change train against the bare remote:
   - the fake `gh` records a pull request opened;
   - the remote's base doesn't hold both `Close` commits in order, each carrying `way=direct`
     and `Sdlc-Landed: by=person`;
   - the local base differs from the remote's;
   - the train names a `wait` step, or `member_state()` reads `proposed` for either change.
9. R9. A direct train never falls back to proposing a change it was approved to land directly.
   It stops with why and the way on (`/sdlc:close <NNN>`, which asks, or `train --stop`),
   proposing and pushing nothing, when its close's `--check`:
   - lacks `direct` or has `offered` false (a role lowered or a key unset since the question);
   - names another deploy or cleanup than the yes;
   - asks to fold a teammate's commits.

   Check: `test_a_direct_train_stops_rather_than_proposing` fails if any of these three cases
   opens a pull request, pushes, or goes past the change.
10. R10. A change the marshal adds to a direct train is proposed and waited on as in a plain
    pull-request train (`_pr_propose()`, `_pr_waiting()`). Once it is finished, the changes after
    it land directly. Check: `test_a_change_the_marshal_adds_to_a_direct_train_is_proposed` fails
    if the added change is closed with `--way direct`, or the change after it isn't.
11. R11. Before close runs, the train marks the change in its state as handed to a direct
    landing, with how many commits of its own it holds. A rerun that finds the mark reads close
    `--check` first, before `_pr_first()` and `_close_guards()`:
    - close's record `direct` (pushed, not yet finished): plain `sdlc.py close <NNN>` finishes it
      with no second push or question, and the train records it landed.
    - no record: the mark is cleared and the step goes on as a first direct close.
    - an unreadable reading: the mark is kept, and the train stops with `/sdlc:close <NNN>` as the
      way on.

    Check: `test_a_direct_close_stopped_after_its_push_is_finished_on_rerun` (a finish that
    stops, as `test_a_stop_between_the_push_and_the_finish_resumes_as_direct` makes one) fails if
    the rerun pushes again, asks, or doesn't record the change landed.
12. R12. A direct close that the remote refuses, or that loses the race for the remote's base,
    leaves nothing half done:
    - the change's branch and worktree stay at its commit, and the local base where it was;
    - close's `--check` reports no direct record, and the train's mark is cleared;
    - the stop is recorded and amended in as `_close_stopped()` does, with close's own words and
      the way on: `git pull --ff-only` in the main checkout, then `/sdlc-factory:land` again.

    After that pull, the next run counts one move and restacks the changes not landed, then gates
    them again (`_train_moved()`). Check: `test_a_lost_race_stops_the_direct_train_cleanly` fails
    if any part is left behind, or if the rerun after the pull doesn't show `moves: 1` with every
    live change unstacked.
13. R13. `train --stop` never puts back a change that carries the mark. It leaves the change as it
    is, listed in its output with `/sdlc:close <NNN>` as the way on. `train --eject` refuses it,
    as it refuses a proposed change. Check: `test_stop_and_eject_leave_a_change_handed_to_close`
    fails if either moves the change's branch, or `--stop` doesn't list it.
14. R14. Release and the retrospective read a change a direct train landed as landed:
    `closed_changes()` lists it, with `landedvia` saying `way=direct`. Check: an assertion in
    R8's test, on its repo after the train.
15. R15. Trains under `land = "local"`, and under `"pr"` on the plain `yes`, behave as today.
    Check: `tests/test_land_pr.py`, `tests/test_train.py`, `tests/test_land.py`,
    `tests/test_direct_landing.py` and `tests/test_train_lifecycle.py` pass with no assertion in
    them changed.
16. R16. The land skill offers the answer and passes it on.
    - `plugins/factory/skills/land/pr.md` says when `yes, land directly` is offered and what it
      does, and that Step 3 then runs `train --begin <NNN…> --by person --way direct`.
    - `SKILL.md` says a clear batch, which approves itself, never passes `--way`.
    - No `allowed-tools` rule is added (`factory.py train *` covers the flag), so
      `tests/test_skills.py` still passes.

    Check: the `checks.md` section *The land skill offers the direct answer*.
17. R17. The docs say it, and stop saying what is no longer true:
    - `AGENTS.md`: *Only the named steps push* names the train's answer beside close's own as
      approving `_push_direct()`; *Landing through a pull request* names the direct train beside
      `landing._pr_propose()`; *Autopilot* lists landing directly among what it never does.
    - The factory README's landing paragraph: "the base branch is never pushed" holds only for
      the plain `yes`.
    - `docs/REFERENCE.md`: *Landing through a pull request* covers a direct train and
      pr-check's `direct` part.

    Check: the `checks.md` section *The docs name the direct train*.

## Design

**The offer: read once, in core.** In `closing.py`, `_direct_offer()`'s reading is split out as a
function that needs no change: the key read at the base (the remote's tip when this repo holds it,
else the base branch here), `land` checked to be `"pr"`, and the role read through the tracker's
`permission()`. `_direct_offer()` keeps its own check of an entry already proposed and calls it.
`cmd_pr_check()` calls it too and puts the result in its report as `direct` (R1). With the key
unset it reads nothing and costs nothing. pr-check already runs at `land-check`, at `train
--begin` and before each close (`_pr_reading()`). So the factory gets the offer from a call it
already makes, and makes no network call of its own. `_pr_reading()` returns the `direct` part
next to its refusals.

**The question.** `land_question()` and `land_short()` take `direct` (the offer, or None). Only
when it is offered and `pr` is true do they add `DIRECT_SAID` and the answer `yes, land directly`
(`DIRECT_LAND_ANSWER`). Every other path leaves them as they are (R2–R4). The four-answer dialog
is today's `dialog_answers()` rule applied as written: answers starting `yes` go first, so the
direct answer takes the fourth place and `leave one out` becomes typed. No new code decides the
order. `cmd_land_check()` adds `direct` to its output, and `write_shown()` adds `direct: true`
when it records a question that offered it (R5).

**The yes.** The skill maps `yes, land directly` to `--way direct` on `train --begin`. That is
one answer mapped to one flag. No fact or tool could stand in for it: which way the person chose
exists only in their answer. `_train_begin()` refuses as R6 lists, and on success writes
`"way": "direct"` (R7). Three things make the way a person's alone:
- `--by person` is required;
- `LAND_SHOWN` must show the offer for these changes, and only a question a person is asked is
  recorded there (`asking_refusal()`);
- pr-check must still offer it at begin.

An impact the person gives (`--impact`) goes with `--by person` as today. The skill offers no
answer that combines the two, so the direct answer takes each approver's impact.

**The close.** `_land_close_step()` dispatches as today. Where the base lands through pull
requests, the train's state says `way: direct`, and the change has no `joined`, it calls a new
`_direct_close()` instead of `_pr_propose()`. A change carrying the mark goes first to
`_direct_resume()` (R11).

`_direct_close()` runs after `_pr_first()` and `_close_guards()`, unchanged, so the order check,
the move check and the rebase past the `Close` commits before it all hold. It then:
1. reads `close --check`. A `land` other than `"pr"` is followed by `_close_here()`, as today. A
   state other than none or `direct` (the change was proposed by hand) goes to `_pr_propose()`'s
   own handling.
2. stops on a refusal, a fold, a missing or unoffered `direct`, or other commands than the yes
   named (R9).
3. writes the mark (`mine["direct"] = {"commits": <own commits>}`) and runs `close <NNN> --way
   direct --approved <direct.approves>`.
4. on success, finds the `Close` with `closed_on_base()`, now also taking `way=direct` for a
   marked change, and records it with `finished()`. That function now takes `k` from the mark or
   from `proposed`. The holds the change released are reported (`_report_released()`), and the
   mark is removed.
5. on failure, reads `--check` again. With no record, it clears the mark and records the stop
   (R12). With a record or an unreadable reading, it keeps the mark and emits the refusal with
   `/sdlc:close <NNN>` as the way on.

**Why `pr_refusals()` still holds between closes.** Each direct close pushes before anything here
moves, then fast-forwards the local base to the remote's (`_step_take_direct()`). So the local
base is never ahead, and after a landing it equals the remote's. `_pr_first()` runs pr-check
before each close as it does before each proposal. A remote that moved in between shows as
`behind`, which stops the train before close runs. A move that slips in after pr-check is
caught by core instead: the change no longer holds the remote's tip, or the push is refused,
and core leaves nothing half done (R12).

**Stop and eject.** `_train_stop()` and `_train_eject()` treat a marked change as they treat a
proposed one (R13): its `Close` may already be on the remote, and only close's own record can
settle it. `MEMBER_LIFECYCLE` doesn't change. A marked change is still `live`, as one carrying
`proposing` is today. It goes `live` → `landed` by `land --close`, and leaves the train on
`train --stop`, which the table already declares.

**Reused, not rewritten.** Core does the push, its refusals, its race handling, its record and
the local finish: `_land_direct()`, `_push_direct()`, `_resume_direct()` and `_finish_direct()`,
from 682. `close --check` supplies the key. The trailer is core's `Sdlc-LandedVia: way=direct`,
which status, the board, release and the retrospective already read.

**Boundaries.**
- Always: only a person's chosen `yes, land directly` starts a direct train. Each push is core's,
  behind the key its own `--check` printed. A stop says why and the way on.
- Asks first: never. The landing's one yes covers every change in it, as it does for proposals.
- Never:
  - the factory pushes, fetches or calls `gh`;
  - a direct train falls back to proposing a change it was approved to land directly;
  - a batch that approves itself, autopilot, or a change the marshal adds lands directly;
  - this change adds a `[land]` or `[git]` key.

## Contracts touched

- **Only the named steps push.** AGENTS.md says `_push_direct()` is called only by
  `_land_direct()`, behind close's own answer `yes, land it directly`. The call graph doesn't
  change. **What approves the push widens, though:** the landing's `yes, land directly` now
  stands in for close's answer, by handing close the key its `--check` printed with that answer.
  So one yes approves up to `[land] batch` unforced pushes to the remote's base, each after its
  gate and with the base unmoved. Proposal pushes in a pull-request train already work this way
  (`_propose()` behind the landing's yes). The sentence in AGENTS.md changes in this change
  (R17). **This is a policy edit the person approves with this spec, not a side effect.**
- **The factory commits only through `sdlc`'s own `ship` and `close`, and never pushes.**
  Unchanged. Every git write in a direct landing is `sdlc.py close`'s. The factory's new
  reading is pr-check's JSON.
- **The key and the role are read by core, from the base branch.** R1 reuses close's own reading.
  Neither the change's config nor the main checkout's file decides it. A change whose own config
  sets `git.direct` is already a `commands` signal, so its batch is never clear.
- **`factory.py` never imports `sdlc.py`.** It reads pr-check's and close's JSON, as today.
- **Autopilot never…** It gains "lands directly", refused in code by `--way direct`'s `--by
  person` rule (R6), and AGENTS.md's list says so (R17). `Sdlc-Landed: by=` keeps its three
  values. A direct train's changes are `by=person`, since nothing else can begin one.
- **A WAIT's dialog has two to four answers.** It stays at four, by `dialog_answers()` as written.
- **`TRAIN_LIFECYCLE` and `MEMBER_LIFECYCLE`.** No state or guard is added (see *Design*, Stop
  and eject). `tests/test_train_lifecycle.py` keeps pinning them unchanged.
- **Writes before a WAIT.** None added. `LAND_SHOWN` gains a field inside its existing named write.
- **A state an off-path end leaves that no step clears** (REVIEW.md). Every way out of a direct
  close clears the mark or hands it on to close's own record: landed, nothing recorded, kept for
  `/sdlc:close` (R11–R13).
- **Two versions of the plugin's code in one run.** The train calls the `sdlc.py` of its own
  version (`sdlc-path`), so pr-check's new part is always there.
- **The scripts run on Windows.** There is no new subprocess, `shell=True` or text write outside
  the existing helpers.

## Alternatives rejected

- **A config key for the way (`[land] way = "direct"`).** Every train would then land directly,
  self-approved and autopilot ones included. The way is the person's choice for one batch, not a
  host policy.
- **The direct answer typed only.** The feature is for the owner who would pick it every time,
  and `dialog_answers()` already puts `yes` answers first. Keeping it out of the dialog would
  need a special case, and the person would choose it less often.
- **Replacing `yes` with the direct answer for a qualifying account.** That would take away the
  pull-request path, which an owner still wants for some batches.
- **The factory reading the role through `gh`.** That breaks the rule that the factory makes no
  network call of its own, and a second reading could disagree with close's.
- **Learning the offer from `close --check` on the first change at `land-check`.** The changes
  aren't committed or shipped yet, so that check refuses. pr-check is change-free and already
  runs there.
- **Restacking and gating again on its own after a lost race (pulling the base mid-train).** It
  would widen `pull-base`'s named exception, which only begin runs after the yes. A stop with
  `git pull --ff-only` as the way on matches how a pull-request train meets a moved base today,
  and the rerun still counts the move.
- **A new member state for a change handed to a direct close.** Every reader of `live`
  (`train_live()`, `holding.py`, `factory.py`, the train's reading) would need to name it.
  `proposing` already shows that a mark inside `live` works for "handed to close".
- **The subtraction: landing every change directly whenever the account qualifies, and dropping
  the pull-request path for trains.** Teammates' reviews on GitHub and the host's branch rules
  go through that path, and the intent keeps it for every other answer.
- **The subtraction: dropping `[git] direct`'s role floor for trains.** The floor decides who
  may be asked at all. GitHub's reply to the push stays the authority either way.

## Verification

```bash
uv run --group dev pytest tests/test_land_direct_train.py tests/test_direct_landing.py \
  tests/test_land_pr.py tests/test_train_lifecycle.py tests/test_skills.py -q -n auto
uv run --quiet --script plugins/factory/scripts/factory.py accept <NNN>
./check.sh
```

Healthy output: every test passes. `accept` passes both `checks.md` sections. `./check.sh` ends
green, which includes `claude plugin validate --strict` and the `--static` budget and shape tests.

Only the person runs a direct train against real GitHub. That needs a host whose base branch has
`[git] land = "pr"` and `[git] direct` set, and a signed-in account at or above the floor:
1. `/sdlc-factory:land` on two ready changes shows `yes, land directly` in the dialog, with
   `leave one out` on the `Also, typed:` line.
2. On that answer, the remote's base gains the two `Close` commits in order, each with
   `Sdlc-LandedVia: way=direct`, and no pull request is opened.
3. The same landing from an account below the floor shows today's question word for word.

This spends nothing, but it pushes to a real repo's base branch.

