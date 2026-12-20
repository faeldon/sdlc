# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0df0a856-21f0-427e-acfc-6cce3c921b3e
Task: review

### Call 1

Command:
    cd .sdlc/work/486-spec-writer-reads-the-design-notes && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 416be7fedf8ef6e337481c1498e5fbba1e6a58d2
    Untracked: 1
    Changed: 892c7afee009085f702b60e099f3e2dc10bc02fb1ad9c07e550dfbe3455190e4
    Build: 26260ef63686d8b5
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 236.2
    Waited: 216.9
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
    d7c1e31a File 2026-12-20-27
    1e3c53f0 Update 2026-12-20-26
    2faee325 File 2026-12-20-26; Retire 2026-12-20-20

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/486-spec-writer-reads-the-design-notes && git status --short | head -30; sed -n 80,200p .sdlc/work/486-spec-writer-reads-the-design-notes/spec.md
Exit: 0
Output:
    - **The notes' text in the prompt.** The prompt is `claude -p`'s argument. A pasted document overruns Windows' command-line limit, and the notes would be in every process listing.
    - **The subtraction: a longer intent, or a *Discussion* section in the intent template.** The intent is committed and public and should stay the short record of what the change is for. A template edit is under `[review] irreversible` and re
    - **A `notes` command.** The intent asks for none. `start` gives the path, `Write` writes it, and `open-seed` moves it.
    - **Showing the notes in the dialog's preview.** They can be long and would push the spec's requirements past the 40-line cut. The preview names them, and the skill shows them whole above it.

    ## Verification

    Run on the change, unattended:

    ```sh
    uv run --group dev pytest tests/test_factory_seed.py tests/test_prompts.py -q
    ./check.sh
    ```

    Healthy output:
    - The first command passes, with the new notes tests collected (not zero).
    - `./check.sh` ends green: ruff, the formatter check, pytest across the suite and `claude plugin validate --strict`.
    - `factory.py accept <NNN>` runs `checks.md`'s sections for R13–R16, each exiting 0.

    The person's, since it is a paid run (the process doc's *Checks only a person runs*):

### Call 3

Command:
    uv run --group dev pytest tests/test_factory_seed.py tests/test_prompts.py -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 36%]
    ........................................................................ [ 73%]
    ...................................................                      [100%]
    195 passed in 97.54s (0:01:37)

### Call 4

Command:
    grep -rlE "notes\.md|SEED_NOTES|CHANGE_NOTES" --include=* plugins scripts docs 2>/dev/null | head -20; git diff --stat | tail -12
Exit: 0
Output:
    docs/REFERENCE.md
    plugins/factory/scripts/landing.py
    plugins/factory/prompts/approve.md
    docs/CONTRIBUTING.md
    plugins/factory/skills/spec/SKILL.md
    plugins/factory/skills/land/SKILL.md
    scripts/board.py
    scripts/sdlc.py
    docs/FEATURES.md
     AGENTS.md                             |  12 +-
     plugins/factory/README.md             |   3 +
     plugins/factory/agents/spec-writer.md |  11 ++
     plugins/factory/prompts/spec.md       |   4 +
     plugins/factory/scripts/factory.py    | 130 +++++++++++--
     plugins/factory/skills/build/SKILL.md |  43 ++++-
     plugins/factory/skills/spec/SKILL.md  |  19 +-
     tests/test_factory_decisions.py       |   5 +-
     tests/test_factory_seed.py            | 347 ++++++++++++++++++++++++++++++++++
     tests/test_prompts.py                 |  10 +
     10 files changed, 552 insertions(+), 32 deletions(-)

### Call 5

