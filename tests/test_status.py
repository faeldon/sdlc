"""`/sdlc:status` and `status --json` show the person's open instructions about the factory's
queue (434 R8), read from the supervisor ledger in the git common dir through
`factory_records.py`'s copies, writing nothing.
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load("sdlc_status_instructions", ROOT / "scripts" / "sdlc.py")

INTENT = """\
---
id: {id}
slug: {slug}
tier: 1
stage: build
created: 2026-12-18
updated: 2026-12-18
---

# {id} — {slug}

## Problem

Written.
"""


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _line(ident: str, words: str, names: list[str], until: str = "said", points=()) -> dict:
    return {"kind": "line", "id": ident, "at": "2026-12-18T01:00:00Z", "by": "person",
            "words": words, "names": names, "until": until, "points": list(points)}  # fmt: skip


def _repo(tmp_path: Path) -> Path:
    """A repo on `main` with change 008 open, 290 closed, and a ledger of five lines: S1 open, S2
    closed by the person, S3 closed by 290's landing, S4 open on a change that isn't, and S5 open
    until 008 lands."""
    root = tmp_path / "repo"
    folder = root / ".sdlc" / "work" / "008-reopen-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        INTENT.format(id="008", slug="reopen-drafts"), encoding="utf-8", newline="\n"
    )
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "commit", "-q", "--allow-empty", "-m", "Close 290-open-two")
    rows = [
        _line("S1", "land 008 alone first", ["008"], points=["after:2026-12-18-3"]),
        _line("S2", "closed by the person", ["008"]),
        {"kind": "close", "id": "S2", "at": "2026-12-18T02:00:00Z", "by": "person", "why": "said"},
        _line("S3", "wait for 290", ["008"], "lands:290"),
        _line("S4", "wait for a gone change", ["008"], "lands:777"),
        _line("S5", "wait for 008", ["2026-12-18-3"], "lands:008"),
    ]
    ledger = root / ".git" / "sdlc-factory-supervisor.jsonl"
    ledger.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8", newline="\n")
    return root


def _common(root: Path) -> dict[str, bytes]:
    common = root / ".git"
    return {p.name: p.read_bytes() for p in common.iterdir() if p.name.startswith("sdlc")}


def _status(root: Path, capsys, monkeypatch, *flags: str) -> str:
    monkeypatch.chdir(root)
    monkeypatch.setattr(sys, "argv", ["sdlc.py", "status", *flags])
    capsys.readouterr()
    sdlc.main()
    return capsys.readouterr().out


def test_status_lists_the_open_instructions(tmp_path, capsys, monkeypatch) -> None:
    """R8: *Your instructions* lists each open line with its id, words, names, condition and
    pointers, after Next up and before the gate queue; a line closed by `--close` or by landing
    is absent; and status writes nothing to the git common dir."""
    root = _repo(tmp_path)
    before = _common(root)
    out = _status(root, capsys, monkeypatch)
    assert "■ Your instructions: 3" in out, out
    section = out.split("■ Your instructions", 1)[1].split("\n■ ", 1)[0]
    assert "S1  land 008 alone first" in section and "names 008" in section, section
    assert "until said" in section and "→ after:2026-12-18-3" in section, section
    assert "S4" in section and "stale" in section, section
    assert "S5" in section and "until lands:008" in section, section
    assert "S2" not in section and "S3" not in section, section
    assert _common(root) == before, "status writes nothing to the git common dir"


def test_status_json_gives_the_same_list(tmp_path, capsys, monkeypatch) -> None:
    """R8: `status --json`'s `instructions` is the open lines; empty with no ledger."""
    root = _repo(tmp_path)
    data = json.loads(_status(root, capsys, monkeypatch, "--json"))
    got = {i["id"]: i for i in data["instructions"]}
    assert list(got) == ["S1", "S4", "S5"], got
    assert got["S1"]["names"] == ["008"] and got["S1"]["points"] == ["after:2026-12-18-3"]
    assert got["S4"]["stale"] is True and got["S1"]["stale"] is False
    assert got["S5"]["stale"] is False, "008 is open"
    (root / ".git" / "sdlc-factory-supervisor.jsonl").unlink()
    data = json.loads(_status(root, capsys, monkeypatch, "--json"))
    assert data["instructions"] == []
    out = _status(root, capsys, monkeypatch)
    assert "Your instructions" not in out


def _ranked(root: Path) -> None:
    """Three rows more on `_repo()`'s ledger (485): S6, ranked 2, and S7, ranked 1 over two lines
    with how-to-check words and nothing it names, as `instruct` writes them now; and a `set` row
    giving the old line S5 rank 2."""
    rows = [
        {**_line("S6", "ranked second", []), "until": None, "rank": 2, "check": None},
        {**_line("S7", "ranked first\nover two lines", []), "until": None, "rank": 1,
         "check": "count the seeds in ../other-repo/plan.md"},
        {"kind": "set", "id": "S5", "at": "2026-12-18T03:00:00Z", "by": "person", "rank": 2},
    ]  # fmt: skip
    ledger = root / ".git" / "sdlc-factory-supervisor.jsonl"
    with ledger.open("a", encoding="utf-8", newline="\n") as f:
        f.write("".join(json.dumps(r) + "\n" for r in rows))


def test_status_lists_ranked_lines_first(tmp_path, capsys, monkeypatch) -> None:
    """485 R8: `status --json`'s `instructions` and *Your instructions* give the ranked lines
    first, by rank and then by id, then the unranked by id; a `set` row's rank counts."""
    root = _repo(tmp_path)
    _ranked(root)
    data = json.loads(_status(root, capsys, monkeypatch, "--json"))
    got = [(i["id"], i["rank"]) for i in data["instructions"]]
    assert got == [("S7", 1), ("S5", 2), ("S6", 2), ("S1", None), ("S4", None)], got
    assert data["instructions"][0]["check"] == "count the seeds in ../other-repo/plan.md"
    section = _status(root, capsys, monkeypatch).split("■ Your instructions", 1)[1]
    section = section.split("\n■ ", 1)[0]
    at = [section.index(f"    {i}  ") for i in ("S7", "S5", "S6", "S1", "S4")]
    assert at == sorted(at), section


