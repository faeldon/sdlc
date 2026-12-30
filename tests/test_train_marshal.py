"""596: the marshal, called on a train's repeated faults, rules how it goes on; it adds a change
that became ready (604), and two faults it proves are patched together, gated once at the tip
(614).

Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does.
Nothing here runs an agent: a review or a resolution is written as the agent would reply.
"""

from __future__ import annotations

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
    needs_uv,
)
from train_driver import drive_train, fake_claude, file_ruling, meet
from train_helpers import (
    SAYS_FAIL,
    SCRIPT,
    _adding,
    _begin,
    _claiming,
    _closes,
    _config,
    _conflicting,
    _first_parent,
    _fixing,
    _git,
    _keeping,
    _keeping_once,
    _loop,
    _no_resolver,
    _ready,
    _red_middle,
    _red_while,
    _repo,
    _resolving,
    _round_called,
    _ruling,
    _run,
    _saying_more,
    _state_file,
    _three,
    _undoing,
    factory,
    sdlc,
)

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


@pytest.fixture(autouse=True)
def _editor_fails(monkeypatch) -> None:
    """334: an editor that fails, so a rebase that lost its own `GIT_EDITOR=true` fails here
    rather than taking the shell's."""
    monkeypatch.setenv("GIT_EDITOR", "false")


# ---------------------------------------------------------------- the marshal (596)


def test_the_marshal_runs_on_opus_unless_models_says(tmp_path) -> None:
    """596 R1: `marshal` is a role, on opus unless the base branch's `[models] marshal` names
    another, which no warning calls unknown."""
    assert "marshal" in factory.ROLES
    cfg, _ = factory.load_config(Path("/nonexistent"))
    assert factory.model_for("marshal", cfg, None, "land") == "opus"
    root = _repo(tmp_path)
    (root / ".sdlc" / "factory.toml").write_text('[models]\nmarshal = "sonnet"\n', "utf-8")
    _git(root, "add", ".sdlc/factory.toml")
    _git(root, "commit", "-q", "-m", "models")
    cfg, warnings = factory.load_config(root)
    assert not any("unknown" in w for w in warnings), warnings
    assert factory.model_for("marshal", cfg, None, "land") == "sonnet"


@pytest.mark.portable
def test_a_ruling_reads_in_the_shapes_agents_write() -> None:
    """596 R11: the reply's last `RULING:` line outside a fence is the ruling, read in the shapes
    agents write (backticks, bold, indented, a lowercase keyword, numbers or folder names, a
    trailing period), with its `WHY:` and `EVIDENCE:` lines; one that names no answer the train
    takes, or sits only in a fence, reads as none."""
    read = factory.run_records.read_ruling
    reads = {
        "RULING: CONTINUE\n": ("CONTINUE", []),
        "`RULING: PUT BACK 102-b`\nWHY: it broke 101 twice\n": ("PUT BACK", ["102-b"]),
        "**RULING: STOP**\nWHY: the person's call\n": ("STOP", []),
        "  ruling: order 102, 101.\n": ("ORDER", ["102", "101"]),
        "RULING: `FAULT 101-a`\nWHY: x\nEVIDENCE: `FAILED tests/a.py`\n": ("FAULT", ["101-a"]),
        "RULING: STOP\n\nthen\n\nRULING: put back 101-a.\nWHY: y\n": ("PUT BACK", ["101-a"]),
    }
    for text, (kind, changes) in reads.items():
        got = read(text)
        assert got is not None and (got["kind"], got["changes"]) == (kind, changes), (text, got)
    assert (
        read("`RULING: PUT BACK 102-b`\nWHY: it broke 101 twice\n")["why"] == "it broke 101 twice"
    )
    fault = read("RULING: `FAULT 101-a`\nWHY: x\nEVIDENCE: `FAILED tests/a.py`\n")
    assert fault["evidence"] == ["FAILED tests/a.py"], fault
    for text in (
        "RULING: MAYBE\n",
        "RULING: PUT BACK\n",
        "```\nRULING: CONTINUE\n```\n",
        "The ruling is to continue.\n",
    ):
        assert read(text) is None, text


@pytest.mark.portable
def test_read_ruling_reads_add_lines_in_every_shape() -> None:
    """604 R1: every `ADD:` line outside a fence is read into `adds`, in order and without repeats,
    in the shapes a ruling reads in; one naming something that is no change is kept as unread,
    with its text, and the ruling still reads; a reply with no ruling that reads takes none."""
    read = factory.run_records.read_ruling
    text = (
        "RULING: CONTINUE\nWHY: as planned\n"
        "ADD: 004\n"
        "`ADD: 005-ee`\n"
        "  - **add: 006, 007-gg.**\n"
        "ADD: 008 009\n"
        "ADD: 004\n"
        "ADD: the small one\n"
        "```\nADD: 010\n```\n"
    )
    got = read(text)
    assert got is not None and got["kind"] == "CONTINUE", got
    assert got["adds"] == [
        "004",
        "005-ee",
        "006",
        "007-gg",
        "008",
        "009",
        {"unread": "the small one"},
    ], got
    assert read("RULING: CONTINUE\n")["adds"] == []
    assert read("ADD: 004\n") is None, "no ruling, so none of its additions"
    assert read("RULING: MAYBE\nADD: 004\n") is None


def _checked(root: Path, name: str, k: int) -> str:
    """Call `k`'s checked record in change `name`'s folder (596 R14), vouched, from its worktree
    while it has one, else from its landed commit."""
    rel = factory.run_records.marshal_path(k, checked=True).as_posix()
    tree = root / ".claude" / "worktrees" / name
    if tree.is_dir():
        text = (_folder(tree) / rel).read_text(encoding="utf-8")
    else:
        text = _git(root, "show", f"{_closes(root)[name]}:.sdlc/work/{name}/{rel}") + "\n"
    assert factory.vouched_text(root, root / ".sdlc" / "work" / name, rel, text), text
    return text


def _removing(path: str):
    """A patch builder that deletes `path` from the change's worktree: the red's fix."""

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        (tree / path).unlink(missing_ok=True)
        return f"Removed {path}.\n\n## Evidence\n\n$ true\nexit: 0\n"

    return builder


def _depends(tree: Path, on: str) -> None:
    """Change `tree`'s intent says it depends on change `on`."""
    intent = _folder(tree) / "intent.md"
    text = re.sub(r"(?m)^depends_on:.*$", f"depends_on: [{on}]", intent.read_text("utf-8"), count=1)
    intent.write_text(text, encoding="utf-8", newline="\n")


@needs_uv
def test_a_train_of_one_never_calls_the_marshal(tmp_path, capsys, monkeypatch) -> None:
    """596 R5: a train of one lands as today, its plan never due and no marshal session started;
    nor does one where begin left all but one change out."""
    root, trees = _three(tmp_path, check="true", n=1)
    calls = fake_claude(tmp_path, monkeypatch)
    _begin(root, capsys)
    assert factory.read_train(root)["marshal"]["plan"] is None
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done"), out["landed"]) == (0, True, [trees[0].name]), out
    assert not [c for c in calls() if c["agent"] == "marshal"], calls()
    assert out["marshal"] == [], out


@needs_uv
def test_the_marshals_plan_sets_the_stack_order(tmp_path, capsys) -> None:
    """596 R6: the first reading of a train of three names `marshal` (`why: plan`) on its first
    live change, before any commit or stack; an `ORDER` that passes the checks becomes the
    train's order, and the changes stack, gate and close in it."""
    root, trees = _three(tmp_path, check="true")
    names = [t.name for t in trees]
    _begin(root, capsys)
    marshal = _ruling(plan="RULING: ORDER 003, 001-aa, 2\nWHY: cc is smallest\n")
    readings = drive_train(factory, root, capsys, marshal=marshal)
    first = readings[0]
    assert (first["next"], first["change"], first["why"]) == ("marshal", names[0], "plan")
    assert [r["why"] for r in marshal.seen] == ["plan"], "the plan alone: nothing failed"
    assert readings[1]["marshal"][0]["outcome"] == "acted", readings[1]
    assert readings[1]["order"] == [names[2], names[0], names[1]], readings[1]
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == [
        names[2],
        names[0],
        names[1],
    ], readings[-1]
    closes = [s for s in _first_parent(root) if s.startswith("Close ")]
    assert closes == [f"Close {n}" for n in (names[1], names[0], names[2])], closes
    checked = _checked(root, names[0], 1)
    assert "RULING: ORDER 003, 001-aa, 2\n" in checked and "OUTCOME: acted\n" in checked


def _plan_refused(tmp_path: Path, capsys, ruling: str, n: int = 3) -> tuple[list[dict], list[Path]]:
    root, trees = _three(tmp_path, check="true", n=n)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=ruling),
                           until=lambda r: r["next"] == "commit")  # fmt: skip
    return readings, trees


@needs_uv
def test_a_plan_that_breaks_a_dependency_is_refused(tmp_path, capsys, monkeypatch) -> None:
    """596 R7: an `ORDER` putting a change before the live change it depends on keeps
    `land-check`'s order, its reason in the reading's `marshal` field, in the loop's exit JSON and
    in the call's checked record, and the train goes on and lands."""
    root, trees = _three(tmp_path, check="true", n=2)
    _depends(trees[1], "001")
    calls = fake_claude(tmp_path, monkeypatch, {
        "marshal": {"reply": "RULING: ORDER 002, 001\nWHY: bb first\n"},
    })  # fmt: skip
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [trees[0].name, trees[1].name], "land-check's order"
    [said] = out["marshal"]
    why = f"ORDER puts {trees[1].name} before {trees[0].name}, which it depends on"
    assert (said["why"], said["outcome"]) == ("plan", f"fell back: {why}"), said
    assert [c["agent"] for c in calls()].count("marshal") == 1
    shown = _git(root, "show", f"{_closes(root)[trees[0].name]}:.sdlc/work/{trees[0].name}/"
                 "runs/marshal-1.checked.md")  # fmt: skip
    assert f"OUTCOME: fell back: {why}" in shown, shown


@needs_uv
def test_a_plan_that_adds_or_drops_a_change_is_refused(tmp_path, capsys) -> None:
    """596 R7: an `ORDER` naming a change outside the batch the yes covered, leaving a live change
    out, or naming one twice, keeps `land-check`'s order and says why."""
    readings, trees = _plan_refused(tmp_path, capsys, "RULING: ORDER 003, 001, 004\nWHY: x\n")
    said = readings[1]["marshal"][0]
    assert said["outcome"] == "fell back: ORDER names 004, which isn't a change the yes covered"
    assert readings[1]["order"] == [t.name for t in trees], readings[1]
    state = factory.read_train(trees[0].parents[2])
    refusal = factory.train.order_refusal
    cfg = factory.load_config(trees[0].parents[2])[0]
    assert refusal(cfg, state, ["001", "002"]) == f"ORDER leaves out {trees[2].name}, which is live"
    assert refusal(cfg, state, ["1", "2", "3", "001"]) == f"ORDER names {trees[0].name} twice"
    assert refusal(cfg, state, ["3", "1", "2"]) is None


@needs_uv
def test_a_plan_past_the_batch_limit_is_refused(tmp_path, capsys) -> None:
    """596 R7: an `ORDER` holding more changes than the base branch's `[land] batch` is refused,
    and the train lands in `land-check`'s order."""
    root, trees = _three(tmp_path, check="true", n=2)
    (root / ".sdlc" / "factory.toml").write_text("[land]\nbatch = 1\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a batch of one")
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan="RULING: ORDER 2, 1\n"))
    said = readings[1]["marshal"][0]
    assert said["outcome"] == "fell back: ORDER holds 2 changes, past [land] batch = 1", said
    assert readings[-1]["landed"] == [t.name for t in trees], readings[-1]


@needs_uv
def test_a_train_from_before_the_marshal_lands_as_before(tmp_path, capsys) -> None:
    """596 R19: a train state written before the marshal, with no `marshal`, `failures` or
    `depends_on` keys, reads as nothing pending: no call is made, even on a red tip, and it lands
    as before."""
    root, trees = _three(tmp_path, check="test ! -f bb.txt")
    _begin(root, capsys)
    _strip_marshal(root)
    marshal = _ruling()
    readings = drive_train(factory, root, capsys, marshal=marshal, builder=_removing("bb.txt"))
    assert not marshal.seen and not any(r["next"] == "marshal" for r in readings)
    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 3, readings[-1]
    assert "marshal" not in json.dumps(readings[-1]["changes"])

    # 604 R7: a state from 596 on, but begun before 604 (no `ready_at_begin`), takes no addition.
    other = tmp_path / "before-604"
    other.mkdir()
    root, trees, names = _of_two(other, capsys)
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state.pop("ready_at_begin")
    path.write_text(json.dumps(state), encoding="utf-8")
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
    assert _adds(readings) == [
        {"change": names[2], "outcome": f"refused: {factory.train.NO_ADDITION_BEFORE}"}
    ]
    assert readings[-1]["landed"] == names[:2], readings[-1]


