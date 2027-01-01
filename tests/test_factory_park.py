"""A change parked on a host resource (222): a host's check answers busy with `[park] exit`, the
gate parks the change in `runs/parked.md` with a deadline the host can't move, `verdicts` reads
the park against an injected clock, and every waiting state has a bound.

`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo on
a change branch with its folder, so nothing here runs an agent.
"""

from __future__ import annotations

import ast
import json
import re
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest
from factory_helpers import (
    NAME,
    ROOT,
    _build_report,
    _change,
    _gate_config,
    _git,
    _on_main,
    _run,
    factory,
)

T0 = datetime(2026, 11, 21, 15, 0, 0, tzinfo=UTC)
BUSY = 'printf "SDLC-BUSY-RESOURCE: staging db\\nSDLC-BUSY-HOLDER: 219-other\\n"; exit 75'
PARK = "[park]\nexit = 75\n"


@pytest.fixture(autouse=True)
def _one_slot(monkeypatch) -> None:
    """A pool of one slot unless a test sets `[machine] slots` (355): every gate here weighs 1, as
    before the machine's budget, whatever this machine's cores."""
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 1)


def _stamp(when: datetime) -> str:
    return when.strftime("%Y-%m-%dT%H:%M:%SZ")


def _at(monkeypatch, when: datetime) -> None:
    monkeypatch.setattr(factory, "_clock", lambda: when)


def _parked(root: Path) -> Path:
    return root / ".sdlc" / "work" / NAME / factory.run_records.PARKED


def _gate_file(root: Path, n: int = 1) -> Path:
    return root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.gate.md"


def _busy_change(tmp_path: Path, command: str = BUSY, park: str = PARK) -> Path:
    root = _change(tmp_path)
    _gate_config(root, command)
    if park:
        _on_main(root, park)
    _build_report(root, 1)
    return root


def _gate(root, capsys) -> tuple[int, dict]:
    return _run(capsys, factory.cmd_gate, root, "008")


def _verdicts(root, capsys, now: datetime, head=None, record=False) -> dict:
    return _run(capsys, factory.cmd_verdicts, root, "008", head, record, now)[1]


# ---------------------------------------------------------------- the signal (R1, R3)


def test_a_busy_code_without_park_exit_is_a_red_gate(tmp_path, capsys) -> None:
    """R1: with no `[park]` on the base branch, exit 75 is a red gate like any other."""
    root = _busy_change(tmp_path, park="")
    code, out = _gate(root, capsys)
    assert code == 1 and out["verdict"] == "FAIL" and out["exit"] == "75", out
    assert _gate_file(root).read_text(encoding="utf-8").startswith("GATE: FAIL\n")
    assert not _parked(root).exists()


def test_a_busy_code_in_the_checkouts_own_factory_toml_is_not_read(tmp_path, capsys) -> None:
    """R1: `[park]` is the base branch's alone, and the checkout's own copy is warned about."""
    root = _busy_change(tmp_path, park="")
    (root / ".sdlc" / "factory.toml").write_text(PARK, encoding="utf-8")
    cfg, warnings = factory.load_config(root)
    assert cfg["park"]["exit"] is None
    assert any("park is read from the base branch" in w for w in warnings), warnings
    assert _gate(root, capsys)[1]["verdict"] == "FAIL"


def test_busy_of_is_none_unless_the_exit_is_the_configured_one() -> None:
    cfg = {"park": {"exit": 75, "deadline": 60, "retry": 5}}
    assert factory.parking.busy_of(1, "SDLC-BUSY-RESOURCE: x\n", cfg) is None
    assert factory.parking.busy_of(75, "", {"park": {"exit": None}}) is None
    assert factory.parking.busy_of(75, "", cfg) == {"resource": "unknown", "holder": "unknown",
                                           "until": None}  # fmt: skip


def test_busy_payload_is_read_defused_and_cut(tmp_path) -> None:
    """R3: the last line of each counts, each made to one line, marked (a home path, a term), and
    cut to 200 characters."""
    root = _change(tmp_path)
    main = Path(_git(root, "rev-parse", "--show-toplevel"))
    (main / ".sdlc" / "terms.local").write_text("secret-project\n", encoding="utf-8")
    home = Path.home()
    output = (
        "SDLC-BUSY-RESOURCE: first\n"
        f"SDLC-BUSY-RESOURCE:   db at {home}/stuff for secret-project  \r\n"
        f"SDLC-BUSY-HOLDER: {'h' * 300}\n"
        "noise SDLC-BUSY-UNTIL: not at a line start\n"
        "SDLC-BUSY-UNTIL: 10\n"
    )
    cfg = {"park": {"exit": 75, "deadline": 60, "retry": 5}}
    busy = factory.parking.busy_of(75, output, cfg, root)
    assert busy["resource"] == "db at <home>/stuff for <term>", busy
    assert busy["holder"] == "h" * 200
    assert busy["until"] == "10"


def test_busy_payload_hides_what_the_repo_never_commits(tmp_path) -> None:
    """839: what is held, by whom and until when keep no credential and no match of the base
    branch's `[evidence] redact`, so the park record a busy gate leaves holds neither."""
    from factory_helpers import HOST_PATTERN, TOKEN

    root = _change(tmp_path)
    _on_main(root, f"[evidence]\nredact = ['{HOST_PATTERN}']\n")
    output = (
        "SDLC-BUSY-RESOURCE: db widget-42\n"
        f"SDLC-BUSY-HOLDER: GH_TOKEN={TOKEN}\n"
        "SDLC-BUSY-UNTIL: widget-7\n"
    )
    cfg = {"park": {"exit": 75, "deadline": 60, "retry": 5}}
    busy = factory.parking.busy_of(75, output, cfg, root)
    red = factory.run_records.REDACTED
    assert busy == {"resource": f"db {red}", "holder": f"GH_TOKEN={red}", "until": red}, busy


