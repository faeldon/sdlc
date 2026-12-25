"""`sdlc.py tune` (561): each config key with its value, its default and the figures the repo's own
history holds for it, which `/sdlc:setup tune` reads.

The histories are built as `test_retro.py` builds them, by its own helpers: each change's commit
holding its folder as its run left it, then its `Close`.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
import test_retro as history
from test_retro import (
    _close,
    _config,
    _factory,
    _gate_file,
    _git,
    _land_gate,
    _land_step,
    _record,
    _repo,
    _retro_report_at,
    _use_row,
    _wait_row,
)  # fmt: skip

sdlc = history.sdlc
ROOT = history.ROOT


@pytest.fixture(autouse=True)
def _no_factory(monkeypatch) -> None:
    """This machine's own user settings never decide a test: the factory is off unless a test
    turns it on."""
    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))


def _run(root: Path) -> int:
    """`sdlc.py tune`, by the adapter the registry holds for it."""
    return sdlc.COMMANDS["tune"].run(root, root, None)


def _tune(root: Path, capsys) -> dict:
    assert _run(root) == 0
    return json.loads(capsys.readouterr().out)


def _key(out: dict, name: str) -> dict:
    [entry] = [k for k in out["keys"] if k["key"] == name]
    return entry


# ---------------------------------------------------------------- the keys (R1, R10, R11)


def test_tune_lists_every_key(tmp_path: Path, capsys) -> None:
    """R1: every key but a retired one, once, with its value as `load_config()` resolves it, its
    default, and whether the host's file names it, a value equal to the default included."""
    root = _repo(tmp_path)
    _config(root, '[commands]\ncheck = "make check"\n[release]\ndue_after_days = 14\n')
    out = _tune(root, capsys)
    names = [k["key"] for k in out["keys"]]
    every = [f"{s}.{k}" for s, keys in sdlc.CONFIG_KEYS.items() for k in keys]
    assert names == [n for n in every if n not in sdlc.RETIRED_KEYS]
    cfg = sdlc.load_config(root)[0]
    for entry in out["keys"]:
        section, key = entry["key"].split(".")
        assert entry["value"] == cfg[section][key], entry
        assert entry["default"] == sdlc.CONFIG_KEYS[section][key], entry
    assert {k["key"] for k in out["keys"] if k["set"]} == {
        "commands.check", "release.due_after_days",
    }  # fmt: skip
    assert _key(out, "git.base")["value"] == "main", "resolved, not as the file has it"


def test_tune_leaves_out_a_retired_key(tmp_path: Path, capsys, monkeypatch) -> None:
    """R1: a key a release retired is no lever."""
    monkeypatch.setitem(sdlc.RETIRED_KEYS, "commands.scan", {"now": None})
    out = _tune(_repo(tmp_path), capsys)
    assert "commands.scan" not in [k["key"] for k in out["keys"]]


def test_tune_refuses_a_config_that_wont_parse(tmp_path: Path, capsys) -> None:
    """R1: with a config that won't parse nothing it says could be trusted: why, and exit 1."""
    root = _repo(tmp_path)
    _config(root, "[commands\n")
    assert _run(root) == 1
    out = json.loads(capsys.readouterr().out)
    assert list(out) == ["refusals"] and "config.toml won't parse" in out["refusals"][0], out


GUARDS = {
    "commands.check", "commands.round_check", "commands.land_rest", "commands.build",
    "commands.build_when", "docs.review", "docs.policy", "docs.context", "docs.reviewed",
    "review.sensitive", "review.irreversible", "cases.scope", "cases.run",
}  # fmt: skip