def _marshal_called(tmp_path: Path, capsys, n: int = 2) -> tuple[Path, list[Path], dict]:
    """A train of `n` begun and read to its plan's call, the marshal not yet run."""
    root, trees = _three(tmp_path, check="true", n=n)
    _begin(root, capsys)
    readings = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")
    return root, trees, readings[-1]


@needs_uv
def test_the_marshal_runs_fresh_and_files_a_vouched_reply(tmp_path, capsys, monkeypatch) -> None:
    """596 R3: `agent <NNN> --task marshal` runs the marshal in a fresh session (`--session-id`,
    never `--resume`) on its own model, files the reply at `runs/marshal-<k>.md` in that change's
    folder, vouched, its session in `runs/marshal.sessions` and its figures in `runs/costs.jsonl`
    with purpose `land`."""
    root, trees, reading = _marshal_called(tmp_path, capsys)
    assert reading["reply"] == "runs/marshal-1.md", reading
    folder = _folder(trees[0])
    calls: list[list[str]] = []
    reply = "RULING: CONTINUE\nWHY: as planned\n"

    def fake(argv: list[str], cwd: Path):
        calls.append(argv)
        return 0, [reply], None, {"usd": 0.5, "duration_ms": 700, "turns": 1}, []

    monkeypatch.setattr(factory, "_claude", fake)
    code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
    assert code == 0 and out["role"] == "marshal" and out["model"] == "opus", out
    [argv] = calls
    assert "--session-id" in argv and "--resume" not in argv, "never a resumed session"
    assert argv[argv.index("--agent") + 1] == "sdlc-factory:marshal", argv
    target = folder / "runs" / "marshal-1.md"
    assert target.read_text(encoding="utf-8").startswith(reply)
    assert factory.vouched(trees[0], folder, target), "vouched before it is written"
    runs = folder / "runs"
    assert (runs / "marshal.sessions").read_text(encoding="utf-8").split() == [out["session"]]
    rows = [json.loads(r) for r in (runs / "costs.jsonl").read_text("utf-8").splitlines()]
    mine = [r for r in rows if r["role"] == "marshal"]
    assert [(r["purpose"], r["task"], r["session"]) for r in mine] == [
        ("land", "marshal", out["session"])
    ], mine
    readings = drive_train(factory, root, capsys)
    assert readings[0]["marshal"][0]["outcome"] == "acted", readings[0]
    assert readings[-1]["next"] == "done", readings[-1]


@needs_uv
def test_the_marshal_task_is_refused_unless_the_train_named_it(tmp_path, capsys, monkeypatch):
    """596 R3: `agent --task marshal` is refused, starting no session and writing nothing, with no
    train under way, with no call on that change waiting for a reply, once that call has its
    reply, and with `--role` naming anyone but the marshal."""
    calls: list[list[str]] = []
    monkeypatch.setattr(
        factory, "_claude", lambda argv, cwd: calls.append(argv) or (1, "", "x", None)
    )
    root, trees = _three(tmp_path, check="true", n=2)
    code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
    assert code == 1 and "no train is under way" in out["refusals"][0], out
    _begin(root, capsys)
    drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")
    runs = _folder(trees[1]) / "runs"
    before = sorted(p.name for p in runs.glob("*")) if runs.is_dir() else []
    code, out = _run(capsys, factory.cmd_agent, trees[1], "002", "marshal", None, None)
    assert code == 1 and "names no call on" in out["refusals"][0], out
    assert (sorted(p.name for p in runs.glob("*")) if runs.is_dir() else []) == before
    for role in ("builder", "approver", "resolver"):
        code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", role, None)
        assert code == 1 and "never the" in out["refusals"][0], out
    folder = _folder(trees[0])
    file_ruling(factory, root, folder, "runs/marshal-1.md", "RULING: CONTINUE\n")
    sessions = folder / "runs" / "marshal.sessions"
    code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
    assert code == 1 and "already has its reply" in out["refusals"][0], out
    assert not calls and not sessions.exists(), "no session started"


@needs_uv
def test_the_marshal_prompt_carries_the_trains_records(tmp_path, capsys, monkeypatch) -> None:
    """596 R4: the prompt the marshal receives says why it is called and on what; the train's
    order with each change's place; each live change's title, size, paths, overlaps, dependencies
    and sensitive paths; every earlier call with its ruling and outcome; every failure with who
    broke whom; and the open instruction lines."""
    root = _repo(tmp_path, "true", light=False)
    # Its own `[review]` table, naming the sensitive path the prompt must carry, is the listing's.
    body = '[commands]\ncheck = "true"\n\n[review]\nsensitive = ["bb.txt"]\n'
    (root / ".sdlc" / "config.toml").write_text(_config(body, light=False), encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "bb is sensitive")
    trees = [
        _ready(root, "aa", {"aa.txt": "aa\n"}),
        _ready(root, "bb", {"bb.txt": "bb\n"}),
        _ready(root, "cc", {"cc.txt": "cc\n", "aa.txt": "cc's aa\n"}),
    ]
    _depends(trees[2], "001")
    _begin(root, capsys)
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["failures"] = [{"key": "gate 002-bb/build/land-1.gate.md#1", "cause": "gate",
                          "hit": trees[1].name, "after": trees[0].name}]  # fmt: skip
    state["marshal"]["calls"] = [{"k": 7, "why": "round", "change": trees[1].name,
                                  "failure": "kept 002-bb patch-1", "ruling": "CONTINUE",
                                  "outcome": "acted", "kind": "CONTINUE"}]  # fmt: skip
    path.write_text(json.dumps(state), encoding="utf-8")
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
    (root / factory.INSTRUCTION_FILE).parent.mkdir(parents=True, exist_ok=True)
    (root / factory.INSTRUCTION_FILE).write_text("land the smallest first\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_instruct, root, None, None)
    assert code == 0, out
    calls = fake_claude(tmp_path, monkeypatch, {"marshal": {"reply": "RULING: CONTINUE\n"}})
    readings = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")
    reading = readings[-1]
    code, out = _run(capsys, factory.cmd_agent, trees[0], "001", "marshal", None, None)
    assert code == 0, out
    [call] = [c for c in calls() if c["agent"] == "marshal"]
    prompt = call["prompt"]
    names = [t.name for t in trees]
    assert reading["why"] == "plan" and "plan" in prompt and names[0] in prompt
    assert f"{names[0]} (live), {names[1]} (live), {names[2]} (live)" in prompt, prompt
    for tree in trees:
        intent = (_folder(tree) / "intent.md").read_text(encoding="utf-8")
        title = next(ln[2:] for ln in intent.splitlines() if ln.startswith("# "))
        assert f"- {tree.name}: {title}. Size: +" in prompt, (title, prompt)
    assert "Paths: aa.txt." in prompt and "Paths: aa.txt, cc.txt." in prompt, prompt
    assert f"Overlaps: {names[2]}." in prompt and f"Overlaps: {names[0]}." in prompt, prompt
    assert "Paths: bb.txt. Overlaps: none." in prompt, (
        "the counter every change edits is no overlap"
    )
    assert f"Depends on: {names[0]}. " in prompt, prompt
    assert "Sensitive: bb.txt." in prompt, prompt
    assert "call 7 (round on" in prompt and "ruling CONTINUE, acted" in prompt, prompt
    assert f"gate hit {names[1]}, after {names[0]}" in prompt, prompt
    assert "land the smallest first" in prompt, prompt


def _after_round_call(readings: list[dict]) -> tuple[int, dict]:
    """The index of the reading that named the `round` call, and the reading after it."""
    at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "round")
    return at, readings[at + 1]


@needs_uv
def test_a_continue_ruling_takes_the_rules_step(tmp_path, capsys) -> None:
    """596 R10, R8 (a): a change whose train round kept a line asks the marshal (`round`) before
    the train opens its second round, never before its first; `CONTINUE` takes the rule's step,
    that second round, recorded `acted`."""
    marshal = _ruling(round="RULING: CONTINUE\nWHY: one more round should do it\n")
    patches: list[dict] = []

    def second(r: dict) -> bool:
        patches.extend([r] if r["next"] == "patch" else [])
        return len(patches) == 2

    root, trees, readings = _round_called(tmp_path, capsys, marshal, until=second)
    name = trees[1].name
    steps = [(r["next"], r.get("why")) for r in readings]
    first = steps.index(("patch", None))
    assert ("marshal", "round") not in steps[:first], "never before its first round"
    at, after = _after_round_call(readings)
    assert readings[at]["change"] == name and readings[at]["failure"] == f"kept {name} patch-1"
    assert (after["next"], after["change"]) == ("patch", name), after
    [said] = after["marshal"]
    assert (said["why"], said["ruling"], said["outcome"]) == ("round", "CONTINUE", "acted"), said
    assert "OUTCOME: acted" in _checked(root, name, said["call"])


@needs_uv
def test_a_put_back_lands_the_rest_without_it(tmp_path, capsys, monkeypatch) -> None:
    """596 R10, R14, R15: `PUT BACK 002` at a `round` call ejects change 2, `cause` `marshal`, its
    reason the marshal's `WHY` naming `/sdlc-factory:build 002` then `/sdlc-factory:land 002`; the
    loop takes that ejection itself; the rest re-stack and are gated again before any close and
    land; the call's checked record says it acted; the change's `eject` record and its
    `ejections.jsonl` row (`cause` `marshal`) are amended in, and `status` puts it under Needs
    you."""
    why = "its review keeps asking for more, and it holds the others up"
    marshal = _ruling(round=f"RULING: PUT BACK 002\nWHY: {why}\n")
    root, trees, readings = _round_called(tmp_path, capsys, marshal)
    names = [t.name for t in trees]
    at, after = _after_round_call(readings)
    reason = factory.train.MARSHAL_PUT_BACK.format(why=why, num="002")
    assert (after["next"], after["change"], after["cause"]) == ("eject", names[1], "marshal")
    assert (
        after["reason"] == reason
        and "/sdlc-factory:build 002, then /sdlc-factory:land 002" in reason
    )
    groups, stopped = factory.train._run_plan(root, after)
    assert stopped is None and groups == [[(["train", "--eject", names[1]], root)]], groups
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [names[0], names[2]], last
    assert last["ejected"] == [{"change": names[1], "reason": reason, "cause": "marshal"}], last
    steps = [(r["next"], r.get("change")) for r in readings]
    rest = steps[at + 2 :]
    assert rest.index(("gate", names[2])) < rest.index(("close", names[0])), "gated again first"
    checked = _checked(root, names[1], after["marshal"][0]["call"])
    assert f"RULING: PUT BACK 002\nWHY: {why}\n" in checked and "OUTCOME: acted" in checked
    rel = f".sdlc/work/{names[1]}"
    step = factory.run_records.read_land_step(
        _git(trees[1], "show", f"HEAD:{rel}/{factory.run_records.LAND_STEP.as_posix()}")
    )
    assert step["step"] == "eject" and step["problems"] == [f"ejected from the train: {reason}"]
    rows = [
        json.loads(x)
        for x in _git(trees[1], "show", f"HEAD:{rel}/runs/ejections.jsonl").splitlines()
    ]
    assert [r["cause"] for r in rows] == ["marshal"], rows
    monkeypatch.chdir(root)
    monkeypatch.setattr(sys, "argv", ["sdlc.py", "status"])
    capsys.readouterr()
    assert sdlc.main() == 0
    said = capsys.readouterr().out
    needs = said.split("■ Needs you", 1)[1].split("■ ", 1)[0]
    assert re.search(r"(?m)^    002  ", needs), said


@needs_uv
def test_a_stop_ruling_stops_for_the_person(tmp_path, capsys) -> None:
    """596 R10: `STOP` at a `round` call stops the train for the person, its reason the marshal's
    `WHY`, and the loop's plan halts there; nothing more lands."""
    marshal = _ruling(round="RULING: STOP\nWHY: the person should say whether bb is worth it\n")
    root, trees, readings = _round_called(tmp_path, capsys, marshal)
    at, after = _after_round_call(readings)
    why = "the marshal stopped the train: the person should say whether bb is worth it"
    assert (after["next"], after.get("reason")) == ("stop", why), after
    assert not any(r.get("next") == "close" for r in readings) and after["landed"] == [], after
    groups, stopped = factory.train._run_plan(root, after)
    assert groups is None and stopped["reason"] == why, stopped


