# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 06657ec6-822d-4719-a3c8-4e1263d9c7be
Task: land-review

### Call 1

Command:
    cd .sdlc/work/686-factory-train-lands-directly-under-pr && ls; ls build reviews 2>/dev/null; cat checks.md; sed -n 1,80p intent.md; cat build/round-*.gate.md | head -40
Exit: 0
Stages: 0 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 7d798ea161dd8a416c8febfec40fd7b55c10033e
    Untracked: 1
    Changed: cba54b89c38617835cf9bb0c161834431450562f719f0b8ddcac4172aea3c173
    Weighed: round_check 495.0s here, round_remote 69.2s overhead, so remote
    Remote: round_remote
    Build: 01d641d8d987812f
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 461.4
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

### Call 2

Command:
    git diff 88ba9955e50d3fb15ac630ecb4f927f3f3057aa8...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-test.sessions                    |    3 +
     .../runs/session-start.jsonl                       |   18 +
     .../runs/spec-draft.md                             |  318 ++
     .../runs/spec-questions.md                         |   54 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../spec.md                                        |  318 ++
     AGENTS.md                                          |   33 +-
     docs/PROCESS.md                                    |    5 +-
     docs/REFERENCE.md                                  |   17 +-
     plugins/factory/README.md                          |    7 +-
     plugins/factory/scripts/factory.py                 |    2 +
     plugins/factory/scripts/landing.py                 |  237 +-
     plugins/factory/scripts/train.py                   |   84 +-
     plugins/factory/skills/land/SKILL.md               |    3 +
     plugins/factory/skills/land/pr.md                  |   16 +-
     plugins/factory/skills/land/resume.md              |    3 +-
     scripts/closing.py                                 |   76 +-
     tests/test_land_direct_train.py                    |  673 ++++
     75 files changed, 7685 insertions(+), 85 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/686-factory-train-lands-directly-under-pr && cat .sdlc/work/686-factory-train-lands-directly-under-pr/build/land-1.gate.md | head -20; echo ---; cat plugins/factory/skills/land/pr.md | sed -n 1,200p; echo ---; git diff 88ba9955e...HEAD -- plugins/factory/skills/land/SKILL.md plugins/factory/README.md AGENTS.md docs/REFERENCE.md
Exit: 0
Output:
    +  through `sdlc.py close --way direct`, which pushes its `Close` to the remote's base itself, with no
    +  pull request and no `wait`; a push refused or a race lost stops it with nothing landed, and the
    +  factory still pushes nothing of its own. When the
       base branch moves under the
       train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`
       times, but past a move that touches only the register it rebases each change as it closes, with
    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index 94fa0bc0..d64b67ce 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -237,6 +237,9 @@ impacts, with `--by person` only):
     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --begin <NNN…> --by <auto or person>
     ```

    +On `yes, land directly`, add `--way direct` (`pr.md`). A clear batch, which approves itself, never
    +passes `--way`.
    +
     Its `brought_up` names each far-behind change it brought up to date, `to_resolve` each kept for
     its first stack's landing agent, and `left_out` each refused otherwise, ejected (a change whose
     skills' cases gave a result the question never showed among them, its way on

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/686-factory-train-lands-directly-under-pr && SDLC_CPUS=2 timeout 600 uv run --group dev pytest tests/test_land_direct_train.py -q -n 2 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    .................................                                        [100%]
    33 passed in 31.61s

### Call 5

Command:
    sed -n 1,25p plugins/factory/skills/land/SKILL.md | grep -n 'train'; grep -n 'train \*' plugins/factory/skills/land/SKILL.md | head; ls .sdlc/work/686-factory-train-lands-directly-under-pr/build/land-accept.md && cat .sdlc/work/686-factory-train-lands-directly-under-pr/build/land-accept.md | head -30
Exit: 0
Stages: 0 0
Output:
    - The docs name the direct train: exit 0, passed, 0.0s
        (no output)

    ## Attempt 2

    Verdict: PASS
    Build: fe312d6538bf57dd

    - The land skill offers the direct answer: exit 0, passed, 0.0s
        (no output)
    - The docs name the direct train: exit 0, passed, 0.0s
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: 4b1c8fbe3b73792f
    By: train

    - The land skill offers the direct answer: exit 0, passed, 0.0s

