# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f15ed3b7-a8cd-45b1-b1b2-f649dcd74436
Task: land-review

### Call 1

Command:
    cd .sdlc/work/486-spec-writer-reads-the-design-notes && ls; cat intent.md | head -60; cat spec.md 2>/dev/null | head -80; git diff 78020df2823b4fb8027b7d338c40d5652a895581...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    6 +
     .../runs/spec-draft.md                             |  205 ++
     .../runs/spec-questions.md                         |   17 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../486-spec-writer-reads-the-design-notes/spec.md |  205 ++
     AGENTS.md                                          |   12 +-
     plugins/factory/README.md                          |    3 +
     plugins/factory/agents/spec-writer.md              |   11 +
     plugins/factory/prompts/spec.md                    |    4 +
     plugins/factory/scripts/factory.py                 |  130 +-
     plugins/factory/skills/build/SKILL.md              |   43 +-
     plugins/factory/skills/spec/SKILL.md               |   19 +-
     tests/prompts/spec-notes.txt                       |    1 +
     tests/test_factory_decisions.py                    |    5 +-
     tests/test_factory_seed.py                         |  347 ++++
     tests/test_prompts.py                              |   10 +
     45 files changed, 4097 insertions(+), 32 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/486-spec-writer-reads-the-design-notes && cat .sdlc/work/486-*/checks.md; cat .sdlc/work/486-*/build/round-1.gate.md | head -20; cat .sdlc/work/486-*/reviews/round-1/behaviour.md
Exit: 0
Output:
    I found no failures. The factory's gate was green and the 195 targeted tests passed.

    ## Notes
    - **End-to-end path:** the spec's Verification is `pytest tests/test_factory_seed.py tests/test_prompts.py`, then `./check.sh`. The first command passed with the new notes tests collected. The gate record for round 1 (`build/round-1.gate.md
    - **R12 (nothing else names the notes):** `tests/test_factory_seed.py::test_nothing_else_names_the_notes` is in the passing set. A separate grep found no `reports/notes`, `SEED_NOTES` or `CHANGE_NOTES` in `landing.py`, the other agents, `ap
    - **`checks.md`, read but not run:**
      - **R13 (build skill's seed steps):** I expect it to pass. I wrongly ran a grep copied from this section, a few phrases against the build skill, and all of them matched. I don't cite it as evidence.
      - **R14 (build and spec skills, Step 1):** I expect it to pass. Both skills name `notes.path`, and the build skill names it twice. I didn't check the other phrases.
      - **R15 (spec-writer agent):** I expect it to pass. `tools: Read, Grep, Glob` is unchanged, and the brief has the "read them next, as they stand now" and "Design notes" paragraphs, including the intent-wins, no-outside-paths and unread-fi
      - **R16 (README, AGENTS.md and docstrings):** I expect it to pass.
        - The README lines 1124–1126 and the AGENTS.md lines 129–130 carry the notes wording.
        - I didn't confirm the exact phrasing after whitespace squeeze or the four docstrings, but the diff touches those functions.
    - Nothing was left unrun that my verdict rests on.

    ## Evidence
    ```
    $ uv run --group dev pytest tests/test_factory_seed.py tests/test_prompts.py -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
    $ grep -nE "reports/notes|SEED_NOTES|CHANGE_NOTES|seeds/<lead>/notes" plugins/factory/scripts/landing.py plugins/factory/agents/arbiter.md plugins/factory/agents/builder.md plugins/factory/agents/approver.md plugins/factory/prompts/approve.
    $ grep -c "notes.path" plugins/factory/skills/build/SKILL.md plugins/factory/skills/spec/SKILL.md; grep -n "^tools:" plugins/factory/agents/spec-writer.md; grep -n -i "notes" plugins/factory/agents/spec-writer.md plugins/factory/README.md |
    ```

### Call 3

Command:
    uv run --group dev pytest tests/test_factory_seed.py tests/test_prompts.py -q -n "${SDLC_CPUS:-2}"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 36%]
    ........................................................................ [ 73%]
    ...................................................                      [100%]
    195 passed in 130.33s (0:02:10)

### Call 4

Command:
    for f in plugins/factory/skills/build/SKILL.md plugins/factory/skills/spec/SKILL.md; do echo == $f; tr -s '[:space:]' ' ' < $f | grep -oE "(Show them in the same turn|after .fresh. and before the spec-writer starts|designed in discussion[^.]{0,120}|named write before this skill's WAIT[^.]{0,120}|show the notes' path and line count[^.]{0,40}|kept, ignored, in the change's worktree[^.]{0,40})"; done; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -oE "notes.md the supervisor's design notes[^.]{0,200}"; tr -s '[:space:]' ' ' < AGENTS.md | grep -oE "the supervisor's design notes of the discussion[^)]{0,80}"; for n in cmd_seed_start cmd_start _shown_refusals cmd_open_seed; do python3 -c "
    import ast,sys
    t=ast.parse(open('plugins/factory/scripts/factory.py').read())
    print('$n', any(isinstance(x,ast.FunctionDef) and x.name=='$n' and 'notes' in (ast.get_docstring(x) or '') for x in t.body))"; done
Exit: 0
Output:
    designed in discussion with the person beyond what its intent says, `Write` the notes to `start`'s `notes
    after `fresh` and before the spec-writer starts
    Show them in the same turn
    kept, ignored, in the change's worktree for its later spec runs (a revision, a
    named write before this skill's WAIT, by a named exception to confirm-before-writing, as the `decisions
    show the notes' path and line count beside the draft at the WAIT
    designed in discussion with the person beyond what its register entry says, also `Write` `<folder>/notes
    == plugins/factory/skills/spec/SKILL.md
    designed in discussion with the person beyond what its intent says, `Write` the notes to `start`'s `notes
    after `fresh` and before the spec-writer starts
    Show them in the same turn
    kept, ignored, in the change's worktree for its later spec runs (a revision, a
    named write before this skill's WAIT, by a named exception to confirm-before-writing, as the `decisions
    show the notes' path and line count beside the draft at the WAIT; or `probl
    notes.md the supervisor's design notes of the discussion, when there was one, read by the spec-writer; open-seed moves them to the worktree's ignored
    the supervisor's design notes of the discussion it was designed in (`notes.md`, never committed: `open-seed` moves them to the
    cmd_seed_start True
    cmd_start True
    _shown_refusals True
    cmd_open_seed True

