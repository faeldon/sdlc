# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8c96134a-81dc-4e16-b045-64f03b60680e
Task: land-review

### Call 1

Command:
    cat .sdlc/work/396-spawn-git-in-tests/intent.md; ls .sdlc/work/396-spawn-git-in-tests .sdlc/work/396-spawn-git-in-tests/build; git diff 1fb43b0ee5e91215ddbcf6978baf650721ed7cef...HEAD --stat
Exit: 0
Output:
     .sdlc/work/396-spawn-git-in-tests/intent.md        |  131 ++
     .sdlc/work/396-spawn-git-in-tests/notes.md         |   42 +
     .sdlc/work/396-spawn-git-in-tests/plan.md          |   39 +
     .../reviews/round-1/behaviour.md                   |   17 +
     .../396-spawn-git-in-tests/reviews/round-1/code.md |   23 +
     .../396-spawn-git-in-tests/reviews/round-1/docs.md |    9 +
     .../396-spawn-git-in-tests/runs/approver.sessions  |    1 +
     .../396-spawn-git-in-tests/runs/builder.sessions   |    1 +
     .sdlc/work/396-spawn-git-in-tests/runs/costs.jsonl |    5 +
     .../work/396-spawn-git-in-tests/runs/land-step.md  |    6 +
     .../396-spawn-git-in-tests/runs/machine-use.jsonl  |   90 ++
     .../runs/machine-waits.jsonl                       |    6 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .sdlc/work/396-spawn-git-in-tests/runs/step.md     |    6 +
     docs/CONTRIBUTING.md                               |    8 +-
     tests/conftest.py                                  |   75 ++
     tests/test_spawn_git.py                            |  250 ++++
     27 files changed, 2304 insertions(+), 1 deletion(-)

### Call 2

Command:
    cat .sdlc/work/396-spawn-git-in-tests/notes.md; cat .sdlc/work/396-spawn-git-in-tests/build/land-1.gate.md | head -30; ls .sdlc/work/396-spawn-git-in-tests/checks.md; git diff 1fb43b0ee5e91215ddbcf6978baf650721ed7cef...HEAD -- tests/conftest.py
Exit: 0
Output:
    +    _REAL_INIT(self, args, *rest, **kwargs)
    +
    +
    +_spawn_git.__wrapped__ = _REAL_INIT
    +
    +
    +def _install(platform: str, environ) -> None:
    +    """Wrap `Popen.__init__` on macOS unless `SDLC_TESTS_FORK_GIT=1`, once however often the
    +    module is imported; anywhere else it stays the interpreter's own."""
    +    if platform != "darwin" or environ.get("SDLC_TESTS_FORK_GIT") == "1":
    +        return
    +    if getattr(subprocess.Popen.__init__, "__wrapped__", None) is None:
    +        subprocess.Popen.__init__ = _spawn_git
    +
    +
    +_install(sys.platform, os.environ)
    +

     @pytest.fixture(scope="session", autouse=True)
     def git_identity(tmp_path_factory):

### Call 3

Command:
    SDLC_TESTS_FORK_GIT= timeout 600 uv run --quiet --group dev pytest tests/test_spawn_git.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    (eval):1: command not found: timeout

### Call 4

Command:
    uv run --quiet --group dev pytest tests/test_spawn_git.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................................                                  [100%]
    39 passed in 0.89s

