"""216: autopilot, the factory running from seed to landing while the person is away. Its calls
are recorded as its own (`by=autopilot`, `→ decided by autopilot:`), never as the person's, and
`--by autopilot` is refused to anything but its run's children, which the run lock tells.

`factory.py` is loaded by path, once, in `factory_helpers.py`. Nothing here runs an agent: the
loop's steps go through `autopilot.run_step()`, which a test stands in for, as the train's own
tests drive it in process.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
from datetime import timedelta
from pathlib import Path

import in_process
import pytest
from factory_helpers import (
    NAME,
    _build_report,
    _change,
    _files,
    _gate_config,
    _git,
    _run,
    factory,
    needs_uv,
    sdlc,
    session_through_run,
)
from train_driver import fake_claude


@pytest.fixture(autouse=True)
def _sessions_through_run(monkeypatch) -> None:
    """Autopilot's tests stand in `subprocess.run` for `claude`: each session runs through it."""
    session_through_run(monkeypatch)


ROOT = Path(__file__).resolve().parents[1]
ap = factory.autopilot


def _common(root: Path) -> Path:
    return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))


@pytest.fixture
def no_env(monkeypatch):
    monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV, raising=False)


def _under_lock(root: Path, monkeypatch):
    """The run lock held by this process, as the loop holds it, and the env its children get."""
    monkeypatch.setenv(
        factory.AUTOPILOT_RUN_ENV, str(_common(root) / factory.run_records.AUTOPILOT_RUN_LOCK)
    )
    return ap.autopilot_lock(root)


# ---------------------------------------------------------------- A. who decided (R1–R5)


def test_a_second_autopilot_run_is_refused_while_one_holds_the_lock(
    tmp_path, capsys, no_env
) -> None:
    """R1: a second `--run` while the lock is held is refused, and writes nothing."""
    root = _change(tmp_path)
    with ap.autopilot_lock(root) as held:
        assert held
        code, out = _run(capsys, ap.cmd_autopilot, root, "run")
        assert code == 1 and out["refusals"] == ["an autopilot --run is under way"], out
        with ap.autopilot_lock(root) as again:
            assert not again, "two loops can't hold it"
    with ap.autopilot_lock(root) as held:
        assert held, "let go when its holder ended"


def _ledger(folder: Path, *lines: str) -> Path:
    path = folder / "decisions.md"
    path.write_text("# Decisions\n\n" + "".join(f"{x}\n" for x in lines), encoding="utf-8")
    return path


DEFAULT_LINE = "- [ ] D1 (builder round 1, default): Page the list at 50? Going ahead with 50."


def _by_autopilot_calls(root: Path) -> list:
    folder = root / ".sdlc" / "work" / NAME
    return [
        ("land", lambda: factory.landing.cmd_land(root, "008", "autopilot")),
        ("train", lambda: factory.train.cmd_train(root, begin=["008"], by="autopilot")),
        ("answer", lambda: factory.cmd_answer(root, "008", "D1", "autopilot")),
        ("write-spec", lambda: factory.cmd_write_spec(root, "008", by="autopilot")),
        folder,
    ]


@pytest.mark.parametrize("case", ["unset", "free", "other repo"])
def test_by_autopilot_is_refused_without_the_run_lock(tmp_path, capsys, monkeypatch, case) -> None:
    """R2: each of the four commands, with the env unset, set with the lock free, or naming
    another repo's held lock, is refused in the same words and writes nothing."""
    root = _change(tmp_path / "one", stage="plan")
    folder = root / ".sdlc" / "work" / NAME
    _ledger(folder, DEFAULT_LINE)
    (folder / "runs").mkdir()
    (folder / "runs" / "spec-draft.md").write_text("---\nid: 008\n---\n# spec\n", encoding="utf-8")
    (folder / "spec.md").write_text("<prompt>\n<prompt>\n", encoding="utf-8")
    other = _change(tmp_path / "two")
    monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV, raising=False)
    if case == "free":
        monkeypatch.setenv(
            factory.AUTOPILOT_RUN_ENV, str(_common(root) / factory.run_records.AUTOPILOT_RUN_LOCK)
        )
    common = _common(root)
    before = (_files(folder), sorted(p.name for p in common.iterdir()))
    with ap.autopilot_lock(other) as held:
        assert held
        if case == "other repo":
            monkeypatch.setenv(
                factory.AUTOPILOT_RUN_ENV,
                str(_common(other) / factory.run_records.AUTOPILOT_RUN_LOCK),
            )
        *calls, _ = _by_autopilot_calls(root)
        for name, call in calls:
            code, out = _run(capsys, call)
            assert code == 1, (name, out)
            assert factory.BY_AUTOPILOT_REFUSED in out["refusals"], (name, out)
    after = (_files(folder), sorted(p.name for p in common.iterdir() if p.name != "index.lock"))
    assert after[0] == before[0], "nothing written in the folder"
    assert not (common / factory.run_records.TRAIN_STATE).exists(), "no train begun"


def test_autopilot_decision_is_ticked_but_never_the_persons(tmp_path, capsys, monkeypatch) -> None:
    """R5: `answer --by autopilot` ticks an open default with the kept answer and a blocking with
    its first option; `read_ledger()` reads each as decided by autopilot, never as the person's,
    and never as open. An upgrade, a blocking with no option, and a look (465 R12) are refused."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    path = _ledger(
        folder,
        DEFAULT_LINE,
        "- [ ] D2 (builder round 1, blocking): Keep drafts 30 days or forever?",
        "  - OPTION: 30 days — within the limit",
        "  - OPTION: forever — nothing lost",
        "  - WHY: the limit",
        "- [ ] D3 (approver round 1, look): The board's colours changed",
        "- [ ] D4 (builder round 1, blocking): Upgrade to Tier 2?",
        "  - OPTION: upgrade to Tier 2 — needs a spec",
        "  - OPTION: stay Tier 1 — narrower",
        "- [ ] D5 (builder round 1, blocking): No options here?",
        "- [x] D6 (builder round 1, default): Log it? → decided: no",
    )
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    (folder / "build").mkdir()
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
    (folder / "decision.md").write_text(
        "DECISION: ESCALATE\n\n- ESCALATED: look: The board's colours changed\n", encoding="utf-8"
    )
    for ident in ("D1", "D2"):
        code, out = _run(capsys, factory.cmd_answer, root, "008", ident, "autopilot")
        assert code == 0, out
    code, out = _run(capsys, factory.cmd_answer, root, "008", "D3", "autopilot")
    assert (code, out["refusals"]) == (1, [factory.AUTOPILOT_LOOKS]), out
    code, out = _run(capsys, factory.cmd_answer, root, "008", "D4", "autopilot")
    assert code == 1 and "upgrade" in out["refusals"][0], out
    code, out = _run(capsys, factory.cmd_answer, root, "008", "D5", "autopilot")
    assert code == 1 and "no option" in out["refusals"][0], out
    code, out = _run(capsys, factory.cmd_answer, root, "008", "D6", "autopilot")
    assert code == 1 and "isn't open" in out["refusals"][0], out
    text = path.read_text(encoding="utf-8")
    assert f"{DEFAULT_LINE.replace('[ ]', '[x]')}{factory.run_records.DECIDED_AUTOPILOT}" in text
    assert " → decided: " not in text.replace("D6 (builder round 1, default): Log it? →", "")
    ledger = {d["id"]: d for d in factory.read_ledger(folder)}
    assert ledger["D1"]["answer"] == factory.run_records.KEPT_ANSWER
    assert ledger["D2"]["answer"] == "30 days"
    assert ledger["D3"]["open"] and ledger["D3"]["answer"] is None
    for ident in ("D1", "D2"):
        assert ledger[ident]["decided_by"] == "autopilot" and not ledger[ident]["open"], ident
        assert ledger[ident]["decided"], ident
    assert ledger["D6"]["decided_by"] == "person"
    assert ledger["D4"]["open"] and ledger["D5"]["open"]


TWO_VALUES_RE = re.compile(r"""\(\s*["']auto["']\s*,\s*["']person["']\s*\)""")


def test_landed_values_are_three() -> None:
    """R4: no reader in the scripts branches on `("auto", "person")` alone; each names
    `autopilot` too, and the factory's own list is the three."""
    found = []
    for path in [*(ROOT / "scripts").rglob("*.py"), *(ROOT / "plugins" / "factory").rglob("*.py")]:
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if TWO_VALUES_RE.search(line):
                found.append(f"{path.relative_to(ROOT).as_posix()}:{n}")
    assert not found, found
    assert factory.BY_VALUES == ("auto", "person", "autopilot")


def test_land_message_says_by_autopilot(tmp_path) -> None:
    """R3: a change landed under autopilot carries `Sdlc-Landed: by=autopilot` on its commit."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    text = factory.landing.land_message(root, folder, "autopilot", False)
    assert text.rstrip().splitlines()[-1] == "Sdlc-Landed: by=autopilot signals=unknown"
    assert sdlc.metrics.parse_trailers(text)["landed"]["by"] == "autopilot"


def test_autopilot_records_are_never_the_persons() -> None:
    """R23: what autopilot writes in a change's folder is never a person's record: a ledger line it
    answered is no kept, changed or answered call in the records' counts, and `findings.md` gains
    no `By:` value for it."""
    fr = sdlc.run_records
    ledger = (
        "# Decisions\n\n"
        "- [x] D1 (builder round 1, default): Page at 50? → decided by autopilot: "
        f"{factory.run_records.KEPT_ANSWER}\n"
        "- [x] D2 (approver round 1, look): Colours → decided by autopilot: seen\n"
    )
    files = {"decision.md": "DECISION: READY\n", "decisions.md": ledger}

    def show(rel: str) -> str | None:
        return files.get(rel)

    def listing(rel: str) -> str:
        return "\n".join(files)

    counts = fr.autonomy_counts(show, listing)
    assert counts["defaults"]["autopilot"] == 1 and counts["looks"]["autopilot"] == 1
    assert counts["defaults"]["kept"] == counts["defaults"]["changed"] == 0
    assert counts["looks"]["seen"] == 0
    assert "autopilot" not in sdlc.SHIP_PASSES


# ---------------------------------------------------------------- D. the risk budgets (R24–R26)


def _config(**over) -> dict:
    cfg = dict(ap.CONFIG)
    cfg["debt_weights"] = dict(ap.DEBT_WEIGHTS)
    base = {k: factory.run_records.RISK_OTHER for k in factory.landing.SIGNAL_KINDS}
    cfg["risk_weights"] = {**base, **ap.RISK_WEIGHTS, **ap.RISK_FACTORS}
    cfg["guards"] = []
    return {**cfg, **over}


def test_review_debt_is_counted_by_kind() -> None:
    """R24: each kind at its weight, a call named twice counted once, a kind with no weight
    counted at none."""
    calls = [
        {"kind": "default", "change": "008-a", "id": "D1"},
        {"kind": "default", "change": "008-a", "id": "D1"},
        {"kind": "look", "change": "008-a", "id": "D2"},
        {"kind": "blocking", "change": "009-b", "id": "D1"},
        {"kind": "spec", "change": "009-b", "id": "spec"},
        {"kind": "intent", "change": "009-b", "id": "2026-11-21-3"},
        {"kind": "other", "change": "009-b", "id": "x"},
    ]
    state = {"config": _config(), "calls": calls}
    debt = factory.run_records.review_debt(state)
    assert debt["spent"] == 1 + 2 + 3 + 2 + 1 and debt["limit"] == 40
    assert debt["by_kind"] == {"default": 1, "look": 2, "blocking": 3, "spec": 2, "intent": 1}
    heavy = {"config": _config(debt_weights={**ap.DEBT_WEIGHTS, "look": 10}), "calls": calls}
    assert factory.run_records.review_debt(heavy)["spent"] == 1 + 10 + 3 + 2 + 1, "a weight is read"


def test_every_signal_has_a_kind(tmp_path, capsys, monkeypatch) -> None:
    """R25: every string `land_signals()` gives comes with its kind, in order, each one of
    `SIGNAL_KINDS`; and `land-check` prints them as `signal_kinds`."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    L = factory.landing
    cases = {"failed": [{"case": "c1", "graders": []}], "skipped": "over budget"}
    parts = {"undone": [], "nits": ["2026-11-01-1"], "cases": cases, "person": ["R4: run it, me"],
             "checks": [{"name": "c", "command": "x", "passed": False}],
             "shown": ["the copy — reads flat"],
             "unchecked": ["the CSV — no one ran it"]}  # fmt: skip
    monkeypatch.setattr(L, "land_parts", lambda folder, pre, root=None, cfg=None: parts)
    monkeypatch.setattr(L, "resolution_signals", lambda root, folder, cfg: ["one", "two"])
    monkeypatch.setattr(L, "nit_findings", lambda root, folder, cfg: [])
    monkeypatch.setattr(L, "read_impact", lambda folder: "breaking")
    monkeypatch.setattr(L, "run_probe", lambda tree, command: ("refused", '"table empty"'))
    monkeypatch.setattr(L, "base_deploy", lambda tree: "make deploy {id}")  # 448 R12
    sets = [{"key": "git.push", "base": "unset", "lands": '["close"]'}]
    monkeypatch.setattr(L, "close_keys_set", lambda tree: (sets, None))  # 452 R4
    _ledger(
        folder,
        DEFAULT_LINE,
        "- [x] D2 (code round 1, default): Log it? → settled by the approver: the spec says",
        "- [ ] D3 (code round 1, finding): The spec's R2 assumes one draft per user.",
    )
    # 456 R7: landing round 2 kept a change no patch round has built.
    kept = folder / "reviews" / "land-2"
    kept.mkdir(parents=True)
    (kept / "behaviour.md").write_text("VERDICT: CHANGES\n- CHANGE: a.py:1: say more\n", "utf-8")
    (kept / "verified.md").write_text("- KEPT: behaviour: a.py:1: say more\n", encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "autopilot.md").write_text(
        "# Autopilot\n\n- 2026-12-04T07:40:31Z held: touches guarded paths: src/a.py\n", "utf-8"
    )
    pre = {
        "risk": {"sensitive": ["src/a.py"], "irreversible": ["db/1.sql"]},
        "closes": {"closes": "12"},
        "undone": {"items": [{"text": "x"}]},
        "checks": {"checks": [{"name": "c"}]},
        "cases": {"scope": ["skills/x"]},
        "ci": {"state": "red", "branch": "main", "sha": "abcdef1234567890", "url": "https://ci/1"},
    }
    kinds: list[str] = []
    signals, _ = L.land_signals(
        folder,
        root,
        "ESCALATE",
        {"land": {"auto": False, "probe": "sh probe.sh {checkout}"}},
        pre,
        unreviewed=None,
        kinds=kinds,
        behind=(25, ["src/a.py"]),
    )
    assert len(kinds) == len(signals), list(zip(kinds, signals, strict=False))
    assert set(kinds) <= set(L.SIGNAL_KINDS)
    assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
    assert list(dict.fromkeys(kinds)) == [k for k in L.SIGNAL_KINDS if k in kinds], "in order"
    assert L.SIGNAL_KINDS.index("commands") == L.SIGNAL_KINDS.index("deploy") + 1
    assert kinds[signals.index('sets what a close runs: git.push: unset → ["close"]')] == "commands"
    assert kinds[signals.index("impact: breaking")] == "impact"
    kept = "the landing review kept 1 change(s) in land-2: /sdlc-factory:build 008 builds them"
    assert kinds[signals.index(kept)] == "unbuilt", signals
    monkeypatch.setattr(L, "_preflight", lambda folder, tree: (None, "boom"))
    kinds = []
    signals, _ = L.land_signals(folder, root, "READY", {"land": {"auto": True}}, kinds=kinds)
    assert kinds == ["unread"] and len(signals) == 1
    # `land-check` prints each change's kinds beside its signals.
    monkeypatch.setattr(L, "_preflight", lambda folder, tree: (pre, ""))
    monkeypatch.setattr(
        factory.parking,
        "ready",
        lambda root: [{"change": NAME, "worktree": str(root), "decision": "READY", "overlaps": []}],
    )
    monkeypatch.setattr(L, "_unreviewed_at_test", lambda root, folder, cfg, owners=None: [])
    monkeypatch.setattr(L, "unrecovered", lambda paths, recover: [])
    monkeypatch.setattr(L, "land_question", lambda *a, **k: "the question")
    # `land_shown()` joins these blocks (510), and `land-check` reads them for its `changed`.
    monkeypatch.setattr(L, "land_blocks", lambda batch: ["shown"])
    code, out = _run(capsys, L.cmd_land_check, root, [])
    entry = out["batch"][0]
    assert (
        len(entry["signal_kinds"]) == len(entry["signals"]) and "sensitive" in entry["signal_kinds"]
    )


def test_autopilot_holds_a_change_with_a_person_step(tmp_path, monkeypatch) -> None:
    """250 R11: a change whose `land-check` signals include a person's step is held for the
    person, never begun or landed; the rest of the batch lands."""
    stepped, plain = "008-stepped", "009-plain"
    state = {"changes": {n: {"worktree": str(tmp_path)} for n in (stepped, plain)}}
    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    batch = [
        {
            "change": stepped,
            "signal_kinds": ["person"],
            "signals": ["person's steps to run or confirm: 1"],
        },
        {"change": plain, "signal_kinds": [], "signals": []},
    ]
    outs = {"land-check": {"batch": batch}, "train": {"landed": [plain]}}
    calls: list[list[str]] = []

    def step(main, argv, cwd):
        calls.append(list(argv))
        return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    got = ap.land_batch(tmp_path, state, [stepped, plain])
    assert got["held"] == {
        stepped: "a person's step is in it: only the person runs or confirms it"
    }, got["held"]
    begun = next(c for c in calls if c[:2] == ["train", "--begin"])
    assert "008" not in begun and "009" in begun, begun
    assert got["landed"] == [plain]


def test_autopilot_holds_a_change_the_probe_flags(tmp_path, monkeypatch) -> None:
    """365 R10: a change whose `land-check` signals include the host's probe is held for the
    person, never begun or landed, and `probe` is a known risk weight; the rest lands."""
    probed, plain = "008-probed", "009-plain"
    state = {"changes": {n: {"worktree": str(tmp_path)} for n in (probed, plain)}}
    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    said = 'the host\'s probe refuses it: "table empty"'
    batch = [
        {"change": probed, "signal_kinds": ["probe"], "signals": [said]},
        {"change": plain, "signal_kinds": [], "signals": []},
    ]
    outs = {"land-check": {"batch": batch}, "train": {"landed": [plain]}}
    calls: list[list[str]] = []

    def step(main, argv, cwd):
        calls.append(list(argv))
        return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    got = ap.land_batch(tmp_path, state, [probed, plain])
    assert got["held"] == {probed: f"the host's probe flagged it: {said}"}, got["held"]
    begun = next(c for c in calls if c[:2] == ["train", "--begin"])
    assert "008" not in begun and "009" in begun, begun
    assert got["landed"] == [plain]
    assert "probe" in factory.landing.SIGNAL_KINDS


def test_autopilot_holds_a_change_with_an_unbuilt_signal(tmp_path, monkeypatch) -> None:
    """456 R27 (was 400 R6's carried-fix hold): a change whose `land-check` entry has an `unbuilt`
    signal (an answer, kept change, carried fix or stopped patch round the build doesn't follow
    yet) is held before any `train --begin`, its reason naming the signal, since only the
    person's patch round builds it; the rest of the batch lands."""
    unbuilt, plain = "008-unbuilt", "009-plain"
    state = {"changes": {n: {"worktree": str(tmp_path)} for n in (unbuilt, plain)}}
    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    said = "answers the build doesn't follow: D1: /sdlc-factory:build 008 builds them"
    batch = [
        {"change": unbuilt, "signal_kinds": ["sensitive", "unbuilt"],
         "signals": ["a sensitive path: src/a.py", said]},
        {"change": plain, "signal_kinds": [], "signals": []},
    ]  # fmt: skip
    outs = {"land-check": {"batch": batch}, "train": {"landed": [plain]}}
    calls: list[list[str]] = []

    def step(main, argv, cwd):
        calls.append(list(argv))
        return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    got = ap.land_batch(tmp_path, state, [unbuilt, plain])
    why = (
        f"an answer, kept change or patch round the build doesn't follow yet: {said}; only the "
        "person's patch round builds it"
    )
    assert got["held"] == {unbuilt: why}, got["held"]
    begun = next(c for c in calls if c[:2] == ["train", "--begin"])
    assert "008" not in begun and "009" in begun, begun
    assert got["landed"] == [plain]


def test_land_batch_passes_begin_the_kinds_land_check_read(tmp_path, monkeypatch) -> None:
    """817 R4: `train --begin --by autopilot` gets one `--signals` item for each change in the
    batch, the distinct kinds `land-check` read for it, and `=none` for one with no signal."""
    risky, plain = "008-risky", "009-plain"
    state = {"changes": {n: {"worktree": str(tmp_path)} for n in (risky, plain)}}
    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    batch = [
        {"change": risky, "signal_kinds": ["sensitive", "finding", "finding"],
         "signals": ["touches sensitive paths: src/a.py", "a finding: D1", "a finding: D2"]},
        {"change": plain, "signal_kinds": [], "signals": []},
    ]  # fmt: skip
    outs = {"land-check": {"batch": batch}, "train": {"landed": [risky, plain]}}
    calls: list[list[str]] = []

    def step(main, argv, cwd):
        calls.append(list(argv))
        return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    ap.land_batch(tmp_path, state, [risky, plain])
    begun = next(c for c in calls if c[:2] == ["train", "--begin"])
    assert begun == [
        "train", "--begin", "008", "009", "--by", "autopilot",
        "--signals", "008=sensitive,finding", "--signals", "009=none",
    ], begun  # fmt: skip


def _landing_steps(monkeypatch, replies: dict) -> list[tuple[list[str], Path]]:
    """`run_step`'s stand-in for a landing, logging each argv with where it ran: its reply, a
    `(code, out)`, looked up by the whole argv, then its first two words, then its first."""
    calls: list[tuple[list[str], Path]] = []

    def step(main, argv, cwd):
        calls.append((list(argv), Path(cwd)))
        code, out = replies.get(
            " ".join(argv), replies.get(" ".join(argv[:2]), replies.get(argv[0], (0, {})))
        )
        return {"argv": list(argv), "code": code, "out": out, "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    return calls


def _with_checks(tmp_path: Path, monkeypatch, names: list[str]) -> dict:
    """Autopilot's state over `names`, each in its own worktree with one acceptance check and no
    accept record."""
    for n in names:
        (tmp_path / n).mkdir()
    check = [{"name": "It runs", "command": "true"}]
    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: (check, None))
    return {"changes": {n: {"worktree": str(tmp_path / n)} for n in names}}


def _batch_of(*names: str) -> tuple[int, dict]:
    return 0, {"batch": [{"change": n, "signal_kinds": [], "signals": []} for n in names]}


def _at(calls: list[tuple[list[str], Path]], *head: str) -> list[int]:
    return [i for i, (argv, _) in enumerate(calls) if argv[: len(head)] == list(head)]


def test_land_batch_runs_the_checks_begin_names_after_it(tmp_path, monkeypatch) -> None:
    """635 R1: no acceptance check runs before `train --begin`; after it, `accept` runs once for
    each change its `accept` names, in its worktree, and for no other, though that one has checks
    and no `PASS` either: `--begin`'s list is the one rule, never `_accept_state()`."""
    due, other = "008-due", "009-other"
    state = _with_checks(tmp_path, monkeypatch, [due, other])
    monkeypatch.setattr(
        factory.landing, "_accept_state", lambda *a, **k: pytest.fail("begin's list decides")
    )
    calls = _landing_steps(monkeypatch, {
        "land-check": _batch_of(due, other),
        "train --begin": (0, {"state": "begun", "accept": [due]}),
        "accept": (0, {"verdict": "PASS"}),
        "train --run": (0, {"landed": [due, other]}),
    })  # fmt: skip
    got = ap.land_batch(tmp_path, state, [due, other])
    accepts = _at(calls, "accept")
    assert [calls[i] for i in accepts] == [(["accept", "008"], tmp_path / due)], calls
    assert accepts[0] > _at(calls, "train", "--begin")[0], "no check before the train begins"
    assert got["held"] == {} and got["landed"] == [due, other], got


def test_land_batch_lands_a_far_behind_change_whose_checks_pass_after_begin(
    tmp_path, monkeypatch
) -> None:
    """635 R2 (bug 2026-12-27-23): a far-behind change `--begin` brought up has its checks run
    once on that tree, passes, and lands with the rest: no eject, no `train --stop`, no hold."""
    far, plain = "008-far", "009-plain"
    state = _with_checks(tmp_path, monkeypatch, [far, plain])
    calls = _landing_steps(monkeypatch, {
        "land-check": _batch_of(far, plain),
        "train --begin": (0, {"state": "begun", "brought_up": {far: "moved"}, "accept": [far]}),
        "accept": (0, {"verdict": "PASS"}),
        "train --run": (0, {"landed": [far, plain]}),
    })  # fmt: skip
    got = ap.land_batch(tmp_path, state, [far, plain])
    assert [calls[i][0] for i in _at(calls, "accept")] == [["accept", "008"]], calls
    assert not _at(calls, "train", "--stop") and not _at(calls, "train", "--eject"), calls
    assert got["held"] == {} and got["landed"] == [far, plain], got


def test_a_change_whose_checks_fail_after_begin_leaves_the_train_alone(
    tmp_path, monkeypatch
) -> None:
    """635 R3, R4: after `--begin`, a change whose checks fail and one whose checks run out of
    time are each ejected before `train --run`, held in 529's words, which the train's own
    `ejected` list never replaces; the passing one lands; no `train --stop`; every command is one
    of `TRAIN_COMMANDS` or `AUTOPILOT_STEPS`."""
    assert ap.TRAIN_COMMANDS["eject"] == ("train", "--eject", "{num}")
    broke, late, fine = "008-broke", "009-late", "010-fine"
    names = [broke, late, fine]
    state = _with_checks(tmp_path, monkeypatch, names)
    calls = _landing_steps(monkeypatch, {
        "land-check": _batch_of(*names),
        "train --begin": (0, {"state": "begun", "accept": names}),
        "accept 008": (1, {"verdict": "FAIL"}),
        "accept 009": (1, {"verdict": "FAIL", "timed_out": ["It runs (300s)"]}),
        "accept 010": (0, {"verdict": "PASS"}),
        "train --eject": (0, {"state": "ejected", "cause": "refusal"}),
        "train --run": (0, {"landed": [fine], "ejected": [
            {"change": broke, "reason": "its acceptance checks failed on its tree as it stands"},
            {"change": late, "reason": "its acceptance checks timed out on its tree as it stands"},
        ]}),
    })  # fmt: skip
    got = ap.land_batch(tmp_path, state, names)
    assert got["held"] == {
        broke: "its acceptance checks didn't pass",
        late: "its acceptance checks timed out",
    }, got["held"]
    assert got["landed"] == [fine], got
    order = [argv[:2] if argv[0] == "train" else argv[:1] for argv, _ in calls]
    assert order == [
        ["land-check"], ["train", "--begin"], ["accept"], ["accept"], ["accept"],
        ["train", "--eject"], ["train", "--eject"], ["train", "--run"],
    ], calls  # fmt: skip
    assert [calls[i][0] for i in _at(calls, "train", "--eject")] == [
        ["train", "--eject", "008"], ["train", "--eject", "009"],
    ]  # fmt: skip
    assert all(_named(argv) for argv, _ in calls), calls


def test_land_batch_stops_the_train_when_an_eject_is_refused(tmp_path, monkeypatch) -> None:
    """635 R9: an eject autopilot runs that is refused leaves a change `train --run` would stop
    at, so the train is ended with `train --stop`, `--run` never runs, and every change is held:
    the refused one with the eject's words, the rest naming that stop."""
    broke, fine = "008-broke", "009-fine"
    state = _with_checks(tmp_path, monkeypatch, [broke, fine])
    why = "the train names no fault in 008-broke: run train first"
    calls = _landing_steps(monkeypatch, {
        "land-check": _batch_of(broke, fine),
        "train --begin": (0, {"state": "begun", "accept": [broke, fine]}),
        "accept 008": (1, {"verdict": "FAIL"}),
        "accept 009": (0, {"verdict": "PASS"}),
        "train --eject": (1, {"refusals": [why]}),
        "train --stop": (0, {"state": "stopped", "put_back": []}),
    })  # fmt: skip
    got = ap.land_batch(tmp_path, state, [broke, fine])
    assert len(_at(calls, "train", "--stop")) == 1 and not _at(calls, "train", "--run"), calls
    assert got["held"] == {
        broke: f"train --eject 008: {why}",
        fine: f"the train stopped at train --eject 008: {why}",
    }, got["held"]
    assert got["landed"] == [], got


def test_land_batch_skips_a_current_pass(tmp_path, monkeypatch) -> None:
    """308 R10, 635 R10: a change whose `PASS` stands on a tree `--begin` didn't move (its
    `accept` leaves it out) lands with no `accept` run; one it names runs it, after the begin."""
    passed, plain = "008-passed", "009-plain"
    state = _with_checks(tmp_path, monkeypatch, [passed, plain])
    calls = _landing_steps(monkeypatch, {
        "land-check": _batch_of(passed, plain),
        "train --begin": (0, {"state": "begun", "accept": [plain]}),
        "accept": (0, {"verdict": "PASS"}),
        "train --run": (0, {"landed": [passed, plain]}),
    })  # fmt: skip
    got = ap.land_batch(tmp_path, state, [passed, plain])
    assert [calls[i][0] for i in _at(calls, "accept")] == [["accept", "009"]], calls
    assert _at(calls, "accept")[0] > _at(calls, "train", "--begin")[0], calls
    assert got["held"] == {} and got["landed"] == [passed, plain]


def test_autopilot_holds_a_check_out_of_time_and_never_reruns_it(tmp_path, monkeypatch) -> None:
    """529 R13, 635 R10: a change whose record on the build as it stands already says its checks
    ran out of time (`precheck`'s) is held before `land-check` and `--begin`, nothing run again;
    after `--begin`, one whose own `accept` runs out of time is held saying so, one that failed in
    the words it was. Each is only the person's to run again."""
    late, broke, before = "008-late", "009-broke", "010-before"
    names = [late, broke, before]
    state = _with_checks(tmp_path, monkeypatch, names)
    monkeypatch.setattr(factory, "accept_build", lambda root, folder: "f0f0")
    record = tmp_path / before / ".sdlc" / "work" / before / "build" / "land-accept.md"
    record.parent.mkdir(parents=True)
    record.write_text(
        "ACCEPT: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: f0f0\nBy: precheck\n"
        "Timed out: It builds (300s)\n\n- It builds: timed out after 300s\n",
        encoding="utf-8",
    )
    calls = _landing_steps(monkeypatch, {
        "land-check": _batch_of(late, broke),
        "train --begin": (0, {"state": "begun", "accept": [late, broke]}),
        "accept 008": (1, {"verdict": "FAIL", "timed_out": ["It builds (300s)"]}),
        "accept 009": (1, {"verdict": "FAIL"}),
        "train --eject": (0, {"state": "ejected"}),
        "train --run": (0, {"landed": [], "done": True}),
    })  # fmt: skip
    got = ap.land_batch(tmp_path, state, names)
    assert [calls[i][0] for i in _at(calls, "accept")] == [["accept", "008"], ["accept", "009"]]
    assert _at(calls, "train", "--begin") and min(_at(calls, "accept")) > max(
        _at(calls, "train", "--begin")
    ), calls
    for i in _at(calls, "land-check") + _at(calls, "train", "--begin"):
        assert "010" not in calls[i][0], calls[i]
    assert got["held"] == {
        late: "its acceptance checks timed out",
        broke: "its acceptance checks didn't pass",
        before: "its acceptance checks timed out",
    }, got["held"]


def test_autopilot_takes_precheck(tmp_path, capsys, monkeypatch) -> None:
    """308 R10: `precheck`, which `verdicts` names before `handback`, is a step autopilot takes
    with its one command, never a hold; the change then hands back and lands."""
    assert ap.AUTOPILOT_STEPS["precheck"] == (("precheck", "{num}"),)
    root = _repo(tmp_path)
    readings = {
        "keep-drafts": [
            "build",
            "gate",
            {"next": "review", "missing": ["code"]},
            "approve",
            "precheck",
            "handback",
        ]
    }
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []], readings)
    _begin(root, capsys)
    _loop(root, capsys)
    assert [a for _, a in steps.ran("precheck")], steps.log
    assert all(_named(a) for _, a in steps.log), [a for _, a in steps.log if not _named(a)]
    state = ap.read_state(root)
    assert [c["place"] for c in state["changes"].values()] == ["landed"], state["changes"]


@pytest.mark.parametrize("said", ["impact: breaking", "impact: major"])
def test_change_risk_weighs_pushed_and_stacked(said) -> None:
    """R26: each landed change's kinds at their weights, each kind once, `impact` at 3 only for a
    breaking one, `major` in a state saved before 546 (R3, R15), times `pushed` when pushed and
    `stacked` when stacked; a change not landed adds none."""
    signals = [
        ["sensitive", "touches sensitive paths: a"],
        ["cases", "c1"],
        ["cases", "c2"],
        ["impact", "decision.md proposes no `- IMPACT:`"],
    ]
    changes = {
        "008-a": {"place": "landed", "signals": signals},
        "009-b": {"place": "landed", "signals": signals, "pushed": True},
        "010-c": {"place": "landed", "signals": signals, "stacked": True},
        "011-d": {
            "place": "landed",
            "signals": [["impact", said]],
            "pushed": True,
            "stacked": True,
        },
        "012-e": {"place": "ready", "signals": signals},
    }
    risk = factory.run_records.change_risk({"config": _config(), "changes": changes})
    one = 3 + 1 + 1  # sensitive, cases once, impact not breaking
    assert risk["by_change"] == {
        "008-a": one,
        "009-b": one * 2,
        "010-c": one * 1.5,
        "011-d": 3 * 2 * 1.5,
    }
    assert risk["spent"] == one + one * 2 + one * 1.5 + 9 and risk["limit"] == 30


