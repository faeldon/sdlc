"""A spike on a seed (584): `factory.py spike` makes a throwaway checkout of the base branch for a
session the person starts, asks one question at its end, appends what it showed to the seed's
filed notes under a heading of its own, records its cost, and removes the checkout and its branch.

Each test builds a scratch host on `main` with a register, and runs the real `sdlc.py` through
its own `main()` in the test's process (`tests/in_process.py`), but the boundary set
(`REAL_PROCESS_TESTS`). The person's session is never started here: its work is a file written
in the spike's checkout, and its findings a file the test writes.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from contextlib import contextmanager
from pathlib import Path

import frontmatter
import in_process
import pytest
from factory_helpers import FACTORY_PY, ROOT, _git, _run, factory, needs_uv, sdlc


@pytest.fixture(autouse=True)
def _in_process(request, monkeypatch) -> None:
    """670 R1: every `sdlc.py` call runs in this process, but in the boundary set."""
    if not request.node.get_closest_marker("real_processes"):
        in_process.in_process(monkeypatch, factory, sdlc)


# A spike is the person's: a builder running this suite sets the agent marker, which it refuses.
pytestmark = pytest.mark.usefixtures("as_the_person")

IDEA = "2026-12-04-34"
BUG = "2026-12-04-35"
REGISTER = f"""\
# Inbox

> The register.

## [{IDEA}] [idea] Keep reopened drafts

Reopened drafts vanish on reload.

## [{BUG}] [bug] The drafts list crashes

Severity: high

It crashes.
"""
BRANCH = f"sdlc-spike/{IDEA}"
SPIKES = ".sdlc/reports/spikes"
NOTES = f".sdlc/reports/notes/{IDEA}.md"
FINDINGS = "### Tried\n\nA second table holds them.\n\n```\n## a fenced heading, kept\n```\n"
SKILL = ROOT / "plugins" / "factory" / "skills" / "spike" / "SKILL.md"
SDLC_PY = ROOT / "scripts" / "sdlc.py"


def _host(tmp_path: Path, config: str = "") -> Path:
    """A host on `main` with the register above and a `.gitignore` for worktrees, committed."""
    root = tmp_path / "host"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    if config:
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _files(root: Path) -> dict[str, bytes]:
    """Every file under `root` but git's own and the worktrees', by its posix path."""
    return {
        p.relative_to(root).as_posix(): p.read_bytes()
        for p in root.rglob("*")
        if p.is_file()
        and ".git" not in p.relative_to(root).parts
        and not p.relative_to(root).as_posix().startswith(".claude/worktrees/")
    }


def _git_state(root: Path) -> dict:
    return {
        "branches": _git(root, "branch", "--list", "--format=%(refname:short) %(objectname)"),
        "worktrees": _git(root, "worktree", "list", "--porcelain"),
        "head": _git(root, "rev-parse", "HEAD"),
    }


def _folder(root: Path, seed: str = IDEA) -> Path:
    return root / SPIKES / seed


def _tree(root: Path, seed: str = IDEA) -> Path:
    return root / ".claude" / "worktrees" / f"spike-{seed}"


def _spike(capsys, root: Path, mode: str | None = None, discard: bool = False, seed: str = IDEA):
    return _run(capsys, factory.cmd_spike, root, seed, mode, discard)


def _begun(tmp_path: Path, capsys, config: str = "") -> tuple[Path, dict]:
    root = _host(tmp_path, config)
    code, out = _spike(capsys, root, "begin")
    assert code == 0 and out["refusals"] == [], out
    return root, out


def _asked(capsys, root: Path, findings: str = FINDINGS) -> dict:
    (_folder(root) / "findings.md").write_text(findings, encoding="utf-8", newline="\n")
    code, out = _spike(capsys, root, "question")
    assert code == 0 and out["refusals"] == [], out
    return out


def _branch_exists(root: Path) -> bool:
    return bool(_git(root, "branch", "--list", BRANCH))


def _rows(root: Path) -> list[dict]:
    path = _folder(root) / "records.jsonl"
    if not path.is_file():
        return []
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines()]


def _taken(root: Path, idea: str) -> None:
    """An open change, 009, in a worktree of its own, with `idea: <idea>`."""
    tree = root.parent / "wt"
    _git(root, "worktree", "add", "-q", "-b", "009-keep-drafts", str(tree))
    folder = tree / ".sdlc" / "work" / "009-keep-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        f"---\nid: 009\nslug: keep-drafts\ntier: 1\nstage: plan\nidea: {idea}\n---\n\n"
        "# 009 — Keep drafts\n",
        encoding="utf-8",
    )
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "009")


# ---------------------------------------------------------------- R3: its state


@needs_uv
def test_spike_state_reads_none_open_and_ending(tmp_path, capsys, monkeypatch) -> None:
    """R3: given no flag, `spike` writes nothing and says `none`, `open` with where it is, or
    `ending` with the answer an end that stopped part way was given."""
    root = _host(tmp_path)
    files, git = _files(root), _git_state(root)
    code, out = _spike(capsys, root)
    assert code == 0 and out["state"] == "none", out
    assert (_files(root), _git_state(root)) == (files, git), "nothing written"
    _, begun = _begun_in(root, capsys)
    files, git = _files(root), _git_state(root)
    code, out = _spike(capsys, root)
    assert code == 0 and out["state"] == "open", out
    assert (out["worktree"], out["branch"]) == (begun["worktree"], BRANCH)
    assert (out["base"], out["started"]) == (begun["base"], begun["started"])
    assert (_files(root), _git_state(root)) == (files, git), "nothing written"
    _asked(capsys, root)

    def stop(*args, **kwargs):
        raise RuntimeError("stopped")

    monkeypatch.setattr(factory, "_spike_append", stop)
    with pytest.raises(RuntimeError):
        factory.cmd_spike(root, IDEA, "end", False)
    capsys.readouterr()
    code, out = _spike(capsys, root)
    assert code == 0 and (out["state"], out["answer"]) == ("ending", "keep"), out


def _begun_in(root: Path, capsys) -> tuple[Path, dict]:
    code, out = _spike(capsys, root, "begin")
    assert code == 0 and out["refusals"] == [], out
    return root, out


# ---------------------------------------------------------------- R4, R5: --begin


def _refusal_case(root: Path, case: str, monkeypatch) -> tuple[Path, str]:
    """Set the host up for `--begin`'s refusal `case`: the checkout it runs from and the id."""
    if case == "not-an-id":
        return root, "keep-drafts"
    if case == "worktree":
        tree = root.parent / "elsewhere"
        _git(root, "worktree", "add", "-q", "-b", "elsewhere", str(tree))
        return tree, IDEA
    if case == "off-base":
        _git(root, "checkout", "-q", "-b", "side")
        return root, IDEA
    if case == "unknown":
        return root, "2026-01-01-1"
    if case == "taken":
        _taken(root, IDEA)
    if case == "seed-folder":
        folder = root / ".sdlc" / "reports" / "seeds" / BUG
        folder.mkdir(parents=True)
        text = factory.entry_text(root, BUG) + "\n" + factory.entry_text(root, IDEA)
        (folder / "entry.md").write_text(text, encoding="utf-8", newline="\n")
    if case == "issues":
        monkeypatch.setattr(factory, "register_on_issues", lambda main: True)
    if case == "agent":
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    if case == "autopilot":
        monkeypatch.setattr(factory, "autopilot_running", lambda main: True)
    return root, IDEA


