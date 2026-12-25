# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d71f9553-0eed-49c1-bff7-e09e3e194a30
Task: land-review

### Call 1

Command:
    ls .sdlc/work/575-remote-runs-when-it-pays .sdlc/work/575-remote-runs-when-it-pays/build; cat .sdlc/work/575-remote-runs-when-it-pays/intent.md; git diff e0e6250c0eba5ef33f7af59083c2b5b89a40564e...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    9 +
     .../runs/spec-draft.md                             |  268 ++
     .../runs/spec-questions.md                         |   40 +
     .../runs/spec-writer.sessions                      |    1 +
     .../work/575-remote-runs-when-it-pays/runs/step.md |    6 +
     .sdlc/work/575-remote-runs-when-it-pays/spec.md    |  268 ++
     docs/CONTRIBUTING.md                               |    8 +
     docs/REFERENCE.md                                  |   35 +-
     plugins/factory/README.md                          |   28 +-
     plugins/factory/scripts/factory.py                 |  179 +-
     plugins/factory/scripts/machine_pool.py            |   21 +-
     tests/remote_gate.py                               |   31 +
     tests/test_factory_gate.py                         |  295 +++
     tests/test_machine.py                              |  129 +
     tests/test_remote_gate.py                          |   52 +
     55 files changed, 4887 insertions(+), 44 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/575-remote-runs-when-it-pays/.sdlc/work/575-remote-runs-when-it-pays && cat checks.md build/land-1.md build/land-1.gate.md | head -120; git diff e0e6250c0eba5ef33f7af59083c2b5b89a40564e...HEAD -- ../../config.toml ../../SDLC.md | head -80
Exit: 0
Output:
    +++ b/.sdlc/config.toml
    @@ -7,11 +7,13 @@
     check = "./check.sh"
     # A factory build round's gate: the same steps, leaving out the slow scratch-repo tests of
     # test_train.py, test_land.py and test_retro.py unless the round touches their code
    -# (tests/round_gate.py). Each `*_remote` below is tried first, on GitHub Actions on the private
    -# gate mirror the clone's `git config gate.mirror` names: the lint, the format check and pytest
    -# there, across four shards, and the validates here, holding one agent slot while it waits. With
    -# no mirror set, or a remote that can't run, it exits 75 (tests/remote_gate.py) and the factory
    -# runs its local command here, on a gate's share: `round_remote` falls back to `round_check`.
    +# (tests/round_gate.py). Each `*_remote` below is tried first when it pays (575: not when the
    +# step's own past runs here in under twice the remote's measured overhead), on GitHub Actions on
    +# the private gate mirror the clone's `git config gate.mirror` names: the lint, the format check
    +# and pytest there, across four shards, and the validates here, holding one agent slot while it
    +# waits. With no mirror set, or a remote that can't run, it exits 75 (tests/remote_gate.py) and
    +# the factory runs its local command here, on a gate's share: `round_remote` falls back to
    +# `round_check`.
     round_check = "./check.sh --round"
     round_remote = "./check.sh --round --remote"
     # A landing's gate, tried first on the mirror (572): the whole of pytest there, nothing left out;

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/575-remote-runs-when-it-pays && sed -n '/^REMOTE_PAIRS = {/,/^}/p' plugins/factory/scripts/factory.py; grep -n '^REMOTE_PAYS' plugins/factory/scripts/factory.py; git diff --stat e0e6250c0eba5ef33f7af59083c2b5b89a40564e...HEAD -- scripts/sdlc.py defaults; grep -c 'first when it pays; exit 75' docs/REFERENCE.md; for s in 'runs first wherever `round_check` would when it pays' 'Each remote runs first only when it pays' 'without it the remote has no overhead figure and always runs first'; do tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF "$s"; done; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'A remote runs first only when it pays (575)'; tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -cF 'Each remote runs first only when it pays (575)'; tr -s '[:space:]' ' ' < .sdlc/SDLC.md | grep -cF 'Each remote runs first only when it pays (575)'; grep -cF 'tried first when it pays' .sdlc/config.toml; tr -s '[:space:]' ' ' < tests/remote_gate.py | grep -cF 'it prints `SDLC-REMOTE-CHECK: <seconds>` once'; tr -s '[:space:]' ' ' < tests/remote_gate.py | grep -cF 'runs each remote first only when it pays'; git grep -nE '(accept_remote|remote_factor|remote_threshold|remote_pays) *=' -- '*.toml' docs plugins/factory/README.md | head
Exit: 0
Output:
    REMOTE_PAIRS = {
        "round": ("round_remote", "round_check"),
        "land": ("land_remote", "check"),
        "bisect": ("bisect_remote", "bisect_check"),
    }
    7072:REMOTE_PAYS = 2
    3
    1
    1
    1
    1
    1
    1
    1
    1
    1

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/575-remote-runs-when-it-pays && SDLC_CPUS=2 uv run --quiet --group dev pytest -q -n 2 tests/test_remote_gate.py tests/test_factory_gate.py -k "pay or remote or weigh" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 59%]
    .................................................                        [100%]
    121 passed in 23.81s