# ---------------------------------------------------------------- B. bounds, preview, begin


ITEMS = [
    {"id": "2026-11-21-1", "title": "Fix the drafts crash", "group": "ready", "rule": "bug",
     "label": "bug high", "theme": "drafts", "kind": "bug"},
    {"id": "2026-11-21-2", "title": "Keep tabs", "group": "ready", "rule": "priority",
     "label": "priority high · idea", "theme": "tabs", "kind": "idea"},
    {"id": "2026-11-21-3", "title": "Maybe export", "group": "decide", "rule": "idea",
     "label": "idea", "theme": "drafts", "kind": "idea"},
    {"id": None, "title": "[drafts] 3 open, cost S", "group": "ready", "rule": "nits",
     "label": "nits", "theme": "drafts", "kind": "nit"},
]  # fmt: skip
DOCS = {"docs": {"policy": {"path": ".sdlc/SDLC.md"}, "review": {"path": ".sdlc/REVIEW.md"}}}


@pytest.fixture
def fake_sdlc(monkeypatch):
    """`sdlc.py` as the factory runs it, stood in for: `config` and `status --json` answered, every
    other call recorded and refused."""
    calls = []

    def run(args, cwd):
        calls.append(list(args))
        if args[0] == "config":
            return 0, DOCS, json.dumps(DOCS)
        if args[:2] == ["status", "--json"]:
            data = {"next_up": {"items": ITEMS}}
            return 0, data, json.dumps(data)
        return 1, None, "not stood in for"

    monkeypatch.setattr(factory, "_sdlc", run)
    return calls


def _on_main(root: Path, text: str, name: str = "factory.toml") -> None:
    _git(root, "checkout", "-q", "main")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / name).write_text(text, encoding="utf-8", newline="\n")
    _git(root, "add", f".sdlc/{name}")
    _git(root, "commit", "-q", "-m", name)
    _git(root, "checkout", "-q", NAME)


def _tree_state(root: Path) -> dict:
    found = {}
    for base in (root, _common(root)):
        for p in sorted(base.rglob("*")):
            # A lock's file is made by trying it (`O_CREAT`), as the train's are: never state.
            if (
                p.is_file()
                and ".git/objects" not in p.as_posix()
                and p.name != "index"
                and p.suffix != ".lock"
            ):
                found[p.as_posix()] = p.read_bytes()
    return found


ENABLED = "[autopilot]\nenabled = true\ndebt = 12\n"


def test_candidates_are_the_ready_group_within_bounds() -> None:
    """R10: the ready group's seeds in rank order, within the seeds or themes asked for: never the
    decide group, a nit line with no seed, nor a seed the run already took."""
    every = ap.bounds_of(None, None, 5, 1, None)
    assert [i["id"] for i in ap.candidates(ITEMS, every)] == ["2026-11-21-1", "2026-11-21-2"]
    themed = ap.bounds_of(None, ["drafts"], 5, 1, None)
    assert [i["id"] for i in ap.candidates(ITEMS, themed)] == ["2026-11-21-1"]
    named = ap.bounds_of(["2026-11-21-2", "2026-11-21-3"], None, 5, 1, None)
    assert [i["id"] for i in ap.candidates(ITEMS, named)] == ["2026-11-21-2", "2026-11-21-3"], (
        "513 R1: a decide seed the bounds name"
    )
    state = {"seeds": {"2026-11-21-1": {"change": "009-x"}}}
    assert [i["id"] for i in ap.candidates(ITEMS, every, state)] == ["2026-11-21-2"]


def test_an_unnamed_unranked_seed_stays_out() -> None:
    """513 R1: a `decide` seed is a candidate only when `--seeds` names it: never with no
    `--seeds`, nor with one that names other seeds."""
    for seeds in (None, ["2026-11-21-1", "2026-11-21-2"]):
        bounds = ap.bounds_of(seeds, None, 5, 1, None)
        got = [i["id"] for i in ap.candidates(ITEMS, bounds)]
        assert "2026-11-21-3" not in got and got == ["2026-11-21-1", "2026-11-21-2"], (seeds, got)


def test_a_run_takes_an_unranked_seed_only_from_its_ranking() -> None:
    """513 R2: inside a run a named `decide` seed is a candidate only when the run's ranking names
    it; a state with no `ranking` keeps the `ready`-only pool."""
    named = ap.bounds_of(["2026-11-21-2", "2026-11-21-3"], None, 5, 1, None)
    one = {"place": 1, "priority": "normal", "by": "named", "why": "x"}
    states = {
        "no key": ({"seeds": {}}, ["2026-11-21-2"]),
        "ranked": (
            {"seeds": {}, "ranking": [{**one, "seed": "2026-11-21-3"},
                                      {**one, "seed": "2026-11-21-2", "place": 2}]},
            ["2026-11-21-3", "2026-11-21-2"],
        ),
        "left out": ({"seeds": {}, "ranking": [{**one, "seed": "2026-11-21-2"}]},
                     ["2026-11-21-2"]),
    }  # fmt: skip
    for case, (state, want) in states.items():
        got = ap.candidates(ITEMS, named, state, None, state.get("ranking"))
        assert [i["id"] for i in got] == want, (case, got)


def test_a_ranking_orders_the_candidates() -> None:
    """513 R3: under a ranking the ranked seeds come first, in its order, then any other ready
    candidate in `next_up`'s order."""
    named = ap.bounds_of(["2026-11-21-1", "2026-11-21-2", "2026-11-21-3"], None, 5, 1, None)
    one = {"priority": "normal", "by": "named", "why": "x"}
    ranking = [{**one, "seed": "2026-11-21-3", "place": 1},
               {**one, "seed": "2026-11-21-1", "place": 2}]  # fmt: skip
    got = [i["id"] for i in ap.candidates(ITEMS, named, None, None, ranking)]
    assert got == ["2026-11-21-3", "2026-11-21-1", "2026-11-21-2"], got
    swapped = [{**r, "place": 3 - r["place"]} for r in ranking]
    got = [i["id"] for i in ap.candidates(ITEMS, named, None, None, swapped)]
    assert got == ["2026-11-21-1", "2026-11-21-3", "2026-11-21-2"], got
    assert [i["id"] for i in ap.candidates(ITEMS, named)] == [
        "2026-11-21-1", "2026-11-21-2", "2026-11-21-3"
    ], "no ranking: next_up's order"  # fmt: skip


RANKED = [
    {"seed": "2026-11-21-3", "place": 1, "priority": "high", "by": "judged",
     "why": "fixes the crash — the one the instruction led with"},
    {"seed": "2026-11-21-1", "place": 2, "priority": "normal", "by": "named",
     "why": "named by the person"},
]  # fmt: skip
RANKING_TEXT = (
    "# Ranking\n\nThe supervisor's reading of tonight's instruction.\n\n"
    "1. 2026-11-21-3 — high — judged — fixes the crash — the one the instruction led with\n"
    "2. 2026-11-21-1 — normal — named — named by the person\n"
)


def _ranking(root: Path, text: str) -> Path:
    path = root / ap.RANKING_FILE
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


@pytest.mark.parametrize(
    "shape",
    [
        "as written",
        "double dashes",
        "backticks",
        "parenthesis",
        "any case",
        "extra spaces",
        "with a fence",
    ],
)
def test_the_ranking_reads_in_several_shapes(tmp_path, shape) -> None:
    """513 R5: each shape reads as the same lines, skipping headings, prose and fenced blocks;
    a missing file, or one holding no ranking line, is no ranking."""
    found = [{"id": "2026-11-21-1"}, {"id": "2026-11-21-3"}]
    text = {
        "as written": RANKING_TEXT,
        "double dashes": RANKING_TEXT.replace(" — ", " -- ").replace("crash -- the", "crash — the"),
        "backticks": RANKING_TEXT.replace("2026-11-21-3 —", "`2026-11-21-3` —").replace(
            "2. 2026-11-21-1", "2. `2026-11-21-1`"),
        "parenthesis": RANKING_TEXT.replace("1. ", "1) ").replace("2. ", "2) "),
        "any case": RANKING_TEXT.replace("— high — judged", "— HIGH — Judged").replace(
            "normal — named", "Normal — NAMED"),
        "extra spaces": RANKING_TEXT.replace(
            "1. 2026-11-21-3 — high", "  1.   2026-11-21-3  —  high").replace(
            "— named — named by", "—   named  —  named by"),
        "with a fence": RANKING_TEXT + "\n```\n3. 2026-11-21-2 — low — judged — an example\n```\n",
    }[shape]  # fmt: skip
    path = _ranking(tmp_path, text)
    lines, problems, sha = ap.read_ranking(tmp_path, found)
    assert problems == [] and lines == RANKED, (shape, problems, lines)
    assert sha == hashlib.sha256(path.read_bytes()).hexdigest()
    assert ap.RANKING_FILE == factory.run_records.REPORTS / "autopilot-ranking.md"
    path.write_text("# Ranking\n\nNothing ranked yet: see 2026-11-21-3 later.\n", "utf-8")
    assert ap.read_ranking(tmp_path, found) == ([], [], None), "no ranking line"
    path.write_text("", "utf-8")
    assert ap.read_ranking(tmp_path, found) == ([], [], None), "written empty"
    path.unlink()
    assert ap.read_ranking(tmp_path, found) == ([], [], None), "no file"


RANKING_PROBLEMS = {
    "no number": (
        RANKING_TEXT.replace("2. 2026-11-21-1", "- 2026-11-21-1"),
        "2026-11-21-1 has no number: start its line with its place",
    ),
    "numbers": (
        RANKING_TEXT.replace("2. 2026", "3. 2026"),
        "the places run 1, 3: number the lines 1 to 2, each once",
    ),
    "priority": (
        RANKING_TEXT.replace("— high —", "— urgent —"),
        '2026-11-21-3\'s priority "urgent" is none of high, normal or low: write one of them',
    ),
    "source": (
        RANKING_TEXT.replace("— judged —", "— guessed —"),
        '2026-11-21-3\'s source "guessed" is neither named nor judged: write named',
    ),
    "empty why": (
        RANKING_TEXT.replace("— named — named by the person", "— named —"),
        "2026-11-21-1 gives no why: end its line with one on why it sits there",
    ),
    "twice": (
        RANKING_TEXT + "3. 2026-11-21-1 — low — named — again\n",
        "2026-11-21-1 is placed twice: keep one line for it",
    ),
    "not a candidate": (
        RANKING_TEXT + "3. 2026-11-21-9 — low — judged — not in the bounds\n",
        "2026-11-21-9 isn't a candidate within the bounds and the goal: take its line out",
    ),
    "left out": (
        RANKING_TEXT.replace("2. 2026-11-21-1 — normal — named — named by the person\n", ""),
        "the ranking leaves out 2026-11-21-1: give it a line",
    ),
}


@pytest.mark.parametrize("case", list(RANKING_PROBLEMS))
def test_each_ranking_problem_says_how_to_fix_it(tmp_path, case) -> None:
    """513 R6: each problem is one line naming it and how to fix it, and only that problem."""
    text, said = RANKING_PROBLEMS[case]
    _ranking(tmp_path, text)
    _, problems, sha = ap.read_ranking(tmp_path, [{"id": "2026-11-21-1"}, {"id": "2026-11-21-3"}])
    assert sha and len(problems) == 1 and said in problems[0], (case, problems)


def test_a_theme_goal_keeps_a_named_unranked_seed() -> None:
    """513 R4: a theme goal's scope holds the theme's seeds of either group, so a named `decide`
    seed of the theme stays in; an unnamed one is still no candidate."""
    goal = ap.resolve_goal("theme:drafts", {"goals": [], "milestones": []}, ITEMS)[0]
    assert goal["scope"] == ["2026-11-21-1", "2026-11-21-3"], goal["scope"]
    named = ap.bounds_of(["2026-11-21-1", "2026-11-21-3"], None, 5, 1, None)
    got = [i["id"] for i in ap.candidates(ITEMS, named, None, goal)]
    assert got == ["2026-11-21-1", "2026-11-21-3"], got
    every = ap.bounds_of(None, None, 5, 1, None)
    assert [i["id"] for i in ap.candidates(ITEMS, every, None, goal)] == ["2026-11-21-1"]


def test_a_seed_with_an_issue_is_a_candidate_only_when_named() -> None:
    """D9: a seed whose `Issue:` line names a public issue (or can't be read) is a candidate only
    when `--seeds` names it: text an outsider wrote is built unseen only by the person's choice."""
    items = [
        {"id": S1, "group": "ready", "theme": None, "issues": [12]},
        {"id": S2, "group": "ready", "theme": None, "issues": None},
        {"id": S3, "group": "ready", "theme": None, "issues": []},
    ]
    every = ap.bounds_of(None, None, 5, 1, None)
    assert [i["id"] for i in ap.candidates(items, every)] == [S3]
    named = ap.bounds_of([S1, S2], None, 5, 1, None)
    assert [i["id"] for i in ap.candidates(items, named)] == [S1, S2]


def test_autopilot_preview_writes_nothing(tmp_path, capsys, fake_sdlc, no_env) -> None:
    """R8: `--preview` gives the question and what its yes option shows (the bounds, the base
    branch's limits, the first candidates, that every call is autopilot's) and writes nothing
    while no ranking is needed and `--seeds` names none (520)."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    before = _tree_state(root)
    code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
    assert code == 0, out
    assert _tree_state(root) == before, "nothing written anywhere"
    assert out["question"].endswith("(yes / no)") and "$20.0" in out["question"]
    assert "review debt reaches 12" in out["question"]
    shown = out["shown"]
    for said in (
        "themes: drafts",
        "$20.0",
        "hours: 6.0",
        "Tier 1 at most",
        "parallel: 3",
        "review debt limit 12",
        "2026-11-21-1",
        "never as yours",
    ):
        assert said in shown, said
    assert "2026-11-21-2" not in shown, "outside the themes"
    assert out["config"]["guards"] == [".sdlc/SDLC.md", ".sdlc/REVIEW.md"]
    # 231 R5: with no doc, the theme the bounds hold is proposed, and the yes approves it.
    assert out["goal"]["arg"] == "theme:drafts" and out["goal"]["source"] == "register", out
    assert out["question"].startswith(
        'Run autopilot toward theme:drafts "the drafts theme" (register) until $20.0'
    ), out["question"]
    assert shown.startswith("Goal:\n") and "theme:drafts" in shown.split("Bounds:")[0]
    code, out = _run(
        capsys, ap.cmd_autopilot, root, "preview", None, None, 20.0, 6.0, 1, "Make drafts fast"
    )
    assert code == 0 and out["goal"]["source"] == "stated", out
    assert 'toward Make drafts fast "Make drafts fast" (stated)' in out["question"]
    assert "theme:drafts" in out["shown"].split("Bounds:")[0], "an alternative"
    assert _tree_state(root) == before, "nothing written by either"
    # 513 R7: a ranking file present is read, and still nothing is written.
    _ranking(root, "1. 2026-11-21-1 — high — judged — the crash comes first\n")
    before = _tree_state(root)
    code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
    assert code == 0 and out["ranking"]["lines"] and out["ranking"]["problems"] == [], out
    assert _tree_state(root) == before, "nothing written with a ranking either"


@pytest.mark.parametrize("seeds", [["2026-11-21-1", "2026-11-21-3"], ["2026-11-21-1"]])
def test_a_preview_for_a_ranking_writes_only_the_ignore_file(
    tmp_path, capsys, fake_sdlc, no_env, seeds
) -> None:
    """520: a preview that needs a ranking, or names `--seeds`, writes `.sdlc/reports/.gitignore`
    and nothing else, never the ranking; a refused goal writes nothing."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    before = _tree_state(root)
    code, out = _run(capsys, ap.cmd_autopilot, root, "preview", seeds, None, 20.0, 6.0, None, "M9")
    assert code == 1 and out["refusals"], out
    assert _tree_state(root) == before, "nothing written by a refusal"
    code, out = _run(capsys, ap.cmd_autopilot, root, "preview", seeds, None, 20.0, 6.0, None,
                     "Keep drafts")  # fmt: skip
    assert code == 0 and out["ranking"]["needed"] is (len(seeds) == 2), out
    ignore = root / ".sdlc" / "reports" / ".gitignore"
    assert _tree_state(root) == {**before, ignore.as_posix(): b"*\n"}


def test_the_ranking_file_is_ignored_before_it_is_written(
    tmp_path, capsys, fake_sdlc, no_env
) -> None:
    """520: where no factory step has run, the preview leaves the ignored folder, so the ranking
    the skill writes next never shows in the main checkout's `git status`."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "--allow-empty", "-m", "clean")
    assert not (root / ".sdlc" / "reports").exists()
    code, out = _ranked_preview(root, capsys)
    assert code == 0 and out["ranking"]["needed"], out
    _ranking(root, RANKING_TEXT)
    status = subprocess.run(
        ["git", "status", "--porcelain", "--untracked-files=all"],
        cwd=root, capture_output=True, text=True, encoding="utf-8", check=True,
    )  # fmt: skip
    assert status.stdout == "", status.stdout


RANK_HEAD = (
    "Ranking (proposed by the supervisor, yours to change before the yes; the run's own, never "
    "written to the register):"
)
RANK_CLAUSE = ", in the order of the ranking shown (the run's own, never written to the register)"
RANKING_CHANGED = (
    "the ranking changed since the preview showed it: run --preview again and ask again"
)


def _ranked_preview(root: Path, capsys) -> tuple[int, dict]:
    """`--preview` naming the ready seed and the unranked one, toward a stated goal."""
    return _run(capsys, ap.cmd_autopilot, root, "preview", ["2026-11-21-1", "2026-11-21-3"],
                None, 20.0, 6.0, None, "Keep drafts")  # fmt: skip


def test_the_preview_shows_the_ranking(tmp_path, capsys, fake_sdlc, no_env) -> None:
    """513 R7, R3: `ranking` is read whole, the candidates come in its order, and `shown` holds
    its block right after the bounds, budgets and guards, in place of the first candidates."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    path = _ranking(root, RANKING_TEXT)
    code, out = _ranked_preview(root, capsys)
    assert code == 0, out
    assert out["ranking"] == {
        "path": ".sdlc/reports/autopilot-ranking.md",
        "needed": True,
        "hash": hashlib.sha256(path.read_bytes()).hexdigest(),
        "lines": RANKED,
        "problems": [],
    }, out["ranking"]
    assert [i["id"] for i in out["candidates"]] == ["2026-11-21-3", "2026-11-21-1"]
    shown = out["shown"].splitlines()
    at = next(n for n, ln in enumerate(shown) if ln.startswith("- another goal is"))
    assert shown[at + 1] == "Bounds:", "520: the bounds come before the ranking"
    at = shown.index(ap.own_line(root))
    assert shown[at + 1 : at + 4] == [
        RANK_HEAD,
        "1. 2026-11-21-3 high, judged in scope by the supervisor: fixes the crash — the one the "
        "instruction led with",
        "2. 2026-11-21-1 normal, named by you: named by the person",
    ], shown
    assert shown[at + 4].startswith("Every call autopilot makes"), "the ranking whole, no cap line"
    assert not any(ln.startswith("First candidates") for ln in shown), "the ranking replaces it"
    assert RANK_CLAUSE in out["question"], out["question"]
    _ranking(root, "")
    code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, None, 20.0, 6.0, None,
                     "Keep drafts")  # fmt: skip
    assert out["ranking"]["needed"] is False and out["ranking"]["hash"] is None, out["ranking"]
    assert "First candidates toward the goal, in rank order:" in out["shown"]
    assert RANK_HEAD not in out["shown"] and RANK_CLAUSE not in out["question"]


def test_a_long_ranking_never_hides_the_bounds(
    tmp_path, capsys, fake_sdlc, no_env, monkeypatch
) -> None:
    """520: with 30 ranked seeds every bounds, budget and guard line is within the dialog's first
    40 lines, the block shows 20 and names the file holding the rest; the hash, the `lines`, the
    question and what `--begin` fixes are still the whole ranking's."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    ids = [f"2026-11-22-{n}" for n in range(1, 31)]
    status = {"next_up": {"items": [{**ITEMS[2], "id": i} for i in ids]}}

    def sdlc(args, cwd):
        data = DOCS if args[0] == "config" else status
        return 0, data, json.dumps(data)

    monkeypatch.setattr(factory, "_sdlc", sdlc)
    # Judged above the cut, named below it, so the line counts none judged (526).
    lines = [f"{n}. {i} — normal — {'judged' if n <= 20 else 'named'} — why {n}"
             for n, i in enumerate(ids, 1)]  # fmt: skip
    path = _ranking(root, "\n".join(lines) + "\n")

    def previewed(seeds: list[str]) -> dict:
        code, out = _run(capsys, ap.cmd_autopilot, root, "preview", seeds, None, 20.0, 6.0, None,
                         "Keep drafts")  # fmt: skip
        assert code == 0 and out["question"], out
        return out

    out = previewed(ids)
    shown = out["shown"].splitlines()
    head = shown.index(RANK_HEAD)
    for said in ("Bounds:", "- seeds: ", "- dollar cap: ", "Budgets ", "- review debt limit ",
                 "- change risk limit ", "- guards: ", ap.own_line(root)):  # fmt: skip
        at = next(n for n, ln in enumerate(shown) if ln.startswith(said))
        assert at < min(40, head), (said, at, head)
    assert shown[head + 20].startswith(f"20. {ids[19]} "), shown[head + 20]
    assert shown[head + 21] == "- … 10 more in .sdlc/reports/autopilot-ranking.md"
    assert len(shown) <= 40, "the whole text fits the dialog"
    assert out["ranking"]["hash"] == hashlib.sha256(path.read_bytes()).hexdigest()
    assert [r["seed"] for r in out["ranking"]["lines"]] == ids
    assert RANK_CLAUSE in out["question"]
    code, begun = _run(capsys, ap.cmd_autopilot, root, "begin", ids, None, 20.0, 6.0, None,
                       "Keep drafts", out["ranking"]["hash"])  # fmt: skip
    assert code == 0 and [r["seed"] for r in begun["ranking"]] == ids, begun
    _ranking(root, "\n".join(lines[:20]) + "\n")
    assert "- … " not in previewed(ids[:20])["shown"], "20 seeds are shown whole"


def test_a_cut_ranking_says_how_many_it_hides_were_judged() -> None:
    """526: past the cut, the last line counts the seeds the supervisor judged in scope among the
    cut ones alone, never those shown above it."""
    judged = {1, 2, 3, 21, 24, 27, 30}
    lines = [{"seed": f"2026-11-22-{n}", "place": n, "priority": "normal",
              "by": "judged" if n in judged else "named", "why": f"why {n}"}
             for n in range(1, 31)]  # fmt: skip
    ranking = {"path": ".sdlc/reports/autopilot-ranking.md", "lines": lines}
    assert ap.ranking_block(ranking)[-1] == (
        "- … 10 more (4 judged in scope by the supervisor) in .sdlc/reports/autopilot-ranking.md"
    )


def test_the_preview_asks_nothing_without_a_needed_ranking(
    tmp_path, capsys, fake_sdlc, no_env
) -> None:
    """513 R8: an unranked candidate with no ranking, or with a ranking that has problems, gives
    no question: `warnings` names the file to write, or each problem."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    code, out = _ranked_preview(root, capsys)
    assert code == 0 and out["question"] is None and out["ranking"]["needed"], out
    assert any(".sdlc/reports/autopilot-ranking.md" in w and "2026-11-21-3" in w
               for w in out["warnings"]), out["warnings"]  # fmt: skip
    _ranking(root, RANKING_TEXT.replace("— high —", "— urgent —"))
    code, out = _ranked_preview(root, capsys)
    assert code == 0 and out["question"] is None, out
    assert any('priority "urgent"' in w for w in out["warnings"]), out["warnings"]
    _ranking(root, RANKING_TEXT)
    assert _ranked_preview(root, capsys)[1]["question"], "a valid ranking: the question"


def test_the_question_offers_a_change_of_ranking() -> None:
    """513 R9: with a ranking the question names its order after `within these bounds` and offers
    `change the ranking`; without one it is the question as it was."""
    goal = {"arg": "M1", "title": "Drafts reopen", "source": "direction"}
    bounds, cfg = {"usd": 5.0, "hours": 1.0}, {"debt": 40, "risk": 30}
    plain = ap.preview_question(goal, bounds, cfg, "make deploy")
    ranked = ap.preview_question(goal, bounds, cfg, "make deploy", ranked=True)
    assert plain.endswith("? (yes / no)") and "ranking" not in plain, plain
    assert ranked.endswith("? (yes / change the ranking / no)"), ranked
    assert "within these bounds" + RANK_CLAUSE + ", opens their intents" in ranked, ranked
    assert ranked.replace(RANK_CLAUSE, "").replace(" / change the ranking", "") == plain


@pytest.mark.parametrize(
    "case, why",
    [
        ("no table", "no [autopilot] enabled = true"),
        ("off", "no [autopilot] enabled = true"),
        ("land.auto off", "land.auto is off"),
        ("a train runs", "a train --run is under way"),
        ("an autopilot runs", "an autopilot --run is under way"),
        ("no dollars", "a dollar cap"),
        ("no hours", "need hours"),
        ("a run is begun", "an autopilot run is under way"),
        ("no goal", "the bounds need a goal (--goal), the one --preview named"),
        ("a closed milestone", "M2 isn't an open goal or milestone in the direction doc"),
        ("unranked, no --ranking", "2026-11-21-3 nobody ranked in the register, and no --ranking"),
        ("--ranking, no file", "holds no ranking: run --preview again and ask again"),
        ("a changed ranking", RANKING_CHANGED),
        ("a ranking with problems", 'priority "urgent" is none of high, normal or low'),
        ("a ranking shown, no --ranking", "and no --ranking: pass the hash --preview printed"),
        ("--ranking not a hash", "--ranking is the sha256 --preview printed"),
    ],
)
def test_autopilot_begin_refusals(tmp_path, capsys, fake_sdlc, no_env, case, why) -> None:
    """R9: each refusal writes nothing; with none, the state is written in the git common dir.
    513 R10: a ranking needed and not passed, passed with no file, changed since the preview, or
    with problems against the candidates now, is refused too, and the file is left as it was."""
    root = _change(tmp_path)
    toml = {
        "no table": "",
        "off": "[autopilot]\nenabled = false\n",
        "land.auto off": ENABLED + "\n[land]\nauto = false\n",
    }.get(case, ENABLED)
    if toml:
        _on_main(root, toml)
    usd = None if case == "no dollars" else 10.0
    hours = None if case == "no hours" else 2.0
    state = _common(root) / factory.run_records.AUTOPILOT_STATE
    if case == "a run is begun":
        state.write_text(json.dumps({"id": "x", "started": "2026-11-21T00:00:00Z"}), "utf-8")
    named = ["2026-11-21-1", "2026-11-21-3"]
    seeds, sha, text = {
        "unranked, no --ranking": (named, None, None),
        "--ranking, no file": (named, "0" * 64, None),
        "a changed ranking": (named, "0" * 64, RANKING_TEXT),
        "a ranking with problems": (named, "its own", RANKING_TEXT.replace("— high", "— urgent")),
        "a ranking shown, no --ranking": (named[:1], None, "1. 2026-11-21-1 — high — named — x\n"),
        "--ranking not a hash": (named, "a; rm -rf x", RANKING_TEXT),
    }.get(case, (None, None, None))
    if text is not None:
        path = _ranking(root, text)
        sha = hashlib.sha256(path.read_bytes()).hexdigest() if sha == "its own" else sha
    before = _tree_state(root)
    lock = {"a train runs": factory.train.run_lock, "an autopilot runs": ap.autopilot_lock}
    goal = {"no goal": None, "a closed milestone": "M2"}.get(case, "Keep drafts")
    args = (ap.cmd_autopilot, root, "begin", seeds, None, usd, hours, None, goal, sha)
    if case in lock:
        with lock[case](root) as held:
            assert held
            code, out = _run(capsys, *args)
    else:
        code, out = _run(capsys, *args)
    assert code == 1 and any(why in r for r in out["refusals"]), out
    assert _tree_state(root) == before, "nothing written"


def test_autopilot_begin_writes_the_state_once(tmp_path, capsys, fake_sdlc, no_env) -> None:
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        f"# Inbox\n\n> The register.\n\n```\n## [2026-01-01-1] [idea] An example\n```\n\n"
        f"## [{S1}] [idea] Keep drafts\n\nKeep them.\n\n### [2026-11-21-8] not an entry\n",
        encoding="utf-8",
    )
    code, out = _run(
        capsys, ap.cmd_autopilot, root, "begin", None, ["drafts"], 10.0, 2.0, None, "theme:drafts"
    )
    assert code == 0 and out["state"] == "begun", out
    state = ap.read_state(root)
    # 231 R6, R11: the goal the preview named, resolved again, and the register's ids at the start.
    assert state["goal"] == {
        "source": "register",
        "arg": "theme:drafts",
        "title": "the drafts theme",
        "serves": [],
        "scope": ["2026-11-21-1", "2026-11-21-3"],  # 513 R4: the theme's seeds of either group
    }, state["goal"]
    assert state["register"] == {"start": [S1]}, "a fenced example is no entry"
    assert state["bounds"] == {
        "seeds": [],
        "themes": ["drafts"],
        "usd": 10.0,
        "hours": 2.0,
        "level": 2,
    }
    assert state["config"]["debt"] == 12 and state["config"]["enabled"] is True
    assert state["config"]["land_batch"] == 5, "land.batch fixed at --begin"
    assert not list(root.glob(".sdlc/reports/**/*")), "nothing in a tree"
    assert "ranking" not in state, "513 R11: no ranking, no key"


def test_begin_fixes_the_ranking_and_removes_its_file(tmp_path, capsys, fake_sdlc, no_env) -> None:
    """513 R11: `--begin --ranking <the hash shown>` writes the ranking's lines into the state,
    prints them, and removes the file, so no later preview reads a stale one."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    path = _ranking(root, RANKING_TEXT)
    code, shown = _ranked_preview(root, capsys)
    assert code == 0 and shown["question"], shown
    code, out = _run(capsys, ap.cmd_autopilot, root, "begin", ["2026-11-21-1", "2026-11-21-3"],
                     None, 10.0, 2.0, None, "Keep drafts", shown["ranking"]["hash"])  # fmt: skip
    assert code == 0 and out["state"] == "begun", out
    assert out["ranking"] == RANKED and ap.read_state(root)["ranking"] == RANKED
    assert not path.exists(), "the file is taken into the state"


def test_autopilot_config_is_read_from_the_base_branch(tmp_path, capsys, fake_sdlc, no_env) -> None:
    """R28: the change's own `factory.toml` raising a limit changes nothing: every value is the
    base branch's, fixed in the state at `--begin`."""
    root = _change(tmp_path)
    _on_main(
        root,
        ENABLED + 'risk = 9\nparallel = 2\nguards = ["src/**"]\n'
        "[autopilot.debt_weights]\nlook = 7\n[autopilot.risk_weights]\nsensitive = 5\n"
        "pushed = 3\n",
    )
    (root / ".sdlc" / "factory.toml").write_text(
        "[autopilot]\nenabled = true\ndebt = 999\nrisk = 999\nparallel = 9\nguards = []\n",
        encoding="utf-8",
    )
    cfg, warnings = ap.autopilot_config(root)
    assert (cfg["debt"], cfg["risk"], cfg["parallel"], cfg["guards"]) == (12, 9, 2, ["src/**"])
    assert cfg["debt_weights"]["look"] == 7 and cfg["risk_weights"]["sensitive"] == 5
    assert cfg["risk_weights"]["pushed"] == 3 and not warnings
    code, out = _run(capsys, ap.cmd_autopilot, root, "begin", None, None, 10.0, 2.0, None, "Go")
    assert code == 0, out
    assert ap.read_state(root)["config"]["debt"] == 12


def test_a_retired_risk_weight_is_a_warning(tmp_path, fake_sdlc, no_env) -> None:
    """456 R7, R20: a host's weight for `fixed` or `kept`, kinds the landing no longer gives, is a
    warning naming it retired, never a refusal and never a weight; `unbuilt` weighs 3."""
    root = _change(tmp_path)
    _on_main(root, ENABLED + "[autopilot.risk_weights]\nfixed = 4\nkept = 5\nsensitive = 5\n")
    cfg, warnings = ap.autopilot_config(root)
    assert [w.split(" is retired")[0] for w in warnings] == [
        "autopilot.risk_weights.fixed",
        "autopilot.risk_weights.kept",
    ], warnings
    assert "fixed" not in cfg["risk_weights"] and "kept" not in cfg["risk_weights"]
    assert cfg["risk_weights"]["sensitive"] == 5 and cfg["risk_weights"]["unbuilt"] == 3


