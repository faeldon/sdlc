# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2d9bdfec-722f-4ca2-a12f-429ee191d951
Task: land-review

### Call 1

Command:
    ls .sdlc/work/338-holding-module .sdlc/work/338-holding-module/build; git diff --stat 62449782a5e6bfea7880dacd5da9d50f85e7e951...HEAD
Exit: 0
Output:
     .../338-holding-module/runs/reviewer-code.sessions |    1 +
     .../338-holding-module/runs/reviewer-docs.sessions |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../338-holding-module/runs/reviewer-test.sessions |    1 +
     .sdlc/work/338-holding-module/runs/spec-draft.md   |  172 +++
     .../work/338-holding-module/runs/spec-questions.md |   12 +
     .../338-holding-module/runs/spec-writer.sessions   |    1 +
     .sdlc/work/338-holding-module/runs/step.md         |    6 +
     .sdlc/work/338-holding-module/spec.md              |  172 +++
     AGENTS.md                                          |    4 +-
     plugins/factory/README.md                          |    5 +
     plugins/factory/scripts/factory.py                 |  830 +----------
     plugins/factory/scripts/holding.py                 |  844 +++++++++++
     plugins/factory/scripts/landing.py                 |   14 +-
     tests/test_factory_seed.py                         |   14 +-
     tests/{test_factory.py => test_holding.py}         |  103 +-
     tests/test_land.py                                 |    2 +-
     tests/test_modules.py                              |  138 +-
     tests/test_windows.py                              |    1 +
     43 files changed, 3619 insertions(+), 867 deletions(-)

### Call 2

Command:
    ls .sdlc/work/338-holding-module/checks.md; head -40 .sdlc/work/338-holding-module/build/round-1.gate.md
Exit: 0
Output:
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
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
          ❯ agents: sdlc:ux

        Hosts not read for: hooks (1), skills (17)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

### Call 3

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py hold --help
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

### Call 4

Command:
    uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_holding.py -k "holding or hold or modules" 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 33%]
    ........................................................................ [ 66%]
    ........................................................................ [ 99%]
    .                                                                        [100%]
    217 passed in 7.22s

### Call 5

Command:
    git show 62449782a5e6bfea7880dacd5da9d50f85e7e951:plugins/factory/scripts/factory.py | wc -l; wc -l plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py
Exit: 0
Output:
       10802
       10044 plugins/factory/scripts/factory.py
         844 plugins/factory/scripts/holding.py
       10888 total

