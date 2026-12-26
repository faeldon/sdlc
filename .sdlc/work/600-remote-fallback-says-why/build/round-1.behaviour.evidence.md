# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 84485ea7-1e46-46bf-9559-c1038681b36f
Task: review

### Call 1

Command:
    ls .sdlc/work/600-remote-fallback-says-why .sdlc/work/600-remote-fallback-says-why/build; cat .sdlc/work/600-remote-fallback-says-why/intent.md; cat .sdlc/work/600-remote-fallback-says-why/spec.md 2>/dev/null; cat .sdlc/work/600-remote-fallback-says-why/checks.md 2>/dev/null; cat .sdlc/work/600-remote-fallback-says-why/build/round-1.gate.md | head -30; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
    Command: ./check.sh
    Worktree: 4fe6208be0930bfb5beaf8d4d292d67e997fd44f
    Build: 9c5148617d5c1f42
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 411.3s, ended 2026-12-26T05:13:56Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
     .github/workflows/gate.yml         |  3 ++
     docs/CONTRIBUTING.md               | 17 +++++-----
     docs/REFERENCE.md                  |  4 ++-
     plugins/factory/README.md          |  4 ++-
     plugins/factory/scripts/factory.py | 38 ++++++++++++++++------
     tests/remote_gate.py               | 15 ++++++---
     tests/test_factory_gate.py         | 64 +++++++++++++++++++++++++++++++++-----
     tests/test_remote_gate.py          |  9 ++++++
     8 files changed, 124 insertions(+), 30 deletions(-)

### Call 2

Command:
    B=$(git merge-base HEAD main); git diff $B -- .github plugins/factory/scripts tests/test_factory_gate.py tests/test_remote_gate.py tests/remote_gate.py | head -400; git status --short | head
Exit: 0
Output:
    +    """600: `gate.yml`'s playwright install step has a `timeout-minutes` of its own, under its
    +    job's, so a stalled install fails its step, a 75, and the run ends with the other shards."""
    +    jobs = yaml.safe_load(GATE_YML.read_text(encoding="utf-8"))["jobs"]
    +    for name, job in jobs.items():
    +        [step] = [s for s in job["steps"] if "playwright install" in s.get("run", "")]
    +        assert 0 < step.get("timeout-minutes", 0) < job["timeout-minutes"], name
    +
    +
     def test_every_gh_call_names_github_com(world, capsys, fake_time) -> None:
         """567 R14 (nit 2026-12-25-14): with the caller's `GH_HOST` another host, every `gh api` call
         ends `--hostname github.com`, and every call, the `--repo` ones included, is given
     M .github/workflows/gate.yml
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M tests/remote_gate.py
     M tests/test_factory_gate.py
     M tests/test_remote_gate.py
    ?? .sdlc/work/600-remote-fallback-says-why/

### Call 3

Command:
    grep -n "couldn't run\|gate to run here" tests/remote_gate.py | head; uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py -k "says_why or names_no_path or fallback_is_one" tests/test_remote_gate.py::test_the_install_step_times_out_before_the_job tests/test_remote_gate.py::test_the_budget_fits_the_gate_timeout 2>&1 | tail -5
Exit: 0
Output:
    20:- 75 (`EX_TEMPFAIL`), the remote couldn't run: `check.sh` exits 75 and runs nothing else, handing
    21:  the gate back to its caller, the line it prints naming the gate to run here: the factory then
    27:fallback's says why the remote couldn't run instead, on its `Fallback: <why>` line (600).
    44:line a 75 prints, "The remote gate couldn't run: <why>. The gate to run here: <command>.", is
    119:# What the round gate is called here, named when the remote couldn't run (567 R12); and, by mode,
    148:    """The remote couldn't run, and why: `run` exits 75, handing the round gate back."""
    803:        gate.say(f"The remote gate couldn't run: {why}. The gate to run here: {local}.")
    809:        gate.say(f"The remote gate couldn't run: {type(error).__name__}: {error}. "
    810:                 f"The gate to run here: {local}.")  # fmt: skip
    .....                                                                    [100%]
    5 passed, 232 deselected in 3.84s

