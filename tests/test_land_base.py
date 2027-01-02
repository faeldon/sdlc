"""The landing following the base branch (104): a patch round done before a first landing (480),
what no review read, a fix asked at landing, and escalations that clear (145).

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does, so
the landing runs the real ship, base and close, never a copy. Nothing here runs an agent: a
review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

import contextlib
import io
import json
import re
import subprocess
import sys
from pathlib import Path

import in_process
import pytest
from factory_helpers import (
    ROOT,
    _folder,
    _load,
    _recorded,
    git_calls,
    needs_uv,
    said_calls,
)
from land_helpers import (
    OWN,
    REGISTER,
    REVIEWED,
    _config,
    _gated,
    _git,
    _hook,
    _landing,
    _move,
    _pass_behaviour,
    _plugin,
    _ready,
    _replies,
    _repo,
    _resnap,
    _resolving,
    _run,
    _stack,
    _train,
    _verdict,
    factory,
    sdlc,
)
from train_driver import asked_about

# A train begun by the person or a batch is refused in an agent's session (688), and a builder
# may run this suite in one: each test here runs as the person unless it sets the marker.
pytestmark = pytest.mark.usefixtures("as_the_person")


@pytest.fixture(autouse=True)
def _in_process(request, monkeypatch) -> None:
    """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
    if not request.node.get_closest_marker("real_processes"):
        in_process.in_process(monkeypatch, factory, sdlc)


@pytest.mark.portable
def test_this_files_steps_run_in_process() -> None:
    """349 R6: outside the boundary set this file's fixture puts the stand-ins in place, so a
    loop step and an `sdlc.py` call run in this process, and a script process is refused."""
    assert factory._sdlc.__module__ == "in_process" and hasattr(factory._sdlc, "__wrapped__")
    assert factory.train._run_one.__module__ == "in_process"
    assert factory.train._run_group.__module__ == "in_process"
    with pytest.raises(in_process.InProcessRefused, match="sdlc.py"):
        subprocess.run([sys.executable, str(ROOT / "scripts" / "sdlc.py"), "config"])


# ---------------------------------------------- a patch round done before its first landing (480)

PATCH_WORDS = "- [x] R1 (person, patch): say more\n"
PATCH_LINE = "Patched (patch-1): R1: say more"


def test_a_gate_rounds_paragraph_names_the_gate_not_the_person(tmp_path) -> None:
    """622: a patch round the landing gate opened, its ask record holding no answers, kept lines
    or directions, has a `Patched (patch-<k>):` paragraph naming the gate and the red record it
    read, never the person; a round opened on the person's words keeps naming them."""
    folder = tmp_path / "622-reopen-drafts"
    (folder / "build").mkdir(parents=True)
    base = f"BASE-TREE: {'a' * 40}\n"
    gate = "OPENED-BY: train 2026-12-27T03:00Z\nCAUSE: gate\n"
    gate += "GATE: 622-reopen-drafts/build/land-1.gate.md attempt 2\n" + base
    factory.patch_path(folder, 1, "ask").write_text(gate, encoding="utf-8")
    line = factory.landing._patched_line(folder, 1, factory.read_patch_ask(folder, 1))
    assert line == (
        "Patched (patch-1): the landing gate (622-reopen-drafts/build/land-1.gate.md attempt 2)"
    ), line
    assert "person" not in line
    (folder / "decisions.md").write_text("# Decisions\n\n" + PATCH_WORDS, encoding="utf-8")
    factory.patch_path(folder, 2, "ask").write_text("DIRECTION: R1\n" + base, encoding="utf-8")
    line = factory.landing._patched_line(folder, 2, factory.read_patch_ask(folder, 2))
    assert line == "Patched (patch-2): R1: say more", line


def _patched_at_test(root: Path, capsys, monkeypatch, slug: str) -> Path:
    """A change at `stage: test` whose patch round 1, opened on the person's words `R1`, wrote
    `patched.txt` and ended `done`, before any landing commit: the 476 bug's shape (480). The base
    branch names a `[commands] check` the round's gate runs; the evidence judge, which reads a
    session's own stream, is stood in for. Returns its worktree."""
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
    _git(root, "add", ".sdlc/config.toml")
    _git(root, "commit", "-q", "-m", "a gate")
    tree = _ready(root, slug, f"{slug}'s one")
    folder, num = _folder(tree), tree.name.split("-")[0]
    (folder / "decisions.md").write_text("# Decisions\n\n" + PATCH_WORDS, encoding="utf-8")
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)  # the person's round (456 R10)
    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
    code, out = _run(capsys, factory.patch_round.cmd_patch, tree, num, "R1")
    assert code == 0, out
    (tree / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
    report = factory.patch_path(folder, 1, "report")
    report.write_text("Patched.\n\n## Evidence\n\n$ true\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_gate, tree, num, False, False, True)
    assert code == 0, out
    code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)
    assert out["next"] == "done" and out["recorded"], out
    assert factory.patch_round.patch_unamended(tree, folder) == [1]
    return tree


def _ledger_lines(root: Path, name: str) -> list[str]:
    """The records ledger's lines for change `name`."""
    where = Path(_git(root, "rev-parse", "--git-common-dir"))
    ledger = (where if where.is_absolute() else root / where) / factory.run_records.RECORDS_LEDGER
    return [ln for ln in ledger.read_text(encoding="utf-8").splitlines() if name in ln]


@needs_uv
def test_a_patch_round_done_before_the_first_landing_goes_into_its_commit(
    tmp_path, capsys, monkeypatch
) -> None:
    """480 R1, R2: one `land` of a change at `stage: test` with a done patch round makes one
    commit holding the round's edit, the vouched `build/patch-1.amended` naming its paths, and one
    `Patched (patch-1): …` paragraph just before the trailers, the worktree left clean; a second
    `land` changes nothing: HEAD, the message and the ledger's lines all stay."""
    root = _repo(tmp_path)
    tree = _patched_at_test(root, capsys, monkeypatch, "patched")
    folder = _folder(tree)
    before = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"
    assert _git(tree, "status", "--porcelain") == "", "nothing left uncommitted"
    assert _git(tree, "show", "HEAD:patched.txt") == "said more", "the round's edit"
    amended = factory.patch_path(folder, 1, "amended")
    rel = amended.relative_to(tree).as_posix()
    assert _git(tree, "show", f"HEAD:{rel}") == "patched.txt", "the record, committed"
    assert factory.vouched(tree, folder, amended)
    body = _git(tree, "log", "-1", "--format=%B")
    paragraphs = body.split("\n\n")
    assert paragraphs[-2] == PATCH_LINE and paragraphs[-1].startswith("Sdlc-Landed:"), paragraphs
    assert body.count("Patched (patch-") == 1, body
    assert factory.patch_round.patch_unamended(tree, folder) == []

    head, ledger = _git(tree, "rev-parse", "HEAD"), _ledger_lines(tree, tree.name)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD") == head, "a rerun commits nothing"
    assert _git(tree, "log", "-1", "--format=%B") == body
    assert _ledger_lines(tree, tree.name) == ledger, "nothing vouched again"


@needs_uv
def test_a_first_landing_names_no_patched_path_the_base_ignores(
    tmp_path, capsys, monkeypatch
) -> None:
    """519 R5: a file a patch round left that the base ignores, which `ship --leave` keeps out of a
    first landing's commit, isn't in the round's `.amended` record either."""
    root = _repo(tmp_path)
    tree = _patched_at_test(root, capsys, monkeypatch, "patched")
    (tree / "out").mkdir()
    (tree / "out" / "gate.log").write_text("passed\n", encoding="utf-8")
    (root / ".gitignore").write_text(".claude/worktrees/\nout/\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main ignores out/")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert "out/gate.log" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
    amended = factory.patch_path(_folder(tree), 1, "amended")
    assert amended.read_text(encoding="utf-8") == "patched.txt\n"


@needs_uv
def test_a_patched_landing_whose_commit_failed_keeps_its_paragraph_on_rerun(
    tmp_path, capsys, monkeypatch
) -> None:
    """480 R4: a patched change's landing whose commit git refuses leaves HEAD where it was; the
    rerun, the refusal gone, makes one commit whose message holds the `Patched (patch-1):`
    paragraph once, and the `.amended` record keeps its text and its one ledger line."""
    root = _repo(tmp_path)
    tree = _patched_at_test(root, capsys, monkeypatch, "patched")
    folder = _folder(tree)
    amended = factory.patch_path(folder, 1, "amended")
    before = _git(tree, "rev-parse", "HEAD")
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == before
    text = amended.read_text(encoding="utf-8")
    assert text == "patched.txt\n"
    record = amended.relative_to(folder).as_posix()
    mine = [ln for ln in _ledger_lines(tree, tree.name) if json.loads(ln)["record"] == record]
    assert len(mine) == 1, mine
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"
    body = _git(tree, "log", "-1", "--format=%B")
    assert body.count(PATCH_LINE) == 1 and body.split("\n\n")[-2] == PATCH_LINE, body
    assert amended.read_text(encoding="utf-8") == text
    again = [ln for ln in _ledger_lines(tree, tree.name) if json.loads(ln)["record"] == record]
    assert again == mine, "its one ledger line, from the first run"
    assert _git(tree, "status", "--porcelain") == ""


@needs_uv
def test_a_rerun_after_a_failed_commit_refuses_rounds_it_cant_read(
    tmp_path, capsys, monkeypatch
) -> None:
    """814: the rerun of a patched landing whose commit git refused reads which round made each
    edit before it ships again, and while that won't read, refuses in the unread words, committing
    nothing; read again, it commits."""
    root = _repo(tmp_path)
    tree = _patched_at_test(root, capsys, monkeypatch, "patched")
    before = _git(tree, "rev-parse", "HEAD")
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    _hook(root, None)
    real = factory.round_edits.round_owners
    monkeypatch.setattr(factory.round_edits, "round_owners", lambda root, folder: None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["refusals"]) == (1, [factory.landing.ROUNDS_UNREAD]), out
    assert _git(tree, "rev-parse", "HEAD") == before, "nothing committed"
    monkeypatch.setattr(factory.round_edits, "round_owners", real)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out


def test_a_landing_that_met_gits_lock_names_it_and_isnt_ejected(
    tmp_path, capsys, monkeypatch
) -> None:
    """268: a landing whose git step meets another git process's `index.lock` refuses naming the
    lock, its record says to rerun the landing, and the train is never told to eject it; with the
    lock gone, the rerun commits. The lock file is never removed by the landing."""
    root = _repo(tmp_path)
    tree = _ready(root, "locked", "locked's one")
    before = _git(tree, "rev-parse", "HEAD")
    told: list[str] = []
    monkeypatch.setattr(factory.train, "_train_fail", lambda r, f, why: told.append(why))
    lock = tree / _git(tree, "rev-parse", "--git-path", "index.lock")
    lock.write_text("", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "index.lock" in out["refusals"][0], out
    assert lock.is_file(), "the landing never removes git's lock"
    assert told == [], "a lock is no fault of the change's: the train never ejects it for one"
    step = factory.run_records.read_land_step(
        (_folder(tree) / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    assert step["step"] == "stop" and factory.landing.LOCK_PLAIN in step["problems"][0], step
    assert _git(tree, "rev-parse", "HEAD") == before
    lock.unlink()
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "rev-parse", "HEAD~1") == before, "one new commit"


def _ship_calls(monkeypatch) -> list[list[str]]:
    """Every `sdlc.py ship` argument list the landing passes, recorded as it runs."""
    calls: list[list[str]] = []
    real = factory._sdlc

    def recording(args, cwd, **kw):
        if args[:1] == ["ship"]:
            calls.append(list(args))
        return real(args, cwd, **kw)

    monkeypatch.setattr(factory, "_sdlc", recording)
    return calls


@needs_uv
def test_the_landing_pins_every_ship_and_preflight_and_never_close(
    tmp_path, capsys, monkeypatch
) -> None:
    """269 R2, R4: the landing's `preflight` and both its `ship` calls (the `stage: test` path, and
    the rerun after a failed commit) are pinned to the factory's own version; its `close` is
    never pinned, so close's handoff to main's script and then the merged one still runs."""
    root = _repo(tmp_path)
    tree = _ready(root, "pinned", "pinned's one")
    calls: list[tuple[str, bool]] = []
    real = factory._sdlc

    def recording(args, cwd, *, pinned=False):
        calls.append((args[0], pinned))
        return real(args, cwd, pinned=pinned)

    monkeypatch.setattr(factory, "_sdlc", recording)
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    _hook(root, None)
    _stack(root, tree, capsys, "person")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0, out
    ships = [p for c, p in calls if c == "ship"]
    assert ships == [True, True], calls
    assert any(c == "preflight" for c, _ in calls), calls
    assert all(p for c, p in calls if c in sdlc.OWN_SCRIPT_CMDS), calls
    assert ("close", False) in calls and ("close", True) not in calls, calls


@needs_uv
@pytest.mark.real_processes
def test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory(tmp_path, capsys) -> None:
    """269 R3: in a repo laid out as the plugin's own, a change whose own `scripts/sdlc.py` makes
    `ship` refuse without a flag only it knows still lands through the factory's landing: the
    landing's `ship` runs the factory's own version, and the change's copy never runs."""
    root = _repo(tmp_path)
    _plugin(root, "sdlc", "1.0.0")
    (root / "scripts").mkdir()
    (root / "scripts" / "sdlc.py").write_text("# main's copy\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "laid out as the plugin's own")
    assert sdlc._own_repo(root)
    tree = _ready(root, "new-flag", "new-flag's one")
    marker = tmp_path / "the-change-s-own-ran"
    (tree / "scripts" / "sdlc.py").write_text(
        "import sys\n"
        "from pathlib import Path\n"
        f"Path({str(marker)!r}).write_text('ran', encoding='utf-8')\n"
        "if sys.argv[1:2] == ['ship'] and '--a-flag-only-the-change-knows' not in sys.argv:\n"
        "    print('⚠  ship needs --a-flag-only-the-change-knows', file=sys.stderr)\n"
        "    sys.exit(1)\n",
        encoding="utf-8",
    )
    _resnap(tree)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert not marker.exists(), "the change's own sdlc.py ran for the landing"
    committed = _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert "scripts/sdlc.py" in committed, committed


def test_every_landing_call_to_an_own_script_command_is_pinned() -> None:
    """269 R2: each `factory._sdlc([...])` call in `landing.py` whose command `sdlc.py` would
    hand to a change's own script passes `pinned=True`, so a call added later can't reopen the
    split between main's landing and the change's `ship`. 500 R8: read across `landing.py` and
    the two modules that left it, `train.py` and `patch_round.py`."""
    import ast

    scripts = ROOT / "plugins" / "factory" / "scripts"
    found, unpinned = [], []
    for file in ("landing.py", "train.py", "patch_round.py"):
        source = (scripts / file).read_text(encoding="utf-8")
        for node in ast.walk(ast.parse(source)):
            if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)):
                continue
            if node.func.attr != "_sdlc" or not node.args or not isinstance(node.args[0], ast.List):
                continue
            first = node.args[0].elts[:1]
            name = first[0].value if first and isinstance(first[0], ast.Constant) else None
            if name not in sdlc.OWN_SCRIPT_CMDS:
                continue
            found.append(name)
            pinned = [k for k in node.keywords if k.arg == "pinned"]
            if not (pinned and isinstance(pinned[0].value, ast.Constant) and pinned[0].value.value):
                unpinned.append(f"{file}: {name} at line {node.lineno}")
    assert sorted(found) == ["preflight", "ship", "ship"], found
    assert unpinned == [], unpinned


def _flags(args: list[str], flag: str) -> list[str]:
    """The paths `args` passes `flag`, each joined to it as `--flag=PATH`."""
    return [a.removeprefix(f"{flag}=") for a in args if a.startswith(f"{flag}=")]


@needs_uv
def test_land_commits_the_builds_new_file_and_refuses_a_stray(tmp_path, capsys, monkeypatch):
    """246 R7: the build's new file, in its newest round's snapshot, is added; a file written after
    the snapshot refuses the ship step, a person's landing included, named, with nothing staged or
    stamped (revised at ship, F8: left out, it would stop the train at its next step and at close).
    R8: a rerun after a failed commit passes the same flags, and commits what the first run would
    have."""
    root = _repo(tmp_path)
    tree = _ready(root, "strays", "strays' one")
    folder = _folder(tree)
    (tree / "drafts.py").write_text("x = 1\n", encoding="utf-8")
    _resnap(tree)
    (tree / "tool.lock").write_text("pid\n", encoding="utf-8")
    calls = _ship_calls(monkeypatch)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (1, "refused"), out
    assert "tool.lock" in out["refusals"][0] and "drafts.py" not in out["refusals"][0], out
    assert calls == [] and _git(tree, "diff", "--cached", "--name-only") == ""
    assert "stage: test" in (folder / "intent.md").read_text(encoding="utf-8")
    (tree / "tool.lock").unlink()
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    first, rerun = calls
    assert (_flags(first, "--add"), _flags(first, "--leave")) == (["drafts.py"], [])
    # The first run staged drafts.py, so the rerun's ship stages it as a tracked edit.
    assert _flags(rerun, "--add") == [] and _flags(rerun, "--leave") == [], rerun
    committed = _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert "drafts.py" in committed, committed
    assert _git(tree, "status", "--porcelain") == ""


@needs_uv
def test_land_adds_a_build_file_whose_name_needs_quoting(tmp_path, capsys) -> None:
    """246, F9 at ship: the snapshot is read with `-z`, so a new file whose name git would quote
    (non-ASCII, or starting with `-`) matches `git status -z`'s raw name and is added, joined to
    its flag (`--add=PATH`), never refused as a stray nor read as an option."""
    root = _repo(tmp_path)
    tree = _ready(root, "quoted", "quoted's one")
    for name in ("naïve.py", "-x.py"):
        (tree / name).write_text("x = 1\n", encoding="utf-8")
    _resnap(tree)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    committed = _git(tree, "-c", "core.quotePath=off", "show", "--name-only", "--format=", "HEAD")
    assert {"naïve.py", "-x.py"} <= set(committed.splitlines()), committed


@needs_uv
def test_land_without_a_snapshot_refuses_an_untracked_path(tmp_path, capsys) -> None:
    """246 R8: an untracked path outside the change's own files, with no snapshot of the newest
    build round to say whether the build wrote it, refuses the ship step, naming the path:
    nothing staged, nothing stamped."""
    root = _repo(tmp_path)
    tree = _ready(root, "unsnapped", "unsnapped's one")
    folder = _folder(tree)
    factory.snapshot_path(folder, 1).unlink()
    (tree / "tool.lock").write_text("pid\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (1, "refused"), out
    assert "tool.lock" in out["refusals"][0] and "snapshot" in out["refusals"][0], out
    assert _git(tree, "diff", "--cached", "--name-only") == ""
    assert "stage: test" in (folder / "intent.md").read_text(encoding="utf-8")


@needs_uv
def test_a_landing_retires_the_nits_its_intent_names(tmp_path, capsys) -> None:
    """2026-11-17-32, 134 R3: a change whose intent names an open nit by id lands with a `Retire`
    line for it in its `entries.md` and a `Retired nits:` paragraph, and close deletes it from the
    register, as for `/sdlc:ship`. An id is matched whole: `2026-11-17-1` is not named by
    `2026-11-17-11`, and stays."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a register")
    tree = _ready(root, "tidy", "tidy's one")
    intent = tree / ".sdlc" / "work" / tree.name / "intent.md"
    text = intent.read_text(encoding="utf-8").replace(
        "## Problem\n", "## Problem\n\nAs 2026-11-17-2 was, by an earlier change.\n"
    )
    headings = [ln for ln in text.splitlines() if ln.startswith("## ")]
    assert headings[-1] == "## Approach", "what's appended below is in the Approach"
    intent.write_text(text + "\nNits taken in: 2026-11-17-11.\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"], out["retired_nits"]) == (0, "committed", ["2026-11-17-11"]), out
    message = _git(tree, "log", "-1", "--format=%B")
    assert f"Retired nits:\n- 2026-11-17-11: taken in by {tree.name}" in message, message
    # 134 R3: the branch's register keeps the nit; its `entries.md` retires it at close.
    assert _git(tree, "show", "HEAD:.sdlc/work/inbox.md") == REGISTER.rstrip("\n")
    held = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/entries.md").splitlines()
    assert held[0] == f"# {tree.name} — entries"
    assert f"Retire 2026-11-17-11: taken in by {tree.name}" in held
    assert factory.landing.retired_ids(_folder(tree)) == ["2026-11-17-11"]
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out
    register = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    assert "2026-11-17-11" not in register and "A nit the change takes in" not in register
    assert "## [2026-11-17-1] [nit] A nit no change names" in register, "matched whole"
    assert "## [2026-11-17-2] [nit] A nit the Problem only cites" in register, "the Approach only"
    assert "## [2026-11-17-12] [idea] An idea that stays\n" in register
    assert "Paths: README.md\n\n## [2026-11-17-12]" in register, "heading to the next heading"


def test_the_landings_nits_are_the_ones_sdlc_reads(tmp_path) -> None:
    """`named_nits()` reads the register with a copy of `sdlc.py`'s parsing: the same `[nit]`
    entries, a fenced example never one, every id on the `Nits taken in:` line (181 R3)."""
    sdlc = _load("sdlc_for_landing", ROOT / "scripts" / "sdlc.py")
    text = (
        REGISTER
        + "\n```\n## [2026-11-17-13] [nit] An example\n```\n\n##  [2026-11-17-14]  [nit] Spaced\n"
    )
    (tmp_path / ".sdlc" / "work").mkdir(parents=True)
    (tmp_path / ".sdlc" / "work" / "inbox.md").write_text(text, encoding="utf-8")
    folder = tmp_path / ".sdlc" / "work" / "001-tidy"
    folder.mkdir()
    ids = [e["id"] for e in sdlc.parse_entries(text)]
    approach = "## Approach\n\nNits taken in: " + " ".join([*ids, "2026-11-17-13"]) + "\n"
    (folder / "intent.md").write_text(approach, encoding="utf-8")
    theirs = [e["id"] for e in sdlc.parse_entries(text) if e["status"] == "nit"]
    assert (
        factory.named_nits(tmp_path, folder)
        == theirs
        == ["2026-11-17-1", "2026-11-17-11", "2026-11-17-2", "2026-11-17-14"]
    )


@needs_uv
def test_a_nit_named_but_not_taken_in_stays(tmp_path, capsys) -> None:
    """181 R1: an Approach that names one open nit in prose, as left to a later change, and
    another on a `Nits taken in:` line retires only the second; the first is still in the
    register after close."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a register")
    tree = _ready(root, "picky", "picky's one")
    intent = _folder(tree) / "intent.md"
    intent.write_text(
        intent.read_text(encoding="utf-8")
        + "\n2026-11-17-1 is left to a later change; none of it is taken in here.\n"
        + "\nNits taken in: 2026-11-17-11\n",
        encoding="utf-8",
    )
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"], out["retired_nits"]) == (0, "committed", ["2026-11-17-11"]), out
    held = _git(tree, "show", f"HEAD:.sdlc/work/{tree.name}/entries.md").splitlines()
    assert [ln for ln in held if ln.startswith("Retire ")] == [
        f"Retire 2026-11-17-11: taken in by {tree.name}"
    ], held
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out
    register = (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8")
    assert "## [2026-11-17-1] [nit] A nit no change names" in register, "named, not taken in"
    assert "2026-11-17-11" not in register


def test_the_nits_taken_in_line_is_read_in_its_forms(tmp_path) -> None:
    """181 R2: the marker as a plain line, a list item, a bold lead, in any case, and a wrapped
    continuation; ids matched whole; a marker under `## Problem` retires nothing."""
    _taken_in_forms(tmp_path, factory.named_nits)


def test_core_reads_nits_taken_in_as_the_factory_does(tmp_path) -> None:
    """230 R9: `sdlc.py`'s `nits_taken_in()`, its copy of the factory's `Nits taken in:` reader,
    which `inbox-commit` asks before it retires a nit, reads every one of the factory's cases as
    the factory does."""
    ids = [e["id"] for e in sdlc.parse_entries(REGISTER)]

    def both(root: Path, folder: Path) -> list[str]:
        theirs, ours = factory.named_nits(root, folder), sdlc.nits_taken_in(folder, ids)
        assert ours == theirs
        return ours

    _taken_in_forms(tmp_path, both)
    for name in ("NIT_SECTIONS", "TAKEN_RE", "LIST_ITEM_RE"):
        assert getattr(sdlc, name) == getattr(factory, name), name


def _taken_in_forms(tmp_path: Path, read) -> None:
    """The cases of the `Nits taken in:` line, read by `read(root, folder)`."""
    (tmp_path / ".sdlc" / "work").mkdir(parents=True)
    (tmp_path / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    folder = tmp_path / ".sdlc" / "work" / "001-tidy"
    folder.mkdir()
    intent = folder / "intent.md"

    def named(approach: str, problem: str = "") -> list[str]:
        intent.write_text(f"## Problem\n\n{problem}\n\n## Approach\n\n{approach}\n")
        return read(tmp_path, folder)

    assert named("Nits taken in: 2026-11-17-11") == ["2026-11-17-11"]
    assert named("- Nits taken in: 2026-11-17-2") == ["2026-11-17-2"]
    assert named("* **Nits taken in:** 2026-11-17-2") == ["2026-11-17-2"]
    assert named("**nits TAKEN in:** 2026-11-17-2") == ["2026-11-17-2"]
    wrapped = "- Nits taken in: 2026-11-17-11,\n  2026-11-17-2\n2026-11-17-1 is not\n"
    assert named(wrapped) == ["2026-11-17-11", "2026-11-17-2"], "up to an unindented line"
    assert named("Nits taken in: 2026-11-17-11\n\n  2026-11-17-1") == ["2026-11-17-11"], "blank"
    assert named("Nits taken in: 2026-11-17-11") == ["2026-11-17-11"], "never -1 by -11"
    # 185 R18: an indented list item ends the line's continuation; a plain wrap is still read.
    left_out = "Nits taken in: 2026-11-17-11\n  - 2026-11-17-1 is left out"
    assert named(left_out) == ["2026-11-17-11"], "a sub-bullet naming an id retires nothing"
    for item in ("  * 2026-11-17-1 later", "  + 2026-11-17-1 later", "  1. 2026-11-17-1 later"):
        assert named(f"Nits taken in: 2026-11-17-11\n{item}") == ["2026-11-17-11"], item
    assert named("Nits taken in: 2026-11-17-11,\n  2026-11-17-1") == [
        "2026-11-17-1",
        "2026-11-17-11",
    ], "a plain wrap still continues it"
    assert named("2026-11-17-11 and 2026-11-17-2, in prose") == []
    assert named("", problem="Nits taken in: 2026-11-17-11") == [], "the Problem retires nothing"
    (folder / "spec.md").write_text("## Requirements\n\nR1. Nits taken in: 2026-11-17-1\n")
    assert named("") == [], "a marker mid-line is no marker"
    (folder / "spec.md").write_text("## Requirements\n\nNits taken in: 2026-11-17-1\n")
    assert named("") == ["2026-11-17-1"], "the spec's Requirements"


@needs_uv
def test_a_landings_record_never_takes_in_a_path_outside_its_folder(tmp_path, capsys) -> None:
    """R2: anything uncommitted outside the change's folder is not the landing's record. The
    train's first step for the change, already committed, is its commit, which `land` refuses
    naming it before anything stacks (780); `land --close` refuses it too, and amends nothing."""
    root = _repo(tmp_path)
    tree = _ready(root, "strayed", "strayed's one")
    folder = tree / ".sdlc" / "work" / tree.name
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"], out["retired_nits"]) == (0, "committed", []), out
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "costs.jsonl").write_text("{}\n", encoding="utf-8")
    (tree / "stray.txt").write_text("not the landing's\n", encoding="utf-8")
    head = _git(tree, "rev-parse", "HEAD")
    (root / "moved.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "moved.txt")
    _git(root, "commit", "-q", "-m", "main moves on")
    _train(root, capsys, [tree])
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] == "commit", reading
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "stray.txt" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == head, "nothing amended"
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 1 and "stray.txt" in out["refusals"][0], out
    assert _git(tree, "rev-parse", "HEAD") == head and tree.exists(), "nothing amended or closed"
    assert _run(capsys, factory.train.cmd_train, root)[1]["next"] == "commit", (
        "named again, so the same yes goes on once the file is gone"
    )


@needs_uv
def test_a_landing_leaves_out_what_the_base_ignores(tmp_path, capsys) -> None:
    """405: the base ignores `gen/` by a line it added after the change branched. A file there,
    untracked in the change's worktree, neither refuses nor is staged by `land`, nor refuses the
    train's `stack`, and stays where it is; a file the base doesn't ignore refuses each as before,
    and a tracked file under `gen/` is still a tracked edit."""
    root = _repo(tmp_path)
    (root / "gen").mkdir()
    (root / "gen" / "kept.txt").write_text("tracked\n", encoding="utf-8")
    _git(root, "add", "gen/kept.txt")
    _git(root, "commit", "-q", "-m", "a tracked file under gen/")
    tree = _ready(root, "ignored", "ignored's one")
    folder = _folder(tree)
    with (root / ".gitignore").open("a", encoding="utf-8", newline="\n") as f:
        f.write("gen/\n")
    _git(root, "commit", "-q", "-am", "the base ignores gen/")
    generated = tree / "gen" / "out" / "big.bin"
    generated.parent.mkdir(parents=True)
    generated.write_text("gate output\n", encoding="utf-8")
    assert "gen/out/big.bin" in _git(tree, "status", "--porcelain", "--untracked-files=all")
    (tree / "tool.lock").write_text("pid\n", encoding="utf-8")
    # The person's landing: a file written since the review is a signal that takes an `auto` one
    # from the script, whatever the base ignores.
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (1, "refused"), out
    assert "tool.lock" in out["refusals"][0] and "gen/" not in out["refusals"][0], out
    (tree / "tool.lock").unlink()
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    committed = _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert not [p for p in committed if p.startswith("gen/")], committed
    assert generated.is_file(), "the landing deletes nothing"
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "costs.jsonl").write_text("{}\n", encoding="utf-8")
    (root / "moved.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "moved.txt")
    _git(root, "commit", "-q", "-m", "main moves on")
    _train(root, capsys, [tree])
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] == "stack", reading
    head = _git(tree, "rev-parse", "HEAD")
    for stray in ("keep.bin", "gen/kept.txt"):
        (tree / stray).write_text("not the landing's\n", encoding="utf-8")
        code, out = _run(
            capsys, factory.train.cmd_resolve, tree, "001", False, onto=reading["onto"]
        )
        assert code == 1 and out["refusals"][0] == (
            f"uncommitted outside the change's folder: {stray}"
        ), out
        assert _git(tree, "rev-parse", "HEAD") == head, "nothing amended"
        if stray == "keep.bin":
            (tree / stray).unlink()
        else:
            _git(tree, "checkout", "--", stray)
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=reading["onto"])
    assert (code, out["state"]) == (0, "stacked"), out
    assert generated.is_file(), "the landing deletes nothing"
    committed = _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    assert not [p for p in committed if p.startswith("gen/")], committed


def test_the_landings_resolutions_are_the_ones_sdlc_reads(tmp_path) -> None:
    """R14, 515 R7: the landing's `conflicts_resolved()` reads `conflicts.md` as `sdlc.py`'s
    `conflicts_resolved()` does, through `run_records.resolved_files()`: each `- ` line's path,
    once, in order."""
    sdlc = _load("sdlc_for_resolutions", ROOT / "scripts" / "sdlc.py")
    (tmp_path / "conflicts.md").write_text(
        "# Conflicts\n\n## 2026-11-17 onto main abc1234\n\n- README.md\n-  src/a b.py \n\n"
        "## 2026-11-18 onto main def5678\n\n- README.md\n- docs/x.md\nnot a path\n",
        encoding="utf-8",
    )
    theirs = sdlc.conflicts_resolved(tmp_path)
    assert (
        factory.landing.conflicts_resolved(tmp_path)
        == theirs
        == ["README.md", "src/a b.py", "docs/x.md"]
    )
    assert factory.landing.conflicts_resolved(tmp_path / "none") == sdlc.conflicts_resolved(
        tmp_path / "none"
    )


@needs_uv
def test_a_landing_resolution_counts_until_its_review_passes(tmp_path, capsys) -> None:
    """R11: a resolution made while landing is a signal until `land-verdicts` for its round says
    `pass`: missing a reviewer, or with a change the arbiter kept, it still asks. Once passed it
    stays passed when the landing's own record moves `HEAD`. A marker with no round, written
    before the round was recorded, always asks."""
    root = _gated(tmp_path)
    tree = _ready(root, "resolved", "resolved's one")
    folder = tree / ".sdlc" / "work" / tree.name
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    reviews = folder / "reviews" / "land-1"
    reviews.mkdir(parents=True)
    marker = folder / "runs" / "land-resolved"
    marker.parent.mkdir(exist_ok=True)
    marker.write_text("land-1\nREADME.md\n", encoding="utf-8")
    cfg = factory.load_config(tree)[0]
    said = "a conflict was resolved while landing"

    def asks() -> bool:
        return said in factory.landing.land_signals(folder, tree, "READY", cfg)[0]

    assert asks(), "before any review"
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert (code, out["verdict"]) == (0, "PASS"), out
    roles = factory.landing.land_verdict(tree, folder, cfg, 1)["missing"]
    assert len(roles) > 1, roles
    for role in roles[1:]:
        (reviews / f"{role}.md").write_text(_verdict(role), encoding="utf-8")
        _recorded(reviews / f"{role}.md")
    assert asks(), f"while {roles[0]} is missing"
    (reviews / f"{roles[0]}.md").write_text(
        _verdict(roles[0], "CHANGES", ("README.md:1: keep both",)), encoding="utf-8"
    )
    _recorded(reviews / f"{roles[0]}.md")
    (reviews / "verified.md").write_text(
        f"- KEPT: {roles[0]}: README.md:1: keep both\n", encoding="utf-8"
    )
    assert asks(), "with a change the arbiter kept"
    (reviews / "verified.md").unlink()
    (reviews / f"{roles[0]}.md").write_text(_verdict(roles[0]), encoding="utf-8")
    _recorded(reviews / f"{roles[0]}.md")
    assert not asks(), "every reviewer at the run's depth passed it"
    assert factory.landing._amend_record(tree, folder) is None
    assert not asks(), "the landing's own record moved HEAD: the pass still stands"
    marker.write_text("README.md\n", encoding="utf-8")
    assert asks(), "a marker without a round"


@needs_uv
def test_a_resolution_the_build_reviewed_is_no_signal_and_one_after_it_is(tmp_path, capsys) -> None:
    """R13: a resolution `sdlc.py resolve` recorded in `conflicts.md` was seen when every file it
    names hashes now as the newest complete build round's snapshot does. With no complete round it
    asks; resolved before the round's snapshot it doesn't; edited after it, it asks. A file it
    names that neither the snapshot nor the change touches counts as unchanged."""
    root = _gated(tmp_path)
    tree = _ready(root, "rebuilt", "rebuilt's one", reviewed=False)
    folder = tree / ".sdlc" / "work" / tree.name
    (folder / "conflicts.md").write_text(
        "# Conflicts\n\n## 2026-11-17 onto main abc1234\n\n- README.md\n- untouched.txt\n",
        encoding="utf-8",
    )
    cfg = factory.load_config(tree)[0]
    said = "a conflict resolved by sdlc.py resolve after the last review round"

    def asked() -> list[str]:
        return [
            s
            for s in factory.landing.land_signals(folder, tree, "READY", cfg)[0]
            if s.startswith(said)
        ]

    assert asked() == [f"{said}: README.md, untouched.txt"], "no complete round saw it"
    (folder / "build").mkdir()
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_snapshot, tree, "001", 1)
    assert code == 0, out
    roles = factory._rounds_at_depth(tree, folder, cfg)[2]["reviewers"]
    (folder / "reviews" / "round-1").mkdir(parents=True)
    for role in roles:
        (folder / "reviews" / "round-1" / f"{role}.md").write_text(_verdict(role), encoding="utf-8")
        _recorded(folder / "reviews" / "round-1" / f"{role}.md")
    assert asked() == [], "the round's reviewers read the resolution as it stands"
    (tree / "README.md").write_text("rebuilt's one, edited after\ntwo\nthree\n", encoding="utf-8")
    assert asked() == [f"{said}: README.md"], "edited after the round's snapshot"


