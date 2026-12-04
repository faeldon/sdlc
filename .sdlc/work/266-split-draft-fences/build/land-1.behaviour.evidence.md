# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0feaac2e-5457-440a-951f-228d92868c93
Task: land-review

### Call 1

Command:
    cat .sdlc/work/266-split-draft-fences/intent.md; ls .sdlc/work/266-split-draft-fences .sdlc/work/266-split-draft-fences/build; git diff --stat d14f6f69f87c26236801cf061e86318b85669c22...HEAD
Exit: 0
Output:
     .sdlc/work/266-split-draft-fences/entries.md       |   7 +
     .sdlc/work/266-split-draft-fences/findings.md      |  28 ++
     .sdlc/work/266-split-draft-fences/intent.md        |  53 +++
     .sdlc/work/266-split-draft-fences/notes.md         |  26 ++
     .../reviews/round-1/behaviour.md                   |  19 +
     .../266-split-draft-fences/reviews/round-1/code.md |  10 +
     .../266-split-draft-fences/reviews/round-1/docs.md |   7 +
     .../266-split-draft-fences/runs/approver.sessions  |   1 +
     .../266-split-draft-fences/runs/builder.sessions   |   1 +
     .sdlc/work/266-split-draft-fences/runs/costs.jsonl |   7 +
     .../work/266-split-draft-fences/runs/land-step.md  |   7 +
     .../266-split-draft-fences/runs/land-times.jsonl   |   1 +
     .sdlc/work/266-split-draft-fences/runs/mended      |   2 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .sdlc/work/266-split-draft-fences/runs/step.md     |   6 +
     plugins/factory/scripts/factory.py                 |  35 +-
     tests/test_factory_agent.py                        |  57 +++
     25 files changed, 1096 insertions(+), 1 deletion(-)

### Call 2

Command:
    git diff d14f6f69f87c26236801cf061e86318b85669c22...HEAD -- plugins/factory/scripts/factory.py tests/test_factory_agent.py; cat .sdlc/work/266-split-draft-fences/notes.md; head -20 .sdlc/work/266-split-draft-fences/build/round-1.gate.md
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 38552598372fdb5e
    Exit: 0
    Seconds: 343.2
    Waited: 1553.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release

### Call 3

Command:
    uv run --group dev pytest tests/test_factory_agent.py -q -k "split_draft" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed, 102 deselected in 0.16s

## Run 2

Session: 04f8fc7a-35cc-40f8-bdc6-b72c42538782
Task: land-mend

### Call 1

Command:
    cat .sdlc/work/266-split-draft-fences/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/266-split-draft-fences/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cat .sdlc/work/266-split-draft-fences/intent.md
Exit: 0
Output:
    - A reply shaped like either one splits into the draft and the questions its author meant.
    - A test built from each shape fails before the fix and passes after.
    - **Moves O6:** a spec draft reaches its person whole, without a recheck run.

    ## Approach

    - Rebuild each reply from its recorded draft and questions, and run `split_draft()` on it.
    - Fix the split for the shape that breaks it: a `---` in the questions (a rule, not the closing),
      an unclosed fence, or a `~~~` fence, whichever the replies show.
    - Tests in `tests/test_factory*.py`, one per shape found.

    ## Constraints

    - The draft stays the reply's own characters: nothing is re-joined (the function's contract).
    - A `---` inside a fence is still the draft's text.

    ## Open questions

    - If the recorded files don't reproduce it (they hold the split's output, not the raw reply),
      is the spec-writer's session transcript the source, or is a test from the likely shapes enough?

### Call 3

Command:
    ls .sdlc/work/266-split-draft-fences .sdlc/work/266-split-draft-fences/build
Exit: 0
Output:
    .sdlc/work/266-split-draft-fences:
    build
    decision.md
    entries.md
    findings.md
    intent.md
    notes.md
    reviews
    runs

    .sdlc/work/266-split-draft-fences/build:
    land-1.behaviour.evidence.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 4

Command:
    git diff --stat d14f6f69f87c26236801cf061e86318b85669c22...HEAD
Exit: 0
Output:
     .sdlc/work/266-split-draft-fences/entries.md       |   7 +
     .sdlc/work/266-split-draft-fences/findings.md      |  28 ++
     .sdlc/work/266-split-draft-fences/intent.md        |  53 +++
     .sdlc/work/266-split-draft-fences/notes.md         |  26 ++
     .../reviews/round-1/behaviour.md                   |  19 +
     .../266-split-draft-fences/reviews/round-1/code.md |  10 +
     .../266-split-draft-fences/reviews/round-1/docs.md |   7 +
     .../266-split-draft-fences/runs/approver.sessions  |   1 +
     .../266-split-draft-fences/runs/builder.sessions   |   1 +
     .sdlc/work/266-split-draft-fences/runs/costs.jsonl |   7 +
     .../work/266-split-draft-fences/runs/land-step.md  |   7 +
     .../266-split-draft-fences/runs/land-times.jsonl   |   1 +
     .sdlc/work/266-split-draft-fences/runs/mended      |   2 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .sdlc/work/266-split-draft-fences/runs/step.md     |   6 +
     plugins/factory/scripts/factory.py                 |  35 +-
     tests/test_factory_agent.py                        |  57 +++
     25 files changed, 1096 insertions(+), 1 deletion(-)

### Call 5

Command:
    git diff d14f6f69f87c26236801cf061e86318b85669c22...HEAD -- plugins/factory/scripts/factory.py tests/test_factory_agent.py
Exit: 0
Output:
    +        (
    +            "~~~~\n" + NESTED_DRAFT + "~~~~\n",
    +            ("~~~~", NESTED_DRAFT, None),
    +        ),
    +        (
    +            "```markdown\n---\nid: 1\n---\nbody\n---\nq\n",
    +            ("```markdown", "---\nid: 1\n---\nbody\n", "q\n"),
    +        ),
    +    ],
    +    ids=["wrapped-no-questions", "wrapper-never-closed"],
    +)
    +def test_split_draft_wrapped_edges(reply, expected) -> None:
    +    """266: a wrapper with nothing after it leaves no questions; one never closed is read as if
    +    there were none."""
    +    assert factory.split_draft(reply) == expected
    +
    +
     def test_the_spec_draft_is_written_whole_to_runs(tmp_path, capsys, claude, monkeypatch) -> None:
         """105 R1: the draft and its questions go to `runs/`, byte for byte; spec.md is untouched and
         the JSON names the files, never carrying the draft itself."""

### Call 6

Command:
    uv run --group dev pytest tests/test_factory_agent.py -q -k split_draft
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed, 102 deselected in 0.04s

