# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3ca9cd84-6667-46c3-bb55-76f4ef10e33b
Task: land-review

### Call 1

Command:
    cd .sdlc/work/465-escalate-carries-only-choices && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null
Exit: 0
Output:
    The land skill, the reference and the factory's README are prose, so only an edit that takes the
    rule out of one could fail it (R17).

    ```sh
    land=plugins/factory/skills/land/SKILL.md
    ref=docs/REFERENCE.md
    readme=plugins/factory/README.md
    tr -s '[:space:]' ' ' < "$land" | grep -qF '`Shown at landing:`, the approver' &&
    tr -s '[:space:]' ' ' < "$land" | grep -qF '`Looks filed:`, each look the person answered' &&
    tr -s '[:space:]' ' ' < "$ref" | grep -qF 'Shown at landing:' &&
    tr -s '[:space:]' ' ' < "$ref" | grep -qF 'Looks filed:' &&
    tr -s '[:space:]' ' ' < "$ref" | grep -qF '`decide D<n>` for each `look` the approver escalated for' &&
    tr -s '[:space:]' ' ' < "$ref" | grep -qF '`restart it: /sdlc-factory:build NNN`' &&
    tr -s '[:space:]' ' ' < "$ref" | grep -qF '`accepted` (`accepted as built`), `filed` (`file as …`), `fixed` (`fix: …`)' &&
    tr -s '[:space:]' ' ' < "$readme" | grep -qF 'with three choices: `accept as built`, `file it`' &&
    tr -s '[:space:]' ' ' < "$readme" | grep -qF 'autopilot never answers one' &&
    tr -s '[:space:]' ' ' < "$readme" | grep -qF 'no call of autopilot'"'"'s carries it any more' &&
    ! grep -qF 'a look as seen' "$readme"
    ```

### Call 2

Command:
    git diff --stat b70b18960bef44f50fdb8bbe3edc9a867430fa84...HEAD
Exit: 0
Output:
     plugins/factory/scripts/run_state.py               |   27 +-
     plugins/factory/skills/decide/SKILL.md             |   45 +-
     plugins/factory/skills/land/SKILL.md               |   17 +-
     scripts/board.py                                   |   13 +-
     scripts/factory_records.py                         |  212 +-
     scripts/retro.py                                   |   17 +-
     scripts/sdlc.py                                    |   22 +-
     tests/prompts/mend-reason.txt                      |    2 +-
     tests/prompts/mend-risk.txt                        |    1 +
     tests/test_autopilot.py                            |   69 +-
     tests/test_board.py                                |   95 +-
     tests/test_factory_decisions.py                    |  287 +-
     tests/test_factory_loop.py                         |   13 +-
     tests/test_land.py                                 |  198 +-
     tests/test_modules.py                              |   73 +-
     tests/test_prompts.py                              |    8 +
     tests/test_retro.py                                |   60 +-
     tests/test_sdlc.py                                 |    8 +-
     tests/test_skills.py                               |   19 +-
     73 files changed, 7666 insertions(+), 258 deletions(-)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/465-escalate-carries-only-choices && cat .sdlc/work/465-escalate-carries-only-choices/build/land-1.md; cat .sdlc/work/465-escalate-carries-only-choices/decision.md | head -40
Exit: 0
Output:
    - D1: unticked, `(ux round 1, finding): none.` It has no options and nothing to decide. Tick it, or drop it, in /sdlc-factory:decide.

    No default is open, so there is no SETTLED, CONFIRM or ESCALATED default line.

    ## Every other reason you escalate for
    - ESCALATED: D1: an unticked ledger line from the ux reviewer's `FINDING: none`, which looks like a stray artefact. A person must tick or drop it, since I can't settle a ledger line that isn't a default.

    ## For the person at ship
    - Look first at plugins/factory/scripts/landing.py: `_dispose()` and `look_filings()`. Both sit on a sensitive path, hold look filings in `entries.md`, and run only after the landing's yes.
    - Next look at plugins/factory/scripts/autopilot.py: `hold_causes()` and `autopilot_answer()`. Autopilot must now refuse every look and hold a change with one open.
    - Then look at scripts/factory_records.py. `tests/test_modules.py` pins its copies of the new regexes, `reasons()`, `reading()`, `unbuilt()` and `autonomy_counts()`.
    - No published interface needs approval beyond what the spec's *Contracts touched* names.
    - Nits F1–F6 in `findings.md` are minor. F3 is the one with a correctness edge: a look whose text quotes another's `look_mark()` would make a rerun skip that filing.
    - After the first real factory run that writes SHOWN and RISK lines, copy a real `decision.md` into the fixtures (F2).
    - The person's own checks are the ones the spec's Verification lists: a paid factory run, a landing with a SHOWN note, and ship's behaviour check.

    - IMPACT: minor — a person deciding factory changes can newly file a look as a bug or seed, send it back for a fix, or restart on a reconsider. Information-only notes now reach the landing's yes instead of an escalation. `seen` is no longer

    ## Each undone item's disposition
    There is no `notes.md` in the change folder, so there are no unticked `- [ ]` items and no `- UNDONE:` lines.

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/465-escalate-carries-only-choices && uv run --group dev pytest -q -n 2 tests/test_factory_decisions.py tests/test_land.py tests/test_board.py tests/test_modules.py -k "shown or look or reconsider or risk or person_step or unbuilt" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........................................s......s.s.....sss..s........ [ 83%]
    ..............                                                           [100%]
    79 passed, 7 skipped in 10.20s

