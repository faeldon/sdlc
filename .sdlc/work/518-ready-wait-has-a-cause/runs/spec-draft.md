---
id: 518
slug: ready-wait-has-a-cause
kind: spec
created: 2026-12-21
updated: 2026-12-21
---

# 518 — A ready change's wait before its landing starts gets a timed cause of its own · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Two new causes split what is `rest` today: `depends`, a `depends_on:` change not yet closed, and `handed`, time after the factory handed the change back (`stage: test`, listed by `factory.py ready`) while no landing had started. Both take time only from today's `rest`, so every existing cause reads the same on the same records. Whether they cover most of the 29% can only be read from the next retrospective, so that reading is in Verification and is not a requirement.

R1. `metrics.READY_CAUSES` becomes `("checks", "asked", "train", "pool", "memory", "gate", "slot", "depends", "handed", "rest")`. `READY_TIMED` stays the five it is. A new `READY_LATE = ("depends", "handed")` names the timed causes claimed after the untimed ones. `ready_split()` claims each late cause's spans in that order, and only on instants no `READY_TIMED` cause holds. Each is capped at what `gate`, `slot` and the late causes before it leave. `test_late_causes_take_only_from_the_rest` (tests/test_metrics.py) builds splits whose late spans overlap `checks`, `asked`, `train`, `pool` and each other, and run past both ends of the window. It asserts two things for each: every older cause's seconds equal those of the same call with the late keys removed, and `depends + handed + rest` equals that call's `rest`. It fails if a late cause is claimed before an older cause, or before `gate` and `slot` are capped.

R2. The split's values are never negative, and they sum to `end - ready` exactly. A late cause whose key is missing from `timed` is missing from the split. One given with no spans is present as 0. `test_a_late_cause_not_given_is_left_out` (tests/test_metrics.py) asserts all three: it fails if `handed` appears with no spans given, or if `depends` is missing when given `[]`.

R3. `lead_trailer()` writes `wait_depends` and `wait_handed` between `wait_slot` and `wait_rest`, and writes no field for a late cause the split doesn't hold. For the same records, every other `wait_*` field is the same number of minutes as on a line made without the late causes. The fields `parse_trailers()` reads back still sum to `ready_wait`. `test_the_trailer_adds_the_late_causes_before_the_rest` (tests/test_metrics.py) asserts the order, the unchanged older fields, the sum, and the missing `wait_handed`. The existing assertions that pin the old tuple (`test_ready_split_parts_sum_to_ready_wait`, `test_machine_waits_split_ready_wait_and_idle`) are updated to the new one.

R4. `factory.py stage <NNN> test` appends one row, `{"mark": "handback", "at": "<UTC stamp>"}`, to the change's `runs/ready-waits.jsonl` (`run_records.READY_WAITS`) on every call. It writes in UTF-8 with `newline="\n"`. A stage other than `test` writes no row, and neither does a refused call. The command's printed JSON is unchanged. `test_handback_marks_its_time` (tests/test_factory_loop.py) runs `stage` to `build`, to `test` twice, and once refused. It asserts exactly two mark rows, in order, and nothing else added to the file.

R5. `run_records.handbacks(text) -> list[datetime]` reads the mark rows of `READY_WAITS` text and passes over a row without a readable `at`, or with another `mark`. `ready_waits()` returns the same for a file with mark rows as for one without. `test_handbacks_read_only_their_rows` (tests/test_metrics.py, or wherever the `run_records` readers are tested) asserts both, with a mixed file of `checks` rows, good marks and malformed marks. The new names are added to `tests/test_modules.py`'s list of `run_records` names, under this change's number.

R6. In close, `handed` is one span, from the later of `ready` and the latest handback mark at or before `end`, to `end`. With no mark at or before `end`, the split has no `handed`. `test_close_times_a_handed_back_wait` (tests/test_archive.py) runs four cases:
- a mark after `ready`: `wait_handed` is the minutes from the mark to the landing, less the older causes there;
- only a mark before `ready` (a patch round at `stage: test`): `handed` runs from `ready`;
- marks only after `end`, or none: no `wait_handed` field;
- a mark before `ready` and one after it (a restart): the later mark is the one used.

