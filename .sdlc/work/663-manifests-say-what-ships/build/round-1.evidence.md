# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cda8506e-8bdc-4dbb-b02a-d10b71a5d4f3
Task: build

### Call 1

Command:
    ls .sdlc/work/663-manifests-say-what-ships/ && cat .sdlc/work/663-manifests-say-what-ships/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - Descriptions stay a sentence or two, in the README's terms.

    ## Open questions

    None.

    ## Approach

    Rewrite the sdlc manifest's description from README.md's opening, keeping its points (a change
    pipeline, tier-sized overhead, a person's approval at every stage that writes, policy from
    `.sdlc/config.toml`) and naming `.sdlc/work/` for the artifacts. Rewrite the factory manifest's
    description from the factory README's account of its agents: a spec-writer, a builder, reviewers
    (code, security, test, behaviour, docs, ui, ux), an arbiter and an approver, and the landing's
    marshal and resolver, behind the same approvals. Add the phrasing "artifacts under work/" to
    `test_no_doc_uses_a_retired_phrasing`'s list, with its fixture line, so the manifests are checked by
    it as they already are read.
    ?? .sdlc/work/663-manifests-say-what-ships/
    16672369 Update 2026-12-28-33
    82f7e2fc File 2026-12-28-33
    2547b708 File 2026-12-28-32

### Call 2

Command:
    cat .claude-plugin/plugin.json plugins/factory/.claude-plugin/plugin.json && grep -n "retired_phrasing" -A60 tests/test_feature_map.py | head -120; sed -n 1,30p README.md; sed -n 1,40p plugins/factory/README.md
Exit: 0
Output:
    With the factory enabled for the repo (Claude Code's `enabledPlugins`, at any scope),
    `/sdlc:intent`'s question offers `yes, for the factory` beside `yes, by hand`. That answer creates
    the change, its worktree and its issue as the other does, but starts no plan mode and leaves the
    session in the main checkout, with the change at `stage: plan`, where `/sdlc-factory:build NNN`
    starts it. It starts no run: the supervisor's own WAIT does. A batch (`/sdlc:intent` with
    groups separated by `;`) always does the same, and its report gives each change's
    `/sdlc-factory:build NNN`.

    **Short questions, the full terms one answer away.** `start --for build` and `land-check` give
    their question as two texts from the one output, both the script's. `question` is the short form
    the supervisor asks: one line saying what the yes does, a `⚠ ` line for each fact on this run that
    needs your eye (no gate, a role on Fable, a paid reask, each wait and overlap, a nit taken in, a
    seed's setup command, each change's signals, an ungated tip, the skills' cases' ceiling), then the
    ask. `details` is the long question as the script has always worded it: the gate, every reviewer,
    the rounds and the rest. The dialog offers `show the details`, which prints them and asks the same
    question again, writing nothing and approving nothing; an answer past the dialog's four is on
    `typed`, and still taken when typed. Your yes approves the details whether or not you opened them.
    A landing question asked again for the same changes (after a patch round, an ejection, `leave one
    out` or a person's step done) leads its preview with what changed since each change's last

### Call 3

Command:
    ls plugins/factory/agents; grep -n "RETIRED_PHRASINGS" -A40 tests/test_feature_map.py | head -60; grep -rn "artifacts under\|under work/" --include=*.md --include=*.json . | grep -v "\.sdlc/work/[0-9]" | head
Exit: 75
Output:
    663-manifests-say-what-ships: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 4

Command:
    ls plugins/factory/agents; grep -n "RETIRED_PHRASINGS" -A40 tests/test_feature_map.py | head -60
Exit: 0
Stages: 0 0
Output:
    226-    ".sdlc/REVIEW.md",
    --
    278:            for pattern, instead in RETIRED_PHRASINGS:
    279-                if m := re.search(pattern, line, re.I):
    280-                    found.append(f"{name}:{n}: {m[0]!r}, write {instead}")
    281-    return found
    282-
    283-
    284-def _retired_names(texts: dict[str, str]) -> list[str]:
    285-    found = []
    286-    for name, text in texts.items():
    287-        note = False
    288-        for n, line in enumerate(text.splitlines(), 1):
    289-            if name == RENAME_NOTE[0] and line.startswith(RENAME_NOTE[1]):
    290-                note = True
    291-            elif not line.strip():
    292-                note = False
    293-            if note:
    294-                continue
    295-            for pattern in RETIRED_NAMES:

### Call 5

Command:
    sed -n 226,273p tests/test_feature_map.py; grep -n "intent-writer\|autopilot-planner\|marshal\b" plugins/factory/README.md | head -12
Exit: 0
Stages: 0 0
Output:
            if line.lstrip().startswith(("```", "~~~")):
                fenced = not fenced
                out.append("")
                continue
            out.append("" if fenced else re.sub(r"`+[^`]*`+", "", line))
        return "\n".join(out)


    223:  branch. With two or more changes live, the `marshal`, a read-only agent, rules where a fixed
    229:  `marshal`, back to you under Needs you), `STOP`, or, on a red tip, `FAULT <change>` with whole
    344:  marshal's `FAULT` names two changes, each `EVIDENCE:` line proving one of them alone (a red of
    352:  bisects; a pair whose upper round would halt, or need a marshal `round` call, takes the
    435:sonnet, its runs recorded under its own role, apart from the builder's; the marshal runs on opus,
    1302:| `marshal` | rules on a landing train's order, its repeated failures and a red tip's fault, for the script to check and act on | no |
    1378:a seed's spec-writer, autopilot's planner and intent-writer) gets `claude --effort <level>` from
    1385:`autopilot-planner` and `intent-writer`; never `max` unless you set it. A key set to `default`
    1560:                                stop, patch or marshal) and which train (train, when it began), so the
    1564:  runs/marshal-<k>.md           the marshal's reply to a train's call k, filed vouched by agent
    1565:                                --task marshal: its RULING:, WHY:, EVIDENCE: and ADD: lines
    1566:  runs/marshal-<k>.checked.md   the script's reading of that reply, vouched: CALL:, FAILURE:,

