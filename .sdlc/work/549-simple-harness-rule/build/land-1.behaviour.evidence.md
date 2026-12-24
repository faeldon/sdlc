# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2694d9fa-0cab-43d9-bb91-c05a9b06f907
Task: land-review

### Call 1

Command:
    ls .sdlc/work/549-simple-harness-rule .sdlc/work/549-simple-harness-rule/build .sdlc/work/549-simple-harness-rule/reviews/*; git diff --stat 5b5d1b360ec460835a71005f0d7725eb10f7e5c2...HEAD
Exit: 0
Output:
     .../reviews/round-1/docs.md                        |  18 +
     .../549-simple-harness-rule/runs/approver.sessions |   1 +
     .../549-simple-harness-rule/runs/builder.sessions  |   1 +
     .../work/549-simple-harness-rule/runs/costs.jsonl  |   7 +
     .../work/549-simple-harness-rule/runs/land-step.md |   6 +
     .../549-simple-harness-rule/runs/land-times.jsonl  |   1 +
     .../549-simple-harness-rule/runs/machine-use.jsonl |  29 ++
     .../runs/machine-waits.jsonl                       |  14 +
     .../work/549-simple-harness-rule/runs/mend-causes  |   2 +
     .sdlc/work/549-simple-harness-rule/runs/mended     |   2 +
     .sdlc/work/549-simple-harness-rule/runs/owed.md    |   5 +
     .../549-simple-harness-rule/runs/ready-waits.jsonl |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .sdlc/work/549-simple-harness-rule/runs/step.md    |   6 +
     .sdlc/work/549-simple-harness-rule/runs/unrun      |   0
     AGENTS.md                                          |   6 +
     37 files changed, 1261 insertions(+)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/549-simple-harness-rule; cat .sdlc/work/549-simple-harness-rule/{intent.md,checks.md,decisions.md,decision.md,notes.md,entries.md,findings.md}; cat .sdlc/work/549-simple-harness-rule/build/{land-1.gate.md,land-accept.md}
Exit: 0
Output:
        (no output)
    - The intent names the proposed intent it opens: exit 0, passed
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: fb1577e2838b5543
    By: train

    - The product doc holds the four principles and their bet: exit 0, passed
        (no output)
    - Every outcome line is unchanged: exit 0, passed
        (no output)
    - AGENTS.md points at the principles from its own section: exit 0, passed
        (no output)
    - The review's cost pass holds the class: exit 0, passed
        (no output)
    - The intent names the proposed intent it opens: exit 0, passed
        (no output)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/549-simple-harness-rule; git diff 5b5d1b360ec460835a71005f0d7725eb10f7e5c2...HEAD -- .sdlc/PRODUCT.md .sdlc/REVIEW.md AGENTS.md; cat .sdlc/work/549-simple-harness-rule/reviews/round-1/behaviour.md; git status --short
Exit: 0
Output:
    - **Cost pass holds the class:** passes. There is one bold bullet, with the class text.
    - **Intent names I1:** passes. `intent.md` has `proposed: [I1]`. Decision D1 on that line is still open in `decisions.md`.

    The change is uncommitted in the worktree (three modified files), so `git diff main...HEAD` is empty. Several earlier commands exited 75 waiting for a slot and never ran; the ones cited below did run. My first try at the line-cap test named

    ## Evidence

    ```
    $ git status --short; git diff HEAD --stat
    $ git diff HEAD -- .sdlc/PRODUCT.md .sdlc/REVIEW.md AGENTS.md
    $ uv run --group dev pytest -q tests/test_defaults.py tests/test_feature_map.py tests/test_nothing_local.py
    ```
     M .sdlc/work/549-simple-harness-rule/build/land-accept.md
     M .sdlc/work/549-simple-harness-rule/runs/land-step.md
     M .sdlc/work/549-simple-harness-rule/runs/land-times.jsonl
     M .sdlc/work/549-simple-harness-rule/runs/machine-use.jsonl
     M .sdlc/work/549-simple-harness-rule/runs/machine-waits.jsonl
     M .sdlc/work/549-simple-harness-rule/runs/reviewer-behaviour.sessions
     M .sdlc/work/549-simple-harness-rule/runs/session-start.jsonl
    ?? .sdlc/work/549-simple-harness-rule/build/land-1.gate.md

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_defaults.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [ 47%]
    ........................................................................ [ 94%]
    ........                                                                 [100%]
    152 passed in 55.19s

### Call 5

Command:
    echo "$SDLC_CPUS"; git diff 5b5d1b360ec460835a71005f0d7725eb10f7e5c2...HEAD --stat -- . ':!.sdlc/work'
Exit: 0
Output:
    1
     .sdlc/PRODUCT.md | 17 +++++++++++++++++
     .sdlc/REVIEW.md  |  8 ++++++++
     AGENTS.md        |  6 ++++++
     3 files changed, 31 insertions(+)

### Call 6

Command:
    grep -n -B14 -A3 'Two apply everywhere\|^## Pass' .sdlc/REVIEW.md guide/review.md
Exit: 0
Output:
    guide/review.md-101-`/sdlc:retro` proposes them, from the bugs that got past a review and the findings it made.
    guide/review.md-102-
    guide/review.md:103:## Pass 2 — Contract
    guide/review.md-104-
    guide/review.md-105-Does the change stay inside the invariants the host's policy doc (`[docs] policy`, `CLAUDE.md`, or
    guide/review.md-106-`AGENTS.md` when that is the only one) declares? Check each one the diff comes near. If the change
    guide/review.md-107-genuinely *needs* one to move, that's an edit to the policy with its own reasoning in `spec.md`,
    guide/review.md-108-not a quiet exception.
    guide/review.md-109-
    guide/review.md:110:Two apply everywhere:
    guide/review.md-111-
    guide/review.md-112-- **Confirm before writing.** Any new path that writes something real drafts it, shows it, and
    guide/review.md-113-  waits for a yes. Approval is per-invocation, never standing. A write path that doesn't wait for
    guide/review.md-114-  approval is blocking.
    guide/review.md-115-- **No secrets in the repo.** A key, token or password committed in any form is blocking.
    guide/review.md-116-
    guide/review.md:117:## Pass 3 — Cost and simplification
    guide/review.md-118-
    guide/review.md-119-- **Reuse over reimplementation.** An existing function or tool before a new one.
    guide/review.md-120-- **Nothing speculative.** Configuration nobody sets, a layer with one caller, a flag for a case

### Call 7

Command:
    git diff 5b5d1b360ec460835a71005f0d7725eb10f7e5c2...HEAD -- .sdlc/PRODUCT.md .sdlc/REVIEW.md AGENTS.md
Exit: 0
Output:
    +  what a script could print, a side file restating a docstring, or a script doing what Claude Code
    +  already does and guarding nothing. Ask what would do instead, unless the change's intent or spec
    +  says why none would.
    diff --git a/AGENTS.md b/AGENTS.md
    index dd64d6a4..e2110f87 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -43,6 +43,12 @@ session with no reinstall. A marketplace registered from GitHub is a copy in
     `plugin.json` is bumped and `claude plugin update` runs. `pyproject.toml` is not a package
     (`package = false`); it only gives the tests an environment.

    +## Design rule
    +
    +Apply the *Principles* in `.sdlc/PRODUCT.md` to every change; they are said there alone. A change
    +that adds a prescription (prose telling the model what to do, a fixed step, a script doing a
    +built-in's job) says in its intent or spec why a fact, a tool or a built-in wouldn't do.
    +
     ## Architecture

     This is the map: the boundaries, and the rules no one function shows. Each rule's detail is said

