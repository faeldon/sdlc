"""Where a change's number comes from, where a closed change goes, and what close writes on its
`Close` commit.

With `archive.target = "github"` (`ids_mode()`), a change is numbered by the issue /sdlc:intent
opens for it, and /sdlc:close fills that issue with its artifacts, labels it `landed` for the
push to close, and reads it back before it removes the folder from main. Otherwise the committed
counter in `.sdlc/last-id` numbers it, and close mirrors to the host's command or not at all: the
change's own commit on main is the copy either way.

Beside the archive, close's other steps (`scripts/closing.py`): the handoff to the change's own
script, drop, `sync`, intake and triage, and the trailers `measure` writes (`Sdlc-Base`, the lead
time and its ready-wait split, `Sdlc-Runtime`, `Sdlc-Spec`), read through `run_records.py`
where a factory run left its rows.

GitHub is a fake `gh` on PATH that keeps its issues in a JSON file, so these run offline and can
make any step fail. Read against the code it loads by 339.
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from datetime import UTC, date, datetime
from pathlib import Path

import intents
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_archive", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()


def _git(root: Path, *args: str, input: str | None = None) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), "-c", "user.name=t", "-c", "user.email=t@t", *args],
        capture_output=True,
        text=True,
        check=True,
        input=input,
    )
    return out.stdout.strip()


def _repo(tmp_path: Path, github: bool = True, trunk: str = "main") -> Path:
    root = tmp_path / "repo"
    root.mkdir()
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    # `origin` is a real GitHub URL, so close's push, on by default with GitHub, is turned off:
    # these tests never reach the network. tests/test_push.py pushes to a bare repo instead.
    git = (f'base = "{trunk}"\n' if trunk != "main" else "") + ("push = []\n" if github else "")
    named = f"[git]\n{git}" if git else ""
    if github or named:
        _config(root, ('[archive]\ntarget = "github"\n' if github else "") + named)
    _git(root, "init", "-q", "-b", trunk)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    if github:
        _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    return root


def _config(root: Path, text: str) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")


def _state_dir(root: Path) -> Path:
    return root / ".sdlc"


def _open(root: Path, slug: str = "thing") -> Path:
    """A change opened in its own worktree; its folder there."""
    assert sdlc.cmd_new(root, slug, 1, f"The {slug}", worktree=True) == 0
    folder = next((root / ".claude" / "worktrees").glob(f"*-{slug}/.sdlc/work/*-{slug}"))
    intents.write(folder / "intent.md")
    return folder


def _ship_all(root: Path, ident: str) -> int:
    """`sdlc.cmd_ship()` with every untracked file outside the change's folder named by `--add`
    (246), and a factory run's open defaults confirmed as ship's yes confirms them (254): these
    tests are about close, and each such file is the change's own."""
    folder = sdlc._one_change(root, ident)
    tree = Path(sdlc._git(folder, "rev-parse", "--show-toplevel"))
    confirmed = [d["id"] for d in sdlc.run_records.open_ledger(folder)["assumed"]]
    return sdlc.cmd_ship(root, ident, add=sdlc._own_untracked(tree, folder)[1], confirmed=confirmed)


def _shipped(
    root: Path, slug: str = "thing", extra: dict[str, str] | None = None, origin: str = ""
) -> str:
    """A change opened, written, shipped and committed in its worktree, as close finds it; its
    name. Its folder on main, once landed, is `root / ".sdlc" / "work" / name`. `origin` is its
    intent's `origin:` line."""
    folder = _open(root, slug)
    intent = folder / "intent.md"
    intent.write_text(intent.read_text().replace("impact:\n", "impact: none\n", 1))
    if origin:
        _with_origin(root, slug, origin)
    for name, text in (extra or {}).items():
        (folder / name).write_text(text, encoding="utf-8")
    assert _ship_all(root, folder.name.split("-")[0]) == 0
    tree = sdlc.checkout_of(folder)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", f"ship {folder.name}")
    return folder.name


def _close(root: Path, capsys, ident: str, check: bool = False) -> tuple[int, dict]:
    capsys.readouterr()
    code = sdlc.closing.cmd_close(root, ident, check)
    return code, json.loads(capsys.readouterr().out)


def _on_main(root: Path, name: str) -> bool:
    """Whether main still holds the change's folder: close removes it only after the mirror."""
    return (root / ".sdlc" / "work" / name).is_dir()


# ---------------------------------------------------------------- numbered by GitHub


def test_new_numbers_the_change_after_the_issue_it_opens(tmp_path, gh, monkeypatch) -> None:
    """Issues and pull requests share GitHub's sequence, so the number is wherever it has got to."""
    monkeypatch.setenv("FAKE_GH_START", "141")
    root = _repo(tmp_path)
    folder = _open(root)
    assert folder.name == "142-thing"
    tree = sdlc.checkout_of(folder)
    [issue] = gh()["issues"]
    assert issue["number"] == 142 and issue["state"] == "OPEN"
    assert issue["title"] == "The thing"
    assert {lb["name"] for lb in issue["labels"]} == {"sdlc", "tier: 1", "stage: plan"}
    assert issue["assignees"] == ["@me"], "assigned to whoever opened it"
    assert "<!-- sdlc:thing -->" in issue["body"]
    assert not (_state_dir(tree) / "last-id").exists(), "no counter when GitHub numbers"


def test_next_says_what_github_will_probably_assign(tmp_path, gh, monkeypatch, capsys) -> None:
    monkeypatch.setenv("FAKE_GH_START", "57")
    root = _repo(tmp_path)
    monkeypatch.chdir(root)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "next"])
    capsys.readouterr()
    assert sdlc.main() == 0
    assert capsys.readouterr().out.strip() == "058"


def test_a_failed_issue_means_no_change(tmp_path, gh, monkeypatch, capsys) -> None:
    """Never a local number instead: two schemes in one repo hand out one number twice."""
    root = _repo(tmp_path)
    monkeypatch.setenv("FAKE_GH_FAIL", "create")
    assert sdlc.cmd_new(root, "thing", 1, None) == 1
    assert "issue create failed" in capsys.readouterr().err
    assert not (root / ".sdlc" / "work").exists() or not any((root / ".sdlc" / "work").iterdir())
    assert not (_state_dir(root) / "last-id").exists()


def test_a_worktree_that_fails_closes_its_issue_as_not_planned(tmp_path, gh, capsys) -> None:
    """And says so: `opened` as the last word reads as if the issue were still open."""
    root = _repo(tmp_path)
    (root / ".claude" / "worktrees" / "001-taken").mkdir(parents=True)
    assert sdlc.cmd_new(root, "taken", 1, None, worktree=True) == 1
    [issue] = gh()["issues"]
    assert issue["state"] == "CLOSED" and issue["reason"] == "not planned"
    assert {lb["name"] for lb in issue["labels"]} == {"sdlc", "tier: 1"}, "no stage: plan left"
    assert not (root / ".sdlc" / "work").exists()
    assert f"closed   {issue['url']}  (not planned)" in capsys.readouterr().out


def test_an_issue_new_couldnt_close_is_reported_open(tmp_path, gh, monkeypatch, capsys) -> None:
    root = _repo(tmp_path)
    (root / ".claude" / "worktrees" / "001-taken").mkdir(parents=True)
    monkeypatch.setenv("FAKE_GH_FAIL", "close")
    assert sdlc.cmd_new(root, "taken", 1, None, worktree=True) == 1
    [issue] = gh()["issues"]
    assert issue["state"] == "OPEN"
    out = capsys.readouterr()
    assert f"{issue['url']} is still open: close it by hand (boom)" in out.err
    assert "closed " not in out.out


@pytest.mark.parametrize(
    "config, base, why",
    [
        ("", None, "no base branch"),
        ('[git]\nbase = "trunk"\n', None, "'trunk' doesn't exist here (git.base, config)"),
        ("", "trunk", "'trunk' doesn't exist here (git.base, --base)"),
    ],
)
def test_no_base_branch_means_no_issue(tmp_path, gh, capsys, config, base, why) -> None:
    """Refused before the number is claimed, so nothing is half made: no issue, no counter."""
    root = tmp_path / "repo"
    root.mkdir()
    _config(root, '[archive]\ntarget = "github"\n' + config)
    _git(root, "init", "-q", "-b", "master")
    _git(root, "commit", "-q", "--allow-empty", "-m", "init")
    _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    assert sdlc.cmd_new(root, "thing", 1, None, worktree=True, base=base) == 1
    assert why in capsys.readouterr().err
    assert gh()["issues"] == []
    assert not (_state_dir(root) / "last-id").exists()
    assert not (root / ".claude" / "worktrees").exists()


