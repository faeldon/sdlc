---
id: 846
slug: cards-follow-the-work
kind: spec
created: 2027-01-02
updated: 2027-01-02
---

# 846 — A change being fixed after a stopped landing shows as building, then ready, and a retired seed's draft leaves the board · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2027-01-02-6

**A stopped landing and the patch round that answers it**

1. **A stop records how many patch rounds came before it.** `factory.py`'s `_record_land()` writes
   `PATCH-ROUNDS: <k>` on every `stop` and `eject` record. That includes a train's `stop` and
   `--begin`'s stop, since they all go through it. `k` is the highest round any ask record names at
   that moment (`patch_rounds()`, vouched or not), and 0 with none. No record of any other step
   carries the line. A test in `tests/test_land.py` fails if:
   - a stop after patch round 2 doesn't record `PATCH-ROUNDS: 2`;
   - a stop with no round doesn't record `0`;
   - a `checks` step records the line.
2. **Both readers read it, and an old record still reads.** `run_records.read_land_step()` and
   `factory.py`'s `read_land_step()` both return it as `patched`: an int, or None with no line. The
   existing pin between the two copies covers the new field. `run_records.read_land_stop()` returns
   `patched` too. A test fails if a record in today's shape (no `PATCH-ROUNDS:`) reads with anything
   but `patched: None` and the same `after` and `problems` as today.
3. **One rule says which patch round answers a stop: `land_fix()`.** It lives in `scripts/sdlc.py`
   beside `needs_of()`. It reads only the fields it is given: `stage`, `in_flight` (from
   `run_records.landing()`), `land_stop` (with `patched`), `patch` (from
   `run_records.patch_reading()`), `put_back` and `patch_amended`. It returns `{state, round, why}`
   for the round that answers the stop, or None:
   - **While a landing is in flight** (`in_flight` true), it returns None whatever the rounds say.
     A change in the middle of a healthy train reads `put_back` true, with the train's own round
     running, or done and not yet amended. It is the landing's, so it stays under Landing.
   - **With a stop at `test` or `shipped`,** it returns the newest vouched round, but only when that
     round's number is above `patched`. It returns None when `patched` is None (the order can't be
     told), when no round is newer, or when that round is `aside`.
   - **On a change a train put back at `shipped`, with no recorded stop,** it returns the newest
     vouched round when that round is `running` or `stopped`. A `done` round counts only if it has no
     vouched `build/patch-<k>.amended` (`patch_amended` false).
   - **In every other case,** None.

   `tests/test_patch_lifecycle.py`'s table gets a row for `land_fix()`, with a cell for each of
   `PATCH_LIFECYCLE`'s states, one for no round, and one for a landing in flight. The test fails if a
   cell is missing or wrong.
4. **Needs.** In `needs_of()`:
   - when `land_fix()` is `running` or `done`, the `landing stopped at …` need is not added;
   - when it is `stopped`, the need is `patch round <k> stopped: <why>` in its place, given once, at
     `test` and on a put-back change at `shipped` alike;
   - when it is None, the needs are as today.

   A test fails on any cell of R6's table whose needs differ from these.
5. **Columns.** `column()` checks problems and needs first, then the stall, then a ship by hand under
   way. After those, a `running` `land_fix()` is Building and a `done` one is Ready. Both come ahead
   of the rule that puts `shipped` or in-flight changes under Landing. A landing in flight never gets
   that far: `land_fix()` is None for it, so the Landing rule places it as today. A landing that stops
   again after the round writes a new stop whose `patched` covers that round, so the change is back
   under Needs you. A test fails unless each cell in R6 lands in its column.
