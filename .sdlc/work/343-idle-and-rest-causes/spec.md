---
id: 343
slug: idle-and-rest-causes
kind: spec
created: 2026-12-12
updated: 2026-12-12
---

# 343 — A factory change's idle time and ready wait are split by named cause · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Every check below is a pytest test that `./check.sh` runs. None needs a person, a paid run or the network.

R1. `metrics.idle_split(first, ready, intervals, timed, gate, slot)` returns seconds for each of `IDLE_CAUSES = ("decide", "asked", "gate", "slot", "rest")`. It takes the same `first`, `ready` and `intervals` that `lead_time()` takes, so the five parts add up exactly to `lead_time()`'s `idle` for those marks.
- `timed["decide"]` and `timed["asked"]` are clipped to `[first, ready]` with the agents' union removed. An instant counts once, for the first cause in that order.
- `gate` and then `slot` are untimed seconds. Each is capped at what's left.
- `rest` is the remainder.

Check: `test_idle_split_parts_sum_to_idle` in `tests/test_metrics.py`. Its cases are an `asked` span that overlaps an agent run, a `decide` span that overlaps an `asked` span, and untimed seconds larger than what's left. It fails if the sum differs from `idle`, if a part goes negative, or if overlapping time is counted twice.

R2. `metrics.lead_trailer(lead, source, split=None, idle=None)` writes the five fields `idle_decide`, `idle_asked`, `idle_gate`, `idle_slot` and `idle_rest` right after `idle=`. It takes `idle_split()`'s result and needs an `idle` part to write them.
- Values are whole minutes, rounded cumulatively as the `wait_*` fields are. `idle_rest` is whatever minutes the other four leave, so the five read back through `parse_trailers()` add up to `idle`.
- Without `idle`, the line is the same text it is today.

Check: `test_lead_trailer_writes_the_idle_split_after_idle` in `tests/test_metrics.py`. It covers a split whose four named parts would each round up on their own, and it compares a line built without `idle` against today's text.

R3. `scripts/factory_records.py` gets one pure reader, `idle_waits(show, listing, ready)`. From the change's branch it reads:
- `decide`: one span for each `runs/costs.jsonl` row whose `task` is in `ANSWER_TASKS = ("decided", "direct", "reask")`. The span runs from the latest `ended` among the rows that started before that row, up to the row's own `started`. A row with no earlier row, or a span with no length, gives nothing.
- `gate` and `slot`: the sums of `Seconds:` and `Waited:` over every attempt in `build/round-<N>.gate.md`, the files `gate_kind()` calls `round`. Only rounds N up to the highest `round` of an approver row that ended at or before `ready` count. An attempt without the line adds nothing.

Checks: `test_decide_waits_are_the_gaps_before_an_answered_run` and `test_round_gates_count_only_rounds_up_to_ready` in `tests/test_modules.py`. Also `test_answer_tasks_are_the_factorys`, which fails if any member of `ANSWER_TASKS` isn't in `factory.py`'s `TASKS`.

R4. Close's `_lead_line()` splits `idle` for a change built by the factory, with `source=runs`, an `idle` part and events. It writes all five `idle_*` fields from their records:
- `decide`, `gate` and `slot` from R3.
- `asked` from the `answer` events, as `_ready_split()` reads them.

Every other field of the line, the `wait_*` fields included, keeps the value it had before this change.

Check: `test_close_splits_a_factory_changes_idle` in `tests/test_archive.py`. Its fixture is a factory change with timed costs rows, one of them a `decided` run, two round gate files (one for a round after ready), and one `answer` event inside idle. It asserts the exact `idle_*` values, that they add up to `idle`, and that the other fields are unchanged.

R5. No `idle_*` field is written for:
- a change built by hand,
- a factory change with no events,
- a factory change whose source is `transcripts` or `git`.

The rest of the line is written as before.

Check: `test_no_idle_split_without_run_times_events_or_by_hand` in `tests/test_archive.py`.

R6. If computing the idle split raises, the `Sdlc-Lead` line is still written, without any `idle_*` field and otherwise unchanged. `_lead_line()` returns `idle_split=failed` as its coverage word and adds `lead: <type>: <message>` to `errors`. Close never raises because of it.

