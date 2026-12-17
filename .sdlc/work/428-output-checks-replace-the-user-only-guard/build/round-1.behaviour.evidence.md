# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f8902674-a85a-487b-aab2-58faa98fc31c
Task: review

### Call 1

Command:
    cd .sdlc/work/428-output-checks-replace-the-user-only-guard && ls && cat intent.md && ls build; cat build/round-1.gate.md | head -30; cat checks.md
Exit: 0
Output:
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## No guard left

    R10: the guard's script, its test and its hook are gone, and nothing tracked outside the change
    folders and the retrospectives names them; only putting them back could fail it.

    ```sh
    test ! -e scripts/guard.py && test ! -e tests/test_guard.py && ! grep -q PreToolUse hooks/hooks.json && ! git grep -n -e 'guard\.py' -e 'user-only guard' -- ':!.sdlc/work' ':!.sdlc/retros'
    ```

    ## Consent and output checks documented

    R11: each doc carries its new sentence; only a revert of the docs could fail it.

    ```sh
    tr -s '[:space:]' ' ' < guide/process.md | grep -qF "A plain request is the person's consent to the step it names" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '**Output checks.** A plain request is your consent' && tr -s '[:spac
    ```

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard && grep -n '^- \*\*R\|^R[0-9]\|^[0-9]*\. ' .sdlc/work/428-*/spec.md | head -40; test ! -e scripts/guard.py && echo gone; git status --short | head
Exit: 0
Output:
    49:R8. **Nothing a skill writes today is refused.**
    54:R9. **Each gap names a real skill step.** Each gap's step comes from one table, `GAP_STEPS`. A test asserts that every entry names an existing skill folder, and that its step's words appear in that skill's `SKILL.md`. Renaming a step in
    56:R10. **The guard is gone.** `scripts/guard.py`, `tests/test_guard.py` and `hooks/hooks.json`'s `PreToolUse` entry are removed, and `tests/test_windows.py` no longer lists `guard.py`. `test_sdlc_loads_nothing_from_plugins` pins `hooks.jso
    58:R11. **The docs say a plain request is consent.**
    68:R12. **A stage run by hand is an event.** `metrics.read_events()` emits `step{name, stage, skill}` for each Bash or PowerShell call in a person's session (never a factory role's) whose command matches `scripts/sdlc\.py['"]?\s+(new|mark-s
    74:R13. **The trailer.** `metrics.by_hand(events)` returns, in `STAGES` order, each stage that has a `step` event whose `skill` doesn't open that stage. The openers are `sdlc:intent` for intent; `sdlc:spec` and `sdlc-factory:spec` for desig
    76:R14. **The retrospective counts it.**
    83:R15. **Setup can add the `ask` rule (pending the open question; specced as an offer, default no).**
    154:- **Require every template section.** Autopilot's and the factory's intents carry only Problem, Outcome and (Tier 1) Approach. Requiring Affected, Constraints or Open questions would refuse what the factory writes today, which breaks th
    gone
     M .sdlc/setup.json
     M AGENTS.md
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M evals/fixtures/built-tier2/change/.sdlc/work/002-rename-drafts/intent.md
     M evals/fixtures/built/change/.sdlc/work/001-reopen-drafts/intent.md
     M evals/fixtures/shipped/change/.sdlc/work/001-reopen-drafts/intent.md
     M evals/fixtures/tier2-plan/change/.sdlc/work/002-draft-titles/intent.md
     M guide/process.md

### Call 3

Command:
    S=$(mktemp -d) && cd "$S" && git init -q -b main && git config user.email a@b.c && git config user.name t && mkdir -p .sdlc docs && printf '# Product\n' > docs/PRODUCT.md && git add -A && git commit -qm init && P=<path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard && uv run --quiet --script $P/scripts/sdlc.py new thing --tier 1 2>&1 | tail -5; ls .sdlc/work .claude/worktrees 2>&1; echo S=$S
Exit: none (PreToolUse:Bash hook error: `sdlc.py new` is a step of /sdlc:intent, a skill only the person starts. Ask the person to start /sdlc:intent themselves; never run a skill's steps by hand. If the call only mentions the step (a message, a search)
Output:
    PreToolUse:Bash hook error: `sdlc.py new` is a step of /sdlc:intent, a skill only the person starts. Ask the person to start /sdlc:intent themselves; never run a skill's steps by hand. If the call only mentions the step (a message, a search

### Call 4

Command:
    S=$(mktemp -d) && cd "$S" && git init -q -b main && git config user.email a@b.c && git config user.name t && mkdir -p .sdlc/work/001-thing docs && printf '# Product\n' > docs/PRODUCT.md && printf -- '---\nid: 001\nslug: thing\ntier: 1\nstage: intent\ncreated: 2026-12-18\n---\n\n# 001 — Thing\n\n## Problem\n\nSomething broke.\n\n## Outcome\n\n- fixed\n' > .sdlc/work/001-thing/intent.md && git add -A && git commit -qm init && P=<path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard && echo $S && uv run --quiet --script $P/scripts/sdlc.py vet --strict; echo vet=$?; uv run --quiet --script $P/scripts/sdlc.py sync; echo sync=$?; git status --short
Exit: none (PreToolUse:Bash hook error: `sdlc.py sync` is a step of /sdlc:intent or /sdlc:ship or /sdlc:spec or /sdlc:triage, a skill only the person starts. Ask the person to start /sdlc:intent or /sdlc:ship or /sdlc:spec or /sdlc:triage themselves; n)
Output:
    PreToolUse:Bash hook error: `sdlc.py sync` is a step of /sdlc:intent or /sdlc:ship or /sdlc:spec or /sdlc:triage, a skill only the person starts. Ask the person to start /sdlc:intent or /sdlc:ship or /sdlc:spec or /sdlc:triage themselves; n

### Call 5

Command:
    S=$(mktemp -d) && cd "$S" && git init -q -b main && git config user.email a@b.c && git config user.name t && mkdir -p .sdlc/work/001-thing docs && printf '# Product\n' > docs/PRODUCT.md && printf -- '---\nid: 001\nslug: thing\ntier: 1\nstage: intent\ncreated: 2026-12-18\n---\n\n# 001 — Thing\n\n## Problem\n\nSomething broke.\n\n## Outcome\n\n- fixed\n' > .sdlc/work/001-thing/intent.md && git add -A && git commit -qm init && P=<path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard && uv run --quiet --script $P/scripts/sdlc.py vet --strict; echo vet=$?
Exit: 0
Output:
    ■ Problems: 2
        ⚠  .sdlc/work/001-thing: stage must be one of plan|spike|design|build|test|ship|shipped|dropped, got 'intent'
        ⚠  .sdlc/work/001-thing: missing updated:
    vet=1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard

### Call 6

Command:
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_output_checks.py 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................................                                  [100%]
    39 passed in 1.21s

### Call 7

Command:
    S=$(mktemp -d) && cd "$S" && git init -q -b main && git config user.email a@b.c && git config user.name t && mkdir -p .sdlc/work/001-thing docs && printf '# Product\n' > docs/PRODUCT.md && printf -- '---\nid: 001\nslug: thing\ntier: 1\nstage: build\ncreated: 2026-12-18\nupdated: 2026-12-18\n---\n\n# 001 — Thing\n\n## Problem\n\nSomething broke.\n\n## Outcome\n\n- fixed\n' > .sdlc/work/001-thing/intent.md && git add -A && git commit -qm init && P=<path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard && uv run --quiet --script $P/scripts/sdlc.py vet --strict; echo vet=$?
Exit: 0
Output:
    ■ Problems: 2
        ⚠  .sdlc/work/001-thing: intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it came from) supplies it.
        ⚠  .sdlc/work/001-thing: intent.md: no `## Approach` section. /sdlc:intent Step 3 — Draft and show it (Approach) supplies it.
    vet=1
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/428-output-checks-replace-the-user-only-guard

