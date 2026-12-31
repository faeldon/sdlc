# Build report: 764, round 1

All five bugs are fixed, each with a test that failed on the old code. The full gate (`factory.py check 764`) is green, and the work is left uncommitted.

## What changed

1. **Checks edited after the landing question (2026-12-31-22).**
   - `land-check --asking` now records each change's `checks_sha` in the record of what it showed. It hashes the file before it reads the checks the question shows. `read_shown()` still reads an older entry that has no hash.
   - `train --begin` compares the hash before any branch moves, as it already does for the skills' cases.
   - A change begun `--by person` whose `checks.md` doesn't match what was shown is left out, with `/sdlc-factory:land <NNN>` as its way on. That covers a check added, edited or removed since, and an entry with no hash. A change with no checks needs no record.
   - A batch begun `--by auto` leaves out a change whose checks haven't passed as they now stand.
   - Autopilot's landings and changes the marshal adds keep their current rules.
   - The rule is `checks_unshown()` in `train.py`, its only caller, as `test_modules` requires.
2. **The approver's reply on changed checks (2026-12-31-20).** `agent --task land-checks` now records its reply in the ledger before writing it, as the marshal's reply already is. `checks_clearance()` treats a reply the ledger doesn't vouch for as missing, so the approver is asked again.
3. **`grep -rf/etc/passwd` (2026-12-31-21).** For `grep` and `ugrep`, `read_only_command()` now checks the path after every `f` in a joined short option, with or without `=`. `grep -rn word src` still passes.
4. **A line break in a file name (2026-12-31-19).**
   - `patch`, and a patch round a train opens, refuse an untracked name holding any character `str.splitlines()` breaks on. The refusal shows the name with the break escaped, says to rename, remove or ignore it, and nothing is written.
   - A vouched ask record that won't read is now a named stop from `patch-verdicts` and a refusal from `gate --patch` (the new `factory.unread_ask()`), not a `KeyError`. Recording the stop ends the round, so the next `patch` opens round 2 with nothing deleted by hand.
5. **The dropped error in the final report (2026-12-31-23).** The loop's final JSON now holds `released_problem` (`<change>: <why>`, joined by `; `), whether the landing finished or stopped. With no problem, the key is absent. The land skill already said to report it as worded; now it receives it.

**Older tests.** Their begin helpers (`train_driver.drive_train`, `train_helpers._begin`, `land_helpers._train`) began `--by person` without asking the question first. They now ask it (`ask_first()`), as the land skill does. Six tests that began a train directly got the same `_asked()` call. I kept the strict rule because a person's begin always follows a question that gets recorded: a clear batch lands `--by auto`, and `land.auto` off is itself a signal.

**Docs.** I updated the factory README in three places: the train's acceptance-check rule, `released_problem`, and the patch ask record. I also updated the land skill's line on what `left_out` names. A `git grep` across `README.md`, `docs/` and the factory README and skills turned up nothing else restating these keys.

## Proving each test can fail

Each requirement's code was broken with an Edit, its test run by name and seen red on its assertion, then the code put back and the test run green again:
- **Person rule:** with `checks_unshown`'s person branch returning `None`, the `differ_from_what_was_shown` cases went red (`[] == ['001-aa']`). Without the `shas` passed to `write_shown`, the `unchanged` case went red (`None == <sha>`).
- **Auto rule:** with the auto branch returning `None`, `test_a_batch_that_approves_itself_leaves_out_checks_not_passed[unpassed]` went red.
- **Approver's reply:** without the vouched check in `checks_clearance`, `test_a_harmless_reply_the_script_didnt_write_clears_nothing` went red. Without `land-checks` in the vouched filing, `test_changed_read_only_checks_go_to_the_approver` went red (exit 1, not done).
- **grep:** without the joined-`f` line, `test_read_only_command[grep -rf/etc/passwd x…]`, `[grep -rf../x x…]` and `[ugrep -rf/etc/passwd x…]` went red.
- **Line-break names:** with `cmd_patch`'s refusal disabled, and separately `open_train_round`'s, `test_patch_refuses_an_untracked_name_holding_a_line_break` went red (`0 == 1`, then `{…} is None`).
- **Unreadable ask record:** with `patch_verdicts`'s guard removed, and separately the `gate --patch` guard, `test_an_unreadable_ask_record_is_a_stop_that_names_it` went red on the bug's own `KeyError: 1`.
- **`released_problem`:** without the append, `test_the_loops_end_carries_each_closes_released_problem` went red (`None == "002-bb: …"`).

Two tests first went red on a `KeyError` from their own indexing. I changed them to use `.get` so they fail on the assertion. The proof edits are all gone: `grep "if False"` finds nothing.

## Left in `notes.md`

- **A `\r` in a file name is read as `\n`.** `factory._git_z()` reads git's output in text mode. The new refusal still catches such a name but shows `\n`, and every other caller of `_git_z()` gets the wrong path. Because of this, the end-to-end test covers `\n` and `\u2028`, and `\r` is tested on the helper directly.
- **One older test fails inside an agent's session.** `test_a_put_back_change_takes_its_patch_into_its_landing_commit` calls `monkeypatch.undo()`, which brings back the agent-session marker, so its `--by person` begin is refused. With the marker unset it passes. This predates 764.

- FINDING: `factory._git_z()` reads a `\r` in a path as `\n` (text mode), whatever its docstring says; 764's refusal still catches such a name, but every other caller of `_git_z()` gets the wrong path.

No `plan.md`. No decisions raised.

- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_train_loop.py -k read_only_command`: 6 failed before the fix, then 124 passed.
- `uv run --group dev pytest -q tests/test_patch_round.py -k "line_break or unreadable_ask"`: 4 failed on the old code (`KeyError: 1`, `0 == 1`). After the fix, 3 passed with `every_break` included, and `unreadable_ask` passed.
- `uv run --group dev pytest -q tests/test_train_loop.py -k released_problem`: 2 failed, then 2 passed.
- `uv run --group dev pytest -q tests/test_train_loop.py -k "differ_from_what_was_shown or approves_itself_leaves"`: 6 failed on the old code, then 7 passed.
- Named run over all the new and changed tests: 139 passed.
- `uv run --group dev pytest -q -n 1` over the train, land, patch-round, modules and autopilot test files: 1442 passed, 1 skipped, 1 failed. The failure is the put-back test above; it passes with `SDLC_FACTORY_AGENT_SESSION` unset (`env -u … pytest`, 1 passed).
- `uv run --group dev ruff check .`: all checks passed. `ruff format --check .`: 545 files already formatted.
- `factory.py check 764`: green, ending in `✔ Validation passed`. A second run said the code had already passed an earlier check and ran nothing.