def test_autopilot_never_runs_a_patch_round(tmp_path, capsys, monkeypatch, as_the_person) -> None:
    """456 R23: a patch round is the person's: under autopilot `patch`, `gate --patch`,
    `patch-verdicts --record` and every patch task are refused, writing nothing, and the loop's
    step table names none of them. A plain `patch-verdicts` still reads."""
    root = _change(tmp_path, 2, "test")
    _gate_config(root, "true")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").write_text("DECISION: READY\n\nIt does.\n", encoding="utf-8")
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] D1 (code round 1, default): Page at 50? → decided: 100\n",
        encoding="utf-8",
    )
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    before = _files(folder)
    code, out = _run(capsys, factory.patch_round.cmd_patch, root, "008", None)
    assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
    assert _files(folder) == before, "a refused patch writes nothing"

    monkeypatch.setattr(factory, "autopilot_running", lambda root: False)
    assert _run(capsys, factory.patch_round.cmd_patch, root, "008", None)[0] == 0
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    before = _files(folder)
    code, out = _run(capsys, factory.cmd_gate, root, "008", False, False, True)
    assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
    for task in factory.PATCH_TASKS:
        role = "code" if task.endswith(("review", "mend")) else None
        code, out = _run(capsys, factory.cmd_agent, root, "008", task, role, None)
        assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], (task, out)
    code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, root, "008", True)
    assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
    code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, root, "008", False)
    assert code == 0 and out["next"] == "build", out
    assert _files(folder) == before, "nothing a refusal reached was written"

    named = {t[0] for steps in ap.AUTOPILOT_STEPS.values() for t in steps}
    tasks = {t[t.index("--task") + 1] for steps in ap.AUTOPILOT_STEPS.values() for t in steps
             if "--task" in t}  # fmt: skip
    assert not named & {"patch", "patch-verdicts"}, named
    assert not tasks & set(factory.PATCH_TASKS), tasks
    assert all("--patch" not in t for steps in ap.AUTOPILOT_STEPS.values() for t in steps)


def test_default_guards_hold_the_sensitive_paths(tmp_path, fake_sdlc, no_env) -> None:
    """D8: `guards` unset is the base branch's policy and review docs, its `[review] irreversible`
    and its `[review] sensitive`; the change's own `[review]` adds nothing. The code that runs
    the run is held whatever `guards` says (248), never by this list."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    _on_main(
        root,
        '[review]\nsensitive = ["scripts/closing.py"]\nirreversible = ["db/*.sql"]\n',
        "config.toml",
    )
    (root / ".sdlc" / "config.toml").write_text('[review]\nsensitive = ["mine/**"]\n', "utf-8")
    cfg, _ = ap.autopilot_config(root)
    assert cfg["guards"] == [".sdlc/SDLC.md", ".sdlc/REVIEW.md", "db/*.sql", "scripts/closing.py"]


# ---------------------------------------------------------------- B. the judges (R11)


WRITES = {"Write", "Edit", "Bash", "NotebookEdit", "MultiEdit"}


def test_new_agents_have_no_write() -> None:
    """R11: the planner and the intent-writer read and reply; neither lists a tool that writes or
    runs, and each says it never commits."""
    import frontmatter as fm

    for name in ("autopilot-planner", "intent-writer"):
        post = fm.load(ROOT / "plugins" / "factory" / "agents" / f"{name}.md")
        tools = {t.strip() for t in str(post["tools"]).split(",")}
        assert tools == {"Read", "Grep", "Glob"} and not tools & WRITES, name
        assert "never" in post.content and "commit" in post.content, name
        assert factory.AUTOPILOT_TASKS[{"autopilot-planner": "wave"}.get(name, "intent")] == name


# ---------------------------------------------------------------- B and C. the loop, in process
#
# A main checkout with a register, its changes made by `sdlc.py new` in process. Every step the loop
# takes goes through `ap.run_step`, stood in for by `Steps`: the agents' replies are files it
# writes, `verdicts` reads from a script per change, `answer` is the real command, and a train's
# `--run` lands each change by a `Close` commit on main.

import contextlib  # noqa: E402
import io  # noqa: E402
import threading  # noqa: E402

S1, S2, S3 = "2026-11-21-1", "2026-11-21-2", "2026-11-21-3"
REGISTER = (
    "# Inbox\n\n> The register.\n\n"
    f"## [{S1}] [idea] Keep drafts\n\nKeep them.\n\n"
    f"## [{S2}] [idea] Show kept drafts\n\nList them, after keeping them.\n\n"
    f"## [{S3}] [idea] Trim logs\n\nTrim.\n"
)
SEEDS = [
    {"id": S1, "title": "Keep drafts", "group": "ready", "label": "idea", "theme": None},
    {"id": S2, "title": "Show kept drafts", "group": "ready", "label": "idea", "theme": None},
    {"id": S3, "title": "Trim logs", "group": "ready", "label": "idea", "theme": None},
]
HAPPY = ["build", "gate", "review", "approve", "done"]
READY_DECISION = "DECISION: READY\n\nGood.\n\n- IMPACT: patch\n"
OUT_LOCK = threading.Lock()


def _draft(slug: str, tier: int = 1, depends: str = "") -> str:
    return (
        f"---\nslug: {slug}\ntier: {tier}\ndepends_on: {depends}\n---\n\n# {slug}\n\n"
        "## Problem\n\nIt's missing.\n\n## Outcome\n\n- It's there.\n\n"
        "## Approach\n\nAdd it.\n"
    )


def _quiet(fn, *args, **kwargs) -> tuple[int, dict | None, str]:
    """An in-process command, its stdout caught: its exit, its JSON and its text."""
    buf = io.StringIO()
    with OUT_LOCK, contextlib.redirect_stdout(buf):
        code = fn(*args, **kwargs)
    text = buf.getvalue()
    try:
        data = json.loads(text)
    except ValueError:
        data = None
    return code, data if isinstance(data, dict) else None, text


def _repo(tmp_path: Path, toml: str = ENABLED) -> Path:
    root = tmp_path / "main"
    root.mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    (root / ".sdlc" / "factory.toml").write_text(toml, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


class Steps:
    """The stand-in for `run_step` and `_sdlc`, and the log of every argv the loop ran."""

    def __init__(
        self,
        main: Path,
        monkeypatch,
        drafts: dict,
        wave: list[str] | str,
        readings: dict | None = None,
    ) -> None:
        self.main, self.drafts, self.wave = main, drafts, wave
        self.readings = {k: list(v) for k, v in (readings or {}).items()}
        self.log: list[tuple[str, list[str]]] = []
        self.hooks: dict = {}
        self.briefs: list[str] = []
        self.items = SEEDS
        self.outcomes: list[str] | None = None
        monkeypatch.setattr(ap, "run_step", self)
        monkeypatch.setattr(factory, "_sdlc", self.sdlc)
        monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
        monkeypatch.setenv(
            factory.AUTOPILOT_RUN_ENV, str(_common(main) / factory.run_records.AUTOPILOT_RUN_LOCK)
        )

    def sdlc(self, args, cwd, *, pinned=False):
        if args[0] == "config":
            return 0, DOCS, ""
        if args[:2] == ["status", "--json"]:
            return 0, {"next_up": {"items": self.items}, "outcomes": self.outcomes}, ""
        if args[0] == "preflight":
            return 0, {"checks": {"checks": []}}, ""
        if args[0] == "new":
            code, _, text = _quiet(
                sdlc.cmd_new, self.main, args[1], int(args[3]), None, worktree=True
            )
            return code, None, text
        raise AssertionError(args)

    def slug(self, cwd: Path) -> str:
        return cwd.name.split("-", 1)[1] if cwd.name[:1].isdigit() else ""

    def __call__(self, main: Path, argv: list[str], cwd: Path) -> dict:
        self.log.append((cwd.name, list(argv)))
        if hook := self.hooks.get(argv[0]):
            hook(argv, cwd)
        out = self.reply(argv, cwd)
        code = 1 if out.get("refusals") or out.get("problem") else 0
        return {"argv": list(argv), "code": code, "out": out, "said": ""}

    def reply(self, argv: list[str], cwd: Path) -> dict:
        run = next((self.main / factory.run_records.REPORTS / "autopilot").iterdir())
        if argv[:3] == ["agent", "--task", "wave"]:
            wave = self.wave if isinstance(self.wave, str) else self.wave.pop(0)
            if isinstance(wave, list | dict):
                brief = (run / "briefs" / "wave.md").read_text("utf-8")
                self.briefs.append(brief)
                plan = wave if isinstance(wave, dict) else {"wave": wave}
                wave = _plan_reply(brief, plan["wave"], plan.get("leave"))
            return self.file(run / "waves" / f"wave-{len(self.log)}.md", wave)
        if argv[:3] == ["agent", "--task", "intent"]:
            return self.file(run / "intents" / f"{argv[4]}.md", self.drafts[argv[4]])
        folder = cwd / ".sdlc" / "work" / cwd.name
        num = argv[1] if len(argv) > 1 else ""
        if argv[0] == "verdicts":
            queue = self.readings.setdefault(self.slug(cwd), list(HAPPY))
            nxt = queue.pop(0) if len(queue) > 1 else queue[0]
            reading = nxt if isinstance(nxt, dict) else {"next": nxt}
            return {"round": 1, "limit": 3, "built": 1, "missing": ["code"], **reading}
        if argv[0] == "agent":
            task = argv[argv.index("--task") + 1]
            if task == "approve":
                (folder / "decision.md").write_text(READY_DECISION, encoding="utf-8")
            return {"to": f".sdlc/work/{cwd.name}/build/round-1.md"}
        if argv[0] == "answer":
            return _quiet(factory.cmd_answer, cwd, num, argv[2], "autopilot")[1]
        if argv[0] == "land-check":
            names = [n for n in self.names() if n.split("-")[0] in argv[1:]]
            return {
                "batch": [{"change": n, "signals": [], "signal_kinds": []} for n in names],
                "excluded": [],
            }
        if argv[:2] == ["train", "--begin"]:
            self.batch = [n for n in self.names() if n.split("-")[0] in argv[2:-2]]
            # Each change with checks is due: none has an accept record here (632 R3).
            due = [n for n in self.batch
                   if factory.landing._checks_now(cwd / ".sdlc" / "work" / n, cwd)[0]]  # fmt: skip
            return {"state": "begun", "accept": due}
        if argv[:2] == ["train", "--run"]:
            for name in self.batch:
                _git(self.main, "commit", "-q", "--allow-empty", "-m", f"Close {name}")
            return {"landed": list(self.batch), "ejected": [], "done": True}
        return {}

    def names(self) -> list[str]:
        return [b for _, b in factory.worktrees(self.main)[1:]]

    def file(self, path: Path, text: str) -> dict:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return {"to": path.relative_to(self.main).as_posix()}

    def ran(self, *head: str) -> list[tuple[str, list[str]]]:
        return [(c, a) for c, a in self.log if a[: len(head)] == list(head)]


BRIEF_SEED_RE = re.compile(r"^- (\d{4}-\d{2}-\d{2}-\d+) \[", re.M)


def _plan_reply(brief: str, wave: list[str], leave: dict | None = None) -> str:
    """A planner's plan (231 R8) placing every candidate the brief lists: `wave`'s in WAVE lines,
    in its order, `leave`'s (seed to its LEAVE line's kind and reason) left, the rest waiting."""
    found = BRIEF_SEED_RE.findall(brief.partition("## In flight")[0])
    leave = leave or {}
    lines = ["## Drafts get lost", ""]
    lines += [f"- WAVE: {s} — tier 1 — it shares no file with the rest" for s in wave]
    lines += [
        f"- WAITS: {s} — after the wave before it"
        for s in found
        if s not in wave and s not in leave
    ]
    lines += [f"- LEAVE: {s} — {why}" for s, why in leave.items()]
    return "\n".join(lines) + "\n"


def _begin(root: Path, capsys, usd: float = 50.0, **kw) -> dict:
    code, out = _run(
        capsys,
        ap.cmd_autopilot,
        root,
        "begin",
        kw.get("seeds"),
        None,
        usd,
        4.0,
        kw.get("level"),
        kw.get("goal", "Keep drafts working"),
    )
    assert code == 0, out
    return out


def _loop(root: Path, capsys) -> tuple[int, dict]:
    return _run(capsys, ap.cmd_autopilot, root, "run")


def test_autopilot_end_to_end(tmp_path, capsys, monkeypatch) -> None:
    """The spec's dry run: two seeds, the second depending on the first, both opened; the second
    built only after the first's `Close` commit (R13); both landed by=autopilot; a summary naming
    both and every call."""
    root = _repo(tmp_path)
    steps = Steps(
        root,
        monkeypatch,
        {S1: _draft("keep-drafts"), S2: _draft("show-drafts", depends=f"[{S1}]")},
        [[S1, S2], []],
    )
    steps.items = SEEDS[:2]
    (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "direction")
    kept = {p: (root / p).read_bytes() for p in (".sdlc/work/inbox.md", ".sdlc/DIRECTION.md")}
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    assert code == 0, out
    assert {p: (root / p).read_bytes() for p in kept} == kept, "231 R9: never written"
    state = ap.read_state(root)
    names = sorted(state["changes"])
    first, second = names
    assert [state["changes"][n]["place"] for n in names] == ["landed", "landed"], state["changes"]
    order = [(c, a[:2]) for c, a in steps.log]
    close_first = next(i for i, (c, a) in enumerate(steps.log) if a[:2] == ["train", "--run"])
    second_starts = next(i for i, (c, a) in enumerate(steps.log) if c == second)
    assert second_starts > close_first, order
    begins = steps.ran("train", "--begin")
    assert all(_named(a) for _, a in begins), begins
    intent = root / ".claude" / "worktrees" / second / ".sdlc" / "work" / second / "intent.md"
    text = intent.read_text(encoding="utf-8")
    assert f"depends_on: [{first.split('-')[0]}]" in text and "opened_by: autopilot" in text
    summary = (root / out["summary"]).read_text(encoding="utf-8")
    assert first in summary and second in summary and "2 hours" not in summary
    assert summary.count("(intent)") == 2
    assert not steps.ran("cases") and not steps.ran("run-cases") and not steps.ran("upgrade")


def test_a_ranked_run_leaves_the_register_as_it_was(tmp_path, capsys, monkeypatch) -> None:
    """513 R14, R3, R12: a run under a ranking takes the unranked seed it names, plans in the
    approved order, and leaves the register byte for byte as it was: no `Priority:` line added,
    changed or removed."""
    root = _repo(tmp_path)
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts"), S3: _draft("trim-logs")},
                  [[S3, S1], []])  # fmt: skip
    steps.items = [SEEDS[0], SEEDS[1], {**SEEDS[2], "group": "decide"}]
    kept = (root / ".sdlc" / "work" / "inbox.md").read_bytes()
    path = _ranking(root, f"1. {S3} — high — judged — the logs fill the disk\n"
                          f"2. {S1} — low — named — named for tonight\n")  # fmt: skip
    sha = hashlib.sha256(path.read_bytes()).hexdigest()
    code, out = _run(capsys, ap.cmd_autopilot, root, "begin", [S1, S3], None, 50.0, 4.0, None,
                     "Keep drafts working", sha)  # fmt: skip
    assert code == 0 and [r["seed"] for r in out["ranking"]] == [S3, S1], out
    code, out = _loop(root, capsys)
    assert code == 0, out
    assert (root / ".sdlc" / "work" / "inbox.md").read_bytes() == kept, "the register is read only"
    assert b"Priority:" not in kept
    first = steps.briefs[0]
    assert "## Candidates, in the order the person approved" in first, first
    assert first.index(f"- {S3} [") < first.index(f"- {S1} ["), "the approved order"
    state = ap.read_state(root)
    assert sorted(state["seeds"]) == [S1, S3] and all(
        m.get("change") for m in state["seeds"].values()
    ), state["seeds"]
    assert [r["seed"] for r in state["ranking"]] == [S3, S1], "the run never edits its ranking"
    assert [r["seed"] for r in out["ranking"]] == [S3, S1], "the summary's ranking"


def test_the_autopilot_loop_runs_with_no_memo(tmp_path, capsys, monkeypatch) -> None:
    """385 R4: `autopilot --run` entered under an open memo, as `main()` enters it, runs its body
    with none: every `write_state` the loop makes finds `_GIT_MEMO` None, its steps on worker
    threads sharing no memo; once it returns, the outer memo is back, emptied."""
    root = _repo(tmp_path)
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    steps.items = SEEDS[:1]
    _begin(root, capsys)
    real, seen = ap.write_state, []

    def write_state(main: Path, state: dict) -> None:
        seen.append(factory._GIT_MEMO is None)
        real(main, state)

    monkeypatch.setattr(ap, "write_state", write_state)
    with factory.git_memo():
        outer = factory._GIT_MEMO
        assert factory._git(root, "rev-parse", "HEAD")
        code, out = _loop(root, capsys)
        assert factory._GIT_MEMO is outer and outer == {}, "the outer memo, back and emptied"
    assert code == 0, out
    assert seen and all(seen), f"the loop wrote its state with a memo open: {seen}"


def test_a_change_waits_for_what_it_depends_on(tmp_path, capsys, monkeypatch) -> None:
    """R13: a change waits at `stage: plan` while what it depends on has no `Close` commit, and
    the summary says on what: here its dependency is held, so it never builds."""
    root = _repo(tmp_path)
    steps = Steps(
        root,
        monkeypatch,
        {S1: _draft("keep-drafts"), S2: _draft("show-drafts", depends=f"[{S1}]")},
        [[S1, S2], []],
        {"keep-drafts": ["stop"]},
    )
    steps.items = SEEDS[:2]
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    state = ap.read_state(root)
    first, second = sorted(state["changes"])
    assert state["changes"][first]["place"] == "held"
    assert state["changes"][second]["place"] == "waiting"
    assert "waits on" in state["changes"][second]["why"]
    assert not [a for c, a in steps.log if c == second], "it never took a step"
    assert out["in_flight"] == {second: "waiting"}


def test_planner_reply_is_checked_by_the_script(tmp_path, capsys, monkeypatch) -> None:
    """R11, 231 R8: a plan naming a seed that isn't a candidate, or more WAVE lines than the
    room, or leaving a candidate unplaced, is refused and asked once more with the refusal (the
    planner's mend); a second refusal opens nothing."""
    root = _repo(tmp_path, ENABLED + "parallel = 1\n")
    group = "## Drafts get lost\n\n"
    rest = f"- WAITS: {S3} — later\n"
    steps = Steps(
        root,
        monkeypatch,
        {S1: _draft("keep-drafts")},
        [
            group + "- WAVE: 2026-01-01-9 — tier 1 — first\n",
            group + f"- WAVE: {S1} — tier 1 — first\n- WAVE: {S2} — tier 1 — next\n" + rest,
        ],
    )
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    assert len(steps.ran("agent", "--task", "wave")) == 2
    assert not steps.ran("agent", "--task", "intent"), "nothing opened"
    state = ap.read_state(root)
    assert "refused twice" in state["planned_out"] and "past the room for 1" in state["planned_out"]
    assert state["changes"] == {}
    run = next((root / ".sdlc" / "reports" / "autopilot").iterdir())
    brief = (run / "briefs" / "wave.md").read_text(encoding="utf-8")
    refusal = brief.split("## Your last reply was refused")[1]
    for said in ("not candidates: 2026-01-01-9", f"placed in no line: {S1}"):
        assert said in refusal, (said, refusal)


def test_opened_intent_says_autopilot_opened_it(tmp_path, capsys, monkeypatch) -> None:
    """R12: the intent `new` scaffolded keeps its `id:` as written, gains `idea:` and
    `opened_by: autopilot` by line, and holds the draft's body; `vet` reads the key; the change's
    `runs/autopilot.md` records the call."""
    root = _repo(tmp_path)
    Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []], {"keep-drafts": ["stop"]})
    _begin(root, capsys)
    _loop(root, capsys)
    (name,) = ap.read_state(root)["changes"]
    folder = root / ".claude" / "worktrees" / name / ".sdlc" / "work" / name
    text = (folder / "intent.md").read_text(encoding="utf-8")
    head = text.split("---")[1]
    assert re.search(r"^id: 001$", head, re.M), head
    assert re.search(rf"^idea: {S1}$", head, re.M) and re.search(
        r"^opened_by: autopilot$", head, re.M
    )
    assert (
        "## Problem\n\nIt's missing." in text and "slug: keep-drafts" not in text.split("---", 2)[2]
    )
    rec = sdlc.load_change(folder, folder.parents[2])
    assert rec["opened_by"] == "autopilot" and not rec["errors"], rec["errors"]
    line = sdlc._change_lines({**rec, "age_days": 0, "unfilled": [], "artifacts": []}, {})[0]
    assert "opened by autopilot" in line
    bad = folder.parent / "009-odd"
    bad.mkdir()
    (bad / "intent.md").write_text(text.replace("opened_by: autopilot", "opened_by: me"), "utf-8")
    assert any("opened_by:" in e for e in sdlc.load_change(bad, folder.parents[2])["errors"])
    record = (folder / "runs" / "autopilot.md").read_text(encoding="utf-8")
    assert f"opened from seed {S1}" in record and "held:" in record


SCAFFOLD = (
    "---\nid: 007\nslug: keep-drafts\ntier: 1\nstage: plan\nidea:\ndepends_on:\n---\n\n"
    "# 007 — TITLE\n"
)


def test_opened_intent_stamps_serves_origin_and_number() -> None:
    """253: `opened_intent()` sets `serves:` and `origin:` by line beside `idea:`, `id:` kept as
    written, and gives the body's `# NNN` heading the change's number; a `serves` of None (no
    product doc) writes no line, since `vet` refuses one there."""
    draft = (
        "---\nslug: keep-drafts\ntier: 1\nserves: [O9]\n---\n\n# NNN — Keep drafts\n\n"
        "## Problem\n\nNo NNN here is touched.\n\n# NNN — a later heading\n"
    )
    text = ap.opened_intent(SCAFFOLD, draft, S1, [], number="007", serves="[O1, O3]", origin="host")
    head, body = text.split("---")[1], text.split("---", 2)[2]
    assert re.search(r"^id: 007$", head, re.M), head
    assert re.search(r"^serves: \[O1, O3\]$", head, re.M), head
    assert re.search(r"^origin: host$", head, re.M), head
    assert re.search(rf"^idea: {S1}$", head, re.M), head
    assert "serves: [O9]" not in text, "the writer's line is the script's to choose"
    assert body.lstrip().startswith("# 007 — Keep drafts\n"), body
    assert "No NNN here is touched." in body and "# NNN — a later heading" in body
    bare = ap.opened_intent(SCAFFOLD, draft, S1, [], number="007", serves=None, origin="self")
    assert "serves:" not in bare.split("---")[1] and "origin: self" in bare


def test_opened_intent_leaves_its_own_issue_off_closes() -> None:
    """585 R10: the seed's issues go on `closes:` less the change's own number, the one `new` took
    from the seed's issue; with none left, no `closes:` line at all."""
    draft = "---\nslug: keep-drafts\ntier: 1\n---\n\n# NNN — Keep drafts\n"
    head = ap.opened_intent(SCAFFOLD, draft, S1, [], [7, 12], number="007").split("---")[1]
    assert re.search(r"^closes: \[12\]$", head, re.M), head
    head = ap.opened_intent(SCAFFOLD, draft, S1, [], [7], number="007").split("---")[1]
    assert "closes:" not in head, head
    head = ap.opened_intent(SCAFFOLD, draft, S1, [], [7, 12], number=None).split("---")[1]
    assert re.search(r"^closes: \[7, 12\]$", head, re.M), "with no number, every issue"


def test_intent_serves_prefers_the_goal_then_the_writer() -> None:
    """253: the goal's outcomes when it has open ones (a goal id read through the direction's
    goals), else the writer's own ids the product doc holds open, else `none`; nothing at all
    with no product doc."""
    goals = [{"id": "G1", "serves": ["O1", "O2"]}]
    assert ap.intent_serves({"serves": ["O3"]}, "[O1]", ["O1", "O3"], goals) == "[O3]"
    assert ap.intent_serves({"serves": ["G1", "O3"]}, "", ["O1", "O3"], goals) == "[O1, O3]"
    assert ap.intent_serves({"serves": ["O2"]}, "[O1, O7]", ["O1", "O3"], goals) == "[O1]"
    assert ap.intent_serves(None, "O3, O1", ["O1", "O3"], goals) == "[O3, O1]"
    assert ap.intent_serves({"serves": []}, "none", ["O1"], goals) == "none"
    assert ap.intent_serves(None, "[O2]", ["O1"], goals) == "none", "never a struck outcome"
    assert ap.intent_serves({"serves": ["O1"]}, "[O1]", None, goals) is None


def test_seed_origin_reads_the_register(tmp_path) -> None:
    """253: `origin:` is the seed's `Origin: host` line, never the writer's choice; else `self`."""
    root = tmp_path
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        f"# Inbox\n\n## [{S1}] [bug] Lost\n\nLost it.\n\nOrigin: host\n\n"
        f"## [{S2}] [idea] Kept\n\nOrigin: self\n\n## [{S3}] [idea] Plain\n\nPlain.\n",
        encoding="utf-8",
    )
    assert [ap.seed_origin(root, s) for s in (S1, S2, S3)] == ["host", "self", "self"]


def test_an_opened_intent_passes_vet_with_a_product_doc(tmp_path, capsys, monkeypatch) -> None:
    """253: in a repo with a product doc, the intent autopilot files carries `serves:` (the
    writer's pick kept to the open outcomes), `origin: host` from the seed's `Origin: host` line
    and its number in the heading, and `vet` finds nothing wrong with it as soon as it is filed,
    so the change shows as building, not as needing the person."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "PRODUCT.md").write_text(PRODUCT, encoding="utf-8")
    inbox = root / ".sdlc" / "work" / "inbox.md"
    inbox.write_text(REGISTER.replace("Keep them.\n", "Keep them.\n\nOrigin: host\n"), "utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "product")
    draft = _draft("keep-drafts").replace("tier: 1\n", "tier: 1\nserves: [O3, O2]\n")
    draft = draft.replace("# keep-drafts\n", "# NNN — Keep drafts\n")
    steps = Steps(root, monkeypatch, {S1: draft}, [[S1], []], {"keep-drafts": ["stop"]})
    steps.outcomes = ["O1", "O3"]
    _begin(root, capsys)
    _loop(root, capsys)
    (name,) = ap.read_state(root)["changes"]
    folder = root / ".claude" / "worktrees" / name / ".sdlc" / "work" / name
    text = (folder / "intent.md").read_text(encoding="utf-8")
    head = text.split("---")[1]
    assert re.search(r"^serves: \[O3\]$", head, re.M), head
    assert re.search(r"^origin: host$", head, re.M), head
    assert "\n# 001 — Keep drafts\n" in text and "NNN" not in text, text
    rec = sdlc.load_change(folder, folder.parents[2])
    assert rec["serves"] == ["O3"] and rec["origin"] == "host", rec
    assert not rec["errors"], rec["errors"]


def test_a_seed_with_an_issue_is_opened_with_closes(tmp_path, capsys, monkeypatch) -> None:
    """D9: a seed named in `--seeds` whose `Issue:` line names issues is opened with the `closes:`
    line `/sdlc:intent` writes, so the landing's `issue` signal and the issue's close still work;
    one whose line can't be read is held, never opened without it."""
    root = _repo(tmp_path)
    steps = Steps(
        root,
        monkeypatch,
        {S1: _draft("keep-drafts"), S2: _draft("show-drafts")},
        [[S1, S2], []],
        {"keep-drafts": ["stop"]},
    )
    steps.items = [{**SEEDS[0], "issues": [12, 15]}, {**SEEDS[1], "issues": None}]
    _begin(root, capsys, seeds=[S1, S2])
    _loop(root, capsys)
    state = ap.read_state(root)
    (name,) = state["changes"]
    folder = root / ".claude" / "worktrees" / name / ".sdlc" / "work" / name
    head = (folder / "intent.md").read_text(encoding="utf-8").split("---")[1]
    assert re.search(r"^closes: \[12, 15\]$", head, re.M), head
    assert factory.landing.intent_closes(folder) == "[12, 15]"
    assert "Issue:" in state["seeds"][S2]["why"], state["seeds"][S2]
    assert not steps.ran("agent", "--task", "intent", "--seed", S2), "never drafted"


def test_a_seed_on_its_own_issue_records_it_in_the_ledger(tmp_path, capsys, monkeypatch) -> None:
    """585 R10, R11 (round 1): a seed whose `Issue:` names the issue `new` took as the change's own
    is opened with that number off `closes:`, and the ledger records it, so `intent_closes()`, and
    with it the landing's `issue` signal, still names it."""
    root = _repo(tmp_path)
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []],
                  {"keep-drafts": ["stop"]})  # fmt: skip
    steps.items = [{**SEEDS[0], "issues": [1, 15]}]
    _begin(root, capsys, seeds=[S1])
    _loop(root, capsys)
    (name,) = ap.read_state(root)["changes"]
    assert name.startswith("001-"), name
    folder = root / ".claude" / "worktrees" / name / ".sdlc" / "work" / name
    head = (folder / "intent.md").read_text(encoding="utf-8").split("---")[1]
    assert re.search(r"^closes: \[15\]$", head, re.M), head
    assert set(factory.landing._closes_items(factory.landing.intent_closes(folder))) == {"1", "15"}


ALLOWED = {tuple(t) for ts in ap.AUTOPILOT_STEPS.values() for t in ts}


def _named(argv: list[str]) -> bool:
    """Whether `argv` is one of `AUTOPILOT_STEPS`' templates, filled, or a landing's step."""
    for template in ALLOWED | {tuple(t) for t in ap.TRAIN_COMMANDS.values()}:
        if template[0] == "land-check" and argv[0] == "land-check":
            return True
        if template[:2] == ("train", "--begin") and argv[:2] == ["train", "--begin"]:
            # Its ids, `--by autopilot`, then a `--signals` item a change (817 R4).
            at = argv.index("--by") if "--by" in argv else len(argv)
            items = argv[at + 2 :]
            return argv[at : at + 2] == ["--by", "autopilot"] and items[::2] == ["--signals"] * (
                len(items) // 2
            ) and len(items) % 2 == 0  # fmt: skip
        if len(template) == len(argv) and all(
            t.startswith("{") or t == a for t, a in zip(template, argv, strict=True)
        ):
            return True
    return False


def test_build_step_runs_only_the_named_commands(tmp_path, capsys, monkeypatch) -> None:
    """R14: every step `verdicts` can name is taken by the commands `AUTOPILOT_STEPS` holds, and
    none other; reviewers and mends are started together, one a role."""
    root = _repo(tmp_path)
    readings = {
        "keep-drafts": [
            "build",
            "gate",
            "fix",
            {"next": "review", "missing": ["code", "test"]},
            "arbitrate",
            "rework",
            {"next": "stop", "way": "mend", "mend": ["builder"]},
            "approve",
            "done",
        ]
    }
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []], readings)
    _begin(root, capsys)
    _loop(root, capsys)
    assert all(_named(a) for _, a in steps.log), [a for _, a in steps.log if not _named(a)]
    roles = [a[-1] for _, a in steps.ran("agent") if "--role" in a]
    assert roles == ["code", "test", "builder"]
    snaps = [a for _, a in steps.ran("snapshot")]
    assert snaps and all(a[-1] == "1" for a in snaps), snaps
    assert (
        ap.read_state(root)["changes"][next(iter(ap.read_state(root)["changes"]))]["place"]
        == "landed"
    )


def test_a_handback_is_finished_as_done_is(tmp_path, capsys, monkeypatch) -> None:
    """272: `handback`, a decision in at `stage: build`, is taken as `done` is: `finish()` holds or
    answers, then sets `stage: test`, and the change lands."""
    root = _repo(tmp_path)
    readings = {
        "keep-drafts": [
            "build",
            "gate",
            {"next": "review", "missing": ["code"]},
            "approve",
            "handback",
        ]
    }
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []], readings)
    _begin(root, capsys)
    _loop(root, capsys)
    assert any(a[:1] == ["stage"] and a[-1] == "test" for _, a in steps.ran("stage")), steps.log
    state = ap.read_state(root)
    assert [c["place"] for c in state["changes"].values()] == ["landed"], state["changes"]


def _landing_state(near_for: float | None, ready: int = 1, wait: int = 30) -> dict:
    changes = {f"00{i}-r": {"place": "ready"} for i in range(1, ready + 1)}
    if near_for is not None:
        since = ap._stamp(ap._now() - __import__("datetime").timedelta(seconds=near_for))
        changes["009-b"] = {
            "place": "building",
            "reading": {"next": "approve"},
            "near_since": since,
        }
    return {"changes": changes, "config": {**ap.CONFIG, "wait": wait}}


def test_landing_waits_for_a_nearly_ready_change() -> None:
    """R15: a batch doesn't begin while a change still building sits at `approve` inside the
    wait, unless the ready ones already fill `land.batch`; with nothing nearly ready it begins."""
    assert ap.landing_due(_landing_state(60), 5) == [], "waits for 009"
    assert ap.landing_due(_landing_state(None), 5) == ["001-r"]
    assert ap.landing_due(_landing_state(60, ready=2), 2) == ["001-r", "002-r"], "a full batch"
    far = _landing_state(None)
    far["changes"]["009-b"] = {
        "place": "building",
        "reading": {"next": "build", "round": 1, "limit": 3},
    }
    assert ap.landing_due(far, 5) == ["001-r"], "a change far from ready isn't waited for"


def test_landing_does_not_wait_past_the_wait() -> None:
    """R15: once the nearly ready change has been so for longer than `[autopilot] wait`, the
    batch begins without it."""
    assert ap.landing_due(_landing_state(31 * 60), 5) == ["001-r"]
    assert ap.landing_due(_landing_state(29 * 60), 5) == []


