"""`factory.py tune` (616): each `.sdlc/factory.toml` setting with its value, its default and the
figures the factory's own run records hold for it, which `/sdlc-factory:tune` reads; and `tune
--commit`, which commits the approved edit through core's `setup-commit`.

The histories are built as `test_retro.py` builds them, by its own helpers: each change's commit
holding its folder as its run left it, then its `Close`.
"""

from __future__ import annotations

import fnmatch
import json
import re
from pathlib import Path

import frontmatter
import in_process
import pytest
from factory_helpers import ROOT, factory, sdlc
from test_retro import _close, _config, _factory, _git, _repo

tuning = factory.tuning
SKILL = ROOT / "plugins" / "factory" / "skills" / "tune" / "SKILL.md"
REAL_SDLC = factory._sdlc


@pytest.fixture(autouse=True)
def _no_core_run(monkeypatch) -> None:
    """Every test but those of the core part runs no `sdlc.py tune`, and every other `sdlc.py`
    call runs through its own `main()` in this process (670 R5)."""
    stand_in = in_process.sdlc_stand_in(factory, sdlc)

    def no_tune(args, cwd, **kw):
        return (1, None, "not run here") if args[:1] == ["tune"] else stand_in(args, cwd, **kw)

    monkeypatch.setattr(factory, "_sdlc", no_tune)


def _run(root: Path, capsys) -> tuple[int, str, str]:
    code = factory.cmd_tune(root)
    out = capsys.readouterr()
    return code, out.out, out.err


def _tune(root: Path, capsys) -> dict:
    code, out, err = _run(root, capsys)
    assert code == 0, err
    return json.loads(out)


def _key(out: dict, name: str) -> dict:
    [entry] = [k for k in out["keys"] if k["key"] == name]
    return entry


def _figure(out: dict, key: str, figure: str) -> dict:
    [row] = [r for r in _key(out, key)["figures"] if r["figure"] == figure]
    return row


def _rows(out: dict) -> list[dict]:
    return [r for k in out["keys"] for r in k["figures"]] + out["overall"]


def _factory_toml(root: Path, text: str, commit: bool = True) -> None:
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text(text, encoding="utf-8")
    if commit:
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "factory settings")


READY = "DECISION: READY\n\nThe build holds.\n"
ESCALATE = "DECISION: ESCALATE\n\n- ESCALATED: D1: the retention call\n"


def _step(depth: str | None) -> str:
    return "STEP: approve\nROUND: 1\n" + (f"DEPTH: {depth}\n" if depth else "")


def _cost(session: str, usd: float, role: str = "builder", model: str = "opus", **kw) -> str:
    return json.dumps({"session": session, "role": role, "model": model, "cost_usd": usd,
                       "duration_ms": 60000, "purpose": "build", **kw})  # fmt: skip


def _run_files(
    depth: str | None = "full", decision: str = READY, rounds: int = 1, **more: str
) -> dict[str, str]:
    """A factory change's records: its decision, its step's depth, and `rounds` review rounds of
    one passing code reviewer each, with `more` beside them."""
    files = {"decision.md": decision, "runs/step.md": _step(depth)}
    for n in range(1, rounds + 1):
        files[f"reviews/round-{n}/code.md"] = "VERDICT: PASS\n"
    return files | more


# ---------------------------------------------------------------- the output and the keys


def test_tune_prints_a_key_a_line_and_writes_nothing(tmp_path: Path, capsys, monkeypatch) -> None:
    """R1: one JSON object, its parts `window`, `keys`, `core`, `core_why`, `overall`, `max_runs`
    and `warnings`, a key or an `overall` row a line, read from the main checkout from any
    checkout; nothing in the checkout, the git common dir or the refs changes, the one run of
    `sdlc.py tune` included (631)."""
    monkeypatch.setattr(factory, "_sdlc", REAL_SDLC)
    root = _repo(tmp_path)
    _factory(root, "001-reopen-drafts", _run_files())
    _close(root, "002-draft-titles")
    elsewhere = tmp_path / "elsewhere"
    _git(root, "worktree", "add", "-q", "-b", "002-other", str(elsewhere))
    common = Path(_git(root, "rev-parse", "--git-common-dir"))
    common = common if common.is_absolute() else root / common

    def state() -> tuple:
        status = _git(root, "status", "--porcelain")
        listing = sorted(p.relative_to(common).as_posix() for p in common.rglob("*"))
        return status, listing, _git(root, "for-each-ref")

    before = state()
    code, out, err = _run(elsewhere, capsys)
    assert code == 0, err
    assert state() == before
    data = json.loads(out)
    assert list(data) == ["window", "keys", "core", "core_why", "overall", "max_runs", "warnings"]
    assert data["core_why"] is None, data["core_why"]
    assert [c["key"] for c in data["core"]] == list(tuning.CORE_TUNE_KEYS)
    lines = out.splitlines()
    assert lines[0].startswith('{"window": ')
    keys = [json.loads(ln.rstrip(",")) for ln in lines if ln.startswith('{"key": ')]
    assert [k["key"] for k in keys] == [k["key"] for k in data["keys"] + data["core"]]
    assert data["window"]["changes"] == 2 and data["window"]["factory"] == 1
    assert data["max_runs"] == factory.max_runs(factory.load_config(root)[0])


