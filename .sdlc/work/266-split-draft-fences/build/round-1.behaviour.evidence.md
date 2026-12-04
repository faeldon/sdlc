# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 53004063-0320-4c2a-bcf3-a81097f91139
Task: review

### Call 1

Command:
    cd .sdlc/work/266-split-draft-fences && ls . build; cat intent.md; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null; cat decisions.md 2>/dev/null | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
    69797a0 Close 260-card-stop-one-line
    3e13c7b A board card says in one line what a stop needs, and keeps the raw problems folded
    5e48a3d Close 259-evidence-citable-commands

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/266-split-draft-fences; git status --short; git diff HEAD -- plugins | head -250; cat .sdlc/work/266-split-draft-fences/notes.md | head -40
Exit: 0
Output:
    (`runs/spec-writer.sessions` names them). Both replies wrapped the whole draft in a ` ```markdown `
    fence, opened in the preamble. Then came the fence's closing line, a blank line, a bare `---` and
    the questions.

    `split_draft()` tracked fences only from the frontmatter's closing line on, so it never saw the
    wrapper open. It read the wrapper's closing ` ``` ` as a fence opening, and the separator after it
    sat "inside" that fence. With no cut, the questions and the closing fence merged into the draft
    (240: 338 lines, no questions; 246: 251 lines, no questions). In 246 the draft also held
    ` ```bash ` blocks. Under CommonMark, their bare closing lines would end the wrapper too early, so
    the fix doesn't rely on fence nesting alone.

    The fix (`_wrapped_end()`): when the preamble's last line opens a fence, the draft ends at the
    first line that would close it and whose next non-blank line is a bare `---` (or the reply's end).
    The questions follow that `---`. Run on the two raw replies, it now gives 301 draft lines and 34
    lines of questions for 240, and 239 and 9 for 246.

    ## Follow-ups

    - [ ] The spec-writer's prompt could ask for an unwrapped draft. Both writers wrapped it, and
      240's person had to ask for the fence to go.

### Call 3

Command:
    git diff HEAD -- tests | head -120; uv run --group dev pytest tests/test_factory_agent.py -q -k "split or wrapped or fence" 2>&1 | tail -8
Exit: 0
Output:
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
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........                                                              [100%]
    11 passed, 102 deselected in 0.11s

## Run 2

Session: b182a8fd-2a51-4931-8fab-0d9948fc6fd8
Task: mend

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
    cat .sdlc/work/266-split-draft-fences/intent.md; ls .sdlc/work/266-split-draft-fences; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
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
    build
    intent.md
    notes.md
    reviews
    runs

### Call 3

Command:
    cat .sdlc/work/266-split-draft-fences/notes.md; git diff main...HEAD --stat; git diff main...HEAD -- plugins/factory/scripts/factory.py
Exit: 0
Output:
    (`runs/spec-writer.sessions` names them). Both replies wrapped the whole draft in a ` ```markdown `
    fence, opened in the preamble. Then came the fence's closing line, a blank line, a bare `---` and
    the questions.

    `split_draft()` tracked fences only from the frontmatter's closing line on, so it never saw the
    wrapper open. It read the wrapper's closing ` ``` ` as a fence opening, and the separator after it
    sat "inside" that fence. With no cut, the questions and the closing fence merged into the draft
    (240: 338 lines, no questions; 246: 251 lines, no questions). In 246 the draft also held
    ` ```bash ` blocks. Under CommonMark, their bare closing lines would end the wrapper too early, so
    the fix doesn't rely on fence nesting alone.

    The fix (`_wrapped_end()`): when the preamble's last line opens a fence, the draft ends at the
    first line that would close it and whose next non-blank line is a bare `---` (or the reply's end).
    The questions follow that `---`. Run on the two raw replies, it now gives 301 draft lines and 34
    lines of questions for 240, and 239 and 9 for 246.

    ## Follow-ups

    - [ ] The spec-writer's prompt could ask for an unwrapped draft. Both writers wrapped it, and
      240's person had to ask for the fence to go.

### Call 4

Command:
    git status --short; git log --oneline -3; git diff HEAD --stat
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M tests/test_factory_agent.py
    ?? .sdlc/work/266-split-draft-fences/
    69797a0 Close 260-card-stop-one-line
    3e13c7b A board card says in one line what a stop needs, and keeps the raw problems folded
    5e48a3d Close 259-evidence-citable-commands
     plugins/factory/scripts/factory.py | 35 ++++++++++++++++++++++-
     tests/test_factory_agent.py        | 57 ++++++++++++++++++++++++++++++++++++++
     2 files changed, 91 insertions(+), 1 deletion(-)

### Call 5

Command:
    git diff HEAD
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
    11 passed, 102 deselected in 0.46s

### Call 7

Command:
    git stash list >/dev/null; D=$(mktemp -d); git show HEAD:plugins/factory/scripts/factory.py > $D/old.py; echo $D
Exit: 0
Output:
    <tmp>/tmp.d5hP2SGRaB

