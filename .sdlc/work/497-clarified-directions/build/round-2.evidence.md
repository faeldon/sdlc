# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f604ba22-70a5-4f2e-84cd-020642a133d7
Task: rework

### Call 1

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k test_tell_answers_a_finding_with_a_clarified_text
Exit: 1
Output:
            _tell(root, CLARIFIED)
            _tell_from(root, SAID)
            code, out = _run(capsys, factory.cmd_tell, root, "008", "D1", True)
            assert code == 0 and (out["words"], out["clarified_from"]) == (CLARIFIED, SAID), out
            lines = ledger.read_text(encoding="utf-8").splitlines()
            assert lines[2] == (
                "- [x] D1 (code round 1, finding): The list view also needs the archive page."
                f" → decided: {CLARIFIED}"
            )  # fmt: skip
            assert lines[7] == "  - RISK: low: the archive page", lines
    >       assert lines[8] == f"  - CLARIFIED FROM: {SAID}", lines
    E       AssertionError: ['# Decisions', '', "- [x] D1 (code round 1, finding): The list view also needs the archive page. → decided: List the ... OPTION: add it — one more view', '  - OPTION: leave it — the old page stays', '  - WHY: the sp
    E       assert '' == '  - CLARIFIE...I showed you.'
    E
    E         -   - CLARIFIED FROM: Flip it like the one I showed you.

    tests/test_factory_decisions.py:2986: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_tell_answers_a_finding_with_a_clarified_text[blank line]
    1 failed, 1 passed, 198 deselected in 0.44s

### Call 2

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k test_tell_answers_a_finding_with_a_clarified_text
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 198 deselected in 0.33s

### Call 3

Command:
    sed -n 904,913p docs/REFERENCE.md; sed -n 2476,2481p docs/REFERENCE.md
Exit: 0
Output:
    the change took the issue on, and sends one that left the line back to triage, with a comment saying
    so, unless another record holds it now.

    **Your instructions.** With `sdlc-factory`'s supervisor ledger holding open lines, `sdlc.py
    status` prints `■ Your instructions` after `■ Next up`, the ranked lines first, by rank: each
    line's id, `#<rank>` when ranked, the person's words (each further line indented beneath), what it
    names, an older line's condition and pointers, each only when present, and its how-to-check words
    on a line of their own, a section of its own, never under *Needs you* (`plugins/factory/README.md`,
    *Your instructions about the queue*).

    in the change's `decisions.md`.

    - **Directions.** The person's words for a change at `stage: build`, given to the supervisor, are a
      direction, `- [x] R<n> (person, direction): <words>`. The supervisor writes them to the change's
      `runs/tell.md` and `factory.py tell NNN --to direction` appends the line, recording a
      person's-write row in the records ledger first, from the ledger's text it read to the text it

### Call 4

Command:
    git grep -n -e "how-to-check words on a line" -e "Your instructions\.\*\*" -- tests
Exit: 0
Output:
    tests/test_status.py:165:    further line indented beneath, its how-to-check words on a line of their own, and no

### Call 5

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "tell" tests/test_factory_edits.py
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed, 204 deselected in 1.00s

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py accept 497
Exit: 0
Output:
          "command": "q=$(sed -n '/^### Words about the queue/,/^## Step 4/p' plugins/factory/skills/build/SKILL.md | tr -s '[:space:]' ' ') && o=$(sed -n '/^### Recording instructions/,/^### Claude Code/p' plugins/factory/prompts/orienting.md
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The docs name the clarified form",
          "command": "d=$(awk '/^\\*\\*Your direction for a running build\\.\\*\\*/,/^$/' plugins/factory/README.md | tr -s '[:space:]' ' ') && i=$(awk '/^\\*\\*Your instructions about the queue\\.\\*\\*/,/^$/' plugins/factory/README.md | tr -s
          "exit": 0,
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 7

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 497
Exit: 1
Output:
    E501 Line too long (101 > 100)
        --> tests/test_factory_decisions.py:2962:101
         |
    2960 | def test_tell_answers_a_finding_with_a_clarified_text(tmp_path, capsys, gap) -> None:
    2961 |     """497 R2: `tell --to D<n> --clarified` ticks the open finding with the approved text and puts
    2962 |     `  - CLARIFIED FROM:` last in its run of indented lines, which a blank line ends; `read_ledger()`
         |                                                                                                     ^
    2963 |     gives that finding every field the same as the ledger answered without the sub-line, `answer`
    2964 |     the approved text and `decided_by: person`."""
         |

    Found 1 error.

### Call 8

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 497
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/497-clarified-directions/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

