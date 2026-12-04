# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e848721b-aedf-453f-9cc9-8c9a944e3bde
Task: review

### Call 1

Command:
    cd .sdlc/work/254-stopped-run-assumed-decisions && ls; cat intent.md; ls build; cat build/round-1.gate.md | head -30; cat checks.md; cat decisions.md 2>/dev/null | head -30; git log --oneline -3; git diff --stat HEAD~1 | tail -20
Exit: 0
Output:
        ⚠  001-thing/decisions.md has 1 line(s) still open:
             decisions.md:4  D2 (code round 1): assume b
           Answer each: a default the yes confirmed as shown goes in --confirmed; one the person changed, and a blocking line they answered, is ticked with their answer, `- [x] … → decided: <their words>`. Then re-run. Not stamping.
        _______________ test_each_command_sits_beside_its_handler[sdlc] ________________
    [31m[bat error][0m: 'checks.md': No such file or directory (os error 2)
    ada30d5 File 2026-12-04-31
    5b06617 File 2026-12-04-29, 2026-12-04-30
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17
     .sdlc/work/inbox.md        |   9 +++
     AGENTS.md                  |   4 +-
     docs/REFERENCE.md          |  14 +++-
     scripts/factory_records.py |  73 +++++++++++++++++-
     scripts/sdlc.py            | 177 ++++++++++++++++++++++++++++++++++++++-----
     skills/ship/SKILL.md       |  39 +++++-----
     skills/ship/factory.md     |  13 ++--
     tests/test_archive.py      |   8 +-
     tests/test_modules.py      |  21 ++++++
     tests/test_preflight.py    | 184 ++++++++++++++++++++++++++++++++++++++++++++-
     tests/test_skills.py       |  43 +++++++++--
     11 files changed, 522 insertions(+), 63 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/254-stopped-run-assumed-decisions && grep -n "^## Attempt\|^Verdict\|^Exit" .sdlc/work/254-stopped-run-assumed-decisions/build/round-1.gate.md; grep -n "R[0-9]" .sdlc/work/254-stopped-run-assumed-decisions/spec.md | head -30
Exit: 0
Output:
    40:6. **R6.** `preflight --preview` accepts `--changed` too: it is the one flag that is not refused with `--preview`. Each other question-only flag is refused there as it is today. The preview gains an `Assumed decisions:` block, placed aft
    45:7. **R7.** `sdlc.py ship <NNN>` refuses, before writing anything, while `decisions.md` holds an unticked `default` or `blocking` line that `--confirmed` doesn't name, or a garbled open box. The refusal names each such line by its id and
    46:8. **R8.** `sdlc.py ship <NNN> --confirmed D2,D3` refuses, before writing anything, if a named id is neither an open default nor a default already ticked with exactly `DECIDED + CONFIRMED`. Otherwise, after every other refusal has passed
    51:9. **R9.** Every reader of the ledger that this change adds in core uses copies in `factory_records.py` and nothing else. The new copies are `OPTION_RE`, `WHY_RE` and `sub_lines`, taken from `factory.py` under the same names and added to
    52:10. **R10.** A change with no `decisions.md` ships exactly as it does today. Nothing about it changes: its `preflight` parts other than the new empty `decisions` part, its `branches`, its question, its preview (no `Assumed decisions:` bl
    53:11. **R11.** The factory's landing is unchanged. `landing.py` ticks the open defaults before its `sdlc.py ship` call, as it does now, so R7 never refuses it. `tests/test_land.py` and `tests/test_train.py` pass unchanged, with no edit to
    54:12. **R12.** Ship's skill shows and confirms the decisions as these rules say, pinned by `tests/test_skills.py`.
    55:    - **`skills/ship/assumed.md`** has a `## Step 0`, a `## Step 4` and a `## Step 6`. Its `## Step 4` shows each open default with its `- OPTION:` and `- WHY:` lines, the default first. It treats a change the person asks for as an "edit
    59:    `test_ship_s_assumed_branch_confirms_and_changes_by_the_script` fails if `assumed.md` lacks `--changed`, `--confirmed` or the `→ decided:` tick, or if `factory.md` still has the open-defaults paragraph. `test_question_with_every_clau
    70:- `SHIP_BRANCHES` gains `"assumed.md": lambda parts, path: bool(parts["decisions"]["assumed"] or parts["decisions"]["blocking"])`, right after `factory.md`. R2's table tests build `parts` with a `decisions` key, so `PLAIN` in `tests/test
    73:- `ship_question()` gains `assumed: list[str] | None` (the ids of open defaults) and `changed: list[str] | None`, and words R4's clause from them.
    74:- `cmd_ship_question()` reads `open_ledger()` itself and checks `--changed` against it (R5) before wording.
    77:**The preview.** `ship_preview()` gains `assumed: list[dict]` and `changed: set[str]`, and inserts the `Assumed decisions:` block (R6). `cmd_ship_preview()` reads the ledger as the question does.
    80:- After the undone-items refusal, it reads `open_ledger()` and checks two things: every open default or blocking id must be in `confirmed`, and `confirmed` may name only open defaults or defaults already ticked as confirmed. Either faili
    81:- Once the last refusal has passed and before `stamp_shipped`, it rewrites each named open line by line number: `"- [x]" + line[5:].rstrip() + DECIDED + CONFIRMED`. This is the same expression `landing.py` uses, so R8's test compares the
    110:  - the script ticks the confirmed lines (R8);
    111:  - the skill writes a changed one's answer (R12).
    113:  The design keeps the edit narrow. It writes only at ship's Step 6, after the person's yes. It writes only the tick of an open line, in the factory's own format: `factory_records.DECIDED` and `CONFIRMED`, the shape the landing writes,
    114:- **Core's copies live in `factory_records.py` alone, pinned (`tests/test_modules.py`).** `OPTION_RE`, `WHY_RE` and `sub_lines` are added as copies under `factory.py`'s names and listed in `RECORD_NAMES` (R9). `CONFIRMED` and `DECIDED`
    130:- **Treat an open blocking line like a default in ship's question.** A blocking line has no default the build assumed, so there is nothing for a yes to confirm. Answering it inside ship would mean the code may need rebuilding on an answ

### Call 3

Command:
    uv run --group dev pytest -q -n 4 tests/test_preflight.py -k "assumed or ledger or open or changed or decisions" 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    .......................                                                  [100%]
    23 passed in 23.51s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "open_ledger or spec_line_that_fails" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 177 deselected in 3.50s

## Run 2

Session: a1d87e3f-cfba-4755-ac52-fa3d5fad1fd8
Task: mend

### Call 1

Command:
    cat .sdlc/work/254-stopped-run-assumed-decisions/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/254-stopped-run-assumed-decisions/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    ls .sdlc/work/254-stopped-run-assumed-decisions; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
    build
    intent.md
    plan.md
    reviews
    runs
    spec.md

### Call 3

Command:
    cat .sdlc/work/254-stopped-run-assumed-decisions/spec.md | head -120; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1) HEAD | tail -15
Exit: 0
Output:
      - core never runs `factory.py`;
      - the yes never answers a blocking line or a look line.

    ## Contracts touched

    - **`sdlc` only reads a run's files (AGENTS.md, *The factory*): policy edit needed.** The map says core "only reads the files a run leaves in a change's folder", and names the hand gate's ledger line as "the one file core writes for the fac
      - the script ticks the confirmed lines (R8);
      - the skill writes a changed one's answer (R12).

      The design keeps the edit narrow. It writes only at ship's Step 6, after the person's yes. It writes only the tick of an open line, in the factory's own format: `factory_records.DECIDED` and `CONFIRMED`, the shape the landing writes, pinn
    - **Core's copies live in `factory_records.py` alone, pinned (`tests/test_modules.py`).** `OPTION_RE`, `WHY_RE` and `sub_lines` are added as copies under `factory.py`'s names and listed in `RECORD_NAMES` (R9). `CONFIRMED` and `DECIDED` are
    - **Ship's question is worded only by `preflight --question` (`ship_question()`), and its first option is ship's recommendation.** The new clause is the script's, from a ledger it reads itself. `--changed` partitions the open defaults just
    - **Exactly one WAIT; no write before it beyond the named six.** No new write before the WAIT. The ledger edits are Step 6's, after the yes. Side files hold no WAIT and no commit, and `assumed.md` holds no `sdlc.py ship` call of its own: it
    - **Narrow `allowed-tools`, one rule per command.** No new command. `--changed` rides on `preflight *` and `--confirmed` on `ship *`.
    - **`stamp_shipped` edits frontmatter in place.** It is untouched. The ledger tick is its own line-by-line edit and never goes through YAML.
    - **Scripts run on Windows.** The ledger is written with `newline="\n"` and read with `encoding="utf-8"`.
    - **Mechanism vs. judgment.** Which defaults are open, the question, the refusal and the confirmed tick are all the script's. Showing the options, and writing a changed answer in the person's words, are the skill's.
    ada30d5 File 2026-12-04-31
    5b06617 File 2026-12-04-29, 2026-12-04-30
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_preflight.py tests/test_findings.py -k "ledger or ship_branches or ship_question or ship_preview or assumed or changed or without_a_ledger or confirmed" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...............................                                          [100%]
    31 passed, 117 deselected in 10.04s

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py tests/test_skills.py tests/test_modules.py -k "ship_refuses or confirmed or assumed or question_with_every or RECORD or pinned" 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........................................                              [100%]
    43 passed, 833 deselected in 15.59s

### Call 6

Command:
    cat .sdlc/work/254-stopped-run-assumed-decisions/checks.md 2>&1 | head -40
Exit: 0
Output:
    [31m[bat error][0m: '.sdlc/work/254-stopped-run-assumed-decisions/checks.md': No such file or directory (os error 2)

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py preflight 254 --question
Exit: 0
Output:
    Commit this, with .sdlc/work/254-stopped-run-assumed-decisions/ stamped shipped, then update its issue? (yes / edit the message)

