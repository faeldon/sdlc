"""`sdlc.py readiness`: what /sdlc:setup works from.

It reports, item by item, whether a repo is set up for the plugin, and reads the repo's own task
files for the commands setup should propose. It must write nothing, and a repo with nothing at all
must still get an answer rather than a traceback.
"""

from __future__ import annotations

import importlib.util
import json
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_readiness", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        capture_output=True,
        text=True,
        check=True,
        encoding="utf-8",
    )
    return out.stdout.strip()


def _repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    (root / "README.md").write_text("a repo\n", encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _readiness(root: Path, capsys) -> dict:
    capsys.readouterr()
    assert sdlc.cmd_readiness(root) == 0
    return json.loads(capsys.readouterr().out)


def _items(out: dict) -> dict[str, str]:
    return {i["name"]: i["status"] for i in out["items"]}


def test_an_ignored_work_is_not_ready(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    out = _readiness(root, capsys)
    assert out["ready"] is True and _items(out)["work"] == "ok"
    assert _items(out)["docs.process"] == "missing" and _items(out)["context"] == "missing"
    (root / ".gitignore").write_text(".sdlc/work/\n", encoding="utf-8")
    out = _readiness(root, capsys)
    assert out["ready"] is False and _items(out)["work"] == "missing"


def test_outside_git_it_still_answers(tmp_path: Path, capsys) -> None:
    out = _readiness(tmp_path, capsys)
    assert _items(out)["work"] == "n/a" and out["ready"] is True


def test_it_writes_nothing(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    (root / "Makefile").write_text("check:\n\ttrue\n", encoding="utf-8")
    before = sorted(p.relative_to(root) for p in root.rglob("*") if ".git" not in p.parts)
    _readiness(root, capsys)
    after = sorted(p.relative_to(root) for p in root.rglob("*") if ".git" not in p.parts)
    assert before == after


@pytest.mark.portable
def test_candidates_come_from_the_repos_own_task_files(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    (root / "Makefile").write_text(
        ".PHONY: check\ncheck: lint\n\ttrue\nintegration:\n\ttrue\nVAR := 1\n", encoding="utf-8"
    )
    (root / "package.json").write_text(
        '{"scripts": {"test": "jest", "start": "node ."}}', encoding="utf-8"
    )
    (root / "pnpm-lock.yaml").write_text("", encoding="utf-8")
    (root / "justfile").write_text("scan target='x':\n    echo\n", encoding="utf-8")
    (root / "mise.toml").write_text('[tasks.bootstrap]\nrun = "true"\n', encoding="utf-8")
    (root / "pyproject.toml").write_text("[tool.pytest.ini_options]\n", encoding="utf-8")
    (root / "uv.lock").write_text("", encoding="utf-8")
    (root / "scripts").mkdir()
    (root / "scripts" / "ci.sh").write_text("#!/bin/sh\n", encoding="utf-8")
    got = {k: {c["command"] for c in v} for k, v in _readiness(root, capsys)["candidates"].items()}
    assert got["check"] == {"make check", "pnpm test", "uv run pytest", "./scripts/ci.sh"}
    assert got["build"] == {"make integration"}
    assert got["scan"] == {"just scan"}
    assert got["worktree_setup"] == {"mise run bootstrap"}


def test_a_process_doc_still_holding_the_template_is_a_warning(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    (root / ".sdlc").mkdir(exist_ok=True)
    shutil.copy(sdlc.DEFAULTS_DIR / "SDLC.md", root / ".sdlc" / "SDLC.md")
    assert _items(_readiness(root, capsys))["docs.process"] == "warn"


def test_the_review_falling_back_to_the_plugins_counts_as_missing(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    assert _items(_readiness(root, capsys))["docs.review"] == "missing"


def test_permissions_are_read_from_the_shared_settings(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    settings = root / ".claude" / "settings.json"
    settings.parent.mkdir()
    settings.write_text(json.dumps({"permissions": {"allow": sdlc.ALLOW_RULES[:2]}}))
    out = _readiness(root, capsys)
    assert _items(out)["permissions"] == "missing"
    assert out["permissions"]["missing"] == sdlc.ALLOW_RULES[2:]
    settings.write_text(json.dumps({"permissions": {"allow": ["Bash(ls *)", *sdlc.ALLOW_RULES]}}))
    assert _items(_readiness(root, capsys))["permissions"] == "ok"
    settings.write_text("{not json")
    assert _items(_readiness(root, capsys))["permissions"] == "warn"


def test_the_ask_rule_on_new_is_reported_and_never_changes_complete(tmp_path, capsys) -> None:
    """428 R15: setup offers one Claude Code `ask` rule on `sdlc.py new`; readiness says whether
    it is there, and its item reads `ok` either way, so a host that said no is still complete."""
    root = _repo(tmp_path)
    assert sdlc.ASK_RULES == ["Bash(uv run --quiet --script */scripts/sdlc.py new *)"]
    assert all(sdlc.PLUGIN_RULE_RE.match(r) for r in sdlc.ASK_RULES)
    settings = root / ".claude" / "settings.json"
    settings.parent.mkdir()
    settings.write_text(json.dumps({"permissions": {"allow": sdlc.ALLOW_RULES}}))
    out = _readiness(root, capsys)
    assert out["ask"] == {"file": ".claude/settings.json", "rules": sdlc.ASK_RULES,
                          "present": False}  # fmt: skip
    assert _items(out)["ask"] == "ok"
    data = {"permissions": {"allow": sdlc.ALLOW_RULES, "ask": sdlc.ASK_RULES}}
    settings.write_text(json.dumps(data))
    again = _readiness(root, capsys)
    assert again["ask"]["present"] is True and _items(again)["ask"] == "ok"
    assert again["complete"] == out["complete"]


def test_a_host_with_only_the_check_rule_is_missing_the_vet_rule(tmp_path: Path, capsys) -> None:
    """A host whose settings hold every rule as it was before `check` became `vet` is told the
    `vet` rule is missing, so setup proposes it on its next run."""
    root = _repo(tmp_path)
    vet = "Bash(uv run --quiet --script */scripts/sdlc.py vet *)"
    assert vet in sdlc.ALLOW_RULES
    old = [r.replace(" vet *)", " check *)") for r in sdlc.ALLOW_RULES]
    settings = root / ".claude" / "settings.json"
    settings.parent.mkdir()
    settings.write_text(json.dumps({"permissions": {"allow": old}}))
    out = _readiness(root, capsys)
    assert _items(out)["permissions"] == "missing"
    assert out["permissions"]["missing"] == [vet]
    assert out["complete"] is False


def test_the_allowlist_covers_only_subcommands_that_read() -> None:
    """The allow rules name exactly the commands that only read, pinned here (310: a hand list of
    writers went stale as commands were added), so a new rule is a question for the review; every
    other command, each a writer or one that asks, has none."""
    readers = {
        "status", "vet", "config", "next", "undone", "checks", "context", "readiness",
        "unreleased", "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits",
        "findings", "groups", "tune", "groom",
    }  # fmt: skip
    allowed = {r.split("sdlc.py ", 1)[1].split(" ", 1)[0] for r in sdlc.ALLOW_RULES}
    assert allowed == readers, allowed ^ readers
    others = set(sdlc.COMMANDS) - readers
    assert {"new", "ship", "close", "release", "publish", "retro-commit", "accept"} <= others
    for writer in others:
        assert not any(f"sdlc.py {writer} " in r for r in sdlc.ALLOW_RULES), writer
    # `retro` writes nothing, but it runs the host's `retro.evidence`: outside the skill, it asks.
    assert not any("sdlc.py retro" in r for r in sdlc.ALLOW_RULES)


def test_the_defaults_setup_copies_from_exist(tmp_path: Path, capsys) -> None:
    out = _readiness(_repo(tmp_path), capsys)
    assert Path(out["defaults"]["process"]).is_file() and Path(out["defaults"]["review"]).is_file()


def test_the_project_doc_is_off_until_it_exists_and_warned_when_it_wont_read(
    tmp_path: Path, capsys
) -> None:
    root = _repo(tmp_path)
    item = next(i for i in _readiness(root, capsys)["items"] if i["name"] == "docs.project")
    assert item["status"] == "ok" and item["detail"].startswith("off:")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "PROJECT.md").write_text("---\nmilestone: tracker\n---\n", encoding="utf-8")
    item = next(i for i in _readiness(root, capsys)["items"] if i["name"] == "docs.project")
    assert item == {**item, "status": "ok", "detail": ".sdlc/PROJECT.md: milestone"}
    (root / ".sdlc" / "PROJECT.md").write_text("no frontmatter\n", encoding="utf-8")
    item = next(i for i in _readiness(root, capsys)["items"] if i["name"] == "docs.project")
    assert item["status"] == "warn" and "no frontmatter" in item["detail"]


def _by_name(root: Path, capsys) -> dict[str, dict]:
    return {i["name"]: i for i in _readiness(root, capsys)["items"]}


def test_the_product_doc_is_off_until_it_exists_and_evidence_waits_for_it(
    tmp_path: Path, capsys
) -> None:
    root = _repo(tmp_path)
    items = _by_name(root, capsys)
    assert items["docs.product"]["status"] == "ok"
    assert items["docs.product"]["detail"].startswith("off:")
    assert items["retro.evidence"]["status"] == "n/a"
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text('[retro]\nevidence = ["echo 3"]\n', "utf-8")
    assert _by_name(root, capsys)["retro.evidence"]["status"] == "warn"
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "PRODUCT.md").write_text(
        "- O1. **Setup.** Setup unaided\n- ~~O2. X~~ Done: 001\n"
    )
    items = _by_name(root, capsys)
    detail = ".sdlc/PRODUCT.md: 1 open outcome(s) (O1)"
    assert items["docs.product"] == {**items["docs.product"], "status": "ok", "detail": detail}
    assert items["retro.evidence"] == {**items["retro.evidence"], "status": "ok"}
    (root / ".sdlc" / "PRODUCT.md").write_text("- G1. A goal in the wrong doc\n")
    item = _by_name(root, capsys)["docs.product"]
    assert item["status"] == "warn" and "wrong doc" in item["detail"]


def test_the_default_product_doc_is_listed(tmp_path: Path, capsys) -> None:
    assert Path(_readiness(_repo(tmp_path), capsys)["defaults"]["product"]).is_file()


def test_the_default_project_doc_exists_and_turns_nothing_on(tmp_path: Path, capsys) -> None:
    path = Path(_readiness(_repo(tmp_path), capsys)["defaults"]["project"])
    text = path.read_text(encoding="utf-8")
    fields = {f: sdlc.frontmatter_list(text, f) for f in sdlc.PROJECT_FIELDS}
    assert fields == {f: None for f in sdlc.PROJECT_FIELDS}, "every field starts commented out"


def test_no_claude_md_or_agents_md_is_missing_context(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    item = next(i for i in _readiness(root, capsys)["items"] if i["name"] == "context")
    assert item["status"] == "missing" and "no CLAUDE.md or AGENTS.md" in item["detail"]
    (root / "AGENTS.md").write_text("# agents\n", encoding="utf-8")
    items = _items(_readiness(root, capsys))
    assert items["context"] == "ok" and items["docs.policy"] == "ok"


def test_the_health_doc_is_off_without_a_scan_and_drafted_once_there_is_one(
    tmp_path: Path, capsys
) -> None:
    root = _repo(tmp_path)
    assert _items(_readiness(root, capsys))["docs.health"] == "n/a"
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text('[commands]\nscan = "make scan"\n', "utf-8")
    assert _items(_readiness(root, capsys))["docs.health"] == "missing"
    out = _readiness(root, capsys)
    assert not next(i for i in out["items"] if i["name"] == "docs.health")["required"]
    shutil.copy(out["defaults"]["health"], root / ".sdlc" / "HEALTH.md")
    assert _items(_readiness(root, capsys))["docs.health"] == "warn", "still the template"
    (root / ".sdlc" / "HEALTH.md").write_text("# Health\n\n## Findings\n\n| a | b |\n", "utf-8")
    assert _items(_readiness(root, capsys))["docs.health"] == "ok"


# Attribution: the host's answer, against its settings.


def _attribution(root: Path, capsys) -> tuple[dict, dict]:
    out = _readiness(root, capsys)
    return next(i for i in out["items"] if i["name"] == "attribution"), out["attribution"]


def _answer(root: Path, value: str) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(f"[git]\nattribution = {value}\n")


def _settings(root: Path, name: str, data: dict) -> None:
    (root / ".claude").mkdir(exist_ok=True)
    (root / ".claude" / name).write_text(json.dumps(data), encoding="utf-8")


def test_the_attribution_object_is_never_a_bare_false() -> None:
    assert sdlc.ATTRIBUTION_OFF == {"commit": "", "pr": "", "sessionUrl": False}


def test_unanswered_attribution_is_a_question_for_setup(tmp_path: Path, capsys) -> None:
    item, part = _attribution(_repo(tmp_path), capsys)
    assert item["status"] == "missing" and item["detail"].startswith("not chosen")
    assert not item["required"] and part == {"value": None, "merge": None}


def test_attribution_on_writes_nothing(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _answer(root, "true")
    item, part = _attribution(root, capsys)
    assert item["status"] == "ok" and part["merge"] is None


def test_attribution_off_asks_for_the_object_until_the_settings_hold_it(
    tmp_path: Path, capsys
) -> None:
    root = _repo(tmp_path)
    _answer(root, "false")
    item, part = _attribution(root, capsys)
    assert item["status"] == "missing" and part["merge"] == sdlc.ATTRIBUTION_OFF
    _settings(root, "settings.json", {"attribution": {"commit": "Ours"}})
    assert _attribution(root, capsys)[1]["merge"] == sdlc.ATTRIBUTION_OFF, "another value"
    _settings(root, "settings.json", {"attribution": sdlc.ATTRIBUTION_OFF})
    item, part = _attribution(root, capsys)
    assert item["status"] == "ok" and part["merge"] is None


def test_attribution_off_warns_when_local_settings_override_it(tmp_path: Path, capsys) -> None:
    root = _repo(tmp_path)
    _answer(root, "false")
    _settings(root, "settings.json", {"attribution": sdlc.ATTRIBUTION_OFF})
    _settings(root, "settings.local.json", {"attribution": {"commit": "Mine"}})
    item, _ = _attribution(root, capsys)
    assert item["status"] == "warn" and ".claude/settings.local.json" in item["detail"]


SET_UP = ROOT / "evals" / "fixtures" / "set-up" / "change"


def _set_up(tmp_path: Path, capsys) -> Path:
    """A repo set up as the setup eval's fixture is, its record written by this plugin."""
    root = _repo(tmp_path)
    shutil.copytree(ROOT / "evals" / "fixtures" / "base", root, dirs_exist_ok=True)
    shutil.copytree(SET_UP, root, dirs_exist_ok=True)
    assert sdlc.cmd_record(root, [], False) == 0
    capsys.readouterr()
    return root


def test_a_set_up_repo_is_complete(tmp_path: Path, capsys) -> None:
    """R1, R2: build and scan left unset, and tracked locally, are answers: setup stops."""
    out = _readiness(_set_up(tmp_path, capsys), capsys)
    assert out["complete"] is True and out["ready"] is True
    assert out["unset"] == ["commands.build", "commands.scan"]
    assert _items(out)["archive"] == "warn", "archive.target none still warns, as before"


def test_a_task_named_for_evals_is_a_cases_candidate(tmp_path: Path, capsys) -> None:
    """689: a task named for evals is listed under `cases`, never as a slow gate, and a set-up
    repo with one and no `[cases]` is still complete."""
    root = _set_up(tmp_path, capsys)
    (root / "Makefile").write_text("evals:\n\ttrue\n", encoding="utf-8", newline="\n")
    out = _readiness(root, capsys)
    got = {k: {c["command"] for c in v} for k, v in out["candidates"].items()}
    assert got["cases"] == {"make evals"}
    assert got["build"] == set()
    assert out["complete"] is True


def test_unset_empties_once_both_commands_are_set(tmp_path: Path, capsys) -> None:
    root = _set_up(tmp_path, capsys)
    config = root / ".sdlc" / "config.toml"
    text = config.read_text(encoding="utf-8").replace(
        "[commands]\n", '[commands]\nbuild = "true"\nscan = "true"\n'
    )
    config.write_text(text, encoding="utf-8", newline="\n")
    out = _readiness(root, capsys)
    assert out["unset"] == []
    assert not out["complete"], "a scan wants a health doc, which is now missing"


def _drop_policy(root: Path) -> None:
    (root / "AGENTS.md").unlink()


def _unfill_process(root: Path) -> None:
    doc = root / ".sdlc" / "SDLC.md"
    text = doc.read_text(encoding="utf-8") + "\n<A prompt.>\n\n<Another.>\n"
    doc.write_text(text, encoding="utf-8", newline="\n")


def _unknown_key(root: Path) -> None:
    config = root / ".sdlc" / "config.toml"
    text = config.read_text(encoding="utf-8") + '\n[nowhere]\nkey = "x"\n'
    config.write_text(text, encoding="utf-8", newline="\n")


def _no_config(root: Path) -> None:
    (root / ".sdlc" / "config.toml").unlink()


@pytest.mark.parametrize(
    "spoil, item, status",
    [
        (_drop_policy, "docs.policy", "missing"),
        (_unfill_process, "docs.process", "warn"),
        (_unknown_key, "config", "warn"),
        (_no_config, "drift", "n/a"),
    ],
)
def test_anything_left_to_draft_is_not_complete(
    spoil, item: str, status: str, tmp_path: Path, capsys
) -> None:
    """R1: a missing or warned item, an unknown key, or no config at all keeps setup going."""
    root = _set_up(tmp_path, capsys)
    spoil(root)
    out = _readiness(root, capsys)
    assert out["complete"] is False and _items(out)[item] == status


def _refused_base(root: Path) -> None:
    config = root / ".sdlc" / "config.toml"
    text = config.read_text(encoding="utf-8").replace("[git]\n", '[git]\nbase = "-trunk"\n')
    config.write_text(text, encoding="utf-8", newline="\n")


def _no_base(root: Path) -> None:
    _git(root, "branch", "-m", "main", "trunk")
    sdlc._TRUNKS.clear()  # one command's cache of the branch it detected


@pytest.mark.parametrize(
    "spoil, said", [(_refused_base, "read as an option"), (_no_base, "no main")]
)
def test_a_base_branch_setup_must_ask_for_is_missing(spoil, said, tmp_path, capsys) -> None:
    """621: a refused `[git] base`, or none to detect, is missing and required, with why, so
    setup runs and asks for it; a set-up repo's base is ok."""
    root = _set_up(tmp_path, capsys)
    assert _by_name(root, capsys)["git.base"]["status"] == "ok"
    spoil(root)
    out = _readiness(root, capsys)
    item = next(i for i in out["items"] if i["name"] == "git.base")
    assert item["status"] == "missing" and item["required"] and said in item["detail"], item
    assert out["complete"] is False and out["ready"] is False


def _base_set(root: Path, name: str) -> None:
    config = root / ".sdlc" / "config.toml"
    text = config.read_text(encoding="utf-8").replace("[git]\n", f'[git]\nbase = "{name}"\n')
    config.write_text(text, encoding="utf-8", newline="\n")


def test_a_set_base_branch_that_isn_t_here_is_not_setup_s_to_ask(tmp_path, capsys) -> None:
    """621: a `[git] base` set to a branch this clone lacks is no question for setup, which asks
    only when the base is null: ok, not required, with why, and setup stays complete."""
    root = _set_up(tmp_path, capsys)
    _base_set(root, "nowhere")
    out = _readiness(root, capsys)
    item = next(i for i in out["items"] if i["name"] == "git.base")
    assert item["status"] == "ok" and not item["required"] and "nowhere" in item["detail"], item
    assert out["complete"] is True, out


def test_a_repo_with_no_commits_and_its_base_set_is_complete(tmp_path, capsys) -> None:
    """621: before its first commit a repo's `main` can't be found; once setup has written
    `[git] base`, setup has nothing more to ask of it."""
    root = tmp_path / "fresh"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    shutil.copytree(ROOT / "evals" / "fixtures" / "base", root, dirs_exist_ok=True)
    shutil.copytree(SET_UP, root, dirs_exist_ok=True)
    assert _by_name(root, capsys)["git.base"]["status"] == "missing", "unset: setup asks"
    _base_set(root, "main")
    assert sdlc.cmd_record(root, [], False) == 0
    out = _readiness(root, capsys)
    assert _items(out)["git.base"] == "ok" and out["complete"] is True, out


def test_setup_asks_for_a_base_branch_unset_or_refused() -> None:
    """621: Step 2 asks for the base branch on `unset` and on `refused: <why>`, saying why."""
    text = (ROOT / "skills" / "setup" / "drafts.md").read_text(encoding="utf-8")
    step = text.split("## Step 2", 1)[1].split("## Step 3", 1)[0]
    (ask,) = [b for b in step.split("\n- ") if b.startswith("**The base branch**")]
    ask = " ".join(ask.split())
    assert "`unset`" in ask and "`refused: <why>`" in ask and "its why" in ask, ask


@pytest.mark.parametrize("found", ["breaking", "refresh", "report"])
def test_anything_drift_finds_is_not_complete(
    found: str, tmp_path: Path, capsys, monkeypatch
) -> None:
    """R1: each of drift's three lists alone keeps setup going, `report` included."""
    root = _set_up(tmp_path, capsys)
    real = sdlc.drift

    def drift(at: Path) -> dict:
        out = real(at)
        out[found] = [{"what": "x"}]
        return out

    monkeypatch.setattr(sdlc, "drift", drift)
    assert _readiness(root, capsys)["complete"] is False


def test_readiness_lists_the_uncommitted_paths_setup_owns(tmp_path: Path, capsys) -> None:
    """206 R12: a refresh left uncommitted is named, so setup's report can give its commit; a
    clean repo lists none, a path setup doesn't own is never listed, and `complete` is unmoved."""
    root = _repo(tmp_path)
    (root / ".sdlc").mkdir()
    (root / ".claude").mkdir()
    (root / ".sdlc" / "config.toml").write_text("[commands]\n", encoding="utf-8")
    (root / ".sdlc" / "REVIEW.md").write_text("# Review\n", encoding="utf-8")
    manifest = {"version": "1.5.0", "docs": {"review": {"path": ".sdlc/REVIEW.md"}},
                "created": [".sdlc/config.toml"]}  # fmt: skip
    (root / ".sdlc" / "setup.json").write_text(json.dumps(manifest), encoding="utf-8")
    (root / ".claude" / "settings.json").write_text("{}\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "set up")
    clean = _readiness(root, capsys)
    assert clean["uncommitted"] == []
    (root / ".sdlc" / "setup.json").write_text(json.dumps(manifest | {"version": "1.11.0"}))
    (root / ".claude" / "settings.json").write_text('{"permissions": {}}\n', encoding="utf-8")
    (root / "README.md").write_text("edited\n", encoding="utf-8")
    out = _readiness(root, capsys)
    assert out["uncommitted"] == [".claude/settings.json", ".sdlc/setup.json"]
    assert out["complete"] == clean["complete"]
    (root / ".sdlc" / "REVIEW.md").write_text("# Review\n\nmore\n", encoding="utf-8")
    assert ".sdlc/REVIEW.md" in _readiness(root, capsys)["uncommitted"]


# ---------------------------------------------------------------- 603: the landing question


def _on_github(root: Path, land: str | None = None) -> None:
    """The set-up repo tracked on GitHub, with `land` written under `[git]` when given."""
    config = root / ".sdlc" / "config.toml"
    text = config.read_text(encoding="utf-8").replace('target = "none"', 'target = "github"')
    if land is not None:
        text = text.replace("[git]\n", f'[git]\nland = "{land}"\n')
    config.write_text(text, encoding="utf-8", newline="\n")
    if not _git(root, "remote"):
        _git(root, "remote", "add", "origin", "https://github.com/o/r.git")


def test_an_unset_land_on_github_is_a_question_for_setup(tmp_path: Path, capsys, gh) -> None:
    """603 R1: no `land` under `[git]` on the GitHub tracker is a question setup still asks, so
    setup isn't complete until it is answered."""
    root = _set_up(tmp_path, capsys)
    _on_github(root)
    out = _readiness(root, capsys)
    item = _by_name(root, capsys)["land"]
    assert item["status"] == "missing" and item["detail"].startswith("not chosen"), item
    assert not item["required"] and out["complete"] is False
    _on_github(root, "local")
    assert _readiness(root, capsys)["complete"] is True, "the answer alone was missing"


@pytest.mark.parametrize("value", ["local", "pr"])
def test_a_written_land_is_answered_either_way(tmp_path: Path, capsys, gh, value) -> None:
    """603 R1: either value written is an answer, named in the item."""
    root = _set_up(tmp_path, capsys)
    _on_github(root, value)
    item = _by_name(root, capsys)["land"]
    assert item["status"] == "ok" and item["detail"].startswith(f"{value}:"), item


def test_a_local_tracker_gets_no_land_item(tmp_path: Path, capsys) -> None:
    """603 R1: off GitHub nothing is asked, and `complete` is what it was."""
    root = _set_up(tmp_path, capsys)
    out = _readiness(root, capsys)
    assert "land" not in _items(out) and out["complete"] is True
    (tmp_path / "bare").mkdir()
    assert "land" not in _items(_readiness(_repo(tmp_path / "bare"), capsys))


# ---------------------------------------------------------------- 782: the pull request defaults


@pytest.mark.parametrize("target", ["none", "github"])
@pytest.mark.parametrize("land", [None, "local", "pr"])
@pytest.mark.parametrize("direct", [None, "admin", "none"])
def test_direct_is_unchosen_only_on_github_through_pull_requests_with_no_key(
    tmp_path: Path, monkeypatch, target, land, direct
) -> None:
    """782 R2: `direct_unchosen()` is true for the one row of the table where the checkout's own
    file tracks on GitHub, lands through pull requests and names no `direct`, read from the file
    alone, no git and no network; a file that won't parse is false."""
    (tmp_path / ".sdlc").mkdir()
    config = tmp_path / ".sdlc" / "config.toml"
    git = "".join(f'{k} = "{v}"\n' for k, v in (("land", land), ("direct", direct)) if v)
    text = f'[archive]\ntarget = "{target}"\n' + (f"[git]\n{git}" if git else "")
    config.write_text(text, encoding="utf-8", newline="\n")

    def run(*args, **kwargs):
        raise AssertionError(f"direct_unchosen ran {args}")

    want = (target, land, direct) == ("github", "pr", None)
    with monkeypatch.context() as m:
        m.setattr(sdlc.subprocess, "run", run)
        assert sdlc.direct_unchosen(tmp_path) is want, (target, land, direct)
        config.write_text(text + "[git\n", encoding="utf-8", newline="\n")
        assert sdlc.direct_unchosen(tmp_path) is False, "a file that won't parse"


def _rewrite(root: Path, old: str, new: str) -> None:
    config = root / ".sdlc" / "config.toml"
    text = config.read_text(encoding="utf-8")
    assert old in text, text
    config.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")


def _with_direct(root: Path, direct: str) -> None:
    _rewrite(root, "[git]\n", f'[git]\ndirect = "{direct}"\n')


def test_readiness_asks_for_direct_on_a_repo_landing_through_pull_requests(
    tmp_path: Path, capsys, gh
) -> None:
    """782 R3: with `land = "pr"` on GitHub and no `direct`, the item is `missing` and setup isn't
    complete; written, it is `ok`, naming the floor or nobody; tracked locally or landing here,
    there is none, and the `set-up` fixture stays complete."""
    root = _set_up(tmp_path, capsys)
    assert "direct" not in _items(_readiness(root, capsys)), "tracked locally"
    _on_github(root, "local")
    assert "direct" not in _items(_readiness(root, capsys)), "landing here"
    _rewrite(root, 'land = "local"', 'land = "pr"')
    out = _readiness(root, capsys)
    item = _by_name(root, capsys)["direct"]
    assert item["status"] == "missing" and item["detail"].startswith("not chosen"), item
    assert "auto-merge" in item["detail"] and not item["required"], item
    assert out["complete"] is False
    _with_direct(root, "admin")
    item = _by_name(root, capsys)["direct"]
    assert item["status"] == "ok" and item["detail"].startswith("admin:"), item
    _rewrite(root, 'direct = "admin"', 'direct = "none"')
    item = _by_name(root, capsys)["direct"]
    assert item == {**item, "status": "ok", "detail": "none: nobody lands directly"}, item


@pytest.mark.portable
def test_each_task_file_is_read_once_under_the_name_the_folder_holds(tmp_path: Path) -> None:
    """741 (nit 2026-12-30-68): a case-insensitive disk answers `makefile` and `Justfile` for a
    `Makefile` and a `justfile`, so each task is listed once, from the file as it is named."""
    root = tmp_path / "repo"
    root.mkdir()
    (root / "Makefile").write_text("check:\n\ttrue\n", encoding="utf-8")
    (root / "justfile").write_text("scan:\n    echo\n", encoding="utf-8")
    assert sdlc._task_names(root) == [("make check", "Makefile"), ("just scan", "justfile")]
