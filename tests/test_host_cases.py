"""313: a host's own skills' cases, declared in its base branch's `[cases]`.

A host's `scope` and `run` are faked by one neutral script (`fake-cases`), run by the interpreter
running the tests, which logs each call (its argv and where it ran) and prints what the test sets in
the environment: no paid run, and nothing about any host. Not `portable`: the commands run through
`sh`, as `_sh()` runs a host's.
"""

from __future__ import annotations

import importlib.util
import json
import re
import shlex
import subprocess
import sys
import tomllib
import types
from pathlib import Path

import intents
import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("sdlc_host_cases", ROOT / "scripts" / "sdlc.py")
sdlc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sdlc)

FAKE = """\
import json, os, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
try:
    import casemap
except ImportError:
    casemap = None
said = getattr(casemap, "SAID", {})
kind = sys.argv[1]
entry = {"kind": kind, "argv": sys.argv[2:], "cwd": Path.cwd().resolve().as_posix(),
         "files": sorted(os.listdir("."))}
if kind == "run":
    entry["scope_json"] = (Path(sys.argv[-1]) / "scope.json").is_file()
with open(os.environ["FAKE_LOG"], "a", encoding="utf-8") as f:
    f.write(json.dumps(entry) + "\\n")
if os.environ.get("FAKE_WRITE"):
    Path(os.environ["FAKE_WRITE"]).write_text("left behind\\n", encoding="utf-8")
if kind.startswith("scope"):
    if os.environ.get("FAKE_GRANDCHILD"):
        child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(30)"])
        Path(os.environ["FAKE_GRANDCHILD"]).write_text(str(child.pid), encoding="utf-8")
    time.sleep(float(os.environ.get("FAKE_SCOPE_SLEEP", "0")))
    sys.stdout.write(said.get("scope", os.environ.get("FAKE_SCOPE", "")))
    sys.exit(int(os.environ.get("FAKE_SCOPE_EXIT", "0")))
sys.stdout.write(said.get("run", os.environ.get("FAKE_RUN", "")))
sys.exit(int(os.environ.get("FAKE_RUN_EXIT", "0")))
"""
# The change's own copy of a script: the same fake, but logging a kind no test asks for as the
# base branch's, so a call of it shows.
CHANGED = FAKE.replace("kind = sys.argv[1]", 'kind = "changed-" + sys.argv[1]')
SCOPE = {
    "skills": ["drafts"],
    "cases": [{"name": "reopen-drafts", "suite": "drafts", "allowance": 1},
              {"name": "keep-one-draft", "suite": "drafts", "allowance": 2}],
    "cap_usd": 2,
}  # fmt: skip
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


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    )
    return out.stdout.strip()


def _cases_table(fake: Path, kind: str = "scope") -> str:
    call = f"{shlex.quote(Path(sys.executable).as_posix())} {shlex.quote(fake.as_posix())}"
    return (f'[cases]\nscope = "{call} {kind} {{base}} {{checkout}}"\n'
            f'run = "{call} run {{base}} {{checkout}} {{out}}"\n')  # fmt: skip


def _tools_table(scope: str = "tools/cases", run: str = "tools/cases") -> str:
    """`[cases]` running scripts in the repo's `tools/`, by the interpreter running the tests."""
    call = shlex.quote(Path(sys.executable).as_posix())
    return (f'[cases]\nscope = "{call} {scope} scope {{base}} {{checkout}}"\n'
            f'run = "{call} {run} run {{base}} {{checkout}} {{out}}"\n')  # fmt: skip


def _write(root: Path, files: dict[str, str]) -> None:
    for rel, text in files.items():
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.is_symlink() or target.exists():
            target.unlink()
        if text.startswith("->"):
            target.symlink_to(text[2:])
        else:
            target.write_text(text, encoding="utf-8")


class Host(types.SimpleNamespace):
    root: Path  # the main checkout
    tree: Path  # the change's worktree
    folder: Path  # its folder
    fake: Path
    log: Path

    def calls(self, kind: str | None = None) -> list[dict]:
        lines = self.log.read_text(encoding="utf-8").splitlines() if self.log.is_file() else []
        found = [json.loads(line) for line in lines]
        return [c for c in found if kind is None or c["kind"].startswith(kind)]


def _host(tmp_path: Path, monkeypatch, config: str | None = "", branch_config: str | None = None,
          evals: bool = False, files: dict[str, str] | None = None,
          changed: dict[str, str] | None = None) -> Host:  # fmt: skip
    """A host repo whose main commits `config` (`[cases]` pointing at the fake when "") and
    `files`, and change 001 in its own worktree, touching `skills/drafts/SKILL.md`, with
    `branch_config` and `changed` committed on its branch when given. A value starting `->` is a
    symlink to the rest."""
    tmp_path.mkdir(parents=True, exist_ok=True)
    fake = tmp_path / "fake-cases"
    fake.write_text(FAKE, encoding="utf-8")
    log = tmp_path / "calls.jsonl"
    monkeypatch.setenv("FAKE_LOG", str(log))
    monkeypatch.setenv("FAKE_SCOPE", json.dumps(SCOPE))
    root = tmp_path / "repo"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    if evals:
        (root / "evals" / "ship-basic").mkdir(parents=True)
        (root / "evals" / "ship-basic" / "prompt.md").write_text("ship\n", encoding="utf-8")
        (root / "evals" / "ship-basic" / "case.yaml").write_text("tags: [ship]\n", encoding="utf-8")
    table = _cases_table(fake) if config == "" else config
    if table is not None:
        (root / ".sdlc" / "config.toml").write_text(table, encoding="utf-8")
    _write(root, files or {})
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    tree = root / ".claude" / "worktrees" / "001-reopen-drafts"
    _git(root, "worktree", "add", "-q", "-b", "001-reopen-drafts", str(tree))
    folder = tree / ".sdlc" / "work" / "001-reopen-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(INTENT, encoding="utf-8")
    (tree / "skills" / "drafts").mkdir(parents=True)
    (tree / "skills" / "drafts" / "SKILL.md").write_text("drafts\n", encoding="utf-8")
    if branch_config is not None:
        (tree / ".sdlc").mkdir(exist_ok=True)
        (tree / ".sdlc" / "config.toml").write_text(branch_config, encoding="utf-8")
    _write(tree, changed or {})
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "work")
    return Host(root=root, tree=tree, folder=folder, fake=fake, log=log)


