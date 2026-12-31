"""The patch round (456 R9–R16, R21): another build round on a change at `stage: test`, opened only
by the person's yes, gated on its own paths, reviewed only when due, and ended by a done or a stop
record, the decision and the stage left as they were."""

from __future__ import annotations

import hashlib
import json
import re
import uuid
from pathlib import Path

import in_process
import pytest
import test_evidence_record as evidence_tests
import train_helpers as trains
from factory_helpers import (
    NAME,
    RECONSIDERED,
    _change,
    _escalated,
    _gate_config,
    _git,
    _on_base,
    _on_main,
    _run,
    factory,
    needs_uv,
)

# A patch round is the person's (R10): this suite may run inside a builder's own session.
pytestmark = pytest.mark.usefixtures("as_the_person")
ROOT = Path(__file__).resolve().parents[1]
CHANGED = "- [x] D1 (code round 1, default): Page at 50? → decided: 100\n"
LEDGER = "# Decisions\n\n" + CHANGED
WORDS = "- [x] R1 (person, patch): name the flag keep_drafts\n"


def _ready(tmp_path: Path, ledger: str = LEDGER, check: str = "true", extra: str = "") -> Path:
    """Change 008 at `stage: test`, READY, its ledger `ledger`, a gate on the base branch."""
    root = _change(tmp_path, 2, "test")
    _gate_config(root, check, extra)
    folder = _folder(root)
    (folder / "decision.md").write_text("DECISION: READY\n\nIt does.\n", encoding="utf-8")
    (folder / "decisions.md").write_text(ledger, encoding="utf-8")
    return root


def _folder(root: Path) -> Path:
    return root / ".sdlc" / "work" / NAME


def _start(root: Path, capsys, model: str | None = None) -> tuple[int, dict]:
    return _run(capsys, factory.cmd_start, root, "008", "build", model)


def _patch(root: Path, capsys, words: str | None = None) -> tuple[int, dict]:
    return _run(capsys, factory.patch_round.cmd_patch, root, "008", words)


def _verdicts(root: Path, capsys, record: bool = False) -> dict:
    return _run(capsys, factory.patch_round.cmd_patch_verdicts, root, "008", record)[1]


def _files(folder: Path) -> dict[str, bytes]:
    return {p.relative_to(folder).as_posix(): p.read_bytes() for p in folder.rglob("*")
            if p.is_file()}  # fmt: skip


def _src(root: Path) -> None:
    """The round's builder writes `src/a.py`, so the round has code to read (651 R7)."""
    (root / "src").mkdir(exist_ok=True)
    (root / "src" / "a.py").write_text("NAME = 'keep_drafts'\n", encoding="utf-8")


def _report(root: Path, k: int, *built: str) -> Path:
    """Patch round `k`'s builder report: a `- BUILT:` line for each of `built`, else for each
    answer its ask names, as a report must hold to go on (660 R5)."""
    path = factory.patch_path(_folder(root), k, "report")
    path.parent.mkdir(parents=True, exist_ok=True)
    ask = factory.read_patch_ask(_folder(root), k) or {"answers": []}
    lines = "".join(f"- BUILT: {d}: built\n" for d in built or ask["answers"])
    path.write_text(f"Patched.\n{lines}\n## Evidence\n\n$ ./check.sh\n", encoding="utf-8")
    return path


@pytest.fixture
def no_evidence_check(monkeypatch):
    """The evidence judge, which reads a session's own stream, stood in for: every reply holds."""
    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])


# ---------------------------------------------------------------- R9: what start offers


def test_start_offers_a_patch_round_where_the_build_is_behind_an_answer(
    tmp_path, capsys, monkeypatch
) -> None:
    """R9: at `stage: test` a READY always gets `patch`, never `restart`: with an answer the build
    doesn't follow, its question offers `yes, <words>` beside `yes`; with nothing to build, only
    `yes, <words>`. An ESCALATE whose only reason is answers to build gets it too; a change a
    train put back gets it at `stage: shipped`; `--model fable` is refused on one."""
    root = _ready(tmp_path)
    code, out = _start(root, capsys)
    patch = out["patch"]
    assert code == 0 and "restart" not in out, out
    assert [u["id"] for u in patch["answers"]] == ["D1"] and patch["answers"][0]["answer"] == "100"
    assert (patch["round"], patch["running"], patch["words_required"]) == (1, False, False)
    assert out["details"].startswith(f"Patch {NAME} in patch round 1: the builder, resumed, ")
    assert out["question"].endswith("(yes / yes, <words> / show the details / no)"), out
    assert "patch round 1" in out["question"] and "the answers D1" in out["question"], "499 R4"
    assert "D1 (code round 1): Page at 50? → 100" in out["preview"], out["preview"]

    (_folder(root) / "decisions.md").write_text("# Decisions\n", encoding="utf-8")
    code, out = _start(root, capsys)
    assert out["patch"]["words_required"]
    assert out["question"].endswith("(yes, <words> / show the details / no)"), out["question"]

    code, out = _start(root, capsys, "fable")
    assert code == 1 and any("Fable starts only with a new session" in r
                             for r in out["refusals"]), out  # fmt: skip

    (_folder(root) / "decisions.md").write_text(LEDGER, encoding="utf-8")
    (_folder(root) / "decision.md").write_text("DECISION: ESCALATE\n\nD1 is unbuilt.\n", "utf-8")
    code, out = _start(root, capsys)
    assert code == 0 and out["patch"]["answers"] and "restart" not in out, out

    intent = _folder(root) / "intent.md"
    intent.write_text(re.sub(r"(?m)^stage: test$", "stage: shipped", intent.read_text()), "utf-8")
    monkeypatch.setattr(factory.patch_round, "_unlanded_shipped", lambda root, folder: True)
    code, out = _start(root, capsys)
    assert code == 0 and out["patch"] is not None, out
    monkeypatch.setattr(factory.patch_round, "_unlanded_shipped", lambda root, folder: False)
    code, out = _start(root, capsys)
    assert code == 1 and any("nothing to patch" in r for r in out["refusals"]), out


def test_fresh_holds_a_change_a_patch_round_takes(tmp_path, capsys, monkeypatch) -> None:
    """R9, R24: the build skill runs `fresh` after `start`, so a change `start` offers a patch round
    is `held` there, its branch left where it was, as a run stopped part way is; a READY with no
    offer (a change a train put back that has landed) is still refused."""
    root = _ready(tmp_path)
    head = _git(root, "rev-parse", "HEAD")
    code, out = _run(capsys, factory.cmd_fresh, root, "008")
    assert code == 0 and out["state"] == "held" and "patch round" in out["reason"], out
    assert _git(root, "rev-parse", "HEAD") == head
    intent = _folder(root) / "intent.md"
    intent.write_text(re.sub(r"(?m)^stage: test$", "stage: shipped", intent.read_text()), "utf-8")
    monkeypatch.setattr(factory.patch_round, "_unlanded_shipped", lambda root, folder: True)
    code, out = _run(capsys, factory.cmd_fresh, root, "008")
    assert code == 0 and out["state"] == "held", out
    monkeypatch.setattr(factory.patch_round, "_unlanded_shipped", lambda root, folder: False)
    code, out = _run(capsys, factory.cmd_fresh, root, "008")
    assert code == 1, out


def test_start_keeps_restart_for_an_escalate_with_nothing_to_patch(tmp_path, capsys) -> None:
    """R9: an ESCALATE gets `restart`, as before, when it has nothing to build, when anything is
    open (a pending or assumed line), or when it has a `## Reconsider the approach` section."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root, decision="DECISION: ESCALATE\n\nIt kept failing.\n")
    code, out = _start(root, capsys)
    assert code == 0 and out["restart"] and out["patch"] is None, out
    (folder / "decisions.md").write_text(LEDGER + "- [ ] D2 (code round 1, default): Log?\n")
    code, out = _start(root, capsys)
    assert out["restart"] and out["patch"] is None, "an assumed line is open"
    (folder / "decisions.md").write_text(LEDGER, encoding="utf-8")
    code, out = _start(root, capsys)
    assert out["patch"] and "restart" not in out, "answers alone: a patch"
    (folder / "decision.md").write_text(RECONSIDERED, encoding="utf-8")
    code, out = _start(root, capsys)
    assert out["restart"] and out["patch"] is None, "a reconsider is a restart's"


# ---------------------------------------------------------------- R10: the ask record


def test_patch_records_what_the_round_is_sent_and_nothing_else(
    tmp_path, capsys, monkeypatch
) -> None:
    """R10: `patch` writes `build/patch-<k>.ask.md` alone, vouched: each unbuilt answer, each kept
    landing line, the person's words, the worktree's tree as the round opens (which the round's
    diff is read against) and each untracked path outside the folder. Refused, writing nothing,
    in an agent's session, with words that aren't a ticked `(person, patch)` line, without words
    when there is nothing to build, while a round runs, and where `start` offers none. Under
    autopilot it is `test_autopilot.py::test_autopilot_never_runs_a_patch_round`'s (502 R18)."""
    root = _ready(tmp_path, LEDGER + WORDS)
    folder = _folder(root)
    kept = folder / "reviews" / "land-1"
    kept.mkdir(parents=True)
    (kept / "behaviour.md").write_text("VERDICT: CHANGES\n- CHANGE: a.py:1: say more\n", "utf-8")
    (kept / "verified.md").write_text("- KEPT: behaviour: a.py:1: say more\n", encoding="utf-8")
    (root / "stray.txt").write_text("there before\n", encoding="utf-8")
    before = _files(folder)

    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "s-1")
    code, out = _patch(root, capsys, "R1")
    assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out
    monkeypatch.delenv(factory.AGENT_SESSION_ENV)
    code, out = _patch(root, capsys, "R9")
    assert code == 1 and "R9 isn't" in out["refusals"][0], out
    assert _files(folder) == before, "every refusal writes nothing"

    code, out = _patch(root, capsys, "R1")
    assert code == 0 and out["round"] == 1, out
    ask = factory.patch_path(folder, 1, "ask")
    assert set(_files(folder)) - set(before) == {"build/patch-1.ask.md"}
    lines = ask.read_text(encoding="utf-8").splitlines()
    base = next(x.split(": ", 1)[1] for x in lines if x.startswith("BASE-TREE: "))
    assert lines == [
        "ANSWER: D1",
        "KEPT: land-1: behaviour: a.py:1: say more",
        "DIRECTION: R1",
        f"BASE-TREE: {base}",
        "UNTRACKED: stray.txt",
    ], lines
    assert factory.vouched(root, folder, ask)
    assert factory.patch_round._patch_diff(root, base)[1] == [], "the tree as the round opened"
    (root / "src").mkdir()
    (root / "src" / "a.py").write_text("a = 1\n", encoding="utf-8")
    assert factory.patch_round._patch_diff(root, base)[1] == ["src/a.py"], (
        "a new file is the round's path"
    )
    assert _git(root, "status", "--porcelain", "--", ".git") == "", "the real index untouched"
    assert factory.read_patch_ask(folder, 1)["base"] == base
    # The round's opening tree is one line, exactly: two (or none) make the record unreadable.
    text = ask.read_text(encoding="utf-8")
    for bad in (text + f"BASE-TREE: {'c' * 40}\n", text.replace(f"BASE-TREE: {base}\n", "")):
        ask.write_text(bad, encoding="utf-8", newline="\n")
        assert factory.read_patch_ask(folder, 1) is None, bad
    ask.write_text(text, encoding="utf-8", newline="\n")

    code, out = _patch(root, capsys, "R1")
    assert code == 1 and "is running" in out["refusals"][0], out

    other = _ready(tmp_path / "bare", "# Decisions\n")
    code, out = _patch(other, capsys)
    assert code == 1 and "nothing to build" in out["refusals"][0], out
    (_folder(other) / "decision.md").write_text(RECONSIDERED, encoding="utf-8")
    code, out = _patch(other, capsys)
    assert code == 1 and out["refusals"], "no patch where start offers none"


