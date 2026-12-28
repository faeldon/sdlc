# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 85ee3d22-f296-4576-90ce-07bf47a6e50f
Task: review

### Call 1

Command:
    cd .sdlc/work/663-manifests-say-what-ships && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
    Build: b57a11af881afdc9
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 525.2
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/663-manifests-say-what-ships && git diff $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) --stat | tail; git diff $(git merge-base HEAD main) -- .claude-plugin plugins/factory/.claude-plugin tests/test_feature_map.py; sed -n 1,25p README.md; grep -n -i "arbiter\|marshal\|resolver" plugins/factory/README.md | head -8; uv run --group dev pytest tests/test_feature_map.py -q -k retired 2>&1 | tail -3; claude plugin validate --strict . 2>&1 | tail -3; claude plugin validate --strict plugins/factory 2>&1 | tail -3
Exit: 0
Output:
    | `/sdlc:bug` | when something shipped is broken: file it with a severity, or retire or retag one (`--retire <id> <reason>` and `--retag <id> <tag>` do it straight away); in another repo, a bug in the plugin itself goes to the plugin's issu
    | `/sdlc:triage` | when people have filed GitHub issues: check each, then file, attach or close it |
    | `/sdlc:review-pr` | when a teammate's pull request waits on you, in a repo that lands through them: ship's reviewers draft one review, and your yes, which picks the verdict, posts it as you |
    | `/sdlc:health` | now and then: run the repo's scans and route every finding |
    153:                arbiter weighs what they ask for; builder reworks what it keeps
    217:  a stack that conflicts goes to the `resolver`, an agent of its own given every change's
    223:  branch. With two or more changes live, the `marshal`, a read-only agent, rules where a fixed
    229:  `marshal`, back to you under Needs you), `STOP`, or, on a red tip, `FAULT <change>` with whole
    240:  replays it with no resolver when the conflict's two sides are the same; one a review or a
    336:  stops only because its arbiter kept changes, and the change keeps its place. Its builder
    340:  sensitive path, 651) run together, its arbiter weighs what they
    344:  marshal's `FAULT` names two changes, each `EVIDENCE:` line proving one of them alone (a red of
    ..                                                                       [100%]
    2 passed, 13 deselected in 0.58s
    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 3

Command:
    ls plugins/factory/agents; grep -n -i "planner\|intent-writer" plugins/factory/README.md | head -5
Exit: 0
Stages: 0 0
Output:
    approver.md
    arbiter.md
    autopilot-planner.md
    builder.md
    intent-writer.md
    marshal.md
    resolver.md
    reviewer-behaviour.md
    reviewer-code.md
    reviewer-docs.md
    reviewer-security.md
    reviewer-test.md
    reviewer-ui.md
    reviewer-ux.md
    spec-writer.md
    1378:a seed's spec-writer, autopilot's planner and intent-writer) gets `claude --effort <level>` from
    1385:`autopilot-planner` and `intent-writer`; never `max` unless you set it. A key set to `default`
    1736:# builder = "high"                         # keys: every role, autopilot-planner, intent-writer,
    1806:autopilot's planner and intent-writer replies and a seed's spec draft, which owe no record (the
    1867:`Close` commit, a Tier 2's spec drafted and copied (`write-spec --by autopilot`); asks the planner

