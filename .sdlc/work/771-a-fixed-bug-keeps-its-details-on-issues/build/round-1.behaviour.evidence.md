# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 98f76c64-0640-4b6a-8391-28a0b66a90aa
Task: review

### Call 1

Command:
    cd .sdlc/work/771-a-fixed-bug-keeps-its-details-on-issues && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git diff --stat 363ac61e1b20bcc8e7046bd1fac377361e8eadd5 HEAD | tail -20
Exit: 0
Stages: 0 0
Output:
       with the register in a file: a direct landing, a train's, a pull request's, a rerun after the entry was
       retired, GitHub unreadable at close and at the retrospective, and a past `unknown` filled in.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 1c1391dd9c5b976303dcc06654238b5fc88dc886
    Changed: 1d6102bb1b49ecab653b2f3ae1ad8aed0adcf7297fc4c02525e94e2155eab623
    Build: 824fa39081791c58
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 303.5s, ended 2026-12-30T23:28:25Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/771-a-fixed-bug-keeps-its-details-on-issues && git diff 363ac61e1b20bcc8e7046bd1fac377361e8eadd5 HEAD --stat | tail -15; git diff 363ac61e1b20bcc8e7046bd1fac377361e8eadd5 HEAD -- scripts | head -500
Exit: 0
Stages: 0 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    git status --short | head; git log --oneline -3; git diff 363ac61e1b20bcc8e7046bd1fac377361e8eadd5 --stat | tail -15
Exit: 0
Stages: 0 0
Output:
     M scripts/register_github.py
     M scripts/retro.py
     M skills/close/SKILL.md
     M skills/retro/SKILL.md
     M tests/test_bugs.py
     M tests/test_register_github.py
    ?? .sdlc/work/
    363ac61e Close 752-a-stopped-patch-round-says-what-it-wrote
    708f21b6 A stopped patch round says what it wrote, so a private file added later is refused
    b4a7b8c8 Close 747-a-review-leaves-the-change-and-its-records-whole
     docs/REFERENCE.md             |  11 +++-
     scripts/closing.py            |  64 ++++++++++++++-------
     scripts/land_change.py        |   2 +-
     scripts/register_github.py    |  30 ++++++++++
     scripts/retro.py              |  73 +++++++++++++++++++++++-
     skills/close/SKILL.md         |   3 +-
     skills/retro/SKILL.md         |   4 +-
     tests/test_bugs.py            |  68 ++++++++++++++++++++++
     tests/test_register_github.py | 127 ++++++++++++++++++++++++++++++++++++++++--
     9 files changed, 350 insertions(+), 32 deletions(-)

### Call 4

Command:
    git diff -- scripts docs skills
Exit: 0
Output:
    +fixed, from its `Sdlc-Fixes:` line; with `fixes_unknown`, say which it records as `unknown`, and
    +its `why`. With `renumbered`, name each register entry the run filed
     under another id, the old and the new: the new one is the id it has.
     When the report has `ran`, say which code ran the close:
     `main's code` (the session's own copy of the plugin wasn't the main checkout's) or `merged code`
    diff --git a/skills/retro/SKILL.md b/skills/retro/SKILL.md
    index 2e5d84bd..54066526 100644
    --- a/skills/retro/SKILL.md
    +++ b/skills/retro/SKILL.md
    @@ -138,7 +138,9 @@ What `retro` gives:
       text couldn't be read; and `on_paths` when it only shares a file with a bug, which is never
       evidence the review saw it), `trailer` (only the counts) or `unknown`, which is never a clean
       review; each escape's `named` counts its findings that name it. Then `unattributed`, the bugs
    -  no one tied to a change; `rate`, the escapes per closed change in this window by report date
    +  no one tied to a change; on issues, `unknown_details`, the fixed bugs whose details no entry on
    +  GitHub could fill (`count`, and `why`), which leave the figures that need them lower bounds;
    +  `rate`, the escapes per closed change in this window by report date
       (split by the introducing change's way in `window.by_way`, and by who approved its landing in
       `window.by_approval`: `person`, `auto`, `autopilot`, `shipped` (no `Sdlc-Landed`) and
       `unrecorded`, each apart, never folded together; with `older`, those from changes

### Call 5

Command:
    git diff --stat -- tests >/dev/null; timeout 800 uv run --group dev pytest -q -n 2 tests/test_bugs.py tests/test_register_github.py 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 25%]
    ........................................................................ [ 51%]
    ........................................................................ [ 77%]
    .............................................................            [100%]
    277 passed in 85.53s (0:01:25)

### Call 6

Command:
    git diff -- tests/test_bugs.py tests/test_register_github.py | grep -E "^\+def test|^\+    def test"
Exit: 0
Stages: 0 0
Output:
    +def test_a_past_unknown_fix_is_filled_from_its_entry_on_github(tmp_path: Path, gh) -> None:
    +def test_a_fix_github_can_t_fill_is_counted_and_said(tmp_path: Path, gh, monkeypatch) -> None:
    +def test_a_file_register_s_unknown_fix_asks_github_nothing(tmp_path: Path, gh) -> None:
    +def test_a_close_on_issues_records_the_bug_as_its_entry_held_it(
    +def test_a_close_rerun_after_the_bug_is_retired_still_records_it(
    +def test_a_close_that_can_t_read_the_bug_records_unknown_and_says_why(
    +def test_a_bug_github_holds_no_entry_for_is_unknown_and_said(tmp_path, gh) -> None:
    +def test_a_fixed_bug_is_read_by_id_open_or_retired(tmp_path, gh) -> None:
    +def test_entries_of_raises_when_github_can_t_be_read(tmp_path, gh, monkeypatch) -> None:

