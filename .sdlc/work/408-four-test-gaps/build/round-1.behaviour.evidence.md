# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c1929d16-04e5-40ea-8a72-9088d96061c9
Task: review

### Call 1

Command:
    cd .sdlc/work/408-four-test-gaps && ls -R . | head -50 && cat intent.md && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -10
Exit: 75
Output:
    408-four-test-gaps: the machine's slots stayed short for 301.5s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/408-four-test-gaps && ls -R . | head -50; cat intent.md; cat checks.md 2>/dev/null; head -30 build/round-1.gate.md
Exit: 0
Output:
    Waited: 15.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/408-four-test-gaps && git diff --stat main...HEAD -- tests; tr -s '[:space:]' ' ' < tests/test_modules.py | grep -qF "with a step's share of \`[machine] slots\` (one argument)" && echo A; grep -c 'the share of `gate_jobs`' tests/test_modules.py
Exit: 0
Output:
    A
    0

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/408-four-test-gaps && git diff main -- tests | head -300
Exit: 75
Output:
    408-four-test-gaps: the machine's slots stayed short for 301.6s, so the command didn't run

### Call 5

Command:
    git status --short | head; git diff HEAD --stat | tail -5; git log --oneline -3
Exit: 0
Output:
     M ../../../tests/test_factory_seed.py
     M ../../../tests/test_gate_queue.py
     M ../../../tests/test_holding.py
     M ../../../tests/test_modules.py
     M ../../../tests/test_retro.py
    ?? ./
     tests/test_gate_queue.py   | 16 ++++++++++++++--
     tests/test_holding.py      | 25 +++++++++++++++++++++++++
     tests/test_modules.py      |  6 +++---
     tests/test_retro.py        | 22 +++++++++++++++++++---
     5 files changed, 83 insertions(+), 8 deletions(-)
    e8f1cac0 Retire 2026-12-15-12
    8495e1f7 Retire 2026-12-10-10
    05243c01 Close 404-docs-say-what-the-code-does

### Call 6

Command:
    git diff HEAD -- ../../../tests
Exit: 0
Output:
    @@ -198,6 +203,17 @@ def _defined(path: Path) -> set[str]:
         return names


    +def test_a_failing_git_call_says_what_git_said(tmp_path: Path) -> None:
    +    """408: a git call that fails names the command and carries git's stderr, so a red gate
    +    on a helper's commit can be read."""
    +    root = _repo(tmp_path)
    +    with pytest.raises(AssertionError) as raised:
    +        _git(root, "rev-parse", "--verify", "no-such-ref")
    +    said = str(raised.value)
    +    assert "rev-parse --verify no-such-ref" in said, said
    +    assert "exited 128" in said and "fatal: Needed a single revision" in said, said
    +
    +
     def test_retro_lives_in_its_own_file() -> None:
         """Retro's readers are defined in `retro.py` alone, and reached only through `sdlc.retro`: one
         name each, so a change can't edit one copy and test the other."""

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/408-four-test-gaps && uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_a_failing_git_call_says_what_git_said tests/test_holding.py::test_a_round_check_on_the_base_is_the_same_run_from_start_to_release tests/test_factory_seed.py::test_a_held_seeds_run_carries_the_round_check tests/test_gate_queue.py::test_a_wait_that_switches_cause_says_so_and_splits_its_seconds
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 3.00s