@needs_uv
def test_an_auto_landing_never_closes_over_a_resolution_no_review_passed(tmp_path, capsys) -> None:
    """R15: the gate's rule is the script's at the close too. A change committed `by=auto` whose
    landing resolution no review has passed is refused, naming it; once every reviewer at the
    run's depth passes it, the close merges."""
    root = _repo(tmp_path)
    tree = _ready(root, "hasty", "hasty's one")
    folder = tree / ".sdlc" / "work" / tree.name
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    reviews = folder / "reviews" / "land-1"
    reviews.mkdir(parents=True)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "land-resolved").write_text("land-1\nREADME.md\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 1 and "a conflict was resolved while landing" in out["refusals"][0], out
    assert tree.exists() and _git(root, "log", "-1", "--format=%s", "main") == "init"
    cfg = factory.load_config(tree)[0]
    for role in factory.landing.land_verdict(tree, folder, cfg, 1)["missing"]:
        (reviews / f"{role}.md").write_text(_verdict(role), encoding="utf-8")
        _recorded(reviews / f"{role}.md")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out


# ---------------------------------------------------------------- following main (104)


@needs_uv
def test_a_landing_resolution_never_keeps_the_change_s_own_seeds(tmp_path, capsys) -> None:
    """109 R13, the 104 case: the base branch tagged the change's seed `[building]` while its ship
    deleted it, and the builder's resolution kept it. `resolve --continue` deletes every entry the
    change's `idea:` and `fixes:` name, by id, and leaves the rest byte for byte."""
    edit = ("[2026-11-17-6] [idea]", "[2026-11-17-6] [building]")
    root, tree = _resolving(tmp_path, capsys, edit)
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert out["dropped"] == ["2026-11-17-5", "2026-11-17-6", "2026-11-17-7"], out
    landed = _git(tree, "show", "HEAD:.sdlc/work/inbox.md") + "\n"
    assert (
        landed == "# Ideas\n\n> The register.\n\n## [2026-11-17-8] [nit] A nit no change "
        "names\n\nPaths: README.md\n"
    ), landed


@needs_uv
def test_a_landing_resolution_never_keeps_the_nits_it_retired(tmp_path, capsys) -> None:
    """109 R13: the base branch edited a nit the landing retired, and the builder kept it; the
    landed commit doesn't have it, and an open nit the change doesn't name stays."""
    edit = ("Paths: README.md\n\n## [2026-11-17-6]", "Paths: README.md, docs/\n\n## [2026-11-17-6]")
    root, tree = _resolving(tmp_path, capsys, edit)
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert "2026-11-17-5" in out["dropped"], out
    landed = _git(tree, "show", "HEAD:.sdlc/work/inbox.md")
    assert "2026-11-17-5" not in landed and "docs/" not in landed, landed
    assert "## [2026-11-17-8] [nit] A nit no change names\n\nPaths: README.md" in landed


def test_a_resolution_drops_entries_by_id_alone(tmp_path) -> None:
    """109 R13: an `idea:` naming its seed by title is skipped, never matched; a fenced example of
    an id is never an entry."""
    assert factory.train.frontmatter_ids("---\nidea: Reopen drafts\n---\n", "idea") == []
    text = "---\nfixes: [2026-11-17-7, Some bug]\nidea: 2026-11-17-6\n---\n"
    assert factory.train.frontmatter_ids(text, "fixes") == ["2026-11-17-7"]
    assert factory.train.frontmatter_ids(text, "idea") == ["2026-11-17-6"]
    (tmp_path / ".sdlc" / "work").mkdir(parents=True)
    register = tmp_path / ".sdlc" / "work" / "inbox.md"
    fenced = OWN + "\n```\n## [2026-11-17-6] [idea] an example\n```\n"
    register.write_text(fenced, encoding="utf-8")
    assert factory.train.drop_entries(tmp_path, ["2026-11-17-6"]) == ["2026-11-17-6"]
    after = register.read_text(encoding="utf-8")
    assert "## [2026-11-17-6] [idea] an example" in after and "own seed" not in after


@pytest.mark.real_processes
def test_resolve_needs_onto_or_continue(tmp_path, capsys) -> None:
    """147 R13: the bare `resolve <NNN>` is gone: it takes exactly one of `--onto` and
    `--continue`, from the command line and from the function alike."""
    root = _repo(tmp_path)
    tree = _ready(root, "lone", "lone's one")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False)
    assert code == 1 and "--onto" in out["refusals"][0] and "--continue" in out["refusals"][0]
    script = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    for args in (["resolve", "001"], ["resolve", "001", "--onto", "main", "--continue"]):
        done = subprocess.run([sys.executable, str(script), *args], cwd=tree,
                              capture_output=True, encoding="utf-8")  # fmt: skip
        assert done.returncode == 2, (args, done.stdout, done.stderr)


@needs_uv
def test_resolve_onto_the_base_outside_a_train(tmp_path, capsys) -> None:
    """147 R13: outside a train, `--onto` takes the base branch alone, by name or by its tip, and
    rebases the change's own commits from their merge base: `stacked`, then `current`; it writes
    no train state and opens no landing round; any other commit is refused."""
    root = _repo(tmp_path)
    tree = _ready(root, "lone", "lone's one")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    (root / "elsewhere.txt").write_text("moved on\n", encoding="utf-8")
    _git(root, "add", "elsewhere.txt")
    _git(root, "commit", "-q", "-m", "main moves on")
    tip = _git(root, "rev-parse", "main")
    old = _git(tree, "rev-parse", "HEAD^")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=old)
    assert code == 1 and "only the base branch" in out["refusals"][0], out
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto="main")
    assert (code, out["state"]) == (0, "stacked"), out
    assert _git(tree, "rev-parse", "HEAD^") == tip
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=tip)
    assert (code, out["state"]) == (0, "current"), out
    assert factory.read_train(root) is None, "no train state written"
    assert not list((_folder(tree) / "reviews").glob("land-*")), "no landing round opened"


# A landing behaviour check filed with no evidence record (280), and one whose record shows its
# command run (`_recorded()`).
NO_EXIT = "VERDICT: PASS\n\nIt reopens.\n\n## Evidence\n\n$ uv run pytest -q\n3 passed\n"
PASSED = "VERDICT: PASS\n\nIt reopens.\n\n## Evidence\n\n$ head -5 intent.md\n---\nexit: 0\n"


