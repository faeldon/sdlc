# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b82aea21-51da-484a-8c2b-678fe2cf5ea1
Task: land-review

### Call 1

Command:
    ls .sdlc/work/576-shards-split-by-time .sdlc/work/576-shards-split-by-time/build; cat .sdlc/work/576-shards-split-by-time/intent.md; cat .sdlc/work/576-shards-split-by-time/checks.md; git diff 725cfc786c6f3ec646b5aa9558b9582e7423854b...HEAD --stat
Exit: 0
Output:
     .../576-shards-split-by-time/runs/land-step.md     |   6 +
     .../576-shards-split-by-time/runs/land-times.jsonl |   3 +
     .../runs/machine-use.jsonl                         |  63 ++
     .../runs/machine-waits.jsonl                       |   9 +
     .../work/576-shards-split-by-time/runs/mend-causes |   1 +
     .sdlc/work/576-shards-split-by-time/runs/mended    |   1 +
     .sdlc/work/576-shards-split-by-time/runs/owed.md   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/resolver.sessions                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   8 +
     .sdlc/work/576-shards-split-by-time/runs/step.md   |   6 +
     docs/CONTRIBUTING.md                               |  14 +-
     tests/remote_gate.py                               | 161 +++-
     tests/test_remote_gate.py                          | 182 ++++-
     43 files changed, 2095 insertions(+), 20 deletions(-)

### Call 2

Command:
    cat .sdlc/work/576-shards-split-by-time/build/land-1.md; head -30 .sdlc/work/576-shards-split-by-time/build/land-1.gate.md; git diff 725cfc786c6f3ec646b5aa9558b9582e7423854b...HEAD -- tests/remote_gate.py
Exit: 0
Output:
    +            temp = path.with_name(f"{TIMES_FILE}.{os.getpid()}.tmp")
    +            temp.write_text(json.dumps(merged, sort_keys=True, indent=0) + "\n", encoding="utf-8",
    +                            newline="\n")  # fmt: skip
    +            os.replace(temp, path)
    +        except Interrupted:
    +            raise
    +        except Exception:  # noqa: BLE001 - measuring never changes a gate
    +            return
    +
         def check_workflow(self, tree: str) -> None:
             """Refuse a mirror whose `main` copy of `gate.yml` is missing or isn't the tree's: the
             run takes its YAML from `main`, never from the scratch commit."""
    @@ -551,6 +689,7 @@ class Gate:
                     code, why = said
                     if code == FALLBACK:
                         raise Fallback(why)
    +                self.keep_times()
                     if code == RED:
                         self.report_red(why)
                     else:

### Call 3

Command:
    uv run --group dev pytest -q -n 2 tests/test_remote_gate.py 2>&1 | tail -3; cd tests && python3 -I - <<'E'
    import sys,json,tempfile,pathlib
    sys.path.insert(0,'.')
    import remote_gate as g
    root=pathlib.Path('..').resolve()
    f=g.suite_files(root)
    print(g.split(f,4,set())==g.split(f,4,set(),None), g.split(f,4,set())==g.split(f,4,set(),{}))
    t={p:(100 if 'test_sdlc.py'==p.split('/')[-1] else 1) for p,_ in f[:5]}
    print([len(s) for s in g.split(f,4,set(),t)])
    E
    cd ..; git status --short | head
Exit: 0
Output:
    ...........................................................              [100%]
    59 passed in 15.44s
    True True
    [28, 27, 27, 27]
     M .sdlc/work/576-shards-split-by-time/runs/costs.jsonl
     M .sdlc/work/576-shards-split-by-time/runs/land-step.md
     M .sdlc/work/576-shards-split-by-time/runs/land-times.jsonl
     M .sdlc/work/576-shards-split-by-time/runs/machine-use.jsonl
     M .sdlc/work/576-shards-split-by-time/runs/reviewer-behaviour.sessions
     M .sdlc/work/576-shards-split-by-time/runs/reviewer-code.sessions
     M .sdlc/work/576-shards-split-by-time/runs/reviewer-docs.sessions
     M .sdlc/work/576-shards-split-by-time/runs/reviewer-security.sessions
     M .sdlc/work/576-shards-split-by-time/runs/reviewer-test.sessions
     M .sdlc/work/576-shards-split-by-time/runs/session-start.jsonl