### Call 6

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    E
    E         Left contains one more item: ".claude-plugin/plugin.json:1: 'artifacts under work/', write artifacts under .sdlc/work/"
    E         Use -v to get more diff

    tests/test_feature_map.py:339: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing - asser...
    1 failed in 0.57s

### Call 7

Command:
    cat .claude-plugin/marketplace.json
Exit: 0
Output:
      "$schema": "https://anthropic.com/claude-code/marketplace.schema.json",
      "name": "sdlc",
      "description": "The SDLC change pipeline as a Claude Code plugin: intent, spec, plan, ship and close, with a person's approval at every stage that writes.",
      "owner": {
        "name": "James Faeldon",
        "email": "111378+altcoder@users.noreply.github.com"
      },
      "plugins": [
        {
          "name": "sdlc",
          "source": "./",
          "category": "workflow"
        },
        {
          "name": "sdlc-factory",
          "source": "./plugins/factory",
          "category": "workflow"
        }
      ]
    }

### Call 8

Command:
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | tail -3; claude plugin validate --strict . 2>&1 | tail -3; claude plugin validate --strict plugins/factory 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ...............                                                          [100%]
    15 passed in 1.76s
    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 9

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ["docs/fixture.md:1: 'verifier', write arbiter", "docs/fixture.md:2: 'human gate', write approval", "docs/fixture.md:3...cs/fixture.md:5: 'gate at every stage', write approval", "docs/fixture.md:6: 'Gates at the WAIT
    E       assert 17 == 18
    E        +  where 17 = len(["docs/fixture.md:1: 'verifier', write arbiter", "docs/fixture.md:2: 'human gate', write approval", "docs/fixture.md:3...cs/fixture.md:5: 'gate at every stage', write approval", "docs/fixture.md:6: 'Gates at the W
    E        +  and   18 = len(['The verifier keeps it.', 'A human gate.', 'Each WAIT gate.', 'The approval gates.', 'A gate at every stage.', 'Gates at the WAIT.', ...])

### Call 10

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing 2>&1 | tail -1; uv run --group dev ruff check tests/test_feature_map.py && uv run --group dev ruff format --check tests/test_feature_map.py; git diff --stat; git grep -n "code, security and test reviewers\|artifacts under work" -- ':!.sdlc/work' ':!.sdlc/reports' | head
Exit: 0
Stages: 0 0
Output:
    1 passed in 0.19s
    All checks passed!
    1 file already formatted
     .claude-plugin/plugin.json                 | 2 +-
     plugins/factory/.claude-plugin/plugin.json | 2 +-
     tests/test_feature_map.py                  | 2 ++
     3 files changed, 4 insertions(+), 2 deletions(-)
    tests/test_feature_map.py:197:    (r"\bartifacts under work/", "artifacts under .sdlc/work/"),
    tests/test_feature_map.py:329:        "Numbered artifacts under work/.",
    tests/test_skills.py:1280:    """129 R1: the code, security and test reviewers end each nit with its weights, by the process

### Call 11

Command:
    grep -ln "plugin.json" tests/*.py | tr '\n' ' '; echo; grep -n '\["description"\]\|get("description")' tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_archive.py tests/test_autopilot.py tests/test_feature_map.py tests/test_land.py tests/test_modules.py tests/test_retro_hosts.py tests/test_retro.py tests/test_skills.py tests/test_update.py tests/test_upstream.py
    tests/test_feature_map.py:255:        texts = [data.get("description")]
    tests/test_feature_map.py:256:        texts += [p.get("description") for p in data.get("plugins", [])]
    tests/test_feature_map.py:257:        texts += [(data.get("metadata") or {}).get("description")]
    tests/test_skills.py:259:    desc = post.get("description")
    tests/test_skills.py:427:    assert RETIRE_SENTENCE[name] in post["description"], name
    tests/test_skills.py:456:    assert f"`{RETAG_FLAG}` retags it straight away" in post["description"]
    tests/test_skills.py:470:    assert "--retag" not in idea["argument-hint"] + idea["description"] + idea.content
    tests/test_skills.py:1155:        in frontmatter.load(skill)["description"]
    tests/test_skills.py:1274:    description = frontmatter.load(path)["description"]
    tests/test_skills.py:1458:    assert "`--groom`" in post["description"] and "Not for" in post["description"]

### Call 12

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    23 passed in 3.08s