def test_tune_notes_and_guards(tmp_path: Path, capsys, monkeypatch) -> None:
    """R10: `guards_review` is true for the keys that decide what a review or gate checks, and
    false for every other; a `note` is there in its two cases alone."""

    def noted(text: str, factory: bool = False) -> dict[str, str]:
        _config(root, text)
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (factory, None))
        return {k["key"]: k["note"] for k in _tune(root, capsys)["keys"] if "note" in k}

    root = _repo(tmp_path)
    out = _tune(root, capsys)
    assert {k["key"] for k in out["keys"] if k["guards_review"]} == GUARDS
    assert all(k["guards_review"] in (True, False) for k in out["keys"])
    split = '[commands]\nround_check = "make quick"\n'
    assert noted("") == {}
    assert set(noted(split)) == {"commands.land_rest"}
    assert "never reused" in noted(split)["commands.land_rest"]
    assert noted(split + 'land_rest = "make rest"\n') == {}
    assert noted('[commands]\nland_rest = "make rest"\n') == {}
    assert set(noted("", factory=True)) == {"review.sensitive"}
    assert "full depth" in noted("", factory=True)["review.sensitive"]
    assert noted('[review]\nsensitive = ["src/"]\n', factory=True) == {}


# ---------------------------------------------------------------- the figures (R2 to R7)

READY = history.READY
STEP = "STEP: approve\nROUND: 1\nLIMIT: 3\nREVIEWERS: code\nSINCE: 2026-10-01T10:00:00Z\n"
LEAD = (
    "Sdlc-Lead: lead=100 queued=5 agents=40 idle=20 idle_decide=10 idle_asked=0 idle_gate=5 "
    "idle_slot=0 idle_rest=5 ready_wait=30 wait_checks=5 wait_asked=5 wait_train=10 wait_slot=0 "
    "wait_rest=10 landing=5 source=runs"
)


def _numbers(mode: str, stops: int) -> tuple[str, ...]:
    """The trailers close writes for a measured change: its stops, prompts, extra stops and rework
    within it."""
    return (
        f"Sdlc-Mode: {mode}",
        "Sdlc-Coverage: transcripts=1 stages=design,ship",
        f"Sdlc-Totals: elapsed=90 agent=20 response=10 away=0 blocked=0 stops={stops} required=3 "
        "target=4 allowance=1 prompts=2 prompt_modes=auto harness=0 command=0 ship_runs=1 "
        "reenter=0 in=1 cache_read=1 out=1",
        "Sdlc-Prompt: Bash:make:check asked=2 rejected=1",
        "Sdlc-Extra: ship after_gate=1 revise=0 asked=1 unprompted=0 interrupt=0 fix=0",
        "Sdlc-Rework: revise=2 check_fail_first=1 written=30 final=20 rewrite=10",
        "Sdlc-Happy: intent=yes design=yes build=no test=yes ship=yes close=yes first=5 of=6",
    )


def _run_of(root: Path, name: str, records: dict[str, str], **kw) -> None:
    """A factory change closed with `records` in its folder; `files` are the paths it touched."""
    texts = {f".sdlc/work/{name}/{rel}": text for rel, text in records.items()}
    _close(root, name, tier=2, texts=texts, **kw)


def _window(root: Path) -> None:
    """Three factory changes and two built by hand, holding every figure the table names."""
    _run_of(root, "001-reopen-drafts", {
        "decision.md": READY,
        "build/round-1.gate.md": _gate_file(("FAIL", 100.0, 5.0, "round"),
                                            ("PASS", 120.0, 0.0, "round")),
        "build/round-2.gate.md": _gate_file(("PASS", 300.0, None)),
        "build/land-1.gate.md": _land_gate(400.0),
        "runs/land-step.md": _land_step(),
        "runs/ejections.jsonl": json.dumps({"at": "2026-10-01T10:00:00Z", "land": 1,
                                            "cause": "gate"}) + "\n",
        "runs/step.md": STEP + "DEPTH: full\n",
        "runs/machine-waits.jsonl": _wait_row("gate", "2026-10-01T10:00:00Z",
                                              "2026-10-01T10:01:40Z", 60, 40),
        "runs/machine-use.jsonl": _use_row("gate", "10:00:00", 100, 100, 6, 6)
        + _use_row("build", "11:00:00", 100, 300, 6, 6),
    }, files=("src/drafts.py",), own=("Sdlc-Landed: by=person gate=full",),
        trailers=(LEAD, *_numbers("factory", 6)))  # fmt: skip
    _run_of(root, "002-draft-titles", {
        "decision.md": READY,
        "build/round-1.gate.md": _gate_file(("PASS", 110.0, 1.0, "round")),
        "build/land-1.gate.md": _land_gate(50.0, "land_rest"),
        "runs/land-step.md": _land_step(),
        "runs/step.md": STEP + "DEPTH: light\n",
    }, files=("docs/titles.md",), own=("Sdlc-Landed: by=auto gate=rest",),
        trailers=_numbers("factory", 4))  # fmt: skip
    _run_of(root, "003-draft-order", {
        "decision.md": READY, "runs/land-step.md": _land_step(),
    }, own=("Sdlc-Landed: by=auto gate=reused",), trailers=("Sdlc-Mode: factory",))  # fmt: skip
    _close(root, "004-by-hand", files=("migrations/1.sql",), trailers=_numbers("manual", 5), texts={
        ".sdlc/work/004-by-hand/build/gate.md": _gate_file(("FAIL", 200.0, 7.0),
                                                           ("PASS", 220.0, None)),
    })  # fmt: skip
    _close(root, "005-also-by-hand", trailers=("Sdlc-Mode: manual",))


