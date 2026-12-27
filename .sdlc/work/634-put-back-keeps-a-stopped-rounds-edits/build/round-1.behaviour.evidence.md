# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a10afebb-2024-499b-81ce-db7c54b76c7d
Task: review

### Call 1

Command:
    cd .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -5; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 644.7s, ended 2026-12-27T13:07:42Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    34e9f168 Close 632-landing-runs-once-on-the-yes
    c9573fba The landing's one yes runs its cases and checks once, on the tree that lands
    35ccf91d Close 631-tunes-point-to-each-other
    00e60de2 The factory's tune and the retrospective point to each other's tune
    12d11359 Close 633-idea-case-passes-its-own-endings
     plugins/factory/README.md              |   6 +-
     plugins/factory/scripts/landing.py     |  31 ++--
     plugins/factory/scripts/patch_round.py |   3 +-
     plugins/factory/scripts/train.py       | 223 ++++++++++++++++++++++++-----
     plugins/factory/skills/land/resume.md  |   6 +-
     tests/test_train.py                    | 250 ++++++++++++++++++++++++++++++++-
     6 files changed, 469 insertions(+), 50 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/634-put-back-keeps-a-stopped-rounds-edits && git status --short | head; uv run --group dev pytest tests/test_train.py -q -n ${SDLC_CPUS:-2} -k "put_back or left_edits or amend_record_leaves or refused_reset or pair_ends_on_every_way_out or stopped_round or refusal" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/resume.md
     M tests/test_train.py
    ?? .sdlc/work/634-put-back-keeps-a-stopped-rounds-edits/
    bringing up nodes...
    bringing up nodes...

    ........................                                                 [100%]
    24 passed in 87.47s (0:01:27)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/634-put-back-keeps-a-stopped-rounds-edits && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'A running or stopped round'"'"'s edits, and anything else uncommitted outside the change'"'"'s folder, come back uncommitted on that commit, never committed'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'the refusal names each path for you to keep or discard'; grep -cF 'a change whose round left edits is never put back' tests/test_train.py; grep -n "def test_a_put_back_reads\|def test_an_eject_carries\|def test_a_put_back_carries_done\|def test_left_edits\|def test_amend_record_leaves\|def test_a_refused_reset" tests/test_train.py tests/*.py | head
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 4

Command:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'A running or stopped round'"'"'s edits, and anything else uncommitted outside the change'"'"'s folder, come back uncommitted on that commit, never committed'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'the refusal names each path for you to keep or discard'; grep -cF 'a change whose round left edits is never put back' tests/test_train.py; grep -n "def test_a_put_back_reads\|def test_an_eject_carries\|def test_a_put_back_carries_done\|def test_left_edits\|def test_amend_record_leaves\|def test_a_refused_reset" tests/*.py
Exit: 0
Output:
    1
    1
    0
    tests/test_train.py:7563:def test_a_put_back_reads_the_record_s_refusal(tmp_path, capsys, monkeypatch, ejecting) -> None:
    tests/test_train.py:7616:def test_an_eject_carries_a_stopped_round_s_edits(tmp_path, capsys) -> None:
    tests/test_train.py:7650:def test_a_put_back_carries_done_and_left_rounds_together(tmp_path, capsys) -> None:
    tests/test_train.py:7686:def test_left_edits_that_cannot_apply_refuse_naming_them(tmp_path, capsys) -> None:
    tests/test_train.py:7715:def test_a_refused_reset_gives_the_edits_back(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:7750:def test_amend_record_leaves_what_it_is_told_to(tmp_path, capsys) -> None:

