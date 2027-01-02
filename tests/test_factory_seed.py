"""A seed built in one answer (261): `seed` prepares a private draft folder, the spec-writer drafts
a Tier 2's spec there, `start` asks the one question, and `open-seed`, after the yes, opens the
change through `sdlc.py new` and writes what was shown.

It also covers a seed group (285), a held seed and its `After:` waits (291, 294), and `status`'s
copies of `seed`'s refusals, pinned to its own (284, 306). A test that opens a seed builds a
scratch host on `main` with a register, and runs the real `sdlc.py` through its own `main()` in
the test's process (`tests/in_process.py`), but the boundary set (`REAL_PROCESS_TESTS`); a
question's or a skill's wording is read alone. Agents are stand-ins for `_claude()`. Read against
`factory.py` and `autopilot.py` by 339.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import in_process
import orphans
import pytest
from factory_helpers import (
    FACTORY_PY,
    NAME,
    ROOT,
    _change,
    _git,
    _run,
    factory,
    needs_uv,
    sdlc,
    slug_holding,
    unpathed,
)


@pytest.fixture(autouse=True)
def _in_process(request, monkeypatch) -> None:
    """670 R1: every `sdlc.py` call runs in this process, but in the boundary set."""
    if not request.node.get_closest_marker("real_processes"):
        in_process.in_process(monkeypatch, factory, sdlc)


IDEA = "2026-12-04-34"
BUG = "2026-12-04-35"
FILED = "2026-12-04-36"
BAD_ISSUE = "2026-12-04-37"
# Two nits; `NIT` is a near id of `IDEA` (`…-3` against `…-34`), never named by it.
NIT = "2026-12-04-3"
NIT_2 = "2026-12-04-38"
REGISTER = f"""\
# Inbox

> The register.

## [{IDEA}] [idea] Keep reopened drafts

Reopened drafts vanish on reload.

## [{BUG}] [bug] The drafts list crashes

Severity: high
Origin: host

It crashes.

## [{FILED}] [idea] Show kept drafts

Issue: #12, #15

List them.

## [{BAD_ISSUE}] [idea] Trim the drafts list

Issue: soon

Trim it.

## [{NIT}] [nit] The drafts list logs twice

Theme: drafts
Paths: src/
Cost: S
Value: low
Raised by: 007-keep-drafts (correctness)

## [{NIT_2}] [nit] A draft's title isn't trimmed

Theme: drafts
Paths: src/
Cost: S
Value: low
Raised by: 007-keep-drafts (correctness)
"""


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


def _tree(root: Path) -> dict[str, bytes]:
    """Every file under `root` but git's own, by its posix path."""
    return {
        p.relative_to(root).as_posix(): p.read_bytes()
        for p in root.rglob("*")
        if p.is_file() and ".git" not in p.relative_to(root).parts
    }


def _git_state(root: Path) -> dict:
    return {
        "status": _git(root, "status", "--porcelain", "--untracked-files=all"),
        "branches": _git(root, "branch", "--list"),
        "worktrees": _git(root, "worktree", "list", "--porcelain"),
        "head": _git(root, "rev-parse", "HEAD"),
    }


SEEDS = ".sdlc/reports/seeds"
# The one file outside a seed folder the seed path may write: `_reports()`'s `.gitignore`, which
# keeps everything under `.sdlc/reports/` out of git.
REPORTS_IGNORE = ".sdlc/reports/.gitignore"


def _outside(before: dict, after: dict, seed: str) -> dict:
    """The files written, changed or removed outside the seed's folder."""
    inside = f"{SEEDS}/{seed}/"
    keys = (before.keys() | after.keys()) - {REPORTS_IGNORE}
    return {
        k: k in after for k in keys if not k.startswith(inside) and before.get(k) != after.get(k)
    }


# ---------------------------------------------------------------- R1, R2, R12: seed


@needs_uv
def test_seed_prepares_a_private_folder_and_nothing_else(tmp_path, capsys) -> None:
    """R1: `seed` writes `entry.md` in its folder, and nothing else in the checkout or git."""
    root = _host(tmp_path)
    git, files = _git_state(root), _tree(root)
    code, out = _run(capsys, factory.cmd_seed, root, BUG)
    assert code == 0 and out["refusals"] == [], out
    assert out["seed"] == BUG and out["folder"] == f"{SEEDS}/{BUG}"
    assert (out["kind"], out["title"]) == ("bug", "The drafts list crashes")
    assert (out["closes"], out["fixes"], out["origin"]) == ([], [BUG], "host")
    assert out["intent_template"].endswith("templates/intent.md")
    assert out["outcomes"] is None, "no product doc"
    assert (out["ids_from"], out["base"]) == ("local", "main")
    folder = root / SEEDS / BUG
    entry = (folder / "entry.md").read_text(encoding="utf-8")
    assert (
        entry.startswith(f"## [{BUG}] [bug] The drafts list crashes\n") and "It crashes." in entry
    )
    assert f"[{FILED}]" not in entry, "only its own entry"
    assert _git_state(root) == git
    assert _outside(files, _tree(root), BUG) == {}
    assert sorted(p.name for p in folder.iterdir()) == ["entry.md"]

    _, out = _run(capsys, factory.cmd_seed, root, FILED)
    assert (out["closes"], out["fixes"], out["origin"]) == ([12, 15], [], "self"), out


def _taken(root: Path, idea: str, body: str = "") -> None:
    """An open change, 009, in a worktree of its own, with `idea: <idea>` and `body` after its
    heading."""
    tree = root.parent / "wt"
    _git(root, "worktree", "add", "-q", "-b", "009-keep-drafts", str(tree))
    folder = tree / ".sdlc" / "work" / "009-keep-drafts"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(
        f"---\nid: 009\nslug: keep-drafts\ntier: 1\nstage: plan\nidea: {idea}\n---\n\n"
        f"# 009 — Keep drafts\n{body}",
        encoding="utf-8",
    )
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "009")


def _folder_of(root: Path, *ids: str) -> None:
    """A seed folder for `ids`, its lead first, as `seed` leaves it."""
    folder = root / SEEDS / ids[0]
    folder.mkdir(parents=True)
    text = "\n".join(factory.entry_text(root, i) for i in ids)
    (folder / "entry.md").write_text(text, encoding="utf-8", newline="\n")


def _refusal_case(root: Path, case: str) -> tuple[Path, str | list[str]]:
    """Set the host up for refusal `case`; the checkout `seed` runs from and what it names."""
    if case == "unknown":
        return root, "2026-01-01-1"
    if case == "group-unknown":
        return root, [IDEA, "2026-01-01-1"]
    if case in ("taken", "group-taken"):
        _taken(root, IDEA)
        return root, IDEA if case == "taken" else [BUG, IDEA]
    if case == "nit-taken":
        _taken(root, NIT)
        return root, [IDEA, NIT]
    if case == "nit-claimed-by-line":
        _taken(root, "", f"\n## Approach\n\nNits taken in: {NIT_2}\n")
        return root, [NIT, NIT_2]
    if case == "in-another-folder":
        _folder_of(root, BUG)
        return root, [IDEA, BUG]
    if case == "lead-holds-another-group":
        _folder_of(root, IDEA)
        return root, [IDEA, FILED]
    if case == "batch-in-group":
        return root, [IDEA, f"{BUG};{FILED}"]
    if case == "issue":
        return root, BAD_ISSUE
    if case == "worktree":
        tree = root.parent / "wt"
        _git(root, "worktree", "add", "-q", "-b", "elsewhere", str(tree))
        return tree, IDEA
    if case == "off-base":
        _git(root, "checkout", "-q", "-b", "side")
        return root, IDEA
    if case == "batch":
        return root, f"{IDEA};{BUG}"
    return root, IDEA


@needs_uv
@pytest.mark.parametrize(
    "case, config, why",
    [
        ("unknown", "", "no entry in the register"),
        ("taken", "", "already taken by open change"),
        ("issue", "", "Issue:"),
        ("worktree", "", "main checkout"),
        ("off-base", "", "base branch"),
        ("ignored", "", "/sdlc:intent"),
        ("batch", "", "/sdlc:intent"),
        ("group-unknown", "", "no entry in the register"),
        ("group-taken", "", "already taken by open change"),
        ("nit-taken", "", "isn't an open nit"),
        ("nit-claimed-by-line", "", "isn't an open nit"),
        ("in-another-folder", "", f"seed {BUG} --discard"),
        ("lead-holds-another-group", "", f"seed {IDEA} --discard"),
        ("batch-in-group", "", "/sdlc:intent"),
    ],
)
def test_seed_refuses_each_case_writing_nothing(tmp_path, capsys, case, config, why) -> None:
    """R2 (261, 285): each refusal exits 1, writes nothing, and names its way on: a group is
    refused whole."""
    root = _host(tmp_path, config)
    if case == "ignored":
        # A host that ignores the folder never tracked it: `check-ignore` reads the index.
        (root / ".gitignore").write_text(".claude/worktrees/\n.sdlc/work/\n", encoding="utf-8")
        _git(root, "rm", "-q", "--cached", ".sdlc/work/inbox.md")
        _git(root, "commit", "-qam", "ignore the work folder")
    where, seed = _refusal_case(root, case)
    git, files = _git_state(root), _tree(root)
    code, out = _run(capsys, factory.cmd_seed, where, seed)
    assert code == 1 and out["refusals"], out
    assert any(why in r for r in out["refusals"]), out["refusals"]
    if case in ("ignored", "batch", "batch-in-group"):
        assert any("yes, for the factory" in r for r in out["refusals"]), out["refusals"]
    assert _git_state(root) == git
    assert _tree(root) == files, "nothing written, the reports folder included"


@needs_uv
def test_discard_removes_only_the_seed_folder(tmp_path, capsys) -> None:
    """R12: `--discard` removes the seed's folder and nothing else; refused once `opened`."""
    root = _host(tmp_path)
    _run(capsys, factory.cmd_seed, root, IDEA)
    _run(capsys, factory.cmd_seed, root, BUG)
    (root / SEEDS / IDEA / "intent.md").write_text("---\ntier: 1\n---\n", encoding="utf-8")
    files = _tree(root)
    code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
    assert code == 0 and out["discarded"] is True, out
    assert not (root / SEEDS / IDEA).exists()
    after = _tree(root)
    assert {k for k in files if k not in after} == {
        f"{SEEDS}/{IDEA}/entry.md",
        f"{SEEDS}/{IDEA}/intent.md",
    }
    assert {k: v for k, v in files.items() if k in after} == after, "nothing else changed"
    assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == REGISTER
    code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
    assert code == 0 and out["discarded"] is False, "nothing to discard is no refusal"
    (root / SEEDS / BUG / "opened").write_text("010-drafts-crash\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_seed, root, BUG, True)
    assert code == 1 and "open-seed" in out["refusals"][0], out
    assert (root / SEEDS / BUG / "entry.md").is_file()

    _run(capsys, factory.cmd_seed, root, BUG, True)
    (root / SEEDS / BUG / "opened").unlink()
    _run(capsys, factory.cmd_seed, root, BUG, True)
    code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED])
    assert code == 0, out
    files = _tree(root)
    code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED], True)
    assert code == 1 and "lead" in out["refusals"][0], "285 R12: --discard takes the lead alone"
    assert _tree(root) == files
    code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
    assert code == 0 and out["discarded"] is True and list((root / SEEDS).iterdir()) == [], out


@needs_uv
def test_seed_takes_a_group_into_one_folder(tmp_path, capsys) -> None:
    """285 R1: a group's entries go into its lead's folder, in the order given, a repeat once, and
    each field is the group's, never the lead's alone; nothing else is written."""
    root = _host(tmp_path)
    git, files = _git_state(root), _tree(root)
    code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED, IDEA])
    assert code == 0 and out["refusals"] == [], out
    assert (out["seed"], out["ids"], out["folder"]) == (IDEA, [IDEA, FILED], f"{SEEDS}/{IDEA}")
    assert (out["idea"], out["fixes"], out["nits"]) == ([IDEA, FILED], [], [])
    assert (out["closes"], out["origin"], out["worktree_setup"]) == ([12, 15], "self", None)
    assert [(e["id"], e["kind"], e["title"], e["closes"], e["origin"]) for e in out["entries"]] == [
        (IDEA, "idea", "Keep reopened drafts", [], "self"),
        (FILED, "idea", "Show kept drafts", [12, 15], "self"),
    ]
    entry = (root / SEEDS / IDEA / "entry.md").read_text(encoding="utf-8")
    assert entry == factory.entry_text(root, IDEA) + "\n" + factory.entry_text(root, FILED)
    assert [i for i, _ in factory.run_records.seed_entries(entry)] == [IDEA, FILED]
    assert _git_state(root) == git and _outside(files, _tree(root), IDEA) == {}
    _run(capsys, factory.cmd_seed, root, IDEA, True)

    code, out = _run(capsys, factory.cmd_seed, root, [BUG, IDEA])
    assert code == 0, out
    assert (out["seed"], out["kind"], out["idea"], out["fixes"]) == (BUG, "bug", [BUG, IDEA], [BUG])
    assert out["origin"] == "host", "any entry from a host makes the group's"
    _run(capsys, factory.cmd_seed, root, BUG, True)

    code, out = _run(capsys, factory.cmd_seed, root, [NIT, NIT_2])
    assert code == 0, out
    assert (out["kind"], out["title"]) == ("nit", "The drafts list logs twice")
    assert (out["idea"], out["fixes"], out["nits"], out["closes"]) == ([], [], [NIT, NIT_2], [])


@needs_uv
@pytest.mark.real_processes
def test_seed_runs_through_the_cli_for_one_id_or_several(tmp_path) -> None:
    """285 R1, R12: `factory.py seed` as the skill runs it, through `main()`, takes one id or a
    group, and `--discard` the lead: `id` is a list there, never read as one change's id, even
    with an open change's worktree to look through."""
    root = _host(tmp_path)
    _taken(root, BUG)

    def cli(*argv: str) -> tuple[int, dict]:
        done = subprocess.run(
            [sys.executable, str(FACTORY_PY), "seed", *argv], cwd=root, capture_output=True,
            encoding="utf-8", errors="replace",
        )  # fmt: skip
        assert done.stdout, done.stderr
        return done.returncode, json.loads(done.stdout)

    code, out = cli(IDEA, FILED)
    assert code == 0 and out["ids"] == [IDEA, FILED], out
    code, out = cli(IDEA, "--discard")
    assert code == 0 and out["discarded"] is True, out
    code, out = cli(FILED)
    assert code == 0 and out["ids"] == [FILED], out


@needs_uv
def test_seed_with_worktree_setup_runs_nothing(tmp_path, capsys) -> None:
    """285 R4: a repo with `commands.worktree_setup` is no refusal: `seed` names it and runs
    nothing."""
    marker = tmp_path / "marker"
    command = f"echo ran >> {marker.as_posix()}"
    root = _host(tmp_path, f'[commands]\nworktree_setup = "{command}"\n')
    code, out = _run(capsys, factory.cmd_seed, root, IDEA)
    assert code == 0 and out["refusals"] == [], out
    assert out["worktree_setup"] == command and not marker.exists()


# ---------------------------------------------------------------- R3: the seed's spec-writer


def _draft(tier: int = 2, slug: str = "keep-drafts", serves: str = "none") -> str:
    """A draft intent as the supervisor writes it into the seed folder."""
    approach = "\n## Approach\n\nKeep them.\n" if tier == 1 else ""
    return (
        f"---\nid: NNN\nslug: {slug}\ntier: {tier}\nstage: plan\ndepends_on:\n"
        f"serves: {serves}\norigin: self\nidea: {IDEA}\n---\n\n"
        "# NNN — Keep reopened drafts\n\n## Problem\n\nReopened drafts vanish on reload.\n\n"
        f"## Outcome\n\n- A reopened draft survives a reload.\n{approach}"
    )


SPEC_REPLY = (
    "Here is the draft.\n\n---\nid: NNN\nslug: keep-drafts\nkind: spec\n---\n\n"
    "# NNN — Keep reopened drafts · spec\n\n## Requirements\n\nR1. A reopened draft survives.\n\n"
    "## Design\n\nOne table.\n---\n\n- Resolved: none.\n"
)


def _seeded(
    tmp_path: Path, capsys, tier: int = 2, seed: str = IDEA, config: str = ""
) -> tuple[Path, Path]:
    """A host with `seed` prepared and its draft intent written; the host and the seed folder."""
    root = _host(tmp_path, config)
    code, out = _run(capsys, factory.cmd_seed, root, seed)
    assert code == 0, out
    folder = root / SEEDS / seed
    (folder / "intent.md").write_text(_draft(tier), encoding="utf-8", newline="\n")
    return root, folder


class Session:
    """A stand-in for `_claude()`: records each call's argv and cwd, replies `reply`."""

    def __init__(self, reply: str = SPEC_REPLY) -> None:
        self.reply, self.calls = reply, []

    def __call__(self, argv, cwd):
        self.calls.append({"argv": argv, "cwd": cwd})
        return 0, [self.reply], None, {"cost_usd": 0.5, "input_tokens": 10}, []


@needs_uv
def test_seed_spec_runs_in_the_main_checkout_and_files_in_the_seed_folder(
    tmp_path, capsys, monkeypatch
) -> None:
    """R3: the spec-writer runs in the main checkout before any change exists, told the seed
    folder and that it isn't opened; its reply, session and figures go to the folder's `runs/`;
    `--revise` and `--recheck` resume it; a missing folder, draft or Tier 2 runs no agent."""
    root, folder = _seeded(tmp_path, capsys)
    session = Session()
    monkeypatch.setattr(factory, "_claude", session)
    git = _git_state(root)
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    assert code == 0, out
    [call] = session.calls
    assert Path(call["cwd"]).resolve() == root.resolve()
    argv = call["argv"]
    assert argv[4] == "sdlc-factory:spec-writer" and "--session-id" in argv
    assert argv[2] == factory.seed_spec_prompt(root, folder, None, False)
    assert f"{SEEDS}/{IDEA}" in argv[2] and factory.prompt_part("spec", "seed") in argv[2]
    assert out["to"] == f"{SEEDS}/{IDEA}/runs/spec-draft.md"
    assert out["questions"] == f"{SEEDS}/{IDEA}/runs/spec-questions.md"
    assert out["preamble"] == "Here is the draft."
    assert out["preview"] == "## Requirements\n\nR1. A reopened draft survives."
    draft = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
    assert draft.startswith("---\nid: NNN\n") and "One table." in draft
    sessions = (folder / "runs" / "spec-writer.sessions").read_text(encoding="utf-8").split()
    assert len(sessions) == 1
    # 454 R4, R5: the spec-writer's own effort, and the start a resume keeps.
    assert argv[argv.index("--effort") + 1] == "high", argv
    assert factory.session_start(root, folder, sessions[0])["effort"] == "high"
    [row] = factory.cost_rows(folder)
    assert (row["role"], row["purpose"], row["cost_usd"]) == ("spec-writer", "spec", 0.5)
    assert _git_state(root) == git, "no branch, worktree, commit or tracked change"

    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] R1 (person, revise): drop the table\n", encoding="utf-8"
    )
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
    assert code == 0, out
    argv = session.calls[-1]["argv"]
    assert argv[2] == factory.prompt_part("spec", "revise", words="drop the table")
    assert argv[-2:] == ["--resume", sessions[0]]
    assert argv[argv.index("--effort") + 1] == "high", "a resume keeps its start's effort"
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, True)
    assert code == 0 and session.calls[-1]["argv"][2] == factory.prompt_part("spec", "recheck")
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R2", False)
    assert code == 1 and "R2" in out["refusals"][0]

    calls = len(session.calls)
    _run(capsys, factory.cmd_seed, root, BUG)
    code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
    assert code == 1 and "intent.md" in out["refusals"][0], out
    (root / SEEDS / BUG / "intent.md").write_text(_draft(1), encoding="utf-8")
    code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
    assert code == 1 and "Tier 2" in out["refusals"][0], out
    code, out = _run(capsys, factory.cmd_seed_spec, root, FILED, None, False)
    assert code == 1 and "seed " + FILED in out["refusals"][0], out
    assert len(session.calls) == calls, "a refusal runs no agent"


HOST_PATTERN = r"(?i)\bwidget-\d+\b"


@needs_uv
@pytest.mark.parametrize("redact", [True, False])
def test_a_seed_spec_draft_is_filed_redacted(tmp_path, capsys, monkeypatch, redact) -> None:
    """440: with the base branch's `[evidence] redact` set, the seed's `runs/spec-draft.md`, the
    draft `open-seed` moves into the change and `write-spec` copies to `spec.md`, holds no match
    of it, each written `<redacted>`; with none set, it is filed as `_placeholders()` leaves it."""
    config = f"[evidence]\nredact = ['{HOST_PATTERN}']\n" if redact else ""
    root, folder = _seeded(tmp_path, capsys)
    if config:
        (root / ".sdlc" / "factory.toml").write_text(config, encoding="utf-8", newline="\n")
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "redact")
    reply = SPEC_REPLY.replace("One table.", "One table, as Widget-42 keeps it.")
    monkeypatch.setattr(factory, "_claude", Session(reply))
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    assert code == 0, out
    draft = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
    if redact:
        assert not re.search(HOST_PATTERN, draft), draft
        assert "One table, as <redacted> keeps it." in draft
    else:
        assert "One table, as Widget-42 keeps it." in draft


@needs_uv
def test_seed_spec_scaffold_matches_render_template(tmp_path, capsys, monkeypatch) -> None:
    """R3: the scaffold the spec-writer fills is the spec template as `sdlc.py`'s
    `render_template()` renders it, `NNN` kept, with the draft's slug and title and today."""
    root, folder = _seeded(tmp_path, capsys)
    monkeypatch.setattr(factory, "_claude", Session())
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    assert code == 0, out
    stamp = date.today().isoformat()
    want, _ = sdlc.render_template(root, "spec.md", "NNN", "keep-drafts", stamp,
                                   "Keep reopened drafts")  # fmt: skip
    assert (folder / "spec.md").read_text(encoding="utf-8") == want


def test_agent_takes_a_seed_only_for_the_spec(tmp_path, monkeypatch) -> None:
    """`agent <seed id>` reaches the seed form for `--task spec` alone."""
    seen = []
    monkeypatch.setattr(factory, "cmd_seed_spec", lambda *a: seen.append(a) or 0)
    args = factory.argparse.Namespace(
        id=IDEA, task="spec", seed=None, role=None, decision=None, revise="R1", recheck=False
    )
    assert factory.cli_agent(tmp_path, args) == 0 and seen == [(tmp_path, IDEA, "R1", False)]
    args.task = "build"
    with pytest.raises(factory.UsageError, match="only --task spec"):
        factory.cli_agent(tmp_path, args)


# ---------------------------------------------------------------- R4, R5, R13: start


def _start(tier: int = 2) -> dict:
    """`start`'s run fields, as the seed form gives them, without a repo."""
    cfg, _ = factory.load_config(Path("/nonexistent"))
    light = {**cfg["light"], "reviewers": factory.light_reviewers(cfg, tier)}
    return {**cfg, "light": light, "max_runs": factory.max_runs(cfg), "seed": IDEA,
            "tier": tier, "slug": "keep-drafts", "spec": tier == 2, "base": "main"}  # fmt: skip


OUTCOMES = [{"id": "O1", "name": "First closed change"}, {"id": "O3", "name": "Few stops"}]


@pytest.mark.portable
def test_seed_question_names_tier_serving_origin_issue_and_spend() -> None:
    """R4: the question opens the seed as a change of its tier, names what it serves and where it
    came from, the issue with GitHub numbering, the worktree, a Tier 2's spec and its spend, and
    then asks `build_question()`'s run clauses, unchanged."""
    start, check, sensitive = _start(2), "./check.sh", ["src/secret/"]
    serving = factory.serving_clause("[O3]", OUTCOMES)
    q = factory.seed_question(start, check, sensitive, serving, "self", "github")
    assert q.startswith(
        f"Open {IDEA} as Tier 2 change NNN-keep-drafts (NNN if still free when created), "
        "serving O3 (Few stops), found here, opening its GitHub issue with this title and "
        "intent, in a new worktree and branch off main, write this spec (the spec-writer's draft "
        "run already spent), and run the factory on it: the builder plans and builds it, the "
        "base branch's gate ./check.sh runs"
    ), q
    clauses = factory.run_clauses(start, check, sensitive)
    assert clauses in q and q.endswith(
        f"{clauses} (yes / edit the intent / revise a requirement / change the tier)"
    )
    assert (
        clauses
        == factory.build_question({**start, "change": "008-x"}, check, sensitive)
        .split("plans and builds it", 1)[1]
        .rsplit(" (yes", 1)[0]
    ), "the run clauses, unchanged"

    start = _start(1)
    q = factory.seed_question(start, None, [], None, "host", "local")
    assert q.startswith(
        f"Open {IDEA} as Tier 1 change NNN-keep-drafts (NNN if still free when created), "
        "found in a host, in a new worktree and branch off main, and run the factory on it"
    ), q
    assert "GitHub" not in q and "spec" not in q.split("run the factory")[0]
    assert q.endswith("(yes / edit the intent / change the tier / no)")
    assert factory.serving_clause("none", OUTCOMES) == "serving no outcome"
    assert factory.serving_clause("", OUTCOMES) == "serving no outcome", "410 R4: no line is none"
    assert factory.serving_clause("[]", OUTCOMES) == "serving no outcome", "447: nor is []"
    assert factory.serving_clause("[O1, O3]", OUTCOMES) == (
        "serving O1 (First closed change) and O3 (Few stops)"
    )
    assert factory.serving_clause("[O3]", None) is None, "no product doc: no clause"


SETUP = "make setup {worktree} {main}"


@pytest.mark.portable
def test_seed_question_names_every_id_and_the_setup() -> None:
    """285 R5: the question opens every id of the group, and names the setup command as
    configured, placeholders unfilled; the preview adds its line before the run's; one seed with
    no setup is worded as before, byte for byte."""
    start = {**_start(2), "ids": [IDEA, FILED, BUG]}
    q = factory.seed_question(start, None, [], None, "self", "local", setup=SETUP)
    assert q.startswith(
        f"Open {IDEA}, {FILED} and {BUG} as Tier 2 change NNN-keep-drafts (NNN if still free "
        "when created), found here, in a new worktree and branch off main, set up by running "
        f"`{SETUP}` from the main checkout, write this spec"
    ), q
    one = _start(1)
    assert factory.seed_question(one, None, [], None, "self", "local") == factory.seed_question(
        {**one, "ids": [IDEA]}, None, [], None, "self", "local", setup=None
    )
    assert "set up by" not in factory.seed_question(one, None, [], None, "self", "local")
    models = {r: "opus" for r in factory.ROLES}
    one = {**one, "models_at": {"light": models, "full": models}}
    preview = factory.seed_preview(_draft(1), None, one, None, setup=SETUP)
    assert f"\nWorktree setup: {SETUP}\n" in preview
    assert preview.index("## Outcome") < preview.index("Worktree setup:") < preview.index("Gate:")
    assert "Worktree setup" not in factory.seed_preview(_draft(1), None, one, None)


DRAFTED_SPEC = (
    "---\nid: NNN\nslug: keep-drafts\nkind: spec\n---\n\n# NNN — Keep reopened drafts · spec\n\n"
    "## Requirements\n\nR1. A reopened draft survives.\n\n## Design\n\nOne table.\n"
)


SENSITIVE = '[review]\nsensitive = ["src/auth/"]\n'


@needs_uv
@pytest.mark.parametrize(
    "config, rounds, named",
    [(SENSITIVE, "", True), ("", "", False),
     (SENSITIVE, "rounds = 2\n\n[light]\nrounds = 2\n", False)],
    ids=["sensitive", "none", "equal"],
)  # fmt: skip
def test_a_seeds_preview_names_the_docs_round_its_question_names(
    tmp_path, capsys, config, rounds, named
) -> None:
    """514 R1, R2: a seed's preview names the docs-only round exactly when its question does (210,
    as a change's `start` keeps them): with the base branch's `[review] sensitive` and the default
    rounds, both; with no list, or `[light] rounds` equal to `rounds`, neither. The question's
    words are its details, the long form up to its answers (499 R1)."""
    root, _ = _seeded(tmp_path, capsys, tier=1, config=config)
    if rounds:
        (root / ".sdlc" / "factory.toml").write_text(rounds, encoding="utf-8", newline="\n")
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "rounds")
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0, out
    [line] = [x for x in out["preview"].splitlines() if x.startswith("Rounds: ")]
    assert re.fullmatch(
        r"Rounds: full, up to \d \(.+\); light, up to \d \(.+\)"
        r"(, plus one docs-only round)?; at most \d+ agent runs",
        line,
    ), line
    in_question = "plus one docs-only round" in out["details"]
    assert ("plus one docs-only round" in line) is in_question is named, (line, out["details"])


@needs_uv
def test_seed_start_takes_model_fable_as_start_does(tmp_path, capsys, monkeypatch) -> None:
    """454 R8, R9: the seed form's `--model fable` shows the builder on Fable at its effort, in
    its question and preview, writing no Fable record; refused under autopilot."""
    root, folder = _seeded(tmp_path, capsys, tier=1)
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build", "fable")
    assert code == 0, out
    assert (out["fable"]["chosen"], out["fable"]["round"]) == (True, 1)
    assert out["models_at"]["full"]["builder"] == "fable"
    assert out["efforts_at"]["light"]["builder"] == "high"
    assert f"the builder on Fable ({factory.FABLE_SPEND})" in out["question"]
    assert f"Fable: builder; {factory.FABLE_SPEND}" in out["preview"].splitlines()
    assert out["fable"]["preview"] == out["preview"]
    assert not (folder / factory.FABLE_RECORD).exists()
    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build", "fable")
    assert code == 1 and any("autopilot" in r for r in out["refusals"]), out


