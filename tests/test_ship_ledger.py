"""254: `sdlc.py ship` and a factory run's ledger. A run that stopped before its approver can leave
open defaults in `decisions.md`; ship refuses while one is unanswered, and `--confirmed` ticks the
ones the person's yes confirmed, exactly as the factory's landing ticks them."""

from __future__ import annotations

import importlib.util
import subprocess
from pathlib import Path

import intents
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load("sdlc_ship_ledger", ROOT / "scripts" / "sdlc.py")
factory = _load("factory_ship_ledger", ROOT / "plugins" / "factory" / "scripts" / "factory.py")

# What /sdlc:intent writes, so the output checks (428) pass: `intents.written()`.
INTENT = intents.written(
    """\
---
id: 001
slug: reopen-drafts
tier: 1
impact: patch
stage: build
created: 2026-10-01
updated: 2026-10-01
idea:
depends_on:
---

# 001 — Reopen drafts
"""
)

# Two open defaults, an open look that is history, a superseded line and one already confirmed.
LEDGER = (
    "# Decisions\n\n"
    "- [ ] D1 (builder, default): Page the list at 50?\n"
    "  - OPTION: 50 — one screen's worth\n"
    "  - WHY: the spec's list view shows 50\n"
    "- [x] D2 (builder, default): Keep the badge? → superseded by D3\n"
    "- [ ] D3 (code, default): Drop the badge on a shipped card?   \n"
    "- [ ] D4 (approver round 1, look): The drawer's spacing\n"
    "- [x] D5 (builder, default): Name it drafts? → decided: the assumed default, confirmed when "
    "landing\n"
)
BLOCKING = "- [ ] D6 (builder, blocking): Keep drafts forever?\n"

# The landing's own tick of an open default (`landing.py`), as written there.
LANDING_TICK = 'lines[i] = "- [x]" + line.rstrip()[5:] + records.DECIDED + records.CONFIRMED'


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    )
    return out.stdout.strip()


@pytest.fixture
def change(tmp_path: Path) -> tuple[Path, Path]:
    """A repo on a change's branch whose folder holds an intent and a run's ledger, committed."""
    root = tmp_path / "repo"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "checkout", "-q", "-b", "001-reopen-drafts")
    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(INTENT, encoding="utf-8")
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "work")
    return root, folder


def _stage(folder: Path) -> str:
    return (folder / "intent.md").read_text(encoding="utf-8").split("stage: ")[1].split()[0]


def _landing_tick(line: str) -> str:
    """What `landing.py`'s tick gives for `line`: its own expression, read from its source."""
    source = (ROOT / "plugins" / "factory" / "scripts" / "landing.py").read_text(encoding="utf-8")
    assert LANDING_TICK in source, "the landing's tick moved: compare against its new form"
    expression = LANDING_TICK.split(" = ", 1)[1]
    return eval(expression, {"records": factory.run_records, "line": line})


def test_ship_refuses_an_open_ledger_line_then_ships_once_each_is_answered(change, capsys) -> None:
    """254 R7: an open default or blocking line refuses, naming each by id and line, before
    anything is written; an open look line never does."""
    root, folder = change
    (folder / "decisions.md").write_text(LEDGER + BLOCKING, encoding="utf-8", newline="\n")
    before = (folder / "decisions.md").read_bytes()
    assert sdlc.cmd_ship(root, "001", confirmed=["D1"]) == 1
    err = capsys.readouterr().err
    assert "D3" in err and "decisions.md:7" in err and "D6" in err and "decisions.md:10" in err
    assert "D1 " not in err and "D4" not in err, "named or a look: never refused"
    assert "--confirmed" in err and "→ decided:" in err and err.rstrip().endswith("Not stamping.")
    assert _stage(folder) == "build" and (folder / "decisions.md").read_bytes() == before
    # The person answers D3 and the blocking line by hand; D1 is confirmed; D4, a look, stays.
    text = (folder / "decisions.md").read_text(encoding="utf-8")
    old = "- [ ] D3 (code, default): Drop the badge on a shipped card?   "
    text = text.replace(old, old.rstrip().replace("[ ]", "[x]") + " → decided: keep")
    text = text.replace(BLOCKING, BLOCKING.replace("[ ]", "[x]").rstrip() + " → decided: 30\n")
    (folder / "decisions.md").write_text(text, encoding="utf-8", newline="\n")
    assert sdlc.cmd_ship(root, "001", confirmed=["D1"]) == 0, capsys.readouterr().err
    assert _stage(folder) == "shipped"
    assert "- [ ] D4 (approver round 1, look)" in (folder / "decisions.md").read_text("utf-8")


