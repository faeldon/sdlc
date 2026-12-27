I built 638 and left it uncommitted. I reran every command the script refused, each on its own and unpiped, and all are green. Nothing has been edited since the full `check` passed, so that run still stands as the round's gate.

Two things to know first:

- **Remote gate budget:** the gate mirror's Actions budget runs out today, 2026-12-27. The gate says raising it by about $163 would last to the month's reset on 2027-01-01. Until then, gates will run on this machine.
- **A different record than the Approach named:** for the running builder I used a record the factory already writes, not a new `STEP:` record, as the intent allows when one exists. Since 629, every `agent` session writes a record beside its busy lock in the git common dir, giving its role, task, round and start time, and only while that lock is held. Reading it means a killed session shows nothing at once, instead of a 3-hour deadline as a mend has. It also leaves `runs/step.md` alone, so there is nothing to put back when a session fails, and a later pause doesn't record `AFTER: decided`, which `AT` couldn't place (the same bug again). The cost is one new field: `--task decided` now adds the decision it answers (`decided`) to that record.

## Slices

1. **A decide after a mend.** `board.py` gets a `_role_at(role, round)` helper, shared by `_progress()` and `_mend_progress()`, so the two can't drift. A paused step after `mend` now sits where the mended role sits: the builder at `build` in round 1 and `rework` after, the arbiter and approver at their own steps, a reviewer at `review`. Its round comes from `built` when `ROUND:` is empty. To know the role, `factory.py`'s `_record_step()` now keeps the mend's `ROLE:` when it writes a pause over it; a record with no role, like the one in bug #637, is read as the builder's.
2. **A builder acting on an answer.**
   - `run_records.py` now holds the session record's file pattern (`SESSION_GLOB`), and the factory reads it from there, since `test_no_record_reader_is_defined_twice` refuses two definitions. It also has a reader, `read_answer()`, for a `decided` or `direct` builder.
   - `sdlc.py`'s `answer_running()` reads that record only while its busy lock is held, and `answer_words()` gives the wording `status` and the board share.
   - The board shows the builder's step as current, labelled `decided D12` or `directed`, with its elapsed time. The card's `next` reads "the factory's builder is acting on your answer to D12: wait for it" ("on your direction" for a direction).
   - `status` marks the change `answering, ` and adds the same `→` line.
   - No other card or `next` changes, and `needs_of()` and `column()` needed no change: the answered line is already ticked, so the card was already under Building.

## Tests (`tests/test_board.py`, `tests/test_factory_agent.py`)

- `test_a_decide_after_a_mend_is_paused_where_the_mended_role_sits`: five cases (no role, builder round 2, arbiter, code, approver). Each now gets a track, paused at the right step, with its round set.
- `test_a_decide_after_a_build_shows_as_before`: a decide after a build is unchanged.
- `test_a_pause_after_a_mend_keeps_the_mended_role`: the role survives a pause and a second pause; a pause after `review` records no role.
- `test_a_builder_acting_on_an_answer_is_current_on_the_card`: `decided` and `direct` show as current, with elapsed time, Building, and the new `next`. Once the lock is free the card is paused as before.
- `test_a_session_on_another_task_is_no_answer`: a running review session changes nothing.
- `test_status_says_a_builder_is_acting_on_an_answer`: the `status` line.
- `test_the_session_record_names_are_the_factorys`: there is one definition of the pattern, the factory's file names match it, and both tasks are builder resumes.
- `test_a_decided_session_record_names_its_decision`: the factory's record carries `decided`, and `read_answer()` reads it.
- `test_status_records_only_gain_keys` now expects the new `answering` key.

Every new test failed on today's code before the fix.

## Prove it can fail

Each break was a small Edit, put back with Edit and the test rerun green. No breaks are left in the tree.
- **Pause after mend placed by role:** with the `after == "mend"` branch turned off, all five cases failed on "a decide after a mend lost its track".
- **Role kept over a pause:** with the carry turned off, the role test failed: `('decide', 'mend', None) != (…, 'arbiter')`.
- **Running answer's track:** with `_answer_progress` skipped, the card test failed: the step was `paused`/`build`, not `current`/`decided D12`.
- **Running answer's `next`:** with that branch turned off, it failed: "the factory is building it: wait for its decision".
- **`status` line:** with that branch turned off, the `status` test failed on the missing `→` line.
- **Session record carries `decided`:** with the field removed, the test failed on `('decided', None) != ('decided', 'D1')`.

## Named runs

- The 13 tests above and the existing step-track, mend and pause tests: 27 passed.
- `test_a_decided_session_record_names_its_decision`: 1 passed. The run the script found exiting 1 was the deliberate break above; the code is restored and it passes.
- `test_board.py`, `test_factory_agent.py`, `test_factory_stop.py`, `test_stalled.py`, `test_modules.py` and `test_factory_sweep.py` together: 1148 passed, 87 skipped.
- `ruff check` and `ruff format --check`: clean.

## The lists the docs restate

I searched with `git grep -n "session record\|sdlc-factory-session"` and `git grep -n "mending the\|mend_running" -- docs README.md`, and updated:
- the factory README's `stop` paragraph, with the record's new fields;
- its *What sdlc reads and writes of the factory's* list, with a new bullet for this record;
- `docs/REFERENCE.md`, the `status` paragraph, with the `answering` line;
- `board.py`'s docstring.

There is no `plan.md` and nothing in `notes.md`. I wrote no `SKIP REVIEW:` line, since the behaviour changes.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_board.py -k "decide_after or pause_after_a_mend or acting_on or another_task_is_no or session_record_names or mended or mend_step or step_track or upgrade_pauses"
$ uv run --group dev pytest -q tests/test_factory_agent.py -k "session_record_names_its"
$ uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_factory_agent.py tests/test_factory_stop.py tests/test_stalled.py tests/test_modules.py tests/test_factory_sweep.py
$ uv run --group dev ruff check scripts plugins tests
$ uv run --group dev ruff format --check scripts plugins tests
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 638
```