# ---------------------------------------------------------------- R11: the tasks


def test_patch_tasks_run_only_in_turn(tmp_path, capsys) -> None:
    """R11: each patch task runs only at the step `patch-verdicts` names, the builder's prompt
    naming each answer with its words and the direction's words, and asking for a `BUILT` line;
    their purposes are the existing ones. A kept line in the prompt is the `patch` case's in
    `test_prompts.py`, and that each is refused under autopilot
    `test_autopilot.py::test_autopilot_never_runs_a_patch_round`'s (502 R18)."""
    root = _ready(tmp_path, LEDGER + WORDS)
    folder = _folder(root)
    assert _patch(root, capsys, "R1")[0] == 0
    planned = factory._task(root, folder, {"round": None}, "patch", "builder", None)
    assert not isinstance(planned, str), planned
    prompt, target, append = planned
    assert target == factory.patch_path(folder, 1, "report") and append is False
    assert "\nD1: Page at 50? → 100\n" in prompt, prompt
    assert "R1: name the flag keep_drafts" in prompt and "- BUILT: D<n>" in prompt, prompt
    for task, role in (("patch-fix", "builder"), ("patch-review", "code"),
                       ("patch-mend", "builder")):  # fmt: skip
        told = factory._task(root, folder, {"round": None}, task, role, None)
        assert isinstance(told, str) and "patch-verdicts says 'build'" in told, told
    purposes = {t: factory.purpose_of(t, "builder", None, 1, None, []) for t in factory.PATCH_TASKS}
    assert purposes == {"patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework",
                        "patch-mend": "mend", "patch-arbitrate": "rework"}  # fmt: skip
    assert set(purposes.values()) <= set(factory.run_records.PURPOSES)


# ---------------------------------------------------------------- R12: the gate


def test_the_patch_gate_runs_round_check_on_its_own_paths(tmp_path, capsys) -> None:
    """R12: `gate --patch` runs the base branch's `round_check`, told in `SDLC_CHANGED` the paths
    that differ from the round's `BASE-TREE` (never the change's folder, never a path the change
    touched before the round), each attempt in `build/patch-<k>.gate.md`, vouched."""
    root = _ready(tmp_path, extra='round_check = "echo CHANGED=$SDLC_CHANGED"\n')
    (root / "before.py").write_text("x = 0\n", encoding="utf-8")
    assert _patch(root, capsys)[0] == 0
    (root / "after.py").write_text("x = 1\n", encoding="utf-8")
    _report(root, 1, "D1")
    code, out = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    assert (code, out["verdict"], out["scope"], out["patch"]) == (0, "PASS", "round", 1), out
    record = factory.patch_path(_folder(root), 1, "gate")
    assert out["to"].endswith("build/patch-1.gate.md") and factory.vouched(root, _folder(root),
                                                                           record)  # fmt: skip
    text = record.read_text(encoding="utf-8")
    assert "CHANGED=after.py" in text and "before.py" not in text, text
    assert text.startswith("GATE: PASS\n") and "Scope: round" in text
    # 484 R1: a patch attempt records its tree, and a round-scope one its changed paths' digest.
    [attempt] = factory.read_gate_file(record)["attempts"]
    moved = factory._git_z(root, "diff-tree", "-r", "--name-only", "-z", attempt["worktree"],
                           factory.worktree_tree(root))  # fmt: skip
    assert moved and all(p.startswith(".sdlc/work/") for p in moved), moved  # its record alone
    assert attempt["changed"] == hashlib.sha256(b"after.py").hexdigest(), attempt
    code, out = _run(capsys, factory.cmd_gate, root, "008", True, False, True)
    assert code == 1 and "never with --land" in out["refusals"][0]


def test_a_patch_gate_never_runs_land_remote(tmp_path, capsys) -> None:
    """572 R6: a patch round's gate runs `round_check` (or `check`), never the base branch's
    `land_remote`, whose place is a landing's full gate alone."""
    ran = tmp_path / "remote-ran"
    for extra in ('round_check = "echo round-ran"\n', ""):
        root = _ready(tmp_path / str(len(extra)),
                      extra=f'{extra}land_remote = "touch {ran.as_posix()}"\n')  # fmt: skip
        assert _patch(root, capsys)[0] == 0
        (root / "after.py").write_text("x = 1\n", encoding="utf-8")
        _report(root, 1, "D1")
        code, out = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
        assert code == 0 and out["verdict"] == "PASS" and "remote" not in out, out
        assert not ran.exists(), "land_remote ran in a patch round"


def test_a_patch_gate_may_run_round_remote(tmp_path, capsys) -> None:
    """Nit 2026-12-26-33 (596 R23): a patch round's gate on the base branch's `round_check` runs
    its `round_remote` first, as a build round's gate does (571), the remote's answer standing for
    the round check; one on `check`, with no `round_check` to stand in for, never runs it."""
    for extra, scope in (('round_check = "echo round-ran"\n', "round"), ("", "full")):
        ran = tmp_path / f"remote-ran-{scope}"
        root = _ready(tmp_path / scope, extra=f'{extra}round_remote = "touch {ran.as_posix()}"\n')
        assert _patch(root, capsys)[0] == 0
        (root / "after.py").write_text("x = 1\n", encoding="utf-8")
        _report(root, 1, "D1")
        code, out = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
        assert (code, out["verdict"], out["scope"]) == (0, "PASS", scope), out
        assert ran.exists() is (scope == "round"), (scope, out)
        if scope == "round":
            text = factory.patch_path(_folder(root), 1, "gate").read_text(encoding="utf-8")
            assert "round-ran" not in text, "the remote's answer stood for the round check"


def test_a_patch_gate_runs_after_a_green_check(tmp_path, capfd, no_evidence_check) -> None:
    """559 R14: a green `check` on the same tree stands for no patch round's gate: `verdicts` asks
    for it, the snapshot of the build round takes nothing, and `gate --patch` runs its command."""
    ran = tmp_path / "ran"
    root = _ready(tmp_path, check=f'echo ran >> "{ran.as_posix()}"')
    assert _patch(root, capfd)[0] == 0
    _report(root, 1, "D1")
    assert factory.cmd_check(root, "008") == 0
    capfd.readouterr()
    code, out = _run(capfd, factory.cmd_snapshot, root, "008", 1)
    assert code == 0 and out["gate"]["taken"] is False, out
    assert _verdicts(root, capfd)["next"] == "gate"
    assert _run(capfd, factory.cmd_gate, root, "008", False, False, True)[0] == 0
    assert ran.read_text(encoding="utf-8").splitlines() == ["ran", "ran"]
    [attempt] = factory.read_gate_file(factory.patch_path(_folder(root), 1, "gate"))["attempts"]
    assert attempt["source"] is None and attempt["exit"] == "0", attempt


# ---------------------------------------------------------------- R13: when it is reviewed


def test_a_review_is_due_on_a_sensitive_path_or_past_the_base_branchs_size(tmp_path) -> None:
    """R13: due on a path the base branch's `[review] sensitive` names, past the base branch's
    `[patch] review_lines` (a binary file counting as past), and always at 0; the change's own
    `factory.toml` raising the limit changes nothing."""
    root = _ready(tmp_path, extra='[review]\nsensitive = ["src/secret/"]\n')
    _on_main(root, "[patch]\nreview_lines = 5\n")
    (root / ".sdlc" / "factory.toml").write_text("[patch]\nreview_lines = 999\n", "utf-8")
    cfg, warnings = factory.load_config(root)
    assert cfg["patch"]["review_lines"] == 5, "the base branch's, never the change's"
    assert any("patch is read from the base branch's" in w for w in warnings), warnings
    due = factory.patch_round.patch_review_due
    assert due(root, cfg, ["src/secret/k.py"], 1)[0] is True
    assert due(root, cfg, ["src/a.py"], 5) == (False, "it changes 5 lines and no sensitive path")
    assert due(root, cfg, ["src/a.py"], 6)[0] is True
    assert due(root, cfg, ["img.png"], None)[0] is True, "a binary file counts as past"
    assert due(root, {"patch": {"review_lines": 0}}, ["src/a.py"], 1)[0] is True

    base = factory.worktree_tree(root)
    (root / "src").mkdir()
    (root / "src" / "a.py").write_text("a\nb\nc\n", encoding="utf-8")
    (root / "img.png").write_bytes(b"\x89PNG\0\0\1")
    now = factory.worktree_tree(root)
    assert factory.patch_round.patch_lines(root, base, now) is None, "the binary file"
    (root / "img.png").unlink()
    assert factory.patch_round.patch_lines(root, base, factory.worktree_tree(root)) == 3


