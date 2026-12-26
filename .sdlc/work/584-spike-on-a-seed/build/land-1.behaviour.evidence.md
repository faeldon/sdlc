# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b122bc26-969d-4e00-b555-af39815365dc
Task: land-review

### Call 1

Command:
    ls .sdlc/work/584-spike-on-a-seed .sdlc/work/584-spike-on-a-seed/build; cat .sdlc/work/584-spike-on-a-seed/intent.md; git diff f758489e5695c54a57ca5dd8a8ebdd55a3168ee5...HEAD --stat
Exit: 0
Output:
     .sdlc/work/584-spike-on-a-seed/runs/step.md        |    6 +
     .sdlc/work/584-spike-on-a-seed/spec.md             |  363 +++
     AGENTS.md                                          |   44 +-
     docs/FEATURES.md                                   |    3 +-
     docs/PROCESS.md                                    |    3 +
     docs/REFERENCE.md                                  |   16 +-
     guide/process.md                                   |    4 +-
     plugins/factory/README.md                          |   44 +-
     plugins/factory/scripts/factory.py                 |  532 +++-
     plugins/factory/skills/spike/SKILL.md              |  160 +
     scripts/closing.py                                 |   11 +-
     scripts/metrics.py                                 |  119 +-
     scripts/retro.py                                   |    2 +
     scripts/run_records.py                             |   31 +
     scripts/sdlc.py                                    |   34 +
     tests/test_factory_seed.py                         |   60 +
     tests/test_factory_spike.py                        |  694 ++++
     tests/test_metrics.py                              |  161 +
     tests/test_skills.py                               |    9 +-
     68 files changed, 7766 insertions(+), 51 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/584-spike-on-a-seed/.sdlc/work/584-spike-on-a-seed && cat checks.md build/land-1.md build/land-1.evidence.md reviews/round-1/behaviour.md; grep -n "spike" -i /dev/null; sed -n 1,80p spec.md
Exit: 0
Output:
    R4. `factory.py spike <id> --begin` refuses and writes nothing in each of these cases, each naming
    its way on (one parametrised test):
    - the id isn't a register id;
    - the checkout isn't the main one on the base branch (`_location_refusals()`);
    - the id isn't an open seed;
    - an open change takes the seed (naming `stage: spike` on that change);
    - a seed folder under `.sdlc/reports/seeds/` holds the id (naming `seed <lead> --discard` or
      the build in progress);
    - the base branch's register is on GitHub issues;
    - it runs inside a factory agent's session (`SDLC_FACTORY_AGENT_SESSION`);
    - it runs under a live autopilot run (`autopilot_running()`).

    R5. Otherwise `--begin` makes the worktree `.claude/worktrees/spike-<id>` on a new branch
    `sdlc-spike/<id>` from the base branch's tip. It writes `.sdlc/reports/spikes/<id>/state.json`
    (seed, worktree, branch, base commit, `started` in UTC) and prints: the worktree and branch, the
    base commit, the entry's text, the filed notes' path and whether they exist, the command that runs
    the suite (R7), and the heading the end will append under. A rerun while the spike is `open`
    makes nothing and prints the same, with `resumed: true`. A test makes a spike in a scratch repo
    and fails if the branch's tip isn't the base's or if a rerun adds a worktree or branch.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/584-spike-on-a-seed && grep -nE '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/README.md; grep -n 'runs/spike.jsonl\|runs/ejections.jsonl' plugins/factory/README.md | head; cat .sdlc/work/584-spike-on-a-seed/build/land-accept.md | head -20; SDLC_CPUS=2 uv run --group dev pytest tests/test_factory_spike.py tests/test_skills.py -q -n 2 2>&1 | tail -5
Exit: 0
Output:
    Build: 4548a85fc5bcb5bc
    By: precheck

    - held: The spike is documented: `set -e readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) reference=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) guide=$(tr -s '[:space:]' ' ' < guide/process.md) agents=$(tr -s '[:space:]' ' ' < A

    ## Attempt 2

    Verdict: PASS
    Build: 2a8756053dd00d04

    - The spike is documented: exit 0, passed
        (no output)

    ## Attempt 3

    ........................................................................ [ 71%]
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    .....................................................                    [100%]
    701 passed in 18.00s

