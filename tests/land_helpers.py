"""What the landing's test files share: `factory.py` and `sdlc.py` loaded by path, once for the
family, the scratch host and its ready changes, and the replies a landing's agents give. A helper
one file alone uses lives in that file. Imported by name, never copied.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import intents
from factory_helpers import ROOT, _folder, _load, _recorded, said_calls
from train_driver import ask_first

factory = _load("factory_landing", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
sdlc = _load("sdlc_for_landing", ROOT / "scripts" / "sdlc.py")
# The reviewers a round of these changes expects: the full depth, and the docs reviewer, which a
# diff touching README.md, a path outside tests/, calls in (227).
REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    code = fn(*args, **kwargs)
    return code, json.loads(capsys.readouterr().out)


def _plugin(root: Path, name: str, version: str) -> None:
    (root / ".claude-plugin").mkdir(parents=True)
    (root / ".claude-plugin" / "plugin.json").write_text(
        json.dumps({"name": name, "version": version}), encoding="utf-8"
    )


def _repo(tmp_path: Path) -> Path:
    root = tmp_path / "host"
    root.mkdir()
    (root / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8", newline="\n")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8", newline="\n")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _ready(
    root: Path, slug: str, first_line: str, impact: str = "minor", reviewed: bool = True
) -> Path:
    """A change made by `sdlc.py new`, built (its README's first line), at `stage: test` with the
    approver's READY and its proposed impact, as a factory run leaves one: with `reviewed`, one
    build round, snapshotted, that every reviewer at the full depth passed."""
    code, _, said = factory._sdlc(["new", slug, "--tier", "1", "--worktree"], root)
    assert code == 0, said
    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    folder = tree / ".sdlc" / "work" / tree.name
    intent = intents.write(folder / "intent.md")
    intent.write_text(
        intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test"), encoding="utf-8"
    )
    (folder / "decision.md").write_text(
        f"DECISION: READY\n\nIt does what it says.\n\n- IMPACT: {impact} — a test change\n",
        encoding="utf-8",
    )
    (tree / "README.md").write_text(f"{first_line}\ntwo\nthree\n", encoding="utf-8")
    if reviewed:
        (folder / "build").mkdir()
        (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
        hashes = factory._tree_hashes(tree, "main")
        factory.snapshot_path(folder, 1).write_text(
            "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
        )
        (folder / "reviews" / "round-1").mkdir(parents=True)
        for role in REVIEWED:
            (folder / "reviews" / "round-1" / f"{role}.md").write_text(
                _verdict(role), encoding="utf-8"
            )
            _recorded(folder / "reviews" / "round-1" / f"{role}.md")
    return tree


CHECKS = "# Checks\n\n> Acceptance checks.\n\n## It runs\n\n```sh\ntrue\n```\n"


def _resnap(tree: Path) -> None:
    """Build round 1's snapshot taken again, as the build left the tree: the files it wrote are
    the ones the landing adds (246)."""
    hashes = factory._tree_hashes(tree, "main")
    factory.snapshot_path(_folder(tree), 1).write_text(
        "".join(f"{digest}  {p}\n" for p, digest in hashes.items()), encoding="utf-8"
    )


def _held(tree: Path) -> Path:
    """134: a root whose register is the change's `entries.md`, so `sdlc.py`'s own readers read
    what the landing holds for close to file."""
    held = tree.parent / f"{tree.name}-held"
    (held / ".sdlc" / "work").mkdir(parents=True, exist_ok=True)
    source = _folder(tree) / factory.landing.ENTRIES
    text = source.read_text(encoding="utf-8") if source.is_file() else ""
    (held / ".sdlc" / "work" / "inbox.md").write_text(text, encoding="utf-8")
    return held


def _config(root: Path, text: str) -> None:
    """The base branch's `.sdlc/config.toml`, committed on main before any change is made."""
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "config")


def _with_cases(monkeypatch, scope: list[str]) -> None:
    """`sdlc.py` as it is, but for `preflight`, which says the diff reaches skills' cases: a
    scratch repo has none (`_cases_report()` is `available: false` outside this plugin's repo)."""
    real = factory._sdlc

    def fake(args: list[str], cwd: Path, **kw):
        code, data, out = real(args, cwd, **kw)
        if args[0] == "preflight" and data is not None:
            data["cases"] = {"available": True, "scope": scope}
        return code, data, out

    monkeypatch.setattr(factory, "_sdlc", fake)


