# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9d0998d3-e371-47d5-b970-4ebc3de7c459
Task: review

### Call 1

Command:
    git diff 36059f8 --stat | tail -5; grep -n "_copy_lock" -n scripts/register_github.py | head; sed -n 180,260p scripts/register_github.py; cat .sdlc/work/807-*/build/round-2.gate.md | head -20
Exit: 0
Stages: 0 0
Output:
            issue, _ = tracker.issue(int(number))
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: c21fe3736d2e89a7a0af84eb54688f5385d04c3a
    Changed: 3e5c9d62901ef20530a6e9a653292e7b59a53a9b98590ab9355b81e62a2d5689
    Weighed: round_check 495.0s here, round_remote 65.1s overhead, so remote
    Remote: round_remote
    Build: 254018f61de77199
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 342.2
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

### Call 2

Command:
    grep -n "ENOLCK\|_lock" tests/test_register_github.py | head; uv run --group dev pytest tests/test_register_github.py -q -n 2 2>&1 | tail -4; ls .sdlc/work/807-*/; grep -n "^## " -A6 .sdlc/work/807-*/checks.md | head -60
Exit: 0
Stages: 0 0
Output:
    3153:        with sdlc.closing._main_lock(root):
    3171:def test_a_lock_that_can_t_be_made_leaves_the_copy_as_today(tmp_path, gh, monkeypatch, how):
    3172:    """807: with no lock file to be had, or a lock the filesystem refuses (`ENOLCK` on NFS), the
    3184:        monkeypatch.setattr(sdlc.closing, "_lock", refused)
    ........................................................................ [ 35%]
    ........................................................................ [ 71%]
    ..........................................................               [100%]
    202 passed in 68.43s (0:01:08)
    build
    checks.md
    intent.md
    reviews
    runs
    13:## The tracker's issue() names all four of the register's reads
    14-
    15-Only a revert of its docstring could fail it: the words are prose, read by no code.
    16-
    17-```sh
    18-grep -qzE 'reads[[:space:]]+it[[:space:]]+four[[:space:]]+ways' scripts/trackers/github.py
    19-grep -qzE 'listing.s[[:space:]]+place[[:space:]]+[(]`fresh[(][)]`,[[:space:]]+783[)]' scripts/trackers/github.py

### Call 3

Command:
    cat .sdlc/work/807-*/checks.md; grep -c "reads it four ways\|reads\s*it" scripts/trackers/github.py; grep -n "four" scripts/trackers/github.py | head -3; git diff 36059f8 --stat | head -8
Exit: 0
Stages: 0 0
Output:
    ## The tracker's issue() names all four of the register's reads

    Only a revert of its docstring could fail it: the words are prose, read by no code.

    ```sh
    grep -qzE 'reads[[:space:]]+it[[:space:]]+four[[:space:]]+ways' scripts/trackers/github.py
    grep -qzE 'listing.s[[:space:]]+place[[:space:]]+[(]`fresh[(][)]`,[[:space:]]+783[)]' scripts/trackers/github.py
    grep -cF 'reads it three ways' scripts/trackers/github.py | grep -qx 0
    ```
    5
    1171:        None), or (None, why). Read-only. The register reads it four ways: an issue someone filed,
     docs/CONTRIBUTING.md          |   2 +-
     docs/REFERENCE.md             |   6 +-
     scripts/register_github.py    |  52 +++++++++++++--
     scripts/sdlc.py               |  11 ++--
     scripts/trackers/github.py    |   7 +-
     skills/uninstall/SKILL.md     |   7 +-
     tests/test_groom.py           |   6 +-
     tests/test_modules.py         |   1 +

### Call 4

Command:
    sed -n 1169,1176p scripts/trackers/github.py | cat -A | cut -c1-130 | head -8
Exit: 0
Stages: 0 0 0 0
Output:
    ····def·issue(self,·number:·int)·->·tuple[dict·|·None,·str·|·None]:␊
    ········"""Issue·`number`·as·GitHub·has·it·now,·in·any·state,·as·`_holder()`·gives·one:·(issue,␊
    ········None),·or·(None,·why).·Read-only.·The·register·reads·it·four·ways:·an·issue·someone·filed,␊
    ········before·it·holds·an·entry·there·(`filed()`,·585);·whether·a·write·recorded·as·made·landed,␊
    ········where·the·listing·doesn't·show·it·(`_shown()`,·737);·whether·a·post·recorded·as·sent␊
    ········landed·(`_post_once()`,·737);·and·each·issue·a·write·touched·lately,·in·a·lagging␊
    ········listing's·place·(`fresh()`,·783)."""␊
    ········seen·=·self._view(str(int(number)),·self.HOLDER_FIELDS)␊