def test_an_issue_number_a_local_folder_holds_is_refused(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _config(root, '[archive]\ntarget = "github"\n')
    (root / ".sdlc" / "work" / "001-old").mkdir(parents=True)
    assert sdlc.cmd_new(root, "fresh", 1, None) == 1
    err = capsys.readouterr().err
    assert "already holds, so closed it" in err
    # 410 R8: the advice names the setting numbering follows today, never the retired key.
    assert "`[archive] target`" in err and "ids =" not in err, err
    assert gh()["issues"][0]["reason"] == "not planned"
    assert not (root / ".sdlc" / "work" / "001-fresh").exists()


# Too long for one body: the intent and spec fit, plan and notes overflow into a comment each.
BIG = {"spec.md": "s" * 40_000, "plan.md": "p" * 40_000, "notes.md": "n" * 40_000}


def test_close_fills_the_changes_own_issue_then_removes_the_folder(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    name = _shipped(root, extra={"notes.md": "# notes\n\nIt went fine.\n"})
    sha = _git(root, "rev-parse", "--short", name)
    code, out = _close(root, capsys, "1")
    assert code == 0, out
    assert out["done"] == [
        "merge", "verify", "measure", "archive", "remove folder", "remove worktree", "delete branch"
    ]  # fmt: skip
    [issue] = gh()["issues"]
    # Archived but open: GitHub closes it when the Close commit reaches the default branch.
    assert issue["state"] == "OPEN" and {"name": "landed"} in issue["labels"]
    assert not [c for c in gh()["calls"] if c[:2] == ["issue", "close"]]
    assert "<!-- sdlc:001-thing -->" in issue["body"] and f"`{sha}`" in issue["body"]
    assert "<b>intent.md</b>" in issue["body"] and "<b>notes.md</b>" in issue["body"]
    assert "id: 001" not in issue["body"], "frontmatter is in the table, not pasted"
    assert out["archive"]["location"] == issue["url"]
    assert out["archive"]["closes"] == "Closes #1" and "closed_because" not in out["archive"]
    assert not _on_main(root, name)
    body = _git(root, "log", "-1", "--format=%b", "main")
    assert issue["url"] in body and "\nCloses #1\n" in body


def test_the_closing_line_leaves_the_trailers_as_they_were(tmp_path, gh, capsys) -> None:
    """`Closes #N` ends the paragraph before the trailers, so git and `parse_trailers` read the
    same `Sdlc-*` lines they would without it."""
    root = _repo(tmp_path)
    _shipped(root)
    assert _close(root, capsys, "001")[0] == 0
    message = _git(root, "log", "-1", "--format=%B", "main")
    without = message.replace("\nCloses #1", "")
    assert without != message
    parsed = _git(root, "interpret-trailers", "--parse", input=message).splitlines()
    assert parsed and all(line.startswith("Sdlc-") for line in parsed), parsed
    assert parsed == _git(root, "interpret-trailers", "--parse", input=without).splitlines()
    assert sdlc.metrics.parse_trailers(message) == sdlc.metrics.parse_trailers(without)


def test_artifacts_too_long_for_one_body_go_in_comments(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _shipped(root, extra=BIG)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    [issue] = gh()["issues"]
    assert "<b>spec.md</b>" in issue["body"] and "<b>plan.md</b>" not in issue["body"]
    assert "posted as comments at close: `plan.md`, `notes.md`" in issue["body"]
    firsts = [c["body"].split("\n", 1)[0] for c in issue["comments"]]
    assert firsts == ["<!-- sdlc:001-thing:plan.md -->", "<!-- sdlc:001-thing:notes.md -->"]


def test_an_artifact_over_the_limit_stops_close_before_the_removal(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    name = _shipped(root, extra={"spec.md": "s" * 70_000})
    code, out = _close(root, capsys, "001")
    assert code == 1 and any("over GitHub's" in r for r in out["refusals"])
    assert out["done"] == ["merge", "verify", "measure"]
    assert _on_main(root, name) and gh()["issues"][0]["state"] == "OPEN"


def test_a_failed_mirror_stops_close_and_a_rerun_finishes_without_repeating(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    root = _repo(tmp_path)
    name = _shipped(root, extra=BIG)
    tree = root / ".claude" / "worktrees" / name
    monkeypatch.setenv("FAKE_GH_FAIL_FLAG", "--add-label")  # the comments go; `landed` doesn't
    code, out = _close(root, capsys, "001")
    assert code == 1 and any("edit failed" in r for r in out["refusals"])
    assert out["skipped"][0] == "archive" and _on_main(root, name) and tree.is_dir()
    monkeypatch.delenv("FAKE_GH_FAIL_FLAG")
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    [issue] = gh()["issues"]
    assert len(issue["comments"]) == 2, "comments posted by the first run aren't posted again"
    assert not _on_main(root, name) and not tree.exists()
    closes = _git(root, "log", "--format=%s", "--grep", f"^Close {name}$", "main").splitlines()
    assert closes == [f"Close {name}"], "one Close commit, so one set of trailers"


# ---------------------------------------------------------------- GitHub unreachable (666)

UNREACHABLE = {"gh": "gh isn't installed", "remote": "no remote on github.com"}


def _no_gh(monkeypatch) -> None:
    """No `gh` found on PATH, the fake's or any other, while every other command still is: on a
    machine where `gh` shares a directory with `git`, a PATH without it would lose `git` too."""
    which = shutil.which
    monkeypatch.setattr(
        shutil, "which", lambda cmd, *a, **k: None if cmd == "gh" else which(cmd, *a, **k)
    )


def _unreachable(root: Path, monkeypatch, how: str) -> None:
    """GitHub out of this process's reach, as the tracker reads it: no `gh` found, or `origin` on
    a host that isn't github.com."""
    if how == "gh":
        _no_gh(monkeypatch)
    else:
        _git(root, "remote", "set-url", "origin", "https://gitlab.com/o/r.git")


def _untouched(root: Path, name: str, main: str, tip: str) -> None:
    """Nothing written: the base branch, the start ref, the worktree and the branch as they were."""
    assert _git(root, "rev-parse", "main") == main
    assert _git(root, "for-each-ref", f"{sdlc.BASE_REF}{name}") == ""
    assert (root / ".claude" / "worktrees" / name).is_dir()
    assert _git(root, "rev-parse", f"refs/heads/{name}") == tip


def _archive_refusal(out: dict, how: str) -> None:
    (said,) = [r for r in out["refusals"] if r.startswith("archive:")]
    assert UNREACHABLE[how] in said and "close again" in said, said
    assert "kept_because" not in out["archive"], out


@pytest.mark.parametrize("check", [False, True])
@pytest.mark.parametrize("how", sorted(UNREACHABLE))
def test_close_with_github_unreachable_refuses_before_its_merge(
    tmp_path, gh, capsys, monkeypatch, how, check
) -> None:
    """R1: with target `github`, an unreachable GitHub is a refusal, never a landing unarchived."""
    root = _repo(tmp_path)
    name = _shipped(root)
    main, tip = _git(root, "rev-parse", "main"), _git(root, "rev-parse", name)
    _unreachable(root, monkeypatch, how)
    code, out = _close(root, capsys, "001", check=check)
    assert code == 1, out
    _archive_refusal(out, how)
    _untouched(root, name, main, tip)


def test_a_drop_with_github_unreachable_refuses_before_its_record(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    """R2: a dropped change's close refuses the same way, and no `Drop` commit is made."""
    root = _repo(tmp_path)
    name = _dropped(root)
    main, tip = _git(root, "rev-parse", "main"), _git(root, "rev-parse", name)
    _unreachable(root, monkeypatch, "gh")
    code, out = _close(root, capsys, "001")
    assert code == 1 and "record" not in out["done"], out
    _archive_refusal(out, "gh")
    _untouched(root, name, main, tip)


def test_a_rerun_past_its_merge_with_github_unreachable_refuses_then_lands_archived(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    """R3: merged already, it still refuses while GitHub is out of reach, so the issue is never
    left open for good; once GitHub is back, a rerun finishes it archived."""
    root = _repo(tmp_path)
    name = _shipped(root)
    _git(root, "merge", "-q", "--ff-only", name)
    merged = _git(root, "rev-parse", "main")
    with monkeypatch.context() as m:
        _unreachable(root, m, "gh")
        code, out = _close(root, capsys, "001")
    assert code == 1 and out["done"] == [], out
    _archive_refusal(out, "gh")
    assert _git(root, "rev-parse", "main") == merged and _on_main(root, name)
    code, out = _close(root, capsys, "001")
    assert code == 0 and "archive" in out["done"] and out["archive"]["location"], out
    assert not _on_main(root, name)


# ---------------------------------------------------------------- which code runs the close


def _own(root: Path, script: str = "print('main')\n", manifest: str = '{"name": "sdlc"}') -> Path:
    """Make the scratch repo look like the plugin's own: its manifest and `scripts/sdlc.py`."""
    (root / ".claude-plugin").mkdir()
    (root / ".claude-plugin" / "plugin.json").write_text(manifest, encoding="utf-8")
    (root / "scripts").mkdir()
    (root / "scripts" / "sdlc.py").write_text(script, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the plugin")
    return root


def _landing(root: Path, files: dict[str, str]) -> str:
    """A change shipped with `files` (paths from the worktree's root) in its commit; its name."""
    folder = _open(root)
    tree = sdlc.checkout_of(folder)
    intent = folder / "intent.md"
    intent.write_text(intent.read_text().replace("impact:\n", "impact: none\n", 1))
    for path, text in files.items():
        (tree / path).parent.mkdir(parents=True, exist_ok=True)
        (tree / path).write_text(text, encoding="utf-8")
    assert _ship_all(root, folder.name.split("-")[0]) == 0
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", f"ship {folder.name}")
    return folder.name


@pytest.fixture
def handoffs(monkeypatch):
    """Every handoff close asks for, stubbed: the calls, as (argv, ran)."""
    calls: list[tuple[list[str], str]] = []

    def record(main, argv, ran, report, release=None):
        calls.append((argv, ran))
        return 0

    monkeypatch.setattr(sdlc.closing, "_handoff", record)
    monkeypatch.delenv(sdlc.closing.HANDOFF_ENV, raising=False)
    return calls


@pytest.mark.parametrize("manifest", [None, '{"name": "other"}', "{not json"])
def test_a_host_repo_never_hands_off(tmp_path, gh, capsys, handoffs, monkeypatch, manifest):
    root = _repo(tmp_path)
    if manifest:
        _own(root, manifest=manifest)
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", tmp_path / "elsewhere")
    name = _landing(root, {"scripts/tool.py": "x = 1\n"})
    code, out = _close(root, capsys, "001")
    assert code == 0 and out["done"][-1] == "delete branch", out
    assert handoffs == [] and "ran" not in out and not _on_main(root, name)
    assert "reaches" not in out, "only the plugin's own close says what reaches its sessions"


@pytest.mark.parametrize("check", [False, True])
def test_a_copy_that_isnt_mains_hands_the_close_to_mains_script(
    tmp_path, gh, handoffs, monkeypatch, check
) -> None:
    root = _own(_repo(tmp_path))
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", tmp_path / "cache" / "1.1.0")
    _landing(root, {"feature.txt": "x\n"})
    assert sdlc.closing.cmd_close(root, "001", check) == 0
    assert handoffs == [(["001", "--check"] if check else ["001"], "home")]
    assert _git(root, "rev-parse", "main") != _git(root, "rev-parse", "001-thing"), "nothing done"


def test_mains_script_once_handed_the_close_runs_it(tmp_path, gh, capsys, handoffs, monkeypatch):
    root = _own(_repo(tmp_path))
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", tmp_path / "cache" / "1.1.0")
    monkeypatch.setenv(sdlc.closing.HANDOFF_ENV, "home")
    name = _landing(root, {"feature.txt": "x\n"})
    code, out = _close(root, capsys, "001")
    assert code == 0 and handoffs == [] and not _on_main(root, name), out


@pytest.mark.parametrize("path", ["scripts/sdlc.py", "scripts/trackers/github.py"])
def test_a_merge_that_brings_scripts_hands_the_rest_to_the_merged_code(
    tmp_path, gh, handoffs, monkeypatch, path
) -> None:
    root = _own(_repo(tmp_path))
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", root)
    name = _landing(root, {path: "print('merged')\n"})
    assert sdlc.closing.cmd_close(root, "001") == 0
    assert handoffs == [([name], "merged")]
    assert _git(root, "rev-parse", "main") == _git(root, "rev-parse", name), "merged first"
    assert _on_main(root, name), "everything after the merge is the merged code's"


@pytest.mark.parametrize(
    "files, ran_env",
    [({"feature.txt": "x\n"}, None), ({"scripts/sdlc.py": "print('merged')\n"}, "merged")],
)
def test_a_merge_with_no_scripts_or_already_merged_code_carries_on(
    tmp_path, gh, capsys, handoffs, monkeypatch, files, ran_env
) -> None:
    root = _own(_repo(tmp_path))
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", root)
    if ran_env:
        monkeypatch.setenv(sdlc.closing.HANDOFF_ENV, ran_env)
    name = _landing(root, files)
    code, out = _close(root, capsys, "001")
    assert code == 0 and handoffs == [] and not _on_main(root, name), out


def test_merged_code_that_wont_start_stops_after_the_merge(tmp_path, gh, capsys, monkeypatch):
    monkeypatch.delenv(sdlc.closing.HANDOFF_ENV, raising=False)
    root = _own(_repo(tmp_path))
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", root)
    name = _landing(root, {"scripts/sdlc.py": "def broken(:\n"})
    code, out = _close(root, capsys, "001")
    assert code == 1, out
    assert out["done"] == ["merge"] and out["skipped"][0] == "verify"
    assert any(
        r.startswith("merged code didn't run:") and r.endswith("rerun /sdlc:close 001")
        for r in out["refusals"]
    ), out["refusals"]
    assert _git(root, "rev-parse", "main") == _git(root, "rev-parse", name)
    assert _on_main(root, name) and gh()["issues"][0]["state"] == "OPEN", "nothing archived"


def test_mains_script_that_wont_start_does_nothing(tmp_path, gh, capsys, monkeypatch) -> None:
    monkeypatch.delenv(sdlc.closing.HANDOFF_ENV, raising=False)
    root = _own(_repo(tmp_path), script="def broken(:\n")
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", tmp_path / "cache" / "1.1.0")
    name = _landing(root, {"feature.txt": "x\n"})
    code, out = _close(root, capsys, "001")
    assert code == 1 and out["done"] == [], out
    assert any(r.startswith("main's sdlc.py didn't run:") for r in out["refusals"])
    assert _git(root, "rev-parse", "main") != _git(root, "rev-parse", name)


# ---------------------------------------------------------------- the change's own script


@pytest.fixture
def own_tree(tmp_path, monkeypatch):
    """A change's worktree in a scratch plugin repo, run from a copy that isn't its own."""
    root = _own(_repo(tmp_path, github=False))
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", tmp_path / "elsewhere")
    monkeypatch.delenv(sdlc.OWN_SCRIPT_ENV, raising=False)
    return root, sdlc.checkout_of(_open(root))


@pytest.mark.parametrize("how", ["committed", "uncommitted", "untracked"])
def test_a_change_that_edits_scripts_runs_its_own(own_tree, how) -> None:
    _, tree = own_tree
    path = tree / "scripts" / ("new.py" if how == "untracked" else "sdlc.py")
    path.write_text("print('the change')\n", encoding="utf-8")
    if how == "committed":
        _git(tree, "commit", "-qam", "edit the script")
    assert sdlc._own_script(tree) == tree / "scripts" / "sdlc.py"


def test_no_handoff_when_the_change_leaves_scripts_alone(own_tree) -> None:
    _, tree = own_tree
    (tree / "feature.txt").write_text("x\n", encoding="utf-8")
    assert sdlc._own_script(tree) is None


def test_no_handoff_when_the_running_copy_is_the_changes(own_tree, monkeypatch) -> None:
    _, tree = own_tree
    (tree / "scripts" / "sdlc.py").write_text("print('the change')\n", encoding="utf-8")
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", tree)
    assert sdlc._own_script(tree) is None


@pytest.mark.parametrize("value", ["ran", "off"])
def test_the_variable_stops_a_second_handoff_and_turns_the_first_off(
    own_tree, monkeypatch, value
) -> None:
    _, tree = own_tree
    (tree / "scripts" / "sdlc.py").write_text("print('the change')\n", encoding="utf-8")
    monkeypatch.setenv(sdlc.OWN_SCRIPT_ENV, value)
    assert sdlc._own_script(tree) is None


def test_no_handoff_off_a_change_branch(own_tree) -> None:
    root, _ = own_tree
    (root / "scripts" / "sdlc.py").write_text("print('on main')\n", encoding="utf-8")
    assert sdlc._own_script(root) is None


@pytest.mark.parametrize("manifest", [None, '{"name": "other"}', "{not json"])
def test_a_host_never_runs_a_changes_own_script(tmp_path, monkeypatch, manifest) -> None:
    root = _repo(tmp_path, github=False)
    if manifest:
        _own(root, manifest=manifest)
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", tmp_path / "elsewhere")
    monkeypatch.delenv(sdlc.OWN_SCRIPT_ENV, raising=False)
    tree = sdlc.checkout_of(_open(root))
    (tree / "scripts").mkdir(exist_ok=True)
    (tree / "scripts" / "sdlc.py").write_text("print('the change')\n", encoding="utf-8")
    assert sdlc._own_script(tree) is None


def _script(tmp_path: Path, text: str) -> Path:
    path = tmp_path / "own" / "sdlc.py"
    path.parent.mkdir(exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def test_a_json_report_says_the_changes_own_code_ran(tmp_path, capsys, monkeypatch) -> None:
    monkeypatch.delenv(sdlc.OWN_SCRIPT_ENV, raising=False)
    script = _script(
        tmp_path,
        "import json, os, sys\n"
        "print(json.dumps({'args': sys.argv[1:], 'env': os.environ['SDLC_OWN_SCRIPT']}))\n",
    )
    assert sdlc._run_own(script, ["sync", "001"]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out == {"args": ["sync", "001"], "env": "ran", "ran": sdlc.OWN_RAN}


def test_a_text_report_ends_with_which_code_ran(tmp_path, capsys) -> None:
    script = _script(tmp_path, "print('■ shipped 001-thing')\n")
    assert sdlc._run_own(script, ["ship", "001"]) == 0
    out = capsys.readouterr().out
    assert out == f"■ shipped 001-thing\n  ran {sdlc.OWN_RAN}: {script}\n"


def test_a_refusal_from_the_changes_own_code_stands(tmp_path, capsys) -> None:
    script = _script(
        tmp_path, "import sys\nprint('■ refused')\nprint('⚠  no', file=sys.stderr)\nsys.exit(1)\n"
    )
    assert sdlc._run_own(script, ["ship", "001"]) == 1
    captured = capsys.readouterr()
    assert "■ refused" in captured.out and "⚠  no" in captured.err
    assert "running this copy instead" not in captured.err


def test_a_refusal_said_only_on_stderr_stands(tmp_path, capsys) -> None:
    """Ship's refusals are a `⚠` on stderr and nothing on stdout: never taken for a crash, or the
    old code would run and write what the new code refused."""
    script = _script(
        tmp_path,
        "import sys\nprint('⚠  001-thing: refused. Not stamping.', file=sys.stderr)\nsys.exit(1)\n",
    )
    assert sdlc._run_own(script, ["ship", "001"]) == 1
    err = capsys.readouterr().err
    assert "Not stamping." in err and "running this copy instead" not in err


def test_a_change_script_that_cant_start_hands_back(tmp_path, capsys) -> None:
    script = _script(
        tmp_path, "import sys\nprint('error: no solution found', file=sys.stderr)\nsys.exit(2)\n"
    )
    assert sdlc._run_own(script, ["ship", "001"]) is None
    err = capsys.readouterr().err
    assert "didn't run (error: no solution found)" in err and "running this copy instead" in err


def test_a_change_script_that_crashes_hands_back(tmp_path, capsys) -> None:
    script = _script(tmp_path, "import no_such_module_anywhere\n")
    assert sdlc._run_own(script, ["ship", "001"]) is None
    err = capsys.readouterr().err
    assert "didn't run (ModuleNotFoundError" in err and "running this copy instead" in err


@pytest.mark.parametrize("answer", [0, None])
def test_main_runs_the_changes_own_script_or_carries_on(
    own_tree, monkeypatch, capsys, answer
) -> None:
    _, tree = own_tree
    (tree / "scripts" / "sdlc.py").write_text("print('the change')\n", encoding="utf-8")
    calls: list[tuple[Path, list[str]]] = []

    def run_own(script, argv):
        calls.append((script, argv))
        return answer

    monkeypatch.setattr(sdlc, "_run_own", run_own)
    monkeypatch.setattr("sys.argv", ["sdlc.py", "sync", "001"])
    monkeypatch.chdir(tree)
    assert sdlc.main() == 0
    assert calls == [(tree / "scripts" / "sdlc.py", ["sync", "001"])]
    said = capsys.readouterr().out
    assert ("nothing to sync" in said.lower() or '"change"' in said) == (answer is None)


@pytest.mark.parametrize(
    "argv",
    [
        ["ship", "001", "--fixed", "F1", "--through", "F1"],
        ["preflight", "001", "--question", "--a-flag-only-the-change-knows"],
        ["findings", "001"],
    ],
    ids=["ship-new-flags", "preflight", "findings"],
)
def test_main_hands_off_before_parsing_so_the_change_s_flags_reach_it(
    own_tree, monkeypatch, argv
) -> None:
    """049's ship: `--fixed` and `--through` were the change's own, and this copy's parser
    refused them before it could hand off. And ship reads findings.md and words its question
    through `findings` and `preflight`, which the change may have changed too."""
    _, tree = own_tree
    (tree / "scripts" / "sdlc.py").write_text("print('the change')\n", encoding="utf-8")
    calls: list[list[str]] = []
    monkeypatch.setattr(sdlc, "_run_own", lambda script, given: calls.append(given) or 0)
    monkeypatch.setattr("sys.argv", ["sdlc.py", *argv])
    monkeypatch.chdir(tree)
    assert sdlc.main() == 0
    assert calls == [argv]


def test_ship_s_question_from_the_change_s_own_code_is_alone_on_stdout(tmp_path, capsys) -> None:
    script = _script(tmp_path, "print('Commit this? (yes / edit the message)')\n")
    assert sdlc._run_own(script, ["preflight", "001", "--question"]) == 0
    captured = capsys.readouterr()
    assert captured.out == "Commit this? (yes / edit the message)\n"
    assert f"ran {sdlc.OWN_RAN}" in captured.err


def test_main_never_hands_off_a_command_that_only_reads(own_tree, monkeypatch) -> None:
    _, tree = own_tree
    (tree / "scripts" / "sdlc.py").write_text("print('the change')\n", encoding="utf-8")
    monkeypatch.setattr(sdlc, "_run_own", lambda *a: pytest.fail("handed off"))
    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    monkeypatch.chdir(tree)
    assert sdlc.main() == 0


# ---------------------------------------------------------------- what a landed change reaches


@pytest.mark.parametrize(
    "paths, reaches",
    [
        (["scripts/sdlc.py", "scripts/trackers/github.py"], {"scripts": True}),
        (["plugins/factory/scripts/factory.py"], {"scripts": True}),
        (
            ["skills/ship/SKILL.md", "skills/close/SKILL.md"],
            {"skills": ["sdlc:close", "sdlc:ship"]},
        ),
        (["plugins/factory/skills/build/SKILL.md"], {"skills": ["sdlc-factory:build"]}),
        # A branch file beside a skill is the skill's.
        (["skills/ship/undone.md"], {"skills": ["sdlc:ship"]}),
        (["skills/setup/drafts.md"], {"skills": ["sdlc:setup"]}),
        (["plugins/factory/agents/reviewer-code.md"], {"agents": ["sdlc-factory:reviewer-code"]}),
        (
            ["agents/reviewer.md", "plugins/factory/agents/approver.md"],
            {"agents": ["sdlc-factory:approver", "sdlc:reviewer"]},
        ),
        (
            ["templates/intent.md", "defaults/SDLC.md"],
            {"hosts": ["defaults/SDLC.md", "templates/intent.md"]},
        ),
        (
            ["scripts/sdlc.py", "skills/ship/SKILL.md", "defaults/REVIEW.md", "README.md"],
            {"scripts": True, "skills": ["sdlc:ship"], "hosts": ["defaults/REVIEW.md"]},
        ),
        (["README.md", "docs/CONTRIBUTING.md", ".sdlc/work/001-thing/intent.md", "tests/t.py"], {}),
        # The guides are read in place at each stage: live, never a host's to set up again.
        (["guide/process.md", "guide/review.md"], {"scripts": True}),
        # The shared settings are read when a session starts (079's `enabledPlugins`).
        ([".claude/settings.json"], {"settings": [".claude/settings.json"]}),
        # CLAUDE.md only imports AGENTS.md, which nearly every change edits.
        ([".claude/CLAUDE.md"], {}),
    ],
)
def test_landing_reach_sorts_paths_into_what_each_needs(paths, reaches) -> None:
    assert sdlc.landing_reach(paths) == reaches


def test_the_plugins_own_close_reports_what_reaches_its_sessions(
    tmp_path, gh, capsys, handoffs, monkeypatch
) -> None:
    root = _own(_repo(tmp_path))
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", root)
    _landing(root, {"skills/ship/SKILL.md": "x\n", "defaults/SDLC.md": "# Process\n"})
    code, out = _close(root, capsys, "001")
    assert code == 0 and handoffs == [], out
    assert out["reaches"] == {"skills": ["sdlc:ship"], "hosts": ["defaults/SDLC.md"]}


def test_a_close_that_cant_read_the_changes_paths_says_so(
    tmp_path, gh, capsys, handoffs, monkeypatch
) -> None:
    root = _own(_repo(tmp_path))
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", root)
    _landing(root, {"skills/ship/SKILL.md": "x\n"})

    def broken(main, branch):
        raise OSError("disk")

    monkeypatch.setattr(sdlc, "_change_base", broken)
    code, out = _close(root, capsys, "001")
    assert code == 0, "never a refusal"
    assert out["reaches"] == {"unknown": "reading the change's paths failed: OSError"}


def test_a_change_that_reaches_nothing_reports_no_reaches(
    tmp_path, gh, capsys, handoffs, monkeypatch
) -> None:
    root = _own(_repo(tmp_path))
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", root)
    _landing(root, {"docs/notes.md": "x\n"})
    code, out = _close(root, capsys, "001")
    assert code == 0 and "reaches" not in out, out


# ---------------------------------------------------------------- what close measures


def _transcript(home: Path, root: Path, branch: str, entries: list[dict]) -> None:
    """A session transcript for the repo at `root`, where Claude Code would keep it."""
    folder = home / ".claude" / "projects" / "".join(c if c.isalnum() else "-" for c in str(root))
    folder.mkdir(parents=True, exist_ok=True)
    lines = [{"gitBranch": branch, **e} for e in entries]
    (folder / "s1.jsonl").write_text("\n".join(json.dumps(e) for e in lines) + "\n")


SESSION = [
    {"type": "user", "timestamp": "2026-10-01T09:00:00Z",
     "message": {"content": "<command-name>/sdlc:ship</command-name>"}},
    {"type": "system", "subtype": "turn_duration", "timestamp": "2026-10-01T09:06:00Z",
     "durationMs": 360_000},
    {"type": "user", "timestamp": "2026-10-01T09:08:00Z", "message": {"content": "yes"}},
]  # fmt: skip


def test_close_records_what_the_change_cost_as_trailers(tmp_path, gh, capsys, monkeypatch):
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    root = _repo(tmp_path)
    name = _shipped(root)
    _transcript(home, root, name, SESSION)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert out["measure"]["coverage"] == "transcripts=1 stages=ship"
    body = _git(root, "log", "-1", "--format=%B", "main")
    back = sdlc.metrics.parse_trailers(body)
    assert back["mode"] == "manual" and back["totals"]["agent"] == 6
    assert back["stages"]["ship"]["gate"] == 1 and back["totals"]["required"] == 3
    assert "/" not in "\n".join(ln for ln in body.splitlines() if ln.startswith("Sdlc-"))
    [rec] = [c for c in sdlc.closed_changes(root, None, "main") if c["name"] == name]
    assert rec["metrics"]["totals"]["agent"] == 6


def test_a_reader_that_fails_never_stops_the_close(tmp_path, gh, capsys, monkeypatch) -> None:
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    root = _repo(tmp_path)
    name = _shipped(root)
    _transcript(home, root, name, SESSION)

    def broken(*_):
        raise RuntimeError("a transcript shape nobody planned for")

    monkeypatch.setattr(sdlc.metrics, "read_events", broken)
    code, out = _close(root, capsys, "001")
    assert code == 0 and not _on_main(root, name), out
    assert out["measure"]["coverage"] == "none: capture failed: RuntimeError"
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert "Sdlc-Coverage: none: capture failed: RuntimeError" in body
    assert "a transcript shape" not in body


FACTORY_FILES = {
    "decision.md": "DECISION: READY\n\nShip it.\n",
    "reviews/round-1/code.md": "VERDICT: CHANGES\n\n- CHANGE: name it\n- CHANGE: test it\n",
    "reviews/round-1/test.md": "VERDICT: PASS\n",
    "reviews/round-2/code.md": "VERDICT: PASS\n",
    "decisions.md": "# Decisions\n\n- [x] D1 (builder round 1, blocking): which? → decided: a\n"
    "- [ ] D2 (code round 1, default): assume b\n",
}


def _factory_shipped(root: Path, files: dict[str, str] = FACTORY_FILES) -> str:
    """A change the factory built, shipped with 7 lines of code and 3 of tests beside its
    folder; its name."""
    folder = _open(root)
    tree = sdlc.checkout_of(folder)
    intent = folder / "intent.md"
    intent.write_text(intent.read_text().replace("impact:\n", "impact: none\n", 1))
    for name, text in files.items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(text, encoding="utf-8")
    (tree / "lib.py").write_text("x = 1\n" * 7)
    (tree / "tests").mkdir(exist_ok=True)
    (tree / "tests" / "test_lib.py").write_text("y = 1\n" * 3)
    assert _ship_all(root, folder.name.split("-")[0]) == 0
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", f"ship {folder.name}")
    return folder.name


def test_close_records_rework_and_the_happy_path_from_the_factorys_files(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    name = _factory_shipped(root)
    assert sdlc.closing._change_diff(root, name) == 10, "before the merge"
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    body = _git(root, "log", "-1", "--format=%B", "main")
    back = sdlc.metrics.parse_trailers(body)
    assert back["mode"] == "factory"
    assert back["rework"] == {"final": 10, "rounds": 2, "changes": 1, "escalate": 0,
                              "blocking": 1, "defaults": 1, "defaults_open": 0,
                              "defaults_settled": 0}  # fmt: skip
    assert back["reviews"] == {"code": {"changes": 1, "requests": 2},
                               "test": {"changes": 0, "requests": 0}}  # fmt: skip
    assert back["happy"]["build"] == "unknown", "no transcripts: never guessed"
    assert "/" not in "\n".join(ln for ln in body.splitlines() if ln.startswith("Sdlc-"))


def test_measuring_reads_each_transcript_once(tmp_path, gh, monkeypatch) -> None:
    """146 R9, R8: a factory change's builder session is counted, its model read from the
    change's `runs/costs.jsonl`, and no transcript is read twice."""
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    root = _repo(tmp_path)
    costs = (
        json.dumps({"session": "sess-b", "role": "builder", "model": "model-a", "turns": 3})
        + "\nnot json\n"
    )
    files = {**FACTORY_FILES, "runs/builder.sessions": "sess-b\n", "runs/costs.jsonl": costs}
    name = _factory_shipped(root, files)
    folder = home / ".claude" / "projects" / "".join(c if c.isalnum() else "-" for c in str(root))
    folder.mkdir(parents=True)
    entries = [
        {"type": "user", "timestamp": "2026-10-01T09:00:00Z", "message": {"content": "Build."}},
        {"type": "assistant", "timestamp": "2026-10-01T09:01:00Z", "message": {"id": "m1",
         "content": [{"type": "tool_use", "id": "e1", "name": "Edit",
                      "input": {"file_path": "lib.py", "new_string": "x", "old_string": "y"}}]}},
    ]  # fmt: skip
    (folder / "sess-b.jsonl").write_text(
        "\n".join(json.dumps({"gitBranch": name, **e}) for e in entries) + "\n"
    )
    (folder / "s1.jsonl").write_text(
        "\n".join(json.dumps({"gitBranch": name, **e}) for e in SESSION) + "\n"
    )
    read: list[Path] = []
    real = sdlc.metrics._lines
    monkeypatch.setattr(sdlc.metrics, "_lines", lambda p: read.append(p) or real(p))
    _, lines = sdlc.closing.measure_change(root, name, sdlc.load_config(root)[0])
    assert len(read) == len(set(read)) == 2, read
    [role] = [ln for ln in lines if ln.startswith("Sdlc-Role: builder")]
    back = sdlc.metrics.parse_trailers(role)["roles"]["builder"]
    assert back["model"] == "model-a" and back["edits"] == 1
    assert "Sdlc-Calls: builder Edit=1" in lines


def test_what_the_verifier_dropped_is_counted_on_each_reviewer(tmp_path, gh, capsys) -> None:
    """A run with a verifier says `dropped` for every reviewer, none included; a run from before
    it, above, says nothing, so its trailer reads as unknown there."""
    root = _repo(tmp_path)
    verified = "- KEPT: code: name it\n- DROPPED: code: test it — the test exists\n"
    name = _factory_shipped(root, {**FACTORY_FILES, "reviews/round-1/verified.md": verified})
    assert sdlc.closing._factory_files(root, name)["reviews"] == {
        "code": {"changes": 1, "requests": 2, "dropped": 1},
        "test": {"changes": 0, "requests": 0, "dropped": 0},
    }
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    back = sdlc.metrics.parse_trailers(_git(root, "log", "-1", "--format=%B", "main"))
    assert back["reviews"]["code"]["dropped"] == 1 and back["reviews"]["test"]["dropped"] == 0


def test_the_diffs_size_is_the_same_after_the_merge(tmp_path, gh) -> None:
    root = _repo(tmp_path)
    name = _factory_shipped(root)
    before = sdlc.closing._change_diff(root, name)
    _git(root, "merge", "--ff-only", "-q", name)
    assert sdlc.closing._change_diff(root, name) == before == 10
    assert sdlc.closing._factory_files(root, name)["decision"] == "READY"
    assert sdlc.closing._factory_files(root, "001-missing") is None


def test_rework_that_fails_drops_only_its_own_lines(tmp_path, gh, capsys, monkeypatch) -> None:
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    root = _repo(tmp_path)
    name = _shipped(root)
    _transcript(home, root, name, SESSION)

    def broken(*_):
        raise RuntimeError("a rework shape nobody planned for")

    monkeypatch.setattr(sdlc.metrics, "rework", broken)
    code, out = _close(root, capsys, "001")
    assert code == 0 and not _on_main(root, name), out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert "Sdlc-Coverage: transcripts=1 stages=ship rework=failed" in body
    assert "Sdlc-Totals:" in body and "Sdlc-Rework" not in body and "Sdlc-Happy" not in body


@pytest.mark.parametrize(
    "config, reason",
    [('[metrics]\ntranscripts = false\n', "metrics.transcripts is off"),
     ("", "no transcripts for this repo")],
)  # fmt: skip
def test_without_transcripts_close_records_what_history_gives(
    tmp_path, gh, capsys, monkeypatch, config, reason
) -> None:
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    if config:
        _config(root, config)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "config")
    _shipped(root)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    back = sdlc.metrics.parse_trailers(_git(root, "log", "-1", "--format=%B", "main"))
    assert back["coverage"] == f"none: {reason}"
    assert back["totals"]["required"] == 3 and "elapsed" in back["totals"]


def test_a_change_already_mirrored_is_only_removed(tmp_path, gh, capsys) -> None:
    """An earlier run filled the issue and labelled it `landed`, then its commit failed: here, to a
    hook. The rerun only removes the folder."""
    root = _repo(tmp_path)
    name = _shipped(root)
    hook = _hooked(root, capsys, name)
    assert _git(root, "status", "--porcelain") == ""
    calls = len(gh()["calls"])
    hook.unlink()
    code, out = _close(root, capsys, "001")
    assert code == 0 and not _on_main(root, name), out
    later = [c[:2] for c in gh()["calls"][calls:]]
    assert ["issue", "edit"] not in later and ["issue", "close"] not in later
    assert "\nCloses #1\n" in _git(root, "log", "-1", "--format=%b", "main")


def _hooked(root: Path, capsys, name: str) -> Path:
    """Close archives the change, then its Close commit fails to a hook; the hook, to remove."""
    hook = Path(_git(root, "rev-parse", "--absolute-git-dir")) / "hooks" / "pre-commit"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    code, out = _close(root, capsys, "001")
    assert code == 1 and out["skipped"][0] == "remove folder", out
    assert _on_main(root, name)
    return hook


def test_an_issue_already_closed_reads_as_archived(tmp_path, gh, capsys) -> None:
    """Closed with every artifact and no `landed`, as a person closing it by hand leaves it:
    archived, and the Close commit names no issue to close, since there is none left open."""
    root = _repo(tmp_path)
    name = _shipped(root)
    hook = _hooked(root, capsys, name)
    state = gh()
    issue = state["issues"][0]
    issue["state"], issue["reason"] = "CLOSED", "completed"
    issue["labels"] = [lb for lb in issue["labels"] if lb["name"] != "landed"]
    _put(state)
    calls = len(gh()["calls"])
    hook.unlink()
    code, out = _close(root, capsys, "001")
    assert code == 0 and not _on_main(root, name), out
    later = [c[:2] for c in gh()["calls"][calls:]]
    assert ["issue", "edit"] not in later and ["issue", "close"] not in later
    assert "closes" not in out["archive"]
    assert "Closes" not in _git(root, "log", "-1", "--format=%B", "main")


@pytest.mark.parametrize("stale", ["text and labels", "text", "labels"])
def test_an_issue_github_closed_before_close_gets_the_landed_text_and_labels(
    tmp_path, gh, capsys, stale
) -> None:
    """Bug 2026-12-31-54 (792 R9): GitHub closed the issue as the `Close` commit reached it, so it
    still holds the text and `stage: plan` it was opened with, or, where a sync set the labels
    since, the text alone, or the landed text with the labels it was opened with. Close writes the
    landed body and labels over it, and closes or comments nothing."""
    root = _repo(tmp_path)
    folder = _open(root)
    assert _sync(root, capsys, "001")[0] == 0
    _set(folder, "impact:\n", "impact: none\n")
    assert _ship_all(root, "001") == 0
    name = folder.name
    _git(sdlc.checkout_of(folder), "add", "-A")
    _git(sdlc.checkout_of(folder), "commit", "-q", "-m", f"ship {name}")
    state = gh()
    [issue] = state["issues"]
    opened = issue["body"]
    assert {"name": "stage: plan"} in issue["labels"], issue["labels"]
    issue["state"], issue["reason"] = "CLOSED", "completed"
    if stale == "text":
        landed = ("sdlc", "tier: 1", "stage: shipped", "impact: none")
        issue["labels"] = [{"name": n} for n in landed]
    if stale == "labels":
        opened = issue["body"] = sdlc._tracker_change(root, folder)["body"]
    _put(state)
    calls = len(gh()["calls"])
    code, out = _close(root, capsys, "001")
    assert code == 0 and not _on_main(root, name), out
    later = [c[:2] for c in gh()["calls"][calls:]]
    assert ["issue", "close"] not in later and ["issue", "comment"] not in later, later
    [issue] = gh()["issues"]
    names = {lb["name"] for lb in issue["labels"]}
    assert "stage: shipped" in names and "stage: plan" not in names, names
    assert "tier: 1" in names and "impact: none" in names, names
    assert (issue["body"] == opened) == (stale == "labels"), issue["body"]
    assert "<b>intent.md</b>" in issue["body"] and issue["state"] == "CLOSED"


def test_an_archived_issue_with_an_impact_outside_the_vocabulary_is_left_alone(
    tmp_path, gh
) -> None:
    """792 R9: the labels compared are those sync manages alone, so an `impact:` label no
    vocabulary holds, which the archive adds and never counts, doesn't send each rerun down the
    edit path: archived once, the second archive reads it as archived and edits nothing."""
    root = _repo(tmp_path)
    name = _shipped(root)
    folder = root / ".claude" / "worktrees" / name / ".sdlc" / "work" / name
    change = sdlc._tracker_change(root, folder) | {"impact": "sweeping"}
    tracker = sdlc.tracker(root, sdlc.load_config(root)[0])
    url, why = tracker.archive(change)
    assert why is None and url.endswith("/issues/1"), why
    [issue] = gh()["issues"]
    names = {lb["name"] for lb in issue["labels"]}
    assert {"landed", "impact: sweeping"} <= names, names
    calls = len(gh()["calls"])
    assert tracker.archive(change) == (url, None)
    later = [c[:2] for c in gh()["calls"][calls:]]
    assert ["issue", "edit"] not in later, later


def test_sync_leaves_a_landed_issue_alone(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    name = _shipped(root)
    _hooked(root, capsys, name)
    calls = len(gh()["calls"])
    code, out = _sync(root, capsys, "001")
    assert code == 0 and "landed" in out["nothing to sync"], out
    assert not [c for c in gh()["calls"][calls:] if c[:2] == ["issue", "edit"]]


@pytest.mark.parametrize(
    "env, why",
    [
        ({"FAKE_GH_DEFAULT": "trunk"}, "the default branch is trunk, not main"),
        ({"FAKE_GH_FAIL": "repo"}, "couldn't read the default branch: boom"),
    ],
)
def test_a_default_branch_that_isnt_main_closes_the_issue_at_close(
    tmp_path, gh, capsys, monkeypatch, env: dict[str, str], why: str
) -> None:
    """No push to `main` would close it there, so close closes it, as before `landed`."""
    root = _repo(tmp_path)
    _shipped(root)
    for key, value in env.items():
        monkeypatch.setenv(key, value)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    [issue] = gh()["issues"]
    assert issue["state"] == "CLOSED" and issue["reason"] == "completed"
    assert {"name": "landed"} not in issue["labels"]
    assert out["archive"]["closed_because"] == why and "closes" not in out["archive"]
    assert "Closes" not in _git(root, "log", "-1", "--format=%B", "main")


def test_a_trunk_that_is_githubs_default_leaves_the_issue_to_the_push(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    """On `master` with GitHub's default `master`, the push closes it, exactly as on `main`."""
    root = _repo(tmp_path, trunk="master")
    _shipped(root)
    monkeypatch.setenv("FAKE_GH_DEFAULT", "master")
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    [issue] = gh()["issues"]
    assert issue["state"] == "OPEN" and {"name": "landed"} in issue["labels"]
    assert "\nCloses #1\n" in _git(root, "log", "-1", "--format=%b", "master")


def test_check_says_where_and_writes_nothing(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _shipped(root)
    calls = len(gh()["calls"])
    main = _git(root, "rev-parse", "main")
    code, out = _close(root, capsys, "001", check=True)
    assert code == 0 and out["archive"] == {"target": "github", "location": None}
    assert _git(root, "rev-parse", "main") == main and len(gh()["calls"]) == calls


def test_only_a_shipped_change_is_closed(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    folder = _open(root, "open-one")
    code, out = _close(root, capsys, "001")
    assert code == 1 and any("isn't shipped" in r for r in out["refusals"]) and folder.is_dir()


# ---------------------------------------------------------------- dropped


def _dropped(
    root: Path,
    slug: str = "thing",
    at: str = "build",
    extra: dict[str, str] | None = None,
    fixes: str = "",
) -> str:
    """A change opened, worked to `at`, given its reason and run through `drop` in its worktree,
    as /sdlc:drop leaves it for close; its name. `fixes` is its intent's `fixes:` line."""
    folder = _open(root, slug)
    intent = folder / "intent.md"
    text = intent.read_text().replace("stage: plan\n", f"stage: {at}\n", 1)
    if fixes:
        text = text.replace("depends_on:", f"fixes: {fixes}\ndepends_on:", 1)
    intent.write_text(text + "\n## Dropped\n\nThe drafts it reopens are gone.\n\nMore.\n")
    for name, text in (extra or {}).items():
        (folder / name).write_text(text, encoding="utf-8")
    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    return folder.name


def test_a_dropped_change_records_no_fixes(tmp_path, gh, capsys) -> None:
    """Nit 2026-10-25-22: a bug a dropped change meant to fix isn't fixed, so its `Drop` commit
    names none; retro would count it fixed. A shipped one's `Close` does (test_adoption)."""
    root = _repo(tmp_path)
    name = _dropped(root, fixes="[2026-10-01-1]")
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert out["kind"] == "dropped"
    intent = _git(root, "show", f"main^2:.sdlc/work/{name}/intent.md")
    assert "fixes: [2026-10-01-1]" in intent, "the drop carried the line it must not record"
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert body.startswith("Drop ") and "Sdlc-Fixes:" not in body


def _with_origin(root: Path, slug: str, origin: str) -> None:
    """The change's intent, in its worktree, given an `origin:` line before it ships."""
    intent = next((root / ".claude" / "worktrees").glob(f"*-{slug}/.sdlc/work/*-{slug}/intent.md"))
    text = intent.read_text().replace("origin: self\n", "")
    intent.write_text(text.replace("depends_on:", f"origin: {origin}\ndepends_on:", 1))


def test_close_writes_an_origin_trailer(tmp_path, gh, capsys) -> None:
    """The intent's `origin: host` is on the `Close` commit as `Sdlc-Origin: host`, inside the
    trailer block git reads."""
    root = _repo(tmp_path)
    _shipped(root, origin="host")
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    message = _git(root, "log", "-1", "--format=%B", "main")
    assert message.startswith("Close ") and "Sdlc-Origin: host" in message
    parsed = _git(root, "interpret-trailers", "--parse", input=message).splitlines()
    assert "Sdlc-Origin: host" in parsed
    assert sdlc.metrics.parse_trailers(message)["origin"] == "host"


def test_a_change_without_origin_has_no_trailer_and_close_refuses_it(tmp_path, gh, capsys):
    """No `origin:` line is never written as one guessed; and since 428 close refuses such a
    change before its merge, naming the step that writes it."""
    root = _repo(tmp_path)
    folder = _open(root, "thing")
    intent = folder / "intent.md"
    intent.write_text(
        intent.read_text()
        .replace("origin: self\n", "")
        .replace("impact:\n", "impact: none\n", 1)
        .replace("stage: plan", "stage: shipped")
    )
    tree = sdlc.checkout_of(folder)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "wip")
    assert sdlc.closing.origin_trailer(root, folder.name) == []
    code, out = _close(root, capsys, "001")
    assert code == 1 and any("origin: missing" in r for r in out["refusals"]), out


def test_an_invalid_origin_closes_without_the_trailer(tmp_path, gh) -> None:
    """A word outside the two is never written into history, nor "corrected"."""
    root = _repo(tmp_path)
    folder = _open(root, "thing")
    _with_origin(root, "thing", "elsewhere")
    tree = sdlc.checkout_of(folder)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "wip")
    assert sdlc.closing.origin_trailer(root, folder.name) == []
    assert sdlc.closing.origin_trailer(root, "no-such-branch") == []


def test_a_dropped_change_carries_no_origin_trailer(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    folder = _open(root, "thing")
    _with_origin(root, "thing", "host")
    intent = folder / "intent.md"
    text = intent.read_text().replace("stage: plan\n", "stage: build\n", 1)
    intent.write_text(text + "\n## Dropped\n\nThe drafts it reopens are gone.\n")
    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert body.startswith("Drop ") and "Sdlc-Origin" not in body


# ---------------------------------------------------------------- close's output checks (428 R5)


def _shipped_by_hand(root: Path, text_edit=lambda t: t) -> Path:
    """A change stamped `stage: shipped` and committed in its worktree without `sdlc.py ship`, its
    intent passed through `text_edit` first: what a model writing the steps by hand leaves."""
    folder = _open(root, "thing")
    intent = folder / "intent.md"
    text = intent.read_text().replace("impact:\n", "impact: none\n", 1)
    intent.write_text(text_edit(text.replace("stage: plan", "stage: shipped")))
    tree = sdlc.checkout_of(folder)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "ship by hand")
    return folder


def test_close_refuses_an_incomplete_change_before_merging(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    folder = _shipped_by_hand(root, lambda t: t.replace("origin: self\n", ""))
    main_before = _git(root, "rev-parse", "main")
    code, out = _close(root, capsys, "001")
    assert code == 1, out
    assert out["refusals"] == [
        f"{folder.name}/intent.md: origin: missing. /sdlc:intent Step 1 — Interview (Where it "
        "came from) supplies it"
    ]
    assert out["done"] == [] and _git(root, "rev-parse", "main") == main_before
    assert (folder / "intent.md").is_file()


def test_close_refuses_a_held_entry_with_a_gap(tmp_path, gh, capsys) -> None:
    """Close files what `entries.md` holds into the register: a bug there with no `Severity:` is
    refused before the merge, as `inbox-commit` refuses it."""
    root = _repo(tmp_path)
    folder = _open(root, "thing")
    (folder / sdlc.ENTRIES).write_text("## [2026-10-02-1] [bug] It breaks\n\nIt broke.\n")
    intent = folder / "intent.md"
    text = intent.read_text().replace("impact:\n", "impact: none\n", 1)
    intent.write_text(text.replace("stage: plan", "stage: shipped"))
    tree = sdlc.checkout_of(folder)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "ship by hand")
    code, out = _close(root, capsys, "001")
    assert code == 1, out
    assert out["refusals"] == [
        "entries.md: 2026-10-02-1 has no `Severity:` line: /sdlc:bug Step 3 — Draft and show it "
        "(Severity:) writes it"
    ]


def test_a_close_resumed_after_its_merge_is_never_refused_on_its_artifacts(
    tmp_path, gh, capsys
) -> None:
    """What is merged is on the base branch already: a rerun after the merge finishes, whatever
    the intent lacks, rather than stranding a half-done close."""
    root = _repo(tmp_path)
    folder = _shipped_by_hand(root, lambda t: t.replace("origin: self\n", ""))
    _git(root, "merge", "-q", "--ff-only", folder.name)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert "merge" in out["done"] and not _on_main(root, folder.name)


def test_a_dropped_change_closes_whatever_its_intent_lacks(tmp_path, gh, capsys) -> None:
    """A dropped change lands nothing, so its scaffold intent is never checked."""
    root = _repo(tmp_path)
    assert sdlc.cmd_new(root, "thing", 1, "The thing", worktree=True) == 0
    folder = next((root / ".claude" / "worktrees").glob("*-thing/.sdlc/work/*-thing"))
    intent = folder / "intent.md"
    assert "<What's wrong" in intent.read_text(), "still the scaffold"
    intent.write_text(intent.read_text() + "\n## Dropped\n\nNot needed.\n")
    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert _git(root, "log", "-1", "--format=%s", "main").startswith("Drop ")


def _parents(root: Path, ref: str) -> list[str]:
    return _git(root, "log", "-1", "--format=%P", ref).split()


def test_a_dropped_change_is_recorded_on_main_and_its_issue_closed_not_planned(
    tmp_path, gh, capsys
) -> None:
    root = _repo(tmp_path)
    name = _dropped(root, extra=BIG)
    tree = root / ".claude" / "worktrees" / name
    before, tip = _git(root, "rev-parse", "main"), _git(root, "rev-parse", name)
    assert sdlc.ready_to_close(root)[0]["kind"] == "dropped"
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert out["kind"] == "dropped"
    assert out["done"] == [
        "verify",
        "measure",
        "archive",
        "record",
        "remove worktree",
        "delete branch",
    ]
    assert _git(root, "log", "-1", "--format=%s", "main") == f"Drop {name}"
    assert _parents(root, "main") == [before, tip]
    changed = _git(root, "diff", "--name-only", "main^1", "main").split()
    assert set(changed) <= {".sdlc/last-id"}, changed
    body = _git(root, "log", "-1", "--format=%b", "main")
    assert "The drafts it reopens are gone." in body and "More." not in body
    assert "Dropped at build" in body
    assert "Closes" not in body, "nothing lands, so no push closes its issue"
    assert "closes" not in out["archive"] and "closed_because" not in out["archive"]
    # What measure found, as close writes it on a `Close` commit: here, no transcripts at all.
    measured = sdlc.metrics.parse_trailers(body)
    assert measured and measured["coverage"].startswith("none")
    assert out["measure"]["trailers"] and body.endswith(out["measure"]["trailers"][-1])
    [issue] = gh()["issues"]
    assert issue["state"] == "CLOSED" and issue["reason"] == "not planned"
    assert len(issue["comments"]) == 2 and issue["url"] in body
    assert not tree.exists() and _git(root, "branch", "--list", name) == ""
    _git(root, "merge-base", "--is-ancestor", tip, "main")  # still reachable: raises if not
    assert not _on_main(root, name)
    intent = _git(root, "show", f"main^2:.sdlc/work/{name}/intent.md")
    assert "stage: dropped" in intent and "dropped_at: build" in intent


def test_a_change_dropped_at_intent_is_committed_and_recorded_too(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    name = _dropped(root, at="plan")
    assert _git(root, "log", "-1", "--format=%s", name) == f"Record why {name} was dropped"
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert "Dropped at plan" in _git(root, "log", "-1", "--format=%b", "main")


def test_dropping_a_change_set_to_dropped_by_hand_finds_how_far_it_got(tmp_path, gh) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    tree = sdlc.checkout_of(folder)
    intent = folder / "intent.md"
    intent.write_text(intent.read_text().replace("stage: plan\n", "stage: test\n", 1))
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "work")
    intent.write_text(
        intent.read_text().replace("stage: test\n", "stage: dropped\n", 1) + "\n## Dropped\n\nNo.\n"
    )
    assert sdlc.cmd_drop(tree, None) == 0
    assert "dropped_at: test" in intent.read_text()


def test_drop_refuses_without_a_reason_or_with_other_work_uncommitted(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    tree = sdlc.checkout_of(folder)
    (tree / "half-done.py").write_text("x = 1\n", encoding="utf-8")
    capsys.readouterr()
    assert sdlc.cmd_drop(tree, None) == 1
    refusals = json.loads(capsys.readouterr().out)["refusals"]
    assert any("## Dropped" in r for r in refusals)
    assert any("half-done.py" in r for r in refusals)
    assert "stage: plan" in (folder / "intent.md").read_text(), "nothing stamped"


def test_a_dropped_change_already_on_main_is_refused(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    name = _dropped(root)
    _git(root, "merge", "--ff-only", "-q", name)
    before = _git(root, "rev-parse", "main")
    code, out = _close(root, capsys, "001")
    assert code == 1 and any("it landed" in r for r in out["refusals"]), out
    assert _git(root, "rev-parse", "main") == before and not gh()["issues"][0]["reason"]


def test_a_dropped_change_whose_issue_sync_closed_still_gets_every_artifact(
    tmp_path, gh, capsys
) -> None:
    """Sync closes a dropped change's issue as not planned, without the overflow comments: that
    isn't archived, so close posts them rather than taking the closed issue as done."""
    root = _repo(tmp_path)
    _dropped(root, extra=BIG)
    assert _sync(root, capsys, "001")[0] == 0
    assert gh()["issues"][0]["state"] == "CLOSED" and gh()["issues"][0]["comments"] == []
    # Two comments from people: as many as the artifacts to post, and standing in for neither.
    state = gh()
    state["issues"][0]["comments"] = [{"body": "Agreed, drop it."}, {"body": "Noted."}]
    _put(state)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    [issue] = gh()["issues"]
    firsts = [c["body"].split("\n", 1)[0] for c in issue["comments"][2:]]
    assert firsts == ["<!-- sdlc:001-thing:plan.md -->", "<!-- sdlc:001-thing:notes.md -->"]
    assert issue["reason"] == "not planned"
    closes = [c for c in gh()["calls"] if c[:2] == ["issue", "close"]]
    assert len(closes) == 1, "an issue already closed isn't closed again"


def test_a_failed_drop_record_leaves_main_clean_and_a_rerun_finishes(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    name = _dropped(root)
    before = _git(root, "rev-parse", "main")
    hook = Path(_git(root, "rev-parse", "--absolute-git-dir")) / "hooks" / "pre-commit"
    hook.parent.mkdir(exist_ok=True)
    hook.write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)
    code, out = _close(root, capsys, "001")
    assert code == 1 and out["skipped"][0] == "record", out
    assert _git(root, "rev-parse", "main") == before
    assert _git(root, "status", "--porcelain") == ""
    calls = len(gh()["calls"])
    hook.unlink()
    code, out = _close(root, capsys, "001")
    assert code == 0 and _git(root, "log", "-1", "--format=%s", "main") == f"Drop {name}", out
    later = [c[:2] for c in gh()["calls"][calls:]]
    assert ["issue", "edit"] not in later and ["issue", "close"] not in later


def test_a_rerun_after_the_record_skips_it(tmp_path, gh, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    name = _dropped(root)
    tree = root / ".claude" / "worktrees" / name
    monkeypatch.chdir(tree)  # inside the worktree: close records, then keeps it
    code, out = _close(root, capsys, "001")
    assert code == 3 and out["done"] == ["verify", "measure", "archive", "record"], out
    drop = _git(root, "rev-parse", "main")
    monkeypatch.chdir(root)
    code, out = _close(root, capsys, "001")
    assert code == 0 and _git(root, "rev-parse", "main") == drop, out


# ---------------------------------------------------------------- numbered locally


def test_target_none_still_removes_the_folder(tmp_path, gh, capsys) -> None:
    """History is the copy: the change's commit on main holds the folder close removes."""
    root = _repo(tmp_path, github=False)
    name = _shipped(root)
    assert name == "001-thing", "no GitHub numbering without the GitHub archive"
    code, out = _close(root, capsys, "001")
    assert code == 0 and out["archive"]["kept_because"] == "archive.target is none", out
    assert "archive" not in out["done"] and gh()["calls"] == []
    assert not _on_main(root, name)
    assert "stage: shipped" in _git(root, "show", f"main~1:.sdlc/work/{name}/intent.md")


def test_a_host_command_archives_and_says_where(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path, github=False)
    store = tmp_path / "store"
    store.mkdir()
    command = f"cp -R {{dir}} {store}/{{id}} && echo {store}/{{id}}"
    _config(root, f'[archive]\ntarget = "command"\ncommand = "{command}"\n')
    name = _shipped(root)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert out["archive"]["location"] == f"{store}/001"
    assert (store / "001" / "intent.md").is_file()
    assert not _on_main(root, name)
    assert "Closes" not in _git(root, "log", "-1", "--format=%B", "main")


@pytest.mark.parametrize(
    "command, needle",
    [("exit 3", "exited 3"), ("true", "printed nowhere")],
)
def test_a_host_command_that_fails_or_says_nothing_keeps_the_folder(
    tmp_path, gh, capsys, command: str, needle: str
) -> None:
    root = _repo(tmp_path, github=False)
    _config(root, f'[archive]\ntarget = "command"\ncommand = "{command}"\n')
    name = _shipped(root)
    code, out = _close(root, capsys, "001")
    assert code == 1 and any(needle in r for r in out["refusals"]) and _on_main(root, name)


def test_target_command_without_a_command_is_a_refusal(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path, github=False)
    _config(root, '[archive]\ntarget = "command"\n')
    _shipped(root)
    main = _git(root, "rev-parse", "main")
    code, out = _close(root, capsys, "001")
    assert code == 1 and any("no command" in r for r in out["refusals"])
    assert out["done"] == [] and _git(root, "rev-parse", "main") == main


def test_config_says_whether_close_can_archive_and_who_numbers(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path, github=False)
    capsys.readouterr()
    sdlc.cmd_config(root)
    out = json.loads(capsys.readouterr().out)
    assert out["archive"]["target"] == "none" and out["archive"]["ids_from"] == "local"
    _config(root, '[archive]\ntarget = "github"\n')
    sdlc.cmd_config(root)
    out = json.loads(capsys.readouterr().out)
    assert out["archive"]["unavailable"] == "no remote on github.com"
    assert out["archive"]["ids_from"] == "github"


def test_last_id_lives_in_sdlc_and_survives_deleting_work(tmp_path, gh) -> None:
    """The counter is `.sdlc/last-id`, outside `.sdlc/work/`, so deleting the work folder leaves
    it as it was (310: the test read `next_id()` alone, which an open worktree answers too)."""
    root = _repo(tmp_path, github=False)
    tree = sdlc.checkout_of(_open(root, "first"))
    assert (_state_dir(tree) / "last-id").read_text(encoding="utf-8") == "001\n"
    shutil.rmtree(tree / ".sdlc" / "work")
    assert (_state_dir(tree) / "last-id").read_text(encoding="utf-8") == "001\n"
    assert sdlc.next_id(root) == "002"


def test_two_open_changes_each_take_an_issue(tmp_path, gh, monkeypatch) -> None:
    """The first change hasn't merged when the second opens: both are numbered by GitHub."""
    monkeypatch.setenv("FAKE_GH_START", "41")
    root = _repo(tmp_path)
    assert sdlc.cmd_new(root, "first", 1, None, worktree=True) == 0
    assert sdlc.cmd_new(root, "second", 1, None, worktree=True) == 0
    assert [i["number"] for i in gh()["issues"]] == [42, 43]
    assert (
        root / ".claude" / "worktrees" / "043-second" / ".sdlc" / "work" / "043-second"
    ).is_dir()


def test_a_missing_counter_carries_on_from_the_closes_in_history(tmp_path) -> None:
    """Its work/ is empty and it has no counter: only history knows 012 was used."""
    root = _repo(tmp_path, github=False)
    _config(root, '[archive]\ntarget = "none"\n')
    for subject in ("Close 003-old", "Drop 012-gone", "Close 9-not-a-change"):
        _git(root, "commit", "-q", "--allow-empty", "-m", subject)
    assert sdlc.next_id(root) == "013"


# ---------------------------------------------------------------- the issue while it is open


def _put(state: dict) -> None:
    Path(os.environ["FAKE_GH_STATE"]).write_text(json.dumps(state))


def _set(folder: Path, old: str, new: str) -> None:
    intent = folder / "intent.md"
    intent.write_text(intent.read_text().replace(old, new, 1))


def _sync(root: Path, capsys, ident: str) -> tuple[int, dict]:
    capsys.readouterr()
    code = sdlc.cmd_sync(root, ident)
    return code, json.loads(capsys.readouterr().out)


def test_tier_zero_never_reaches_github(tmp_path, gh, monkeypatch) -> None:
    """Tier 0 gets no folder: `new --tier` takes 1 or 2 alone, so a Tier 0 is refused before any
    command runs, and nothing reaches the tracker."""
    root = _repo(tmp_path)
    monkeypatch.chdir(root)
    monkeypatch.setattr(sys, "argv", ["sdlc.py", "new", "typo", "--tier", "0"])
    with pytest.raises(SystemExit):
        sdlc.main()
    assert gh()["calls"] == [] and not (root / ".claude" / "worktrees").exists()


def test_sync_labels_a_spike_like_any_other_stage(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    _set(folder, "stage: plan\n", "stage: spike\n")
    code, out = _sync(root, capsys, "001")
    assert code == 0, out
    names = {lb["name"] for lb in gh()["issues"][0]["labels"]}
    assert "stage: spike" in names and "stage: plan" not in names


def test_sync_renders_the_issue_and_swaps_only_its_own_labels(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    state = gh()
    state["issues"][0]["labels"].append({"name": "impact: high"})  # the host's own, not ours
    _put(state)
    _set(folder, "stage: plan\n", "stage: design\n")
    code, out = _sync(root, capsys, "001")
    assert code == 0, out
    [issue] = gh()["issues"]
    names = {lb["name"] for lb in issue["labels"]}
    assert names == {"sdlc", "tier: 1", "stage: design", "impact: high"}
    assert "<!-- sdlc:001-thing -->" in issue["body"] and "<b>intent.md</b>" in issue["body"]
    assert out["done"][0] == "body" and "unlabel stage: plan" in out["done"]
    assert issue["state"] == "OPEN"


def test_sync_takes_off_the_impact_major_label_it_once_set(tmp_path, gh, capsys) -> None:
    """546 R5: a change whose `impact: major` now reads `breaking` carries that label alone, and a
    host's own `impact: high` stays."""
    root = _repo(tmp_path)
    folder = _open(root)
    state = gh()
    state["issues"][0]["labels"] += [{"name": "impact: major"}, {"name": "impact: high"}]
    _put(state)
    _set(folder, "impact:\n", "impact: major\n")
    code, out = _sync(root, capsys, "001")
    assert code == 0, out
    names = {lb["name"] for lb in gh()["issues"][0]["labels"] if lb["name"].startswith("impact")}
    assert names == {"impact: breaking", "impact: high"}


def test_sync_retitles_the_issue_after_the_intent_is_retitled(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    assert gh()["issues"][0]["title"] == "The thing"
    _set(folder, "# 001 — The thing\n", "# 001 — A better name\n")
    code, out = _sync(root, capsys, "001")
    assert code == 0, out
    assert gh()["issues"][0]["title"] == "A better name" and "title" in out["done"]


def test_sync_leaves_a_matching_title_alone(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _open(root)
    code, out = _sync(root, capsys, "001")
    assert code == 0 and "title" not in out["done"], out
    edits = [c for c in gh()["calls"] if c[:2] == ["issue", "edit"]]
    assert edits and not [c for c in edits if "--title" in c]


def test_a_refused_title_edit_is_an_error_and_keeps_the_body(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    _set(folder, "# 001 — The thing\n", "# 001 — A better name\n")
    monkeypatch.setenv("FAKE_GH_FAIL_FLAG", "--title")
    code, out = _sync(root, capsys, "001")
    assert code == 1 and "--title failed" in out["error"], out
    [issue] = gh()["issues"]
    assert issue["title"] == "The thing" and "<b>intent.md</b>" in issue["body"]
    assert out["done"] == ["body"]


def test_sync_links_dependencies_and_unlinks_only_changes(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _open(root, "first")
    _open(root, "second")
    mine = _open(root, "third")
    state = gh()
    bug = {"number": 9, "title": "A bug", "state": "OPEN", "labels": [], "body": "it broke"}
    state["issues"].append({**bug, "url": "https://github.com/o/r/issues/9", "comments": []})
    state["issues"][2]["blockedBy"] = [2, 9]  # a stale link to a change, and a person's own
    _put(state)
    _set(mine, "depends_on:\n", "depends_on: [001, 044]\n")
    code, out = _sync(root, capsys, "003")
    assert code == 0, out
    assert sorted(gh()["issues"][2]["blockedBy"]) == [1, 9]
    assert "blocked by #1" in out["done"] and "no longer blocked by #2" in out["done"]
    assert out["skipped"] == ["depends_on 044: no issue for it yet"]


def test_sync_with_nothing_to_sync_says_why_and_succeeds(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _config(root, '[archive]\ntarget = "none"\n')
    _open(root)
    code, out = _sync(root, capsys, "001")
    assert code == 0 and "archive.target is none" in out["nothing to sync"]
    _config(root, '[archive]\ntarget = "command"\ncommand = "echo x"\n')
    code, out = _sync(root, capsys, "001")
    assert code == 0 and "at close only" in out["nothing to sync"]
    assert not [c for c in gh()["calls"] if c[:2] == ["issue", "edit"]]


def test_a_failed_sync_exits_1_and_leaves_the_folder(tmp_path, gh, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    before = {p.name: p.read_text() for p in folder.iterdir()}
    monkeypatch.setenv("FAKE_GH_FAIL", "edit")
    code, out = _sync(root, capsys, "001")
    assert code == 1 and "edit failed" in out["error"]
    assert {p.name: p.read_text() for p in folder.iterdir()} == before


def test_a_dropped_change_closes_its_issue_as_not_planned(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    _set(folder, "stage: plan\n", "stage: dropped\n")
    code, out = _sync(root, capsys, "001")
    assert code == 0, out
    [issue] = gh()["issues"]
    assert issue["state"] == "CLOSED" and issue["reason"] == "not planned"
    assert {"name": "stage: dropped"} in issue["labels"]


# ---------------------------------------------------------------- the project doc's fields

PROJECT_DOC = """---
milestone: tracker
project: [Roadmap, Ops]
assignees: tracker
---

# How changes are tracked here
"""
FIELD_FLAGS = {
    "--milestone", "--remove-milestone", "--add-project", "--remove-project",
    "--add-assignee", "--remove-assignee",
}  # fmt: skip


def _with_project(root: Path, text: str = PROJECT_DOC) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "PROJECT.md").write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "project doc")


def _field_edits(gh) -> list[list[str]]:
    return [c for c in gh()["calls"] if c[:2] == ["issue", "edit"] and FIELD_FLAGS & set(c)]


def test_without_a_project_doc_no_field_is_read_or_set(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    _set(folder, "stage: plan\n", "stage: design\n")
    code, out = _sync(root, capsys, "001")
    assert code == 0, out
    assert _field_edits(gh) == []
    views = [c[c.index("--json") + 1] for c in gh()["calls"] if c[:2] == ["issue", "view"]]
    assert not any("milestone" in fields for fields in views), "a field that's off isn't read"
    assert gh()["issues"][0]["assignees"] == ["@me"]


def test_lookups_list_what_github_has(tmp_path, gh, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    _with_project(root)
    state = gh()
    state.update(milestones=["1.10", "Q4 2026"], assignees=["ana", "bo"], projects=["Roadmap"])
    _put(state)
    capsys.readouterr()
    assert sdlc.cmd_lookup(root, []) == 0
    fields = json.loads(capsys.readouterr().out)["fields"]
    assert fields["milestone"] == {
        "lookup": "tracker",
        "values": ["1.10", "Q4 2026"],
        "error": None,
    }
    assert fields["assignees"]["values"] == ["ana", "bo"]
    assert fields["project"] == {"lookup": "list", "values": ["Roadmap", "Ops"], "error": None}

    _with_project(root, PROJECT_DOC.replace("project: [Roadmap, Ops]", "project: tracker"))
    assert sdlc.cmd_lookup(root, ["project"]) == 0
    assert json.loads(capsys.readouterr().out)["fields"]["project"]["values"] == ["Roadmap"]
    monkeypatch.setenv("FAKE_GH_FAIL", "project")
    assert sdlc.cmd_lookup(root, ["project"]) == 0, "a field's error isn't the command's"
    row = json.loads(capsys.readouterr().out)["fields"]["project"]
    assert row["values"] == [] and "gh auth refresh -s read:project" in row["error"]


def test_enabled_fields_are_mirrored_exactly(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _with_project(root)
    folder = _open(root)
    _set(
        folder,
        "depends_on:\n",
        'depends_on:\nmilestone: "Q4 2026"\nproject: [Roadmap]\nassignees:\n  - ana\n  - bo\n',
    )
    code, out = _sync(root, capsys, "001")
    assert code == 0, out
    [issue] = gh()["issues"]
    assert issue["milestone"] == "Q4 2026" and issue["projects"] == ["Roadmap"]
    assert sorted(issue["assignees"]) == ["ana", "bo"], "the intent's people replace @me"
    assert "milestone Q4 2026" in out["done"] and "assignees +ana +bo -@me" in out["done"]

    _set(folder, 'milestone: "Q4 2026"', 'milestone: "1.10"')
    _set(folder, "project: [Roadmap]", "project: []")
    _set(folder, "  - bo\n", "")
    code, out = _sync(root, capsys, "001")
    [issue] = gh()["issues"]
    assert (
        issue["milestone"] == "1.10" and issue["projects"] == [] and issue["assignees"] == ["ana"]
    )

    _set(folder, 'milestone: "1.10"', "milestone:")
    code, out = _sync(root, capsys, "001")
    assert gh()["issues"][0]["milestone"] is None and "no milestone" in out["done"]
    before = len(_field_edits(gh))
    code, out = _sync(root, capsys, "001")
    assert len(_field_edits(gh)) == before, "nothing differs, so nothing is edited"


def test_a_field_github_refuses_is_skipped_and_the_rest_land(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    root = _repo(tmp_path)
    _with_project(root)
    folder = _open(root)
    _set(folder, "depends_on:\n", 'depends_on:\nmilestone: "Q4 2026"\nproject: [Roadmap]\n')
    _set(folder, "stage: plan\n", "stage: design\n")
    monkeypatch.setenv("FAKE_GH_FAIL_FLAG", "--add-project")
    code, out = _sync(root, capsys, "001")
    assert code == 0 and out["error"] is None, out
    [issue] = gh()["issues"]
    assert issue["milestone"] == "Q4 2026" and not issue.get("projects")
    assert {"name": "stage: design"} in issue["labels"]
    assert any(s.startswith("project:") and "scopes" in s for s in out["skipped"]), out

    _set(folder, "impact:\n", "impact: none\n")
    assert _ship_all(root, "001") == 0
    tree = sdlc.checkout_of(folder)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "ship 001-thing")
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    landed = {"name": "landed"} in gh()["issues"][0]["labels"]
    assert landed, "a refused field never stops the archive"


# Intake: issues people filed, recorded by triage, attached to a change by its `closes:` line and
# closed when it lands.


def _filed(gh, n: int, labels: tuple[str, ...] = (), author: str = "ana", parent=None) -> None:
    """Issue `n`, filed by someone who runs no session, put straight into the fake's state."""
    state = gh()
    state["issues"].append(
        {
            "number": n, "title": f"Report {n}", "url": f"https://github.com/o/r/issues/{n}",
            "state": "OPEN", "labels": [{"name": x} for x in labels], "body": "It broke.",
            "comments": [], "reason": None, "assignees": [], "blockedBy": [], "author": author,
            "parent": parent,
        }
    )  # fmt: skip
    Path(os.environ["FAKE_GH_STATE"]).write_text(json.dumps(state), encoding="utf-8")


def _issue(gh, n: int) -> dict:
    return next(i for i in gh()["issues"] if i["number"] == n)


def _github(root: Path):
    return sdlc.tracker(root, sdlc.load_config(root)[0])


def test_mark_comments_once_labels_and_sets_the_parent(tmp_path, gh) -> None:
    root = _repo(tmp_path)
    _filed(gh, 50)
    _filed(gh, 51)
    for _ in range(2):
        assert (
            _github(root).mark(51, "Filed with #50.", "<!-- sdlc:intake:x -->", parent=50) is None
        )
    issue = _issue(gh, 51)
    assert [c["body"] for c in issue["comments"]] == ["<!-- sdlc:intake:x -->\nFiled with #50."]
    assert {"name": "triaged"} in issue["labels"] and issue["parent"] == 50
    edits = [c for c in gh()["calls"] if c[:3] == ["issue", "edit", "51"]]
    assert len(edits) == 2, "one label edit and one parent edit, never again on a rerun"


def test_mark_with_close_closes_an_open_issue_once(tmp_path, gh) -> None:
    root = _repo(tmp_path)
    _filed(gh, 50, labels=("needs-info",))
    for _ in range(2):
        assert _github(root).mark(50, "Already resolved.", "<!-- m -->", close="completed") is None
    issue = _issue(gh, 50)
    assert issue["state"] == "CLOSED" and issue["reason"] == "completed"
    assert {"name": "needs-info"} not in issue["labels"]
    assert len([c for c in gh()["calls"] if c[:2] == ["issue", "close"]]) == 1


def test_unmark_sends_an_issue_back_to_triage(tmp_path, gh) -> None:
    root = _repo(tmp_path)
    _filed(gh, 50, labels=("triaged",), parent=7)
    for _ in range(2):
        assert _github(root).unmark(50, "Dropped.", "<!-- d -->") is None
    issue = _issue(gh, 50)
    assert {"name": "triaged"} not in issue["labels"] and issue["parent"] is None
    assert len(issue["comments"]) == 1


def test_sync_makes_the_change_s_issue_the_parent_of_each_issue_it_closes(
    tmp_path, gh, capsys
) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    _filed(gh, 50, labels=("triaged",), parent=40)
    _filed(gh, 51)
    _filed(gh, 52, parent=1)  # a sub-issue a person added by hand
    _set(folder, "depends_on:\n", "depends_on:\ncloses: [50, 51]\n")
    code, out = _sync(root, capsys, "001")
    assert code == 0, out
    assert _issue(gh, 50)["parent"] == 1 and _issue(gh, 51)["parent"] == 1
    assert "sub-issue #50" in out["done"] and "sub-issue #51" in out["done"]
    _set(folder, "closes: [50, 51]\n", "closes: []\n")
    code, out = _sync(root, capsys, "001")
    assert code == 0, out
    assert _issue(gh, 50)["parent"] is None, "a triaged issue that left the line lets go"
    assert _issue(gh, 51)["parent"] is None, "so does one the line had marked"
    assert _issue(gh, 52)["parent"] == 1, "a sub-issue triage didn't record stays"


def test_sync_tells_each_issue_the_change_closes_once(tmp_path, gh, capsys) -> None:
    """Its filer hears the change took it on at intent's sync, not at the next marking."""
    root = _repo(tmp_path)
    folder = _open(root)
    _filed(gh, 50)
    _filed(gh, 60)  # recorded by nothing this change says
    _set(folder, "depends_on:\n", "depends_on:\ncloses: [50]\n")
    for _ in range(2):
        code, out = _sync(root, capsys, "001")
        assert code == 0, out
    assert [c["body"] for c in _issue(gh, 50)["comments"]] == [
        "<!-- sdlc:intake:001-thing -->\nTaken on by #1 (001-thing); follow #1 for progress."
    ]
    assert {"name": "triaged"} in _issue(gh, 50)["labels"]
    assert _issue(gh, 60)["comments"] == []


def test_sync_sends_an_issue_that_left_the_closes_line_back_to_triage(tmp_path, gh, capsys) -> None:
    """116 R1: the record withdrawn, core calls the tracker's `unmark()`: only on an issue this
    change marked, that nothing else the repo holds records."""
    root = _repo(tmp_path)
    folder = _open(root)
    for n in (50, 51, 52):
        _filed(gh, n)
    _filed(gh, 60, labels=("triaged",))  # labelled by a person, recorded by nothing
    _set(folder, "depends_on:\n", "depends_on:\ncloses: [50, 51, 52]\n")
    code, out = _sync(root, capsys, "001")
    assert code == 0, out
    assert all({"name": "triaged"} in _issue(gh, n)["labels"] for n in (50, 51, 52))
    _register(root, "## [2026-10-26-1] [idea] Keep drafts\n\nx\n\nIssue: #52\n")
    _set(folder, "closes: [50, 51, 52]\n", "closes: [51]\n")
    code, out = _sync(root, capsys, "001")
    assert code == 0 and "#50: back to triage" in out["done"], out
    code, out = _sync(root, capsys, "001")
    assert code == 0 and not any("triage" in d for d in out["done"]), out
    gone = _issue(gh, 50)
    assert {"name": "triaged"} not in gone["labels"] and gone["parent"] is None
    assert [c["body"] for c in gone["comments"]][1:] == [
        "<!-- sdlc:withdrawn:001-thing -->\n"
        "001-thing no longer takes this issue on; it is open for triage again."
    ], "one comment, however often sync runs"
    assert {"name": "triaged"} in _issue(gh, 51)["labels"], "still on the line"
    assert {"name": "triaged"} in _issue(gh, 52)["labels"], "an entry records it now"
    assert {"name": "triaged"} in _issue(gh, 60)["labels"], "a person's label stays"
    assert _issue(gh, 60)["comments"] == []


def _shipped_closing(root: Path, closes: str) -> str:
    folder = _open(root)
    _set(folder, "impact:\n", "impact: none\n")
    _set(folder, "depends_on:\n", f"depends_on:\ncloses: [{closes}]\n")
    assert _ship_all(root, "001") == 0
    tree = sdlc.checkout_of(folder)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "ship 001-thing")
    return folder.name


def test_close_says_closes_for_each_issue_the_change_closes(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _shipped_closing(root, "50, 51")
    _filed(gh, 50)
    _filed(gh, 51)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert out["archive"]["closes"] == "Closes #1\nCloses #50\nCloses #51"
    body = _git(root, "log", "-1", "--format=%b", "main")
    assert "\nCloses #1\nCloses #50\nCloses #51\n" in body
    assert _issue(gh, 50)["state"] == "OPEN", "the push closes it, not close"


def test_where_no_push_closes_them_close_closes_each_itself(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    root = _repo(tmp_path)
    monkeypatch.setenv("FAKE_GH_DEFAULT", "release")
    _shipped_closing(root, "50, 99")
    _filed(gh, 50)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    issue = _issue(gh, 50)
    assert issue["state"] == "CLOSED" and issue["reason"] == "completed"
    assert issue["comments"][-1]["body"] == "Fixed by 001-thing."
    assert out["archive"]["closes_errors"] == ["#99: gh issue view failed on #99"]
    assert "Closes #50" not in _git(root, "log", "-1", "--format=%b", "main")


def test_a_dropped_change_sends_the_issues_it_would_close_back_to_triage(
    tmp_path, gh, capsys
) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    _set(folder, "depends_on:\n", "depends_on:\ncloses: [50]\n")
    _git(sdlc.checkout_of(folder), "add", "-A")
    _git(sdlc.checkout_of(folder), "commit", "-q", "-m", "closes 50")
    _filed(gh, 50, labels=("triaged",), parent=1)
    intent = folder / "intent.md"
    intent.write_text(intent.read_text() + "\n## Dropped\n\nNot needed.\n")
    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    issue = _issue(gh, 50)
    assert issue["state"] == "OPEN" and issue["parent"] is None
    assert {"name": "triaged"} not in issue["labels"]
    assert issue["comments"][-1]["body"].endswith(
        "001-thing was dropped; this issue is open for triage again."
    )


def _register(root: Path, text: str, commit: bool = True) -> None:
    """.sdlc/work/inbox.md on main holding these entries, committed unless `commit` is False."""
    (root / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(f"# Inbox\n\n{text}", encoding="utf-8")
    if commit:
        _git(root, "add", ".sdlc/work/inbox.md")
        _git(root, "commit", "-q", "-m", "File entries")


def _json(capsys, call) -> tuple[int, dict]:
    """Run `call` and read the JSON it printed, and nothing printed before it."""
    capsys.readouterr()
    code = call()
    return code, json.loads(capsys.readouterr().out)


def test_intake_lists_only_what_no_one_has_recorded(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _open(root)
    _filed(gh, 50, labels=("triaged",))
    _filed(gh, 51, labels=("landed",))
    _filed(gh, 52)
    _filed(gh, 53)
    _register(root, "## [2026-10-26-1] [idea] Keep drafts\n\nx\n\nIssue: #53\n")
    capsys.readouterr()
    code, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    assert code == 0, out
    assert [(i["number"], i["filed"]) for i in out["issues"]] == [(52, None), (53, "2026-10-26-1")]
    assert out["issues"][0]["author"] == "ana" and out["issues"][0]["title"] == "Report 52"
    assert [c["id"] for c in out["open_changes"]] == ["001"]
    assert [d["number"] for d in out["dangling"]] == [50], "triaged with no record"


def test_intake_flags_an_issue_from_a_host(tmp_path, gh, capsys) -> None:
    """209 R12: an issue a host's `/sdlc:bug` filed upstream opens with its marker, and intake says
    so, for triage to write `Origin: host` on the entry it files from it."""
    root = _repo(tmp_path)
    _filed(gh, 52)
    _filed(gh, 53)
    _filed(gh, 54)
    state = gh()
    state["issues"][1]["body"] = "<!-- sdlc:host-bug:0123456789ab -->\nFiled from a host."
    # 235 R4: the marker counts only as the body's opening, never quoted further down.
    state["issues"][2]["body"] = "Seen here:\n<!-- sdlc:host-bug:0123456789ab -->\nquoted."
    Path(os.environ["FAKE_GH_STATE"]).write_text(json.dumps(state), encoding="utf-8")
    code, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    assert code == 0, out
    assert [(i["number"], i["from_host"]) for i in out["issues"]] == [
        (52, False),
        (53, True),
        (54, False),
    ]


def test_trailer_builders_swallow_only_git_and_read_failures(tmp_path, monkeypatch) -> None:
    """235 R2: `fix_trailers()` and `origin_trailer()` give `[]` when git can't run or prints a
    blob that isn't UTF-8, so a close never fails on them, and let a coding error raise."""
    root = _repo(tmp_path)

    def raising(error: BaseException):
        def stand_in(*args, **kwargs):
            raise error

        return stand_in

    undecodable = UnicodeDecodeError("utf-8", b"\xff", 0, 1, "invalid start byte")
    for error in (OSError("no git"), undecodable):
        monkeypatch.setattr(sdlc, "_git", raising(error))
        assert sdlc.closing.fix_trailers(root, "001-x") == []
        assert sdlc.closing.origin_trailer(root, "001-x") == []
    monkeypatch.setattr(sdlc, "_git", raising(TypeError("a coding error")))
    with pytest.raises(TypeError):
        sdlc.closing.fix_trailers(root, "001-x")
    with pytest.raises(TypeError):
        sdlc.closing.origin_trailer(root, "001-x")


def test_intake_never_says_nothing_waits_when_it_can_t_read_the_unpushed_commits(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    """With the unpushed commits unread, no dangling issue is said not to wait on the push: each
    says `waits_on_push: null`, and `dangling_unread` says why, so triage offers none."""
    root = _repo(tmp_path)
    _filed(gh, 50, labels=("triaged",))
    monkeypatch.setattr(sdlc, "unpushed_closes", lambda *a: None)
    code, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    assert code == 0 and [(d["number"], d["waits_on_push"]) for d in out["dangling"]] == [
        (50, None)
    ], out
    assert out["dangling_unread"] == "couldn't read the commits the base branch hasn't pushed"


def test_intake_with_no_tracker_reads_nothing(tmp_path, capsys) -> None:
    root = _repo(tmp_path, github=False)
    code, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    assert code == 0 and out["issues"] == [] and out["unavailable"] == "archive.target is none"


def test_mark_triaged_marks_what_main_has_committed_once(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    for n in (12, 15, 20):
        _filed(gh, n)
    _register(
        root,
        "## [2026-10-26-1] [bug] Drafts vanish\n\nx\n\nSeverity: high\nIssue: #12, #15\n\n"
        "## [2026-10-26-2] [idea] Not yet committed\n\nx\n\nIssue: #20\n",
        commit=False,
    )
    _git(root, "add", ".sdlc/work/inbox.md")
    _git(root, "commit", "-q", "-m", "File 2026-10-26-1")
    text = (root / ".sdlc" / "work" / "inbox.md").read_text()
    _git(root, "reset", "-q", "HEAD~1", "--soft")
    (root / ".sdlc" / "work" / "inbox.md").write_text(text.split("## [2026-10-26-2]")[0])
    _git(root, "add", ".sdlc/work/inbox.md")
    _git(root, "commit", "-q", "-m", "File 2026-10-26-1")
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        text
    )  # the second entry, written but uncommitted
    for _ in range(2):
        code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
        assert code == 0, out
    first, second, loose = _issue(gh, 12), _issue(gh, 15), _issue(gh, 20)
    assert [c["body"] for c in first["comments"]] == [
        "<!-- sdlc:intake:2026-10-26-1 -->\nFiled as 2026-10-26-1 ([bug]) in .sdlc/work/inbox.md."
    ]
    assert [c["body"] for c in second["comments"]] == [
        "<!-- sdlc:intake:2026-10-26-1 -->\n"
        "Filed with #12 as 2026-10-26-1; follow #12 for progress."
    ]
    assert second["parent"] == 12 and first["parent"] is None
    assert {"name": "triaged"} in first["labels"] and {"name": "triaged"} in second["labels"]
    assert loose["comments"] == [] and loose["labels"] == [], "an uncommitted entry waits"


def test_the_file_register_still_labels_triaged(tmp_path, gh, capsys) -> None:
    """585 R12: with the file register an entry's first issue is told as before: the comment
    naming the file, and the `triaged` label `mark()` adds."""
    root = _repo(tmp_path)
    _filed(gh, 12)
    _register(root, "## [2026-10-26-1] [bug] Drafts vanish\n\nx\n\nSeverity: high\nIssue: #12\n")
    assert sdlc.recorded_issues(root)[12].get("label", True) is True
    code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    assert code == 0, out
    issue = _issue(gh, 12)
    assert {"name": "triaged"} in issue["labels"], issue["labels"]
    assert [c["body"] for c in issue["comments"]] == [
        "<!-- sdlc:intake:2026-10-26-1 -->\nFiled as 2026-10-26-1 ([bug]) in .sdlc/work/inbox.md."
    ]


def test_marking_again_views_only_what_one_listing_can_t_settle(tmp_path, gh, capsys) -> None:
    """R8 (nit 2026-10-26-2): a rerun lists the open issues once with their labels and comments,
    and views none already marked; one with a parent is still viewed, since a listing can't show
    the parent it must have."""
    root = _repo(tmp_path)
    for n in (12, 15, 20, 60):
        _filed(gh, n)
    _register(
        root,
        "## [2026-10-26-1] [bug] Drafts vanish\n\nx\n\nSeverity: high\nIssue: #12, #15\n\n"
        "## [2026-10-26-2] [idea] Keep drafts\n\nx\n\nIssue: #20\n",
    )
    code, out = _json(capsys, lambda: sdlc.cmd_inbox_commit(root, triaged=["60=wontfix"],
                                                             whys=["60=Out of scope"]))  # fmt: skip
    assert code == 0, out

    def views_of_a_run() -> list[str]:
        before = len(gh()["calls"])
        code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
        assert code == 0, out
        return sorted(c[2] for c in gh()["calls"][before:] if c[:2] == ["issue", "view"])

    assert views_of_a_run() == ["12", "15", "20", "60"], "the first run views each issue it marks"
    # #12 asked for more detail since; #60's close failed, leaving it open with its marks set.
    state = gh()
    for i in state["issues"]:
        if i["number"] == 12:
            i["labels"].append({"name": "needs-info"})
        if i["number"] == 60:
            i["state"], i["reason"] = "OPEN", None
    Path(os.environ["FAKE_GH_STATE"]).write_text(json.dumps(state), encoding="utf-8")
    assert views_of_a_run() == ["12", "15", "60"], "#20 alone is settled by the listing"
    assert {"name": "needs-info"} not in _issue(gh, 12)["labels"]
    assert _issue(gh, 60)["state"] == "CLOSED" and _issue(gh, 15)["parent"] == 12
    assert views_of_a_run() == ["15"], "#15's parent is the one thing a listing can't confirm"


def test_a_full_pass_unmarks_an_issue_whose_record_was_withdrawn(tmp_path, gh, capsys) -> None:
    """128: an entry's `Issue:` line removed by hand, the next full pass sends the issue it marked
    back to triage, once. One a person labelled, with no marker of core's, stays `dangling`."""
    root = _repo(tmp_path)
    for n in (52, 53):
        _filed(gh, n)
    _filed(gh, 60, labels=("triaged",))  # labelled by a person, recorded by nothing
    _register(root, "## [2026-10-26-1] [idea] Keep drafts\n\nx\n\nIssue: #52, #53\n")
    code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    assert code == 0 and {"name": "triaged"} in _issue(gh, 52)["labels"], out
    _register(root, "## [2026-10-26-1] [idea] Keep drafts\n\nx\n\nIssue: #53\n")
    for _ in range(2):
        code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
        assert code == 0, out
    gone = _issue(gh, 52)
    assert {"name": "triaged"} not in gone["labels"]
    assert [c["body"] for c in gone["comments"]][1:] == [
        "<!-- sdlc:withdrawn:2026-10-26-1 -->\n"
        "2026-10-26-1 no longer records this issue; it is open for triage again."
    ], "one comment, however often the pass runs"
    assert {"name": "triaged"} in _issue(gh, 53)["labels"], "still recorded"
    assert {"name": "triaged"} in _issue(gh, 60)["labels"] and _issue(gh, 60)["comments"] == []
    _, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    assert [d["number"] for d in out["dangling"]] == [60], "a person's label stays dangling"
    assert [i["number"] for i in out["issues"]] == [52], "the withdrawn one is triaged again"
    # A person labels it `triaged` again by hand: core's last word on it was the withdrawal.
    state = gh()
    next(i for i in state["issues"] if i["number"] == 52)["labels"].append({"name": "triaged"})
    Path(os.environ["FAKE_GH_STATE"]).write_text(json.dumps(state), encoding="utf-8")
    code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    assert code == 0 and {"name": "triaged"} in _issue(gh, 52)["labels"], out


def test_a_full_pass_leaves_an_issue_an_unpushed_commit_closes(tmp_path, gh, capsys) -> None:
    """128: close's pass runs between its Close commit and the push: the issue the change closes
    has lost its record, and is left for the push to close. Once the base branch's tracking ref
    holds that commit, nothing unpushed closes it, and a pass sends it back to triage."""
    root = _repo(tmp_path)
    folder = _open(root)
    _filed(gh, 50)
    _set(folder, "depends_on:\n", "depends_on:\ncloses: [50]\n")
    code, out = _sync(root, capsys, "001")
    assert code == 0 and {"name": "triaged"} in _issue(gh, 50)["labels"], out
    _set(folder, "impact:\n", "impact: none\n")
    assert _ship_all(root, "001") == 0
    tree = sdlc.checkout_of(folder)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "ship 001-thing")
    code, out = _close(root, capsys, "001")
    assert code == 0 and "Closes #50" in _git(root, "log", "-1", "--format=%b", "main"), out
    assert {"name": "triaged"} in _issue(gh, 50)["labels"], "close's own pass leaves it"
    code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    assert code == 0 and {"name": "triaged"} in _issue(gh, 50)["labels"], "no tracking ref"
    _git(root, "update-ref", "refs/remotes/origin/main", "main")
    code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    assert code == 0 and "#50: back to triage" in out["done"], out
    assert {"name": "triaged"} not in _issue(gh, 50)["labels"]
    assert _issue(gh, 50)["comments"][-1]["body"] == (
        "<!-- sdlc:withdrawn:001-thing -->\n"
        "001-thing no longer takes this issue on; it is open for triage again."
    )


def test_intake_says_a_dangling_issue_an_unpushed_commit_closes_waits_on_the_push(
    tmp_path, gh, capsys
) -> None:
    """2026-11-18-12: a closed change's issue has lost its record until the push closes it, so
    intake flags it, and triage never offers it again; once pushed, it is dangling like any."""
    root = _repo(tmp_path)
    folder = _open(root)
    _filed(gh, 50)
    _set(folder, "depends_on:\n", "depends_on:\ncloses: [50]\n")
    code, out = _sync(root, capsys, "001")
    assert code == 0 and {"name": "triaged"} in _issue(gh, 50)["labels"], out
    _set(folder, "impact:\n", "impact: none\n")
    assert _ship_all(root, "001") == 0
    tree = sdlc.checkout_of(folder)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "ship 001-thing")
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    code, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    assert code == 0 and [(d["number"], d["waits_on_push"]) for d in out["dangling"]] == [
        (50, True)
    ], out
    _git(root, "update-ref", "refs/remotes/origin/main", "main")
    code, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    assert [(d["number"], d["waits_on_push"]) for d in out["dangling"]] == [(50, False)], out


def test_mark_triaged_points_an_attached_issue_at_its_change(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    _filed(gh, 50)
    _set(folder, "depends_on:\n", "depends_on:\ncloses: [50]\n")
    code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    assert code == 0, out
    issue = _issue(gh, 50)
    assert issue["parent"] == 1 and {"name": "triaged"} in issue["labels"]
    assert issue["comments"][0]["body"] == (
        "<!-- sdlc:intake:001-thing -->\nTaken on by #1 (001-thing); follow #1 for progress."
    )


def test_mark_triaged_refuses_a_worktree(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(sdlc.checkout_of(folder)))
    assert code == 1 and "not a worktree" in out["refusals"][0]


def test_a_crash_before_marking_is_finished_by_the_next_run(tmp_path, gh, capsys) -> None:
    """The register's commit is the record; the label comes after. A run that stopped between
    them shows the issue as filed, and mark-triaged alone finishes it."""
    root = _repo(tmp_path)
    _filed(gh, 52)
    _register(root, "## [2026-10-26-1] [idea] Keep drafts\n\nx\n\nIssue: #52\n")
    _, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    assert [(i["number"], i["filed"]) for i in out["issues"]] == [(52, "2026-10-26-1")]
    _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    _, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    assert out["issues"] == [] and out["dangling"] == []


def test_a_crash_before_the_register_s_commit_says_it_needs_committing(
    tmp_path, gh, capsys
) -> None:
    """An entry written but not committed is a record mark-triaged won't act on, so intake says
    so, and the commit then lets the marking finish it."""
    root = _repo(tmp_path)
    _register(root, "")
    _filed(gh, 52)
    _register(root, "## [2026-10-26-1] [idea] Keep drafts\n\nx\n\nIssue: #52\n", commit=False)
    _, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    [issue] = out["issues"]
    assert issue["filed"] == "2026-10-26-1" and issue["uncommitted"] is True
    _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    assert _issue(gh, 52)["labels"] == [], "an uncommitted entry is never marked"
    code, out = _json(capsys, lambda: sdlc.cmd_inbox_commit(root))
    assert code == 0, out
    _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
    _, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    assert out["issues"] == [] and {"name": "triaged"} in _issue(gh, 52)["labels"]


def test_a_verdict_is_committed_then_closes_its_issue_once(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _register(root, "")
    for n in (60, 61, 62):
        _filed(gh, n)
    code, out = _json(
        capsys,
        lambda: sdlc.cmd_inbox_commit(
            root,
            triaged=["60=resolved:019-status-next", "61=wontfix", "62=duplicate:#60"],
            whys=["61=Out of scope for the plugin", "62=Same report as #60"],
        ),
    )
    assert code == 0, out
    assert out["commit"] == "Triage #60, #61, #62" and out["triaged"] == [60, 61, 62]
    body = _git(root, "log", "-1", "--format=%B")
    assert "Why #61: Out of scope for the plugin" in body
    assert "Sdlc-Triaged: #60 verdict=resolved ref=019-status-next" in body
    assert _git(root, "diff", "--name-only", "HEAD~1", "HEAD") == "", "an empty commit"
    for _ in range(2):
        code, out = _json(capsys, lambda: sdlc.cmd_mark_triaged(root))
        assert code == 0, out
    resolved, wontfix, dup = _issue(gh, 60), _issue(gh, 61), _issue(gh, 62)
    assert resolved["state"] == "CLOSED" and resolved["reason"] == "completed"
    assert resolved["comments"][0]["body"].endswith("Already resolved by 019-status-next.")
    assert wontfix["reason"] == "not planned"
    assert wontfix["comments"][0]["body"].endswith(
        "Closed as wontfix: Out of scope for the plugin."
    )
    assert dup["parent"] == 60 and dup["reason"] == "not planned"
    closes = [c for c in gh()["calls"] if c[:2] == ["issue", "close"]]
    assert len(closes) == 3, "each closed once across two runs"


def test_a_verdict_names_what_it_rests_on_or_why(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _register(root, "")
    code, out = _json(
        capsys, lambda: sdlc.cmd_inbox_commit(root, triaged=["60=resolved", "61=wontfix"])
    )
    assert code == 1
    assert out["refusals"] == [
        "--triaged 60=resolved: a resolved verdict names what it rests on, :<ref>",
        "--triaged 61=wontfix: give the reason as --why 61=<one line>",
    ]


def test_needs_info_waits_for_the_author(tmp_path, gh, capsys, monkeypatch) -> None:
    root = _repo(tmp_path)
    _filed(gh, 70, author="ana")
    questions = tmp_path / "q.md"
    questions.write_text("- Which command did you run?\n", encoding="utf-8")
    for _ in range(2):
        code, out = _json(capsys, lambda: sdlc.cmd_needs_info(root, 70, str(questions)))
        assert code == 0, out
    issue = _issue(gh, 70)
    assert {"name": "needs-info"} in issue["labels"] and len(issue["comments"]) == 1
    assert issue["comments"][0]["body"] == (
        "<!-- sdlc:needs-info -->\nNeeds more detail before this can be triaged:\n\n"
        "- Which command did you run?"
    )
    _, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    assert out["issues"] == [], "waiting on its author"
    monkeypatch.setenv("FAKE_GH_USER", "ana")
    tracker = sdlc.tracker(root, sdlc.load_config(root)[0])
    tracker._gh("issue", "comment", "70", "--body-file", "-", stdin="I ran status.")
    _, out = _json(capsys, lambda: sdlc.cmd_intake(root))
    assert [(i["number"], i["replied"]) for i in out["issues"]] == [(70, True)]


def test_closes_lists_the_issues_a_change_would_close(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    folder = _open(root)
    _filed(gh, 50)
    _set(folder, "depends_on:\n", "depends_on:\ncloses: [50]\n")
    code, out = _json(capsys, lambda: sdlc.cmd_closes(root, "001"))
    assert code == 0
    assert [(c["number"], c["title"], c["state"]) for c in out["closes"]] == [
        (50, "Report 50", "OPEN")
    ]


def test_a_seed_split_off_at_ship_is_told_where_it_stays_at_close(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _register(root, "")
    folder = _open(root)
    _filed(gh, 15, labels=("triaged",), parent=1)
    tree = sdlc.checkout_of(folder)
    # 134: held in the change's folder, and filed by close's `Close` commit.
    (folder / "entries.md").write_text(
        "# 001-thing — entries\n\n## [2026-10-26-1] [idea] Reopen drafts too\n\n"
        "Split from 001-thing: reopening isn't covered.\n\nIssue: #15\n",
        encoding="utf-8",
    )
    _set(folder, "impact:\n", "impact: none\n")
    assert _ship_all(root, "001") == 0
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "ship 001-thing")
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert "Closes #15" not in _git(root, "log", "-1", "--format=%b", "main")
    issue = _issue(gh, 15)
    assert issue["state"] == "OPEN"
    assert issue["comments"][-1]["body"] == (
        "<!-- sdlc:intake:2026-10-26-1 -->\n"
        "Not resolved by 001-thing; it stays open as 2026-10-26-1 in .sdlc/work/inbox.md."
    )
    assert out["intake"]["done"] == ["#15: 2026-10-26-1"]


# ---------------------------------------------------------------- where a change started


def _base_refs(root: Path) -> list[str]:
    return _git(root, "for-each-ref", "--format=%(refname)", "refs/sdlc/base/").splitlines()


def test_close_records_where_the_change_started(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    start = _git(root, "rev-parse", "main")
    name = _shipped(root)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert f"Sdlc-Base: {start}" in body
    assert _base_refs(root) == [], "the ref goes with the branch"
    assert not _on_main(root, name)


def test_a_rerun_after_a_failed_archive_keeps_the_first_runs_start(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    root = _repo(tmp_path)
    start = _git(root, "rev-parse", "main")
    name = _shipped(root)
    monkeypatch.setenv("FAKE_GH_FAIL_FLAG", "--add-label")
    code, _ = _close(root, capsys, "001")
    assert code == 1
    assert _git(root, "rev-parse", f"refs/sdlc/base/{name}") == start, "kept before the merge"
    assert _git(root, "rev-parse", "main") != start, "main has moved onto the change"
    monkeypatch.delenv("FAKE_GH_FAIL_FLAG")
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert body.count("Sdlc-Base:") == 1 and f"Sdlc-Base: {start}" in body
    assert _base_refs(root) == []


def test_a_ref_left_before_a_failed_merge_is_brought_up_to_main(tmp_path, gh, capsys) -> None:
    """A run that wrote the ref and failed before merging leaves an older start; until the merge,
    main's tip is the start, so the next run moves the ref there."""
    root = _repo(tmp_path)
    old = _git(root, "rev-parse", "main")
    (root / "later.txt").write_text("x\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "main moves on before the change opens")
    start = _git(root, "rev-parse", "main")
    name = _shipped(root)
    _git(root, "update-ref", f"refs/sdlc/base/{name}", old)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert f"Sdlc-Base: {start}" in _git(root, "log", "-1", "--format=%B", "main")


def test_a_dropped_change_records_no_start(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _dropped(root)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert "Sdlc-Base:" not in _git(root, "log", "-1", "--format=%B", "main")
    assert _base_refs(root) == []


def test_a_check_writes_no_ref(tmp_path, gh, capsys) -> None:
    root = _repo(tmp_path)
    _shipped(root)
    code, _ = _close(root, capsys, "001", check=True)
    assert code == 0 and _base_refs(root) == []


def test_delete_branch_lists_its_refs_in_one_reading(tmp_path, monkeypatch) -> None:
    """672 R4: the change's start ref and its resolve refs are listed by one `for-each-ref`, and
    each listed one goes; a sibling branch whose name extends this one's keeps its own."""
    from types import SimpleNamespace

    root = _repo(tmp_path, github=False)
    tip = _git(root, "rev-parse", "main")
    branch, sibling = "001-reopen", "001-reopen-more"
    _git(root, "branch", branch)
    _git(root, "branch", sibling)
    mine = [f"refs/sdlc/base/{branch}", f"refs/sdlc/start/{branch}", f"refs/sdlc/end/{branch}"]
    theirs = [f"refs/sdlc/base/{sibling}", f"refs/sdlc/start/{sibling}"]
    for ref in (*mine, *theirs):
        _git(root, "update-ref", ref, tip)
    c = SimpleNamespace(main=root, branch=branch, start=sdlc.BASE_REF + branch, report={},
                        tidy=False, apart=False, entry=None, trunk="main")  # fmt: skip
    ran: list[tuple[str, ...]] = []
    real = subprocess.run

    def run(argv, *a, **k):
        if argv and argv[0] == "git":
            ran.append(tuple(argv[3:]))
        return real(argv, *a, **k)

    monkeypatch.setattr(subprocess, "run", run)
    assert sdlc.closing._step_delete_branch(c) is None
    monkeypatch.setattr(subprocess, "run", real)
    left = _git(root, "for-each-ref", "--format=%(refname)", "refs/sdlc/").splitlines()
    assert sorted(left) == sorted(theirs), left
    assert _git(root, "branch", "--list", branch) == "" and sibling in _git(root, "branch")
    assert [a[0] for a in ran].count("for-each-ref") == 1, ran
    assert not [a for a in ran if a[0] == "rev-parse"], ran
    assert c.report == {}


def test_a_first_commit_without_the_folder_reaches_and_counts(
    tmp_path, gh, capsys, handoffs, monkeypatch
) -> None:
    """The change's first commit touches a skill and a test but not its folder: `reaches` and
    the `final` size still see it, measured from where `main` was."""
    root = _own(_repo(tmp_path))
    monkeypatch.setattr(sdlc, "PLUGIN_DIR", root)
    folder = _open(root)
    tree = sdlc.checkout_of(folder)
    (tree / "skills" / "x").mkdir(parents=True)
    (tree / "skills" / "x" / "SKILL.md").write_text("x\n", encoding="utf-8")
    (tree / "tests").mkdir()
    (tree / "tests" / "test_x.py").write_text("a = 1\nb = 2\nc = 3\n", encoding="utf-8")
    _git(tree, "add", "skills", "tests")
    _git(tree, "commit", "-q", "-m", "a first step, without the folder")
    intent = folder / "intent.md"
    intent.write_text(intent.read_text().replace("impact:\n", "impact: none\n", 1))
    assert _ship_all(root, folder.name.split("-")[0]) == 0
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", f"ship {folder.name}")
    code, out = _close(root, capsys, "001", check=True)
    assert code == 0 and out["reaches"] == {"skills": ["sdlc:x"]}, "the preview matches the close"
    code, out = _close(root, capsys, "001")
    assert code == 0 and handoffs == [], out
    assert out["reaches"] == {"skills": ["sdlc:x"]}
    rework = next(t for t in out["measure"]["trailers"] if t.startswith("Sdlc-Rework:"))
    assert "final=3" in rework, rework


# ---------------------------------------------------------------- lead time (162)

CLOSED_AT = datetime(2026, 10, 1, 13, 0, tzinfo=UTC)


class _Frozen(datetime):
    """`datetime` with `now()` fixed at `CLOSED_AT`: the moment close measures."""

    @classmethod
    def now(cls, tz=None):
        return CLOSED_AT


def _row(role: str, started: str | None, ended: str | None, session: str = "s") -> str:
    row = {"session": session, "role": role, "model": "m", "duration_ms": 1}
    if started:
        row.update(started=f"2026-10-01T{started}:00Z", ended=f"2026-10-01T{ended}:00Z")
    return json.dumps(row) + "\n"


# A factory run: a builder, two reviewers overlapping, an approver; a rework, a reviewer, the
# approver again; then the landing, from 12:00, with its own review and approver after it, and
# a row from before the times were recorded.
COSTS = "".join([
    _row("builder", "10:00", "10:20"), _row("code", "10:30", "10:50"),
    _row("test", "10:40", "11:00"), _row("approver", "11:00", "11:05"),
    _row("builder", "11:10", "11:20"), _row("code", "11:20", "11:30"),
    _row("approver", "11:30", "11:40"), _row("code", "12:10", "12:20"),
    _row("approver", "12:30", "12:35"), _row("builder", None, None),
])  # fmt: skip
LAND_TIMES = (
    '{"step": "checks", "round": null, "seconds": 300.0, "since": "2026-10-01T12:00:00Z"}\n'
    '{"step": "ship", "round": null, "seconds": 60.0, "since": "2026-10-01T12:05:00Z"}\n'
    '{"step": "gate", "round": 1, "seconds": 60.0}\n'
)


def _opened(tree_folder: Path, opened: str | None) -> None:
    """The intent's `opened:` set to `opened` (removed when None) and `created:` to its day."""
    intent = tree_folder / "intent.md"
    lines = [ln for ln in intent.read_text().splitlines(keepends=True)
             if not ln.startswith(("opened:", "created:"))]  # fmt: skip
    at = next(i for i, ln in enumerate(lines) if ln.startswith("updated:"))
    lines[at:at] = ["created: 2026-10-01\n"] + ([f"opened: {opened}\n"] if opened else [])
    intent.write_text("".join(lines), encoding="utf-8", newline="\n")


def _lead_shipped(root: Path, monkeypatch, opened: str | None, files: dict | None = None) -> str:
    """A change shipped at 12:00 on 2026-10-01 (its tip's author date), opened at `opened`:
    built by the factory when `files` holds a `decision.md`, else by hand; its name."""
    monkeypatch.setenv("GIT_AUTHOR_DATE", "2026-10-01T12:00:00Z")
    folder = _open(root)
    tree = sdlc.checkout_of(folder)
    _opened(folder, opened)
    for name, text in (files or {}).items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(text, encoding="utf-8")
    intent = folder / "intent.md"
    intent.write_text(intent.read_text().replace("impact:\n", "impact: none\n", 1))
    assert _ship_all(root, folder.name.split("-")[0]) == 0
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", f"ship {folder.name}")
    monkeypatch.delenv("GIT_AUTHOR_DATE")
    return folder.name


def _lead(lines: list[str]) -> dict | None:
    found = [ln for ln in lines if ln.startswith("Sdlc-Lead:")]
    assert len(found) <= 1, found
    return sdlc.metrics.parse_trailers(found[0])["lead"] if found else None


def _measure(root: Path, name: str) -> tuple[dict, list[str]]:
    return sdlc.closing.measure_change(root, name, sdlc.load_config(root)[0])


def test_new_writes_opened_under_github_numbering(tmp_path, gh) -> None:
    """162 R1: numbered by the change's issue, the intent has its `opened:` all the same."""
    root = _repo(tmp_path)
    text = (_open(root) / "intent.md").read_text(encoding="utf-8")
    [stamp] = sdlc.frontmatter_list(text, "opened")
    assert sdlc.opened_at(text) == datetime.strptime(stamp, "%Y-%m-%dT%H:%MZ").replace(tzinfo=UTC)


def test_close_times_a_factory_change_from_its_run_files(tmp_path, gh, capsys, monkeypatch):
    """162 R7, R8: first the earliest run, ready the last approver before the landing, the
    landing the earliest `since`; overlapping reviewers count once. The line comes after every
    existing one but `Sdlc-Runtime` (170 R3) and a Tier 2's `Sdlc-Spec` (240), each staying as it
    was, and lands on the `Close` commit."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    files = {**FACTORY_FILES, "runs/costs.jsonl": COSTS, "runs/land-times.jsonl": LAND_TIMES}
    name = _lead_shipped(root, monkeypatch, "2026-10-01T09:00Z", files)
    folder = f".sdlc/work/{name}"
    first, ready, landing, intervals, source = sdlc.closing._lead_marks(
        root, name, folder, True, []
    )
    at = lambda hm: datetime.fromisoformat(f"2026-10-01T{hm}:00+00:00")  # noqa: E731
    assert (first, ready, landing, source) == (at("10:00"), at("11:40"), at("12:00"), "runs")
    assert len(intervals) == 9 and (at("10:40"), at("11:00")) in intervals

    summary, lines = _measure(root, name)
    assert _lead(lines) == {"lead": 240, "queued": 60, "agents": 85, "idle": 15,
                            "ready_wait": 20, "landing": 60, "source": "runs"}  # fmt: skip
    # 170: `Sdlc-Runtime` follows it, the one line written after it but the machine's (372 R8),
    # each found by its prefix.
    lead = next(i for i, ln in enumerate(lines) if ln.startswith("Sdlc-Lead:"))
    assert "lead=" not in summary["coverage"]
    assert lines[lead + 1].startswith("Sdlc-Runtime:")
    real = sdlc.closing._lead_line
    monkeypatch.setattr(sdlc.closing, "_lead_line", lambda *_: (None, None))
    without = lines[:lead] + lines[lead + 1 :]
    assert _measure(root, name)[1] == without, "every other line as it was"
    monkeypatch.setattr(sdlc.closing, "_lead_line", real)

    code, out = _close(root, capsys, "001")
    assert code == 0, out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert sdlc.metrics.parse_trailers(body)["lead"]["source"] == "runs"


def test_a_factory_change_with_no_landing_row_lands_at_its_tip(tmp_path, gh, monkeypatch):
    """162 R8: no `since` in `land-times.jsonl`: the landing began at the tip's author date."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    files = {**FACTORY_FILES, "runs/costs.jsonl": COSTS}
    name = _lead_shipped(root, monkeypatch, "2026-10-01T09:00Z", files)
    lead = _lead(_measure(root, name)[1])
    assert (lead["ready_wait"], lead["landing"], lead["source"]) == (20, 60, "runs")


# 308: what the change waited on from ready (11:40) to its landing (12:00): its checks 11:40 to
# 11:45, the person asked from 11:50 to 11:52, a train from 11:51 to 11:55 (its first minute the
# person's), 4 minutes in a gate slot and, 343, the hand gate's minute running.
READY_WAITS = (
    '{"cause": "checks", "since": "2026-10-01T11:40:00Z", "until": "2026-10-01T11:45:00Z"}\n'
)
HAND_GATE = "# Gate\n\n## Attempt 1\n\nVerdict: PASS\nBuild: abc\nSeconds: 60\nWaited: 240\n"
TRAINS = (
    '{"began": "2026-10-01T11:51:00Z"}\n'
    '{"began": "2026-10-01T11:51:00Z", "ended": "2026-10-01T11:55:00Z"}\n'
    '{"began": "2026-10-01T09:00:00Z", "ended": "2026-10-01T09:30:00Z"}\n'
)
ASKED = {"ts": datetime(2026, 10, 1, 11, 52, tzinfo=UTC), "kind": "answer", "reply": "approve",
         "waited": 120.0}  # fmt: skip


def _split_shipped(root: Path, monkeypatch, waits: str = "") -> tuple[str, str, str]:
    """A factory change with every record its split reads, `waits` added to its
    `runs/ready-waits.jsonl`, and the train log beside the state."""
    files = {**FACTORY_FILES, "runs/costs.jsonl": COSTS, "runs/land-times.jsonl": LAND_TIMES,
             "runs/ready-waits.jsonl": READY_WAITS + waits, "build/gate.md": HAND_GATE}  # fmt: skip
    name = _lead_shipped(root, monkeypatch, "2026-10-01T09:00Z", files)
    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    (Path(common) / sdlc.run_records.TRAIN_LOG).write_text(TRAINS, encoding="utf-8")
    folder = f".sdlc/work/{name}"
    return name, folder, _git(root, "show", f"{name}:{folder}/intent.md")


def test_close_splits_a_factory_changes_ready_wait(tmp_path, gh, monkeypatch) -> None:
    """308 R3, 343 R7: a factory change with a ready mark and events gets the six `wait_*`
    fields, each cause from its record, adding up to `ready_wait`; the hand gate's minute running
    is `wait_gate`, out of what was the rest; every other field as it was."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    name, folder, text = _split_shipped(root, monkeypatch)
    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [ASKED])
    assert missing is None
    lead = _lead([line])
    assert {k: v for k, v in lead.items() if k.startswith("wait_")} == {
        "wait_checks": 5, "wait_asked": 2, "wait_train": 3, "wait_gate": 1, "wait_slot": 4,
        "wait_rest": 5,
        # 359 R12: no machine waits on the branch, so the machine's two fields are 0.
        "wait_pool": 0, "wait_memory": 0,
        # 518 R7: no `depends_on:`, so nothing it depends on; no handback mark, no `wait_handed`.
        "wait_depends": 0,
    }  # fmt: skip
    assert {k: v for k, v in lead.items() if not k.startswith("wait_")} == {
        "lead": 240, "queued": 60, "agents": 85, "idle": 15, "ready_wait": 20, "landing": 60,
        "source": "runs",
        # 343 R4: no answered run, round gate or dialog inside idle, so it is all the rest.
        "idle_decide": 0, "idle_asked": 0, "idle_gate": 0, "idle_slot": 0, "idle_rest": 15,
        "idle_pool": 0, "idle_memory": 0,
        "idle_stall": 0,  # 692: its gaps are 10 and 5 minutes, none past ten
    }  # fmt: skip


# 518: the split above, ready 11:40 to the landing at 12:00, without the late causes: its checks,
# the person and the train hold 11:40 to 11:45 and 11:50 to 11:55, and the gate's minute and its
# 4 minutes' slot take 5 of the 10 left, so 5 are the rest.
OLDER_WAITS = {"wait_checks": 5, "wait_asked": 2, "wait_train": 3, "wait_pool": 0,
               "wait_memory": 0, "wait_gate": 1, "wait_slot": 4}  # fmt: skip


def _handback(at: str) -> str:
    return json.dumps({"mark": "handback", "at": f"2026-10-01T{at}:00Z"}) + "\n"


def _waits(line: str) -> dict:
    return {k: v for k, v in _lead([line]).items() if k.startswith("wait_")}


def test_close_times_a_handed_back_wait(tmp_path, gh, monkeypatch) -> None:
    """518 R6: `handed` runs from the later of ready and the latest handback mark at or before
    the landing, to the landing, less the older causes there; with no mark by then, no
    `wait_handed`."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    cases = [
        # A mark at 11:56: its 4 minutes, none an older cause's.
        (_handback("11:56"), {"wait_handed": 4, "wait_rest": 1}),
        # A patch round: handed back at 11:30, before ready, so from ready, all 5 untimed minutes.
        (_handback("11:30"), {"wait_handed": 5, "wait_rest": 0}),
        # Marks only after the landing (a second landing's), or none: no field.
        (_handback("12:10"), {"wait_rest": 5}),
        ("", {"wait_rest": 5}),
        # A restart: handed back at 11:30 and again at 11:56, so the later.
        (_handback("11:30") + _handback("11:56") + _handback("12:10"),
         {"wait_handed": 4, "wait_rest": 1}),
    ]  # fmt: skip
    for i, (marks, want) in enumerate(cases):
        (tmp_path / str(i)).mkdir()
        root = _repo(tmp_path / str(i))
        name, folder, text = _split_shipped(root, monkeypatch, marks)
        line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [ASKED])
        assert missing is None, line
        assert _waits(line) == {**OLDER_WAITS, "wait_depends": 0, **want}, (marks, line)
        assert sum(_waits(line).values()) == _lead([line])["ready_wait"] == 20, line


def test_close_times_a_dependency_wait(tmp_path, gh, monkeypatch) -> None:
    """518 R7: `depends` runs from ready to the `Close` commit of each `depends_on:` change, or
    the landing, whichever is earlier; an id with no `Close` commit, or one closed before ready,
    adds nothing."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    name, folder, text = _split_shipped(root, monkeypatch, _handback("11:56"))
    for dep, at in (("900-earlier", "11:00"), ("901-blocker", "11:48")):
        monkeypatch.setenv("GIT_COMMITTER_DATE", f"2026-10-01T{at}:00Z")
        _git(root, "commit", "-q", "--allow-empty", "-m", f"{sdlc.CLOSE_PREFIX}{dep}")
    monkeypatch.delenv("GIT_COMMITTER_DATE")
    depending = text.replace("depends_on:\n", "depends_on: [900, 901, 777]\n", 1)
    assert sdlc.depends_on(depending) == ["900", "901", "777"]
    line, missing = sdlc.closing._lead_line(root, name, folder, depending, True, [ASKED], [],
                                            "main")  # fmt: skip
    assert missing is None, line
    # 901 holds 11:45 to 11:48, the untimed minutes before it closed; the handback 11:56 to 12:00
    # takes 2 of the 2 minutes left.
    assert _waits(line) == {**OLDER_WAITS, "wait_depends": 3, "wait_handed": 2,
                            "wait_rest": 0}, line  # fmt: skip
    # With no base branch given, the config's.
    assert sdlc.closing._lead_line(root, name, folder, depending, True, [ASKED]) == (line, None)
    line, _ = sdlc.closing._lead_line(root, name, folder, text, True, [ASKED], [], "main")
    assert _waits(line) == {**OLDER_WAITS, "wait_depends": 0, "wait_handed": 4,
                            "wait_rest": 1}, line  # fmt: skip


def test_a_late_cause_that_cannot_be_read_is_left_out(tmp_path, gh, monkeypatch) -> None:
    """518 R8: reading the late causes' records raising leaves both out, every other field as
    without them, and says why in close's errors, never `lead=failed`."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    name, folder, text = _split_shipped(root, monkeypatch, _handback("11:56"))

    def raising(_text):
        raise ValueError("unreadable marks")

    monkeypatch.setattr(sdlc.run_records, "handbacks", raising)
    errors: list[str] = []
    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [ASKED], errors)
    assert missing is None and line, line
    assert _waits(line) == {**OLDER_WAITS, "wait_rest": 5}, line
    assert errors == ["lead: ValueError: unreadable marks"], errors
    assert _lead([line])["ready_wait"] == 20 and _lead([line])["idle_rest"] == 15, line


def test_no_split_without_events_or_by_hand(tmp_path, gh, monkeypatch) -> None:
    """308 R3: no events, or a change built by hand, writes no `wait_*` field: its rest would
    hide the person's time."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    name, folder, text = _split_shipped(root, monkeypatch)
    line, _ = sdlc.closing._lead_line(root, name, folder, text, True, [])
    assert "wait_" not in line and _lead([line])["ready_wait"] == 20
    line, _ = sdlc.closing._lead_line(root, name, folder, text, False, [ASKED])
    assert "wait_" not in line and "ready_wait=" in line


def _tasked(role: str, task: str, rnd, started: str | None, ended: str | None) -> str:
    row = json.loads(_row(role, started, ended))
    return json.dumps({**row, "task": task, "round": rnd}) + "\n"


# 343: COSTS's run with its tasks: round 1's approver escalates, the builder's `decided` run
# starts at 11:10, so 11:05 to 11:10 waits on the decision; idle is 10:20 to 10:30 and that.
IDLE_COSTS = "".join(
    [
        _tasked("builder", "build", 1, "10:00", "10:20"),
        _tasked("code", "review", 1, "10:30", "10:50"),
        _tasked("test", "review", 1, "10:40", "11:00"),
        _tasked("approver", "approve", 1, "11:00", "11:05"),
        _tasked("builder", "decided", 1, "11:10", "11:20"),
        _tasked("code", "review", 2, "11:20", "11:30"),
        _tasked("approver", "approve", 2, "11:30", "11:40"),
        _tasked("code", "review", None, "12:10", "12:20"),
        _tasked("approver", "approve", None, "12:30", "12:35"),
        _tasked("builder", "build", 1, None, None),
    ]
)
# Round 1's gate ran 2 minutes after a minute's slot wait; round 3's ran after ready.
ROUND_GATES = {
    "build/round-1.gate.md": "# Gate\n\n## Attempt 1\n\nVerdict: PASS\nSeconds: 120\nWaited: 60\n",
    "build/round-3.gate.md": "# Gate\n\n## Attempt 1\n\nVerdict: PASS\nSeconds: 600\nWaited: 600\n",
}
# The person asked from 10:22 to 10:25, inside idle.
IDLE_ASKED = {"ts": datetime(2026, 10, 1, 10, 25, tzinfo=UTC), "kind": "answer", "reply": "yes",
              "waited": 180.0}  # fmt: skip


def _idle_shipped(
    root: Path, monkeypatch, opened: str = "2026-10-01T09:00Z"
) -> tuple[str, str, str]:
    """A factory change with every record its idle split reads, opened at `opened`."""
    files = {**FACTORY_FILES, "runs/costs.jsonl": IDLE_COSTS, "runs/land-times.jsonl": LAND_TIMES,
             **ROUND_GATES}  # fmt: skip
    name = _lead_shipped(root, monkeypatch, opened, files)
    folder = f".sdlc/work/{name}"
    return name, folder, _git(root, "show", f"{name}:{folder}/intent.md")


def _idle_fields(lead: dict) -> dict:
    return {k: v for k, v in lead.items() if k.startswith("idle_")}


def test_close_splits_a_factory_changes_idle(tmp_path, gh, monkeypatch) -> None:
    """343 R4: the five `idle_*` fields, each from its record: the decision 11:05 to 11:10, the
    person asked 10:22 to 10:25, round 1's gate and slot (never round 3's, after ready), the rest
    what is left; they add up to `idle`, and every other field is as it was. Opened at 10:25,
    after the first run, the clock starts there, as `lead_time()`'s does: the dialog before it is
    no idle time, and idle is 10:25 to 10:30 and the decision's 5 minutes."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    name, folder, text = _idle_shipped(root, monkeypatch)
    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED, ASKED])
    assert missing is None
    lead = _lead([line])
    assert _idle_fields(lead) == {
        "idle_decide": 5, "idle_asked": 3, "idle_gate": 2, "idle_slot": 1, "idle_rest": 4,
        "idle_pool": 0, "idle_memory": 0, "idle_stall": 0,  # 692: no hold, no gap past ten minutes
    }  # fmt: skip
    assert sum(_idle_fields(lead).values()) == lead["idle"]
    assert {k: v for k, v in lead.items() if not k.startswith("idle_")} == {
        "lead": 240, "queued": 60, "agents": 85, "idle": 15, "ready_wait": 20, "landing": 60,
        "wait_checks": 0, "wait_asked": 2, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
        "wait_rest": 18, "wait_pool": 0, "wait_memory": 0, "source": "runs",
        "wait_depends": 0,  # 518 R7: no `depends_on:`
    }  # fmt: skip
    assert line.index("idle=") < line.index("idle_decide=") < line.index("ready_wait=")

    (tmp_path / "late").mkdir()
    late = _repo(tmp_path / "late")
    name, folder, text = _idle_shipped(late, monkeypatch, "2026-10-01T10:25Z")
    line, missing = sdlc.closing._lead_line(late, name, folder, text, True, [IDLE_ASKED])
    assert missing is None
    lead = _lead([line])
    assert lead["idle"] == 10 and _idle_fields(lead) == {
        "idle_decide": 5, "idle_asked": 0, "idle_gate": 2, "idle_slot": 1, "idle_rest": 2,
        "idle_pool": 0, "idle_memory": 0, "idle_stall": 0,
    }, line  # fmt: skip


def test_close_splits_holds_and_stalls_from_the_branch(tmp_path, gh, monkeypatch) -> None:
    """692: a hold released at 10:24 takes the two minutes of 10:20 to 10:30 the dialog leaves
    before it, and every cause there before keeps its minutes; with no `runs/held.md` there is
    no `idle_hold`. A 25-minute gap, 10:20 to 10:45, less the gate's run in the machine's record
    and the dialog, is a stall; they still add up to `idle`."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    held = "HELD: 674\nSINCE: 2026-10-01T10:20:00Z\nRELEASED: 2026-10-01T10:24:00Z\n"
    files = {**FACTORY_FILES, "runs/costs.jsonl": IDLE_COSTS, "runs/land-times.jsonl": LAND_TIMES,
             **ROUND_GATES, "runs/held.md": held}  # fmt: skip
    name = _lead_shipped(root, monkeypatch, "2026-10-01T09:00Z", files)
    folder = f".sdlc/work/{name}"
    text = _git(root, "show", f"{name}:{folder}/intent.md")
    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED])
    assert missing is None
    lead = _lead([line])
    assert _idle_fields(lead) == {
        "idle_decide": 5, "idle_asked": 3, "idle_pool": 0, "idle_memory": 0, "idle_gate": 2,
        "idle_slot": 1, "idle_hold": 2, "idle_stall": 0, "idle_rest": 2,
    }, line  # fmt: skip
    assert sum(_idle_fields(lead).values()) == lead["idle"] == 15
    assert line.index("idle_slot=") < line.index("idle_hold=") < line.index("idle_rest=")

    (tmp_path / "stall").mkdir()
    stalled = _repo(tmp_path / "stall")
    costs = "".join([
        _tasked("builder", "build", 1, "10:00", "10:20"),
        _tasked("code", "review", 1, "10:45", "10:50"),
        _tasked("approver", "approve", 1, "10:50", "10:55"),
    ])  # fmt: skip
    use = ('{"step": "gate", "kind": "gate", "since": "2026-10-01T10:20:00Z", '
           '"until": "2026-10-01T10:22:00Z", "wall": 120, "cpu": 60}\n')  # fmt: skip
    files = {**FACTORY_FILES, "runs/costs.jsonl": costs, "runs/land-times.jsonl": LAND_TIMES,
             **ROUND_GATES, "runs/machine-use.jsonl": use}  # fmt: skip
    name = _lead_shipped(stalled, monkeypatch, "2026-10-01T09:00Z", files)
    folder = f".sdlc/work/{name}"
    text = _git(stalled, "show", f"{name}:{folder}/intent.md")
    line, missing = sdlc.closing._lead_line(stalled, name, folder, text, True, [IDLE_ASKED])
    assert missing is None
    lead = _lead([line])
    assert _idle_fields(lead) == {
        "idle_decide": 0, "idle_asked": 3, "idle_pool": 0, "idle_memory": 0, "idle_gate": 2,
        "idle_slot": 1, "idle_stall": 19, "idle_rest": 0,
    }, line  # fmt: skip
    assert sum(_idle_fields(lead).values()) == lead["idle"] == 25


# 359: a gate's wait inside idle, 10:26 to 10:30, two minutes for slots then two for memory, and
# an accept's inside the ready wait, 11:41 to 11:47, three and three.
MACHINE_WAITS = (
    '{"step": "gate", "kind": "gate", "since": "2026-10-01T10:26:00Z", '
    '"until": "2026-10-01T10:30:00Z", "pool": 120, "memory": 120, "took": true}\n'
    '{"step": "accept", "kind": "accept", "since": "2026-10-01T11:41:00Z", '
    '"until": "2026-10-01T11:47:00Z", "pool": 180, "memory": 180, "took": true}\n'
)


def test_close_splits_the_machines_waits_from_the_branch(tmp_path, gh, monkeypatch) -> None:
    """359 R12, R13: close reads the branch's `runs/machine-waits.jsonl` into both splits: the
    row inside idle as `idle_pool` and `idle_memory`, the row inside the ready wait as `wait_pool`
    and `wait_memory`; round 1's gate `Waited:` minute is the rows', so `idle_slot` is 0; and
    each split still adds up to its part."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    files = {**FACTORY_FILES, "runs/costs.jsonl": IDLE_COSTS, "runs/land-times.jsonl": LAND_TIMES,
             **ROUND_GATES, "runs/machine-waits.jsonl": MACHINE_WAITS}  # fmt: skip
    name = _lead_shipped(root, monkeypatch, "2026-10-01T09:00Z", files)
    folder = f".sdlc/work/{name}"
    text = _git(root, "show", f"{name}:{folder}/intent.md")
    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED])
    assert missing is None
    lead = _lead([line])
    assert _idle_fields(lead) == {
        "idle_decide": 5, "idle_asked": 3, "idle_pool": 2, "idle_memory": 2, "idle_gate": 2,
        "idle_slot": 0, "idle_stall": 0, "idle_rest": 1,
    }, line  # fmt: skip
    assert sum(_idle_fields(lead).values()) == lead["idle"] == 15
    waits = {k: v for k, v in lead.items() if k.startswith("wait_")}
    assert (waits["wait_pool"], waits["wait_memory"], waits["wait_rest"]) == (3, 3, 14), line
    assert sum(waits.values()) == lead["ready_wait"] == 20


def test_no_idle_split_without_run_times_events_or_by_hand(tmp_path, gh, monkeypatch) -> None:
    """343 R5: a change built by hand, a factory change with no events, and one whose marks come
    from transcripts or git write no `idle_*` field; the rest of the line is as before."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    name, folder, text = _idle_shipped(root, monkeypatch)
    line, _ = sdlc.closing._lead_line(root, name, folder, text, True, [])
    assert "idle_" not in line and _lead([line])["idle"] == 15
    line, _ = sdlc.closing._lead_line(root, name, folder, text, False, [IDLE_ASKED])
    assert "idle_" not in line and "ready_wait=" in line
    marks = sdlc.closing._lead_marks(root, name, folder, True, [])
    for source in ("transcripts", "git"):
        monkeypatch.setattr(sdlc.closing, "_lead_marks", lambda *_, s=source: (*marks[:4], s))
        line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED])
        assert missing is None and "idle_" not in line and f"source={source}" in line, line
        assert _lead([line])["idle"] == 15 and "wait_rest=" in line


def test_a_failed_idle_split_keeps_the_lead_line(tmp_path, gh, monkeypatch) -> None:
    """343 R6: a raising reader drops only the `idle_*` fields: the line is as it would be without
    them, the coverage word is `idle_split=failed`, the error is kept, and close measures on."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    name, folder, text = _idle_shipped(root, monkeypatch)
    events = [IDLE_ASKED, ASKED]
    good, _ = sdlc.closing._lead_line(root, name, folder, text, True, events)

    def boom(*_):
        raise RuntimeError("no records")

    monkeypatch.setattr(sdlc.run_records, "idle_waits", boom)
    errors: list[str] = []
    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, events, errors)
    assert missing == "idle_split=failed" and errors == ["lead: RuntimeError: no records"]
    assert line == " ".join(w for w in good.split(" ") if not w.startswith("idle_")), line
    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, events)
    assert missing == "idle_split=failed" and line.startswith("Sdlc-Lead:")


def test_a_hand_built_change_without_transcripts_records_lead_and_its_wait(
    tmp_path, gh, monkeypatch
) -> None:
    """162 R10: ready is ship's commit, the close is its landing; no split is invented."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    name = _lead_shipped(root, monkeypatch, "2026-10-01T08:50Z")
    assert _lead(_measure(root, name)[1]) == {"lead": 250, "ready_wait": 60, "source": "git"}


def test_a_hand_built_change_with_transcripts_splits_its_time(tmp_path, gh, monkeypatch):
    """162 R10: first the change's first event, agents its turns, from the transcripts."""
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    name = _lead_shipped(root, monkeypatch, "2026-10-01T08:50Z")
    _transcript(home, root, name, SESSION)
    assert _lead(_measure(root, name)[1]) == {
        "lead": 250, "queued": 10, "agents": 6, "idle": 174, "ready_wait": 60,
        "source": "transcripts",
    }  # fmt: skip


def test_a_factory_change_from_before_the_times_reads_its_sessions(tmp_path, gh, monkeypatch):
    """162 R10: rows without `started` fall back to the factory sessions' runs."""
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    files = {**FACTORY_FILES, "runs/builder.sessions": "sess-b\n",
             "runs/approver.sessions": "sess-a\n",
             "runs/costs.jsonl": _row("builder", None, None, "sess-b")}  # fmt: skip
    name = _lead_shipped(root, monkeypatch, "2026-10-01T08:50Z", files)
    folder = home / ".claude" / "projects" / "".join(c if c.isalnum() else "-" for c in str(root))
    folder.mkdir(parents=True)
    for session, start, end in (("sess-b", "09:00", "09:01"), ("sess-a", "09:10", "09:15")):
        entries = [{"type": "user", "timestamp": f"2026-10-01T{t}:00Z", "gitBranch": name,
                    "message": {"content": "Go."}} for t in (start, end)]  # fmt: skip
        (folder / f"{session}.jsonl").write_text("\n".join(map(json.dumps, entries)) + "\n")
    lead = _lead(_measure(root, name)[1])
    assert {k: v for k, v in lead.items() if not k.startswith("wait_")} == {
        "lead": 250, "queued": 10, "agents": 6, "idle": 9, "ready_wait": 165, "landing": 60,
        "source": "transcripts",
    }  # fmt: skip
    # 308 R3: with events and a ready mark, the wait is split too, all of it the rest here.
    assert {k: v for k, v in lead.items() if k.startswith("wait_")} == {
        "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
        "wait_rest": 165, "wait_pool": 0, "wait_memory": 0,
        "wait_depends": 0,  # 518 R7: no `depends_on:`
    }  # fmt: skip


@pytest.mark.parametrize(
    "opened, word", [(None, "lead=none"), ("yesterday", "lead=bad-opened")]
)  # fmt: skip
def test_a_change_without_a_usable_opened_says_so(
    tmp_path, gh, capsys, monkeypatch, opened, word
) -> None:
    """162 R11: no line, the coverage says why, every other trailer is written, close lands."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    name = _lead_shipped(root, monkeypatch, opened)
    code, out = _close(root, capsys, "001")
    assert code == 0 and not _on_main(root, name), out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert "Sdlc-Lead" not in body and "Sdlc-Totals:" in body
    assert sdlc.metrics.parse_trailers(body)["coverage"].endswith(f" {word}")


def test_a_change_opened_after_its_close_says_bad_opened(tmp_path, gh, capsys, monkeypatch):
    """172 R7 (nit 2026-11-19-4): an `opened:` that reads as a time, but one after the close,
    gives no lead time: the coverage says `lead=bad-opened`, and every other line lands."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    name = _lead_shipped(root, monkeypatch, "2026-10-01T14:00Z")
    intent = _git(root, "show", f"{name}:.sdlc/work/{name}/intent.md")
    assert sdlc.opened_at(intent) > CLOSED_AT, "a time that parses, not a malformed one"
    code, out = _close(root, capsys, "001")
    assert code == 0 and not _on_main(root, name), out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert "Sdlc-Lead" not in body and "Sdlc-Totals:" in body and "Sdlc-Happy:" in body
    assert sdlc.metrics.parse_trailers(body)["coverage"].endswith(" lead=bad-opened")
    assert "errors" not in out["measure"], "a refused time is no error"


def test_timing_that_fails_drops_only_its_own_line(tmp_path, gh, capsys, monkeypatch) -> None:
    """162 R11: a raising reader costs the `Sdlc-Lead` line alone."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    name = _lead_shipped(root, monkeypatch, "2026-10-01T08:50Z")

    def broken(*_):
        raise RuntimeError("a run file shape nobody planned for")

    monkeypatch.setattr(sdlc.metrics, "lead_time", broken)
    code, out = _close(root, capsys, "001")
    assert code == 0 and not _on_main(root, name), out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert "Sdlc-Lead" not in body and "Sdlc-Totals:" in body and "Sdlc-Happy:" in body
    assert "Sdlc-Coverage: none: no transcripts for this repo lead=failed" in body
    assert out["measure"]["errors"] == ["lead: RuntimeError: a run file shape nobody planned for"]


def test_measures_errors_never_become_a_trailer(tmp_path, gh, monkeypatch) -> None:
    """180 R10: `errors` holds the raw exception text for the person running close, and no
    trailer line `measure_change()` returns carries it."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    name = _lead_shipped(root, monkeypatch, "2026-10-01T08:50Z")
    marker = "raw-text-for-the-person-0x5f3a"

    def broken(*_):
        raise ValueError(marker)

    monkeypatch.setattr(sdlc.closing, "_lead_marks", broken)
    summary, lines = _measure(root, name)
    assert summary["errors"] == [f"lead: ValueError: {marker}"]
    assert lines and not [line for line in lines if marker in line], lines


def test_a_dropped_change_records_no_lead(tmp_path, gh, capsys) -> None:
    """162 R12: it never landed."""
    root = _repo(tmp_path)
    _dropped(root)
    code, out = _close(root, capsys, "001")
    assert code == 0 and out["kind"] == "dropped", out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert body.startswith("Drop ") and "Sdlc-Coverage:" in body and "Sdlc-Lead" not in body


# ---------------------------------------------------------------- elapsed from the local day (188)

# UTC+8, as a POSIX TZ string (its sign is west-positive), so no tz database is needed.
EAST = "UTC-8"


@pytest.fixture
def east():
    """The process's local timezone set to UTC+8 for the test, and put back after it, however it
    ends. `time.tzset()` exists only on Unix, so a test using this fixture is never marked
    `portable`: CI's Windows job would fail it on the missing function."""
    import time

    was = os.environ.get("TZ")
    os.environ["TZ"] = EAST
    time.tzset()
    try:
        yield
    finally:
        if was is None:
            os.environ.pop("TZ", None)
        else:
            os.environ["TZ"] = was
        time.tzset()


# 02:00 at UTC+8 on 2026-10-01, the day `_opened` gives the intent: still 2026-09-30 in UTC.
EAST_SMALL_HOURS = datetime(2026, 9, 30, 18, 0, tzinfo=UTC)


class _EastFrozen(datetime):
    """`datetime` with `now()` fixed at `EAST_SMALL_HOURS`."""

    @classmethod
    def now(cls, tz=None):
        return EAST_SMALL_HOURS


def test_elapsed_counts_from_the_local_day_never_negative(tmp_path, gh, monkeypatch, east):
    """188: `created:` is the local day `new` stamped, so a change created that day and closed
    at 02:00 at UTC+8, while UTC is still on the day before, measures two hours from local
    midnight, never a negative elapsed."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    name = _lead_shipped(root, monkeypatch, "2026-09-30T17:00Z")
    monkeypatch.setattr(sdlc.closing, "datetime", _EastFrozen)
    summary, lines = _measure(root, name)
    assert summary["coverage"].startswith("none:"), summary["coverage"]
    assert summary["totals"]["elapsed"] == 2 * 3600, summary["totals"]
    totals = next(ln for ln in lines if ln.startswith("Sdlc-Totals:"))
    assert "elapsed=120 " in totals, totals


# ---------------------------------------------------------------- what ran underneath (170)

RAN = [
    {**SESSION[0], "version": "9.1.10"},
    {"type": "assistant", "timestamp": "2026-10-01T09:01:00Z", "version": "9.1.11",
     "message": {"id": "m1", "model": "model-a", "content": []}},
    *SESSION[1:],
]  # fmt: skip


def test_close_writes_the_runtime_line(tmp_path, gh, capsys, monkeypatch) -> None:
    """170 R3: after every other line but a Tier 2's `Sdlc-Spec` (240), from the transcripts and
    the plugin's version. A drop's, `plugin=` alone: `test_a_drop_records_the_plugin_alone`."""
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "9.0.1")
    root = _repo(tmp_path)
    name = _shipped(root)
    _transcript(home, root, name, RAN)
    code, out = _close(root, capsys, "001")
    assert code == 0 and not _on_main(root, name), out
    body = _git(root, "log", "-1", "--format=%B", "main")
    lines = [ln for ln in body.splitlines() if ln.startswith("Sdlc-")]
    at = lines.index("Sdlc-Runtime: claude=9.1.10,9.1.11 models=model-a plugin=9.0.1")
    assert lines[at - 1].startswith("Sdlc-Lead: "), "after the lines close already writes"
    assert "runtime=failed" not in body


def test_a_drop_records_the_plugin_alone(tmp_path, gh, capsys, monkeypatch) -> None:
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc, "plugin_version", lambda: "9.0.1")
    root = _repo(tmp_path)
    _dropped(root)
    code, out = _close(root, capsys, "001")
    assert code == 0 and out["kind"] == "dropped", out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert "\nSdlc-Runtime: plugin=9.0.1\n" in body + "\n", body


def test_a_failed_runtime_read_never_stops_a_close(tmp_path, gh, capsys, monkeypatch) -> None:
    """170 R3: a raise costs the line alone, and the coverage says so."""
    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    root = _repo(tmp_path)
    name = _shipped(root)
    _transcript(home, root, name, RAN)

    def broken(*_):
        raise RuntimeError("a runtime shape nobody planned for")

    monkeypatch.setattr(sdlc.metrics, "runtime_trailer", broken)
    code, out = _close(root, capsys, "001")
    assert code == 0 and not _on_main(root, name), out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert "Sdlc-Runtime" not in body and "Sdlc-Totals:" in body and "Sdlc-Happy:" in body
    assert sdlc.metrics.parse_trailers(body)["coverage"].endswith(" runtime=failed")


def test_close_reads_the_run_rows_the_factory_writes(tmp_path, monkeypatch) -> None:
    """162 R9: the readers close calls, `run_records.timed_rows()` and `land_sinces()`, are
    pinned to rows `record_cost()` and `_record_land()` wrote."""
    spec = importlib.util.spec_from_file_location(
        "factory_lead_pin", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    )
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)
    root = _repo(tmp_path, github=False)
    folder = root / ".sdlc" / "work" / "001-timed"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text("---\nid: 001\nstage: test\n---\n", encoding="utf-8")
    factory.record_cost(folder, "s-1", "approver", "m", {"duration_ms": 5},
                        "2026-10-01T11:30:00Z", "2026-10-01T11:40:00Z")  # fmt: skip
    factory.record_cost(folder, "s-2", "builder", "m", {"duration_ms": 5})
    at = lambda t: datetime.fromisoformat(f"2026-10-01T{t}+00:00")  # noqa: E731
    costs = (folder / factory.run_records.COSTS).read_text(encoding="utf-8")
    assert sdlc.run_records.timed_rows(costs) == [(at("11:30:00"), at("11:40:00"), "approver")]
    clock = iter(["2026-10-01T12:00:00Z", "2026-10-01T12:05:00Z"])
    monkeypatch.setattr(factory, "_utc_now", lambda: next(clock))
    factory._record_land(root, folder, "checks")
    factory._record_land(root, folder, "ship")
    times = (folder / factory.run_records.LAND_TIMES).read_text(encoding="utf-8")
    assert sdlc.run_records.land_sinces(times) == [at("12:00:00")]


# ---------------------------------------------------------------- close's output, pinned (172)

CLOSE_OUTPUT = ROOT / "tests" / "fixtures" / "close-output.json"


def _normal(text: str, tmp_path: Path) -> str:
    """`text` with what differs run to run replaced: temp paths, shas, the plugin's version, which
    every release moves, the clock's numbers in `Sdlc-Totals` and `Sdlc-Lead`, and the machine
    running the suite, its `Sdlc-Machine` values (372 R8)."""
    for path in sorted({str(tmp_path.resolve()), str(tmp_path)}, key=len, reverse=True):
        text = text.replace(path, "<tmp>")
    text = re.sub(r"(Sdlc-Machine: )[^\"\n]*", r"\1<machine>", text)
    text = re.sub(r"\b[0-9a-f]{7,40}\b", "<sha>", text)
    text = re.sub(r"\bplugin=\d+\.\d+\.\d+\b", "plugin=<version>", text)
    return re.sub(
        r"(Sdlc-(?:Totals|Lead): )([^\"\n]*)",
        lambda m: m[1] + re.sub(r"\d+(\.\d+)?", "N", m[2]),
        text,
    )


def _pinned(root: Path, tmp_path: Path, code: int, out: dict) -> dict:
    """What a person sees of a close: its report as printed, its exit, and main's newest commit."""
    return {
        "code": code,
        "report": _normal(json.dumps(out, indent=2, ensure_ascii=False), tmp_path).splitlines(),
        "commit": _normal(_git(root, "log", "-1", "--format=%B", "main"), tmp_path).splitlines(),
        "tree": _git(root, "ls-tree", "-r", "--name-only", "main").splitlines(),
    }


def _pushed_repo(tmp_path: Path) -> Path:
    """A repo whose close pushes `main` to a bare `origin` on disk."""
    root = _repo(tmp_path, github=False)
    _config(root, '[git]\npush = ["close"]\n')
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "push on close")
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(tmp_path / "remote.git"))
    _git(root, "remote", "add", "origin", str(tmp_path / "remote.git"))
    _git(root, "push", "-q", "origin", "main")
    return root


class _EastDay(date):
    """`date` with `today()` fixed at 2026-10-01, the local day at `EAST_SMALL_HOURS`."""

    @classmethod
    def today(cls):
        return cls(2026, 10, 1)


class _Frozen17(datetime):
    """`datetime` with `now()` fixed half an hour before `EAST_SMALL_HOURS`: when `new` opens."""

    @classmethod
    def now(cls, tz=None):
        return datetime(2026, 9, 30, 17, 30, tzinfo=UTC)


def _pin_clock(monkeypatch) -> None:
    """188: every clock a close reads fixed at 02:00 at UTC+8 (the `east` fixture's timezone),
    while UTC is still on the day before: `new`'s day and `opened:`, git's dates, close's now."""
    for var in ("GIT_AUTHOR_DATE", "GIT_COMMITTER_DATE"):
        monkeypatch.setenv(var, "2026-09-30T17:30:00Z")
    monkeypatch.setattr(sdlc, "date", _EastDay)
    monkeypatch.setattr(sdlc, "datetime", _Frozen17)
    monkeypatch.setattr(sdlc.closing, "datetime", _EastFrozen)


def _close_scenario(scenario: str, tmp_path: Path, capsys, monkeypatch) -> list[dict]:
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    _pin_clock(monkeypatch)
    root = _pushed_repo(tmp_path) if scenario == "pushed" else _repo(tmp_path)
    if scenario == "dropped":
        _dropped(root)
    else:
        _shipped(root, extra=BIG if scenario == "rerun" else None)
    runs = []
    if scenario == "rerun":
        monkeypatch.setenv("FAKE_GH_FAIL_FLAG", "--add-label")
        runs.append(_pinned(root, tmp_path, *_close(root, capsys, "001")))
        monkeypatch.delenv("FAKE_GH_FAIL_FLAG")
    runs.append(_pinned(root, tmp_path, *_close(root, capsys, "001", check=scenario == "check")))
    return runs


@pytest.mark.parametrize("scenario", ["shipped", "dropped", "check", "rerun", "pushed"])
def test_close_output_is_unchanged(tmp_path, gh, capsys, monkeypatch, east, scenario) -> None:
    """172 R4: splitting close into named steps changed nothing a person sees: the report as
    printed (its keys in order), the exit, and the commit and tree it leaves, as recorded from
    the close before the split. 188: its clock and timezone are pinned (`_pin_clock()`), at an
    hour when the local day is ahead of UTC's, so it reads the same at any hour."""
    runs = _close_scenario(scenario, tmp_path, capsys, monkeypatch)
    assert runs == json.loads(CLOSE_OUTPUT.read_text(encoding="utf-8"))[scenario]


# ---------------------------------------------------------------- where specs fail (240)

SPEC = (
    "# 001 — The thing · spec\n\n> What it does.\n\n## Requirements\n\nR1. One holds.\n\n"
    "R2. Two holds.\n\n## Design\n\nPlain.\n"
)
PLAN = "# 001 — The thing · plan\n\n> How.\n\n## Work order\n\n1. Build it.\n"


def _tier2_shipped(
    root: Path, files: dict[str, str] | None = None, approved: str | None = None,
    spec_hash: str | None = None,
) -> str:  # fmt: skip
    """A Tier 2 change, its spec and plan written, `files` beside them, shipped and committed in
    its worktree; its name. `approved` is a spec `mark-spec` marked before `SPEC` replaced it
    (307); `spec_hash` a `spec_hash:` line written as given."""
    folder = _open(root)
    intent = folder / "intent.md"
    text = intent.read_text().replace("impact:\n", "impact: none\n", 1)
    head = text.split("\n---\n", 1)[0]
    if spec_hash:
        head += f"\nspec_hash: {spec_hash}"
    body = "# 001 — The thing\n\n## Problem\n\nIt's gone.\n\n## Outcome\n\nIt's back.\n"
    text = f"{head}\n---\n\n{body}"
    intent.write_text(text.replace("tier: 1\n", "tier: 2\n", 1), encoding="utf-8")
    if approved is not None:
        (folder / "spec.md").write_text(approved, encoding="utf-8")
        assert sdlc.cmd_mark_spec(sdlc.checkout_of(folder), "001") == 0
    for rel, body in {"spec.md": SPEC, "plan.md": PLAN, **(files or {})}.items():
        (folder / rel).parent.mkdir(parents=True, exist_ok=True)
        (folder / rel).write_text(body, encoding="utf-8")
    assert _ship_all(root, folder.name.split("-")[0]) == 0
    tree = sdlc.checkout_of(folder)
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", f"ship {folder.name}")
    return folder.name


def test_close_writes_the_spec_line(tmp_path, gh, capsys, monkeypatch) -> None:
    """240 R5: a Tier 2 change's `Close` carries `Sdlc-Spec` after `Sdlc-Runtime`, measured
    from history alone; a Tier 1's and a dropped change's carry none."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    drifted = SPEC.replace("R2. Two holds.", "R2. Two holds, and more.")
    files = {
        **FACTORY_FILES,
        "runs/spec-draft.md": drifted,
        "runs/costs.jsonl": '{"session": "s", "role": "spec-writer", "model": "model-s"}\n',
    }
    name = _tier2_shipped(root, files)
    code, out = _close(root, capsys, "001")
    assert code == 0 and not _on_main(root, name), out
    body = _git(root, "log", "-1", "--format=%B", "main")
    lines = [ln for ln in body.splitlines() if ln.startswith("Sdlc-")]
    at = lines.index(
        "Sdlc-Spec: requirements=2 model=model-s revisions=0 drift=2 drift_reqs=1 drift_ids=R2 "
        "untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0 plan=1"
    )
    assert lines[at - 1].startswith("Sdlc-Runtime:") and "spec=failed" not in body

    _shipped(root, slug="other")
    code, out = _close(root, capsys, "002")
    assert code == 0, out
    assert "Sdlc-Spec" not in _git(root, "log", "-1", "--format=%B", "main"), "a Tier 1"

    folder = _open(root, "gone")
    intent = folder / "intent.md"
    text = intent.read_text().replace("tier: 1\n", "tier: 2\n", 1)
    intent.write_text(text + "\n## Dropped\n\nNo longer wanted.\n", encoding="utf-8")
    (folder / "spec.md").write_text(SPEC, encoding="utf-8")
    assert sdlc.cmd_drop(sdlc.checkout_of(folder), None) == 0
    code, out = _close(root, capsys, "003")
    assert code == 0 and out["kind"] == "dropped", out
    assert "Sdlc-Spec" not in _git(root, "log", "-1", "--format=%B", "main"), "a dropped change"


# A change built by hand, its review noted as ship's is.
HAND_FILES = {
    "findings.md": "# Findings\n\n> Nothing to fix.\n> Behaviour check: skipped, no command\n"
}


def _spec_line(root: Path) -> str:
    body = _git(root, "log", "-1", "--format=%B", "main")
    return next(ln for ln in body.splitlines() if ln.startswith("Sdlc-Spec:"))


@pytest.mark.parametrize("same", [False, True])
def test_a_hand_spec_with_a_recorded_hash_gets_drift(tmp_path, gh, capsys, monkeypatch, same):
    """307 R8: a spec written by hand and marked by `mark-spec` gets `model=hand` with drift,
    against the marked blob when the landed spec differs, and as 0 when it is the same."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    approved = SPEC if same else SPEC.replace("R2. Two holds.", "R2. Two holds, and more.")
    _tier2_shipped(root, HAND_FILES, approved=approved)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    want = (
        "Sdlc-Spec: requirements=2 model=hand drift=0 drift_reqs=0 plan=1" if same
        else "Sdlc-Spec: requirements=2 model=hand drift=2 drift_reqs=1 drift_ids=R2 plan=1"
    )  # fmt: skip
    assert _spec_line(root) == want


def test_a_hand_spec_the_factory_built_gets_drift(tmp_path, gh, capsys, monkeypatch) -> None:
    """307 R8, D1: a spec written by hand and marked, then built by the factory (a `decision.md`,
    no spec-writer), gets its drift beside the run's own fields, under `model=hand`."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    approved = SPEC.replace("R2. Two holds.", "R2. Two holds, and more.")
    _tier2_shipped(root, FACTORY_FILES, approved=approved)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert _spec_line(root) == (
        "Sdlc-Spec: requirements=2 model=hand drift=2 drift_reqs=1 drift_ids=R2 untestable=0 "
        "escalations=0 escalations_cited=0 restarts=0 restarts_cited=0 plan=1"
    )


def test_a_spec_writers_drift_ignores_a_hand_mark(tmp_path, gh, capsys, monkeypatch) -> None:
    """307 R8, D1: a spec-writer's change later marked by `mark-spec` still drifts against the
    approved `runs/spec-draft.md`, never the marked blob: the hand fallback is for no writer."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    files = {
        **FACTORY_FILES,
        "runs/spec-draft.md": SPEC.replace("R2. Two holds.", "R2. Two holds, and more."),
        "runs/costs.jsonl": '{"session": "s", "role": "spec-writer", "model": "model-s"}\n',
    }
    marked = SPEC.replace("R1. One holds.", "R1. One holds, and more.")
    _tier2_shipped(root, files, approved=marked)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert _spec_line(root) == (
        "Sdlc-Spec: requirements=2 model=model-s revisions=0 drift=2 drift_reqs=1 drift_ids=R2 "
        "untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0 plan=1"
    )


@pytest.mark.parametrize("hashed", [None, "f" * 40])
def test_a_hand_spec_without_its_approved_text_has_no_drift(
    tmp_path, gh, capsys, monkeypatch, hashed
) -> None:
    """307 R9: no `spec_hash:`, or one whose blob the object store no longer holds, writes the
    hand line alone, never a drift of 0, and close still lands."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    _tier2_shipped(root, HAND_FILES, spec_hash=hashed)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert _spec_line(root) == "Sdlc-Spec: requirements=2 model=hand plan=1"
    assert "spec=failed" not in _git(root, "log", "-1", "--format=%B", "main")


def test_close_records_a_factory_tier_2_that_landed_with_no_plan(
    tmp_path, gh, capsys, monkeypatch
) -> None:
    """597 R13: a Tier 2 the factory built, its plan left the template, closes with `plan=0` on
    `Sdlc-Spec`, the template owed by no one."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    template = (ROOT / "templates" / "plan.md").read_text(encoding="utf-8")
    files = {**FACTORY_FILES, "runs/builder.sessions": "s1\n", "plan.md": template}
    _tier2_shipped(root, files)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    assert _spec_line(root).endswith(" restarts_cited=0 plan=0"), _spec_line(root)


def test_a_spec_line_that_fails_never_stops_close(tmp_path, gh, capsys, monkeypatch) -> None:
    """240 R5: a raise costs the line alone, and the coverage says `spec=failed`."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    root = _repo(tmp_path)
    name = _tier2_shipped(root, FACTORY_FILES)

    def broken(*_):
        raise RuntimeError("a record shape nobody planned for")

    monkeypatch.setattr(sdlc.run_records, "spec_counts", broken)
    code, out = _close(root, capsys, "001")
    assert code == 0 and not _on_main(root, name), out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert "Sdlc-Spec" not in body and "Sdlc-Runtime:" in body
    assert sdlc.metrics.parse_trailers(body)["coverage"].endswith(" spec=failed")


# ---------------------------------------------------------------- the machine (372)

MACHINE = {"cores": 8, "mem_gb": 16, "arch": "arm64"}


def test_close_records_the_machine_on_every_landed_change(tmp_path, gh, capsys, monkeypatch):
    """372 R6: a change built by hand and one the factory built each land with `Sdlc-Machine` as
    the last of the lines measuring writes, after any `Sdlc-Use` and right before close's own
    `Sdlc-Base`; a dropped change's `Drop` commit carries none."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "machine_facts", lambda: dict(MACHINE))
    want = sdlc.metrics.machine_trailer(MACHINE)
    use = json.dumps({"step": "gate", "kind": "gate", "level": "normal",
                      "since": "2026-10-01T10:00:00Z", "until": "2026-10-01T10:01:40Z",
                      "wall": 100, "cpu": 600, "peak_kb": 2048, "share": 12, "weight": 4,
                      "nested": 0, "pool": 8}) + "\n"  # fmt: skip
    for way, make in (
        ("hand", _shipped),
        ("factory", lambda r: _factory_shipped(r, {**FACTORY_FILES,
                                                    "runs/machine-use.jsonl": use})),
    ):  # fmt: skip
        (tmp_path / way).mkdir()
        root = _repo(tmp_path / way)
        name = make(root)
        code, out = _close(root, capsys, name.split("-")[0])
        assert code == 0, out
        lines = _git(root, "log", "-1", "--format=%B", "main").strip().splitlines()
        assert lines.count(want) == 1, (way, lines)
        at = lines.index(want)
        assert lines[at + 1].startswith(f"{sdlc.BASE_KEY}:"), (way, lines)
        assert not any(ln.startswith("Sdlc-Use:") for ln in lines[at:]), (way, lines)
        if way == "factory":
            assert lines[at - 1].startswith("Sdlc-Use:"), lines
    (tmp_path / "dropped").mkdir()
    root = _repo(tmp_path / "dropped")
    name = _dropped(root)
    code, out = _close(root, capsys, name.split("-")[0])
    assert code == 0, out
    body = _git(root, "log", "-1", "--format=%B", "main")
    assert body.startswith("Drop ") and "Sdlc-Machine" not in body, body


def test_a_machine_reading_that_fails_leaves_every_other_line(tmp_path, gh, monkeypatch):
    """372 R7: a partial reading writes the facts it has and `machine=partial`; none read writes
    no line and `machine=none`; a reading that raises writes no line and `machine=failed`; and in
    every case every other line is exactly as it would have been."""
    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    monkeypatch.setattr(sdlc.closing, "datetime", _Frozen)
    root = _repo(tmp_path)
    name = _shipped(root)

    def measured(facts) -> tuple[list[str], list[str]]:
        monkeypatch.setattr(sdlc.closing, "machine_facts", facts)
        lines = _measure(root, name)[1]
        rest = [re.sub(r" machine=\w+", "", ln) for ln in lines
                if not ln.startswith("Sdlc-Machine:")]  # fmt: skip
        return [ln for ln in lines if ln.startswith("Sdlc-Machine:")], rest

    def coverage(facts) -> str:
        monkeypatch.setattr(sdlc.closing, "machine_facts", facts)
        return _measure(root, name)[0]["coverage"]

    line, whole = measured(lambda: dict(MACHINE))
    assert line == [sdlc.metrics.machine_trailer(MACHINE)]
    assert "machine=" not in coverage(lambda: dict(MACHINE))

    partial = {"cores": 8, "mem_gb": None, "arch": "arm64"}
    line, rest = measured(lambda: dict(partial))
    assert line == ["Sdlc-Machine: cores=8 arch=arm64"] and rest == whole
    assert coverage(lambda: dict(partial)).endswith(" machine=partial")
    [said] = [ln for ln in _measure(root, name)[1] if ln.startswith("Sdlc-Coverage:")]
    assert said.endswith(" machine=partial"), said

    nothing = {"cores": None, "mem_gb": None, "arch": None}
    line, rest = measured(lambda: dict(nothing))
    assert line == [] and rest == whole
    assert coverage(lambda: dict(nothing)).endswith(" machine=none")

    def boom():
        raise RuntimeError("unreadable")

    line, rest = measured(boom)
    assert line == [] and rest == whole
    assert coverage(boom).endswith(" machine=failed")


def test_sync_and_close_keep_the_filed_text(tmp_path, gh, capsys) -> None:
    """585 R8: on a change's issue someone filed, two syncs and close's archive rewrite only the
    text above `<!-- sdlc:filed -->`, leaving the mark and the filer's body after it exactly as
    `adopt()` wrote them, and the archive reads back as archived."""
    import intents
    import test_register_github as trg

    root, folder = trg._taken(tmp_path, capsys)
    intents.write(folder / "intent.md")
    mark = sdlc.register_github.FILED_MARK
    kept = f"{mark}\n{trg.FILED_BODY}"
    for _ in range(2):
        capsys.readouterr()
        assert sdlc.cmd_sync(root, "010") == 0, capsys.readouterr()
        body = _issue(gh, 10)["body"]
        assert mark + body.partition(mark)[2] == kept, body
        assert body.startswith("<!-- sdlc:010-keep-pins -->"), body
    change = sdlc._tracker_change(root, folder)
    assert change["keep_from"] == mark
    tracker = sdlc.tracker(root, sdlc.load_config(root)[0])
    url, why = tracker.archive(change)
    assert why is None and url.endswith("/issues/10"), why
    body = _issue(gh, 10)["body"]
    assert mark + body.partition(mark)[2] == kept, body
    assert body.startswith(change["body"].rstrip("\n") + "\n\n" + mark), body


# ---------------------------------------------------------------- the register's history (590)


def _commented(gh, n: int, *comments: tuple[int, str, str, str]) -> None:
    """Issue `n` on the fake GitHub holding `comments`, each (id, body, created, updated)."""
    state = gh()
    state["issues"].append({
        "number": n, "title": f"Holder {n}", "url": f"https://github.com/o/r/issues/{n}",
        "state": "OPEN", "labels": [{"name": "sdlc:idea"}], "body": "", "reason": None,
        "assignees": [], "blockedBy": [],
        "comments": [{"body": body, "author": {"login": "pat"}, "authorAssociation": "MEMBER",
                      "createdAt": made, "updatedAt": edited,
                      "url": f"https://github.com/o/r/issues/{n}#issuecomment-{cid}"}
                     for cid, body, made, edited in comments],
    })  # fmt: skip
    Path(os.environ["FAKE_GH_STATE"]).write_text(json.dumps(state), encoding="utf-8")


def test_register_history_joins_pages_and_passes_since(tmp_path, gh, monkeypatch) -> None:
    """590 R3: one paginated read of the repo's issue comments since a time, its pages joined
    whatever `gh` prints between them, each comment as core reads it; a failure says why."""
    root = _repo(tmp_path)
    _commented(gh, 7, (1, "old", "2026-11-01T00:00:00Z", "2026-11-01T00:00:00Z"),
               (2, "edited", "2026-11-01T00:00:00Z", "2026-12-02T00:00:00Z"),
               (3, "new", "2026-12-03T00:00:00Z", "2026-12-03T00:00:00Z"))  # fmt: skip
    _commented(gh, 8, (4, "newer", "2026-12-04T00:00:00Z", "2026-12-04T00:00:00Z"))
    monkeypatch.setenv("FAKE_GH_PAGE", "2")
    found, why = _github(root).register_history("2026-12-01T00:00:00Z")
    assert why is None
    assert [(c["issue"], c["id"], c["body"]) for c in found] == [
        (7, 2, "edited"), (7, 3, "new"), (8, 4, "newer"),
    ]  # fmt: skip
    assert found[0] == {
        "issue": 7, "id": 2, "author": "pat", "association": "MEMBER", "body": "edited",
        "created": "2026-11-01T00:00:00Z", "updated": "2026-12-02T00:00:00Z",
    }  # fmt: skip
    asked = [c for c in gh()["calls"] if c[:1] == ["api"]]
    assert len(asked) == 1 and "--paginate" in asked[0]
    assert any("since=2026-12-01T00:00:00Z" in a for a in asked[0])
    monkeypatch.setenv("FAKE_GH_FAIL", "comments")
    assert _github(root).register_history(None) == (None, "boom")


def _rendered(root: Path, name: str) -> str:
    """The issue body `render_issue()` gives the change `name`, in its worktree."""
    folder = root / ".claude" / "worktrees" / name / ".sdlc" / "work" / name
    rendered = sdlc.render_issue(root, folder, sdlc.load_change(folder, root), None, None)
    return rendered[1]


def test_a_dropped_change_s_issue_carries_the_drop_line(tmp_path, gh) -> None:
    """590 R13: a dropped change's issue says how far it got and the proposed intents it opened
    on the line after its marker, only `I<n>` ids kept; a shipped one's says nothing; and
    `issue_drop()` reads it back, with the reason under its intent's `Dropped`."""
    root = _repo(tmp_path)
    name = _dropped(root, at="build")
    intent = root / ".claude" / "worktrees" / name / ".sdlc" / "work" / name / "intent.md"
    intent.write_text(intent.read_text().replace("depends_on:", "proposed: [I3, x9]\ndepends_on:"))
    body = _rendered(root, name)
    lines = body.splitlines()
    assert lines[0] == f"<!-- sdlc:{name} -->"
    assert lines[1] == "<!-- sdlc:dropped reached=build proposed=I3 -->"
    shipped = _shipped(root, "other")
    assert "sdlc:dropped" not in _rendered(root, shipped)
    issue = {
        "number": 1, "title": "The thing", "body": body, "stateReason": "NOT_PLANNED",
        "labels": [{"name": "sdlc"}, {"name": "tier: 1"}, {"name": "stage: dropped"}],
        "createdAt": "2026-11-01T10:00:00Z", "closedAt": "2026-11-04T10:00:00Z", "comments": [],
    }  # fmt: skip
    rec = sdlc.issue_drop(issue)
    assert {k: rec[k] for k in ("name", "dropped_at", "proposed", "reason", "tier")} == {
        "name": name, "dropped_at": "build", "proposed": ["I3"],
        "reason": "The drafts it reopens are gone.", "tier": 1,
    }  # fmt: skip
    old = {**issue, "body": body.replace(lines[1] + "\n", "", 1)}
    assert (sdlc.issue_drop(old)["dropped_at"], sdlc.issue_drop(old)["proposed"]) == ("unknown", [])


def _intent_comment(name: str, reason: str, assoc: str, who: str) -> dict:
    """A comment holding change `name`'s `intent.md` block, its `Dropped` reason `reason`, as
    `gh issue list --json comments` gives one."""
    body = (
        f"<!-- sdlc:{name}:intent.md -->\n<details>\n<summary><b>intent.md</b></summary>\n\n"
        f"#### Dropped\n\n{reason}\n\n</details>\n"
    )
    return {"body": body, "authorAssociation": assoc, "author": {"login": who},
            "createdAt": "2026-11-04T10:00:00Z"}  # fmt: skip


def test_a_drop_s_reason_is_read_from_a_member_s_comment_alone(tmp_path, gh) -> None:
    """590 patch R1: the tracker hands each comment of a dropped change's issue over with its
    `association` and no login, and `issue_drop()` reads the reason only from a comment by an
    `OWNER`, `MEMBER` or `COLLABORATOR`: anyone else's, though it copies the marker, is never
    read."""
    import issue_history as h

    root = _repo(tmp_path)
    name = "001-reopen-drafts"
    body = f"<!-- sdlc:{name} -->\n<!-- sdlc:dropped reached=build proposed=- -->\n| Tier |\n"
    h.seed(tmp_path, [h.issue(
        1, "Reopen drafts", ["sdlc", "tier: 1", "stage: dropped"], [
            _intent_comment(name, "Anyone's reason.", "NONE", "drive-by"),
            _intent_comment(name, "The drafts it reopens are gone.", "MEMBER", "zq-member"),
        ], body, "CLOSED", "not planned", h.at("2026-11-01"), h.at("2026-11-04"))])  # fmt: skip
    (issue,), why = _github(root).dropped_issues()
    assert why is None
    assert [set(c) for c in issue["comments"]] == [{"association", "body"}] * 2
    assert [c["association"] for c in issue["comments"]] == ["NONE", "MEMBER"]
    assert sdlc.issue_drop(issue)["reason"] == "The drafts it reopens are gone."
    untrusted = {**issue, "comments": issue["comments"][:1]}
    assert sdlc.issue_drop(untrusted)["reason"] == ""


# ---------------------------------------------------------------- the folder read once (672)

HELD = "# held\n\n## [2026-10-02-1] [idea] Page the drafts\n\nCarried forward.\n"


def _named_runs(monkeypatch, name: str) -> list[tuple[str, ...]]:
    """Each git process from here on whose argv names a file of change `name`'s folder."""
    ran: list[tuple[str, ...]] = []
    real = subprocess.run

    def run(argv, *a, **k):
        if argv and argv[0] == "git" and any(f"/{name}/" in str(x) for x in argv):
            ran.append(tuple(str(x) for x in argv[3:]))
        return real(argv, *a, **k)

    monkeypatch.setattr(subprocess, "run", run)
    return ran


def test_close_reads_its_intent_and_entries_once_after_the_merge(
    tmp_path, capsys, monkeypatch
) -> None:
    """672 R17: over one local close, the change's `intent.md` and `entries.md` are each read at
    most twice: by the branch's name before the lock (the refusals), and once at the commit
    `_step_verify()` read; every later reader takes that text."""
    root = _repo(tmp_path, github=False)
    name = _shipped(root, extra={"entries.md": HELD})
    tip = _git(root, "rev-parse", f"refs/heads/{name}")
    ran = _named_runs(monkeypatch, name)
    code, out = _close(root, capsys, "001")
    assert code == 0, out
    for file in ("intent.md", sdlc.ENTRIES):
        reads = [a for a in ran if a[0] == "show" and a[-1].endswith(f"/{name}/{file}")]
        assert len(reads) <= 2, (file, reads)
        assert any(a[-1].startswith(f"{tip}:") for a in reads), (file, reads)
    assert "2026-10-02-1" in (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")


def test_close_s_own_moments_stay_their_own_reads(tmp_path, capsys, monkeypatch) -> None:
    """672 R18: the base branch's tip read as `before`, the read that feeds the start ref, and the
    register at `HEAD` under the lock each run once in one close, none taken from a read before."""
    import traceback

    root = _repo(tmp_path, github=False)
    name = _shipped(root, extra={"entries.md": HELD})
    ran: list[tuple[frozenset, tuple[str, ...]]] = []
    real = subprocess.run
    closing_py = str(ROOT / "scripts" / "closing.py")

    def run(argv, *a, **k):
        if argv and argv[0] == "git":
            under = frozenset(f.name for f in traceback.extract_stack() if f.filename == closing_py)
            ran.append((under, tuple(str(x) for x in argv[3:])))
        return real(argv, *a, **k)

    monkeypatch.setattr(subprocess, "run", run)
    code, out = _close(root, capsys, "001")
    assert code == 0, out

    def count(step: str, argv: tuple[str, ...]) -> int:
        return sum(step in under and args == argv for under, args in ran)

    assert count("_run_close_steps", ("rev-parse", "main")) == 1, "before"
    assert count("_close_preview", ("rev-parse", "--verify", "-q", "main")) == 1, "the start's tip"
    assert count("_close_commit", ("show", "HEAD:.sdlc/work/inbox.md")) == 1, "under the lock"
    assert name in _git(root, "log", "-1", "--format=%s")


def _same_shipped(where: Path, monkeypatch) -> Path:
    """A repo with one change shipped, its every commit dated alike, so two built this way hold
    the same commits."""
    where.mkdir()
    with monkeypatch.context() as m:
        for key in ("GIT_AUTHOR_DATE", "GIT_COMMITTER_DATE"):
            m.setenv(key, "2026-10-02T12:00:00+00:00")
        root = _repo(where, github=False)
        _config(root, "[metrics]\ntranscripts = false\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "config")
        _shipped(root, extra={"entries.md": HELD})
    return root


def test_the_kept_reads_change_no_byte_of_the_close_commit(tmp_path, capsys, monkeypatch) -> None:
    """672 R19: the same change closed in two like repos, once with the kept reads and once with
    each read by the branch's name, as before, gives the same `Close` message and tree."""

    class Fixed(datetime):
        @classmethod
        def now(cls, tz=None):
            return datetime(2026, 10, 3, 9, 0, tzinfo=UTC)

    monkeypatch.setattr(sdlc.closing, "datetime", Fixed)
    made = []
    for kept in (True, False):
        root = _same_shipped(tmp_path / str(kept), monkeypatch)
        with monkeypatch.context() as m:
            m.chdir(root)
            if not kept:
                m.setattr(sdlc.closing, "_kept", sdlc.closing._read_by_name)
            code, out = _close(root, capsys, "001")
        assert code == 0, out
        made.append((_git(root, "log", "-1", "--format=%B", "main"),
                     _git(root, "rev-parse", "main^{tree}")))  # fmt: skip
    assert made[0][0].startswith("Close ") and "Sdlc-" in made[0][0]
    assert made[0] == made[1]


@pytest.mark.parametrize("said, role", [
    ("ADMIN", "admin"), ("MAINTAIN", "maintain"), ("WRITE", "write"), ("TRIAGE", "triage"),
    ("READ", "read"), ("OWNER", None), ("", None), ("fail", None), ("signed out", None),
    ("not json", None), ("timeout", None),
])  # fmt: skip
def test_permission_reads_the_viewer_s_role_and_nothing_else_counts(
    tmp_path, gh, monkeypatch, said, role
) -> None:
    """682 R4: the GitHub tracker's `permission()` reads the signed-in account's role on the repo
    from one `gh repo view --json viewerPermission` given its timeout: one of GitHub's five roles,
    or None with why for another value, a failed or signed-out `gh`, a timeout, or no JSON."""
    (tmp_path / "gh.json").write_text(
        json.dumps({"issues": [], "calls": [], "role": said}), encoding="utf-8"
    )
    found = sdlc._tracker_module("github").make(tmp_path, {"archive": {"target": "github"}})
    if said == "timeout":

        def hangs(self, *args, stdin=None, timeout=None):
            raise subprocess.TimeoutExpired(["gh", *args], timeout)

        monkeypatch.setattr(type(found), "_gh", hangs)
    answer = found.permission(7.0)
    assert answer["role"] == role and set(answer) == {"role", "why"}, answer
    assert (answer["why"] is None) is (role is not None), answer
    if said == "timeout":
        assert "timed out" in answer["why"], answer
        return
    calls = [c for c in gh()["calls"] if c[:2] == ["repo", "view"]]
    assert calls == [["repo", "view", "--json", "viewerPermission"]], calls


# -------------------------------------------------------------- a pull request's named checks (708)


@pytest.mark.portable
def test_proposal_of_reads_each_check_by_its_name() -> None:
    """708 R6: `check_runs` keys a check run by its `name` and a commit status by its `context`,
    each reduced by `checks_state()`'s rule, so a run and a status of one name are both read."""
    github = sdlc._tracker_module("github")
    pr = {"number": 7, "url": "u", "state": "OPEN", "statusCheckRollup": [
        {"__typename": "CheckRun", "name": "check", "status": "COMPLETED", "conclusion": "SUCCESS"},
        {"__typename": "StatusContext", "context": "check", "state": "FAILURE"},
        {"__typename": "CheckRun", "name": "lint", "status": "IN_PROGRESS", "conclusion": ""},
        {"__typename": "StatusContext", "context": "deploy", "state": "SUCCESS"},
    ]}  # fmt: skip
    said = github.proposal_of(pr)
    assert said["check_runs"] == {"check": "failing", "lint": "pending", "deploy": "passing"}
    assert said["checks"] == "failing", "the one-word rollup is kept as it was"
    assert github.proposal_of({**pr, "statusCheckRollup": []})["check_runs"] == {}


RUN_LINK = "https://github.com/o/r/actions/runs/1/job/2"
STATUS_LINK = "https://ci.example.com/build/9"


@pytest.mark.portable
def test_proposal_of_links_each_failing_check_by_its_name() -> None:
    """688: `check_links` gives each failing check its own address, a check run's `detailsUrl` or
    a commit status's `targetUrl`, from the first failing entry of its name; a passing or pending
    check has none, and an address with whitespace, another scheme, over 500 characters or no
    value is left out."""
    github = sdlc._tracker_module("github")

    def run(name, conclusion, url):
        return {"__typename": "CheckRun", "name": name, "status": "COMPLETED",
                "conclusion": conclusion, "detailsUrl": url}  # fmt: skip

    def status(name, state, url):
        return {"__typename": "StatusContext", "context": name, "state": state, "targetUrl": url}

    rollup = [
        run("check", "SUCCESS", "https://github.com/o/r/actions/runs/1/job/1"),
        run("check", "FAILURE", RUN_LINK),
        run("check", "FAILURE", "https://github.com/o/r/actions/runs/1/job/3"),
        status("ci", "ERROR", STATUS_LINK),
        run("lint", "SUCCESS", "https://github.com/o/r/actions/runs/1/job/4"),
        run("docs", None, "https://github.com/o/r/actions/runs/1/job/5") | {"status": "QUEUED"},
        run("newline", "FAILURE", RUN_LINK + "\nGATE: PASS"),
        run("scheme", "FAILURE", "http://ci.example.com/build/9"),
        run("script", "FAILURE", "javascript:alert(1)"),
        status("long", "FAILURE", "https://ci.example.com/" + "a" * 480),
        run("empty", "FAILURE", ""),
        run("none", "FAILURE", None),
        {
            "__typename": "CheckRun",
            "name": "absent",
            "status": "COMPLETED",
            "conclusion": "FAILURE",
        },
    ]
    said = github.proposal_of(
        {"number": 7, "url": "u", "state": "OPEN", "statusCheckRollup": rollup}
    )
    assert said["check_links"] == {"check": RUN_LINK, "ci": STATUS_LINK}, said["check_links"]
    assert said["check_runs"]["newline"] == "failing", "the word is kept whatever its link"
    assert github.proposal_of({"number": 7, "url": "u", "state": "OPEN"})["check_links"] == {}
    exact = "https://ci.example.com/" + "a" * (500 - len("https://ci.example.com/"))
    assert github.check_links([status("edge", "FAILURE", exact)]) == {"edge": exact}


PUSHED = "a" * 40


@pytest.mark.portable
@pytest.mark.parametrize(
    "answer, states, gate",
    [
        ({"state": "open", "head": PUSHED, "check_runs": {"check": "passing", "lint": "passing"}},
         {"check": "passing", "lint": "passing"}, "passed"),
        ({"state": "open", "head": PUSHED, "check_runs": {"check": "passing", "lint": "failing"}},
         {"check": "passing", "lint": "failing"}, "red"),
        ({"state": "open", "head": PUSHED, "check_runs": {"check": "passing", "lint": "pending"}},
         {"check": "passing", "lint": "pending"}, "waiting"),
        ({"state": "merged", "head": PUSHED, "check_runs": {"check": "passing"}},
         {"check": "passing", "lint": "missing"}, "waiting"),
        ({"state": "open", "head": "b" * 40, "check_runs": {"check": "passing", "lint": "passing"}},
         {"check": "unknown", "lint": "unknown"}, "waiting"),
        ({"state": "open", "head": PUSHED}, {"check": "unknown", "lint": "unknown"}, "waiting"),
        ({"state": "unknown", "head": None, "check_runs": None},
         {"check": "unknown", "lint": "unknown"}, "waiting"),
        (None, {"check": "unknown", "lint": "unknown"}, "waiting"),
    ],
)  # fmt: skip
def test_a_named_check_passes_only_when_read_passing_on_the_pushed_head(answer, states, gate):
    """708 R6: each named check's state on the commit close pushed, and `passed` only when every
    one is `passing`: `missing`, `unknown`, an unread pull request, a head that moved or a
    tracker giving no `check_runs` never makes it."""
    assert sdlc.land_change.pr_gate(["check", "lint"], answer, PUSHED) == (states, gate)


@pytest.mark.portable
@pytest.mark.parametrize(
    "answer, links",
    [
        ({"state": "open", "head": PUSHED, "check_links": {"lint": RUN_LINK, "other": STATUS_LINK}},
         {"lint": RUN_LINK}),
        ({"state": "merged", "head": PUSHED, "check_links": {"lint": RUN_LINK, "check": 7}},
         {"lint": RUN_LINK}),
        ({"state": "open", "head": "b" * 40, "check_links": {"lint": RUN_LINK}}, {}),
        ({"state": "unknown", "head": PUSHED, "check_links": {"lint": RUN_LINK}}, {}),
        ({"state": "open", "head": PUSHED, "check_links": [RUN_LINK]}, {}),
        ({"state": "open", "head": PUSHED}, {}),
        (None, {}),
    ],
)  # fmt: skip
def test_a_named_check_s_link_is_reported_only_on_the_pushed_head(answer, links) -> None:
    """688: close's `pr_check_links` are the tracker's `check_links` for the named checks alone,
    each a text, and none unless the pull request was read on the commit close pushed."""
    assert sdlc.land_change.pr_check_links(["check", "lint"], answer, PUSHED) == links


@pytest.mark.portable
def test_the_required_checks_are_read_from_rulesets_and_protection() -> None:
    """708 R12: a ruleset's `required_status_checks` rule names its checks by `context`; classic
    protection by `contexts` and by each of `checks`; anything else names none."""
    github = sdlc._tracker_module("github")
    rules = [
        {"type": "pull_request", "parameters": {}},
        {"type": "required_status_checks", "parameters": {"required_status_checks": [
            {"context": "check", "integration_id": 15368}, {"context": "lint"},
        ]}},
        {"type": "required_status_checks", "parameters": {"required_status_checks": [
            {"context": "docs"},
        ]}},
        "junk",
    ]  # fmt: skip
    assert github.ruled_checks(rules) == {"check", "lint", "docs"}
    assert github.ruled_checks([{"type": "required_status_checks"}]) == set()
    assert github.ruled_checks({"message": "nope"}) == set()
    protection = {"contexts": ["check"], "checks": [{"context": "check"}, {"context": "e2e"}]}
    assert github.protected_checks(protection) == {"check", "e2e"}
    assert github.protected_checks({"contexts": None}) == set()
