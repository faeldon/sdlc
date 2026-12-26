# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8867662e-61c2-46f6-a585-ffeef443c332
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds; D=.sdlc/work/581-landing-yes-covers-patch-rounds; ls $D $D/build; cat $D/build/land-2.md | head -60; git diff 93f99fda3d46f8df79e5cc56d51594f1035c6c21...HEAD --stat; cat $D/checks.md
Exit: 0
Output:
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The landing's docs say the train patches

    R18: each doc that said the landing never edits code now says the train patches in place, with the
    cap's fourth round and the changed terms it stops on; only a revert of the docs could fail it.

    ```sh
    for f in plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/resume.md plugins/factory/skills/build/patch-round.md plugins/factory/README.md docs/REFERENCE.md docs/PROCESS.md AGENTS.md; do
      text=$(tr -s '[:space:]' ' ' < "$f")
      printf '%s' "$text" | grep -qiF 'in place' || { echo "$f: doesn't say the train patches in place"; exit 1; }
      printf '%s' "$text" | grep -qF 'fourth' || { echo "$f: doesn't say a fourth round stops it"; exit 1; }
      printf '%s' "$text" | grep -qF 'terms' || { echo "$f: doesn't say changed terms stop it"; exit 1; }
      if printf '%s' "$text" | grep -qiF 'landing never edits code'; then echo "$f: still says the landing never edits code"; exit 1; fi
    done
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds; D=.sdlc/work/581-landing-yes-covers-patch-rounds; head -30 $D/build/land-2.gate.md; sh -c 'for f in plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/resume.md plugins/factory/skills/build/patch-round.md plugins/factory/README.md docs/REFERENCE.md docs/PROCESS.md AGENTS.md; do echo $f; text=$(tr -s "[:space:]" " " < "$f"); for w in "in place" fourth terms; do printf "%s" "$text" | grep -qiF "$w" && echo " ok $w" || echo " MISSING $w"; done; printf "%s" "$text" | grep -qiF "landing never edits code" && echo " STILL"; done'; grep -nE '^(<{7}|={7}|>{7})' plugins/factory/README.md plugins/factory/scripts/*.py; echo conflict-exit $?; cat $D/reviews/round-2/behaviour.md | head -30
Exit: 0
Output:
    - **What I expect:** it passes. I ran its grep logic by hand (reading it, not running the check) and it printed nothing for any of the seven files.

    The kept items from round 1:
    - **Security item (the builder rewriting a train round's reviewer replies or `verified.md`):** fixed as the finding suggested.
      - `record_review_build()` vouches the build id plus the sha256 of the reply as written.
      - `_reply_current()` compares both lines, and `_train_verdicts()` uses it for the arbiter's `verified.md` too.
      - A rewritten reply is no longer current and is asked for again, so the builder can't turn a `CHANGES` reply into a `PASS`.
    - **AGENTS.md hook sentence:** restored. Line 423 again reads "`prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`)".
    - **README rewrap:** only partly done (the finding above).

    I couldn't run the whole gate and didn't try. Its record is `build/round-2.gate.md`. It says `GATE: PASS` for attempts 1 and 2, and I took the suite's result from it.

    ## Evidence

    - **Gate record:** `build/round-2.gate.md` reads `GATE: PASS`. Both attempts ran `./check.sh --round --remote` with `Scope: round`, and attempt 1 exited 0.
    - **Reply-current check:** I read `patch_round.py` lines 500-600. `_reply_current()` requires the `.build` file to be vouched and to equal `[built, digest of the reply text]`. `record_review_build()` writes `built\n<digest>\n` after `cmd_ag
    - **Test run:** I ran `uv run --group dev pytest tests/test_patch_round.py -k rewritten -n 2`. It runs `test_a_reply_rewritten_after_its_record_counts_for_nothing` and it passed. That is the named test the security finding rests on.
    - **Docs check:** I ran the check's logic across the seven docs and it printed nothing. I also grepped `AGENTS.md`, and the hook sentence is back.
    - **README wrap:** I measured line lengths in the README's train bullet, which is where the ragged lines above came from.
    - **End-to-end path:** the spec's path is the train patching a change in place. `tests/train_driver.py` and `tests/test_train.py` drive it, and the gate ran them, so I didn't run the whole path again.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds; D=.sdlc/work/581-landing-yes-covers-patch-rounds; grep -nE '^(## Attempt|Verdict|Scope|Command|Exit)' $D/build/land-2.gate.md; SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_patch_round.py tests/test_train.py -x 2>&1 | tail -4
Exit: 0
Output:
    3:## Attempt 1
    5:Verdict: PASS
    6:Command: ./check.sh --failed --remote
    7:Scope: bisect
    11:Exit: 0
    100:## Attempt 2
    102:Verdict: PASS
    103:Command: ./check.sh --failed --remote
    104:Scope: bisect
    108:Exit: 0
    197:## Attempt 3
    199:Verdict: PASS
    200:Command: ./check.sh --failed --remote
    201:Scope: bisect
    205:Exit: 0
    ................................s....................................... [ 81%]
    ........................................................................ [ 97%]
    ...........                                                              [100%]
    442 passed, 1 skipped in 275.97s (0:04:35)