def test_park_config_out_of_range_warns(tmp_path) -> None:
    """R4: `deadline` 1–1440 minutes, else 60 with a warning; `retry` likewise, else 5."""
    root = _change(tmp_path)
    _on_main(root, "[park]\nexit = 75\ndeadline = 2000\nretry = 0\nbogus = 1\n")
    cfg, warnings = factory.load_config(root)
    assert cfg["park"] == {"exit": 75, "deadline": 60, "retry": 5}
    assert sum("park." in w for w in warnings) == 3, warnings


@pytest.mark.parametrize("code", [0, 1])
def test_park_exit_of_0_or_1_is_refused(tmp_path, code) -> None:
    """229: exit 0 is a pass and 1 every ordinary red check, so neither may mean busy: each warns,
    naming 75, and nothing parks."""
    root = _change(tmp_path)
    _on_main(root, f"[park]\nexit = {code}\n")
    cfg, warnings = factory.load_config(root)
    assert cfg["park"]["exit"] is None
    assert any("park.exit" in w and "2 to 255" in w and "75" in w for w in warnings), warnings


def test_busy_payload_drops_control_characters() -> None:
    """229: a busy line is a host command's output, shown in a terminal: C0 and C1 control
    characters (ESC, BEL, DEL, CSI) are dropped before it is stored or shown."""
    cfg = {"park": {"exit": 75, "deadline": 60, "retry": 5}}
    output = (
        "SDLC-BUSY-RESOURCE: \x1b[31mstaging\x1b[0m db\x07\nSDLC-BUSY-HOLDER: a\x7fb\x9bc\x00d\tz\n"
    )
    busy = factory.parking.busy_of(75, output, cfg)
    assert busy["resource"] == "[31mstaging[0m db", busy
    assert busy["holder"] == "abcd z", busy


# ---------------------------------------------------------------- the record (R2, R4, R5)


def test_a_busy_gate_parks_and_records_no_attempt(tmp_path, capsys, monkeypatch) -> None:
    """R2: no attempt, a vouched `runs/parked.md` with every field, `BUSY` and exit 1."""
    root = _busy_change(tmp_path)
    _at(monkeypatch, T0)
    code, out = _gate(root, capsys)
    assert code == 1 and out["verdict"] == "BUSY", out
    assert out["parked"]["resource"] == "staging db" and out["parked"]["holder"] == "219-other"
    assert not _gate_file(root).exists(), "a busy run is no attempt"
    text = _parked(root).read_text(encoding="utf-8")
    for key in ("PARKED: gate", "ROUND: 1", "RESOURCE: staging db", "HOLDER: 219-other",
                f"SINCE: {_stamp(T0)}", f"RETRY: {_stamp(T0 + timedelta(minutes=5))}",
                f"DEADLINE: {_stamp(T0 + timedelta(minutes=60))}", "ATTEMPTS: 1"):  # fmt: skip
        assert key in text.splitlines(), (key, text)
    folder = root / ".sdlc" / "work" / NAME
    assert factory.vouched(root, folder, _parked(root))
    assert factory.run_records.read_park(text)["attempts"] == 1


def test_a_busy_answer_that_changed_the_tree_is_a_failed_attempt(tmp_path, capsys, monkeypatch):
    """R2: a busy answer parks only a check that left the tree as it found it. One that edited
    the change and exited with the park code is a FAIL attempt naming what it changed, and
    parks nothing, so the next attempt's snapshot can't take the edit in unseen."""
    root = _busy_change(tmp_path, f"printf more >> README.md; {BUSY}")
    _at(monkeypatch, T0)
    code, out = _gate(root, capsys)
    assert code == 1 and out["verdict"] == "FAIL", out
    assert out["exit"] == "75" and out["tree"] == "changed: README.md", out
    text = _gate_file(root).read_text(encoding="utf-8")
    assert text.startswith("GATE: FAIL\n") and "Tree: changed: README.md" in text, text
    assert not _parked(root).exists(), "a run that changed the tree parks nothing"


def test_a_repark_keeps_its_deadline(tmp_path, capsys, monkeypatch) -> None:
    """R4: a second busy attempt keeps SINCE and DEADLINE, counts the attempt, and an UNTIL past
    the deadline is cut to it; an UNTIL in the past is never less than a minute away."""
    late = _stamp(T0 + timedelta(hours=5))
    root = _busy_change(tmp_path, BUSY.replace("; exit", f"; echo SDLC-BUSY-UNTIL: {late}; exit"))
    _at(monkeypatch, T0)
    _gate(root, capsys)
    first = factory.run_records.read_park(_parked(root).read_text(encoding="utf-8"))
    assert first["retry"] == first["deadline"] == _stamp(T0 + timedelta(minutes=60))
    _at(monkeypatch, T0 + timedelta(minutes=20))
    _gate(root, capsys)
    second = factory.run_records.read_park(_parked(root).read_text(encoding="utf-8"))
    assert (second["since"], second["deadline"]) == (first["since"], first["deadline"])
    assert second["attempts"] == 2 and second["retry"] == second["deadline"]
    fields, _ = factory.parking.park_fields(
        second, {"resource": "x", "holder": "y", "until": _stamp(T0)},
        {"park": {"exit": 75, "deadline": 60, "retry": 5}}, T0 + timedelta(minutes=30), "gate", 1,
    )  # fmt: skip
    assert fields["retry"] == _stamp(T0 + timedelta(minutes=31))


