# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8e3a5dcb-ff37-4151-8916-2b781fc94cd0
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/697-worktree-flag-and-schedule-weighed; ls .sdlc/work/697-worktree-flag-and-schedule-weighed; cat .sdlc/work/697-worktree-flag-and-schedule-weighed/intent.md; cat .sdlc/work/697-worktree-flag-and-schedule-weighed/spec.md 2>/dev/null | head -80; cat .sdlc/work/697-worktree-flag-and-schedule-weighed/checks.md; git diff 5e00ec14483fc2a3bc77e3e6ae467c7182e0e384...HEAD --stat; ls .sdlc/work/697-worktree-flag-and-schedule-weighed/build
Exit: 0
Output:
     .../runs/machine-waits.jsonl                       |   3 +
     .../runs/marshal-1.checked.md                      |   5 +
     .../runs/marshal-1.md                              |  10 +
     .../runs/marshal.sessions                          |   1 +
     .../runs/owed.md                                   |   5 +
     .../runs/ready-waits.jsonl                         |   2 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../runs/step.md                                   |   7 +
     docs/FEATURES.md                                   |   4 +-
     docs/REFERENCE.md                                  |  15 +-
     plugins/factory/README.md                          |  14 +
     33 files changed, 1375 insertions(+), 3 deletions(-)
    land-accept.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/697-worktree-flag-and-schedule-weighed; git diff 5e00ec14483fc2a3bc77e3e6ae467c7182e0e384...HEAD -- docs plugins; grep -n '^## Verdict' .sdlc/work/697-worktree-flag-and-schedule-weighed/evaluation.md; cat .sdlc/work/697-worktree-flag-and-schedule-weighed/build/round-1.gate.md .sdlc/work/697-worktree-flag-and-schedule-weighed/notes.md; uv run --quiet --script scripts/sdlc.py overlaps 2>&1 | head -5
Exit: 0
Stages: 2 0
Output:
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 311.3s, ended 2026-12-30T16:32:48Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    # Notes

    > Seeds the evaluation proposes, each an unticked line for the landing to file.

    ## Seeds

    - [x] [bug] A change's worktree may be removed by Claude Code's worktree sweep: `_add_worktree()` makes it under `.claude/worktrees/` with `git worktree add` and no `--lock`, where the sweep looks, and the docs don't say whether the sweep's
    - [x] [idea] `sdlc.py new`, `checkout` and the factory's `open-seed` never read `.worktreeinclude`, the file Claude Code copies named ignored files into a worktree from, so a host that has one must say the same again in `commands.worktree_s
    - [x] [idea] Resume a begun autopilot run on a local timer: a loop whose process ends (its session closed, the machine restarted) waits for the person's `autopilot --run`, while its hours count on from `started`. `--run` needs no session an
    usage: sdlc.py [-h]
                   {status,new,checkout,vet,ship,next,undone,bugs,entries,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,pull-base,resolve,close,
                   ...
    sdlc.py: error: argument cmd: invalid choice: 'overlaps' (choose from status, new, checkout, vet, ship, next, undone, bugs, entries, inbox-commit, intake, closes, preflight, mark-triaged, needs-info, next-entry, nits, groups, checks, findin

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/697-worktree-flag-and-schedule-weighed; sed -n 163,185p .sdlc/work/697-worktree-flag-and-schedule-weighed/evaluation.md; git status --short | head
Exit: 0
Stages: 0 0
Output:
    `.worktreeinclude`, unread.

    ## Verdict: autopilot

    **Keep.** Autopilot keeps running here, behind its one yes. A routine runs from a fresh clone
    without the factory's plugins, its state, its worktrees or its records, can't ask the person, and
    lands on a `claude/` branch, so nothing of autopilot could move into one. The timer, the one thing
    `/schedule` adds, fits only resuming a begun run, and a local one fits that better; proposed in
    `notes.md` for after a run lands. Two runs here, $8.72 and $23.76, opened seven changes and landed
    none.

    Markers set in `docs/FEATURES.md`, each `keep`: `flag:--worktree` on the `worktree` entry and
    `command:schedule` on the `/sdlc-factory:autopilot` entry.
     M .sdlc/work/697-worktree-flag-and-schedule-weighed/build/land-accept.md
     M .sdlc/work/697-worktree-flag-and-schedule-weighed/runs/land-step.md
     M .sdlc/work/697-worktree-flag-and-schedule-weighed/runs/machine-use.jsonl
     M .sdlc/work/697-worktree-flag-and-schedule-weighed/runs/machine-waits.jsonl
     M .sdlc/work/697-worktree-flag-and-schedule-weighed/runs/session-start.jsonl
    ?? .sdlc/work/697-worktree-flag-and-schedule-weighed/runs/land-times.jsonl
    ?? .sdlc/work/697-worktree-flag-and-schedule-weighed/runs/reviewer-behaviour.sessions

