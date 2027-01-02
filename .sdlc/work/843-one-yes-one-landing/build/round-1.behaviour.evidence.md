# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 296ccaed-b4e3-41c0-9beb-a2dc2d1446c6
Task: review

### Call 1

Command:
    cd .sdlc/work/843-one-yes-one-landing && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    Three gaps the reviews of earlier landing changes left for later, each in what a landing tells or
    takes from its person.

    - **One yes can start more than one landing (2027-01-02-4).** `train --begin --by person` takes any
      change the last recorded landing question asked about, however old that question is, and even when
      a train has already begun on it. Nothing marks the record used. Answer yes for changes 001 and
      002, have 002 put back, and days later `train --begin 002 --by person` lands it with no new
      question. The same record lets `--way direct` begin again. An agent's session is already refused,
      so only a begin typed by hand, or a supervisor session that skips the question, reaches this.
    - **Autopilot's summary leaves out the approver's notes (2027-01-02-5).** Since 831, a change whose
      approver left only plain notes lands without asking, and its report lists them. Autopilot's
      `summary.md` doesn't: `train_ran()` never reads the notes `train --run` gives, and
    ...
    </persisted-output>

### Call 2

Command:
    sed -n 20,80p intent.md; cat spec.md; cat checks.md; head -30 build/round-1.gate.md; cat decisions.md | head -30
Exit: 0
Stages: 0 0
Output:
    - **Autopilot's summary leaves out the approver's notes (2027-01-02-5).** Since 831, a change whose
      approver left only plain notes lands without asking, and its report lists them. Autopilot's
      `summary.md` doesn't: `train_ran()` never reads the notes `train --run` gives, and
      `write_summary()` has no place for them. A person back from a run finds them only in each commit's
      message.
    - **A refusal points at deleting reviewed work (2027-01-02-3).** A file that was untracked before a
      patch round opened, and that the round then changed, is refused at a change's first landing as
      `untracked files the build didn't write: remove each, or stage it with git add`. The round did
      write to it, and removing it loses the reviewed edit. 828 fixed these words for a change a train
      had put back, and left the first landing as it was.

    ## Outcome

    - A person's landing answer starts one landing. Once a train has begun on it, `train --begin --by
      person`, with or without `--way direct`, refuses every change that question asked about until a
      new question is asked. The refusal says the answer was already used, moves nothing, and names
      `/sdlc-factory:land`.
    - A begin refused before its train starts leaves the answer usable, so the person isn't asked twice
    ...
    </persisted-output>

### Call 3

Command:
    cat spec.md | head -120; echo =====; cat checks.md; echo ====; head -25 build/round-1.gate.md
Exit: 0
Output:
    ```
    ====
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: a4bb550c5717c64aa521f5b1810181b3e2b00e46
    Changed: 96daecf9166880df1afa0730e3d834b62476cf68d3b780af7f9ab27de712e9ea
    Build: d11d177edc28b133
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 409.9s, ended 2027-01-02T02:43:06Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/843-one-yes-one-landing && git status --short | head; git diff --stat 55a3e3ce47011d6eba04e8d74a32955ff14743c4 | tail -25; SDLC_CPUS=${SDLC_CPUS:-2}; uv run --group dev pytest -q -p no:cacheprovider -n 2 tests/test_train.py tests/test_land_direct_train.py tests/test_land_question.py tests/test_autopilot.py tests/test_land_base.py tests/test_land.py -k "one_train or already_used or used or began or mark or answer or notes or first_landing or before_a_round or round_s or patch_round or stray or unread or says_what_changed or asking_again" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
     tests/test_autopilot.py                   |  84 ++++++++++
     tests/test_land.py                        |  67 ++++++++
     tests/test_land_base.py                   |  51 +++++-
     tests/test_land_direct_train.py           |  30 ++++
     tests/test_land_question.py               |  47 ++++++
     tests/test_train.py                       | 260 ++++++++++++++++++++++++++++++
     tests/train_driver.py                     |   5 +-
     14 files changed, 694 insertions(+), 28 deletions(-)
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 13%]
    ........................................................................ [ 26%]
    ........................................................................ [ 39%]
    ........................................................................ [ 52%]
    ........................................................................ [ 66%]
    ........................................................................ [ 79%]
    ........................................................................ [ 92%]
    .........................................                                [100%]
    545 passed in 203.38s (0:03:23)