@needs_uv
def test_the_seeds_shown_names_its_inputs_never_its_question(tmp_path, capsys) -> None:
    """499 R7: `shown` keys exactly what the yes binds, by its inputs: the drafts, the ids, the
    setup command, `hold_only` and the notes, never the question's short form or its details."""
    root, folder = _seeded(tmp_path, capsys)
    (folder / "runs").mkdir()
    (folder / "runs" / "spec-draft.md").write_text(DRAFTED_SPEC, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0 and out["question"] and out["details"], out
    shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
    assert sorted(shown) == ["hold_only", "ids", "intent", "notes", "setup", "spec"], shown
    texts = {hashlib.sha256(out[k].encode("utf-8")).hexdigest() for k in ("question", "details")}
    assert not texts & set(map(str, shown.values())), "no text of the question is hashed"


@needs_uv
def test_seed_start_writes_only_shown(tmp_path, capsys) -> None:
    """R5: `start` in the seed form writes only `shown`, the hashes of what it showed; R4: its
    JSON holds the run's fields, the seed's, and the question and preview the script words."""
    root, folder = _seeded(tmp_path, capsys)
    (folder / "runs").mkdir()
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 1 and "--task spec" in out["refusals"][0], "a Tier 2 needs its spec draft"
    assert not (folder / "shown").exists()
    (folder / "runs" / "spec-draft.md").write_text(DRAFTED_SPEC, encoding="utf-8", newline="\n")
    git, files = _git_state(root), _tree(root)
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0 and out["refusals"] == [], out
    after = _tree(root)
    assert {k for k in after if files.get(k) != after[k]} == {f"{SEEDS}/{IDEA}/shown"}
    assert set(files) <= set(after) and _git_state(root) == git
    shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
    assert shown == {
        "intent": sha(folder / "intent.md"),
        "spec": sha(folder / "runs" / "spec-draft.md"),
        "ids": [IDEA],
        "setup": None,
        "hold_only": False,
        "notes": None,
    }
    assert (out["seed"], out["tier"], out["slug"], out["spec"]) == (IDEA, 2, "keep-drafts", True)
    for key in ("reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui", "base"):
        assert key in out, key
    assert "change" not in out or out["change"] is None
    asked = factory.seed_question(out, None, [], None, "self", "local")
    assert out["details"] == asked.rpartition(" (")[0], "499 R1: the details are today's text"
    preview = out["preview"]
    assert preview.startswith("id: NNN\nslug: keep-drafts\ntier: 2\n"), preview
    for part in (
        "## Problem\n\nReopened drafts",
        "## Outcome\n\n- A reopened",
        "## Requirements\n\nR1. A reopened draft survives.",
        "Gate: no gate configured",
    ):
        assert part in preview, part  # fmt: skip
    assert "One table." not in preview, "the Requirements alone of the spec"

    (folder / "intent.md").write_text(_draft(1), encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0 and out["spec"] is False and "Requirements" not in out["preview"], out
    assert json.loads((folder / "shown").read_text(encoding="utf-8"))["spec"] is None


@needs_uv
@pytest.mark.parametrize("tier", [1, 2])
def test_seed_start_refuses_a_nit_not_taken_in(tmp_path, capsys, tier) -> None:
    """285 R7: every nit of the group must be on the drafts' `Nits taken in:` line, a Tier 1's
    Approach or a Tier 2's spec Requirements, each id whole: an id in prose alone, or a near id
    (`…-34` for `…-3`), takes nothing, and `start` writes no `shown`."""
    root = _host(tmp_path)
    code, out = _run(capsys, factory.cmd_seed, root, [IDEA, NIT, NIT_2])
    assert code == 0, out
    folder = root / SEEDS / IDEA
    where = folder / ("intent.md" if tier == 1 else "runs/spec-draft.md")
    heading = "## Approach" if tier == 1 else "## Requirements"
    draft = _draft(tier).split("\n## Approach", 1)[0]
    (folder / "runs").mkdir()

    def write(section: str) -> None:
        (folder / "intent.md").write_text(
            draft + (f"\n{heading}\n\n{section}\n" if tier == 1 else ""), encoding="utf-8"
        )
        if tier == 2:
            where.write_text(
                DRAFTED_SPEC.replace("## Requirements\n\n", f"## Requirements\n\n{section}\n\n"),
                encoding="utf-8",
            )

    write(f"Fixes {NIT_2} in passing.\n\nNits taken in: {IDEA}.")
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 1 and not (folder / "shown").exists(), out
    [why] = out["refusals"]
    assert NIT in why and NIT_2 in why and "Nits taken in:" in why, why
    write(f"Nits taken in: {NIT}, {NIT_2}.")
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0 and out["ids"] == [IDEA, NIT, NIT_2], out
    assert json.loads((folder / "shown").read_text(encoding="utf-8"))["ids"] == [IDEA, NIT, NIT_2]
    assert out["details"].startswith(f"Open {IDEA}, {NIT} and {NIT_2} as Tier {tier}")
    assert out["question"].startswith(f"Yes opens {IDEA}, {NIT} and {NIT_2} as Tier {tier}")


def test_start_routes_a_seed_to_its_form(tmp_path, monkeypatch) -> None:
    """A register id goes to the seed form, a change number to `cmd_start()`, each with its
    purpose and model, and never the other's."""
    seen, started = [], []
    monkeypatch.setattr(factory, "cmd_seed_start", lambda *a: seen.append(a) or 0)
    monkeypatch.setattr(factory, "cmd_start", lambda *a: started.append(a) or 0)
    args = factory.argparse.Namespace(id=IDEA, purpose="build", model=None)
    assert factory.cli_start(tmp_path, args) == 0 and seen == [(tmp_path, IDEA, "build", None)]
    args = factory.argparse.Namespace(id=IDEA, purpose="build", model="fable")
    assert factory.cli_start(tmp_path, args) == 0 and seen[-1] == (tmp_path, IDEA, "build", "fable")
    assert started == []
    args = factory.argparse.Namespace(id="008", purpose="build", model="fable")
    assert factory.cli_start(tmp_path, args) == 0
    assert started == [(tmp_path, "008", "build", "fable")] and len(seen) == 2


def test_start_by_number_has_no_seed_clause(tmp_path, capsys) -> None:
    """R13: a change by number starts exactly as before: no `seed` key, `build_question()`'s
    question."""
    from factory_helpers import _change

    root = _change(tmp_path, tier=2, stage="design")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and "seed" not in out, out
    assert out["details"] == factory.build_question(out, None, []).rpartition(" (")[0]
    assert out["details"].startswith("Run the factory on 008-reopen-drafts: the builder plans")


# ---------------------------------------------------------------- R7 to R11: open-seed


SCAFFOLD = (
    "---\nid: 012\nslug: keep-drafts\ntier: 1\nimpact:\nstage: plan\ncreated: 2026-12-04\n"
    "opened: 2026-12-04T09:38Z\nupdated: 2026-12-04\nidea:\ndepends_on:\n---\n\n"
    "# 012 — Keep reopened drafts\n\n## Problem\n\n<what is wrong>\n\n"
    "## Outcome\n\n<what is true>\n"
)


def _body(text: str) -> str:
    """Everything after a file's frontmatter, byte for byte."""
    lines = text.splitlines(keepends=True)
    end = next(i for i, ln in enumerate(lines) if i and ln.strip() == "---")
    return "".join(lines[end + 1 :])


@pytest.mark.portable
def test_seeded_intent_sets_lines_in_place_and_keeps_the_body() -> None:
    """R7: the scaffold's frontmatter line for line (`id: 012` as written), the approved lines
    set in place, no `opened_by:`, then the draft's body with its heading numbered."""
    values = {"idea": IDEA, "serves": "[O3]", "origin": "host", "depends_on": "[009]",
              "closes": "[12, 15]", "fixes": f"[{IDEA}]"}  # fmt: skip
    text = factory.seeded_intent(SCAFFOLD, _draft(1, serves="[O3]"), values, "012")
    head = text.split("\n---\n", 1)[0].splitlines()
    assert head[:9] == SCAFFOLD.splitlines()[:9], "the scaffold's lines kept, in order"
    assert head[1] == "id: 012"
    for key, value in values.items():
        assert f"{key}: {value}" in head, key
    assert not any(line.startswith("opened_by:") for line in head)
    assert _body(text) == _body(_draft(1)).replace("# NNN — ", "# 012 — ", 1)
    assert _body(text).count("# 012") == 1


def _opened(
    tmp_path: Path, capsys, monkeypatch, tier: int = 1, seed: str = IDEA, config: str = ""
) -> tuple:
    """A seed drafted, its spec drafted for a Tier 2 (a stand-in session), shown by `start`."""
    root, folder = _seeded(tmp_path, capsys, tier, seed, config)
    if tier == 2:
        monkeypatch.setattr(factory, "_claude", Session())
        code, out = _run(capsys, factory.cmd_seed_spec, root, seed, None, False)
        assert code == 0, out
    code, out = _run(capsys, factory.cmd_seed_start, root, seed, "build")
    assert code == 0, out
    return root, folder


def _change_of(root: Path, name: str) -> tuple[Path, Path]:
    tree = next(p for p, b in factory.worktrees(root) if b == name)
    return tree, tree / ".sdlc" / "work" / name


@needs_uv
@pytest.mark.real_processes
def test_open_seed_writes_the_approved_intent(tmp_path, capsys, monkeypatch) -> None:
    """R7: `open-seed` runs `new` and writes the draft as the change's `intent.md`: `new`'s
    frontmatter with the approved lines set, the body byte for byte, the heading numbered."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 1, FILED)
    draft = (folder / "intent.md").read_text(encoding="utf-8")
    launched: list[list[str]] = []
    real_run = subprocess.run

    def run(args, *a, **kw):
        names = [Path(str(x)).name for x in args] if isinstance(args, list) else []
        if "sdlc.py" in names and "new" in args:
            launched.append(args)
        return real_run(args, *a, **kw)

    monkeypatch.setattr(factory.subprocess, "run", run)
    code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
    monkeypatch.setattr(factory.subprocess, "run", real_run)
    assert code == 0 and out["refusals"] == [], out
    assert len(launched) == 1, "open-seed's `new` ran in this process, not as sdlc.py's child"
    name = out["change"]
    number = name.split("-")[0]
    assert name.endswith("-keep-drafts")
    tree, change = _change_of(root, name)
    assert Path(out["worktree"]).resolve() == tree.resolve()
    text = (change / "intent.md").read_text(encoding="utf-8")
    assert text.startswith(f"---\nid: {number}\nslug: keep-drafts\ntier: 1\n"), text
    meta = factory.run_records.frontmatter(text)
    assert (meta["idea"], meta["closes"], meta["serves"], meta["origin"]) == (
        FILED,
        "[12, 15]",
        "none",
        "self",
    )
    assert "fixes" not in meta and "opened_by" not in meta, "an idea fixes nothing"
    assert meta["stage"] == "plan" and meta["opened"], "new's own lines kept"
    assert _body(text) == _body(draft).replace("# NNN — ", f"# {number} — ", 1)


@needs_uv
def test_open_seed_refuses_a_draft_changed_since_shown(tmp_path, capsys, monkeypatch) -> None:
    """R7: a draft edited after `start` showed it, or never shown, makes no change."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 2)
    git = _git_state(root)
    spec = folder / "runs" / "spec-draft.md"
    spec.write_text(spec.read_text(encoding="utf-8") + "R9. Unseen.\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and "spec" in out["refusals"][0] and "changed" in out["refusals"][0], out
    intent = folder / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8") + "\nMore.\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and any("intent.md" in r for r in out["refusals"]), out
    (folder / "shown").unlink()
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and "start" in out["refusals"][0], out
    assert _git_state(root) == git and not (folder / "opened").exists()


@needs_uv
def test_open_seed_refuses_a_seed_taken_since_shown(tmp_path, capsys, monkeypatch) -> None:
    """Design, edge cases: another change takes the seed between `start` and the yes, so
    `open-seed` reads `next_up` again and refuses, running no `new` and keeping the folder."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 1)
    _refusal_case(root, "taken")
    ran = []
    real_sdlc = factory._sdlc

    def sdlc_spy(args, cwd):
        ran.append(args[0])
        return real_sdlc(args, cwd)

    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and "already taken by open change" in out["refusals"][0], out
    assert "new" not in ran and ran == ["status"], ran
    assert not (folder / "opened").exists() and (folder / "intent.md").is_file()


@needs_uv
def test_seeded_spec_differs_from_the_shown_draft_only_in_frontmatter_and_number(
    tmp_path, capsys, monkeypatch
) -> None:
    """R8: the moved spec draft is the shown one with the change's scaffold frontmatter and its
    number, and the unchanged `write-spec` copies it into `spec.md`."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 2)
    shown = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0, out
    name = out["change"]
    number = name.split("-")[0]
    tree, change = _change_of(root, name)
    scaffold = (change / "spec.md").read_text(encoding="utf-8")
    code, wrote = _run(capsys, factory.cmd_write_spec, tree, number)
    assert code == 0, wrote
    spec = (change / "spec.md").read_text(encoding="utf-8")
    assert factory._frontmatter_lines(spec) == factory._frontmatter_lines(scaffold)
    assert _body(spec) == _body(shown).replace("# NNN — ", f"# {number} — ", 1)
    assert not (change / "runs" / "spec-draft.md").read_text(encoding="utf-8").count("# NNN")


@needs_uv
def test_seed_spend_is_counted_in_the_change(tmp_path, capsys, monkeypatch) -> None:
    """R9: the spec-writer's session, figures, questions and the revisions' words move into the
    change, so its cost counts the run and a later `--revise` id follows on."""
    root, folder = _seeded(tmp_path, capsys)
    monkeypatch.setattr(factory, "_claude", Session())
    _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] R1 (person, revise): drop the table\n", encoding="utf-8"
    )
    _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
    moved = {rel: (folder / rel).read_bytes() for rel in
             ("runs/spec-writer.sessions", "runs/costs.jsonl", "runs/spec-questions.md",
              "decisions.md")}  # fmt: skip
    _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0, out
    tree, change = _change_of(root, out["change"])
    assert {rel: (change / rel).read_bytes() for rel in moved} == moved
    starts = change / factory.run_records.SESSION_STARTS
    assert factory.vouched(tree, change, starts), "656: carried as a record the script wrote"
    _run(capsys, factory.cmd_write_spec, tree, out["change"][:3])
    for stage in ("design", "build"):
        _run(capsys, factory.cmd_stage, tree, out["change"][:3], stage)
    code, staged = _run(capsys, factory.cmd_stage, tree, out["change"][:3], "test")
    assert code == 0 and staged["cost"]["runs"] == 2, staged
    assert staged["cost"]["by_role"] == {"spec-writer": 0.5}


@needs_uv
def test_open_seed_carries_no_session_rows_it_couldnt_vouch(tmp_path, capsys, monkeypatch) -> None:
    """656: the sessions' start rows are vouched under the change before they move; a vouch that
    fails leaves them behind, so the change starts with none, never with rows it refuses."""
    root, folder = _seeded(tmp_path, capsys)
    monkeypatch.setattr(factory, "_claude", Session())
    _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert (folder / factory.run_records.SESSION_STARTS).is_file()
    vouch = factory._vouch

    def refused(main, owner, path, text):
        if path.name == factory.run_records.SESSION_STARTS.name:
            raise OSError("ledger full")
        return vouch(main, owner, path, text)

    monkeypatch.setattr(factory, "_vouch", refused)
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0, out
    _, change = _change_of(root, out["change"])
    assert not (change / factory.run_records.SESSION_STARTS).exists()
    assert (change / "runs" / "spec-writer.sessions").is_file(), "the rest still moves"


@needs_uv
def test_open_seed_reports_head_and_removes_the_seed_folder_last(
    tmp_path, capsys, monkeypatch
) -> None:
    """R10: the closes are recorded in the ledger, `sync` runs and is reported, `head` is the new
    worktree's, and the seed folder is gone."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 1, FILED)
    order = []
    real_sdlc, real_rm = factory._sdlc, factory.shutil.rmtree

    def sdlc_spy(args, cwd):
        order.append(args[0])
        return real_sdlc(args, cwd)

    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    monkeypatch.setattr(
        factory.shutil, "rmtree", lambda p, *a, **k: order.append("rm") or real_rm(p)
    )
    code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
    assert code == 0, out
    tree, change = _change_of(root, out["change"])
    assert out["head"] == _git(tree, "rev-parse", "--short", "HEAD")
    assert out["issue"] is None and out["sync"] is not None
    assert factory.recorded_closes(change) == ["[12, 15]"]
    assert order[-3:] == ["new", "sync", "rm"], order
    assert not folder.exists()


def test_open_seed_reports_the_pull_new_made(tmp_path, capsys, monkeypatch) -> None:
    """681 R15: `open-seed` carries `new`'s pull line, read through `PULL_LINE_RE`, the change
    made on the remote's tip."""
    root, _ = _opened(tmp_path, capsys, monkeypatch, 1, FILED)
    bare, mate = tmp_path / "origin.git", tmp_path / "mate"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    _git(root, "remote", "add", "origin", str(bare))
    _git(root, "push", "-q", "origin", "main")
    _git(tmp_path, "clone", "-q", str(bare), str(mate))
    (mate / "theirs.txt").write_text("a teammate's\n", encoding="utf-8")
    _git(mate, "add", "theirs.txt")
    _git(mate, "commit", "-q", "-m", "a teammate's change")
    _git(mate, "push", "-q", "origin", "main")
    code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
    assert code == 0, out
    assert (out["pull"] or "").startswith("pulled   main to origin's: 1 commit(s), "), out
    tree, _ = _change_of(root, out["change"])
    assert _git(tree, "rev-parse", "HEAD") == _git(mate, "rev-parse", "HEAD")


def test_open_seed_reports_no_pull_without_a_remote(tmp_path, capsys, monkeypatch) -> None:
    """681 R15: with no remote, `new` prints no pull line, and `pull` is null."""
    root, _ = _opened(tmp_path, capsys, monkeypatch, 1, FILED)
    code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
    assert (code, out["pull"]) == (0, None), out


@needs_uv
def test_open_seed_rerun_never_runs_new_twice(tmp_path, capsys, monkeypatch) -> None:
    """R11: a stop after `new` leaves `opened`; a rerun skips `new` and finishes the opening."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 2)
    news = []
    real_sdlc, real_seeded = factory._sdlc, factory.seeded_intent

    def sdlc_spy(args, cwd):
        news.extend(args[:1] if args[0] == "new" else [])
        return real_sdlc(args, cwd)

    def stop(*a, **k):
        raise KeyboardInterrupt("stopped after new")

    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    monkeypatch.setattr(factory, "seeded_intent", stop)
    with pytest.raises(KeyboardInterrupt):
        factory.cmd_open_seed(root, IDEA)
    capsys.readouterr()
    name = (folder / "opened").read_text(encoding="utf-8").split()[0]
    assert news == ["new"] and (folder / "intent.md").is_file()
    code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
    assert code == 1, "an opened seed is never discarded"
    monkeypatch.setattr(factory, "seeded_intent", real_seeded)
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0 and out["change"] == name, out
    assert news == ["new"], "new ran once"
    _, change = _change_of(root, name)
    assert "# NNN" not in (change / "intent.md").read_text(encoding="utf-8")
    assert (change / "runs" / "spec-draft.md").is_file() and not folder.exists()


SPIKES = ".sdlc/reports/spikes"


@needs_uv
def test_seed_refuses_a_seed_with_a_spike(tmp_path, capsys) -> None:
    """584 R14: a seed with a spike open or ending is refused whole, writing nothing, naming
    `/sdlc-factory:spike <id>` to finish it first."""
    root = _host(tmp_path)
    spike = root / SPIKES / IDEA
    spike.mkdir(parents=True)
    (spike / "state.json").write_text(json.dumps({"seed": IDEA}), encoding="utf-8")
    git, files = _git_state(root), _tree(root)
    code, out = _run(capsys, factory.cmd_seed, root, [BUG, IDEA])
    assert code == 1 and any(f"/sdlc-factory:spike {IDEA}" in r for r in out["refusals"]), out
    assert _git_state(root) == git and _tree(root) == files
    (spike / "state.json").unlink()
    (spike / "records.jsonl").write_text("", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_seed, root, [BUG, IDEA])
    assert code == 0, "an ended spike's record alone is no refusal"


SPIKE_ROWS = [
    {"seed": IDEA, "started": "2026-12-04T01:00:00Z", "ended": "2026-12-04T02:00:00Z",
     "kept": True, "base": "1a2b3c4d", "figures": None, "why": "metrics.transcripts is off"},
    {"seed": IDEA, "started": "2026-12-04T03:00:00Z", "ended": "2026-12-04T04:00:00Z",
     "kept": False, "base": "1a2b3c4d", "figures": None, "why": "metrics.transcripts is off"},
]  # fmt: skip


@needs_uv
def test_open_seed_carries_a_seeds_spike_rows_once(tmp_path, capsys, monkeypatch) -> None:
    """584 R15: `open-seed` appends each of the seed's spike rows to the change's
    `runs/spike.jsonl`, then removes the spike's folder; stopped after the append, a rerun adds no
    row twice."""
    root, _ = _opened(tmp_path, capsys, monkeypatch, 1)
    spike = root / SPIKES / IDEA
    spike.mkdir(parents=True)
    rows = "".join(json.dumps(r) + "\n" for r in SPIKE_ROWS)
    (spike / "records.jsonl").write_text(rows, encoding="utf-8", newline="\n")
    real = factory.carry_spike_rows

    def stopped(*args, **kwargs):
        real(*args, **kwargs)
        raise KeyboardInterrupt("stopped after the append")

    monkeypatch.setattr(factory, "carry_spike_rows", stopped)
    with pytest.raises(KeyboardInterrupt):
        factory.cmd_open_seed(root, IDEA)
    capsys.readouterr()
    assert spike.is_dir(), "the folder goes once the rows are carried"
    monkeypatch.setattr(factory, "carry_spike_rows", real)
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0 and out["refusals"] == [], out
    _, change = _change_of(root, out["change"])
    assert (change / "runs" / "spike.jsonl").read_text(encoding="utf-8") == rows
    assert not spike.exists()


def _group_opened(tmp_path: Path, capsys, ids: list[str], config: str = "") -> tuple[Path, Path]:
    """A host with the group `ids` prepared, a Tier 1 draft taking in its nits, shown by `start`."""
    root = _host(tmp_path, config)
    code, out = _run(capsys, factory.cmd_seed, root, ids)
    assert code == 0, out
    folder = root / SEEDS / ids[0]
    nits = ", ".join(out["nits"])
    draft = _draft(1).replace("Keep them.", f"Keep them.\n\nNits taken in: {nits or 'none'}.")
    (folder / "intent.md").write_text(draft, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.cmd_seed_start, root, ids[0], "build")
    assert code == 0, out
    return root, folder


def _line(text: str, key: str) -> str | None:
    """Frontmatter line `key:`'s value as written, read as text, never through YAML."""
    head = text.split("\n---\n", 1)[0].splitlines()
    return next((ln.split(":", 1)[1].strip() for ln in head if ln.startswith(f"{key}:")), None)


class SdlcSpy:
    """A stand-in for `_sdlc()` that records each subcommand and runs the real one."""

    def __init__(self) -> None:
        self.ran, self.real = [], factory._sdlc

    def __call__(self, args, cwd, **kw):
        self.ran.append(args[0])
        return self.real(args, cwd, **kw)


@needs_uv
@pytest.mark.parametrize(
    "ids, idea, fixes, closes, origin",
    [
        ([IDEA, FILED], f"[{IDEA}, {FILED}]", None, "[12, 15]", "self"),
        ([BUG, IDEA], f"[{BUG}, {IDEA}]", f"[{BUG}]", None, "host"),
        ([NIT, NIT_2], "", None, None, "self"),
    ],
)
def test_open_seed_writes_a_group_on_idea_fixes_and_closes(
    tmp_path, capsys, ids, idea, fixes, closes, origin
) -> None:
    """285 R8: a group's ideas and bugs go on `idea:` (a list for several, as `new` left it for
    none), its bugs on `fixes:`, its issues on `closes:`, `origin: host` from any host entry; a
    nit goes on neither line, the Approach carrying it."""
    root, folder = _group_opened(tmp_path, capsys, ids)
    code, out = _run(capsys, factory.cmd_open_seed, root, ids[0])
    assert code == 0 and out["refusals"] == [] and out["setup"] is None, out
    _, change = _change_of(root, out["change"])
    text = (change / "intent.md").read_text(encoding="utf-8")
    assert (_line(text, "idea"), _line(text, "fixes")) == (idea, fixes), text
    assert (_line(text, "closes"), _line(text, "origin")) == (closes, origin), text
    if ids[0] == NIT:
        assert f"Nits taken in: {NIT}, {NIT_2}." in text
    assert not folder.exists()


@needs_uv
@pytest.mark.parametrize("issues, closes", [("#1, #15", "[15]"), ("#1", "")])
def test_open_seed_leaves_the_taken_issue_off_closes(
    tmp_path, capsys, monkeypatch, issues, closes
) -> None:
    """585 R10: the group's `Issue:` numbers go on `closes:` less the change's own number, and with
    none left the line is written blank, never naming the issue the change took as its own."""
    monkeypatch.setattr(
        sys.modules[__name__], "REGISTER", REGISTER.replace("Issue: #12, #15", f"Issue: {issues}")
    )
    root, _ = _group_opened(tmp_path, capsys, [FILED])
    code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
    assert code == 0 and out["refusals"] == [], out
    assert out["change"].startswith("001-"), out["change"]
    tree, change = _change_of(root, out["change"])
    text = (change / "intent.md").read_text(encoding="utf-8")
    assert _line(text, "closes") == closes, text
    # Round 1: the ledger records the issue it took as its own, which a branch can't edit, so the
    # landing's `issue` signal holds whatever the issue's body or the intent says.
    assert "1" in factory.landing._closes_items(factory.landing.intent_closes(change)), (
        factory.landing.intent_closes(change)
    )
    kinds: list[str] = []
    cfg = factory.load_config(tree)[0]
    factory.landing.land_signals(change, tree, "READY", cfg, pre={"closes": {}}, kinds=kinds)
    assert "issue" in kinds, kinds


@needs_uv
def test_open_seed_refuses_a_setup_or_group_changed_since_shown(
    tmp_path, capsys, monkeypatch
) -> None:
    """285 R6: a group or a setup command that differs from what `start` showed makes no change."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 1)
    spy = SdlcSpy()
    monkeypatch.setattr(factory, "_sdlc", spy)
    entry = folder / "entry.md"
    shown_entry = entry.read_text(encoding="utf-8")
    entry.write_text(shown_entry + "\n" + factory.entry_text(root, FILED), encoding="utf-8")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and any("group" in r for r in out["refusals"]), out
    entry.write_text(shown_entry, encoding="utf-8")
    (root / ".sdlc" / "config.toml").write_text(
        '[commands]\nworktree_setup = "make deps"\n', encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "a setup command")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and any("worktree_setup" in r for r in out["refusals"]), out
    assert "new" not in spy.ran and not (folder / "opened").exists()


@needs_uv
def test_open_seed_refuses_a_group_member_taken_since_shown(tmp_path, capsys, monkeypatch) -> None:
    """285 R9: a nit of the group taken by another change after `start` refuses the whole group,
    running no `new`, reading `nits` because the group has one, and keeping the folder."""
    root, folder = _group_opened(tmp_path, capsys, [IDEA, NIT])
    _taken(root, NIT)
    spy = SdlcSpy()
    monkeypatch.setattr(factory, "_sdlc", spy)
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and any(NIT in r for r in out["refusals"]), out
    assert spy.ran == ["status", "nits"], spy.ran
    assert not (folder / "opened").exists() and (folder / "intent.md").is_file()


def _setup(marker: Path, tail: str = "") -> str:
    """A host config whose setup appends the worktree, the main checkout and its cwd to `marker`."""
    command = f"echo {{worktree}} {{main}} $(pwd) >> {marker.as_posix()}{tail}"
    return f'[commands]\nworktree_setup = "{command}"\n'


@needs_uv
def test_worktree_setup_runs_once_after_new_and_never_before_the_yes(
    tmp_path, capsys, monkeypatch
) -> None:
    """285 R10: no step before the yes runs the setup; `open-seed` runs it once from the main
    checkout, its placeholders filled, and a rerun after a stop past `new` never runs it again,
    whether the stop came before the setup or after it."""
    marker = tmp_path / "marker"
    root, folder = _opened(tmp_path / "a", capsys, monkeypatch, 2, config=_setup(marker))
    _run(capsys, factory.cmd_seed, root, BUG)
    _run(capsys, factory.cmd_seed, root, BUG, True)
    assert not marker.exists(), "seed, the spec, start and --discard run nothing"
    real_seeded = factory.seeded_intent

    def stop(*a, **k):
        raise KeyboardInterrupt("stopped after the setup")

    monkeypatch.setattr(factory, "seeded_intent", stop)
    with pytest.raises(KeyboardInterrupt):
        factory.cmd_open_seed(root, IDEA)
    capsys.readouterr()
    [line] = marker.read_text(encoding="utf-8").splitlines()
    name = (folder / "opened").read_text(encoding="utf-8").split()[0]
    tree, _ = _change_of(root, name)
    worktree, main, cwd = line.split()
    assert (worktree, main) == (tree.as_posix(), root.as_posix()), line
    assert Path(cwd).resolve() == root.resolve()
    monkeypatch.setattr(factory, "seeded_intent", real_seeded)
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0 and out["setup"]["skipped"] and out["setup_ok"] is None, out
    assert len(marker.read_text(encoding="utf-8").splitlines()) == 1

    marker.unlink()
    root, folder = _opened(tmp_path / "b", capsys, monkeypatch, 1, config=_setup(marker))
    real_trees = factory.worktrees

    def stop_trees(*a, **k):
        raise KeyboardInterrupt("stopped before the setup")

    monkeypatch.setattr(factory, "worktrees", stop_trees)
    with pytest.raises(KeyboardInterrupt):
        factory.cmd_open_seed(root, IDEA)
    capsys.readouterr()
    assert (folder / "opened").is_file() and not marker.exists()
    monkeypatch.setattr(factory, "worktrees", real_trees)
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0 and out["setup"]["exit"] == 0 and out["setup_ok"] is True, out
    assert len(marker.read_text(encoding="utf-8").splitlines()) == 1


@needs_uv
def test_a_failed_worktree_setup_is_reported_not_a_stop(tmp_path, capsys, monkeypatch) -> None:
    """285 R10: a setup exiting non-zero is reported with its exit and output's tail, and the
    change is still opened, its intent written and the seed folder removed."""
    marker = tmp_path / "marker"
    config = _setup(marker, "; echo boom; exit 3")
    root, folder = _opened(tmp_path, capsys, monkeypatch, 1, config=config)
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0 and out["refusals"] == [], out
    setup = out["setup"]
    assert (setup["exit"], out["setup_ok"]) == (3, False) and "boom" in setup["output"], out
    assert setup["command"] in config
    _, change = _change_of(root, out["change"])
    assert "# NNN" not in (change / "intent.md").read_text(encoding="utf-8")
    assert not folder.exists()


def test_setup_sees_no_marker_and_no_share(tmp_path, monkeypatch) -> None:
    """293 R10: the worktree setup runs with no loop's marker, even one set in this process's
    environment, and with no `SDLC_CPUS` of the script's."""
    monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "held")
    monkeypatch.delenv("SDLC_CPUS", raising=False)
    name = factory.AUTOPILOT_RUN_ENV
    command = f'printf "%s %s" "${{{name}-unset}}" "${{SDLC_CPUS-unset}}"'
    out = factory._run_setup(tmp_path, command, tmp_path)
    assert (out["exit"], out["output"]) == (0, "unset unset"), out


