# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4788d20f-c750-49ed-aef5-ed8b6ad3e2d3
Task: land-review

### Call 1

Command:
    cd .sdlc/work/682-*/ && ls; cat intent.md | head -80; cat spec.md | head -150; cat checks.md; ls build reviews 2>/dev/null; cat build/round-*.gate.md | head -30; git diff d8806b44b5ae032b2e367fae0212de6204d6ed5b...HEAD --stat
Exit: 0
Output:
     plugins/factory/skills/land/SKILL.md               |    2 +-
     scripts/closing.py                                 |  464 +-
     scripts/metrics.py                                 |    6 +-
     scripts/run_records.py                             |   19 +-
     scripts/sdlc.py                                    |   38 +-
     scripts/trackers/github.py                         |   26 +-
     skills/close/SKILL.md                              |    4 +-
     skills/close/pull-request.md                       |   25 +
     tests/fake_gh.py                                   |   11 +
     tests/test_archive.py                              |   31 +
     tests/test_checkout.py                             |    3 +
     tests/test_config_resolution.py                    |   22 +
     tests/test_deploy_lifecycle.py                     |    8 +-
     tests/test_direct_landing.py                       |  573 +++
     tests/test_land.py                                 |   13 +
     tests/test_modules.py                              |    4 +-
     tests/test_proposal_lifecycle.py                   |   46 +-
     tests/test_pull_request.py                         |   17 +
     tests/test_skills.py                               |   17 +-
     78 files changed, 8176 insertions(+), 120 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/682-qualifying-account-lands-directly-under-pr && git status --short | head; SDLC_CPUS=${SDLC_CPUS:-2}; timeout 800 uv run --group dev pytest tests/test_direct_landing.py -q -n 2 -x 2>&1 | tail -15; for f in 'direct.offered' ; do grep -c "$f" skills/close/pull-request.md; done; grep -c 'is no boundary\|is[[:space:]]*no' docs/REFERENCE.md
Exit: 0
Output:
     M .sdlc/work/682-qualifying-account-lands-directly-under-pr/build/land-accept.md
     M .sdlc/work/682-qualifying-account-lands-directly-under-pr/runs/land-step.md
     M .sdlc/work/682-qualifying-account-lands-directly-under-pr/runs/land-times.jsonl
     M .sdlc/work/682-qualifying-account-lands-directly-under-pr/runs/machine-use.jsonl
     M .sdlc/work/682-qualifying-account-lands-directly-under-pr/runs/reviewer-behaviour.sessions
     M .sdlc/work/682-qualifying-account-lands-directly-under-pr/runs/session-start.jsonl
    ?? .sdlc/work/682-qualifying-account-lands-directly-under-pr/build/land-1.gate.md
    bringing up nodes...
    bringing up nodes...

    ................................                                         [100%]
    32 passed in 10.94s
    2
    40

### Call 3

Command:
    grep -n 'Landing directly\|no boundary\|ruleset stays\|LandedVia' docs/REFERENCE.md | head; grep -n 'way=direct' scripts/metrics.py docs/FEATURES.md; grep -n '_push_direct()\|land it directly' AGENTS.md | head -3; grep -n 'permission(timeout)' docs/CONTRIBUTING.md; grep -n 'direct' skills/close/pull-request.md skills/close/SKILL.md | head -20
Exit: 0
Stages: 0 0
Output:
    503:offered the answer, and is no boundary: GitHub's reply to the push is the authority, so a ruleset
    504:that refuses the push is a refusal like any other, and a ruleset stays optional.
    511:issue and each on its `closes:` line and `Sdlc-LandedVia: way=direct` last, records it, and pushes
    3880:is measured from its commits as they landed, counted back from its `Close` by `Sdlc-LandedVia`'s
    scripts/metrics.py:228:(682) says `Sdlc-LandedVia: way=direct`, with nothing to count: its `Close` sits right on its
    docs/FEATURES.md:228:- **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed, or one a qualifyin
    179:close also offers `yes, land it directly` (682, `_land_direct()`): its `Close` recorded as `direct`
    406:  `_push_direct()`, called only by `_land_direct()`, which pushes a direct landing's `Close` to
    677:- `permission(timeout)`: the signed-in account's role on the repo, `{role, why}`, `role` one of
    skills/close/pull-request.md:24:`direct` is there when the base branch sets `[git] direct`: its `floor`, the `role` GitHub gave the
    skills/close/pull-request.md:25:signed-in account, whether the third answer, `yes, land it directly`, is `offered`, and `why` not.
    skills/close/pull-request.md:26:Offered, it holds that answer's own `approves` and `preview`. A `state` of `direct` is a direct
    skills/close/pull-request.md:70:With `direct.offered` true, the `question` names both ways and its parentheses hold three answers:
    skills/close/pull-request.md:71:ask `yes`, with `preview`, `yes, land it directly`, with `direct.preview`, and `no`. The direct
    skills/close/pull-request.md:73:as for everyone. Without `direct.offered`, it is the two answers as below.
    skills/close/pull-request.md:93:After `yes, land it directly`, call `ExitWorktree` first, since the run removes the worktree, and give
    skills/close/pull-request.md:97:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --way direct --approved <direct.approves>
    skills/close/pull-request.md:116:For a direct landing (`way` `direct` in the report), report as `SKILL.md` says for a landed change,
    skills/close/SKILL.md:152:`direct.offered` true, it has a third answer, `yes, land it directly`, previewed with
    skills/close/SKILL.md:153:`direct.preview` (`pull-request.md`). Only

### Call 4

Command:
    grep -n -B1 -A1 'propose it' skills/close/pull-request.md | head -20; sed -n 490,500p docs/REFERENCE.md
Exit: 0
Output:
    119-GitHub's words as the refusal quotes them, that nothing changed here or there, and the two ways on:
    120:`/sdlc:close <NNN>` again, or answer `yes` to propose it. A refusal for a change behind the remote's
    121-base branch has the same two, with shipping it again on the new base in place of closing again.
    the change was proposed, where its measured time ends, and its committer date the day it landed. The
    retrospective reports how many changes landed this way and their median wait between the two.

    **Landing directly: `[git] direct`.** A base branch on `land = "pr"` may also name the lowest GitHub
    role whose account may land a change directly: `"admin"`, `"maintain"` or `"write"`. Unset, nobody
    may, and close is as above; any other value is a config warning, and reads as unset. For an account
    at or above that role, close's question keeps `yes`, which proposes the change as for everyone, and
    adds `yes, land it directly`, previewed with what the push sends; every other account sees the
    question word for word as before. The key is read from the base branch as `land` is (the remote's
    tip once this repo holds it), never from the change's own config or an edit in the main checkout,
    and the factory's landing names a change that sets it. The role is read through the tracker (`gh