def test_status_prints_rank_words_and_check(tmp_path, capsys, monkeypatch) -> None:
    """485 R10: a ranked line prints its id, `#<rank>` and the first line of its words, each
    further line indented beneath, its how-to-check words on a line of their own, and no
    `names`, `until` or pointer it lacks; an old line prints as before."""
    root = _repo(tmp_path)
    _ranked(root)
    before = _common(root)
    out = _status(root, capsys, monkeypatch)
    lines = out.split("■ Your instructions: 5", 1)[1].split("\n■ ", 1)[0].splitlines()
    at = lines.index("    S7  #1  ranked first")
    assert lines[at + 1] == "        over two lines", lines
    assert lines[at + 2] == "        how to check: count the seeds in ../other-repo/plan.md"
    assert lines[at + 3].startswith("    S5  #2  wait for 008  · names 2026-12-18-3"), lines
    assert "    S6  #2  ranked second" in lines, lines
    s1 = next(ln for ln in lines if ln.startswith("    S1  "))
    assert s1 == "    S1  land 008 alone first  · names 008  · until said  → after:2026-12-18-3"
    assert _common(root) == before


STEPS = ["./setup.sh 292", "./admin.sh 292", "./mark-done.sh"]


def _deploys(root: Path) -> None:
    """Three open deploys in the record: 290's owed, written before steps were kept (463 R7),
    291's failed, 292's owed with three steps."""
    record = {
        "290-open-two": {"state": "owed", "command": "./admin.sh 290", "at": "t"},
        "291-open-three": {"state": "failed", "exit": 2, "line": "it broke", "at": "t"},
        "292-open-four": {"state": "owed", "steps": STEPS, "command": STEPS[0], "exit": 77,
                          "tail": {"stdout": [], "stderr": []}, "deploy_command": "make deploy",
                          "at": "t"},
    }  # fmt: skip
    path = root / ".git" / sdlc.DEPLOY_RECORD
    path.write_text(json.dumps(record), encoding="utf-8", newline="\n")


def test_status_shows_each_open_deploy_under_needs_you(tmp_path, capsys, monkeypatch) -> None:
    """448 R11: each entry in the deploy record is a Needs you line with its change, its state,
    the command or the line, and the way on; `--json` carries them as `deploys`, [] with none."""
    root = _repo(tmp_path)
    data = json.loads(_status(root, capsys, monkeypatch, "--json"))
    assert data["deploys"] == []
    _deploys(root)
    before = _common(root)
    data = json.loads(_status(root, capsys, monkeypatch, "--json"))
    got = {d["change"]: d for d in data["deploys"]}
    assert list(got) == ["290-open-two", "291-open-three", "292-open-four"]
    assert got["290-open-two"]["state"] == "owed"
    assert got["290-open-two"]["command"] == "./admin.sh 290"
    assert got["290-open-two"]["steps"] == ["./admin.sh 290"]
    assert got["291-open-three"]["line"] == "it broke"
    assert got["291-open-three"]["steps"] == []
    # 463 R8: every step, in order, with the deploy command that ran; no train names any.
    assert got["292-open-four"]["steps"] == STEPS
    assert got["292-open-four"]["deploy_command"] == "make deploy"
    assert not any(d["train"] for d in got.values())
    out = _status(root, capsys, monkeypatch)
    needs = out.split("■ Needs you", 1)[1]
    owed = next(ln for ln in needs.splitlines() if "290-open-two" in ln)
    assert "owed" in owed and "./admin.sh 290" in owed and "sdlc.py deployed 290" in owed
    failed = next(ln for ln in needs.splitlines() if "291-open-three" in ln)
    assert "failed" in failed and "it broke" in failed and "sdlc.py deployed 291" in failed
    steps = next(ln for ln in needs.splitlines() if "292-open-four" in ln)
    at = [steps.index(s) for s in [*STEPS, "sdlc.py deployed 292"]]
    assert at == sorted(at), steps
    assert "/sdlc-factory:land" not in needs
    assert _common(root) == before, "status writes nothing to the git common dir"


def test_status_names_the_landing_when_a_train_holds_the_deploy(
    tmp_path, capsys, monkeypatch
) -> None:
    """463 R8: with the factory's train state naming the change in its `order`, its deploy's way
    on ends with `/sdlc-factory:land`; a state that won't read names no train."""
    root = _repo(tmp_path)
    _deploys(root)
    state = root / ".git" / sdlc.factory_records.TRAIN_STATE
    state.write_text(json.dumps({"order": ["292-open-four"], "changes": {}}), encoding="utf-8")
    before = _common(root)
    data = json.loads(_status(root, capsys, monkeypatch, "--json"))
    got = {d["change"]: d for d in data["deploys"]}
    assert got["292-open-four"]["train"] is True and got["290-open-two"]["train"] is False
    assert got["292-open-four"]["said"].endswith(", then /sdlc-factory:land")
    out = _status(root, capsys, monkeypatch)
    line = next(ln for ln in out.splitlines() if "292-open-four" in ln)
    assert line.endswith("then sdlc.py deployed 292, then /sdlc-factory:land"), line
    assert _common(root) == before
    state.write_text('{"order": ["292-open-four"]}', encoding="utf-8")
    got = json.loads(_status(root, capsys, monkeypatch, "--json"))["deploys"]
    assert not any(d["train"] for d in got)
