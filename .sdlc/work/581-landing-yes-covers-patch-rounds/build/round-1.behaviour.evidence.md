# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c5557e1c-ce5e-44e8-9695-89d1b834049d
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds/.sdlc/work/581-landing-yes-covers-patch-rounds && ls; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md; cat build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    When a landing train finds something in a change, the change leaves the train and waits for a
    second yes. A landing review that keeps a finding, or a red landing gate the bisection lays on the
    change, ejects it (`train --eject`, cause `review` or `gate`, `plugins/factory/scripts/train.py`).
    The fix is then a patch round (`plugins/factory/scripts/patch_round.py`), which only the person's
    yes to `/sdlc-factory:build NNN` opens (`patch_offer()`, `cmd_patch()`); after it, the change needs
    `/sdlc-factory:land NNN` and its question again. That is two more stops for a change the person
    already said yes to landing. On 2026-12-26, 576 was ejected by a red landing gate on its own test,
    and its patch round needed the person's words and a second yes before it could land; its next two
    round gates then went red on two unrelated flakes the builder fixed with no one's input.

    This is by design since 456 ("Answers are built before landing, and the landing never edits
    code"), which moved the landing's own fixes into patch rounds because code was being written after
    the approver decided, inside a step whose question was about landing. The person's view is that a
    landing yes means the batch lands, patches and conflict resolution included, and that a landing
    shouldn't wait long: "when I say yes to landing, that also means patch whatever conflict
    resolution happens".

    A patch round's review also isn't sized to what it fixes: `patch_review_due()` reviews a round only
    ...
    </persisted-output>

### Call 2

Command:
    cat checks.md; echo ======; sed -n 1,200p spec.md; echo =====; head -20 build/round-1.gate.md; git diff --stat main...HEAD | tail -20
Exit: 0
Output:
    =====
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 3b79db0609d1b13e739a051d714bbea0a333b839
    Untracked: 3
    Changed: dd42bc8683c29080ba0b6d7c9f6354a725c6a407645cc35af3133d6387391483
    Build: ec8a6838e88fb0b3
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 463.3s, ended 2026-12-26T03:25:37Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds && git status --short | head; git log --oneline -3; git diff --stat main...HEAD | tail -3; SDLC_CPUS=${SDLC_CPUS:-2}; uv run --group dev pytest -q -n $SDLC_CPUS -k "patch_in_place or kept_lines_alone or autopilot_s_train or train_patch_opens or train_round_reads or train_round_reviewers or gates_and_reviews or reviews_again or arbitrated or amended_then or empty_gate_round or fourth_round or each_loop or fixed_lines or changes_the_terms or killed_round or put_back" tests/ 2>&1 | tail -25
Exit: 0
Output:
     M AGENTS.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/prompts/land-arbitrate.md
     M plugins/factory/prompts/patch-review.md
     M plugins/factory/prompts/patch.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
    65452162 File 2026-12-26-5, 2026-12-26-6, 2026-12-26-7, 2026-12-26-8
    82ad3385 Close 555-factory-lands-through-prs
    54eaa4d9 The factory lands through pull requests
    bringing up nodes...
    bringing up nodes...

    .............................................                            [100%]
    45 passed in 121.13s (0:02:01)

### Call 4

Command:
    for f in plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/resume.md plugins/factory/skills/build/patch-round.md plugins/factory/README.md docs/REFERENCE.md docs/PROCESS.md AGENTS.md; do echo "$f: $(tr -s '[:space:]' ' ' <$f | grep -ciF 'in place') $(tr -s '[:space:]' ' ' <$f | grep -cF fourth) $(tr -s '[:space:]' ' ' <$f | grep -cF terms) old=$(tr -s '[:space:]' ' ' <$f | grep -ciF 'landing never edits code')"; done; git status --short | grep -v '^ M'; grep -n "patched in place" plugins/factory/scripts/*.py | head -5; grep -c "A red or a kept change is patched in place" plugins/factory/skills/land/SKILL.md plugins/factory/scripts/*.py
Exit: 0
Output:
    ?? .sdlc/work/581-landing-yes-covers-patch-rounds/
    ?? tests/prompts/patch-arbitrate.txt
    ?? tests/prompts/patch-review-train.txt
    ?? tests/prompts/patch-train.txt
    plugins/factory/scripts/landing.py:1818:    review keeps changes, patched in place (`PATCHED_SAID`, 581 R16), a conflict resolved by one
    plugins/factory/scripts/landing.py:1930:    "a red tip bisected and the change at fault patched in place by the builder; a change whose "
    plugins/factory/scripts/landing.py:1931:    "landing review keeps changes patched in place too; up to {n} patch rounds a change, each "
    plugins/factory/scripts/landing.py:1936:    "a change whose landing review keeps changes patched in place by the builder; up to {n} patch "
    plugins/factory/scripts/landing.py:1940:PATCHED_SHORT = "A red or a kept change is patched in place, up to {n} rounds a change."
    plugins/factory/skills/land/SKILL.md:0
    plugins/factory/scripts/autopilot.py:0
    plugins/factory/scripts/evidence.py:0
    plugins/factory/scripts/factory.py:0
    plugins/factory/scripts/holding.py:0
    plugins/factory/scripts/landing.py:1
    plugins/factory/scripts/machine_pool.py:0
    plugins/factory/scripts/parking.py:0
    plugins/factory/scripts/patch_round.py:0
    plugins/factory/scripts/run_state.py:0
    plugins/factory/scripts/train.py:0

### Call 5

Command:
    git status --short | wc -l; git status --short | grep -E "train.py|SKILL|run_records|retro"; grep -n -i "patched in place\|patch rounds\|in place" plugins/factory/skills/land/SKILL.md | head
Exit: 0
Output:
          34
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/retro.py
     M scripts/run_records.py
     M tests/test_retro.py
     M tests/test_train.py
    319:  landing arbiter kept, is patched in place (`train --patch <NNN>`, then `patch-build` to
    326:  records and the train's patch rounds, and a patch round built since the change's own commit is

### Call 6

Command:
    grep -n -i "details" plugins/factory/skills/land/SKILL.md | head; grep -n "PATCHED_SHORT\|PATCHED_SAID" plugins/factory/scripts/landing.py | head; git diff plugins/factory/skills/land/SKILL.md | grep '^[+-]' | grep -i "short\|red or a kept\|details" 
Exit: 0
Output:
    100:short form, worded by the script, `details`, the full terms its yes approves, and `typed`, the
    188:> `Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)`
    190:`no` is typed, or a dismissed dialog. `details`, the full terms the yes approves, opened or not,
    197:**`show the details`**, chosen or typed, prints `details` whole, then asks the same dialog again
    1818:    review keeps changes, patched in place (`PATCHED_SAID`, 581 R16), a conflict resolved by one
    1897:        f"gated once at the tip ({REUSE_SAID}; {PATCHED_SAID.format(n=factory.TRAIN_PATCHES)}; "
    1929:PATCHED_SAID = (
    1940:PATCHED_SHORT = "A red or a kept change is patched in place, up to {n} rounds a change."
    1951:    saying a red or a kept change is patched in place (`PATCHED_SHORT`, 581 R16)."""
    1965:    opening += " " + PATCHED_SHORT.format(n=factory.TRAIN_PATCHES)

