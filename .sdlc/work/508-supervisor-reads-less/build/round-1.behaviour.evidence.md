# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d8dc1d2a-6188-4c84-b861-e569d065b910
Task: review

### Call 1

Command:
    ls .sdlc/work/508-supervisor-reads-less .sdlc/work/508-supervisor-reads-less/build; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1) | tail -20
Exit: 0
Output:
    round-1.gate.md
    round-1.md
     AGENTS.md                             |   4 +-
     docs/FEATURES.md                      |   2 +-
     docs/REFERENCE.md                     |   6 +-
     plugins/factory/README.md             |   2 +-
     plugins/factory/hooks/hooks.json      |   2 +-
     plugins/factory/prompts/orienting.md  | 136 +++----
     plugins/factory/scripts/factory.py    |  26 +-
     plugins/factory/skills/build/SKILL.md | 724 ++++------------------------------
     plugins/factory/skills/land/SKILL.md  | 120 +-----
     scripts/retro.py                      |  44 ++-
     skills/retro/SKILL.md                 |   2 +-
     tests/test_factory_docs.py            |  21 +-
     tests/test_factory_seed.py            |  21 +-
     tests/test_holding.py                 |  11 +-
     tests/test_retro.py                   |  26 ++
     tests/test_skills.py                  |  56 ++-
     tests/test_supervisor.py              |  47 ++-
     17 files changed, 355 insertions(+), 895 deletions(-)

### Call 2

Command:
    cat .sdlc/work/508-supervisor-reads-less/build/round-1.directed.md | head -30; cat .sdlc/work/508-supervisor-reads-less/checks.md; grep -n -i -E "conversation|notes.md|waiting on your" plugins/factory/prompts/orienting.md; cat .sdlc/work/508-supervisor-reads-less/build/round-1.gate.md | head -15
Exit: 0
Output:
    95:- The person's current conversation comes first, outside the ranks: the picks order only what the
    97:- A design conversation still open (a seed, intent, spec answer or list being worked out with the
    99:  until the supervisor judges it resolved (`the order of picks: waiting on your comments`), so the
    102:- What a conversation settles is written down as soon as it is settled, in the seed's draft folder
    103:  (its `notes.md`) or proposed for its register entry through `/sdlc:idea`, so a context summary
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 67aedf04d1ecb837092ecbc6423c5c616eaabfe3
    Untracked: 9
    Changed: 2acb663ccf5e79f7880096f25cd624ada16c5b243bae6a791afd4707dbf9bfd6
    Build: ae66485574d9aed6
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 284.9
    Waited: 392.9

