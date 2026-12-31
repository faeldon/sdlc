I've fixed the kept change and the nit. `--cancel` no longer says "nothing cancelled" when its own cancel is what ended the run. The full `check` passed, and I edited no code after it.

**The kept change and the nit.** Both are the same bug, reached two ways: a parked loop reads the cancel file, or a `--resume` starts a `--run` that reads it. Either one ends the run while `--cancel` is still retrying the lock, and the retry then found the run ended and said `nothing cancelled`. Now, when the ended run's reason is the cancel's own, `said` is `run <id> is cancelled: its loop read the cancel and ended it` (`CANCEL_DONE`). A run that ended for another reason keeps `nothing cancelled: run <id> had ended (<reason>)`. The JSON keys and the `state` value are unchanged.

The cancel's reason string is now one constant, `CANCELLED_REASON`, used by `end_reason()`, by `--resume`'s line for a waiting cancel, and by this comparison.

**Test.** `test_a_cancel_a_loop_read_meanwhile_says_the_run_is_cancelled` has a loop end the run as cancelled while `--cancel` retries, then checks the new `said` and that "nothing cancelled" isn't in it. I proved it can fail by flipping the comparison from `==` to `!=`. The test went red on its assertion (`said` came back as `nothing cancelled: … (cancelled by autopilot --cancel)`), then green once restored.

No decisions raised, nothing in `notes.md`. No docs restate the wording: `git grep` for `nothing cancelled` and `CANCEL_ENDED` finds only `autopilot.py`.

- UNTESTABLE: none

## Evidence

- `pytest tests/test_autopilot.py::test_a_cancel_a_loop_read_meanwhile_says_the_run_is_cancelled`: failed on the missing `CANCEL_DONE` before the code, failed on its assertion with the comparison flipped, and passed once restored.
- `pytest -q tests/test_autopilot.py -k "cancel or resume"`: 27 passed. `-k cancel` after restoring: 14 passed.
- `ruff check` and `ruff format --check` on `plugins` and `tests`: clean.
- `git grep -n "nothing cancelled\|CANCEL_ENDED" -- docs plugins README.md`: only `autopilot.py`.
- `factory.py check 786`: `Remote gate passed: run 52900252126`, `✔ Validation passed`.
