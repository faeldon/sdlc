# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 92990de1-faec-4c9e-9327-dc67aafb9c96
Task: patch-review

### Call 1

Command:
    git diff 7e4ec840799d2dfa179328ca4b4b58b00b329bed --stat && git diff 7e4ec840799d2dfa179328ca4b4b58b00b329bed -- .sdlc/deprecations.toml scripts/closing.py tests/test_deploy.py; cat .sdlc/work/488-deploy-reports-facts-only/build/patch-1.md | head -60
Exit: 0
Output:
    **Runs:**
    - the D4 test alone: 1 passed
    - `test_deploy.py` and `test_deprecations.py`: 76 passed
    - ruff check and format on the patched files: clean
    - `accept 488`: both checks pass
    - full gate: ruff clean, 7379 passed, 69 skipped, both plugins validate

    - BUILT: D2: the `older-deploy-record` shim in `.sdlc/deprecations.toml` has `remove_in = "2.1.0"`
    - BUILT: D4: `_step_deploy()` reads the deploy entry again under `_main_lock()` before it writes `started`, and runs nothing (`ran: false`, "another close started its deploy") when it is gone, no longer `deploying`, or already started
    - FINDING: This change is meant to ship as `impact: major`, so the next release from 2.0.0 is 3.0.0. A shim with `remove_in = "2.1.0"` is due in any release at or past 2.1.0, so `/sdlc:release` will refuse that release until `older_deploy()

    ## Evidence

    ```
    $ uv run --group dev pytest -q tests/test_deploy.py::test_a_deploy_another_close_started_in_the_gap_is_never_run
    $ uv run --group dev pytest -q tests/test_deploy.py tests/test_deprecations.py
    $ uv run --group dev ruff check scripts/closing.py tests/test_deploy.py && uv run --group dev ruff format --check scripts/closing.py tests/test_deploy.py
    $ uv run --quiet --script scripts/sdlc.py accept 488
    $ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 488
    ```

### Call 2

Command:
    uv run --group dev pytest -q -n 1 tests/test_deploy.py tests/test_deprecations.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 94%]
    ....                                                                     [100%]
    76 passed in 22.99s

### Call 3

Command:
    ls .sdlc/work/488-deploy-reports-facts-only/ .sdlc/work/488-deploy-reports-facts-only/build; git status --short | head
Exit: 0
Output:
    land-accept.md
    patch-1.ask.md
    patch-1.evidence.md
    patch-1.gate.md
    patch-1.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
     M .sdlc/deprecations.toml
     M AGENTS.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/autopilot/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.html