def test_an_until_that_wont_parse_is_noted(tmp_path, capsys, monkeypatch) -> None:
    """R3: an UNTIL that won't parse is ignored, and the record says so in a `- NOTE:` line; one
    in whole minutes is that many minutes from now."""
    root = _busy_change(tmp_path, BUSY.replace("; exit", "; echo SDLC-BUSY-UNTIL: soon; exit"))
    _at(monkeypatch, T0)
    _gate(root, capsys)
    park = factory.run_records.read_park(_parked(root).read_text(encoding="utf-8"))
    assert park["retry"] == _stamp(T0 + timedelta(minutes=5))
    assert any("soon" in n for n in park["notes"]), park
    fields, notes = factory.parking.park_fields(
        None, {"resource": "x", "holder": "y", "until": "12"},
        {"park": {"exit": 75, "deadline": 60, "retry": 5}}, T0, "gate", 1,
    )  # fmt: skip
    assert fields["retry"] == _stamp(T0 + timedelta(minutes=12)) and not notes


def test_a_run_that_isnt_busy_ends_the_park(tmp_path, capsys, monkeypatch) -> None:
    """R5: a green or a red attempt removes the park after writing its attempt."""
    for verdict, command in (("PASS", "true"), ("FAIL", "exit 3")):
        root = _busy_change(tmp_path / verdict)
        _at(monkeypatch, T0)
        _gate(root, capsys)
        assert _parked(root).exists()
        _gate_config(root, command)
        code, out = _gate(root, capsys)
        assert out["verdict"] == verdict, out
        assert _gate_file(root).is_file() and not _parked(root).exists(), verdict


# ---------------------------------------------------------------- the reading (R6–R9)


def test_verdicts_parks_then_retries_then_stops(tmp_path, capsys, monkeypatch) -> None:
    """R6: before RETRY `parked`, from RETRY `gate`, at DEADLINE a stop whose way is `parked`."""
    root = _busy_change(tmp_path)
    _at(monkeypatch, T0)
    _gate(root, capsys)
    out = _verdicts(root, capsys, T0 + timedelta(minutes=1))
    assert (out["next"], out["round"]) == ("parked", 1), out
    assert out["parked"]["resource"] == "staging db" and out["parked"]["attempts"] == 1
    assert set(out["parked"]) >= {"resource", "holder", "since", "retry", "deadline", "attempts"}
    out = _verdicts(root, capsys, T0 + timedelta(minutes=5))
    assert (out["next"], out["round"]) == ("gate", 1), out
    out = _verdicts(root, capsys, T0 + timedelta(minutes=60))
    assert (out["next"], out["way"]) == ("stop", "parked"), out
    assert any("219-other" in p and "staging db" in p for p in out["problems"]), out


def test_verdicts_reads_only_files_and_its_clock(tmp_path, capsys, monkeypatch) -> None:
    """R7: the same files and the same `now` give the same reading, whatever the real clock."""
    root = _busy_change(tmp_path)
    _at(monkeypatch, T0)
    _gate(root, capsys)
    first = _verdicts(root, capsys, T0 + timedelta(minutes=2))
    _at(monkeypatch, T0 + timedelta(days=3))
    assert _verdicts(root, capsys, T0 + timedelta(minutes=2)) == first
    assert _verdicts(root, capsys, T0 + timedelta(minutes=2))["next"] == "parked"


def test_a_forged_park_never_waits(tmp_path, capsys, monkeypatch) -> None:
    """R8: a hand-written record with a far deadline is a stop to rerun, never a wait; a vouched
    record's deadline is capped by the base branch's `[park] deadline`."""
    root = _busy_change(tmp_path)
    _at(monkeypatch, T0)
    _gate(root, capsys)
    path = _parked(root)
    text = path.read_text(encoding="utf-8")
    far = _stamp(T0 + timedelta(days=30))
    path.write_text(re.sub(r"DEADLINE: .*", f"DEADLINE: {far}", text), encoding="utf-8")
    out = _verdicts(root, capsys, T0 + timedelta(minutes=1))
    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    path.write_text("PARKED: gate\nnonsense\n", encoding="utf-8")
    assert _verdicts(root, capsys, T0 + timedelta(minutes=1))["way"] == "rerun"
    # A vouched record whose deadline runs past the cap is read at the cap.
    path.unlink()
    _on_main(root, PARK + "deadline = 10\n")
    _at(monkeypatch, T0)
    _gate(root, capsys)
    _on_main(root, PARK + "deadline = 3\n")
    out = _verdicts(root, capsys, T0 + timedelta(minutes=4))
    assert (out["next"], out["way"]) == ("stop", "parked"), out


def test_a_stale_park_is_passed_over_and_removed(tmp_path, capsys, monkeypatch) -> None:
    """R8: a record for another round is stale: `verdicts` passes over it, `--record` removes it."""
    root = _busy_change(tmp_path)
    _at(monkeypatch, T0)
    _gate(root, capsys)
    path = _parked(root)
    folder = root / ".sdlc" / "work" / NAME
    stale = path.read_text(encoding="utf-8").replace("ROUND: 1", "ROUND: 7")
    factory._vouch(root, folder, path, stale)
    path.write_text(stale, encoding="utf-8")
    out = _verdicts(root, capsys, T0 + timedelta(minutes=1))
    assert out["next"] == "gate" and out["parked"] is None, out
    head = _git(root, "rev-parse", "--short", "HEAD")
    _verdicts(root, capsys, T0 + timedelta(minutes=1), head=head, record=True)
    assert not path.exists()