@needs_uv
def test_a_landing_review_reads_the_change_from_its_rounds_own_base(tmp_path, capsys) -> None:
    """121: a commit that reaches the base branch after the landing rebased the change is never
    in the diff its reviewers and arbiter are told to read, so it never reads as the change's."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    rebased_onto = _git(root, "rev-parse", "main")
    (root / "later.txt").write_text("filed after the rebase\n", encoding="utf-8")
    _git(root, "add", "later.txt")
    _git(root, "commit", "-q", "-m", "main moves again, under the landing")
    moved = _git(root, "rev-parse", "main")
    (folder / "reviews" / "land-1" / "code.md").write_text(
        "VERDICT: CHANGES\n- CHANGE: later.txt:1: put it back\n", encoding="utf-8"
    )
    for task, role in (("land-review", "code"), ("land-arbitrate", "arbiter")):
        prompt = factory._land_task(tree, folder, task, role)[0]
        assert f"git diff {rebased_onto}...HEAD" in prompt, prompt
        assert moved not in prompt and "may have moved" in prompt, prompt
    named = _git(tree, "diff", "--name-only", f"{rebased_onto}...HEAD").splitlines()
    assert "later.txt" not in named and "README.md" in named, named
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert (code, out["state"]) == (0, "moved"), "the script catches the move, never a review"


@needs_uv
def test_a_landing_review_with_no_fork_point_is_refused(tmp_path, capsys, monkeypatch) -> None:
    """121: with no merge base to read the round's diff from, the landing's review and verify
    are refused, never handed a diff against the base branch's tip."""
    root = _repo(tmp_path)
    tree = _ready(root, "forkless", "forkless's one")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "auto")[1]["state"] == "committed"
    _move(root, 1)
    _git(tree, "rebase", "-q", "main")  # by hand, outside a train
    folder = _folder(tree)
    (folder / "reviews" / "land-1").mkdir(parents=True)
    (folder / "reviews" / "land-1" / "code.md").write_text(
        "VERDICT: CHANGES\n- CHANGE: README.md:1: name it\n", encoding="utf-8"
    )
    real = factory._git
    monkeypatch.setattr(
        factory, "_git", lambda r, *a: None if a[:1] == ("merge-base",) else real(r, *a)
    )
    for task, role in (("land-review", "code"), ("land-arbitrate", "arbiter")):
        refused = factory._land_task(tree, folder, task, role)
        assert isinstance(refused, str) and "no fork point between main and HEAD" in refused


@needs_uv
def test_a_landing_review_missing_an_exit_is_mended_not_stopped(tmp_path, capsys) -> None:
    """109 R1: a landing behaviour check with no evidence record (280) is a mend, not a stop."""
    root, tree = _landing(tmp_path, capsys)
    reviews = _folder(tree) / "reviews" / "land-1"
    (reviews / "behaviour.md").write_text(NO_EXIT, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    (reviews / "behaviour.md").write_text("VERDICT: PASS\n\nIt reopens.\n", encoding="utf-8")
    _recorded(reviews / "behaviour.md")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), "no section at all"


@needs_uv
def test_a_landing_verdict_that_disagrees_is_mended(tmp_path, capsys) -> None:
    """109 R2, 140 R6–R7, 301: a landing reply whose verdict follows prose is read where it
    stands; one whose verdict lines disagree, none of them first, or that holds none, is a mend
    for its role."""
    root, tree = _landing(tmp_path, capsys)
    reviews = _folder(tree) / "reviews" / "land-1"
    (reviews / "behaviour.md").write_text("I ran it.\n\n" + PASSED, encoding="utf-8")
    _recorded(reviews / "behaviour.md")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "pass" and not out["problems"], out
    (reviews / "behaviour.md").write_text("I ran it.\nVERDICT: CHANGES\n" + PASSED, "utf-8")
    _recorded(reviews / "behaviour.md")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    (reviews / "behaviour.md").write_text("I couldn't run it.\n", encoding="utf-8")
    _recorded(reviews / "behaviour.md")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), "no verdict: asked for one"


@needs_uv
def test_a_landing_reply_with_no_verdict_is_mended_then_reasked_then_stopped(
    tmp_path, capsys, monkeypatch
) -> None:
    """301: a landing reviewer whose reply holds no VERDICT: line is resumed by `land-mend`, told
    the script found none, then asked afresh by `land-reask`, told the same, then the round stops
    naming `/sdlc:ship`."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    reply = folder / "reviews" / "land-1" / "behaviour.md"
    unread = "I started on it.\n"
    reply.write_text(unread, encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-b\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    told = factory.prompt_part("mend", "no-verdict")
    before = factory.prompt_part("common", "before", fork=factory._fork(tree, "land-mend"))
    calls = _replies(monkeypatch, unread)
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert code == 0, out
    assert calls[0][-2:] == ["--resume", "s-b"], "the reviewer resumed to give its verdict"
    assert calls[0][calls[0].index("-p") + 1] == told + "\n\n" + before
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["reask"]) == ("reask", ["behaviour"]), out
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert code == 0, out
    argv = calls[1]
    assert "--session-id" in argv and "--resume" not in argv
    prompt = argv[argv.index("-p") + 1]
    assert "Review landing round 1" in prompt and prompt.endswith(told + "\n\n" + before), prompt
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
    assert "/sdlc:ship 001" in out["problems"][-1], out["problems"]


@needs_uv
def test_a_landing_bare_changes_is_mended_never_arbitrated(tmp_path, capsys, monkeypatch) -> None:
    """419 R4: a landing reviewer's `VERDICT: CHANGES` with no `- CHANGE:` line is its role's to
    give again: `mend`, told the `no-change` part, then `reask`, then the ship-by-hand stop; never
    `arbitrate`, nor a bare stop."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    reply = folder / "reviews" / "land-1" / "behaviour.md"
    bare = "VERDICT: CHANGES\n\nIt breaks on reopen.\n"
    reply.write_text(bare, encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-b\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    assert out["problems"] == [factory._bare_changes(1, "behaviour", "land")], out
    calls = _replies(monkeypatch, bare)
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert code == 0, out
    assert calls[0][-2:] == ["--resume", "s-b"]
    before = factory.prompt_part("common", "before", fork=factory._fork(tree, "land-mend"))
    told = factory.prompt_part("mend", "no-change") + "\n\n" + before
    assert calls[0][calls[0].index("-p") + 1] == told
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["reask"]) == ("reask", ["behaviour"]), out
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert code == 0, out
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "stop" and "/sdlc:ship 001" in out["problems"][-1], out


@needs_uv
def test_a_landing_unrun_pass_is_mended_not_counted(tmp_path, capsys, monkeypatch) -> None:
    """419 R12: a landing reviewer whose every command was refused for the machine's room has its
    PASS left out of `reviews`: `land-verdicts` names `mend`, never `pass`; the `land-mend`
    resumes it, told the `unrun` part, under the whole-session hold; once its session runs its
    commands, the PASS counts."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    busy = f"Exit code 75\n{folder.name}: the machine's slots stayed short for 300s, so the "
    busy += "command didn't run"
    refused = [{"command": "head -5 intent.md", "exit": 75, "why": None, "output": busy}]
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [PASSED], None, None, refused))
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-review", "behaviour", None)
    assert code == 0 and out["unrun"] == "1 of 1 commands refused for room", out
    session = out["session"]
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["behaviour"]), out
    assert "behaviour" not in out["reviews"], "an unrun PASS never counts toward pass"
    assert factory.UNRUN_MARK in out["problems"][0], out
    seen = []

    def mend(argv, cwd):
        seen.append((argv, factory.AGENT_HOLD.get("commands"), factory.AGENT_HOLD["weight"]))
        return 0, [PASSED], None, None, said_calls(PASSED)

    monkeypatch.setattr(factory, "_claude", mend)
    monkeypatch.setattr(factory, "command_slots", lambda *a: {"version": "x", "where": tmp_path})
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert code == 0 and "unrun" not in out, out
    [(argv, commands, weight)] = seen
    assert argv[-2:] == ["--resume", session], "the reviewer keeps what it read"
    before = factory.prompt_part("common", "before", fork=factory._fork(tree, "land-mend"))
    assert argv[argv.index("-p") + 1] == factory.prompt_part("mend", "unrun") + "\n\n" + before
    assert commands is None and weight > 0, "held whole, with no per-command wrapper"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "pass" and "behaviour" in out["reviews"], out


@needs_uv
def test_a_landing_stops_for_cause_even_beside_a_mendable_problem(tmp_path, capsys) -> None:
    """109 R6: a red landing gate beside a missing record stops the landing: no mend moves it."""
    config = '[commands]\ncheck = "test ! -f broken.txt"\n'
    root, tree = _landing(tmp_path, capsys, config)
    (tree / "broken.txt").write_text("", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_gate, tree, "001", True)
    assert (code, out["verdict"]) == (1, "FAIL"), out
    (_folder(tree) / "reviews" / "land-1" / "behaviour.md").write_text(NO_EXIT, encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "stop" and not out.get("mend"), out
    assert any("ship it by hand" in p for p in out["problems"]), out


@needs_uv
def test_a_landing_mend_writes_into_its_landing_round(tmp_path, capsys, monkeypatch) -> None:
    """109 R4: `land-mend` runs a new behaviour check, told to run what its claims rest on again,
    and writes its reply over `reviews/land-1/behaviour.md`, never under `reviews/round-*`."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    reply = folder / "reviews" / "land-1" / "behaviour.md"
    reply.write_text(NO_EXIT, encoding="utf-8")
    before = {p.name: p.read_bytes() for p in (folder / "reviews" / "round-1").iterdir()}
    calls = _replies(monkeypatch, PASSED)
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/behaviour.md"), out
    prompt = calls[0][calls[0].index("-p") + 1]
    assert "Review landing round 1" in prompt and "## Evidence" in prompt, prompt
    assert "--session-id" in calls[0], "a new behaviour check"
    assert reply.read_text(encoding="utf-8") == PASSED
    after = {p.name: p.read_bytes() for p in (folder / "reviews" / "round-1").iterdir()}
    assert after == before, "the build round untouched"
    assert (folder / "runs" / "mended").read_text(encoding="utf-8") == "behaviour land-1\n"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "pass", out


