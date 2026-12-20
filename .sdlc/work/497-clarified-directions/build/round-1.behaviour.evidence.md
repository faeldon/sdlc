# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 799e592a-88cf-4c15-9f98-08f1409f19a2
Task: review

### Call 1

Command:
    cd .sdlc/work/497-clarified-directions && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150
Exit: 0
Output:
          with the sub-line last in the line's indented run.
        - That it never clarifies an answer the script matches by its words (`done`, `not needed`,
          `upgrade to Tier 2`, `move R<n> to Verification`, an option chosen), and keeps the exact
          leading words of `add a requirement:`.

        The pinned phrases `- [x] R<n> (person, direction): <their words>` and "Never `Edit`
        `decisions.md` for a direction" stay. Check: `checks.md`, *The build skill offers a clarified
        text, asked and recorded*.
    11. R11. The build skill's *Words about the queue* and `prompts/orienting.md`'s *Recording
        instructions* say three things: an instruction is recorded on the person's words or on a
        text they approved as shown, never on a reading of the supervisor's they didn't approve; a
        clarified one also writes their words to `.sdlc/reports/instruction-from.md` and runs
        `instruct --clarified`; and the clarified text, their words and the how-to-check words are
        shown in one dialog. Check: `checks.md`, *The queue's instructions take an approved wording*.
    12. R12. Four docs describe the clarified form and its refusals:
        - the factory README's *Your direction for a running build* and *Your instructions about the
          queue*;
        - `docs/REFERENCE.md`'s *A factory run's words mid-run*, with the sub-line and the
          `clarified_from` key in the row's shape;
        - the builder's *The person's direction* in `agents/builder.md`;

### Call 2

Command:
    sed -n 150,300p spec.md; cat checks.md; cat build/round-1.gate.md | head -30; git status --short | head -30
Exit: 0
Output:
     M ../../../plugins/factory/prompts/common.md
     M ../../../plugins/factory/prompts/orienting.md
     M ../../../plugins/factory/prompts/review.md
     M ../../../plugins/factory/scripts/factory.py
     M ../../../plugins/factory/skills/build/SKILL.md
     M ../../../scripts/board.py
     M ../../../scripts/factory_records.py
     M ../../../scripts/sdlc.py
     M ../../../tests/prompts/approve-directed.txt
     M ../../../tests/prompts/arbitrate-directed.txt
     M ../../../tests/prompts/direct.txt
     M ../../../tests/prompts/review-directed.txt
     M ../../../tests/test_board.py
     M ../../../tests/test_factory_decisions.py
     M ../../../tests/test_factory_docs.py
     M ../../../tests/test_factory_edits.py
     M ../../../tests/test_modules.py
     M ../../../tests/test_status.py
     M ../../../tests/test_supervisor.py
    ?? ./

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/497-clarified-directions && grep -n "def cmd_tell\|def cli_tell\|TELL_FROM_FILE\|def cmd_instruct" plugins/factory/scripts/factory.py | head -30; grep -n "clarified\|CLARIFIED" plugins/factory/skills/build/SKILL.md | head -40
Exit: 0
Output:
    926:     `  - CLARIFIED FROM: <their words>` last in the line's indented run, after any `OPTION`,
    929:     the clarified option, `Edit` the line that way. Never clarify an answer the script matches by
    1147:**A clarified text.** The builder reads a direction with none of your context. When the person's
    1150:clarified text in their place; otherwise record their words as given. The clarified text stands
    1155:- **record the clarified text**: `- [x] R<n> (person, direction): <the clarified text>`, then
    1156:  `  - CLARIFIED FROM: <their words>` under it;
    1161:so. On the clarified option, `Write` the approved text to `runs/tell.md` and their words, as they
    1165:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py tell <NNN> --to direction --clarified
    1169:`words` and `clarified_from`: say both back, exactly. It refuses a `runs/tell-from.md` that is
    1170:missing, empty, over one line or the same as the clarified text, and a plain `tell` while
    1171:`runs/tell-from.md` still holds words: write it empty, or rerun with `--clarified` and both files
    1192:When their words lean on what a later session can't see (as *A clarified text* under *Words for
    1193:a running change* says), you may offer a clarified text instead. Show the clarified text, their
    1195:clarified text or their own words, each previewing the line it records; a typed correction is
    1196:shown again, and a dismissed or empty answer records nothing. On the clarified option, `Write` the
    1197:clarified text to `.sdlc/reports/instruction.md`, their words, as they gave them, to
    1201:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --clarified --rank <n> --names <ids>
    1204:The line's `words` is the clarified text, and its `clarified_from` their words. It refuses a
    1205:from-file that is missing, empty or the same as the clarified text, and a plain `instruct` while
    1212:`id`, `words`, `rank`, `check` and `clarified_from` it reports, exactly. Never put the words on a

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_supervisor.py tests/test_factory_decisions.py -k "clarified or instruct" 2>&1 | tail -15
Exit: 75
Output:
    497-clarified-directions: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_supervisor.py tests/test_factory_decisions.py -k "clarified or instruct" 2>&1 | tail -15
Exit: 0
Output:
    .............................                                            [100%]
    29 passed, 218 deselected in 4.85s

