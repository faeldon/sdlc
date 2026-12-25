# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a3391fe7-e1fc-48ef-ad9f-5c25704e7e79
Task: review

### Call 1

Command:
    cd .sdlc/work/555-factory-lands-through-prs && ls . build reviews 2>/dev/null; cat intent.md | head -80; cat checks.md; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Build: 471b6cf93356e8d4
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 560.9s, ended 2026-12-25T13:35:36Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

    ## Attempt 2

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 1f38f8a31ef6be8fea805cdcc160c0586dee2652
    Untracked: 2
    Changed: 78dd3c1d13bdd08d3dce825e8cfc12d519972cc0d036c63e4fedf8cda42c62d8
    Remote: round_remote
    Build: f681a753a0f8251c

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/555-factory-lands-through-prs && sed -n 1,200p .sdlc/work/555-factory-lands-through-prs/spec.md | head -150; git grep -n -E "pr_mode_refusal|PR_MODE" -- plugins/factory/ tests/test_land.py; echo rc=$?
Exit: 0
Output:
    ## Contracts touched

    - **The factory commits only through `sdlc`'s own `ship` and `close`; `landing.py` is the one place.** It still is. A proposed change is never amended, and nothing new commits (R9).
    - **Only the named steps push; `_push_change()` is the one forced push, for a change's own branch.** The factory pushes nothing. Close's `_propose()` is the only push, as today. The base branch is never pushed, since close's finish has `pus
    - **The plugin never merges, approves or reviews a pull request.** Nothing here calls the tracker but close and pr-check, both `sdlc.py`'s own. GitHub's checks and reviews are never read as the gate (R5).
    - **`Sdlc-Landed:` has three values, never folded.** The landing commit is written by `land` as today, and close's rebase and GitHub's rebase merge keep its message (R12).
    - **The landing's WAIT approves itself only with no risk signal.** That's unchanged. Its yes now covers proposing, waiting and finishing, and R3's wording says so. A later run asks nothing unless close's `--check` names something the yes di
    - **Autopilot's bounds, holds and guards; `--by autopilot` only in its children.** All unchanged. Its question names the pull requests (R20), and the run's single yes covers only what it shows.
    - **The lifecycle tables declare every state and guard.** `MEMBER_LIFECYCLE` gains `proposed` (R18). `TRAIN_STEPS` and `RUN_STEPS` gain `wait`.
    - **`factory.py` never imports `sdlc.py`; a run's records are parsed in `run_records.py` alone.** The factory reads close's and pr-check's JSON output and never close's record. `member_state()` stays in `run_records.py`.
    - **Read-only readings run no host command but the named ones.** `land-check` now runs `sdlc.py pr-check`, which is `sdlc`'s own command, not a host's, and writes nothing.
    - **AGENTS.md says "The factory lands nothing this way (`pr_mode_refusal()`)".** That sentence of the map stops being true, and is replaced within the section's cap (R22). This is the change the intent asks for, not a side effect.

    ## Alternatives rejected

    - **Every change proposed at once, each on the base.** One review round for the batch, but GitHub merges in whatever order its rules pass. A later change can land without the one before it, on a tree no gate ran, with a `depends_on:` broken
    - **Stacked pull requests, each based on the one before.** Close proposes only into the base, and `_merged_shape()` reads only the base's line. Supporting a stack means a new path in close, which the intent rules out.
    - **A copy of close's proposal path in the factory.** Ruled out by the intent. It would also split the record that keeps reruns safe.
    - **The factory refreshing a stale proposal itself, or fetching and fast-forwarding the base.** Moving the base, and what its fast-forward deletes from the main checkout, is close's alone, behind its own question. A refresh the factory made
    rc=1

### Call 3

Command:
    ls tests/test_land_pr.py && timeout 800 uv run --group dev pytest tests/test_land_pr.py -q -n ${SDLC_CPUS:-2} 2>&1 | tail -15
Exit: 0
Output:
    tests/test_land_pr.py
    bringing up nodes...
    bringing up nodes...

    ........................                                                 [100%]
    24 passed in 94.65s (0:01:34)

### Call 4

Command:
    git grep -n -E "The factory doesn't land this way|The factory lands nothing this way" -- docs AGENTS.md plugins/factory/README.md; echo g=$?; for f in 'docs/REFERENCE.md|**A factory landing.**' 'docs/REFERENCE.md|A factory train proposes one change at a time' 'AGENTS.md|A factory train proposes this way' 'plugins/factory/README.md|`MERGE_WAIT` (3600)' 'plugins/factory/README.md|a train stopped at `wait` is no stop' 'plugins/factory/skills/autopilot/SKILL.md|proposes the rest in batches as pull requests'; do tr -s '[:space:]' ' ' < "${f%%|*}" | grep -qF -- "${f#*|}"; echo "$? ${f}"; done; tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'proposes where `land` is `"pr"`'; echo $?; grep -qF 'read `pr.md` too' plugins/factory/skills/land/SKILL.md; echo $?; grep -qF -- '- **`wait`**' plugins/factory/skills/land/pr.md; echo $?; grep -qF -- '- `wait`:' plugins/factory/skills/land/resume.md; echo $?
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 5

Command:
    git grep -n -E "The factory doesn't land this way|The factory lands nothing this way" -- docs AGENTS.md plugins/factory/README.md; echo g=$?; for f in 'docs/REFERENCE.md|**A factory landing.**' 'docs/REFERENCE.md|A factory train proposes one change at a time' 'AGENTS.md|A factory train proposes this way' 'plugins/factory/README.md|`MERGE_WAIT` (3600)' 'plugins/factory/README.md|a train stopped at `wait` is no stop' 'plugins/factory/skills/autopilot/SKILL.md|proposes the rest in batches as pull requests'; do tr -s '[:space:]' ' ' < "${f%%|*}" | grep -qF -- "${f#*|}"; echo "$? ${f}"; done; tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'proposes where `land` is `"pr"`'; echo $?; grep -qF 'read `pr.md` too' plugins/factory/skills/land/SKILL.md; echo $?; grep -qF -- '- **`wait`**' plugins/factory/skills/land/pr.md; echo $?; grep -qF -- '- `wait`:' plugins/factory/skills/land/resume.md; echo $?
Exit: 0
Output:
    g=1
    0 docs/REFERENCE.md|**A factory landing.**
    0 docs/REFERENCE.md|A factory train proposes one change at a time
    0 AGENTS.md|A factory train proposes this way
    0 plugins/factory/README.md|`MERGE_WAIT` (3600)
    0 plugins/factory/README.md|a train stopped at `wait` is no stop
    0 plugins/factory/skills/autopilot/SKILL.md|proposes the rest in batches as pull requests
    0
    0
    0
    0

