# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5f3c3c8f-761c-47dc-b0c0-751bbfca710c
Task: review

### Call 1

Command:
    cd .sdlc/work/576-shards-split-by-time && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) | tail -15
Exit: 0
Output:
        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 090246634478668909c4faf8b06a1f9914bc0b17
    Changed: 647cc2e7225cc850de562c4436f13ea7595ad3af52f9a8acd26e0493a914bac8
    Build: e2838b36f0608f63
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 407.1
    f64490f9 File 2026-12-25-22
    120b9852 File 2026-12-25-21
    dd4e9c15 File 2026-12-25-20
     docs/CONTRIBUTING.md      |  14 +++-
     tests/remote_gate.py      | 164 ++++++++++++++++++++++++++++++++++++++---
     tests/test_remote_gate.py | 182 ++++++++++++++++++++++++++++++++++++++++++++--
     3 files changed, 340 insertions(+), 20 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/576-shards-split-by-time && git diff $(git merge-base HEAD main) -- tests/remote_gate.py; uv run --group dev pytest tests/test_remote_gate.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    +            raise
    +        except Exception:  # noqa: BLE001 - measuring never changes a gate
    +            return
    +
         def check_workflow(self, tree: str) -> None:
             """Refuse a mirror whose `main` copy of `gate.yml` is missing or isn't the tree's: the
             run takes its YAML from `main`, never from the scratch commit."""
    @@ -480,6 +621,7 @@ class Gate:
                     code, why = said
                     if code == FALLBACK:
                         raise Fallback(why)
    +                self.keep_times()
                     if code == RED:
                         self.report_red(why)
                     else:
    bringing up nodes...
    bringing up nodes...

    .................................................                        [100%]
    49 passed in 14.20s

### Call 3

Command:
    d=$(mktemp -d) && mkdir $d/tests && printf 'def test_a():\n    pass\n' > $d/tests/test_x.py && uv run --group dev pytest -q $d/tests/test_x.py --junitxml=$d/j.xml -o junit_family=xunit1 -p no:cacheprovider >/dev/null 2>&1; grep -o '<testcase[^>]*>' $d/j.xml
Exit: 0
Output:
    <testcase classname="test_x" name="test_a" file="test_x.py" line="0" time="0.000" />

