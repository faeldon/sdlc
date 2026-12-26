# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 15556943-25cb-41e6-aabf-9221de2ec586
Task: review

### Call 1

Command:
    cd .sdlc/work/569-builder-lays-out-light-review && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 42f8eee6237c922f8adc18bbdfe3003f811d7e72
    Untracked: 2
    Changed: 83269ea0043106e3df2b51c0b390955e64f440bf397146cc5dfcfd29053f7b78
    Build: f909e6e8af04290e
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 459.3
    2dfe62a8 Close 567-remote-gate-holds-one-core
    50692b26 A round gate that runs on GitHub holds one core, not a gate's share
    9981ac1f Close 559-builder-check-counts-as-round-gate

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/569-builder-lays-out-light-review && git status --short | head; sed -n 80,200p .sdlc/work/569-builder-lays-out-light-review/spec.md | head -60; SDLC_N=${SDLC_CPUS:-2}; uv run --group dev pytest -q -n $SDLC_N -k "skip or panel" tests/test_run_records.py tests/test_factory_depth.py tests/test_retro.py tests/test_board.py 2>&1 | tail -15
Exit: 0
Output:
    ## Contracts touched

    - **A skill's WAIT, what it approves** (`.sdlc/SDLC.md`, *Always Tier 2*). The build skill's yes now approves a light panel the builder may narrow, within the stated floor. The script words it (`run_clauses()`, `build_preview()` from the sa
    - **What a key a host already has means** (`.sdlc/SDLC.md`). `[light] reviewers` unset used to mean "code, plus behaviour, plus test at Tier 2". It now means "code always, behaviour and test unless the builder's first report skips them, wit
    - **Agents that judge have no Write. Only the builder and the resolver edit. The builder doesn't review.** Unchanged: the builder writes one more line in its own report, and no agent writes the panel record. The conflict of interest (the bu
    - **A record is parsed in `run_records.py` alone** (AGENTS.md, *Modules loaded by path*). `skipped_reviews()` and `SKIPPED:` live there. `factory.py`'s `read_step()` copy, if it stays, is pinned as today.
    - **A verdict is a verdict only while the ledger vouches for it.** The panel record is vouched, and unvouched reads as none.
    - **`[review] sensitive` is matched by the script, never judged, and a change can't lighten its own review.** The panel applies only once `depth()` says light, from the base branch's list, and the floor is read from the base branch's `facto
    - **The landing's WAIT approves itself only with no risk signal.** No new signal: a skip is shown, not signalled (see the questions below).
    - **Autopilot.** Unchanged rules: a run under autopilot reads the same panel. Autopilot's state is untouched.
    - **Windows.** The record is written with `newline="\n"`, and paths in it are POSIX.
    - **Nothing public names the agent; nothing local.** Test data uses neutral reasons ("only README prose changed").

    ## Alternatives rejected
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 66%]
    .....................................                                    [100%]
    109 passed in 11.92s

### Call 3

Command:
    grep -n "SKIP REVIEW\|first report alone\|joins by its own rule" plugins/factory/agents/builder.md; grep -n "builder report may skip\|the floor, so nothing\|panel.md\|lays out the panel\|may skip the added light" plugins/factory/README.md; grep -n "less any of\|plus one docs-only" plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    333:need is one line, `- SKIP REVIEW: <reviewer>: <why>`, the why saying what in the diff makes that
    334:review needless (`- SKIP REVIEW: behaviour: only README prose and a test's fixture changed`). The
    335:script reads these lines from the run's first report alone, and only at the light depth: a later
    789:  never the depth. **The builder lays out the panel.** With `[light] reviewers` unset, the run's
    793:  `build/round-<N>.panel.md` and reads that record alone, once a run, at the light depth alone:
    1181:  build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines, SKIP: none or UNREAD: <why>: the
    1405:                                           # builder report may skip either, with a reason; set,
    1407:                                           # the floor, so nothing is skipped
    1685:- **The builder may skip the added light reviewers, never `code`** (569): reviewers were the
    207:> <rounds> rounds (or <light reviewers> in up to <light rounds>, less any of <skippable> its
    208:> builder's first report skips with a reason, plus one docs-only round when the last keeps only doc

### Call 4

Command:
    tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -c 'or of one that joins by its own rule (`docs`, `ui`, `ux`) is refused'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -c '\*\*The builder lays out the panel.\*\* With `\[light\] reviewers` unset'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -c 'The builder may skip the added light reviewers, never `code`'; sed -n 207,209p plugins/factory/skills/build/SKILL.md; sed -n 1179,1182p plugins/factory/README.md
Exit: 0
Output:
    1
    1
    1
    > <rounds> rounds (or <light reviewers> in up to <light rounds>, less any of <skippable> its
    > builder's first report skips with a reason, plus one docs-only round when the last keeps only doc
    > changes, when the diff touches no sensitive path), and, on a diff touching <ui paths>, the ui and
      build/round-<N>.answered.md   ANSWERED: lines and the report's REPORT: hash, for a round only
                                    answers wrote; read only while the records ledger vouches for it
      build/round-<N>.panel.md      SKIP: <reviewer>: <why> lines, SKIP: none or UNREAD: <why>: the
                                    skips a run's first report laid out, written beside it by agent

