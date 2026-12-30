# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4a913eb9-35b6-47e7-abca-11b413b1bb5c
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/.sdlc/work/708-pr-landing-remote-check-is-the-gate && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -40
Exit: 0
Stages: 0 0
Output:
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    Where the base branch lands through pull requests (`[git] land = "pr"`), a factory landing runs the
    host's suite up to three times for one change. The train gates the stack's tip locally with
    `[commands] check` before anything is pushed (`train.py`, its `gate` step). Pushing the change's
    branch then starts the host's CI on the pull request, which in this repo runs the same suite
    (`.github/workflows/check.yml`). Once GitHub merges it, CI runs a third time on the base branch.
    The first landing through a pull request here, 706 on 2026-12-30, showed all three: about 18
    minutes of local gate, then two full Actions runs. The Actions runs cost money, and the local
    gate holds a machine slot for work GitHub repeats. The plugin has no way for a host to say that
    its remote check is the one that blocks a landing, so it can only gate locally and in full.

    ## Outcome

    A host that lands through pull requests can name its remote check as the landing's gate. For such
    a host, a factory landing by pull request runs locally only what the host says CI doesn't run,
    ...
    </persisted-output>

### Call 2

Command:
    cat spec.md; echo ======; cat checks.md; echo =====; head -40 build/round-1.gate.md; cat decisions.md | head -30
