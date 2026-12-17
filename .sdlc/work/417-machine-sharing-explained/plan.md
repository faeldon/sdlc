# Plan

> A Tier 1 docs change whose Approach touches more than a couple of files, so it gets a plan.

## Files to change

- `plugins/factory/MACHINE.md`, new: the explainer, in the intent's Outcome order (the model, the
  admission path, the queue, reading what you see, worked cases, tuning), each part pointing back
  to the README bullet or REFERENCE.md section that states its rule.
- `plugins/factory/README.md`: one link to it, in the *One machine budget* bullet.
- `docs/REFERENCE.md`: one link to it, in *The machine's share: `SDLC_CPUS`*.
- No doc list or test enumerates the factory's top-level docs (`tests/test_feature_map.py` reads
  only its skills; `docs/FEATURES.md` names only the README), so there's nothing else to add.

Sources it explains, read before writing: `step_weight()`, `fit_weight()`, `measured_cores()`,
`machine_slots()`, `_cpu_busy()`, `_waiting_cores()`, `_slots_text()`, `_use_text()`,
`_place_line()` and `SLOT_WAIT`/`COMMAND_WAIT` in `factory.py`; `machine_use()`, `CAUSE_WORDS`
and `print_status()` in `sdlc.py`; `machineLine()`, `machineWait()` and `gateQueue()` in
`scripts/board.html`.

## Work order

1. Write `MACHINE.md`, quoting each message as the code prints it today.
2. Add the two links.
3. An acceptance check that every function `MACHINE.md` names as `name()` is defined in the
   factory's or the core's scripts, and that both contract docs link to it.

## Tests

No suite test: no code changes. `checks.md` holds the acceptance checks (the file and its links
exist; every `name()` it cites is defined), which only a deliberate revert or rename could fail.

## Rollback

`git revert` undoes all of it: nothing is written outside the tree.