def test_a_timed_out_setup_ends_its_whole_tree(tmp_path, monkeypatch) -> None:
    """458: past `SETUP_TIMEOUT` the worktree setup's whole process group is ended, the
    grandchild its `sh` started included, and the timeout is reported as before. Not portable:
    Git for Windows' `sh` gives no `$!` to signal."""
    command, pid = orphans.grandchild(tmp_path)
    # Long enough for the shell to write its grandchild's pid first (670 R16).
    limit = 2
    monkeypatch.setattr(factory, "SETUP_TIMEOUT", limit)
    out = factory._run_setup(tmp_path, command, tmp_path)
    assert out["exit"] is None and out["output"] == f"timed out after {limit}s", out
    orphans.assert_gone(pid)


@needs_uv
def test_open_seed_refuses_under_autopilot(tmp_path, capsys, monkeypatch) -> None:
    """285 R11: under a live autopilot run `open-seed` refuses and runs nothing."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 1)
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    monkeypatch.setenv(
        factory.AUTOPILOT_RUN_ENV, str(common / factory.run_records.AUTOPILOT_RUN_LOCK)
    )
    spy = SdlcSpy()
    monkeypatch.setattr(factory, "_sdlc", spy)
    with factory.autopilot.autopilot_lock(root):
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and "autopilot" in out["refusals"][0], out
    assert spy.ran == [] and not (folder / "opened").exists()


# ---------------------------------------------------------------- 291 R8: a held seed


@needs_uv
def test_a_held_seed_opens_with_depends_on_and_no_builder_run(
    tmp_path, capsys, monkeypatch
) -> None:
    """291 R8: a seed whose draft waits on an open change is asked with the hold first; the
    hold's steps (`open-seed`, `write-spec`, `stage design`, `hold`) open the change at
    `stage: design` with `depends_on:` naming the hold, `runs/held.md` written and no builder."""
    root, folder = _seeded(tmp_path, capsys)
    other = root / ".claude" / "worktrees" / "007-other-drafts"
    _git(root, "worktree", "add", "-q", "-b", "007-other-drafts", str(other), "main")
    (other / ".sdlc" / "work" / "007-other-drafts").mkdir(parents=True)
    (other / ".sdlc" / "work" / "007-other-drafts" / "intent.md").write_text(
        "---\nid: 007\nslug: other-drafts\ntier: 1\nstage: build\n---\n\n# 007 — Other\n",
        encoding="utf-8", newline="\n",
    )  # fmt: skip
    draft = (folder / "intent.md").read_text(encoding="utf-8")
    (folder / "intent.md").write_text(draft.replace("depends_on:\n", "depends_on: [007]\n"),
                                      encoding="utf-8", newline="\n")  # fmt: skip
    session = Session()
    monkeypatch.setattr(factory, "_claude", session)
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    assert code == 0, out
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0 and out["hold"]["on"] == ["007"], out
    assert [(w["change"], w["why"]) for w in out["waits_on"]] == [
        ("007-other-drafts", "depends_on")
    ], out["waits_on"]
    assert out["details"].startswith("NNN-keep-drafts waits on 007-other-drafts (depends_on)")
    assert "\n⚠ Waits on 007-other-drafts (depends_on), not yet closed.\n" in out["question"]
    assert out["preview"].startswith("Waits on: 007-other-drafts (depends_on)\n")

    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0, out
    name = out["change"]
    number = name.split("-")[0]
    tree, change = _change_of(root, name)
    opened = factory.run_records.frontmatter((change / "intent.md").read_text(encoding="utf-8"))
    assert opened["depends_on"] == "[007]", "open-seed writes the hold's line itself (502 R18)"
    for step in (
        (factory.cmd_write_spec, tree, number),
        (factory.cmd_stage, tree, number, "design"),
        (factory.holding.cmd_hold, tree, number, "007"),
    ):
        code, out = _run(capsys, *step)
        assert code == 0, out
    meta = factory.run_records.frontmatter((change / "intent.md").read_text(encoding="utf-8"))
    assert (meta["stage"], meta["depends_on"]) == ("design", "[007]"), meta
    assert factory.run_records.held(change) == ["007"]
    assert len(session.calls) == 1, "the spec-writer's session alone: no builder (605)"


def test_a_held_seeds_run_carries_the_round_check(tmp_path, capsys) -> None:
    """408 (321): a held seed on a base branch that sets `[commands] round_check` is asked with
    the run's digest taken with it, the digest `hold --run` and the release compare it to."""
    config = '[commands]\ncheck = "make check"\nround_check = "make quick"\n'
    root, folder = _seeded(tmp_path, capsys, tier=1, config=config)
    other = root / ".claude" / "worktrees" / "007-other-drafts"
    _git(root, "worktree", "add", "-q", "-b", "007-other-drafts", str(other), "main")
    (other / ".sdlc" / "work" / "007-other-drafts").mkdir(parents=True)
    (other / ".sdlc" / "work" / "007-other-drafts" / "intent.md").write_text(
        "---\nid: 007\nslug: other-drafts\ntier: 1\nstage: build\n---\n\n# 007 — Other\n",
        encoding="utf-8", newline="\n",
    )  # fmt: skip
    draft = (folder / "intent.md").read_text(encoding="utf-8")
    (folder / "intent.md").write_text(draft.replace("depends_on:\n", "depends_on: [007]\n"),
                                      encoding="utf-8", newline="\n")  # fmt: skip
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0 and out["hold"]["on"] == ["007"], out
    fields = factory._run_fields(root, 1)
    assert out["hold"]["run"] == factory.run_digest(fields, "make check", [], "make quick")
    assert out["hold"]["run"] != factory.run_digest(fields, "make check", [])


# ---------------------------------------------------------------- R6: nothing public before the yes


GITHUB = '[archive]\ntarget = "github"\n\n[git]\npush = []\n'


@needs_uv
def test_nothing_public_before_the_yes(tmp_path, capsys, monkeypatch, gh) -> None:
    """R6: in a host numbered by GitHub issues, `seed`, the spec-writer and `start` call no `gh`,
    make no branch, worktree or commit, write no `.sdlc/last-id` and leave the register as it
    was; the question says the yes opens the issue, and only `open-seed` opens it."""
    root = _host(tmp_path, GITHUB)
    _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    register = (root / ".sdlc" / "work" / "inbox.md").read_bytes()
    git = _git_state(root)
    code, out = _run(capsys, factory.cmd_seed, root, IDEA)
    assert code == 0 and out["ids_from"] == "github", out
    folder = root / SEEDS / IDEA
    (folder / "intent.md").write_text(_draft(2), encoding="utf-8", newline="\n")
    monkeypatch.setattr(factory, "_claude", Session())
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    assert code == 0, out
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0 and "opening its GitHub issue with this title and intent" in out["details"]
    assert "NNN-keep-drafts and its GitHub issue" in out["question"], "499 R4"
    assert gh()["calls"] == [], "no gh before the yes"
    assert _git_state(root) == git
    assert not (root / ".sdlc" / "last-id").exists()
    assert (root / ".sdlc" / "work" / "inbox.md").read_bytes() == register

    monkeypatch.setenv("FAKE_GH_START", "41")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0 and out["change"].endswith("-keep-drafts"), out
    [issue] = gh()["issues"]
    assert out["issue"] and int(out["change"].split("-")[0]) == issue["number"] > 41, out
    assert (root / ".sdlc" / "work" / "inbox.md").read_bytes() == register


@pytest.mark.portable
def test_seed_copies_are_autopilots(tmp_path) -> None:
    """The seed path's copies of autopilot's readings: the `# NNN` heading, `new`'s closing line
    and a register entry's text."""
    ap = factory._load_autopilot()
    assert factory.NNN_HEADING_RE.pattern == ap.NNN_HEADING_RE.pattern
    assert factory.CREATED_RE.pattern == ap.CREATED_RE.pattern
    assert factory.ORIGIN_LINE_RE.pattern == ap.ORIGIN_LINE_RE.pattern
    (tmp_path / ".sdlc" / "work").mkdir(parents=True)
    (tmp_path / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    for seed in (IDEA, BUG, FILED, "2026-01-01-1"):
        assert factory.entry_text(tmp_path, seed) == ap.seed_text(tmp_path, seed), seed


def _status_commands(root: Path, monkeypatch) -> dict[str, str]:
    """Status's command for each seed row, by its id, with the factory enabled."""
    with monkeypatch.context() as scoped:
        scoped.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
        found = sdlc.next_up(root, sdlc.load_config(root)[0], [], date.today())["items"]
    return {i["id"]: i["command"] for i in found if i["kind"] != "nit"}


@needs_uv
def test_status_names_build_only_where_seed_takes_it(tmp_path, capsys, monkeypatch) -> None:
    """284: status's copy of build's refusals (`sdlc.seed_command()`) is pinned to `cmd_seed()`'s
    own: a seed or a group status names build for is one `seed` takes, and one it names a fix for
    is one `seed` refuses, so status never recommends a refusal."""
    root = _host(tmp_path)
    commands = _status_commands(root, monkeypatch)
    assert set(commands) == {IDEA, BUG, FILED, BAD_ISSUE}, commands
    rows = {i: {"id": i, "title": i, "issues": [] if i != BAD_ISSUE else None} for i in commands}
    for ids in ([IDEA, FILED], [BUG, IDEA], [IDEA, BAD_ISSUE]):
        commands[" ".join(ids)] = sdlc.seed_command([rows[i] for i in ids], True, False)
    for ids, command in commands.items():
        code, out = _run(capsys, factory.cmd_seed, root, ids.split())
        if command == f"/sdlc-factory:build {ids}":
            assert code == 0 and out["refusals"] == [], (ids, out)
            _run(capsys, factory.cmd_seed, root, ids.split()[0], True)
        else:
            assert command.startswith("fix ") and BAD_ISSUE in command, (ids, command)
            assert code == 1 and any("Issue:" in r for r in out["refusals"]), (ids, out)

    # A host that ignores the folder never tracked it: `check-ignore` reads the index.
    (root / ".gitignore").write_text(".claude/worktrees/\n.sdlc/work/\n", encoding="utf-8")
    _git(root, "rm", "-q", "--cached", ".sdlc/work/inbox.md")
    _git(root, "commit", "-qam", "ignore the work folder")
    assert set(_status_commands(root, monkeypatch).values()) == {"/sdlc:setup"}
    code, out = _run(capsys, factory.cmd_seed, root, IDEA)
    assert code == 1 and any("ignored" in r for r in out["refusals"]), out


@needs_uv
def test_status_names_a_seeds_draft_where_seed_refuses_it(tmp_path, capsys, monkeypatch) -> None:
    """306: status's copy of `_other_folders()` is pinned to it. A seed another lead's draft holds
    is never named for build, which refuses it, and its line names the draft; the lead of a draft
    holding a group names the whole group, the one `seed` call that takes it again."""
    root = _host(tmp_path)
    code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED])
    assert code == 0, out
    commands = _status_commands(root, monkeypatch)
    assert commands[FILED] == f"held by seed {IDEA}'s draft", commands
    assert commands[IDEA] == f"/sdlc-factory:build {IDEA} {FILED}", commands
    assert commands[BUG] == f"/sdlc-factory:build {BUG}", "a seed no draft holds is as before"
    code, out = _run(capsys, factory.cmd_seed, root, [FILED])
    assert code == 1 and any(f"seed {IDEA}'s folder" in r for r in out["refusals"]), out
    code, out = _run(capsys, factory.cmd_seed, root, [IDEA])
    assert code == 1 and any("another group" in r for r in out["refusals"]), out
    code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED])
    assert code == 0 and out["refusals"] == [], out


# ---------------------------------------------------------------- R14, R16: the skill and docs


SKILL = ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md"
RUN = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'


def _as_run() -> str:
    """The build skill as a seed's run reads it (508): `seed.md` holds the seed path and `hold.md`
    the hold, each one's part before `## Step 3` read before the WAIT (in place of Steps 0 and 1,
    or within Step 0), and its Step 3 read at the head of `SKILL.md`'s Step 3, after it; spliced
    back where the text stood, the hold's Step 3 before the seed's."""
    text = SKILL.read_text(encoding="utf-8")
    wait, run = "## Step 2 — WAIT", "## Step 3 — Run it\n"
    assert text.count(wait) == 1 and text.count(run) == 1
    for name in ("seed.md", "hold.md"):
        before, after = (SKILL.parent / name).read_text(encoding="utf-8").split("\n## Step 3", 1)
        text = text.replace(wait, before + "\n" + wait)
        text = text.replace(run, run + "\n## Step 3" + after + "\n")
    return text


def _bash_commands(text: str) -> list[tuple[int, str]]:
    """Each line of each ```bash block, with its offset in `text`."""
    found, at, inside = [], 0, False
    for line in text.splitlines(keepends=True):
        if line.strip().startswith("```"):
            inside = line.strip() == "```bash" if not inside else False
        elif inside:
            found.append((at, line.strip()))
        at += len(line)
    return found