### Call 8

Command:
    git grep -n -e 'guard\.py' -e 'user-only guard' -- ':!.sdlc/work' ':!.sdlc/retros' | head; grep -c PreToolUse hooks/hooks.json; for p in "A plain request is the person's consent to the step it names:guide/process.md" "**Output checks.** A plain request is your consent:docs/REFERENCE.md" "The plugin ships one hook:docs/REFERENCE.md" "**Output checks: \`artifact_gaps()\`.**:AGENTS.md" "the script checks what each step publishes or commits:skills/setup/drafts.md"; do tr -s '[:space:]' ' ' < "${p##*:}" | grep -cF "${p%:*}"; done; grep -cF '**`output checks`**' docs/FEATURES.md; grep -cF '**`Sdlc-ByHand`**' docs/FEATURES.md; grep -c 'scripts/guard.py' docs/CONTRIBUTING.md
Exit: 0
Output:
    0
    1
    1
    1
    1
    1
    1
    1
    0

## Run 2

Session: dd498802-17f7-497a-ae3b-dad95e15ab35
Task: mend
Replaced: a63db8f5008cfb14

### Call 1

Command:
    ls .sdlc/work/428-output-checks-replace-the-user-only-guard .sdlc/work/428-output-checks-replace-the-user-only-guard/build; sed -n 1,80p .sdlc/work/428-output-checks-replace-the-user-only-guard/intent.md
