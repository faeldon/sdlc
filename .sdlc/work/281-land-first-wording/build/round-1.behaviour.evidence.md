# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9d21dc37-e49c-4dfd-a24c-29d0d35b28ca
Task: review

### Call 1

Command:
    cd .sdlc/work/281-land-first-wording && ls . build; cat intent.md; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
    Waited: 890.5
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
     README.md                              |  5 +++--
     plugins/factory/README.md              | 20 +++++++++++---------
     plugins/factory/scripts/factory.py     | 10 +++++-----
     plugins/factory/skills/build/SKILL.md  |  2 +-
     plugins/factory/skills/decide/SKILL.md |  6 +++---
     plugins/factory/skills/land/SKILL.md   |  2 +-
     skills/status/SKILL.md                 |  2 +-
     tests/test_skills.py                   | 30 ++++++++++++++++++++++++++++++
     8 files changed, 55 insertions(+), 22 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/281-land-first-wording && git diff $(git merge-base HEAD main) -- . ':!tests' | grep '^[+-]' | head -150; uv run --group dev pytest tests/test_skills.py -q -k "land or ship or hand" 2>&1 | tail -5
Exit: 0
Output:
    +description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in the change's worktree, reviewers check i
    --- a/plugins/factory/skills/decide/SKILL.md
    +++ b/plugins/factory/skills/decide/SKILL.md
    -  this again once the run reports the change ready to ship. At `plan`, the change hasn't been
    +  this again once the run reports the change ready to land. At `plan`, the change hasn't been
    -- `ship`: every answer kept what was built. `/sdlc-factory:land`, or `/sdlc:ship NNN` from its
    -  worktree.
    +- `ship`: every answer kept what was built. `/sdlc-factory:land`, from the main checkout;
    +  `/sdlc:ship NNN` from its worktree only for a change land refuses.
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    -description: Land a batch of factory changes that are ready to ship as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes carried or dropped, its agents' nits f
    +description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes carried or dropped, its agents' nits f
    --- a/skills/status/SKILL.md
    +++ b/skills/status/SKILL.md
    -above. An escalated change it leaves out has had every question answered and is ready to ship.
    +above. An escalated change it leaves out has had every question answered and is ready to land.
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .......................................................................  [100%]
    71 passed, 437 deselected in 0.97s

### Call 3

Command:
    grep -rn "ready to ship\|ready for the person to ship" README.md plugins skills docs 2>/dev/null | head; git diff $(git merge-base HEAD main) -- tests | grep '^+' | head -40; uv run --group dev pytest tests/test_skills.py -q 2>&1 | tail -3
Exit: 0
Output:
    +        BY_ID["sdlc-factory:decide"],
    +        BY_ID["sdlc:status"],
    +        FACTORY / "README.md",
    +        ROOT / "README.md",
    +        FACTORY / "scripts" / "factory.py",
    +    ]
    +    for path in paths:
    +        text = " ".join(path.read_text(encoding="utf-8").split())
    +        found = SHIP_HAND_OFF_RE.findall(text)
    +        assert not found, f"{path.relative_to(ROOT)}: {found}"
    +    build = frontmatter.load(BY_ID["sdlc-factory:build"])["description"]
    +    readme = " ".join((ROOT / "README.md").read_text(encoding="utf-8").split())
    +    bullet = readme.split("**The factory** (`sdlc-factory`).")[1].split(" - **")[0]
    +    for name, text in (("build's description", build), ("README's factory bullet", bullet)):
    +        land = text.index("/sdlc-factory:land")
    +        assert "/sdlc:ship" in text[land:], name
    +        assert "/sdlc:ship" not in text[:land], name
    ........................................................................ [ 99%]
    ....                                                                     [100%]
    508 passed in 6.81s

## Run 2

Session: 72805f9c-9f01-434f-96bd-6ac20153c6b3
Task: mend

### Call 1

Command:
    cat .sdlc/work/281-land-first-wording/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/281-land-first-wording/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    git diff $(git merge-base HEAD main) -- . ':!tests'
Exit: 0
Output:
     ---
     name: land
    -description: Land a batch of factory changes that are ready to ship as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes carried or dropped, its agents' nits f
    +description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed, its acceptance checks and skills' cases run, its undone notes carried or dropped, its agents' nits f
     argument-hint: "[NNN… — the ready changes to land; every one when none is named]"
     allowed-tools:
       - Read
    diff --git a/skills/status/SKILL.md b/skills/status/SKILL.md
    index eb6b489..ab33ea5 100644
    --- a/skills/status/SKILL.md
    +++ b/skills/status/SKILL.md
    @@ -60,7 +60,7 @@ landing in flight.
     its line and under it a `needs you:` line saying what it waits for (`decide D2, confirm 3
     defaults`, `stopped: fix its cause and rerun`, `approve its spec`, `read the escalation`, `fix: …`),
     or `nothing`. It is the answer to "what needs me?": quote it, never re-derive it from the lines
    -above. An escalated change it leaves out has had every question answered and is ready to ship.
    +above. An escalated change it leaves out has had every question answered and is ready to land.

     **`■ Next up` is what comes after the open changes**, so you never need `.sdlc/work/inbox.md`, the nits
     register or the direction doc to answer "what's next". The script collects candidates from them

### Call 3

Command:
    uv run --group dev pytest tests/test_skills.py -q
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 70%]
    ........................................................................ [ 85%]
    ........................................................................ [ 99%]
    ....                                                                     [100%]
    508 passed in 4.10s

### Call 4

Command:
    grep -rn "ready to ship\|ready for the person to ship" README.md plugins skills docs
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    cat .sdlc/work/281-land-first-wording/intent.md
Exit: 0
Output:
      SKILL.md, the root README and `factory.py`'s `ready` help text name `/sdlc-factory:land` as the
      hand-off for a factory change, and `/sdlc:ship` only for what land refuses.
    - A test in `tests/test_skills.py` fails if any of them says a factory change is "ready to ship"
      with ship as its next step.
    - **Moves O6:** a factory change is always pointed at the landing that takes it.

    ## Approach

    - Reword each place; keep each skill's description over 80 characters and saying when not to use
      it.
    - One test that scans those files for the old hand-off wording.

    ## Constraints

    - The skills' frontmatter rules (`tests/test_skills.py`) hold.
    - `ready`'s command name and output are unchanged; only its help text.

    ## Open questions

    - None.

### Call 6

Command:
    git diff $(git merge-base HEAD main) -- tests
Exit: 0
Output:
    +    paths = [
    +        BY_ID["sdlc-factory:build"],
    +        BY_ID["sdlc-factory:land"],
    +        BY_ID["sdlc-factory:decide"],
    +        BY_ID["sdlc:status"],
    +        FACTORY / "README.md",
    +        ROOT / "README.md",
    +        FACTORY / "scripts" / "factory.py",
    +    ]
    +    for path in paths:
    +        text = " ".join(path.read_text(encoding="utf-8").split())
    +        found = SHIP_HAND_OFF_RE.findall(text)
    +        assert not found, f"{path.relative_to(ROOT)}: {found}"
    +    build = frontmatter.load(BY_ID["sdlc-factory:build"])["description"]
    +    readme = " ".join((ROOT / "README.md").read_text(encoding="utf-8").split())
    +    bullet = readme.split("**The factory** (`sdlc-factory`).")[1].split(" - **")[0]
    +    for name, text in (("build's description", build), ("README's factory bullet", bullet)):
    +        land = text.index("/sdlc-factory:land")
    +        assert "/sdlc:ship" in text[land:], name
    +        assert "/sdlc:ship" not in text[:land], name

