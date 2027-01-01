"""Release units (437): `[[release.unit]]` tables, each released on its own version from the landed
changes whose diff touches its `paths`, with its own tag, changelog section and commands.

Each repo here is built the way close leaves one, as in test_release.py: a change's own commit
holding its shipped intent.md and the code it touches, then a `Close NNN-slug` commit removing the
folder. Two units, `reader` and `writer`, each keep their version in their own folder.
"""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_units", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

PKG = '{\n  "name": "demo",\n  "version": "{v}"\n}\n'
UNITS = """\
[release]
tag = "{name}/v{version}"
changelog = "CHANGELOG.md"

[[release.unit]]
name = "reader"
paths = ["reader/"]
version_files = ["reader/pkg.json"]

[[release.unit]]
name = "writer"
paths = ["writer/"]
version_files = ["writer/pkg.json"]
"""
VERSIONS = {"reader": "1.0.0", "writer": "2.3.0"}
INTENT = """\
---
id: {id}
slug: {slug}
tier: 1
impact: {impact}
stage: shipped
created: 2026-10-01
updated: 2026-10-02
idea:
---

# {id} — {slug}

## Problem

Real prose.
"""


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _repo(tmp_path: Path, config: str = UNITS, tags: bool = True) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    for name, version in VERSIONS.items():
        (root / name).mkdir()
        (root / name / "pkg.json").write_text(
            PKG.replace("{v}", version), encoding="utf-8", newline="\n"
        )
    (root / "README.md").write_text("# demo\n", encoding="utf-8", newline="\n")
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    if tags:
        for name, version in VERSIONS.items():
            _git(root, "tag", "-a", f"{name}/v{version}", "-m", f"{name}/v{version}")
    return root


def _close(
    root: Path, name: str, touch: list[str], impact: str = "patch", base: bool = True
) -> None:
    """A change touching `touch`: a commit of code before its folder, its own commit holding the
    folder, then `Close` removing it, with `Sdlc-Base:` naming where it started when `base`."""
    start = _git(root, "rev-parse", "HEAD")
    first, *rest = touch
    (root / first).parent.mkdir(parents=True, exist_ok=True)
    (root / first).write_text(f"{name}\n", encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"start {name}")
    nid, slug = name.split("-", 1)
    folder = root / ".sdlc" / "work" / name
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        INTENT.format(id=nid, slug=slug, impact=impact), encoding="utf-8", newline="\n"
    )
    for path in rest:
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(f"{name}\n", encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"ship {name}")
    _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
    trailer = f"Sdlc-Base: {start}" if base else "Its artifacts are in x."
    _git(root, "commit", "-q", "-m", f"Close {name}", "-m", trailer)


def _cfg(root: Path) -> dict:
    return sdlc.load_config(root)[0]


def _unreleased(root: Path) -> dict:
    return sdlc.unreleased(root, _cfg(root))


def _unit(out: dict, name: str) -> dict:
    return next(u for u in out["units"] if u["name"] == name)


def _run(capsys, fn, *args, **kw) -> tuple[int, dict]:
    code = fn(*args, **kw)
    return code, json.loads(capsys.readouterr().out)


def _write_config(root: Path, text: str) -> None:
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "config")


# ---------------------------------------------------------------- R1: units are read


@pytest.mark.portable
def test_units_are_read_and_inherit(tmp_path: Path) -> None:
    """R1: a unit's left-out `tag` and `changelog` come from `[release]`; its own `publish` is
    its own; an unknown unit key, or one of the wrong kind, is a warning naming unit and key."""
    root = tmp_path / "repo"
    (root / ".sdlc").mkdir(parents=True)
    text = UNITS.replace(
        'version_files = ["writer/pkg.json"]\n',
        'version_files = ["writer/pkg.json"]\npublish = "echo {name}"\nflavour = "x"\n'
        "prepare = 3\n",
    )
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
    cfg, warnings, parsed = sdlc.load_config(root)
    assert parsed
    reader, writer = cfg["release"]["units"]
    assert reader["name"] == "reader" and reader["tag"] == "{name}/v{version}"
    assert reader["changelog"] == "CHANGELOG.md" and reader["publish"] is None
    assert writer["publish"] == "echo {name}" and writer["paths"] == ["writer/"]
    assert "release.unit writer: unknown key flavour" in warnings
    assert "release.unit writer: prepare must be a string" in warnings
    assert sdlc._release_tag(reader, "1.2.3") == ("reader/v1.2.3", None)