def _report(h: Host) -> dict:
    return sdlc._cases_report(h.tree, h.folder)


def _json(capsys) -> dict:
    return json.loads(capsys.readouterr().out)


# ---------------------------------------------------------------- R3, R4, R5: which suite, if any


def _spy(monkeypatch) -> list[list[str]]:
    """Every argv `subprocess.run` starts in the script, run as it would be."""
    started: list[list[str]] = []
    real = sdlc.subprocess.run

    def run(argv, *a, **kw):
        started.append(list(argv))
        return real(argv, *a, **kw)

    monkeypatch.setattr(sdlc.subprocess, "run", run)
    return started


def test_a_host_without_cases_reads_as_today_and_runs_no_command(
    tmp_path, monkeypatch, capsys
) -> None:
    """R3: no `[cases]`: `available: false`, the same skip from `run-cases`, and nothing started
    by the report or by `preflight` but git's own reads."""
    h = _host(tmp_path, monkeypatch, config=None)
    started = _spy(monkeypatch)
    assert _report(h) == {"available": False}
    assert sdlc.cmd_preflight(h.tree, "001") in (0, 1)
    assert _json(capsys)["cases"] == {"available": False}
    assert {a[0] for a in started} == {"git"}, started
    assert sdlc.cmd_run_cases(h.tree, "001") == 0
    assert _json(capsys) == {"skipped": "this repo has no skill cases"}
    assert h.calls() == []


def test_a_change_cant_add_its_own_cases(tmp_path, monkeypatch) -> None:
    """R4: `[cases]` on the change's branch alone is never read."""
    h = _host(tmp_path, monkeypatch, config=None, branch_config=_cases_table(tmp_path / "x"))
    assert _report(h) == {"available": False}
    assert h.calls() == []


def test_a_change_editing_its_scope_still_runs_the_base_branchs(tmp_path, monkeypatch) -> None:
    """R4: the base branch's `scope` runs, never the one the change's branch rewrote."""
    h = _host(tmp_path, monkeypatch, branch_config=_cases_table(tmp_path / "fake-cases", "scope-b"))
    assert _report(h)["scope"] == ["reopen-drafts", "keep-one-draft"]
    assert [c["kind"] for c in h.calls()] == ["scope"]


def test_an_unreadable_base_config_is_no_cases(tmp_path, monkeypatch) -> None:
    """R4: a base config that won't parse leaves `[cases]` unset."""
    h = _host(tmp_path, monkeypatch, config=_cases_table(tmp_path / "fake-cases") + "[[nope\n")
    assert _report(h) == {"available": False}


def test_the_plugins_own_repo_keeps_its_suite(tmp_path, monkeypatch) -> None:
    """R5, R9: in the plugin's own repo with `evals/`, the `evals/` path, with its cap, even with
    `[cases]` set on the base branch; the host's `scope` never runs, and (325 R13) no base tree is
    made."""
    h = _host(tmp_path, monkeypatch, evals=True)
    monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
    made = _spy_trees(monkeypatch)
    report = _report(h)
    assert report["cases"] == {"ship-basic": ["ship"]} and "source" not in report
    assert report["scope"] == [] and report["cap_usd"] == 5
    assert h.calls() == [] and made == []
    assert sdlc.has_cases(h.root) is True


@pytest.mark.parametrize("dropped", ["run = ", "scope = "])
def test_a_half_set_table_runs_nothing(tmp_path, monkeypatch, dropped) -> None:
    """R2: `scope` without `run`, or `run` without `scope`, reads as no `[cases]`: a table that
    parses, so it is unset for being half-set, never for failing to parse."""
    whole = _cases_table(tmp_path / "fake-cases").splitlines(keepends=True)
    half = "".join(line for line in whole if not line.startswith(dropped))
    assert tomllib.loads(half)["cases"].keys() == {"scope", "run"} - {dropped.split()[0]}
    h = _host(tmp_path, monkeypatch, config=half)
    assert _report(h) == {"available": False}
    assert h.calls() == [] and sdlc.has_cases(h.root) is False
    assert sdlc.CASES_HALF in sdlc.load_config(h.root)[1]


# ---------------------------------------------------------------- R6, R7, R8, R9: the scope


EMPTY = json.dumps({"skills": [], "cases": [], "cap_usd": 0})
TOOLS = {"tools/cases": FAKE, "tools/casemap.py": "SAID = {}\n"}


def test_the_scope_runs_from_the_base_tree(tmp_path, monkeypatch) -> None:
    """R1: one run, from a fresh checkout of the base branch's tip, `{base}` the merge base
    `changed_paths()` diffs from and `{checkout}` the change's checkout; a file only the change
    adds isn't there. The report carries the skills, the cases in order, each one's suite and
    allowance, and the cap."""
    h = _host(tmp_path, monkeypatch)
    report = _report(h)
    base = sdlc.changed_paths(h.tree, "main")[0]
    [call] = h.calls()
    assert call["argv"] == [base, h.tree.as_posix()]
    assert call["cwd"] not in (h.tree.resolve().as_posix(), h.root.resolve().as_posix())
    assert "README.md" in call["files"] and "skills" not in call["files"], call
    assert report == {
        "available": True, "source": "host", "skills": ["drafts"],
        "scope": ["reopen-drafts", "keep-one-draft"],
        "cases": {"reopen-drafts": {"suite": "drafts", "allowance": 1},
                  "keep-one-draft": {"suite": "drafts", "allowance": 2}},
        "cap_usd": 2,
    }  # fmt: skip
    assert sdlc.has_cases(h.root) is True


