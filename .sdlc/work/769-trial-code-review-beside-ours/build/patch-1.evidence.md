# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 68237fef-942e-4e0b-8b16-28d00ee90100
Task: patch

### Call 1

Command:
    grep -n "change_figures\|never counted\|nothing found\|find nothing" tests/test_trial.py plugins/factory/README.md docs/FEATURES.md .sdlc/work/769-trial-code-review-beside-ours/spec.md | head; ls .sdlc/work/769-trial-code-review-beside-ours/build/
Exit: 0
Output:
    tests/test_trial.py:1025:    invocation; a record of another identity is an earlier trial's, never counted or summed."""
    plugins/factory/README.md:444:  <value>; <paths>)`), never counted against the agents' cap; each nit its agents weighed to
    .sdlc/work/769-trial-code-review-beside-ours/spec.md:121:R15. The trial's identity is the hash of `TRIAL_CHANGES`, `TRIAL_SPEND`, `TRIAL_KEEP_AT` (5), `TRIAL_SAMPLE` (40), `TRIAL_DISAGREE` (8 of 40), `TRIAL_MODELS`, `TRIAL_EFFORT` and `/cod
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.finished
    round-1.gate.md
    round-1.md
    round-1.panel.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.finished
    round-2.gate.md
    round-2.md

### Call 2

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_a_round_where_neither_reviewer_finds_anything_counts 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '101-clean', 'where': 'landed', 'commit': '04182c43107c3d7cd930f747e67148f5302b6bda', 'record': {'taken': '2f7acd26179d966a', 'left': None, 'identity': '2f7acd26179d966a', 'failed': [], ...}, ...}
    E       assert 'unsettled' == 'counted'
    E
    E         - counted

### Call 3

Command:
    uv run --group dev pytest -q -n 4 tests/test_trial.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ........................                                                 [100%]
    24 passed in 5.12s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_a_round_where_neither_reviewer_finds_anything_counts 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '101-clean', 'where': 'landed', 'commit': '5a092bc8d863a82307669dfe02ce8c5cb3a2b458', 'record': {'taken': '2f7acd26179d966a', 'left': None, 'identity': '2f7acd26179d966a', 'failed': [], ...}, ...}
    E       assert 'unsettled' == 'counted'
    E

### Call 5

Command:
    uv run --group dev pytest -q tests/test_trial.py::test_a_round_where_neither_reviewer_finds_anything_counts 2>&1 | tail -1; grep -rn "arbiter answer reads with every mark\|counts once its\|counted once" plugins/factory/README.md docs/ plugins/factory/scripts/trial.py | head
Exit: 0
Stages: 0 0
Output:
    1 passed in 0.25s
    plugins/factory/README.md:520:  `Waited:` stand, so its time, already the builder's, is counted once. It satisfies a
    plugins/factory/scripts/trial.py:65:while a `Drop` record still holds its folder. A change counts once its taken round's arbiter answer
    plugins/factory/scripts/trial.py:411:    taken round's arbiter answer reads with every mark, or once filed with nothing pooled, which

### Call 6

Command:
    grep -n "counted\b\|counts once\|30 counted" plugins/factory/README.md | grep -i trial | head; grep -n "\`trial\`" docs/FEATURES.md | head -3
Exit: 0
Stages: 0 0
Output:
    1056:  itself after 30 counted changes or $150 of its own spend. `factory.py trial` shows each
    94:- **`trial`**: a temporary trial of Claude Code's `/code-review` beside the factory's code reviewer, on while the base branch's `.sdlc/factory.toml` sets `[trial] code-review = true`: a change's first full review round, never autopilot's
    122:- **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds it, reviewers chec

### Call 7

Command:
    uv run --group dev ruff check plugins/factory/scripts/trial.py tests/test_trial.py && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q -n 4 tests/test_trial.py tests/test_modules.py 2>&1 | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 769 > /tmp/check-769.log 2>&1; echo "exit $?"; grep -E "FAILED|Remote gate|Validation" /tmp/check-769.log | tail -6
Exit: 0
Stages: 0 0
Output:
    E501 Line too long (110 > 100)
      --> plugins/factory/scripts/trial.py:67:101
       |
    65 | while a `Drop` record still holds its folder. A change counts once its taken round's arbiter answer
    66 | reads with every mark, or once its record is filed with nothing pooled, which owes no answer (D8:
    67 | neither reviewer found anything). The trial's identity (`IDENTITY`) hashes the rule's numbers, the models, the
       |                                                                                                     ^^^^^^^^^^
    68 | effort and `/code-review`'s invocation, so a change to any starts the count again; a record or cost
    69 | row of another identity is an earlier trial's, never counted or summed. `factory.py trial` prints
       |

    Found 1 error.
    exit 1
    Remote gate run 52866764248 dispatched
    Remote gate passed: run 52866764248
    ✔ Validation passed
    ✔ Validation passed

### Call 8

Command:
    sed -n 62,74p plugins/factory/scripts/trial.py; uv run --group dev ruff check plugins/factory/scripts/trial.py tests/test_trial.py && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q -n 4 tests/test_trial.py tests/test_modules.py 2>&1 | tail -1
Exit: 1
Stages: 1
Output:
    neither reviewer found anything). The trial's identity (`IDENTITY`) hashes the rule's numbers, the
    models, the effort and `/code-review`'s invocation, so a change to any starts the count again; a
    record or cost row of another identity is an earlier trial's, never counted or summed. `factory.py trial` prints
    the report (`report()`), its result only once `TRIAL_CHANGES` count (`result()`, called only from
    `cmd_trial()`), and `--sample` a blind, stable sample (`sample()`). Nothing reads the result to
    change a reviewer, a model or a panel: the person decides what stays.

    The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
    E501 Line too long (112 > 100)
      --> plugins/factory/scripts/trial.py:69:101
       |
    67 | neither reviewer found anything). The trial's identity (`IDENTITY`) hashes the rule's numbers, the
    68 | models, the effort and `/code-review`'s invocation, so a change to any starts the count again; a
    69 | record or cost row of another identity is an earlier trial's, never counted or summed. `factory.py trial` prints
       |                                                                                                     ^^^^^^^^^^^^
    70 | the report (`report()`), its result only once `TRIAL_CHANGES` count (`result()`, called only from
    71 | `cmd_trial()`), and `--sample` a blind, stable sample (`sample()`). Nothing reads the result to
       |

    Found 1 error.

### Call 9

Command:
    uv run --group dev ruff check plugins/factory/scripts/trial.py tests/test_trial.py && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q -n 4 tests/test_trial.py tests/test_modules.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    579 files already formatted
    264 passed in 13.43s

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 769 > /tmp/check-769.log 2>&1; echo "exit $?"; grep -E "FAILED|Remote gate|Validation" /tmp/check-769.log | tail -6
Exit: 0
Stages: 0 0
Output:
    exit 0
    Remote gate run 52870543279 dispatched
    Remote gate passed: run 52870543279
    ✔ Validation passed
    ✔ Validation passed