@needs_uv
def test_a_landing_mend_records_its_cause_beside_its_line(tmp_path, capsys, monkeypatch) -> None:
    """290 R1, R2: a landing mend and a landing reask each write `runs/mend-causes`'s line, the
    `runs/mended` line it explains and the stop's causes, read from the landing's own verdict
    before the session runs; `runs/mended` keeps its shape."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    (folder / "reviews" / "land-1" / "behaviour.md").write_text(NO_EXIT, encoding="utf-8")
    # The session runs nothing: the mend answers a missing record, the reask a session that ran no
    # command (563).
    _replies(monkeypatch, NO_EXIT, ran="")
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert code == 0, out
    causes, mended = folder / factory.run_records.MEND_CAUSES, folder / factory.run_records.MENDED
    assert causes.read_text(encoding="utf-8") == "behaviour land-1 no-record\n"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "reask", out
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert code == 0, out
    # The mend's fresh session ran nothing.
    assert causes.read_text(encoding="utf-8").splitlines() == [
        "behaviour land-1 no-record", "behaviour land-1 reask no-evidence"
    ]  # fmt: skip
    assert mended.read_text(encoding="utf-8") == "behaviour land-1\nbehaviour land-1 reask\n"


@needs_uv
def test_a_landing_mend_is_once_a_role_a_round(tmp_path, capsys, monkeypatch) -> None:
    """109 R3, R10: each role is mended once a landing round; a build round's mend and a
    landing's never use up each other's. An arbiter whose answers can't be read is resumed."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    reviews = folder / "reviews" / "land-1"
    (reviews / "behaviour.md").write_text("Ran it.\nVERDICT: CHANGES\n" + PASSED, "utf-8")
    _recorded(reviews / "behaviour.md")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "mended").write_text("behaviour 1\n", encoding="utf-8")
    (folder / "runs" / "reviewer-behaviour.sessions").write_text("s-b\n", encoding="utf-8")
    calls = _replies(monkeypatch, "Ran it again.\nVERDICT: CHANGES\n" + PASSED)
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert code == 0, "a build round's mend leaves the landing's"
    assert calls[0][-2:] == ["--resume", "s-b"], "the reviewer resumed to put its verdict first"
    assert factory.mended(folder) == {("behaviour", 1)}, "and the landing's leaves the build's"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "reask", "still disagreeing after its one mend: asked afresh (264)"
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "behaviour", None)
    assert code == 1 and "not a mend for behaviour" in out["refusals"][0], out
    assert len(calls) == 1, "refused before any session"

    (reviews / "behaviour.md").write_text(
        "VERDICT: CHANGES\n- CHANGE: README.md:1: keep both\n\n## Evidence\n$ true\nexit: 0\n",
        encoding="utf-8",
    )
    _recorded(reviews / "behaviour.md")
    # 111: an answer naming no change of the landing round says which round: land-1, not round 1.
    (reviews / "verified.md").write_text("- KEPT: behaviour: C9: made up\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert any("C9, which no change of land-1 is" in p for p in out["problems"]), out
    assert not any("round 1" in p for p in out["problems"]), out
    (reviews / "verified.md").write_text("- **KEPT:** behaviour: C1: keep both\n", encoding="utf-8")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"]) == ("mend", ["arbiter"]), out
    assert "reviews/land-1/verified.md" in out["problems"][0], out
    (folder / "runs" / "arbiter.sessions").write_text("s-v\n", encoding="utf-8")
    calls = _replies(monkeypatch, "- DROPPED: behaviour: C1: README.md:1: keep both — it does\n")
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-mend", "arbiter", None)
    assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/verified.md"), out
    assert calls[0][-2:] == ["--resume", "s-v"] and "- KEPT: <role>: C<n>:" in calls[0][2]
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert out["next"] == "pass", out


@needs_uv
def test_a_landing_round_reasks_once_then_stops(tmp_path, capsys, monkeypatch) -> None:
    """264 R8: a landing reply still unread after its one mend is `reask`, counted apart from every
    build round's; `land-reask` runs that role in a fresh session, writes over its reply under
    `reviews/land-<n>/`, records the landing step `mend`, and is refused out of turn, a second
    time, or under autopilot; after it, the round stops naming `/sdlc:ship`."""
    root, tree = _landing(tmp_path, capsys)
    folder = _folder(tree)
    reply = folder / "reviews" / "land-1" / "behaviour.md"
    reply.write_text(NO_EXIT, encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    mended = folder / "runs" / "mended"
    mended.write_text("behaviour 1\nbehaviour 1 reask\n", encoding="utf-8")
    # The fresh session runs nothing its reply cites, so the reply is still unread after it (280).
    calls = _replies(monkeypatch, NO_EXIT, ran="")
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert code == 1 and "not a reask for behaviour" in out["refusals"][0], "its mend is left"
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"], out["reask"]) == ("mend", ["behaviour"], []), out
    with mended.open("a", encoding="utf-8", newline="\n") as f:
        f.write("behaviour land-1\n")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"], out["reask"]) == ("reask", [], ["behaviour"]), out
    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert code == 1 and "autopilot never asks one" in out["refusals"][0] and not calls
    monkeypatch.setattr(factory, "autopilot_running", lambda r: False)
    sessions = folder / "runs" / "reviewer-behaviour.sessions"
    before = sessions.read_text(encoding="utf-8") if sessions.is_file() else None
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/behaviour.md"), out
    [argv] = calls
    assert "--session-id" in argv and "--resume" not in argv
    assert "Review landing round 1" in argv[argv.index("-p") + 1]
    step = factory.run_records.read_land_step(
        (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    assert step["step"] == "mend", step
    assert mended.read_text(encoding="utf-8").splitlines()[-1] == "behaviour land-1 reask"
    assert (sessions.read_text(encoding="utf-8") if sessions.is_file() else None) == before
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
    assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
    assert "/sdlc:ship 001" in out["problems"][-1], out["problems"]
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    assert code == 1 and "not a reask for behaviour" in out["refusals"][0] and len(calls) == 1


def test_the_landing_loop_names_its_mend() -> None:
    """109 R14, 147: the landing's loop runs `land-mend` for each role `land-verdicts` names."""
    assert factory.train.RUN_STEPS["mend"] == (
        ("agent", "{change}", "--task", "land-mend", "--role", "{role}"),
    )


def _bound(root: Path, moves: int) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text(f"[land]\nmoves = {moves}\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"land.moves = {moves}")


def _behind_by(root: Path, n: int, start: int = 0) -> None:
    """The base branch moves on by `n` commits, the first of them editing README.md's last line,
    which the change's first line leaves alone."""
    for k in range(start, start + n):
        if k == 0:
            (root / "README.md").write_text("one\ntwo\nthree, said main\n", encoding="utf-8")
            _git(root, "commit", "-q", "-am", "main edits README")
        else:
            _move(root, k)


def _behind_entry(root: Path, capsys) -> dict:
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0, batch
    return batch["batch"][0]


@needs_uv
def test_a_far_behind_change_signals_behind(tmp_path, capsys) -> None:
    """289 R1: a change 19 commits behind the base (bound 20) has no `behind` signal; at 25 it
    has one, naming the count, a path both changed, and `leave one out`, so the batch isn't clear;
    and `land-check`'s `signal_kinds` names it."""
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _behind_by(root, 19)
    entry = _behind_entry(root, capsys)
    assert "behind" not in entry["signal_kinds"], entry["signals"]
    _behind_by(root, 6, start=19)
    entry = _behind_entry(root, capsys)
    assert entry["change"] == tree.name and "behind" in entry["signal_kinds"], entry
    said = entry["signals"][entry["signal_kinds"].index("behind")]
    assert "25 commits behind main" in said and "README.md" in said, said
    assert factory.landing.BEHIND_SAID in said, said
    # 580 R8: a conflict git can't settle goes to the landing agent, never to the person.
    behind_said = factory.landing.BEHIND_SAID
    assert "landing agent" in behind_said and "reviewed again" in behind_said, behind_said
    assert "by hand" not in behind_said, behind_said
    assert "elsewhere-" not in said, "only the paths both sides changed"
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is False
    assert "behind" in factory.landing.SIGNAL_KINDS


@needs_uv
def test_a_change_below_the_bound_is_never_compared_with_its_base(tmp_path, monkeypatch) -> None:
    """817 R12: a change 0 and then 3 commits behind the base, with a bound of 20: `_behind_base()`
    gives its count and no shared paths, and neither it nor `change_entry()` asks git for the merge
    base or the paths the base changed; no `behind` signal is raised."""
    root = _repo(tmp_path)
    tree = _ready(root, "near", "near's one")
    cfg = factory.load_config(root)[0]
    assert cfg["land"]["behind"] == 20
    [r] = factory.parking.ready(root)

    def compared(calls: list[tuple[str, ...]]) -> list[tuple[str, ...]]:
        return [c for c in calls if ("merge-base" in c and "refs/heads/main" in c)
                or ("--name-only" in c and c[-1] == "refs/heads/main")]  # fmt: skip

    for n in (0, 3):
        _behind_by(root, n)
        calls = git_calls(monkeypatch)
        assert factory.landing._behind_base(tree, "main", 20) == (n, [])
        entry = factory.landing.change_entry(r, cfg, probe=False)
        assert not compared(calls), calls
        assert "behind" not in entry["signal_kinds"], entry["signals"]


@needs_uv
def test_the_bring_up_reads_only_how_far_behind(tmp_path, monkeypatch) -> None:
    """693 R20: `train._bring_up_behind()` reads each change's count behind the base
    (`landing._behind_count()`) and never the paths both changed, a `diff --name-only`."""
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _behind_by(root, 3)
    calls = git_calls(monkeypatch)
    state = {"changes": {tree.name: {}}}
    picked = [{"change": tree.name, "worktree": str(tree)}]
    out = factory.train._bring_up_behind(root, {"land": {"behind": 20}}, state, picked, "main")
    assert out == ({}, {}, {}, []), out
    assert any("rev-list" in c and "--count" in c for c in calls), calls
    assert not any("diff" in c and "--name-only" in c for c in calls), calls


@needs_uv
def test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack(tmp_path, capsys):
    """415: the landing's question names bringing a far-behind change up to date; `train
    --begin`, after the yes, does it by `fresh`'s own move, so the change sits on today's base,
    its uncommitted work carried, before the train first stacks or commits it."""
    L = factory.train
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _behind_by(root, 25)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert code == 0 and batch["batch"][0]["behind"] is True, batch
    question = batch["details"]
    assert "its far-behind changes brought up to date on main before its first stack" in question
    asked_about(factory, root, ["001"])
    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 0 and out["state"] == "begun" and out["left_out"] == [], out
    assert list(out["brought_up"]) == [tree.name], out
    assert _git(tree, "merge-base", "HEAD", "main") == _git(root, "rev-parse", "main")
    carried = (tree / "README.md").read_text(encoding="utf-8")
    assert carried == "stale's one\ntwo\nthree, said main\n", "its work carried onto main's"
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"], out["ejected"]) == ("commit", tree.name, []), out


def _far_conflict(root: Path) -> Path:
    """A ready change 25 commits behind main, main having edited the line its work edits, so git
    can't bring it up to date: its worktree."""
    stale = _ready(root, "stale", "stale's one")
    (root / "README.md").write_text("main's one\ntwo\nthree\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "main edits the same line")
    for k in range(1, 25):
        _move(root, k)
    return stale


def _kept_to_resolve(root: Path, stale: Path, capsys, monkeypatch, by: str = "person") -> dict:
    """`train --begin` over the far-behind `stale` alone, no agent allowed to run, then `land` and
    the stack the reading names: the stack's output, its conflict met. By the person, a question
    is recorded first where none unused covers it (843: an answer begins one train)."""
    L = factory.train
    if by == "person":
        asked_about(factory, root, ["001"])
    with monkeypatch.context() as patched:
        patched.setattr(factory, "cmd_agent", lambda *a, **k: pytest.fail("no agent at begin"))
        code, out = _run(capsys, L.cmd_train, root, begin=["001"], by=by)
    assert code == 0 and out["state"] == "begun", out
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"], out["ejected"]) == ("commit", stale.name, []), out
    code, out = _run(capsys, factory.landing.cmd_land, stale, "001", by)
    assert (code, out["state"]) == (0, "committed"), out
    code, reading = _run(capsys, L.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("stack", stale.name), reading
    assert reading["onto"] == _git(root, "rev-parse", "main"), "onto the base's tip"
    code, out = _run(capsys, L.cmd_resolve, stale, "001", False, onto=reading["onto"])
    assert (code, out["state"], out["conflicted"]) == (0, "conflict", ["README.md"]), out
    return out


@needs_uv
def test_a_far_behind_change_git_cant_bring_up_stays_in_the_train(
    tmp_path, capsys, monkeypatch
) -> None:
    """580 R1, R2: a far-behind change whose conflict git can't settle stays in the train: begin
    aborts the move as `fresh` does, leaves its branch and worktree as they were, ejects nothing
    and lists it under `to_resolve`, never `left_out`, a batch of it alone beginning. No agent
    runs at begin; its landing commit is made on the base it had, and its first stack onto the
    base's tip meets the conflict, which the reading hands to the resolver."""
    L = factory.train
    root = _repo(tmp_path)
    stale = _far_conflict(root)
    head, old = _git(stale, "rev-parse", "HEAD"), _git(stale, "merge-base", "HEAD", "main")
    with monkeypatch.context() as patched:
        patched.setattr(factory, "cmd_agent", lambda *a, **k: pytest.fail("no agent at begin"))
        asked_about(factory, root, ["001"])
        code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 0 and out["state"] == "begun", out
    assert out["brought_up"] == {} and out["left_out"] == [], out
    assert [o["change"] for o in out["to_resolve"]] == [stale.name], out
    reason = out["to_resolve"][0]["reason"]
    assert "conflicts with main in README.md" in reason, reason
    assert "first stack" in reason and "landing agent" in reason and "again" in reason, reason
    train = factory.read_train(root)
    assert train["changes"][stale.name]["ejected"] is None and train["ejections"] == [], train
    assert _git(stale, "rev-parse", "HEAD") == head, "never moved"
    assert not factory._rebasing(stale), "the move aborted"
    assert (stale / "README.md").read_text(encoding="utf-8").startswith("stale's one\n")
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"], out["ejected"]) == ("commit", stale.name, []), out
    code, out = _run(capsys, factory.landing.cmd_land, stale, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(stale, "merge-base", "HEAD", "main") == old, "committed on the base it had"
    code, reading = _run(capsys, L.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("stack", stale.name), reading
    assert reading["onto"] == _git(root, "rev-parse", "main"), "onto the base's tip"
    code, out = _run(capsys, L.cmd_resolve, stale, "001", False, onto=reading["onto"])
    assert (code, out["state"], out["conflicted"]) == (0, "conflict", ["README.md"]), out
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"], out["files"]) == ("resolve", stale.name, ["README.md"])


@needs_uv
def test_a_far_behind_conflict_is_reviewed_again_before_it_closes(
    tmp_path, capsys, monkeypatch
) -> None:
    """580 R3: the kept change's resolution takes the stack's own path: `resolve --continue`
    marks the round the stack opened as resolved, and the reading names that round's review, and
    never `close`, until every reviewer at the run's depth passes it; landed `--by auto`, `land
    --close` refuses it until then too."""
    L = factory.train
    root = _repo(tmp_path)
    stale = _far_conflict(root)
    stacked = _kept_to_resolve(root, stale, capsys, monkeypatch, by="auto")
    resolved = "stale's one, and main's\ntwo\nthree\n"
    (stale / "README.md").write_text(resolved, encoding="utf-8")
    code, out = _run(capsys, L.cmd_resolve, stale, "001", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert _git(stale, "rev-parse", "HEAD^") == _git(root, "rev-parse", "main"), "stacked"
    folder = stale / ".sdlc" / "work" / stale.name
    marker = (folder / "runs" / "land-resolved").read_text(encoding="utf-8").splitlines()
    assert marker == [f"land-{stacked['round']}", "README.md"], marker
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"]) == ("review", stale.name), out
    assert set(out["verdict"]["missing"]) == set(REVIEWED)
    code, out = _run(capsys, factory.landing.cmd_land_close, stale, "001")
    assert code == 1 and "no landing review has passed it" in out["refusals"][0], out
    reviews = folder / "reviews" / f"land-{stacked['round']}"
    for role in REVIEWED:
        evidence = "\n\n## Evidence\n$ true\nexit: 0\n" if role == "behaviour" else "\n"
        (reviews / f"{role}.md").write_text(f"VERDICT: PASS{evidence}", encoding="utf-8")
        _recorded(reviews / f"{role}.md")
    code, out = _run(capsys, factory.landing.cmd_land_verdicts, stale, "001")
    assert out["next"] == "pass", out
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"]) == ("close", stale.name), out


@needs_uv
def test_a_begin_move_refused_otherwise_is_left_out(tmp_path, capsys, monkeypatch) -> None:
    """580 R4: every other refusal of begin's move (`base` not running or refusing as not
    resolvable, `resolve` refusing, `resolve --abort` refusing) is `refused`, and leaves the change
    out from the start, ejected on a refusal with its reason, as before; the rest begin."""
    stands = {
        "base didn't run": {"base": None},
        "base not resolvable": {"base": {"action": "refused", "resolvable": False,
                                         "reason": "a merge under way"}},
        "resolve refused": {"base": {"action": "refused", "resolvable": True},
                            "resolve": {"state": "refused", "reason": "dirty"}},
        "abort refused": {"base": {"action": "refused", "resolvable": True},
                          "resolve": {"state": "conflict", "conflicted": ["README.md"]},
                          "--abort": {"state": "refused", "reason": "no rebase"}},
    }  # fmt: skip
    for kind, said in stands.items():
        with monkeypatch.context() as patched:
            patched.setattr(factory, "_sdlc", lambda args, cwd, said=said, **more: (
                1, said["--abort" if "--abort" in args else args[0]], "it didn't run"
            ))  # fmt: skip
            state, undo, why, _ = factory.fresh_branch(tmp_path, "001-stale", "main")
        assert (state, undo) == ("refused", None) and why, (kind, state, why)
    L = factory.train
    root = _repo(tmp_path)
    stale = _far_conflict(root)
    late = _ready(root, "late", "late's one")
    why = "sdlc.py base refused: a merge under way"
    monkeypatch.setattr(factory, "fresh_branch", lambda tree, name, base: (
        ("refused", None, why, None) if name == stale.name else ("current", None, None, None)
    ))  # fmt: skip
    asked_about(factory, root, ["001", "002"])
    code, out = _run(capsys, L.cmd_train, root, begin=["001", "002"], by="person")
    assert code == 0 and out["to_resolve"] == [], out
    assert [o["change"] for o in out["left_out"]] == [stale.name], out
    code, out = _run(capsys, L.cmd_train, root)
    assert (out["next"], out["change"]) == ("commit", late.name), out
    assert [(e["change"], e["cause"]) for e in out["ejected"]] == [(stale.name, "refusal")], out
    assert why in out["ejected"][0]["reason"], out


@needs_uv
def test_a_kept_far_behind_change_stops_where_it_was(tmp_path, capsys, monkeypatch) -> None:
    """580 R6: a kept change's move is recorded as never made, so `--stop` offers no undo of it:
    stopped straight after begin it is where begin found it; stopped mid-stack, back at its
    landing commit, `pre`."""
    L = factory.train
    root = _repo(tmp_path)
    stale = _far_conflict(root)
    head = _git(stale, "rev-parse", "HEAD")
    asked_about(factory, root, ["001"])
    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 0 and [o["change"] for o in out["to_resolve"]] == [stale.name], out
    moved = factory.read_train(root)["changes"][stale.name]["moved"]
    assert (moved["from"], moved["state"], moved["undo"]) == (head, "refused", None), moved
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    assert "moved_undo" not in out["put_back"][0], out
    assert _git(stale, "rev-parse", "HEAD") == head, "where begin found it"
    _kept_to_resolve(root, stale, capsys, monkeypatch)
    landed = L._landing_commit(stale, stale.name)
    assert landed is not None
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    assert "moved_undo" not in out["put_back"][0], out
    assert not factory._rebasing(stale)
    # Its landing commit, the stop's record amended in: on the base it had, its work on it.
    assert L._landing_commit(stale, stale.name) == _git(stale, "rev-parse", "HEAD")
    assert _git(stale, "rev-parse", "HEAD^") == _git(stale, "rev-parse", f"{landed}^")
    assert _git(stale, "show", "HEAD:README.md").startswith("stale's one\n")


@needs_uv
def test_a_change_left_out_at_begin_records_its_stop(tmp_path, capsys, monkeypatch) -> None:
    """583: a change `train --begin` leaves out records the stop every other ejection records, in
    its `runs/land-step.md`: an `eject` after `begin` (never the step its last landing left), its
    problem the reason and the way on; and one `runs/ejections.jsonl` row, cause `refusal`, naming
    the train. A begin that refuses outright records nothing."""
    L = factory.train
    root = _repo(tmp_path)
    stale = _ready(root, "stale", "stale's one")
    folder = _folder(stale)
    _behind_by(root, 25, start=1)
    why = "sdlc.py base refused: it broke"
    monkeypatch.setattr(factory, "fresh_branch", lambda *a, **k: ("refused", None, why, None))
    asked_about(factory, root, ["001"])
    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 1, out
    assert factory.run_records.read_land_stop(folder) is None, "a refused begin records nothing"
    assert not (folder / factory.run_records.EJECTIONS).exists()
    # What an earlier landing left, as 555's read: never the step this stop names.
    earlier = {"step": "recheck", "round": 1, "moves": 0, "limit": 3}
    (folder / "runs").mkdir(exist_ok=True)
    (folder / factory.run_records.LAND_STEP).write_text(
        factory.land_step_text(earlier, "2000-01-01T00:00:00Z"), encoding="utf-8", newline="\n"
    )
    _ready(root, "late", "late's one")
    asked_about(factory, root, ["001", "002"])
    code, out = _run(capsys, L.cmd_train, root, begin=["001", "002"], by="person")
    assert code == 0 and [o["change"] for o in out["left_out"]] == [stale.name], out
    stop = factory.run_records.read_land_stop(folder)
    assert stop is not None and stop["after"] == factory.run_records.BEGIN_AFTER, stop
    assert stop["after"] == "begin", "AFTER_RE reads it"
    said = stop["problems"][0]
    assert said.startswith("left out of the train: couldn't be brought up to date on main"), said
    assert why in said and said.endswith(
        "bring it up to date with /sdlc:ship 001 from its worktree or sdlc.py resolve; then "
        "/sdlc-factory:land 001"
    ), said
    rows = (folder / factory.run_records.EJECTIONS).read_text(encoding="utf-8").splitlines()
    began = factory.read_train(root)["began"]
    assert [(json.loads(r)["cause"], json.loads(r)["train"]) for r in rows] == [
        ("refusal", began)
    ], rows


@needs_uv
def test_a_begin_killed_after_a_move_leaves_its_undo(tmp_path, capsys, monkeypatch) -> None:
    """422: `train --begin` records a far-behind change's pre-move commit and its undo in the
    train state before it moves the branch, so a begin killed between the move and the state
    write leaves the record; its undo restores the original commit, work carried; and `--stop`,
    which can't put back a change with no landing commit before its move, names that undo."""
    L = factory.train
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _behind_by(root, 25, start=1)  # main touches nothing the work does, so `reset --keep` can
    head = _git(tree, "rev-parse", "HEAD")
    moving = factory.fresh_branch

    def killed(*args, **kwargs):
        moving(*args, **kwargs)
        raise KeyboardInterrupt("killed after the move")

    monkeypatch.setattr(factory, "fresh_branch", killed)
    with pytest.raises(KeyboardInterrupt):
        asked_about(factory, root, ["001"])
        L.cmd_train(root, begin=["001"], by="person")
    capsys.readouterr()
    assert _git(tree, "rev-parse", "HEAD") == _git(root, "rev-parse", "main"), "it moved"
    moved = factory.read_train(root)["changes"][tree.name]["moved"]
    assert moved["from"] == head, moved
    assert moved["undo"] == f"git -C {tree} reset --keep {head}", moved
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["put_back"][0]["moved_undo"] == moved["undo"], out
    _git(tree, "reset", "--keep", head)
    assert _git(tree, "rev-parse", "HEAD") == head, "the undo restores the original commit"
    assert (tree / "README.md").read_text(encoding="utf-8").startswith("stale's one\n")


@needs_uv
def test_a_put_back_returns_a_moved_change_to_before_its_move(tmp_path, capsys) -> None:
    """422: a change an earlier train put back at its landing commit, far behind by the next
    train, is moved by that train's begin, and its stop puts it back at the commit it had before
    the move, not the moved one."""
    L = factory.train
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _train(root, capsys, [tree], by="person")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    landed = _git(tree, "rev-parse", "HEAD")
    assert _git(tree, "status", "--porcelain") == "", "put back clean"
    _behind_by(root, 25)
    asked_about(factory, root, ["001"])
    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 0 and out["brought_up"] == {tree.name: "rebased"}, out
    mine = factory.read_train(root)["changes"][tree.name]
    assert mine["relanded"] is True and mine["moved"]["from"] == landed, mine
    assert _git(tree, "rev-parse", "HEAD") != landed, "moved onto main"
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    assert _git(tree, "rev-parse", "HEAD") == landed, "back where it was before the move"
    assert "moved_undo" not in out["put_back"][0], "the move is undone: no undo to offer"


@needs_uv
def test_a_stop_offers_no_undo_that_would_drop_a_landed_commit(tmp_path, capsys) -> None:
    """422: a far-behind change moved with its work uncommitted, then committed by `land`, is
    put back at that landing commit, the only commit holding its work; `--stop` offers no reset
    to the commit before the move, which would take the work off the branch."""
    L = factory.train
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _behind_by(root, 25, start=1)
    asked_about(factory, root, ["001"])
    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 0 and out["brought_up"] == {tree.name: "fast-forwarded"}, out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    code, out = _run(capsys, L.cmd_train, root)
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    assert "moved_undo" not in out["put_back"][0], out
    assert L._landing_commit(tree, tree.name) is not None, "still its landing commit"
    shown = _git(tree, "show", "HEAD:README.md")
    assert shown.startswith("stale's one\n"), "its work stays on its landing commit"


@needs_uv
def test_a_stop_straight_after_land_offers_no_undo(tmp_path, capsys) -> None:
    """426 (nit 2026-12-17-19): the same moved change stopped straight after `land`, with no
    train step between to record its `pre`, so only its landing commit (`_landing_commit()`)
    tells `_train_stop()` it is committed: no undo is offered, and its work stays put."""
    L = factory.train
    root = _repo(tmp_path)
    tree = _ready(root, "stale", "stale's one")
    _behind_by(root, 25, start=1)
    asked_about(factory, root, ["001"])
    code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
    assert code == 0 and out["brought_up"] == {tree.name: "fast-forwarded"}, out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    mine = factory.read_train(root)["changes"][tree.name]
    assert not mine.get("pre") and mine["moved"].get("undo"), "only the landing commit says so"
    code, out = _run(capsys, L.cmd_train, root, stop=True)
    assert code == 0 and out["state"] == "stopped", out
    assert "moved_undo" not in out["put_back"][0], out
    assert _git(tree, "show", "HEAD:README.md").startswith("stale's one\n"), "its work stays"


def test_the_behind_bound_is_the_base_branchs(tmp_path) -> None:
    """289 R2: `[land] behind` is read from the base branch alone, a whole number above 0,
    default 20; a change's own is never read, and a bad value warns and leaves the default."""
    root = _repo(tmp_path)
    assert factory.load_config(root)[0]["land"]["behind"] == 20, "the default"
    _git(root, "checkout", "-q", "-b", "change")
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "factory.toml").write_text("[land]\nbehind = 5\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a change lowers its own bound")
    assert factory.load_config(root)[0]["land"]["behind"] == 20, "never the change's own"
    _git(root, "checkout", "-q", "main")
    for bad in ("0", "true", '"5"'):
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "factory.toml").write_text(f"[land]\nbehind = {bad}\n", "utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"land.behind = {bad}")
        cfg, warnings = factory.load_config(root)
        assert cfg["land"]["behind"] == 20, bad
        assert any("land.behind" in w for w in warnings), (bad, warnings)
    (root / ".sdlc" / "factory.toml").write_text("[land]\nbehind = 5\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "land.behind = 5")
    assert factory.load_config(root)[0]["land"]["behind"] == 5


def test_a_check_joining_lines_survives_a_rewrap(tmp_path, capsys) -> None:
    """289 R15, 652 R1: on a prose file whose phrase a rewrap split across two lines, the check
    written to the template's rule (its own phrase example, whitespace a class) passes through the
    runner `sdlc.py accept` uses, and the single-line grep of the same phrase fails: the rule does
    what it says."""
    template = (ROOT / "templates" / "checks.md").read_text(encoding="utf-8")
    rule = next(ln for ln in template.splitlines() if "a rewrap can split" in ln)
    example = re.search(r"`(grep -qzE .+?)`", rule).group(1)
    phrase = "a phrase that wraps"
    joined = example.replace("<file>", "NOTES.md").replace(
        "a[[:space:]]+b", phrase.replace(" ", "[[:space:]]+")
    )
    root = _repo(tmp_path)
    (root / "NOTES.md").write_text("- This is a phrase that\n  wraps across two lines.\n", "utf-8")
    _git(root, "add", "NOTES.md")
    _git(root, "commit", "-q", "-m", "notes")
    assert sdlc.cmd_new(root, "rewrap", 1, None, worktree=True) == 0
    tree = next((root / ".claude" / "worktrees").iterdir())
    (_folder(tree) / "checks.md").write_text(
        "# Checks\n\n> Acceptance checks.\n\n"
        f"## Joined\n\n```sh\n{joined}\n```\n\n"
        f"## One line\n\n```sh\ngrep -qF '{phrase}' NOTES.md\n```\n",
        encoding="utf-8",
    )
    capsys.readouterr()
    code = sdlc.cmd_accept(tree, "001")
    out = json.loads(capsys.readouterr().out)
    passed = {c["name"]: c["passed"] for c in out["checks"]}
    assert passed == {"Joined": True, "One line": False}, out
    assert code == 1


def _agents_sections(text: str) -> list[str]:
    """findings.md's sections a factory role raised, as written."""
    sections = ["## " + s for s in text.split("\n## ")[1:]]
    return [s for s in sections if any(f"\nBy: {r}" in s for r in factory.run_records.REVIEWERS)]


@needs_uv
def test_a_landing_writes_its_rounds_findings_into_its_commit(tmp_path, capsys) -> None:
    """127: `land --close` writes the landing rounds' findings into findings.md beside carry's,
    in the same shape, each `Class:` naming its landing round, before the record is amended in: a
    kept change `fixed`, a dropped one `wrong` with the arbiter's why, a pre-existing problem
    `recorded`, each once, and one a build round raised too only once. A rerun (the base moved)
    changes none of the agents' sections, ship's own stays, and the commit has no
    `Sdlc-Findings`."""
    root = _gated(tmp_path)
    tree = _ready(root, "late", "late's one")
    folder = _folder(tree)
    old = "README.md:3: an old fault"
    (folder / "reviews" / "round-1" / "behaviour.md").write_text(
        _verdict("behaviour") + f"- PREEXISTING: {old}\n", encoding="utf-8"
    )
    _recorded(folder / "reviews" / "round-1" / "behaviour.md")
    assert _run(capsys, factory.cmd_carry, tree, "001")[1]["findings"] == 1
    ship = (
        "## F9. [important] [correctness] Ship's own\n\nEvidence: README.md:1\nClass: logic\n"
        "Disposition: fixed"
    )
    path = folder / "findings.md"
    path.write_text(path.read_text(encoding="utf-8").rstrip("\n") + "\n\n" + ship + "\n")
    _move(root, 1)
    out = _stack(root, tree, capsys, "person")
    assert (out["state"], out["round"]) == ("stacked", 1), out
    kept, dropped, pre = "README.md:1: says late", "README.md:2: two is wrong", "README.md:9: slow"
    land = folder / "reviews" / "land-1"
    (land / "behaviour.md").write_text(
        _verdict("behaviour", "CHANGES", (kept, dropped))
        + f"- PREEXISTING: {pre}\n- PREEXISTING: {old}\n",
        encoding="utf-8",
    )
    _recorded(land / "behaviour.md")
    (land / "verified.md").write_text(
        f"- KEPT: behaviour: {kept}\n- DROPPED: behaviour: {dropped} — not in the code\n",
        encoding="utf-8",
    )

    _move(root, 2)
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert (code, out.get("state")) == (0, "moved"), out
    rel = f".sdlc/work/{tree.name}/findings.md"
    first = _git(tree, "show", f"HEAD:{rel}")
    assert _git(tree, "status", "--porcelain") == "", "the findings are in the commit"
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] == "stack", reading
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto=reading["onto"])
    assert (code, out["state"], out["round"]) == (0, "stacked", 2), out
    _pass_behaviour(folder, 2)
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out

    landed = _git(root, "show", f"main~1:{rel}")
    # Kept in the last landing round, with none after it, it was never claimed fixed; once round
    # 2 passes, it is. Nothing else changes.
    before = [s.replace("Disposition: recorded", "Disposition: fixed") if kept in s else s
              for s in _agents_sections(first)]  # fmt: skip
    assert _agents_sections(landed) == before, "a rerun rewrites only what moved"
    assert (
        f"{kept}\n\nEvidence: README.md:1\nClass: behaviour review, landing round 1\n"
        "Disposition: recorded" in first
    )
    assert ship in landed, "ship's own section is kept as written"
    found = [
        (e["disposition"], e["class"], e["reason"])
        for e in sdlc._findings_from_text(landed)[0]
        if e["by"] == "behaviour"
    ]
    assert found == [
        ("recorded", "behaviour review, round 1", None),
        ("fixed", "behaviour review, landing round 1", None),
        ("wrong", "behaviour review, landing round 1", "not in the code"),
        ("recorded", "behaviour review, landing round 1", None),
    ], found
    for text in (kept, dropped, pre, old):
        assert landed.count(text.split(": ", 1)[1]) == 2, f"{text}: its heading and line, once"
    assert sdlc._findings_from_text(landed)[1] == [], "it reads as sdlc reads it"
    assert "Sdlc-Findings" not in _git(root, "log", "-1", "--format=%B", "main~1")


@needs_uv
def test_a_move_racing_close_reads_as_moved(tmp_path, capsys, monkeypatch) -> None:
    """R4: the base moves after the train's check and before close's merge, so close refuses. The
    landing reads the base's tip again and says `moved`, never matching close's words."""
    root = _repo(tmp_path)
    tree = _ready(root, "raced", "raced's one")
    reading = _stack(root, tree, capsys)
    assert reading["next"] == "close", reading
    real = factory._sdlc

    def racing(args: list[str], cwd: Path):
        if args[0] == "close":
            _move(root, 1)
            return 1, {"refusals": ["anything at all"], "done": []}, "anything at all"
        return real(args, cwd)

    monkeypatch.setattr(factory, "_sdlc", racing)
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert (code, out.get("state"), out.get("moves")) == (0, "moved", 1), out
    step = factory.run_records.read_land_step(
        _git(
            tree, "show", f"HEAD:.sdlc/work/{tree.name}/{factory.run_records.LAND_STEP.as_posix()}"
        )
    )
    assert (step["step"], step["moves"]) == ("stack", 1), "back to its stack, the move counted"
    monkeypatch.setattr(factory, "_sdlc", real)
    assert _run(capsys, factory.train.cmd_train, root)[1]["next"] == "stack", "onto the base anew"


@needs_uv
def test_a_train_follows_a_move_its_close_pulled_in(tmp_path, capsys) -> None:
    """685 R16: the remote's base moves after the train's check by more than the register, so
    `sdlc.py close` pulls it in and refuses. The train follows the move it finds there: `moved`,
    back to its stack, nothing landed and no stop recorded."""
    root = _repo(tmp_path)
    bare = tmp_path / "origin.git"
    _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
    _git(root, "remote", "add", "origin", str(bare))
    _git(root, "push", "-q", "origin", "main")
    tree = _ready(root, "raced", "raced's one")
    reading = _stack(root, tree, capsys)
    assert reading["next"] == "close", reading
    mate = tmp_path / "mate"
    _git(tmp_path, "clone", "-q", str(bare), str(mate))
    (mate / "theirs.txt").write_text("theirs\n", encoding="utf-8", newline="\n")
    _git(mate, "add", "theirs.txt")
    _git(mate, "commit", "-q", "-m", "a teammate's change")
    _git(mate, "push", "-q", "origin", "main")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert (code, out.get("state"), out.get("moves")) == (0, "moved", 1), out
    assert _git(root, "rev-parse", "main") == _git(mate, "rev-parse", "HEAD"), "the pull's move"
    step = factory.run_records.read_land_step(
        _git(
            tree, "show", f"HEAD:.sdlc/work/{tree.name}/{factory.run_records.LAND_STEP.as_posix()}"
        )
    )
    assert (step["step"], step["moves"]) == ("stack", 1), "back to its stack, no stop"
    assert tree.is_dir()
    assert _run(capsys, factory.train.cmd_train, root)[1]["next"] == "stack", "onto the base anew"


def _registered(root: Path) -> Path:
    """The scratch host's register, committed on the base branch."""
    register = root / ".sdlc" / "work" / "inbox.md"
    register.parent.mkdir(parents=True, exist_ok=True)
    register.write_text("# Inbox\n\n> The register.\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the register")
    return register


def _file_idea(root: Path, register: Path, n: int) -> None:
    """Another session files an idea: `inbox-commit`'s `File` commit, its JSON kept off stdout."""
    register.write_text(
        register.read_text(encoding="utf-8") + f"\n## [2026-10-02-{n}] [idea] Late {n}\n\nx\n",
        encoding="utf-8",
    )
    with contextlib.redirect_stdout(io.StringIO()):
        assert sdlc.cmd_inbox_commit(root) == 0


@needs_uv
def test_a_register_only_move_racing_close_closes_next(tmp_path, capsys, monkeypatch) -> None:
    """270 R5: an `inbox-commit` lands after the train's check and before close's merge, so close
    refuses. The landing follows it as a register-only move: `moved`, `register_only`, `moves`
    unchanged, and the next reading closes the same change, which then merges."""
    root = _repo(tmp_path)
    register = _registered(root)
    tree = _ready(root, "raced", "raced's one")
    reading = _stack(root, tree, capsys)
    assert reading["next"] == "close", reading
    real = factory._sdlc

    def racing(args: list[str], cwd: Path):
        if args[0] == "close":
            _file_idea(root, register, 1)
            return 1, {"refusals": ["anything at all"], "done": []}, "anything at all"
        return real(args, cwd)

    monkeypatch.setattr(factory, "_sdlc", racing)
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert (code, out) == (
        0, {"change": tree.name, "state": "moved", "register_only": True, "moves": 0}
    ), out  # fmt: skip
    monkeypatch.setattr(factory, "_sdlc", real)
    reading = _run(capsys, factory.train.cmd_train, root)[1]
    assert (reading["next"], reading["change"]) == ("close", tree.name), reading
    assert (reading["moves"], reading["register_moves"]) == (0, 1), reading
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out
    assert "Late 1" in register.read_text(encoding="utf-8")


@needs_uv
def test_a_register_only_move_outside_a_train_still_stops(tmp_path, capsys) -> None:
    """270 R8: outside a train, a base that moved by the register alone still stops the close:
    the train is what brings a change up to date."""
    root = _repo(tmp_path)
    register = _registered(root)
    tree = _ready(root, "alone", "alone's one")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "auto")[1]["state"] == "committed"
    _file_idea(root, register, 1)
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 1 and "moved since" in out["refusals"][0], out
    assert "was gated" in out["refusals"][0], out


def test_the_bound_on_following_main_is_the_base_branchs(tmp_path) -> None:
    """R5: `[land] moves` is read from the base branch's `factory.toml`: a change that sets its
    own gets the default, and a bad value is a warning and the default."""
    root = _repo(tmp_path)
    assert factory.load_config(root)[0]["land"]["moves"] == 3, "the default"
    _git(root, "checkout", "-q", "-b", "change")
    (root / ".sdlc").mkdir()
    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 10\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a change raises its own bound")
    assert factory.load_config(root)[0]["land"]["moves"] == 3, "never the change's own"
    _git(root, "checkout", "-q", "main")
    _bound(root, 0)
    cfg, warnings = factory.load_config(root)
    assert cfg["land"]["moves"] == 3 and any("land.moves" in w for w in warnings), warnings
    _bound(root, 2)
    assert factory.load_config(root)[0]["land"]["moves"] == 2


# ---------------------------------------------------------------- what no review read (104)


@needs_uv
@pytest.mark.parametrize("reviewed", [False, True], ids=["unreviewed", "reviewed"])
def test_an_unreviewed_patch_is_unreviewed_at_the_landing(tmp_path, reviewed) -> None:
    """456 R17: a done patch round's paths are unreviewed at the landing unless the round was
    reviewed, when its snapshot, newer than every build round's, is what the landing compares."""
    root = _repo(tmp_path)
    tree = _ready(root, "patched", "patched's one")
    folder = tree / ".sdlc" / "work" / tree.name
    cfg = factory.load_config(tree)[0]
    ask = factory.patch_path(folder, 1, "ask")
    text = f"ANSWER: D1\nBASE-TREE: {factory.worktree_tree(tree)}\n"
    factory._vouch(tree, folder, ask, text)
    ask.parent.mkdir(parents=True, exist_ok=True)
    ask.write_text(text, encoding="utf-8", newline="\n")
    (tree / "README.md").write_text("patched's one, patched\n", encoding="utf-8")
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md"], "running"
    ended = {"round": 1, "next": "done", "review": {"due": reviewed}}
    assert factory.patch_round._record_patch_end(tree, folder, ended) is None
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ([] if reviewed else ["README.md"])


def _patch_round(tree: Path, k: int, edits: dict[str, str], reviewed: bool, base: str = "") -> None:
    """Done patch round `k` of `tree`'s change, opened on the worktree as it stands (or on the
    tree `base` names), writing `edits` and ending reviewed or not, as `patch-verdicts --record`
    ends one."""
    folder = _folder(tree)
    ask = f"DIRECTION: R1\nBASE-TREE: {base or factory.worktree_tree(tree)}\n"
    factory._vouch(tree, folder, factory.patch_path(folder, k, "ask"), ask)
    factory.patch_path(folder, k, "ask").parent.mkdir(parents=True, exist_ok=True)
    factory.patch_path(folder, k, "ask").write_text(ask, encoding="utf-8", newline="\n")
    for path, text in edits.items():
        (tree / path).write_text(text, encoding="utf-8", newline="\n")
    ended = {"round": k, "next": "done", "review": {"due": reviewed}}
    assert factory.patch_round._record_patch_end(tree, folder, ended) is None


@needs_uv
def test_a_reviewed_patch_round_clears_only_what_it_changed_on_reviewed_content(tmp_path) -> None:
    """761 (2026-12-31-16): at `stage: test`, a reviewed patch round on another file leaves a
    path edited by hand after its last review in the signal; one on the edited path itself leaves
    it there too, having opened on content no review read; one whose opening tree won't read
    clears nothing; and one that opened on reviewed content clears what it changed."""
    root = _repo(tmp_path)
    tree = _ready(root, "patched", "patched's one")
    folder = _folder(tree)
    cfg = factory.load_config(tree)[0]
    (tree / "README.md").write_text("patched's one, by hand\n", encoding="utf-8", newline="\n")
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md"], "by hand"
    _patch_round(tree, 1, {"other.txt": "the round's\n"}, reviewed=True)
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md"], "another file"
    _patch_round(tree, 2, {"README.md": "patched's one, by the round\n"}, reviewed=True)
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md"], (
        "it opened on an edit no review read"
    )
    _patch_round(tree, 3, {"third.txt": "unread\n"}, reviewed=True, base="0" * 40)
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md", "third.txt"], (
        "a round whose opening tree won't read clears nothing"
    )
    _patch_round(tree, 4, {"other.txt": "the round's, again\n"}, reviewed=True)
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md", "third.txt"], (
        "other.txt opened on round 1's reviewed content"
    )


@needs_uv
def test_a_reviewed_round_clears_its_paths_where_git_converts_line_endings(tmp_path) -> None:
    """780 (2026-12-31-32): where `.gitattributes` has git store LF and check out CRLF, what git
    holds is read in the form a snapshot hashes, so a reviewed patch round still clears the path
    it changed, and a path at its tree's content hashes as it does on disk."""
    root = _repo(tmp_path)
    (root / ".gitattributes").write_text("*.md text eol=crlf\n", encoding="utf-8", newline="\n")
    _git(root, "add", "--", ".gitattributes")
    _git(root, "commit", "-q", "-m", "check out CRLF")
    tree = _ready(root, "crlf", "crlf's one")
    folder = _folder(tree)
    cfg = factory.load_config(tree)[0]
    (tree / "README.md").write_bytes(b"crlf's one\r\ntwo\r\nthree\r\n")
    _resnap(tree)
    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "as reviewed"
    at = factory.landing._hashes_at(tree, factory.worktree_tree(tree), ["README.md"])
    assert at == factory._tree_hashes(tree, "main", ["README.md"]), "one form on both sides"
    _patch_round(tree, 1, {"README.md": "crlf's one, by the round\r\n"}, reviewed=True)
    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "the reviewed round's own"


@needs_uv
def test_a_put_back_change_keeps_an_edit_a_reviewed_round_opened_on(tmp_path, capsys) -> None:
    """761: on a change a train put back, its landing commit made, a reviewed patch round that
    opened on a path edited since the commit leaves that path in the signal; one that opened on
    the commit's own content clears it."""
    root = _repo(tmp_path)
    tree = _ready(root, "patched", "patched's one")
    folder = _folder(tree)
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    (tree / "README.md").write_text("patched's one, by hand\n", encoding="utf-8", newline="\n")
    _patch_round(tree, 1, {"README.md": "patched's one, by the round\n"}, reviewed=True)
    assert factory.landing.patch_unreviewed(tree, folder) == ["README.md"], "opened on the edit"
    _patch_round(tree, 2, {"other.txt": "reviewed\n"}, reviewed=True)
    assert factory.landing.patch_unreviewed(tree, folder) == ["README.md"], (
        "other.txt opened on the commit"
    )


@needs_uv
def test_a_put_back_changes_unreviewed_patch_is_a_signal(tmp_path, capsys) -> None:
    """519 R5: on a change whose landing commit is made, as a train that put it back leaves it, a
    done patch round that ran no review gives `changed since its last review:` for its own paths,
    until `land` amends it in. A file the base ignores and the branch's older rules don't is in
    neither the signal nor the commit: it stays in the worktree, and is no stray to a later round
    it was there before. A reviewed round that opened on what an unreviewed one changed leaves
    the path in the signal (761), as its reviewers read only its own edit; a round whose ask
    record won't read gives `no snapshot`."""
    root = _repo(tmp_path)
    tree = _ready(root, "patched", "patched's one")
    folder = _folder(tree)
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    (root / ".gitignore").write_text(".claude/worktrees/\nout/\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main ignores out/")

    def patched(k: int, text: str, reviewed: bool) -> None:
        ask = f"DIRECTION: R1\nBASE-TREE: {factory.worktree_tree(tree)}\n"
        ask += "UNTRACKED: out/gate.log\n" if (tree / "out" / "gate.log").exists() else ""
        factory._vouch(tree, folder, factory.patch_path(folder, k, "ask"), ask)
        factory.patch_path(folder, k, "ask").write_text(ask, encoding="utf-8", newline="\n")
        (tree / "patched.txt").write_text(text, encoding="utf-8", newline="\n")
        (tree / "out").mkdir(exist_ok=True)
        (tree / "out" / "gate.log").write_text(text, encoding="utf-8")
        ended = {"round": k, "next": "done", "review": {"due": reviewed}}
        assert factory.patch_round._record_patch_end(tree, folder, ended) is None

    def unreviewed() -> list[str]:
        entry = _run(capsys, factory.landing.cmd_land_check, root, [])[1]["batch"][0]
        kinds = zip(entry["signals"], entry["signal_kinds"], strict=True)
        return [s for s, kind in kinds if kind == "unreviewed"]

    assert unreviewed() == [], "landed, no patch round"
    patched(1, "said more\n", reviewed=False)
    assert unreviewed() == ["changed since its last review: patched.txt"]
    ask = factory.patch_path(folder, 1, "ask")
    kept = ask.read_text(encoding="utf-8")
    garbled = kept + "not a line it holds\n"
    factory._vouch(tree, folder, ask, garbled)
    ask.write_text(garbled, encoding="utf-8", newline="\n")
    assert unreviewed() == ["no snapshot of its last review"], "a round that won't read asks"
    factory._vouch(tree, folder, ask, kept)
    ask.write_text(kept, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "changed since its last review: patched.txt" in out["refusals"][0], out

    def amended(k: int, text: str) -> None:
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert _git(tree, "show", "HEAD:patched.txt") == text
        assert "out/gate.log" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
        assert (tree / "out" / "gate.log").is_file(), "left where it is"
        record = factory.patch_path(folder, k, "amended")
        assert record.read_text(encoding="utf-8") == "patched.txt\n"

    amended(1, "said more")
    assert unreviewed() == [], "amended in"

    patched(2, "said again\n", reviewed=False)
    assert unreviewed() == ["changed since its last review: patched.txt"]
    patched(3, "said it better\n", reviewed=True)
    assert unreviewed() == ["changed since its last review: patched.txt"], (
        "a reviewed round that opened on round 2's unread edit"
    )
    amended(3, "said it better")
    assert unreviewed() == [], "amended in"


@needs_uv
def test_a_patch_amends_in_a_tracked_file_the_base_ignores(tmp_path, capsys) -> None:
    """519 R5: a file the landing commit holds always lands, the base ignoring it or not: a patch
    round that deletes one names it in the signal, and `land` takes the deletion in."""
    root = _repo(tmp_path)
    tree = _ready(root, "patched", "patched's one")
    folder = _folder(tree)
    (tree / "out").mkdir()
    (tree / "out" / "kept.txt").write_text("kept\n", encoding="utf-8")
    _git(tree, "add", "--", "out/kept.txt")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    (root / ".gitignore").write_text(".claude/worktrees/\nout/\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main ignores out/")
    ask, text = factory.patch_path(folder, 1, "ask"), "DIRECTION: R1\nBASE-TREE: "
    text += f"{factory.worktree_tree(tree)}\n"
    factory._vouch(tree, folder, ask, text)
    ask.write_text(text, encoding="utf-8", newline="\n")
    (tree / "out" / "kept.txt").unlink()
    ended = {"round": 1, "next": "done", "review": {"due": False}}
    assert factory.patch_round._record_patch_end(tree, folder, ended) is None
    assert factory.landing.patch_unreviewed(tree, folder) == ["out/kept.txt"]
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert "out/kept.txt" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
    assert _git(tree, "status", "--porcelain") == ""


# ------------------------------------------- an edit no patch round made (780, 2026-12-31-37)


def _unmade(paths: str) -> tuple[str, str]:
    """The signal and the refusal naming `paths`, edits none of a change's patch rounds made."""
    said = f"{factory.landing.UNMADE_SAID}: {paths}"
    return f"{said}: remove each before the yes", f"{said}: remove each, then rerun the landing"


@needs_uv
@pytest.mark.parametrize("staged", [True, False], ids=["staged", "unstaged"])
def test_a_put_back_change_names_an_edit_no_patch_round_made(tmp_path, capsys, staged) -> None:
    """780 (2026-12-31-37): on a change a train put back, an edit outside its folder made before
    its next patch round opened, which the round doesn't touch, staged or not, is named by
    `land-check` and its question, so the batch is never clear, and `land` refuses it by name
    before it commits anything; the round's own path is not named. Removing the edit lands the
    change, the round with it."""
    root = _repo(tmp_path)
    tree = _ready(root, "unmade", "unmade's one")
    folder = _folder(tree)
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    (tree / "README.md").write_text("unmade's one, by hand\n", encoding="utf-8", newline="\n")
    if staged:
        _git(tree, "add", "--", "README.md")
    _patch_round(tree, 1, {"patched.txt": "said more\n"}, reviewed=True)
    signal, refusal = _unmade("README.md")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    entry = out["batch"][0]
    assert signal in entry["signals"], entry
    assert out["clear"] is False and signal in out["question"], out
    head, status = _git(tree, "rev-parse", "HEAD"), _git(tree, "status", "--porcelain")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"], out["refusals"]) == (1, "refused", [refusal]), out
    assert _git(tree, "rev-parse", "HEAD") == head, "nothing committed"
    assert _git(tree, "status", "--porcelain") == status, "nothing staged or unstaged"
    assert not factory.patch_path(folder, 1, "amended").exists()
    _git(tree, "restore", "--staged", "--worktree", "--", "README.md")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "show", "HEAD:patched.txt") == "said more"
    assert _git(tree, "show", "HEAD:README.md") == "unmade's one\ntwo\nthree"


@needs_uv
def test_a_patch_round_s_own_deletion_is_no_unmade_edit(tmp_path, capsys) -> None:
    """780: a done patch round on a put-back change that deletes a tracked file outside its
    folder with `git rm` made that deletion: nothing is named unmade, and the change lands on the
    yes, the file gone from its landing commit."""
    root = _repo(tmp_path)
    tree = _ready(root, "removes", "removes' one")
    folder = _folder(tree)
    (tree / "old.txt").write_text("old\n", encoding="utf-8", newline="\n")
    _git(tree, "add", "--", "old.txt")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    ask = f"DIRECTION: R1\nBASE-TREE: {factory.worktree_tree(tree)}\n"
    factory._vouch(tree, folder, factory.patch_path(folder, 1, "ask"), ask)
    factory.patch_path(folder, 1, "ask").parent.mkdir(parents=True, exist_ok=True)
    factory.patch_path(folder, 1, "ask").write_text(ask, encoding="utf-8", newline="\n")
    _git(tree, "rm", "-q", "--", "old.txt")
    ended = {"round": 1, "next": "done", "review": {"due": True}}
    assert factory.patch_round._record_patch_end(tree, folder, ended) is None
    assert factory.round_edits.unmade_edits(tree, folder) == []
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert "old.txt" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()


@needs_uv
@pytest.mark.parametrize("how", ["rm", "mv"])
def test_a_deletion_after_a_reviewed_round_is_named_and_refused(tmp_path, capsys, how) -> None:
    """780: a tracked file outside the folder deleted with `git rm`, or moved away with `git mv`,
    after a reviewed patch round ended, is no deletion of the round's, whose snapshot still had
    it: `land-check` names it, the batch isn't clear, and `land` refuses it, committing nothing.
    A move's new path, added after the round, is none of its rounds' either (789 R3)."""
    root = _repo(tmp_path)
    tree = _ready(root, "later", "later's one")
    (tree / "guard.txt").write_text("guard\n", encoding="utf-8", newline="\n")
    _git(tree, "add", "--", "guard.txt")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    _patch_round(tree, 1, {"README.md": "later's one, by the round\n"}, reviewed=True)
    if how == "rm":
        _git(tree, "rm", "-q", "--", "guard.txt")
    else:
        _git(tree, "mv", "--", "guard.txt", "moved.txt")
    signal, refusal = _unmade("guard.txt" if how == "rm" else "guard.txt, moved.txt")
    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    signals = out["batch"][0]["signals"]
    assert signal in signals and out["clear"] is False, out
    assert not any(s.startswith("changed since its last review") for s in signals), signals
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out.get("refusals")) == (1, [refusal]), out
    assert _git(tree, "rev-parse", "HEAD") == head


@needs_uv
def test_a_train_s_first_step_refuses_an_edit_no_round_made(tmp_path, capsys) -> None:
    """780 (2026-12-31-31): a train's first step for a put-back change with an unstaged edit no
    patch round made, and no round to amend, is its commit, which `land` refuses by name, so
    nothing stacks; once the edit is gone the same train goes on to stack it."""
    root = _repo(tmp_path)
    tree = _ready(root, "first", "first's one")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    (tree / "README.md").write_text("first's one, by hand\n", encoding="utf-8", newline="\n")
    _train(root, capsys, [tree], by="person")
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert (reading["next"], reading["change"]) == ("commit", tree.name), reading
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["refusals"]) == (1, [_unmade("README.md")[1]]), out
    assert _git(tree, "rev-parse", "HEAD") == head
    _git(tree, "restore", "--", "README.md")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    code, reading = _run(capsys, factory.train.cmd_train, root)
    assert reading["next"] != "commit", reading


@needs_uv
def test_a_train_s_amend_refuses_an_edit_no_round_made(tmp_path, capsys) -> None:
    """780: `_amend_patch()`, the amend `land --patched` makes in a running train, refuses a
    staged edit no done round made, naming it, before it stages or commits anything."""
    root = _repo(tmp_path)
    tree = _ready(root, "amends", "amends' one")
    folder = _folder(tree)
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    (tree / "README.md").write_text("amends' one, by hand\n", encoding="utf-8", newline="\n")
    _git(tree, "add", "--", "README.md")
    _patch_round(tree, 1, {"patched.txt": "said more\n"}, reviewed=False)
    head, status = _git(tree, "rev-parse", "HEAD"), _git(tree, "status", "--porcelain")
    assert factory.landing._amend_patch(tree, folder) == _unmade("README.md")[1]
    assert _git(tree, "rev-parse", "HEAD") == head
    assert _git(tree, "status", "--porcelain") == status
    assert not factory.patch_path(folder, 1, "amended").exists()


@needs_uv
def test_a_patch_round_opening_names_an_edit_no_round_made(tmp_path, capsys) -> None:
    """780: opening a patch round on a change a train put back names each edit outside its folder
    that no done round made, and refuses nothing; at `stage: test` it names none."""
    root = _repo(tmp_path)
    tree = _ready(root, "opens", "opens' one")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    (tree / "README.md").write_text("opens' one, by hand\n", encoding="utf-8", newline="\n")
    words = "# Decisions\n\n- [x] R1 (person, patch): say more\n"
    (_folder(tree) / "decisions.md").write_text(words, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.patch_round.cmd_patch, tree, "001", "R1")
    assert code == 0 and out["round"] == 1, out
    assert out.get("unmade") == ["README.md"], out
    other = _ready(root, "tested", "tested's one")
    (_folder(other) / "decisions.md").write_text(words, encoding="utf-8", newline="\n")
    (other / "notes.txt").write_text("mine\n", encoding="utf-8")
    code, out = _run(capsys, factory.patch_round.cmd_patch, other, "002", "R1")
    assert code == 0 and "unmade" not in out, out


# --------------------------------- what a patch round left, read from its own trees (789)


def _open_round(tree: Path, k: int, extra: str = "") -> None:
    """Patch round `k` of `tree`'s change opened as `patch` opens one: its ask record, vouched,
    naming the worktree's tree and each untracked path outside the change folders, and `extra`'s
    lines (a train's `OPENED-BY:`, a pair's `PAIRED-BELOW:`)."""
    folder = _folder(tree)
    found = factory._git_z(tree, "ls-files", "-z", "--others", "--exclude-standard") or []
    untracked = sorted(p for p in found if not p.startswith(".sdlc/work/"))
    ask = f"DIRECTION: R1\nBASE-TREE: {factory.worktree_tree(tree)}\n{extra}"
    ask += "".join(f"UNTRACKED: {p}\n" for p in untracked)
    path = factory.patch_path(folder, k, "ask")
    factory._vouch(tree, folder, path, ask)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ask, encoding="utf-8", newline="\n")


def _end_round(tree: Path, k: int, how: str = "done", reviewed: bool = True) -> None:
    """Patch round `k` ended `done` (reviewed or not) or `stop`, as `patch-verdicts --record`
    ends one."""
    ended = {"round": k, "next": how, "review": {"due": reviewed}, "why": "red"}
    assert factory.patch_round._record_patch_end(tree, _folder(tree), ended) is None


def _landed(root: Path, slug: str, capsys) -> tuple[Path, Path]:
    """A change landed by the person, its commit made, as a train that put it back leaves it,
    with a tracked `kept.txt` beside its README: its worktree and folder."""
    tree = _ready(root, slug, f"{slug}'s one")
    (tree / "kept.txt").write_text("kept\n", encoding="utf-8", newline="\n")
    _git(tree, "add", "--", "kept.txt")
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[1]["state"] == "committed"
    return tree, _folder(tree)


def _after(k: int, tree: str, paths: str) -> tuple[str, str]:
    """The signal and the refusal naming `paths`, changed after patch round `k` ended at `tree`."""
    said = f"{factory.landing.AFTER_SAID.format(k=k)}: {paths}: put each back as that round left it"
    said += f", in tree {tree}"
    return f"{said} before the yes", f"{said}, then rerun the landing"


def _refused_as_it_was(tree: Path, capsys, refusal: str) -> None:
    """`land` on `tree`'s change refuses with `refusal` alone, HEAD, the index and the worktree
    as they were."""
    head, status = _git(tree, "rev-parse", "HEAD"), _git(tree, "status", "--porcelain", "-uall")
    index = _git(tree, "ls-files", "-s")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out.get("refusals")) == (1, [refusal]), out
    assert _git(tree, "rev-parse", "HEAD") == head, "nothing committed"
    assert _git(tree, "ls-files", "-s") == index, "nothing staged"
    assert _git(tree, "status", "--porcelain", "-uall") == status, "the worktree as it was"