@pytest.mark.portable
def test_build_skill_opens_a_seed_behind_its_one_wait() -> None:
    """R14: the build skill takes a register id, runs `seed` (and its `--discard`) only before its
    one WAIT heading and `open-seed` only after it, with a rule for each."""
    text = _as_run()
    waits = [m for m in factory.re.finditer(r"^#+ .*WAIT.*$", text, factory.re.M)]
    assert len(waits) == 1
    wait = waits[0].start()
    runs = _bash_commands(text)
    seeds = [at for at, cmd in runs if cmd.startswith(f"{RUN} seed ")]
    opens = [at for at, cmd in runs if cmd.startswith(f"{RUN} open-seed ")]
    assert seeds and all(at < wait for at in seeds), "seed runs before the WAIT alone"
    assert any(f"{RUN} seed <id> --discard" in cmd for _, cmd in runs)
    assert opens and all(at > wait for at in opens), "open-seed runs after the WAIT alone"
    head = text.split("\n---\n", 1)[0]
    assert "register id" in head.split("argument-hint:", 1)[1].splitlines()[0]
    for name in ("seed", "open-seed"):
        assert f"'Bash({RUN} {name} *)'" in head, name
    assert "seed" in factory.re.search(r"^description: (.*)$", head, factory.re.M).group(1)


@pytest.mark.portable
def test_build_skill_opens_a_group_and_reports_its_setup() -> None:
    """285 R13: the build skill takes one or more register ids as one change, has the drafted
    intent carry the group's nits on its `Nits taken in:` line, and names the repo's
    `worktree_setup` only after its WAIT, where `open-seed` reports it."""
    text = _as_run()
    head = text.split("\n---\n", 1)[0]
    hint = head.split("argument-hint:", 1)[1].splitlines()[0]
    assert "one or more register ids" in hint, hint
    description = factory.re.search(r"^description: (.*)$", head, factory.re.M).group(1)
    assert "one change" in description and "seeds" in description
    body = text.split("\n---\n", 1)[1]
    seed = body.split("## A seed", 1)[1].split("\n## Step 2", 1)[0]
    assert "Nits taken in:" in seed and "fixes:" in seed and f"{RUN} seed <id> [<id> …]" in seed
    wait = factory.re.search(r"^#+ .*WAIT.*$", text, factory.re.M).start()
    assert "worktree_setup" in text[wait:]
    assert "worktree_setup" not in text[:wait], "named only where open-seed reports it"


@pytest.mark.portable
def test_seed_commands_are_documented() -> None:
    """R16: the seed draft folder says it is a write before its WAIT (695: in `cmd_seed()`'s
    docstring, where AGENTS.md's list pointed), and the factory README names both commands, the
    folder and the seed path."""
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    seed = " ".join(factory.cmd_seed.__doc__.split())
    assert ".sdlc/reports/seeds/" in seed and "a write before its WAIT" in seed, seed
    for word in ("`seed`", "`open-seed`", ".sdlc/reports/seeds/"):
        assert word in readme, word
    factory_paragraph = agents.split("**The factory: `plugins/factory/`.**", 1)[1].split("\n\n")[0]
    for word in ("worktree_setup", "open-seed"):
        assert word in factory_paragraph, f"285 R14: {word}"
    assert "/sdlc-factory:build <register id> …" in readme
    assert not factory.re.search(r"worktree_setup`, goes through", readme), "285 R14"
    reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    setup = next(ln for ln in reference.splitlines() if ln.startswith("worktree_setup ="))
    assert "/sdlc-factory:build" in setup, setup


# ---------------------------------------------------------------- 294: a seed that waits

WAITS = "2026-12-04-40"
BOTH = "2026-12-04-41"
OLD = "2026-12-04-42"
AFTER_OLD = "2026-12-04-43"
AFTER_REGISTER = f"""
## [{WAITS}] [idea] Sync kept drafts

After: {IDEA}

Sync them.

## [{BOTH}] [idea] Merge kept drafts

After: {IDEA}, {BUG}

Merge them.

## [{OLD}] [building] Older drafts work

Tagged by hand.

## [{AFTER_OLD}] [idea] Tidy older drafts

After: {OLD}

Tidy them.
"""


def _after_host(tmp_path: Path, config: str = "") -> Path:
    """`_host()` with seeds whose `After:` lines name its idea, its bug and a legacy tagged one."""
    root = _host(tmp_path, config)
    register = root / ".sdlc" / "work" / "inbox.md"
    register.write_text(REGISTER + AFTER_REGISTER, encoding="utf-8", newline="\n")
    _git(root, "commit", "-qam", "seeds that wait")
    return root


OLD_WORDS = "unknown, or an open change takes it"


@needs_uv
def test_seed_gives_the_after_seeds_changes_as_depends_on(tmp_path, capsys) -> None:
    """294 R5: a seed whose `After:` seeds are each taken is accepted, and `seed` gives their
    changes' numbers as `depends_on`, the group's union; a taken `After:` seed with no change to
    name (a legacy tag) is a warning, not a number."""
    root = _after_host(tmp_path)
    _taken(root, IDEA)
    code, out = _run(capsys, factory.cmd_seed, root, WAITS)
    assert code == 0 and out["depends_on"] == ["009"] and out["warnings"] == [], out
    _run(capsys, factory.cmd_seed, root, WAITS, True)
    code, out = _run(capsys, factory.cmd_seed, root, [FILED, WAITS])
    assert code == 0 and out["depends_on"] == ["009"], out
    _run(capsys, factory.cmd_seed, root, FILED, True)
    code, out = _run(capsys, factory.cmd_seed, root, AFTER_OLD)
    assert code == 0 and out["depends_on"] == [], out
    [warning] = out["warnings"]
    assert OLD in warning and "[building]" in warning, warning
    # The group's union: each number once, ascending by value.
    seeds = {"a": {"depends_on": ["1000", "009"]}, "b": {"depends_on": ["999", "009"]}}
    assert factory.group_depends(["a", "b"], seeds) == ["009", "999", "1000"]


@needs_uv
def test_seed_refusals_say_why_a_seed_is_not_open(tmp_path, capsys) -> None:
    """294 R6: each id that isn't ready is refused with its reason: it waits on its `After:`
    seeds (each named, with whether a change took it), an open change takes it (named) or a tag
    does, or no entry has the id; never the old words."""
    root = _after_host(tmp_path)
    code, out = _run(capsys, factory.cmd_seed, root, WAITS)
    [why] = out["refusals"]
    assert code == 1 and why.startswith(f"{WAITS} waits on its After: seeds"), why
    assert f"{IDEA} (no change has taken it)" in why, why
    _taken(root, IDEA)
    cases = {
        BOTH: [f"{BOTH} waits on its After: seeds", f"{IDEA} (taken by 009-keep-drafts)",
               f"{BUG} (no change has taken it)"],
        IDEA: [f"{IDEA} is already taken by open change 009-keep-drafts"],
        OLD: [f"{OLD} is tagged [building]"],
        "2026-01-01-1": ["2026-01-01-1: no entry in the register has that id"],
    }  # fmt: skip
    for seed, words in cases.items():
        code, out = _run(capsys, factory.cmd_seed, root, seed)
        [why] = out["refusals"]
        assert code == 1 and all(w in why for w in words), (seed, why)
        assert OLD_WORDS not in why and "isn't among" not in why, why


@needs_uv
def test_open_seed_says_why_a_seed_is_no_longer_open(tmp_path, capsys) -> None:
    """294 R7: `open-seed` refuses a group member no longer ready with the same three reasons."""
    root = _after_host(tmp_path)
    _taken(root, IDEA)
    code, out = _run(capsys, factory.cmd_seed, root, WAITS)
    assert code == 0, out
    folder = root / SEEDS / WAITS
    draft = _draft(1).replace("depends_on:\n", "depends_on: [009]\n")
    (folder / "intent.md").write_text(draft, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
    assert code == 0, out
    intent = root.parent / "wt" / ".sdlc" / "work" / "009-keep-drafts" / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("stage: plan", "stage: dropped"),
                      encoding="utf-8", newline="\n")  # fmt: skip
    code, out = _run(capsys, factory.cmd_open_seed, root, WAITS)
    [why] = out["refusals"]
    assert code == 1 and f"{WAITS} waits on its After: seeds" in why, why
    assert f"{IDEA} (no change has taken it)" in why, why
    register = root / ".sdlc" / "work" / "inbox.md"
    register.write_text(REGISTER, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.cmd_open_seed, root, WAITS)
    assert code == 1 and out["refusals"] == [f"{WAITS}: no entry in the register has that id"]
    assert not (folder / "opened").exists()


def _waiting_seed(tmp_path: Path, capsys, ids: list[str], tier: int, depends: str) -> tuple:
    """`_after_host()` with 009 taking IDEA, the group `ids` prepared and a draft of `tier` whose
    `depends_on:` is `depends`; the host and the seed folder."""
    root = _after_host(tmp_path)
    _taken(root, IDEA)
    code, out = _run(capsys, factory.cmd_seed, root, ids)
    assert code == 0, out
    folder = root / SEEDS / ids[0]
    draft = _draft(tier, "sync-drafts")
    draft = draft.replace("depends_on:\n", f"depends_on: {depends}\n".replace(": \n", ":\n"))
    (folder / "intent.md").write_text(draft, encoding="utf-8", newline="\n")
    return root, folder


@needs_uv
def test_seed_start_refuses_a_draft_that_drops_an_after_wait(tmp_path, capsys) -> None:
    """294 R8: a draft whose `depends_on:` leaves out a number the group's `After:` seeds give is
    refused, naming it, and writes no `shown`; with it, `start` asks."""
    root, folder = _waiting_seed(tmp_path, capsys, [WAITS], 1, "")
    code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
    [why] = out["refusals"]
    assert code == 1 and "009" in why and "depends_on" in why and f"start {WAITS}" in why, why
    assert not (folder / "shown").exists()
    draft = (folder / "intent.md").read_text(encoding="utf-8")
    (folder / "intent.md").write_text(draft.replace("depends_on:\n", "depends_on: [009]\n"),
                                      encoding="utf-8", newline="\n")  # fmt: skip
    code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
    assert code == 0 and out["hold"]["on"] == ["009"], out