### Call 5

Command:
    for t in test_a_persons_answer_begins_one_train test_way_direct_refuses_an_answer_already_used test_a_used_record_covers_no_change test_a_begin_refused_before_its_train_leaves_the_answer test_a_begin_that_cant_mark_its_answer_refuses test_a_used_answer_holds_no_train_up test_any_mark_reads_as_used test_a_marked_record_still_says_what_changed test_asking_again_writes_an_unused_record test_the_summary_lists_each_landed_change_s_notes test_the_summary_says_when_a_change_s_notes_are_unread test_following_the_first_landing_s_words_keeps_the_round_s_edit test_a_first_landing_words_a_round_s_file_and_a_stray_apart test_a_first_landing_names_a_file_a_patch_round_changed; do echo "$t $(grep -rl "def $t" tests | head -1)"; done; git diff 55a3e3ce -- plugins/factory/scripts/train.py plugins/factory/scripts/autopilot.py plugins/factory/README.md plugins/factory/skills docs | grep '^[+-]' | head -230
Exit: 0
Output:
    +
    +
    +# Why a begin that left every change out couldn't take its mark back (843 R6), after the why.
    +UNMARK_FAILED = (
    +    "the landing question's answer now reads as used, though no train began on it: ask again "
    +    "(/sdlc-factory:land)"
    +)
    +
    +
    --- a/plugins/factory/skills/autopilot/SKILL.md
    +++ b/plugins/factory/skills/autopilot/SKILL.md
    -plans, what landed, what is mid-build and where, what is held and why, the seeds it left for you,
    +plans, what landed, each change with the approver's notes its commit carries, what is mid-build
    +and where, what is held and why, the seeds it left for you,
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    -moves nothing: ask again from Step 0.
    +moves nothing: ask again from Step 0. An answer starts one landing: once a train has begun on it,
    +`--by person` refuses every change that question asked about, saying the answer was already used,
    +and moves nothing: ask again from Step 0.

### Call 6

Command:
    grep -n -B2 -A3 "marked used" plugins/factory/scripts/landing.py | head -20; tr '\n' ' ' < plugins/factory/README.md | grep -oE "copied +outside +the +worktree +and +removed +before +the +next +patch +round" | head -1; git diff 55a3e3ce -- plugins/factory/scripts/landing.py | grep '^[+-]' | sed -n 1,90p
Exit: 0
Stages: 0 0 0
Output:
    +        return "; ".join(said), UNSNAPPED
    +    plain = f"{FIRST_BEFORE_PLAIN}; {OTHERS_UNSNAPPED}" if rest else FIRST_BEFORE_PLAIN
    +    return "; ".join(said), plain
    +
    +
    +# A first landing's way for the same path (843 R14): staged there, the landing commit takes it in
    +# and names it changed since its last review (`unreviewed`), which a put-back's amend can't.
    +FIRST_BEFORE_WAY = (
    +    "stage each with git add to land it with the round's edit, or move it out of the worktree to "
    +    "leave it out"
    +)
    +FIRST_BEFORE_PLAIN = (
    +    f"untracked files a patch round changed, there before it opened: {FIRST_BEFORE_WAY}, then "
    +    "rerun the landing"
    +)
    +# The plain line's way for the other strays beside such a path (843 R16), `UNSNAPPED`'s own.
    +OTHERS_UNSNAPPED = (
    +    "the other untracked files the build didn't write: remove each, or stage it with git add, "
    +    "then rerun the landing, or ship it by hand"
    +)