### Call 6

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_edits.py tests/test_modules.py tests/test_status.py tests/test_board.py tests/test_factory_docs.py -k "clarified or instruction or direction_part" 2>&1 | tail -15
Exit: 0
Output:
    ................                                                         [100%]
    16 passed, 856 deselected in 1.60s

### Call 7

Command:
    sed -n 1140,1215p plugins/factory/skills/build/SKILL.md; grep -n "clarified\|CLARIFIED" plugins/factory/prompts/orienting.md plugins/factory/README.md docs/REFERENCE.md docs/FEATURES.md plugins/factory/agents/builder.md | cut -c1-220; grep -rn "with no words or words over more than one line" plugins/factory/README.md docs/REFERENCE.md
Exit: 0
Output:
    plugins/factory/README.md:865:text as the direction, with `  - CLARIFIED FROM: <your words>` on the line under it, in one
    plugins/factory/README.md:869:`CLARIFIED FROM:` line always means the supervisor's wording, approved by you. A finding's answer
    plugins/factory/README.md:870:can be clarified the same way, `tell <NNN> --to D<n> --clarified`. `tell` refuses inside an
    plugins/factory/README.md:873:that doesn't match `--clarified`: missing, empty, over a line or the same as the clarified text
    plugins/factory/README.md:893:ids it names, if any. When your words need clarifying, the supervisor shows a clarified text, your
    plugins/factory/README.md:895:`.sdlc/reports/instruction-from.md` too and runs `instruct --clarified`: the line's `words` is
    plugins/factory/README.md:896:the approved text and its `clarified_from` your words, which `/sdlc:status` prints under it as
    plugins/factory/README.md:897:`clarified from:`. A from-file that is missing, empty or the same words with `--clarified`, or
    docs/REFERENCE.md:2487:  as shown is written by `tell NNN --to direction --clarified`, the approved text from
    docs/REFERENCE.md:2489:  approved text, and `  - CLARIFIED FROM: <their words>` goes on the line under it, in one write
    docs/REFERENCE.md:2490:  behind one person's-write row. `tell NNN --to D<n> --clarified` puts that line last in a
    docs/REFERENCE.md:2495:  over a line, and with a `tell-from.md` that doesn't match `--clarified` (missing, empty, over a
    docs/REFERENCE.md:2505:  null, "points": [], "rank", "check", "clarified_from"}`, under its own lock: `rank` a whole
    docs/REFERENCE.md:2507:  null, and `clarified_from` null. With `--clarified`, `words` is a text the person approved as
    docs/REFERENCE.md:2508:  shown and `clarified_from` their own words, from `.sdlc/reports/instruction-from.md`; a
    docs/REFERENCE.md:2510:  refused. A row from before has no `clarified_from`, and reads as null. `instruct --set
    docs/REFERENCE.md:2517:  `clarified_from`, which the text prints as `clarified from:`), the
    docs/FEATURES.md:81:- **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a f
    docs/FEATURES.md:82:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy handling*), kept by `factory.py instruct`
    plugins/factory/agents/builder.md:196:direction): ...` lines in `decisions.md`. A line with a `- CLARIFIED FROM:` line under it is the

### Call 8

Command:
    grep -n "typed answer that needs\|Never .Edit. .decisions.md. for a direction\|keep those exact\|matches by its words\|\`done\`, \`not needed\`" plugins/factory/skills/build/SKILL.md | cut -c1-200; sed -n 178,186p plugins/factory/prompts/orienting.md; sed -n 190,200p plugins/factory/agents/builder.md; grep -n "Your direction for a running build\|Your instructions about the queue" plugins/factory/README.md | head; grep -n "A factory run.s words mid-run\|\*\*Findings\.\*\*" docs/REFERENCE.md | head
Exit: 0
Output:
    the how-to-check words in one dialog, also writes their words to
    `.sdlc/reports/instruction-from.md`, and runs `instruct --clarified`. Only the person marks one
    done: the supervisor may propose it, when a count says it is met, and closes it (`instruct
    --close`) only on their yes. A rank is the person's to give or change, through `instruct --set`,
    `factory.py decisions` then marks D2 `→ superseded by D<m>`. Only an open default can be
    superseded: a ticked line with `→ decided:` is the person's word and can't be superseded; if you
    think it wrong, raise a `[blocking]` decision saying why.

    **The person's direction.** A prompt may carry the person's word for this build, given while it
    runs, in words they gave or a supervisor's wording they approved as shown: `- [x] R<n> (person,
    direction): ...` lines in `decisions.md`. A line with a `- CLARIFIED FROM:` line under it is the
    approved wording to build to, and the words under it are what the person said. Build to each from
    then on, the later word where two differ. A direction inside the spec (or a Tier 1's Approach)
    is built to. One that contradicts a numbered requirement is not yours to settle and
    never edits `spec.md`: stop where the tree still works and raise a `[blocking]` decision naming
    851:**Your direction for a running build.** Words you give the supervisor for a change at `stage:
    884:**Your instructions about the queue.** What you tell the supervisor about the queue rather than one
    1071:yes (below, *A factory run's words mid-run*). `status` reads the board's reading of a landing (`runs/land-step.md`,
    2475:**A factory run's words mid-run.** Three kinds of words reach a run while it builds, each recorded
    2524:- **Findings.** What an agent tells the person at once, asking nothing, is a `- FINDING: <text>`

