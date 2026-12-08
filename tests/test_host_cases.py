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

import pytest

ROOT = Path(__file__).resolve().parents[1]
_spec = importlib.util.spec_from_file_location("sdlc_host_cases", ROOT / "scripts" / "sdlc.py")
sdlc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(sdlc)

FAKE = """\
import json, os, sys, time
from pathlib import Path

kind = sys.argv[1]
entry = {"kind": kind, "argv": sys.argv[2:], "cwd": Path.cwd().resolve().as_posix()}
if kind == "run":
    entry["scope_json"] = (Path(sys.argv[3]) / "scope.json").is_file()
with open(os.environ["FAKE_LOG"], "a", encoding="utf-8") as f:
    f.write(json.dumps(entry) + "\\n")
if kind.startswith("scope"):
    time.sleep(float(os.environ.get("FAKE_SCOPE_SLEEP", "0")))
    sys.stdout.write(os.environ.get("FAKE_SCOPE", ""))
    sys.exit(int(os.environ.get("FAKE_SCOPE_EXIT", "0")))
sys.stdout.write(os.environ.get("FAKE_RUN", ""))
sys.exit(int(os.environ.get("FAKE_RUN_EXIT", "0")))
"""
SCOPE = {
    "skills": ["drafts"],
    "cases": [{"name": "reopen-drafts", "suite": "drafts", "allowance": 1},
              {"name": "keep-one-draft", "suite": "drafts", "allowance": 2}],
    "cap_usd": 2,
}  # fmt: skip
INTENT = """\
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


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
    )
    return out.stdout.strip()


def _cases_table(fake: Path, kind: str = "scope") -> str:
    call = f"{shlex.quote(Path(sys.executable).as_posix())} {shlex.quote(fake.as_posix())}"
    return (f'[cases]\nscope = "{call} {kind} {{base}}"\n'
            f'run = "{call} run {{base}} {{out}}"\n')  # fmt: skip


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
          evals: bool = False) -> Host:  # fmt: skip
    """A host repo whose main commits `config` (`[cases]` pointing at the fake when ""), and change
    001 in its own worktree, touching `skills/drafts/SKILL.md`, with `branch_config` committed on
    its branch when given."""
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
    `[cases]` set on the base branch; the host's `scope` never runs."""
    h = _host(tmp_path, monkeypatch, evals=True)
    monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
    report = _report(h)
    assert report["cases"] == {"ship-basic": ["ship"]} and "source" not in report
    assert report["scope"] == [] and report["cap_usd"] == 5
    assert h.calls() == []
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


def test_a_change_editing_the_script_its_scope_runs_is_unread(tmp_path, monkeypatch) -> None:
    """313 F1: the base branch's `scope` names a script in the checkout; a change that edits that
    script could print an empty scope and so turn its own cases off, so the scope reads unread,
    naming the script, and the change's copy never runs."""
    call = shlex.quote(Path(sys.executable).as_posix())
    table = (f'[cases]\nscope = "{call} tools/cases scope {{base}}"\n'
             f'run = "{call} tools/cases run {{base}} {{out}}"\n')  # fmt: skip
    h = _host(tmp_path, monkeypatch, config=table)
    (h.tree / "tools").mkdir()
    (h.tree / "tools" / "cases").write_text(FAKE, encoding="utf-8")
    report = _report(h)
    assert report["scope"] == []
    assert report["unread"] == "the change edits its own cases scope: tools/cases"
    assert h.calls() == []


def test_the_scope_runs_from_the_checkout_on_the_merge_base(tmp_path, monkeypatch) -> None:
    """R6: one run, `{base}` the merge base `changed_paths()` diffs from, from the change's
    checkout; the report carries the skills, the cases in order, each one's suite and allowance,
    and the cap."""
    h = _host(tmp_path, monkeypatch)
    report = _report(h)
    base = sdlc.changed_paths(h.tree, "main")[0]
    assert h.calls() == [{"kind": "scope", "argv": [base], "cwd": h.tree.resolve().as_posix()}]
    assert report == {
        "available": True, "source": "host", "skills": ["drafts"],
        "scope": ["reopen-drafts", "keep-one-draft"],
        "cases": {"reopen-drafts": {"suite": "drafts", "allowance": 1},
                  "keep-one-draft": {"suite": "drafts", "allowance": 2}},
        "cap_usd": 2,
    }  # fmt: skip
    assert sdlc.has_cases(h.root) is True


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


