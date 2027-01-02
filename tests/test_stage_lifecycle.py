"""A change's stages (523): `run_records.STAGE_LIFECYCLE` declares them in order, what moves a
change from one to the next, and which of them let each guarded step go ahead, and these hold the
code to it with the checks every lifecycle shares (`tests/lifecycles.py`). A stage added there fails
here until every function that decides by one has its cell, or says what it names. The files that
hold what each command does stay as they are; this holds which stage it leaves, which it refuses,
and what each reader makes of one."""

from __future__ import annotations

import ast
import json
import re
from collections.abc import Callable
from pathlib import Path

import in_process
import intents
import lifecycles
import pytest
from factory_helpers import (
    NAME,
    ROOT,
    UPGRADE_LINE,
    UPGRADE_Q,
    _build_report,
    _escalated,
    _files,
    _git,
    factory,
    sdlc,
)

STAGES = sdlc.run_records.STAGE_LIFECYCLE
STATES = lifecycles.states(STAGES)
WORK = Path(".sdlc") / "work" / NAME


@pytest.fixture(autouse=True)
def _in_process(monkeypatch, as_the_person) -> None:
    in_process.in_process(monkeypatch, factory, sdlc)


@pytest.fixture(scope="module")
def made(tmp_path_factory) -> dict[int | None, Path]:
    """The repos every case copies: `None`, no change yet; and by tier, change 008 opened in its
    worktree, written as its skills leave it, a Tier 2's spec and plan too."""
    where = tmp_path_factory.mktemp("stages")
    empty = where / "none"
    (empty / ".sdlc").mkdir(parents=True)
    (empty / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (empty / ".sdlc" / "last-id").write_text("7\n", encoding="utf-8")
    _git(empty, "init", "-q", "-b", "main")
    _git(empty, "add", "-A")
    _git(empty, "commit", "-q", "-m", "init")
    repos: dict[int | None, Path] = {None: empty}
    for tier in (1, 2):
        root = repos[tier] = lifecycles.copy_repo(empty, where / f"tier-{tier}")
        assert sdlc.cmd_new(root, "reopen-drafts", tier, None, worktree=True) == 0
        folder = _tree(root) / WORK
        text = intents.write(folder / "intent.md").read_text(encoding="utf-8")
        text = text.replace("impact:\n", "impact: none\n", 1) + "\n## Dropped\n\nNo.\n"
        (folder / "intent.md").write_text(text, encoding="utf-8")
        if tier == 2:
            _owed(folder)
    return repos


def _owed(folder: Path) -> None:
    """A Tier 2's spec and plan, written."""
    spec = "# 008 — spec\n\n## Requirements\n\nR1. It holds.\n"
    (folder / "spec.md").write_text(spec, encoding="utf-8")
    (folder / "plan.md").write_text("# 008 — plan\n\nWritten.\n", encoding="utf-8")


def _tree(root: Path) -> Path:
    return root / ".claude" / "worktrees" / NAME


def _put(root: Path, stage: str | None) -> Path:
    """Change 008's folder in the repo `root`, its `stage:` line set to `stage`, empty for None."""
    intent = _tree(root) / WORK / "intent.md"
    text = intent.read_text(encoding="utf-8")
    text, unplaced = factory.set_stage(text, stage or "", "2026-12-22")
    assert not unplaced
    intent.write_text(text, encoding="utf-8", newline="\n")
    return intent.parent


def _stage(root: Path) -> str | None:
    """The stage change 008 stands at in the repo `root`, None once it has no folder."""
    folders = [p for p in sdlc.change_dirs(root) if p.name == NAME]
    return sdlc._stage(folders[0]) if folders else None


def _out(capsys, fn: Callable, *args) -> tuple[int, dict]:
    capsys.readouterr()
    code = fn(*args)
    return code, json.loads(capsys.readouterr().out)


# ---------------------------------------------------------------- the two guards fixed (R15, R16)


def test_stage_makes_only_a_declared_move(tmp_path, capsys, made) -> None:
    """R15: `factory.py stage`, from each stage to each it takes: a declared move is made, the
    stage a change is at already is set again, and any other is refused, naming the stage it is
    at and those it may go to, its files byte for byte as they were; a change whose `stage:` can't
    be read goes nowhere."""
    root = lifecycles.copy_repo(made[1], tmp_path / "host")
    for at in STATES:
        may = [to for a, to, by in STAGES["transitions"] if (a, by) == (at, "stage")]
        for to in factory.STAGES:
            folder = _put(root, at)
            waits = folder / factory.run_records.READY_WAITS
            waits.parent.mkdir(exist_ok=True)
            waits.write_text("{}\n", encoding="utf-8")
            before = _files(folder)
            code, out = _out(capsys, factory.cmd_stage, _tree(root), "008", to)
            if to == at or to in may:
                assert (code, _stage(root)) == (0, to), (at, to, out)
                continue
            assert code == 1 and _files(folder) == before, (at, to, out)
            assert f"at stage: {at}" in out["refusals"][0], out
            assert all(each in out["refusals"][0].split("at stage:")[1] for each in may), out
            assert bool(may) != ("moves to nowhere" in out["refusals"][0]), out


def test_no_move_the_factory_makes_is_refused(tmp_path, capsys, made) -> None:
    """R15: the moves autopilot's steps and the build skill's commands make, each run in order
    from the stage its change is at, and run twice, as a rerun does."""
    steps = {
        step: [argv[2] for argv in argvs if argv[0] == "stage"]
        for step, argvs in factory.autopilot.AUTOPILOT_STEPS.items()
    }
    at = {"spec": "plan", "start": "plan", "finish": "build"}
    assert {step for step, to in steps.items() if to} == set(at)
    skill = ROOT / "plugins" / "factory" / "skills" / "build"
    text = "".join(p.read_text(encoding="utf-8") for p in sorted(skill.glob("*.md")))
    named = re.findall(r"stage <NNN> (\w+)", text)
    walks = [*((at[s], steps[s]) for s in at), ("plan", ["design", "build", "test"])]
    walks.append(("plan", ["build", "test"]))
    assert named and set(named) <= {to for _, walk in walks for to in walk}
    root = lifecycles.copy_repo(made[2], tmp_path / "host")
    for start, walk in walks:
        _put(root, start)
        for to in walk:
            for _ in range(2):
                code, out = _out(capsys, factory.cmd_stage, _tree(root), "008", to)
                assert (code, _stage(root)) == (0, to), (start, walk, out)


def test_ship_refuses_a_dropped_change(tmp_path, capsys, made) -> None:
    """R16: a dropped change is never stamped shipped: refused before the first write, naming the
    close that records it."""
    root = lifecycles.copy_repo(made[1], tmp_path / "host")
    folder = _put(root, "dropped")
    before, index = _files(folder), _git(_tree(root), "status", "--porcelain")
    assert sdlc.cmd_ship(_tree(root), "008") == 1
    assert "/sdlc:close 008" in capsys.readouterr().err
    assert _files(folder) == before and _git(_tree(root), "status", "--porcelain") == index


# ---------------------------------------------------------------- the moves (R12, R14)


@pytest.mark.portable
def test_the_stages_and_their_order_are_the_tables() -> None:
    """R12: every stage `sdlc.py` knows and every one a factory step sets, by name and in order,
    which history holds, and both read from the table."""
    declared = ["plan", "spike", "design", "build", "test", "ship", "shipped", "dropped"]
    assert list(STAGES["states"]) == declared == sdlc.STAGES
    assert factory.STAGES == ("plan", "design", "build", "test")
    for script in (sdlc, factory):
        given = next(n.value for n in lifecycles.script_tree(Path(script.__file__)).body
                     if isinstance(n, ast.Assign)
                     and getattr(n.targets[0], "id", "") == "STAGES")  # fmt: skip
        named = {n.value for n in ast.walk(given) if isinstance(n, ast.Constant)}
        assert "STAGE_LIFECYCLE" in ast.unparse(given) and not named & set(declared), script


def test_each_command_makes_its_declared_moves_and_no_other(
    tmp_path, capsys, monkeypatch, made
) -> None:
    """R14: `new`, `stage`, `upgrade`, `restart`, `ship`, `drop` and `close`, run on a change in
    each stage, make the declared moves alone, and every declared one is seen."""

    def run(state: str | None, command: str, way: str | None) -> list[str | None]:
        root = lifecycles.copy_repo(
            made[1 if state else None], tmp_path / f"{state}-{command}-{way}"
        )
        tree = _tree(root) if state else root
        if state:
            _put(root, state)
        if state and command == "restart":
            _escalated(tree)
        if state and command == "close":
            _git(tree, "add", "-A")
            _git(tree, "commit", "-q", "-m", "008's folder")
        if way == "proposed":  # its pull request never merged, or `drop` refuses it (527)
            sdlc._replace_json(root / ".git", root / ".git" / sdlc.PROPOSALS, {NAME: {}})
        monkeypatch.chdir(root if command == "close" else tree)
        before = _stage(root)
        {
            "new": lambda: sdlc.cmd_new(root, "reopen-drafts", 1, None, worktree=True),
            "stage": lambda: factory.cmd_stage(tree, "008", way),
            "upgrade": lambda: sdlc.cmd_upgrade(tree, "008"),
            "restart": lambda: factory.cmd_restart(tree, "008", None),
            "ship": lambda: sdlc.cmd_ship(tree, "008"),
            "drop": lambda: sdlc.cmd_drop(tree, "008"),
            "close": lambda: sdlc.closing.cmd_close(root, "008", False),
        }[command]()
        monkeypatch.chdir(tmp_path)
        return [before, _stage(root)]

    ways = {(state, "stage"): factory.STAGES for state in STATES}
    ways["shipped", "drop"] = (None, "proposed")
    wrong = lifecycles.wrong_moves(STAGES, run, ways)
    capsys.readouterr()
    assert not wrong, wrong


def test_vet_accepts_each_move_a_person_makes(tmp_path, made) -> None:
    """R14: each `by hand` row is an edit of the `stage:` line, checked as one: `vet` accepts the
    stage it sets on a change with what its tier owes, and refuses one the table doesn't declare."""
    for tier in (1, 2):
        root = lifecycles.copy_repo(made[tier], tmp_path / f"tier-{tier}")
        rows = [(at, to) for at, to, by in STAGES["transitions"] if by == lifecycles.BY_HAND]
        assert rows
        for at, to in rows:
            _put(root, at)
            _put(root, to)
            assert not sdlc.analyze(root)["problems"], (tier, at, to)
        _put(root, "review")
        assert "stage must be one of" in str(sdlc.analyze(root)["problems"])


# ---------------------------------------------------------------- the guards (R13, R18)


def _decided(root: Path) -> None:
    """Change 008 as a stopped train leaves it: its approver's READY, its landing commit made and
    not closed, and what each step past the decision asks for."""
    folder = _put(root, "shipped")
    (folder / "decision.md").write_text("DECISION: READY\n\n- IMPACT: none\n", encoding="utf-8")
    check = "# Checks\n\n## It holds\n\n```sh\nmake it\n```\n"
    (folder / "checks.md").write_text(check, encoding="utf-8")
    said = "# Decisions\n\n- [x] R1 (person, patch): Say it plainly.\n"
    (folder / "decisions.md").write_text(said, encoding="utf-8")
    _git(_tree(root), "add", "-A")
    _git(_tree(root), "commit", "-q", "-m", f"It lands\n\n{factory.run_records.LANDED}: by=person")


def _upgrading(root: Path) -> None:
    """Change 008's builder asked for a Tier 2 and the person said yes."""
    _build_report(_tree(root), 1, f"- DECISION: [blocking] {UPGRADE_Q}\n")
    ledger = _tree(root) / WORK / "decisions.md"
    ledger.write_text(f"# Decisions\n\n{UPGRADE_LINE}", encoding="utf-8")


def _other(root: Path) -> None:
    """Another change open, 009, for 008 to wait on."""
    assert sdlc.cmd_new(root, "other", 1, None, worktree=True) == 0


def _approved(root: Path) -> None:
    """008 held for 009 by a yes that approved its run, and 009 closed since."""
    _other(root)
    folder = _put(root, "design")
    if factory.change_tier(folder) == 1:
        _put(root, "plan")
    intent = folder / "intent.md"
    text = factory.holding.set_depends(intent.read_text(encoding="utf-8"), ["009"])
    intent.write_text(text, encoding="utf-8")
    out = factory._start_out(_tree(root), "008", "build")[0]
    held = factory.holding.cmd_hold(_tree(root), "008", "009", "build", out["hold"]["run"])
    assert held == 0
    _git(root, "commit", "-q", "--allow-empty", "-m", "Close 009-other")


def _held(root: Path) -> None:
    """008 held for 009, still open."""
    _other(root)
    _put(root, "plan")
    assert factory.holding.cmd_hold(_tree(root), "008", "009") == 0


def _waits(root: Path, stage: str, capsys) -> bool:
    """Whether `hold --wait` waits on, rather than answer at once."""

    class Waited(Exception):
        pass

    def pause(seconds: float) -> None:
        raise Waited

    with pytest.MonkeyPatch.context() as patched:
        patched.setattr(factory.holding, "_pause", pause)
        try:
            factory.holding.cmd_hold(_tree(root), "008", None, wait=True)
        except Waited:
            return True
    return False


def _committed(root: Path, stage: str, capsys) -> bool:
    _git(_tree(root), "add", "-A")
    _git(_tree(root), "commit", "-q", "--allow-empty", "-m", "008's folder")
    return _out(capsys, sdlc.closing.cmd_close, root, "008", True)[0] == 0


def _ran(fn: Callable, *args) -> Callable:
    """Whether the command goes ahead on change 008, from its worktree."""
    return lambda root, stage, capsys: _out(capsys, fn, _tree(root), "008", *args)[0] == 0


def _owes(name: str) -> Callable:
    """Whether the change owes file `name` in its stage, as `artifact_gaps()` reads it, and `vet`
    with it but for a dropped change, exempt before it asks."""

    def ask(root: Path, stage: str, capsys) -> bool:
        folder = _tree(root) / WORK
        (folder / name).unlink()
        gaps = [g["file"] for g in sdlc.artifact_gaps(folder, root, "vet")]
        found = [p["detail"] for p in sdlc.analyze(root)["problems"]]
        assert (name in gaps) == any(f"has no {name}" in d for d in found) or stage == "dropped"
        return name in gaps

    return ask


def _started(root: Path, stage: str, capsys) -> bool:
    return not factory._start_out(_tree(root), "008", "build")[0]["refusals"]


def _released(root: Path, stage: str, capsys) -> bool:
    out, folder = factory._start_out(_tree(root), "008", "build")
    return factory.holding.release_state(_tree(root), folder, out)["starts"]


def _lands(root: Path, stage: str, capsys) -> bool:
    folder = _tree(root) / WORK
    return factory.landing._land_readiness(_tree(root), folder, "person")["refusal"] is None


def _listed(root: Path, stage: str, capsys) -> bool:
    return [r["change"] for r in factory.parking.ready(root)] == [NAME]


# Each guarded step: its guard in the table, the tiers it takes, how its change is made ready but
# for its stage, and whether it goes ahead. A guard named for a command is where its moves start.
GUARDED = {
    "factory.cmd_start": ("starts", (1, 2), None, _started),
    "factory.cmd_fresh": ("starts", (1, 2), None, _ran(factory.cmd_fresh)),
    "patch_round.cmd_patch": ("patches", (1,), _decided, _ran(factory.patch_round.cmd_patch, "R1")),
    "factory.cmd_restart": ("restart", (1,), lambda root: _escalated(_tree(root)),
                            _ran(factory.cmd_restart, None)),
    "sdlc.cmd_upgrade": ("upgrade", (1,), None, _ran(sdlc.cmd_upgrade)),
    "factory.cmd_upgrade": ("upgrade", (1,), _upgrading, _ran(factory.cmd_upgrade)),
    "holding.cmd_hold": ("holds", (1, 2), _other, _ran(factory.holding.cmd_hold, "009")),
    "holding.hold_wait": ("holds", (1, 2), _held, _waits),
    "holding.release_state": ("holds", (1, 2), _approved, _released),
    "landing.cmd_precheck": ("prechecks", (1,), _decided, _ran(factory.landing.cmd_precheck)),
    "sdlc.artifact_gaps spec": ("owes_spec", (2,), None, _owes("spec.md")),
    "sdlc.artifact_gaps plan": ("owes_plan", (2,), None, _owes("plan.md")),
    "landing._land_readiness": ("lands", (1,), _decided, _lands),
    "parking.ready": ("lands", (1,), _decided, _listed),
    "closing._close_refusals": ("closes", (1,), None, _committed),
    "closing._checkout_refusals": ("closes", (1,), None, _committed),
}  # fmt: skip


def _allowed(guard: str, tier: int) -> set[str]:
    """The stages the table lets a step guarded by `guard` go ahead in, for a change at `tier`."""
    if guard not in STAGES:
        return set(sdlc.run_records.starts_from(STAGES, guard))
    return {each if isinstance(each, str) else each[1] for each in STAGES[guard]
            if isinstance(each, str) or each[0] == tier}  # fmt: skip


@pytest.mark.portable
def test_each_guard_lets_its_step_go_ahead_where_it_always_has() -> None:
    """R13: what each guard holds, written out: the code follows the table, so a state taken out of
    one changes what the step does, and shows here."""
    late = {"build", "test", "ship", "shipped"}
    assert {guard: tuple(_allowed(guard, tier) for tier in (1, 2)) for guard in [
        *lifecycles.guards(STAGES), "restart", "upgrade"]} == {
        "starts": ({"plan", "build"}, {"plan", "design", "build"}),
        "holds": ({"plan"}, {"plan", "design"}),
        "patches": ({"test", "shipped"},) * 2, "prechecks": ({"build"},) * 2,
        "owes_spec": (late | {"design"},) * 2, "owes_plan": (late,) * 2,
        "lands": ({"test", "shipped"},) * 2, "closes": ({"shipped", "dropped"},) * 2,
        "restart": ({"test"},) * 2, "upgrade": ({"plan", "build"},) * 2,
    }  # fmt: skip


@pytest.fixture(scope="module")
def readied(made, tmp_path_factory) -> Callable[[str, int], Path]:
    """The repo a guarded step's cases copy, change 008 ready for it but for its stage."""
    where, repos = tmp_path_factory.mktemp("readied"), {}

    def of(step: str, tier: int) -> Path:
        ready = GUARDED[step][2]
        if ready is None:
            return made[tier]
        if (ready, tier) not in repos:
            repos[ready, tier] = lifecycles.copy_repo(made[tier], where / str(len(repos)))
            ready(repos[ready, tier])
        return repos[ready, tier]

    return of


def _goes_ahead(step: str, tier: int, stage: str, made: Path, where: Path, capsys) -> bool:
    root = lifecycles.copy_repo(made, where / f"{tier}-{stage}")
    _put(root, stage)
    return GUARDED[step][3](root, stage, capsys)


@pytest.mark.parametrize("step", GUARDED)
def test_a_guarded_step_refuses_every_stage_its_guard_leaves_out(
    tmp_path, capsys, readied, step
) -> None:
    """R18: the step, run on a change in every stage, goes ahead in those its guard names and is
    refused in the rest, one with no readable `stage:` included."""
    guard, tiers, *_ = GUARDED[step]
    for tier in tiers:
        made = readied(step, tier)
        ahead = {s for s in STATES
                 if _goes_ahead(step, tier, s, made, tmp_path, capsys)}  # fmt: skip
        assert ahead == _allowed(guard, tier), (step, tier)


@pytest.mark.parametrize("step", GUARDED)
def test_a_guarded_step_follows_a_stage_added_to_its_guard(
    tmp_path, capsys, monkeypatch, readied, step
) -> None:
    """R13: `spike`, in no guard, is refused, and goes ahead once the step's guard in the table
    names it: the function holds no list of its own."""
    guard, tiers, *_ = GUARDED[step]
    tier = tiers[-1]
    made = readied(step, tier)
    assert not _goes_ahead(step, tier, "spike", made, tmp_path / "before", capsys)
    _add(monkeypatch, guard, "spike", tier)
    assert _goes_ahead(step, tier, "spike", made, tmp_path / "after", capsys)


# What each script names at load, as the table's own value: `(script, name, guard)`.
NAMED = (
    (factory, "STARTS", "starts"), (factory, "HOLDS", "holds"), (sdlc, "UPGRADE_FROM", "upgrade"),
    (sdlc, "SPEC_REQUIRED_FROM", "owes_spec"), (sdlc, "PLAN_REQUIRED_FROM", "owes_plan"),
)  # fmt: skip


def _add(monkeypatch, guard: str, stage: str, tier: int) -> None:
    """`stage` added to `guard` in the table, in each script's copy of it, and in the name each
    script gives the guard at load."""
    for script in (sdlc, factory):
        table = script.run_records.STAGE_LIFECYCLE
        if guard in table:
            pair = isinstance(table[guard][0], tuple)
            monkeypatch.setitem(table, guard, (*table[guard], (tier, stage) if pair else stage))
        else:
            row = next(row for row in table["transitions"] if row[2] == guard)
            monkeypatch.setitem(table, "transitions", (*table["transitions"], (stage, *row[1:])))
        for owner, name, key in NAMED:
            if owner is script and key == guard:
                read = table.get(guard) or script.run_records.starts_from(table, guard)
                given = {"build": read} if name == "STARTS" else read
                monkeypatch.setattr(script, name, given)


@pytest.mark.portable
def test_no_guard_holds_a_stage_list_of_its_own() -> None:
    """R13: each guard's name is the table's own value, and no guarded function compares a stage
    with a list written in it. The finder is shown to catch a sample."""
    for script, name, guard in NAMED:
        table = script.run_records.STAGE_LIFECYCLE
        given = getattr(script, name)
        given = given["build"] if name == "STARTS" else given
        if guard in table:
            assert given is table[guard], name
        else:
            assert given == script.run_records.starts_from(table, guard), name
        source = lifecycles.script_tree(Path(script.__file__))
        value = next(n.value for n in source.body if isinstance(n, ast.Assign)
                     and getattr(n.targets[0], "id", "") == name)  # fmt: skip
        assert "STAGE_LIFECYCLE" in ast.unparse(value), name

    def lists(fn: ast.AST) -> list[str]:
        """Each comparison in `fn` with a tuple, list or set holding a stage, or a pair of one."""
        found = []
        for n in ast.walk(fn):
            if not isinstance(n, ast.Compare) or not isinstance(n.ops[0], ast.In | ast.NotIn):
                continue
            held = [c for c in n.comparators if isinstance(c, ast.Tuple | ast.List | ast.Set)]
            words = {x.value for c in held for x in ast.walk(c) if isinstance(x, ast.Constant)}
            found += [ast.unparse(n)] if words & set(STAGES["states"]) else []
        return found

    sample = "def f(stage, tier):\n    return stage in ('test', 'shipped') or stage == 'test'\n"
    assert lists(ast.parse(sample)) == ["stage in ('test', 'shipped')"]
    functions = lifecycles.all_functions()
    again = lifecycles.all_functions()
    assert again is not functions, "670 R13: a fresh dict each call"
    assert again.keys() == functions.keys()
    assert all(again[n] is functions[n] for n in functions), "670 R13: each script parsed once"
    guarded = {step.split()[0] for step in GUARDED} | {
        "factory._start_out", "patch_round.patch_offer", "sdlc.analyze", "factory.cmd_stage",
    }  # fmt: skip
    held = {name: lists(functions[name]) for name in guarded if lists(functions[name])}
    assert not held, held


# ---------------------------------------------------------------- the readers (R17)

board = sdlc._load_board()
NOW = 1_800_000_000.0
AT = "2026-12-22T08:00:00Z"
PATCH = {"state": "running", "round": 1, "built": [], "gate": None, "reviews": [], "builds": []}


def _rec(stage: str | None, **more) -> dict:
    """A change's fields as `status` and the board read them, each signal that counts at some
    stage standing, so an answer turns on `stage` alone."""
    rec = {
        "id": "008", "slug": "reopen-drafts", "change": NAME, "tier": 2, "stage": stage,
        "mode": "factory", "problems": [], "decision": "ESCALATE", "spec_filled": True,
        "pending": [{"id": "D1", "text": "Keep it?"}], "land_stop": {"after": "gate"},
        "now": "2026-12-22T10:00:00Z", "patch": PATCH, "patch_rounds": [PATCH],
    }  # fmt: skip
    return rec | more


def _run(root: Path) -> Path:
    """008's folder with a factory run's records: a review round's reading, a landing's under way,
    the approver's call, a drafted spec and what the run cost."""
    folder = _tree(root) / WORK
    records = {
        "decision.md": "DECISION: READY\n", "runs/step.md": "STEP: review\nROUND: 1\n",
        "runs/owed.md": f"NEXT: review\nOWED: wait\nBY: verdicts\nAT: {AT}\n",
        "runs/land-step.md": "STEP: gate\n", "runs/spec-draft.md": "Drafted.\n",
        "runs/costs.jsonl": json.dumps({"role": "approver", "started": AT, "ended": AT}) + "\n",
    }  # fmt: skip
    for name, text in records.items():
        (folder / name).parent.mkdir(exist_ok=True)
        (folder / name).write_text(text, encoding="utf-8")
    return folder


def _card(root: Path) -> dict:
    return board._entry(root, root, _tree(root) / WORK, "main", None, NOW)


def _both(ask: Callable) -> Callable:
    """`ask` of the change built by hand, then of the factory's."""

    def asked(root: Path, stage: str | None, capsys) -> tuple:
        by_hand = ask(root, stage, capsys)
        _run(root)
        return by_hand, ask(root, stage, capsys)

    return asked


def _shown(root: Path, stage: str | None, capsys) -> str | None:
    """The heading `status` shows the change under."""
    capsys.readouterr()
    assert sdlc.cli_status(root, root, sdlc._parser("", True).parse_args(["status"])) == 0
    said, under = [], ""
    for line in capsys.readouterr().out.splitlines():
        under = line.split(":")[0].removeprefix("■ ") if line.startswith("■") else under
        said += [under] if line.startswith("    008") else []
    return ", ".join(said) or None


def _track(root: Path, stage: str | None, capsys) -> str | None:
    """The card's track, by the record each stage reads it from."""
    _run(root)
    track = _card(root)["progress"]
    return track and f"{track['kind']}, at {track['step']}"


def _drafting(root: Path, stage: str | None, capsys) -> bool:
    folder = _run(root)
    (folder / "runs" / "step.md").unlink()
    return board._spec_progress(_rec(stage, artifacts=[], unfilled=[]), folder, NOW) is not None


def _seen(root: Path, stage: str | None, capsys) -> tuple:
    """How far a change built by hand has got, its review written, at Tier 1 and at Tier 2."""
    folder = _tree(root) / WORK
    (folder / "findings.md").write_text("# Findings\n", encoding="utf-8")
    recs = [_rec(stage, tier=tier, mode="manual") for tier in (1, 2)]
    return tuple(sdlc.seen_stage(rec, folder, root, "main") for rec in recs)


def _on_board(root: Path, stage: str | None, capsys) -> tuple[bool, bool]:
    """Whether the board shows the change from its worktree, and once only its folder is left."""
    intent = (_tree(root) / WORK / "intent.md").read_text(encoding="utf-8")
    left = root / ".sdlc" / "work" / "007-left"
    left.mkdir(parents=True)
    (left / "intent.md").write_text(intent, encoding="utf-8")
    shown = [folder.name for folder in board._on_board(root)]
    return NAME in shown, "007-left" in shown


def _of(fn: Callable, **more) -> Callable:
    """`fn` asked of the change's fields, none read from a file."""
    return lambda root, stage, capsys: fn(_rec(stage, **more))


def _owed_read(root: Path, stage: str | None, capsys) -> bool:
    """Whether a reading takes the step the run's supervisor owes."""
    folder = _run(root)
    owed = f"NEXT: gate\nOWED: supervisor\nBY: verdicts\nAT: {AT}\n"
    (folder / "runs" / "owed.md").write_text(owed, encoding="utf-8")
    return sdlc._stall_reading(root)(folder, _rec(stage))["owed"] is not None


def _next(rec: dict) -> tuple:
    """The step the board names for a change built by hand, and for one a train put back, which
    only a shipped one can be."""
    backs = (False, rec["stage"] == "shipped")
    return tuple(board.next_action(rec | {"mode": "manual", "put_back": b}) for b in backs)


def _patched(fn: Callable) -> Callable:
    """Whether `fn` shows a patch round under way, on the change as it is, then put back."""
    return _of(lambda rec: tuple(fn(rec | {"put_back": b}) is not None for b in (False, True)))


def _shipping(root: Path, stage: str | None, capsys) -> bool:
    sdlc._write_ship_marker(root, NAME, "gate")
    now = sdlc.datetime.now(sdlc.UTC).timestamp()
    return sdlc.shipping_of(root, NAME, stage, now) is not None


def _waited_on(root: Path, stage: str | None, capsys) -> list[str]:
    """What another card that names 008 in its `depends_on` waits on."""
    after = _rec("plan", id="009", slug="other", change="009-other", depends_on=[8])
    board._mark_waits([_rec(stage), after], NOW)
    return after["waits_on"]


def _seeds_wait(root: Path, stage: str | None, capsys) -> list[str]:
    """What a seed waits on whose `After:` names the seed 008 takes, as `next_up()` reads it."""
    register = root / ".sdlc" / "work" / "inbox.md"
    register.parent.mkdir(parents=True, exist_ok=True)
    register.write_text(
        "# Inbox\n\n## [2026-12-01-1] [idea] Keep drafts\n\nKeep.\n\n"
        '## [2026-12-01-2] [idea] Sort drafts\n\nSort.\nAfter: "Keep drafts"\n',
        encoding="utf-8",
    )
    cfg, today = sdlc.load_config(root)[0], sdlc.date(2026, 12, 22)
    found = sdlc.next_up(root, cfg, [_rec(stage, idea="2026-12-01-1")], today)
    return found["seeds"]["2026-12-01-2"]["depends_on"]


def _cells(*answers: tuple) -> dict:
    """Each state's cell from `(answer, "<states>")`, `-` for no readable stage: every state is
    written out, so one added to the table has no cell until it is."""
    return {None if at == "-" else at: said for said, states in answers for at in states.split()}


IDLE = {"owed": {"owed": "supervisor", "next": "gate", "at": AT}, "live": False}
ANSWERED = {"pending": [], "land_stop": None, "ledger_lines": ["D1"], "patch": None}
# A patch round runs at `test`, and at `shipped` on a change a train put back alone: each cell is
# the change as it is, then put back.
PATCHED = _cells(
    ((True, True), "test"), ((False, True), "shipped"),
    ((False, False), "- plan spike design build ship dropped"),
)  # fmt: skip
# What each function that says what `status` or the board shows by a change's stage makes of one
# in each: the function, how it is asked, and its answer by stage. Asked twice where a change built
# by hand and the factory's differ, by hand first.
READERS = {
    "sdlc.cli_status": (_both(_shown), _cells(
        (("Needs you", "Needs you"), "- spike ship"), (("Planned", "Designing"), "plan"),
        (("Designing", "Designing"), "design"), (("Building", "Building"), "build"),
        (("Needs you", "Landing"), "test"), (("Landing", "Landing"), "shipped dropped"),
    )),
    "board._entry": (_both(lambda root, stage, capsys: _card(root)["column"]), _cells(
        (("needs-you", "needs-you"), "- spike ship"), (("planned", "designing"), "plan"),
        (("designing", "designing"), "design"), (("building", "building"), "build"),
        (("needs-you", "landing"), "test"), (("landing", "landing"), "shipped dropped"),
    )),
    "sdlc.column": (_of(lambda rec: tuple(
        sdlc.column(rec | {"mode": mode, "decision": said})
        for mode, said in (("manual", None), ("factory", None), ("factory", "READY"))
    ), patch=None), _cells(
        (("needs-you",) * 3, "- spike ship"), (("planned",) * 3, "plan"),
        (("designing",) * 3, "design"), (("building",) * 3, "build"),
        (("needs-you", "building", "ready"), "test"), (("landing",) * 3, "shipped dropped"),
    )),
    "sdlc.needs_of": (_of(sdlc.needs_of), _cells(
        ([], "- spike design ship dropped"), (["approve its spec"], "plan"),
        (["decide D1"], "build"),
        (["landing stopped at gate", "decide D1", "read the escalation"], "test"),
        (["landing stopped at gate"], "shipped"),
    )),
    "sdlc.seen_stage": (_seen, _cells(
        (("ready", None), "plan"), (("ready", "ready"), "design build"),
        ((None, None), "- spike test ship shipped dropped"),
    )),
    "sdlc.held_step": (_of(sdlc.held_step, held=["009"]), _cells(
        ("/sdlc-factory:build 008", "plan design"),
        (None, "- spike build test ship shipped dropped"),
    )),
    "sdlc.decide_step": (_of(sdlc.decide_step, needs=["decide D1"]), _cells(
        ("/sdlc-factory:decide 008", "test"),
        (None, "- plan spike design build ship shipped dropped"),
    )),
    "sdlc.patching_step": (_patched(sdlc.patching_step), PATCHED),
    # A patch round opened since a stopped landing answers it only at the landing's stages (846).
    "sdlc.land_fix": (_of(lambda rec: (sdlc.land_fix(rec) or {}).get("state"),
                          land_stop={"after": "gate", "patched": 0},
                          patch={"round": 1, "state": "done", "why": None}), _cells(
        ("done", "test shipped"), (None, "- plan spike design build ship dropped"),
    )),
    "sdlc.answered": (_of(sdlc.answered, **ANSWERED), _cells(
        (True, "test"), (False, "- plan spike design build ship shipped dropped"),
    )),
    "sdlc.stalled_of": (_of(lambda rec: sdlc.stalled_of(rec) is not None, **IDLE), _cells(
        (True, "build"), (False, "- plan spike design test ship shipped dropped"),
    )),
    "sdlc._stall_reading": (_owed_read, _cells(
        (True, "build"), (False, "- plan spike design test ship shipped dropped"),
    )),
    "sdlc.shipping_of": (_shipping, _cells(
        (True, "- plan spike design build test ship"), (False, "shipped dropped"),
    )),
    "sdlc.next_up": (_seeds_wait, _cells(
        (["008"], "- plan spike design build test ship shipped"), ([], "dropped"),
    )),
    "board.next_action": (_of(_next, patch=None, decision=None), _cells(
        (("/sdlc:ship",) * 2, "- spike test ship"), (("/sdlc:spec",) * 2, "plan"),
        (("plan mode, then build it",) * 2, "design"),
        (("build it, then /sdlc:ship",) * 2, "build"),
        (("/sdlc:close 008", "/sdlc-factory:land 008"), "shipped"),
        (("/sdlc:close 008",) * 2, "dropped"),
    )),
    "board._progress": (_track, _cells(
        ("build, at review", "- plan spike design build ship"),
        ("land, at gate", "test shipped"), ("build, at done", "dropped"),
    )),
    "board._spec_progress": (_drafting, _cells(
        (True, "plan design"), (False, "- spike build test ship shipped dropped"),
    )),
    "board._patching": (_patched(board._patching), PATCHED),
    "board.unbuilt_row": (_of(lambda rec: board.unbuilt_row(rec)["unbuilt_row"], unbuilt=[
        {"id": "D1", "source": "code round 1", "question": "Keep it?"}]), _cells(
        ("Answers not built · build it first", "test"),
        (None, "- plan spike design build ship shipped dropped"),
    )),
    "board.yours": (_of(lambda rec: board.yours(rec)["words"], column="needs-you",
                        needs=["decide D1"], land_stop=None), _cells(
        ("Escalated · answer D1", "test"),
        ("decide D1", "- plan spike design build ship shipped dropped"),
    )),
    "board._on_board": (_on_board, _cells(
        ((True, True), "- plan spike design build test ship"),
        ((True, False), "shipped dropped"),
    )),
    "board._open_names": (_of(lambda rec: board._open_names([rec])), _cells(
        ([NAME], "- plan spike design build test ship shipped"), ([], "dropped"),
    )),
    "board._mark_waits": (_waited_on, _cells(
        (["008"], "- plan spike design build test ship shipped"), ([], "dropped"),
    )),
    "run_records.landing": (lambda root, stage, capsys: sdlc.run_records.landing(
        _run(root), stage)[0], _cells(
        (True, "test shipped"), (False, "- plan spike design build ship dropped"),
    )),
    "run_records.run_span": (lambda root, stage, capsys: sdlc.run_records.run_span(
        _run(root), stage, True)["ended"] is not None, _cells(
        (True, "test shipped dropped"), (False, "- plan spike design build ship"),
    )),
}  # fmt: skip


@pytest.mark.portable
def test_every_reader_has_a_cell_for_every_stage() -> None:
    """R17: a stage declared and left out of a reader is named."""
    gone = lifecycles.missing_cells(STAGES, READERS)
    assert not gone, "no cell for " + ", ".join(gone)


@pytest.mark.parametrize("state", STATES)
def test_every_reader_says_what_its_cell_does(tmp_path, capsys, made, state) -> None:
    """R17: each reader, asked of a change in `state`, says its cell."""

    def answer(ask: Callable):
        root = lifecycles.copy_repo(made[1], tmp_path / str(len(list(tmp_path.iterdir()))))
        _put(root, state)
        return ask(root, state, capsys)

    wrong = lifecycles.wrong_cells(READERS, state, answer)
    assert not wrong, "\n".join(wrong)


# The guarded functions the cells above don't hold: every stage of each is run, with what its step
# does in it, by the test named.
RUN_IN_EVERY_STAGE = {
    "factory._start_out": "R18, as `start`", "patch_round.patch_offer": "R18, as `patch`",
    "sdlc.analyze": "R18, beside `artifact_gaps()`", "factory.cmd_stage": "R14, R15",
    "sdlc.cmd_ship": "R14, R16", "sdlc.cmd_drop": "R14",
    "run_records.plan_owed": "R18, as `artifact_gaps()`'s plan (597)",
} |{step.split()[0]: "R18" for step in GUARDED if step != "factory.cmd_start"}  # fmt: skip

# The functions that ask only whether the stage is one of a few, by the stages each one's source
# names and those it doesn't: a stage added to the table is in neither, so each group fails until
# it says there what it makes of it.
NAMES = {
    ("dropped", "plan spike design build test ship shipped"): (
        "land_change._close_pr closing._close_steps land_change._landed_drop closing._machine_line "
        "closing._spec_trailer closing._use_lines closing._step_verify closing.measure_change "
        "factory._open_names holding.dep_states holding.waits_on landing.released_by "
        "machine_pool.gate_dependents retro._intent_follow sdlc._change_record "
        "sdlc._hand_dependents sdlc._nit_claims sdlc._open_claims sdlc._reached_before "
        "sdlc._tracker_change sdlc.drop_line sdlc.recorded_issues trial._change_record"
    ),
    ("shipped dropped", "plan spike design build test ship"): (
        "closing._close_preview closing._through_pr sdlc._open_change_names sdlc.cmd_groups "
        "sdlc.cmd_mark_spec "
        "sdlc.cmd_take_notes sdlc.held_by_rebase sdlc.load_change sdlc.ready_to_close"
    ),
    ("shipped", "plan spike design build test ship dropped"): (
        "board.state closing._close_here factory._commit_failed round_edits._landed_put_back "
        "run_records.landed_tip sdlc._shipped"
    ),
    ("ship shipped dropped", "plan spike design build test"): "sdlc.cmd_intake",
    ("test", "plan spike design build ship shipped dropped"): (
        "factory._before_commit factory.cmd_ask landing.accept_due sdlc.cmd_gate "
        "train._join_refusal"
    ),
    ("test shipped", "plan spike design build ship dropped"): (
        "landing._land_step landing._unreviewed_at_test"
    ),
    ("build", "plan spike design test ship shipped dropped"): (
        "autopilot.hand_back factory._record_owed factory.cmd_sweep factory.cmd_tell "
        "factory.fable_refusals factory.landing_facts factory.person_stop run_state.loop_state"
    ),
    ("build test shipped", "plan spike design ship dropped"): "factory.accept_build",
    ("plan", "spike design build test ship shipped dropped"): "factory.cmd_write_spec",
}
# The functions that hand the stage on, or take the word for something else, each why.
PASSES_ON = {
    "sdlc._stage": "reads the `stage:` line, for the rest to ask of",
    "sdlc._by_state": "gives a record with no column yet to `column()`",
    "sdlc._change_lines": "prints it on the change's line in `status`",
    "sdlc._stalled_changes": "puts it in `status --json` beside `stalled_of()`'s answer",
    "sdlc.cmd_preflight": "puts it in the report ship reads",
    "sdlc.print_status": "prints a change under the column `cli_status()` read for it",
    "sdlc.render_issue": "gives it to the issue's template",
    "change_records.reviewed": "names the `stage` table, a change's time by `metrics.STAGES`",
    "closing._close_target": "sets the close's `kind`, which `_close_refusals()` asks of",
    "factory._land_task": "git's index stage in a conflict, never a change's",
    "factory.set_stage": "writes the line, for `cmd_stage()` and `cmd_restart()`, which refuse",
    "holding._change_trees": "gives each open change's to `dep_states()` and `waits_on()`",
    "retro._host_safe": "keeps the stage names of a host's figures that are in the plugin's words",
    "retro.retro": "puts each open change's in the report",
    "run_records.in_train": "gives it to `landing()`",
    "trial._stage_of": "reads the `stage:` line for `records()` to give `_change_record()`",
}


def _constants(node: ast.AST) -> set[str]:
    return {n.value for n in ast.walk(node) if isinstance(n, ast.Constant)
            and isinstance(n.value, str)}  # fmt: skip


def _assigned(body: ast.AST) -> dict[str, ast.AST]:
    """Each plain name `body` assigns, wherever in it, with what it was given."""
    return {n.targets[0].id: n.value for n in ast.walk(body)
            if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}  # fmt: skip


def _is_stage(module: str, node: ast.AST) -> bool:
    """Whether expression `node` holds a change's stage: a `stage` name, key or parameter, a call
    of `sdlc._stage()` (never `landing._stage()`, which stages a file), or a close's `kind`."""
    for n in ast.walk(node):
        name = getattr(n, "id", getattr(n, "attr", None))
        if isinstance(n, ast.Constant) and n.value == "stage" or name == "stage":
            return True
        if name == "_stage" and module in ("sdlc", "board", "closing", "land_change", "retro"):
            return True
        if name == "kind" and module in ("closing", "land_change"):
            return True
    return False


def _reads(module: str, fn: ast.AST) -> bool:
    """Whether a function reads a change's stage. `metrics.py`'s own `STAGES` are the parts of a
    change's time, `intent` to `close`, never this line."""
    given = {a.arg for a in [*fn.args.args, *fn.args.kwonlyargs]}
    body = ast.Module([n for n in fn.body if not isinstance(n, ast.Expr)
                       or not isinstance(n.value, ast.Constant)], [])  # fmt: skip
    taken = "stage" in given or fn.name == "_stage" and module == "sdlc"
    loads = [n for n in ast.walk(body) if isinstance(n, ast.Subscript | ast.Call | ast.Attribute)
             and isinstance(getattr(n, "ctx", ast.Load()), ast.Load)]  # fmt: skip
    asked = any(
        _is_stage(module, n.slice if isinstance(n, ast.Subscript) else n.func)
        or isinstance(n, ast.Call) and any(
            isinstance(a, ast.Constant) and a.value == "stage" for a in n.args)
        for n in loads if not isinstance(n, ast.Attribute)
    ) or any(isinstance(n, ast.Attribute) and n.attr == "kind"
             and module in ("closing", "land_change") for n in loads)  # fmt: skip
    return module != "metrics" and (taken or asked)


def _named(module: str, fn: ast.AST, shared: dict[str, ast.AST]) -> tuple[str, ...]:
    """The stages a function's source names: in each comparison with the stage, itself or through
    a name given it, those written there or in a collection the name compared with was given, in
    the function or, from `shared`, at the top of its script."""
    own = _assigned(fn)
    stages = {name for name, value in own.items() if _is_stage(module, value)
              and not any(isinstance(n, ast.Compare) for n in ast.walk(value))}  # fmt: skip
    found: set[str] = set()
    for n in ast.walk(fn):
        if not isinstance(n, ast.Compare):
            continue
        names = {x.id for x in ast.walk(n) if isinstance(x, ast.Name)}
        if not _is_stage(module, n) and not names & stages:
            continue
        found |= _constants(n)
        for name in names - stages:
            found |= _constants(own.get(name) or shared.get(name) or ast.Tuple([], ast.Load()))
    return tuple(s for s in STAGES["states"] if s in found)


def _scripts() -> dict[str, dict[str, ast.AST]]:
    """What each script's top-level names are given, by its module."""
    return {
        path.stem: _assigned(ast.Module(
            [n for n in lifecycles.script_tree(path).body if isinstance(n, ast.Assign)], []))
        for path in lifecycles.script_paths()
    }  # fmt: skip


@pytest.mark.portable
def test_no_function_that_decides_by_a_stage_is_left_out() -> None:
    """R17: every function in the scripts that reads a change's stage is in one of the lists, and
    none that no longer does. The finder is shown to catch a sample."""
    sample = (
        "def key(rec):\n    return rec['stage'] == 'test'\n"
        "def got(rec):\n    return rec.get('stage')\n"
        "def given(stage):\n    return stage\n"
        "def called(folder):\n    return sdlc._stage(folder)\n"
        "def writes(rec):\n    rec['stage'] = 'test'\n"
        'def other(rec):\n    """Its stage."""\n    return rec[\'tier\']\n'
    )
    assert lifecycles.found_in("board", sample, _reads) == {
        "board.key", "board.got", "board.given", "board.called",
    }  # fmt: skip
    named = [name for group in NAMES.values() for name in group.split()]
    lists = (READERS, RUN_IN_EVERY_STAGE, named, PASSES_ON)
    assert sum(map(len, lists)) == len(set().union(*lists)), "a function is in two lists"
    left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), *lists)
    assert not left, "\n".join(left)


