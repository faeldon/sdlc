# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2946aabc-cdf3-460c-8e64-543c97691b73
Task: land-review

### Call 1

Command:
    ls .sdlc/work/546-major-release-is-the-persons-decision .sdlc/work/546-major-release-is-the-persons-decision/build .sdlc/work/546-major-release-is-the-persons-decision/reviews/*; git diff --stat 6c3a2652a15c1796f151c120e5854ce63905ecf6...HEAD; echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
     skills/release/SKILL.md                            |   19 +-
     skills/retro/SKILL.md                              |    6 +-
     skills/ship/SKILL.md                               |    2 +-
     skills/status/SKILL.md                             |    2 +-
     templates/direction.md                             |    5 +-
     tests/test_archive.py                              |   15 +
     tests/test_autopilot.py                            |   14 +-
     tests/test_bugs.py                                 |   17 +
     tests/test_land.py                                 |   73 +-
     tests/test_metrics.py                              |   11 +
     tests/test_release.py                              |  151 +-
     tests/test_release_pull_request.py                 |   61 +-
     tests/test_release_units.py                        |   27 +
     tests/test_retro.py                                |   28 +
     tests/test_sdlc.py                                 |   28 +-
     tests/test_setup_lifecycle.py                      |   15 +
     tests/test_train.py                                |   13 +-
     tests/test_train_lifecycle.py                      |    2 +-
     90 files changed, 5774 insertions(+), 141 deletions(-)
    SDLC_CPUS=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision/.sdlc/work/546-major-release-is-the-persons-decision && cat spec.md
Exit: 0
Output:
    - `uv run --group dev pytest -q tests/test_release.py tests/test_release_units.py
      tests/test_release_pull_request.py tests/test_retro.py tests/test_land.py tests/test_train.py
      tests/test_autopilot.py tests/test_archive.py tests/test_metrics.py tests/test_bugs.py
      tests/test_setup_lifecycle.py tests/test_feature_map.py`: all pass.
    - `uv run --group dev pytest -q -m portable`: all pass, as on CI's Windows job.
    - `uv run --quiet --script scripts/sdlc.py drift`: nothing reported in this repo.
    - `./check.sh`: green.
    - The two `checks.md` sections, read-only `grep`s over the files R16 and R17 name: each exits 0.

    The person's, never a requirement's check:

    - After it lands, run `uv run --quiet --script scripts/sdlc.py release --check` on `main` in this
      repo. The version proposed is a minor or a patch, any breaking change leads the notes, and
      `next_major` shows the direction doc's text.
    - The skills' cases for `ship`, whose skill this edits, with `sdlc.py run-cases`. It is a paid run,
      so it is the person's choice.
    - This change's own impact is probably the first `breaking` one. Shipped by hand, its own script
      takes `breaking`. Landed by the factory, the version already running takes `major`, and the next
      release reads it as `breaking`. Both are right.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision/.sdlc/work/546-major-release-is-the-persons-decision && cat checks.md decisions.md build/land-1.gate.md build/land-accept.md reviews/round-2/behaviour.md build/round-2.md; ls build; cat runs/step.md runs/land-step.md
Exit: 0
Output:
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
    STEP: done
    ROUND:
    LIMIT: 3
    REVIEWERS: code, security, test, behaviour, docs
    SINCE: 2026-12-24T07:27:41Z
    DEPTH: full
    STEP: review
    ROUND: 2
    MOVES: 0
    LIMIT: 3
    SINCE: 2026-12-24T09:25:47Z
    TRAIN: 3 of 3

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision && head -30 .sdlc/work/546-major-release-is-the-persons-decision/build/land-2.gate.md; tail -12 .sdlc/work/546-major-release-is-the-persons-decision/build/land-2.gate.md; git log --oneline 6c3a2652a15c1796f151c120e5854ce63905ecf6..HEAD; git status --short | head; grep -n '^## ' guide/process.md | head -30; git diff 6c3a2652a15c1796f151c120e5854ce63905ecf6...HEAD -- AGENTS.md | head
Exit: 0
Output:
        ✔ Validation passed
    cc75ae07 A major release is the person's decision, never added up from changes
     M .sdlc/work/546-major-release-is-the-persons-decision/build/land-accept.md
     M .sdlc/work/546-major-release-is-the-persons-decision/runs/land-step.md
     M .sdlc/work/546-major-release-is-the-persons-decision/runs/land-times.jsonl
     M .sdlc/work/546-major-release-is-the-persons-decision/runs/machine-use.jsonl
     M .sdlc/work/546-major-release-is-the-persons-decision/runs/reviewer-behaviour.sessions
     M .sdlc/work/546-major-release-is-the-persons-decision/runs/session-start.jsonl
    ?? .sdlc/work/546-major-release-is-the-persons-decision/build/land-2.gate.md
    12:## The point of the process
    29:## The six stages
    89:## Three loops
    135:## Tiers: the overhead control
    157:## The artifacts
    204:## Where a change is worked: one worktree per change
    230:## Running the stages
    555:## Confirm before write
    569:## Signals worth watching
    594:## A first pass, in order

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision && git diff 6c3a2652a15c1796f151c120e5854ce63905ecf6...HEAD -- scripts plugins/factory/scripts skills plugins/factory/agents plugins/factory/skills
Exit: 0
Output:
    -  differently (`major`), can newly do (`minor`), merely gets better (`patch`), or `none` when
    +  `- IMPACT: <breaking|minor|patch|none> — <why>`: what someone holding the previous release has to do
    +  differently (`breaking`), can newly do (`minor`), merely gets better (`patch`), or `none` when
       nothing anyone receives changed. `/sdlc-factory:land` sets it on the change; a missing line, or
    -  `major`, keeps its approval the person's.
    +  `breaking`, keeps its approval the person's.
     - **Each undone item's disposition**, one line per unticked `- [ ]` item in `notes.md`, its text
       exactly as written there: `- UNDONE: <item text> → seed: <title>` to carry it forward as a new
       seed in the register, or `- UNDONE: <item text> → dropped: <reason>` when it is done after all,
    diff --git a/plugins/factory/scripts/autopilot.py b/plugins/factory/scripts/autopilot.py
    index 6994f3d6..80dd0444 100644
    --- a/plugins/factory/scripts/autopilot.py
    +++ b/plugins/factory/scripts/autopilot.py
    @@ -66,7 +66,7 @@ DEBT_WEIGHTS = {"default": 1, "look": 2, "blocking": 3, "spec": 2, "intent": 1}

     # Change risk's weight for each signal kind (R26), every other kind 1, and the factors a landing
     # is multiplied by when its close pushed and when its train held more than one change:
    -# `[autopilot.risk_weights]`. `impact` weighs 3 only for a major impact.
    ...
    </persisted-output>

### Call 6

Command:
    S=$(mktemp -d); echo $S; git clone -q <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision $S/repo && cd $S/repo && git checkout -q -B main cc75ae07 && git remote remove origin && git log --oneline -5 && git tag | tail -3 && grep -n 'def \|major' tests/test_release.py | grep -n 'breaking\|next_major' | head -30
Exit: 0
Output:
    <tmp>/tmp.0Gq54t468L
    cc75ae07 A major release is the person's decision, never added up from changes
    6c3a2652 Release removes the sdlc-release branch a closed pull request left behind
    8fddd359 File 2026-12-24-8
    a08be7bb Close 544-failed-scratch-move-stays-home
    be073e6e A failed call into a scratch directory leaves the session at home
    v2.0.0
    v2.1.0
    v2.2.0
    15:182:def test_an_impact_major_in_history_reads_as_breaking(tmp_path: Path, capsys) -> None:
    19:197:    assert "(breaking)" in out["notes"] and "major" not in out["notes"]
    45:534:def test_a_changelog_template_without_notes_is_breaking(tmp_path: Path) -> None:
    70:821:def test_check_shows_the_next_major_release_the_direction_doc_plans(
    71:835:    assert out["next_major"] == want
    73:863:def test_the_notes_lead_with_the_breaking_changes(impacts, github, notes) -> None:
    74:869:def test_the_breaking_heading_reaches_the_tag_the_commit_and_the_changelog(
    77:905:def test_one_breaking_change_is_due_alone() -> None:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision

### Call 7

Command:
    cd <tmp>/tmp.0Gq54t468L/repo && uv run --quiet --script scripts/sdlc.py release --check
Exit: 0
Output:
        "after bump (--check)",
        "commit (--check)",
        "tag (--check)"
      ],
      "undo": "git tag -d v2.3.0 && git reset --keep HEAD~1",
      "after_bump": "uv lock",
      "untracked": [],
      "push": {
        "on": false,
        "remote": "origin",
        "branch": "main",
        "off_because": "no remote 'origin': set release.remote"
      },
      "cases": {
        "last_full": null,
        "claude": "2.1.358",
        "full_history": []
      }
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision

### Call 8

Command:
    cd <tmp>/tmp.0Gq54t468L/repo && uv run --quiet --script scripts/sdlc.py release
Exit: 0
Output:
      "push": {
        "on": false,
        "remote": "origin",
        "branch": "main",
        "off_because": "no remote 'origin': set release.remote"
      },
      "cases": {
        "last_full": null,
        "claude": "2.1.358",
        "full_history": []
      },
      "retro_due": {
        "due": false,
        "why": [],
        "releases": [
          "v2.3.0"
        ]
      }
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision

### Call 9

Command:
    uv run --group dev pytest -q tests/test_release.py tests/test_sdlc.py tests/test_archive.py -k "breaking or impact_major or next_major or next_version or major"
Exit: 0
Output:
    ...............................                                          [100%]
    31 passed, 643 deselected in 3.92s

### Call 10

Command:
    cd <tmp>/tmp.0Gq54t468L/repo && git tag -l --format='%(contents)' v2.3.0
Exit: 0
Output:
    v2.3.0

    **Breaking changes**

    - 546 A major release is the person's decision, never added up from changes (breaking) #546

    **Other changes**

    - 536 The board and status show each pull request as GitHub has it, and teammates' open ones (minor) #536
    - 544 A failed call into a scratch directory leaves the session at home (patch) #544
    - 543 Release removes the sdlc-release branch a closed pull request left behind (patch) #543
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision

### Call 11

Command:
    cd <tmp>/tmp.0Gq54t468L/repo && git tag -d v2.3.0 && git reset -q --keep HEAD~1 && uv run --quiet --script scripts/sdlc.py release --check --version 3.0.0 | grep -E '"(version|next|tag|refusals)"'
Exit: 0
Output:
    Deleted tag 'v2.3.0' (was ddd0a92a)
      "version": "2.2.0",
      "next": "3.0.0",
      "tag": "v3.0.0",
      "refusals": [],
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision

### Call 12

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets",
              "## Horizon"
            ]
          }
        }
      }
    }

### Call 13

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_retro.py tests/test_bugs.py tests/test_setup_lifecycle.py tests/test_metrics.py -k "breaking or impact or major or fixes or bug_count or requirements or wrapped"
Exit: 0
Output:
    ...............................................................          [100%]
    63 passed, 1657 deselected in 17.57s

### Call 14

Command:
    uv run --group dev pytest --collect-only -q tests/test_sdlc.py tests/test_archive.py -k "breaking or major"; git status --short
Exit: 0
Output:
    tests/test_sdlc.py::test_ship_refuses_major_naming_breaking_and_a_shipped_one_stands
    tests/test_sdlc.py::test_a_shipped_changes_old_major_is_no_problem
    tests/test_archive.py::test_sync_takes_off_the_impact_major_label_it_once_set

    3/565 tests collected (562 deselected) in 0.11s
     M .sdlc/work/546-major-release-is-the-persons-decision/build/land-accept.md
     M .sdlc/work/546-major-release-is-the-persons-decision/runs/land-step.md
     M .sdlc/work/546-major-release-is-the-persons-decision/runs/land-times.jsonl
     M .sdlc/work/546-major-release-is-the-persons-decision/runs/machine-use.jsonl
     M .sdlc/work/546-major-release-is-the-persons-decision/runs/reviewer-behaviour.sessions
     M .sdlc/work/546-major-release-is-the-persons-decision/runs/session-start.jsonl
    ?? .sdlc/work/546-major-release-is-the-persons-decision/build/land-2.gate.md

