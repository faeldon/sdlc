# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5bf814cf-e287-479a-a978-06b520d5d16b
Task: review

### Call 1

Command:
    cd .sdlc/work/499-short-approval-questions && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git log --oneline -3; git diff --stat $(git merge-base HEAD main) | tail -15
Exit: 0
Output:
          ❯ skills: sdlc:idea
    292b1bfd File 2026-12-20-37
    e0c937c7 Close 493-escapes-by-approval
    53a473c8 Split the escape rate and rework links by how each change was approved and by plugin version
     plugins/factory/scripts/factory.py    | 195 +++++++++++++++++++++++++++++++---
     plugins/factory/scripts/holding.py    |  28 +++++
     plugins/factory/scripts/landing.py    |  32 +++++-
     plugins/factory/skills/build/SKILL.md |  61 ++++++++---
     plugins/factory/skills/land/SKILL.md  |  31 ++++--
     tests/test_factory_agent.py           |   4 +-
     tests/test_factory_depth.py           |  44 ++++----
     tests/test_factory_seed.py            |  48 ++++++---
     tests/test_holding.py                 |  69 +++++++-----
     tests/test_land.py                    |  74 +++++++------
     tests/test_metrics.py                 |  16 +++
     tests/test_modules.py                 |   2 +-
     tests/test_patch_round.py             |  10 +-
     tests/test_skills.py                  |  17 +--
     16 files changed, 504 insertions(+), 157 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/499-short-approval-questions && git diff --stat $(git merge-base HEAD main) | head -4; for s in build land; do f=plugins/factory/skills/$s/SKILL.md; for p in '**`show the details`**, chosen or typed (in Other or in the text fallback), prints' '`details` whole, exactly as printed, then asks the same dialog again' 'It writes nothing and approves nothing.' 'typed, is taken as that answer' ; do tr -s '[:space:]' ' ' < $f | grep -qF -- "$p" && echo ok || echo MISSING $s "$p"; done; grep -cF '> `Approve, on the full terms show the details prints? (yes' $f; done; for p in '**Short questions, the full terms one answer away.**' 'Your yes approves the details whether or not you opened them.' 'on `typed`, and still taken when typed'; do tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF -- "$p" && echo ok || echo MISSING "$p"; done; tr -s '[:space:]' ' ' < AGENTS.md | grep -cF 'the dialog offers `show the details`, which prints them and asks again'
Exit: 0
Output:
     AGENTS.md                             |  10 +-
     plugins/factory/README.md             |  20 +++-
     plugins/factory/scripts/factory.py    | 195 +++++++++++++++++++++++++++++++---
     plugins/factory/scripts/holding.py    |  28 +++++
    ok
    ok
    ok
    ok
    2
    ok
    ok
    ok
    ok
    1
    ok
    ok
    ok
    1

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_depth.py tests/test_factory_seed.py tests/test_holding.py tests/test_patch_round.py tests/test_land.py tests/test_metrics.py -k "question or details or short or shown" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 84%]
    .............                                                            [100%]
    85 passed in 45.28s

