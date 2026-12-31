# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7ddc806c-f8de-4253-9607-a834514f91fc
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/792-a-landing-finishes-every-close-it-started; ls .sdlc/work/792-a-landing-finishes-every-close-it-started/ .sdlc/work/792-a-landing-finishes-every-close-it-started/build; cat .sdlc/work/792-a-landing-finishes-every-close-it-started/build/round-*.gate.md | tail -30; grep -n "needs_uv" tests/test_train.py | head -60
Exit: 0
Stages: 0 0
Output:
    495:@needs_uv
    585:@needs_uv
    632:@needs_uv
    664:@needs_uv
    693:@needs_uv
    714:@needs_uv
    800:@needs_uv
    817:@needs_uv
    837:@needs_uv
    853:@needs_uv
    995:@needs_uv
    1160:@needs_uv
    1202:@needs_uv
    1287:@needs_uv
    1370:@needs_uv
    1404:@needs_uv
    1429:@needs_uv
    1469:@needs_uv
    1501:@needs_uv
    1520:@needs_uv

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/792-a-landing-finishes-every-close-it-started; sed -n 1365,1410p tests/test_train.py; for t in test_a_landed_change_with_its_worktree_standing_is_finished_first test_a_finish_asked_for_another_deploy_stops_before_close test_stop_leaves_a_landed_unfinished_change_and_names_it test_a_train_holding_an_unmade_fix_stops_and_carries_it; do grep -n -B3 "def $t" tests/test_train*.py; done; cat .sdlc/work/792-a-landing-finishes-every-close-it-started/checks.md
Exit: 0
Output:
    > `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs say a landing finishes its closes

    R15: the factory README names the `finish` step and no longer says the unread bug's note is kept
    in the train's state from the proposal, the land skill's `resume.md` names `finish` under *Where
    the loop stops*, and REFERENCE.md's *Trackers* says close writes the landed text and labels to an
    issue GitHub already closed. Prose, so only an edit that takes the sentences out fails it. Each
    phrase is found once in its file, in the sentence this change wrote, so no section is cut out.

    ```sh
    grep -qzE 'next[[:space:]]+step[[:space:]]+is[[:space:]]+`finish`' plugins/factory/README.md
    grep -czE "kept[[:space:]]+in[[:space:]]+the[[:space:]]+train's[[:space:]]+state[[:space:]]+from" plugins/factory/README.md | grep -qx 0
    grep -qzE 'next[[:space:]]+step[[:space:]]+is[[:space:]]+`finish`,[[:space:]]+before[[:space:]]+any[[:space:]]+other' plugins/factory/skills/land/resume.md
    grep -qzE 'GitHub[[:space:]]+already[[:space:]]+closed,[[:space:]]+as[[:space:]]+a[[:space:]]+direct' docs/REFERENCE.md
    grep -qzE 'counts[[:space:]]+as[[:space:]]+archived[[:space:]]+only[[:space:]]+once[[:space:]]+it[[:space:]]+holds[[:space:]]+the[[:space:]]+landed[[:space:]]+text[[:space:]]+and[[:space:]]+labels' docs/REFERENCE.md
    grep -qzE 'writes[[:space:]]+the[[:space:]]+landed[[:space:]]+text[[:space:]]+and[[:space:]]+labels[[:space:]]+over[[:space:]]+it' docs/REFERENCE.md
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/792-a-landing-finishes-every-close-it-started; grep -n "moved_back\|moved back\|by hand" tests/test_train.py | head; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_train.py -k "finished_first or another_deploy or leaves_a_landed or moved or unmade_fix" 2>&1 | tail -8; grep -n "finish" plugins/factory/skills/land/resume.md | head -5; grep -n "already" docs/REFERENCE.md | grep -i "closed" | head
Exit: 0
Stages: 0 0 0
Output:
    1433:    """792 R1 (D2): the base branch moved back by hand past a landed member's `Close`: the reading
    1595:    for word in ("fix", "by hand"):
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 6.81s
    26:**A landed change's `finish`.** A change whose `Close` reached the base branch while its close
    28:worktree standing, and the train's next step is `finish`, before any other: `land <NNN> --close`
    33:One whose `Close` the base branch no longer holds, moved back by hand, is never finished: the
    36:`train --stop` leaves such a change as it is, in its `left_unfinished`.
    49:merges it, or GitHub's auto-merge does, then `/sdlc-factory:land` again finishes it. A stale one
    396:Changing `base` in a repo that has already closed changes points every history reader at the new
    2505:  `main`, close closes the issue itself and says why. An issue GitHub already closed, as a direct