def test_a_stop_at_the_deadline_reads_back_as_parked(tmp_path, capsys, monkeypatch) -> None:
    """R9: `--record` writes `STEP: parked` while parked, and at the deadline `STOPPED: parked`
    naming the resource and holder, which the core's reader reads back with its way."""
    root = _busy_change(tmp_path)
    _at(monkeypatch, T0)
    _gate(root, capsys)
    folder = root / ".sdlc" / "work" / NAME
    head = _git(root, "rev-parse", "--short", "HEAD")
    _verdicts(root, capsys, T0 + timedelta(minutes=1), head=head, record=True)
    step = factory.run_records.read_step(
        (folder / factory.run_records.STEP).read_text(encoding="utf-8")
    )
    assert step["step"] == "parked"
    _verdicts(root, capsys, T0 + timedelta(minutes=61), head=head, record=True)
    text = (folder / factory.run_records.STOPPED).read_text(encoding="utf-8")
    assert text.startswith("STOPPED: parked\n")
    assert "NEXT: free staging db (held by 219-other), then /sdlc-factory:build 008" in text
    records = run_records()
    stop = records.read_stop(folder)
    assert stop["way"] == "parked" and "219-other" in stop["next"], stop


def run_records():
    from factory_helpers import _load

    return _load("run_records_for_park", ROOT / "scripts" / "run_records.py")


# ---------------------------------------------------------------- the transition table (R17)


def _assigned_steps(tree: ast.AST) -> set[str]:
    """Every value `run_state.py` assigns to `out["next"]`, alone or in a tuple assignment."""
    found = set()
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign):
            continue
        for target in node.targets:
            pairs = []
            if isinstance(target, ast.Tuple) and isinstance(node.value, ast.Tuple):
                pairs = list(zip(target.elts, node.value.elts, strict=False))
            else:
                pairs = [(target, node.value)]
            for t, v in pairs:
                is_next = (
                    isinstance(t, ast.Subscript)
                    and isinstance(t.slice, ast.Constant)
                    and t.slice.value == "next"
                )
                if is_next and isinstance(v, ast.Constant):
                    found.add(v.value)
    return found


def test_every_step_has_a_row_and_a_bound() -> None:
    """R17: every `next` the reading names is in `STEPS`, and the README's table has a row for
    each step with a bound."""
    run_state = ROOT / "plugins" / "factory" / "scripts" / "run_state.py"
    assigned = _assigned_steps(ast.parse(run_state.read_text(encoding="utf-8")))
    assert {"gate", "parked", "stop", "done"} <= assigned, assigned
    assert assigned <= set(factory.STEPS), assigned - set(factory.STEPS)
    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    section = readme.split("### The loop's states", 1)[1].split("\n#", 1)[0]
    rows = {}
    for line in section.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and (m := re.fullmatch(r"`([a-z]+)`", cells[0])):
            rows[m.group(1)] = cells
    assert set(rows) == set(factory.STEPS), set(factory.STEPS) ^ set(rows)
    assert all(row[3] for row in rows.values()), rows


# ---------------------------------------------------------------- slots and check (R12, R14)


def test_a_gate_slot_wait_ends(tmp_path, monkeypatch) -> None:
    """R12: with every slot held, `gate_slot()` gives up at `SLOT_WAIT`, holding nothing."""
    root = _change(tmp_path)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    polls, real = [0], factory.machine_pool._take_place

    def counted(*args, **kwargs):
        polls[0] += 1
        return real(*args, **kwargs)

    monkeypatch.setattr(factory.machine_pool, "_take_place", counted)
    with factory.machine_pool.machine_slots(
        root, factory.machine_pool.machine_of(1), "009-other"
    ) as (slot, _):
        assert slot == 0
        polls[0] = 0
        with (
            pytest.raises(factory.SlotWaitExpired) as e,
            factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
        ):
            raise AssertionError("no slot was free")
    # It gave up at `SLOT_WAIT`, told by its polls, which a wait past it would add to, never by a
    # clock a busy machine stretches (670 R15).
    tries = factory.SLOT_GRACE / factory.SLOT_GRACE_POLL + factory.SLOT_WAIT / factory.SLOT_POLL
    assert e.value.waited >= 0.3 and 0 < polls[0] <= tries + 2, (e.value.waited, polls)
    with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
        slot,
        _,
    ):
        assert slot == 0, "the slot it gave up on is free once its holder is done"


def test_a_gate_past_the_slot_wait_parks_and_a_check_exits_1(tmp_path, capfd, monkeypatch) -> None:
    """R12: a gate past `SLOT_WAIT` records no attempt and parks on `gate slot`, with no `[park]`
    set at all; a check past it exits 1 and says so."""
    root = _busy_change(tmp_path, "true", park="")
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.2)
    _at(monkeypatch, T0)
    with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), "009-other"):
        capfd.readouterr()
        code = factory.cmd_gate(root, "008")
        out = json.loads(capfd.readouterr().out)
        assert code == 1 and out["verdict"] == "BUSY", out
        assert (out["parked"]["resource"], out["parked"]["holder"]) == ("gate slot", "another gate")
        assert not _gate_file(root).exists() and _parked(root).is_file()
        capfd.readouterr()
        assert factory.cmd_check(root, "008") == 1
        err = capfd.readouterr().err
        assert "no gate slot came free" in err and "didn't run" in err, err