R7. In close, `depends` takes a span for each `depends_on:` id (matched by `names_change()`) that has a `Close` commit on the base branch (`_close_times()`). The span runs from `ready` to whichever is earlier, that commit or `end`. An id with no `Close` commit adds nothing, and neither does one closed before `ready`. A change with no `depends_on:` writes `wait_depends=0`. `test_close_times_a_dependency_wait` (tests/test_archive.py) asserts a dependency closed mid-window, plus an unknown id that adds nothing. `test_close_splits_a_factory_changes_ready_wait` gains `"wait_depends": 0`, and its other fields stay as they are.

R8. Measuring never refuses. If reading the late causes' records raises, both late causes are left out of the split. Every other `wait_*` field is then what it would be without them, the line is still written, and the message goes into close's `errors` as `lead: <type>: <message>`, never as `lead=failed`. `test_a_late_cause_that_cannot_be_read_is_left_out` (tests/test_archive.py) makes `run_records.handbacks` raise and asserts the line, its fields and the error.

R9. `retro.READY_NAMES` names `depends` ("a change it depends on") and `handed` ("handed back, no landing started"). `READY_SPLIT` keeps its five. Each late cause's share is taken only over the split lines that carry its field, with its own count. A retrospective over lines that carry neither field gives `ready_causes` without either key, and the same lead text as before. `test_the_late_causes_share_over_their_own_lines` (tests/test_retro.py) asserts both, with a mix of older and newer lines and with older lines alone. It fails with a `KeyError` if a name is missing.

R10. `docs/REFERENCE.md`'s *Metrics* paragraph that splits `ready_wait` names `wait_depends` and `wait_handed`, says what record each reads, and says that a line from before has neither. The existing `test_reference_names_every_wait_and_idle_cause` fails without them. The other docs that describe the file are covered by a `checks.md` section, *The handback mark is documented*, which greps for each and fails if one is missing:
- `metrics.py`'s module docstring: the trailer contract names both fields;
- `plugins/factory/README.md`: the `runs/ready-waits.jsonl` line, and *What sdlc reads and writes of the factory's*, name the handback row.

## Design

**The window is unchanged.** `ready` is still the end of the last approver run before the landing, and `end` is still the first landing step's `since`, or the close (`_lead_marks()`). `lead_time()` and `ready_wait` are untouched. Only `rest` is divided further.

**Two causes, from records with times in them.**

- `depends`: the change waits on a `depends_on:` change that hasn't landed. Close already reads every `Close` commit's time on the base branch for `Sdlc-Blocked` (`_close_times()`, `cfg["git"]["base"]`). `_ready_split()` reads the same times and matches ids with `names_change()`, as `_measure` does. One departure from `summarize()`: that function treats a dependency with no `Close` commit as open. Here it adds no span, because when a change closes, a dependency with no `Close` commit was dropped or never existed. Counting it would claim the whole window with no record behind it.
- `handed`: the change was handed back and no landing had started. The handback, `factory.py stage <NNN> test`, is the one step that moves a factory change to `stage: test`. `set_stage()` has no other caller that moves to `test`, and autopilot's `finish` step runs the same command. From that step on, `factory.py ready` and the board list the change as ready to land. Until now no record kept when it happened: `cmd_stage()` writes only the `stage:` and `updated:` lines, and `updated:` holds a date. So `cmd_stage()` now appends a mark row to `runs/ready-waits.jsonl`, the file `precheck` already appends its `checks` rows to at the same stage, before the landing commits `runs/`. `ready_waits()` passes over any row without `cause`, `since` and `until`, so the mark row adds no cause there. The new `run_records.handbacks()` is its only reader, so `run_records.py` stays the one reader of a run's records, and pure.