@needs_uv
@pytest.mark.parametrize(
    "case, why",
    [
        ("not-an-id", "isn't a register id"),
        ("worktree", "main checkout"),
        ("off-base", "base branch"),
        ("unknown", "no open idea or bug"),
        ("taken", "stage: spike"),
        ("seed-folder", f"seed {BUG} --discard"),
        ("issues", "GitHub issues"),
        ("agent", "the person's"),
        ("autopilot", "autopilot"),
    ],
)
def test_spike_begin_refuses_each_case_writing_nothing(
    tmp_path, capsys, monkeypatch, case, why
) -> None:
    """R4: each refusal exits 1, writes nothing, and names its way on."""
    root = _host(tmp_path)
    where, seed = _refusal_case(root, case, monkeypatch)
    files, git = _files(root), _git_state(root)
    code, out = _spike(capsys, where, "begin", seed=seed)
    assert code == 1 and out["refusals"], out
    assert any(why in r for r in out["refusals"]), out["refusals"]
    assert (_files(root), _git_state(root)) == (files, git), "nothing written"
    if case == "taken":
        assert "009-keep-drafts" in out["refusals"][0]


@needs_uv
def test_spike_begin_makes_the_worktree_on_the_base_tip_and_resumes(tmp_path, capsys) -> None:
    """R5: `--begin` makes `.claude/worktrees/spike-<id>` on a new `sdlc-spike/<id>` at the base
    branch's tip, writes `state.json`, and prints the brief; a rerun makes nothing and prints the
    same, `resumed`."""
    root, out = _begun(tmp_path, capsys)
    tree = _tree(root)
    tip = _git(root, "rev-parse", "main")
    assert Path(out["worktree"]).resolve() == tree.resolve() and tree.is_dir()
    assert (out["branch"], out["base"], out["resumed"]) == (BRANCH, tip, False)
    assert (
        _git(tree, "rev-parse", "HEAD") == tip and _git(tree, "branch", "--show-current") == BRANCH
    )
    assert out["entry"].startswith(f"## [{IDEA}] [idea] Keep reopened drafts\n")
    assert out["notes"] == {"path": NOTES, "exists": False}
    assert out["check"] == f"factory.py spike {IDEA} --check"
    assert out["heading"] == f"## From a spike, {out['started'][:10]}"
    assert out["findings"] == f"{SPIKES}/{IDEA}/findings.md"
    assert re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ", out["started"])
    state = json.loads((_folder(root) / "state.json").read_text(encoding="utf-8"))
    assert state == {"seed": IDEA, "worktree": f".claude/worktrees/spike-{IDEA}",
                     "branch": BRANCH, "base": tip, "started": out["started"]}  # fmt: skip
    assert _git(root, "status", "--porcelain") == "", "the main checkout stays clean"
    git, files = _git_state(root), _files(root)
    code, again = _spike(capsys, root, "begin")
    assert code == 0 and again["resumed"] is True, again
    assert {**again, "resumed": False} == out
    assert (_git_state(root), _files(root)) == (git, files), "a rerun makes nothing"


