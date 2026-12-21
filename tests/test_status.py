"""`/sdlc:status` and `status --json` show the person's open instructions about the factory's
queue (434 R8), read from the supervisor ledger in the git common dir through
`run_records.py`'s copies, writing nothing.
"""

from __future__ import annotations

import importlib.util
import json
import os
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
    assert "clarified from" not in section, "a line from before 497 prints as it did"
    data = json.loads(_status(root, capsys, monkeypatch, "--json"))
    assert [i["clarified_from"] for i in data["instructions"]] == [None, None, None], data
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


def test_status_leads_with_the_name(tmp_path, capsys, monkeypatch) -> None:
    """494: `status --json` gives each line's `name`, null with none; *Your instructions* leads a
    named line with its name, the person's words indented beneath, every line of them, and a line
    with none prints as before."""
    root = _repo(tmp_path)
    rows = [
        {**_line("S6", "Okay, start the newer\nmilestone goals.", ["008"]), "until": None,
         "rank": 1, "check": "count them", "name": "Build the newer milestones"},
        {"kind": "set", "id": "S1", "at": "2026-12-18T03:00:00Z", "by": "person",
         "name": "Land 008 first"},
    ]  # fmt: skip
    ledger = root / ".git" / "sdlc-factory-supervisor.jsonl"
    with ledger.open("a", encoding="utf-8", newline="\n") as f:
        f.write("".join(json.dumps(r) + "\n" for r in rows))
    data = json.loads(_status(root, capsys, monkeypatch, "--json"))
    got = {i["id"]: i["name"] for i in data["instructions"]}
    assert got == {"S6": "Build the newer milestones", "S1": "Land 008 first", "S4": None,
                   "S5": None}, got  # fmt: skip
    out = _status(root, capsys, monkeypatch)
    lines = out.split("■ Your instructions: 4", 1)[1].split("\n■ ", 1)[0].splitlines()
    at = lines.index("    S6  #1  Build the newer milestones  · names 008")
    assert lines[at + 1 : at + 4] == [
        "        Okay, start the newer", "        milestone goals.",
        "        how to check: count them"], lines  # fmt: skip
    s1 = lines.index("    S1  Land 008 first  · names 008  · until said  → after:2026-12-18-3")
    assert lines[s1 + 1] == "        land 008 alone first", lines
    assert any(ln.startswith("    S4  ") and "Land" not in ln for ln in lines), lines


def test_status_shows_a_clarified_instructions_own_words(tmp_path, capsys, monkeypatch) -> None:
    """497 R8: a clarified line prints the person's own words as `clarified from: <first line>`
    under its words and above its how-to-check line, each further line of them indented
    beneath; a line without them prints as before."""
    root = _repo(tmp_path)
    rows = [
        {
            **_line("S6", "land 008 first\nthen the rest", []),
            "until": None,
            "rank": 1,
            "check": "count the open changes",
            "clarified_from": "that one first\nlike I said",
        }
    ]
    ledger = root / ".git" / "sdlc-factory-supervisor.jsonl"
    with ledger.open("a", encoding="utf-8", newline="\n") as f:
        f.write("".join(json.dumps(r) + "\n" for r in rows))
    out = _status(root, capsys, monkeypatch)
    lines = out.split("■ Your instructions: 4", 1)[1].split("\n■ ", 1)[0].splitlines()
    at = lines.index("    S6  #1  land 008 first")
    assert lines[at + 1 : at + 5] == [
        "        then the rest",
        "        clarified from: that one first",
        "        like I said",
        "        how to check: count the open changes",
    ], lines
    s1 = next(ln for ln in lines if ln.startswith("    S1  "))
    assert s1 == "    S1  land 008 alone first  · names 008  · until said  → after:2026-12-18-3"
    assert sum("clarified from" in ln for ln in lines) == 1, lines


AT = "2026-12-20T04:41:00+00:00"
TAIL = {"stdout": ["set up", "<b>bold</b>  spaced", "SDLC-OWED: ./admin.sh 291"],
        "stderr": ["warned", '{"run": "./admin.sh 291"}']}  # fmt: skip