@needs_uv
def test_seed_start_offers_the_hold_alone_to_a_tier_2_with_no_spec(tmp_path, capsys) -> None:
    """294 R9: a Tier 2 with no spec draft, a `depends_on` wait and no nit is asked the hold alone:
    no plain yes, no `revise a requirement`, no Requirements in the preview, `shown` with no spec;
    with a nit in the group, only `edits` waits, or no wait, it is refused as before."""
    root, folder = _waiting_seed(tmp_path / "a", capsys, [WAITS], 2, "[009]")
    code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
    assert code == 0 and out["refusals"] == [] and out["hold_only"] is True, out
    assert out["hold"]["on"] == ["009"] and out["hold"]["approves"] == "spec", out["hold"]
    assert out["hold"]["typed"] == ["hold until 009 land, then ask me"], out["hold"]
    q = out["details"]
    assert q.startswith("NNN-sync-drafts waits on 009-keep-drafts (depends_on)"), q
    assert "with no spec, held at stage: plan, its spec drafted when the hold is released" in q, q
    assert "write this spec" not in q and "revise a requirement" not in q
    # 499 R5: the hold's one yes first, then the details; `change the tier` typed, with the plain
    # hold as `hold.typed` keeps it.
    assert out["question"].endswith(
        "(yes, draft the spec once 009 land / show the details / draft the spec now / edit the "
        "intent)"
    ), out["question"]
    assert out["typed"] == ["change the tier", "hold until 009 land, then ask me"]
    assert "with no spec yet" in out["question"] and "revise" not in out["question"]
    assert out["preview"].startswith("Waits on: 009-keep-drafts (depends_on)\n")
    assert "## Requirements" not in out["preview"]
    shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
    assert (shown["spec"], shown["hold_only"]) == (None, True), shown

    # A nit in the group: the spec carries it, so the spec is drafted first.
    root, folder = _waiting_seed(tmp_path / "b", capsys, [WAITS, NIT], 2, "[009]")
    code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
    assert code == 1 and "--task spec" in out["refusals"][0], out

    # Only an `edits` wait: no hold-only form.
    root = _after_host(tmp_path / "c")
    (root / "src").mkdir()
    (root / "src" / "drafts.py").write_text("x = 1\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "drafts")
    _taken(root, IDEA)
    tree = root.parent / "wt"
    (tree / "src" / "drafts.py").write_text("x = 2\n", encoding="utf-8")
    _git(tree, "commit", "-qam", "edit drafts")
    code, out = _run(capsys, factory.cmd_seed, root, FILED)
    assert code == 0, out
    folder = root / SEEDS / FILED
    (folder / "intent.md").write_text(_draft(2) + "\nIt edits `src/drafts.py`.\n",
                                      encoding="utf-8", newline="\n")  # fmt: skip
    text = (folder / "intent.md").read_text(encoding="utf-8")
    waits, _ = factory.holding.waits_on(root, "main", factory.depends_ids(text), None, [text])
    assert [(w["change"], w["why"]) for w in waits] == [
        ("009-keep-drafts", "edits src/drafts.py")
    ], waits
    code, out = _run(capsys, factory.cmd_seed_start, root, FILED, "build")
    assert code == 1 and "--task spec" in out["refusals"][0], out

    # No wait at all.
    code, out = _run(capsys, factory.cmd_seed, root, BUG)
    (root / SEEDS / BUG / "intent.md").write_text(_draft(2), encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.cmd_seed_start, root, BUG, "build")
    assert code == 1 and "--task spec" in out["refusals"][0], out
    assert not (root / SEEDS / BUG / "shown").exists()


@needs_uv
def test_a_held_seed_opens_at_plan_with_no_spec_and_holds(tmp_path, capsys) -> None:
    """294 R10: on a hold-only `shown`, `open-seed` opens a Tier 2 at `stage: plan` with `new`'s
    scaffold `spec.md`, the draft's `depends_on:` and no spec draft moved; `hold` then holds it, and
    `start` on it gives the hold while 009 is open. A spec draft that appeared after `start` showed
    none is refused."""
    root, folder = _waiting_seed(tmp_path, capsys, [WAITS], 2, "[009]")
    code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
    assert code == 0 and out["hold_only"], out
    seed_hold = out["hold"]
    (folder / "runs").mkdir()
    (folder / "runs" / "spec-draft.md").write_text(DRAFTED_SPEC, encoding="utf-8")
    code, out = _run(capsys, factory.cmd_open_seed, root, WAITS)
    assert code == 1 and any("appeared" in r for r in out["refusals"]), out
    (folder / "runs" / "spec-draft.md").unlink()

    code, out = _run(capsys, factory.cmd_open_seed, root, WAITS)
    assert code == 0 and out["refusals"] == [], out["refusals"]
    name = out["change"]
    number = name.split("-")[0]
    tree, change = _change_of(root, name)
    text = (change / "intent.md").read_text(encoding="utf-8")
    assert (_line(text, "tier"), _line(text, "stage")) == ("2", "plan"), text
    assert _line(text, "depends_on") == "[009]", text
    assert factory._scaffold((change / "spec.md").read_text(encoding="utf-8"))
    assert not (change / "runs" / "spec-draft.md").exists()
    # 303 R2, R3: the seed's run is the opened change's, so its approving hold is taken.
    assert seed_hold["approves"] == "spec", seed_hold
    code, out = _run(
        capsys, factory.holding.cmd_hold, tree, number, "009", "spec", seed_hold["run"]
    )
    assert code == 0, out
    assert (
        factory.run_records.held(change) == ["009"]
        and factory.run_records.held_approves(change) == "spec"
    )
    code, out = _run(capsys, factory.cmd_start, tree, number, "build")
    assert out["hold"] and out["hold"]["on"] == ["009"] and out["spec"] is True, out
    assert out["hold"]["run"] == seed_hold["run"], "a seed and its change read one run"


@pytest.mark.portable
def test_build_and_intent_write_the_after_wait() -> None:
    """294 R11: build's seed path writes `seed`'s `depends_on`, skips S3 for a Tier 2 that waits,
    offers `draft the spec now` and holds a hold-only seed with `open-seed` and `hold` alone;
    intent reads `next_up.seeds` from `status --json` for register ids."""
    build = " ".join(_as_run().split())
    for words in (
        "`depends_on:` (`seed`'s `depends_on`, as given",
        "A Tier 2 that waits skips S3.",
        "go straight to S4",
        "`draft the spec now` (offered when `hold_only`): run S3, then S4 again",
        "run `open-seed` and `hold` only, with no `write-spec` and no `stage`",
        "for a Tier 2 with a spec draft also send the spec-writer",
        "With `hold_only` there is no spec draft to revise",
    ):
        assert words in build, words
    intent = " ".join((ROOT / "skills" / "intent" / "SKILL.md").read_text(encoding="utf-8").split())
    for words in (
        "sdlc.py status --json", "`next_up.seeds`", "`depends_on`", "`depends_on:` line",
        "It covers ideas and bugs only", "`[nit]` has no standing there, and is taken as before",
        "an id the register has no entry for at all",
    ):  # fmt: skip
        assert words in intent, words


# ---------------------------------------------------------------- 371: the nits offered on a path

O_IDEA = "2026-12-10-1"
N_FILE = "2026-12-10-2"
N_UNDER = "2026-12-10-3"
N_HOLDING = "2026-12-10-4"
N_BUILDING = "2026-12-10-5"
N_TAKEN = "2026-12-10-6"
N_EXCLUDED = "2026-12-10-7"
N_ELSEWHERE = "2026-12-10-8"


def _offer_nit(ident: str, title: str, paths: str, cost: str = "S") -> str:
    return (
        f"## [{ident}] [nit] {title}\n\n{title}.\n\nTheme: drafts\nPaths: {paths}\nCost: {cost}\n"
        "Value: low\nRaised by: 007-keep-drafts (correctness)\n"
    )


OFFER_REGISTER = "\n".join([
    "# Inbox\n\n> The register.\n",
    f"## [{O_IDEA}] [idea] Keep reopened drafts\n\nReopened drafts vanish in `src/drafts.py`.\n",
    _offer_nit(N_FILE, "The drafts module logs twice", "src/drafts.py"),
    _offer_nit(N_UNDER, "The guide's draft section is stale", "docs/guide.md", "M"),
    _offer_nit(N_HOLDING, "The source folder has a stray file", "src/"),
    _offer_nit(N_BUILDING, "A draft's id isn't checked", "src/drafts.py"),
    _offer_nit(N_TAKEN, "A draft's title isn't trimmed", "src/drafts.py"),
    _offer_nit(N_EXCLUDED, "A draft's date is local", "src/drafts.py"),
    _offer_nit(N_ELSEWHERE, "The other module is untidy", "other.py"),
])  # fmt: skip


def _offer_host(tmp_path: Path, claimed: bool = False) -> Path:
    """A host on `main` with tracked `src/drafts.py`, `src/list.py`, `docs/guide.md` and
    `other.py`, and the register above; with `claimed`, an open change 009 building `N_BUILDING`
    (its `idea:`) and taking in `N_TAKEN` (its Approach's `Nits taken in:` line)."""
    root = tmp_path / "host"
    (root / ".sdlc" / "work").mkdir(parents=True)
    for rel in ("src/drafts.py", "src/list.py", "docs/guide.md", "other.py"):
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text("x = 1\n", encoding="utf-8")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (root / ".sdlc" / "work" / "inbox.md").write_text(OFFER_REGISTER, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    if claimed:
        _taken(root, N_BUILDING, f"\n## Approach\n\nKeep them.\n\nNits taken in: {N_TAKEN}.\n")
    return root


@needs_uv
def test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths(tmp_path, monkeypatch) -> None:
    """371 R9: a nit is offered when no open change claims it (by `building` or `taken_by`), it
    isn't excluded, and its path is a named file, sits under a named directory, or is a directory
    holding a named file; each with its fields, in the register's order. An unreadable register
    offers none, with why, never a stop."""
    root = _offer_host(tmp_path, claimed=True)
    texts = ["Edits `src/drafts.py` and the guide under `docs/`."]
    nits, why = factory.offered_nits(root, "main", texts, [N_EXCLUDED])
    assert why is None
    assert [n["id"] for n in nits] == [N_FILE, N_UNDER, N_HOLDING], nits
    assert nits[0] == {"id": N_FILE, "title": "The drafts module logs twice", "theme": "drafts",
                       "cost": "S", "value": "low", "paths": ["src/drafts.py"]}  # fmt: skip
    assert factory.offered_nits(root, "main", ["Names nothing at all."], []) == ([], None)
    monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **k: (1, None, "boom"))
    nits, why = factory.offered_nits(root, "main", texts, [])
    assert nits == [] and "sdlc.py nits couldn't be read" in why and "boom" in why


def _offer_seeded(tmp_path: Path, capsys, tier: int, approach: str = "") -> tuple[Path, Path]:
    """The group `O_IDEA`, `N_FILE` prepared on the offer host, its draft intent naming
    `src/drafts.py` and taking in `N_FILE` (and `approach`'s ids) on the right line."""
    root = _offer_host(tmp_path)
    code, out = _run(capsys, factory.cmd_seed, root, [O_IDEA, N_FILE])
    assert code == 0, out
    folder = root / SEEDS / O_IDEA
    draft = _draft(tier).replace(
        "Reopened drafts vanish on reload.",
        f"Reopened drafts vanish in `src/drafts.py`; {N_FILE} logs twice.",
    )
    if tier == 1:
        draft = draft.replace("Keep them.", f"Keep them.\n\nNits taken in: {N_FILE}{approach}.")
    (folder / "intent.md").write_text(draft, encoding="utf-8", newline="\n")
    return root, folder


@needs_uv
def test_seed_offers_the_open_nits_on_the_entries_paths(tmp_path, capsys) -> None:
    """371 R12: `seed`'s output names the open nits on the paths its entries name, the group's own
    left out, and writes nothing but `entry.md`; none is `[]`."""
    root = _offer_host(tmp_path)
    code, out = _run(capsys, factory.cmd_seed, root, [O_IDEA, N_FILE])
    assert code == 0, out
    assert [n["id"] for n in out["offered_nits"]] == [
        N_HOLDING, N_BUILDING, N_TAKEN, N_EXCLUDED
    ], out["offered_nits"]  # fmt: skip
    assert sorted(p.name for p in (root / SEEDS / O_IDEA).iterdir()) == ["entry.md"]
    code, out = _run(capsys, factory.cmd_seed, root, N_ELSEWHERE)
    assert code == 0 and out["offered_nits"] == [], out


@needs_uv
def test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths(
    tmp_path, capsys, monkeypatch
) -> None:
    """371 R11: the seed's first spec draft is told the open nits on the draft intent's paths,
    the group's own left out; a revision is not. Its slug holding the id changes nothing (443)."""
    root, folder = _offer_seeded(tmp_path, capsys, 2)
    slug_holding(monkeypatch, N_FILE)
    session = Session()
    monkeypatch.setattr(factory, "_claude", session)
    code, out = _run(capsys, factory.cmd_seed_spec, root, O_IDEA, None, False)
    assert code == 0, out
    prompt = session.calls[-1]["argv"][2]
    assert "These open nits sit on paths this change names: " in prompt, prompt
    assert f'{N_HOLDING} "The source folder has a stray file" (S low, drafts; src/)' in prompt
    assert N_FILE not in unpathed(prompt).split("These open nits", 1)[1], "the group's own nit"
    code, out = _run(capsys, factory.cmd_seed_spec, root, O_IDEA, None, True)
    assert "These open nits" not in session.calls[-1]["argv"][2]


@needs_uv
@pytest.mark.parametrize("tier", [1, 2])
def test_seed_question_names_the_nits_taken_in_beyond_the_group(tmp_path, capsys, tier) -> None:
    """371 R13: the seed's question names each nit its drafts take in that isn't the group's, and
    a Tier 1's preview shows the Approach's `Nits taken in:` line."""
    root, folder = _offer_seeded(tmp_path, capsys, tier, f", {N_HOLDING}, {N_UNDER}")
    if tier == 2:
        (folder / "runs").mkdir()
        taken = f"## Requirements\n\nNits taken in: {N_FILE}, {N_HOLDING}.\n\n"
        (folder / "runs" / "spec-draft.md").write_text(
            DRAFTED_SPEC.replace("## Requirements\n\n", taken), encoding="utf-8"
        )
    code, out = _run(capsys, factory.cmd_seed_start, root, O_IDEA, "build")
    assert code == 0, out
    extra = f"nits {N_HOLDING} and {N_UNDER}" if tier == 1 else f"nit {N_HOLDING}"
    assert f", taking in {extra} from the register" in out["details"], out["details"]
    assert f"⚠ Takes nit {N_HOLDING} in from the register." in out["question"], "499 R4"
    taken = (
        f"Nits taken in: {N_FILE}, {N_HOLDING}, {N_UNDER}." if tier == 1
        else f"Nits taken in: {N_FILE}, {N_HOLDING}."
    )  # fmt: skip
    assert taken in out["preview"], out["preview"]


@needs_uv
def test_seed_start_refuses_taking_in_a_claimed_nit(tmp_path, capsys) -> None:
    """371 R14: `start` refuses, writing nothing, drafts that take in a nit an open change claims,
    naming it."""
    root, folder = _offer_seeded(tmp_path, capsys, 1, f", {N_TAKEN}")
    _taken(root, N_BUILDING, f"\n## Approach\n\nKeep them.\n\nNits taken in: {N_TAKEN}.\n")
    code, out = _run(capsys, factory.cmd_seed_start, root, O_IDEA, "build")
    assert code == 1 and not (folder / "shown").exists(), out
    assert any(N_TAKEN in r for r in out["refusals"]), out["refusals"]


@needs_uv
def test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start(
    tmp_path, capsys, monkeypatch
) -> None:
    """412: `start` passes drafts that take in a free nit beyond the group; another change claims
    it before the yes; `open-seed` refuses, running no `new` and writing nothing, naming the nit
    and the change that claims it, as `start` would."""
    root, folder = _offer_seeded(tmp_path, capsys, 1, f", {N_TAKEN}")
    code, out = _run(capsys, factory.cmd_seed_start, root, O_IDEA, "build")
    assert code == 0, out
    _taken(root, N_BUILDING, f"\n## Approach\n\nKeep them.\n\nNits taken in: {N_TAKEN}.\n")
    git, files = _git_state(root), _tree(root)
    ran = []
    real_sdlc = factory._sdlc

    def sdlc_spy(args, cwd):
        ran.append(args[0])
        return real_sdlc(args, cwd)

    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    code, out = _run(capsys, factory.cmd_open_seed, root, O_IDEA)
    assert code == 1, out
    [why] = [r for r in out["refusals"] if N_TAKEN in r]
    assert "009-keep-drafts" in why and f"start {O_IDEA}" in why, why
    assert "new" not in ran, ran
    # 423: the group's nit and the one beyond it are checked against one reading of `nits`.
    assert ran.count("nits") == 1, ran
    assert _git_state(root) == git and _tree(root) == files
    assert not (folder / "opened").exists()


@pytest.mark.portable
def test_nits_beyond_reads_a_tier_2_intents_approach_too(tmp_path) -> None:
    """371 R13, R14: a Tier 2's ids taken in on the intent's Approach line, which the landing
    retires too (`NIT_SECTIONS`), are named and checked as the spec draft's are."""
    folder = tmp_path / "seed"
    (folder / "runs").mkdir(parents=True)
    (folder / "entry.md").write_text(
        f"## [{O_IDEA}] [idea] Keep drafts\n\nKeep them.\n", encoding="utf-8"
    )
    (folder / "intent.md").write_text(
        _draft(2) + f"\n## Approach\n\nNits taken in: {N_UNDER}.\n", encoding="utf-8"
    )
    (folder / "runs" / "spec-draft.md").write_text(
        DRAFTED_SPEC.replace(
            "## Requirements\n\n", f"## Requirements\n\nNits taken in: {N_FILE}.\n\n"
        ),
        encoding="utf-8",
    )
    assert factory.nits_beyond(folder, 2) == [N_FILE, N_UNDER]
    assert factory.nits_beyond(folder, 1) == [N_UNDER]


# ---------------------------------------------------------------- 486: the design notes
#
# The supervisor's notes of a seed's or a change's discussion: `notes.md` in the seed folder,
# then `.sdlc/reports/notes.md` in the change's worktree, ignored by git in both places, read by
# the spec-writer alone, shown at the seed's question and moved by `open-seed`.

NOTES = "# Design notes\n\nKeep one table: a cache was turned down, as it goes stale.\n"
SEED_NOTES = f"{SEEDS}/{IDEA}/notes.md"


def _with_notes(folder: Path, text: str = NOTES) -> Path:
    path = folder / "notes.md"
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def test_discard_removes_a_seeds_notes(tmp_path, capsys) -> None:
    """486 R1: the seed's notes are its folder's `notes.md`, by one constant, and `--discard`
    removes them with the folder and nothing else."""
    assert factory.SEED_NOTES == "notes.md"
    root = _host(tmp_path)
    _run(capsys, factory.cmd_seed, root, IDEA)
    _with_notes(root / SEEDS / IDEA)
    files = _tree(root)
    code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
    assert code == 0 and out["discarded"] is True, out
    after = _tree(root)
    assert SEED_NOTES not in after
    assert {k for k in files if k not in after} == {f"{SEEDS}/{IDEA}/entry.md", SEED_NOTES}
    assert {k: v for k, v in files.items() if k in after} == after, "nothing else changed"


@needs_uv
def test_a_seed_spec_run_reads_the_notes(tmp_path, capsys, monkeypatch) -> None:
    """486 R2, R3, R5: with the seed's notes, a first draft and a revision are told their path,
    relative to the main checkout, after the parts they sent before, and `agent` names it; a
    recheck never is; with none, the prompt is the parts it always was, and `notes` is null."""
    assert factory.prompt_refusal("spec") is None
    root, folder = _seeded(tmp_path, capsys)
    session = Session()
    monkeypatch.setattr(factory, "_claude", session)
    head = factory.prompt_part("common", "head", rel=f"{SEEDS}/{IDEA}", root=root)
    today = f"{head} {factory.prompt_part('spec', 'draft')} {factory.prompt_part('spec', 'seed')}"
    assert factory.seed_spec_prompt(root, folder, None, False) == today
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    assert code == 0 and out["notes"] is None and session.calls[-1]["argv"][2] == today, out

    _with_notes(folder)
    part = factory.prompt_part("spec", "notes", path=SEED_NOTES)
    assert "Design notes" in part and SEED_NOTES in part and NOTES not in part
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    assert code == 0 and out["notes"] == SEED_NOTES, out
    assert session.calls[-1]["argv"][2] == f"{today} {part}"
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] R1 (person, revise): drop the table\n", encoding="utf-8"
    )
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
    revise = factory.prompt_part("spec", "revise", words="drop the table")
    assert code == 0 and out["notes"] == SEED_NOTES, out
    assert session.calls[-1]["argv"][2] == f"{revise} {part}"
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, True)
    assert code == 0 and out["notes"] is None, out
    assert session.calls[-1]["argv"][2] == factory.prompt_part("spec", "recheck")


@needs_uv
def test_a_seed_spec_run_refuses_notes_git_doesnt_ignore(tmp_path, capsys, monkeypatch) -> None:
    """486 R6: a seed's notes git tracks refuse its spec run, naming them, before any session
    or run record."""
    root, folder = _seeded(tmp_path, capsys)
    session = Session()
    monkeypatch.setattr(factory, "_claude", session)
    _with_notes(folder)
    _git(root, "add", "-f", SEED_NOTES)
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    assert code == 1 and SEED_NOTES in out["refusals"][0], out
    assert "remove it from git" in out["refusals"][0]
    assert (
        session.calls == [] and not (folder / "runs").exists() and not (folder / "spec.md").exists()
    )


CHANGE_NOTES = ".sdlc/reports/notes.md"
UPGRADED = {"round": 2, "decision": "D3", "question": "Upgrade to Tier 2?",
            "answer": "upgrade to Tier 2: drafts need a retention policy"}  # fmt: skip


def test_a_change_spec_run_reads_the_notes(tmp_path, capsys, claude) -> None:
    """486 R4, R5: with `.sdlc/reports/notes.md` in the change's checkout, a first draft, an
    upgraded draft and a revision are told its path, relative to the checkout, after the parts
    they sent before, and `agent` names it; a recheck never is; with none, nothing is added and
    `notes` is null."""
    root = _change(tmp_path, tier=2, stage="plan")
    folder = root / ".sdlc" / "work" / NAME
    assert factory.run_records.CHANGE_NOTES.as_posix() == CHANGE_NOTES
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    assert code == 0 and out["notes"] is None, out
    today = claude()[-1]["argv"][1]
    assert "Design notes" not in today

    (root / CHANGE_NOTES).write_text(NOTES, encoding="utf-8", newline="\n")
    part = factory.prompt_part("spec", "notes", path=CHANGE_NOTES)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    assert code == 0 and out["notes"] == CHANGE_NOTES, out
    assert claude()[-1]["argv"][1] == f"{today} {part}"
    state = {"next": "spec", "round": 2, "upgraded": UPGRADED}
    prompt, _, _ = factory._task(root, folder, state, "spec", "spec-writer", None)
    assert factory.prompt_part("spec", "upgraded", round=2, decision="D3",
                               question="Upgrade to Tier 2?", answer=UPGRADED["answer"],
                               before=1) in prompt  # fmt: skip
    assert prompt.endswith(f" {part}"), prompt
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] R1 (person, revise): drop R3\n", encoding="utf-8"
    )
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, "R1")
    assert code == 0 and out["notes"] == CHANGE_NOTES, out
    revise = factory.prompt_part("spec", "revise", words="drop R3")
    assert claude()[-1]["argv"][1] == f"{revise} {part}"
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, None, True)
    assert code == 0 and out["notes"] is None, out
    assert claude()[-1]["argv"][1] == factory.prompt_part("spec", "recheck")


def test_a_change_spec_run_refuses_notes_git_doesnt_ignore(tmp_path, capsys, claude) -> None:
    """486 R6: `agent --task spec` makes `.sdlc/reports/` ignore itself, then refuses notes git
    tracks, naming them, before any session or run record."""
    root = _change(tmp_path, tier=2, stage="plan")
    folder = root / ".sdlc" / "work" / NAME
    (root / ".sdlc" / "reports").mkdir(parents=True)
    (root / CHANGE_NOTES).write_text(NOTES, encoding="utf-8", newline="\n")
    _git(root, "add", "-f", CHANGE_NOTES)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    assert code == 1 and CHANGE_NOTES in out["refusals"][0], out
    assert "remove it from git" in out["refusals"][0]
    assert claude() == [] and not (folder / "runs").exists()
    assert (root / ".sdlc" / "reports" / ".gitignore").read_text(encoding="utf-8") == "*\n"
    _git(root, "rm", "-q", "--cached", CHANGE_NOTES)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    assert code == 0 and out["notes"] == CHANGE_NOTES, "ignored again, it is read"


def test_start_gives_a_change_the_notes_path(tmp_path, capsys) -> None:
    """486 R7: `start --for build` makes the change's checkout's `.sdlc/reports/` ignore itself,
    writing nothing else, and gives `notes`: the absolute path to write, whether they exist, their
    line count; a notes file written there is never in `git status`. A refused start writes
    nothing and gives none."""
    purpose = "build"
    refused = _change(tmp_path / "t2", tier=2, stage="test")
    code, out = _run(capsys, factory.cmd_start, refused, "008", purpose)
    assert code == 1 and out["notes"] is None, out
    assert not (refused / ".sdlc" / "reports").exists()
    root = _change(tmp_path, tier=2, stage="plan")
    files, status = _tree(root), _git(root, "status", "--porcelain", "--untracked-files=all")
    code, out = _run(capsys, factory.cmd_start, root, "008", purpose)
    assert code == 0 and out["refusals"] == [], out
    notes = out["notes"]
    assert Path(notes["path"]).is_absolute(), notes
    assert Path(notes["path"]).resolve() == (root / CHANGE_NOTES).resolve()
    assert (notes["exists"], notes["lines"]) == (False, None)
    after = _tree(root)
    assert {k for k in after if files.get(k) != after[k]} == {REPORTS_IGNORE}
    Path(notes["path"]).write_text(NOTES, encoding="utf-8", newline="\n")
    assert _git(root, "status", "--porcelain", "--untracked-files=all") == status
    code, out = _run(capsys, factory.cmd_start, root, "008", purpose)
    assert code == 0 and (out["notes"]["exists"], out["notes"]["lines"]) == (True, 3), out


def _notes_line(rel: str, lines: int) -> str:
    return (
        f"Design notes: {rel} ({lines} lines), read by the spec-writer and kept, ignored, in the "
        "change's worktree"
    )


