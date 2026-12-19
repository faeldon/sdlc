## Build report: 456, round 1 rework

I addressed the kept change and both security nits. The full check passes: 7017 passed, 85 skipped, with ruff and plugin validation clean. Nothing is committed.

### The kept change

- KEPT test C1: I added R7's named test, `test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself`. It covers the two parts of `unbuilt_signals()` that had no test:
  - **An answer the build doesn't follow:** the signal is exactly `answers the build doesn't follow: D1: /sdlc-factory:build 001 builds them`, of kind `unbuilt`, and the batch is not clear. A later round's `- BUILT: D1` clears it.
  - **A patch round that stopped:** with its ask and stop records in place, the signal is `patch round 1 stopped: red: /sdlc-factory:build 001 again`, of kind `unbuilt`, and the batch is not clear.

  The other two parts already had tests: kept landing lines in `test_land_check_signals_or_excludes_a_kept_change`, and a carried fix in `test_patch_round.py`. The new test passed on its first run because the code came before it, so I never saw it fail.

### The nits

- **`read_patch_ask()` now reads only a record with exactly one `BASE-TREE:` line.** A second one, or none, makes the record unreadable. The test, added to `test_patch_records_what_the_round_is_sent_and_nothing_else`, failed first, then passed. The kept-change test wrote a record with no `BASE-TREE:` line, so I gave it one.
- **Every path the landing stages is now a literal path, never a pattern git expands.** One helper, `_stage()` in landing.py, runs `git --literal-pathspecs add -- …`. That covers the nit's two functions, `_amend_patch()` and `_amend_record()`, and the five other staging calls in landing.py, so none is left without it.
  - The put-back test now records every `git add` the landing makes and requires the flag; it failed first on the old call `('add', '--', '.sdlc/work/001-bb', 'bb.txt')`, then passed.
  - Today the stray-path checks around both functions already stop a glob from reaching anything extra, so this guards rather than fixes a live bug.

### Housekeeping

- `plan.md` has a "Round 1's review" item covering all three.
- `notes.md`: nothing left.
- One check-along-the-way run used two test workers while my share is one core. The runs I cite below used no extra workers.

No new decisions this round.

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 456
$ uv run --group dev pytest -q tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_patch_round.py::test_patch_records_what_the_round_is_sent_and_nothing_else tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit
```
