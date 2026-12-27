I built 635. Autopilot now runs a change's acceptance checks once, after `train --begin`, and only for the changes `--begin`'s `accept` names. A change whose checks don't pass is taken out of the train on its own, and the rest of the batch lands. The full gate (`factory.py check 635`) is green on the second run. The changes are uncommitted in the worktree.

## What changed
1. **Autopilot's landing** (`autopilot.py`). R1 and R10: `land_batch()` no longer runs `accept` before the train begins. The one check left before `land-check` is a change whose newest attempt on its build ran out of time, which is held and never run again (529 R13). After `--begin`, a new `accept_checks()` runs `accept` once in each named change's worktree, in `--begin`'s order. R2 and R3: a change that fails, runs out of time or is refused a run is held in today's words, then taken out with `train --eject`, and the rest runs `train --run`. R9: if an eject is refused, the train ends with `train --stop` and every change is held. That change's hold says `train --eject <NNN>: <why>`, and the others say `the train stopped at train --eject <NNN>: …`. R3: `train_ran()` now keeps a hold that was already given instead of replacing it with the train's own `ejected by the train` words. R4: `TRAIN_COMMANDS` gains `eject`.
2. **The eject's new fault** (`train.py`). R5: when the train names no other fault, `_accept_fault()` treats checks still due before the commit (`landing.accept_due()`) as one. The cause is `refusal`. The reason says the checks timed out, failed, or haven't passed. R6: it is recorded through `_record_left_out()`, with the way on `fix what they say, then /sdlc-factory:land <NNN>, which runs them again after its yes`. R7: the `moved_undo` rule is now one helper, `_moved_undo()`, used by both `--stop` and `--eject`. It only asks git once the undo could still be offered, which keeps the train under its git-process limit.
3. **The nit, R11.** The bring-up's way on is now one constant, `BRING_UP_WAY`. When `--begin` leaves out every change, each refusal reads `NNN-slug: reason: way on`.
4. **Docs and check, R12.** I updated `cmd_accept()`'s, `land_batch()`'s, `cmd_train()`'s and `accept_due()`'s docstrings, `docs/REFERENCE.md`'s `accept_stops` sentence, and the factory README's *Autopilot* section, which now names the new eject fault. `checks.md` holds the one acceptance check, *Autopilot's checks are said to run after --begin*.

## Tests, and proof each can fail
New tests in `tests/test_autopilot.py`: `test_land_batch_runs_the_checks_begin_names_after_it`, `test_land_batch_lands_a_far_behind_change_whose_checks_pass_after_begin`, `test_a_change_whose_checks_fail_after_begin_leaves_the_train_alone` and `test_land_batch_stops_the_train_when_an_eject_is_refused`. I rewrote `test_land_batch_skips_a_current_pass` and `test_autopilot_holds_a_check_out_of_time_and_never_reruns_it` for the new order, and updated `test_autopilot_runs_no_paid_or_unlisted_command`. The `Steps` stand-in's `--begin` reply now includes `accept`.

New tests in `tests/test_train.py`, on real scratch repos: `test_eject_takes_checks_still_due_as_the_fault` (checks failed, timed out, never ran, or passed), `test_an_ejected_brought_up_change_offers_its_bring_up_undo`, `test_a_train_whose_every_change_left_on_its_checks_ends_done` and `test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up`.

For each requirement I broke the code with Edit, saw the test fail on its assertion, put the code back and saw it pass again:
- **R1:** running `accept` over the whole batch instead of `--begin`'s list. The R1 test and the current-pass test went red, because the other change's `accept` ran.
- **R2:** reading a `PASS` as a failure. The far-behind test went red, because an eject was called.
- **R3:** putting back `held[...] =` in `train_ran()`. The fail-after-begin test went red, because the train's words replaced the hold.
- **R4:** adding a stray `--now` to the eject template. The fail-after-begin test went red on its assertion about the template.
- **R5:** swapping the "timed out" and "failed" wording. The `failed` and `timed_out` cases went red.
- **R6:** cutting the way on short. The `none` case went red on `endswith`.
- **R7:** removing `moved_undo` from the eject. The bring-up undo test went red, because `moved_undo` was missing. Before this I changed that test to read the key with `.get`, so a break fails the assertion instead of raising KeyError.
- **R8:** having the eject leave `ejected` unset. The ends-done test went red: the next step read `commit`, not `done`.
- **R9:** ignoring a refused eject. The eject-refused test went red: there was no `train --stop`.
- **R10:** removing the timed-out hold before `land-check`. The out-of-time test went red: `010` showed up in `land-check`. I had first added a check that the accepts come after `--begin`, because the rewritten test passed on the old code without it.
- **R11:** restoring the old refusal format. The couldn't-be-brought-up test went red on `endswith`.
- **R12:** shown by the acceptance check, which I ran by hand and which exits 0.

Final runs: 9 autopilot tests passed; 10 train tests passed, including the git-bound test; 3 of `test_land.py`'s `moved_undo` tests passed. `plan.md` is still its unfilled template, and nothing is left in `notes.md`.

**What the gate caught:** the first full run was red. `test_the_step_memos_change_no_step` counted 549 git processes against its limit of 547, because every eject now asked git for `moved_undo`. Asking git only when the undo could still be offered fixed it.

**Where I differed from the spec, and slips:**
- The spec's Design says to eject a failing change "at once", but R3 says all the accepts run first, then the ejects. I followed R3, since a requirement outranks the design notes.
- Early on I ran several tests with `-n 4` although `SDLC_CPUS` is 1. Every run cited below uses one core.

## Decisions
- DECISION: [default: spec] Should `moved_undo` appear on every `train --eject`, not only the new checks fault? Going ahead with every eject, unless told otherwise.
  - OPTION: every eject — it's exactly the `--stop` rule R7 asks for. A gate-faulted change `--begin` brought up now also shows the undo that `--stop` would have shown.
  - OPTION: only the checks fault — a narrower change to the output, but the two put-back paths would answer differently for the same change.
  - WHY: R7 asks for a single helper shared by `--stop` and `--eject` with the same rule, and that rule only offers the undo when it is safe.
- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 635
$ uv run --group dev pytest -q tests/test_autopilot.py -k "begin_names_after or far_behind_change_whose_checks or fail_after_begin or eject_is_refused or out_of_time or current_pass or unlisted_command or land_batch"
$ uv run --group dev pytest -q tests/test_train.py -k "checks_still_due_as_the_fault or offers_its_bring_up_undo or every_change_left_on_its_checks or couldnt_be_brought_up or every_change_has_an_unseen or checks_run_once_after_begin or step_memos_change_no_step"
$ uv run --group dev pytest -q tests/test_land.py -k moved
$ SDLC_BASE=$(git merge-base HEAD main) sh -c "! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF \"autopilot's, before its train\" && ! tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF 'and autopilot before its' && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF \"autopilot's, after its train begins\" && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'is checks still due before the commit'"
$ ! git grep -n "TRAIN_COMMANDS" -- docs README.md plugins/factory/README.md
$ ! git grep -n "and autopilot before its\|autopilot's, before its train" -- docs README.md plugins/factory
```
