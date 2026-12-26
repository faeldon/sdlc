# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3af9817c-bc65-42b9-be1f-e028d0694270
Task: review

### Call 1

Command:
    cd .sdlc/work/592-offer-hold-and-build && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat build/round-1.gate.md | head -30
Exit: 0
Output:
    offered, in the order printed, the `recommended` one marked `(Recommended)`. Update the README's
    wording of the overlap question and the tests that pin `shown` and `typed` for an overlap.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: c2cd9a8431eebd613f056e07e1cbf83eb6ea1517
    Changed: 13dc9f14d1306aae16ba12fed29d54970a9022499b2b0d29e2fecd7b62c5696f
    Build: 0048efb6adbd9e45
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 399.8s, ended 2026-12-26T04:15:40Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/592-offer-hold-and-build && git diff $(git merge-base HEAD main)..HEAD --stat | tail -15; git diff $(git merge-base HEAD main)..HEAD -- plugins/factory/scripts/holding.py plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    git status --short; git diff HEAD -- plugins/factory/scripts/holding.py plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
     **With a `hold`**, the question opens by naming what the change waits on, and that the hold's
     answer approves the run to start, with no second question, once they have all closed. With
    -`hold.first` true, which is
    -only for a `depends_on:` wait (or a path git couldn't read), its first answer is
    -`hold.answer` (`yes, build once 288 and 290 land`), with `yes` second. With `hold.first` false,
    -overlaps alone, its answers are the question's as printed, `yes` first: `hold.answer` is no
    -option, and sits on `hold.typed`; the question says which overlap is in the same code.
    +`hold.first` true (a `depends_on:` wait, or a path git couldn't read), `hold.answer` (`yes, build
    +once 288 and 290 land`) is first, `yes` second. With it false, overlaps alone, both are offered as
    +printed, the one `hold.recommended` names (`hold` or `yes`) labelled ` (Recommended)`, which is no
    +part of the answer; the question says which overlap is in the same code.
     That answer, chosen or typed, is the hold, never a `yes, <words>` direction: run
     `hold.md`'s hold, and nothing after it but its wait. `hold.plain` (`hold until 288 land, then ask
     me`), typed, holds without approving the run: the next `/sdlc-factory:build NNN` asks again. An answer in `hold.typed` is left out of the dialog, and is still taken when
    -typed in Other. `hold.answer`, when offered, is a yes option and carries the same preview as
    -`yes`. A seed's `hold_only` question
    +typed in Other. `hold.answer` is a yes option and carries the same preview as `yes`. A seed's `hold_only` question
     has no plain `yes`: its answers are `hold.answer`, `draft the spec now`, `edit the intent` and
     `change the tier`, and `hold.answer`, its one yes, carries `start`'s `preview`.

### Call 4

Command:
    uv run --group dev pytest tests/test_holding.py -q -n 2 2>&1 | tail -8; git diff HEAD -- tests/test_holding.py | head -120
Exit: 0
Output:
    -def test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed(tmp_path, capsys) -> None:
    -    """302 R9: with waits and none in the same code, `hold` is still given, `first` false: the
    -    question names each overlap with its measure, says the train absorbs it and that typing
    -    `hold.answer` holds instead, then asks the plain question with its answers as they were,
    -    `yes` first; the preview opens with a `Waits on:` line, for a change and for a seed."""
    +def test_a_small_overlap_offers_yes_first_and_the_hold_second(tmp_path, capsys) -> None:
    +    """592 (302 R9): with waits and none in the same code, `hold` is given, `first` false and
    +    `recommended` `yes`: the question names each overlap with its measure, says the train absorbs
    +    it or `hold.answer` holds it, and why `yes` is recommended; the dialog offers `yes` first and
    +    the hold second, the plain hold typed; the preview opens with a `Waits on:` line, for a change
    +    and for a seed."""
         [wait] = _wait(tmp_path, capsys, SAME, EDIT_OTHER)
         tree = tmp_path / "host" / ".claude" / "worktrees" / "008-reopen-drafts"
         out = _waits(capsys, tree)
    @@ -998,24 +1013,30 @@ def test_a_small_overlap_asks_yes_first_and_takes_the_hold_typed(tmp_path, capsy
         plain_hold = "hold until 288 land, then ask me"
         run = factory.run_digest(factory._run_fields(tree, 2), None, [])
         assert hold == {"on": ["288"], "answer": "yes, build once 288 land", "plain": plain_hold,

### Call 5

Command:
    grep -n "def dialog_answers" -A25 plugins/factory/scripts/factory.py | head -50; git diff HEAD -- plugins/factory/README.md plugins/factory/skills/build/hold.md | head -60
Exit: 0
Output:
    +hold is chosen: the landing train absorbs it. The question offers both `yes` and the hold, and
    +recommends one (`hold.recommended`): the hold, first, when an overlap is in the same code, so a
    +real clash (two changes giving one function different meanings) is one click to hold; `yes`,
    +first, when they only share files. The hold's answer approves the run the question's details name (the
     gate, each depth's reviewers and rounds, every role's model, `max_runs`, the mode), to start once
     those changes land, with no second question. It opens the change, for a seed through `open-seed`
     and for a Tier 2 through `write-spec` and `stage design`. It then runs `hold <NNN> --on <numbers>
    diff --git a/plugins/factory/skills/build/hold.md b/plugins/factory/skills/build/hold.md
    index fa80f999..fb84dec2 100644
    --- a/plugins/factory/skills/build/hold.md
    +++ b/plugins/factory/skills/build/hold.md
    @@ -8,7 +8,8 @@ Read when `start` gives a `hold`, or a `released` that isn't null, or when the p

     `hold.answer` approves the run, or a seed's spec draft (`hold.approves`), to start once `hold.on` has
     landed; `hold.plain` approves nothing and asks again then. `start`'s question words both, and
    -`hold.first` says whether the hold comes first.
    +`hold.first` says whether a wait holds, the hold first; with overlaps alone, `hold.recommended`
    +says which of the hold and `yes` comes first.

     **A hold whose yes approved the run.** `start` gives such a change `released`.