def test_check_passes_busy_through_and_writes_nothing(tmp_path, capfd) -> None:
    """R14: `check` returns the host's busy code, says what is held on stderr, writes nothing;
    without `[park]`, its output is the command's own, uncaught."""
    root = _busy_change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    before = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*"))
    capfd.readouterr()
    assert factory.cmd_check(root, "008") == 75
    seen = capfd.readouterr()
    assert "SDLC-BUSY-RESOURCE: staging db" in seen.out
    assert "busy: staging db held by 219-other until unknown" in seen.err
    assert sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*")) == before
    plain = _busy_change(tmp_path / "plain", park="")
    capfd.readouterr()
    assert factory.cmd_check(plain, "008") == 75
    seen = capfd.readouterr()
    assert "SDLC-BUSY-RESOURCE" in seen.out and "busy:" not in seen.err


# ---------------------------------------------------------------- park --wait, --clear, start


class Clock:
    """A stand-in clock that moves only when `park --wait` pauses."""

    def __init__(self, when: datetime) -> None:
        self.when, self.pauses = when, []

    def __call__(self) -> datetime:
        return self.when

    def pause(self, seconds: float) -> None:
        self.pauses.append(seconds)
        self.when += timedelta(seconds=seconds)


def test_park_wait_returns_by_its_bound(tmp_path, capsys, monkeypatch) -> None:
    """R10: `--wait` checks every few seconds until RETRY, writes nothing, and prints the reading
    `verdicts` gives then; with the record gone it returns at once."""
    root = _busy_change(tmp_path)
    _at(monkeypatch, T0)
    _gate(root, capsys)
    clock = Clock(T0 + timedelta(minutes=1))
    monkeypatch.setattr(factory, "_clock", clock)
    monkeypatch.setattr(factory.parking, "_pause", clock.pause)
    before = _parked(root).read_bytes()
    code, out = _run(capsys, factory.parking.cmd_park, root, "008", True, False)
    assert code == 0 and out["next"] == "gate", out
    assert clock.when == T0 + timedelta(minutes=5), "until RETRY, no later"
    assert max(clock.pauses) <= factory.PARK_POLL and len(clock.pauses) >= 4 * 60 / 5
    assert _parked(root).read_bytes() == before
    _parked(root).unlink()
    clock.pauses.clear()
    code, out = _run(capsys, factory.parking.cmd_park, root, "008", True, False)
    assert code == 0 and not clock.pauses and out["next"] == "gate"


def test_park_clear_refuses_a_live_park(tmp_path, capsys, monkeypatch) -> None:
    """R10: `--clear` refuses a park before its deadline and removes one past it."""
    root = _busy_change(tmp_path)
    _at(monkeypatch, T0)
    _gate(root, capsys)
    _at(monkeypatch, T0 + timedelta(minutes=59))
    code, out = _run(capsys, factory.parking.cmd_park, root, "008", False, True)
    assert code == 1 and out["refusals"] and _parked(root).exists(), out
    _at(monkeypatch, T0 + timedelta(minutes=60))
    code, out = _run(capsys, factory.parking.cmd_park, root, "008", False, True)
    assert code == 0 and out["cleared"] and not _parked(root).exists(), out
    code, out = _run(capsys, factory.parking.cmd_park, root, "008", False, True)
    assert code == 0 and not out["cleared"], out


def test_park_clear_removes_an_unvouched_record(tmp_path, capsys, monkeypatch) -> None:
    """229: a record the ledger never vouched for is no park, so `--clear` removes it before its
    deadline rather than refusing with no way out but an `rm`."""
    root = _busy_change(tmp_path)
    _at(monkeypatch, T0)
    _gate(root, capsys)
    path = _parked(root)
    path.write_text(path.read_text(encoding="utf-8").replace("ATTEMPTS: 1", "ATTEMPTS: 9"),
                    encoding="utf-8")  # fmt: skip
    _at(monkeypatch, T0 + timedelta(minutes=1))
    code, out = _run(capsys, factory.parking.cmd_park, root, "008", False, True)
    assert code == 0 and out["cleared"] and not path.exists(), out
    assert out["parked"]["vouched"] is False


def test_start_reports_the_park(tmp_path, capsys, monkeypatch) -> None:
    """R11: `start --for build` reports the park and whether it is past its deadline, and
    writes nothing."""
    root = _busy_change(tmp_path)
    _at(monkeypatch, T0)
    _gate(root, capsys)
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("stage: design", "stage: build"))
    before = _parked(root).read_bytes()
    _at(monkeypatch, T0 + timedelta(minutes=1))
    out = _run(capsys, factory.cmd_start, root, "008", "build")[1]
    assert out["parked"]["resource"] == "staging db" and out["parked"]["expired"] is False, out
    _at(monkeypatch, T0 + timedelta(hours=2))
    out = _run(capsys, factory.cmd_start, root, "008", "build")[1]
    assert out["parked"]["expired"] is True
    assert _parked(root).read_bytes() == before


# ---------------------------------------------------------------- memory pressure (237 R7–R9)

MEMORY_LINE = f"{NAME}: waiting for memory (the machine reports memory pressure)"


def _readings(monkeypatch, *values) -> list[float]:
    """Stand in `memory_pressure()` giving `values` in turn, the last for good; returns the times
    each reading was taken."""
    left, taken = list(values), []

    def read():
        taken.append(time.time())
        value = left.pop(0) if len(left) > 1 else left[0]
        if isinstance(value, Exception):
            raise value
        return value

    monkeypatch.setattr(factory.machine_pool, "memory_pressure", read)
    return taken


