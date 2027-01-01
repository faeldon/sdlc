"""What the factory's test files share: `factory.py` and `sdlc.py` loaded by path, once, and the
scratch change, its reviews and its rounds that each test builds. Imported by name, as
`train_driver.py` is, never copied.
"""

from __future__ import annotations

import importlib.util
import json
import shlex
import shutil
import subprocess
from pathlib import Path

import in_process
import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
sdlc = _load("sdlc_for_factory", ROOT / "scripts" / "sdlc.py")

NAME = "008-reopen-drafts"
INTENT = """\
---
id: 008
slug: reopen-drafts
tier: {tier}
impact: minor
stage: {stage}
created: 2026-10-01
updated: 2026-10-02
idea:
origin: self
---

# 008 — Reopen saved drafts

## Problem

Real prose, not a template.

## Outcome

A reopened draft is there.

## Approach

Keep it.
"""


def _git(root: Path, *args: str) -> str:
    out = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
    )
    return out.stdout.strip()


def _folder(tree: Path) -> Path:
    return tree / ".sdlc" / "work" / tree.name


def slug_holding(monkeypatch, *words: str) -> Path:
    """Run the factory as if from a worktree whose slug holds `words` (443): a builder's prompt
    names `factory.FACTORY_SCRIPT` by its path (`check_line()`), so a test asserting one of the
    words absent from a prompt passes here only if it reads the prompt `unpathed()`. The path."""
    slug = "-".join(sdlc.slugify(w) for w in words)
    script = Path("/clone/.claude/worktrees", f"999-{slug}", "plugins/factory/scripts/factory.py")
    monkeypatch.setattr(factory, "FACTORY_SCRIPT", script)
    return script


def unpathed(prompt: str) -> str:
    """`prompt` with the factory script's path, as `check_line()` quotes it, made `<factory.py>`:
    the prompt's own words, none from the worktree's name (443)."""
    return prompt.replace(shlex.quote(factory.FACTORY_SCRIPT.as_posix()), "<factory.py>")