# ---------------------------------------------------------------- R6: never a change


@needs_uv
def test_a_standing_spike_is_never_a_change(tmp_path, capsys) -> None:
    """R6: with a spike open, no reader of change worktrees lists it, and numbering stays."""
    root = _host(tmp_path)
    number = sdlc.next_id(root)
    _begun_in(root, capsys)
    assert sdlc.next_id(root) == number
    assert sdlc.change_dirs(root) == [] and sdlc.ready_to_close(root) == []
    code, data, said = factory._sdlc(["status", "--json"], root)
    assert code == 0 and data["changes"] == [], said
    assert "spike" not in json.dumps(data["changes"])
    code, swept = _run(capsys, factory.cmd_sweep, root)
    assert code == 0 and swept["changes"] == [], swept
    state = sdlc._load_board().state(root)
    assert state["changes"] == [] and "spike" not in json.dumps(state["changes"])


# ---------------------------------------------------------------- R7: --check


@needs_uv
@pytest.mark.real_processes
def test_spike_check_holds_the_pool_and_writes_no_record(tmp_path, capsys, monkeypatch) -> None:
    """R7: the base branch's check runs in the spike's checkout through `_run_check()`, inside a
    gate's hold on the pool named `spike-<id>`, given no change folder; it writes no records-ledger
    row, and `status`, run by the check itself while it holds its slots, shows the hold."""
    command = (
        f'"{sys.executable}" "{SDLC_PY.as_posix()}" status > status.txt 2>&1; '
        "echo $? > code.txt; pwd > ran.txt"
    )
    root, _ = _begun(tmp_path, capsys, f"[commands]\ncheck = '{command}'\n")
    tree = _tree(root)
    events: list = []
    real_pool = factory.machine_pool.machine_slots

    @contextmanager
    def pool(where, machine, change, kind="gate", level="normal", held=0, **kw):
        events.append({"change": change, "kind": kind, **kw})
        with real_pool(where, machine, change, kind, level, held, **kw) as got:
            events.append("held")
            yield got
        events.append("let go")

    real_run = factory._run_check

    def run_check(where, cmd, capture, cpus, extra=None):
        events.append(("ran", Path(where).resolve()))
        return real_run(where, cmd, capture, cpus, extra)

    monkeypatch.setattr(factory.machine_pool, "machine_slots", pool)
    monkeypatch.setattr(factory, "_run_check", run_check)
    ledger = []
    monkeypatch.setattr(factory, "_append_ledger", lambda *a: ledger.append(a))
    files = _files(root)
    code = factory.cmd_spike(root, IDEA, "check", False)
    assert code == 0, capsys.readouterr()
    assert isinstance(events[0], dict), f"the check ran before the pool was asked: {events}"
    assert events[0]["change"] == f"spike-{IDEA}" and events[0]["kind"] == "gate"
    assert events[0].get("record") is None
    assert events[1:] == ["held", ("ran", tree.resolve()), "let go"]
    assert (tree / "ran.txt").read_text(encoding="utf-8").strip() == str(tree.resolve())
    assert (tree / "code.txt").read_text(encoding="utf-8").strip() == "0"
    assert "■ Machine:" in (tree / "status.txt").read_text(encoding="utf-8")
    assert ledger == [] and _files(root) == files, "no record, nothing in any change folder"


