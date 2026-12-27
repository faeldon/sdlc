# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b19f06f9-6fc4-4f8f-9d0e-76e61d009912
Task: patch

### Call 1

Command:
    grep -n "def _fault_refusal\|def _fault_said\|EVIDENCE" plugins/factory/scripts/train.py | head -30
Exit: 0
Stages: 0 0
Output:
    2318:def _fault_refusal(state: dict, trees: dict[str, Path], call: dict, name: str,
    2320:    """Why a `FAULT` on live change `name` is refused (R24), or None: it quotes no `EVIDENCE:`; a
    2325:        return "FAULT quotes no EVIDENCE: line from the red output"
    2333:            return f"EVIDENCE {line!r} isn't in the red output of {_red_said(red) if red else '?'}"
    2336:        return (f"EVIDENCE {line!r} is in no red gate of {name}'s own and names no path only "
    2426:        *(f"EVIDENCE: {e}" for e in (ruling or {}).get("evidence") or []),
    2440:def _fault_said(state: dict, trees: dict[str, Path], tip_red: dict) -> bool:

### Call 2

Command:
    grep -rn "EVIDENCE" plugins/factory/agents/marshal.md plugins/factory/prompts/marshal.md plugins/factory/README.md plugins/factory/skills/land/*.md docs/REFERENCE.md .sdlc/work/596-marshal-plans-the-train/spec.md | head -20; grep -n "evidence=\|EVIDENCE\|FAULT_BB\|def _red_saying\|def _crafted" tests/test_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    .sdlc/work/596-marshal-plans-the-train/spec.md:134:    - `FAULT <change>` must name a live change and give a `WHY:` and at least one `EVIDENCE:`
    .sdlc/work/596-marshal-plans-the-train/spec.md:226:    It may answer `FAULT <change>` with a `WHY:` and one or more `EVIDENCE:` lines, each a line
    .sdlc/work/596-marshal-plans-the-train/spec.md:228:    every `EVIDENCE:` line appears word for word in the red attempt's output, and each one either:
    .sdlc/work/596-marshal-plans-the-train/spec.md:327:  `EVIDENCE:` line against the red tail and those records (vouched only, `vouched()`), and against
    7528:    trailing period), with its `WHY:` and `EVIDENCE:` lines; one that names no answer the train
    7536:        "RULING: `FAULT 101-a`\nWHY: x\nEVIDENCE: `FAILED tests/a.py`\n": ("FAULT", ["101-a"]),
    7545:    fault = read("RULING: `FAULT 101-a`\nWHY: x\nEVIDENCE: `FAILED tests/a.py`\n")
    8071:def _crafted(root: Path, failures: list[dict], last_patch: str | None) -> None:
    8204:def _red_saying(where: Path, cc: dict | None = None) -> tuple[Path, list[Path]]:
    8216:FAULT_BB = (
    8217:    "RULING: FAULT 002\nWHY: bb adds bad.txt, which the check refuses\nEVIDENCE: FAIL bad.txt\n"
    8238:    marshal = _ruling(fault=FAULT_BB)
    8255:    assert "EVIDENCE: FAIL bad.txt\n" in checked and "OUTCOME: acted, bisect skipped" in checked
    8265:    """596 R24: a `FAULT` whose `EVIDENCE:` line isn't word for word in the red attempt's output
    8269:    marshal = _ruling(fault="RULING: FAULT 002\nWHY: bb\nEVIDENCE: FAIL bb.txt\n")
    8274:    assert said["outcome"].startswith("fell back: EVIDENCE 'FAIL bb.txt' isn't in the red output")
    8304:        fault = "RULING: FAULT 002\nWHY: bb's README\nEVIDENCE: FAIL README.md\n"
    8311:                f"fell back: EVIDENCE 'FAIL README.md' is in no red gate of {trees[1].name}'s own "
    8330:    marshal = _ruling(fault=FAULT_BB)
    8378:    marshal = _ruling(plan="RULING: ORDER 003, 002\nWHY: leave aa out\n", fault=FAULT_BB)

### Call 3

Command:
    grep -n "^SAYS_FAIL" -A3 tests/test_train.py; grep -n "def _ruling" -A25 tests/test_train.py | head -40; sed -n 50,62p plugins/factory/agents/marshal.md
Exit: 0
Output:
    7575-    """Call `k`'s checked record in change `name`'s folder (596 R14), vouched, from its worktree
    7576-    while it has one, else from its landed commit."""
    7577-    rel = factory.run_records.marshal_path(k, checked=True).as_posix()
    7578-    tree = root / ".claude" / "worktrees" / name
    7579-    if tree.is_dir():
    7580-        text = (_folder(tree) / rel).read_text(encoding="utf-8")
    7581-    else:
    - `RULING: ORDER <change>, <change>, …`: the live changes in a new order, each once, each after
      the live changes it depends on, no more than the batch limit. They re-stack and are gated again
      before any close.
    - `RULING: PUT BACK <change>`, with `WHY:`: that live change leaves the train, back to its
      pre-train commit, for its builder and a later landing; the rest re-stack and are gated again.
    - `RULING: STOP`, with `WHY:`: the train stops for the person, whose call it is.
    - `RULING: FAULT <change>`, with `WHY:` and one or more `EVIDENCE:` lines, only when asked who a
      red tip is at fault for: each `EVIDENCE:` line quoted word for word from the red output, and
      each either seen in a red gate of that change's own folder, or naming a path that change edits
      and no other live change does. An accepted fault takes the step a bisect would have found,
      without the bisect; anything else bisects.

    At the plan, only `ORDER` and `CONTINUE` are taken; on a red tip, only `FAULT` and `CONTINUE`.

### Call 4

Command:
    grep -n "def _marshal_calls\|def _settled" -A8 plugins/factory/scripts/train.py; grep -n "^def test_a_quoted_fault\|^import\|^from" tests/test_train.py | head
Exit: 0
Stages: 0 0
Output:
    --
    2170:def _settled(call: dict | None, kind: str | None = None) -> bool:
    2171-    """Whether `call` was read and acted on, as `kind` when given."""
    2172-    return bool(call and call.get("outcome") == "acted" and (kind is None or call["kind"] == kind))
    2173-
    2174-
    2175-def marshal_check(main: Path, cfg: dict, state: dict, trees: dict[str, Path], call: dict,
    2176-                  ruling: dict) -> str | None:  # fmt: skip
    2177-    """Why a `ruling` read from `call`'s reply is never acted on (R7, R11, R24), or None: an answer
    2178-    the call doesn't take (the plan `ORDER` or `CONTINUE`, a red tip `FAULT` or `CONTINUE`, any
    11:from __future__ import annotations
    13:import contextlib
    14:import importlib.util
    15:import inspect
    16:import io
    17:import json
    18:import os
    19:import re
    20:import shlex
    21:import shutil

### Call 5

Command:
    grep -n "def _red_said" -A5 plugins/factory/scripts/train.py; grep -n "^import pytest" tests/test_train.py; uv run --group dev pytest -q -p no:xdist tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    1725:def _red_said(red: dict) -> str:
    1726-    """A red gate entry as a bisect attempt's `Bisects:` line names it, from the change folders."""
    1727-    return f"{red['file']} attempt {red['attempt']}"
    1728-
    1729-
    1730-def bisect_for(tree: Path, state: dict, name: str) -> tuple[str, dict, str] | None:
    32:import pytest

    tests/test_train.py:8291: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length
    1 failed in 0.61s

### Call 6

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 0.53s

### Call 7

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       assert "EVIDENCE 'FA... 002-bb edits" == "EVIDENCE 'FA... a whole line"
    E
    E         - EVIDENCE 'FAIL' is shorter than 1 characters: quote a whole line
    E         + EVIDENCE 'FAIL' is in no red gate of 002-bb's own and names no path only 002-bb edits
    1 failed in 8.22s

### Call 8

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert not True
    E        +  where True = <function test_fault_evidence_is_a_whole_line_of_its_length.<locals>.said at 0x10a049f80>('FAIL')
    1 failed in 0.18s

### Call 9

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       assert None == "EVIDENCE 'FAIL tests/test_bad.py' isn't a whole line of the red output of 002-bb/build/land-1.gate.md attempt 1"
    E        +  where None = <function test_fault_evidence_is_a_whole_line_of_its_length.<locals>.refused at 0x10c5ea020>('FAIL tests/test_bad.py')
    1 failed in 0.18s

### Call 10

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert not True
    E        +  where True = <function test_fault_evidence_is_a_whole_line_of_its_length.<locals>.said at 0x1096d9f80>('FAIL tests/test_bad.py')
    1 failed in 0.18s

### Call 11

Command:
    sed -n 215,226p plugins/factory/README.md; grep -n "word for word" plugins/factory/prompts/marshal.md plugins/factory/agents/marshal.md plugins/factory/skills/land/*.md docs/*.md plugins/factory/scripts/train.py
Exit: 0
Output:
      rule can't see across changes: it plans the order before anything stacks, and is asked again
      before a change's second patch round, on a failure whose pair (the change patched last, the
      change it hit) the train met before, before a change's conflict is resolved a second time, and
      before a red tip is bisected. It answers `CONTINUE` (the rule's own step), `ORDER <change>, …`
      (each change kept after what it `depends_on:`), `PUT BACK <change>` (ejected, `cause`
      `marshal`, back to you under Needs you), `STOP`, or, on a red tip, `FAULT <change>` with lines
      quoted from the red output as `EVIDENCE:`, which skips the bisect. The script checks each ruling
      before it acts on it, records it beside the reply, and takes the rule's own step on one it
      refuses or on no reply. A change the gate ejected keeps its stack's conflict resolution
      (`runs/land-resolution`), and its next stack replays it with no resolver when the conflict's
      two sides are the same; one a review or a refusal ejected is resolved afresh. A change at least
      `[land] behind` commits behind the base branch is a signal, so you see it before the yes, and the
    plugins/factory/prompts/marshal.md:3:> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
    plugins/factory/prompts/marshal.md:14:The train calls you (`${why}`) on ${change}, for the failure ${failure} (call ${call}): `round`, before it opens another patch round on the change; `loop`, as the same change's patch has broken the same
    plugins/factory/agents/marshal.md:57:  red tip is at fault for: each `EVIDENCE:` line quoted word for word from the red output, and
    docs/REFERENCE.md:1288:| An issue labelled `sdlc:idea` or `sdlc:bug` | one idea or bug: its first comment, opening `<!-- sdlc:entry:<id> -->`, is the entry, word for word. One the plugin opened has a body opening `<!-- sdlc:seed:<id> -->`,

### Call 12

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path('plugins/factory/prompts/marshal.md')
    s=p.read_text()
    old="with `WHY:` and `EVIDENCE:` lines each quoted word for word from the red output below, or"
    new="with `WHY:` and `EVIDENCE:` lines, each a whole line of the red output below quoted word for word, never a part of one nor a line as short as `FAIL`, or"
    assert s.count(old)==1
    p.write_text(s.replace(old,new))
    EOF
    sed -n 56,60p plugins/factory/agents/marshal.md
Exit: 0
Output:
    - `RULING: FAULT <change>`, with `WHY:` and one or more `EVIDENCE:` lines, only when asked who a
      red tip is at fault for: each `EVIDENCE:` line quoted word for word from the red output, and
      each either seen in a red gate of that change's own folder, or naming a path that change edits
      and no other live change does. An accepted fault takes the step a bisect would have found,
      without the bisect; anything else bisects.

### Call 13

Command:
    sed -n 56,62p plugins/factory/agents/marshal.md; sed -n 216,224p plugins/factory/README.md
Exit: 0
Output:
    - `RULING: FAULT <change>`, with `WHY:` and one or more `EVIDENCE:` lines, only when asked who a
      red tip is at fault for: each `EVIDENCE:` line a whole line of the red output, quoted word for
      word, never a part of one nor a line as short as `FAIL` or `Error`, which nearly every red
      holds; and each either seen in a red gate of that change's own folder, or naming a path that change edits
      and no other live change does. An accepted fault takes the step a bisect would have found,
      without the bisect; anything else bisects.

      before a change's second patch round, on a failure whose pair (the change patched last, the
      change it hit) the train met before, before a change's conflict is resolved a second time, and
      before a red tip is bisected. It answers `CONTINUE` (the rule's own step), `ORDER <change>, …`
      (each change kept after what it `depends_on:`), `PUT BACK <change>` (ejected, `cause`
      `marshal`, back to you under Needs you), `STOP`, or, on a red tip, `FAULT <change>` with whole
      lines of the red output quoted as `EVIDENCE:`, none of them a part of a line or as short as
      `FAIL`, which skips the bisect. The script checks each ruling
      before it acts on it, records it beside the reply, and takes the rule's own step on one it
      refuses or on no reply. A change the gate ejected keeps its stack's conflict resolution

### Call 14

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:xdist tests/test_prompts.py -k marshal 2>&1 | tail -2; git diff --stat -- tests/prompts/
Exit: 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[marshal-plan]
    2 failed, 110 deselected in 0.08s

### Call 15

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:xdist tests/test_prompts.py -k marshal 2>&1 | grep -E "^E |Error|passed|failed" | head -10
Exit: 0
Stages: 1 0 0
Output:
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    E           Failed: recorded marshal-fault.txt: review it in the diff, then run again unrecorded
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    E           Failed: recorded marshal-plan.txt: review it in the diff, then run again unrecorded
    2 failed, 110 deselected in 0.06s

### Call 16

Command:
    grep -c "never a part of one nor a line as short as" tests/prompts/marshal-fault.txt tests/prompts/marshal-plan.txt && uv run --group dev pytest -q -p no:xdist tests/test_prompts.py tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length tests/test_train.py::test_a_quoted_fault_skips_the_bisect tests/test_train.py::test_a_fault_quoting_a_line_not_in_the_red_still_bisects tests/test_train.py::test_a_fault_on_a_path_another_live_change_edits_still_bisects tests/test_train.py::test_the_same_evidence_red_after_the_round_bisects
Exit: 1
Output:
            """596 R24: a `FAULT` whose `EVIDENCE:` line isn't word for word in the red attempt's output
            is refused, its reason recorded, and the red tip is bisected as today."""
            root, trees = _red_saying(tmp_path)
            _begin(root, capsys, "person")
            marshal = _ruling(fault="RULING: FAULT 002\nWHY: bb\nEVIDENCE: FAIL bb.txt\n")
            readings = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal,
                                   until=lambda r: r["next"] == "patch")  # fmt: skip
            at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "fault")
            said = readings[at + 1]["marshal"][0]
    >       assert said["outcome"].startswith(
                "fell back: EVIDENCE 'FAIL bb.txt' isn't a whole line of the red output"
            )
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0x1081e0530>("fell back: EVIDENCE 'FAIL bb.txt' isn't a whole line of the red output")
    E        +    where <built-in method startswith of str object at 0x1081e0530> = "fell back: EVIDENCE 'FAIL bb.txt' is shorter than 12 characters: quote a whole line".startswith

    tests/test_train.py:8313: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_fault_quoting_a_line_not_in_the_red_still_bisects
    1 failed, 116 passed in 21.80s

### Call 17

Command:
    grep -n "FAIL bb.txt" tests/test_train.py
Exit: 0
Output:
    8308:    marshal = _ruling(fault="RULING: FAULT 002\nWHY: bb\nEVIDENCE: FAIL bb.txt\n")
    8314:        "fell back: EVIDENCE 'FAIL bb.txt' isn't a whole line of the red output"

### Call 18

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_prompts.py tests/test_train.py::test_fault_evidence_is_a_whole_line_of_its_length tests/test_train.py::test_a_quoted_fault_skips_the_bisect tests/test_train.py::test_a_fault_quoting_a_line_not_in_the_red_still_bisects tests/test_train.py::test_a_fault_on_a_path_another_live_change_edits_still_bisects tests/test_train.py::test_the_same_evidence_red_after_the_round_bisects
Exit: 0
Output:
    ........................................................................ [ 61%]
    .............................................                            [100%]
    117 passed in 22.08s

### Call 19

Command:
    ls .sdlc/work/596-marshal-plans-the-train/build/; uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    All checks passed!
    517 files already formatted

### Call 20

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