@pytest.mark.portable
def test_no_units_resolve_to_one_implicit_unit(tmp_path: Path) -> None:
    root = tmp_path / "repo"
    (root / ".sdlc").mkdir(parents=True)
    (root / ".sdlc" / "config.toml").write_text(
        '[release]\nversion_files = ["pkg.json"]\n', encoding="utf-8", newline="\n"
    )
    cfg, warnings, _ = sdlc.load_config(root)
    assert warnings == []
    (unit,) = cfg["release"]["units"]
    assert unit["name"] is None and unit["paths"] is None
    assert unit["version_files"] == ["pkg.json"] and unit["tag"] == "v{version}"


# ---------------------------------------------------------------- R2: no units, no change


@pytest.mark.portable
def test_no_units_is_todays_release(tmp_path: Path, capsys) -> None:
    """R2: without units the JSON has today's keys alone, and the release is `Release X.Y.Z`
    tagged `vX.Y.Z`."""
    root = tmp_path / "repo"
    root.mkdir()
    (root / "pkg.json").write_text(PKG.replace("{v}", "0.4.2"), encoding="utf-8", newline="\n")
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "config.toml").write_text(
        '[release]\nversion_files = ["pkg.json"]\n', encoding="utf-8", newline="\n"
    )
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "tag", "-a", "v0.4.2", "-m", "v0.4.2")
    _close(root, "002-reopen-drafts", ["src/a.txt"])
    out = _unreleased(root)
    assert set(out) == {
        "version", "tag", "since", "changes", "open", "problems", "missing", "configure",
        "bump", "next", "nothing", "due", "deprecations",
    }  # fmt: skip
    assert "units" not in out["changes"][0]
    code, report = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, report["refusals"]
    assert "units" not in report
    assert _git(root, "log", "-1", "--format=%s") == "Release 0.4.3"
    assert _git(root, "tag", "--points-at", "HEAD") == "v0.4.3"


# ---------------------------------------------------------------- R3: bad setups refused

BAD = {
    "no name": ('name = "writer"\n', ""),
    "a bad name": ('name = "writer"\n', 'name = "wri ter"\n'),
    "a name used twice": ('name = "writer"\n', 'name = "reader"\n'),
    "no paths": ('paths = ["writer/"]\n', ""),
    "no version_files": ('version_files = ["writer/pkg.json"]\n', ""),
    "a shared version file": ('version_files = ["writer/pkg.json"]\n',
                              'version_files = ["reader/pkg.json"]\n'),
    "a tag with no version": ('version_files = ["writer/pkg.json"]\n',
                              'version_files = ["writer/pkg.json"]\ntag = "w-{name}"\n'),
    "a tag with a placeholder of its own": (
        'version_files = ["writer/pkg.json"]\n',
        'version_files = ["writer/pkg.json"]\ntag = "{name}/{flavour}/v{version}"\n'),
    "overlapping tags": ('version_files = ["writer/pkg.json"]\n',
                         'version_files = ["writer/pkg.json"]\ntag = "reader/v{version}"\n'),
    "version_files beside units": ('[release]\n', '[release]\nversion_files = ["README.md"]\n'),
}  # fmt: skip
SAYS = {
    "no name": "name must match",
    "a bad name": "release.unit wri ter: name must match",
    "a name used twice": "release.unit reader: the name is used twice",
    "no paths": "release.unit writer: no paths",
    "no version_files": "release.unit writer: no version_files",
    "a shared version file": "release.unit reader and writer both name the version file",
    "a tag with no version": "release.unit writer: tag 'w-{name}' must hold {version}",
    "a tag with a placeholder of its own": "release.unit writer: tag",
    "overlapping tags": "release.unit reader and writer: their tag patterns match",
    "version_files beside units": "release.version_files is set beside [[release.unit]]",
}