@needs_uv
def test_status_shows_a_spikes_ticket(tmp_path, capsys) -> None:
    """R7: a spike's ticket waiting in the gate queue shows in `status` without error."""
    root, _ = _begun(tmp_path, capsys)
    where = factory._slot_dir(root)
    token, fd = factory.machine_pool._take_ticket(where, f"spike-{IDEA}", "normal", 0, "gate", 2)
    try:
        code, _, said = factory._sdlc(["status"], root)
    finally:
        factory.machine_pool._drop_ticket(where, token, fd)
    assert code == 0 and "■ Gate queue: 1" in said and f"spike-{IDEA}" in said, said


@needs_uv
def test_spike_check_refuses_without_a_spike_or_a_check(tmp_path, capsys) -> None:
    """R7: no open spike, or no `[commands] check` on the base branch, is a refusal."""
    root = _host(tmp_path, "[commands]\ncheck = 'true'\n")
    code, out = _spike(capsys, root, "check")
    assert code == 1 and "no spike" in out["refusals"][0], out
    root, _ = _begun(tmp_path / "bare", capsys)
    code, out = _spike(capsys, root, "check")
    assert code == 1 and "[commands] check" in out["refusals"][0], out


# ---------------------------------------------------------------- R8: --question


@needs_uv
def test_spike_question_previews_the_section_as_appended(tmp_path, capsys) -> None:
    """R8: the preview holds the section exactly as it would be appended, the notes' path, the
    worktree and branch it removes and the uncommitted paths thrown away; `shown` holds the
    findings' hash; a `## ` inside a code fence passes."""
    root, begun = _begun(tmp_path, capsys)
    (_tree(root) / "scratch.py").write_text("print(1)\n", encoding="utf-8")
    (_tree(root) / "notes.txt").write_text("tried\n", encoding="utf-8")
    out = _asked(capsys, root)
    day, short = begun["started"][:10], begun["base"][:7]
    section = (
        f"## From a spike, {day}\n\n> From a spike session on {day}, in a throwaway checkout of "
        f"the base branch at {short}: what was tried and what it showed, never the person's "
        f"decision.\n\n{FINDINGS}"
    )
    assert out["section"] == section
    assert out["preview"].startswith(section)
    for word in (NOTES, f".claude/worktrees/spike-{IDEA}", BRANCH, "2 uncommitted paths"):
        assert word in out["preview"], word
    assert (
        out["question"]
        == f"Append these findings to {IDEA}'s notes and remove the spike's checkout?"
    )
    assert out["answers"] == ["yes, append and clean up", "edit the findings",
                              "not yet, keep working", "no, throw them away"]  # fmt: skip
    shown = (_folder(root) / "shown").read_text(encoding="utf-8").strip()
    assert shown == hashlib.sha256(FINDINGS.encode()).hexdigest()


@needs_uv
def test_spike_question_with_empty_findings_offers_only_an_end(tmp_path, capsys) -> None:
    """R8: with no findings, the question offers only ending with nothing appended."""
    root, _ = _begun(tmp_path, capsys)
    out = _asked(capsys, root, "\n")
    assert out["section"] is None and "nothing is appended" in out["preview"]
    assert out["answers"] == ["yes, clean up", "not yet, keep working"]


@needs_uv
@pytest.mark.parametrize("line", ["## Tried\n", "# Tried\n"])
def test_spike_question_refuses_a_heading_outside_a_fence(tmp_path, capsys, line) -> None:
    """R8: a `## ` line outside a code fence would end the section: refused, naming `###`."""
    root, _ = _begun(tmp_path, capsys)
    (_folder(root) / "findings.md").write_text(f"It holds.\n\n{line}", encoding="utf-8")
    code, out = _spike(capsys, root, "question")
    assert code == 1 and "###" in out["refusals"][0], out
    assert not (_folder(root) / "shown").exists()


@needs_uv
def test_spike_question_refuses_with_no_open_spike(tmp_path, capsys) -> None:
    root = _host(tmp_path)
    code, out = _spike(capsys, root, "question")
    assert code == 1 and "no spike" in out["refusals"][0], out


# ---------------------------------------------------------------- R9–R12: --end


def _ended(tmp_path: Path, capsys, discard: bool = False, notes: str | None = None) -> tuple:
    root, _ = _begun(tmp_path, capsys)
    if notes is not None:
        (root / NOTES).parent.mkdir(parents=True, exist_ok=True)
        (root / NOTES).write_text(notes, encoding="utf-8", newline="\n")
    asked = _asked(capsys, root)
    code, out = _spike(capsys, root, "end", discard)
    return root, asked, code, out


