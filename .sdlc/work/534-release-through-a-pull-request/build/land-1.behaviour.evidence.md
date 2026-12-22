# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4a9323d3-b40a-472f-bd70-ae95d481776b
Task: land-review

### Call 1

Command:
    ls .sdlc/work/534-release-through-a-pull-request .sdlc/work/534-release-through-a-pull-request/build .sdlc/work/534-release-through-a-pull-request/reviews .sdlc/work/534-release-through-a-pull-request/reviews/*; git log --oneline 03ce5537844482979f96e8682dd5a5dabaa9459d..HEAD | head -30; git diff --stat 03ce5537844482979f96e8682dd5a5dabaa9459d...HEAD; echo CPUS=$SDLC_CPUS
Exit: 0
Output:
     AGENTS.md                                          |   33 +-
     README.md                                          |    4 +-
     docs/CONTRIBUTING.md                               |    7 +-
     docs/FEATURES.md                                   |    1 +
     docs/PROCESS.md                                    |   29 +
     docs/REFERENCE.md                                  |   54 +-
     scripts/closing.py                                 |  769 ++-
     scripts/run_records.py                             |   33 +
     scripts/sdlc.py                                    |  611 +-
     skills/publish/SKILL.md                            |    6 +-
     skills/release/SKILL.md                            |   14 +
     skills/release/pull-request.md                     |   84 +
     skills/status/SKILL.md                             |    7 +-
     tests/test_modules.py                              |   13 +-
     tests/test_proposal_lifecycle.py                   |    1 +
     tests/test_release_lifecycle.py                    |  350 ++
     tests/test_release_pull_request.py                 | 1259 +++++
     tests/test_skills.py                               |   50 +-
     77 files changed, 13965 insertions(+), 300 deletions(-)
    CPUS=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request/.sdlc/work/534-release-through-a-pull-request && cat intent.md spec.md checks.md decisions.md build/land-1.md
Exit: 0
Output:
    protects its base branch can still land changes. Release can't follow. `cmd_release()` in
    `scripts/sdlc.py` commits the version bump (`Release X.Y.Z`) on the base branch in the main
    checkout and tags it there, and `_push_plan()` pushes the base branch and the tag together. On a
    protected base branch that push is refused, so a PR-mode repo can land every change and still
    can't cut a release, short of someone pushing past the protection by hand. And if the bump commit
    ever reached the remote another way, by a squash or a merge commit, the local tag would name a
    commit the base branch never holds.

    Release's reading is fine as it is: `unreleased()` reads the impacts and the notes from the base
    branch's first-parent line of `Close` commits, and none of that changes. What a PR-mode repo needs
    is a different last step: the bump on a branch of its own, proposed as a pull request, and the
    tag made only once GitHub has merged it, on the commit the base branch then holds.

    ## Outcome

    - With `[git] land = "pr"` on the base branch, `/sdlc:release` commits the bump on a release
      branch of its own (never on the base branch), pushes that branch alone, and opens its pull
      request through the tracker's `propose()`. It makes no tag yet, and says so.
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request/.sdlc/work/534-release-through-a-pull-request && ls build/*gate* ../534*/build; cat runs/land-resolution runs/land-resolved runs/step.md runs/land-step.md findings.md | head -120; cat build/land-accept.md
Exit: 0
Output:
    By: precheck

    - held: The docs say release lands this way: `set -e flat() { tr -s '[:space:]' ' '; } part() { awk -v h="$2" 'index($0, h) == 1 {on = 1; next} on && /^##* / {exit} on' "$1" | flat; } if flat < docs/REFERENCE.md | grep -qF 'A release still

    ## Attempt 2

    Verdict: PASS
    Build: 2da6203db8662b70

    - The docs say release lands this way: exit 0, passed
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: f42d4078748a9dec
    By: train

    - The docs say release lands this way: exit 0, passed
        (no output)

### Call 4

Command:
    cat checks.md; cat decisions.md; cat build/land-1.md; cat build/round-2.gate.md | head -40
Exit: 0
Output:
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
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
          ❯ agents: sdlc:ux

        Hosts not read for: hooks (1), skills (17)

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/534-release-through-a-pull-request && ls .sdlc/work/534-release-through-a-pull-request/reviews/land-1; git status --short | head; git diff 502962b39552db3baaef57b9a2a2cda14d377aee 778a94b4ed4c01f2b469a143026f16eaf6baf86d --stat; git log --oneline -6 03ce5537844482979f96e8682dd5a5dabaa9459d
Exit: 0
Output:
     M .sdlc/work/534-release-through-a-pull-request/build/land-accept.md
     M .sdlc/work/534-release-through-a-pull-request/runs/land-step.md
     M .sdlc/work/534-release-through-a-pull-request/runs/land-times.jsonl
     M .sdlc/work/534-release-through-a-pull-request/runs/machine-use.jsonl
     M .sdlc/work/534-release-through-a-pull-request/runs/reviewer-behaviour.sessions
     M .sdlc/work/534-release-through-a-pull-request/runs/reviewer-code.sessions
     M .sdlc/work/534-release-through-a-pull-request/runs/reviewer-docs.sessions
     M .sdlc/work/534-release-through-a-pull-request/runs/reviewer-security.sessions
     M .sdlc/work/534-release-through-a-pull-request/runs/reviewer-test.sessions
     M .sdlc/work/534-release-through-a-pull-request/runs/session-start.jsonl
     ...aee => 778a94b4ed4c01f2b469a143026f16eaf6baf86d | 769 ++++++++++++++++++++-
     1 file changed, 738 insertions(+), 31 deletions(-)
    03ce5537 Close takes a teammate's fixups on a change's pull request into its commit
    6e10430b Close 532-pr-landing-hardening
    f0750aa7 PR landing closes the gaps its first phase left open
    6a190acc File 2026-12-23-1
    9c3864b2 Close 531-instruct-skill
    4fbec3d1 An instruct skill records the person's queue instructions behind one question

### Call 6

Command:
    grep -nE "^def test_|^def _|^class " tests/test_release_pull_request.py | head -120; sed -n 1,120p tests/test_release_pull_request.py; cat skills/release/pull-request.md
Exit: 0
Output:
    last yes named goes back to Step 1, which asks.

    - Exit 0 with `state` `proposed`: the pull request is open and waiting. That is no failure, and
      nothing is released: no tag was made.
    - Exit 0 with `state` `merged`: the merged commit is tagged, and the release is made.
    - Exit 1: a step refused, with `done` saying what was. A rerun goes on from there, and opens no
      second pull request or tag. The files are put back when a command or the commit failed.

    ## Step 4

    For a release that is waiting, report its `url`, its approvals and checks, and `then` as printed.
    With `auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and merge*,
    never squash or a merge commit. Say that the tag is made by the next run of release after the merge,
    and that `/sdlc:status` shows the release until then.

    For one that is finished, report as `SKILL.md` says, but that GitHub moved the base branch and only
    the tag was pushed. There is no `undo`: a release that turns out wrong is followed by a new one. With
    `prepared_stale`, say that what `prepare` built is of other files than the tag's, so it has to be
    built again before `/sdlc:publish` uploads it. With `branch_left` or `proposal_left`, say what is
    still there and why.