# ---------------------------------------------------------------- R14: the steps


def test_patch_verdicts_walks_a_round_to_done_and_to_each_stop(
    tmp_path, capsys, monkeypatch, no_evidence_check
) -> None:
    """R14: `build`, `gate`, then `done` on a small diff, recorded with a snapshot and a done
    record, vouched; and each stop: a third red gate, a review that asked for changes, a reply
    still unread after its mend, an agent's edit of decisions.md, an unvouched record."""
    root = _ready(tmp_path)
    folder = _folder(root)
    assert _verdicts(root, capsys)["next"] == "stop", "no round open"
    assert _patch(root, capsys)[0] == 0
    assert _verdicts(root, capsys)["next"] == "build"
    _report(root, 1, "D1")
    assert _verdicts(root, capsys)["next"] == "gate"
    assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
    out = _verdicts(root, capsys, record=True)
    assert (out["next"], out["recorded"], out["review"]["due"]) == ("done", True, False), out
    assert factory.patch_state(root, folder) == {"round": 1, "state": "done", "why": None}
    done = factory.patch_path(folder, 1, "done")
    assert done.read_text(encoding="utf-8").startswith("DONE\nREVIEWED: no\nDONE-TREE: ")
    assert factory.vouched(root, folder, factory.patch_path(folder, 1, "snapshot"))

    # A third red gate.
    red = _ready(tmp_path / "red", check="false")
    assert _patch(red, capsys)[0] == 0
    _report(red, 1, "D1")
    steps = []
    for _ in range(6):
        out = _verdicts(red, capsys)
        steps.append(out["next"])
        if out["next"] == "gate":
            _run(capsys, factory.cmd_gate, red, "008", False, False, True)
        elif out["next"] == "fix":
            with factory.patch_path(_folder(red), 1, "fixes").open("a") as f:
                f.write("fix\n")
        else:
            break
    assert steps == ["gate", "fix", "gate", "fix", "gate", "stop"], steps
    assert out["why"] == "the gate was red 3 times"
    assert _verdicts(red, capsys, record=True)["recorded"]
    assert factory.patch_state(red, _folder(red))["why"] == "the gate was red 3 times"

    # A review due and asking for a change; one reply unread after its mend.
    for name, reply, why in (
        ("asks", "VERDICT: CHANGES\n- CHANGE: a.py:1: say more\n", "the review asked for 1"),
        ("unread", "I looked.\n", "the code reply still won't read after its mend"),
    ):
        one = _ready(tmp_path / name)
        _on_main(one, "[patch]\nreview_lines = 0\n")
        assert _patch(one, capsys)[0] == 0
        _src(one)
        _report(one, 1, "D1")
        _run(capsys, factory.cmd_gate, one, "008", False, False, True)
        out = _verdicts(one, capsys)
        assert out["next"] == "review" and out["missing"] == ["code"], "D1 is code's (651)"
        _replied(one, out["missing"])
        _replied(one, ["code"], reply)
        out = _verdicts(one, capsys)
        if name == "unread":
            assert (out["next"], out["mend"]) == ("mend", ["code"]), out
            (_folder(one) / factory.run_records.MENDED).parent.mkdir(exist_ok=True)
            with (_folder(one) / factory.run_records.MENDED).open("a") as f:
                f.write("code patch-1\n")
            out = _verdicts(one, capsys)
        assert out["next"] == "stop" and out["why"].startswith(why), out
    kept = factory.patch_round.patch_kept(one, _folder(one), factory.patch_asks(one, _folder(one)))
    assert kept == [], "an unread reply asks for nothing"

    # An agent's edit, and an unvouched gate record.
    edited = _ready(tmp_path / "edited")
    assert _patch(edited, capsys)[0] == 0
    _report(edited, 1, "D1")
    monkeypatch.setattr(factory, "edit_problems", lambda r, f: ["runs/edited.md: decisions.md"])
    assert _verdicts(edited, capsys)["why"] == "runs/edited.md: decisions.md"
    monkeypatch.undo()
    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
    factory.patch_path(_folder(edited), 1, "gate").write_text("GATE: PASS\n", encoding="utf-8")
    assert "isn't a record the script wrote" in _verdicts(edited, capsys)["why"]


def test_every_done_patch_round_records_its_tree(
    tmp_path, capsys, monkeypatch, no_evidence_check
) -> None:
    """789 R1: a person's round ends `done` with `DONE-TREE:` naming the worktree's tree as it
    ended, as a train's round does, so the landing reads what it left; where git can't write the
    tree, the `done` is refused and nothing written, never an unreadable `DONE-TREE:` line."""
    root = _ready(tmp_path)
    folder = _folder(root)
    assert _patch(root, capsys)[0] == 0
    _src(root)
    _report(root, 1, "D1")
    assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
    ended = {"round": 1, "next": "done", "review": {"due": False}}
    with monkeypatch.context() as m:
        m.setattr(factory, "worktree_tree", lambda root: None)
        assert factory.patch_round._record_patch_end(root, folder, ended), "refused"
    for record in ("done", "snapshot"):
        assert not factory.patch_path(folder, 1, record).exists(), record
    tree = factory.worktree_tree(root)
    out = _verdicts(root, capsys, record=True)
    assert (out["next"], out["recorded"]) == ("done", True), out
    done = factory.patch_path(folder, 1, "done").read_text(encoding="utf-8")
    assert done == f"DONE\nREVIEWED: no\nDONE-TREE: {tree}\n", done
    assert factory.patch_round.done_record(root, folder, 1)["tree"] == tree


def test_a_stopped_round_records_its_tree_when_git_can_write_it(
    tmp_path, capsys, monkeypatch
) -> None:
    """789 R2: a stopped round's stop record names the worktree's tree as it stopped,
    `STOP-TREE:`, vouched with it; where git can't write the tree, the stop is still recorded,
    vouched, without the line."""
    root = _ready(tmp_path)
    folder = _folder(root)
    assert _patch(root, capsys)[0] == 0
    _src(root)
    tree = factory.worktree_tree(root)
    ended = {"round": 1, "next": "stop", "why": "red"}
    assert factory.patch_round._record_patch_end(root, folder, ended) is None
    stop = factory.patch_path(folder, 1, "stop")
    assert stop.read_text(encoding="utf-8") == f"STOP\nWHY: red\nSTOP-TREE: {tree}\n"
    assert factory.vouched(root, folder, stop)
    assert _patch(root, capsys)[1]["round"] == 2
    monkeypatch.setattr(factory, "worktree_tree", lambda root: None)
    assert factory.patch_round._record_patch_end(root, folder, {**ended, "round": 2}) is None
    stop = factory.patch_path(folder, 2, "stop")
    assert stop.read_text(encoding="utf-8") == "STOP\nWHY: red\n"
    assert factory.vouched(root, folder, stop)


def test_a_persons_round_reviews_again_only_after_an_edit(
    tmp_path, capsys, no_evidence_check
) -> None:
    """733: in a person's patch round each reviewer's reply counts for the build it read, as a
    train round's does: with no edit the round is done and no review is asked twice; an edit after
    a passing review asks for that review again on the new code, once the gate passes on it."""
    root = _ready(tmp_path)
    _on_main(root, "[patch]\nreview_lines = 0\n")
    assert _patch(root, capsys)[0] == 0
    _src(root)
    _report(root, 1, "D1")
    _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    out = _verdicts(root, capsys)
    assert (out["next"], out["missing"]) == ("review", ["code"]), out
    _replied(root, ["code"])
    assert _verdicts(root, capsys)["next"] == "done", "no review asked twice"
    (root / "src" / "a.py").write_text("NAME = 'keep_old_drafts'\n", encoding="utf-8")
    assert _verdicts(root, capsys)["next"] == "gate"
    _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    out = _verdicts(root, capsys)
    assert (out["next"], out["missing"]) == ("review", ["code"]), out
    _replied(root, ["code"])
    assert _verdicts(root, capsys)["next"] == "done"


def _replied(root: Path, roles: list[str], text: str = "VERDICT: PASS\n") -> None:
    """Each of `roles` replied `text` in the running patch round, for the build as it stands, as
    `cmd_agent` writes and records a reply (`record_review_build()`, 733)."""
    folder = _folder(root)
    read = factory.patch_round.review_build(root, folder)
    assert read is not None, "a running round reads its build"
    where = factory.patch_path(folder, read[0], "reviews")
    where.mkdir(parents=True, exist_ok=True)
    for role in roles:
        (where / f"{role}.md").write_text(text, encoding="utf-8")
        reply = where / f"{role}.md"
        assert factory.patch_round.record_review_build(root, folder, reply, read) is None