def test_preflight_carries_the_hosts_cap(tmp_path, monkeypatch, capsys) -> None:
    """R9: the host's `cap_usd` in `preflight`'s cases part, and ship's cases branch named."""
    h = _host(tmp_path, monkeypatch)
    assert sdlc.cmd_preflight(h.tree, "001") == 0
    out = _json(capsys)
    assert out["cases"]["cap_usd"] == 2 and "cases.md" in out["branches"]


# ---------------------------------------------------------------- R10: ship


FINDINGS = "# Findings\n\n> Nothing to fix.\n> Docs review: skipped, no docs here\n"


@pytest.mark.parametrize("scope", ["named", "unread"])
def test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases(
    tmp_path, monkeypatch, capsys, scope
) -> None:
    """R10: a host change with cases in scope, or an unread scope, never stamps without a
    `Skill evals:` line, and the refusal names the change and the note."""
    h = _host(tmp_path, monkeypatch)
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


def test_a_change_editing_the_script_its_run_calls_is_a_skip(tmp_path, monkeypatch, capsys) -> None:
    """313 F9: a change that edits the script `run` names could print its own pass, so the run
    is a skip naming it, the change's copy never runs, and no folder is made."""
    call = shlex.quote(Path(sys.executable).as_posix())
    fake = shlex.quote((tmp_path / "fake-cases").as_posix())
    table = (f'[cases]\nscope = "{call} {fake} scope {{base}}"\n'
             f'run = "{call} tools/cases run {{base}} {{out}}"\n')  # fmt: skip
    h = _host(tmp_path, monkeypatch, config=table)
    (h.tree / "tools").mkdir()
    (h.tree / "tools" / "cases").write_text(FAKE, encoding="utf-8")
    code, out = _run(h, capsys, monkeypatch, "Skill evals: ran, 2 of 2\n")
    assert (code, out) == (0, {"skipped": "the change edits its own cases runner: tools/cases"})
    assert [c["kind"] for c in h.calls()] == ["scope"]
    assert not (h.root / ".sdlc" / "reports").exists()


def test_a_host_run_gets_its_base_and_a_fresh_folder_with_its_scope(
    tmp_path, monkeypatch, capsys
) -> None:
    """R11: `scope` runs again, then `scope.json` is written into a fresh folder, then `run` runs
    from the checkout with `{base}` the merge base and `{out}` that folder's absolute path."""
    h = _host(tmp_path, monkeypatch)
    note = "Skill evals: ran, 2 of 2; environment: none-here"
    code, out = _run(h, capsys, monkeypatch, f"working\n{note}\n\n")
    base = sdlc.changed_paths(h.tree, "main")[0]
    run = h.root / out["run"]
    assert [c["kind"] for c in h.calls()] == ["scope", "run"]
    ran = h.calls("run")[0]
    assert ran["argv"] == [base, run.resolve().as_posix()] or ran["argv"] == [base, run.as_posix()]
    assert ran["cwd"] == h.tree.resolve().as_posix() and ran["scope_json"] is True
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
    (3, "Skill evals: ran, 2 of 2", 0, {"skipped": "the host's run exited 3"}),
    (0, "all good", 0,
     {"skipped": "the host's run printed no Skill evals note (exit 0): all good"}),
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
    plugin's repo."""
    ref = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    block = ref.split("```toml\n", 1)[1].split("```", 1)[0]
    table = block.split("[cases]\n", 1)[1].split("\n[", 1)[0]
    assert re.search(r"^scope = ", table, re.M) and re.search(r"^run = ", table, re.M), table
    branch = (ROOT / "skills" / "ship" / "cases.md").read_text(encoding="utf-8")
    assert not re.search(r"\$\s?\d", branch) and "cap_usd" in branch
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    para = agents.split("**The skills' cases: `evals/`.**", 1)[1].split("\n\n", 1)[0]
    assert "in this plugin's repo only" not in " ".join(para.split())