@needs_uv
def test_an_order_ruling_restacks_and_gates_again(tmp_path, capsys) -> None:
    """596 R10: `ORDER 002, 001, 003` at a `round` call replaces the live order; the round the
    rule named is never opened, the changes re-stack in the new order and are gated again before
    any close, and land in it."""
    marshal = _ruling(round="RULING: ORDER 002, 001, 003\nWHY: land bb first, alone\n")
    root, trees, readings = _round_called(tmp_path, capsys, marshal)
    names = [t.name for t in trees]
    at, after = _after_round_call(readings)
    assert after["order"] == [names[1], names[0], names[2]], after
    assert after["marshal"][0]["outcome"] == "acted", after
    steps = [(r["next"], r.get("change")) for r in readings]
    rest = steps[at + 1 :]
    assert ("patch", names[1]) not in rest, "the rule's step dropped"
    first_close = next(i for i, s in enumerate(rest) if s[0] == "close")
    assert ("stack", names[0]) in rest[:first_close], rest
    assert any(s[0] == "gate" for s in rest[:first_close]), rest
    assert readings[-1]["landed"] == [names[1], names[0], names[2]], readings[-1]


def _strip_marshal(root: Path) -> None:
    """The train under way as a state from before the marshal holds it: no `marshal`, `failures`
    or `depends_on` keys (596 R19)."""
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state.pop("marshal")
    state.pop("failures")
    for mine in state["changes"].values():
        mine.pop("depends_on")
    path.write_text(json.dumps(state), encoding="utf-8")


@needs_uv
def test_with_no_marshal_reply_the_train_lands_as_today(tmp_path, capsys, monkeypatch) -> None:
    """596 R12: a marshal whose session fails (the fake `claude` exiting 1) never stops the loop:
    the next reading records the call answered by nobody and takes the rule's step, and the batch
    lands in the order a train with no marshal lands it; with no reply to a red tip's fault call
    either, a red middle change is bisected and patched, and lands as with no marshal."""
    root, trees = _three(tmp_path, check="true")
    calls = fake_claude(tmp_path, monkeypatch, {"marshal": {"exit": 1}})
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == [t.name for t in trees], "land-check's order"
    assert [(m["why"], m["outcome"]) for m in out["marshal"]] == [("plan", "fell back: no reply")]
    assert [c["agent"] for c in calls()].count("marshal") == 1, "never asked again"

    landed = {}
    for side in ("none", "before"):
        where = tmp_path / side
        where.mkdir()
        root, trees = _red_middle(where)
        _begin(root, capsys, "person")
        if side == "before":
            _strip_marshal(root)
        readings = drive_train(factory, root, capsys, builder=_fixing, marshal=lambda r: None)
        assert readings[-1]["next"] == "done", readings[-1]
        landed[side] = (readings[-1]["landed"], readings[-1]["ejected"])
        said = [m for r in readings for m in r["marshal"]]
        assert all(m["outcome"] == "fell back: no reply" for m in said), said
        if side == "none":
            assert {m["why"] for m in said} == {"plan", "fault"}, said
    assert landed["none"] == landed["before"] and landed["none"][0] == [t.name for t in trees]


@needs_uv
def test_an_unvouched_ruling_stops_the_train(tmp_path, capsys) -> None:
    """596 R13: a reply at the call's path that the records ledger doesn't vouch for is never
    read: the train stops, naming the file, and the call is recorded stopped."""
    root, trees, reading = _marshal_called(tmp_path, capsys)
    folder = _folder(trees[0])
    reply = folder / reading["reply"]
    reply.parent.mkdir(parents=True, exist_ok=True)
    reply.write_text("RULING: ORDER 002, 001\nWHY: forged\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_train, root)
    rel = f"{trees[0].name}/runs/marshal-1.md"
    assert out["next"] == "stop" and out["reason"].startswith(f"{rel} isn't a record"), out
    assert out["order"] == [t.name for t in trees], "never acted on"
    [said] = out["marshal"]
    assert said["ruling"] is None and said["outcome"].startswith(f"stopped: {rel}"), said


def _crafted(root: Path, failures: list[dict], last_patch: str | None) -> None:
    """The train's state given earlier failure rows and the change patched last, as a train whose
    rounds ran before would hold them."""
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state.update(failures=failures, last_patch=last_patch)
    path.write_text(json.dumps(state), encoding="utf-8")


@needs_uv
def test_a_repeated_patcher_and_broken_pair_calls_the_marshal(tmp_path, capsys) -> None:
    """596 R8 (b): a failure whose pair (the change patched last, the change it hit) the train
    recorded before, two different changes, asks the marshal (`loop`) before the rule's step, here
    once A's patch broke B and B's broke A, then A's breaks B again; the same failure with no such
    pair earlier, or a pair of one change with itself, asks nothing and patches."""
    rows = {}
    for side, (earlier, last) in {
        "loop": (["001-aa", "002-bb"], "001-aa"),
        "none": ([], "001-aa"),
        "self": (["002-bb", "002-bb"], "002-bb"),
    }.items():
        where = tmp_path / side
        where.mkdir()
        root, trees = _three(where, check="true", n=2)
        _begin(root, capsys, "person")
        drive_train(factory, root, capsys, until=lambda r: r["next"] == "commit")
        a, b = (t.name for t in trees)
        failures = [
            {"key": "gate 002-bb/build/land-1.gate.md attempt 1", "cause": "gate",
             "hit": earlier[1], "after": earlier[0]},
            {"key": "gate 001-aa/build/land-1.gate.md attempt 2", "cause": "gate",
             "hit": a, "after": b},
        ] if side == "loop" else ([{"key": "k", "cause": "gate", "hit": b, "after": b}]
                                  if side == "self" else [])  # fmt: skip
        _crafted(root, failures, last)
        review, arbitrate = _keeping_once(b)
        readings = drive_train(
            factory, root, capsys, review=review, arbitrate=arbitrate, builder=_saying_more,
            marshal=_ruling(loop="RULING: CONTINUE\nWHY: once more\n"),
            until=lambda r: r["next"] == "patch",
        )  # fmt: skip
        rows[side] = [(r["next"], r.get("why"), r.get("failure")) for r in readings]
    asked = [s for s in rows["loop"] if s[0] == "marshal" and s[1] != "plan"]
    assert asked == [("marshal", "loop", "review 002-bb land-1")], rows["loop"]
    for side in ("none", "self"):
        assert not [s for s in rows[side] if s[0] == "marshal"], (side, rows[side])


@needs_uv
def test_a_second_resolution_calls_the_marshal(tmp_path, capsys) -> None:
    """596 R8 (c): a change whose stack conflict the resolver already resolved in this train,
    which conflicts again once the base moves under the train, asks the marshal (`resolution`)
    before the resolver runs a second time; its first resolution, and the first change's own
    first, ask nothing; `CONTINUE` takes the rule's step, the resolver, and the batch lands."""
    root, trees = _conflicting(tmp_path)
    _begin(root, capsys)
    marshal = _ruling(resolution="RULING: CONTINUE\nWHY: resolve it again\n")

    def resolve(tree: Path, files: list[str]) -> None:
        assert files == ["README.md"], files
        own = "first's" if tree == trees[0] else "second's"
        (tree / "README.md").write_text(f"base's one, {own}\ntwo\nthree\n", encoding="utf-8")

    readings = drive_train(factory, root, capsys, resolve=_resolving, marshal=marshal,
                           until=lambda r: r["next"] == "close")  # fmt: skip
    assert [r["why"] for r in marshal.seen] == ["plan"], "a first resolution asks nothing"
    (root / "README.md").write_text("base's one\ntwo\nthree\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "the base moves under the train")
    readings += drive_train(factory, root, capsys, resolve=resolve, marshal=marshal)
    steps = [(r["next"], r.get("change"), r.get("why")) for r in readings]
    second = trees[1].name
    assert ("marshal", second, "resolution") in steps, steps
    at = steps.index(("marshal", second, "resolution"))
    assert steps[at + 1] == ("resolve", second, None), steps
    assert [s for s in steps if s[2] == "resolution"] == [steps[at]], "once"
    assert readings[at]["failure"].startswith(f"conflict {second} land-"), readings[at]
    assert readings[-1]["next"] == "done" and len(readings[-1]["landed"]) == 2, readings[-1]


@needs_uv
def test_each_failure_records_who_broke_whom(tmp_path, capsys) -> None:
    """596 R9: each failure is recorded once, keyed so a rereading adds nothing: a red the bisect
    lays on a change (`gate`), a landing round that stops with kept lines (`review`) and a stack
    conflict the resolver must resolve (`conflict`), each with the change it hit and the train
    round amended most recently before it (`after`, none before any); a replayed conflict is no
    failure."""
    root, trees = _red_middle(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "person")
    review, arbitrate = _keeping_once(names[2])
    patches: list[str] = []

    def second(r: dict) -> bool:
        patches.extend([r["change"]] if r["next"] == "patch" else [])
        return len(patches) == 2

    drive_train(factory, root, capsys, builder=_fixing, review=review, arbitrate=arbitrate,
                until=second)  # fmt: skip
    rows = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
    assert [(r["cause"], r["hit"], r["after"]) for r in rows] == [
        ("gate", names[1], None),
        ("review", names[2], names[1]),
    ], rows
    assert rows[0]["key"].startswith(f"gate {names[2]}/build/land-1.gate.md"), rows
    assert rows[1]["key"] == f"review {names[2]} land-2", "its round as re-stacked on the patch"
    for _ in range(2):
        _run(capsys, factory.train.cmd_train, root)
    again = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
    assert again == rows, "a rereading records nothing twice"

    other = tmp_path / "conflict"
    other.mkdir()
    flag = other / "red"
    flag.write_text("red\n", encoding="utf-8")
    root, trees = _conflicting(other, check=_red_while(flag))
    with pytest.MonkeyPatch.context() as mp:
        mp.setattr(factory.train, "TRAIN_PATCHERS", ())  # ejects a gate's fault, as autopilot's
        _begin(root, capsys)
        drive_train(factory, root, capsys, resolve=_resolving,
                    until=lambda r: r["next"] == "gate")  # fmt: skip
        rows = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
        assert [(r["key"], r["cause"], r["hit"], r["after"]) for r in rows] == [
            (f"conflict {trees[1].name} land-1", "conflict", trees[1].name, None)
        ], rows
        drive_train(factory, root, capsys, resolve=_resolving)
    flag.unlink()
    _begin(root, capsys, "person", trees[1].name)
    readings = drive_train(factory, root, capsys, resolve=_no_resolver,
                           until=lambda r: r["next"] == "review")  # fmt: skip
    assert [r["replayed"] for r in readings if r["next"] == "resolve"] == [True], readings
    assert json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"] == []


def _red_saying(where: Path, cc: dict | None = None) -> tuple[Path, list[Path]]:
    """`_red_middle()` with a check that says what it refuses (`FAIL bad.txt`), the red tip's
    output the marshal quotes; `cc` is what change 3 writes."""
    root = _repo(where, SAYS_FAIL)
    trees = [
        _ready(root, "aa", {"aa.txt": "aa\n"}),
        _ready(root, "bb", {"bb.txt": "bb\n", "bad.txt": "bad\n"}),
        _ready(root, "cc", cc or {"cc.txt": "cc\n"}),
    ]
    return root, trees


FAULT_BB = (
    "RULING: FAULT 002\nWHY: bb adds bad.txt, which the check refuses\nEVIDENCE: FAIL bad.txt\n"
)


def _bisect_gates(readings: list[dict], upto: int) -> list[dict]:
    """The gates of a prefix below the tip among `readings[:upto]`: the bisect's."""
    return [
        r for r in readings[:upto] if r["next"] == "gate" and r.get("prefix", 0) < r.get("of", 0)
    ]


@needs_uv
def test_a_quoted_fault_skips_the_bisect(tmp_path, capsys) -> None:
    """596 R24: a red tip with three live changes asks the marshal (`fault`) before any bisect; a
    `FAULT 002` whose evidence is a line of the red output naming a path only change 2 edits is
    accepted: change 2's patch round opens on the tip's red, no bisect gate runs, the failure is
    recorded on change 2, the patch prompt names the red where it is, the call's record says the
    bisect was skipped, and the tip is gated again before any close."""
    root, trees = _red_saying(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "person")
    marshal = _ruling(fault=FAULT_BB)
    readings = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal,
                           until=lambda r: r["next"] == "patch-build")  # fmt: skip
    at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "fault")
    call = readings[at]
    assert call["change"] == names[2] and call["failure"].startswith(f"gate {names[2]}/build/")
    patch = readings[at + 1]
    assert (patch["next"], patch["change"], patch.get("cause")) == ("patch", names[1], "gate"), (
        patch
    )
    assert not _bisect_gates(readings, len(readings)), "no bisect gate"
    rows = json.loads(_state_file(root).read_text(encoding="utf-8"))["failures"]
    assert [(r["key"], r["cause"], r["hit"]) for r in rows] == [(call["failure"], "gate", names[1])]
    prompt, _, _ = factory.patch_round._patch_task(trees[1], _folder(trees[1]), "patch", "builder")
    red = _folder(trees[2]) / patch["gate"]["file"].split("/", 1)[1]
    assert f"read {red.as_posix()}, fix" in prompt, prompt
    checked = _checked(root, names[2], call["call"])
    assert "EVIDENCE: FAIL bad.txt\n" in checked and "OUTCOME: acted, bisect skipped" in checked
    rest = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal)
    steps = [(r["next"], r.get("change")) for r in rest]
    first_close = next(i for i, s in enumerate(steps) if s[0] == "close")
    assert ("gate", names[2]) in steps[:first_close], "the tip gated again"
    assert rest[-1]["next"] == "done" and rest[-1]["landed"] == names, rest[-1]