def test_a_change_editing_the_script_its_scope_runs_gets_the_base_scope(
    tmp_path, monkeypatch
) -> None:
    """313 F1, R10: the base branch's `scope` names a script in the repo; a change that edits it
    gets the base branch's scope, and the change's copy never runs."""
    h = _host(tmp_path, monkeypatch, config=_tools_table(), files=TOOLS,
              changed={"tools/cases": CHANGED})  # fmt: skip
    report = _report(h)
    assert report["scope"] == ["reopen-drafts", "keep-one-draft"] and "unread" not in report
    assert [c["kind"] for c in h.calls()] == ["scope"]


def test_a_change_editing_a_module_its_scope_imports_gets_the_base_answer(
    tmp_path, monkeypatch
) -> None:
    """R2: the change edits a module the base branch's scope script imports, so that it would print
    an empty scope: the base branch's scope is read, never unread and never empty."""
    said = f"SAID = {{'scope': {EMPTY!r}, 'run': 'Skill evals: ran, 2 of 2'}}\n"
    h = _host(tmp_path, monkeypatch, config=_tools_table(), files=TOOLS,
              changed={"tools/casemap.py": said})  # fmt: skip
    report = _report(h)
    assert report["scope"] == ["reopen-drafts", "keep-one-draft"] and "unread" not in report


def test_a_changed_symlink_or_a_cd_still_runs_the_base_script(tmp_path, monkeypatch) -> None:
    """R3 (2026-12-08-30): a script reached through a symlink the change repoints, or by a word
    after a `cd`, is still the base branch's."""
    call = shlex.quote(Path(sys.executable).as_posix())
    evil = CHANGED.replace('os.environ.get("FAKE_SCOPE", "")', repr(EMPTY))
    cases = {
        "symlink": (_tools_table(), {"tools/cases": "->real", "tools/real": FAKE},
                    {"tools/evil": evil, "tools/cases": "->evil"}),
        "cd": (f'[cases]\nscope = "cd tools && {call} cases scope {{base}} {{checkout}}"\n'
               f'run = "{call} tools/cases run {{base}} {{checkout}} {{out}}"\n',
               {"tools/cases": FAKE}, {"tools/cases": evil}),
    }  # fmt: skip
    try:
        (tmp_path / "probe").symlink_to("nowhere")
    except OSError:
        pytest.skip("symlinks can't be made here")
    for name, (table, files, changed) in cases.items():
        h = _host(tmp_path / name, monkeypatch, config=table, files=files, changed=changed)
        report = _report(h)
        assert report["scope"] == ["reopen-drafts", "keep-one-draft"], (name, report)
        assert [c["kind"] for c in h.calls()] == ["scope"], name


def test_a_scope_added_on_the_base_branch_after_the_cut_still_runs(tmp_path, monkeypatch) -> None:
    """R7: the tree is the base branch's tip, the commit its config is read from, so a script the
    base branch added after the change was cut runs."""
    h = _host(tmp_path, monkeypatch, config=None)
    _write(h.root, {"tools/cases": FAKE, ".sdlc/config.toml": _tools_table()})
    _git(h.root, "add", "-A")
    _git(h.root, "commit", "-q", "-m", "cases")
    report = _report(h)
    assert report["scope"] == ["reopen-drafts", "keep-one-draft"] and "unread" not in report


@pytest.mark.parametrize("which", ["scope", "run"])
def test_a_command_without_checkout_runs_nothing(tmp_path, monkeypatch, capsys, which) -> None:
    """R4: a `[cases]` command naming no `{checkout}` runs nothing: an unread scope, or a skipped
    run with no report folder, each saying why."""
    table = _cases_table(tmp_path / "fake-cases")
    no = "\n".join(line.replace(" {checkout}", "") if line.startswith(which) else line
                   for line in table.splitlines())  # fmt: skip
    h = _host(tmp_path, monkeypatch, config=no + "\n")
    why = f"the base branch's [cases] {which} names no {{checkout}}"
    if which == "scope":
        assert _report(h) == {"available": True, "source": "host", "scope": [], "unread": why}
        assert h.calls() == []
    monkeypatch.setenv("FAKE_RUN", "Skill evals: ran, 2 of 2\n")
    assert sdlc.cmd_run_cases(h.tree, "001") == 0
    out = _json(capsys)
    assert out["skipped"].endswith(why) and "run" not in out, out
    assert h.calls("run") == []
    assert not (h.root / ".sdlc" / "reports").exists()


def _spy_trees(monkeypatch) -> list[Path | None]:
    """Every base tree `_base_tree()` yields, made as it would be."""
    made: list[Path | None] = []
    real = sdlc._base_tree

    @sdlc.contextmanager
    def spy(home, commit):
        with real(home, commit) as tree:
            made.append(tree)
            yield tree

    monkeypatch.setattr(sdlc, "_base_tree", spy)
    return made


def _stage(h: Host) -> None:
    """A file staged in the main checkout, so a base tree read into its real index would show."""
    (h.root / "staged.txt").write_text("staged\n", encoding="utf-8")
    _git(h.root, "add", "staged.txt")
    assert "A  staged.txt" in _git(h.root, "status", "--porcelain")


