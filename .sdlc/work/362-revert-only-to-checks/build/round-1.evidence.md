# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2d78154f-edf2-4a85-b4d2-e5201bf258b8
Task: build

### Call 1

Command:
    ls .sdlc/work/362-revert-only-to-checks && cat .sdlc/work/362-revert-only-to-checks/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - Should `/sdlc:spec`'s own skill, which drafts a spec by hand, say it too?

    ## Approach

    Add one sentence to the spec-writer's *Requirements are the point* bullet: a requirement only a
    deliberate revert could break names a `checks.md` section as its check, never a new suite test
    (the process doc's *Acceptance*). Add a clause to `templates/spec.md`'s Requirements prompt saying
    the same. In `reviewer-test.md`'s *How each test could fail*, add that this holds even when the
    spec's requirement names the test. In `builder.md`'s `checks.md` paragraph, add that a spec naming
    a suite test for such a requirement gets the `checks.md` section instead, said in the report. Check
    `skills/spec/SKILL.md` for the same rule and add the line if it words requirements' checks. Run
    `sdlc.py record` from the change's checkout if `drift` reports the template.
    </content>
    </invoke>
    ?? .sdlc/work/362-revert-only-to-checks/
    d0acae26 File 2026-12-13-24, 2026-12-13-25
    f99ccc67 File 2026-12-13-21
    a7fdbba8 Retire 2026-12-13-14

### Call 2

Command:
    ls .sdlc/work/362-revert-only-to-checks/runs && cat templates/spec.md && grep -n "Requirements are the point" -A12 plugins/factory/agents/spec-writer.md && grep -n "checks.md\|revert" plugins/factory/agents/spec-writer.md plugins/factory/agents/reviewer-test.md plugins/factory/agents/builder.md skills/spec/SKILL.md templates/plan.md guide/process.md
Exit: 0
Output:
    50-  requirement, and its id goes on the Requirements section's `Nits taken in: <id>, <id>` line; an
    51-  id written anywhere else is never taken in, and the landing retires only the nits on that line.
    52-- **Resolve the open questions you can.** A question the code answers, answer from the code and
    plugins/factory/agents/spec-writer.md:44:  the factory runs with no person present: a test, a command, a `checks.md` section, or a file
    templates/plan.md:36:<How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    plugins/factory/agents/reviewer-test.md:63:- **How each test could fail.** A test in the suite that only reverting the change could fail (a
    plugins/factory/agents/reviewer-test.md:65:  `checks.md` instead of a test in the suite. **Never run a check yourself**, nor anything copied
    plugins/factory/agents/reviewer-test.md:129:`checks.md` and what you expect of it, and the test command you ran with its count.
    plugins/factory/agents/builder.md:44:- **Rollback**: what `git revert` wouldn't undo (data written, something published), and how.
    plugins/factory/agents/builder.md:94:A requirement only a deliberate revert could break (a file moved, a key renamed, a line added) is
    plugins/factory/agents/builder.md:96:`.sdlc/work/NNN-slug/checks.md`, one `sh` block that exits 0 while the outcome holds and leaves the
    plugins/factory/agents/builder.md:102:> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    plugins/factory/agents/builder.md:110:<Why only a revert could fail it, in a sentence.>
    plugins/factory/agents/builder.md:237:never stands in for a test the repo could run, and never goes in `checks.md`.
    skills/spec/SKILL.md:99:  names a check that runs with no person present (a test, a command, a `checks.md` section);
    guide/process.md:196:plan, then save it here. **Rollback** says what `git revert` doesn't undo, if anything: data
    guide/process.md:290:- **Acceptance:** only a deliberate revert breaks it: a file moved, a key renamed, a section
    guide/process.md:291:  added. Write it as a `## ` section of the change's `checks.md`, one `sh` block that exits 0
    guide/process.md:310:A requirement names a check that runs with no person present: a test, a command, a `checks.md`
    guide/process.md:337:question. One touching a path a revert doesn't undo (`[review] irreversible`) carries a `How to

### Call 3

Command:
    sed -n 270,320p guide/process.md && sed -n 55,75p plugins/factory/agents/reviewer-test.md && sed -n 90,125p plugins/factory/agents/builder.md && sed -n 90,110p skills/spec/SKILL.md && ls plugins/factory/agents/ && grep -rn "builder.md\|spec-writer.md\|reviewer-test.md\|templates/spec.md" tests/*.py plugins/factory/tests/*.py 2>/dev/null | head -30
Exit: 0
Output:
    Show it in the conversation.

    If the design changes which milestone, project or assignees fit, and `config`'s
    `docs.project.fields` turns that field on, list the values it can take and show the intent's new
    frontmatter line with the spec. Offer only what it printed, as `/sdlc:intent` does:
    approver.md
    arbiter.md
    autopilot-planner.md
    builder.md
    intent-writer.md
    resolver.md
    reviewer-behaviour.md
    reviewer-code.md
    reviewer-docs.md
    reviewer-security.md
    reviewer-test.md
    reviewer-ui.md
    reviewer-ux.md
    spec-writer.md
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 4

Command:
    grep -rln "spec-writer\|reviewer-test\|builder.md\|\"spec.md\"\|templates/spec" tests/ | head; grep -rn "Requirements are the point\|How each test could fail\|only a deliberate revert" --include=*.py --include=*.md . | grep -v "^./.sdlc/work\|^./.claude/worktrees" | head -20; uv run --quiet --script scripts/sdlc.py drift 2>&1 | tail -5
Exit: 0
Output:
    tests/test_metrics.py
    tests/test_preflight.py
    tests/test_folder_ignores.py
    tests/test_factory_agent.py
    guide/process.md:290:- **Acceptance:** only a deliberate revert breaks it: a file moved, a key renamed, a section
    plugins/factory/agents/builder.md:94:A requirement only a deliberate revert could break (a file moved, a key renamed, a line added) is
    plugins/factory/agents/builder.md:102:> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    plugins/factory/agents/spec-writer.md:40:- **Requirements are the point.** Number them (`R1.`, `R2.`), each independently checkable, each
    plugins/factory/agents/reviewer-test.md:63:- **How each test could fail.** A test in the suite that only reverting the change could fail (a
    .sdlc/work/inbox.md:498:would fail without it", and never say that a requirement only a deliberate revert could break (a
    .sdlc/work/362-revert-only-to-checks/intent.md:27:requirement only a deliberate revert could break (a file removed, a name retired, a sentence added
    .sdlc/work/362-revert-only-to-checks/intent.md:40:- The spec-writer's instructions say that a requirement only a deliberate revert could break names
    .sdlc/work/362-revert-only-to-checks/intent.md:78:Add one sentence to the spec-writer's *Requirements are the point* bullet: a requirement only a
    .sdlc/work/362-revert-only-to-checks/intent.md:81:the same. In `reviewer-test.md`'s *How each test could fail*, add that this holds even when the
    templates/checks.md:3:> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
            ]
          }
        }
      }
    }

### Call 5

Command:
    grep -n "templates\|spec" .sdlc/setup.json | head; grep -n "spec-writer\|reviewer-test\|builder.md\|spec.md" tests/test_prompts.py tests/test_factory_docs.py | head -30
Exit: 0
Output:
    78:  "templates": {
    89:    "spec.md": "sha256:700e676d1ec5ee22"
    tests/test_prompts.py:166:    return c.task(_state(next="spec"), "spec", "spec-writer", revise="R1")
    tests/test_prompts.py:404:    "spec": lambda c: c.task(_state(next="spec"), "spec", "spec-writer"),
    tests/test_prompts.py:405:    "spec-upgraded": lambda c: c.task(_state(next="spec", upgraded=UPGRADE), "spec", "spec-writer"),
    tests/test_prompts.py:407:    "spec-recheck": lambda c: c.task(_state(next="spec"), "spec", "spec-writer", recheck=True),
    tests/test_prompts.py:495:    # 216 R20: under autopilot alone, the spec-writer, builder and approver are asked for the
    tests/test_prompts.py:498:    "spec-autopilot": lambda c: _autopilot(c, "spec", _state(next="spec"), "spec-writer"),
    tests/test_prompts.py:547:    "Draft spec.md for this change",
    tests/test_prompts.py:637:    for artifact in ("spec.md", "plan.md"):
    tests/test_prompts.py:705:    told = case.task(_state(next="spec"), "spec", "spec-writer", revise="R1")
    tests/test_factory_docs.py:338:    edit of `spec.md`."""
    tests/test_factory_docs.py:340:    builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
    tests/test_factory_docs.py:344:        assert "[blocking]" in text and "never edits spec.md" in text.replace("`", "")

### Call 6

Command:
    head -12 templates/plan.md
Exit: 0
Output:
    ---
    id: NNN
    slug: SLUG
    kind: plan
    created: YYYY-MM-DD
    updated: YYYY-MM-DD
    ---

    # NNN — TITLE · plan

    > Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
    > this — the value is that Claude read the codebase first. Copy the approved plan

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py record && git diff --stat
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 1.14.1, 3 doc(s))
     .sdlc/setup.json                        | 2 +-
     plugins/factory/agents/builder.md       | 4 +++-
     plugins/factory/agents/reviewer-test.md | 3 ++-
     plugins/factory/agents/spec-writer.md   | 4 +++-
     skills/spec/SKILL.md                    | 5 +++--
     templates/spec.md                       | 3 ++-
     6 files changed, 14 insertions(+), 7 deletions(-)

### Call 8

Command:
    for p in 'plugins/factory/agents/spec-writer.md|names a `checks.md` section as its check, never a new test in the suite' 'templates/spec.md|names a `checks.md` section, never a suite test' 'skills/spec/SKILL.md|names a `checks.md` section, never a suite test' "plugins/factory/agents/reviewer-test.md|a CHANGE even when the spec's requirement names that test" 'plugins/factory/agents/builder.md|write the `checks.md` section instead, and say so in your report'; do f="${p%%|*}"; s="${p#*|}"; git show "HEAD:$f" | tr -s '[:space:]' ' ' | grep -qF "$s" && echo "HEAD passes (bad): $f" || echo "HEAD fails (good): $f"; done
Exit: 0
Output:
    HEAD fails (good): plugins/factory/agents/spec-writer.md
    HEAD fails (good): templates/spec.md
    HEAD fails (good): skills/spec/SKILL.md
    HEAD fails (good): plugins/factory/agents/reviewer-test.md
    HEAD fails (good): plugins/factory/agents/builder.md

### Call 9

Command:
    tr -s '[:space:]' ' ' < plugins/factory/agents/spec-writer.md | grep -qF 'names a `checks.md` section as its check, never a new test in the suite' && tr -s '[:space:]' ' ' < templates/spec.md | grep -qF 'names a `checks.md` section, never a suite test' && tr -s '[:space:]' ' ' < skills/spec/SKILL.md | grep -qF 'names a `checks.md` section, never a suite test' && tr -s '[:space:]' ' ' < plugins/factory/agents/reviewer-test.md | grep -qF "a CHANGE even when the spec's requirement names that test" && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'write the `checks.md` section instead, and say so in your report'
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_defaults.py tests/test_skills.py tests/test_factory_docs.py tests/test_prompts.py
Exit: 0
Output:
    Using CPython 3.12.10
    Creating virtual environment at: .venv
    Installed 12 packages in 31ms
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 27%]
    ........................................................................ [ 37%]
    ........................................................................ [ 46%]
    ........................................................................ [ 55%]
    ........................................................................ [ 64%]
    ........................................................................ [ 74%]
    ........................................................................ [ 83%]
    ........................................................................ [ 92%]
    ........................................................                 [100%]
    776 passed in 11.02s

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/362-revert-only-to-checks/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