def git_calls(monkeypatch, children: bool = False) -> list[tuple[str, ...]]:
    """Every git subprocess started from now on, in this process, as its argv after `git` (the
    `-C` root first, as the factory passes it): `subprocess.run` wrapped where `factory.py` and
    `landing.py` reach it, each call still run. A test slices the list to count one stretch.
    A call made inside an in-process `sdlc.py` call or loop step (`in_process.inside()`) is left
    out, as the child process it stands in for was never seen (349 R8); with `children`, it is
    counted too, every git process the stretch starts (385 R11)."""
    calls: list[tuple[str, ...]] = []
    real = subprocess.run

    def run(argv, *args, **kwargs):
        mine = children or not in_process.inside()
        if mine and isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
            calls.append(tuple(str(a) for a in argv[1:]))
        return real(argv, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", run)
    return calls


def session_through_run(monkeypatch) -> None:
    """Run `_claude()`'s session through `subprocess.run` (629), with the arguments it was given
    before the stop's poll, so a test standing in `subprocess.run` for `claude` still meets it;
    a `TimeoutExpired` it raises reads as the session's timeout."""

    def session(argv, cwd, share, told):
        env = {**factory.child_env(share), **told}
        try:
            done = factory.subprocess.run(
                argv, cwd=cwd, capture_output=True, encoding="utf-8", errors="replace",
                stdin=subprocess.DEVNULL, timeout=factory.run_records.AGENT_TIMEOUT, env=env,
            )  # fmt: skip
        except subprocess.TimeoutExpired:
            return None, "timeout"
        return done, None

    monkeypatch.setattr(factory, "_session", session)


def _change(
    tmp_path: Path,
    tier: int = 2,
    stage: str = "design",
    branch: str = NAME,
    config: str | None = None,
) -> Path:
    root = tmp_path / "repo"
    root.mkdir(parents=True)
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    if config is not None:
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    _git(root, "checkout", "-q", "-b", branch)
    folder = root / ".sdlc" / "work" / NAME
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(INTENT.format(tier=tier, stage=stage), encoding="utf-8")
    # Each as its writer leaves it, so the output checks (428) pass: a spec holds a requirement.
    (folder / "spec.md").write_text(
        "# 008 — spec.md\n\nWritten.\n\n## Requirements\n\nR1. It holds.\n", encoding="utf-8"
    )
    (folder / "plan.md").write_text("# 008 — plan.md\n\nWritten.\n", encoding="utf-8")
    return root


def _run(capsys, fn, *args) -> tuple[int, dict]:
    code = fn(*args)
    return code, json.loads(capsys.readouterr().out)


def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    folder.mkdir(parents=True, exist_ok=True)
    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    tail = EVIDENCE if role == "behaviour" else ""
    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    (folder / f"{role}.md").write_text(text, encoding="utf-8")
    if role == "behaviour":
        _recorded(folder / f"{role}.md")


# What a builder report and a behaviour check end with: each command it cites, on a `$ ` line.
# The output and `exit:` after it are a reply's old form, never read (evidence.py, 244): the
# verdict comes from the session's own record, which `_recorded()` writes.
EVIDENCE = "\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n"
FULL = ["code", "security", "test", "behaviour"]


def _build_report(root: Path, n: int, *lines: str) -> None:
    folder = root / ".sdlc" / "work" / NAME / "build"
    folder.mkdir(parents=True, exist_ok=True)
    text = "Built slice 1.\n" + "".join(lines) + EVIDENCE
    (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
    _recorded(folder / f"round-{n}.md")


def said_calls(text: str) -> list[dict]:
    """The calls a reply's `## Evidence` says its session ran: each `$ ` line, exiting 0 unless an
    `exit:` line typed after it says otherwise. The code never reads that line (evidence.py, 244);
    here it only lets a stand-in reply say what its session ran. What a test's stand-in session
    ran, given to `agent` as its stream's calls or written as the reply's record (`_recorded()`)."""
    lines = text.splitlines()
    if "## Evidence" not in [line.strip() for line in lines]:
        return []
    calls: list[dict] = []
    for line in lines[[line.strip() for line in lines].index("## Evidence") + 1 :]:
        if line.lstrip().startswith("$ "):
            calls.append({"command": line.strip()[2:], "exit": 0, "why": None, "output": ""})
        elif calls and (m := factory.evidence.EXIT_RE.match(line)):
            calls[-1]["exit"] = int(m.group(1))
    return calls


def _recorded(reply: Path, text: str | None = None) -> None:
    """A vouched evidence record for the reply at `reply`, in a change's folder, written by
    `write_evidence_record()` from the calls the reply says it ran (`said_calls()`), as `agent`
    writes one from a real session: a reply filed by hand is judged on its record, since 280
    judges no reply without one. A reply that owes no record is left as it is."""
    folder = next(p for p in reply.parents if p.parent.name == "work")
    record = factory.evidence.evidence_record(folder, reply)
    if record is None:
        return
    root = folder.parents[2]
    if record.is_file():
        record.unlink()
    text = reply.read_text(encoding="utf-8") if text is None else text
    factory.evidence.write_evidence_record(root, folder, reply, "s-test", "build", said_calls(text))


def _verified(root: Path, n: int, kept: list[str] = (), dropped: list[str] = ()) -> None:
    """The arbiter's answer for round `n`: each `role: change` kept, or dropped with a reason."""
    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    folder.mkdir(parents=True, exist_ok=True)
    lines = [f"- KEPT: {k}\n" for k in kept] + [
        f"- DROPPED: {d} — not in the code\n" for d in dropped
    ]
    (folder / "verified.md").write_text("".join(lines), encoding="utf-8")


def _round(root: Path, n: int, **verdicts: str) -> None:
    """Review round `n`, as the loop makes one: after the builder's report for that round."""
    if not (root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md").exists():
        _build_report(root, n)
    for role in FULL:
        verdict = verdicts.get(role, "PASS")
        changes = (f"{role} fix {n}",) if verdict == "CHANGES" else ()
        _review(root, n, role, f"VERDICT: {verdict}", *changes)


# ---------------------------------------------------------------- start


def _main_moves(root: Path, *names: str) -> None:
    """A commit on `main` for each name, adding that file, then back on the change's branch."""
    _git(root, "checkout", "-q", "main")
    for name in names:
        (root / name).write_text(f"{name}\n", encoding="utf-8")
        _git(root, "add", name)
        _git(root, "commit", "-q", "-m", f"main adds {name}")
    _git(root, "checkout", "-q", NAME)


# ---------------------------------------------------------------- verdicts and the loop


def _verdicts(root, capsys, head=None) -> dict:
    return _run(capsys, factory.cmd_verdicts, root, "008", head)[1]


# ---------------------------------------------------------------- the stop record (085)


def _record(root, capsys, head: str) -> tuple[int, dict]:
    return _run(capsys, factory.cmd_verdicts, root, "008", head, True)


def _head(root: Path) -> str:
    return _git(root, "rev-parse", "--short", "HEAD")


# ---------------------------------------------------------------- depth set by risk


LISTED = '[review]\nsensitive = ["src/secret/"]\n'


def _touch(root: Path, path: str) -> None:
    (root / path).parent.mkdir(parents=True, exist_ok=True)
    (root / path).write_text("x\n")


def _report(root: Path, n: int, text: str) -> None:
    """A builder report written as-is, evidence or not."""
    folder = root / ".sdlc" / "work" / NAME / "build"
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"round-{n}.md").write_text(text, encoding="utf-8")


# ---------------------------------------------------------------- the supervisor


def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    """A main checkout on `main`, and change 008's own worktree beside it, its folder committed on
    its branch: where the supervisor, a session in the main checkout, finds it."""
    root = _change(tmp_path, stage=stage)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "008's folder")
    _git(root, "checkout", "-q", "main")
    tree = tmp_path / "wt-008"
    _git(root, "worktree", "add", "-q", str(tree), NAME)
    return root, tree


# ---------------------------------------------------------------- the [ui] table and its reviewers


def _on_main(root: Path, factory_toml: str) -> None:
    """Commit `factory_toml` as the base branch's `.sdlc/factory.toml`, back on the change after."""
    _git(root, "checkout", "-q", "main")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text(factory_toml, encoding="utf-8")
    _git(root, "add", ".sdlc/factory.toml")
    _git(root, "commit", "-q", "-m", "factory")
    _git(root, "checkout", "-q", NAME)


def _on_base(root: Path, factory_toml: str) -> None:
    """`factory_toml` committed on the base branch too (`_on_main()`), where `reviewers`, `[light]`
    (569 D8), `[models]` and the rest of what shapes a run are read from, and left in the change's
    checkout as it was, its untracked copy there first set aside so the checkout can move."""
    config = root / ".sdlc" / "factory.toml"
    config.unlink(missing_ok=True)
    _on_main(root, factory_toml)
    config.write_text(factory_toml, encoding="utf-8")


# ---------------------------------------------------------------- the gate


def _gate_config(root: Path, command: str, extra: str = "") -> None:
    """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,
    whose own checkout then has no config of its own."""
    _git(root, "checkout", "-q", "main")
    (root / ".sdlc").mkdir(exist_ok=True)
    text = f"[commands]\ncheck = {json.dumps(command)}\n{extra}"
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    _git(root, "add", ".sdlc/config.toml")
    _git(root, "commit", "-q", "-m", "gate")
    _git(root, "checkout", "-q", NAME)


def _gate(root, capsys) -> tuple[int, dict]:
    return _run(capsys, factory.cmd_gate, root, "008")


def _fixed(root: Path, n: int = 1) -> None:
    """What a fix does to the round's report: added to, so a red attempt's `build_hash()`, which
    takes the report in, no longer matches and the fix is gated again with no code edit (644)."""
    report = root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md"
    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")


# ---------------------------------------------------------------- the step record (088)


def _step(root: Path) -> Path:
    return root / ".sdlc" / "work" / NAME / factory.run_records.STEP


def _fields(root: Path) -> dict:
    return factory.run_records.read_step(_step(root).read_text(encoding="utf-8"))


# ---------------------------------------------------------------- an escalated change sent back


RECONSIDERED = (
    "DECISION: ESCALATE\n\nThe export kept failing review.\n\n"
    "## Reconsider the approach\n\nSplit the writer from the format.\nThen build the CSV first.\n\n"
    "## Notes\n\nNothing else.\n"
)


def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    """A run whose rounds ran out with a change kept every round, escalated by the approver."""
    for n in range(1, rounds + 1):
        _round(root, n, code="CHANGES")
        _verified(root, n, kept=[f"code: code fix {n}"])
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").write_text(decision, encoding="utf-8")
    return folder


def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    return _run(capsys, factory.cmd_restart, root, "008", words)


# ---------------------------------------------------------------- a build starts current (101)


needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")


def _commit_on_main(root: Path, name: str, text: str) -> None:
    (root / name).write_text(text, encoding="utf-8")
    _git(root, "add", name)
    _git(root, "commit", "-q", "-m", f"main changes {name}")


def _files(folder: Path) -> dict[str, bytes]:
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
            if p.is_file()}  # fmt: skip


