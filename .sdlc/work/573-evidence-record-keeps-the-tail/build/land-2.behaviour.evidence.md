# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d362fd6b-c77f-4d4b-affd-a9b10391b980
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/573-evidence-record-keeping-the-tail && cat .sdlc/work/573-*/intent.md; ls .sdlc/work/573-*/ .sdlc/work/573-*/build; cat .sdlc/work/573-*/checks.md; git diff 1c5648993faa8c0ca4ec1725dcb5b3cccc99ca20...HEAD --stat
Exit: 0
Output:
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   6 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   4 +
     .../runs/machine-use.jsonl                         |  34 ++
     .../runs/machine-waits.jsonl                       |   9 +
     .../runs/mend-causes                               |   1 +
     .../573-evidence-record-keeps-the-tail/runs/mended |   1 +
     .../runs/owed.md                                   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../runs/step.md                                   |   6 +
     plugins/factory/agents/builder.md                  |   7 +-
     plugins/factory/agents/resolver.md                 |   7 +-
     tests/test_evidence_record.py                      |  12 +-
     32 files changed, 1044 insertions(+), 8 deletions(-)

### Call 2

Command:
    pwd; cat .sdlc/work/573-*/intent.md | sed -n 1,90p; git diff 1c5648993faa8c0ca4ec1725dcb5b3cccc99ca20...HEAD -- plugins tests; cat .sdlc/work/573-*/build/land-2.gate.md | head -20; cat .sdlc/work/573-*/reviews/round-1/behaviour.md
Exit: 0
Output:
          ❯ skills: sdlc:review-pr
    VERDICT: PASS

    The new wording matches `evidence.py`. The edits are in the working tree, uncommitted, so I compared them against `HEAD` rather than the base branch.

    ## Notes
    - The change has no `checks.md`, so there are no acceptance checks to read.
    - **Spec fit:** the Approach asks for one added fact in `builder.md` and `resolver.md`, with no code change. The diff touches only those two prompts and `CITES_GREEN` in `tests/test_evidence_record.py`. No rule, check or code changed.
    - **Wording against the code:**
      - "last 20 lines" matches `EVIDENCE_TAIL = 20`.
      - "`set -o pipefail` is on earlier in the same call" matches `_pipefail()`. It reads a `set … pipefail` part ahead of the piped stage, honours `+o pipefail` as turning it off, and ignores a `set` that is itself piped.
      - "before a `;` it can't be read" keeps the original claim.
    - **Both prompts carry the same paragraph**, which the pinned test requires.
    - **Gate:** `build/round-1.gate.md` records PASS for the full `./check.sh` (attempt 1) and for the round check `./check.sh --round --remote` (attempt 2). I did not rerun either.

    ## Evidence
    - I ran `SDLC_CPUS=1 uv run --group dev pytest tests/test_evidence_record.py -q -n 0`. It exited 0 with 118 passed. That file includes `test_the_evidence_prompts_ask_for_citations`, which checks both prompts against the new `CITES_GREEN`.
    - `git diff HEAD -- plugins tests` showed the paragraph rewritten identically in `builder.md` and `resolver.md`.
    - I read `_pipefail()` at `evidence.py:843` and `EVIDENCE_TAIL` at `evidence.py:184` to check the sentence against them.
    - The spec names no end-to-end command, since the change is prompt text. The closest path is the pinned prompt test above.

### Call 3

Command:
    SDLC_CPUS=1 uv run --group dev pytest tests/test_evidence_record.py -q -n 0 -k prompts_ask 2>&1 | tail -5; grep -n "^EVIDENCE_TAIL" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 117 deselected in 1.24s
    184:EVIDENCE_TAIL = 20