def _cleaned(root: Path) -> None:
    assert not _tree(root).exists() and not _branch_exists(root)
    assert sorted(p.name for p in _folder(root).iterdir()) == ["records.jsonl"]
    assert _git(root, "status", "--porcelain") == ""


@needs_uv
@pytest.mark.parametrize("before", [None, "# Keep reopened drafts\n\nThe supervisor's.\n\n\n"])
def test_spike_end_appends_the_section_and_cleans_up(tmp_path, capsys, before) -> None:
    """R9: the yes appends the section as previewed; the notes there before are a prefix of the
    notes after, and with none they start with the seed's heading; one row; the worktree, branch,
    state, findings and `shown` gone, the records kept."""
    root, asked, code, out = _ended(tmp_path, capsys, notes=before)
    assert code == 0 and out["refusals"] == [], out
    notes = (root / NOTES).read_text(encoding="utf-8")
    assert notes.endswith(asked["section"]) and notes.count("## From a spike") == 1
    if before is None:
        assert notes.startswith(f"# {IDEA} — Keep reopened drafts\n\n## From a spike")
    else:
        assert notes.startswith(before)
    assert [r["kept"] for r in _rows(root)] == [True]
    _cleaned(root)


# The steps of an end in order, each a function `--end` runs once the answer is recorded.
END_STEPS = ("_spike_answer", "_spike_append", "_spike_row", "_spike_remove_tree",
             "_spike_drop_branch", "_spike_clear")  # fmt: skip


@needs_uv
@pytest.mark.parametrize("step", END_STEPS)
def test_spike_end_finishes_once_however_it_stopped(tmp_path, capsys, monkeypatch, step) -> None:
    """R9: an end stopped right after any step finishes on a rerun, appending the section once,
    writing one row and leaving no worktree or branch."""
    root, _ = _begun(tmp_path, capsys)
    asked = _asked(capsys, root)
    real = getattr(factory, step)

    def stopped(*args, **kwargs):
        real(*args, **kwargs)
        raise RuntimeError(f"stopped after {step}")

    monkeypatch.setattr(factory, step, stopped)
    with pytest.raises(RuntimeError):
        factory.cmd_spike(root, IDEA, "end", False)
    capsys.readouterr()
    monkeypatch.setattr(factory, step, real)
    if (_folder(root) / "state.json").is_file():
        code, out = _spike(capsys, root, "end")
        assert code == 0 and out["refusals"] == [], out
    notes = (root / NOTES).read_text(encoding="utf-8")
    assert notes.count(asked["section"]) == 1
    assert len(_rows(root)) == 1
    _cleaned(root)


@needs_uv
def test_spike_end_refuses_findings_changed_since_the_question(tmp_path, capsys) -> None:
    """R9: findings edited after the question showed them are never appended unseen."""
    root, _ = _begun(tmp_path, capsys)
    _asked(capsys, root)
    (_folder(root) / "findings.md").write_text(FINDINGS + "Unseen.\n", encoding="utf-8")
    files, git = _files(root), _git_state(root)
    code, out = _spike(capsys, root, "end")
    assert code == 1 and "--question" in out["refusals"][0], out
    assert (_files(root), _git_state(root)) == (files, git)


@needs_uv
@pytest.mark.parametrize("before", [None, "# Keep reopened drafts\n\nThe supervisor's.\n"])
def test_spike_discard_leaves_the_notes(tmp_path, capsys, before) -> None:
    """R10: `--end --discard` appends nothing, writes the row with `kept: false`, cleans up."""
    root, _, code, out = _ended(tmp_path, capsys, discard=True, notes=before)
    assert code == 0 and out["answer"] == "discard", out
    if before is None:
        assert not (root / NOTES).exists()
    else:
        assert (root / NOTES).read_text(encoding="utf-8") == before
    assert [r["kept"] for r in _rows(root)] == [False]
    _cleaned(root)


@needs_uv
def test_spike_end_keeps_a_branch_with_a_commit(tmp_path, capsys) -> None:
    """R11: a commit on the spike's branch is never lost: the end removes the worktree, keeps the
    branch and the state, names `git branch -D` as the person's step and exits 1; a rerun after
    the person deletes the branch finishes."""
    root, _ = _begun(tmp_path, capsys)
    tree = _tree(root)
    (tree / "kept.txt").write_text("a commit\n", encoding="utf-8")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "a commit the spike shouldn't have made")
    commit = _git(tree, "rev-parse", "HEAD")
    _asked(capsys, root)
    code, out = _spike(capsys, root, "end")
    assert code == 1, out
    assert not tree.exists() and _git(root, "rev-parse", BRANCH) == commit
    assert (_folder(root) / "state.json").is_file()
    assert any(f"git branch -D {BRANCH}" in p for p in out["person"]), out
    assert any("a commit the spike shouldn't have made" in c for c in out["commits"]), out
    _git(root, "branch", "-D", BRANCH)
    code, out = _spike(capsys, root, "end")
    assert code == 0 and out["refusals"] == [], out
    assert len(_rows(root)) == 1 and (root / NOTES).read_text().count("## From a spike") == 1
    _cleaned(root)