def _expected_keys() -> list[str]:
    names = []
    for top, default in factory.DEFAULTS.items():
        if top == "models":
            names += [f"models.{r}" for r in factory.ROLES]
        elif top == "effort":
            names += [f"effort.{k}" for k in factory.EFFORT_KEYS]
        elif top == "autopilot":
            names += [f"autopilot.{k}" for k in factory.autopilot.CONFIG]
            names += [f"autopilot.debt_weights.{k}" for k in factory.autopilot.DEBT_WEIGHTS]
            names += [f"autopilot.risk_weights.{k}" for k in factory.autopilot.risk_defaults()]
        elif isinstance(default, dict):
            names += [f"{top}.{k}" for k in default]
        else:
            names.append(top)
    return names


def test_tune_lists_every_key_once(tmp_path: Path, capsys) -> None:
    """R2: every key `factory.toml` takes, once, in a fixed order, built here from the constants;
    no removed key; each with its value as resolved now, its default and whether the main
    checkout's file sets it."""
    root = _repo(tmp_path)
    _factory_toml(root, 'rounds = 2\ngate_jobs = 4\n[models]\ncode = "opus"\n[effort]\n'
                  'builder = "high"\n[autopilot.debt_weights]\nspec = 3\n')  # fmt: skip
    out = _tune(root, capsys)
    names = [k["key"] for k in out["keys"]]
    assert names == _expected_keys()
    assert len(set(names)) == len(names)
    assert not set(names) & set(factory.REMOVED_KEYS)
    assert {k["key"] for k in out["keys"] if k["set"]} == {
        "rounds", "models.code", "effort.builder", "autopilot.debt_weights.spec",
    }  # fmt: skip
    assert (_key(out, "rounds")["value"], _key(out, "rounds")["default"]) == (2, 3)
    assert (_key(out, "models.code")["value"], _key(out, "models.code")["default"]) == (
        "opus", "sonnet",
    )  # fmt: skip
    assert _key(out, "models.builder")["default"] == "opus"
    assert (_key(out, "effort.builder")["value"], _key(out, "effort.builder")["default"]) == (
        "high", "medium",
    )  # fmt: skip
    assert _key(out, "autopilot.debt_weights.spec")["value"] == 3
    assert _key(out, "light.reviewers")["value"] == ["code"]
    for entry in out["keys"]:
        assert {"key", "value", "default", "set", "guards_review", "figures"} <= set(entry)


def test_tune_lists_every_risk_weight_autopilot_reads(tmp_path: Path, capsys) -> None:
    """628: every landing signal kind and risk factor once, each default what `autopilot_config()`
    resolves with no `[autopilot.risk_weights]` table, and never a retired kind."""
    root = _repo(tmp_path)
    empty, _ = factory.autopilot.autopilot_config(root)
    _factory_toml(root, "[autopilot.risk_weights]\ndeploy = 4\nstacked = 2.5\n")
    out = _tune(root, capsys)
    prefix = "autopilot.risk_weights."
    risk = [k for k in out["keys"] if k["key"].startswith(prefix)]
    names = [k["key"].removeprefix(prefix) for k in risk]
    assert len(set(names)) == len(names)
    assert set(names) == {*factory.landing.SIGNAL_KINDS, *factory.autopilot.RISK_FACTORS}
    assert not set(names) & set(factory.autopilot.RETIRED_RISK)
    defaults = {k: e["default"] for k, e in zip(names, risk, strict=True)}
    assert defaults == empty["risk_weights"]
    ap = factory.autopilot
    assert defaults == {
        **{k: factory.run_records.RISK_OTHER for k in factory.landing.SIGNAL_KINDS},
        **ap.RISK_WEIGHTS, **ap.RISK_FACTORS,
    }  # fmt: skip
    deploy = _key(out, f"{prefix}deploy")
    assert (deploy["value"], deploy["default"], deploy["set"]) == (
        4, factory.run_records.RISK_OTHER, True,
    )  # fmt: skip
    assert _key(out, f"{prefix}stacked")["value"] == 2.5
    assert all(k["guards_review"] is True for k in risk)


