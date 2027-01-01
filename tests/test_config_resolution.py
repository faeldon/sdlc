"""`sdlc.py config` and templates: what a host sets, and what it gets when it sets nothing.

A host's specifics reach the skills only through `config`, so its two failure modes are the ones to
pin: a setting silently ignored (a typo'd key), and a default silently standing in for a host file
that should have been there.
"""

from __future__ import annotations

import importlib.util
import json
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location(
        "sdlc_config_under_test", ROOT / "scripts" / "sdlc.py"
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()


def _config(root: Path, capsys) -> tuple[int, dict]:
    code = sdlc.cmd_config(root)
    return code, json.loads(capsys.readouterr().out)


def test_a_host_with_nothing_gets_null_commands_and_the_plugins_files(tmp_path: Path, capsys):
    code, out = _config(tmp_path, capsys)
    assert code == 0
    assert out["config_file"] is None
    assert set(out["commands"]) == set(sdlc.CONFIG_KEYS["commands"])
    commands = dict(out["commands"])
    assert commands.pop("close_cleanup_runs") is False, "the one switch, off"
    assert commands.pop("land_deploy_handover") == [], "516 R1: no handover codes"
    assert all(v is None for v in commands.values())
    assert {t["source"] for t in out["templates"].values()} == {"plugin"}
    assert out["docs"]["review"]["source"] == "plugin"
    assert Path(out["docs"]["review"]["path"]) == sdlc.GUIDE_DIR / "review.md"
    assert Path(out["docs"]["review"]["path"]).is_file()
    assert out["docs"]["review"]["guide"] is None, "the guide alone, read once"
    process = out["docs"]["process"]
    assert (process["exists"], process["layout"]) == (False, "answers")
    assert Path(process["guide"]) == sdlc.GUIDE_DIR / "process.md", "the guide with no answers"


def test_a_missing_policy_doc_is_reported_not_defaulted(tmp_path: Path, capsys):
    _, out = _config(tmp_path, capsys)
    assert out["docs"]["policy"] == {"path": "CLAUDE.md", "exists": False, "source": "host"}
    assert [d["path"] for d in out["docs"]["context"]] == [
        "CLAUDE.md",
        ".claude/CLAUDE.md",
        "AGENTS.md",
    ]
    assert not any("docs.context" in w for w in out["warnings"]), "a repo has one, not all"
    assert "docs.policy: CLAUDE.md doesn't exist" in out["warnings"]


def test_the_process_docs_default_to_sdlc(tmp_path: Path, capsys):
    _, out = _config(tmp_path, capsys)
    for key, name in (
        ("process", "SDLC"),
        ("direction", "DIRECTION"),
        ("project", "PROJECT"),
        ("product", "PRODUCT"),
    ):
        assert out["docs"][key]["path"] == f".sdlc/{name}.md", key
    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    (tmp_path / ".sdlc" / "REVIEW.md").write_text("# review\n", encoding="utf-8")
    _, out = _config(tmp_path, capsys)
    assert out["docs"]["review"] == {
        "path": ".sdlc/REVIEW.md",
        "exists": True,
        "source": "host",
        "layout": "answers",
        "guide": str(sdlc.GUIDE_DIR / "review.md"),
    }


def test_the_policy_is_agents_md_only_without_a_claude_md(tmp_path: Path, capsys):
    (tmp_path / "AGENTS.md").write_text("# agents\n", encoding="utf-8")
    cfg, _, _ = sdlc.load_config(tmp_path)
    assert cfg["docs"]["policy"] == "AGENTS.md"
    _, out = _config(tmp_path, capsys)
    assert not any("docs.policy" in w for w in out["warnings"])

    (tmp_path / "CLAUDE.md").write_text("@AGENTS.md\n", encoding="utf-8")
    cfg, _, _ = sdlc.load_config(tmp_path)
    assert cfg["docs"]["policy"] == "CLAUDE.md", "a host with a CLAUDE.md resolves as before"

    (tmp_path / "CLAUDE.md").unlink()
    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    (tmp_path / ".sdlc" / "config.toml").write_text(
        '[docs]\npolicy = "CLAUDE.md"\n', encoding="utf-8"
    )
    cfg, _, _ = sdlc.load_config(tmp_path)
    assert cfg["docs"]["policy"] == "CLAUDE.md", "named by the host, so reported missing"


def test_host_settings_and_files_win(tmp_path: Path, capsys):
    host = tmp_path / ".sdlc"
    (host / "templates").mkdir(parents=True)
    (host / "templates" / "intent.md").write_text("---\nid: NNN\n---\n", encoding="utf-8")
    (tmp_path / "docs").mkdir()
    (host / "REVIEW.md").write_text("# review\n", encoding="utf-8")
    (tmp_path / "docs" / "conventions.md").write_text("# conventions\n", encoding="utf-8")
    (host / "config.toml").write_text(
        '[commands]\ncheck = "make check"\nbuild_when = "^src/"\n'
        '[docs]\nread_before_design = ["docs/conventions.md"]\nexplore = "/db:explore"\n'
        'context = ["docs/conventions.md"]\n',
        encoding="utf-8",
    )
    code, out = _config(tmp_path, capsys)
    assert code == 0
    assert out["config_file"] == ".sdlc/config.toml"
    assert out["commands"]["check"] == "make check"
    assert out["commands"]["build_when"] == "^src/"
    assert out["commands"]["scan"] is None
    assert out["docs"]["explore"] == "/db:explore"
    assert out["docs"]["review"] == {
        "path": ".sdlc/REVIEW.md",
        "exists": True,
        "source": "host",
        "layout": "answers",
        "guide": str(sdlc.GUIDE_DIR / "review.md"),
    }
    assert out["docs"]["read_before_design"] == [
        {"path": "docs/conventions.md", "exists": True, "source": "host"}
    ]
    assert out["docs"]["context"] == [
        {"path": "docs/conventions.md", "exists": True, "source": "host"}
    ]
    assert out["templates"]["intent.md"]["source"] == "host"
    assert out["templates"]["spec.md"]["source"] == "plugin"


def test_the_direction_doc_resolves_and_isnt_missed_before_the_first_retro(tmp_path: Path, capsys):
    _, out = _config(tmp_path, capsys)
    assert out["docs"]["direction"] == {
        "path": ".sdlc/DIRECTION.md",
        "exists": False,
        "source": "host",
    }
    assert not any("docs.direction" in w for w in out["warnings"])
    assert out["templates"]["direction.md"]["source"] == "plugin"
    assert Path(out["templates"]["direction.md"]["path"]).is_file()

    host = tmp_path / ".sdlc"
    (host / "templates").mkdir(parents=True)
    (host / "templates" / "direction.md").write_text("# Where we're going\n", encoding="utf-8")
    (host / "config.toml").write_text('[docs]\ndirection = "ROADMAP.md"\n', encoding="utf-8")
    (tmp_path / "ROADMAP.md").write_text("# Roadmap\n", encoding="utf-8")
    _, out = _config(tmp_path, capsys)
    assert out["docs"]["direction"] == {"path": "ROADMAP.md", "exists": True, "source": "host"}
    assert out["templates"]["direction.md"]["source"] == "host"


def test_retro_after_releases_is_a_whole_number(tmp_path: Path, capsys):
    _, out = _config(tmp_path, capsys)
    assert out["retro"] == {
        "after_releases": 2, "evidence": [], "indicators": [], "test_times": [], "guards": [],
        "test_paths": [], "doc_paths": [],
    }  # fmt: skip
    host = tmp_path / ".sdlc"
    host.mkdir()
    (host / "config.toml").write_text("[retro]\nafter_releases = 3\n", encoding="utf-8")
    _, out = _config(tmp_path, capsys)
    assert out["retro"]["after_releases"] == 3
    assert not any("retro" in w for w in out["warnings"])
    for bad in ('"3"', "-1", "true", "2.5"):
        (host / "config.toml").write_text(f"[retro]\nafter_releases = {bad}\n", encoding="utf-8")
        _, out = _config(tmp_path, capsys)
        assert out["retro"]["after_releases"] == 2, bad
        assert "retro.after_releases must be a whole number, 0 or more" in out["warnings"], bad


def test_metrics_reads_transcripts_by_default_and_a_host_can_turn_it_off(tmp_path: Path, capsys):
    _, out = _config(tmp_path, capsys)
    assert out["metrics"] == {"transcripts": True, "idle_minutes": 30, "stop_allowance": 1}
    host = tmp_path / ".sdlc"
    host.mkdir()
    toml = host / "config.toml"
    toml.write_text("[metrics]\ntranscripts = false\nidle_minutes = 45\nstop_allowance = 0\n")
    _, out = _config(tmp_path, capsys)
    assert out["metrics"] == {"transcripts": False, "idle_minutes": 45, "stop_allowance": 0}
    assert not any("metrics" in w for w in out["warnings"])
    toml.write_text('[metrics]\ntranscripts = "no"\nidle_minutes = 0\nstop_allowance = -1\n')
    _, out = _config(tmp_path, capsys)
    assert out["metrics"]["transcripts"] is True and out["metrics"]["idle_minutes"] == 30
    assert out["metrics"]["stop_allowance"] == 1
    assert "metrics.stop_allowance must be a whole number, 0 or more" in out["warnings"]
    assert "metrics.transcripts must be true or false" in out["warnings"]
    assert "metrics.idle_minutes must be a whole number, 1 or more" in out["warnings"]


def test_the_check_limit_is_whole_seconds_within_a_range(tmp_path: Path, capsys):
    """529 R1: `[checks] timeout` is 300 by default and any whole number from 1 to 1800; any other
    value is a warning naming the key and the range, and the limit stays 300."""
    _, out = _config(tmp_path, capsys)
    assert out["checks"] == {"timeout": 300}
    host = tmp_path / ".sdlc"
    host.mkdir()
    toml = host / "config.toml"
    for good in (1, 600, 1800):
        toml.write_text(f"[checks]\ntimeout = {good}\n", encoding="utf-8")
        _, out = _config(tmp_path, capsys)
        assert out["checks"]["timeout"] == good
        assert not any("checks" in w for w in out["warnings"]), out["warnings"]
    for bad in ("0", "-5", "1801", "true", '"600"', "2.5"):
        toml.write_text(f"[checks]\ntimeout = {bad}\n", encoding="utf-8")
        _, out = _config(tmp_path, capsys)
        assert out["checks"]["timeout"] == 300, bad
        assert "checks.timeout must be a whole number, from 1 to 1800" in out["warnings"], bad


def test_land_deploy_is_a_known_key_unset_by_default(tmp_path: Path, capsys):
    """448 R1: `[commands] land_deploy`, the deploy close runs after a change lands, is null until a
    host names it, and naming it draws no unknown-key warning."""
    _, out = _config(tmp_path, capsys)
    assert out["commands"]["land_deploy"] is None
    host = tmp_path / ".sdlc"
    host.mkdir()
    (host / "config.toml").write_text('[commands]\nland_deploy = "make deploy {id}"\n')
    _, out = _config(tmp_path, capsys)
    assert out["commands"]["land_deploy"] == "make deploy {id}"
    assert not any("land_deploy" in w for w in out["warnings"])


HANDOVER_SAID = "commands.land_deploy_handover must be a list of exit codes from 2 to 125"


@pytest.mark.parametrize(
    "value", ["[0]", "[1]", "[126]", "[255]", '["77"]', "[true]", "77", "[77, 1]", '"77"']
)
def test_a_bad_handover_list_warns_and_reads_as_none(tmp_path: Path, capsys, value: str):
    """516 R1: a `land_deploy_handover` that isn't a list of whole numbers from 2 to 125 is a
    warning naming the key, and is read as `[]`: no exit is a handover."""
    host = tmp_path / ".sdlc"
    host.mkdir()
    (host / "config.toml").write_text(f"[commands]\nland_deploy_handover = {value}\n")
    _, out = _config(tmp_path, capsys)
    assert out["commands"]["land_deploy_handover"] == [], value
    assert HANDOVER_SAID in out["warnings"], out["warnings"]


def test_land_deploy_handover_is_a_list_of_exit_codes(tmp_path: Path, capsys):
    """516 R1: `[commands] land_deploy_handover` is known, `[]` by default, and keeps a list of
    exit codes from 2 to 125 with no warning."""
    assert sdlc.CONFIG_KEYS["commands"]["land_deploy_handover"] == []
    _, out = _config(tmp_path, capsys)
    assert out["commands"]["land_deploy_handover"] == []
    host = tmp_path / ".sdlc"
    host.mkdir()
    (host / "config.toml").write_text("[commands]\nland_deploy_handover = [77, 2, 125]\n")
    _, out = _config(tmp_path, capsys)
    assert out["commands"]["land_deploy_handover"] == [77, 2, 125]
    assert not any("land_deploy_handover" in w for w in out["warnings"]), out["warnings"]


def test_a_review_in_work_is_read_in_the_checkout_it_runs_in(tmp_path: Path, capsys):
    """.sdlc/work/ is committed, so a review kept there (the default until it moved to docs/) is in
    every checkout, and a worktree reads its own copy, at a path relative to it."""
    root = tmp_path / "repo"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "REVIEW.md").write_text("# review\n", encoding="utf-8")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text('[docs]\nreview = ".sdlc/work/REVIEW.md"\n')
    git = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-C", str(root)]
    subprocess.run([*git, "init", "-q", "-b", "main"], check=True)
    subprocess.run([*git, "add", "-A"], check=True)
    subprocess.run([*git, "commit", "-q", "-m", "init"], check=True)
    tree = tmp_path / "side"
    subprocess.run([*git, "worktree", "add", "-q", "-b", "side", str(tree)], check=True)

    code, out = _config(tree, capsys)
    assert code == 0
    assert out["docs"]["review"] == {
        "path": ".sdlc/work/REVIEW.md",
        "exists": True,
        "source": "host",
        "layout": "answers",
        "guide": str(sdlc.GUIDE_DIR / "review.md"),
    }
    assert out["work"] == {
        "dir": str(tree / ".sdlc" / "work"),
        "rel": ".sdlc/work",
        "ignored": False,
        "ignores": [],
        "register": str(tree / ".sdlc" / "work" / "inbox.md"),
        "notes": str(root / ".sdlc" / "reports" / "notes"),
        "edits": str(root / ".sdlc" / "reports" / "register"),
    }


