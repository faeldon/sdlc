# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 133aaea0-f736-4aed-b149-caa0b7a674c4
Task: review

### Call 1

Command:
    ls .sdlc/work/532-pr-landing-hardening .sdlc/work/532-pr-landing-hardening/* && git log --oneline -8 && git diff --stat main...HEAD && echo $SDLC_CPUS
Exit: 75
Output:
    532-pr-landing-hardening: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/532-pr-landing-hardening .sdlc/work/532-pr-landing-hardening/* && git log --oneline -8 && git diff --stat main...HEAD && echo $SDLC_CPUS
Exit: 75
Output:
    532-pr-landing-hardening: the machine's slots stayed short for 302.7s, so the command didn't run

## Run 2

Session: 133aaea0-f736-4aed-b149-caa0b7a674c4
Task: mend
Replaced: bebb89bcb0956e35

### Call 1

Command:
    ls .sdlc/work/532-pr-landing-hardening .sdlc/work/532-pr-landing-hardening/* && git log --oneline -8 && git diff --stat main...HEAD && echo $SDLC_CPUS
Exit: 0
Output:
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    stopped.md
    unrun
    dc99970b Close 527-land-through-a-pull-request
    65d9b065 Close can land a change through a pull request
    cdb5faf7 File 2026-12-22-27
    b460631d Close 529-check-timeout-says-so
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out
    8bcd66d9 Close 524-status-gives-the-orientation
    60d41bfd /sdlc:status gives the orientation report, with more when the factory is enabled
    2e006de7 File 2026-12-22-18
    1

### Call 2

Command:
    git status --short && git diff --stat HEAD && cat .sdlc/work/532-pr-landing-hardening/build/round-1.files
Exit: 0
Output:
     docs/REFERENCE.md             |  22 +++-
     scripts/closing.py            |  62 +++++++--
     scripts/trackers/github.py    |  30 ++++-
     skills/setup/SKILL.md         |  44 +++----
     tests/conftest.py             |   3 +-
     tests/test_adoption.py        | 119 +++++++++++++++++
     tests/test_pull_request.py    | 291 ++++++++++++++++++++++++++++++++++++++++--
     tests/test_skills.py          |  14 ++
     tests/test_stage_lifecycle.py |  11 +-
     10 files changed, 547 insertions(+), 55 deletions(-)
    f56676ba848d6492465c2798e2242949367646d0ff3aabac3ebaf1af6f644516  docs/CONTRIBUTING.md
    0f9e405753afbf78c3bec382f7a3467d93a47fdadf43a6197537c48c6133fb2d  docs/REFERENCE.md
    ecd6143724fc4e8f50696d6e76cf690adea9fe5bc6c7440a9bf5d684b5e085b7  scripts/closing.py
    e7c7a2c878dcfb289234532af537a0b2dd807e0753d1fe4f2dff0739bca85957  scripts/trackers/github.py
    0fab2c25c8793016109c6c9b6dc00a19687b8404f99371f95b51aa1f31ae4e8c  skills/setup/SKILL.md
    327fbd8d9886055f2377908ab45581bf70e3f6c5f937b1f44a5788dfc250dd2e  tests/conftest.py
    6fb9864850561b4cc74a350c8b90b10c0bbbd2474ab1f29d7ea211288d8bc934  tests/test_adoption.py
    bd97b6c4dfdc570518da9618a836340524c19d1602cd1645650106411244f2ba  tests/test_pull_request.py
    6b906a3e1a05092652b48f18e41ee00d9bab064c9cfd3291ea10480f15afb554  tests/test_skills.py
    508df160400b4e2379e0d22dd84b7e577c5e96b17b74a11a5de952e7d6122b3b  tests/test_stage_lifecycle.py

### Call 3

Command:
    git diff HEAD -- scripts skills docs
Exit: 0
Output:
    +and what it wrote. Then each item and what became of it, what was left at its default and why, and
    +anything the human still has to do (a `<` line left in a doc, `gh auth login`); after a refresh or a
    +reset, what was taken and what was left in `report` and why. With `archive.target` `github`, one
    +line more: a base branch that takes changes only by pull request can set `[git] land = "pr"`, and
    +`sdlc.py pr-check` lists what the repo needs first. Offer it, and run it only if the human asks. End
    +with the commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit
    +for the human to run instead, naming exactly the paths written, `.sdlc/setup.json` among them:

     ```
     git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"
    @@ -143,8 +144,7 @@ Then the next step: `/sdlc:intent` for the first change.

     - Pushing, opening an issue (`/sdlc:intent` opens the first), or committing what an earlier run left.
     - Rewriting an existing `CLAUDE.md`, `AGENTS.md`, review or process doc. Additions are proposed as diffs.
    -- Writing templates in `.sdlc/templates/`. The plugin's are generic and work; a repo adds its own
    -  later, and `reset` only removes one.
    +- Writing templates in `.sdlc/templates/`. The plugin's are generic; a repo adds its own later.
     - Removing the setup. That's `/sdlc:uninstall`.
     - Allowing anything that writes. `new`, `ship`, `close` and `archive` keep asking.
     - Recording the profile. The answers steer the drafts; no config key keeps them.

### Call 4

Command:
    git diff HEAD -- tests
Exit: 0
Output:
    --- a/tests/test_stage_lifecycle.py
    +++ b/tests/test_stage_lifecycle.py
    @@ -801,11 +801,12 @@ RUN_IN_EVERY_STAGE = {
     # it says there what it makes of it.
     NAMES = {
         ("dropped", "plan spike design build test ship shipped"): (
    -        "closing._close_pr closing._close_steps closing._machine_line closing._spec_trailer "
    -        "closing._use_lines closing._step_verify closing.measure_change factory._open_names "
    -        "holding.dep_states holding.waits_on landing.released_by machine_pool.gate_dependents "
    -        "retro._intent_follow sdlc._change_record sdlc._hand_dependents sdlc._nit_claims "
    -        "sdlc._open_claims sdlc._reached_before sdlc.recorded_issues"
    +        "closing._close_pr closing._close_steps closing._landed_drop closing._machine_line "
    +        "closing._spec_trailer closing._use_lines closing._step_verify closing.measure_change "
    +        "factory._open_names holding.dep_states holding.waits_on landing.released_by "
    +        "machine_pool.gate_dependents retro._intent_follow sdlc._change_record "
    +        "sdlc._hand_dependents sdlc._nit_claims sdlc._open_claims sdlc._reached_before "
    +        "sdlc.recorded_issues"
         ),
         ("shipped dropped", "plan spike design build test ship"): (
             "closing._close_preview sdlc._open_change_names sdlc.cmd_groups sdlc.cmd_mark_spec "

### Call 5

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "defusing or sent_as_it_is or prose_closes_nothing or still_closes or dropped or drop_ or unrecorded or pr_check or proposal_of_none or a_merged"
Exit: 0
Output:
    ........................................................................ [ 45%]
    ........................................................................ [ 91%]
    ..............                                                           [100%]
    158 passed, 102 deselected in 87.42s (0:01:27)

### Call 6

Command:
    uv run --group dev pytest -q tests/test_adoption.py -k "pull_request or through_both or merged_code"
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 21 deselected in 25.36s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "setup or question_is_the_script_s" tests/test_stage_lifecycle.py
Exit: 0
Output:
    ...........................................................              [100%]
    59 passed, 558 deselected in 0.74s

### Call 8

Command:
    PATH=/opt/homebrew/bin:$PATH uv run --quiet --script scripts/sdlc.py pr-check
Exit: 1
Output:
          "name": "squash merging off",
          "state": "unmet",
          "do": "turn it off in the repo's settings on GitHub: no release or retro counts a change merged that way"
        },
        {
          "name": "merge commits off",
          "state": "unmet",
          "do": "turn it off in the repo's settings on GitHub: no release or retro counts a change merged that way"
        },
        {
          "name": "merged branches deleted",
          "state": "unmet",
          "do": "turn on \"Automatically delete head branches\" in the repo's settings on GitHub: close leaves them there"
        },
        {
          "name": "land_deploy",
          "state": "met"
        }
      ]
    }

### Call 9

Command:
    python3 -c "
    import sys
    sys.path.insert(0, 'scripts/trackers')
    import github
    for t in ['fixes #12', 'see #12, the fix for drafts', 'fixes [#12](https://github.com/o/r/issues/12)', '**Fixes:** #12', 'fixes \`#12\`']:
        out = github.Tracker.defused(t)
        print(repr(t), '->', repr(out), github.Tracker.defused(out) == out)
    "
Exit: 0
Output:
    'fixes #12' -> 'fixes `#12`' True
    'see #12, the fix for drafts' -> 'see #12, the fix for drafts' True
    'fixes [#12](https://github.com/o/r/issues/12)' -> 'fixes [`#12`](https://github.com/o/r/issues/12)' True
    '**Fixes:** #12' -> '**Fixes:** `#12`' True
    'fixes `#12`' -> 'fixes `#12`' True

### Call 10

Command:
    grep -nE '^## Step|^## Writing a tracker|^### Landing through a pull request|^### Whether the factory' skills/setup/SKILL.md docs/CONTRIBUTING.md docs/REFERENCE.md; wc -l skills/setup/SKILL.md; git status --short
Exit: 0
Output:
    skills/setup/SKILL.md:33:## Step 0 — See what's there (mechanical, no confirmation needed)
    skills/setup/SKILL.md:66:## Step 4 — WAIT for explicit approval
    skills/setup/SKILL.md:91:## Step 5 — Write and prove it
    skills/setup/SKILL.md:119:## Step 6 — Report and stop
    docs/CONTRIBUTING.md:405:## Writing a tracker
    docs/REFERENCE.md:350:### Landing through a pull request: `[git] land`
    docs/REFERENCE.md:442:### Whether the factory is enabled: `config`'s `factory`
         150 skills/setup/SKILL.md
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/trackers/github.py
     M skills/setup/SKILL.md
     M tests/conftest.py
     M tests/test_adoption.py
     M tests/test_pull_request.py
     M tests/test_skills.py
     M tests/test_stage_lifecycle.py
    ?? .sdlc/work/532-pr-landing-hardening/