def test_a_stopped_reviews_changes_are_offered_as_the_next_rounds_kept(
    tmp_path, capsys, no_evidence_check
) -> None:
    """R9, R14: a patch round stopped on a review's changes offers them to the next as kept lines,
    `patch-<k>: <role>: <change>`, until a round's ask names them."""
    root = _ready(tmp_path)
    _on_main(root, "[patch]\nreview_lines = 0\n")
    assert _patch(root, capsys)[0] == 0
    _src(root)
    _report(root, 1, "D1")
    _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    _replied(root, ["code"], "VERDICT: CHANGES\n- CHANGE: a.py:1: say more\n")
    assert _verdicts(root, capsys, record=True)["next"] == "stop"
    code, out = _start(root, capsys)
    assert out["patch"]["kept"] == ["patch-1: code: a.py:1: say more"], out["patch"]
    assert out["patch"]["round"] == 2
    assert _patch(root, capsys)[0] == 0
    ask = factory.read_patch_ask(_folder(root), 2)
    assert ask["kept"] == [{"round": "patch-1", "role": "code", "change": "a.py:1: say more"}]


def _stop_on_a_red_gate(root: Path, capsys, k: int) -> None:
    """Patch round `k`, just opened, through its builder's report and three red gates to its stop
    record; the base branch's gate passes again after."""
    _gate_config(root, "false")
    _report(root, k)
    for _ in range(8):
        out = _verdicts(root, capsys, record=True)
        if out["next"] == "gate":
            _run(capsys, factory.cmd_gate, root, "008", False, False, True)
        elif out["next"] == "fix":
            with factory.patch_path(_folder(root), k, "fixes").open("a") as f:
                f.write("fix\n")
        else:
            break
    assert (out["next"], out["recorded"]) == ("stop", True), out
    _gate_config(root, "true")


def _to_done(root: Path, capsys, k: int) -> None:
    """Patch round `k`, just opened, through its report and a green gate to its done record."""
    _report(root, k)
    assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
    assert _verdicts(root, capsys, record=True)["next"] == "done"


def test_a_patch_rounds_done_prints_what_landing_now_weighs(
    tmp_path, capsys, monkeypatch, terms, no_evidence_check
) -> None:
    """614 R14: `patch-verdicts --record` prints `landing` (`landing_facts()`) as it records `done`
    on a person's round; a reading that records nothing, and a train round's done record, print
    none."""
    facts = {"others": [], "gate_seconds": None, "machine": {"load": None, "stalled": None,
                                                              "queue": 0}}  # fmt: skip
    monkeypatch.setattr(factory, "landing_facts", lambda root, folder: facts)
    root = _ready(tmp_path)
    assert _patch(root, capsys)[0] == 0
    _report(root, 1)
    assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
    assert "landing" not in _verdicts(root, capsys), "no record, no facts"
    out = _verdicts(root, capsys, record=True)
    assert (out["next"], out["recorded"], out["landing"]) == ("done", True, facts), out

    other = tmp_path / "train"
    other.mkdir()
    root = _ready(other)
    _train_round(root, capsys)
    v = _verdicts(root, capsys)
    _reviewed(root, capsys, v["missing"])
    out = _verdicts(root, capsys, record=True)
    assert (out["next"], out["recorded"], out["train"]) == ("done", True, True), out
    assert "landing" not in out, out


def test_a_kept_line_is_offered_until_a_done_round_names_it(
    tmp_path, capsys, no_evidence_check
) -> None:
    """519 R4: a landing's kept line whose patch round stopped on a red gate is offered to the next
    round, which writes it in its ask record; once that one is done, neither `start` nor the
    landing's signals name it. While a round runs, `start` still lists what it builds."""
    root = _ready(tmp_path)
    folder = _folder(root)
    kept = folder / "reviews" / "land-1"
    kept.mkdir(parents=True)
    (kept / "behaviour.md").write_text("VERDICT: CHANGES\n- CHANGE: a.py:1: say more\n", "utf-8")
    (kept / "verified.md").write_text("- KEPT: behaviour: a.py:1: say more\n", encoding="utf-8")
    line = "land-1: behaviour: a.py:1: say more"
    signal = "the landing review kept 1 change(s) in land-1"
    assert _patch(root, capsys)[1]["kept"] == [line]
    assert _start(root, capsys)[1]["patch"]["kept"] == [line], "while it runs"
    _stop_on_a_red_gate(root, capsys, 1)
    assert _start(root, capsys)[1]["patch"]["kept"] == [line], "after it stopped"
    assert _patch(root, capsys)[1]["round"] == 2
    ask = factory.patch_path(folder, 2, "ask").read_text(encoding="utf-8")
    assert f"KEPT: {line}\n" in ask, ask
    assert any(signal in s for s in factory.landing.unbuilt_signals(root, folder)), "not done yet"
    _to_done(root, capsys, 2)
    assert not any(signal in s for s in factory.landing.unbuilt_signals(root, folder))
    assert _start(root, capsys)[1]["patch"]["kept"] == [], "a done round built it"


def test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them(
    tmp_path, capsys, no_evidence_check
) -> None:
    """519 R4: the changes a stopped patch round's review asked for are offered again when the
    round sent to build them stopped too, on a red gate that leaves no review of its own or on its
    own review's changes, offered beside them; once a round that names them is done, no more."""
    root = _ready(tmp_path)
    folder = _folder(root)

    def asked_for(k: int, change: str) -> None:
        where = factory.patch_path(folder, k, "reviews")
        where.mkdir(parents=True)
        (where / "code.md").write_text(f"VERDICT: CHANGES\n- CHANGE: {change}\n", "utf-8")
        ended = {"round": k, "next": "stop", "why": "the review asked for 1 change(s)"}
        assert factory.patch_round._record_patch_end(root, folder, ended) is None

    assert _patch(root, capsys)[0] == 0
    asked_for(1, "a.py:1: say more")
    line, other = "patch-1: code: a.py:1: say more", "patch-3: code: b.py:2: say why"
    assert _patch(root, capsys)[1]["kept"] == [line]
    _stop_on_a_red_gate(root, capsys, 2)
    assert _start(root, capsys)[1]["patch"]["kept"] == [line]
    assert _patch(root, capsys)[1]["kept"] == [line]
    asked_for(3, "b.py:2: say why")
    assert _patch(root, capsys)[1]["kept"] == [other, line], "both rounds' own review changes"
    ask = factory.patch_path(folder, 4, "ask").read_text(encoding="utf-8")
    assert f"KEPT: {other}\nKEPT: {line}\n" in ask, ask
    _to_done(root, capsys, 4)
    assert _start(root, capsys)[1]["patch"]["kept"] == []


@pytest.mark.portable
def test_every_patch_step_has_a_readme_row() -> None:
    """R14: the factory README's patch table has one row for each of `PATCH_STEPS`, and no other."""
    text = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    table = text.split("<!-- patch steps -->", 2)
    assert len(table) == 3, "the README marks its patch table"
    rows = re.findall(r"^\| `([a-z]+)` \|", table[1], re.M)
    assert rows == list(factory.PATCH_STEPS), rows


# ---------------------------------------------------------------- 642: citations stop nothing


def _patch_report(root: Path, text: str, calls: list[dict]) -> Path:
    """Patch round 1's builder report, `text`, with a vouched record of `calls`."""
    path = factory.patch_path(_folder(root), 1, "report")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("- BUILT: D1: built\n" + text, encoding="utf-8", newline="\n")
    factory.evidence.write_evidence_record(root, _folder(root), path, "s-1", "patch", calls)
    return path


@pytest.mark.parametrize("cause", sorted(evidence_tests.FORMER_CAUSES))
def test_a_patch_report_is_never_stopped_for_its_citations(tmp_path, capsys, cause) -> None:
    """642 R2: a patch round's builder report whose record holds a call that started and gave an
    exit goes on to `gate` whatever its `## Evidence` cites, each case a former cause's."""
    root = _ready(tmp_path)
    assert _patch(root, capsys)[0] == 0
    text, calls = evidence_tests._former(cause)
    _patch_report(root, text, calls)
    out = _verdicts(root, capsys)
    assert (out["next"], out["mend"], out["problems"]) == ("gate", [], []), out


def test_a_patch_report_whose_session_ran_nothing_is_mended(tmp_path, capsys) -> None:
    """642 R3: a patch round's builder report whose record holds no call that started and gave an
    exit is a `mend` for the builder, naming `RAN_NOTHING` and the record, its cause
    `no-evidence`."""
    root = _ready(tmp_path)
    assert _patch(root, capsys)[0] == 0
    background = {"command": "./check.sh", "exit": None, "why": "it ran in the background",
                  "output": ""}  # fmt: skip
    _patch_report(root, "Patched.\n\n## Evidence\n\nIt passed.\n", [background])
    out = _verdicts(root, capsys)
    assert (out["next"], out["mend"]) == ("mend", ["builder"]), out
    [problem] = out["problems"]
    assert problem == (
        f"build/patch-1.md: {factory.evidence.RAN_NOTHING}, by its evidence record, "
        "build/patch-1.evidence.md"
    ), problem
    assert factory.mend_causes("builder", out["problems"]) == ["no-evidence"]


# ---------------------------------------------------------------- R15, R16


def test_a_done_patch_builds_only_what_it_says_it_built(
    tmp_path, capsys, no_evidence_check
) -> None:
    """R15: a patch round sent D1 whose report says `BUILT` for D1 builds D1 once it is done, and
    only then; D2, answered after the round opened, stays unbuilt for `ask --answered`, `status`
    and the board alike. A round sent an answer its report doesn't build never reaches done (660
    R5): `test_a_patch_report_without_its_built_lines_never_reaches_done`."""
    root = _ready(tmp_path)
    folder = _folder(root)
    assert _patch(root, capsys)[0] == 0
    answered = "- [x] D2 (test round 1, default): Log it? → decided: no\n"
    (folder / "decisions.md").write_text(LEDGER + answered, encoding="utf-8")
    _report(root, 1, "D1")
    assert [u["id"] for u in factory.unbuilt_answers(root, folder)] == ["D1", "D2"], "running"
    _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    assert _verdicts(root, capsys, record=True)["next"] == "done"
    assert [u["id"] for u in factory.unbuilt_answers(root, folder)] == ["D2"]
    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
    assert [u["id"] for u in out["unbuilt"]] == ["D2"], out
    core = _core()
    ledger_path = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
    assert [u["id"] for u in core.unbuilt(folder, ledger_path)] == ["D2"]
    assert core.patch_reading(folder, ledger_path)["state"] == "done"