RISKY = '[review]\nsensitive = ["src/"]\nirreversible = ["migrations/"]\n'


def _rows(out: dict) -> list[dict]:
    return [r for k in out["keys"] for r in k["figures"]] + out["overall"]


def _figures(rows: list[dict]) -> dict[str, dict]:
    """The rows by their figure's name, each named once under its key."""
    names = [r["figure"] for r in rows]
    assert len(names) == len(set(names)), names
    return {r["figure"]: r for r in rows}


def _shaped(row: dict) -> bool:
    if "unmeasured" in row:
        return (
            set(row) == {"figure", "value", "n", "unmeasured"}
            and (row["value"], row["n"]) == (None, 0)
            and bool(row["unmeasured"].strip())
        )
    return (
        set(row) == {"figure", "value", "n", "of"}
        and row["value"] is not None
        and row["n"] > 0
        and row["of"] in ("attempts", "changes", "landings", "rows")
    )


def test_every_row_is_measured_or_says_why(tmp_path: Path, capsys) -> None:
    """R2, R7: every row is measured, with the `n` it was taken over, or unmeasured, saying why. A
    repo with no closed change and one with no base branch hold no measured row, each saying
    which; a factory change that recorded no wait is no wait of 0."""
    empty = tmp_path / "empty"
    empty.mkdir()
    root = _repo(empty)
    _config(root, RISKY)
    out = _tune(root, capsys)
    assert out["window"] == {
        "changes": 0, "of": 30, "factory": 0, "by_hand": 0, "first": None, "last": None,
    }  # fmt: skip
    rows = _rows(out)
    assert rows and [r for r in rows if not _shaped(r) or "unmeasured" not in r] == []
    waits = _figures(out["overall"])["waits for the machine by cause, seconds"]
    assert waits["unmeasured"] == "no change has closed here yet"
    _config(root, '[git]\nbase = ""\n')
    _git(root, "branch", "-m", "elsewhere")
    sdlc._TRUNKS.clear()
    rows = _rows(_tune(root, capsys))
    assert [r for r in rows if not _shaped(r) or "unmeasured" not in r] == []
    assert any(r["unmeasured"].startswith("no base branch") for r in rows)

    full = tmp_path / "full"
    full.mkdir()
    root = _repo(full)
    _config(root, RISKY)
    _window(root)
    rows = _rows(_tune(root, capsys))
    assert [r for r in rows if not _shaped(r)] == []
    assert sum("unmeasured" not in r for r in rows) > 20

    quiet = tmp_path / "quiet"
    quiet.mkdir()
    root = _repo(quiet)
    _factory(root, "001-reopen-drafts", {"decision.md": READY})
    out = _tune(root, capsys)
    assert [r for r in _rows(out) if not _shaped(r)] == []
    overall = _figures(out["overall"])
    assert "unmeasured" in overall["waits for the machine by cause, seconds"]
    saved = _figures(_key(out, "commands.land_rest")["figures"])
    assert "unmeasured" in saved["seconds saved by reusing round gates, an estimate"]


def _measured_rows(rows: list[dict]) -> dict[str, tuple]:
    return {r["figure"]: (r["value"], r["n"], r["of"]) for r in rows if "of" in r}