def test_ship_refuses_a_garbled_open_box(change, capsys) -> None:
    """254 R7: an open box the ledger can't read is never shipped past."""
    root, folder = change
    (folder / "decisions.md").write_text(
        LEDGER.replace("- [ ] D3", "- [x] D3") + "- [ ] keep drafts?\n", encoding="utf-8"
    )
    assert sdlc.cmd_ship(root, "001", confirmed=["D1"]) == 1
    assert sdlc.run_records.GARBLED_LEDGER in capsys.readouterr().err
    assert _stage(folder) == "build"


def test_ship_confirmed_ticks_exactly_as_the_landing_does(change, capsys) -> None:
    """254 R8: each named open default is ticked as the landing ticks it, every other byte kept,
    and `autonomy_counts()` reads it as confirmed."""
    root, folder = change
    before = LEDGER.splitlines(keepends=True)
    assert sdlc.cmd_ship(root, "001", confirmed=["D1", "D3"]) == 0, capsys.readouterr().err
    after = (folder / "decisions.md").read_bytes().decode("utf-8").splitlines(keepends=True)
    assert len(after) == len(before)
    for old, new in zip(before, after, strict=True):
        if old.startswith("- [ ] D1") or old.startswith("- [ ] D3"):
            assert new == _landing_tick(old.rstrip("\n")) + "\n"
        else:
            assert new == old
    assert after[2].rstrip("\n") == (
        "- [x] D1 (builder, default): Page the list at 50? → decided: the assumed default, "
        "confirmed when landing"
    )
    files = {"decision.md": "DECISION: READY\n", "decisions.md": "".join(after)}
    counts = sdlc.run_records.autonomy_counts(files.get, lambda rel: "")
    assert counts["defaults"]["confirmed"] == 3 and counts["defaults"]["open"] == 0


@pytest.mark.parametrize(
    "named, ledger",
    [
        (["D1", "D3", "D6"], LEDGER + BLOCKING),
        (["D1", "D3", "D9"], LEDGER),
        (["D1", "D3", "D4"], LEDGER),
        (["D1", "D3", "D2"], LEDGER),
    ],
    ids=["blocking", "unknown", "look", "superseded"],
)
def test_ship_confirmed_refuses_a_blocking_or_unknown_id(change, capsys, named, ledger) -> None:
    """254 R8: `--confirmed` names only an open default, or one the landing's tick already
    confirmed, and refuses anything else before writing."""
    root, folder = change
    (folder / "decisions.md").write_text(ledger, encoding="utf-8", newline="\n")
    assert sdlc.cmd_ship(root, "001", confirmed=named) == 1
    err = capsys.readouterr().err
    assert f"--confirmed {named[-1]}: not an open default" in err and "Not stamping." in err
    assert (folder / "decisions.md").read_text(encoding="utf-8") == ledger
    assert _stage(folder) == "build"


def test_ship_confirmed_is_harmless_on_a_rerun(change, capsys) -> None:
    """254 R8: a second run with the same ids neither refuses nor ticks twice; D5, confirmed by a
    landing, may be named too."""
    root, folder = change
    assert sdlc.cmd_ship(root, "001", confirmed=["D1", "D3", "D5"]) == 0
    once = (folder / "decisions.md").read_bytes()
    assert sdlc.cmd_ship(root, "001", confirmed=["D1", "D3", "D5"]) == 0, capsys.readouterr().err
    assert (folder / "decisions.md").read_bytes() == once
    assert once.decode("utf-8").count("confirmed when landing") == 3


def test_ship_takes_confirmed_on_its_command_line(change, capsys, monkeypatch) -> None:
    """254 R8: `--confirmed D1,D3`, split as `--fixed` is."""
    root, folder = change
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "ship", "001", "--confirmed", "D1, D3"])
    assert sdlc.main() == 0, capsys.readouterr().err
    assert "- [ ]" not in (folder / "decisions.md").read_text("utf-8").replace("- [ ] D4", "")


def test_a_change_without_a_ledger_ships_as_before(change, capsys) -> None:
    """254 R10: no `decisions.md`, nothing asked of it; `--confirmed` naming one refuses."""
    root, folder = change
    (folder / "decisions.md").unlink()
    assert sdlc.cmd_ship(root, "001", confirmed=["D1"]) == 1
    assert "--confirmed D1: not an open default" in capsys.readouterr().err
    assert sdlc.cmd_ship(root, "001") == 0
    assert _stage(folder) == "shipped"
