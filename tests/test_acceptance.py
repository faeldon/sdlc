"""A change's acceptance checks: `## ` sections of its checks.md, each one `sh` block. `checks`
lists them and runs nothing; `accept` runs them from the change's checkout root, and is never
allowed without a prompt, since an agent may have written them.
"""

from __future__ import annotations

import importlib.util
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import intents
import orphans
import pytest

# Accept runs each check through `_sh()`, so these prove it on Windows too.
pytestmark = pytest.mark.portable

ROOT = Path(__file__).resolve().parents[1]


def _load():
    spec = importlib.util.spec_from_file_location("sdlc_accept", ROOT / "scripts" / "sdlc.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


sdlc = _load()

# What /sdlc:intent writes, so the output checks (428) pass: `intents.written()`.
INTENT = intents.written(
    """\
---
id: 001
slug: reopen-drafts
tier: 1
impact:
stage: build
created: 2026-10-01
updated: 2026-10-02
idea:
depends_on:
---

# 001 — Reopen drafts

## Problem

Real prose.

## Outcome

Real prose.
"""
)
NAME = "001-reopen-drafts"


def _check(name: str, command: str, why: str = "Only a revert could fail it.") -> str:
    return f"## {name}\n\n{why}\n\n```sh\n{command}\n```\n"


def _checks(*sections: str) -> str:
    return "# Checks\n\n> The change's checks.\n\n" + "\n".join(sections)


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    root = tmp_path / "repo"
    folder = root / ".sdlc" / "work" / NAME
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(INTENT, encoding="utf-8", newline="\n")
    (root / "README.md").write_text("a repo\n", encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _write(repo: Path, text: str) -> None:
    (repo / ".sdlc" / "work" / NAME / "checks.md").write_text(text, encoding="utf-8", newline="\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "checks")


def _limit(repo: Path, seconds: int) -> None:
    """`[checks] timeout` committed on the branch checked out."""
    path = repo / ".sdlc" / "config.toml"
    path.write_text(f"[checks]\ntimeout = {seconds}\n", encoding="utf-8", newline="\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", f"timeout {seconds}")


def _read(repo: Path) -> dict:
    return sdlc.acceptance(repo / ".sdlc" / "work" / NAME)


def _cmd(capsys, fn, repo: Path) -> tuple[int, dict]:
    code = fn(repo, "001")
    return code, json.loads(capsys.readouterr().out)


# ---------------------------------------------------------------- R1: the template


def test_config_lists_the_checks_template(repo: Path, capsys) -> None:
    sdlc.cmd_config(repo)
    out = json.loads(capsys.readouterr().out)
    assert out["templates"]["checks.md"]["source"] == "plugin"


def test_the_template_itself_is_unfilled(repo: Path) -> None:
    _write(repo, (ROOT / "templates" / "checks.md").read_text(encoding="utf-8"))
    found = _read(repo)
    assert found["checks"] == []
    assert found["problems"] == ["checks.md is still the template: fill it or delete it"]


# ---------------------------------------------------------------- R2: reading it


def test_no_checks_file_is_no_checks(repo: Path) -> None:
    assert _read(repo) == {"path": "checks.md", "exists": False, "checks": [], "problems": [],
                           "warnings": []}  # fmt: skip


def test_a_good_file_lists_each_check_in_order(repo: Path) -> None:
    text = _checks(
        _check("The flag reads", "grep -q flag README.md"),
        "## The page shows it\n\nWhat it printed:\n\n```text\nok\n```\n\n"
        "```sh\ntest -f README.md\n```\n",
    )
    _write(repo, text)
    found = _read(repo)
    assert found["problems"] == []
    assert found["checks"] == [
        {"name": "The flag reads", "command": "grep -q flag README.md"},
        {"name": "The page shows it", "command": "test -f README.md"},
    ], "a non-sh fence is prose, not a second command"


# What a section whose `Timeout:` line won't read is told (529 R5).
LIMIT_RULE = "`Timeout:` must be a whole number of seconds from 1 to 1800"


@pytest.mark.parametrize(
    ("text", "why"),
    [
        (_checks("## No command\n\nJust prose.\n"), "## No command: holds 0 `sh` blocks, not one"),
        (
            _checks("## Two\n\n```sh\ntrue\n```\n\n```sh\ntrue\n```\n"),
            "## Two: holds 2 `sh` blocks, not one",
        ),
        (
            _checks(_check("Same", "true"), _check("Same", "true")),
            "## Same: its name is used twice",
        ),
        ("# Checks\n\n```sh\ntrue\n```\n\n" + _check("Later", "true"), "above the first `## `"),
        (_checks("## Open\n\n```sh\ntrue\n"), "a fenced block is never closed"),
        *(
            (_checks(_check("Slow", "true", f"Timeout: {bad}")), "## Slow: " + LIMIT_RULE)
            for bad in ("0", "1801", "-5", "2.5", "10m", "")
        ),
        (
            _checks(_check("Slow", "true", "Timeout: 5\nTimeout: 6")),
            "## Slow: holds 2 `Timeout:` lines, not one: " + LIMIT_RULE,
        ),
    ],
    ids=[
        "no-sh",
        "two-sh",
        "duplicate",
        "above",
        "unclosed",
        "limit-zero",
        "limit-over",
        "limit-negative",
        "limit-part",
        "limit-unit",
        "limit-empty",
        "two-limits",
    ],
)
def test_checks_problem(repo: Path, text: str, why: str) -> None:
    _write(repo, text)
    problems = _read(repo)["problems"]
    assert any(why in p for p in problems), problems


def test_an_unreadable_file_is_a_problem(repo: Path) -> None:
    (repo / ".sdlc" / "work" / NAME / "checks.md").write_bytes(b"## Bad\n\n\xff\xfe\n")
    assert any("can't be read" in p for p in _read(repo)["problems"])


def test_check_strict_reports_them(repo: Path, monkeypatch) -> None:
    _write(repo, _checks("## No command\n\nJust prose.\n"))
    monkeypatch.chdir(repo)
    monkeypatch.setattr(sys, "argv", ["sdlc.py", "vet", "--strict"])
    assert sdlc.main() == 1
    kinds = [p["kind"] for p in sdlc.analyze(repo)["problems"]]
    assert kinds == ["checks"]


# ---------------------------------------------------------------- R3: listing


def test_checks_lists_and_runs_nothing(repo: Path, capsys) -> None:
    _write(repo, _checks(_check("Makes a file", "touch made.txt")))
    code, out = _cmd(capsys, sdlc.cmd_checks, repo)
    assert code == 0
    assert out["change"] == NAME and out["checks"][0]["command"] == "touch made.txt"
    assert not (repo / "made.txt").exists()


def test_checks_is_allowed_and_accept_never_is() -> None:
    allowed = " ".join(sdlc.ALLOW_RULES)
    assert "sdlc.py checks *" in allowed
    assert "sdlc.py accept" not in allowed
    assert "accept" not in sdlc.READ_ONLY


# ---------------------------------------------------------------- R4: running


def test_accept_passes_and_fails_by_exit_code(repo: Path, capsys) -> None:
    _write(repo, _checks(_check("Holds", "true"), _check("Broke", "echo nope; exit 3")))
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 1 and out["passed"] is False
    by = {c["name"]: c for c in out["checks"]}
    assert by["Holds"]["passed"] and by["Holds"]["exit"] == 0
    assert not by["Broke"]["passed"] and by["Broke"]["exit"] == 3
    assert "nope" in by["Broke"]["output"]


def test_accept_fails_a_check_any_of_whose_commands_fails(repo: Path, capsys) -> None:
    """648: a check runs under errexit, so a failing line fails it though its last passes."""
    _write(repo, _checks(_check("Hollow", "false\ntrue")))
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 1 and out["checks"][0]["exit"] != 0, out
    assert out["checks"][0]["command"] == "false\ntrue"


def test_accept_keeps_the_forms_errexit_leaves_alone(repo: Path, capsys) -> None:
    """648: a failure in an `if` test, before `||`, after `!` or early in a pipeline still
    passes under errexit."""
    (repo / "kept.txt").write_text("x\n", encoding="utf-8", newline="\n")
    forms = [
        "if ! grep -q x kept.txt; then exit 1; fi",
        "grep -q x kept.txt || exit 1",
        "! grep -q y kept.txt",
        "false | true",
        'for f in kept.txt; do\n  test -f "$f"\ndone',
    ]
    _write(repo, _checks(*(_check(f"Form {n}", f) for n, f in enumerate(forms))))
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 0 and out["passed"], out


def test_accept_times_out(repo: Path, capsys) -> None:
    _limit(repo, 1)
    _write(repo, _checks(_check("Hangs", "sleep 5")))
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 1
    assert out["checks"][0]["exit"] is None and "timed out" in out["checks"][0]["output"]


@pytest.mark.skipif(os.name == "nt", reason="Git for Windows' sh gives no $! to signal")
def test_accept_timing_out_ends_its_whole_tree(repo: Path, capsys, monkeypatch) -> None:
    """458: a check past its limit has its whole process group ended, the grandchild its
    `sh` started included, and its output so far kept."""
    _limit(repo, 1)
    command, pid = orphans.grandchild(repo.parent)
    ready = repo.parent / "ready"
    command = command.replace("echo started;", f'echo started; touch "{ready.as_posix()}";')
    _after_start(monkeypatch, ready)
    _write(repo, _checks(_check("Hangs", command)))
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 1 and out["checks"][0]["exit"] is None, out
    assert "started" in out["checks"][0]["output"], out
    orphans.assert_gone(pid)


def test_accept_fails_a_check_that_dirties_the_tree(repo: Path, capsys) -> None:
    _write(repo, _checks(_check("Leaves a file", "touch stray.txt")))
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 1
    check = out["checks"][0]
    assert check["exit"] == 0 and not check["passed"]
    assert check["left"] == ["?? stray.txt"]


def test_accept_leaves_work_already_uncommitted_alone(repo: Path, capsys) -> None:
    _write(repo, _checks(_check("Reads", "grep -q edited README.md")))
    (repo / "README.md").write_text("edited\n", encoding="utf-8")
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 0, "the change's own uncommitted work isn't the check's doing"
    assert out["checks"][0]["left"] == []


def test_accept_runs_from_the_checkout_root(repo: Path, capsys, monkeypatch) -> None:
    # Git Bash's `pwd` says /c/Users/..., its `-W` the Windows form; elsewhere `-W` fails quietly.
    _write(repo, _checks(_check("Where", "pwd -W 2>/dev/null || pwd")))
    monkeypatch.chdir(repo / ".sdlc" / "work")
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 0
    assert Path(out["checks"][0]["output"].strip()).resolve() == repo.resolve()


def test_accept_with_no_file_passes(repo: Path, capsys) -> None:
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    head = _git(repo, "rev-parse", "HEAD")
    assert code == 0 and out == {"change": NAME, "checks": [], "passed": True,
                                 "timed_out": False, "base": head, "problems": [],
                                 "warnings": []}  # fmt: skip


def test_accept_refuses_a_bad_file(repo: Path, capsys) -> None:
    _write(repo, _checks("## No command\n\nJust prose.\n"))
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 1 and out["passed"] is False and out["problems"]


def test_accept_judges_each_check_on_its_own_changes(repo: Path, capsys) -> None:
    _write(repo, _checks(_check("Leaves a file", "touch stray.txt"), _check("Holds", "true")))
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 1
    by = {c["name"]: c for c in out["checks"]}
    assert not by["Leaves a file"]["passed"] and by["Leaves a file"]["left"] == ["?? stray.txt"]
    assert by["Holds"]["passed"] and by["Holds"]["left"] == []


def test_a_timed_out_checks_output_is_text(repo: Path, capsys, monkeypatch) -> None:
    _limit(repo, 1)
    ready = repo.parent / "ready"
    _after_start(monkeypatch, ready)
    _write(
        repo, _checks(_check("Hangs", f'echo partial; touch "{ready.as_posix()}"; exec sleep 5'))
    )
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    output = out["checks"][0]["output"]
    assert code == 1 and "partial" in output and "b'" not in output


def test_a_check_reading_stdin_gets_nothing_and_never_waits(repo: Path, capsys):
    _limit(repo, 2)
    _write(repo, _checks(_check("Reads stdin", "cat > /dev/null")))
    # A stdin that never closes: a check that inherits it would wait out the timeout.
    r, w = os.pipe()
    saved = os.dup(0)
    os.dup2(r, 0)
    try:
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    finally:
        os.dup2(saved, 0)
        for fd in (saved, r, w):
            os.close(fd)
    assert code == 0 and out["checks"][0]["exit"] == 0


# ---------------------------------------------------------------- 511: the change's own base


def _two_commits(repo: Path) -> str:
    """The change's branch, two commits past `main`, and `main`'s tip: their merge base."""
    fork = _git(repo, "rev-parse", "main")
    _git(repo, "checkout", "-q", "-b", NAME)
    for n in (1, 2):
        (repo / f"f{n}.txt").write_text(f"{n}\n", encoding="utf-8", newline="\n")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", f"commit {n}")
    return fork


SEES_BASE = "printf '%s' \"${SDLC_BASE-unset}\" > ../base.txt"


def _seen(repo: Path) -> str | None:
    path = repo.parent / "base.txt"
    return path.read_text(encoding="utf-8") if path.is_file() else None


def test_accept_sets_sdlc_base_to_the_merge_base(repo: Path, capsys, monkeypatch) -> None:
    """511 R1: every check is told `SDLC_BASE`, the merge base of the base branch and `HEAD`,
    over an inherited value; accept's JSON says it as `base`."""
    fork = _two_commits(repo)
    _write(repo, _checks(_check("Sees its base", SEES_BASE)))
    monkeypatch.setenv("SDLC_BASE", "bogus")
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 0, out
    assert out["base"] == fork and _seen(repo) == fork, (out, _seen(repo))
    assert fork not in (_git(repo, "rev-parse", "HEAD~1"), "bogus")


def test_accept_with_no_base_unsets_sdlc_base(repo: Path, capsys, monkeypatch) -> None:
    """511 R2: with no base branch to find, the variable is taken out, `base` is null, and the
    checks run and are judged as before."""
    _git(repo, "branch", "-m", "main", "trunk-less")
    _write(repo, _checks(_check("Sees its base", SEES_BASE), _check("Holds", "true")))
    monkeypatch.setenv("SDLC_BASE", "bogus")
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 0 and out["passed"], out
    assert out["base"] is None and _seen(repo) == "unset", (out, _seen(repo))


def test_accept_base_flag_names_an_ancestor_or_is_refused(repo: Path, capsys) -> None:
    """511 R3: `--base` gives the checks that commit, its full sha, only when it is an ancestor
    of `HEAD`; another commit, or a word that names none, is refused and nothing runs."""
    fork = _two_commits(repo)
    _write(repo, _checks(_check("Sees its base", SEES_BASE)))
    code = sdlc.cmd_accept(repo, "001", base=fork[:10])
    out = json.loads(capsys.readouterr().out)
    assert code == 0 and out["base"] == fork and _seen(repo) == fork, out
    (repo.parent / "base.txt").unlink()
    _git(repo, "checkout", "-q", "-b", "elsewhere", "main")
    (repo / "other.txt").write_text("other\n", encoding="utf-8", newline="\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "elsewhere")
    other = _git(repo, "rev-parse", "HEAD")
    _git(repo, "checkout", "-q", NAME)
    for value, why in ((other, "isn't an ancestor of HEAD"), ("no-such-commit", "names no commit")):
        code = sdlc.cmd_accept(repo, "001", base=value)
        out = json.loads(capsys.readouterr().out)
        assert code == 1 and out["passed"] is False and out["checks"] == [], out
        assert any(value in p and why in p for p in out["problems"]), out["problems"]
        assert _seen(repo) is None, "no check ran"


MERGE_BASE_CHECK = 'git diff --quiet "$(git merge-base HEAD main)" HEAD -- README.md'


def test_merge_base_checks_are_warned_never_refused(repo: Path, capsys) -> None:
    """511 R6: a check naming `merge-base` as a word gets one warning, naming it and
    `"$SDLC_BASE"`, and is never a problem: `checks` exits 0, `accept` runs it and judges it by
    its exit, `vet --strict` says nothing, and `preflight`'s `checks` part carries the warning.
    A file with no such check has none."""
    _git(repo, "checkout", "-q", "-b", NAME)
    _write(repo, _checks(_check("Plain", "true"), _check("Unchanged", MERGE_BASE_CHECK),
                         _check("Hyphenated", "echo no-merge-base-here")))  # fmt: skip
    found = _read(repo)
    assert found["problems"] == [] and len(found["warnings"]) == 1, found
    warning = found["warnings"][0]
    assert warning.startswith("checks.md: ## Unchanged: "), warning
    assert "git merge-base" in warning and '"$SDLC_BASE"' in warning, warning
    assert "stack" in warning, warning
    code, out = _cmd(capsys, sdlc.cmd_checks, repo)
    assert code == 0 and out["warnings"] == [warning], out
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 0 and out["passed"] and out["warnings"] == [warning], out
    assert [c["name"] for c in out["checks"]] == ["Plain", "Unchanged", "Hyphenated"]
    assert [p for p in sdlc.analyze(repo)["problems"] if p["kind"] == "checks"] == []
    sdlc.cmd_preflight(repo, "001")
    assert json.loads(capsys.readouterr().out)["checks"]["warnings"] == [warning]
    _write(repo, _checks(_check("Plain", "true")))
    assert _read(repo)["warnings"] == []


@pytest.mark.parametrize(
    ("command", "warned"),
    [
        ("grep -qF 'reopen a draft' README.md", True),
        ('grep -q "reopen a draft" docs/GUIDE.md', True),
        ("! grep -q 'reopen a draft' README.md", True),
        ("grep -c -e 'reopen a draft' -- README.md", True),
        ("grep -q 'reopen a draft' < README.md", True),
        ("sed -n '/Drafts/,/^## /p' README.md | grep -qF 'reopen a draft'", True),
        ("git grep -q 'reopen a draft' -- README.md", True),
        ("test -f README.md && grep -qF 'reopen a draft' README.md", True),
        ("tr -s '[:space:]' ' ' < README.md | grep -qF 'reopen a draft'", False),
        ("tr '\\n' ' ' < README.md | grep -qF 'reopen a draft'", False),
        ("grep -qF reopen README.md", False),
        ("grep -qF 'reopen' README.md", False),
        ("grep -qF 'reopen a draft' scripts/sdlc.py", False),
        ("echo README.md | grep -qF 'reopen a draft'", False),
        ("grep -qF 'reopen a draft", False),
        ("grep -qzE 'reopen[[:space:]]+a[[:space:]]+draft' README.md", False),
    ],
)
def test_a_phrase_grepped_line_by_line_in_a_doc_is_warned(
    repo: Path, capsys, command: str, warned: bool
) -> None:
    """605: a check that greps a phrase of two or more words in a `.md` file without first joining
    the file's whitespace gets one warning, naming the fix, the whole-file `grep -qzE` with
    whitespace as a class (652 R9); a one-word grep, a grep of a file that isn't `.md`, or one
    that reads the file joined or whole is not warned.
    Like the `merge-base` warning it is never a problem: `accept` judges the check by its exit."""
    _git(repo, "checkout", "-q", "-b", NAME)
    _write(repo, _checks(_check("Phrase", command)))
    found = _read(repo)
    assert found["problems"] == [] and len(found["checks"]) == 1, found
    if not warned:
        assert found["warnings"] == [], found
        return
    [warning] = found["warnings"]
    assert warning.startswith("checks.md: ## Phrase: "), warning
    assert "grep -qzE 'a[[:space:]]+b' <file>" in warning and "rewrap" in warning, warning
    assert "tr -s" not in warning, warning
    code, out = _cmd(capsys, sdlc.cmd_checks, repo)
    assert code == 0 and out["warnings"] == [warning], out


def test_the_phrase_warnings_shape_passes_the_read_only_list() -> None:
    """652 R9: the fix the phrase warning names is a shape the factory's precheck runs unattended,
    so a builder taking the warning's advice writes a check no person has to run."""
    path = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    spec = importlib.util.spec_from_file_location("factory_phrase", path)
    factory = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(factory)
    shape = sdlc.PHRASE_GREP_WARNING.rsplit(", ", 1)[1].replace("<file>", "README.md")
    assert shape.startswith("grep "), shape
    assert factory.landing.read_only_command(shape, ROOT) is None, shape


def test_a_check_with_both_shapes_gets_one_warning_naming_both(repo: Path) -> None:
    """605: a check naming `merge-base` that also greps a phrase in a doc gets one warning carrying
    both, since the landing shows one warning a check (`landing.warnings_by_check()`)."""
    _git(repo, "checkout", "-q", "-b", NAME)
    both = f"{MERGE_BASE_CHECK} && grep -qF 'reopen a draft' README.md"
    _write(repo, _checks(_check("Both", both)))
    [warning] = _read(repo)["warnings"]
    assert "git merge-base" in warning and "grep -qzE 'a[[:space:]]+b'" in warning, warning


# ---------------------------------------------------------------- 529: the limit, and running out


def _limits(monkeypatch) -> list[float]:
    """The limit each check is run under, as `_communicate_whole()` is given it."""
    seen: list[float] = []
    real = sdlc._communicate_whole

    def recorded(proc, timeout):
        seen.append(timeout)
        return real(proc, timeout)

    monkeypatch.setattr(sdlc, "_communicate_whole", recorded)
    return seen


# A check that hangs: the one whose limit `_hanging()` cuts short.
HANG = "sleep 30"


def _hanging(monkeypatch) -> list[float]:
    """`_limits()`, but a check running `HANG` is held to a fifth of a second, through the real
    `_communicate_whole()` and its kill: only the check that must run out waits less (670 R20)."""
    seen: list[float] = []
    real = sdlc._communicate_whole

    def recorded(proc, timeout):
        seen.append(timeout)
        return real(proc, 0.2 if HANG in proc.args[-1] else timeout)

    monkeypatch.setattr(sdlc, "_communicate_whole", recorded)
    return seen


def _after_start(monkeypatch, ready: Path) -> None:
    """The check's real limit counted from once its command has written `ready`, so what a test
    reads of a timed-out check never rests on its getting going inside the limit (670 R20)."""
    real = sdlc._communicate_whole

    def started(proc, timeout):
        until = time.monotonic() + 30
        while not ready.exists() and proc.poll() is None and time.monotonic() < until:
            time.sleep(0.02)
        return real(proc, timeout)

    monkeypatch.setattr(sdlc, "_communicate_whole", started)


@pytest.mark.parametrize(
    ("base", "own", "sleep", "passes"),
    [(1, 5, HANG, False), (5, 1, "true", True)],
    ids=["low", "high"],
)
def test_the_default_limit_is_the_base_branchs(
    repo: Path, capsys, monkeypatch, base: int, own: int, sleep: str, passes: bool
) -> None:
    """529 R2: the limit is read from the base branch's committed config, so a change that sets
    another on its own branch runs under the base's, whichever is higher: the limit the check is
    run under is the base's."""
    _limit(repo, base)
    _git(repo, "checkout", "-q", "-b", NAME)
    _limit(repo, own)
    _write(repo, _checks(_check("Sleeps", sleep)))
    seen = _hanging(monkeypatch)
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert seen == [base], seen
    assert out["passed"] is passes and code == (0 if passes else 1), out
    assert out["checks"][0]["timed_out"] is not passes and out["checks"][0]["timeout"] == base


@pytest.mark.parametrize("how", ["no key", "no base", "unparsed", "uncommitted"])
def test_the_limit_is_300_with_no_setting(repo: Path, capsys, monkeypatch, how: str) -> None:
    """529 R3: with no key, no base branch or a base config that won't parse, a check runs under
    300 seconds; an edit not committed on the base sets nothing."""
    _write(repo, _checks(_check("Holds", "true")))
    config = repo / ".sdlc" / "config.toml"
    if how == "no base":
        _limit(repo, 7)
        _git(repo, "branch", "-m", "main", "trunk-less")
    elif how == "unparsed":
        config.write_text("[checks\ntimeout = 7\n", encoding="utf-8", newline="\n")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", "broken")
    elif how == "uncommitted":
        config.write_text("[checks]\ntimeout = 7\n", encoding="utf-8", newline="\n")
    seen = _limits(monkeypatch)
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 0 and seen == [300], (seen, out)


def test_a_check_sets_its_own_limit_in_either_direction(repo: Path, capsys, monkeypatch) -> None:
    """529 R4, R6: a `Timeout:` line outside a fence is that check's limit over the repo's, longer
    or shorter; one inside a fence is output or a command, never a limit. `checks`, `accept` and
    `preflight` each say the limit that applies and whether the check's own line set it."""
    _limit(repo, 900)
    fenced = "What it printed:\n\n```text\nTimeout: 3\n```\n"
    _write(repo, _checks(_check("Plain", "true"), _check("Longer", "true", "Timeout: 1200"),
                         _check("Shorter", HANG, "Slow.\n\nTimeout: 1"),
                         _check("Fenced", "true", fenced)))  # fmt: skip
    want = [("Plain", 900, False), ("Longer", 1200, True), ("Shorter", 1, True),
            ("Fenced", 900, False)]  # fmt: skip

    def said(checks: list[dict]) -> list[tuple]:
        return [(c["name"], c["timeout"], c["timeout_set"]) for c in checks]

    code, out = _cmd(capsys, sdlc.cmd_checks, repo)
    assert code == 0 and said(out["checks"]) == want, out
    sdlc.cmd_preflight(repo, "001")
    assert said(json.loads(capsys.readouterr().out)["checks"]["checks"]) == want
    seen = _hanging(monkeypatch)
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert said(out["checks"]) == want and seen == [900, 1200, 1, 900], (seen, out)
    assert [c["passed"] for c in out["checks"]] == [True, True, False, True], out


def test_a_raised_limit_lets_a_slower_check_finish(repo: Path, capsys, monkeypatch) -> None:
    """529 R4: a check past the repo's limit passes within the longer one its own line sets: it
    is run under that one."""
    _limit(repo, 1)
    _write(repo, _checks(_check("Slow", "true", "Timeout: 5")))
    seen = _limits(monkeypatch)
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert seen == [5], seen
    assert code == 0 and out["passed"] and out["timed_out"] is False, out


def test_a_bad_limit_stops_checks_accept_and_vet(repo: Path, capsys) -> None:
    """529 R5: a `Timeout:` line that won't read is a problem everywhere `checks.md` is read, and
    its check never runs under a limit nobody asked for."""
    _write(repo, _checks(_check("Slow", "touch ran.txt", "Timeout: 2h")))
    for fn in (sdlc.cmd_checks, sdlc.cmd_accept):
        code, out = _cmd(capsys, fn, repo)
        assert code == 1 and out["problems"] == [f"checks.md: ## Slow: {LIMIT_RULE}"], out
    assert out["timed_out"] is False and not (repo / "ran.txt").exists()
    found = [p for p in sdlc.analyze(repo)["problems"] if p["kind"] == "checks"]
    assert len(found) == 1 and LIMIT_RULE in found[0]["detail"], found


HANGS = _check("Hangs", HANG, "Timeout: 1")
BROKE = _check("Broke", "exit 3")
IMITATES = _check("Imitates", "echo timed out after 300s; exit 1")


@pytest.mark.parametrize(
    ("sections", "each", "whole"),
    [
        ([HANGS, _check("Holds", "true")], [True, False], True),
        ([HANGS, BROKE], [True, False], False),
        ([BROKE], [False], False),
        ([IMITATES], [False], False),
        ([HANGS, "## No command\n\nJust prose.\n"], [True], False),
    ],
    ids=["alone", "beside-a-failure", "a-failure", "imitated", "beside-a-problem"],
)
def test_a_timeout_is_told_from_a_failure(
    repo: Path, capsys, monkeypatch, sections: list[str], each: list[bool], whole: bool
) -> None:
    """529 R7: a check stopped at its limit is `timed_out`, never by what it printed; the run is
    only when nothing but timeouts kept it from passing."""
    _write(repo, _checks(*sections))
    _hanging(monkeypatch)
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 1 and out["passed"] is False
    assert [c["timed_out"] for c in out["checks"]] == each and out["timed_out"] is whole, out
    for check in out["checks"]:
        if check["timed_out"]:
            assert check["exit"] is None and check["passed"] is False, check
            assert check["output"].endswith("timed out after 1s"), check


def test_a_check_that_cant_start_didnt_time_out(repo: Path, capsys, monkeypatch) -> None:
    """529 R7: a check that couldn't start has no exit either, and is a failure, not a timeout."""

    def refuses(proc, timeout):
        proc.communicate()
        raise OSError("no room")

    monkeypatch.setattr(sdlc, "_communicate_whole", refuses)
    _write(repo, _checks(_check("Holds", "true")))
    code, out = _cmd(capsys, sdlc.cmd_accept, repo)
    assert code == 1 and out["checks"][0]["exit"] is None, out
    assert out["checks"][0]["timed_out"] is False and out["timed_out"] is False, out
