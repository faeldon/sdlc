# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 24c135e4-9189-4f33-bf14-15d114e6dc0b
Task: land-review

### Call 1

Command:
    ls .sdlc/work/497-clarified-directions .sdlc/work/497-clarified-directions/build; git diff --stat 41503de419ab9f0e464e85bb2da1d4613070fdda...HEAD | tail -20
Exit: 0
Output:
     plugins/factory/prompts/common.md                  |    2 +-
     plugins/factory/prompts/orienting.md               |   18 +-
     plugins/factory/prompts/review.md                  |    2 +-
     plugins/factory/scripts/factory.py                 |  162 ++-
     plugins/factory/skills/build/SKILL.md              |   85 +-
     scripts/board.py                                   |    4 +-
     scripts/factory_records.py                         |   15 +-
     scripts/sdlc.py                                    |   17 +-
     tests/prompts/approve-directed.txt                 |    2 +-
     tests/prompts/arbitrate-directed.txt               |    2 +-
     tests/prompts/direct.txt                           |    4 +-
     tests/prompts/review-directed.txt                  |    2 +-
     tests/test_board.py                                |    3 +-
     tests/test_factory_decisions.py                    |  121 +++
     tests/test_factory_docs.py                         |   13 +
     tests/test_factory_edits.py                        |   29 +
     tests/test_modules.py                              |   94 +-
     tests/test_status.py                               |   34 +
     tests/test_supervisor.py                           |   78 +-
     84 files changed, 4916 insertions(+), 117 deletions(-)

### Call 2

Command:
    cat .sdlc/work/497-clarified-directions/build/land-1.md | head -60; cat .sdlc/work/497-clarified-directions/checks.md; grep -n "^## \|^R[0-9]*\." .sdlc/work/497-clarified-directions/spec.md | head -40
Exit: 0
Output:
    one is written, and that it is shown in one dialog; only a revert of that prose could fail it.

    ```sh
    q=$(sed -n '/^### Words about the queue/,/^## Step 4/p' plugins/factory/skills/build/SKILL.md | tr -s '[:space:]' ' ') && o=$(sed -n '/^### Recording instructions/,/^### Claude Code/p' plugins/factory/prompts/orienting.md | tr -s '[:space:]
    ```

    ## The docs name the clarified form

    R12: the factory README's two sections, REFERENCE's *A factory run's words mid-run*, the builder's
    *The person's direction* and FEATURES' `tell` and `instruct` entries name the clarified form, and
    none still gives `tell`'s old refusals alone; only a revert of those docs could fail it.

    ```sh
    d=$(awk '/^\*\*Your direction for a running build\.\*\*/,/^$/' plugins/factory/README.md | tr -s '[:space:]' ' ') && i=$(awk '/^\*\*Your instructions about the queue\.\*\*/,/^$/' plugins/factory/README.md | tr -s '[:space:]' ' ') && r=$(awk
    ```
    16:## Requirements
    157:## Design
    242:## Contracts touched
    274:## Alternatives rejected
    307:## Verification

### Call 3

Command:
    cat .sdlc/work/497-clarified-directions/build/round-2.gate.md | head -15; uv run --group dev pytest -q -n 2 tests/test_factory_decisions.py tests/test_supervisor.py -k "clarif" 2>&1 | tail -8
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: f4d7097d86577412f62458f6eb3519086a273bcc
    Changed: 0f5232f2b93569e19387b7ad3eeb16f323ae19fd49670afc0ee5dbf00a11c9f7
    Build: 8d0d00305dee9cf5
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 260.4
    Waited: 170.7
    Tree: unchanged
    bringing up nodes...
    bringing up nodes...

    ................                                                         [100%]
    16 passed in 36.32s

### Call 4

Command:
    grep -n "clarified" plugins/factory/scripts/factory.py | head -40; git diff 41503de...HEAD -- tests/test_factory_decisions.py | grep "^+def test" 
Exit: 0
Output:
    7908:def _instruction_from(root: Path, words: str, clarified: bool) -> tuple[str | None, str | None]:
    7910:    None) with `clarified`, (None, None) without it and no words there; else (None, why not):
    7911:    with `clarified`, no file, an empty one or one holding `words`; without it, one holding any
    7917:    if not clarified:
    7920:                          "--clarified: rerun with --clarified, or empty it")  # fmt: skip
    7923:        return None, f"--clarified needs the person's own words in {shown}: there is none to read"
    7928:                      "no clarification, so record them without --clarified")  # fmt: skip
    7933:def cmd_instruct(root: Path, names: str | None, rank: str | None, clarified: bool = False) -> int:
    7939:    (485 R4), and the short name from `INSTRUCTION_NAME_FILE` the same way (494). With `clarified`
    7941:    `INSTRUCTION_FROM_FILE` and read the same way, go in `clarified_from` (null without it). Then
    7942:    remove the files; its output gives the `id`, `words`, `rank`, `check`, `name`, `clarified_from`
    7945:    from-file that doesn't match `clarified` (`_instruction_from()`). The person's own write: it
    7955:    said, why = _instruction_from(root, words, clarified)
    7971:           "clarified_from": said}  # fmt: skip
    7980:                 "name": name or None, "clarified_from": said, "names": named,
    8095:    arg("--clarified", action="store_true", help="the words file holds a text the person "
    8100:    if alone and (args.names is not None or args.rank is not None or args.clarified) or (
    +def test_tell_records_a_clarified_direction_with_the_persons_words(tmp_path, capsys) -> None:
    +def test_tell_answers_a_finding_with_a_clarified_text(tmp_path, capsys, gap) -> None:
    +def test_tell_refuses_a_clarified_write_it_cannot_record(tmp_path, capsys, monkeypatch, case):

### Call 5

Command:
    grep -c "CLARIFIED FROM" plugins/factory/README.md docs/REFERENCE.md plugins/factory/agents/builder.md docs/FEATURES.md; grep -c "instruction-from.md" plugins/factory/skills/build/SKILL.md plugins/factory/prompts/orienting.md; grep -c "tell-from.md" plugins/factory/skills/build/SKILL.md; grep -c "with no words or words over more than one line" plugins/factory/README.md docs/REFERENCE.md
Exit: 0
Output:
    plugins/factory/README.md:2
    docs/REFERENCE.md:1
    plugins/factory/agents/builder.md:1
    docs/FEATURES.md:1
    plugins/factory/skills/build/SKILL.md:1
    plugins/factory/prompts/orienting.md:1
    4
    plugins/factory/README.md:0
    docs/REFERENCE.md:0