# What R3 lists, by pattern: each key it matches can lighten a review.
LIGHTENS = (
    "reviewers", "rounds", "light.reviewers", "light.rounds", "models.*", "effort.*",
    "patch.review_lines", "land.auto", "land.behind", "land.probe", "ui.serve", "ui.paths",
    "ui.shoot", "ui.pages", "ui.widths", "autopilot.enabled", "autopilot.guards",
    "autopilot.debt", "autopilot.risk", "autopilot.debt_weights.*", "autopilot.risk_weights.*",
)  # fmt: skip


def test_tune_marks_the_keys_that_can_lighten_a_review(tmp_path: Path, capsys) -> None:
    """R3: `guards_review` is true for exactly R3's keys, and a bool for every key."""
    out = _tune(_repo(tmp_path), capsys)
    expected = {k for k in _expected_keys() if any(fnmatch.fnmatchcase(k, p) for p in LIGHTENS)}
    assert {k["key"] for k in out["keys"] if k["guards_review"] is True} == expected
    assert all(k["guards_review"] in (True, False) for k in out["keys"])
    assert "machine.slots" not in expected and "effort.fable" in expected


# ---------------------------------------------------------------- the figures' shape (R4, R13)


def test_a_figure_is_unmeasured_never_zero(tmp_path: Path, capsys) -> None:
    """R4: a window of changes built by hand has no figure: every row null with `n` 0 and why,
    never a 0."""
    root = _repo(tmp_path)
    _close(root, "001-keep-one-draft")
    _close(root, "002-draft-titles")
    out = _tune(root, capsys)
    assert (out["window"]["factory"], out["window"]["by_hand"]) == (0, 2)
    rows = _rows(out)
    assert rows
    for row in rows:
        assert row["value"] is None and row["n"] == 0 and row["unmeasured"], row
        assert "few" not in row, row


def test_a_figure_over_too_few_changes_says_few(tmp_path: Path, capsys) -> None:
    """R4: a row over fewer than `TUNE_FEW` changes says `few`; one over that many doesn't."""
    assert tuning.TUNE_FEW == 5
    root = _repo(tmp_path)
    for n in range(1, 5):
        _factory(root, f"00{n}-reopen-drafts-{n}", _run_files())
    out = _tune(root, capsys)
    row = _figure(out, "rounds", "review rounds per change")
    assert (row["n"], row.get("few")) == (4, True), row
    _factory(root, "005-reopen-drafts-5", _run_files())
    row = _figure(_tune(root, capsys), "rounds", "review rounds per change")
    assert row["n"] == 5 and "few" not in row, row


def test_tune_refuses_a_config_that_won_t_parse(tmp_path: Path, capsys) -> None:
    """R13: the main checkout's `factory.toml` that won't parse: exit 1, why on stderr, no keys."""
    root = _repo(tmp_path)
    _factory_toml(root, "[light\n", commit=False)
    code, out, err = _run(root, capsys)
    assert code == 1
    assert "factory.toml won't parse" in err, err
    assert '"keys"' not in out


def _history_rows(out: dict) -> list[dict]:
    """Every row taken from history: all but the fixed escapes row, which no history holds."""
    return [r for r in _rows(out) if r["figure"] != tuning.ESCAPES_FIGURE]


def test_tune_with_no_history_says_why_once(tmp_path: Path, capsys) -> None:
    """R13: no `Close` yet, or no base branch: every history figure unmeasured with that one
    reason, and exit 0."""
    root = _repo(tmp_path)
    rows = _history_rows(_tune(root, capsys))
    assert rows and {r["unmeasured"] for r in rows} == {"no change has closed here yet"}
    bare = tmp_path / "bare"
    bare.mkdir()
    _git(bare, "init", "-q", "-b", "trunk")
    _git(bare, "commit", "-q", "--allow-empty", "-m", "init")
    rows = _history_rows(_tune(bare, capsys))
    [why] = {r["unmeasured"] for r in rows}
    assert "no base branch" in why, why


# ---------------------------------------------------------------- the window (R5)


