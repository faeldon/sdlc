# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 558059c8-4873-4c3f-8110-c368fa627b89
Task: review

### Call 1

Command:
    cd .sdlc/work/737-*; ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat build/round-1.gate.md | head -30; cat checks.md; cat decisions.md 2>/dev/null | head -20; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    ```sh
    grep -qF 'read directly' docs/REFERENCE.md
    grep -cF 'one `done` is skipped' scripts/register_github.py | grep -qx 0
    ```
    # Decisions

    - [ ] D1 (builder round 1, default): Should a copy with the same text, on an idea's or a bug's own issue other than the retired one's, have that issue unlabelled and closed too? Going ahead with yes.
      - OPTION: close it as the retired entry's own is — no open seed issue is left holding only a retired comment; it is one more write the spec doesn't name
      - OPTION: mark the comment alone — the narrowest reading of R6; the issue stays open with a seed label and nothing in it
      - WHY: R6 clears the entry, and an open seed issue with nothing in it is what a stop leaves behind
      - REASON: spec
    - [ ] D2 (builder round 1, default): Should a rename's rerun need this edit's `file:` key on record in both of `plan()`'s cases, not only the first? Going ahead with yes.
      - OPTION: need it in both — no fresh filing of an id ever turns into a rename; a stop always records that key before any write, so no rerun is missed
      - OPTION: need it only in the first, as the spec words it — any copy holding this text renames, even on a filing never sent before
      - WHY: only a stopped run's own filing should be renamed, and the key is always recorded before the post
      - REASON: spec
    da54f06c Close 692-idle-names-holds-and-stalls
    3a8201f7 Idle time names its holds and its stalls
    5766f67b Close 690-release-and-record-landings-in-their-own-modules

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/737-register-writes-check-the-issue-before-they-skip; git status --short | head -20; grep -cF 'read directly' docs/REFERENCE.md; grep -cF 'one `done` is skipped' scripts/register_github.py; grep -n "^def test.*\(another_clone_made\|hand_edit_on_github\|two_clones_moving\|lagging_listing_reruns\|stopped_move_finishes\|retiring_an_entry_held\|strangers_copy\|renamed_entrys_issue\|stopped_rename\|renamed_entry_on_a_filed\|set_back_are_posted\|nothing_in_dispute\|unreadable_issue\|send_record_from_before\|stopped_return_to\)" tests/test_register_github.py
Exit: 0
Output:
     M tests/fake_gh.py
     M tests/test_register_github.py
    ?? .sdlc/work/
    1
    0
    472:def test_a_lagging_listing_reruns_no_landed_write(tmp_path, gh, capsys, monkeypatch, case) -> None:
    1857:def test_a_stopped_return_to_an_earlier_value_reruns_once(
    1960:def test_an_edit_another_clone_made_between_is_written_over(tmp_path, gh, capsys, what) -> None:
    1975:def test_a_hand_edit_on_github_is_put_back(tmp_path, gh, capsys) -> None:
    1996:def test_two_clones_moving_a_nit_keep_it(tmp_path, gh, capsys) -> None:
    2018:def test_a_strangers_copy_never_stands_for_a_post(tmp_path, gh, capsys, state) -> None:
    2043:def test_a_run_with_nothing_in_dispute_reads_no_issue(tmp_path, gh, capsys, monkeypatch) -> None:
    2076:def test_an_unreadable_issue_stops_the_write(tmp_path, gh, capsys, monkeypatch) -> None:
    2099:def test_a_send_record_from_before_still_reads(tmp_path, gh, capsys) -> None:
    2148:def test_a_stopped_move_finishes_on_one_issue(tmp_path, gh, capsys, monkeypatch, case, stop):
    2185:def test_retiring_an_entry_held_twice_clears_it(tmp_path, gh, capsys, texts) -> None:
    2237:def test_a_renamed_entrys_issue_follows_it(tmp_path, gh, capsys, monkeypatch) -> None:
    2259:def test_a_stopped_rename_finishes_under_one_id(tmp_path, gh, capsys, monkeypatch, stop) -> None:
    2286:def test_a_renamed_entry_on_a_filed_issue_keeps_its_words(tmp_path, gh, capsys, monkeypatch):
    2301:def test_notes_and_verdicts_set_back_are_posted(tmp_path, gh, what) -> None:

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/737-register-writes-check-the-issue-before-they-skip; uv run --group dev pytest -q -p no:cacheprovider tests/test_register_github.py -k "another_clone_made or hand_edit_on_github or two_clones_moving or lagging_listing_reruns or stopped_move_finishes or retiring_an_entry_held or strangers_copy or renamed_entrys_issue or stopped_rename or renamed_entry_on_a_filed or set_back_are_posted or nothing_in_dispute or unreadable_issue or send_record_from_before or stopped_return_to" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ..................................                                       [100%]
    34 passed, 91 deselected in 11.02s