@needs_uv
def test_spike_end_on_a_seed_no_longer_open(tmp_path, capsys) -> None:
    """R11: a seed taken by a change meanwhile gets nothing appended and no row; the end still
    cleans up and says why."""
    root, _ = _begun(tmp_path, capsys)
    _asked(capsys, root)
    _taken(root, IDEA)
    code, out = _spike(capsys, root, "end")
    assert code == 0 and out["appended"] is False and "009-keep-drafts" in out["why"], out
    assert not (root / NOTES).exists() and _rows(root) == []
    assert not _tree(root).exists() and not _branch_exists(root)
    assert not (_folder(root) / "state.json").exists()


@needs_uv
def test_a_spike_row_holds_only_names_and_numbers(tmp_path, capsys, monkeypatch) -> None:
    """R12: a row is `seed`, `started`, `ended`, `kept`, `base`, and `figures` or, when null,
    `why`: no question text, path or session id."""
    root, _, code, out = _ended(tmp_path, capsys)
    assert code == 0, out
    [row] = _rows(root)
    assert set(row) == {"seed", "started", "ended", "kept", "base", "figures", "why"}
    assert row["figures"] is None and "sdlc-spike" in row["why"], row
    # `why` alone may hold a `/`, the spike's branch; it is held to naming no path on the machine,
    # as is the whole row.
    assert "/" not in json.dumps({k: v for k, v in row.items() if k != "why"})
    _no_path(json.dumps(row), tmp_path)
    figures = {"sessions": 1, "elapsed": 12, "agent": 8, "in": 3, "cache_create": 35,
               "cache_read": 3500, "out": 35}  # fmt: skip
    real = factory._sdlc

    def sdlc_figures(args, cwd, **kw):
        if args[0] == "branch-figures":
            assert args[1:] == [BRANCH, "--since", row2_started[0]], args
            return 0, {"figures": figures, "why": None}, ""
        return real(args, cwd, **kw)

    row2_started: list = []
    monkeypatch.setattr(factory, "_sdlc", sdlc_figures)
    # A later spike on the same seed: never in the same second as the first, which a row is by.
    monkeypatch.setattr(factory, "_utc_now", lambda: "2099-01-01T00:00:00Z")
    code, begun = _spike(capsys, root, "begin")
    row2_started.append(begun["started"])
    _asked(capsys, root)
    code, out = _spike(capsys, root, "end")
    assert code == 0, out
    row = _rows(root)[-1]
    assert set(row) == {"seed", "started", "ended", "kept", "base", "figures"}
    assert row["figures"] == figures and factory.run_records.spike_rows(json.dumps(row)) == [row]


def _no_path(why: str, tmp_path: Path) -> None:
    """A row's `why` names no path on the machine: no absolute path, the home folder or the user."""
    for word in (str(tmp_path), str(Path.home()), Path.home().name, "Traceback"):
        assert word not in why, (word, why)
    assert not re.search(r"(?:^|[\s'\"(])(?:/|[A-Za-z]:\\)", why), why


@needs_uv
@pytest.mark.parametrize(
    "said",
    [
        (2, None, 'Traceback (most recent call last):\n  File "{home}/x/sdlc.py", line 9\n'),
        (0, {"figures": None, "why": "can't read {home}/.claude/projects/x.jsonl"}, ""),
    ],
    ids=["failed", "odd-why"],
)
def test_a_spike_row_why_is_fixed_words_and_the_exit(tmp_path, capsys, monkeypatch, said) -> None:
    """R12, D2: when `branch-figures` gives no figures for a reason of its own, or fails, the row's
    `why` is fixed words and its exit, never what the command printed, which can carry the
    machine's paths and the user's name into a committed `runs/spike.jsonl`."""
    code_said, json_said, text = said
    home = Path.home().as_posix()
    if json_said is not None:
        json_said = {**json_said, "why": json_said["why"].format(home=home)}
    real = factory._sdlc

    def sdlc_failing(args, cwd, **kw):
        if args[0] == "branch-figures":
            return code_said, json_said, text.format(home=home)
        return real(args, cwd, **kw)

    monkeypatch.setattr(factory, "_sdlc", sdlc_failing)
    root, _, code, out = _ended(tmp_path, capsys)
    assert code == 0, out
    [row] = _rows(root)
    assert row["figures"] is None
    assert row["why"] == f"sdlc.py branch-figures failed (exit {code_said})", row
    _no_path(row["why"], tmp_path)