def _signals(root: Path, capsys) -> tuple[list[str], dict]:
    """`land-check`'s signals for the one change in the batch, and its whole reading."""
    out = _run(capsys, factory.landing.cmd_land_check, root, [])[1]
    return out["batch"][0]["signals"], out


@needs_uv
@pytest.mark.parametrize("how", ["unstaged", "staged", "untracked"])
def test_an_edit_after_a_round_to_a_file_it_never_changed_is_none_of_its(
    tmp_path, capsys, how
) -> None:
    """789 R3 (2026-12-31-49): on a change a train put back, an edit made after a done patch
    round ended, to a file the round never changed, is none of the round's, staged or not, or a
    new untracked file: `land-check` names it as made by none of its rounds, never as changed
    since its last review, the batch isn't clear, and `land` refuses it by name, moving nothing.
    The round's own path stays the round's."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "after", capsys)
    _open_round(tree, 1)
    (tree / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
    _end_round(tree, 1)
    path = "new.txt" if how == "untracked" else "kept.txt"
    (tree / path).write_text("by hand, after\n", encoding="utf-8", newline="\n")
    if how == "staged":
        _git(tree, "add", "--", path)
    signal, refusal = _unmade(path)
    signals, out = _signals(root, capsys)
    assert signal in signals and out["clear"] is False, out
    assert not any(s.startswith("changed since its last review") and path in s for s in signals)
    item, why = factory.landing._patch_item(
        tree, folder, 1, factory.patch_asks(tree, folder)[1],
        factory.round_edits.round_owners(tree, folder),
    )  # fmt: skip
    assert why is None and item["paths"] == ["patched.txt"], item
    _refused_as_it_was(tree, capsys, refusal)


@needs_uv
@pytest.mark.parametrize("how", ["edit", "staged", "rm", "mv"])
def test_a_rounds_path_changed_after_it_ended_is_named_with_its_tree(tmp_path, capsys, how) -> None:
    """789 R4: a path a done round changed that changed again after it ended (an edit, staged or
    not, a deletion, a move's old path) is named before the yes with the round and the tree it
    left, told to be put back as that round left it and never to be removed, and refused by
    `land`, moving nothing; a move's new path is none of its rounds' (R3)."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "again", capsys)
    _open_round(tree, 1)
    (tree / "kept.txt").write_text("kept, by the round\n", encoding="utf-8", newline="\n")
    _end_round(tree, 1)
    end = factory.patch_round.done_record(tree, folder, 1)["tree"]
    if how in ("edit", "staged"):
        (tree / "kept.txt").write_text("kept, after\n", encoding="utf-8", newline="\n")
        if how == "staged":
            _git(tree, "add", "--", "kept.txt")
    elif how == "rm":
        _git(tree, "rm", "-q", "-f", "--", "kept.txt")
    else:
        _git(tree, "add", "--", "kept.txt")
        _git(tree, "mv", "--", "kept.txt", "moved.txt")
    signal, refusal = _after(1, end, "kept.txt")
    signals, out = _signals(root, capsys)
    assert signal in signals and out["clear"] is False, signals
    assert not any("kept.txt" in s and "remove" in s for s in signals), signals
    if how == "mv":
        assert _unmade("moved.txt")[0] in signals, signals
        refusal = f"{refusal}; {_unmade('moved.txt')[1]}"
    _refused_as_it_was(tree, capsys, refusal)
    words = "# Decisions\n\n- [x] R1 (person, patch): say more\n"
    (folder / "decisions.md").write_text(words, encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.patch_round.cmd_patch, tree, "001", "R1")
    assert (code, out["round"]) == (0, 2), out
    opening = f"{signal.removesuffix(' before the yes')} before the landing"
    assert opening in out["unmade_said"], out
    assert not any("kept.txt" in s and "remove" in s for s in out["unmade_said"]), out


@needs_uv
def test_a_path_a_later_round_changed_lands_with_that_round(tmp_path, capsys) -> None:
    """789 R5: two done rounds not yet amended in that both change a path: the earlier one's
    reading neither refuses nor names it, and it lands with the later one, whose `.amended` record
    alone names it."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "twice", capsys)
    _open_round(tree, 1)
    (tree / "kept.txt").write_text("kept, by round 1\n", encoding="utf-8", newline="\n")
    (tree / "first.txt").write_text("round 1's own\n", encoding="utf-8", newline="\n")
    _end_round(tree, 1)
    _open_round(tree, 2)
    (tree / "kept.txt").write_text("kept, by round 2\n", encoding="utf-8", newline="\n")
    _end_round(tree, 2)
    assert factory.round_edits.unmade_edits(tree, folder) == []
    signals, _ = _signals(root, capsys)
    assert not any(factory.landing.AFTER_SAID.format(k=1) in s for s in signals), signals
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "show", "HEAD:kept.txt") == "kept, by round 2"
    assert factory.patch_path(folder, 1, "amended").read_text(encoding="utf-8") == "first.txt\n"
    assert factory.patch_path(folder, 2, "amended").read_text(encoding="utf-8") == "kept.txt\n"
    assert _git(tree, "status", "--porcelain") == ""


@needs_uv
def test_a_file_an_earlier_round_added_lands_with_the_later_round_that_changed_it(
    tmp_path, capsys
) -> None:
    """789 R5, with an untracked file: one round 1 added, there untracked as round 2 opened and
    changed by it, lands with round 2, never refused as there before round 2 opened."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "added", capsys)
    _open_round(tree, 1)
    (tree / "added.txt").write_text("by round 1\n", encoding="utf-8", newline="\n")
    _end_round(tree, 1)
    _open_round(tree, 2)
    (tree / "added.txt").write_text("by round 2\n", encoding="utf-8", newline="\n")
    _end_round(tree, 2)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "show", "HEAD:added.txt") == "by round 2"
    assert factory.patch_path(folder, 2, "amended").read_text(encoding="utf-8") == "added.txt\n"
    assert _git(tree, "status", "--porcelain", "-uall") == ""