def test_an_unknown_key_or_wrong_type_is_a_warning(tmp_path: Path, capsys):
    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    (tmp_path / ".sdlc" / "config.toml").write_text(
        '[commands]\nbuld = "make build"\nscan = 3\n[extras]\nx = 1\n'
        '[docs]\nread_before_design = "docs/one.md"\n',
        encoding="utf-8",
    )
    code, out = _config(tmp_path, capsys)
    assert code == 0
    assert "unknown key commands.buld" in out["warnings"]
    assert "commands.scan must be a string" in out["warnings"]
    assert "unknown section [extras]" in out["warnings"]
    assert "docs.read_before_design must be a list of paths" in out["warnings"]
    assert out["commands"]["build"] is None and out["commands"]["scan"] is None


def test_round_check_is_a_commands_key(tmp_path: Path, capsys):
    """321 R1: `[commands] round_check` is null unset, the string set, and never a warning."""
    assert sdlc.CONFIG_KEYS["commands"]["round_check"] is None
    _, out = _config(tmp_path, capsys)
    assert out["commands"]["round_check"] is None
    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    (tmp_path / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "make check"\nround_check = "make quick"\n', encoding="utf-8"
    )
    code, out = _config(tmp_path, capsys)
    assert code == 0 and out["commands"]["round_check"] == "make quick"
    assert not [w for w in out["warnings"] if "round_check" in w], out["warnings"]


