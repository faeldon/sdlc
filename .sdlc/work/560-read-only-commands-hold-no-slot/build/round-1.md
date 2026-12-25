A Bash call that only reads inside the checkout now runs at once under `command-run`, taking no machine slot. Every other call holds its slot as before. All the tests I ran by name pass on the final code. I didn't run the whole suite, since the gate does.

## Slices
1. **The rule and its use (R1, R2, R5, R6, R7).** `tool_command()` pulls the agent's command out of Claude Code's script, and `slot_free()` judges it. `cmd_command_run()` logs the call first, then sends a slot-free read to `_run_unheld()`. The audit's note now says the missed calls "ran outside the command wrapper".
2. **Paths (R4).** They are judged from the working directory, which must be the checkout or inside it.
3. **`sed -n` by line number, and `ls` (R3, R9).** `landing.py` is unedited.
4. **Docs and `checks.md` (R10).** I also corrected docstrings in `machine_pool.py` and `run_records.py` that said every command takes a slot.

## Broken runs
I broke the code for R1 to R5, R7 and R9 one place at a time in a scratch copy, since deleted. R6 I broke in the tree with Edit and put back. Each test failed on its assertion.

- **R1:** slot-free reads never let through; `test_a_slot_free_read_never_enters_the_pool` and `test_a_slot_free_read_runs_with_the_agents_room_full` went red.
- **R2:** the list's answer ignored, then the split's refusal ignored; `test_a_call_off_the_list_holds_its_slot` went red both times.
- **R3:**
  - `test_any_other_sed_or_ls_holds_its_slot` went red with each of these: any `sed` script accepted, a partial match accepted, `-n` not required, options after the script allowed, and paths unjudged.
  - `test_sed_by_line_number_and_ls_are_slot_free` went red with `ls` dropped.
- **R4:**
  - `test_a_read_from_outside_the_checkout_holds_its_slot` went red with the working directory unchecked.
  - `test_paths_are_judged_from_where_the_command_runs` went red with paths judged from the root, absolute paths not rewritten, and `..` let through.
- **R5:** the script's shape, its last file, the `#` rule and the error path each broken; `test_a_script_that_cant_be_read_for_certain_holds_its_slot`, `test_a_comment_holds_its_slot` and `test_an_error_while_judging_holds_the_slot` went red.
- **R6:** exit forced to 0 and the session marker dropped; `test_a_slot_free_read_comes_through_as_the_bare_command` and `test_a_slot_free_reads_environment` went red. The second also went red in the scratch copy with the wrong `SDLC_CPUS` and with a held weight told.
- **R7:** slot-free reads left out of the log; `test_the_audit_counts_a_slot_free_read` went red. With the note's old words back, `test_an_unheld_command_turns_command_slots_off` did.
- **R8:** no broken run, since it adds no behaviour. The existing hold, wait, share and use-row tests pass unchanged.
- **R9:** `ls`, then `sed`, added to the landing's list; `test_read_only_command` went red each time.
- **R10:** proved by the `checks.md` section, so no broken run.

## Tests run
- **Machine, unrun and module tests:** 721 passed.
- **`test_read_only_command` in `tests/test_train.py`:** 94 passed.
- **Docs, feature map and nothing-local tests:** 275 passed.
- **An earlier, wider run:** it included all of `tests/test_train.py` and `tests/test_factory_agent.py`, with 1,596 passed and 1 failed. The failure was `test_the_line_between_script_and_module_holds[landing]`, fixed as below and green since.

## Changes to `plan.md`
`tests/test_modules.py` joined the files to change. It lists which `landing.py` functions `factory.py` may call, so I added the three `slot_free()` uses. The spec didn't foresee this.

## Worth knowing
- The rule holds when in doubt, so some harmless reads still queue: `sed -n '$p'`, a call ending in `;` or a blank line, and an absolute path inside an option (`--file=/…`).
- `landing.py`'s docstring says anything `factory.py` also calls stays in `factory.py`. The test's named list already had exceptions and now has three more. I left the docstring alone because R9 keeps that file unedited.

`notes.md` has nothing from this build, and I raised no decisions.

I searched the docs, scripts and tests for the old wording; the last command below shows none left.

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_machine.py tests/test_unrun.py tests/test_modules.py
$ uv run --group dev pytest -q tests/test_train.py -k test_read_only_command
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests -k "docs or reference or readme or docstring or feature_map or nothing_local"
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ grep -q slot-free plugins/factory/README.md && grep -q slot-free plugins/factory/MACHINE.md && grep -q slot-free docs/REFERENCE.md && grep -q slot-free docs/FEATURES.md
$ git diff --quiet HEAD -- plugins/factory/scripts/landing.py
$ ! git grep -n -i "each Bash call adds\|without its slot\|without taking their slot\|log of held calls" -- docs plugins scripts tests README.md AGENTS.md
```

The gate's one failure is fixed. `test_a_slot_free_reads_environment`, a test I added in `tests/test_machine.py`, asked for the `capfd` fixture and never used it, and `test_no_test_takes_a_fixture_it_never_uses` refuses that. I dropped the argument; nothing else changed.

- **Tests:** the suite-shape tests, the one that failed included, and the slot-free tests all pass (29 passed). `ruff check` and the format check are clean. I didn't rerun the whole suite; the gate had 8,722 passing and only this one failing.
- **Broken runs:** the fix changes only a test's arguments, not what it asserts, so the ones I reported earlier still stand. I didn't repeat them.
- **`plan.md` and `notes.md`:** unchanged by this fix.
- **Delays you may see:** my test and lint commands were refused for memory four times each before they ran. The factory said the memory was held outside it, so the next gate may wait too.

I raised no decisions.

## Evidence

```
$ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_machine.py -k "suite_shape or slot_free"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
```