@needs_uv
def test_an_amend_cut_short_takes_in_the_same_edits_on_its_rerun(
    tmp_path, capsys, monkeypatch
) -> None:
    """789 R6 across a rerun: a stopped round's edit that rounds 2 and 3 both opened on is round
    3's; an amend that took round 2 in and stopped before round 3 leaves the rerun reading the
    same owner, so the edit lands with round 3 and is never refused as made by none."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "rerun", capsys)
    _open_round(tree, 1)
    (tree / "kept.txt").write_text("half-made\n", encoding="utf-8", newline="\n")
    _end_round(tree, 1, "stop")
    for k in (2, 3):
        _open_round(tree, k)
        (tree / f"round-{k}.txt").write_text(f"round {k}'s own\n", encoding="utf-8", newline="\n")
        _end_round(tree, k)
    real = factory.landing._write_amended

    def cut_short(root: Path, folder: Path, item: dict) -> str | None:
        return "cut short" if item["k"] == 3 else real(root, folder, item)

    with monkeypatch.context() as m:
        m.setattr(factory.landing, "_write_amended", cut_short)
        assert factory.landing._amend_patch(tree, folder) == "cut short"
    assert factory.patch_round.patch_unamended(tree, folder) == [3], "round 2 amended in"
    assert factory.round_edits.unmade_edits(tree, folder) == []
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "show", "HEAD:kept.txt") == "half-made"
    assert "kept.txt" in factory.patch_path(folder, 3, "amended").read_text(encoding="utf-8")
    assert _git(tree, "status", "--porcelain", "-uall") == ""


@needs_uv
def test_a_stopped_rounds_edit_an_amend_took_in_is_taken_in_once(tmp_path, capsys) -> None:
    """789 R6: a stopped round's edit lands with the done round that took it in; a round done
    after that amend opened on it committed, so it takes nothing in, and its `.amended` record
    names its own path alone."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "once-in", capsys)
    _open_round(tree, 1)
    (tree / "kept.txt").write_text("half-made\n", encoding="utf-8", newline="\n")
    _end_round(tree, 1, "stop")
    _open_round(tree, 2)
    _end_round(tree, 2)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert factory.patch_path(folder, 2, "amended").read_text(encoding="utf-8") == "kept.txt\n"
    _open_round(tree, 3)
    (tree / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
    _end_round(tree, 3)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert factory.patch_path(folder, 3, "amended").read_text(encoding="utf-8") == "patched.txt\n"


@needs_uv
def test_land_check_reads_a_changes_round_owners_once(tmp_path, capsys, monkeypatch) -> None:
    """789: `land-check` reads which round owns each path once for a change, and hands that one
    reading to its unreviewed paths, its edits no round owns and their words."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "once", capsys)
    _owned_apart(root, tree, "after")
    real, calls = factory.round_edits.round_owners, []

    def counted(root: Path, folder: Path) -> dict | None:
        calls.append(folder.name)
        return real(root, folder)

    monkeypatch.setattr(factory.round_edits, "round_owners", counted)
    signals, _ = _signals(root, capsys)
    assert any(factory.landing.AFTER_SAID.format(k=1) in s for s in signals), signals
    assert calls == [folder.name], calls


@needs_uv
@pytest.mark.parametrize("kind", ["edit", "rm", "untracked"])
@pytest.mark.parametrize("changes", [False, True], ids=["untouched", "changed"])
def test_a_later_round_takes_in_a_stopped_rounds_edits(tmp_path, capsys, kind, changes) -> None:
    """789 R6 (2026-12-31-48): a stopped round's edit (a tracked edit, a deletion, an untracked
    file) that the next round opened on unchanged is taken in by it once it is done, whether or
    not it changed that file itself: never refused, named as changed since its last review, as no
    review read it, and landed with that round on the yes that names it."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "taken", capsys)
    path = "stray.txt" if kind == "untracked" else "kept.txt"
    _open_round(tree, 1)
    if kind == "rm":
        (tree / path).unlink()
    else:
        (tree / path).write_text("half-made\n", encoding="utf-8", newline="\n")
    _end_round(tree, 1, "stop")
    _open_round(tree, 2)
    (tree / "patched.txt").write_text("round 2's own\n", encoding="utf-8", newline="\n")
    if changes:
        (tree / path).write_text("made whole\n", encoding="utf-8", newline="\n")
    _end_round(tree, 2)
    assert factory.round_edits.unmade_edits(tree, folder) == []
    assert path in factory.landing.patch_unreviewed(tree, folder)
    signals, out = _signals(root, capsys)
    assert not any(factory.landing.UNMADE_SAID in s for s in signals), signals
    said = next(s for s in signals if s.startswith("changed since its last review: "))
    assert path in said and out["clear"] is False, signals
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    held = _git(tree, "ls-tree", "-r", "--name-only", "HEAD").splitlines()
    if kind == "rm" and not changes:
        assert path not in held, held
    else:
        assert _git(tree, "show", f"HEAD:{path}") == ("made whole" if changes else "half-made")
    assert path in factory.patch_path(folder, 2, "amended").read_text(encoding="utf-8")
    assert _git(tree, "status", "--porcelain", "-uall") == ""


