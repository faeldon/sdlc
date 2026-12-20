# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 709fb77b-eabe-4c12-9f64-893cc22de862
Task: land-review

### Call 1

Command:
    git diff be3fb1c022ab6608e1522b17a141ff9fe4b2cccb...HEAD --stat && ls .sdlc/work/496-deploy-test-sigkill-on-windows
Exit: 0
Output:
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   5 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  29 +++
     .../runs/machine-waits.jsonl                       |  17 ++
     .../runs/owed.md                                   |   5 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../runs/step.md                                   |   6 +
     tests/test_deploy.py                               |   8 +-
     25 files changed, 700 insertions(+), 2 deletions(-)
    build
    decision.md
    findings.md
    intent.md
    reviews
    runs

### Call 2

Command:
    git diff be3fb1c022ab6608e1522b17a141ff9fe4b2cccb...HEAD -- tests/test_deploy.py; sed -n 1,76p .sdlc/work/496-deploy-test-sigkill-on-windows/intent.md
Exit: 0
Output:
    ## Constraints

    - No change to `scripts/sdlc.py` or `scripts/closing.py`.
    - The test stays `portable`, with both cases.

    ## Open questions

    None.

    ## Approach

    In `test_the_deploy_starts_in_a_group_of_its_own`, beside the `killpg` patch, also patch
    `signal.SIGKILL` with `raising=False` (a stand-in value, such as `9`), so the `posix` case reaches
    the recorder on a platform without it. `_kill_group()` imports `signal` inside the function, so
    patching the module's attribute reaches it, and `monkeypatch.undo()` puts it back (removes it on
    Windows). Assert, in the `posix` case, that the recorded signal is that value, so the test still
    says which signal is sent. Prove it can fail on macOS by removing `SIGKILL` from `signal` in a
    throwaway run with the patch left out (`monkeypatch.delattr(signal, "SIGKILL")`), which must raise
    as Windows does; with the patch in, it passes.

### Call 3

Command:
    uv run --group dev pytest tests/test_deploy.py::test_the_deploy_starts_in_a_group_of_its_own -q -p no:xdist
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 11.87s