@pytest.mark.portable
@pytest.mark.parametrize("reading", [None, OSError("no reading")], ids=["none", "raises"])
def test_no_memory_reading_never_waits(tmp_path, capfd, monkeypatch, reading) -> None:
    """237 R7: no reading, or one that raises, takes a free slot at once, says nothing about
    memory, and waited nothing."""
    root = _change(tmp_path)
    _readings(monkeypatch, reading)
    with factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME) as (
        slot,
        waited,
    ):
        assert (slot, waited) == (0, 0.0)
    assert "memory" not in capfd.readouterr().err


def test_a_gate_waits_while_memory_is_short(tmp_path, capfd, monkeypatch) -> None:
    """237 R8: under pressure a gate lets its free slot go, says why once, reads again every
    `MEMORY_POLL`, and runs the check only once the reading clears; `Waited:` counts the wait."""
    started = tmp_path / "started"
    py = Path(factory.sys.executable).as_posix()
    at = started.as_posix()
    stamp = f"import time, pathlib; pathlib.Path(r'{at}').write_text(repr(time.time()))"
    root = _busy_change(tmp_path, f'"{py}" -c "{stamp}"', park="")
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.2)
    taken = _readings(monkeypatch, True, True, True, False)
    capfd.readouterr()
    code = factory.cmd_gate(root, "008")
    got = capfd.readouterr()
    out = json.loads(got.out)
    assert code == 0 and out["verdict"] == "PASS", got
    assert got.err.count(MEMORY_LINE) == 1, got.err
    assert len(taken) == 4 and float(started.read_text()) >= taken[-1]
    assert out["waited"] >= 0.5, out
    assert "Waited: " in _gate_file(root).read_text(encoding="utf-8")
    with factory.machine_pool.machine_slots(
        root, factory.machine_pool.machine_of(1), "009-other"
    ) as (slot, _):
        assert slot == 0, "the slot was let go after the gate"


def test_a_memory_wait_past_its_bound_parks_on_memory(tmp_path, capfd, monkeypatch) -> None:
    """237 R9: a memory wait still under pressure at `SLOT_WAIT` raises `MemoryWaitExpired`, a
    `SlotWaitExpired`; a build round's gate parks on `memory`, recording no attempt, and a check
    exits 1 naming memory."""
    root = _busy_change(tmp_path, "true", park="")
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.3)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    _readings(monkeypatch, True)
    _at(monkeypatch, T0)
    with (
        pytest.raises(factory.SlotWaitExpired) as e,
        factory.machine_pool.machine_slots(root, factory.machine_pool.machine_of(1), NAME),
    ):
        raise AssertionError("memory stayed short")
    assert isinstance(e.value, factory.MemoryWaitExpired) and e.value.waited >= 0.3
    capfd.readouterr()
    code = factory.cmd_gate(root, "008")
    out = json.loads(capfd.readouterr().out)
    assert code == 1 and out["verdict"] == "BUSY", out
    assert (out["parked"]["resource"], out["parked"]["holder"]) == ("memory", "other processes")
    assert not _gate_file(root).exists() and _parked(root).is_file()
    assert "RESOURCE: memory" in _parked(root).read_text(encoding="utf-8")
    capfd.readouterr()
    assert factory.cmd_check(root, "008") == 1
    err = capfd.readouterr().err
    assert "no memory came free in" in err and "so the check didn't run" in err, err
    _readings(monkeypatch, False)
    with factory.machine_pool.machine_slots(
        root, factory.machine_pool.machine_of(1), "009-other"
    ) as (slot, _):
        assert slot == 0, "a gate that gave up holds no slot"


def test_a_landing_gate_past_its_memory_wait_names_memory(tmp_path, capfd, monkeypatch) -> None:
    """237 R9: a landing's gate past its memory wait gives a `problem` naming memory and parks
    nothing."""
    root = _busy_change(tmp_path, "true", park="")
    (root / ".sdlc" / "work" / NAME / "reviews" / "land-1").mkdir(parents=True)
    monkeypatch.setattr(factory, "SLOT_WAIT", 0.2)
    monkeypatch.setattr(factory, "MEMORY_POLL", 0.05)
    _readings(monkeypatch, True)
    capfd.readouterr()
    code = factory.cmd_gate(root, "008", True)
    out = json.loads(capfd.readouterr().out)
    assert code == 1 and "memory" in out["problem"], out
    assert not _parked(root).exists()


# ---------------------------------------------------------------- 468: the agent park (R6–R9)


GB = 2**30
FIGURES = {"wanted": 18 * GB, "has": 16 * GB, "parts": {}, "critical": False}
# Outside pressure: 8 GB in one process outside, the factory's own (pid 400) 1 GB.
OUTSIDE_PROCS = [
    {"pid": 300, "ppid": 1, "bytes": 8 * GB, "name": "examplecached"},
    {"pid": 400, "ppid": 1, "bytes": GB, "name": "python3"},
]
# The factory's own: its steps hold 10 GB, the largest outside 1 GB.
OWN_PROCS = [
    {"pid": 300, "ppid": 1, "bytes": GB, "name": "examplecached"},
    {"pid": 400, "ppid": 1, "bytes": 10 * GB, "name": "python3"},
]


def _memory(monkeypatch, pressure, procs=OUTSIDE_PROCS) -> None:
    """The agent's one reading: `pressure` the first time memory is read, then none, so a
    session that starts isn't held by a stand-in that never clears."""
    answers = iter([pressure])
    monkeypatch.setattr(factory.machine_pool, "memory_pressure", lambda: next(answers, None))
    monkeypatch.setattr(factory.machine_pool, "memory_figures", lambda: dict(FIGURES))
    monkeypatch.setattr(factory.machine_pool, "process_list", lambda: [dict(p) for p in procs])
    monkeypatch.setattr(factory.machine_pool, "_factory_roots", lambda where: {400})