def test_cancel_stops_between_steps_and_a_rerun_resumes(tmp_path, capsys, monkeypatch) -> None:
    """R16: `--cancel` with no run refuses; a cancel written while a step runs lets the step end,
    starts nothing more and ends the run with its summary; a rerun of the run it ended is refused,
    naming `--begin` (729 D5); a run whose loop stopped with no end, as a crash leaves it,
    resumes from the state and never opens a seed twice."""
    root = _repo(tmp_path)
    code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
    assert code == 1 and "no autopilot --run" in out["refusals"][0]
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    steps.items = SEEDS[:1]
    cancel = _common(root) / ap.AUTOPILOT_CANCEL
    steps.hooks["gate"] = lambda argv, cwd: cancel.write_text("cancel\n", encoding="utf-8")
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    assert code == 0 and out["reason"].startswith("cancelled"), out
    gate = next(i for i, (_, a) in enumerate(steps.log) if a[0] == "gate")
    assert len(steps.log) == gate + 1, "nothing started after the step in flight"
    assert not cancel.exists()
    del steps.hooks["gate"]
    code, out = _loop(root, capsys)
    assert code == 1 and "--begin" in out["refusals"][0], out
    state = ap.read_state(root)
    del state["ended"]
    ap.write_state(root, state)
    code, out = _loop(root, capsys)
    assert code == 0 and out["landed"], out
    assert len(steps.ran("agent", "--task", "intent")) == 1, "the seed opened once"


def _one_change(tmp_path, capsys, monkeypatch, readings, toml: str = ENABLED, draft=None) -> tuple:
    root = _repo(tmp_path, toml)
    steps = Steps(
        root,
        monkeypatch,
        {S1: draft or _draft("keep-drafts")},
        [[S1], []],
        {"keep-drafts": readings},
    )
    steps.items = SEEDS[:1]
    _begin(root, capsys)
    return root, steps


def _only(root: Path) -> tuple[str, dict, Path]:
    state = ap.read_state(root)
    (name,) = state["changes"]
    tree = root / ".claude" / "worktrees" / name
    return name, state["changes"][name], tree / ".sdlc" / "work" / name


LEDGER_DEFAULT = "- [ ] D1 (builder round 1, default): Page at 50? Going ahead with 50.\n"
LEDGER_BLOCKING = (
    "- [ ] D2 (builder round 1, blocking): Keep drafts 30 days or forever?\n"
    "  - OPTION: 30 days — within the limit\n  - OPTION: forever — nothing lost\n"
    "  - WHY: the limit\n"
)

# 216's gap (218): a reviewer's default, which no builder made unless a later report says so.
LEDGER_REVIEWER = (
    "- [ ] D1 (security reviewer round 1, default): Guard `[review] sensitive`? Assuming yes.\n"
)


def _writes_ledger(text: str):
    def hook(argv, cwd):
        path = cwd / ".sdlc" / "work" / cwd.name / "decisions.md"
        if not path.is_file():
            path.write_text("# Decisions\n\n" + text, encoding="utf-8")

    return hook


def test_escalations_are_answered_as_defaults_and_recorded(tmp_path, capsys, monkeypatch) -> None:
    """R17: a blocking line is answered with its first option and the builder told; an open
    default at the decision is answered with the kept answer; each `→ decided by autopilot:`,
    never ` → decided: `, and each in the run's `escalations.md` with its options and why."""
    root, steps = _one_change(
        tmp_path,
        capsys,
        monkeypatch,
        ["build", {"next": "decide", "pending": ["D2"]}, "gate", "review", "approve", "done"],
    )
    steps.hooks["decisions"] = _writes_ledger(LEDGER_BLOCKING + LEDGER_DEFAULT)
    _loop(root, capsys)
    name, mine, folder = _only(root)
    assert mine["place"] == "landed", mine
    ledger = (folder / "decisions.md").read_text(encoding="utf-8")
    assert (
        "D2 (builder round 1, blocking): Keep drafts 30 days or forever? → decided by "
        "autopilot: 30 days" in ledger
    )
    assert f"→ decided by autopilot: {factory.run_records.KEPT_ANSWER}" in ledger
    assert " → decided: " not in ledger
    decided = [a for _, a in steps.ran("agent") if "decided" in a]
    assert decided == [["agent", name[:3], "--task", "decided", "--decision", "D2"]]
    run = next((root / ".sdlc" / "reports" / "autopilot").iterdir())
    escalations = (run / "escalations.md").read_text(encoding="utf-8")
    assert f"## {name} D2 (blocking)" in escalations and "- OPTION: forever" in escalations
    assert "- WHY: the limit" in escalations and "- ANSWER: 30 days" in escalations
    assert f"## {name} D1 (default)" in escalations
    assert "decided by autopilot: D2" in (folder / "runs" / "autopilot.md").read_text("utf-8")


class InFlight(Steps):
    """`Steps`, also keeping which commands of each change are running, each held a moment to
    widen the window, and every time a ledger writer (`answer`, `decisions`) ran beside another
    command of its change."""

    WRITERS = ("answer", "decisions")

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.guard, self.flight, self.overlaps = threading.Lock(), [], []

    def __call__(self, main: Path, argv: list[str], cwd: Path) -> dict:
        entry = (cwd.name, argv[0], object())
        with self.guard:
            beside = [e[1] for e in self.flight if e[0] == cwd.name]
            if beside and (argv[0] in self.WRITERS or set(beside) & set(self.WRITERS)):
                self.overlaps.append((cwd.name, argv[0], beside))
            self.flight.append(entry)
        try:
            __import__("time").sleep(0.05)
            return super().__call__(main, argv, cwd)
        finally:
            with self.guard:
                self.flight.remove(entry)


def test_no_ledger_writer_runs_beside_another_step_of_its_change(
    tmp_path, capsys, monkeypatch
) -> None:
    """228 R5: the loop never runs `cmd_answer()` or `cmd_decisions()` beside another command of
    the same change, whose lock (747 R10) would then make one wait on the other: two changes
    built at once, one with a blocking line answered and a review of three roles started
    together, and no ledger writer ever overlaps its own change's other steps."""
    root = _repo(tmp_path)
    roles = {"next": "review", "missing": ["code", "test", "security"]}
    readings = {
        "keep-drafts": [
            "build",
            {"next": "decide", "pending": ["D2"]},
            "gate",
            roles,
            "approve",
            "done",
        ],
        "trim-logs": ["build", "gate", roles, "approve", "done"],
    }
    steps = InFlight(
        root,
        monkeypatch,
        {S1: _draft("keep-drafts"), S3: _draft("trim-logs")},
        [[S1, S3], []],
        readings,
    )
    steps.hooks["decisions"] = _writes_ledger(LEDGER_BLOCKING + LEDGER_DEFAULT)
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    assert code == 0, out
    places = {n: c["place"] for n, c in ap.read_state(root)["changes"].items()}
    assert sorted(places.values()) == ["landed", "landed"], places
    assert len(steps.ran("answer")) >= 3, "the blocking line and the defaults were answered"
    roles_run = [a for _, a in steps.ran("agent") if "--role" in a]
    assert len(roles_run) == 6, "each change's three roles were started"
    assert steps.overlaps == [], steps.overlaps


def test_a_reviewer_s_default_a_later_build_made_lands(tmp_path, capsys, monkeypatch) -> None:
    """218: a reviewer's open default is answered and lands once a builder report of a later
    round says `- BUILT:` for it; a builder's own default needs no such line (the test above)."""
    root, steps = _one_change(tmp_path, capsys, monkeypatch, list(HAPPY))
    steps.hooks["decisions"] = _writes_ledger(LEDGER_REVIEWER)

    def built(argv, cwd):
        folder = cwd / ".sdlc" / "work" / cwd.name
        (folder / "build").mkdir(exist_ok=True)
        (folder / "build" / "round-2.md").write_text("- BUILT: D1: guarded\n", "utf-8")

    steps.hooks["carry"] = built
    _loop(root, capsys)
    _, mine, folder = _only(root)
    assert mine["place"] == "landed", mine
    assert (
        f"D1 (security reviewer round 1, default): Guard `[review] sensitive`? Assuming "
        f"yes. → decided by autopilot: {factory.run_records.KEPT_ANSWER}"
        in (folder / "decisions.md").read_text(encoding="utf-8")
    )


def test_a_fenced_built_line_still_holds_autopilot(tmp_path) -> None:
    """228 R8: a later builder report quoting `- BUILT: D1` inside a code fence never made the
    reviewer's default, so `hold_causes()` still holds the change on it; the same line outside
    the fence clears it."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _ledger(folder, LEDGER_REVIEWER.rstrip("\n"))
    _build_report(root, 2, "```text\n- BUILT: D1: guarded\n```\n")
    mine = {"guards": []}
    causes = ap.hold_causes(root, root, folder, mine)
    assert any("no build made: D1" in c for c in causes), causes
    _build_report(root, 2, "- BUILT: D1: guarded\n")
    assert not any("no build made" in c for c in ap.hold_causes(root, root, folder, mine))


def test_autopilot_never_upgrades(tmp_path, capsys, monkeypatch) -> None:
    """R18: a blocking decision whose recommendation is `upgrade to Tier 2` is held, and a
    reading that names `upgrade` is held: `factory.py upgrade` never runs under the lock."""
    upgrade = (
        "- [ ] D1 (builder round 1, blocking): Upgrade to Tier 2?\n"
        "  - OPTION: upgrade to Tier 2 — needs a spec\n  - OPTION: stay Tier 1 — narrow\n"
    )
    root, steps = _one_change(
        tmp_path, capsys, monkeypatch, ["build", {"next": "decide", "pending": ["D1"]}]
    )
    steps.hooks["decisions"] = _writes_ledger(upgrade)
    _loop(root, capsys)
    _, mine, folder = _only(root)
    assert mine["place"] == "held" and "never upgrades" in mine["why"], mine
    assert "- [ ] D1" in (folder / "decisions.md").read_text(encoding="utf-8")
    assert not steps.ran("upgrade") and not [a for _, a in steps.log if "upgrade" in a]
    root2, steps2 = _one_change(tmp_path / "two", capsys, monkeypatch, ["build", "upgrade"])
    _loop(root2, capsys)
    assert _only(root2)[1]["place"] == "held" and not steps2.ran("upgrade")


def test_autopilot_never_moves_a_requirement(tmp_path, capsys, monkeypatch) -> None:
    """241 R15: a blocking decision recommending `move R<n> to Verification` is held, never
    answered, and a reading that names `move` is held: `factory.py move` never runs under the
    lock, and both hold with `AUTOPILOT_MOVES`."""
    move = (
        "- [ ] D1 (builder round 1, blocking): Move R3 to Verification?\n"
        "  - OPTION: move R3 to Verification — the person checks it\n"
        "  - OPTION: keep R3 — ends ESCALATE\n"
    )
    root, steps = _one_change(
        tmp_path, capsys, monkeypatch, ["build", {"next": "decide", "pending": ["D1"]}]
    )
    steps.hooks["decisions"] = _writes_ledger(move)
    _loop(root, capsys)
    _, mine, folder = _only(root)
    assert mine["place"] == "held" and factory.AUTOPILOT_MOVES in mine["why"], mine
    assert "- [ ] D1" in (folder / "decisions.md").read_text(encoding="utf-8")
    assert not steps.ran("move") and not [a for _, a in steps.log if "move" in a]
    root2, steps2 = _one_change(tmp_path / "two", capsys, monkeypatch, ["build", "move"])
    _loop(root2, capsys)
    held = _only(root2)[1]
    assert held["place"] == "held" and factory.AUTOPILOT_MOVES in held["why"], held
    assert not steps2.ran("move")


@pytest.mark.parametrize(
    "option", ["change R3 to: the list fits 320 pixels", "drop R3", "Change R3 to:"]
)
def test_autopilot_never_rewrites_a_requirement(tmp_path, capsys, monkeypatch, option) -> None:
    """517 R15: a blocking decision recommending `change R<n> to:` or `drop R<n>` is held, never
    answered, and a reading that names `rewrite` is held: `factory.py rewrite` never runs under
    the lock, both hold with `AUTOPILOT_REWRITES`, and spec.md is left as it was."""
    line = (
        "- [ ] D1 (builder round 1, blocking): A direction contradicts R3. Change it?\n"
        f"  - OPTION: {option} — follows the direction\n"
        "  - OPTION: keep R3 — ignores the direction\n"
    )
    root, steps = _one_change(
        tmp_path, capsys, monkeypatch, ["build", {"next": "decide", "pending": ["D1"]}]
    )
    steps.hooks["decisions"] = _writes_ledger(line)
    _loop(root, capsys)
    _, mine, folder = _only(root)
    assert mine["place"] == "held" and factory.AUTOPILOT_REWRITES in mine["why"], mine
    assert "- [ ] D1" in (folder / "decisions.md").read_text(encoding="utf-8")
    assert not steps.ran("rewrite") and not [a for _, a in steps.log if "rewrite" in a]
    root2, steps2 = _one_change(tmp_path / "two", capsys, monkeypatch, ["build", "rewrite"])
    _loop(root2, capsys)
    held, folder2 = _only(root2)[1:]
    assert held["place"] == "held" and factory.AUTOPILOT_REWRITES in held["why"], held
    assert not steps2.ran("rewrite")
    for spec in (folder / "spec.md", folder2 / "spec.md"):
        text = spec.read_text(encoding="utf-8") if spec.is_file() else ""
        assert "(changed by" not in text and "(dropped by" not in text, text


HOLDS = {
    "guards": ('[autopilot]\nenabled = true\nguards = ["src/**"]\n', "touches guarded paths"),
    "contract": (ENABLED, "CONTRACT: the one WAIT"),
    "relax": (ENABLED, "RELAX: narrow allowed-tools"),
    "reconsider": (ENABLED, "reconsider the approach"),
    "gate reason": (ENABLED, "escalated on the gate"),
    "stop": (ENABLED, "verdicts stopped"),
    "checks": (ENABLED, "isn't read-only"),
    "excluded": (ENABLED, "land-check excludes it"),
    "cases": (ENABLED, "skills' cases are in its scope"),
    "unbuilt": (ENABLED, "a reviewer's or the approver's default no build made: D1"),
}


@pytest.mark.parametrize("cause", sorted(HOLDS))
def test_held_change_and_its_dependents_never_land(tmp_path, capsys, monkeypatch, cause) -> None:
    """R19: each cause holds the change: it never lands, the cause is in its `runs/autopilot.md`
    and the summary, and a change depending on it never builds."""
    toml, why = HOLDS[cause]
    root = _repo(tmp_path, toml)
    readings = {"keep-drafts": ["stop"] if cause == "stop" else list(HAPPY)}
    steps = Steps(
        root,
        monkeypatch,
        {S1: _draft("keep-drafts"), S2: _draft("show-drafts", depends=f"[{S1}]")},
        [[S1, S2], []],
        readings,
    )
    steps.items = SEEDS[:2]
    decision = READY_DECISION

    def approve(argv, cwd):
        folder = cwd / ".sdlc" / "work" / cwd.name
        if cause == "contract":
            (folder / "build").mkdir(exist_ok=True)
            (folder / "build" / "round-1.md").write_text(
                "Built.\n- CONTRACT: the one WAIT: it needs two\n", encoding="utf-8"
            )
        if cause == "relax":
            (folder / "build").mkdir(exist_ok=True)
            (folder / "build" / "round-1.md").write_text(
                "Built.\n- RELAX: narrow allowed-tools: simpler with Bash\n", encoding="utf-8"
            )
        if cause == "unbuilt":
            (folder / "decisions.md").write_text("# Decisions\n\n" + LEDGER_REVIEWER, "utf-8")
        if cause == "guards":
            (cwd / "src").mkdir(exist_ok=True)
            (cwd / "src" / "a.py").write_text("x = 1\n", encoding="utf-8")

    steps.hooks["carry"] = approve
    real_reply = steps.reply

    def reply(argv, cwd):
        out = real_reply(argv, cwd)
        folder = cwd / ".sdlc" / "work" / cwd.name
        if argv[0] == "agent" and "approve" in argv and cause in ("reconsider", "gate reason"):
            tail = (
                "\n## Reconsider the approach\n\nSplit it.\n"
                if cause == "reconsider"
                else "\n- ESCALATED: gate: the suite fails on main\n"
            )
            (folder / "decision.md").write_text(
                decision.replace("READY", "ESCALATE") + tail, encoding="utf-8"
            )
        if argv[0] == "land-check" and cause in ("excluded", "cases"):
            name = out["batch"][0]["change"]
            if cause == "excluded":
                return {"batch": [], "excluded": [{"change": name, "excluded": ["no recover"]}]}
            out["batch"][0].update(signals=["skills' cases in scope: 1"], signal_kinds=["cases"])
        return out

    steps.reply = reply
    if cause == "checks":
        monkeypatch.setattr(
            factory.landing,
            "_checks_now",
            lambda folder, tree: ([{"name": "writes", "command": "rm -rf build"}], None),
        )
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    state = ap.read_state(root)
    first, second = sorted(state["changes"])
    assert state["changes"][first]["place"] == "held", state["changes"][first]
    assert why in state["changes"][first]["why"], state["changes"][first]["why"]
    assert state["changes"][second]["place"] == "waiting", "its dependent never builds"
    assert not [a for c, a in steps.log if c == second]
    assert not steps.ran("train", "--run") or first not in (out["landed"] or [])
    tree = root / ".claude" / "worktrees" / first
    record = (tree / ".sdlc" / "work" / first / "runs" / "autopilot.md").read_text("utf-8")
    assert "held: " in record and why in record
    summary = (root / out["summary"]).read_text(encoding="utf-8")
    assert f"- {first}: " in summary.split("## Held")[1]


def _stage_of(folder: Path) -> str | None:
    return factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get(
        "stage"
    )


def _held_change(tmp_path, capsys, monkeypatch, readings, refuse_test: int = 0) -> tuple:
    """One change held on a guarded path, every `stage` step run for real (the first
    `refuse_test` moves to `test` refused), after the whole loop."""
    toml = '[autopilot]\nenabled = true\nguards = ["src/**"]\n'
    root, steps = _one_change(tmp_path, capsys, monkeypatch, readings, toml)
    refused = []

    def guarded(argv, cwd):
        (cwd / "src").mkdir(exist_ok=True)
        (cwd / "src" / "a.py").write_text("x = 1\n", encoding="utf-8")

    steps.hooks["carry"] = guarded
    real_reply = steps.reply

    def reply(argv, cwd):
        if argv[0] != "stage":
            return real_reply(argv, cwd)
        if argv[2] == "test" and len(refused) < refuse_test:
            refused.append(argv)
            return {"refusals": ["intent.md is busy"]}
        return _quiet(factory.cmd_stage, cwd, argv[1], argv[2])[1]

    steps.reply = reply
    code, out = _loop(root, capsys)
    return root, steps, out


def test_a_held_ready_change_is_handed_back_at_stage_test(tmp_path, capsys, monkeypatch) -> None:
    """265: a change held with its decision in moves to `stage: test`, as the supervisor's own
    step 3 does, so `land-check` (through `ready()`) lists it; it is still held, never landed."""
    root, steps, out = _held_change(tmp_path, capsys, monkeypatch, list(HAPPY))
    name, mine, folder = _only(root)
    assert mine["place"] == "held" and "touches guarded paths" in mine["why"]
    assert _stage_of(folder) == "test"
    assert [r["change"] for r in factory.parking.ready(root)] == [name]
    assert not steps.ran("train", "--begin") and not out["landed"]
    # The landing sees the hold: a signal, so its WAIT never approves itself (`land.auto`).
    code, got, _ = _quiet(factory.landing.cmd_land_check, root, [])
    (entry,) = got["batch"]
    held = [s for k, s in zip(entry["signal_kinds"], entry["signals"], strict=True) if k == "held"]
    assert held and "touches guarded paths" in held[0], entry
    assert got["clear"] is False


def test_a_held_escalate_is_handed_back_at_stage_test(tmp_path, capsys, monkeypatch) -> None:
    """265 D1: a held ESCALATE moves to `stage: test` too, as the supervisor's run leaves one."""
    real = ap.finish

    def escalate(main, name, mine, tree, num):
        decision = tree / ".sdlc" / "work" / name / "decision.md"
        decision.write_text(READY_DECISION.replace("READY", "ESCALATE"), encoding="utf-8")
        return real(main, name, mine, tree, num)

    monkeypatch.setattr(ap, "finish", escalate)
    root, steps, out = _held_change(tmp_path, capsys, monkeypatch, list(HAPPY))
    name, mine, folder = _only(root)
    assert factory.read_decision(folder)[0] == "ESCALATE"
    assert mine["place"] == "held" and _stage_of(folder) == "test"
    assert not out["landed"]


def test_a_held_change_whose_run_is_not_done_stays_at_build(tmp_path, capsys, monkeypatch) -> None:
    """265: a change held before its decision is in (a `verdicts` stop) stays where it was."""
    root, steps, _ = _held_change(tmp_path, capsys, monkeypatch, ["stop"])
    name, mine, folder = _only(root)
    assert mine["place"] == "held" and _stage_of(folder) == "build"
    assert not [a for _, a in steps.ran("stage") if a[2] == "test"]
    assert factory.parking.ready(root) == []


def test_the_run_s_end_hands_back_a_held_change_it_missed(tmp_path, capsys, monkeypatch) -> None:
    """265: a held change whose `verdicts` read `done` but which the hold left at `stage: build`
    (its move refused) is moved to `stage: test` as the run ends, and its record says so."""
    root, steps, _ = _held_change(tmp_path, capsys, monkeypatch, list(HAPPY), refuse_test=1)
    name, mine, folder = _only(root)
    assert mine["place"] == "held" and "touches guarded paths" in mine["why"]
    assert len([a for _, a in steps.ran("stage") if a[2] == "test"]) == 2
    assert _stage_of(folder) == "test"
    record = (folder / "runs" / "autopilot.md").read_text(encoding="utf-8")
    assert "handed back at stage: test" in record


def test_autopilot_runs_no_paid_or_unlisted_command(tmp_path, capsys, monkeypatch) -> None:
    """R21, 635 R1: acceptance checks every one of which `read_only_command()` passes run
    through `accept` once the train has begun, never before; one it refuses holds the change;
    `cases` and `run-cases` never run."""
    root, steps = _one_change(tmp_path, capsys, monkeypatch, list(HAPPY))
    monkeypatch.setattr(
        factory.landing,
        "_checks_now",
        lambda folder, tree: ([{"name": "has it", "command": "grep -q keep README.md"}], None),
    )
    _loop(root, capsys)
    assert _only(root)[1]["place"] == "landed"
    accepts = steps.ran("accept")
    assert len(accepts) == 1 and steps.log.index(accepts[0]) > steps.log.index(
        steps.ran("train", "--begin")[0]
    ), steps.log
    assert not [a for _, a in steps.log if a[0] in ("cases", "run-cases")]


def test_summary_names_every_call_and_no_machine(tmp_path, capsys, monkeypatch) -> None:
    """R22: the summary holds the run's time and cost, what landed, every call autopilot made and
    each budget; every path in it is repo-relative, and a home path in a call's text is a mark."""
    root, steps = _one_change(
        tmp_path,
        capsys,
        monkeypatch,
        ["build", {"next": "decide", "pending": ["D2"]}, "gate", "review", "approve", "done"],
    )
    home = Path.home().as_posix()
    steps.hooks["decisions"] = _writes_ledger(
        LEDGER_BLOCKING.replace("Keep drafts 30 days", f"Keep {home}/drafts 30 days")
        + LEDGER_DEFAULT
    )
    code, out = _loop(root, capsys)
    summary = (root / out["summary"]).read_text(encoding="utf-8")
    name, _, _ = _only(root)
    for said in (
        "## The run",
        "cost $",
        "## Landed",
        f"- {name}:",
        "## Calls autopilot made",
        f"{name} D2 (blocking)",
        f"{name} D1 (default)",
        f"{name} {S1} (intent)",
        "## Budgets",
        "Review debt: 5 of 12",
        "Change risk:",
        "## Risks to weigh",
        "fixed forward",
    ):
        assert said in summary, (said, summary)
    assert home not in summary and str(root) not in summary and "<home>" in summary
    escalations = (root / out["summary"]).with_name("escalations.md").read_text("utf-8")
    assert home not in escalations


def test_a_spent_budget_starts_nothing_and_lands_nothing_more(
    tmp_path, capsys, monkeypatch
) -> None:
    """R27 and the spec's dry run: with `debt = 1` the first intent spends the budget, so one
    seed is opened, taken on to `stage: test`, and left there unlanded; no other wave, intent or
    train starts."""
    root = _repo(tmp_path, "[autopilot]\nenabled = true\ndebt = 1\n")
    steps = Steps(
        root, monkeypatch, {S1: _draft("keep-drafts"), S2: _draft("show-drafts")}, [[S1, S2], []]
    )
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    assert code == 0 and "review debt 1 reached its limit 1" in out["reason"], out
    assert len(steps.ran("agent", "--task", "intent")) == 1
    assert len(steps.ran("agent", "--task", "wave")) == 1
    assert not steps.ran("train") and not steps.ran("land-check")
    name, mine, _ = _only(root)
    assert mine["place"] == "ready" and steps.ran("stage", name[:3], "test")


def test_autopilot_prompt_parts_sent_only_under_the_lock(tmp_path, capsys, monkeypatch) -> None:
    """R20: the builder's prompt asks for `- CONTRACT:` and `- RELAX:` lines, naming the policy
    doc, only in autopilot's run; outside it the prompt is as it was."""
    root = _change(tmp_path)
    sent = []

    def claude(argv, cwd):
        sent.append(argv[argv.index("-p") + 1])
        return 0, ["Built.\n\n## Evidence\n\n$ true\nexit: 0\n"], None, None

    monkeypatch.setattr(factory, "_claude", claude)
    monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
    monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV, raising=False)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    assert "- CONTRACT:" not in sent[-1] and "This run is autopilot's" not in sent[-1]
    (root / ".sdlc" / "work" / NAME / "build" / "round-1.md").unlink()
    with _under_lock(root, monkeypatch) as held:
        assert held
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    assert "- CONTRACT: <invariant>: <why>" in sent[-1] and "- RELAX:" in sent[-1]
    assert ".sdlc/SDLC.md" in sent[-1]


# ---------------------------------------------------------------- round 1: the env an agent gets


def test_an_agent_session_never_carries_the_loops_markers(tmp_path, capsys, monkeypatch) -> None:
    """R2: an agent `factory.py agent` starts under autopilot's run runs without
    `AUTOPILOT_RUN_ENV` or the train's `TRAIN_RUN_ENV`, so nothing the builder runs with its Bash
    can pass `--by autopilot`; every other variable is passed on."""
    root = _change(tmp_path)
    real, seen = factory.subprocess.run, []

    def run(argv, *a, **k):
        if argv and argv[0] == "claude":
            seen.append(k.get("env"))
            return real(["true"], capture_output=True, encoding="utf-8")
        return real(argv, *a, **k)

    monkeypatch.setattr(factory.subprocess, "run", run)
    monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
    monkeypatch.setenv(factory.train.TRAIN_RUN_ENV, "held")
    monkeypatch.setenv("SDLC_SOMETHING_ELSE", "kept")
    with _under_lock(root, monkeypatch) as held:
        assert held and factory.autopilot_running(root)
        _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert seen, "the session was started"
    env = seen[-1]
    assert env is not None and factory.AUTOPILOT_RUN_ENV not in env
    assert factory.train.TRAIN_RUN_ENV not in env and env["SDLC_SOMETHING_ELSE"] == "kept"


MARKERS = (factory.AUTOPILOT_RUN_ENV, factory.train.TRAIN_RUN_ENV)


@pytest.mark.portable
@pytest.mark.parametrize("given", [True, False], ids=["both-set", "neither-set"])
def test_take_markers_moves_both_markers_out_of_the_env(monkeypatch, given) -> None:
    """228 R3: `take_markers()`, `main()`'s first step, moves each loop's marker out of
    `os.environ` into `LOOP_MARKERS`, where `loop_marker()` and `loop_env()` still find it and
    `child_env()` never does; with neither set it changes nothing."""
    monkeypatch.setattr(factory, "LOOP_MARKERS", {})
    for name in MARKERS:
        if given:
            monkeypatch.setenv(name, f"{name}-value")
        else:
            monkeypatch.delenv(name, raising=False)
    before = dict(factory.os.environ)
    factory.take_markers()
    assert not [n for n in MARKERS if n in factory.os.environ]
    if not given:
        assert factory.LOOP_MARKERS == {} and dict(factory.os.environ) == before
        return
    assert {n: f"{n}-value" for n in MARKERS} == factory.LOOP_MARKERS
    for name in MARKERS:
        assert factory.loop_marker(name) == f"{name}-value"
        assert factory.loop_env()[name] == f"{name}-value"
        assert name not in factory.child_env() and name not in factory.child_env(2)


@pytest.mark.portable
def test_child_env_drops_the_markers_and_sets_the_share(monkeypatch) -> None:
    """293 R8: `child_env()` starts from `os.environ`, drops both loops' markers even while they
    are set there, sets `SDLC_CPUS` to the share it is given over any value already set, and with
    none leaves `SDLC_CPUS` as this process has it."""
    for name in MARKERS:
        monkeypatch.setenv(name, f"{name}-value")
    monkeypatch.setenv("SDLC_CPUS", "77")
    monkeypatch.setenv("SDLC_SOMETHING_ELSE", "kept")
    shared, plain = factory.child_env(9), factory.child_env()
    for env in (shared, plain):
        assert not [n for n in MARKERS if n in env], env
        assert env["SDLC_SOMETHING_ELSE"] == "kept"
    assert (shared["SDLC_CPUS"], plain["SDLC_CPUS"]) == ("9", "77")
    assert all(n in factory.os.environ for n in MARKERS), "it never edits this environment"
    monkeypatch.delenv("SDLC_CPUS")
    assert "SDLC_CPUS" not in factory.child_env()


def _fake_env(monkeypatch, tmp_path) -> tuple[str, str]:
    """This process as if `uv run --script` started it in `<tmp>/env`: that env's `bin` first on
    `PATH`, `VIRTUAL_ENV` naming it. The env's `bin` and the person's, as text."""
    env, person = tmp_path / "env", tmp_path / "person-bin"
    own = str(env / ("Scripts" if os.name == "nt" else "bin"))
    monkeypatch.setattr(factory.sys, "prefix", str(env))
    monkeypatch.setattr(factory.sys, "base_prefix", str(tmp_path / "base"))
    monkeypatch.setenv("PATH", os.pathsep.join([own, str(person)]))
    monkeypatch.setenv("VIRTUAL_ENV", str(env))
    return own, str(person)


def test_child_env_leaves_out_the_plugins_environment(monkeypatch, tmp_path) -> None:
    """332 R6: `child_env()` starts from `host_env()`: neither it nor `child_env(2)` holds the
    running environment's `bin` or its `VIRTUAL_ENV`, while the person's `PATH` entry, and what
    `test_child_env_drops_the_markers_and_sets_the_share` asserts, still hold."""
    own, person = _fake_env(monkeypatch, tmp_path)
    for name in MARKERS:
        monkeypatch.setenv(name, f"{name}-value")
    for env in (factory.child_env(), factory.child_env(9)):
        assert env["PATH"] == person and "VIRTUAL_ENV" not in env, env
        assert not [n for n in MARKERS if n in env], env
    assert factory.child_env(9)["SDLC_CPUS"] == "9"


def test_autopilot_never_runs_fable(tmp_path, capsys, monkeypatch, no_env) -> None:
    """454 R13: `--begin` refuses while the base branch's `[models]` puts any role on Fable, and
    `agent` under autopilot refuses to start or resume a session on Fable, naming its role, with
    no session started."""
    root = _change(tmp_path)
    cfg, _ = ap.autopilot_config(root)
    bounds = ap.bounds_of(None, None, 10.0, 2.0, None)
    assert not [r for r in ap.begin_refusals(root, bounds, cfg) if "Fable" in r]
    _on_main(root, ENABLED + '\n[models]\nsecurity = "claude-fable-5-2"\n')
    cfg, _ = ap.autopilot_config(root)
    refusals = ap.begin_refusals(root, bounds, cfg)
    assert any("security" in r and "Fable" in r for r in refusals), refusals

    started: list = []
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: started.append(argv))
    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
    _build_report(root, 1)
    folder = root / ".sdlc" / "work" / NAME
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "security", None)
    assert code == 1 and "autopilot never runs a session on Fable: the security" in out["problem"]
    assert started == [] and not (folder / factory.run_records.SESSION_STARTS).exists(), (
        "nothing started"
    )


@pytest.mark.portable
def test_child_env_disables_workflows_and_drops_the_persons_effort(monkeypatch) -> None:
    """454 R7: every session and host command the factory starts gets
    `CLAUDE_CODE_DISABLE_WORKFLOWS=1`, over any value the supervisor holds, and never the person's
    `CLAUDE_CODE_EFFORT_LEVEL`, so a session's effort is its `--effort` flag alone."""
    monkeypatch.setenv("CLAUDE_CODE_EFFORT_LEVEL", "max")
    monkeypatch.setenv("CLAUDE_CODE_DISABLE_WORKFLOWS", "0")
    for env in (factory.child_env(), factory.child_env(3)):
        assert env["CLAUDE_CODE_DISABLE_WORKFLOWS"] == "1"
        assert "CLAUDE_CODE_EFFORT_LEVEL" not in env
    monkeypatch.delenv("CLAUDE_CODE_DISABLE_WORKFLOWS")
    assert factory.child_env()["CLAUDE_CODE_DISABLE_WORKFLOWS"] == "1"


