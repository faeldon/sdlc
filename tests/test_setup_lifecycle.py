"""Setup's life after the first run: `record`, `drift`, `reset` and `uninstall`.

A host owns the docs setup copied, so a newer plugin proposes rather than overwrites: `drift`
compares each block of a host doc three ways (the default now, the hash `record` kept of the
default as copied, the host's text) to tell what the plugin changed from what the host did.
`uninstall` takes setup back out, and refuses while any change is live. Each test runs against a
small fake plugin (its defaults and templates swapped in), so a change to the real defaults can't
move what these assert.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_lifecycle", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

REVIEW = """# Review

> What the review reads.

## Pass 1

Look for these.

- **An error swallowed.** A bare except.
- **A test that can't fail.** It asserts nothing.

## Pass 2

The contract.
"""


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        capture_output=True,
        text=True,
        check=True,
        encoding="utf-8",
    )
    return out.stdout.strip()


@pytest.fixture
def plugin(tmp_path: Path, monkeypatch) -> Path:
    """A fake plugin: its defaults (a health doc, which drift compares block by block), its
    review guide (what a review's answers sit beside) and its templates, at version 1.1.0."""
    where = tmp_path / "plugin"
    (where / "defaults").mkdir(parents=True)
    (where / "guide").mkdir()
    (where / "templates").mkdir()
    (where / "guide" / "review.md").write_text(REVIEW, encoding="utf-8", newline="\n")
    (where / "defaults" / "HEALTH.md").write_text(REVIEW, encoding="utf-8", newline="\n")
    for name in ("intent.md", "issue.md"):
        text = (ROOT / "templates" / name).read_text(encoding="utf-8")
        (where / "templates" / name).write_text(text, encoding="utf-8", newline="\n")
    monkeypatch.setattr(sdlc, "DEFAULTS_DIR", where / "defaults")
    monkeypatch.setattr(sdlc, "GUIDE_DIR", where / "guide")
    monkeypatch.setattr(sdlc, "TEMPLATE_DIR", where / "templates")
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.1.0")
    return where


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    """A host set up with a health doc copied from the fake plugin's default, and a guide holding
    the passage (795), committed."""
    root = tmp_path / "repo"
    (root / ".sdlc").mkdir(parents=True)
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
    (root / ".sdlc" / "HEALTH.md").write_text(REVIEW, encoding="utf-8")
    (root / "AGENTS.md").write_text(_with_passage(root), encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _with_passage(root: Path) -> str:
    """A guide file holding the passage as setup renders it for `root`."""
    return "# Guide\n\n" + sdlc.guide_passage(root)["text"]


def _default(plugin: Path, text: str) -> None:
    (plugin / "defaults" / "HEALTH.md").write_text(text, encoding="utf-8")


def _host(repo: Path, text: str) -> None:
    (repo / ".sdlc" / "HEALTH.md").write_text(text, encoding="utf-8")


def _classes(repo: Path) -> dict[str, list[str]]:
    return sdlc.drift(repo)["docs"]["health"]["classes"]


def _record(repo: Path, *created: str, line: bool = False) -> dict:
    assert sdlc.cmd_record(repo, list(created), line) == 0
    return json.loads((repo / ".sdlc" / "setup.json").read_text(encoding="utf-8"))


BULLET_A = "## Pass 1 > - **An error swallowed.**"
BULLET_B = "## Pass 1 > - **A test that can't fail.**"


# ── R1: the manifest ────────────────────────────────────────────────────────────────────────


def test_record_writes_the_manifest_shape(repo: Path, plugin: Path) -> None:
    manifest = _record(repo)
    assert set(manifest) == {
        "version", "config_keys", "docs", "templates", "created", "gitignore_line",
        "attribution",
    }  # fmt: skip
    assert manifest["version"] == "1.1.0"
    assert "commands.check" in manifest["config_keys"]
    health = manifest["docs"]["health"]
    assert health["path"] == ".sdlc/HEALTH.md" and health["default"] == "HEALTH.md"
    assert list(health["units"]) == ["#", "## Pass 1", BULLET_A, BULLET_B, "## Pass 2"]
    assert set(manifest["templates"]) == {"intent.md", "issue.md"}
    assert "process" not in manifest["docs"], "a doc the host doesn't have has no base"


def test_record_twice_is_identical(repo: Path, plugin: Path) -> None:
    first = (_record(repo), (repo / ".sdlc" / "setup.json").read_text(encoding="utf-8"))
    second = (_record(repo), (repo / ".sdlc" / "setup.json").read_text(encoding="utf-8"))
    assert first == second


def test_record_keeps_created_and_ignore_line(repo: Path, plugin: Path) -> None:
    _record(repo, ".sdlc/config.toml", line=True)
    manifest = _record(repo, ".sdlc/HEALTH.md")
    assert manifest["created"] == [".sdlc/HEALTH.md", ".sdlc/config.toml"]
    assert manifest["gitignore_line"] is True


def test_record_refuses_without_a_config_or_with_a_path_outside(repo: Path, plugin) -> None:
    assert sdlc.cmd_record(repo, ["../elsewhere"], False) == 1
    (repo / ".sdlc" / "config.toml").unlink()
    assert sdlc.cmd_record(repo, [], False) == 1
    assert not (repo / ".sdlc" / "setup.json").exists()


# ── R2: three ways, block by block ──────────────────────────────────────────────────────────


def test_drift_current(repo: Path, plugin: Path) -> None:
    _record(repo)
    found = sdlc.drift(repo)
    assert set(_classes(repo)) == {"current"}
    assert found["refresh"] == [] and found["breaking"] == []


def test_drift_added(repo: Path, plugin: Path) -> None:
    _record(repo)
    _default(plugin, REVIEW.replace("\n## Pass 2", "- **Works only here.** A path.\n\n## Pass 2"))
    assert _classes(repo)["added"] == ["## Pass 1 > - **Works only here.**"]
    (refresh,) = sdlc.drift(repo)["refresh"]
    assert refresh["units"][0]["anchor"] == BULLET_B
    assert refresh["proposed"] == (plugin / "defaults" / "HEALTH.md").read_text(encoding="utf-8")


def test_drift_refreshed(repo: Path, plugin: Path) -> None:
    _record(repo)
    _default(plugin, REVIEW.replace("It asserts nothing.", "It asserts nothing real."))
    assert _classes(repo)["refreshed"] == [BULLET_B]
    (refresh,) = sdlc.drift(repo)["refresh"]
    assert "It asserts nothing real." in refresh["proposed"]


def test_drift_removed(repo: Path, plugin: Path) -> None:
    _record(repo)
    _default(plugin, REVIEW.replace("- **An error swallowed.** A bare except.\n", ""))
    assert _classes(repo)["removed"] == [BULLET_A]
    (refresh,) = sdlc.drift(repo)["refresh"]
    assert "An error swallowed" not in refresh["proposed"]
    assert "A test that can't fail" in refresh["proposed"]


def test_drift_conflict_both(repo: Path, plugin: Path) -> None:
    _record(repo)
    _host(repo, REVIEW.replace("A bare except.", "A bare except, or a pass."))
    _default(plugin, REVIEW.replace("A bare except.", "An except that hides it."))
    assert _classes(repo)["conflict"] == [BULLET_A]
    found = sdlc.drift(repo)
    assert found["refresh"] == []
    (conflict,) = [r for r in found["report"] if r["class"] == "conflict"]
    assert "or a pass" in conflict["host"] and "hides it" in conflict["default"]


def test_drift_conflict_removed_but_edited(repo: Path, plugin: Path) -> None:
    _record(repo)
    _host(repo, REVIEW.replace("A bare except.", "A bare except, or a pass."))
    _default(plugin, REVIEW.replace("- **An error swallowed.** A bare except.\n", ""))
    assert _classes(repo)["conflict"] == [BULLET_A]


def test_drift_own(repo: Path, plugin: Path) -> None:
    _record(repo)
    _host(repo, REVIEW + "\n## Pass 9 — Ours\n\nOnly here.\n")
    assert _classes(repo)["own"] == ["## Pass 9 — Ours"]
    assert sdlc.drift(repo)["refresh"] == []


def test_drift_host_removed(repo: Path, plugin: Path) -> None:
    _record(repo)
    _host(repo, REVIEW.replace("- **An error swallowed.** A bare except.\n", ""))
    assert _classes(repo)["host-removed"] == [BULLET_A]
    assert sdlc.drift(repo)["refresh"] == [], "a block the host took out stays out"


def test_drift_edited_is_left_alone(repo: Path, plugin: Path) -> None:
    _record(repo)
    _host(repo, REVIEW.replace("The contract.", "Our contract, in AGENTS.md."))
    assert _classes(repo)["edited"] == ["## Pass 2"]
    assert sdlc.drift(repo)["refresh"] == [] and sdlc.drift(repo)["report"] == []


def test_a_refresh_keeps_every_other_block_as_written(repo: Path, plugin: Path) -> None:
    _record(repo)
    host = REVIEW.replace("The contract.", "Our contract.") + "\n## Ours\n\nMine.\n"
    _host(repo, host)
    _default(plugin, REVIEW.replace("It asserts nothing.", "It asserts nothing real."))
    (refresh,) = sdlc.drift(repo)["refresh"]
    assert refresh["proposed"] == host.replace("It asserts nothing.", "It asserts nothing real.")


def test_whitespace_alone_is_not_drift(repo: Path, plugin: Path) -> None:
    _record(repo)
    _host(repo, REVIEW.replace("Look for these.\n", "Look for these.   \n\n\n"))
    assert set(_classes(repo)) == {"current"}


# ── R3: no manifest ─────────────────────────────────────────────────────────────────────────


def test_drift_without_manifest_is_two_way(repo: Path, plugin: Path) -> None:
    _host(repo, REVIEW.replace("The contract.", "Ours.") + "\n## Ours\n\nMine.\n")
    _default(plugin, REVIEW + "\n## Pass 3\n\nNew.\n")
    found = sdlc.drift(repo)
    assert found["base"] == "none" and found["version"]["manifest"] is None
    classes = _classes(repo)
    assert classes["differs"] == ["## Pass 2"]
    assert classes["added"] == ["## Pass 3"]
    assert classes["own"] == ["## Ours"]
    assert [r["unit"] for r in found["report"] if r["class"] == "differs"] == ["## Pass 2"]


def test_a_downgrade_proposes_nothing(repo: Path, plugin: Path, monkeypatch) -> None:
    _record(repo)
    _default(plugin, REVIEW + "\n## Pass 3\n\nNew.\n")
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.0.0")
    found = sdlc.drift(repo)
    assert found["refresh"] == []
    assert [r["class"] for r in found["report"]] == ["downgrade"]


# ── R4: config ──────────────────────────────────────────────────────────────────────────────


def test_retired_key_is_breaking(repo: Path, plugin: Path, monkeypatch) -> None:
    retired = {"commands.gate": {"now": "commands.check", "since": "1.1.0", "do": "rename it"}}
    monkeypatch.setattr(sdlc, "RETIRED_KEYS", retired)
    (repo / ".sdlc" / "config.toml").write_text('[commands]\ngate = "true"\n', encoding="utf-8")
    (breaking,) = sdlc.drift(repo)["breaking"]
    assert breaking["where"] == "commands.gate" and breaking["now"] == "commands.check"
    assert breaking["fix"] == "rename it"


def test_unknown_key_is_reported(repo: Path, plugin: Path) -> None:
    (repo / ".sdlc" / "config.toml").write_text('[commands]\nbuld = "make"\n', encoding="utf-8")
    found = sdlc.drift(repo)
    assert found["breaking"] == []
    assert [(r["where"], r["class"]) for r in found["report"]] == [("commands.buld", "unknown")]


def test_new_keys_listed(repo: Path, plugin: Path) -> None:
    manifest = _record(repo)
    manifest["config_keys"].remove("metrics.stop_allowance")
    (repo / ".sdlc" / "setup.json").write_text(json.dumps(manifest), encoding="utf-8")
    (new,) = [r for r in sdlc.drift(repo)["report"] if r["class"] == "new"]
    assert new["where"] == "metrics.stop_allowance" and new["default"] == 1


def test_retired_keys_point_at_live_keys() -> None:
    live = {f"{s}.{k}" for s, keys in sdlc.CONFIG_KEYS.items() for k in keys}
    for old, entry in sdlc.RETIRED_KEYS.items():
        assert old not in live, f"{old} is retired but still read"
        assert entry.get("now") is None or entry["now"] in live, f"{old} → {entry['now']}"
        assert entry.get("since") and entry.get("do"), f"{old} says when and what to do"


# ── R5: template overrides ──────────────────────────────────────────────────────────────────


def test_override_missing_a_read_is_breaking(repo: Path, plugin: Path) -> None:
    (repo / ".sdlc" / "templates").mkdir()
    text = (ROOT / "templates" / "intent.md").read_text(encoding="utf-8")
    (repo / ".sdlc" / "templates" / "intent.md").write_text(
        text.replace("## Open questions", "## Questions"), encoding="utf-8"
    )
    (breaking,) = sdlc.drift(repo)["breaking"]
    assert breaking["where"] == ".sdlc/templates/intent.md"
    assert "## Open questions" in breaking["detail"]


def test_an_override_plan_without_files_to_change_is_reported(repo: Path, plugin: Path) -> None:
    """088: the board reads `plan.md`'s `## Files to change`, so an override without it breaks."""
    (repo / ".sdlc" / "templates").mkdir()
    text = (ROOT / "templates" / "plan.md").read_text(encoding="utf-8")
    (plugin / "templates" / "plan.md").write_text(text, encoding="utf-8")
    (repo / ".sdlc" / "templates" / "plan.md").write_text(
        text.replace("## Files to change", "## Files"), encoding="utf-8"
    )
    (breaking,) = sdlc.drift(repo)["breaking"]
    assert breaking["where"] == ".sdlc/templates/plan.md"
    assert "## Files to change" in breaking["detail"]


def test_an_override_direction_without_next_major_release_is_breaking(
    repo: Path, plugin: Path
) -> None:
    """546 R14: `release --check` reads the section, so an override without it is misread."""
    (repo / ".sdlc" / "templates").mkdir()
    text = (ROOT / "templates" / "direction.md").read_text(encoding="utf-8")
    (plugin / "templates" / "direction.md").write_text(text, encoding="utf-8")
    (repo / ".sdlc" / "templates" / "direction.md").write_text(
        text.replace("## Next major release", "## Later"), encoding="utf-8"
    )
    (breaking,) = sdlc.drift(repo)["breaking"]
    assert breaking["where"] == ".sdlc/templates/direction.md"
    assert "## Next major release" in breaking["detail"]


def test_changed_template_is_reported(repo: Path, plugin: Path) -> None:
    (repo / ".sdlc" / "templates").mkdir()
    text = (ROOT / "templates" / "intent.md").read_text(encoding="utf-8")
    (repo / ".sdlc" / "templates" / "intent.md").write_text(text, encoding="utf-8")
    _record(repo)
    (plugin / "templates" / "intent.md").write_text(text + "\n## Risks\n\n<Risks.>\n")
    found = sdlc.drift(repo)
    assert [(r["where"], r["class"]) for r in found["report"]] == [
        (".sdlc/templates/intent.md", "changed")
    ]


def test_template_reads_exist_in_the_plugins_templates() -> None:
    for name in sdlc.TEMPLATE_READS:
        text = (ROOT / "templates" / name).read_text(encoding="utf-8")
        assert sdlc._template_misses(name, text) == [], f"TEMPLATE_READS names what {name} lacks"


# ── R6: kept apart ──────────────────────────────────────────────────────────────────────────


def test_drift_keeps_breaking_refresh_and_report_apart(repo: Path, plugin: Path) -> None:
    _record(repo)
    _default(plugin, REVIEW.replace("It asserts nothing.", "It asserts nothing real."))
    (repo / ".sdlc" / "config.toml").write_text('[commands]\nbuld = "make"\n', encoding="utf-8")
    (repo / ".sdlc" / "templates").mkdir()
    (repo / ".sdlc" / "templates" / "issue.md").write_text("No artifacts here.\n")
    found = sdlc.drift(repo)
    assert [b["where"] for b in found["breaking"]] == [".sdlc/templates/issue.md"]
    assert [r["path"] for r in found["refresh"]] == [".sdlc/HEALTH.md"]
    assert [r["where"] for r in found["report"]] == ["commands.buld"]


# ── 357: a deprecated or retired factory key ────────────────────────────────────────────────

FACTORY = ".sdlc/factory.toml"
# A comment above the key, a trailing comment on it and a table below it (357 R6).
FACTORY_TEXT = "# the budget\ngate_jobs = 3   # two gates swapped\n\n[machine]\nslots = 8\n"


def _factory_on_main(repo: Path, text: str) -> None:
    """Commit `text` as `main`'s `.sdlc/factory.toml`; the checkout stays on `main`."""
    (repo / FACTORY).write_bytes(text.encode("utf-8"))
    _git(repo, "add", FACTORY)
    _git(repo, "commit", "-q", "-m", "factory")


def _factory_entries(found: dict) -> list[dict]:
    return [e for e in found["breaking"] + found["report"] if e["what"] == "factory"]


def _worktree(repo: Path, name: str = "001-reopen-drafts") -> Path:
    where = repo / ".claude" / "worktrees" / name
    _git(repo, "worktree", "add", "-q", "-b", name, str(where))
    return where


def test_a_deprecated_factory_key_is_reported(repo, plugin) -> None:
    """357 R2: a listed key the base branch's `factory.toml` sets, while the plugin is older than
    its `until`, is one `report` entry with its line, what replaces it and when it stops being
    read."""
    _factory_on_main(repo, FACTORY_TEXT)
    found = sdlc.drift(repo)
    (entry,) = [e for e in found["report"] if e["what"] == "factory"]
    assert entry["class"] == "deprecated" and entry["where"] == f"{FACTORY}: gate_jobs"
    assert (entry["line"], entry["text"]) == (2, "gate_jobs = 3   # two gates swapped")
    assert (entry["now"], entry["until"]) == ("[machine] slots", "1.16.0")
    assert "1.16.0" in entry["detail"] and "[machine] slots" in entry["fix"]
    assert not any(e["what"] == "factory" for e in found["breaking"])
    _factory_on_main(repo, "gate_jobs = 1\n")
    (entry,) = _factory_entries(sdlc.drift(repo))
    assert "changes nothing" in entry["fix"], entry["fix"]


def test_a_deprecated_factory_key_keeps_setup_incomplete(tmp_path, monkeypatch, capsys) -> None:
    """357 R2: on the setup case's fixture, which `readiness` calls complete, `gate_jobs`
    committed to the base branch's `factory.toml` makes it incomplete."""
    repo = tmp_path / "set-up"
    repo.mkdir()
    subprocess.run(
        ["sh", str(ROOT / "evals" / "scaffold.sh"), "set-up"],
        cwd=repo, check=True, capture_output=True, encoding="utf-8",
    )  # fmt: skip
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.1.0")
    _record(repo)

    def complete() -> bool:
        capsys.readouterr()
        assert sdlc.cmd_readiness(repo) == 0
        return json.loads(capsys.readouterr().out)["complete"]

    assert complete() is True
    _factory_on_main(repo, FACTORY_TEXT)
    assert complete() is False


def test_a_retired_factory_key_is_breaking(repo, plugin, monkeypatch) -> None:
    """357 R3: at or past the key's `until`, the plugin no longer reads it: `breaking`, no
    class."""
    _factory_on_main(repo, FACTORY_TEXT)
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.16.0")
    found = sdlc.drift(repo)
    (entry,) = [e for e in found["breaking"] if e["what"] == "factory"]
    assert "class" not in entry and "no longer reads" in entry["detail"]
    assert not any(e["what"] == "factory" for e in found["report"])


def test_no_factory_key_reports_nothing(repo, plugin) -> None:
    """357 R4: no file, no listed key, a file that won't parse, or no base branch: drift is what
    it was."""
    before = sdlc.drift(repo)
    _factory_on_main(repo, "[machine]\nslots = 8\n# gate_jobs = 3\n")
    assert sdlc.drift(repo) == before
    _factory_on_main(repo, "gate_jobs = = 3\n")
    assert sdlc.drift(repo) == before
    _factory_on_main(repo, "gate_jobs = 3\n")
    assert _factory_entries(sdlc.drift(repo))
    other = repo.parent / "no-base"
    (other / ".sdlc").mkdir(parents=True)
    (other / FACTORY).write_text("gate_jobs = 3\n", encoding="utf-8")
    _git(other, "init", "-q", "-b", "trunk")
    _git(other, "add", "-A")
    _git(other, "commit", "-q", "-m", "init")
    # Its one branch is `trunk`, with no remote: no base branch is detected.
    assert not _factory_entries(sdlc.drift(other)), "no base branch: nothing read"


def test_a_changes_factory_toml_is_never_read_for_the_base_branchs(repo, plugin) -> None:
    """357 R5: a change's own `factory.toml` neither invents nor hides a key the base branch
    holds."""
    tree = _worktree(repo)
    (tree / FACTORY).write_text("gate_jobs = 3\n", encoding="utf-8")
    _git(tree, "add", FACTORY)
    _git(tree, "commit", "-q", "-m", "the change's own")
    assert not _factory_entries(sdlc.drift(tree))
    (tree / FACTORY).write_text("[machine]\nslots = 8\n", encoding="utf-8")
    _git(tree, "add", FACTORY)
    _git(tree, "commit", "-q", "-m", "no gate_jobs on the change")
    _factory_on_main(repo, "gate_jobs = 3\n")
    (entry,) = _factory_entries(sdlc.drift(tree))
    assert entry["line"] == 1 and "proposed" not in entry, "never proposed from a worktree"
    assert "main checkout" in entry["fix"], entry["fix"]


def test_setup_proposes_removing_only_the_keys_line(repo, plugin) -> None:
    """357 R6: on the base branch, `proposed` is the working file less exactly the key's line,
    every other byte kept, an uncommitted edit included; none from a worktree, and none for a key
    the line scan can't name."""
    text = FACTORY_TEXT.replace("\n", "\r\n", 1)  # a CRLF line, kept as written
    _factory_on_main(repo, text)
    (entry,) = _factory_entries(sdlc.drift(repo))
    assert entry["path"] == FACTORY
    assert entry["proposed"] == "# the budget\r\n\n[machine]\nslots = 8\n"
    (repo / FACTORY).write_bytes((text + "mode = 'auto'\n").encode("utf-8"))
    (entry,) = _factory_entries(sdlc.drift(repo))
    assert entry["proposed"] == "# the budget\r\n\n[machine]\nslots = 8\nmode = 'auto'\n"
    _git(repo, "checkout", "--", FACTORY)
    tree = _worktree(repo)
    assert "proposed" not in _factory_entries(sdlc.drift(tree))[0]
    _factory_on_main(repo, '"gate_jobs" = 3\n')
    (entry,) = _factory_entries(sdlc.drift(repo))
    assert "proposed" not in entry and entry["line"] is None
    assert "by hand" in entry["fix"], entry["fix"]


def test_a_removed_factory_key_waits_only_for_its_commit(repo, plugin) -> None:
    """357 R7: the key's line removed and not yet committed is no entry, and `uncommitted` names
    the file; an unrelated edit to it is never setup's to commit."""
    _factory_on_main(repo, FACTORY_TEXT)
    (entry,) = _factory_entries(sdlc.drift(repo))
    (repo / FACTORY).write_bytes(entry["proposed"].encode("utf-8"))
    assert not _factory_entries(sdlc.drift(repo))
    assert FACTORY in sdlc.setup_uncommitted(repo)
    (repo / FACTORY).write_bytes((FACTORY_TEXT + "mode = 'auto'\n").encode("utf-8"))
    assert FACTORY not in sdlc.setup_uncommitted(repo)
    (repo / FACTORY).write_bytes(entry["proposed"].replace("slots = 8", "slots = 6").encode())
    assert FACTORY not in sdlc.setup_uncommitted(repo)


def test_a_removed_factory_key_waits_for_its_commit_under_autocrlf(repo, plugin) -> None:
    """357 R7: with `core.autocrlf=true` (Git for Windows' default) the blob is LF and the
    checkout CRLF; the removal still counts as exact, so `uncommitted` names the file."""
    _git(repo, "config", "core.autocrlf", "true")
    _factory_on_main(repo, FACTORY_TEXT)
    (repo / FACTORY).unlink()
    _git(repo, "checkout", "--", FACTORY)
    assert b"\r\n" in (repo / FACTORY).read_bytes(), "the checkout is CRLF"
    (entry,) = _factory_entries(sdlc.drift(repo))
    assert entry["proposed"] == "# the budget\r\n\r\n[machine]\r\nslots = 8\r\n"
    (repo / FACTORY).write_bytes(entry["proposed"].encode("utf-8"))
    assert not _factory_entries(sdlc.drift(repo))
    assert FACTORY in sdlc.setup_uncommitted(repo)


# ── R8: reset ───────────────────────────────────────────────────────────────────────────────


def test_reset_deletes_only_an_override(repo: Path, plugin: Path) -> None:
    (repo / ".sdlc" / "templates").mkdir()
    (repo / ".sdlc" / "templates" / "intent.md").write_text("ours\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "override")
    assert sdlc.cmd_reset(repo, "intent.md", check_only=True) == 0
    assert (repo / ".sdlc" / "templates" / "intent.md").exists()
    assert sdlc.cmd_reset(repo, "intent.md") == 0
    assert not (repo / ".sdlc" / "templates" / "intent.md").exists()
    assert (repo / ".sdlc" / "HEALTH.md").exists()


@pytest.mark.parametrize("name", ["../REVIEW.md", "REVIEW.md", "", "..", "sub/intent.md"])
def test_reset_refuses_other_paths(repo: Path, plugin: Path, name: str) -> None:
    assert sdlc.cmd_reset(repo, name) == 1
    assert (repo / ".sdlc" / "HEALTH.md").exists()


def test_reset_refuses_an_uncommitted_override(repo: Path, plugin: Path) -> None:
    (repo / ".sdlc" / "templates").mkdir()
    (repo / ".sdlc" / "templates" / "intent.md").write_text("ours\n", encoding="utf-8")
    assert sdlc.cmd_reset(repo, "intent.md") == 1
    assert (repo / ".sdlc" / "templates" / "intent.md").exists()


# ── R9, R10: uninstall ──────────────────────────────────────────────────────────────────────

INTENT = "---\nid: {id}\nslug: {slug}\ntier: 1\nstage: {stage}\n---\n\n# {id} — x\n"


def _setup(root: Path, settings: dict | None = None, line: bool = True) -> None:
    """What setup writes, committed: its allow rules into the settings, the ignore line."""
    data = settings or {}
    data.setdefault("permissions", {}).setdefault("allow", []).extend(sdlc.ALLOW_RULES)
    (root / ".claude").mkdir(exist_ok=True)
    (root / ".claude" / "settings.json").write_text(
        json.dumps(data, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    assert sdlc.cmd_record(root, [".sdlc/config.toml", ".sdlc/HEALTH.md"], line) == 0
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "setup")


@pytest.fixture
def bare(tmp_path: Path) -> Path:
    """A repo before setup: a README, its own settings and an ignore file without the line."""
    root = tmp_path / "bare"
    (root / ".claude").mkdir(parents=True)
    (root / "README.md").write_text("a repo\n", encoding="utf-8", newline="\n")
    (root / ".gitignore").write_text("node_modules/\n", encoding="utf-8", newline="\n")
    settings = {"model": "x", "permissions": {"allow": ["Bash(ls *)"], "deny": ["Bash(rm *)"]}}
    (root / ".claude" / "settings.json").write_text(
        json.dumps(settings, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _set_up(root: Path) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "true"\n', encoding="utf-8", newline="\n"
    )
    (root / ".sdlc" / "HEALTH.md").write_text(REVIEW, encoding="utf-8", newline="\n")
    (root / ".gitignore").write_text(
        "node_modules/\n.claude/worktrees/\n", encoding="utf-8", newline="\n"
    )
    (root / "AGENTS.md").write_text(
        "# Guide\n\nRun /sdlc:intent first.\n", encoding="utf-8", newline="\n"
    )
    settings = json.loads((root / ".claude" / "settings.json").read_text(encoding="utf-8"))
    _setup(root, settings)


def _files(root: Path) -> dict[str, str]:
    return {
        p.relative_to(root).as_posix(): p.read_text(encoding="utf-8")
        for p in root.rglob("*")
        if p.is_file() and ".git" not in p.relative_to(root).parts
    }


@pytest.mark.portable
def test_uninstall_leaves_the_pre_setup_tree(bare: Path, plugin: Path) -> None:
    before = _files(bare)
    _set_up(bare)
    head = _git(bare, "rev-parse", "HEAD")
    assert sdlc.cmd_uninstall(bare, check_only=True) == 0
    assert (bare / ".sdlc" / "config.toml").exists(), "--check writes nothing"
    assert sdlc.cmd_uninstall(bare) == 0
    after = _files(bare)
    assert after.pop("AGENTS.md").startswith("# Guide"), "the context doc is left"
    assert {k: v for k, v in after.items() if k != ".claude/settings.json"} == {
        k: v for k, v in before.items() if k != ".claude/settings.json"
    }
    assert json.loads(after[".claude/settings.json"]) == json.loads(
        before[".claude/settings.json"]
    ), "unrelated keys and rules kept, the plugin's gone"
    assert _git(bare, "rev-parse", "HEAD") == head, "uninstall commits nothing"


def test_uninstall_lists_the_context_lines_naming_the_plugin(bare: Path, plugin, capsys) -> None:
    _set_up(bare)
    capsys.readouterr()
    sdlc.cmd_uninstall(bare, check_only=True)
    plan = json.loads(capsys.readouterr().out)
    assert plan["mentions"] == [{"path": "AGENTS.md", "line": 3, "text": "Run /sdlc:intent first."}]
    assert sorted(plan["remove"]) == [".sdlc/HEALTH.md", ".sdlc/config.toml", ".sdlc/setup.json"]


def test_uninstall_lists_the_passage_s_lines(bare: Path, plugin, capsys) -> None:
    """795 R9: each non-blank line of the passage as setup renders it is listed among the lines
    naming the plugin, its heading and the lines naming no skill and no path included."""
    _set_up(bare)
    passage = sdlc.guide_passage(bare)["text"]
    guide = bare / "AGENTS.md"
    text = guide.read_text(encoding="utf-8") + "\n" + passage
    guide.write_text(text, encoding="utf-8", newline="\n")
    capsys.readouterr()
    sdlc.cmd_uninstall(bare, check_only=True)
    listed = {m["text"] for m in json.loads(capsys.readouterr().out)["mentions"]}
    lines = [line.strip() for line in passage.splitlines() if line.strip()]
    assert "## Changes go through sdlc" in lines
    assert [line for line in lines if line not in listed] == []
    assert "# Guide" not in listed


def _answer_off(root: Path, settings_value: object) -> None:
    """The host answered off; the shared settings hold `settings_value` as their attribution."""
    (root / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "true"\n\n[git]\nattribution = false\n', encoding="utf-8"
    )
    path = root / ".claude" / "settings.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["attribution"] = settings_value
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def test_record_marks_the_attribution_setup_s_only_when_off_and_matching(bare, plugin) -> None:
    _set_up(bare)
    assert _record(bare)["attribution"] is False, "unanswered: nothing of setup's"
    _answer_off(bare, {"commit": "Ours"})
    assert _record(bare)["attribution"] is False, "a value the host wrote is the host's"
    _answer_off(bare, sdlc.ATTRIBUTION_OFF)
    assert _record(bare)["attribution"] is True


def test_uninstall_takes_setup_s_attribution_and_leaves_one_it_didn_t_write(
    bare, plugin, capsys
) -> None:
    _set_up(bare)
    _answer_off(bare, sdlc.ATTRIBUTION_OFF)
    _record(bare)
    _git(bare, "add", "-A")
    _git(bare, "commit", "-q", "-m", "answer off")
    capsys.readouterr()
    assert sdlc.cmd_uninstall(bare) == 0
    settings = json.loads((bare / ".claude" / "settings.json").read_text(encoding="utf-8"))
    assert "attribution" not in settings and settings["model"] == "x"

    _git(bare, "checkout", "-q", "--", ".")
    _git(bare, "clean", "-q", "-fd")
    _answer_off(bare, {"commit": "Changed since"})
    _git(bare, "add", "-A")
    _git(bare, "commit", "-q", "-m", "changed by hand")
    capsys.readouterr()
    assert sdlc.cmd_uninstall(bare) == 0
    plan = json.loads(capsys.readouterr().out)
    why = "its attribution isn't setup's, or changed since setup wrote it"
    assert {"path": ".claude/settings.json attribution", "why": why} in plan["left"]
    settings = json.loads((bare / ".claude" / "settings.json").read_text(encoding="utf-8"))
    assert settings["attribution"] == {"commit": "Changed since"}


def test_uninstall_removes_a_settings_file_setup_created_once_empty(repo, plugin) -> None:
    (repo / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "true"\n\n[git]\nattribution = false\n', encoding="utf-8"
    )
    (repo / ".claude").mkdir(exist_ok=True)
    settings = {
        "permissions": {"allow": list(sdlc.ALLOW_RULES)},
        "attribution": sdlc.ATTRIBUTION_OFF,
    }
    (repo / ".claude" / "settings.json").write_text(json.dumps(settings) + "\n", encoding="utf-8")
    assert sdlc.cmd_record(repo, [".claude/settings.json"], False) == 0
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "setup")
    assert sdlc.cmd_uninstall(repo) == 0
    assert not (repo / ".claude" / "settings.json").exists()


def test_uninstall_removes_the_ask_rule_setup_wrote(repo, plugin) -> None:
    """428 R15: the `ask` rule setup offered goes with its allow rules; the host's own stay."""
    (repo / ".claude").mkdir(exist_ok=True)
    own = "Bash(rm *)"
    settings = {"permissions": {"allow": list(sdlc.ALLOW_RULES), "ask": [own, *sdlc.ASK_RULES]}}
    (repo / ".claude" / "settings.json").write_text(json.dumps(settings) + "\n", encoding="utf-8")
    assert sdlc.cmd_record(repo, [".claude/settings.json"], False) == 0
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "setup")
    assert sdlc.cmd_uninstall(repo) == 0
    left = json.loads((repo / ".claude" / "settings.json").read_text(encoding="utf-8"))
    assert left["permissions"]["ask"] == [own]
    assert left["permissions"]["allow"] == []


def test_uninstall_keeps_a_preexisting_ignore_line(repo: Path, plugin: Path) -> None:
    _setup(repo, line=False)
    assert sdlc.cmd_uninstall(repo) == 0
    assert ".claude/worktrees/" in (repo / ".gitignore").read_text(encoding="utf-8")
    assert not (repo / ".sdlc").exists()


def test_uninstall_without_a_manifest_leaves_the_ignore_line(repo: Path, plugin: Path) -> None:
    """With no record of what setup added, the line may be the host's own: it stays, said so."""
    _setup(repo, line=True)
    _git(repo, "rm", "-q", str(sdlc.MANIFEST))
    _git(repo, "commit", "-q", "-m", "lose the record")
    assert sdlc.cmd_uninstall(repo) == 0
    assert ".claude/worktrees/" in (repo / ".gitignore").read_text(encoding="utf-8")
    assert not (repo / ".sdlc").exists()


def test_uninstall_leaves_what_git_doesnt_hold(repo: Path, plugin: Path) -> None:
    (repo / ".gitignore").write_text(".claude/worktrees/\n.sdlc/terms.local\n")
    (repo / ".sdlc" / "terms.local").write_text("a term\n")
    _setup(repo)
    assert sdlc.cmd_uninstall(repo) == 0
    assert (repo / ".sdlc" / "terms.local").read_text() == "a term\n"
    assert not (repo / ".sdlc" / "config.toml").exists()


def test_uninstall_never_removes_the_change_folder_under_sdlc(repo: Path, plugin: Path) -> None:
    """The change folder sits under `.sdlc/`, beside what setup wrote, but it is the repo's record:
    uninstall removes every file git holds there but it."""
    _setup(repo)
    (repo / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
    (repo / ".sdlc" / "work" / "inbox.md").write_text("# Inbox\n", encoding="utf-8")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "inbox")
    plan = sdlc.uninstall_plan(repo)
    assert not [p for p in plan["remove"] if p.startswith(".sdlc/work/")]
    assert {"path": ".sdlc/work/", "why": "the repo's record of its changes"} in plan["left"]
    assert sdlc.cmd_uninstall(repo) == 0
    assert (repo / ".sdlc" / "work" / "inbox.md").read_text() == "# Inbox\n"
    assert not (repo / ".sdlc" / "config.toml").exists()


def _change(root: Path, ident: str, slug: str, stage: str, worktree: bool) -> None:
    name = f"{ident}-{slug}"
    where = root
    if worktree:
        where = root / ".claude" / "worktrees" / name
        _git(root, "worktree", "add", "-q", "-b", name, str(where))
    (where / ".sdlc" / "work" / name).mkdir(parents=True)
    (where / ".sdlc" / "work" / name / "intent.md").write_text(
        INTENT.format(id=ident, slug=slug, stage=stage), encoding="utf-8"
    )
    _git(where, "add", "-A")
    _git(where, "commit", "-q", "-m", name)


def _refusals(root: Path, capsys) -> list[str]:
    capsys.readouterr()
    assert sdlc.cmd_uninstall(root) == 1
    assert (root / ".sdlc" / "config.toml").exists(), "a refusal removes nothing"
    return json.loads(capsys.readouterr().out)["refused"]


def test_uninstall_refuses_open_change(repo: Path, plugin: Path, capsys) -> None:
    _setup(repo)
    _change(repo, "001", "reopen-drafts", "build", worktree=False)
    (refusal,) = _refusals(repo, capsys)
    assert "001-reopen-drafts is open" in refusal


def test_uninstall_refuses_worktree(repo: Path, plugin: Path, capsys) -> None:
    _setup(repo)
    _git(repo, "worktree", "add", "-q", "-b", "002-stale", str(repo / ".claude/worktrees/x"))
    (refusal,) = _refusals(repo, capsys)
    assert "worktree 002-stale" in refusal


def test_uninstall_refuses_unclosed_shipped(repo: Path, plugin: Path, capsys) -> None:
    _setup(repo)
    _change(repo, "003", "landed", "shipped", worktree=True)
    (refusal,) = _refusals(repo, capsys)
    assert "003-landed is shipped but not closed" in refusal


def test_uninstall_refuses_uncommitted(repo: Path, plugin: Path, capsys) -> None:
    _setup(repo)
    (repo / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "false"\n')
    (refusal,) = _refusals(repo, capsys)
    assert ".sdlc/config.toml has uncommitted changes" in refusal


# ── R12: visible without a rerun ────────────────────────────────────────────────────────────


def _readiness(root: Path, capsys) -> dict:
    capsys.readouterr()
    sdlc.cmd_readiness(root)
    items = json.loads(capsys.readouterr().out)["items"]
    return next(i for i in items if i["name"] == "drift")


def test_readiness_drift_item(repo: Path, plugin: Path, capsys) -> None:
    _record(repo)
    assert _readiness(repo, capsys)["status"] == "ok"
    _default(plugin, REVIEW.replace("It asserts nothing.", "It asserts nothing real."))
    item = _readiness(repo, capsys)
    assert item["status"] == "warn" and "1 doc(s) to refresh" in item["detail"]
    (repo / ".sdlc" / "config.toml").unlink()
    assert _readiness(repo, capsys)["status"] == "n/a"


def _status(repo: Path, capsys) -> str:
    capsys.readouterr()
    assert sdlc.cli_status(repo, repo, argparse.Namespace(all=False)) == 0
    return capsys.readouterr().out


def test_a_release_that_changed_nothing_leaves_no_nudge(tmp_path, monkeypatch, capsys) -> None:
    """R1, the bug's steps, on the setup case's fixture, which `readiness` calls complete: set up
    at 1.1.0, then the plugin is 1.2.0 with every default as it was. Setup would stop at
    `complete`, so status sends no one to it."""
    repo = tmp_path / "set-up"
    repo.mkdir()
    subprocess.run(
        ["sh", str(ROOT / "evals" / "scaffold.sh"), "set-up"],
        cwd=repo, check=True, capture_output=True, encoding="utf-8",
    )  # fmt: skip
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.1.0")
    _record(repo)
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
    capsys.readouterr()
    assert sdlc.cmd_readiness(repo) == 0
    out = json.loads(capsys.readouterr().out)
    assert out["complete"] is True, [i for i in out["items"] if i["status"] not in ("ok", "n/a")]
    assert sdlc.setup_nudge(repo) is None
    assert "■ Setup" not in _status(repo, capsys)


def _land(repo: Path, target: str, land: str | None) -> None:
    text = f'[commands]\ncheck = "true"\n\n[archive]\ntarget = "{target}"\n'
    if land is not None:
        text += f'\n[git]\nland = "{land}"\n'
    (repo / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")


def test_an_unchosen_land_keeps_the_nudge_until_setup_records(
    repo: Path, plugin: Path, monkeypatch
) -> None:
    """603 R2: on GitHub with no `land` written, an older record nudges though the release changed
    nothing; a written `land`, another tracker or a current record leaves none, and the
    predicate is the file alone, no git and no network."""
    _land(repo, "github", None)
    _record(repo)
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
    assert not sdlc.drift_pending(sdlc.drift(repo))
    assert sdlc.setup_nudge(repo) == "set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup"
    for target, land in (("github", "local"), ("none", None)):
        _land(repo, target, land)
        assert sdlc.setup_nudge(repo) is None, (target, land)
    _land(repo, "github", None)

    def run(*args, **kwargs):
        raise AssertionError(f"land_unchosen ran {args}")

    with monkeypatch.context() as m:
        m.setattr(sdlc.subprocess, "run", run)
        assert sdlc.land_unchosen(repo) is True
    _record(repo)
    assert sdlc.setup_nudge(repo) is None, "once setup records, the nudge goes"


def test_an_unchosen_direct_keeps_the_nudge_until_one_is_written(
    repo: Path, plugin: Path, monkeypatch
) -> None:
    """782 R4: on GitHub with `land = "pr"` and no `direct`, an older record nudges though the
    release changed nothing, so the defaults are offered once on an update; once `direct` is
    written, `none` included, there is no nudge."""
    _land(repo, "github", "pr")
    _record(repo)
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
    assert not sdlc.drift_pending(sdlc.drift(repo))
    assert sdlc.setup_nudge(repo) == "set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup"
    config = repo / ".sdlc" / "config.toml"
    for direct in ("admin", "none"):
        _land(repo, "github", "pr")
        text = config.read_text(encoding="utf-8") + f'direct = "{direct}"\n'
        config.write_text(text, encoding="utf-8", newline="\n")
        assert sdlc.setup_nudge(repo) is None, direct


def test_a_missing_passage_keeps_the_nudge_until_setup_records(
    repo: Path, plugin: Path, monkeypatch
) -> None:
    """795 R8: with an older record and nothing else to draft, a guide without the passage keeps
    today's line, no new wording; the passage back, the host's `false` or a current record leaves
    none."""
    _record(repo)
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
    assert not sdlc.drift_pending(sdlc.drift(repo))
    assert sdlc.setup_nudge(repo) is None, "the fixture's guide holds the passage"
    guide = repo / "AGENTS.md"
    guide.write_text("# Guide\n", encoding="utf-8", newline="\n")
    assert sdlc.setup_nudge(repo) == "set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup"
    guide.write_text("# Guide\n\nWe start each change with /sdlc:intent.\n", encoding="utf-8")
    assert sdlc.setup_nudge(repo) is None, "the host's own words count"
    guide.write_text("# Guide\n", encoding="utf-8", newline="\n")
    config = repo / ".sdlc" / "config.toml"
    text = config.read_text(encoding="utf-8")
    config.write_text(text + "\n[docs]\nguide_passage = false\n", encoding="utf-8", newline="\n")
    assert sdlc.setup_nudge(repo) is None, "the host's no is an answer"
    config.write_text(text, encoding="utf-8", newline="\n")
    _record(repo)
    assert sdlc.setup_nudge(repo) is None, "once setup records, the nudge goes"
    for name in ("drift_pending", "setup_nudge", "cmd_readiness"):
        assert "passage_unasked()" in getattr(sdlc, name).__doc__, name


def test_a_release_that_changed_a_default_nudges_until_setup_records(
    repo: Path, plugin: Path, monkeypatch
) -> None:
    """R2, R4: a changed default under an older record keeps today's line until `record` runs;
    no config, no record and an unreadable record keep their own."""
    assert "no record" in sdlc.setup_nudge(repo)
    _record(repo)
    assert sdlc.setup_nudge(repo) is None
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
    _default(plugin, REVIEW.replace("It asserts nothing.", "It asserts nothing real."))
    assert sdlc.setup_nudge(repo) == "set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup"
    _record(repo)
    assert sdlc.setup_nudge(repo) is None
    manifest = repo / ".sdlc" / "setup.json"
    manifest.write_text("{not json", encoding="utf-8")
    assert sdlc.setup_nudge(repo).endswith("/sdlc:setup")
    (repo / ".sdlc" / "config.toml").unlink()
    assert sdlc.setup_nudge(repo) is None, "a repo not set up gets no nudge"


def test_a_report_only_drift_keeps_the_nudge(repo, plugin, monkeypatch, capsys) -> None:
    """R3: a new config key alone is drift setup would draft from, so the nudge and `complete`
    agree that setup has something to do."""
    manifest = _record(repo)
    manifest["config_keys"].remove("metrics.stop_allowance")
    (repo / ".sdlc" / "setup.json").write_text(json.dumps(manifest), encoding="utf-8")
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
    found = sdlc.drift(repo)
    assert found["report"] and not found["breaking"] and not found["refresh"]
    assert sdlc.drift_pending(found)
    assert sdlc.setup_nudge(repo) == "set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup"
    capsys.readouterr()
    assert sdlc.cmd_readiness(repo) == 0
    assert json.loads(capsys.readouterr().out)["complete"] is False


def test_a_current_record_runs_no_drift(repo: Path, plugin: Path, monkeypatch) -> None:
    """R4: a record at the running version, or newer, is one file read."""
    _record(repo)

    def boom(root):
        raise AssertionError("drift ran")

    monkeypatch.setattr(sdlc, "drift", boom)
    assert sdlc.setup_nudge(repo) is None
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.0.0")
    assert sdlc.setup_nudge(repo) is None


def test_a_doc_drift_cannot_read_keeps_the_nudge(repo, plugin, monkeypatch, capsys) -> None:
    """R5: a review doc that isn't UTF-8 keeps the line, and status still exits 0."""
    _record(repo)
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
    (repo / ".sdlc" / "REVIEW.md").write_bytes(b"# Review\n\n\xff\xfe not utf-8\n")
    line = "set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup"
    assert sdlc.setup_nudge(repo) == line
    assert f"■ Setup: {line}" in _status(repo, capsys)

    for error in (OSError("unreadable"), UnicodeDecodeError("utf-8", b"\xff", 0, 1, "bad")):

        def broken(root, error=error):
            raise error

        monkeypatch.setattr(sdlc, "drift", broken)
        assert sdlc.setup_nudge(repo) == line, type(error).__name__


def test_vet_strict_ignores_drift(repo: Path, plugin: Path, monkeypatch) -> None:
    """R9: a stale record with drift pending is a nudge, never a problem `vet` counts."""
    _record(repo)
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
    _default(plugin, REVIEW + "\n## Pass 3\n\nNew.\n")
    assert sdlc.drift(repo)["refresh"], "there is drift"
    assert sdlc.setup_nudge(repo), "and a nudge"
    assert sdlc.analyze(repo)["problems"] == [], "and it isn't a problem `vet` counts"


# ── Found at review ─────────────────────────────────────────────────────────────────────────


def test_a_repeated_key_is_its_own_block(repo: Path, plugin: Path) -> None:
    """A host that uses a default's bullet lead a second time keeps its own text when the
    default's is refreshed: each block is compared and rewritten on its own."""
    _record(repo)
    ours = "- **An error swallowed.** Ours: a retry that hides the cause.\n"
    _host(repo, REVIEW.replace("\n## Pass 2", f"{ours}\n## Pass 2"))
    _default(plugin, REVIEW.replace("A bare except.", "A bare except, or a pass."))
    assert _classes(repo)["refreshed"] == [BULLET_A]
    assert _classes(repo)["own"] == [f"{BULLET_A} (2)"]
    (refresh,) = sdlc.drift(repo)["refresh"]
    assert refresh["proposed"].count("A bare except, or a pass.") == 1
    assert ours.strip() in refresh["proposed"]


def test_the_shipped_defaults_have_one_block_per_key() -> None:
    paths = sorted([*(ROOT / "defaults").glob("*.md"), *(ROOT / "guide").glob("*.md")])
    assert paths, "the defaults were found"
    for path in paths:
        keys = [k for k, _ in sdlc.doc_units(path.read_text(encoding="utf-8"))]
        assert not [k for k in keys if k.endswith(")") and k.rsplit(" (", 1)[0] in keys], path


def test_a_moved_doc_is_reported(repo: Path, plugin: Path) -> None:
    _record(repo)
    (repo / ".sdlc" / "HEALTH.md").rename(repo / "HEALTH.md")
    (repo / ".sdlc" / "config.toml").write_text('[docs]\nhealth = "HEALTH.md"\n')
    (moved,) = [r for r in sdlc.drift(repo)["report"] if r["class"] == "moved"]
    assert moved["where"] == "HEALTH.md" and ".sdlc/HEALTH.md" in moved["detail"]


def test_uninstall_keeps_other_settings_text_as_written(repo: Path, plugin: Path) -> None:
    _setup(repo, {"note": "réglages partagés"})
    assert sdlc.cmd_uninstall(repo) == 0
    text = (repo / ".claude" / "settings.json").read_text(encoding="utf-8")
    assert "réglages partagés" in text and "sdlc.py" not in text


def test_uninstall_removes_the_settings_file_setup_created(repo: Path, plugin: Path) -> None:
    _setup(repo)
    manifest = json.loads((repo / ".sdlc" / "setup.json").read_text())
    manifest["created"].append(".claude/settings.json")
    (repo / ".sdlc" / "setup.json").write_text(json.dumps(manifest))
    _git(repo, "commit", "-qam", "record the settings")
    assert sdlc.cmd_uninstall(repo) == 0
    assert not (repo / ".claude" / "settings.json").exists()


# ── The review doc: the host's answers, read beside the plugin's guide ─────────────────────────

ANSWERS = """# Review

> This repo's additions.

## Pass 1

- **A loop that never ends.** Ours.

## Our own pass

Not under any heading the guide has.
"""


def _review(repo: Path, text: str) -> None:
    (repo / ".sdlc" / "REVIEW.md").write_text(text, encoding="utf-8")


def _guide(plugin: Path, text: str) -> None:
    (plugin / "guide" / "review.md").write_text(text, encoding="utf-8")


def test_record_writes_the_review_as_answers_with_the_guide_s_hash(repo, plugin) -> None:
    """The review is answers to the guide whatever it holds: no block hashes, only the guide's."""
    _review(repo, ANSWERS)
    review = _record(repo)["docs"]["review"]
    guide = (plugin / "guide" / "review.md").read_text(encoding="utf-8")
    want = {"path": ".sdlc/REVIEW.md", "layout": "answers", "guide": sdlc.unit_hash(guide)}
    assert review == want
    _review(repo, REVIEW)
    assert _record(repo)["docs"]["review"]["layout"] == "answers", "never read from the text"


def test_an_answers_file_drifts_by_the_guide_alone(repo, plugin) -> None:
    _review(repo, ANSWERS)
    _record(repo)
    out = sdlc.drift(repo)
    assert out["refresh"] == [] and out["docs"]["review"]["layout"] == "answers"
    unknown = [r for r in out["report"] if r.get("class") == "unknown" and r["what"] == "doc"]
    assert [r["unit"] for r in unknown] == ["## Our own pass"], "a bullet under Pass 1 is placed"
    assert not [r for r in out["report"] if r.get("class") == "guide-changed"]

    _guide(plugin, REVIEW.replace("The contract.", "The contract, now longer."))
    out = sdlc.drift(repo)
    changed = [r for r in out["report"] if r.get("class") == "guide-changed"]
    assert len(changed) == 1 and changed[0]["guide"].endswith("review.md")
    assert out["refresh"] == [] and out["breaking"] == [], "a note to read, never a refresh"


# ── 436: setup commits what it wrote ────────────────────────────────────────────────────────


def _ident(root: Path) -> None:
    """The identity the script's own commit is made under, as a host's git config gives it."""
    _git(root, "config", "user.name", "t")
    _git(root, "config", "user.email", "t@t")


def _setup_commit(root: Path, capsys, *paths: str, check: bool = False) -> tuple[int, dict]:
    capsys.readouterr()
    code = sdlc.cmd_setup_commit(root, list(paths), check_only=check)
    return code, json.loads(capsys.readouterr().out)


def _first_setup(root: Path) -> list[str]:
    """What a first setup writes into `bare`, recorded: the paths it names to the commit."""
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "true"\n', encoding="utf-8", newline="\n"
    )
    (root / ".sdlc" / "HEALTH.md").write_text(REVIEW, encoding="utf-8", newline="\n")
    (root / ".gitignore").write_text(
        "node_modules/\n.claude/worktrees/\n", encoding="utf-8", newline="\n"
    )
    assert sdlc.cmd_record(root, [".sdlc/config.toml", ".sdlc/HEALTH.md"], True) == 0
    return [".sdlc/config.toml", ".sdlc/HEALTH.md", ".gitignore"]


def _state(root: Path) -> tuple[str, str, str]:
    """HEAD, what is staged, and the status: what a refusal or `--check` leaves as it was."""
    return (
        _git(root, "rev-parse", "HEAD"),
        _git(root, "diff", "--cached", "--name-only"),
        _git(root, "status", "--porcelain", "--untracked-files=all"),
    )


@pytest.mark.portable
def test_setup_commit_commits_only_its_paths(bare: Path, plugin: Path, capsys) -> None:
    """R1: one commit holding exactly the paths named and `.sdlc/setup.json`; the person's own
    modified and untracked files stay uncommitted and byte for byte as they were."""
    _ident(bare)
    paths = _first_setup(bare)
    (bare / "README.md").write_text("a repo, edited\n", encoding="utf-8", newline="\n")
    (bare / "notes.txt").write_text("mine\n", encoding="utf-8", newline="\n")
    code, out = _setup_commit(bare, capsys, *paths)
    assert code == 0, out
    assert sorted(_git(bare, "show", "--name-only", "--format=", "HEAD").splitlines()) == sorted(
        [*paths, ".sdlc/setup.json"]
    )
    assert out["sha"] and out["refusals"] == []
    status = _git(bare, "status", "--porcelain", "--untracked-files=all").splitlines()
    assert sorted(status) == ["?? notes.txt", "M README.md"]
    assert (bare / "README.md").read_text(encoding="utf-8") == "a repo, edited\n"
    assert (bare / "notes.txt").read_text(encoding="utf-8") == "mine\n"


def test_setup_commit_subject_first_and_refresh(bare: Path, plugin: Path, capsys) -> None:
    """R2: the first setup's subject, then a refresh's naming the plugin's version, which
    commits only what changed and lists the rest as unchanged."""
    _ident(bare)
    paths = _first_setup(bare)
    code, out = _setup_commit(bare, capsys, *paths)
    assert code == 0, out
    assert out["subject"] == "Set the repo up for the sdlc plugin"
    assert _git(bare, "log", "-1", "--format=%s") == "Set the repo up for the sdlc plugin"

    (bare / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "true"\nbuild = "true"\n', encoding="utf-8", newline="\n"
    )
    code, out = _setup_commit(bare, capsys, ".sdlc/config.toml", ".sdlc/HEALTH.md")
    assert code == 0, out
    assert out["subject"] == "Refresh the sdlc setup for 1.1.0"
    assert _git(bare, "log", "-1", "--format=%s") == "Refresh the sdlc setup for 1.1.0"
    assert out["commit"] == [".sdlc/config.toml"]
    assert sorted(out["unchanged"]) == [".sdlc/HEALTH.md", ".sdlc/setup.json"]
    assert _git(bare, "show", "--name-only", "--format=", "HEAD") == ".sdlc/config.toml"


def test_setup_commit_carries_no_attribution(bare: Path, plugin: Path, capsys) -> None:
    """R3: the message is the subject alone, no body and no trailer."""
    _ident(bare)
    code, _ = _setup_commit(bare, capsys, *_first_setup(bare))
    assert code == 0
    raw = subprocess.run(
        ["git", "-C", str(bare), "log", "-1", "--format=%B"],
        capture_output=True, encoding="utf-8", check=True,
    ).stdout  # fmt: skip
    assert raw.rstrip("\n") == "Set the repo up for the sdlc plugin"
    assert raw.count("\n") <= 2, "no body"
    for word in ("Co-Authored-By", "Claude", "Generated with"):
        assert word not in raw


def _refusal_case(case: str, bare: Path, tmp_path: Path) -> tuple[Path, list[str], str]:
    """(where to run it, the paths to name, a word the refusal holds) for each R4 case."""
    paths = _first_setup(bare)
    if case == "a":
        return _worktree(bare), paths, "worktree"
    if case == "b":
        fresh = tmp_path / "fresh"
        fresh.mkdir()
        _git(fresh, "init", "-q", "-b", "main")
        _ident(fresh)
        return fresh, [".gitignore"], "base branch"
    if case == "c":
        _git(bare, "switch", "-q", "-c", "elsewhere")
        return bare, paths, "isn't on main"
    if case == "d":
        return bare, [*paths, "src/app.py"], "src/app.py"
    if case == "d-work":
        return bare, [*paths, ".sdlc/work/inbox.md"], ".sdlc/work/inbox.md"
    if case == "d-up":
        return bare, [*paths, "../outside"], "../outside"
    if case == "d-abs":
        return bare, [*paths, (bare / "README.md").as_posix()], "README.md"
    if case == "e":
        _git(bare, "add", ".sdlc/config.toml")
        return bare, paths, "staged"
    # f: everything named is already committed.
    _git(bare, "add", "-A")
    _git(bare, "commit", "-q", "-m", "by hand")
    return bare, paths, "nothing to commit"


@pytest.mark.parametrize("case", ["a", "b", "c", "d", "d-work", "d-up", "d-abs", "e", "f"])
def test_setup_commit_refuses(bare: Path, plugin: Path, tmp_path: Path, capsys, case) -> None:
    """R4: each refusal exits 1 with HEAD, the index and the tree as they were."""
    _ident(bare)
    where, paths, word = _refusal_case(case, bare, tmp_path)
    home = sdlc.main_root(where)
    before = _state(home) if case != "b" else None
    staged = _git(home, "diff", "--cached", "--name-only")
    code, out = _setup_commit(where, capsys, *paths)
    assert code == 1
    assert out["sha"] is None
    assert any(word in r for r in out["refusals"]), out["refusals"]
    assert _git(home, "diff", "--cached", "--name-only") == staged, "nothing staged"
    if before is not None:
        assert _state(home) == before


def test_setup_commit_failed_commit_leaves_the_index(bare: Path, plugin: Path, capsys) -> None:
    """R5: a hook that refuses the commit leaves HEAD, nothing staged, and git's word."""
    _ident(bare)
    paths = _first_setup(bare)
    hook = bare / ".git" / "hooks" / "pre-commit"
    hook.write_text("#!/bin/sh\necho no commits today >&2\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    before = _state(bare)
    code, out = _setup_commit(bare, capsys, *paths)
    assert code == 1 and out["sha"] is None
    assert any("no commits today" in r for r in out["refusals"]), out["refusals"]
    assert _state(bare) == before


def test_setup_commit_check_writes_nothing(bare: Path, plugin: Path, capsys) -> None:
    """R6: `--check` changes nothing, names the subject, and shows an edit already there."""
    _ident(bare)
    (bare / "AGENTS.md").write_text("# Guide\n", encoding="utf-8", newline="\n")
    _git(bare, "add", "AGENTS.md")
    _git(bare, "commit", "-q", "-m", "guide")
    paths = _first_setup(bare)
    (bare / "AGENTS.md").write_text("# Guide\n\nMy own line.\n", encoding="utf-8", newline="\n")
    before = _state(bare)
    # Asked before the write: a doc this run creates is no record's yet, but the config names it.
    code, out = _setup_commit(bare, capsys, *paths, "AGENTS.md", ".sdlc/REVIEW.md", check=True)
    assert code == 0, out
    assert ".sdlc/REVIEW.md" in out["unchanged"]
    assert _state(bare) == before
    assert out["subject"] == "Set the repo up for the sdlc plugin" and out["sha"] is None
    assert "+My own line." in out["dirty"]["AGENTS.md"]
    assert "node_modules/" in out["dirty"][".gitignore"]
    assert "[commands]" in out["dirty"][".sdlc/config.toml"], "an untracked file, whole"
    _git(bare, "add", ".sdlc/config.toml")
    code, out = _setup_commit(bare, capsys, *paths, check=True)
    assert code == 1 and any("staged" in r for r in out["refusals"])


def test_setup_may_commit_the_passage_s_target(bare: Path, plugin: Path, capsys) -> None:
    """795 R10: a guide a `CLAUDE.md` only imports, outside `docs.context`, is the passage's
    target, which setup may commit."""
    _ident(bare)
    (bare / "CLAUDE.md").write_text("@docs/GUIDE.md\n", encoding="utf-8", newline="\n")
    paths = _first_setup(bare)
    assert sdlc.guide_passage(bare)["target"] == "docs/GUIDE.md"
    (bare / "docs").mkdir()
    (bare / "docs" / "GUIDE.md").write_text(_with_passage(bare), encoding="utf-8", newline="\n")
    code, out = _setup_commit(bare, capsys, *paths, "CLAUDE.md", "docs/GUIDE.md", check=True)
    assert code == 0, out["refusals"]
    assert "docs/GUIDE.md" in out["dirty"], out


def test_uninstall_lists_the_passage_in_an_imported_guide(bare: Path, plugin, capsys) -> None:
    """807: a passage in a guide `CLAUDE.md` only imports is listed by its own path and lines."""
    _set_up(bare)
    passage = sdlc.guide_passage(bare)["text"]
    (bare / "AGENTS.md").write_text("# Guide\n", encoding="utf-8", newline="\n")
    (bare / "CLAUDE.md").write_text("@docs/GUIDE.md\n", encoding="utf-8", newline="\n")
    (bare / "docs").mkdir()
    (bare / "docs" / "GUIDE.md").write_text("# Guide\n\n" + passage, encoding="utf-8", newline="\n")
    capsys.readouterr()
    sdlc.cmd_uninstall(bare, check_only=True)
    mentions = json.loads(capsys.readouterr().out)["mentions"]
    lines = [line.strip() for line in passage.splitlines() if line.strip()]
    assert {m["path"] for m in mentions} == {"docs/GUIDE.md"}
    assert [m["text"] for m in mentions] == lines
    assert mentions[0]["line"] == 3


def test_uninstall_lists_a_line_once_however_its_path_is_written(
    bare: Path, plugin, capsys
) -> None:
    """807: the policy doc named `./AGENTS.md`, holding the passage, is read once."""
    _set_up(bare)
    config = bare / ".sdlc" / "config.toml"
    text = config.read_text(encoding="utf-8") + '[docs]\npolicy = "./AGENTS.md"\n'
    config.write_text(text, encoding="utf-8", newline="\n")
    capsys.readouterr()
    sdlc.cmd_uninstall(bare, check_only=True)
    mentions = json.loads(capsys.readouterr().out)["mentions"]
    assert [m["line"] for m in mentions] == [3], mentions