6. **The cases the tests take.** For each kind of change, with a round that is running, done,
   stopped, set aside or absent:

   | Round since | Stop at `test`, or `eject` | Put back, no stop | A landing in flight (a train mid-landing, `put_back` true, its own round) |
   |---|---|---|---|
   | running | Building | Building | Landing, `patching_step()`'s wait |
   | done | Ready | Ready (Landing once amended) | Landing |
   | stopped | Needs you, `patch round <k> stopped: <why>` | same | Landing, as today |
   | aside | Needs you, `landing stopped at …` | Landing | Landing |
   | none, or only rounds at or below `patched` | Needs you, `landing stopped at …` | Landing | Landing |
   | a stop with no `PATCH-ROUNDS:` | Needs you, `landing stopped at …` | — | — |

   The test also covers a second stop written after a done round. It fails unless
   `tests/test_board.py` (the card's `column` and `needs`) and `tests/test_status.py` (`status`'s
   section) both give the same answer for every cell. The in-flight column is its own test, in both
   files. Its fixture is a change in a live train, at `shipped`, with its branch tip the landing's
   commit and `runs/land-step.md` at `patch` (the train's round running). A second fixture has the
   round done and not yet amended, with the record at the step after. The test fails if either
   reading puts the change anywhere but Landing, or its next step says to land it.
7. **`status` reads what the board reads.** In `cli_status()`, for each change in the ready list,
   these are read before `needs_of()` and `column()`:
   - `in_flight`, from `run_records.landing(folder, rec["kind"])`, as the open changes already read it;
   - `put_back`;
   - `patch`;
   - `patch_amended`.

   The reading passed to `needs_of()` and `column()` carries all four. A put-back change with no
   landing in flight then prints under Building with `patching_step()`'s wait, or under Ready with
   `→ /sdlc-factory:land NNN` (`_close_line()`). A test in `tests/test_status.py` fails if a
   put-back change with a done round since, and no landing in flight, prints under Landing. R6's
   in-flight test covers the other direction.
8. **The card's row and next step.** In `board.yours()`, a card in Ready by a `done` `land_fix()`
   gets the state `fixed` and the words `Fixed in patch round <k> · land it`, with one fixed hover
   sentence in `YOURS_WHY`. It never says `fix it, then land again`. The `landing-stopped` state
   holds only while `land_fix()` is None, and a counted stopped round's row gives the round's need.
   In `next_action()`, a done round since a stop names `/sdlc-factory:land NNN` as the step at both
   stages, and only when `land_fix()` is `done`, so never while a landing is in flight.
   `PRECEDENCE` in `tests/test_board.py` holds the new pair. A test fails if a fixed card's row or
   next step still says to fix it.
9. **The docs say the new rule.** `docs/REFERENCE.md` (*The board*) no longer describes Ready as
   "nothing committed". It says three things:
   - a stopped landing's row lasts only until a patch round opened after it, and a landing in flight
     is under Landing whatever its rounds say;
   - the `Fixed in patch round 1 · land it` state, by name;
   - what happens to retired and taken seeds in a seed draft (R10–R12).

   `skills/status/SKILL.md` says a put-back change with a patch round running is under Building
   unless its landing is under way. Where `plugins/factory/README.md` lists `runs/land-step.md`'s
   lines, it names `PATCH-ROUNDS:`. The check is a `checks.md` section, *The docs name the fixed
   landing and gone seeds*. It reads each file with its lines joined, never grepping a phrase line by
   line, since `sdlc.py checks` warns on that (605).

**A seed draft whose seeds have gone**

10. **One rule says which of a draft's seeds have gone.** `run_records.seed_drafts(home, now,
    standing=None)` takes the register's standing from its caller. The standing is the open entry
    ids, plus, for each id an open change takes, that change, as `next_up()` reads `holding` (dropped
    changes left out). With a standing:
    - each card gains `gone`, one `{id, by}` per id that has left the register (`by: None`) or that
      an open change takes (`by: <change>`);
    - its `holds` is its ids that haven't gone, or `[]` when its lead has gone;
    - a card whose ids have all gone is left out.

    With no standing (a register that wasn't read), every card is kept as today, with `gone: []` and
    `holds` its ids. `run_records.py` reads no register and runs nothing. A test fails on any of five
    cases: all retired, the lead retired, one member retired, one member taken by an open change, and
    no standing.
11. **A seed that has gone holds nothing.** `seed_context()` takes the standing from its caller and
    reads no more than it does today. `next_up()` passes one built from its own reading of the
    register and `holding`. `groom --group` passes one built from its entries and their `taken_by`.
    `seed_command()` names `held by seed <lead>'s draft` only for an id in that draft's `holds`, and
    a lone lead's command names build for its draft's `holds`. `next_up()`'s `holds` and `taken_ids`
    take draft ids from `holds` alone. `tests/test_factory_seed.py` fails if a seed whose lead retired
    still reads `held by seed <lead>'s draft`, or if a lone lead's command names a retired id.
