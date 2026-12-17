# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c0c26c11-9a12-44b6-add3-204f1f205f87
Task: review

### Call 1

Command:
    cd .sdlc/work/429-escape-figures-read-fairly-and-records-read-once && ls; ls build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null
Exit: 0
Output:
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## Escape findings read by names

    R9: the reference and the retro skill describe each escape's findings by `names`, call `on_paths`
    sharing a file, and the skill's layers read `names`; only a rewrite of that prose could undo it.

    ```sh
    for f in docs/REFERENCE.md skills/retro/SKILL.md; do tr -s '[:space:]' ' ' < "$f" | grep -qF 'each finding marked `names` when the bug' || exit 1; tr -s '[:space:]' ' ' < "$f" | grep -qE '`on_paths` [^.]*shares a file' || exit 1; done && tr
    ```

    ## Profile recorded

    R10: the change's notes hold the git reads one `retro()` made, before the memo and after it, each
    a table with its total; only deleting them could fail it.

    ```sh
    awk '/^## Git reads per retro\(\)/{on=1; next} /^## /{on=0} on' .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md | awk '/^### Before/{s="b"} /^### After/{s="a"} /^\| \*\*total\*\*/{t[s]=1} END{exit !(t["b"] && t["a"]
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/429-escape-figures-read-fairly-and-records-read-once && head -30 .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/build/round-1.gate.md; git status --short | head -30; for f in docs/REFERENCE.md skills/retro/SKILL.md; do tr -s '[:space:]' ' ' < "$f" | grep -cF 'each finding marked `names` when the bug'; tr -s '[:space:]' ' ' < "$f" | grep -cE '`on_paths` [^.]*shares a file'; done; tr -s '[:space:]' ' ' < skills/retro/SKILL.md | grep -cF 'no finding that `names` it'; awk '/^## Git reads per retro\(\)/{on=1; next} /^## /{on=0} on' .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md | awk '/^### Before/{s="b"} /^### After/{s="a"} /^\| \*\*total\*\*/{t[s]=1} END{exit !(t["b"] && t["a"])}'; echo $?
Exit: 0
Output:
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
     M docs/REFERENCE.md
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/retro/SKILL.md
     M tests/test_bugs.py
     M tests/test_factory_eval.py
     M tests/test_retro.py
    ?? .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/
    1
    1
    1
    1
    1
    0

### Call 3

Command:
    git diff --stat | tail -3; grep -n "def test_.*\(by_close\|horizon\|names\|memo\)" tests/test_retro.py tests/test_bugs.py | head -30
Exit: 75
Output:
    429-escape-figures-read-fairly-and-records-read-once: the machine's slots stayed short for 301.8s, so the command didn't run

### Call 4

Command:
    grep -n "def test_.*\(by_close\|horizon\|names\|memo\)" tests/test_retro.py tests/test_bugs.py | head -30
Exit: 75
Output:
    429-escape-figures-read-fairly-and-records-read-once: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 5

Command:
    grep -n "def test_.*\(by_close\|horizon\|names\|memo\)" tests/test_retro.py tests/test_bugs.py | head -30
Exit: 0
Output:
    tests/test_retro.py:7005:def test_memory_dominates_when_it_held_the_more() -> None:
    tests/test_retro.py:7176:def test_the_speed_text_names_classes_and_the_mix(tmp_path: Path) -> None:
    tests/test_retro.py:7287:def test_the_memo_is_closed_after_retro_returns_or_raises(
    tests/test_retro.py:7315:def test_evidence_runs_with_no_memo_open(tmp_path: Path, monkeypatch) -> None:
    tests/test_retro.py:7345:def test_retro_commit_never_opens_the_memo() -> None:
    tests/test_retro.py:7352:def test_the_memo_changes_no_figure(tmp_path: Path, monkeypatch) -> None:
    tests/test_bugs.py:195:def test_bugs_lists_by_path_and_names_the_change_that_last_touched_one(
    tests/test_bugs.py:506:def test_a_worktree_files_the_entries_it_names_on_main(tmp_path: Path, capsys) -> None:
    tests/test_bugs.py:919:def test_a_finding_names_a_bug_when_either_cites_the_other(
    tests/test_bugs.py:945:def test_a_finding_names_an_escape_only_when_the_bug_cites_it(
    tests/test_bugs.py:957:def test_a_fixed_bug_s_text_is_read_at_its_fix(tmp_path: Path, filed: bool, names) -> None:
    tests/test_bugs.py:1062:def test_the_escape_rate_by_close_counts_bugs_by_their_change_s_window(tmp_path: Path) -> None:
    tests/test_bugs.py:1082:def test_the_report_names_each_escape_reading(tmp_path: Path) -> None:
    tests/test_bugs.py:1129:def test_the_rate_by_version_counts_a_bug_within_the_horizon(tmp_path: Path, monkeypatch) -> None:
    tests/test_bugs.py:1141:def test_a_version_short_of_the_horizon_is_not_yet(tmp_path: Path, monkeypatch) -> None:
    tests/test_bugs.py:1156:def test_without_two_retrospectives_the_window_before_has_no_by_close_reading(
    tests/test_bugs.py:1213:def test_fixes_names_bugs_by_id_never_by_title(tmp_path: Path) -> None:
    tests/test_bugs.py:1224:def test_bugs_names_the_change_that_fixes_each(tmp_path: Path, capsys) -> None:
    tests/test_bugs.py:1238:def test_close_retires_an_untagged_seed_its_idea_line_names(tmp_path: Path, ref) -> None:
    tests/test_bugs.py:1250:def test_check_is_quiet_on_an_untagged_seed_a_change_names(tmp_path: Path) -> None:

### Call 6

Command:
    uv run --group dev pytest tests/test_bugs.py -q -k "by_close or horizon or version or names or fixed_bug or older or report_names or without_two" -n 1 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............................                                            [100%]
    29 passed in 17.67s

### Call 7

Command:
    uv run --group dev pytest tests/test_retro.py -q -k "memo or evidence_runs or retro_commit_never" -n 1 2>&1 | tail -8
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is un)
Output:
    The server-side auto mode classifier gave no verdict for Bash: a hook changed this call's input after auto mode reviewed it, so the review does not cover what would run. This is not a judgment that the action is unsafe. The hook produced th

### Call 8

Command:
    uv run --group dev pytest tests/test_retro.py -q -k "memo or evidence_runs or retro_commit_never" -n 1 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 10.39s

