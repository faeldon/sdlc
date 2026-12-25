# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e1f6a63e-dbf8-40fa-940e-4239c8ce9f2b
Task: rework

### Call 1

Command:
    cat .sdlc/work/558-register-on-github-issues/reviews/round-1/verified.md | head -40; sed -n 200,270p tests/test_register_github.py; sed -n 405,475p tests/test_register_github.py
Exit: 0
Output:
            _seeded(tmp_path, _holders())
            (tmp_path / "gh.json").rename(state)
            monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(k))
            assert _commit(root, capsys, _edit(root, edits))[0] == 1, k
            monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
            code, report = _commit(root, capsys, _edit(root, edits))
            assert code == 0, (k, report)
            got = json.loads(state.read_text())
            assert got["issues"] == want["issues"], k
            assert sorted(map(str, _writes(got))) == sorted(map(str, _writes(want))), k


    # ---------------------------------------------------------------- R9


    def test_ids_on_issues(tmp_path, gh, capsys, monkeypatch) -> None:
        root = _repo(tmp_path)
        held = _holders()
        gone = _issue(
            9,

### Call 2

Command:
    grep -n "authorAssociation\|FAKE_GH_FAIL_AFTER" tests/conftest.py | head; grep -n "\"association\"" scripts/trackers/github.py | head
Exit: 0
Output:
    380:        out["authorAssociation"] = os.environ.get("FAKE_GH_ASSOC", "OWNER")
    384:# FAKE_GH_FAIL_AFTER=n: the nth call that writes does its write, then fails, as a network that
    389:    fail_now = st["writes"] == int(os.environ.get("FAKE_GH_FAIL_AFTER") or 0)
    697:    monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
    833:                "association": c.get("authorAssociation") or "NONE",

### Call 3

Command:
    grep -n "^def _issues" -A6 tests/test_register_github.py
Exit: 0
Output:
    699:def _issues(state: dict) -> dict[int, dict]:
    700-    return {i["number"]: i for i in state["issues"]}
    701-
    702-
    703-def _new(root: Path, capsys, slug: str, seed: str, worktree: bool = True) -> tuple[int, str]:
    704-    capsys.readouterr()
    705-    code = sdlc.cmd_new(root, slug, 1, None, worktree=worktree, seed=seed)

### Call 4

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_a_hostile_comment_changes_no_neighbour[strangers-retired-mark]" "tests/test_register_github.py::test_a_strangers_retired_mark_steers_no_retirement"
Exit: 1
Output:
            read as where the bug went: the rerun of a stopped retirement closes the bug's own issue and
            leaves the idea's open, labelled as it was."""
            root = _repo(tmp_path)
            held = _holders()
            held[0]["comments"].append(_comment(1, 9, sdlc.register_github.retired_comment(
                "2026-12-01-2", BUG, "→ retired: declined"), "NONE", "stranger"))  # fmt: skip
            _seeded(tmp_path, held)
            monkeypatch.setenv("FAKE_GH_FAIL_AFTER", "1")
            assert _commit(root, capsys, _edit(root, "Retire 2026-12-01-2: declined\n"))[0] == 1
            monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
            code, report = _commit(root, capsys, _edit(root, "Retire 2026-12-01-2: declined\n"))
    >       assert code == 0, report
    E       AssertionError: {'commit': None, 'entries': [], 'refusals': ["Retire 2026-12-01-2: declined: a bug's reason is one of duplicate|not-a-bug|wontfix|cant-reproduce"], 'done': []}
    E       assert 1 == 0

    tests/test_register_github.py:484: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_a_hostile_comment_changes_no_neighbour[strangers-retired-mark]
    FAILED tests/test_register_github.py::test_a_strangers_retired_mark_steers_no_retirement
    2 failed in 1.14s

### Call 5

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_a_strangers_retired_mark_steers_no_retirement" 2>&1 | grep -E "^E  |passed|failed"
Exit: 0
Output:
    E       AssertionError: {'commit': None, 'entries': [{'action': 'Retire', 'id': '2026-12-01-2'}], 'refusals': ["the register wasn't all writte... api failed editing comment 2: boom: the answer was lost. Run it again: what was written is ski
    E       assert (1 == 1 and not ["the register wasn't all written on GitHub: gh api failed editing comment 2: boom: the answer was lost. Run it again: what was written is skipped"])
    1 failed in 0.65s

### Call 6

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_a_strangers_retired_mark_steers_no_retirement" 2>&1 | grep -E "^E  |passed|failed"
Exit: 0
Output:
    E       AssertionError: {'number': 1, 'title': 'Reopen drafts', 'url': 'https://github.com/o/r/issues/1', 'state': 'CLOSED', ...}
    E       assert ('CLOSED' == 'OPEN'
    E
    E         - OPEN
    E         + CLOSED)
    1 failed in 0.77s

### Call 7

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_a_hostile_comment_changes_no_neighbour" "tests/test_register_github.py::test_a_strangers_retired_mark_steers_no_retirement"
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed in 2.41s

### Call 8

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_register_github.py::test_a_hostile_comment_changes_no_neighbour[strangers-retired-mark]" "tests/test_register_github.py::test_a_strangers_retired_mark_steers_no_retirement" 2>&1 | grep -E "^E  |passed|failed"
Exit: 0
Output:
    E       AssertionError: []
    E       assert False
    E        +  where False = any(<generator object test_a_hostile_comment_changes_no_neighbour.<locals>.<genexpr> at 0x109597030>)
    E       AssertionError: {'number': 1, 'title': 'Reopen drafts', 'url': 'https://github.com/o/r/issues/1', 'state': 'CLOSED', ...}
    E       assert ('CLOSED' == 'OPEN'
    E
    E         - OPEN
    E         + CLOSED)
    2 failed in 0.81s

### Call 9

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_register_github.py "tests/test_board.py::test_the_board_reads_the_register_cache" "tests/test_factory_seed.py::test_the_factory_reads_the_register_through_sdlc_on_issues" "tests/test_autopilot.py::test_autopilot_reads_the_register_through_sdlc_on_issues"
Exit: 0
Output:
    .......................................                                  [100%]
    39 passed in 63.19s (0:01:03)

### Call 10

Command:
    git grep -n "COLLABORATOR" -- docs AGENTS.md README.md plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    git grep -n -i "member\|untrusted" -- docs/REFERENCE.md | grep -i "register\|comment\|issue" | head
Exit: 0
Output:
    docs/REFERENCE.md:1125:Only a comment by the repo's owner, a member or a collaborator is read, and one entry a comment: a

### Call 12

Command:
    sed -n 1118,1132p docs/REFERENCE.md
Exit: 0
Output:
    | An issue labelled `sdlc:idea` or `sdlc:bug` | one idea or bug: its body opens `<!-- sdlc:seed:<id> -->` and is a summary, never read back; its first comment, opening `<!-- sdlc:entry:<id> -->`, is the entry, word for word |
    | An issue labelled `sdlc:nit`, titled `Nits: <theme>` | one theme's open nits, a comment each; the body opens `<!-- sdlc:nits:<theme> -->` and lists them |
    | `theme:<theme>` and `priority:<word>` labels | mirrored from the entry's lines; the comment decides |
    | A comment opening `<!-- sdlc:retired:<id> -->` or `<!-- sdlc:moved:<id> -->` | an entry retired, with why, or a nit moved to another theme's issue; read as no entry |
    | A comment opening `<!-- sdlc:notes:<id> -->` | the seed's design notes, never part of the entry |
    | A comment opening `<!-- sdlc:verdict -->` | triage's verdict on that issue, `Triaged: verdict=<word> ref=<ref>`, in place of the `Sdlc-Triaged:` trailer |

    Only a comment by the repo's owner, a member or a collaborator is read, and one entry a comment: a
    comment anyone else wrote, an entry past 20,000 characters, a second entry in one comment or an id
    two comments hold are `vet` problems, never entries. `entries`, `inbox-commit`, `status`, the
    board, ship, close, triage and the retrospective all read and write through it, and so do the
    factory's readers. Filing an idea or a bug opens its issue; a nit goes on its theme's open issue,
    opened if there is none. An edit edits the comment in place; retiring marks it retired, takes the
    seed label off for `sdlc:retired`, and closes an idea's or a bug's issue (a theme's once it holds no
    nit). Ids are still `YYYY-MM-DD-N`, the next one counted over every comment GitHub holds, a retired

### Call 13

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    492 files already formatted

### Call 14

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 558 > /tmp/558-check-r2.log 2>&1
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    grep -E "Remote gate|Validation|failed|error" /tmp/558-check-r2.log
Exit: 0
Output:
    Remote gate run 51792868070 dispatched
    Remote gate passed: run 51792868070
    ✔ Validation passed
    ✔ Validation passed

