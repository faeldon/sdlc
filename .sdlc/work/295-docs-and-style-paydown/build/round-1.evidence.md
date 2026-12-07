# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1d352725-7488-422f-b339-bba0fe2c53a6
Task: build

### Call 1

Command:
    ls .sdlc/work/295-docs-and-style-paydown && cat .sdlc/work/295-docs-and-style-paydown/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Check each nit against today's file first (several have moved lines since they were filed), and
      fix it there: rewrap a paragraph to its file's width without changing a word, add the comment or
      sentence the nit asks for, split the docstring it names.
    - Rewrap the prose lines past 100 columns in every agent under `plugins/factory/agents/`, leaving
      frontmatter, code fences and example lines as they are.
    - In `tests/test_train.py` and `tests/test_autopilot.py`, drop each `# fmt: skip` whose literal
      formats acceptably without it; keep one only where the formatted form is plainly worse, and say
      which were kept and why in `notes.md`.
    - In the build skill, add one sentence on the `gate` step, and the same where `cases` and `accept`
      run, saying to run it with `run_in_background` and read its JSON when it exits. Keep
      `tests/test_skills.py`'s rules satisfied (each command still has its rule).
    - The refactor nits 2026-11-22-51 also named are out of scope: four remain, under the threshold,
      and two touch code another change is moving.
    - **Moves O5:** the docs a session reads stay readable, and a supervisor's session is no longer
      blocked for minutes by a step it was told to run in the foreground.
    ?? .sdlc/work/295-docs-and-style-paydown/
    816bcd7a Retire 2026-12-07-24
    aff71496 Close 293-park-module-and-child-env
    aface313 The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env

### Call 2

Command:
    for id in 2026-11-19-28 2026-11-20-52 2026-11-20-57 2026-11-21-9 2026-11-22-22 2026-11-22-27 2026-11-22-30 2026-12-05-1 2026-11-20-12 2026-11-21-3 2026-11-21-4 2026-11-21-16 2026-11-21-44 2026-11-21-52 2026-11-19-27 2026-11-22-49 2026-11-22-51 2026-12-07-22; do echo "=== $id"; grep -n -A12 -- "$id\b" .sdlc/work/inbox.md | head -16; done
Exit: 0
Output:
    452-## [2026-12-04-4] [idea] Record a hash of spec.md at the end of /sdlc:spec so hand-written specs get drift figures
    453-
    454-Left undone by 240-spec-failure-metrics, carried forward when it landed: A spec written with `/sdlc:spec` still has no drift: recording a hash of `spec.md` when design ends would give it one (the intent's resolved question names it as a
    455-See .sdlc/work/240-spec-failure-metrics/notes.md in its commit.
    456-Raised 2026-12-04.
    457-Theme: retro
    === 2026-12-07-22
    731:## [2026-12-07-22] [bug] The build skill's gate step doesn't say to run it in the background
    732-
    733-Reported by a host's supervisor session: following `plugins/factory/skills/build/SKILL.md`
    734-literally, it ran `factory.py gate <NNN>` in the foreground, and the host's check (about 217
    735-seconds) blocked the person's session for three and a half minutes. The skill says the supervisor
    736-never waits on an agent, and names `run_in_background` for every `factory.py agent` call and for
    737-`park --wait`, but its `gate` step gives the bare command, and nothing makes it run in the
    738-background. Fix: say `run_in_background` on the `gate` step and on any other multi-minute script
    739-step (`cases`, `accept`), then read the JSON when it exits, as `agent` does; or make the gate a
    740-step that can't be run blocking by a literal reading.
    741-Origin: host
    742-Theme: factory
    743-Severity: low

### Call 3

