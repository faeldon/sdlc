# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3b434fa5-66e5-42c9-9648-35c5ff07d604
Task: land-review

### Call 1

Command:
    git diff 6b415922114cad6c2331dc14a82b861b30f8a37f...HEAD --stat && cat .sdlc/work/271-light-last-round-doc-rework/intent.md && ls .sdlc/work/271-light-last-round-doc-rework .sdlc/work/271-light-last-round-doc-rework/build; cat .sdlc/work/271-light-last-round-doc-rework/build/round-*.gate.md | head -30
Exit: 0
Output:
    Tree: unchanged

    Last 80 lines of its output:

        ........................................................................ [ 12%]
        ........................................................................ [ 14%]
        ........................................................................ [ 15%]
        ........................................................................ [ 17%]
        ........................................................................ [ 18%]
        ........................................................................ [ 20%]
        ........................................................................ [ 22%]
        ........................................................................ [ 23%]
        ........................................................................ [ 25%]
        ........................................................................ [ 26%]
        .........................................................ss............. [ 28%]
        ........................................................................ [ 29%]
        ........................................................................ [ 31%]
        ........................................................................ [ 33%]
        ........................................................................ [ 34%]
        ........................................................................ [ 36%]

### Call 2

Command:
    sed -n 1,115p .sdlc/work/271-light-last-round-doc-rework/spec.md; ls .sdlc/work/271-light-last-round-doc-rework/checks.md 2>&1; git diff 6b415922114cad6c2331dc14a82b861b30f8a37f...HEAD -- plugins/factory/scripts/run_state.py plugins/factory/skills plugins/factory/prompts
Exit: 0
Output:
    +    """The docs round's reading (`factory.docs_round()`) when round `n` is it, else None."""
    +    return docs if docs and docs["built"] and docs["round"] == n else None
    +
    +
     def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
         """The first move the person answered whose requirement still stands unmoved in `spec.md`, as
         `{"decision", "requirement"}` (241 R9), and a problem for each move the spec can't place: a
    diff --git a/plugins/factory/skills/build/SKILL.md b/plugins/factory/skills/build/SKILL.md
    index cfbcb96..1c667e5 100644
    --- a/plugins/factory/skills/build/SKILL.md
    +++ b/plugins/factory/skills/build/SKILL.md
    @@ -324,7 +324,7 @@ what the run does. Its fullest form without a spec draft, each clause there only
     branch's config names what it says (a `[commands] check`, `[review] sensitive` paths, a `[ui]`
     with `serve`, `shoot` and `paths`):

    -> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to <rounds> rounds (or <light reviewers> in up
    +> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to <rounds> rounds (or <light reviewers> in up

     With a spec draft, or `upgraded`, it opens by asking to write the spec and offers `revise a
     requirement` too; with a `restart`, it sends the change back and names the archive and the round.

### Call 3

Command:
    grep -nE "^(GATE|Verdict|## Attempt)" .sdlc/work/271-light-last-round-doc-rework/build/round-1.gate.md; uv run --group dev pytest -q -n auto tests/test_factory_depth.py -k "docs_round or doc_edit or code_edit or never_gets or light_rounds_equal or strays or max_runs or names_the_docs" 2>&1 | tail -5
Exit: 0
Output:
    1:GATE: PASS
    3:## Attempt 1
    5:Verdict: FAIL
    96:## Attempt 2
    98:Verdict: PASS
    bringing up nodes...
    bringing up nodes...

    .................                                                        [100%]
    17 passed in 5.80s

## Run 2

Session: b9f44ba8-379d-4bf6-81b9-0ed9bec3d464
Task: land-mend

### Call 1

Command:
    cat .sdlc/work/271-light-last-round-doc-rework/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/271-light-last-round-doc-rework/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    git diff 6b415922114cad6c2331dc14a82b861b30f8a37f...HEAD --stat
Exit: 0
Output:
     .../271-light-last-round-doc-rework/runs/mended    |    2 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/spec-draft.md                             |  115 ++
     .../runs/spec-questions.md                         |    5 +
     .../runs/spec-writer.sessions                      |    1 +
     .../271-light-last-round-doc-rework/runs/step.md   |    6 +
     .sdlc/work/271-light-last-round-doc-rework/spec.md |  115 ++
     plugins/factory/README.md                          |    8 +-
     plugins/factory/prompts/rework.md                  |    4 +
     plugins/factory/scripts/factory.py                 |  147 +-
     plugins/factory/scripts/run_state.py               |   27 +-
     plugins/factory/skills/build/SKILL.md              |    2 +-
     tests/prompts/rework-docs.txt                      |    6 +
     tests/test_factory_depth.py                        |  221 ++-
     tests/test_prompts.py                              |    4 +
     tests/test_skills.py                               |    3 +-
     37 files changed, 3328 insertions(+), 33 deletions(-)

### Call 3

Command:
    cat .sdlc/work/271-light-last-round-doc-rework/intent.md; ls .sdlc/work/271-light-last-round-doc-rework
Exit: 0
Output:
    - **Moves O6:** a change stops for its person over a judgement, not a word.

    ## Constraints

    - Changes the rounds build's question approves, so Tier 2.
    - `verdicts` decides from the rounds alone: what counts as a doc comes from the paths, never an
      agent's judgement.

    ## Open questions

    - ~~Does build's question name the extra round?~~ Resolved: yes, only where it can happen (spec R11).
    - ~~Is the extra round counted in `max_runs`?~~ Resolved: no; the docs round is offered only when `[light] rounds < rounds`, so `max_runs()` already bounds it (spec R12).
    build
    decision.md
    findings.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

### Call 4

Command:
    uv run --group dev pytest tests/test_factory_depth.py tests/test_prompts.py -q -n auto
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 44%]
    ........................................................................ [ 89%]
    .................                                                        [100%]
    161 passed in 7.52s

### Call 5

Command:
    cat .sdlc/work/271-light-last-round-doc-rework/reviews/round-1/behaviour.md
Exit: 0
Output:
    VERDICT: PASS

    The spec's named test files pass: 895 tests, covering depth, loop, docs, skills, modules and prompts. The factory README's docs-round line (R13) is pinned by `test_readme_names_the_docs_round`, which ran in that set. The repo gate's record

    ## Notes
    - `checks.md` does not exist for this change, so there are no acceptance checks to read.
    - The spec names no end-to-end command beyond a paid factory run, which it says no requirement rests on. I ran the closest path its own tests exercise instead: the named test files above. They cover the `verdicts` flow (rework, gate, review
    - I did not run `factory.py start` on a scratch repo for the question text. `test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full` and the updated question tests cover it.
    - I did not run the gate. Its result is the record in `build/round-1.gate.md`: attempt 1 FAIL, attempt 2 PASS, header `GATE: PASS`.

    ## Evidence
    $ cat .sdlc/work/271-light-last-round-doc-rework/build/round-1.gate.md
    $ uv run --group dev pytest -q -n auto tests/test_factory_depth.py tests/test_factory_loop.py tests/test_factory_docs.py tests/test_skills.py tests/test_modules.py tests/test_prompts.py
    $ ls .sdlc/work/271-light-last-round-doc-rework/

