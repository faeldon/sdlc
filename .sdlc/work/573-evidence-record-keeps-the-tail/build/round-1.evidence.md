# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 047077f6-ee1d-4a55-bbf2-3a2322291460
Task: build

### Call 1

Command:
    ls .sdlc/work/573-evidence-record-keeps-the-tail && cat .sdlc/work/573-evidence-record-keeps-the-tail/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - Does the fact reach the motive? A builder pipes to keep its own view short, and the record's tail
      doesn't shorten that; the `pipefail` half does, which is why it is said too. The next
      retrospective's pipe refusals say whether it worked; if `factory.py check` citations still fail,
      the fallback in the notes (the judge reading `check`'s exit from 559's ledger row) is the next
      step.

    ## Approach

    Rewrite the paragraph's second sentence in `builder.md` and `resolver.md` alike, e.g.: "The script
    reads each exit from your session, and its record keeps each command's exit and last 20 lines of
    output, so a `| tail` or `| head` adds nothing to your evidence; behind a pipe the exit is the last
    stage's, unless `set -o pipefail` is on in the same call, and before a `;` it can't be read." Update
    `CITES_GREEN` in `tests/test_evidence_record.py` to the new paragraph, and check the wording against
    `EVIDENCE_TAIL` and `_pipefail()` as they stand.
    ?? .sdlc/work/573-evidence-record-keeps-the-tail/
    f53783c5 File 2026-12-25-18
    8d11c8b1 File 2026-12-25-17
    1a26bf2f File 2026-12-25-16

### Call 2