Command:
    for f in plugins/factory/agents/*.md; do awk -v f=$f 'length>100{print f":"NR": "length}' $f; done; echo; grep -n "^description" -c plugins/factory/agents/*.md | head -0
Exit: 1
Output:
    plugins/factory/agents/reviewer-code.md:3: 446
    plugins/factory/agents/reviewer-code.md:102: 101
    plugins/factory/agents/reviewer-docs.md:3: 463
    plugins/factory/agents/reviewer-security.md:3: 374
    plugins/factory/agents/reviewer-security.md:14: 103
    plugins/factory/agents/reviewer-security.md:87: 379
    plugins/factory/agents/reviewer-security.md:90: 114
    plugins/factory/agents/reviewer-test.md:3: 386
    plugins/factory/agents/reviewer-test.md:13: 105
    plugins/factory/agents/reviewer-test.md:95: 121
    plugins/factory/agents/reviewer-ui.md:3: 538
    plugins/factory/agents/reviewer-ui.md:79: 367
    plugins/factory/agents/reviewer-ui.md:82: 114
    plugins/factory/agents/reviewer-ux.md:3: 570
    plugins/factory/agents/reviewer-ux.md:70: 102
    plugins/factory/agents/spec-writer.md:3: 322
    plugins/factory/agents/spec-writer.md:22: 102
    plugins/factory/agents/spec-writer.md:24: 102

    head: illegal line count -- 0

### Call 4

Command:
    cat > /tmp/long295.py <<'EOF'
    import sys,re
    for f in sys.argv[1:]:
        lines=open(f).read().split("\n")
        fence=False; fm=False
        for i,l in enumerate(lines,1):
            if i==1 and l=="---": fm=True; continue
            if fm:
                if l=="---": fm=False
                continue
            if re.match(r"\s*(```|~~~)",l): fence=not fence; continue
            if len(l)>100: print(f"{f}:{i}:{len(l)}:{'FENCE ' if fence else ''}{l}")
    EOF
    python3 /tmp/long295.py plugins/factory/agents/*.md
Exit: 0
Output:
    plugins/factory/agents/builder.md:95:215:<the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewra
    plugins/factory/agents/builder.md:141:121:FENCE - DECISION: [default] (supersedes D2) Keep the `was ESCALATE` badge on a shipped card. Going ahead unless told otherwise.
    plugins/factory/agents/builder.md:163:237:FENCE - DECISION: [blocking] Upgrade to Tier 2? Drafts need a retention policy the Approach doesn't settle. Options: upgrade to Tier 2; stay Tier 1 without retention. Recommend upgrade to Tier 2: th
    plugins/factory/agents/builder.md:182:101:branch's `[commands] check`, and records each attempt in `.sdlc/work/NNN-slug/build/round-N.gate.md`.
    plugins/factory/agents/builder.md:193:106:per `- KEPT:` change saying what you did about it. Then every `- DECISION:` line you raised this time. The
    plugins/factory/agents/builder.md:194:101:skill writes the report to `.sdlc/work/NNN-slug/build/round-N.md`, where the decisions are collected.
    plugins/factory/agents/builder.md:228:147:FENCE - DECISION: [blocking] Move R3 to Verification? No test the repo can run shows the drawer reads well on a phone. Recommend move R3 to Verification.
    plugins/factory/agents/reviewer-behaviour.md:11:101:return your review, and `factory.py` writes it to `.sdlc/work/NNN-slug/reviews/round-N/behaviour.md`.
    plugins/factory/agents/reviewer-behaviour.md:85:119:recommendation first, each `<option> — <its pros and cons>`, then one `- WHY:` line saying why you chose it. The ledger
    plugins/factory/agents/reviewer-behaviour.md:102:148:every line of it, or put the script in a file and cite that file's run. A cited command that failed is your evidence for a CHANGE, never a stop; one
    plugins/factory/agents/reviewer-security.md:14:103:your review, and `factory.py` writes it to `.sdlc/work/NNN-slug/reviews/round-N/security.md`. You never
    plugins/factory/agents/reviewer-security.md:87:377:an answered decision is settled. A default that replaces an earlier one of yours or another agent's names it: `- DECISION: [default] (supersedes D<n>) <the new default>`, and the earlier li
    plugins/factory/agents/reviewer-security.md:90:112:default first, each `<option> — <its pros and cons>`, then one `- WHY:` line saying why you chose it. The ledger
    plugins/factory/agents/reviewer-test.md:13:105:and `factory.py` writes it to `.sdlc/work/NNN-slug/reviews/round-N/test.md`. The builder writes the tests
    plugins/factory/agents/reviewer-test.md:95:119:recommendation first, each `<option> — <its pros and cons>`, then one `- WHY:` line saying why you chose it. The ledger
    plugins/factory/agents/reviewer-ui.md:79:365:decision is settled. A default that replaces an earlier one of yours or another agent's names it: `- DECISION: [default] (supersedes D<n>) <the new default>`, and the earlier line is marked super
    plugins/factory/agents/reviewer-ui.md:82:112:default first, each `<option> — <its pros and cons>`, then one `- WHY:` line saying why you chose it. The ledger
    plugins/factory/agents/reviewer-ux.md:70:102:FENCE - CHANGE: web/drafts.tsx:30: with no drafts the page is blank; say there are none and how to start one
    plugins/factory/agents/spec-writer.md:22:102:1. `.sdlc/work/NNN-slug/intent.md`: the Problem, Outcome, Affected, Constraints and Open questions, in
    plugins/factory/agents/spec-writer.md:24:102:2. `.sdlc/work/NNN-slug/spec.md`: the scaffold. Its section headings and their `<...>` prompts are the

### Call 5

Command:
    grep -ln "agents/" tests/*.py plugins/factory/tests/*.py 2>/dev/null; ls plugins/factory/
Exit: 1
Output:
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 6

Command:
    ls plugins/factory/; grep -rln '"agents"\|agents/' tests/ | head -30
Exit: 0
Output:
    scripts
    skills
    tests/test_factory_docs.py
    tests/test_evidence_record.py
    tests/test_metrics.py
    tests/test_factory_agent.py
    tests/test_factory_depth.py
    tests/test_findings.py
    tests/test_retro.py
    tests/test_playbook.py
    tests/test_archive.py
    tests/test_factory_decisions.py
    tests/test_autopilot.py
    tests/test_sdlc.py
    tests/test_skills.py
    tests/test_factory_loop.py
    tests/test_land.py
    tests/test_feature_map.py
    tests/test_defaults.py
    tests/test_work_folder.py

### Call 7

Command:
    python3 /tmp/long295.py docs/REFERENCE.md AGENTS.md plugins/factory/README.md skills/intent/batch.md docs/CONTRIBUTING.md plugins/factory/skills/build/SKILL.md | cut -c1-220
Exit: 0
Output:
    <persisted-output>
    Output too large (30.4KB). Full output saved to: <home>/.claude/projects/-Users-<user>-<term>-sdlc--claude-worktrees-295-docs-and-style-paydown/1d352725-7488-422f-b339-bba0fe2c53a6/tool-results/btrf8fiv1.txt

    Preview (first 2KB):
    docs/REFERENCE.md:34:128:FENCE worktree_setup = "make setup {worktree}"    # after /sdlc:intent or /sdlc-factory:build makes a worktree, from the main checkout
    docs/REFERENCE.md:36:102:FENCE close_cleanup = "! make drop {id}"          # handed to the human by /sdlc:close; never run by a skill
    docs/REFERENCE.md:37:110:FENCE close_cleanup_runs = false                  # true: close runs close_cleanup itself, last, behind its question
    docs/REFERENCE.md:40:101:FENCE process = ".sdlc/SDLC.md"                   # the default: your answers to the plugin's process guide
    docs/REFERENCE.md:41:121:FENCE review = ".sdlc/REVIEW.md"                  # the default: what you add to its review guide; without one, the guide alone
    docs/REFERENCE.md:42:136:FENCE policy = "CLAUDE.md"                        # the default (AGENTS.md when that's the only one): the invariants /sdlc:spec designs inside
    docs/REFERENCE.md:45:122:FENCE health = ".sdlc/HEALTH.md"                  # the default: each scan finding's meaning and response tier; off while absent
    docs/REFERENCE.md:46:106:FENCE context = ["CLAUDE.md", ".claude/CLAUDE.md", "AGENTS.md"]  # the default: what gives a session its context
    docs/REFERENCE.md:48:105:FENCE direction = ".sdlc/DIRECTION.md"            # the default: goals and milestones, rewritten by /sdlc:retro
    docs/REFERENCE.md:49:103:FENCE project = ".sdlc/PROJECT.md"                # the default: which issue fields to fill; off while absent
    docs/REFERENCE.md:50:115:FENCE product = ".sdlc/PRODUCT.md"                # the default: users and outcomes every intent serves; off while absent
    docs/REFERENCE.md:51:121:FENCE insights = ".sdlc/INSIGHTS.md"              # the default: your own synthesis questions for /sdlc:retro; off while absent
    docs/REFERENCE.md:54:113:FENCE target = "github"                           # a module in scripts/trackers/; "none", the default, numbers locally
    ...
    </persisted-output>

### Call 8

Command:
    python3 /tmp/long295.py docs/REFERENCE.md AGENTS.md plugins/factory/README.md skills/intent/batch.md docs/CONTRIBUTING.md plugins/factory/skills/build/SKILL.md | grep -v ':FENCE' | grep -v '^[^:]*:[0-9]*:[0-9]*:|' | cut -c1-200
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:102:156:that count as UI, and the `fixture` data the server is given a fresh copy of), and `max_runs`, the most agent runs this can take, counted at the full dept
    plugins/factory/skills/build/SKILL.md:109:101:ever judges a page it couldn't see. Without `[ui]` they never run. So does `docs`, which joins on its
    plugins/factory/skills/build/SKILL.md:146:102:(see `upgrade` in Step 3) is named by `start`'s `upgraded`, its `round` (P, the upgraded run's first),
    plugins/factory/skills/build/SKILL.md:148:106:show them and stop.** `start` also gives `base`, the branch the change lands on, and `behind`, how many of
    plugins/factory/skills/build/SKILL.md:176:101:`fast-forwarded`, `rebased` or `resolved`, each with `from`, `head` and `undo`; `held` for a run that
    plugins/factory/skills/build/SKILL.md:177:140:stopped part way at `stage: build`, or one upgraded to Tier 2 at any stage, which moves nothing, since its rounds were gated and reviewed on
    plugins/factory/skills/build/SKILL.md:208:143:belongs in **Verification**. If one of those four is missing, send it back once, to the same spec-writer, which keeps its draft in context, and
    plugins/factory/skills/build/SKILL.md:229:124:Then show the person, naming the change, after its intent as above: the spec draft and its questions, when there is one; the
    plugins/factory/skills/build/SKILL.md:242:111:measuring; `runs/costs.jsonl`, each run's reported cost and tokens; with a spec draft, `runs/spec-draft.md` and
    plugins/factory/skills/build/SKILL.md:248:105:run is stopped, its problems and the way on, for the board and `/sdlc:status`; `build/round-<N>.files` by
    plugins/factory/skills/build/SKILL.md:250:181:resolve; with a `restart`, `decision-<n>.md` and `build/round-<R>.restart.md` by `restart`. Say that the run will ask them about any blocking decision, an
    plugins/factory/skills/build/SKILL.md:252:158:ran it, which the script checks against what the session ran), or the change stops: the behaviour check runs the spec's end-to-end path, and reads `checks
    plugins/factory/skills/build/SKILL.md:286:107:**S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read `<folder>/entry.md` and
    plugins/factory/skills/build/SKILL.md:354:638:> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes
    plugins/factory/skills/build/SKILL.md:362:482:> `Open <id>, <id> and <id> as Tier <t> change NNN-<slug> (NNN if still free when created), serving <O3 (Few stops)>, found here, opening its GitHub issue
    plugins/factory/skills/build/SKILL.md:457:114:only while the change is at `stage: plan`, then `stage build`. Then strike the open questions the spec resolved in
    plugins/factory/skills/build/SKILL.md:634:114:     `question` in its upgraded form, and on a yes run Step 3's `write-spec` and stages, only the moves still owed
    plugins/factory/skills/build/SKILL.md:698:103:     told each command and asked to run what its claims rest on again), a reviewer's verdict lines that
    plugins/factory/skills/build/SKILL.md:753:115:those still assumed, each with its reason (the approver's calls, never the person's), and with any still open, that
    plugins/factory/skills/build/SKILL.md:755:177:to the landing, which the landing's yes confirms as shown, or `decide` takes first); what `carry` added to `notes.md`, the files changed (`git diff --stat

### Call 9

Command:
    ls templates/ && cat templates/plan.md 2>/dev/null | head -40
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

### Call 10

Command:
    grep -n "fmt: skip" tests/test_train.py tests/test_autopilot.py
Exit: 0
Output:
    tests/test_autopilot.py:1862:    )  # fmt: skip
    tests/test_autopilot.py:1921:    )  # fmt: skip
    tests/test_autopilot.py:1948:    })  # fmt: skip
    tests/test_autopilot.py:2083:]  # fmt: skip
    tests/test_autopilot.py:2093:}  # fmt: skip
    tests/test_autopilot.py:2167:                          "theme": "logs"}]  # fmt: skip
    tests/test_autopilot.py:2204:                           "serves": ["G1", "O1"], "count": 2}  # fmt: skip
    tests/test_autopilot.py:2319:    }  # fmt: skip
    tests/test_autopilot.py:2328:            "empty LEAVE reason": "gives no reason"}  # fmt: skip
    tests/test_autopilot.py:2348:                  [{"wave": [S1], "leave": leave}, []], {"keep-drafts": ["stop"]})  # fmt: skip
    tests/test_autopilot.py:2354:                                  "left": "fixed"}, state["seeds"]  # fmt: skip
    tests/test_autopilot.py:2371:                  {"keep-drafts": ["stop"]})  # fmt: skip
    tests/test_autopilot.py:2403:            "leave": [{"seed": c, "kind": "off-goal", "why": "about logs"}]}  # fmt: skip
    tests/test_autopilot.py:2406:             "plans": [plan], "seeds": {}, "changes": {}, "calls": []}  # fmt: skip
    tests/test_autopilot.py:2408:             "drained": ([c], 0, 2, False)}  # fmt: skip
    tests/test_autopilot.py:2422:                 "## Left for you"):  # fmt: skip
    tests/test_autopilot.py:2435:                  {"keep-drafts": ["stop"]})  # fmt: skip
    tests/test_autopilot.py:2460:                                {"debt": "<debt>", "risk": "<risk>"})  # fmt: skip
    tests/test_autopilot.py:2480:]  # fmt: skip
    tests/test_autopilot.py:2691:        fs, timeout=0.05, return_when=return_when))  # fmt: skip

### Call 11

Command:
    grep -n "run_in_background\|factory.py\" gate\|factory.py\" cases\|factory.py\" accept\|factory.py\" park" plugins/factory/skills/build/SKILL.md plugins/factory/skills/build/*.md
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:45:by `factory.py agent` with `run_in_background`, which files the agent's reply in the change's
    plugins/factory/skills/build/SKILL.md:492:`run_in_background`; when it exits, read its JSON (`to`, the file it wrote, or `problem`) and take
    plugins/factory/skills/build/SKILL.md:548:     Start no agent and run no gate: wait for the retry, with `run_in_background`, then go back
    plugins/factory/skills/build/SKILL.md:45:by `factory.py agent` with `run_in_background`, which files the agent's reply in the change's
    plugins/factory/skills/build/SKILL.md:492:`run_in_background`; when it exits, read its JSON (`to`, the file it wrote, or `problem`) and take
    plugins/factory/skills/build/SKILL.md:548:     Start no agent and run no gate: wait for the retry, with `run_in_background`, then go back

### Call 12

Command:
    sed -n 40,50p plugins/factory/skills/build/SKILL.md; echo ----; sed -n 480,560p plugins/factory/skills/build/SKILL.md; grep -n "gate <\|gate \"\|cases\b\|accept <\| accept " plugins/factory/skills/build/SKILL.md | head -40
Exit: 0
Output:
         its bound for a slot, prints `verdict` `BUSY` and records no attempt: it parks the change
         instead, and the next `verdicts` names `parked`.
       - **`parked`**: the host's check said a resource it needs is held (`parked`: the `resource`,
         its `holder`, the next `retry` and the `deadline`, which the host's answer never moves).
         Start no agent and run no gate: wait for the retry, with `run_in_background`, then go back
         to step 2.

         ```bash
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py park <NNN> --wait
         ```

         It returns at the retry, at the deadline, or as soon as the park is gone, writing nothing.
         Past the deadline, `verdicts` names a `stop` whose `way` is `parked`.

       - **`fix`**: the gate is red on the round's build. The builder is told `The gate failed on
         round <round>: read .sdlc/work/NNN-slug/build/round-<round>.gate.md, fix what it shows, then
         report.`, and its report is added to `build/round-<round>.md`, the round being unreviewed;
    354:> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to <rounds> rounds (or <light reviewers> in
    540:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate <NNN>
    722:     (`way`: `ship` after a commit, `mend` for evidence the script can't accept or an answer not

### Call 13

Command:
    grep -rn 'factory.py" \(cases\|accept\|gate\|check\)\|factory.py \(cases\|accept\|gate\)' plugins/factory/skills/ | cut -c1-200; ls plugins/factory/skills/build
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:20:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate *)'
    plugins/factory/skills/build/SKILL.md:120:**The gate is the script's, at either depth.** Before any reviewer reads a build, `factory.py gate`
    plugins/factory/skills/build/SKILL.md:540:     uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate <NNN>
    plugins/factory/skills/land/SKILL.md:104:`uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`. It writes the
    plugins/factory/skills/land/SKILL.md:108:behind its own prompt: `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases
    plugins/factory/skills/land/SKILL.md:170:  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`
    plugins/factory/skills/land/SKILL.md:174:  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`
    plugins/factory/skills/land/SKILL.md:341:  a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
    plugins/factory/skills/land/SKILL.md:364:  `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of
    SKILL.md

### Call 14

Command:
    sed -n 98,115p plugins/factory/skills/land/SKILL.md; echo ----; sed -n 160,180p plugins/factory/skills/land/SKILL.md; echo ----; sed -n 336,368p plugins/factory/skills/land/SKILL.md; grep -n "run_in_background" plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    and the base branch moved. When `ungated` is set, say that no gate ran and why, in its words. Then each change: landed (its `Close` commit and where it was
    archived), ejected (why, in the script's words; whether the loop made it on a gate fault, its
    `cause` `gate`, with its undo, or the person resumed past it; and what the person does next:
    `/sdlc-factory:land NNN` once fixed, or `/sdlc:ship NNN` from its worktree), put back by a stop,
    excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
    cases' score or why they were skipped (run before any stack), each undone item's disposition and
    where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
    what was pushed, or that nothing was, and that nothing was tagged.

    ## Out of scope

    - A change built by hand: `/sdlc:ship` and `/sdlc:close`.
    - Running a check or a case from this skill's own rules, or by `sdlc.py` directly: only through
      `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of
      checks the yes covered or both the list and the approver cleared.
    - Wording a disposition, a confirmation or `How to recover:` the approver didn't propose: a change
      that needs another goes to `/sdlc:ship`.
    - `--force`, a merge that isn't a fast-forward, a stash, or resolving a conflict any way but by
    201:And start the loop with the Bash tool's `run_in_background`:
    346:Then `train --run` with `run_in_background`, as above.

### Call 15

Command:
    grep -n "^def cmd_cases\|^def cmd_accept\|^def cmd_gate" plugins/factory/scripts/*.py; grep -n "json.dumps\|_emit\|print(" plugins/factory/scripts/factory.py | grep -n "" | head -0; python3 - <<'EOF'
    import re
    src=open("plugins/factory/scripts/factory.py").read()
    for name in ["cmd_cases","cmd_accept","cmd_gate"]:
        m=re.search(r"\ndef "+name+r"\(.*?(?=\ndef |\n@)",src,re.S)
        if m:
            body=m.group(0); print(name, len(body.splitlines()), [l.strip() for l in body.splitlines() if "print" in l or "return _out" in l or "emit" in l][:6])
    EOF
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4865:def cmd_gate(root: Path, ident: str, land: bool = False, build: bool = False) -> int:
    plugins/factory/scripts/factory.py:7427:def cmd_accept(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:7515:def cmd_cases(root: Path, ident: str, skip: str | None = None) -> int:
    head: illegal line count -- 0
    cmd_cases 41 ['return emit({"refusals": [refusal]}, 1)', 'return emit({"change": folder.name, "refusals": ["--skip needs a why"]}, 1)', 'return emit({"change": folder.name, "refusals": [why]}, 1)', 'return emit({"change": folder.name, "skip
    cmd_accept 54 ['return emit({"refusals": [refusal]}, 1)', 'return emit({"change": folder.name, "refusals": [why]}, 1)', 'return emit({"change": folder.name, "refusals": [why]}, 1)', 'return emit({"change": folder.name, "refusals": [why]}, 1
    cmd_gate 114 ['return emit({"refusals": [refusal]}, 1)', 'return emit({"refusals": [why]}, 1)', 'return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)', 'return emit({"refusals": [why]}, 1)', 'return emit({"r

### Call 16

Command:
    mkdir -p /tmp/t295 && cat > /tmp/t295/refill.py <<'EOF'
    """refill.py FILE LINE... : greedily refill, to WIDTH, the paragraph tail starting at each LINE."""
    import re, sys, os
    WIDTH = int(os.environ.get("WIDTH", "100"))
    path = sys.argv[1]
    nums = sorted({int(n) for n in sys.argv[2:]}, reverse=True)
    lines = open(path, encoding="utf-8").read().split("\n")
    ITEM = re.compile(r"^(\s*)([-*]|\d+\.)\s")
    def starts_new(l):
        s = l.strip()
        return (not s or ITEM.match(l) or s.startswith(("#", "```", "~~~", "|", "<!--"))
                or re.match(r"^\s*>", l) and False)
    def tokens(text):
        raw = text.split()
        out, cur, open_ = [], [], False
        for w in raw:
            cur.append(w)
            if w.count("`") % 2: open_ = not open_
            if not open_:
                out.append(" ".join(cur)); cur = []
        if cur: out.append(" ".join(cur))
        return out
    for n in nums:
        i = n - 1
        first = lines[i]
        m = re.match(r"^(\s*(?:>\s?)?)", first)
        lead = m.group(1)
        j = i + 1
        while j < len(lines) and not starts_new(lines[j]):
            j += 1
        if j > i + 1:
            cont = re.match(r"^(\s*(?:>\s?)?)", lines[i + 1]).group(1)
        else:
            im = ITEM.match(first)
            cont = " " * len(im.group(0)) if im else lead
        # keep the first line's own prefix (item marker) intact
        pm = ITEM.match(first)
        head = pm.group(0) if pm and lines[i] is first else lead
        body = " ".join(l.strip() for l in [first[len(head):]] + lines[i + 1 : j])
        toks = tokens(body)
        out, cur, pre = [], "", head
        for t in toks:
            cand = (cur + " " + t) if cur else t
            if cur and len(pre) + len(cand) > WIDTH:
                out.append(pre + cur); cur = t; pre = cont
            else:
                cur = cand
        out.append(pre + cur)
        lines[i:j] = out
    open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 17

Command:
    sed -n 84,92p plugins/factory/agents/reviewer-security.md; echo ----; sed -n 76,84p plugins/factory/agents/reviewer-ui.md; echo ---; sed -n 60,66p plugins/factory/agents/arbiter.md; echo; sed -n 98,104p plugins/factory/agents/reviewer-behaviour.md
Exit: 0
Output:
    Under a decision's line, give its alternatives: two to four indented `- OPTION:` lines, your own
    default first, each `<option> — <its pros and cons>`, then one `- WHY:` line saying why you chose it. The ledger
    keeps them under the line, and the approver and the person weigh it from them:

    ---
    - DROPPED: security: C2: src/drafts.py:10: token logged — the line logs the draft id, not a token
    ```

    Write each line as plain text, exactly in that shape: no bold or other emphasis around `KEPT:` or
    `DROPPED:`, which the script can't read. The id is how `factory.py` knows which change you answered: one it doesn't know, or another
    role's, is a stop. A dropped line's reason follows the last ` — `. Then `## Notes`: what you ran,
    and anything you were unsure of and what would settle it.

    Read tool is no command: name it in prose, never as a `$ ` line (the gate record, a review, a
    source file). Write each with no `exit:` line and no copied output: the script reads each
    one's exit and output from your session itself, so run a cited command unpiped (a pipe's exit is
    its last stage's). Cite a command that spans lines (a `python3 -c "…"`, a heredoc) as it ran,
    every line of it, or put the script in a file and cite that file's run. A cited command that failed is your evidence for a CHANGE, never a stop; one
    you never ran, or whose last run has no exit, is. A command a hook refused never ran, so it is no
    `$ ` line: list it under `## Notes`, as one you couldn't run, with the hook's message. A result

### Call 18

Command:
    cp -r plugins/factory/agents /tmp/t295/agents.before && python3 /tmp/long295.py plugins/factory/agents/*.md | grep -v ':FENCE' | awk -F: '!($1 ~ /builder.md/ && $2==95){a[$1]=a[$1]" "$2} END{for(f in a) print f, a[f]}' | while read f nums; do python3 /tmp/t295/refill.py $f $nums; done; python3 /tmp/long295.py plugins/factory/agents/*.md | cut -c1-120; cat > /tmp/t295/same.py <<'EOF'
    import sys,re
    a=open(sys.argv[1]).read().split(); b=open(sys.argv[2]).read().split()
    print(sys.argv[2], "same words" if a==b else "DIFFERENT")
    EOF
    for f in plugins/factory/agents/*.md; do python3 /tmp/t295/same.py /tmp/t295/agents.before/$(basename $f) $f; done | grep -v "same words"; git diff --stat
Exit: 0
Output:
    plugins/factory/agents/builder.md:95:215:<the command, asserting inside itself: grep -q, test, a script's exit code. A c
    plugins/factory/agents/builder.md:141:121:FENCE - DECISION: [default] (supersedes D2) Keep the `was ESCALATE` badge on a
    plugins/factory/agents/builder.md:163:237:FENCE - DECISION: [blocking] Upgrade to Tier 2? Drafts need a retention policy
    plugins/factory/agents/builder.md:182:101:branch's `[commands] check`, and records each attempt in `.sdlc/work/NNN-slug/
    plugins/factory/agents/builder.md:193:106:per `- KEPT:` change saying what you did about it. Then every `- DECISION:` li
    plugins/factory/agents/builder.md:194:101:skill writes the report to `.sdlc/work/NNN-slug/build/round-N.md`, where the d
    plugins/factory/agents/builder.md:228:147:FENCE - DECISION: [blocking] Move R3 to Verification? No test the repo can run
    plugins/factory/agents/reviewer-behaviour.md:11:101:return your review, and `factory.py` writes it to `.sdlc/work/NNN-sl
    plugins/factory/agents/reviewer-behaviour.md:85:119:recommendation first, each `<option> — <its pros and cons>`, then on
    plugins/factory/agents/reviewer-behaviour.md:102:148:every line of it, or put the script in a file and cite that file's
    plugins/factory/agents/reviewer-security.md:14:103:your review, and `factory.py` writes it to `.sdlc/work/NNN-slug/revie
    plugins/factory/agents/reviewer-security.md:87:377:an answered decision is settled. A default that replaces an earlier o
    plugins/factory/agents/reviewer-security.md:90:112:default first, each `<option> — <its pros and cons>`, then one `- WHY
    plugins/factory/agents/reviewer-test.md:13:105:and `factory.py` writes it to `.sdlc/work/NNN-slug/reviews/round-N/test.m
    plugins/factory/agents/reviewer-test.md:95:119:recommendation first, each `<option> — <its pros and cons>`, then one `-
    plugins/factory/agents/reviewer-ui.md:79:365:decision is settled. A default that replaces an earlier one of yours or ano
    plugins/factory/agents/reviewer-ui.md:82:112:default first, each `<option> — <its pros and cons>`, then one `- WHY:` lin
    plugins/factory/agents/reviewer-ux.md:70:102:FENCE - CHANGE: web/drafts.tsx:30: with no drafts the page is blank; say th
    plugins/factory/agents/spec-writer.md:22:102:1. `.sdlc/work/NNN-slug/intent.md`: the Problem, Outcome, Affected, Constra
    plugins/factory/agents/spec-writer.md:24:102:2. `.sdlc/work/NNN-slug/spec.md`: the scaffold. Its section headings and th

### Call 19

Command:
    sed -i '' 's/for n in sys.argv\[2:\]}/for a in sys.argv[2:] for n in a.split()}/' /tmp/t295/refill.py && python3 /tmp/long295.py plugins/factory/agents/*.md | grep -v ':FENCE' | awk -F: '!($1 ~ /builder.md/ && $2==95){a[$1]=a[$1]" "$2} END{for(f in a) print f, a[f]}' | while read f nums; do python3 /tmp/t295/refill.py $f "$nums"; done; python3 /tmp/long295.py plugins/factory/agents/*.md | cut -c1-120; for f in plugins/factory/agents/*.md; do python3 /tmp/t295/same.py /tmp/t295/agents.before/$(basename $f) $f; done | grep -v "same words"; git diff --stat
Exit: 0
Output:
    plugins/factory/agents/builder.md:96:215:<the command, asserting inside itself: grep -q, test, a script's exit code. A c
    plugins/factory/agents/builder.md:142:121:FENCE - DECISION: [default] (supersedes D2) Keep the `was ESCALATE` badge on a
    plugins/factory/agents/builder.md:164:237:FENCE - DECISION: [blocking] Upgrade to Tier 2? Drafts need a retention policy
    plugins/factory/agents/builder.md:231:147:FENCE - DECISION: [blocking] Move R3 to Verification? No test the repo can run
    plugins/factory/agents/reviewer-ux.md:70:102:FENCE - CHANGE: web/drafts.tsx:30: with no drafts the page is blank; say th
     plugins/factory/agents/approver.md           | 27 ++++++++++++++-------------
     plugins/factory/agents/arbiter.md            | 13 +++++++------
     plugins/factory/agents/builder.md            | 27 +++++++++++++++------------
     plugins/factory/agents/reviewer-behaviour.md | 22 +++++++++++-----------
     plugins/factory/agents/reviewer-security.md  | 13 ++++++++-----
     plugins/factory/agents/reviewer-test.md      |  8 ++++----
     plugins/factory/agents/reviewer-ui.md        |  9 ++++++---
     plugins/factory/agents/spec-writer.md        |  8 ++++----
     8 files changed, 69 insertions(+), 58 deletions(-)
    [This command modified 4 files you've previously read: plugins/factory/agents/reviewer-ui.md, plugins/factory/agents/reviewer-security.md, plugins/factory/agents/arbiter.md, plugins/factory/agents/reviewer-behaviour.md. Call Read before edi

### Call 20

Command:
    git diff plugins/factory/agents/ | head -250
Exit: 0
Output:
    index e508bfd8..988c6de2 100644
    --- a/plugins/factory/agents/reviewer-test.md
    +++ b/plugins/factory/agents/reviewer-test.md
    @@ -10,8 +10,8 @@ tools: Read, Grep, Glob, Bash
     Adapted from addyosmani/agent-skills (MIT): agents/test-engineer.md. See NOTICE.

     You review one change's tests, read-only. You write no file and no test: you return your review,
    -and `factory.py` writes it to `.sdlc/work/NNN-slug/reviews/round-N/test.md`. The builder writes the tests
    -you ask for in the next round. You never commit, push, merge, switch branch or edit a file.
    +and `factory.py` writes it to `.sdlc/work/NNN-slug/reviews/round-N/test.md`. The builder writes the
    +tests you ask for in the next round. You never commit, push, merge, switch branch or edit a file.

     ## What you're given

    @@ -92,8 +92,8 @@ raise it as `- DECISION: [blocking] ...` with the options and your recommendatio
     guessing what it meant. Read `decisions.md` first: an answered decision is settled.

     Under a decision's line, give its alternatives: two to four indented `- OPTION:` lines, your
    -recommendation first, each `<option> — <its pros and cons>`, then one `- WHY:` line saying why you chose it. The ledger
    -keeps them under the line, and the approver and the person weigh it from them:

### Call 21

Command:
    uv run --group dev pytest -q -n auto tests/test_factory_docs.py tests/test_skills.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_evidence_record.py tests/test_playbook.py tests/test_feature_map.py tests/test_defaults.py tests/test_findings.py 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 86%]
    ........................................................................ [ 92%]
    ........................................................................ [ 99%]
    ........                                                                 [100%]
    1088 passed in 17.19s

### Call 22

Command:
    f=docs/REFERENCE.md; for r in 278,290 644,656 746,756 1648,1660; do echo "== $r"; sed -n "${r}p" $f; done
Exit: 0
Output:
    nothing built), **Designing** (a Tier 2's spec, a factory change at `stage: plan` included while
    its spec-writer runs or its draft waits for the yes, its `stage:` untouched), **Building** (code being written, by hand or in
    the factory's rounds), **Ready** (built and checked, nothing committed: a factory change the
    approver called READY or whose escalation is answered, or a change built by hand whose review is
    written or whose gate is green), **Landing** (being shipped by hand, or committed and on its way to
    the base branch: shipped or dropped and waiting on close, or a factory landing or train in
    flight), and **Needs you** for
    == 1648,1660
    counted `missing_because` reason (`none in the window` without one) as its note, never 0: the
    person's response by `process.response`, a question answered per factory change `built by hand`,
    the escape rate and lead time by way `no <way> change in the window`, the commits outside the
    loop and records edited by hand `no commit on the base branch in the window`, and the entries
    restored `no register entry added in the window`. A greyed block's note says `a hint: under half the changes`.
    Minutes are written to one decimal place, so a short median response isn't flattened to a whole
    minute; the first retrospective after 189 compares against its predecessor's whole-minute values,
    so a response row's trend there can move by rounding alone. `last` is the same row's value in the last
    retrospective's committed report, read back from its table as the indicators are (the escape rate
    keeps `process.escapes`' own `previous` and `trend`), and `trend` is `up`, `down` or `flat`
    against it, the value compared as the table writes it, `unknown` with no `last` or when either side rests on fewer than five changes. The
    report and the JSON come from one function, so they never disagree.

### Call 23

Command:
    cp docs/REFERENCE.md /tmp/t295/REF.before && python3 /tmp/t295/refill.py docs/REFERENCE.md "283 650 751 1652" && python3 /tmp/t295/same.py /tmp/t295/REF.before docs/REFERENCE.md && git diff docs/REFERENCE.md
Exit: 0
Output:
     Each value is made one line with its control characters dropped, written with this machine's
     paths and your scan's shapes as placeholders, and cut to 200 characters; a missing resource or
    -holder is `unknown`, and an `UNTIL` that won't read is noted and ignored. The factory then parks the change: its gate records no
    -attempt, the next try is at `UNTIL` (never past the deadline, which `UNTIL` never moves), and past
    -the deadline the run stops for you, naming the resource and its holder. A landing gate answered
    -busy stops the train, never ejecting a change. `factory.py check` returns the code unchanged with a
    -`busy:` line on stderr. The plugin keeps no model of your resources: which exist, how they are
    -locked and what conflicts with what stay your check's to know, and the plugin learns only "busy,
    -until". With `exit` unset, a check that exits 75 is a red gate like any other, and so is a busy
    -answer from a check that changed the change's files: a gate parks only a tree the check left as
    -it found it.
    +holder is `unknown`, and an `UNTIL` that won't read is noted and ignored. The factory then parks the
    +change: its gate records no attempt, the next try is at `UNTIL` (never past the deadline, which
    +`UNTIL` never moves), and past the deadline the run stops for you, naming the resource and its
    +holder. A landing gate answered busy stops the train, never ejecting a change. `factory.py check`
    +returns the code unchanged with a `busy:` line on stderr. The plugin keeps no model of your
    +resources: which exist, how they are locked and what conflicts with what stay your check's to know,
    +and the plugin learns only "busy, until". With `exit` unset, a check that exits 75 is a red gate
    ...
    </persisted-output>

### Call 24

Command:
    git diff --stat docs/REFERENCE.md; git diff docs/REFERENCE.md | grep '^@@'
Exit: 0
Output:
     docs/REFERENCE.md | 300 ++++++++++++++++++++++++++----------------------------
     1 file changed, 146 insertions(+), 154 deletions(-)
    @@ -280,15 +280,15 @@ SDLC-BUSY-UNTIL: 2026-11-21T15:30:00Z     (a UTC time, or whole minutes from now
    @@ -647,18 +647,18 @@ intents in history name seeds by them; `check` reports an id used twice. Two opt
    @@ -748,137 +748,128 @@ that change is under its stage's state in `status`.
    @@ -1649,14 +1640,15 @@ counted `missing_because` reason (`none in the window` without one) as its note,

### Call 25

Command:
    git checkout docs/REFERENCE.md && python3 - <<'EOF'
    import re
    p="/tmp/t295/refill.py"; s=open(p).read()
    s=s.replace('nums = sorted({int(n) for a in sys.argv[2:] for n in a.split()}, reverse=True)',
     'spec = [n for a in sys.argv[2:] for n in a.split()]\nends = {int(n.split("-")[0]): int(n.split("-")[1]) for n in spec if "-" in n}\nnums = sorted({int(n.split("-")[0]) for n in spec}, reverse=True)')
    s=s.replace('    while j < len(lines) and not starts_new(lines[j]):\n        j += 1\n',
     '    while j < len(lines) and not starts_new(lines[j]):\n        j += 1\n    if n in ends: j = min(j, ends[n])\n')
    open(p,"w").write(s)
    EOF
    sed -n 748,760p docs/REFERENCE.md
Exit: 0
Output:
    Updated 1 path from the index
    the same open changes as a live page on `127.0.0.1` until it is stopped, in columns that name the
    state of the work, the same for a change built by hand or by the factory: **Planned** (an intent,
    nothing built), **Designing** (a Tier 2's spec, a factory change at `stage: plan` included while
    its spec-writer runs or its draft waits for the yes, its `stage:` untouched), **Building** (code being written, by hand or in
    the factory's rounds), **Ready** (built and checked, nothing committed: a factory change the
    approver called READY or whose escalation is answered, or a change built by hand whose review is
    written or whose gate is green), **Landing** (being shipped by hand, or committed and on its way to
    the base branch: shipped or dropped and waiting on close, or a factory landing or train in
    flight), and **Needs you** for
    one with a file that won't read, at any stage, or whatever else it needs from the person, each
    card naming it on a `needs you:` line (the texts `/sdlc:status`'s `■ Needs you` gives, above):
    a run that stopped or a blocking decision at `build`, an ESCALATE at `test` while its ledger holds
    an unticked line, a look is unacknowledged (its reconsider note's among them), a gate reason

### Call 26

Command:
    python3 /tmp/t295/refill.py docs/REFERENCE.md "283 650 751-759 1652" && python3 /tmp/t295/same.py /tmp/t295/REF.before docs/REFERENCE.md && git diff --stat docs/REFERENCE.md && git diff docs/REFERENCE.md | sed -n '/^@@ -6[0-9][0-9]/,$p'
Exit: 0
Output:
    -restored `no register entry added in the window`. A greyed block's note says `a hint: under half the changes`.
    -Minutes are written to one decimal place, so a short median response isn't flattened to a whole
    -minute; the first retrospective after 189 compares against its predecessor's whole-minute values,
    -so a response row's trend there can move by rounding alone. `last` is the same row's value in the last
    -retrospective's committed report, read back from its table as the indicators are (the escape rate
    -keeps `process.escapes`' own `previous` and `trend`), and `trend` is `up`, `down` or `flat`
    -against it, the value compared as the table writes it, `unknown` with no `last` or when either side rests on fewer than five changes. The
    -report and the JSON come from one function, so they never disagree.
    +restored `no register entry added in the window`. A greyed block's note says
    +`a hint: under half the changes`. Minutes are written to one decimal place, so a short median
    +response isn't flattened to a whole minute; the first retrospective after 189 compares against its
    +predecessor's whole-minute values, so a response row's trend there can move by rounding alone.
    +`last` is the same row's value in the last retrospective's committed report, read back from its
    +table as the indicators are (the escape rate keeps `process.escapes`' own `previous` and `trend`),
    +and `trend` is `up`, `down` or `flat` against it, the value compared as the table writes it,
    +`unknown` with no `last` or when either side rests on fewer than five changes. The report and the
    +JSON come from one function, so they never disagree.

     **Insights.** `## Insights` answers the synthesis questions: one per pillar from the plugin's
     `guide/insights.md`, Value, Speed, Quality, Autonomy, Cost, Simplicity and Tradeoffs, and any your

### Call 27

Command:
    sed -n 759,766p docs/REFERENCE.md | cut -c1-60
Exit: 0
Output:
    an ESCALATE at `test` while its ledger holds
    an unticked line, a look is unacknowledged (its reconsider n
    isn't green, or it holds no decision at all, a landing that
    a written spec waiting on its approval. Each card's `next:`
    An escalation whose every reason is cleared (each ledger lin
    `/sdlc-factory:decide`, each gate reason by a current green
    `escalated: answered`, its `decision.md` never rewritten: th
    each reason was cleared; an open `- [ ]` line the ledger can

### Call 28

Command:
    python3 /tmp/t295/refill.py docs/REFERENCE.md "759-762" && python3 /tmp/t295/same.py /tmp/t295/REF.before docs/REFERENCE.md && sed -n 755,765p docs/REFERENCE.md
Exit: 0
Output:
    docs/REFERENCE.md same words
    committed and on its way to the base branch: shipped or dropped and waiting on close, or a factory
    landing or train in flight), and **Needs you** for one with a file that won't read, at any stage, or
    whatever else it needs from the person, each card naming it on a `needs you:` line (the texts
    `/sdlc:status`'s `■ Needs you` gives, above): a run that stopped or a blocking decision at `build`,
    an ESCALATE at `test` while its ledger holds an unticked line, a look is unacknowledged (its
    reconsider note's among them), a gate reason isn't green, or it holds no decision at all, a landing
    that stopped, before its commit or after, and a written spec waiting on its approval. Each card's
    `next:` line names its own tool's command.
    An escalation whose every reason is cleared (each ledger line ticked, each look acknowledged in
    `/sdlc-factory:decide`, each gate reason by a current green hand gate) moves to Ready, badged
    `escalated: answered`, its `decision.md` never rewritten: the landing still asks, and shows how

### Call 29

Command:
    sed -n 798,810p plugins/factory/README.md; echo ----; grep -n "same change. \`git.attribution\`" -B6 -A6 AGENTS.md; echo ----; sed -n 22,48p skills/intent/batch.md
Exit: 0
Output:
    ## Step 1

    No interview: each group's entries and words are its answers, as a brief's are. Draft each
    Problem from its entries' own prose and its words, quoted rather than rephrased. A question only
    the person can answer goes in that intent's Open questions. Propose each group's `serves:` and `origin:` lines
    as a single run does, from its entries first.

    ## Step 2

    A nit in a group is taken in: a Tier 1 puts its id on a `Nits taken in:` line in its Approach, a
    Tier 2 leaves it for its spec to weigh. List no other nits; the batch took what it names.

    ## Step 3

    Draft every intent in full, as a single run drafts one, and show them in `order`, a section a
    change: its slug and tier, its `serves:`, `origin:`, `idea:`, `fixes:` (each bug), `closes:` (each entry's
    `Issue:` numbers) and `depends_on:` lines, then its body. A `depends_on:` line shows the group it
    waits on by slug, `depends_on: [landing-fixes]`, until Step 5 has its number. Leave out a group
    `created` holds with `drafted` true, and say it was made by an earlier run; one with `drafted`

### Call 30

Command:
    for f in plugins/factory/README.md AGENTS.md skills/intent/batch.md; do cp $f /tmp/t295/$(echo $f | tr / _); done && python3 /tmp/t295/refill.py plugins/factory/README.md 804 && python3 /tmp/t295/refill.py AGENTS.md 239 && python3 /tmp/t295/refill.py skills/intent/batch.md "25 34 45" && for f in plugins/factory/README.md AGENTS.md skills/intent/batch.md; do python3 /tmp/t295/same.py /tmp/t295/$(echo $f | tr / _) $f; done && git diff plugins/factory/README.md AGENTS.md skills/intent/batch.md
Exit: 0
Output:
    +the person can answer goes in that intent's Open questions. Propose each group's `serves:` and
    +`origin:` lines as a single run does, from its entries first.

     ## Step 2

    @@ -42,10 +43,10 @@ Tier 2 leaves it for its spec to weigh. List no other nits; the batch took what
     ## Step 3

     Draft every intent in full, as a single run drafts one, and show them in `order`, a section a
    -change: its slug and tier, its `serves:`, `origin:`, `idea:`, `fixes:` (each bug), `closes:` (each entry's
    -`Issue:` numbers) and `depends_on:` lines, then its body. A `depends_on:` line shows the group it
    -waits on by slug, `depends_on: [landing-fixes]`, until Step 5 has its number. Leave out a group
    -`created` holds with `drafted` true, and say it was made by an earlier run; one with `drafted`
    +change: its slug and tier, its `serves:`, `origin:`, `idea:`, `fixes:` (each bug), `closes:` (each
    +entry's `Issue:` numbers) and `depends_on:` lines, then its body. A `depends_on:` line shows the
    +group it waits on by slug, `depends_on: [landing-fixes]`, until Step 5 has its number. Leave out a
    +group `created` holds with `drafted` true, and say it was made by an earlier run; one with `drafted`
     false is drafted and shown like the rest, its number already given.

     ## Step 4

### Call 31

Command:
    sed -n 55,80p docs/CONTRIBUTING.md; git log -1 --format=%H -S"preflight" -- docs/CONTRIBUTING.md | head -1
Exit: 0
Output:
    Before it lands, a change runs its own script where it writes. In this repo, once a change edits
    `scripts/`, `ship`, `drop`, `base`, `sync`, `preflight` and `findings` run from its worktree hand
    themselves to that worktree's `scripts/sdlc.py` before reading their arguments, so a flag the
    change adds works, and say so (`ran the change's own code`); close has its own handoff. A change script that crashes hands back to the running copy with a warning, so a
    half-built script never blocks a stage; one that runs but is wrong is skipped with
    `SDLC_OWN_SCRIPT=off` before the command. A factory landing runs `ship` and `preflight` from
    its own version, never the change's, so the landing and the `ship` it runs always agree; to run
    the change's own `ship`, ship it by hand. Skill text has no handoff: `/reload-plugins` it.

    ## The gate

    ```bash
    ./check.sh                                    # ruff, the formatter check, pytest -n "${SDLC_CPUS:-auto}", claude plugin validate --strict
    uv run --group dev pytest -q -n auto          # tests only, across the machine's cores
    uv run --group dev pytest tests/test_sdlc.py::test_name -q   # one test
    uv run --group dev ruff format .              # fix formatting
    ```

    8e5a32e86e28ef16540f755d3e4997804ddfba98

### Call 32

Command:
    cp docs/CONTRIBUTING.md /tmp/t295/CON.mid && python3 /tmp/t295/refill.py docs/CONTRIBUTING.md "61 66" && python3 /tmp/t295/same.py /tmp/t295/CON.mid docs/CONTRIBUTING.md && sed -n 60,75p docs/CONTRIBUTING.md
Exit: 0
Output:
    docs/CONTRIBUTING.md same words
    Close's report lists all of it, as `reaches`, in this repo only: whether scripts changed, which
    skills and agents, whether the shared settings, and which of setup's files, or `unknown` and why
    when it couldn't tell.

    Before it lands, a change runs its own script where it writes. In this repo, once a change edits
    `scripts/`, `ship`, `drop`, `base`, `sync`, `preflight` and `findings` run from its worktree hand
    themselves to that worktree's `scripts/sdlc.py` before reading their arguments, so a flag the
    change adds works, and say so (`ran the change's own code`); close has its own handoff. A change
    script that crashes hands back to the running copy with a warning, so a half-built script never
    blocks a stage; one that runs but is wrong is skipped with `SDLC_OWN_SCRIPT=off` before the command.
    A factory landing runs `ship` and `preflight` from its own version, never the change's, so the
    landing and the `ship` it runs always agree. The pin is a guard, not only a convenience: a change
    whose own `preflight` and `ship` ran could edit them and so ease its own landing's signals, so never
    undo it. To run the change's own `ship`, ship it by hand. Skill text has no handoff:
    `/reload-plugins` it.

### Call 33

Command:
    grep -n 'kind != "nit" and (by or is_building' scripts/sdlc.py; grep -n "def update_line\|update_line" scripts/sdlc.py | head; grep -n "def _names" -A12 scripts/indicators.py
Exit: 0
Output:
    8609:        elif kind != "nit" and (by or is_building(e)):
    10731:def update_line(running: str | None, data: dict) -> str | None:
    10803:    return update_line(plugin_version(), data) if data else None
    10883:    line = update_line(plugin_version(), check_update(root, home, fresh=False))
    465:def _names(text: str, path: str) -> bool:
    466-    """Whether `text` names `path`'s file as a test loads one by path: in a string
    467-    (`"sdlc.py"`) or as a path (`src/drafts.py`, `../src/drafts.py`) that `path` ends with, its
    468-    `.` and `..` parts aside, never in backticks, as
    469-    prose names one, nor as a longer name (`my_drafts.py`, `sdlc.pyc`). A name with no suffix is
    470-    a word, and names nothing."""
    471-    name = PurePosixPath(path).name
    472-    if "." not in name.strip("."):
    473-        return False
    474-    pattern = rf"(?<![\w./`-])(/?(?:[\w.-]+/)*){re.escape(name)}(?![\w-])"
    475-    for m in re.finditer(pattern, text):
    476-        before = text[m.start() - 1] if m.start() else ""
    477-        named = "/".join(part for part in m.group().split("/") if part not in ("", ".", ".."))

### Call 34

Command:
    sed -n 8590,8625p scripts/sdlc.py; echo ----; sed -n 10731,10775p scripts/sdlc.py
Exit: 0
Output:
    def read_update_cache(root: Path) -> dict | None:
        """The day's check, from the git common dir; None when there is none, it won't read, it is
        older than `UPDATE_EVERY` (or dated ahead of now), or it checked another repository."""
        path = _update_cache_path(root)
        try:
            data = json.loads(path.read_text(encoding="utf-8")) if path else None
            checked = datetime.fromisoformat(data["checked"]).timestamp()
        except (OSError, ValueError, TypeError, KeyError, AttributeError):
            return None
        age = datetime.now(UTC).timestamp() - checked
        if not 0 <= age < UPDATE_EVERY or data.get("source") != release_source():
            return None
        return data


    def check_update(root: Path, home: Path, fresh: bool) -> dict:
        """The check: the day's cache unless `fresh`, else one `git ls-remote` and one
        `claude plugin list`, written to the cache (a failure cached as `latest: null` with its
        reason, so it is retried tomorrow, not at every session). Writes nothing outside a repo."""
        if not fresh and (cached := read_update_cache(root)) is not None:

### Call 35

Command:
    python3 - <<'EOF'
    p="scripts/sdlc.py"; s=open(p).read()
    a='''    if _older(running, latest):
            return f"sdlc {latest} is out (this session runs {running}): /sdlc:update"'''
    b='''    # This form also fires when the install is already updated and only the restart is missing:
        # /sdlc:update handles that through `update --installed`'s `restart_first`.
        if _older(running, latest):
            return f"sdlc {latest} is out (this session runs {running}): /sdlc:update"'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''        elif kind != "nit" and (by or is_building(e)):'''
    b='''        # A nit's claim is its `Nits taken in:` line (`_nit_claims()`, above), never
            # `_claimed_by`, which reads `idea:`/`fixes:` lines a nit is never named on.
            elif kind != "nit" and (by or is_building(e)):'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,"w",newline="\n").write(s)
    p="scripts/indicators.py"; s=open(p).read()
    a='''    """Whether `text` names `path`'s file as a test loads one by path: in a string
        (`"sdlc.py"`) or as a path (`src/drafts.py`, `../src/drafts.py`) that `path` ends with, its
        `.` and `..` parts aside, never in backticks, as
        prose names one, nor as a longer name (`my_drafts.py`, `sdlc.pyc`). A name with no suffix is
        a word, and names nothing."""'''
    b='''    """Whether `text` names `path`'s file as a test loads one by path.

        It does in a string (`"sdlc.py"`) or as a path (`src/drafts.py`, `../src/drafts.py`) that
        `path` ends with, its `.` and `..` parts aside. It doesn't in backticks, as prose names one,
        nor as a longer name (`my_drafts.py`, `sdlc.pyc`). A name with no suffix is a word, and names
        nothing."""'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,"w",newline="\n").write(s)
    EOF
    grep -n "def _nit_claims" -A8 scripts/sdlc.py; grep -n "def _claimed_by" -A8 scripts/sdlc.py
Exit: 0
Output:
    8495:def _nit_claims(home: Path, ids: list[str]) -> dict[str, str]:
    8496-    """Each of the nits `ids` an open change takes in, to the first such change's folder name: by
    8497-    id on a `Nits taken in:` line (`nits_taken_in()`), or on a `Retire <id>:` line of its
    8498-    `entries.md` (`held_entries()`). A dropped change claims nothing."""
    8499-    claims: dict[str, str] = {}
    8500-    for p in change_dirs(home):
    8501-        if load_change(p, home)["stage"] == "dropped":
    8502-            continue
    8503-        held = p / ENTRIES
    8511:def _claimed_by(entry: dict, claims: list[tuple[str, str]]) -> str | None:
    8512-    """The first open change `claims` (`_open_claims()`) says builds or fixes this entry, by its
    8513-    folder name; None when none does."""
    8514-    return next((name for ref, name in claims if ref_matches(ref, entry)), None)
    8515-
    8516-
    8517-def _as_written(entry: dict | None) -> dict | None:
    8518-    """An entry as its own lines hold it: without `after`, which `parse_entries()` resolves to the
    8519-    title of an entry still in the file, so a neighbour's removal would read as an edit. The

### Call 36

Command:
    grep -n "def _open_claims" -A10 scripts/sdlc.py; grep -n "restart_first" scripts/sdlc.py | head -5
Exit: 0
Output:
    8432:def _open_claims(home: Path) -> list[tuple[str, str]]:
    8433-    """(reference, change) for each entry an open change builds or fixes, from its `idea:` and
    8434-    `fixes:` lines, which are all that mark an entry taken: nothing edits the register for it, so
    8435-    the base branch's register shows such an entry as it was filed. A shipped change claims its
    8436-    entries until close retires them; a dropped change claims nothing, so its seed is open again
    8437-    with no edit."""
    8438-    claims = []
    8439-    for p in change_dirs(home):
    8440-        rec = load_change(p, home)
    8441-        if rec["stage"] == "dropped":
    8442-            continue
    10745:    # /sdlc:update handles that through `update --installed`'s `restart_first`.
    10811:    """Whether this session runs an older copy than is installed here: `restart_first` true when
    10815:    out |= {"restart_first": None, "reason": None}
    10829:    return out | {"restart_first": _older(out["running"], top["version"])}
    10844:        "restart_first": None,

### Call 37

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/indicators.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/indicators.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 38

Command:
    python3 - <<'EOF'
    for p in ["tests/test_train.py","tests/test_autopilot.py"]:
        s=open(p).read(); n=s.count("  # fmt: skip"); s=s.replace("  # fmt: skip",""); open(p,"w",newline="\n").write(s); print(p,n)
    EOF
    uv run --group dev ruff format tests/test_train.py tests/test_autopilot.py 2>&1 | tail -1; uv run --group dev ruff check tests/test_train.py tests/test_autopilot.py 2>&1 | tail -3; git diff --stat tests/
Exit: 0
Output:
    tests/test_train.py 50
    tests/test_autopilot.py 67
    2 files reformatted
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
     tests/test_autopilot.py | 687 ++++++++++++++++++++++++++++++++++--------------
     tests/test_train.py     | 443 ++++++++++++++++++++++---------
     2 files changed, 804 insertions(+), 326 deletions(-)

### Call 39

Command:
    git diff -U1 tests/test_autopilot.py | head -400
Exit: 0
Output:
    +    }
         steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []], readings)
    @@ -1060,4 +1188,7 @@ def _landing_state(near_for: float | None, ready: int = 1, wait: int = 30) -> di
             since = ap._stamp(ap._now() - __import__("datetime").timedelta(seconds=near_for))
    -        changes["009-b"] = {"place": "building", "reading": {"next": "approve"},
    -                            "near_since": since}  # fmt: skip
    +        changes["009-b"] = {
    +            "place": "building",
    +            "reading": {"next": "approve"},
    +            "near_since": since,
    +        }
         return {"changes": changes, "config": {**ap.CONFIG, "wait": wait}}
    @@ -1072,4 +1203,6 @@ def test_landing_waits_for_a_nearly_ready_change() -> None:
         far = _landing_state(None)
    -    far["changes"]["009-b"] = {"place": "building", "reading": {"next": "build", "round": 1,
    -                                                                "limit": 3}}  # fmt: skip
    +    far["changes"]["009-b"] = {
    +        "place": "building",
    +        "reading": {"next": "build", "round": 1, "limit": 3},
    +    }

### Call 40

Command:
    git diff -U1 tests/test_autopilot.py | sed -n 400,900p | grep -v '^ ' | awk 'length($0)>0' | head -330
Exit: 0
Output:
    +        "change": None,
    +        "why": "fixed: `.gitignore` already keeps it out",
    +        "left": "fixed",
    +    }, state["seeds"]
    @@ -2369,4 +2620,9 @@ def test_the_intent_brief_carries_the_plan(tmp_path, capsys, monkeypatch) -> Non
    -    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts", tier=2)}, [[S1], []],
    -                  {"keep-drafts": ["stop"]})  # fmt: skip
    +    steps = Steps(
    +        root,
    +        monkeypatch,
    +        {S1: _draft("keep-drafts", tier=2)},
    +        [[S1], []],
    +        {"keep-drafts": ["stop"]},
    +    )
    @@ -2398,12 +2654,31 @@ def test_the_summary_says_whether_the_register_grew(tmp_path) -> None:
    -    plan = {"groups": [{"risk": "Drafts get lost", "wave": [{"seed": a, "tier": 1, "why": "first",
    -                                                           "group": "Drafts get lost"}],
    -                        "waits": [{"seed": b, "why": "after a", "group": "Drafts get lost"}]}],
    -            "wave": [], "waits": [{"seed": b, "why": "after a", "group": "Drafts get lost"}],
    -            "leave": [{"seed": c, "kind": "off-goal", "why": "about logs"}]}  # fmt: skip

### Call 41

Command:
    git diff -U1 tests/test_autopilot.py | sed -n 900,1200p | grep -v '^ ' ; git show HEAD:tests/test_autopilot.py | sed -n 2295,2320p
Exit: 0
Output:
            "placed twice": GOOD_PLAN + f"- LEAVE: {S2} — off-goal — not drafts\n",
            "outside a group": f"- WAVE: {S1} — tier 1 — first\n" + GOOD_PLAN.replace(
                f"- WAVE: {S1} — tier 1 — first: `src/drafts.py` is shared with {S2}\n", ""),
            "no tier": GOOD_PLAN.replace("— tier 1 ", ""),
            "past the level": GOOD_PLAN.replace("tier 1", "tier 2"),
            "empty reason": GOOD_PLAN.replace("after " + S1, "").replace("too, ", "").replace(
                "touches `src/drafts.py`", ""),
            "no path": GOOD_PLAN.replace("`src/logs.py`", "the code"),
            "a path not there": GOOD_PLAN.replace("src/logs.py", "src/gone.py"),
            "a path outside": GOOD_PLAN.replace("`src/logs.py`", "../src/logs.py"),
            "no kind": GOOD_PLAN.replace("— fixed —", "— done —"),
            "not a candidate": GOOD_PLAN + "- LEAVE: 2026-01-01-9 — off-goal — not ours\n",
            "past the room": GOOD_PLAN.replace(f"- WAITS: {S2} —", f"- WAVE: {S2} — tier 1 —"),
            "NONE": "NONE\n",
            "empty WAVE reason": GOOD_PLAN.replace(
                f"tier 1 — first: `src/drafts.py` is shared with {S2}", "tier 1 —"),
            "empty LEAVE reason": GOOD_PLAN.replace("— fixed — `src/logs.py` trims already",
                                                    "— fixed —"),
        }  # fmt: skip
        said = {"placed nowhere": f"placed in no line: {S2}", "placed twice": f"placed twice: {S2}",

### Call 42

Command:
    git diff -U1 tests/test_autopilot.py | awk '/^@@ -2398/,0' | grep -v '^ '
Exit: 0
Output:
    +    "scripts/",
    +    "templates/",
    +    "guide/",
    +    "hooks/",
    +    ".claude-plugin/",
    +    "plugins/factory/scripts/",
    +    "plugins/factory/agents/",
    +    "plugins/factory/prompts/",
    -]  # fmt: skip
    +]
    @@ -2689,4 +2979,9 @@ def test_a_train_in_flight_is_cancelled_once_when_the_code_changes(
    -    monkeypatch.setattr(ap, "wait", lambda fs, timeout=None, return_when=None: real_wait(
    -        fs, timeout=0.05, return_when=return_when))  # fmt: skip
    +    monkeypatch.setattr(
    +        ap,
    +        "wait",
    +        lambda fs, timeout=None, return_when=None: real_wait(
    +            fs, timeout=0.05, return_when=return_when
    +        ),
    +    )

### Call 43

Command:
    git diff -U1 tests/test_train.py | grep -v '^ ' | head -420
Exit: 0
Output:
    +            not p.startswith(".sdlc/work/") or p.startswith(f".sdlc/work/{name}/") for p in touched
    +        ), (name, touched)
    @@ -2754,5 +2911,7 @@ def test_a_train_run_killed_at_its_gate_resumes(tmp_path, capsys) -> None:
    -        tmp_path, capsys, {"start_new_session": True},
    +        tmp_path,
    +        capsys,
    +        {"start_new_session": True},
    -    )  # fmt: skip
    +    )
    @@ -2771,4 +2930,6 @@ def test_a_killed_train_run_resumes_on_windows(tmp_path, capsys) -> None:
    -            capture_output=True, encoding="utf-8", errors="replace",
    -        )  # fmt: skip
    +            capture_output=True,
    +            encoding="utf-8",
    +            errors="replace",
    +        )
    @@ -2816,4 +2977,5 @@ def test_an_ejection_is_recorded_and_amended_in(tmp_path, capsys) -> None:
    -            capture_output=True, encoding="utf-8",
    -        ).stdout  # fmt: skip
    +            capture_output=True,

### Call 44

Command:
    git diff -U1 tests/test_train.py | grep -v '^ ' | sed -n 420,700p
Exit: 0
Output:
    +) -> Path:
    @@ -3341,4 +3520,6 @@ def test_gate_build_runs_the_bases_build_and_records_it(tmp_path, capsys) -> Non
    -    config.write_text(config.read_text(encoding="utf-8").replace(
    -        "echo base-built", "touch checkout-ran"), encoding="utf-8")  # fmt: skip
    +    config.write_text(
    +        config.read_text(encoding="utf-8").replace("echo base-built", "touch checkout-ran"),
    +        encoding="utf-8",
    +    )
    @@ -3427,4 +3608,5 @@ def test_a_red_build_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
    -@pytest.mark.parametrize("build, when", [(None, None), ("true", "^nothing/")],
    -                         ids=["no-build", "none-calls"])  # fmt: skip
    +@pytest.mark.parametrize(
    +    "build, when", [(None, None), ("true", "^nothing/")], ids=["no-build", "none-calls"]
    +)
    @@ -3515,4 +3697,5 @@ def test_a_train_of_one_whose_commit_fails_the_check_is_ejected(
    -    rows = [json.loads(x) for x in _git(tree, "show", f"HEAD:{rel}/runs/ejections.jsonl")
    -            .splitlines()]  # fmt: skip
    +    rows = [
    +        json.loads(x) for x in _git(tree, "show", f"HEAD:{rel}/runs/ejections.jsonl").splitlines()
    +    ]

### Call 45

Command:
    git checkout tests/test_train.py tests/test_autopilot.py && python3 - <<'EOF'
    keep={"tests/test_train.py":{647,764,1720},"tests/test_autopilot.py":{382,2083,2319}}
    for p,ks in keep.items():
        lines=open(p).read().split("\n"); n=0
        for i,l in enumerate(lines,1):
            if l.endswith("  # fmt: skip"):
                if i in ks: print("keep",p,i,l.strip()[:60]); continue
                lines[i-1]=l[:-len("  # fmt: skip")]; n+=1
        open(p,"w",newline="\n").write("\n".join(lines)); print(p,"dropped",n)
    EOF
    uv run --group dev ruff format tests/test_train.py tests/test_autopilot.py 2>&1 | tail -1; uv run --group dev ruff check tests/test_train.py tests/test_autopilot.py 2>&1 | tail -1; grep -c "fmt: skip" tests/test_train.py tests/test_autopilot.py
Exit: 0
Output:
    Updated 2 paths from the index
    keep tests/test_train.py 647 ).returncode == 0, f"{tree.name}: outside its folder, its pr
    keep tests/test_train.py 764 ).returncode == 0, "its tree outside its folder is its pre-t
    keep tests/test_train.py 1720 ).returncode == 0  # fmt: skip
    tests/test_train.py dropped 47
    keep tests/test_autopilot.py 382 ]  # fmt: skip
    keep tests/test_autopilot.py 2083 ]  # fmt: skip
    keep tests/test_autopilot.py 2319 }  # fmt: skip
    tests/test_autopilot.py dropped 64
    2 files reformatted
    All checks passed!
    tests/test_autopilot.py:3
    tests/test_train.py:3

### Call 46

Command:
    uv run --group dev pytest -q -n auto tests/test_train.py tests/test_autopilot.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 90%]
    ................................                                         [100%]
    319 passed, 1 skipped in 182.69s (0:03:02)

### Call 47

Command:
    grep -n "background\|Bash tool" plugins/factory/skills/land/SKILL.md | head; sed -n 195,206p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, its undone notes carried o
    42:background: the turn ends while the train lands, and the session is free (the supervisor's own
    201:And start the loop with the Bash tool's `run_in_background`:
    207:Say `landing <NNN-slug, …> in the background` and end the turn. To cancel it, the person runs
    312:for, and this skill runs that one command, then the loop again in the background:
    334:  role, in the background, all together, behind the harness's prompt (a paid run, so no rule
    346:Then `train --run` with `run_in_background`, as above.
    fixes and the impacts, with `--by person` only):

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --begin <NNN…> --by <auto or person>
    ```

    And start the loop with the Bash tool's `run_in_background`:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --run
    ```

### Call 48

Command:
    python3 - <<'EOF'
    p="plugins/factory/skills/land/SKILL.md"; s=open(p).read()
    a="""its rerun too), one the sandbox spoiled, or a skipped run is no stop here but a signal the question
    shows. When the person"""
    b="""its rerun too), one the sandbox spoiled, or a skipped run is no stop here but a signal the question
    shows. A run takes minutes, so run it with the Bash tool's `run_in_background` and read its JSON
    when it exits, before the next step. When the person"""
    assert s.count(a)==1; s=s.replace(a,b)
    a="""  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`

    The loop runs neither"""
    b="""  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`

    Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it
    exits before the next. The loop runs neither"""
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_defaults.py tests/test_playbook.py tests/test_evals.py tests/test_nothing_local.py 2>&1 | tail -2
Exit: 0
Output:
    ........................................................                 [100%]
    776 passed in 17.37s

### Call 49

Command:
    ls templates/notes.md && sed -n 1,30p templates/notes.md; uv run --quiet --script scripts/sdlc.py --help 2>&1 | grep -o "accept[^,]*" | head -2
Exit: 0
Output:
    templates/notes.md
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.
    accept
    accept

### Call 50

Command:
    uv run --quiet --script scripts/sdlc.py accept 295
Exit: 0
Output:
          "command": "test \"$(grep -c 'fmt: skip' tests/test_train.py)\" -le 3 && \\\ntest \"$(grep -c 'fmt: skip' tests/test_autopilot.py)\" -le 3",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The gate, cases and accept steps say to run in the background",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'so run it with `run_in_background`, as every `agent` call runs, and read its JSON when it exits' && \\\ntr -s '[:space:]' ' ' < plugins/factory/skil
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 51

Command:
    cd /tmp/t295 && mkdir -p red/plugins/factory && rm -rf red/plugins/factory/agents && cp -r agents.before red/plugins/factory/agents && cd red && python3 -I -c '
    import glob, re, sys
    bad = []
    for f in sorted(glob.glob("plugins/factory/agents/*.md")):
        lines = open(f, encoding="utf-8").read().split("\n")
        fence, front = None, lines[0] == "---"
        for i, l in enumerate(lines[1:] if front else lines, 2 if front else 1):
            if front:
                front = l != "---"
                continue
            m = re.match(r"\s*(`{3,}|~{3,})", l)
            if m:
                if fence is None:
                    fence = m.group(1)
                elif l.strip() == fence:
                    fence = None
                continue
            if fence is None and len(l) > 100:
                bad.append(f"{f}:{i}")
    sys.exit("\n".join(bad) or 0)
    ' ; echo "exit=$?"; cd <path-to-clone>/.claude/worktrees/295-docs-and-style-paydown && git status --short
Exit: 0
Output:
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/approver.md
     M plugins/factory/agents/arbiter.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/agents/reviewer-security.md
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/agents/reviewer-ui.md
     M plugins/factory/agents/spec-writer.md
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/indicators.py
     M scripts/sdlc.py
     M skills/intent/batch.md
     M tests/test_autopilot.py
     M tests/test_train.py
    ?? .sdlc/work/295-docs-and-style-paydown/

### Call 52

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/indicators.py tests/test_train.py tests/test_autopilot.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/indicators.py tests/test_train.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    4 files already formatted

### Call 53

Command:
    uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_defaults.py tests/test_playbook.py tests/test_evals.py tests/test_nothing_local.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_evidence_record.py tests/test_findings.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 18%]
    ........................................................................ [ 25%]
    ........................................................................ [ 31%]
    ........................................................................ [ 37%]
    ........................................................................ [ 43%]
    ........................................................................ [ 50%]
    ........................................................................ [ 56%]
    ........................................................................ [ 62%]
    ........................................................................ [ 68%]
    ........................................................................ [ 75%]
    ........................................................................ [ 81%]
    ........................................................................ [ 87%]
    ........................................................................ [ 93%]
    ........................................................................ [100%]
    1152 passed in 27.61s

### Call 54

Command:
    uv run --group dev pytest -q -n auto tests/test_train.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 22%]
    ........................................................................ [ 45%]
    ........................................................................ [ 67%]
    ........................................................................ [ 90%]
    .......s........................                                         [100%]
    319 passed, 1 skipped in 271.07s (0:04:31)

