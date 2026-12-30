"""The nits ship approved unfixed, `[nit]` entries in work/inbox.md. `nits` lists them, `vet`
audits them, `retro` counts them by theme and age, and release, publish and measuring never look."""

from __future__ import annotations

import contextlib
import importlib.util
import json
import re
import subprocess
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_nits", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

GOOD = """\
# Inbox

> The note.

## [2026-10-04-1] [nit] A registry that isn't UTF-8 crashes status

What's wrong.

Theme: robustness
Paths: scripts/sdlc.py
Cost: S
Value: med
Raised by: 003-test-lifetimes (correctness)

## [2026-10-05-1] [seed] Not a nit

Why.

## [2026-10-10-1] [nit] Timed-out output kept as bytes

Theme: robustness
Paths: scripts/
Cost: S
Value: low
Raised by: 005-acceptance-checks (correctness)

## [2026-10-20-1] [nit] An idiom

Theme: style
Paths: tests/test_defaults.py, docs/
Cost: M
Value: low
Raised by: 009-drift-message (cost)
"""

INTENT = """\
---
id: 001
slug: reopen-drafts
tier: 1
impact:
stage: plan
created: 2026-10-01
updated: 2026-10-01
idea:
depends_on:
---

# 001 — Reopen drafts
"""


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    )
    return out.stdout.strip()