def _sessions(monkeypatch) -> list[list[str]]:
    """A stand-in `_claude()` whose builder reply passes, recording each argv it was given."""
    started = []

    def claude(argv, cwd):
        started.append(argv)
        reply = "Built it.\n\n## Evidence\n\n```\n$ ./check.sh\n```\n"
        return 0, [reply], None, None, [{"command": "./check.sh", "exit": 0, "why": None,
                                         "output": ""}]  # fmt: skip

    monkeypatch.setattr(factory, "_claude", claude)
    return started


def _agent(root, capsys, task="build", role=None) -> tuple[int, dict]:
    return _run(capsys, factory.cmd_agent, root, "008", task, role, None)


def test_agent_parks_under_outside_pressure(tmp_path, capsys, monkeypatch) -> None:
    """468 R6: under outside pressure `agent --task build` starts no session and writes nothing
    but the park: `PARKED: agent`, round 1, `OUTSIDE_BUSY`, vouched, the base branch's retry and
    deadline; it prints `parked` and exits 0."""
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    _at(monkeypatch, T0)
    _memory(monkeypatch, True)
    started = _sessions(monkeypatch)
    monkeypatch.setattr(factory, "record_closes", lambda *a: (_ for _ in ()).throw(AssertionError))
    code, out = _agent(root, capsys)
    assert code == 0 and started == [], out
    park = out["parked"]
    assert (park["step"], park["round"]) == ("agent", 1), park
    assert (park["resource"], park["holder"]) == (
        factory.run_records.OUTSIDE_BUSY["resource"], factory.run_records.OUTSIDE_BUSY["holder"],
    ) == ("memory", "a process outside the factory")  # fmt: skip
    assert park["retry"] == _stamp(T0 + timedelta(minutes=5)), park
    assert park["deadline"] == _stamp(T0 + timedelta(minutes=60)), park
    path = _parked(root)
    text = path.read_text(encoding="utf-8")
    assert text.startswith("PARKED: agent\nROUND: 1\n") and factory.vouched(root, folder, path)
    assert "examplecached" not in text, "the process's name stays out of the record"
    for written in ("runs/builder.sessions", "runs/costs.jsonl", "runs/mended", "build/round-1.md"):
        assert not (folder / written).exists(), written


def test_a_re_park_keeps_its_since_and_deadline(tmp_path, capsys, monkeypatch) -> None:
    """468 R6: a second agent park of the same round keeps the first's `SINCE` and deadline and
    counts the attempt."""
    root = _change(tmp_path, stage="build")
    _sessions(monkeypatch)
    _at(monkeypatch, T0)
    _memory(monkeypatch, True)
    first = _agent(root, capsys)[1]["parked"]
    _at(monkeypatch, T0 + timedelta(minutes=7))
    _memory(monkeypatch, True)
    again = _agent(root, capsys)[1]["parked"]
    assert (again["since"], again["deadline"]) == (first["since"], first["deadline"]), again
    assert again["attempts"] == 2 and again["retry"] == _stamp(T0 + timedelta(minutes=12))


@pytest.mark.parametrize(
    "case",
    ["own", "none", "unread", "no-git", "spec"],
)
def test_agent_starts_as_today_otherwise(tmp_path, capsys, monkeypatch, case) -> None:
    """468 R7: pressure the factory's own steps account for, no pressure, no reading, no git
    common dir, or a task outside `TASK_STEP`: the session starts, and no park is written."""
    root = _change(tmp_path, stage="build" if case != "spec" else "design")
    started = _sessions(monkeypatch)
    if case == "own":
        _memory(monkeypatch, True, OWN_PROCS)
    elif case == "none":
        _memory(monkeypatch, False)
    elif case == "unread":
        _memory(monkeypatch, None)
    else:
        _memory(monkeypatch, True)
    if case == "no-git":
        monkeypatch.setattr(factory, "_slot_dir", lambda root: None)
    task = "spec" if case == "spec" else "build"
    _agent(root, capsys, task)
    assert len(started) == 1, f"{case}: no session started"
    assert not _parked(root).exists(), case


def test_agent_removes_its_own_park_as_a_session_starts(tmp_path, capsys, monkeypatch) -> None:
    """468 R9: the session that starts once the pressure clears removes the agent park."""
    root = _change(tmp_path, stage="build")
    started = _sessions(monkeypatch)
    _at(monkeypatch, T0)
    _memory(monkeypatch, True)
    _agent(root, capsys)
    assert _parked(root).is_file()
    _at(monkeypatch, T0 + timedelta(minutes=6))
    _memory(monkeypatch, False)
    code, out = _agent(root, capsys)
    assert code == 0 and len(started) == 1, out
    assert not _parked(root).exists(), "a session that started left its park"