def _spread(got: dict) -> dict:
    return {"median": got["median"], "p85": got["p85"]}


def test_tune_s_figures_are_the_retrospective_s(tmp_path: Path, capsys) -> None:
    """R3: each row under its key and under `overall` is what `_pipeline()`, `metrics_summary()`
    and `lead_view()` give over the same changes, with a few known by hand."""
    root = _repo(tmp_path)
    _config(root, RISKY)
    _window(root)
    out = _tune(root, capsys)
    changes = sdlc.closed_changes(root, None, "main")
    pipe = sdlc.retro._pipeline(root, changes, None)
    lead = sdlc.retro.lead_view(changes)
    summary = sdlc.retro.metrics_summary(changes, 1)
    gates, gated, use = pipe["gates"]["window"], pipe["landing"]["gated"], pipe["use"]["steps"]

    def cores(step: str) -> tuple:
        return {k: use[step][k] for k in ("cores", "share", "ratio")}, 1, "changes"

    def spread(kind: str, what: str) -> tuple:
        return _spread(gates[kind][what]), gates[kind][what]["n"], "attempts"

    under = {k["key"]: _measured_rows(k["figures"]) for k in out["keys"]}
    assert {k: v for k, v in under["commands.check"].items() if not k.startswith("hand gate")} == {
        "round gate, seconds": spread("round", "seconds"),
        "round gate, slot wait in seconds": spread("round", "wait"),
        "landing gate, seconds": spread("land", "seconds"),
        "landing gate, slot wait in seconds": spread("land", "wait"),
        "gate, cores used against its share": cores("gate"),
    }
    assert under["commands.check"]["round gate, seconds"][1] == 4, "a round check's included"
    assert cores("gate")[0] == {"cores": 1.0, "share": 6.0, "ratio": 0.17}
    assert under["commands.round_check"] == {
        "round check, seconds": spread("round_check", "seconds"),
        "round check, slot wait in seconds": spread("round_check", "wait"),
        "changes a landing's gate put back after a round check": (
            {"changes": 1, "rate": pipe["round_check"]["rate"]}, 2, "changes",
        ),
    }  # fmt: skip
    kinds = {k: v for k, v in gated["kinds"].items() if k != "n"}
    assert under["commands.land_rest"] == {
        "landings by how they were gated": (kinds, 3, "landings"),
        "check at a landing, median seconds": (400.0, 1, "attempts"),
        "land_rest at a landing, median seconds": (50.0, 1, "attempts"),
        "seconds saved by reusing round gates, an estimate": (
            gated["saved_s"]["estimate"], 2, "landings",
        ),
    }  # fmt: skip
    assert gated["saved_s"]["estimate"] == 750.0, "400 reused, and 400 less 50"
    slow = {"slow gate at a landing, cores used against its share": cores("build")}
    assert under["commands.build"] == under["commands.build_when"] == slow
    touched = "changes touching the list as set now"
    assert under["review.sensitive"] == {
        "factory runs by the depth they reviewed at": (
            {"full": 1, "light": 1, "full_share": 0.5}, 2, "changes",
        ),
        touched: ({"changes": 1, "share": 0.2}, 5, "changes"),
    }  # fmt: skip
    assert under["review.irreversible"] == {touched: ({"changes": 1, "share": 0.2}, 5, "changes")}
    groups = summary["groups"]
    assert set(groups) == {"tier 2, factory", "tier 1, manual"}
    assert under["metrics.stop_allowance"] == {
        f"stops against their target, {name}": (
            {"stops": g["median"]["stops"], "target": g["target"], "over": g["median"]["over"]},
            2 if name == "tier 2, factory" else 1, "changes",
        )
        for name, g in groups.items()
    }  # fmt: skip
    unfed = set(under) - {
        "commands.check", "commands.round_check", "commands.land_rest", "commands.build",
        "commands.build_when", "review.sensitive", "review.irreversible",
        "metrics.stop_allowance", *(f"retro.{k}" for k in sdlc.retro.HOST_COMMANDS),
    }  # fmt: skip
    assert unfed and not any(_key(out, k)["figures"] for k in unfed), "no figure: an empty list"

    overall = _measured_rows(out["overall"])
    names = sdlc.retro
    expected = {
        "lead time, factory, minutes": (_spread(lead["ways"]["factory"]), 1, "changes"),
        **{f"share of lead time, {names.LEAD_NAMES[p]}": (s["share"], s["changes"], "changes")
           for p, s in lead["shares"].items()},
        **{f"share of idle time, {names.IDLE_NAMES[c]}": (s["share"], s["changes"], "changes")
           for c, s in lead["idle_causes"].items()},
        **{f"share of a ready change's wait, {names.READY_NAMES[c]}": (
               s["share"], s["changes"], "changes") for c, s in lead["ready_causes"].items()},
        "waits for the machine, gate, seconds": ({"median": 100.0, "p85": 100.0}, 1, "rows"),
        "waits for the machine by cause, seconds": (
            {**pipe["machine"]["seconds"], "dominant": "slots"}, 1, "changes",
        ),
        "red round gates": ({"red": 1, "builds": 3, "rate": 0.33}, 2, "changes"),
        "tool prompts": ({"asked": 6, "rejected": 3}, 3, "changes"),
        "stops beyond a change's approvals, by kind": (
            {k: v["count"] for k, v in summary["extra"]["kinds"].items()}, 3, "changes",
        ),
        **{f"every stage first time, {n}": (g["in_change"]["all_first"], c, "changes")
           for (n, g), c in zip(groups.items(), (2, 1), strict=True)},
        **{f"rework within a change, {n}, medians": (g["in_change"]["rework"], c, "changes")
           for (n, g), c in zip(groups.items(), (2, 1), strict=True)},
    }  # fmt: skip
    assert overall == expected
    assert overall["share of idle time, a decision"][0] == 0.5
    assert overall["stops beyond a change's approvals, by kind"][0]["after_gate"] == 3
    text = json.dumps(out)
    assert "001-reopen-drafts" in text and "002-draft-titles" not in text, "the window's ends alone"


