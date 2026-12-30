# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7c479a46-2d09-447b-a7e5-88c48417c96f
Task: review

### Call 1

Command:
    cd .sdlc/work/682-qualifying-account-lands-directly-under-pr && ls; cat intent.md spec.md checks.md decisions.md 2>&1 | head -300; cat build/round-1.gate.md | head -40
Exit: 0
Stages: 0 0
Output:
    R17. Readers of the record treat a direct entry correctly:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: aff8a1b846cd371cc7f3ab41d04d330f51f0e6cd
    Untracked: 1
    Changed: 568a591c7334b7a8b415f6ed3caa8f962e944eaa56c39c844ab1c22c9ebce3d1
    Build: 400981741bc480f0
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 405.6s, ended 2026-12-30T01:51:18Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/682-qualifying-account-lands-directly-under-pr && sed -n 95,400p .sdlc/work/682-*/spec.md; echo ======; cat .sdlc/work/682-*/checks.md; git status --short | head
Exit: 0
Output:
    grep -qzE 'Landing[[:space:]]+directly:[[:space:]]+`\[git\][[:space:]]+direct`' docs/REFERENCE.md
    grep -qzE 'is[[:space:]]+no[[:space:]]+boundary' docs/REFERENCE.md
    grep -qzE 'a[[:space:]]+ruleset[[:space:]]+stays[[:space:]]+optional' docs/REFERENCE.md
    grep -qzE 'Sdlc-LandedVia:[[:space:]]+way=direct' docs/REFERENCE.md
    grep -qF 'way=direct' scripts/metrics.py
    grep -qF 'way=direct' docs/FEATURES.md
    grep -qF '_push_direct()' AGENTS.md
    grep -qzE 'yes,[[:space:]]+land[[:space:]]+it[[:space:]]+directly' AGENTS.md
    grep -qF 'permission(timeout)' docs/CONTRIBUTING.md
    ```
     M .sdlc/setup.json
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py

### Call 3

Command:
    ls tests/test_direct_landing.py; export SDLC_CPUS=${SDLC_CPUS:-2}; timeout 800 uv run --group dev pytest -q tests/test_direct_landing.py -n 2 2>&1 | tail -8
    grep -n "direct.offered\|direct.preview\|--way direct\|answer .yes. to propose" skills/close/pull-request.md skills/close/SKILL.md | head
    grep -n "Landing directly\|no boundary\|stays optional\|way=direct" docs/REFERENCE.md | head; grep -c "way=direct" scripts/metrics.py docs/FEATURES.md; grep -n "_push_direct()\|permission(timeout)" AGENTS.md docs/CONTRIBUTING.md | head -4; grep -n "yes, land it directly" AGENTS.md | head -2
Exit: 0
Stages: 0 0
Output:
    ..............................                                           [100%]
    30 passed in 10.99s
    skills/close/pull-request.md:70:With `direct.offered` true, the `question` names both ways and its parentheses hold three answers:
    skills/close/pull-request.md:71:ask `yes`, with `preview`, `yes, land it directly`, with `direct.preview`, and `no`. The direct
    skills/close/pull-request.md:73:as for everyone. Without `direct.offered`, it is the two answers as below.
    skills/close/pull-request.md:97:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --way direct --approved <direct.approves>
    skills/close/pull-request.md:120:`/sdlc:close <NNN>` again, or answer `yes` to propose it. A refusal for a change behind the remote's
    skills/close/SKILL.md:152:`direct.offered` true, it has a third answer, `yes, land it directly`, previewed with
    skills/close/SKILL.md:153:`direct.preview` (`pull-request.md`). Only
    472:**Landing directly: `[git] direct`.** A base branch on `land = "pr"` may also name the lowest GitHub
    482:offered the answer, and is no boundary: GitHub's reply to the push is the authority, so a ruleset
    483:that refuses the push is a refusal like any other, and a ruleset stays optional.
    489:`Sdlc-LandedVia: way=direct` last, records it, and pushes it, unforced, to the base branch, whatever
    3856:(`way=direct`) sits right on its `Sdlc-Base:`. A `Close` commit from before the
    scripts/metrics.py:1
    docs/FEATURES.md:1
    AGENTS.md:402:  `_push_direct()`, called only by `_land_direct()`, which pushes a direct landing's `Close` to
    docs/CONTRIBUTING.md:677:- `permission(timeout)`: the signed-in account's role on the repo, `{role, why}`, `role` one of
    175:close also offers `yes, land it directly` (682, `_land_direct()`): its `Close` recorded as `direct`