12. **The board and the factory read the same rule.**
    - `status --json`'s `next_up` gains `drafts`: each live draft's lead, mapped to its `holds` and
      `gone`. It is a new field beside the existing ones.
    - `board.state()` builds its `seed_drafts` from the standing its own `register()` reading
      already read. When that reading fails, it builds them with no standing, so a failed read hides
      no card.
    - `board.html` shows each gone id on its card, as `<id> left the register` or `<id> taken by
      <change>`, built with `textContent`.
    - `factory.py`'s `_other_folders()` takes `drafts` from the `status --json` that `_seed_items()`
      already runs. A folder whose lead has gone stands in nobody's way. A shared id counts only among
      the folder's `holds`. The lead's own folder compares its `holds` with the ids given. Where the
      JSON has no `drafts` (an older `sdlc`), the rule is today's.

    `tests/test_factory_seed.py`'s pin between `seed_command()` and `cmd_seed()`'s refusals covers
    each case in R10. A test in `tests/test_board.py` fails if a board reading with a failing
    register drops a draft's card, or if a reading whose register lists none of a draft's ids still
    shows it. The `checks.md` section *The seed card names its gone seeds* checks that `board.html`
    builds the gone line with `textContent`.
13. **Nothing is deleted.** No reading or retirement removes a seed folder. After all of a draft's
    seeds leave the register, its folder is still on disk, and `factory.py seed <lead> --discard`
    still removes it. A test in `tests/test_factory_seed.py` fails otherwise.

**The nit**

14. **`_accept_attempt()` takes the config its caller holds (2027-01-02-6).** It takes a `cfg`
    argument and reads the redaction shapes from `cfg["evidence"]`, as `cmd_gate()` does, in place
    of `evidence_redact(root)`. `cmd_accept()` and `landing.cmd_precheck()` pass the
    `load_config(root)[0]` they already read, keeping the whole table where today they keep only its
    `["machine"]`. A test in `tests/test_land_checks.py` stubs `factory._base_factory` to raise. It
    then runs `_accept_attempt()` with a config whose `[evidence] redact` names a shape, and fails if
    the attempt isn't recorded with that shape redacted.

**The gate**

15. `./check.sh` passes: ruff, the format check, the static tests, the suite and `claude plugin
    validate --strict`.

## Design

**Telling that a round came after the stop.** The stop records how many rounds came before it, not
the other way round. `patch_round.py` numbers a new round `max(patch_rounds()) + 1`, and it counts
every ask record, vouched or not. That holds on the person's path (`patch_offer()`) and on a train's
(`train --patch`). So a round numbered above the `PATCH-ROUNDS:` a stop recorded was opened after
that stop, and no clock is needed.