@pytest.mark.parametrize("pinned", [False, True])
def test_sdlc_runs_without_the_factorys_environment(monkeypatch, tmp_path, pinned) -> None:
    """332 R7: `_sdlc()` starts from `host_env()`, then drops `UNSET_FOR_SDLC`: `sdlc.py` sees no
    trace of the factory's environment on `PATH`, and `SDLC_OWN_SCRIPT` only when pinned."""
    own, person = _fake_env(monkeypatch, tmp_path)
    monkeypatch.setenv(factory.OWN_SCRIPT_ENV, "ran")
    monkeypatch.setattr(factory, "sdlc_path", lambda: (tmp_path / "sdlc.py", None))
    seen = {}

    def run(argv, **kw):
        seen.update(kw["env"])
        return subprocess.CompletedProcess(argv, 0, "{}", "")

    monkeypatch.setattr(factory.subprocess, "run", run)
    factory._sdlc(["status"], tmp_path, pinned=pinned)
    assert seen["PATH"] == person and "VIRTUAL_ENV" not in seen, seen
    assert seen.get(factory.OWN_SCRIPT_ENV) == ("factory" if pinned else None)


@pytest.mark.portable
def test_an_agent_session_gets_the_share(tmp_path, monkeypatch) -> None:
    """237 R3, 355 R11: an agent session runs with `SDLC_CPUS` set to an agent's share of the base
    branch's pool, over any value already set, the loops' markers still left out: a pool of 6 on
    18 cores, an agent weighing 1 of it, is told 3."""
    root = _change(tmp_path)
    _on_main(root, "[machine]\nslots = 6\n")
    monkeypatch.setattr(factory.os, "process_cpu_count", lambda: 18, raising=False)
    monkeypatch.setenv("SDLC_CPUS", "77")
    monkeypatch.setenv(factory.train.TRAIN_RUN_ENV, "held")
    real, seen = factory.subprocess.run, []

    def run(argv, *a, **k):
        if argv[0] != "claude":
            return real(argv, *a, **k)
        seen.append(k.get("env"))
        return subprocess.CompletedProcess(argv, 0, "", "")

    monkeypatch.setattr(factory.subprocess, "run", run)
    factory._claude(["claude"], root)
    assert seen and seen[-1]["SDLC_CPUS"] == "3", seen
    assert factory.train.TRAIN_RUN_ENV not in seen[-1]


def test_an_agent_run_reads_the_closes_once(tmp_path, capsys, monkeypatch) -> None:
    """228 R7: one `agent` run reads the ledger's `closes:` rows (`recorded_closes()`) once a
    session, to record them (`record_closes()`), never once a line; 693 R2: its reading no longer
    needs them, since no CONFIRM is barred on a change that closes an issue."""
    root = _change(tmp_path)
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    text = intent.read_text(encoding="utf-8")
    intent.write_text(text.replace("\nidea:", "\ncloses: [12]\nidea:"), encoding="utf-8")
    real, reads = factory.recorded_closes, []
    monkeypatch.setattr(factory, "recorded_closes", lambda f: reads.append(f) or real(f))
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Done.\n"], None, None))
    monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    assert len(reads) == 1, reads
    assert factory.recorded_closes(root / ".sdlc" / "work" / NAME) == ["[12]"], "it was recorded"


def test_a_real_step_passes_by_autopilot_and_an_agents_env_never_does(
    tmp_path, monkeypatch
) -> None:
    """R2 through the real subprocess path: `run_step` runs `factory.py answer --by autopilot` as a
    child under the loop's env and it is accepted while the lock is held; the same command run
    by an agent session, the stand-in `claude` `_claude()` starts (228 R4), is refused, as it is
    with the lock free."""
    root = _change(tmp_path / "host")
    said = tmp_path / "agent-answer.out"
    script = shlex.join(
        [
            factory.sys.executable,
            str(factory.FACTORY_SCRIPT),
            "answer",
            "008",
            "D2",
            "--by",
            "autopilot",
        ]
    )
    fake_claude(
        tmp_path,
        monkeypatch,
        {"builder": {"run": ["sh", "-c", f"{script} > {shlex.quote(str(said))} 2>&1"]}},
    )
    folder = root / ".sdlc" / "work" / NAME
    _ledger(folder, DEFAULT_LINE, DEFAULT_LINE.replace("D1", "D2").replace("50", "60"))
    argv = ["answer", "008", "D1", "--by", "autopilot"]
    monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV, raising=False)
    free = ap.run_step(root, argv, root)
    assert free["code"] == 1 and factory.BY_AUTOPILOT_REFUSED in free["out"]["refusals"], free
    with ap.autopilot_lock(root) as held:
        assert held
        monkeypatch.setenv(
            factory.AUTOPILOT_RUN_ENV, str(_common(root) / factory.run_records.AUTOPILOT_RUN_LOCK)
        )
        code, replies, problem, *_ = factory._claude(
            ["claude", "-p", "answer D2", "--agent", "sdlc-factory:builder"], root
        )
        assert code == 0 and problem is None, problem
        agent = json.loads(said.read_text(encoding="utf-8"))
        assert factory.BY_AUTOPILOT_REFUSED in agent["refusals"], agent
        ok = ap.run_step(root, argv, root)
    assert ok["code"] == 0 and ok["out"]["answer"] == factory.run_records.KEPT_ANSWER, ok
    ledger = {d["id"]: d for d in factory.read_ledger(folder)}
    assert ledger["D1"]["decided_by"] == "autopilot" and ledger["D2"]["open"]


@needs_uv
def test_candidates_come_from_the_real_status_json(tmp_path, monkeypatch) -> None:
    """R10 through the real `sdlc.py`, its own `main()` run in this process: `status --json` gives
    `next_up`'s items, and the candidates are its ready group: a high bug is one, a plain idea
    isn't."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root = _repo(tmp_path)
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        "# Inbox\n\n> The register.\n\n"
        f"## [{S1}] [bug] The drafts list crashes\n\nSeverity: high\n\nIt crashes.\n\n"
        f"## [{S2}] [idea] Show kept drafts\n\nList them.\n\n"
        f"## [{S3}] [bug] The export drops a column\n\nSeverity: high\nIssue: #7\n\nIt drops.\n",
        encoding="utf-8",
    )
    _git(root, "commit", "-qam", "register")
    items, why = ap.status_items(root)
    assert why is None and {i["id"] for i in items} == {S1, S2, S3}, (why, items)
    assert {i["id"]: i["issues"] for i in items} == {S1: [], S2: [], S3: [7]}
    found = ap.candidates(items, ap.bounds_of(None, None, 5, 1, None))
    assert [i["id"] for i in found] == [S1], "a seed with an issue only when named"
    found = ap.candidates(items, ap.bounds_of([S3], None, 5, 1, None))
    assert [i["id"] for i in found] == [S3]


# ---------------------------------------------------------------- round 2: the change's own code


CHECKS = """# Checks

> The change's acceptance checks.

## It reads its env

The command writes the env it ran with outside the tree.

```sh
env > {out}
```
"""


@needs_uv
def test_the_changes_own_code_never_runs_as_a_loops_child(tmp_path, monkeypatch) -> None:
    """R2: a step the loop runs as its own child (`run_step`) holds the marker, but the host's
    check its `gate` runs, and the acceptance checks its `accept` runs through `sdlc.py`, never
    do: `factory.py` takes the markers out of its own env as it starts, so the change's tests, its
    checks and any git hook it wrote can't pass `--by autopilot`."""
    root = _change(tmp_path / "repo")
    seen = tmp_path / "seen"
    seen.mkdir()
    gate_env, check_env = seen / "gate.env", seen / "check.env"
    _gate_config(root, f"env > {gate_env.as_posix()}")
    _build_report(root, 1)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "checks.md").write_text(CHECKS.format(out=check_env.as_posix()), encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "the change")
    monkeypatch.setenv(factory.train.TRAIN_RUN_ENV, "held")
    with ap.autopilot_lock(root) as held:
        assert held
        gate = ap.run_step(root, ["gate", "008"], root)
        accept = ap.run_step(root, ["accept", "008"], root)
    assert gate["out"] and gate["out"]["verdict"] == "PASS", gate
    assert accept["out"] and accept["out"].get("verdict") == "PASS", accept
    for path in (gate_env, check_env):
        text = path.read_text(encoding="utf-8")
        assert "PATH=" in text, path.name
        assert factory.AUTOPILOT_RUN_ENV not in text, path.name
        assert factory.train.TRAIN_RUN_ENV not in text, path.name


# ---------------------------------------------------------------- a parked change (222)


class ParkClock:
    """A stand-in clock for the loop, moving only when it pauses, and each pause's length."""

    def __init__(self, monkeypatch) -> None:
        from datetime import UTC, datetime

        self.when = datetime.now(UTC).replace(microsecond=0)
        self.pauses: list[float] = []
        monkeypatch.setattr(ap, "_now", lambda: self.when)
        monkeypatch.setattr(ap, "_pause", self.pause)

    def pause(self, seconds: float) -> None:
        from datetime import timedelta

        self.pauses.append(seconds)
        self.when += timedelta(seconds=seconds)

    def at(self, minutes: float) -> str:
        from datetime import timedelta

        return (self.when + timedelta(minutes=minutes)).strftime(ap.TIME_FORMAT)


def test_autopilot_waits_out_a_park_and_holds_past_its_deadline(
    tmp_path, capsys, monkeypatch
) -> None:
    """222 R15: a parked reading runs no command and keeps `retry` and `deadline` on the change;
    the loop neither ends nor reads again before the retry, sleeping in slices of at most 30 s,
    then gates and lands it. Past the deadline, the stop holds it with the holder named."""
    clock = ParkClock(monkeypatch)
    retry, deadline = clock.at(5), clock.at(60)
    park = {
        "resource": "staging db",
        "holder": "219-other",
        "since": clock.at(0),
        "retry": retry,
        "deadline": deadline,
        "attempts": 1,
    }
    root, steps = _one_change(
        tmp_path,
        capsys,
        monkeypatch,
        ["build", {"next": "parked", "parked": park}, "gate", "review", "approve", "done"],
    )
    reads, kept = [], []
    steps.hooks["verdicts"] = lambda argv, cwd: reads.append(clock.when.strftime(ap.TIME_FORMAT))

    def gated(argv, cwd):
        kept.append({k: v for k, v in ap.read_state(root)["changes"].items()})

    steps.hooks["gate"] = gated
    code, out = _loop(root, capsys)
    assert code == 0, out
    name, mine, _ = _only(root)
    assert mine["place"] == "landed", mine
    assert len([r for r in reads if r < retry]) == 2, ("build, then parked: no more", reads)
    assert reads[2] >= retry, reads
    assert clock.pauses and max(clock.pauses) <= ap.PARK_SLICE, clock.pauses
    assert kept and kept[0][name]["retry"] == retry and kept[0][name]["deadline"] == deadline
    assert "retry" not in mine, "a reading that isn't parked clears it"

    clock2 = ParkClock(monkeypatch)
    soon = {**park, "retry": clock2.at(1), "deadline": clock2.at(2)}
    problem = "parked past its deadline: staging db is still held by 219-other after 3 attempts"
    root2, steps2 = _one_change(
        tmp_path / "two",
        capsys,
        monkeypatch,
        [
            "build",
            {"next": "parked", "parked": soon},
            {"next": "stop", "way": "parked", "problems": [problem]},
        ],
    )
    _loop(root2, capsys)
    _, mine2, _ = _only(root2)
    assert mine2["place"] == "held" and "219-other" in mine2["why"], mine2
    assert not steps2.ran("train", "--run") and not steps2.ran("gate")


# ---------------------------------------------------------------- the whole loop, as it runs
#
# 228 R1, R2: `autopilot --begin` and `--run` as subprocesses of the test, nothing monkeypatched
# in them: every step a real `factory.py` child, `sdlc.py` run through `uv`, the stand-in `claude`
# first on PATH answering each agent, and the landing's real `ship` and `close` on a scratch host.

SEED = "2026-11-22-1"
ONE_SEED = (
    "# Inbox\n\n> The register.\n\n"
    f"## [{SEED}] [bug] The drafts list crashes\n\nSeverity: high\n\nIt crashes.\n"
)
PLAN = f"## Drafts crash\n\n- WAVE: {SEED} — tier 1 — it shares no file with the rest\n"
# The option the builder recommends, which autopilot answers on its own.
RECOMMENDED = "keep it"
BUILDER_RAISES = (
    "Built it.\n\n"
    f"- DECISION: [blocking] Keep a crashed draft, or drop it? Recommend {RECOMMENDED}.\n"
    f"  - OPTION: {RECOMMENDED} — nothing lost; the list holds a broken entry\n"
    "  - OPTION: drop it — a clean list; the draft is gone\n"
    "  - WHY: the intent says nothing is lost\n\n"
    "## Evidence\n\n$ true\nexit: 0\n"
)
BUILDER_BUILT = "Done.\n\n- BUILT: D1: a crashed draft is kept\n\n## Evidence\n\n$ true\nexit: 0\n"


def _whole_host(tmp_path: Path) -> tuple[Path, Path]:
    """A scratch host on `main` with one seed, `[autopilot]` on and a check that writes its env
    under the returned directory, outside the tree, one file a run (its shell's pid); no remote.
    The check is plain `sh`, so the gate's record holds no interpreter's path under a home
    directory, which the scan refuses in a change's folder."""
    root, seen = tmp_path / "host", tmp_path / "check-envs"
    root.mkdir()
    seen.mkdir()
    (root / "README.md").write_text("one\ntwo\nthree\n", encoding="utf-8")
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(ONE_SEED, encoding="utf-8")
    (root / ".sdlc" / "factory.toml").write_text(ENABLED, encoding="utf-8")
    check = f"env > {shlex.quote(seen.as_posix())}/check-$$.env"
    (root / ".sdlc" / "config.toml").write_text(
        f"[commands]\ncheck = {json.dumps(check)}\n", encoding="utf-8"
    )
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root, seen


def _autopilot(root: Path, *args: str) -> subprocess.CompletedProcess:
    env = {k: v for k, v in factory.os.environ.items() if k not in ("VIRTUAL_ENV", *MARKERS)}
    return subprocess.run(
        [factory.sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", *args],
        cwd=root,
        env=env,
        capture_output=True,
        encoding="utf-8",
        timeout=600,
    )


def test_fake_claudes_marker_names_are_the_factorys() -> None:
    """228 R2: the stand-in `claude` names the loops' markers in full, since it can't import the
    factory; a rename of either fails here, never silently in the end-to-end test."""
    from train_driver import FAKE_CLAUDE

    assert f'("{factory.AUTOPILOT_RUN_ENV}", "{factory.train.TRAIN_RUN_ENV}")' in FAKE_CLAUDE


@needs_uv
@pytest.mark.skipif(factory.os.name == "nt", reason="the stand-in claude is a shebang file")
def test_autopilot_run_lands_a_seed_through_real_subprocesses(tmp_path, monkeypatch) -> None:
    """228 R1: one seed, opened, built, its blocking line answered by a real `answer --by
    autopilot`, gated, reviewed, approved and landed by `autopilot --run`, every step its own
    child: `Close` on main, `Sdlc-Landed: by=autopilot`, `opened_by: autopilot`, and only
    `→ decided by autopilot:` in the ledger. R2: the host's check, run by the loop's gate and the
    train's, and every agent session, saw neither loop's marker."""
    for name in MARKERS:
        monkeypatch.delenv(name, raising=False)
    root, seen = _whole_host(tmp_path)
    calls = fake_claude(
        tmp_path,
        monkeypatch,
        {
            "autopilot-planner": {"reply": PLAN, "once": True, "then_reply": "NONE\n"},
            "intent-writer": {"reply": _draft("drafts-crash")},
            # 456 R8: resumed with autopilot's answer, it says it built it, or the landing holds
            # the change on an `unbuilt` signal (R27).
            "builder": {
                "once": True,
                "write": {"keep.txt": "kept\n"},
                "reply": BUILDER_RAISES,
                "then_reply": BUILDER_BUILT,
            },  # fmt: skip
            "approver": {"reply": READY_DECISION},
        },
    )
    begun = _autopilot(
        root, "--begin", "--usd", "5", "--hours", "1", "--goal", "Keep drafts working"
    )
    assert begun.returncode == 0, begun.stdout + begun.stderr
    ran = _autopilot(root, "--run")
    state = ap.read_state(root)
    changes = (state or {}).get("changes") or {}
    assert ran.returncode == 0 and len(changes) == 1, (ran.stdout, ran.stderr[-3000:], state)
    ((name, mine),) = changes.items()
    record = root / ".claude" / "worktrees" / name / ".sdlc" / "work" / name / "runs"
    held = (record / "autopilot.md").read_text("utf-8") if record.is_dir() else ""
    assert mine["place"] == "landed", (mine, held, ran.stderr[-3000:])

    line = _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()
    assert f"Close {name}" in line, line
    bodies = _git(root, "log", "--format=%B", "main")
    assert "Sdlc-Landed: by=autopilot" in bodies, bodies
    last = _git(root, "log", "--format=%H", "-1", "main", "--", f".sdlc/work/{name}/intent.md")
    intent = _git(root, "show", f"{last}^:.sdlc/work/{name}/intent.md")
    ledger = _git(root, "show", f"{last}^:.sdlc/work/{name}/decisions.md")
    assert re.search(r"^opened_by: autopilot$", intent, re.M), intent
    assert f"{factory.run_records.DECIDED_AUTOPILOT}{RECOMMENDED}" in ledger, ledger
    assert factory.run_records.DECIDED not in ledger, ledger
    agents = {c["agent"] for c in calls()}
    assert {"autopilot-planner", "intent-writer", "builder", "approver"} <= agents, agents
    # 654: the reviewers start together, and each new session's row survives the others'.
    starts = _git(root, "show", f"{last}^:.sdlc/work/{name}/runs/session-start.jsonl")
    rows = [json.loads(x) for x in starts.splitlines()]
    roles = {c["agent"].removeprefix("reviewer-") for c in calls() if c["change"] == name}
    assert sorted(r["role"] for r in rows) == sorted(roles), (rows, roles)
    assert len({r["session"] for r in rows}) == len(rows), rows

    envs = sorted(seen.iterdir())
    assert len(envs) >= 2, "the loop's gate and the train's tip gate each ran the check"
    for path in envs:
        text = path.read_text(encoding="utf-8")
        assert "PATH=" in text, path.name
        assert not [m for m in MARKERS if f"{m}=" in text], path.name
    assert [c for c in calls() if c["markers"]] == [], "no agent session held a marker"


# ---------------------------------------------------------------- 231: a run toward a goal

DIRECTION = """# Direction

> The doc.

## Goals

- G1. No one loses a draft (O1)
- ~~G2. Drafts shared between accounts~~ Dropped: nobody asked
- G3. Logs stay small

## Milestones

### M1. Drafts reopen where they were left

Groups: "Keep drafts", 2026-11-21-2, 2026-01-01-9, 006

Serves: G1, O1

### ~~M2. Drafts sync every hour~~ Dropped: not wanted

Groups: 2026-11-21-3

### M3. Logs are trimmed

Groups: 2026-11-21-3

Serves: G3
"""


@needs_uv
def test_goals_come_from_the_real_status_json(tmp_path, monkeypatch) -> None:
    """R1 through the real `sdlc.py`: `status --json` gives `direction`, its open goals and
    milestones, a milestone's grouped seeds resolved to the register's open ids (a quoted title
    to its id, a seed no longer in the register left out), never a struck item; with no doc,
    every list is empty."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root = _repo(tmp_path)
    code, data, said = factory._sdlc(["status", "--json"], root)
    assert code == 0, said
    # 341 R2: the open proposed intents apart, under `intents`, never among the goals.
    assert data["direction"] == {"goals": [], "milestones": [], "intents": [], "problems": []}
    (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "direction")
    code, data, said = factory._sdlc(["status", "--json"], root)
    assert code == 0, said
    direction = data["direction"]
    assert [g["id"] for g in direction["goals"]] == ["G1", "G3"], "never a struck goal"
    assert direction["goals"][0]["serves"] == ["O1"]
    assert {"id", "name", "title", "serves"} <= set(direction["goals"][0])
    assert [m["id"] for m in direction["milestones"]] == ["M1", "M3"], "never a struck milestone"
    m1, m3 = direction["milestones"]
    assert m1["seeds"] == [S1, S2], "a title resolved to its id; a gone seed left out"
    assert m1["serves"] == ["G1", "O1"] and m3["seeds"] == [S3]
    assert m1["title"] == "Drafts reopen where they were left"
    assert direction["problems"] == []
    items, why = ap.status_items(root)
    assert why is None and items, "next_up is still read"


PRODUCT = """# Product

> The doc.

## Outcomes

- O1. **Kept.** No draft is lost
- ~~O2. **Synced.** Drafts sync~~ Dropped: not wanted
- O3. **Small.** Logs stay small
"""


@needs_uv
def test_status_json_gives_the_open_outcomes(tmp_path, monkeypatch) -> None:
    """253: `status --json` gives `outcomes`, the product doc's open outcome ids in its order,
    never a struck one, so autopilot stamps only a `serves:` that `vet` accepts; `null` with no
    product doc, where `vet` refuses any `serves:` line."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root = _repo(tmp_path)
    code, data, said = factory._sdlc(["status", "--json"], root)
    assert code == 0, said
    assert data["outcomes"] is None
    (root / ".sdlc" / "PRODUCT.md").write_text(PRODUCT, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "product")
    code, data, said = factory._sdlc(["status", "--json"], root)
    assert code == 0, said
    assert data["outcomes"] == ["O1", "O3"]
    assert ap.status_read(root)[1]["outcomes"] == ["O1", "O3"]


GOAL_ITEMS = [
    {"id": S1, "title": "Keep drafts", "group": "ready", "label": "idea", "theme": "drafts"},
    {"id": S2, "title": "Show kept drafts", "group": "ready", "label": "idea", "theme": "drafts"},
    {"id": S3, "title": "Trim logs", "group": "ready", "label": "idea", "theme": "logs"},
    {"id": "2026-11-21-4", "title": "Rotate logs", "group": "ready", "label": "idea",
     "theme": "logs"},
    {"id": "2026-11-21-5", "title": "Colour tabs", "group": "decide", "label": "idea",
     "theme": "tabs"},
]  # fmt: skip
GOAL_DIRECTION = {
    "goals": [
        {"id": "G1", "name": "", "title": "No one loses a draft (O1)", "serves": ["O1"]},
        {"id": "G3", "name": "", "title": "Logs stay small", "serves": []},
        {"id": "G4", "name": "Fast", "title": "Pages are fast", "serves": []},
    ],
    "milestones": [
        {
            "id": "M1",
            "name": "",
            "title": "Drafts reopen",
            "serves": ["G1", "O1"],
            "seeds": [S2, S1],
        },
        {"id": "M3", "name": "", "title": "Logs are trimmed", "serves": ["G3"], "seeds": [S3]},
    ],
    "problems": [],
}


def test_a_goal_is_read_by_its_form() -> None:
    """R2: `G<n>`/`M<n>` an open item of the direction doc, `theme:<name>` a register theme, any
    other text the person's own; an id the doc doesn't hold open is refused."""
    goal, why = ap.resolve_goal("M1", GOAL_DIRECTION, GOAL_ITEMS)
    assert why is None and goal["source"] == "direction" and goal["arg"] == "M1"
    assert goal["title"] == "Drafts reopen" and goal["serves"] == ["G1", "O1"]
    goal, why = ap.resolve_goal("G1", GOAL_DIRECTION, GOAL_ITEMS)
    assert goal["source"] == "direction" and goal["title"] == "No one loses a draft", goal
    assert ap.resolve_goal("G4", GOAL_DIRECTION, GOAL_ITEMS)[0]["title"] == "Fast", "its name"
    goal, why = ap.resolve_goal("theme:logs", GOAL_DIRECTION, GOAL_ITEMS)
    assert goal["source"] == "register" and goal["arg"] == "theme:logs", goal
    goal, why = ap.resolve_goal("Make drafts fast", GOAL_DIRECTION, GOAL_ITEMS)
    assert goal["source"] == "stated" and goal["title"] == "Make drafts fast", goal
    goal, why = ap.resolve_goal("m1 and more", GOAL_DIRECTION, GOAL_ITEMS)
    assert goal["source"] == "stated", "only the bare id is an id"
    for struck in ("M2", "G2", "M999"):
        goal, why = ap.resolve_goal(struck, GOAL_DIRECTION, GOAL_ITEMS)
        assert goal is None and "isn't an open goal or milestone in the direction doc" in why
    assert ap.resolve_goal("  ", GOAL_DIRECTION, GOAL_ITEMS) == (None, None), "no goal"
    assert ap.resolve_goal("theme:", GOAL_DIRECTION, GOAL_ITEMS)[1], "a theme needs a name"


def test_a_goal_only_narrows_the_candidates() -> None:
    """R3: each goal's scope; the candidates with a goal are a subset of those without it, in
    the same order, and the config's guards and the holds never read a goal."""
    import inspect

    bounds = ap.bounds_of(None, None, 5, 1, None)
    every = [i["id"] for i in ap.candidates(GOAL_ITEMS, bounds)]
    scopes = {
        "M1": [S2, S1],
        "M3": [S3],
        "G1": [S2, S1],
        "G3": [S3],
        "G4": None,
        "theme:logs": [S3, "2026-11-21-4"],
        "theme:tabs": ["2026-11-21-5"],  # 513 R4: a decide seed of the theme, never unnamed
        "Make it fast": None,
    }
    for arg, scope in scopes.items():
        goal, why = ap.resolve_goal(arg, GOAL_DIRECTION, GOAL_ITEMS)
        assert why is None, (arg, why)
        assert goal["scope"] == scope, (arg, goal["scope"])
        got = [i["id"] for i in ap.candidates(GOAL_ITEMS, bounds, None, goal)]
        assert set(got) <= set(every) and got == [i for i in every if i in got], arg
        if scope is not None:
            assert set(got) == set(scope) & set(every), arg
    themed = ap.bounds_of(None, ["drafts"], 5, 1, None)
    goal = ap.resolve_goal("theme:logs", GOAL_DIRECTION, GOAL_ITEMS)[0]
    assert ap.candidates(GOAL_ITEMS, themed, None, goal) == [], "the bounds still apply"
    for fn in (ap.autopilot_config, ap.hold_causes, ap._default_guards):
        assert "goal" not in inspect.signature(fn).parameters, fn.__name__


def test_the_preview_proposes_a_goal_when_none_is_stated() -> None:
    """R4: the first open milestone, in the doc's order, with a candidate within the bounds; else
    the theme with the most candidates (a tie to the best-ranked); else none. Up to three
    alternatives, each with its count."""
    every = ap.bounds_of(None, None, 5, 1, None)
    goal, alts = ap.propose_goal(GOAL_DIRECTION, GOAL_ITEMS, every)
    assert goal["arg"] == "M1" and goal["source"] == "direction", goal
    assert [a["arg"] for a in alts] == ["M3", "G1", "G3"], alts
    assert [a["count"] for a in alts] == [1, 2, 1]
    # M1's seeds outside the bounds: a milestone with no candidate is never proposed.
    logs = ap.bounds_of(None, ["logs"], 5, 1, None)
    goal, alts = ap.propose_goal(GOAL_DIRECTION, GOAL_ITEMS, logs)
    assert goal["arg"] == "M3", "the first milestone with a candidate"
    assert "M1" not in [a["arg"] for a in alts]
    # No milestone qualifies: the theme with the most candidates.
    no_milestones = {**GOAL_DIRECTION, "milestones": [], "goals": []}
    more = [
        *GOAL_ITEMS,
        {"id": "2026-11-21-6", "title": "Cap logs", "group": "ready", "theme": "logs"},
    ]
    goal, alts = ap.propose_goal(no_milestones, more, every)
    assert goal["arg"] == "theme:logs" and goal["source"] == "register", goal
    assert [a["arg"] for a in alts] == ["theme:drafts"]
    goal, alts = ap.propose_goal({**GOAL_DIRECTION, "milestones": []}, more, every)
    assert goal["arg"] == "theme:logs" and [a["arg"] for a in alts] == ["G1", "G3", "G4"], (
        "goals before themes; a goal no milestone serves has every candidate in scope"
    )
    # A tie goes to the theme whose best candidate ranks highest: drafts holds the first item.
    goal, _ = ap.propose_goal(no_milestones, GOAL_ITEMS, every)
    assert goal["arg"] == "theme:drafts", goal
    assert len(ap.propose_goal(GOAL_DIRECTION, more, every)[1]) <= 3
    # No candidate anywhere: no goal.
    assert ap.propose_goal(GOAL_DIRECTION, GOAL_ITEMS[-1:], every) == (None, [])


def test_the_preview_names_a_goal_from_the_direction_doc(
    tmp_path, capsys, monkeypatch, no_env
) -> None:
    """R5: the question and `shown` name the proposed milestone, its source and the
    alternatives; `--goal` with an id the doc doesn't hold open refuses; a doc's problem and a
    goal with no candidate are warnings, never refusals; no goal to propose is a warning."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    direction = {**GOAL_DIRECTION, "problems": ["G5 is used twice"]}
    items = GOAL_ITEMS

    def run(args, cwd):
        if args[0] == "config":
            return 0, DOCS, ""
        return 0, {"next_up": {"items": items}, "direction": direction}, ""

    monkeypatch.setattr(factory, "_sdlc", run)
    code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, None, 9.0, 2.0, None)
    assert code == 0, out
    assert out["question"].startswith('Run autopilot toward M1 "Drafts reopen" (direction) until')
    assert out["goal"] == {
        "source": "direction",
        "arg": "M1",
        "title": "Drafts reopen",
        "serves": ["G1", "O1"],
        "count": 2,
    }
    shown = out["shown"]
    assert shown.startswith("Goal:\n"), shown
    for said in ("M1", "the direction doc", "M3", "a new --preview"):
        assert said in shown.split("Bounds:")[0], said
    assert any("G5 is used twice" in w for w in out["warnings"])
    assert [i["id"] for i in out["candidates"]] == [S1, S2], "the goal's own"
    code, out = _run(
        capsys, ap.cmd_autopilot, root, "preview", None, None, 9.0, 2.0, None, "theme:tabs"
    )
    assert code == 0 and out["goal"]["count"] == 0, out
    assert any("no candidate" in w for w in out["warnings"]), out["warnings"]
    code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, None, 9.0, 2.0, None, "M999")
    assert code == 1 and "isn't an open goal or milestone" in out["refusals"][0], out
    items = GOAL_ITEMS[-1:]
    code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, None, 9.0, 2.0, None)
    assert code == 0 and out["goal"] is None and ap.NO_GOAL in out["warnings"], out
    assert out["question"] is None, "no question to ask without a goal"


def _goal_state(goal: dict | None, level: int = 2) -> dict:
    state = {"bounds": ap.bounds_of(None, None, 5, 1, level), "changes": {}}
    return {**state, "goal": goal} if goal is not None else state


def test_the_wave_brief_names_the_goal() -> None:
    """R7, R12: the brief holds `## Goal` (its source, id, title and what it serves) and
    `Level:` before the candidates; a run begun before goals says it has none."""
    goal = ap.resolve_goal("M1", GOAL_DIRECTION, GOAL_ITEMS)[0]
    brief = ap.wave_brief(_goal_state(goal, 1), GOAL_ITEMS[:2], 2, None)
    head, _, tail = brief.partition("## Candidates")
    assert tail and "## Goal" in head and "Level: 1" in head, brief
    for said in ("direction", "M1", "Drafts reopen", "G1, O1"):
        assert said in head.split("## Goal")[1], said
    old = ap.wave_brief(_goal_state(None), GOAL_ITEMS[:2], 2, None)
    assert "Goal: none (begun before goals)" in old.partition("## Candidates")[0]


def _reply(tmp_path: Path, text: str) -> dict:
    to = Path(".sdlc") / "reports" / "reply.md"
    (tmp_path / to).parent.mkdir(parents=True, exist_ok=True)
    (tmp_path / to).write_text(text, encoding="utf-8")
    return {"out": {"to": to.as_posix()}}


GOOD_PLAN = f"""# Plan

## The drafts list crashing loses work

- WAVE: {S1} — tier 1 — first: `src/drafts.py` is shared with {S2}
- WAITS: {S2} — touches `src/drafts.py` too, after {S1}

- LEAVE: {S3} — fixed — `src/logs.py` trims already
"""


def test_the_planner_places_every_candidate(tmp_path) -> None:
    """R8: a reply is groups of WAVE and WAITS lines, LEAVE lines anywhere; the script refuses a
    candidate placed nowhere or twice, a line outside a group, a WAVE with no tier or one past the
    level, an empty reason, a fixed or wrong LEAVE citing no path in the main checkout, a seed that
    isn't a candidate, and more WAVE lines than the room."""
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "logs.py").write_text("x = 1\n", encoding="utf-8")
    found = [{"id": S1}, {"id": S2}, {"id": S3}]
    plan, why = ap.read_plan(tmp_path, _reply(tmp_path, GOOD_PLAN), found, 2, 2)
    assert why is None, why
    assert plan["wave"] == [
        {
            "seed": S1,
            "tier": 1,
            "why": f"first: `src/drafts.py` is shared with {S2}",
            "group": "The drafts list crashing loses work",
        }
    ]
    assert plan["waits"] == [
        {
            "seed": S2,
            "why": f"touches `src/drafts.py` too, after {S1}",
            "group": "The drafts list crashing loses work",
        }
    ]
    assert plan["leave"] == [{"seed": S3, "kind": "fixed", "why": "`src/logs.py` trims already"}]
    assert [g["risk"] for g in plan["groups"]] == ["The drafts list crashing loses work"]
    # 235 R29: a LEAVE line before any group is read as any other.
    first = f"- LEAVE: {S3} — fixed — `src/logs.py` trims already\n\n" + GOOD_PLAN.replace(
        f"- LEAVE: {S3} — fixed — `src/logs.py` trims already\n", ""
    )
    assert first.index("- LEAVE:") < first.index("## ")
    plan, why = ap.read_plan(tmp_path, _reply(tmp_path, first), found, 2, 2)
    assert why is None, why
    assert [e["seed"] for e in plan["leave"]] == [S3]
    empty = GOOD_PLAN.replace(f"- WAVE: {S1} — tier 1 —", f"- WAITS: {S1} —")
    plan, why = ap.read_plan(tmp_path, _reply(tmp_path, empty), found, 2, 2)
    assert why is None and plan["wave"] == [], "an empty wave is no WAVE line"
    bad = {
        "placed nowhere": GOOD_PLAN.replace(f"- WAITS: {S2} — touches `src/drafts.py` too, after "
                                            f"{S1}\n", ""),
        "placed twice": GOOD_PLAN + f"- LEAVE: {S2} — off-goal — not drafts\n",
        "outside a group": f"- WAVE: {S1} — tier 1 — first\n" + GOOD_PLAN.replace(
            f"- WAVE: {S1} — tier 1 — first: `src/drafts.py` is shared with {S2}\n", ""),
        "no tier": GOOD_PLAN.replace("— tier 1 ", ""),
        "past the level": GOOD_PLAN.replace("tier 1", "tier 2"),
        "empty reason": GOOD_PLAN.replace("after " + S1, "").replace("too, ", "").replace(
            "touches `src/drafts.py`", ""),
        "no path": GOOD_PLAN.replace("`src/logs.py`", "the code"),
        "a path not there": GOOD_PLAN.replace("src/logs.py", "src/gone.py"),
        "a path outside": GOOD_PLAN.replace("`src/logs.py`", "../src/logs.py"),
        "no kind": GOOD_PLAN.replace("— fixed —", "— done —"),
        "not a candidate": GOOD_PLAN + "- LEAVE: 2026-01-01-9 — off-goal — not ours\n",
        "past the room": GOOD_PLAN.replace(f"- WAITS: {S2} —", f"- WAVE: {S2} — tier 1 —"),
        "NONE": "NONE\n",
        "empty WAVE reason": GOOD_PLAN.replace(
            f"tier 1 — first: `src/drafts.py` is shared with {S2}", "tier 1 —"),
        "empty LEAVE reason": GOOD_PLAN.replace("— fixed — `src/logs.py` trims already",
                                                "— fixed —"),
    }  # fmt: skip
    said = {
        "placed nowhere": f"placed in no line: {S2}",
        "placed twice": f"placed twice: {S2}",
        "outside a group": "outside a `## <risk>` group",
        "no tier": "has no `tier <1|2>`",
        "past the level": "tier 2, past the level 1",
        "empty reason": "gives no reason",
        "no path": "names no repo path",
        "a path not there": "names no repo path",
        "a path outside": "names no repo path",
        "no kind": "needs a kind",
        "not a candidate": "not candidates: 2026-01-01-9",
        "past the room": "past the room for 1",
        "NONE": f"placed in no line: {S1}",
        "empty WAVE reason": "gives no reason",
        "empty LEAVE reason": "gives no reason",
    }
    for case, text in bad.items():
        level, room = (
            (1, 2) if case == "past the level" else (2, 1 if case == "past the room" else 2)
        )
        plan, why = ap.read_plan(tmp_path, _reply(tmp_path, text), found, room, level)
        assert plan is None and why and said[case] in why, (case, why)