@needs_uv
@pytest.mark.parametrize("case", ["changed_between", "no_done_round", "no_stop_tree"])
def test_a_stopped_rounds_edit_not_taken_in_is_refused(tmp_path, capsys, case) -> None:
    """789 R7: a stopped round's edit is refused by name as 780 refuses one, HEAD, the index and
    the worktree as they were, where it changed between the stop and the next round's opening,
    where no later round ended `done`, or where its stop record names no tree."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "refused", capsys)
    _open_round(tree, 1)
    (tree / "kept.txt").write_text("half-made\n", encoding="utf-8", newline="\n")
    _end_round(tree, 1, "stop")
    if case == "no_stop_tree":
        stop = factory.patch_path(folder, 1, "stop")
        text = "".join(f"{x}\n" for x in stop.read_text(encoding="utf-8").splitlines()
                       if not x.startswith("STOP-TREE: "))  # fmt: skip
        factory._vouch(tree, folder, stop, text)
        stop.write_text(text, encoding="utf-8", newline="\n")
    if case == "changed_between":
        (tree / "kept.txt").write_text("half-made, then by hand\n", encoding="utf-8", newline="\n")
    if case != "no_done_round":
        _open_round(tree, 2)
        (tree / "patched.txt").write_text("round 2's own\n", encoding="utf-8", newline="\n")
        _end_round(tree, 2)
    signal, refusal = _unmade("kept.txt")
    signals, out = _signals(root, capsys)
    assert signal in signals and out["clear"] is False, signals
    _refused_as_it_was(tree, capsys, refusal)


def _treeless(tree: Path, k: int, tree_id: str | None = None) -> None:
    """Done round `k`'s record as a round recorded before 789 wrote it, with no `DONE-TREE:`
    line, or naming `tree_id` there, vouched again."""
    folder = _folder(tree)
    done = factory.patch_path(folder, k, "done")
    lines = [x for x in done.read_text(encoding="utf-8").splitlines() if not x.startswith("DONE-")]
    text = "".join(f"{x}\n" for x in lines) + (f"DONE-TREE: {tree_id}\n" if tree_id else "")
    factory._vouch(tree, folder, done, text)
    done.write_text(text, encoding="utf-8", newline="\n")


@needs_uv
def test_a_round_recorded_before_its_tree_reads_as_before(tmp_path, capsys) -> None:
    """789 R8: a done round with no `DONE-TREE:` line reads as 780 read it, from its opening tree
    to the worktree now: an edit after it to a file it never changed is its own, made by no other
    round, and a deletion after it still none of its."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "before", capsys)
    (tree / "guard.txt").write_text("guard\n", encoding="utf-8", newline="\n")
    _git(tree, "add", "--", "guard.txt")
    _git(tree, "commit", "-q", "--amend", "--no-edit")
    _open_round(tree, 1)
    (tree / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
    _end_round(tree, 1)
    _treeless(tree, 1)
    (tree / "kept.txt").write_text("by hand, after\n", encoding="utf-8", newline="\n")
    _git(tree, "rm", "-q", "--", "guard.txt")
    assert factory.round_edits.unmade_edits(tree, folder) == ["guard.txt"]
    item, why = factory.landing._patch_item(
        tree, folder, 1, factory.patch_asks(tree, folder)[1],
        factory.round_edits.round_owners(tree, folder),
    )  # fmt: skip
    assert why is None and item["paths"] == ["kept.txt", "patched.txt"], item


@needs_uv
@pytest.mark.parametrize("where", ["back", "test"])
@pytest.mark.parametrize("which", ["done", "stop"])
def test_a_round_tree_git_cant_read_is_never_clean(tmp_path, capsys, which, where) -> None:
    """789 R8: a done round's `DONE-TREE:`, or a stopped round's `STOP-TREE:`, naming a tree git
    can't read leaves the reading unread: `land-check` names it, the batch is never clear, and
    `land` takes nothing. 814: at a first landing too, where the round's file is untracked, the
    refusal says the reading won't read, never that the file is a stray to remove."""
    root = _repo(tmp_path)
    if where == "back":
        tree, folder = _landed(root, "pruned", capsys)
    else:
        tree = _ready(root, "pruned", "pruned's one")
        folder = _folder(tree)
    _open_round(tree, 1)
    (tree / "kept.txt").write_text("half-made\n", encoding="utf-8", newline="\n")
    _end_round(tree, 1, "stop" if which == "stop" else "done")
    if which == "stop":
        stop = factory.patch_path(folder, 1, "stop")
        text = f"STOP\nWHY: red\nSTOP-TREE: {'e' * 40}\n"
        factory._vouch(tree, folder, stop, text)
        stop.write_text(text, encoding="utf-8", newline="\n")
        _open_round(tree, 2)
        _end_round(tree, 2)
    else:
        _treeless(tree, 1, "e" * 40)
    assert factory.round_edits.round_owners(tree, folder) is None
    signals, out = _signals(root, capsys)
    assert out["clear"] is False, signals
    if where == "back":
        assert any("unread" in s for s in signals), signals
    else:
        entry = out["batch"][0]
        kinds = dict(zip(entry["signals"], entry["signal_kinds"], strict=True))
        assert kinds.get(factory.landing.ROUNDS_UNREAD) == "unreviewed", kinds
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and out["refusals"], out
    assert _git(tree, "rev-parse", "HEAD") == head
    if where == "test":
        unread = "git couldn't read its worktree's status or a patch round's records"
        assert out["refusals"] == [unread], out
        said = "".join(p.read_text(encoding="utf-8") for p in folder.rglob("*.md"))
        assert factory.landing.UNSNAPPED not in said, "no advice to remove the round's own file"
        assert (tree / "kept.txt").is_file()


def _owned_apart(root: Path, tree: Path, case: str) -> None:
    """Change `tree` (landed, `_landed()`) left with the edit `case` names, its rounds owning it
    not: an edit after a round to a file it never changed (R3), one to a path it changed (R4),
    or a stopped round's edit a later round took in (R6)."""
    _open_round(tree, 1)
    if case == "taken":
        (tree / "kept.txt").write_text("half-made\n", encoding="utf-8", newline="\n")
        _end_round(tree, 1, "stop")
        _open_round(tree, 2)
        (tree / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
        _end_round(tree, 2)
        return
    (tree / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
    _end_round(tree, 1)
    path = "kept.txt" if case == "unmade" else "patched.txt"
    (tree / path).write_text("by hand, after\n", encoding="utf-8", newline="\n")


@needs_uv
@pytest.mark.parametrize("case", ["unmade", "after", "taken"])
def test_no_batch_clears_itself_over_an_edit_its_rounds_dont_own(tmp_path, capsys, case) -> None:
    """789 R9: each signal R3, R4 and R6 add is `unreviewed`: the batch, clear with the round's
    own edit alone, isn't clear over one, and an `auto` landing commits nothing."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "clears", capsys)
    _owned_apart(root, tree, case)
    signals, out = _signals(root, capsys)
    entry = out["batch"][0]
    assert out["clear"] is False, out
    kinds = dict(zip(entry["signals"], entry["signal_kinds"], strict=True))
    added = [s for s in signals if "kept.txt" in s or "patched.txt" in s]
    assert added and {kinds[s] for s in added} == {"unreviewed"}, kinds
    head = _git(tree, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and _git(tree, "rev-parse", "HEAD") == head, out


@needs_uv
def test_a_batch_with_its_rounds_own_edits_alone_is_clear(tmp_path, capsys) -> None:
    """789 R9's other side: a reviewed done round's own edit, nothing after it, leaves the batch
    clear, so the tests above read the signal alone."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "alone", capsys)
    _open_round(tree, 1)
    (tree / "patched.txt").write_text("said more\n", encoding="utf-8", newline="\n")
    _end_round(tree, 1)
    signals, out = _signals(root, capsys)
    assert out["clear"] is True, signals


@needs_uv
def test_a_converted_line_ending_is_no_edit_after_a_round(tmp_path, capsys) -> None:
    """789 R10: where `.gitattributes` has git check out CRLF, a file a round changed and nobody
    touched after reads the same at the round's end and now, though the file on disk holds CRLF
    and git stores LF: it is the round's, named neither as none of its rounds' nor as changed
    after it, while the next round changes another file."""
    root = _repo(tmp_path)
    (root / ".gitattributes").write_text("*.md text eol=crlf\n", encoding="utf-8", newline="\n")
    _git(root, "add", "--", ".gitattributes")
    _git(root, "commit", "-q", "-m", "check out CRLF")
    tree, folder = _landed(root, "crlf", capsys)
    _open_round(tree, 1)
    (tree / "README.md").write_bytes(b"crlf's one, by the round\r\ntwo\r\nthree\r\n")
    _end_round(tree, 1)
    _open_round(tree, 2)
    (tree / "other.txt").write_text("round 2's own\n", encoding="utf-8", newline="\n")
    _end_round(tree, 2)
    assert factory.round_edits.unmade_edits(tree, folder) == []
    signals, _ = _signals(root, capsys)
    assert not any("README.md" in s for s in signals if "patch round" in s), signals
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert factory.patch_path(folder, 1, "amended").read_text(encoding="utf-8") == "README.md\n"


# ----------------------------------- one reading of which patch round made each edit (814)

TRAIN_ASK = "OPENED-BY: train 2026-12-31T00:00Z\n"
# The refusal naming an untracked `path` at a first landing (246, 733), and on a put-back (780).
STRAY = "untracked outside the change's folder, not in the build's snapshot: {}"


def _both(tmp_path: Path, capsys, slug: str) -> dict[str, tuple[Path, Path]]:
    """Change `slug` at each of its two landings, its worktree and folder by which: `test`, at
    `stage: test` with no landing commit made, and `back`, its landing commit made, as a train
    that put it back leaves it (`_landed()`)."""
    out = {}
    for where in ("test", "back"):
        (tmp_path / where).mkdir()
        root = _repo(tmp_path / where)
        if where == "test":
            tree = _ready(root, slug, f"{slug}'s one")
            out[where] = (tree, _folder(tree))
        else:
            out[where] = _landed(root, slug, capsys)
    return out


def _refusal(where: str, path: str) -> str:
    """The words `land` refuses an untracked `path` no round made in, at landing `where`."""
    return STRAY.format(path) if where == "test" else _unmade(path)[1]


def _kind_round(tree: Path, k: int, kind: str, writes: dict[str, str]) -> None:
    """Patch round `k` of `tree`'s change, unreviewed, writing `writes` and ending as `kind` says
    (814 R4): a person's `done`, with its `DONE-TREE:` or, `done-treeless`, as one recorded before
    789; a person's `stop`, with its `STOP-TREE:` or, `stop-treeless`, as one recorded from 752 to
    788, its snapshot alone; a train's `train-stop`; or a paired upper round set `aside`, its files
    then put back by hand as it left them."""
    folder = _folder(tree)
    extra = TRAIN_ASK if kind in ("train-stop", "aside") else ""
    _open_round(tree, k, extra + ("PAIRED-BELOW: 009-low\n" if kind == "aside" else ""))
    for name, said in writes.items():
        (tree / name).write_text(said, encoding="utf-8", newline="\n")
    if kind == "aside":
        out, why = factory.train._set_aside(tree, folder, sorted(writes))
        assert out is not None, why
        assert not any((tree / name).exists() for name in writes), "the set-aside took them out"
        for name, said in writes.items():
            (tree / name).write_text(said, encoding="utf-8", newline="\n")
    elif kind == "train-stop":
        assert factory.patch_round.stop_train_round(tree, folder, "put back") is None
    else:
        _end_round(tree, k, "stop" if kind.startswith("stop") else "done", reviewed=False)
    if kind == "done-treeless":
        _treeless(tree, k)
    if kind == "stop-treeless":
        stop = factory.patch_path(folder, k, "stop")
        text = "".join(f"{x}\n" for x in stop.read_text(encoding="utf-8").splitlines()
                       if not x.startswith("STOP-TREE: "))  # fmt: skip
        factory._vouch(tree, folder, stop, text)
        stop.write_text(text, encoding="utf-8", newline="\n")
        assert factory.vouched(tree, folder, factory.patch_path(folder, k, "snapshot"))


@needs_uv
@pytest.mark.parametrize(
    "kind", ["done", "done-treeless", "stop", "stop-treeless", "train-stop", "aside"]
)
def test_a_rounds_file_is_read_the_same_at_either_landing(tmp_path, capsys, kind) -> None:
    """814 R4, R5: a file round 1 wrote, whatever way it ended, is answered the same at a change's
    first landing commit and on a put-back, and `land` takes it in on both or refuses it on both:
    it lands with the round that made it, or, from a stopped or set-aside round, with the done
    round after it; a stop recorded with no `STOP-TREE:` hands nothing on, whatever its snapshot
    names, so its file is refused by name on both."""
    seen = {}
    for where, (tree, folder) in _both(tmp_path, capsys, "either").items():
        _kind_round(tree, 1, kind, {"made.txt": "made\n"})
        _kind_round(tree, 2, "done", {"patched.txt": "said more\n"})
        owners = factory.round_edits.round_owners(tree, folder)
        assert owners is not None, where
        owned = {k: sorted(paths) for k, paths in owners["owned"].items()}
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        if kind == "stop-treeless":
            assert (code, out["refusals"]) == (1, [_refusal(where, "made.txt")]), (where, out)
        else:
            assert (code, out["state"]) == (0, "committed"), (where, out)
            assert _git(tree, "show", "HEAD:made.txt") == "made", where
        seen[where] = (owned, sorted(owners["after"]), code)
    assert seen["test"] == seen["back"], seen
    made = {"done": {1: ["made.txt"], 2: ["patched.txt"]},
            "done-treeless": {1: ["made.txt"], 2: ["patched.txt"]},
            "stop-treeless": {2: ["patched.txt"]}}  # fmt: skip
    made = made.get(kind, {2: ["made.txt", "patched.txt"]})
    assert seen["test"][0] == made, seen


@needs_uv
def test_a_set_aside_rounds_file_put_back_otherwise_is_refused(tmp_path, capsys) -> None:
    """814 R5: a file a set-aside round wrote, put back by hand with other content before the next
    round opened, is no round's: refused by name at either landing, nothing staged."""
    for where, (tree, _) in _both(tmp_path, capsys, "otherwise").items():
        _kind_round(tree, 1, "aside", {"made.txt": "made\n"})
        (tree / "made.txt").write_text("made, otherwise\n", encoding="utf-8", newline="\n")
        _kind_round(tree, 2, "done", {"patched.txt": "said more\n"})
        index = _git(tree, "ls-files", "-s")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["refusals"]) == (1, [_refusal(where, "made.txt")]), (where, out)
        assert _git(tree, "ls-files", "-s") == index, f"{where}: nothing staged"


@needs_uv
@pytest.mark.parametrize("changes", [False, True], ids=["untouched", "changed"])
def test_a_file_there_before_a_round_opened_is_none_of_its(tmp_path, capsys, changes) -> None:
    """814 R6: an untracked file there as a round opened, that no earlier round made and the build
    didn't write, is none of the round's though the round changed it: refused by name at either
    landing, in 733's words at a first landing and 780's on a put-back, nothing staged. 828: one
    the round changed is refused on a put-back in words that keep the round's edit, never
    `remove each`. 843 R14: at a first landing, one the round changed is refused naming the round,
    told to stage it to land it with the round's edit, or move it out to leave it out."""
    for where, (tree, folder) in _both(tmp_path, capsys, "before").items():
        (tree / "scratch.txt").write_text("mine\n", encoding="utf-8", newline="\n")
        writes = {"patched.txt": "said more\n"}
        if changes:
            writes["scratch.txt"] = "mine, by the round\n"
        _kind_round(tree, 1, "done", writes)
        owners = factory.round_edits.round_owners(tree, folder)
        assert owners["owned"] == {1: {"patched.txt"}} and owners["after"] == {}, (where, owners)
        assert owners["before"] == ({"scratch.txt": 1} if changes else {}), (where, owners)
        refusal = _before(1, "scratch.txt")[1] if changes and where == "back" else None
        refusal = _first_before(1, "scratch.txt") if changes and where == "test" else refusal
        index = _git(tree, "ls-files", "-s")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        refusal = refusal or _refusal(where, "scratch.txt")
        assert (code, out["refusals"]) == (1, [refusal]), (where, out)
        assert _git(tree, "ls-files", "-s") == index, f"{where}: nothing staged"


def _before(k: int, paths: str) -> tuple[str, str]:
    """The signal and the refusal naming `paths`, there before patch round `k` opened and changed
    by it (828)."""
    said = f"{factory.landing.BEFORE_SAID.format(k=k)}: {paths}: {factory.landing.BEFORE_WAY}"
    return f"{said} before the yes", f"{said}, then rerun the landing"


def _first_before(k: int, paths: str) -> str:
    """The first landing's refusal naming `paths`, there before patch round `k` opened and changed
    by it (843 R14)."""
    said = f"{factory.landing.BEFORE_SAID.format(k=k)}: {paths}"
    return f"{said}: {factory.landing.FIRST_BEFORE_WAY}, then rerun the landing"


@needs_uv
@pytest.mark.parametrize("way", ["stage", "move"])
def test_following_the_first_landing_s_words_keeps_the_round_s_edit(tmp_path, capsys, way) -> None:
    """843 R15: at a first landing, a file there before round 1 opened that the round changed is
    refused in R14's words; followed, each way keeps the round's edit. Staged with `git add`, the
    next `land --by person` commits it as the round left it, the landing's signal naming it
    changed since its last review and its `Sdlc-Landed` line `unreviewed=1`; moved out of the
    worktree, the change lands without it, and the moved copy holds the round's edit."""
    root = _repo(tmp_path)
    tree = _ready(root, "first", "first's one")
    (tree / "scratch.txt").write_text("mine\n", encoding="utf-8", newline="\n")
    _kind_round(tree, 1, "done", {"scratch.txt": "mine, by the round\n"})
    index = _git(tree, "ls-files", "-s")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["refusals"]) == (1, [_first_before(1, "scratch.txt")]), out
    assert _git(tree, "ls-files", "-s") == index, "nothing staged"
    moved = tmp_path / "scratch.txt"
    if way == "stage":
        _git(tree, "add", "--", "scratch.txt")
        signals, _ = _signals(root, capsys)
        assert "changed since its last review: scratch.txt" in signals, signals
    else:
        (tree / "scratch.txt").rename(moved)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    body = _git(tree, "log", "-1", "--format=%B", "HEAD")
    landed = next(ln for ln in body.splitlines() if ln.startswith("Sdlc-Landed:"))
    if way == "stage":
        assert _git(tree, "show", "HEAD:scratch.txt") == "mine, by the round"
        assert "unreviewed=1" in landed.split(), landed
    else:
        assert "scratch.txt" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").split()
        assert moved.read_text(encoding="utf-8") == "mine, by the round\n"


@needs_uv
def test_following_the_words_for_a_file_there_before_a_round_lands_it(tmp_path, capsys) -> None:
    """828: on a put-back, a file there before round 1 opened that the round changed is named
    before the yes in words that keep the work; followed (a copy kept outside the worktree, the
    file removed before a second round opens, which adds it back), the change lands with the file
    as round 1 left it. Removed only once that round has opened, as the words warn, the round
    can't add it back: it is refused again as there before that round."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "kept", capsys)
    (tree / "scratch.txt").write_text("mine\n", encoding="utf-8", newline="\n")
    _kind_round(tree, 1, "done", {"scratch.txt": "mine, by the round\n"})
    signals, out = _signals(root, capsys)
    assert _before(1, "scratch.txt")[0] in signals and out["clear"] is False, signals
    assert not any("scratch.txt" in s and "remove each" in s for s in signals), signals
    said = next(s for s in signals if "scratch.txt" in s)
    assert "remove it here before the next patch round opens" in said, said
    copy = tmp_path / "scratch.copy"
    copy.write_bytes((tree / "scratch.txt").read_bytes())
    (tree / "scratch.txt").unlink()
    _kind_round(tree, 2, "done", {"scratch.txt": copy.read_text(encoding="utf-8")})
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "show", "HEAD:scratch.txt") == "mine, by the round"


@needs_uv
def test_a_file_there_before_a_round_removed_inside_the_next_is_refused_again(
    tmp_path, capsys
) -> None:
    """828: the words' way out holds only before the next round opens. A round that opens with the
    file still there records it as there before it (`UNTRACKED:`), so removing it inside that
    round and writing it back leaves it none of the round's: refused again in the same words,
    still by round 1, the round that changed it, nothing staged."""
    root = _repo(tmp_path)
    tree, folder = _landed(root, "late", capsys)
    (tree / "scratch.txt").write_text("mine\n", encoding="utf-8", newline="\n")
    _kind_round(tree, 1, "done", {"scratch.txt": "mine, by the round\n"})
    _open_round(tree, 2)
    assert "UNTRACKED: scratch.txt" in factory.patch_path(folder, 2, "ask").read_text("utf-8")
    (tree / "scratch.txt").unlink()
    (tree / "scratch.txt").write_text("mine, by the round\n", encoding="utf-8", newline="\n")
    _end_round(tree, 2, reviewed=False)
    _refused_as_it_was(tree, capsys, _before(1, "scratch.txt")[1])


@needs_uv
@pytest.mark.parametrize("path", ["README.md", "made.txt"], ids=["tracked", "untracked"])
def test_an_edit_after_its_last_review_lands_first_and_is_refused_put_back(
    tmp_path, capsys, path
) -> None:
    """828 (814 R4, R8): a file the build, or a done patch round, made and that was edited after
    its last review, tracked or not, is named before the yes at either landing; a first landing,
    with a patch round or without one, commits the edit on the person's yes, and a put-back
    refuses it, since its amend would commit whatever is staged."""
    for where in ("build", "round", "back"):
        (tmp_path / where).mkdir()
        root = _repo(tmp_path / where)
        if where == "back":
            tree, folder = _landed(root, "later", capsys)
        else:
            tree = _ready(root, "later", "later's one")
            folder = _folder(tree)
        if where == "build":
            (tree / path).write_text("by the build\n", encoding="utf-8", newline="\n")
            _resnap(tree)
        else:
            _kind_round(tree, 1, "done", {path: "by the round\n"})
        (tree / path).write_text("after\n", encoding="utf-8", newline="\n")
        signals, out = _signals(root, capsys)
        assert out["clear"] is False and any(path in s for s in signals), (where, signals)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        if where == "back":
            end = factory.patch_round.done_record(tree, folder, 1)["tree"]
            assert (code, out["refusals"]) == (1, [_after(1, end, path)[1]]), (where, out)
        else:
            assert (code, out["state"]) == (0, "committed"), (where, out)
            assert _git(tree, "show", f"HEAD:{path}") == "after", where


@needs_uv
def test_an_untracked_file_after_a_treeless_round_is_refused(tmp_path, capsys) -> None:
    """814 R7: an untracked file added after a done round recorded before 789 ended (no
    `DONE-TREE:`) is none of its, its snapshot not naming it: refused by name at either landing."""
    for where, (tree, folder) in _both(tmp_path, capsys, "treeless").items():
        _kind_round(tree, 1, "done-treeless", {"patched.txt": "said more\n"})
        (tree / "new.txt").write_text("by hand, after\n", encoding="utf-8", newline="\n")
        owners = factory.round_edits.round_owners(tree, folder)
        assert owners["owned"] == {1: {"patched.txt"}}, (where, owners)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["refusals"]) == (1, [_refusal(where, "new.txt")]), (where, out)


@needs_uv
def test_a_first_landing_reads_the_rounds_once(tmp_path, capsys, monkeypatch) -> None:
    """814 R8: a change's first landing commit, with two done rounds, reads which round made each
    edit once, and hands that reading to its untracked files and to each round's paths."""
    root = _repo(tmp_path)
    tree = _ready(root, "once", "once's one")
    folder = _folder(tree)
    _kind_round(tree, 1, "done", {"a.txt": "a\n"})
    _kind_round(tree, 2, "done", {"b.txt": "b\n"})
    real, calls = factory.round_edits.round_owners, []

    def counted(root: Path, folder: Path) -> dict | None:
        calls.append(folder.name)
        return real(root, folder)

    monkeypatch.setattr(factory.round_edits, "round_owners", counted)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert calls == [folder.name], calls
    assert factory.patch_path(folder, 2, "amended").read_text(encoding="utf-8") == "b.txt\n"


@needs_uv
def test_a_stopped_rounds_tree_alone_hands_its_file_on(tmp_path, capsys) -> None:
    """814 R9: a stopped round recorded with its `STOP-TREE:` and no snapshot hands its file to the
    next done round: named changed since its last review before the yes, so the batch isn't clear
    and `--by auto` refuses, then landed with round 2 on the person's yes."""
    root = _repo(tmp_path)
    tree = _ready(root, "handed", "handed's one")
    folder = _folder(tree)
    _kind_round(tree, 1, "stop", {"made.txt": "made\n"})
    factory.patch_path(folder, 1, "snapshot").unlink()
    _kind_round(tree, 2, "done", {"patched.txt": "said more\n"})
    signals, out = _signals(root, capsys)
    entry = out["batch"][0]
    kinds = dict(zip(entry["signals"], entry["signal_kinds"], strict=True))
    said = next(s for s in signals if s.startswith("changed since its last review: "))
    assert "made.txt" in said and kinds[said] == "unreviewed" and out["clear"] is False, signals
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and "made.txt" in out["refusals"][0], out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    assert _git(tree, "show", "HEAD:made.txt") == "made"
    record = factory.patch_path(folder, 2, "amended").read_text(encoding="utf-8")
    assert record == "made.txt\npatched.txt\n", record


@needs_uv
def test_a_hand_edit_after_the_approver_is_a_signal_and_recorded(tmp_path, capsys) -> None:
    """R13, R14: a path that hashes otherwise than in the newest complete build round's snapshot
    was changed after its review. It is a signal, so `auto` is refused. The person's landing says
    so on its commit: `unreviewed=<n>` on `Sdlc-Landed`, and the paths in its body."""
    metrics = _load("metrics_for_landing", ROOT / "scripts" / "metrics.py")
    root = _repo(tmp_path)
    tree = _ready(root, "edited", "edited's one")
    folder = tree / ".sdlc" / "work" / tree.name
    cfg = factory.load_config(tree)[0]
    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "as its reviewers read it"
    (folder / "decision.md").write_text(
        (folder / "decision.md").read_text(encoding="utf-8") + "\nA note.\n", encoding="utf-8"
    )
    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], (
        "the change's own folder never counts"
    )
    (tree / "README.md").write_text("edited's one, by hand\ntwo\nthree\n", encoding="utf-8")
    (tree / "added.txt").write_text("by hand\n", encoding="utf-8")
    # 246: a file added by hand is staged first; an untracked one the landing refuses as a stray.
    _git(tree, "add", "--", "added.txt")
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["README.md", "added.txt"]
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    said = "changed since its last review: README.md, added.txt"
    assert said in batch["batch"][0]["signals"] and batch["clear"] is False, batch
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert code == 1 and said in out["refusals"][0], out
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    body = _git(tree, "log", "-1", "--format=%B")
    assert "Changed since its last review: README.md, added.txt\n" in body, body
    # 246: the file added by hand, staged, is committed, as its body says.
    assert "added.txt" in _git(tree, "show", "--name-only", "--format=", "HEAD").splitlines()
    landed = metrics.parse_trailers(body)["landed"]
    assert landed == {"by": "person", "unreviewed": 2, "signals": "unknown"}, landed

    factory.snapshot_path(folder, 1).unlink()
    assert factory.landing.land_unreviewed(tree, folder, cfg) is None
    message = factory.landing.land_message(tree, folder, "person", False, unreviewed=None)
    last = "Sdlc-Landed: by=person unreviewed=unknown signals=unknown"
    assert message.rstrip().endswith(last), message
    assert "No snapshot of its last review." in message
    signals = factory.landing.land_signals(folder, tree, "READY", cfg, unreviewed=None)[0]
    assert "no snapshot of its last review" in signals


