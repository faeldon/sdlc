# Evidence: build/patch-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b19f06f9-6fc4-4f8f-9d0e-76e61d009912
Task: patch

### Call 1

Command:
    ls .sdlc/work/596-marshal-plans-the-train/build/; grep -n "EVIDENCE_MIN" plugins/factory/scripts/train.py | head; for f in .sdlc/work/596-marshal-plans-the-train/build/patch-1*; do echo "== $f"; head -40 "$f"; done
Exit: 0
Output:
    The spec still says "word for word", which whole-line matching satisfies. `spec.md`, `decisions.md` and the decision are untouched.

    ## Tests
    - **New test, `test_fault_evidence_is_a_whole_line_of_its_length`:**
      - The whole line is taken, with or without surrounding spaces.
      - `FAIL` is refused for being too short, even though it is a whole line of the output.
      - A part of a line (`FAIL tests/test_bad.py`) is refused as not a whole line.
      - The same three cases are checked against `_fault_said()`.
    - **Changed test, `test_a_fault_quoting_a_line_not_in_the_red_still_bisects`:** its evidence was `FAIL bb.txt`, 11 characters, which the length check now catches first. I changed it to `FAIL tests/bb.txt` so the test still checks a line mis

    ## Proving the new test can fail
    Each break was made with an Edit, turned the new test red on its assertion, and was put back. Each was run on `test_fault_evidence_is_a_whole_line_of_its_length` alone, which then passed again.
    - `EVIDENCE_MIN = 1`: the test expected `FAIL` to be refused for its length.
    - `_fault_said()`'s length check removed: `said('FAIL')` returned True.
    - `_fault_refusal()` back to a substring test: the partial line was accepted.
    - `_fault_said()` back to a substring test: `said('FAIL tests/test_bad.py')` returned True.

    == .sdlc/work/596-marshal-plans-the-train/build/patch-1.stop.md
    STOP
    WHY: the behaviour reply still won't read after its mend

### Call 2

Command:
    tail -15 .sdlc/work/596-marshal-plans-the-train/build/patch-1.md; cat .sdlc/work/596-marshal-plans-the-train/build/patch-2.ask.md; ls .sdlc/work/596-marshal-plans-the-train/reviews/patch-1/ 2>/dev/null
Exit: 0
Output:
    - BUILT: D3: `_fault_refusal()` and `_fault_said()` match each `EVIDENCE:` line, stripped, against whole stripped lines of the red output (and of the change's own red gates), never as a substring, and refuse one shorter than `EVIDENCE_MIN`

    ## Evidence

    ```
    $ uv run --group dev pytest -q -p no:xdist tests/test_prompts.py tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length tests/test_train.py::test_a_quoted_fault_skips_the_bisect tests/test_train.py::test_a_fault_quoting_a_li
    $ uv run --group dev ruff check .
    $ uv run --group dev ruff format --check .
    $ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 596
    ```
    ANSWER: D3
    BASE-TREE: 08eb3e30fd2ed4893129e10de70a539ba5fa7873
    UNTRACKED: plugins/factory/agents/marshal.md
    UNTRACKED: plugins/factory/prompts/marshal.md
    UNTRACKED: tests/prompts/marshal-fault.txt
    UNTRACKED: tests/prompts/marshal-plan.txt
    behaviour.md
    code.md
    security.md
    test.md

### Call 3

Command:
    for f in .sdlc/work/596-marshal-plans-the-train/reviews/patch-1/*.md; do echo "== $f"; grep -E "^- (CHANGE|VERDICT)|^VERDICT|^- KEPT" "$f" | head -10; done
Exit: 0
Output:
    == .sdlc/work/596-marshal-plans-the-train/reviews/patch-1/behaviour.md
    VERDICT: PASS
    == .sdlc/work/596-marshal-plans-the-train/reviews/patch-1/code.md
    VERDICT: PASS
    == .sdlc/work/596-marshal-plans-the-train/reviews/patch-1/security.md
    VERDICT: PASS
    == .sdlc/work/596-marshal-plans-the-train/reviews/patch-1/test.md
    VERDICT: PASS

### Call 4

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_prompts.py tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length tests/test_train.py::test_a_quoted_fault_skips_the_bisect tests/test_train.py::test_a_fault_quoting_a_line_not_in_the_red_still_bisects tests/test_train.py::test_a_fault_on_a_path_another_live_change_edits_still_bisects tests/test_train.py::test_the_same_evidence_red_after_the_round_bisects
Exit: 0
Output:
    ........................................................................ [ 61%]
    .............................................                            [100%]
    117 passed in 22.48s

### Call 5

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 6

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    527 files already formatted

### Call 7

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 596
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/596-marshal-plans-the-train/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