### Call 7

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_release_pull_request.py -k "first_run_proposes or merged_release_is_tagged or open_pull_request_waits or moved_base_with_the_same_plan or another_plan_is_asked_again or another_shape_is_refused or squash_the_person_tagged or change_that_landed_late or status_shows_the_release or closed_pull_request or check_writes_nothing or commit_pushed_over_the_release or one_pull_request_carries or publish_pushes_a_tag"
Exit: 0
Output:
    ..........................                                               [100%]
    26 passed, 68 deselected in 56.91s

### Call 8

Command:
    grep -nE "^##+ |A release " docs/REFERENCE.md | grep -niE -A6 "release|pull request"; grep -n "RELEASE_LIFECYCLE" docs/CONTRIBUTING.md; grep -n "Only the named steps push" AGENTS.md
Exit: 0
Output:
    5:350:### Landing through a pull request: `[git] land`
    6:438:**A release goes the same way,** from the next `/sdlc:release` on: *Releases*, *Through a pull
    7-472:### Whether the factory is enabled: `config`'s `factory`
    8-489:### The environment a host's command gets
    9-506:### The machine's share: `SDLC_CPUS`
    10-581:### A host resource the check waits on: the factory's `[park]`
    11-619:## The docs
    12-714:## Templates: `.sdlc/templates/`
    --
    19:1819:## Releases
    20-2004:## Retrospectives
    21-2675:## Metrics
    234:| `RELEASE_LIFECYCLE` | a release's pull request's | `release_state()` | `tests/test_release_lifecycle.py` |
    473:- **Only the named steps push** (`tests/test_skills.py::test_only_the_named_steps_push`): no

### Call 9

Command:
    awk 'NR>=1819 && NR<2004 && /sdlc-release|Through a pull request|pushes the base/ {print NR": "$0}' docs/REFERENCE.md
Exit: 0
Output:
    1933: unit's release (with `[git] land = "pr"`, landed work may follow it too: *Through a pull request*,
    1963: **Through a pull request: `[git] land = "pr"`.** Where changes land that way, so does a release, and
    1964: no run of it pushes the base branch:
    1968:    and puts the checkout back. It pushes that commit as `sdlc-release` and opens a pull request,
    1978:    deletes `sdlc-release` from the remote, and runs none of the host's commands.
    1991: - **A commit on `sdlc-release` that release didn't push** is listed and never overwritten.
    1998: release due for what it carries, from what release last saw, never asking GitHub. What release keeps between its runs is `sdlc-release.json` in
    1999: the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, and a

### Call 10

Command:
    awk 'NR>1819 && NR<=1968 && /^#/ {print NR": "$0} NR>350 && NR<=439 && /^#/ {print NR": "$0}' docs/REFERENCE.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_release_pull_request.py -k "can_t_be_proposed or leased_push or proposed_release_finishes_after or local_release_is_as_it_was or finishing_run_runs_no_host_command"
Exit: 0
Output:
    .............                                                            [100%]
    13 passed, 81 deselected in 13.59s

### Call 12

Command:
    uv run --quiet --script scripts/sdlc.py release --help
Exit: 0
Output:
    usage: sdlc.py release [-h] [--check] [--version VERSION] [--unit UNIT]
                           [--metrics] [--approved APPROVED]

    options:
      -h, --help           show this help message and exit
      --check              the plan only, write nothing
      --version VERSION    release as X.Y.Z instead of the computed version
      --unit UNIT          release this one release unit alone, in a repo with
                           [[release.unit]]
      --metrics            each change's measured numbers too, from its Close
                           commit's trailers
      --approved APPROVED  the key `--check` gave with its question, through a
                           pull request