def test_round_remote_is_a_commands_key(tmp_path: Path, capsys):
    """567 R1: `[commands] round_remote` is null by default and unset, the string set, and never
    a warning."""
    assert "round_remote" in sdlc.CONFIG_KEYS["commands"]
    assert sdlc.CONFIG_KEYS["commands"]["round_remote"] is None
    _, out = _config(tmp_path, capsys)
    assert out["commands"]["round_remote"] is None
    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    (tmp_path / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "make check"\nround_check = "make quick"\n'
        'round_remote = "make quick-remote"\n',
        encoding="utf-8",
    )
    code, out = _config(tmp_path, capsys)
    assert code == 0 and out["commands"]["round_remote"] == "make quick-remote"
    assert not [w for w in out["warnings"] if "round_remote" in w], out["warnings"]


def test_bisect_check_is_a_commands_key(tmp_path: Path, capsys):
    """564 R1: `[commands] bisect_check` is null by default and unset, the string set, and never
    a warning."""
    assert "bisect_check" in sdlc.CONFIG_KEYS["commands"]
    assert sdlc.CONFIG_KEYS["commands"]["bisect_check"] is None
    _, out = _config(tmp_path, capsys)
    assert out["commands"]["bisect_check"] is None
    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    (tmp_path / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "make check"\nbisect_check = "make failed"\n', encoding="utf-8"
    )
    code, out = _config(tmp_path, capsys)
    assert code == 0 and out["commands"]["bisect_check"] == "make failed"
    assert not [w for w in out["warnings"] if "bisect_check" in w], out["warnings"]