SETTLED_LEDGER = (
    "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50? Going with 50.\n"
    "  - OPTION: 50 — one screen; a second page past it\n"
    "  - OPTION: 100 — fewer pages; a slower first paint\n"
    "- [x] D2 (code round 1, default): Log the draft id? → settled by the approver: "
    "spec R4 forbids it\n"
)


def _entry(name: str, **parts) -> dict:
    empty = {"checks": [], "cases": {}, "undone": [], "assumed": [], "recover": [], "nits": []}
    return {"change": name, **empty, **parts}


LAND_SKILL = ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md"


def _hook(root: Path, says: str | None) -> None:
    """A `commit-msg` hook in the scratch repo, shared by its worktrees, that prints `says` and
    refuses every commit; None removes it."""
    hook = Path(_git(root, "rev-parse", "--git-common-dir"))
    hook = (hook if hook.is_absolute() else root / hook) / "hooks" / "commit-msg"
    if says is None:
        hook.unlink()
        return
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text(f"#!/bin/sh\necho '{says}' >&2\nexit 1\n", encoding="utf-8")
    hook.chmod(0o755)


REGISTER = """# Ideas

> The register.

## [2026-11-17-1] [nit] A nit no change names

Paths: README.md

## [2026-11-17-11] [nit] A nit the change takes in

Paths: README.md

## [2026-11-17-2] [nit] A nit the Problem only cites

Paths: README.md

## [2026-11-17-12] [idea] An idea that stays
"""


def _gated(tmp_path: Path) -> Path:
    """A scratch repo whose base branch names a check, `true`."""
    root = _repo(tmp_path)
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a gate")
    return root