@pytest.mark.portable
def test_the_seed_preview_places_the_notes_after_the_setup() -> None:
    """486 R8: the notes' one line comes after the worktree's setup line, before the run."""
    models = {r: "opus" for r in factory.ROLES}
    one = {**_start(1), "models_at": {"light": models, "full": models}}
    notes = {"path": SEED_NOTES, "exists": True, "lines": 3}
    preview = factory.seed_preview(_draft(1), None, one, None, setup="make", notes=notes)
    setup = preview.index("Worktree setup: make")
    line = preview.index(_notes_line(SEED_NOTES, 3))
    assert setup < line < preview.index("Gate:"), preview
    without = factory.seed_preview(_draft(1), None, one, None, setup="make")
    assert preview.replace("\n\n" + _notes_line(SEED_NOTES, 3), "") == without
    absent = {"path": SEED_NOTES, "exists": False, "lines": None}
    assert factory.seed_preview(_draft(1), None, one, None, notes=absent) == (
        factory.seed_preview(_draft(1), None, one, None)
    )


@needs_uv
def test_the_seed_question_shows_the_notes(tmp_path, capsys) -> None:
    """486 R8, R9: `start <lead>` always gives `notes` (path relative to the main checkout,
    whether they exist, their lines); with notes, its preview gains their one line and `shown`
    their hash, the question unchanged; with none, `shown`'s `notes` is null."""
    root, folder = _seeded(tmp_path, capsys, 1)
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0 and out["notes"] == {"path": SEED_NOTES, "exists": False, "lines": None}
    question, preview = out["question"], out["preview"]
    assert "Design notes" not in preview
    assert json.loads((folder / "shown").read_text(encoding="utf-8"))["notes"] is None
    path = _with_notes(folder)
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0 and out["notes"] == {"path": SEED_NOTES, "exists": True, "lines": 3}, out
    assert out["question"] == question
    assert out["preview"].replace("\n\n" + _notes_line(SEED_NOTES, 3), "") == preview
    assert _notes_line(SEED_NOTES, 3) in out["preview"]
    shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
    assert shown["notes"] == hashlib.sha256(path.read_bytes()).hexdigest()


@needs_uv
@pytest.mark.parametrize("case", ["added", "edited", "removed"])
def test_open_seed_refuses_notes_changed_since_shown(tmp_path, capsys, case) -> None:
    """486 R9: notes added, edited or removed after `start` showed the seed refuse `open-seed`,
    running no `new`, naming the notes and `start`."""
    root, folder = _seeded(tmp_path, capsys, 1)
    if case != "added":
        _with_notes(folder)
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0, out
    git = _git_state(root)
    if case == "added":
        _with_notes(folder)
    elif case == "edited":
        _with_notes(folder, NOTES + "\nA cache after all.\n")
    else:
        (folder / "notes.md").unlink()
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and out["refusals"] == [
        f"the design notes changed since start showed them: run start {IDEA} again"
    ], out
    assert _git_state(root) == git and not (folder / "opened").exists()


@needs_uv
def test_an_old_shown_with_no_notes_still_opens(tmp_path, capsys, monkeypatch) -> None:
    """486 R9: a `shown` written before the notes were hashed has no `notes` key, read as none,
    so a seed with no notes opens."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 1)
    shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
    del shown["notes"]
    (folder / "shown").write_text(json.dumps(shown) + "\n", encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0 and out["refusals"] == [], out


@needs_uv
def test_open_seed_moves_the_notes_to_the_worktree(tmp_path, capsys, monkeypatch) -> None:
    """486 R10: `open-seed` moves the seed's notes to the change's worktree's
    `.sdlc/reports/notes.md`, ignored by git, never into the change's folder; a rerun after a
    stop between the move and the seed folder's removal finishes the opening."""
    root, folder = _seeded(tmp_path, capsys, 1)
    _with_notes(folder)
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0, out
    real = factory.record_closes

    def stop(*a, **k):
        raise OSError("stopped after the move")

    monkeypatch.setattr(factory, "record_closes", stop)
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and "stopped after the move" in out["refusals"][0], out
    name = (folder / "opened").read_text(encoding="utf-8").split()[0]
    tree, change = _change_of(root, name)
    assert (tree / CHANGE_NOTES).read_text(encoding="utf-8") == NOTES
    assert not (folder / "notes.md").exists() and folder.is_dir()
    monkeypatch.setattr(factory, "record_closes", real)
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0 and out["refusals"] == [], out
    assert (tree / CHANGE_NOTES).read_text(encoding="utf-8") == NOTES and not folder.exists()
    status = _git(tree, "status", "--porcelain", "--untracked-files=all")
    assert ".sdlc/reports" not in status, status
    held = [p for p in change.rglob("*") if p.is_file() and "a cache was turned down" in
            p.read_text(encoding="utf-8", errors="replace")]  # fmt: skip
    assert held == [], "the notes never enter the change's folder"


def test_a_worktree_with_notes_is_removed_by_a_plain_remove(tmp_path) -> None:
    """486 R11: a worktree holding the notes under its self-ignoring `.sdlc/reports/` is removed
    by the plain `git worktree remove` close and drop make; an untracked file it doesn't ignore
    is refused, so the call is one that would."""
    root = tmp_path / "repo"
    root.mkdir()
    _git(root, "init", "-q", "-b", "main")
    _git(root, "commit", "-q", "--allow-empty", "-m", "init")
    for name, ignored in (("kept", True), ("loose", False)):
        tree = tmp_path / name
        _git(root, "worktree", "add", "-q", "-b", name, str(tree))
        if ignored:
            factory._reports(tree)
            (tree / CHANGE_NOTES).write_text(NOTES, encoding="utf-8", newline="\n")
        else:
            (tree / "notes.md").write_text(NOTES, encoding="utf-8", newline="\n")
        removed = subprocess.run(
            ["git", "-C", str(root), "worktree", "remove", str(tree)],
            capture_output=True, encoding="utf-8",
        )  # fmt: skip
        assert (removed.returncode == 0) is ignored, removed.stderr
        assert tree.exists() is not ignored


# ---------------------------------------------------------------- 545: the notes filed with a seed

FILED_NOTES = ".sdlc/reports/notes"


def _file_notes(root: Path, ident: str, text: str) -> Path:
    """Filed notes for `ident`, as the filing skill leaves them."""
    path = factory._reports(root) / "notes" / f"{ident}.md"
    path.parent.mkdir(exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return path


@needs_uv
@pytest.mark.parametrize("case", ["one", "group", "gap", "none"])
def test_seed_starts_from_the_filed_notes(tmp_path, capsys, case) -> None:
    """545 R10: `seed` writes the group's filed notes, joined in the order given, to the folder's
    `notes.md` and says where it is; an id with none adds nothing, a group with none gets no file,
    and the filed ones stay as they are."""
    root = _host(tmp_path)
    ids = {"one": [IDEA], "none": [IDEA]}.get(case, [FILED, IDEA])
    idea, filed = "# Keep\r\n\nKept whole.", "# Show\n\nList them.\n"
    if case != "none":
        _file_notes(root, IDEA, idea)
    if case == "group":
        _file_notes(root, FILED, filed)
    _file_notes(root, BUG, "# Not this one's\n")
    before = _tree(root)
    code, out = _run(capsys, factory.cmd_seed, root, ids)
    assert code == 0 and out["refusals"] == [], out
    rel = f"{SEEDS}/{ids[0]}/notes.md"
    if case == "none":
        assert out["notes"] == {"path": rel, "exists": False, "lines": None}
        assert not (root / rel).exists()
    else:
        want = f"{filed}\n{idea}" if case == "group" else idea
        assert (root / rel).read_bytes() == want.encode("utf-8")
        assert out["notes"] == {"path": rel, "exists": True, "lines": len(want.splitlines())}
    assert _outside(before, _tree(root), ids[0]) == {}, "the filed notes stay as they are"


@needs_uv
def test_seed_keeps_the_notes_it_has_and_discard_keeps_the_filed_ones(tmp_path, capsys) -> None:
    """545 R11: a second `seed` never overwrites the folder's notes, which the supervisor added to,
    and `--discard` removes the folder's alone."""
    root = _host(tmp_path)
    filed = _file_notes(root, IDEA, NOTES)
    _run(capsys, factory.cmd_seed, root, IDEA)
    _with_notes(root / SEEDS / IDEA, NOTES + "\nSaid since.\n")
    code, out = _run(capsys, factory.cmd_seed, root, IDEA)
    assert code == 0 and out["notes"]["lines"] == 5, out
    assert (root / SEED_NOTES).read_text(encoding="utf-8") == NOTES + "\nSaid since.\n"
    code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
    assert code == 0 and out["discarded"] is True and not (root / SEEDS / IDEA).exists(), out
    assert filed.read_text(encoding="utf-8") == NOTES


@needs_uv
@pytest.mark.parametrize("case", ["moved", "group", "stopped", "refused", "no-notes"])
def test_open_seed_removes_the_filed_notes(tmp_path, capsys, monkeypatch, case) -> None:
    """545 R12: once the folder's notes are in the change's worktree, the group's filed ones go,
    every id's and not the lead's alone, after a stop between the two as well; a refused
    `open-seed` removes none, and a folder with no notes leaves them for close."""
    root, folder = _seeded(tmp_path, capsys, 1)
    filed = _file_notes(root, IDEA, NOTES)
    other = _file_notes(root, BUG, "# Not this one's\n")
    second = _file_notes(root, FILED, "# Show\n")
    if case == "group":
        _run(capsys, factory.cmd_seed, root, IDEA, True)
        code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED])
        assert code == 0, out
        (folder / "intent.md").write_text(_draft(1), encoding="utf-8", newline="\n")
    if case != "no-notes":
        _with_notes(folder, NOTES + "\nSaid since.\n")
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0, out
    if case == "refused":
        _with_notes(folder)
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and filed.is_file() and (folder / "notes.md").is_file(), out
        return
    if case == "stopped":

        def stop(main, ids):
            raise KeyboardInterrupt

        with monkeypatch.context() as m:
            m.setattr(factory, "remove_filed_notes", stop)
            with pytest.raises(KeyboardInterrupt):
                factory.cmd_open_seed(root, IDEA)
        assert filed.is_file()
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0 and out["refusals"] == [], out
    tree, _ = _change_of(root, out["change"])
    if case == "no-notes":
        assert filed.is_file() and not (tree / CHANGE_NOTES).exists()
    else:
        assert not filed.exists()
        assert (tree / CHANGE_NOTES).read_text(encoding="utf-8") == NOTES + "\nSaid since.\n"
    assert second.exists() is (case != "group"), "the group's go, and a seed's outside it stays"
    assert other.is_file() and not folder.exists()


@needs_uv
def test_open_seed_never_writes_the_notes_through_a_link(tmp_path, capsys) -> None:
    """545: a link the base branch tracks at the worktree's notes path is replaced, never written
    through to the file it names, outside the worktree."""
    root = _host(tmp_path)
    outside = tmp_path / "outside.md"
    outside.write_text("not notes\n", encoding="utf-8", newline="\n")
    link = root / CHANGE_NOTES
    link.parent.mkdir(parents=True)
    link.symlink_to(outside)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a link where the notes go")
    code, out = _run(capsys, factory.cmd_seed, root, IDEA)
    assert code == 0, out
    folder = root / SEEDS / IDEA
    (folder / "intent.md").write_text(_draft(1), encoding="utf-8", newline="\n")
    _with_notes(folder)
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0, out
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0 and out["refusals"] == [], out
    tree, _ = _change_of(root, out["change"])
    assert outside.read_text(encoding="utf-8") == "not notes\n"
    assert not (tree / CHANGE_NOTES).is_symlink()
    assert (tree / CHANGE_NOTES).read_text(encoding="utf-8") == NOTES


NOTES_RE = re.compile(
    r"CHANGE_NOTES|SEED_NOTES|FILED_NOTES|reports/notes|notes_part|notes_refusal|filed_notes"
    r"|joined_notes|(?i:design notes)"
)
# The code that may name the notes, by script and top-level name: the seed and spec code (486 R12),
# and what files, moves, puts back and removes a seed's (545 R14). "" is the module's docstring.
NOTES_CODE = {
    FACTORY_PY: {
        "seed_spec_prompt", "cmd_seed_spec", "_task_prompt", "cmd_agent", "cmd_seed",
        "cmd_seed_start", "seed_preview", "cmd_start", "_shown_refusals", "cmd_open_seed",
        "SEED_NOTES", "notes_part", "notes_refusal", "filed_notes",
        "remove_filed_notes", "seeds_notes",
        # A spike's brief names the notes, its question previews them, its end appends (584 R9).
        "_spike_brief", "_spike_question", "_spike_append",
        # The two fixed shapes read in them, a spike mark and a spike's heading, by seed, and
        # the seed question's words for what they say (608 R11).
        "spike_marks", "notes_by_seed", "seed_question", "seed_short",
    },
    ROOT / "scripts" / "run_records.py": {"FILED_NOTES", "CHANGE_NOTES", "joined_notes"},
    ROOT / "scripts" / "sdlc.py": {
        "cmd_config", "filed_notes", "notes_paths", "remove_filed_notes", "cmd_inbox_commit",
        "cli_inbox_commit", "_inbox_commit", "cmd_take_notes", "cli_take_notes", "notes_to_return",
        "return_notes", "cmd_drop", "move_notes", "seed_notes", "cmd_entries", "cli_entries",
        # A register's move to issues names the notes it leaves local, and its preview says so
        # (589 R2, R14).
        "_move_plan", "_move_preview",
    },
    ROOT / "scripts" / "closing.py": {"_step_remove_notes"},
    # The register on GitHub issues posts a seed's notes on its issue (558 R14).
    ROOT / "scripts" / "register_github.py": {"", "post_notes"},
}  # fmt: skip


def _names_notes(path: Path) -> set[str]:
    """Each top-level name of a script whose lines, the comment above it included, name the
    notes."""
    import ast

    text = path.read_text(encoding="utf-8")
    ends = []
    for node in ast.parse(text).body:
        target = node.targets[0] if isinstance(node, ast.Assign) else node
        ends.append((node.end_lineno, getattr(target, "name", None) or getattr(target, "id", "")))
    return {
        next((name for end, name in ends if end >= n), "")
        for n, line in enumerate(text.splitlines(), 1) if NOTES_RE.search(line)
    }  # fmt: skip


@pytest.mark.portable
def test_nothing_else_names_the_notes() -> None:
    """486 R12, 545 R14: no prompt file but the spec's, no agent's definition but the
    spec-writer's (502 R18), and no script but the four `NOTES_CODE` lists names the notes: not
    the board, the retrospective, a tracker, `landing.py` or `autopilot.py`. Each of the four names
    them only in the code listed, and the code listed is all that does (605), so an entry whose
    code stopped naming them can't let it start again unseen."""
    prompts = FACTORY_PY.parent.parent / "prompts"
    agents = FACTORY_PY.parent.parent / "agents"
    files = [p for p in prompts.glob("*.md") if p.name != "spec.md"]
    files += [p for p in agents.glob("*.md") if p.name != "spec-writer.md"]
    assert agents / "builder.md" in files
    files += [p for p in (ROOT / "scripts").rglob("*.py") if p not in NOTES_CODE]
    files += [p for p in FACTORY_PY.parent.glob("*.py") if p not in NOTES_CODE]
    assert FACTORY_PY.parent / "landing.py" in files and FACTORY_PY.parent / "autopilot.py" in files
    assert ROOT / "scripts" / "board.py" in files and ROOT / "scripts" / "retro.py" in files
    assert ROOT / "scripts" / "trackers" / "github.py" in files
    named = [p.name for p in files if NOTES_RE.search(p.read_text(encoding="utf-8"))]
    assert named == []
    for path, allowed in NOTES_CODE.items():
        users = _names_notes(path)
        assert users == allowed, (path.name, users - allowed, allowed - users)


# ---------------------------------------------------------------- 558 R18: through `sdlc`

ON_ISSUES = f"""\
# Register

## [{IDEA}] [idea] Keep reopened drafts on GitHub

Read from the issues.

## [{BUG}] [bug] The drafts list crashes on GitHub

Severity: high

It crashes.

## [{NIT_2}] [nit] A draft's title isn't trimmed

Theme: drafts
Paths: src/
Cost: S
Value: low
Raised by: 007-keep-drafts (correctness)
"""


def _sdlc_on_issues(
    monkeypatch, backend: str = "issues", notes: dict | None = None, rest: dict | None = None
) -> list[list[str]]:
    """`sdlc.py` stood in for: `config` says `backend`, `entries` prints ON_ISSUES and `entries
    --notes` a seed's notes, from `notes` by id when given; any other command `rest` names, by
    its first word, answers what `rest` holds. The calls made, in order."""
    ran: list[list[str]] = []

    def stand_in(args, cwd, **_):
        ran.append(list(args))
        if args[0] == "config":
            data = {"register": {"backend": backend, "conflict": None}}
            return 0, data, json.dumps(data)
        if args[:2] == ["entries", "--notes"]:
            if notes is not None:
                return (0, None, notes[args[2]]) if args[2] in notes else (1, None, "none")
            return 0, None, f"# Notes of {args[2]}\n"
        if rest and args[0] in rest:
            return rest[args[0]]
        if args[0] == "entries":
            return 0, None, ON_ISSUES
        return 1, None, "unexpected"

    monkeypatch.setattr(factory, "_sdlc", stand_in)
    return ran


def test_the_factory_reads_the_register_through_sdlc_on_issues(tmp_path, monkeypatch) -> None:
    """558 R18: with `[register] backend = "issues"` on the base branch, the nit, bug and entry
    readers read `sdlc.py entries`, never the file; with the file backend, the file, asking
    `sdlc.py` nothing."""
    root = _host(tmp_path)
    folder = root / ".sdlc" / "work" / "009-x"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(f"## Approach\n\nNits taken in: {NIT}, {NIT_2}\n", "utf-8")
    ran = _sdlc_on_issues(monkeypatch)
    assert factory.named_nits(root, folder) == [NIT, NIT_2]
    assert "Reopened drafts vanish" in factory.entry_text(root, IDEA)
    assert ran == [], "the file backend asks sdlc.py nothing"
    (root / ".sdlc" / "config.toml").write_text(
        '[archive]\ntarget = "github"\n[register]\nbackend = "issues"\n', encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "issues")
    assert factory.named_nits(root, folder) == [NIT_2], "the file's nit isn't read"
    assert [b["title"] for b in factory.open_bugs(root)] == ["The drafts list crashes on GitHub"]
    assert "Read from the issues." in factory.entry_text(root, IDEA)
    assert factory.seeds_notes(root, [IDEA]) == [f"# Notes of {IDEA}\n"]
    assert {a[0] for a in ran} == {"config", "entries"}
    # `config` decides: a config that names the value but resolves to the file keeps the file.
    _sdlc_on_issues(monkeypatch, backend="file")
    assert factory.named_nits(root, folder) == [NIT, NIT_2]


# ---------------------------------------------------------------- 608: a mark that asks for a spike