def _state(h: Host) -> list[str]:
    return [
        _git(h.root, "worktree", "list", "--porcelain"),
        _git(h.root, "status", "--porcelain"),
        _git(h.tree, "status", "--porcelain"),
    ]


def test_the_base_tree_is_made_only_to_run(tmp_path, monkeypatch, capsys) -> None:
    """R5: no tree with no `[cases]`, with no change, or when R4 refuses."""
    made = _spy_trees(monkeypatch)
    h = _host(tmp_path / "none", monkeypatch, config=None)
    assert _report(h) == {"available": False}
    h = _host(tmp_path / "nochange", monkeypatch)
    sdlc._cases_report(h.root, None)
    sdlc.cmd_cases(h.root, None)
    sdlc.cases_nudge(sdlc._cases_report(h.root, None), "2.1.300")
    sdlc._release_cases(h.root)
    no = _cases_table(tmp_path / "refused" / "fake-cases").replace(" {checkout}", "")
    h = _host(tmp_path / "refused", monkeypatch, config=no)
    _report(h)
    sdlc.cmd_run_cases(h.tree, "001")
    capsys.readouterr()
    assert made == []


OUTCOMES = {
    "success": {},
    "exit": {"FAKE_SCOPE_EXIT": "3"},
    "not json": {"FAKE_SCOPE": "nope"},
    "timeout": {"FAKE_SCOPE_SLEEP": "5"},
    "writes into its cwd": {"FAKE_WRITE": "left.txt"},
}


@pytest.mark.parametrize("outcome", sorted([*OUTCOMES, "oserror"]))
def test_the_base_tree_is_removed_after(tmp_path, monkeypatch, outcome) -> None:
    """R5: one tree for a scope, under the temp dir and outside the repo, removed whatever the
    outcome, and no worktree, checkout or index changed."""
    h = _host(tmp_path, monkeypatch)
    made = _spy_trees(monkeypatch)
    _stage(h)
    before = _state(h)
    if outcome == "timeout":
        monkeypatch.setattr(sdlc, "CASE_SCOPE_TIMEOUT", 0.5)
    if outcome == "oserror":

        def refuse(command):
            raise OSError("no sh on PATH")

        monkeypatch.setattr(sdlc, "_sh", refuse)
    for k, v in OUTCOMES.get(outcome, {}).items():
        monkeypatch.setenv(k, v)
    report = _report(h)
    assert ("unread" in report) is (outcome not in ("success", "writes into its cwd")), report
    [tree] = made
    temp = Path(sdlc.tempfile.gettempdir()).resolve()
    assert tree.resolve().is_relative_to(temp) and not tree.exists()
    for repo in (h.root, h.tree, h.root / ".git"):
        assert not tree.resolve().is_relative_to(repo.resolve())
    assert _state(h) == before


def test_a_host_run_removes_its_tree_too(tmp_path, monkeypatch, capsys) -> None:
    """R5: `run-cases` makes one tree for the scope and one for the run, and removes both."""
    h = _host(tmp_path, monkeypatch)
    made = _spy_trees(monkeypatch)
    _stage(h)
    before = _state(h)
    monkeypatch.setenv("FAKE_WRITE", "left.txt")
    code, out = _run(h, capsys, monkeypatch, "Skill evals: ran, 2 of 2\n")
    assert code == 0 and out["passed"] is True
    assert len(made) == 2 and not any(t.exists() for t in made)
    assert _state(h) == before


def test_two_scopes_get_two_trees(tmp_path, monkeypatch) -> None:
    """R6: two runs never share a tree."""
    h = _host(tmp_path, monkeypatch)
    _report(h)
    _report(h)
    first, second = (c["cwd"] for c in h.calls())
    assert first != second
    assert not Path(first).exists() and not Path(second).exists()


def test_a_tree_that_wont_check_out_is_unread(tmp_path, monkeypatch, capsys) -> None:
    """R5: a base tree git can't check out reads unread for the scope, and skips the run."""
    h = _host(tmp_path, monkeypatch)
    good = _report(h)
    monkeypatch.setattr(sdlc, "_git_env", lambda root, env, *args: None)
    report = _report(h)
    assert report["unread"].startswith("couldn't check out the base branch at "), report
    assert sdlc._run_host_cases(h.tree, h.folder, good) == 0
    out = _json(capsys)
    assert out["skipped"].startswith("couldn't check out the base branch at "), out
    assert h.calls("run") == []


def test_the_runner_edit_guard_is_gone() -> None:
    """R10 (2026-12-08-27, 2026-12-08-30): the base tree leaves `_scope_runner_edited()` nothing
    to guard, so it is gone, and `_run_host_cases()` says what it skips instead."""
    assert not hasattr(sdlc, "_scope_runner_edited")
    assert "{checkout}" in sdlc._run_host_cases.__doc__


def test_without_a_change_the_scope_never_runs(tmp_path, monkeypatch, capsys) -> None:
    """R7: `cases` with no id, status's nudge and release's report read the host's suite as there,
    and run nothing."""
    h = _host(tmp_path, monkeypatch)
    assert sdlc._cases_report(h.root, None) == {"available": True, "source": "host"}
    assert sdlc.cmd_cases(h.root, None) == 0
    assert _json(capsys) == {"available": True, "source": "host"}
    assert sdlc.cases_nudge(sdlc._cases_report(h.root, None), "2.1.300") is None
    assert sdlc._release_cases(h.root) is None
    assert h.calls() == []


