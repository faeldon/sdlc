# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3614c0c4-8403-43b1-a420-d034c26f6f70
Task: review

### Call 1

Command:
    ls .sdlc/work/338-holding-module .sdlc/work/338-holding-module/build; cat .sdlc/work/338-holding-module/intent.md | head -80
Exit: 0
Output:
      the same text, wherever it now lives.
    - **Moves O6:** a change to a hold reads one module and one test file, so its review checks what
      it changes, not a 10,000-line file.

    ## Affected

    - **Area:** the factory's script layout
    - **Files & components:** `plugins/factory/scripts/factory.py`, a new
      `plugins/factory/scripts/holding.py`, `tests/test_modules.py`, `tests/test_factory.py`, a new
      `tests/test_holding.py`, `tests/factory_helpers.py` if a helper moves, `AGENTS.md` and
      `plugins/factory/README.md` where they name where the code lives
    - **Downstream:** `start`, `hold`, `fresh`, `seed`, `open-seed`, the landing's release report,
      autopilot, the board and `status` (which read `runs/held.md` through core's copies)
    - **Contracts:** modules loaded by path, never imported, bound as `factory.<name>`
      (`tests/test_modules.py`); `factory.py` never imports `sdlc.py`; core's pinned copies of
      `factory.py`'s records and regexes; the scripts run on Windows (no top-level platform import)

    ## Constraints

    - No behaviour changes: a pure move, plus the loader and the docstrings.

### Call 2

Command:
    cat .sdlc/work/338-holding-module/spec.md | head -90; cat .sdlc/work/338-holding-module/build/round-1.gate.md | head -30; cat .sdlc/work/338-holding-module/checks.md 2>&1 | head
Exit: 0
Output:
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    [31m[bat error][0m: '.sdlc/work/338-holding-module/checks.md': No such file or directory (os error 2)

### Call 3

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py hold --help; echo "exit $?"
Exit: 0
Output:
    usage: factory.py hold [-h] [--on ON] [--approves {build,spec}] [--run RUN]
                           [--release] [--wait]
                           id

    positional arguments:
      id

    options:
      -h, --help            show this help message and exit
      --on ON               the changes it waits on, by number: 288,290
      --approves {build,spec}
                            the hold's answer approved this run: it starts once
                            what it waits on lands
      --run RUN             the digest of the run start showed (its hold.run)
      --release             spend an approving hold on its run, once nothing waits
                            and nothing changed
      --wait                wait until nothing the hold waits on is open, then
                            print start's released
    exit 0

### Call 4

Command:
    uv run --group dev pytest -q -n auto tests/test_holding.py tests/test_modules.py -k "hold or holding or modules or line_between" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 33%]
    ........................................................................ [ 66%]
    ........................................................................ [ 99%]
    .                                                                        [100%]
    217 passed in 24.81s

### Call 5

Command:
    ls tests/test_factory.py tests/test_holding.py plugins/factory/scripts/holding.py; grep -c "^def \(waits_on\|cmd_hold\|held_record\)" plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py; wc -l plugins/factory/scripts/factory.py
Exit: 0
Output:
    ls: tests/test_factory.py: No such file or directory
    plugins/factory/scripts/holding.py
    tests/test_holding.py
    plugins/factory/scripts/holding.py:3
    plugins/factory/scripts/factory.py:0
       10044 plugins/factory/scripts/factory.py

