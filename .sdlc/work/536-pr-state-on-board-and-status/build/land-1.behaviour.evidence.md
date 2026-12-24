# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c05756a2-f02e-4da3-9143-5b5aa637981e
Task: land-review

### Call 1

Command:
    ls -R .sdlc/work/536-pr-state-on-board-and-status; git log --oneline d4822e21c5f0c087c1b2317ec3b488501ac0f59d..HEAD; git diff --stat d4822e21c5f0c087c1b2317ec3b488501ac0f59d...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
     scripts/board.py                                   |   66 +-
     scripts/pr_reading.py                              |  208 +
     scripts/sdlc.py                                    |  144 +-
     scripts/trackers/github.py                         |  113 +-
     skills/close/SKILL.md                              |    3 +-
     skills/status/SKILL.md                             |   14 +-
     tests/conftest.py                                  |   40 +-
     tests/in_process.py                                |    2 +
     tests/test_board.py                                |   93 +
     tests/test_modules.py                              |   37 +-
     tests/test_pr_reading.py                           |  869 ++++
     tests/test_proposal_lifecycle.py                   |    1 +
     tests/test_pull_request.py                         |    7 +-
     tests/test_release_pull_request.py                 |    7 +-
     tests/test_sdlc.py                                 |    3 +-
     tests/test_stage_lifecycle.py                      |    3 +-
     tests/test_windows.py                              |    3 +-
     tests/test_work_folder.py                          |    1 +
     80 files changed, 10050 insertions(+), 114 deletions(-)
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/.sdlc/work/536-pr-state-on-board-and-status; cat intent.md checks.md decisions.md conflicts.md build/round-2.gate.md reviews/round-1/behaviour.md reviews/round-2/behaviour.md; ls build; 
Exit: 0
Output:
    Some of my read commands exited 75 because the machine's slots stayed short; the retries ran.

    ## Evidence

    ```
    $ mkdir /tmp/b536.QCu1pL/run4 && uv run --quiet --group dev python /tmp/b536.QCu1pL/e2e.py "$PWD" /tmp/b536.QCu1pL/run4
    $ R=/tmp/b536.QCu1pL/run4; cd $R/repo && git switch -q -c 012-sort-drafts && mkdir -p .sdlc/work/012-sort-drafts && printf -- '---\nid: 012\nslug: sort-drafts\ntier: 1\nstage: build\n---\n\n# 012\n' > .sdlc/work/012-sort-drafts/intent.md &&
    ```
    land-accept.md
    round-1.behaviour.evidence.md
    round-1.directed.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 3

Command:
    ls -la /tmp/b536.* ; cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status && cat .sdlc/work/536-pr-state-on-board-and-status/build/land-accept.md; grep -n "^def \|^class " tests/test_pr_reading.py | head -60