def _core():
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "run_records_patch_round", ROOT / "scripts" / "run_records.py"
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_decision_stands(tmp_path, capsys, monkeypatch, no_evidence_check) -> None:
    """R16: a whole patch round, to `done` and to a stop, leaves `decision.md`, `spec.md`, the
    intent's `stage:` and an archived `decision-<n>.md` byte for byte as they were, and starts no
    approver session."""
    started = []
    monkeypatch.setattr(factory, "_claude", lambda argv, root: started.append(argv))
    for name, check in (("done", "true"), ("stop", "false")):
        root = _ready(tmp_path / name, check=check)
        folder = _folder(root)
        (folder / "decision-1.md").write_text("DECISION: ESCALATE\n\nOld.\n", encoding="utf-8")
        kept = {p: (folder / p).read_bytes() for p in ("decision.md", "spec.md", "decision-1.md")}
        stage = re.search(r"(?m)^stage: .*$", (folder / "intent.md").read_text()).group(0)
        assert _patch(root, capsys)[0] == 0
        _report(root, 1, "D1")
        for _ in range(8):
            out = _verdicts(root, capsys, record=True)
            if out["next"] == "gate":
                _run(capsys, factory.cmd_gate, root, "008", False, False, True)
            elif out["next"] == "fix":
                with factory.patch_path(folder, 1, "fixes").open("a") as f:
                    f.write("fix\n")
            else:
                break
        assert out["next"] == name and out["recorded"], out
        assert {p: (folder / p).read_bytes() for p in kept} == kept
        assert re.search(r"(?m)^stage: .*$", (folder / "intent.md").read_text()).group(0) == stage
        assert not (folder / "runs" / "approver.sessions").exists()
    assert started == [], "no session at all, the approver's included"


# ---------------------------------------------------------------- R21: a carried fix


def test_a_carried_fix_is_offered_as_a_patch(tmp_path, capsys, no_evidence_check) -> None:
    """R21: a vouched `runs/land-fix-carried` makes `start` offer a patch round with the fix as its
    direction, its words read from the person's `(person, fix)` line; `patch` writes it as the
    round's `DIRECTION:` and the builder is told its words; once that round is done the landing's
    `unbuilt` signal for it is gone."""
    root = _ready(tmp_path, "# Decisions\n\n- [x] R1 (person, fix): say it louder\n")
    folder = _folder(root)
    assert factory.train._carry_fix(root, folder, {"ask": "R1"}) is None
    code, out = _start(root, capsys)
    assert out["patch"]["carried"] == {"ask": "R1", "words": "say it louder"}, out["patch"]
    assert not out["patch"]["words_required"] and "the carried fix R1" in out["details"]
    signals = factory.landing.unbuilt_signals(root, folder)
    assert any("a fix asked at an earlier landing is carried, R1" in s for s in signals), signals
    assert _patch(root, capsys)[0] == 0
    assert factory.read_patch_ask(folder, 1)["directions"] == ["R1"]
    prompt = factory._task(root, folder, {"round": None}, "patch", "builder", None)[0]
    assert "R1: say it louder" in prompt, prompt
    _report(root, 1)
    _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    assert _verdicts(root, capsys, record=True)["next"] == "done"
    assert not any("carried" in s for s in factory.landing.unbuilt_signals(root, folder))
    code, out = _start(root, capsys)
    assert out["patch"]["carried"] is None, "done with"


# ---------------------------------------------------------------- 581: a round a train opens

TRAIN_ASK = (
    "OPENED-BY: train 2026-12-26T01:00:00Z\nCAUSE: gate\n"
    "GATE: 008-reopen-drafts/build/land-1.gate.md attempt 2\n"
    "TERMS: sensitive: scripts/a.py\nTERMS: cases: case-one\n"
    f"BASE-TREE: {'a' * 40}\nUNTRACKED: notes.txt\n"
)


def test_a_train_round_reads_as_the_train_s(tmp_path) -> None:
    """581 R5: a round whose ask holds `OPENED-BY: train <began>` reads as the train's, its cause,
    red and terms read beside what it builds; a round without the line is the person's. Neither
    reader refuses the train's lines."""
    rr = factory.run_records
    assert rr.patch_opener(TRAIN_ASK) == {"by": "train", "train": "2026-12-26T01:00:00Z"}
    plain = f"ANSWER: D1\nBASE-TREE: {'a' * 40}\n"
    assert rr.patch_opener(plain) == {"by": "person"}
    assert rr.patch_ask_builds(TRAIN_ASK) == {"answers": [], "directions": [], "kept": []}
    folder = tmp_path / NAME
    (folder / "build").mkdir(parents=True)
    (folder / "build" / "patch-1.ask.md").write_text(TRAIN_ASK, encoding="utf-8")
    ask = factory.read_patch_ask(folder, 1)
    assert ask is not None
    assert (ask["opened"], ask["cause"], ask["untracked"]) == (
        "2026-12-26T01:00:00Z", "gate", ["notes.txt"]
    )  # fmt: skip
    assert ask["gate"] == {"file": f"{NAME}/build/land-1.gate.md", "attempt": 2}
    assert ask["terms"] == {"sensitive": {"scripts/a.py"}, "cases": {"case-one"}}
    (folder / "build" / "patch-2.ask.md").write_text(plain, encoding="utf-8")
    assert factory.read_patch_ask(folder, 2)["opened"] is None


BEGAN = "2026-12-26T01:00:00Z"
KEPT_FLAG = ["land-1: code: name the flag"]
NO_TERMS = {"risk": {"sensitive": [], "irreversible": []}, "cases": {"scope": []}}


@pytest.fixture
def terms(monkeypatch) -> dict:
    """The landing's terms as `preflight` reads them, stood in for (581 R13): the test edits the
    dict between a round's open and its end; `keys` stands in for `close_keys_set()`."""
    said = {"pre": json.loads(json.dumps(NO_TERMS)), "keys": []}
    monkeypatch.setattr(factory.landing, "_preflight", lambda folder, tree: (said["pre"], ""))
    monkeypatch.setattr(factory.landing, "close_keys_set", lambda tree: (said["keys"], None))
    return said


def _train_round(root: Path, capsys, cause: str = "review", kept: tuple[str, ...] = ()) -> Path:
    """Change 008's first train round opened (`open_train_round()`), built (`src/a.py` written,
    its report filed) and gated green: its reviewers next."""
    folder = _folder(root)
    need = {"cause": cause, "kept": list(kept)}
    if cause == "gate":
        need["gate"] = {"file": f"{NAME}/build/land-1.gate.md", "attempt": 1}
    out, why = factory.patch_round.open_train_round(root, folder, BEGAN, need)
    assert out is not None and out["round"] == 1, why
    (root / "src").mkdir(exist_ok=True)
    (root / "src" / "a.py").write_text("NAME = 'keep_drafts'\n", encoding="utf-8")
    _report(root, 1)
    v = _verdicts(root, capsys)
    assert (v["next"], v["gate"], v["train"]) == ("check", True, True), v
    code, gated = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    assert code == 0, gated
    return folder


def _reviewed(root: Path, capsys, roles: list[str], asks: dict[str, str] | None = None) -> None:
    """Each of `roles` replied for the build as it stands, each in `asks` asking that change."""
    folder = _folder(root)
    read = factory.patch_round.review_build(root, folder)
    where = factory.patch_path(folder, 1, "reviews")
    where.mkdir(parents=True, exist_ok=True)
    for role in roles:
        said = (asks or {}).get(role)
        text = f"VERDICT: CHANGES\n- CHANGE: {said}\n" if said else "VERDICT: PASS\n"
        (where / f"{role}.md").write_text(text, encoding="utf-8")
        assert (
            factory.patch_round.record_review_build(root, folder, where / f"{role}.md", read)
            is None
        )


def _arbitrated(root: Path, text: str) -> Path:
    """The arbiter's `verified.md` for round 1, as `cmd_agent` writes and records it (581 R8)."""
    folder = _folder(root)
    target = factory.patch_path(folder, 1, "reviews") / factory.run_records.VERIFIED
    target.write_text(text, encoding="utf-8")
    read = factory.patch_round.review_build(root, folder)
    assert factory.patch_round.record_review_build(root, folder, target, read) is None
    return target


def test_a_train_round_s_asks_are_arbitrated(tmp_path, capsys, terms, no_evidence_check) -> None:
    """581 R8: a train round whose reviewer asks for a change goes to its arbiter (`arbitrate`,
    `patch-arbitrate` prompting with the round's diff and each asked line); with nothing kept it
    ends `done`; with a line kept it ends `done` all the same, its done record carrying the line
    as `KEPT: patch-<k>: <role>: <change>`, the next round's direction, which `patch_kept()`
    offers a later round too."""
    root = _ready(tmp_path)
    folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))
    v = _verdicts(root, capsys)
    assert v["next"] == "check" and v["gate"] is False and v["missing"] == ["code", "docs"], v
    _reviewed(root, capsys, v["missing"], {"code": "src/a.py:1: say why"})
    v = _verdicts(root, capsys)
    assert v["next"] == "arbitrate", v
    prompt, target, _ = factory.patch_round._patch_task(root, folder, "patch-arbitrate", "arbiter")
    assert "Arbitrate patch round 1" in prompt and "- C1: code: src/a.py:1: say why" in prompt
    assert target == factory.patch_path(folder, 1, "reviews") / "verified.md"
    _arbitrated(root, "- DROPPED: code: src/a.py:1: say why\n")
    assert _verdicts(root, capsys)["next"] == "done"
    _arbitrated(root, "- KEPT: code: src/a.py:1: say why\n")
    v = _verdicts(root, capsys, record=True)
    assert (v["next"], v["kept"], v["recorded"]) == ("done", ["code: src/a.py:1: say why"], True)
    done = factory.patch_path(folder, 1, "done").read_text(encoding="utf-8").splitlines()
    assert "KEPT: patch-1: code: src/a.py:1: say why" in done, done
    assert any(line.startswith("DONE-TREE: ") for line in done), done
    # Put back with the line unbuilt, the next round is offered it until a done round names it.
    asks = factory.patch_asks(root, folder)
    kept = factory.patch_round.patch_kept(root, folder, asks)
    assert "patch-1: code: src/a.py:1: say why" in kept, kept