Exit: 0
Output:
    - **Moves O3:** no stop or refusal for a command that only mentions a step, and a skipped field is
      caught where it is written, on any path.
    - **Moves O5:** one process fewer on every shell call in every host session.

    ## Affected

    - **Area:** the process contract, the plugin's hooks, the script's write steps, metrics and the
      retrospective.
    - **Files & components:** `scripts/guard.py` (removed), `hooks/hooks.json`, `scripts/sdlc.py`
      (`sync`, `ship`, `close`, `inbox-commit`, `vet`'s field rules, setup's rules), `scripts/metrics.py`
      (the trailer), `scripts/retro.py`, `guide/process.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`,
      `docs/CONTRIBUTING.md`, `AGENTS.md`, `tests/test_guard.py` (removed), `tests/test_skills.py`,
      `tests/test_metrics.py`, `tests/test_windows.py`, and the skills whose text names the guard.
    - **Downstream:** every host session with `sdlc` enabled (the hook goes); every host's `sync`,
      `ship`, `close` and `inbox-commit` (new refusals for incomplete artifacts); a host upgrading
      whose own process doc repeats the old rule.
    - **Contracts:** the metrics trailer format is extended, never redefined; `stamp_shipped` edits
      frontmatter in place; nothing public names the agent; `READ_ONLY` and `ALLOW_RULES` stay as they
      are; the factory and autopilot, which run `sdlc.py` as a subprocess, behave as today; a change
      that edits `guide/` reruns `sdlc.py record`.

### Call 2

Command:
    cat .sdlc/work/428-output-checks-replace-the-user-only-guard/checks.md; grep -n "Verification" -A30 .sdlc/work/428-output-checks-replace-the-user-only-guard/spec.md | head -60; echo SDLC_CPUS=$SDLC_CPUS
Exit: 0
Output:
    37-R5. **`close` refuses an incomplete change, only before its merge.** `cmd_close()` (in `closing.py`) runs `artifact_gaps(at="ship")` on the change at its branch's tip. It also runs R6's entry rules on the entries the change's `entries.md
    38-- a refusal with nothing merged and the folder still on the branch;
    39-- a resumed close after its merge that still finishes;
    40-- a dropped change with a scaffold intent that closes.
    41-
    42-R6. **`inbox-commit` refuses an incomplete entry.** It checks each entry it adds or changes against `HEAD`'s register, under its existing lock and before its commit. The checks are the existing per-entry readers' problems, now keyed by e
    43-- a `[bug]` without `Severity:` refused;
    44-- a `[nit]` without `Raised by:` refused;
    --
    157:## Verification
    158-
    159-The gate runs `./check.sh`. Healthy output is ruff and the format check clean, pytest green with `tests/test_output_checks.py`, the updated `tests/test_metrics.py`, `tests/test_retro.py`, `tests/test_skills.py` and `tests/test_feature_m
    160-
    161-The person's checks, which no gate runs:
    162-- **`ask` rule.** In a scratch host on the current Claude Code, with the `ask` rule written by setup, run `/sdlc:intent` to its yes. Claude Code asks once before `sdlc.py new`, and no other step prompts.
    163-- **A by-hand intent.** In a session with no skill started, ask the model in plain words to open a change. With a product doc present and `serves:` left out of the intent, `sdlc.py sync` refuses, naming `serves:` and `/sdlc:intent` Step
    164-- **No hook.** `claude --plugin-dir <path-to-clone>` starts with the update hook alone, and a shell call that mentions `sdlc.py ship` in a commit message runs with no refusal.
    165-- **Skill cases.** `skills/setup/drafts.md` changes, so ship's `Skill evals:` line needs `sdlc.py run-cases` for the setup cases. It is a paid run and the person's to start, recorded as ran or skipped with the reason.
    166-
    SDLC_CPUS=1

### Call 3

Command:
    P=$PWD; uv run --quiet --script "$P"/scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 4

Command:
    git grep -n -e 'guard\.py' -e 'user-only guard' -- ':!.sdlc/work' ':!.sdlc/retros'
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    grep -c PreToolUse hooks/hooks.json
Exit: 0
Output:
    0

### Call 6

Command:
    tr -s '[:space:]' ' ' < guide/process.md | grep -cF "A plain request is the person's consent to the step it names"
Exit: 0
Output:
    1

### Call 7

Command:
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF '**Output checks.** A plain request is your consent'
Exit: 0
Output:
    1

### Call 8

Command:
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF 'The plugin ships one hook'
Exit: 0
Output:
    1

### Call 9

Command:
    tr -s '[:space:]' ' ' < AGENTS.md | grep -cF '**Output checks: `artifact_gaps()`.**'
Exit: 0
Output:
    1

### Call 10

Command:
    tr -s '[:space:]' ' ' < skills/setup/drafts.md | grep -cF 'the script checks what each step publishes or commits'
Exit: 0
Output:
    1

### Call 11

Command:
    grep -cF '**`output checks`**' docs/FEATURES.md
Exit: 0
Output:
    1

### Call 12

Command:
    grep -cF '**`Sdlc-ByHand`**' docs/FEATURES.md
Exit: 0
Output:
    1

### Call 13

Command:
    grep -c 'scripts/guard.py' docs/CONTRIBUTING.md
Exit: 0
Output:
    0

### Call 14

Command:
    tr -s '[:space:]' ' ' < AGENTS.md | grep -cF "The plugin's one hook is in"
Exit: 0
Output:
    1

### Call 15

Command:
    ls scripts/guard.py tests/test_guard.py
Exit: 1
Output:
    ls: scripts/guard.py: No such file or directory
    ls: tests/test_guard.py: No such file or directory