Exit: 0
Output:
    538:def _closed_here(root: Path, tmp_path: Path, remote: Path) -> None:
    542:def _dropped_on_the_remote(root: Path, tmp_path: Path, remote: Path) -> None:
    548:def _ends_in_its_close(root: Path, tmp_path: Path, remote: Path) -> None:
    567:def test_which_pull_requests_are_a_teammate_s(tmp_path, fake, remote, way) -> None:
    580:def test_the_base_s_history_is_read_only_for_one_with_no_folder(proposed, monkeypatch) -> None:
    593:def _said_of(one: dict) -> dict:
    599:def test_status_shows_each_on_the_remote(
    620:def test_one_is_nobody_s_open_work_here(proposed, fake, capsys, monkeypatch) -> None:
    637:def test_a_listing_that_can_t_be_read_or_was_cut_says_so(
    666:def test_the_listing_is_read_with_nothing_proposed_here(
    681:def test_a_tracker_s_listing_that_breaks_is_said(tmp_path, fake, capsys, monkeypatch, bad) -> None:
    698:def test_a_poll_never_waits_for_github(proposed, tmp_path, fake, monkeypatch) -> None:
    713:def test_twenty_polls_ask_once(proposed, fake, capsys, monkeypatch) -> None:
    745:def test_a_reading_dated_ahead_never_has_the_board_ask_each_time(proposed, fake) -> None:
    758:def test_the_board_s_reading_writes_nothing(proposed, fake) -> None:
    776:def _elsewhere(root: Path) -> tuple[list[dict], str | None]:
    784:def test_the_board_gives_each_teammate_s_change(
    802:def test_the_board_counts_none_as_a_change_here(proposed, fake, monkeypatch) -> None:
    824:def test_the_board_says_why_some_may_be_missing(proposed, fake, monkeypatch) -> None:
    855:def test_nothing_is_read_where_it_isn_t_on(proposed, fake, capsys, monkeypatch, case) -> None:

### Call 4

Command:
    S=$(mktemp -d /tmp/b536land.XXXXXX) && mkdir $S/script $S/run && cp /tmp/b536.QCu1pL/e2e.py $S/script/e2e.py && echo $S; grep -n "Verdict\|^Scope\|Command\|^GATE" .sdlc/work/536-pr-state-on-board-and-status/build/round-1.gate.md
Exit: 0
Output:
    /tmp/b536land.DV2cRf
    1:GATE: PASS
    5:Verdict: FAIL
    6:Command: ./check.sh --round
    7:Scope: round
    103:Verdict: PASS
    104:Command: ./check.sh --round
    105:Scope: round

### Call 5

Command:
    env PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/b536land.DV2cRf/script/e2e.py "$PWD" /tmp/b536land.DV2cRf/run
Exit: 0
Output:
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: behind + auto off
        001  thing                        → in review, behind its base, auto-merge is off: /sdlc:close 001 brings it up to date  https://github.com/o/r/pull/1001
    ■ On the remote: 1
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: merged
        001  thing                        → merged: /sdlc:close 001 finishes it  https://github.com/o/r/pull/1001
    ■ On the remote: 1
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: gh fails
        001  thing                        → waiting on review: /sdlc:close 001 once it has merged (GitHub couldn't be read: boom)  https://github.com/o/r/pull/1001
    ■ On the remote: 0
        GitHub's open pull requests couldn't be read: boom
    --- board first poll
     card: landing [] {'said': 'waiting on review: /sdlc:close 001 once it has merged (not read yet)', 'url': 'https://github.com/o/r/pull/1001'}
     remote: [] | note: GitHub's open pull requests aren't read yet | changes: 1
    --- board later poll
     card: landing [] {'said': 'in review, auto-merge is off: once approved, Rebase and merge on GitHub, then /sdlc:close 001', 'url': 'https://github.com/o/r/pull/1001'}
     remote: [{'change': '012-sort-drafts', 'title': 'Sort <b>drafts</b>', 'said': 'approved by 1, checks passing', 'url': 'https://github.com/o/r/pull/12', 'command': 'sdlc.py checkout 012'}] | note: None | changes: 1
    board wrote nothing: True cache exists: False

### Call 6

Command:
    git diff d4822e21c5f0c087c1b2317ec3b488501ac0f59d...HEAD -- docs AGENTS.md skills
Exit: 0
Output:
    +waits on: name the command when the person asks to go on with that change. A last line saying GitHub's
    +open pull requests couldn't be read, aren't read yet or were cut at a limit means some may be
    +missing: say so.

     **`■ Stalled`, when it shows, sits just above `■ Needs you`**: each factory change left idle at a
     step its supervisor owes, with nothing running on it, and under it `stalled at <step> for <n>
    @@ -233,9 +236,10 @@ flight gives no step, but for a landing under pick 2, the side file's among them
        to do: close refuses every other change while one is open. Then a `→ /sdlc:close NNN` line under
        `Landing`: `/sdlc:close NNN` lands it; a `→ /sdlc-factory:land NNN` line, a change a stopped train
        put back, lands through the factory. Never a line that says to wait for a patch round. One that
    -   waits on a pull request names its step in its line: give that step, but one only `waiting on
    -   review` goes after every other pick's step, as `/sdlc:close NNN`, which finds out whether it has
    -   merged.
    +   waits on a pull request says what GitHub says of it and names its step in its line: give that step,
    +   the person's. One whose step is `/sdlc:close NNN once it has merged` is a wait on GitHub, and goes
    +   after every other pick's step. `(GitHub couldn't be read: …)` or `(not read yet)` after a line
    +   means it is what close last saw: say so.
     3. Every change under `■ Needs you` or `■ Stalled`, though it was touched a moment ago, and a quiet
        one already at `stage: build` or later — finish what's started before opening more. Its command is
        the one its `needs you:`, `stalled at` or `→` line names, and its `⚠` lines are the why.