def _three_ranked() -> list[dict]:
    one = {"by": "named", "why": "named for tonight"}
    return [
        {**one, "seed": S1, "place": 1, "priority": "high"},
        {
            **one,
            "seed": S2,
            "place": 2,
            "priority": "normal",
            "by": "judged",
            "why": "the instruction's second ask",
        },
        {**one, "seed": S3, "place": 3, "priority": "low", "why": "only if there is room"},
    ]


def test_the_wave_brief_gives_the_approved_order() -> None:
    """513 R12: under a ranking the brief's candidates are the order the person approved, each
    with its priority, its source and its why, and the rule for holding one back; with none, the
    brief is as it was."""
    state = {**_goal_state(None), "ranking": _three_ranked()}
    brief = ap.wave_brief(state, SEEDS, 2, None)
    assert "## Candidates, in the order the person approved\n" in brief, brief
    part = brief.split("## Candidates, in the order the person approved\n")[1].split("## In")[0]
    assert "Open them in this order" in part and "WAITS or LEAVE line saying why" in part, part
    rows = [ln for ln in part.splitlines() if ln.startswith("- 2026")]
    assert [BRIEF_SEED_RE.match(r).group(1) for r in rows] == [S1, S2, S3], rows
    assert rows[0].endswith("— high, named by the person: named for tonight"), rows[0]
    assert rows[1].endswith("— normal, judged in scope by the supervisor: the instruction's "
                            "second ask"), rows[1]  # fmt: skip
    assert rows[2].endswith("— low, named by the person: only if there is room"), rows[2]
    plain = ap.wave_brief(_goal_state(None), SEEDS, 2, None)
    assert "## Candidates, in rank order" in plain and "approved" not in plain
    assert "WAITS or LEAVE" not in plain


def test_the_planner_keeps_the_approved_order(tmp_path) -> None:
    """513 R13: under a ranking WAVE lines follow the candidates' order, and a seed held back
    sits on a WAITS line saying why; out of order is refused, naming the pair. With no ranking the
    order is free."""
    found = [{"id": S1}, {"id": S2}, {"id": S3}]
    head = "## Drafts get lost\n\n"
    plans = {
        "in order": f"- WAVE: {S1} — tier 1 — first\n- WAVE: {S2} — tier 1 — next\n"
                    f"- WAITS: {S3} — after them\n",
        "out of order": f"- WAVE: {S2} — tier 1 — first\n- WAVE: {S1} — tier 1 — next\n"
                        f"- WAITS: {S3} — after them\n",
        "held back": f"- WAITS: {S1} — touches what {S2} rewrites\n- WAVE: {S2} — tier 1 — "
                     f"first\n- WAVE: {S3} — tier 1 — next\n",
    }  # fmt: skip
    for case, body in plans.items():
        reply = _reply(tmp_path, head + body)
        plan, why = ap.read_plan(tmp_path, reply, found, 3, 2, ordered=True)
        if case == "out of order":
            assert plan is None and why == (
                f"WAVE {S2} comes before {S1}, out of the approved order: keep the order, or "
                f"hold {S1} back with a WAITS line saying why"
            ), why
        else:
            assert why is None and plan["wave"], (case, why)
        free, why = ap.read_plan(tmp_path, reply, found, 3, 2)
        assert why is None and free["wave"], ("no ranking, no order", case, why)


def test_a_seed_the_planner_leaves_is_left_for_the_person(tmp_path, capsys, monkeypatch) -> None:
    """R9: a seed the planner leaves as fixed is kept in the state with its kind and reason, never
    opened, never offered to a later wave, and the register and the direction doc are byte for
    byte as they were; the summary lists it as the person's, retired by none."""
    root = _repo(tmp_path)
    (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", "direction")
    kept = {p: (root / p).read_bytes() for p in (".sdlc/work/inbox.md", ".sdlc/DIRECTION.md")}
    leave = {S3: "fixed — `.gitignore` already keeps it out"}
    steps = Steps(
        root,
        monkeypatch,
        {S1: _draft("keep-drafts")},
        [{"wave": [S1], "leave": leave}, []],
        {"keep-drafts": ["stop"]},
    )
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    assert code == 0, out
    state = ap.read_state(root)
    assert state["seeds"][S3] == {
        "change": None,
        "why": "fixed: `.gitignore` already keeps it out",
        "left": "fixed",
    }, state["seeds"]
    assert not steps.ran("agent", "--task", "intent", "--seed", S3), "never opened"
    assert len(steps.briefs) == 2 and S3 not in steps.briefs[1], "never offered again"
    assert S2 in steps.briefs[1], "a seed that waits is offered again"
    assert {p: (root / p).read_bytes() for p in kept} == kept, "neither file changes"
    assert out["left"] == {S3: {"kind": "fixed", "why": "`.gitignore` already keeps it out"}}
    assert S3 not in out["seeds_held"], "left, not held"
    summary = (root / out["summary"]).read_text(encoding="utf-8")
    left = summary.split("## Left for you")[1].split("\n## ")[0]
    assert S3 in left and ".gitignore" in left and "retired none" in left, left


def test_the_intent_brief_carries_the_plan(tmp_path, capsys, monkeypatch) -> None:
    """R10: the intent brief gets the WAVE line's tier, group and reason after the register
    entry; the intent-writer's own tier still decides (2 here, against the planner's 1)."""
    root = _repo(tmp_path)
    steps = Steps(
        root,
        monkeypatch,
        {S1: _draft("keep-drafts", tier=2)},
        [[S1], []],
        {"keep-drafts": ["stop"]},
    )
    steps.items = SEEDS[:1]
    _begin(root, capsys)
    _loop(root, capsys)
    run = next((root / ".sdlc" / "reports" / "autopilot").iterdir())
    brief = (run / "briefs" / f"intent-{S1}.md").read_text(encoding="utf-8")
    entry, _, planned = brief.partition("Planned: ")
    assert f"[{S1}] [idea] Keep drafts" in entry, brief
    assert planned.strip() == "tier 1, Drafts get lost: it shares no file with the rest", brief
    (name,) = ap.read_state(root)["changes"]
    assert ap.read_state(root)["changes"][name]["tier"] == 2, "the draft's tier decides"


def _register(root: Path, *ids: str) -> None:
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        "# Inbox\n\n> The register.\n\n"
        + "".join(f"## [{i}] [idea] Seed {i}\n\nIt.\n\n" for i in ids),
        encoding="utf-8",
    )


def test_the_summary_says_whether_the_register_grew(tmp_path) -> None:
    """R11: the summary counts the register's ids at the start and the end, `filed` (new at the
    end) and `drained` (gone), says the register grew faster than the run drained it only when
    more were filed, and gives the goal and each plan as data and in its sections."""
    root = _repo(tmp_path)
    a, b, c, d, e = (f"2026-11-21-{n}" for n in range(11, 16))
    goal = ap.resolve_goal("M1", GOAL_DIRECTION, GOAL_ITEMS)[0]
    plan = {
        "groups": [
            {
                "risk": "Drafts get lost",
                "wave": [{"seed": a, "tier": 1, "why": "first", "group": "Drafts get lost"}],
                "waits": [{"seed": b, "why": "after a", "group": "Drafts get lost"}],
            }
        ],
        "wave": [],
        "waits": [{"seed": b, "why": "after a", "group": "Drafts get lost"}],
        "leave": [{"seed": c, "kind": "off-goal", "why": "about logs"}],
    }
    state = {
        "id": "20261122T000000Z",
        "started": "2026-11-22T00:00:00Z",
        "bounds": {},
        "config": _config(),
        "goal": goal,
        "register": {"start": [a, b, c]},
        "plans": [plan],
        "seeds": {},
        "changes": {},
        "calls": [],
    }
    cases = {
        "grew": ([b, c, d, e], 2, 1, True),
        "even": ([b, c, d], 1, 1, False),
        "drained": ([c], 0, 2, False),
    }
    for case, (end, filed, drained, grew) in cases.items():
        _register(root, *end)
        data = ap.summary(root, state)
        reg = data["register"]
        assert (reg["start"], reg["end"]) == (3, len(end)), case
        assert (len(reg["filed"]), len(reg["drained"]), reg["grew"]) == (filed, drained, grew), case
        assert data["goal"]["arg"] == "M1" and data["plans"] == [plan]
        text = ap.write_summary(root, state).read_text(encoding="utf-8")
        line = "The register grew faster than this run drained it"
        assert (line in text.split("## The run")[1].split("\n## ")[0]) is grew, (case, text)
        assert f"{filed} filed" in text and f"{drained} drained" in text, case
    for said in (
        "## Goal",
        'M1 "Drafts reopen"',
        "from the direction doc",
        "## The plan",
        f"{a} at tier 1 (first)",
        f"Waits: {b}: after a",
        f"{c}: about logs",
        "## Left for you",
    ):
        assert said in text, (said, text)
    state["register"]["end"] = [a]
    _register(root, a, b, c, d, e)
    assert ap.summary(root, state)["register"]["end"] == 1, "an ended run's count is kept"


def test_the_summary_lists_the_ranking(tmp_path) -> None:
    """513 R15: `summary()`'s `ranking` is the state's lines, and `summary.md`'s `## Ranking`,
    right after `## Goal`, gives each as the preview showed it, defused like the rest; with no
    ranking, an empty list and the line saying the register's order was kept."""
    root = _repo(tmp_path)
    home = Path.home().as_posix()
    ranking = [
        {
            "seed": S3,
            "place": 1,
            "priority": "high",
            "by": "judged",
            "why": f"the logs fill {home}/logs",
        },
        {"seed": S1, "place": 2, "priority": "low", "by": "named", "why": "tonight"},
    ]
    state = {"id": "20261122T000000Z", "started": "2026-11-22T00:00:00Z", "bounds": {},
             "config": _config(), "goal": None, "plans": [], "seeds": {}, "changes": {},
             "calls": [], "ranking": ranking}  # fmt: skip
    assert ap.summary(root, state)["ranking"] == ranking
    text = ap.write_summary(root, state).read_text(encoding="utf-8")
    part = text.split("\n## Ranking\n")[1].split("\n## ")[0]
    assert text.index("## Goal") < text.index("## Ranking") < text.index("## The plan"), text
    assert [ln for ln in part.splitlines() if ln] == [
        "1. 2026-11-21-3 high, judged in scope by the supervisor: the logs fill <home>/logs",
        "2. 2026-11-21-1 low, named by you: tonight",
    ], part
    assert home not in text, "defused like the rest"
    del state["ranking"]
    assert ap.summary(root, state)["ranking"] == []
    text = ap.write_summary(root, state).read_text(encoding="utf-8")
    part = text.split("\n## Ranking\n")[1].split("\n## ")[0]
    assert "- none: the candidates kept the register's order" in part, part


def _landed_with_notes(root: Path, name: str, unchecked=(), shown=()) -> None:
    """Change `name`'s own commit on main, its message carrying the approver's notes as
    `landing.land_message()` writes them, then its `Close`."""
    paragraphs = [f"{name}: built", "It does what it says."]
    for head, notes in ((factory.landing.UNCHECKED_HEAD, unchecked),
                        (factory.landing.SHOWN_HEAD, shown)):  # fmt: skip
        if notes:
            paragraphs.append("\n".join([head, *(f"- {n}" for n in notes)]))
    _git(root, "commit", "-q", "--allow-empty", "-m", "\n\n".join(paragraphs))
    _git(root, "commit", "-q", "--allow-empty", "-m", f"Close {name}")


def _landed_part(text: str) -> list[str]:
    return [ln for ln in text.split("\n## Landed\n")[1].split("\n## ")[0].splitlines() if ln]


def _summary_state(tmp_path: Path, names: list[str]) -> dict:
    return {**_ready_state(tmp_path, names), "goal": None, "plans": [], "seeds": {}}


def _placed_three_ways(root: Path, state: dict, monkeypatch, first: str, then: str, meanwhile: str):
    """`first` placed `landed` through `train_ran()`'s reading, `then` through `train_wait()`'s,
    and `meanwhile` through `landed_meanwhile()`, as the loop places each."""
    landing: dict[str, list[str]] = {"landed": [first]}
    monkeypatch.setattr(ap, "pushed", lambda main, name: False)
    monkeypatch.setattr(
        ap, "run_step",
        lambda main, argv, cwd: {"argv": list(argv), "code": 0, "out": dict(landing), "said": ""},
    )  # fmt: skip
    ap.apply_landing(root, state, ap.train_ran(root, [first]))
    state["changes"][then]["place"] = "proposed"
    landing["landed"] = [then]
    ap.apply_landing(root, state, ap.train_wait(root, state))
    ap.landed_meanwhile(root, state)
    assert [state["changes"][n]["place"] for n in (first, then, meanwhile)] == ["landed"] * 3


def test_the_summary_lists_each_landed_change_s_notes(tmp_path, monkeypatch) -> None:
    """843 R10, R12: under each landed change's line, the approver's notes its landing commit
    carries (`train.commit_notes()` on the commit `closes()` names), the unchecked ones first under
    `UNCHECKED_HEAD`, then the plain ones under `SHOWN_HEAD`, each in the commit's order, whichever
    way the change was placed `landed`: through `train_ran()`, `train_wait()` or
    `landed_meanwhile()`. A note naming the main checkout's path reaches the summary defused."""
    root = _repo(tmp_path)
    a, b, c = "001-aa", "002-bb", "003-cc"
    _landed_with_notes(root, a, unchecked=["the drafts page went unchecked"],
                       shown=["it reads flat", f"the log sits in {root}/logs"])  # fmt: skip
    _landed_with_notes(root, b, shown=["the copy is terse"])
    _landed_with_notes(root, c, unchecked=["the phone view went unseen", "so did the tablet"])
    state = _summary_state(tmp_path, [a, b, c])
    _placed_three_ways(root, state, monkeypatch, a, b, c)
    text = ap.write_summary(root, state).read_text(encoding="utf-8")
    closes = factory.closes(root, "main")[0]
    unchecked = f"  - {factory.landing.UNCHECKED_HEAD}"
    shown = f"  - {factory.landing.SHOWN_HEAD}"
    clone = factory.run_records.CLONE_MARK
    assert _landed_part(text) == [
        f"- {a}: its commit {closes[a]['commit'][:7]}",
        unchecked, "    - the drafts page went unchecked",
        shown, "    - it reads flat", f"    - the log sits in {clone}/logs",
        f"- {b}: its commit {closes[b]['commit'][:7]}",
        shown, "    - the copy is terse",
        f"- {c}: its commit {closes[c]['commit'][:7]}",
        unchecked, "    - the phone view went unseen", "    - so did the tablet",
    ], _landed_part(text)  # fmt: skip
    assert str(root) not in text and root.resolve().as_posix() not in text


def test_the_summary_says_when_a_change_s_notes_are_unread(tmp_path) -> None:
    """843 R11: a landed change whose commit carries no notes has no notes lines; one with no
    `Close` that `closes()` finds says its notes are unread, never that it has none."""
    root = _repo(tmp_path)
    a, b = "001-aa", "002-bb"
    _landed_with_notes(root, a)
    state = _summary_state(tmp_path, [a, b])
    for name in (a, b):
        state["changes"][name]["place"] = "landed"
    text = ap.write_summary(root, state).read_text(encoding="utf-8")
    assert _landed_part(text) == [
        f"- {a}: its commit {factory.closes(root, 'main')[0][a]['commit'][:7]}",
        f"- {b}: its commit unknown; its approver's notes unread",
    ], _landed_part(text)


def test_a_run_begun_without_a_goal_resumes(tmp_path, capsys, monkeypatch) -> None:
    """R12: a state written before goals (no `goal`, `register` or `plans`) runs as before: the
    brief says it has no goal, every candidate is offered, and the summary says the register
    wasn't counted."""
    root = _repo(tmp_path)
    steps = Steps(
        root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []], {"keep-drafts": ["stop"]}
    )
    _begin(root, capsys)
    path = _common(root) / factory.run_records.AUTOPILOT_STATE
    old = json.loads(path.read_text(encoding="utf-8"))
    for key in ("goal", "register", "plans"):
        old.pop(key)
    path.write_text(json.dumps(old), encoding="utf-8")
    code, out = _loop(root, capsys)
    assert code == 0, out
    first = steps.briefs[0]
    assert "Goal: none (begun before goals)" in first
    assert all(s in first for s in (S1, S2, S3)), "nothing narrowed"
    assert out["register"] is None and out["goal"] is None
    summary = (root / out["summary"]).read_text(encoding="utf-8")
    assert "The register wasn't counted" in summary and "Goal: none" in summary


SKILL = ROOT / "plugins" / "factory" / "skills" / "autopilot" / "SKILL.md"


def test_the_skill_quotes_the_preview_question() -> None:
    """R13: the question Step 2 quotes is `preview()`'s, its values as `<…>` marks, and Steps 1
    and 3 pass the goal."""
    marks = {"arg": "<goal.arg>", "title": "<goal.title>", "source": "<goal.source>"}
    asked = ap.preview_question(
        marks, {"usd": "<usd>", "hours": "<hours>"}, {"debt": "<debt>", "risk": "<risk>"}
    )
    text = SKILL.read_text(encoding="utf-8")
    quoted = re.findall(r"^> `(Run autopilot .+)`$", text, re.M)
    assert quoted == [asked], (quoted, asked)
    step1 = text.split("## Step 1")[1].split("## Step 2")[0]
    step3 = text.split("## Step 3")[1].split("## Out of scope")[0]
    assert "--goal" in step1 and "alternatives" in step1
    assert "--goal <goal.arg>" in step3


def test_the_skill_drafts_the_ranking_the_script_reads() -> None:
    """513 R16: Step 1 drafts the ranking over every candidate, each with its priority, its
    source and its why, and writes it with `Write` to the path the script reads, then previews
    again; Step 2's `change the ranking` approves nothing and asks again; Step 3 passes the hash."""
    text = SKILL.read_text(encoding="utf-8")
    flat = " ".join(text.split())
    step1 = flat.split("## Step 1")[1].split("## Step 2")[0]
    step2 = flat.split("## Step 2")[1].split("## Step 3")[0]
    step3 = flat.split("## Step 3")[1].split("## Out of scope")[0]
    assert f"`{ap.RANKING_FILE.as_posix()}`" in step1, "the path the script reads"
    for said in (
        "`ranking.needed`",
        "`ranking.path`",
        "`Write`",
        "every candidate",
        "`high`",
        "`normal`",
        "`low`",
        "`named`",
        "`judged`",
        "why",
        "`--preview` again",
    ):
        assert said in step1, said
    assert "`<n>. <seed> — <high|normal|low> — <named|judged> — <why>`" in step1
    for said in ("`change the ranking`", "approves nothing", "rewrite", "`--preview` again"):
        assert said in step2, said
    begin = [ln for ln in text.splitlines()
             if ln.startswith("uv run") and "factory.py autopilot --begin " in ln]  # fmt: skip
    assert len(begin) == 1 and begin[0].endswith(" --ranking <ranking.hash>"), begin
    assert "`ranking`" in step3


# ---------------------------------------------------------------- 248. the code the run runs


RUNS_IT = "touches the code this run runs:"
OWN_IN_THIS_REPO = [
    "scripts/",
    "templates/",
    "guide/",
    "hooks/",
    ".claude-plugin/",
    "plugins/factory/scripts/",
    "plugins/factory/agents/",
    "plugins/factory/prompts/",
    "plugins/factory/.claude-plugin/",
]


@pytest.mark.portable
def test_own_paths_are_the_running_plugins_dirs_inside_main() -> None:
    """248 R1: read in place from this repo, the running code is the sdlc root's and the factory
    root's own directories, each one there, and nothing a step never executes."""
    found = ap.own_paths(ROOT)
    assert found == OWN_IN_THIS_REPO, found
    assert all((ROOT / p).is_dir() for p in found), found
    assert not {"skills/", "docs/", "tests/", "plugins/factory/skills/"} & set(found)


@pytest.mark.portable
def test_own_paths_are_none_for_a_plugin_read_from_outside(tmp_path) -> None:
    """248 R1: a main checkout the plugin isn't read from, as a host on the marketplace cache."""
    assert ap.own_paths(tmp_path) == []


def _own_root(root: Path, monkeypatch) -> Path:
    """`plugins/factory/` inside `root`'s checkout, with a `factory.py`, as the running factory."""
    own = root / "plugins" / "factory"
    (own / "scripts").mkdir(parents=True, exist_ok=True)
    (own / "scripts" / "factory.py").write_text("# the factory\n", encoding="utf-8")
    (own / "README.md").write_text("# the factory\n", encoding="utf-8")
    monkeypatch.setattr(factory, "FACTORY_ROOT", own)
    return own


def _a_change_editing(tmp_path, monkeypatch, *edits: str) -> list[str]:
    root = _change(tmp_path)
    _git(root, "checkout", "-q", "main")
    _own_root(root, monkeypatch)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the factory")
    _git(root, "checkout", "-q", NAME)
    _git(root, "merge", "-q", "main")
    for edit in edits:
        (root / edit).write_text("# changed\n", encoding="utf-8")
    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    folder = root / ".sdlc" / "work" / NAME
    return ap.hold_causes(root, root, folder, {"guards": []})


def test_a_change_to_the_running_code_is_held_whatever_the_guards(tmp_path, monkeypatch) -> None:
    """248 R2: `guards = []` and still held, the cause naming the path and saying why."""
    causes = _a_change_editing(tmp_path, monkeypatch, "plugins/factory/scripts/factory.py")
    mine = [c for c in causes if c.startswith(RUNS_IT)]
    assert len(mine) == 1 and "plugins/factory/scripts/factory.py" in mine[0], causes
    assert "whatever guards says" in mine[0], mine


def test_a_change_outside_the_running_code_is_not_held_for_it(tmp_path, monkeypatch) -> None:
    """248 R2: the factory's README is no code a step runs."""
    causes = _a_change_editing(tmp_path, monkeypatch, "plugins/factory/README.md")
    assert not [c for c in causes if c.startswith(RUNS_IT)], causes


def _own_repo(tmp_path: Path, monkeypatch, toml: str = ENABLED) -> tuple[Path, Path]:
    root = _repo(tmp_path, toml)
    own = _own_root(root, monkeypatch)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "the factory")
    return root, own


def test_a_run_never_lands_the_code_it_runs(tmp_path, capsys, monkeypatch) -> None:
    """248 R3: with `guards = []`, a change editing the running `factory.py` is held, never named
    to `land-check` or `train --begin`, and main's `factory.py` is what it was at `--begin`."""
    root, own = _own_repo(tmp_path, monkeypatch, ENABLED + "guards = []\n")
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    steps.items = SEEDS[:1]

    def edit(argv, cwd):
        (cwd / "plugins" / "factory" / "scripts" / "factory.py").write_text("# mine\n", "utf-8")

    steps.hooks["carry"] = edit
    before = (own / "scripts" / "factory.py").read_bytes()
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    name, mine, _ = _only(root)
    assert mine["place"] == "held", mine
    assert f"{RUNS_IT} plugins/factory/scripts/factory.py" in mine["why"], mine["why"]
    num = name.split("-")[0]
    landing = steps.ran("land-check") + steps.ran("train", "--begin")
    assert not [a for _, a in landing if num in a], landing
    assert (own / "scripts" / "factory.py").read_bytes() == before
    assert not out["landed"], out


def test_begin_fixes_the_running_codes_digests(tmp_path, capsys, monkeypatch) -> None:
    """248 R4: `--begin` keeps a sha256 of every file of the running code, both plugins', keyed
    by POSIX paths, and writes nothing in a tree."""
    root = _repo(tmp_path)
    Steps(root, monkeypatch, {}, [[]])
    _begin(root, capsys)
    code = ap.read_state(root)["code"]
    script = factory.FACTORY_SCRIPT.read_bytes()
    assert code["factory/scripts/factory.py"] == hashlib.sha256(script).hexdigest()
    assert "sdlc/scripts/sdlc.py" in code and "factory/agents/builder.md" in code, sorted(code)
    assert "sdlc/templates/intent.md" in code and "factory/.claude-plugin/plugin.json" in code
    assert not [k for k in code if "\\" in k or "__pycache__" in k], sorted(code)
    assert not [k for k in code if k.startswith(("sdlc/skills/", "sdlc/docs/", "sdlc/tests/"))]
    assert _git(root, "status", "--porcelain") == "", "nothing in a tree"


def test_a_run_ends_when_its_code_changes_under_it(tmp_path, capsys, monkeypatch) -> None:
    """248 R5: a file of the running code edited while a step runs: the step ends, nothing more
    starts, and the run ends naming the file, in `--summary` and `summary.md`."""
    root, own = _own_repo(tmp_path, monkeypatch)
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    steps.items = SEEDS[:1]
    steps.hooks["gate"] = lambda argv, cwd: (own / "scripts" / "factory.py").write_text(
        "# landed by hand\n", encoding="utf-8"
    )
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    why = "the plugin's own code changed under the run: factory/scripts/factory.py"
    assert code == 0 and out["reason"] == why, out
    gate = next(i for i, (_, a) in enumerate(steps.log) if a[0] == "gate")
    assert len(steps.log) == gate + 1, steps.log[gate:]
    assert not out["landed"], out
    code, said = _run(capsys, ap.cmd_autopilot, root, "summary")
    assert said["reason"] == why, said
    assert why in (root / out["summary"]).read_text(encoding="utf-8")
    code, out = _loop(root, capsys)
    assert code == 1 and out["refusals"] == [ap.ENDED_RUN], out
    assert len(steps.log) == gate + 1, "the ended run is never run again (729 D5)"


def test_a_run_begun_without_digests_runs_as_before(tmp_path, capsys, monkeypatch) -> None:
    """248 R6: a state with no `code`, as one begun before 248, is never checked against it."""
    root, own = _own_repo(tmp_path, monkeypatch)
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    steps.items = SEEDS[:1]
    _begin(root, capsys)
    state = ap.read_state(root)
    del state["code"]
    ap.write_state(root, state)
    assert ap.code_changed(state) == []
    (own / "scripts" / "factory.py").write_text("# changed\n", encoding="utf-8")
    code, out = _loop(root, capsys)
    assert code == 0 and out["landed"], out
    assert "code changed" not in out["reason"], out


def test_preview_names_the_code_the_run_never_lands(
    tmp_path, capsys, fake_sdlc, no_env, monkeypatch
) -> None:
    """248 R8: one *Budgets* line: the plugin read from outside, or the paths held whatever
    `guards` says, ending the run if they change under it."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
    budgets = out["shown"].split("Budgets")[1].split("First candidates")[0]
    assert "read from outside this repo" in budgets, budgets
    _own_root(root, monkeypatch)
    code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
    budgets = out["shown"].split("Budgets")[1].split("First candidates")[0]
    assert "plugins/factory/scripts/, plugins/factory/agents/" in budgets, budgets
    assert "whatever guards says" in budgets and "the run ends if" in budgets, budgets


README = ROOT / "plugins" / "factory" / "README.md"


def test_the_docs_hold_the_running_code_whatever_the_guards() -> None:
    """248 R9: the README and the skill say the running code is held whatever `guards` holds, and
    the guards' parenthesis no longer claims to be what keeps it from landing unseen."""
    for path in (README, SKILL):
        assert "whatever `guards`" in " ".join(path.read_text(encoding="utf-8").split()), path
    flat = " ".join(README.read_text(encoding="utf-8").split())
    assert "the code that runs the rest of the run is never landed unseen" not in flat


SIX = [f"plugins/factory/scripts/m{n}.py" for n in range(6)]


def test_the_running_code_cause_names_five_paths_at_most(tmp_path, monkeypatch) -> None:
    """248 R2: six paths of the running code touched, five named in the cause."""
    causes = _a_change_editing(tmp_path, monkeypatch, *SIX)
    (mine,) = [c for c in causes if c.startswith(RUNS_IT)]
    named = [p for p in SIX if p in mine]
    assert named == SIX[:5], mine


def test_the_code_changed_reason_names_five_files_at_most(tmp_path, monkeypatch) -> None:
    """248 R5: six files of the running code added under a run, all six read as changed, five
    named in the run's end reason."""
    own = _own_root(tmp_path, monkeypatch)
    state = {"code": ap.code_digests()}
    for path in SIX:
        (tmp_path / path).write_text("# new\n", encoding="utf-8")
    moved = ap.code_changed(state)
    assert moved == [f"factory/scripts/m{n}.py" for n in range(6)], moved
    reason = ap.end_reason({"code_changed": moved})
    assert reason == f"{ap.CODE_CHANGED}: {', '.join(moved[:5])}", reason
    assert (own / "scripts" / "factory.py").is_file()


def test_a_train_in_flight_is_cancelled_once_when_the_code_changes(
    tmp_path, capsys, monkeypatch
) -> None:
    """248 R5: the code changes while a train runs: the loop runs `train --cancel` exactly once,
    and nothing starts after it but the train's own end."""
    root, own = _own_repo(tmp_path, monkeypatch)
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    steps.items = SEEDS[:1]
    told = threading.Event()
    real_wait = ap.wait
    # The loop wakes often, as it would when another change's step ends beside the train.
    monkeypatch.setattr(
        ap,
        "wait",
        lambda fs, timeout=None, return_when=None: real_wait(
            fs, timeout=0.05, return_when=return_when
        ),
    )

    def train(argv, cwd):
        if argv[1] == "--run":
            (own / "scripts" / "factory.py").write_text("# landed by hand\n", encoding="utf-8")
            assert told.wait(10), "the loop never cancelled the train"
        if argv[1] == "--cancel":
            told.set()

    steps.hooks["train"] = train
    real_reply = steps.reply

    def reply(argv, cwd):
        if argv[:2] == ["train", "--run"]:
            return {"landed": [], "ejected": [], "stopped": {"next": "cancel", "reason": "x"}}
        return real_reply(argv, cwd)

    steps.reply = reply
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    assert out["reason"].startswith(ap.CODE_CHANGED), out
    cancels = [i for i, (_, a) in enumerate(steps.log) if a == ["train", "--cancel"]]
    assert len(cancels) == 1, steps.log
    after = [a for _, a in steps.log[cancels[0] + 1 :]]
    assert all(a[0] == "train" and a[1] != "--begin" for a in after), after
    assert not out["landed"], out