def test_a_train_rounds_unreadable_arbiter_reply_is_mended_once(
    tmp_path, capsys, terms, no_evidence_check
) -> None:
    """614 R12: a train round whose `verified.md` won't read names `mend` of the arbiter, its
    problems the file's, and `patch-mend --role arbiter` prompts it with them, aimed at the file;
    a reply that reads after its mend ends the round `done`, and one still unread stops it,
    naming the file."""
    for ending in ("reads", "unread"):
        where = tmp_path / ending
        where.mkdir()
        root = _ready(where)
        folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))
        v = _verdicts(root, capsys)
        _reviewed(root, capsys, v["missing"], {"code": "src/a.py:1: say why"})
        _arbitrated(root, "- KEPT: code: C9: no such change\n")
        v = _verdicts(root, capsys)
        assert (v["next"], v["mend"]) == ("mend", ["arbiter"]), v
        rel = f"reviews/patch-1/{factory.run_records.VERIFIED}"
        assert v["problems"] and all(p.startswith(rel) for p in v["problems"]), v
        prompt, target, _ = factory.patch_round._patch_task(root, folder, "patch-mend", "arbiter")
        assert target == factory.patch_path(folder, 1, "reviews") / factory.run_records.VERIFIED
        assert "couldn't read your answers" in prompt and v["problems"][0] in prompt, prompt
        with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
            f.write("arbiter patch-1\n")
        if ending == "reads":
            _arbitrated(root, "- DROPPED: code: src/a.py:1: say why — not needed\n")
            v = _verdicts(root, capsys, record=True)
            assert (v["next"], v["recorded"]) == ("done", True), v
        else:
            v = _verdicts(root, capsys, record=True)
            assert (v["next"], v["recorded"]) == ("stop", True), v
            assert rel in v["why"], v


def test_a_round_paired_below_is_gated_at_the_tip(
    tmp_path, capsys, terms, no_evidence_check
) -> None:
    """614 R6: the upper round of a pair (`PAIRED-BELOW:`) never names a gate or a fix, even with
    a red check on the base branch and a red attempt on its build; its reviewers are those of an
    unpaired round on the same red and kept line, `code` among them; done, its record says `GATE:
    tip`; its builder is told the change below has its own round beside it, gated at the tip."""
    red = {"file": f"{NAME}/build/land-1.gate.md", "attempt": 1}
    plain = _ready(tmp_path / "plain", check="false")
    out, why = factory.patch_round.open_train_round(
        plain, _folder(plain), BEGAN, {"cause": "gate", "kept": KEPT_FLAG, "gate": red}
    )
    assert out is not None, why
    (plain / "src").mkdir(exist_ok=True)
    (plain / "src" / "a.py").write_text("NAME = 'keep_drafts'\n", encoding="utf-8")
    _report(plain, 1)
    unpaired = _verdicts(plain, capsys)["missing"]
    assert "code" in unpaired, unpaired
    root = _ready(tmp_path / "paired", check="false")
    folder = _folder(root)
    need = {"cause": "gate", "kept": KEPT_FLAG, "paired_below": "007-low", "gate": red}
    out, why = factory.patch_round.open_train_round(root, folder, BEGAN, need)
    assert out is not None, why
    prompt, _, _ = factory.patch_round._patch_task(root, folder, "patch", "builder")
    assert "007-low, below this change in the train, has its own patch round" in prompt, prompt
    assert "gated at the tip of the train" in prompt, prompt
    (root / "src").mkdir(exist_ok=True)
    (root / "src" / "a.py").write_text("NAME = 'keep_drafts'\n", encoding="utf-8")
    _report(root, 1)
    v = _verdicts(root, capsys)
    assert (v["next"], v["gate"]) == ("check", False), v
    assert v["missing"] == unpaired, (v["missing"], unpaired)
    assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] != 0
    v = _verdicts(root, capsys)
    assert (v["next"], v["gate"]) == ("check", False), "a red attempt names no fix"
    _reviewed(root, capsys, v["missing"])
    v = _verdicts(root, capsys, record=True)
    assert (v["next"], v["recorded"]) == ("done", True), v
    done = factory.patch_path(folder, 1, "done").read_text(encoding="utf-8").splitlines()
    assert factory.run_records.PATCH_GATE_TIP in done, done


@pytest.mark.parametrize("opener", ["person", "train"])
def test_a_patch_round_stops_at_its_third_red_gate_whatever_its_fixes_say(
    tmp_path, capsys, terms, no_evidence_check, opener
) -> None:
    """761 (2026-12-31-18): a patch round, a person's or a landing train's, stops at its third red
    gate though `build/patch-<k>.fixes` holds more words than the gate has failures, which would
    otherwise send each failure to another gate run on the same build."""
    root = _ready(tmp_path, check="false")
    folder = _folder(root)
    if opener == "person":
        assert _patch(root, capsys)[0] == 0
        _report(root, 1, "D1")
    else:
        need = {"cause": "review", "kept": KEPT_FLAG}
        out, why = factory.patch_round.open_train_round(root, folder, BEGAN, need)
        assert out is not None, why
        (root / "src").mkdir(exist_ok=True)
        (root / "src" / "a.py").write_text("NAME = 'keep_drafts'\n", encoding="utf-8")
        _report(root, 1)
    factory.patch_path(folder, 1, "fixes").write_text("fix " * 9 + "\n", encoding="utf-8")
    for _ in range(8):
        out = _verdicts(root, capsys)
        if out["next"] not in ("gate", "check"):
            break
        _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    gate = factory.read_gate_file(factory.patch_path(folder, 1, "gate"))
    assert (out["next"], out["why"]) == ("stop", "the gate was red 3 times"), out
    assert len(gate["attempts"]) == 3, gate


def test_a_reply_rewritten_after_its_record_counts_for_nothing(
    tmp_path, capsys, terms, no_evidence_check
) -> None:
    """581 R6, R8: a train round's reply counts only as the script wrote it. A reviewer's reply
    rewritten after its record (a builder turning `CHANGES` into `PASS`) reads as missing, so the
    reviewer is asked again; an arbiter's `verified.md` the script didn't record, or one rewritten
    after it did, is weighed by the arbiter again."""
    root = _ready(tmp_path)
    folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))
    v = _verdicts(root, capsys)
    _reviewed(root, capsys, v["missing"], {"code": "src/a.py:1: say why"})
    assert _verdicts(root, capsys)["next"] == "arbitrate"
    where = factory.patch_path(folder, 1, "reviews")
    (where / "code.md").write_text("VERDICT: PASS\n", encoding="utf-8")
    v = _verdicts(root, capsys)
    assert (v["next"], v["missing"]) == ("check", ["code"]), v
    _reviewed(root, capsys, ["code"], {"code": "src/a.py:1: say why"})
    verified = where / factory.run_records.VERIFIED
    verified.write_text("- DROPPED: code: src/a.py:1: say why\n", encoding="utf-8")
    assert _verdicts(root, capsys)["next"] == "arbitrate", "a verdict the script never recorded"
    _arbitrated(root, "- KEPT: code: src/a.py:1: say why\n")
    v = _verdicts(root, capsys)
    assert (v["next"], v["kept"]) == ("done", ["code: src/a.py:1: say why"]), v
    verified.write_text("- DROPPED: code: src/a.py:1: say why\n", encoding="utf-8")
    assert _verdicts(root, capsys)["next"] == "arbitrate", "a verdict rewritten after its record"


def test_agent_records_a_train_round_s_mend_and_verdict(
    tmp_path, capsys, monkeypatch, terms, no_evidence_check
) -> None:
    """581 R6, R8: `agent` records what it writes in a train round for the build it read: a
    reviewer's mended reply, so the round goes on to its arbiter rather than asking the reviewer
    again, and the arbiter's `verified.md`, so the round ends `done` on it."""
    root = _ready(tmp_path)
    folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))
    v = _verdicts(root, capsys)
    _reviewed(root, capsys, v["missing"])
    where = factory.patch_path(folder, 1, "reviews")
    (where / "code.md").write_text("It looks fine to me.\n", encoding="utf-8")
    read = factory.patch_round.review_build(root, folder)
    assert factory.patch_round.record_review_build(root, folder, where / "code.md", read) is None
    v = _verdicts(root, capsys)
    assert (v["next"], v["mend"]) == ("mend", ["code"]), v
    said = iter(["VERDICT: CHANGES\n- CHANGE: src/a.py:1: say why\n",
                 "- DROPPED: code: src/a.py:1: say why\n"])  # fmt: skip
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [next(said)], None, None, None))
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "reviewer-code.sessions").write_text(f"{uuid.uuid4()}\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-mend", "code", None)
    assert code == 0, out
    v = _verdicts(root, capsys)
    assert v["next"] == "arbitrate", v
    code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-arbitrate", "arbiter", None)
    assert code == 0, out
    v = _verdicts(root, capsys)
    assert (v["next"], v["kept"]) == ("done", []), v


