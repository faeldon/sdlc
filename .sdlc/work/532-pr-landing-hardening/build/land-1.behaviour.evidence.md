# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2b3a3231-0ad6-46bb-9a50-1063862c04f4
Task: land-review

### Call 1

Command:
    ls .sdlc/work/532-pr-landing-hardening .sdlc/work/532-pr-landing-hardening/build .sdlc/work/532-pr-landing-hardening/reviews/*; git log --oneline 6a190acc6cb9c49c6b0e257b3c943a18f3f4b5d9..HEAD; git diff --stat 6a190acc6cb9c49c6b0e257b3c943a18f3f4b5d9...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    8 +
     .../532-pr-landing-hardening/runs/spec-draft.md    |  293 +++
     .../runs/spec-questions.md                         |   20 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/532-pr-landing-hardening/runs/step.md   |    6 +
     .sdlc/work/532-pr-landing-hardening/runs/unrun     |    0
     .sdlc/work/532-pr-landing-hardening/spec.md        |  293 +++
     docs/CONTRIBUTING.md                               |    6 +-
     docs/REFERENCE.md                                  |   22 +-
     scripts/closing.py                                 |   62 +-
     scripts/trackers/github.py                         |   30 +-
     skills/setup/SKILL.md                              |   44 +-
     tests/conftest.py                                  |    3 +-
     tests/test_adoption.py                             |  119 +
     tests/test_pull_request.py                         |  291 ++-
     tests/test_skills.py                               |   14 +
     tests/test_stage_lifecycle.py                      |   11 +-
     52 files changed, 5126 insertions(+), 55 deletions(-)
    1

### Call 2

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "defus or sent_as or closes_nothing or still_close or dropped or drop_ or unrecorded or pr_check or proposal_of_none or a_merged"
Exit: 0
Output:
    ........................................................................ [ 45%]
    ........................................................................ [ 91%]
    ..............                                                           [100%]
    158 passed, 102 deselected in 59.08s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_adoption.py -k "pull_request or through_both or merged_code"
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 21 deselected in 70.37s (0:01:10)

### Call 4

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "setup or question_is_the_script_s"
Exit: 0
Output:
    ............................................................             [100%]
    60 passed, 532 deselected in 0.83s

### Call 5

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

### Call 6

Command:
    python3 -c "
    import sys
    sys.path.insert(0, 'scripts/trackers')
    import github
    for t in ['fixes #12', 'see #12, the fix for drafts', '**Fixes:** #12', 'Closes o/r#12 and GH-3']:
        out = github.Tracker.defused(t)
        print(repr(t), '->', repr(out), github.Tracker.defused(out) == out)
    "; git status --short; wc -l skills/setup/SKILL.md
Exit: 0
Output:
    'fixes #12' -> 'fixes `#12`' True
    'see #12, the fix for drafts' -> 'see #12, the fix for drafts' True
    '**Fixes:** #12' -> '**Fixes:** `#12`' True
    'Closes o/r#12 and GH-3' -> 'Closes `o/r#12` and GH-3' True
     M .sdlc/work/532-pr-landing-hardening/build/land-accept.md
     M .sdlc/work/532-pr-landing-hardening/runs/land-step.md
     M .sdlc/work/532-pr-landing-hardening/runs/land-times.jsonl
     M .sdlc/work/532-pr-landing-hardening/runs/machine-use.jsonl
     M .sdlc/work/532-pr-landing-hardening/runs/reviewer-behaviour.sessions
     M .sdlc/work/532-pr-landing-hardening/runs/session-start.jsonl
    ?? .sdlc/work/532-pr-landing-hardening/build/land-1.gate.md
         150 skills/setup/SKILL.md

### Call 7

Command:
    git diff 6a190acc6cb9c49c6b0e257b3c943a18f3f4b5d9...HEAD -- skills docs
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