# ---------------------------------------------------------------- gates share the machine (101)


FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"


# ---------------------------------------------------------------- a run upgraded to Tier 2 (112)


UPGRADE_Q = (
    "Upgrade to Tier 2? Drafts need a retention policy. Options: upgrade to Tier 2; stay Tier 1"
)
UPGRADE_LINE = (
    f"- [x] D1 (builder round 1, blocking): {UPGRADE_Q} → decided: "
    "Upgrade to Tier 2: keep 30 days\n"
)


def _tier1_run(
    tmp_path: Path, ledger: str | None = UPGRADE_LINE, config: str | None = None
) -> tuple[Path, Path]:
    """A Tier 1 run at `stage: build` whose builder raised an upgrade in round 1, unreviewed, and
    the person's answer in the ledger: (root, folder). No spec.md or plan.md, as `new` left it."""
    root = _change(tmp_path, 1, "build", config=config)
    folder = root / ".sdlc" / "work" / NAME
    for name in ("spec.md", "plan.md"):
        (folder / name).unlink()
    _build_report(root, 1, f"- DECISION: [blocking] {UPGRADE_Q}\n")
    if ledger is not None:
        (folder / "decisions.md").write_text(f"# Decisions\n\n{ledger}", encoding="utf-8")
    return root, folder