Check: `test_a_failed_idle_split_keeps_the_lead_line` in `tests/test_archive.py`, which replaces `factory_records.idle_waits` with a function that raises.

R7. `READY_CAUSES` becomes `("checks", "asked", "train", "gate", "slot", "rest")`.
- `gate` is the hand gate's run time: the `Seconds:` lines in `build/gate.md`, untimed seconds. It comes before `slot` and is capped at what's left.
- Close writes `wait_gate` between `wait_train` and `wait_slot`. The six fields add up to `ready_wait`.

Checks: `test_ready_split_parts_sum_to_ready_wait` and `test_lead_trailer_writes_the_split_after_ready_wait` in `tests/test_metrics.py`, and `test_close_splits_a_factory_changes_ready_wait` in `tests/test_archive.py`. The `HAND_GATE` fixture in `tests/test_archive.py` gains a `Seconds:` line, and that test asserts `wait_gate` and a `wait_rest` smaller by that amount.

R8. `LEAD_PARTS` stays `("queued", "agents", "idle", "ready_wait", "landing")`. The retrospective's lead shares are the same with or without the `idle_*` and `wait_gate` fields.

Check: `test_lead_shares_ignore_the_cause_fields` in `tests/test_retro.py`. It compares `lead_view()`'s `shares` for the same changes with and without those fields.

R9. `retro.lead_view()` gains `idle_causes`, plus a rule for reading older ready splits:
- `idle_causes` gives each `IDLE_CAUSES` member's share of `idle` over the changes whose line carries `idle` and all five `idle_*` fields, each with its `changes` count. It is `{}` when no change has them.
- `ready_causes` counts a line as split when it carries the five fields from 308 (`wait_checks`, `wait_asked`, `wait_train`, `wait_slot`, `wait_rest`). The share for `gate` is taken only over split lines that carry `wait_gate`, and it is left out when none do.
- So a `Close` commit from before this change gives the same `ready_causes` as today, and a missing field is never read as 0.

Checks: `test_idle_causes_share_only_changes_with_the_split` in `tests/test_retro.py`, and `test_ready_causes_read_an_older_split_as_it_was`, whose fixture mixes lines with and without `wait_gate`. The existing `test_ready_causes_share_only_changes_with_the_split` still passes as it is.

R10. The report's lead-time block adds ` Idle by cause (of <n>): …` after the ready-wait sentence. It names each cause through `IDLE_NAMES` and gives `(of <n>)` for each cause whose count differs from the others'. With no idle split, the block is the same text as before.

Check: `test_the_report_shows_idle_by_cause` in `tests/test_retro.py`.

R11. `docs/REFERENCE.md`'s *Metrics* section and `scripts/metrics.py`'s docstring both name every `idle_<cause>` field, `wait_gate` and `idle_split=failed`.

Check: `test_every_lead_cause_field_is_documented` in `tests/test_metrics.py`. It builds the field names from `IDLE_CAUSES` and `READY_CAUSES` and fails if either document is missing one.

## Design

### Where idle goes, by record

`idle` is the time from the first agent run to ready that no agent run covers. The records can account for four parts of it:

