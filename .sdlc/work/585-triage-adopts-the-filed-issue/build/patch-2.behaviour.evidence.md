# Evidence: reviews/patch-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e2f32644-251c-4b87-9528-dbccf1467a02
Task: patch-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue; git diff b8fc22c99e780df7f2fdc1b4ec72eff037e76b91 --stat; git diff b8fc22c99e780df7f2fdc1b4ec72eff037e76b91 -- scripts/register_github.py; cat .sdlc/work/585-triage-adopts-the-filed-issue/build/patch-2.md; ls .sdlc/work/585-triage-adopts-the-filed-issue/build/ ; cat .sdlc/work/585-triage-adopts-the-filed-issue/build/land-2.gate.md | tail -60
Exit: 0
Output:
        The remote gate's failures:
        FAILED tests/test_register_github.py::test_triage_on_issues - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_an_idea_filed_from_an_issue_is_held_on_it - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_an_adopted_issue_is_read_as_its_seed - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_a_change_takes_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_a_dropped_change_gives_the_filed_issue_back - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_preflight_names_a_filed_own_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[mark-removed] - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[seed-marker-planted] - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_a_planted_seed_marker_still_gets_the_filed_mark - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_an_own_issue_closed_before_start_keeps_its_signal - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_triage_tells_an_adopted_issue_once - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_archive.py::test_sync_and_close_keep_the_filed_text - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_intake.py::test_intake_never_offers_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        Remote gate red (red at gate (3): pytest, gate (2): pytest): run 51927935024
        check.sh --failed: running the whole check: attempt 1's tail names 19 test ids for 1 failed

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue; sed -n 615,665p scripts/register_github.py; grep -n "def once" -A25 scripts/register_github.py | head -50; uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_intake.py "tests/test_archive.py::test_sync_and_close_keep_the_filed_text" 2>&1 | tail -5; cat .sdlc/work/585-triage-adopts-the-filed-issue/checks.md
Exit: 0
Output:
    ```

    ## reference-names-the-filed-issue

    R14: `docs/REFERENCE.md`'s table row and *Issues people file* say the same, and that an adopted
    issue's body is never read and is kept below `<!-- sdlc:filed -->`; only rewording them could fail
    it.

    ```sh
    f=docs/REFERENCE.md; j=$(tr -s '[:space:]' ' ' < "$f"); n=$(printf '%s' "$j" | grep -o 'held on that issue itself' | wc -l); m=$(printf '%s' "$j" | grep -o 'no second issue' | wc -l); test "$n" -ge 2 && test "$m" -ge 2 && printf '%s' "$j" |
    ```

    ## contributing-names-the-tracker-calls

    R14: `docs/CONTRIBUTING.md`'s *Writing a tracker* names `issue()`, `mark()`'s `label=` and
    `keep_from`; only rewording it could fail it.

    ```sh
    j=$(tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md); printf '%s' "$j" | grep -qF -- '- `issue(number)`:' && printf '%s' "$j" | grep -qF 'close=None, label=True)`' && printf '%s' "$j" | grep -qF '`keep_from`'
    ```

