# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2903722b-dd40-4980-9213-46e6b617d1da
Task: land-review

### Call 1

Command:
    git diff --stat 8f592bd3b79e541c04ac12c517d5f068561714e3...HEAD; ls .sdlc/work/420-scratch-repos-never-gc-and-git-failures-say-why .sdlc/work/420-scratch-repos-never-gc-and-git-failures-say-why/build; echo $SDLC_CPUS
Exit: 75
Output:
    420-scratch-repos-never-gc-and-git-failures-say-why: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 2

Command:
    git diff --stat 8f592bd3b79e541c04ac12c517d5f068561714e3...HEAD; ls .sdlc/work/420-scratch-repos-never-gc-and-git-failures-say-why .sdlc/work/420-scratch-repos-never-gc-and-git-failures-say-why/build; echo $SDLC_CPUS
Exit: 0
Output:
     .../runs/step.md                                   |   6 +
     tests/conftest.py                                  |  30 +++-
     tests/test_git_harness.py                          | 103 +++++++++++
     24 files changed, 768 insertions(+), 2 deletions(-)
    .sdlc/work/420-scratch-repos-never-gc-and-git-failures-say-why:
    build
    decision.md
    entries.md
    findings.md
    intent.md
    reviews
    runs

    .sdlc/work/420-scratch-repos-never-gc-and-git-failures-say-why/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    1

### Call 3

Command:
    git diff 8f592bd3b79e541c04ac12c517d5f068561714e3...HEAD -- tests; ls .sdlc/work/420-scratch-repos-never-gc-and-git-failures-say-why/checks.md
Exit: 1
Output:
    +    assert "b'" not in _sections(report)
    +
    +
    +@pytest.mark.portable
    +def test_the_hook_adds_nothing_to_any_other_report():
    +    """A pass, another exception, or a process error with nothing captured adds no section."""
    +
    +    def other() -> None:
    +        raise ValueError("boom")
    +
    +    def silent() -> None:
    +        raise subprocess.CalledProcessError(1, ["git", "x"])
    +
    +    for call in (
    +        pytest.CallInfo.from_call(lambda: None, "call"),
    +        pytest.CallInfo.from_call(other, "call"),
    +        pytest.CallInfo.from_call(silent, "call"),
    +    ):
    +        assert _report(call).sections == []
    ls: .sdlc/work/420-scratch-repos-never-gc-and-git-failures-say-why/checks.md: No such file or directory

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_git_harness.py
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 35.51s

### Call 5

Command:
    uv run --group dev python -c '
    import os, subprocess, sys, tempfile
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "test_demo.py")
        open(p, "w").write("""import subprocess
    def run(*a, cwd):
        return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, encoding="utf-8").stdout
    def test_config(tmp_path):
        run("init", "-q", cwd=tmp_path)
        assert run("config", "--show-origin", "--get", "gc.auto", cwd=tmp_path).split()[-1] == "0"
        assert run("config", "--get", "maintenance.auto", cwd=tmp_path).strip() == "false"
    def test_fails(tmp_path):
        run("init", "-q", cwd=tmp_path)
        run("rev-parse", "--verify", "no-such-ref", cwd=tmp_path)
    """)
        env = {**os.environ, "PYTHONPATH": os.path.abspath("tests"), "PYTHONDONTWRITEBYTECODE": "1"}
        r = subprocess.run([sys.executable, "-m", "pytest", "-v", "-p", "conftest", "-p", "no:cacheprovider", "--rootdir", d, "-c", os.devnull, p], env=env, cwd=d)
        print("inner exit", r.returncode)
    '
Exit: 0
Output:
                        # far into the TimeoutExpired exception.
                        process.wait()
                    raise
                except:  # Including KeyboardInterrupt, communicate handled that.
                    process.kill()
                    # We don't call process.wait() as .__exit__ does that for us.
                    raise
                retcode = process.poll()
                if check and retcode:
    >               raise CalledProcessError(retcode, process.args,
                                             output=stdout, stderr=stderr)
    E               subprocess.CalledProcessError: Command '['git', 'rev-parse', '--verify', 'no-such-ref']' returned non-zero exit status 128.

    <home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/subprocess.py:571: CalledProcessError
    ---------------- output of `git rev-parse --verify no-such-ref` ----------------
    fatal: Needed a single revision
    =========================== short test summary info ============================
    FAILED ../../../../../../../var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0000gn/T/tmp09z5v0ib/test_demo.py::test_fails
    ========================= 1 failed, 1 passed in 3.00s ==========================
    inner exit 1

### Call 6

Command:
    git diff --quiet 8f592bd3b79e541c04ac12c517d5f068561714e3...HEAD -- scripts plugins
Exit: 0
Output:
    (Bash completed with no output)