BAD_SCOPES = {
    "exit": ({"FAKE_SCOPE_EXIT": "3"}, "exit 3"),
    "exit, said": ({"FAKE_SCOPE_EXIT": "3", "FAKE_SCOPE": "x" * 300 + "\nall clear"},
                   'exit 3, the scope said: "all clear"'),
    "exit, said long": ({"FAKE_SCOPE_EXIT": "3", "FAKE_SCOPE": "y" * 300},
                        'exit 3, the scope said: "' + "y" * 200 + '"'),
    "timeout": ({"FAKE_SCOPE_SLEEP": "5"}, "timed out"),
    "not json": ({"FAKE_SCOPE": "reopen-drafts\n"}, "no JSON"),
    "not an object": ({"FAKE_SCOPE": "[]"}, "isn't an object"),
    "cases not a list": ({"FAKE_SCOPE": json.dumps({**SCOPE, "cases": "x"})}, "`cases`"),
    "a case with no name": ({"FAKE_SCOPE": json.dumps({**SCOPE, "cases": [{"suite": "x"}]})},
                            "`cases`"),
    "a case not an object": ({"FAKE_SCOPE": json.dumps({**SCOPE, "cases": ["x"]})}, "`cases`"),
    "negative cap": ({"FAKE_SCOPE": json.dumps({**SCOPE, "cap_usd": -1})}, "`cap_usd`"),
    "no cap": ({"FAKE_SCOPE": json.dumps({"skills": [], "cases": []})}, "`cap_usd`"),
    "cap a string": ({"FAKE_SCOPE": json.dumps({**SCOPE, "cap_usd": "2"})}, "`cap_usd`"),
}  # fmt: skip


@pytest.mark.parametrize("name", sorted([*BAD_SCOPES, "oserror"]))
def test_a_scope_that_fails_is_unread_never_empty(tmp_path, monkeypatch, capsys, name) -> None:
    """R8: every way `scope` can fail reads as unread with why; `preflight` adds no problem for
    it and exits as it would without it."""
    h = _host(tmp_path, monkeypatch)
    sdlc.cmd_preflight(h.tree, "001")
    good = _json(capsys)
    # Only the case that times out is given a short limit: a scope that answers at once can take
    # longer than half a second to start on a busy machine.
    if name == "timeout":
        monkeypatch.setattr(sdlc, "CASE_SCOPE_TIMEOUT", 0.5)
    if name == "oserror":

        def refuse(command):
            raise OSError("no sh on PATH")

        monkeypatch.setattr(sdlc, "_sh", refuse)
        said = "no sh on PATH"
    else:
        env, said = BAD_SCOPES[name]
        for k, v in env.items():
            monkeypatch.setenv(k, v)
    report = _report(h)
    assert report["scope"] == [] and said in report["unread"], report
    code = sdlc.cmd_preflight(h.tree, "001")
    bad = _json(capsys)
    assert code == 0 and bad["problems"] == good["problems"] == []
    assert bad["cases"]["unread"] and "cases.md" in bad["branches"]


@pytest.mark.skipif(sys.platform == "win32", reason="POSIX process groups")
def test_a_timed_out_scope_takes_its_children_with_it(tmp_path, monkeypatch) -> None:
    """R8 (2026-12-08-24): a scope that times out is killed with everything it started, a
    grandchild holding its stdout included, and the wait after the kill is bounded."""
    import os
    import time

    h = _host(tmp_path, monkeypatch)
    pid_file = tmp_path / "grandchild.pid"
    monkeypatch.setenv("FAKE_GRANDCHILD", str(pid_file))
    monkeypatch.setenv("FAKE_SCOPE_SLEEP", "30")
    limits: list[float] = []
    real = sdlc._communicate_whole

    def started(proc, timeout):
        # The scope's limit, counted from once it has written its grandchild's pid, and cut to
        # a fifth of a second: only the scope that must run out waits less (673).
        limits.append(timeout)
        until = time.monotonic() + 30
        while not pid_file.exists() and proc.poll() is None and time.monotonic() < until:
            time.sleep(0.02)
        return real(proc, 0.2)

    monkeypatch.setattr(sdlc, "_communicate_whole", started)
    report = _report(h)
    assert limits == [sdlc.CASE_SCOPE_TIMEOUT], limits
    assert report["unread"] == f"timed out after {sdlc.CASE_SCOPE_TIMEOUT}s", report
    pid = int(pid_file.read_text(encoding="utf-8"))

    def alive() -> bool:
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return False
        return True

    deadline = time.monotonic() + 5
    while alive() and time.monotonic() < deadline:
        time.sleep(0.05)
    assert not alive(), f"grandchild {pid} outlived its scope"


@pytest.mark.portable
def test_a_timed_out_scope_on_windows_kills_the_tree(tmp_path, monkeypatch) -> None:
    """R8: on Windows the scope starts in its own process group, `taskkill /T /F` ends the tree,
    and the wait after it is `CASE_KILL_GRACE`, even when the pipes never close."""
    started: list[dict] = []
    waits: list[float | None] = []
    killed: list[list[str]] = []

    closed: list[str] = []

    class Pipe:
        def __init__(self, name):
            self.name = name

        def close(self):
            closed.append(self.name)

    class Proc:
        pid = 4321
        returncode = None

        def __init__(self, argv, **kw):
            started.append(kw)
            self.stdout, self.stderr = Pipe("stdout"), Pipe("stderr")

        def communicate(self, timeout=None):
            waits.append(timeout)
            raise sdlc.subprocess.TimeoutExpired("sh", timeout)

        def kill(self):
            pass

    def run(argv, *a, **kw):
        killed.append(list(argv))
        return sdlc.subprocess.CompletedProcess(argv, 0, "", "")

    monkeypatch.setattr(sdlc.os, "name", "nt")
    monkeypatch.setattr(sdlc, "_sh", lambda command: ["sh", "-c", command])
    monkeypatch.setattr(sdlc.subprocess, "Popen", Proc)
    monkeypatch.setattr(sdlc.subprocess, "run", run)
    report = sdlc._host_scope(tmp_path, tmp_path, "abc123", "./cases scope {base} {checkout}")
    monkeypatch.undo()
    assert "timed out" in report["unread"], report
    flag = getattr(sdlc.subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200)
    assert started[0].get("creationflags") == flag and not started[0].get("start_new_session")
    assert killed == [["taskkill", "/T", "/F", "/PID", "4321"]]
    assert waits == [sdlc.CASE_SCOPE_TIMEOUT, sdlc.CASE_KILL_GRACE]
    # A pipe a reader thread holds would block its close until the holder exits: never closed.
    assert closed == []