def test_tune_reads_the_hand_gate(tmp_path: Path, capsys) -> None:
    """R4: a hand-built change's attempts, from its `build/gate.md` at its own commit, a red one
    included; one with no `Waited:` line counts in the seconds alone, never as a wait of 0."""
    root = _repo(tmp_path)
    _window(root)
    rows = _figures(_key(_tune(root, capsys), "commands.check")["figures"])
    assert rows["hand gate, seconds"] == {
        "figure": "hand gate, seconds", "value": {"median": 210.0, "p85": 220.0}, "n": 2,
        "of": "attempts",
    }  # fmt: skip
    wait = rows["hand gate, slot wait in seconds"]
    assert (wait["value"], wait["n"]) == ({"median": 7.0, "p85": 7.0}, 1)


def test_what_no_record_holds_is_unmeasured(tmp_path: Path, capsys) -> None:
    """R5: four figures no record holds are there with their own reason, never a value, whether
    or not the repo has a history."""
    root = _repo(tmp_path)
    said = []
    for _ in range(2):
        out = _tune(root, capsys)
        found = {
            **_figures(_key(out, "commands.check")["figures"]),
            **_figures(_key(out, "commands.build")["figures"]),
            **_figures(out["overall"]),
        }
        rows = [found[f] for f in (
            "a builder's own check runs, seconds", "ship's own run of check, seconds",
            "ship's own run of build, seconds", "slot waits per command, seconds",
        )]  # fmt: skip
        assert all(r["value"] is None and r["n"] == 0 for r in rows), rows
        said.append([r["unmeasured"] for r in rows])
        _window(root)
    assert said[0] == said[1] and len(set(said[0])) == 4 and all(said[0]), said


REPORT = """\
## Indicators

`./complexity.sh`

| Indicator | Unit | Value | Last retrospective | Change |
|---|---|---|---|---|
| src/drafts.py::save | commits | 7 | — | — |
| cycles | — | 2 | — | — |
| twice | — | 1 | — | — |
| twice | — | 4 | — | — |
"""