@pytest.mark.portable
def test_fault_evidence_is_a_whole_line_of_its_length(monkeypatch) -> None:
    """596 R24, as D3 answered: each `EVIDENCE:` line must be a whole line of the red output,
    stripped, and no shorter than `EVIDENCE_MIN`, in `_fault_refusal()` and `_fault_said()` alike:
    a short line (`FAIL`), or a part of a longer one, is refused even though the output holds it;
    the whole line, indented in the output or not, is taken. 614 R19: so in a two-change `FAULT`'s
    proof of each change (`_fault_proof()`) and in a pair's rerun (`_pair_rerun()`)."""
    train = factory.train
    whole = "FAIL tests/test_bad.py::test_it - assert 1 == 2"
    tail = ["FAIL", f"   {whole}  ", "Error: tests/test_bad.py"]
    monkeypatch.setattr(train, "_red_tail", lambda *a: tail)
    monkeypatch.setattr(train, "_own_reds", lambda *a: [])
    monkeypatch.setattr(train, "train_live", lambda state: ["001-aa", "002-bb"])
    edits = {"001-aa": {"aa.txt"}, "002-bb": {"tests/test_bad.py"}}
    monkeypatch.setattr(train, "_own_paths", lambda state, trees, n: edits[n])
    call = {"red": {"file": "002-bb/build/land-1.gate.md", "attempt": 1}}

    def refused(line: str) -> str | None:
        return train._fault_refusal({}, {}, call, "002-bb", [line])

    def said(line: str) -> bool:
        state = {"marshal": {"calls": [
            {"outcome": "acted", "kind": "FAULT", "evidence": [line]},
        ]}}  # fmt: skip
        return train._fault_said(state, {}, call["red"])

    assert refused(whole) is None and said(whole)
    assert refused(f"  {whole} ") is None and said(f"  {whole} ")
    assert refused("FAIL") == (
        f"EVIDENCE 'FAIL' is shorter than {train.EVIDENCE_MIN} characters: quote a whole line"
    )
    assert not said("FAIL")
    part = "FAIL tests/test_bad.py"
    assert refused(part) == (
        f"EVIDENCE {part!r} isn't a whole line of the red output of "
        "002-bb/build/land-1.gate.md attempt 1"
    )
    assert not said(part)

    # 614 R19: a two-change `FAULT`'s proof (R2) and the pair's rerun (R9) read lines the same way.
    both = ["001-aa", "002-bb"]
    assert train._fault_proof({}, {}, call, both, [whole]) == ({"002-bb": [whole]}, None)
    assert "shorter than" in train._fault_proof({}, {}, call, both, ["FAIL"])[1]
    assert "isn't a whole line" in train._fault_proof({}, {}, call, both, [part])[1]
    trees = {"002-bb": Path("002-bb")}
    paired = {1: {"paired_below": "001-aa"}}
    monkeypatch.setattr(factory.patch_round, "train_rounds", lambda *a: paired)
    monkeypatch.setattr(factory.patch_round, "patch_amended", lambda *a: {1: "x"})
    monkeypatch.setattr(factory, "work_rel", lambda tree: Path(".sdlc/work"))

    def rerun(line: str) -> str | None:
        state = {"by": "person", "marshal": {"calls": [
            {"outcome": "acted", "kind": "FAULT", "evidence": [line], "faults": both},
        ]}}  # fmt: skip
        return train._pair_rerun(state, trees, call["red"], both)

    assert rerun(whole) == "002-bb" and rerun(f"  {whole} ") == "002-bb"
    assert rerun("FAIL") is None and rerun(part) is None


@needs_uv
def test_a_fault_quoting_a_line_not_in_the_red_still_bisects(tmp_path, capsys) -> None:
    """596 R24: a `FAULT` whose `EVIDENCE:` line isn't word for word in the red attempt's output
    is refused, its reason recorded, and the red tip is bisected as today."""
    root, trees = _red_saying(tmp_path)
    _begin(root, capsys, "person")
    marshal = _ruling(fault="RULING: FAULT 002\nWHY: bb\nEVIDENCE: FAIL tests/bb.txt\n")
    readings = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal,
                           until=lambda r: r["next"] == "patch")  # fmt: skip
    at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "fault")
    said = readings[at + 1]["marshal"][0]
    assert said["outcome"].startswith(
        "fell back: EVIDENCE 'FAIL tests/bb.txt' isn't a whole line of the red output"
    )
    assert _bisect_gates(readings, len(readings)), "bisected"
    assert readings[-1]["change"] == trees[1].name


@needs_uv
def test_a_fault_on_a_path_another_live_change_edits_still_bisects(tmp_path, capsys) -> None:
    """596 R24: a `FAULT 002` quoting a red line that names a path another live change edits too
    (README.md, which changes 1 and 2 both edit), and that no vouched red of change 2's own holds,
    is refused and the tip bisected; the same line held by a vouched red in change 2's own folder,
    from an earlier train, is accepted."""
    for side in ("shared", "own"):
        where = tmp_path / side
        where.mkdir()
        root = _repo(where, 'if test -f bad.txt; then echo "FAIL README.md"; exit 1; fi')
        trees = [
            _ready(root, "aa", {"aa.txt": "aa\n", "README.md": "aa's one\ntwo\nthree\n"}),
            _ready(root, "bb", {"bad.txt": "bad\n", "README.md": "one\ntwo\nbb's three\n"}),
            _ready(root, "cc", {"cc.txt": "cc\n"}),
        ]
        if side == "own":
            folder = _folder(trees[1])
            text = (
                "GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: check\nExit: 1\n\n"
                "Last 20 lines of its output:\n\n    FAIL README.md\n"
            )  # an earlier train's
            record = folder / "build" / "land-0.gate.md"
            factory._vouch(trees[1], folder, record, text)
            record.write_text(text, encoding="utf-8")
        _begin(root, capsys, "person")
        fault = "RULING: FAULT 002\nWHY: bb's README\nEVIDENCE: FAIL README.md\n"
        readings = drive_train(factory, root, capsys, builder=_fixing, marshal=_ruling(fault=fault),
                               until=lambda r: r["next"] == "patch")  # fmt: skip
        at = next(i for i, r in enumerate(readings) if r.get("why") == "fault")
        said = readings[at + 1]["marshal"][0]
        if side == "shared":
            assert said["outcome"] == (
                f"fell back: EVIDENCE 'FAIL README.md' is in no red gate of {trees[1].name}'s own "
                f"and names no path only {trees[1].name} edits"
            ), said
            assert _bisect_gates(readings, len(readings)), "bisected"
        else:
            assert said["outcome"] == "acted", said
            assert not _bisect_gates(readings, len(readings)), "not bisected"
            assert readings[-1]["change"] == trees[1].name


@needs_uv
def test_the_same_evidence_red_after_the_round_bisects(tmp_path, capsys) -> None:
    """596 R24: a red after the accepted fault's round that still holds a line given as evidence
    for it gets no second `fault` call: it is bisected as today."""
    root, trees = _red_saying(tmp_path)
    config = root / ".sdlc" / "config.toml"
    config.write_text(config.read_text("utf-8") + 'round_check = "true"\n', encoding="utf-8")
    _git(root, "commit", "-q", "-am", "a narrow round check: only the train's gate sees the red")
    _begin(root, capsys, "person")
    marshal = _ruling(fault=FAULT_BB)
    patches: list[dict] = []

    def second(r: dict) -> bool:
        patches.extend([r] if r["next"] == "patch" else [])
        return len(patches) == 2

    readings = drive_train(factory, root, capsys, builder=_adding, marshal=marshal, until=second)
    assert [r["why"] for r in marshal.seen].count("fault") == 1, "no second fault call"
    end = next(i for i, r in enumerate(readings) if r["next"] == "patch-end")
    assert _bisect_gates(readings[end:], len(readings) - end), "the second red bisected"
    assert patches[1]["change"] == trees[1].name, patches[1]


@needs_uv
def test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun(tmp_path, capsys, monkeypatch):
    """596 R18: a `train --cancel` asked while the marshal's step runs lets it finish and file its
    reply, then the loop exits `cancel` with the ruling unread; the rerun reads it, acts on it
    (here an `ORDER`) and lands the batch in that order, never asking the marshal again."""
    root, trees = _three(tmp_path, check="true", n=2)
    cancel = [sys.executable, str(SCRIPT), "train", "--cancel"]
    calls = fake_claude(tmp_path, monkeypatch, {
        "marshal": {"run": cancel, "reply": "RULING: ORDER 002, 001\nWHY: bb first\n"},
    })  # fmt: skip
    _begin(root, capsys)
    code, out, _ = _loop(root, capsys)
    assert code == 1 and out["stopped"]["next"] == "cancel", out
    assert (_folder(trees[0]) / "runs" / "marshal-1.md").is_file(), "its reply filed"
    [call] = factory.read_train(root)["marshal"]["calls"]
    assert call["outcome"] is None, "the ruling unread"
    code, out, _ = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert [(m["ruling"], m["outcome"]) for m in out["marshal"]] == [("ORDER 002, 001", "acted")]
    assert out["landed"] == [trees[1].name, trees[0].name], out
    assert [c["agent"] for c in calls()].count("marshal") == 1, "never asked again"


@needs_uv
def test_autopilots_train_meets_the_marshals_checks(tmp_path, capsys, monkeypatch) -> None:
    """596 R20: in a train `--by autopilot` the plan is checked as any other, a refused one
    keeping `land-check`'s order; a red tip asks the marshal (`fault`) before any bisect, and an
    accepted fault ejects the change (`cause` `gate`) with no patch round; a landing round's kept
    lines eject as before, with no call; no patch round's ask appears anywhere."""
    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    root, trees = _red_saying(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "autopilot")
    marshal = _ruling(plan="RULING: ORDER 003, 002\nWHY: leave aa out\n", fault=FAULT_BB)
    readings = drive_train(factory, root, capsys, marshal=marshal)
    plan = readings[1]["marshal"][0]
    assert plan["outcome"] == f"fell back: ORDER leaves out {names[0]}, which is live", plan
    at = next(i for i, r in enumerate(readings) if r.get("why") == "fault")
    after = readings[at + 1]
    assert (after["next"], after["change"], after["cause"]) == ("eject", names[1], "gate"), after
    assert "the marshal laid it on" in after["reason"], after
    assert not _bisect_gates(readings, at + 1), "no bisect before the eject"
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == [names[0], names[2]], last
    assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]

    other = tmp_path / "other"
    other.mkdir()
    root, trees = _three(other, check="true")
    _begin(root, capsys, "autopilot")
    review, arbitrate = _keeping(trees[1].name)
    marshal = _ruling()
    readings = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate,
                           marshal=marshal)  # fmt: skip
    assert [r["why"] for r in marshal.seen] == ["plan"], "no call on a kept line"
    assert [(e["change"], e["cause"]) for e in readings[-1]["ejected"]] == [
        (trees[1].name, "review")
    ]
    assert not [p for t in trees for p in _folder(t).glob("build/patch-*.ask.md")]


# ---------------------------------------------------------------- 604: the marshal adds a change