def test_autopilot_holds_a_change_at_direct(tmp_path, monkeypatch) -> None:
    """273 R11: a `direct` reading holds the change for the person: the loop runs no command but
    its reading's own."""
    calls: list[list[str]] = []
    readings = {"decisions": {}, "verdicts": {"next": "direct", "round": 2}}

    def step(main, argv, cwd):
        calls.append(list(argv))
        return {"argv": list(argv), "code": 0, "out": readings.get(argv[0], {}), "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    got = ap.build_step(tmp_path, NAME, {"head": "abc"}, tmp_path, "008")
    assert got["hold"] == "the loop can't take the step 'direct'", got
    assert [c[0] for c in calls] == ["decisions", "verdicts"], calls


@pytest.mark.parametrize("nxt", ["build", "fix", "rework"])
def test_a_parked_build_step_takes_no_snapshot(tmp_path, monkeypatch, nxt) -> None:
    """478: an `agent` step that parks under outside pressure is followed by no `snapshot`, so
    `build/round-<N>.files` is written only after a builder session that ran; one that ran is
    snapshotted as before."""
    for parked in (True, False):
        calls: list[list[str]] = []
        agent = {"parked": {"step": "agent", "round": 2}} if parked else {"to": "build/round-2.md"}
        readings = {"decisions": {}, "verdicts": {"next": nxt, "round": 2}, "agent": agent}

        def step(main, argv, cwd, calls=calls, readings=readings):
            calls.append(list(argv))
            return {"argv": list(argv), "code": 0, "out": readings.get(argv[0], {}), "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        got = ap.build_step(tmp_path, NAME, {"head": "abc"}, tmp_path, "008")
        assert "hold" not in got, got
        ran = [c[0] for c in calls]
        if parked:
            assert ran == ["decisions", "verdicts", "agent"], calls
        else:
            assert ran == ["decisions", "verdicts", "agent", "snapshot"], calls


@pytest.mark.portable
def test_child_env_strips_the_agent_session_marker(monkeypatch) -> None:
    """378 R4: no host command the factory starts is given `AGENT_SESSION_ENV`, even while it is
    set here, as a session's own `factory.py check` would have it."""
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    assert factory.AGENT_SESSION_ENV not in factory.child_env()
    assert factory.AGENT_SESSION_ENV not in factory.child_env(2)
    assert factory.os.environ[factory.AGENT_SESSION_ENV] == "1", "it never edits this environment"


def test_autopilot_never_answers_a_finding(tmp_path, capsys, monkeypatch) -> None:
    """378 R10: a finding is the person's to read: `answer --by autopilot` refuses its line,
    writing nothing, inside a live run's children too."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    path = _ledger(folder, "- [ ] D1 (builder round 1, finding): The scope is wrong.")
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    before = path.read_text(encoding="utf-8")
    code, out = _run(capsys, factory.cmd_answer, root, "008", "D1", "autopilot")
    assert code == 1 and "person" in out["refusals"][0], out
    assert path.read_text(encoding="utf-8") == before


def test_autopilot_holds_an_unseen_finding(tmp_path) -> None:
    """378 R14: an open finding is one no person has seen, so `hold_causes()` holds on it by id;
    once the person ticks it, it holds no more."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    path = _ledger(folder, "- [ ] D3 (code round 1, finding): The scope is wrong.")
    causes = ap.hold_causes(root, root, folder, {"guards": []})
    assert "a finding no person has seen: D3" in causes, causes
    path.write_text(path.read_text().replace("- [ ] D3", "- [x] D3").rstrip("\n")
                    + " → decided: seen\n", encoding="utf-8")  # fmt: skip
    assert not any("finding" in c for c in ap.hold_causes(root, root, folder, {"guards": []}))


def test_autopilot_holds_an_open_look_and_never_answers_one(tmp_path, capsys, monkeypatch) -> None:
    """465 R12: an open current look is held by id before `finish()` answers anything, and
    `answer --by autopilot` refuses it, and the reconsider line, writing nothing; once the person
    answers the look, it holds no more."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "build").mkdir()
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
    (folder / "decision.md").write_text(
        "DECISION: ESCALATE\n\n- ESCALATED: look: an open Medium finding\n"
        "  - RISK: medium: a reader misses the second line\n\n"
        "## Reconsider the approach\n\nSplit it.\n",
        encoding="utf-8",
    )
    _run(capsys, factory.cmd_decisions, root, "008")
    path = folder / "decisions.md"
    assert "D1 (approver round 1, look)" in path.read_text(encoding="utf-8")
    assert "D2 (approver round 1, blocking)" in path.read_text(encoding="utf-8")
    causes = ap.hold_causes(root, root, folder, {"guards": []})
    assert "a look only the person answers: D1" in causes, causes
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    before = path.read_text(encoding="utf-8")
    for ident, why in (("D1", factory.AUTOPILOT_LOOKS), ("D2", factory.AUTOPILOT_RECONSIDERS)):
        code, out = _run(capsys, factory.cmd_answer, root, "008", ident, "autopilot")
        assert (code, out["refusals"]) == (1, [why]), out
    assert path.read_text(encoding="utf-8") == before
    path.write_text(before.replace("- [ ] D1 (approver round 1, look): an open Medium finding",
                                   "- [x] D1 (approver round 1, look): an open Medium finding"
                                   " → decided: accepted as built"), encoding="utf-8")  # fmt: skip
    assert not any("a look" in c for c in ap.hold_causes(root, root, folder, {"guards": []}))


@pytest.mark.parametrize(
    ("notes", "weighs"),
    [("- SHOWN: the copy — it reads flat\n", False),
     ("- UNCHECKED: the CSV — no reviewer ran it\n", True),
     ("- SHOWN: the copy — it reads flat\n- UNCHECKED: the CSV — no reviewer ran it\n", True)],
    ids=["plain", "unchecked", "both"],
)  # fmt: skip
def test_autopilot_lands_shown_notes_as_its_own(tmp_path, notes, weighs) -> None:
    """465 R12, 831 R10: a change autopilot lands with notes carries `Sdlc-Landed: by=autopilot`,
    never the person's; an `- UNCHECKED:` note gives the `shown` signal, which counts in its change
    risk, and `- SHOWN:` notes alone give none; `shown` stays a kind."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").write_text(f"DECISION: READY\n\nFine.\n\n{notes}", encoding="utf-8")
    L = factory.landing
    text = L.land_message(root, folder, "autopilot", False)
    assert "Approver's notes" in text and "Shown at landing" not in text, text
    assert sdlc.metrics.parse_trailers(text)["landed"]["by"] == "autopilot"
    assert "shown" in L.SIGNAL_KINDS and "shown" in sdlc.metrics.LANDED_SIGNALS
    kinds: list[str] = []
    parts: dict = {}
    cfg = json.loads(json.dumps(factory.DEFAULTS))
    signals, _ = L.land_signals(folder, root, "READY", cfg, {}, kinds=kinds, probe=False,
                                parts=parts)  # fmt: skip
    assert len(parts["shown"]) + len(parts["unchecked"]) == notes.count("\n"), parts
    shown = [(k, s) for k, s in zip(kinds, signals, strict=True) if k == "shown"]
    assert shown == ([("shown", "notes on what went unchecked: 1")] if weighs else []), signals
    changes = {"008-a": {"place": "landed", "signals": shown}}
    risk = factory.run_records.change_risk({"config": _config(), "changes": changes})
    want = factory.run_records.RISK_OTHER if weighs else 0
    assert risk["by_change"] == {"008-a": want}, risk


@pytest.mark.parametrize("head", ["DECISION: READY", "DECISION: ESCALATE"])
def test_the_approvers_notes_add_no_hold(tmp_path, capsys, head) -> None:
    """831 R11: `hold_causes()` of a change is the same with or without notes of either kind on
    its decision, filed by `decisions` as a run files them."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "build").mkdir(exist_ok=True)
    (folder / "build" / "round-1.md").write_text("Built.\n", encoding="utf-8")
    decision = folder / "decision.md"
    plain = f"{head}\n\n- ESCALATED: look: an open Medium finding\n  - RISK: medium: a miss\n"
    causes = []
    for notes in ("", "- UNCHECKED: the CSV — no reviewer ran it\n- SHOWN: the copy — flat\n"):
        decision.write_text(plain + notes, encoding="utf-8")
        _run(capsys, factory.cmd_decisions, root, "008")
        causes.append(ap.hold_causes(root, root, folder, {"guards": []}))
    assert causes[0] == causes[1], causes


def test_autopilot_holds_its_own_amendment_answer(tmp_path) -> None:
    """378 R14: a blocking line autopilot answered `add a requirement: …` is the person's to
    make, so `hold_causes()` holds on it by id; the person's own answer holds nothing."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    line = "- [x] D2 (builder round 1, blocking): Add one? → decided{}: add a requirement: X"
    path = _ledger(folder, line.format(" by autopilot"))
    causes = ap.hold_causes(root, root, folder, {"guards": []})
    assert "a requirement only the person adds: D2" in causes, causes
    path.write_text(f"# Decisions\n\n{line.format('')}\n", encoding="utf-8")
    assert not any("requirement" in c for c in ap.hold_causes(root, root, folder, {"guards": []}))


# ---------------------------------------------------------------- 440: autopilot's replies redacted

HOST_PATTERN = r"(?i)\bwidget-\d+\b"
REDACTS = f"[evidence]\nredact = ['{HOST_PATTERN}']\n"


@pytest.mark.parametrize("task", ["wave", "intent"])
@pytest.mark.parametrize("redact", [True, False])
def test_autopilots_replies_are_filed_redacted(tmp_path, capsys, monkeypatch, task, redact) -> None:
    """440: with the base branch's `[evidence] redact` set, the planner's `waves/wave-<n>.md` and
    the intent-writer's `intents/<seed>.md` hold no match of it, each written `<redacted>` as a
    change's reply is; with none set, the reply is filed as `_placeholders()` alone leaves it."""
    root = _repo(tmp_path, ENABLED + (REDACTS if redact else ""))
    reply = "Planned: Widget-7 first, then widget-42.\n"
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [reply], None, None))
    (_common(root) / factory.run_records.AUTOPILOT_STATE).write_text(
        '{"id": "run-1"}', encoding="utf-8"
    )
    run = root / factory.run_records.REPORTS / "autopilot" / "run-1"
    (run / "briefs").mkdir(parents=True)
    brief = "wave.md" if task == "wave" else f"intent-{S1}.md"
    (run / "briefs" / brief).write_text("Do it.\n", encoding="utf-8")
    with _under_lock(root, monkeypatch) as held:
        assert held
        seed = None if task == "wave" else S1
        code, out = _run(capsys, factory.cmd_autopilot_agent, root, task, seed)
    assert code == 0, out
    filed = (root / out["to"]).read_text(encoding="utf-8")
    if redact:
        assert not re.search(HOST_PATTERN, filed), filed
        assert filed == "Planned: <redacted> first, then <redacted>.\n"
    else:
        assert filed == factory._placeholders(reply, root)


@pytest.mark.parametrize("task", ["wave", "intent"])
def test_autopilots_sessions_get_their_effort(tmp_path, capsys, monkeypatch, task) -> None:
    """454 R4, R5: the planner and the intent-writer start at their own `[effort]` key, the
    base branch's, each start a vouched row in the run's folder; `default` passes no flag."""
    seen: list[list[str]] = []
    monkeypatch.setattr(
        factory, "_claude", lambda argv, cwd: seen.append(argv) or (0, ["Done."], None, None)
    )
    key = "autopilot-planner" if task == "wave" else "intent-writer"
    for effort in ("low", "default"):
        root = _repo(tmp_path / effort, ENABLED + f'[effort]\n{key} = "{effort}"\n')
        (_common(root) / factory.run_records.AUTOPILOT_STATE).write_text(
            '{"id": "run-1"}', encoding="utf-8"
        )
        run = root / factory.run_records.REPORTS / "autopilot" / "run-1"
        (run / "briefs").mkdir(parents=True)
        brief = "wave.md" if task == "wave" else f"intent-{S1}.md"
        (run / "briefs" / brief).write_text("Do it.\n", encoding="utf-8")
        with _under_lock(root, monkeypatch) as held:
            assert held
            seed = None if task == "wave" else S1
            code, out = _run(capsys, factory.cmd_autopilot_agent, root, task, seed)
        assert code == 0, out
        argv = seen[-1]
        if effort == "default":
            assert "--effort" not in argv, argv
        else:
            assert argv[argv.index("--effort") + 1] == "low", argv
        row = factory.session_start(root, run, out["session"])
        assert row is not None and (row["role"], row["effort"]) == (key, effort), row


# ---------------------------------------------------------------- 448. the host's deploy


def test_the_preview_question_names_the_deploy(tmp_path, capsys, fake_sdlc, no_env) -> None:
    """448 R14: with the base branch's `land_deploy` set, the question names the command its yes
    approves; unset, it is as it was."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    _, unset = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
    assert "deploy" not in unset["question"]
    _on_main(root, "[commands]\nland_deploy = '! make deploy {id}'\n", "config.toml")
    _, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
    clause = (
        ", each landed change's deploy (make deploy {id}) run from the main checkout after its "
        "close, the run ending at the first deploy that stops"
    )
    assert clause in out["question"], out["question"]
    assert out["question"].replace(clause, "") == unset["question"]


def test_land_batch_reads_a_deploy_stop(tmp_path, monkeypatch) -> None:
    """448 R14: a train stopped on a landed change's owed or failed deploy is a `deploy_stop`
    naming the change and the command or line, which `apply_landing()` keeps in the state; a
    stop on anything else is none."""
    name = "008-one"
    state = {"changes": {name: {"worktree": str(tmp_path)}}}
    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    batch = [{"change": name, "signal_kinds": ["deploy"], "signals": ["x"]}]
    stopped = {"next": "close", "change": name, "reason": "008-one landed, but its deploy stopped"}
    deploys = [{"change": name, "state": "stopped", "exit": 77, "command": "make deploy 8",
                "line": '{"run": "./admin.sh 8"}'}]  # fmt: skip
    outs = {"land-check": {"batch": batch},
            "train": {"landed": [name], "stopped": stopped, "deploys": deploys}}  # fmt: skip

    def step(main, argv, cwd):
        return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    got = ap.land_batch(tmp_path, state, [name])
    assert got["deploy_stop"] == f'{name}\'s deploy stopped (exit 77): {{"run": "./admin.sh 8"}}'
    assert got["landed"] == [name], got
    ap.apply_landing(tmp_path, state, got)
    assert state["deploy_stop"] == got["deploy_stop"]
    assert ap.end_reason(state).endswith(got["deploy_stop"]) and "deploy" in ap.end_reason(state)
    # 488 R14: one that never ran names why; an older close's report still ends the run.
    never = [{"change": name, "state": "stopped", "exit": None, "why": "the push was refused"}]
    outs["train"] = {"landed": [name], "stopped": stopped, "deploys": never}
    assert ap.land_batch(tmp_path, state, [name])["deploy_stop"] == (
        f"{name}'s deploy stopped (never ran: the push was refused)"
    )
    older = [{"change": name, "state": "failed", "exit": 4, "line": "it broke"}]
    outs["train"] = {"landed": [name], "stopped": stopped, "deploys": older}
    assert ap.land_batch(tmp_path, state, [name])["deploy_stop"] == (
        f"{name}'s deploy stopped (exit 4): it broke"
    )
    outs["train"] = {"landed": [name], "deploys": [{"change": name, "state": "done"}]}
    assert "deploy_stop" not in ap.land_batch(tmp_path, state, [name])


def test_a_waiting_deploy_ends_the_run(tmp_path, monkeypatch) -> None:
    """516 R9: a train stopped on a landed change's deploy waiting on the person ends the run as a
    stopped one does, the change landed, its reason saying it waits on you and with what."""
    name = "008-one"
    state = {"changes": {name: {"worktree": str(tmp_path)}}}
    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    batch = [{"change": name, "signal_kinds": ["deploy"], "signals": ["x"]}]
    stopped = {"next": "close", "change": name, "reason": "008-one landed, but its deploy waits"}
    deploys = [{"change": name, "state": "waiting", "exit": 77, "command": "make deploy 8",
                "line": "make: Error 77", "person_command": "! make deploy -- 8"}]  # fmt: skip
    outs = {"land-check": {"batch": batch},
            "train": {"landed": [name], "stopped": stopped, "deploys": deploys}}  # fmt: skip

    def step(main, argv, cwd):
        return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    got = ap.land_batch(tmp_path, state, [name])
    said = f"{name}'s deploy is waiting on you (exit 77): ! make deploy -- 8"
    assert got["deploy_stop"] == said and got["landed"] == [name], got
    ap.apply_landing(tmp_path, state, got)
    assert ap.end_reason(state).endswith(said), ap.end_reason(state)


def test_a_deploy_stop_ends_the_run_and_begins_no_train_after(
    tmp_path, capsys, monkeypatch
) -> None:
    """448 R14: a landing whose train stopped on a deploy ends the run once the steps in flight
    are done, its reason naming the deploy, and no train begins after it."""
    root, _ = _own_repo(tmp_path, monkeypatch)
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    steps.items = SEEDS[:1]
    real_reply = steps.reply

    def reply(argv, cwd):
        if argv[:2] == ["train", "--run"]:
            [name] = steps.batch
            _git(root, "commit", "-q", "--allow-empty", "-m", f"Close {name}")
            return {
                "landed": [name],
                "ejected": [],
                "stopped": {"next": "close", "change": name, "reason": "deploy stopped"},
                "deploys": [{"change": name, "state": "stopped", "line": "./admin.sh"}],
            }
        return real_reply(argv, cwd)

    steps.reply = reply
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    assert "deploy" in out["reason"] and "./admin.sh" in out["reason"], out
    runs = [i for i, (_, a) in enumerate(steps.log) if a[:2] == ["train", "--run"]]
    assert len(runs) == 1, steps.log
    after = [a for _, a in steps.log[runs[0] + 1 :]]
    assert not any(a[:2] == ["train", "--begin"] for a in after), after


def test_autopilot_never_answers_a_before_build_step(tmp_path, capsys, monkeypatch) -> None:
    """448 R17: a blocking line filed for a before-build step is the person's: `autopilot_answer()`
    gives `AUTOPILOT_PERSON`, `answer --by autopilot` refuses it and writes nothing, and the loop
    holds the change."""
    line = (
        "- [ ] D1 (builder round 1, blocking): Before the slow gate: R4: create the tables, the "
        "admin\n  - OPTION: done — you did it\n  - OPTION: not needed — nothing needs it\n"
    )
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    path = folder / "decisions.md"
    path.write_text("# Decisions\n\n" + line, encoding="utf-8")
    [entry] = factory.read_ledger(folder)
    assert factory.autopilot_answer(entry) == (None, factory.AUTOPILOT_PERSON)
    before = path.read_bytes()
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    code, out = _run(capsys, factory.cmd_answer, root, "008", "D1", "autopilot")
    assert code == 1 and out["refusals"] == [factory.AUTOPILOT_PERSON], out
    assert path.read_bytes() == before
    root, steps = _one_change(
        tmp_path / "loop", capsys, monkeypatch, ["build", {"next": "decide", "pending": ["D1"]}]
    )
    steps.hooks["decisions"] = _writes_ledger(line)
    _loop(root, capsys)
    _, mine, folder = _only(root)
    assert mine["place"] == "held" and factory.AUTOPILOT_PERSON in mine["why"], mine
    assert "- [ ] D1" in (folder / "decisions.md").read_text(encoding="utf-8")


def test_the_preview_question_names_the_cleanup(tmp_path, capsys, fake_sdlc, no_env) -> None:
    """452 R9: with the base branch's `close_cleanup_runs` true, the question names the cleanup
    right after `by=autopilot`, or after the deploy's clause when there is one; unset or off, it is
    as it was."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)

    def asked(config: str | None) -> str:
        if config is not None:
            _on_main(root, config, "config.toml")
        argv = ("preview", None, ["drafts"], 20.0, 6.0, 1)
        return _run(capsys, ap.cmd_autopilot, root, *argv)[1]["question"]

    unset = asked(None)
    cleanup = "[commands]\nclose_cleanup = '! sh cleanup.sh {id}'\n"
    assert asked(cleanup) == unset
    assert asked(cleanup + "close_cleanup_runs = false\n") == unset
    clause = (
        ", each landed change's cleanup (sh cleanup.sh {id}) run from the main checkout as its "
        "close's last step"
    )
    on = asked(cleanup + "close_cleanup_runs = true\n")
    assert "by=autopilot" + clause in on, on
    assert on.replace(clause, "") == unset
    both = asked(cleanup + "close_cleanup_runs = true\nland_deploy = 'make deploy {id}'\n")
    assert "the run ending at the first deploy that stops" + clause in both, both


def test_land_batch_holds_a_change_that_sets_a_close_key(tmp_path, monkeypatch) -> None:
    """452 R10: a change whose `land-check` signals include `commands` is held for the person,
    never begun or landed, the hold naming the signal; the rest lands."""
    sets, plain = "008-sets", "009-plain"
    state = {"changes": {n: {"worktree": str(tmp_path)} for n in (sets, plain)}}
    monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
    said = 'sets what a close runs: commands.land_deploy: unset → "make deploy {id}"'
    batch = [
        {"change": sets, "signal_kinds": ["commands"], "signals": [said],
         "commands": [{"key": "commands.land_deploy", "base": "unset",
                       "lands": '"make deploy {id}"'}]},
        {"change": plain, "signal_kinds": [], "signals": []},
    ]  # fmt: skip
    outs = {"land-check": {"batch": batch}, "train": {"landed": [plain]}}
    calls: list[list[str]] = []

    def step(main, argv, cwd):
        calls.append(list(argv))
        return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    got = ap.land_batch(tmp_path, state, [sets, plain])
    why = f"it sets what a close runs: only the person's yes lands it: {said}"
    assert got["held"] == {sets: why}, got["held"]
    begun = next(c for c in calls if c[:2] == ["train", "--begin"])
    assert "008" not in begun and "009" in begun, begun
    assert got["landed"] == [plain]


# ---------------------------------------------------------------- 468: an agent that parked