def _a_commands_key(tmp_path: Path, capsys, key: str) -> None:
    """`[commands] <key>` is null by default and unset, the string set, and never a warning."""
    assert key in sdlc.CONFIG_KEYS["commands"]
    assert sdlc.CONFIG_KEYS["commands"][key] is None
    _, out = _config(tmp_path, capsys)
    assert out["commands"][key] is None
    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    (tmp_path / ".sdlc" / "config.toml").write_text(
        f'[commands]\ncheck = "make check"\n{key} = "make remote"\n', encoding="utf-8"
    )
    code, out = _config(tmp_path, capsys)
    assert code == 0 and out["commands"][key] == "make remote"
    assert not [w for w in out["warnings"] if key in w], out["warnings"]


def test_land_remote_is_a_commands_key(tmp_path: Path, capsys):
    """572 R1: `[commands] land_remote`, a landing's `check` run elsewhere, is the core's."""
    _a_commands_key(tmp_path, capsys, "land_remote")


def test_bisect_remote_is_a_commands_key(tmp_path: Path, capsys):
    """572 R1: `[commands] bisect_remote`, `bisect_check` run elsewhere, is the core's."""
    _a_commands_key(tmp_path, capsys, "bisect_remote")


def test_land_rest_is_a_commands_key(tmp_path: Path, capsys):
    """484 R7: `[commands] land_rest` is null unset, the string set, and never a warning; the
    factory reads it from the base branch alone (`_base_command()`), never the checkout's."""
    assert sdlc.CONFIG_KEYS["commands"]["land_rest"] is None
    _, out = _config(tmp_path, capsys)
    assert out["commands"]["land_rest"] is None
    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    (tmp_path / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "make check"\nland_rest = "make rest"\n', encoding="utf-8"
    )
    code, out = _config(tmp_path, capsys)
    assert code == 0 and out["commands"]["land_rest"] == "make rest"
    assert not [w for w in out["warnings"] if "land_rest" in w], out["warnings"]
    from factory_helpers import factory

    subprocess.run(["git", "init", "-q", "-b", "main", str(tmp_path)], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "add", "-A"], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "commit", "-q", "-m", "base"], check=True)
    (tmp_path / ".sdlc" / "config.toml").write_text(
        '[commands]\ncheck = "make check"\nland_rest = "mine"\n', encoding="utf-8"
    )
    assert factory._base_command(tmp_path, "main", "land_rest") == "make rest", "the base's"


def test_docs_reviewed_is_a_list_of_paths(tmp_path: Path, capsys):
    """288: `docs.reviewed` holds a list of paths, as REFERENCE.md documents it: no warning, and
    `config` and `load_config()` give the list back rather than the empty default."""
    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    (tmp_path / ".sdlc" / "config.toml").write_text(
        '[docs]\nreviewed = ["docs/", "README.md"]\n', encoding="utf-8"
    )
    code, out = _config(tmp_path, capsys)
    assert code == 0
    assert not [w for w in out["warnings"] if "reviewed" in w], out["warnings"]
    assert out["docs"]["reviewed"] == ["docs/", "README.md"]
    cfg, warnings, _ = sdlc.load_config(tmp_path)
    assert cfg["docs"]["reviewed"] == ["docs/", "README.md"]
    assert not [w for w in warnings if "reviewed" in w]


