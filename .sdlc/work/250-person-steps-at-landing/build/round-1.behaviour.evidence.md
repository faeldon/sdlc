# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 75fe0d0f-8985-49c8-82dc-22e06d67f733
Task: review

### Call 1

Command:
    cd .sdlc/work/250-person-steps-at-landing && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat build/round-1.gate.md | head -20; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 567f5d85b2bac26f
    Exit: 0
    Seconds: 305.0
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release

### Call 2

Command:
    git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17
    496f0eb Close 246-own-files-and-readable-escalations
    2cadb44 Ship stages only the change's own files, and an escalation always shows its reasons

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/250-person-steps-at-landing && git status --short | head -30; grep -n "PERSON_RE\|def person_steps" plugins/factory/scripts/*.py | head
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/prompts/approve.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M tests/test_autopilot.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_prompts.py
    ?? .sdlc/work/250-person-steps-at-landing/
    ?? tests/prompts/approve-person.txt
    plugins/factory/scripts/factory.py:303:PERSON_RE = re.compile(r"^\s*- PERSON:\s*(?!\s*(?i:none|n/?a)\.?\s*$)(.+?)\s*$")
    plugins/factory/scripts/factory.py:1690:def person_steps(folder: Path) -> list[str]:
    plugins/factory/scripts/factory.py:1691:    """The person's steps the current run's builder reports name (`PERSON_RE`), each once by its
    plugins/factory/scripts/factory.py:1702:        for m in filter(None, map(PERSON_RE.match, lines)):

### Call 4

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_land.py tests/test_autopilot.py tests/test_prompts.py tests/test_modules.py -k "person or untestable or signal or prompt or question or modules" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 40%]
    ........................................................................ [ 81%]
    .................................                                        [100%]
    177 passed in 53.51s

### Call 5

Command:
    git diff plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/run_state.py
Exit: 0
Output:
         if any(c["checks"] for c in batch):
             # Again as stacked, by the loop itself while `checks.md` is the file this yes covers.
             parts.append("its acceptance checks run as shown, and again as stacked")
    +    if any(c.get("person") for c in batch):
    +        parts.append("its person's steps run or confirmed by you as shown")
         if with_cases:
             parts.append(
                 f"its skills' cases run as shown (at most ${factory.CASE_CAP_USD * with_cases})"
    diff --git a/plugins/factory/scripts/run_state.py b/plugins/factory/scripts/run_state.py
    index 90c002b..7e83e3c 100644
    --- a/plugins/factory/scripts/run_state.py
    +++ b/plugins/factory/scripts/run_state.py
    @@ -164,6 +164,7 @@ def loop_state(
         out.update(head_moved=moved, problems=problems, warnings=warnings, round=None, missing=[])
         out["mend"] = []
         out.update(exhausted=False, stuck=stuck, untestable=untestable)
    +    out["person"] = factory.person_steps(folder)
         out.update({k: run[k] for k in ("depth", "sensitive", "why", "reviewers")})
         out["limit"] = first - 1 + run["rounds"]
         out["first"] = first

### Call 6

Command:
    grep -n "person" plugins/factory/scripts/run_state.py plugins/factory/scripts/factory.py | head -30; grep -n "def loop_state" -A30 plugins/factory/scripts/run_state.py | grep -n "return" 
Exit: 0
Output:
    plugins/factory/scripts/factory.py:269:# The approver's answer on a `checks.md` changed since the person's yes (`--task land-checks`).
    plugins/factory/scripts/factory.py:300:# A builder report's step for a person at the landing, `<what, who runs it>` (250): it sends the
    plugins/factory/scripts/factory.py:301:# run nowhere, and the landing shows it for the person to run or confirm (`person_steps()`). An
    plugins/factory/scripts/factory.py:313:# new run's first. Its first line names the archive; `WORDS:` the person's own words, when they gave
    plugins/factory/scripts/factory.py:314:# any, as a ticked `R<k> (person, restart)` line in `decisions.md`, which the ledger reads past.
    plugins/factory/scripts/factory.py:317:RESTART_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, restart\): (.+?)\s*$")
    plugins/factory/scripts/factory.py:319:# A Tier 1 change upgraded to Tier 2 during its run, on the person's answer to a blocking decision,
    plugins/factory/scripts/factory.py:326:# A Tier 2 requirement moved to the spec's Verification (241), on the person's answer to the
    plugins/factory/scripts/factory.py:407:# A decision an agent can't make: a person's call. `blocking` stops the run until they answer;
    plugins/factory/scripts/factory.py:410:# The ledger, `decisions.md`: one line each, ticked once a person has decided it.
    plugins/factory/scripts/factory.py:411:# A third kind, `look`, is an approver's reason only the person can clear by acknowledging it
    plugins/factory/scripts/factory.py:415:# A line autopilot answered (216 R5): ticked, so the run goes on, but never the person's word.
    plugins/factory/scripts/factory.py:418:# What autopilot answers a look with: the same word `/sdlc-factory:decide` writes for the person's.
    plugins/factory/scripts/factory.py:430:# or a round, which `decisions` ticks with SETTLED (never the person's word); carried to the
    plugins/factory/scripts/factory.py:438:# `sdlc.py gate`) or `look` (the person acknowledges it in `/sdlc-factory:decide`). A word that is
    plugins/factory/scripts/factory.py:439:# neither, nor `D<n>`, still needs the person: it reads as a look.
    plugins/factory/scripts/factory.py:448:# The answer `/sdlc-factory:decide` writes when the person keeps the default the build assumed.
    plugins/factory/scripts/factory.py:472:> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
    plugins/factory/scripts/factory.py:473:> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
    11:146-        return {}, refusal

### Call 7

Command:
    grep -n '"person"' plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py | head; git diff plugins/factory/prompts/approve.md plugins/factory/agents/builder.md | head -60
Exit: 0
Output:
    +never stands in for a test the repo could run, and never goes in `checks.md`.
    +
     **In the round you were started for, a Tier 2 requirement asks first.** When your `build` task
     (not a rework, a fix or a resumed decision) finds a numbered requirement no test the repo can run
     could show, don't finish toward an escalation: raise a blocking decision, its first option `move
    diff --git a/plugins/factory/prompts/approve.md b/plugins/factory/prompts/approve.md
    index e3d19b4..7e6a71c 100644
    --- a/plugins/factory/prompts/approve.md
    +++ b/plugins/factory/prompts/approve.md
    @@ -21,6 +21,10 @@ Round ${round} kept again what round ${before} kept: ${stuck}; nothing a further

     The builder reports these requirements can't be tested: ${untestable}.

    +## person
    +
    +The builder names these as steps for a person at the landing, never an agent's: ${person}. Judge the rest of the change as if each is done there; if one stands in for a test the repo could run, ESCALATE and say so.
    +
     ## next-step

     Under `${reconsider}`, name the next step you'd take: a requirement to rewrite, a model to try, or an approach to change.

## Run 2

Session: b8530139-82bf-433e-a828-2140a80e6cbc
Task: mend

### Call 1

Command:
    cat .sdlc/work/250-person-steps-at-landing/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/250-person-steps-at-landing/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    ls .sdlc/work/250-person-steps-at-landing; git diff --stat $(git merge-base HEAD main) HEAD | tail -20
Exit: 0
Output:
    build
    intent.md
    plan.md
    reviews
    runs
    spec.md

### Call 3

Command:
    git log --oneline -5; git diff --stat main...HEAD | tail -25
Exit: 0
Output:
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17
    496f0eb Close 246-own-files-and-readable-escalations
    2cadb44 Ship stages only the change's own files, and an escalation always shows its reasons
    933d6b7 Close 248-autopilot-runs-its-own-code
    7886ff8 Autopilot runs the code it began with

### Call 4

Command:
    git status --short | head -30; ls .sdlc/work/250-person-steps-at-landing/checks.md 2>&1
Exit: 1
Output:
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/prompts/approve.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M tests/test_autopilot.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_prompts.py
    ?? .sdlc/work/250-person-steps-at-landing/
    ?? tests/prompts/approve-person.txt
    ls: .sdlc/work/250-person-steps-at-landing/checks.md: No such file or directory

### Call 5

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_land.py tests/test_prompts.py tests/test_autopilot.py -k "person or untestable or signal or prompt or documented" 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 63%]
    ..........................................                               [100%]
    114 passed in 36.77s

### Call 6

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_land.py tests/test_prompts.py tests/test_autopilot.py -k "person or untestable or signal or prompt or documented"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 63%]
    ..........................................                               [100%]
    114 passed in 41.19s

### Call 7

Command:
    git diff plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py plugins/factory/scripts/run_state.py
Exit: 0
Output:
         if any(c["checks"] for c in batch):
             # Again as stacked, by the loop itself while `checks.md` is the file this yes covers.
             parts.append("its acceptance checks run as shown, and again as stacked")
    +    if any(c.get("person") for c in batch):
    +        parts.append("its person's steps run or confirmed by you as shown")
         if with_cases:
             parts.append(
                 f"its skills' cases run as shown (at most ${factory.CASE_CAP_USD * with_cases})"
    diff --git a/plugins/factory/scripts/run_state.py b/plugins/factory/scripts/run_state.py
    index 90c002b..7e83e3c 100644
    --- a/plugins/factory/scripts/run_state.py
    +++ b/plugins/factory/scripts/run_state.py
    @@ -164,6 +164,7 @@ def loop_state(
         out.update(head_moved=moved, problems=problems, warnings=warnings, round=None, missing=[])
         out["mend"] = []
         out.update(exhausted=False, stuck=stuck, untestable=untestable)
    +    out["person"] = factory.person_steps(folder)
         out.update({k: run[k] for k in ("depth", "sensitive", "why", "reviewers")})
         out["limit"] = first - 1 + run["rounds"]
         out["first"] = first