def _deploys(root: Path) -> None:
    """Three open deploys in the record: 290's deploying (its lock as the test leaves it),
    291's stopped with its tail, 292's stopped before it ran."""
    record = {
        "290-open-two": {"state": "deploying", "command": "make deploy 290", "at": AT},
        "291-open-three": {"state": "stopped", "command": "make deploy 291", "exit": 77,
                           "line": '{"run": "./admin.sh 291"}', "tail": TAIL, "at": AT},
        "292-open-four": {"state": "stopped", "command": "make deploy 292", "exit": None,
                          "why": "the push was refused", "at": AT},
    }  # fmt: skip
    path = root / ".git" / sdlc.DEPLOY_RECORD
    path.write_text(json.dumps(record), encoding="utf-8", newline="\n")


def _hold(root: Path, change: str) -> int:
    """`change`'s deploy lock, held as its close would hold it, until the descriptor is closed."""
    fd = os.open(root / ".git" / sdlc.DEPLOY_LOCK.format(change), os.O_RDWR | os.O_CREAT, 0o644)
    assert sdlc._try_lock(fd)
    return fd


def _section(out: str, name: str) -> list[str]:
    """The lines of `status`'s section `name`, its heading included, up to the next one."""
    lines = out.split(f"\n■ {name}", 1)[1].split("\n■ ", 1)[0]
    return f"■ {name}{lines}".splitlines()


def test_a_running_deploy_is_landing_not_needs_you(tmp_path, capsys, monkeypatch) -> None:
    """488 R9: a deploy whose close holds its lock prints under Landing, counted there and never
    in Needs you; with its lock free, the same entry is a close that stopped, under Needs you;
    `--json` carries each with `running`, [] with none; status writes nothing."""
    root = _repo(tmp_path)
    assert json.loads(_status(root, capsys, monkeypatch, "--json"))["deploys"] == []
    _deploys(root)
    fd = _hold(root, "290-open-two")
    try:
        before = _common(root)
        data = json.loads(_status(root, capsys, monkeypatch, "--json"))
        out = _status(root, capsys, monkeypatch)
        assert _common(root) == before, "status writes nothing to the git common dir"
    finally:
        os.close(fd)
    got = {d["change"]: d for d in data["deploys"]}
    assert list(got) == ["290-open-two", "291-open-three", "292-open-four"]
    assert got["290-open-two"]["running"] is True and got["291-open-three"]["running"] is False
    running = "290-open-two's deploy is running since 04:41 UTC: make deploy 290"
    landing, needs = _section(out, "Landing"), _section(out, "Needs you")
    assert landing[0] == "■ Landing: 1" and f"  ⧗ {running}" in landing, landing
    assert needs[0] == "■ Needs you: 2" and not any("290-open-two" in ln for ln in needs), needs
    out = _status(root, capsys, monkeypatch)
    landing, needs = _section(out, "Landing"), _section(out, "Needs you")
    assert landing[0] == "■ Landing: 0" and not any("290-open-two" in ln for ln in landing)
    crashed = "290-open-two's close stopped before its deploy finished: rerun /sdlc:close 290"
    assert needs[0] == "■ Needs you: 3" and f"  ⧗ {crashed}" in needs, needs


def test_an_entry_in_a_state_status_never_writes_is_needs_you(
    tmp_path, capsys, monkeypatch
) -> None:
    """503 R4: an entry only an earlier plugin wrote (`pending`, with its `steps` and
    `deploy_command`) is in `--json`'s `deploys` as `deploys_of()` gives it, and printed by its
    stopped line under Needs you, counted there and never under Landing; status writes nothing."""
    root = _repo(tmp_path)
    entry = {"state": "pending", "command": "make deploy 293", "steps": ["make deploy 293"],
             "deploy_command": "make deploy 293", "at": AT}  # fmt: skip
    path = root / ".git" / sdlc.DEPLOY_RECORD
    path.write_text(json.dumps({"293-open-five": entry}), encoding="utf-8", newline="\n")
    before = _common(root)
    data = json.loads(_status(root, capsys, monkeypatch, "--json"))
    out = _status(root, capsys, monkeypatch)
    assert _common(root) == before, "status writes nothing to the git common dir"
    assert data["deploys"] == sdlc.deploys_of(root)
    said = ("293-open-five's deploy stopped (no exit); once you've done what it says, "
            "sdlc.py deployed 293")  # fmt: skip
    [d] = data["deploys"]
    assert (d["state"], d["running"], d["said"]) == ("pending", False, said), d
    landing, needs = _section(out, "Landing"), _section(out, "Needs you")
    assert landing[0] == "■ Landing: 0" and not any("293-open-five" in ln for ln in landing)
    assert needs[0] == "■ Needs you: 1" and f"  ⧗ {said}" in needs, needs


