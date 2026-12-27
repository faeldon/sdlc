# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fb7e25e7-d13f-4cae-b8b9-4476d64aad50
Task: land-review

### Call 1

Command:
    cd .sdlc/work/630-bg-sessions-as-measured && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; ls build; cat build/round-*.gate.md | head -30; git diff --stat bbe95352c7d891248c01e1fb6ea5ace9e223e563...HEAD
Exit: 0
Output:
     .sdlc/work/630-bg-sessions-as-measured/intent.md   |  87 ++++++++++
     .../reviews/round-1/code.md                        |  18 ++
     .../reviews/round-1/docs.md                        |  10 ++
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../630-bg-sessions-as-measured/runs/costs.jsonl   |   6 +
     .../630-bg-sessions-as-measured/runs/land-step.md  |   6 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  26 +++
     .../630-bg-sessions-as-measured/runs/mend-causes   |   1 +
     .sdlc/work/630-bg-sessions-as-measured/runs/mended |   1 +
     .../work/630-bg-sessions-as-measured/runs/owed.md  |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   4 +
     .../630-bg-sessions-as-measured/runs/spike.jsonl   |   1 +
     .../work/630-bg-sessions-as-measured/runs/step.md  |   7 +
     plugins/factory/README.md                          |  14 +-
     36 files changed, 748 insertions(+), 3 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/630-bg-sessions-as-measured; git diff bbe95352c7d891248c01e1fb6ea5ace9e223e563...HEAD -- plugins/factory/README.md; cat .sdlc/work/630-bg-sessions-as-measured/decisions.md; grep -n 'flag:--bg' docs/FEATURES.md; ls .sdlc/work/630-bg-sessions-as-measured/build/round-1.gate.md && head -5 .sdlc/work/630-bg-sessions-as-measured/build/patch-1.gate.md
Exit: 0
Output:
    +transcript only once `claude stop` runs, the session sitting idle or done with a live process
    +until then. On a short prompt asking for a one-word reply, in the same checkout on the same model,
    +a `--bg` session read 26% more input tokens and cost 7.6% more than `claude -p`, a single sample,
    +in which the working directory moved the cost more than `--bg` did. The spike's session ran in the
    +directory it was started in, with no worktree of its own; `claude rm` deletes a session's worktree
    +when it has one. The guards around the call (the records ledger, the `HEAD` stop, the machine's
    +slots, the busy lock) have no counterpart either way.

     **What each agent is told** for each step is text in `plugins/factory/prompts/`, one file per task
     (`build.md`, `review.md`, `land-review.md` …) and `common.md` for what several share. Each file's
    # Decisions

    - [x] R1 (person, patch): in plugins/factory/README.md change "On a one-word prompt" to "On a short prompt asking for a one-word reply"; nothing else
    83:- **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (unevaluated), `cli:agents` (keep), `cli:stop` (keep), `flag:--bg` (keep
    .sdlc/work/630-bg-sessions-as-measured/build/round-1.gate.md
    GATE: PASS

    ## Attempt 1

    Verdict: PASS