@pytest.mark.portable
@pytest.mark.parametrize("case", sorted(BAD))
def test_bad_units_are_refused(tmp_path: Path, capsys, case: str) -> None:
    """R3: each bad setup is a `config` warning, and `release --check` and `publish --check`
    refuse it, naming the unit."""
    old, new = BAD[case]
    head, _, tail = UNITS.partition('[[release.unit]]\nname = "writer"')
    tail = '[[release.unit]]\nname = "writer"' + tail
    text = head + (tail.replace(old, new, 1) if case != "version_files beside units" else tail)
    if case == "version_files beside units":
        text = text.replace(old, new, 1)
    root = _repo(tmp_path, config=text)
    _, warnings, _ = sdlc.load_config(root)
    said = SAYS[case]
    assert any(said in w for w in warnings), warnings
    _, release = _run(capsys, sdlc.cmd_release, root, check_only=True)
    _, publish = _run(capsys, sdlc.cmd_publish, root, True)
    assert any(said in r for r in release["refusals"]), release["refusals"]
    assert any(said in r for r in publish["refusals"]), publish["refusals"]


# ---------------------------------------------------------------- R4: membership from the diff


@pytest.mark.portable
def test_a_change_belongs_to_the_units_its_diff_touches(tmp_path: Path) -> None:
    """R4: a change's units are the ones its whole diff touches, from `Sdlc-Base:` to its own
    commit: the code commit before its folder counts. With no `Sdlc-Base:` line, the diff runs
    from the commit before its intent, so that earlier commit is missed."""
    root = _repo(tmp_path)
    _close(root, "002-reader-only", ["reader/a.txt"])
    _close(root, "003-both", ["reader/b.txt", "writer/b.txt"])
    _close(root, "004-no-base", ["reader/c.txt", "writer/c.txt"], base=False)
    out = _unreleased(root)
    units = {c["name"]: c["units"] for c in out["changes"]}
    assert units == {
        "002-reader-only": ["reader"],
        "003-both": ["reader", "writer"],
        "004-no-base": ["writer"],
    }
    paths = sdlc.change_paths(root, next(c for c in out["changes"] if c["id"] == "002"))
    assert "reader/a.txt" in paths


# ---------------------------------------------------------------- R5: per-unit everything


