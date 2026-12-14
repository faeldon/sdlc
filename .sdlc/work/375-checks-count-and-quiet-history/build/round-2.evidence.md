# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 78f80b63-8457-4d5e-b799-3c8bea4e48e4
Task: rework

### Call 1

Command:
    sed -n 316,323p docs/REFERENCE.md
Exit: 0
Output:
    strip, and its ticket says why it waits.

    Those weights are a ceiling and a fallback. A step whose kind has history is admitted by
    **measured fit**: every measured block adds the cores it used to
    `sdlc-factory-machine-history.jsonl` in the git common dir, and a step with 5 runs of its step and
    level there takes only the slots the 90th percentile of its last 20 needs (never more than its
    fixed weight), and starts once those cores fit under the usable cores beside the other live
    steps, reading the load average (and on Linux CPU pressure) with no subprocess. A gate admitted

### Call 2

Command:
    grep -rln "REFERENCE.md" tests/ | tr '\n' ' '
Exit: 0
Output:
    tests/test_factory_docs.py tests/test_release.py tests/test_host_cases.py tests/test_metrics.py tests/test_retro.py tests/test_findings.py tests/test_holding.py tests/test_skills.py tests/test_nits.py tests/test_surface.py tests/test_module

### Call 3

Command:
    grep -rn "every measured block" tests/ ; uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_docs.py tests/test_defaults.py tests/test_feature_map.py tests/test_surface.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 34%]
    ........................................................................ [ 69%]
    ...............................................................          [100%]
    207 passed in 29.92s