def _repo(tmp_path: Path, nits: str | None = None) -> Path:
    root = tmp_path / "repo"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    if nits is not None:
        (root / ".sdlc" / "work" / "inbox.md").write_text(nits, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _nits(root: Path, capsys, *args: str) -> tuple[int, dict]:
    touching = list(args[args.index("--touching") + 1 :]) if "--touching" in args else None
    change = args[args.index("--change") + 1] if "--change" in args else None
    code = sdlc.cmd_nits(root, touching, change)
    return code, json.loads(capsys.readouterr().out)


def test_a_register_reads_as_its_entries(tmp_path: Path) -> None:
    root = _repo(tmp_path, GOOD)
    nits, problems = sdlc.nit_entries(root)
    assert problems == []
    assert [n["id"] for n in nits] == ["2026-10-04-1", "2026-10-10-1", "2026-10-20-1"]
    first = nits[0]
    assert first["theme"] == "robustness" and first["by"] == "003-test-lifetimes"
    assert first["raised"] == "2026-10-04" and first["pass"] == "correctness"
    assert first["paths"] == ["scripts/sdlc.py"] and first["text"] == "What's wrong."
    assert (first["cost"], first["value"]) == ("S", "med")
    assert nits[2]["paths"] == ["tests/test_defaults.py", "docs/"]


def test_no_register_is_no_nits_and_no_problem(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    assert sdlc.nit_entries(root) == ([], [])
    code, out = _nits(root, capsys)
    assert code == 0 and out["nits"] == [] and out["problems"] == []
    assert not any(p["kind"] == "nits" for p in sdlc.analyze(root)["problems"])


def test_the_template_alone_holds_no_entry(tmp_path: Path) -> None:
    root = _repo(tmp_path, (ROOT / "templates" / "inbox.md").read_text(encoding="utf-8"))
    assert sdlc.nit_entries(root) == ([], [])


def test_each_malformed_entry_is_a_problem_check_reports(tmp_path: Path) -> None:
    bad = GOOD + (
        "\n## [2026-13-40-1] [nit] Missing and wrong\n\nRaised by: yesterday\n"
        "Cost: L\nValue: high\n"
    )
    root = _repo(tmp_path, bad)
    problems = sdlc.nit_entries(root)[1]
    assert "2026-13-40-1: '2026-13-40' isn't a date" in problems
    assert "2026-13-40-1 has no `Theme:` line" in problems
    assert "2026-13-40-1 has no `Raised by: NNN-slug (pass)` line" in problems
    assert "2026-13-40-1 has no `Paths:` line" in problems
    assert any(p.startswith("2026-13-40-1: Cost must be one of S|M") for p in problems)
    assert any(p.startswith("2026-13-40-1: Value must be one of med|low") for p in problems)
    found = [p for p in sdlc.analyze(root)["problems"] if p["kind"] == "nits"]
    assert len(found) == len(problems) and all(p["dir"] == ".sdlc/work/inbox.md" for p in found)


def test_a_register_that_isnt_utf8_is_a_problem_not_a_crash(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    (root / ".sdlc" / "work" / "inbox.md").write_bytes(b"# Inbox\n\n\xff\xfe\n")
    nits, problems = sdlc.nit_entries(root)
    assert nits == [] and problems and problems[0].startswith("can't be read")


def test_touching_keeps_the_nits_on_those_paths(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, GOOD)
    code, out = _nits(root, capsys, "--touching", "scripts/sdlc.py")
    # The second names the folder, so a file inside it touches it too.
    assert code == 0 and [n["id"] for n in out["nits"]] == ["2026-10-04-1", "2026-10-10-1"]
    code, out = _nits(root, capsys, "--touching", "docs/REFERENCE.md")
    assert [n["id"] for n in out["nits"]] == ["2026-10-20-1"]
    assert all(isinstance(n["age_days"], int) for n in out["nits"])


def test_change_keeps_the_nits_its_diff_touches(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path, GOOD)
    _git(root, "checkout", "-q", "-b", "001-reopen-drafts")
    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(INTENT, encoding="utf-8")
    (root / "tests").mkdir()
    (root / "tests" / "test_defaults.py").write_text("x = 1\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "work")
    code, out = _nits(root, capsys, "--change", "001")
    assert code == 0 and [n["id"] for n in out["nits"]] == ["2026-10-20-1"]


def test_retro_counts_open_nits_by_theme_and_age(tmp_path: Path) -> None:
    root = _repo(tmp_path, GOOD)
    got = sdlc.nits_summary(sdlc.nit_entries(root)[0], date(2026, 10, 24))
    assert got == {
        "open": 3,
        "themes": {
            "robustness": {"count": 2, "oldest": "2026-10-04", "age_days": 20},
            "style": {"count": 1, "oldest": "2026-10-20", "age_days": 4},
        },
    }
    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    assert out["nits"] == got
    empty = _repo(tmp_path / "empty")
    assert sdlc.retro.retro(empty, sdlc.load_config(empty)[0])["nits"] == {"open": 0, "themes": {}}


def test_a_malformed_raised_date_is_never_a_themes_oldest() -> None:
    nits = [{"theme": "x", "raised": "2026-00-01"}, {"theme": "x", "raised": "2026-10-04"}]
    got = sdlc.nits_summary(nits, date(2026, 10, 24))
    assert got["themes"]["x"] == {"count": 2, "oldest": "2026-10-04", "age_days": 20}


def test_this_repos_register_reads_clean() -> None:
    if sdlc.register_backend(ROOT)[0] == "issues":
        pytest.skip(
            "the register is on GitHub issues, which the suite never reads: "
            "inbox-commit's entry_problems() checks each entry as it is filed"
        )
    nits, problems = sdlc.nit_entries(ROOT)
    assert problems == []
    assert all(n["by"] and n["raised"] for n in nits)


SHIPPED = (
    INTENT.replace("id: 001\nslug: reopen-drafts", "id: 002\nslug: trim-output")
    .replace("stage: plan", "stage: shipped")
    .replace("impact:\n", "impact: patch\n")
)


def _releasable(tmp_path: Path) -> Path:
    """A repo with a tagged version, a register holding entries, one change closed since the tag
    and one still open on its own branch: something to release, and a register to leave alone."""
    root = _repo(tmp_path, GOOD)
    (root / "pkg.json").write_text('{\n  "version": "0.4.2"\n}\n', encoding="utf-8")
    (root / ".sdlc" / "config.toml").write_text(
        '[release]\nversion_files = ["pkg.json"]\n', encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "version")
    _git(root, "tag", "-a", "v0.4.2", "-m", "v0.4.2")
    done = root / ".sdlc" / "work" / "002-trim-output"
    done.mkdir()
    (done / "intent.md").write_text(SHIPPED, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "ship 002-trim-output")
    _git(root, "rm", "-r", "-q", ".sdlc/work/002-trim-output")
    _git(root, "commit", "-q", "-m", "Close 002-trim-output")
    _git(root, "checkout", "-q", "-b", "001-reopen-drafts")
    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(INTENT, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "open 001-reopen-drafts")
    _git(root, "checkout", "-q", "main")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "intent.md").write_text(INTENT, encoding="utf-8")
    return root


def _register_guarded(monkeypatch, root: Path) -> list[str]:
    """Stand-ins that raise for the register's three readers and its backend's `read()`, and a
    guard that raises on any open of the register's file; each read also noted in the list
    returned, so a caller that swallows the error is still caught."""
    import builtins
    import os

    reads: list[str] = []
    register = (root / ".sdlc" / "work" / "inbox.md").resolve()

    def refuse(what: str):
        reads.append(what)
        raise AssertionError(f"read the register: {what}")

    for name in ("inbox_entries", "nit_entries", "bug_entries"):
        monkeypatch.setattr(sdlc, name, lambda *a, _n=name, **k: refuse(_n))
    monkeypatch.setattr(sdlc.register_file, "read", lambda *a, **k: refuse("register_file.read"))
    real_open, real_read, real_bytes = builtins.open, Path.read_text, Path.read_bytes

    def guarded_open(file, *a, **k):
        if isinstance(file, (str, os.PathLike)) and Path(file).resolve() == register:
            refuse(f"open {file}")
        return real_open(file, *a, **k)

    def guarded_read(self, *a, **k):
        if self.resolve() == register:
            refuse(f"read_text {self}")
        return real_read(self, *a, **k)

    def guarded_bytes(self):
        if self.resolve() == register:
            refuse(f"read_bytes {self}")
        return real_bytes(self)

    monkeypatch.setattr(builtins, "open", guarded_open)
    monkeypatch.setattr(Path, "read_text", guarded_read)
    monkeypatch.setattr(Path, "read_bytes", guarded_bytes)
    return reads


def test_release_publish_and_measuring_never_read_the_register(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """The release cycle is for shipping: the in-change and retro loops pay nits down, and a
    change's cost is its own, whatever the inbox holds. Run, not read (502 R15): on a repo whose
    register holds entries and whose history holds a change to release, `unreleased`, a release
    and a publish checked, and a change measured, each runs under readers of the register that
    raise; `analyze()`, which does read it, is the control that shows the stand-ins bite."""
    for skill in ("release", "publish"):
        text = (ROOT / "skills" / skill / "SKILL.md").read_text(encoding="utf-8")
        # From a word's start: release `units` are no nits (437).
        assert not re.search(r"\b(nits|inbox)", text), skill
    root = _releasable(tmp_path)
    cfg = sdlc.load_config(root)[0]
    listed = sdlc.unreleased(root, cfg)
    assert [c["id"] for c in listed["changes"]] == ["002"], "something to release"
    assert listed["open"] == ["001-reopen-drafts"], listed["open"]
    reads = _register_guarded(monkeypatch, root)
    assert sdlc.cmd_unreleased(root) == 0
    assert sdlc.cmd_release(root, check_only=True) == 0
    sdlc.cmd_publish(root, check_only=True)
    sdlc.closing.measure_change(root, "001-reopen-drafts", cfg)
    capsys.readouterr()
    assert reads == [], reads
    with contextlib.suppress(AssertionError):
        sdlc.analyze(root)
    assert reads, "the control: analyze() reads the register, and the stand-ins catch it"


def test_release_reads_the_open_changes_as_analyze_does(tmp_path: Path) -> None:
    """502 R16: given no `open_ids`, release takes the open changes from the change folders alone,
    by `analyze()`'s rule: a shipped or dropped folder is not open, and one whose stage can't be
    read is."""
    root = _repo(tmp_path, GOOD)
    work = root / ".sdlc" / "work"
    stages = {
        "001-reopen-drafts": INTENT,
        "002-trim-output": SHIPPED,
        "003-old-idea": INTENT.replace("stage: plan", "stage: dropped"),
        "004-no-stage": INTENT.replace("stage: plan\n", ""),
        "005-not-yaml": "---\nid: [005\nstage: shipped\n---\n# 005\n",
        "006-no-intent": None,
    }
    for name, text in stages.items():
        (work / name).mkdir()
        if text is not None:
            (work / name / "intent.md").write_text(text, encoding="utf-8")
    want = [f"{r['id']}-{r['slug']}" for r in sdlc.analyze(root)["open"]]
    assert want == ["001-reopen-drafts", "004-no-stage", "005-not-yaml", "006-no-intent"], want
    assert sdlc._open_change_names(root) == want
    assert sdlc.unreleased(root, sdlc.load_config(root)[0])["open"] == want


def test_nits_names_the_change_that_takes_each(tmp_path: Path, capsys) -> None:
    """100 R4: a nit an open change names carries that change as `building`; the rest null."""
    root = _repo(tmp_path, GOOD)
    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(
        INTENT.replace("idea:\n", "idea: 2026-10-10-1\n"), encoding="utf-8"
    )
    code, out = _nits(root, capsys)
    assert code == 0, out
    assert [(n["id"], n["building"]) for n in out["nits"]] == [
        ("2026-10-04-1", None),
        ("2026-10-10-1", "001-reopen-drafts"),
        ("2026-10-20-1", None),
    ]


def test_nits_names_the_change_that_takes_each_on_its_line(tmp_path: Path, capsys) -> None:
    """285 R3: a nit an open change takes on a `Nits taken in:` line, or holds to retire, carries
    that change as `taken_by`; `building` stays the `idea:` line's alone."""
    root = _repo(tmp_path, GOOD)
    folder = root / ".sdlc" / "work" / "001-reopen-drafts"
    folder.mkdir()
    (folder / "intent.md").write_text(
        INTENT + "\n## Approach\n\nNits taken in: 2026-10-04-1.\n", encoding="utf-8"
    )
    other = root / ".sdlc" / "work" / "002-trim-output"
    other.mkdir()
    (other / "intent.md").write_text(
        INTENT.replace("001", "002").replace("reopen-drafts", "trim-output"), encoding="utf-8"
    )
    (other / "entries.md").write_text("# Entries\n\nRetire 2026-10-20-1: fixed\n", encoding="utf-8")
    code, out = _nits(root, capsys)
    assert code == 0, out
    assert [(n["id"], n["building"], n["taken_by"]) for n in out["nits"]] == [
        ("2026-10-04-1", None, "001-reopen-drafts"),
        ("2026-10-10-1", None, None),
        ("2026-10-20-1", None, "002-trim-output"),
    ]
