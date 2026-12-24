# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9a139299-575d-4d83-b75e-f62c16e9fc16
Task: build

### Call 1

Command:
    cd .sdlc/work/549-simple-harness-rule && ls -R . && cat intent.md spec.md plan.md; cat decisions.md notes.md 2>/dev/null; git status --short; git log --oneline -3
Exit: 0
Output:
    and no code. Nothing underneath would do it instead: the principles have to be written somewhere a
    session and a reviewer read, and pointing the rule and the class at one section keeps them said
    once.

    ## Approach

    Write the `## Principles` section and the bet in `.sdlc/PRODUCT.md`, in the words of the draft the
    retrospective was offered (the design notes hold it). Add a `## Design rule` section to AGENTS.md
    between `## Commands` and `## Architecture`, a few lines: apply the product doc's Principles, and a
    change that adds a prescription says why a fact, a tool or a built-in wouldn't do. Add `## Pass 3 —
    Cost and simplification` to `.sdlc/REVIEW.md` after Pass 2, with the one `- **lead**` bullet and a
    line or two on how it shows here (a skill step a script could print, a side file restating a
    docstring, a script doing what a built-in does that is no guard). Run `./check.sh`; if a test pins
    AGENTS.md's section list or the review doc's headings, follow it rather than loosening it.
    cat: spec.md: No such file or directory
    cat: plan.md: No such file or directory
    ?? ./
    8fddd359 File 2026-12-24-8
    a08be7bb Close 544-failed-scratch-move-stays-home
    be073e6e A failed call into a scratch directory leaves the session at home

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/549-simple-harness-rule && ls -a .sdlc .sdlc/reports; cat .sdlc/reports/notes.md; cat .sdlc/PRODUCT.md .sdlc/REVIEW.md; cat guide/review.md; grep -rn "proposed:" --include=*.md --include=*.py . | head -40
Exit: 0
Output:
    tests/test_pull_request.py:2628:    # Two changes built one after the other, the first landing two days after it was proposed: a
    docs/REFERENCE.md:2099:- **A file only your disk has** is never proposed: a changelog or version file nobody committed is
    docs/REFERENCE.md:2219:names it on its intent's `proposed:` line, `dropped` with the `change` when only a dropped one
    docs/REFERENCE.md:2222:`proposed:` doesn't name it never counts: it is named under the row's `same_title`, a question for
    docs/REFERENCE.md:2766:`proposed: [I1]` on the change's intent, but the line stays open until a retrospective strikes it:
    docs/PROCESS.md:263:    [*] --> proposed: close
    docs/PROCESS.md:264:    stale --> proposed: close
    docs/PROCESS.md:270:    closed --> proposed: by hand
    docs/PROCESS.md:289:    [*] --> proposed: release
    docs/PROCESS.md:290:    stale --> proposed: release
    docs/PROCESS.md:296:    closed --> proposed: by hand
    docs/RETRO-SCORECARD.md:94:  `proposed:` line. A retrospective from before the titles were recorded leaves its intents
    docs/FEATURES.md:73:- **`proposed:`**: the proposed intents a change opens, on its intent (`proposed: [I3]`), written by `/sdlc:intent I3` from a `- I3.` line of the direction doc, which the next retrospective's follow-through reads to scor
    .sdlc/work/549-simple-harness-rule/intent.md:52:- The next retrospective's follow-through scores I1 done by this change's `proposed:` line.
    scripts/closing.py:2726:    """Whether the change's branch holds another change than the one proposed: it was shipped
    scripts/closing.py:3350:            f"what merged isn't what close proposed: read `git diff {entry['pushed'][:10]} "
    scripts/sdlc.py:3487:    if proposed:
    scripts/sdlc.py:3499:    if unproposed:
    scripts/sdlc.py:3500:        print(f"  ⚠  {name} was pushed by hand and never proposed: with [git] land = \"pr\", "
    scripts/sdlc.py:3507:    if ends and unproposed:

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/549-simple-harness-rule && grep -rn "AGENTS.md\|PRODUCT.md\|REVIEW.md" tests/*.py plugins/factory/tests 2>/dev/null | head -60; grep -n "simple harness\|Simple harness\|I1\b" -ri .sdlc docs --include=*.md | cut -c1-600 | head -30; grep -n "^## " AGENTS.md docs/CONTRIBUTING.md; cat templates/plan.md
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 4

Command:
    sed -n 300,375p docs/CONTRIBUTING.md; echo ------; grep -n "I1\b\|O7\|G11\|M36" .sdlc/DIRECTION.md .sdlc/work/inbox.md | cut -c1-500; echo -----; grep -n "proposed" skills/intent/*.md | cut -c1-400; echo ----; sed -n 2205,2235p docs/REFERENCE.md; grep -n "proposed" templates/intent.md; sed -n 340,395p tests/test_feature_map.py; sed -n 295,372p tests/test_defaults.py; grep -rn "stays_a_map" -A22 tests | head -50
Exit: 0
Output:
    tests/test_feature_map.py-377-    its pointer leads, so the map never regrows into the rules themselves."""
    tests/test_feature_map.py-378-    lines = _text(ROOT / "AGENTS.md").splitlines()
    tests/test_feature_map.py-379-    start = lines.index("## Architecture")
    tests/test_feature_map.py-380-    section = lines[start : lines.index("## Invariants the tests enforce")]
    tests/test_feature_map.py-381-    blocks, block = [], []
    tests/test_feature_map.py-382-    for line in (*section, ""):
    tests/test_feature_map.py-383-        if line.strip():
    tests/test_feature_map.py-384-            block.append(line)
    tests/test_feature_map.py-385-        elif block:
    tests/test_feature_map.py-386-            blocks.append(block)
    tests/test_feature_map.py-387-            block = []
    tests/test_feature_map.py-388-    longest = max(blocks, key=len)
    tests/test_feature_map.py-389-    assert len(longest) <= MAP_BLOCK_LINES, (
    tests/test_feature_map.py-390-        f"{longest[0][:60]!r} runs to {len(longest)} lines, past {MAP_BLOCK_LINES}: move its detail"
    tests/test_feature_map.py-391-        " where its pointer leads"
    tests/test_feature_map.py-392-    )
    tests/test_feature_map.py-393-    assert len(section) <= MAP_LINES, f"Architecture runs to {len(section)} lines, past {MAP_LINES}"
    tests/test_feature_map.py-394-
    tests/test_feature_map.py-395-
    tests/test_feature_map.py-396-# 507 R10: a constant a doc names, in backticks: an upper-case name with an underscore, with an

### Call 5

Command:
    grep -n "proposed" scripts/run_records.py scripts/retro.py scripts/sdlc.py | grep -i "intent\|front\|\"proposed\"" | head -30; ls tests/test_product* 2>/dev/null; grep -n "def product_items" -A25 scripts/sdlc.py; ls -t .sdlc/retros | head; cat .sdlc/config.toml | head -80; grep -n "philosophy\|Principles" -ri docs README.md guide defaults/PRODUCT.md skills plugins/factory/README.md | cut -c1-200
Exit: 0
Output:
    [retro]
    # Reported bugs per release window for the product pass: issues labelled `bug`, not `sdlc`, split
    # by `area: setup`, `area: new` and `area: close` (O1) and `lost-work` (O2). Stops (O3) are
    # already in retro's own metrics.
    evidence = ["uv run --quiet --script .sdlc/evidence.py"]
    # Function-level hotspots for the architecture pass: each top-level function in the scripts
    # `function-heat.py`'s `FILES` lists, with the commits since the last retrospective that rewrote
    # some of it and its size, read from the base branch. Then comment health for the Quality pillar,
    # Cost its guardrail: each script's comment density and the files outside 0.10-0.40, docstring
    # coverage of long and hot functions, the share of comments that narrate their line, and
    # comments' share of the scripts' bytes.
    indicators = [
      "uv run --quiet --script .sdlc/function-heat.py",
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, scheduled as the gate runs it, its
    # JUnit report printed alone on stdout. The report goes to a temp file, so the tree stays clean for
    # `retro-commit`; pytest's own output goes to /dev/null, and `;` lets a red suite still print its
    docs/CONTRIBUTING.md:342:## Design philosophy

### Call 6

Command:
    sed -n 165,176p .sdlc/DIRECTION.md; grep -n "intent.md" plugins/factory/scripts/factory.py | grep -i "hash\|chang\|refus\|edit\|sha" | head; git log --format=%h -S'proposed: [I' -- .sdlc/work | head -3; git log -3 --format=%h -G'^proposed: \[I' -- '.sdlc/work/*/intent.md' | while read h; do git show $h | grep -B3 -A2 '^[+-]proposed: \[I'; done; sed -n 36,48p AGENTS.md; grep -n "2026-12-23-23" -A25 .sdlc/work/inbox.md | head -40
Exit: 0
Output:
    180-
    181-Left undone by 542-github-remote-through-ssh-alias, filed as a nit when it landed: The board builds its issue links from the remote's URL by its own pattern (`GITHUB_RE` in `scripts/board.py`, `_issue_base()`), so a repo reached through
    182-See .sdlc/work/542-github-remote-through-ssh-alias/notes.md in its commit.
    183-
    184-Theme: robustness
    185-Paths: scripts/board.py
    --
    214:After: 2026-12-23-23
    215-Theme: simplification
    216-Raised by the retrospective of 2026-12-24.
    217-
    218-## [2026-12-24-2] [idea] Cut orienting.md and the build skill to a goal and the facts the scripts print
    219-
    220-The supervisor's prose is the plugin's largest: the build skill's SKILL.md is 12,744 tokens and
    221-its seven side files 11,062 more, and `orienting.md` (12,509 bytes) is printed whole after every
    222-summary. The build skill was edited by 8 of the window's 59 changes and `orienting.md` by 7. Much
    223-of it says how to weigh and word what the scripts already print (status, sweep, verdicts, start's
    224-question). Cut `orienting.md` to the goal and the reads, and the build skill's steps to what the
    225-script doesn't already decide, keeping every WAIT and every guard. O7 measures these tokens per
    226-release; watch stops and escapes at the next retrospective.

### Call 7

Command:
    D=.sdlc/work/549-simple-harness-rule
    cat > $D/plan.md <<'E'
    ---
    id: 549
    slug: simple-harness-rule
    kind: plan
    created: 2026-12-24
    updated: 2026-12-24
    ---

    # 549 — Every change applies the simple-harness principles, written once in the product doc · plan

    > A Tier 1 change with a plan, since its Approach touches three docs. Written after reading them,
    > the guide they answer to and the tests that pin their shape.

    ## Files to change

    - `.sdlc/PRODUCT.md`: `## Principles` after `## Problem`, and one bet at the end of `## Bets`, in
      the words of the draft the retrospective was offered.
    - `AGENTS.md`: `## Design rule` between `## Commands` and `## Architecture`, pointing at the
      Principles. `## Architecture` is at 400 of its 400 lines, so nothing goes into it.
    - `.sdlc/REVIEW.md`: `## Pass 3 — Cost and simplification` after Pass 2, one class under it. The
      heading is the guide's, so `test_this_repos_answers_are_guide_keys` can place the block.
    - `.sdlc/work/549-simple-harness-rule/intent.md`: `proposed: [I1]`, which the Outcome names and the
      scaffold lacks. `scripts/retro.py` scores I1 done from that line alone.
    - `.sdlc/work/549-simple-harness-rule/checks.md` (new).

    No code changes, and nothing in `defaults/` or `guide/`, so `sdlc.py record` isn't needed.

    ## Work order

    1. `checks.md`, each check seen to fail.
    2. `PRODUCT.md`: the section the other two point at.
    3. `AGENTS.md`'s rule, then `REVIEW.md`'s class.
    4. The intent's `proposed:` line.

    ## Tests

    Only a revert could undo any of this, so each outcome is proved by a check in `checks.md`, not a
    new suite test. Four tests already in the suite hold the limits:
    `test_agents_md_architecture_stays_a_map`, `test_agents_md_fits_100_columns`,
    `test_this_repos_answers_are_guide_keys` and `test_this_repos_answers_restate_no_guide_block`.

    ## Rollback

    `git revert` covers all of it: prose only, nothing written outside the repo.
    E
    cat > $D/checks.md <<'E'
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The product doc holds the four principles and their bet

    Prose nothing executes: only taking the section, a principle or the bet out could fail it.

    ```sh
    set -e
    doc=.sdlc/PRODUCT.md
    test "$(grep '^## ' "$doc" | grep -A1 -x '## Problem' | tail -n 1)" = '## Principles'
    section=$(sed -n '/^## Principles$/,/^## Outcomes$/p' "$doc")
    test "$(printf '%s\n' "$section" | grep -c '^- \*\*')" -eq 4
    for lead in 'saddle' 'Facts and tools' 'own first' 'Delete before adding'; do
      printf '%s\n' "$section" | grep -q "^- \*\*.*$lead"
    done
    sed -n '/^## Bets$/,/^## Horizon$/p' "$doc" | grep -q '^- Removing a prescription'
    ```

    ## Every outcome line is unchanged

    The retrospective reads the `- O<n>.` items: only an edit to the Outcomes section could fail it.

    ```sh
    set -e
    outcomes() { sed -n '/^## Outcomes$/,/^## Bets$/p'; }
    before=$(git show "$SDLC_BASE":.sdlc/PRODUCT.md | outcomes)
    after=$(outcomes < .sdlc/PRODUCT.md)
    test -n "$before"
    test "$before" = "$after"
    ```

    ## AGENTS.md points at the principles from its own section

    Prose nothing executes: only removing the rule, or moving it into the map, could fail it.

    ```sh
    set -e
    test "$(grep '^## ' AGENTS.md | grep -B1 -x '## Architecture' | head -n 1)" = '## Design rule'
    rule=$(sed -n '/^## Design rule$/,/^## Architecture$/p' AGENTS.md | tr -s '[:space:]' ' ')
    printf '%s\n' "$rule" | grep -qF '.sdlc/PRODUCT.md'
    printf '%s\n' "$rule" | grep -qF 'Principles'
    ```

    ## The review's cost pass holds the class

    Prose nothing executes: only removing the class could fail it.

    ```sh
    set -e
    pass=$(sed -n '/^## Pass 3 — Cost and simplification$/,$p' .sdlc/REVIEW.md)
    test "$(printf '%s\n' "$pass" | grep -c '^- \*\*')" -eq 1
    printf '%s\n' "$pass" | tr -s '[:space:]' ' ' |
      grep -qF 'A prescription added where a fact, a tool or a built-in would do'
    ```

    ## The intent names the proposed intent it opens

    The next retrospective scores I1 done from this line alone: only removing it could fail it.

    ```sh
    grep -qx 'proposed: \[I1\]' .sdlc/work/549-simple-harness-rule/intent.md
    ```
    E
    grep -n '"accept"' scripts/sdlc.py | head; uv run --quiet --script scripts/sdlc.py accept 549; echo "exit $?"; git status --short
Exit: 0
Output:
          "name": "The intent names the proposed intent it opens",
          "command": "grep -qx 'proposed: \\[I1\\]' .sdlc/work/549-simple-harness-rule/intent.md",
          "exit": 1,
          "passed": false,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "timed_out": false,
      "base": "8fddd359b1f1d7b991dd9cb63238f221744c7a04",
      "problems": [],
      "warnings": []
    }
    exit 1
    ?? .sdlc/work/549-simple-harness-rule/

### Call 8

Command:
    python3 - <<'E'
    def sub(p, old, new):
        t = open(p, encoding="utf-8").read(); assert t.count(old) == 1, (p, old, t.count(old))
        open(p, "w", encoding="utf-8", newline="\n").write(t.replace(old, new))
    sub(".sdlc/PRODUCT.md", "\n## Outcomes\n", """
    ## Principles

    How the plugin is built, above any one outcome. A change that goes against one says why.

    - **The saddle, not the steering.** Keep what controls what the model may do: the person's yes at
      each stage that writes, the named pushes, the records ledger, risk read from the base branch.
      Remove what dictates how it thinks or organises its work.
    - **Facts and tools over instructions.** Where a model keeps missing a step, give it the facts or a
      tool that makes the step plain, not more prose telling it to take it.
    - **Claude Code's own first.** Where a built-in covers the job, use it: background sessions and
      `claude agents`, messages between sessions, worktrees, plan mode. Keep a script only where it is
      a guard: a refusal, a vouched record, a permission.
    - **Delete before adding.** Each new model is a prompt to remove scaffolding. A change that adds a
      prescription says why a fact, a tool or a built-in wouldn't do.

    ## Outcomes
    """)
    sub(".sdlc/PRODUCT.md", "\n## Horizon\n", """- Removing a prescription costs no rise in escapes, rework or stops. The retro's figures after each
      removal are what would break this; a removal that moves one the wrong way is put back.

    ## Horizon
    """)
    sub("AGENTS.md", "\n## Architecture\n", """
    ## Design rule

    Apply the *Principles* in `.sdlc/PRODUCT.md` to every change; they are said there alone. A change
    that adds a prescription (prose telling the model what to do, a fixed step, a script doing a
    built-in's job) says in its intent or spec why a fact, a tool or a built-in wouldn't do.

    ## Architecture
    """)
    p = ".sdlc/REVIEW.md"
    t = open(p, encoding="utf-8").read().rstrip("\n")
    open(p, "w", encoding="utf-8", newline="\n").write(t + """

    ## Pass 3 — Cost and simplification

    - **A prescription added where a fact, a tool or a built-in would do.** It goes against the
      *Principles* in `.sdlc/PRODUCT.md`, and shows here as a skill step telling the model to work out
      what a script could print, a side file restating a docstring, or a script doing what Claude Code
      already does and guarding nothing. Ask what would do instead, unless the change's intent or spec
      says why none would.
    """)
    sub(".sdlc/work/549-simple-harness-rule/intent.md", "\nidea: 2026", "\nproposed: [I1]\nidea: 2026")
    E
    git diff; tail -20 .sdlc/PRODUCT.md; cat > .sdlc/work/549-simple-harness-rule/notes.md <<'E'
    # Notes

    - [ ] `docs/CONTRIBUTING.md`'s *Design philosophy* covers `AGENTS.md`'s ground for a person, and
      doesn't point at the product doc's *Principles*. Left alone: the Approach names three docs.
    E
Exit: 0
Output:
      parts replaced by a built-in

    ## Bets

    - Prose skills behind narrow `allowed-tools` and one WAIT each hold up in repos the tests have
      never seen. The adoption test and issues from hosts are what would break this.
    - People will keep the tiers honest: most changes are Tier 1. A tier mix drifting to Tier 2 says
      the overhead is too high, or the tier rule is wrong.
    - The factory saves stops without costing trust: people approve its runs as readily as their own
      builds.
    - Removing a prescription costs no rise in escapes, rework or stops. The retro's figures after each
      removal are what would break this; a removal that moves one the wrong way is put back.

    ## Horizon

    **Autopilot levels 2 to 4: releases, retrospectives, direction.** Beyond building (level 1):
    level 2 plans and cuts releases and files new seeds from what the retrospective finds; level 3
    runs the retrospectives themselves; level 4 proposes direction from strategy, which only the
    person holds today. Context for how level 1's run record, budget and summary are built, so later
    levels can reuse them.

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py accept 549 | grep -E '"(name|exit|passed)"'
Exit: 0
Output:
          "name": "The product doc holds the four principles and their bet",
          "exit": 0,
          "passed": true,
          "name": "Every outcome line is unchanged",
          "exit": 0,
          "passed": true,
          "name": "AGENTS.md points at the principles from its own section",
          "exit": 0,
          "passed": true,
          "name": "The review's cost pass holds the class",
          "exit": 0,
          "passed": true,
          "name": "The intent names the proposed intent it opens",
          "exit": 0,
          "passed": true,
      "passed": true,

### Call 10

Command:
    uv run --quiet --script scripts/sdlc.py accept 549 | grep -E '"(name|passed)"'
Exit: 0
Output:
          "name": "The product doc holds the four principles and their bet",
          "passed": true,
          "name": "Every outcome line is unchanged",
          "passed": false,
          "name": "AGENTS.md points at the principles from its own section",
          "passed": true,
          "name": "The review's cost pass holds the class",
          "passed": true,
          "name": "The intent names the proposed intent it opens",
          "passed": true,
      "passed": false,

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py accept 549
Exit: 0
Output:
        },
        {
          "name": "The intent names the proposed intent it opens",
          "command": "grep -qx 'proposed: \\[I1\\]' .sdlc/work/549-simple-harness-rule/intent.md",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "8fddd359b1f1d7b991dd9cb63238f221744c7a04",
      "problems": [],
      "warnings": []
    }

### Call 12

Command:
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_defaults.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 47%]
    ........................................................................ [ 94%]
    ........                                                                 [100%]
    152 passed in 32.18s

### Call 13

Command:
    git grep -nE "Pass 3|three passes|two passes" -- docs README.md .sdlc/SDLC.md AGENTS.md; git status --short
Exit: 0
Output:
     M .sdlc/PRODUCT.md
     M .sdlc/REVIEW.md
     M AGENTS.md
    ?? .sdlc/work/549-simple-harness-rule/

### Call 14

Command:
    ! git grep -nE "Pass 3|three passes|two passes" -- docs README.md
Exit: 0
Output:
    (Bash completed with no output)