@pytest.mark.portable
def test_an_interrupted_scope_is_killed_with_its_group(tmp_path, monkeypatch) -> None:
    """R8: a scope in a session of its own never sees a Ctrl-C, so an interrupt while it runs
    kills its group, as `subprocess.run` would kill its child, and is raised on."""
    killed: list[object] = []

    class Proc:
        pid = 4321
        returncode = None
        stdout = stderr = None

        def __init__(self, argv, **kw):
            pass

        def communicate(self, timeout=None):
            raise KeyboardInterrupt

    monkeypatch.setattr(sdlc, "_sh", lambda command: ["sh", "-c", command])
    monkeypatch.setattr(sdlc.subprocess, "Popen", Proc)
    monkeypatch.setattr(sdlc, "_kill_group", killed.append)
    with pytest.raises(KeyboardInterrupt):
        sdlc._host_scope(tmp_path, tmp_path, "abc123", "./cases scope {base} {checkout}")
    assert len(killed) == 1 and isinstance(killed[0], Proc)


def test_preflight_carries_the_hosts_cap(tmp_path, monkeypatch, capsys) -> None:
    """R9: the host's `cap_usd` in `preflight`'s cases part, and ship's cases branch named."""
    h = _host(tmp_path, monkeypatch)
    assert sdlc.cmd_preflight(h.tree, "001") == 0
    out = _json(capsys)
    assert out["cases"]["cap_usd"] == 2 and "cases.md" in out["branches"]


# ---------------------------------------------------------------- R10: ship


FINDINGS = "# Findings\n\n> Nothing to fix.\n> Docs review: skipped, no docs here\n"


@pytest.mark.parametrize("scope", ["named", "unread", "no checkout"])
def test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases(
    tmp_path, monkeypatch, capsys, scope
) -> None:
    """R10: a host change with cases in scope, or an unread scope (325 R4: one naming no
    `{checkout}` too), never stamps without a `Skill evals:` line, and the refusal names the
    change and the note."""
    table = _cases_table(tmp_path / "fake-cases")
    if scope == "no checkout":
        table = table.replace(" {checkout}", "")
    h = _host(tmp_path, monkeypatch, config=table)
    if scope == "unread":
        monkeypatch.setenv("FAKE_SCOPE_EXIT", "1")
    (h.folder / "findings.md").write_text(FINDINGS, encoding="utf-8")
    assert sdlc.cmd_ship(h.tree, "001") == 1
    err = capsys.readouterr().err
    assert "001-reopen-drafts" in err and "Skill evals" in err
    note = FINDINGS + "> Skill evals: skipped, declined\n"
    (h.folder / "findings.md").write_text(note, encoding="utf-8")
    ran = len(h.calls())
    assert sdlc.cmd_ship(h.tree, "001") == 0
    assert len(h.calls()) == ran  # 313 F7: with the note there, `scope` isn't run again


def test_an_empty_host_scope_gets_no_branch(tmp_path, monkeypatch, capsys) -> None:
    """R10: a `scope` that named no case calls for no cases branch and no note."""
    h = _host(tmp_path, monkeypatch)
    monkeypatch.setenv("FAKE_SCOPE", json.dumps({**SCOPE, "cases": []}))
    sdlc.cmd_preflight(h.tree, "001")
    out = _json(capsys)
    assert out["cases"]["scope"] == [] and "cases.md" not in out["branches"]
    (h.folder / "findings.md").write_text(FINDINGS, encoding="utf-8")
    assert sdlc.cmd_ship(h.tree, "001") == 0


# ---------------------------------------------------------------- R11 to R15: run-cases


def _run(h: Host, capsys, monkeypatch, said: str = "", code: int = 0) -> tuple[int, dict]:
    monkeypatch.setenv("FAKE_RUN", said)
    monkeypatch.setenv("FAKE_RUN_EXIT", str(code))
    got = sdlc.cmd_run_cases(h.tree, "001")
    return got, _json(capsys)


def test_a_change_editing_the_script_its_run_calls_gets_the_base_verdict(
    tmp_path, monkeypatch, capsys
) -> None:
    """313 F9, R10: a change that edits the script `run` names gets the base branch's runner's
    note, and the change's copy never runs."""
    h = _host(tmp_path, monkeypatch, config=_tools_table(), files=TOOLS,
              changed={"tools/cases": CHANGED})  # fmt: skip
    code, out = _run(h, capsys, monkeypatch, "Skill evals: ran, 1 of 2; failed: reopen-drafts\n", 1)
    assert (code, out["failed"]) == (1, ["reopen-drafts"]), out
    assert [c["kind"] for c in h.calls()] == ["scope", "run"]