def test_tune_reads_the_newest_thirty_closes(tmp_path: Path, capsys) -> None:
    """R5: the newest `TUNE_WINDOW` closes alone, each read at its own commit; the 31st back is
    never read, and a change built by hand is in `window` and in no `n`."""
    assert tuning.TUNE_WINDOW == 30
    root = _repo(tmp_path)
    oldest = _run_files(
        "light", ESCALATE, 3,
        **{"runs/costs.jsonl": _cost("old", 9.0, model="haiku", effort="max") + "\n",
           "runs/land-step.md": "STEP: close\nMOVES: 7\n",
           "runs/mended": "builder 1\n"},
    )  # fmt: skip
    _factory(root, "001-oldest-run", oldest)
    for n in range(2, 31):
        _close(root, f"{n:03d}-by-hand-{n}")
    _factory(root, "031-newest-run", _run_files(**{
        "runs/costs.jsonl": _cost("new", 1.0, effort="medium") + "\n",
    }))  # fmt: skip
    out = _tune(root, capsys)
    window = out["window"]
    assert (window["changes"], window["of"], window["factory"], window["by_hand"]) == (
        30, 30, 1, 29,
    )  # fmt: skip
    assert (window["first"], window["last"]) == ("002-by-hand-2", "031-newest-run")
    measured = [r for r in _rows(out) if r["n"]]
    assert measured and all(r["n"] == 1 for r in measured), measured
    text = json.dumps(out)
    assert "haiku" not in text and '"max"' not in text
    assert _key(out, "light.rounds")["figures"][0]["n"] == 0


# ---------------------------------------------------------------- each key's figures (R6 to R11)


def test_tune_counts_each_reviewer_s_kept_and_dropped_lines(tmp_path: Path, capsys) -> None:
    """R6: each reviewer's `- CHANGE:` lines, those the arbiter dropped and the kept share, over
    the runs that recorded it; a run from before the arbiter never counts as nothing dropped."""
    root = _repo(tmp_path)
    _factory(root, "001-with-arbiter", _run_files(**{
        "reviews/round-1/code.md": "VERDICT: CHANGES\n\n- CHANGE: a\n- CHANGE: b\n",
        "reviews/round-1/security.md": "VERDICT: CHANGES\n\n- CHANGE: c\n",
        "reviews/round-1/verified.md": "- KEPT: code: a\n- DROPPED: code: b — no\n"
                                       "- KEPT: security: c\n",
    }))  # fmt: skip
    _factory(root, "002-before-arbiter", _run_files(**{
        "reviews/round-1/code.md": "VERDICT: CHANGES\n\n- CHANGE: d\n- CHANGE: e\n- CHANGE: f\n",
    }))  # fmt: skip
    _factory(root, "003-light-run", _run_files("light", **{
        "reviews/round-1/code.md": "VERDICT: CHANGES\n\n- CHANGE: g\n",
        "reviews/round-1/verified.md": "- DROPPED: code: g — no\n",
        "build/round-1.panel.md": "SKIP: test: only prose\n",
        "runs/step.md": "STEP: approve\nDEPTH: light\nSKIPPED: test: only prose\n",
    }))  # fmt: skip
    out = _tune(root, capsys)
    code = _figure(out, "reviewers", "code: CHANGE lines asked for, dropped and kept")
    assert code["value"] == {"asked": 5, "dropped": 1, "kept_share": 0.5}, code
    assert code["n"] == 2
    security = _figure(out, "reviewers", "security: CHANGE lines asked for, dropped and kept")
    assert security["value"] == {"asked": 1, "dropped": 0, "kept_share": 1.0}, security
    assert security["n"] == 1
    light = _figure(out, "light.reviewers", "code: CHANGE lines asked for, dropped and kept")
    assert light["value"] == {"asked": 1, "dropped": 1, "kept_share": 0.0} and light["n"] == 1
    skips = _figure(out, "light.reviewers", "reviewers the builder's panel skipped")
    assert skips["value"] == {"test": 1} and skips["n"] == 1
    escapes = _figure(out, "reviewers", tuning.ESCAPES_FIGURE)
    assert escapes["value"] is None and "/sdlc-factory:eval" in escapes["unmeasured"]
    alone = _figure(_tune(_before_arbiter(tmp_path), capsys), "reviewers",
                    "code: CHANGE lines asked for, dropped and kept")  # fmt: skip
    assert alone["value"] == {"asked": 3, "dropped": None, "kept_share": None}, alone


def _before_arbiter(tmp_path: Path) -> Path:
    """A repo whose one factory run is from before the arbiter."""
    (tmp_path / "before").mkdir()
    root = _repo(tmp_path / "before")
    _factory(root, "001-before-arbiter", _run_files(**{
        "reviews/round-1/code.md": "VERDICT: CHANGES\n\n- CHANGE: d\n- CHANGE: e\n- CHANGE: f\n",
    }))  # fmt: skip
    return root