**Which mark counts.** The latest mark at or before `end`, with the span starting no earlier than `ready`:
- A restart moves the change back to `build`, and a later handback writes a newer mark, so the newer one counts.
- A patch round at `stage: test` moves `ready` to its own approver's end without a new handback. The change was listed as ready throughout, so the span runs from `ready`.
- A mark after `end` is from a second landing, after a train put the change back. It belongs to `landing`, not to this window.

**Precedence.** `ready_split()` claims `READY_TIMED` exactly as now, then caps `gate` and `slot` at what is left, exactly as now. Then it claims `READY_LATE` against the instants the timed causes took (`_claim()`'s `taken`), each cause capped at what is left after the ones before it. `rest` gets the remainder. This makes R1's property hold by construction: older causes, and their cumulatively rounded minutes in `_cause_fields()`, are identical, and the new fields come out of `wait_rest`. `depends` comes before `handed`, because a change waiting on its dependency after the handback is waiting on the dependency, not on its lander. The hand gate runs at `stage: test`, inside `handed`'s span, and its untimed seconds are counted first, so `handed` is net of them.

**What each part means after this.**
- `handed`: listed as ready, nothing timed running, nothing it depends on open. That is the lander's wait: the person's, or autopilot's during an autopilot run.
- `rest`: after the decision and before the handback, with nothing timed. That is the factory's own lag in handing back.
- `depends`: the queue's.

Together they answer the intent's question of whose wait it was. They don't split the person's part further into "chose not to" and "wasn't there". See *Alternatives rejected*.

**Old lines and edge cases.**
- A `Close` commit from before this change has neither field, and the retrospective reads it as unsplit for both, as with 359's `wait_pool`.
- A change built by an older factory and closed by this one has no handback mark. It gets `wait_depends` and no `wait_handed`.
- A change with no events, or one built by hand, still gets no split at all (`_lead_line()`'s guard is unchanged).
- Reading the late causes sits in its own `try` inside `_ready_split()` (R8), so a failure there drops only those two causes.

**Retrospective.** `lead_view()` already takes each cause's share over the lines that carry its field (`_cause_shares()`), so the late causes only need names in `READY_NAMES`. `_lead_text()` already gives a cause counted over fewer lines its own `(of n)`.

**Reused, not rebuilt:**
- `_claim()`, `_union()` and `_cause_fields()` in `metrics.py`;
- `_close_times()`, `sdlc.depends_on()` and `names_change()` in close;
- `_run_time()` and `_json_rows()` in `run_records.py`;
- `factory._utc_now()` and `run_records.READY_WAITS` in the factory.

**Boundaries.**
- Always: both causes are read from records with times in them, older fields stay as they were, and the parts add up to `ready_wait`.
- Asks first: any change to `ready`, to `end`, or to an older cause's precedence. Each would redefine a recorded figure.
- Never: a cause read from a model's words, a cause written as 0 when its record is missing, a write by a read-only command (`ready`, `status`, the board), or a hold or decision based on the mark. It only measures.

## Contracts touched

- **The `Sdlc-*` trailer format is extended, never redefined** (AGENTS.md, *Metrics*). Two `wait_<cause>` fields are added before `wait_rest`, which stays last and still takes the minutes the others leave. On the same records, every older field keeps its value (R1, R3). `parse_trailers()` reads `key=value` pairs, so it needs no change. An old line lacks the fields and is read as unsplit, never as 0 (R9).
- **Measuring never refuses.** A late cause that can't be read is left out and `rest` holds its time (R8). No new refusal, and `lead=failed` is never caused by these two.
- **`run_records.py` is the one reader of a factory run's records, and it is pure.** `handbacks()` lives there: text in, datetimes out, no subprocess, no import of `sdlc.py`. The factory writes the row using that module's `READY_WAITS` path, and no factory script defines a reader of it (`KEPT_APART`).
- **`factory.py` never imports `sdlc.py`, and `sdlc` never runs `factory.py`.** The factory writes the mark. Close reads it from the branch in git (`_branch_files()`-style `git show`). The factory README's *What sdlc reads and writes of the factory's* gains the row (R10).
- **`scripts/closing.py` is `[review] sensitive`.** This change adds reads only: `git log` through `_close_times()`, which already runs, and one more `git show` of a file `_ready_split()` already reads. It adds no git write, no lock and no step. The deep review applies.
- **The scripts run on Windows.** The new write uses `encoding="utf-8", newline="\n"`, as `precheck`'s does. No platform module is used.
- **Autopilot.** The `stage` command runs under autopilot as now. The mark decides nothing, and nothing but close's measuring reads it, so there is no new hold cause and no new `--by` path.
- **Nothing local.** Test data uses neutral change names and times.
- **This repo's review classes.** *A new rule blind to a kind already there*: R6 covers each way a change reaches or leaves `stage: test` (restart, patch round, train put-back, older factory). *An id matched by string*: R7 matches with `names_change()`. *A doc's claim the change made false*: R10.

No invariant needs to change.

## Alternatives rejected

- **`away`, from the person's sessions.** Close reads transcripts only for events naming the change. It knows a factory agent's session only from this change's own `runs/*.sessions`, so other changes' `claude -p` sessions would look like the person was present. The person may also be working in another repo. A cause read this way would be wrong in both directions.
- **`held`, from `runs/held.md`.** A hold stands only while no builder has started (`holding.py`, `HOLDS`), so it is never in a ready window. It would always be 0.
- **`behind`, another change's landing.** Every factory landing runs as a train, a train of one included (the land skill's `train --begin`), and `train` already claims any train under way.
- **`told`, from the build skill's *Report it ready to land* or the supervisor's update.** That is a model's words, which the intent's constraints rule out. The handback is the factory's own act: it is what lists the change as ready, seconds before that report.
- **A mark written when the person looks (`factory.py ready`, `status`, the board).** Each is read-only by contract, and the board writes nothing.
- **The supervisor ledger's instruction lines naming the change.** The ledger records and reminds, and never acts. A line naming a change (`land A alone first`) isn't a wait on it.
- **Autopilot run spans.** `AUTOPILOT_STATE` holds only the latest run, with no log, so there is no record to read across changes.
- **Claiming the late causes before `gate` and `slot`.** That would move those two fields' seconds on the same records, which redefines them.
- **A dependency with no `Close` commit counted as open, as `summarize()` does.** At close, that dependency was dropped or never existed. It would claim the whole window with nothing behind it.
- **A new file for the mark.** One more kind of row in the file close already reads is a smaller surface for `sdlc` to read of the factory's, and the existing reader already passes over it.
- **The subtraction: move `ready` to the handback, or drop `rest`.** Moving `ready` would redefine `idle` and `ready_wait` on every line from now on, against 117 recorded lines that couldn't be compared. `rest` is what keeps the parts summing exactly and holds whatever no record explains. Removing it would hide that.

## Verification

- `./check.sh`: ruff, the format check and pytest all green, and `claude plugin validate --strict` passes. The new tests above are in the pytest output, and `test_reference_names_every_wait_and_idle_cause` passes.
- `uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_factory_loop.py -n auto --dist worksteal`: all pass.
- The `checks.md` section *The handback mark is documented* passes through `sdlc.py accept`.
- The person's, after it lands:
  - The next factory change's `Close` commit (`git log -1 --format=%B` on the base branch) carries `wait_depends=` and `wait_handed=` between `wait_slot=` and `wait_rest=`, and its `wait_*` fields sum to `ready_wait=`.
  - The next retrospective's *Ready and waiting by cause* names "a change it depends on" and "handed back, no landing started", each with its own `(of n)`. Whether `handed` takes most of what was `rest` is read there, and it says whose wait the 29% was.

