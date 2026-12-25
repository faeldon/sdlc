# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 77a7f617-b1b0-4afb-a1d3-aee67ccc8dd8
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; ls .sdlc/work/554-retro-setup-drop-through-pr .sdlc/work/554-retro-setup-drop-through-pr/build; cat .sdlc/work/554-retro-setup-drop-through-pr/checks.md; grep -n "Sdlc-Counted" scripts/sdlc.py | head -30
Exit: 75
Output:
    554-retro-setup-drop-through-pr: the machine's slots stayed short for 304s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; ls .sdlc/work/554-retro-setup-drop-through-pr .sdlc/work/554-retro-setup-drop-through-pr/build; cat .sdlc/work/554-retro-setup-drop-through-pr/checks.md; grep -n "Sdlc-Counted" scripts/sdlc.py | head -30
Exit: 75
Output:
    554-retro-setup-drop-through-pr: the machine's slots stayed short for 303.6s, so the command didn't run

## Run 2

Session: 77a7f617-b1b0-4afb-a1d3-aee67ccc8dd8
Task: mend

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; ls .sdlc/work/554-retro-setup-drop-through-pr .sdlc/work/554-retro-setup-drop-through-pr/build; cat .sdlc/work/554-retro-setup-drop-through-pr/checks.md; grep -n "Sdlc-Counted" scripts/sdlc.py | head -30
Exit: 0
Output:
    git init -q -b main "$at/repo"
    cd "$at/repo"
    git config user.name Ada
    git config user.email ada@example.com
    mkdir .sdlc
    printf '[git]\nland = "pr"\n\n[archive]\ntarget = "none"\n' > .sdlc/config.toml
    git add -A
    git commit -q -m "Set the repo up for the sdlc plugin"
    for said in "Refresh the sdlc setup for 1.0.0" "Retrospective 2026-01-02" "Drop 001-reopen-drafts"; do
      git commit -q --allow-empty -m "$said"
    done
    git remote add origin "$at/remote.git"
    git push -q -u origin main
    git update-ref refs/sdlc/dropped/001-reopen-drafts HEAD
    said=$(uv run --quiet --script "$from/scripts/sdlc.py" pr-check || true)
    printf '%s' "$said" | grep -qF '"prerequisites"'
    if printf '%s' "$said" | grep -qiE 'retro|setup|drop'; then exit 1; fi
    ```
    11276:    (`Sdlc-Counted`, 554), which GitHub put it well after: its row holds that as `counted`, the
    11283:    fmt = "%x1e%H%x00%h%x00%aI%x00%s%x00%(trailers:key=Sdlc-Counted,valueonly,separator=%x20)"

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; sed -n 11265,11330p scripts/sdlc.py; cat .sdlc/work/554-retro-setup-drop-through-pr/build/round-2.gate.md | head -15; grep -n "Sdlc-Counted\|window" AGENTS.md | head; grep -n "since the last\|next retrospective's boundary" docs/REFERENCE.md
Exit: 0
Output:
    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 1bcb508bdc6030c28ef71c46f4da5c07a22e5d93
    Untracked: 4
    Changed: 5f9cd1c3cb9cc93d4111d2c4a276af01d8a84797f042f89e2f6e8013265434a1
    Build: 67d70c69db399cf0
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 498.4
    Waited: 0.0
    238:is `"pr"`: `closing._record_pr()`; its `Sdlc-Counted` commit starts the next window), holding the
    258:REFERENCE.md, *Retrospectives*, *The product doc* and *A retrospective's window*.
    531:- **The scripts run on Windows** (`tests/test_windows.py`): no module that exists on one platform
    1740:message)`. On a deep diff, a fix round's fresh review reads only the fixes since the last round and
    2191:`sdlc.py status` says **Retro due** after `retro.after_releases` releases since the last one (2
    2193:history, everything since the last `Retrospective YYYY-MM-DD` commit, or since the commit its
    2690:retro-commit` commits those files and nothing else, as the next retrospective's boundary (where

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; d=$(mktemp -d); cd $d; git init -q -b main; git config user.name a; git config user.email a@b.c; git commit -q --allow-empty -m first; printf 'x\n\nSdlc-Counted: abc\n def\n' | git commit -q --allow-empty -F -; git commit -q --allow-empty -m "Retrospective 2026-01-02"; cd - >/dev/null; python3 - "$d" <<'E'
    import importlib.util,sys,pathlib
    s=importlib.util.spec_from_file_location("sdlc","scripts/sdlc.py");m=importlib.util.module_from_spec(s);sys.modules["sdlc"]=m;s.loader.exec_module(m)
    print(m.retrospectives(pathlib.Path(sys.argv[1]),"main"))
    E
    sed -n 2190,2197p docs/REFERENCE.md; sed -n 2688,2693p docs/REFERENCE.md; sed -n 236,240p AGENTS.md
Exit: 0
Output:
    ModuleNotFoundError: No module named 'frontmatter'

    `sdlc.py status` says **Retro due** after `retro.after_releases` releases since the last one (2
    by default), or after any major release, and never runs it for you. `sdlc.py retro` counts, from
    history, everything since the last `Retrospective YYYY-MM-DD` commit, or since the commit its
    `Sdlc-Counted` line names (*Landing through a pull request*, *A retrospective's window*): the
    changes closed and dropped (tier, impact, size, days open, the first paragraph of each problem,
    what they cost), rework (each change that fixed an earlier one, as declared on its intent's
    `reworks: [041]` line or by a fixed bug's `Introduced by:`, with `rework_questions` beside it: lines
    unthemed entry a `Theme:`, on open ideas and bugs only (never a nit, or an entry being built), and
    names the seeds it judges no longer wanted for you to retire with `/sdlc:idea`. `sdlc.py
    retro-commit` commits those files and nothing else, as the next retrospective's boundary (where
    `land` is `"pr"`, it proposes them: *Landing through a pull request*, *A retrospective's window*),
    and refuses a register entry removed or changed beyond those two lines. With them it commits a
    report it writes itself, `.sdlc/retros/<date>.md`, rendered from `templates/retro.md`: its figures
    **Retrospectives: `retro()`.** Read-only but for its report, and bounded by the newest
    `Retrospective YYYY-MM-DD` commit, which only `cmd_retro_commit` writes (or proposes, where `land`
    is `"pr"`: `closing._record_pr()`; its `Sdlc-Counted` commit starts the next window), holding the
    direction doc, the register, the product doc and the report, nothing else. It reads the day's
    insights draft, `.sdlc/retros/<date>.insights.md`, and its experience draft (`<date>.experience.md`,

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/554-retro-setup-drop-through-pr; d=$(mktemp -d); (cd $d; git init -q -b main; git config user.name a; git config user.email a@b.c; git commit -q --allow-empty -m first; printf 'x\n\nSdlc-Counted: abc\n def\n' | git commit -q --allow-empty -F -; git commit -q --allow-empty -m "Retrospective 2026-01-02"); cat > /tmp/r554.py <<'E'
    import importlib.util,sys,pathlib
    s=importlib.util.spec_from_file_location("sdlc","scripts/sdlc.py");m=importlib.util.module_from_spec(s);sys.modules["sdlc"]=m;s.loader.exec_module(m)
    print(m.retrospectives(pathlib.Path(sys.argv[1]),"main"))
    E
    uv run --quiet --script scripts/sdlc.py --help >/dev/null 2>&1; uv run --group dev python /tmp/r554.py $d 2>&1 | tail -5; uv run --group dev pytest -q tests/test_record_pull_request.py -n 2 2>&1 | tail -4
Exit: 0
Output:
    [{'sha': '1295ca1', 'date': '2026-01-02'}]
    ........................................................................ [ 43%]
    ........................................................................ [ 87%]
    .....................                                                    [100%]
    165 passed in 89.04s (0:01:29)

