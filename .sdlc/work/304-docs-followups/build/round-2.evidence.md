# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e9df1876-6c27-41c2-8788-387bdeaaf204
Task: rework

### Call 1

Command:
    sed -n 19,23p plugins/factory/skills/land/SKILL.md; sed -n 10,15p plugins/factory/agents/approver.md; sed -n 50,54p plugins/factory/agents/arbiter.md
Exit: 0
Output:
    The last stage of a factory change, for a batch of them at once: what `/sdlc:ship` and
    `/sdlc:close` do for one change built by hand, done for each ready change in order, behind one
    approval. The factory's review rounds stand in for ship's review: the reviewers checked each
    change at its depth, the arbiter kept what was real, and the approver decided.

    You give the person at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for a
    change shipped by hand), one recommendation about one change. You write no file and decide
    nothing: you return your decision, `factory.py` writes it to `.sdlc/work/NNN-slug/decision.md`,
    and the landing shows it with its own review before a person approves the commit. Nothing reaches
    `main` on your word, and you never commit, push, merge or change a file.

    - it's in `repeats` and nothing new shows it: say which earlier answer settled it.

    When in doubt, read more before you decide; a dropped change that was real is worse than a kept one
    that wasn't, since the landing reviews the diff again either way.

### Call 2

Command:
    grep -n "approves itself\|risk signal" plugins/factory/README.md plugins/factory/skills/land/SKILL.md | cut -c1-260 | head
Exit: 0
Output:
    plugins/factory/README.md:74:  one approval that approves itself only when no change in it carries a risk signal, the
    plugins/factory/README.md:676:auto = true                                # a batch with no risk signal lands without asking
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills'
    plugins/factory/skills/land/SKILL.md:54:`config` gives `land` as the base branch holds it: `auto`, whether a batch with no risk signal
    plugins/factory/skills/land/SKILL.md:118:**With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without

### Call 3

Command:
    sed -n 72,78p plugins/factory/README.md; sed -n 54,58p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
      `/sdlc-factory:spec`'s for a spec alone), and the run leaves everything uncommitted.
      `/sdlc-factory:land` runs ship's and close's own code for one ready change or a batch, behind
      one approval that approves itself only when no change in it carries a risk signal, the
      factory's rounds standing in for ship's review. A change it refuses is shipped by hand:
      `/sdlc:ship` reviews it as it would any change, with its own gate and acceptance checks, its
      WAIT and its one commit, and `/sdlc:close` lands it.
      The one exception is autopilot (below): its one WAIT approves a bounded run in which intents
    `config` gives `land` as the base branch holds it: `auto`, whether a batch with no risk signal
    lands without asking, `batch`, the most changes one landing takes, and `land.moves`, the most times
    a train follows the base branch moving under it before it stops. `sdlc-path` is the `sdlc.py`
    the landing runs; a refusal there (no `sdlc` installed, or another version) is a stop: say it,
    and stop. `train` says whether a train is **under way** (`under_way`): one is, when an earlier run

### Call 4

Command:
    python3 -I -c '
    import re
    t = open(".sdlc/work/304-docs-followups/checks.md").read()
    for n, b in enumerate(re.findall(r"```sh\n(.*?)\n```", t, re.S)):
        open(f"/tmp/b304/check{n}.sh", "w").write(b + "\n")
    ' && echo extracted
Exit: 0
Output:
    extracted

### Call 5

Command:
    sh /tmp/b304/check0.sh && sh /tmp/b304/check1.sh && python3 -I /tmp/b304/long.py plugins/factory/agents/*.md && echo all-pass
Exit: 0
Output:
    all-pass

### Call 6

Command:
    cd /tmp/b304/base && ! sh /tmp/b304/check1.sh && echo fails-on-base
Exit: 0
Output:
    fails-on-base
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/304-docs-followups

### Call 7

Command:
    uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_factory_agent.py tests/test_prompts.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 28%]
    ........................................................................ [ 37%]
    ........................................................................ [ 47%]
    ........................................................................ [ 56%]
    ........................................................................ [ 66%]
    ........................................................................ [ 75%]
    ........................................................................ [ 85%]
    ........................................................................ [ 94%]
    ..........................................                               [100%]
    762 passed in 45.80s