def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    """What `factory.py upgrade` leaves, written by hand for the tests that don't run `sdlc.py`."""
    (folder / "build" / f"round-{n}.upgraded.md").write_text("UPGRADED: D1\n", encoding="utf-8")
    intent = folder / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("tier: 1", "tier: 2")
    intent.write_text(text.replace("stage: build", "stage: plan"), encoding="utf-8")
    spec = (ROOT / "templates" / "spec.md").read_text(encoding="utf-8")
    (folder / "spec.md").write_text(spec, encoding="utf-8")
    plan = (ROOT / "templates" / "plan.md").read_text(encoding="utf-8")
    (folder / "plan.md").write_text(plan, encoding="utf-8")


# The readings each platform gives, and what each says (237 R6): True for pressure, False for
# none, None for no reading. `tests/test_factory_gate.py` reads the factory's from it,
# `tests/test_hand_gate.py` holds sdlc's copy to it.
PSI = "some avg10={} avg60=0.00 avg300=0.00 total=1\nfull avg10=0.00 avg60=0.00 total=0\n"
MEMINFO = "MemTotal:       {} kB\nMemFree:          1000 kB\nMemAvailable:   {} kB\n"
PRESSURE_SAMPLES = [
    ("darwin", "1\n", False),
    ("darwin", "2\n", True),
    ("darwin", "4\n", True),
    ("darwin", "0\n", False),
    ("darwin", "", None),
    ("darwin", "sysctl: unknown oid\n", None),
    ("linux-psi", PSI.format("0.00"), False),
    ("linux-psi", PSI.format("9.99"), False),
    ("linux-psi", PSI.format("10.00"), True),
    ("linux-psi", PSI.format("63.20"), True),
    ("linux-psi", "full avg10=80.00 avg60=0.00 avg300=0.00 total=0\n", None),
    ("linux-psi", "some avg10=lots\n", None),
    ("linux-psi", "", None),
    ("linux-meminfo", MEMINFO.format(16000000, 8000000), False),
    ("linux-meminfo", MEMINFO.format(16000000, 1600000), False),
    ("linux-meminfo", MEMINFO.format(16000000, 1599999), True),
    ("linux-meminfo", MEMINFO.format(16000000, 10), True),
    ("linux-meminfo", "MemTotal:       16000000 kB\nMemFree:  10 kB\n", None),
    ("linux-meminfo", MEMINFO.format(0, 0), None),
    ("linux-meminfo", "garbage", None),
    ("linux-meminfo", "", None),
    ("win32", "42", False),
    ("win32", "89", False),
    ("win32", "90", True),
    ("win32", "100", True),
    ("win32", "", None),
    ("win32", "high", None),
    ("sunos5", "2", None),
]


# ---------------------------------------------------------------- an answer's round (257)