- **`decide`: the run waits on an answer.** A `decided`, `direct` or `reask` run starts only after an answer: a blocking decision answered, a direction given, or a yes to a reask (`factory.py`'s `TASKS`). So the gap between the end of the latest agent run before it and its own start was spent waiting for that answer. That includes the time before the person opened `/sdlc-factory:decide`, which no dialog covers. Each `runs/costs.jsonl` row records `task`, `started` and `ended` (`record_cost()`), so the span is timed from records the factory already writes. Under autopilot the answer is autopilot's, not the person's. That is why the cause is named `decide` and the report calls it "a decision", never "the person".
- **`asked`: the person in a dialog.** These are the `answer` events of dialogs naming the change, read the way `_ready_split()` reads them (`_supervised()` keeps only those dialogs).
- **`gate`: a round's gate running.** The supervisor runs `factory.py gate` itself, outside any agent session (build skill, step 650). Each attempt's `Seconds:` is its run time. The record has no clock times, so this is untimed and capped, like ready's `slot`.
- **`slot`: a round's gate waiting for a slot.** Each attempt's `Waited:` line (175).
- **`rest`: everything else.** This covers time between steps, a park, and overnight gaps. A park's retries aren't timed by any record that survives: `runs/parked.md` is removed by the next attempt that isn't busy.

The order is timed causes first (`decide`, then `asked`), then the untimed ones (`gate`, then `slot`), each capped at what's left. It matches `ready_split()`'s, so an instant that two causes claim counts once and the parts always add up exactly.

Only round gates up to the round that made the change ready count. This is the highest `round` among approver rows that ended at or before `ready`, the same rows `_lead_marks()` takes ready from. A round gate that ran after ready is never counted as idle.

### Where the ready wait's rest goes

Ready gains one cause: `gate`, the hand gate's own run time. Its `Seconds:` lines are in `build/gate.md`, the same attempts whose `Waited:` is already `slot`, and that record is already on the branch. Today that time falls into `wait_rest`.

Nothing else in the records times the ready wait. Most of what is left is likely the gap between a change becoming ready and someone starting its landing, and no record says why that gap happened (see the open questions).

### The pieces

- `scripts/metrics.py`:
  - `IDLE_CAUSES` and `idle_split()` (R1).
  - `lead_trailer()`'s new `idle=` argument (R2).
  - `gate` added to `READY_CAUSES` before `slot`, with `ready_split(ready, end, timed, slot, gate=0.0)` capping `gate` and then `slot` (R7).
  - The docstring's contract extended with the new fields (R11).
  - It stays pure.
- `scripts/factory_records.py`: `ANSWER_TASKS` and `idle_waits(show, listing, ready)` (R3). They read through the caller's `show` and `listing`, never git, and reuse `_json_rows()`, `_run_time()`, `gate_kind()` and `read_gate_attempts()`.
- `scripts/closing.py`:
  - `_idle_split(main, branch, folder, events, first, ready, intervals)` builds `timed` and the two untimed sums, and calls `metrics.idle_split()`.
  - `_lead_line()` calls it in a `try` of its own, after the ready split, only under R4's conditions. On failure it records R6's word and error.
  - `_ready_split()` passes the hand gate's `Seconds:` sum as `gate`.
  - `_lead_marks()` is not changed. `_lead_line()` already has `first`, `ready`, `intervals` and `source`.
- `scripts/retro.py`: `IDLE_NAMES`, `idle_causes`, per-cause counts in `ready_causes`, and the report sentence (R9, R10).
- `docs/REFERENCE.md` *Metrics*: the new fields, when they are written, and `idle_split=failed` (R11).

`plugins/factory/` is not changed: every record this reads is one the factory already writes.

### Edge cases

- An `answered` run that is the first row, or one whose latest earlier `ended` is at or after its `started` (overlapping runs), gives no `decide` span.
- A `costs.jsonl` row with no times is skipped, as `timed_rows()` skips it.
- A gate attempt from before `Seconds:` or `Waited:` existed adds nothing; it is never read as a guess.
- `idle` of 0 gives five zero fields that add up to it.

### Boundaries

- **Always:** writes all five `idle_*` fields or none, and all six `wait_*` fields or none. The parts add up to their part. Measuring never stops a close.
- **Asks first:** any change to what `idle=` or `ready_wait=` mean or how they are computed, or a record the factory doesn't already write. A record of that kind is a change to the factory that a person decides on.
- **Never:** a cause timed from the clock alone, a field written as 0 in place of an unknown value, a new `Sdlc-*` line, or a write in `plugins/factory/`.

## Contracts touched

- **The `Sdlc-*` trailer format is a contract: extend it, never redefine it** (`metrics.py`'s docstring, AGENTS.md *Metrics*). The new fields sit beside the old ones on `Sdlc-Lead`. `idle=`, `ready_wait=` and every existing field keep their values and meanings. `parse_trailers()` already reads any `k=v` on the line into `lead`, so it doesn't change.
  - `wait_gate` moves minutes out of `wait_rest` on new commits only. Old commits still read as before, because retro takes `gate`'s share only over lines that carry it (R9).
- **`LEAD_PARTS` never holds a cause field** (308's rule). The new fields are added outside `LEAD_PARTS`, so `idle` and `ready_wait` are counted once (R8).
- **Measuring never refuses.** The idle split has its own `try`. A failure drops only its fields and says so in `Sdlc-Coverage` (R6).
- **`closing.py` is `[review] sensitive`.** The change touches only `_lead_line()`, `_ready_split()` and a new `_idle_split()`, never a git step, the lock or the push.
- **`factory_records.py` is pure, and it holds core's only copies of a run's record names, pinned against `factory.py`.** `idle_waits()` reads through `show` and `listing` alone. `ANSWER_TASKS` is core's own grouping of `factory.py`'s task names, pinned by R3's test. No other core file names a record.
- **`factory.py` never imports `sdlc.py`, and core never runs `factory.py`.** Untouched: core reads files the run left on the branch.
- **The scripts run on Windows.** No new subprocess, import or file write.
- **Nothing local.** Test fixtures use neutral change names and times.
- **REVIEW.md, "A transcript's shape assumed, not read."** The design adds no new transcript reading. `asked` reuses the `answer` events that `test_a_dialogs_wait_is_the_persons_time_never_the_agents` already pins.
- **REVIEW.md, "A doc's claim the change made false."** REFERENCE.md's *Metrics* text that says "five fields" for the ready split is rewritten (R11). AGENTS.md names `_ready_split()` only as a reader of the train log, which is still true.

No invariant has to change.

## Alternatives rejected

- **A new `Sdlc-Idle` line.** It would need a new parse path and a second place where the parts have to add up. On `Sdlc-Lead`, each part's split sits beside it, read by the reader that already exists.
- **Folding the idle causes into `ready_wait`'s fields, or adding them to `LEAD_PARTS`.** That would count `idle` twice in the shares and break 308's rule.
- **"Outside working hours" as a cause.** It is timed from the clock alone, so it would guess what the person was doing. The intent's constraint rules that out. It stays in `rest`.
- **Timing the person's blocking wait from `decisions.md`.** The ledger doesn't record when a line was raised or answered. The gap before a `decided`, `direct` or `reask` run gives the same wait from rows that already carry times.
- **Timing a park from `runs/parked.md`.** The file is removed by the next attempt that isn't busy, so it isn't on the branch at close. Having the factory keep a park log would be a new record and a factory change. It's left for a later change if `rest` still shows the need.
- **A `deps` cause for the ready wait (a `depends_on:` change not yet closed).** The factory's hold keeps a dependent from building until what it waits on has closed (`holding.py`), so by ready that cause is almost always empty. That time is `queued`, not ready.
- **Making the factory write a "handed back to the person" mark.** That moment is ready itself. A second mark would still not say why the landing waited.
- **Requiring all six `wait_*` fields for `ready_causes`.** Every commit closed before this change would drop out of the ready split, and the 23 changes the last retrospective read would read as unsplit.

## Verification

Commands, run from the change's worktree:

```bash
./check.sh
uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py -n auto
```

Healthy output:
- `./check.sh` exits 0: ruff and the format check are clean, pytest passes with the R1–R11 tests among them, and `claude plugin validate --strict` passes.
- `sdlc.py drift` reports nothing, since neither `defaults/` nor `guide/` is touched.

The person's checks (none of these is a requirement's check):
- After the next factory change closes, `git show -s --format=%B <its Close commit>` should show `Sdlc-Lead:` with five `idle_*` fields right after `idle=`, adding up to it, and six `wait_*` fields after `ready_wait=`, adding up to that.
- The next `/sdlc:retro`'s lead block should read "Idle by cause (of n): …" after "Ready and waiting by cause". `wait_gate`'s count is smaller than the other causes' until older commits age out of the window.
- The `Close` commits from before this change should still give the same ready split share as in the 2026-12-11 report.