def _ruling_adding(*idents: str, ruling: str = "RULING: CONTINUE\nWHY: as planned\n") -> str:
    """A marshal's reply that takes `ruling` and adds each of `idents`."""
    return ruling + "".join(f"ADD: {i}\n" for i in idents)


def _of_two(
    tmp_path: Path, capsys, by: str = "person", config: str | None = None, light: bool = True
) -> tuple:
    """A train of two begun `by`, with the base branch's `config` appended to its own first,
    then a third change, 003, become ready since: the root, the three worktrees, their names; a
    `config` with a `[review]` table of its own passes `light=False`."""
    root, trees = _three(tmp_path, check="true", n=2, light=light)
    if config:
        path = root / ".sdlc" / "config.toml"
        path.write_text(path.read_text(encoding="utf-8") + config, encoding="utf-8")
        _git(root, "commit", "-qam", "the base's config")
    _begin(root, capsys, by)
    trees.append(_ready(root, "cc", {"cc.txt": "cc\n"}))
    return root, trees, [t.name for t in trees]


def _adds(readings: list[dict]) -> list[dict]:
    """Every addition the readings settled, as `{change, outcome}`."""
    return [a for r in readings for m in r.get("marshal") or [] for a in m.get("adds") or []]


def _landed_line(root: Path, name: str) -> str:
    """The `Sdlc-Landed:` line of change `name`'s own commit on the base branch."""
    body = _git(root, "log", "-1", "--format=%B", _closes(root)[name])
    return next(ln for ln in body.splitlines() if ln.startswith("Sdlc-Landed:"))


@needs_uv
def test_the_marshal_adds_a_change_that_became_ready(tmp_path, capsys, monkeypatch) -> None:
    """604 R9, R11, R12: a person's train of two, a third change ready since it began, and the
    plan's `ADD: 003`: 003 joins on top, the next reading names its `commit` `by: auto`, 001 and
    002 never stack again, the tip is gated with 003 on it, all three land in order, 001's and
    002's commits say `by=person` and 003's `by=auto joined=mid-train`; the checked record, the
    reading's `adds` and the loop's exit JSON say it joined."""
    root, trees, names = _of_two(tmp_path, capsys)
    marshal = _ruling(plan=_ruling_adding("003"))
    at_commit = lambda r: (r["next"], r["change"]) == ("commit", names[2])  # noqa: E731
    readings = drive_train(factory, root, capsys, marshal=marshal, until=at_commit)
    settled = next(r for r in readings if r["marshal"])
    assert settled["marshal"][0]["adds"] == [{"change": names[2], "outcome": "joined"}], settled
    assert settled["order"] == names, settled
    commit = readings[-1]
    assert commit["by"] == "auto", commit
    groups, stopped = factory.train._run_plan(root, commit)
    assert stopped is None and groups == [[(["land", names[2], "--by", "auto"], trees[2])]]
    mine = factory.read_train(root)["changes"][names[2]]
    assert (mine["by"], mine["joined"]) == ("auto", {"call": 1, "on": names[0]}), mine
    assert f"ADD: {names[2]}: joined\n" in _checked(root, names[0], 1)
    fake_claude(tmp_path, monkeypatch)
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == names and out["joined"] == [names[2]] and out["next"] == [], out
    steps = [r["next"] + " " + (r["change"] or "") for r in readings] + [
        ln.removeprefix("train: ") for ln in err.splitlines() if ln.startswith("train: ")
    ]
    for name in names[:2]:
        assert steps.count(f"stack {name}") <= 1, (name, steps)
    assert f"gate {names[2]}" in steps, steps
    assert [_landed_line(root, n).split()[1] for n in names[:2]] == ["by=person", "by=person"]
    assert _landed_line(root, names[2]).startswith("Sdlc-Landed: by=auto joined=mid-train"), (
        _landed_line(root, names[2])
    )


@needs_uv
def test_an_addition_outside_the_newly_ready_is_refused(tmp_path, capsys, monkeypatch) -> None:
    """604 R2: an addition is refused, each with its own reason, when it names a change the
    person's batch left out at begin, one in the train already (ejected earlier), one committed to
    land outside the train, one an open instruction names, or one not ready; the train lands its
    batch unchanged."""
    root = _repo(tmp_path, "true")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb", "cc", "dd")]
    _begin(root, capsys, "person", "001", "002", "003")
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state["changes"][trees[2].name]["ejected"] = "its gate is red"
    state["ejections"].append({"change": trees[2].name, "reason": "its gate is red",
                               "cause": "gate", "first": False})  # fmt: skip
    path.write_text(json.dumps(state), encoding="utf-8")
    landed = _ready(root, "ee", {"ee.txt": "ee\n"})
    assert _run(capsys, factory.landing.cmd_land, landed, "005", "auto")[0] == 0
    held = _ready(root, "ff", {"ff.txt": "ff\n"})
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
    (root / factory.INSTRUCTION_FILE).parent.mkdir(parents=True, exist_ok=True)
    (root / factory.INSTRUCTION_FILE).write_text("hold 006 until Monday\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_instruct, root, "006", None)
    assert code == 0, out
    assert sdlc.cmd_new(root, "gg", 1, None, worktree=True) == 0
    marshal = _ruling(plan=_ruling_adding("004, 003", "005", "006", "007"))
    readings = drive_train(factory, root, capsys, marshal=marshal)
    names = [t.name for t in trees]
    assert _adds(readings) == [
        {"change": names[3], "outcome": f"refused: {names[3]} was ready when the train began, "
                                        "and the person's yes left it out"},
        {"change": names[2], "outcome": f"refused: {names[2]} is in this train already (ejected)"},
        {"change": landed.name, "outcome": f"refused: {landed.name} was committed to land "
                                           "outside this train"},
        {"change": held.name, "outcome": f"refused: an open instruction names {held.name} "
                                         f"({out['id']})"},
        {"change": "007", "outcome": "refused: 007 isn't ready to land"},
    ]  # fmt: skip
    last = readings[-1]
    assert last["next"] == "done" and last["landed"] == names[:2], last
    assert all(r["order"] == names[:3] for r in readings), "the order never grew"


def test_a_join_check_reads_a_state_with_no_ready_at_begin(tmp_path) -> None:
    """623: `_join_refusal()` on a state with no `ready_at_begin` gives its own answer, here that
    the ready change may be checked, never a `TypeError`."""
    root = _repo(tmp_path, "true")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    ready = factory.parking.ready(root)
    r, why = factory.train._join_refusal({"order": []}, ready, [], "001")
    assert why is None and r["change"] == tree.name, (r, why)


@needs_uv
def test_an_addition_with_a_signal_is_proposed_for_the_next_landing(
    tmp_path, capsys, monkeypatch
) -> None:
    """604 R3, R12: a change that became ready and touches a sensitive path is never added: it is
    proposed for the next landing with its signal, in the call's checked record, the loop's
    progress line and its exit JSON's `next`, and nothing is written in its folder; the train
    lands its batch."""
    root, trees, names = _of_two(
        tmp_path, capsys, config='\n[review]\nsensitive = ["cc.txt"]\n', light=False
    )
    fake_claude(tmp_path, monkeypatch, {"marshal": {"reply": _ruling_adding("003")}})
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == names[:2] and out["joined"] == [], out
    why = "touches sensitive paths: cc.txt"
    assert out["next"] == [{"change": names[2], "why": why}], out
    said = f"proposed for the next landing: {why}"
    assert out["marshal"][0]["adds"] == [{"change": names[2], "outcome": said}], out
    assert f"train: ADD {names[2]}: {said}" in err, err
    assert f"ADD: {names[2]}: {said}\n" in _checked(root, names[0], 1)
    assert not (_folder(trees[2]) / "runs" / "land-step.md").exists()


@needs_uv
def test_with_land_auto_off_nothing_joins(tmp_path, capsys) -> None:
    """604 R4: with `[land] auto` off on the base branch, every addition is proposed for the next
    landing, its reason the `auto_off` signal, and the train's order never grows."""
    root, trees, names = _of_two(tmp_path, capsys)
    (root / ".sdlc" / "factory.toml").write_text("[land]\nauto = false\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "auto off")
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
    assert _adds(readings) == [{
        "change": names[2],
        "outcome": "proposed for the next landing: land.auto is off on the base branch",
    }]  # fmt: skip
    assert all(names[2] not in r["order"] for r in readings), "the order never grew"
    assert readings[-1]["landed"] == names[:2], readings[-1]


@needs_uv
def test_an_addition_whose_dependency_is_still_open_is_refused(tmp_path, capsys) -> None:
    """604 R5: an addition whose `depends_on:` names a change neither in this train nor closed on
    the base branch is refused, naming it; one depending on a live change of the train joins."""
    root, trees, names = _of_two(tmp_path, capsys)
    assert sdlc.cmd_new(root, "dd", 1, None, worktree=True) == 0
    _depends(trees[2], "004")
    after = _ready(root, "ee", {"ee.txt": "ee\n"})
    _depends(after, "001")
    readings = drive_train(
        factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003", "005"))
    )
    assert _adds(readings) == [
        {"change": names[2], "outcome": f"refused: {names[2]} depends on 004, which is neither in "
                                        "this train nor closed on main"},
        {"change": after.name, "outcome": "joined"},
    ]  # fmt: skip
    assert readings[-1]["landed"] == [*names[:2], after.name], readings[-1]


@needs_uv
def test_an_addition_past_the_batch_limit_is_refused(tmp_path, capsys) -> None:
    """604 R6: with `[land] batch = 2` and a train of two, an addition is refused, past the
    limit."""
    root, trees, names = _of_two(tmp_path, capsys)
    (root / ".sdlc" / "factory.toml").write_text("[land]\nbatch = 2\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "a batch of two")
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
    assert _adds(readings) == [{"change": names[2], "outcome": "refused: past [land] batch = 2"}]
    assert readings[-1]["landed"] == names[:2], readings[-1]


@needs_uv
def test_autopilots_train_takes_no_addition(tmp_path, capsys, monkeypatch) -> None:
    """604 R7: a train begun `--by autopilot` refuses every addition, and lands its batch."""
    monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    root, trees, names = _of_two(tmp_path, capsys, by="autopilot")
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
    assert _adds(readings) == [
        {"change": names[2], "outcome": "refused: autopilot's train takes no addition"}
    ]
    assert readings[-1]["landed"] == names[:2], readings[-1]


@needs_uv
def test_a_stop_takes_no_addition(tmp_path, capsys) -> None:
    """604 R8: a call that ends in a stop takes none of its additions: a `STOP` ruling the train
    acts on, and a reply the records ledger doesn't vouch for."""
    made: list[Path] = []

    def marshal(reading: dict) -> str:
        if reading["why"] != "round":
            return "RULING: CONTINUE\nWHY: as planned\n"
        if not made:
            made.append(_ready(Path(reading["worktree"]).parents[2], "dd", {"dd.txt": "dd\n"}))
        return _ruling_adding(made[0].name, ruling="RULING: STOP\nWHY: the person's call\n")

    root, trees, readings = _round_called(tmp_path, capsys, marshal)
    at, after = _after_round_call(readings)
    assert after["next"] == "stop" and after["marshal"][0]["outcome"] == "acted", after
    assert after["marshal"][0]["adds"] == [] and made[0].name not in after["order"], after

    other = tmp_path / "unvouched"
    other.mkdir()
    root, trees, names = _of_two(other, capsys)
    reading = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")[-1]
    reply = _folder(trees[0]) / reading["reply"]
    reply.parent.mkdir(parents=True, exist_ok=True)
    reply.write_text(_ruling_adding("003"), encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_train, root)
    assert out["next"] == "stop" and out["marshal"][0]["adds"] == [], out
    assert names[2] not in factory.read_train(root)["order"]


@needs_uv
def test_an_addition_rides_on_a_fault_call(tmp_path, capsys) -> None:
    """604 R8, R9: at a red tip's `fault` call, a `FAULT 002` and an `ADD:` of a change that
    became ready while the train ran are both acted on: 002's patch round opens with no bisect,
    and the newcomer joins on top, committed `by=auto` and landed after the batch."""
    root, trees = _red_saying(tmp_path)
    names = [t.name for t in trees]
    _begin(root, capsys, "person")
    made: list[Path] = []

    def marshal(reading: dict) -> str:
        if reading["why"] != "fault":
            return "RULING: CONTINUE\nWHY: as planned\n"
        if not made:
            made.append(_ready(root, "dd", {"dd.txt": "dd\n"}))
        return _ruling_adding(made[0].name.split("-")[0], ruling=FAULT_BB)

    readings = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal)
    at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "fault")
    said = readings[at + 1]["marshal"][0]
    assert said["outcome"] == "acted" and said["adds"] == [
        {"change": made[0].name, "outcome": "joined"}
    ], said
    steps = [(r["next"], r["change"]) for r in readings]
    assert steps[at + 1] == ("commit", made[0].name), "committed first, on top"
    patch = steps.index(("patch", names[1]))
    assert at < patch and not _bisect_gates(readings, patch), "patched with no bisect"
    assert readings[-1]["landed"] == [*names, made[0].name], readings[-1]
    assert _landed_line(root, made[0].name).startswith("Sdlc-Landed: by=auto joined=mid-train")


@needs_uv
def test_a_joined_change_refused_at_its_commit_leaves_the_train(tmp_path, capsys) -> None:
    """604 R10: a change that joined clear, then touched a sensitive path before its commit, is
    refused by its `land --by auto` readiness check: the reading takes it out of the train, with
    nothing of it committed, records it as proposed for the next landing with the refusal as the
    reason, and the train lands its batch, never ejecting it."""
    root, trees, names = _of_two(
        tmp_path, capsys, config='\n[review]\nsensitive = ["dd.txt"]\n', light=False
    )
    head = _git(trees[2], "rev-parse", "HEAD")
    readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")),
                           until=lambda r: bool(r["marshal"]))  # fmt: skip
    assert _adds(readings) == [{"change": names[2], "outcome": "joined"}]
    (trees[2] / "dd.txt").write_text("dd\n", encoding="utf-8")
    rest = drive_train(factory, root, capsys)
    assert not any(r["next"] == "eject" for r in rest), "never ejected"
    left = next(r for r in rest if names[2] not in r["order"])
    [proposed] = left["next_landing"]
    assert proposed["change"] == names[2], proposed
    assert proposed["why"].startswith("the gate is the person's: touches sensitive paths: dd.txt")
    assert rest[-1]["landed"] == names[:2] and rest[-1]["next"] == "done", rest[-1]
    assert _git(trees[2], "rev-parse", "HEAD") == head, "nothing of it committed"


