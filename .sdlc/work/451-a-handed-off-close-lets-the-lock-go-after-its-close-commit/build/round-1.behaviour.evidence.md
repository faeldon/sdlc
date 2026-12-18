# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c4a6b735-b731-4943-a190-2fc004e9eea5
Task: review

### Call 1

Command:
    cd .sdlc/work/451-*/ && ls; cat intent.md; ls build reviews 2>/dev/null; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; git log --oneline -5; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) | tail -15
Exit: 0
Output:
      awk '/^# How deep each thread/, /^_LOCK_DEPTH = /' "$f" | grep -q 'LOCK_RELEASE_ENV' &&
      fn _inherit_lock | grep -qF 'LOCK_RELEASE_ENV' &&
      fn _handoff | grep -qF 'LOCK_RELEASE_ENV' &&
      fn cmd_close | grep -qF 'LOCK_RELEASE_ENV' &&
      fn _run_close_steps | grep -qF 'LOCK_RELEASE_ENV' &&
      ! fn _inherit_lock | grep -qF 'waits on this process, for the life of the process' &&
      ! fn _inherit_lock | sed 's/with none, as an older parent passes it, it stands for the life of the process//' | grep -qF 'for the life of the process'
    ```
    f5daec8c Close 450-board-redesign
    d535537b Board redesign: header, machine strip, attention band and collapsible cards
    fabe36cb Close 449-machine-reading-carries-cpu-load
    15a2230c The machine reading carries the CPU load
    99dffe17 Close 448-run-a-hosts-deploys-after-each-landing
     AGENTS.md             |   6 +-
     scripts/closing.py    | 144 ++++++++++---
     tests/in_process.py   |   4 +
     tests/test_archive.py |   2 +-
     tests/test_modules.py |   4 +
     tests/test_train.py   | 549 +++++++++++++++++++++++++++++++++++++++++++++-----
     6 files changed, 636 insertions(+), 73 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/451-*/ && git diff HEAD~0 --stat | tail -1; git diff $(git merge-base HEAD main) -- scripts/closing.py AGENTS.md | head -400; grep -n "^def test.*\(handoff\|release\|lock\)" tests/test_train.py | head -40
Exit: 0
Output:
                 if name == "merge" and c.own_repo and _merged_scripts(main, before, trunk):
    -                # The rest runs as the code this merge brought.
    +                # The rest runs as the code this merge brought, which says when its `Close`
    +                # commit is made, and this hold is let go then (`_hand_back()`).
                     report["skipped"] = [n for n, _ in steps[i + 1 :]]
    -                return _handoff(main, [branch], "merged", report)
    +                return _handoff(main, [branch], "merged", report, release=hold.close)
         if c.plan["on"]:
             _step_push(c)
         elif nudge := sdlc._nudge(main, c.cfg):
    134:def test_the_lock_is_reentrant_in_a_thread_and_exclusive_across_threads(tmp_path) -> None:
    155:def test_close_holds_the_lock_from_its_merge_to_its_close(tmp_path, capsys, monkeypatch) -> None:
    317:def test_a_handed_off_close_frees_the_lock_after_its_close_commit(tmp_path) -> None:
    407:def test_the_handoff_asks_for_the_release_only_on_its_own_hold(tmp_path, monkeypatch) -> None:
    450:def test_the_handoff_passes_the_hold_and_the_child_takes_no_lock(tmp_path, monkeypatch) -> None:
    589:def test_after_the_release_the_childs_lock_is_real(tmp_path, monkeypatch) -> None:
    2991:def test_train_run_retries_a_step_that_met_gits_lock(tmp_path, capsys, monkeypatch) -> None:
    3006:def test_train_run_stops_naming_the_lock_once_its_tries_are_spent(
    3026:def test_only_a_landing_commands_own_words_meet_gits_lock(tmp_path, capsys, monkeypatch) -> None:
    4946:def test_the_loop_reports_released_holds(tmp_path, capsys, monkeypatch) -> None:

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_train.py -k "handed_off or handoff or after_the_release or holds_the_lock" tests/test_modules.py 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 43.59s

### Call 4

Command:
    f=scripts/closing.py; fn() { awk -v s="def $1(" 'index($0, s) == 1 {on = 1; print; next} on && /^(def |@|class )/ {exit} on {print}' "$f" | tr -s '[:space:]' ' '; }; fn _inherit_lock | grep -c 'for the life of the process'; fn _inherit_lock | grep -F 'waits on this process, for the life'; echo done
Exit: 0
Output:
    1
    done

