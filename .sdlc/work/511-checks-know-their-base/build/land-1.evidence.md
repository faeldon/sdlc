# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 26ef9218-fe7a-4a0d-a57e-b8ac97e9c898
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/scripts/landing.py
Exit: 0
Output:
    856:<<<<<<< HEAD
    867:=======
    873:>>>>>>> 48a1dbe1 (Acceptance checks compare against the change's own base, even when stacked in a train)

### Call 2

Command:
    python3 - <<'E'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    a=s.index('<<<<<<< HEAD\n');b=s.index('=======\n',a);c=s.index('>>>>>>> 48a1dbe1');ce=s.index('\n',c)+1
    new='''    """What the batch's question calls `as shown`, each change's block of `land_blocks()` one blank
        line apart."""
        return "\\n\\n".join(land_blocks(batch))


    def land_blocks(batch: list[dict]) -> list[str]:
        """Each change's block of what the batch's question calls `as shown`, for the dialog to show
        beside its yes: each change by its name and intent's title, its approver's impact (or none
        proposed) right under it (275 R1), then each part `land_parts()` gives it, only those it
        has: its checks (each passed one saying so, and a check's `warning` on the line after its
        command, 511 R7), its person's steps, its cases and their cap,
    '''
    open(p,'w').write(s[:a]+new+s[ce:])
    E
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/scripts/landing.py; sed -n 895,960p plugins/factory/scripts/landing.py | grep -n warning; uv run --group dev pytest -q tests -k "land" -x -n 2 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!! xdist.dsession.Interrupted: stopping after 1 failures !!!!!!!!!!!!!
    1 failed, 615 passed, 14 skipped in 170.49s (0:02:50)

### Call 3

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets 2>&1 | grep -E "^E" | head -5; git diff --stat | tail -3
Exit: 0
Output:
    E           AssertionError: sdlc-factory:land's SKILL.md is 33962 bytes, past its 33000
    E           assert 33962 <= 33000
     plugins/factory/scripts/landing.py                 | Unmerged
     plugins/factory/scripts/landing.py                 | 31 ++++++++++++++++++----
     6 files changed, 35 insertions(+), 9 deletions(-)

### Call 4

Command:
    uv run --group dev pytest -q tests -k "land_blocks or land_shown or warning" -n 2 2>&1 | tail -3
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed in 4.76s