def test_host_commands_results_come_from_the_last_report(tmp_path: Path, capsys) -> None:
    """R6: `retro.indicators` shows the rows of the last retrospective's committed report, one
    that doesn't read left out; the other two host commands are unmeasured, unset or not."""
    root = _repo(tmp_path)

    def rows(key: str) -> dict:
        [row] = _key(_tune(root, capsys), f"retro.{key}")["figures"]
        return row

    keys = ("indicators", "evidence", "test_times")
    assert all("unset" in rows(k)["unmeasured"] for k in keys)
    _config(root, "[retro]\n" + "".join(f'{k} = ["touch ran-{k}"]\n' for k in keys))
    assert "no retrospective" in rows("indicators")["unmeasured"]
    assert all("report" in rows(k)["unmeasured"] for k in keys[1:])
    _record(root, "2026-10-05")
    assert "no indicator row" in rows("indicators")["unmeasured"]
    _retro_report_at(root, "2026-10-10", REPORT)
    in_tree = root / ".sdlc" / "retros" / "2026-10-10.md"
    in_tree.write_text(REPORT.replace("| 7 |", "| 99 |"), encoding="utf-8", newline="\n")
    assert rows("indicators") == {
        "figure": "the last retrospective's indicators",
        "value": [["src/drafts.py::save", "commits", 7], ["cycles", "", 2]],
        "n": 2, "of": "rows",
    }  # fmt: skip
    assert all("report" in rows(k)["unmeasured"] for k in keys[1:])
    assert not list(root.glob("ran-*"))


def test_the_window_crosses_a_retrospective(tmp_path: Path, capsys) -> None:
    """R7: the last 30 closed changes, across a retrospective, and never a 31st: its records
    aren't read. The window names its ends and how each change was built."""
    root = _repo(tmp_path)
    for i in range(1, 32):
        name = f"{i:03d}-draft-part"
        seconds = 999.0 if i == 1 else 10.0
        if i <= 3:
            gate = _gate_file(("PASS", seconds, 0.0))
            _factory(root, name, {"decision.md": READY, "build/round-1.gate.md": gate})
        else:
            _close(root, name)
        if i == 20:
            _record(root, "2026-10-10")
    read = []
    show = sdlc.retro._records_at

    def reading(home, rec):
        read.append(rec["name"])
        return show(home, rec)

    sdlc.retro._records_at, kept = reading, show
    try:
        out = _tune(root, capsys)
    finally:
        sdlc.retro._records_at = kept
    assert out["window"] == {
        "changes": 30, "of": 30, "factory": 2, "by_hand": 28,
        "first": "002-draft-part", "last": "031-draft-part",
    }  # fmt: skip
    seconds = _figures(_key(out, "commands.check")["figures"])["round gate, seconds"]
    assert (seconds["value"], seconds["n"]) == ({"median": 10.0, "p85": 10.0}, 2)
    assert set(read) == {f"{i:03d}-draft-part" for i in range(2, 32)}


# ---------------------------------------------------------------- what it never does (R8, R9)

# The git commands that reach a remote.
REMOTE = {"fetch", "pull", "push", "clone", "ls-remote", "remote", "submodule"}


def _verb(argv: list[str]) -> str:
    """The git command of a call, past the options before it."""
    rest = iter(argv[1:])
    for word in rest:
        if word in ("-C", "-c"):
            next(rest)
        elif not word.startswith("-"):
            return word
    return ""