MARK = (
    "- (needs a spike: try it on a phone) Does the drawer fit? Recommended, not decided: yes. "
    "It fits."
)
ASKED = "Does the drawer fit? Recommended, not decided: yes. It fits."
SPIKE_20 = "## From a spike, 2026-12-20\n\n> From a spike session.\n\nIt fits.\n"
SPIKE_21 = "## From a spike, 2026-12-21\n\nIt still fits.\n"
# Each text, the marks `spike_marks()` reads in it (question, settles, answered) and its findings.
MARK_SHAPES = {
    "plain": (MARK, [(ASKED, "try it on a phone", False)], []),
    "any case": ("- (Needs A Spike: run it) Is it fast?", [("Is it fast?", "run it", False)], []),
    "parentheses": (
        "- (needs a spike: time `run(x)` (twice)) Is it fast?",
        [("Is it fast?", "time `run(x)` (twice)", False)],
        [],
    ),
    "continued": (
        "- (needs a spike: run\n  it) Is it\n  fast enough?\nNot the bullet.",
        [("Is it fast enough?", "run it", False)],
        [],
    ),
    "star": ("* (needs a spike: run it) Is it fast?", [("Is it fast?", "run it", False)], []),
    "indented": ("  - (needs a spike: run it) Is it fast?", [("Is it fast?", "run it", False)], []),
    "unclosed": (
        "- (needs a spike: run it and see. Is it fast?",
        [("", "run it and see. Is it fast?", False)],
        [],
    ),
    "fenced": (f"```\n{MARK}\n```\n", [], []),
    "mid-line": ("- Is it fast? (needs a spike: run it)", [], []),
    "prose": ("This needs a spike: run it, then decide.", [], []),
    "answered": (
        f"# 1 — A\n\n## Still open\n{MARK}\n\n{SPIKE_20}",
        [(ASKED, "try it on a phone", True)],
        ["2026-12-20"],
    ),
    "two spikes": (
        f"{MARK}\n\n{SPIKE_20}\n{SPIKE_21}",
        [(ASKED, "try it on a phone", True)],
        ["2026-12-20", "2026-12-21"],
    ),
    "a fenced heading": (
        f"{MARK}\n\n```\n{SPIKE_20}```\n",
        [(ASKED, "try it on a phone", False)],
        [],
    ),
    "a spike before it": (
        f"# 1 — A\n\n{SPIKE_20}\n## Still open\n{MARK}\n",
        [(ASKED, "try it on a phone", False)],
        ["2026-12-20"],
    ),
    "another seed's spike": (
        f"# 1 — A\n\n{MARK}\n\n# 2 — B\n\n{SPIKE_21}",
        [(ASKED, "try it on a phone", False)],
        ["2026-12-21"],
    ),
}


@pytest.mark.portable
@pytest.mark.parametrize("shape", MARK_SHAPES)
def test_spike_marks_reads_the_shapes_a_model_writes(shape) -> None:
    """608 R3: the tag in any case, with parentheses of its own, continued, a `*` bullet, and
    unclosed (its rest all `settles`) is a mark; one fenced, mid-line or in prose isn't. A spike
    heading outside a fence after a mark, within the same `# ` seed, answers it, and each is a
    finding in order."""
    text, marks, findings = MARK_SHAPES[shape]
    read = factory.spike_marks(text)
    got = [(m["question"], m["settles"], m["answered"]) for m in read["marks"]]
    assert got == marks and read["findings"] == findings, read


def _fenced(text: str, holding: str) -> str:
    """The inside of the first fenced block in `text` that holds `holding`."""
    blocks = re.findall(r"^```[^\n]*\n(.*?)^```", text, re.S | re.M)
    return next(b for b in blocks if holding in b)


@pytest.mark.portable
def test_the_grilling_template_holds_one_spike_mark() -> None:
    """608 R2: the idea skill's grilling notes template holds exactly one marked line, which the
    reader finds unanswered, so the template and the reader can't change shape apart."""
    text = (ROOT / "skills" / "idea" / "SKILL.md").read_text(encoding="utf-8")
    template = _fenced(text, "## Still open")
    marks = factory.spike_marks(template)["marks"]
    assert len(marks) == 1 and marks[0]["answered"] is False, marks
    assert marks[0]["settles"] == "<what would settle it>"


def _spike_offer(seed: str, question: str = ASKED, settles: str = "try it on a phone") -> dict:
    return {"seed": seed, "question": question, "settles": settles,
            "command": f"/sdlc-factory:spike {seed}"}  # fmt: skip


@needs_uv
@pytest.mark.parametrize("case", ["marked", "none"])
def test_seed_lists_each_seeds_spike_marks(tmp_path, capsys, case) -> None:
    """608 R4: `seed` gives `spikes`, every mark in each seed's filed notes read one seed at a
    time, so a spike in the first seed's notes never answers the second's mark; with no mark,
    `spikes` is empty and nothing else changes."""
    root = _host(tmp_path)
    ids = [FILED, IDEA]
    if case == "marked":
        _file_notes(root, FILED, f"# {FILED} — Show kept drafts\n\n{SPIKE_20}")
        _file_notes(root, IDEA, f"# {IDEA} — Keep reopened drafts\n\n## Still open\n{MARK}\n")
    code, out = _run(capsys, factory.cmd_seed, root, ids, False, True)
    assert code == 0 and out["refusals"] == [], out
    want = [{"seed": IDEA, "question": ASKED, "settles": "try it on a phone", "answered": False}]
    assert out["spikes"] == (want if case == "marked" else []), out
    assert out["spike_offer"] == []
    assert (root / SEEDS / FILED / "entry.md").is_file()


@needs_uv
def test_seed_offers_a_spike_and_writes_nothing(tmp_path, capsys) -> None:
    """608 R5: an unanswered mark, no seed folder yet, no `--without-spike` and the register in
    its file: `seed` exits 0, no refusal, with `spike_offer` naming the question and the spike's
    command, and writes nothing, so the spike it names isn't refused for a seed folder."""
    root = _host(tmp_path)
    _file_notes(root, IDEA, f"# {IDEA} — Keep reopened drafts\n\n## Still open\n{MARK}\n")
    before, git = _tree(root), _git_state(root)
    code, out = _run(capsys, factory.cmd_seed, root, IDEA)
    assert code == 0 and out["refusals"] == [], out
    assert out["spike_offer"] == [_spike_offer(IDEA)], out
    assert out["spikes"] == [
        {"seed": IDEA, "question": ASKED, "settles": "try it on a phone", "answered": False}
    ]
    assert _tree(root) == before and _git_state(root) == git
    assert not (root / SEEDS / IDEA).exists()
    assert factory._spike_seed_why(root, IDEA) is None


@needs_uv
@pytest.mark.parametrize("case", ["without", "held", "answered"])
def test_seed_goes_on_past_a_mark(tmp_path, capsys, case) -> None:
    """608 R6: `--without-spike`, a lead's folder already holding the group, or every mark
    answered: `seed` prepares the folder as before, no offer, the marks still listed."""
    root = _host(tmp_path)
    notes = f"# {IDEA} — Keep reopened drafts\n\n## Still open\n{MARK}\n"
    _file_notes(root, IDEA, notes + (f"\n{SPIKE_20}" if case == "answered" else ""))
    if case == "held":
        code, out = _run(capsys, factory.cmd_seed, root, IDEA, False, True)
        assert code == 0, out
    code, out = _run(capsys, factory.cmd_seed, root, IDEA, False, case == "without")
    assert code == 0 and out["refusals"] == [] and out["spike_offer"] == [], out
    answered = case == "answered"
    assert out["spikes"] == [
        {"seed": IDEA, "question": ASKED, "settles": "try it on a phone", "answered": answered}
    ]
    assert (root / SEEDS / IDEA / "entry.md").is_file()
    assert (root / SEEDS / IDEA / "notes.md").is_file()


@needs_uv
def test_seed_on_issues_warns_rather_than_offers(tmp_path, capsys, monkeypatch) -> None:
    """608 R7: with the register on GitHub issues, where a spike can't run, an unanswered mark
    never stops `seed`: one warning names the seed and the question, and the folder is made."""
    root = _host(tmp_path)
    status = factory._sdlc(["status", "--json"], root)
    assert status[0] == 0, status
    notes = {IDEA: f"# {IDEA} — Keep reopened drafts\n\n## Still open\n{MARK}\n"}
    _sdlc_on_issues(monkeypatch, notes=notes, rest={"status": status})
    (root / ".sdlc" / "config.toml").write_text(
        '[archive]\ntarget = "github"\n[register]\nbackend = "issues"\n', encoding="utf-8"
    )
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "issues")
    code, out = _run(capsys, factory.cmd_seed, root, IDEA)
    assert code == 0 and out["refusals"] == [] and out["spike_offer"] == [], out
    assert [w for w in out["warnings"] if "spike" in w] == [
        f"{IDEA}'s design notes ask for a spike first ({ASKED}), but a spike can't run with the "
        "register on GitHub issues: the build goes on without it"
    ], out["warnings"]
    assert (root / SEEDS / IDEA / "entry.md").is_file()


# Three notes of one length, so the preview's line count is the same in each (608 R8).
SPIKE_NOTES = {
    "neither": "# N\n\n## Still open\n- Is it fast? Recommended, not decided: yes.\n\n## Tried\n",
    "findings": (
        "# N\n\n## Still open\n- Is it fast? Recommended, not decided: yes.\n\n"
        "## From a spike, 2026-12-20\n"
    ),
    "unanswered": (
        "# N\n\n## Still open\n- (needs a spike: run it) Is it fast? Recommended, not decided: "
        "yes.\n\n## Tried\n"
    ),
}


@needs_uv
def test_the_seed_question_names_what_the_notes_hold(tmp_path, capsys) -> None:
    """608 R8: `start` gives `spikes` from the seed folder's notes. Findings add a `⚠ ` line to
    the short form, a clause to `details` and the days to the preview's notes line; an unanswered
    mark adds a `⚠ ` line holding its question; with neither, nothing changes."""
    root, folder = _seeded(tmp_path, capsys, 1)
    got = {}
    for case, text in SPIKE_NOTES.items():
        _with_notes(folder, text)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0, out
        got[case] = out
    neither, found, unanswered = got["neither"], got["findings"], got["unanswered"]
    assert neither["spikes"] == {"findings": [], "unanswered": []}
    assert found["spikes"] == {"findings": ["2026-12-20"], "unanswered": []}
    assert unanswered["spikes"] == {
        "findings": [], "unanswered": [{"question": "Is it fast? Recommended, not decided: yes.",
                                        "settles": "run it"}],
    }  # fmt: skip
    line = (
        "\n⚠ The design notes shown above hold the findings of the spike of 2026-12-20: the "
        "spec-writer reads them."
    )
    assert line in found["question"]
    assert found["question"].replace(line, "") == neither["question"]
    clause = ", drawing on the findings of the spike of 2026-12-20 in its design notes"
    assert clause in found["details"]
    assert found["details"].replace(clause, "") == neither["details"]
    held = ", holding the findings of the spike of 2026-12-20"
    assert held in found["preview"]
    assert found["preview"].replace(held, "") == neither["preview"]
    asked = (
        "\n⚠ The design notes ask for a spike first (Is it fast? Recommended, not decided: "
        "yes.): the build goes on without it."
    )
    assert asked in unanswered["question"]
    assert unanswered["question"].replace(asked, "") == neither["question"]
    assert unanswered["details"] == neither["details"]
    assert unanswered["preview"] == neither["preview"]
    assert "spike" not in neither["question"] + neither["details"] + neither["preview"]


# ---------------------------------------------------------------- 846: a draft's gone seeds


def _draft_folder(home: Path, lead: str, ids: list[str]) -> Path:
    """Seed folder `lead` whose `entry.md` holds `ids`, in order."""
    folder = home / SEEDS / lead
    folder.mkdir(parents=True)
    text = "".join(f"## [{i}] [idea] Entry {i}\n\nText.\n\n" for i in ids)
    (folder / "entry.md").write_text(text, encoding="utf-8", newline="\n")
    return folder


@pytest.mark.portable
def test_a_drafts_gone_seeds_follow_the_registers_standing(tmp_path) -> None:
    """846 R10: given the register's standing, a draft says which of its ids have gone (left the
    register, or taken by an open change), holds the rest, holds nothing once its lead has gone,
    and is left out once all have; with no standing every draft is kept as it was."""
    records = sdlc.run_records
    _draft_folder(tmp_path, "2026-01-01-1", ["2026-01-01-1", "2026-01-01-2"])  # all retired
    _draft_folder(tmp_path, "2026-01-02-1", ["2026-01-02-1", "2026-01-02-2"])  # lead retired
    _draft_folder(tmp_path, "2026-01-03-1", ["2026-01-03-1", "2026-01-03-2"])  # member retired
    _draft_folder(tmp_path, "2026-01-04-1", ["2026-01-04-1", "2026-01-04-2"])  # member taken
    standing = {"2026-01-02-2": None, "2026-01-03-1": None, "2026-01-04-1": None,
                "2026-01-04-2": "009-keep-drafts"}  # fmt: skip
    cards = {c["seed"]: c for c in records.seed_drafts(tmp_path, 0.0, standing)}
    assert set(cards) == {"2026-01-02-1", "2026-01-03-1", "2026-01-04-1"}, "all retired: no card"
    assert (cards["2026-01-02-1"]["holds"], cards["2026-01-02-1"]["gone"]) == (
        [], [{"id": "2026-01-02-1", "by": None}],
    ), "a retired lead holds nothing"  # fmt: skip
    assert (cards["2026-01-03-1"]["holds"], cards["2026-01-03-1"]["gone"]) == (
        ["2026-01-03-1"], [{"id": "2026-01-03-2", "by": None}],
    )  # fmt: skip
    assert (cards["2026-01-04-1"]["holds"], cards["2026-01-04-1"]["gone"]) == (
        ["2026-01-04-1"], [{"id": "2026-01-04-2", "by": "009-keep-drafts"}],
    )  # fmt: skip
    unread = records.seed_drafts(tmp_path, 0.0)
    assert len(unread) == 4, "no standing: every draft kept"
    assert all(c["gone"] == [] and c["holds"] == c["ids"] for c in unread), unread


def _retire(root: Path, ident: str) -> None:
    """Entry `ident` removed from the register, as close's retirement leaves it."""
    path = root / ".sdlc" / "work" / "inbox.md"
    text = path.read_text(encoding="utf-8")
    text = re.sub(rf"## \[{re.escape(ident)}\].*?(?=^## \[|\Z)", "", text, flags=re.S | re.M)
    path.write_text(text, encoding="utf-8", newline="\n")
    _git(root, "commit", "-qam", f"Retire {ident}")


@needs_uv
def test_a_retired_lead_holds_no_seed_of_its_draft(tmp_path, capsys, monkeypatch) -> None:
    """846 R11, R12: once a draft's lead leaves the register, a seed still open in it is no longer
    `held by` the draft in status, and `seed` takes it, its folder in nobody's way; `status
    --json`'s `drafts` says the lead holds nothing and has gone."""
    root = _host(tmp_path)
    code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED])
    assert code == 0, out
    assert _status_commands(root, monkeypatch)[FILED] == f"held by seed {IDEA}'s draft"
    _retire(root, IDEA)
    commands = _status_commands(root, monkeypatch)
    assert commands[FILED] == f"/sdlc-factory:build {FILED}", commands
    with monkeypatch.context() as scoped:
        scoped.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
        found = sdlc.next_up(root, sdlc.load_config(root)[0], [], date.today())
    assert found["drafts"] == {IDEA: {"holds": [], "gone": [{"id": IDEA, "by": None}]}}, found
    code, out = _run(capsys, factory.cmd_seed, root, [FILED])
    assert code == 0 and out["refusals"] == [], out


@needs_uv
def test_a_lone_lead_names_only_its_drafts_open_seeds(tmp_path, capsys, monkeypatch) -> None:
    """846 R11, R12, R13: a lead whose draft's other seed retired names build for itself alone,
    which `seed` takes, rewriting its `entry.md` to the ids given; and once every seed of a draft
    has left the register its folder is still there, until `--discard` removes it."""
    root = _host(tmp_path)
    code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED])
    assert code == 0, out
    _retire(root, FILED)
    commands = _status_commands(root, monkeypatch)
    assert commands[IDEA] == f"/sdlc-factory:build {IDEA}", commands
    code, out = _run(capsys, factory.cmd_seed, root, [IDEA])
    assert code == 0 and out["refusals"] == [], out
    folder = root / SEEDS / IDEA
    assert factory.seed_ids(folder) == [IDEA]
    _retire(root, IDEA)
    assert folder.is_dir(), "no reading or retirement removes a seed folder"
    assert IDEA not in {d["seed"] for d in sdlc.run_records.seed_drafts(root, 0.0, {})}
    assert folder.is_dir(), "a reading of a draft whose seeds have all gone removes nothing"
    code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
    assert code == 0 and out["discarded"] is True and not folder.exists(), out


@needs_uv
def test_a_seed_an_open_change_takes_leaves_its_draft(tmp_path, capsys, monkeypatch) -> None:
    """846 R11, R12: a draft's member an open change takes counts as gone: the lead names build for
    itself alone, as `seed` takes it, and `status --json`'s `drafts` names the change; an `sdlc`
    that gives no `drafts` leaves `seed` its old rule, the member still the folder's."""
    root = _host(tmp_path)
    code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED])
    assert code == 0, out
    folder = root / ".sdlc" / "work" / "009-show-kept"
    folder.mkdir(parents=True)
    intent = (
        f"---\nid: 009\nslug: show-kept\ntier: 1\nstage: build\nidea: [{FILED}]\n---\n\n"
        "# 009 — Show kept drafts\n"
    )
    (folder / "intent.md").write_text(intent, encoding="utf-8", newline="\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "009")
    with monkeypatch.context() as scoped:
        scoped.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
        holding = sdlc.analyze(root)["holding"]
        found = sdlc.next_up(root, sdlc.load_config(root)[0], holding, date.today())
    command = {i["id"]: i["command"] for i in found["items"]}[IDEA]
    assert command == f"/sdlc-factory:build {IDEA}", command
    assert found["drafts"][IDEA] == {
        "holds": [IDEA], "gone": [{"id": FILED, "by": "009-show-kept"}],
    }, found["drafts"]  # fmt: skip
    old = factory._other_folders(root, FILED, [FILED], None)
    assert old and f"seed {IDEA}'s folder" in old[0], old
    assert factory._other_folders(root, FILED, [FILED], found["drafts"]) == []
    code, out = _run(capsys, factory.cmd_seed, root, [IDEA])
    assert code == 0 and out["refusals"] == [], out