def test_tune_splits_rounds_by_depth(tmp_path: Path, capsys) -> None:
    """R7: each depth's rounds per change, how many reached the value set now, and the approver's
    decisions; a change with no recorded depth counts in neither."""
    root = _repo(tmp_path)
    _factory(root, "001-light-run", _run_files("light", READY, 2))
    _factory(root, "002-full-run", _run_files("full", ESCALATE, 3))
    _factory(root, "003-no-depth", _run_files(None, READY, 4))
    out = _tune(root, capsys)
    full = _figure(out, "rounds", "review rounds per change")
    light = _figure(out, "light.rounds", "review rounds per change")
    assert (full["value"], full["n"]) == ({"median": 3, "p85": 3}, 1), full
    assert (light["value"], light["n"]) == ({"median": 2, "p85": 2}, 1), light
    reached = _figure(out, "rounds", "changes that reached the rounds set now")
    assert reached["value"] == {"reached": 1, "rounds": 3}
    assert _figure(out, "light.rounds", "the approver's decisions")["value"] == {
        "READY": 1, "ESCALATE": 0,
    }  # fmt: skip
    assert _figure(out, "rounds", "the approver's decisions")["value"] == {
        "READY": 0, "ESCALATE": 1,
    }  # fmt: skip


def test_tune_splits_a_role_s_spend_by_model_and_effort(tmp_path: Path, capsys) -> None:
    """R8: a role's dollars and minutes per change, by model and by effort, from its own rows
    alone; a row with no effort is `unknown`, never the default; the case keys carry none."""
    root = _repo(tmp_path)
    costs = "\n".join([
        _cost("b1", 1.0, effort="high"),
        _cost("b2", 2.0, effort="high"),
        _cost("b3", 0.5, model="sonnet", effort="medium"),
        _cost("c1", 0.25, role="code", model="sonnet"),
    ]) + "\n"  # fmt: skip
    _factory(root, "001-spent", _run_files(**{"runs/costs.jsonl": costs}))
    out = _tune(root, capsys)
    by_model = {r["figure"]: r for r in _key(out, "models.builder")["figures"]}
    assert set(by_model) == {"spend per change on opus", "spend per change on sonnet"}
    opus = by_model["spend per change on opus"]["value"]
    assert opus["usd"] == {"median": 3.0, "p85": 3.0} and opus["minutes"]["median"] == 2.0
    assert by_model["spend per change on sonnet"]["value"]["usd"]["median"] == 0.5
    [code] = _key(out, "models.code")["figures"]
    assert code["figure"] == "spend per change on sonnet" and code["value"]["usd"]["median"] == 0.25
    by_effort = {r["figure"]: r for r in _key(out, "effort.builder")["figures"]}
    assert set(by_effort) == {"spend per change at high", "spend per change at medium"}
    assert by_effort["spend per change at high"]["value"]["usd"]["median"] == 3.0
    [code] = _key(out, "effort.code")["figures"]
    assert code["figure"] == "spend per change at unknown"
    for case in ("sensitive-builder", "fable", "autopilot-planner", "intent-writer"):
        assert _key(out, f"effort.{case}")["figures"] == [], case
    assert all(r["n"] == 0 for r in _key(out, "models.security")["figures"])


def _wait(step: str, pool: float) -> str:
    return json.dumps({"step": step, "kind": "agent", "since": "2026-10-01T10:00:00Z",
                       "until": "2026-10-01T10:01:00Z", "pool": pool, "memory": 0.0})  # fmt: skip


def _use(step: str, wall: float, cpu: float, share: int) -> str:
    return json.dumps({"step": step, "since": "2026-10-01T10:00:00Z",
                       "until": "2026-10-01T10:01:00Z", "wall": wall, "cpu": cpu,
                       "share": share, "weight": share})  # fmt: skip


def test_tune_reads_the_machine_waits_and_use(tmp_path: Path, capsys) -> None:
    """R9: waits per change by cause over the changes that waited, a change with no rows no wait
    of 0; cores used against the share by step, two steps never summed into one."""
    root = _repo(tmp_path)
    _factory(root, "001-waited", _run_files(**{
        "runs/machine-waits.jsonl": _wait("gate", 30.0) + "\n" + _wait("agent", 10.0) + "\n",
        "runs/machine-use.jsonl": _use("gate", 100, 400, 4) + "\n" + _use("agent", 50, 25, 1)
                                  + "\n",
    }))  # fmt: skip
    _factory(root, "002-never-waited", _run_files())
    out = _tune(root, capsys)
    waits = _figure(out, "machine.slots", "waits for the machine per change by cause, seconds")
    assert waits["n"] == 1, waits
    assert waits["value"]["pool"] == {"median": 40.0, "p85": 40.0}
    gate = _figure(out, "machine.slots", "gate: cores used against the share given")
    agent = _figure(out, "machine.slots", "agent: cores used against the share given")
    assert gate["value"] == {"cores": 4.0, "share": 4.0, "ratio": 1.0} and gate["n"] == 1
    assert agent["value"] == {"cores": 0.5, "share": 1.0, "ratio": 0.5}