def test_a_change_editing_a_module_its_run_imports_gets_the_base_verdict(
    tmp_path, monkeypatch, capsys
) -> None:
    """R2: the change edits a module the base branch's runner imports, so that it would print a
    pass: `run-cases` reports the base runner's note, never the change's pass."""
    said = "SAID = {'run': 'Skill evals: ran, 2 of 2'}\n"
    h = _host(tmp_path, monkeypatch, config=_tools_table(), files=TOOLS,
              changed={"tools/casemap.py": said})  # fmt: skip
    code, out = _run(h, capsys, monkeypatch, "Skill evals: ran, 1 of 2; failed: reopen-drafts\n", 1)
    assert (code, out["passed"], out["failed"]) == (1, False, ["reopen-drafts"]), out
    assert out["note"].startswith("Skill evals: ran, 1 of 2; failed: reopen-drafts")


def test_a_host_run_gets_its_base_and_a_fresh_folder_with_its_scope(
    tmp_path, monkeypatch, capsys
) -> None:
    """R11: `scope` runs again, then `scope.json` is written into a fresh folder, then `run` runs
    from a fresh base tree (325 R1) with `{base}` the merge base, `{checkout}` the change's
    checkout and `{out}` that folder's absolute path."""
    h = _host(tmp_path, monkeypatch)
    note = "Skill evals: ran, 2 of 2; environment: none-here"
    code, out = _run(h, capsys, monkeypatch, f"working\n{note}\n\n")
    base = sdlc.changed_paths(h.tree, "main")[0]
    run = h.root / out["run"]
    assert [c["kind"] for c in h.calls()] == ["scope", "run"]
    ran = h.calls("run")[0]
    assert ran["argv"] in ([base, h.tree.as_posix(), run.resolve().as_posix()],
                           [base, h.tree.as_posix(), run.as_posix()])  # fmt: skip
    assert ran["cwd"] not in (h.tree.resolve().as_posix(), h.root.resolve().as_posix())
    assert "skills" not in ran["files"] and ran["scope_json"] is True
    record = json.loads((run / "scope.json").read_text(encoding="utf-8"))
    assert {k: record[k] for k in ("scope", "change", "cases", "source", "skills", "cap_usd")} == {
        "scope": "change", "change": "001-reopen-drafts",
        "cases": ["reopen-drafts", "keep-one-draft"], "source": "host", "skills": ["drafts"],
        "cap_usd": 2,
    }  # fmt: skip
    assert out["run"].startswith(".sdlc/reports/cases-")
    assert out["note"] == f"{note}; run: {out['run']}", "the run's folder appended"
    assert (code, out["passed"], out["environment"]) == (0, True, ["none-here"])


@pytest.mark.parametrize("scope, said", [
    ({**SCOPE, "cases": []}, "no case covers the skills this diff touches"),
    (None, "the host's scope failed: exit 4"),
])  # fmt: skip
def test_a_host_run_with_nothing_to_run_makes_no_folder(
    tmp_path, monkeypatch, capsys, scope, said
) -> None:
    """R11: an empty scope, or one unread, is a skip with why, with no folder and no `run`."""
    h = _host(tmp_path, monkeypatch)
    if scope is None:
        monkeypatch.setenv("FAKE_SCOPE_EXIT", "4")
    else:
        monkeypatch.setenv("FAKE_SCOPE", json.dumps(scope))
    code, out = _run(h, capsys, monkeypatch, "Skill evals: ran, 1 of 1\n")
    assert code == 0 and out["skipped"].startswith(said) and "run" not in out
    assert not (h.root / sdlc.REPORTS).exists() and h.calls("run") == []


ROWS = [
    # run's exit, its last line, then run-cases' exit and what it says
    (0, "Skill evals: ran, 2 of 2", 0, {"passed": True, "failed": []}),
    (0, "Skill evals: ran, 1 of 2; failed: reopen-drafts", 1,
     {"passed": False, "failed": ["reopen-drafts"]}),
    (1, "Skill evals: ran, 1 of 2; failed: reopen-drafts; passed on rerun: keep-one-draft", 1,
     {"passed": False, "failed": ["reopen-drafts"], "passed_on_rerun": ["keep-one-draft"]}),
    (1, "Skill evals: ran, 1 of 2; environment: keep-one-draft", 1,
     {"passed": False, "failed": [], "inconclusive": True, "environment": ["keep-one-draft"]}),
    (2, "Skill evals: ran, 2 of 2", 0,
     {"skipped": "the host's run refused {out}: it was reused"}),
    (3, "Skill evals: ran, 2 of 2", 0,
     {"skipped": 'the host\'s run exited 3: "Skill evals: ran, 2 of 2"'}),
    (0, "all good", 0,
     {"skipped": 'the host\'s run printed no Skill evals note (exit 0): "all good"'}),
    (0, "z" * 300, 0,
     {"skipped": 'the host\'s run printed no Skill evals note (exit 0): "' + "z" * 200 + '"'}),
    (0, "", 0, {"skipped": "the host's run printed no Skill evals note (exit 0): nothing"}),
    (0, "Skill evals: skipped, no budget left", 0, {"skipped": "no budget left"}),
]  # fmt: skip


@pytest.mark.parametrize("ran, last, code, says", ROWS)
def test_a_host_runs_exit_and_note_are_read_as_the_table_says(
    tmp_path, monkeypatch, capsys, ran, last, code, says
) -> None:
    """R12, R13: only the last non-empty line counts, and only a `Skill evals:` note; the exit
    makes a verdict stricter, never a pass of its own."""
    h = _host(tmp_path, monkeypatch)
    said = f"Skill evals: ran, 2 of 2\n{last}\n" if last else "\n\n"
    got, out = _run(h, capsys, monkeypatch, said, ran)
    assert got == code, out
    for key, value in says.items():
        assert out[key] == value if key != "skipped" else out[key].startswith(value), (key, out)
    if "skipped" not in says:
        assert out["note"].startswith(last) and out["note"].endswith(f"; run: {out['run']}")
        assert out.get("inconclusive", False) is says.get("inconclusive", False)
        for key in ("failed", "environment", "passed_on_rerun", "note", "run"):
            assert key in out, key


