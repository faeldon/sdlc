# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4e131a12-aa1d-4b1f-97c0-95734ad59b41
Task: land-review

### Call 1

Command:
    ls .sdlc/work/812-change-records-for-every-repo .sdlc/work/812-change-records-for-every-repo/build 2>&1; cat .sdlc/work/812-change-records-for-every-repo/intent.md; git diff --stat 29c46cf3ffe9c1925ed0d0e441f947f257e7f86f...HEAD | tail -30
Exit: 0
Stages: 0 0
Output:
     .../runs/ready-waits.jsonl                         |    2 +
     .../runs/reviewer-behaviour.sessions               |    1 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    6 +
     .../runs/spec-draft.md                             |  174 +
     .../runs/spec-questions.md                         |   21 +
     .../runs/spec-writer.sessions                      |    1 +
     .../812-change-records-for-every-repo/runs/step.md |    6 +
     .../runs/trial.md                                  |    2 +
     .../work/812-change-records-for-every-repo/spec.md |  174 +
     docs/CONTRIBUTING.md                               |    2 +-
     docs/FEATURES.md                                   |    2 +-
     docs/REFERENCE.md                                  |   66 +-
     scripts/change_records.py                          |  103 +-
     scripts/metrics.py                                 |   29 +-
     scripts/retro.py                                   |  386 ++-
     tests/test_change_records.py                       |  574 +++-
     tests/test_stage_lifecycle.py                      |    1 +
     46 files changed, 5674 insertions(+), 112 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/812-change-records-for-every-repo/.sdlc/work/812-change-records-for-every-repo && cat build/round-1.gate.md | head -20; cat checks.md; grep -n "R[0-9]*[.:]" spec.md | head -40; cat reviews/round-1/behaviour.md
Exit: 0
Output:
    100:R13. **The docs say the rule.** These docs say the reuse rule, the four tables, `rebuilt`, the null rule and what other repos' rows hold:
    VERDICT: PASS

    ## Notes

    - **checks.md, "The records docs say the reuse rule":** I expect it to pass. It is a set of `grep -qz` lines that look for the reuse-rule wording in `docs/REFERENCE.md`, `docs/FEATURES.md` and `docs/CONTRIBUTING.md`. I did run its `sh` bloc
    - **Gate:** `build/round-1.gate.md` records PASS for `./check.sh --round --remote`, `Scope: round`. I did not rerun the gate or the suite.
    - **Not run:** `/sdlc:retro` and `/sdlc:survey`. Their failure figures (R11) are covered by the new tests in the gate's record, not by anything I ran. The host-repo, no-factory query (R5) I did not run as a separate scratch repo. The querie

    ## Evidence

    I ran the worktree's uncommitted `scripts/sdlc.py` against a `--no-hardlinks` clone of the repo in a temp directory. The shared git directory therefore never got the records file.

    - **First query:** `records 'select stage, count(*), sum(stops) from stage group by stage'` printed the stage rows in 1.55 s. The stages included `design` 55/149, `intent` 595/961, `ship` 592/1066 and `test` 8/0. The file's `stage` table ha
    - **Second query:** the same query took 0.17 s and returned the same rows. A third query with nothing changed also printed `"rebuilt": false`.
    - **Tables:** the output lists `stage` 1727, `review` 697, `finding` 3005 and `fixed_bug` 245, alongside the five tables 811 shipped. `--schema` prints 9 `CREATE TABLE` statements.
    - **Join query:** the R5 join of `finding` to `fixed_bug` on `introducer` returned rows, for example `035-honest-review-findings`, `important`, `fixed`. The bug column was null where no bug was matched.
    - **Invalidation:** I first committed on a side branch, not the base branch, and it correctly stayed `"rebuilt": false`. After `git commit --allow-empty` on `main`, the next query printed `"rebuilt": true`, and the one after printed `"rebui

    This matches what the spec's Verification section describes.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/812-change-records-for-every-repo && head -14 .sdlc/work/812-change-records-for-every-repo/build/land-1.gate.md; git status --short | head; d=$(mktemp -d) && git clone -q --no-hardlinks . $d/r && cd $d/r && git checkout -q -B main HEAD 2>&1|tail -1; S=<path-to-clone>/.claude/worktrees/812-change-records-for-every-repo/scripts/sdlc.py; for i in 1 2; do /usr/bin/time -p uv run --quiet --script $S records 'select stage, count(*), sum(stops) from stage group by stage' 2>&1 | tail -22 | cut -c1-200; done; echo; uv run --quiet --script $S records --schema | grep -c 'CREATE TABLE'; git commit -q --allow-empty -m x; uv run --quiet --script $S records 'select count(*) from review' | grep -i rebuilt; uv run --quiet --script $S records 'select count(*) from review' | grep -i rebuilt; uv run --quiet --script $S records 'select f.change, f.disposition, b.bug from finding f left join fixed_bug b on b.introducer=f.change limit 3' | head -20
Exit: 0
Output:
      "path": "<tmp>/tmp.kTXv5GnhzL/r/.git/sdlc-records.sqlite",
      "rebuilt": false,
      "tables": {
        "change": 697,
        "session": 6600,
        "gate_attempt": 1477,
        "failed_line": 10503,
        "failed_test": 0,
        "stage": 1727,
        "review": 697,
        "finding": 3005,
        "fixed_bug": 245
      },
      "names": null,
      "columns": [
        "change",
        "disposition",
        "bug"
      ],
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/812-change-records-for-every-repo