def _held(root: Path) -> dict[str, bytes]:
    """Every file under the checkout and its git common dir, the refs included."""
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def test_tune_runs_only_git_and_writes_nothing(tmp_path: Path, capsys, monkeypatch) -> None:
    """R8: with every key that takes a command set to one that leaves a file, `tune` starts
    nothing but `git`, no git command that reaches a remote, and leaves the tree, the refs and the
    git common dir as they were."""
    root = _repo(tmp_path)
    _window(root)
    commands = [k for k, v in sdlc.CONFIG_KEYS["commands"].items() if v is None]
    lists = {"retro": ("evidence", "indicators", "test_times")}
    one = {"commands": commands, "release": ("after_bump", "prepare", "publish"),
           "archive": ("command",), "cases": ("scope", "run")}  # fmt: skip
    text = ""
    for section in (*one, *lists):
        text += f"[{section}]\n"
        text += "".join(f'{k} = "touch ran-{section}-{k}"\n' for k in one.get(section, ()))
        text += "".join(f'{k} = ["touch ran-{section}-{k}"]\n' for k in lists.get(section, ()))
    _config(root, text + RISKY)
    (root / ".sdlc" / "PRODUCT.md").write_text("# Product\n\n## Outcomes\n\n- O1. **A.** B\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Set the commands")
    _retro_report_at(root, "2026-10-10", REPORT)
    started = []
    real = subprocess.Popen.__init__

    def starting(self, args, *rest, **kwargs):
        started.append(args if isinstance(args, str) else [str(a) for a in args])
        return real(self, args, *rest, **kwargs)

    before = _held(root)
    monkeypatch.setattr(subprocess.Popen, "__init__", starting)
    _tune(root, capsys)
    monkeypatch.setattr(subprocess.Popen, "__init__", real)
    assert started and [a for a in started if isinstance(a, str) or a[0] != "git"] == []
    assert {_verb(a) for a in started} & REMOTE == set()
    after = _held(root)
    assert {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)} == set()


def test_tune_reads_nothing_of_the_factory_s_own(tmp_path: Path, capsys) -> None:
    """R9: the factory's settings and its machine history, planted where the factory keeps them,
    change nothing `tune` says, and `[machine] slots` is no key of it."""
    root = _repo(tmp_path)
    _window(root)
    before = _tune(root, capsys)
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text("[machine]\nslots = 4242\n", encoding="utf-8")
    row = {"step": "gate", "level": "normal", "cores": 4242.0, "at": "2026-12-14T00:00:00Z"}
    planted = root / ".git" / "sdlc-factory-machine-history.jsonl"
    planted.write_text((json.dumps(row) + "\n") * 20, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Settings")
    assert _tune(root, capsys) == before
    assert "machine.slots" not in [k["key"] for k in before["keys"]]


# ---------------------------------------------------------------- after the yes (R18)


def test_seeds_then_config_make_two_commits(tmp_path: Path, capsys) -> None:
    """R18: the seeds are committed first, then the config, neither commit holding the other's
    path; the other way round `inbox-commit` refuses, since the config edit is uncommitted."""
    root = _repo(tmp_path)
    _config(root, '[commands]\ncheck = "make check"\n')
    register = root / ".sdlc" / "work" / "inbox.md"
    register.parent.mkdir()
    register.write_text("# Inbox\n", encoding="utf-8", newline="\n")
    assert sdlc.cmd_record(root, [], False) == 0
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "Set up")
    seed = "## [2026-12-24-1] [idea] Split the slow tests\n\nThe gate runs them every round.\n"
    register.write_text(f"# Inbox\n\n{seed}", encoding="utf-8", newline="\n")
    _config(root, '[commands]\ncheck = "make check"\n[checks]\ntimeout = 600\n')
    head = _git(root, "rev-parse", "HEAD")
    capsys.readouterr()
    assert sdlc.cmd_inbox_commit(root) == 1
    assert ".sdlc/config.toml" in json.loads(capsys.readouterr().out)["refusals"][0]
    assert _git(root, "rev-parse", "HEAD") == head

    _config(root, '[commands]\ncheck = "make check"\n')
    assert sdlc.cmd_inbox_commit(root) == 0, capsys.readouterr().out
    _config(root, '[commands]\ncheck = "make check"\n[checks]\ntimeout = 600\n')
    assert sdlc.cmd_record(root, [], False) == 0
    assert sdlc.cmd_setup_commit(root, [".sdlc/config.toml"]) == 0, capsys.readouterr().out
    filed, config = (
        _git(root, "show", "--format=%s", "--name-only", ref).split("\n\n") for ref in
        ("HEAD~1", "HEAD")
    )  # fmt: skip
    assert _git(root, "rev-parse", "HEAD~2") == head
    assert filed == ["File 2026-12-24-1", ".sdlc/work/inbox.md"]
    assert config[0].startswith("Refresh the sdlc setup") and config[1:] == [".sdlc/config.toml"]
    assert _git(root, "status", "--porcelain") == ""