@pytest.mark.portable
def test_each_unit_bumps_from_its_own_changes(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reader-minor", ["reader/a.txt"], "minor")
    _close(root, "003-writer-patch", ["writer/a.txt"], "patch")
    out = _unreleased(root)
    reader, writer = _unit(out, "reader"), _unit(out, "writer")
    assert (reader["since"], reader["bump"], reader["next"]) == ("reader/v1.0.0", "minor", "1.1.0")
    assert (writer["since"], writer["bump"], writer["next"]) == ("writer/v2.3.0", "patch", "2.3.1")
    assert [c["id"] for c in reader["changes"]] == ["002"]
    assert reader["due"]["minor"] == 1 and writer["due"]["minor"] == 0
    # A release of the reader alone leaves the writer's changes unreleased.
    (root / "reader" / "pkg.json").write_text(
        PKG.replace("{v}", "1.1.0"), encoding="utf-8", newline="\n"
    )
    _git(root, "commit", "-q", "-am", "Release reader 1.1.0")
    _git(root, "tag", "-a", "reader/v1.1.0", "-m", "x")
    out = _unreleased(root)
    assert _unit(out, "reader")["nothing"] and _unit(out, "reader")["changes"] == []
    assert [c["id"] for c in _unit(out, "writer")["changes"]] == ["003"]


@pytest.mark.portable
def test_a_breaking_change_bumps_a_unit_as_a_minor(tmp_path: Path) -> None:
    """546 R6: by the same rule as a repo without units."""
    root = _repo(tmp_path)
    _close(root, "002-writer", ["writer/a.txt"], "breaking")
    units = {e["name"]: e for e in sdlc.unreleased(root, _cfg(root))["units"]}
    assert (units["writer"]["bump"], units["writer"]["next"]) == ("minor", "2.4.0")
    assert units["writer"]["due"]["why"] == ["breaking change 002"]
    assert units["reader"]["next"] is None


@pytest.mark.portable
def test_a_unit_without_its_tag_gets_its_own_hint(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _git(root, "tag", "-d", "writer/v2.3.0")
    out = _unreleased(root)
    assert _unit(out, "writer")["missing"]["tag"] == "writer/v2.3.0"
    assert _unit(out, "reader")["missing"] is None


@pytest.mark.portable
def test_a_bad_impact_blocks_only_its_units(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reader-bad", ["reader/a.txt"], "big")
    _close(root, "003-writer-patch", ["writer/a.txt"], "patch")
    out = _unreleased(root)
    assert any("impact must be one of" in p for p in _unit(out, "reader")["problems"])
    assert _unit(out, "reader")["next"] is None
    assert _unit(out, "writer")["problems"] == [] and _unit(out, "writer")["next"] == "2.3.1"


# ---------------------------------------------------------------- R6: touching no unit


@pytest.mark.portable
def test_a_change_touching_no_unit_is_listed(tmp_path: Path) -> None:
    root = _repo(tmp_path)
    _close(root, "002-docs-only", ["docs/a.md"], "big")
    out = _unreleased(root)
    assert [c["id"] for c in out["untouched"]] == ["002"]
    assert out["problems"] == []
    assert all(u["problems"] == [] and u["nothing"] for u in out["units"])


# ---------------------------------------------------------------- R7: status


def _status(root: Path, capsys, monkeypatch) -> str:
    monkeypatch.chdir(root)
    monkeypatch.setattr(sys, "argv", ["sdlc.py", "status"])
    sdlc.main()
    return capsys.readouterr().out


@pytest.mark.portable
def test_status_names_each_unit(tmp_path: Path, capsys, monkeypatch) -> None:
    root = _repo(
        tmp_path, config=UNITS.replace("[release]\n", "[release]\ndue_after_changes = 1\n")
    )
    _close(root, "002-reader-minor", ["reader/a.txt"], "minor")
    _close(root, "003-docs-only", ["docs/a.md"], "patch")
    out = _status(root, capsys, monkeypatch)
    assert "reader  since reader/v1.0.0 → 1.1.0 (minor)  /sdlc:release reader" in out
    assert "writer  nothing to release since writer/v2.3.0" in out
    assert (
        "002  reader-minor" in out and "reader" in out.split("002  reader-minor")[1].split("\n")[0]
    )
    assert "releases nothing:" in out and "003  docs-only" in out.split("releases nothing:")[1]
    assert "■ Release due: reader: 1 changes of minor impact or higher" in out


# ---------------------------------------------------------------- R8–R10: release


def test_release_makes_every_unit_in_one_commit(tmp_path: Path, capsys) -> None:
    """R8. Not `portable`: its `after_bump` is an `echo >>` the host's `sh` runs."""
    config = UNITS.replace(
        "[release]\n", '[release]\nafter_bump = "echo {name}={version} >> bumped.log"\n'
    )
    root = _repo(tmp_path, config=config)
    (root / "bumped.log").write_text("", encoding="utf-8", newline="\n")
    (root / "CHANGELOG.md").write_text(
        "# Changelog\n\n<!-- sdlc:releases -->\n", encoding="utf-8", newline="\n"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "files")
    _close(root, "002-reader-minor", ["reader/a.txt"], "minor")
    _close(root, "003-writer-patch", ["writer/a.txt"], "patch")
    code, plan = _run(capsys, sdlc.cmd_release, root, check_only=True)
    assert code == 0, plan["refusals"]
    assert [(u["name"], u["next"], u["tag"]) for u in plan["units"]] == [
        ("reader", "1.1.0", "reader/v1.1.0"), ("writer", "2.3.1", "writer/v2.3.1"),
    ]  # fmt: skip
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    assert _git(root, "log", "-1", "--format=%s") == "Release reader 1.1.0, writer 2.3.1"
    assert _git(root, "tag", "--points-at", "HEAD").split() == ["reader/v1.1.0", "writer/v2.3.1"]
    assert '"version": "1.1.0"' in (root / "reader" / "pkg.json").read_text(encoding="utf-8")
    assert '"version": "2.3.1"' in (root / "writer" / "pkg.json").read_text(encoding="utf-8")
    assert (root / "bumped.log").read_text(encoding="utf-8") == "reader=1.1.0\nwriter=2.3.1\n"
    log = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    assert log.index("reader 1.1.0") < log.index("writer 2.3.1"), "config order, top down"
    assert "002" in log.split("reader 1.1.0")[1].split("writer 2.3.1")[0]
    message = _git(root, "tag", "-l", "--format=%(contents)", "writer/v2.3.1")
    assert "003" in message and "002" not in message, "each tag carries its own notes"
    changed = _git(root, "show", "--name-only", "--format=", "HEAD").split()
    assert sorted(changed) == ["CHANGELOG.md", "bumped.log", "reader/pkg.json", "writer/pkg.json"]
    assert out["undo"] == "git tag -d reader/v1.1.0 writer/v2.3.1 && git reset --keep HEAD~1"
    assert _git(root, "status", "--porcelain") == ""


@pytest.mark.portable
def test_the_next_major_release_is_shown_once_for_the_repo(tmp_path: Path, capsys) -> None:
    """546 R13: beside the units, never on one of them."""
    root = _repo(tmp_path)
    doc = "# Direction\n\n## Next major release\n\nShared drafts.\n"
    (root / ".sdlc" / "DIRECTION.md").write_text(doc, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "direction")
    _close(root, "002-reader", ["reader/a.txt"], "minor")
    capsys.readouterr()
    assert sdlc.cmd_release(root, True) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["next_major"] == {"path": ".sdlc/DIRECTION.md", "text": "Shared drafts."}
    assert [u["name"] for u in out["units"]] == ["reader"] and "next_major" not in out["units"][0]


@pytest.mark.portable
def test_release_one_unit(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _close(root, "002-reader-minor", ["reader/a.txt"], "minor")
    _close(root, "003-writer-patch", ["writer/a.txt"], "patch")
    code, out = _run(capsys, sdlc.cmd_release, root, unit="writer", version="3.0.0")
    assert code == 0, out["refusals"]
    assert _git(root, "log", "-1", "--format=%s") == "Release writer 3.0.0"
    assert _git(root, "tag", "--points-at", "HEAD") == "writer/v3.0.0"
    after = _unreleased(root)
    assert _unit(after, "writer")["changes"] == [] and _unit(after, "reader")["next"] == "1.1.0"


@pytest.mark.portable
@pytest.mark.parametrize(
    ("units", "kw", "why"),
    [
        (True, {"version": "9.0.0"}, "--version needs --unit"),
        (True, {"unit": "printer"}, "no release unit printer"),
        (False, {"unit": "reader"}, "--unit needs [[release.unit]]"),
    ],
)
def test_unit_flags_are_refused(tmp_path: Path, capsys, units: bool, kw: dict, why: str) -> None:
    config = UNITS if units else '[release]\nversion_files = ["reader/pkg.json"]\n'
    root = _repo(tmp_path, config=config)
    if not units:
        _git(root, "tag", "-a", "v1.0.0", "-m", "x")
    _close(root, "002-reader-minor", ["reader/a.txt"], "minor")
    before = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, sdlc.cmd_release, root, **kw)
    assert code == 1 and any(why in r for r in out["refusals"]), out["refusals"]
    assert _git(root, "rev-parse", "HEAD") == before


def test_a_failed_unit_step_leaves_main_as_it_was(tmp_path: Path, capsys) -> None:
    """R10: the second unit's `after_bump` fails, so every unit's files are put back and no tag
    is made. Not `portable`: that `after_bump` is an `exit 1` the host's `sh` runs."""
    config = UNITS.replace(
        'version_files = ["writer/pkg.json"]\n',
        'version_files = ["writer/pkg.json"]\nafter_bump = "exit 1"\n',
    )
    root = _repo(tmp_path, config=config)
    _close(root, "002-both", ["reader/a.txt", "writer/a.txt"], "minor")
    tags, head = _git(root, "tag"), _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1 and any("writer: after bump failed" in r for r in out["refusals"])
    assert _git(root, "status", "--porcelain") == ""
    assert _git(root, "tag") == tags and _git(root, "rev-parse", "HEAD") == head
    assert not (root / "CHANGELOG.md").exists()


@pytest.mark.portable
@pytest.mark.parametrize("where", ["release", "unit"])
def test_a_changelog_s_name_is_the_unit_s(tmp_path: Path, where: str) -> None:
    """799: `{name}` in a unit's changelog, its own or `[release]`'s, is the unit's name; any
    other brace stays as written, and a changelog with no `{name}` is as before."""
    root = tmp_path / "repo"
    (root / ".sdlc").mkdir(parents=True)
    text = UNITS.replace('changelog = "CHANGELOG.md"', 'changelog = "logs/{name}/{x}.md"')
    if where == "unit":
        text = UNITS.replace(
            'version_files = ["writer/pkg.json"]\n',
            'version_files = ["writer/pkg.json"]\nchangelog = "logs/{name}/{x}.md"\n',
        )
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
    reader, writer = sdlc.load_config(root)[0]["release"]["units"]
    assert writer["changelog"] == "logs/writer/{x}.md"
    assert reader["changelog"] == ("logs/reader/{x}.md" if where == "release" else "CHANGELOG.md")


@pytest.mark.portable
def test_each_unit_writes_its_own_changelog(tmp_path: Path, capsys) -> None:
    """799: `CHANGELOG-{name}.md` is one file per unit, each holding its own unit's notes under
    its version alone, since no other unit shares it."""
    config = UNITS.replace('changelog = "CHANGELOG.md"', 'changelog = "CHANGELOG-{name}.md"')
    root = _repo(tmp_path, config=config)
    _close(root, "002-reader-minor", ["reader/a.txt"], "minor")
    _close(root, "003-writer-patch", ["writer/a.txt"], "patch")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    reader = (root / "CHANGELOG-reader.md").read_text(encoding="utf-8")
    writer = (root / "CHANGELOG-writer.md").read_text(encoding="utf-8")
    assert "## 1.1.0" in reader and "002" in reader and "003" not in reader, reader
    assert "## 2.3.1" in writer and "003" in writer and "002" not in writer, writer
    assert not (root / "CHANGELOG-{name}.md").exists()
    assert _git(root, "status", "--porcelain") == ""


@pytest.mark.portable
def test_a_changelog_that_can_t_be_written_leaves_main_as_it_was(tmp_path: Path, capsys) -> None:
    """799: a changelog in a folder that isn't there fails the release with its reason, puts
    the version files back, creates no folder, and the rerun is refused for the same reason,
    never for uncommitted changes."""
    config = UNITS.replace('changelog = "CHANGELOG.md"', 'changelog = "units/{name}/CHANGELOG.md"')
    root = _repo(tmp_path, config=config)
    _close(root, "002-both", ["reader/a.txt", "writer/a.txt"], "minor")
    tags, head = _git(root, "tag"), _git(root, "rev-parse", "HEAD")
    for _ in range(2):
        code, out = _run(capsys, sdlc.cmd_release, root)
        assert code == 1, out
        assert any(r.startswith("changelog failed: ") for r in out["refusals"]), out["refusals"]
        assert not any("uncommitted" in r for r in out["refusals"]), out["refusals"]
        assert _git(root, "status", "--porcelain") == ""
        assert _git(root, "tag") == tags and _git(root, "rev-parse", "HEAD") == head
        assert not (root / "units").exists()


@pytest.mark.portable
def test_a_changelog_that_is_a_folder_is_refused(tmp_path: Path, capsys) -> None:
    """799: `changelog = "{name}"` names each unit's own folder: the release is refused saying
    so, and the folder and every file are left as they were."""
    config = UNITS.replace('changelog = "CHANGELOG.md"', 'changelog = "{name}"')
    root = _repo(tmp_path, config=config)
    _close(root, "002-both", ["reader/a.txt", "writer/a.txt"], "minor")
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 1, out
    said = out["refusals"]
    assert any(r.startswith("changelog failed: reader is a folder") for r in said), said
    assert _git(root, "status", "--porcelain") == ""
    assert _git(root, "rev-parse", "HEAD") == head
    assert (root / "reader" / "pkg.json").is_file()


# ---------------------------------------------------------------- R11: publish


def _remote(tmp_path: Path, root: Path) -> Path:
    remote = tmp_path / "remote.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
    _git(root, "remote", "add", "origin", str(remote))
    _git(root, "push", "-q", "origin", "main", "--tags")
    return remote


def test_publish_pushes_each_unit(tmp_path: Path, capsys) -> None:
    """R11. Not `portable`: each unit's `publish` is an `echo >>` the host's `sh` runs."""
    config = UNITS.replace("[release]\n", '[release]\npublish = "echo {name} {tag} >> out.log"\n')
    root = _repo(tmp_path, config=config)
    (root / ".gitignore").write_text("out.log\n", encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "ignore")
    remote = _remote(tmp_path, root)
    _close(root, "002-both", ["reader/a.txt", "writer/a.txt"], "patch")
    assert sdlc.cmd_release(root) == 0
    capsys.readouterr()
    code, out = _run(capsys, sdlc.cmd_publish, root, True)
    assert code == 0, out["refusals"]
    assert out["will_run"] == [
        "push main", "push tag reader/v1.0.1", "push tag writer/v2.3.1",
        "publish command reader", "publish command writer", "push notes",
    ]  # fmt: skip
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 0, out["refusals"]
    assert _git(remote, "tag").split() == [
        "reader/v1.0.0", "reader/v1.0.1", "writer/v2.3.0", "writer/v2.3.1",
    ]  # fmt: skip
    assert (root / "out.log").read_text(
        encoding="utf-8"
    ) == "reader reader/v1.0.1\nwriter writer/v2.3.1\n"
    code, out = _run(capsys, sdlc.cmd_publish, root)
    assert code == 0 and out["done"] == [], "a rerun after success does nothing"


@pytest.mark.portable
@pytest.mark.parametrize("push", [True, False])
def test_release_pushes_the_base_branch_then_each_tag(tmp_path: Path, capsys, push: bool) -> None:
    """R11: with `git.push` naming `release`, the release pushes the base branch and then each
    unit's new tag, through `closing._push()`; without it, nothing leaves the machine."""
    config = UNITS + ('\n[git]\npush = ["release"]\n' if push else "")
    root = _repo(tmp_path, config=config)
    remote = _remote(tmp_path, root)
    _close(root, "002-both", ["reader/a.txt", "writer/a.txt"], "patch")
    before = _git(remote, "rev-parse", "main"), _git(remote, "tag")
    code, out = _run(capsys, sdlc.cmd_release, root)
    assert code == 0, out["refusals"]
    if push:
        assert "push" in out["done"] and "push_failed" not in out
        assert _git(remote, "rev-parse", "main") == _git(root, "rev-parse", "main")
        assert _git(remote, "tag").split() == [
            "reader/v1.0.0", "reader/v1.0.1", "writer/v2.3.0", "writer/v2.3.1",
        ]  # fmt: skip
    else:
        assert "push" not in out["done"]
        assert (_git(remote, "rev-parse", "main"), _git(remote, "tag")) == before


@pytest.mark.portable
def test_publish_refuses_a_unit_tag_left_behind(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _remote(tmp_path, root)
    _close(root, "002-reader", ["reader/a.txt"], "patch")
    _close(root, "003-writer", ["writer/a.txt"], "patch")
    assert sdlc.cmd_release(root, unit="reader") == 0
    assert sdlc.cmd_release(root, unit="writer") == 0
    capsys.readouterr()
    code, out = _run(capsys, sdlc.cmd_publish, root, True)
    assert code == 0, "a release of another unit after the tag is no refusal"
    _close(root, "004-reader", ["reader/b.txt"], "patch")
    code, out = _run(capsys, sdlc.cmd_publish, root, True)
    assert code == 1
    assert any("main has moved past reader/v1.0.1" in r for r in out["refusals"]), out["refusals"]


# ---------------------------------------------------------------- R13: retro


def _tag_at(root: Path, tag: str, when: str) -> None:
    env = {**os.environ, "GIT_COMMITTER_DATE": when}
    subprocess.run(
        ["git", "-C", str(root), "tag", "-a", tag, "-m", tag],
        check=True, env=env, capture_output=True, encoding="utf-8",
    )  # fmt: skip


@pytest.mark.portable
def test_retro_reads_unit_tags(tmp_path: Path) -> None:
    """R13: every unit's tags count as releases, a lookalike of none doesn't, and the major rule
    compares a tag with the one before it of its own unit: `writer/v2.3.0` after
    `reader/v1.0.1` is no major release."""
    root = _repo(tmp_path, tags=False)
    _tag_at(root, "reader/v1.0.0", "2026-01-01T00:00:00")
    _tag_at(root, "v-reader-9.9.9", "2026-01-02T00:00:00")
    _close(root, "002-reader", ["reader/a.txt"], "patch")
    _tag_at(root, "reader/v1.0.1", "2026-01-03T00:00:00")
    _tag_at(root, "writer/v2.3.0", "2026-01-04T00:00:00")
    cfg = _cfg(root)
    tags = sdlc._release_tags(root, cfg, None)
    assert {t["tag"] for t in tags} == {"reader/v1.0.0", "writer/v2.3.0", "reader/v1.0.1"}
    assert {t["unit"] for t in tags} == {"reader", "writer"}
    due = sdlc.retro_due(root, cfg)
    assert due["releases"] and not any("major" in w for w in due["why"])
    rec = next(c for c in sdlc.closed_changes(root, None, "main") if c["id"] == "002")
    assert sdlc.retro._release_of(root, cfg, rec["sha"], rec) == "reader/v1.0.1"
    assert set(sdlc.retro._tag_times(root, cfg)) >= {"reader/v1.0.1", "writer/v2.3.0"}
    assert sdlc.retro._commands_commit("Release reader 1.1.0, writer 2.3.1")