ANSWER_LEDGER = (
    "# Decisions\n\n- [x] D1 (code round 1, blocking): Soft delete or hard? → decided: soft\n"
)


def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:
    """Round 1 built (`src/a.py`), snapshotted and passed by every reviewer the run names, then
    D1's answer through `agent --task decided`, its builder writing each of `paths`, as round 2,
    snapshotted: a round only the answer wrote."""
    folder = root / ".sdlc" / "work" / NAME
    _touch(root, "src/a.py")
    _build_report(root, 1)
    _run(capsys, factory.cmd_snapshot, root, "008", 1)
    for role in _verdicts(root, capsys)["missing"]:
        _review(root, 1, role, "VERDICT: PASS")
    (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")

    def session(argv, cwd):
        for p in paths:
            (root / p).parent.mkdir(parents=True, exist_ok=True)
            (root / p).write_text("answered\n", encoding="utf-8")
        reply = "Answered it.\n" + EVIDENCE
        return 0, [reply], None, None, said_calls(reply)

    monkeypatch.setattr(factory, "_claude", session)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 0 and out["answered"], out
    _run(capsys, factory.cmd_snapshot, root, "008", 2)
    return folder


# ---------------------------------------------------------------- a noisy command's output (839)
#
# What a noisy command prints, for the record writers' tests: a listed pattern, a token, a
# comparison's value, a failing test's id, and a private key longer than a record's 80-line tail,
# which a cut after the cleaning would leave half of. `FAKE_OUT` carries it, so no record's
# `Command:` line holds it. Each secret is built from parts, so no file holds one whole.
TOKEN = "gh" + "p_" + "A1b2C3d4" * 5
PRIVATE = "-----BEGIN " + "RSA PRIVATE KEY-----"
PRIVATE_END = "-----END " + "RSA PRIVATE KEY-----"
KEY_LINE = "MIIEvQIBADANBgkqhkiG9w0BAQEFAASC" + "Xy7" * 6
HOST_PATTERN = r"(?i)\bwidget-\d+\b"
TEST_ID = "FAILED tests/test_x.py::TestSecret::test_y - assert token == 'abc'"
NOISY = "\n".join(
    ["widget-42 is the fixture", f"GH_TOKEN={TOKEN}", PRIVATE, *[KEY_LINE] * 100, PRIVATE_END,
     TEST_ID, "1 failed in 0.1s"]
)  # fmt: skip
PRINTS_NOISE = 'printf "%s\\n" "$FAKE_OUT"'


def assert_clean(text: str) -> None:
    """`text`, a record, holds no credential, no listed pattern and no line of the key, and keeps
    the failing test's name."""
    for hidden in (TOKEN, "widget-42", KEY_LINE, PRIVATE, PRIVATE_END, "'abc'"):
        assert hidden not in text, f"the record holds {hidden[:8]}…"
    assert "TestSecret::test_y" in text and factory.run_records.REDACTED in text, text[-600:]


# What the checker reads as the writer does (839 round 2): a pattern matching a placeholder's mark,
# one anchored at the text's start, which a tail's first line meets, and one spanning lines that
# a cut falls inside. `edge_output(kept)` prints a confidential block and `kept` lines after it,
# the first of them the anchored one's and the last a path under the home directory; with
# `inside`, that many of the `kept` are the block's last, so a cut to `kept` falls inside it.
EDGE_PATTERNS = ("(?i)\\bhome\\b", "^tail-start", "(?s)BEGIN-CONFIDENTIAL.*?END-CONFIDENTIAL")
EDGE_TOML = "[evidence]\nredact = [" + ", ".join(f"'{p}'" for p in EDGE_PATTERNS) + "]\n"


def edge_output(kept: int, inside: int = 0) -> str:
    block = ["BEGIN-CONFIDENTIAL", *["confidential-line"] * 60, "END-CONFIDENTIAL"]
    rest = ["tail-start here", *["filler"] * (kept - inside - 2), f"{Path.home().as_posix()}/file"]
    return "\n".join(block + rest)


EDGE_HIDDEN = ("confidential-line", "CONFIDENTIAL", "tail-start", "<home>/file")


def assert_edge_clean(text: str, hidden_ones: tuple[str, ...] = EDGE_HIDDEN) -> None:
    for hidden in hidden_ones:
        assert hidden not in text, f"the record holds {hidden}"
