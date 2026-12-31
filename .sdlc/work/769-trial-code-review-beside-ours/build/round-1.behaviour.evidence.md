# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d610131a-a471-48de-86e7-24eb4af0361a
Task: review

### Call 1

Command:
    cd .sdlc/work/769-trial-code-review-beside-ours && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git diff --stat 363ac61e1b20bcc8e7046bd1fac377361e8eadd5 HEAD | tail -20
Exit: 0
Stages: 0 0
Output:
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 9e3d2f37415e166bca19f051e3a276f0b47364a4
    Untracked: 8
    Changed: e8f019d7cee0f39b8011873d71f551536dd8e0d7f21504002adac35b52ed273e
    Build: 4be190c61ccb1e04
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 373.7s, ended 2026-12-30T23:52:12Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/769-trial-code-review-beside-ours && for c in 'grep -cE "(^|[^\`.a-z_])trial\.result\(" plugins/factory/scripts/factory.py' 'grep -A6 -x "\[trial\]" .sdlc/factory.toml' 'git status --short | head -20'; do echo "== $c"; sh -c "$c"; done; uv run --quiet --script plugins/factory/scripts/factory.py trial 2>&1 | head -40; uv run --quiet --script plugins/factory/scripts/factory.py trial --sample 2>&1 | head -10
Exit: 0
Output:
     M tests/test_modules.py
     M tests/test_prompts.py
     M tests/test_stage_lifecycle.py
     M tests/test_windows.py
    ?? .sdlc/work/
    ?? plugins/factory/scripts/trial.py
    ?? tests/fixtures/code-review/
    ?? tests/prompts/arbitrate-trial.txt
    ?? tests/test_trial.py
    The /code-review trial (2f7acd26179d966a): 0 of 30 counted, $0.00 of $150 spent, 0 in flight.
    code: 0 important alone, 0 both found; 0 false, 0 minor, 0 against the spec; $0.00 in 0.0 min; 0 sent to the builder, $0.00 of rework.
    code-review: 0 important alone, 0 both found; 0 false, 0 minor, 0 against the spec; $0.00 in 0.0 min; 0 sent to the builder, $0.00 of rework.
    arbiter: $0.00 in 0.0 min.
    Left out: none. Failed: none.
    claude versions: none.
    Earlier trials: none. Dropped changes read: 0.
    Bugs filed against counted changes: 0, never part of the result.
    The arbiter is blind by what it is given and what its file tools may open, not by a wall: a shell can read the trial's files, and /code-review's writing style can be recognised.
    Result: none while the trial runs.
    The /code-review trial's blind sample (2f7acd26179d966a): 0 findings.

### Call 3

Command:
    grep -n "result(" plugins/factory/scripts/trial.py | head; grep -n "trial.result(" -r plugins scripts | head; grep -n "A trial: \|code-review = true\|scripts/trial.py" plugins/factory/README.md | head; grep -n "trial.py" docs/CONTRIBUTING.md | head -3; grep -n "command:code-review\|beside the code reviewer too\|\*\*\`trial\`\*\*" docs/FEATURES.md; grep -n "after 30\|after$\|differ from the defaults\|decides what" -B1 .sdlc/factory.toml | head -20
Exit: 0
Stages: 0 0
Output:
    69:the report (`report()`), its result only once `TRIAL_CHANGES` count (`result()`, called only from
    1042:def result(out: dict) -> dict:
    plugins/factory/scripts/factory.py:14554:    printed and nothing reads it (R19): `trial.result()` is called here alone."""
    plugins/factory/scripts/factory.py:14567:    said = trial.result(out)
    1043:- **A trial: `/code-review` beside our code reviewer (769), while `[trial] code-review` is on.**
    1864:# code-review = true                       # off until set: round 1 runs /code-review too
    2301:lives in `scripts/trial.py`, loaded and bound the same way, so it can be taken out whole. Its
    602:| `plugins/factory/scripts/trial.py` | the `/code-review` trial (769): the `[trial]` key, the take-in, the round's models and order, the scratch `/code-review` runs in, the reader of its reply, the pooling and marks, and `trial`'s repor
    94:- **`trial`**: a temporary trial of Claude Code's `/code-review` beside the factory's code reviewer, on while the base branch's `.sdlc/factory.toml` sets `[trial] code-review = true`: a change's first full review round, never autopilot's
    100:- **`/sdlc:ship`**: runs the gate, reviews the diff in its passes, writes `findings.md`, and commits the change with its folder. Overlaps: `command:code-review` (keep), `command:ship` (unevaluated), `command:steward` (unevaluated). Spec
    122:- **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds it, reviewers chec
    1-# The factory's settings for this repo (plugins/factory/README.md). Only [autopilot], [ui],
    2:# [models] and [trial] differ from the defaults. The machine's budget is the default, [machine]
    --
    33-# 769: /code-review beside our code reviewer, both on Opus, in each change's first full review
    34:# round, with the arbiter blind to who raised what. It ends by itself after 30 counted changes or
    35-# $150 of the trial's own reviewer and arbiter spend; `factory.py trial` shows the figures and the
    36:# rule's result. The person decides what stays: nothing removes a reviewer by itself.

