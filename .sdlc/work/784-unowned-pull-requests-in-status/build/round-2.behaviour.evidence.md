# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 62216d86-75a8-4532-8b17-6a237d32fec4
Task: review

### Call 1

Command:
    ls .sdlc/work/784-unowned-pull-requests-in-status/ .sdlc/work/784-unowned-pull-requests-in-status/build .sdlc/work/784-unowned-pull-requests-in-status/reviews/* ; cat .sdlc/work/784-unowned-pull-requests-in-status/build/round-2.gate.md | head -30; git diff 7c957bc --stat
Exit: 0
Output:
    Last 80 lines of its output:

        its output went to the session that ran the check
     docs/CONTRIBUTING.md              |  17 +-
     docs/FEATURES.md                  |   4 +-
     docs/REFERENCE.md                 |  38 +++-
     scripts/board.html                |  44 +++-
     scripts/board.py                  |   9 +-
     scripts/land_record.py            |   5 +-
     scripts/pr_reading.py             |  17 +-
     scripts/sdlc.py                   | 223 +++++++++++++++++--
     scripts/trackers/github.py        |  38 +++-
     skills/status/SKILL.md            |  12 +-
     skills/triage/SKILL.md            |   8 +
     tests/test_board.py               |  57 +++++
     tests/test_intake.py              |  48 +++++
     tests/test_pr_reading.py          | 436 +++++++++++++++++++++++++++++++++++++-
     tests/test_proposal_lifecycle.py  |   1 +
     tests/test_record_pull_request.py |  16 ++
     16 files changed, 916 insertions(+), 57 deletions(-)

### Call 2

Command:
    cat .sdlc/work/784-unowned-pull-requests-in-status/checks.md; grep -n "no change owns" -n docs/REFERENCE.md
Exit: 0
Output:
    it.

    ```sh
    grep -qzE '`■[[:space:]]+Pull[[:space:]]+requests[[:space:]]+no[[:space:]]+change[[:space:]]+owns`,[[:space:]]+right[[:space:]]+after[[:space:]]+it' docs/REFERENCE.md
    grep -qzE 'need[[:space:]]+nobody[[:space:]]+yet' docs/REFERENCE.md
    grep -qzE 'the[[:space:]]+pull[[:space:]]+requests[[:space:]]+no[[:space:]]+change[[:space:]]+owns[[:space:]]+\(`■[[:space:]]+Pull[[:space:]]+requests[[:space:]]+no[[:space:]]+change[[:space:]]+owns`\)' docs/REFERENCE.md
    grep -qzE "a[[:space:]]+fork's[[:space:]]+among[[:space:]]+them," docs/CONTRIBUTING.md
    grep -qF '`review_required`' docs/CONTRIBUTING.md
    grep -qF '`auto_method`' docs/CONTRIBUTING.md
    grep -qzE 'Two[[:space:]]+callers[[:space:]]+read[[:space:]]+it:[[:space:]]+`pr_reading.py`' docs/CONTRIBUTING.md
    grep -qzE '`land_record.py`,[[:space:]]+for[[:space:]]+a[[:space:]]+teammate' docs/CONTRIBUTING.md
    grep -qzE 'under[[:space:]]+`■[[:space:]]+Pull[[:space:]]+requests[[:space:]]+no[[:space:]]+change[[:space:]]+owns`,[[:space:]]+and[[:space:]]+the[[:space:]]+board[[:space:]]+shows[[:space:]]+them' docs/FEATURES.md
    grep -qF '`sdlc.unowned_proposals()`' scripts/pr_reading.py
    grep -qzE "the[[:space:]]+listing's[[:space:]]+second[[:space:]]+use" scripts/pr_reading.py
    grep -qzE '`unowned`[[:space:]]+is[[:space:]]+the[[:space:]]+open[[:space:]]+pull[[:space:]]+requests' scripts/board.py
    ```
    450:worktrees*) and the pull requests no change owns (`■ Pull requests no change owns`), which
    1714:open pull requests no change owns (`■ Pull requests no change owns`), which triage reports and
    1868:`■ Pull requests no change owns`, right after it and printed only where `[git] land = "pr"` and it
    1869:lists or counts one, holds each open pull request into the base branch that no change owns: a

### Call 3

Command:
    sed -n 1862,1895p docs/REFERENCE.md; grep -n "_unowned_step" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    are listed first. One that conflicts, has changes requested or has checks failing is the
    person's only when a bot wrote it (`fix or close it on GitHub`); a fork's or anyone else's then
    `waits on its author`. Otherwise a bot's and a fork's are the person's: `/sdlc:review-pr N` until
    it is approved, then `merge it on GitHub` with auto-merge off, or `update its branch on GitHub`
    when it is behind. Anyone else's in the repo, the person's own included, is information alone:
    `waits on review`, `waits on its author to merge it` or `waits on its author`. One that needs
    nobody yet, a draft, one whose checks are running or one merging
    itself, is counted in a last line, `3 more need nobody yet: 1 merging itself, 1 with checks running,
    1 draft`. The board shows the same in a section of its own after On the remote, never as a
    change's card, and `sdlc.py intake` gives the counts as `pull_requests`, which `/sdlc:triage`
    reports. All three read the one listing, so GitHub is asked no more often, and why some may be
    missing is On the remote's note alone.

    `■ Stalled`, just above Needs you and printed only when it holds a change, lists each factory
    change at `build` left idle at a step only its supervisor takes: its line, and under it `stalled at
    <step> for 25 minutes: /sdlc-factory:build NNN`, how long it has sat (in hours past the hour,
    days past the day) and the command that reads the run again and takes
    the step. A change is stalled when the last factory command to end on it (`runs/owed.md`, which
    3927:        step, command, yours = _unowned_step(number, by, p)
    6173:def _unowned_step(number: int, by: str, reading: dict) -> tuple[str, str | None, bool]:

### Call 4

Command:
    sed -n 6173,6260p scripts/sdlc.py; git diff 7c957bc -- docs/REFERENCE.md | grep -n "waits on" 
Exit: 0
Stages: 0 0
Output:
            said = f"waiting on review: {again} once it has merged"
        if now == "unknown":
            said += f" (GitHub couldn't be read: {reading.get('why')})"
        elif now == "unread":
            said += " (not read yet)"
        return {"said": said, "url": url}


    # The release landing through a pull request (534), one at a time, in the git common dir: `number`
    # and `url`, the pull request; `base` and `commit`, the release commit and the base branch's it
    # sits on; `pushed`, the sha last pushed to `RELEASE_BRANCH`; `told`, the plan whose text the pull
    # request shows; `subject` and `plan`, each unit's part with what `prepare` printed; `approved`, the
    # key of the plan a yes covered, and `late`, the changes it named that landed after the proposal;
    # `asked`, the `version` and `unit` it was proposed with; `was`, what the commit still pushed holds
    # while its replacement isn't; `seen`, the tracker's last answer and when. Written by release alone,
    # under `_main_lock()`, and gone with the release; `status` only reads it. When a release made here
    # after a closed pull request leaves `RELEASE_BRANCH` on the remote, `PROPOSED_REF` alone stays, on
    21: records anymore, which includes one whose send-back failed, or that waits on that push, flagged
    57:+`waits on its author`. Otherwise a bot's and a fork's are the person's: `/sdlc:review-pr N` until
    60:+`waits on review`, `waits on its author to merge it` or `waits on its author`. One that needs

### Call 5

Command:
    sed -n 3905,3960p scripts/sdlc.py; uv run --group dev pytest tests/test_pr_reading.py -q -k "unowned" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
        branch = str(entry.get("branch") or "")
        return bool(branch in owned or branch == RELEASE_BRANCH or RECORD_BRANCH_RE.fullmatch(branch))


    def _stopped(entry: dict) -> bool:
        """Whether a pull request can't merge until someone acts: a conflict, changes requested, or
        checks failing."""
        return (
            entry.get("mergeable") == "conflicting"
            or bool(entry.get("changes_requested"))
            or entry.get("checks") == "failing"
        )


    def _auto_on(entry: dict) -> bool:
        """Whether its auto-merge is on by any method: `auto_method`, or for a listing with none, the
        `auto_merge` it has (784 R11)."""
        if "auto_method" in entry:
    ............                                                             [100%]
    12 passed, 145 deselected in 2.37s