Command:
    grep -nE "reports/notes|SEED_NOTES|CHANGE_NOTES|seeds/<lead>/notes" plugins/factory/scripts/landing.py plugins/factory/agents/arbiter.md plugins/factory/agents/builder.md plugins/factory/agents/approver.md plugins/factory/prompts/approve.md plugins/factory/skills/land/SKILL.md scripts/*.py | head; grep -n "R12\|no_other\|names_the_notes" tests/test_factory_seed.py | head
Exit: 0
Output:
    138:# ---------------------------------------------------------------- R1, R2, R12: seed
    271:    """R12: `--discard` removes the seed's folder and nothing else; refused once `opened`."""
    301:    assert code == 1 and "lead" in out["refusals"][0], "285 R12: --discard takes the lead alone"
    342:    """285 R1, R12: `factory.py seed` as the skill runs it, through `main()`, takes one id or a
    1812:    """371 R12: `seed`'s output names the open nits on the paths its entries name, the group's own
    2243:# The code that may name the notes (486 R12): the seed and spec code, and its three helpers.
    2251:def test_nothing_else_names_the_notes() -> None:
    2252:    """486 R12: no prompt file but the spec's, no core script (the board, the factory records and

### Call 6

Command:
    f=plugins/factory/skills/build/SKILL.md; t=$(tr -s '[:space:]' ' ' < "$f"); for s in 'When the seed was designed in discussion with the person beyond what its register entry says, also `Write` `<folder>/notes.md`, before S3 and S4, in prose' 'A seed with nothing discussed has none.' '`edit the intent` may correct the notes too' '; the design notes were corrected: <what changed>`' '`intent.md`, `<folder>/notes.md` and `<folder>/decisions.md` are the only files this session writes before the yes'; do printf '%s' "$t" | grep -qF -- "$s" && echo ok || echo MISSING "$s"; done
Exit: 0
Output:
    ok
    ok
    ok
    ok
    ok

### Call 7

Command:
    grep -c "notes.path" plugins/factory/skills/build/SKILL.md plugins/factory/skills/spec/SKILL.md; grep -n "^tools:" plugins/factory/agents/spec-writer.md; grep -n -i "notes" plugins/factory/agents/spec-writer.md plugins/factory/README.md | head -20; grep -n "notes" AGENTS.md | head
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:2
    plugins/factory/skills/spec/SKILL.md:1
    5:tools: Read, Grep, Glob
    plugins/factory/agents/spec-writer.md:24:   When the prompt points to design notes, read them next, as they stand now: the supervisor's
    plugins/factory/agents/spec-writer.md:61:- **Design notes.** Account for each decision in the notes: it becomes a requirement, goes under
    plugins/factory/agents/spec-writer.md:63:  in the questions instead of passing silently. Where the notes and the intent disagree, the intent
    plugins/factory/agents/spec-writer.md:66:  notes never are. An image or file they name that you can't read, name in your questions as
    plugins/factory/README.md:252:  config of its own that sets what a close runs, undone notes, nits to file, a
    plugins/factory/README.md:443:  build: `agent` notes its reply in `runs/unrun`, `verdicts` never counts it, and its mend (then
    plugins/factory/README.md:578:  touch as `- PREEXISTING:`, carried to `notes.md` for ship, never reworked here. A finding may
    plugins/factory/README.md:581:  reviewers list their nits as `- NIT:` lines under `## Notes`, never verified, each weighed
    plugins/factory/README.md:584:  of its own), an `L` or a `high` value is carried to `notes.md`, and an unweighed nit is only
    plugins/factory/README.md:1046:  notes.md                      - [ ] lines for what the last round still kept, and pre-existing ones
    plugins/factory/README.md:1124:  notes.md                      the supervisor's design notes of the discussion, when there was
    plugins/factory/README.md:1126:                                worktree's ignored .sdlc/reports/notes.md, never committed
    plugins/factory/README.md:1329:notes landed as its call. A look and a reconsider line are yours alone: autopilot never answers
    129:design notes of the discussion it was designed in (`notes.md`, never committed: `open-seed` moves
    130:them to the worktree's ignored `.sdlc/reports/notes.md`, 486), a Tier 2's spec (the
    133:command until `open-seed` runs after the yes, refusing a draft, the notes, group or setup command