def _verdict(role: str, verdict: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    lines = [f"VERDICT: {verdict}", *(f"- CHANGE: {c}" for c in changes)]
    evidence = (
        "\n## Evidence\n$ true\nexit: 0\n" if role in factory.evidence.RUNS_THE_CHANGE else ""
    )
    return "\n".join(lines) + "\n" + evidence


def _named(name: str, command: str, why: str = "") -> str:
    """A `checks.md` section, `why` its prose."""
    return f"## {name}\n\n{why}\n\n```sh\n{command}\n```\n"


def _forge(path: Path, head: str, build: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        f"{head}: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: {build}\nExit: 0\n",
        encoding="utf-8",
        newline="\n",
    )


PRE = "pre-existing: README.md:2: the second line says two, and nothing reads it"
BUG = f"- UNDONE: {PRE} → bug: med: README.md, docs/a.md: The second line is never read\n"


NIT_NOTE = "The drafts list's comment still names the old flag"
NIT_LINE = f"- UNDONE: {NIT_NOTE} → nit: README.md, docs/a.md: Say what the flag is {{docs S med}}"

TERSE = "README.md:1: terse wording. Say what it is {docs S med}"


def _nit(folder: Path, role: str, *nits: str) -> None:
    """Add `- NIT:` lines to the build round's `role` review."""
    path = folder / "reviews" / "round-1" / f"{role}.md"
    path.write_text(path.read_text() + "".join(f"- NIT: {n}\n" for n in nits))


def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
    """Begin a train over `trees`' changes, unless one is under way, by the person once the
    question is asked (`train_driver.ask_first()`, 764)."""
    if factory.read_train(root) is not None:
        return
    if by == "person":
        ask_first(factory, root, capsys, [t.name for t in trees])
    code, out = _run(capsys, factory.train.cmd_train, root, begin=[t.name for t in trees], by=by)
    assert code == 0 and out["state"] == "begun", out


def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    """The change landed and stacked on the base through a train of one, as the skill does it:
    `land --by` (committed), then the stack the reading names. Returns the stack's output, state
    `stacked` with its round when the base moved, else the reading, `next: close`."""
    num = tree.name.split("-")[0]
    code, out = _run(capsys, factory.landing.cmd_land, tree, num, by)
    assert (code, out["state"]) == (0, "committed"), out
    _train(root, capsys, [tree], by)
    code, reading = _run(capsys, factory.train.cmd_train, root)
    if reading["next"] != "stack":
        return reading
    code, out = _run(capsys, factory.train.cmd_resolve, tree, num, False, onto=reading["onto"])
    assert code == 0, out
    return out


OWN = """# Ideas

> The register.

## [2026-11-17-5] [nit] A nit the change takes in

Paths: README.md

## [2026-11-17-6] [idea] The change's own seed

Raised 2026-11-17.

## [2026-11-17-7] [bug] A bug the change fixes

Severity: minor

## [2026-11-17-8] [nit] A nit no change names

Paths: README.md
"""


def _resolving(tmp_path: Path, capsys, edit: tuple[str, str]) -> tuple[Path, Path]:
    """A change landed before 134 over a register that names its seed, the bug it fixes and a nit
    it takes in, its commit deleting them, its rebase left conflicted in the register by the base
    branch's `edit` to it, and the builder's resolution: the base branch's register, everything
    the landing deleted kept."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    register = root / ".sdlc" / "work" / "inbox.md"
    register.write_text(OWN, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a register")
    tree = _ready(root, "own", "own's one")
    intent = _folder(tree) / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("idea:", "idea: 2026-11-17-6", 1)
    text = text.replace("---\n", "---\nfixes: [2026-11-17-7]\n", 1)
    intent.write_text(text + "\nNits taken in: 2026-11-17-5.\n", encoding="utf-8")
    assert factory.run_records.frontmatter(text).get("idea") == "2026-11-17-6", text
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    # A branch landed before 134, whose commit deleted what it took from the register itself.
    factory.train.drop_entries(tree, ["2026-11-17-5", "2026-11-17-6", "2026-11-17-7"])
    _git(tree, "commit", "-q", "--amend", "-a", "--no-edit")
    landed = _git(tree, "show", "HEAD:.sdlc/work/inbox.md")
    assert "2026-11-17-6" not in landed and "2026-11-17-5" not in landed, landed
    register.write_text(OWN.replace(*edit), encoding="utf-8")
    _git(root, "commit", "-q", "-am", "main edits the register")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    (_folder(tree) / "reviews" / "land-1").mkdir(parents=True)
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto="main")
    assert out["state"] == "conflict" and ".sdlc/work/inbox.md" in out["conflicted"], out
    (tree / ".sdlc" / "work" / "inbox.md").write_text(OWN.replace(*edit), encoding="utf-8")
    return root, tree


def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:
    """A ready change whose landing stacked it onto a base branch that moved, through a train of
    one: round `land-1` open, its behaviour check to run (and the gate first, when `config` names
    one)."""
    root = _repo(tmp_path)
    if config:
        _config(root, config)
    tree = _ready(root, "mended", "mended's one")
    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "elsewhere.txt")
    _git(root, "commit", "-q", "-m", "main moves on")
    out = _stack(root, tree, capsys)
    assert (out["state"], out["round"]) == ("stacked", 1), out
    return root, tree


def _replies(
    monkeypatch, reply: str, figures: dict | None = None, ran: str | None = None
) -> list[list[str]]:
    """A stand-in for `claude -p` that replies `reply`, reporting `figures`, its session's stream
    the calls `ran` says it ran (`reply`'s own when None, `said_calls()`); the argv of each call,
    in order."""
    calls: list[list[str]] = []

    def fake(argv: list[str], cwd: Path):
        calls.append(argv)
        return 0, [reply], None, figures, said_calls(reply if ran is None else ran)

    monkeypatch.setattr(factory, "_claude", fake)
    return calls


def _move(root: Path, n: int) -> None:
    """The base branch moves on, touching nothing a change does: another session's landing."""
    (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", f"elsewhere-{n}.txt")
    _git(root, "commit", "-q", "-m", f"main moves on, {n}")


def _pass_behaviour(folder: Path, n: int) -> None:
    (folder / "reviews" / f"land-{n}" / "behaviour.md").write_text(
        _verdict("behaviour"), encoding="utf-8"
    )
    _recorded(folder / "reviews" / f"land-{n}" / "behaviour.md")


def _land_step(folder: Path) -> dict | None:
    path = folder / factory.run_records.LAND_STEP
    return (
        factory.run_records.read_land_step(path.read_text(encoding="utf-8"))
        if path.is_file()
        else None
    )


def _sets(tree: Path, text: str) -> None:
    """The change's own `.sdlc/config.toml`, uncommitted as at `stage: test`, and its last review
    round's snapshot taken again, so the edit is no `unreviewed` signal."""
    (tree / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
    _resnap(tree)
