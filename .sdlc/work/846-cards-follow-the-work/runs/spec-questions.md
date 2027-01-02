
**What changed in this revision**

- While a landing is in flight, `land_fix()` answers None (R3). The board passes the `in_flight` it
  already reads. `status`'s ready list now reads `run_records.landing()` for each change, where
  before it read it only for the open changes (R7).
- R6's table gains a column for a landing in flight. A dedicated test in `tests/test_board.py` and
  `tests/test_status.py` covers a change in a live train at `shipped`, with `put_back` true, and the
  train's own round running, or done and not yet amended. It fails unless both readings say Landing
  and no next step says to land it.
- R5, R8, R9, the Design, the Contracts, Alternatives rejected, Verification and Boundaries now say
  the same. My first draft claimed a put-back change couldn't have a landing in flight while a round
  ran. That was wrong, and it is gone.

**Resolved from the code**

- *How is a round known to have been opened after the stop?* By number. A new round is always
  `max(patch_rounds()) + 1` (`patch_round.py`, lines 317 and 949), so the stop records the highest
  round at that moment (`PATCH-ROUNDS:`, R1). I didn't take the notes' suggestion that the round
  record the stop instead. The ask record's two readers refuse a line they don't know
  (`read_patch_ask()`, `patch_ask_builds()`), which would break an older copy.
- *Does a set-aside round leave the stop as it was?* Yes. `aside` counts as no round (R3). A train
  sets a round aside only in the middle of a landing, inside its own paired rounds, and a landing in
  flight is now Landing anyway.
- *A done round after a stop a code fix can't answer?* Ready, naming the landing (R6, and
  Alternatives rejected), since the next landing checks it again. It's your call if you'd rather such
  a stop keep asking for you. That would need a list of the stops a round can't answer.
- *Ready's "nothing committed".* It now reads "built and checked, waiting for its landing", which
  covers a put-back change that is committed on its branch (R9).
- *Does a seed taken up by `/sdlc:intent` leave the same card?* Yes. Only `open-seed` writes
  `opened` (`factory.py`, line 16038; `sdlc.py` never does), so the same rule covers it: a seed an
  open change takes counts as gone, with `by` naming the change (R10).
- *A put-back change with no recorded stop.* The rule is whether the newest done round has a vouched
  `.amended` record. A landing can't reach `shipped` with a running or stopped newest round, and a
  landing in flight is now left out. That leaves only `done` to tell apart.
- `status` read `put_back` and `patch` for the ready list only after `needs_of()` and `column()`,
  which is why a put-back change's stopped round was never named. R7 reorders that reading.

**Left for you**

- **A put-back change with no recorded stop may still show under Landing.** When `train --stop` puts
  back a change it has no `pre` for, it writes no new record (`train.py`, line 3018). The change's
  `runs/land-step.md` then keeps whatever step the landing last wrote. If that step is on the
  landing's track (`wait`, `stack`, …), `run_records.landing()` reads it as in flight. The new guard
  then keeps the change under Landing, as today, whatever its rounds say. I couldn't tell from the
  code how often that happens. Making `train --stop` record a stop there would change a landing
  rule, so it is out of scope here. Say if you want it as a follow-up.
- **A stopped round's need replaces the stopped landing's.** I chose a single need, `patch round <k>
  stopped: <why>`, over showing both, since the round is what's yours now. Say if you want both.
- **A draft whose lead has gone** keeps its card, naming the lead as gone, and holds none of its open
  seeds, which then get their own `/sdlc-factory:build <id>`. The old card stays beside any new draft
  until `--discard`. The other choice is to have the lead-less draft keep holding its open seeds and
  name `--discard` as the way on.
- **Not taken from the notes:** having a retirement's report name the seed folder and its `--discard`
  command. The intent doesn't ask for it, and it would touch the register's retirement path, which
  this change otherwise leaves alone.
- **Disagreement with the notes:** none with the intent. I didn't take the notes' proposed
  round-side record, for the reason given above.

**Nits**

- Taken: 2027-01-02-6, "pass the held `cfg` to `_accept_attempt()`", as R14. It costs `S`, and the
  design edits `plugins/factory/scripts/factory.py`. Its theme (factory-records) isn't this change's,
  so it comes in on cost alone. Say if you'd rather it waited.
- Left: none. It was the only nit offered.

**Unread:** the notes name no image, and no file outside the repo. I read every path they cite in
this checkout.
