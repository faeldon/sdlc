# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4105e336-61b6-4ebe-85fe-5d6ae345e0b0
Task: review

### Call 1

Command:
    cd .sdlc/work/452-train-questions-name-the-host-commands-a-batch-sets && ls . build; cat intent.md; cat checks.md 2>/dev/null; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 75
Output:
    452-train-questions-name-the-host-commands-a-batch-sets: the machine's slots stayed short for 301.8s, so the command didn't run

### Call 2

Command:
    cd .sdlc/work/452-train-questions-name-the-host-commands-a-batch-sets && ls . build; cat intent.md; cat checks.md 2>/dev/null; git log --oneline -3
Exit: 0
Output:
    readme=plugins/factory/README.md
    has "$readme" "name the cleanup each close runs as its last step too (\`Cleanup after its close:\`)"
    has "$readme" "carries a \`commands\` signal naming each key with its value on the base and once it lands"
    has "$readme" "one whose own diff sets what a close runs (a \`commands\` signal)"
    has docs/REFERENCE.md "The factory's landing question names the cleanup too, beside the deploy"
    ```

    ## needs-you-names-open-deploys

    R13: REFERENCE.md's *Needs you* paragraph says open deploys come first; only an edit taking the
    sentence out could fail it.

    ```sh
    awk 'index($0, "`status` ends with ") == 1 { p = 1 } p && /^$/ { exit } p' docs/REFERENCE.md \
      | tr -s ' \n' ' ' \
      | grep -qF "Each open deploy comes first, a line of its own and not a change, in close's words for it (\`land_deploy\`, in *Configuration*), and counts in the section's total."
    ```
    f5daec8c Close 450-board-redesign
    d535537b Board redesign: header, machine strip, attention band and collapsible cards
    fabe36cb Close 449-machine-reading-carries-cpu-load

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/452-train-questions-name-the-host-commands-a-batch-sets && cat .sdlc/work/452-train-questions-name-the-host-commands-a-batch-sets/build/round-1.gate.md | head -20; git status --short | head -20; grep -n "R[0-9]*\b" .sdlc/work/452-train-questions-name-the-host-commands-a-batch-sets/spec.md | head -60
Exit: 0
Output:
    100:11. **R11. A batch with neither reads exactly as today.** If no change sets a close key and no
    107:12. **R12. The skills and docs say it.** Each file below gets the text listed for it:
    124:13. **R13 (nit 2026-12-18-22).** `docs/REFERENCE.md`'s *Needs you* paragraph (the one starting
    130:14. **R14 (nit 2026-12-18-23).** A rerun of close whose deploy entry is gone or marked `failed`
    174:  `CONFIG_KEYS` (R5).
    189:- Otherwise it parses all three. A parse failure returns `([], "<where>")` (R3).
    208:  refuses the change with no extra code (R7).
    210:  weight `commands` in `[autopilot.risk_weights]`. It weighs `RISK_OTHER` (1) by default, which
    211:  only matters if the change ever lands under autopilot, and R10 means it never does.
    214:with none of them is unchanged (R11):
    249:**Docs.** Changed as listed in R12 and R13. AGENTS.md is unchanged: its map names neither
    268:    (`test_land.py` line ~1454). It gains the new clauses through R12's `checks.md`.
    274:  in `land_signals()`' order, and the test is extended with it (R4).
    275:- **Close reads its host commands from the config as it lands, never from the change (448 R3).**
    279:  reader does `git merge-base`, `git show` and one file read. R8's test asserts the deploy and
    282:  `CLOSE_KEYS` is such a copy, pinned by R5.
    303:  move close's contract (448 R3: a change takes effect from the next close) and would need close to
    330:- `uv run --group dev pytest -q tests/test_land.py -k "close_key or base_changed or unparsable or cleanup_is_named or deploy_is_a_signal or names_only_what"` should show the R1–R3, R6–R8 and R11 tests passing.
    331:- `uv run --group dev pytest -q tests/test_autopilot.py -k "every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview"` should show R4, R9, R10 and R11 passing.
    333:  R5 and R14 passing, with both of R14's parameters run and none skipped.

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_autopilot.py tests/test_deploy.py -k "close_key or base_changed or unparsable or cleanup_is_named or deploy_is_a_signal or names_only_what or every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview or no_pending or rerun" 2>&1 | tail -15
Exit: 0
Output:
    ........................                                                 [100%]
    24 passed, 418 deselected in 27.47s

### Call 5

Command:
    for p in "plugins/factory/skills/land/SKILL.md|the entry's \`deploy\` and \`cleanup\`" "plugins/factory/skills/land/SKILL.md|or a config that won't parse; which autopilot never lands)" "plugins/factory/skills/autopilot/SKILL.md|each landed change's cleanup (<command>) run from the main checkout as its close's last step" "plugins/factory/README.md|carries a \`commands\` signal naming each key with its value on the base and once it lands" "plugins/factory/README.md|one whose own diff sets what a close runs (a \`commands\` signal)" "docs/REFERENCE.md|The factory's landing question names the cleanup too, beside the deploy" "docs/REFERENCE.md|Each open deploy comes first, a line of its own and not a change"; do f=${p%%|*}; s=${p#*|}; tr -s ' \n' ' ' < "$f" | grep -cF -- "$s" | sed "s|^|$f: |"; done
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md: 1
    plugins/factory/skills/land/SKILL.md: 1
    plugins/factory/skills/autopilot/SKILL.md: 1
    plugins/factory/README.md: 1
    plugins/factory/README.md: 1
    docs/REFERENCE.md: 1
    docs/REFERENCE.md: 1

### Call 6

Command:
    for p in "plugins/factory/skills/land/SKILL.md|its \`commands\`, each close key its own \`.sdlc/config.toml\` sets" "plugins/factory/skills/land/SKILL.md|the change's own config setting what a close runs (\`commands\`:" "plugins/factory/skills/land/SKILL.md|each change's cleanup (<command>) run from the main checkout as its close's last step, what its changes set for a close to run taking effect as shown, committed" "plugins/factory/README.md|name the cleanup each close runs as its last step too (\`Cleanup after its close:\`)" "plugins/factory/skills/autopilot/SKILL.md|, each landed change's cleanup (<command>) run from the main checkout as its close's last step\` after the deploy's clause"; do f=${p%%|*}; s=${p#*|}; tr -s ' \n' ' ' < "$f" | grep -cF -- "$s"; done
Exit: 0
Output:
    1
    1
    1
    1
    1

