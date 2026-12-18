# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4ccf15f9-97ac-4f84-b1ab-e62df50dad11
Task: land-review

### Call 1

Command:
    cd .sdlc/work/452-*/ && ls . build reviews 2>/dev/null | head -50; cat intent.md; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -40
Exit: 0
Output:
    sentence out could fail it.

    ```sh
    awk 'index($0, "`status` ends with ") == 1 { p = 1 } p && /^$/ { exit } p' docs/REFERENCE.md \
      | tr -s ' \n' ' ' \
      | grep -qF "Each open deploy comes first, a line of its own and not a change, in close's words for it (\`land_deploy\`, in *Configuration*), and counts in the section's total."
    ```
    # Decisions

    - [x] D1 (builder round 1, default): Should an entry whose config won't parse carry `commands: []`, with no question clause? Going ahead with that unless told otherwise. → settled by the approver: The spec's R6 and Design say `commands: []`
      - OPTION: `commands: []` with no clause — follows R6 and the spec's `any(c.get("commands"))` word for word; the signal still shows and the batch is never clear, but the question doesn't say the yes covers the change taking effect
      - OPTION: add the clause for an unparsable config too — the yes names it plainly, but it departs from the spec's design text
      - WHY: the spec writes the clause's condition out, and the signal already stops the batch passing itself
      - REASON: spec
    - [x] D2 (security round 1, default): Should `release.remote` count as a close key? Close's push goes to `cfg["release"]["remote"]`, read from the main checkout as close starts (`scripts/closing.py:1715`, `_push_plan()`), the same way it re
      - OPTION: add `release.remote` to `CLOSE_KEYS` — one tuple, and it is named like `git.push`; the cost is that the signal list in the spec and README grows by one key
      - OPTION: leave the six keys as the spec lists them — no spec drift; a change can still move where a later close pushes without anyone being shown it, though only to a remote git already has (config can't add one)
      - WHY: it is the same kind of gap as `git.push` (where close's one git push goes), the fix is one line, and the pin already exists
      - REASON: spec
    - [x] D3 (builder round 2, finding): `spec.md` still says "The six keys below are called the close keys" and lists six, and R12's README key list follows it. Since D2 the code and docs have seven. `spec.md` isn't mine to edit, so D2 is the

### Call 2

Command:
    git diff --stat 3b0c091c41cc1b7e6d0e07e9c433eaae67692a2a...HEAD
Exit: 0
Output:
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-security.sessions                |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../runs/spec-draft.md                             |  349 +++++++
     .../runs/spec-questions.md                         |   39 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../spec.md                                        |  349 +++++++
     docs/REFERENCE.md                                  |   12 +-
     plugins/factory/README.md                          |   19 +-
     plugins/factory/scripts/autopilot.py               |   25 +-
     plugins/factory/scripts/landing.py                 |  139 ++-
     plugins/factory/skills/autopilot/SKILL.md          |    5 +-
     plugins/factory/skills/land/SKILL.md               |   16 +-
     tests/test_autopilot.py                            |   62 ++
     tests/test_deploy.py                               |   24 +-
     tests/test_land.py                                 |  175 ++++
     tests/test_modules.py                              |   13 +
     58 files changed, 3970 insertions(+), 24 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/452-train-questions-name-the-host-commands-a-batch-sets && head -30 .sdlc/work/452-*/build/land-1.gate.md; git diff 3b0c091c41cc1b7e6d0e07e9c433eaae67692a2a...HEAD -- plugins/factory/scripts/landing.py | head -300
Exit: 0
Output:
    +            entry["commands"] = named
    +        # Only with the base branch's cleanup on (452 R8): the command its close runs last.
    +        if cleanup := base_cleanup(worktree):
    +            entry["cleanup"] = _deploy_for(cleanup, r["change"])
             if excluded:
                 left_out.append({**entry, "excluded": excluded})
             elif len(batch) >= cfg["land"]["batch"]:
    @@ -1465,8 +1588,10 @@ def cmd_land_check(root: Path, idents: list[str]) -> int:
         trunk = factory._base(root)
         base = trunk or "the base branch"
         gated = bool(trunk) and factory._base_check(root, trunk) is not None
    -    deploy = base_deploy(root)
    -    question = land_question(batch, base, cfg["land"]["moves"], gated, deploy) if batch else None
    +    deploy, cleanup = base_deploy(root), base_cleanup(root)
    +    question = (
    +        land_question(batch, base, cfg["land"]["moves"], gated, deploy, cleanup) if batch else None
    +    )
         return factory.emit({
             "batch": batch, "excluded": left_out, "over_limit": over, "clear": clear,
             "question": question, "shown": land_shown(batch) if batch else None,

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_deploy.py tests/test_autopilot.py -k "close_key or commands or cleanup or no_pending or hold" 2>&1 | tail -8
Exit: 0
Output:
    ..............................                                           [100%]
    30 passed, 413 deselected in 20.38s

### Call 5

Command:
    for f in plugins/factory/skills/land/SKILL.md plugins/factory/skills/autopilot/SKILL.md plugins/factory/README.md docs/REFERENCE.md; do echo $f; done; has() { tr -s ' \n' ' ' < "$1" | grep -qF -- "$2" && echo ok || echo "MISSING $1: $2"; }
    land=plugins/factory/skills/land/SKILL.md
    has "$land" "the entry's \`deploy\` and \`cleanup\`"
    has "$land" "its \`commands\`, each close key its own \`.sdlc/config.toml\` sets"
    has "$land" "the change's own config setting what a close runs (\`commands\`:"
    has "$land" "or a config that won't parse; which autopilot never lands)"
    has "$land" "with how to recover shown, each change's deploy (<command>) run from the main checkout after its close, in order, stopping at the first owed or failed, each change's cleanup (<command>) run from the main checkout as its close's last step, what its changes set for a close to run taking effect as shown, committed"
    has plugins/factory/skills/autopilot/SKILL.md ", each landed change's cleanup (<command>) run from the main checkout as its close's last step\` after the deploy's clause"
    readme=plugins/factory/README.md
    has "$readme" "name the cleanup each close runs as its last step too (\`Cleanup after its close:\`)"
    has "$readme" "carries a \`commands\` signal naming each key with its value on the base and once it lands"
    has "$readme" "one whose own diff sets what a close runs (a \`commands\` signal)"
    has docs/REFERENCE.md "The factory's landing question names the cleanup too, beside the deploy"
    has "$land" "\`archive.command\`, \`git.push\` or \`release.remote\`, each named"
    has "$readme" "\`git.push\` or \`release.remote\` (where a close pushes) carries a \`commands\` signal"
    has docs/REFERENCE.md "\`git.push\` and \`release.remote\`, where it pushes) carries a \`commands\` signal"
    awk 'index($0, "`status` ends with ") == 1 { p = 1 } p && /^$/ { exit } p' docs/REFERENCE.md | tr -s ' \n' ' ' | grep -qF "Each open deploy comes first, a line of its own and not a change, in close's words for it (\`land_deploy\`, in *Configuration*), and counts in the section's total." && echo ok3
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md
    plugins/factory/skills/autopilot/SKILL.md
    plugins/factory/README.md
    docs/REFERENCE.md
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok
    ok3

