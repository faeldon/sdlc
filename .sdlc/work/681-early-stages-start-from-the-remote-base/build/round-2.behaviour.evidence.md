# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ad2604d3-9747-48c7-ae5d-f2862ebea6ea
Task: review

### Call 1

Command:
    ls .sdlc/work/681-early-stages-start-from-the-remote-base .sdlc/work/681-early-stages-start-from-the-remote-base/build; cat .sdlc/work/681-early-stages-start-from-the-remote-base/build/round-*.gate.md | head -40; grep -n "Starting from the remote" -A12 docs/REFERENCE.md; cat .sdlc/work/681-early-stages-start-from-the-remote-base/checks.md
Exit: 0
Output:
    > reads each section's name, that line and that block, nothing else.

    ## The docs say the base is pulled

    R20: AGENTS.md, the two docstrings, REFERENCE.md and the three skills say what now moves before a
    yes; only an edit of that prose could fail it.

    ```sh
    grep -qF '**Writes before a WAIT.** Eleven' AGENTS.md
    grep -qF '(`closing.pull_base()`)' AGENTS.md
    grep -qF 'with no WAIT outside the eleven above' AGENTS.md
    grep -qzE 'the local base moves only forward,[[:space:]]+only to[[:space:]]+what the remote already holds' scripts/sdlc.py
    grep -qzE 'the local base moves only[[:space:]]+forward, only to what the remote already holds' scripts/closing.py
    grep -qF "**Starting from the remote's base.**" docs/REFERENCE.md
    grep -qzE "later steps read the pulled base's config" docs/REFERENCE.md
    grep -qzE '`new`[[:space:]]+prints one line' docs/REFERENCE.md
    grep -qF 'Its `pull`:' skills/ship/SKILL.md
    grep -qzE 'the pull of `git.base`[[:space:]]+from the remote' skills/intent/SKILL.md
    grep -qzE 'first pulls the base from the[[:space:]]+remote' plugins/factory/skills/build/SKILL.md
    ```

### Call 2

Command:
    grep -n "RUNNING_CODE" scripts/closing.py | head -5; grep -n "def test.*pull" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_adoption.py:825:def test_the_plugins_own_pull_request_is_proposed_through_both_handoffs(
    tests/test_adoption.py:849:def test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs(
    tests/test_base_pull.py:118:def test_base_pulls_before_it_brings_the_branch_up(tmp_path: Path, capsys) -> None:
    tests/test_base_pull.py:142:def test_base_reports_the_pull(tmp_path: Path, capsys, state: str) -> None:
    tests/test_base_pull.py:194:def test_a_pull_that_cant_move_the_base_leaves_it_and_says_why(
    tests/test_base_pull.py:241:def test_new_pulls_only_the_base_it_branches_from(tmp_path: Path, capsys, monkeypatch) -> None:
    tests/test_base_pull.py:274:def test_the_pull_fetches_outside_the_main_lock(tmp_path: Path, capsys, monkeypatch) -> None:
    tests/test_base_pull.py:313:def test_the_own_repo_pulls_what_runs_nothing(tmp_path: Path, capsys, monkeypatch) -> None:
    tests/test_base_pull.py:322:def test_a_pull_runs_no_deploy(tmp_path: Path, capsys) -> None:
    tests/test_base_pull.py:335:def test_new_prints_the_pull_in_one_line(tmp_path: Path, capsys, state: str) -> None:
    tests/test_base_pull.py:355:def test_the_pull_line_is_read_as_new_writes_it() -> None:
    tests/test_board.py:8460:def test_the_drawer_links_a_waiting_change_s_pull_request() -> None:
    tests/test_board.py:8832:def test_the_remote_section_shows_each_teammate_s_pull_request() -> None:
    tests/test_checkout.py:499:def test_a_pull_request_that_isn_t_read_is_said(
    tests/test_checkout.py:545:def test_a_pull_request_a_teammate_pushed_to_is_still_the_change_s(
    tests/test_checkout.py:628:def test_status_says_a_pull_request_was_opened_elsewhere() -> None:
    tests/test_factory_gate.py:1659:def test_fresh_reports_the_base_it_pulled(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_seed.py:1055:def test_open_seed_reports_the_pull_new_made(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_seed.py:1075:def test_open_seed_reports_no_pull_without_a_remote(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land_pr.py:312:def test_status_and_the_board_show_a_change_waiting_on_its_pull_request(

### Call 3

Command:
    uv run --group dev pytest tests/test_base_pull.py -q -p no:xdist 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ..........................                                               [100%]
    26 passed in 7.56s