@needs_uv
def test_the_marshal_prompt_lists_the_changes_that_may_join(tmp_path, capsys) -> None:
    """604 R15: the marshal's prompt lists, as a live change's line, each change that became ready
    since the train began and may join (here 004: not 003, which the person left out at begin),
    and its plan part says an `ADD:` line may follow the ruling; with none it says `none` and why,
    a train autopilot began or one begun before 604 saying so."""
    root = _repo(tmp_path, "true")
    trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb", "cc")]
    _begin(root, capsys, "person", "001", "002")
    folder = _folder(trees[0])
    reading = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")[-1]
    assert reading["why"] == "plan", reading
    prompt, _ = factory.train.marshal_prompt(root, folder)
    assert "ADD: <change>" in prompt, prompt
    none = "its sensitive paths: none: no change has become ready since the train began."
    assert none in prompt, prompt
    later = _ready(root, "dd", {"dd.txt": "dd\n", "aa.txt": "dd's aa\n"})
    _depends(later, "001")
    prompt, _ = factory.train.marshal_prompt(root, folder)
    title = next(ln[2:] for ln in (_folder(later) / "intent.md").read_text("utf-8").splitlines()
                 if ln.startswith("# "))  # fmt: skip
    assert (
        f"- {later.name}: {title}. Paths: aa.txt, dd.txt. Overlaps: {trees[0].name}. "
        f"Depends on: 001. Sensitive: none." in prompt
    ), prompt
    assert f"- {trees[2].name}:" not in prompt, "left out at begin: never offered"
    path = _state_file(root)
    state = json.loads(path.read_text(encoding="utf-8"))
    state.pop("ready_at_begin")
    path.write_text(json.dumps(state), encoding="utf-8")
    prompt, _ = factory.train.marshal_prompt(root, folder)
    assert f"sensitive paths: none: {factory.train.NO_ADDITION_BEFORE}." in prompt, prompt


# ---------------------------------------------------------------- 614: two faults patched together

# A check that names each file it refuses on a line of its own.
SAYS_EACH = (
    'f=0; for x in bad-a.txt bad-b.txt; do if test -f "$x"; then echo "FAIL $x"; f=1; fi; done; '
    "exit $f"
)
FAULT_PAIR = (
    "RULING: FAULT 001, 003\nWHY: each adds a file the check refuses\n"
    "EVIDENCE: FAIL bad-a.txt\nEVIDENCE: FAIL bad-b.txt\n"
)


def _two_faults(where: Path, check: str = SAYS_EACH, **edits) -> tuple[Path, list[Path]]:
    """Three ready changes: 001-aa adds bad-a.txt and 003-cc bad-b.txt, each a file the check
    refuses on a line of its own; 002-bb touches neither. `edits` replaces a slug's files."""
    root = _repo(where, check)
    files = {
        "aa": {"aa.txt": "aa\n", "bad-a.txt": "bad\n"},
        "bb": {"bb.txt": "bb\n"},
        "cc": {"cc.txt": "cc\n", "bad-b.txt": "bad\n"},
    } | edits
    return root, [_ready(root, slug, files[slug]) for slug in ("aa", "bb", "cc")]


def _own_fix(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """A builder that removes the one file its own change added, and says it fixed it."""
    own = {"001-aa": "bad-a.txt", "003-cc": "bad-b.txt"}[tree.name]
    (tree / own).unlink(missing_ok=True)
    return f"Removed {own}.\n\n- FIXED: `FAIL {own}`\n\n## Evidence\n\n$ true\nexit: 0\n"


def _paired_at(root: Path, capsys, marshal=None, **more) -> list[dict]:
    """A person's train over `_two_faults()`, driven to the reading that names `patch`."""
    _begin(root, capsys, "person")
    return drive_train(factory, root, capsys, marshal=marshal or _ruling(fault=FAULT_PAIR),
                       until=lambda r: r["next"] == "patch", **more)  # fmt: skip


def _ask_lines(tree: Path, k: int = 1) -> list[str]:
    return factory.patch_path(_folder(tree), k, "ask").read_text(encoding="utf-8").splitlines()


@pytest.mark.portable
def test_a_two_change_fault_proves_each_change_alone(monkeypatch) -> None:
    """614 R2, R19: each `EVIDENCE:` line of a two-change `FAULT` is given to the one named change
    it proves, by that change's own vouched reds or a path only it edits: both proven, the pair;
    one proven, that change alone, the other `unproven`; a line both would claim proves neither,
    and refuses the ruling; a line in neither refuses it; a short line, or part of a longer one,
    proves nothing."""
    train = factory.train
    tail = ["FAIL bad-a.txt", "FAIL bad-b.txt", "FAIL shared.txt", "FAIL a test both broke"]
    monkeypatch.setattr(train, "_red_tail", lambda *a: tail)
    reds = {"001-aa": ["FAIL a test both broke"], "003-cc": ["FAIL a test both broke"]}
    monkeypatch.setattr(train, "_own_reds", lambda trees, n, red: reds[n])
    monkeypatch.setattr(train, "train_live", lambda state: ["001-aa", "002-bb", "003-cc"])
    edits = {"001-aa": {"bad-a.txt", "shared.txt"}, "002-bb": {"bb.txt"},
             "003-cc": {"bad-b.txt", "shared.txt"}}  # fmt: skip
    monkeypatch.setattr(train, "_own_paths", lambda state, trees, n: edits[n])
    call = {"red": {"file": "003-cc/build/land-1.gate.md", "attempt": 1}}
    both = ["001-aa", "003-cc"]

    def proof(*lines: str):
        return train._fault_proof({}, {}, call, both, list(lines))

    assert proof("FAIL bad-a.txt", "FAIL bad-b.txt") == (
        {"001-aa": ["FAIL bad-a.txt"], "003-cc": ["FAIL bad-b.txt"]},
        None,
    )
    assert proof("FAIL bad-b.txt") == ({"003-cc": ["FAIL bad-b.txt"]}, None), "001 unproven"
    proofs, why = proof("FAIL bad-a.txt", "FAIL a test both broke")
    assert proofs == {} and "would prove both 001-aa and 003-cc, so it proves neither" in why, why
    proofs, why = proof("FAIL bad-a.txt", "FAIL shared.txt")
    assert proofs == {} and "names no path only one of them edits" in why, why
    proofs, why = proof("FAIL bad-a.txt", "FAIL bad-b.txt", "FAIL bb.txt..")
    assert proofs == {} and "isn't a whole line of the red output" in why, why
    proofs, why = proof("FAIL bad-a.tx")
    assert proofs == {} and "isn't a whole line" in why, why
    assert "shorter than" in proof("FAIL a")[1]
    state = {"marshal": {"calls": []}}
    ruling = {
        "kind": "FAULT",
        "changes": ["001", "003"],
        "why": "x",
        "evidence": ["FAIL bad-b.txt"],
        "proofs": {"003-cc": ["FAIL bad-b.txt"]},
    }
    acted = {}
    train._act(state, acted, ruling)
    assert (acted["fault"], acted["faults"], acted["unproven"]) == ("003-cc", ["003-cc"],
                                                                   ["001-aa"])  # fmt: skip


@needs_uv
def test_a_fault_naming_three_changes_falls_back(tmp_path, capsys) -> None:
    """614 R1: a `FAULT` naming three changes, or one change twice, is refused with its reason in
    the checked record, nothing is laid on any change it names, and the red tip bisects."""
    for name, ruling in {
        "three": "RULING: FAULT 001, 002, 003\nWHY: all\nEVIDENCE: FAIL bad-a.txt\n",
        "twice": "RULING: FAULT 001, 001-aa\nWHY: aa\nEVIDENCE: FAIL bad-a.txt\n",
    }.items():
        where = tmp_path / name
        where.mkdir()
        root, trees = _two_faults(where)
        readings = _paired_at(root, capsys, _ruling(fault=ruling))
        at = next(i for i, r in enumerate(readings) if r.get("why") == "fault")
        said = readings[at + 1]["marshal"][0]
        why = ("FAULT names 3 changes, past the 2 one ruling may lay a red on" if name == "three"
               else "FAULT names 001-aa twice")  # fmt: skip
        assert said["outcome"] == f"fell back: {why}", said
        assert _bisect_gates(readings, len(readings)), "bisected"
        assert "with" not in readings[-1] or readings[-1]["with"] is None, readings[-1]
        assert f"OUTCOME: fell back: {why}" in _checked(root, trees[2].name, said["call"])


@needs_uv
def test_a_proven_pair_opens_both_rounds_at_once(tmp_path, capsys, monkeypatch) -> None:
    """614 R3: a `FAULT` proving 001 and 003 names `patch` on 001 `with` 003, before any bisect;
    `train --patch 001` opens both rounds, each ask vouched with its `PAIRED-` line and the tip's
    red; refused for either, it opens neither."""
    root, trees = _two_faults(tmp_path)
    names = [t.name for t in trees]
    readings = _paired_at(root, capsys)
    named = readings[-1]
    assert (named["next"], named["change"], named["with"]) == ("patch", names[0], names[2])
    assert not _bisect_gates(readings, len(readings)), "no bisect"
    real = factory.patch_round.terms_reading
    monkeypatch.setattr(factory.patch_round, "terms_reading", lambda root, folder: (
        (None, "no terms") if folder.name == names[2] else real(root, folder)))  # fmt: skip
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[0])
    assert code == 1 and out["refusals"] == [f"{names[2]}: no terms"], out
    assert not [p for t in trees for p in _folder(t).glob("build/patch-*")], "neither opened"
    monkeypatch.setattr(factory.patch_round, "terms_reading", real)
    code, out = _run(capsys, factory.train.cmd_train, root, patch=names[0])
    assert code == 0 and (out["change"], out["with"]["change"]) == (names[0], names[2]), out
    low, up = _ask_lines(trees[0]), _ask_lines(trees[2])
    assert f"PAIRED-ABOVE: {names[2]}" in low and f"PAIRED-BELOW: {names[0]}" in up
    assert [x for x in low if x.startswith("GATE:")] == [x for x in up if x.startswith("GATE:")]
    for tree in (trees[0], trees[2]):
        assert factory.vouched(tree, _folder(tree), factory.patch_path(_folder(tree), 1, "ask"))
        assert factory.patch_asks(tree, _folder(tree))[1]["opened"] is not None