def test_a_waiting_deploy_is_needs_you(tmp_path, capsys, monkeypatch) -> None:
    """516 R7: a deploy that handed the rest to the person is a Needs you line, never `stopped`:
    waiting on you, with the command it printed, then its kept lines under it; `--json` carries
    its `person_command`."""
    root = _repo(tmp_path)
    tail = {"stdout": ['{"command": "! make deploy -- 294"}'], "stderr": ["make: Error 77"]}
    entry = {"state": "waiting", "command": "make deploy 294", "exit": 77, "line": "make: Error 77",
             "tail": tail, "person_command": "! make deploy -- 294", "at": AT}  # fmt: skip
    path = root / ".git" / sdlc.DEPLOY_RECORD
    path.write_text(json.dumps({"294-open-six": entry}), encoding="utf-8", newline="\n")
    [d] = json.loads(_status(root, capsys, monkeypatch, "--json"))["deploys"]
    assert (d["state"], d["person_command"]) == ("waiting", "! make deploy -- 294"), d
    needs = _section(_status(root, capsys, monkeypatch), "Needs you")
    said = ("294-open-six's deploy is waiting on you (exit 77): ! make deploy -- 294; once you've "
            "done it, sdlc.py deployed 294")  # fmt: skip
    assert needs[0] == "■ Needs you: 1" and f"  ⧗ {said}" in needs, needs
    assert not any("stopped" in ln for ln in needs), needs
    at = needs.index(f"  ⧗ {said}")
    assert needs[at + 1 : at + 3] == ["      stdout:", f"        {tail['stdout'][0]}"], needs


def test_a_stopped_deploy_shows_its_last_lines(tmp_path, capsys, monkeypatch) -> None:
    """488 R9: a stopped deploy is a Needs you line followed by its kept tail, indented and
    exactly as kept, stdout's then stderr's, each under its stream's name; one that never ran
    has no tail to show."""
    root = _repo(tmp_path)
    _deploys(root)
    needs = _section(_status(root, capsys, monkeypatch), "Needs you")
    said = ('291-open-three\'s deploy stopped (exit 77): {"run": "./admin.sh 291"}; once you\'ve '
            "done what it says, sdlc.py deployed 291")  # fmt: skip
    at = needs.index(f"  ⧗ {said}")
    shown = ["      stdout:", *(f"        {ln}" for ln in TAIL["stdout"]),
             "      stderr:", *(f"        {ln}" for ln in TAIL["stderr"])]  # fmt: skip
    assert needs[at + 1 : at + 1 + len(shown)] == shown, needs
    never = ("292-open-four's deploy stopped (never ran: the push was refused); once you've done "
             "what it says, sdlc.py deployed 292")  # fmt: skip
    after = needs[needs.index(f"  ⧗ {never}") + 1 :]
    assert not after or not after[0].startswith("      "), needs


def test_status_names_the_landing_when_a_train_holds_the_deploy(
    tmp_path, capsys, monkeypatch
) -> None:
    """463 R8: with the factory's train state naming the change in its `order`, its deploy's way
    on ends with `/sdlc-factory:land`; a state that won't read names no train."""
    root = _repo(tmp_path)
    _deploys(root)
    state = root / ".git" / sdlc.run_records.TRAIN_STATE
    state.write_text(json.dumps({"order": ["292-open-four"], "changes": {}}), encoding="utf-8")
    before = _common(root)
    data = json.loads(_status(root, capsys, monkeypatch, "--json"))
    got = {d["change"]: d for d in data["deploys"]}
    assert got["292-open-four"]["train"] is True and got["291-open-three"]["train"] is False
    assert got["292-open-four"]["said"].endswith(", then /sdlc-factory:land")
    out = _status(root, capsys, monkeypatch)
    line = next(ln for ln in out.splitlines() if "292-open-four" in ln)
    assert line.endswith("sdlc.py deployed 292, then /sdlc-factory:land"), line
    assert _common(root) == before
    state.write_text('{"order": ["292-open-four"]}', encoding="utf-8")
    got = json.loads(_status(root, capsys, monkeypatch, "--json"))["deploys"]
    assert not any(d["train"] for d in got)