@pytest.mark.parametrize("change", ["sensitive", "close", "cases", "ledger", "raised"])
def test_a_patch_that_changes_the_terms_stops(
    tmp_path, capsys, terms, no_evidence_check, change
) -> None:
    """581 R13: a train round whose build shows a term the landing didn't (a sensitive path, a
    close key its config sets, a skill's case in scope, an open line in decisions.md, a decision
    its builder raised) ends `stop`, `WHY: terms: …` worded as the landing words that signal, and
    nothing is amended; with nothing changed it ends `done`."""
    root = _ready(tmp_path)
    folder = _train_round(root, capsys, cause="gate")
    v = _verdicts(root, capsys)
    _reviewed(root, capsys, v["missing"])
    assert _verdicts(root, capsys)["next"] == "done"
    if change == "sensitive":
        terms["pre"]["risk"]["sensitive"] = ["src/a.py"]
        said = "terms: touches sensitive paths: src/a.py"
    elif change == "close":
        terms["keys"] = [{"key": "commands.land_deploy", "base": "unset", "lands": "make"}]
        said = "terms: sets what a close runs: commands.land_deploy"
    elif change == "cases":
        terms["pre"]["cases"]["scope"] = ["case-one"]
        said = "terms: skills' cases in scope: case-one"
    elif change == "ledger":
        with (folder / "decisions.md").open("a", encoding="utf-8") as f:
            f.write("- [ ] D2 (code round 1, default): Page at 60?\n")
        said = "terms: decisions still open or assumed in decisions.md: D2"
    else:
        report = factory.patch_path(folder, 1, "report")
        report.write_text(
            "Raised.\n- DECISION: [blocking] Change R1 to page at 60?\n\n## Evidence\n\n$ true\n",
            encoding="utf-8",
        )
        said = "terms: the builder raised a decision: Change R1 to page at 60?"
    v = _verdicts(root, capsys, record=True)
    assert (v["next"], v["why"]) == ("stop", said), v
    stopped = factory.patch_path(folder, 1, "stop").read_text(encoding="utf-8")
    assert f"WHY: {said}" in stopped
    assert not factory.patch_path(folder, 1, "done").exists()


@pytest.mark.parametrize(
    "line, want",
    [
        ("- FIXED: tests/test_a.py::test_b", ["tests/test_a.py::test_b"]),
        ("- FIXED: `tests/test_a.py::test_b`", ["tests/test_a.py::test_b"]),
        ("   - FIXED:   test_drafts_page  ", ["test_drafts_page"]),
        ("- FIXED: test_one; `test_two`", ["test_one; `test_two", "test_one", "test_two"]),
        ("- FIXED: abc", []),
        ("```\n- FIXED: fenced_test\n```", []),
        # Copied from real builder reports' `- BUILT:` lines, the tag and the id swapped: a name in
        # backticks inside a sentence, and two in one line.
        (
            "- FIXED: the test at `tests/test_factory_spike.py:561` checks `why` holds no path",
            [
                "the test at `tests/test_factory_spike.py:561` checks `why` holds no path",
                "tests/test_factory_spike.py:561",
            ],
        ),
        (
            "- FIXED: `test_a_spike_row_why_is_fixed_words_and_the_exit` covers a failed run",
            [
                "test_a_spike_row_why_is_fixed_words_and_the_exit` covers a failed run",
                "test_a_spike_row_why_is_fixed_words_and_the_exit",
            ],
        ),
    ],
)
def test_fixed_lines_read_in_several_shapes(line, want) -> None:
    """581 R12 (a): a builder's `- FIXED:` line is read in backticks, indented, or holding a `;`
    (each part too), and each name in backticks inside it is a part of its own, as real builder
    reports write their tagged lines; a text under 4 characters, or a line in a fence, names
    nothing."""
    assert factory.patch_round.fixed_lines(f"Fixed.\n{line}\n") == want


@needs_uv
def test_a_second_train_round_asks_the_marshal_first(tmp_path, capsys, monkeypatch) -> None:
    """596 R8 (a): a change whose train round kept a line asks the marshal (`round`) before each
    further round the train opens on it, never before its first, and only once 581's halts find
    nothing: the fourth round halts the train for the person (`eject`, `cause` `patch`) with no
    call asked for it."""
    in_process.in_process(monkeypatch, trains.factory, trains.sdlc)
    marshal = trains._ruling(round="RULING: CONTINUE\nWHY: another round\n")
    root, trees, readings = trains._round_called(
        tmp_path, capsys, marshal, n=2, until=lambda r: r["next"] == "eject"
    )
    name = trees[1].name
    steps = [(r["next"], r.get("why"), r.get("failure")) for r in readings]
    patches = [i for i, s in enumerate(steps) if s[0] == "patch"]
    assert len(patches) == 3, steps
    calls = [(i, s[2]) for i, s in enumerate(steps) if s[:2] == ("marshal", "round")]
    assert [f for _, f in calls] == [f"kept {name} patch-1", f"kept {name} patch-2"], steps
    assert calls[0][0] > patches[0] and calls[0][0] == patches[1] - 1, "first round: no call"
    assert calls[1][0] == patches[2] - 1, "asked just before the third round"
    last = readings[-1]
    assert (last["next"], last["cause"]) == ("eject", "patch") and "fourth" in last["reason"], last
    assert [r["why"] for r in marshal.seen] == ["plan", "round", "round"], "none for the halt"


# ---------------------------------------------------------------- 651: who reviews a patch round

UI_ASKED = "- [x] D2 (ui round 1, default): Grey the button? → decided: yes\n"


