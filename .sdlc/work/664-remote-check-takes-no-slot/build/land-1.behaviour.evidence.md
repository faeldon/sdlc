# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 705bf3ac-7bc0-4c2a-8d51-b7df6a3626d6
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/664-remote-check-takes-no-slot; ls .sdlc/work/664-remote-check-takes-no-slot .sdlc/work/664-remote-check-takes-no-slot/build; cat .sdlc/work/664-remote-check-takes-no-slot/intent.md; git diff dc5f2e6324fc975fb560330952801cea9f121980...HEAD --stat
Exit: 0
Output:
     .../runs/machine-use.jsonl                         |  39 ++
     .../runs/machine-waits.jsonl                       |  18 +
     .../runs/marshal-1.checked.md                      |   5 +
     .../runs/marshal-1.md                              |  10 +
     .../runs/marshal.sessions                          |   1 +
     .../664-remote-check-takes-no-slot/runs/owed.md    |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/resolver.sessions                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   7 +
     .../664-remote-check-takes-no-slot/runs/step.md    |   6 +
     docs/REFERENCE.md                                  |   8 +-
     plugins/factory/README.md                          |  23 +-
     plugins/factory/scripts/factory.py                 |  28 +-
     plugins/factory/scripts/machine_pool.py            |  12 +-
     tests/test_factory_gate.py                         |  15 +-
     tests/test_machine.py                              |  59 +-
     41 files changed, 1424 insertions(+), 62 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/664-remote-check-takes-no-slot; git diff dc5f2e6324fc975fb560330952801cea9f121980...HEAD -- plugins tests docs | head -400; cat .sdlc/work/664-remote-check-takes-no-slot/build/land-1.md; ls .sdlc/work/664-remote-check-takes-no-slot/checks.md
Exit: 1
Output:
    +        assert seen == [], "a remote command held or queued for the pool"
    +        assert len(_history(root)) == 6, "a remote command wrote a history row"
    +        assert told == "" and not use.exists()


     # ---------------------------------------------------------------- a remote runs when it pays (575)
    I resolved the conflict in `docs/REFERENCE.md`, the only file listed. I ran no tests, because the change is prose only.

    The conflict was one sentence about which Bash calls take no gate slot. Both sides rewrote it:
    - **665's side, taken as is:** a slot-free read may be inside the checkout or a regular file outside it. A path under `/dev`, a FIFO or a directory outside the checkout still takes a slot.
    - **664's side, added after it:** a remote check (`check.sh --remote`, or `factory.py check` where the base branch names `round_remote`) also takes no slot, because its run here holds a gate slot of its own.

    664's wording described reads as "inside the checkout" only, which 665 had widened. I dropped that older wording and kept 665's, so the sentence is true for both changes. I removed all conflict markers.

    I didn't read either change's spec or diff with `git show`. I judged the merge from the two sides of the conflict alone.

    ## Evidence

    `grep -n -E '^(<<<<<<<|=======|>>>>>>>)' docs/REFERENCE.md` found three markers, at lines 663, 667 and 672. I read lines 658–677 of the file, then made one edit that replaced the whole conflicted block. The Edit tool reported success. I did
    (eval):1: no matches found: .sdlc/work/664-remote-check-takes-no-slot/checks.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/664-remote-check-takes-no-slot; git diff dc5f2e6324fc975fb560330952801cea9f121980...HEAD -- plugins/factory/scripts; grep -n '^<<<<<<<\|^>>>>>>>' docs/REFERENCE.md | head; head -20 .sdlc/work/664-remote-check-takes-no-slot/build/round-1.gate.md
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 5c4d7aab16f822633d549456c0d8b37cf2a10b3c
    Changed: 68daff16219eb2b3aafad90497c6b4cef0d97e7804677ed85802e8873f895bc4
    Remote: round_remote
    Build: 9cb5c8d0acc9b039
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 499.7
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:retro

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/664-remote-check-takes-no-slot; uv run --group dev pytest -q -p no:cacheprovider tests/test_machine.py -k "remote_command_runs_unheld or falls_back or fallback" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    ...............                                                          [100%]
    15 passed, 605 deselected in 3.64s

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/664-remote-check-takes-no-slot; git diff dc5f2e6324fc975fb560330952801cea9f121980...HEAD -- tests/test_factory_gate.py | head -50; uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_gate.py -k "75 or fallback or fell or slot" 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    +    books what the local run uses while it runs."""
         root = _change(tmp_path)
         seen = tmp_path / "fallback"
         _remote_config(root, "true", "exit 75", check=_seen_holds(root, seen))
         _cores(monkeypatch, 18)
    -    monkeypatch.setenv(factory.MACHINE_HELD, "1")
    +    if held is None:
    +        monkeypatch.delenv(factory.MACHINE_HELD, raising=False)
    +    else:
    +        monkeypatch.setenv(factory.MACHINE_HELD, held)
         assert factory.cmd_check(root, "008") == 0, capfd.readouterr()
         holds, cpus = _read_holds(seen)
         assert [(h["kind"], h["step"], h["weight"], h["cores"]) for h in holds] == [
    -        ("gate", "check", 3, 12)
    +        ("gate", "check", weight, 12)
         ], holds
         assert cpus == "12", "a gate's share"

    ................................                                         [100%]
    32 passed, 219 deselected in 17.54s