def test_the_release_section_resolves_with_its_defaults(tmp_path: Path, capsys):
    code, out = _config(tmp_path, capsys)
    assert code == 0
    assert out["release"] == {
        "version_files": [],
        "tag": "v{version}",
        "changelog": None,
        "after_bump": None,
        "prepare": None,
        "remote": "origin",
        "publish": None,
        "deprecations": ".sdlc/deprecations.toml",
        "due_after_changes": 5,
        "due_after_days": 14,
        "unit": [],
        # No [[release.unit]]: the one implicit unit, read from the keys above (437).
        "units": [
            {"name": None, "paths": None, "version_files": [], "tag": "v{version}",
             "changelog": None, "after_bump": None, "prepare": None, "publish": None}
        ],
    }  # fmt: skip
    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    (tmp_path / ".sdlc" / "config.toml").write_text(
        '[release]\nversion_files = ["pkg.json"]\npublish = "make upload V={version}"\n',
        encoding="utf-8",
    )
    out = _config(tmp_path, capsys)[1]
    assert out["release"]["version_files"] == ["pkg.json"]
    assert out["release"]["publish"] == "make upload V={version}"
    (tmp_path / ".sdlc" / "config.toml").write_text(
        '[release]\nversion_files = "pkg.json"\n', encoding="utf-8"
    )
    out = _config(tmp_path, capsys)[1]
    assert "release.version_files must be a list of paths" in out["warnings"]
    assert out["release"]["version_files"] == []


def test_a_config_that_wont_parse_exits_1(tmp_path: Path, capsys):
    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    (tmp_path / ".sdlc" / "config.toml").write_text("[commands\n", encoding="utf-8")
    code, out = _config(tmp_path, capsys)
    assert code == 1
    assert any("won't parse" in w for w in out["warnings"])