@needs_uv
@pytest.mark.parametrize("why", ["cap", "loop", "round"])
def test_a_pair_that_would_halt_takes_the_serial_path(tmp_path, capsys, monkeypatch, why) -> None:
    """614 R3: a pair whose upper round would halt at its cap, whose failure loops, or where a
    marshal `round` call would be due (the upper had a round in this train) opens the lower's
    round alone, as today."""
    root, trees = _two_faults(tmp_path)
    upper = trees[2].name
    train = factory.train
    if why == "cap":
        real = train._patch_halt
        monkeypatch.setattr(train, "_patch_halt", lambda tree, folder, *a: (
            "a fourth round" if folder.name == upper else real(tree, folder, *a)))  # fmt: skip
    elif why == "loop":
        monkeypatch.setattr(train, "_loops", lambda state, row: True)
    else:
        real = factory.patch_round.train_rounds
        earlier = {1: {"cause": "review", "kept": [], "base": "0" * 40, "gate": None,
                       "paired_above": None, "paired_below": None}}  # fmt: skip
        monkeypatch.setattr(factory.patch_round, "train_rounds", lambda root, folder, began: (
            earlier if folder.name == upper else real(root, folder, began)))  # fmt: skip
    named = _paired_at(root, capsys)[-1]
    assert (named["next"], named["change"]) == ("patch", trees[0].name), named
    assert named.get("with") is None, named


@needs_uv
def test_a_pair_builds_each_round_on_its_own_stack(tmp_path, capsys) -> None:
    """614 R4: the lower round's `BASE-TREE` is its own stacked commit outside the change folders,
    holding nothing of the upper change; the upper's is the upper's stacked commit, holding the
    lower change as it was before its patch."""
    root, trees = _two_faults(tmp_path)
    _paired_at(root, capsys)
    assert _run(capsys, factory.train.cmd_train, root, patch=trees[0].name)[0] == 0
    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    for tree in (trees[0], trees[2]):
        base = factory.patch_asks(tree, _folder(tree))[1]["base"]
        stacked = state["changes"][tree.name]["stacked"]
        diff = _git(tree, "diff", "--name-only", base, stacked, "--", ".", ":(exclude).sdlc/work")
        assert diff == "", (tree.name, diff)
    low = factory.patch_asks(trees[0], _folder(trees[0]))[1]["base"]
    up = factory.patch_asks(trees[2], _folder(trees[2]))[1]["base"]
    assert not _git(trees[0], "ls-tree", "--name-only", low, "cc.txt", "bad-b.txt")
    assert _git(trees[2], "ls-tree", "--name-only", up, "bad-a.txt") == "bad-a.txt"


@pytest.mark.portable
def test_a_pairs_run_plan_joins_its_groups(tmp_path) -> None:
    """614 R5: a reading naming the lower round's step and the upper's under `with` plans each in
    its own worktree and joins them group by group, so `train --run` starts both together."""
    low, up = tmp_path / "001-aa", tmp_path / "003-cc"
    reading = {"next": "patch-check", "change": "001-aa", "worktree": str(low), "by": "person",
               "round": 1, "roles": ["test"], "gate": True,
               "with": {"change": "003-cc", "worktree": str(up), "next": "patch-check",
                        "round": 1, "roles": ["code", "test"], "gate": False}}  # fmt: skip
    groups, stopped = factory.train._run_plan(tmp_path, reading)
    assert stopped is None and len(groups) == 1, groups
    assert groups[0] == [
        (["gate", "001-aa", "--patch"], low),
        (["agent", "001-aa", "--task", "patch-review", "--role", "test"], low),
        (["agent", "003-cc", "--task", "patch-review", "--role", "code"], up),
        (["agent", "003-cc", "--task", "patch-review", "--role", "test"], up),
    ]
    built = {**reading, "next": "patch-build", "with": {**reading["with"], "next": "patch-build"}}
    groups, _ = factory.train._run_plan(tmp_path, built)
    assert groups == [[(["agent", "001-aa", "--task", "patch"], low),
                       (["agent", "003-cc", "--task", "patch"], up)]]  # fmt: skip


@needs_uv
@pytest.mark.real_processes
def test_the_loop_runs_a_pairs_steps_in_one_group(tmp_path, capsys, monkeypatch) -> None:
    """614 R5: `train --run` over two proven faults starts the two builders' sessions together,
    each in its own worktree, and lands the batch. Its pool fits both, whatever this machine's
    cores (355)."""
    root, trees = _two_faults(tmp_path)
    (root / ".sdlc" / "factory.toml").write_text("[machine]\nslots = 24\n", encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "machine.slots = 24")
    names = [t.name for t in trees]
    for tree in (trees[0], trees[2]):
        (_folder(tree) / "runs").mkdir(exist_ok=True)
        (_folder(tree) / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    reply = "Removed it.\n\n## Evidence\n\n$ true\nexit: 0\n"
    both = meet(tmp_path / "met", 2)
    calls = fake_claude(tmp_path, monkeypatch, {
        "marshal": {"reply": FAULT_PAIR},
        f"{names[0]}:builder": {"run": ["rm", "-f", "bad-a.txt"], "reply": reply, "meet": both},
        f"{names[2]}:builder": {"run": ["rm", "-f", "bad-b.txt"], "reply": reply, "meet": both},
    })  # fmt: skip
    _begin(root, capsys, "person")
    code, out, err = _loop(root, capsys)
    assert (code, out.get("done")) == (0, True), out
    assert out["landed"] == names and out["ejected"] == [], out
    assert f"train: patch-build {names[0]}\n" in err, err
    builders = [c for c in calls() if c["agent"] == "builder"]
    assert sorted(c["change"] for c in builders) == [names[0], names[2]], builders
    assert all(c["met"] for c in builders), ("together", builders)


@needs_uv
def test_independent_faults_are_patched_together_and_gated_once(tmp_path, capsys) -> None:
    """614 R5, R7: the two rounds take their steps side by side, the upper's under `with`; neither
    is amended until both are done, then the lower's `patch-end`, then the upper's, with no gate
    between; the changes above restack and the tip is gated once, green, and the batch lands. Each
    answers a red and builds no kept line, so neither is reviewed (651 R7)."""
    root, trees = _two_faults(tmp_path)
    names = [t.name for t in trees]
    readings = _paired_at(root, capsys)
    readings += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
    steps = [(r["next"], r.get("change")) for r in readings]
    builds = [r for r in readings if r["next"] == "patch-build"]
    assert len(builds) == 1 and builds[0]["with"]["change"] == names[2], builds
    ends = [i for i, s in enumerate(steps) if s[0] == "patch-end"]
    assert [steps[i][1] for i in ends] == [names[0], names[2]], steps
    assert ends[1] == ends[0] + 1, "no gate between the two amends"
    reviewed = [s for s in steps if s[0] in ("patch-review", "patch-arbitrate")]
    assert reviewed == [], ("a red alone is reviewed by none", steps)
    gates = [s for s in steps[ends[1] :] if s[0] == "gate"]
    assert gates == [("gate", names[2])], gates
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
    for name in (names[0], names[2]):
        assert "Patched (patch-1): " in _git(root, "log", "-1", "--format=%B", _closes(root)[name])
    assert not (root / "bad-a.txt").exists() and not (root / "bad-b.txt").exists()


@needs_uv
def test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again(tmp_path, capsys) -> None:
    """614 R8: an upper round that also changed the lower's path is set aside once both are done:
    `patch-aside` on it, `train --aside` writing the vouched aside record and putting its code back
    as its `BASE-TREE` held it; the lower is amended, the upper restacks, and a new round opens on
    it for the same red, gated itself, with no marshal call and no bisect; the set-aside round is
    never amended, and the batch lands."""
    root, trees = _two_faults(tmp_path)
    names = [t.name for t in trees]
    seen: dict[int, bool] = {}

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        if tree.name == names[2]:
            seen[k] = (tree / "bad-b.txt").is_file()
            if k == 1:
                (tree / "bad-a.txt").unlink(missing_ok=True)  # the lower's own path
        return _own_fix(tree, folder, k, reading)

    marshal = _ruling(fault=FAULT_PAIR)
    readings = _paired_at(root, capsys, marshal)
    readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal,
                            until=lambda r: r["next"] == "patch-end")  # fmt: skip
    asides = [i for i, r in enumerate(readings) if r["next"] == "patch-aside"]
    assert asides, [(r["next"], r.get("change")) for r in readings]
    at = asides[0]
    aside = readings[at]
    assert (aside["change"], aside["shared"]) == (names[2], ["bad-a.txt"]), aside
    assert aside["did"]["undo"] == "rm -f -- bad-a.txt bad-b.txt", "it put both deletions back"
    folder = _folder(trees[2])
    record = factory.patch_path(folder, 1, "aside")
    assert factory.vouched(trees[2], folder, record)
    assert "SHARED: bad-a.txt" in record.read_text(encoding="utf-8").splitlines()
    assert (trees[2] / "bad-b.txt").is_file(), "its code was put back"
    red = factory.patch_asks(trees[2], folder)[1]["gate"]
    readings = readings[:-1] + drive_train(factory, root, capsys, builder=builder, marshal=marshal)
    rest = [(r["next"], r.get("change")) for r in readings[at + 1 :]]
    assert rest[0] == ("patch-end", names[0]), rest
    reopened = next(r for r in readings[at:] if r["next"] == "patch" and r["change"] == names[2])
    assert reopened["gate"] == red, (reopened, red)
    assert seen == {1: True, 2: True}, "the set-aside round's code was gone before round 2 built"
    checks = [r for r in readings[at:] if r["next"] == "patch-check" and r["change"] == names[2]]
    assert checks and checks[0]["gate"] is True, "the new round gated itself"
    assert [r["why"] for r in marshal.seen].count("fault") == 1, "no second marshal call"
    assert not _bisect_gates(readings, len(readings)), "no bisect"
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
    message = _git(root, "log", "-1", "--format=%B", _closes(root)[names[2]])
    assert "Patched (patch-2): " in message and "(patch-1)" not in message, message


def _taking_the_lowers(names: list[str], seen: dict[int, bool] | None = None):
    """A builder whose upper (003) first round also removes the lower's file, `bad-a.txt`, so the
    two rounds share a path; `seen` records, by round, whether its own `bad-b.txt` was there."""

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        if tree.name == names[2]:
            if seen is not None:
                seen[k] = (tree / "bad-b.txt").is_file()
            if k == 1:
                (tree / "bad-a.txt").unlink(missing_ok=True)
        return _own_fix(tree, folder, k, reading)

    return builder


def _set_aside_now(tmp_path: Path, capsys) -> tuple[Path, list[Path], Path]:
    """`_two_faults()` driven until the upper's first round is set aside, the lower's `patch-end`
    next: the root, the worktrees, the upper's folder."""
    root, trees = _two_faults(tmp_path)
    names = [t.name for t in trees]
    marshal = _ruling(fault=FAULT_PAIR)
    _paired_at(root, capsys, marshal)
    readings = drive_train(factory, root, capsys, builder=_taking_the_lowers(names),
                           marshal=marshal, until=lambda r: r["next"] == "patch-end")  # fmt: skip
    assert [r for r in readings if r["next"] == "patch-aside"], readings
    folder = _folder(trees[2])
    assert factory.patch_state(trees[2], folder)["state"] == "aside"
    return root, trees, folder


@needs_uv
def test_train_aside_is_refused_unless_the_reading_named_it(tmp_path, capsys, monkeypatch) -> None:
    """614 R8: `train --aside` on the upper change of a pair whose rounds still run, with no
    `patch-aside` reading, is refused, writing no aside record and leaving the worktree as it was;
    and under autopilot it is refused even where the reading named it."""
    root, trees = _two_faults(tmp_path)
    names = [t.name for t in trees]
    _paired_at(root, capsys)
    drive_train(factory, root, capsys, builder=_taking_the_lowers(names),
                until=lambda r: r["next"] == "patch-check")  # fmt: skip
    folder = _folder(trees[2])
    before = (_git(trees[2], "rev-parse", "HEAD"), _git(trees[2], "status", "--porcelain"))
    code, out = _run(capsys, factory.train.cmd_train, root, aside=names[2])
    assert code == 1 and "sets no patch round of 003-cc aside" in out["refusals"][0], out
    assert not factory.patch_path(folder, 1, "aside").exists()
    assert (_git(trees[2], "rev-parse", "HEAD"), _git(trees[2], "status", "--porcelain")) == before
    assert factory.patch_state(trees[2], folder)["state"] == "running"

    state = json.loads(_state_file(root).read_text(encoding="utf-8"))
    state["changes"][names[2]]["aside"] = ["bad-a.txt"]  # as a `patch-aside` reading leaves it
    _state_file(root).write_text(json.dumps(state), encoding="utf-8")
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    code, out = _run(capsys, factory.train.cmd_train, root, aside=names[2])
    assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
    code, out = _run(capsys, factory.train._train_aside, root, state, names[2])
    assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
    assert not factory.patch_path(folder, 1, "aside").exists()
    assert (_git(trees[2], "rev-parse", "HEAD"), _git(trees[2], "status", "--porcelain")) == before


