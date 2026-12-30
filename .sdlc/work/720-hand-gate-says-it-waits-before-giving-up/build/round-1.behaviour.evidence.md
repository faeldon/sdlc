# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a412f6ad-6527-4b7c-b1e0-68e0cda1d68c
Task: review

### Call 1

Command:
    cd .sdlc/work/720-*; ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; ls build; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 345.6
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:survey
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
    da54f06c Close 692-idle-names-holds-and-stalls
    3a8201f7 Idle time names its holds and its stalls
    5766f67b Close 690-release-and-record-landings-in-their-own-modules

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/720-*/; git status --short; git diff HEAD --stat; git diff HEAD -- scripts tests | head -150
Exit: 0
Stages: 0 0
Output:
    +        assert sdlc._try_lock(taken)
    +        with pytest.raises(sdlc.SlotTimeout) as raised, sdlc._hand_slot(repo, HAND_ONE, NAME, 0):
    +            pass
    +    finally:
    +        os.close(taken)
    +    assert not isinstance(raised.value, sdlc.MemoryTimeout)
    +    err = capsys.readouterr().err.splitlines()
    +    assert err[:1] == [f"{NAME}: waiting for a gate slot (1 of 1 in use), up to 0 seconds"], err
    +    assert _ticket_count(repo) == 0
    +    monkeypatch.setattr(sdlc, "memory_pressure", lambda: True)
    +    with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, HAND_ONE, NAME, 0):
    +        pass
    +    err = capsys.readouterr().err.splitlines()
    +    assert err == [HAND_MEMORY_LINE + "0 seconds"], err
    +    assert _ticket_count(repo) == 0
    +
    +
     def test_a_hand_gate_behind_the_head_waits_on_memory(repo, capsys, monkeypatch) -> None:
         """317: `_hand_slot()` as `machine_slots()`: under pressure, behind the head with a slot free,
         it says, and gives up on, memory (`MemoryTimeout`), never a busy slot; with every slot held it

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/720-*/; uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py -k "first_look or gives_up_after_its_wait or takes_a_gates_weight or behind_the_head_waits_on_memory" 2>&1 | tail -5
    git stash push -q -m x-720 -- scripts/sdlc.py 2>&1 | tail -1; echo; 
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 89 deselected in 11.11s

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/720-*/; git stash list --format='%H %gs' | grep x-720; uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py -k "first_look" 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    212f21b2dc9d0ab7008343acdf9e92fdd15e1236 On 720-hand-gate-says-it-waits-before-giving-up: x-720
    tests/test_hand_gate.py:1530: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_a_hand_gate_past_its_limit_at_the_first_look_says_what_it_waited_for
    1 failed, 92 deselected in 0.66s

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/720-*/; git stash apply 212f21b2dc9d0ab7008343acdf9e92fdd15e1236 -q; i=$(git stash list --format='%gd %gs' | grep x-720 | cut -d' ' -f1); git stash drop -q "$i"; git status --short; git diff HEAD --stat; uv run --group dev pytest -q -p no:cacheprovider tests/test_hand_gate.py -k "first_look" 2>&1 | tail -2
Exit: 0
Output:
     M scripts/sdlc.py
     M tests/test_hand_gate.py
    ?? .sdlc/work/
     scripts/sdlc.py         |  8 ++++----
     tests/test_hand_gate.py | 26 ++++++++++++++++++++++++++
     2 files changed, 30 insertions(+), 4 deletions(-)
    .                                                                        [100%]
    1 passed, 92 deselected in 0.69s