def test_a_sibling_reviewer_leaves_the_park_and_it_counts_on(tmp_path, capsys, monkeypatch):
    """478: reviewers start together, so one whose session starts leaves the park a sibling of
    the same round wrote; that reviewer's re-park counts on from it, and its own session removes
    it."""
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    started = []

    def claude(argv, cwd):
        started.append(argv)
        return 0, ["VERDICT: PASS"], None, None, []

    monkeypatch.setattr(factory, "_claude", claude)
    cfg = factory.load_config(root)[0]
    closes = factory.record_closes

    def attempts() -> int:
        return factory.run_records.read_park(_parked(root).read_text(encoding="utf-8"))["attempts"]

    def code_parks_meanwhile(*args) -> None:
        # The code reviewer, started beside the test reviewer, parks after the test reviewer's
        # `verdicts` check and before its session starts.
        factory.parking._agent_busy(root, folder, 1, cfg, {}, "code")
        capsys.readouterr()
        closes(*args)

    _at(monkeypatch, T0)
    _memory(monkeypatch, False)
    monkeypatch.setattr(factory, "record_closes", code_parks_meanwhile)
    code, out = _agent(root, capsys, "review", "test")
    monkeypatch.setattr(factory, "record_closes", closes)
    assert len(started) == 1 and "parked" not in out, out
    assert "\nROLE: code\n" in _parked(root).read_text(encoding="utf-8")
    assert attempts() == 1, "the test reviewer's session removed the code reviewer's park"
    _at(monkeypatch, T0 + timedelta(minutes=6))
    _memory(monkeypatch, True)
    code, out = _agent(root, capsys, "review", "code")
    again = out["parked"]
    assert code == 0 and again["role"] == "code", out
    assert again["attempts"] == attempts() == 2 and again["since"] == _stamp(T0), again
    _at(monkeypatch, T0 + timedelta(minutes=12))
    _memory(monkeypatch, False)
    code, out = _agent(root, capsys, "review", "code")
    assert len(started) == 2 and not _parked(root).exists(), out


def test_agent_never_removes_a_gate_park(tmp_path, capsys, monkeypatch) -> None:
    """468 R9: a gate's park (here a stale one, another round's) is the gate's to remove."""
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    started = _sessions(monkeypatch)
    _at(monkeypatch, T0)
    cfg = factory.load_config(root)[0]
    busy = dict(factory.run_records.MEMORY_BUSY)
    factory.parking._gate_busy(root, folder, 5, busy, cfg, False)
    capsys.readouterr()
    _memory(monkeypatch, False)
    code, out = _agent(root, capsys)
    assert code == 0 and len(started) == 1, out
    assert _parked(root).read_text(encoding="utf-8").startswith("PARKED: gate\n")


def test_a_gate_that_isnt_busy_leaves_an_agent_park(tmp_path, capsys, monkeypatch) -> None:
    """475 R7 (nit 2026-12-19-34): a build round's gate attempt that isn't busy leaves a `PARKED:
    agent` record byte for byte, as an agent leaves a gate's; a record that won't read still
    goes, as a gate's park does (`test_a_run_that_isnt_busy_ends_the_park`)."""
    root = _change(tmp_path, stage="build")
    _sessions(monkeypatch)
    _at(monkeypatch, T0)
    _memory(monkeypatch, True)
    _agent(root, capsys)
    _gate_config(root, "true")
    _build_report(root, 1)
    before = _parked(root).read_bytes()
    assert before.startswith(b"PARKED: agent\n")
    code, out = _gate(root, capsys)
    assert out["verdict"] == "PASS", out
    assert _parked(root).read_bytes() == before, "a gate removed an agent's park"
    _parked(root).write_text("not a park\n", encoding="utf-8")
    _gate(root, capsys)
    assert not _parked(root).exists(), "a record that won't read is left"


def test_verdicts_reads_an_agent_park_until_its_retry(tmp_path, capsys, monkeypatch) -> None:
    """468 R8: in front of round 1's build, the park names `parked` until its retry, then the
    build; past its deadline a stop whose way is `parked`."""
    root = _change(tmp_path, stage="build")
    _sessions(monkeypatch)
    _at(monkeypatch, T0)
    _memory(monkeypatch, True)
    _agent(root, capsys)
    out = _verdicts(root, capsys, T0 + timedelta(minutes=2))
    assert (out["next"], out["round"]) == ("parked", 1), out
    assert out["parked"]["step"] == "agent" and not out["park_stale"], out
    out = _verdicts(root, capsys, T0 + timedelta(minutes=5))
    assert (out["next"], out["round"]) == ("build", 1), out
    out = _verdicts(root, capsys, T0 + timedelta(minutes=61))
    assert (out["next"], out["way"]) == ("stop", "parked"), out
    assert any("parked past its deadline" in p for p in out["problems"]), out


def test_an_agent_park_for_another_round_is_stale(tmp_path, capsys, monkeypatch) -> None:
    """468 R8: an agent park for another round, or in front of a step that starts no session, is
    passed over, and `verdicts --record` removes it."""
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    _sessions(monkeypatch)
    _at(monkeypatch, T0)
    _memory(monkeypatch, True)
    _agent(root, capsys)
    text = _parked(root).read_text(encoding="utf-8").replace("ROUND: 1\n", "ROUND: 3\n")
    factory._vouch(root, folder, _parked(root), text)
    _parked(root).write_text(text, encoding="utf-8")
    out = _verdicts(root, capsys, T0 + timedelta(minutes=1))
    assert (out["next"], out["park_stale"]) == ("build", True), out
    # In front of the gate, which starts no session, round 1's park is stale too.
    _build_report(root, 1)
    _gate_config(root, "true")
    text = text.replace("ROUND: 3\n", "ROUND: 1\n")
    factory._vouch(root, folder, _parked(root), text)
    _parked(root).write_text(text, encoding="utf-8")
    out = _verdicts(root, capsys, T0 + timedelta(minutes=1), _head(root), record=True)
    assert (out["next"], out["park_stale"]) == ("gate", True), out
    assert not _parked(root).exists(), "verdicts --record left a stale agent park"


def _head(root: Path) -> str:
    return _git(root, "rev-parse", "--short", "HEAD")