def test_tune_reads_the_landing_figures(tmp_path: Path, capsys) -> None:
    """R10: train sizes, ejections by cause and base moves, over the landed factory changes
    alone."""
    root = _repo(tmp_path)
    eject = json.dumps({"at": "2026-10-01T10:00:00Z", "land": 1, "cause": "gate"}) + "\n"
    _factory(root, "001-landed", _run_files(**{
        "runs/land-step.md": "STEP: close\nMOVES: 2\n",
        "runs/land-train.md": "TRAIN: 1 of 3\n",
        "runs/ejections.jsonl": eject,
    }))  # fmt: skip
    _factory(root, "002-by-ship", _run_files(**{
        "runs/land-train.md": "TRAIN: 2 of 5\n",
        "runs/ejections.jsonl": eject + eject.replace("gate", "stop"),
    }))  # fmt: skip
    out = _tune(root, capsys)
    sizes = _figure(out, "land.batch", "train sizes")
    assert (sizes["value"], sizes["n"]) == ({"median": 3, "p85": 3}, 1), sizes
    ejected = _figure(out, "land.batch", "ejections by cause")
    assert (ejected["value"], ejected["n"]) == ({"gate": 1}, 1), ejected
    moves = _figure(out, "land.moves", "base moves per landed change")
    assert (moves["value"], moves["n"]) == ({"median": 2, "p85": 2}, 1), moves


def _gate(*verdicts: str) -> str:
    sections = [f"## Attempt {i}\n\nVerdict: {v}\nSeconds: 10\n" for i, v in enumerate(verdicts, 1)]
    return f"GATE: {verdicts[-1]}\n\n" + "\n".join(sections)


def test_tune_overall_rows(tmp_path: Path, capsys) -> None:
    """R11: red round gates per build, never per attempt; mends by cause and by role, a mend under
    two causes one mend; spend per factory change; autopilot's calls on `autopilot.debt`; every
    other key's figures empty."""
    root = _repo(tmp_path)
    _factory(root, "001-mended", _run_files(**{
        "build/round-1.gate.md": _gate("FAIL", "FAIL", "PASS"),
        "build/round-2.gate.md": _gate("PASS"),
        "runs/mended": "builder 1\ncode 2\n",
        "runs/mend-causes": "builder 1 no-evidence,red-run\n",
        "runs/costs.jsonl": _cost("b", 2.0) + "\n",
        "decisions.md": "- [x] D1 (builder round 1, default): keep 30 days → decided by "
                        "autopilot: keep\n",
        "runs/autopilot.md": "- 2026-10-01T10:00:00Z decided by autopilot: D1 (default): keep\n",
    }))  # fmt: skip
    out = _tune(root, capsys)
    overall = {r["figure"]: r for r in out["overall"]}
    red = overall["red round gates per build"]
    assert red["value"] == {"red": 1, "builds": 2, "rate": 0.5} and red["n"] == 1, red
    mends = overall["mends by cause and by role"]["value"]
    assert mends["mends"] == 2, mends
    assert mends["causes"] == {"no-evidence": 1, "red-run": 1, "unknown": 1}, mends
    assert mends["roles"] == {"builder": 1, "code": 1}, mends
    spend = overall["spend per factory change"]["value"]
    assert spend["usd"] == {"median": 2.0, "p85": 2.0}, spend
    calls = _figure(out, "autopilot.debt", "autopilot's calls, by whether the person overturned")
    assert calls["value"] == {"stood": 1, "overturned": 0, "unread": 0}, calls
    with_figures = {
        "reviewers", "light.reviewers", "rounds", "light.rounds", "machine.slots", "land.batch",
        "land.moves", "autopilot.debt",
        *(f"models.{r}" for r in factory.ROLES), *(f"effort.{r}" for r in factory.ROLES),
    }  # fmt: skip
    for entry in out["keys"]:
        if entry["key"] not in with_figures:
            assert entry["figures"] == [], entry["key"]


# ---------------------------------------------------------------- notes (R12)


def test_tune_notes_only_what_holds(tmp_path: Path, capsys) -> None:
    """R12: `[light]` is never used while `[review] sensitive` is empty, and an unset `[light]
    reviewers` adds the behaviour and test reviewers; each note only while its fact holds."""

    def notes() -> dict[str, str]:
        return {k["key"]: k["note"] for k in _tune(root, capsys)["keys"] if "note" in k}

    root = _repo(tmp_path)
    found = notes()
    assert set(found) == {"light.reviewers", "light.rounds"}
    assert tuning.FULL_DEPTH_NOTE in found["light.rounds"]
    assert tuning.FULL_DEPTH_NOTE in found["light.reviewers"]
    assert tuning.LIGHT_UNSET_NOTE in found["light.reviewers"]
    _config(root, '[review]\nsensitive = ["src/"]\n')
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "sensitive")
    assert notes() == {"light.reviewers": tuning.LIGHT_UNSET_NOTE}
    _factory_toml(root, '[light]\nreviewers = ["code"]\n')
    assert notes() == {}


