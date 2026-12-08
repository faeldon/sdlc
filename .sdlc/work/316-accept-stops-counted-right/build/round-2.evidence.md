# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 32cfebf5-2241-4886-a4f3-f23038705cc0
Task: rework

### Call 1

Command:
    sed -n 1666,1674p docs/REFERENCE.md
Exit: 0
Output:
    once though every change in the prefix names it, with `per_change`; `base_moves`, each change's last
    `MOVES:` (a train change's is its train's: the moves seen while landing, not a train total), with
    `per_change` and the changes with any; `accept_stops`, the attempts in `build/land-accept.md` a
    person ran (at the landing's Step 3, or behind a train's `accept` stop), each a stop for the
    person, with `per_change` and the changes with any (an attempt run unasked isn't counted: the
    build's `precheck`'s, run or held, marked `By: precheck`; the train loop's, on a change as stacked,
    `By: train`; autopilot's, before its train, `By: autopilot`); and `conflicts`, the landing's resolved conflicts (`landing`) and the files ship's `conflicts.md`
    names (`ship`). `depth`: the runs whose last `runs/step.md` says `DEPTH: full` or `light`, with
    `share`, full over both; a run never lightens, so its last reading is its deepest, and a run from

### Call 2

Command:
    ls tests | grep -iE "doc|reference|feature"
Exit: 0
Output:
    test_factory_docs.py
    test_feature_map.py

### Call 3

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ................................................                         [100%]
    48 passed in 5.19s

