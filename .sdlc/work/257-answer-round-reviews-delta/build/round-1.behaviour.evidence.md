# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 19db0da0-5ab0-44bb-9e50-6057713391a6
Task: review

### Call 1

Command:
    cd .sdlc/work/257-answer-round-reviews-delta && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git log --oneline -3; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -15
Exit: 0
Output:
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    ada30d5 File 2026-12-04-31
    5b06617 File 2026-12-04-29, 2026-12-04-30
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17
     plugins/factory/README.md            |  13 +++
     plugins/factory/prompts/review.md    |   4 +
     plugins/factory/scripts/factory.py   | 193 +++++++++++++++++++++++++++++++--
     plugins/factory/scripts/run_state.py |  43 ++++----
     tests/factory_helpers.py             |  35 ++++++
     tests/test_evidence_record.py        |  18 +++-
     tests/test_factory_agent.py          | 126 ++++++++++++++++++++++
     tests/test_factory_depth.py          |  16 +++
     tests/test_factory_loop.py           | 200 +++++++++++++++++++++++++++++++++++
     tests/test_modules.py                |   1 -
     tests/test_prompts.py                |  13 +++
     11 files changed, 628 insertions(+), 34 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/257-answer-round-reviews-delta && sed -n 80,140p .sdlc/work/257-answer-round-reviews-delta/spec.md; uv run --group dev pytest -q tests/test_factory_loop.py tests/test_factory_agent.py tests/test_prompts.py -k "answer or narrow or decided or restart" 2>&1 | tail -8
Exit: 0
Output:
    No agent decides any of it. The builder's reply text can't forge it: the record is a separate file
    whose hash must be in the ledger in the git common dir, and a builder that edits it in the
    worktree only makes it unvouched, which reads as the full list (R4).

    **Writing the record (`cmd_agent`, task `decided`).** `_task_prompt()` already decides
    `append = target.is_file() and built == reviewed + 1`. After the reply is written to the target:
    - With `append` false (the file was created), write the record with this one id.
    - With `append` true, and the existing record both `vouched()` and matching the report's hash
      before the append, rewrite it with the new id added.
    - Otherwise write nothing.

    The script reads the report's hash before the append, so `cmd_agent` takes it just before
    `target.write_text`. The record is written through a new helper `answered_path(folder, n)` and a
    writer that calls `_vouch()` first, then `write_text(..., newline="\n")`, as the gate record does.
    If `_vouch()` raises OSError, no record is written, the round reads full, and the reply still
    stands. A failed session writes neither reply nor record, as today.

    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..................................................................       [100%]
    66 passed, 245 deselected in 49.77s

## Run 2

Session: 39613d4a-e880-45d8-9423-60d9dc51c410
Task: mend

### Call 1

Command:
    cat .sdlc/work/257-answer-round-reviews-delta/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/257-answer-round-reviews-delta/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    ls .sdlc/work/257-answer-round-reviews-delta .sdlc/work/257-answer-round-reviews-delta/build; git log --oneline -3; git diff --stat HEAD~1
Exit: 0
Output:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    ada30d5 File 2026-12-04-31
    5b06617 File 2026-12-04-29, 2026-12-04-30
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17
     .sdlc/work/inbox.md                  |   9 ++
     plugins/factory/README.md            |  13 +++
     plugins/factory/prompts/review.md    |   4 +
     plugins/factory/scripts/factory.py   | 193 +++++++++++++++++++++++++++++++--
     plugins/factory/scripts/run_state.py |  43 ++++----
     tests/factory_helpers.py             |  35 ++++++
     tests/test_evidence_record.py        |  18 +++-
     tests/test_factory_agent.py          | 126 ++++++++++++++++++++++
     tests/test_factory_depth.py          |  16 +++
     tests/test_factory_loop.py           | 200 +++++++++++++++++++++++++++++++++++
     tests/test_modules.py                |   1 -
     tests/test_prompts.py                |  13 +++
     12 files changed, 637 insertions(+), 34 deletions(-)

### Call 3

Command:
    git status --short | head; git diff HEAD --stat | tail -3; ls .sdlc/work/257-answer-round-reviews-delta/checks.md
Exit: 1
Output:
     M plugins/factory/README.md
     M plugins/factory/prompts/review.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     M tests/factory_helpers.py
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_modules.py
     tests/test_modules.py                |   1 -
     tests/test_prompts.py                |  13 +++
     11 files changed, 628 insertions(+), 34 deletions(-)
    ls: .sdlc/work/257-answer-round-reviews-delta/checks.md: No such file or directory

### Call 4

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py tests/test_factory_agent.py tests/test_factory_depth.py tests/test_evidence_record.py tests/test_modules.py tests/test_prompts.py -n auto
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 15%]
    ........................................................................ [ 31%]
    ........................................................................ [ 46%]
    ........................................................................ [ 62%]
    ........................................................................ [ 78%]
    ........................................................................ [ 93%]
    .............................                                            [100%]
    461 passed in 38.80s

