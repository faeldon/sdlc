I added a test for each of the four kept changes, and each went red when I broke the code it covers. Writing the second one turned up a real gap in R8, now fixed. The full check (`factory.py check 614`) passed after the last edit. Nothing is committed.

## The kept changes
- **C1:** `test_a_set_aside_round_is_refused_unless_the_reading_named_it` covers both guards on `train --aside`.
  - **No `patch-aside` reading:** while both paired rounds are still running, `train --aside` on the upper change is refused. No `build/patch-1.aside.md` is written, HEAD and `git status` are unchanged, and the round stays `running`.
  - **Under autopilot:** I recorded the aside in the state as the reading would, and patched `autopilot_running` to True. Both `cmd_train(aside=…)` and `_train_aside()` called directly are refused with `NO_PATCH_AUTOPILOT`. Calling `_train_aside()` directly is what covers its own guard, since `_train_command` refuses first.
- **C2:** `test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop` checks, just after the upper round is set aside:
  - `_patch_halt()` passes as it stands, and halts naming `patch-1` once `TRAIN_PATCHES` is 1, so the set-aside round counts towards the cap.
  - Round 1 is not in `patch_unamended()`.
  - `_round_diffs()` returns `([], None)`: nothing is carried on a put-back.
  - `_round_step()` returns None, never `eject`.
  - After `train --stop` the round is still `aside`, not stopped.
- **C3:** `test_a_round_paired_below_is_gated_at_the_tip` now also opens an unpaired train round on the same red. It asserts that round's `missing` includes `test`, and that the paired round's `missing` is the same list (`code`, `test`, `docs`).
- **C4:** `test_a_red_tip_after_a_pair_with_none_of_its_lines_takes_todays_path` covers R9's "takes today's path". The upper round's builder adds `bad-c.txt`, so after both amends the tip is red with `FAIL bad-c.txt`, a line the `FAULT` never quoted. The marshal is asked a second time about the fault, the tip is bisected, and only then is a round opened on 003.

## The R8 gap C2 turned up
A set-aside round read as ready to run again (`patch`) while the lower round was not yet amended in. `_round_step()` only checked that the stack was consistent, and the stack is consistent before the lower is amended. The run order was still right, because the pair step happens to take the lower's `patch-end` first. But R8 says the new round opens "on the lower round amended in", so the aside branch now also waits until the lower change's newest train round is amended. Its docstring says so.

## Breaking the code
- C1, missing reading: an absent `aside` read as `[]` → `code 0`, and an aside record was written.
- C1, autopilot: `autopilot_running` dropped from `_train_aside()`'s guard → the direct call set the round aside (`code 0`).
- C2, cap: set-aside rounds left out of the cap count → `_patch_halt` returned None.
- C2, carry: `_round_diffs()` given every train round → "patch round 1's done record names no tree…".
- C2, stop: `aside` read as `stopped` in `_round_step()` → `eject`.
- C2, new guard: before it existed, this same test failed on `{'next': 'patch', 'aside': True, …}`.
- C3: `test` dropped from a paired round's reviewers → `['code', 'docs'] != ['code', 'test', 'docs']`.
- C4: `_pair_rerun()`'s evidence check skipped → only one marshal fault call ("asked about the new red").

All restored; I checked the diff for leftovers.

## Tests run
- The 614 tests in `test_train.py`: 23 passed.
- `test_patch_round.py`, `test_patch_lifecycle.py`, `test_train_lifecycle.py`, `test_modules.py`: 311 passed.
- ruff check and ruff format --check: clean.

The gate mirror warned that its Actions budget runs out today (2026-12-27); after that, remote gates fall back to running on this machine.

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 614
$ uv run --quiet --group dev ruff format --check .
```