def _hand_ask(root: Path, *lines: str) -> Path:
    """Patch round 1's ask record holding `lines` and the worktree's tree, vouched as `cmd_patch`
    writes it, so a test names exactly what the round builds."""
    folder = _folder(root)
    text = "".join(f"{line}\n" for line in lines) + f"BASE-TREE: {factory.worktree_tree(root)}\n"
    path = factory.patch_path(folder, 1, "ask")
    factory._vouch(root, folder, path, text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return folder


def _built_and_gated(root: Path, capsys) -> dict:
    """Round 1's builder writes `src/a.py` and its report, the gate passes: the next verdict."""
    _src(root)
    _report(root, 1)
    assert _run(capsys, factory.cmd_gate, root, "008", False, False, True)[0] == 0
    return _verdicts(root, capsys)


def test_a_patch_round_is_reviewed_by_the_roles_it_answers(
    tmp_path, capsys, no_evidence_check
) -> None:
    """651 R5: a due round building a `code` kept line and the answer to a line the `ui` reviewer
    raised wants `code` and `ui` alone; a due round of the person's words alone wants the run's
    full panel; a round under the limit touching no sensitive path wants none."""
    root = _ready(tmp_path / "raised", ledger=LEDGER + UI_ASKED)
    _on_main(root, "[patch]\nreview_lines = 0\n")
    _hand_ask(root, "ANSWER: D2", "KEPT: land-1: code: src/a.py:1: say more")
    v = _built_and_gated(root, capsys)
    assert (v["next"], v["missing"], v["review"]["roles"]) == (
        "review", ["code", "ui"], ["code", "ui"]
    ), v  # fmt: skip
    assert factory.patch_round.raised_roles(
        factory.patch_asks(root, _folder(root))[1], factory.read_ledger(_folder(root))
    ) == ["code", "ui"]

    words = _ready(tmp_path / "words", ledger=LEDGER + WORDS)
    _on_main(words, "[patch]\nreview_lines = 0\n")
    _hand_ask(words, "DIRECTION: R1")
    v = _built_and_gated(words, capsys)
    full = ["code", "security", "test", "behaviour"]
    assert (v["next"], v["missing"], v["review"]["roles"]) == ("review", full, full), v

    small = _ready(tmp_path / "small")
    _hand_ask(small, "ANSWER: D1")
    v = _built_and_gated(small, capsys)
    assert (v["next"], v["review"]["due"], v["review"]["roles"]) == ("done", False, []), v


def test_a_train_round_is_reviewed_by_its_kept_roles(
    tmp_path, capsys, terms, no_evidence_check
) -> None:
    """651 R6: a train round is reviewed by the roles of the kept lines it builds, plus `docs`
    where it joins, and never by the full panel because it is due, nor by `code` for a code path,
    `test` for a test path or `test` for a red."""
    pick = factory.patch_round.train_round_reviewers
    assert pick(["behaviour"], False) == ["behaviour"]
    assert pick(["behaviour", "code"], True) == ["code", "behaviour", "docs"], "REVIEWERS order"
    assert pick([], False) == []
    root = _ready(tmp_path)
    _on_main(root, "[patch]\nreview_lines = 0\n")
    _train_round(root, capsys, kept=("land-1: behaviour: name the flag",))
    (root / "tests").mkdir()
    (root / "tests" / "test_a.py").write_text("def test_a(): pass\n", encoding="utf-8")
    v = _verdicts(root, capsys)
    assert v["review"]["due"] is True, v["review"]
    assert v["review"]["roles"] == ["behaviour", "docs"], v["review"]
    _reviewed(root, capsys, v["missing"])
    assert _verdicts(root, capsys)["missing"] == [], "each replied for the build as it stands"
    (root / "tests" / "test_a.py").write_text("def test_a(): assert 1\n", encoding="utf-8")
    v = _verdicts(root, capsys)
    assert v["missing"] == ["behaviour", "docs"], "a reply counts only for the build it read"


def test_an_empty_or_gate_fault_patch_round_is_not_reviewed(
    tmp_path, capsys, terms, no_evidence_check
) -> None:
    """651 R7: no reviewer runs on a round that changes nothing outside the change folders (a
    person's round, with `[patch] review_lines` 0, and a train round building a kept line), nor
    on a train round opened for a red gate that builds no kept line: each goes from a green gate
    to `done`, its why naming the case."""
    empty = _ready(tmp_path / "empty")
    _on_main(empty, "[patch]\nreview_lines = 0\n")
    _hand_ask(empty, "ANSWER: D1")
    _report(empty, 1)
    assert _run(capsys, factory.cmd_gate, empty, "008", False, False, True)[0] == 0
    v = _verdicts(empty, capsys)
    assert (v["next"], v["review"]["roles"]) == ("done", []), v
    assert "changes nothing outside the change folders" in v["review"]["why"], v["review"]

    train = _ready(tmp_path / "train-empty")
    out, why = factory.patch_round.open_train_round(
        train, _folder(train), BEGAN, {"cause": "review", "kept": ["land-1: code: say more"]}
    )
    assert out is not None, why
    _report(train, 1)
    assert _run(capsys, factory.cmd_gate, train, "008", False, False, True)[0] == 0
    v = _verdicts(train, capsys)
    assert (v["next"], v["review"]["roles"]) == ("done", []), v
    assert "changes nothing outside the change folders" in v["review"]["why"], v["review"]

    red = _ready(tmp_path / "red")
    _on_main(red, "[patch]\nreview_lines = 0\n")
    folder = _train_round(red, capsys, cause="gate")
    v = _verdicts(red, capsys)
    assert (v["next"], v["review"]["roles"], v["missing"]) == ("done", [], []), v
    assert "answers a red gate and builds no kept line" in v["review"]["why"], v["review"]
    v = _verdicts(red, capsys, record=True)
    assert v["recorded"] and factory.patch_state(red, folder)["state"] == "done", v


SENSITIVE_SRC = '[review]\nsensitive = ["src/"]\n'


def test_a_due_round_on_a_sensitive_path_gets_a_security_read(
    tmp_path, capsys, terms, no_evidence_check
) -> None:
    """651 D1: a due patch round that touches a `[review] sensitive` path is read by `security`
    beside the roles that raised what it builds, while the run's panel holds it: a person's round
    building a `code` kept line, a train round building a `behaviour` one, and a train round that
    answers a red alone, which off a sensitive path runs none."""
    person = _ready(tmp_path / "person", extra=SENSITIVE_SRC)
    _hand_ask(person, "KEPT: land-1: code: src/a.py:1: say more")
    v = _built_and_gated(person, capsys)
    assert (v["next"], v["review"]["roles"]) == ("review", ["code", "security"]), v
    assert "sensitive path" in v["review"]["why"], v["review"]

    unlisted = _ready(tmp_path / "unlisted", extra=SENSITIVE_SRC)
    _on_base(unlisted, 'reviewers = ["code", "test"]\n')
    _hand_ask(unlisted, "KEPT: land-1: code: src/a.py:1: say more")
    v = _built_and_gated(unlisted, capsys)
    assert v["review"]["roles"] == ["code"], "security only while the panel holds it"

    kept = _ready(tmp_path / "kept", extra=SENSITIVE_SRC)
    _train_round(kept, capsys, kept=("land-1: behaviour: name the flag",))
    v = _verdicts(kept, capsys)
    assert {"security", "behaviour"} <= set(v["review"]["roles"]), v["review"]
    assert "security" in v["missing"], v

    red = _ready(tmp_path / "red", extra=SENSITIVE_SRC)
    _train_round(red, capsys, cause="gate")
    v = _verdicts(red, capsys)
    assert (v["next"], v["review"]["roles"], v["missing"]) == (
        "check", ["security"], ["security"]
    ), v  # fmt: skip
    assert "sensitive path" in v["review"]["why"], v["review"]


def test_the_patch_question_and_preview_say_who_reviews(tmp_path, capsys) -> None:
    """651 R8: the patch round's question and preview name the roles that raised what the round
    builds, the full panel when none did, and none for a round that changes no code."""
    root = _ready(tmp_path)
    _on_main(root, "[patch]\nreview_lines = 0\n")
    _, out = _start(root, capsys)
    said = out["details"]
    assert "full depth" not in said and "reviewed by what it changes" not in said, said
    assert "reviewed by code, which raised what it builds" in said, said
    assert "none if it changes no code" in said, said
    assert "Review: by code, which raised what it builds" in out["preview"], out["preview"]
    assert "full depth" not in out["preview"], out["preview"]
    (_folder(root) / "decisions.md").write_text("# Decisions\n", encoding="utf-8")
    _, out = _start(root, capsys)
    assert (
        "reviewed by the run's full panel, since no reviewer raised what it builds"
        in (out["details"])
    ), out["details"]

    sensitive = _ready(tmp_path / "sensitive", extra=SENSITIVE_SRC)
    _src(sensitive)
    _, out = _start(sensitive, capsys)
    said = "by code, which raised what it builds, and security on its sensitive path"
    assert said in out["details"] and said in out["preview"], out  # 651 D1


# ---------------------------------------------------------------- 660: the BUILT lines


def test_a_patch_report_without_its_built_lines_never_reaches_done(
    tmp_path, capsys, no_evidence_check
) -> None:
    """660 R5, #658: a round sent D1 and D2 whose report holds `- BUILT:` for D1 alone (D2 only
    inside a fence) names `mend` of the builder, its problem the report's path and D2; once the
    builder was mended, `stop` naming D2; a report with a line for each goes on as today."""
    ledger = LEDGER + "- [x] D2 (test round 1, default): Log it? → decided: no\n"
    root = _ready(tmp_path, ledger)
    folder = _folder(root)
    assert _patch(root, capsys)[0] == 0
    report = _report(root, 1, "D1")
    report.write_text(
        report.read_text(encoding="utf-8") + "\n```\n- BUILT: D2: quoted\n```\n", encoding="utf-8"
    )
    out = _verdicts(root, capsys)
    assert (out["next"], out["mend"]) == ("mend", ["builder"]), out
    [problem] = out["problems"]
    assert problem.startswith("build/patch-1.md: ") and "D2" in problem and "D1" not in problem
    assert factory.mend_causes("builder", out["problems"]) == ["other"]
    (folder / "runs").mkdir(exist_ok=True)
    (folder / factory.run_records.MENDED).write_text("builder patch-1\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert out["next"] == "stop" and "D2" in out["why"], out
    _report(root, 1, "D1", "D2")
    out = _verdicts(root, capsys)
    assert (out["next"], out["problems"]) == ("gate", []), out


def test_the_built_mend_names_the_missing_answers(tmp_path, capsys, no_evidence_check) -> None:
    """660 R6: the builder's mend for a missing `- BUILT:` line is sent `prompts/mend.md`'s `built`
    part, naming each missing id and asking for the whole report again with a `- BUILT: D<n>:`
    line for each answer and `## Evidence`, never the `evidence` part."""
    ledger = LEDGER + "- [x] D2 (test round 1, default): Log it? → decided: no\n"
    root = _ready(tmp_path, ledger)
    folder = _folder(root)
    assert _patch(root, capsys)[0] == 0
    _report(root, 1).write_text("Patched.\n\n## Evidence\n\nRan it.\n", encoding="utf-8")
    prompt, target, append = factory.patch_round._patch_task(root, folder, "patch-mend", "builder")
    assert target == factory.patch_path(folder, 1, "report") and append is False
    assert "D1, D2" in prompt and "- BUILT: D<n>: <what you built>" in prompt, prompt
    assert "## Evidence" in prompt and "reads none of your reply's lines" not in prompt, prompt


# ------------------------------------------- 764: a name the record can't hold, a record unread


@pytest.mark.parametrize("brk", ["\n", "\u2028"], ids=["newline", "separator"])
def test_patch_refuses_an_untracked_name_holding_a_line_break(tmp_path, capsys, terms, brk) -> None:
    """764 (2026-12-31-19): `patch`, and a round a landing train opens, refuse an untracked file
    whose name holds a character `str.splitlines()` breaks on, naming it with the break escaped
    and saying to rename, remove or ignore it; nothing is written."""
    root = _ready(tmp_path)
    folder = _folder(root)
    try:
        (root / f"odd{brk}name.txt").write_text("x\n", encoding="utf-8")
    except OSError:
        pytest.skip("this filesystem refuses the name")
    before = _files(folder)
    escaped = "odd" + brk.encode("unicode_escape").decode("ascii") + "name.txt"
    code, out = _patch(root, capsys)
    assert code == 1, out
    [why] = out["refusals"]
    assert escaped in why and brk not in why, why
    assert all(w in why for w in ("rename", "remove", "ignore")), why
    found, said = factory.patch_round.open_train_round(
        root, folder, BEGAN, {"cause": "review", "kept": KEPT_FLAG}
    )
    assert found is None and escaped in said and "rename" in said, said
    assert _files(folder) == before, "nothing written"


@pytest.mark.portable
def test_every_break_splitlines_reads_is_refused() -> None:
    """764: each character `str.splitlines()` breaks on is refused, and named escaped; a name
    without one is not."""
    for brk in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029":
        assert len(f"a{brk}b".splitlines()) == 2
        why = factory.patch_round.broken_name_refusal(["ok.txt", f"a{brk}b"])
        assert why and brk not in why and brk.encode("unicode_escape").decode() in why, repr(brk)
    assert factory.patch_round.broken_name_refusal(["ok.txt", "é ü.txt"]) is None


def test_an_unreadable_ask_record_is_a_stop_that_names_it(tmp_path, capsys) -> None:
    """764 (2026-12-31-19): a vouched ask record that won't read is a stop naming it, never a
    `KeyError`, from `patch-verdicts` and `gate --patch` alike; recording the stop ends the
    round, so `patch` opens the next one with nothing deleted by hand."""
    root = _ready(tmp_path)
    folder = _folder(root)
    _hand_ask(root, "ANSWER: D1", "UNTRACKED: odd", "name.txt")
    assert factory.read_patch_ask(folder, 1) is None
    out = _verdicts(root, capsys)
    assert out["next"] == "stop" and "build/patch-1.ask.md" in out["why"], out
    code, gated = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    assert code == 1 and "build/patch-1.ask.md" in gated["refusals"][0], gated
    why = factory.patch_round._patch_task(root, folder, "patch", "builder")
    assert isinstance(why, str) and "stop" in why, why
    out = _verdicts(root, capsys, record=True)
    assert out["recorded"] and factory.patch_state(root, folder)["state"] == "stopped", out
    code, out = _patch(root, capsys)
    assert code == 0 and out["round"] == 2, out