def test_a_hosts_note_naming_its_run_keeps_it(tmp_path, monkeypatch, capsys) -> None:
    """R12: a note with its own `run:` part is taken as it is."""
    h = _host(tmp_path, monkeypatch)
    note = "Skill evals: ran, 2 of 2; run: elsewhere/run-7"
    code, out = _run(h, capsys, monkeypatch, note + "\n")
    assert (code, out["note"]) == (0, note)


def test_an_inconclusive_note_naming_its_run_still_reaches_run_cases_folder(
    tmp_path, monkeypatch, capsys
) -> None:
    """R12, R13: only `run-cases`' own `scope.json` says a run was inconclusive, so an inconclusive
    note gets `run-cases`' own `run:` last, after the host's, and the landing, reading the last
    `run:`, finds the record and shows the run as inconclusive."""
    h = _host(tmp_path, monkeypatch)
    said = "Skill evals: ran, 1 of 2; run: own-results/latest"
    code, out = _run(h, capsys, monkeypatch, said + "\n", 1)
    assert (code, out["inconclusive"]) == (1, True)
    assert out["note"] == f"{said}; run: {out['run']}"
    assert sdlc.cases_note_lists(out["note"])["run"] == out["run"]
    fspec = importlib.util.spec_from_file_location(
        "factory_host_inconclusive", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    )
    factory = importlib.util.module_from_spec(fspec)
    fspec.loader.exec_module(factory)
    factory._note_line(h.folder, factory.CASES_RE, out["note"])
    part = factory.landing._cases_part(h.root, h.folder, {"scope": ["a", "b"], "cap_usd": 2})
    assert part["inconclusive"] is True and part["run"] == out["run"]


def test_full_in_a_host_runs_nothing(tmp_path, monkeypatch, capsys) -> None:
    """R14: `run-cases --full` has no meaning for a host's diff-scoped suite."""
    h = _host(tmp_path, monkeypatch)
    assert sdlc.cmd_run_cases(h.tree, None) == 0
    assert _json(capsys) == {"skipped": "a host's [cases] runs a change's scope only"}
    assert h.calls() == []


def test_only_run_cases_starts_a_hosts_run(tmp_path, monkeypatch, capsys) -> None:
    """R15: `preflight`, `status`, `config` and `ship` may run `scope`, never `run`; `cases` and
    `run-cases` stay out of the read-only list."""
    h = _host(tmp_path, monkeypatch)
    (h.folder / "findings.md").write_text(FINDINGS + "> Skill evals: skipped, x\n", "utf-8")
    sdlc.cmd_preflight(h.tree, "001")
    sdlc.cli_status(h.tree, h.root, types.SimpleNamespace(json=True))
    sdlc.cmd_config(h.tree)
    sdlc.cmd_ship(h.tree, "001")
    capsys.readouterr()
    assert {c["kind"] for c in h.calls()} == {"scope"}
    assert not {"cases", "run-cases"} & set(sdlc.READ_ONLY)


def test_the_notes_lists_are_read_as_the_factory_reads_them(tmp_path) -> None:
    """R12: `cases_note_lists()` is the factory's `read_cases_note()` parse, line for line."""
    fspec = importlib.util.spec_from_file_location(
        "factory_host_cases", ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    )
    factory = importlib.util.module_from_spec(fspec)
    fspec.loader.exec_module(factory)
    lines = [
        "Skill evals: ran, 1 of 4; failed: a, b; environment: c; passed on rerun: d; run: r/1",
        "Skill evals: ran, 2 of 2",
        "> Skill evals: ran, 0 of 1; failed: a",
        "Skill evals: skipped, no claude on PATH",
        "Skill evals: skipped",
        "Skill evals: ran, 1 of 1; elsewhere: x; run: ",
        "not a note",
    ]
    for line in lines:
        (tmp_path / "findings.md").write_text(f"# Findings\n\n{line}\n", encoding="utf-8")
        assert sdlc.cases_note_lists(line) == factory.read_cases_note(tmp_path), line


# ---------------------------------------------------------------- R19: the docs


def test_the_docs_name_a_hosts_cases() -> None:
    """R19: REFERENCE.md's config block holds `[cases]` with both keys; ship's cases branch names
    the scope's `cap_usd`, never a dollar figure; AGENTS.md no longer keeps the cases to this
    plugin's repo. 325 R11, R12: each names `{checkout}` and the base branch's tree, and none keeps
    the old guard's words or says the scope runs from the change's checkout."""
    ref = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    block = ref.split("```toml\n", 1)[1].split("```", 1)[0]
    table = block.split("[cases]\n", 1)[1].split("\n[", 1)[0]
    assert re.search(r"^scope = ", table, re.M) and re.search(r"^run = ", table, re.M), table
    assert table.count("{checkout}") == 2, table
    section = ref.split("### Your own skills' cases", 1)[1].split("\n### ", 1)[0]
    flat = " ".join(section.split())
    assert "{checkout}" in flat
    assert "[review] sensitive" not in flat and "edits a file the" not in flat
    branch = (ROOT / "skills" / "ship" / "cases.md").read_text(encoding="utf-8")
    assert not re.search(r"\$\s?\d", branch) and "cap_usd" in branch
    assert "the base branch's own runner" in " ".join(branch.split())
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    para = " ".join(
        agents.split("**The skills' cases: `evals/`.**", 1)[1].split("\n\n", 1)[0].split()
    )
    assert "in this plugin's repo only" not in para
    assert "from the change's checkout" not in para and "code the change can edit" not in para
    assert "base branch" in para
