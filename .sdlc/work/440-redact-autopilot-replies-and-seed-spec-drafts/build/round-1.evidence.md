# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 81053217-3f79-41c7-8a09-c4c910f4af63
Task: build

### Call 1

Command:
    ls .sdlc/work/440-redact-autopilot-replies-and-seed-spec-drafts && cat .sdlc/work/440-redact-autopilot-replies-and-seed-spec-drafts/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Approach

    In `plugins/factory/scripts/factory.py`, wrap both filings as `cmd_agent()` wraps a change's
    reply: `_host_redacted(_placeholders(reply, main), main)` in `cmd_autopilot_agent()` and in
    `cmd_seed_spec()`, the patterns read from the base branch by `evidence_redact(main)` as now. Then
    add the two tests above, beside `test_a_reply_is_filed_redacted_as_its_record` in
    `tests/test_evidence_record.py` (or the autopilot and seed tests' own files, where their fixtures
    already live), using its `base_redacts()` helper and `HOST_PATTERN`. Update
    `_host_redacted()`'s docstring to name the two new callers, and the README's or REFERENCE.md's
    line on `[evidence] redact` if it says which replies are redacted.

    ## Open questions

    - None the build can't settle: whether a reply filed before the pattern was set is re-redacted is
      out of scope here, as it is for change replies (`defuse` handles a change's folder only).
    ?? .sdlc/work/440-redact-autopilot-replies-and-seed-spec-drafts/
    61fb6173 Close 435-flag-a-factory-change-idle-at-a-supervisor-step
    5bccb1f4 Flag a factory change left idle at a supervisor step
    016f6b2c File 2026-12-18-9

### Call 2

Command:
    F=plugins/factory/scripts/factory.py; grep -n "_host_redacted\|def evidence_redact\|_placeholders(reply\|def cmd_autopilot_agent\|def cmd_seed_spec\|def _file_draft" $F plugins/factory/scripts/*.py; grep -rn "redact" plugins/factory/README.md docs/REFERENCE.md | head -20
Exit: 0
Output:
    plugins/factory/scripts/factory.py:11909:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    plugins/factory/scripts/factory.py:11982:    return emit({**out, **_file_draft(main, folder, _placeholders(reply, main))})
    plugins/factory/scripts/evidence.py:24:such match written the same way (`factory._host_redacted()`, 414). Each version of the record is
    plugins/factory/scripts/factory.py:1180:def evidence_redact(root: Path) -> tuple[re.Pattern, ...]:
    plugins/factory/scripts/factory.py:5333:def _host_redacted(text: str, root: Path) -> str:
    plugins/factory/scripts/factory.py:5371:    `_host_redacted()` too (414), as the factory would have filed it: a record filed before the
    plugins/factory/scripts/factory.py:5383:            new = _host_redacted(new, root)
    plugins/factory/scripts/factory.py:9954:def _file_draft(root: Path, folder: Path, reply: str) -> dict:
    plugins/factory/scripts/factory.py:10236:    # nor one the host's `[evidence] redact` names, as its record writes it (`_host_redacted()`).
    plugins/factory/scripts/factory.py:10237:    reply = _host_redacted(_placeholders(_own_folder(reply, folder.name), root), root)
    plugins/factory/scripts/factory.py:10348:def cmd_autopilot_agent(root: Path, task: str, seed: str | None) -> int:
    plugins/factory/scripts/factory.py:10408:    reply = _placeholders(reply, main)
    plugins/factory/scripts/factory.py:11909:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    plugins/factory/scripts/factory.py:11982:    return emit({**out, **_file_draft(main, folder, _placeholders(reply, main))})
    plugins/factory/README.md:610:  and its kin), credentials redacted and vouched for in the records ledger, and the script checks
    plugins/factory/README.md:1034:# redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
    plugins/factory/README.md:1096:longer deadline, turn its own records' redaction
    plugins/factory/README.md:1099:`[evidence] redact` is for a host whose `[commands] check` refuses a pattern in its tracked text: a
    plugins/factory/README.md:1102:command as it ran still matches its redacted run. A pattern that isn't a regular expression, or
    plugins/factory/README.md:1309:redaction, a reply's citations, the refusals' words and `evidence_problems()`, the one judge)

### Call 3

Command:
    F=plugins/factory/scripts/factory.py; sed -n 1175,1200p $F; sed -n 5325,5360p $F; sed -n 10348,10420p $F; sed -n 11909,11985p $F; sed -n 1030,1040p plugins/factory/README.md; sed -n 1094,1106p plugins/factory/README.md; grep -n "redact" docs/REFERENCE.md
Exit: 0
Output:
                                               # credential, read from the base branch
    # redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
                                               # commands, output and whys, and in the filed
                                               # reply: text your own check
                                               # refuses in any committed file

    [models]                                   # override a role's model (else the rule above),
                                               # read from the base branch
    `[ui]` are read from the base branch's copy of the file, never a change's own, so a change can't
    widen what its agents may do unasked, give its own steps more of the machine, give its own park a
    longer deadline, turn its own records' redaction
    off, pick its own agents' models, or choose the command a UI review starts, and a setting
    committed on the base branch reaches every open change at once, its worktree made before it or not.
    `[evidence] redact` is for a host whose `[commands] check` refuses a pattern in its tracked text: a
    builder that greps for that pattern would otherwise leave it in its evidence record, which the
    change commits and no one may edit, and the landing's gate would go red on it. A citation of the
    command as it ran still matches its redacted run. A pattern that isn't a regular expression, or
    that matches the empty string, is a warning naming it in `config` and `start`, and is left out.
    The reply the record sits beside is filed with each match written the same way, and `defuse`
    rewrites one filed before the rule.

### Call 4

Command:
    grep -n "def base_redacts\|HOST_PATTERN\|def test_a_reply_is_filed_redacted_as_its_record" -A3 tests/test_evidence_record.py | head -40; grep -rln "cmd_autopilot_agent\|autopilot-agent\|\"--task\", \"wave\"" tests | head; grep -rln "cmd_seed_spec\|seed-spec" tests | head
Exit: 0
Output:
    2119-    """414: with the base branch's `[evidence] redact` set, the filed reply holds no match of it,
    2120-    each written as the record writes it, and its citation, redacted, still matches its run; a
    2121-    match left in a reply (one filed before the pattern) is named by `forbidden_lines()` before
    --
    2124:    base_redacts(root, HOST_PATTERN)
    2125-    folder = root / ".sdlc" / "work" / NAME
    2126-    reply = f"Built: Widget-7 shows.\n\n## Evidence\n\n$ {HOSTED}\n"
    2127-    _session(monkeypatch, reply, _stream((HOSTED, "a.txt:3: Widget-42", False)))
    --
    2132:    assert not re.search(HOST_PATTERN, filed), filed
    2133-    assert "Built: <redacted> shows." in filed
    2134-    assert "$ grep -rn '<redacted>' tests/fixtures" in filed, filed
    2135-    assert factory.evidence.evidence_problems(root, folder, target, "builder") == []
    --
    2175:    base_redacts(root, HOST_PATTERN)
    2176-    assert factory.evidence.evidence_problems(root, folder, target, "builder") == []
    tests/test_machine.py
    tests/test_autopilot.py
    tests/test_machine.py
    tests/test_factory_seed.py

### Call 5

Command:
    sed -n 2076,2097p tests/test_evidence_record.py; grep -n "cmd_autopilot_agent\|def test.*autopilot_agent\|def test.*wave.*filed\|def test.*intent.*filed" tests/test_autopilot.py | head; grep -n "cmd_seed_spec" tests/test_factory_seed.py | head
Exit: 0
Output:
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "redact")
        _git(root, "checkout", "-q", NAME)


    def test_a_host_pattern_is_redacted_from_the_record(tmp_path, capsys, monkeypatch) -> None:
        """354: with the base branch's `[evidence] redact` set, the record holds no match of it in a
        call's command, output or why; the reply citing the command as it ran, pattern and all, still
        passes `evidence_problems()`, and the digest of its citations is the judge's."""
        root = _change(tmp_path)
    417:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    440:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
    445:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, True)
    447:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R2", False)
    452:    code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
    455:    code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
    457:    code, out = _run(capsys, factory.cmd_seed_spec, root, FILED, None, False)
    468:    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    479:    monkeypatch.setattr(factory, "cmd_seed_spec", lambda *a: seen.append(a) or 0)
    737:        code, out = _run(capsys, factory.cmd_seed_spec, root, seed, None, False)

### Call 6

Command:
    sed -n 380,475p tests/test_factory_seed.py; grep -n "autopilot.*agent\|_claude\"" tests/test_autopilot.py tests/test_machine.py | head -20
Exit: 0
Output:
    tests/test_autopilot.py:1841:    monkeypatch.setattr(factory, "_claude", claude)
    tests/test_autopilot.py:2010:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Done.\n"], None, None))
    tests/test_autopilot.py:2018:def test_a_real_step_passes_by_autopilot_and_an_agents_env_never_does(
    tests/test_autopilot.py:2331:    assert {"autopilot-planner", "intent-writer", "builder", "approver"} <= agents, agents
    tests/test_machine.py:597:        factory, "_claude", lambda argv, cwd: ran.append(argv) or (0, [BUILT], None, None)
    tests/test_machine.py:624:        factory, "_claude", lambda argv, cwd: ran.append(argv) or (0, [BUILT], None, None)
    tests/test_machine.py:643:    monkeypatch.setattr(factory, "_claude", _claude_told(told))
    tests/test_machine.py:661:    "autopilot": lambda root: factory.cmd_autopilot_agent(root, "wave", None),
    tests/test_machine.py:668:    """R4, R8: autopilot's planner and a seed's spec-writer take an agent's weight too: with the
    tests/test_machine.py:686:    """R11: autopilot's planner and a seed's spec-writer are told an agent's share: 3 on 18
    tests/test_machine.py:714:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [BUILT], None, None))
    tests/test_machine.py:741:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_machine.py:925:    monkeypatch.setattr(factory, "_claude", _claude_told(told))
    tests/test_machine.py:1301:    monkeypatch.setattr(factory, "_claude", claude)
    tests/test_machine.py:1984:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_machine.py:2681:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_machine.py:2721:    monkeypatch.setattr(factory, "_claude", session)
    tests/test_machine.py:2736:    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["VERDICT: PASS\n"], None, None))
    tests/test_machine.py:2875:    monkeypatch.setattr(factory, "_claude", session)

### Call 7

Command:
    sed -n 1800,1870p tests/test_autopilot.py; sed -n 1985,2017p tests/test_autopilot.py; grep -n "^def _host\b\|^def _host(" -A25 tests/test_factory_seed.py | head -40; grep -n "^SPEC_REPLY" -A15 tests/test_factory_seed.py
Exit: 0
Output:
    99-
    100-def _git_state(root: Path) -> dict:
    101-    return {
    102-        "status": _git(root, "status", "--porcelain", "--untracked-files=all"),
    376:SPEC_REPLY = (
    377-    "Here is the draft.\n\n---\nid: NNN\nslug: keep-drafts\nkind: spec\n---\n\n"
    378-    "# NNN — Keep reopened drafts · spec\n\n## Requirements\n\nR1. A reopened draft survives.\n\n"
    379-    "## Design\n\nOne table.\n---\n\n- Resolved: none.\n"
    380-)
    381-
    382-
    383-def _seeded(
    384-    tmp_path: Path, capsys, tier: int = 2, seed: str = IDEA, config: str = ""
    385-) -> tuple[Path, Path]:
    386-    """A host with `seed` prepared and its draft intent written; the host and the seed folder."""
    387-    root = _host(tmp_path, config)
    388-    code, out = _run(capsys, factory.cmd_seed, root, seed)
    389-    assert code == 0, out
    390-    folder = root / SEEDS / seed
    391-    (folder / "intent.md").write_text(_draft(tier), encoding="utf-8", newline="\n")

### Call 8

Command:
    sed -n 640,760p tests/test_machine.py; grep -n "def _under_lock\|def _repo\b\|def _repo(\|def _begin" -A20 tests/test_autopilot.py | head -80
Exit: 0
Output:
    953-    code, out = _run(
    954-        capsys,
    955-        ap.cmd_autopilot,
    956-        root,
    957-        "begin",
    958-        kw.get("seeds"),
    959-        None,
    960-        usd,
    961-        4.0,
    962-        kw.get("level"),
    963-        kw.get("goal", "Keep drafts working"),
    964-    )
    965-    assert code == 0, out
    966-    return out
    967-
    968-
    969-def _loop(root: Path, capsys) -> tuple[int, dict]:
    970-    return _run(capsys, ap.cmd_autopilot, root, "run")
    971-
    972-

### Call 9

Command:
    sed -n 1,46p tests/test_autopilot.py; grep -n "^ENABLED\|^def _common\|^from\|^import" tests/test_autopilot.py; sed -n 1,40p tests/test_factory_seed.py | grep -n "import\|^IDEA\|^SEEDS\|needs_uv"
Exit: 0
Output:
    17:from pathlib import Path
    19:import pytest
    20:from factory_helpers import (
    32:from train_driver import fake_claude
    38:def _common(root: Path) -> Path:
    562:ENABLED = "[autopilot]\nenabled = true\ndebt = 12\n"
    775:import contextlib  # noqa: E402
    776:import io  # noqa: E402
    777:import threading  # noqa: E402
    2896:import hashlib  # noqa: E402
    12:from __future__ import annotations
    14:import hashlib
    15:import json
    16:import subprocess
    17:import sys
    18:from datetime import date
    19:from pathlib import Path
    21:import pytest
    22:from factory_helpers import FACTORY_PY, ROOT, _git, _run, factory, needs_uv, sdlc
    24:IDEA = "2026-12-04-34"

### Call 10

Command:
    cat >> tests/test_autopilot.py <<'EOF'


    # ---------------------------------------------------------------- 440: autopilot's replies redacted

    HOST_PATTERN = r"(?i)\bwidget-\d+\b"
    REDACTS = f"[evidence]\nredact = ['{HOST_PATTERN}']\n"


    @pytest.mark.parametrize("task", ["wave", "intent"])
    @pytest.mark.parametrize("redact", [True, False])
    def test_autopilots_replies_are_filed_redacted(
        tmp_path, capsys, monkeypatch, task, redact
    ) -> None:
        """440: with the base branch's `[evidence] redact` set, the planner's `waves/wave-<n>.md` and
        the intent-writer's `intents/<seed>.md` hold no match of it, each written `<redacted>` as a
        change's reply is; with none set, the reply is filed as `_placeholders()` alone leaves it."""
        root = _repo(tmp_path, ENABLED + (REDACTS if redact else ""))
        reply = "Planned: Widget-7 first, then widget-42.\n"
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [reply], None, None))
        (_common(root) / factory.AUTOPILOT_STATE).write_text('{"id": "run-1"}', encoding="utf-8")
        run = root / factory.REPORTS / "autopilot" / "run-1"
        (run / "briefs").mkdir(parents=True)
        brief = "wave.md" if task == "wave" else f"intent-{S1}.md"
        (run / "briefs" / brief).write_text("Do it.\n", encoding="utf-8")
        with _under_lock(root, monkeypatch) as held:
            assert held
            seed = None if task == "wave" else S1
            code, out = _run(capsys, factory.cmd_autopilot_agent, root, task, seed)
        assert code == 0, out
        filed = (root / out["to"]).read_text(encoding="utf-8")
        if redact:
            assert not re.search(HOST_PATTERN, filed), filed
            assert filed == "Planned: <redacted> first, then <redacted>.\n"
        else:
            assert filed == factory._placeholders(reply, root)
    EOF
    grep -n "^S1\b\|^S1 =" tests/test_autopilot.py
Exit: 0
Output:
    779:S1, S2, S3 = "2026-11-21-1", "2026-11-21-2", "2026-11-21-3"

### Call 11

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py::test_autopilots_replies_are_filed_redacted tests/test_factory_seed.py::test_a_seed_spec_draft_is_filed_redacted 2>&1 | tail -15
Exit: 0
Output:
    E
    E             ## Design
    E
    E             One table, as Widget-42 keeps it.
    E
    E           assert not <re.Match object; span=(157, 166), match='Widget-42'>
    E            +  where <re.Match object; span=(157, 166), match='Widget-42'> = <function search at 0x1046b2700>('(?i)\\bwidget-\\d+\\b', '---\nid: NNN\nslug: keep-drafts\nkind: spec\n---\n\n# NNN — Keep reopened drafts · spec\n\n## Requireme
    E            +    where <function search at 0x1046b2700> = re.search

    tests/test_factory_seed.py:484: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_autopilots_replies_are_filed_redacted[True-wave]
    FAILED tests/test_autopilot.py::test_autopilots_replies_are_filed_redacted[True-intent]
    FAILED tests/test_factory_seed.py::test_a_seed_spec_draft_is_filed_redacted[True]
    3 failed, 3 passed in 3.04s

### Call 12

Command:
    sed -n 1030,1037p plugins/factory/README.md
Exit: 0
Output:
                                               # SDLC-BUSY-UNTIL (1-1440)

    [evidence]                                 # what an evidence record never holds, beyond a
                                               # credential, read from the base branch
    # redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
                                               # commands, output and whys, and in the filed
                                               # reply: text your own check
                                               # refuses in any committed file

### Call 13

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_autopilots_replies_are_filed_redacted tests/test_factory_seed.py::test_a_seed_spec_draft_is_filed_redacted
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 1.83s

### Call 14

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_factory_seed.py tests/test_evidence_record.py tests/test_machine.py -k "seed or redact or outside_a_change"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 86%]
    ...........                                                              [100%]
    83 passed in 93.72s (0:01:33)

### Call 15

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_autopilot.py tests/test_factory_seed.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_autopilot.py tests/test_factory_seed.py
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> tests/test_autopilot.py:3226:48
         |
    3225 | @pytest.mark.parametrize("redact", [True, False])
         - def test_autopilots_replies_are_filed_redacted(
         -     tmp_path, capsys, monkeypatch, task, redact
         - ) -> None:
    3226 + def test_autopilots_replies_are_filed_redacted(tmp_path, capsys, monkeypatch, task, redact) -> None:
    3227 |     """440: with the base branch's `[evidence] redact` set, the planner's `waves/wave-<n>.md` and
         |

    1 file would be reformatted, 2 files already formatted

### Call 16

Command:
    uv run --group dev ruff format tests/test_autopilot.py
Exit: 0
Output:
    1 file reformatted

### Call 17

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_autopilot.py tests/test_factory_seed.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_autopilot.py tests/test_factory_seed.py
Exit: 0
Output:
    3 files already formatted
    All checks passed!

### Call 18

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_autopilots_replies_are_filed_redacted tests/test_factory_seed.py::test_a_seed_spec_draft_is_filed_redacted
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 1.96s

### Call 19

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M tests/test_autopilot.py
     M tests/test_factory_seed.py
    ?? .sdlc/work/440-redact-autopilot-replies-and-seed-spec-drafts/