def test_new_scaffolds_from_the_host_template(tmp_path: Path, capsys, monkeypatch):
    (tmp_path / ".sdlc" / "templates").mkdir(parents=True)
    (tmp_path / ".sdlc" / "templates" / "intent.md").write_text(
        "---\nid: NNN\nslug: SLUG\ntier: 1\nstage: plan\ncreated: YYYY-MM-DD\n"
        "updated: YYYY-MM-DD\n---\n\n# NNN — TITLE\n\nHOST PROMPT\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(sdlc, "_used", lambda root, listed=None: [])
    assert sdlc.cmd_new(tmp_path, "thing", 1, None) == 0
    written = (tmp_path / ".sdlc" / "work" / "001-thing" / "intent.md").read_text(encoding="utf-8")
    assert "HOST PROMPT" in written and "# 001 — thing" in written
    assert "(host template)" in capsys.readouterr().out


def test_new_falls_back_to_the_plugin_template(tmp_path: Path, capsys, monkeypatch):
    monkeypatch.setattr(sdlc, "_used", lambda root, listed=None: [])
    assert sdlc.cmd_new(tmp_path, "thing", 2, None) == 0
    for name in ("intent.md", "spec.md", "plan.md"):
        assert (tmp_path / ".sdlc" / "work" / "001-thing" / name).is_file()
    assert "(plugin template)" in capsys.readouterr().out


def test_the_plugin_intent_keeps_the_sections_hosts_mirror():
    """A host may copy the intent's section list into tools of its own, so the default template
    keeps the six sections plus Approach, in order: Adds or removes (430) after Outcome."""
    text = (sdlc.TEMPLATE_DIR / "intent.md").read_text(encoding="utf-8")
    headings = [ln[3:] for ln in text.splitlines() if ln.startswith("## ")]
    assert headings == [
        "Problem",
        "Outcome",
        "Adds or removes",
        "Affected",
        "Constraints",
        "Open questions",
        "Approach",
    ]


# ── 018: the base branch ─────────────────────────────────────────────────────────────────────

# The rest of `[git]`, at its defaults with no tracker: nothing pushes but publish.
GIT_REST = {"push": [], "nudge_after_changes": 1}


def _git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()


def _repo_on(root: Path, branch: str) -> Path:
    root.mkdir(parents=True, exist_ok=True)
    _git(root, "init", "-q", "-b", branch)
    _git(root, "commit", "-q", "--allow-empty", "-m", "init")
    return root


def _with_origin(tmp_path: Path, branch: str) -> Path:
    """A clone of a repo whose only branch is `branch`, so `origin/HEAD` names it."""
    _repo_on(tmp_path / "upstream", branch)
    _git(tmp_path, "clone", "-q", str(tmp_path / "upstream"), str(tmp_path / "repo"))
    return tmp_path / "repo"


def test_the_base_is_main_when_there_is_one(tmp_path: Path, capsys):
    _, out = _config(_repo_on(tmp_path, "main"), capsys)
    assert out["git"] == {
        "base": "main",
        "base_source": "detected",
        "attribution": None,
        **GIT_REST,
    }


def test_with_no_main_the_base_is_the_branch_origin_head_names(tmp_path: Path, capsys):
    _, out = _config(_with_origin(tmp_path, "master"), capsys)
    assert out["git"] == {
        "base": "master",
        "base_source": "detected",
        "attribution": None,
        **GIT_REST,
    }


def test_with_no_main_and_no_origin_the_base_is_unset(tmp_path: Path, capsys):
    root = _repo_on(tmp_path, "master")
    _, out = _config(root, capsys)
    assert out["git"] == {"base": None, "base_source": "unset", "attribution": None, **GIT_REST}
    assert "no base branch" in sdlc.trunk_refusal(root, None)
    assert any(w.startswith("git.base: no base branch") for w in out["warnings"])


def test_status_reports_a_missing_base_and_vet_doesnt(tmp_path: Path, capsys, monkeypatch):
    """Status says so, since every change would refuse to start; `vet --strict` counts no
    problem for a repo that simply has no commit on `main` yet."""
    import sys

    root = _repo_on(tmp_path, "master")
    monkeypatch.chdir(root)
    monkeypatch.setattr(sys, "argv", ["sdlc.py", "status"])
    capsys.readouterr()
    sdlc.main()
    assert "git.base: no base branch" in capsys.readouterr().out
    monkeypatch.setattr(sys, "argv", ["sdlc.py", "vet", "--strict"])
    assert sdlc.main() == 0
    assert "no base branch" not in capsys.readouterr().out


def test_the_configured_base_wins_over_one_detected(tmp_path: Path, capsys):
    root = _repo_on(tmp_path, "main")
    _git(root, "branch", "trunk")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text('[git]\nbase = "trunk"\n', encoding="utf-8")
    _, out = _config(root, capsys)
    assert out["git"] == {"base": "trunk", "base_source": "config", "attribution": None, **GIT_REST}
    assert sdlc.trunk_refusal(root, "trunk") is None
    assert "'gone' doesn't exist here" in sdlc.trunk_refusal(root, "gone")


@pytest.mark.parametrize(
    ("base", "why"),
    [
        ("--output=OUT", "begins with '-'"),
        ("bad..name", "isn't a branch name git accepts"),
        ("@{-1}", "isn't a branch name git accepts"),
    ],
)
def test_a_base_git_would_misread_is_refused(tmp_path: Path, capsys, monkeypatch, base, why):
    """618: a `git.base` git would read as an option, or that isn't a branch name, is never
    resolved, never replaced by the one detected, and never reaches git: `status`, which passes
    the base to `git log` positionally, writes no `--output` file, and says why."""
    import sys

    root = _repo_on(tmp_path / "repo", "main")
    # A branch checked out before, so `@{-1}` is one git can expand.
    _git(root, "checkout", "-q", "-b", "before")
    _git(root, "checkout", "-q", "main")
    written = tmp_path / "written"
    base = base.replace("OUT", written.as_posix())
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "config.toml").write_text(
        f"[git]\nbase = {json.dumps(base)}\n", encoding="utf-8"
    )
    _, out = _config(root, capsys)
    assert out["git"]["base"] is None
    refusal = sdlc.trunk_refusal(root, None, out["git"]["base_source"])
    assert refusal.startswith(f"git.base {base!r}") and why in refusal, refusal
    assert refusal in out["warnings"], out["warnings"]
    monkeypatch.chdir(root)
    monkeypatch.setattr(sys, "argv", ["sdlc.py", "status"])
    sdlc.main()
    assert refusal in capsys.readouterr().out
    assert not written.exists()


def test_a_base_name_is_checked_once(tmp_path: Path, monkeypatch):
    """618: `check-ref-format` runs once per name however often the config is read."""
    root = _repo_on(tmp_path, "main")
    _git(root, "branch", "trunk")
    calls = []
    real = sdlc._git

    def counted(where, *args):
        calls.append(args)
        return real(where, *args)

    monkeypatch.setattr(sdlc, "_git", counted)
    monkeypatch.setattr(sdlc, "_BASE_NAMES", {})
    for _ in range(3):
        assert sdlc._resolve_trunk(root, "trunk") == ("trunk", "config")
    assert [a for a in calls if a[0] == "check-ref-format"] == [
        ("check-ref-format", "--branch", "trunk")
    ]


def _counted(monkeypatch) -> list[tuple[str, ...]]:
    """Every git call `sdlc._git()` makes from now on, as its args, each still run."""
    calls: list[tuple[str, ...]] = []
    real = sdlc._git

    def counted(where, *args):
        calls.append(args)
        return real(where, *args)

    monkeypatch.setattr(sdlc, "_git", counted)
    return calls


def _detections(calls: list[tuple[str, ...]]) -> list[tuple[str, ...]]:
    return [a for a in calls if a[:3] == ("rev-parse", "--verify", "-q")]