# ---------------------------------------------------------------- the core keys (631)

MEASURED = {"figure": "gate seconds", "value": {"median": 40}, "n": 9, "of": "changes"}
# As `sdlc.py tune` gives them: its rows never carry `few`, only their `n`.
FEW = {"figure": "round checks", "value": 1, "n": tuning.TUNE_FEW - 1, "of": "changes"}
AT_FEW = {"figure": "sensitive hits", "value": 2, "n": tuning.TUNE_FEW, "of": "changes"}
UNMEASURED = {"figure": "landings", "value": None, "n": 0, "unmeasured": "no landing"}


def _core_out(keys: list[dict]) -> dict:
    return {"window": {}, "keys": keys, "overall": []}


def test_tune_copies_the_core_keys_figures_from_sdlc_tune(
    tmp_path: Path, capsys, monkeypatch
) -> None:
    """631: `core` holds the four core keys, in order, each with the figures `sdlc.py tune` gave
    it as they are, and `measured` while one of them is neither unmeasured nor taken over fewer
    than `TUNE_FEW` changes, which `sdlc.py tune` doesn't mark itself; `sdlc.py tune`
    is run once, pinned, from the main checkout; the core part neither reads nor writes
    `.sdlc/config.toml`."""
    root = _repo(tmp_path)
    config = root / ".sdlc" / "config.toml"
    before = config.read_bytes() if config.is_file() else None
    given = {
        "commands.check": [MEASURED, FEW],
        "commands.round_check": [FEW, UNMEASURED],
        "commands.land_rest": [],
        "review.sensitive": [UNMEASURED, AT_FEW],
    }
    keys = [{"key": "git.base", "figures": [MEASURED]}]
    keys += [{"key": k, "value": "x", "figures": f} for k, f in given.items()]
    calls = []
    stand_in = in_process.sdlc_stand_in(factory, sdlc)

    def fake(args, cwd, *, pinned=False, **kw):
        if args[0] != "tune":
            return stand_in(args, cwd, pinned=pinned, **kw)
        calls.append((args, Path(cwd).resolve(), pinned))
        return 0, _core_out(keys), "{}"

    monkeypatch.setattr(factory, "_sdlc", fake)
    out = _tune(root, capsys)
    assert calls == [(["tune"], root.resolve(), True)]
    real_read = Path.read_text

    def read_text(self, *a, **kw):
        assert self.name != "config.toml", "the core part read .sdlc/config.toml itself"
        return real_read(self, *a, **kw)

    monkeypatch.setattr(Path, "read_text", read_text)
    assert tuning._core(root) == (out["core"], None)
    monkeypatch.setattr(Path, "read_text", real_read)
    assert out["core_why"] is None
    assert out["core"] == [
        {"key": k, "figures": f, "measured": k in ("commands.check", "review.sensitive")}
        for k, f in given.items()
    ]
    assert tuple(given) == tuning.CORE_TUNE_KEYS
    assert (config.read_bytes() if config.is_file() else None) == before


@pytest.mark.parametrize(
    "said, why",
    [
        ((1, None, "no sdlc 9.9 beside this factory"), "no sdlc 9.9 beside this factory"),
        ((0, None, "not json"), "sdlc.py tune printed no JSON"),
        ((0, {"keys": "rows"}, "{}"), "sdlc.py tune's output has no keys"),
        ((0, _core_out([{"key": "commands.check", "figures": []}]), "{}"),
         "sdlc.py tune names no commands.round_check"),
        ((1, {"refusals": ["config.toml won't parse"]}, "{}"), "sdlc.py tune exited 1"),
    ],
)  # fmt: skip
def test_tune_s_core_part_is_null_with_why_when_sdlc_tune_can_t_be_read(
    tmp_path: Path, capsys, monkeypatch, said, why
) -> None:
    """631: with no `sdlc.py`, a failed run or output that won't parse, `core` is null and
    `core_why` says which; the factory's own keys print as they would."""
    root = _repo(tmp_path)
    _factory(root, "001-reopen-drafts", _run_files())
    plain = _tune(root, capsys)
    stand_in = in_process.sdlc_stand_in(factory, sdlc)
    monkeypatch.setattr(
        factory, "_sdlc",
        lambda args, cwd, **kw: said if args[:1] == ["tune"] else stand_in(args, cwd, **kw),
    )  # fmt: skip
    out = _tune(root, capsys)
    assert out["core"] is None
    assert why in out["core_why"], out["core_why"]
    assert out["keys"] == plain["keys"] and out["overall"] == plain["overall"]