### Call 5

Command:
    grep -n -E "Shown at landing|Looks filed" plugins/factory/skills/land/SKILL.md docs/REFERENCE.md | cut -c1-230; grep -n -E "decide D<n>|restart it:|accepted as built|three choices|never answers one|carries it any more|a look as seen" docs/REFERENCE.md plugins/factory/README.md | cut -c1-260
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:92:decisions, `How to recover:` lines, agents' nits to file, `Shown at landing:`, the approver's
    plugins/factory/skills/land/SKILL.md:94:commit carries under `Shown at landing:`, and `Looks filed:`, each look the person answered `file
    docs/REFERENCE.md:2460:  listed under `Looks filed:` at the landing, its question says `its looks filed as shown`, and
    docs/REFERENCE.md:1012:deadline that no stop has recorded yet, and `decide D<n>` for each unticked blocking decision; for
    docs/REFERENCE.md:1013:an ESCALATE at `test`, `decide D<n>`, `confirm N defaults`, `reconsider the
    docs/REFERENCE.md:1016:sentence>`, `restart` or `keep as built`; answered `restart`, the change needs `restart it:
    docs/REFERENCE.md:1018:round), `decide D<n>` for each `look` the approver escalated for (`- ESCALATED: look: <what to
    docs/REFERENCE.md:1022:`accepted as built`, `file it`, recorded `file as seed: <title>` or `file as bug: <severity>:
    docs/REFERENCE.md:1123:stage. Its next step follows what it needs: a decision still to make (`decide D<n>`) is
    docs/REFERENCE.md:2020:the answer before 465), `checked` (words of the person's own), `accepted` (`accepted as built`),
    plugins/factory/README.md:141:  low>: <what breaks>`), with three choices: `accept as built`, `file it` (a seed or a bug the
    plugins/factory/README.md:1215:                                           # no call of autopilot's carries it any more

### Call 6

Command:
    for p in 'Shown at landing:' 'Looks filed:' 'for each `look` the approver escalated for' '`restart it: /sdlc-factory:build NNN`' 'fixed` (`fix: …`)'; do printf '%s ' "$p"; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF -- "$p"; done; for p in 'autopilot never answers one' 'a look as seen' 'three choices: `accept as built`, `file it`'; do printf '%s ' "$p"; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF -- "$p"; done; for p in '`Shown at landing:`, the approver' '`Looks filed:`, each look the person answered'; do printf '%s ' "$p"; tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -cF -- "$p"; done; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF '`accepted` (`accepted as built`), `filed` (`file as …`), `fixed` (`fix: …`)'
Exit: 0
Output:
    Shown at landing: 1
    Looks filed: 1
    for each `look` the approver escalated for 1
    `restart it: /sdlc-factory:build NNN` 1
    fixed` (`fix: …`) 1
    autopilot never answers one 1
    a look as seen 0
    three choices: `accept as built`, `file it` 1
    `Shown at landing:`, the approver 1
    `Looks filed:`, each look the person answered 1
    `accepted` (`accepted as built`), `filed` (`file as …`), `fixed` (`fix: …`)

## Run 2

Session: 927771c4-b6c8-47c1-a71f-ea741e0267ee
Task: land-mend
Replaced: 93e9a903316bfacd

### Call 1

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_decisions.py tests/test_land.py tests/test_board.py tests/test_modules.py -k "shown or look or reconsider or risk or person_step or unbuilt"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...........................................s......s.s.....sss..s........ [ 83%]
    ..............                                                           [100%]
    79 passed, 7 skipped in 8.39s

### Call 2

Command:
    grep -n '^## ' -A6 .sdlc/work/465-escalate-carries-only-choices/checks.md | head -60
Exit: 0
Output:
    13-it (R15).
    14-
    15-```sh
    16-f=plugins/factory/agents/approver.md
    --
    26:## Decide offers choices, never seen
    27-
    28-The decide skill is prose the session follows, so only an edit that takes the choices out, or
    29-puts `seen` back on a look, could fail it (R16).
    30-
    31-```sh
    32-f=plugins/factory/skills/decide/SKILL.md
    --
    43:## The docs say what a look and a shown note are
    44-
    45-The land skill, the reference and the factory's README are prose, so only an edit that takes the
    46-rule out of one could fail it (R17).
    47-
    48-```sh
    49-land=plugins/factory/skills/land/SKILL.md