def test_autopilot_reads_a_parked_agent_as_no_failure(tmp_path, monkeypatch) -> None:
    """468 R17: an `agent` that exited 0 printing `parked` started no session and is no failed
    step: `_failed()` gives None, the change isn't held, and its next reading is `verdicts`'."""
    park = {"step": "agent", "round": 1, "resource": "memory",
            "holder": "a process outside the factory", "retry": "2999-01-01T00:05:00Z",
            "deadline": "2999-01-01T01:00:00Z", "attempts": 1, "notes": []}  # fmt: skip
    parked = {
        "argv": ["agent", "008", "--task", "build"],
        "code": 0,
        "out": {"change": "008-x", "task": "build", "round": 1, "parked": park},
        "said": "",
    }
    assert ap._failed(parked) is None
    reading = {"next": "build", "round": 1, "built": 0, "decision": None}
    ran: list[list[str]] = []

    def step(main, argv, cwd):
        ran.append(list(argv))
        out = {"verdicts": reading, "agent": parked["out"]}.get(argv[0], {})
        return {"argv": list(argv), "code": 0, "out": out, "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    name = "008-x"
    state = {"changes": {name: {"worktree": str(tmp_path), "place": "building", "head": "abc"}}}
    got = ap.build_step(tmp_path, name, state["changes"][name], tmp_path, "008")
    assert any(a[:1] == ["agent"] for a in ran) and "hold" not in got, got
    held = []
    monkeypatch.setattr(ap, "hold", lambda main, st, n, why: held.append(why))
    monkeypatch.setattr(ap, "record_calls", lambda *a: None)
    ap.apply_change(tmp_path, state, name, got)
    assert held == [], held


@pytest.mark.parametrize("mode", ["preview", "begin"])
def test_autopilot_refuses_a_pr_repo_with_a_prerequisite_unmet(
    tmp_path, capsys, fake_sdlc, no_env, mode
) -> None:
    """555 R2, retiring 527 R28's refusal: with `[git] land = "pr"` on the base branch, a
    prerequisite `sdlc.py pr-check` finds unmet refuses before anything is asked or written,
    named, as one that can't be read is."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    _on_main(root, '[git]\nland = "pr"\n', "config.toml")
    code, out = _run(capsys, ap.cmd_autopilot, root, mode, None, ["drafts"], 20.0, 6.0, 1)
    assert code == 1 and "pr-check couldn't be read" in " ".join(out["refusals"]), out
    assert ["pr-check"] in fake_sdlc and out.get("question") is None
    assert ap.read_state(root) is None


def test_autopilot_reads_the_register_through_sdlc_on_issues(tmp_path, monkeypatch) -> None:
    """558 R18: `register_ids()` and `seed_text()` read `sdlc.py entries` when `config` says the
    register is on GitHub issues, and the file otherwise."""
    root = tmp_path / "host"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".sdlc" / "work" / "inbox.md").write_text(
        "# Inbox\n\n## [2026-12-01-1] [idea] In the file\n\nFile.\n", encoding="utf-8"
    )
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    on_issues = "# Register\n\n## [2026-12-02-1] [idea] On GitHub\n\nIssues.\n"

    def stand_in(args, cwd, **_):
        if args[0] == "config":
            return 0, {"register": {"backend": "issues"}}, ""
        return (0, None, on_issues) if args[0] == "entries" else (1, None, "")

    monkeypatch.setattr(factory, "_sdlc", stand_in)
    assert ap.register_ids(root) == ["2026-12-01-1"]
    (root / ".sdlc" / "config.toml").write_text('[register]\nbackend = "issues"\n', "utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "issues")
    assert ap.register_ids(root) == ["2026-12-02-1"]
    assert "Issues." in ap.seed_text(root, "2026-12-02-1")
    assert ap.seed_text(root, "2026-12-01-1").strip() == ""


def test_running_code_covers_what_autopilot_watches() -> None:
    """681 R12: the pull holds back every path autopilot's `code_digests()` hashes, so a pull at
    its unattended `new` never ends its run: each `SDLC_OWN` entry is in `RUNNING_CODE`, and
    `plugins/factory/` holds every `FACTORY_OWN` one."""
    running = sdlc.closing.RUNNING_CODE
    assert set(ap.SDLC_OWN) <= set(running), running
    home = Path(factory.FACTORY_ROOT).resolve().relative_to(ROOT.resolve()).as_posix()
    assert f"{home}/" in running, (home, running)
    assert ap.FACTORY_OWN and not any(own.startswith(("/", "..")) for own in ap.FACTORY_OWN)


# ---------------------------------------------------------------- 683 R11: a base only behind


def test_an_autopilot_landing_pulls_a_base_only_behind(
    tmp_path, gh, monkeypatch, capsys, as_the_person
) -> None:
    """683 R11: under `land = "pr"`, with the local base only behind the remote's, `land_batch()`
    runs its real `land-check` and `train --begin --by autopilot`, which pulls the base and begins
    rather than holding the batch; the loop after begin is stood in for."""
    import test_land_pr as lp

    fac = lp.factory
    monkeypatch.setenv("FAKE_GH_REMOTE", str(lp._bare(tmp_path)))
    in_process.in_process(monkeypatch, fac, lp.sdlc)
    root = lp._repo(tmp_path)
    tree = lp._ready(root, "aa")
    lp._behind_theirs(root, None)
    theirs = lp._git(lp._bare(tmp_path), "rev-parse", "main")
    monkeypatch.setattr(fac, "by_refusal", lambda root, by: None)
    ran: list[list[str]] = []

    def step(main, argv, cwd):
        ran.append(list(argv))
        if argv[0] == "land-check":
            code, out = lp._run(capsys, fac.landing.cmd_land_check, cwd, argv[1:])
        elif argv[:2] == ["train", "--begin"]:
            ids = argv[2 : argv.index("--by")]
            code, out = lp._run(capsys, fac.train.cmd_train, cwd, begin=ids, by="autopilot")
        else:
            code, out = 0, {"landed": [tree.name]}
        return {"argv": list(argv), "code": code, "out": out, "said": ""}

    monkeypatch.setattr(fac.autopilot, "run_step", step)
    state = {"changes": {tree.name: {"worktree": str(tree)}}}
    got = fac.autopilot.land_batch(root, state, [tree.name])
    assert not got["held"], (got["held"], ran)
    begun = ["train", "--begin", "001", "--by", "autopilot", "--signals"]
    assert any(a[:6] == begun for a in ran), ran
    assert lp._git(root, "rev-parse", "main") == theirs
    assert fac.read_train(root)["base_tip"] == theirs


# ---------------------------------------------------------------- 729: budgets around a landing


def _costs(folder: Path, usd: float) -> None:
    (folder / "runs").mkdir(parents=True, exist_ok=True)
    row = json.dumps({"session": f"s-{folder.name}", "cost_usd": usd})
    (folder / "runs" / "costs.jsonl").write_text(row + "\n", encoding="utf-8", newline="\n")


def _landed_on_main(root: Path, name: str, usd: float) -> None:
    """Change `name`'s own commit on main holding its `runs/costs.jsonl`, then its `Close`, which
    removes the folder, as a landing leaves them."""
    folder = root / ".sdlc" / "work" / name
    _costs(folder, usd)
    _git(root, "add", "-A")
    _git(root, "commit", "-qm", f"{name}: built")
    _git(root, "rm", "-rq", f".sdlc/work/{name}")
    _git(root, "commit", "-qm", f"Close {name}")


def test_two_landed_changes_reach_the_cap(tmp_path, monkeypatch) -> None:
    """729 (2026-12-30-51): each change's cost is kept in the state as last read, and once it
    lands is read again from its own commit's `runs/costs.jsonl`, the higher figure kept; with
    both folders gone, two $15 changes reach a $20 cap, and the summary counts them."""
    root = _repo(tmp_path)
    gone = tmp_path / "gone"
    a, b = "001-aa", "002-bb"
    trees = {n: gone / n for n in (a, b)}
    for name, tree in trees.items():
        _costs(tree / ".sdlc" / "work" / name, 12.0)
    state = {"id": "20261230T010000Z", "started": ap._stamp(),
             "bounds": {"usd": 20.0, "hours": 4.0}, "calls": [],
             "config": {**ap.CONFIG, "debt_weights": dict(ap.DEBT_WEIGHTS),
                        "risk_weights": dict(ap.RISK_WEIGHTS)},
             "changes": {n: {"name": n, "worktree": str(t), "place": "ready"}
                         for n, t in trees.items()}}  # fmt: skip
    ap.keep_costs(state)
    assert [m.get("usd") for m in state["changes"].values()] == [12.0, 12.0]
    for name in (a, b):
        _landed_on_main(root, name, 15.0)
    monkeypatch.setattr(ap, "pushed", lambda main, name: False)
    ap.apply_landing(root, state, {"held": {}, "landed": [a, b], "kinds": {}})
    shutil.rmtree(gone)
    assert [m["usd"] for m in state["changes"].values()] == [15.0, 15.0]
    assert ap.run_usd(root, state) == 30.0
    assert any("its cap $20.0" in w for w in ap.hard_stops(root, state))
    assert ap.summary(root, state)["usd"] == 30.0
    # A run whose state was written before 729 keeps no figure: a folder gone counts nothing.
    old = {**state, "changes": {n: {k: v for k, v in m.items() if k != "usd"}
                                for n, m in state["changes"].items()}}  # fmt: skip
    assert ap.run_usd(root, old) == 0.0


def test_a_landed_change_keeps_its_higher_figure(tmp_path, monkeypatch) -> None:
    """729: a commit's figure lower than the one last read never lowers it."""
    root = _repo(tmp_path)
    name = "001-aa"
    _landed_on_main(root, name, 3.0)
    state = {"changes": {name: {"name": name, "worktree": str(tmp_path / "gone"), "usd": 9.0,
                                "place": "ready"}}}  # fmt: skip
    monkeypatch.setattr(ap, "pushed", lambda main, n: False)
    ap.apply_landing(root, state, {"held": {}, "landed": [name], "kinds": {}})
    assert state["changes"][name]["usd"] == 9.0


def _stalled_train(steps: Steps, told: threading.Event, trigger) -> None:
    """`train --run` stands still until the loop sends `train --cancel`, after `trigger` runs;
    then it reports the cancel's stop."""

    def train(argv, cwd):
        if argv[1] == "--run":
            trigger(cwd)
            assert told.wait(10), "the loop never cancelled the train"
        if argv[1] == "--cancel":
            told.set()

    steps.hooks["train"] = train
    real_reply = steps.reply

    def reply(argv, cwd):
        if argv[:2] == ["train", "--run"]:
            stopped = {"next": "cancel", "reason": "cancelled by train --cancel"}
            return {"landed": [], "ejected": [], "stopped": stopped}
        return real_reply(argv, cwd)

    steps.reply = reply


@pytest.mark.parametrize("cause", ["usd", "hours", "cancel"])
def test_a_budget_or_cancel_reached_mid_train_stops_it_once(
    tmp_path, capsys, monkeypatch, cause
) -> None:
    """729 (2026-12-30-52): while only the train runs, the loop wakes every `PARK_SLICE` and
    reads the cancel file and the budgets: the dollar cap, the hours or a cancel reached mid-train
    sends one `train --cancel`; the run's reason is the real one, and a budget's stop is no
    cancel: each unlanded change names the budget."""
    monkeypatch.setattr(ap, "PARK_SLICE", 0.05)
    root = _repo(tmp_path)
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    steps.items = SEEDS[:1]
    told = threading.Event()
    later = {"s": 0.0}
    real_now = ap._now
    monkeypatch.setattr(ap, "_now", lambda: real_now() + timedelta(seconds=later["s"]))

    def trigger(cwd):
        if cause == "usd":
            name = steps.batch[0]
            tree = root / ".claude" / "worktrees" / name
            _costs(tree / ".sdlc" / "work" / name, 80.0)
        elif cause == "hours":
            later["s"] = 5 * 3600
        else:
            (_common(root) / ap.AUTOPILOT_CANCEL).write_text("cancel\n", encoding="utf-8")

    _stalled_train(steps, told, trigger)
    _begin(root, capsys)
    code, out = _loop(root, capsys)
    assert code == 0, out
    assert len(steps.ran("train", "--cancel")) == 1, steps.log
    want = {"usd": "the run cost $80", "hours": "hours are spent", "cancel": "cancelled"}[cause]
    assert want in out["reason"], out
    name, mine, _ = _only(root)
    assert mine["place"] == "held" and not out["landed"], mine
    state = ap.read_state(root)
    if cause != "cancel":
        assert state["cancel"] is False
        assert want in mine["why"], mine


def test_a_cancelled_train_with_a_proposal_is_left_under_way(tmp_path, monkeypatch) -> None:
    """729: where a change is already proposed, a train the loop cancelled is left under way, its
    changes `proposed`, never stopped with `train --stop`."""
    a, b = "001-aa", "002-bb"
    pr = {"change": a, "number": 7, "url": "https://github.com/o/r/pull/7"}
    out = {"landed": [], "proposed": [pr],
           "stopped": {"next": "cancel", "reason": "cancelled by train --cancel"}}  # fmt: skip
    ran: list[list[str]] = []

    def step(main, argv, cwd):
        ran.append(list(argv))
        return {"argv": list(argv), "code": 0, "out": out, "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    got = ap.train_ran(tmp_path, [a, b])
    assert ["train", "--stop"] not in ran and not got["held"], (ran, got)
    assert got["proposed"] == {a: {"number": 7, "url": pr["url"]}, b: {}}, got
    assert not got["cancelled"], got


def test_a_spent_budget_never_reads_the_proposed_train_again(tmp_path, monkeypatch) -> None:
    """729: once a budget is spent, the loop doesn't run the train left waiting again."""
    a = "001-aa"
    state = {"id": "r1", "started": ap._stamp(), "planned_out": "spent",
             "changes": {a: {"place": "proposed", "worktree": str(tmp_path)}},
             "config": {**ap.CONFIG, "land_batch": 1}}  # fmt: skip
    monkeypatch.setattr(ap, "spent", lambda main, state: ["the run cost $30, its cap $20"])
    monkeypatch.setattr(ap, "hard_stops", lambda main, state: ["the run cost $30, its cap $20"])
    assert "train" not in dict(ap.starts(tmp_path, state, {}, []))


def _a_train(root: Path, by: str, order: list[str]) -> None:
    factory.train.write_train(root, {"base": "main", "by": by, "order": order,
                                     "changes": {n: {} for n in order}})  # fmt: skip


def _ready_state(tmp_path: Path, names: list[str]) -> dict:
    return {"id": "r1", "started": ap._stamp(), "planned_out": "the plan is spent",
            "bounds": {"usd": 50.0, "hours": 4.0}, "calls": [], "waves": [],
            "changes": {n: {"name": n, "place": "ready", "worktree": str(tmp_path / n)}
                        for n in names},
            "config": {**ap.CONFIG, "land_batch": 3, "debt_weights": dict(ap.DEBT_WEIGHTS),
                       "risk_weights": dict(ap.RISK_WEIGHTS)}}  # fmt: skip


def _resumed(tmp_path: Path, monkeypatch, check: dict) -> tuple[list[list[str]], dict, dict]:
    """The run's own train over 001 (landed before the crash) and 002 (live), resumed with
    `check` as `land-check`'s reply: the commands run, the landing got and the state."""
    root = _repo(tmp_path)
    a, b = "001-aa", "002-bb"
    _a_train(root, "autopilot", [a, b])
    state = _ready_state(tmp_path, [a, b])
    monkeypatch.setattr(factory.landing, "accept_due", lambda tree, folder, checks: True)
    monkeypatch.setattr(factory.train, "train_live", lambda train: [b])
    ran: list[list[str]] = []

    def step(main, argv, cwd):
        ran.append(list(argv))
        out = {"landed": [a, b]} if argv[:2] == ["train", "--run"] else {"verdict": "PASS"}
        out = check if argv[0] == "land-check" else out
        return {"argv": list(argv), "code": 0, "out": out, "said": ""}

    monkeypatch.setattr(ap, "run_step", step)
    found = dict(ap.starts(root, state, {}, []))
    return ran, found["train"](), state


def test_the_runs_own_train_still_there_is_run_again(tmp_path, monkeypatch) -> None:
    """729 (2026-12-30-53, D3): a train begun by autopilot of this run's own changes, with no loop
    running, is run again: `land-check` on its live changes first, its signal kinds kept for
    change risk, then the checks still due, then `train --run`, never `--begin`."""
    pairs = [{"change": "002-bb", "signals": ["it is big"], "signal_kinds": ["size"]}]
    ran, got, _ = _resumed(tmp_path, monkeypatch, {"batch": pairs, "excluded": []})
    assert ran == [["land-check", "002"], ["accept", "002"], ["train", "--run"]], ran
    assert got["landed"] == ["001-aa", "002-bb"] and not got["held"], got
    assert got["kinds"]["002-bb"] == [("size", "it is big")], got


@pytest.mark.parametrize("why", ["person", "excluded", "absent"])
def test_a_resumed_train_land_check_would_hold_is_stopped(tmp_path, monkeypatch, why) -> None:
    """729 D3: where `land-check` would now hold a change in the resumed train (a person's step
    here, or one it excludes or no longer lists), the loop sends `train --stop`, so the changes
    go back, and holds that change in `land-check`'s words; nothing runs or lands."""
    entry = {"change": "002-bb", "signals": ["R4: run it"], "signal_kinds": ["person"]}
    check = {
        "person": {"batch": [entry], "excluded": []},
        "excluded": {"batch": [], "excluded": [{"change": "002-bb", "excluded": ["no decision"]}]},
        "absent": {"batch": [], "excluded": []},
    }[why]
    ran, got, _ = _resumed(tmp_path, monkeypatch, check)
    assert ran == [["land-check", "002"], ["train", "--stop"]], ran
    said = {"person": "a person's step is in it", "excluded": "land-check excludes it: no decision",
            "absent": "land-check no longer lists it"}[why]  # fmt: skip
    assert said in got["held"]["002-bb"] and not got["landed"], got


@pytest.mark.parametrize("by", ["autopilot", "person"])
def test_a_train_moving_holds_nothing_and_begins_nothing(tmp_path, monkeypatch, by) -> None:
    """729: a train under way with a loop running, the run's own or another's: nothing begins,
    the changes stay `ready`, and the run looks again later."""
    root = _repo(tmp_path)
    a = "001-aa"
    _a_train(root, by, [a] if by == "autopilot" else ["009-theirs"])
    monkeypatch.setattr(factory.train, "train_running", lambda main: True)
    state = _ready_state(tmp_path, [a])
    assert "train" not in dict(ap.starts(root, state, {}, []))
    assert state["changes"][a]["place"] == "ready"
    assert state["train_there"]["moving"] is True


def test_a_train_standing_still_ends_the_run_naming_it(tmp_path, capsys, monkeypatch) -> None:
    """729: another's train moving is waited out as a park is; once it stands still, with nothing
    else to do, the run ends naming it and `/sdlc-factory:land`, its changes left `ready`."""
    root = _repo(tmp_path)
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    steps.items = SEEDS[:1]
    _a_train(root, "person", ["009-theirs"])
    _begin(root, capsys)
    probes = iter([True, True])
    monkeypatch.setattr(factory.train, "train_running", lambda main: next(probes, False))
    paused: list[float] = []
    monkeypatch.setattr(ap, "_pause", lambda s: paused.append(s))
    code, out = _loop(root, capsys)
    assert code == 0, out
    assert "009-theirs" in out["reason"] and "/sdlc-factory:land" in out["reason"], out
    assert paused and not steps.ran("train") and not steps.ran("land-check"), steps.log
    name, mine, _ = _only(root)
    assert mine["place"] == "ready", mine


def test_a_change_landed_during_a_crash_counts_as_landed(tmp_path, monkeypatch) -> None:
    """729: a `ready` change whose `Close` commit is on the base branch is placed `landed` before
    any landing, and no train begins for it."""
    root = _repo(tmp_path)
    a = "001-aa"
    _landed_on_main(root, a, 4.0)
    monkeypatch.setattr(ap, "pushed", lambda main, name: False)
    state = _ready_state(tmp_path, [a])
    assert "train" not in dict(ap.starts(root, state, {}, []))
    assert state["changes"][a]["place"] == "landed" and state["changes"][a]["usd"] == 4.0


def test_cancel_ends_a_crashed_run_and_begin_then_works(tmp_path, capsys, monkeypatch) -> None:
    """729 (2026-12-30-54): with no loop holding the lock and a run with no end, `--cancel` ends
    it as cancelled, with its summary, naming the train it left and the two ways on; `--begin`
    then works. With no unfinished run it refuses as before."""
    root = _repo(tmp_path)
    Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    _begin(root, capsys)
    _a_train(root, "autopilot", ["001-aa"])
    code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
    assert code == 0 and out["state"] == "ended", out
    assert out["reason"].startswith("cancelled"), out
    assert (root / out["summary"]).is_file()
    said = json.dumps(out["train"])
    assert "001-aa" in said and "/sdlc-factory:land" in said and "train --stop" in said, out
    assert factory.read_train(root) is not None, "the train is left as it was"
    assert ap.read_state(root)["ended"]["reason"].startswith("cancelled")
    # D5: an ended run is never run again, so the train it left is never taken as its own.
    code, out = _loop(root, capsys)
    assert code == 1 and "--begin" in out["refusals"][0], out
    assert factory.read_train(root) is not None
    _begin(root, capsys)
    ap.end_run(root, ap.read_state(root))
    capsys.readouterr()
    code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
    assert code == 1 and "no autopilot --run" in out["refusals"][0], out


def test_the_preview_warns_of_a_train_under_way(tmp_path, capsys, fake_sdlc, no_env) -> None:
    """729: `--preview` warns while a train is under way, for the person to finish first."""
    root = _change(tmp_path)
    _on_main(root, ENABLED)
    _a_train(root, "person", ["009-theirs"])
    code, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
    assert code == 0, out
    assert any("009-theirs" in w and "/sdlc-factory:land" in w for w in out["warnings"]), out


# ---------------------------------------------------------------- 755: a run resumed after a crash
#
# `autopilot --resume` carries on a run whose loop's process ended, or says in a line why not and
# exits 0; neither it nor `--run` starts a loop while a step the stopped loop started still works.
# The loop it starts is stood in for at `subprocess.Popen`, which passes every other call through.

import sys  # noqa: E402


class Started:
    """The stand-in for `subprocess.Popen`: each loop `--resume` starts, recorded and never run,
    and any other process (git's) started for real. `write` is put in the log the loop is given."""

    def __init__(self, monkeypatch, write: bytes = b"", fail: OSError | None = None) -> None:
        self.calls: list[tuple[list[str], dict]] = []
        self.write, self.fail = write, fail
        real = subprocess.Popen

        def popen(argv, *args, **kwargs):
            if list(argv)[2:] != ["autopilot", "--run"]:
                return real(argv, *args, **kwargs)
            if self.fail is not None:
                raise self.fail
            self.calls.append((list(argv), kwargs))
            if self.write:
                kwargs["stdout"].write(self.write)
            return self

        monkeypatch.setattr(subprocess, "Popen", popen)

    def wait(self, *args, **kwargs):
        raise AssertionError("--resume waited on the loop it started")

    communicate = poll = wait


def _a_run(root: Path, **over) -> dict:
    """A run's state with no end, as a crashed loop leaves it, over `_ready_state()`'s."""
    state = {**_ready_state(root.parent, []), "id": "20261231T020000Z", **over}
    ap.write_state(root, state)
    return state


def _resume(root: Path, capsys) -> tuple[int, dict]:
    return _run(capsys, ap.cmd_autopilot, root, "resume")


def test_resume_with_no_run_says_so_and_exits_0(tmp_path, capsys, monkeypatch, no_env) -> None:
    """R1: `--resume` is a mode of `autopilot`'s exclusive group; with no run state it says so in
    one line, starts nothing, writes nothing and exits 0, outside git too."""
    args = factory._parser("test", True).parse_args(["autopilot", "--resume"])
    assert args.mode == "resume"
    with pytest.raises(SystemExit):
        factory._parser("test", True).parse_args(["autopilot", "--resume", "--run"])
    root = _change(tmp_path)
    started = Started(monkeypatch)
    common = _common(root)
    before = sorted(p.name for p in common.iterdir())
    code, out = _resume(root, capsys)
    assert code == 0 and out == {"state": "none", "said": ap.RESUME_NONE}, out
    assert sorted(p.name for p in common.iterdir()) == before, "nothing written"
    assert not (root / factory.run_records.REPORTS).exists()
    (outside := tmp_path / "outside").mkdir()
    code, out = _resume(outside, capsys)
    assert code == 0 and out["state"] == "none", out
    assert not started.calls


def test_resume_never_reopens_an_ended_run(tmp_path, capsys, monkeypatch, no_env) -> None:
    """R2: a run that ended, a cancelled one included, is never resumed: `--resume` names its id
    and its end, leaves the state's bytes as they were, starts nothing and exits 0."""
    root = _repo(tmp_path)
    state = _a_run(root)
    capsys.readouterr()
    ap.end_stopped(root, state)
    capsys.readouterr()
    started = Started(monkeypatch)
    path = ap.state_path(root)
    before = path.read_bytes()
    code, out = _resume(root, capsys)
    assert code == 0 and out["state"] == "ended", out
    assert state["id"] in out["said"] and "cancelled by autopilot --cancel" in out["said"], out
    assert path.read_bytes() == before and not started.calls


def test_resume_beside_a_running_loop_starts_nothing(tmp_path, capsys, monkeypatch, no_env) -> None:
    """R3: while another holder has the run lock, `--resume` says a loop runs, starts nothing and
    exits 0."""
    root = _repo(tmp_path)
    _a_run(root)
    started = Started(monkeypatch)
    with ap.autopilot_lock(root) as held:
        assert held
        code, out = _resume(root, capsys)
    assert code == 0 and out == {"state": "running", "said": ap.RESUME_RUNNING}, out
    assert not started.calls


def test_no_loop_starts_while_a_step_of_the_stopped_one_still_works(
    tmp_path, capsys, monkeypatch, no_env
) -> None:
    """R4: a live busy lock on a change of the run that is neither landed nor held: `--run`
    refuses naming it and runs no step, `--resume` says so, starts nothing and exits 0. A held
    change's live lock, and a busy file no process holds, stop neither."""
    root = _change(tmp_path)
    mine = {"name": NAME, "place": "building", "worktree": str(root)}
    _a_run(root, changes={NAME: mine})
    started = Started(monkeypatch)
    loops: list[Path] = []
    monkeypatch.setattr(ap, "run_loop", lambda main: loops.append(main) or factory.emit({}))

    def step(main, argv, cwd):
        raise AssertionError(f"a step ran: {argv}")

    monkeypatch.setattr(ap, "run_step", step)
    with factory._busy(root, "008"):
        code, out = _loop(root, capsys)
        assert code == 1 and out["refusals"] == [f"{ap.STILL_WORKING}: {NAME}"], out
        code, out = _resume(root, capsys)
        assert code == 0 and out["state"] == "working" and out["working"] == [NAME], out
        assert NAME in out["said"], out
        assert not loops and not started.calls
        _a_run(root, changes={NAME: {**mine, "place": "held"}})
        code, out = _loop(root, capsys)
        assert code == 0 and len(loops) == 1, "a held change never blocks the run"
    _a_run(root, changes={NAME: mine})
    dead = _common(root) / factory.run_records.BUSY_NAME.format(NAME, "deadbeef0000")
    dead.write_text("4242", encoding="utf-8")
    code, out = _loop(root, capsys)
    assert code == 0 and len(loops) == 2, "a dead busy file stops no --run"
    code, out = _resume(root, capsys)
    assert code == 0 and out["state"] == "resumed" and len(started.calls) == 1, out
    assert dead.is_file(), "the probe removes nothing"


def test_resume_starts_the_loop_detached_and_returns(tmp_path, capsys, monkeypatch) -> None:
    """R5: `--resume` starts `factory.py autopilot --run` in the main checkout, from a worktree
    too, detached, stdin from the null device, its env without either loop's marker; it waits on
    nothing and says `resumed` with the run's id and the log's path. A start that fails exits 1."""
    root = _repo(tmp_path)
    state = _a_run(root)
    tree = tmp_path / "tree"
    _git(root, "worktree", "add", "-q", "-b", "other", str(tree))
    monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "a-lock")
    monkeypatch.setenv(factory.train.TRAIN_RUN_ENV, "a-train")
    started = Started(monkeypatch)
    code, out = _resume(tree, capsys)
    log = f".sdlc/reports/autopilot/{state['id']}/loop.log"
    assert code == 0 and out["state"] == "resumed", out
    assert out["id"] == state["id"] and out["log"] == log and log in out["said"], out
    ((argv, kwargs),) = started.calls
    assert argv == [sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", "--run"]
    assert Path(kwargs["cwd"]) == root
    assert kwargs["stdin"] == subprocess.DEVNULL and kwargs["stderr"] == subprocess.STDOUT
    for key, value in ap._detached().items():
        assert kwargs[key] == value, (key, kwargs)
    env = kwargs["env"]
    assert factory.AUTOPILOT_RUN_ENV not in env and factory.train.TRAIN_RUN_ENV not in env
    assert env.get("PATH") == os.environ["PATH"]
    assert kwargs["stdout"].closed, "its own handle let go"
    Started(monkeypatch, fail=OSError("no such interpreter"))
    code, out = _resume(root, capsys)
    assert code == 1 and "no such interpreter" in out["refusals"][0], out


@pytest.mark.portable
def test_the_detach_flags_by_platform(monkeypatch) -> None:
    """R5: a new session on POSIX; on Windows, off the parent's console in a group of its own and
    out of its parent's job (786), each constant read with `getattr`."""
    monkeypatch.setattr(ap.os, "name", "posix")
    assert ap._detached() == {"start_new_session": True}
    monkeypatch.setattr(ap.os, "name", "nt")
    monkeypatch.setattr(ap.subprocess, "DETACHED_PROCESS", 0x8, raising=False)
    monkeypatch.setattr(ap.subprocess, "CREATE_NEW_PROCESS_GROUP", 0x200, raising=False)
    monkeypatch.setattr(ap.subprocess, "CREATE_BREAKAWAY_FROM_JOB", 0x01000000, raising=False)
    assert ap._detached() == {"creationflags": 0x8 | 0x200 | 0x01000000}


def test_each_resume_appends_to_the_runs_loop_log(tmp_path, capsys, monkeypatch, no_env) -> None:
    """R6: each resume adds one stamped line to `loop.log` in the run's ignored folder, after
    what the loop before it wrote there, and the checkout stays clean."""
    root = _repo(tmp_path)
    state = _a_run(root)
    started = Started(monkeypatch, write=b"the first loop's output\n")
    for _ in range(2):
        code, out = _resume(root, capsys)
        assert code == 0 and out["state"] == "resumed", out
    assert len(started.calls) == 2
    text = (ap.run_path(root, state) / "loop.log").read_text(encoding="utf-8")
    lines = [x for x in text.splitlines() if x.endswith(" resumed by autopilot --resume")]
    assert len(lines) == 2, text
    assert all(re.fullmatch(r"- \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ resumed by autopilot --resume", x)
               for x in lines), lines  # fmt: skip
    assert text.index(lines[0]) < text.index("the first loop's output") < text.rindex(lines[1])
    assert _git(root, "status", "--porcelain") == ""


def test_resume_keeps_the_approved_bounds(tmp_path, capsys, monkeypatch) -> None:
    """R7: `--resume` never writes the run's state: what `--begin` fixed reaches the loop it
    starts as the last loop left it."""
    root = _repo(tmp_path)
    Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    _begin(root, capsys)
    monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV)
    path = ap.state_path(root)
    before = path.read_bytes()
    state = json.loads(before)
    assert {"started", "bounds", "config", "goal", "code"} <= set(state), sorted(state)
    started = Started(monkeypatch)
    code, out = _resume(root, capsys)
    assert code == 0 and out["state"] == "resumed" and len(started.calls) == 1, out
    assert path.read_bytes() == before


def test_a_cancel_waiting_when_a_loop_starts_ends_the_run(tmp_path, capsys, monkeypatch) -> None:
    """R8: a cancel file there as a loop starts ends the run cancelled, with its summary, before
    any step; every later `--resume` then says `ended`."""
    root = _repo(tmp_path)
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    _begin(root, capsys)
    cancel = _common(root) / ap.AUTOPILOT_CANCEL
    cancel.write_text("cancel\n", encoding="utf-8")
    code, out = _loop(root, capsys)
    assert code == 0 and out["reason"] == "cancelled by autopilot --cancel", out
    assert not steps.log, steps.log
    assert (root / out["summary"]).is_file()
    assert ap.read_state(root)["ended"]["reason"].startswith("cancelled")
    monkeypatch.delenv(factory.AUTOPILOT_RUN_ENV)
    started = Started(monkeypatch)
    code, out = _resume(root, capsys)
    assert code == 0 and out["state"] == "ended" and not started.calls, out


def test_begin_clears_a_cancel_left_from_before(tmp_path, capsys, monkeypatch) -> None:
    """R8: a cancel file left from before `--begin` never stops the new run's first step."""
    root = _repo(tmp_path)
    steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    steps.items = SEEDS[:1]
    cancel = _common(root) / ap.AUTOPILOT_CANCEL
    cancel.write_text("cancel\n", encoding="utf-8")
    _begin(root, capsys)
    assert not cancel.exists()
    code, out = _loop(root, capsys)
    assert code == 0 and not out["reason"].startswith("cancelled"), out
    assert steps.ran("agent", "--task", "wave"), steps.log


def test_begin_gives_the_command_a_timer_runs(tmp_path, capsys, monkeypatch) -> None:
    """R9: `--begin` prints the command a scheduled task runs, the folder it runs in, how often,
    and the prompt to paste, which holds the command."""
    root = _repo(tmp_path)
    Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
    out = _begin(root, capsys)
    resume = out["resume"]
    assert set(resume) == {"command", "folder", "every", "prompt"}, resume
    assert shlex.split(resume["command"]) == [
        "uv", "run", "--quiet", "--script", factory.FACTORY_SCRIPT.as_posix(), "autopilot",
        "--resume",
    ]  # fmt: skip
    assert resume["command"] in resume["prompt"] and resume["prompt"] != resume["command"]
    assert Path(resume["folder"]) == root and resume["every"] == "hour"


def test_no_skill_or_allow_rule_grants_resume() -> None:
    """R10: no skill's `allowed-tools`, the factory's and `sdlc`'s, names `autopilot --resume`,
    no bash block in a skill or its side files runs it, and no `ALLOW_RULES` entry names it."""
    import frontmatter as fm

    docs = [*(ROOT / "skills").glob("*/*.md"), *(ROOT / "plugins").glob("*/skills/*/*.md")]
    assert len(docs) > 20, docs
    wrong = []
    for path in docs:
        text = path.read_text(encoding="utf-8")
        tools = fm.loads(text).get("allowed-tools") if path.name == "SKILL.md" else None
        rules = tools if isinstance(tools, list) else str(tools or "").split(",")
        wrong += [f"{path}: {r}" for r in rules if "--resume" in str(r)]
        for block in re.findall(r"```(?:bash|sh)\n(.*?)```", text, re.S):
            if re.search(r"autopilot\s+--resume", block):
                wrong.append(f"{path}: a bash block runs it")
    wrong += [r for r in sdlc.ALLOW_RULES if "--resume" in r]
    assert not wrong, wrong


# ---------------------------------------------------------------- 786: a cancel always ends the run
#
# A `--cancel` that finds the run lock taken writes the cancel file, then tries the lock again for
# at most `CANCEL_WAIT` seconds, each pause through `_cancel_pause()`, which the tests stand in for.


def _held_by_probe(root: Path):
    """The run lock held as a momentary probe holds it, on a descriptor of its own: `let_go()`."""
    import contextlib

    stack = contextlib.ExitStack()
    assert stack.enter_context(ap.autopilot_lock(root)), "the probe takes the lock"
    return stack.close


def test_a_cancel_beside_a_momentary_holder_ends_the_run(
    tmp_path, capsys, monkeypatch, no_env
) -> None:
    """786: while a probe (`--resume`'s, `--run`'s) holds the lock for a moment, `--cancel` writes
    the file and tries again: once the probe lets go it ends the run as cancelled, never answering
    `cancelling` for a run no loop holds, and no cancel file is left behind."""
    root = _repo(tmp_path)
    _a_run(root)
    let_go = _held_by_probe(root)
    pauses: list[float] = []
    monkeypatch.setattr(ap, "_cancel_pause", lambda s: pauses.append(s) or let_go())
    cancel = _common(root) / ap.AUTOPILOT_CANCEL
    code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
    assert code == 0 and out["state"] == "ended", out
    assert out["reason"] == "cancelled by autopilot --cancel", out
    assert pauses and ap.read_state(root)["ended"]["reason"].startswith("cancelled")
    assert not cancel.exists()


def test_a_cancel_beside_a_running_loop_is_left_for_it(
    tmp_path, capsys, monkeypatch, no_env
) -> None:
    """786: while a loop holds the lock throughout, `--cancel` tries again for at most
    `CANCEL_WAIT` seconds, then answers `cancelling` and leaves the file for the loop, the run's
    state untouched."""
    root = _repo(tmp_path)
    _a_run(root)
    monkeypatch.setattr(ap, "CANCEL_WAIT", 0.3)
    pauses: list[float] = []
    monkeypatch.setattr(ap, "_cancel_pause", pauses.append)
    before = ap.state_path(root).read_bytes()
    with ap.autopilot_lock(root) as held:
        assert held
        code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
    assert code == 0 and out == {"state": "cancelling", "after": "the steps in flight"}, out
    assert pauses and sum(pauses) <= 0.3 + 1e-9, pauses
    assert (_common(root) / ap.AUTOPILOT_CANCEL).is_file()
    assert ap.state_path(root).read_bytes() == before


def test_a_cancel_finding_the_run_ended_meanwhile_says_so(
    tmp_path, capsys, monkeypatch, no_env
) -> None:
    """786: a loop that ends the run while `--cancel` tries the lock again: the cancel removes its
    file and says the run had ended, with its reason, ending nothing twice."""
    root = _repo(tmp_path)
    state = _a_run(root)
    let_go = _held_by_probe(root)
    cancel = _common(root) / ap.AUTOPILOT_CANCEL

    def loop_ends(seconds: float) -> None:
        ap.end_run(root, ap.state_copy(state))
        capsys.readouterr()  # the loop's own answer, not the cancel's
        cancel.write_text("cancel\n", encoding="utf-8")  # as a cancel the loop never read
        let_go()

    monkeypatch.setattr(ap, "_cancel_pause", loop_ends)
    code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
    ended = ap.read_state(root)["ended"]
    assert code == 0 and out["state"] == "ended" and out["id"] == state["id"], out
    assert out["reason"] == ended["reason"] and "had ended" in out["said"], out
    assert not ended["reason"].startswith("cancelled"), "the loop's end is kept"
    assert not cancel.exists()


def test_resume_and_run_end_a_run_whose_cancel_waits(tmp_path, capsys, monkeypatch, no_env) -> None:
    """786: a cancel file waiting for a run with no end: `--resume` and `--run` end it cancelled
    under the lock, even while a step the stopped loop started still works, and start no loop."""
    root = _change(tmp_path)
    mine = {"name": NAME, "place": "building", "worktree": str(root)}
    cancel = _common(root) / ap.AUTOPILOT_CANCEL
    started = Started(monkeypatch)
    loops: list[Path] = []
    monkeypatch.setattr(ap, "run_loop", lambda main: loops.append(main) or factory.emit({}))
    for mode in ("resume", "run"):
        _a_run(root, changes={NAME: mine})
        cancel.write_text("cancel\n", encoding="utf-8")
        with factory._busy(root, "008"):
            code, out = _run(capsys, ap.cmd_autopilot, root, mode)
        assert code == 0 and out["state"] == "ended", (mode, out)
        assert out["reason"] == "cancelled by autopilot --cancel", (mode, out)
        assert ap.read_state(root)["ended"]["reason"].startswith("cancelled"), mode
        assert mode == "run" or "has ended (cancelled" in out["said"], out
        assert not cancel.exists(), mode
    assert not loops and not started.calls


@pytest.mark.parametrize("mode", ["resume", "run"])
def test_resume_and_run_read_the_state_again_under_the_lock(
    tmp_path, capsys, monkeypatch, no_env, mode
) -> None:
    """786: a loop that ends the run between the first read and the lock: `--resume` says `ended`,
    never `resumed`, and `--run` refuses the ended run; neither starts a loop."""
    root = _repo(tmp_path)
    state = _a_run(root)
    started = Started(monkeypatch)
    loops: list[Path] = []
    monkeypatch.setattr(ap, "run_loop", lambda main: loops.append(main) or factory.emit({}))
    real = ap.autopilot_lock

    def ended_first(where):
        ap.end_run(root, ap.state_copy(state))
        capsys.readouterr()  # the loop's own answer
        return real(where)

    monkeypatch.setattr(ap, "autopilot_lock", ended_first)
    code, out = _run(capsys, ap.cmd_autopilot, root, mode)
    if mode == "resume":
        assert code == 0 and out["state"] == "ended" and out["id"] == state["id"], out
    else:
        assert code == 1 and out["refusals"] == [ap.ENDED_RUN], out
    assert not loops and not started.calls


def test_a_start_that_fails_is_said_in_the_loop_log(tmp_path, capsys, monkeypatch, no_env) -> None:
    """786: a loop that couldn't be started is said in `loop.log`, after the resume's line, with
    the error, as well as in the refusal."""
    root = _repo(tmp_path)
    state = _a_run(root)
    Started(monkeypatch, fail=OSError("no such interpreter"))
    code, out = _resume(root, capsys)
    assert code == 1 and "no such interpreter" in out["refusals"][0], out
    lines = (ap.run_path(root, state) / "loop.log").read_text(encoding="utf-8").splitlines()
    assert len(lines) == 2 and lines[0].endswith(" resumed by autopilot --resume"), lines
    assert re.fullmatch(r"- \d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ .+: no such interpreter", lines[-1])
    assert ap.START_FAILED.split("{")[0] in lines[-1], lines


def test_windows_breaks_away_from_the_job_or_says_it_may_not(
    tmp_path, capsys, monkeypatch, no_env
) -> None:
    """786: on Windows the loop is started with `CREATE_BREAKAWAY_FROM_JOB`; a start refused with
    it is tried once more without it, and `resumed`'s line adds that the loop may end with the
    task. Allowed, the line is as before. Windows' own flags are `_detached()`'s, stood in here:
    the run lock under `os.name` "nt" would want `msvcrt`."""
    root = _repo(tmp_path)
    state = _a_run(root)
    monkeypatch.setattr(ap.subprocess, "CREATE_BREAKAWAY_FROM_JOB", 0x01000000, raising=False)
    monkeypatch.setattr(ap, "_detached", lambda: {"creationflags": 0x8 | 0x200 | 0x01000000})
    tries: list[int] = []
    real = subprocess.Popen

    def popen(argv, *args, refuse: bool, **kwargs):
        if list(argv)[2:] != ["autopilot", "--run"]:
            return real(argv, *args, **kwargs)
        tries.append(kwargs["creationflags"])
        if refuse and kwargs["creationflags"] & 0x01000000:
            raise PermissionError(5, "Access is denied")
        return object()

    for refuse in (False, True):
        tries.clear()
        monkeypatch.setattr(
            ap.subprocess, "Popen", lambda *a, r=refuse, **k: popen(*a, refuse=r, **k)
        )
        code, out = _resume(root, capsys)
        assert code == 0 and out["state"] == "resumed", out
        if refuse:
            assert tries == [0x8 | 0x200 | 0x01000000, 0x8 | 0x200], tries
            assert out["said"].startswith(
                RESUMED_ := ap.RESUMED.format(id=state["id"], log=out["log"])
            )
            assert ap.MAY_END_WITH_TASK in out["said"] and out["said"] != RESUMED_, out
        else:
            assert tries == [0x8 | 0x200 | 0x01000000], tries
            assert out["said"] == ap.RESUMED.format(id=state["id"], log=out["log"]), out


@pytest.mark.portable
def test_the_detached_start_runs_a_real_child(tmp_path) -> None:
    """786: `_start_detached()` starts a real process with this platform's flags, the Windows
    fallback included where the job refuses a breakaway, and hands it back unwaited."""
    out = tmp_path / "out.log"
    with out.open("ab") as f:
        proc, alone = ap._start_detached(
            [sys.executable, "-c", "print('child ran')"], tmp_path, f, dict(os.environ)
        )
    assert proc.wait(60) == 0
    assert "child ran" in out.read_text(encoding="utf-8")
    assert alone is True or os.name == "nt", "only Windows can be refused its breakaway"


def test_a_cancel_a_loop_read_meanwhile_says_the_run_is_cancelled(
    tmp_path, capsys, monkeypatch, no_env
) -> None:
    """786: a loop (one parked, or one a `--resume` started) that reads the cancel file and ends the
    run cancelled while `--cancel` tries the lock again: the cancel says the run is cancelled,
    never `nothing cancelled`."""
    root = _repo(tmp_path)
    state = _a_run(root)
    let_go = _held_by_probe(root)

    def loop_reads_it(seconds: float) -> None:
        ap.end_run(root, {**ap.state_copy(state), "cancel": True})
        capsys.readouterr()  # the loop's own answer, not the cancel's
        let_go()

    monkeypatch.setattr(ap, "_cancel_pause", loop_reads_it)
    code, out = _run(capsys, ap.cmd_autopilot, root, "cancel")
    assert code == 0 and out["state"] == "ended", out
    assert out["reason"] == "cancelled by autopilot --cancel", out
    assert out["said"] == ap.CANCEL_DONE.format(id=state["id"]), out
    assert "nothing cancelled" not in out["said"], out
