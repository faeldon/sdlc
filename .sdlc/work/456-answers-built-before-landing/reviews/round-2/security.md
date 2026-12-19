VERDICT: PASS

- FINDING: D5 (hold autopilot's landing on any `unbuilt` signal) is not built yet. The person decided it at 12:46, after round 2's build report was written at 12:45, so the builder never saw the answer. `autopilot.py`'s `land_batch()` still only weighs an `unbuilt` signal (3) against the run's risk budget and does not hold the change. This change's own `unbuilt_answers()` will list D5 as an answer the build doesn't follow, so the landing won't pass itself without the person seeing it. Still, D5 needs a further round or a patch round before autopilot respects it.
- NIT: plugins/factory/scripts/factory.py: `patch_asks(root, folder)[k]` in `_gate_step`, `patch_verdicts` and `_patch_task` can raise `KeyError` on a vouched but unreadable ask record {robustness S low}

## Notes

**The kept change was made.** `tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself` now exists. It covers the first bullet of `unbuilt_signals()`: an answer the build doesn't follow gives exactly that signal, of kind `unbuilt`, and the batch is not clear; a later round's `- BUILT: D1` clears it. It also covers the fourth bullet: a stopped patch round gives the `patch round 1 stopped: …` signal, also `unbuilt`, and the batch is not clear.

**Both nits handed to the builder were made.**
- **One `BASE-TREE:` line.** `read_patch_ask()` now returns None for a record with no `BASE-TREE:` line or with two. This closes round 1's Medium attack: a crafted untracked file name with `\nBASE-TREE: <sha>` in it can no longer move the base. It can now only make the record unreadable.
- **Literal paths when staging.** Every `git add` in `landing.py` goes through the new `_stage()`, which runs `git --literal-pathspecs add -- …`. That covers `_amend_record()`, `_amend_patch()`, the entries record, `COUNTER` and the close records. `_git_class()` doesn't recognise the leading `--literal-pathspecs`, so it treats the call as `write`. That is the safe default: the memo is emptied before the call, so the call can't serve stale reads.
- **One leftover, not exploitable.** `_amend_patch()`'s `ls-files -z -- *paths` still reads the paths as pathspecs. It is harmless, because it only grows the `tracked` set used to filter `paths`. The list that gets staged is still a subset of the diff's own paths, staged as literal paths.

**Still true from round 1 (Medium, not raised as CHANGE):**
- **The `KeyError` nit (re-raised above).** `cmd_patch()` still writes `UNTRACKED:` lines without refusing a name that holds a newline. The round-2 rule, that a record needs exactly one `BASE-TREE:` line, makes more records unreadable than before. So the three `patch_asks(...)[k]` lookups crash in more cases, but the crash only takes down that one local command.
- **Fix for it:** refuse any untracked path holding `\n` in `cmd_patch()`, as `_patch_command` already does, and use `.get(k)` with a refusal at the three call sites.
- **A running patch round gives no landing signal.** `unbuilt_signals()` still flags only a `stopped` patch round. The fix is unchanged: give a `running` round a signal too, or have `land-check` exclude it.

**What I checked and ran**
- Read `decisions.md` (D1–D6), my round-1 review, `verified.md`, the round-2 gate record (`./check.sh --round`, `Scope: round`, PASS) and the round-2 build report. Compared the file times of `decisions.md` and `build/round-2.md`.
- Read `read_patch_ask()`, `patch_asks()`, `patch_state()`, `unbuilt_answers()`, the three `patch_asks(...)[k]` call sites, `cmd_patch()`'s untracked listing, `_git_class()`, `landing.py`'s `_stage()`, `_amend_record()`, `_amend_patch()` and `unbuilt_signals()`, and `autopilot.py`'s `land_batch()` and `RISK_WEIGHTS`.
- Ran, with no extra workers (`SDLC_CPUS=1`): `uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_an_unbuilt_answer_is_a_signal_and_the_batch_never_passes_itself tests/test_patch_round.py::test_patch_records_what_the_round_is_sent_and_nothing_else tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit`, which printed `3 passed`. My echo of the exit status used bash's `PIPESTATUS`, which zsh doesn't set, so the cited run shows no exit code. I did not run the gate.