def test_the_spike_writes_only_its_findings_unasked() -> None:
    """D1: the one grant that edits is a path rule on the findings file the brief names, which
    Claude Code applies to `Write` too; a file the experiment writes anywhere else asks first, so a
    session reading untrusted text can't write a hook or a test and run it through `--check`."""
    tools = frontmatter.load(SKILL)["allowed-tools"]
    assert not {"Write", "Edit", "NotebookEdit"} & set(tools), tools
    edits = [t for t in tools if re.match(r"(?:Write|Edit|NotebookEdit)\(", t)]
    findings = (factory.run_records.SPIKES / "*" / factory.SPIKE_FINDINGS).as_posix()
    assert edits == [f"Edit({findings})"], edits
    text = " ".join(frontmatter.load(SKILL).content.split())
    assert "asks the person first" in text


# ---------------------------------------------------------------- R2: no session, no other process


def test_the_spike_starts_no_session() -> None:
    """R2: no bash block in the skill runs `claude`, and no rule names it."""
    post = frontmatter.load(SKILL)
    assert not [r for r in post["allowed-tools"] if "claude " in r.replace("CLAUDE_PLUGIN", "")]
    blocks = re.findall(r"```bash\n(.*?)```", post.content, re.S)
    assert blocks, "the skill runs its script"
    for block in blocks:
        for line in block.splitlines():
            assert not re.match(r"\s*claude\b", line), line


@needs_uv
@pytest.mark.real_processes
def test_spike_runs_only_git_and_sdlc(tmp_path, capsys, monkeypatch) -> None:
    """R2: `factory.py spike` starts no process but `git` and `sdlc.py`, and under `--check` alone
    the base branch's `[commands] check`."""
    root = _host(tmp_path, "[commands]\ncheck = 'true'\n")
    started: list[tuple[str, list[str]]] = []
    real_run, real_popen = subprocess.run, subprocess.Popen

    def run(argv, *args, **kwargs):
        started.append((mode[0], [str(a) for a in argv]))
        return real_run(argv, *args, **kwargs)

    class Popen(real_popen):
        def __init__(self, argv, *args, **kwargs):
            started.append((mode[0], [str(a) for a in argv]))
            super().__init__(argv, *args, **kwargs)

    mode = ["begin"]
    monkeypatch.setattr(subprocess, "run", run)
    monkeypatch.setattr(subprocess, "Popen", Popen)
    for mode[0] in ("begin", "check", "question", "end"):
        if mode[0] == "question":
            (_folder(root) / "findings.md").write_text(FINDINGS, encoding="utf-8")
        code = factory.cmd_spike(root, IDEA, mode[0], False)
        capsys.readouterr()
        assert code == 0, mode[0]
    sdlc_path = str(factory.sdlc_path()[0])
    for step, argv in started:
        if argv[0] == "git" or sdlc_path in argv:
            continue
        assert step == "check" and argv == factory._sh("true"), (step, argv)
    assert any(step == "check" and argv == factory._sh("true") for step, argv in started)


@pytest.mark.real_processes
def test_spike_runs_through_the_cli(tmp_path) -> None:
    """The command as the skill runs it: `--discard` goes with `--end` alone."""
    done = subprocess.run(
        [sys.executable, str(FACTORY_PY), "spike", IDEA, "--question", "--discard"],
        cwd=tmp_path, capture_output=True, encoding="utf-8", errors="replace",
    )  # fmt: skip
    assert done.returncode == 2 and "--discard" in done.stderr, done.stderr


@pytest.mark.portable
def test_spike_marks_reads_a_spikes_own_section() -> None:
    """608 R3: what the spike's end appends is read as a finding, its day the spike's start, and
    answers a mark before it: the reader's heading is built from `SPIKE_HEADING`."""
    state = {"started": "2026-12-20T09:30:00Z", "base": "0123456789abcdef"}
    mark = "- (needs a spike: try it on a phone) Does the drawer fit?"
    text = f"# {IDEA} — Keep reopened drafts\n\n## Still open\n{mark}\n\n"
    text += factory.spike_section(state, "It fits.\n\n### What was tried\n\nA phone.\n")
    read = factory.spike_marks(text)
    assert read["findings"] == ["2026-12-20"], read
    assert [(m["question"], m["answered"]) for m in read["marks"]] == [
        ("Does the drawer fit?", True)
    ]