Command:
    grep -n "CITES_GREEN" -A15 tests/test_evidence_record.py | head -60; grep -n "EVIDENCE_TAIL\|def _pipefail" -A3 plugins/factory/scripts/evidence.py plugins/factory/scripts/factory.py | head -40; grep -n "reads each exit" -B3 -A3 plugins/factory/agents/*.md
Exit: 0
Output:
    plugins/factory/scripts/evidence.py-393-            output.pop(0)
    --
    plugins/factory/scripts/evidence.py:843:def _pipefail(parts: list[tuple[str, str]], before: int) -> bool:
    plugins/factory/scripts/evidence.py-844-    """Whether `set -o pipefail` (`-euo pipefail` and the like) is on for part `before` of a
    plugins/factory/scripts/evidence.py-845-    call (263): set by a part ahead of it that runs whatever came before (every separator up to
    plugins/factory/scripts/evidence.py-846-    it `;`, or none) and isn't piped itself, and not turned off (`+o pipefail`) since."""
    plugins/factory/agents/builder.md-329-```
    plugins/factory/agents/builder.md-330-
    plugins/factory/agents/builder.md-331-**End it with `## Evidence`:** cite each command your claims rest on, as `$ <command>`, and cite a
    plugins/factory/agents/builder.md:332:green run. The script reads each exit from your session; behind a pipe or before a `;` it can't. A
    plugins/factory/agents/builder.md-333-check whose success is a non-zero exit is cited negated: `! git grep -n "<old name>" -- docs`.
    plugins/factory/agents/builder.md-334-
    plugins/factory/agents/builder.md-335-````
    plugins/factory/agents/resolver.md-70-you noticed and left alone.
    plugins/factory/agents/resolver.md-71-
    plugins/factory/agents/resolver.md-72-**End it with `## Evidence`:** cite each command your claims rest on, as `$ <command>`, and cite a
    plugins/factory/agents/resolver.md:73:green run. The script reads each exit from your session; behind a pipe or before a `;` it can't. A
    plugins/factory/agents/resolver.md-74-check whose success is a non-zero exit is cited negated: `! git grep -n "<old name>" -- docs`.
    plugins/factory/agents/resolver.md-75-
    plugins/factory/agents/resolver.md-76-````

### Call 3

Command:
    sed -n 835,880p plugins/factory/scripts/evidence.py; grep -n "SHAPE_PIPE\|SHAPE_CHAIN\|SHAPE_" plugins/factory/scripts/evidence.py | head -30
Exit: 0
Output:
        """Part `i`'s own exit, when a call of `parts` that exited `exit` tells it (249): the last
        stage of the last command, that command after a `;` or first, has the call's exit; the last
        stage of any command in the `&&` run after the last `;` or `||` exited 0 when the call did.
        Under `set -o pipefail` (`_pipefail()`, 263), every stage of a pipeline is read as its last,
        but for a `negated` citation's earlier stage a non-zero exit, which a later stage may have
        given (300). None for any other part: a pipeline's earlier stage, or a command whose exit was
        masked."""
        seps = [sep for sep, _ in parts]
    1260:SHAPE_INSIDE = "inside"
    1261:SHAPE_PIPE = "pipe"
    1262:SHAPE_CHAIN = "chain"
    1263:SHAPE_CD = "cd"
    1264:SHAPE_ALIKE = "alike"
    1265:SHAPE_UNSEEN = "unseen"
    1280:        return SHAPE_INSIDE
    1287:            return SHAPE_PIPE
    1290:            return SHAPE_CHAIN
    1293:        return SHAPE_CD
    1295:        return SHAPE_ALIKE
    1296:    return SHAPE_UNSEEN

### Call 4

Command:
    sed -n 855,866p tests/test_evidence_record.py; ls .sdlc/templates 2>/dev/null; ls templates | head -30
Exit: 0
Output:
    def test_the_evidence_prompts_ask_for_citations() -> None:
        """R12, 550 R15, 563: the builder and the resolver are asked to cite each command their claims
        rest on, a green run of it, and told no more of how to run or word one: the script matches a
        citation by what ran. The behaviour check is asked for prose, with no citation syntax: its
        record alone is judged."""
        for name in ("builder.md", "resolver.md"):
            text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
            assert CITES_GREEN in text, name
        text = " ".join((AGENTS / "reviewer-behaviour.md").read_text(encoding="utf-8").split())
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md

### Call 5

Command:
    sed -n 1,60p tests/test_evidence_record.py | grep -n "import\|load\|evidence\|^[A-Z]" ; cat templates/plan.md
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 6

Command:
    grep -n "EVIDENCE_TAIL" tests/*.py plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    tests/test_evidence_record.py:306:    `EVIDENCE_TAIL` lines, each at `EVIDENCE_WIDTH` characters."""
    tests/test_evidence_record.py:325:    assert len(tail) == factory.evidence.EVIDENCE_TAIL == 20
    tests/test_modules.py:332:    "EVIDENCE_TAIL", "EVIDENCE_WIDTH", "EVIDENCE_INDENT", "EVIDENCE_NOTE",

### Call 7

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations 2>&1 | tail -5
Exit: 75
Output:
    573-evidence-record-keeps-the-tail: the machine's slots stayed short for 303s, so the command didn't run

### Call 8

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
Exit: 75
Output:
    573-evidence-record-keeps-the-tail: the machine's slots stayed short for 303s, so the command didn't run

### Call 9

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
Exit: 1
Output:
    _________________ test_the_evidence_prompts_ask_for_citations __________________

        @pytest.mark.portable
        def test_the_evidence_prompts_ask_for_citations() -> None:
            """R12, 550 R15, 563: the builder and the resolver are asked to cite each command their claims
            rest on, a green run of it, and told no more of how to run or word one: the script matches a
            citation by what ran. The behaviour check is asked for prose, with no citation syntax: its
            record alone is judged. 573: they are told the record keeps each command's exit and its
            output's last `EVIDENCE_TAIL` lines, and how a pipeline's exit is read (`_pipefail()`)."""
            assert f"the last {factory.evidence.EVIDENCE_TAIL} lines of its output" in CITES_GREEN
            for name in ("builder.md", "resolver.md"):
                text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
    >           assert CITES_GREEN in text, name
    E           AssertionError: builder.md
    E           assert '**End it with `## Evidence`:** cite each command your claims rest on, as `$ <command>`, and cite a green run. The scr...;` it can\'t be read. A check whose success is a non-zero exit is cited negated: `! git grep -n "<ol

    tests/test_evidence_record.py:869: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
    1 failed in 0.97s

### Call 10

Command:
    sed -n 331,333p plugins/factory/agents/builder.md >/dev/null; echo ok
Exit: 0
Output:
    ok

### Call 11

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.13s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations 2>&1 | grep -E "AssertionError|passed|failed"
Exit: 0
Output:
    E           AssertionError: resolver.md
    tests/test_evidence_record.py:869: AssertionError
    1 failed in 0.13s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations 2>&1 | grep -E "^E|passed|failed"
Exit: 0
Output:
    E       assert 'the last 30 lines of its output' in '**End it with `## Evidence`:** cite each command your claims rest on, as `$ <command>`, and cite a green run. The scr...;` it can\'t be read. A check whose success is a non-zero exit is c
    1 failed in 0.10s

### Call 14

Command:
    git status --short && git diff --stat
Exit: 0
Output:
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/resolver.md
     M tests/test_evidence_record.py
    ?? .sdlc/work/573-evidence-record-keeps-the-tail/
     plugins/factory/agents/builder.md  |  7 +++++--
     plugins/factory/agents/resolver.md |  7 +++++--
     tests/test_evidence_record.py      | 12 ++++++++----
     3 files changed, 18 insertions(+), 8 deletions(-)

### Call 15

Command:
    git grep -n "behind a pipe" ; git grep -ln "builder.md\|resolver.md" -- tests
Exit: 0
Output:
    plugins/factory/agents/builder.md:334:hides the exit: behind a pipe the exit is the last stage's, unless `set -o pipefail` is on earlier
    plugins/factory/agents/resolver.md:75:hides the exit: behind a pipe the exit is the last stage's, unless `set -o pipefail` is on earlier
    tests/test_evidence_record.py:847:    "your evidence and hides the exit: behind a pipe the exit is the last stage's, unless `set -o "
    tests/test_autopilot.py
    tests/test_defaults.py
    tests/test_evidence_record.py
    tests/test_factory_decisions.py
    tests/test_factory_depth.py
    tests/test_factory_docs.py
    tests/test_factory_loop.py
    tests/test_factory_seed.py
    tests/test_land.py
    tests/test_skills.py

### Call 16

Command:
    uv run --group dev ruff check tests/test_evidence_record.py && uv run --group dev ruff format --check tests/test_evidence_record.py
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
       --> tests/test_evidence_record.py:849:5
        |
    848 |     "pipefail` is on earlier in the same call, and before a `;` it can't be read. A check whose "
        -     "success is a non-zero exit is cited negated: `! git grep -n \"<old name>\" -- docs`."
    849 +     'success is a non-zero exit is cited negated: `! git grep -n "<old name>" -- docs`.'
    850 | )
        |

    1 file would be reformatted

### Call 17

Command:
    uv run --group dev ruff format --check tests/test_evidence_record.py && uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
Exit: 0
Output:
    1 file already formatted
    .                                                                        [100%]
    1 passed in 0.24s

### Call 18

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 573
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/573-evidence-record-keeps-the-tail/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: 047077f6-ee1d-4a55-bbf2-3a2322291460
Task: mend
Replaced: 24e6a8959c9285bd

### Call 1

Command:
    uv run --group dev ruff check tests/test_evidence_record.py
Exit: 0
Output:
    All checks passed!

### Call 2

Command:
    git grep -n "behind a pipe"
Exit: 0
Output:
    plugins/factory/agents/builder.md:334:hides the exit: behind a pipe the exit is the last stage's, unless `set -o pipefail` is on earlier
    plugins/factory/agents/resolver.md:75:hides the exit: behind a pipe the exit is the last stage's, unless `set -o pipefail` is on earlier
    tests/test_evidence_record.py:847:    "your evidence and hides the exit: behind a pipe the exit is the last stage's, unless `set -o "