`_record_land()` is the one writer of `runs/land-step.md`, so the line goes there, which covers
`stop`, `eject` and the train's `stop`. This is also why a train's own round never clears the eject
that follows it: the round is open at the `patch` step when the train ejects, so its number is
already counted. A stop written afresh always counts again, so a landing that stops after the round
counts that round too, and the change goes back under Needs you (the intent's third Outcome bullet).
A record from before this change has no line. Its `patched` is None, the order can't be told, and
the change stays under Needs you, as the Constraints ask.

**A landing in flight comes first.** `put_back()` is true for any `shipped` change that has no
`Close` on the base branch and whose branch tip is the landing's commit. That includes a change in
the middle of a train that is going well. The train's own round on that change (`train --patch`,
`CAUSE: gate` or `review`) is running, or done and waiting for its amend. Meanwhile,
`runs/land-step.md` names a step of the landing's track: `patch` while the round runs, then the
steps after it. `run_records.landing()` already reads that as in flight, for the board
(`entry["in_flight"]`) and for `status`'s open changes. So `land_fix()` takes `in_flight` and
answers None while it holds. The ready list in `status` reads it too (R7). A stop is never in flight
(`LAND_STOPS` are left out), so a stop with a person's round since is still counted. A person's
round never writes `runs/land-step.md`. Only a train's does (`_record_land(root, folder, "patch")`,
line 971). If a train takes the change up again, its record names a step in flight, and the change
goes back under Landing.

**A put-back change with no recorded stop, and no landing in flight,** has no stop to count from.
The rule there comes from what a landing allows. `PATCH_LIFECYCLE["lands"]` is `(None, "done")`, so
no change reaches `shipped` with its newest round running or stopped. A running or stopped newest
round on a change with no landing in flight was therefore opened after its landing commit. A done
round could be from either side of that commit. One the landing commit took in has a vouched
`build/patch-<k>.amended` (`patch_amended()`, the rounds `land_message()` names). One done since has
none until the next landing amends it in. `run_records` gets a small pure reader for that record
(`_vouched_record()`: a file read, no git), called only for a put-back change's newest done round.

**`land_fix()`** is pure, as `needs_of()` and `column()` are. It lives in `sdlc.py`, since they are
its only callers, and the board reaches it as `sdlc.land_fix`.
- `needs_of()` asks it before adding the stop's need, and leaves that need out while a counted round
  runs or is done.
