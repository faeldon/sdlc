# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7023379f-9329-4881-a2a0-18596864c467
Task: review

### Call 1

Command:
    cd .sdlc/work/506-status-leaves-out-taken-nits && ls && cat intent.md && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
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
    7236b28b Retire 2026-11-21-33
    0593f8c2 File 2026-12-21-1
    6905e334 Release 2.1.0
     .sdlc/work/inbox.md   | 21 ++++++++++-----------
     scripts/sdlc.py       |  4 +++-
     tests/test_next_up.py | 39 +++++++++++++++++++++++++++++++++++++++
     3 files changed, 52 insertions(+), 12 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/506-status-leaves-out-taken-nits && git diff HEAD~1 -- scripts/sdlc.py tests/test_next_up.py; git status --short | head
Exit: 0
Output:
    +    assert lines == {
    +        "[tests] 1 open, cost S": "/sdlc:intent pay down the [tests] nits",
    +        "[robustness] 1 open, cost S": "/sdlc:intent pay down the [robustness] nits",
    +    }, lines
    +    monkeypatch.chdir(root)
    +    monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--json"])
    +    sdlc.main()
    +    items = json.loads(capsys.readouterr().out)["next_up"]["items"]
    +    assert [i["title"] for i in items if i["rule"] == "nits"] == [
    +        "[tests] 1 open, cost S",
    +        "[robustness] 1 open, cost S",
    +    ], items
    +
    +
     # ---------------------------------------------------------------- 294: a seed's standing


     M scripts/sdlc.py
     M tests/test_next_up.py
    ?? .sdlc/work/506-status-leaves-out-taken-nits/

### Call 3

Command:
    uv run --group dev pytest tests/test_next_up.py::test_the_nits_lines_leave_out_the_nits_an_open_change_takes -q -p no:cacheprovider
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.38s

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py status --json | python3 -c "import json,sys; d=json.load(sys.stdin); print([i['title'] for i in d['next_up']['items'] if i['rule']=='nits'])"
Exit: 0
Output:
    []