Exit: 0
Output:
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: eb7285dd71d130b9b955a3d6f6f9d8c503b5bf13
    Changed: 89f384323040e0f8dc67b12b0e0381c417932aad72f6e71cf954e978b6b53520
    Build: d0a3250bb3b4bd55
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 408.7s, ended 2026-12-30T09:24:04Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    # Decisions

    - [ ] D1 (builder round 1, default): A red attempt's line for each failing check reads `<name>: failing, <pr url>/checks`, using the pull request's checks page as the link and `failing` as the word. Going ahead unless told otherwise.
      - OPTION: PR checks page and one word — uses what `check_runs()` already reads; the builder opens the page rather than the job's log
      - OPTION: each run's own `detailsUrl` and conclusion — links straight to the failing job; makes `check_runs` a dict per check, and every tracker and reader then carries the bigger shape
      - WHY: the spec names each failing check and its pull request but not a link per check; R6's `check_runs` is one word per name
      - REASON: spec

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate && git status --short | head; grep -n 'rest-pr\|\["check"\]\|pr_rest\|required checks\|by tree\|neither the ruleset' docs/REFERENCE.md | head -30; grep -n 'pr_checks\|gate=pr' plugins/factory/README.md | head; grep -n 'pr_checks\|pr_gate' plugins/factory/skills/land/pr.md | head
Exit: 0
Stages: 0 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/pr.md
     M scripts/closing.py
    37:pr_rest = "make rest-pr"                    # with git.pr_checks: what your CI leaves out, run once at a factory landing's tip
    110:pr_checks = ["check"]                       # optional, with land = "pr": the CI checks that gate a factory landing's pull requests in place of a local check
    582:- **At the tip** the train runs the leak scan, as before every push, then `[commands] pr_rest` in
    584:  tool). Its attempt says `Scope: pr_rest`. Unset, the leak scan alone decides. `check`,
    586:  remainder at a tip of two or more is bisected by `pr_rest` itself. `[commands] build` runs as
    588:- **pr-check's `required checks`** is `met` only when GitHub requires every named check before a
    613:required checks passed on a head whose tree matches the pushed commit's tree (match by tree, since
    615:release and a publish. The plugin writes neither the ruleset nor the workflow.
    700:- with `[git] pr_checks` named, `required checks`: GitHub requiring each of them on the base
    3240:`bisect_remote`, or a pull request gate's `pr_rest`, counts in none); `saved_s`, an `estimate`: `reused` times
    280:  the base branch also names `[git] pr_checks` (708, `landing.pr_gated()`), those checks on each
    288:  request is open; and it lands `gate=pr`. The holds a change releases are reported once it is
    27:branch names `[git] pr_checks`, both texts say `its local remainder (<pr_rest>) run once at the
    61:  (`resume.md` says how to report it). Where the base names `[git] pr_checks`, the step reads
    62:  close's `pr_gate`: a merge is finished only at `passed`, and any other merge stops for

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate && SDLC_CPUS=${SDLC_CPUS:-2} uv run --group dev pytest tests/test_land_pr.py tests/test_pull_request.py tests/test_train_lifecycle.py -q -n ${SDLC_CPUS:-2} 2>&1 | tail -8; uv run --quiet --script scripts/sdlc.py config 2>&1 | grep -n 'pr_checks\|pr_rest'; uv run --quiet --script scripts/sdlc.py drift 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 43%]
    ........................................................................ [ 54%]
    ........................................................................ [ 65%]
    ...........s............................................................ [ 76%]
    ........................................................................ [ 87%]
    ........................................................................ [ 98%]
    ..........                                                               [100%]
    657 passed, 1 skipped in 312.00s (0:05:11)
    25:    "pr_rest": null,
        }
      }
    }

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py config 2>&1 | grep -n -B1 -A3 'pr_checks\|"land"'; uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -20; grep -n 'rest-pr\|\["check"\]' docs/REFERENCE.md | head -3; grep -c '' docs/REFERENCE.md
Exit: 0
Output:
        "manifest": "2.4.0",
        "plugin": "2.4.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/708-pr-landing-remote-check-is-the-gate/guide/review.md"
        },
    37:pr_rest = "make rest-pr"                    # with git.pr_checks: what your CI leaves out, run once at a factory landing's tip
    110:pr_checks = ["check"]                       # optional, with land = "pr": the CI checks that gate a factory landing's pull requests in place of a local check
    3965

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py config 2>&1 | sed -n 215,245p; grep -n 'pr_checks' scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
          "close",
          "release"
        ],
        "land": "pr",
        "direct": "admin",
        "nudge_after_changes": 1,
        "base_source": "detected"
      },
      "checks": {
        "timeout": 300
      },
      "cases": {
        "scope": null,
    296:        # What a pull request's named checks (`[git] pr_checks`) leave out, run once at a factory
    446:        "pr_checks": [],
    719:    if cfg["git"]["pr_checks"] and cfg["git"]["land"] != "pr":
    720:        warnings.append('git.pr_checks is set with no [git] land = "pr": nothing reads it')
    792:            elif (section, key) == ("git", "pr_checks"):
    1147:        # `land`, `direct` and `pr_checks` only once set, so a host that never set them sees
    1152:            if (k, v) not in (("land", LAND_MODES[0]), ("direct", None), ("pr_checks", []))

### Call 7

Command:
    sed -n 1143,1156p scripts/sdlc.py; grep -n 'pr_checks' tests/test_sdlc.py | head -5
Exit: 0
Stages: 0 0
Output:
            "retro": cfg["retro"],
            "metrics": cfg["metrics"],
            # This checkout's lists; ship's `risk` reads the base branch's, which a change can't edit.
            "review": cfg["review"],
            # `land`, `direct` and `pr_checks` only once set, so a host that never set them sees
            # nothing new.
            "git": {
                k: v
                for k, v in cfg["git"].items()
                if (k, v) not in (("land", LAND_MODES[0]), ("direct", None), ("pr_checks", []))
            },  # fmt: skip
            # This checkout's; `_limited()` and `_cases_report()` read the base branch's, which a change
            # can't edit.
            "checks": cfg["checks"],
    2373:def test_pr_checks_and_pr_rest_are_config_keys(tmp_path: Path, capsys) -> None:
    2374:    """708 R1: `[git] pr_checks`, a list of check names, `[]` unset and then not shown, and
    2377:    assert sdlc.CONFIG_KEYS["git"]["pr_checks"] == []
    2382:    assert "pr_checks" not in out["git"] and out["commands"]["pr_rest"] is None
    2385:        '[commands]\npr_rest = "make rest"\n[git]\nland = "pr"\npr_checks = ["check", "lint"]\n',

