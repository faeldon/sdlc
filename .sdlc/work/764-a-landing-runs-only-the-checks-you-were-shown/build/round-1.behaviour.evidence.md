# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 783c139f-baa7-4d35-bcca-efcabea65503
Task: review

### Call 1

Command:
    cd .sdlc/work/764-*/ && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline 363ac61..HEAD | head; git diff --stat 363ac61e1b20bcc8e7046bd1fac377361e8eadd5 HEAD | tail -20
Exit: 0
Stages: 0 0
Output:
       train's patch round; and a landing that stops after a close gave a `released_problem`.
    [31m[bat error][0m: 'checks.md': No such file or directory (os error 2)
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 4ac931d047279f1eae9ebfc98e5f8bd9fb143c47
    Changed: d397ece600fbcf7dc12b99ca1816397e3425ddd1f5779ebfadffce6dbf3064f1
    Build: 67c98b4e4b196295
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 439.6s, ended 2026-12-31T00:48:49Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/764-*/ && git diff 363ac61 --stat | tail -15; cd plugins/factory/scripts && python3 -I - <<'E'
    import importlib.util,sys
    sys.path.insert(0,'.')
    E
    grep -n "def read_only_command" -A60 landing.py | head -120
Exit: 0
Stages: 0 0
Output:
    2682-            prefix = len(name) - 2 >= GREP_FOLLOWS_MIN
    2683-            if program in GREPS and (
    2684-                (prefix and any(long.startswith(name) for long in GREP_FOLLOWS_LONG))
    2685-                or (short and follows & set(word[1:]))
    2686-                or (word.startswith("-") and GREP_FOLLOWS_ACTION in word)
    2687-                or word == GREP_FOLLOWS_ACTION
    2688-            ):
    2689-                return f"`{word}` makes grep follow symlinks, which can lead out of the checkout"
    2690-            if program in GREPS and (name in GREP_REFUSED_LONG or word.startswith("---")):
    2691-                return (
    2692-                    f"`{word}` makes grep (ugrep) run a program, write a file, or read options "
    2693-                    f"or file names from one"
    2694-                )
    2695-            values = [word]
    2696-            if word.startswith("-"):
    2697-                values = [word.partition("=")[2]] if "=" in word else []
    2698-                if not values and not word.startswith("--") and len(word) > 2:
    2699-                    values = [word[2:]]
    2700-                if program in GREPS and short:
    2701-                    values += [word[i + 1 :].lstrip("=") for i in range(2, len(word))

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/764-*/ && grep -n "read_only_command\|^def _factory\|spec_from" tests/land_helpers.py | head; grep -n "linebreak\|splitlines\|line break" plugins/factory/scripts/patch_round.py | head
Exit: 0
Stages: 0 0
Output:
    51:    for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
    98:    for line in out.splitlines():
    179:    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    213:        lines = path.read_text(encoding="utf-8").splitlines()
    393:    whose name holds a character `str.splitlines()` breaks on, which is how the record is read
    397:        return len(f"{c}.".splitlines()) > 1
    404:            return (f"the untracked file `{shown}` has a line break in its name, which the "
    690:    lines = mark.read_text(encoding="utf-8").splitlines()
    756:    for line in path.read_text(encoding="utf-8").splitlines():
    815:    for line in out.splitlines():

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/764-*/ && d=$(mktemp -d) && cat > /tmp/b764.py <<'E'
    import importlib.util,sys,types
    from pathlib import Path
    sys.path.insert(0,"plugins/factory/scripts")
    src=Path("plugins/factory/scripts/landing.py")
    print(src.read_text()[:0])
    E
    SDLC_CPUS=2 timeout 600 uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_train_loop.py tests/test_patch_round.py -k "grep or ugrep or line_break or linebreak or released_problem or shown or harmless or unreadable" 2>&1 | tail -15
Exit: 0
Output:
    ........................................................................ [ 78%]
    ....................                                                     [100%]
    92 passed, 194 deselected in 6.17s

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/764-*/ && grep -rn "rf/etc\|rnf\|-rf" tests/*.py | head -5; grep -n "^def test.*\(line_break\|released\|checks_changed\|edited\|vouch\)" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_board.py:9043:def test_the_gate_of_the_round_under_way_is_ticked_only_on_its_vouched_pass(
    tests/test_evidence_record.py:254:def test_each_run_appends_a_vouched_record(tmp_path, capsys, monkeypatch) -> None:
    tests/test_evidence_record.py:448:def test_an_edited_record_is_not_read(tmp_path, capsys, monkeypatch) -> None:
    tests/test_evidence_record.py:566:def test_a_two_line_note_with_one_line_deleted_stays_unvouched(tmp_path) -> None:
    tests/test_evidence_record.py:1022:def test_an_answer_record_is_a_vouched_record(tmp_path) -> None:
    tests/test_evidence_record.py:1382:def test_a_line_break_inside_a_call_stays_in_its_line() -> None:
    tests/test_evidence.py:59:def test_no_tags_is_one_unreleased_window():
    tests/test_factory_agent.py:385:def test_a_session_start_is_never_added_to_an_edited_file(tmp_path) -> None:
    tests/test_factory_agent.py:1884:def test_an_answer_added_to_an_unvouched_record_records_nothing(tmp_path, capsys, monkeypatch):
    tests/test_factory_agent.py:2210:def test_a_delivered_direction_is_recorded_and_vouched(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_agent.py:2232:def test_an_unvouched_directed_record_delivers_nothing(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_agent.py:2640:def test_the_build_task_records_its_report_s_skips_vouched(tmp_path, capsys, monkeypatch):
    tests/test_factory_edits.py:260:def test_a_persons_write_row_vouches_no_record(tmp_path, capsys):
    tests/test_factory_loop.py:3698:def test_an_unvouched_or_hollow_mark_finishes_nothing(tmp_path, capsys, spoil) -> None:
    tests/test_factory_park.py:513:def test_park_clear_removes_an_unvouched_record(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_seed.py:1004:def test_open_seed_carries_no_session_rows_it_couldnt_vouch(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_spike.py:778:def test_a_spike_resumes_on_its_tip_not_an_edited_base(tmp_path, capsys) -> None:
    tests/test_factory_spike.py:795:def test_a_spike_end_never_hands_git_an_edited_base(tmp_path, capsys) -> None:
    tests/test_factory_stop.py:572:def test_an_unvouched_stop_record_stops_and_a_spent_one_reads_as_nothing(tmp_path, capsys):
    tests/test_factory_ui.py:717:def test_a_forged_line_for_another_role_is_never_vouched(tmp_path, capsys, claude) -> None:

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/764-*/ && git diff 363ac61 -- tests | grep -n "grep" | head; git diff 363ac61 -- plugins/factory/scripts/landing.py | sed -n 1,140p
Exit: 0
Stages: 0 0
Output:
         must each pass
         `read_only_command()` (`off_list` names those that don't, which stops it before any agent),
         and the approver's judgement of the file as it stands (`read_checks_record()`, current when
    -    its `Judged:` hash is the file's) must open `CHECKS: HARMLESS`: missing or stale, `checks`;
    +    its `Judged:` hash is the file's, and read only when the records ledger vouches for it, 764)
    +    must open `CHECKS: HARMLESS`: missing, unvouched or stale, `checks`;
         anything else, not clear, with its words. A state from before `checks_sha` approved
         nothing, so every check counts as changed. Removed checks run nothing; the approver is told."""
         sha = checks_sha(folder)
    @@ -2791,7 +2807,9 @@ def checks_clearance(tree: Path, folder: Path, mine: dict) -> dict:
         if out["off_list"]:
             listed = "; ".join(f"{c['name']}: `{c['command']}` ({c['why']})" for c in out["off_list"])
             return {**out, "why": f"{CHANGED}, and a changed check isn't read-only: {listed}"}
    -    record = read_checks_record(factory.land_checks_path(folder, factory.land_round(folder) or 1))
    +    path = factory.land_checks_path(folder, factory.land_round(folder) or 1)
    +    # A reply the script didn't file is none (764): the approver is asked again.
    +    record = read_checks_record(path) if factory.vouched(tree, folder, path) else None
         if record is None or record["judged"] != sha[:16]:
             return {**out, "step": "checks", "why": f"{CHANGED}: the approver judges what changed"}
         if record["answer"] == "HARMLESS":