- A counted stopped round's need is the one the `test` tail already words (`patch round <k> stopped:
  <why>`). The stop branch leaves its own out, so the round's need is given once.
- For `shipped`, the early `return` gains the same need for a put-back change.
- `column()` asks it right after the stall and the ship-by-hand checks, and before the Landing rule.
  It has to come first because the Landing rule fires for every `shipped` change. A landing in
  flight isn't affected, since `land_fix()` is None for it. When the person lands again, the
  landing's first step rewrites the record to a step in flight, and once the amend is in,
  `patch_amended` turns true. Either one puts the change back under Landing.

**What `status` passes.** The open changes already carry `patch` at `test` (through
`run_records.reading()`) and `in_flight`. The ready list reads `put_back` and `patch` only after
`needs_of()` and `column()` (lines 19012–19021), and never reads `in_flight`, which is why a put-back
change never showed its round. The fix reorders that reading and adds `in_flight`, plus
`patch_amended` for a put-back change with a done round. The board's card already reads
`in_flight`, `put_back` and its patch rounds. Its `land_stop` comes from the landing track, which
now passes `patched` through from `read_land_step()`.

**The card's words.** `yours()` checks for a stopped landing first. That branch now runs only while
`land_fix()` is None. A new `fixed` branch right after it gives a Ready card `Fixed in patch round
<k> · land it`. A running round is now Building, and Building cards have no row (`WAITING`), so
`PATCHING_WHY` and the wait words no longer show on a Needs-you row. The constant stays only if
something still reads it. In `next_action()`, a new branch before the stopped-landing branch names
`/sdlc-factory:land NNN` for a `done` `land_fix()`. `patching_step()` is unchanged and comes before
both. It is still how a train's running round on a change in flight reads its wait.

**The seed drafts.** `seed_draft()` still decides from the folder alone. The register's standing is
passed into `seed_drafts()` and a small pure helper, so `run_records.py` still reads no register.
- **Where the standing comes from.** `next_up()` already holds every open entry (`inbox_entries()`,
  nits included) and the change that takes each: `holder` for ideas and bugs, `_nit_claims()` and
  `named` for nits. It builds the standing from those and hands it to `seed_context()`. It then
  returns the drafts' standing in its output, for `status --json` and the board.
- **No new read on the board.** The board's `register()` runs `next_up()` under `copy_only()`, so
  the standing comes from a reading the board already makes, with no new read and no network call.
  When that reading fails, `state()` builds the cards with no standing.
- **A lead that has gone holds nothing**, as the entry says: "a retired seed should hold no other".
  Its open members get their own commands, and its card stays, naming the lead as gone, until
  `--discard`.
- **A lead still open keeps holding its open members**, so its command and `_other_folders()` both
  compare on `holds`. `cmd_seed()` already rewrites `entry.md` with the ids given on every call, and
  the build skill's S2 drafts the intent again from it. Taking the group up again on its open ids
  therefore leaves no stale draft naming a retired seed.

**The nit.** `_accept_attempt()` gets the redaction shapes from the config its two callers already
read, so it skips the base branch read it makes today through `_base_factory()`. That is what
`cmd_gate()` does at line 8730 (`run_records.redact_shapes(cfg["evidence"])`). The base branch's
config can change during a machine-slot wait. If it does, the shapes come from the reading taken
just before, the one the machine share already uses.

## Contracts touched

- **`column()` and `needs_of()` are the one rule the board and `status` share, and read nothing
  themselves.** `land_fix()` is pure and takes every input as a field, `in_flight` included. Both
  callers read the same records into those fields, and R6's agreement tests hold the two readings
  together.
- **`run_records.py` stays pure.** The new readers only read files. The register's standing is
  passed in and never read there.
- **`seed_command()` is a copy of `factory.py`'s refusals, pinned.** Both now take the draft standing
  from `sdlc`'s one rule: `seed_command()` directly, and `_other_folders()` through `status --json`,
  which `cmd_seed()` already calls. The pin in `tests/test_factory_seed.py` is extended, not
  replaced. `factory.py` still never imports `sdlc.py`.
- **`PATCH_LIFECYCLE`'s readers each have a cell for every state.** `land_fix()` is a new reader and
  gets a row in `tests/test_patch_lifecycle.py` (R3).
- **No landing rule changes.** No landing reads `PATCH-ROUNDS:` or `land_fix()`, and what a landing
  takes, refuses or asks is as today. `_record_land()` only writes one more line on a stop. A
  landing in flight keeps today's column, needs and next step (R6).
- **Records stay readable across versions.**
  - An older reader skips unknown lines in `runs/land-step.md`: both `read_land_step()` copies and
    `read_land_stop()` pick fields by regex. So an older copy reads a new record as it does today.
  - A new reader takes an old record's missing line as "order unknown" and shows Needs you.
  - An older `sdlc` gives no `drafts` in `status --json`, and the factory then keeps today's rule.

  This is the review doc's *Two versions of the plugin's code in one run*, designed for.
- **A new rule blind to a kind already there (review doc).** The tests cover each kind R6 names:
  - `stop`, `eject`, and `--begin`'s stop (`BEGIN_AFTER`);
  - a train's own round, counted in its eject;
  - a train's own round on a change whose landing is in flight;
  - a round done before the first landing, numbered at or below `patched`;
  - a round set aside;
  - a put-back change, with a stop and without one.
- **A state an off-path end leaves that no step clears (review doc).** A fix's Ready clears on the
  next landing, when a step in flight replaces the stop or the amend writes `.amended`. A stopped
  round is cleared by the next round, as today.
- **Tier 2 rules (process doc).** No existing key, trailer or record changes meaning.
  `PATCH-ROUNDS:` is a new line in a record the plugin writes, and `drafts` a new field in `status`'s
  JSON. Both are additive. `REFERENCE.md`'s *The board* changes its wording on purpose: it said a
  stopped landing's row stays in place during a patch round, and this change reverses that.
- **Windows.** No new subprocess. `_record_land()` writes the new line through its existing
  `write_text(..., newline="\n")`.
- **Writes before a WAIT.** None added.

## Alternatives rejected

- **The round records the stop it answers.** This was the notes' suggestion.
  `run_records.patch_ask_builds()` and `factory.py`'s `read_patch_ask()` both return None on an ask
  record line they don't know. An older copy reading a new ask record would take it as unreadable
  (`unread_ask()`), and the round couldn't go on. That breaks the Constraint that an older copy still
  reads what this one writes. `runs/land-step.md`'s readers skip unknown lines, so the count goes on
  the stop.
- **Telling a mid-train change from a put-back one by the train's state file**
  (`run_records.member_state()`). `run_records.landing()` already says whether a landing is in flight,
  for both readers, from the change's own record. A second source could disagree with it, and
  `status`'s ready list would need the train's file read for every change.
- **Comparing times.** An ask record holds no time, and a file's mtime changes with a checkout or an
  amend. The round numbers already give the order.
- **A patch round deletes or rewrites the stop's record.** This is the intent's subtraction. The
  landing and the retrospective read that record, and a round that stopped would lose why the
  landing did.
- **A retirement deletes the draft folder.** This is the intent's and the notes' subtraction. The
  folder may hold a spec draft someone paid for, and only `--discard` removes it.
- **`seed_draft()` reads the register itself.** That would make `run_records.py` impure, and the
  board and `status` would read the register twice.
- **A round opened before the stop, and finished after it, counts.** It answered nothing the stop
  named, and the Constraint rules it out.
- **A done round after a stop no code fix can answer (a branch behind the base) stays Needs you.**
  The next landing checks it again either way, and names it if it still holds. A special case for
  one kind of stop is a second rule to keep in step.
- **Taking a group up again on a lead's folder that still names retired ids, with `entry.md` kept
  as it is.** It is smaller to compare on `holds` and let `cmd_seed()` rewrite `entry.md`, as it
  already does on every call. The intent is then drafted again from the entries that remain.

## Verification

- `./check.sh` exits 0: ruff and the format check clean, the static tests passing, the suite's
  summary line showing no failures and no errors, and both validates passing.
- `uv run --group dev pytest -q tests/test_patch_lifecycle.py tests/test_board.py
  tests/test_status.py tests/test_factory_seed.py tests/test_land.py tests/test_land_checks.py`
  passes. That includes the new cases for R1–R8 and R10–R14, and R6's in-flight test in both
  files.
- `uv run --quiet --script scripts/sdlc.py vet --strict` in the change's worktree prints
  `Problems: 0`.
- The landing reruns the two `checks.md` sections through `factory.py accept`, and both exit 0:
  *The docs name the fixed landing and gone seeds*, and *The seed card names its gone seeds*.
- For the person, optionally, in a scratch repo:
  - follow each entry's steps (stop a landing, then `/sdlc-factory:build NNN`; run `factory.py seed
    <id>`, then retire `<id>`), and look at `/sdlc:status` and the board while the round runs and
    again once it is done;
  - separately, look at a change while a train patches it, where it should stay under Landing.

  Nothing here needs a paid run or a remote gate (*Checks only a person runs*).

## Boundaries

- **Always:**
  - A stop is cleared only by a patch round numbered above the count it recorded, and never while
    a landing is in flight.
  - When the order is unknown, the change shows under Needs you. When the register can't be read,
    every draft card is kept.
  - Old records keep reading.
- **Ask first:** any change to what a landing takes, refuses or asks, or to the ask record's lines.
  Either would be its own decision.
- **Never:**
  - delete a stop record or a seed folder;
  - move a change whose landing is in flight out of Landing;
  - add a network call to the board or `status`;
  - add a config key, command or refusal;
  - take any nit but 2027-01-02-6.

