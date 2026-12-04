# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 975a950a-de04-48b6-b046-a84779cc647e
Task: build

### Call 1

Command:
    ls .sdlc/work/282-spec-writer-unwrapped-draft && cat .sdlc/work/282-spec-writer-unwrapped-draft/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - The spec-writer's brief says to return the draft as plain text: no code fence around it, and
      nothing before its opening `---` but an optional preamble line.
    - A test in `tests/test_factory_agent.py` (or the brief's pin) fails if the brief stops saying it.
    - `split_draft()`'s handling of a wrapped reply (266) stays, for a writer that wraps anyway.
    - **Moves O6:** a spec draft reaches its person as written, without a recheck run.

    ## Approach

    - One sentence in `spec-writer.md`'s *What you return*: never wrap the spec, or the questions, in a
      fence.
    - One test that pins the sentence.

    ## Constraints

    - `split_draft()` and `_wrapped_end()` are unchanged.
    - The spec template and the reply's `---` separator are unchanged.
    ?? .sdlc/work/282-spec-writer-unwrapped-draft/
    3a0763a File 2026-12-04-59, 2026-12-04-60
    485df65 Close 268-train-retries-index-lock
    15be73a A landing train waits out git's lock instead of calling it a refusal

### Call 2

Command:
    grep -n "What you return" -A30 plugins/factory/agents/spec-writer.md; grep -rn "spec-writer.md\|spec_writer" tests/*.py | head -20
Exit: 0
Output:
    63:## What you return
    64-
    65-The complete `spec.md`, frontmatter included and unchanged from the scaffold, every `<...>` prompt
    66-replaced, with nothing before its opening `---`. Then, after a line holding only `---`, outside any
    67-fenced block, a short list of the open questions you resolved (each with its answer) and those you
    68-left for the person. The script cuts the draft at the last such line, so a `---` inside a fence is
    69-safe, and one outside a fence in the body would be read as the separator: the spec has none.
    70-
    71-Never write or edit a file, commit, or run anything that changes the worktree.
    tests/test_factory_agent.py:995:def test_a_revision_reaches_the_same_spec_writer_through_the_ledger(tmp_path, capsys, claude):
    tests/test_modules.py:872:def test_spec_sessions_is_the_spec_writers_file() -> None:
    tests/test_skills.py:2315:def test_factory_spec_brings_the_change_up_to_date_before_its_spec_writer() -> None:
    tests/test_skills.py:2342:def test_build_brings_the_change_up_to_date_before_its_spec_writer() -> None:
    tests/test_skills.py:2378:        FACTORY / "agents" / "spec-writer.md",

### Call 3

Command:
    grep -n "def split_draft" -A45 plugins/factory/scripts/factory.py; grep -n "def _wrapped_end" -A25 plugins/factory/scripts/factory.py; grep -n "agents.*\.md\").read_text\|AGENTS = \|def test_.*brief" tests/test_factory_agent.py | head
Exit: 0
Output:
    5947-    draft, so it never ends the wrapper (246)."""
    5948-    before = [i for i in range(start) if lines[i].strip()]
    5949-    m = FENCE_MARK_RE.match(lines[before[-1]].rstrip("\r\n")) if before else None
    5950-    if not m:
    5951-        return None
    5952-    fence = m.group(1)
    5953-    for i in range(closing + 1, len(lines)):
    5954-        c = FENCE_MARK_RE.match(lines[i].rstrip("\r\n"))
    5955-        if not c or c.group(1)[0] != fence[0] or len(c.group(1)) < len(fence) or c.group(2).strip():
    5956-            continue
    5957-        after = next((j for j in range(i + 1, len(lines)) if lines[j].strip()), None)
    5958-        if after is None:
    5959-            return i, None
    5960-        if lines[after].rstrip("\r\n") == "---":
    5961-            return i, after
    5962-    return None
    5963-
    5964-
    5965-def mend_round(state: dict, role: str) -> int:
    5966-    """The round a mend for `role` answers for: the builder's report's, or the last review's."""

### Call 4

Command:
    sed -n 2365,2400p tests/test_skills.py; grep -n "^FACTORY\|^import\|^from\|split_draft" tests/test_factory_agent.py | head -30
Exit: 0
Output:
            tail = "<" if subject.endswith(" ") else '"'
            assert f'-m "{subject}{tail}' in text, subject

    8:from __future__ import annotations
    10:import json
    11:import re
    12:import subprocess
    13:import sys
    14:from datetime import datetime
    15:from pathlib import Path
    17:import pytest
    18:from factory_helpers import (
    788:def test_split_draft_cuts_at_the_last_separator_outside_a_fence() -> None:
    790:    preamble, draft, questions = factory.split_draft(FENCED_REPLY)
    809:def test_split_draft_without_a_separator_keeps_the_whole_draft(reply, expected) -> None:
    810:    assert factory.split_draft(reply) == expected
    839:def test_split_draft_reads_a_draft_wrapped_in_a_fence(draft) -> None:
    843:    preamble, got, questions = factory.split_draft(reply)
    864:def test_split_draft_wrapped_edges(reply, expected) -> None:
    867:    assert factory.split_draft(reply) == expected

### Call 5

Command:
    sed -n 18,40p tests/test_factory_agent.py; sed -n 860,880p tests/test_factory_agent.py
Exit: 0
Output:
        ],
        ids=["wrapped-no-questions", "wrapper-never-closed"],
    )
    def test_split_draft_wrapped_edges(reply, expected) -> None:
        """266: a wrapper with nothing after it leaves no questions; one never closed is read as if
        there were none."""
        assert factory.split_draft(reply) == expected


    def test_the_spec_draft_is_written_whole_to_runs(tmp_path, capsys, claude, monkeypatch) -> None:
        """105 R1: the draft and its questions go to `runs/`, byte for byte; spec.md is untouched and
        the JSON names the files, never carrying the draft itself."""
        root = _change(tmp_path, tier=2, stage="plan")
        folder = root / ".sdlc" / "work" / NAME
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", FENCED_REPLY)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
        assert code == 0, out
        assert claude()[-1]["argv"][3] == "sdlc-factory:spec-writer"
        assert out["to"] == f".sdlc/work/{NAME}/runs/spec-draft.md"
        assert out["questions"] == f".sdlc/work/{NAME}/runs/spec-questions.md"

### Call 6

Command:
    uv run --group dev pytest tests/test_factory_agent.py::test_the_spec_writer_is_told_not_to_wrap_its_draft -q
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 53ms
    F                                                                        [100%]
    =================================== FAILURES ===================================
    ______________ test_the_spec_writer_is_told_not_to_wrap_its_draft ______________

        def test_the_spec_writer_is_told_not_to_wrap_its_draft() -> None:
            """282: a wrapped draft is one shape away from a cut one, so the spec-writer's brief says to
            return the spec and its questions unwrapped, with at most a preamble line before the spec."""
            brief = (FACTORY_PY.parent.parent / "agents" / "spec-writer.md").read_text(encoding="utf-8")
            returned = " ".join(brief.split("## What you return", 1)[1].split())
    >       assert "never wrap the spec, or the questions, in a code fence" in returned
    E       AssertionError: assert 'never wrap the spec, or the questions, in a code fence' in 'The complete `spec.md`, frontmatter included and unchanged from the scaffold, every `<...>` prompt replaced, with not...ad as the separator: the spe

    tests/test_factory_agent.py:875: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_agent.py::test_the_spec_writer_is_told_not_to_wrap_its_draft
    1 failed in 2.35s

### Call 7

Command:
    uv run --group dev pytest tests/test_factory_agent.py -q -k "spec_writer_is_told or split_draft"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ............                                                             [100%]
    12 passed, 102 deselected in 0.49s

### Call 8

Command:
    grep -rn "nothing before its opening\|spec-writer.md" tests/ evals/ plugins/factory/README.md docs/ 2>/dev/null | grep -v "^tests/test_factory_agent.py:87" | head; uv run --group dev ruff check tests/test_factory_agent.py && uv run --group dev ruff format --check tests/test_factory_agent.py
Exit: 0
Output:
    tests/test_skills.py:2378:        FACTORY / "agents" / "spec-writer.md",
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

### Call 9

Command:
    uv run --group dev pytest tests/test_skills.py -q -n auto && git status --short
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 14%]
    ........................................................................ [ 28%]
    ........................................................................ [ 42%]
    ........................................................................ [ 56%]
    ........................................................................ [ 71%]
    ........................................................................ [ 85%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    507 passed in 8.45s
     M plugins/factory/agents/spec-writer.md
     M tests/test_factory_agent.py
    ?? .sdlc/work/282-spec-writer-unwrapped-draft/

## Run 2

Session: 975a950a-de04-48b6-b046-a84779cc647e
Task: mend

### Call 1

Command:
    uv run --group dev ruff check tests/test_factory_agent.py && uv run --group dev ruff format --check tests/test_factory_agent.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