def _worktrees(tmp_path: Path) -> tuple[Path, Path, Path]:
    """A repo on `main` and two worktrees of it, each on a change's branch."""
    home = _repo_on(tmp_path / "repo", "main")
    trees = []
    for name in ("001-reopen-drafts", "002-draft-titles"):
        tree = tmp_path / "trees" / name
        _git(home, "worktree", "add", "-q", "-b", name, str(tree))
        trees.append(tree)
    return home, trees[0], trees[1]


def test_worktrees_of_one_repo_ask_for_the_base_once(tmp_path: Path, monkeypatch):
    """833: once one `worktree list` has been read, every checkout of the repo shares one detected
    base branch, and its common dir is known with no git call of its own."""
    home, one, two = _worktrees(tmp_path)
    sdlc._checkouts(one)
    calls = _counted(monkeypatch)
    for tree in (home, one, two):
        assert sdlc._resolve_trunk(tree, None) == ("main", "detected")
        assert sdlc.main_root(tree) == home.resolve()
    assert _detections(calls) == [("rev-parse", "--verify", "-q", "refs/heads/main")], calls
    assert not [a for a in calls if "--git-common-dir" in a], calls


def test_a_worktree_naming_its_own_base_keeps_it(tmp_path: Path):
    """833: the shared answer is only the detected one: a worktree whose own config names a base,
    or its own `docs.product`, keeps it."""
    home, one, two = _worktrees(tmp_path)
    _git(home, "branch", "trunk")
    (one / ".sdlc").mkdir()
    (one / ".sdlc" / "config.toml").write_text(
        '[git]\nbase = "trunk"\n\n[docs]\nproduct = "OTHER.md"\n', encoding="utf-8"
    )
    sdlc._checkouts(home)
    assert sdlc.load_config(home)[0]["git"]["base"] == "main"
    cfg = sdlc.load_config(one)[0]
    assert (cfg["git"]["base"], cfg["git"]["base_source"]) == ("trunk", "config")
    assert cfg["docs"]["product"] == "OTHER.md"
    assert sdlc.load_config(two)[0]["git"]["base"] == "main"


def test_a_base_made_during_the_command_is_found(tmp_path: Path):
    """833: `unset` is never kept for the repo, so a base branch made after one checkout found
    none is found from the next."""
    home = _repo_on(tmp_path / "repo", "master")
    tree = tmp_path / "tree"
    _git(home, "worktree", "add", "-q", "-b", "001-reopen-drafts", str(tree))
    sdlc._checkouts(home)
    assert sdlc._resolve_trunk(tree, None) == (None, "unset")
    _git(home, "branch", "main")
    assert sdlc._resolve_trunk(home, None) == ("main", "detected")


def test_two_submodules_in_one_folder_never_share_a_base(tmp_path: Path):
    """833: a submodule's common dir sits in its superproject's `.git/modules/`, beside its
    siblings', so each keeps its own answer."""
    _repo_on(tmp_path / "up-main", "main")
    _with_origin(tmp_path / "t", "trunk")
    ups = {"one": tmp_path / "up-main", "two": tmp_path / "t" / "upstream"}
    sup = _repo_on(tmp_path / "super", "main")
    for name, up in ups.items():
        _git(sup, "-c", "protocol.file.allow=always", "submodule", "add", "-q", str(up), name)
    subs = [sup / name for name in ups]
    for sub in subs:
        assert sdlc.git_common_dir(sub).name != ".git"
    assert sdlc._resolve_trunk(subs[0], None) == ("main", "detected")
    assert sdlc._resolve_trunk(subs[1], None) == ("trunk", "detected")


def test_two_bare_repos_in_one_folder_never_share_a_base(tmp_path: Path):
    """833: a bare repo is its own common dir, so two in one folder keep their own answers."""
    up = _repo_on(tmp_path / "up", "main")
    _git(up, "branch", "-m", "main", "master")
    bare_main = tmp_path / "bare" / "a.git"
    bare_master = tmp_path / "bare" / "b.git"
    _git(tmp_path, "clone", "-q", "--bare", str(_repo_on(tmp_path / "up2", "main")), str(bare_main))
    _git(tmp_path, "clone", "-q", "--bare", str(up), str(bare_master))
    for bare in (bare_main, bare_master):
        assert sdlc.git_common_dir(bare) == bare.resolve()
    assert sdlc._resolve_trunk(bare_main, None) == ("main", "detected")
    assert sdlc._resolve_trunk(bare_master, None) == (None, "unset")


def test_a_base_that_isnt_a_string_is_a_warning(tmp_path: Path, capsys):
    root = _repo_on(tmp_path, "main")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text("[git]\nbase = 1\n", encoding="utf-8")
    _, out = _config(root, capsys)
    assert "git.base must be a string" in out["warnings"]
    assert out["git"]["base"] == "main"


def test_a_process_doc_is_answers_read_after_the_guide(tmp_path: Path, capsys):
    """A host's process doc holds its answers to the plugin's guide, record or none: it always
    comes with the guide's path, read before it."""
    host = tmp_path / ".sdlc"
    host.mkdir()
    (host / "SDLC.md").write_text("# Process\n", encoding="utf-8")
    _, out = _config(tmp_path, capsys)
    assert out["docs"]["process"]["layout"] == "answers"
    assert Path(out["docs"]["process"]["guide"]) == sdlc.GUIDE_DIR / "process.md"