# ---------------------------------------------------------------- the commit (R14)


def test_tune_commit_names_the_factory_config_alone(tmp_path: Path, capsys, monkeypatch) -> None:
    """R14: `--commit` runs this version's `setup-commit`, pinned, from the main checkout, naming
    `.sdlc/factory.toml` alone, and passes its JSON and exit through; refused, running nothing, in
    an agent's session or while autopilot runs."""
    root = _repo(tmp_path)
    elsewhere = tmp_path / "elsewhere"
    _git(root, "worktree", "add", "-q", "-b", "other", str(elsewhere))
    calls = []

    def fake(args, cwd, *, pinned=False, **kw):
        calls.append((args, Path(cwd).resolve(), pinned, kw))
        return 3, {"subject": "Refresh", "refusals": []}, "{}"

    monkeypatch.setattr(factory, "_sdlc", fake)
    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
    monkeypatch.setattr(factory, "autopilot_running", lambda r: False)
    for flags in ([], ["--check"], ["--approved", "k1"], ["--check", "--approved", "k1"]):
        check, approved = "--check" in flags, ("k1" if "--approved" in flags else None)
        assert factory.cmd_tune(elsewhere, True, check, approved) == 3
        assert json.loads(capsys.readouterr().out) == {"subject": "Refresh", "refusals": []}
        assert calls.pop() == (
            ["setup-commit", *flags, ".sdlc/factory.toml"], root.resolve(), True, {},
        )  # fmt: skip
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    assert factory.cmd_tune(root, True) == 1 and not calls
    assert factory.AGENT_SESSION_ENV in capsys.readouterr().out
    monkeypatch.delenv(factory.AGENT_SESSION_ENV)
    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
    assert factory.cmd_tune(root, True) == 1 and not calls
    assert "autopilot" in capsys.readouterr().out


def test_tune_flags_go_with_commit(tmp_path: Path) -> None:
    """R14: `--check` and `--approved` mean nothing without `--commit`."""
    args = factory._parser("x", True).parse_args(["tune", "--check"])
    with pytest.raises(factory.UsageError):
        factory.COMMANDS["tune"].run(tmp_path, args)


# ---------------------------------------------------------------- the skill (R16)

TUNE_CALL = re.compile(r"factory\.py tune\b([^\n`]*)")


def test_tune_skill_writes_nothing_before_its_wait() -> None:
    """R16: before its WAIT the skill runs `config`, `tune` and `tune --commit --check` alone;
    after it, `tune --commit`, `--approved` only on the pull-request path."""
    text = frontmatter.load(SKILL).content
    before, after = re.split(r"(?m)^#+ .*WAIT.*$", text, maxsplit=1)
    forms = {m.group(1).strip() for m in TUNE_CALL.finditer(before)}
    assert forms and forms <= {"", "--commit --check"}, forms
    assert "--commit --check" in forms
    assert "factory.py config" in before
    later = {m.group(1).strip() for m in TUNE_CALL.finditer(after)}
    assert "--commit" in later, later
    assert later <= {"--commit", "--commit --approved <approves>"}, later
    side = (SKILL.parent / "pr.md").read_text(encoding="utf-8")
    assert {m.group(1).strip() for m in TUNE_CALL.finditer(side)} <= {
        "--commit --approved <approves>", "--commit --check",
    }  # fmt: skip


CORE_LINE = (
    "`<keys> have figures in sdlc.py tune: run /sdlc:setup tune to see them and propose values.`"
)


def test_tune_skill_points_to_setup_tune_for_the_core_keys() -> None:
    """631: Step 0 names `core`; the report, and the stop with no edit, end naming
    `/sdlc:setup tune` and the core keys `measured`, and nothing with none or a null `core`."""
    text = " ".join(frontmatter.load(SKILL).content.split())
    step0 = text.split("## Step 0")[1].split("## Step 1")[0]
    assert "`core`" in step0 and "`core_why`" in step0
    rule = "naming each key in `core` that is `measured`; with none, or `core` null, leave it out"
    step4 = text.split("## Step 4")[1].split("## Out of scope")[0]
    assert CORE_LINE in step4 and rule in step4
    step1 = text.split("## Step 1")[1].split("## Step 2")[0]
    assert "**With no edit to propose, print any seed and bug lines and Step 4's core line" in step1