@pytest.mark.portable
def test_a_function_names_the_stages_its_entry_says() -> None:
    """R17: the stages each function's source names are its entry's, each entry says what it
    makes of every declared stage, and a function that passes the stage on names none. The reading
    is shown on a sample, through a name given the stage and a collection named."""
    sample = (
        "def direct(rec):\n    return rec['stage'] in ('test', 'ship') and rec['x'] == 'plan'\n"
        "def through(rec):\n    at = rec['stage']\n    return at == 'plan' or at in CLOSED\n"
    )
    shared = {"CLOSED": ast.parse("('shipped', 'dropped')").body[0].value}
    found = {n: _named("board", fn, shared) for n, fn in
             lifecycles.functions("board", sample).items()}  # fmt: skip
    assert found == {"board.direct": ("test", "ship"), "board.through": (
        "plan", "shipped", "dropped")}  # fmt: skip
    functions, scripts, wrong = lifecycles.all_functions(), _scripts(), []
    for (says, leaves), group in NAMES.items():
        if gone := set(STAGES["states"]) - {*says.split(), *leaves.split()}:
            wrong.append(f"{', '.join(gone)}: say what {group} makes of it")
        entries = dict.fromkeys(group.split(), tuple(says.split()))
        for name, named in entries.items():
            module = name.split(".")[0]
            got = _named(module, functions[name], scripts[module])
            wrong += [f"{name} names {got}, its entry {named}"] if set(got) != set(named) else []
    for name in PASSES_ON:
        module = name.split(".")[0]
        if got := _named(module, functions[name], scripts[module]):
            wrong.append(f"{name} names {got}: it decides by the stage")
    assert not wrong, "\n".join(wrong)