@needs_uv
def test_a_path_the_base_ignores_is_never_unreviewed(tmp_path, capsys) -> None:
    """415: gate output under a path the base branch's committed rules ignore, untracked in a
    worktree whose older rules don't, is neither changed since its last review nor in a round's
    snapshot; a path the base doesn't ignore counts as before, and a tracked one always does."""
    root = _repo(tmp_path)
    tree = _ready(root, "ignored", "ignored's one")
    folder = tree / ".sdlc" / "work" / tree.name
    (root / ".gitignore").write_text(".claude/worktrees/\nout/\n", encoding="utf-8", newline="\n")
    _git(root, "commit", "-q", "-am", "main ignores out/")
    (tree / "out").mkdir()
    (tree / "out" / "gate.log").write_text("passed\n", encoding="utf-8")
    cfg = factory.load_config(tree)[0]
    assert factory.landing.land_unreviewed(tree, folder, cfg) == [], "gate output never counts"
    (tree / "other.txt").write_text("by hand\n", encoding="utf-8")
    assert factory.landing.land_unreviewed(tree, folder, cfg) == ["other.txt"]
    code, out = _run(capsys, factory.cmd_snapshot, tree, "001", 2)
    listed = factory.read_snapshot(folder, 2)
    assert code == 0 and "out/gate.log" not in listed, (out, listed)
    assert {"README.md", "other.txt"} <= set(listed), listed
    _git(tree, "add", "-f", "--", "out/gate.log")
    unreviewed = factory.landing.land_unreviewed(tree, folder, cfg)
    assert unreviewed == ["other.txt", "out/gate.log"], "tracked, it lands, so it counts"


@needs_uv
def test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read(tmp_path, capsys) -> None:
    """277: a landing whose commit failed after `sdlc.py ship` stamped the change `shipped` is
    rerun at `stage: shipped`; its commit still says what changed since the last review, as the
    first attempt would have: the paths in its body and `unreviewed=<n>` on `Sdlc-Landed`. A
    change already landed, its commit made, still reads nothing."""
    metrics = _load("metrics_for_landing", ROOT / "scripts" / "metrics.py")
    root = _repo(tmp_path)
    tree = _ready(root, "edited", "edited's one")
    folder = tree / ".sdlc" / "work" / tree.name
    cfg = factory.load_config(tree)[0]
    (tree / "README.md").write_text("edited's one, by hand\ntwo\nthree\n", encoding="utf-8")
    _hook(root, "hook says no")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert code == 1 and "hook says no" in out["refusals"][0], out
    assert "stage: shipped" in (folder / "intent.md").read_text(encoding="utf-8")
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    said = "changed since its last review: README.md"
    assert said in batch["batch"][0]["signals"], batch
    _hook(root, None)
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    body = _git(tree, "log", "-1", "--format=%B")
    assert "Changed since its last review: README.md\n" in body, body
    landed = metrics.parse_trailers(body)["landed"]
    assert landed == {"by": "person", "unreviewed": 1, "signals": "unknown"}, landed
    assert factory.landing._unreviewed_at_test(tree, folder, cfg) == [], "landed: nothing read"


# ---------------------------------------------------------------- a fix asked at landing (104)


@needs_uv
def test_an_agent_refused_on_its_closes_leaves_nothing_recorded(
    tmp_path, capsys, monkeypatch
) -> None:
    """228 R6: an agent refused because the intent's `closes:` can't go into the ledger writes
    nothing first: no landing step recorded, no session added, and no `claude` started."""
    root = _gated(tmp_path)
    tree = _ready(root, "fixed", "fixed's one")
    folder = tree / ".sdlc" / "work" / tree.name
    assert _run(capsys, factory.landing.cmd_land, tree, "001", "person")[0] == 0
    (folder / "reviews" / "land-1").mkdir(parents=True, exist_ok=True)
    intent = folder / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("\nid:", "\ncloses: [12]\nid:"))
    (folder / "runs" / "builder.sessions").write_text("a-builder-session\n", encoding="utf-8")
    step, sessions = folder / factory.run_records.LAND_STEP, folder / "runs" / "builder.sessions"
    before = {p: p.read_bytes() if p.is_file() else None for p in (step, sessions)}

    def refuse(root: Path, line: str) -> None:
        raise OSError("the ledger is locked")

    started: list = []
    monkeypatch.setattr(factory, "_append_ledger", refuse)
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: started.append(argv))
    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-review", "behaviour", None)
    assert code == 1, out
    assert out["refusals"][0].startswith("couldn't record the intent's closes: in the ledger:")
    assert {p: p.read_bytes() if p.is_file() else None for p in (step, sessions)} == before
    assert started == [], "no session started"


@needs_uv
def test_conflict_markers_outside_a_train_keep_their_words(tmp_path, capsys) -> None:
    """298 R8: outside a train, `resolve --continue`'s conflict-marker refusal still names
    `sdlc.py resolve <n> --continue` and `--abort`, never the train's eject."""
    root = _repo(tmp_path)
    tree = _ready(root, "alone", "alone's one")
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    assert (code, out["state"]) == (0, "committed"), out
    (root / "README.md").write_text("main's one\ntwo\nthree\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "main edits the first line")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", False, onto="main")
    assert out["state"] == "conflict" and "README.md" in out["conflicted"], out
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "001", True)
    assert code == 1 and "conflict markers left" in out["refusals"][0], out
    step = factory.run_records.read_land_step(
        (_folder(tree) / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    )
    plain = step["problems"][0]
    assert "sdlc.py resolve 001 --continue" in plain and "--abort" in plain, plain
    assert "eject" not in plain and "factory.py resolve" not in plain, plain


def _ignoring_base(tmp_path: Path) -> tuple[Path, Path]:
    """A worktree on `008-reopen-drafts` whose base branch, `main`, ignores `*.log` and whose own
    rules ignore nothing, and its change folder."""
    tree = tmp_path / "tree"
    tree.mkdir()
    (tree / ".gitignore").write_text("*.log\n", encoding="utf-8")
    _git(tree, "init", "-q", "-b", "main")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "init")
    _git(tree, "checkout", "-q", "-b", "008-reopen-drafts")
    (tree / ".gitignore").write_text("", encoding="utf-8")
    _git(tree, "commit", "-q", "-am", "the branch's rules ignore no log")
    return tree, tree / ".sdlc" / "work" / "008-reopen-drafts"


def test_one_reader_lists_the_untracked_paths_outside_a_change(tmp_path) -> None:
    """515 R1: `untracked_outside()` lists every untracked path outside the folder it is given and
    `STATE_FILES`, those the base branch ignores included: given the change's own folder, another
    change's file is listed, and given `.sdlc/work`, it isn't. The folder is named by its resolved
    path, so a worktree reached through a symlink still leaves the folder's own files out."""
    tree, folder = _ignoring_base(tmp_path)
    other = tree / ".sdlc" / "work" / "002-other"
    for path in (tree / "new.txt", folder / "notes.md", other / "notes.md",
                 tree / ".sdlc" / "last-id", tree / "debug.log"):  # fmt: skip
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("x\n", encoding="utf-8")
    entries = factory.landing._status_entries(tree)
    own = factory.landing.untracked_outside(entries, tree, folder)
    assert sorted(own) == [".sdlc/work/002-other/notes.md", "debug.log", "new.txt"], own
    every = factory.landing.untracked_outside(entries, tree, tree / ".sdlc" / "work")
    assert sorted(every) == ["debug.log", "new.txt"], every
    real = tmp_path / "real"
    (real / ".sdlc" / "work" / "001-x").mkdir(parents=True)
    link = tmp_path / "link"
    link.symlink_to(real, target_is_directory=True)
    entries = [("??", ".sdlc/work/001-x/notes.md"), ("??", "new.txt"), (" M", "README.md")]
    found = factory.landing.untracked_outside(entries, real, link / ".sdlc" / "work" / "001-x")
    assert found == ["new.txt"], found


def test_ship_args_and_the_fix_share_one_untracked_list(tmp_path) -> None:
    """298 R7 (2026-12-04-37), 515 R3: `_ship_args()` adds exactly the untracked files
    `untracked_outside()` lists but those the base branch ignores (`_base_ignored()`), and leaves
    those, run on a worktree holding one the build wrote, one the base branch ignores and the
    change folder's own (502 R12)."""
    tree, folder = _ignoring_base(tmp_path)
    (folder / "build").mkdir(parents=True)
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
    for name in ("new.txt", "debug.log"):
        (tree / name).write_text("x\n", encoding="utf-8")
    factory.snapshot_path(folder, 1).write_text("abc  new.txt\n", encoding="utf-8")
    every = factory.landing.untracked_outside(factory.landing._status_entries(tree), tree, folder)
    ignored = factory.landing._base_ignored(tree, every)
    assert sorted(every) == ["debug.log", "new.txt"] and ignored == {"debug.log"}, every
    args, why, _ = factory.landing._ship_args(tree, folder, {"owned": {}, "after": {}})
    assert why is None, why
    adds = [a for a in args if a.startswith("--add=")]
    assert adds == [f"--add={p}" for p in every if p not in ignored], args
    assert [a for a in args if a.startswith("--leave=")] == [f"--leave={p}" for p in ignored], args


def test_a_conflict_marker_is_matched_only_as_a_whole_line() -> None:
    """108: both resolves refuse a file only for a marker git writes, a whole line. Each script's
    own source and a register quoting the run mid-line (bug 51's wording, and the check the
    scripts held) pass; a real marker of each kind is refused, and the factory's copy of the
    pattern is `sdlc.py`'s."""
    assert factory.CONFLICT_MARKER_RE.pattern == sdlc.CONFLICT_MARKER_RE.pattern
    run = "<" * 7
    quoted = f'## [2026-11-17-51] [bug] A resolve refuses "{run}"\n\nif "{run}" in text:\n'
    sources = [Path(sdlc.__file__), Path(factory.__file__)]
    sources += [Path(sdlc.__file__), Path(factory.__file__)]
    texts = [quoted, "a heading\n========\n", *(p.read_text(encoding="utf-8") for p in sources)]
    real = [f"{run} HEAD\nours\n", "ours\n=======\ntheirs\n", f"theirs\n{'>' * 7} abc1234\n"]
    for mod in (factory, sdlc):
        for text in texts:
            assert not mod.CONFLICT_MARKER_RE.search(text), (mod.__name__, text[:60])
        for text in real:
            assert mod.CONFLICT_MARKER_RE.search(text), (mod.__name__, text)


# ---------------------------------------------------------------- escalations that clear (145)


@needs_uv
def test_land_check_shows_how_each_reason_was_cleared(tmp_path, capsys) -> None:
    """145 R13, R10: a cleared escalation still signals `the approver escalated`, so the gate
    never passes itself, and the question shows each reason with how it cleared; nothing the
    landing reads rewrites `decision.md`."""
    root = _repo(tmp_path)
    _config(root, '[commands]\ncheck = "true"\n')
    tree = _ready(root, "esc", "esc's one")
    folder = _folder(tree)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "decision.md").write_text(
        "DECISION: ESCALATE\n\nThree things.\n\n- IMPACT: minor — a test change\n"
        "- ESCALATED: gate: the gate was red on round 1\n"
        "- ESCALATED: look: the page reads oddly\n",
        encoding="utf-8",
    )
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] D1 (builder round 1, blocking): Keep drafts? → decided: 30 days\n",
        encoding="utf-8",
    )
    shown = (folder / "decision.md").read_bytes()
    _run(capsys, factory.cmd_decisions, tree, tree.name[:3])
    _run(capsys, factory.cmd_ask, tree, tree.name[:3], None)
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["escalations"] == ["D1: decided: 30 days", "D2: not cleared", "gate: not cleared"]
    ledger = folder / "decisions.md"
    text = ledger.read_text(encoding="utf-8").replace("- [ ] D2", "- [x] D2")
    ledger.write_text(text.replace("oddly\n", "oddly → decided: seen\n"), encoding="utf-8")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "built")
    assert sdlc.cmd_gate(tree, tree.name[:3]) == 0
    capsys.readouterr()
    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    [entry] = batch["batch"]
    assert entry["escalations"] == [
        "D1: decided: 30 days",
        "D2: seen",
        "gate: green on the build as it stands (attempt 1)",
    ]
    assert batch["clear"] is False and "the approver escalated" in entry["signals"]
    assert "  Escalated:\n  - D1: decided: 30 days\n  - D2: seen\n" in batch["shown"]
    assert (folder / "decision.md").read_bytes() == shown


def test_each_landing_step_change_writes_a_times_row(tmp_path, monkeypatch) -> None:
    """145 R19: a step that replaces another adds the one it replaces to `runs/land-times.jsonl`,
    its round and its seconds since its `SINCE:`; the same step and round again adds nothing."""
    root = _repo(tmp_path)
    folder = root / ".sdlc" / "work" / "001-timed"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text("---\nid: 001\nstage: test\n---\n", encoding="utf-8")
    clock = iter(["2026-11-18T10:00:00Z", "2026-11-18T10:00:30Z", "2026-11-18T10:00:30Z",
                  "2026-11-18T10:02:00Z"])  # fmt: skip
    monkeypatch.setattr(factory, "_utc_now", lambda: next(clock))
    factory._record_land(root, folder, "checks")
    factory._record_land(root, folder, "ship")
    factory._record_land(root, folder, "ship")
    factory._record_land(root, folder, "gate")
    raw = (folder / factory.run_records.LAND_TIMES).read_bytes()
    assert b"\r" not in raw
    rows = factory.run_records.read_land_times(raw.decode("utf-8"))
    assert rows == [
        {"step": "checks", "round": None, "seconds": 30.0},
        {"step": "ship", "round": None, "seconds": 90.0},
    ], rows
    # 162 R9: each row says when its step began, for close's lead time; the readers above pass
    # over the key, so the board's figures don't move.
    raw_rows = [json.loads(line) for line in raw.decode("utf-8").splitlines()]
    assert [r["since"] for r in raw_rows] == ["2026-11-18T10:00:00Z", "2026-11-18T10:00:30Z"]


def test_a_stop_record_holds_no_path_of_this_machine(tmp_path) -> None:
    """256: a stop's problems pass through `_placeholders()` before `runs/land-step.md` is
    written, so a refusal naming the checkout or the home directory leaves the marks, and the
    repo's scan (`tests/test_nothing_local.py`'s `forbidden()`) finds nothing in the record."""
    root = _repo(tmp_path)
    folder = root / ".sdlc" / "work" / "001-stopped"
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text("---\nid: 001\nstage: test\n---\n", encoding="utf-8")
    home = Path.home().as_posix()
    problems = [
        f"ran the change's own code: {root.as_posix()}/scripts/sdlc.py",
        f"see {home}/notes/why.md",
    ]
    factory._record_land(root, folder, "stop", problems)
    text = (folder / factory.run_records.LAND_STEP).read_text(encoding="utf-8")
    assert root.as_posix() not in text and f"{home}/" not in text, text
    assert "- PROBLEM: ran the change's own code: <path-to-clone>/scripts/sdlc.py" in text, text
    assert "- PROBLEM: see <home>/notes/why.md" in text, text
    scan = _load("nothing_local_for_land", ROOT / "tests" / "test_nothing_local.py")
    assert scan.forbidden(root) == []
    assert factory.run_records.read_land_step(text)["problems"] == [
        "ran the change's own code: <path-to-clone>/scripts/sdlc.py",
        "see <home>/notes/why.md",
    ]


@needs_uv
def test_nothing_rewrites_decision_md(tmp_path, capsys) -> None:
    """145 R10: on an escalated change, `decisions`, `ask`, `sdlc.py gate`, `land-check` and the
    board's state each leave `decision.md` byte for byte as the approver wrote it."""
    root = _repo(tmp_path)
    _config(root, '[commands]\ncheck = "true"\n')
    tree = _ready(root, "kept", "kept's one")
    folder = _folder(tree)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "decision.md").write_text(
        "DECISION: ESCALATE\n\nTwo things.\n\n- IMPACT: minor — a test change\n"
        "- ESCALATED: gate: the gate was red on round 1\n"
        "- ESCALATED: look: the page reads oddly\n",
        encoding="utf-8",
    )
    shown = (folder / "decision.md").read_bytes()
    ident = tree.name[:3]
    steps = [
        ("decisions", lambda: factory.cmd_decisions(tree, ident)),
        ("ask", lambda: factory.cmd_ask(tree, ident, None)),
        ("sdlc.py gate", lambda: sdlc.cmd_gate(tree, ident)),
        ("land-check", lambda: factory.landing.cmd_land_check(root, [])),
        ("the board's state", lambda: sdlc._load_board().state(root)),
    ]
    for name, step in steps:
        step()
        capsys.readouterr()
        assert (folder / "decision.md").read_bytes() == shown, name
    card = {c["change"]: c for c in sdlc._load_board().state(root)["changes"]}[tree.name]
    assert card["decision"] == "ESCALATE" and "decide D1" in card["needs"], card


def _ci(state: str) -> dict:
    red = state == "red"
    return {"state": state, "branch": "main", "sha": "abcdef1234567890", "runs": [],
            "failed": ["check"] if red else [], "url": "https://ci/1" if red else None,
            "why": None if red else "no CI"}  # fmt: skip


def test_a_red_base_is_a_signal(tmp_path, capsys, monkeypatch) -> None:
    """R9: CI red on the base's tip is a signal on the change, so the batch isn't `clear` and the
    gate is the person's."""
    root = _repo(tmp_path)
    tree = _ready(root, "plain", "plain's one")
    folder = tree / ".sdlc" / "work" / tree.name
    cfg = factory.load_config(tree)[0]
    pre, _ = factory.landing._preflight(folder, tree)
    signals, _ = factory.landing.land_signals(folder, tree, "READY", cfg, pre | {"ci": _ci("red")})
    assert "CI on main is red at abcdef1: https://ci/1" in signals, signals
    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is True, "the same batch, its base not red"
    real = factory.landing._preflight
    monkeypatch.setattr(
        factory.landing, "_preflight", lambda f, w: ((real(f, w)[0] or {}) | {"ci": _ci("red")}, "")
    )
    _, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    assert batch["clear"] is False, batch


def test_an_unknown_base_is_no_signal(tmp_path) -> None:
    root = _repo(tmp_path)
    tree = _ready(root, "plain", "plain's one")
    folder = tree / ".sdlc" / "work" / tree.name
    cfg = factory.load_config(tree)[0]
    pre, _ = factory.landing._preflight(folder, tree)
    for state in ("unknown", "pending", "green"):
        signals, _ = factory.landing.land_signals(
            folder, tree, "READY", cfg, pre | {"ci": _ci(state)}
        )
        assert not any("CI on" in s for s in signals), (state, signals)


@needs_uv
def test_a_close_reports_the_holds_it_released(tmp_path, capsys) -> None:
    """303 R8: `land --close` gives `released`, each open change whose hold names the closed one
    and waits on nothing else: an approving hold with `starts` and `why`, a plain one with
    `approves` null; one still waiting on another open change is left out; an approving hold
    whose other wait was dropped is reported, not starting, with why."""
    root = _repo(tmp_path)
    tree = _ready(root, "aa", "aa's one")
    held = {}
    for slug in ("held", "plain", "both", "gone", "dropwait"):
        code, _, said = factory._sdlc(["new", slug, "--tier", "1", "--worktree"], root)
        assert code == 0, said
        held[slug] = next(p for p in (root / ".claude" / "worktrees").iterdir()
                          if p.name.endswith(slug))  # fmt: skip
    run = factory.run_digest(factory._run_fields(held["held"], 1), None, [])
    for slug, ident, on, kw in (("held", "002", "001", ("build", run)), ("plain", "003", "001", ()),
                                ("both", "004", "001,003", ("build", run)),
                                ("dropwait", "006", "001,005", ("build", run))):  # fmt: skip
        code, out = _run(capsys, factory.holding.cmd_hold, held[slug], ident, on, *kw)
        assert code == 0, out
    gone = held["gone"] / ".sdlc" / "work" / held["gone"].name / "intent.md"
    gone.write_text(gone.read_text(encoding="utf-8").replace("stage: plan", "stage: dropped"),
                    encoding="utf-8", newline="\n")  # fmt: skip
    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    assert (code, out["state"]) == (0, "committed"), out
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    assert code == 0 and "merge" in out["done"], out
    # 434 R11: each item names the person's open instructions about it, none here.
    assert out["released"] == [
        {"change": "002-held", "approves": "build", "starts": True, "why": [], "instructions": []},
        {"change": "003-plain", "approves": None, "instructions": []},
        {
            "change": "006-dropwait",
            "approves": "build",
            "starts": False,
            "why": ["005 was dropped, not landed"],
            "instructions": [],
        },
    ], out["released"]