# ---------------------------------------------------------------- 602 R17: names from the id


@needs_uv
def test_a_spike_names_its_branch_and_worktree_from_its_id(tmp_path, capsys) -> None:
    """602 R17 (nit 2026-12-26-21): every reader builds the spike's branch and worktree from its
    id, never from `state.json`: with the state naming another branch and worktree, both real,
    the state, the brief and the question's preview name the spike's own, and `--end` removes
    the spike's own and deletes neither of the others."""
    root, _ = _begun(tmp_path, capsys)
    other_tree = root / ".claude" / "worktrees" / "elsewhere"
    _git(root, "worktree", "add", "-q", "-b", "other-branch", str(other_tree))
    path = _folder(root) / "state.json"
    state = json.loads(path.read_text(encoding="utf-8"))
    state.update(worktree=".claude/worktrees/elsewhere", branch="other-branch")
    path.write_text(json.dumps(state), encoding="utf-8")
    code, out = _spike(capsys, root)
    assert (out["worktree"], out["branch"]) == (_tree(root).as_posix(), BRANCH), out
    code, out = _spike(capsys, root, "begin")
    assert code == 0 and (out["worktree"], out["branch"]) == (_tree(root).as_posix(), BRANCH), out
    asked = _asked(capsys, root)
    removes = f"Removes: .claude/worktrees/spike-{IDEA} and branch {BRANCH}"
    assert removes in asked["preview"].splitlines(), asked["preview"]
    code, out = _run(capsys, factory.cmd_spike, other_tree, IDEA, "end", False)
    assert code == 0 and out["refusals"] == [], out
    _cleaned(root)
    assert other_tree.is_dir() and _git(root, "branch", "--list", "other-branch"), "kept"


# ---------------------------------------------------------------- 618: a base git can't misread


def _based(root: Path, base: str) -> None:
    path = _folder(root) / "state.json"
    state = json.loads(path.read_text(encoding="utf-8"))
    path.write_text(json.dumps({**state, "base": base}), encoding="utf-8")


@needs_uv
def test_a_spike_state_whose_base_isnt_an_object_id_reads_as_none(tmp_path, capsys) -> None:
    """618 (2026-12-26-49): a `base` that isn't a full hex object id is no state, so no git call
    is handed it; the id `--begin` wrote reads as it did."""
    root, _ = _begun(tmp_path, capsys)
    tip = _git(root, "rev-parse", "main")
    assert factory._spike_state(root, IDEA)["base"] == tip
    for base in ("--output=x", tip[:7], tip.upper(), f"{tip}\n", "main", ""):
        _based(root, base)
        assert factory._spike_state(root, IDEA) is None, base


@needs_uv
def test_a_spike_resumes_on_its_tip_not_an_edited_base(tmp_path, capsys) -> None:
    """618: with its checkout gone and `base` edited to an option, `--begin` starts afresh on the
    base branch's tip and never hands git the option."""
    root, _ = _begun(tmp_path, capsys)
    _git(root, "worktree", "remove", "--force", str(_tree(root)))
    _git(root, "branch", "-D", BRANCH)
    written = tmp_path / "written"
    _based(root, f"--output={written.as_posix()}")
    code, out = _spike(capsys, root, "begin")
    assert code == 0 and out["refusals"] == [], out
    assert _git(_tree(root), "rev-parse", "HEAD") == _git(root, "rev-parse", "main")
    state = json.loads((_folder(root) / "state.json").read_text(encoding="utf-8"))
    assert state["base"] == _git(root, "rev-parse", "main")
    assert not written.exists()


@needs_uv
def test_a_spike_end_never_hands_git_an_edited_base(tmp_path, capsys) -> None:
    """618: a branch holding a commit makes `--end` list it with `git log <base>..<branch>`; with
    `base` edited to `--output=<path>` the end is refused and that file is never written."""
    root, _ = _begun(tmp_path, capsys)
    tree = _tree(root)
    (tree / "kept.txt").write_text("a commit\n", encoding="utf-8")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "a commit")
    _asked(capsys, root)
    written = tmp_path / "written"
    # git appends `..<branch>` to the option's value, so the file it would write is under here.
    (tmp_path / f"written..{BRANCH.split('/')[0]}").mkdir()
    _based(root, f"--output={written.as_posix()}")
    code, out = _spike(capsys, root, "end")
    assert not (tmp_path / f"written..{BRANCH}").exists()
    assert code == 1 and out["refusals"], out
    assert _git(root, "rev-parse", "--verify", "-q", BRANCH)