@needs_uv
def test_setting_aside_reads_each_path_literally(tmp_path, capsys) -> None:
    """614 D2: `_set_aside()` puts back and removes each path the round changed as itself, never
    as a pathspec: a round's edit of `app/[id]/page.tsx` is put back, and the path it added,
    `app/*.tsx`, is removed alone, though as a glob it names every `.tsx` under `app/`: the
    index and the worktree hold the base's `app/` after, nothing staged."""
    cc = {"cc.txt": "cc\n", "bad-b.txt": "bad\n", "app/[id]/page.tsx": "id\n",
          "app/i/page.tsx": "i\n", "app/d/page.tsx": "d\n"}  # fmt: skip
    root, trees = _two_faults(tmp_path, cc=cc)
    _paired_at(root, capsys)
    drive_train(factory, root, capsys, builder=_own_fix,
                until=lambda r: r["next"] == "patch-check")  # fmt: skip
    tree = trees[2]
    folder = _folder(tree)
    (tree / "app" / "[id]" / "page.tsx").write_text("the round's\n", encoding="utf-8")
    (tree / "app" / "*.tsx").write_text("added\n", encoding="utf-8")
    did, why = factory.train._set_aside(tree, folder, ["app/[id]/page.tsx"])
    assert did is not None and did["problems"] == [], (did, why)
    assert (tree / "app" / "[id]" / "page.tsx").read_text(encoding="utf-8") == "id\n"
    assert not (tree / "app" / "*.tsx").exists(), "the added path was removed"
    assert (tree / "app" / "d" / "page.tsx").read_text(encoding="utf-8") == "d\n"
    assert _git(tree, "status", "--porcelain", "--", "app") == "", "nothing in app/ moved"
    assert (tree / "bad-b.txt").is_file(), "its own fix was put back too"


@needs_uv
def test_a_set_aside_round_counts_and_is_never_amended_carried_or_a_stop(
    tmp_path, capsys, monkeypatch
) -> None:
    """614 R8: a round set aside counts towards `TRAIN_PATCHES` (`_patch_halt()`), is never a
    done round to amend (`patch_unamended()`) or to carry when its change is put back
    (`_round_diffs()`), and is never read as a stop: no `eject`, and `--stop` leaves it aside."""
    root, trees, folder = _set_aside_now(tmp_path, capsys)
    tree, name = trees[2], trees[2].name
    state = factory.read_train(root)
    need = {"cause": "review", "kept": []}
    assert factory.train._patch_halt(tree, folder, state, need) is None
    monkeypatch.setattr(factory, "TRAIN_PATCHES", 1)
    halt = factory.train._patch_halt(tree, folder, state, need)
    assert halt and "1 patch round in this train (patch-1)" in halt, halt
    monkeypatch.undo()
    assert 1 not in factory.patch_round.patch_unamended(tree, folder)
    rounds = factory.patch_round.train_rounds(tree, folder, state["began"])
    back = factory.train._back_to(state["changes"][name])
    got = factory.train._round_diffs(tree, folder, rounds, back, tmp_path, caller="stop", head="")
    assert got == ([], None)
    step = factory.train._round_step(tree, folder, state, factory.load_config(tree)[0])
    assert step is None, step  # waiting to restack, never an `eject`
    code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
    assert code == 0, out
    now = factory.patch_state(tree, folder)
    assert (now["round"], now["state"]) == (1, "aside"), now


@needs_uv
def test_a_red_tip_after_a_pair_with_none_of_its_lines_takes_todays_path(tmp_path, capsys) -> None:
    """614 R9: after both paired rounds are amended, a tip red with a line the pair's `FAULT`
    never quoted is no rerun: the marshal is asked about it and the tip is bisected."""
    check = SAYS_EACH.replace("bad-b.txt;", "bad-b.txt bad-c.txt;")
    root, trees = _two_faults(tmp_path, check=check)
    names = [t.name for t in trees]

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        if tree.name == names[2] and k == 1:
            (tree / "bad-c.txt").write_text("bad\n", encoding="utf-8")  # a new red, its own
        return _own_fix(tree, folder, k, reading)

    marshal = _ruling(fault=[FAULT_PAIR, "RULING: CONTINUE\nWHY: bisect it\n"])
    patches: list[dict] = []

    def second(r: dict) -> bool:
        patches.extend([r] if r["next"] == "patch" else [])
        return len(patches) == 2 or r["next"] in ("eject", "stop")

    readings = _paired_at(root, capsys, marshal)  # its `patch` is read again, the drive's first
    readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal, until=second)
    ends = [i for i, r in enumerate(readings) if r["next"] == "patch-end"]
    assert len(ends) == 2, [(r["next"], r.get("change")) for r in readings]
    assert len(patches) == 2 and patches[1]["change"] == names[2], patches[-1:]
    at = readings.index(patches[1])
    assert [r["why"] for r in marshal.seen].count("fault") == 2, "asked about the new red"
    assert _bisect_gates(readings[ends[1] :], at - ends[1]), "the new red was bisected"
    assert not [x for x in readings if x is not patches[1] and x["next"] == "eject"]


@needs_uv
def test_a_red_tip_after_a_pair_runs_the_upper_round_again(tmp_path, capsys) -> None:
    """614 R9: a tip still red with a line the pair's `FAULT` quoted, after both rounds are
    amended, opens a round on the upper change for the new red at once: no marshal call, no
    bisect, and no loop halt for the paired round's ungated `- FIXED:` line; the rerun is a
    plain round, and a red after it holding the same line is bisected, never rerun again."""
    root, trees = _two_faults(tmp_path)
    config = root / ".sdlc" / "config.toml"
    config.write_text(config.read_text("utf-8") + 'round_check = "true"\n', encoding="utf-8")
    _git(root, "commit", "-q", "-am", "a narrow round check: only the train's gate sees the red")
    names = [t.name for t in trees]

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        if tree.name == names[2] and k == 1:
            return _claiming(tree, folder, k, reading).replace("bad.txt", "bad-b.txt")
        if tree.name == names[2]:  # the rerun claims nothing, so a loop can't halt what follows
            return _undoing(tree, folder, k, reading)
        return _own_fix(tree, folder, k, reading)

    marshal = _ruling(fault=FAULT_PAIR)
    patches: list[dict] = []

    def third(r: dict) -> bool:
        patches.extend([r] if r["next"] == "patch" else [])
        return len(patches) == 3 or r["next"] in ("eject", "stop")

    readings = _paired_at(root, capsys, marshal)  # its `patch` is read again, the drive's first
    readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal, until=third)
    rerun = patches[1]
    assert (rerun["change"], rerun.get("with")) == (names[2], None), rerun
    at = readings.index(rerun)
    assert (readings[at - 1]["next"], readings[at - 1]["change"]) == ("gate", names[2])
    assert [r["why"] for r in marshal.seen].count("fault") == 1, "no marshal call for the rerun"
    assert not _bisect_gates(readings, at), "no bisect before the rerun"
    assert not [r for r in readings if r["next"] == "eject"], "no loop halt"
    ask = _ask_lines(trees[2], 2)
    assert not [x for x in ask if x.startswith("PAIRED-")], "a plain round"
    assert _bisect_gates(readings[at:], len(readings) - at), "the next red bisects"


@needs_uv
def test_a_restack_conflict_after_a_pair_resolves_as_serial(tmp_path, capsys) -> None:
    """614 R10: the lower round's code clashing with the upper change's own (not its round's)
    meets the upper's restack after both amends as a conflict, which `resolve` takes as today,
    and the batch lands."""
    readme = {"README.md": "cc's one\ntwo\nthree\n"}
    root, trees = _two_faults(tmp_path, cc={"cc.txt": "cc\n", "bad-b.txt": "bad\n", **readme})
    names = [t.name for t in trees]

    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
        if tree.name == names[0]:
            (tree / "README.md").write_text("aa's one\ntwo\nthree\n", encoding="utf-8")
        return _own_fix(tree, folder, k, reading)

    def resolve(tree: Path, files: list[str]) -> None:
        (tree / "README.md").write_text("aa's and cc's one\ntwo\nthree\n", encoding="utf-8")

    readings = _paired_at(root, capsys)
    readings += drive_train(factory, root, capsys, builder=builder, resolve=resolve,
                            marshal=_ruling())  # fmt: skip
    steps = [(r["next"], r.get("change")) for r in readings]
    assert ("patch-aside", names[2]) not in steps, "the rounds shared no path"
    resolving = [r for r in readings if r["next"] == "resolve"]
    assert [(r["change"], r["files"]) for r in resolving] == [(names[2], ["README.md"])]
    assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
    assert (root / "README.md").read_text(encoding="utf-8").startswith("aa's and cc's one")


def _raising(tree: Path, folder: Path, k: int, reading: dict) -> str:
    """The lower's builder fixes nothing and raises a decision, so its round stops; the upper
    fixes its own."""
    if tree.name == "001-aa":
        return (
            "Can't.\n\n- DECISION: [blocking] Keep bad-a.txt?\n\n## Evidence\n\n$ true\nexit: 0\n"
        )
    return _own_fix(tree, folder, k, reading)


@needs_uv
@pytest.mark.parametrize("way", ["stop", "eject", "put back", "--stop"])
def test_a_pair_ends_on_every_way_out(tmp_path, capsys, way) -> None:
    """614 R11: a round that stops leaves the other read alone, a done one amended first and the
    stop halting the train; a change ejected or put back leaves the other's round read alone, gated
    at the tip if it was the upper; `train --stop` records each running round stopped. After any of
    these no reading names a `with` step or holds back a `patch-end`. Each way is taken at the
    pair's `patch-build`, the one step both share now that neither, answering a red alone, is
    reviewed (651 R7): an ejection leaves neither round edits to carry (634 covers a put-back that
    does)."""
    root, trees = _two_faults(tmp_path)
    names = [t.name for t in trees]
    _paired_at(root, capsys)
    readings = drive_train(factory, root, capsys, builder=_raising if way == "stop" else _own_fix,
                           until=lambda r: r["next"] == "patch-build")  # fmt: skip
    assert readings[-1].get("with"), readings[-1]
    if way == "stop":
        after = drive_train(factory, root, capsys, builder=_raising,
                            until=lambda r: r["next"] == "eject")  # fmt: skip
        steps = [(r["next"], r.get("change")) for r in after]
        assert ("patch-end", names[2]) in steps, ("the done round is amended first", steps)
        upper_end = steps.index(("patch-end", names[2]))
        assert steps[-1] == ("eject", names[0]) and upper_end < len(steps) - 1, steps
        assert after[-1]["reason"].startswith(f"{names[0]}'s patch round 1 stopped: "), after[-1]
        assert 1 in factory.patch_round.patch_amended(trees[2], _folder(trees[2]))
        after = after[upper_end:]
    elif way == "--stop":
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0, out
        for tree in (trees[0], trees[2]):
            now = factory.patch_state(tree, _folder(tree))
            assert (now["state"], now["why"]) == ("stopped", factory.train.PUT_BACK_WHY), now
        return
    else:
        gone = names[2] if way == "eject" else names[0]
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        cause = "refusal" if way == "eject" else "marshal"
        state["changes"][gone].update(fault=f"{way} in a test", fault_cause=cause)
        _state_file(root).write_text(json.dumps(state), encoding="utf-8")
        code, out = _run(capsys, factory.train.cmd_train, root, eject=gone)
        assert code == 0, out["refusals"]
        after = []
        if gone == names[0]:
            after = drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling(),
                                until=lambda r: r["next"] == "patch-end")  # fmt: skip
            assert after[-1]["change"] == names[2], after[-1]
            kept = factory.patch_asks(trees[2], _folder(trees[2]))[1]
            gated = factory.patch_path(_folder(trees[2]), 1, "gate").exists()
            assert kept["paired_below"] == names[0] and not gated, "its gate stays at the tip"
            after = after[:-1]
        after += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
        assert after[-1]["next"] == "done", after[-1]
        assert gone not in after[-1]["landed"], after[-1]
    assert not [r for r in after if isinstance(r.get("with"), dict)], "no with after the way out"
