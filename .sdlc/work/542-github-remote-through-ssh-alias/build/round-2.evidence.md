# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 649ef401-0eb6-485b-95b3-4cf503ea4b74
Task: rework

### Call 1

Command:
    cat .sdlc/work/542-github-remote-through-ssh-alias/reviews/round-1/verified.md; cat .sdlc/work/542-github-remote-through-ssh-alias/decisions.md; git diff --stat; diff scripts/trackers/github.py /tmp/542_github_built.py && echo same
    python3 - <<'EOF'
    p='tests/test_pull_review.py'; s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r('''        fake.write_text("#!/bin/sh\\nexec sleep 30\\n", encoding="utf-8", newline="\\n")
    ''','''        # It would say github.com, too late: only the timeout leaves the alias unknown.
            late = "#!/bin/sh\\nsleep 3\\necho 'hostname github.com'\\n"
            fake.write_text(late, encoding="utf-8", newline="\\n")
    ''')
    r('one that never answers or one','one that answers too late or one')
    r('''def test_a_remote_on_github_never_asks_ssh(''','''@pytest.mark.parametrize("url", ["git@github.com:o/r.git", "git@github-work:o/r.git"])
    def test_a_partial_clone_s_remote_is_read(host, ssh, url) -> None:
        """`git remote -v` ends a partial clone's fetch line with its filter, `[blob:none]`."""
        host.pull({"src/drafts.py": EDITED})
        _git(host.root, "remote", "set-url", "origin", url)
        _git(host.root, "config", "remote.origin.promisor", "true")
        _git(host.root, "config", "remote.origin.partialclonefilter", "blob:none")
        assert "(fetch) [blob:none]" in _git(host.root, "remote", "-v")
        assert _readings(host) == (True, True)


    def test_a_remote_on_github_never_asks_ssh(''')
    open(p,'w',encoding='utf-8',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_pull_review.py -k "partial or no_ssh" 2>&1 | tail -30
Exit: 0
Output:
    ## Notes

    - I ran only `git status`, `git diff` and reads of the change folder. I ran no test and not the gate. The gate record shows `GATE: PASS` for `./check.sh --round` (round scope).
    - I settled C1 by reading the code. Without the timeout, `subprocess.run` waits out the sleep and gets exit 0 with empty output. No `hostname` line matches, so `_ssh_host()` returns `github-work` and the assertion still holds. The intent's
    - The suggested fake (`sleep 3` without `exec`) may leave the `sleep` running for up to 3 s after `sh` is killed. On POSIX, `subprocess.run` only waits on the killed process, so this shouldn't stall the test. I didn't run it to confirm that
    # Decisions

    - [ ] D1 (builder round 1, default): Should an alias whose `hostname` is `ssh.github.com` (GitHub's SSH over port 443) count too? Going ahead with `github.com` only unless told otherwise.
      - OPTION: `github.com` only — exactly what the Outcome says; an alias set up for port 443 stays unknown, as today
      - OPTION: count `ssh.github.com` too — covers people behind a firewall that blocks port 22; goes past the Outcome's wording, and needs one more test
      - WHY: the Outcome names `github.com` and says an alias resolving to another host is not GitHub's
      - REASON: spec
     docs/REFERENCE.md          |   5 +-
     scripts/trackers/github.py |  74 +++++++++++++++++++++++------
     tests/test_pull_review.py  | 115 +++++++++++++++++++++++++++++++++++++++++++++
     3 files changed, 179 insertions(+), 15 deletions(-)
    same
    .....                                                                    [100%]
    5 passed, 145 deselected in 5.45s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_pull_review.py -k "partial or no_ssh" 2>&1 | grep -E "^E  |^FAILED|passed"
Exit: 0
Output:
    E       assert (False, True) == (True, True)
    E
    E         At index 0 diff: False != True
    E         Use -v to get more diff
    E       assert (False, True) == (True, True)
    E
    E         At index 0 diff: False != True
    E         Use -v to get more diff
    E       assert (True, True) == (False, False)
    E
    E         At index 0 diff: True != False
    E         Use -v to get more diff
    FAILED tests/test_pull_review.py::test_a_partial_clone_s_remote_is_read[git@github.com:o/r.git]
    FAILED tests/test_pull_review.py::test_a_partial_clone_s_remote_is_read[git@github-work:o/r.git]
    FAILED tests/test_pull_review.py::test_with_no_ssh_to_ask_a_remote_is_read_as_written[hangs]
    3 failed, 2 passed, 145 deselected in 8.72s

### Call 3

Command:
    cmp scripts/trackers/github.py /tmp/542_github_built.py && echo restored; git status --short
Exit: 0
Output:
    restored
     M docs/REFERENCE.md
     M scripts/trackers/github.py
     M tests/test_pull_review.py
    ?? .sdlc/work/542-github-remote-through-ssh-alias/

### Call 4

Command:
    uv run --group dev pytest -q -n 4 tests/test_pull_review.py
Exit: 75
Output:
    542-github-remote-through-ssh-alias: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 5

Command:
    uv run --group dev pytest -q -n 4 tests/test_pull_review.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 48%]
    ........................................................................ [ 96%]
    ......                                                                   [100%]
    150 passed in 33.22s

### Call 6

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    469 files already formatted