@pytest.mark.parametrize("line, want", [("", None), ("attribution = true", True),
                                        ("attribution = false", False)])  # fmt: skip
def test_git_attribution_is_unset_until_the_host_answers(tmp_path: Path, capsys, line, want):
    (tmp_path / ".sdlc").mkdir()
    (tmp_path / ".sdlc" / "config.toml").write_text(f"[git]\n{line}\n", encoding="utf-8")
    _, out = _config(tmp_path, capsys)
    assert out["git"]["attribution"] is want


def test_git_attribution_must_be_true_or_false(tmp_path: Path, capsys):
    (tmp_path / ".sdlc").mkdir()
    (tmp_path / ".sdlc" / "config.toml").write_text('[git]\nattribution = "no"\n')
    _, out = _config(tmp_path, capsys)
    assert out["git"]["attribution"] is None
    assert "git.attribution must be true or false" in out["warnings"]


# ── 046: which steps push ────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize("config, want", [
    ("", []),
    ('[archive]\ntarget = "github"\n', ["close", "release"]),
    ('[archive]\ntarget = "github"\n[git]\npush = []\n', []),
    ('[git]\npush = ["close"]\n', ["close"]),
])  # fmt: skip
def test_git_push_defaults_to_both_steps_only_with_github(tmp_path: Path, config, want):
    (tmp_path / ".sdlc").mkdir()
    (tmp_path / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    cfg = sdlc.load_config(tmp_path)[0]
    assert cfg["git"]["push"] == want


def test_git_push_names_only_close_and_release(tmp_path: Path):
    (tmp_path / ".sdlc").mkdir()
    (tmp_path / ".sdlc" / "config.toml").write_text('[git]\npush = ["ship"]\n')
    cfg, warnings, _ = sdlc.load_config(tmp_path)
    assert cfg["git"]["push"] == [] and "git.push must be a list of close and release" in warnings


@pytest.mark.parametrize("value, kept", [
    (None, None), ('"admin"', "admin"), ('"maintain"', "maintain"), ('"write"', "write"),
    ('"none"', "none"), ('"triage"', None), ('"read"', None), ('"owner"', None), ("true", None),
    ("3", None),
])  # fmt: skip
def test_git_direct_takes_three_roles_and_warns_on_any_other(tmp_path: Path, capsys, value, kept):
    """682 R1: `[git] direct` is unset by default and takes `admin`, `maintain` or `write`, or
    (782 R1) `none`, nobody, with no warning; any other value is a warning naming them, and the
    key reads as unset. `config` shows it only once set."""
    (tmp_path / ".sdlc").mkdir()
    text = "" if value is None else f"[git]\ndirect = {value}\n"
    (tmp_path / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    cfg, warnings, _ = sdlc.load_config(tmp_path)
    assert cfg["git"]["direct"] == kept
    warned = [w for w in warnings if "git.direct" in w]
    if kept is not None or value is None:
        assert not warned, warned
    else:
        named = ("admin", "maintain", "write", "none")
        assert len(warned) == 1 and all(r in warned[0] for r in named), warned
    _, out = _config(tmp_path, capsys)
    assert out["git"].get("direct") == kept and ("direct" in out["git"]) is (kept is not None)


# ── 313: a host's own skills' cases ──────────────────────────────────────────────────────────


def test_a_hosts_cases_table_is_read_with_no_warning(tmp_path: Path, capsys):
    """313 R1: `[cases] scope` and `run` are known keys, shown by `config`; a value that isn't a
    string warns as any string key does."""
    (tmp_path / ".sdlc").mkdir()
    (tmp_path / ".sdlc" / "config.toml").write_text(
        '[cases]\nscope = "./cases scope {base}"\nrun = "./cases run {base} {out}"\n',
        encoding="utf-8",
    )
    _, out = _config(tmp_path, capsys)
    assert not [w for w in out["warnings"] if "cases" in w], out["warnings"]
    assert out["cases"] == {"scope": "./cases scope {base}", "run": "./cases run {base} {out}"}
    assert sdlc.CONFIG_KEYS["cases"] == {"scope": None, "run": None}
    (tmp_path / ".sdlc" / "config.toml").write_text(
        '[cases]\nscope = 1\nrun = "./cases run"\n', encoding="utf-8"
    )
    assert "cases.scope must be a string" in sdlc.load_config(tmp_path)[1]


@pytest.mark.parametrize("table", ['scope = "./s"\n', 'run = "./r {out}"\n'])
def test_a_half_set_cases_table_warns_and_is_unset(tmp_path: Path, table):
    """313 R2: `scope` without `run`, or the other way, warns, and neither is read."""
    (tmp_path / ".sdlc").mkdir()
    (tmp_path / ".sdlc" / "config.toml").write_text(f"[cases]\n{table}", encoding="utf-8")
    warnings = sdlc.load_config(tmp_path)[1]
    assert "cases.scope and cases.run go together: neither is read" in warnings
